"""Tests of the decomposition of the Fano profile (core/spectrum.py) against its definition: the amplitudes of the paths through the excited
sublevels add to the amplitude of Eq. (1), whose imaginary part is the spectrum; a Lambda system with one excited sublevel and no decay of its
F = 2 sublevel has an exact dark state at its two-photon resonance; and two paths whose probe and control couplings have ratios of opposite
sign leave none, while each path alone does."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core import spectrum as SP                                        # noqa: E402
from core.checks import report, finish                                 # noqa: E402

G = SP.GAMMA
D1, D2 = 2 * np.pi * 45.0, 2 * np.pi * (45.0 + 817.0)                 # detunings of the probe from the two excited sublevels, rad/us
Oc, Op = 2 * np.pi * 7.5, 2 * np.pi * 0.52                             # Rabi frequencies of the control and the probe on the first path
nu_z = 2 * np.pi * 0.3


def profile(sign, decay=0.0):
    """a Lambda system through two excited sublevels whose ratios of probe to control coupling have the relative sign sign"""
    H = np.array([[-D1 - 0.5j * G, 0, 0.5 * Oc], [0, -D2 - 0.5j * G, 0.5 * Oc], [0.5 * Oc, 0.5 * Oc, -0.5j * decay]], complex)
    b = np.array([0.5 * Op, sign * 0.5 * Op, 0.0])
    return SP.Fano(H, b, ["|2′,0⟩", "|1′,0⟩", "|2,+1⟩"], nu_z, Op)


nu = np.linspace(-3 * nu_z, 3 * nu_z, 401)
f = profile(-1, decay=2 * np.pi * 1e-3)
gap = np.max(np.abs(f.paths(nu).sum(axis=0) - f.amplitude(nu))) / np.max(np.abs(f.amplitude(nu)))
report("the paths add to the amplitude of Eq. (1)", gap < 1e-12, "largest difference %.1e of the amplitude" % gap)
gap = np.max(np.abs(-2 * np.imag(f.amplitude(nu)) - f.spectrum(nu))) / np.max(f.spectrum(nu))
report("the spectrum is -2 Im of the amplitude", gap < 1e-12, "largest difference %.1e of the spectrum" % gap)
alone = [profile(-1).only(k).cancellation()["depth"] for k in (0, 1)]
report("each path alone, without decay, has an exact dark state", max(alone) < 1e-9, "2|A|/S0 = %.1e and %.1e at the minimum" % tuple(alone))
both, same = profile(-1).cancellation()["depth"], profile(+1).cancellation()["depth"]
report("two paths with ratios of opposite sign leave no dark state, of the same sign they do", both > 1e3 * max(alone) and same < 1e-9,
       "2|A|/S0 = %.1e with opposite and %.1e with equal ratios" % (both, same))
# the lowest rate against a fine scan: S <= 2|A|, so it lies at or below the value at the minimum of |A|, and with two paths A has a real part
# there, so that the two minima part
g = profile(-1, decay=2 * np.pi * 1e-3)
low, can = g.lowest(), g.cancellation()
fine = np.linspace(-g.sideband, g.sideband, 200001)
S = g.spectrum(fine) / g.S0
at_can = g.spectrum([can["nu_kHz"] * 2 * np.pi * 1e-3])[0] / g.S0
report("the lowest rate is that of a fine scan, and lies at or below the rate and 2|A|/S0 at the minimum of |A|",
       abs(low["S"] - S.min()) <= 1e-9 * S.max() and low["S"] <= at_can * (1 + 1e-9) and low["S"] <= can["depth"] * (1 + 1e-9),
       "S/S0 = %.3e at %+.2f kHz, against %.3e (scan), %.3e and 2|A|/S0 = %.3e at the minimum of |A|, %+.2f kHz"
       % (low["S"], low["nu_kHz"], S.min(), at_can, can["depth"], can["nu_kHz"]))
finish()
