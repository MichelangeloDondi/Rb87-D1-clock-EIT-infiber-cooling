"""The placement of the settings with the master equation, shared by the chapters, so that every chapter optimizes, scans and validates in
the same way and writes the same results files:

    run_map(model)            map.json         <n> after 10 ms and stationary over the detuning and the probe ratio, each at its best
                                               placement p and delta = 0 (the placement is searched over x = (p - 1) Delta / Gamma)
    run_optimum(model)        optimum.json     the refinement of the best map point in all four settings, at delta free and at delta = 0,
                                               <n>(t) at both, and the tolerances in the power and in delta
    run_validation(model)     validation.json  the convergence of the optimum in the axial levels, the emission pattern, the start state,
                                               the Krylov dimension, the stationary solver, and the exact diagonalization of a smaller space

The model is a core.threelevel.Model; the four settings are those of core.threelevel.Settings. The refinement uses the coordinates log Delta,
log r, the offset epsilon of the narrow resonance from the red sideband, and delta, in which the valley of <n> is not diagonal.
RUN_WORKERS sets the number of processes (default 8; each holds less than 0.6 GB in chapter 1 and less than 1 GB in chapter 2).
"""
import json
import os
import time
from dataclasses import asdict
from multiprocessing import Pool
import numpy as np
from scipy.optimize import minimize, minimize_scalar
from . import threelevel as T

WORKERS = int(os.environ.get("RUN_WORKERS", "8"))
MAP_DETUNINGS = list(np.round(np.logspace(np.log10(50.0), np.log10(1000.0), 13), 3))
MAP_RATIOS = list(np.round(np.logspace(np.log10(0.005), np.log10(0.15), 11), 5))
PLACEMENT_BOUND = 2.0
CURVE_TIMES_US = np.unique(np.concatenate([np.logspace(-1, 4, 41), np.linspace(250.0, 1e4, 40)]))   # logarithmic, and dense on a linear axis


def save(directory, name, data):
    os.makedirs(directory, exist_ok=True)
    with open(os.path.join(directory, name), "w") as f:
        json.dump(data, f, indent=1)


def load(directory, name):
    with open(os.path.join(directory, name)) as f:
        return json.load(f)


def placement(x, Delta_MHz):
    return 1 + x * T.GAMMA / (T.TWO_PI * Delta_MHz)


# the map ----------------------------------------------------------------------------------------------------------------------------------
def _value(model, which, Delta_MHz, ratio, x):
    s = T.Settings(Delta_MHz, placement(x, Delta_MHz), ratio, 0.0)
    return model.after(s)[0] if which == "10ms" else model.stationary(s)[0]


def _best_placement(model, which, Delta_MHz, ratio):
    """the placement x that minimizes log <n> over |x| < PLACEMENT_BOUND: a coarse scan, then Brent's method around the best scan point"""
    xs = np.linspace(-PLACEMENT_BOUND, PLACEMENT_BOUND, 9)
    vals = [np.log(_value(model, which, Delta_MHz, ratio, x)) for x in xs]
    i = int(np.argmin(vals))
    lo, hi = xs[max(i - 1, 0)], xs[min(i + 1, len(xs) - 1)]
    r = minimize_scalar(lambda x: np.log(_value(model, which, Delta_MHz, ratio, x)), bounds=(lo, hi), method="bounded",
                        options=dict(xatol=2e-3))
    return (float(r.x), float(np.exp(r.fun))) if r.fun < vals[i] else (float(xs[i]), float(np.exp(vals[i])))


def _map_point(args):
    model, Delta_MHz, ratio = args
    t = time.time()
    x10, v10 = _best_placement(model, "10ms", Delta_MHz, ratio)
    xss, vss = _best_placement(model, "ss", Delta_MHz, ratio)
    return dict(Delta_MHz=Delta_MHz, ratio=ratio, x_10ms=x10, n_10ms=v10, x_ss=xss, n_ss=vss, seconds=time.time() - t)


def run_map(model, directory, workers=WORKERS):
    jobs = sorted([(model, d, r) for d in MAP_DETUNINGS for r in MAP_RATIOS], key=lambda j: -j[1])
    with Pool(workers) as pool:
        points = pool.map(_map_point, jobs, chunksize=1)
    save(directory, "map.json", dict(detunings=MAP_DETUNINGS, ratios=MAP_RATIOS, points=points))


# the optimum ------------------------------------------------------------------------------------------------------------------------------
def _objective(v, model, fixed_delta):
    lD, lr, eps = v[:3]
    dk = 0.0 if fixed_delta else v[3]
    D = 10 ** lD
    return np.log(model.after(T.Settings(D, T.placement_for(D, dk, eps), 10 ** lr, dk))[0])


def refine(args):
    """Nelder-Mead from the start point (Delta, ratio, x) of the map in log Delta, log r, epsilon (kHz) and, unless fixed at zero, delta (kHz)"""
    model, start, fixed_delta = args
    D0 = start["Delta_MHz"]
    v0 = [np.log10(D0), np.log10(start["ratio"]), T.epsilon_for(D0, 0.0, placement(start["x_10ms"], D0))] + ([] if fixed_delta else [0.0])
    steps = [0.04, 0.06, 2.0] + ([] if fixed_delta else [8.0])
    simplex = np.array([v0] + [np.array(v0) + np.eye(len(v0))[k] * steps[k] for k in range(len(v0))])
    res = minimize(_objective, v0, args=(model, fixed_delta), method="Nelder-Mead",
                   options=dict(initial_simplex=simplex, xatol=2e-3, fatol=2e-4, maxfev=400))
    lD, lr, eps = res.x[:3]
    dk = 0.0 if fixed_delta else float(res.x[3])
    D = float(10 ** lD)
    return dict(Delta_MHz=D, ratio=float(10 ** lr), epsilon_kHz=float(eps), delta_kHz=dk, placement=T.placement_for(D, dk, eps),
                n_10ms=float(np.exp(res.fun)), evaluations=int(res.nfev), converged=bool(res.success))


def _scan(args):
    model, which, value, best = args
    D, r, p, dk = best["Delta_MHz"], best["ratio"], best["placement"], best["delta_kHz"]
    if which == "power":
        p = p * (1 + value / 100)
    else:
        dk = value
    s = T.Settings(D, p, r, dk)
    return dict(value=value, n_10ms=model.after(s)[0], n_ss=model.stationary(s)[0])


def settings_of(entry):
    return T.Settings(entry["Delta_MHz"], entry["placement"], entry["ratio"], entry["delta_kHz"])


def run_optimum(model, directory, workers=WORKERS, alternatives=()):
    """the optimum of model from the best point of its map, and the refined optimum of each alternative model (a model that differs in a
    discrete choice) from the same point"""
    start = min(load(directory, "map.json")["points"], key=lambda p: p["n_10ms"])
    with Pool(min(workers, 2 + len(alternatives))) as pool:
        out = pool.map(refine, [(model, start, False), (model, start, True)] + [(m, start, False) for m in alternatives])
    best, best0, others = out[0], out[1], out[2:]
    s, s0 = settings_of(best), settings_of(best0)
    n_10, lost = model.after(s)
    n_ss, loss_rate = model.stationary(s)
    with Pool(workers) as pool:
        sp = pool.map(_scan, [(model, "power", float(v), best) for v in np.linspace(-8.0, 8.0, 21)])
        sd = pool.map(_scan, [(model, "delta", float(v), best) for v in np.linspace(best["delta_kHz"] - 12.0, best["delta_kHz"] + 12.0, 21)])
    save(directory, "optimum.json", dict(
        model=asdict(model), settings=model.describe(s), n_10ms=n_10, lost_10ms=lost, n_ss=n_ss,
        loss_rate_per_s=loss_rate, refinement=best,
        delta_zero=dict(settings=model.describe(s0), n_10ms=best0["n_10ms"], n_ss=model.stationary(s0)[0], refinement=best0,
                        closed=T.closed_form(s0)),
        alternatives=[dict(model=asdict(m), settings=m.describe(settings_of(o)), n_10ms=o["n_10ms"],
                           n_ss=m.stationary(settings_of(o))[0], refinement=o) for m, o in zip(alternatives, others)],
        omega_z_kHz=T.OMEGA_Z / T.TWO_PI * 1e3, eta=T.ETA, N=T.N_BOUND, nbar_start=T.NBAR_START, Gamma_MHz=T.GAMMA / T.TWO_PI, b1=T.B1,
        start_from_map=start, times_us=CURVE_TIMES_US.tolist(), n_t=model.curve(s, CURVE_TIMES_US),
        n_t_delta_zero=model.curve(s0, CURVE_TIMES_US), scan_power=sp, scan_delta=sd))


# the validation ---------------------------------------------------------------------------------------------------------------------------
def _validate(args):
    model, name, s = args
    if name.startswith("N="):
        N = int(name[2:])
        return name, model.after(s, N=N)[0], model.stationary(s, N=min(N, 41), direct=N <= 24)[0]
    if name == "nodes":
        return name, model.after(s, nodes=16)[0], model.stationary(s, nodes=16)[0]
    if name == "start":
        return name, model.after(s, internal=(0.5, 0.5))[0], None
    if name == "krylov":
        return name, model.after(s, m=36)[0], model.stationary(s, N=T.N_BOUND, direct=False)[0]
    if name == "dense":
        # the exact exponential of the dense generator at 16 axial levels, by its eigenvectors, against the Krylov route of the curves
        N = 16
        L = model.build(s, N)
        lam, R = np.linalg.eig(L.matrix().toarray())
        c = np.linalg.solve(R, T.start(N).ravel())
        exact = [T.occupation((R @ (c * np.exp(lam * t))).reshape(3 * N, 3 * N), N) for t in CURVE_TIMES_US]
        kry = [T.occupation(st, N) for st in L.evolve_many(T.start(N), CURVE_TIMES_US, per_decade=1, m=40, tol=1e-5)]
        return name, dict(times_us=CURVE_TIMES_US.tolist(), exact=exact, krylov=kry), None


def run_validation(model, directory, workers=WORKERS, extra=None):
    """the standard validation of the optimum; extra(model, s), if given, adds chapter-specific entries computed in this process"""
    s = settings_of(load(directory, "optimum.json")["refinement"])
    names = ["N=%d" % N for N in (20, 25, 29, 33, 37, 41)] + ["nodes", "start", "krylov", "dense"]
    with Pool(min(workers, len(names))) as pool:
        out = pool.map(_validate, [(model, n, s) for n in names], chunksize=1)
    data = {name: dict(n_10ms=a, n_ss=b) for name, a, b in out}
    if extra:
        data.update(extra(model, s))
    save(directory, "validation.json", data)
