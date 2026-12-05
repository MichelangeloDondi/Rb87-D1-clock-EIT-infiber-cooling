"""The computations of chapter 1. Each stage writes one file in results/, which plots.py and checks.py read:

    python run.py benchmark     results/benchmark.json      the closed forms against the master equation
    python run.py map           results/map.json            <n> after 10 ms and stationary, over the detuning and the probe ratio
    python run.py optimum       results/optimum.json        the optimum and the curves at it
    python run.py validation    results/validation.json     convergence and independent routes at the optimum
    python run.py               all four, in this order

The map, the optimum and the validation are those of core/optimize.py, for the three-level model of core/threelevel.py. RUN_WORKERS sets the number of
processes (default 8; each holds less than 0.6 GB); the four stages take about 40 minutes on eight cores.
"""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import time
from multiprocessing import Pool
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from core import threelevel as T, optimize                     # noqa: E402

MODEL = T.Model()
RESULTS = os.path.join(HERE, "results")
BENCH_DELTA_MHZ = 200.0
BENCH_RATIOS = list(np.round(np.logspace(np.log10(0.003), np.log10(0.3), 9), 6))
BENCH_DETUNINGS = [25.0, 50.0, 100.0, 200.0, 400.0, 800.0, 1600.0]
BENCH_WEAK_RATIO = 0.003


def _bench_point(args):
    kind, value, eta_scale = args
    s = T.Settings(BENCH_DELTA_MHZ, 1.0, value) if kind == "ratio" else T.Settings(value, 1.0, BENCH_WEAK_RATIO)
    eta = T.ETA * eta_scale
    c = T.closed_form(s, eta)
    n_ss, _ = MODEL.stationary(s, eta=eta)
    rates = MODEL.relaxation_rates(s, eta=eta)
    return dict(kind=kind, value=value, eta_scale=eta_scale, n_ss=n_ss, W=rates[0], rates=rates, n_ss_closed=c["n_ss"], W_closed=c["W"])


def benchmark():
    jobs = [("ratio", r, e) for r in BENCH_RATIOS for e in (1.0, 0.1)] + [("detuning", d, e) for d in BENCH_DETUNINGS for e in (1.0, 0.1)]
    with Pool(optimize.WORKERS) as pool:
        points = pool.map(_bench_point, jobs)
    optimize.save(RESULTS, "benchmark.json", dict(Delta_MHz=BENCH_DELTA_MHZ, weak_ratio=BENCH_WEAK_RATIO, eta=T.ETA, points=points))


STAGES = dict(benchmark=benchmark, map=lambda: optimize.run_map(MODEL, RESULTS), optimum=lambda: optimize.run_optimum(MODEL, RESULTS),
              validation=lambda: optimize.run_validation(MODEL, RESULTS))

if __name__ == "__main__":
    for stage in sys.argv[1:] or list(STAGES):
        t0 = time.time()
        STAGES[stage]()
        print("%s done in %.0f s" % (stage, time.time() - t0), flush=True)
