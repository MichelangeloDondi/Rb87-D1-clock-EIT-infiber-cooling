"""Tests of core/motion.py: the spectrum of the site against perturbation theory and the semiclassical count of its bound levels, the recoil
operator of the position grid against the exact one, and the thermal populations."""
import os
import sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config  # noqa: E402
from core import motion, trap, constants as k, oscillator as osc  # noqa: E402
from core.checks import report, finish  # noqa: E402

L = motion.LATTICE
wz = trap.axial_frequency_kHz()                                          # kHz
Er = k.H / (2 * k.MASS * (config.TRAP_WAVELENGTH_NM * 1e-9) ** 2) * 1e-3  # recoil energy of a lattice photon over h, kHz
E = L.energies(12) / (2 * np.pi) * 1e3                                    # kHz
spacing = np.diff(E)
expected = wz - Er * np.arange(1, 12)
worst = np.abs(spacing[:6] - expected[:6]).max()
report("level spacings of the site against hbar omega_z - n E_r for n <= 6, within 0.5 kHz", worst < 0.5,
       "largest difference %.3f kHz; E_r/h = %.3f kHz, first spacings %s kHz" % (worst, Er, np.round(spacing[:4], 2).tolist()))
E_big = motion._site.__wrapped__(float(config.TRAP_POWER_W), 2.0)[0]
worst = np.abs(L.E[:L.bound] - E_big[:L.bound]).max()
report("the %d kept levels are converged in a basis twice as large, within 1 Hz" % L.bound, worst < 1e-6,
       "largest difference %.1e MHz; the top kept level lies %.3f MHz below U = %.3f MHz" % (worst, trap.depth_MHz() - L.E[L.bound - 1],
                                                                                         trap.depth_MHz()))
semi = 4 / np.pi * trap.depth_MHz() * 1e3 / wz
report("the number of kept levels against the semiclassical count (4/pi) U / hbar omega_z, within 2", abs(L.bound - semi) <= 2,
       "%d against %.1f" % (L.bound, semi))
# the recoil operator from the position grid against the exact matrix elements, in the harmonic basis (the grid function of the identity)
a = osc.lowering(motion.NB)
lam, W = np.linalg.eigh(a + a.T)
grid = (W * np.exp(1j * 0.11 * lam)[None, :]) @ W.T
worst = np.abs(grid[:40, :40] - osc.recoil(motion.NB, 0.11)[:40, :40]).max()
report("recoil operator of the position grid against the exact one, 40 lowest levels", worst < 1e-10, "largest difference %.1e" % worst)
# a recoil within the bound levels conserves the probability up to what it carries above them
R = L.recoil(L.bound, 0.11)
kept = np.real(np.sum(np.abs(R[:, :5]) ** 2, axis=0))
report("a recoil from the five lowest levels stays within the bound levels to 1e-6", np.all(np.abs(kept - 1) < 1e-6), "%.2e" % np.abs(kept - 1).max())
# thermal populations: geometric for the harmonic oscillator, with the mean of the Bose-Einstein occupation
p = motion.thermal(motion.HARMONIC, 37, 30.0)
nbar = trap.thermal_occupation(30.0)
report("harmonic thermal populations against the geometric distribution", np.abs(p - osc.thermal(37, nbar)).max() < 1e-12)
finish()
