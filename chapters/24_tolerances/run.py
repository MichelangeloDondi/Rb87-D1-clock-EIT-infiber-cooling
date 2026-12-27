"""The computations of chapter 24. Each stage writes a file in results/, which plots.py and checks.py read:

    python run.py knobs         results/knobs.json     the two designs of the D2 line with one knob of the laboratory moved at a time (core.bench)
    python run.py tuning        results/tuning.json    a laboratory that starts from errors of every knob and scans one knob after the other
    python run.py apparatus     results/apparatus.json the same designs over draws of the properties of the apparatus that are not measured
    python run.py scatter       results/scatter.json   the stretched pair over the same draws in a field that scatters more
    python run.py impure        results/impure.json    both pairs of the D2 line over the same draws with an extinction ratio down to 10 dB, with the settings that chapter 17 finds for each ratio
    python run.py optimized     results/optimized.json the configurations of the D2 line over the same draws, with every setting of the light and the field searched again for each apparatus: both pairs of 87Rb
                                                       in the light of one laser and in that of AOMs alone, and 85Rb in the light of AOMs
    python run.py single        results/single.json    the same configurations with one property of the apparatus changed at a time
    python run.py finer         results/single.json    three further clouds for the cases that the first pages show from here, for their errors
    python run.py finer_optimized results/optimized.json the same for the stage optimized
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
OWN = ("87 D2 clock, EOM", "87 D2 stretched, EOM", "87 D2 clock, AOMs", "87 D2 stretched, AOMs", "85 D2 stretched, AOMs", "87 D2 clock, EOM, 99 MHz")          # an isotope and a configuration of core.optima. The light of
                                                                   # AOMs has no returned beam, so that R does not enter it. The last one keeps the AOM of the returned beam at the frequency of the laboratory
OWN_DRAWS, SCATTER_OWN_MG = 32, 10.0                               # the field scatters alike from run to run for every pair
SCATTERED = ((-1.0, 0.5), (1.0, 0.5))                              # Gauss and Hermite, in units of the scatter
MORE_ATOMS = 0.7217 / 0.2783                                       # of 85Rb than of 87Rb from the same vapor
BELOW_NEXT = {"87": 200.0, "85": 95.0}                             # MHz, the largest detuning of the control, below the next excited hyperfine level (chapter 32)


def own_problem(name, y, q, error_mG=0.0):
    """(problem, coordinates) of a configuration of core.optima at its settings y, in the apparatus q and in a field that errs"""
    from core import free as F, optima as OP
    line, pair, light = OP.parts(name)
    more, y = dict(field_error_G=1e-3 * error_mG, extinction_dB=q["dB"]), OP.whole(name, y)
    if light == "AOMs":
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
    if name.endswith("AOMs"):
        upper[0] = np.log10(BELOW_NEXT[q["isotope"]])
    if q.get("aom_MHz"):
        lower[4] = upper[4] = -2 * q["aom_MHz"]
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
        best = int(np.nanargmin(v))
        y, n, record = descent(lambda points: np.log([value(y) for y in points]), np.clip(q["starts"][best], lower, upper), lower, upper, steps, rounds=q["rounds"])
        finer = value(y, 5, 24)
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


def _own(name, k, q, key):
    """one configuration (of OWN) in the apparatus q, in a process of its own and kept in units/"""
    case = ", ".join(name[3:].split(", ")[:2])
    q = dict(q, partners=q["partners"] * MORE_ATOMS) if name.startswith("85") else q
    q = dict(q, isotope=name[:2], cloud=case, starts=own_starts(name[:3] + case, q), rounds=8, **({"aom_MHz": float(name.split(", ")[2].split()[0])} if name.count(", ") == 2 else {}), **({"weak_line": True} if case == "D2 stretched, AOMs" else {}))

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


IDEAL = dict(R=0.5, dB=None, angles=[0.0, 0.0], share=0.0, power_W=0.5, radius_um=19.0, T_uK=200.0, field_mG=0.0, partners=0.0, light=1.0, scatter_mG=0.0)
SINGLE = {"ideal": {}, "20 dB": dict(dB=20.0), "10 dB": dict(dB=10.0), "R 0.25": dict(R=0.25), "R 0.15": dict(R=0.15), "LP02 1 percent": dict(share=0.01), "LP02 3 percent": dict(share=0.03), "1e4 atoms": dict(partners=1.4),
          "1e5 atoms": dict(partners=14.0), "10 mG": dict(scatter_mG=10.0), "100 uK": dict(T_uK=100.0), "all": dict(R=0.25, dB=15.0, share=0.01, partners=1.4, scatter_mG=10.0)}          # the numbers of atoms are those of 87Rb


def single(only=None):
    """the configurations of OWN in the apparatus of the study with one property changed at a time, and with several of them together"""
    _owns(only, {k: dict(IDEAL, **q, **({"ellipses": [[0.0, 0.0], [90.0, 90.0]]} if q.get("dB") else {})) for k, q in SINGLE.items()}, "single", "single.json", properties=SINGLE)


AGAIN = 3                                                          # of the stage finer, the further clouds for each case


def shown_alone(name):
    """the cases of the stage single whose clouds a figure of the first pages takes from here. The others stand in chapters 14, 16, 19, 32, 33 and 37 with more atoms"""
    if name.endswith("99 MHz"):
        return ("ideal", "20 dB", "10 dB", "R 0.25", "1e4 atoms", "1e5 atoms")
    if name.startswith("85"):                                      # the figure of both isotopes in chapter 33 as well
        return ("ideal", "20 dB", "10 dB", "10 mG", "LP02 1 percent", "1e4 atoms", "1e5 atoms", "all")
    return ("LP02 1 percent", "all") + (("10 mG",) if name == "87 D2 stretched, EOM" else ())


def _again(name, k, q, row, i):
    case = ", ".join(name[3:].split(", ")[:2])
    q = dict(q, partners=q["partners"] * MORE_ATOMS) if name.startswith("85") else q
    q = dict(q, isotope=name[:2], cloud=case, y=row["y"], again=i, starts=[], rounds=0, **({"aom_MHz": float(name.split(", ")[2].split()[0])} if name.count(", ") == 2 else {}))

    def compute():
        r = subprocess.run([sys.executable, os.path.abspath(__file__), "optimized_case"], stdout=subprocess.PIPE, text=True, cwd=HERE, env=dict(os.environ, APPARATUS_DRAW=json.dumps(q)))
        if r.returncode:
            raise RuntimeError("%s in the apparatus %s failed" % (name, k))
        return json.loads(r.stdout.strip().splitlines()[-1])
    return keep.unit(UNITS, "again_%s_%s_%d" % (name.replace(" ", "_").replace(",", ""), k, i), [{n: v for n, v in q.items() if n != "starts"}, ATOMS], compute)


def finer(only=None, file="single.json", cases=None):
    """three further clouds for the cases of shown_alone at the settings of the stage single, on atoms of their own: the mean of the four, whose spread gives the error. A few hot atoms carry much of <n>, so that one cloud of 440 atoms has an
    error of up to 40 percent"""
    d = O.load(RESULTS, file)
    names = [n for n in d["clouds"] if only is None or n.replace(" ", "_").replace(",", "") in (only if isinstance(only, str) else only[0]).split("+")]
    cases = cases or {k: dict(IDEAL, **q, **({"ellipses": [[0.0, 0.0], [90.0, 90.0]]} if q.get("dB") else {})) for k, q in SINGLE.items()}
    jobs = [(n, k, cases[k], d["clouds"][n][k], i) for i in range(1, AGAIN + 1) for n in names for k in cases if k in d["clouds"][n] and (file != "single.json" or k in shown_alone(n))]
    with ThreadPoolExecutor(int(os.environ.get("OWN_WORKERS", WORKERS))) as pool:
        got = list(pool.map(lambda job: _again(*job), jobs))
    d = O.load(RESULTS, file)                                      # as it stands now, since another stage may have added its configurations meanwhile
    for n in names:
        for k, row in d["clouds"][n].items():
            first = row.get("first") or {v: row[v] for v in ("n_window", "lost_10ms", "P0")}
            every = [first] + [g for (m, c, _, _, _), g in zip(jobs, got) if (m, c) == (n, k)]
            if len(every) == 1:
                continue
            x = [g["n_window"] for g in every]
            row.update({v: float(np.mean([g[v] for g in every])) for v in ("n_window", "lost_10ms", "P0")}, sem_window=float(np.std(x, ddof=1) / np.sqrt(len(x))), clouds=x, first=first)
            print("%s, %s: %.4f +- %.4f from" % (n, k, row["n_window"], row["sem_window"]), np.round(x, 4).tolist(), flush=True)
    O.save(RESULTS, file, d)


def finer_optimized(only=None):
    """the same for the apparatus of the stage optimized"""
    finer(only, "optimized.json", {str(k): dict(q, scatter_mG=SCATTER_OWN_MG) for k, q in enumerate(draws("D2 clock", "impure", OWN_DRAWS, SCATTER_OWN_MG))})


def headline():
    import plots
    q = O.load(RESULTS, "apparatus.json")
    out = {n: dict(zip(("median", "low", "high"), plots.spread(rows, "set_again")), coupled=plots.spread(q["coupled"][n], "set_again")[0]) for n, rows in q["clouds"].items()}
    own = float(np.median([r["n_window"] for r in O.load(RESULTS, "optimized.json")["clouds"]["87 D2 clock, EOM"].values()]))
    O.save(RESULTS, "headline.json", dict(n_10ms=own, label="%s, median", start="default", what="D2 line, clock pair with one EOM, median over the apparatus with the light optimized for each of them", clouds=out))


STAGES = dict(knobs=knobs, tuning=tuning, apparatus=apparatus, scatter=scatter, impure=impure, optimized=optimized, single=single, finer=finer, finer_optimized=finer_optimized, headline=headline)

if __name__ == "__main__":
    if sys.argv[1:] in (["draw_case"], ["optimized_case"]):
        {"draw_case": draw_case, "optimized_case": optimized_case}[sys.argv[1]]()
        sys.exit()
    for name in sys.argv[1:] or list(STAGES):
        print(name, flush=True)
        if ":" in name:
            name, arg = name.split(":")
            STAGES[name]((arg,))
        else:
            STAGES[name]()
