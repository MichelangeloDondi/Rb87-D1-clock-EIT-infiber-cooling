"""The computations of chapter 37. Each stage writes a file in results/, which plots.py and checks.py read:

    python run.py light      results/light.json      EIT cooling with free tones on the D2 line, the clock pair and the stretched pair for every start, extinction ratio and scatter of the field together
    python run.py map        results/map.json        the Raman pulses of chapter 36 for the same conditions together
    python run.py one_laser  results/one_laser.json  the stretched pair of the D2 line in the light of one laser with an EOM, in impure light and in a field that scatters, with settings searched for each point
    python run.py steady     results/steady.json     the schemes whose settings of a steady field serve every scatter, with the largest scatter
    python run.py after      results/after.json      Raman pulses that follow EIT cooling, in the light of the design of chapter 13 and with free tones
    python run.py noise      results/noise.json      the four schemes with a lattice whose depth fluctuates
    python run.py shared     results/shared.json     the four schemes with several atoms in each site, which collide
    python run.py removal    results/removal.json    for the four schemes the occupation that an atom of each axial level has over the time until it is cold, and the quanta that a collision gives
    python run.py sampled    results/collisions.json the rate of the collisions of Eq. (23.2) and of the atoms of the cloud, one difference after the other, and with partners whose velocities the trap limits
    python run.py together   results/together.json   the four schemes with settings searched for 1.4, 5 and 14 partners in the site
    python run.py crossed    results/crossed.json    the two leading schemes with 5 partners, for two numbers of axial levels and two distributions of the partners' velocities
    python run.py vapor      results/vapor.json       the pulses on 85Rb in the clouds that the vapor of 1e4 and of 1e5 atoms of 87Rb gives
    python run.py experiments results/experiments.json  the model of EIT cooling with the light of two published experiments on 85Rb in free-space lattices (core.lattice_eit)
    python run.py stray       results/stray.json        the first one of them in a field of 10 mG along the motion, the residual field of the second one
    python run.py released    results/released.json     the levels of the atoms of the second one of them after the cooling, and the colder part of their velocities after a slow release of the lattice, which the paper states
    python run.py tweezer    results/tweezer.json    one 87Rb atom in an optical tweezer with the light of a third published experiment on EIT cooling, on the D2 line (core.tweezer)
    python run.py longer     results/longer.json     the schemes of the D2 line followed to 20 ms, twice the time of the study, in pure light and at 20 and 10 dB
    python run.py longer_own results/longer_own.json both pairs with settings searched for the last 3 of 20 ms, and their clouds
    python run.py rates      results/rates.json      <n> of both pairs against the time up to 50 ms in the rate model of the searches, on both lines in the light of one laser
    python run.py headline   results/headline.json   the numbers of the first page, from the other results
    python run.py errors     results/errors.json     the four schemes and the second clock pair in laboratories with errors of every kind at once, drawn at random, in the estimates of the searches
    python run.py errors_d1  results/errors_d1.json  the same laboratories for the two lights of the D1 line whose sublevels a further tone (chapter 34) or the lattice (chapter 39) shifts
    python run.py revalue    results/light.json      the estimate of every stored setting again, after a change of core/level_rates.py

The settings start from those of chapters 32 and 36, whose own conditions are read from their results. Every part is stored in units/ and read back by a run that was stopped. A stage runs for one pair as
light:D2_clock. RUN_WORKERS sets the number of processes (default 8), and
RUN_FROM_THE_END=1 lets a second computer take the clouds of the stage light from the last one. In the stage errors the lattice and the start are parameters of config.py, so that each laboratory has a process of its own, which
sets them before core loads."""
import json
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from dataclasses import replace
from functools import partial
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
import config                                                      # noqa: E402

DRAW = json.loads(os.environ.get("LABORATORY", "null"))            # the laboratory of this process (stage errors)
if DRAW:
    config.TRAP_POWER_W, config.MODE_RADIUS_UM = config.TRAP_POWER_W * DRAW["lattice"], DRAW["radius_um"]
    config.STARTS = dict(config.STARTS, default=(DRAW["T_uK"], 0.15 * DRAW["T_uK"]))
config.LATTICE_CIRCULAR = float(os.environ.get("RUN_CIRCULAR", "0"))          # of the stage errors_d1
ALONE = ("experiments", "released", "stray", "vapor", "tweezer")   # stages of their own process, four for the other isotope and one for another trap
if sys.argv[1:] in (["experiments"], ["released"], ["stray"], ["vapor"]):
    config.ISOTOPE = 85
if sys.argv[1:] == ["tweezer"]:
    config.TRAP_WAVELENGTH_NM = 851.0                              # that of core.tweezer.TRAP_NM
import numpy as np                                                 # noqa: E402
from core import clouds as CL, ensemble as EN, free as F, keep, optimize as O, raman_cooling as RC, raman_schemes as RS, trap          # noqa: E402
from core.lattices import Serial                                   # noqa: E402
from core.level_rates import RADII                                 # noqa: E402
from core.shelving import Atoms                                    # noqa: E402

RESULTS, UNITS = os.path.join(HERE, "results"), os.path.join(HERE, "units")
if os.environ.get("RUN_LATE"):                                     # the estimates of the stage longer_own, in every process of its pool
    from core import level_rates
    level_rates.Estimate.mean.__defaults__ = ((1.7e4, 1.85e4, 2e4),)
FREE, PULSES = (os.path.join(os.path.dirname(HERE), c, "results") for c in ("32_free_tones", "36_raman_cooling"))
WORKERS, COUNT = int(os.environ.get("RUN_WORKERS", "8")), 1100
STARTS, PURITIES, SCATTERS = ("colder", "default", "hotter"), (None, 20.0, 10.0), (0.0, 10.0, 20.0, 50.0, 100.0)
of = lambda c: (c.start, c.extinction_dB, c.scatter_mG)
key_of = lambda r: (r["start"], r["extinction_dB"], r["scatter_mG"])


def store(name, out):
    before = O.load(RESULTS, name) if os.path.exists(os.path.join(RESULTS, name)) else {}
    O.save(RESULTS, name, {**before, **out})


def map_():
    """every start, extinction ratio and scatter together. The line of the pulses on m = 0 moves by 0.37 kHz with 100 mG, so that the scatter does not change them"""
    done = O.load(PULSES, "pairs.json")["87"]
    with Pool(WORKERS) as pool:
        for name in ("end", "m = 0"):
            s, rows = RS.SCHEMES[name], {key_of(r): r for r in done[name]}
            for start in STARTS:
                for dB in PURITIES:
                    for mG in SCATTERS if s["slope"] > 0.1 else (0.0,):
                        c = F.Condition(start, dB, mG)
                        if of(c) not in rows:
                            near = rows.get((start, dB, 0.0)) or rows.get((start, None, 0.0)) or done[name][0]
                            r = rows[of(c)] = RS.searched(pool, partial(keep.unit, UNITS), name, c, near["x"], False)
                            print("%s, %s, %s dB, %g mG: %.5f +- %.5f (estimate %.5f)" % (name, start, dB, mG, r["n_window"], r["sem_window"], r["estimate"]), flush=True)
                store("map.json", {name: [r for k, r in rows.items() if k[1] in PURITIES and k[2] in SCATTERS]})


LIGHT = {"D2 clock": (0.0,), "D2 stretched": (0.0, 10.0, 20.0)}    # the scatter of the field that each pair is computed for. The clock pair does not feel it
FIELD_G, TOP_MHz = 50.0, {1: 120.0, 2: 200.0}                      # the bounds of chapter 32


# the trajectories of the clouds of each part of a condition, by the number of its parts. Several clouds have atoms of their own, and their spread gives the error
CLOUDS_OF = {1: (COUNT,) * 4, 2: (COUNT,) * 2, 5: (COUNT,) * 2, 10: (COUNT // 2,)}


def _light_cloud(args):
    key, job = args
    return keep.unit(UNITS, key, [list(job[4]), job[3], job[5], job[7]], lambda: F.cloud(job))


def light(only=None):
    """the settings of every condition one after the other, each search from a neighbor. The second searches of core.free.again follow. The clouds of all conditions then run together, so that no process waits"""
    schemes = {"D2 clock 2": F.clock(2), "D2 clock 1": F.clock(1), "D2 stretched": F.stretched()}
    known, jobs, owner, found = O.load(FREE, "clouds.json")["87"], [], [], {}
    with Pool(WORKERS) as pool:
        for pair, scatters in LIGHT.items():
            if only is not None and pair != only:
                continue
            case = next(k for k in known if k.startswith(pair))   # with the excited level that chapter 32 found better
            line, scheme, rows = case.split(" ", 1)[0], schemes[case], {key_of(r): r for r in known[case]}
            searched, first = [], lambda r: r.get("x_first", r["x"])          # the second search of chapter 32 came after the searches from its rows
            p, found[case] = F.FreeProblem(scheme, line), rows
            lower, upper = list(p.lower), list(p.upper)
            lower[4], upper[4], upper[0] = -FIELD_G, FIELD_G, np.log10(TOP_MHz[scheme.excited[0]])
            for start in STARTS:
                for dB in PURITIES:
                    for mG in scatters:
                        c, t = F.Condition(start, dB, mG), time.time()
                        if of(c) in rows:
                            continue
                        near = rows.get((start, dB, 0.0)) or rows.get(("default", dB, mG)) or rows.get(("default", None, mG)) or rows["default", None, 0.0]
                        key = "%s_%s_%s_%g" % (case.replace(" ", "_"), start, dB, mG)

                        def compute():
                            x, n, record = F.search(scheme, line, first(near), pool, c, lower, upper, population=28, rounds=12, width=0.03, patience=8, tol=0.02)
                            return dict(x=x.tolist(), n=n, evaluations=record["evaluations"])
                        q = keep.unit(UNITS, "light_" + key, [first(near), repr(c), lower, upper, RADII], compute)
                        rows[of(c)] = dict(start=start, extinction_dB=dB, scatter_mG=mG, x=q["x"], estimate=q["n"])
                        searched.append(of(c))
                        print("%s, %s, %s dB, %g mG: estimate %.4f, %.0f s" % (case, start, dB, mG, q["n"], time.time() - t), flush=True)
            every = list(rows)
            moved = F.again(pool, scheme, line, list(rows.values()), lower, upper, lambda name, inputs, compute: keep.unit(UNITS, "light_%s_%s" % (case.replace(" ", "_"), name), inputs + [RADII], compute))
            for condition, r in rows.items():
                if condition not in searched and condition not in [every[i] for i in moved]:          # a row of chapter 32 with its clouds
                    continue
                c, key = F.Condition(*condition), "%s_%s_%s_%g" % ((case.replace(" ", "_"),) + condition)
                r["estimate"] = r.get("n", r["estimate"])
                for i, part in enumerate(c.parts()):
                    for k, count in enumerate(CLOUDS_OF[len(c.parts())]):
                        jobs.append(("light_cloud_%s_%d_%d%s" % (key, i, k, "_half" * (count < COUNT)), (scheme, line, c, part, r["x"], count, "free tones" + " %d" % k * (k > 0), EN.FAST_TENSOR)))
                        owner.append((case, condition, i))
        way = -1 if os.environ.get("RUN_FROM_THE_END") else 1          # two computers that share the folder units/ meet in the middle
        got = pool.map(_light_cloud, jobs[::way], chunksize=1)[::way]
    alike = {}                                                     # the conditions with several clouds, by the number of their parts, for the spread of <n> of clouds of COUNT trajectories
    for case, rows in found.items():
        for c in {o[1] for o in owner if o[0] == case}:
            parts = F.Condition(*c).parts()
            q = [[g for g, o in zip(got, owner) if o == (case, c, i)] for i in range(len(parts))]
            if len(q[0]) > 1:
                alike.setdefault(len(parts), []).append((parts, q))
    for case, rows in found.items():
        each = {c: [[g for g, o in zip(got, owner) if o == (case, c, i)] for i in range(len(F.Condition(*c).parts()))] for c in sorted({o[1] for o in owner if o[0] == case}, key=str)}
        for condition, q in each.items():
            parts = F.Condition(*condition).parts()
            relative = F.alike(alike[len(parts)]) if len(parts) in alike else max(map(F.alike, alike.values()))          # two parts, the phases, or five or ten with the nodes of the field
            m = F.mean_cloud(parts, q, relative)
            if len(q[0]) == 1:                                     # one cloud of fewer trajectories for each part
                m["sem_window"] = float(relative * np.sqrt(COUNT / CLOUDS_OF[len(parts)][0]) * m["n_window"])
            rows[condition].update(m)
            print("%s, %s, %s dB, %g mG:" % ((case,) + condition), "%.4f +- %.4f (estimate %.4f), lost %.3f" % (m["n_window"], m["sem_window"], rows[condition]["estimate"], m["lost_10ms"]), flush=True)
        store("light.json", {case: list(rows.values())})


STEADY = {"m = 0": "m = 0", "D2 clock 2": "D2 clock 2"}            # the schemes whose settings of a steady field serve every scatter of the field
STEADY_CLOUDS = 4


def _steady_cloud(job):
    name, c, part, x, k = job
    if name in RS.SCHEMES:
        return RS.cloud((name, c, part[1], x, k))
    return F.cloud((F.clock(2), "D2", c, part, x, COUNT, "free tones" + " %d" % k * (k > 0), EN.FAST_TENSOR))


def steady():
    """a test of the schemes of STEADY: their clouds at the settings of a steady field without scatter and with the largest one, in pure light and at the lowest extinction ratio. The clouds of one number hold the same atoms"""
    tables, rows, jobs = {**O.load(RESULTS, "map.json"), **O.load(RESULTS, "light.json")}, [], []
    for name in STEADY:
        for dB in (None, min(v for v in PURITIES if v)):
            x = next(r["x"] for r in tables[name] if key_of(r) == ("default", dB, 0.0))
            for mG in (0.0, max(SCATTERS)):
                c = F.Condition("default", dB, mG)
                parts = [(0.0, e, w) for e, w in RS.field_parts(c)] if name in RS.SCHEMES else c.parts()          # the pumping light of the pulses keeps no coherence, so that its impurity has no phase
                rows.append((name, dB, mG, parts))
                jobs += [(name, c, part, x, k) for part in parts for k in range(STEADY_CLOUDS)]
    named = lambda j: "steady_%s_%s_%g_%g_%g_%d" % (j[0].replace(" ", "").replace("=", ""), j[1].extinction_dB, j[1].scatter_mG, j[2][0], j[2][1], j[4])
    with Pool(WORKERS) as pool:
        got = [pool.apply_async(keep.unit, (UNITS, named(j), [repr(j[1]), list(j[2]), j[3], COUNT, RC.SAMPLED], partial(_steady_cloud, j))) for j in jobs]
        got, out = iter([g.get() for g in got]), []
    for name, dB, mG, parts in rows:
        clouds = [[next(got) for _ in range(STEADY_CLOUDS)] for _ in parts]
        n = F.joined(parts, clouds)
        out.append(dict(scheme=name, extinction_dB=dB, scatter_mG=mG, n_window=float(n.mean()), sem_window=float(n.std(ddof=1) / np.sqrt(len(n))), clouds=n.tolist()))
        print("%s, %s dB, %g mG: %.5f +- %.5f" % (name, dB, mG, out[-1]["n_window"], out[-1]["sem_window"]), flush=True)
    O.save(RESULTS, "steady.json", out)


# pulses after EIT cooling -------------------------------------------------------------------------------------------------------------------------
EIT_US, AFTER_US = (3e3, 1e4), (0.0, 100.0, 200.0, 300.0, 500.0, 700.0, 1000.0, 1500.0, 2000.0)          # the end of the EIT cooling, and the times of the pulses after it
KEPT = 6                                                           # the axial levels from which the pulses start, the last with all above it


def _cooled(case, end_us):
    """the axial levels of every trajectory of a cloud at the end of EIT cooling (trajectories x levels), all sublevels together, with <n> of the cloud"""
    if case == "modulators":
        p, x, num = CL.problem("D2 tone"), CL.design("D2 tone"), CL.numerics("D2 tone")
    else:
        known = O.load(FREE, "clouds.json")["87"]
        name = next(k for k in known if k.startswith("D2 clock"))
        p, x, num = F.FreeProblem(F.clock(int(name[-1])), "D2"), known[name][0]["x"], EN.FAST_TENSOR
    s, res = EN.evaluate(p, [x], COUNT, RS.CAMPAIGN, Serial(), state=(1, -1), numerics=dict(num, batch=10 * COUNT), times=[0.5 * end_us, end_us], keep=True)[0]
    return dict(n=float(s["n_t"][-1]), levels=res["joint"].sum(axis=1).round(6).tolist())


def _pulsed_from(job):
    """<n> of every trajectory against the time of the pulses on |1,-1>, from the axial level at their start"""
    level, x = job
    c = F.Condition()
    core = RC.Core(RS.FIELD_G, RS.light("end", x, c), (RS.pulse("end", x, c, 0.0),), *RS.SCHEMES["end"]["pair"], levels=16)
    r = RC.follow(core, [("pulse", 0), ("pump", x[3])], Atoms(EN.cloud(COUNT, RS.CAMPAIGN, 16, "default"), level), AFTER_US[1:], 11 + level)
    return np.where(np.isfinite(r["n"]), r["n"], 0.0).tolist()


def after():
    """the pulses act on the cloud that EIT cooling leaves. <n> after them is a sum over the axial levels at their start, each with its population at the end of the EIT cooling"""
    x = O.load(PULSES, "pairs.json")["87"]["end"][0]["x"]
    jobs = [(case, end) for case in ("modulators", "free tones") for end in EIT_US]
    with Pool(WORKERS) as pool:
        clouds = [pool.apply_async(_cooled, j) for j in jobs]
        n_t = np.array(pool.map(_pulsed_from, [(n, x) for n in range(KEPT)], chunksize=1))          # levels at the start x times x trajectories
        clouds = [c.get() for c in clouds]
    cld, out = EN.cloud(COUNT, RS.CAMPAIGN, 16, "default"), []
    per = cld.weights[cld.atom] / cld.counts[cld.atom]
    for (case, end), c in zip(jobs, clouds):
        P = np.array(c["levels"])
        P = np.hstack([P[:, :KEPT - 1], P[:, KEPT - 1:].sum(axis=1, keepdims=True)])
        w = per / (per @ P.sum(axis=1))
        n = [c["n"]] + [float(sum((w * P[:, k]) @ n_t[k, j] for k in range(KEPT))) for j in range(len(AFTER_US) - 1)]
        out.append(dict(case=case, eit_us=end, times_us=AFTER_US, n=n))
        print(case, "%g ms of EIT cooling, then pulses:" % (1e-3 * end), np.round(n, 5).tolist(), flush=True)
    O.save(RESULTS, "after.json", dict(rows=out, x=x))


# the noise of the lattice -----------------------------------------------------------------------------------------------------------------------
NOISE_dB = {"depth": (None, -125.0, -115.0, -105.0, -95.0), "phase": (None, -140.0, -130.0, -120.0, -110.0)}          # of the fractional depth near twice the axial frequency (dB/Hz) and of the relative phase of
                                                                   # the two beams near the axial frequency (dBc/Hz)


def heating(depth_dB=None, phase_dB=None):
    """the rates (1/us) of core.level_rates.Estimate for the two noises: shaken, pi^2 nu^2 S(2 nu), and pushed"""
    from core.level_rates import push_rate
    return dict(shaken=0.0 if depth_dB is None else np.pi ** 2 * (1e3 * trap.axial_frequency_kHz()) ** 2 * 10 ** (depth_dB / 10) * 1e-6, pushed=0.0 if phase_dB is None else push_rate(phase_dB))


def _shaken(job):
    """the estimate of a scheme from 200/30 uK in pure light and a steady field, with one of the two noises of the lattice"""
    from core.level_rates import Estimate
    name, x, kind, dB = job
    rates = heating(**{kind + "_dB": dB})
    if name in RS.SCHEMES:
        e = RC.Estimate("default", RS.LEVELS["default"], RS.FIELD_G, home=RS.SCHEMES[name]["pair"][0], other=RS.SCHEMES[name]["pair"][1])
        c = F.Condition()
        return float(np.mean(e(RS.light(name, x, c), RS.pulse(name, x, c, 0.0), x[3], (7e3, 8.5e3, 1e4), **rates)[0]))
    e = Estimate(F.FreeProblem(F.stretched() if "stretched" in name else F.clock(int(name[-1])), "D2"), x)
    e.shaken, e.pushed = rates["shaken"], rates["pushed"]
    return e.mean()


def noise():
    """<n> of the four schemes against the two noises of the lattice: the cloud without them and the rise of the estimate"""
    pulses, free = O.load(PULSES, "pairs.json")["87"], O.load(FREE, "clouds.json")["87"]
    rows = [(n, pulses[n][0]) for n in ("end", "m = 0")] + [(c, r[0]) for c, r in free.items() if c.startswith("D2")]
    with Pool(WORKERS) as pool:
        v = np.reshape(pool.map(_shaken, [(n, r["x"], kind, dB) for kind, values in NOISE_dB.items() for n, r in rows for dB in values], chunksize=1), (len(NOISE_dB), len(rows), -1))
    out = {kind: {n: dict(noise_dB=NOISE_dB[kind], estimate=e.tolist(), n=(r["n_window"] + e - e[0]).tolist()) for (n, r), e in zip(rows, w)} for kind, w in zip(NOISE_dB, v)}
    for kind, q in out.items():
        for n, r in q.items():
            print(kind, n, np.round(r["estimate"], 5).tolist(), np.round(r["n"], 5).tolist(), flush=True)
    O.save(RESULTS, "noise.json", out)


# several atoms in a site --------------------------------------------------------------------------------------------------------------------------
PARTNERS, SHARED_LEVELS, SHARED_CLOUDS = (0.0, 1.0, 2.0, 5.0, 10.0), RS.SHARED_LEVELS, 4          # the partners of an atom in its site, the axial levels, since a collision gives several quanta (chapter 23), and the clouds of each


def _shared(job):
    """one cloud of a scheme whose atoms collide with the partners in their sites (core.collisions): the scheme, its settings, the partners, the number of the cloud, and where they differ the name of the
    stored part, the axial levels and whether the partners have the velocities of bound atoms"""
    from core.collisions import Partners
    from core.lattices import Serial
    name, x, number, k, kind, levels, bound = tuple(job) + ("shared", SHARED_LEVELS, False)[len(job) - 4:]
    partners = Partners(number, bound=bound) if number else None

    def compute():
        if name in RS.SCHEMES:
            c = F.Condition()
            p = RS.pulse(name, x, c, 0.0)
            core = RC.Core(RS.FIELD_G, RS.light(name, x, c), (p,), *RS.SCHEMES[name]["pair"], levels=levels, **RS.beams(p))
            q = RC.evaluate(core, [("pulse", 0), ("pump", x[3])], RS.COUNT, "%s %d" % (RS.CAMPAIGN, k), "default", seed=5 + k, partners=partners)
        else:
            scheme = F.stretched() if "stretched" in name else F.clock(int(name[-1]))
            problem = F.FreeProblem(scheme, "D2")
            problem.partners = partners
            q = EN.evaluate(problem, [x], RS.COUNT, "free tones" + " %d" % k * (k > 0), Serial(), state=scheme.probe, numerics=dict(EN.FAST_TENSOR, levels=levels, batch=10 * RS.COUNT))[0]
        return {n: float(q[n]) for n in ("n_window", "lost_10ms", "P0")}
    return keep.unit(UNITS, "%s_%s_%g_%d" % (kind, name.replace(" ", "").replace("=", ""), number, k), [list(map(float, x)), number, levels, RS.COUNT] + ["bound partners"] * bound + [RC.SAMPLED] * (name in RS.SCHEMES), compute)


def shared():
    """the four schemes at their settings of pure light and a steady field, with several atoms in each site"""
    x = settings(None)
    jobs = [(name, x[name], number, k) for name in x if name != "D2 clock 1" for number in PARTNERS for k in range(SHARED_CLOUDS)]
    with Pool(WORKERS) as pool:
        got = pool.map(_shared, jobs, chunksize=1)
    rows = {}
    for (name, _, number, _), q in zip(jobs, got):
        rows.setdefault(name, {}).setdefault(number, []).append(q)
    out = {name: [dict(partners=number, clouds=[c["n_window"] for c in q], **{k: float(np.mean([c[k] for c in q])) for k in q[0]}, sem_window=float(np.std([c["n_window"] for c in q], ddof=1) / np.sqrt(len(q))))
                  for number, q in r.items()] for name, r in rows.items()}
    for name, r in out.items():
        print(name, "; ".join("%g partners: %.5f +- %.5f" % (q["partners"], q["n_window"], q["sem_window"]) for q in r), flush=True)
    O.save(RESULTS, "shared.json", out)


TOGETHER, TOGETHER_CLOUDS = (1.4, 5.0, 14.0), 12                   # the partners in clouds of 1e4, 3.6e4 and 1e5 atoms with the length of the molasses
TOGETHER_SEARCH = dict(population=28, rounds=30, width=0.06, patience=10, tol=0.01)


def collided(partners):
    """the condition of the cloud from 200/30 uK in pure light whose atoms have a number of partners in their sites, with the collisions of the stages collisions and removal"""
    return F.Condition(struck=(1e-3 * partners * O.load(RESULTS, "collisions.json")["amplitude"][0], tuple(O.load(RESULTS, "removal.json")["collision"])) if partners else None)


def joint(only, pool):
    """the settings of the schemes for the partners in a site, by core.search.evolution from those of fewer partners and then by core.search.descent from the best point of every number. The estimates hold the
    collisions of an atom in n = 0"""
    from core.search import descent, evolution
    x0, out = settings(None), {}
    for name in [only] if only else ("end", "m = 0", "D2 stretched", "D2 clock 2"):
        pulses, near, tag = name in RS.SCHEMES, x0[name], name.replace(" ", "").replace("=", "")
        if pulses:
            lower, upper = RS.bounds(name)
            values = lambda X, c: pool.map(RS.estimate, [(name, c, 0.0, list(map(float, x))) for x in X], chunksize=1)
        else:
            scheme = F.stretched() if "stretched" in name else F.clock(2)
            p = F.FreeProblem(scheme, "D2")
            lower, upper = list(p.lower), list(p.upper)
            lower[4], upper[4], upper[0] = -FIELD_G, FIELD_G, np.log10(TOP_MHz[scheme.excited[0]])
            values = lambda X, c: F.estimates(pool, scheme, "D2", c, X).tolist()
        first = []
        for number in TOGETHER:
            c = collided(number)

            def compute():
                x, v, record = evolution(lambda X: np.log(values(X, c)), np.clip(near, lower, upper), lower, upper, **TOGETHER_SEARCH)
                return dict(x=x.tolist(), n=float(np.exp(v)), evaluations=record["evaluations"], before=values([x0[name]], c)[0], alone=values([x], collided(0.0))[0])
            first.append(keep.unit(UNITS, "together_%s_%g" % (tag, number), [list(map(float, near)), number, list(lower), list(upper), TOGETHER_SEARCH], compute))
            near = first[-1]["x"]
        points = [q["x"] for q in first]
        for number, q in zip(TOGETHER, first):
            c, t = collided(number), time.time()

            def polish():
                f = lambda X: np.log(values(X, c))
                x, v, record = descent(f, points[int(np.argmin(f(points)))], lower, upper, (np.array(upper) - np.array(lower)) / 60, rounds=25)
                return dict(x=x.tolist(), n=float(np.exp(v)), evaluations=record["evaluations"], alone=values([x], collided(0.0))[0])
            s = keep.unit(UNITS, "together_descent_%s_%g" % (tag, number), [points, number, list(lower), list(upper)], polish)
            out.setdefault(name, []).append(dict(partners=number, x=s["x"], estimate=s["n"], estimate_before=q["before"], estimate_alone=s["alone"]))
            print("%s, %g partners: estimate %.5f after %.5f, with the settings of one atom %.5f, one atom there %.5f, %.0f s" % (name, number, s["n"], q["n"], q["before"], s["alone"], time.time() - t), np.round(s["x"], 3).tolist(), flush=True)
    return out


def together(only=None):
    """the four schemes with settings searched for the partners in a site (joint), and their clouds with all the collisions of core.collisions. Several processes may compute one scheme each"""
    import fcntl
    with Pool(WORKERS) as pool:
        out = joint(only, pool)
        jobs = [(name, r["x"], r["partners"], k, "together_cloud") for name, rows in out.items() for r in rows for k in range(TOGETHER_CLOUDS)]
        got = pool.map(_shared, jobs, chunksize=1)
    for name, rows in out.items():
        for row in rows:
            q = [g for j, g in zip(jobs, got) if j[0] == name and j[2] == row["partners"]]
            row.update({k: float(np.mean([c[k] for c in q])) for k in q[0]}, sem_window=float(np.std([c["n_window"] for c in q], ddof=1) / np.sqrt(len(q))), clouds=[c["n_window"] for c in q])
            print("%s, %g partners: %.5f +- %.5f" % (name, row["partners"], row["n_window"], row["sem_window"]), flush=True)
    with open(os.path.join(UNITS, "together.lock"), "w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        before = O.load(RESULTS, "together.json") if os.path.exists(os.path.join(RESULTS, "together.json")) else {}
        O.save(RESULTS, "together.json", {**before, **out})


MORE_85 = 0.7217 / 0.2783                                          # atoms of 85Rb for each atom of 87Rb from the same vapor


def _vapor(job):
    from core.collisions import Partners
    x, number, k = job

    def compute():
        p = RS.pulse("end", x, F.Condition(), 0.0)
        core = RC.Core(RS.FIELD_G, RS.light("end", x, F.Condition()), (p,), *RS.SCHEMES["end"]["pair"], levels=SHARED_LEVELS, **RS.beams(p))
        q = RC.evaluate(core, [("pulse", 0), ("pump", x[3])], RS.COUNT, "%s %d" % (RS.CAMPAIGN, k), "default", seed=5 + k, partners=Partners(number))
        return {n: float(q[n]) for n in ("n_window", "lost_10ms", "P0")}
    return keep.unit(UNITS, "vapor_%g_%d" % (number, k), [list(map(float, x)), number, SHARED_LEVELS, RS.COUNT, RC.SAMPLED], compute)


def vapor():
    """the pulses on |2,-2> -> |3,-2> of 85Rb in the clouds that the vapor of 1e4 and of 1e5 atoms of 87Rb gives, with the search and the clouds of the stage together"""
    from core import collisions as CO
    from core.search import descent, evolution
    x0 = next(r["x"] for r in O.load(PULSES, "pairs.json")["85"]["end"] if key_of(r) == ("default", None, 0.0))
    (lower, upper), after, rows = RS.bounds("end"), tuple(CO.quanta()), []
    each = keep.unit(UNITS, "vapor_met", [], lambda: CO.met())
    with Pool(WORKERS) as pool:
        for number in (1.4 * MORE_85, 14.0 * MORE_85):
            c = F.Condition(struck=(1e-3 * number * each, after))
            f = lambda X: np.log(pool.map(RS.estimate, [("end", c, 0.0, list(map(float, x))) for x in X], chunksize=1))

            def compute():
                x, _, _ = evolution(f, np.clip(rows[-1]["x"] if rows else x0, lower, upper), lower, upper, **TOGETHER_SEARCH)
                y, v, _ = descent(f, x, lower, upper, (np.array(upper) - np.array(lower)) / 60, rounds=25)
                return dict(x=y.tolist(), estimate=float(np.exp(v)))
            q = keep.unit(UNITS, "vapor_search_%g" % number, [list(map(float, x0)), number, list(lower), list(upper), TOGETHER_SEARCH], compute)
            got = pool.map(_vapor, [(q["x"], number, k) for k in range(TOGETHER_CLOUDS)], chunksize=1)
            n = [g["n_window"] for g in got]
            rows.append(dict(q, partners=number, **{k: float(np.mean([g[k] for g in got])) for k in got[0]}, sem_window=float(np.std(n, ddof=1) / np.sqrt(len(n))), clouds=n))
            print("85Rb, %g partners: %.5f +- %.5f, estimate %.5f, lost %.3f" % (number, rows[-1]["n_window"], rows[-1]["sem_window"], q["estimate"], rows[-1]["lost_10ms"]), flush=True)
    O.save(RESULTS, "vapor.json", dict(rows=rows))


CROSSED, CROSSED_LEVELS, CROSSED_CLOUDS = 5.0, (SHARED_LEVELS, 40), 12          # the partners, the axial levels and the clouds of the test of the two approximations of the collisions


def crossed():
    """the two leading schemes with five partners at the settings of the stage together, with 24 and with 40 axial levels, and with partners of the whole thermal distribution of velocities or of its bound part"""
    x = {name: next(r["x"] for r in O.load(RESULTS, "together.json")[name] if r["partners"] == CROSSED) for name in ("end", "D2 stretched")}
    cases = [(name, levels, bound) for name in x for levels in CROSSED_LEVELS for bound in (False, True)]
    jobs = [(name, x[name], CROSSED, k, "crossed_%d_%s" % (levels, "bound" if bound else "whole"), levels, bound) for name, levels, bound in sorted(cases, key=lambda c: -c[1]) for k in range(CROSSED_CLOUDS)]
    with Pool(WORKERS) as pool:
        got = {j[:1] + j[4:5] + j[3:4]: g for j, g in zip(jobs, pool.map(_shared, jobs, chunksize=1))}
    rows = []
    for name, levels, bound in cases:
        n = np.array([got[name, "crossed_%d_%s" % (levels, "bound" if bound else "whole"), k]["n_window"] for k in range(CROSSED_CLOUDS)])
        rows.append(dict(scheme=name, levels=levels, bound=bound, clouds=n.tolist(), n_window=float(n.mean()), sem_window=float(n.std(ddof=1) / np.sqrt(len(n)))))
        print("%s, %d levels, %s velocities: %.5f +- %.5f" % (name, levels, "bound" if bound else "all", rows[-1]["n_window"], rows[-1]["sem_window"]), flush=True)
    O.save(RESULTS, "crossed.json", dict(partners=CROSSED, rows=rows))


# laboratories with errors of every kind -----------------------------------------------------------------------------------------------------------
STARTED = (1, 2, 3, 5, 8, 12)                                      # the axial levels that the atoms of the stage removal start in


def _removed(job):
    """for each level of STARTED the integral of <n> over the time, less that of the cold atoms (quanta times ms), as the mean over the orbits of the cloud from 200/30 uK"""
    import scipy.linalg as sla
    from core import level_rates as LR
    kind, x = job
    if kind in RS.SCHEMES:
        N, c = RS.LEVELS["default"], RS.CONDITIONS[0]
        e, p = RC.Estimate("default", N, RS.FIELD_G, nodes=40, home=RS.SCHEMES[kind]["pair"][0], other=RS.SCHEMES[kind]["pair"][1]), RS.pulse(kind, x, c, 0.0)
        core = RC.Core(RS.FIELD_G, RS.light(kind, x, c), (p,), e.home, e.other, levels=N, nodes=40)
        T, (w, share), step, chains, at = e.cycle(core, x[3]), RC.visits("default", core.radii), len(core.pulses[0]) * RC.STEP_US + RC.clocked(x[3]), RC.NG, core.home * N
        flows = [np.tensordot(s, T, 1) for s in share]
    else:
        e = LR.Estimate(F.FreeProblem(F.stretched() if "stretched" in kind else F.clock(2), "D2"), x)
        w, N, step, chains, at = e.weights, LR.LEVELS, 20.0, 2, 0
        flows = [sla.expm(e.generator(o) * step).T for o in range(len(w))]
    ladder, out = np.tile(np.arange(N), chains), np.zeros(len(STARTED))
    for weight, M in zip(w, flows):                                # rows of populations
        v = np.zeros((len(STARTED), chains * N))
        v[np.arange(len(STARTED)), at + np.array(STARTED)] = 1.0
        cold = v @ np.linalg.matrix_power(M, 2000)
        cold = (cold @ ladder) / cold.sum(axis=1)
        total = 0.5 * (np.array(STARTED) - cold)
        for _ in range(int(3e3 / step)):
            v = v @ M
            total += (v @ ladder) / v.sum(axis=1) - cold
        out += weight * total * step
    return (1e-3 * out).tolist()


def _met(x):
    """the collisions of an atom of the cloud with one partner in a millisecond, from ten partners in 4 ms of the pulses on |1,-1>, and those of a thermal atom that fills the trap"""
    from core.collisions import Partners
    c, partners, times = RS.CONDITIONS[0], Partners(10.0), (1e3, 2e3, 3e3, 4e3)
    p = RS.pulse("end", x, c, 0.0)
    core = RC.Core(RS.FIELD_G, RS.light("end", x, c), (p,), *RS.SCHEMES["end"]["pair"], levels=SHARED_LEVELS)
    cld = EN.cloud(220, "collisions", SHARED_LEVELS, "default")
    q, per = RC.follow(core, [("pulse", 0), ("pump", x[3])], cld, times, 3, partners=partners), cld.weights[cld.atom] / cld.counts[cld.atom]
    alive = np.mean([1.0] + [per @ np.isfinite(n) / per.sum() for n in q["n"]])
    return float(per @ q["hits"] / per.sum() / alive / 40.0), 1e2 * float(partners.rate(1e-3 * trap.gravity()["x0_nm"]))


def sampled(count=4000, rounds=200):
    """the collisions with one partner in a millisecond: of Eq. (23.2), whose atoms and partners fill the trap with the whole thermal distribution of velocities and with the zero-point amplitude of the
    axis, and of the atoms of the cloud, with one part of Eq. (23.2) replaced after the other. At the end the partners lose the velocities with which they would leave the trap"""
    from core import collisions as CO, motion as MO, orbits as OB
    P, U = CO.Partners(1.0), trap.depth_uK()
    z = MO.LATTICE.eta_t / (2 * np.pi / (config.TRAP_WAVELENGTH_NM * 1e-3))
    cld, rng = EN.cloud(count, "collisions", SHARED_LEVELS, "default"), np.random.default_rng(37)
    w = cld.weights[cld.atom] / cld.counts[cld.atom]
    w, vel, r = w / w.sum(), np.array(cld.vel), np.hypot(*np.array(cld.pos).T)
    p, (_, turned) = trap.profile(r), CO.table()
    share = [np.sum(np.diff(c) * 0.5 * (1 - (0.5 * (CO.COSINES[1:] + CO.COSINES[:-1])) ** 2)) for c in turned]              # <n_z^2> of the direction after a collision

    def rate(thermal, z0, cut):
        got = np.zeros(2)
        for _ in range(rounds):
            top = 1 - np.exp(-U * p / P.T_uK) if cut else 1.0
            speed, angle = np.sqrt(-2 * P.T_uK / OB.KIN * np.log(1 - rng.random(len(r)) * top)), 2 * np.pi * rng.random(len(r))
            g = (P.speed * rng.standard_normal(vel.shape) if thermal else vel) - np.stack([speed * np.cos(angle), speed * np.sin(angle)], axis=1)
            g = np.hypot(g[:, 0], g[:, 1])
            E = 0.25 * OB.KIN * g ** 2
            q = w * CO.cross_section_um2(E) * g * P.density(r) / (2 * np.sqrt(np.pi) * z0)
            got += 1e3 * q.sum(), 1e3 * np.sum(q * E * np.interp(E, CO.ENERGIES_UK, share)) / 2
        return (got / rounds).tolist()
    out = dict(equation=1e3 * P.rate(z), places=rate(True, z, False), velocities=rate(False, z, False), amplitude=rate(False, z * p ** -0.25, False), partners=rate(False, z * p ** -0.25, True))
    print({k: np.round(v, 5).tolist() for k, v in out.items()}, flush=True)
    O.save(RESULTS, "collisions.json", out)


def removal():
    from core import collisions as CO
    pulses, tones = O.load(PULSES, "pairs.json")["87"], O.load(FREE, "conditions.json")["87"]
    jobs = [("end", pulses["end"][0]["x"]), ("m = 0", pulses["m = 0"][0]["x"]), ("stretched", tones["D2 stretched"][0]["x"]), ("clock", tones["D2 clock 2"][0]["x"])]
    with Pool(min(WORKERS, len(jobs) + 1)) as pool:
        met, got = pool.apply_async(_met, (jobs[0][1],)), pool.map(_removed, jobs, chunksize=1)
        met = met.get()
    P = CO.quanta()
    out = {k: v for (k, _), v in zip(jobs, got)}
    print({k: np.round(v, 3).tolist() for k, v in out.items()}, "P(n) after a collision", np.round(P[:8], 3).tolist(), "P(n >= 5) %.3f with %.2f of the quanta" % (P[5:].sum(), P[5:] @ np.arange(5, len(P)) / (P @ np.arange(len(P)))), flush=True)
    print("collisions with one partner in a millisecond: %.5f in the cloud, %.5f of a thermal atom" % met, flush=True)
    O.save(RESULTS, "removal.json", dict(started=STARTED, quanta_ms=out, collision=P.tolist(), per_ms=met[0], thermal_per_ms=met[1]))


# the published EIT cooling: 85Rb on the D1 line near F' = 3 without a field. six: three pairs of returned beams along the axes, sigma+ control and sigma- probe, 14 times weaker, in a lattice of 110 kHz (Xin et
# al. 2025). plane: a lattice of 70 kHz, a control that returns, polarized in the plane of the beams, and a probe of one direction polarized across it (Huang et al. 2021), with its Rabi frequencies from the powers
# and waists of the paper
TRIED = {"six": dict(nu_kHz=110.0, delta_MHz=30.0, start=3.3, N=14, ms=2.0, rabi=(5.0, 7.0, 9.0, 11.0, 14.0, 18.0), ratio=14 ** -0.5, measured=(0.17, 0.04)),
         "plane": dict(nu_kHz=70.0, delta_MHz=20.0, start=6.0, N=22, ms=3.5, rabi=(3.6, 5.1, 7.2, 10.2), ratio=0.71, measured=(0.07, 0.04)),
         "one way": dict(nu_kHz=70.0, delta_MHz=20.0, start=6.0, N=22, ms=3.5, rabi=(7.2,), ratio=0.71, measured=(0.07, 0.04))}          # the second one with the whole control in one beam against the probe
SITES, RUNS = int(os.environ.get("RUN_SITES", "48")), 24             # the sites, each with phases of the beams of its own, and the trajectories in each


def beams_of(kind, rng):
    """the beams of an experiment at a site of random phases, for core.lattice_eit.Site, with z the axis of the motion"""
    from core import lattice_eit as LE
    turn = lambda: 2 * np.pi * rng.random()
    if kind == "six":
        axes = np.vstack([np.eye(3), -np.eye(3)])
        return {name: [(k, LE.circular(k, h), 1 / 6, turn()) for k in axes] for name, h in (("control", 1), ("probe", -1))}
    k, e, p = np.array([-1.0, 0.0, -1.0]) / np.sqrt(2), np.array([1.0, 0.0, -1.0]) / np.sqrt(2), np.array([-np.sqrt(3) / 2, 0.0, -0.5])
    control = [(-k, e, 1.0, 0.0)] if kind == "one way" else [(k, e, 0.5, turn()), (-k, e, 0.5, turn())]
    return {"control": control, "probe": [(p, np.array([0.0, 1.0, 0.0]), 1.0, 0.0)]}


def _tried(job):
    """<n> of the trajectories of one site at a quarter, half and the whole of the time of the experiment and at 2.5 times it, and the mean of their photons"""
    from core import lattice_eit as LE
    kind, rabi, number = job
    q, rng = TRIED[kind], np.random.default_rng((37, 5, number))
    site = LE.Site(beams_of(kind, rng), (rabi, q["ratio"] * rabi), q["delta_MHz"], q["nu_kHz"], N=q["N"])
    got = [site.follow(q["start"], [1e3 * q["ms"] * f for f in (0.25, 0.5, 1.0, 2.5)], rng) for _ in range(RUNS)]
    return [np.mean([g[0] for g in got], axis=0).tolist(), float(np.mean([g[1] for g in got]))]


def experiments():
    out = {}
    with Pool(WORKERS) as pool:
        for kind, q in TRIED.items():
            jobs = [(kind, rabi, k) for rabi in q["rabi"] for k in range(SITES)]
            got = [pool.apply_async(keep.unit, (UNITS, "tried_%s_%g_%d" % j, [repr(sorted(q.items())), RUNS], partial(_tried, j))) for j in jobs]
            got = [g.get() for g in got]
            out[kind] = dict(q, rows=[])
            for i, rabi in enumerate(q["rabi"]):
                n = np.array([g[0] for g in got[i * SITES:(i + 1) * SITES]])
                out[kind]["rows"].append(dict(rabi_MHz=rabi, n=n.mean(axis=0).tolist(), sem=(n.std(axis=0, ddof=1) / np.sqrt(SITES)).tolist(), sites=np.sort(n[:, 2]).tolist(), photons=float(np.mean([g[1] for g in got[i * SITES:(i + 1) * SITES]]))))
                print(kind, "%.1f MHz:" % rabi, np.round(out[kind]["rows"][-1]["n"], 3).tolist(), "+-", np.round(out[kind]["rows"][-1]["sem"], 3).tolist(), "median site %.3f" % np.median(n[:, 2]), flush=True)
            O.save(RESULTS, "experiments.json", dict(sites=SITES, runs=RUNS, fractions=(0.25, 0.5, 1.0, 2.5), cases=out))


RELEASED = ((10.0, 1.0), (10.0, 0.05), (0.1, 1.0))                   # the field along the motion (mG) and the Rabi frequency of the probe at the end over that of the cooling: the residual field that the paper states with the probe held
                                                                     # and lowered, which the paper does without its amount, and nearly no field
LOWER_US, LOWER_STEPS = 500.0, 5                                       # the time in which the probe is lowered, and its steps


def _released(job):
    """the populations of the axial levels of every atom of one site of the plane lattice after the cooling, when the probe stays or is lowered at the end"""
    from core import lattice_eit as LE
    rabi, number, field_mG, lower = job
    q, rng = TRIED["plane"], np.random.default_rng((37, 5, number))          # the sites of the stage experiments
    beams = beams_of("plane", rng)
    lights = [LE.Site(beams, (rabi, f * q["ratio"] * rabi), q["delta_MHz"], q["nu_kHz"], N=q["N"], B_G=1e-3 * field_mG) for f in ([1.0] if lower == 1.0 else np.linspace(1.0, lower, LOWER_STEPS + 1))]
    out = []
    for _ in range(RUNS):
        psi, threshold = lights[0].carry(lights[0].start(q["start"], rng), 1e3 * q["ms"], rng, rng.random())
        for light in lights[1:]:
            psi, threshold = light.carry(psi, LOWER_US / LOWER_STEPS, rng, threshold)
        out.append(lights[0].levels(psi).tolist())
    return out


def released():
    from core import constants as C, lattice_eit as LE
    q, rows, rng = TRIED["plane"], [], np.random.default_rng(37)
    recoil_nK = 1e9 * (C.HBAR * 2 * np.pi / 780.241e-9) ** 2 / (C.MASS * C.KB)          # twice the recoil energy over k_B
    with Pool(WORKERS) as pool:
        for field_mG, lower in RELEASED:
            for rabi in q["rabi"]:
                jobs = [(rabi, k, field_mG, lower) for k in range(SITES)]
                got = pool.map(partial(_kept_release, repr(sorted(q.items()))), jobs, chunksize=1)
                site = np.array([np.mean(g, axis=0) for g in got])
                read, n = LE.released(site.mean(axis=0)), site @ np.arange(q["N"])
                again = [LE.released(site[rng.integers(0, SITES, SITES)].mean(axis=0))["n"] for _ in range(60)]
                rows.append(dict(rabi_MHz=rabi, field_mG=field_mG, lowered=lower, levels=site.mean(axis=0).tolist(), n=float(n.mean()), sem=float(n.std(ddof=1) / np.sqrt(SITES)), colder=dict(read, sem=float(np.std(again)), T_nK=float(3 * 0.1875 * recoil_nK * read["narrow"] ** 2))))
                print("%4.1f MHz, %4.1f mG, probe x %.2f: <n> %.3f +- %.3f, colder part %.0f percent with %.3f +- %.3f, %.0f nK" % (rabi, field_mG, lower, rows[-1]["n"], rows[-1]["sem"], 100 * read["share"], read["n"], rows[-1]["colder"]["sem"], rows[-1]["colder"]["T_nK"]), flush=True)
                O.save(RESULTS, "released.json", dict(sites=SITES, runs=RUNS, measured=q["measured"], measured_nK=(100.0, 20.0), recoil_nK=float(recoil_nK), rows=rows))          # Q = 3 k / 2 in Eq. (4) of the paper, so that the lowest band has 3 / 16 of this temperature


STRAY_MG, STRAY_RABI = 10.0, (7.0, 9.0, 11.0, 14.0)


def _stray(job):
    """the mean populations of the axial levels of the atoms of one site of the lattice of three dimensions after the cooling, in the field STRAY_MG along the motion"""
    from core import lattice_eit as LE
    rabi, number = job
    q, rng = TRIED["six"], np.random.default_rng((37, 5, number))          # the sites of the stage experiments
    light = LE.Site(beams_of("six", rng), (rabi, q["ratio"] * rabi), q["delta_MHz"], q["nu_kHz"], N=q["N"], B_G=1e-3 * STRAY_MG)
    return np.mean([light.levels(light.carry(light.start(q["start"], rng), 1e3 * q["ms"], rng, rng.random())[0]) for _ in range(RUNS)], axis=0).tolist()


def _kept_stray(key, job):
    return keep.unit(UNITS, "stray_%g_%d" % job, [key, RUNS, STRAY_MG], partial(_stray, job))


def stray():
    q, rows = TRIED["six"], []
    with Pool(WORKERS) as pool:
        for rabi in STRAY_RABI:
            site = np.array(pool.map(partial(_kept_stray, repr(sorted(q.items()))), [(rabi, k) for k in range(SITES)], chunksize=1))
            n, above = site @ np.arange(q["N"]), 1 - site[:, 0]          # the paper reads the sidebands of a thermal distribution, which count the atoms above the ground level
            a, e = float(above.mean()), float(above.std(ddof=1) / np.sqrt(SITES))
            rows.append(dict(rabi_MHz=rabi, n=float(n.mean()), sem=float(n.std(ddof=1) / np.sqrt(SITES)), read=a / (1 - a), read_sem=e / (1 - a) ** 2))
            print("%4.1f MHz: <n> %.3f +- %.3f, read from the sidebands %.3f +- %.3f" % (rabi, rows[-1]["n"], rows[-1]["sem"], rows[-1]["read"], rows[-1]["read_sem"]), flush=True)
    O.save(RESULTS, "stray.json", dict(sites=SITES, runs=RUNS, field_mG=STRAY_MG, measured=q["measured"], rows=rows))


def _kept_release(key, job):
    return keep.unit(UNITS, "released_%g_%d_%g_%g" % job, [key, RUNS, LOWER_US, LOWER_STEPS], partial(_released, job))


TWEEZER_ATOMS, TWEEZER_PART = 480, 12                              # the atoms of each case of the stage tweezer, and those of one process at a time
TWEEZER_MS = (0.0, 0.125, 0.25, 0.5, 1.0, 1.5, 2.0, 3.0, 4.0, 6.0, 8.0, 10.0, 12.0, 14.0, 16.0, 18.0, 20.0)
TWEEZER_CASES = [(angle, (0, 1, 2, 3)) for angle in (45.0, 20.0, 70.0)] + [(45.0, (0, 1, 2))]          # the angle between the probe and the mode, which the paper does not state, and the levels F' that couple. Two modes lie across the axis, 90 degrees apart


def _in_the_tweezer(job):
    from core import tweezer as TW
    angle, levels, part = job
    return keep.unit(UNITS, "tweezer_%g_%s_%d" % (angle, "".join(map(str, levels)), part), [angle, levels, TWEEZER_PART, TWEEZER_MS],
                     lambda: TW.atoms((float(np.cos(np.radians(angle))), levels, TWEEZER_PART, 100 + part, [1e3 * t for t in TWEEZER_MS])))


def tweezer():
    from core import tweezer as TW
    assert config.TRAP_WAVELENGTH_NM == TW.TRAP_NM
    parts, rows = range(TWEEZER_ATOMS // TWEEZER_PART), []
    with Pool(WORKERS) as pool:
        got = pool.map(_in_the_tweezer, [(*case, k) for case in TWEEZER_CASES for k in parts], chunksize=1)
    for i, (angle, levels) in enumerate(TWEEZER_CASES):
        mine = got[i * len(parts):(i + 1) * len(parts)]
        late = np.concatenate([g["late"] for g in mine])
        rows.append(dict(angle_deg=angle, levels=levels, atoms=len(late), n=float(late.mean()), sem=float(late.std(ddof=1) / np.sqrt(len(late))), median=float(np.median(late)),
                         **{k: np.mean([g[k] for g in mine], axis=0).tolist() for k in ("n_t", "axial_uK", "photons", "levels_share")}))
        print("%g degrees, F' = %s: %.3f +- %.3f, median %.3f, %.0f photons" % (angle, levels, rows[-1]["n"], rows[-1]["sem"], rows[-1]["median"], rows[-1]["photons"][0]), flush=True)
    O.save(RESULTS, "tweezer.json", dict(times_ms=TWEEZER_MS, start_n=TW.START_N, measured=TW.MEASURED, fall_ms=TW.FALL_MS, three_levels=TW.THREE_LEVELS, dark_per_ms=[1e3 * TW.pair(levels)[0][1] for levels in ((2,), (0, 1, 2, 3))], rows=rows))


LABORATORIES, SIZES = 64, (1.0, 2.0)                               # the laboratories, and the factors of the errors SPREAD
SPREAD = dict(power=0.05, lattice=0.05, field_mG=10.0, radius_um=0.8, T_uK=(120.0, 280.0), dB=(18.0, 35.0), depth_dB=(-120.0, -105.0), phase_dB=(-110.0, -90.0),
              shake_dB=(-145.0, -125.0), background=(0.05, 1.0))


def laboratories(size):
    """the errors of each laboratory from a scrambled Sobol sequence. The four powers, the power of the lattice and the field have normal errors, the radius of the mode a uniform one, all of them times size. The
    start, the extinction ratio, the phase of the ellipse, the noises of the lattice and of the Raman beams and the resonant photons that an atom takes from the Raman laser in 10 ms lie in ranges that do not
    change with size"""
    from scipy.stats import norm, qmc
    u = qmc.Sobol(14, seed=37).random(LABORATORIES)
    z, span = norm.ppf(np.clip(u, 1e-6, 1 - 1e-6)), lambda v, q: float(v[0] + (v[1] - v[0]) * q)
    s = SPREAD
    return [dict(dB=span(s["dB"], a[0]), phase_deg=float(360 * a[1]), lattice=float(1 + s["lattice"] * size * g[2]), radius_um=float(config.MODE_RADIUS_UM + s["radius_um"] * size * (2 * a[3] - 1)), T_uK=span(s["T_uK"], a[4]),
                 field_mG=float(s["field_mG"] * size * g[5]), powers=[float(max(1 + s["power"] * size * v, 0.1)) for v in g[6:10]], phase_dB=span(s["phase_dB"], a[10]), depth_dB=span(s["depth_dB"], a[11]),
                 shake_dB=span(s["shake_dB"], a[12]), background=float(np.exp(span(np.log(s["background"]), a[13])))) for a, g in zip(u, z)]


def settings(dB):
    """the settings of the four schemes from chapters 32 and 36, searched for light of the extinction ratio dB and a steady field, and those of the clock pair of the D2 line through the other excited level in
    pure light"""
    pulses, free = O.load(PULSES, "pairs.json")["87"], O.load(FREE, "clouds.json")["87"]
    rows = {**{n: pulses[n] for n in ("end", "m = 0")}, **{c: r for c, r in free.items() if c.startswith("D2")}}
    return {**{n: next(r["x"] for r in q if key_of(r) == ("default", dB, 0.0)) for n, q in rows.items()}, **{c: q["x"] for c, q in O.load(FREE, "other.json").items()}}


TONES = ("control", "probe", "dark-state pump", "F = 2 repumper")


def in_laboratory(q):
    """the estimate of <n> of each scheme in the laboratory q, whose lattice and start config.py holds. laser_MHz moves every resonant tone, and split_kHz the probe against the control or the two Raman beams"""
    from core.level_rates import Estimate
    rates, out, laser, split = heating(q["depth_dB"], q["shake_dB"]), {}, q.get("laser_MHz", 0.0), q.get("split_kHz", 0.0)
    for name, x in settings(20.0).items():
        try:
            if name in RS.SCHEMES:                                 # the first power is that of the Raman beams, whose product gives the Rabi frequency, the others those of the pumping light
                c = F.Condition("default", q["dB"])
                p = RS.pulse(name, x, c, (q["field_mG"], np.sqrt(2) * np.sin(np.radians(q["phase_deg"]))))          # the rms of the sense is that of two beams
                p = replace(p, delta_kHz=p.delta_kHz + split, rabi_kHz=p.rabi_kHz * q["powers"][0])
                y = list(x[:4]) + [x[4] + 0.5 * np.log10(q["powers"][1]), x[5] + 0.5 * np.log10(q["powers"][2])] + list(x[6:])
                e = RC.Estimate("default", RS.LEVELS["default"], RS.FIELD_G, home=RS.SCHEMES[name]["pair"][0], other=RS.SCHEMES[name]["pair"][1])
                extra = q["background"] * 1e-4 * (RC.clocked(p.duration_us) + RC.clocked(x[3]))         # resonant photons of the Raman laser in each cycle, half of which change the hyperfine level
                beams = RS.beams(p, q["phase_dB"])
                beams["photons"] = (beams["photons"][0] + extra, beams["photons"][1] + 0.5 * extra)
                pumps = [replace(t, detuning_MHz=t.detuning_MHz + laser) for t in RS.light(name, y, c)]
                out[name] = float(np.mean(e(pumps, p, x[3], (7e3, 8.5e3, 1e4), **rates, **beams)[0]))
            else:
                scheme = F.stretched() if "stretched" in name else F.clock(int(name[-1]))
                p = F.FreeProblem(scheme, "D2", extinction_dB=q["dB"], phase_deg=q["phase_deg"], field_error_G=1e-3 * q["field_mG"], powers=dict(zip(TONES, q["powers"])),
                                  shifts_kHz={t: 1e3 * laser + split * (t == "probe") for t in TONES} if laser or split else None)
                e = Estimate(p, x, **F.COARSE)
                e.shaken, e.pushed = rates["shaken"], rates["pushed"]
                out[name] = e.mean()
        except (ValueError, np.linalg.LinAlgError):
            out[name] = None                                       # settings that the model refuses
    return out


def _laboratory(q):
    r = subprocess.run([sys.executable, os.path.abspath(__file__), "one"], stdout=subprocess.PIPE, text=True, cwd=HERE, env=dict(os.environ, LABORATORY=json.dumps(q)))
    if r.returncode:
        raise RuntimeError("a laboratory failed")
    return json.loads(r.stdout.strip().splitlines()[-1])


def errors():
    exact, out = dict(dB=None, phase_deg=0.0, lattice=1.0, radius_um=config.MODE_RADIUS_UM, T_uK=200.0, field_mG=0.0, powers=[1.0] * 4, phase_dB=-300.0, depth_dB=-300.0, shake_dB=-300.0, background=0.0), {}
    x = settings(20.0)
    with ThreadPoolExecutor(WORKERS) as pool:
        for size in SIZES:
            draws = [exact] + laboratories(size)
            got = keep.unit(UNITS, "errors_%g" % size, [draws, x, RADII], lambda: list(pool.map(_laboratory, draws)))
            out["%g" % size] = dict(draws=draws[1:], exact=got[0], n={n: [g[n] for g in got[1:]] for n in got[0]})
            for n in got[0]:
                v = np.array([g[n] for g in got[1:] if g[n] is not None])
                print("errors x %g, %s: %.5f without errors, median %.5f, 68 percent from %.5f to %.5f, worst %.3f" % ((size, n, got[0][n], np.median(v)) + tuple(np.quantile(v, (0.16, 0.84))) + (v.max(),)), flush=True)
    O.save(RESULTS, "errors.json", dict(spread=SPREAD, sizes=out))


def lights_d1():
    """{name: (scheme, settings)} of the two lights of the D1 line in the lattice light of this process, searched at 20 dB: the clock pair with the shifting tone (chapter 34) in linear light, the stretched pair with an AOM for each
    tone (chapter 39) in circular light"""
    of_chapter = lambda c, f: O.load(os.path.join(os.path.dirname(HERE), c, "results"), f)
    if config.LATTICE_CIRCULAR:
        return {"circled": (F.stretched(), next(r["y"] for r in of_chapter("39_circular_lattice", "stretched.json")["circular"]["%g" % config.LATTICE_CIRCULAR]["D1 stretched, AOMs"]["rows"] if r["extinction_dB"] == 20.0))}
    return {"toned": (F.shifted(F.clock(2)), next(r["x"] for r in of_chapter("34_cooling_channels", "toned.json")["87"]["rows"] if r["extinction_dB"] == 20.0))}


def in_laboratory_d1(q):
    """the estimate of <n> of these lights in the laboratory q. The power of the shifting tone has an error of its own"""
    from core.level_rates import Estimate
    rates, out = heating(q["depth_dB"], q["shake_dB"]), {}
    for name, (scheme, x) in lights_d1().items():
        try:
            e = Estimate(F.FreeProblem(scheme, "D1", extinction_dB=q["dB"], phase_deg=q["phase_deg"], field_error_G=1e-3 * q["field_mG"], powers=dict(zip(TONES + ("shifting tone",), q["powers"]))), x, **F.COARSE)
            e.shaken, e.pushed = rates["shaken"], rates["pushed"]
            out[name] = e.mean()
        except (ValueError, np.linalg.LinAlgError):
            out[name] = None
    return out


def _laboratory_d1(q, circular):
    r = subprocess.run([sys.executable, os.path.abspath(__file__), "one_d1"], stdout=subprocess.PIPE, text=True, cwd=HERE, env=dict(os.environ, LABORATORY=json.dumps(q), RUN_CIRCULAR="%g" % circular))
    if r.returncode:
        raise RuntimeError("a laboratory failed")
    return json.loads(r.stdout.strip().splitlines()[-1])


def errors_d1():
    """the laboratories of the stage errors for the two lights of the D1 line of chapters 34 and 39"""
    exact, out = dict(dB=None, phase_deg=0.0, lattice=1.0, radius_um=config.MODE_RADIUS_UM, T_uK=200.0, field_mG=0.0, powers=[1.0] * 5, phase_dB=-300.0, depth_dB=-300.0, shake_dB=-300.0, background=0.0), {}
    own = np.random.default_rng(34).standard_normal(LABORATORIES)          # the error of the fifth tone
    with ThreadPoolExecutor(WORKERS) as pool:
        for size in SIZES:
            draws = [exact] + [dict(q, powers=q["powers"] + [float(max(1 + SPREAD["power"] * size * v, 0.1))]) for q, v in zip(laboratories(size), own)]
            got = {}
            for circular in (0.0, -1.0):
                parts = keep.unit(UNITS, "errors_d1_%g_%g" % (size, circular), [draws, circular, RADII], lambda: list(pool.map(lambda q: _laboratory_d1(q, circular), draws)))
                got.update({n: [g[n] for g in parts] for n in parts[0]})
            out["%g" % size] = dict(exact={n: v[0] for n, v in got.items()}, n={n: v[1:] for n, v in got.items()})
            for n, v in got.items():
                w = np.array([a for a in v[1:] if a is not None])
                print("errors x %g, %s: %.5f without errors, median %.5f, 68 percent from %.5f to %.5f, worst %.3f" % ((size, n, v[0], np.median(w)) + tuple(np.quantile(w, (0.16, 0.84))) + (w.max(),)), flush=True)
    O.save(RESULTS, "errors_d1.json", dict(sizes=out))


def revalue():
    """the estimates of the settings of light.json with the rates of core.level_rates as they are now, as the stage of this name in chapter 32"""
    schemes, q = {"D2 clock 2": F.clock(2), "D2 clock 1": F.clock(1), "D2 stretched": F.stretched()}, O.load(RESULTS, "light.json")
    with Pool(WORKERS) as pool:
        for case, rows in q.items():
            old = [r["estimate"] for r in rows]
            for r, n in zip(rows, F.revalued(pool, schemes[case], case.split(" ", 1)[0], rows)):
                r.update({k: n for k in ("n", "estimate") if k in r})
            print(case, "from", np.round(old, 4).tolist(), "to", np.round([r["estimate"] for r in rows], 4).tolist(), flush=True)
    O.save(RESULTS, "light.json", q)


LONG_US, LATE_US = (100.0, 300.0, 1e3, 2e3, 3e3, 5e3, 7e3, 1e4, 1.3e4, 1.7e4, 2e4), (1.7e4, 2e4)          # the times of the stage longer, and the window at its end
LONG = {"D2 clock, EOM": (None, 20.0, 10.0), "D2 stretched, EOM": (None, 20.0, 10.0), "end": (None,), "m = 0": (None,)}          # one laser with the EOM, and the Raman pulses


def _followed(job):
    """a cloud followed to 20 ms, at the settings that serve it best at 10 ms: that of chapter 14 with the same atoms and random numbers, or one of the pulses"""
    from core import optima as OPT
    name, dB, phase, x, j = job
    if name in RS.SCHEMES:
        c = F.Condition("default", dB, 0.0)
        q = RS.pulse(name, x, c, 0.0)
        core = RC.Core(RS.FIELD_G, RS.light(name, x, c), (q,), *RS.SCHEMES[name]["pair"], levels=RS.LEVELS["default"], **RS.beams(q))
        r = RC.evaluate(core, [("pulse", 0), ("pump", x[3])], COUNT, "%s %d" % (RS.CAMPAIGN, j), "default", LONG_US[2:-2] + (1.7e4, 1.8e4, 1.9e4, 2e4), seed=5 + j)
        return {k: (float(v) if np.ndim(v) == 0 else np.asarray(v, float).tolist()) for k, v in r.items() if k in ("n_window", "sem_window", "n_t", "times_us", "kept_t", "photons")}
    p, y = OPT.point(name, x, dB, phase)
    s = EN.evaluate(p, [y], COUNT, "equal freedom %d" % j, Serial(), state=OPT.home(name), times=LONG_US, numerics=dict(EN.FAST_TENSOR, batch=10 * COUNT, levels=OPT.levels("default"), window_us=LATE_US))[0]
    return {k: (float(s[k]) if np.ndim(s[k]) == 0 else [float(v) for v in s[k]]) for k in ("n_window", "sem_window", "n_t", "times_us", "kept_t", "photons")}


def longer():
    own, pulses, jobs = O.load(os.path.join(os.path.dirname(HERE), "14_polarization", "results"), "equal.json")["rows"], O.load(RESULTS, "map.json"), []
    for name, purities in LONG.items():
        for dB in purities:
            x = next(r["y"] for r in own if (r["name"], r["extinction_dB"]) == (name, dB)) if name not in RS.SCHEMES else next(r["x"] for r in pulses[name] if key_of(r) == ("default", dB, 0.0))
            jobs += [(name, dB, phase, x, j) for phase in ((0,) if dB is None else (0, 1)) for j in range(4 if dB is None else 2)]
    named = lambda j: "longer_%s_%s_%d_%d" % (j[0].replace(", ", "_").replace(" ", "_").replace("=", ""), j[1], j[2], j[4])
    with Pool(WORKERS) as pool:
        got = [pool.apply_async(keep.unit, (UNITS, named(j), [list(map(str, j[:3])), list(j[3]), COUNT, LONG_US], partial(_followed, j))) for j in jobs]
        got, rows = [g.get() for g in got], []
    for name, purities in LONG.items():
        for dB in purities:
            r = [q for j, q in zip(jobs, got) if (j[0], j[1]) == (name, dB)]
            n = np.array([q["n_window"] for q in r])
            rows.append(dict(name=name, extinction_dB=dB, clouds=len(r), n_window=float(n.mean()), sem_window=float(n.std(ddof=1) / np.sqrt(len(n))), times_us=r[0]["times_us"], n_t=np.mean([q["n_t"] for q in r], axis=0).tolist(),
                             kept_t=np.mean([q["kept_t"] for q in r], axis=0).tolist() if "kept_t" in r[0] else None, photons=float(np.mean([q["photons"] for q in r])) if "photons" in r[0] else None))
            print("%s, %s dB: from 17 to 20 ms %.5f +- %.5f, %s" % (name, dB, n.mean(), rows[-1]["sem_window"], np.round(rows[-1]["n_t"][-6:], 5).tolist()), flush=True)
    O.save(RESULTS, "longer.json", dict(window_us=LATE_US, rows=rows))


def _rates(job):
    from core import level_rates as LR, optima as OPT
    name, dB, y = job
    curves = []
    for phase in ((0,) if dB is None else (0, 1)):
        p, x = OPT.point(name, y, dB, phase)
        e = LR.Estimate(p, x, "default", **OPT.FINE)
        curves.append(e.weights @ e.n(RATE_US))
    return np.mean(curves, axis=0).tolist()


EARLY_US, LAST_US = (7e3, 8.5e3, 1e4), (1.7e4, 1.85e4, 2e4)
RATE_US = tuple(sorted({float(t) for t in np.round(np.geomspace(100.0, 5e4, 46), 1)} | set(EARLY_US + LAST_US)))


def rates():
    rows = [r for r in O.load(os.path.join(os.path.dirname(HERE), "14_polarization", "results"), "equal.json")["rows"] if r["name"].endswith("EOM") and not r["name"].startswith("85")]
    with Pool(min(WORKERS, 4)) as pool:
        got = pool.map(_rates, [(r["name"], r["extinction_dB"], r["y"]) for r in rows], chunksize=1)
    window = lambda n, times: float(np.mean([n[RATE_US.index(t)] for t in times]))
    out = [dict(name=r["name"], extinction_dB=r["extinction_dB"], n_t=n, early=window(n, EARLY_US), late=window(n, LAST_US)) for r, n in zip(rows, got)]
    for r in out:
        print("%s, %s dB: %.5f from 7 to 10 ms, %.5f from 17 to 20 ms (%+.1f percent)" % (r["name"], r["extinction_dB"], r["early"], r["late"], 100 * (r["late"] / r["early"] - 1)), flush=True)
    O.save(RESULTS, "rates.json", dict(times_us=list(RATE_US), rows=out))


def longer_part():
    """the settings of both pairs with the lowest estimate from 17 to 20 ms, in a process with RUN_LATE, and their clouds"""
    from core import optima as OPT
    own, rows = O.load(os.path.join(os.path.dirname(HERE), "14_polarization", "results"), "equal.json")["rows"], []
    with Pool(WORKERS) as pool:
        for name in ("D2 clock, EOM", "D2 stretched, EOM"):
            for dB in LONG[name]:
                starts = [r["y"] for r in own if r["name"] == name and r["extinction_dB"] in (dB, None)]
                starts += [y[:2] + [y[2] + d, y[3] + d] + y[4:] for y in starts[:1] for d in (-40.0, 40.0)] + [[y[0], y[1] - 0.15] + y[2:] for y in starts[:1]]
                key = "%s_%s" % (name.replace(", ", "_").replace(" ", "_"), dB)
                q = keep.unit(UNITS, "longer_own_" + key, [starts], lambda: OPT.search(name, starts, pool, dB, best=2))
                jobs = [(name, dB, phase, q["y"], j) for phase in ((0,) if dB is None else (0, 1)) for j in range(4 if dB is None else 2)]
                r = [g.get() for g in [pool.apply_async(keep.unit, (UNITS, "longer_own_cloud_%s_%d_%d" % (key, j[2], j[4]), [list(map(str, j[:3])), list(j[3]), COUNT, LONG_US], partial(_followed, j))) for j in jobs]]
                n = np.array([c["n_window"] for c in r])
                rows.append(dict(name=name, extinction_dB=dB, y=q["y"], estimate=q["n"], held=q["starts"][0], n_window=float(n.mean()), sem_window=float(n.std(ddof=1) / np.sqrt(len(n))), times_us=r[0]["times_us"], n_t=np.mean([c["n_t"] for c in r], axis=0).tolist()))
                print("%s, %s dB: estimate %.5f from %.5f, clouds %.5f +- %.5f" % (name, dB, q["n"], q["starts"][0], n.mean(), rows[-1]["sem_window"]), flush=True)
    O.save(RESULTS, "longer_own.json", dict(window_us=LATE_US, rows=rows))


def longer_own():
    subprocess.run([sys.executable, "-u", os.path.abspath(__file__), "longer_part"], cwd=HERE, env=dict(os.environ, RUN_LATE="1"), check=True)


def headline():
    """for the map of the chapters: the medians of the lower scheme of each method over the 32 likely sets of conditions, both with light of the 780 nm laser through AOMs. For the pages: the lowest and the highest of the best <n> of
    both methods over the conditions of this chapter, and <n> with the partners that an atom has in clouds of 1e4 (shared) and of 1e5 atoms (many) and the light optimized for them"""
    import plots
    from core import overview
    d, both = plots.load(), overview.both_methods(os.path.dirname(os.path.dirname(HERE)))
    pulses, eit = (min(both[n]["sets"][0] for n in names) for names in (("87 m = 0, near", "87 end, near"), ("87 D2 clock, AOMs", "87 D2 stretched, AOMs")))
    t = plots.table(d)
    lows = {f: [plots.best_of(t, names, c)[1]["n_window"] for c in ((s, dB, mG) for s in plots.STARTS for dB in plots.PURITIES for mG in plots.SCATTERS) if any(c in t[n] for n in names)] for f, names in plots.FAMILIES}
    O.save(RESULTS, "headline.json", dict(n_window=pulses, eit=eit, start="default", label="pulses %.3f,\nEIT %.3f" % (pulses, eit), what="Raman pulses and EIT cooling with light of one laser through AOMs, medians over 32 sets of conditions",
                                          best={f: [min(v), max(v)] for f, v in lows.items()}, partners=plots.partners_of(1e4), shared={n: rows[0]["n_window"] for n, rows in d["together"].items()},
                                          many={n: r["n_window"] for n, rows in d["together"].items() for r in rows if r["partners"] == TOGETHER[-1]}))


ONE, ONE_MG, QUICK = "D2 stretched, EOM", (0.0, 3.0, 10.0, 30.0), ((-np.sqrt(3), 1 / 6), (0.0, 2 / 3), (np.sqrt(3), 1 / 6))          # QUICK: the nodes of the field in a search, exact for polynomials of degree 5. The clouds take the
                                                                   # five nodes of core.free


def _at(mG, nodes):
    """(phase of the ellipse, error of the field in mG, weight) of the clouds of a scatter"""
    return [(phase, k * mG, 0.5 * w) for phase in (0, 1) for k, w in (nodes if mG else ((0.0, 1.0),))]


def one_laser():
    """each scatter starts from the settings of the smaller one and from those of chapter 14 for every extinction ratio"""
    from core import optima as OPT
    from core.search import descent
    os.makedirs(UNITS, exist_ok=True)
    _, lower, upper, steps = OPT.box(ONE)
    home, rows = [r for r in O.load(os.path.join(os.path.dirname(HERE), "14_polarization", "results"), "equal.json")["rows"] if r["name"] == ONE], []
    with Pool(WORKERS) as pool:
        for dB in PURITIES[1:]:
            known = [r["y"] for r in sorted(home, key=lambda r: r["extinction_dB"] != dB)] + OPT.KNOWN[ONE] + OPT.others(ONE)
            for mG in ONE_MG:
                parts = _at(mG, QUICK)

                def values(points):
                    v = pool.map(OPT.estimate, [(ONE, [float(q) for q in y], dB, phase, e, "default") for y in points for phase, e, _ in parts], chunksize=1)
                    return np.reshape(v, (len(points), len(parts))) @ np.array([w for *_, w in parts])

                def searched():
                    first, best = [np.clip(np.array(s, float), lower, upper).tolist() for s in known], None
                    v = values(first)
                    for i in [i for i in np.argsort(np.where(np.isfinite(v), v, np.inf)) if np.isfinite(v[i])][:1 if mG else 2]:
                        y, value, _ = descent(lambda points: np.log(values(points)), first[i], lower, upper, steps, rounds=14)
                        best = (y.tolist(), float(value)) if best is None or value < best[1] else best
                    return dict(y=best[0], n=float(np.exp(best[1])))
                q = keep.unit(UNITS, "one_laser_%g_%g" % (dB, mG), [known, dB, mG], searched)
                nodes, count = _at(mG, F.NODES), 3 if mG else 6      # clouds of 1100 atoms for each phase and node
                got = iter(pool.starmap(OPT.cloud, [(UNITS, "one_laser_%g_%g_%d_%d" % (dB, mG, i, k), ONE, q["y"], k, dB, phase, e) for i, (phase, e, _) in enumerate(nodes) for k in range(count)], chunksize=1))
                clouds, weights = [[next(got) for _ in range(count)] for _ in nodes], [(0, 0, w) for *_, w in nodes]
                n, mean = F.joined(weights, clouds), lambda key: np.sum([w * np.mean([c[key] for c in part], axis=0) for (*_, w), part in zip(nodes, clouds)], axis=0)
                rows.append(dict(name=ONE, extinction_dB=dB, scatter_mG=mG, R=0.5, y=q["y"], estimate=q["n"], n_window=float(n.mean()), sem_window=float(F.alike([(weights, clouds)]) * n.mean() / np.sqrt(len(n))),
                                 **{key: float(mean(key)) for key in ("lost_10ms", "P0", "photons", "home")}, times_us=clouds[0][0]["times_us"], n_t=mean("n_t").tolist()))
                print("%g dB, %g mG: %.4f +- %.4f (estimate %.4f)" % (dB, mG, rows[-1]["n_window"], rows[-1]["sem_window"], q["n"]), flush=True)
                known = [q["y"]] + known
    O.save(RESULTS, "one_laser.json", dict(rows=rows))


STAGES = dict(released=released, stray=stray, vapor=vapor, rates=rates, longer=longer, longer_own=longer_own, longer_part=longer_part, map=map_, light=light, one_laser=one_laser, steady=steady, after=after, noise=noise, shared=shared, removal=removal, sampled=sampled, together=together, crossed=crossed, experiments=experiments, tweezer=tweezer, errors=errors, errors_d1=errors_d1, revalue=revalue, headline=headline)

INNER = ("longer_part",)                                           # called by the stage longer_own in a process of its own, and left out of the run of every stage

if __name__ == "__main__":
    if sys.argv[1:] in (["-h"], ["--help"]):
        sys.exit(print(__doc__))
    if sys.argv[1:] in (["one"], ["one_d1"]):
        print(json.dumps((in_laboratory if sys.argv[1] == "one" else in_laboratory_d1)(DRAW)))
        sys.exit()
    for name in sys.argv[1:] or [s for s in STAGES if s not in INNER]:
        print(name, flush=True)
        if name in ALONE and sys.argv[1:] != [name]:
            subprocess.run([sys.executable, os.path.abspath(__file__), name], check=True)
            continue
        name, _, arg = name.partition(":")
        STAGES[name](*([arg.replace("_", " ")] if arg else []))
