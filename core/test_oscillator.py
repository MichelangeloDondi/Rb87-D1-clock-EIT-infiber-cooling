"""Tests of core/oscillator.py: the recoil operator against the matrix exponential in a large space, and its unitarity on the low levels."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import numpy as np
from scipy.linalg import expm
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core import oscillator as osc
from core.checks import report, finish

for eta in (0.011, 0.11, 0.5):
    N, M = 30, 160
    a = osc.lowering(M)
    big = expm(1j * eta * (a + a.T))[:N, :N]
    diff = np.abs(osc.recoil(N, eta) - big).max()
    report("recoil exp(i eta x) against the matrix exponential, eta = %g" % eta, diff < 1e-12, "largest difference %.1e" % diff)

D = osc.recoil(80, 0.11)
low = D[:, :20]
report("recoil columns of the low levels are normalized", np.allclose(np.sum(np.abs(low) ** 2, axis=0), 1, atol=1e-12))
p = osc.thermal(40, 1.615)
report("thermal populations: normalized, mean close to nbar", abs(p.sum() - 1) < 1e-14 and abs(p @ np.arange(40) - 1.615) < 1e-6,
       "mean %.6f" % (p @ np.arange(40)))
finish()
