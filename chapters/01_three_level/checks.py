"""The checks of chapter 1: the closed forms against the master equation, then the checks that every chapter runs (core/chapter.py) on the
map, the optimum, the validation, the pages and the figures, with one recomputation of the optimum. One line PASS or FAIL per check.

    python checks.py
"""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, HERE)
from core import chapter, optimize, published       # noqa: E402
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
q, o = optimize.load(plots.RESULTS, "published.json"), optimize.load(plots.RESULTS, "optimum.json")
here = published.chapter1(o)["n_ss"]
report("an independent master equation gives the stationary <n> of the optimum within 1e-4", rel(here, o["n_ss"]) < 1e-4 and rel(here, q["chapter1"]["n_ss"]) < 1e-6,
       "%.6e against %.6e" % (here, o["n_ss"]))
m, ion = published.morigi(), [published.calcium("y", r["pi"]) for r in q["calcium"]["y"]]
report("the published simulation of EIT cooling: 99 percent in the ground level", abs(m["P0"] - 0.99) < 0.005 and rel(m["n_ss"], m["n_rate"]) < 0.05,
       "%.4f, <n> %.4f against %.4f of its rate equation" % (m["P0"], m["n_ss"], m["n_rate"]))
measured = published.CALCIUM["y"][2]
report("the measured cooling time of one calcium ion lies between those of a pure and an impure weak beam", ion[0]["time_s"] < measured < ion[1]["time_s"]
       and all(rel(a["time_s"], b["time_s"]) < 1e-6 for a, b in zip(ion, q["calcium"]["y"])),
       "%.0f and %.0f us against %.0f us" % (1e6 * ion[0]["time_s"], 1e6 * ion[1]["time_s"], 1e6 * measured))
w = q["weak_beam"]
strong = published.calcium("y", 1.0, strong_minus=w["strong_minus"])["n_ss"]
report("sigma- light in the strong beam gives both measured <n> of the ion, and <n> then falls with the power of the weak beam, whose own sigma- part has no such effect",
       rel(strong, w["modes"]["y"]["strong"][w["powers"].index(1.0)]) < 1e-6 and all(rel(w["modes"][m]["strong"][w["powers"].index(1.0)], published.CALCIUM[m][3]) < 0.05 and w["modes"][m]["strong"][0] > 2.5 * w["modes"][m]["strong"][-1] for m in published.CALCIUM)
       and all(max(w["modes"][m]["plane"]) < 1.25 * min(w["modes"][m]["plane"]) for m in published.CALCIUM),
       ", ".join("%s: %s" % (m, " ".join("%.3f" % x for x in w["modes"][m]["strong"])) for m in published.CALCIUM))
chapter.standard(HERE, plots.MODEL, plots.page_content())
finish()
