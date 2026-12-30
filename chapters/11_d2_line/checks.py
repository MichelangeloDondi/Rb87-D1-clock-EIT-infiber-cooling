"""The checks of chapter 11, on the results that exist: the refined minima computed again, the minima against the sweep, the tables of the single
features and of the numerical parameters, and the pages and figures (core.chapter.refinement). core/test_quick.py and core/test_d1.py test the
model. One line PASS or FAIL per check.

    python checks.py
"""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, HERE)
from core import chapter, optimize as O                       # noqa: E402
from core.checks import report, finish                        # noqa: E402
import run                                                    # noqa: E402
import plots                                                  # noqa: E402

d = plots.load("sweep", "tensor", "minima", "couplings", "rf", "validation")
for q in d["minima"]["minima"]:
    full = q["model"] == "full tensor"
    p = run.problem(q["line"], "full" if full else "diagonal")
    n = float(np.exp(run.log_n(p, np.array(q["x"]), run.TENSOR_LEVELS if full else p.N)))
    stored = q["search_n_10ms"] if full else q["n_10ms"]          # with the full tensor light shift that of the search, on the same axial levels
    report("%s at %.2f G: the quick evolution at the stored settings gives the stored <n> within 3 percent" % (q["line"], q["B_G"]), abs(n / stored - 1) < 0.03, "%.5f against %.5f" % (n, stored))
    rows = d["tensor"]["rows"] if full else d["sweep"]["lines"][q["line"]]
    lo, hi = q["window_G"]
    least = min(r["n_10ms"] for r in rows if lo <= r["B_G"] <= hi)
    report("%s at %.2f G: no point of the sweep in this range of the field lies lower" % (q["line"], q["B_G"]), stored <= 1.02 * least,
           "%.5f, lowest of the sweep %.5f" % (stored, least))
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
    a = p["D1"]["cloud"]
    report("the cloud of the D1 line agrees with chapter 10 within three standard errors", abs(a["n_10ms"] - ten["n_10ms"]) < 3 * np.hypot(a["sem"], ten["sem_10ms"]),
           "%.4f +- %.4f against %.4f +- %.4f" % (a["n_10ms"], a["sem"], ten["n_10ms"], ten["sem_10ms"]))
    for name, q in cloud["cloud_round"]["regions"].items():
        report("%s field: the final cloud is the end of its rounds" % name, q["x"] == p[name]["x"])
    m = cloud["cloud"]["block_model"]
    report("the clouds of the D2 line hold the whole tensor light shift, which the block model misses near zero field",
           m["full"]["n_10ms"] - m["block"]["n_10ms"] > 3 * np.hypot(m["full"]["sem"], m["block"]["sem"]), "%.4f against %.4f" % (m["full"]["n_10ms"], m["block"]["n_10ms"]))
    low = O.load(run.RESULTS, "cloud_low.json")
    last = low["rounds"][-1]
    report("near zero field the final cloud of the D2 line is the end of its search, whose last round finds no point lower by more than its statistical error", low["x"] == p["D2 low"]["x"] and (
        last["best"] == 0 or last["difference"] > -last["difference_sem"]), "%.4f, lowest neighbor %.4f" % (low["rounds"][-1]["points"][0]["n_window"], min(q["n_window"] for q in low["rounds"][-1]["points"][1:])))
    e = {(r["line"], r["left_out"], tuple(r["sublevel"])): r["leaves"] for r in O.load(run.RESULTS, "emptying.json")["rows"]}
    a, b = e["D2", "nothing", (1, -1)], e["D1", "nothing", (1, -1)]
    report("an atom on the axis leaves |1,-1> more than three times as often on the D2 line as on the D1 line, less often without F' = 3 or without the mixing of the excited "
           "sublevels, and by less than half as often with F' = 2 alone",
           a > 3 * b and max(e["D2", k, (1, -1)] for k in ("F' = 3", "mixing by the tensor shift")) < a and e["D2", "F' = 0, 1 and 3", (1, -1)] < a / 2,
           ", ".join("%s %s %.3f" % (k[0], k[1], v) for k, v in e.items() if k[2] == (1, -1)))
chapter.refinement(HERE, plots.page_content())
finish()
