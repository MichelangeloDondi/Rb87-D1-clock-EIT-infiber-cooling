"""The computations of chapter 1. Each stage writes one file in results/, which plots.py and checks.py read:

    python run.py benchmark     results/benchmark.json      the closed forms against the master equation
    python run.py map           results/map.json            <n> after 10 ms and stationary, over the detuning and the probe ratio
    python run.py optimum       results/optimum.json        the optimum and the curves at it
    python run.py validation    results/validation.json     convergence and independent routes at the optimum
    python run.py               all four, in this order

RUN_WORKERS sets the number of processes (default 8; each holds less than 0.6 GB).
"""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import json
import sys
import time
from multiprocessing import Pool
import numpy as np
from scipy.optimize import minimize, minimize_scalar

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import model as M                       # noqa: E402

RESULTS = os.path.join(HERE, "results")
WORKERS = int(os.environ.get("RUN_WORKERS", "8"))
BENCH_DELTA_MHZ = 200.0
BENCH_RATIOS = list(np.round(np.logspace(np.log10(0.003), np.log10(0.3), 9), 6))
BENCH_DETUNINGS = [25.0, 50.0, 100.0, 200.0, 400.0, 800.0, 1600.0]
BENCH_WEAK_RATIO = 0.003
MAP_DETUNINGS = list(np.round(np.logspace(np.log10(50.0), np.log10(1000.0), 13), 3))
MAP_RATIOS = list(np.round(np.logspace(np.log10(0.005), np.log10(0.15), 11), 5))
PLACEMENT_BOUND = 2.0                   # the placement is searched over |x| < 2, x = (p - 1) Delta / Gamma


def save(name, data):
    os.makedirs(RESULTS, exist_ok=True)
    with open(os.path.join(RESULTS, name), "w") as f:
        json.dump(data, f, indent=1)


def load(name):
    with open(os.path.join(RESULTS, name)) as f:
        return json.load(f)


def placement(x, Delta_MHz):
    return 1 + x * M.GAMMA / (M.TWO_PI * Delta_MHz)


# the benchmark --------------------------------------------------------------------------------------------------------------------------
def _bench_point(args):
    kind, value, eta_scale = args
    s = M.Settings(BENCH_DELTA_MHZ, 1.0, value) if kind == "ratio" else M.Settings(value, 1.0, BENCH_WEAK_RATIO)
    eta = M.ETA * eta_scale
    c = M.closed_form(s, eta)
    n_ss, _ = M.stationary(s, eta=eta)
    rates = M.relaxation_rates(s, eta=eta)
    return dict(kind=kind, value=value, eta_scale=eta_scale, n_ss=n_ss, W=rates[0], rates=rates, n_ss_closed=c["n_ss"], W_closed=c["W"])


def benchmark():
    jobs = [("ratio", r, e) for r in BENCH_RATIOS for e in (1.0, 0.1)] + [("detuning", d, e) for d in BENCH_DETUNINGS for e in (1.0, 0.1)]
    with Pool(WORKERS) as pool:
        points = pool.map(_bench_point, jobs)
    save("benchmark.json", dict(Delta_MHz=BENCH_DELTA_MHZ, weak_ratio=BENCH_WEAK_RATIO, eta=M.ETA, points=points))


# the map --------------------------------------------------------------------------------------------------------------------------------
def n10(Delta_MHz, ratio, x, delta_kHz=0.0, **kw):
    return M.after(M.Settings(Delta_MHz, placement(x, Delta_MHz), ratio, delta_kHz), **kw)[0]


def nss(Delta_MHz, ratio, x, delta_kHz=0.0, **kw):
    return M.stationary(M.Settings(Delta_MHz, placement(x, Delta_MHz), ratio, delta_kHz), **kw)[0]


def _best_placement(f, Delta_MHz, ratio):
    """the placement x that minimizes log f over |x| < PLACEMENT_BOUND: a coarse scan, then Brent's method around the best scan point"""
    xs = np.linspace(-PLACEMENT_BOUND, PLACEMENT_BOUND, 9)
    vals = [np.log(f(Delta_MHz, ratio, x)) for x in xs]
    i = int(np.argmin(vals))
    lo, hi = xs[max(i - 1, 0)], xs[min(i + 1, len(xs) - 1)]
    r = minimize_scalar(lambda x: np.log(f(Delta_MHz, ratio, x)), bounds=(lo, hi), method="bounded", options=dict(xatol=2e-3))
    return (float(r.x), float(np.exp(r.fun))) if r.fun < vals[i] else (float(xs[i]), float(np.exp(vals[i])))


def _map_point(args):
    Delta_MHz, ratio = args
    t = time.time()
    x10, v10 = _best_placement(n10, Delta_MHz, ratio)
    xss, vss = _best_placement(nss, Delta_MHz, ratio)
    return dict(Delta_MHz=Delta_MHz, ratio=ratio, x_10ms=x10, n_10ms=v10, x_ss=xss, n_ss=vss, seconds=time.time() - t)


def run_map():
    jobs = sorted([(d, r) for d in MAP_DETUNINGS for r in MAP_RATIOS], key=lambda dr: -dr[0])
    with Pool(WORKERS) as pool:
        points = pool.map(_map_point, jobs, chunksize=1)
    save("map.json", dict(detunings=MAP_DETUNINGS, ratios=MAP_RATIOS, points=points))


# the optimum ----------------------------------------------------------------------------------------------------------------------------
def placement_for(Delta_MHz, delta_kHz, epsilon_kHz):
    """the placement p at which the narrow resonance lies epsilon above the red sideband of the shifted carrier, delta_+ = omega_z + delta +
    epsilon, from delta_+ = (sqrt(Delta^2 + Omega^2) - Delta) / 2, that is Omega^2 = 4 delta_+ (delta_+ + Delta)"""
    D = M.TWO_PI * Delta_MHz
    dp = M.OMEGA_Z + M.TWO_PI * (delta_kHz + epsilon_kHz) * 1e-3
    return 4 * dp * (dp + D) / (4 * M.OMEGA_Z * (M.OMEGA_Z + D))


def epsilon_for(Delta_MHz, delta_kHz, p):
    """the inverse of placement_for"""
    D = M.TWO_PI * Delta_MHz
    Om2 = 4 * M.OMEGA_Z * (M.OMEGA_Z + D) * p
    dp = 0.5 * (np.sqrt(D ** 2 + Om2) - D)
    return (dp - M.OMEGA_Z) / M.TWO_PI * 1e3 - delta_kHz


def _objective(v, fixed_delta):
    lD, lr, eps = v[:3]
    dk = 0.0 if fixed_delta else v[3]
    D = 10 ** lD
    return np.log(M.after(M.Settings(D, placement_for(D, dk, eps), 10 ** lr, dk))[0])


def _refine(fixed_delta):
    """Nelder-Mead from the best point of the map, in log Delta, log r, the offset epsilon (kHz) of the narrow resonance from the red
    sideband and, unless fixed at zero, the two-photon detuning delta (kHz): coordinates in which the valley of <n> is not diagonal"""
    start = min(load("map.json")["points"], key=lambda p: p["n_10ms"])
    D0 = start["Delta_MHz"]
    v0 = [np.log10(D0), np.log10(start["ratio"]), epsilon_for(D0, 0.0, placement(start["x_10ms"], D0))] + ([] if fixed_delta else [0.0])
    steps = [0.04, 0.06, 2.0] + ([] if fixed_delta else [8.0])
    simplex = np.array([v0] + [np.array(v0) + np.eye(len(v0))[k] * steps[k] for k in range(len(v0))])
    res = minimize(_objective, v0, args=(fixed_delta,), method="Nelder-Mead",
                   options=dict(initial_simplex=simplex, xatol=2e-3, fatol=2e-4, maxfev=400))
    lD, lr, eps = res.x[:3]
    dk = 0.0 if fixed_delta else float(res.x[3])
    D = float(10 ** lD)
    return dict(Delta_MHz=D, ratio=float(10 ** lr), epsilon_kHz=float(eps), delta_kHz=dk, placement=placement_for(D, dk, eps),
                n_10ms=float(np.exp(res.fun)), evaluations=int(res.nfev), converged=bool(res.success))


def _scan(args):
    which, value, best = args
    D, r, p, dk = best["Delta_MHz"], best["ratio"], best["placement"], best["delta_kHz"]
    if which == "power":
        p = p * (1 + value / 100)
    else:
        dk = value
    s = M.Settings(D, p, r, dk)
    return dict(value=value, n_10ms=M.after(s)[0], n_ss=M.stationary(s)[0])


def optimum():
    with Pool(2) as pool:
        best, best0 = pool.map(_refine, [False, True])
    s = M.Settings(best["Delta_MHz"], best["placement"], best["ratio"], best["delta_kHz"])
    s0 = M.Settings(best0["Delta_MHz"], best0["placement"], best0["ratio"], 0.0)
    n_10, lost = M.after(s)
    n_ss, loss_rate = M.stationary(s)
    shift, width = M.narrow_resonance(s)
    # the time evolution at both optima: one Krylov space per decade from 0.1 us to 10 ms
    times = np.logspace(-1, 4, 41)
    n_t = [M.occupation(st, M.N_BOUND) for st in M.build(s).evolve_many(M.start(), times, per_decade=1, m=40, tol=1e-5)]
    n_t0 = [M.occupation(st, M.N_BOUND) for st in M.build(s0).evolve_many(M.start(), times, per_decade=1, m=40, tol=1e-5)]
    # the tolerances: <n> against the control power (at fixed delta) and against the two-photon detuning (at fixed powers)
    with Pool(WORKERS) as pool:
        sp = pool.map(_scan, [("power", float(v), best) for v in np.linspace(-8.0, 8.0, 21)])
        sd = pool.map(_scan, [("delta", float(v), best) for v in np.linspace(best["delta_kHz"] - 12.0, best["delta_kHz"] + 12.0, 21)])
    save("optimum.json", dict(
        settings=dict(s.as_dict(), epsilon_kHz=best["epsilon_kHz"]), n_10ms=n_10, lost_10ms=lost, n_ss=n_ss, loss_rate_per_s=loss_rate,
        narrow_shift_kHz=shift, narrow_width_kHz=width, refinement=best,
        delta_zero=dict(settings=dict(s0.as_dict(), epsilon_kHz=best0["epsilon_kHz"]), n_10ms=best0["n_10ms"], n_ss=M.stationary(s0)[0],
                        refinement=best0, closed=M.closed_form(s0)),
        omega_z_kHz=M.OMEGA_Z / M.TWO_PI * 1e3, eta=M.ETA, N=M.N_BOUND, nbar_start=M.NBAR_START, Gamma_MHz=M.GAMMA / M.TWO_PI, b1=M.B1,
        depth_MHz=M.DEPTH_MHZ, start_from_map=min(load("map.json")["points"], key=lambda p: p["n_10ms"]),
        times_us=times.tolist(), n_t=n_t, n_t_delta_zero=n_t0, scan_power=sp, scan_delta=sd))


# the validation -------------------------------------------------------------------------------------------------------------------------
def _validate(args):
    name, kw = args
    o = load("optimum.json")["settings"]
    s = M.Settings(o["Delta_MHz"], o["placement"], o["ratio"], o["delta_kHz"])
    if name.startswith("N="):
        return name, M.after(s, N=kw["N"])[0], M.stationary(s, N=min(kw["N"], 41), direct=kw["N"] <= 24)[0]
    if name == "nodes":
        return name, M.after(s, nodes=16)[0], M.stationary(s, nodes=16)[0]
    if name == "start":
        return name, M.after(s, internal=(0.5, 0.5))[0], None
    if name == "krylov":
        return name, M.after(s, m=36)[0], M.stationary(s, N=M.N_BOUND, direct=False)[0]
    if name == "dense":
        # the exact exponential of the dense generator at 16 axial levels, by its eigenvectors, against the Krylov route of the figure
        N = 16
        L = M.build(s, N)
        lam, R = np.linalg.eig(L.matrix().toarray())
        c = np.linalg.solve(R, M.start(N).ravel())
        times = np.logspace(-1, 4, 41)
        exact = [M.occupation((R @ (c * np.exp(lam * t))).reshape(3 * N, 3 * N), N) for t in times]
        kry = [M.occupation(st, N) for st in L.evolve_many(M.start(N), times, per_decade=1, m=40, tol=1e-5)]
        return name, dict(times_us=times.tolist(), exact=exact, krylov=kry), None


def validation():
    jobs = [("N=%d" % N, dict(N=N)) for N in (20, 25, 29, 33, 37, 41)] + [("nodes", {}), ("start", {}), ("krylov", {}), ("dense", {})]
    with Pool(min(WORKERS, len(jobs))) as pool:
        out = pool.map(_validate, jobs, chunksize=1)
    save("validation.json", {name: dict(n_10ms=a, n_ss=b) for name, a, b in out})


STAGES = dict(benchmark=benchmark, map=run_map, optimum=optimum, validation=validation)

if __name__ == "__main__":
    for stage in sys.argv[1:] or list(STAGES):
        t0 = time.time()
        STAGES[stage]()
        print("%s done in %.0f s" % (stage, time.time() - t0), flush=True)
