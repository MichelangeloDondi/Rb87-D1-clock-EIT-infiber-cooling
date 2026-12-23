"""Checks of core.polarizability: the sums over states against the published polarizabilities and wavelengths of equal light shifts of Arora and Sahoo (2012), the values that the study
uses at 1064 nm, and the scattering of the lattice against that of two separate lines. python core/test_polarizability.py"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core import constants as k, polarizability as PZ, trap        # noqa: E402
from core.checks import report, finish                             # noqa: E402

static = PZ.sum_over_states(np.inf)
report("the static polarizabilities are those of the source, Tables II, IV and V", np.allclose(static, (318.3, 810.5, 868.0, -165.9), atol=0.06), ", ".join("%.1f" % a for a in static))
alpha = PZ.sum_over_states(1064.0)
report("the polarizability of 5S1/2 at 1064 nm is that of Table III", abs(alpha.S - 687.3) < 0.5, "%.1f" % alpha.S)
report("the values of the study at 1064 nm are those of core.constants, and the sum agrees within 0.2 percent",
       PZ.at(1064.0) == PZ.Alpha(k.ALPHA_5S_1064, k.ALPHA_5P12_1064, k.ALPHA0_5P32_1064, k.ALPHA2_5P32_1064) and all(abs(a / b - 1) < 2e-3 for a, b in zip(alpha, PZ.at(1064.0))))
for nm, name, excited in ((787.633, "5P1/2", lambda a: a.P12), (1350.801, "5P1/2", lambda a: a.P12), (1414.83, "5P3/2, m_J = 1/2", lambda a: a.P32 - a.P32_tensor),
                          (790.018, "5P3/2, m_J = 3/2", lambda a: a.P32 + a.P32_tensor)):
    a, b = (PZ.sum_over_states(nm + d) for d in (-0.01, 0.01))
    report("5S1/2 and %s have the same polarizability within 0.01 nm of %.3f nm, Table VIII" % (name, nm), (a.S - excited(a)) * (b.S - excited(b)) < 0)
w, up, down = 2 * np.pi * k.C / 1064e-9, 0.0, 0.0
for line in (k.D1, k.D2):
    w0 = 2 * np.pi * line["f_Hz"]
    g = 1 / (w0 - w) + 1 / (w0 + w)
    up, down = up + line["dipole_Cm"] ** 2 * line["gamma_MHz"] * (w / w0) ** 3 * g ** 2, down + line["dipole_Cm"] ** 2 * g
apart, (total, change) = (2 * np.pi * 1e6) ** 2 * trap.depth_MHz() * up / down, PZ.scattering(1064.0, trap.depth_MHz())
report("an atom scatters the lattice at the rate of the two lines apart within 1 percent, and few of these photons can change its state", abs(total / apart - 1) < 0.01 and change / total < 2e-3,
       "%.2f and %.2f photons per second" % (total, apart))
finish()
