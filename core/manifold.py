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
import time
from multiprocessing import Pool
import numpy as np
from . import motion as MO, threelevel as T, lindblad as LB, optimize as O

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
    """the population of each internal state of each block, normalized to the atoms still trapped"""
    pops, out, i = L.populations(x), [], 0
    for nb in _blocks(L):
        out.append(pops[i:i + nb * L.N].reshape(nb, L.N).sum(axis=1))
        i += nb * L.N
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


def evolution(problem, s, times_us, start="default", kept=False):
    """<n>(t), the axial populations and the internal populations at the given times (t > 0), and with kept the fraction of atoms still
    trapped; for a cloud, the means over the atoms of its sites still trapped, as in after(), the axial populations of each site padded
    to problem.N levels, so that <n>, the populations and the internal populations describe the same atoms"""
    if _moving(problem):
        return problem.evolution(s, times_us, start, kept)
    c = _cloud(problem, start)
    if c is not None:
        parts = [evolution(site, s, times_us, start, kept=True) for site in c["sites"]]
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
    states = L.evolve_many(problem.initial(L, start), times_us, per_decade=1, m=40, tol=1e-5)
    out = ([occupation(L, x) for x in states], [motional_populations(L, x).tolist() for x in states],
           [[p.tolist() for p in internal_populations(L, x)] for x in states])
    return out + ([float(np.real(L.trace(x))) for x in states],) if kept else out


def _log_after(args):
    problem, x, start = args
    try:
        return float(np.log(after(problem, problem.settings(x), start=start)[0]))
    except (LB.SolverError, ValueError, FloatingPointError):          # core.d1.SecularError is a ValueError
        return BAD


def pattern_search(problem, x0, start, pool, max_iterations=60, scale=1.0, expand=1.0):
    """a parallel compass search on log <n> after 10 ms: at each iteration the 2n points x +- step_i e_i are evaluated together; the best
    replaces x if it lowers log <n> by more than 1e-4, and otherwise every step is halved, until each step is below its tolerance. With
    expand > 1, a move that repeats the previous one, along the same coordinate and in the same direction, doubles the step of that
    coordinate, up to expand times its initial value, so that a long valley is followed in few iterations. The coordinates listed in
    problem.frozen, if any, stay at their values in x0"""
    x = np.array(x0, float)
    first = scale * np.array(problem.steps, float)
    steps = first.copy()
    free = [i for i in range(len(x)) if i not in getattr(problem, "frozen", ())]     # the coordinates searched; the others stay at x0
    fx = pool.map(_log_after, [(problem, x, start)])[0]
    evaluations, iterations, path, last = 1, 0, [(x.tolist(), fx)], None
    while iterations < max_iterations:
        iterations += 1
        cands = [problem.clip(x + sgn * steps[i] * np.eye(len(x))[i]) for i in free for sgn in (1, -1)]
        vals = pool.map(_log_after, [(problem, c, start) for c in cands], chunksize=1)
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
        if np.all(steps[free] < np.array(problem.tolerances)[free]):
            return x, fx, dict(evaluations=evaluations, iterations=iterations, converged=True, path=path)
    return x, fx, dict(evaluations=evaluations, iterations=iterations, converged=False, path=path)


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
        x, fx, info = pattern_search(problem, begin, start, pool, scale=0.25 if smaller else 1.0, expand=expand)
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
        omega_z_kHz=T.OMEGA_Z / T.TWO_PI * 1e3, eta=T.ETA, N=problem.N, nbar_start=rec["nbar"], Gamma_MHz=T.GAMMA / T.TWO_PI,
        times_us=O.CURVE_TIMES_US.tolist(), n_t=n_t, dynamics_times_us=O.DYNAMICS_TIMES_US, populations=pops, internal_10ms=internal[-1],
        scan_power=[dict(value=float(v), **q) for v, q in zip(power, scans[:21])],
        scan_delta=[dict(value=float(s.delta_eff_kHz + v), **q) for v, q in zip(detuning, scans[21:])]))
    os.remove(os.path.join(directory, search))


def _map_point(args):
    problem, x, i, j, which = args
    s = problem.settings(x)
    try:
        return i, j, (after(problem, s)[0] if which == "10ms" else stationary(problem, s)[0])
    except (LB.SolverError, ValueError):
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
    with Pool(workers) as pool:
        out = pool.map(_map_point, jobs, chunksize=1)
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


def run_previous(problem, directory, x0):
    """<n>(t) from the default start at the coordinates x0 of the optimum of the previous chapter, in the model of this chapter: with the
    optimum of this chapter, it shows how much the refinement of the model moves the result before and after the settings are optimized
    again"""
    s = problem.settings(np.array(x0, float))
    n_t, _, _ = evolution(problem, s, O.CURVE_TIMES_US, "default")
    O.save(directory, "previous.json", dict(x=list(map(float, x0)), times_us=O.CURVE_TIMES_US.tolist(), n_t=n_t,
                                            n_10ms=after(problem, s)[0]))


FIELD_NOISE_MG = (0.1, 0.3, 1.0, 3.0, 10.0, 30.0)   # rms values of a quasi-static field noise, along the axis or in each component, mG
FIELD_SCANS = (("wide", 4.0, 0.25), ("fine", 0.25, 0.01), ("finest", 0.03, 0.001))   # (name, half-range, step) of the axial scans, G;
                                                                                     # the wide one about zero, the others about the optimum
TRANSVERSE_MG = (0.0, 0.3, 1.0, 2.0, 3.0, 5.0, 10.0, 20.0, 30.0, 50.0, 100.0, 200.0)   # the transverse fields of the scan, mG


def _field_point(args):
    problem, x, Bz, Bt, index = args
    y = np.array(x, float)
    y[index] = Bz
    problem.transverse_G = Bt
    try:
        return after(problem, problem.settings(y))[0]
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


def run_field(problem, directory, index=-1, workers=WORKERS):
    """<n> after 10 ms from the default start at the settings of the default optimum against the magnetic field, whose axial component is
    the coordinate index of the problem: along the axis over the scans of FIELD_SCANS, the wide one about zero and the finer ones about
    the optimum; against a transverse field of TRANSVERSE_MG; and averaged over a quasi-static Gaussian field noise of each rms in
    FIELD_NOISE_MG, along the axis alone and isotropic. The same averages are computed at the other optimum of a restarted search, when
    there is one. A field at which two tones treated incoherently come within core.d1.SECULAR_MIN_MHZ of a two-photon resonance is outside
    the model and gives nan"""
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


def _resumable(directory, name, jobs, function, workers, every=20):
    """function over the jobs in a pool, with the values finished so far saved every so many to the file name in directory, so that a run
    stopped midway resumes where it stopped; the file is reused only for the same list of jobs (their arguments after the problem)"""
    import hashlib
    import json
    key = hashlib.sha1(repr([j[1:] for j in jobs]).encode()).hexdigest()
    path = os.path.join(directory, name)
    done = {}
    if os.path.exists(path):
        saved = O.load(directory, name)
        if saved.get("key") == key:
            done = {int(i): v for i, v in saved["values"].items()}
    todo = [i for i in range(len(jobs)) if i not in done]
    with Pool(workers) as pool:
        for n, (i, v) in enumerate(zip(todo, pool.imap(function, [jobs[i] for i in todo], chunksize=1)), 1):
            done[i] = v
            if n % every == 0 or n == len(todo):                    # written whole, then renamed, so that a stop never leaves half a file
                with open(path + ".tmp", "w") as fh:
                    json.dump(dict(key=key, values={str(k): float(x) for k, x in done.items()}), fh)
                os.replace(path + ".tmp", path)
    return [done[i] for i in range(len(jobs))]


def run_transfer(problem, directory):
    """<n> after 10 ms from each start at the settings of the default optimum, which the optimum of each start improves on"""
    s = problem.settings(np.array(O.load(directory, "optimum.json")["refinement"]["x"]))
    O.save(directory, "transfer.json", {start: after(problem, s, start=start)[0] for start in O.par.STARTS})
