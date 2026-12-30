"""The checks of chapter 10: the emission nodes give the exact mean transverse recoil of each polarization, the incoherent treatment of the
tones outside the coherent blocks, the field inside its range of search, and the checks of the trajectories (core/chapter.py): the atoms at
rest against the master equation, the search, the numerical parameters, the estimate of <n> after 10 ms, the map, the pages and the figures.
One line PASS or FAIL per check.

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
import numpy as np                                               # noqa: E402
from scipy.special import roots_legendre                         # noqa: E402
from core import chapter, d1, optimize as O                      # noqa: E402
from core.checks import report, finish                           # noqa: E402
import plots                                                     # noqa: E402

# the transverse recoil of one emitted photon, E_R (1 - u^2), averaged over the emission pattern of the nodes of core.d1: 3/5 E_R for a
# sigma photon and 4/5 E_R for a pi photon
u, w = roots_legendre(d1.EMISSION_NODES)
for kind, pattern, exact in (("sigma", 3 / 8 * (1 + u ** 2), 0.6), ("pi", 3 / 4 * (1 - u ** 2), 0.8)):
    mean = float(np.sum(w * pattern * (1 - u ** 2)))
    report("the emission nodes give the mean transverse recoil of a %s photon, %.1f E_R" % (kind, exact), abs(mean - exact) < 1e-12,
           "%.15f" % mean)
o = O.load(plots.RESULTS, "optimum.json")
s = plots.PROBLEM.settings(np.array(o["refinement"]["x"]))
tones, probe, control = s.tones(plots.PROBLEM.model)
near = min(abs(r[-1]) for r in plots.PROBLEM.model.raman_detunings(tones, probe, control))
report("no two tones treated incoherently are within %g MHz of a two-photon resonance" % d1.SECULAR_MIN_MHZ, near >= d1.SECULAR_MIN_MHZ,
       "smallest two-photon detuning %.1f MHz" % near)
inside = sum(o["internal_10ms"][0]) + sum(o["internal_10ms"][1])        # the two coherent blocks, both of which cool
report("after 10 ms at least 95 percent of the atoms are in the clock pair and the second pair", inside > 0.95, "%.4f" % inside)
report("the field lies within its range of search", abs(s.B_G) < plots.PROBLEM.B_RANGE_G - 1e-6, "%+.3f G" % s.B_G)
chapter.trajectories(plots.HERE, plots.PROBLEM, plots.page_content())
finish()
