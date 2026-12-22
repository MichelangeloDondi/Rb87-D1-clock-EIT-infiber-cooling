"""The checks of chapter 11, on the results that exist: the refined minima computed again, the minima against the sweep, the tables of the single
features and of the numerical parameters, and the pages and figures (core.chapter.refinement). core/test_quick.py and core/test_d1.py test the
model. One line PASS or FAIL per check.

    python checks.py
"""
import os
import sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)
from core import chapter, optimize as O                       # noqa: E402
from core.checks import report, finish                        # noqa: E402
import run                                                    # noqa: E402
import plots                                                  # noqa: E402

d = plots.load("sweep", "tensor", "minima", "couplings", "rf", "validation")
for q in d["minima"]["minima"]:
    full = q["model"] == "full tensor"
    p = run.problem(q["line"], "full" if full else "diagonal")
    n = float(np.exp(run.log_n(p, np.array(q["x"]), run.TENSOR_LEVELS if full else run.SWEEP_LEVELS)))
    report("%s at %.2f G: the quick evolution at the stored settings gives the stored <n> within 2 percent" % (q["line"], q["B_G"]),
           abs(n / q["n_10ms"] - 1) < 0.02, "%.5f against %.5f" % (n, q["n_10ms"]))
    rows = d["tensor"]["rows"] if full else d["sweep"]["lines"][q["line"]]
    lo, hi = q["window_G"]
    least = min(r["n_10ms"] for r in rows if lo <= r["B_G"] <= hi)
    report("%s at %.2f G: no point of the sweep in this range of the field lies lower" % (q["line"], q["B_G"]), q["n_10ms"] <= 1.02 * least,
           "%.5f, lowest of the sweep %.5f" % (q["n_10ms"], least))
c = {(q["optimum"], q["left_out"], q["tones"]): q["n_10ms"] for q in d["couplings"]["rows"]}
for f in ("low", "high"):
    a, b = c[(f, "every coupling", "frozen")], c[(f, "every coupling", "set again")]
    report("couplings, %s optimum: the tones held and the tones set again are the same with every coupling" % f, abs(a / b - 1) < 1e-6, "%.6f, %.6f" % (a, b))
v = {(q["case"], q["line"], q["optimum"]): q["n_10ms"] for q in d["validation"]["rows"]}
for (case, line, f), n in v.items():
    if case == "quick, 28 levels":
        ref = v[("evolution of chapter 7, all levels", line, f)]
        report("%s, %s optimum: the quick evolution on 28 levels within 5 percent of the evolution of chapter 7" % (line, f), abs(n / ref - 1) < 0.05,
               "%.6f against %.6f" % (n, ref))
cloud = plots.load("cloud", "cloud_search", "cloud_screen", "cloud_round")
if "cloud" in cloud:                                          # the moving cloud
    p = cloud["cloud"]["points"]
    ten = O.load(os.path.join(os.path.dirname(HERE), "10_trajectories", "results"), "trajectories.json")
    a = p["D1"]["block"]
    report("the cloud of the D1 line agrees with chapter 10 within three standard errors", abs(a["n_10ms"] - ten["n_10ms"]) < 3 * np.hypot(a["sem"], ten["sem_10ms"]),
           "%.4f +- %.4f against %.4f +- %.4f" % (a["n_10ms"], a["sem"], ten["n_10ms"], ten["sem_10ms"]))
    for f in ("low", "high"):
        q = cloud["cloud_round"]["rounds"][f]
        best = min([q["center"]] + q["points"], key=lambda r: r["n_window"])
        report("the final cloud of the D2 line, %s field, is the best point of its round" % f, best["x"] == p["D2 " + f]["x"])
        b, t = p["D2 " + f]["block_small"], p["D2 " + f]["tensor"]
        report("D2 line, %s field: the tensor light shift changes <n> of the cloud by less than a third" % f, abs(t["n_10ms"] / b["n_10ms"] - 1) < 1 / 3,
               "%.4f +- %.4f against %.4f +- %.4f" % (t["n_10ms"], t["sem"], b["n_10ms"], b["sem"]))
chapter.refinement(HERE, plots.page_content())
finish()
