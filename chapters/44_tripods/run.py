"""The computations of chapter 44: a second control beside the first one, and a second probe, on the clock pair. Each stage writes files in results/, which plots.py and checks.py read:

    python run.py theory     results/theory.json   the closed forms of the narrow resonances of a tripod against its spectrum and its density matrix, and the stationary <n> of a four-level atom with one control and with two
    python run.py share      results/share.json    <n> of an atom at rest against the share of the light shift that the second control gives, with a dark point on the blue sideband: the four-level atom, and 87Rb on the D1 line
    python run.py paths      results/paths.json    the same atom of 87Rb with single paths of the light switched off
    python run.py rest       results/rest.json     <n> of 87Rb at rest on the axis against the detuning, with one control, with a second one from either ground level and with a second probe, every other setting searched
    python run.py moving     results/moving.json   the same for the moving cloud
    python run.py follow_rest, follow_moving       the same files, with the searches started again from their neighbors and from the other kinds where these lie lower
    python run.py wide       results/wide.json     the lowest estimate of the moving cloud for each kind with the detuning free as well, from a search over the whole box
    python run.py clouds     results/clouds.json   the moving clouds with their whole wave functions at the settings of the stage wide
    python run.py hot        results/hot.json      the clouds of the D1 line with a second control and with a second probe, with every axial level of the start, and again in light searched for them where these atoms raise <n> by more than a tenth
    python run.py across     results/across.json   the rate of cooling at every distance from the axis, for the axial frequency there and for any other one
    python run.py field      results/field.json    the estimate against a steady error of the field, at the settings of the stage wide and of chapter 34, and against the frequency and the light shift of the second control
    python run.py several    results/several.json  the lowest estimates with several further tones at once, from the best known settings and from random ones
    python run.py headline   results/headline.json <n> of the moving clouds with a second control on the D1 line, for the overview of the chapters

RUN_WORKERS sets the number of processes (default 8). Every search is stored in units/ when it ends."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, ROOT)
import numpy as np                                                 # noqa: E402
from core import d1, free as F, keep, optimize as O, trap, tripod as T          # noqa: E402
from core.level_rates import Estimate                              # noqa: E402
from core.search import descent, evolution                         # noqa: E402

RESULTS, UNITS, WORKERS = os.path.join(HERE, "results"), os.path.join(HERE, "units"), int(os.environ.get("RUN_WORKERS", "8"))
KINDS = {"one": F.clock(2), "upper": F.clock(2, ("upper",)), "lower": F.clock(2, ("lower",)), "probes": F.clock(2, second=True)}
CASES = {"one": "F'2 one", "upper": "F'2 upper", "lower": "F'2 lower", "probes": "F'2 second"}          # their names in chapter 34
REST_MHZ, MOVING_MHZ = (10.0, 20.0, 40.0, 80.0, 160.0, 320.0), (20.0, 30.0, 40.0, 60.0, 80.0, 120.0, 160.0)
SHARES, SHARE_MHZ = (0.0, 0.03, 0.08, 0.15, 0.25, 0.4, 0.6, 0.8), (40.0, 80.0)
OFF = {"every path": (), "without |2,+1> to |2',+2>": (((2, 1), (2, 2)),)}          # of the stage paths: the second control is sigma+ light on F = 2 and also drives a sublevel of the dark state


def found(case):
    return O.load(os.path.join(ROOT, "chapters", "34_cooling_channels", "results"), "searches.json")["87"].get(case)


def mean(problem, x, rest):
    """the logarithm of the estimate of <n>, infinite where the model refuses the settings"""
    try:
        return float(np.log(Estimate(problem, x, rest_um=0.0 if rest else None).mean()))
    except (ValueError, FloatingPointError, StopIteration, np.linalg.LinAlgError):
        return np.inf


def lowest(problem, starts, lower, upper, rest, rounds=40):
    """(settings, estimate) that core.search.descent finds from the starts"""
    best = None
    for x in starts:
        y, v, _ = descent(lambda points: np.array([mean(problem, q, rest) for q in points]), np.clip(x, lower, upper), lower, upper, problem.steps, rounds=rounds)
        if np.isfinite(v) and (best is None or v < best[1]):
            best = ([float(q) for q in y], float(v))
    return best[0], float(np.exp(best[1]))


def at_detuning(problem, MHz):
    """the bounds of the settings with the detuning of the pair held"""
    lower, upper = np.array(problem.lower, float), np.array(problem.upper, float)
    lower[0], upper[0] = np.log10(MHz) - 1e-9, np.log10(MHz) + 1e-9
    return lower, upper


# the closed forms --------------------------------------------------------------------------------------------------------------------------------------
def theory():
    out, axial = [], 1e-3 * trap.axial_frequency_kHz()
    for name, s, d2, d3 in (("dark point on the blue sideband", -axial, 0.75 * axial, 0.5 * axial), ("a resonance on each of two sidebands", 0.24, 0.20, 0.05), ("two resonances of unequal widths", 0.15, 0.25, 0.08)):
        x, w = T.resonances(60.0, d2, d3, s)
        grid = np.linspace(-0.8, 0.8, 320001)
        W = T.excitation(grid, 60.0, T.rabi(60.0, d2), T.rabi(60.0, d3), s)
        peaks = [i for i in range(1, len(grid) - 1) if W[i] > W[i - 1] and W[i] >= W[i + 1] and W[i] > 0.05]
        half = [(grid[i + int(np.argmax(W[i:] < W[i] / 2))] - grid[i - int(np.argmax(W[i::-1] < W[i] / 2))]) for i in peaks]
        ratio, share = 0.002, (0.4, 0.3, 0.3)                      # an atom that decays to |2> or |3> returns to |e> until it falls into |1>: 1 / 0.4 excitations for each one from |1>
        whole = [T.stationary(60.0, d2, d3, s, x=v, eta=0.0, ratio=ratio, share=share) for v in x]
        closed = [(ratio * T.rabi(60.0, d2) / 2) ** 2 / abs(T.amplitude(v, 60.0, T.rabi(60.0, d2), T.rabi(60.0, d3), s)) ** 2 for v in x]
        out.append(dict(name=name, s_kHz=1e3 * s, d2_kHz=1e3 * d2, d3_kHz=1e3 * d3, closed_kHz=(1e3 * x).tolist(), width_kHz=(1e3 * T.GAMMA * w).tolist(), peak_kHz=(1e3 * grid[peaks]).tolist(), half_kHz=(1e3 * np.array(half)).tolist(),
                        density=[share[0] * q["excited"] / q["ground"][0] / c for q, c in zip(whole, closed)]))
        print(name, {k: np.round(v, 2).tolist() for k, v in out[-1].items() if isinstance(v, list)}, flush=True)
    rows = [dict(MHz=m, part=g, n=T.cancelled(m, g, axial=axial), limit=(T.GAMMA / 4 / m) ** 2) for m in (10.0, 20.0, 40.0, 80.0, 160.0) for g in (0.0, 0.5)]
    print([("%g MHz, %g: %.2e" % (r["MHz"], r["part"], r["n"])) for r in rows], flush=True)
    O.save(RESULTS, "theory.json", dict(closed=out, four=rows))


# one atom at rest -------------------------------------------------------------------------------------------------------------------------------------
def held_on(MHz, part, off=()):
    """(settings, <n>) of 87Rb at rest on the D1 line when the second control gives the share part of the light shift and its dark point stays within 80 kHz of the blue sideband"""
    d1.COUPLINGS_OFF = off
    kind, wz = "upper" if part else "one", trap.axial_frequency_kHz()
    p, q = F.FreeProblem(KINDS[kind], "D1"), found("D1 F'2 one")["x"]
    x = np.array([np.log10(MHz), -1.25, -part * wz, 0.0] + list(q[4:9]) + ([2 * part * wz, -wz] if part else []))
    lower, upper = at_detuning(p, MHz)
    if part:
        lower[2], upper[2], lower[-2], upper[-2], lower[-1], upper[-1] = x[2] - 60.0, x[2] + 120.0, 0.8 * x[-2], 1.2 * x[-2], -wz - 80.0, -wz + 80.0
    return lowest(p, [np.concatenate([x[:3], [first], x[4:]]) for first in (0.0, -40.0, 40.0)], lower, upper, True)


def _share(job):
    MHz, part = job
    x, n = keep.unit(UNITS, "share_%g_%g" % job, [], lambda: held_on(MHz, part))
    return dict(MHz=MHz, share=part, four=T.cancelled(MHz, part, axial=1e-3 * trap.axial_frequency_kHz()), rubidium=n, x=x)


def share():
    with Pool(WORKERS) as pool:
        rows = pool.map(_share, [(m, g) for m in SHARE_MHZ for g in SHARES], chunksize=1)
    for r in rows:
        print("%3.0f MHz, share %.2f: four levels %.2e, 87Rb %.2e" % (r["MHz"], r["share"], r["four"], r["rubidium"]), flush=True)
    O.save(RESULTS, "share.json", dict(rows=rows))


def _path(job):
    MHz, part, off = job
    x, n = keep.unit(UNITS, "path_%g_%g_%d" % (MHz, part, list(OFF).index(off)), [], lambda: held_on(MHz, part, OFF[off]))
    return dict(MHz=MHz, share=part, off=off, n=n, x=x)


def paths():
    with Pool(WORKERS) as pool:
        rows = pool.map(_path, [(m, g, off) for m in SHARE_MHZ for g in (0.0, 0.03, 0.25) for off in OFF], chunksize=1)
    for r in rows:
        print("%3.0f MHz, share %.2f, %s: %.2e" % (r["MHz"], r["share"], r["off"], r["n"]), flush=True)
    O.save(RESULTS, "paths.json", dict(rows=rows))


# every setting searched against the detuning --------------------------------------------------------------------------------------------------------------
def _search(job):
    line, kind, MHz, rest = job
    p = F.FreeProblem(KINDS[kind], line)

    def compute():
        lower, upper = at_detuning(p, MHz)
        one, own, wz = list(found(line + " F'2 one")["x"]), found("%s %s" % (line, CASES[kind])), trap.axial_frequency_kHz()
        starts = [own["x"]] if own else []
        if kind in ("upper", "lower"):                             # nearly off, on with a dark point on the blue sideband, and on with a second resonance below the first one
            starts += [one + [5.0, 300.0], one[:2] + [-0.1 * wz] + one[3:] + [0.2 * wz, -wz], one[:2] + [-0.4 * wz] + one[3:] + [0.2 * wz, 0.8 * wz]]
        elif kind == "probes":
            starts += [one + [-1.5, 0.0], one + [-0.9, -50.0]]
        else:
            starts += [one]
        x, n = lowest(p, [np.array(s, float) for s in starts], lower, upper, rest)
        return dict(line=line, kind=kind, MHz=MHz, n=n, x=x)
    return keep.unit(UNITS, "%s_%s_%s_%g" % ("rest" if rest else "moving", line, kind, MHz), [], compute)


def searches(rest, file):
    jobs = [(line, kind, MHz, rest) for line in ("D1", "D2") for kind in KINDS for MHz in (REST_MHZ if rest else MOVING_MHZ)]
    with Pool(WORKERS) as pool:
        rows = []
        for r in pool.imap(_search, jobs, chunksize=1):
            rows.append(r)
            print("%s %-7s %4.0f MHz: %.5f" % (r["line"], r["kind"], r["MHz"], r["n"]), np.round(r["x"], 2).tolist(), flush=True)
    O.save(RESULTS, file, dict(rows=rows))


def _like(kind, x):
    """the settings x of any of the KINDS as settings of kind: with its further tone nearly off, or without the further tone of the other"""
    return list(x[:9]) + {"one": [], "upper": [0.0, 300.0], "lower": [0.0, 300.0], "probes": [-1.5, 0.0]}[kind]


def _mean(job):
    line, kind, x, rest = job
    return mean(F.FreeProblem(KINDS[kind], line), np.array(x, float), rest)


TURNS = 8


def follow(rest, file):
    """each search of a file again from the settings at the next detunings and from those of the other kinds, where one of them already gives a lower <n>. A search with one more tone then never ends above the one without it. The
    processes share the points of one search"""
    rows = {(r["line"], r["kind"], r["MHz"]): r for r in O.load(RESULTS, file)["rows"]}
    with Pool(WORKERS) as pool:
        for turn in range(1, TURNS + 1):
            starts = []
            for line, kind, MHz in rows:
                grid = sorted(m for l, k, m in rows if (l, k) == (line, kind))
                i, bounds = grid.index(MHz), at_detuning(F.FreeProblem(KINDS[kind], line), MHz)
                near = [rows[line, kind, m]["x"] for m in grid[max(i - 1, 0):i] + grid[i + 1:i + 2]] + [_like(kind, rows[line, other, MHz]["x"]) for other in KINDS if other != kind]
                starts += [((line, kind, MHz), np.clip(np.array(x, float), *bounds).tolist()) for x in near]
            values = np.exp(pool.map(_mean, [(k[0], k[1], x, rest) for k, x in starts], chunksize=1))
            lower = 0
            for key in list(rows):
                v, start = min((v, x) for (k, x), v in zip(starts, values) if k == key)
                if v > 0.995 * rows[key]["n"]:
                    continue
                line, kind, MHz = key
                p = F.FreeProblem(KINDS[kind], line)

                def compute():
                    share = lambda points: np.array(pool.map(_mean, [(line, kind, list(map(float, x)), rest) for x in points], chunksize=1))
                    x, u, _ = descent(share, np.array(start), *at_detuning(p, MHz), p.steps, rounds=40)
                    return dict(line=line, kind=kind, MHz=MHz, n=float(np.exp(u)), x=[float(q) for q in x])
                r = keep.unit(UNITS, "followed_%s_%s_%s_%g_%d" % ("rest" if rest else "moving", line, kind, MHz, turn), [start], compute)
                print("turn %d: %s %-7s %4.0f MHz: %.5f in place of %.5f" % (turn, line, kind, MHz, r["n"], rows[key]["n"]), flush=True)
                if r["n"] < rows[key]["n"]:
                    rows[key], lower = r, lower + 1
            if not lower:
                break
    O.save(RESULTS, file, dict(rows=list(rows.values())))


WIDE = dict(population=56, rounds=60, width=0.12, patience=12, tol=5e-3)


def wide():
    """the best point of each kind on each line as the start of an evolution over the whole box and then of a descent. CASES in the environment names single ones, such as "D1 upper,D2 one\""""
    known, rows = O.load(RESULTS, "moving.json")["rows"], []
    names = [c.split() for c in os.environ.get("CASES", ",".join("%s %s" % (l, k) for l in ("D1", "D2") for k in KINDS)).split(",")]
    with Pool(WORKERS) as pool:
        for line, kind in names:
            p, first = F.FreeProblem(KINDS[kind], line), min((r for r in known if (r["line"], r["kind"]) == (line, kind)), key=lambda r: r["n"])

            def compute():
                share = lambda points: np.array(pool.map(_mean, [(line, kind, list(map(float, x)), False) for x in points], chunksize=1))
                x, _, q = evolution(share, first["x"], p.lower, p.upper, **WIDE)
                x, v, _ = descent(share, x, p.lower, p.upper, p.steps, rounds=20)
                return dict(line=line, kind=kind, n=float(np.exp(v)), x=[float(u) for u in x], rounds=q["rounds"])
            r = keep.unit(UNITS, "wide_%s_%s" % (line, kind), [WIDE], compute)
            rows.append(r)
            print("%s %-7s: %.5f in place of %.5f after %d rounds" % (line, kind, r["n"], first["n"], r["rounds"]), np.round(r["x"], 2).tolist(), flush=True)
    if len(rows) == 2 * len(KINDS):
        O.save(RESULTS, "wide.json", dict(rows=rows))


# the best settings of each kind -----------------------------------------------------------------------------------------------------------------------------
COUNT, CLOUDS = 1100, 8                                            # the atoms of a cloud, and the clouds of each kind, as in chapter 34


def _cloud(job):
    from core import ensemble as EN
    line, kind, x, number = job
    c = F.Condition()
    make = lambda: F.cloud((KINDS[kind], line, c, c.parts()[0], x, COUNT, "free tones" + " %d" % number * (number > 0), EN.FAST_TENSOR))
    return keep.unit(UNITS, "cloud_%s_%s_%d" % (line, kind, number), [x, COUNT], make)


def clouds():
    best = [r for r in O.load(RESULTS, "wide.json")["rows"] if r["kind"] != "lower"]          # this control ends off, which is the scheme with one control
    jobs = [(r["line"], r["kind"], r["x"], k) for k in range(CLOUDS) for r in best]
    jobs = jobs[::-1] if os.environ.get("BACKWARD") else jobs      # a second process begins at the other end
    with Pool(WORKERS) as pool:
        got = dict(zip([(j[0], j[1], j[3]) for j in jobs], pool.map(_cloud, jobs, chunksize=1)))
    rows = []
    for r in best:
        c = F.Condition()
        g = F.mean_cloud(c.parts(), [[got[r["line"], r["kind"], k] for k in range(CLOUDS)]])
        rows.append(dict(g, line=r["line"], kind=r["kind"], estimate=r["n"], x=r["x"]))
        print("%s %-7s: %.4f +- %.4f, estimate %.4f, lost %.3f" % (r["line"], r["kind"], g["n_window"], g["sem_window"], r["n"], g["lost_10ms"]), flush=True)
    O.save(RESULTS, "clouds.json", dict(rows=rows))


HOT, HIGHER, MOVED = (("D1", "upper"), ("D1", "probes")), dict(count=12, pairs=(1, 3, 8, 14, 20)), 1.1          # of the stage hot: its lights, the estimate that holds the atoms of the highest axial levels, and the rise above which it searches again


def _grouped(job):
    from core import optima as OPT
    tag, line, kind, x, low, high, k = job
    return OPT.drawn(UNITS, "hot_%s_%s_%s_%d_%d" % (tag, line, kind, low, k), "%s %s" % (line, kind), x, 40 + k, low, high, OPT.WHOLE[-1][1], scheme=(KINDS[kind], line))


def _with_higher(job):
    line, kind, x = job
    try:
        return float(np.log(Estimate(F.FreeProblem(KINDS[kind], line), np.array(x), **HIGHER).mean()))
    except (ValueError, FloatingPointError, StopIteration, np.linalg.LinAlgError):
        return np.inf


def hot():
    """the two lights of the D1 line with a further tone, followed with every axial level of the start. Where these atoms raise <n> by more than a tenth, the light is searched again with an estimate that holds them and followed again"""
    from core import optima as OPT
    known = {(r["line"], r["kind"]): r for r in O.load(RESULTS, "clouds.json")["rows"]}
    rows = []
    with Pool(WORKERS) as pool:
        def whole(tag, lights):
            jobs = [(tag, *c, x, low, high, k) for c, x in lights.items() for low, high, many in OPT.WHOLE for k in range(many)]
            got = pool.map(_grouped, jobs, chunksize=1)
            return {c: dict(zip(("n", "sem", "lost"), OPT.of_groups([[g for g, j in zip(got, jobs) if j[1:3] == c and j[4] == low] for low, _, _ in OPT.WHOLE])), x=lights[c]) for c in lights}
        before = whole("before", {c: known[c]["x"] for c in HOT})
        found = {}
        for (line, kind), r in before.items():
            print("%s %s: %.4f +- %.4f with every level, %.4f without" % (line, kind, r["n"], r["sem"], known[line, kind]["n_window"]), flush=True)
            if r["n"] > MOVED * known[line, kind]["n_window"]:
                problem = F.FreeProblem(KINDS[kind], line)
                search = lambda: descent(lambda points: np.array(pool.map(_with_higher, [(line, kind, [float(v) for v in q]) for q in points], chunksize=1)), np.clip(r["x"], problem.lower, problem.upper), problem.lower, problem.upper, problem.steps, rounds=30)
                y, v = keep.unit(UNITS, "hot_search_%s_%s" % (line, kind), [r["x"], sorted(HIGHER.items())], lambda: [[float(q) for q in s] if n == 0 else float(s) for n, s in enumerate(search()[:2])])
                found[line, kind] = y
        after = whole("after", found) if found else {}
    for c, r in before.items():
        rows.append(dict(line=c[0], kind=c[1], n_window=known[c]["n_window"], sem_window=known[c]["sem_window"], before=r, after=after.get(c)))
        if c in after:
            print("%s %s: %.4f +- %.4f in the light searched for them" % (*c, after[c]["n"], after[c]["sem"]), flush=True)
    O.save(RESULTS, "hot.json", dict(atoms=COUNT * sum(m for *_, m in OPT.WHOLE), rows=rows))


MAP_UM, MAP_KHZ, MAPPED = np.linspace(0.0, 16.0, 81), np.arange(60.0, 421.0, 3.0), (("D1", "one"), ("D1", "upper"), ("D1", "probes"), ("D2", "one"))


def _mapped(job):
    """the rate (1/ms) of n = 1 -> 0 in the light at a distance from the axis, for a site whose axial frequency has any value of MAP_KHZ, and for the site that is there"""
    from dataclasses import replace
    from core import cloud, level_rates as LR
    line, kind, x, r = job
    p = F.FreeProblem(KINDS[kind], line)
    s = p.settings(x)
    site, tones = cloud.Site(p, r), list(s.tones(p.model)[0])
    model, own = site.model(s), site.motion.energies(2)
    L = LR.moving_frame(model, [replace(t, rabi0_MHz=np.sqrt(site.p) * t.rabi0_MHz) for t in tones], 2, site.eta, round(float(site.p), 12))
    plain, home = L.H, model.S.g[p.scheme.probe]

    def rate(E):
        L.H = plain + np.kron(np.eye(L.n), np.diag(E - own))
        return float(1e3 * LR.pair_rates(L, E, home, (1,))[0][0])
    return [rate(2e-3 * np.pi * v * (np.arange(2) + 0.5)) for v in MAP_KHZ], rate(own), float(1e3 * (own[1] - own[0]) / (2 * np.pi))


def branches(line, kind, x, radii):
    """the axial frequencies (kHz) at which the red sideband of an atom at each radius meets a narrow resonance: the maxima of 1/|D|^2 of Eq. (A44.2) for the ground sublevels of the pair and of the second control, each with
    the light shift and the loss that its other couplings give it"""
    from dataclasses import replace
    p, f = F.FreeProblem(KINDS[kind], line), np.arange(40.0, 700.0, 0.5)
    s, tones, out = p.scheme, p.settings(x).tones(p.model)[0], []
    third = s.more[0][0] if s.more else None
    own = {s.probe: (1, s.excited), s.control: (0, s.excited), **({third: (len(tones) - 1, s.excited)} if third else {})}
    for q in np.asarray(trap.profile(np.asarray(radii, float)), float):
        model = d1.CoherentModel(d1.Structure(x[4], p.U_MHz * q, 0.0, line, p.tensor), block=p.blocks_spec[0], extra_blocks=p.blocks_spec[1:])
        half, moved, at, rabi = 0.5j * model.S.gamma / (2 * np.pi), dict.fromkeys(own, 0.0), {}, {}          # MHz
        for j, g, e, Om, D in model.couplings([replace(t, rabi0_MHz=t.rabi0_MHz * np.sqrt(q)) for t in tones]):
            Om, D = abs(Om) / (2 * np.pi), D / (2 * np.pi)
            if own.get(g) == (j, e):
                at[g], rabi[g] = D, Om
            elif g in own:
                moved[g] += Om ** 2 / (4 * (D + half))             # its imaginary part is minus half the loss
        a = s.probe
        D = at[a] + 1e-3 * f + moved[a] + half - sum(rabi[g] ** 2 / (4 * (at[a] - at[g] + 1e-3 * f + moved[a] - moved[g])) for g in own if g != a)
        y = 1 / np.abs(D) ** 2
        out.append([float(f[i]) for i in range(1, len(y) - 1) if y[i] > y[i - 1] and y[i] >= y[i + 1]])
    return out


def across():
    from core.level_rates import orbits
    best = {(r["line"], r["kind"]): r["x"] for r in O.load(RESULTS, "wide.json")["rows"]}
    jobs = [(l, k, best[l, k], float(r)) for l, k in MAPPED for r in MAP_UM]
    with Pool(WORKERS) as pool:
        got = pool.map(_mapped, jobs, chunksize=1)
    radii, weights, share = orbits("default", 24)
    rows = [dict(line=l, kind=k, rate=[g[0] for g in got[i * len(MAP_UM):(i + 1) * len(MAP_UM)]], own=[g[1] for g in got[i * len(MAP_UM):(i + 1) * len(MAP_UM)]]) for i, (l, k) in enumerate(MAPPED)]
    for r in rows:
        if r["kind"] in ("one", "upper"):
            r["branches_kHz"] = branches(r["line"], r["kind"], best[r["line"], r["kind"]], MAP_UM)
        k = int(np.argmax(r["own"]))
        print("%s %-7s: at most %.1f per ms at %.1f um" % (r["line"], r["kind"], r["own"][k], MAP_UM[k]), np.round(r["own"][::10], 2).tolist(), flush=True)
    O.save(RESULTS, "across.json", dict(r_um=MAP_UM.tolist(), kHz=MAP_KHZ.tolist(), sideband_kHz=[g[2] for g in got[:len(MAP_UM)]], visited_um=radii.tolist(), visited=(weights @ share).tolist(), rows=rows))


FIELD_MG = (-60.0, -40.0, -30.0, -20.0, -15.0, -10.0, -5.0, 0.0, 5.0, 10.0, 15.0, 20.0, 30.0, 40.0, 60.0)


OFFSETS_KHZ, SHIFTS = (-1000.0, -300.0, -100.0, -50.0, -20.0, 0.0, 20.0, 50.0, 100.0, 300.0, 1000.0), (0.0, 0.25, 0.5, 1.0, 2.0, 4.0)          # of the second control from its best frequency, and its light shift over the best one


def _field(job):
    line, scheme, x, error = job
    return float(np.exp(mean(F.FreeProblem(scheme, line, field_error_G=1e-3 * error), np.array(x, float), False)))


def field():
    best = {(r["line"], r["kind"]): r["x"] for r in O.load(RESULTS, "wide.json")["rows"]}
    shifting = O.load(os.path.join(ROOT, "chapters", "34_cooling_channels", "results"), "shifting.json")["87"]["D1 F'2 one"]["alone, shifting tone"]["x"]
    cases = [("one", KINDS["one"], best["D1", "one"]), ("upper", KINDS["upper"], best["D1", "upper"]), ("probes", KINDS["probes"], best["D1", "probes"]), ("shift", F.shifted(KINDS["one"]), shifting)]
    with Pool(WORKERS) as pool:
        v = np.reshape(pool.map(_field, [("D1", s, x, e) for _, s, x in cases for e in FIELD_MG], chunksize=1), (len(cases), len(FIELD_MG)))
        x = best["D1", "upper"]
        moved = pool.map(_field, [("D1", KINDS["upper"], x[:10] + [x[10] + f], 0.0) for f in OFFSETS_KHZ], chunksize=1)
        weaker = pool.map(_field, [("D1", KINDS["upper"], x[:9] + [k * x[9], x[10]], 0.0) for k in SHIFTS], chunksize=1)
    for (name, _, _), n in zip(cases, v):
        print(name, np.round(n, 4).tolist(), flush=True)
    O.save(RESULTS, "field.json", dict(error_mG=FIELD_MG, n={name: n.tolist() for (name, _, _), n in zip(cases, v)}, offset_kHz=OFFSETS_KHZ, moved=moved, shift=SHIFTS, weaker=weaker))
    print("the second control elsewhere:", np.round(moved, 4).tolist(), "and weaker or stronger:", np.round(weaker, 4).tolist(), flush=True)


SEVERAL = dict(KINDS, **{"both controls": F.clock(2, ("upper", "lower"))})
SEVERAL.update({k + " and shift": F.shifted(v) for k, v in list(SEVERAL.items())})
SEARCHED = {"one": (3, 5), "upper": (3, 4, 5, 6), "probes": (3,), "both controls": (0,), "one and shift": (1, 2), "upper and shift": (0, 1, 2), "probes and shift": (0, 1, 2), "both controls and shift": (0, 1)}          # their seeds on the D1 line
RANDOM, SEVERAL_WIDE = 224, dict(population=56, rounds=90, patience=20, tol=0.01)          # the random points of which a search takes the best, and the evolution that follows


def _several(job):
    line, name, x = job
    return mean(F.FreeProblem(SEVERAL[name], line), np.array(x, float), False)


def known_settings(line, name):
    """the best known settings of a scheme, put together from those of its parts: the stage wide, and for the tone that shifts the two sublevels chapter 34"""
    base, shift = name.replace(" and shift", ""), name.endswith(" and shift")
    q = {(r["line"], r["kind"]): r["x"] for r in O.load(RESULTS, "wide.json")["rows"]}
    x = q[line, "upper" if base == "both controls" else base]
    more = [x[9], 3.0, x[10]] if base == "both controls" else x[9:]
    tone = O.load(os.path.join(ROOT, "chapters", "34_cooling_channels", "results"), "shifting.json")["87"][line + " F'2 one"]["alone, shifting tone"]["x"]
    return list(tone if shift else x[:9]) + list(more)


def several():
    """the searches of SEARCHED, from the best known settings for the seed 0 and else from the best of RANDOM points spread about them by a quarter of the box in every coordinate"""
    rows = {(r["line"], r["name"], r["seed"]): r for r in O.load(RESULTS, "several.json")["rows"]} if os.path.exists(os.path.join(RESULTS, "several.json")) else {}
    with Pool(WORKERS) as pool:
        for line, name, seed in [("D1", name, seed) for name, seeds in SEARCHED.items() for seed in seeds]:
            p = F.FreeProblem(SEVERAL[name], line)

            def compute():
                low, high, rng, x0 = np.array(p.lower, float), np.array(p.upper, float), np.random.default_rng(100 + seed), np.array(known_settings(line, name), float)
                ask = lambda points: np.array(pool.map(_several, [(line, name, list(map(float, x))) for x in points], chunksize=1))
                first = np.clip(x0, low, high)
                if seed:
                    many = np.clip(x0 + 0.25 * (high - low) * rng.standard_normal((RANDOM, len(x0))), low, high)
                    v = ask(many)
                    first = many[int(np.argmin(np.where(np.isfinite(v), v, 9.0)))]
                x, _, _ = evolution(ask, first, low, high, seed=seed, width=0.2 if seed else 0.12, **SEVERAL_WIDE)
                x, v, _ = descent(ask, x, low, high, p.steps, rounds=25)
                return dict(line=line, name=name, seed=seed, n=float(np.exp(v)), first=float(np.exp(ask([first])[0])), x=[float(u) for u in x])
            r = rows[line, name, seed] = keep.unit(UNITS, "several_%s_%s_%d" % (line, name.replace(" ", "_"), seed), [SEVERAL_WIDE, RANDOM], compute)
            print("%s %s, start %d: %.5f from %.5f" % (line, name, seed, r["n"], r["first"]), np.round(r["x"], 2).tolist(), flush=True)
            O.save(RESULTS, "several.json", dict(rows=[rows[k] for k in sorted(rows)]))


def headline():
    r = next(r for r in O.load(RESULTS, "clouds.json")["rows"] if (r["line"], r["kind"]) == ("D1", "upper"))
    O.save(RESULTS, "headline.json", dict(n_window=r["n_window"], sem=r["sem_window"], start="default", label="%s, tripod", what="D1 line, clock pair with a second control, moving clouds, 7 to 10 ms"))


STAGES = dict(theory=theory, share=share, paths=paths, rest=lambda: searches(True, "rest.json"), moving=lambda: searches(False, "moving.json"),
              follow_rest=lambda: follow(True, "rest.json"), follow_moving=lambda: follow(False, "moving.json"), wide=wide, clouds=clouds, hot=hot, across=across, field=field, several=several, headline=headline)

if __name__ == "__main__":
    if sys.argv[1:] in (["-h"], ["--help"]):
        sys.exit(print(__doc__))
    os.makedirs(RESULTS, exist_ok=True)
    os.makedirs(UNITS, exist_ok=True)
    for name in " ".join(sys.argv[1:]).split() or STAGES:
        print(name, flush=True)
        STAGES[name]()
