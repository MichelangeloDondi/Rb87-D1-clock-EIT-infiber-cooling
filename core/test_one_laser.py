"""Tests of core/one_laser.py: two lasers against core.raman, the sum over the lines against its closed form, and the reading against the truth without a light shift: python core/test_one_laser.py"""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np                                                 # noqa: E402
from scipy.special import jv                                       # noqa: E402
from core import one_laser as ONE, raman as RA                     # noqa: E402
from core.checks import finish, report                             # noqa: E402

for d in (34.0, 500.0):
    q, r = ONE.response(*ONE.two(d, 1.0)), RA.raman_rates(RA.below_d1(d), "linear")
    report("two lasers %g GHz below the line give the coupling of core.raman" % d, abs(q["rabi"] / r["omega_R"] - 1) < 2e-3, "ratio %.5f" % (q["rabi"] / r["omega_R"]))
whole = ONE.response(*ONE.two(500.0, 0.5))["rabi"]
part = [ONE.response(*ONE.beams(500.0, 1.0, t, -0.268, 0.5))["rabi"] / whole for t in np.deg2rad((45.0, 90.0, 180.0))]
closed = [abs(float(jv(1, 2 * np.sin(t / 2)))) for t in np.deg2rad((45.0, 90.0, 180.0))]
report("far below the line the pairs of lines add up to J1(2 beta sin(theta / 2))", np.allclose(part, closed, atol=0.01), "%s and %s" % (np.round(part, 3), np.round(closed, 3)))
report("the pulse repeats when the mirror moves by half the wavelength of the drive", abs(ONE.path_period_cm(7.1) - 2.111) < 0.002, "%.3f cm at 7.1 GHz" % ONE.path_period_cm(7.1))
far, two = ONE.far(-1), ONE.response(*ONE.two(500.0, 1.0))
report("the second laser drives the pulse with the first sideband of its EOM alone", abs(far["rabi"] / two["rabi"] / jv(1, ONE.FAR_INDEX) - 1) < 1e-3, "%.4f of two lasers of one line each, J1 = %.4f" % (far["rabi"] / two["rabi"], jv(1, ONE.FAR_INDEX)))
report("two beams of opposite circular polarization drive nothing, and two of equal polarization shift the transition by more than its Rabi frequency", ONE.far(-1, circular=(1.0, -1.0))["rabi"] < 1e-3 * far["rabi"] and abs(ONE.far(-1, circular=(1.0, 1.0))["shift"]) > 1.5)
W, energies = RA.before()[0], RA.sites()[1]
cold = [RA.thermal(0.02, len(E)) for E in energies]
n = ONE.reading(W, cold, 0.0, 0.0)
half = [ONE.reading(W, cold, s, f, area=0.5 * ONE.AREA) / 0.02 for s, f in ((0.0, 0.0), (-0.77, 0.6))]
report("without a light shift the sidebands of a thermal cloud read its <n> within ten percent, as in chapter 15", abs(n / 0.02 - 1) < 0.10, "%.4f for 0.02" % n)
report("a drive that follows 0.6 of the light shift reads as light without a shift, within five percent", abs(half[1] / half[0] - 1) < 0.05, "ratios %s" % np.round(half, 3))
finish()
