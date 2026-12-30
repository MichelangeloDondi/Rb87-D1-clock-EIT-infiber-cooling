"""The checks of chapter 12, on the results that exist: the pump alone, the map and the searches against the final clouds, and the pages and figures (core.chapter.refinement). core/test_ensemble.py tests the pump in the trajectories.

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
from core import chapter, pumping as PU, trap                 # noqa: E402
from core.checks import report, finish                        # noqa: E402
import run                                                    # noqa: E402
import plots                                                  # noqa: E402

for line in run.LINES:
    q = PU.pump_cycle(line, float(run.base("D1")[6]), trap.depth_MHz())
    report("pump on the %s line: every pumped atom ends in one of the other sublevels" % line, all(abs(sum(e.values()) - 1) < 1e-12 for e in q["ends"]))
    report("pump on the %s line: |1,-1> is excited at least 500 times less than |1,0>" % line, q["rates"][(1, -1)] < 1 / 500, "ratio %.2g" % q["rates"][(1, -1)])
d = plots.load("map", "search", "final", "field", "reach")
apart = lambda a, b, key="n_10ms", sem="sem": abs(a[key] - b[key]) / np.hypot(a[sem], b[sem])             # in standard errors
for line in run.LINES:
    r = plots.rows_of(d, line)
    off, on = r["no pump, " + run.CLOCK], r["pump, " + run.CLOCK]
    report("%s line: at the clock field the pump lowers <n> at least by half" % line, on["n_10ms"] < 0.5 * off["n_10ms"], "%.4f against %.4f" % (on["n_10ms"], off["n_10ms"]))
    left = [q["ground"]["1,+0"]["pop"] + q["ground"]["1,+1"]["pop"] for q in (off, on)]
    report("%s line: there it empties |1,0> and |1,+1>" % line, left[1] < 0.5 * left[0], "%.3f against %.3f" % (left[1], left[0]))
    ideal = d["reach"]["lines"][line]["row"]
    report("%s line: a pump resonant at every distance changes <n> by less than a quarter" % line, abs(ideal["n_10ms"] / on["n_10ms"] - 1) < 0.25,
           "%.4f against %.4f" % (ideal["n_10ms"], on["n_10ms"]))
    m = d["map"]["maps"]["%s, %s, pump on D1" % (line, run.CLOCK)][0]
    report("%s line: without the pump the map and the final cloud agree within three standard errors" % line, apart(m, off, "n_window", "sem_window") < 3,
           "%.4f and %.4f" % (m["n_window"], off["n_window"]))
    here = next(q for q in d["field"]["lines"][line] if q["name"] == "with the pump" and q["B_G"] == on["x"][6])
    report("%s line: at the clock field the scan of the field and the final cloud agree within three standard errors" % line, apart(here, on, "n_window", "sem_window") < 3,
           "%.4f and %.4f" % (here["n_window"], on["n_window"]))
for name, q in d["search"]["ends"].items():
    last = q["rounds"][-1]
    moved = last["best"] and last["difference"] < -last["difference_sem"]
    report("%s: the end of the search is the lowest point of its last round, or its center where no point lies below it by more than the error" % name,
           q["x"] == last["points"][last["best"] if moved else 0]["x"])
chapter.refinement(HERE, plots.page_content())
finish()
