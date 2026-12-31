"""The optimization of the settings from chapter 2 on, shared by these chapters, so that every one of them optimizes, maps, scans and
validates in the same way and writes the same results files:

    run_optimum(problem, start)     optimum*.json      the settings that minimize <n> after 10 ms, found by a parallel pattern search from
                                                       the given point; <n>(t), the axial distribution at a few times, the internal
                                                       populations, and the tolerances in the common power and in the two-photon detuning
    run_map(problem)                map.json           <n> after 10 ms and stationary over the detuning and the probe ratio around the
                                                       optimum, the other coordinates held
    run_validation(problem, start)  validation*.json   the convergence in the axial levels, the emission pattern and the Krylov dimension
    run_transfer(problem)           transfer.json      <n> after 10 ms from each start at the settings of the default optimum

A problem (core.threelevel.LambdaProblem, core.d1.IndependentProblem, core.d1.CombProblem) couples a model to its settings, the coordinates in
which they are searched and the axial motion: problem.settings(x) returns the settings at the coordinates x, problem.build(s, N) the
generator, problem.initial(L, start) the initial state of a start of config.py, and problem.N the number of axial levels kept. The default
start writes the files above, the others optimum_colder.json, and so on (core.optimize.filename). RUN_WORKERS sets the number of processes
(default 8).
"""
import os
import sys
import time
from multiprocessing import Pool
import numpy as np
from . import motion as MO, threelevel as T, lindblad as LB, optimize as O, structure

WORKERS = O.WORKERS
N_STATIONARY = 20
SHIFT_US = 1.0e3
BAD = 10.0                                                       # log <n> returned for a point where the model refuses or the solver fails
TIME_US = T.T_COOL_US


def _blocks(L):
    return L.n if isinstance(L.n, list) else [L.n]


def occupation(L, x):
    """<n> of the atoms still trapped: the mean index of the axial level"""
    pops = L.populations(x)
    n = np.concatenate([np.tile(np.arange(L.N), nb) for nb in _blocks(L)])
    return float(pops @ n / pops.sum())


def motional_populations(L, x):
    pops, out, i = L.populations(x), np.zeros(L.N), 0
    for nb in _blocks(L):
        out += pops[i:i + nb * L.N].reshape(nb, L.N).sum(axis=0)
        i += nb * L.N
    return out / out.sum()


def internal_populations(L, x):
    """the population of each internal state of each block, normalized to the atoms still trapped. For the one density matrix of
    core.d1.CoherentModel, the populations of its sublevels in the groups of L.sublevel_groups: the blocks of the block model in their
    order, then the single ground sublevels, then the excited sublevels outside the blocks"""
    pops, out, i = L.populations(x), [], 0
    for nb in _blocks(L):
        out.append(pops[i:i + nb * L.N].reshape(nb, L.N).sum(axis=1))
        i += nb * L.N
    if hasattr(L, "sublevel_groups"):
        out = [out[0][idx] for idx in L.sublevel_groups]
    tot = sum(o.sum() for o in out)
    return [o / tot for o in out]


def _moving(problem):
    """whether the problem is a cloud with the radial motion of its atoms (core.orbits), which computes its own results"""
    return getattr(problem, "quasistatic", False)


def _cloud(problem, start):
    """the sites and weights of a cloud (core.cloud) for the start, or None for an atom on the axis"""
    c = getattr(problem, "cloud", None)
    return None if c is None else c[start]


def _local_N(problem, site, N, cap=False):
    """the number of levels of a site for a number N asked of the cloud: as many fewer than the site keeps as N is below problem.N, or N
    itself capped by the site, for a fixed number such as that of the stationary state"""
    if N is None:
        return None
    return min(N, site.N) if cap else site.N - (problem.N - N)


def after(problem, s, N=None, start="default", nodes=None, m=LB.KRYLOV_DIM, t_us=TIME_US):
    """<n> after the time t from the named start, and the fraction of atoms lost; for a cloud, the mean over the atoms still trapped"""
    if _moving(problem):
        return problem.variant(**{k: v for k, v in dict(levels=N, nodes=nodes, m=m).items() if v is not None}).after(s, start, t_us)
    c = _cloud(problem, start)
    if c is not None:
        out = np.array([after(site, s, _local_N(problem, site, N), start, nodes, m, t_us) for site in c["sites"]])
        kept = c["weights"] * (1 - out[:, 1])
        return float(kept @ out[:, 0] / kept.sum()), float(c["weights"] @ out[:, 1])
    L = problem.build(s, N or problem.N, nodes)
    x = L.evolve(problem.initial(L, start), [t_us], gamma=0.1 * t_us, m=m)[0]
    return occupation(L, x), 1 - float(np.real(L.trace(x)))


def stationary(problem, s, N=N_STATIONARY, start="default"):
    """<n> in the (quasi-)stationary state and the loss rate (1/s); for a cloud, the means over the sites of the cloud of the start, with
    its initial weights (the quasi-stationary state of each site, which a site with losses only approaches)"""
    if _moving(problem):
        return problem.stationary(s, start)
    c = _cloud(problem, start)
    if c is not None:
        out = np.array([stationary(site, s, _local_N(problem, site, N, cap=True)) for site in c["sites"]])
        return float(c["weights"] @ out[:, 0]), float(c["weights"] @ out[:, 1])
    L = problem.build(s, N)
    x = L.stationary(problem.initial(L, "default"), SHIFT_US)
    return occupation(L, x), L.loss_rate * 1e6


def evolution(problem, s, times_us, start="default", kept=False, tol=1e-5, pool=None):
    """<n>(t), the axial populations and the internal populations at the given times (t > 0), and with kept the fraction of atoms still
    trapped; for a cloud, the means over the atoms of its sites still trapped, as in after(), the axial populations of each site padded
    to problem.N levels, so that <n>, the populations and the internal populations describe the same atoms. tol is that of the Krylov
    spaces (core.lindblad evolve_many), and a pool computes the sites of a cloud in parallel"""
    if _moving(problem):
        return problem.evolution(s, times_us, start, kept)
    c = _cloud(problem, start)
    if c is not None:
        jobs = [(site, s, times_us, start, tol) for site in c["sites"]]
        parts = pool.map(_site_evolution, jobs, chunksize=1) if pool is not None else [_site_evolution(j) for j in jobs]
        w = c["weights"]
        trapped = np.asarray(w)[:, None] * np.array([p[3] for p in parts])                     # the weight of each site's atoms still trapped
        n_t = list(np.einsum("kt,kt->t", trapped, np.array([p[0] for p in parts])) / trapped.sum(axis=0))
        pad = lambda v: np.pad(np.array(v), (0, problem.N - len(v)))
        share = trapped / trapped.sum(axis=0)                     # each site's share of the atoms still trapped, at each time
        pops = [list(sum(share[k, t] * pad(p[1][t]) for k, p in enumerate(parts))) for t in range(len(times_us))]
        internal = [[list(sum(share[k, t] * np.array(p[2][t][b]) for k, p in enumerate(parts))) for b in range(len(parts[0][2][t]))]
                    for t in range(len(times_us))]
        return [float(v) for v in n_t], [[float(v) for v in row] for row in pops], internal
    L = problem.build(s, problem.N)
    states = L.evolve_many(problem.initial(L, start), times_us, per_decade=1, m=40, tol=tol)
    out = ([occupation(L, x) for x in states], [motional_populations(L, x).tolist() for x in states],
           [[p.tolist() for p in internal_populations(L, x)] for x in states])
    return out + ([float(np.real(L.trace(x))) for x in states],) if kept else out


def _site_evolution(args):
    site, s, times_us, start, tol = args
    return evolution(site, s, times_us, start, kept=True, tol=tol)


def _log_after(args):
    problem, x, start = args
    try:
        return float(np.log(after(problem, problem.settings(x), start=start)[0]))
    except (LB.SolverError, ValueError, FloatingPointError):          # core.d1.SecularError is a ValueError
        return BAD


def pattern_search(problem, x0, start, pool, max_iterations=60, scale=1.0, expand=1.0, state=None):
    """a parallel compass search on log <n> after 10 ms: at each iteration the 2n points x +- step_i e_i are evaluated together; the best
    replaces x if it lowers log <n> by more than 1e-4, and otherwise every step is halved, until each step is below its tolerance. With
    expand > 1, a move that repeats the previous one, along the same coordinate and in the same direction, doubles the step of that
    coordinate, up to expand times its initial value, so that a long valley is followed in few iterations. The coordinates listed in
    problem.frozen, if any, stay at their values in x0. With state, the path of a file, the search writes its state after every iteration
    and, started again with the same arguments, continues from the last one written, with the same result as a search never stopped"""
    import json
    x = np.array(x0, float)
    first = scale * np.array(problem.steps, float)
    steps = first.copy()
    free = [i for i in range(len(x)) if i not in getattr(problem, "frozen", ())]     # the coordinates searched; the others stay at x0
    key = [list(map(float, x)), float(scale), float(expand), int(max_iterations), str(start), code_hash(), repr(configuration(problem))]
    saved = None
    if state is not None and os.path.exists(state):
        with open(state, encoding="utf-8") as fh:
            saved = json.load(fh)
        if saved.get("key") != key:
            saved = None
    if saved is not None:
        x, fx, steps = np.array(saved["x"], float), saved["fx"], np.array(saved["steps"], float)
        evaluations, iterations, path, last = saved["evaluations"], saved["iterations"], [tuple(q) for q in saved["path"]], saved["last"]
    else:
        fx = pool.map(_log_after, [(problem, x, start)])[0]
        evaluations, iterations, path, last = 1, 0, [(x.tolist(), fx)], None

    def keep():
        if state is not None:                 # written whole, then renamed, so that a stop never leaves half a file
            with open(state + ".tmp", "w", encoding="utf-8", newline="\n") as fh:
                json.dump(dict(key=key, x=x.tolist(), fx=float(fx), steps=steps.tolist(), evaluations=evaluations, iterations=iterations,
                               path=[[list(map(float, p)), float(v)] for p, v in path], last=last), fh)
            os.replace(state + ".tmp", state)
    while iterations < max_iterations:
        iterations += 1
        cands = [problem.clip(x + sgn * steps[i] * np.eye(len(x))[i]) for i in free for sgn in (1, -1)]
        vals = [v if np.isfinite(v) else BAD for v in pool.map(_log_after, [(problem, c, start) for c in cands], chunksize=1)]
        evaluations += len(cands)
        k = int(np.argmin(vals))
        if vals[k] < fx - 1e-4:
            x, fx = cands[k], vals[k]
            path.append((x.tolist(), fx))
            i = free[k // 2]
            if k == last:
                steps[i] = min(2 * steps[i], expand * first[i])
            last = k
        else:
            steps = steps / 2
            last = None
        keep()
        if np.all(steps[free] < np.array(problem.tolerances)[free]):
            return x, fx, dict(evaluations=evaluations, iterations=iterations, converged=True, path=path)
    return x, fx, dict(evaluations=evaluations, iterations=iterations, converged=False, path=path)


def _saved_point(args):
    """function(job), written whole to path as soon as it ends with the key of what it depends on, and read back in place of being computed
    when path holds the same key, so that a stage stopped midway resumes with the points it had finished"""
    import json
    path, key, function, job = args
    if os.path.exists(path):
        with open(path, encoding="utf-8") as fh:
            saved = json.load(fh)
        if saved.get("key") == key:
            return saved["value"]
    value = json.loads(json.dumps(function(job), default=float))
    with open(path + ".tmp", "w", encoding="utf-8", newline="\n") as fh:
        json.dump(dict(key=key, value=value), fh)
    os.replace(path + ".tmp", path)
    return value


def _saved_map(directory, name, function, jobs, workers):
    """function over the jobs in a pool, each value saved in its own file under directory/name_points (_saved_point). The key of a point is
    the source of config.py and of every module of core, the configuration of the model (configuration), the Krylov dimension and the
    arguments of the job after the problem, so that a value computed otherwise is never read back"""
    import glob
    import hashlib
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    files = ["config.py"] + sorted(os.path.relpath(f, root).replace(os.sep, "/") for f in glob.glob(os.path.join(root, "core", "*.py"))
                                   if not os.path.basename(f).startswith("test_"))
    base = (code_hash(files), repr(configuration(jobs[0][0])), LB.KRYLOV_DIM)
    folder = os.path.join(directory, name + "_points")
    os.makedirs(folder, exist_ok=True)

    def plain(a):
        return np.asarray(a).tolist() if isinstance(a, np.ndarray) else a
    args = [(os.path.join(folder, "%04d.json" % k), hashlib.sha1(repr(base + tuple(plain(a) for a in j[1:])).encode()).hexdigest(), function, j)
            for k, j in enumerate(jobs)]
    with Pool(workers) as pool:
        return pool.map(_saved_point, args, chunksize=1)


def _scan_point(args):
    problem, x, start = args
    s = problem.settings(x)
    return dict(n_10ms=after(problem, s, start=start)[0], n_ss=stationary(problem, s, start=start)[0])


def start_record(problem, start):
    """the start of config.py with the mean occupation of its thermal distribution over the kept levels of the problem's motion (for a cloud,
    the mean over its sites)"""
    c = _cloud(problem, start)
    if _moving(problem):
        nbar = problem.nbar(start)
    elif c is not None:
        nbar = sum(w * float(site.thermal(O.par.STARTS[start][1]) @ np.arange(site.N)) for w, site in zip(c["weights"], c["sites"]))
    else:
        p = MO.thermal(problem.motion, problem.N, O.par.STARTS[start][1])
        nbar = float(p @ np.arange(problem.N))
    return dict(name=start, T_radial_uK=O.par.STARTS[start][0], T_axial_uK=O.par.STARTS[start][1], nbar=nbar)


def initial_populations(problem, s, start):
    """the axial populations of the start at t = 0 (for a cloud, the mean over its sites, padded to problem.N levels)"""
    if _moving(problem):
        return problem.initial_populations(start)
    c = _cloud(problem, start)
    if c is not None:
        return list(sum(w * np.pad(np.array(initial_populations(site, s, start)), (0, problem.N - site.N))
                        for w, site in zip(c["weights"], c["sites"])))
    L = problem.build(s, problem.N)
    return motional_populations(L, problem.initial(L, start)).tolist()


def line_constants(problem):
    """the Lamb-Dicke parameter eta of the light of the line of problem and the natural linewidth Gamma_MHz (Gamma / 2 pi) of its excited
    level, from the structure of its model: those of the D1 line unless the problem was built for another"""
    S = getattr(getattr(problem, "model", None), "S", None)
    if S is None:
        return dict(eta=T.ETA, Gamma_MHz=T.GAMMA / T.TWO_PI)
    return dict(eta=T.ETA * S.eta_ratio, Gamma_MHz=S.gamma / T.TWO_PI)


def run_optimum(problem, directory, x0, start="default", workers=WORKERS, resume=False, expand=1.0, restart_from=None, small_steps=False):
    """the optimum for the named start, searched from the coordinates x0 (see pattern_search for expand). A start other than the default
    begins at the default optimum, and its search begins with steps four times smaller. With resume, a search that ended at its limit of
    iterations continues from its last point with steps four times smaller, and the stored path keeps its beginning; a search that
    converged is left as it is. With restart_from, a second search begins at those coordinates, with steps four times smaller, and the
    better of the two optima is kept, with the other recorded in it; x0 then remains the start of the first search. With small_steps, the
    search for the default start also begins with steps four times smaller, for a refinement that moves the optimum little"""
    t0 = time.time()
    stored = O.load(directory, O.filename("optimum", start)) if resume or restart_from is not None else None
    prior = stored["refinement"] if resume else None
    if prior is not None and prior["converged"]:
        return
    if prior is not None:
        x0 = prior["x"]
    with Pool(workers) as pool:
        begin = x0 if restart_from is None else np.array(restart_from, float)
        smaller = prior is not None or restart_from is not None or start != "default" or small_steps
        state = os.path.join(directory, O.filename("search_state", start))      # removed when the optimum file is written
        x, fx, info = pattern_search(problem, begin, start, pool, scale=0.25 if smaller else 1.0, expand=expand, state=state)
        if prior is not None:
            info.update(path=prior["path"] + info["path"][1:], evaluations=prior["evaluations"] + info["evaluations"],
                        iterations=prior["iterations"] + info["iterations"], resumed_after=prior["iterations"])
            info.update({key: prior[key] for key in ("other_searches", "first_start") if key in prior})   # the record of a restart
            x0 = prior["path"][0][0]
        if restart_from is not None:
            old = stored["refinement"]
            other = dict(x=list(map(float, x)), n_10ms=float(np.exp(fx)), converged=info["converged"], iterations=info["iterations"],
                         start=list(map(float, restart_from)))
            if fx >= np.log(old["n_10ms"]):                       # the first optimum stays: record the second search in it
                stored["refinement"].setdefault("other_searches", []).append(other)
                O.save(directory, O.filename("optimum", start), stored)
                if os.path.exists(state):
                    os.remove(state)
                return
            info["other_searches"] = old.get("other_searches", []) + [dict(x=old["x"], n_10ms=old["n_10ms"], converged=old["converged"],
                                                                             iterations=old["iterations"], start=old["path"][0][0])]
            info["first_start"] = old.get("first_start", old["path"][0])
            x0 = stored["x0"]
        s = problem.settings(x)
        power = np.linspace(-8.0, 8.0, 21)
        detuning = np.linspace(-12.0, 12.0, 21)
        jobs = [(problem, problem.with_power(x, v), start) for v in power] + [(problem, problem.with_delta(x, v), start) for v in detuning]
        scans = pool.map(_scan_point, jobs, chunksize=1)
    # the result of the search, kept until the optimum file is written, so that a failure in the curves does not lose the search
    search = O.filename("search", start)
    O.save(directory, search, dict(x=x.tolist(), n_10ms=float(np.exp(fx)), seconds=time.time() - t0, **info))
    n10, lost = after(problem, s, start=start)
    nss, loss_rate = stationary(problem, s, start=start)
    n_t, _, _ = evolution(problem, s, O.CURVE_TIMES_US, start)
    later = [t for t in O.DYNAMICS_TIMES_US if t > 0]
    _, pops, internal = evolution(problem, s, later, start)
    pops = [[float(v) for v in initial_populations(problem, s, start)]] * (len(O.DYNAMICS_TIMES_US) - len(later)) + pops
    rec = start_record(problem, start)
    refinement = dict(x=x.tolist(), n_10ms=float(np.exp(fx)), seconds=time.time() - t0 + (prior["seconds"] if prior else 0.0), **info)
    O.save(directory, O.filename("optimum", start), dict(
        start=rec, model=problem.describe_model(), settings=problem.describe(s), coordinates=problem.names, refinement=refinement,
        x0=list(map(float, x0)), n_10ms=n10, lost_10ms=lost, n_ss=nss, loss_rate_per_s=loss_rate, P0_10ms=pops[-1][0],
        omega_z_kHz=T.OMEGA_Z / T.TWO_PI * 1e3, N=problem.N, nbar_start=rec["nbar"], **line_constants(problem),
        times_us=O.CURVE_TIMES_US.tolist(), n_t=n_t, dynamics_times_us=O.DYNAMICS_TIMES_US, populations=pops, internal_10ms=internal[-1],
        scan_power=[dict(value=float(v), **q) for v, q in zip(power, scans[:21])],
        scan_delta=[dict(value=float(s.delta_eff_kHz + v), **q) for v, q in zip(detuning, scans[21:])]))
    os.remove(os.path.join(directory, search))
    if os.path.exists(state):
        os.remove(state)


# the internal states in which run_start_states starts the atoms: the start of every chapter and three mixtures without coherence
START_STATES = {"|1,-1>": (1, -1),
                "F = 1, equal": {(1, m): 1.0 for m in (-1, 0, 1)},
                "F = 2, equal": {(2, m): 1.0 for m in (-2, -1, 0, 1, 2)},
                "all eight, equal": dict([((1, m), 1.0) for m in (-1, 0, 1)] + [((2, m), 1.0) for m in (-2, -1, 0, 1, 2)])}
START_STATE_TIMES_US = (10.0, 100.0, 1000.0, 3000.0, 10000.0)


def _start_state_point(args):
    problem, x, label = args
    problem.start_state = START_STATES[label]
    n_t, pops, internal = evolution(problem, problem.settings(np.array(x, float)), list(START_STATE_TIMES_US), "default")
    return dict(state=label, n_t=[float(v) for v in n_t], P0_10ms=float(pops[-1][0]), clock_pair_10ms=float(sum(internal[-1][0][:2])))


def run_start_states(problem, directory, workers=WORKERS):
    """<n> at START_STATE_TIMES_US, the population of the axial ground level and that of the clock pair after 10 ms at the default optimum,
    from each internal state of START_STATES with the thermal axial distribution of the default start: the effect of the start in |1,-1>, which
    every chapter assumes, against an incomplete optical pumping. Written to start_states.json"""
    o = O.load(directory, "optimum.json")
    with Pool(min(workers, len(START_STATES))) as pool:
        rows = pool.map(_start_state_point, [(problem, o["refinement"]["x"], label) for label in START_STATES], chunksize=1)
    O.save(directory, "start_states.json", dict(times_us=list(START_STATE_TIMES_US), x=o["refinement"]["x"], rows=rows))


HIGH_FIELD_AXIAL_G = (-1.0, -0.5, -0.2, -0.1, -0.03, 0.0, 0.03, 0.1, 0.2, 0.5, 1.0)   # changes of the axial field at the optimum at high field
HIGH_FIELD_TRANSVERSE_G = (1e-6, 0.03, 0.1, 0.3, 1.0)                              # fields across the axis there; the first the reference
HIGH_FIELD_LEVELS = 20                       # axial levels of the coherent model of a tilted field, against the same model at 1 uG


def _highfield_point(args):
    kind, problem, x, Bz, Bt = args
    if kind == "held":
        return _fixed_point((problem, x, Bz, Bt) if Bt == 0.0 else (problem, x, Bz, Bt, HIGH_FIELD_LEVELS))
    return _field_point((problem, x, Bz, Bt, -1))


# the fields of the sweep of <n> against the axial field at the two optima (run_field_sweep), from 1 mG to 50 G
SWEEP_FIELDS_G = (0.001, 0.002, 0.005, 0.01, 0.02, 0.03, 0.04, 0.05, 0.055, 0.059, 0.065, 0.07, 0.08, 0.1, 0.15, 0.2, 0.3, 0.5, 0.7, 1.0,
                  1.5, 2.0, 3.0, 3.23, 4.0, 6.0, 8.0, 10.0, 13.0, 16.0, 20.0, 23.0, 26.0, 28.0, 29.0, 30.0, 31.0, 32.0, 34.0, 37.0, 40.0,
                  45.0, 50.0)


def _sweep_point(args):
    """<n> after 10 ms at one setting of a problem, as after(), with the population of each ground sublevel and of the excited sublevels
    together, in the order of core.structure.STATES, normalized to the atoms still trapped; for a cloud, the means over its atoms still
    trapped (evolution())"""
    problem, x, start = args
    try:
        s = problem.settings(x)
        if _cloud(problem, start) is not None or _moving(problem):          # a cloud: the means over its atoms still trapped
            n_t, _, internal = evolution(problem, s, [TIME_US], start)
            ground = ground_populations(problem.model, [np.array(g) for g in internal[0]])
            return n_t[0], [ground[g] for g in structure.STATES], 1.0 - sum(ground.values())
        L = problem.build(s, problem.N)
        rho = L.evolve(problem.initial(L, start), [TIME_US], gamma=0.1 * TIME_US, m=LB.KRYLOV_DIM)[0]
        ground = ground_populations(problem.model, internal_populations(L, rho))
        return occupation(L, rho), [ground[g] for g in structure.STATES], 1.0 - sum(ground.values())
    except (LB.SolverError, ValueError, FloatingPointError):
        return None, None, None


def ground_populations(model, groups):
    """the population of each ground sublevel, (F, m) -> population, from the internal populations of the blocks of a model on the axis
    (internal_populations): each coherent block holds its two ground sublevels first, then its excited ones, and every other ground sublevel
    is a block of its own (core.d1.Model.layout)"""
    ground = dict.fromkeys(structure.STATES, 0.0)
    for k, blk in enumerate(model.coherent):
        for r, g in enumerate(blk["ground"]):
            ground[g] += float(groups[k][r])
    for g, b, r in model.layout():
        if b >= len(model.coherent):
            ground[g] += float(groups[b][r])
    return ground


def run_field_sweep(problem, directory, workers=WORKERS, only=None):
    """<n> after 10 ms against the axial field, SWEEP_FIELDS_G, at the two optima: the main one near zero field and the best search recorded
    beside it with a field above 10 G, with the population of each ground sublevel after 10 ms. Every other coordinate is held, referred to
    the transitions shifted at each field, so that each curve shows how the field alone moves <n> and where it leaves the atoms at one set
    of settings, recorded with the settings of each optimum at its own field. Written to field_sweep.json. With only, a tuple of the names
    "low" and "high", the sweep computes those curves alone and keeps the others from the file written before, so that a long sweep,
    that of a cloud, runs in two waves, each saved when it ends"""
    o = O.load(directory, "optimum.json")
    high = min((q for q in o["refinement"]["other_searches"] if abs(q["x"][6]) > 10.0), key=lambda q: q["n_10ms"])
    starts = {"low": np.array(o["refinement"]["x"], float), "high": np.array(high["x"], float)}
    before = O.load(directory, "field_sweep.json") if only and os.path.exists(os.path.join(directory, "field_sweep.json")) else None
    jobs, keys = [], []
    for name, x in starts.items():
        if only and name not in only:
            continue
        for B in SWEEP_FIELDS_G:
            y = x.copy()
            y[6] = B
            jobs.append((problem, problem.clip(y), "default"))
            keys.append(name)
    t0 = time.time()
    with Pool(workers) as pool:
        rows = pool.map(_sweep_point, jobs, chunksize=1)
    computed = [name for name in starts if not only or name in only]
    pick = lambda name, i: [r[i] for k, r in zip(keys, rows) if k == name]
    out = dict(fields_G=list(SWEEP_FIELDS_G), sublevels=[list(g) for g in structure.STATES],
               optima={name: dict(x=list(map(float, x)), B_G=float(x[6]), settings=problem.describe(problem.settings(x)))
                       for name, x in starts.items()},
               n_low=o["n_10ms"], n_high=high["n_10ms"], seconds=time.time() - t0,
               curves={name: pick(name, 0) for name in computed}, ground={name: pick(name, 1) for name in computed},
               excited={name: pick(name, 2) for name in computed})
    if before is not None and before["fields_G"] == out["fields_G"]:          # the curves of the other wave, at the same optima
        for name in starts:
            if name not in computed and name in before["curves"] and np.allclose(before["optima"][name]["x"], out["optima"][name]["x"]):
                for key in ("curves", "ground", "excited"):
                    out[key][name] = before[key][name]
        out["seconds"] += before.get("seconds", 0.0)
    O.save(directory, "field_sweep.json", out)
    return out


# the refinement of the field and the two-photon detuning at an optimum (run_refine_field): steps and tolerances in G and kHz
REFINE_STEPS, REFINE_TOLERANCES = {3: 0.4, 6: 0.004}, {3: 0.05, 6: 0.001}


def run_refine_field(problem, directory, workers=WORKERS):
    """the field and the two-photon detuning delta_eff of the optimum (default initial temperature) refined to the tolerances
    REFINE_TOLERANCES, every other coordinate held: the compass search on these two coordinates, from the minima of the scans the chapter
    stores (the finest field scan of field.json and the scan of delta_eff of optimum.json), with the steps REFINE_STEPS. Written to
    refined_field.json, with the start, the stored optimum and the refined point, each with <n> after 10 ms"""
    import copy
    o = O.load(directory, "optimum.json")
    x_opt = np.array(o["refinement"]["x"], float)
    B0 = min(O.load(directory, "field.json")["finest"], key=lambda q: q["n_10ms"])["B_G"]
    d0 = min(o["scan_delta"], key=lambda q: q["n_10ms"])["value"]
    x0 = x_opt.copy()
    x0[6], x0[3] = B0, d0
    p = copy.copy(problem)
    p.frozen = tuple(i for i in range(len(x0)) if i not in REFINE_STEPS)
    p.steps = [REFINE_STEPS.get(i, v) for i, v in enumerate(problem.steps)]
    p.tolerances = [REFINE_TOLERANCES.get(i, v) for i, v in enumerate(problem.tolerances)]
    t0 = time.time()
    with Pool(workers) as pool:
        n_opt = float(np.exp(pool.map(_log_after, [(p, x_opt, "default")])[0]))
        x, fx, info = pattern_search(p, x0, "default", pool, max_iterations=40, expand=4.0,
                                     state=os.path.join(directory, "refine_state.json"))
    out = dict(stored=dict(x=list(map(float, x_opt)), n_10ms=o["n_10ms"], n_10ms_now=n_opt),
               start=dict(x=list(map(float, x0)), B_G=float(B0), delta_eff_kHz=float(d0)),
               refined=dict(x=list(map(float, x)), n_10ms=float(np.exp(fx)), B_G=float(x[6]), delta_eff_kHz=float(x[3]),
                            settings=p.describe(p.settings(x))),
               steps={str(k): v for k, v in REFINE_STEPS.items()}, tolerances={str(k): v for k, v in REFINE_TOLERANCES.items()},
               info=info, seconds=time.time() - t0)
    O.save(directory, "refined_field.json", out)
    if os.path.exists(os.path.join(directory, "refine_state.json")):
        os.remove(os.path.join(directory, "refine_state.json"))
    return out


def run_highfield_tolerance(problem, directory, workers=WORKERS):
    """at the optimum at high field, the best search recorded beside the optimum with a field above 10 G: <n> after 10 ms with the four
    tones held at their laboratory frequencies, against the axial field moved by HIGH_FIELD_AXIAL_G (the problem's own axial levels) and
    against a field across the axis (the coherent model of a tilted field, HIGH_FIELD_LEVELS axial levels, against its value at 1 uG), and
    with the field reversed and every other coordinate held, referred to the shifted transitions. Written to highfield.json"""
    o = O.load(directory, "optimum.json")
    q = highfield_search(o)
    x = np.array(q["x"], float)
    B = float(x[6])
    jobs = ([("held", problem, x, B, bt) for bt in HIGH_FIELD_TRANSVERSE_G] + [("held", problem, x, B + d, 0.0) for d in HIGH_FIELD_AXIAL_G]
            + [("reversed", problem, x, -B, 0.0)])
    with Pool(workers) as pool:
        vals = pool.map(_highfield_point, jobs, chunksize=1)
    k = len(HIGH_FIELD_TRANSVERSE_G)
    out = dict(B_G=B, n_10ms=q["n_10ms"], x=list(map(float, x)), transverse_levels=HIGH_FIELD_LEVELS,
               transverse=[dict(B_t_G=bt, n_10ms=float(v)) for bt, v in zip(HIGH_FIELD_TRANSVERSE_G, vals[:k])],
               axial=[dict(dB_G=d, n_10ms=float(v)) for d, v in zip(HIGH_FIELD_AXIAL_G, vals[k:k + len(HIGH_FIELD_AXIAL_G)])],
               reversed=dict(B_G=-B, n_10ms=float(vals[-1])))
    O.save(directory, "highfield.json", out)


def highfield_search(o):
    """the best search recorded beside an optimum (its optimum.json, o) with a field above 10 G, the optimum at high field, or None"""
    found = [r for r in o["refinement"].get("other_searches", []) if abs(r["x"][6]) > 10.0]
    return min(found, key=lambda r: r["n_10ms"]) if found else None


def _curve_point(args):
    """<n>(t), the axial populations and the internal populations at the times of the curve (core.optimize.CURVE_TIMES_US)"""
    problem, x, start = args
    return evolution(problem, problem.settings(np.array(x, float)), O.CURVE_TIMES_US, start)


def _stationary_point(args):
    problem, x, start = args
    return stationary(problem, problem.settings(np.array(x, float)), start=start)


def run_highfield_curves(problem, directory, start="default", workers=WORKERS):
    """the record of run_optimum at the optimum at high field (highfield_search), so that the chapter shows it as fully as the optimum near
    zero field: <n> after 10 ms and in the stationary state, <n>(t), the axial and internal populations, and the scans of the powers and of
    delta_eff. Both records also get the internal populations at every time of the curve (internal_t), which show how fast the atoms that
    leave the clock pair come back at each optimum. Written to optimum_highfield.json, with the curve of the optimum near zero field under
    near_zero"""
    o = O.load(directory, "optimum.json")
    q = highfield_search(o)
    x = np.array(q["x"], float)
    s = problem.settings(x)
    power = np.linspace(-8.0, 8.0, 21)
    detuning = np.linspace(-12.0, 12.0, 21)
    t0 = time.time()
    jobs = [(problem, problem.with_power(x, v), start) for v in power] + [(problem, problem.with_delta(x, v), start) for v in detuning]
    with Pool(workers) as pool:
        curves = pool.map_async(_curve_point, [(problem, list(x), start), (problem, o["refinement"]["x"], start)], chunksize=1)
        still = pool.map_async(_stationary_point, [(problem, list(x), start)], chunksize=1)
        scans = pool.map(_scan_point, jobs, chunksize=1)
        (n_t, pops_t, internal_t), (n_t0, _, internal_t0) = curves.get()
        (nss, loss_rate), = still.get()
    n10, lost = after(problem, s, start=start)
    later = [t for t in O.DYNAMICS_TIMES_US if t > 0]
    _, pops, internal = evolution(problem, s, later, start)
    pops = [[float(v) for v in initial_populations(problem, s, start)]] * (len(O.DYNAMICS_TIMES_US) - len(later)) + pops
    rec = start_record(problem, start)
    O.save(directory, "optimum_highfield.json", dict(
        start=rec, model=problem.describe_model(), settings=problem.describe(s), coordinates=problem.names,
        refinement=dict(x=list(map(float, x)), n_10ms=float(q["n_10ms"]), converged=q["converged"], iterations=q["iterations"],
                        start=q["start"], source="optimum.json, other_searches"),
        n_10ms=n10, lost_10ms=lost, n_ss=nss, loss_rate_per_s=loss_rate, P0_10ms=pops[-1][0],
        omega_z_kHz=T.OMEGA_Z / T.TWO_PI * 1e3, N=problem.N, nbar_start=rec["nbar"], **line_constants(problem),
        times_us=O.CURVE_TIMES_US.tolist(), n_t=n_t, internal_t=internal_t, dynamics_times_us=O.DYNAMICS_TIMES_US, populations=pops,
        internal_10ms=internal[-1],
        scan_power=[dict(value=float(v), **r) for v, r in zip(power, scans[:21])],
        scan_delta=[dict(value=float(s.delta_eff_kHz + v), **r) for v, r in zip(detuning, scans[21:])],
        near_zero=dict(x=o["refinement"]["x"], n_t=n_t0, internal_t=internal_t0), seconds=time.time() - t0))


FAR_TEST_MHZ = 3000.0        # every coupling of a tone to its own ground hyperfine level lies within this of resonance, and to the other
                             # one beyond it


def _far_point(problem, tones, probe, control, start, far):
    """<n> after 10 ms, the fraction lost, the stationary <n> and the population outside the clock pair after 10 ms, with the given
    tones, every coupling kept (far None) or those beyond far MHz left out (core.d1.FAR_MHZ)"""
    from . import d1
    d1.FAR_MHZ = far
    try:
        L = problem.model.build(tones, probe, control, problem.N)
        x = L.evolve(problem.initial(L, start), [TIME_US], gamma=0.1 * TIME_US, m=LB.KRYLOV_DIM)[0]
        ground = ground_populations(problem.model, internal_populations(L, x))
        Ls = problem.model.build(tones, probe, control, N_STATIONARY)
        xs = Ls.stationary(problem.initial(Ls, "default"), SHIFT_US)
        rates = d1.clock_rates(problem.model, tones, probe, control)
        return dict(n_10ms=occupation(L, x), lost_10ms=1 - float(np.real(L.trace(x))), n_ss=occupation(Ls, xs),
                    outside_10ms=1.0 - ground[(1, -1)] - ground[(2, 1)],
                    rate_g1_per_s=float(sum(rates[d1.G1].values())), rate_g2_per_s=float(sum(rates[d1.G2].values())))
    finally:
        d1.FAR_MHZ = None


def run_far(problem, directory, start="default"):
    """what the couplings of each tone to the other ground hyperfine level, several GHz from resonance, contribute at the optimum: <n> after
    10 ms and stationary, the population outside the clock pair and the rates out of the clock states, with the laboratory tones of the
    optimum held, once with every coupling and once without those beyond FAR_TEST_MHZ, as a model that neglected them would compute. The
    tones are those of the full model, so that the difference is that of the couplings alone. Written to far.json"""
    o = O.load(directory, "optimum.json")
    x = np.array(o["refinement"]["x"], float)
    s = problem.settings(x)
    tones, probe, control = s.tones(problem.model)
    t0 = time.time()
    full = _far_point(problem, tones, probe, control, start, None)
    near = _far_point(problem, tones, probe, control, start, FAR_TEST_MHZ)
    count = len([c for c in problem.model.couplings(tones) if abs(c[4]) > 2 * np.pi * FAR_TEST_MHZ])
    O.save(directory, "far.json", dict(x=list(map(float, x)), far_MHz=FAR_TEST_MHZ, couplings=len(problem.model.couplings(tones)),
                                       far_couplings=count, full=full, without_far=near, stored_n_10ms=o["n_10ms"],
                                       seconds=time.time() - t0))


def run_continue(problem, directory, start="default", workers=WORKERS, expand=8.0):
    """continue every search recorded beside the optimum (other_searches) that ended at its limit of iterations, from its last point with
    steps four times smaller, until it converges, and record it as that search: its first start and its total number of iterations. The
    optimum is kept; a continued search that would replace it raises, to be inspected by hand"""
    while True:
        o = O.load(directory, O.filename("optimum", start))
        stuck = [q for q in o["refinement"].get("other_searches", []) if not q["converged"]]
        if not stuck:
            return
        q, n = stuck[0], o["n_10ms"]
        run_optimum(problem, directory, None, start, workers, expand=expand, restart_from=q["x"])
        o = O.load(directory, O.filename("optimum", start))
        if abs(o["n_10ms"] - n) > 1e-15 * n:
            raise RuntimeError("a continued search replaced the optimum (%.6e -> %.6e): inspect it" % (n, o["n_10ms"]))
        others = o["refinement"]["other_searches"]
        new = others[-1]
        new["start"], new["iterations"] = q["start"], q["iterations"] + new["iterations"]
        others[:] = [r for r in others if r is new or r["converged"] or not np.allclose(r["x"], q["x"])]
        O.save(directory, O.filename("optimum", start), o)


def _map_point(args):
    problem, x, i, j, which = args
    s = problem.settings(x)
    try:
        return i, j, (after(problem, s)[0] if which == "10ms" else stationary(problem, s)[0])
    except (LB.SolverError, ValueError) as e:                 # no value at this point, and the reason in the log
        print("map point (%d, %d) %s: %s: %s" % (i, j, which, type(e).__name__, e), file=sys.stderr, flush=True)
        return i, j, float("nan")


def run_map(problem, directory, factors_Delta=(0.5, 2.0), factors_ratio=(0.4, 2.5), size=7, workers=WORKERS):
    """<n> after 10 ms and stationary over the detuning and the probe ratio around the default optimum, with the other coordinates held"""
    opt = O.load(directory, "optimum.json")
    x = np.array(opt["refinement"]["x"])
    D = opt["settings"]["Delta_MHz"] * np.geomspace(*factors_Delta, size)
    R = opt["settings"]["ratio"] * np.geomspace(*factors_ratio, size)
    jobs = []
    for i, d in enumerate(D):
        for j, r in enumerate(R):
            y = x.copy()
            y[0], y[1] = np.log10(d), np.log10(r)
            jobs += [(problem, y, i, j, "10ms"), (problem, y, i, j, "ss")]
    out = _saved_map(directory, "map", _map_point, jobs, workers)              # each point in its own file as soon as it ends
    grid = {}
    for (i, j, v), (_, _, _, _, which) in zip(out, jobs):
        grid.setdefault((i, j), {})["n_10ms" if which == "10ms" else "n_ss"] = v
    points = [dict(Delta_MHz=float(D[i]), ratio=float(R[j]), **grid[(i, j)]) for i in range(size) for j in range(size)]
    O.save(directory, "map.json", dict(detunings=D.tolist(), ratios=R.tolist(), points=points))


def _validate(args):
    problem, name, s, start = args
    if name.startswith("N="):
        return name, after(problem, s, N=int(name[2:]), start=start)[0]
    if name == "nodes":
        return name, after(problem, s, nodes=16, start=start)[0]
    if name == "krylov":
        return name, after(problem, s, m=36, start=start)[0]
    if name == "stationary N=29":
        return name, stationary(problem, s, N=29, start=start)[0]


def run_validation(problem, directory, start="default", workers=WORKERS, extra=()):
    """the standard validation of the optimum for the named start: <n> after 10 ms with fewer axial levels than are kept (never more, which
    would add levels above the depth of the site), with more nodes of the emission pattern, and with a larger Krylov space, and the stationary
    state with more levels; extra is a list of (name, function(problem, s, start)) computed in parallel with it"""
    opt = O.load(directory, O.filename("optimum", start))
    s = problem.settings(np.array(opt["refinement"]["x"]))
    if _moving(problem):
        with Pool(workers) as pool:
            out = pool.map(_validate_moving, [(problem, key, s, start) for key in problem.validation_keys()], chunksize=1)
        data = dict(out)
        data["krylov_curves"] = max(q["krylov_error"] for q in problem.tables(s, start))
        O.save(directory, O.filename("validation", start), data)
        return
    names = ["N=%d" % N for N in (problem.N - 8, problem.N - 4, problem.N)] + ["nodes", "krylov", "stationary N=29"]
    with Pool(workers) as pool:
        out = pool.map(_validate, [(problem, n, s, start) for n in names], chunksize=1)
        more = pool.map(_extra, [(f, problem, s, start) for _, f in extra], chunksize=1)
    data = dict(out)
    data.update({name: v for (name, _), v in zip(extra, more)})
    O.save(directory, O.filename("validation", start), data)


def _validate_moving(args):
    problem, key, s, start = args
    return key, problem.validate(key, s, start)


def _extra(args):
    f, problem, s, start = args
    return f(problem, s, start)


def run_curves(problem, directory, start="default"):
    """<n>(t), the populations, the internal populations after 10 ms and the stationary <n> at a stored optimum, computed again with the
    present code"""
    name = O.filename("optimum", start)
    o = O.load(directory, name)
    s = problem.settings(np.array(o["refinement"]["x"]))
    n_t, _, _ = evolution(problem, s, O.CURVE_TIMES_US, start)
    later = [t for t in O.DYNAMICS_TIMES_US if t > 0]
    _, pops, internal = evolution(problem, s, later, start)
    o["populations"] = [[float(v) for v in initial_populations(problem, s, start)]] * (len(O.DYNAMICS_TIMES_US) - len(later)) + pops
    nss, loss_rate = stationary(problem, s, start=start)
    o.update(n_t=n_t, P0_10ms=o["populations"][-1][0], internal_10ms=internal[-1], n_ss=nss, loss_rate_per_s=loss_rate)
    O.save(directory, name, o)


POPULATION_T_MAX_US = 1.0e6       # the populations of the ground sublevels are followed to 1 s, where the atom of every chapter from 3 to 8
                                  # is in its stationary state: there they equal those of stationary_ground to 1e-4
POPULATION_PER_DECADE = 24        # times per decade, uniform in log t from 0.1 us. The times of the curve of <n> (8 per decade, and every
                                  # 0.25 ms from 0.25 to 10 ms) are not uniform on the logarithmic axis of the figure, and the straight
                                  # segments between them drew kinks into the populations, which change on every scale from 1 us to 1 s
POPULATION_RING_US = (2.5, 50.0, 0.25)  # and every 0.25 us from 2.5 to 50 us. While the dark state forms, the populations oscillate at the
                                  # light shift of the bright state, which the optimum of every chapter from 3 to 7 places near the trap
                                  # frequency: the slowest oscillating modes of the generator without motion lie at 0.295 to 0.305 MHz and
                                  # decay in 4 to 14 us. At 24 per decade the spacing exceeds a third of their period beyond 10 us, and the
                                  # curves drew the oscillation as kinks; at 0.25 us a period holds 13 times. At 2.5 us the two spacings meet


POPULATION_TOL = 1e-7             # the tolerance of the Krylov spaces of the populations. At 1e-5 they differ by up to 1.4e-5 from the
                                  # state carried step by step with tol 1e-9 (chapter 6, to 30 us), and at 1e-7 by 1.2e-7. A difference
                                  # of 1e-5 is a large part of a population of 1e-4 on the logarithmic axis of the figure


def population_times(t_max_us=POPULATION_T_MAX_US, per_decade=POPULATION_PER_DECADE, ring_us=POPULATION_RING_US):
    """the times of run_populations: 10^(k/per_decade) us from 0.1 us to t_max_us, exact at every power of ten, so that 10 ms is one of
    them, and every ring_us[2] from ring_us[0] to ring_us[1]"""
    k = np.arange(-per_decade, int(round(per_decade * np.log10(t_max_us))) + 1)
    first, last, step = ring_us
    ring = first + step * np.arange(int(round((min(last, t_max_us) - first) / step)) + 1)
    return np.unique(np.round(np.concatenate([10.0 ** (k / per_decade), ring]), 9))


def ring_frequency(times_us, ground_t, ring_us=POPULATION_RING_US):
    """the frequency in MHz at which the populations oscillate while the dark state forms: the largest peak of the periodogram of their
    second differences on the uniform times of ring_us, each population relative to its mean there, summed over the sublevels. The second
    difference removes the slow change of the populations. Raises ValueError when the times do not hold the uniform segment"""
    first, last, step = ring_us
    t = np.asarray(times_us, float)
    u = (t - first) / step
    k = (t >= first - 1e-9) & (t <= last + 1e-9) & (np.abs(u - np.round(u)) < 1e-6)    # the uniform times, without those per decade
    if k.sum() != int(round((last - first) / step)) + 1:
        raise ValueError("the times do not hold every %g us from %g to %g us" % (step, first, last))
    p = np.asarray(ground_t, float)[k]
    d2 = np.diff(p, 2, axis=0) / np.maximum(p.mean(axis=0), 1e-300)
    n = 1 << 14
    power = (np.abs(np.fft.rfft(d2, n=n, axis=0)) ** 2).sum(axis=1)
    return float(np.fft.rfftfreq(n, step)[np.argmax(power)])


def _stationary_internal(problem, s, N):
    """<n> and the internal populations (internal_populations) in the (quasi-)stationary state of one atom on the axis or one site"""
    L = problem.build(s, N)
    x = L.stationary(problem.initial(L, "default"), SHIFT_US)
    return occupation(L, x), internal_populations(L, x)


def stationary_ground(problem, s, N=N_STATIONARY, start="default", pool=None):
    """<n> and the populations of the ground sublevels, (F, m) -> population, in the (quasi-)stationary state of stationary(); for a cloud,
    the means over its sites with their initial weights, its sites having the layout of problem.model as in evolution(), computed in
    parallel with a pool"""
    c = _cloud(problem, start)
    if c is None:
        n, groups = _stationary_internal(problem, s, N)
        return n, ground_populations(problem.model, groups)
    jobs = [(site, s, _local_N(problem, site, N, cap=True)) for site in c["sites"]]
    parts = pool.map(_site_stationary, jobs, chunksize=1) if pool is not None else [_site_stationary(j) for j in jobs]
    w = c["weights"]
    grounds = [ground_populations(problem.model, groups) for _, groups in parts]
    return (float(sum(wk * n for wk, (n, _) in zip(w, parts))),
            {k: float(sum(wk * g[k] for wk, g in zip(w, grounds))) for k in structure.STATES})


def _site_stationary(args):
    return _stationary_internal(*args)


def run_populations(problem, directory, start="default", t_max_us=POPULATION_T_MAX_US, workers=WORKERS):
    """the populations of the eight ground sublevels against time at the stored optimum of the start, to t_max_us, and in the stationary
    state. They show whether the atoms that leave the clock pair come back with a longer cooling or stay outside it. The times are
    population_times(t_max_us), and the Krylov spaces have the tolerance POPULATION_TOL. The sites of a cloud are computed on up to workers
    processes. Written to populations.json (populations_<start>.json) with <n>(t) and the stationary <n>, which equal those of the optimum
    record at 10 ms and in the stationary state"""
    if _moving(problem):
        raise ValueError("run_populations treats an atom on the axis or a frozen cloud")
    o = O.load(directory, O.filename("optimum", start))
    s = problem.settings(np.array(o["refinement"]["x"]))
    times = population_times(t_max_us)
    t0 = time.time()
    c = _cloud(problem, start)
    if c is not None and workers > 1:
        with Pool(min(workers, len(c["sites"]))) as pool:
            n_ss, ground_ss = stationary_ground(problem, s, start=start, pool=pool)
            n_t, _, internal = evolution(problem, s, times, start, tol=POPULATION_TOL, pool=pool)
    else:
        n_ss, ground_ss = stationary_ground(problem, s, start=start)
        n_t, _, internal = evolution(problem, s, times, start, tol=POPULATION_TOL)
    ground_t = [[ground_populations(problem.model, g)[k] for k in structure.STATES] for g in internal]
    O.save(directory, O.filename("populations", start), dict(
        start=start, x=list(map(float, o["refinement"]["x"])), states=[list(k) for k in structure.STATES], times_us=times.tolist(),
        n_t=[float(v) for v in n_t], ground_t=ground_t, n_ss=n_ss, ground_ss=[ground_ss[k] for k in structure.STATES],
        seconds=time.time() - t0))


def run_refresh(problem, directory, start="default", workers=WORKERS):
    """the stored optimum computed again with the present code, without a new search: <n> after 10 ms, the fraction lost, the stationary
    <n>, the curves, the populations and the scans of the power and of the two-photon detuning, as run_optimum writes them. The record of
    the search is kept, and beside it the stencil of its last steps: each free coordinate moved by its tolerance in both directions, with
    <n> after 10 ms there (refinement["stencil"]). No point of the stencil below the optimum by more than the search's own criterion, 1e-4
    in log <n>, means that the optimum stands at the resolution of the search"""
    name = O.filename("optimum", start)
    o = O.load(directory, name)
    x = np.array(o["refinement"]["x"], float)
    s = problem.settings(x)
    n10, lost = after(problem, s, start=start)                  # first, so that a problem that computes its radii in parallel does so here
    nss, loss_rate = stationary(problem, s, start=start)
    n_t, _, _ = evolution(problem, s, O.CURVE_TIMES_US, start)
    later = [t for t in O.DYNAMICS_TIMES_US if t > 0]
    _, pops, internal = evolution(problem, s, later, start)
    pops = [[float(v) for v in initial_populations(problem, s, start)]] * (len(O.DYNAMICS_TIMES_US) - len(later)) + pops
    power, detuning = np.linspace(-8.0, 8.0, 21), np.linspace(-12.0, 12.0, 21)
    free = [i for i in range(len(x)) if i not in getattr(problem, "frozen", ())]
    tol = np.array(problem.tolerances, float)
    moves = [(i, sgn, problem.clip(x + sgn * tol[i] * np.eye(len(x))[i])) for i in free for sgn in (1, -1)]
    moves = [(i, sgn, y) for i, sgn, y in moves if np.any(y != x)]                # a coordinate at its bound moves one way only
    jobs = ([(problem, problem.with_power(x, v), start) for v in power] + [(problem, problem.with_delta(x, v), start) for v in detuning]
            + [(problem, y, start) for _, _, y in moves])
    scans = _saved_map(directory, "refresh", _scan_point, jobs, workers)      # each point in its own file as soon as it ends
    stencil = [dict(coordinate=int(i), sign=int(sgn), step=float(tol[i]), x=list(map(float, y)), n_10ms=float(q["n_10ms"]))
               for (i, sgn, y), q in zip(moves, scans[42:])]
    o["refinement"]["stencil"] = dict(n_10ms=float(n10), points=stencil,
                                      lowest=float(min(q["n_10ms"] for q in stencil) / n10) if stencil else 1.0)
    o.update(n_10ms=n10, lost_10ms=lost, n_ss=nss, loss_rate_per_s=loss_rate, P0_10ms=pops[-1][0], times_us=O.CURVE_TIMES_US.tolist(),
             n_t=n_t, dynamics_times_us=O.DYNAMICS_TIMES_US, populations=pops, internal_10ms=internal[-1],
             scan_power=[dict(value=float(v), **q) for v, q in zip(power, scans[:21])],
             scan_delta=[dict(value=float(s.delta_eff_kHz + v), **q) for v, q in zip(detuning, scans[21:42])])
    O.save(directory, name, o)


def previous_settings(problem, x0, previous=None):
    """(settings, held tones) of the optimum of the previous chapter, whose coordinates are x0, for the model of this chapter: read as
    coordinates of this chapter's problem without previous, and with previous, the problem of the previous chapter, its tones in its own
    model held at their laboratory frequencies, powers and polarizations (core.d1.FixedTones) at its field (see run_previous)"""
    if previous is None:
        return problem.settings(np.array(x0, float)), None
    from . import d1
    sp = previous.settings(np.array(x0, float))
    tones = tuple(sp.tones(previous.model)[0])
    s = d1.FixedTones(sp.Delta_MHz, sp.placement, sp.ratio, sp.delta_eff_kHz, getattr(sp, "aom_MHz", 0.0), getattr(sp, "R", 1.0),
                      float(getattr(sp, "B_G", previous.model.S.B_G)), tones)
    problem.settings(np.array(x0, float))                          # the model of this chapter at the field of x0, which the tones need
    return s, tones


def run_previous(problem, directory, x0, previous=None):
    """<n>(t) from the default start at the optimum of the previous chapter, whose coordinates are x0, in the model of this chapter: with the
    optimum of this chapter, it shows how much the refinement of the model moves the result before and after the settings are optimized
    again. Without previous, the coordinates x0 are read in this chapter's model, which places the tones by its own light shifts. With
    previous, the problem of the previous chapter, the tones are those of its optimum in its own model, held at their laboratory
    frequencies, powers and polarizations (core.d1.FixedTones) at its field: the refinement then changes the model and not the lasers,
    which matters when the refinement moves a coupling into the coherent blocks, whose light shift then leaves the two-photon detuning
    delta_eff between the light-shifted clock states through which the settings place the probe"""
    s, tones = previous_settings(problem, x0, previous)
    n_t, _, _ = evolution(problem, s, O.CURVE_TIMES_US, "default")
    record = dict(x=list(map(float, x0)), times_us=O.CURVE_TIMES_US.tolist(), n_t=n_t, n_10ms=after(problem, s)[0])
    if tones is not None:
        record["held_tones"] = [dict(name=t.name, f_MHz=t.f_MHz, q=t.q, direction=t.direction, rabi0_MHz=t.rabi0_MHz) for t in tones]
    O.save(directory, "previous.json", record)


FIELD_NOISE_MG = (0.1, 0.3, 1.0, 3.0, 10.0, 30.0)   # rms values of a quasi-static field noise, along the axis or in each component, mG
FIELD_SCANS = (("wide", 4.0, 0.25), ("fine", 0.25, 0.01), ("finest", 0.03, 0.001))   # (name, half-range, step) of the axial scans, G;
                                                                                     # the wide one about zero, the others about the optimum
TRANSVERSE_MG = (0.0, 0.3, 1.0, 2.0, 3.0, 5.0, 10.0, 20.0, 30.0, 50.0, 100.0, 200.0)   # the transverse fields of the scan, mG


def _field_point(args):
    """<n> after 10 ms at the coordinates x with the axial field Bz in place of the coordinate index and the field Bt across the axis, the
    tones re-tuned to that field; with the problem's axial levels, or with N, a sixth argument (run_field with levels)"""
    problem, x, Bz, Bt, index = args[:5]
    y = np.array(x, float)
    y[index] = Bz
    problem.transverse_G = Bt
    try:
        return after(problem, problem.settings(y), N=args[5] if len(args) > 5 else None)[0]
    except (LB.SolverError, ValueError):                         # core.d1.SecularError is a ValueError
        return float("nan")


def _noise_points(Bz0, sigma_G):
    """the quadrature of a quasi-static Gaussian field noise: along the axis alone, nine Gauss-Hermite nodes; isotropic, with rms sigma in
    each Cartesian component, seven Gauss-Hermite nodes in the axial component times five Gauss-Laguerre nodes in s = B_t^2 / 2 sigma^2,
    whose distribution is exp(-s). Returns (axial nodes, axial weights, isotropic (Bz, Bt) nodes, isotropic weights)"""
    u9, w9 = np.polynomial.hermite_e.hermegauss(9)
    u7, w7 = np.polynomial.hermite_e.hermegauss(7)
    s5, w5 = np.polynomial.laguerre.laggauss(5)
    axial = [(Bz0 + sigma_G * u, 0.0) for u in u9]
    iso = [(Bz0 + sigma_G * u, sigma_G * np.sqrt(2 * t)) for u in u7 for t in s5]
    return axial, w9 / w9.sum(), iso, np.outer(w7 / w7.sum(), w5 / w5.sum()).ravel()


def run_field(problem, directory, index=-1, workers=WORKERS, levels=None):
    """<n> after 10 ms from the default start at the settings of the default optimum against the magnetic field, whose axial component is
    the coordinate index of the problem: along the axis over the scans of FIELD_SCANS, the wide one about zero and the finer ones about
    the optimum; against a transverse field of TRANSVERSE_MG; and averaged over a quasi-static Gaussian field noise of each rms in
    FIELD_NOISE_MG, along the axis alone and isotropic. The same averages are computed at the other optimum of a restarted search, when
    there is one. A field at which two tones treated incoherently come within core.d1.SECULAR_MIN_MHZ of a two-photon resonance is outside
    the model and gives nan. With levels, only the entries computed across the axis are computed again, with that number of axial levels
    and the zero-tilt ratio (tilted_again); every other entry of field.json is kept"""
    if levels is not None:
        return tilted_again(problem, directory, levels, index, workers, fixed=False)
    opt = O.load(directory, "optimum.json")
    x = np.array(opt["refinement"]["x"], float)
    others = sorted(opt["refinement"].get("other_searches", []), key=lambda q: q["n_10ms"])
    B0 = float(x[index])
    scans = {name: (0.0 if name == "wide" else B0) + np.linspace(-half, half, int(round(2 * half / step)) + 1)
             for name, half, step in FIELD_SCANS}
    jobs, layout = [], []

    def add(label, xs, points):
        layout.append((label, len(points)))
        jobs.extend((problem, xs, bz, bt, index) for bz, bt in points)
    for name, B in scans.items():
        add(name, x, [(b, 0.0) for b in B])
    add("transverse", x, [(B0, 1e-3 * t) for t in TRANSVERSE_MG])
    points = [("optimum", x)] + ([("other", np.array(others[0]["x"], float))] if others else [])
    quad = {}
    for name, xs in points:
        for sigma in FIELD_NOISE_MG:
            axial, wa, iso, wi = _noise_points(float(xs[index]), 1e-3 * sigma)
            quad[(name, sigma)] = (axial, wa, iso, wi)
            add((name, sigma, "axial"), xs, axial)
            add((name, sigma, "isotropic"), xs, iso)
    vals = _resumable(directory, "field_partial.json", jobs, _field_point, workers)
    part, k_ = {}, 0
    for label, n in layout:
        part[label] = vals[k_:k_ + n]
        k_ += n
    rows = lambda B, v: [dict(B_G=float(b), n_10ms=float(n)) for b, n in zip(B, v)]
    out = dict(B_opt_G=B0, **{name: rows(B, part[name]) for name, B in scans.items()},
               transverse=[dict(B_t_mG=t, n_10ms=float(n)) for t, n in zip(TRANSVERSE_MG, part["transverse"])], noise={})
    for name, xs in points:
        out["noise"][name] = dict(x=list(map(float, xs)), B_G=float(xs[index]), averages=[])
        for sigma in FIELD_NOISE_MG:
            axial, wa, iso, wi = quad[(name, sigma)]
            va, vi = part[(name, sigma, "axial")], part[(name, sigma, "isotropic")]
            out["noise"][name]["averages"].append(dict(sigma_mG=sigma, axial=float(np.dot(wa, va)), isotropic=float(np.dot(wi, vi)),
                                                       nan_nodes=int(np.sum(~np.isfinite(va)) + np.sum(~np.isfinite(vi)))))
    O.save(directory, "field.json", out)
    os.remove(os.path.join(directory, "field_partial.json"))


NEAR_G, NEAR_STEP_G = 1.25, 0.025                                # of the scan about zero field in finer steps (run_field_near)


def run_field_near(problem, directory, index=-1, workers=WORKERS):
    """adds to field.json, under "near", the axial scan of run_field about zero field in the steps that its resonances need"""
    x = np.array(O.load(directory, "optimum.json")["refinement"]["x"], float)
    B = np.linspace(-NEAR_G, NEAR_G, int(round(2 * NEAR_G / NEAR_STEP_G)) + 1)
    vals = _resumable(directory, "field_near_partial.json", [(problem, x, float(b), 0.0, index) for b in B], _field_point, workers)
    field = O.load(directory, "field.json")
    field["near"] = [dict(B_G=float(b), n_10ms=float(n)) for b, n in zip(B, vals)]
    O.save(directory, "field.json", field)
    os.remove(os.path.join(directory, "field_near_partial.json"))


def _fixed_point(args):
    """<n> after 10 ms with the tones of the coordinates x held in the laboratory (problem.held) at the field (Bz, Bt); with the problem's
    axial levels, or with N, a fifth argument (run_field_fixed with levels)"""
    problem, x, Bz, Bt = args[:4]
    try:
        s = problem.held(x, Bz)
        problem.transverse_G = Bt
        value = after(problem, s, N=args[4] if len(args) > 4 else None)[0]
    except (LB.SolverError, ValueError):                         # core.d1.SecularError is a ValueError
        value = float("nan")
    problem.transverse_G = 0.0
    return value


def run_field_fixed(problem, directory, index=-1, workers=WORKERS, levels=None):
    """The field dependence of run_field for an experiment whose lasers do not follow the field: the four tones keep the frequencies,
    powers and polarizations of the default optimum while the field changes. Adds to field.json, under "fixed": the axial scan within
    +-30 mG of the optimum, the transverse scan, the field of the optimum reversed (B_z -> -B_z) and the averages over the quasi-static
    Gaussian field noise of FIELD_NOISE_MG, along the axis and isotropic, as in run_field, whose tones are re-tuned at every field. With
    levels, only the entries computed across the axis are computed again, as run_field does with levels"""
    if levels is not None:
        return tilted_again(problem, directory, levels, index, workers, fixed=True)
    opt = O.load(directory, "optimum.json")
    field = O.load(directory, "field.json")
    x = np.array(opt["refinement"]["x"], float)
    B0 = float(x[index])
    half, step = FIELD_SCANS[-1][1], FIELD_SCANS[-1][2]
    finest = B0 + np.linspace(-half, half, int(round(2 * half / step)) + 1)
    jobs, layout = [], []

    def add(label, points):
        layout.append((label, len(points)))
        jobs.extend((problem, x, bz, bt) for bz, bt in points)
    add("finest", [(b, 0.0) for b in finest])
    add("transverse", [(B0, 1e-3 * t) for t in TRANSVERSE_MG])
    add("reversed", [(-B0, 0.0)])
    quad = {}
    for sigma in FIELD_NOISE_MG:
        axial, wa, iso, wi = _noise_points(B0, 1e-3 * sigma)
        quad[sigma] = (wa, wi)
        add((sigma, "axial"), axial)
        add((sigma, "isotropic"), iso)
    vals = _resumable(directory, "field_fixed_partial.json", jobs, _fixed_point, workers)
    part, k_ = {}, 0
    for label, n in layout:
        part[label] = vals[k_:k_ + n]
        k_ += n
    field["fixed"] = dict(B_opt_G=B0, finest=[dict(B_G=float(b), n_10ms=float(v)) for b, v in zip(finest, part["finest"])],
                          transverse=[dict(B_t_mG=t, n_10ms=float(v)) for t, v in zip(TRANSVERSE_MG, part["transverse"])],
                          reversed=dict(B_G=-B0, n_10ms=float(part["reversed"][0])), averages=[])
    for sigma in FIELD_NOISE_MG:
        wa, wi = quad[sigma]
        va, vi = part[(sigma, "axial")], part[(sigma, "isotropic")]
        field["fixed"]["averages"].append(dict(sigma_mG=sigma, axial=float(np.dot(wa, va)), isotropic=float(np.dot(wi, vi)),
                                               nan_nodes=int(np.sum(~np.isfinite(va)) + np.sum(~np.isfinite(vi)))))
    O.save(directory, "field.json", field)
    os.remove(os.path.join(directory, "field_fixed_partial.json"))


def tilted_plan(problem, directory, levels, index=-1, fixed=False):
    """the evaluations that tilted_again needs: (the sets of coordinates, {(set, entry): tilted nodes (Bz, Bt)}, jobs, their keys). The
    entries are the transverse scan, without its point along the axis, and the isotropic noise averages, at the optimum and, for run_field,
    at the other optimum of a restarted search; every tilted node is evaluated with levels axial levels, and every axial field among them
    along the axis with levels and with the problem's own levels"""
    opt = O.load(directory, "optimum.json")
    x = np.array(opt["refinement"]["x"], float)
    others = sorted(opt["refinement"].get("other_searches", []), key=lambda q: q["n_10ms"])
    sets = dict([("optimum", x)] + ([("other", np.array(others[0]["x"], float))] if others and not fixed else []))
    entries = {}
    for name, xs in sets.items():
        if name == "optimum":
            entries[(name, "transverse")] = [(float(xs[index]), 1e-3 * t) for t in TRANSVERSE_MG if t > 0]
        for sigma in FIELD_NOISE_MG:
            entries[(name, sigma)] = _noise_points(float(xs[index]), 1e-3 * sigma)[2]
    job = (lambda xs, bz, bt, N: (problem, xs, bz, bt, N)) if fixed else (lambda xs, bz, bt, N: (problem, xs, bz, bt, index, N))
    jobs, keys = [], []
    for (name, entry), nodes in entries.items():
        for k, (bz, bt) in enumerate(nodes):
            jobs.append(job(sets[name], bz, bt, levels))
            keys.append(("tilted", name, entry, k))
    for name, bz in sorted({(name, bz) for (name, entry), nodes in entries.items() for bz, bt in nodes}):
        for N in (levels, None):
            jobs.append(job(sets[name], bz, 0.0, N))
            keys.append(("axial", name, bz, N))
    return sets, entries, jobs, keys


def tilted_rescaled(field, problem, levels, entries, values, fixed=False):
    """field.json with its entries computed across the axis replaced: each tilted value, computed with levels axial levels, is multiplied
    by the zero-tilt ratio n(Bz, 0; N) / n(Bz, 0; levels) at its axial field, N the problem's axial levels, and the transverse scan and the
    isotropic averages are formed from the products. values maps the keys of tilted_plan to <n> after 10 ms. The record "tilted" (under
    "fixed" for run_field_fixed) states the levels and the scaling; every entry it changed carries its levels"""
    ratio = lambda name, bz: values[("axial", name, bz, None)] / values[("axial", name, bz, levels)]
    scaled = {key: values[("tilted",) + key] * ratio(key[0], entries[key[:2]][key[2]][0]) for key in
              [(name, entry, k) for (name, entry), nodes in entries.items() for k in range(len(nodes))]}
    target = field["fixed"] if fixed else field
    rows, nodes = target["transverse"], entries[("optimum", "transverse")]
    tilted = [r for r in rows if r["B_t_mG"] > 0]
    assert len(tilted) == len(nodes)
    for k, r in enumerate(tilted):
        bz = nodes[k][0]
        r.update(n_10ms=float(scaled[("optimum", "transverse", k)]), n_10ms_levels=float(values[("tilted", "optimum", "transverse", k)]),
                 zero_tilt_ratio=float(ratio("optimum", bz)), levels=levels)
    averages = {"optimum": target["averages"]} if fixed else {name: q["averages"] for name, q in field["noise"].items()}
    for name, rows in averages.items():
        for r in rows:
            nodes = entries[(name, r["sigma_mG"])]
            w = _noise_points(0.0, 1e-3 * r["sigma_mG"])[3]
            v = np.array([scaled[(name, r["sigma_mG"], k)] for k in range(len(nodes))])
            r.update(isotropic=float(np.dot(w, v)), isotropic_levels=levels, nan_nodes=int(r.get("nan_nodes", 0)) if np.all(np.isfinite(v))
                     else int(np.sum(~np.isfinite(v))))
    target["tilted"] = dict(levels=levels, N=problem.N, scaling="n(Bz, Bt; levels) n(Bz, 0; N) / n(Bz, 0; levels), Bz the axial field of "
                            "each tilted node", entries="the transverse scan without its point along the axis, and the isotropic averages")
    return field


def tilted_again(problem, directory, levels, index=-1, workers=WORKERS, fixed=False):
    """the entries of field.json computed across the axis (by run_field, or by run_field_fixed when fixed) computed again with levels axial
    levels, which take less time than the problem's own in the coherent model of a tilted field, and multiplied by the zero-tilt ratio at the
    axial field of each, from evaluations along the axis with both numbers of levels (tilted_rescaled). At the optimum of chapter 7, with
    its tones held, the ratio of the tilted value to the value without noise agrees between 20 and 46 axial levels within 0.1 percent, and
    the scaled value within 0.2 percent, at eight nodes of the noise quadrature and transverse fields up to 200 mG, where <n> reaches 1.8;
    every other entry of field.json is kept"""
    sets, entries, jobs, keys = tilted_plan(problem, directory, levels, index, fixed)
    problem.tilted_levels = levels
    values = dict(zip(keys, _resumable(directory, "field_tilted_partial.json", jobs, _fixed_point if fixed else _field_point, workers)))
    field = tilted_rescaled(O.load(directory, "field.json"), problem, levels, entries, values, fixed)
    O.save(directory, "field.json", field)
    os.remove(os.path.join(directory, "field_tilted_partial.json"))


def configuration(problem):
    """the configuration of the model to which computed values belong, which a checkpoint of _resumable records: the problem and the class
    of its present model, the coherent blocks, the treatment of a field across the axis (core.d1.CoherentModel) and the size of the basis
    (internal sublevels and axial levels, the axial levels of the tilted evaluations, the nodes of the emission pattern)"""
    from . import d1
    model = getattr(problem, "model", None)
    blocks = [dict(ground=[list(g) for g in b["ground"]], excited=[list(e) for e in b["excited"]]) for b in getattr(model, "coherent", [])]
    tilted = "%s (%s)" % (d1.CoherentModel.__name__, d1.CoherentModel.TREATMENT) if hasattr(problem, "model_at") else None
    return dict(problem=type(problem).__name__, model=type(model).__name__, blocks=blocks, transverse=tilted,
                sublevels=2 * len(d1.structure.STATES), levels=getattr(problem, "N", None), tilted_levels=getattr(problem, "tilted_levels", None),
                motion=getattr(getattr(problem, "motion", None), "name", None), U_MHz=getattr(problem, "U_MHz", None), nodes=d1.EMISSION_NODES)


NOISE_SAMPLER = ("_noise_points 1: along the axis 9 Gauss-Hermite nodes; isotropic 7 Gauss-Hermite nodes in the axial component times 5 "
                 "Gauss-Laguerre nodes in B_t^2 / 2 sigma^2")         # the version of the sampler of the field noise, changed with it
CODE = ("config.py", "core/constants.py", "core/structure.py", "core/trap.py", "core/oscillator.py", "core/motion.py", "core/lindblad.py",
        "core/dressed.py", "core/threelevel.py", "core/parameters.py", "core/d1.py", "core/manifold.py")   # the modules that compute <n>


def code_hash(files=CODE):
    """the SHA-1 of the source of the modules that compute <n> (CODE), relative to the root of the repository"""
    import hashlib
    h = hashlib.sha1()
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    for name in files:
        with open(os.path.join(root, name), "rb") as fh:
            h.update(name.encode() + b"\0" + fh.read())
    return h.hexdigest()


def fingerprint(jobs):
    """what the values of a checkpoint depend on besides the arguments of each job: the code (code_hash), the configuration of the model
    (configuration, with the size of the basis), the settings of the optimum from which the jobs start (the parent: the coordinates of
    each job), the start (the temperatures of the default start of config.py and the internal state of core.d1.Model.start), and the
    sampler of the field noise and the Krylov dimension of the evolution"""
    from . import d1
    import inspect
    parents = sorted({tuple(float(v) for v in np.ravel(j[1])) for j in jobs})
    internal = inspect.signature(d1.Model.start).parameters["state"].default
    return dict(code=code_hash(), configuration=configuration(jobs[0][0]), parents=[list(q) for q in parents],
                start=dict(name="default", T_uK=list(O.par.STARTS["default"]), internal=list(internal)), sampler=NOISE_SAMPLER,
                krylov=LB.KRYLOV_DIM)


def checkpoint_key(jobs):
    """the key of a checkpoint of _resumable: the fingerprint of the jobs and their arguments after the problem"""
    import hashlib
    return hashlib.sha1(repr((fingerprint(jobs), [j[1:] for j in jobs])).encode()).hexdigest()


def checkpoint_values(path, key):
    """the values of the checkpoint at path, {job index: value}, if it was written for the key, that is for the same jobs with the same
    fingerprint; a checkpoint written for another model, code, parent, start, basis or sampler is rejected and gives none"""
    if os.path.exists(path):
        saved = O.load(os.path.dirname(path), os.path.basename(path))
        if saved.get("key") == key:
            return {int(i): v for i, v in saved["values"].items()}
    return {}


def _resumable(directory, name, jobs, function, workers, every=20):
    """function over the jobs in a pool, with the values finished so far saved every so many to the file name in directory, so that a run
    stopped midway resumes where it stopped; the file is reused only for the same list of jobs (their arguments after the problem) and the
    same fingerprint (checkpoint_key: the code, the model, the parent settings, the start, the basis and the sampler), so that values
    computed otherwise are never mixed in; the file records the fingerprint"""
    import json
    key = checkpoint_key(jobs)
    path = os.path.join(directory, name)
    done = checkpoint_values(path, key)
    todo = [i for i in range(len(jobs)) if i not in done]
    with Pool(workers) as pool:
        for n, (i, v) in enumerate(zip(todo, pool.imap(function, [jobs[i] for i in todo], chunksize=1)), 1):
            done[i] = v
            if n % every == 0 or n == len(todo):                    # written whole, then renamed, so that a stop never leaves half a file
                with open(path + ".tmp", "w", encoding="utf-8", newline="\n") as fh:
                    json.dump(dict(key=key, fingerprint=fingerprint(jobs), values={str(k): float(x) for k, x in done.items()}), fh)
                os.replace(path + ".tmp", path)
    return [done[i] for i in range(len(jobs))]


def run_transfer(problem, directory):
    """<n> after 10 ms from each start at the settings of the default optimum, which the optimum of each start improves on"""
    s = problem.settings(np.array(O.load(directory, "optimum.json")["refinement"]["x"]))
    O.save(directory, "transfer.json", {start: after(problem, s, start=start)[0] for start in O.par.STARTS})
