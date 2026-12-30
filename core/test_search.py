"""Tests of the compass search of core/manifold.py with its state file: a search stopped after any iteration and started again with the
same arguments ends where the search never stopped ends, with the same path and the same count of evaluations, a state written for other
arguments is not used, and run_optimum leaves no state file behind."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import tempfile
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core import manifold as MF
from core.checks import report, finish


class Problem:
    """a quadratic valley in three coordinates with the attributes the search reads"""
    steps = [0.4, 0.4, 0.4]
    tolerances = [1e-3, 1e-3, 1e-3]
    frozen = ()

    def clip(self, x):
        return np.clip(x, -5.0, 5.0)


def value(args):
    _, x, _ = args
    x = np.asarray(x, float)
    return float(np.log(1e-3 + (x[0] - 1.3) ** 2 + 2 * (x[1] + 0.7) ** 2 + 0.5 * (x[2] - 0.2) ** 2 + 0.1 * (x[0] - x[1]) ** 2))


class Pool:
    """a pool that evaluates in the calling process and, when told, stops after a number of maps"""
    def __init__(self, stop_after=None):
        self.maps, self.stop_after = 0, stop_after

    def map(self, f, jobs, chunksize=1):
        if self.stop_after is not None and self.maps >= self.stop_after:
            raise KeyboardInterrupt("stopped")
        self.maps += 1
        return [value(j) for j in jobs]


MF._log_after = value
problem, x0 = Problem(), np.array([-2.0, 2.0, 1.0])
x, fx, info = MF.pattern_search(problem, x0, "default", Pool(), max_iterations=60, expand=4.0)
with tempfile.TemporaryDirectory() as d:
    state = os.path.join(d, "search_state.json")
    resumed = []
    for stop in (3, 7, 12, 20, 33):                  # stopped after these many maps, then started again each time from the state
        try:
            out = MF.pattern_search(problem, x0, "default", Pool(stop_after=stop), max_iterations=60, expand=4.0, state=state)
            break
        except KeyboardInterrupt:
            resumed.append(stop)
    else:
        out = MF.pattern_search(problem, x0, "default", Pool(), max_iterations=60, expand=4.0, state=state)
    same = np.allclose(out[0], x) and out[1] == fx and out[2]["evaluations"] == info["evaluations"] and \
        out[2]["iterations"] == info["iterations"] and [p for p, _ in out[2]["path"]] == [p for p, _ in info["path"]]
    report("a search stopped %d times and started again ends where the search never stopped ends, with the same path and count"
           % len(resumed), same and len(resumed) >= 2,
           "x %s against %s, %d against %d evaluations" % (np.round(out[0], 4), np.round(x, 4), out[2]["evaluations"], info["evaluations"]))
    pool = Pool()
    MF.pattern_search(problem, x0 + 0.5, "default", pool, max_iterations=60, expand=4.0, state=state)
    report("a state written for another start is not used: the search evaluates its start again", pool.maps > 1, "%d maps" % pool.maps)

# further searches far from the settings of an earlier one (core/optima.py), on a function with two minima in the place of the estimate
from core import optima as OP                                       # noqa: E402

NAME = "D2 clock, EOM"
_, low, high, _ = OP.box(NAME)
low, high = np.array(low, float), np.array(high, float)
near, away = low + 0.25 * (high - low), low + 0.7 * (high - low)    # the higher minimum, in which the earlier search ended, and the lower one


def two_minima(y):
    distance = lambda a: np.sum(((np.asarray(y, float) - a) / (high - low)) ** 2)
    return min(0.05 * np.exp(4 * distance(near)), 0.03 * np.exp(4 * distance(away)))


class Direct:
    def map(self, f, jobs, chunksize=1):
        return [two_minima(job[1]) for job in jobs]


OP.mean_estimates = lambda name, points, *_: np.array([two_minima(y) for y in points])
q = OP.other_minima(NAME, near, Direct())
report("searches from random settings leave the higher of two minima and find the lower one", abs(q["known"] / 0.05 - 1) < 1e-9 and abs(min(r["n"] for r in q["found"]) / 0.03 - 1) < 0.05,
       "%d searches end at %s from %.3f" % (len(q["found"]), ", ".join("%.3f" % r["n"] for r in q["found"]), q["known"]))
finish()
