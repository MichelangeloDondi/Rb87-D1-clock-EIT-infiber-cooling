"""The axial harmonic oscillator, truncated to its N lowest levels.

The photon recoil along the axis is the operator exp(i eta x), x = a + a^dagger, which displaces the momentum by hbar k. Its matrix elements
are exact [K. E. Cahill and R. J. Glauber, Phys. Rev. 177, 1857 (1969)]:
    <m| exp(i eta x) |n> = (n! / m!)^(1/2) (i eta)^(m - n) exp(-eta^2 / 2) L_n^(m - n)(eta^2)   for m >= n,
and <n| exp(i eta x) |m> = <m| exp(i eta x) |n> by the symmetry of the operator. The N x N block is taken from the infinite matrix, so the
recoil out of the kept levels is not redistributed inside them.
"""
import numpy as np
from scipy.special import eval_genlaguerre, gammaln


def lowering(N):
    """the annihilation operator a"""
    return np.diag(np.sqrt(np.arange(1, N)), 1)


def number(N):
    return np.diag(np.arange(N, dtype=float))


def recoil(N, eta):
    """the N x N block of exp(i eta (a + a^dagger))"""
    D = np.zeros((N, N), complex)
    x = eta * eta
    for n in range(N):
        for m in range(n, N):
            d = m - n
            mag = np.exp(0.5 * (gammaln(n + 1) - gammaln(m + 1)) - x / 2) * eval_genlaguerre(n, d, x)
            D[m, n] = (1j * eta) ** d * mag
            D[n, m] = D[m, n]
    return D


def thermal(N, nbar):
    """the populations of a thermal state of mean occupation nbar, restricted to the N levels and normalized on them"""
    p = (nbar / (1 + nbar)) ** np.arange(N)
    return p / p.sum()
