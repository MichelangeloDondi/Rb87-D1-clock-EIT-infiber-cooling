"""The light of the published experiment on one atom in an optical tweezer (core.tweezer): the dark state and the narrow resonance of its light, the recoil of a photon and the decay of the excited sublevels.

    python core/test_tweezer.py"""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config                                                      # noqa: E402
config.TRAP_WAVELENGTH_NM = 851.0
from core import tweezer as TW                                     # noqa: E402
from core.checks import finish, report                             # noqa: E402

dark, narrow = TW.pair((2,))
report("with F' = 2 alone the pair |2,-2>, |2,-1> has a dark state", dark[1] < 0.01 * narrow[1], "%.1e and %.1e photons per us" % (dark[1], narrow[1]))
ratio = np.sqrt(dark[2][1] / dark[2][0])
report("this state holds the two sublevels in the ratio of the two Rabi frequencies", abs(ratio / (TW.PROBE_MHZ / TW.CONTROL_MHZ) - 1) < 0.02, "%.3f and %.3f" % (ratio, TW.PROBE_MHZ / TW.CONTROL_MHZ))
three = 1e3 * (TW.PROBE_MHZ ** 2 + TW.CONTROL_MHZ ** 2) / (4 * TW.DELTA_MHZ)
report("the narrow state lies above it by the light shift of three levels within 15 percent", abs((narrow[0] - dark[0]) / three - 1) < 0.15, "%.1f and %.1f kHz" % (narrow[0] - dark[0], three))
bright = TW.pair((0, 1, 2, 3))[0]
report("the other levels make the dark state send out more than a hundred times the photons", bright[1] > 100 * dark[1], "%.0f times" % (bright[1] / dark[1]))
T = TW.Tweezer(0.0)
R, eta = T.recoil(1.0), T.eta
report("a photon along the mode takes n = 0 to n = 1 with the amplitude of the Lamb-Dicke parameter", abs(R[1, 0] - 1j * eta * np.exp(-0.5 * eta ** 2)) < 1e-10, "eta = %.3f" % eta)
decay = sum(np.sum(np.abs(A) ** 2, axis=0) for A in T.down.values())
report("the paths of the decay of every excited sublevel add to one", np.abs(decay - 1).max() < 1e-9, "%.1e" % np.abs(decay - 1).max())
finish()
