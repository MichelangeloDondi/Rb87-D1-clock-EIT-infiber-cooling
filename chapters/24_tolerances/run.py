"""The computations of chapter 24. Each stage writes a file in results/, which plots.py and checks.py read:

    python run.py knobs         results/knobs.json     the two designs of the D2 line with one knob of the laboratory moved at a time (core.bench)
    python run.py tuning        results/tuning.json    a laboratory that starts from errors of every knob and scans one knob after the other
    python run.py apparatus     results/apparatus.json the same designs over draws of the properties of the apparatus that are not measured
    python run.py scatter       results/scatter.json   the stretched pair over the same draws in a field that scatters more
    python run.py impure        results/impure.json    both pairs of the D2 line over the same draws with an extinction ratio down to 10 dB, with the settings that chapter 17 finds for each ratio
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


def headline():
    import plots
    q = O.load(RESULTS, "apparatus.json")
    out = {n: dict(zip(("median", "low", "high"), plots.spread(rows, "set_again")), coupled=plots.spread(q["coupled"][n], "set_again")[0]) for n, rows in q["clouds"].items()}
    O.save(RESULTS, "headline.json", dict(n_10ms=out["D2 tone"]["median"], label="%s, median", start="default", what="D2 line, second tone on the EOM, median over the apparatus with the tones set again", clouds=out))


STAGES = dict(knobs=knobs, tuning=tuning, apparatus=apparatus, scatter=scatter, impure=impure, headline=headline)

if __name__ == "__main__":
    if sys.argv[1:] == ["draw_case"]:
        draw_case()
        sys.exit()
    for name in sys.argv[1:] or list(STAGES):
        print(name, flush=True)
        if ":" in name:
            name, arg = name.split(":")
            STAGES[name]((arg,))
        else:
            STAGES[name]()
