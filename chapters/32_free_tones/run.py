"""The computations of chapter 32. Each stage writes a file in results/, which plots.py and checks.py read:

    python run.py search     results/searches.json    for every pair, line and isotope the settings of the free tones in pure light and a steady field, searched with the estimate of core.level_rates
    python run.py conditions results/conditions.json  the best pair of each kind searched again for each start, extinction ratio and scatter of the field
    python run.py again      results/conditions.json  a second search for impure light, from the lowest of the settings of every condition of the pair
    python run.py clouds     results/clouds.json      the moving clouds of core.ensemble at all these settings
    python run.py polish     results/polished.json    one pair searched further from its settings with the moving clouds themselves, for a pair whose clouds end far above the estimate, as polish:D2_stretched
    python run.py freedoms   results/freedoms.json    the clock pair of the D2 line in 87Rb from the light of one laser with its modulators to free light, one freedom after the other
    python run.py steps      results/steps.json       the same from the light of the modulators with every setting searched again (chapter 28)
    python run.py powers     results/powers.json      the estimate against the power of each tone and the two-photon detuning, and clouds with one tone stronger or weaker by 20 percent, or by 5 and 10 percent
    python run.py other      results/other.json       the same and the cloud for the clock pair of the D2 line through the other excited level
    python run.py retuned    results/retuned.json     the estimate against the power of the control and of the repumper, with the probe set again to the best frequency
    python run.py robust     results/robust.json      the clock pair of the D2 line searched for the mean over errors of 5 percent of its control and of its repumper
    python run.py atoms      results/atoms.json       the photons that the weakest tone brings in 10 ms, those that an atom scatters, and the estimate with a weaker and with a stronger pump on F = 1
    python run.py across     results/across.json      the rates of cooling and heating against the distance from the axis, in the light of the modulators and in free light
    python run.py numerics   results/numerics.json    two clouds with finer radii, levels and time steps
    python run.py levels     results/levels.json      the stretched pair of the D2 line from 400/60 uK with 16 and with 24 axial levels
    python run.py revalue    results/clouds.json      the estimate of every stored setting again, after a change of core/level_rates.py, also in searches.json and conditions.json
    python run.py headline   results/headline.json    the clock pair of the D2 line in 87Rb, for the first page

The isotope is a value of config.py, set here before core is loaded: RUN_ISOTOPE = 85 or 87 (default). Without a stage every stage runs for both isotopes. A stage runs for some cases as search:D1, those
whose names begin so. Every part is stored in units/ and read back by a run that was stopped. RUN_WORKERS sets the number of processes (default 8)."""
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
from core import clouds as CL, ensemble as EN, free as F, keep, optimize as O          # noqa: E402
from core.lattices import Serial                                   # noqa: E402
from core.level_rates import RADII                                 # noqa: E402

RESULTS, UNITS = os.path.join(HERE, "results"), os.path.join(HERE, "units")
WORKERS = int(os.environ.get("RUN_WORKERS", "8"))
# the settings of a round of the two kinds of search, and its rounds. RUN_POPULATION replaces both numbers on a computer with more processors, and the rounds shrink by the same factor
POPULATION = {k: int(os.environ.get("RUN_POPULATION", v)) for k, v in (("search", 24), ("condition", 16))}
ROUNDS = {"search": max(20, 80 * 24 // POPULATION["search"]), "condition": max(12, 22 * 16 // POPULATION["condition"])}
# the largest detuning (MHz) of the control on the D2 line, where the next excited hyperfine level lies above: {isotope: {label of the level: MHz}}
BELOW_NEXT = {"87": {1: 120.0, 2: 200.0}, "85": {1: 50.0, 2: 95.0}, "133": {1: 150.0, 2: 190.0}}
SCHEMES = {"clock 2": F.clock(2), "clock 1": F.clock(1), "stretched": F.stretched()}
CASES = [(line, name) for line in ("D2", "D1") for name in SCHEMES]
FIELD_G = 50.0                                                     # the largest field along the fiber
WIDTH = {"87": 0.04, "85": 0.12, "133": 0.12}                                 # of the first round of a search, in units of the box
# the settings from which each search begins: for 87Rb the best of searches with ten radii from several starts, for 85Rb two starts of each pair
STARTS = {"87": {"D2 clock 2": ([1.80, -1.09, 30.0, 13.0, 23.0, -5.2, -0.22, -43.0, 1.26],), "D2 clock 1": ([1.28, -1.09, 29.0, -3.3, 0.5, 8.3, -0.07, -2.6, 0.66],),
                 "D2 stretched": ([1.70, -1.22, 43.0, 27.0, -30.6, -56.0, -0.64, -17.5, 0.52],), "D1 clock 2": ([1.75, -0.91, 99.0, -14.0, 36.0, -4.9, 0.37, 28.0, 0.34], [1.785, -0.853, 69.0, -15.6, 21.5, -5.98, 0.40, 14.8, 0.11]),
                 "D1 clock 1": ([1.545, -0.94, 89.0, -18.0, 21.7, 1.0, 0.42, 5.5, 0.84],), "D1 stretched": ([1.89, -0.96, 25.0, -43.0, -50.0, -6.4, 0.03, -6.4, -0.08], [1.89, -0.97, 23.0, -44.0, 50.0, -6.9, 0.11, -7.0, -0.12])},
          "85": {"%s %s" % (line, name): ([1.7, -1.0, 80.0, 20.0, 1.0, -3.0, 0.1, -20.0, 0.7], [1.5, -1.0, 100.0, -30.0, 10.0, 5.0, 0.2, 20.0, 0.3]) if name.startswith("clock") else
                 ([1.62, -1.0, 0.0, -20.0, -27.0, -50.0, -0.2, -15.0, 0.0], [1.5, -1.0, 100.0, 0.0, 20.0, 0.0, 0.0, 20.0, 0.0]) for line, name in CASES}}
STARTS["133"] = STARTS["85"]                                        # chapter 46
CONDITIONS = {"clock": [F.Condition("colder"), F.Condition("hotter"), F.Condition(extinction_dB=20.0), F.Condition(extinction_dB=10.0)]}
CONDITIONS["stretched"] = CONDITIONS["clock"] + [F.Condition(scatter_mG=v) for v in (10.0, 20.0)]
if ISOTOPE == "85":
    CONDITIONS = {kind: [F.Condition(extinction_dB=20.0)] for kind in CONDITIONS}
COUNT, MORE = 1100, 4400                                           # the trajectories of a cloud, and those of the clouds in the light of the modulators and with finer numerics
CLOUDS = {"best": 8, 1: 4, 2: 2, 5: 2}                             # the clouds with atoms of their own for each part of a condition, by the number of its parts, and in pure light from 200/30 uK


def bounds(line, name):
    """the box of a search"""
    p = F.FreeProblem(SCHEMES[name], line)
    lower, upper = list(p.lower), list(p.upper)
    if line == "D2":
        upper[0] = np.log10(BELOW_NEXT[ISOTOPE][SCHEMES[name].excited[0]])
    lower[4], upper[4] = -FIELD_G, FIELD_G
    return lower, upper


def save(name, out):
    """writes the part of this isotope into results/NAME beside that of the other"""
    before = O.load(RESULTS, name) if os.path.exists(os.path.join(RESULTS, name)) else {}
    O.save(RESULTS, name, {**before, ISOTOPE: {**before.get(ISOTOPE, {}), **out}})


def tag(case, condition=None):
    c = "" if condition is None else "_%s_%s_%g" % (condition.start, "pure" if condition.extinction_dB is None else "%gdB" % condition.extinction_dB, condition.scatter_mG)
    return "%s_%s%s" % (ISOTOPE, case.replace(" ", "_"), c)


def found(pool, line, name, x0, condition, key, **options):
    """one search from x0 under a condition, kept in units/"""
    lower, upper = bounds(line, name)
    x0, t = np.clip(x0, lower, upper), time.time()

    def compute():
        x, n, record = F.search(SCHEMES[name], line, x0, pool, condition, lower, upper, **options)
        return dict(x=x.tolist(), n=n, evaluations=record["evaluations"])
    q = keep.unit(UNITS, key, [x0.tolist(), lower, upper, repr(condition), options, RADII], compute)
    print("%s: %.4f after %d evaluations, %.0f s" % (key, q["n"], q["evaluations"], time.time() - t), np.round(q["x"], 3).tolist(), flush=True)
    return q


def search(only=None):
    runs = {}
    with Pool(WORKERS) as pool:
        for k in (0, 1):
            for line, name in CASES:
                case = "%s %s" % (line, name)
                if (only is not None and not case.startswith(only)) or k >= len(STARTS[ISOTOPE][case]):
                    continue
                runs.setdefault(case, []).append(found(pool, line, name, STARTS[ISOTOPE][case][k], F.Condition(), "search_%s_%d" % (tag(case), k), population=POPULATION["search"], rounds=ROUNDS["search"], seed=k, width=WIDTH[ISOTOPE], patience=20, tol=5e-3))
                best = min(runs[case], key=lambda r: r["n"])
                save("searches.json", {case: dict(x=best["x"], n=best["n"], starts=[r["n"] for r in runs[case]])})


def kinds():
    """{line: {kind: the case of the lowest estimate}} of the clock pair, whose two excited levels compete, and of the stretched pair, for the pairs that the stage search holds"""
    q, best = O.load(RESULTS, "searches.json")[ISOTOPE], {}
    for case in sorted(q, key=lambda c: -q[c]["n"]):
        line, name = case.split(" ", 1)
        best.setdefault(line, {})[name.split()[0]] = case
    return {line: {kind: best[line][kind] for kind in ("clock", "stretched") if kind in best[line]} for line in ("D1", "D2") if line in best}


def conditions(only=None):
    q = O.load(RESULTS, "searches.json")[ISOTOPE]
    with Pool(WORKERS) as pool:
        for line, best in kinds().items():
            for kind, case in best.items():
                if only is not None and not case.startswith(only):
                    continue
                rows = [dict(start="default", extinction_dB=None, scatter_mG=0.0, x=q[case]["x"], n=q[case]["n"])]
                for c in CONDITIONS[kind]:
                    r = found(pool, line, case.split(" ", 1)[1], q[case]["x"], c, "condition_%s" % tag(case, c), population=POPULATION["condition"], rounds=ROUNDS["condition"], width=0.06, patience=10, tol=0.01)
                    rows.append(dict(start=c.start, extinction_dB=c.extinction_dB, scatter_mG=c.scatter_mG, x=r["x"], n=r["n"]))
                    save("conditions.json", {case: rows})


# further starts of the second searches of a pair: two for light of 10 dB, at the bound of the field and with the repumper far from its transition, and two for pure light
FAR = {"87": {"D2 stretched": [[1.71, -1.31, 14.0, -28.9, -50.0, -2.6, -0.51, -141.0, -0.18], [1.68, -1.07, 72.0, 11.0, -50.0, -8.5, -0.20, -82.0, -0.14],
                               [1.71, -1.21, 31.44, 20.87, -29.9, -53.98, -0.66, -12.86, 0.4], [1.52, -0.83, 97.55, 44.5, -22.37, -57.37, -0.25, -5.11, 0.55]]}}


def again(only=None):
    """the second searches of core.free.again for the rows of the stage conditions"""
    q = O.load(RESULTS, "conditions.json")[ISOTOPE]
    with Pool(WORKERS) as pool:
        for case, rows in q.items():
            line, name = case.split(" ", 1)
            if only is None or case.startswith(only):
                print(case, flush=True)
                F.again(pool, SCHEMES[name], line, rows, *bounds(line, name), lambda key, inputs, compute: keep.unit(UNITS, "%s_%s" % (tag(case), key), inputs + [RADII], compute), FAR.get(ISOTOPE, {}).get(case, []))
                save("conditions.json", {case: rows})


POLISH_ROUNDS, POLISH_COUNT, POLISH_CLOUDS = 5, 550, 2             # the rounds, the trajectories of a cloud and the clouds of each setting


def _polished(job):
    """ln <n> of one moving cloud of POLISH_COUNT trajectories, with the same atoms and random numbers for every setting"""
    scheme, line, x, k = job
    try:
        return float(np.log(F.cloud((scheme, line, F.Condition(), F.Condition().parts()[0], x, POLISH_COUNT, "polish %d" % k, EN.FAST_TENSOR))["n_window"]))
    except (ValueError, np.linalg.LinAlgError):
        return np.nan


def polish(only):
    """rounds of steps in every setting and of two joint steps to the lowest points of the parabolas through them. The steps halve when no point lies lower by 2 percent"""
    line, name = only.split(" ", 1)
    x, (lower, upper) = np.array(O.load(RESULTS, "conditions.json")[ISOTOPE][only][0]["x"], float), (np.array(b, float) for b in bounds(line, name))
    step, path = np.array(F.FreeProblem(SCHEMES[name], line).steps, float), []
    with Pool(WORKERS) as pool:
        def values(points, key):
            points = [np.clip(p, lower, upper).tolist() for p in points]
            v = keep.unit(UNITS, "polish_%s_%s" % (tag(only), key), [points, POLISH_COUNT, POLISH_CLOUDS], lambda: pool.map(_polished, [(SCHEMES[name], line, p, k) for p in points for k in range(POLISH_CLOUDS)], chunksize=1))
            return points, np.reshape(np.array(v, float), (len(points), POLISH_CLOUDS)).mean(axis=1)
        for k in range(POLISH_ROUNDS):
            points, v = values([x] + [x + s * step * e for e in np.eye(len(x)) for s in (-1, 1)], "%d_a" % k)
            v, d = np.where(np.isfinite(v), v, 3.0), np.zeros(len(x))
            for i in range(len(x)):
                a, b, c = v[1 + 2 * i], v[0], v[2 + 2 * i]
                bend = a + c - 2 * b
                d[i] = np.clip(0.5 * (a - c) / bend, -1.5, 1.5) if bend > 0 else (1.5 if c < a else -1.5)
            more, w = values([x + f * d * step for f in (1.0, 0.7, 0.4)], "%d_b" % k)
            points, v = points + more, np.concatenate([v, np.where(np.isfinite(w), w, 3.0)])
            best = int(np.argmin(v))
            path.append(dict(x=points[best], n=float(np.exp(v[best])), start=float(np.exp(v[0])), steps=step.tolist()))
            print(only, "round %d: %.4f from %.4f" % (k, path[-1]["n"], path[-1]["start"]), np.round(points[best], 3).tolist(), flush=True)
            if v[best] > v[0] - 0.02:
                step = 0.5 * step
            x = np.array(points[best])
        jobs = [(SCHEMES[name], line, F.Condition(), F.Condition().parts()[0], x.tolist(), COUNT, "free tones" + " %d" % s * (s > 0), EN.FAST_TENSOR) for s in range(CLOUDS["best"])]
        got = pool.map(F.cloud, jobs, chunksize=1)
    row = dict(start="default", extinction_dB=None, scatter_mG=0.0, x=x.tolist(), **F.mean_cloud(F.Condition().parts(), [got]))
    print(only, "%.4f +- %.4f after the search with clouds" % (row["n_window"], row["sem_window"]), flush=True)
    save("polished.json", {only: dict(path=path, cloud=row)})


def clouds(only=None):
    """the clouds of every row of the last stage: several with atoms of their own for each part of a condition, whose spread gives the error"""
    rows = [(case, k, r) for case, q in O.load(RESULTS, "conditions.json")[ISOTOPE].items() if only is None or case.startswith(only) for k, r in enumerate(q)]
    jobs, owner = [], []
    for case, k, r in rows:
        line, name = case.split(" ", 1)
        c = F.Condition(r["start"], r["extinction_dB"], r["scatter_mG"])
        for i, part in enumerate(c.parts()):
            for s in range(CLOUDS["best" if c == F.Condition() else len(c.parts())]):
                jobs.append((SCHEMES[name], line, c, part, r["x"], COUNT, "free tones" + " %d" % s * (s > 0), EN.FAST_TENSOR))
                owner.append((case, k, i, c, s))
    with Pool(WORKERS) as pool:
        got = [pool.apply_async(_cloud, (("cloud_%s_%d" % (tag(case, c), i) + "_%d" % s * (s > 0), job),)) for job, (case, k, i, c, s) in zip(jobs, owner)]
        got = [g.get() for g in got]
    out, of = {}, lambda r: F.Condition(r["start"], r["extinction_dB"], r["scatter_mG"]).parts()
    clouds_of = lambda case, k, r: [[g for g, o in zip(got, owner) if o[:3] == (case, k, i)] for i in range(len(of(r)))]
    for case, k, r in rows:
        parts, mine = of(r), clouds_of(case, k, r)
        same = [(of(b), clouds_of(a, j, b)) for a, j, b in rows if len(of(b)) == len(parts) and (a == case or len(parts) > 1)]          # the conditions with as many parts, for the spread of their samples:
                                                                   # those of the pair in a steady field, and those of every pair in impure light or in a field that scatters
        out.setdefault(case, []).append(dict(r, estimate=r["n"], **F.mean_cloud(parts, mine, F.alike(same))))
        m = out[case][-1]
        print("%sRb %s, %s, %s dB, %g mG: %.4f +- %.4f (estimate %.4f), lost %.3f" % (ISOTOPE, case, r["start"], r["extinction_dB"], r["scatter_mG"], m["n_window"], m["sem_window"], r["n"], m["lost_10ms"]), flush=True)
    save("clouds.json", out)


def _cloud(args):
    key, job = args
    return keep.unit(UNITS, key, [list(job[4]), job[3], job[5], job[7]], lambda: F.cloud(job))


def searched_design():
    """(problem, settings) of the light of the EOM with every setting searched again, the shift of its acousto-optic modulator included (chapter 28)"""
    from core import optima as OP
    return OP.point("D2 clock, EOM", O.load(os.path.join(os.path.dirname(HERE), "28_lattice_map", "results"), "optima.json")["rows"]["D2 clock, EOM|1064|0.5"]["y"])


def modulators(searched=False):
    """the coordinates of core.free for the tones that matter of the design of chapter 13, whose light comes from one laser with its modulators, or of this light searched again: the control, the probe, the pump
    and the returned carrier, which empties F = 2"""
    p, x = searched_design() if searched else (CL.problem("D2 tone"), CL.design("D2 tone"))
    s = p.settings(x)
    tones = {q.name: q for q in s.tones(p.model_at(s.B_G))[0]}
    free = F.FreeProblem(F.clock(2), "D2")
    model = free.model_at(s.B_G)
    S, (pump, back) = model.S, free.scheme.pumps
    D = tones["control"].f_MHz - S.frequency(free.scheme.control, free.scheme.excited, 0.0)
    a = [abs(S.a(q, g, free.scheme.excited)) * tones[n].rabi0_MHz for q, g, n in ((-1, free.scheme.control, "control"), (1, free.scheme.probe, "probe"))]
    y = [np.log10(D), np.log10(a[1] / a[0]), a[0] ** 2 / (4 * D) * 1e3 - F.OMEGA_Z_KHZ, 0.0, s.B_G]
    for q, n in ((pump, "dark-state pump"), (back, "F = 2 repumper")):
        y += [tones[n].f_MHz - S.frequency(q.ground, q.excited, 0.0), np.log10(tones[n].rabi0_MHz)]
    for _ in range(3):                                             # the two-photon detuning that puts the probe at its frequency
        y[3] += 1e3 * (tones["probe"].f_MHz - free.settings(y).fixed[1].f_MHz)
    return y


FREED = [("tones of the modulators", ()), ("the pump and the repumper", (5, 6, 7, 8)), ("the probe, the control and the field", tuple(range(9)))]


MAIN = ("control", "probe", "dark-state pump", "F = 2 repumper")
LINES = ("every line", "every line but the F = 1 repumper", "four tones")          # of the light of the modulators that a cloud holds


def _modulated(job):
    """a cloud of the design of chapter 13, or of its light searched again, with these lines of the modulators, on the atoms of this chapter. Its number gives it atoms and random numbers of its own"""
    from dataclasses import replace
    from core.lattices import Serial
    which, searched, k = job
    base, x = searched_design() if searched else (None, CL.design("D2 tone"))
    kept = {"every line": lambda t: True, "every line but the F = 1 repumper": lambda t: t.name != "F = 1 repumper", "four tones": lambda t: t.name in MAIN}[which]

    def compute():
        p = CL.altered("D2 tone", lambda t: t if kept(t) else replace(t, rabi0_MHz=0.0), [float(LINES.index(which))], x if searched else None, base)
        s = EN.evaluate(p, [x], COUNT, "free tones" + " %d" % k * (k > 0), Serial(), state=(1, -1), numerics=dict(EN.FAST_TENSOR, batch=10 * COUNT))[0]
        return {q: s[q] for q in ("n_window", "lost_10ms", "photons")}
    return keep.unit(UNITS, ("searched_" if searched else "") + "lines_%d_%d" % (LINES.index(which), k), [x.tolist(), which, COUNT], compute)


def freedoms(searched=False):
    """each step frees more coordinates and searches them again, the others held where the modulators put them, in the design of chapter 13 or with its light searched again. Then several clouds of each step"""
    y, (lower, upper), rows, head = modulators(searched), bounds("D2", "clock 2"), [], "searched_" if searched else ""
    with Pool(WORKERS) as pool:
        x = np.array(y)
        rows.append(dict(name=FREED[0][0], x=y, n=float(F.estimates(pool, SCHEMES["clock 2"], "D2", F.Condition(), [y])[0])))
        for name, free in FREED[1:]:
            lo, up = (np.where(np.isin(np.arange(len(x)), free), b, x + s * 1e-9) for b, s in ((lower, -1), (upper, 1)))

            def compute():
                q, n, record = F.search(SCHEMES["clock 2"], "D2", np.clip(x, lo, up), pool, F.Condition(), list(lo), list(up), population=16, rounds=30, width=0.08, patience=10, tol=0.01)
                return dict(x=q.tolist(), n=n)
            r = keep.unit(UNITS, head + "freed_%d" % len(rows), [x.tolist(), list(free), RADII], compute)
            if len(free) == len(x):                                # every setting is free: the best start of the stage search
                r = min(r, O.load(RESULTS, "searches.json")["87"]["D2 clock 2"], key=lambda q: q["n"])
                r = dict(x=r["x"], n=r["n"])
            x = np.array(r["x"])
            rows.append(dict(name=name, **r))
            print("%s: %.4f" % (name, r["n"]), np.round(r["x"], 3).tolist(), flush=True)
        part, seeds = F.Condition().parts()[0], range(CLOUDS[1])
        jobs = [(head + "freed_cloud_%d" % i + "_%d" % s * (s > 0), (SCHEMES["clock 2"], "D2", F.Condition(), part, r["x"], COUNT, "free tones" + " %d" % s * (s > 0), EN.FAST_TENSOR)) for i, r in enumerate(rows) for s in seeds]
        each = CLOUDS["best"]
        light, got = pool.map_async(_modulated, [(n, searched, k) for n in LINES for k in range(each)], chunksize=1), pool.map(_cloud, jobs, chunksize=1)
        for i, r in enumerate(rows):
            c = F.mean_cloud([part], [got[i * len(seeds):(i + 1) * len(seeds)]])
            r.update({k: c[k] for k in ("n_window", "sem_window", "lost_10ms", "photons")})
        lines = []
        for i, name in enumerate(LINES):
            c = light.get()[i * each:(i + 1) * each]
            n = np.array([q["n_window"] for q in c])
            lines.append(dict(name=name, n_window=float(n.mean()), sem_window=float(n.std(ddof=1) / np.sqrt(each)), clouds=n.tolist(), **{q: float(np.mean([s[q] for s in c])) for q in ("lost_10ms", "photons")}))
    O.save(RESULTS, "steps.json" if searched else "freedoms.json", dict(rows=rows, lines=lines))
    print([(r["name"], round(r["n_window"], 4)) for r in lines], flush=True)
    print([(r["name"], round(r["n"], 4), round(r["n_window"], 4)) for r in rows], flush=True)


FACTORS, STRONGER = (0.5, 0.5946, 0.7071, 0.8409, 0.9, 0.95, 1.0, 1.05, 1.1, 1.1892, 1.4142, 1.6818, 2.0), (0.8, 1.2)
SMALLER, SHIFTING = (0.9, 0.95, 1.05, 1.1), ("control", "F = 2 repumper")            # smaller changes for the two tones that shift the two-photon resonance
EVERY = "every tone"                                               # all the powers together, as when that of the laser drifts
DETUNED_kHz = (-40.0, -20.0, -10.0, -5.0, 0.0, 5.0, 10.0, 20.0, 40.0)      # errors of the two-photon detuning


def _powered(job):
    scheme, line, x, changes = job
    from core.level_rates import Estimate
    try:
        return float(Estimate(F.FreeProblem(scheme, line, **changes), x).mean())
    except (ValueError, np.linalg.LinAlgError):
        return np.nan


def _powered_cloud(job):
    """one cloud with the power of one tone, or of all of them, changed by a factor. seed gives it atoms of its own"""
    from core.lattices import Serial
    scheme, line, x, name, factor, seed = job

    def compute():
        p = F.FreeProblem(scheme, line, powers=dict.fromkeys(MAIN, factor) if name == EVERY else {name: factor})
        s = EN.evaluate(p, [x], COUNT, "free tones" + " %d" % seed * (seed > 0), Serial(), state=scheme.probe, numerics=dict(EN.FAST_TENSOR, batch=10 * COUNT))[0]
        return {k: s[k] for k in ("n_window", "sem_window", "lost_10ms")}
    return keep.unit(UNITS, "powers_%s_%s_%s_%s_%g_%d" % (ISOTOPE, line, "_".join(map(str, scheme.probe + scheme.excited)), name.replace(" ", ""), factor, seed), [list(map(float, x)), COUNT], compute)


def powers(other=False):
    """the best clock pair and the stretched pair of the D2 line, or with other the clock pair through the other excited level, whose clouds without an error the stage computes as well"""
    out, q, best = {}, O.load(RESULTS, "searches.json")[ISOTOPE], kinds()["D2"].values()
    with Pool(WORKERS) as pool:
        for case in [c for c in q if c.startswith("D2 clock") and c not in best] if other else best:
            line, name = case.split(" ", 1)
            scheme, x = SCHEMES[name], q[case]["x"]
            names = [n.name for n in F.FreeProblem(scheme, line).settings(x).fixed] + [EVERY]
            curve = pool.map(_powered, [(scheme, line, x, dict(powers=dict.fromkeys(MAIN, f) if n == EVERY else {n: f})) for n in names for f in FACTORS] + [(scheme, line, x, dict(shifts_kHz={"probe": v})) for v in DETUNED_kHz], chunksize=1)
            moved = [(n, f) for n in names for f in (SMALLER if n in SHIFTING else ()) + STRONGER]
            got = pool.map(_powered_cloud, [(scheme, line, x, n, f, s) for n, f in moved for s in range(CLOUDS[1])], chunksize=1)
            rows = []
            for k, (n, f) in enumerate(moved):
                c = got[k * CLOUDS[1]:(k + 1) * CLOUDS[1]]
                v = [r["n_window"] for r in c]
                rows.append(dict(tone=n, factor=f, n_window=float(np.mean(v)), sem_window=float(np.std(v, ddof=1) / np.sqrt(len(v))), lost_10ms=float(np.mean([r["lost_10ms"] for r in c]))))
                print(case, n, "x %.2f: %.4f +- %.4f" % (f, rows[-1]["n_window"], rows[-1]["sem_window"]), flush=True)
            out[case] = dict(factors=FACTORS, estimate={n: curve[i * len(FACTORS):(i + 1) * len(FACTORS)] for i, n in enumerate(names)}, detuned_kHz=DETUNED_kHz, detuned=curve[-len(DETUNED_kHz):], clouds=rows)
            if other:
                parts = F.Condition().parts()
                got = pool.map(_cloud, [("cloud_%s_0" % tag(case, F.Condition()) + "_%d" % s * (s > 0), (scheme, line, F.Condition(), parts[0], x, COUNT, "free tones" + " %d" % s * (s > 0), EN.FAST_TENSOR)) for s in range(CLOUDS["best"])], chunksize=1)
                out[case].update(x=x, n=q[case]["n"], cloud=F.mean_cloud(parts, [got]))
                print(case, "%.4f +- %.4f (estimate %.4f)" % (out[case]["cloud"]["n_window"], out[case]["cloud"]["sem_window"], q[case]["n"]), flush=True)
    O.save(RESULTS, "other.json" if other else "powers.json", out)


AGAIN, STEP_kHz = (0.6, 0.8, 0.9, 1.0, 1.1, 1.2, 1.5), 12.0        # powers of the control and of the repumper, whose light shift moves the two-photon resonance


def _set_again(job):
    """the estimate with one power changed and the probe set to the frequency that is best there: (its shift in kHz, <n>)"""
    from scipy.optimize import minimize_scalar
    scheme, line, x, tone, factor = job
    n = lambda d: _powered((scheme, line, x, dict(powers={tone: factor}, shifts_kHz={"probe": float(d)})))
    d0 = min(np.arange(-7, 8) * STEP_kHz, key=n)
    r = minimize_scalar(n, bounds=(d0 - STEP_kHz, d0 + STEP_kHz), method="bounded", options=dict(xatol=1.5))
    return float(r.x), float(r.fun)


def retuned():
    q, out = O.load(RESULTS, "searches.json")[ISOTOPE], {}
    jobs = [(case, tone, f) for case in kinds()["D2"].values() for tone in ("control", "F = 2 repumper") for f in AGAIN]
    with Pool(WORKERS) as pool:
        got = pool.map(_set_again, [(SCHEMES[c.split(" ", 1)[1]], "D2", q[c]["x"], tone, f) for c, tone, f in jobs], chunksize=1)
    for (case, tone, f), (d, n) in zip(jobs, got):
        out.setdefault(case, {}).setdefault(tone, []).append(dict(factor=f, shift_kHz=d, n=n))
        print(case, tone, "x %.1f: %.4f with the probe moved by %+.0f kHz" % (f, n, d), flush=True)
    O.save(RESULTS, "retuned.json", out)


def robust():
    """the clock pair of the D2 line searched again for the mean of the estimate over errors of 5 percent of the control and of the repumper"""
    from core.search import evolution
    case = kinds()["D2"]["clock"]
    line, name = case.split(" ", 1)
    scheme, x0, (lower, upper) = SCHEMES[name], O.load(RESULTS, "searches.json")[ISOTOPE][case]["x"], bounds(line, name)
    wrong = [{}] + [{n: f} for n in SHIFTING for f in (0.95, 1.05)]
    with Pool(WORKERS) as pool:
        def values(X):
            v = pool.map(_powered, [(scheme, line, list(map(float, x)), dict(powers=w)) for x in X for w in wrong], chunksize=1)
            return np.log(np.reshape(v, (len(X), len(wrong))).mean(axis=1))

        def compute():
            x, v, record = evolution(values, np.clip(x0, lower, upper), lower, upper, population=28, rounds=60, seed=0, width=0.06, patience=15, tol=5e-3)
            return dict(x=x.tolist(), mean=float(np.exp(v)), evaluations=record["evaluations"])
        r = keep.unit(UNITS, "robust_%s" % tag(case), [x0, lower, upper, wrong, RADII], compute)
        before = float(np.exp(values([x0])[0]))
    print("mean over the errors %.4f (%.4f at the settings of the stage search)" % (r["mean"], before), np.round(r["x"], 3).tolist(), flush=True)
    O.save(RESULTS, "robust.json", dict(x=r["x"], mean=r["mean"], before=before))


HALF, STRONG = 0.5, {"clock": 3.0, "stretched": 10.0}               # the power of the pump on F = 1 over that of the settings, when a cloud absorbs half of it and for a cloud of more atoms


def atoms():
    from core import aom, constants as C
    from core.level_rates import Estimate
    out, clouds_, name = {}, O.load(RESULTS, "clouds.json")["87"], "dark-state pump"
    for case, rows in O.load(RESULTS, "conditions.json")["87"].items():
        line, which = case.split(" ", 1)
        if line != "D2":
            continue
        x, scheme = rows[0]["x"], SCHEMES[which]
        pump = next(t for t in F.FreeProblem(scheme, line).settings(x).fixed if t.name == name)
        photons = 0.01 * aom.power_W(line, pump.rabi0_MHz) / (2 * np.pi * C.HBAR * C.D2["f_Hz"])
        n = {f: Estimate(F.FreeProblem(scheme, line, powers={name: f}), x).mean() for f in (HALF, 1.0, STRONG[which.split()[0]])}
        out[case] = dict(photons=photons, scattered=clouds_[case][0]["photons"], factors=list(n), n=list(n.values()))
        print(case, "%.2g photons of the pump in 10 ms, %.0f scattered by each atom," % (photons, out[case]["scattered"]), {f: round(v, 5) for f, v in n.items()}, flush=True)
    O.save(RESULTS, "atoms.json", out)


def across():
    """the rate of n = 1 -> 0 per atom in the dark state, the rate of n = 0 -> 1, the share of the atoms outside the dark state and the time that a cooling photon costs, against the distance from the axis"""
    from core.level_rates import Estimate
    q, out = O.load(RESULTS, "searches.json")[ISOTOPE], {}
    cases = {"modulators": (SCHEMES["clock 2"], "D2", modulators()), "modulators, searched": (SCHEMES["clock 2"], "D2", modulators(True)), "free, clock pair": (SCHEMES["clock 2"], "D2", q["D2 clock 2"]["x"]), "free, stretched pair": (SCHEMES["stretched"], "D2", q["D2 stretched"]["x"])}
    for name, (scheme, line, x) in cases.items():
        e = Estimate(F.FreeProblem(scheme, line), x, count=24)
        used = e.share.sum(0) > 0
        out[name] = dict(r_um=e.radii[used].tolist(), cooling=(1e3 * e.down[used, 0]).tolist(), heating=(1e3 * e.up[used, 0]).tolist(), outside=e.after[used, 2].tolist(), back_us=e.after[used, 1].tolist(),
                         visited=(e.weights @ e.share)[used].tolist(), n=e.mean())
        print(name, "%.4f" % e.mean(), flush=True)
    O.save(RESULTS, "across.json", out)


FINER = dict(EN.FAST_TENSOR, nodes=64, levels=20, step_us=1.0)


def numerics():
    """the two clouds of the D2 line in pure light with finer numerics, beside those of the stage clouds"""
    q, base, rows, part = O.load(RESULTS, "searches.json")[ISOTOPE], O.load(RESULTS, "clouds.json")[ISOTOPE], [], F.Condition().parts()[0]
    cases = list(kinds()["D2"].values())
    with Pool(min(WORKERS, len(cases))) as pool:
        got = pool.map(_cloud, [("numerics_%s_1" % tag(case), (SCHEMES[case.split(" ", 1)[1]], "D2", F.Condition(), part, q[case]["x"], MORE, "free tones", FINER)) for case in cases], chunksize=1)
    for case, c in zip(cases, got):
        for finer, r in ((False, base[case][0]), (True, c)):
            rows.append(dict(case=tag(case), finer=finer, **{k: r[k] for k in ("n_window", "sem_window", "lost_10ms")}))
            print(rows[-1], flush=True)
    O.save(RESULTS, "numerics.json", dict(rows=rows, finer=FINER))


def _hot_cloud(args):
    """a cloud of the stretched pair of the D2 line from 400/60 uK with this number of axial levels: its <n>, and the share of the atoms in each level after 10 ms"""
    key, (x, count, k, levels) = args

    def compute():
        s = EN.evaluate(F.problem(F.stretched(), "D2"), [x], count, "free tones" + " %d" % k * (k > 0), Serial(), state=F.stretched().probe, start="hotter", numerics=dict(EN.FAST_TENSOR, levels=levels, batch=10 * count))[0]
        return dict({n: s[n] for n in ("n_window", "lost_10ms", "P0")}, level=np.sum([np.sum(q, axis=0) for q in s["joint"].values()], axis=0).tolist())
    return keep.unit(UNITS, key, [list(x), count, k, levels], compute)


def levels():
    """the hottest cloud with 16 and with 24 axial levels: eight clouds with atoms of their own for each"""
    x, out = next(r["x"] for r in O.load(RESULTS, "clouds.json")["87"]["D2 stretched"] if (r["start"], r["extinction_dB"], r["scatter_mG"]) == ("hotter", None, 0.0)), {}
    with Pool(WORKERS) as pool:
        for n in (24, 16):
            got = pool.map(_hot_cloud, [("levels_%d_%d" % (n, k), (x, COUNT, k, n)) for k in range(8)], chunksize=1)
            w, p = np.array([c["n_window"] for c in got]), np.mean([c["level"] for c in got], axis=0)
            out[str(n)] = dict(n_window=float(w.mean()), sem_window=float(w.std(ddof=1) / np.sqrt(len(w))), clouds=w.tolist(), P0=float(np.mean([c["P0"] for c in got])), above_7=float(p[8:].sum()), part_above_7=float(p[8:] @ np.arange(8, n) / (p @ np.arange(n))))
            print("%d levels: %.4f +- %.4f, the share in the ground level %.4f, above level 7 %.5f with %.0f percent of <n>" % (n, w.mean(), out[str(n)]["sem_window"], out[str(n)]["P0"], out[str(n)]["above_7"], 100 * out[str(n)]["part_above_7"]), np.round(w, 4).tolist(), flush=True)
    O.save(RESULTS, "levels.json", out)


def revalue():
    """the estimates of all stored settings with the rates of core.level_rates as they are now. The settings themselves come from searches with an earlier rule for the return to the dark state"""
    with Pool(WORKERS) as pool:
        for name in ("searches.json", "conditions.json", "clouds.json"):
            q = O.load(RESULTS, name)
            for case, rows in q[ISOTOPE].items():
                line, scheme = case.split(" ", 1)
                rows = [rows] if isinstance(rows, dict) else rows
                old = [r.get("estimate", r["n"]) for r in rows]
                for r, n in zip(rows, F.revalued(pool, SCHEMES[scheme], line, rows)):
                    r.update({k: n for k in ("n", "estimate") if k in r})
                print(name, case, "from", np.round(old, 4).tolist(), "to", np.round([r["n"] for r in rows], 4).tolist(), flush=True)
            O.save(RESULTS, name, q)


def headline():
    """the clock pair with independent tones, from the common search of chapter 14, for the map of the chapters"""
    q = next(r for r in O.load(os.path.join(os.path.dirname(HERE), "14_polarization", "results"), "equal.json")["rows"] if (r["name"], r["extinction_dB"]) == ("D2 clock, AOMs", None))
    O.save(RESULTS, "headline.json", dict(n_window=q["n_window"], sem=q["sem_window"], P0_10ms=q["P0"], start="default", what="D2 line, clock pair with free tones, <n> from 7 to 10 ms"))


STAGES = dict(search=search, conditions=conditions, again=again, clouds=clouds, polish=polish, freedoms=freedoms, steps=lambda: freedoms(True), powers=powers, other=lambda: powers(True), retuned=retuned, robust=robust, atoms=atoms, across=across, numerics=numerics, levels=levels, revalue=revalue, headline=headline)
BOTH = ("search", "conditions", "again", "clouds")                          # the stages that run for both isotopes
INNER = ("polish",)                                                # needs the name of a pair, and is left out of the run of every stage

if __name__ == "__main__":
    if len(sys.argv) == 1:                                         # both isotopes, each in processes of its own
        for isotope in ("87", "85"):
            subprocess.run([sys.executable, os.path.abspath(__file__), *([s for s in STAGES if s not in INNER] if isotope == "87" else BOTH)], env=dict(os.environ, RUN_ISOTOPE=isotope), check=True)
    for name in sys.argv[1:]:
        print(name, ISOTOPE, flush=True)
        name, _, arg = name.partition(":")
        STAGES[name](*([arg.replace("_", " ")] if arg else []))
