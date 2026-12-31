"""The computations of chapter 34. Each stage writes a file in results/, which plots.py and checks.py read:

    python run.py search     results/searches.json  the settings of the clock pair with one, two and three channels, through each excited hyperfine level, and of the stretched pair with one and two, on
                                                    both lines, searched with core.level_rates
    python run.py clouds     results/clouds.json    the moving clouds of core.ensemble at the best settings of each case
    python run.py conditions results/conditions.json one and two channels searched again in light of 20 dB and in a field that scatters, and their clouds
    python run.py across     results/across.json    the rates of cooling and heating against the distance from the axis with one and with more channels
    python run.py paths      results/paths.json    what the level F' = 3 of the D2 line does for one channel: the light shifts of the control sublevel by each tone and level, and the estimate without them
    python run.py shifting   results/shifting.json one channel without and with a tone far below resonance that shifts the two sublevels apart: searches for one atom, at 20 dB and in a dense cloud, rates and clouds
    python run.py followed   results/followed.json the narrow resonance with this tone across the core, its light shifts and its power
    python run.py toned      results/toned.json   the clock pair of the D1 line with this tone from three starts, in impure light, in a field that scatters and in dense clouds
    python run.py toned_field  results/toned_field.json  the estimate of this pair with an error of the field, at the settings of one atom in pure light
    python run.py asked      results/asked.json    the shift S of Eq. (34.1) in every light that chapter 14 has optimized, and the terms that Eq. (34.2) needs
    python run.py closer     results/closer.json   85Rb, whose next excited level lies closer: the stretched pair of the D2 line against the circular part of the lattice light, which adds to S or takes from it, with every
                                                    other setting searched at each part, and the moving clouds in linear light and at the lowest estimate
    python run.py one_laser  results/one_laser.json the narrow resonance of the clock pair across the core in the light of one laser with one EOM, at the settings of chapter 14 for pure light, and its rate of cooling
    python run.py on_axis    results/on_axis.json  the light that is best for an atom at rest on the axis, on both lines, and the moving clouds in it
    python run.py wide       results/wide.json     the clock pair in cooling light much wider than the lattice, against the detuning of the control
    python run.py still      results/still.json    the same on the D1 line while the lattice leaves the line unshifted
    python run.py nearer     the same file, with the tone also searched from other detunings
    python run.py place      results/place.json    the same against the detuning of the tone, with its power searched
    python run.py strength   results/strength.json the estimate of this pair against the shift S of Eq. (34.1), which the power of the tone sets, with every other setting searched at each power
    python run.py again      results/again.json    the clock pair of the D1 line without and with this tone, held at eight distances from the axis, in core.d1 and in the independent core.product_states
    python run.py field      results/field.json     the estimate against an error of the field for each number of channels
    python run.py elsewhere  results/elsewhere.json the estimate of every case from the hottest start and in clouds with several atoms in a site, with settings searched for each
    python run.py later      the clock pair of the D1 line with two controls near F' = 2 in searches.json, clouds.json and across.json, at the settings that the wide search of chapter 44 finds
    python run.py revalue    the estimate of every stored setting again, after a change of core/level_rates.py, in searches.json, conditions.json and clouds.json
    python run.py headline   results/headline.json  the cloud of the D1 line with a second probe, for the first page

The results are those of 87Rb. The isotope is a value of config.py, set here before core is loaded, so that RUN_ISOTOPE=85 computes a stage for the other isotope. A stage runs for some cases as search:D1, whose names begin so. Every part is stored in units/
and read back by a run that was stopped. RUN_WORKERS sets the number of processes (default 8)."""
import json
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import subprocess
import sys
import time
from dataclasses import replace
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
import numpy as np                                                 # noqa: E402
import config                                                      # noqa: E402
ISOTOPE = os.environ.get("RUN_ISOTOPE", "87")
config.ISOTOPE = int(ISOTOPE)
config.LATTICE_CIRCULAR = float(os.environ.get("RUN_CIRCULAR", "0"))          # of the stage closer
from core import lattices                                          # noqa: E402
lattices.enter(config)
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
    """for the D1 line, where a second channel lowers <n>: the best case with one channel of each pair and those with a second probe, searched again for each condition. A clock pair alone does not feel the scatter of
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
    """the estimate of every case where a cooling channel more could lower <n>: from the hottest start and in clouds with several atoms in a site, whose collisions the light has to undo again and again. The settings are searched for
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


def resonance(name, line, x, radii, wide=False):
    """how far (kHz) the narrow resonance of a pair with one channel stands above the red sideband at the distances radii, its full width at half maximum, and the excitation on the carrier over that on the red sideband: from
    the spectrum of a weak probe (core.spectrum). The probe and the control act together on the shared excited sublevels, and every other coupling of the two sublevels is a light shift and a loss. wide light is as strong everywhere
    as on the axis"""
    from dataclasses import replace
    from types import SimpleNamespace
    from core import d1, motion, spectrum, trap
    s = SCHEMES.get(name, name)                                    # the name of a case, or a scheme itself
    p = F.FreeProblem(s, line)
    tones, probe, control = p.settings(x).tones(p.model)
    at, width, carrier = [], [], []
    for q in np.atleast_1d(trap.profile(np.asarray(radii, float))):
        model = d1.CoherentModel(d1.Structure(x[4], p.U_MHz * q, 0.0, line, p.tensor), block=p.blocks_spec[0], extra_blocks=p.blocks_spec[1:])
        here = [replace(t, rabi0_MHz=t.rabi0_MHz * (1.0 if wide else np.sqrt(q))) for t in tones]
        f = spectrum.d1(SimpleNamespace(model=model, motion=motion.Lattice(config.TRAP_POWER_W * q)), SimpleNamespace(tones=lambda _: (here, probe, control)))
        at.append(1e3 * (f.peak()[0] - f.sideband) / (2 * np.pi))
        width.append(1e3 * f.narrow()[1] / (2 * np.pi))
        carrier.append(float(np.divide(*f.spectrum([0.0, f.sideband]))))
    return dict(resonance_kHz=at, width_kHz=width, carrier=carrier)


def _across(job):
    """the rates across the core"""
    from core.level_rates import Estimate
    name, line, x = job
    e = Estimate(F.FreeProblem(SCHEMES[name], line), x, count=24)
    used = e.share.sum(0) > 0
    more = resonance(name, line, x, e.radii[used]) if name == "F'2 one" else {}
    return dict(more, r_um=e.radii[used].tolist(), cooling=(1e3 * e.down[used, 0]).tolist(), heating=(1e3 * e.up[used, 0]).tolist(), outside=e.after[used, 2].tolist(), back_us=e.after[used, 1].tolist(),
                visited=(e.weights @ e.share)[used].tolist(), n=e.mean())


def across(only=None):
    q = found(only)
    jobs = {case: (case.split(" ", 1)[1], case.split()[0], r["x"]) for case, r in q.items()}
    with Pool(min(WORKERS, len(jobs))) as pool:
        got = pool.map(_across, list(jobs.values()), chunksize=1)
    store("across.json", dict(zip(jobs, got)))
    print({c: round(g["n"], 4) for c, g in zip(jobs, got)}, flush=True)


def later():
    """the search above starts from the settings of one control and turns the second one off. Chapter 44 searches every setting widely and finds a lower <n> with it"""
    case, rows = "D1 F'2 upper", O.load(os.path.join(os.path.dirname(HERE), "44_tripods", "results"), "clouds.json")["rows"]
    r = next(r for r in rows if (r["line"], r["kind"]) == ("D1", "upper"))
    store("searches.json", {case: dict(x=r["x"], n=r["estimate"])})
    store("clouds.json", {case: {k: v for k, v in r.items() if k not in ("line", "kind")}})
    store("across.json", {case: _across((case.split(" ", 1)[1], "D1", r["x"]))})


PATH_RADII = (0.0, 4.0, 8.0, 11.0, 14.0)


def _followed(line, scheme=None, x=None):
    """the terms of Eq. (34.1) for the clock pair of a line, with one channel at its settings or in another scheme at the settings x, and the narrow resonance from it and from the spectrum at the distances PATH_RADII"""
    from core import narrow, trap
    scheme, x = scheme or SCHEMES["F'2 one"], found(line + " F'2 one")[line + " F'2 one"]["x"] if x is None else x
    p = F.FreeProblem(scheme, line)
    s = p.settings(x)
    model = p.model_at(s.B_G)
    tones, probe, control = s.tones(model)
    q, red, seen = narrow.of(model, list(tones), probe, control, (scheme.probe, scheme.control), scheme.excited, line, s.B_G, p.tensor, (p, s)), sideband(PATH_RADII), resonance(scheme, line, x, PATH_RADII)
    return dict(q, closed_kHz=narrow.resonance(q, trap.profile(np.array(PATH_RADII))).tolist(), sideband_kHz=red.tolist(), whole_kHz=(red + seen["resonance_kHz"]).tolist(), carrier=seen["carrier"])


def paths():
    """which tones act through F' = 3 on |2,+1>. The control is the only sigma- tone on F = 2 and the repumper the only sigma+ one, so that the excited sublevel names the tone"""
    x = found("D2 F'2 one")["D2 F'2 one"]["x"]
    p = F.FreeProblem(SCHEMES["F'2 one"], "D2")
    s, shifts = p.settings(x), {}
    tones = s.tones(p.model)[0]
    for j, g, e, Om, D in p.model.couplings(tones):
        if g == p.scheme.control:
            key = "%s, F' = %d" % (tones[j].name, e[0])
            shifts[key] = shifts.get(key, 0.0) + 1e3 * abs(Om) ** 2 * D / (p.model.S.gamma ** 2 + 2 * abs(Om) ** 2 + 4 * D ** 2) / (2 * np.pi)
    store("paths.json", dict(shifts_kHz=shifts, r_um=list(PATH_RADII), followed={line: _followed(line) for line in ("D1", "D2")}))
    print({k: round(v, 1) for k, v in shifts.items()}, flush=True)


def _rates(job):
    """the rates of cooling and of heating of a pair at the settings x, averaged over the time that the atoms spend at each distance"""
    from core.level_rates import Estimate
    scheme, line, x = job
    e = Estimate(F.FreeProblem(scheme, line), x, count=24)
    used = e.share.sum(0) > 0
    w = (e.weights @ e.share)[used]
    return dict(r_um=e.radii[used].tolist(), cooling=(1e3 * e.down[used, 0]).tolist(), heating=(1e3 * e.up[used, 0]).tolist(), n=e.mean(), mean_cooling=float(1e3 * w @ e.down[used, 0] / w.sum()),
                mean_heating=float(1e3 * w @ e.up[used, 0] / w.sum()))


FAR_MHz, SHIFTING_LOG = -1500.0, (1.7, 1.8, 1.9, 2.0)              # the detuning of the shifting tone and the logarithms of its reduced Rabi frequency (MHz) at the starts of its search
DENSE = 14                                                         # the partners of an atom in a cloud of 1e5 atoms
SHIFTED = {"D1 F'2 one": "D1 clock, AOMs", "D1 stretched one": "D1 stretched, AOMs", "D2 F'2 one": "D2 clock, AOMs", "D2 stretched one": "D2 stretched, AOMs"}          # the pairs, and their names in the common search of chapter 14


def shifting(only=None):
    """one channel without and with a tone far below resonance that shifts its two sublevels apart, with every setting searched: one atom in a site in pure light, one at 20 dB, and a cloud of 1e5 atoms"""
    from core import optima as OPT
    from core.search import evolution
    common = {(q["name"], q["extinction_dB"]): q["y"] for q in O.load(os.path.join(os.path.dirname(HERE), "14_polarization", "results"), "equal.json")["rows"]}
    conditions = {"alone": F.Condition(), "impure": F.Condition(extinction_dB=20.0), "dense": F.Condition(struck=OPT.struck(DENSE))}
    with Pool(WORKERS) as pool:
        for case in (only,) if only else SHIFTED:
            (line, kind), out = case.split(" ", 1), {}
            base, x0 = SCHEMES[kind], list(map(float, common.get((SHIFTED[case], None), found(case)[case]["x"])))
            for name, c in conditions.items():
                for tone in (False, True):
                    scheme = F.shifted(base) if tone else base
                    p = F.FreeProblem(scheme, line)
                    starts = [list(x0) + [FAR_MHz, v] for v in SHIFTING_LOG] if tone else [list(x0)]
                    if tone:
                        starts += [q[:2] + [10.0, 0.0] + q[4:] for q in starts] + [list(x0) + [FAR_MHz, -1.0]]
                    if name != "alone":                            # and from the settings of one atom in pure light
                        starts.append(out["alone, %s" % ("shifting tone" if tone else "no further tone")]["x"])

                    def compute():
                        v = F.estimates(pool, scheme, line, c, starts)
                        x, best, record = evolution(lambda X: np.log(F.estimates(pool, scheme, line, c, X)), np.array(starts[int(np.nanargmin(v))]), p.lower, p.upper, population=24, rounds=90, width=0.10, patience=22, tol=0.003)
                        return dict(x=[float(q) for q in x], n=float(np.exp(best)), evaluations=record["evaluations"])
                    key = "%s, %s" % (name, "shifting tone" if tone else "no further tone")
                    out[key] = keep.unit(UNITS, "shifting_%s_%s_%s" % (case.replace(" ", "_").replace("'", ""), name, tone), [starts, repr(c)], compute)
                    print("%-18s %-28s estimate %.4f" % (case, key, out[key]["n"]), np.round(out[key]["x"], 2).tolist(), flush=True)
            first = {k: q["x"] for k, q in out.items()}
            for key in list(out):                                  # and along the gradient from the best settings of every condition
                name, said = key.split(", ")
                points = [x for k, x in first.items() if k.endswith(said)]
                s = keep.unit(UNITS, "shifting_settled_%s_%s_%s" % (case.replace(" ", "_").replace("'", ""), name, said.split(" ")[0]), [points, repr(conditions[name])],
                              lambda: F.settle(pool, F.shifted(base) if said == "shifting tone" else base, line, conditions[name], points))
                if s["n"] < out[key]["n"]:
                    out[key] = s
                print("%-18s %-28s estimate %.4f" % (case, key, out[key]["n"]), np.round(out[key]["x"], 2).tolist(), flush=True)
            jobs = {k: (F.shifted(base) if "no further" not in k else base, line, q["x"]) for k, q in out.items() if k.startswith("alone")}
            for k, q in zip(jobs, pool.map(_rates, list(jobs.values()), chunksize=1)):
                out[k]["rates"] = q
            c = conditions["alone"]
            for k, (scheme, _, x) in jobs.items():
                tag = "shifting_cloud_%s_%s" % (case.replace(" ", "_").replace("'", ""), "tone" if "no further" not in k else "none")
                got = pool.map(_cloud, [("%s_%d" % (tag, i), (scheme, line, c, c.parts()[0], x, COUNT, "free tones" + " %d" % i * (i > 0), EN.FAST_TENSOR)) for i in range(CLOUDS["best"])], chunksize=1)
                out[k]["cloud"] = F.mean_cloud(c.parts(), [got])
                print("%-18s %-28s clouds %.4f +- %.4f, lost %.3f, %.0f photons" % (case, k, out[k]["cloud"]["n_window"], out[k]["cloud"]["sem_window"], out[k]["cloud"]["lost_10ms"], out[k]["cloud"]["photons"]), flush=True)
            store("shifting.json", {case: out})


def _off(job):
    """the estimate with the power of some tones in error by one factor, while every frequency stays"""
    from core.level_rates import Estimate
    scheme, line, x, tones, factor = job
    return Estimate(F.FreeProblem(scheme, line, powers={t: factor for t in tones}), x).mean()


POWER_ERRORS = (0.90, 0.95, 0.98, 1.0, 1.02, 1.05, 1.10)


def followed(only=None):
    """the narrow resonance of each pair without and with its shifting tone across the core, and the terms of the tone: its light shifts of the two sublevels, and the power that it takes"""
    from core import aom, constants, d1, trap
    out, radii = {}, np.linspace(0.0, 18.0, 37)
    for case, q in O.load(RESULTS, "shifting.json")[ISOTOPE].items():
        (line, kind), rows = case.split(" ", 1), {}
        for key, tone in (("no further tone", False), ("shifting tone", True)):
            x = q["alone, " + key]["x"]
            scheme = F.shifted(SCHEMES[kind]) if tone else SCHEMES[kind]
            rows[key] = dict(resonance(scheme, line, x, radii), terms=_followed(line, scheme, x))          # the terms of Eq. (34.1)
            if tone:
                p = F.FreeProblem(scheme, line)
                tones = list(p.settings(x).tones(p.model)[0])
                k = len(tones) - 1
                moved = {g: sum(1e3 * abs(Om) ** 2 * D / (p.model.S.gamma ** 2 + 2 * abs(Om) ** 2 + 4 * D ** 2) / (2 * np.pi) for j, g2, e, Om, D in p.model.couplings(tones) if (j, g2) == (k, g)) for g in (scheme.probe, scheme.control)}
                line_of = lambda B: (lambda S: S.frequency(scheme.probe, scheme.excited, 0.0) - S.frequency(scheme.control, scheme.excited, 0.0))(d1.Structure(B, p.U_MHz, 0.0, line, p.tensor))
                rows[key]["slope_Hz_mG"] = float(1e3 * (line_of(x[4] + 0.05) - line_of(x[4] - 0.05)) / 0.1)          # of the transition of the pair with the field, 1 MHz/G = 1000 Hz/mG
                rows[key].update(probe_kHz=moved[scheme.probe], control_kHz=moved[scheme.control], detuning_MHz=float(x[-2]), power_uW=1e6 * aom.power_W(line, 10 ** x[-1]), control_uW=1e6 * aom.power_W(line, tones[0].rabi0_MHz),
                                 field_G=float(x[4]), aom_MHz=0.5 * abs(tones[0].f_MHz - tones[k].f_MHz),          # of an AOM in double pass that makes the tone from the light of the control
                                 beat_MHz=min(abs(abs(t.f_MHz - tones[k].f_MHz) - h) for t in tones[:k] for h in (0.0, constants.GROUND_HFS_MHZ)))          # how far its beat notes stay from the Raman transitions
                groups = {"control": ("control",), "shifting tone": ("shifting tone",), "every tone": tuple(t.name for t in tones)}          # the last for light from one laser
                with Pool(WORKERS) as pool:
                    n = pool.map(_off, [(scheme, line, x, names, v) for names in groups.values() for v in POWER_ERRORS], chunksize=1)
                rows[key]["errors"] = {name: n[i * len(POWER_ERRORS):(i + 1) * len(POWER_ERRORS)] for i, name in enumerate(groups)}
        rows["dense"] = dict(terms=_followed(line, scheme, q["dense, shifting tone"]["x"]))          # and those of the settings for a cloud of 1e5 atoms with the tone
        out[case] = rows
        print(case, {k: round(v, 2) for k, v in rows["shifting tone"].items() if isinstance(v, float)}, {k: np.round(v, 4).tolist() for k, v in rows["shifting tone"]["errors"].items()}, flush=True)
    store("followed.json", dict(out, factors=list(POWER_ERRORS), r_um=radii.tolist(), sideband_kHz=sideband(radii).tolist()))


SHARES = (0.7, 0.75, 0.8, 0.825, 0.85, 0.875, 0.9, 0.95)             # of the stage asked


def asked():
    """the terms of Eq. (34.1) for the lights that chapter 14 has optimized for each extinction ratio, those of the clock pair at 25 G among them, and chapter 28 for each depth of the lattice at 1064 nm. None of their
    searches holds Eq. (34.2). edge has p_e in each lattice"""
    from core import narrow
    here, there = narrow.edge(), os.path.join(os.path.dirname(HERE), "14_polarization", "results")
    lights = [(r["name"], r) for r in O.load(there, "equal.json")["rows"]] + [("D2 clock, EOM, 25 G", r) for r in O.load(there, "high_field.json")["rows"] if (r["tag"], r["R"]) == ("held", 0.5)]
    rows, every = [dict(name=said, extinction_dB=r["extinction_dB"], n_window=r["n_window"], terms=narrow.terms(", ".join(said.split(", ")[:2]), r["y"], r["extinction_dB"])) for said, r in lights], lights
    for r in rows:
        print("%-20s %-5s S = %+.2f, asked %+.2f" % (r["name"], r["extinction_dB"], narrow.counted(r["terms"]), narrow.asked(r["terms"], here["p"])), flush=True)
    lights = {}
    for r in O.load(os.path.join(os.path.dirname(HERE), "28_lattice_map", "results"), "optima.json")["rows"].values():
        if r["wavelength_nm"] == config.TRAP_WAVELENGTH_NM:
            lights.setdefault(r["power_W"], []).append([r["name"], r["y"]])
    depths = lattices.farm(__file__, [(config.TRAP_WAVELENGTH_NM, W, None, dict(lights=lights[W])) for W in sorted(lights)], min(WORKERS, 4), "asked_here")
    shares = []                                                    # other shares of the time that set the edge of the cloud, over the lights of the D2 line
    for share in SHARES:
        e, far = narrow.edge(share), []
        for said, r in [q for q in every if q[0].startswith("D2")]:
            q = narrow.terms(", ".join(said.split(", ")[:2]), r["y"], r["extinction_dB"], e["r_um"])
            far.append(narrow.counted(q) - narrow.asked(q, e["p"]))
        shares.append(dict(e, rms=float(np.sqrt(np.mean(np.square(far)))), mean=float(np.mean(far))))
        print("%.3g of the time, within %.1f um: S less Eq. (34.2) %.3f rms, %+.3f in the mean" % (share, e["r_um"], shares[-1]["rms"], shares[-1]["mean"]), flush=True)
    store("asked.json", dict(edge=here, rows=rows, depths=depths, shares=shares))


def asked_here():
    """p_e and the terms of Eq. (34.1) for the given lights in the lattice of this process"""
    from core import narrow, trap
    print(json.dumps(dict(power_W=config.TRAP_POWER_W, depth_uK=trap.depth_uK(), edge=narrow.edge(), rows=[dict(name=name, terms=narrow.terms(name, y)) for name, y in lattices.case()["lights"]])))


CLOSER_PARTS, CLOSER_CLOUDS = (-0.6, -0.45, -0.3, -0.15, 0.0, 0.15, 0.3, 0.45, 0.6, 0.75), 8          # of the stage closer


def _closer_cloud(job):
    from core.lattices import Serial
    x, k = job
    p = F.FreeProblem(F.stretched(), "D2")
    s = EN.evaluate(p, [x], 1100, "closer level %d" % k, Serial(), state=p.scheme.probe, numerics=dict(EN.FAST_TENSOR, batch=11000))[0]
    return {q: float(s[q]) for q in ("n_window", "sem_window", "lost_10ms", "P0")}


def closer_here():
    """in the lattice light of this process: the settings of the lowest estimate from the best of the given starts, or the terms of Eq. (34.1) or the moving clouds at given settings"""
    from core import narrow
    from core.search import descent
    q, scheme = json.loads(os.environ["CLOSER"]), F.stretched()
    p = F.FreeProblem(scheme, "D2")
    lower, upper, steps = (np.array(v, float) for v in (p.lower, p.upper, p.steps))
    upper[0], lower[4], upper[4] = np.log10(BELOW_NEXT["85"][2]), -FIELD_G, FIELD_G
    if q.get("terms"):
        s = p.settings(np.asarray(q["x"], float))
        model = p.model_at(s.B_G)
        tones, probe, control = s.tones(model)
        print(json.dumps(narrow.of(model, list(tones), probe, control, (scheme.probe, scheme.control), scheme.excited, "D2", s.B_G, p.tensor, (p, s))))
        return
    with Pool(WORKERS) as pool:
        if q.get("clouds"):
            print(json.dumps(pool.map(_closer_cloud, [(q["x"], k) for k in range(q["clouds"])], chunksize=1)))
            return
        logs = lambda points: np.log(F.estimates(pool, scheme, "D2", F.Condition(), [np.clip(x, lower, upper).tolist() for x in points]))
        v = logs(q["starts"])
        x, value, _ = descent(logs, np.clip(q["starts"][int(np.nanargmin(v))], lower, upper), lower, upper, steps, rounds=20)
    print(json.dumps(dict(x=x.tolist(), n=float(np.exp(value)))))


def closer():
    from core import narrow

    def ask(key, A, **q):
        env = dict(os.environ, RUN_ISOTOPE="85", RUN_CIRCULAR="%g" % A, CLOSER=json.dumps(q))
        run = lambda: json.loads(subprocess.run([sys.executable, os.path.abspath(__file__), "closer_here"], stdout=subprocess.PIPE, text=True, env=env, check=True).stdout.strip().splitlines()[-1])
        return keep.unit(UNITS, "closer_%s_%g" % (key, A), [A, q], run)
    there = O.load(os.path.join(os.path.dirname(HERE), "24_tolerances", "results"), "single.json")["clouds"]["85 D2 stretched, AOMs"]
    best = {0.0: ask("first", 0.0, starts=[r["y"][:9] for r in there.values() if r.get("y")])}
    for A in sorted(CLOSER_PARTS, key=abs)[1:]:                    # outward from linear light, each from its neighbor
        best[A] = ask("first", A, starts=[best[min((B for B in best if B * A >= 0), key=lambda B: abs(B - A))]["x"]])
        print("circular part %+.2f: %.5f" % (A, best[A]["n"]), flush=True)
    for turn in range(2):                                          # and again from both neighbors
        before = dict(best)
        for i, A in enumerate(CLOSER_PARTS):
            r = ask("turn%d" % turn, A, starts=[before[B]["x"] for B in CLOSER_PARTS[max(i - 1, 0):i + 2]])
            best[A] = min(best[A], r, key=lambda r: r["n"])
    edge, rows = narrow.edge()["p"], []
    for A in CLOSER_PARTS:
        q = ask("shifts", A, x=best[A]["x"], terms=True)
        rows.append(dict(circular=A, x=best[A]["x"], n=best[A]["n"], S=(q["others_kHz"] + q["lattice_kHz"]) / q["axial_kHz"], counted=float(narrow.counted(q)), asked=float(narrow.asked(q, edge)), terms=q))
        print("circular part %+.2f: %.5f, S %+.2f, counted %+.2f, asked %+.2f" % (A, rows[-1]["n"], rows[-1]["S"], rows[-1]["counted"], rows[-1]["asked"]), flush=True)
    for r in [next(r for r in rows if r["circular"] == 0), min(rows, key=lambda r: r["n"])]:
        n = [c["n_window"] for c in ask("clouds", r["circular"], x=r["x"], clouds=CLOSER_CLOUDS)]
        r.update(n_window=float(np.mean(n)), sem_window=float(np.std(n, ddof=1) / np.sqrt(len(n))))
        print("circular part %+.2f: clouds %.4f +- %.4f" % (r["circular"], r["n_window"], r["sem_window"]), flush=True)
    O.save(RESULTS, "closer.json", dict(p_e=edge, rows=rows))


def one_laser(count=37):
    """the clock pair with the light of one laser and one EOM on both lines: the narrow resonance from the spectrum of a weak probe, its full width at half maximum, the red sideband (kHz) and the rate of cooling from n = 1 (1/ms)"""
    from dataclasses import replace
    from types import SimpleNamespace
    from core import cloud, level_rates, narrow, optima, spectrum
    out = {}
    for name in ("D2 clock, EOM", "D1 clock, EOM"):
        r = next(r for r in O.load(os.path.join(os.path.dirname(HERE), "14_polarization", "results"), "equal.json")["rows"] if r["name"] == name and r["extinction_dB"] is None)
        p, x = optima.point(name, r["y"])
        s = p.settings(np.asarray(x, float))
        e, (tones, probe, control) = level_rates.Estimate(p, x, count=count), s.tones(p.model_at(s.B_G))
        used, rows = e.share.sum(0) > 0, []
        for q in e.radii[used]:
            site = cloud.Site(p, q)
            model = site.model(s)
            here = [replace(t, rabi0_MHz=np.sqrt(site.p) * t.rabi0_MHz) for t in tones]
            f = spectrum.d1(SimpleNamespace(model=model, motion=site.motion), SimpleNamespace(tones=lambda _: (here, probe, control)), next(k for k, b in enumerate(model.coherent) if tuple(b["ground"]) == ((1, -1), (2, 1))))
            rows.append([1e3 * v / (2 * np.pi) for v in (f.peak()[0], f.narrow()[1], f.sideband)])
        at, width, red = np.transpose(rows).tolist()
        out[name] = dict(r_um=e.radii[used].tolist(), resonance_kHz=at, width_kHz=width, sideband_kHz=red, cooling=(1e3 * e.down[used, 0]).tolist(), terms=narrow.terms(name, r["y"]))
        near = np.abs(np.subtract(at, red))[e.radii[used] <= 14.0]
        print("%s: S = %.2f omega_z, within %.0f kHz of the sideband out to 14 um" % (name, out[name]["terms"]["others_kHz"] / out[name]["terms"]["axial_kHz"], near.max()), flush=True)
    store("one_laser.json", out)


STRENGTHS = (0.02, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 2.0)       # of the stage strength: the power of the shifting tone over that of its best settings


def _at_strength(job):
    """the lowest estimate with the frequency of the shifting tone and, where held names it, its power held, from the settings with the tone and from those without it"""
    from core.level_rates import Estimate
    from core.search import descent
    scheme, line, starts, held = job
    p = F.FreeProblem(scheme, line)
    lower, upper, best = np.array(p.lower, float), np.array(p.upper, float), None
    for i, v in zip((-2, -1), held):
        if v is not None:
            lower[i], upper[i] = v - 1e-9, v + 1e-9

    def value(points):
        out = []
        for x in points:
            try:
                out.append(np.log(Estimate(F.FreeProblem(scheme, line), x).mean()))
            except (ValueError, FloatingPointError, StopIteration, np.linalg.LinAlgError):
                out.append(np.inf)
        return np.array(out)
    for x in starts:
        y, v, _ = descent(value, np.clip(x, lower, upper), lower, upper, p.steps, rounds=16)
        if best is None or v < best[1]:
            best = (y, v)
    return dict(n=float(np.exp(best[1])), x=[float(v) for v in best[0]])


def strength():
    """the estimate of the clock pair of the D1 line against the shift S that the tone gives it, and the terms of Eq. (34.1) at each point"""
    line, kind = TONED.split(" ", 1)
    q, scheme = O.load(RESULTS, "shifting.json")[ISOTOPE][TONED], F.shifted(SCHEMES[kind])
    tone, bare = q["alone, shifting tone"]["x"], q["alone, no further tone"]["x"]
    jobs = [(scheme, line, [tone, list(bare) + tone[-2:]], [tone[-2], tone[-1] + 0.5 * float(np.log10(part))]) for part in STRENGTHS]
    with Pool(WORKERS) as pool:
        got = pool.map(_at_strength, jobs, chunksize=1)
    rows = [dict(part=part, terms=_followed(line, scheme, r["x"]), **r) for part, r in zip(STRENGTHS, got)]
    for r in rows:
        print("%.2f of the power: S = %.2f, estimate %.4f" % (r["part"], r["terms"]["others_kHz"] / r["terms"]["axial_kHz"], r["n"]), flush=True)
    store("strength.json", dict(rows=rows))


NEARER_MHZ = (300.0, 600.0, 1200.0)                                # of the stage nearer, below the transitions of F = 2


MOVED_KHZ = (-120.0, -60.0, 60.0)                                  # of the stage nearer: the tones of the pair from the dark resonance, both detunings together


def nearer(only=None):
    """the searches of the stage shifting once more. With the tone they start from the same light shift at other detunings of the tone, since the estimate changes little along this direction and the first search can end anywhere in
    the valley. Without it they start with the dark resonance moved, which is the other way to fulfill Eq. (34.2). Where the settings improve, the clouds of one atom in a site follow"""
    from core import optima as OPT
    whole = O.load(RESULTS, "shifting.json")[ISOTOPE]
    conditions = {"alone": F.Condition(), "impure": F.Condition(extinction_dB=20.0), "dense": F.Condition(struck=OPT.struck(DENSE))}
    with Pool(WORKERS) as pool:
        for case in (only,) if only else whole:
            (line, kind), out, tag = case.split(" ", 1), dict(whole[case]), case.replace(" ", "_").replace("'", "")
            scheme = F.shifted(SCHEMES[kind])
            for name, c in conditions.items():
                key = name + ", no further tone"
                x = list(out[key]["x"])
                points = [x[:2] + [x[2] + d, x[3] + d] + x[4:] for d in MOVED_KHZ] + [list(out["alone, no further tone"]["x"])] * (name != "alone")
                found_ = [keep.unit(UNITS, "bare_%s_%s_%d" % (tag, name, i), [q, repr(c)], lambda: F.settle(pool, SCHEMES[kind], line, c, [q])) for i, q in enumerate(points)]
                best = min(found_, key=lambda q: q["n"])
                print("%-18s %-24s %.5f before, now %s" % (case, key, out[key]["n"], np.round([q["n"] for q in found_], 5).tolist()), flush=True)
                if best["n"] < 0.99 * out[key]["n"]:
                    out[key] = dict(best)
                    if name == "alone":
                        out[key]["rates"] = _rates((SCHEMES[kind], line, best["x"]))
                        got = pool.map(_cloud, [("shifting_cloud_%s_none_%d" % (tag, i), (SCHEMES[kind], line, c, c.parts()[0], best["x"], COUNT, "free tones" + " %d" % i * (i > 0), EN.FAST_TENSOR)) for i in range(CLOUDS["best"])], chunksize=1)
                        out[key]["cloud"] = F.mean_cloud(c.parts(), [got])
                        print("   clouds %.4f +- %.4f" % (out[key]["cloud"]["n_window"], out[key]["cloud"]["sem_window"]), np.round(best["x"], 2).tolist(), flush=True)
            for name, c in conditions.items():
                key = name + ", shifting tone"
                x = list(out[key]["x"])
                D0, v0 = (abs(x[-2]), x[-1]) if x[-1] > 0.5 else (600.0, 1.6)          # a tone that the search has turned off starts with a shift of the size that the D1 line needs
                points = [x[:-2] + [-D, v0 + 0.5 * float(np.log10(D / D0))] for D in NEARER_MHZ] + [list(out["alone, shifting tone"]["x"])] * (name != "alone")
                found_ = [keep.unit(UNITS, "nearer_%s_%s_%d" % (tag, name, i), [q, repr(c)], lambda: F.settle(pool, scheme, line, c, [q])) for i, q in enumerate(points)]
                best = min(found_, key=lambda q: q["n"])
                print("%-18s %-24s %.5f before, now %s at %s MHz" % (case, key, out[key]["n"], np.round([q["n"] for q in found_], 5).tolist(), np.round([q["x"][-2] for q in found_]).tolist()), flush=True)
                if best["n"] < 0.99 * out[key]["n"]:
                    out[key] = dict(best)
                    if name == "alone":
                        out[key]["rates"] = _rates((scheme, line, best["x"]))
                        got = pool.map(_cloud, [("shifting_cloud_%s_tone_%d" % (tag, i), (scheme, line, c, c.parts()[0], best["x"], COUNT, "free tones" + " %d" % i * (i > 0), EN.FAST_TENSOR)) for i in range(CLOUDS["best"])], chunksize=1)
                        out[key]["cloud"] = F.mean_cloud(c.parts(), [got])
                        print("   clouds %.4f +- %.4f" % (out[key]["cloud"]["n_window"], out[key]["cloud"]["sem_window"]), np.round(best["x"], 2).tolist(), flush=True)
            store("shifting.json", {case: out})


PLACES_MHZ = (150.0, 300.0, 500.0, 800.0, 1200.0, 2500.0, 4000.0)   # of the stage place, below the transitions of F = 2


def place():
    """the estimate of the clock pair of the D1 line against the detuning of the shifting tone, with its power and every other setting searched at each point: how far from the lines the tone has to be"""
    line, kind = TONED.split(" ", 1)
    q, scheme = O.load(RESULTS, "shifting.json")[ISOTOPE][TONED], F.shifted(SCHEMES[kind])
    tone = q["alone, shifting tone"]["x"]
    far = lambda D: list(tone[:-2]) + [-D, tone[-1] + 0.5 * float(np.log10(D / abs(tone[-2])))]          # the same shift on the axis
    with Pool(WORKERS) as pool:
        got = pool.map(_at_strength, [(scheme, line, [far(D)], [-D, None]) for D in PLACES_MHZ], chunksize=1)
    rows = [dict(detuning_MHz=-D, **r) for D, r in zip(PLACES_MHZ, got)] + [dict(detuning_MHz=float(tone[-2]), n=q["alone, shifting tone"]["n"], x=tone)]
    rows.sort(key=lambda r: r["detuning_MHz"])
    for r in rows:
        print("%.0f MHz: estimate %.4f" % (r["detuning_MHz"], r["n"]), np.round(r["x"], 2).tolist(), flush=True)
    store("place.json", dict(rows=rows))


WIDE_MHZ, WIDE_CLOUDS = (16.0, 22.0, 31.0, 45.0, 63.0, 90.0, 130.0), 6          # of the stage wide: the detunings of the control, and the clouds at the best one


ON_AXIS = ("D1 clock, AOMs", "D1 stretched, AOMs", "D2 clock, AOMs", "D2 stretched, AOMs", "D2 clock, EOM")          # of the stage on_axis, the names of core.optima


def _in_that_light(job):
    from core import optima
    name, y, k = job
    return optima.cloud(UNITS, "on_axis_%s_%d" % (name.replace(" ", "_").replace(",", ""), k), name, y, k)


def _at_rest(job):
    """<n> of an atom at rest on the axis after 10 ms, from the master equation of core.d1"""
    from core import cloud, manifold, optima
    name, y = job
    p, x = optima.point(name, y)
    p.every_path = True
    s, site = p.settings(np.asarray(x, float)), cloud.Site(p, 0.0)
    every, probe, control = s.tones(p.model_at(s.B_G))
    model = site.model(s)
    L = model.build(every, probe, control, 7, eta=site.eta, nodes=4, secular=False)
    return float(manifold.occupation(L, L.evolve_quick(model.start(L, 8.0, state=optima.home(name)), 1e4, order=12, tol=1e-9)))


def on_axis():
    """the light that is best for an atom at rest on the axis, searched from the light of chapter 14 for the moving cloud and from 1024 settings spread over the whole range, and eight moving clouds in it"""
    from core import optima
    moving = {r["name"]: r["y"] for r in O.load(os.path.join(os.path.dirname(HERE), "14_polarization", "results"), "equal.json")["rows"] if r["extinction_dB"] is None}
    rows = []
    with Pool(WORKERS) as pool:
        for name in ON_AXIS:
            ends = [optima.search(name, [moving[name]], pool, start="rest")] + optima.other_minima(name, moving[name], pool, start="rest")["found"]
            best = min(ends, key=lambda r: r["n"])
            n = [r["n_window"] for r in pool.map(_in_that_light, [(name, best["y"], k) for k in range(8)], chunksize=1)]
            rest, other = pool.map(_at_rest, [(name, best["y"]), (name, moving[name])], chunksize=1)
            rows.append(dict(name=name, y=best["y"], rest=rest, estimate=best["n"], ends=sorted(r["n"] for r in ends), n_window=float(np.mean(n)), sem_window=float(np.std(n, ddof=1) / np.sqrt(len(n))), rest_in_the_light_of_the_cloud=other))
            print("%s: an atom at rest %.5f and the cloud %.4f +- %.4f in the light that is best for this atom, which has %.5f in the light of the cloud" % (name, rest, rows[-1]["n_window"], rows[-1]["sem_window"], other), flush=True)
    O.save(RESULTS, "on_axis.json", dict(rows=rows))


def _wide(job):
    """the lowest estimate of the clock pair at one detuning of the control with every other setting searched, in the light of the guided mode or in light as strong everywhere as on the axis (uniform)"""
    from core.level_rates import Estimate
    from core.search import descent
    line, light, MHz, turn, starts = job
    p = F.FreeProblem(SCHEMES["F'2 one"], line)
    p.wide = light == "uniform"
    lower, upper = np.array(p.lower, float), np.array(p.upper, float)
    lower[0], upper[0] = np.log10(MHz) - 1e-9, np.log10(MHz) + 1e-9

    def value(points):
        out = []
        for x in points:
            try:
                out.append(np.log(Estimate(p, x).mean()))
            except (ValueError, FloatingPointError, StopIteration, np.linalg.LinAlgError):
                out.append(np.inf)
        return np.array(out)

    def compute():
        got = [descent(value, np.clip(x, lower, upper), lower, upper, p.steps, rounds=25)[:2] for x in starts]
        y, v = min(got, key=lambda q: q[1])
        return dict(line=line, light=light, MHz=MHz, n=float(np.exp(v)), x=[float(q) for q in y])
    return keep.unit(UNITS, "wide_%s_%s_%g_%d" % (line, light, MHz, turn), [[list(map(float, x)) for x in starts]], compute)


def _wide_cloud(job):
    """one moving cloud at the settings x in one of the two lights"""
    line, light, x, k = job

    def compute():
        p = F.FreeProblem(SCHEMES["F'2 one"], line)
        p.wide = light == "uniform"
        s = EN.evaluate(p, [np.array(x)], 1100, "wide light %d" % k, lattices.Serial(), state=SCHEMES["F'2 one"].probe, start="default", numerics=dict(EN.FAST_TENSOR, batch=11000, levels=16))[0]
        return {q: float(s[q]) for q in ("n_window", "lost_10ms", "P0", "photons")}
    return keep.unit(UNITS, "wide_cloud_%s_%s_%d" % (line, light, k), [[float(q) for q in x]], compute)


def wide():
    """the clock pair in cooling light much wider than the lattice, against the detuning of the control, beside the same in the guided mode"""
    from core import trap
    cases, found_ = [(line, light) for line in ("D1", "D2") for light in ("guided", "uniform")], {}
    known = {line: O.load(RESULTS, "searches.json")[ISOTOPE][line + " F'2 one"]["x"] for line in ("D1", "D2")}
    with Pool(WORKERS) as pool:
        for turn in range(2):
            jobs = []
            for line, light in cases:
                for i, MHz in enumerate(WIDE_MHZ):
                    if turn:                                       # from the settings at this and at the neighboring detunings
                        starts = [found_[line, light, m]["x"] for m in WIDE_MHZ[max(i - 1, 0):i + 2]]
                    else:
                        starts = [known[line], known[line][:2] + [30.0, 20.0] + known[line][4:]]
                    jobs.append((line, light, MHz, turn, starts))
            for r in pool.imap(_wide, jobs, chunksize=1):
                k = (r["line"], r["light"], r["MHz"])
                if k not in found_ or r["n"] < found_[k]["n"]:
                    found_[k] = r
                print("%s, %s light, %3.0f MHz, turn %d: %.5f" % (*k, turn, r["n"]), np.round(r["x"], 2).tolist(), flush=True)
        best = {c: min((r for k, r in found_.items() if k[:2] == c), key=lambda r: r["n"]) for c in cases}
        got = pool.map(_wide_cloud, [(*c, best[c]["x"], k) for c in cases for k in range(WIDE_CLOUDS)], chunksize=1)
    clouds = []
    for i, c in enumerate(cases):
        part = got[i * WIDE_CLOUDS:(i + 1) * WIDE_CLOUDS]
        n = np.array([q["n_window"] for q in part])
        terms = _followed(c[0], SCHEMES["F'2 one"], best[c]["x"])
        if c[1] == "uniform":                                      # Eq. (A34.4), and the narrow resonance in this light
            p = np.asarray(trap.profile(np.array(PATH_RADII)), float)
            terms["closed_kHz"] = (terms["own_kHz"] / (1 + terms["moved_MHz"] / terms["Delta_MHz"] * (1 - p)) - terms["delta_eff_kHz"]).tolist()
            terms["whole_kHz"] = (sideband(PATH_RADII) + resonance("F'2 one", c[0], best[c]["x"], PATH_RADII, True)["resonance_kHz"]).tolist()
        clouds.append(dict(line=c[0], light=c[1], MHz=best[c]["MHz"], x=best[c]["x"], estimate=best[c]["n"], n_window=float(n.mean()), sem_window=float(n.std(ddof=1) / np.sqrt(len(n))), r_um=list(PATH_RADII), terms=terms,
                           **{q: float(np.mean([v[q] for v in part])) for q in ("lost_10ms", "P0", "photons")}))
        print("%s, %s light, clouds at %.0f MHz: %.5f +- %.5f" % (*c, clouds[-1]["MHz"], clouds[-1]["n_window"], clouds[-1]["sem_window"]), flush=True)
    store("wide.json", dict(rows=list(found_.values()), clouds=clouds))


def still():
    """the clock pair of the D1 line in wide light while the lattice leaves the line unshifted: the lowest estimate at some of the detunings of the stage wide, which tests that this shift moves the narrow resonance"""
    best = next(c for c in O.load(RESULTS, "wide.json")[ISOTOPE]["clouds"] if (c["line"], c["light"]) == ("D1", "uniform"))["x"]
    jobs = [(config.TRAP_WAVELENGTH_NM, config.TRAP_POWER_W, None, dict(lines=1e-6, MHz=MHz, x=best)) for MHz in (31.0, 45.0, 63.0, 90.0)]
    rows = lattices.farm(__file__, jobs, WORKERS, "still_here")
    store("still.json", dict(rows=rows))


def still_here():
    """one detuning of the stage still, in the lattice of this process"""
    q = lattices.case()
    print(json.dumps(_wide(("D1", "uniform", q["MHz"], 90, [q["x"][:2] + [e] + q["x"][3:] for e in (q["x"][2], 0.0, 80.0)]))))


AGAIN_UM, AGAIN_LEVELS, AGAIN_UK, AGAIN_US = (0.0, 2.0, 4.0, 6.0, 8.0, 10.0, 12.0, 14.0), 6, 8.0, (1e3, 3e3, 1e4)          # of the stage again: the distances, the axial levels, the axial temperature at the start and the times


def _held_there(job):
    """<n> of an atom held at a distance from the axis, from the master equation of core.d1 and from core.product_states, which shares only the measured constants with it"""
    from core import product_states as PS
    scheme, line, x, r_um = job
    p = F.FreeProblem(scheme, line)
    p.every_path = True                                            # the paths through the excited sublevels as amplitudes
    return PS.beside(p, x, r_um, scheme.probe, AGAIN_LEVELS, AGAIN_UK, AGAIN_US)


def again():
    """the clock pair of the D1 line without and with the shifting tone, held at a distance from the axis, in two programs"""
    q, base = O.load(RESULTS, "shifting.json")[ISOTOPE][TONED], SCHEMES[TONED.split(" ", 1)[1]]
    cases = [(key, r) for key in ("no further tone", "shifting tone") for r in AGAIN_UM]
    jobs = [(F.shifted(base) if key == "shifting tone" else base, "D1", q["alone, " + key]["x"], r) for key, r in cases]
    out = {}
    with Pool(WORKERS) as pool:
        for (key, r), got in zip(cases, pool.imap(_held_there, jobs, chunksize=1)):
            out.setdefault(key, []).append(got)
            print("%-16s %4.0f um: %s against %s" % (key, r, np.round(got["core"], 4).tolist(), np.round(got["second"], 4).tolist()), flush=True)
    store("again.json", dict(rows=out, times_us=list(AGAIN_US), levels=AGAIN_LEVELS, start_uK=AGAIN_UK))


TONED = "D1 F'2 one"                                                # the pair whose shifting tone the stage toned follows through the conditions of the study
TONED_CONDITIONS = (F.Condition(), F.Condition("colder"), F.Condition("hotter"), F.Condition(extinction_dB=20.0), F.Condition(extinction_dB=10.0), F.Condition(scatter_mG=100.0))


def _crowded(job):
    """one cloud whose atoms collide with a number of partners in their sites (core.collisions)"""
    from core import optima as OPT
    from core.collisions import Partners
    from core.lattices import Serial
    key, scheme, line, x, number, k = job

    def compute():
        p = F.FreeProblem(scheme, line)
        p.partners = Partners(number)
        s = EN.evaluate(p, [x], COUNT, "free tones" + " %d" % k * (k > 0), Serial(), state=scheme.probe, numerics=dict(EN.FAST_TENSOR, levels=OPT.SHARED_LEVELS, batch=10 * COUNT))[0]
        return dict({q: float(s[q]) for q in ("n_window", "lost_10ms", "P0", "photons")}, home=float(s["ground"]["%d,%+d" % scheme.probe]["pop"]))
    return keep.unit(UNITS, key, [scheme.name, list(map(float, x)), number, k, COUNT, OPT.SHARED_LEVELS], compute)


def alone(c, x0):
    """the row of one atom in a site in pure light and a steady field, from the stage shifting"""
    q = O.load(RESULTS, "shifting.json")[ISOTOPE][TONED]["alone, shifting tone"]
    return dict(start=c.start, extinction_dB=c.extinction_dB, scatter_mG=c.scatter_mG, partners=0.0, x=list(map(float, x0)), estimate=q["n"], **{k: q["cloud"][k] for k in ("n_window", "sem_window", "lost_10ms", "P0", "photons", "home")})


def toned():
    """the clock pair of the D1 line with the shifting tone from three starts, in impure light, in a field that scatters and in clouds of 1e4 and 1e5 atoms: the settings searched for each condition, and the clouds. A second run
    goes on from the settings of the first one and from those of one atom in pure light"""
    from core import optima as OPT
    line, kind = TONED.split(" ", 1)
    scheme, x0, rows = F.shifted(SCHEMES[kind]), O.load(RESULTS, "shifting.json")[ISOTOPE][TONED]["alone, shifting tone"]["x"], []
    p = F.FreeProblem(scheme, line)
    crowds = [(number, F.Condition(struck=OPT.struck(number))) for number in OPT.PARTNERS[1:]]
    first = O.load(RESULTS, "toned.json")[ISOTOPE]["rows"] if os.path.exists(os.path.join(RESULTS, "toned.json")) else []
    with Pool(WORKERS) as pool:
        for number, c in [(0.0, c) for c in TONED_CONDITIONS] + crowds:
            if c == F.Condition() and not number:                  # the clouds of the stage shifting
                rows.append(alone(c, x0))
                continue
            before = [r["x"] for r in first if (r["start"], r["extinction_dB"], r["scatter_mG"], r["partners"]) == (c.start, c.extinction_dB, c.scatter_mG, number)]
            key = "toned_%s_%s_%g_%g" % (c.start, c.extinction_dB, c.scatter_mG, number)

            def compute():
                if c == F.Condition() or c.scatter_mG:             # a scatter leaves the clock pair as it is
                    return dict(x=list(map(float, x0)), n=float(F.estimates(pool, scheme, line, c, [x0])[0]))
                if before:
                    return min((F.settle(pool, scheme, line, c, [x]) for x in before + [list(map(float, x0))]), key=lambda q: q["n"])
                x, n, record = F.search(scheme, line, x0, pool, c, p.lower, p.upper, population=28, rounds=60, width=0.08, patience=16, tol=0.01)
                return F.settle(pool, scheme, line, c, [x.tolist(), x0])
            q = keep.unit(UNITS, key, [list(map(float, x0)), repr(c), number, p.lower, p.upper] + ([before] if before else []), compute)
            parts = c.parts()
            each = CLOUDS["best"] if len(parts) == 1 else CLOUDS[len(parts)]
            if number:
                got = pool.map(_crowded, [("%s_cloud_%d" % (key, k), scheme, line, q["x"], number, k) for k in range(each)], chunksize=1)
                n = np.array([g["n_window"] for g in got])
                m = dict({k: float(np.mean([g[k] for g in got])) for k in ("lost_10ms", "P0", "photons", "home")}, n_window=float(n.mean()), sem_window=float(n.std(ddof=1) / np.sqrt(len(n))))
            else:
                got = pool.map(_cloud, [("%s_cloud_%d_%d" % (key, i, k), (scheme, line, c, part, q["x"], COUNT, "free tones" + " %d" % k * (k > 0), EN.FAST_TENSOR)) for i, part in enumerate(parts) for k in range(each)], chunksize=1)
                m = F.mean_cloud(parts, [got[i * each:(i + 1) * each] for i in range(len(parts))])
            rows.append(dict(start=c.start, extinction_dB=c.extinction_dB, scatter_mG=c.scatter_mG, partners=number, x=q["x"], estimate=q["n"], **m))
            print("%s, %s dB, %g mG, %g partners: %.4f +- %.4f (estimate %.4f), lost %.3f" % (c.start, c.extinction_dB, c.scatter_mG, number, m["n_window"], m["sem_window"], q["n"], m["lost_10ms"]), np.round(q["x"], 2).tolist(), flush=True)
    store("toned.json", dict(rows=rows))


TONED_ERRORS_mG = (0.0, 25.0, 50.0, 100.0, 150.0, 200.0, 300.0, 400.0, 500.0, 700.0, 1000.0)


def toned_field():
    """the estimate of the pair of the stage toned with an error of the field of both signs, the higher one of the two"""
    line, kind = TONED.split(" ", 1)
    x = O.load(RESULTS, "shifting.json")[ISOTOPE][TONED]["alone, shifting tone"]["x"]
    jobs = [(F.shifted(SCHEMES[kind]), line, F.Condition(), (0.0, sign * e, 1.0), x) for e in TONED_ERRORS_mG for sign in (1, -1)]
    with Pool(WORKERS) as pool:
        n = np.reshape(pool.map(F.estimate, jobs, chunksize=1), (-1, 2)).max(axis=1)
    store("toned_field.json", dict(errors_mG=TONED_ERRORS_mG, n=n.tolist()))
    print(dict(zip(TONED_ERRORS_mG, np.round(n, 5).tolist())), flush=True)


ERRORS_mG = (-100.0, -85.0, -70.0, -60.0, -50.0, -40.0, -30.0, -20.0, -15.0, -10.0, -5.0, 0.0, 5.0, 10.0, 15.0, 20.0, 30.0, 40.0, 50.0, 60.0, 70.0, 85.0, 100.0)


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
    O.save(RESULTS, "headline.json", dict(n_window=r["n_window"], sem=r["sem_window"], start="default", label="%s on D1", what="D1 line, clock pair and stretched pair with two probes, <n> from 7 to 10 ms"))


# in the order of a run of every stage
STAGES = dict(search=search, clouds=clouds, conditions=conditions, across=across, later=later, elsewhere=elsewhere, paths=paths, shifting=shifting, followed=followed, toned=toned, toned_field=toned_field, asked=asked, asked_here=asked_here,
              one_laser=one_laser, closer_here=closer_here, strength=strength, nearer=nearer, place=place, wide=wide, still=still, still_here=still_here, again=again, field=field, revalue=revalue, headline=headline)
INNER = ("asked_here", "still_here", "closer_here")                # called by other stages in processes of their own, and left out of the run of every stage
if ISOTOPE == "87":
    STAGES.update(occupied=occupied, on_axis=on_axis, closer=closer)              # the collisions of 85Rb, with other scattering lengths, are not in the model, and core.optima holds the light of 87Rb


if __name__ == "__main__":
    if sys.argv[1:] in (["-h"], ["--help"]):
        sys.exit(print(__doc__))
    for name in " ".join(sys.argv[1:]).split() or [s for s in STAGES if s not in INNER]:
        print(name, ISOTOPE, flush=True)
        name, _, arg = name.partition(":")
        STAGES[name](*([arg.replace("_", " ")] if arg else []))
