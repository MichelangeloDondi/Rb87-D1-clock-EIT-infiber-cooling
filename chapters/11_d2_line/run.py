"""The computations of chapter 11. Each stage writes files in results/, which plots.py and checks.py read:

    python run.py block         results/d2_*.json       the two optima of the D2 line in the block model, near zero field and at high field
    python run.py sweep         results/sweep.json      <n> after 10 ms against the axial field from -50 to 50 G on both lines, the other
                                                        settings searched again at each field
    python run.py tensor        results/tensor.json     the same on the D2 line at positive fields with the full tensor light shift
    python run.py minima        results/minima.json     the lowest points of the sweep, searched again with every setting free and all
                                                        the axial levels
    python run.py couplings     results/couplings.json  the D2 line at its two optima with single levels or transitions left out
    python run.py rf            results/rf.json         <n> after 10 ms against steps of the frequencies of the two modulators
    python run.py validation    results/validation.json the quick evolution, the levels and the two models against the evolution of chapter 7
    python run.py atomic_data   results/atomic_data.json    the two optima of the D2 line with other polarizabilities
    python run.py cloud_search  results/cloud_search.json   the searches of the moving cloud in the model of chapter 9, on both lines
    python run.py cloud_screen  results/cloud_screen.json   quantum trajectories at the best ends of these searches
    python run.py cloud_round   results/cloud_round.json    rounds of the trajectories around the best points at high field
    python run.py cloud_low     results/cloud_low.json      the D2 line near zero field: a map of trajectories with the full tensor light shift, and rounds around its best point
    python run.py cloud_final   results/cloud.json      the moving cloud on both lines, with and without the full tensor light shift
    python run.py cloud_field   results/cloud_field.json    the four clouds while the field differs from its value and every tone is held
    python run.py emptying      results/emptying.json       how fast an atom on the axis leaves |1,-1> and |1,0> at the settings of the clouds near zero field, on both
                                                        lines and with single features of the D2 line left out
    python run.py beyond        results/beyond.json         fields up to 65 G: one atom on the axis searched again at each, and the clouds at high field
    python run.py random        results/random.json         searches of the block model from settings drawn over their whole range, in each range of the field
    python run.py mirrored      results/mirrored.json       searches with the shift of the AOM of opposite sign, which brings the F = 1 repumper near F = 1 -> F' = 1
    python run.py cloud_numerics results/cloud_numerics.json the clouds of the D2 line with finer numerical parameters, on the same atoms

The model of the axis is that of chapter 7, on the D1 line and on the D2 line (core.d1.FieldProblem). The first
search of the D2 line starts from the optima of the D1 line (block), and block then refines the lowest points of the sweep. The sweep solves the master equation on
SWEEP_LEVELS axial levels with the quick evolution of core.lindblad (Generator.evolve_quick): at the optima <n> then differs by less than one
percent from its value on all the bound levels with the evolution of chapter 7, at less than a hundredth of the time. RUN_WORKERS sets the
number of processes (default 10, one for each core of the computer of the study).
"""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import dataclasses
import hashlib
import json
import sys
import time
from multiprocessing import Pool
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
from core import constants as KC, d1, ensemble as EN, lindblad as LB, manifold as MF, optimize as O, search as SE, trap          # noqa: E402

RESULTS = os.path.join(HERE, "results")
UNITS = os.path.join(HERE, "units")                       # each search as it ends, so that a stopped stage resumes; not in the repository
CHAPTER7 = os.path.join(os.path.dirname(HERE), "07_f1_interference", "results")
WORKERS = int(os.environ.get("RUN_WORKERS", "10"))
LINES = ("D1", "D2")
D2_DELTA_MAX_MHZ = 150.0                                  # on D2 the control stays below F' = 3, 266.65 MHz above F' = 2
SWEEP_LEVELS, SWEEP_NODES = 16, 4                         # the axial levels, and the nodes of the emission pattern
FIELDS_G = sorted(s * B for s in (-1, 1) for B in (0.06, 0.1, 0.15, 0.25, 0.35, 0.5, 0.7, 1.0, 1.35, 1.75, 2.5, 3.75, 5.0, 7.5, 10.0, 12.5, 15.0, 17.5, 20.0, 22.5, 25.0, 27.5,
                                                  30.0, 32.5, 35.0, 37.5, 40.0, 42.5, 45.0, 47.5, 50.0))
SEARCHED = (0, 1, 2, 3, 4, 5)                             # the coordinates searched at each field: all but the field


def problem(line, tensor="diagonal"):
    """the problem of chapter 7 on the line, with the field within +-50 G"""
    p = d1.FieldProblem(trap.depth_MHz(), blocks=(d1.CLOCK_F1_BLOCK, d1.SECOND_F1_BLOCK), line=line, tensor=tensor)
    p.sidebands, p.bounded, p.B_RANGE_G = True, (5,), 50.0
    p.lower[6], p.upper[6] = -50.0, 50.0
    p.lower[2], p.upper[2] = -200.0, 200.0                # epsilon: at high field the D2 line requires more than the +-50 kHz of chapter 7
    if line == "D2":
        p.upper[0] = np.log10(D2_DELTA_MAX_MHZ)
        p.steps = list(p.steps)
        p.steps[4] = 10.0                                 # f_A: the hyperfine levels of 5P3/2 lie 72 to 267 MHz apart
    return p


def starts(line):
    """the coordinates of the optima of the line near zero field and at high field, in the block model"""
    d, names = (CHAPTER7, ("optimum.json", "optimum_highfield.json")) if line == "D1" else (RESULTS, ("d2_low.json", "d2_high.json"))
    return {f: O.load(d, name)["refinement"]["x"] for f, name in zip(("low", "high"), names)}


def log_n(p, x, levels=SWEEP_LEVELS, nodes=SWEEP_NODES):
    """log <n> after 10 ms at the coordinates x, with the quick evolution"""
    try:
        L = p.build(p.settings(x), levels, nodes)
        n = MF.occupation(L, L.evolve_quick(p.initial(L, "default"), MF.TIME_US))
        return float(np.log(n)) if n > 0 else SE.BAD
    except (LB.SolverError, ValueError, FloatingPointError):      # core.d1.SecularError is a ValueError
        return SE.BAD


def _block(job):
    """the optimum of the D2 line in the block model from the given coordinates, every setting free: (name, coordinates, range of the field)"""
    f, x0, (lo, hi) = job
    p = problem("D2")
    low, high = list(p.lower), list(p.upper)
    low[6], high[6] = lo, hi
    x, fx, r = SE.model_search(lambda y: log_n(p, y, 20, 4), x0, p.steps, low, high, rounds=20, tol=0.003)
    s = p.settings(x)
    L = p.build(s, p.N)
    rho = L.evolve(p.initial(L, "default"), [MF.TIME_US], gamma=0.1 * MF.TIME_US)[0]
    return f, dict(refinement=dict(x=x.tolist(), n_10ms=float(np.exp(fx)), evaluations=r["evaluations"], converged=r["converged"], path=r["path"]),
                   x0=list(map(float, x0)), settings=p.describe(s), n_10ms=MF.occupation(L, rho), P0_10ms=float(MF.motional_populations(L, rho)[0]),
                   lost_10ms=1 - float(np.real(L.trace(rho))), internal_10ms=[list(map(float, g)) for g in MF.internal_populations(L, rho)])


def block():
    """the two optima of the D2 line in the block model, near zero field and at high field: from the lowest points of the sweep in these ranges, or,
    before the sweep exists, from the optima of chapter 7 with f_A at the smaller hyperfine intervals of 5P3/2 and a weaker reflection"""
    ranges = {"low": (0.0, 8.0), "high": (8.0, 33.0)}
    if os.path.exists(os.path.join(RESULTS, "sweep.json")):
        rows = O.load(RESULTS, "sweep.json")["lines"]["D2"]
        first = {f: min((r for r in rows if lo <= r["B_G"] <= hi), key=lambda r: r["n_10ms"])["x"] for f, (lo, hi) in ranges.items()}
    else:
        first = {f: [x[0], x[1], x[2], x[3], -210.0, -0.6, x[6]] for f, x in starts("D1").items()}
    with Pool(2) as pool:
        for f, out in pool.map(_block, [(f, first[f], ranges[f]) for f in ("low", "high")]):
            O.save(RESULTS, "d2_%s.json" % f, out)


def _search(job):
    """one search at a held field: (line, field, name of the start, its coordinates, rounds), saved in UNITS as it ends. It holds SWEEP_LEVELS axial
    levels, or MINIMA_LEVELS for the name "levels\""""
    line, B, name, x0, rounds = job
    path = os.path.join(UNITS, "sweep_%s_%+g_%s.json" % (line, B, name))
    if os.path.exists(path):
        with open(path, encoding="utf-8") as fh:
            return json.load(fh)
    p = problem(line)
    x0 = np.array(x0, float)
    x0[6] = B
    levels = MINIMA_LEVELS if name == "levels" else SWEEP_LEVELS
    x, fx, r = SE.model_search(lambda y: log_n(p, y, levels), x0, p.steps, p.lower, p.upper, rounds=rounds, free=SEARCHED)
    out = dict(line=line, B_G=B, start=name, x=x.tolist(), n_10ms=float(np.exp(fx)), evaluations=r["evaluations"], rounds=r["rounds"])
    with open(path + ".tmp", "w", encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh)
    os.replace(path + ".tmp", path)
    return out


SWEEP_EXCESS = 0.3                                        # see sweep()
TENSOR_LEVELS = 12                                        # the axial levels of the searches with the full tensor light shift


def _tensor_search(job):
    """the two-photon detuning and the common power of one field on the D2 line searched again with the full tensor light shift, which moves the
    Raman resonance, from the settings of the block model: (field, coordinates), saved in UNITS as it ends. The coherent model holds the 24
    sublevels in one density matrix (core.d1.CoherentModel). minima() then searches every setting at the lowest points"""
    B, x0 = job
    path = os.path.join(UNITS, "tensor_D2_%+g.json" % B)
    if os.path.exists(path):
        with open(path, encoding="utf-8") as fh:
            return json.load(fh)
    p = problem("D2", "full")
    f = lambda y: log_n(p, y, TENSOR_LEVELS)
    held = problem("D2").held(np.array(x0, float), B)
    before = _quick(p, held, TENSOR_LEVELS, SWEEP_NODES)
    x, fx, r = SE.model_search(f, x0, [1.0, 1.0, 4.0, 10.0, 1.0, 1.0, 1.0], p.lower, p.upper, rounds=3, free=(2, 3), tol=0.02)
    s = p.settings(x)
    L = p.build(s, TENSOR_LEVELS, SWEEP_NODES)
    rho = L.evolve_quick(p.initial(L, "default"), MF.TIME_US)
    ground = MF.ground_populations(p.model, MF.internal_populations(L, rho))
    out = dict(B_G=B, x=x.tolist(), n_10ms=float(np.exp(fx)), held_n_10ms=before, evaluations=r["evaluations"], ground=[ground[g] for g in d1.structure.STATES])
    with open(path + ".tmp", "w", encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh)
    os.replace(path + ".tmp", path)
    return out


def tensor():
    """the sweep of the D2 line at positive fields with the full tensor light shift (_tensor_search), from the settings of the block model"""
    os.makedirs(UNITS, exist_ok=True)
    rows = [r for r in O.load(RESULTS, "sweep.json")["lines"]["D2"] if r["B_G"] > 0]
    with Pool(WORKERS) as pool:
        out = list(pool.imap_unordered(_tensor_search, [(r["B_G"], r["x"]) for r in rows]))
    O.save(RESULTS, "tensor.json", dict(levels=TENSOR_LEVELS, rows=sorted(out, key=lambda q: q["B_G"])))


def _populations(job):
    """<n> after 10 ms and the population of each ground sublevel at the best point of a field, on every axial level, saved in UNITS"""
    line, x = job
    path = os.path.join(UNITS, "value_%s_%s.json" % (line, hashlib.sha256(json.dumps([float(v) for v in x]).encode()).hexdigest()[:16]))
    if os.path.exists(path):
        with open(path, encoding="utf-8") as fh:
            return json.load(fh)
    p = problem(line)
    L = p.build(p.settings(np.array(x, float)), p.N, SWEEP_NODES)
    rho = L.evolve_quick(p.initial(L, "default"), MF.TIME_US, order=8)
    ground = MF.ground_populations(p.model, MF.internal_populations(L, rho))
    out = [float(MF.occupation(L, rho)), [ground[g] for g in d1.structure.STATES]]
    with open(path + ".tmp", "w", encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh)
    os.replace(path + ".tmp", path)
    return out


def sweep():
    """two passes: at each field a search from each of the two optima of the line, then one from the best settings of the two fields beside
    it. A search that ended with epsilon at +-50 kHz, the range of chapter 7, goes on from there. The lowest point is kept at each field. Where
    every axial level gives an <n> more than SWEEP_EXCESS above that of the search, atoms leave the levels of the search, and the field is
    searched again on MINIMA_LEVELS of them"""
    os.makedirs(UNITS, exist_ok=True)
    t0 = time.time()
    best = {}
    keep = lambda r: best.update({(r["line"], r["B_G"]): r}) if r["n_10ms"] < best.get((r["line"], r["B_G"]), dict(n_10ms=np.inf))["n_10ms"] else None
    with Pool(WORKERS) as pool:
        for r in pool.imap_unordered(_search, [(line, B, name, x, 10) for line in LINES for name, x in starts(line).items() for B in FIELDS_G]):
            keep(r)
        first = dict(best)
        jobs = []
        for line in LINES:
            for i, B in enumerate(FIELDS_G):
                near = [first[(line, FIELDS_G[j])] for j in (i - 1, i + 1) if 0 <= j < len(FIELDS_G)]
                jobs.append((line, B, "neighbor", min(near, key=lambda q: q["n_10ms"])["x"], 6))
        for r in pool.imap_unordered(_search, jobs):
            keep(r)
        jobs = [(line, B, "wide", q["x"], 10) for (line, B), q in best.items() if abs(q["x"][2]) > 49.0]     # the searches that ended at the
        for r in pool.imap_unordered(_search, jobs):                                                        # range of epsilon of chapter 7
            keep(r)
        order = [(line, B) for line in LINES for B in FIELDS_G]
        ground = pool.map(_populations, [(line, best[(line, B)]["x"]) for line, B in order], chunksize=1)
        again = [(line, B, "levels", best[(line, B)]["x"], 8) for (line, B), (n, _) in zip(order, ground) if n > (1 + SWEEP_EXCESS) * best[(line, B)]["n_10ms"]]
        for r in pool.imap_unordered(_search, again):
            best[(r["line"], r["B_G"])] = r
        ground = pool.map(_populations, [(line, best[(line, B)]["x"]) for line, B in order], chunksize=1)
    agreement = dict.fromkeys(LINES, 0)                    # the fields at which the searches from the two optima end within 5 percent
    for line, B in order:
        a, b = (_search((line, B, name, None, 0))["n_10ms"] for name in ("low", "high"))
        agreement[line] += abs(a / b - 1) < 0.05
    rows = {line: [] for line in LINES}
    for key, (n, g) in zip(order, ground):
        rows[key[0]].append(dict(best[key], ground=g, search_n_10ms=best[key]["n_10ms"], n_10ms=n))
    O.save(RESULTS, "sweep.json", dict(levels=SWEEP_LEVELS, sublevels=[list(s) for s in d1.structure.STATES], lines=rows, agreement=agreement, seconds=time.time() - t0))


MINIMA_LEVELS, MINIMA_NODES = 28, 8                        # of the searches of the minima in the block model
FINAL_LEVELS = 28                                         # of the values of the D2 line with the full tensor light shift
WINDOWS_G = {"D1": ((0.0, 8.0), (8.0, 50.0)),              # one minimum is refined in each of these ranges of the field. Negative fields cool several
             "D2": ((0.0, 8.0), (8.0, 33.0), (33.0, 50.0))}               # times worse, and the D2 line has two minima at high field


def by_sublevel(p, L, rho):
    """the population of each ground sublevel, normalized to the atoms still trapped, and the <n> of its atoms, in either model"""
    blocks = MF._blocks(L)
    pops = L.populations(rho)
    rows = np.split(pops, np.cumsum(np.array(blocks) * L.N)[:-1])
    rows = [r.reshape(-1, L.N) for r in rows]
    groups = [[rows[0][i] for i in idx] for idx in L.sublevel_groups] if hasattr(L, "sublevel_groups") else rows
    where = {g: (k, r) for k, blk in enumerate(p.model.coherent) for r, g in enumerate(blk["ground"])}
    where.update({g: (b, r) for g, b, r in p.model.layout()})
    out = {}
    for g in d1.structure.STATES:
        b, r = where[g]
        q = groups[b][r]
        out["%d,%+d" % g] = dict(pop=float(q.sum() / pops.sum()), n=float(q @ np.arange(L.N) / q.sum()) if q.sum() > 0 else None)
    return out


def _window(line, lo, hi):
    return "minimum_%s_%+g_%+g" % (line, lo, hi)


def _refine(job):
    """the lowest point of a range of the field searched again with every setting free: (line, coordinates, the range of the field), saved in UNITS as
    it ends. On the D1 line the search runs on MINIMA_LEVELS levels, and on the D2 line it holds the full tensor light shift, on TENSOR_LEVELS"""
    line, x0, (lo, hi) = job
    path = os.path.join(UNITS, _window(line, lo, hi) + ".json")
    if os.path.exists(path):
        with open(path, encoding="utf-8") as fh:
            return json.load(fh)
    full = line == "D2"
    p = problem(line, "full" if full else "diagonal")
    low, high = list(p.lower), list(p.upper)
    low[6], high[6] = lo, hi
    levels, nodes = (TENSOR_LEVELS, SWEEP_NODES) if full else (MINIMA_LEVELS, MINIMA_NODES)
    x, fx, r = SE.model_search(lambda y: log_n(p, y, levels, nodes), x0, [0.5 * h for h in p.steps], low, high, rounds=5 if full else 8, tol=0.005)
    out = dict(line=line, window_G=[lo, hi], x=x.tolist(), search_n_10ms=float(np.exp(fx)), evaluations=r["evaluations"], converged=r["converged"])
    with open(path + ".tmp", "w", encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh)
    os.replace(path + ".tmp", path)
    return out


def _value(q):
    """the row of minima.json for the end q of a search: on the D1 line with the evolution of chapter 7 on every level, on the D2 line with the
    full tensor light shift on FINAL_LEVELS levels"""
    line, x = q["line"], np.array(q["x"])
    full = line == "D2"
    p = problem(line, "full" if full else "diagonal")
    L = p.build(p.settings(x), FINAL_LEVELS if full else p.N, SWEEP_NODES if full else MINIMA_NODES)
    start = p.initial(L, "default")
    rho = L.evolve_quick(start, MF.TIME_US) if full else L.evolve(start, [MF.TIME_US], gamma=0.1 * MF.TIME_US)[0]
    b = problem(line)
    return dict(line=line, B_G=float(x[6]), x=x.tolist(), settings=b.describe(b.settings(x)), model="full tensor" if full else "block",
                n_10ms=MF.occupation(L, rho), search_n_10ms=q["search_n_10ms"], P0_10ms=float(MF.motional_populations(L, rho)[0]),
                lost_10ms=1 - float(np.real(L.trace(rho))), ground=by_sublevel(p, L, rho), evaluations=q["evaluations"], converged=q["converged"],
                window_G=q["window_G"])


def minima():
    """the lowest point of the sweep in each range of WINDOWS_G, refined, after the optima of the block model (block)"""
    block()
    rows = O.load(RESULTS, "sweep.json")["lines"]
    rows["D2"] = O.load(RESULTS, "tensor.json")["rows"]
    jobs = []
    for line in LINES:
        for lo, hi in WINDOWS_G[line]:
            jobs.append((line, min((r for r in rows[line] if lo <= r["B_G"] <= hi), key=lambda r: r["n_10ms"])["x"], (lo, hi)))
    with Pool(min(WORKERS, len(jobs))) as pool:
        found = pool.map(_refine, jobs, chunksize=1)
    with Pool(min(WORKERS, 4)) as pool:                       # a few at a time, since a value of the D2 line holds up to a gigabyte
        out = pool.map(_value, found, chunksize=1)
    O.save(RESULTS, "minima.json", dict(minima=out))
    q = min((r for r in out if r["line"] == "D2"), key=lambda r: r["n_10ms"])       # the row of the chapter on the README
    O.save(RESULTS, "headline.json", dict(n_10ms=q["n_10ms"], P0_10ms=q["P0_10ms"], start="default", what="D2 line, one atom on the axis"))


RANDOM_STARTS = 12                                        # searches from random settings in each range of WINDOWS_G
# the ranges of the random settings: Delta (MHz) and the probe ratio on a logarithmic scale, epsilon and delta_eff (kHz), f_A (MHz), R on a
# logarithmic scale, and the field within its window, on a logarithmic scale from 30 mG in the lowest one
RANDOM_RANGES = {"D1": ((20.0, 120.0), (0.015, 0.3), (-50.0, 30.0), (0.0, 150.0), (-1050.0, -550.0), (0.06, 0.5)),
                 "D2": ((20.0, 120.0), (0.015, 0.3), (-50.0, 30.0), (0.0, 150.0), (-300.0, -120.0), (0.06, 0.5))}


def _random_search(job):
    """one search in the block model from random settings with every setting free: (line, range of the field, number, start), saved in UNITS"""
    line, (lo, hi), k, x0 = job
    path = os.path.join(UNITS, "random_%s_%+g_%+g_%d.json" % (line, lo, hi, k))
    if os.path.exists(path):
        with open(path, encoding="utf-8") as fh:
            return json.load(fh)
    p = problem(line)
    low, high = list(p.lower), list(p.upper)
    low[6], high[6] = lo, hi
    x, fx, r = SE.model_search(lambda y: log_n(p, y), x0, p.steps, low, high, rounds=14, tol=0.02)
    out = dict(line=line, window_G=[lo, hi], number=k, x0=list(map(float, x0)), x=x.tolist(), n_10ms=float(np.exp(fx)), evaluations=r["evaluations"])
    with open(path + ".tmp", "w", encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh)
    os.replace(path + ".tmp", path)
    return out


def random_starts():
    """RANDOM_STARTS searches of the block model from settings drawn over RANDOM_RANGES (a scrambled Sobol sequence), in each range of the field"""
    from scipy.stats import qmc
    os.makedirs(UNITS, exist_ok=True)
    jobs = []
    for line in LINES:
        for w, (lo, hi) in enumerate(WINDOWS_G[line]):
            u = qmc.Sobol(7, seed=100 * LINES.index(line) + w).random(RANDOM_STARTS)
            for k, v in enumerate(u):
                r = RANDOM_RANGES[line]
                span = lambda i: r[i][0] + v[i] * (r[i][1] - r[i][0])
                logs = lambda i: np.log10(r[i][0]) + v[i] * np.log10(r[i][1] / r[i][0])
                B = 0.03 * (hi / 0.03) ** v[6] if lo == 0.0 else lo + v[6] * (hi - lo)
                jobs.append((line, (lo, hi), k, [logs(0), logs(1), span(2), span(3), span(4), logs(5), B]))
    with Pool(WORKERS) as pool:
        out = pool.map(_random_search, jobs[::-1], chunksize=1)[::-1]
    O.save(RESULTS, "random.json", dict(starts=RANDOM_STARTS, levels=SWEEP_LEVELS, searches=out))


MIRRORED_FA_MHZ = (60.0, 400.0)                           # the opposite sign of the acousto-optic shift, on the D2 line


def _mirrored(job):
    """one search of the block model on the D2 line with f_A within MIRRORED_FA_MHZ, saved in UNITS as it ends"""
    k, x0 = job
    path = os.path.join(UNITS, "mirrored_%d.json" % k)
    if os.path.exists(path):
        with open(path, encoding="utf-8") as fh:
            return json.load(fh)
    p = problem("D2")
    low, high = list(p.lower), list(p.upper)
    low[4], high[4] = MIRRORED_FA_MHZ
    low[6], high[6] = (0.0, 8.0) if x0[6] < 8 else (8.0, 50.0)
    x, fx, r = SE.model_search(lambda y: log_n(p, y), x0, p.steps, low, high, rounds=12, tol=0.02)
    out = dict(x0=list(map(float, x0)), x=x.tolist(), n_10ms=float(np.exp(fx)), evaluations=r["evaluations"])
    with open(path + ".tmp", "w", encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh)
    os.replace(path + ".tmp", path)
    return out


def mirrored():
    """sixteen searches with the opposite sign of f_A, which brings the F = 1 repumper near F = 1 -> F' = 1: from the optimum near zero field with f_A,
    the detuning and the field at the values below, and R = 0.3"""
    jobs = []
    for fA in (150.0, 190.0, 230.0, 280.0):
        for D in (30.0, 50.0):
            for B in (0.06, 25.0):
                x = list(starts("D2")["low"])
                x[0], x[4], x[5], x[6] = np.log10(D), fA, np.log10(0.3), B
                jobs.append((len(jobs), x))
    with Pool(WORKERS) as pool:
        O.save(RESULTS, "mirrored.json", dict(searches=pool.map(_mirrored, jobs, chunksize=1)))


# single features of the D2 line left out: (name, the excited levels F' left out, the transitions left out, the tensor light shift)
CYCLING = (((2, -2), (3, -3)),)
CASES = (("every coupling", (), (), "diagonal"), ("F' = 0", (0,), (), "diagonal"), ("F' = 1", (1,), (), "diagonal"), ("F' = 3", (3,), (), "diagonal"),
         ("|2,-2> -> |3',-3>", (), CYCLING, "diagonal"), ("tensor light shift", (), (), "off"))


def _quick(p, s, levels=MINIMA_LEVELS, nodes=MINIMA_NODES):
    """<n> after 10 ms at the settings s, tones included, with the quick evolution"""
    L = p.build(s, levels, nodes)
    return float(MF.occupation(L, L.evolve_quick(p.initial(L, "default"), MF.TIME_US)))


def _without(job):
    """<n> after 10 ms on the D2 line with one feature left out: the tones held at those of the whole model (frozen), or set again by the same
    coordinates in the model without the feature"""
    x, (name, levels, pairs, tensor), frozen = job
    x = np.array(x, float)
    s = problem("D2").held(x, x[6])
    q = problem("D2", tensor)
    d1.EXCITED_OFF, d1.COUPLINGS_OFF = levels, pairs
    try:
        return _quick(q, s if frozen else q.settings(x))
    except (LB.SolverError, ValueError):
        return None
    finally:
        d1.EXCITED_OFF, d1.COUPLINGS_OFF = (), ()


def _whole_tensor(job):
    """<n> after 10 ms with the full tensor light shift, the tones held at those of the block model or set again"""
    x, frozen = job
    s = problem("D2").held(np.array(x, float), x[6])
    q = problem("D2", "full")
    return _quick(q, s if frozen else q.settings(np.array(x, float)), MINIMA_LEVELS, SWEEP_NODES)


def couplings():
    """the D2 line at its two optima with single features left out (CASES), the tones held or set again, and with the full tensor light shift"""
    jobs = [(starts("D2")[f], case, frozen) for f in ("low", "high") for case in CASES for frozen in (True, False)]
    with Pool(WORKERS) as pool:
        n = pool.map(_without, jobs, chunksize=1)
        n += pool.map(_whole_tensor, [(starts("D2")[f], frozen) for f in ("low", "high") for frozen in (True, False)], chunksize=1)
    keys = [(f, case[0], "frozen" if frozen else "set again") for f in ("low", "high") for case in CASES for frozen in (True, False)]
    keys += [(f, "full", "frozen" if frozen else "set again") for f in ("low", "high") for frozen in (True, False)]
    O.save(RESULTS, "couplings.json", dict(rows=[dict(optimum=k[0], left_out=k[1], tones=k[2], n_10ms=v) for k, v in zip(keys, n)]))


EMPTYING_US = 200.0
EMPTYING = (("D1", "nothing", (), "diagonal"), ("D2", "nothing", (), "full"), ("D2", "F' = 3", (3,), "full"), ("D2", "mixing by the tensor shift", (), "diagonal"),
            ("D2", "F' = 0, 1 and 3", (0, 1, 3), "full"))


def _emptying(job):
    """the probability that an atom prepared in the ground sublevel g and the axial ground level, on the axis, has left g after EMPTYING_US, with one feature of the line left
    out and the tones held at those of the whole model"""
    line, x, g, levels, tensor = job
    x, q = np.array(x, float), problem(line, tensor)
    s = problem(line, "full" if line == "D2" else "diagonal").held(x, x[6])
    q.coherent = True                                          # the coherent model with either form of the tensor term
    q._models.clear()
    d1.EXCITED_OFF = levels
    try:
        L = q.build(s, 8, SWEEP_NODES)
    finally:
        d1.EXCITED_OFF = ()
    model = q.model_at(s.B_G)
    return 1.0 - float(MF.ground_populations(model, MF.internal_populations(L, L.evolve_quick(model.start(L, 1e-3, g), EMPTYING_US)))[g])


def emptying():
    clouds = O.load(RESULTS, "cloud.json")["points"]
    rows = [dict(line=line, left_out=name, sublevel=g) for line, name, _, _ in EMPTYING for g in ((1, -1), (1, 0))]
    jobs = [(line, clouds["D1" if line == "D1" else "D2 low"]["x"], g, levels, tensor) for line, _, levels, tensor in EMPTYING for g in ((1, -1), (1, 0))]
    with Pool(min(WORKERS, len(jobs))) as pool:
        out = pool.map(_emptying, jobs, chunksize=1)
    O.save(RESULTS, "emptying.json", dict(time_us=EMPTYING_US, rows=[dict(r, leaves=v) for r, v in zip(rows, out)]))


RF_STEPS_KHZ = [float(v) for v in range(-40, 41, 5)]


def _rf(job):
    """<n> after 10 ms with the two radio frequencies of the modulators moved, everything else held: the EOM by e and the shift f_A by a (kHz)"""
    line, x, e, a = job
    p = problem(line)
    x = np.array(x, float)
    s = p.held(x, x[6])
    move = {"control": 0.0, "probe": e + a, "F = 1 repumper": e, "F = 2 repumper": a}
    tones = tuple(d1.Tone(t.name, t.f_MHz + 1e-3 * move[t.name], t.q, t.direction, t.rabi0_MHz) for t in s.fixed)
    return _quick(p, type(s)(**{**{f.name: getattr(s, f.name) for f in dataclasses.fields(s)}, "fixed": tones}), SWEEP_LEVELS, SWEEP_NODES)


def rf():
    """the steps of the two radio frequencies at the optimum near zero field of each line (_rf)"""
    grid = [(e, a) for e in RF_STEPS_KHZ for a in RF_STEPS_KHZ]
    with Pool(WORKERS) as pool:
        out = {line: pool.map(_rf, [(line, starts(line)["low"], e, a) for e, a in grid], chunksize=4) for line in LINES}
    n = len(RF_STEPS_KHZ)
    O.save(RESULTS, "rf.json", dict(steps_kHz=RF_STEPS_KHZ, levels=SWEEP_LEVELS, n_10ms={line: np.reshape(v, (n, n)).tolist() for line, v in out.items()}))


def _check(job):
    """one evaluation of the validation at an optimum: (line, optimum, model, levels, nodes, order of the quick evolution or None for the
    evolution of chapter 7)"""
    line, f, kind, levels, nodes, order = job
    x = np.array(starts(line)[f], float)
    p = problem(line, "full" if kind == "tensor" else "diagonal")
    p.coherent = kind == "coherent"
    p._models.clear()
    s = p.settings(x)
    L = p.build(s, levels or p.N, nodes)
    start = p.initial(L, "default")
    rho = L.evolve(start, [MF.TIME_US], gamma=0.1 * MF.TIME_US)[0] if order is None else L.evolve_quick(start, MF.TIME_US, order=order)
    return MF.occupation(L, rho)


def validation():
    """the quick evolution, the axial levels, the nodes of the emission pattern and the coherent model against the evolution of chapter 7 on all
    its levels, at the two optima of each line"""
    cases = [("evolution of chapter 7, all levels", "block", None, 8, None), ("quick, 28 levels", "block", 28, 8, 6),
             ("quick, 28 levels, order 8", "block", 28, 8, 8), ("quick, 16 levels, 4 nodes", "block", 16, 4, 6),
             ("quick, 12 levels, 4 nodes", "block", 12, 4, 6), ("coherent model, 12 levels, 4 nodes", "coherent", 12, 4, 6)]
    keys = [(line, f, c) for line in LINES for f in ("low", "high") for c in cases]
    jobs = [(line, f) + c[1:] for line, f, c in keys]
    keys += [("D2", f, ("full tensor, %d levels, 4 nodes" % n,)) for f in ("low", "high") for n in (12, 16)]
    jobs += [("D2", f, "tensor", n, 4, 6) for f in ("low", "high") for n in (12, 16)]
    with Pool(WORKERS) as pool:
        out = pool.map(_check, jobs, chunksize=1)
    O.save(RESULTS, "validation.json", dict(rows=[dict(line=k[0], optimum=k[1], case=k[2][0], n_10ms=v) for k, v in zip(keys, out)]))


# the polarizabilities at 1064 nm (a.u.) of the test of the atomic data: one standard deviation of the sum over states with the uncertainties of
# [Arora], and the values that meet the measured ratios alpha_2 / (alpha_0 - alpha_g) = -0.312 and (alpha(5P1/2) - alpha_g) / (alpha_0 -
# alpha_g) = 1.054 of 5P3/2 and the ground state [A. Neuzner et al., Phys. Rev. A 92, 053842 (2015)], with alpha(5P1/2) kept
_G, _P, _S = KC.ALPHA_5S_1064, KC.ALPHA_5P12_1064, KC.ALPHA0_5P32_1064
ATOMIC_DATA = (("nominal", {}), ("α₀ + 2.6", dict(ALPHA0_5P32_1064=_S + 2.6)), ("α₀ − 2.6", dict(ALPHA0_5P32_1064=_S - 2.6)),
               ("α₂ + 1.2", dict(ALPHA2_5P32_1064=KC.ALPHA2_5P32_1064 + 1.2)), ("α₂ − 1.2", dict(ALPHA2_5P32_1064=KC.ALPHA2_5P32_1064 - 1.2)),
               ("measured ratios", dict(ALPHA0_5P32_1064=_G + (_P - _G) / 1.054, ALPHA2_5P32_1064=-0.312 * (_P - _G) / 1.054)))


def _atomic(job):
    """<n> after 10 ms at an optimum of the D2 line with the full tensor light shift and other polarizabilities, the tones held at those of the
    nominal values or set again"""
    f, change, frozen = job
    x = np.array(starts("D2")[f], float)
    s = problem("D2").held(x, x[6])
    before = {name: getattr(KC, name) for name in change}
    for name, value in change.items():
        setattr(KC, name, value)
    try:
        q = problem("D2", "full")
        return _quick(q, s if frozen else q.settings(x), TENSOR_LEVELS, SWEEP_NODES)
    finally:
        for name, value in before.items():
            setattr(KC, name, value)


def atomic_data():
    """the two optima of the D2 line with the polarizabilities of ATOMIC_DATA"""
    keys = [(f, name, frozen) for f in ("low", "high") for name, _ in ATOMIC_DATA for frozen in (True, False)]
    with Pool(WORKERS) as pool:
        n = pool.map(_atomic, [(f, dict(ATOMIC_DATA)[name], frozen) for f, name, frozen in keys], chunksize=1)
    O.save(RESULTS, "atomic_data.json", dict(rows=[dict(optimum=k[0], case=k[1], tones="frozen" if k[2] else "set again", n_10ms=v)
                                                   for k, v in zip(keys, n)]))


# the moving cloud ------------------------------------------------------------------------------------------------------------------------------
QUICK9 = dict(quick=True, levels=16, radii=10, m=16, nodes=4)      # chapter 9's model for the searches (core.orbits.OrbitProblem.variant)
CLOUD_MOVE = (-0.0825, 0.2136, 98.6, -18.0, 18.75, 0.0, -0.0039)     # from the optimum of D1 on the axis (chapter 7) to that of its cloud (chapter 9)
MAP_COUNT, FINAL_COUNT = 2200, 20000                                # trajectories of a candidate, and of a result
CAMPAIGN = "chapter 11"


def quick9(line):
    """the problem of chapter 9 on the line with the numerical parameters of a search, in the block model"""
    return EN.problem(line, "diagonal").variant(**QUICK9)


def log_n9(p, x):
    try:
        n = p.after(p.settings(x))[0]
        return float(np.log(n)) if n > 0 else SE.BAD
    except (LB.SolverError, ValueError, FloatingPointError, np.linalg.LinAlgError):
        return SE.BAD


def _cloud_search(job):
    """one search of the cloud in chapter 9's model, one evaluation after the other, so that the searches share the cores: (line, name, start,
    range of the field, rounds), saved in UNITS as it ends"""
    line, name, x0, (lo, hi), rounds = job
    path = os.path.join(UNITS, "cloud_%s_%s.json" % (line, name))
    if os.path.exists(path):
        with open(path, encoding="utf-8") as fh:
            return json.load(fh)
    p = quick9(line)
    low, high = list(p.lower), list(p.upper)
    low[6], high[6] = lo, hi
    x, fx, r = SE.model_search(lambda y: log_n9(p, y), x0, p.steps, low, high, rounds=rounds, tol=0.02)
    out = dict(line=line, start=name, x0=list(map(float, x0)), x=x.tolist(), n_10ms=float(np.exp(fx)), evaluations=r["evaluations"], rounds=r["rounds"],
               path=r["path"])
    with open(path + ".tmp", "w", encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh)
    os.replace(path + ".tmp", path)
    return out


def cloud_search():
    """the searches of the moving cloud: on each line from every refined minimum of the axis, as it is and moved as the optimum of D1 moved from
    the axis to its cloud. All of them run at once"""
    os.makedirs(UNITS, exist_ok=True)
    jobs = []
    for q in O.load(RESULTS, "minima.json")["minima"]:
        if q["window_G"][1] <= 0:                               # the fields against the clock states cool several times worse on the axis
            continue
        for moved in (True, False):
            x0 = np.array(q["x"]) + (np.array(CLOUD_MOVE) if moved else 0.0)
            jobs.append((q["line"], "%s_%s" % ("low" if q["window_G"][1] <= 8 else "top" if q["window_G"][0] >= 33 else "high", "moved" if moved else "axis"), x0, tuple(q["window_G"]), 10))
    with Pool(min(WORKERS, len(jobs))) as pool:
        out = list(pool.imap_unordered(_cloud_search, jobs))
    O.save(RESULTS, "cloud_search.json", dict(numerics=QUICK9, searches=sorted(out, key=lambda q: (q["line"], q["n_10ms"]))))


ROUND = (0, 1, 2, 3, 6)                                              # the settings of the round of the trajectories: all but f_A and R, as in chapter 10
ROUND_STEP = (0.05, 0.07, 10.0, 10.0, None, None, None)                 # its steps, those of chapter 10. The field steps by a tenth of itself


def _unit(name, compute):
    """the value of a part of a stage, read from UNITS when it exists there, or computed and written there"""
    os.makedirs(UNITS, exist_ok=True)
    path = os.path.join(UNITS, name + ".json")
    if os.path.exists(path):
        with open(path, encoding="utf-8") as fh:
            return json.load(fh)
    value = compute()
    with open(path + ".tmp", "w", encoding="utf-8", newline="\n") as fh:
        json.dump(value, fh)
    os.replace(path + ".tmp", path)
    return value


def _slim(s):
    """a summary of core.ensemble without its joint record"""
    return {k: v for k, v in s.items() if k != "joint"}


SCAN_G = (0.0, 0.03, 0.12, 0.25)                 # near zero field the whole tensor light shift may move the best field of the D2 line: tried with its best low end


def candidates(line):
    """the starts of the trajectories on a line: the two best ends of cloud_search in each region of the field, on the D1 line the optimum of chapter 10,
    and on the D2 line its optima on the axis and the best end near zero field at the fields of SCAN_G"""
    q = [r for r in O.load(RESULTS, "cloud_search.json")["searches"] if r["line"] == line]
    out = [("chapter 10", O.load(os.path.join(os.path.dirname(HERE), "10_trajectories", "results"), "optimum.json")["refinement"]["x"])] if line == "D1" else []
    for f in ("low", "high", "top"):
        out += [(r["start"], r["x"]) for r in [r for r in q if r["start"].startswith(f)][:2]]
    if line == "D2":
        out += [("%s, axis" % ("low" if r["x"][6] < 8 else "high"), r["x"]) for r in O.load(RESULTS, "minima.json")["minima"]
                if r["line"] == line and r["window_G"][0] >= 0]
        x = next(x for name, x in out if name.startswith("low"))
        out += [("low, %g G" % B, list(x[:6]) + [B]) for B in SCAN_G]
    return out


def cloud_screen():
    """MAP_COUNT quantum trajectories at each of the candidates: the D1 line in the block model, which is complete there, and the D2 line with the whole
    tensor light shift of its excited level"""
    rows = []
    with Pool(WORKERS) as pool:
        for line in LINES:
            def compute():
                here = candidates(line)
                res = EN.evaluate(EN.problem(line), [np.array(x) for _, x in here], MAP_COUNT, CAMPAIGN, pool)
                return [dict(line=line, name=name, x=list(map(float, x)), **_slim(s)) for (name, x), s in zip(here, res)]
            rows += _unit("cloud_screen_%s" % line, compute)
    O.save(RESULTS, "cloud_screen.json", dict(count=MAP_COUNT, rows=rows))


REGIONS = (("D1", "high"), ("D2", "high"))                # the clouds searched here. That of D1 near zero field is chapter 10's, that of D2 is cloud_low()
ROUNDS = 2


def cloud_round(regions=REGIONS):
    """rounds of the trajectories around the best candidate of each region of the field: the two neighbors of each setting of ROUND, then the joint step
    of core.search, all on the same atoms with the same random numbers. The search moves to the lowest point when it lies below the center by more than
    the standard error of the paired difference, and ends after ROUNDS rounds or when it stays"""
    rows = O.load(RESULTS, "cloud_screen.json")["rows"]
    out = {}
    with Pool(WORKERS) as pool:
        for line, f in regions:
            p = EN.problem(line)
            here = [r for r in rows if r["line"] == line and r["name"].startswith(("low",) if f == "low" else ("high", "top"))]
            x, path = np.array(min(here, key=lambda r: r["n_window"])["x"]), []
            for k in range(ROUNDS):
                h = np.array([max(0.1 * abs(x[6]), 0.01) if i == 6 else (ROUND_STEP[i] or 0.0) for i in range(7)])

                def compute():
                    points = [x] + [p.clip(x + s * h[i] * np.eye(7)[i]) for i in ROUND for s in (-1, 1)]
                    res = EN.evaluate(p, points, MAP_COUNT, CAMPAIGN, pool, keep=True)
                    v = [np.log(r["n_window"]) for r, _ in res]
                    d = np.zeros(7)
                    for j, i in enumerate(ROUND):
                        d[i] = SE.shares(v[0], v[1 + 2 * j], v[2 + 2 * j])
                    joint = [p.clip(x + a * d * h) for a in (1.0, 0.5)]
                    small = dict(EN.FAST_TENSOR, batch=450) if p.tensor == "full" else None         # few points: smaller batches keep every process busy
                    res += EN.evaluate(p, joint, MAP_COUNT, CAMPAIGN, pool, keep=True, numerics=small)
                    best = min(range(len(res)), key=lambda q: res[q][0]["n_window"])
                    levels = (EN.FAST_TENSOR if p.tensor == "full" else EN.FAST)["levels"]
                    gain, error = EN.paired(EN.cloud(MAP_COUNT, CAMPAIGN, levels), res[best][1], res[0][1], res[0][0]["times_us"], window=True)
                    return dict(steps=h.tolist(), share=d.tolist(), best=best, difference=gain, difference_sem=error,
                                points=[dict(x=y.tolist(), **_slim(r)) for y, (r, _) in zip(points + joint, res)])
                q = _unit("cloud_round_%s_%s_%d" % (line, f, k), compute)
                path.append(q)
                if q["best"] == 0 or q["difference"] > -q["difference_sem"]:
                    break
                x = np.array(q["points"][q["best"]]["x"])
            out["%s %s" % (line, f)] = dict(x=x.tolist(), rounds=path)
    O.save(RESULTS, "cloud_round.json", dict(count=MAP_COUNT, regions=out))


LOW_G, LOW_EPSILON_KHZ, LOW_DELTA_KHZ, LOW_RATIO = (0.064, 0.1), (0.0, 40.0, 80.0), (-40.0, 20.0), (-1.3, -1.1)      # the map of cloud_low()
LOW_STEPS, LOW_ROUNDS = (0.08, 0.12, 30.0, 30.0, 20.0, 0.0), 4


def cloud_low():
    """the moving cloud of the D2 line near zero field. The tensor light shift mixes there |2',0> with |2',-2> and |2',+2>, and the control shifts |2,+1> through three
    excited eigenstates in place of one, so that the ends of the block model are no starts. The search begins with the whole term: 600 trajectories at each point of a map
    around the optimum of one atom on the axis, with R at its bound, and then rounds of core.ensemble.search_rounds"""
    from itertools import product
    from core import pumping as PU                                  # its problem has the ninth coordinate, the pump, which is off here
    p = PU.PumpProblem("D2", "eom")
    axis = next(q["x"] for q in O.load(RESULTS, "minima.json")["minima"] if q["line"] == "D2" and 0 <= q["window_G"][0] < 8)
    points = []
    for B, e, d, r in product(LOW_G, LOW_EPSILON_KHZ, LOW_DELTA_KHZ, LOW_RATIO):
        x = PU.without(axis)
        x[6], x[5], x[2], x[3], x[1] = B, np.log10(0.5), e, d, r
        points.append(x)
    with Pool(WORKERS) as pool:
        def compute():
            res = []
            for k in range(0, len(points), 5):
                res += EN.evaluate(None, [(p, x) for x in points[k:k + 5]], 600, "d2 low coarse", pool, numerics=EN.FAST_TENSOR)
            return [dict(x=x.tolist(), n_window=s["n_window"], sem=s["sem_window"], lost=s["lost_10ms"], home=s["ground"]["1,-1"]["pop"], zero=s["ground"]["1,+0"]["pop"]) for x, s in zip(points, res)]
        rows = _unit("cloud_low_map", compute)
        x = np.array(min(rows, key=lambda r: r["n_window"])["x"])
        steps = np.array(LOW_STEPS + (0.4 * abs(x[6]), 1.0, 1.0))
        q = EN.search_rounds([p], x, steps, (0, 1, 2, 3, 6), MAP_COUNT_LOW, "d2 low search", pool, EN.FAST_TENSOR, LOW_ROUNDS, lambda k, f: _unit("cloud_low_round_%d" % k, f), p.accepts)
    O.save(RESULTS, "cloud_low.json", dict(count=MAP_COUNT_LOW, map_count=600, map=rows, x=q["x"][:7], rounds=q["rounds"]))


TENSOR_COUNT, MAP_COUNT_LOW = 4000, 1100
NUMERICS_COUNT, CHAPTER10 = 2200, dict(nodes=128, levels=32, step_us=1.0, batch=550)     # the tests of core.ensemble.FAST and FAST_TENSOR on the D2 line
FINER = dict(nodes=60, levels=20, step_us=1.0, batch=550)


def cloud_final():
    """FINAL_COUNT trajectories at the optimum of chapter 10 and at the ends of cloud_round, and TENSOR_COUNT at the best end of the searches of the block
    model near zero field, in that model and with the whole tensor light shift. best names the lower cloud of each line"""
    points = {"D1": ("D1", candidates("D1")[0][1])}
    points.update({name: (name[:2], q["x"]) for name, q in O.load(RESULTS, "cloud_round.json")["regions"].items()})
    points["D2 low"] = ("D2", O.load(RESULTS, "cloud_low.json")["x"])
    out = {}
    with Pool(WORKERS) as pool:
        for name, (line, x) in points.items():
            p = EN.problem(line)
            out[name] = _unit("cloud_final_%s" % name.replace(" ", "_"), lambda: dict(
                line=line, x=list(map(float, x)), settings=p.describe(p.settings(np.array(x))),
                cloud=EN.evaluate(p, [np.array(x)], FINAL_COUNT, CAMPAIGN + " final", pool)[0]))
        x = next(x for name, x in candidates("D2") if name.startswith("low"))
        block, full = _unit("cloud_block_D2", lambda: [_slim(EN.evaluate(EN.problem("D2", tensor), [np.array(x)], TENSOR_COUNT, CAMPAIGN + " tensor", pool,
                                                                         numerics=EN.FAST_TENSOR)[0]) for tensor in ("diagonal", "full")])
    best = {line: min((k for k in out if k.startswith(line)), key=lambda k: out[k]["cloud"]["n_10ms"]) for line in LINES}
    O.save(RESULTS, "cloud.json", dict(count=FINAL_COUNT, tensor_count=TENSOR_COUNT, points=out, best=best, block_model=dict(x=list(map(float, x)), block=block, full=full)))
    cloud_numerics()
    q = out[best["D2"]]["cloud"]                                  # the row of the chapter on the README
    O.save(RESULTS, "headline.json", dict(n_10ms=q["n_10ms"], sem=q["sem"], P0_10ms=q["P0"], start="default", what="D2 line, moving cloud"))


def cloud_numerics():
    """the numerical parameters of the clouds on the D2 line against finer ones, on the same atoms: in the block model those of chapter 10, and with the whole tensor
    light shift FINER, at the cloud of the line at high field"""
    q = O.load(RESULTS, "cloud.json")
    tests = (("block model", "diagonal", q["block_model"]["x"], EN.FAST, CHAPTER10), ("whole tensor", "full", q["points"]["D2 high"]["x"], EN.FAST_TENSOR, FINER))
    out = {}
    for name, tensor, x, fast, fine in tests:
        def compute():
            with Pool(min(WORKERS, 4)) as pool:                 # up to a gigabyte for each process
                (a, ra), (b, rb) = (EN.evaluate(EN.problem("D2", tensor), [np.array(x)], NUMERICS_COUNT, CAMPAIGN + " numerics", pool, numerics=n, keep=True)[0]
                                    for n in (fast, fine))
            d, e = EN.paired(EN.cloud(NUMERICS_COUNT, CAMPAIGN + " numerics", fast["levels"]), rb, ra, a["times_us"], window=True)
            return dict(fast=_slim(a), fine=_slim(b), window_difference=d, window_difference_sem=e, x=list(map(float, x)))
        out[name] = _unit("cloud_numerics_%s" % tensor, compute)
    O.save(RESULTS, "cloud_numerics.json", dict(count=NUMERICS_COUNT, tests=out))


FIELD_ERRORS_G = {"D1": (-0.04, -0.02, -0.01, 0.01, 0.02, 0.04), "D2 low": (-0.04, -0.02, -0.01, 0.01, 0.02, 0.04),
                  "D1 high": (-1.0, -0.3, 0.3, 1.0), "D2 high": (-1.0, -0.3, 0.3, 1.0)}
FIELD_ERROR_COUNT = {"D1": 4400, "D2": 2200}


def cloud_field():
    """the clouds of cloud_final() while the field along the fiber differs from its value by each of FIELD_ERRORS_G and every tone keeps its frequency and power:
    FIELD_ERROR_COUNT trajectories each, on the same atoms with the same random numbers, and the paired change of the mean <n> between 7 and 10 ms"""
    from core import pumping as PU                                  # its problem holds the tones while the field moves. The pump is off
    out = {}
    with Pool(WORKERS) as pool:
        for name, q in O.load(RESULTS, "cloud.json")["points"].items():
            line, x = q["line"], PU.without(q["x"])

            def compute():
                errors, count = (0.0,) + FIELD_ERRORS_G[name], FIELD_ERROR_COUNT[line]
                res = EN.evaluate(None, [(PU.PumpProblem(line, field_error_G=e), x) for e in errors], count, CAMPAIGN + " field", pool, keep=True)
                cld = EN.cloud(count, CAMPAIGN + " field", (EN.FAST_TENSOR if line == "D2" else EN.FAST)["levels"])
                rows = []
                for e, (s, arrays) in zip(errors, res):
                    d, sem = EN.paired(cld, arrays, res[0][1], np.array(s["times_us"]), window=True)
                    rows.append(dict(error_G=e, difference=d, difference_sem=sem, **_slim(s)))
                return rows
            out[name] = _unit("cloud_field_%s" % name.replace(" ", "_"), compute)
    O.save(RESULTS, "cloud_field.json", dict(count=FIELD_ERROR_COUNT, clouds=out))


BEYOND_G, BEYOND_RANGE_G = (45.0, 50.0, 55.0, 60.0, 65.0), 80.0          # below 71 G, where |2',0> and |1',0> of the D2 line exchange their names at the antinode
BEYOND_COUNT = {"D1": 4400, "D2": 1100}


def _wider(p):
    """the problem p with the field within +-BEYOND_RANGE_G"""
    p.B_RANGE_G, p.lower[6], p.upper[6] = BEYOND_RANGE_G, -BEYOND_RANGE_G, BEYOND_RANGE_G
    return p


def _beyond(job):
    """one search of the axis at a held field in the block model: (line, field, coordinates of the start). <n> holds every axial level"""
    line, B, x0 = job
    p, x0 = _wider(problem(line)), np.array(x0, float)
    x0[6] = B
    x, _, r = SE.model_search(lambda y: log_n(p, y), x0, p.steps, p.lower, p.upper, rounds=12, free=SEARCHED)
    return dict(line=line, B_G=B, x=x.tolist(), n_10ms=float(np.exp(log_n(p, x, p.N))), evaluations=r["evaluations"])


def beyond():
    """fields above the 50 G of the searches. On the axis each of BEYOND_G is searched from the points of the sweep at 45 and 50 G, and the lower end is kept. The clouds
    at high field are followed to these fields with their other settings held and the tones referred to the transitions at each field. The D2 line has two minima on the
    axis, and its cloud is followed from the settings of both"""
    rows = O.load(RESULTS, "sweep.json")["lines"]
    jobs = [(line, B, r["x"]) for line in LINES for B in BEYOND_G for r in rows[line] if r["B_G"] in (45.0, 50.0)]
    clouds, top = O.load(RESULTS, "cloud.json")["points"], next(q for q in O.load(RESULTS, "minima.json")["minima"] if q["line"] == "D2" and q["window_G"][0] >= 33)
    with Pool(WORKERS) as pool:
        ends = _unit("beyond_axis", lambda: pool.map(_beyond, jobs, chunksize=1))
        axis = [min((q for q in ends if (q["line"], q["B_G"]) == (line, B)), key=lambda q: q["n_10ms"]) for line in LINES for B in BEYOND_G]
        out = {}
        for name, line, x0 in (("D1 high", "D1", clouds["D1 high"]["x"]), ("D2 high", "D2", clouds["D2 high"]["x"]), ("D2 top", "D2", top["x"])):
            p, points = _wider(EN.problem(line)), []
            for B in sorted({float(x0[6]), *BEYOND_G}):
                x = np.array(x0, float)
                x[6] = B
                points.append(x)
            out[name] = _unit("beyond_%s" % name.replace(" ", "_"), lambda: [
                dict(line=line, B_G=float(x[6]), x=x.tolist(), **_slim(s)) for x, s in zip(points, EN.evaluate(p, points, BEYOND_COUNT[line], CAMPAIGN + " beyond", pool))])
    O.save(RESULTS, "beyond.json", dict(count=BEYOND_COUNT, levels=SWEEP_LEVELS, axis=axis, clouds=out))


STAGES = dict(block=block, sweep=sweep, tensor=tensor, minima=minima, random=random_starts, mirrored=mirrored, couplings=couplings, emptying=emptying, rf=rf, validation=validation, atomic_data=atomic_data,
              cloud_search=cloud_search, cloud_screen=cloud_screen, cloud_round=cloud_round, cloud_low=cloud_low, cloud_final=cloud_final, cloud_numerics=cloud_numerics,
              cloud_field=cloud_field, beyond=beyond)

if __name__ == "__main__":
    if sys.argv[1:] in (["-h"], ["--help"]):
        sys.exit(print(__doc__))
    for name in sys.argv[1:] or list(STAGES):
        print(name, flush=True)
        STAGES[name]()
