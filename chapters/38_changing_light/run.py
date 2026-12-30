"""The computations of chapter 38. Each stage writes a file in results/, which plots.py and checks.py read:

    python run.py search     results/searches.json  for each scheme and initial temperature the settings in constant light and those with a ramp of every setting, from the same start and with the same search
    python run.py again      results/searches.json  a second search of both kinds of light along the gradient, for a case whose first search finds no gain
    python run.py clouds     results/clouds.json    the moving clouds in both kinds of light, with the same atoms
    python run.py frozen     results/frozen.json    the estimate of each ramp with one coordinate held at its end, and with the ramp of this coordinate alone
    python run.py held       results/held.json      the estimate against the time with the light of the start of the ramp held, with that of its end held, with the ramp and in the best constant light
    python run.py lab        results/lab.json       the ramps of a few knobs of the laboratory, first of the frequency of the laser alone (a chirp) and of the power of the probe alone: searches and clouds
    python run.py robust     results/robust.json    the estimate in constant and in changing light with errors of 5 percent in every power and of 10 mG in the field, drawn at random
    python run.py servo      results/servo.json     the estimate against a constant error of each knob, which gives the stability that it needs
    python run.py shared     results/shared.json    both kinds of light with several atoms in each site, for the settings of the searches and for settings searched with the collisions of a cloud of 1e4 atoms
    python run.py design     results/design.json    the clock pair in the light of one EOM with the constant light of this chapter: the frequencies and depths of its modulators, and the estimate with a field that errs, less returned light
                                                    and impure light, beside the settings of chapter 13
    python run.py aom        results/aom.json       the same with the AOM at other frequencies, its other settings searched again at each of them, in pure light and at 10 dB
    python run.py headline   results/headline.json  the stretched pair of the D2 line with its program, for the first page
    python run.py tests      results/tests.json     a ramp of zero against constant light with the same atoms, and the ramps with twice the number of intervals of constant light

A stage runs for some cases as search:D2, whose names begin so. Every part is stored in units/ and read back by a run that was stopped. RUN_WORKERS sets the number of processes (default 8)."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
import numpy as np                                                 # noqa: E402
from core import ensemble as EN, free as F, keep, optimize as O, ramps as R          # noqa: E402
from core.search import evolution                                  # noqa: E402

RESULTS, UNITS = os.path.join(HERE, "results"), os.path.join(HERE, "units")
OTHERS = os.path.dirname(HERE)
WORKERS = int(os.environ.get("RUN_WORKERS", "8"))
FIELD_G, TOP_MHz = 50.0, {1: 120.0, 2: 200.0}                      # the bounds of chapter 32
CASES = {"D2 clock": (F.clock(2), "D2", "32", "D2 clock 2"), "D2 stretched": (F.stretched(), "D2", "32", "D2 stretched"), "D1 two probes": (F.clock(2, second=True), "D1", "34", "D1 F'2 second"),
         "D1 stretched": (F.stretched(), "D1", "32", "D1 stretched"), "modulators": (R.MODULATORS, "D2", None, None), "pair of the modulators": (R.MODULATORS_PAIR, "D2", None, None)}
STARTS = ("default", "hotter", "colder")
COUNT, CLOUDS = 1100, 8
COMPARED = 24                                                     # the clouds of both pairs of the D2 line from 200/30 uK, whose programs Fig. 38.4 compares
POPULATION = int(os.environ.get("RUN_POPULATION", "24"))                # the settings of a round, more on a computer with more processors, with fewer rounds
SEARCH = dict(population=POPULATION, rounds=max(24, 50 * 24 // POPULATION), width=0.10, patience=15 if POPULATION == 24 else 9, tol=0.01)
REACH, RISE = 5.0, 8.0                                            # the box of a search about its start and that of the steps at the start of the ramp, in the steps of the problem


def known(case, start):
    """the settings of chapter 32 or 34 from which both searches begin"""
    scheme, _, chapter, name = CASES[case]
    if scheme in R.LASER:
        from core import clouds as CL
        return CL.design(R.LASER[scheme]).tolist()
    folder = next(f for f in sorted(os.listdir(OTHERS)) if f.startswith(chapter + "_"))
    rows = O.load(os.path.join(OTHERS, folder, "results"), "clouds.json")["87"][name]
    if isinstance(rows, dict):
        return rows["x"]
    at = {(r["start"], r["extinction_dB"], r["scatter_mG"]): r["x"] for r in rows}
    return at.get((start, None, 0.0)) or at["default", None, 0.0]


def bounds(case):
    scheme, line, _, _ = CASES[case]
    p = R.problem(scheme, line)
    lower, upper = list(p.lower), list(p.upper)
    if scheme in R.LASER:
        return lower, upper
    lower[4], upper[4] = -FIELD_G, FIELD_G
    if line == "D2":
        upper[0] = np.log10(TOP_MHz[scheme.excited[0]])
    return lower, upper


def around(case, x0):
    """the box of a search: REACH steps of the problem on both sides of x0, inside the bounds"""
    (lower, upper), steps = bounds(case), np.array(R.problem(*CASES[case][:2]).steps)
    return np.maximum(lower, x0 - REACH * steps).tolist(), np.minimum(upper, x0 + REACH * steps).tolist()


def ramped(case):
    """the coordinates that change during the cooling: every one but the field, which a pair of coils changes too slowly, and with the modulators the shift by the AOM and the share of the light that returns"""
    return [k for k, name in enumerate(R.problem(*CASES[case][:2]).names) if not name.startswith(("B (", "f_A", "log10 R", "field", "angle"))]


def numerics(scheme):
    from core import clouds as CL
    return CL.numerics(R.LASER[scheme]) if scheme in R.LASER else EN.FAST_TENSOR


def store(name, out):
    before = O.load(RESULTS, name) if os.path.exists(os.path.join(RESULTS, name)) else {}
    for k, v in out.items():
        before[k] = {**before.get(k, {}), **v}
    O.save(RESULTS, name, before)


def both(case, c, x0, key, first, pool):
    """the best constant light and the best ramp of a case under the condition c, from the constant light x0 and, when first holds the result at another condition, from its ramp: its settings relative to its
    constant light, and its steps"""
    scheme, line, _, _ = CASES[case]
    t, x0 = time.time(), np.clip(np.array(x0, float), *bounds(case))
    lower, upper = around(case, x0)

    def constant():
        def values(X):
            return np.log(pool.map(R.still, [(scheme, line, c, x.tolist()) for x in X], chunksize=1))
        x, v, record = evolution(values, x0, lower, upper, **SEARCH)
        return dict(x=x.tolist(), n=float(np.exp(v)), evaluations=record["evaluations"])
    q = keep.unit(UNITS, "constant_" + key, [x0.tolist(), lower, upper, SEARCH], constant)
    a0, tau0 = (first["ramp"]["a"], first["ramp"]["tau_ms"]) if first else (None, 1.0)
    x1 = np.array(q["x"]) + (np.array(first["ramp"]["x"]) - np.array(first["constant"]["x"]) if first else 0.0)

    def changing():
        low, high = around(case, x1)
        x, a, tau, n, record = R.search(scheme, line, np.clip(x1, low, high), pool, c, low, high, ramped(case), RISE * np.array(R.problem(scheme, line).steps), a0, tau0, **SEARCH)
        return dict(x=x.tolist(), a=a.tolist(), tau_ms=tau, n=n, evaluations=record["evaluations"], values=record["values"])
    r = keep.unit(UNITS, "ramp_" + key, [q["x"], REACH, RISE, SEARCH, R.EDGES_MS.tolist()] + ([x1.tolist(), a0, tau0] if first else []), changing)
    print("%s: %.5f in constant light, %.5f with a ramp of %.2f ms, %.0f s" % (key.replace("_", " "), q["n"], r["n"], r["tau_ms"], time.time() - t), "x", np.round(r["x"], 3).tolist(), "a", np.round(r["a"], 3).tolist(), flush=True)
    return dict(constant=q, ramp=r)


def search(only=""):
    with Pool(WORKERS) as pool:
        for start in STARTS:
            for case in CASES:
                if case.startswith(only):
                    first = O.load(RESULTS, "searches.json").get(case, {}).get("default") if start != "default" and os.path.exists(os.path.join(RESULTS, "searches.json")) else None
                    store("searches.json", {case: {start: both(case, F.Condition(start), known(case, start), "%s_%s" % (case.replace(" ", "_"), start), first, pool)}})


def again(only=""):
    """a second search of both kinds of light by core.search.descent, which follows the gradient. The constant light starts from the lowest of the settings that the first search found for the three initial
    temperatures. The ramp starts from the lowest of their ramps, moved to the new constant light and as they are, and of ramps that raise the power of the probe alone"""
    from core.search import descent
    found = O.load(RESULTS, "searches.json")
    with Pool(WORKERS) as pool:
        for case in CASES:
            if not case.startswith(only):
                continue
            scheme, line, _, _ = CASES[case]
            p, free = R.problem(scheme, line), ramped(case)
            begin = lambda start: dict(x=known(case, start), a=[0.0] * len(p.names), tau_ms=1.0, n=None)          # a case without a first search starts from the settings of the chapter that found them
            rows = found.get(case) or {start: dict(constant=begin(start), ramp=begin(start)) for start in AGAIN_STARTS}
            (lower, upper), steps, n = bounds(case), np.array(p.steps, float), len(p.names)
            rise, first = RISE * steps, {s: {k: dict(row.get("first", row)[k]) for k in ("constant", "ramp")} for s, row in rows.items()}
            for start in rows:
                c, key, t = F.Condition(start), "%s_%s" % (case.replace(" ", "_"), start), time.time()
                X = [np.clip(q["constant"]["x"], lower, upper).tolist() for q in first.values()]

                def constant():
                    value = lambda Z: np.log(pool.map(R.still, [(scheme, line, c, x.tolist()) for x in Z], chunksize=1))
                    v = value(np.array(X))
                    x, best, record = descent(value, X[int(np.nanargmin(v))], lower, upper, steps, rounds=16)
                    return dict(x=x.tolist(), n=float(np.exp(best)), evaluations=record["evaluations"], starts=np.exp(v).tolist())
                q = keep.unit(UNITS, "again_constant_" + key, [X, "second rule"], constant)
                x0, starts = np.array(q["x"]), []
                for f in first.values():
                    a, tau = np.array(f["ramp"]["a"]), f["ramp"]["tau_ms"]
                    if np.abs(a).max() > 0:
                        starts += [(np.array(f["ramp"]["x"]), a, tau), (np.clip(x0 + np.array(f["ramp"]["x"]) - np.array(f["constant"]["x"]), lower, upper), a, tau)]
                starts += [(x0, 0.0 * x0, 1.0)] + [(x0, s * steps[1] * np.eye(n)[1] - f * steps[0] * np.eye(n)[0], tau) for s in (2.0, 5.0) for f in (0.0, 2.0) for tau in (0.7, 1.5)]

                def changing():
                    pack = lambda x, a, tau: np.concatenate([x, np.asarray(a)[free], [np.log10(tau)]])
                    value = lambda Z: np.log(pool.map(R.estimate, [(scheme, line, c, c.parts()[0], free, z.tolist()) for z in Z], chunksize=1))
                    Z = [pack(*s) for s in starts]
                    v = value(Z)
                    low, high = np.concatenate([lower, -rise[free], [R.TAU[0]]]), np.concatenate([upper, rise[free], [R.TAU[1]]])
                    z, best, record = descent(value, Z[int(np.nanargmin(v))], low, high, np.concatenate([steps, steps[free], [0.15]]), rounds=14)
                    a = np.zeros(n)
                    a[free] = z[n:n + len(free)]
                    return dict(x=z[:n].tolist(), a=a.tolist(), tau_ms=float(10 ** z[-1]), n=float(np.exp(best)), evaluations=record["evaluations"], values=record["values"], starts=np.exp(v).tolist())
                g = keep.unit(UNITS, "again_ramp_" + key, [[np.asarray(v).tolist() for v in s] for s in starts] + ["second rule"], changing)
                store("searches.json", {case: {start: dict(constant=q, ramp=g, first=first[start])}})
                print("%s: %.5f in constant light (starts %s), %.5f with a ramp of %.2f ms (starts %s), %.0f s" % (key.replace("_", " "), q["n"], np.round(q["starts"], 5).tolist(), g["n"], g["tau_ms"], np.round(g["starts"], 5).tolist(), time.time() - t),
                      "x", np.round(g["x"], 3).tolist(), "a", np.round(g["a"], 3).tolist(), flush=True)


def clouds_of(case, start):
    return COMPARED if case in ("D2 clock", "D2 stretched") and start == "default" else CLOUDS


def _cloud(args):
    key, job = args
    ramp = job[5]
    return keep.unit(UNITS, key, [list(job[4]), None if ramp is None else [list(ramp[0]), ramp[1]], job[6], job[7]], lambda: R.cloud(job[:5] + (None if ramp is None else R.Ramp(ramp[0], tau_ms=ramp[1]),) + job[6:]))


def clouds(only=""):
    q = O.load(RESULTS, "searches.json")
    with Pool(WORKERS) as pool:
        for start in STARTS:
            for case in CASES:
                if not case.startswith(only) or start not in q.get(case, {}):
                    continue
                scheme, line, _, _ = CASES[case]
                c, part, row, t = F.Condition(start), F.Condition(start).parts()[0], q[case][start], time.time()
                for kind in ("constant", "ramp"):
                    s = row[kind]
                    jobs = [("cloud_%s_%s_%s_%d" % (kind, case.replace(" ", "_"), start, k), (scheme, line, c, part, s["x"], None if kind == "constant" else (s["a"], s["tau_ms"]), COUNT, "free tones" + " %d" % k * (k > 0), numerics(scheme)))
                            for k in range(clouds_of(case, start))]
                    m = F.mean_cloud(c.parts(), [pool.map(_cloud, jobs, chunksize=1)])
                    store("clouds.json", {case: {"%s, %s" % (start, kind): m}})
                    print("%s, %s, %s: %.5f +- %.5f (estimate %.5f), lost %.3f, photons %.0f, %.0f s" % (case, start, kind, m["n_window"], m["sem_window"], s["n"], m["lost_10ms"], m["photons"], time.time() - t), flush=True)


def _part(job):
    """the estimate of a ramp for the job (case, start, x, a, tau_ms)"""
    case, start, x, a, tau = job
    scheme, line, _, _ = CASES[case]
    return R.estimate((scheme, line, F.Condition(start), F.Condition(start).parts()[0], list(range(len(x))), list(x) + list(a) + [float(np.log10(tau))]))


def frozen(only=""):
    q = O.load(RESULTS, "searches.json")
    with Pool(WORKERS) as pool:
        for case, rows in q.items():
            for start, row in rows.items():
                if not case.startswith(only):
                    continue
                s = row["ramp"]
                a, names = np.array(s["a"]), R.problem(*CASES[case][:2]).names
                one = lambda k: np.where(np.arange(len(a)) == k, a, 0.0)
                jobs = [(case, start, s["x"], a.tolist(), s["tau_ms"]), (case, start, s["x"], [0.0] * len(a), s["tau_ms"])] + \
                       [(case, start, s["x"], v.tolist(), s["tau_ms"]) for k in range(len(a)) for v in (a - one(k), one(k))]
                n = keep.unit(UNITS, "frozen_%s_%s" % (case.replace(" ", "_"), start), [jobs], lambda: pool.map(_part, jobs, chunksize=1))
                out = dict(ramp=n[0], end=n[1], constant=row["constant"]["n"], names=names, without=n[2::2], alone=n[3::2])
                store("frozen.json", {case: {start: out}})
                print("%s, %s: ramp %.5f, its end alone %.5f, constant %.5f" % (case, start, n[0], n[1], out["constant"]), {names[k].split("/")[0]: (round(out["without"][k] / n[0], 2), round(out["alone"][k] / n[1], 2)) for k in range(len(a))}, flush=True)


HELD_US = (100.0, 200.0, 500.0, 900.0, 1500.0, 2300.0, 3500.0, 5000.0, 7000.0, 10000.0, 15000.0, 20000.0, 30000.0, 50000.0)


def _held(job):
    case, start, x, a, tau = job
    p = R.problem(*CASES[case][:2])
    w, n = R.levels(p, np.array(x), R.Ramp(np.array(a), tau_ms=tau), HELD_US, start, **F.COARSE)
    return (w @ (n @ np.arange(n.shape[2]))).tolist()


def held(only=""):
    q = O.load(RESULTS, "searches.json")
    jobs, owner = [], []
    for case, rows in q.items():
        for start, row in rows.items():
            if case.startswith(only):
                s, zero = row["ramp"], [0.0] * len(row["ramp"]["a"])
                first = (np.array(s["x"]) + np.array(s["a"])).tolist()
                for name, x, a in (("start", first, zero), ("end", s["x"], zero), ("ramp", s["x"], s["a"]), ("constant", row["constant"]["x"], zero)):
                    jobs.append((case, start, x, a, s["tau_ms"]))
                    owner.append((case, start, name))
    with Pool(WORKERS) as pool:
        got = keep.unit(UNITS, "held_%s" % (only.replace(" ", "_") or "all"), [jobs], lambda: pool.map(_held, jobs, chunksize=1))
    for (case, start, name), n in zip(owner, got):
        store("held.json", {case: {"%s, %s" % (start, name): dict(times_us=HELD_US, n=n)}})
        print(case, start, name, np.round(n, 4).tolist(), flush=True)


# ramps of a few knobs ------------------------------------------------------------------------------------------------------------------------------------
AGAIN_STARTS = os.environ.get("AGAIN_STARTS", "default").split(",")          # of the stage again for a case that the stage search has not treated
LAB_STARTS = os.environ.get("LAB_STARTS", "default").split(",")
KNOBS_LAB = {"laser": (0, 2), "probe power": (1, 2), "laser and probe": (0, 1, 2), "laser, probe and control": (0, 1, 2, 5), "powers of probe and pumps": (1, 2, 3, 4)}          # which of core.ramps.LAB move. The frequency of the probe follows the light shifts in each


def _lab_cloud(args):
    key, (case, start, x, y, tau, k) = args
    scheme, line, _, _ = CASES[case]

    def compute():
        c = F.Condition(start)
        return R.cloud((scheme, line, c, c.parts()[0], x, R.lab_ramp(R.problem(scheme, line), y, tau), COUNT, "free tones" + " %d" % k * (k > 0), EN.FAST_TENSOR))
    return keep.unit(UNITS, key, [x, y, tau, COUNT, k], compute)


def lab(only=""):
    """programs that move a few knobs of the laboratory, with every setting of the light at the end free. Each search follows the gradient from the lowest of these starts: the ramp of every setting with its other knobs
    left out, constant light, and the programs with fewer knobs found before"""
    from core.search import descent
    found, jobs = O.load(RESULTS, "searches.json"), []
    with Pool(WORKERS) as pool:
        for case in CASES:
            for start in LAB_STARTS:
                if not case.startswith(only) or start not in found.get(case, {}) or CASES[case][0] in R.LASER:
                    continue
                scheme, line, _, _ = CASES[case]
                p, s, c = R.problem(scheme, line), found[case][start]["ramp"], F.Condition(start)
                x0, n, K = np.array(s["x"]), len(p.names), len(R.LAB)
                a, b = (p.settings(x0 + f * np.array(s["a"])).fixed for f in (1.0, 0.0))          # the knobs of the ramp of every setting at its start
                y0 = np.array([a[0].f_MHz - b[0].f_MHz, 2 * np.log(a[1].rabi0_MHz / b[1].rabi0_MHz), 1e3 * ((a[1].f_MHz - b[1].f_MHz) - (a[0].f_MHz - b[0].f_MHz)), 2 * np.log(a[2].rabi0_MHz / b[2].rabi0_MHz),
                               2 * np.log(a[3].rabi0_MHz / b[3].rabi0_MHz), 2 * np.log(a[0].rabi0_MHz / b[0].rabi0_MHz)])
                lower, upper = bounds(case)
                bottom = np.concatenate([lower, [q[1] for q in R.LAB], [R.TAU[0]]])
                top = np.concatenate([upper, [q[2] for q in R.LAB], [R.TAU[1]]])
                step = np.concatenate([p.steps, R.LAB_STEPS, [0.15]])
                before = []
                for name, moved in KNOBS_LAB.items():
                    use = list(range(n)) + [n + k for k in moved] + [n + K]
                    mask = np.isin(np.arange(K), moved)
                    starts = [np.concatenate([x0, np.where(mask, y0, 0.0), [np.log10(s["tau_ms"])]]), np.concatenate([found[case][start]["constant"]["x"], np.zeros(K), [0.0]])]
                    starts += [z for m, z in before if set(m) <= set(moved)]
                    starts = [np.clip(z, bottom, top).tolist() for z in starts]

                    def compute():
                        def full(z):
                            out = np.zeros(n + K + 1)
                            out[use] = z
                            return out.tolist()
                        value = lambda Z: np.log(pool.map(R.estimate_lab, [(scheme, line, c, c.parts()[0], full(z)) for z in Z], chunksize=1))
                        Z = [np.array(z)[use] for z in starts]
                        v = value(Z)
                        z, best, record = descent(value, Z[int(np.nanargmin(v))], bottom[use], top[use], step[use], rounds=12)
                        z = full(z)
                        return dict(x=z[:n], y=z[n:-1], tau_ms=float(10 ** z[-1]), n=float(np.exp(best)), evaluations=record["evaluations"], starts=np.exp(v).tolist())
                    t = time.time()
                    q = keep.unit(UNITS, "lab_%s_%s_%s" % (case.replace(" ", "_"), start, name.replace(" ", "_").replace(",", "")), [starts, use, "second rule"], compute)
                    before.append((moved, np.concatenate([q["x"], q["y"], [np.log10(q["tau_ms"])]])))
                    store("lab.json", {case: {"%s, %s" % (start, name): q}})
                    print("%s, %s, %s: %.5f (every setting %.5f, constant %.5f), %.0f s" % (case, start, name, q["n"], s["n"], found[case][start]["constant"]["n"], time.time() - t), "knobs", np.round(q["y"], 3).tolist(), "tau %.2f ms" % q["tau_ms"],
                          "the starts", np.round(q["starts"], 5).tolist(), flush=True)
                    jobs += [((case, start, name), ("labcloud_%s_%s_%s_%d" % (case.replace(" ", "_"), start, name.replace(" ", "_").replace(",", ""), k), (case, start, q["x"], q["y"], q["tau_ms"], k))) for k in range(clouds_of(case, start))]
        got = pool.map(_lab_cloud, [j for _, j in jobs], chunksize=1)
    out = O.load(RESULTS, "lab.json")
    for case, start, name in dict.fromkeys(o for o, _ in jobs):
        m = F.mean_cloud(F.Condition(start).parts(), [[g for g, (o, _) in zip(got, jobs) if o == (case, start, name)]])
        out[case]["%s, %s" % (start, name)]["cloud"] = m
        print("%s, %s, %s: %.5f +- %.5f (estimate %.5f)" % (case, start, name, m["n_window"], m["sem_window"], out[case]["%s, %s" % (start, name)]["n"]), flush=True)
    O.save(RESULTS, "lab.json", out)


# errors in both kinds of light ---------------------------------------------------------------------------------------------------------------------------
DRAWS = 48


def _with_errors(job):
    """the estimates in constant light and with the ramp for the job (case, start, constant settings, ramp (x, a, tau), factors of the powers, error of the field in G)"""
    case, start, still, (x, a, tau), powers, field = job
    scheme, line, _, _ = CASES[case]
    p, out = F.FreeProblem(scheme, line, field_error_G=field, powers=powers), []
    for y, ramp in ((still, R.Ramp()), (x, R.Ramp(np.array(a), tau_ms=tau))):
        try:
            out.append(min(R.mean(p, np.array(y), ramp, start, **F.COARSE), 5.0))
        except (ValueError, np.linalg.LinAlgError):
            out.append(None)
    return out


def robust(only=""):
    from scipy.stats import norm, qmc
    found, u = O.load(RESULTS, "searches.json"), norm.ppf(qmc.Sobol(5, seed=38).random_base2(6)[:DRAWS])
    with Pool(WORKERS) as pool:
        for case, rows in found.items():
            for start, row in rows.items():
                if not case.startswith(only) or CASES[case][0] in R.LASER:
                    continue
                names = ["control", "probe"] + [q.name for q in CASES[case][0].pumps]
                draws = [({n: float(1 + 0.05 * v) for n, v in zip(names, q)}, 0.01 * float(q[4])) for q in u]
                s = row["ramp"]
                jobs = [(case, start, row["constant"]["x"], (s["x"], s["a"], s["tau_ms"])) + q for q in [({}, 0.0)] + draws]
                n = keep.unit(UNITS, "robust_%s_%s" % (case.replace(" ", "_"), start), [jobs], lambda: pool.map(_with_errors, jobs, chunksize=1))
                both = np.array([q for q in n[1:] if None not in q])
                store("robust.json", {case: {start: dict(exact=n[0], draws=draws, n=n[1:])}})
                print("%s, %s: exact %.5f and %.5f, medians with errors %.5f and %.5f, 84 percent below %.5f and %.5f, the ramp is colder in %d of %d" % ((case, start) + tuple(n[0]) + tuple(np.median(both, axis=0)) + tuple(np.quantile(both, 0.84, axis=0)) + (np.sum(both[:, 1] < both[:, 0]), len(both))), flush=True)


# the error of each knob ----------------------------------------------------------------------------------------------------------------------------------
# each knob with the offsets at which the estimate is taken: "laser" moves every resonant tone (MHz) and "split" the probe against the control or the two Raman beams (kHz). The powers are those of the tones in the order control, probe, dark-state pump, F = 2 repumper, and for the pulses the Raman beams (their product
# gives the Rabi frequency) and the two powers of the pumping light. "all" is the power of one laser that makes every tone
KNOBS = {"lattice": (-0.04, -0.02, 0.02, 0.04), "all": (-0.10, -0.05, 0.05, 0.10), "first": (-0.10, -0.05, 0.05, 0.10), "second": (-0.10, -0.05, 0.05, 0.10), "third": (-0.20, -0.10, 0.10, 0.20),
         "fourth": (-0.10, -0.05, 0.05, 0.10), "field": (-20.0, -10.0, 10.0, 20.0), "laser": (-5.0, -2.0, 2.0, 5.0), "split": (-20.0, -10.0, -5.0, 5.0, 10.0, 20.0)}
ORDER = ("first", "second", "third", "fourth")


def chapter_37():
    """the module run.py of chapter 37"""
    import importlib.util
    folder = next(f for f in sorted(os.listdir(OTHERS)) if f.startswith("37_"))
    spec = importlib.util.spec_from_file_location("best", os.path.join(OTHERS, folder, "run.py"))
    best = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(best)
    return best


def servo():
    """the estimates of chapter 37 at 20 dB with one knob off at a time, each in a process of its own, which sets the lattice before core loads"""
    best = chapter_37()
    exact = dict(dB=20.0, phase_deg=0.0, lattice=1.0, radius_um=best.config.MODE_RADIUS_UM, T_uK=200.0, field_mG=0.0, powers=[1.0] * 4, phase_dB=-300.0, depth_dB=-300.0, shake_dB=-300.0, background=0.0)

    def off(knob, v):
        q = dict(exact, powers=list(exact["powers"]))
        if knob in ("field", "laser", "split"):
            q[{"field": "field_mG", "laser": "laser_MHz", "split": "split_kHz"}[knob]] = v
        elif knob == "lattice":
            q["lattice"] = 1.0 + v
        else:
            for k in range(4) if knob == "all" else (ORDER.index(knob),):
                q["powers"][k] = 1.0 + v
        return q
    jobs = [("exact", 0.0, exact)] + [(knob, v, off(knob, v)) for knob, values in KNOBS.items() for v in values]
    with best.ThreadPoolExecutor(WORKERS) as pool:
        got = keep.unit(UNITS, "servo", [[j[2] for j in jobs]], lambda: list(pool.map(best._laboratory, [j[2] for j in jobs])))
    out = dict(exact=got[0], knobs={knob: dict(offset=[j[1] for j in jobs if j[0] == knob], n={s: [g[s] for j, g in zip(jobs, got) if j[0] == knob] for s in got[0]}) for knob in KNOBS})
    O.save(RESULTS, "servo.json", out)
    for knob, q in out["knobs"].items():
        print(knob, q["offset"], {s: [None if v is None else round(v / out["exact"][s], 2) for v in row] for s, row in q["n"].items()}, flush=True)


# several atoms in a site ---------------------------------------------------------------------------------------------------------------------------------
PARTNERS, TOGETHER = (0.0, 0.25, 0.5, 1.0, 2.0, 5.0), 1.4          # the partners of an atom in its site in the estimates, and those in a cloud of 1e4 atoms with the length of the molasses (chapter 37)


def _shared(args):
    key, (job, partners) = args
    ramp = job[5]
    return keep.unit(UNITS, key, [list(job[4]), None if ramp is None else [list(ramp[0]), ramp[1]], job[6], job[7], partners], lambda: R.cloud(job[:5] + (None if ramp is None else R.Ramp(ramp[0], tau_ms=ramp[1]),) + job[6:], partners))


def _partnered(job):
    """the estimate with collisions for the job (case, x, a or None, tau_ms, partners)"""
    case, x, a, tau, partners = job
    p = R.given(*CASES[case][:2], collided(partners))
    return float(R.mean(p, np.array(x), R.Ramp(None if a is None else np.array(a), tau_ms=tau), **F.COARSE)) if a is not None else R.still(CASES[case][:2] + (collided(partners), x))


def collided(partners):
    """the condition of the cloud from 200/30 uK whose atoms have a number of partners in their sites, with the collisions of chapter 37"""
    folder = os.path.join(OTHERS, next(f for f in sorted(os.listdir(OTHERS)) if f.startswith("37_")), "results")
    often, to = O.load(folder, "collisions.json")["amplitude"][0], O.load(folder, "removal.json")["collision"]
    return F.Condition(struck=(1e-3 * partners * often, tuple(to)) if partners else None)


def shared(only="D2"):
    """the light of the searches and that searched for the partners of a cloud of 1e4 atoms, in the estimate for several numbers of partners and in clouds"""
    q, out, c = O.load(RESULTS, "searches.json"), {}, F.Condition()
    cases = [k for k in ("D2 stretched", "D2 clock") if k in q and k.startswith(only)]
    levels = dict(EN.FAST_TENSOR, levels=24)                       # as in chapter 37, since a collision gives several quanta
    with Pool(WORKERS) as pool:
        for case in cases:
            alone = q[case]["default"]
            together = both(case, collided(TOGETHER), alone["constant"]["x"], "%s_%g_partners" % (case.replace(" ", "_"), TOGETHER), alone, pool)
            lights = {"constant, alone": (alone["constant"]["x"], None, 1.0), "ramp, alone": (alone["ramp"]["x"], alone["ramp"]["a"], alone["ramp"]["tau_ms"]),
                      "constant, together": (together["constant"]["x"], None, 1.0), "ramp, together": (together["ramp"]["x"], together["ramp"]["a"], together["ramp"]["tau_ms"])}
            jobs = [(case,) + light + (n,) for light in lights.values() for n in PARTNERS]
            got = iter(keep.unit(UNITS, "partnered_" + case.replace(" ", "_"), [jobs], lambda: pool.map(_partnered, jobs, chunksize=1)))
            out[case] = {name: dict(x=x, a=a, tau_ms=tau, partners=PARTNERS, n=[next(got) for _ in PARTNERS]) for name, (x, a, tau) in lights.items()}
            for name, r in out[case].items():
                print(case, name, dict(zip(PARTNERS, np.round(r["n"], 5).tolist())), flush=True)
            store("shared.json", {case: out[case]})
        jobs, owner = [], []
        for case in cases:
            scheme, line, _, _ = CASES[case]
            for name, r in out[case].items():
                for k in range(CLOUDS):
                    job = (scheme, line, c, c.parts()[0], r["x"], None if r["a"] is None else (r["a"], r["tau_ms"]), COUNT, "free tones" + " %d" % k * (k > 0), levels)
                    jobs.append(("shared_%s_%s_%d" % (name.replace(", ", "_"), case.replace(" ", "_"), k), (job, TOGETHER)))
                    owner.append((case, name))
        got = pool.map(_shared, jobs, chunksize=1)
    for case, name in dict.fromkeys(owner):
        m = out[case][name]["cloud"] = F.mean_cloud(c.parts(), [[g for g, o in zip(got, owner) if o == (case, name)]])
        print("%s, %s, %g partners: %.5f +- %.5f" % (case, name, TOGETHER, m["n_window"], m["sem_window"]), flush=True)
        store("shared.json", {case: out[case]})


# tests ---------------------------------------------------------------------------------------------------------------------------------------------------
def _halved(args):
    """the task (function, argument) with every interval of core.ramps cut into two"""
    task, arg = args
    edges = R.EDGES_MS
    R.EDGES_MS = np.sort(np.concatenate([edges, 0.5 * (edges[1:] + edges[:-1])]))
    try:
        return task(arg)
    finally:
        R.EDGES_MS = edges


def tests():
    q, out = O.load(RESULTS, "searches.json"), {}
    with Pool(WORKERS) as pool:
        jobs = [(case, start, row["ramp"]["x"], row["ramp"]["a"], row["ramp"]["tau_ms"]) for case, rows in q.items() for start, row in rows.items()]
        one, two = (keep.unit(UNITS, "tests_estimate_%d" % k, [jobs], lambda: pool.map(_part if k == 1 else _halved, jobs if k == 1 else [(_part, j) for j in jobs], chunksize=1)) for k in (1, 2))
        out["estimate"] = [dict(case=j[0], start=j[1], intervals_8=a, intervals_16=b) for j, a, b in zip(jobs, one, two)]
        for row in out["estimate"]:
            print(row, flush=True)
        found = [(case, start) for case, rows in q.items() for start in rows if CASES[case][0] not in R.LASER]
        got = pool.map(R.still, [CASES[case][:2] + (F.Condition(start), list(known(case, start))) for case, start in found], chunksize=1)
        out["known"] = {case: {s: n for (k, s), n in zip(found, got) if k == case} for case in dict.fromkeys(k for k, _ in found)}
        c = F.Condition()
        for case in ("D2 stretched", "D2 clock"):
            (scheme, line, _, _), row = CASES[case], q[case]["default"]
            job = lambda s, ramp, k: (scheme, line, c, c.parts()[0], s["x"], ramp, COUNT, "free tones" + " %d" % k * (k > 0), numerics(scheme))
            fine = pool.map(_halved, [(_cloud, ("tests_fine_%s_%d" % (case.replace(" ", "_"), k), job(row["ramp"], (row["ramp"]["a"], row["ramp"]["tau_ms"]), k))) for k in range(CLOUDS)], chunksize=1)
            zero = pool.map(_cloud, [("tests_zero_%s_%d" % (case.replace(" ", "_"), k), job(row["constant"], ([0.0] * len(row["constant"]["x"]), 1.0), k)) for k in range(CLOUDS)], chunksize=1)
            same = {kind: pool.map(_cloud, [("cloud_%s_%s_default_%d" % (kind, case.replace(" ", "_"), k), job(row[kind], None if kind == "constant" else (row["ramp"]["a"], row["ramp"]["tau_ms"]), k)) for k in range(CLOUDS)], chunksize=1)
                    for kind in ("constant", "ramp")}                # those of the stage clouds with the same atoms
            out[case] = {name: F.mean_cloud(c.parts(), [v]) for name, v in dict(fine=fine, zero=zero, **same).items()}
            print(case, {k: "%.5f +- %.5f" % (v["n_window"], v["sem_window"]) for k, v in out[case].items()}, flush=True)
    O.save(RESULTS, "tests.json", out)


DESIGN = [("field", dict(field_error_G=e), None) for e in (-1.0, -0.3, 0.0, 0.3, 1.0)] + [("returned light", {}, R) for R in (0.35, 0.15)] + [("20 dB", dict(extinction_dB=20.0, angles_deg=a), None) for a in ((0, 0), (90, 90))] + [("four tones", None, None)]
FOUR_TONES = ("control", "probe", "dark-state pump", "F = 2 repumper")          # those that the scheme needs. The EOM makes further lines


def _designed(job):
    from dataclasses import replace
    from core import clouds as CL, level_rates as LR, pumping as PU
    x, more, returned = job
    if more is None:
        p = CL.altered("D2 tone", lambda t: t if t.name in FOUR_TONES else replace(t, rabi0_MHz=0.0), [4.0], x)
    else:
        p = PU.PumpProblem("D2", "eom", **more)
    x = np.array(x, float)
    p.scheme = F.clock(2)
    if returned:
        x[5] = np.log10(returned)
    return min(float(LR.Estimate(p, x, **F.COARSE).mean()), 5.0)


def design():
    from core import clouds as CL, pumping as PU
    points = {"chapter 13": CL.design("D2 tone").tolist(), "this chapter": O.load(RESULTS, "searches.json")["modulators"]["default"]["constant"]["x"]}
    jobs = [(x, more, returned) for x in points.values() for _, more, returned in DESIGN]
    with Pool(WORKERS) as pool:
        n = keep.unit(UNITS, "design", [list(points.values()), [list(map(str, q)) for q in DESIGN], "second rule"], lambda: pool.map(_designed, jobs, chunksize=1))
    out, p = {}, PU.PumpProblem("D2", "eom")
    for i, (name, x) in enumerate(points.items()):
        s = p.settings(np.array(x, float))
        m = s.modulators(p.model_at(s.B_G))
        out[name] = dict(x=x, modulators={key: float(m[key]) for key in ("eom_MHz", "beta", "second_tone_MHz", "second_beta", "aom_MHz")}, B_G=float(s.B_G),
                         rows=[dict(kind=kind, field_error_G=(more or {}).get("field_error_G", 0.0), returned=returned, extinction_dB=(more or {}).get("extinction_dB"), n=v) for (kind, more, returned), v in zip(DESIGN, n[i * len(DESIGN):])])
        print(name, {key: round(v, 3) for key, v in out[name]["modulators"].items()}, np.round([q["n"] for q in out[name]["rows"]], 4).tolist(), flush=True)
    O.save(RESULTS, "design.json", out)


AOMS_MHZ = (-150.0, -175.0, -200.0, -225.0, -250.0, -275.0, -300.0, -350.0, -400.0, -500.0)          # the shift of the returned light, in two passes
AOM_STEPS = (0.06, 0.08, 20.0, 5.0, 0.2, 5.0, 0.2)                # of the searches: Delta, the ratio, epsilon, delta_eff, the field, the pump and its Rabi frequency
ELLIPSES = ((0, 0), (90, 90))


def _shifted(job):
    """the estimate of the clock pair in the light of one EOM for the job (extinction ratio, angles of the ellipses, f_A, its seven other settings)"""
    from core import level_rates as LR, pumping as PU
    dB, angles, f_A, y = job
    p = PU.PumpProblem("D2", "eom", extinction_dB=dB, angles_deg=angles)
    p.scheme = F.clock(2)
    try:
        return min(float(LR.Estimate(p, np.array(list(y[:4]) + [f_A, np.log10(0.5)] + list(y[4:])), **F.COARSE).mean()), 5.0)
    except (ValueError, np.linalg.LinAlgError):
        return np.nan


def aom():
    from core import clouds as CL, pumping as PU
    from core.search import descent
    p, free, out = PU.PumpProblem("D2", "eom"), [0, 1, 2, 3, 6, 7, 8], {}
    low, high = np.array(p.lower, float)[free], np.array(p.upper, float)[free]
    first = [np.array(CL.design("D2 tone"), float)[free].tolist(), np.array(O.load(RESULTS, "searches.json")["modulators"]["default"]["constant"]["x"], float)[free].tolist()]
    with Pool(WORKERS) as pool, ThreadPoolExecutor(2 * len(AOMS_MHZ)) as searches:          # every search waits for its own points, and all of them share the processes
        def one(job):
            dB, f_A = job

            def values(Y):
                angles = ELLIPSES[:1] if dB is None else ELLIPSES
                v = pool.map(_shifted, [(dB, a, f_A, list(map(float, y))) for y in Y for a in angles], chunksize=1)
                return np.reshape(v, (len(Y), len(angles))).mean(axis=1)

            def compute():
                v = values(first)
                if not np.isfinite(v).any():
                    return dict(y=None, n=None, evaluations=len(first))          # no start holds the atoms at this shift
                y, best, record = descent(lambda Y: np.log(values(Y)), first[int(np.nanargmin(v))], low, high, AOM_STEPS, rounds=16)
                return dict(y=y.tolist(), n=float(np.exp(best)), evaluations=record["evaluations"])
            q = keep.unit(UNITS, "aom_%s_%g" % ("pure" if dB is None else "%gdB" % dB, f_A), [first, dB, f_A, list(AOM_STEPS)], compute)
            print("%s dB, f_A %g MHz:" % (dB, f_A), "no estimate" if q["n"] is None else "%.4f %s" % (q["n"], np.round(q["y"], 3).tolist()), flush=True)
            return dict(f_A_MHz=f_A, **q)
        for dB in (None, 10.0):
            out["pure" if dB is None else "%g dB" % dB] = searches.map(one, [(dB, f_A) for f_A in AOMS_MHZ])
        out = {k: list(v) for k, v in out.items()}
    O.save(RESULTS, "aom.json", out)


def headline():
    """the stretched pair of the D2 line in changing light, for the map of the chapters"""
    q = O.load(RESULTS, "clouds.json")["D2 stretched"]["default, ramp"]
    O.save(RESULTS, "headline.json", dict(n_window=q["n_window"], sem=q["sem_window"], P0_10ms=q["P0"], start="default", label="%s, ramp", what="D2 line, stretched pair with free tones that follow a program"))


STAGES = dict(search=search, again=again, clouds=clouds, frozen=frozen, held=held, lab=lab, robust=robust, servo=servo, shared=shared, tests=tests, design=design, aom=aom, headline=headline)

if __name__ == "__main__":
    for name in sys.argv[1:] or list(STAGES):
        print(name, flush=True)
        name, _, arg = name.partition(":")
        STAGES[name](*([arg.replace("_", " ")] if arg else []))
