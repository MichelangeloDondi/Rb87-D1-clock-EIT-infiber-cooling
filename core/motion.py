"""The axial motion of an atom in one site of the lattice, in two descriptions with one interface:

    HARMONIC    the harmonic oscillator of frequency omega_z, the curvature of the site at its bottom (chapter 1)
    LATTICE     the bound states of the site itself, the potential U sin^2(k_t z) of the standing wave (from chapter 2 on)

Each provides the level energies (rad/us) of its N lowest levels, the recoil operator exp(i eta (a + a^dagger)) of a photon in its eigenbasis,
with eta the Lamb-Dicke parameter of that photon in units of the harmonic length z_0 = sqrt(hbar / (2 m omega_z)), the number of bound levels,
and the thermal populations of the levels at a temperature T, P_n proportional to exp(-E_n / k_B T).

The site is diagonalized in a basis of NB harmonic-oscillator states through the eigenbasis of the position operator (a discrete variable
representation), in which any function of z is diagonal: H = p^2 / 2m + V(z), with V(z) = U sin^2(k_t z) for |k_t z| <= pi / 2 and V = U
beyond, so that the neighboring sites, which tunneling at this depth does not reach, do not enter. The levels crowd towards the top of the site,
where they also tunnel to the neighboring sites. The kept levels are the lowest levels below U whose energies agree within 1 Hz with those of
a basis 1.5 times larger; their number is close to the semiclassical count (4/pi) U / hbar omega_z. The level spacing decreases from omega_z by about E_r / hbar per quantum, E_r = (hbar k_t)^2 / 2m, and a perturbative expansion of the potential
to fourth order gives E_n = hbar omega_z n - E_r (n^2 + n) / 2 (core/test_motion.py).

The energies of the levels are given from the ground level, E_n - E_0, which is what the axial dynamics needs; the same eigensolve also
gives the zero-point energy E_0 above the bottom of the potential, so that the absolute energies E_n are available for the radial motion
(core.orbits). Written as H = p^2 / 2m + U S(z), with S(z) = sin^2(k_t z) for |k_t z| <= pi / 2 and S = 1 beyond, the Hamiltonian depends
on the depth U through the depth operator S alone, and by the theorem of Hellmann and Feynman dE_n / dU = <n|S|n>: depth_operator gives the
matrix of S between the levels, whose diagonal is the sensitivity of each absolute energy to the depth.
"""
from functools import lru_cache
import numpy as np
import config
from . import constants as k, trap, oscillator as osc

TWO_PI = 2 * np.pi
NB = 240                           # harmonic-oscillator states of the basis: its grid reaches beyond the edge of the site, |k_t z| = pi / 2


class Harmonic:
    name = "harmonic"

    def __init__(self, power_W=config.TRAP_POWER_W):
        self.wz = TWO_PI * trap.axial_frequency_kHz(power_W) * 1e-3
        self.bound = trap.bound_levels(power_W)

    def energies(self, N):
        return self.wz * np.arange(N)

    def recoil(self, N, eta):
        return osc.recoil(N, eta)


class Lattice:
    name = "lattice"

    def __init__(self, power_W=config.TRAP_POWER_W):
        self.power_W = power_W
        self.wz = TWO_PI * trap.axial_frequency_kHz(power_W) * 1e-3
        self.U_MHz = trap.depth_MHz(power_W)
        self.eta_t = k.D1["wavelength_nm"] / config.TRAP_WAVELENGTH_NM * trap.lamb_dicke(power_W)       # k_t z_0
        self.E, self.V, self.lam, self.W, self.E0 = _site(float(power_W))
        larger = _site(float(power_W), 1.5)[0]
        ok = (np.abs(self.E - larger[:len(self.E)]) < 1e-6) & (self.E0 + self.E < self.U_MHz)    # converged, and below U above the bottom
        self.bound = int(np.argmin(ok)) if not ok.all() else len(ok)   # the first level that is not converged, or above U
        self._there = {}

    def energies(self, N):
        return TWO_PI * self.E[:N]

    def absolute(self, N):
        """the energies (MHz) of the N lowest levels above the bottom of the potential, E_0 + (E_n - E_0), from one eigensolve"""
        return self.E0 + self.E[:N]

    def depth_operator(self, N):
        """the matrix of the depth operator S(z) between the N lowest levels: dE_n / dU = S_nn, and the force of the depth on an axial state
        psi is -<psi|S|psi> dU (Hellmann and Feynman)"""
        phase, X = self.eta_t * self.lam, self.on_grid(N)
        return X.T @ (np.where(np.abs(phase) <= np.pi / 2, np.sin(phase) ** 2, 1.0)[:, None] * X)

    def on_grid(self, N):
        """the N lowest levels (columns) on the grid of positions"""
        if N not in self._there:
            self._there[N] = self.W.T @ self.V[:, :N]
        return self._there[N]

    def recoil(self, N, eta):
        X = self.on_grid(N)
        return X.T @ (np.exp(1j * eta * self.lam)[:, None] * X)


@lru_cache(maxsize=4)
def _grid(scale=1.0):
    """of the basis of scale x NB states of the oscillator: the position z / z_0 on its grid, its eigenvectors, and the square of a - a^dagger"""
    a = osc.lowering(int(scale * NB))
    lam, W = np.linalg.eigh(a + a.T)
    return lam, W, (a - a.T) @ (a - a.T)


@lru_cache(maxsize=4)
def _site(power_W, scale=1.0):
    """the energies (MHz) from the ground level, the eigenvectors of the site in the harmonic basis of scale x NB states, the position grid
    and its weights, and the zero-point energy E_0 (MHz) above the bottom of the potential, all from one eigensolve"""
    wz = trap.axial_frequency_kHz(power_W) * 1e-3
    U = trap.depth_MHz(power_W)
    eta_t = k.D1["wavelength_nm"] / config.TRAP_WAVELENGTH_NM * trap.lamb_dicke(power_W)      # k_t z_0
    lam, W, momentum = _grid(scale)
    phase = eta_t * lam
    V = np.where(np.abs(phase) <= np.pi / 2, U * np.sin(phase) ** 2, U)
    kinetic = -(wz / 4) * momentum                                 # p^2 / 2m in units of h x MHz
    E, vec = np.linalg.eigh(kinetic + (W * V[None, :]) @ W.T)
    return E - E[0], _fix_signs(vec), lam, W, float(E[0])


def _fix_signs(vec):
    """the bound states with a fixed sign, which eigh leaves free: an even state positive at the center of the site, an odd state with a
    positive slope there. The value and the slope at the center follow from the harmonic components through phi_k(0), with
    phi_(k+2)(0) / phi_k(0) = -((k + 1) / (k + 2))^(1/2), and phi_k'(0) proportional to k^(1/2) phi_(k-1)(0) - (k + 1)^(1/2) phi_(k+1)(0).
    The convention is smooth in the depth of the site, so that sites of different depth, between which chapter 10 carries the axial state
    of an atom level by level, share it, on every platform"""
    K = vec.shape[0]
    f0 = np.zeros(K + 1)
    f0[0] = 1.0
    for j in range(0, K - 1, 2):
        f0[j + 2] = -f0[j] * np.sqrt((j + 1) / (j + 2))
    f1 = np.array([np.sqrt(j) * f0[j - 1] - np.sqrt(j + 1) * f0[j + 1] if j % 2 else 0.0 for j in range(K)])
    even = (vec[0::2, :] ** 2).sum(axis=0) > 0.5
    value = np.where(even, f0[:K] @ vec, f1 @ vec)
    return vec * np.where(value < 0, -1.0, 1.0)[None, :]


def thermal(motion, N, T_uK):
    """the populations of the N lowest levels at the temperature T, normalized on them"""
    E = motion.energies(N) / TWO_PI * 1e3                          # kHz
    p = np.exp(-(E - E[0]) / (k.KHZ_PER_UK * T_uK))
    return p / p.sum()


HARMONIC = Harmonic()
LATTICE = Lattice()
