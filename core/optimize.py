"""The placement of the settings with the master equation, shared by the chapters, so that every chapter optimizes, scans and validates in
the same way and writes the same results files:

    run_map(model)            map.json         <n> after 10 ms and stationary over the detuning and the probe ratio, each at its best
                                               placement p and delta = 0 (the placement is searched over x = (p - 1) Delta / Gamma)
    run_optimum(model)        optimum.json     the refinement of the best map point in all four settings, at delta free and at delta = 0,
                                               <n>(t) at both, the axial distribution at a few times, and the tolerances in the power and
                                               in delta
    run_validation(model)     validation.json  the convergence of the optimum in the axial levels, the emission pattern, the start state,
                                               the Krylov dimension, the stationary solver, and the exact diagonalization of a smaller space

Each function takes the start, a name of core.parameters.STARTS: the default cloud, or a colder or a hotter one, each with a thermal axial
distribution over the bound levels. The default start writes the files above; the others write map_colder.json, optimum_hotter.json, and
so on.

The model is a core.threelevel.Model; the four settings are those of core.threelevel.Settings. The refinement uses the coordinates log Delta,
log r, the offset epsilon of the narrow resonance from the red sideband, and delta, in which the valley of <n> is not diagonal.
RUN_WORKERS sets the number of processes (default 8; each holds less than 0.6 GB in chapter 1).
"""
import json
import os
import time
from multiprocessing import Pool
import numpy as np
from scipy.optimize import minimize, minimize_scalar
from . import threelevel as T, trap, parameters as par

WORKERS = int(os.environ.get("RUN_WORKERS", "8"))
MAP_DETUNINGS = list(np.round(np.logspace(np.log10(50.0), np.log10(1000.0), 13), 3))
MAP_RATIOS = list(np.round(np.logspace(np.log10(0.005), np.log10(0.15), 11), 5))
PLACEMENT_BOUND = 2.0
DYNAMICS_TIMES_US = [0.0, 300.0, 1000.0, 3000.0, 10000.0]                 # the times of the axial distributions P_n
CURVE_TIMES_US = np.unique(np.concatenate([np.logspace(-1, 4, 41), np.linspace(250.0, 1e4, 40)]))   # logarithmic, and dense on a linear axis


def nbar_of(start):
    """the mean axial occupation of the named start of core.parameters.STARTS"""
    return float(trap.thermal_occupation(par.STARTS[start][1]))


def filename(base, start):
    """map.json for the default start, map_colder.json for the colder one, and so on"""
    return base + ".json" if start == "default" else "%s_%s.json" % (base, start)


def start_record(start):
    return dict(name=start, T_radial_uK=par.STARTS[start][0], T_axial_uK=par.STARTS[start][1], nbar=nbar_of(start))


def save(directory, name, data):
    os.makedirs(directory, exist_ok=True)
    with open(os.path.join(directory, name), "w", encoding="utf-8", newline="\n") as f:
        json.dump(data, f, indent=1)


def load(directory, name):
    with open(os.path.join(directory, name), encoding="utf-8") as f:
        return json.load(f)


def placement(x, Delta_MHz):
    return 1 + x * T.GAMMA / (T.TWO_PI * Delta_MHz)


# the map ----------------------------------------------------------------------------------------------------------------------------------
def _value(model, which, Delta_MHz, ratio, x, nbar):
    s = T.Settings(Delta_MHz, placement(x, Delta_MHz), ratio, 0.0)
    return model.after(s, nbar=nbar)[0] if which == "10ms" else model.stationary(s)[0]


def _best_placement(model, which, Delta_MHz, ratio, nbar):
    """the placement x that minimizes log <n> over |x| < PLACEMENT_BOUND: a coarse scan, then Brent's method around the best scan point"""
    f = lambda x: np.log(_value(model, which, Delta_MHz, ratio, x, nbar))
    xs = np.linspace(-PLACEMENT_BOUND, PLACEMENT_BOUND, 9)
    vals = [f(x) for x in xs]
    i = int(np.argmin(vals))
    lo, hi = xs[max(i - 1, 0)], xs[min(i + 1, len(xs) - 1)]
    r = minimize_scalar(f, bounds=(lo, hi), method="bounded", options=dict(xatol=2e-3))
    return (float(r.x), float(np.exp(r.fun))) if r.fun < vals[i] else (float(xs[i]), float(np.exp(vals[i])))


def _map_point(args):
    model, Delta_MHz, ratio, nbar, stationary = args
    t = time.time()
    out = dict(Delta_MHz=Delta_MHz, ratio=ratio)
    out["x_10ms"], out["n_10ms"] = _best_placement(model, "10ms", Delta_MHz, ratio, nbar)
    if stationary:
        out["x_ss"], out["n_ss"] = _best_placement(model, "ss", Delta_MHz, ratio, nbar)
    out["seconds"] = time.time() - t
    return out


def run_map(model, directory, start="default", workers=WORKERS):
    """the map for the named start; the stationary state does not depend on the start, so a start other than the default takes the
    stationary values from the map of the default start"""
    default = start == "default"
    jobs = sorted([(model, d, r, nbar_of(start), default) for d in MAP_DETUNINGS for r in MAP_RATIOS], key=lambda j: -j[1])
    with Pool(workers) as pool:
        points = pool.map(_map_point, jobs, chunksize=1)
    if not default:
        ss = {(p["Delta_MHz"], p["ratio"]): p for p in load(directory, "map.json")["points"]}
        for p in points:
            p.update(x_ss=ss[(p["Delta_MHz"], p["ratio"])]["x_ss"], n_ss=ss[(p["Delta_MHz"], p["ratio"])]["n_ss"])
    save(directory, filename("map", start), dict(start=start_record(start), detunings=MAP_DETUNINGS, ratios=MAP_RATIOS, points=points))


# the optimum ------------------------------------------------------------------------------------------------------------------------------
def _objective(v, model, fixed_delta, nbar):
    lD, lr, eps = v[:3]
    dk = 0.0 if fixed_delta else v[3]
    D = 10 ** lD
    return np.log(model.after(T.Settings(D, T.placement_for(D, dk, eps), 10 ** lr, dk), nbar=nbar)[0])


def refine(args):
    """Nelder-Mead from the start point (Delta, ratio, x) of the map in log Delta, log r, epsilon (kHz) and, unless fixed at zero, delta (kHz)"""
    model, start, fixed_delta, nbar = args
    D0 = start["Delta_MHz"]
    v0 = [np.log10(D0), np.log10(start["ratio"]), T.epsilon_for(D0, 0.0, placement(start["x_10ms"], D0))] + ([] if fixed_delta else [0.0])
    steps = [0.04, 0.06, 2.0] + ([] if fixed_delta else [8.0])
    simplex = np.array([v0] + [np.array(v0) + np.eye(len(v0))[k] * steps[k] for k in range(len(v0))])
    res = minimize(_objective, v0, args=(model, fixed_delta, nbar), method="Nelder-Mead",
                   options=dict(initial_simplex=simplex, xatol=2e-3, fatol=2e-4, maxfev=400))
    lD, lr, eps = res.x[:3]
    dk = 0.0 if fixed_delta else float(res.x[3])
    D = float(10 ** lD)
    return dict(Delta_MHz=D, ratio=float(10 ** lr), epsilon_kHz=float(eps), delta_kHz=dk, placement=T.placement_for(D, dk, eps),
                n_10ms=float(np.exp(res.fun)), evaluations=int(res.nfev), converged=bool(res.success))


def _scan(args):
    model, which, value, best, nbar = args
    D, r, p, dk = best["Delta_MHz"], best["ratio"], best["placement"], best["delta_kHz"]
    if which == "power":
        p = p * (1 + value / 100)
    else:
        dk = value
    s = T.Settings(D, p, r, dk)
    return dict(value=value, n_10ms=model.after(s, nbar=nbar)[0], n_ss=model.stationary(s)[0])


def settings_of(entry):
    return T.Settings(entry["Delta_MHz"], entry["placement"], entry["ratio"], entry["delta_kHz"])


def run_optimum(model, directory, start="default", workers=WORKERS, alternatives=()):
    """the optimum of model for the named start from the best point of its map, and the refined optimum of each alternative model (a model
    that differs in a discrete choice) from the same point"""
    nbar = nbar_of(start)
    first = min(load(directory, filename("map", start))["points"], key=lambda p: p["n_10ms"])
    with Pool(min(workers, 2 + len(alternatives))) as pool:
        out = pool.map(refine, [(model, first, False, nbar), (model, first, True, nbar)] + [(m, first, False, nbar) for m in alternatives])
    best, best0, others = out[0], out[1], out[2:]
    s, s0 = settings_of(best), settings_of(best0)
    n_10, lost = model.after(s, nbar=nbar)
    n_ss, loss_rate = model.stationary(s)
    with Pool(workers) as pool:
        sp = pool.map(_scan, [(model, "power", float(v), best, nbar) for v in np.linspace(-8.0, 8.0, 21)])
        sd = pool.map(_scan, [(model, "delta", float(v), best, nbar)
                              for v in np.linspace(best["delta_kHz"] - 12.0, best["delta_kHz"] + 12.0, 21)])
    save(directory, filename("optimum", start), dict(start=start_record(start),
        model=dict(motion=model.motion.name), settings=model.describe(s), n_10ms=n_10, lost_10ms=lost, n_ss=n_ss,
        loss_rate_per_s=loss_rate, refinement=best,
        delta_zero=dict(settings=model.describe(s0), n_10ms=best0["n_10ms"], n_ss=model.stationary(s0)[0], refinement=best0,
                        closed=T.closed_form(s0)),
        alternatives=[dict(model=dict(motion=m.motion.name), settings=m.describe(settings_of(o)), n_10ms=o["n_10ms"],
                           n_ss=m.stationary(settings_of(o))[0], refinement=o) for m, o in zip(alternatives, others)],
        omega_z_kHz=T.OMEGA_Z / T.TWO_PI * 1e3, eta=T.ETA, N=T.N_BOUND, nbar_start=nbar, Gamma_MHz=T.GAMMA / T.TWO_PI, b1=T.B1,
        start_from_map=first, times_us=CURVE_TIMES_US.tolist(), n_t=model.curve(s, CURVE_TIMES_US, nbar=nbar),
        n_t_delta_zero=model.curve(s0, CURVE_TIMES_US, nbar=nbar), scan_power=sp, scan_delta=sd,
        dynamics_times_us=DYNAMICS_TIMES_US, populations=model.populations(s, DYNAMICS_TIMES_US, nbar=nbar)))


# the validation ---------------------------------------------------------------------------------------------------------------------------
def _validate(args):
    model, name, s, nbar = args
    if name.startswith("N="):
        N = int(name[2:])
        return name, model.after(s, N=N, nbar=nbar)[0], model.stationary(s, N=min(N, 41), direct=N <= 24)[0]
    if name == "nodes":
        return name, model.after(s, nodes=16, nbar=nbar)[0], model.stationary(s, nodes=16)[0]
    if name == "start":
        return name, model.after(s, internal=(0.5, 0.5), nbar=nbar)[0], None
    if name == "krylov":
        return name, model.after(s, m=36, nbar=nbar)[0], model.stationary(s, N=T.N_BOUND, direct=False)[0]
    if name == "dense":
        # the exact exponential of the dense generator at 16 axial levels, by its eigenvectors, against the Krylov route of the curves
        N = 16
        L = model.build(s, N)
        lam, R = np.linalg.eig(L.matrix().toarray())
        c = np.linalg.solve(R, T.start(N, nbar).ravel())
        exact = [T.occupation((R @ (c * np.exp(lam * t))).reshape(3 * N, 3 * N), N) for t in CURVE_TIMES_US]
        kry = [T.occupation(st, N) for st in L.evolve_many(T.start(N, nbar), CURVE_TIMES_US, per_decade=1, m=40, tol=1e-5)]
        return name, dict(times_us=CURVE_TIMES_US.tolist(), exact=exact, krylov=kry), None


def run_validation(model, directory, start="default", workers=WORKERS, extra=None):
    """the standard validation of the optimum for the named start; extra(model, s), if given, adds chapter-specific entries computed in
    this process"""
    s = settings_of(load(directory, filename("optimum", start))["refinement"])
    names = ["N=%d" % N for N in (20, 25, 29, 33, 37, 41)] + ["nodes", "start", "krylov", "dense"]
    with Pool(min(workers, len(names))) as pool:
        out = pool.map(_validate, [(model, n, s, nbar_of(start)) for n in names], chunksize=1)
    data = {name: dict(n_10ms=a, n_ss=b) for name, a, b in out}
    if extra:
        data.update(extra(model, s))
    save(directory, filename("validation", start), data)


def run_transfer(model, directory):
    """<n> after 10 ms from each start at the settings of the default optimum, which the optimum of each start improves on"""
    s = settings_of(load(directory, "optimum.json")["refinement"])
    save(directory, "transfer.json", {start: model.after(s, nbar=nbar_of(start))[0] for start in par.STARTS})
