"""The computations of chapter 34. Each stage writes a file in results/, which plots.py and checks.py read:

    python run.py search     results/searches.json  the settings of the clock pair with one, two and three channels, through each excited hyperfine level, and of the stretched pair with one and two, on
                                                    both lines, searched with core.level_rates
    python run.py clouds     results/clouds.json    the moving clouds of core.ensemble at the best settings of each case
    python run.py conditions results/conditions.json one and two channels searched again in light of 20 dB and in a field that scatters, and their clouds
    python run.py across     results/across.json    the rates of cooling and heating against the distance from the axis with one and with more channels
    python run.py field      results/field.json     the estimate against an error of the field for each number of channels
    python run.py headline   results/headline.json  the cloud of the D1 line with a second probe, for the first page

The isotope is a value of config.py, set here before core is loaded: RUN_ISOTOPE = 85 or 87 (default). A stage runs for some cases as search:D1, whose names begin so. Every part is stored in units/
and read back by a run that was stopped. RUN_WORKERS sets the number of processes (default 8)."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import subprocess
import sys
import time
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
import numpy as np                                                 # noqa: E402
import config                                                      # noqa: E402
ISOTOPE = os.environ.get("RUN_ISOTOPE", "87")
config.ISOTOPE = int(ISOTOPE)
from core import ensemble as EN, free as F, keep, optimize as O    # noqa: E402
from core.level_rates import RADII                                 # noqa: E402

RESULTS, UNITS = os.path.join(HERE, "results"), os.path.join(HERE, "units")
FREE = os.path.join(os.path.dirname(HERE), "32_free_tones", "results")
WORKERS = int(os.environ.get("RUN_WORKERS", "8"))
BELOW_NEXT = {"87": {1: 120.0, 2: 200.0}, "85": {1: 50.0, 2: 95.0}}         # the largest detuning (MHz) of the control on the D2 line, below the next excited hyperfine level
FIELD_G = 50.0
# every case: the scheme, whose further tones make a second and a third channel. The lower ground level offers its leg through the excited level of label 1 alone, where the light leaves the sublevel of the probe dark
SCHEMES = {"F'1 one": F.clock(1), "F'1 upper": F.clock(1, ("upper",)), "F'1 lower": F.clock(1, ("lower",)), "F'1 upper+lower": F.clock(1, ("upper", "lower")),
           "F'2 one": F.clock(2), "F'2 upper": F.clock(2, ("upper",)), "F'2 second": F.clock(2, second=True), "stretched one": F.stretched(), "stretched second": F.stretched(True)}
CASES = [(line, name) for line in ("D1", "D2") for name in SCHEMES]
# the settings with one channel from which each search begins, the best of searches with ten radii from several starts, and the coordinates of the further tones at the starts: shifts and detuning d of
# further controls, ratio and detuning of a second probe
BASE = {"D1 F'2": [1.75, -0.91, 99.0, -14.0, 36.0, -4.9, 0.37, 28.0, 0.34], "D1 F'1": [1.545, -0.94, 89.0, -18.0, 21.7, 1.0, 0.42, 5.5, 0.84], "D1 stretched": [1.89, -0.96, 25.0, -43.0, -50.0, -6.4, 0.03, -6.4, -0.08],
        "D2 F'2": [1.80, -1.09, 30.0, 13.0, 23.0, -5.2, -0.22, -43.0, 1.26], "D2 F'1": [1.28, -1.09, 29.0, -3.3, 0.5, 8.3, -0.07, -2.6, 0.66], "D2 stretched": [1.70, -1.22, 43.0, 27.0, -30.6, -56.0, -0.64, -17.5, 0.52]}
EXTRA = {"one": ([],), "leg": ([150.0, 800.0], [280.0, 540.0]), "legs": ([150.0, 100.0, 800.0], [300.0, 100.0, 510.0]), "second": ([-1.3, -60.0], [-1.1, 0.0])}


def label(line, name):
    return "%s %s" % (line, name)


def extra(name):
    return EXTRA["one" if name.endswith("one") else "second" if name.endswith("second") else "legs" if "+" in name else "leg"]


def excited(name):
    return 1 if "F'1" in name else 2


def bounds(line, name):
    p = F.FreeProblem(SCHEMES[name], line)
    lower, upper = list(p.lower), list(p.upper)
    lower[4], upper[4] = -FIELD_G, FIELD_G
    if line == "D2":
        upper[0] = np.log10(BELOW_NEXT[ISOTOPE][excited(name)])
    return lower, upper


def search(only=None):
    """every start of every case. A case with further tones also starts from the best settings without them"""
    best = {}
    with Pool(WORKERS) as pool:
        for line, name in CASES:
            case, kind = label(line, name), name.split()[0]
            if only is not None and not case.startswith(only):
                continue
            lower, upper = bounds(line, name)
            start, runs = best.get(label(line, kind + " one"), {}).get("x", BASE["%s %s" % (line, kind)]), []
            for k, more in enumerate(extra(name)):
                x0, t = np.clip(list(start) + more, lower, upper), time.time()

                def compute():
                    x, n, record = F.search(SCHEMES[name], line, x0, pool, lower=lower, upper=upper, population=28, rounds=70, seed=k, width=0.05, patience=20, tol=5e-3)
                    return dict(x=x.tolist(), n=n, evaluations=record["evaluations"])
                runs.append(keep.unit(UNITS, "search_%s_%s_%d" % (ISOTOPE, case.replace(" ", "_").replace("'", ""), k), [list(map(float, BASE["%s %s" % (line, kind)])), more, lower, upper, RADII, 0.05], compute))
                print("%sRb %s, start %d: %.4f after %d evaluations, %.0f s" % (ISOTOPE, case, k, runs[-1]["n"], runs[-1]["evaluations"], time.time() - t), np.round(runs[-1]["x"], 3).tolist(), flush=True)
            best[case] = dict(min(runs, key=lambda r: r["n"]), starts=[r["n"] for r in runs])
            store("searches.json", best)


COUNT = 1100
CLOUDS = {"best": 8, 1: 4, 2: 2, 5: 2}                             # the clouds with atoms of their own for each part of a condition, as in chapter 32, whose spread gives the error


def store(name, out):
    """writes the part of this isotope into results/NAME beside that of the other"""
    before = O.load(RESULTS, name) if os.path.exists(os.path.join(RESULTS, name)) else {}
    O.save(RESULTS, name, {**before, ISOTOPE: {**before.get(ISOTOPE, {}), **out}})


def _cloud(args):
    key, job = args
    return keep.unit(UNITS, key, [list(job[4]), job[3], job[5], job[7]], lambda: F.cloud(job))


def found(only=None):
    return {c: q for c, q in O.load(RESULTS, "searches.json")[ISOTOPE].items() if only is None or c.startswith(only)}


ONE = {"F'2 one": "clock 2", "stretched one": "stretched"}         # the cases with one channel that chapter 32 holds, with its names


def known(case, condition):
    """the row of chapter 32 for a case with one channel under a condition, or None"""
    line, name = case.split(" ", 1)
    rows = O.load(FREE, "clouds.json").get(ISOTOPE, {}).get("%s %s" % (line, ONE.get(name)), [])
    return next((r for r in rows if (r["start"], r["extinction_dB"], r["scatter_mG"]) == (condition.start, condition.extinction_dB, condition.scatter_mG)), None)


def clouds(only=None):
    q, c = found(only), F.Condition()
    jobs = [("cloud_%s_%s" % (ISOTOPE, case.replace(" ", "_").replace("'", "")) + "_%d" % s * (s > 0), (SCHEMES[case.split(" ", 1)[1]], case.split()[0], c, c.parts()[0], r["x"], COUNT, "free tones" + " %d" % s * (s > 0), EN.FAST_TENSOR))
            for case, r in q.items() for s in range(CLOUDS["best"])]
    with Pool(min(WORKERS, len(jobs))) as pool:
        got = pool.map(_cloud, jobs, chunksize=1)
    got = [F.mean_cloud(c.parts(), [got[k * CLOUDS["best"]:(k + 1) * CLOUDS["best"]]]) for k in range(len(q))]
    for (case, r), g in zip(q.items(), got):
        print("%sRb %s: %.4f +- %.4f (estimate %.4f), lost %.3f, %.1f photons" % (ISOTOPE, case, g["n_window"], g["sem_window"], r["n"], g["lost_10ms"], g["photons"]), flush=True)
    store("clouds.json", {case: known(case, c) or dict(g, x=r["x"], estimate=r["n"]) for (case, r), g in zip(q.items(), got)})


CONDITIONS = [F.Condition(extinction_dB=20.0), F.Condition(scatter_mG=10.0), F.Condition(scatter_mG=20.0)]


def conditions(only=None):
    """for the D1 line, where a second channel helps: the best case with one channel of each pair and those with a second probe, searched again for each condition. A clock pair alone does not feel the scatter of
    the field"""
    q, out = found(only), {}
    with Pool(WORKERS) as pool:
        for case, r in q.items():
            line, name = case.split(" ", 1)
            if line == "D2" or not (name.endswith("second") or name in ("F'2 one", "stretched one")):
                continue
            (lower, upper), out[case] = bounds(line, name), []
            for c in CONDITIONS:
                if c.scatter_mG and name == "F'2 one":
                    continue
                if known(case, c):
                    out[case].append(known(case, c))
                    continue
                key, t = "%s_%s_%s_%g" % (ISOTOPE, case.replace(" ", "_").replace("'", ""), c.extinction_dB, c.scatter_mG), time.time()

                def compute():
                    x, n, record = F.search(SCHEMES[name], line, r["x"], pool, c, lower, upper, population=28, rounds=30, width=0.06, patience=12, tol=0.01)
                    return dict(x=x.tolist(), n=n, evaluations=record["evaluations"])
                s = keep.unit(UNITS, "condition_" + key, [r["x"], repr(c), lower, upper, RADII], compute)
                parts = c.parts()
                each = CLOUDS[len(parts)]
                got = pool.map(_cloud, [("cloud_%s_%d" % (key, i) + "_%d" % k * (k > 0), (SCHEMES[name], line, c, part, s["x"], COUNT, "free tones" + " %d" % k * (k > 0), EN.FAST_TENSOR)) for i, part in enumerate(parts) for k in range(each)], chunksize=1)
                m = F.mean_cloud(parts, [got[i * each:(i + 1) * each] for i in range(len(parts))], O.load(RESULTS, "clouds.json")[ISOTOPE][case]["spread"])
                out[case].append(dict(extinction_dB=c.extinction_dB, scatter_mG=c.scatter_mG, x=s["x"], estimate=s["n"], **m))
                print("%sRb %s, %s dB, %g mG: %.4f +- %.4f (estimate %.4f), lost %.3f, %.0f s" % (ISOTOPE, case, c.extinction_dB, c.scatter_mG, m["n_window"], m["sem_window"], s["n"], m["lost_10ms"], time.time() - t), flush=True)
            store("conditions.json", {case: out[case]})


def resonance(name, line, x, radii):
    """how far (kHz) the narrow resonance of a pair with one channel stands above the red sideband at the distances radii: the light shift of the control sublevel by every coupling, the shared excited sublevel
    included, less that of the probe sublevel, the two-photon detuning of the tones and the local axial frequency"""
    from dataclasses import replace
    from core import d1, trap
    p, s = F.FreeProblem(SCHEMES[name], line), SCHEMES[name]
    tones, S0, out = list(p.settings(x).tones(p.model)[0]), p.model.S, []
    offset = 1e3 * ((tones[1].f_MHz - tones[0].f_MHz) - (S0.frequency(s.probe, s.excited, 0.0) - S0.frequency(s.control, s.excited, 0.0)))
    for q in np.atleast_1d(trap.profile(np.asarray(radii, float))):
        model = d1.CoherentModel(d1.Structure(x[4], p.U_MHz * q, 0.0, line, p.tensor), block=p.blocks_spec[0], extra_blocks=p.blocks_spec[1:])
        shift = dict.fromkeys((s.probe, s.control), 0.0)
        for j, g, e, Om, D in model.couplings([replace(t, rabi0_MHz=t.rabi0_MHz * np.sqrt(q)) for t in tones]):
            if g in shift:
                shift[g] += 1e3 * abs(Om) ** 2 * D / (model.S.gamma ** 2 + 2 * abs(Om) ** 2 + 4 * D ** 2) / (2 * np.pi)
        out.append(shift[s.control] - shift[s.probe] - offset - trap.axial_frequency_kHz() * np.sqrt(q))
    return out


def _across(job):
    """the rates across the core, with the couplings to the excited hyperfine levels off left out"""
    from core import d1
    from core.level_rates import Estimate
    name, line, x, off = job
    d1.EXCITED_OFF = off
    e = Estimate(F.FreeProblem(SCHEMES[name], line), x, count=24)
    d1.EXCITED_OFF = ()
    used = e.share.sum(0) > 0
    more = dict(resonance_kHz=resonance(name, line, x, e.radii[used])) if name == "F'2 one" and not off else {}
    return dict(more, r_um=e.radii[used].tolist(), cooling=(1e3 * e.down[used, 0]).tolist(), heating=(1e3 * e.up[used, 0]).tolist(), outside=e.after[used, 2].tolist(), back_us=e.after[used, 1].tolist(),
                visited=(e.weights @ e.share)[used].tolist(), n=e.mean())


WITHOUT = ", without F' = 3"


def across(only=None):
    q = found(only)
    jobs = {case: (case.split(" ", 1)[1], case.split()[0], r["x"], ()) for case, r in q.items()}
    jobs.update({case + WITHOUT: jobs[case][:3] + ((3,),) for case in ("D2 F'2 one",) if case in jobs})
    with Pool(min(WORKERS, len(jobs))) as pool:
        got = pool.map(_across, list(jobs.values()), chunksize=1)
    store("across.json", dict(zip(jobs, got)))
    print({c: round(g["n"], 4) for c, g in zip(jobs, got)}, flush=True)


ERRORS_mG = (-100.0, -50.0, -20.0, -10.0, 0.0, 10.0, 20.0, 50.0, 100.0)


def field(only=None):
    q, c = found(only), F.Condition()
    jobs = [(SCHEMES[case.split(" ", 1)[1]], case.split()[0], c, (0.0, e, 1.0), r["x"]) for case, r in q.items() for e in ERRORS_mG]
    with Pool(WORKERS) as pool:
        v = np.reshape(pool.map(F.estimate, jobs, chunksize=1), (len(q), -1))
    store("field.json", {case: dict(errors_mG=ERRORS_mG, n=row.tolist()) for case, row in zip(q, v)})
    print({case: np.round(row, 4).tolist() for case, row in zip(q, v)}, flush=True)


VARIED = (1, 2, 3, 6, 8)                                           # the ratio, the light shift, the two-photon detuning and the powers of the two pumps change


def revalue():
    """the estimates of all stored settings with the rates of core.level_rates as they are now, as the stage of this name in chapter 32"""
    with Pool(WORKERS) as pool:
        for name in ("searches.json", "conditions.json", "clouds.json"):
            q = O.load(RESULTS, name)
            for case, rows in q[ISOTOPE].items():
                line, scheme = case.split(" ", 1)
                rows = [rows] if isinstance(rows, dict) else rows
                value = lambda r: r.get("estimate", r.get("n"))
                old = [value(r) for r in rows]
                for r, n in zip(rows, F.revalued(pool, SCHEMES[scheme], line, rows)):
                    r.update({k: n for k in ("n", "estimate") if k in r})
                print(name, case, "from", np.round(old, 4).tolist(), "to", np.round([value(r) for r in rows], 4).tolist(), flush=True)
            O.save(RESULTS, name, q)


def headline():
    """the clock pair of the D1 line with a second probe, for the first page"""
    r = O.load(RESULTS, "clouds.json")["87"]["D1 F'2 second"]
    O.save(RESULTS, "headline.json", dict(n_10ms=r["n_window"], sem=r["sem_window"], start="default", label="%s on D1", what="D1 line, clock pair and stretched pair with two probes, <n> from 7 to 10 ms"))


STAGES = dict(search=search, clouds=clouds, across=across, field=field, conditions=conditions, revalue=revalue, headline=headline)


if __name__ == "__main__":
    if len(sys.argv) == 1:                                         # both isotopes, each in processes of its own
        for isotope in ("87", "85"):
            subprocess.run([sys.executable, os.path.abspath(__file__), *STAGES], env=dict(os.environ, RUN_ISOTOPE=isotope), check=True)
    for name in sys.argv[1:]:
        print(name, ISOTOPE, flush=True)
        name, _, arg = name.partition(":")
        STAGES[name](*([arg.replace("_", " ")] if arg else []))
