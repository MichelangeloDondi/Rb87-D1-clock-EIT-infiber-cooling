"""The checks of chapter 1: the closed forms against the master equation, then the checks that every chapter runs (core/chapter.py) on the
map, the optimum, the validation, the pages and the figures, with one recomputation of the optimum. One line PASS or FAIL per check.

    python checks.py
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)
from core import chapter, optimize                  # noqa: E402
from core.checks import report, finish              # noqa: E402
import plots                                         # noqa: E402

rel = lambda a, b: abs(a / b - 1)
pts = optimize.load(plots.RESULTS, "benchmark.json")["points"]
weak = lambda limit: [p for p in pts if p["eta_scale"] == 0.1 and (p["kind"] == "detuning" or p["value"] <= limit)]
worst = max(rel(p["n_ss"], p["n_ss_closed"]) for p in weak(0.017))
report("closed forms at eta/10, Omega_p/Omega_c <= 0.017, 25 MHz to 1.6 GHz: stationary <n> within 2.1 percent", worst < 0.021,
       "largest deviation %.4f" % worst)
worst = max(rel(p["W"], p["W_closed"]) for p in weak(0.03))
report("closed forms at eta/10 and Omega_p/Omega_c <= 0.03: relaxation rate within 1 percent", worst < 0.01, "largest deviation %.4f" % worst)
ladder = max(abs(p["rates"][k] / p["W"] - (k + 1)) / (k + 1) for p in weak(0.03) for k in range(3))
report("closed forms at eta/10 and Omega_p/Omega_c <= 0.03: the slowest rates are W, 2W, 3W within 3 percent", ladder < 0.03,
       "largest deviation %.4f" % ladder)
real = [p for p in pts if p["eta_scale"] == 1.0 and p["kind"] == "ratio"]
report("at the real eta the stationary <n> exceeds the closed form at every probe ratio", all(p["n_ss"] > p["n_ss_closed"] for p in real),
       "smallest excess %.3f" % min(p["n_ss"] / p["n_ss_closed"] for p in real))
chapter.standard(HERE, plots.MODEL, plots.page_content())
finish()
