"""The checks of chapter 31, on the results that exist: the scattering rates against those of core.product_states, the numerics of the clouds, the weak line, the settings against their bounds, and the pages
and figures (core.chapter.refinement). core/test_isotope.py tests the levels of the isotope.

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
import numpy as np                                            # noqa: E402
import run                                                    # noqa: E402  (it sets the isotope, and plots.py reads the results of both)
from core import chapter                                      # noqa: E402
from core.checks import finish, report                        # noqa: E402
import plots                                                  # noqa: E402

d = plots.load(*plots.FILES)
gap = max(r["gap"] for q in d["levels"].values() for r in q["rates"])
report("the rates between the ground sublevels agree with those of core.product_states for both isotopes", gap < 2e-4, "within %.1e" % gap)
for name, rows in d["models"]["clouds"].items():
    a, b = rows[:2]
    s = np.hypot(a["sem_window"], b["sem_window"])
    report("%s: finer radii, levels and time steps leave <n> within three standard errors" % name, abs(a["n_window"] - b["n_window"]) < 3 * s, "%.4f and %.4f, +- %.4f" % (a["n_window"], b["n_window"], s))
q = d["emptying"]["clouds"]
for name in q:
    slow, fast = (min(x for r in q[name][way] for g, x in r.items() if g != "1,+2") for way in ("without it", "with the line"))
    report("%s: the weak line empties every sublevel of F = 2 but the dark one faster" % name, fast > slow, "at least %.0f against %.0f 1/s" % (fast, slow))
outside = [(name, i) for name, c in d["clouds"]["clouds"].items() for i in run.CASES[name][2] if i != 6 and not run.problem(name).lower[i] < c["x"][i] < run.problem(name).upper[i]]
report("the searched settings of every cloud lie inside their bounds, the field aside", not outside, "%d clouds" % len(d["clouds"]["clouds"]) if not outside else str(outside))
chapter.refinement(HERE, plots.page_content())
finish()
