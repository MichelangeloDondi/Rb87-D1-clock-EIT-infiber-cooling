"""The van der Waals interaction of two rubidium atoms in a Rydberg level nS_1/2 and the static polarizability of the level (chapter 40), in second-order perturbation theory:

    C_6 = (2/3) sum_{k, l} R_k^2 R_l^2 / (E_k + E_l - 2 E_nS),        V(R) = -C_6 / R^6,                                                     (1)
    alpha = (2/3) sum_k R_k^2 / (E_k - E_nS),                         E(F) = E_nS - alpha F^2 / 2,                                          (2)

in atomic units, with R_k the radial matrix element of r between nS and the levels k of the P series. The energies come from the quantum defects of W. Li, I. Mourachko, M. W. Noel, and T. F. Gallagher, Phys. Rev. A 67,
052502 (2003), and the radial functions from a Numerov integration of the Coulomb equation at these energies, from outside to the classically forbidden region near the core. The fine structure of the P series
enters with its weights 1/3 and 2/3."""
from functools import lru_cache

import numpy as np

DEFECTS = {"S1/2": (3.1311804, 0.1784), "P1/2": (2.6548849, 0.2900), "P3/2": (2.6416737, 0.2950)}
RYDBERG = 0.5 / (1 + 1 / (86.909180520 * 1822.888486))             # the reduced-mass energy unit R_Rb (hartree)
GHZ_UM6 = 6.579683920502e6 * (5.29177210903e-5) ** 6               # of one atomic unit of C_6
MHZ_CM2_V2 = 2.48832e-10                                           # of one atomic unit of the polarizability, in MHz / (V/cm)^2


def effective(n, series):
    """the effective principal quantum number n* = n - delta_0 - delta_2 / (n - delta_0)^2"""
    d0, d2 = DEFECTS[series]
    return n - d0 - d2 / (n - d0) ** 2


def energy(n, series):
    return -RYDBERG / effective(n, series) ** 2


@lru_cache(maxsize=None)
def radial(n, series, h=0.01):
    """(grid of x = r^(1/2), X(x)) with u(r) = r R(r) = x^(1/2) X, normalized. X'' = [4 l(l+1) + 3/4] / x^2 X + 8 x^2 (V - E) X with V = -1/x^2"""
    l, nu = {"S": 0, "P": 1}[series[0]], effective(n, series)
    x = np.arange(int(np.sqrt(2 * nu * (nu + 15)) / h), int(np.sqrt(0.6 + 0.4 * l) / h), -1) * h
    g = (4 * l * (l + 1) + 0.75) / x ** 2 + 8 * x ** 2 * (-1 / x ** 2 + 0.5 / nu ** 2)
    X = np.zeros(len(x))
    X[0], X[1] = 1e-10, 2e-10
    a = 1 - h * h * g / 12
    for i in range(1, len(x) - 1):
        X[i + 1] = ((12 - 10 * a[i]) * X[i] - a[i - 1] * X[i - 1]) / a[i + 1]
        if abs(X[i + 1]) > 1e6:
            X[:i + 2] *= 1e-6
    # near the core the irregular part grows: cut where |X| rises again inside the inner turning point
    inner = np.nonzero(x ** 2 < (l * (l + 1) if l else 1.0))[0]
    if len(inner):
        j = inner[0] + int(np.argmin(np.abs(X[inner[0]:])))
        X[j:] = 0.0
    return x, X / np.sqrt(np.sum(X ** 2 * x ** 2) * 2 * h)


def overlap(n, series, m, other, h=0.01):
    """the radial matrix element of r (a_0)"""
    (x, X), (y, Y) = radial(n, series, h), radial(m, other, h)
    k = min(len(x), len(y))
    i, j = int(round((x[0] - y[0]) / h)) if x[0] > y[0] else 0, int(round((y[0] - x[0]) / h)) if y[0] > x[0] else 0
    k = min(len(x) - i, len(y) - j)
    return float(np.sum(X[i:i + k] * Y[j:j + k] * x[i:i + k] ** 4) * 2 * h)


def c6_GHz_um6(n, reach=12):
    """C_6 (GHz um^6) of two atoms in nS_1/2, positive for repulsion, with the P levels up to reach above and below"""
    levels = [(m, s, w) for s, w in (("P1/2", 1 / 3), ("P3/2", 2 / 3)) for m in range(n - reach, n + reach + 1)]
    R2 = [w * overlap(n, "S1/2", m, s) ** 2 for m, s, w in levels]
    E = [energy(m, s) - energy(n, "S1/2") for m, s, _ in levels]
    return -float(2 / 3 * sum(a * b / (e + f) for a, e in zip(R2, E) for b, f in zip(R2, E))) * GHZ_UM6


def polarizability(n, reach=12):
    """the static polarizability (MHz / (V/cm)^2) of nS_1/2 by Eq. (2), with the P levels up to reach above and below"""
    levels = [(m, s, w) for s, w in (("P1/2", 1 / 3), ("P3/2", 2 / 3)) for m in range(n - reach, n + reach + 1)]
    return MHZ_CM2_V2 * 2 / 3 * sum(w * overlap(n, "S1/2", m, s) ** 2 / (energy(m, s) - energy(n, "S1/2")) for m, s, w in levels)


def published_fit(n):
    """the fit of K. Singer, J. Stanojevic, M. Weidemueller, and R. Cote, J. Phys. B 38, S295 (2005), for n = 30 to 95"""
    return -n ** 11 * (11.97 - 0.8486 * n + 3.385e-3 * n ** 2) * GHZ_UM6
