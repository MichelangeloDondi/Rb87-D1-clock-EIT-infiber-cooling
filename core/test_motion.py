"""Tests of core/motion.py: the spectrum of the site against perturbation theory and the semiclassical count of its bound levels, the recoil
operator of the position grid against the exact one, and the thermal populations."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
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
# the sign convention of the eigenvectors: independent of the signs that the eigensolver returns, and smooth in the depth of the site, so
# that the generators of sites of different depth, which chapter 9 adds level by level, share it
E0, vec0 = motion._site.__wrapped__(float(config.TRAP_POWER_W))[:2]
flipped = vec0 * np.random.default_rng(1).choice([-1.0, 1.0], vec0.shape[1])[None, :]
report("the sign convention does not depend on the signs the eigensolver returns", np.array_equal(motion._fix_signs(flipped), vec0))
# the overlaps of each bound state with itself at the next depth, computed on a common grid of the phase k_t z of the lattice: the state
# sum_n c_n phi_n(x) with x = z / (2^1/2 z_0) and k_t z_0 = eta_t, as in core.motion._site
theta = np.linspace(-np.pi, np.pi, 4001)


def wavefunctions(power_W):
    E1, vec1 = motion._site.__wrapped__(power_W)[:2]
    eta_t = k.D1["wavelength_nm"] / config.TRAP_WAVELENGTH_NM * trap.lamb_dicke(power_W)
    x = theta / (np.sqrt(2) * eta_t)
    phi = np.zeros((vec1.shape[0], len(x)))
    phi[0] = np.pi ** -0.25 * np.exp(-x ** 2 / 2)
    phi[1] = np.sqrt(2) * x * phi[0]
    for n in range(1, vec1.shape[0] - 1):
        phi[n + 1] = np.sqrt(2 / (n + 1)) * x * phi[n] - np.sqrt(n / (n + 1)) * phi[n - 1]
    psi = vec1.T @ phi / np.sqrt(np.sqrt(2) * eta_t)
    return psi[:motion.Lattice(power_W).bound]                     # the kept levels: converged, and below the depth


flips, worst, previous = 0, 1.0, None
for scale in np.linspace(0.1, 1.0, 40):
    psi = wavefunctions(scale * float(config.TRAP_POWER_W))
    if previous is not None:
        m = min(len(psi), len(previous))
        overlap = np.trapz(previous[:m] * psi[:m], theta, axis=1)
        flips += int(np.sum(overlap < 0))
        worst = min(worst, float(overlap.min()))
    previous = psi
report("the bound states keep their sign from one depth to the next, over 40 depths from 0.1 to 1 times the trap power", flips == 0,
       "%d sign changes; smallest overlap of a level with itself at the next depth %.3f" % (flips, worst))

# the kept levels lie below the depth U measured from the bottom of the potential: E_0 + (E_n - E_0) < U, with E_0 the zero-point energy,
# which the level spacing alone, E_n - E_0 < U, would miss by E_0; and every kept level is converged in the basis, at depths down to the
# shallow sites at the wall of the core
bad = []
for scale in (0.006, 0.02, 0.1, 0.5, 1.0):
    site = motion.Lattice(scale * float(config.TRAP_POWER_W))
    absolute = site.E0 + site.E[:site.bound]
    larger = motion._site(scale * float(config.TRAP_POWER_W), 1.5)[0][:site.bound]
    if np.any(absolute >= site.U_MHz) or np.any(np.abs(site.E[:site.bound] - larger) >= 1e-6):
        bad.append(scale)
    first = site.bound < len(site.E) and (site.E0 + site.E[site.bound] >= site.U_MHz or abs(site.E[site.bound] - motion._site(
        scale * float(config.TRAP_POWER_W), 1.5)[0][site.bound]) >= 1e-6)
    if site.bound < len(site.E) and not first:
        bad.append(scale)
report("the kept levels of a site lie below the depth from the bottom of the potential and are converged, from 0.006 to 1 times the trap "
       "power, and the first level left out is not both", not bad, "failing at %s times the power" % bad if bad else "")
finish()
