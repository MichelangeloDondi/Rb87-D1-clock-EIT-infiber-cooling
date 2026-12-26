"""The computations of chapter 34. Each stage writes a file in results/, which plots.py and checks.py read:

    python run.py search     results/searches.json  the settings of the clock pair with one, two and three channels, through each excited hyperfine level, and of the stretched pair with one and two, on
                                                    both lines, searched with core.level_rates
    python run.py clouds     results/clouds.json    the moving clouds of core.ensemble at the best settings of each case
    python run.py conditions results/conditions.json one and two channels searched again in light of 20 dB and in a field that scatters, and their clouds
    python run.py across     results/across.json    the rates of cooling and heating against the distance from the axis with one and with more channels
    python run.py paths      results/paths.json    what the level F' = 3 of the D2 line does for one channel: the light shifts of the control sublevel by each tone and level, and the estimate without them
    python run.py field      results/field.json     the estimate against an error of the field for each number of channels
    python run.py elsewhere  results/elsewhere.json the estimate of every case from the hottest start and in clouds with several atoms in a site, with settings searched for each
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


OCCUPIED, OCCUPIED_CLOUDS = "D1 F'2 second", 8                      # the case with two probes in sites with partners, and the clouds for each number of them


def _occupied(job):
    """one cloud of the case with two probes whose atoms collide with a number of partners in their sites (core.collisions)"""
    from core import optima as OPT
    from core.collisions import Partners
    from core.lattices import Serial
    key, x, number, k = job
    line, name = OCCUPIED.split(" ", 1)

    def compute():
        p = F.FreeProblem(SCHEMES[name], line)
        p.partners = Partners(number)
        s = EN.evaluate(p, [x], COUNT, "free tones" + " %d" % k * (k > 0), Serial(), state=SCHEMES[name].probe, numerics=dict(EN.FAST_TENSOR, levels=OPT.SHARED_LEVELS, batch=10 * COUNT))[0]
        return dict({q: float(s[q]) for q in ("n_window", "lost_10ms", "P0", "photons")}, home=float(s["ground"]["%d,%+d" % SCHEMES[name].probe]["pop"]))
    return keep.unit(UNITS, key, [list(map(float, x)), number, k, COUNT, OPT.SHARED_LEVELS], compute)


def occupied():
    """two probes with a few and with many atoms in each site (core.optima.PARTNERS): the settings searched for each number from those of one atom, and the clouds there"""
    from core import optima as OPT
    line, name = OCCUPIED.split(" ", 1)
    alone, rows = O.load(RESULTS, "clouds.json")["87"][OCCUPIED]["x"], []
    (lower, upper), near = bounds(line, name), alone
    with Pool(WORKERS) as pool:
        for number in OPT.PARTNERS[1:]:
            c = F.Condition(struck=OPT.struck(number))

            def compute():
                x, n, record = F.search(SCHEMES[name], line, near, pool, c, lower, upper, population=28, rounds=50, width=0.08, patience=15, tol=0.01)
                return dict(x=x.tolist(), n=n, evaluations=record["evaluations"], before=float(F.estimates(pool, SCHEMES[name], line, c, [alone])[0]))
            q = keep.unit(UNITS, "occupied_%g" % number, [list(map(float, near)), number, lower, upper, RADII], compute)
            near = q["x"]
            got = pool.map(_occupied, [("occupied_cloud_%g_%d" % (number, k), q["x"], number, k) for k in range(OCCUPIED_CLOUDS)], chunksize=1)
            n = np.array([g["n_window"] for g in got])
            rows.append(dict(name=OCCUPIED, partners=number, x=q["x"], estimate=q["n"], estimate_before=q["before"], n_window=float(n.mean()), sem_window=float(n.std(ddof=1) / np.sqrt(len(n))), clouds=n.tolist(),
                             **{k: float(np.mean([g[k] for g in got])) for k in ("lost_10ms", "P0", "photons", "home")}))
            print("%s, %g partners: %.4f +- %.4f, estimate %.4f, with the settings of one atom %.4f" % (OCCUPIED, number, rows[-1]["n_window"], rows[-1]["sem_window"], q["n"], q["before"]), np.round(q["x"], 3).tolist(), flush=True)
    O.save(RESULTS, "occupied.json", dict(rows=rows))


ELSEWHERE = ("hot", "few", "many")                                 # of the stage elsewhere: from 400/60 uK, and in clouds of 1e4 and of 1e5 atoms with the length of the molasses


def elsewhere(only=None):
    """the estimate of every case where a cooling channel more could pay: from the hottest start and in clouds with several atoms in a site, whose collisions the light has to undo again and again. The settings are searched for
    each condition, from those of one atom, from those of the condition before and, with further tones, from the best settings without them"""
    from core import optima as OPT
    conditions = dict(hot=F.Condition("hotter"), few=F.Condition(struck=OPT.struck(OPT.PARTNERS[1])), many=F.Condition(struck=OPT.struck(OPT.PARTNERS[2])))
    alone, rows = O.load(RESULTS, "searches.json")[ISOTOPE], {}
    with Pool(WORKERS) as pool:
        for line, name in CASES:
            case, kind = label(line, name), name.split()[0]
            if only is not None and not case.startswith(only):
                continue
            lower, upper = bounds(line, name)
            for where in ELSEWHERE:
                c, one = conditions[where], rows.get((label(line, kind + " one"), where))
                starts = [alone[case]["x"]] + ([list(one["x"]) + more for more in extra(name)] if one and not name.endswith("one") else []) + ([rows[case, "few"]["x"]] if where == "many" else [])
                starts, t = [np.clip(s, lower, upper).tolist() for s in starts], time.time()

                def compute():
                    first = F.estimates(pool, SCHEMES[name], line, c, starts)
                    best = None
                    for k in np.argsort(np.where(np.isfinite(first), first, np.inf))[:2]:
                        x, n, record = F.search(SCHEMES[name], line, starts[k], pool, c, lower, upper, population=28, rounds=50, seed=int(k), width=0.06, patience=15, tol=0.01)
                        if best is None or n < best["n"]:
                            best = dict(x=x.tolist(), n=n, evaluations=record["evaluations"])
                    return dict(best, starts=[None if not np.isfinite(v) else float(v) for v in first])
                q = rows[case, where] = keep.unit(UNITS, "elsewhere_%s_%s_%s" % (ISOTOPE, case.replace(" ", "_").replace("'", ""), where), [starts, repr(c), lower, upper, RADII], compute)
                print("%sRb %s, %s: %.4f from" % (ISOTOPE, case, where, q["n"]), [None if v is None else round(v, 4) for v in q["starts"]], np.round(q["x"], 3).tolist(), "%.0f s" % (time.time() - t), flush=True)
    import fcntl
    with open(os.path.join(UNITS, "elsewhere.lock"), "w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        store("elsewhere.json", {"%s; %s" % k: q for k, q in rows.items()})


def sideband(radii):
    """the frequency (kHz) of the red sideband from n = 1 at the distances radii, from the levels of a site"""
    from core import motion, trap
    return np.array([1e3 * np.diff(motion.Lattice(config.TRAP_POWER_W * q).energies(2))[0] / (2 * np.pi) for q in np.atleast_1d(trap.profile(np.asarray(radii, float)))])


def resonance(name, line, x, radii):
    """how far (kHz) the narrow resonance of a pair with one channel stands above the red sideband at the distances radii, and its full width at half maximum: the maximum of the spectrum of a weak probe
    (core.spectrum). The probe and the control act together on the shared excited sublevels, and every other coupling of the two sublevels is a light shift and a loss"""
    from dataclasses import replace
    from types import SimpleNamespace
    from core import d1, motion, spectrum, trap
    s = SCHEMES.get(name, name)                                    # the name of a case, or a scheme itself
    p = F.FreeProblem(s, line)
    tones, probe, control = p.settings(x).tones(p.model)
    at, width = [], []
    for q in np.atleast_1d(trap.profile(np.asarray(radii, float))):
        model = d1.CoherentModel(d1.Structure(x[4], p.U_MHz * q, 0.0, line, p.tensor), block=p.blocks_spec[0], extra_blocks=p.blocks_spec[1:])
        here = [replace(t, rabi0_MHz=t.rabi0_MHz * np.sqrt(q)) for t in tones]
        f = spectrum.d1(SimpleNamespace(model=model, motion=motion.Lattice(config.TRAP_POWER_W * q)), SimpleNamespace(tones=lambda _: (here, probe, control)))
        at.append(1e3 * (f.peak()[0] - f.sideband) / (2 * np.pi))
        width.append(1e3 * f.narrow()[1] / (2 * np.pi))
    return dict(resonance_kHz=at, width_kHz=width)


def _across(job):
    """the rates across the core, with the couplings to the excited hyperfine levels off left out"""
    from core import d1
    from core.level_rates import Estimate
    name, line, x, off = job
    d1.EXCITED_OFF = off
    e = Estimate(F.FreeProblem(SCHEMES[name], line), x, count=24)
    d1.EXCITED_OFF = ()
    used = e.share.sum(0) > 0
    more = resonance(name, line, x, e.radii[used]) if name == "F'2 one" and not off else {}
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


def _without(job):
    """the estimate of the clock pair of the D2 line and its narrow resonance without some couplings of the upper ground level to F' = 3"""
    from core import d1
    from core.level_rates import Estimate
    x, off = job
    d1.COUPLINGS_OFF = off
    try:
        return dict(resonance("F'2 one", "D2", x, PATH_RADII), n=Estimate(F.FreeProblem(SCHEMES["F'2 one"], "D2"), x, count=24).mean())
    finally:
        d1.COUPLINGS_OFF = ()


PATH_RADII = (0.0, 4.0, 8.0, 11.0, 14.0)


def _followed(line):
    """the terms of Eq. (34.1) for the clock pair of a line at the settings of one channel, and the narrow resonance from it and from the spectrum at the distances PATH_RADII"""
    from core import trap
    x = found(line + " F'2 one")[line + " F'2 one"]["x"]
    p = F.FreeProblem(SCHEMES["F'2 one"], line)
    tones = p.settings(x).tones(p.model)[0]
    S0, sch, wz, profile, red = p.model.S, p.scheme, trap.axial_frequency_kHz(), np.asarray(trap.profile(np.array(PATH_RADII)), float), sideband(PATH_RADII)
    others = [1e3 * v / (2 * np.pi) for v in p.pair_shifts(p.model, tones)[:2]]
    own = next(1e3 * (np.hypot(D, abs(Om)) - D) / 2 / (2 * np.pi) for j, g, e, Om, D in p.model.couplings(tones) if (j, g, e) == (0, sch.control, sch.excited))
    from core import d1
    bare = d1.Structure(x[4], 0.0, 0.0, line, p.tensor)
    moved, D = S0.frequency(sch.control, sch.excited, 0.0) - bare.frequency(sch.control, sch.excited, 0.0), 10 ** x[0]          # of the line by the lattice on the axis, and the detuning there (MHz)
    S = others[0] - others[1]
    closed = own * profile / (1 + moved / D * (1 - profile)) + S * (1 - profile) - x[3]
    return dict(own_kHz=own, others_kHz=S, moved_MHz=moved, Delta_MHz=D, delta_eff_kHz=float(x[3]), axial_kHz=wz, closed_kHz=closed.tolist(), sideband_kHz=red.tolist(),
                whole_kHz=(red + resonance("F'2 one", line, x, PATH_RADII)["resonance_kHz"]).tolist())


def paths():
    """which tones act through F' = 3 on |2,+1>. The control is the only sigma- tone on F = 2 and the repumper the only sigma+ one, so that the excited sublevel names the tone"""
    from core import structure
    x = found("D2 F'2 one")["D2 F'2 one"]["x"]
    p = F.FreeProblem(SCHEMES["F'2 one"], "D2")
    s, shifts = p.settings(x), {}
    tones = s.tones(p.model)[0]
    for j, g, e, Om, D in p.model.couplings(tones):
        if g == p.scheme.control:
            key = "%s, F' = %d" % (tones[j].name, e[0])
            shifts[key] = shifts.get(key, 0.0) + 1e3 * abs(Om) ** 2 * D / (p.model.S.gamma ** 2 + 2 * abs(Om) ** 2 + 4 * D ** 2) / (2 * np.pi)
    of = {q: tuple((g, (3, g[1] + q)) for g in structure.STATES if g[0] == 2) for q in (-1, 1)}
    cases = {"whole atom": (), "control": of[-1], "repumper": of[1], "both": of[-1] + of[1]}
    with Pool(min(WORKERS, len(cases))) as pool:
        got = dict(zip(cases, pool.map(_without, [(x, off) for off in cases.values()], chunksize=1)))
    store("paths.json", dict(shifts_kHz=shifts, r_um=list(PATH_RADII), without=got, followed={line: _followed(line) for line in ("D1", "D2")}))
    print({k: round(v, 1) for k, v in shifts.items()}, {k: round(v["n"], 4) for k, v in got.items()}, flush=True)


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


STAGES = dict(elsewhere=elsewhere, search=search, clouds=clouds, across=across, paths=paths, field=field, conditions=conditions, revalue=revalue, headline=headline)
if ISOTOPE == "87":
    STAGES["occupied"] = occupied                                  # the collisions of 85Rb, with other scattering lengths, are not in the model


if __name__ == "__main__":
    if len(sys.argv) == 1:                                         # both isotopes, each in processes of its own
        for isotope in ("87", "85"):
            subprocess.run([sys.executable, os.path.abspath(__file__), *STAGES], env=dict(os.environ, RUN_ISOTOPE=isotope), check=True)
    for name in sys.argv[1:]:
        print(name, ISOTOPE, flush=True)
        name, _, arg = name.partition(":")
        STAGES[name](*([arg.replace("_", " ")] if arg else []))
