"""The checks of chapter 10: the emission nodes give the exact mean transverse recoil of each polarization, the trajectories of each orbit
and of the cloud reproduce the master equation after 10 ms within three standard errors, and the pages and the figure are those of the
results (core/chapter.py). One line PASS or FAIL per check.

    python checks.py
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)
import numpy as np                                               # noqa: E402
from scipy.special import roots_legendre                         # noqa: E402
from core import chapter, d1                                     # noqa: E402
from core.checks import report, finish                           # noqa: E402
import plots                                                     # noqa: E402

# the transverse recoil of one emitted photon, E_R (1 - u^2), averaged over the emission pattern of the nodes of core.d1: 3/5 E_R for a
# sigma photon and 4/5 E_R for a pi photon
u, w = roots_legendre(d1.EMISSION_NODES)
for kind, pattern, exact in (("sigma", 3 / 8 * (1 + u ** 2), 0.6), ("pi", 3 / 4 * (1 - u ** 2), 0.8)):
    mean = float(np.sum(w * pattern * (1 - u ** 2)))
    report("the emission nodes give the mean transverse recoil of a %s photon, %.1f E_R" % (kind, exact), abs(mean - exact) < 1e-12,
           "%.15f" % mean)
chapter.trajectories(HERE, plots.page_content())
finish()
