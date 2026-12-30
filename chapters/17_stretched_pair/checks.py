"""The checks of chapter 17, on the results that exist: the searches on the axis in both models, the exact dark state of the pair, the clouds from two starts, the clouds of
both models, the tolerances, and the pages and figures (core.chapter.refinement).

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
from core import chapter, d1, stretched as ST, trap           # noqa: E402
from core.checks import report, finish                        # noqa: E402
import run                                                    # noqa: E402
import plots                                                  # noqa: E402

d = plots.load("axis", "field", "weak", "light", "search", "final", "tolerance", "second_line", "numerics", "clouds", "strength")
x = d["search"]["pairs"]["along"]["x"]

S = d1.Structure(x[6], trap.depth_MHz())                       # in the field of the cloud, along the fiber
reach = {g: [e for e in d1.structure.STATES if abs(S.L[1][S.ge[e], S.g[g]]) > 1e-9] for g in ((1, 1), (2, 1))}
report("sigma+ light takes both sublevels of the pair to one excited sublevel alone, |2',+2>, on the D1 line", all(e == [(2, 2)] for e in reach.values()), str(reach))
again = ST.on_axis(ST.StretchedProblem("along"), plots.lowest(d["axis"]["rows"], "along")[0]["x"], state=run.HOME)["n_10ms"]
stored = plots.lowest(d["axis"]["rows"], "along")[0]["n_10ms"]
report("the model gives the stored <n> of the first point of the angles again within 1e-3", abs(again / stored - 1) < 1e-3, "%.4e against %.4e" % (again, stored))
best = [plots.lowest(d["axis"]["rows"], pair) for pair in ("along", "across", "across, linear")]
worst = max(abs(r["block"] / r["n_10ms"] - 1) for rows in best for r in rows)
report("the block model of the searches lies within 25 percent of the coherent one at every point of Fig. 17.2", worst < 0.25, "%.0f percent" % (100 * worst))
report("every point of Fig. 17.2 along the fiber keeps at least 97 percent of the atom in |1,+1>", min(r["ground"]["1,+1"] for r in best[0]) > 0.97,
       "%.3f" % min(r["ground"]["1,+1"] for r in best[0]))
for pair, q in d["final"]["pairs"].items():
    a, b = q["home"], q["even"]
    report("%s: a start over all eight sublevels ends within 30 percent or three standard errors of that from the home sublevel" % pair,
           abs(a["n_window"] - b["n_window"]) < max(0.3 * a["n_window"], 3 * np.hypot(a["sem_window"], b["sem_window"])), "%.4f and %.4f" % (a["n_window"], b["n_window"]))
    rounds = d["search"]["pairs"][pair].get("refined", d["search"]["pairs"][pair])["rounds"]          # in the model of the final clouds where the search went on in it
    last = rounds[-1]["points"][rounds[-1]["best"] if "refined" in d["search"]["pairs"][pair] else 0]
    report("%s: the final cloud lies within 30 percent or three standard errors of the end of its search" % pair,
           abs(a["n_window"] - last["n_window"]) < max(0.3 * last["n_window"], 3 * np.hypot(a["sem_window"], last["sem_window"])), "%.4f and %.4f" % (a["n_window"], last["n_window"]))
for pair, s in d["search"]["pairs"].items():
    path = [q["points"][0]["n_window"] for q in s["rounds"]] + [min(p_["n_window"] for p_ in s["rounds"][-1]["points"])]
    report("%s: every round of the search ends at or below its center" % pair, all(b <= 1.01 * a for a, b in zip(path, path[1:])), " → ".join("%.4f" % v for v in path))
q = d["tolerance"]["pairs"]["along"][0]
a = d["final"]["pairs"]["along"]["home"]
report("the center of the tolerances agrees with the final cloud within three standard errors", abs(q["n_window"] - a["n_window"]) < 3 * np.hypot(q["sem_window"], a["sem_window"]),
       "%.4f and %.4f" % (q["n_window"], a["n_window"]))
own = {case: {r["extinction_dB"]: r for r in rows} for case, rows in plots.load("own")["own"]["pairs"].items()}
n = {case: [own[case][dB]["n_window"] for dB in run.OWN_DB] for case in own}
report("with settings searched for each extinction ratio the stretched pair of the D2 line stays within 20 percent of pure light down to 10 dB, and the clock pair does not",
       max(n["D2 stretched"]) < 1.2 * own["D2 stretched"][None]["n_window"] and n["D2 clock"][2] > 2 * own["D2 clock"][None]["n_window"],
       "%s against %s at 20, 15 and 10 dB and in pure light" % tuple(", ".join("%.4f" % v for v in n[c]) for c in ("D2 stretched", "D2 clock")))
chapter.refinement(HERE, plots.page_content())
finish()
