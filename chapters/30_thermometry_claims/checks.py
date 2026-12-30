"""The checks of chapter 30, on the results that exist: the pure clouds against those of the earlier chapters, the removal with half the time step, the clean-up, and the pages and figures
(core.chapter.refinement).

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
from core import chapter, optimize as O, trap                 # noqa: E402
from core.checks import finish, report                        # noqa: E402
import plots                                                  # noqa: E402
import run                                                    # noqa: E402

d = plots.load("clouds", "readings", "trials", "removal")
earlier = {r["start"]: r for r in O.load(os.path.join(run.ROOT, "18_initial_temperature", "results"), "starts.json")["clouds"]["D2 tone"]}["default"]["held"]
stretched = {r["start"]: r for r in O.load(os.path.join(run.ROOT, "18_initial_temperature", "results"), "starts.json")["clouds"]["D2 stretched"]}["default"]["held"]
for name, q in (("D2 tone", earlier), ("D2 stretched", stretched)):
    c = d["clouds"]["clouds"][name][0]["cloud"]
    s = np.hypot(c["sem_window"], q["sem_window"])
    report("%s in pure light: <n> as in chapter 18, with other atoms" % plots.NAMES[name], abs(c["n_window"] - q["n_window"]) < 3.5 * s, "%.4f and %.4f, +- %.4f" % (c["n_window"], q["n_window"], s))
p, shift = trap.profile(np.abs(np.random.default_rng(1).normal(0, 7, 600))).tolist(), run.stretched_shift_MHz()
a = run._removed(run.REMOVAL + (0, p, shift))
run.MOTION_US *= 0.5
b = run._removed(run.REMOVAL + (0, p, shift))
report("the removal frees as many atoms with half the time step", abs(a[0] - b[0]) < 0.04, "%.3f and %.3f" % (a[0], b[0]))
report("the atoms freed stay below the velocity of a saturated atom", b[3] < 0.5 * 2 * np.pi * run.C.D2["gamma_MHz"] * run.C.H / (run.C.MASS * 1e-9 * run.C.D2["wavelength_nm"]) * run.REMOVAL_US, "%.1f m/s" % b[3])
for name in plots.NAMES:
    if name in d["trials"]["clouds"]:
        rows = d["trials"]["clouds"][name]
        report("%s: the clean-up addresses more atoms than the cooling leaves in the home sublevel" % plots.NAMES[name],
               all(t["share"] >= r["share_home"] - 1e-3 for t, r in zip(rows, d["readings"]["clouds"][name])), "at least %.3f" % min(t["share"] for t in rows))
chapter.refinement(HERE, plots.page_content())
finish()
