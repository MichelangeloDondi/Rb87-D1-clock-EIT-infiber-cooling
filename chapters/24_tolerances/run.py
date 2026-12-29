"""The computations of chapter 24. Each stage writes a file in results/, which plots.py and checks.py read:

    python run.py knobs         results/knobs.json     the two designs of the D2 line with one knob of the laboratory moved at a time (core.bench)
    python run.py tuning        results/tuning.json    a laboratory that starts from errors of every knob and scans one knob after the other
    python run.py apparatus     results/apparatus.json the same designs over draws of the properties of the apparatus that are not measured
    python run.py scatter       results/scatter.json   the stretched pair over the same draws in a field that scatters more
    python run.py impure        results/impure.json    both pairs of the D2 line over the same draws with an extinction ratio down to 10 dB, with the settings that chapter 17 finds for each ratio
    python run.py optimized     results/optimized.json the configurations of the D2 line over the same draws, with every setting of the light and the field searched again for each apparatus: both pairs of 87Rb
                                                       in the light of one laser and in that of AOMs alone, and 85Rb in the light of AOMs
    python run.py crossed       results/optimized.json the settings of every apparatus tested against those that the stage optimized found for the others, with two further searches from the best of them
    python run.py shielded      results/shielded.json  the stretched pairs in the same apparatus with a field that repeats from run to run, and crossed_shielded and crossed_single the same test for them and for the cases of the stage single
    python run.py single        results/single.json    the same configurations with one property of the apparatus changed at a time
    python run.py finer         results/single.json    three further clouds for the cases that the first pages show from here, for their errors
    python run.py finer_optimized results/optimized.json the same for the stage optimized
    python run.py drives        results/drives.json    both pairs in the light of one EOM against the drive of the AOM of the returned beam, with every other setting optimized for it
    python run.py now           results/now.json       the stretched pair with the AOM driven at 135 MHz, as for the clock pair, in more atoms, with the course of the cooling in time, and the clock pair in a field that errs
    python run.py pulses        results/pulses.json    the Raman pulses of chapters 36 and 41 in the same draws and with the same properties changed one at a time, each with every setting optimized
    python run.py crossed_pulses results/pulses.json   every case of the stage pulses against the settings of all others, with a further search where one of them is better
    python run.py finer_pulses  results/pulses.json    three further clouds for the cases that change one condition, or all of them, and with finer_pulses:sets for the 32 apparatus
    python run.py elsewhere_pulses results/elsewhere_pulses.json five configurations of the pulses in four cases, searched from settings anywhere in their range
    python run.py shared        results/shared.json    the configurations and the pulses in clouds of further sizes, whose atoms share their sites, and with every condition of the stage single changed at once for one atom in a
                                                       site and for 1e5 atoms
    python run.py first         results/first.json     the clock pair in the light of one EOM near 4 G for other returned fractions in impure light, with every setting searched for each, and under a changed condition in the settings
                                                       of the ideal ones
    python run.py headline      results/headline.json  the median of these draws for the design to build now, for the first page

The clouds are in the model with every coherence. Every cloud is stored in units/ and read back by a run that was stopped. RUN_WORKERS sets the number of processes (default 10).
In the stage apparatus the lattice and the start are parameters of config.py, so that each draw has a process of its own, which sets them before core loads."""
import json
import os
import pickle
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from dataclasses import replace
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
import config                                                      # noqa: E402

DRAW = json.loads(os.environ.get("APPARATUS_DRAW", "null"))        # the apparatus of this process (stage apparatus)
if DRAW and "isotope" in DRAW:
    config.ISOTOPE = int(DRAW["isotope"])
if DRAW:
    config.TRAP_POWER_W, config.MODE_RADIUS_UM = DRAW["power_W"], DRAW["radius_um"]
    config.STARTS = dict(config.STARTS, default=(DRAW["T_uK"], 0.17 * DRAW["T_uK"]))
import numpy as np                                                 # noqa: E402
from scipy.stats import norm, qmc                                  # noqa: E402
from core import bench as BE, clouds as CL, d1, ensemble as EN, keep, modes as M, optimize as O, pumping as PU, stretched as ST          # noqa: E402
from core.collisions import Partners                               # noqa: E402

RESULTS, UNITS = os.path.join(HERE, "results"), os.path.join(HERE, "units")
WORKERS = int(os.environ.get("RUN_WORKERS", "10"))
CAMPAIGN = "chapter 24"
CLOUDS = ("D2 tone", "D2 stretched")
COUNT = 880
MOVES = {"laser frequency": (-6.0, -2.0, 2.0, 6.0), "laser power": (-10.0, -4.0, 4.0, 10.0), "first drive, frequency": (-25.0, -10.0, 10.0, 25.0), "first drive, power": (-30.0, -10.0, 10.0, 30.0),
         "second drive, frequency": (-6.0, -2.0, 2.0, 6.0), "second drive, power": (-60.0, -25.0, 25.0, 60.0)}
FIELD_MG = {"D2 tone": (-1000.0, -200.0, 200.0, 1000.0), "D2 stretched": (-20.0, -7.0, 7.0, 20.0)}


class _Serial:
    """the map of a pool in this process"""

    def map(self, f, jobs, chunksize=1):
        return [f(j) for j in jobs]


def cloud(name, errors, part, count=COUNT):
    """a cloud with these errors of the knobs, in this process, with the mean n of each atom between 7 and 10 ms for the paired differences"""
    x = CL.design(name)

    def compute():
        s, r = EN.evaluate(BE.bench(name, errors), [x], count, CAMPAIGN, _Serial(), state=CL.home(name), numerics=dict(CL.numerics(name), batch=count), keep=True)[0]
        return dict(CL.short(s, name), window=[round(float(v), 6) if np.isfinite(v) else None for v in r["window"]])
    return keep.unit(UNITS, part, [x.tolist(), sorted(errors.items()), count], compute)


def _knob(job):
    name, knob, error, part = job
    q = cloud(name, {knob: error} if knob else {}, part)
    print(name, knob, "%+g: %.4f +- %.4f" % (error, q["n_window"], q["sem_window"]), flush=True)
    return q


def knobs(names=CLOUDS):
    names = [n.replace("_", " ") for n in names]
    jobs = []
    for name in names:
        tag = name.replace(" ", "_")
        jobs.append((name, "", 0.0, "knob_%s_none" % tag))
        for k, (knob, values) in enumerate(list(MOVES.items()) + [("field along the fiber", FIELD_MG[name])]):
            jobs += [(name, knob, e, "knob_%s_%d_%g" % (tag, k, e)) for e in values]
    with Pool(WORKERS) as pool:
        done = pool.map(_knob, jobs, chunksize=1)
    out, window = {}, lambda q: dict(window=np.array([np.nan if v is None else v for v in q["window"]]))
    for name in names:
        cld = EN.cloud(COUNT, CAMPAIGN, CL.numerics(name)["levels"], "default")
        base = next(q for q, j in zip(done, jobs) if j[0] == name and not j[1])
        plain, rows = {k: v for k, v in base.items() if k != "window"}, {}
        for q, (n, knob, error, _) in zip(done, jobs):
            if n == name and knob:
                change = EN.paired(cld, window(q), window(base), base["times_us"], window=True)
                rows.setdefault(knob, []).append(dict({k: v for k, v in q.items() if k != "window"}, error=error, change=float(change[0]), change_sem=float(change[1])))
        out[name] = dict(base=plain, knobs=rows)
    before = O.load(RESULTS, "knobs.json")["clouds"] if os.path.exists(os.path.join(RESULTS, "knobs.json")) else {}
    O.save(RESULTS, "knobs.json", dict(count=COUNT, clouds={**before, **out}))


# a laboratory that finds the settings: it starts from errors of every knob and scans one knob after the other ------------------------------------
TUNE_COUNT = 660
SCANS = (("laser power", 10.0), ("first drive, frequency", 12.0), ("laser power", 5.0), ("first drive, frequency", 6.0), ("second drive, frequency", 4.0), ("first drive, power", 20.0), ("laser frequency", 2.0))
ERRORS = {"first drive, frequency": 20.0, "laser power": -15.0, "first drive, power": 30.0, "laser frequency": 3.0, "second drive, frequency": -6.0, "second drive, power": 60.0,
          "field along the fiber": 10.0}


def _tune(job):
    name, errors, part = job
    return cloud(name, errors, part, TUNE_COUNT)


def best(values, n):
    """the value of a knob with the lowest <n>: the minimum of a parabola through ln <n>, or the lowest point if the parabola has none within the scan"""
    a, b, _ = np.polyfit(values, np.log(n), 2)
    low = -b / (2 * a) if a > 0 else np.inf
    return float(low) if min(values) <= low <= max(values) else float(values[int(np.argmin(n))])


def tuning(names=CLOUDS):
    names = [n.replace("_", " ") for n in names]
    now, out = {n: dict(ERRORS) for n in names}, {n: [] for n in names}
    with Pool(WORKERS) as pool:
        for i, (knob, step) in enumerate(SCANS):
            grid = {n: [now[n][knob] + k * step for k in (-2, -1, 0, 1, 2)] for n in names}
            jobs = [(n, {**now[n], knob: v}, "tune_%s_%d_%d" % (n.replace(" ", "_"), i, k)) for n in names for k, v in enumerate(grid[n])]
            res = pool.map(_tune, jobs, chunksize=1)
            for n in names:
                q = [a for a, j in zip(res, jobs) if j[0] == n]
                row = dict(knob=knob, before=dict(now[n]), values=grid[n], n=[a["n_window"] for a in q], sem=[a["sem_window"] for a in q])
                now[n][knob] = row["found"] = best(grid[n], row["n"])
                out[n].append(row)
                print(n, knob, "%.4f at %+.1f, moved to %+.1f" % (row["n"][2], grid[n][2], row["found"]), ["%.4f" % v for v in row["n"]], flush=True)
        last = pool.map(_tune, [(n, dict(now[n]), "tune_%s_last" % n.replace(" ", "_")) for n in names], chunksize=1)
    O.save(RESULTS, "tuning.json", dict(count=TUNE_COUNT, errors=ERRORS, clouds={n: dict(scans=out[n], errors=now[n], n=q["n_window"], sem=q["sem_window"]) for n, q in zip(names, last)}))
    print("tuned", {n: "%.4f +- %.4f" % (q["n_window"], q["sem_window"]) for n, q in zip(names, last)}, flush=True)


# the properties of the apparatus that are not measured: their ranges, uniform unless a mean and a standard deviation are named ------------------
DRAWS, ATOMS, PHASES, NUMERICS = 32, 440, 2, dict(nodes=28, levels=16, step_us=2.0)
FIELD_SD_MG = {"D2 tone": 50.0, "D2 stretched": 5.0}


RANGES = {"unknown": dict(R=(0.08, 0.5), dB=(18.0, 35.0), share=(0.0, 0.03)), "coupled": dict(R=(0.35, 0.5), dB=(25.0, 35.0), share=(0.0, 0.003)),          # before and after work on the coupling
          "impure": dict(R=(0.08, 0.5), dB=(10.0, 35.0), share=(0.0, 0.03))}


def draws(name, ranges="unknown", count=DRAWS, field_sd_mG=None):
    """the properties of each of count apparatus, from a scrambled Sobol sequence: the returned fraction R (uniform in its logarithm), the extinction ratio of both beams and the angles of
    their ellipses, the share of LP02 in every beam, the power of the lattice, the radius of the mode, the radial temperature of the start, the field, the partners in a site and the power
    of the cooling light at the atoms over the one asked for. field_sd_mG is the standard deviation of the error of the field, that of FIELD_SD_MG by default"""
    k, sd = RANGES[ranges], field_sd_mG or FIELD_SD_MG[name]
    u = qmc.Sobol(11, seed=24).random(2 ** int(np.ceil(np.log2(DRAWS))))[:count]
    z = norm.ppf(np.clip(u, 1e-6, 1 - 1e-6))
    return [dict(R=float(k["R"][0] * (k["R"][1] / k["R"][0]) ** q[0]), dB=float(k["dB"][0] + (k["dB"][1] - k["dB"][0]) * q[1]), angles=[float(180 * q[2]), float(180 * q[3])], share=float(k["share"][1] * q[4]),
                 power_W=float(0.5 * (1 + 0.08 * g[5])), radius_um=float(18.2 + 1.6 * q[6]), T_uK=float(100 + 100 * q[7]), field_mG=float(sd * g[8]), partners=float(5 * q[9]),
                 light=float(1 + 0.1 * g[10])) for q, g in zip(u, z)]


def problem(name, q):
    """the problem of a design with the polarizations and the field of the apparatus q"""
    if name == "D2 tone":
        return PU.PumpProblem("D2", "eom", extinction_dB=q["dB"], angles_deg=tuple(q["angles"]), field_error_G=1e-3 * q["field_mG"])
    return ST.StretchedProblem("along", "D2", None, field_error_G=1e-3 * q["field_mG"], extinction_dB=q["dB"], phase_deg=2 * q["angles"][0], pump=CL.WEAK_LINE)


def light(name, q):
    """the tones that a laboratory sets for the design in the lattice of the study, with the polarizations, the power, the mode and the returned light of the apparatus q"""
    x = CL.design(name)
    if name == "D2 tone":
        p = CL.problem(name)
        s = p.settings(x)
        tones = PU.elliptical(s.tones(p.model_at(s.B_G))[0], q["dB"], q["angles"])
    else:
        tones = problem(name, dict(q, field_mG=0.0)).settings(x).fixed
    a = np.sqrt(q["light"]) * 19.0 / q["radius_um"]
    return [replace(t, rabi0_MHz=a * t.rabi0_MHz * (np.sqrt(q["R"] / 10 ** x[5]) if t.direction < 0 else 1.0)) for t in tones]


def own_case(name, q):
    """(problem, coordinates, home sublevel) of a pair of the D2 line, "D2 clock" or "D2 stretched", in the apparatus q, with the settings that chapter 17 finds for the nearest extinction ratio
    (own.json, those of pure light above 25 dB)"""
    y = min(O.load(os.path.join(CL.CHAPTERS, "17_stretched_pair", "results"), "own.json")["pairs"][name], key=lambda r: abs((r["extinction_dB"] or 30.0) - q["dB"]))["y"]
    if name.endswith("clock"):
        return PU.PumpProblem("D2", "eom", extinction_dB=q["dB"], angles_deg=tuple(q["angles"]), field_error_G=1e-3 * q["field_mG"]), list(y[:5]) + [0.0] + list(y[5:]), (1, -1)
    p = ST.StretchedProblem("along", "D2", None, field_error_G=1e-3 * q["field_mG"], extinction_dB=q["dB"], phase_deg=2 * q["angles"][0], pump=CL.WEAK_LINE[:2] + (float(y[6]), float(10 ** y[7])))
    return p, list(y[:4]) + [float(CL.design("D2 stretched")[4]), 0.0] + list(y[4:6]), (1, 1)


def draw_case():
    """one apparatus: the cloud with the tones of the design (light), and with the tones set again to the lines and to the axial frequency of this apparatus"""
    q, name, out = DRAW, DRAW["cloud"], {}
    if q.get("own"):
        d1.SECULAR_MIN_MHZ = 3.0                                    # the weak line may stand closer to a two-photon resonance in the light of an apparatus than in a search
    for case in q.get("cases", ("held", "set again")):
        p, x, home = own_case(name, q) if q.get("own") else (problem(name, q), CL.design(name), CL.home(name))
        x = np.array(x, float)
        if case == "held":
            with open(DRAW["tones"], "rb") as f:
                tones = pickle.load(f)
            s = p.settings(x)
            s = replace(s, R=q["R"], fixed=tuple(tones))
            p.settings = lambda _, s=s: s
        p.case = case                                          # enters the identity of the problem, by which core.trajectories keeps the sites
        x[5] = np.log10(q["R"])
        p.partners = Partners(q["partners"], q["T_uK"])
        s = M.evaluate([(p, x, q["share"], q["share"])], ATOMS, CAMPAIGN, _Serial(), NUMERICS, PHASES, home)[0]
        out[case] = {k: s[k] for k in ("n_window", "sem_window", "n_10ms", "lost_10ms", "P0")}
    print(json.dumps(out))


def _draw(name, ranges, part, cases, k, q, own=False):
    """the clouds of one apparatus, in a process of its own"""
    def compute():
        tones = os.path.join(UNITS, "tones_%s_%d.pkl" % (part, k))
        if "held" in cases:
            with open(tones, "wb") as f:
                pickle.dump(light(name, q), f)
        r = subprocess.run([sys.executable, os.path.abspath(__file__), "draw_case"], stdout=subprocess.PIPE, text=True, cwd=HERE,
                           env=dict(os.environ, APPARATUS_DRAW=json.dumps(dict(q, cloud=name, tones=tones, cases=cases, **(dict(own=True) if own else {})))))
        if r.returncode:
            raise RuntimeError("draw %d of %s failed" % (k, name))
        return json.loads(r.stdout.strip().splitlines()[-1])
    res = keep.unit(UNITS, "%s_%d" % (part, k), [q, ATOMS, PHASES, sorted(NUMERICS.items())] + (["own"] if own else []), compute)
    print(name, ranges, k, ", ".join("%s %.4f" % (c, res[c]["n_window"]) for c in cases), flush=True)
    return dict(q, **{c.replace(" ", "_"): res[c] for c in cases})


def _draws(name, ranges, count, part, cases, field_sd_mG=None):
    """the clouds of count apparatus"""
    with ThreadPoolExecutor(WORKERS) as pool:
        return list(pool.map(lambda job: _draw(name, ranges, part, cases, *job), enumerate(draws(name, ranges, count, field_sd_mG))))


def apparatus(names=CLOUDS):
    os.makedirs(UNITS, exist_ok=True)
    names = [n.replace("_", " ") for n in names]
    out = {n: _draws(n, "unknown", DRAWS, "draw_" + n.replace(" ", "_"), ["held", "set again"]) for n in names}
    better = {n: _draws(n, "coupled", DRAWS // 2, "coupled_" + n.replace(" ", "_"), ["set again"]) for n in names}
    O.save(RESULTS, "apparatus.json", dict(atoms=ATOMS, phases=PHASES, field_sd_mG=FIELD_SD_MG, ranges=RANGES, clouds=out, coupled=better))


SCATTER_MG = (10.0, 20.0)                                          # of the field in the stage scatter, beside the FIELD_SD_MG of the stage apparatus


def scatter(name="D2 stretched"):
    """the stretched pair in the same apparatus with a field whose error scatters more, with the tones set again"""
    os.makedirs(UNITS, exist_ok=True)
    out = [dict(field_sd_mG=sd, clouds=_draws(name, "unknown", DRAWS, "scatter%g" % sd, ["set again"], sd)) for sd in SCATTER_MG]
    O.save(RESULTS, "scatter.json", dict(atoms=ATOMS, phases=PHASES, cloud=name, rows=out))


IMPURE_MG = (("D2 clock", 50.0), ("D2 stretched", 10.0), ("D2 stretched", 20.0))          # the pairs and the scatter of the field in the stage impure


def impure(only=()):
    """both pairs of the D2 line with the settings that chapter 17 finds for the extinction ratio of each apparatus, from 10 to 35 dB. impure:D2_stretched stores the clouds of this pair alone, for a computer with
    several nodes, and writes no results"""
    os.makedirs(UNITS, exist_ok=True)
    pairs = [q for q in IMPURE_MG if not only or q[0] == only[0].replace("_", " ")]
    jobs = [(name, "impure", "impure_%s_%g" % (name.replace(" ", "_"), sd), ["set again"], k, q, True) for k in range(DRAWS) for name, sd in pairs for q in [draws(name, "impure", DRAWS, sd)[k]]]
    with ThreadPoolExecutor(WORKERS) as pool:
        done = list(pool.map(lambda job: _draw(*job), jobs))
    if only:
        return
    rows = [dict(cloud=name, field_sd_mG=sd, clouds=[r for r, j in zip(done, jobs) if j[2] == "impure_%s_%g" % (name.replace(" ", "_"), sd)]) for name, sd in IMPURE_MG]
    O.save(RESULTS, "impure.json", dict(atoms=ATOMS, phases=PHASES, ranges=RANGES["impure"], rows=rows))


# light optimized for each apparatus -----------------------------------------------------------------------------------------------------------------------------
OWN = ("87 D2 clock, EOM", "87 D2 stretched, EOM", "87 D2 clock, AOMs", "87 D2 stretched, AOMs", "85 D2 stretched, AOMs", "87 D1 clock, EOM", "87 D1 stretched, EOM", "87 D1 clock, toned", "87 D1 stretched, toned", "85 D1 stretched, toned", "87 D2 clock, EOM, AOM for 110 MHz", "87 D2 stretched, EOM, AOM for 110 MHz", "87 D2 clock, EOM, 25 G")
# an isotope and a configuration of core.optima. The light of AOMs has no returned beam, so that R does not enter it. The third part of a name is the AOM of the returned beam, whose drive stays in its range, or the field, which stays at this value. Without it both are free
OWN_DRAWS, SCATTER_OWN_MG = 32, 10.0                               # the field scatters alike from run to run for every pair
SCATTERED = ((-1.0, 0.5), (1.0, 0.5))                              # Gauss and Hermite, in units of the scatter
MORE_ATOMS = 0.7217 / 0.2783                                       # of 85Rb than of 87Rb from the same vapor
BELOW_NEXT = {"87": 200.0, "85": 95.0}                             # MHz, the largest detuning of the control, below the next excited hyperfine level (chapter 32)


GAIN = float(os.environ.get("SEARCH_GAIN", 5e-3))                  # a search ends when a round lowers the estimate by a smaller part than this. The apparatus with the AOM for 110 MHz took 0.02


def held(name):
    """what the third part of a name of OWN holds: the field in gauss, or the range of the drive (MHz) of the AOM of the returned beam. The AOM is aligned for its drive, so that the returned fraction is the same over the whole range"""
    from core.aom import CLASSES
    last = name.split(", ")[2:]
    return {} if not last else dict(held_G=float(last[0].split()[0])) if last[0].endswith(" G") else dict(aom_range_MHz=list(CLASSES[last[0].split()[2]]))


def own_problem(name, y, q, error_mG=0.0):
    """(problem, coordinates) of a configuration of core.optima at its settings y, in the apparatus q and in a field that errs"""
    from core import free as F, optima as OP
    line, pair, light = OP.parts(name)
    more, y = dict(field_error_G=1e-3 * error_mG, extinction_dB=q["dB"]), OP.whole(name, y)
    if light in OP.FREE:
        return F.FreeProblem(OP.scheme(name), line, phase_deg=2 * q["angles"][0], **more), np.array(y)
    R = float(np.log10(q["R"]))
    if pair == "stretched":
        return ST.StretchedProblem("along", line, phase_deg=2 * q["angles"][0], pump=OP.WEAK[line] + (y[7], float(10 ** y[8])), **more), np.array(y[:5] + [R] + y[5:7])
    p = PU.PumpProblem(line, "eom", angles_deg=tuple(q["angles"]), **more)
    p.scheme, p.coherent = OP.scheme(name), True
    return p, np.array(y[:5] + [R] + y[5:])


def optimized_case():
    """one configuration in one apparatus, in a process of its own: a descent of the estimate over every setting from the best of the settings that other chapters found, and the cloud at its end"""
    from core import collisions as CO, level_rates as LR, optima as OP
    from core.search import descent
    q, name = DRAW, DRAW["cloud"]
    q["starts"] = [OP.whole(name, y) for y in q["starts"]]
    d1.SECULAR_MIN_MHZ = 3.0
    _, lower, upper, steps = OP.box(name)
    lower, upper, steps = np.array(lower, float), np.array(upper, float), np.array(steps, float)
    if name.startswith("D2") and name.endswith("AOMs"):
        upper[0] = np.log10(BELOW_NEXT[q["isotope"]])
    if q.get("aom_MHz"):
        lower[4] = upper[4] = -2 * q["aom_MHz"]
    if q.get("aom_range_MHz"):
        lower[4], upper[4] = (-2 * f for f in reversed(q["aom_range_MHz"]))
    if q.get("held_G"):
        lower[5] = upper[5] = q["held_G"]
    scatter = q["scatter_mG"]
    nodes = SCATTERED if scatter and OP.parts(name)[1] == "stretched" else ((0.0, 1.0),)          # the clock pair does not feel this field
    turns = q.get("ellipses", [q["angles"]])                       # the angles of the ellipse of both beams, or two of them whose mean stands for any
    parts = [(dict(q, angles=turn), node * scatter, share / len(turns)) for turn in turns for node, share in nodes]
    hit = (1e-3 * q["partners"] * CO.met(atoms=M.sample(M.Two(), 4000, 24, (37,))[:2]), tuple(CO.quanta(q["T_uK"]))) if q["partners"] else None

    def value(y, pairs=3, count=12, levels=(1, 3, 8)):              # with eight radii the search finds settings whose rates peak on them, and the cloud ends three times hotter
        try:
            p, x = own_problem(name, y, q)
            if hasattr(p, "accepts") and not p.accepts(x):
                return np.nan
            total = 0.0
            for one, error, share in parts:
                p, x = own_problem(name, y, one, error)
                p.struck, found = hit, []
                for a, b in M.phases(pairs) if q["share"] else ((0.0, 0.0),):
                    lattice, cooling = M.Two(q["share"], a), M.Two(q["share"], b)
                    with M.guided(lattice, cooling):
                        way, kept = M.paths(lattice, "default", count)
                        found.append((kept, LR.Estimate(p, x, "default", pairs=levels, paths=way).mean()))
                w, n = np.array(found).T
                total += share * float(w @ n / w.sum())
            return min(total, 5.0)
        except (ValueError, np.linalg.LinAlgError):
            return np.nan
    label, clouds = CAMPAIGN + (" again %d" % q["again"] if q.get("again") else ""), []
    if q.get("again"):                                             # further atoms at settings found before (stage finer)
        y = np.array(q["y"], float)
    else:
        v = [value(np.clip(y, lower, upper)) for y in q["starts"]]
        if not q["rounds"]:                                        # the estimate at given settings
            print(json.dumps(dict(values=[float(n) for n in v], finer=[] if q.get("quick") else [float(value(np.clip(y, lower, upper), 5, 24)) for y in q["starts"]])))
            return
        order = [int(i) for i in np.argsort(np.where(np.isfinite(v), v, np.inf)) if np.isfinite(v[i])]
        best, ways = order[0], order[:1]
        if q.get("aom_range_MHz") and not q.get("known"):          # a second way down from a start apart from the first one, since this AOM moves every tone of the returned beam away from where the other chapters found them
            ways += [i for i in order if np.max(np.abs((np.array(q["starts"][i]) - q["starts"][best]) / steps)) > 2][:1]
        y, n, record = min((descent(lambda points: np.log([value(y) for y in points]), np.clip(q["starts"][i], lower, upper), lower, upper, steps, rounds=q["rounds"], tol=GAIN) for i in ways), key=lambda found: found[1])
        finer = value(y, 5, 24)
        if q.get("cloudless"):                                     # the estimate alone, without the statistics of a cloud
            print(json.dumps(dict(y=y.tolist(), estimate=float(np.exp(n)), finer=finer, start=float(v[best]), adjusted=None if not np.isfinite(v[0]) else float(v[0]), evaluations=record["evaluations"])))
            return
    for one, error, share in parts:
        p, x = own_problem(name, y, one, error)
        p.secular = p.secular if not error else False
        p.partners = Partners(q["partners"], q["T_uK"]) if q["partners"] else None
        s = M.evaluate([(p, x, q["share"], q["share"])], ATOMS, label, _Serial(), dict(NUMERICS, levels=24 if q["partners"] else 16), 4, OP.home(name) if q["isotope"] == "87" else p.scheme.probe)[0]
        clouds.append((share, s))
    mean = lambda k: float(sum(w * s[k] for w, s in clouds))
    if q.get("again"):
        print(json.dumps({k: mean(k) for k in ("n_window", "lost_10ms", "P0")}))
        return
    print(json.dumps(dict(y=y.tolist(), estimate=float(np.exp(n)), finer=finer, start=float(v[best]), adjusted=None if not np.isfinite(v[0]) else float(v[0]), evaluations=record["evaluations"], n_window=mean("n_window"),
                          sem_window=float(np.sqrt(sum((w * s["sem_window"]) ** 2 for w, s in clouds))), lost_10ms=mean("lost_10ms"), P0=mean("P0"))))


DESIGN_Y = [1.719, -1.064, 24.612, 3.987, -198.247, 3.229, -4.0, -0.087]          # the settings of chapter 13, with the AOM at 99 MHz


def own_starts(name, q):
    """the settings of other chapters from which the search of a configuration starts. The first ones are those for the extinction ratio nearest to that of the apparatus, whose tones follow its lines: light that is
    adjusted and not optimized"""
    there, isotope, case = lambda chapter, file: O.load(os.path.join(os.path.dirname(HERE), chapter, "results"), file), name[:2], name[3:]
    near = lambda rows: sorted(rows, key=lambda r: abs((r["extinction_dB"] or 40.0) - (q["dB"] or 40.0)))
    if isotope == "87":
        out = [r["y"] for r in near([r for r in there("14_polarization", "equal.json")["rows"] if r["name"] == case])] + [r["y"] for r in there("14_polarization", "occupied.json")["rows"] if r["name"] == case]
    else:
        out = []
    if case.endswith("toned"):                                     # with the tone that shifts the two sublevels: chapter 34 for the clock pair, chapter 33 for the stretched one
        rows = there("34_cooling_channels", "toned.json")["87"]["rows"] if "clock" in case else there("33_aom_light", "vapors.json")[isotope]["D1 stretched"]["rows"]
        return [r["x"] for r in near([r for r in rows if not r["partners"] and not r.get("scatter_mG")]) + [r for r in rows if r["partners"] or r.get("scatter_mG")]][:8]
    if case.endswith("AOMs"):
        pair, rows = case.split(",")[0].replace("clock", "clock 2"), []
        for file, found in (("alike_%s_%s.json" % (isotope, pair.replace(" ", "_")), lambda f: f["rows"]), ("alike.json", lambda f: f.get(isotope, {}).get(pair, {}).get("rows", []))):          # one pair alone, or all of them
            if not rows and os.path.exists(os.path.join(os.path.dirname(HERE), "33_aom_light", "results", file)):
                rows = found(there("33_aom_light", file))
        out += [r["x"][:9] for r in near([r for r in rows if not r["partners"]]) + [r for r in rows if r["partners"]]]
        from core.optima import with_lines
        return out[:6] + with_lines(case, out[:6])[6:] + out[6:]
    returned = [r for r in there("16_light_powers", "returned.json")["rows"] if r["name"] == case]
    return out + [r["y"] for r in sorted(returned, key=lambda r: abs(np.log(r["R"] / q["R"])))[:4]] + ([DESIGN_Y] if case == "D2 clock, EOM" else [])


def neighbors(name, k, q, key):
    """for a configuration whose AOM has a range: the settings followed to a drive in this range from the best one (stage drives), and those that the stage single finds with this AOM, from the nearest extinction ratio on"""
    rows = lambda file: O.load(RESULTS, file) if os.path.exists(os.path.join(RESULTS, file)) else {}
    if key == "shielded":                                          # the light of the same apparatus in the field that scatters
        path = os.path.join(UNITS, "optimized_%s_%s.json" % (tag_of(name), k))
        found = rows("optimized.json")["clouds"].get(name, {}).get(str(k)) or (json.load(open(path, encoding="utf-8"))["value"] if os.path.exists(path) else None)
        return [found["y"]] if found else []
    if key == "shared":                                            # the settings of the cases of the stage single
        return [r["y"] for r in rows("single.json")["clouds"][name].values()]
    if not held(name):
        return []
    if "held_G" in held(name):                                     # the settings of chapter 14 in this field, from the nearest returned fraction and extinction ratio on
        rows = O.load(os.path.join(os.path.dirname(HERE), "14_polarization", "results"), "high_field.json")["rows"]
        return [r["y"] for r in sorted(rows, key=lambda r: (abs(np.log(r["R"] / q["R"])), abs((r["extinction_dB"] or 40.0) - (q["dB"] or 40.0)))) if r["tag"] == "held"]
    low, high = held(name)["aom_range_MHz"]
    followed = sorted((r for r in rows("drives.json").get("rows", []) if r["pair"] == name.split()[2].rstrip(",") and low <= r["drive_MHz"] <= high), key=lambda r: r["estimate"])
    found = rows("single.json").get("clouds", {}).get(name, {})
    if key == "single":                                            # the settings of the other cases as well: with a quarter of the light returned a search from the first starts alone ended above that for 15 percent
        near = [found[c]["y"] for c in ([k] if k in found else []) + [c for c in found if c != k]]
    else:
        near = [r["y"] for r in sorted(found.values(), key=lambda r: abs((r["dB"] or 40.0) - (q["dB"] or 40.0)))[:4]]
    return [r["y"] for r in followed[:2]] + near


def taken_over(name, k, key):
    """the row of the same configuration with an AOM of any frequency in the same apparatus, where its drive lies in the range of the AOM: the best light of the wider box is the best one in this box as well"""
    path = os.path.join(RESULTS, key + ".json")
    if "aom_range_MHz" not in held(name) or not os.path.exists(path):
        return None
    low, high = held(name)["aom_range_MHz"]
    r = O.load(RESULTS, key + ".json")["clouds"].get(", ".join(name.split(", ")[:2]), {}).get(str(k))
    return r if r and low <= -0.5 * r["y"][4] <= high else None


def _own(name, k, q, key):
    """one configuration (of OWN) in the apparatus q, in a process of its own and kept in units/"""
    if taken_over(name, k, key):
        return taken_over(name, k, key)
    case = ", ".join(name[3:].split(", ")[:2])
    q = dict(q, partners=q["partners"] * MORE_ATOMS) if name.startswith("85") else q
    near = neighbors(name, k, q, key)
    q = dict(q, isotope=name[:2], cloud=case, starts=near + own_starts(name[:3] + case, q)[:3 if key != "single" and len(near) > 2 else None], rounds=8, **({"known": True} if key != "single" and len(near) > 2 else {}), **held(name), **({"weak_line": True} if case == "D2 stretched, AOMs" else {}))

    def compute():
        r = subprocess.run([sys.executable, os.path.abspath(__file__), "optimized_case"], stdout=subprocess.PIPE, text=True, cwd=HERE, env=dict(os.environ, APPARATUS_DRAW=json.dumps(q)))
        if r.returncode:
            raise RuntimeError("%s in the apparatus %s failed" % (name, k))
        return json.loads(r.stdout.strip().splitlines()[-1])
    r = keep.unit(UNITS, "%s_%s_%s" % (key, name.replace(" ", "_").replace(",", ""), k), [{n: v for n, v in q.items() if n != "starts"}, ATOMS], compute)          # the starts may grow with the results of other chapters
    print("%s, %s: %.4f, estimate %.4f, with the light adjusted alone %.4f" % (name, k, r["n_window"], r["estimate"], r["adjusted"] or np.nan), flush=True)
    return dict({n: v for n, v in q.items() if n not in ("starts", "rounds", "cloud", "isotope")}, **r)


def _owns(names, cases, key, file, **more):
    """the configurations in each of the cases {name: apparatus}, all side by side. FARM_PART = 0/3 computes every third one and writes no results"""
    names = [n for n in OWN if names is None or n.replace(" ", "_").replace(",", "") in (names if isinstance(names, str) else names[0]).split("+")]
    mine, parts = (int(v) for v in os.environ.get(keep.PART, "0/1").split("/"))
    jobs = [(n, k, q, key) for k, q in cases.items() for n in names]
    with ThreadPoolExecutor(int(os.environ.get("OWN_WORKERS", WORKERS))) as pool:
        got = list(pool.map(lambda job: _own(*job), jobs[mine::parts]))
    if parts > 1:
        return
    before = O.load(RESULTS, file)["clouds"] if os.path.exists(os.path.join(RESULTS, file)) else {}
    O.save(RESULTS, file, dict(atoms=ATOMS, clouds={**before, **{n: {str(k): r for (m, k, _, _), r in zip(jobs, got) if m == n} for n in names}}, **more))


def optimized(only=None):
    """the configurations of OWN over the first OWN_DRAWS apparatus of the stage impure"""
    _owns(only, {k: dict(q, scatter_mG=SCATTER_OWN_MG) for k, q in enumerate(draws("D2 clock", "impure", OWN_DRAWS, SCATTER_OWN_MG))}, "optimized", "optimized.json")


OTHER_MINIMUM = {"87 D2 stretched, EOM": (5, 8.0), "87 D2 stretched, AOMs": (5, 25.0)}          # the setting that tells the two minima of the stretched pair apart, and its least distance: the field (G) or the detuning of the pump (MHz)
SHIELDED = ("87 D2 stretched, EOM", "87 D2 stretched, AOMs", "85 D2 stretched, AOMs", "87 D1 stretched, EOM", "87 D1 stretched, toned", "85 D1 stretched, toned")          # the pairs that the scatter of the field moves
tag_of = lambda name: name.replace(" ", "_").replace(",", "")


def _apparatus(scatter_mG):
    return {k: dict(q, scatter_mG=scatter_mG) for k, q in enumerate(draws("D2 clock", "impure", OWN_DRAWS, SCATTER_OWN_MG))}


def shielded(only=None):
    """the stretched pairs of OWN in the same apparatus with a field that repeats from run to run, as in a magnetic shield, with every setting searched again. The clock pairs keep their values, since they do not feel this field"""
    _owns(only or ("+".join(tag_of(n) for n in SHIELDED),), _apparatus(0.0), "shielded", "shielded.json")


def _crossed(name, k, q, found, key):
    """the row of the apparatus k after a comparison of its settings with those of every other one: two searches start from the two best of them all that lie apart, the own ones included, since a search from settings of the same
    estimate may end lower. The stretched pair in the light of one EOM has minima in two fields, near 50 G and near 35 G, and that with independent tones at two detunings of its pump, near -55 MHz and near -10 MHz. No descent goes
    from one to the other, so that a further search starts from the best settings at the other minimum. The settings that one apparatus gains here may help another one: the row counts how often it was compared"""
    turn = int(found[k].get("crossed", 0)) + 1
    q = dict(q, partners=q["partners"] * MORE_ATOMS) if name.startswith("85") else q
    q = dict(q, isotope=name[:2], cloud=", ".join(name[3:].split(", ")[:2]), **held(name))
    from core import optima as OP
    every = [found[k]["y"]] + [r["y"] for j, r in found.items() if j != k] + ([OP.whole(q["cloud"], y) for y in OP.KNOWN.get(q["cloud"], [])] if name.startswith("87") else [])

    def case(starts, **more):
        r = subprocess.run([sys.executable, os.path.abspath(__file__), "optimized_case"], stdout=subprocess.PIPE, text=True, cwd=HERE, env=dict(os.environ, APPARATUS_DRAW=json.dumps(dict(q, starts=starts, **more))))
        if r.returncode:
            raise RuntimeError("%s in the apparatus %s failed" % (name, k))
        return json.loads(r.stdout.strip().splitlines()[-1])

    def compute():
        v = np.array(case(every, rounds=0, quick=True)["values"], float)
        best, whole, steps, ways = int(np.nanargmin(v)), [np.array(OP.whole(q["cloud"], y), float) for y in every], np.array(OP.box(q["cloud"])[3], float), []
        for i in np.argsort(np.where(np.isfinite(v), v, np.inf)):
            if len(ways) < 2 and np.isfinite(v[i]) and all(np.max(np.abs(whole[i] - whole[j]) / steps) > 2 for j in ways):
                ways.append(int(i))
        if name in OTHER_MINIMUM:
            place, far = OTHER_MINIMUM[name]
            there = [i for i, y in enumerate(every) if abs(y[place] - every[best][place]) > far and v[i] < 1.6 * v[best]]
            ways += [min(there, key=lambda i: v[i])] if there else []
        ends = [case([every[i]], rounds=16, known=True, cloudless=True) for i in dict.fromkeys(ways)]
        out, end = dict(own=float(v[0]), best=float(v[best]), ends=[[r["start"], r["estimate"], r["y"][5]] for r in ends]), min(ends, key=lambda r: r["estimate"], default=None)
        return dict(out, row=case([end["y"]], rounds=1, known=True)) if end and end["estimate"] < 0.98 * v[0] else out
    r = keep.unit(UNITS, "%s_%s_%s%s" % (key, tag_of(name), k, "_%d" % turn if turn > 1 else ""), [q, every, ATOMS], compute)
    print("%s, %s: estimate %.4f, at the best settings of the others %.4f%s" % (name, k, r["own"], r["best"], ", and %.4f after a further search, with a cloud at %.4f in place of %.4f" % (r["row"]["estimate"], r["row"]["n_window"], found[k]["n_window"]) if "row" in r else ""), flush=True)
    better = "row" in r and r["row"]["estimate"] < 0.98 * found[k]["estimate"]
    return dict({a: v for a, v in found[k].items() if not better or a not in ("clouds", "first")}, **(r["row"] if better else {}), crossed=turn)


def crossed(only=None, file="optimized.json", scatter_mG=SCATTER_OWN_MG):
    """the settings of every apparatus tested against those of the 31 others, for each configuration of the stage optimized, so that no optimum is a local one that another apparatus shows. crossed:NAME takes one of them. The stage
    runs until no apparatus gains"""
    d = O.load(RESULTS, file)
    names = [n for n in d["clouds"] if only is None or tag_of(n) in only[0].split("+")]
    mine, parts = (int(v) for v in os.environ.get(keep.PART, "0/1").split("/"))
    jobs = [(n, str(k), q, d["clouds"][n], "crossed" if file == "optimized.json" else "crossed_shielded") for k, q in _apparatus(scatter_mG).items() for n in names]
    with ThreadPoolExecutor(int(os.environ.get("OWN_WORKERS", WORKERS))) as pool:
        got = list(pool.map(lambda job: _crossed(*job), jobs[mine::parts]))
    if parts > 1:
        return
    d = O.load(RESULTS, file)
    for (n, k, _, _, _), r in zip(jobs, got):
        d["clouds"][n][k] = r
    O.save(RESULTS, file, d)


def crossed_shielded(only=None):
    """the same for the stage shielded"""
    crossed(only, "shielded.json", 0.0)


IDEAL = dict(R=0.5, dB=None, angles=[0.0, 0.0], share=0.0, power_W=0.5, radius_um=19.0, T_uK=200.0, field_mG=0.0, partners=0.0, light=1.0, scatter_mG=0.0)
SINGLE = {"ideal": {}, "20 dB": dict(dB=20.0), "10 dB": dict(dB=10.0), "R 0.25": dict(R=0.25), "R 0.15": dict(R=0.15), "LP02 1 percent": dict(share=0.01), "LP02 3 percent": dict(share=0.03), "1e4 atoms": dict(partners=1.4),
          "1e5 atoms": dict(partners=14.0), "10 mG": dict(scatter_mG=10.0), "100 uK": dict(T_uK=100.0), "all": dict(R=0.25, dB=15.0, share=0.01, partners=1.4, scatter_mG=10.0)}          # the numbers of atoms are those of 87Rb


def single(only=None):
    """the configurations of OWN in the apparatus of the study with one property changed at a time, and with several of them together"""
    _owns(only, {k: dict(IDEAL, **q, **({"ellipses": [[0.0, 0.0], [90.0, 90.0]]} if q.get("dB") else {})) for k, q in SINGLE.items()}, "single", "single.json", properties=SINGLE)


def crossed_single(only=None):
    """the cases of the stage single tested in the way of the stage crossed, against the settings of the other cases and those of every apparatus"""
    d, sets = O.load(RESULTS, "single.json"), O.load(RESULTS, "optimized.json")["clouds"]
    names = [n for n in d["clouds"] if n in sets and (only is None or tag_of(n) in only[0].split("+"))]
    mine, parts = (int(v) for v in os.environ.get(keep.PART, "0/1").split("/"))
    jobs = [(n, c, dict(IDEAL, **q, **({"ellipses": [[0.0, 0.0], [90.0, 90.0]]} if q.get("dB") else {})), {**d["clouds"][n], **{"set %s" % k: r for k, r in sets[n].items()}}, "crossed_single") for n in names for c, q in SINGLE.items()]
    with ThreadPoolExecutor(int(os.environ.get("OWN_WORKERS", WORKERS))) as pool:
        got = list(pool.map(lambda job: _crossed(*job), jobs[mine::parts]))
    if parts > 1:
        return
    for (n, c, _, _, _), r in zip(jobs, got):
        d["clouds"][n][c] = r
    O.save(RESULTS, "single.json", d)


AGAIN = 3                                                          # of the stage finer, the further clouds for each case


def shown_alone(name):
    """the cases of the stage single whose clouds a figure of the first pages takes from here. The others stand in chapters 14, 16, 19, 32, 33 and 37 with more atoms"""
    if name == "87 D2 clock, EOM, AOM for 110 MHz":                # the rows of the clock pair with an AOM of any frequency
        return ()
    if name == "87 D2 stretched, EOM, AOM for 110 MHz":            # the other cases have more atoms in the stage now
        return ("10 mG", "R 0.25", "LP02 1 percent", "1e4 atoms", "1e5 atoms", "all")
    if name == "87 D2 clock, EOM, 25 G":                           # no other chapter has this field in every condition
        return tuple(SINGLE)
    if name.startswith("85"):                                      # the figure of both isotopes in chapter 33 as well
        return ("ideal", "20 dB", "10 dB", "10 mG", "LP02 1 percent", "1e4 atoms", "1e5 atoms", "all")
    return ("LP02 1 percent", "all") + (("10 mG",) if name == "87 D2 stretched, EOM" else ())


def _again(name, k, q, row, i, key="again"):
    case = ", ".join(name[3:].split(", ")[:2])
    q = dict(q, partners=q["partners"] * MORE_ATOMS) if name.startswith("85") else q
    q = dict(q, isotope=name[:2], cloud=case, y=row["y"], again=i, starts=[], rounds=0, **held(name))

    def compute():
        r = subprocess.run([sys.executable, os.path.abspath(__file__), "optimized_case"], stdout=subprocess.PIPE, text=True, cwd=HERE, env=dict(os.environ, APPARATUS_DRAW=json.dumps(q)))
        if r.returncode:
            raise RuntimeError("%s in the apparatus %s failed" % (name, k))
        return json.loads(r.stdout.strip().splitlines()[-1])
    return keep.unit(UNITS, "%s_%s_%s_%d" % (key, name.replace(" ", "_").replace(",", ""), k, i), [{n: v for n, v in q.items() if n != "starts"}, ATOMS], compute)


def finer(only=None, file="single.json", cases=None, key="again"):
    """three further clouds for the cases of shown_alone at the settings of the stage single, on atoms of their own: the mean of the four, whose spread gives the error. A few hot atoms carry much of <n>, so that one cloud of 440 atoms has an
    error of up to 40 percent"""
    d = O.load(RESULTS, file)
    names = [n for n in d["clouds"] if only is None or n.replace(" ", "_").replace(",", "") in (only if isinstance(only, str) else only[0]).split("+")]
    cases = cases or {k: dict(IDEAL, **q, **({"ellipses": [[0.0, 0.0], [90.0, 90.0]]} if q.get("dB") else {})) for k, q in SINGLE.items()}
    jobs = [(n, k, cases[k], d["clouds"][n][k], i, key) for i in range(1, AGAIN + 1) for n in names for k in cases if k in d["clouds"][n] and (file != "single.json" or k in shown_alone(n))]
    mine, parts = (int(v) for v in os.environ.get(keep.PART, "0/1").split("/"))
    with ThreadPoolExecutor(int(os.environ.get("OWN_WORKERS", WORKERS))) as pool:
        got = list(pool.map(lambda job: _again(*job), jobs[mine::parts]))
    if parts > 1:                                                  # a part of the clouds, stored in units/
        return
    d = O.load(RESULTS, file)                                      # as it stands now, since another stage may have added its configurations meanwhile
    for n in names:
        for k, row in d["clouds"][n].items():
            first = row.get("first") or {v: row[v] for v in ("n_window", "lost_10ms", "P0")}
            every = ([first] if file == "single.json" else []) + [g for (m, c, *_), g in zip(jobs, got) if (m, c) == (n, k)]          # the cloud that took part in the choice between two optima lies too low on average, and stays out
            if len(every) < 2:
                continue
            x = [g["n_window"] for g in every]
            row.update({v: float(np.mean([g[v] for g in every])) for v in ("n_window", "lost_10ms", "P0")}, sem_window=float(np.std(x, ddof=1) / np.sqrt(len(x))), clouds=x, first=first)
            print("%s, %s: %.4f +- %.4f from" % (n, k, row["n_window"], row["sem_window"]), np.round(x, 4).tolist(), flush=True)
    O.save(RESULTS, file, d)


def finer_optimized(only=None):
    """the same for the apparatus of the stage optimized, as the mean of the three further clouds alone, which took no part in the choice of the settings"""
    finer(only, "optimized.json", {str(k): q for k, q in _apparatus(SCATTER_OWN_MG).items()}, "again_optimized")


def finer_shielded(only=None):
    """and for those of the stage shielded"""
    finer(only, "shielded.json", {str(k): q for k, q in _apparatus(0.0).items()}, "again_shielded")


FIELD_ERRORS_G = (-1.0, -0.3, 0.3, 1.0)
NOW_CASES, NOW_CLOUDS = {"ideal": None, "20 dB": 20.0, "10 dB": 10.0}, 4          # of the stage now: the extinction ratio of each case, and the clouds of 1100 atoms for each number
NOW_CLOCK, NOW_STRETCHED = "87 D2 clock, EOM, AOM for 110 MHz", "87 D2 stretched, EOM, AOM for 110 MHz"


def _design(name="D2 clock, EOM"):
    """the settings of chapter 14 for a configuration in pure light"""
    return next(r["y"] for r in O.load(os.path.join(os.path.dirname(HERE), "14_polarization", "results"), "equal.json")["rows"] if r["name"] == name and r["extinction_dB"] is None)


def _now_cloud(job):
    from core import optima as OP
    key, name, y, k, dB, phase, *error = job
    return OP.cloud(UNITS, key, name, y, k, dB=dB, phase=phase, error_mG=1e3 * error[0] if error else 0.0)


def now(only=None):
    """the stretched pair with the AOM driven where the clock pair needs it, at 135 MHz, at its settings of the stage single, in as many atoms as chapter 14 follows, with the course of the cooling in time, and the clock pair at
    the settings of chapter 14 with every tone held while the field errs. now:rows takes the first part alone"""
    found, name = O.load(RESULTS, "single.json")["clouds"][NOW_STRETCHED], NOW_STRETCHED
    jobs, rows = [(c, ("now_stretched_%s_%d_%d" % (c.replace(" ", ""), phase, k), "D2 stretched, EOM", found[c]["y"], k, dB, phase)) for c, dB in NOW_CASES.items() for k in range(NOW_CLOUDS) for phase in ((0,) if dB is None else (0, 1))], []
    wrong = [("now_clock_field_%g_%d" % (e, k), "D2 clock, EOM", _design(), k, None, 0, e) for e in FIELD_ERRORS_G for k in range(NOW_CLOUDS)]
    mine, parts = (int(v) for v in os.environ.get(keep.PART, "0/1").split("/"))
    if parts > 1:                                                  # a part of the clouds, stored in units/
        for j in ([j for _, j in jobs] + wrong)[mine::parts]:
            _now_cloud(j)
        return
    with Pool(WORKERS) as pool:
        got = pool.map(_now_cloud, [j for _, j in jobs], chunksize=1)
        there = pool.map(_now_cloud, wrong, chunksize=1) if only is None else []
    for c, dB in NOW_CASES.items():
        r = found[c]
        mine = [(j[3], g) for (at, j), g in zip(jobs, got) if at == c]
        n = [float(np.mean([g["n_window"] for k, g in mine if k == i])) for i in range(NOW_CLOUDS)]          # the two phases of one number hold the same atoms and are one sample
        rows.append(dict(name=name, case=c, extinction_dB=dB, y=r["y"], estimate=r["estimate"], n_window=float(np.mean(n)), sem_window=float(np.std(n, ddof=1) / np.sqrt(len(n))), clouds=n,
                         **{q: float(np.mean([g[q] for _, g in mine])) for q in ("lost_10ms", "P0", "photons", "home")}, times_us=mine[0][1]["times_us"], n_t=np.mean([g["n_t"] for _, g in mine], axis=0).tolist()))
        print("%s, %s: %.4f +- %.4f, lost %.3f" % (name, c, rows[-1]["n_window"], rows[-1]["sem_window"], rows[-1]["lost_10ms"]), flush=True)
    path = os.path.join(RESULTS, "now.json")
    field = O.load(RESULTS, "now.json").get("field", []) if only is not None and os.path.exists(path) else []
    for e in FIELD_ERRORS_G if only is None else ():
        n = [g["n_window"] for j, g in zip(wrong, there) if j[-1] == e]
        field.append(dict(error_G=e, n_window=float(np.mean(n)), sem_window=float(np.std(n, ddof=1) / np.sqrt(len(n)))))
        print("clock pair, field %+g G: %.4f +- %.4f" % (e, field[-1]["n_window"], field[-1]["sem_window"]), flush=True)
    O.save(RESULTS, "now.json", dict(atoms=1100, rows=rows, field=field))


# the Raman pulses in the same apparatus -----------------------------------------------------------------------------------------------------------------------
PULSES = {"87 m = 0, far": ("m = 0", "far", 500.0), "87 end, far": ("end", "far", 500.0), "87 m = 0, near": ("m = 0", "near", 3.417), "87 end, near": ("end", "near", 3.417), "85 end, far": ("end", "far", 500.0), "85 end, near": ("end", "near", 1.518)}
# an isotope, a pair of sublevels of core.raman_schemes and the light of the pulses: a further laser far below the line, or the cooling laser through AOMs, with its distance from the line in GHz (core.raman_apparatus)
TURNS = [[45.0, 0.0], [135.0, 90.0]]                               # the angles of the two beams whose mean stands for any: together their circular parts have the mean square of random angles


def pulsed_case():
    """the pulses in one apparatus, in a process of its own: the settings of the lowest estimate, searched from the best of those that other chapters found, and the cloud at its end"""
    from core import raman_apparatus as RAP
    from core.search import evolution
    q = DRAW
    name, source, below = PULSES[q["cloud"]]
    lower, upper = RAP.limits(name, source)
    hit = RAP.struck(q)
    value = lambda x: RAP.estimate(name, source, below, x, q, hit)
    starts = [np.clip(x, lower, upper) for x in q["starts"]]
    if q.get("again"):                                             # further atoms at settings found before
        r = RAP.cloud(name, source, below, np.array(q["x"]), q, number=q["again"])
        print(json.dumps({k: r[k] for k in ("n_window", "sem_window", "lost_10ms", "P0")}))
        return
    v = [value(x) for x in starts]
    if q.get("own") and not q.get("further") and not np.nanmin(v) < (1 - PULSED_GAIN) * q["own"]:          # the settings of other apparatus are not better than its own (stage crossed_pulses)
        print("null")
        return
    x, n, record = evolution(lambda points: np.log([value(x) for x in points]), starts[int(np.nanargmin(v))], lower, upper, population=12, rounds=q["rounds"], width=0.05 if q.get("own") else 0.07, patience=5, tol=0.01)
    if q.get("own") and np.exp(n) > (1 - PULSED_GAIN) * q["own"]:
        print("null")
        return
    r = RAP.cloud(name, source, below, x, q)
    print(json.dumps(dict(x=[float(k) for k in x], estimate=float(np.exp(n)), finer=float(RAP.estimate(name, source, below, x, q, hit, nodes=20, pairs=5)), start=float(np.nanmin(v)), evaluations=record["evaluations"],
                          power_uW=RAP.power_uW(name, source, below, x, q), **r)))


def pulsed_starts(name, q):
    """the settings of chapters 36 and 41 for the same pulses in an ideal apparatus, those for the nearest extinction ratio first"""
    there = lambda chapter, file: O.load(os.path.join(os.path.dirname(HERE), chapter, "results"), file)
    scheme, source, below = PULSES[name]
    near = lambda rows: [r["x"] for r in sorted(rows, key=lambda r: abs((r["extinction_dB"] or 40.0) - (q["dB"] or 40.0)))]
    if source == "near":
        rows = [r for r in there("41_sequences", "near.json" if name[:2] == "87" else "near_85.json")["rows"] if r["scheme"] == scheme and r["below_GHz"] == below]
        return near(rows)[:3]
    if scheme == "m = 0":
        return near(there("41_sequences", "second_laser.json")["rows"])[:2]
    rows = [r for r in there("36_raman_cooling", "pairs.json")[name[:2]]["end"] if r["start"] == "default" and r["scatter_mG"] <= 20.0]
    return [x + [1.0] for x in near(rows)[:2] + [r["x"] for r in rows if r["scatter_mG"] == 10.0]]


def _pulsed(name, k, q, key, rounds=14):
    """the pulses PULSES[name] in the apparatus q, in a process of its own and kept in units/"""
    q = dict(q, partners=q["partners"] * MORE_ATOMS) if name.startswith("85") else dict(q)
    if q.pop("ellipses", None):
        q["turns"] = TURNS
    others = [r["x"] for r in O.load(RESULTS, "pulses.json")["single"][name].values()] if key == "shared" else []
    q = dict(q, isotope=name[:2], cloud=name, starts=others + pulsed_starts(name, q), rounds=rounds)

    def compute():
        r = subprocess.run([sys.executable, os.path.abspath(__file__), "pulsed_case"], stdout=subprocess.PIPE, text=True, cwd=HERE, env=dict(os.environ, APPARATUS_DRAW=json.dumps(q)))
        if r.returncode:
            raise RuntimeError("%s in the apparatus %s failed" % (name, k))
        return json.loads(r.stdout.strip().splitlines()[-1])
    r = keep.unit(UNITS, "%s_%s_%s" % (key, name.replace(" ", "_").replace(",", "").replace("=_", ""), k), [{n: v for n, v in q.items() if n != "starts"}], compute)
    print("%s, %s: %.4f +- %.4f, estimate %.4f, at the start %.4f" % (name, k, r["n_window"], r["sem_window"], r["estimate"], r["start"]), flush=True)
    return dict({n: v for n, v in q.items() if n not in ("starts", "rounds", "cloud", "isotope")}, **r)


def pulses(only=None):
    """the pulses of PULSES in the apparatus of the stage optimized, and in the ones of the stage single. FARM_PART = 0/3 computes every third job and writes no results"""
    names = [n for n in PULSES if only is None or n.replace(" ", "_").replace(",", "").replace("=_", "") in (only if isinstance(only, str) else only[0]).split("+")]
    sets = {str(k): dict(q, scatter_mG=SCATTER_OWN_MG) for k, q in enumerate(draws("D2 clock", "impure", OWN_DRAWS, SCATTER_OWN_MG))}
    alone = {k: dict(IDEAL, **q, **({"ellipses": True} if q.get("dB") else {})) for k, q in SINGLE.items() if not k.startswith("R ")}          # both beams of the pulses have the power that they need
    jobs = [(n, k, q, "pulses_single") for k, q in reversed(list(alone.items())) for n in names] + [(n, k, q, "pulses") for k, q in sets.items() for n in names]
    mine, parts = (int(v) for v in os.environ.get(keep.PART, "0/1").split("/"))
    with ThreadPoolExecutor(int(os.environ.get("OWN_WORKERS", WORKERS))) as pool:
        got = list(pool.map(lambda job: _pulsed(*job), jobs[mine::parts]))
    if parts > 1:
        return
    before = O.load(RESULTS, "pulses.json") if os.path.exists(os.path.join(RESULTS, "pulses.json")) else dict(sets={}, single={})
    for (n, k, _, key), r in zip(jobs, got):
        before["sets" if key == "pulses" else "single"].setdefault(n, {})[k] = r
    O.save(RESULTS, "pulses.json", before)


PULSED_GAIN, PULSED_LIMIT = 0.02, 168                              # the smallest gain that counts, and the evaluations of a search that ended at its last round


def _pulsed_again(name, k, key, row, others):
    """a case of the stage pulses against the settings others of the same pulses in other apparatus, with a further search from the best of them where it lies below its own estimate. A search that ended at its last round goes on in
    any case. None where the estimate falls by less than PULSED_GAIN"""
    q = dict({n: v for n, v in row.items() if n in IDEAL or n in ("turns", "scatter_mG")}, isotope=name[:2], cloud=name, starts=[row["x"]] + others, own=row["estimate"], rounds=14, further=row["evaluations"] >= PULSED_LIMIT)

    def compute():
        r = subprocess.run([sys.executable, os.path.abspath(__file__), "pulsed_case"], stdout=subprocess.PIPE, text=True, cwd=HERE, env=dict(os.environ, APPARATUS_DRAW=json.dumps(q)))
        if r.returncode:
            raise RuntimeError("%s in the apparatus %s failed" % (name, k))
        return json.loads(r.stdout.strip().splitlines()[-1])
    r = keep.unit(UNITS, "crossed_%s_%s_%s" % (key, name.replace(" ", "_").replace(",", "").replace("=_", ""), k), [q], compute)
    if r is None or r["estimate"] >= (1 - PULSED_GAIN) * row["estimate"]:
        return None
    print("%s, %s: the estimate %.4f in place of %.4f, the cloud %.4f in place of %.4f" % (name, k, r["estimate"], row["estimate"], r["n_window"], row["n_window"]), flush=True)
    return dict(row, **r, crossed=row.get("crossed", 0) + 1)


def crossed_pulses(only=None):
    """every case of pulses.json against the settings of all other cases of the same pulses. FARM_PART = 0/3 computes every third one and writes no results"""
    d = O.load(RESULTS, "pulses.json")
    names = [n for n in PULSES if only is None or n.replace(" ", "_").replace(",", "").replace("=_", "") in (only if isinstance(only, str) else only[0]).split("+")]
    cases = {n: {(part, k): r for part in ("single", "sets") for k, r in d[part].get(n, {}).items()} for n in names}
    jobs = [(n, k, "pulses_single" if part == "single" else "pulses", r, [o["x"] for c, o in cases[n].items() if c != (part, k)]) for n in names for (part, k), r in cases[n].items()]
    mine, parts = (int(v) for v in os.environ.get(keep.PART, "0/1").split("/"))
    with ThreadPoolExecutor(int(os.environ.get("OWN_WORKERS", WORKERS))) as pool:
        got = list(pool.map(lambda job: _pulsed_again(*job), jobs[mine::parts]))
    if parts > 1:
        return
    for (n, k, key, _, _), r in zip(jobs, got):
        if r:
            d["single" if key == "pulses_single" else "sets"][n][k] = r
    print("%d of %d cases found lower settings" % (sum(r is not None for r in got), len(got)), flush=True)
    O.save(RESULTS, "pulses.json", d)


PULSED_AGAIN = 3                                                   # the further clouds of each case of the stage finer_pulses


def _pulsed_cloud(name, k, row, number):
    """a further cloud at the settings of a case, with atoms of its own"""
    q = dict({n: v for n, v in row.items() if n in IDEAL or n in ("turns", "scatter_mG")}, isotope=name[:2], cloud=name, starts=[], x=row["x"], again=number)

    def compute():
        r = subprocess.run([sys.executable, os.path.abspath(__file__), "pulsed_case"], stdout=subprocess.PIPE, text=True, cwd=HERE, env=dict(os.environ, APPARATUS_DRAW=json.dumps(q)))
        if r.returncode:
            raise RuntimeError("%s in the apparatus %s failed" % (name, k))
        return json.loads(r.stdout.strip().splitlines()[-1])
    return keep.unit(UNITS, "again_pulses_%s_%s_%d" % (name.replace(" ", "_").replace(",", "").replace("=_", ""), k, number), [q], compute)


def finer_pulses(only=None):
    """further clouds for every case of pulses.json that changes one condition, or all of them, and the mean over the clouds of each. finer_pulses:sets does it for the 32 apparatus, and finer_pulses:sets+87_end_near for one scheme.
    FARM_PART = 0/3 computes every third cloud and writes no results"""
    asked = [v for v in (only if isinstance(only, str) else (only or [""])[0]).split("+") if v]
    d, part = O.load(RESULTS, "pulses.json"), "sets" if "sets" in asked else "single"
    names = [n for n in d[part] if not [v for v in asked if v != "sets"] or n.replace(" ", "_").replace(",", "").replace("=_", "") in asked]
    jobs = [(n, k, d[part][n][k], i) for n in names for i in range(1, PULSED_AGAIN + 1) for k in d[part][n]]
    mine, parts = (int(v) for v in os.environ.get(keep.PART, "0/1").split("/"))
    with ThreadPoolExecutor(int(os.environ.get("OWN_WORKERS", WORKERS))) as pool:
        got = list(pool.map(lambda job: _pulsed_cloud(*job), jobs[mine::parts]))
    if parts > 1:
        return
    for n in names:
        for k, r in d[part][n].items():
            r.setdefault("first", [r["n_window"], r["sem_window"], r["lost_10ms"], r["P0"]])
            rows = [r["first"]] + [[g[v] for v in ("n_window", "sem_window", "lost_10ms", "P0")] for (m, c, _, _), g in zip(jobs, got) if (m, c) == (n, k)]
            n_, e, lost, P0 = np.array(rows).T
            r.update(n_window=float(n_.mean()), sem_window=float(max(np.sqrt(np.sum(e ** 2)) / len(e), n_.std(ddof=1) / np.sqrt(len(e)))), lost_10ms=float(lost.mean()), P0=float(P0.mean()), clouds=n_.tolist())
    O.save(RESULTS, "pulses.json", d)


ANYWHERE_CASES, ANYWHERE_LOOK, ANYWHERE_ENDS = ("ideal", "20 dB", "10 dB", "LP02 3 percent"), 512, 3          # of the stage elsewhere_pulses: its cases, the random settings of each and the searches from the best of them


def _anywhere(job):
    """the estimate of the pulses PULSES[name] in the case k at the settings x, nan where the model refuses them"""
    from core import raman_apparatus as RAP
    name, k, x = job
    q = dict(IDEAL, **SINGLE[k], **({"turns": TURNS} if SINGLE[k].get("dB") else {}))
    try:
        return float(RAP.estimate(*PULSES[name], np.array(x), q, RAP.struck(q)))
    except (ValueError, np.linalg.LinAlgError):
        return np.nan


def _from_anywhere(job):
    """a search from the settings start"""
    from core import raman_apparatus as RAP
    from core.search import evolution
    name, k, number, start = job
    lower, upper = RAP.limits(*PULSES[name][:2])
    x, n, record = evolution(lambda points: np.log([_anywhere((name, k, x)) for x in points]), np.array(start), lower, upper, population=12, rounds=16, width=0.1, patience=7, tol=0.01, seed=11 + number)
    return dict(n=float(np.exp(n)), x=[float(v) for v in x], evaluations=record["evaluations"])


def anywhere_part():
    """the stage elsewhere_pulses for the isotope of this process"""
    from core import raman_apparatus as RAP
    rows, jobs, stored = [], [], O.load(RESULTS, "pulses.json")["single"]
    with Pool(WORKERS) as pool:
        for name in [n for n in PULSES if n[:2] == DRAW["isotope"] and n != "85 end, far"]:
            lower, upper = RAP.limits(*PULSES[name][:2])
            points = qmc.scale(qmc.Sobol(len(lower), seed=5).random(ANYWHERE_LOOK), lower, upper)
            for k in ANYWHERE_CASES:
                known, *v = pool.map(_anywhere, [(name, k, x) for x in [stored[name][k]["x"]] + points.tolist()], chunksize=1)
                starts = []
                for i in np.argsort(np.where(np.isfinite(v), v, 99.0)):
                    if len(starts) < ANYWHERE_ENDS and all(np.max(np.abs(points[i] - s) / (upper - lower)) > 0.2 for s in starts):
                        starts.append(points[i])
                jobs += [(name, k, number, s.tolist()) for number, s in enumerate(starts)]
                rows.append(dict(name=name, case=k, known=known, looked=int(np.isfinite(v).sum())))
        ends = pool.map(_from_anywhere, jobs, chunksize=1)
    for r in rows:
        r["ends"] = [e for (name, k, _, _), e in zip(jobs, ends) if (name, k) == (r["name"], r["case"])]
    print(json.dumps(rows))


def elsewhere_pulses():
    """the pulses of PULSES searched from random settings, those of a Sobol sequence over their whole range, as a test of the settings of the stage pulses. An isotope belongs to a process"""
    rows = []
    for isotope in ("87", "85"):
        r = subprocess.run([sys.executable, os.path.abspath(__file__), "anywhere_part"], stdout=subprocess.PIPE, text=True, cwd=HERE, env=dict(os.environ, APPARATUS_DRAW=json.dumps(dict(isotope=isotope, power_W=0.5, radius_um=19.0, T_uK=200.0))))
        if r.returncode:
            raise RuntimeError("the searches of %sRb failed" % isotope)
        rows += json.loads(r.stdout.strip().splitlines()[-1])
    for r in rows:
        print("%-16s %-15s %.5f, from random settings %s" % (r["name"], r["case"], r["known"], sorted(round(e["n"], 5) for e in r["ends"])), flush=True)
    O.save(RESULTS, "elsewhere_pulses.json", dict(look=ANYWHERE_LOOK, rows=rows))


SHARED = {"3e3 atoms": dict(partners=0.42), "3e4 atoms": dict(partners=4.2), "all, one atom": dict(R=0.25, dB=15.0, share=0.01, scatter_mG=10.0), "all, 1e5 atoms": dict(R=0.25, dB=15.0, share=0.01, partners=14.0, scatter_mG=10.0)}
SHARED_NAMES = ("87 D2 clock, EOM", "87 D2 stretched, EOM", "87 D2 clock, AOMs", "87 D2 stretched, AOMs", "85 D2 stretched, AOMs")
ONE_EOM, SHARED_AGAIN = SHARED_NAMES[:2], 4                        # whose clouds take the light for one atom as well, and the clouds at each setting


def shared(only=None):
    """the configurations of EIT cooling and the pulses in clouds of 3e3 and 3e4 atoms, and with every condition changed at once. Each search starts from the settings of the cases that single.json and pulses.json hold, and SHARED_AGAIN
    clouds with atoms of their own give the value. held has the pairs with one EOM in the light that is best for one atom in a site, for the numbers of atoms that chapter 14 (occupied.json) does not hold"""
    names = [n for n in SHARED_NAMES + tuple(PULSES) if n != "85 end, far" and (only is None or tag_of(n) in only[0].split("+"))]
    cases = {k: dict(IDEAL, **q, **({"ellipses": [[0.0, 0.0], [90.0, 90.0]]} if q.get("dB") else {})) for k, q in SHARED.items()}
    alone, many = O.load(RESULTS, "single.json")["clouds"], {k: dict(IDEAL, **q) for k, q in SHARED.items() if not k.startswith("all")}
    with ThreadPoolExecutor(int(os.environ.get("OWN_WORKERS", WORKERS))) as pool:
        jobs = [(n, k, cases[k], "shared") for k in cases for n in names]
        found = list(pool.map(lambda job: (_pulsed if job[0] in PULSES else _own)(*job), jobs))
        clouds = [(job, r, i) for job, r in zip(jobs, found) for i in range(1, SHARED_AGAIN + 1)] + [((n, k, many[k], "held"), alone[n]["ideal"], i) for n in ONE_EOM if n in names for k in many for i in range(1, SHARED_AGAIN + 1)]
        got = list(pool.map(lambda c: _pulsed_cloud(c[0][0], "shared_" + c[0][1], c[1], c[2]) if c[0][0] in PULSES else _again(*c[0][:3], c[1], c[2], c[0][3]), clouds))
    out = dict(clouds={}, held={})
    for (n, k, key), r in {(job[0], job[1], job[3]): r for job, r, _ in clouds}.items():
        x = [g["n_window"] for (job, _, _), g in zip(clouds, got) if (job[0], job[1], job[3]) == (n, k, key)]
        out["held" if key == "held" else "clouds"].setdefault(n, {})[k] = dict({v: r[v] for v in ("x", "y") if v in r}, n_window=float(np.mean(x)), sem_window=float(np.std(x, ddof=1) / np.sqrt(len(x))), clouds=x)
    O.save(RESULTS, "shared.json", dict(partners={k: q.get("partners", 0.0) for k, q in {**SINGLE, **SHARED}.items()}, **out))


DRIVES_MHZ = {("clock", 1): (134.0, 126.0, 118.0, 110.0, 100.0, 90.0, 80.0), ("clock", -1): (134.0, 142.0, 155.0, 170.0, 190.0, 210.0),
              ("stretched", 1): (206.0, 190.0, 175.0, 160.0, 147.0, 135.0, 122.0, 110.0, 97.0, 85.0), ("stretched", -1): (206.0, 220.0)}          # of the AOM of the returned beam, from the best one of each pair to both sides
BETWEEN_MHZ = {"stretched": (104.0, 116.0, 128.0, 141.0)}          # further drives, each from the settings of its two neighbors in DRIVES_MHZ, around the drive at which the forward copy of the probe is resonant with |1,+1> -> |3',+2>


def _at_drive(pair, f, starts, given, dB=20.0):
    """the search of a pair in the light of one EOM with its AOM driven at f MHz, from the settings starts and those of optima.KNOWN, among them the light of the stretched pair in a weaker field. given names the starts in units/"""
    from core import optima as OP
    name = "D2 %s, EOM" % pair
    q = dict(IDEAL, dB=dB, isotope="87", cloud=name, rounds=8, cloudless=True, known=True, ellipses=[[0.0, 0.0], [90.0, 90.0]], aom_MHz=f, starts=starts + OP.KNOWN[name])

    def compute():
        r = subprocess.run([sys.executable, os.path.abspath(__file__), "optimized_case"], stdout=subprocess.PIPE, text=True, cwd=HERE, env=dict(os.environ, APPARATUS_DRAW=json.dumps(q)))
        return json.loads(r.stdout.strip().splitlines()[-1])
    r = keep.unit(UNITS, "drive_%s_%g_%g" % (pair, dB, f), [{k: v for k, v in q.items() if k != "starts"}, given], compute)
    print("%s pair, AOM driven at %g MHz: estimate %.4f" % (pair, f, r["finer"]), flush=True)
    return dict(pair=pair, drive_MHz=f, y=r["y"], estimate=r["estimate"], finer=r["finer"])


def _followed(pair, way, dB=20.0):
    """the settings of a pair over the drive of its AOM, each from those of the drive before"""
    y, rows = next(r["y"] for r in O.load(os.path.join(os.path.dirname(HERE), "14_polarization", "results"), "equal.json")["rows"] if r["name"] == "D2 %s, EOM" % pair and r["extinction_dB"] == dB), []
    for f in DRIVES_MHZ[pair, way]:
        rows.append(_at_drive(pair, f, [y], y, dB))
        y = rows[-1]["y"]
    return rows


def _without(y, dB=20.0):
    """the estimate at the settings y of the stretched pair with and without the transition |1,+1> -> |3',+2>, which a field of 50 G opens"""
    from core import optima as OP
    n = []
    for off in ((), (((1, 1), (3, 2)),)):
        d1.COUPLINGS_OFF = off
        n.append(float(np.mean([OP.estimate(("D2 stretched, EOM", y, dB, phase, 0.0, "default")) for phase in (0, 1)])))
    d1.COUPLINGS_OFF = ()
    return n


def drives(only=None):
    """both pairs of the D2 line in light of 20 dB from one EOM against the drive of the AOM of the returned beam, with every other setting optimized for it and half of the light returned. drives:clock_1 follows one way alone, and
    drives:between the further drives between them, and both write no results"""
    names = [None if only is None else only[0].replace(" ", "_")]
    ways = [w for w in DRIVES_MHZ if names[0] in (None, "between", "%s_%d" % w)]
    with ThreadPoolExecutor(int(os.environ.get("OWN_WORKERS", WORKERS))) as pool:
        got = list(pool.map(lambda w: _followed(*w), ways))
        rows = {(r["pair"], r["drive_MHz"]): r for way in got for r in way}
        if names[0] in (None, "between"):
            mine, parts = (int(v) for v in os.environ.get(keep.PART, "0/1").split("/"))
            jobs = []
            for pair, more in BETWEEN_MHZ.items():
                there = sorted(f for q, f in rows if q == pair)
                jobs += [(pair, f, [rows[pair, max(g for g in there if g < f)]["y"], rows[pair, min(g for g in there if g > f)]["y"]]) for f in more]
            found = list(pool.map(lambda j: _at_drive(j[0], j[1], j[2], j[2]), jobs[mine::parts]))
            rows.update({(r["pair"], r["drive_MHz"]): r for r in found})
    if only is None:
        worst = max((r for (pair, f), r in rows.items() if pair == "stretched" and 100 < f < 135), key=lambda r: r["finer"])
        O.save(RESULTS, "drives.json", dict(dB=20.0, rows=[rows[k] for k in sorted(rows)], opened=dict(drive_MHz=worst["drive_MHz"], **dict(zip(("with", "without"), _without(worst["y"]))))))


FIRST_LIGHT = "D2 clock, EOM"                                      # of the stage first, with its returned fractions and extinction ratios, and the conditions under which its ideal settings stay
FIRST = ((0.25, 20.0), (0.25, 15.0), (0.25, 10.0), (0.25, 6.0), (0.1, 20.0), (0.1, 15.0), (0.1, 10.0))
KEPT = ((0.5, None), (0.5, 20.0), (0.5, 10.0), (0.25, None), (0.15, None))


def _returned(R):
    """a process whose light returns the fraction R"""
    from core import optima as OP
    OP.R = float(np.log10(R))


def _first_cloud(job):
    from core import optima as OP
    key, y, k, dB, phase = job
    return OP.cloud(UNITS, "%s_%d_%d" % (key, phase, k), FIRST_LIGHT, y, k, dB, phase)


def first():
    from core import optima as OP
    equal = {r["extinction_dB"]: r["y"] for r in O.load(os.path.join(os.path.dirname(HERE), "14_polarization", "results"), "equal.json")["rows"] if r["name"] == FIRST_LIGHT}
    said = lambda R, dB: "R = %g, %s" % (R, "pure light" if dB is None else "%g dB" % dB)

    def clouds(key, y, R, dB, each, pool):
        got = pool.map(_first_cloud, [(key, y, k, dB, phase) for phase in ((0,) if dB is None else (0, 1)) for k in range(each)], chunksize=1)
        n = np.array([g["n_window"] for g in got])
        return dict(R=R, extinction_dB=dB, n_window=float(n.mean()), sem_window=float(n.std(ddof=1) / np.sqrt(len(n))), clouds=len(n)), got
    rows, kept = [], []
    for R, dB in FIRST:
        _returned(R)
        starts = [r["y"] for r in rows] + [y for d, y in sorted(((d, y) for d, y in equal.items() if d), key=lambda q: abs(q[0] - dB))]
        with Pool(WORKERS, initializer=_returned, initargs=(R,)) as pool:
            q = keep.unit(UNITS, "first_search_%g_%g" % (R, dB), [R, dB, starts], lambda: OP.search(FIRST_LIGHT, starts, pool, dB=dB))
            r, got = clouds("first_%g_%g" % (R, dB), q["y"], R, dB, 8, pool)
        rows.append(dict(r, y=q["y"], estimate=q["n"], **{k: float(np.mean([g[k] for g in got])) for k in ("lost_10ms", "P0", "photons", "home")}, times_us=got[0]["times_us"], n_t=np.mean([g["n_t"] for g in got], axis=0).tolist()))
        print("%s: estimate %.4f, clouds %.4f +- %.4f" % (said(R, dB), q["n"], r["n_window"], r["sem_window"]), flush=True)
    for R, dB in KEPT:
        with Pool(WORKERS, initializer=_returned, initargs=(R,)) as pool:
            kept.append(clouds("first_kept_%g_%s" % (R, dB), equal[None], R, dB, 4 if dB is None else 2, pool)[0])
        print("%s, settings of the ideal conditions: %.4f +- %.4f" % (said(R, dB), kept[-1]["n_window"], kept[-1]["sem_window"]), flush=True)
    O.save(RESULTS, "first.json", dict(name=FIRST_LIGHT, rows=rows, kept=kept))


def headline():
    import plots
    q = O.load(RESULTS, "apparatus.json")
    out = {n: dict(zip(("median", "low", "high"), plots.spread(rows, "set_again")), coupled=plots.spread(q["coupled"][n], "set_again")[0]) for n, rows in q["clouds"].items()}
    own = float(np.median([r["n_window"] for r in O.load(RESULTS, "optimized.json")["clouds"]["87 D2 clock, EOM"].values()]))
    O.save(RESULTS, "headline.json", dict(n_10ms=own, label="%s, median", start="default", what="D2 line, clock pair with one EOM, median over the apparatus with the light optimized for each of them", clouds=out))


STAGES = dict(first=first, knobs=knobs, tuning=tuning, apparatus=apparatus, scatter=scatter, impure=impure, optimized=optimized, crossed=crossed, shielded=shielded, crossed_shielded=crossed_shielded, single=single, crossed_single=crossed_single, finer=finer, finer_optimized=finer_optimized, finer_shielded=finer_shielded, drives=drives, now=now, pulses=pulses, crossed_pulses=crossed_pulses, finer_pulses=finer_pulses, elsewhere_pulses=elsewhere_pulses, shared=shared, headline=headline)

if __name__ == "__main__":
    if sys.argv[1:] in (["draw_case"], ["optimized_case"], ["pulsed_case"], ["anywhere_part"]):
        {"draw_case": draw_case, "optimized_case": optimized_case, "pulsed_case": pulsed_case, "anywhere_part": anywhere_part}[sys.argv[1]]()
        sys.exit()
    for name in sys.argv[1:] or list(STAGES):
        print(name, flush=True)
        if ":" in name:
            name, arg = name.split(":")
            STAGES[name]((arg,))
        else:
            STAGES[name]()
