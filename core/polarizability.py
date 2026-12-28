"""The polarizabilities of 5S1/2, 5P1/2 and 5P3/2 of rubidium in linearly polarized light, as sums over states.

The light shift of a sublevel in the lattice is -alpha I / (2 eps0 c). For a level v of angular momentum J the scalar and the tensor polarizabilities are, in atomic units,

    alpha_0 = 2 / (3 (2J + 1)) sum_k E_k |<k||D||v>|^2 / (E_k^2 - w^2),        alpha_2 = the same sum with each term times t(J_k),                          (1)

with E_k the energy of the level k above v, negative for a level below it, and w that of a photon. For J = 3/2 the factor t is -1, 4/5 and -1/5 for J_k = 1/2, 3/2 and 5/2, and a
level of J = 1/2 has no tensor part. The reduced matrix elements, the core and the tail are those of B. Arora and B. K. Sahoo, Phys. Rev. A 86, 033416 (2012), Tables I to V, and the
energies those of the NIST Atomic Spectra Database. The tail, the sum over the levels above those listed, is known at zero frequency, and it is scaled as one level at TAIL_CM.

At 1064 nm the study uses the values of core.constants, which at() returns there.

The same light scatters. An atom in 5S1/2 turns a photon of the polarization e into one of e' with an amplitude proportional to

    a_s (e'* . e) + i a_v (e'* x e) . sigma,        a_s = (d1^2 g1 + d2^2 g2) / (d1^2 + d2^2),        a_v = (d1^2 h1 - d2^2 h2 / 2) / (d1^2 + d2^2),          (2)

with d1 and d2 the reduced dipoles of the D lines, sigma the Pauli matrices of the electron, g = 1/(w_t - w) + 1/(w_t + w) and h = 1/(w_t - w) - 1/(w_t + w). The first part keeps the
internal state. The second one, which grows with the fine structure over the detuning, can change it."""
from collections import namedtuple
from functools import lru_cache

import numpy as np

import config
from . import constants as k

HARTREE_CM = 219474.6313705                                        # one hartree in cm^-1
TAIL_CM = 21000.0                                                  # the energy (cm^-1) of the tail above 5P, between the last level listed and the continuum
ENERGY_CM = {"5s1/2": 0.0, "5p1/2": 12578.950, "5p3/2": 12816.545, "4d5/2": 19355.203, "4d3/2": 19355.649, "6s1/2": 20132.510, "6p1/2": 23715.081, "6p3/2": 23792.591,
             "5d3/2": 25700.536, "5d5/2": 25703.498, "7s1/2": 26311.437, "7p1/2": 27835.02, "7p3/2": 27870.11, "6d3/2": 28687.127, "6d5/2": 28689.390, "8s1/2": 29046.816,
             "8p1/2": 29834.94, "8p3/2": 29853.79, "7d3/2": 30280.113, "7d5/2": 30281.620, "9s1/2": 30499.031, "9p1/2": 30958.91, "9p3/2": 30970.19, "8d3/2": 31221.440,
             "8d5/2": 31222.518, "10s1/2": 31362.331, "9d3/2": 31821.855, "9d5/2": 31822.680}
# the reduced matrix elements <k||D||v> (e a_0) of the levels v
DIPOLES = {
    "5s1/2": {"5p1/2": 4.227, "6p1/2": 0.342, "7p1/2": 0.118, "8p1/2": 0.061, "9p1/2": 0.046, "5p3/2": 5.977, "6p3/2": 0.553, "7p3/2": 0.207, "8p3/2": 0.114, "9p3/2": 0.074},
    "5p1/2": {"5s1/2": 4.227, "6s1/2": 4.144, "7s1/2": 0.962, "8s1/2": 0.507, "9s1/2": 0.333, "10s1/2": 0.235, "4d3/2": 8.069, "5d3/2": 1.184, "6d3/2": 1.002, "7d3/2": 0.75,
              "8d3/2": 0.58, "9d3/2": 0.45},
    "5p3/2": {"5s1/2": 5.977, "6s1/2": 6.048, "7s1/2": 1.363, "8s1/2": 0.714, "9s1/2": 0.468, "10s1/2": 0.330, "4d3/2": 3.65, "5d3/2": 0.59, "6d3/2": 0.48, "7d3/2": 0.355,
              "8d3/2": 0.272, "9d3/2": 0.212, "4d5/2": 10.89, "5d5/2": 1.76, "6d5/2": 1.42, "7d5/2": 1.06, "8d5/2": 0.81, "9d5/2": 0.593}}
CORE = {"5s1/2": 9.1 - 0.26, "5p1/2": 9.1, "5p3/2": 9.1}           # the core with its correction by the valence electron
TAIL = {"5s1/2": (0.11, 0.0), "5p1/2": (12.6, 0.0), "5p3/2": (13.40, -3.15)}          # scalar and tensor
TENSOR = {"1/2": -1.0, "3/2": 0.8, "5/2": -0.2}                    # t(J_k) of J = 3/2
if config.ISOTOPE == 133:
    from .cesium_levels import CORE, DIPOLES, ENERGY_CM, TAIL      # noqa: F811

Alpha = namedtuple("Alpha", "S P12 P32 P32_tensor")                # alpha of 5S1/2, 5P1/2 and 5P3/2, and alpha_2 of 5P3/2 (a.u.)


def terms(level, wavelength_nm):
    """the scalar contribution (a.u.) of each level of the sum to the polarizability of level, 5s1/2, 5p1/2 or 5p3/2. A wavelength of infinity gives the static ones"""
    w, J2 = 1e7 / wavelength_nm / HARTREE_CM, {"1/2": 2, "3/2": 4}[level[-3:]]
    out = {}
    for name, d in DIPOLES[level].items():
        E = (ENERGY_CM[name] - ENERGY_CM[level]) / HARTREE_CM
        out[name] = 2 / (3 * J2) * E * d ** 2 / (E ** 2 - w ** 2)
    return out


def scalar_and_tensor(level, wavelength_nm):
    """alpha_0 and alpha_2 (a.u.) of a level, Eq. (1)"""
    q, grow = terms(level, wavelength_nm), 1 / (1 - (1e7 / wavelength_nm / TAIL_CM) ** 2)
    scalar = sum(q.values()) + CORE[level] + grow * TAIL[level][0]
    tensor = sum(v * TENSOR[name[-3:]] for name, v in q.items()) + grow * TAIL[level][1] if level == "5p3/2" else 0.0
    return scalar, tensor


def _three_j(J_k, J, m_k, q, m):
    """the square of the 3j symbol (J_k 1 J; -m_k q m)"""
    from sympy import Rational
    from sympy.physics.wigner import wigner_3j
    r = lambda x: Rational(int(round(2 * x)), 2)
    return float(wigner_3j(r(J_k), 1, r(J), r(-m_k), q, r(m)) ** 2) if abs(m_k) <= J_k else 0.0


@lru_cache(maxsize=None)
def circular(level, wavelength_nm):
    """{m_J: polarizability (a.u.)} of the sublevels of level in light with sigma+ polarization about the quantization axis. An atom that absorbs a photon first goes from m to m + 1 and one that emits
    first to m - 1, so that

        alpha(m) = sum_k |<k||D||v>|^2 [ (J_k 1 J; -(m+1) 1 m)^2 / (E_k - w) + (J_k 1 J; -(m-1) -1 m)^2 / (E_k + w) ],                                        (3)

    with the core and the tail as scalars. In sigma- light m and -m change places"""
    half = {"1/2": 0.5, "3/2": 1.5, "5/2": 2.5}
    w, J = 1e7 / wavelength_nm / HARTREE_CM, half[level[-3:]]
    out = {}
    for m in np.arange(-J, J + 1):
        out[float(m)] = CORE[level] + TAIL[level][0] / (1 - (1e7 / wavelength_nm / TAIL_CM) ** 2) + sum(
            d ** 2 * (_three_j(half[name[-3:]], J, m + 1, 1, m) / (E - w) + _three_j(half[name[-3:]], J, m - 1, -1, m) / (E + w))
            for name, d in DIPOLES[level].items() for E in [(ENERGY_CM[name] - ENERGY_CM[level]) / HARTREE_CM])
    return out


@lru_cache(maxsize=None)
def vector(level, wavelength_nm=None):
    """alpha_v (a.u.): in light of the degree of circular polarization A the light shift of a sublevel gains -A alpha_v (m_J / J) I / (2 eps0 c)"""
    q = circular(level, float(config.TRAP_WAVELENGTH_NM if wavelength_nm is None else wavelength_nm))
    return 0.5 * (q[max(q)] - q[min(q)])


# measured: <5P1/2||D||5S1/2> (e a_0), the squared ratio of the elements of the two D lines, the core with its correction by the valence electron and the vector part of this correction (a.u.) [A. J. Fallon, E. R. Moan, E. A. Larson
# and C. A. Sackett, Phys. Rev. A 105, L030802 (2022)], whose vector polarizability is twice alpha_v
MEASURED = dict(d1=4.234, ratio=1.99217, core=9.116 - 0.37, vector=-0.02)


def ground(wavelength_nm, d1=None, ratio=None, core=None, vector=0.0):
    """(alpha_0, alpha_v) of 5S1/2 (a.u.) at a wavelength (nm), with other elements of the D lines (MEASURED) where they are given. The parts of a level of J_k = 1/2 and 3/2 in alpha_v have opposite signs, so that it is the small
    difference of the two D lines and follows the ratio of their elements closely"""
    d, w = dict(DIPOLES["5s1/2"]), 1e7 / wavelength_nm / HARTREE_CM
    if d1:
        d["5p1/2"], d["5p3/2"] = d1, d1 * np.sqrt(ratio)
    E = {name: ENERGY_CM[name] / HARTREE_CM for name in d}
    scalar = sum(E[n] * v ** 2 / (E[n] ** 2 - w ** 2) for n, v in d.items()) / 3 + (CORE["5s1/2"] if core is None else core) + TAIL["5s1/2"][0] / (1 - (1e7 / wavelength_nm / TAIL_CM) ** 2)
    return scalar, vector + sum((-1.0 if n.endswith("1/2") else 0.5) * w * v ** 2 / (E[n] ** 2 - w ** 2) for n, v in d.items()) / 3


@lru_cache(maxsize=None)
def sum_over_states(wavelength_nm):
    """the polarizabilities (Alpha) at a wavelength (nm) from Eq. (1), static ones for a wavelength of infinity"""
    return Alpha(scalar_and_tensor("5s1/2", wavelength_nm)[0], scalar_and_tensor("5p1/2", wavelength_nm)[0], *scalar_and_tensor("5p3/2", wavelength_nm))


def at(wavelength_nm=None):
    """the polarizabilities (Alpha) at a wavelength (nm), by default that of the lattice"""
    wavelength_nm = config.TRAP_WAVELENGTH_NM if wavelength_nm is None else wavelength_nm
    if abs(wavelength_nm - 1064.0) < 1e-6:
        return Alpha(k.ALPHA_5S_1064, k.ALPHA_5P12_1064, k.ALPHA0_5P32_1064, k.ALPHA2_5P32_1064)
    return sum_over_states(float(wavelength_nm))


def scattering(wavelength_nm, depth_MHz):
    """the photons of a lattice of this wavelength that an atom at an antinode of depth U/h = depth_MHz scatters per second, and the part of the second term of Eq. (2), an upper
    limit of those that change the internal state"""
    w, (d1, d2) = 2 * np.pi * k.C / (wavelength_nm * 1e-9), (k.D1["dipole_Cm"] ** 2, k.D2["dipole_Cm"] ** 2)
    (g1, h1), (g2, h2) = [(1 / (w0 - w) + 1 / (w0 + w), 1 / (w0 - w) - 1 / (w0 + w)) for w0 in (2 * np.pi * k.D1["f_Hz"], 2 * np.pi * k.D2["f_Hz"])]
    same, change = (d1 * g1 + d2 * g2) / (d1 + d2), (d1 * h1 - 0.5 * d2 * h2) / (d1 + d2)
    # the rate of a level of the width Gamma and the frequency w0 is Gamma (w / w0)^3 times its share of the light shift over the detuning
    width = (d1 * k.D1["gamma_MHz"] / k.D1["f_Hz"] ** 3 + d2 * k.D2["gamma_MHz"] / k.D2["f_Hz"] ** 3) / (d1 + d2) * 2 * np.pi * 1e6 * (w / (2 * np.pi)) ** 3
    unit = 2 * np.pi * depth_MHz * 1e6 * width / same
    return unit * (same ** 2 + 2 * change ** 2), unit * 2 * change ** 2
