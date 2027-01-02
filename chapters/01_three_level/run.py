"""The computations of chapter 1. Each stage writes files in results/, which plots.py and checks.py read:

    python run.py benchmark     results/benchmark.json      the closed forms against the master equation
    python run.py map           results/map*.json           <n> after 10 ms and stationary, over the detuning and the probe ratio
    python run.py optimum       results/optimum*.json       the optimum and the curves at it
    python run.py validation    results/validation*.json    convergence and independent routes at the optimum
    python run.py transfer      results/transfer.json       <n> after 10 ms from each start at the settings of the default optimum
    python run.py slowest       results/slowest.json        the slowest relaxation rate against the number of axial levels
    python run.py published     results/published.json      an independent master equation at the optimum, and for two published results of EIT cooling
    python run.py               all seven, in this order

The map, the optimum and the validation are those of core/optimize.py, for the three-level model of core/threelevel.py, and each is computed
for the three starts of core/parameters.py (default, colder, hotter); a stage can be restricted to one start, as in "python run.py
optimum:hotter". RUN_WORKERS sets the number of processes (default 8; each holds less than 0.6 GB); all stages take about 80 minutes on eight
cores.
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
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
from core import published, threelevel as T, optimize, parameters as par          # noqa: E402

MODEL = T.Model()
RESULTS = os.path.join(HERE, "results")
STARTS = list(par.STARTS)                         # the default start first: the others take its stationary map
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


def slowest(levels=(12, 20, 26), ratio=0.01687):
    """the slowest relaxation rate of the populations at the benchmark detuning, p = 1 and the given probe ratio, against the number N of
    axial levels, at the Lamb-Dicke parameter of the lattice and at a tenth of it: beyond the Lamb-Dicke regime the levels above the lowest
    cool more slowly, and the slowest rate then depends on how many levels are kept"""
    s = T.Settings(BENCH_DELTA_MHZ, 1.0, ratio)
    out = dict(Delta_MHz=BENCH_DELTA_MHZ, ratio=ratio, W_closed=T.closed_form(s)["W"], levels=list(levels))
    for key, eta in (("W", T.ETA), ("W_weak", 0.1 * T.ETA)):
        out[key] = [MODEL.relaxation_rates(s, N=N, eta=eta, count=1)[0] for N in levels]
    optimize.save(RESULTS, "slowest.json", out)


PI_SHARES = (1.0, float(np.cos(np.radians(35.0)) ** 2))              # the weak beam of the experiment as pure pi light, and with its polarization in the plane of
                                                                     # the beam and the field, which enclose 125 degrees


POWERS = (0.5, 0.7, 1.0, 1.4, 2.0)                                   # of the weak beam, whose power the authors changed by a factor of four
STRONG_MINUS = 0.021                                                 # the share of the strong beam in sigma- light at which the program gives both measured <n>


def independent():
    """core.published at the optimum of the chapter and for the parameters of the two published results, and the stationary <n> of the ion against the power of its weak beam for three polarizations"""
    out = dict(chapter1=published.chapter1(optimize.load(RESULTS, "optimum.json")), morigi=published.morigi(),
               calcium={mode: [published.calcium(mode, pi) for pi in PI_SHARES] for mode in published.CALCIUM},
               weak_beam=dict(powers=POWERS, strong_minus=STRONG_MINUS, modes={mode: dict(pure=[published.calcium(mode, 1.0, power=w)["n_ss"] for w in POWERS], plane=[published.calcium(mode, PI_SHARES[1], power=w)["n_ss"] for w in POWERS],
                                                                                          strong=[published.calcium(mode, 1.0, power=w, strong_minus=STRONG_MINUS)["n_ss"] for w in POWERS]) for mode in published.CALCIUM}))
    optimize.save(RESULTS, "published.json", out)


STAGES = dict(map=lambda st: optimize.run_map(MODEL, RESULTS, st), optimum=lambda st: optimize.run_optimum(MODEL, RESULTS, st),
              validation=lambda st: optimize.run_validation(MODEL, RESULTS, st), transfer=lambda st: optimize.run_transfer(MODEL, RESULTS),
              slowest=lambda st: slowest(), published=lambda st: independent())
ONCE = {"transfer", "slowest", "published"}

if __name__ == "__main__":
    if sys.argv[1:] in (["-h"], ["--help"]):
        sys.exit(print(__doc__))
    for arg in sys.argv[1:] or ["benchmark"] + list(STAGES):
        stage, _, start = arg.partition(":")
        for st in ([start] if start else ["default"] if stage in ONCE else STARTS if stage in STAGES else [None]):
            t0 = time.time()
            benchmark() if stage == "benchmark" else STAGES[stage](st)
            print("%s%s done in %.0f s" % (stage, ":" + st if st else "", time.time() - t0), flush=True)
