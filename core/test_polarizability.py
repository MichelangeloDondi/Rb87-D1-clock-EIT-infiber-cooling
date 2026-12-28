"""Checks of core.polarizability: the sums over states against the published polarizabilities and wavelengths of equal light shifts of Arora and Sahoo (2012), the values that the study
uses at 1064 nm, and the scattering of the lattice against that of two separate lines, and in a process of its own the sums for cesium against the wavelength at which 6S1/2 has no light shift, measured by Ratkata et al.,
Phys. Rev. A 104, 052813 (2021), and against that of equal light shifts of 6S1/2 and 6P3/2 of Le Kien et al., Eur. Phys. J. D 67, 92 (2013). python core/test_polarizability.py"""
import json
import os
import subprocess
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if sys.argv[1:] == ["cesium"]:
    import config
    config.ISOTOPE = 133
    from scipy.optimize import brentq
    from core import constants as C, polarizability as P           # noqa: E402
    a = P.sum_over_states
    print(json.dumps(dict(static=list(a(np.inf)), lattice=[a(1064.0).S, C.ALPHA_5S_1064], tune_out_nm=brentq(lambda nm: a(nm).S, 879.0, 882.0), equal_nm=brentq(lambda nm: a(nm).S - a(nm).P32, 933.0, 938.0))))
    sys.exit()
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
r = subprocess.run([sys.executable, os.path.abspath(__file__), "cesium"], capture_output=True, text=True)
q = json.loads(r.stdout) if r.returncode == 0 else sys.exit(r.stderr[-2000:])
report("cesium: the light shift of 6S1/2 vanishes at the measured 880.218 nm within 0.1 nm", abs(q["tune_out_nm"] - 880.218) < 0.1, "%.3f nm" % q["tune_out_nm"])
report("cesium: 6S1/2 and 6P3/2 have the same scalar polarizability near 935 nm, and the sum gives the value of core.constants at 1064 nm", abs(q["equal_nm"] - 935.2) < 0.3 and abs(q["lattice"][0] / q["lattice"][1] - 1) < 1e-3,
       "%.1f nm, %.1f a.u." % (q["equal_nm"], q["lattice"][0]))
finish()
