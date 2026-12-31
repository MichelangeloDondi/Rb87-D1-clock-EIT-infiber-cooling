"""The computations of chapter 17. Each stage writes a file in results/, which plots.py and checks.py read:

    python run.py axis          results/axis.json       one atom on the axis against the angle between the field and the fiber, with the settings searched at each angle,
                                                        for both stretched pairs of core.stretched and for the clock pair in a field along the fiber
    python run.py field         results/field.json      the same atom with the pair along the fiber against the field, with the settings searched at each field
    python run.py weak          results/weak.json       the same atom below 10 G at fixed settings, with the tones on the pair, in the coherent and in the block model
    python run.py light         results/light.json      the same atom at the best settings of the pair along the fiber and of the clock pair against the purity of the light
    python run.py search        results/search.json     rounds of a search of the moving cloud (core.ensemble.search_rounds) from the settings of the axis
    python run.py refine        results/search.json     further rounds for the pair along the fiber, at f_A = AOM_MHZ in the model of the final clouds
    python run.py final         results/final.json      the clouds at the end of the search, from the home sublevel and from an even spread over the ground sublevels
    python run.py tolerance     results/tolerance.json  the same clouds with an error of the magnitude or of the angle of the field, and in light of a finite purity, while every tone is held
    python run.py second_line   results/second_line.json  the cloud on the D2 line without and with the weak line of the second drive of the EOM
    python run.py impure        results/impure.json     the clouds of both lines in light of other purities, on the D2 line without and with this weak line
    python run.py own           results/own.json        the clouds of both pairs of the D2 line and of this pair on the D1 line in light of 20, 15 and 10 dB, with settings searched for each
    python run.py own_moves     results/own_moves.json  the cloud of this pair on the D2 line at 10 dB with one of these settings moved at a time
    python run.py own_levels    results/own_levels.json the same cloud with 16 and with 24 axial levels
    python run.py own_off       results/own_off.json    the same cloud without the transition |2,+2> -> |2',+2> of the pi part of the control, and without |1,0> -> |1',+1> of the weak line
    python run.py own_even      results/own_even.json   the same cloud and that in pure light from an even spread over the ground sublevels
    python run.py own_fields    results/own_fields.json the same pair at 10 dB and in pure light searched in fields of 50 to 20 G
    python run.py numerics      results/numerics.json   the cloud of the pair along the fiber with one numerical parameter finer at a time
    python run.py strength      results/strength.json   the clouds of the pair along the fiber on both lines against the field, in the model of the final clouds
    python run.py weaker        results/weaker.json     the cloud of the D2 line searched again in two weaker fields
    python run.py lattice       results/lattice.json    the clouds of both lines against the power of the lattice beams
    python run.py headline      results/headline.json   the cloud of the D2 line, for the first page
    python run.py plane         results/plane.json      the cloud of the D2 line with the field tilted in the plane across the polarization of the lattice
    python run.py across        results/across.json     the second pair on the D2 line on the axis against the angle of the field, and its cloud in a field across the fiber
    python run.py reading       results/reading.json    what the Raman pulse of chapter 15 reads on the final clouds
    python run.py step          results/step.json      the clouds of both lines at two time steps, with more atoms
    python run.py clouds        results/clouds.json     the clouds of the pair along the fiber in other fields, each searched from the settings of the best one

A stage for one pair alone is written search:along. Every part is stored in units/ and read back by a run that was stopped. RUN_WORKERS sets the number of processes
(default 10)."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import json
import subprocess
import sys
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
import config                                                      # noqa: E402

config.TRAP_POWER_W = float(os.environ.get("LATTICE_POWER_W", config.TRAP_POWER_W))      # of each lattice beam in this process and in its workers (stage lattice)
import numpy as np                                                 # noqa: E402
from core import clouds as CL, d1, ensemble as EN, free as F, keep, lindblad as LB, optimize as O, parameters as par, pumping as PU, search as SE, stretched as ST          # noqa: E402

RESULTS, UNITS = os.path.join(HERE, "results"), os.path.join(HERE, "units")
CLOUD10 = os.path.join(os.path.dirname(HERE), "10_trajectories", "results")
WORKERS = int(os.environ.get("RUN_WORKERS", "10"))
CAMPAIGN = "chapter 17"
PAIRS = ("along", "D2 along", "across", "normal")                  # of the clouds: the first pair on both lines, the second one at its best angle, and the second one in a
SCHEME, LINE = {"normal": "across", "D2 along": "along"}, {"D2 along": "D2"}      # field near the normal to the fiber, at LEAST_DEG or more from the axis
CLOUD13 = os.path.join(os.path.dirname(HERE), "13_second_drive", "results")
PUMP = {"D2 along": ((1, -1), (0, 0), -15.0, 0.4)}                 # a weak line of a second drive of the EOM (core.stretched): its transition, its detuning on the axis and its
                                                                   # reduced Rabi frequency (MHz). It empties |1,-1>, which no other tone reaches on the D2 line
ANGLES = {"along": (3.0, 5.0, 7.0, 10.0, 14.0, 20.0, 30.0), "across": (30.0, 40.0, 50.0, 60.0, 70.0, 80.0), "across, linear": (70.0, 80.0, 90.0), "clock": (0.0,)}      # of the field
                                                                   # from the fiber axis, degrees, for the schemes of core.stretched
LEAST_DEG = {"normal": 60.0}
FIRST = {"D2 along": (-1000.0, -30.0, 10.0)}                       # f_A, the field and its angle where the search of a cloud starts, in place of those on the axis: on the D2
                                                                   # line the probe empties |1,0> fastest between -25 and -35 G at every distance from the axis
HOME = (1, 1)                                                      # the sublevel in which the atoms start and end, the mirror of |1,-1> of the clock pair
home = lambda pair: (1, -1) if pair == "clock" else HOME
FROM = (1.7, -1.35, 0.0, 10.0)                                     # where the searches on the axis start: Delta, the ratio, epsilon and delta_eff, with each of
AOM_MHZ = -400.0                                                   # f_A of the final clouds, of a modulator near 200 MHz. Neither repumper acts on this pair, and the searches move
                                                                   # f_A as far away as their bounds allow, for a gain of 10 to 20 percent on the axis
FROM_AOM_MHZ, FROM_G = (900.0, -1000.0), (3.0, 25.0, -3.0, -25.0)  # these shifts, which bring the F = 1 repumper near F' = 1 or far from it, and of these fields
CLOCK_G = (0.06, -0.06)                                            # the clock pair cools near zero field as well (chapter 7)
AXIS_STEPS = (0.08, 0.12, 6.0, 8.0, 15.0, 0.0, 0.2, 0.0)           # the field steps by a fifth of itself
AXIS_FREE = (0, 1, 2, 3, 4, 6)
FIELD_MIN_G = 1.5                                                  # of the searches: below it the Zeeman splitting meets the axial frequency (stage field)
FIELDS_G = tuple(round(float(b), 3) for b in sorted({*np.geomspace(0.1, 10.0, 41), *np.arange(0.3, 1.31, 0.02)}))
NUMERICS = dict(EN.FAST, levels=16, nodes=40, batch=550)
STEPS = (0.08, 0.1, 20.0, 15.0, 12.0, 0.0, 0.2, 3.0)               # of a round of the search of the cloud: Delta, the ratio, epsilon, delta_eff, f_A, R, the field, which
SEARCHED = (0, 1, 2, 3, 4, 6, 7)                                   # steps by a fifth of itself, and its angle. Those that move
QUICK = dict(EN.FAST, batch=550)                                   # of the searches of the cloud, in the block model
SEARCH_COUNT, FINAL_COUNT, ROUNDS = 1100, {"D1": 4400, "D2": 2200}, 4
FIELD_ERRORS_MG = (-20.0, -10.0, 10.0, 20.0)
CLOUD_R = (0.25, 0.08)                                             # the returned fractions of the stage tolerance beside that of the searches
CLOUD_PURITY_DB, CLOUD_FIELDS_G = (20.0, 10.0), (-3.0, -10.0, -25.0, -65.0)      # of the stages tolerance and clouds. The last field lies beyond the 50 G of the searches
ANGLE_ERRORS_DEG = (-4.0, 4.0)


def problem(pair, quick=False, **errors):
    """the problem of a cloud: with every coherence and the line of PUMP, or for the searches the block model, on the D2 line with the diagonal part of the tensor light shift"""
    line = LINE.get(pair, "D1")
    errors.setdefault("pump", None if quick else PUMP.get(pair))
    return ST.StretchedProblem(SCHEME.get(pair, pair), line, "diagonal" if quick and line == "D2" else None, coherent=not quick, **errors)


def short(s):
    """the numbers of a cloud, with the axial levels of its atoms in the home sublevel in each ring of the core, which the Raman pulse of chapter 15 reads"""
    own = s["ground"]["%d,%+d" % HOME]
    return dict({k: s[k] for k in ("n_window", "sem_window", "n_10ms", "sem", "lost_10ms", "P0", "photons", "n_t", "sem_t", "times_us")},
                ground={g: q["pop"] for g, q in s["ground"].items()}, n_ground={g: q["n"] for g, q in s["ground"].items()}, share_home=own["pop"], n_home=own["n"],
                joint_home=[[float("%.3g" % v) for v in ring] for ring in s["joint"]["%d,%+d" % HOME]])


def _log_n(p, x):
    """log <n> of one atom on the axis, or infinity where the model refuses the settings or its solver fails"""
    try:
        return float(np.log(ST.on_axis(p, x, state=home(p.scheme.name))["n_10ms"])) if p.accepts(x) else np.inf
    except LB.SolverError:
        return np.inf


def _axis(job):
    """the search from one start in the block model, whose generator is eight times faster, and the coherent model where it ends"""
    pair, angle, f_A, B = job
    p, steps = ST.StretchedProblem(pair, coherent=False), np.array(AXIS_STEPS)
    (p.lower if B > 0 else p.upper)[6] = np.sign(B) * (FIELD_MIN_G if abs(B) > FIELD_MIN_G else 0.2 * abs(B))
    steps[6] *= abs(B)
    x, value, record = SE.model_search(lambda y: _log_n(p, y), list(FROM) + [f_A, np.log10(par.R_MAX), B, angle], steps, p.lower, p.upper, rounds=10, tol=0.03, free=AXIS_FREE)
    return dict(pair=pair, angle_deg=angle, x=x.tolist(), evaluations=record["evaluations"], converged=bool(record["converged"]), block=float(np.exp(value)),
                **ST.on_axis(ST.StretchedProblem(pair), x, state=home(pair)))


def _part(name, job):
    return keep.unit(UNITS, name, [list(job), list(FROM), list(AXIS_STEPS)], lambda: _axis(job))


def axis():
    jobs = [(pair, a, f_A, B) for pair, angles in ANGLES.items() for a in angles for f_A in FROM_AOM_MHZ for B in FROM_G + (CLOCK_G if pair == "clock" else ())]
    names = ["axis_%s_%g_%g_%g" % (pair.replace(", ", "_"), a, f_A, B) for pair, a, f_A, B in jobs]
    with Pool(min(WORKERS, len(jobs))) as pool:
        waiting = [pool.apply_async(_part, (n, j)) for n, j in zip(names, jobs)]
        rows = [q.get() for q in waiting]
    O.save(RESULTS, "axis.json", dict(rows=rows))
    for r in rows:
        print("%-15s %4.0f deg  <n> = %.2e (%.2e)" % (r["pair"], r["angle_deg"], r["n_10ms"], r["block"]), np.round(r["x"], 3).tolist(), flush=True)


def best(pair, least=0.0):
    """the settings of the lowest <n> of the pair on the axis, at an angle of at least least degrees"""
    rows = [r for r in O.load(RESULTS, "axis.json")["rows"] if r["pair"] == SCHEME.get(pair, pair) and r["angle_deg"] >= least]
    return min(rows, key=lambda r: r["n_10ms"])


SEARCHED_G = tuple(s * b for s in (-1.0, 1.0) for b in (1.5, 3.0, 6.0, 10.0, 15.0, 25.0, 35.0, 50.0)) + (-65.0,)      # the fields of the stage field
FIELD_DEG = 10.0                                                   # and its angle
PURITY_DB, PHASES_DEG = (30.0, 25.0, 20.0, 15.0, 10.0), (0.0, 90.0, 180.0, 270.0)      # the extinction ratios of both beams, and the phases of the weak part, which
                                                                   # set the direction of the ellipse


def _weak(job):
    pair, x, coherent = job
    return ST.on_axis(ST.StretchedProblem(pair, coherent=coherent), x, state=home(pair))


SECOND_PATH = tuple((g, e) for g in ((1, 1), (2, 1)) for e in ((2, 0), (1, 0)))      # the transitions of the pair that sigma- light drives


def _light(job):
    pair, x, extinction, phase, off = job
    d1.COUPLINGS_OFF = SECOND_PATH if off else ()
    try:
        return ST.on_axis(ST.StretchedProblem(pair, extinction_dB=extinction, phase_deg=phase), x, state=home(pair))
    finally:
        d1.COUPLINGS_OFF = ()


def _at_field(job):
    """the search at one field and angle and at AOM_MHZ, in the block model, and the coherent model where it ends"""
    B = job
    p = ST.StretchedProblem("along", coherent=False)
    if B < 0:
        p.lower[6] = B
    x, value, record = SE.model_search(lambda y: _log_n(p, y), list(FROM) + [AOM_MHZ, np.log10(par.R_MAX), B, FIELD_DEG], np.array(AXIS_STEPS), p.lower, p.upper, rounds=10, tol=0.03,
                                       free=AXIS_FREE[:-2])
    return dict(pair="along", B_G=B, x=x.tolist(), evaluations=record["evaluations"], converged=bool(record["converged"]), block=float(np.exp(value)),
                **ST.on_axis(ST.StretchedProblem("along"), x, state=HOME))


def _field_part(name, job):
    return keep.unit(UNITS, name, [job, AOM_MHZ, list(FROM), list(AXIS_STEPS), FIELD_DEG], lambda: _at_field(job))


def field():
    with Pool(WORKERS) as pool:
        waiting = [pool.apply_async(_field_part, ("field_%g" % B, B)) for B in SEARCHED_G]
        rows = [q.get() for q in waiting]
    O.save(RESULTS, "field.json", dict(angle_deg=FIELD_DEG, rows=rows))
    for r in rows:
        print("%+6.1f G  <n> = %.2e (%.2e)" % (r["B_G"], r["n_10ms"], r["block"]), np.round(r["x"], 3).tolist(), flush=True)


def weak():
    """the coherent model and the block model, which leaves out the coherence of |2,+2> with the pair, at the settings searched for 3 G along the axis"""
    x = min((r for r in O.load(RESULTS, "field.json")["rows"] if r["B_G"] == 3.0), key=lambda r: r["n_10ms"])["x"]
    jobs = [("along", x[:6] + [B, FIELD_DEG], coherent) for B in FIELDS_G for coherent in (True, False)]
    with Pool(WORKERS) as pool:
        out = keep.unit(UNITS, "weak", jobs, lambda: pool.map(_weak, jobs, chunksize=1))
    O.save(RESULTS, "weak.json", dict(rows=[dict(pair=j[0], B_G=j[1][6], angle_deg=j[1][7], coherent=j[2], **q) for j, q in zip(jobs, out)]))


def light():
    at = {"along": buildable(best("along")["x"]), "clock": best("clock")["x"]}
    jobs = [(pair, at[pair], e, a, False) for pair in at for e, a in [(None, 0.0)] + [(e, a) for e in PURITY_DB for a in PHASES_DEG]]
    x = O.load(RESULTS, "final.json")["pairs"]["along"]["x"]                 # at the settings of the cloud, with and without the path that sigma- light opens for the pair
    test = [("along", x, e, 0.0, off) for e, off in ((None, False), (10.0, False), (10.0, True))]
    with Pool(WORKERS) as pool:
        out = keep.unit(UNITS, "light", jobs + test, lambda: pool.map(_light, jobs + test, chunksize=1))
    row = lambda j, q: dict(pair=j[0], x=j[1], extinction_dB=j[2], phase_deg=j[3], second_path=not j[4], **q)
    O.save(RESULTS, "light.json", dict(rows=[row(j, q) for j, q in zip(jobs, out)], test=[row(j, q) for j, q in zip(test, out[len(jobs):])]))


LIMITS = {"D2 along": 2}                                           # the rounds in the block model. The stage refine goes on in the model of the final clouds, and these are its steps
FINE = (0.04, 0.08, 12.0, 12.0, 0.0, 0.0, 3.0, 1.5)


def refine(pairs=("along", "D2 along")):
    """rounds of the search in the model of the final clouds and at AOM_MHZ, from the end of the search in the block model"""
    found = O.load(RESULTS, "search.json")["pairs"]
    with Pool(WORKERS) as pool:
        for pair in pairs:
            pair = pair.replace("_", " ")
            p, x = problem(pair), np.array(buildable(found[pair]["x"]), float)
            q = EN.search_rounds([p], x, np.array(FINE), [i for i in SEARCHED if i != 4], SEARCH_COUNT, CAMPAIGN + " search", pool, dict(NUMERICS, batch=SEARCH_COUNT // 5), 2,
                                 lambda k, compute: keep.unit(UNITS, "refine_%s_%d" % (pair.replace(" ", "_"), k), [x.tolist(), list(FINE), PUMP.get(pair)], compute), p.accepts, state=HOME)
            save("search.json", "pairs", {pair: dict(found[pair], refined=q, x=q["x"])})
            print(pair, np.round(q["x"], 3).tolist(), ["%.4f" % r["points"][r["best"]]["n_window"] for r in q["rounds"]], flush=True)


def buildable(x):
    """the settings x with f_A at AOM_MHZ"""
    return list(x[:4]) + [AOM_MHZ] + list(x[5:])


def first(pair):
    """where the search of the cloud starts: the detuning, the ratio, epsilon and delta_eff of the clock pair in the cloud of chapter 10, or 13 on the D2 line, with the shift of the
    acousto-optic modulator, the field and its angle of the pair on the axis"""
    x = np.array(best(pair, LEAST_DEG.get(pair, 0.0))["x"] if pair not in FIRST else [0.0] * 4 + [FIRST[pair][0], np.log10(par.R_MAX)] + list(FIRST[pair][1:]), float)
    x[:4] = O.load(CLOUD10, "optimum.json")["refinement"]["x"][:4] if pair not in LINE else next(
        r["x"] for r in O.load(CLOUD13, "final.json")["lines"]["D2"]["rows"] if r["name"].startswith("second tone"))[:4]
    return x


def search(pairs=PAIRS):
    out = {}
    with Pool(WORKERS) as pool:
        for pair in pairs:
            pair = pair.replace("_", " ")
            p, x = problem(pair, quick=True), first(pair)
            (p.lower if x[6] > 0 else p.upper)[6] = np.sign(x[6]) * FIELD_MIN_G
            p.lower[7] = LEAST_DEG.get(pair, p.lower[7])
            steps = np.array(STEPS)
            steps[6] *= abs(x[6])
            q = EN.search_rounds([p], x, steps, SEARCHED, SEARCH_COUNT, CAMPAIGN + " search", pool, QUICK, LIMITS.get(pair, ROUNDS),
                                 lambda k, compute: keep.unit(UNITS, "search_%s_%d" % (pair.replace(" ", "_"), k), [x.tolist(), steps.tolist(), list(SEARCHED)], compute), p.accepts, state=HOME)
            out[pair] = q
            print(pair, np.round(q["x"], 3).tolist(), ["%.4f" % r["points"][r["best"]]["n_window"] for r in q["rounds"]], flush=True)
    save("search.json", "pairs", out)


def save(name, key, out):
    """writes out into the dict key of results/NAME beside the entries that this run did not compute"""
    before = O.load(RESULTS, name)[key] if os.path.exists(os.path.join(RESULTS, name)) else {}
    O.save(RESULTS, name, {key: {**before, **out}})


def final(pairs=PAIRS):
    found, out = O.load(RESULTS, "search.json")["pairs"], {}
    with Pool(WORKERS) as pool:
        for pair in pairs:
            pair = pair.replace("_", " ")
            p, x, rows, count = problem(pair), buildable(found[pair]["x"]), {}, FINAL_COUNT[LINE.get(pair, "D1")]
            for name, state in (("home", HOME), ("even", EN.EVEN)):
                rows[name] = keep.unit(UNITS, "final_%s_%s" % (pair.replace(" ", "_"), name), [x, count], lambda: short(EN.evaluate(
                    p, [x], count, CAMPAIGN + " final", pool, state=state, numerics=dict(NUMERICS, batch=count // 20))[0]))
                print(pair, name, "<n> = %.4f +- %.4f, lost %.3f" % (rows[name]["n_window"], rows[name]["sem_window"], rows[name]["lost_10ms"]), flush=True)
            out[pair] = dict(x=x, **rows)
    save("final.json", "pairs", out)


def tolerance(pairs=PAIRS):
    """the clouds with an error of the field, in light of a finite purity, at the two phases of the ellipse that lie in the plane of the field, and with less returned light"""
    found, out = O.load(RESULTS, "search.json")["pairs"], {}
    errors = [(0.0, 0.0, None, 0.0, par.R_MAX)] + [(e, 0.0, None, 0.0, par.R_MAX) for e in FIELD_ERRORS_MG] + [(0.0, a, None, 0.0, par.R_MAX) for a in ANGLE_ERRORS_DEG] + [
        (0.0, 0.0, e, f, par.R_MAX) for e in CLOUD_PURITY_DB for f in (0.0, 180.0)] + [(0.0, 0.0, None, 0.0, R) for R in CLOUD_R]
    with Pool(WORKERS) as pool:
        for pair in pairs:
            pair = pair.replace("_", " ")
            x = buildable(found[pair]["x"])
            points = [(problem(pair, field_error_G=1e-3 * e, angle_error_deg=a, extinction_dB=dB, phase_deg=f), x[:5] + [float(np.log10(R))] + x[6:]) for e, a, dB, f, R in errors]

            def compute():
                cld = EN.cloud(SEARCH_COUNT, CAMPAIGN + " tolerance", NUMERICS["levels"])
                res = EN.evaluate(None, points, SEARCH_COUNT, CAMPAIGN + " tolerance", pool, state=HOME, numerics=dict(NUMERICS, batch=SEARCH_COUNT // 5), keep=True)
                pairs_ = [EN.paired(cld, b, res[0][1], s["times_us"], window=True) for s, b in res]
                return [dict(field_mG=e, angle_deg=a, extinction_dB=dB, phase_deg=f, R=R, n_window=s["n_window"], sem_window=s["sem_window"], lost_10ms=s["lost_10ms"], difference=d,
                             difference_sem=d_sem, share_home=s["ground"]["%d,%+d" % HOME]["pop"]) for (e, a, dB, f, R), (s, _), (d, d_sem) in zip(errors, res, pairs_)]
            out[pair] = keep.unit(UNITS, "tolerance_%s" % pair.replace(" ", "_"), [x, errors, SEARCH_COUNT], compute)
            print(pair, ["%+.0f mG %+.0f deg %s dB R %g: %.4f" % (r["field_mG"], r["angle_deg"], r["extinction_dB"], r["R"], r["n_window"]) for r in out[pair]], flush=True)
    save("tolerance.json", "pairs", out)


FINER = (("as in the other stages", {}), ("time step of 1 us", dict(step_us=1.0)), ("24 axial levels", dict(levels=24)), ("64 distances from the axis", dict(nodes=64)))


def second_line():
    """the cloud of the D2 line without the weak line of the second drive and with it, on the same atoms"""
    x, count = O.load(RESULTS, "final.json")["pairs"]["D2 along"]["x"], 2 * FINAL_COUNT["D2"]
    points = [(problem("D2 along", pump=None), x), (problem("D2 along"), x)]
    with Pool(WORKERS) as pool:
        rows = keep.unit(UNITS, "second_line", [x, PUMP["D2 along"], count], lambda: [{k: v for k, v in short(s).items() if k != "joint_home"} for s in EN.evaluate(
            None, points, count, CAMPAIGN + " second line", pool, state=HOME, numerics=dict(NUMERICS, batch=count // 20))])
    O.save(RESULTS, "second_line.json", dict(x=x, pump=PUMP["D2 along"], rows=[dict(q, line=b) for q, b in zip(rows, (False, True))]))
    for q, b in zip(rows, ("without", "with")):
        print("%-7s the second line <n> = %.4f +- %.4f, |1,-1> holds %.4f with <n> = %.2f" % (b, q["n_window"], q["sem_window"], q["ground"]["1,-1"], q["n_ground"]["1,-1"] or 0.0), flush=True)


IMPURE = {"D2 along": [(dB, f, line) for dB, line in ((20.0, False), (15.0, True), (15.0, False)) for f in (0.0, 180.0)],
          "along": [(15.0, f, True) for f in (0.0, 180.0)]}         # the extinction ratio (dB), the phase of the ellipse and whether the D2 line has its weak line


def impure(pairs=("D2 along", "along")):
    """the clouds in light of a finite purity beside those of the stage tolerance, which hold the weak line of the D2 line, on the same atoms as there"""
    found, out = O.load(RESULTS, "search.json")["pairs"], {}
    with Pool(WORKERS) as pool:
        for pair in pairs:
            pair = pair.replace("_", " ")
            x, rows = buildable(found[pair]["x"]), []
            for dB, f, line in IMPURE[pair]:
                p = problem(pair, extinction_dB=dB, phase_deg=f, **({} if line else dict(pump=None)))
                s = keep.unit(UNITS, "impure_%s_%g_%g_%d" % (pair.replace(" ", "_"), dB, f, line), [x, SEARCH_COUNT], lambda: short(EN.evaluate(
                    p, [x], SEARCH_COUNT, CAMPAIGN + " tolerance", pool, state=HOME, numerics=dict(NUMERICS, batch=SEARCH_COUNT // 20))[0]))
                rows.append(dict(extinction_dB=dB, phase_deg=f, line=line, n_window=s["n_window"], sem_window=s["sem_window"], lost_10ms=s["lost_10ms"], trapped=s["ground"]["1,-1"]))
                print("%s %g dB %3.0f deg %-7s the weak line <n> = %.4f +- %.4f, in |1,-1> %.3f" % (pair, dB, f, "with" if line else "without", s["n_window"], s["sem_window"], rows[-1]["trapped"]), flush=True)
            out[pair] = rows
    save("impure.json", "pairs", out)


def numerics():
    """the final cloud of the pair along the fiber on the D1 line with one numerical parameter finer at a time"""
    x, count = O.load(RESULTS, "final.json")["pairs"]["along"]["x"], FINAL_COUNT["D2"]
    with Pool(WORKERS) as pool:
        rows = [dict(name=name, **keep.unit(UNITS, "numerics_%d" % k, [x, change, count], lambda: {q: s[q] for s in EN.evaluate(
            problem("along"), [x], count, CAMPAIGN + " numerics", pool, state=HOME, numerics=dict(NUMERICS, batch=count // 20, **change)) for q in ("n_window", "sem_window", "n_10ms", "sem", "lost_10ms")}))
            for k, (name, change) in enumerate(FINER)]
    O.save(RESULTS, "numerics.json", dict(rows=rows))
    for r in rows:
        print("%-28s <n> = %.4f +- %.4f, lost %.3f" % (r["name"], r["n_window"], r["sem_window"], r["lost_10ms"]), flush=True)


STEP_COUNT, STEPS_US = {"along": 17600, "D2 along": 8800}, (2.0, 1.0)      # of the stage step


def step(pairs=("along", "D2 along")):
    """the final clouds of the pair along the fiber on both lines at the time step of the other stages and at half of it. The two runs draw their random numbers at other times, so
    that their errors are independent"""
    out = {}
    with Pool(WORKERS) as pool:
        for pair in pairs:
            pair = pair.replace("_", " ")
            x, count = O.load(RESULTS, "final.json")["pairs"][pair]["x"], STEP_COUNT[pair]
            out[pair] = [dict(step_us=us, atoms=count, **keep.unit(UNITS, "step_%s_%g" % (pair.replace(" ", "_"), us), [x, count], lambda: {q: s[q] for s in EN.evaluate(
                problem(pair), [x], count, CAMPAIGN + " step", pool, state=HOME, numerics=dict(NUMERICS, step_us=us, batch=count // 40)) for q in ("n_window", "sem_window", "n_10ms", "sem", "lost_10ms")}))
                for us in STEPS_US]
            print(pair, ["%g us: %.5f +- %.5f" % (r["step_us"], r["n_window"], r["sem_window"]) for r in out[pair]], flush=True)
    save("step.json", "pairs", out)


WEAKER_G, WEAKER_COUNT = (-20.0, -10.0), 600


def weaker():
    """the cloud of the D2 line in weaker fields, searched again at each one in the model of the final clouds, from the settings of the field before it"""
    pair, rows = "D2 along", []
    x = np.array(buildable(O.load(RESULTS, "search.json")["pairs"][pair]["x"]), float)
    with Pool(WORKERS) as pool:
        for B in WEAKER_G:
            p, start = problem(pair), [float(v) for v in x[:6]] + [B, float(x[7])]
            q = EN.search_rounds([p], start, np.array(STEPS), [i for i in SEARCHED if i not in (4, 6)], WEAKER_COUNT, CAMPAIGN + " search", pool, dict(NUMERICS, batch=WEAKER_COUNT // 5), 2,
                                 lambda k, compute: keep.unit(UNITS, "weaker_%g_%d" % (B, k), [start, list(STEPS)], compute), p.accepts, state=HOME)
            x = np.array(q["x"])
            s = keep.unit(UNITS, "weaker_final_%g" % B, [q["x"], FINAL_COUNT["D2"]], lambda: short(EN.evaluate(
                p, [np.array(q["x"])], FINAL_COUNT["D2"], CAMPAIGN + " final", pool, state=HOME, numerics=dict(NUMERICS, batch=FINAL_COUNT["D2"] // 20))[0]))
            rows.append(dict(B_G=B, x=q["x"], rounds=len(q["rounds"]), **{k: v for k, v in s.items() if k != "joint_home"}))
            print(pair, "%+.0f G" % B, "<n> = %.4f +- %.4f, |1,+1> holds %.3f" % (s["n_window"], s["sem_window"], s["share_home"]), np.round(q["x"], 3).tolist(), flush=True)
    O.save(RESULTS, "weaker.json", dict(pair=pair, search_count=WEAKER_COUNT, rows=rows))


LATTICE_W = {"D1": (0.25, 1.0, 2.0), "D2": (0.25, 1.0)}             # at 2 W on the D2 line the control meets |2,+2> -> |2',+1>, and the excited amplitudes no longer follow the
                                                                   # ground ones within a step (core.trajectories.SlavedSites)


def lattice(pairs=("D2 along", "along")):
    """the clouds of the pair along the fiber against the power of each lattice beam at the settings of 0.5 W, on the D2 line in the shallower lattice also after one round of the search. The power is a parameter of config.py, so that
    each value runs in processes that set it before anything else is imported"""
    found, out = O.load(RESULTS, "final.json")["pairs"], {}
    for pair in pairs:
        pair, rows = pair.replace("_", " "), []
        for P in LATTICE_W[LINE.get(pair, "D1")]:
            r = subprocess.run([sys.executable, os.path.abspath(__file__), "lattice_case"], capture_output=True, text=True, cwd=HERE,
                               env=dict(os.environ, LATTICE_POWER_W="%g" % P, LATTICE_CASE=json.dumps([pair, found[pair]["x"]])))
            if r.returncode:
                sys.exit(r.stderr[-2000:])
            rows.append(dict(power_W=P, **json.loads(r.stdout.strip().splitlines()[-1])))
            print(pair, "%g W" % P, "held %.4f, lost %.3f" % (rows[-1]["held"]["n_window"], rows[-1]["held"]["lost_10ms"]), "searched %.4f" % rows[-1]["searched"]["n_window"] if "searched" in rows[-1] else "", flush=True)
        out[pair] = rows
    save("lattice.json", "pairs", out)


def lattice_case():
    (pair, x), P = json.loads(os.environ["LATTICE_CASE"]), config.TRAP_POWER_W
    p, count, tag = problem(pair), FINAL_COUNT[LINE.get(pair, "D1")], "%s_P%g" % (pair.replace(" ", "_"), P)
    steps = np.array([0.06] + list(FINE[1:]))
    with Pool(WORKERS) as pool:
        final = lambda name, y: keep.unit(UNITS, "lattice_%s_%s" % (name, tag), [y, count], lambda: {k: v for k, v in short(EN.evaluate(
            p, [np.array(y)], count, CAMPAIGN + " final", pool, state=HOME, numerics=dict(NUMERICS, batch=count // 12))[0]).items() if k != "joint_home"})
        out = dict(held=final("held", x))
        if pair in LINE and P < 0.5:                                    # on the D2 line the settings of 0.5 W fail in a shallower lattice
            q = EN.search_rounds([p], np.array(x, float), steps, [i for i in SEARCHED if i != 4], WEAKER_COUNT, CAMPAIGN + " search", pool, dict(NUMERICS, batch=WEAKER_COUNT // 3), 1,
                                 lambda k, compute: keep.unit(UNITS, "lattice_%s_%d" % (tag, k), [x, steps.tolist()], compute), p.accepts, state=HOME)
            out.update(x=q["x"], searched=final("searched", q["x"]))
    print(json.dumps(out))


def _across():
    """in a worker: the field tilts in the plane across the polarization e of the lattice light, so that J.e of the tensor light shift is J_y at every tilt"""
    from core import structure
    before, J2 = structure.tensor_operator, float(structure.J2 * (structure.J2 + 1))
    square = J2 * np.eye(len(structure.JZ_D2)) - structure.JZ_D2 @ structure.JZ_D2 - structure.JX_D2 @ structure.JX_D2
    structure.tensor_operator = lambda tensor="full", tilt=0.0: (3 * square - J2 * np.eye(len(square))) / float(structure.J2 * (2 * structure.J2 - 1)) if tensor == "full" else before(tensor, tilt)


def plane():
    """the final cloud of the D2 line with the field tilted in the plane across the polarization of the lattice, and not in the plane that contains it"""
    x, count = O.load(RESULTS, "final.json")["pairs"]["D2 along"]["x"], FINAL_COUNT["D2"]
    with Pool(WORKERS, initializer=_across) as pool:
        q = keep.unit(UNITS, "plane", [x, count], lambda: {k: v for k, v in short(EN.evaluate(
            problem("D2 along"), [np.array(x)], count, CAMPAIGN + " final", pool, state=HOME, numerics=dict(NUMERICS, batch=count // WORKERS))[0]).items() if k != "joint_home"})
    O.save(RESULTS, "plane.json", dict(x=x, across=q))
    print("<n> = %.4f +- %.4f, lost %.3f" % (q["n_window"], q["sem_window"], q["lost_10ms"]), flush=True)


def reading():
    """<n> that the Raman pulse of chapter 15 reads on the atoms of each final cloud in the home sublevel. The transition |1,+1> -> |2,+1> is the mirror of |1,-1> -> |2,-1>"""
    from core import raman as R
    A, pts, out = O.load(os.path.join(os.path.dirname(HERE), "15_raman_thermometry", "results"), "design.json")["budget"]["pulse_area"], R.sample_points(), {}
    for pair, q in O.load(RESULTS, "final.json")["pairs"].items():
        f = R.finite_points(*R.joint_cloud({"1,-1": q["home"]["joint_home"]}), A, np.concatenate([-pts, pts]))
        out[pair] = dict(nbar_R=R.reach_points(f[:len(pts)], f[len(pts):], 0.0)["nbar_R"], nbar=q["home"]["n_10ms"])
        print("%-9s the pulse reads %.4f, <n> = %.4f" % (pair, out[pair]["nbar_R"], out[pair]["nbar"]), flush=True)
    O.save(RESULTS, "reading.json", dict(pairs=out))


def clouds():
    """the pair along the fiber in other fields: a search of the cloud at each field, held, with the angle left free, from the settings of the best cloud"""
    found, out = O.load(RESULTS, "search.json")["pairs"]["along"]["x"], {}
    with Pool(WORKERS) as pool:
        for B in CLOUD_FIELDS_G:
            p, x = ST.StretchedProblem("along", coherent=False), np.array(found, float)
            p.lower[6] = min(p.lower[6], B)
            x[4], x[6] = AOM_MHZ, B
            q = EN.search_rounds([p], x, np.array(STEPS), [i for i in SEARCHED if i != 6], SEARCH_COUNT, CAMPAIGN + " search", pool, QUICK, 2,
                                 lambda k, compute: keep.unit(UNITS, "clouds_%g_%d" % (B, k), [x.tolist(), list(STEPS)], compute), p.accepts, state=HOME)
            last = q["rounds"][-1]
            out["%g" % B] = dict(q, best=last["points"][last["best"]])
            print("%+.1f G" % B, np.round(q["x"], 3).tolist(), ["%.4f" % r["points"][r["best"]]["n_window"] for r in q["rounds"]], flush=True)
    save("clouds.json", "fields", out)


D2_FIELDS_G = (-3.0, -10.0, -20.0, -35.0)                          # of the stage strength on the D2 line, at the other settings of its cloud


def strength():
    """the clouds of the pair along the fiber against the field in the model of the final clouds: on the D1 line at the settings that the stage clouds found at each field, and on
    the D2 line at the settings of its cloud"""
    found, clouds_, out = O.load(RESULTS, "search.json")["pairs"], O.load(RESULTS, "clouds.json")["fields"], {}
    turned = lambda B: [v if i != 6 else B for i, v in enumerate(buildable(clouds_["%g" % -B]["x"]))]          # the same settings in the field turned around
    points = {"along": [(float(B), buildable(q["x"])) for B, q in clouds_.items()] + [(B, turned(B)) for B in (3.0, 10.0)],
              "D2 along": [(B, buildable(found["D2 along"]["x"])[:6] + [B, found["D2 along"]["x"][7]]) for B in D2_FIELDS_G]}
    with Pool(WORKERS) as pool:
        for pair, rows in points.items():
            p, count, out[pair] = problem(pair), FINAL_COUNT[LINE.get(pair, "D1")], []
            p.lower[6] = min([p.lower[6]] + [B for B, _ in rows])
            for B, x in rows:
                q = keep.unit(UNITS, "strength_%s_%g" % (pair.replace(" ", "_"), B), [x, count], lambda: short(EN.evaluate(
                    p, [x], count, CAMPAIGN + " final", pool, state=HOME, numerics=dict(NUMERICS, batch=count // 20))[0]))
                out[pair].append(dict(B_G=B, x=x, **{k: v for k, v in q.items() if k != "joint_home"}))
                print(pair, "%+.0f G" % B, "<n> = %.4f +- %.4f, |1,+1> holds %.3f" % (q["n_window"], q["sem_window"], q["share_home"]), flush=True)
    O.save(RESULTS, "strength.json", dict(pairs=out))


WEAK_LINE = PUMP["D2 along"]


def _across_axis(job):
    """as _axis on the D2 line, without and with the weak line of the second drive on |1,-1>"""
    pair, angle, f_A, B, weak = job
    p, steps = ST.StretchedProblem(pair, "D2", "diagonal", coherent=False, pump=WEAK_LINE if weak else None), np.array(AXIS_STEPS)
    (p.lower if B > 0 else p.upper)[6] = np.sign(B) * FIELD_MIN_G
    steps[6] *= abs(B)
    x, value, record = SE.model_search(lambda y: _log_n(p, y), list(FROM) + [f_A, np.log10(par.R_MAX), B, angle], steps, p.lower, p.upper, rounds=10, tol=0.03, free=AXIS_FREE)
    full = ST.StretchedProblem(pair, "D2", pump=WEAK_LINE if weak else None)
    return dict(pair=pair, angle_deg=angle, weak_line=weak, x=x.tolist(), evaluations=record["evaluations"], block=float(np.exp(value)),
                **(ST.on_axis(full, x, state=HOME) if full.accepts(x) else {}))                      # the model refuses two tones near a two-photon resonance that it treats as incoherent


def _across_part(name, job):
    return keep.unit(UNITS, name, [list(job), list(FROM), list(AXIS_STEPS)], lambda: _across_axis(job))


PROBE_OUT = tuple(((1, 1), e) for e in ((2, 0), (1, 0), (0, 0)))       # the transitions of |1,+1> that the sigma- part of a probe polarized across the field drives


def _probe_out(job):
    """one atom on the axis at the settings of a search in linear light, with or without the transitions PROBE_OUT"""
    line, x, off = job
    d1.COUPLINGS_OFF = PROBE_OUT if off else ()
    try:
        return ST.on_axis(ST.StretchedProblem("across, linear", line), x, state=HOME)["n_10ms"]
    finally:
        d1.COUPLINGS_OFF = ()


def across():
    """the second pair on the D2 line for one atom on the axis against the angle of the field, then its cloud in linear light from its best settings there"""
    jobs = [(pair, a, f_A, B, weak) for pair in ("across", "across, linear") for a in ANGLES[pair] for f_A in FROM_AOM_MHZ for B in (25.0, -25.0, -10.0) for weak in (False, True)]
    with Pool(WORKERS) as pool:
        waiting = [pool.apply_async(_across_part, ("across_%s_%g_%g_%g_%d" % (j[0].replace(", ", "_"), *j[1:]), j)) for j in jobs]
        rows, pairs = [r for r in (q.get() for q in waiting) if "n_10ms" in r], {}
        for name in ("across, linear",):
            start = min((r for r in rows if r["pair"] == name), key=lambda r: r["n_10ms"])
            make = lambda **q: ST.StretchedProblem(start["pair"], "D2", pump=WEAK_LINE if start["weak_line"] else None, **q)
            quick, p, x, steps, tag = make(tensor="diagonal", coherent=False), make(), np.array(start["x"], float), np.array(STEPS), "across_cloud"
            steps[6] *= abs(x[6])
            q = EN.search_rounds([quick], x, steps, SEARCHED, SEARCH_COUNT, CAMPAIGN + " search", pool, QUICK, 5,
                                 lambda k, compute: keep.unit(UNITS, "%s_%d" % (tag, k), [x.tolist(), steps.tolist(), start["weak_line"]], compute), p.accepts, state=HOME)
            s = keep.unit(UNITS, tag + "_final", [q["x"], FINAL_COUNT["D2"]], lambda: {k: v for k, v in short(EN.evaluate(
                p, [np.array(q["x"])], FINAL_COUNT["D2"], CAMPAIGN + " final", pool, state=HOME, numerics=dict(NUMERICS, batch=FINAL_COUNT["D2"] // 20))[0]).items() if k != "joint_home"})
            pairs[name] = dict(pair=start["pair"], weak_line=start["weak_line"], x=q["x"], rounds=[r["points"][r["best"]]["n_window"] for r in q["rounds"]], **s)
            print(name, np.round(q["x"], 3).tolist(), np.round(pairs[name]["rounds"], 4).tolist(), "<n> = %.4f +- %.4f, |1,+1> holds %.3f" % (s["n_window"], s["sem_window"], s["share_home"]), flush=True)
        normal = lambda q: min((r for r in q if r["pair"] == "across, linear" and r["angle_deg"] == 90.0 and not r.get("weak_line")), key=lambda r: r["n_10ms"])["x"]
        cases = [(line, normal(q), off) for line, q in (("D1", O.load(RESULTS, "axis.json")["rows"]), ("D2", rows)) for off in (False, True)]
        test = keep.unit(UNITS, "across_test", cases, lambda: pool.map(_probe_out, cases, chunksize=1))
    O.save(RESULTS, "across.json", dict(axis=rows, pairs=pairs, test=[dict(line=line, x=x, without=off, n_10ms=n) for (line, x, off), n in zip(cases, test)]))


def headline():
    """the cloud that the figure of the chapters on the first page quotes, that of the D2 line"""
    q = O.load(RESULTS, "final.json")["pairs"]["D2 along"]["home"]
    O.save(RESULTS, "headline.json", dict(n_10ms=q["n_10ms"], sem=q["sem"], P0_10ms=q["P0"], start="default", what="D2 line, stretched pair"))


# impure light with settings of its own -------------------------------------------------------------------------------------------------------------
OWN_DB, OWN_CLOUDS = (20.0, 15.0, 10.0, None), 4                   # the extinction ratios (None for pure light), and the clouds with atoms of their own at each of the two phases of the ellipse
OWN_STEPS = {"stretched": (0.06, 0.08, 20.0, 12.0, 1.0, 1.5, 5.0, 0.15), "clock": (0.06, 0.08, 20.0, 5.0, 20.0, 0.2, 5.0, 0.2)}          # Delta, the ratio, epsilon, delta_eff, then the field, its angle and
                                                                   # the weak line of the stretched pair (detuning, log10 of its Rabi frequency), or f_A, the field and the pump of the clock pair
OWN_ERRORS_MG = (-10.0, 10.0)                                      # of the field, for the stretched pair at 10 dB
OWN_PHASES = (0.0, 180.0, 90.0, 225.0, 270.0, 315.0)               # of the ellipse (degrees): the two of the searches, and further ones for the clouds of the stretched pair at 10 dB
OWN_MOVES = (("power", 10.0), ("power", -10.0), ("probe", 10.0), ("probe", -10.0), ("weak", 30.0), ("weak", -30.0), ("angle", 2.0), ("angle", -2.0), ("laser", 3.0), ("laser", -3.0))          # one setting of the stretched pair at 10 dB moved: powers (percent, the first of the laser with every tone), the angle of the field (degrees), the frequency of the laser (MHz)
OWN_FIELDS_G = (50.0, 40.0, 30.0, 20.0)                            # fields for the pair, each with a search
OWN_FINE = 8                                                       # the clouds of the stretched pair at 10 dB at each phase, for each number of axial levels
OWN_FAR = {"D2 stretched": [[1.58, -1.07, 14.7, -6.1, -50.0, 5.9, 26.0, -0.12]],          # further starts: at the bound of the field, and with the AOM at 241 MHz, the constant light that chapter 38 finds
           "D2 clock": [[1.741, -1.088, 11.464, -14.563, -240.946, 3.082, -7.683, -0.128]]}


def own_point(case, dB, phase, y, error_mG=0.0):
    """(problem, coordinates, home sublevel) of a pair at one of the two phases of the ellipse, with the returned fraction at its limit and f_A of the stretched pair at AOM_MHZ, with an error of the field"""
    R = float(np.log10(par.R_MAX))
    if case.endswith("clock"):
        p = PU.PumpProblem(case[:2], "eom", field_error_G=1e-3 * error_mG, extinction_dB=dB, angles_deg=((0, 0), (90, 90))[phase])
        p.scheme = F.clock(2)
        return p, list(y[:5]) + [R] + list(y[5:]), (1, -1)
    pump = ((1, -1), (0, 0), float(y[6]), float(10 ** y[7])) if case.startswith("D2") else None
    return ST.StretchedProblem("along", case[:2], field_error_G=1e-3 * error_mG, extinction_dB=dB, phase_deg=OWN_PHASES[phase], pump=pump), list(y[:4]) + [AOM_MHZ, R] + list(y[4:6]), HOME


def own_start(case):
    """the settings of pure light, and the box"""
    if case.endswith("clock"):
        x, p = CL.design("D2 tone"), PU.PumpProblem("D2", "eom")
        keep_ = [0, 1, 2, 3, 4, 6, 7, 8]
        return [float(x[k]) for k in keep_], [float(p.lower[k]) for k in keep_], [float(p.upper[k]) for k in keep_]
    x = O.load(RESULTS, "search.json")["pairs"]["D2 along" if case.startswith("D2") else "along"]["x"]
    y, low, high = list(x[:4]) + list(x[6:]), [1.0, -2.0, -280.0, -300.0, -50.0, 0.0], [2.6, 0.0, 600.0, 300.0, 50.0, 30.0]
    if case.startswith("D2"):
        return y + [PUMP["D2 along"][2], float(np.log10(PUMP["D2 along"][3]))], low + [-200.0, -2.0], high + [200.0, 1.0]
    return y, low, high


def _own(job):
    """the estimate of core.level_rates for one phase, or nan where the model refuses the settings, also when two tones that it treats as incoherent lie near a two-photon resonance"""
    from core import level_rates as LR
    case, dB, phase, y = job
    try:
        p, x, _ = own_point(case, dB, phase, y)
        if not p.accepts(x):
            return np.nan
        return min(float(LR.Estimate(p, x, **F.COARSE).mean()), 5.0)
    except (ValueError, np.linalg.LinAlgError):
        return np.nan


def _own_cloud(args):
    from core.lattices import Serial
    key, (case, dB, phase, y, k, *error) = args

    def compute():
        p, x, state = own_point(case, dB, phase, y, *error)
        s = EN.evaluate(p, [x], SEARCH_COUNT, CAMPAIGN + " own %d" % k, Serial(), state=state, numerics=dict(EN.FAST_TENSOR, batch=10 * SEARCH_COUNT))[0]
        return dict({n: float(s[n]) for n in ("n_window", "lost_10ms", "P0", "photons")}, home=float(s["ground"]["%d,%+d" % state]["pop"]), n_t=[float(v) for v in s["n_t"]], times_us=[float(v) for v in s["times_us"]])
    return keep.unit(UNITS, key, [list(y), dB, phase, k, SEARCH_COUNT] + error, compute)


def said(dB):
    return "pure" if dB is None else "%g" % dB


def phases(dB):
    return (0,) if dB is None else (0, 1)


def own(only=("",)):
    """the settings of each pair searched for each extinction ratio, from the lowest of those of pure light, of the purities before and of OWN_FAR, then once more from the lowest of all, and their clouds"""
    from core.search import descent
    cases = [c for c in ("D2 stretched", "D2 clock", "D1 stretched") if c.startswith(only[0].replace("_", " "))]
    out = {}
    with Pool(WORKERS) as pool:
        def values(case, dB, points):
            v = pool.map(_own, [(case, dB, phase, list(map(float, y))) for y in points for phase in phases(dB)], chunksize=1)
            return np.reshape(v, (len(points), -1)).mean(axis=1)
        for case in cases:
            pure, low, high = own_start(case)
            steps, found = OWN_STEPS[case.split(" ")[1]][:len(pure)], {}
            for turn in (0, 1):
                for dB in OWN_DB:
                    starts = [pure] + OWN_FAR.get(case, []) + [q["y"] for q in found.values()]

                    def compute():
                        v = values(case, dB, starts)
                        k = int(np.nanargmin(v))
                        if turn and v[k] > 0.93 * found[dB]["n"]:
                            return dict(found[dB])
                        y, f, record = descent(lambda points: np.log(values(case, dB, points)), starts[k], low, high, steps, rounds=20)
                        return dict(y=y.tolist(), n=float(np.exp(f)), held=float(v[0]), start=float(v[k]), evaluations=record["evaluations"])
                    q = keep.unit(UNITS, "own_%s_%s_%d" % (case.replace(" ", "_"), said(dB), turn), [starts, dB, low, high, list(steps), "accepted settings"], compute)
                    if dB not in found or q["n"] < found[dB]["n"]:
                        found[dB] = q
                    print("%s, %s dB, turn %d: %.4f with the settings of pure light, %.4f with those of the start, %.4f searched" % (case, said(dB), turn, q["held"], q["start"], q["n"]), np.round(q["y"], 3).tolist(), flush=True)
            out[case] = found
        jobs = [("own_cloud_%s_%s_%d_%d" % (case.replace(" ", "_"), said(dB), phase, k), (case, dB, phase, q["y"], k)) for case, rows in out.items() for dB, q in rows.items() for phase in phases(dB) for k in range(OWN_CLOUDS)]
        got = dict(zip([j[0] for j in jobs], pool.map(_own_cloud, jobs, chunksize=1)))
        whole = {case: pool.map(_own_cloud, [("own_whole_%s_%d" % (case.replace(" ", "_"), k), (case, None, 0, rows[None]["y"], k)) for k in range(2)], chunksize=1) for case, rows in out.items()}          # the share of the atoms at home
        errs = {case: {e: [c["n_window"] for c in pool.map(_own_cloud, [("own_error_%s_%g_%d_%d" % (case.replace(" ", "_"), e, phase, k), (case, 10.0, phase, rows[10.0]["y"], k, e)) for phase in (0, 1) for k in range(2)], chunksize=1)] for e in OWN_ERRORS_MG}
                for case, rows in out.items() if "stretched" in case}
        further = {case: {p: [c["n_window"] for c in pool.map(_own_cloud, [("own_phase_%s_%d_%d" % (case.replace(" ", "_"), p, k), (case, 10.0, p, rows[10.0]["y"], k)) for k in range(2)], chunksize=1)] for p in range(2, len(OWN_PHASES))}
                   for case, rows in out.items() if "stretched" in case}
    done = {}
    for case, rows in out.items():
        done[case] = []
        for dB, q in rows.items():
            q_ = [[got["own_cloud_%s_%s_%d_%d" % (case.replace(" ", "_"), said(dB), phase, k)] for k in range(OWN_CLOUDS)] for phase in phases(dB)]
            n = np.array([[c["n_window"] for c in part] for part in q_])
            row = dict(extinction_dB=dB, y=q["y"], estimate=q["n"], held=q["held"], n_window=float(n.mean()), phases=n.mean(axis=1).tolist(), sem_window=float(n.mean(axis=0).std(ddof=1) / np.sqrt(OWN_CLOUDS)),          # the phases of one number hold the same atoms and are one sample
                       lost_10ms=float(np.mean([c["lost_10ms"] for part in q_ for c in part])))
            if dB is None:
                row.update(home=float(np.mean([c["home"] for c in whole[case]])), photons=float(np.mean([c["photons"] for c in whole[case]])), times_us=whole[case][0]["times_us"], n_t=np.mean([c["n_t"] for c in whole[case]], axis=0).tolist())
            if dB == 10.0 and case in errs:
                row["errors"] = [dict(field_mG=e, n_window=float(np.mean(v)), sem_window=float(np.std(v, ddof=1) / np.sqrt(len(v)))) for e, v in errs[case].items()]
                row["further_phases"] = [dict(phase_deg=OWN_PHASES[p], n_window=float(np.mean(v))) for p, v in further[case].items()]
                print("   at further phases", [(e["phase_deg"], round(e["n_window"], 4)) for e in row["further_phases"]], flush=True)
                print("   in a field that errs", [(e["field_mG"], round(e["n_window"], 4)) for e in row["errors"]], flush=True)
            done[case].append(row)
            same = [([(0, 0, 1 / len(phases(v)))] * len(phases(v)), [[got["own_cloud_%s_%s_%d_%d" % (case.replace(" ", "_"), said(v), phase, k)] for k in range(OWN_CLOUDS)] for phase in phases(v)]) for v in rows if len(phases(v)) == len(phases(dB))]
            row["sem_window"] = F.alike(same) * row["n_window"] / np.sqrt(OWN_CLOUDS)          # from the samples of the pair with as many phases, since four of them alone say little
            print("%s, %s dB: %.4f +- %.4f, the phases" % (case, said(dB), row["n_window"], row["sem_window"]), np.round(row["phases"], 4).tolist(), flush=True)
    save("own.json", "pairs", done)


def own_moved(y, parameter, by):
    """these settings of the stretched pair with one of them moved (OWN_MOVES)"""
    z, half = list(y), 0.5 * float(np.log10(1 + by / 100)) if parameter in ("power", "probe", "weak") else by
    for i in dict(power=(0, 7), probe=(1,), weak=(7,), angle=(5,), laser=(2,))[parameter]:
        z[i] += half
    return z


def _own_fine_cloud(args):
    """_own_cloud with 24 axial levels in place of 16"""
    from core.lattices import Serial
    key, (case, dB, phase, y, k) = args

    def compute():
        p, x, state = own_point(case, dB, phase, y)
        s = EN.evaluate(p, [x], SEARCH_COUNT, CAMPAIGN + " own %d" % k, Serial(), state=state, numerics=dict(EN.FAST_TENSOR, levels=24, batch=10 * SEARCH_COUNT))[0]
        return {n: float(s[n]) for n in ("n_window", "lost_10ms", "P0")}
    return keep.unit(UNITS, key, [list(y), dB, phase, k, SEARCH_COUNT, 24], compute)


def _own_even_cloud(args):
    """_own_cloud from an even spread over the eight ground sublevels"""
    from core.lattices import Serial
    key, (case, dB, phase, y, k) = args

    def compute():
        p, x, _ = own_point(case, dB, phase, y)
        s = EN.evaluate(p, [x], SEARCH_COUNT, CAMPAIGN + " own %d" % k, Serial(), state=EN.EVEN, numerics=dict(EN.FAST_TENSOR, batch=10 * SEARCH_COUNT))[0]
        return dict({n: float(s[n]) for n in ("n_window", "lost_10ms", "P0")}, n_t=[float(v) for v in s["n_t"]], times_us=[float(v) for v in s["times_us"]])
    return keep.unit(UNITS, key, [list(y), dB, phase, k, SEARCH_COUNT, "even"], compute)


def own_even():
    """the stretched pair in pure light and at 10 dB from an even spread over the ground sublevels, two clouds for each phase, and the transitions that its tones meet"""
    y = {r["extinction_dB"]: r["y"] for r in O.load(RESULTS, "own.json")["pairs"]["D2 stretched"]}
    jobs = [(dB, ("own_even_%s_%d_%d" % (said(dB), phase, k), ("D2 stretched", dB, phase, y[dB], k))) for dB in (10.0, None) for phase in phases(dB) for k in range(2)]
    with Pool(WORKERS) as pool:
        got = pool.map(_own_even_cloud, [j for _, j in jobs], chunksize=1)
    out = {said(dB): dict(n_window=float(np.mean([g["n_window"] for g, (d, _) in zip(got, jobs) if d == dB])), clouds=[g["n_window"] for g, (d, _) in zip(got, jobs) if d == dB],
                          times_us=got[0]["times_us"], n_t=np.mean([g["n_t"] for g, (d, _) in zip(got, jobs) if d == dB], axis=0).tolist()) for dB in (10.0, None)}
    out["near"] = near(y[10.0])
    print(out, flush=True)
    save("own_even.json", "pairs", {"D2 stretched": out})


def near(y, dB=None):
    """the detuning (MHz) of the control from |2,+2> -> |2',+2>, from |2,0> -> |2',+1> and of the weak line from |1,0> -> |1',+1>, on the axis at an antinode, and the distances of the probe from the two
    transitions of |1,-1> next to it"""
    p, x, _ = own_point("D2 stretched", dB, 0, y)
    s = p.settings(x)
    S, f = p.tilted(s.B_G, s.tilt).S, {t.name: t.f_MHz for t in s.fixed}
    off = lambda tone, g, e: float(np.real(f[tone] - S.frequency(g, e, 0.0)))
    return dict(control_22=off("control", (2, 2), (2, 2)), control_20=off("control", (2, 0), (2, 1)), line_10=off("dark-state pump", (1, 0), (1, 1)), probe=[off("probe", (1, -1), e) for e in ((1, -1), (1, 0))])


def own_fields():
    """the stretched pair at 10 dB and in pure light with the field held at each of OWN_FIELDS_G and every other setting searched, and its clouds. Each search starts from the lowest of four settings: those of the field
    before, the same and those of 50 G with the control and the weak line moved to the transitions |2,+2> -> |2',+2> and |1,0> -> |1',+1>, and those of the first search in pure light"""
    from core.search import descent
    own = {r["extinction_dB"]: r["y"] for r in O.load(RESULTS, "own.json")["pairs"]["D2 stretched"]}
    pure, low, high = own_start("D2 stretched")
    steps, out = OWN_STEPS["stretched"], {}

    def followed(y, field):
        """the settings y in another field, with both tones as far from their transitions as in 50 G"""
        z = list(y)
        z[4], want = float(np.sign(y[4])) * field, near(own[10.0])
        for _ in range(8):
            q = near(z)
            z[0], z[6] = float(np.log10(max(10 ** z[0] - (q["control_22"] - want["control_22"]), 3.0))), z[6] - (q["line_10"] - want["line_10"])
        return z
    with Pool(WORKERS) as pool:
        def values(dB, points):
            v = pool.map(_own, [("D2 stretched", dB, phase, list(map(float, y))) for y in points for phase in phases(dB)], chunksize=1)
            return np.log(np.reshape(v, (len(points), -1)).mean(axis=1))
        rows = {}
        for dB in (10.0, None):
            y = own[dB]
            for field in OWN_FIELDS_G:
                sign = float(np.sign(y[4]))
                l, h = list(low), list(high)
                l[4], h[4] = sorted((sign * field - 1e-6, sign * field + 1e-6))
                starts = [np.clip(z, l, h).tolist() for z in (list(y[:4]) + [sign * field] + list(y[5:]), followed(y, field), followed(own[dB], field), pure[:4] + [sign * field] + pure[5:])]

                def compute():
                    v = values(dB, starts)
                    k = int(np.nanargmin(v))
                    z, f, record = descent(lambda points: values(dB, points), starts[k], l, h, steps, rounds=16)
                    return dict(y=z.tolist(), n=float(np.exp(f)), starts=np.exp(v).tolist(), evaluations=record["evaluations"])
                q = keep.unit(UNITS, "own_field_%s_%g" % (said(dB), field), [starts, dB, l, h, list(steps), "second rule"], compute)
                y = q["y"]
                rows[dB, field] = q
                print("%s dB, %g G: %.4f" % (said(dB), field, q["n"]), np.round(y, 3).tolist(), "the starts", np.round(q["starts"], 4).tolist(), {k: np.round(v, 1).tolist() for k, v in near(y).items()}, flush=True)
        jobs = [((dB, field), ("own_field_cloud_%s_%g_%d_%d" % (said(dB), field, phase, k), ("D2 stretched", dB, phase, q["y"], k))) for (dB, field), q in rows.items() for phase in phases(dB) for k in range(2 if dB else 4)]
        got = pool.map(_own_moved_cloud, [j for _, j in jobs], chunksize=1)
    for (dB, field), q in rows.items():
        n = [c["n_window"] for c, (o, _) in zip(got, jobs) if o == (dB, field)]
        out.setdefault(said(dB), {})["%g" % field] = dict(q, clouds=n, n_window=float(np.mean(n)), sem_window=float(np.std(n, ddof=1) / np.sqrt(len(n))), near=near(q["y"]))
        print("%s dB, %g G: %.4f in the clouds (estimate %.4f)" % (said(dB), field, np.mean(n), q["n"]), np.round(n, 4).tolist(), flush=True)
    save("own_fields.json", "pairs", {"D2 stretched": out})


def _own_off_cloud(args):
    """_own_cloud without the transition |2,+2> -> |2',+2>, by which the pi part of the control empties |2,+2>, or for a name with _10 without |1,0> -> |1',+1>, by which the weak line empties |1,0>"""
    d1.COUPLINGS_OFF = ((((1, 0), (1, 1)) if "_10_" in args[0] else ((2, 2), (2, 2))),)
    return _own_cloud(args)


def _own_rates_cloud(args):
    """a cloud of _own_cloud in which the control on |2,+2> -> m' = +1 acts as a rate and a light shift, so that |1,0> and |2,+2> form no dark state (chapter 27)"""
    from core.lattices import Serial
    key, (case, dB, phase, y, k) = args
    held = d1.CoherentModel.coherent_coupling

    def compute():
        d1.CoherentModel.coherent_coupling = lambda model, j, g, e, probe, control: held(model, j, g, e, probe, control) and not (j == control and g == (2, 2) and e[1] == 1)
        try:
            p, x, state = own_point(case, dB, phase, y)
            p.secular = False                                      # the model would refuse this resonance as incoherent
            s = EN.evaluate(p, [x], SEARCH_COUNT, CAMPAIGN + " own %d" % k, Serial(), state=state, numerics=dict(EN.FAST_TENSOR, batch=10 * SEARCH_COUNT))[0]
        finally:
            d1.CoherentModel.coherent_coupling = held
        return {n: float(s[n]) for n in ("n_window", "lost_10ms", "P0")}
    return keep.unit(UNITS, key, [list(y), dB, phase, k, SEARCH_COUNT, "rates"], compute)


def own_off():
    """the stretched pair at 10 dB without each of these transitions and without the coherence of the second dark state, and the detuning of the first from the control in 50 G and at the settings of pure light"""
    q = O.load(RESULTS, "own.json")["pairs"]["D2 stretched"]
    y, pure = next(r["y"] for r in q if r["extinction_dB"] == 10.0), own_start("D2 stretched")[0]
    with Pool(WORKERS) as pool:
        jobs = lambda name: [("%s_%d_%d" % (name, phase, k), ("D2 stretched", 10.0, phase, y, k)) for phase in (0, 1) for k in range(2)]
        got, rates = pool.map(_own_off_cloud, jobs("own_off"), chunksize=1), pool.map(_own_rates_cloud, jobs("own_rates"), chunksize=1)
        line = pool.map(_own_off_cloud, jobs("own_off_10"), chunksize=1)
    far = [ST.closed_form(*own_point("D2 stretched", None, 0, z)[:2])["detuning_22_MHz"] for z in (y, pure)]
    out = dict(clouds=[c["n_window"] for c in got], n_window=float(np.mean([c["n_window"] for c in got])), detuning_MHz=far[0], detuning_pure_MHz=far[1], rates=float(np.mean([c["n_window"] for c in rates])), without_line=float(np.mean([c["n_window"] for c in line])))
    print(out, flush=True)
    save("own_off.json", "pairs", {"D2 stretched": out})


def own_levels():
    """the stretched pair at 10 dB with 16 and with 24 axial levels, OWN_FINE clouds with atoms of their own at each of the two phases"""
    y = next(q["y"] for q in O.load(RESULTS, "own.json")["pairs"]["D2 stretched"] if q["extinction_dB"] == 10.0)
    out = {}
    with Pool(WORKERS) as pool:
        for levels, one, name in ((24, _own_fine_cloud, "own_fine"), (16, _own_cloud, "own_cloud")):
            got = pool.map(one, [("%s_D2_stretched_10_%d_%d" % (name, phase, k), ("D2 stretched", 10.0, phase, y, k)) for k in range(OWN_FINE) for phase in (0, 1)], chunksize=1)
            n = np.array([c["n_window"] for c in got])
            out[str(levels)] = dict(n_window=float(n.mean()), sem_window=float(n.std(ddof=1) / np.sqrt(len(n))), clouds=n.tolist())
            print("%d levels: %.4f +- %.4f" % (levels, n.mean(), out[str(levels)]["sem_window"]), np.round(n, 4).tolist(), flush=True)
    save("own_levels.json", "levels", out)


def _own_moved_cloud(args):
    """_own_cloud for a setting that is moved by hand: the weak line may then come closer than SECULAR_MIN_MHZ to a two-photon resonance with the probe, which joins |2,+2> and |2,-2> alone"""
    d1.SECULAR_MIN_MHZ = 3.0
    return _own_cloud(args)


def own_moves():
    """the stretched pair at 10 dB with one of its settings moved, a cloud at each of the two phases"""
    y = next(q["y"] for q in O.load(RESULTS, "own.json")["pairs"]["D2 stretched"] if q["extinction_dB"] == 10.0)
    jobs = [("own_move_%s_%g_%d" % (parameter, by, phase), ("D2 stretched", 10.0, phase, own_moved(y, parameter, by), 0)) for parameter, by in OWN_MOVES for phase in (0, 1)]
    with Pool(WORKERS) as pool:
        got = pool.map(_own_moved_cloud, jobs, chunksize=1)
    rows = [dict(parameter=parameter, by=by, phases=[got[2 * i + phase]["n_window"] for phase in (0, 1)]) for i, (parameter, by) in enumerate(OWN_MOVES)]
    for q in rows:
        print("%s %+g: " % (q["parameter"], q["by"]), np.round(q["phases"], 4).tolist(), flush=True)
    save("own_moves.json", "pairs", {"D2 stretched": rows})


STAGES = dict(axis=axis, field=field, weak=weak, light=light, search=search, refine=refine, final=final, tolerance=tolerance, second_line=second_line, own=own, own_moves=own_moves, own_levels=own_levels, own_off=own_off, own_even=own_even, own_fields=own_fields, impure=impure, numerics=numerics, step=step, clouds=clouds, strength=strength, weaker=weaker, lattice=lattice, plane=plane, across=across, reading=reading, headline=headline)

if __name__ == "__main__":
    if sys.argv[1:] in (["-h"], ["--help"]):
        sys.exit(print(__doc__))
    if sys.argv[1:] == ["lattice_case"]:
        lattice_case()
        sys.exit()
    for name in sys.argv[1:] or list(STAGES):
        print(name, flush=True)
        if ":" in name:
            name, arg = name.split(":")
            STAGES[name]((arg,))
        else:
            STAGES[name]()
