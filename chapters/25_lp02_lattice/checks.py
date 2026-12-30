"""The checks of chapter 25, on the results that exist: the modes of the core, the lobe of the LP02 lattice, the clouds against their chapters, and the pages and figures
(core.chapter.refinement).

    python checks.py
"""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import warnings
import numpy as np
from scipy.integrate import trapezoid

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, HERE)
from core import chapter, modes as M, optimize as O, trap, tube          # noqa: E402
from core.checks import report, finish                        # noqa: E402
import plots                                                  # noqa: E402
import run                                                    # noqa: E402

d = plots.load("light", "lobe", "held", "shared", "scan", "ring", "admixture", "higher", "plate")
with warnings.catch_warnings():
    warnings.simplefilter("ignore")
    worst = max(abs(tube.exact_um(24.5, t, w)[0] / tube.zero_um(24.5, t, w) - 1) for t in (0.25, 0.3, 0.45, 0.6, 0.65, 0.9) for w in (0.78024, 0.79498, 1.064))
report("the radius of Eq. (25.1) is that of the exact mode of a glass tube within 0.05 percent", worst < 5e-4, "%.1e" % worst)
light, a = M.Two(1.0), trap.core_radius_um()
x = np.linspace(0.0, a, 20001)
power = [trapezoid(q.profile(x) * x, x) for q in (M.Two(), light)]
report("the LP02 lattice carries the power of the LP01 lattice", abs(power[1] / power[0] - 1) < 1e-6)
there, r, h = run.lobe(), np.linspace(0.5, 8.5, 33), 1e-4
report("the slope of the lobe is the derivative of its profile, and the lobe is as deep on the axis as the lattice of the study",
       np.allclose(there.gradient(r), (there.profile(r + h) - there.profile(r - h)) / (2 * h), rtol=1e-5, atol=1e-8) and abs(there.profile(0.0) - 1) < 1e-12)
pos = M.sample(there, 400, 16, (5,))[0]
report("the atoms of the sample sit in the lobe", np.hypot(*pos.T).max() < M.cut_radius_um(there) < M.node_um(M.Two(1.0)), "%.1f um at most" % np.hypot(*pos.T).max())
step = plots.step_radius(19.0)
report("the phase step sends nothing into LP01, and without it a beam of 18.4 um sends nothing into LP02", plots.shares(19.0, step)[0] < 1e-6 and plots.shares(18.4, 1e3)[1] < 1e-3)
share, at = run.plate_shares()
report("the modes behind the phase step hold less than the power of the beam, none of it in LP01, and most of what the core takes", share[0] < 1e-6 and 0.85 < sum(share) < 1 and abs(at - plots.step_radius(run.WAIST_UM)) < 5e-3,
       "%.3f of it in %d modes" % (sum(share), len(share)))
same = M.Several((0.6 ** 0.5, 0.4 ** 0.5 * M.FIELD * np.exp(1j))).profile(x), M.Two(0.4, 1.0).profile(x)
report("the light of several modes agrees with that of two", np.allclose(*same, atol=1e-9))
rows = O.load(os.path.join(os.path.dirname(HERE), "13_second_drive", "results"), "final.json")["lines"]
pairs = O.load(os.path.join(os.path.dirname(HERE), "17_stretched_pair", "results"), "final.json")["pairs"]
before = {"D2 tone": next(q for q in rows["D2"]["rows"] if q["name"] == "second tone on the EOM"), "D1": next(q for q in rows["D1"]["rows"] if q["name"] == "without the pump"),
          "D1 stretched": pairs["along"]["home"], "D2 stretched": pairs["D2 along"]["home"]}
for name, q in d["light"]["clouds"].items():
    a, b = next(s for s in q if s["radius_um"] == trap.MODE_RADIUS_UM), before[name]
    report("%s: with cooling light of 19 um the cloud agrees with that of its chapter within three standard errors" % plots.NAMES[name],
           abs(a["n_window"] - b["n_window"]) < 3 * np.hypot(a["sem_window"], b["sem_window"]), "%.4f and %.4f" % (a["n_window"], b["n_window"]))
chapter.refinement(HERE, plots.page_content())
finish()
