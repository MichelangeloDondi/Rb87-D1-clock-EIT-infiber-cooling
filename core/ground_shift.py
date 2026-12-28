"""The light shift of the ground sublevels in the lattice, to the order that separates the two hyperfine levels.

The light shift of 5S1/2 is 10^4 times larger than the difference between its two hyperfine levels. This difference limits a memory (chapter 39). Three effects of the hyperfine interaction make it:

1. The two ground levels stand at different distances from the light.
2. So do the hyperfine levels of 5P1/2 and 5P3/2. The mean over the levels that a ground sublevel couples to depends on F and m.
3. The interaction mixes other s states into 5S1/2. This changes the dipole elements in proportion to the hyperfine energy of the level, alike for both D lines and for light of every frequency.

operator() sums the two D lines over all their sublevels, for elliptical light along the field, with the terms that rotate against the light:

    alpha_ab = sum_J <a| (d.e)^+ (H_J + h f_J - E_ab - h f)^-1 (d.e) + (d.e*)^+ (H_J + h f_J - E_ab + h f)^-1 (d.e*) |b> (1 + 2 c E_ab),        (1)

with H_J the hyperfine Hamiltonian of the excited level and E_ab the mean hyperfine energy of a and b. The core and the higher levels add a constant. The coefficient c of the third effect follows from the shift of
the clock transition in a static field, k_S = -1.240(4) x 10^-10 Hz/(V/m)^2 [M. S. Safronova, D. Jiang, and U. I. Safronova, Phys. Rev. A 82, 022510 (2010)]. At 1064 nm the first effect alone gives 81 percent of the
difference. core/test_storage.py compares the model with the fields at which circular light of 1063.8 nm leaves three transitions without a shift [Y. O. Dudin, R. Zhao, T. A. B. Kennedy, and A. Kuzmich, Phys. Rev. A
81, 041805 (2010)]."""
from functools import lru_cache

import numpy as np

import config
from . import constants as k, polarizability, structure

STATIC_HZ = {87: -1.240e-10, 85: -1.240e-10 * 3035.732439 / 6834.682611, 133: -2.271e-10}          # k_S in Hz/(V/m)^2. That of 85Rb follows the hyperfine splitting, and that of 133Cs was measured [E. Simon, P. Laurent,
                                                                   # and A. Clairon, Phys. Rev. A 57, 436 (1998)]
AU_HZ = k.AU_POLARIZABILITY / k.H                                  # one atomic unit of the polarizability over h, in Hz/(V/m)^2
VECTOR = True                                                      # False leaves out the part that changes its sign with the sense of the light (chapter 39, stage causes)


def _dipole(j, q):
    """<J' m'| d_q |1/2 m> over the reduced element of the line, (2 J' + 1) x 2, both in the order of falling m"""
    from sympy import Rational as R
    from sympy.physics.wigner import clebsch_gordan
    half, J = R(1, 2), R(int(2 * j), 2)
    return np.sqrt(2 / (2 * j + 1)) * np.array([[float(clebsch_gordan(half, 1, J, m, q, J - i)) for m in (half, -half)] for i in range(int(2 * j) + 1)])


@lru_cache(maxsize=None)
def _line(j):
    """the dipole operators {q}, the hyperfine Hamiltonian (MHz), the frequency (Hz) and the squared element (a.u. Hz) of the line to J' = j"""
    from .product_states import spin
    level, line = (k.LEVELS["5P1/2"], k.D1) if j == 0.5 else (k.LEVELS["5P3/2"], k.D2)
    i, one = k.I_NUCLEAR, np.eye(int(2 * k.I_NUCLEAR) + 1)
    IJ = np.real(sum(np.kron(a, b) for a, b in zip(spin(j), spin(i))))
    H = level["A_MHz"] * IJ
    if j == 1.5:
        H = H + level["B_MHz"] * (3 * IJ @ IJ + 1.5 * IJ - i * (i + 1) * j * (j + 1) * np.eye(len(IJ))) / (2 * i * (2 * i - 1) * j * (2 * j - 1))
    return {q: np.kron(_dipole(j, q), one) for q in (-1, 0, 1)}, H, line["f_Hz"], line["dipole_Cm"] ** 2 / k.H / k.AU_POLARIZABILITY


def _sum(f_Hz, circular, change):
    """Eq. (1) in the product basis of core.structure (a.u.), with c = change per MHz"""
    angle = 0.5 * np.arctan2(circular, np.sqrt(max(1.0 - circular ** 2, 0.0)))
    x, y = np.cos(angle), 1j * np.sin(angle)                       # the ellipse, with its long axis across the fiber
    e = {1: -(x - 1j * y) / np.sqrt(2), -1: (x + 1j * y) / np.sqrt(2)}          # d.e = sum of e_q d_q, sigma+ for circular = 1
    against = {q: -np.conj(e[-q]) for q in e}                      # the same for e*
    out, A = np.zeros((structure.N_STATES,) * 2, complex), k.LEVELS["5S1/2"]["A_MHz"]
    levels = ((structure.P1, structure.DOWN * A), (structure.P2, structure.UP * A))
    for j in (0.5, 1.5):
        d, H, f0, size = _line(j)
        one = np.eye(len(H))
        for P, E in levels:
            for Q, F in levels:
                mean = 0.5 * (E + F)
                for sign, field in ((-1, e), (1, against)):
                    D = sum(field[q] * d[q] for q in field)
                    out += size * (1 + 2 * change * mean) * P @ D.conj().T @ np.linalg.inv((H - mean * one) * 1e6 + (f0 + sign * f_Hz) * one) @ D @ Q
    return out


def _scalar(M, P):
    return float(np.real(np.trace(P @ M)) / np.trace(P))


@lru_cache(maxsize=None)
def change_of_elements():
    """c of Eq. (1), per MHz: half the relative change of the squared dipole elements over the hyperfine energy of the ground level, from k_S = -(alpha_2 - alpha_1) / 2h"""
    apart = lambda c: (lambda M: _scalar(M, structure.P2) - _scalar(M, structure.P1))(_sum(0.0, 0.0, c))
    return 1e-9 * (-2 * STATIC_HZ[config.ISOTOPE] / AU_HZ - apart(0.0)) / (apart(1e-9) - apart(0.0))


def _lines(f_Hz, energy_MHz=0.0):
    """the scalar polarizability of both D lines without hyperfine structure (a.u.), for a ground level at this energy"""
    return sum(size * float(np.trace(d[-1].T @ d[-1] + d[1].T @ d[1] + d[0].T @ d[0])) / (3 * structure.N_STATES) * (1 / (f0 - 1e6 * energy_MHz - f_Hz) + 1 / (f0 - 1e6 * energy_MHz + f_Hz)) for d, _, f0, size in map(_line, (0.5, 1.5)))


def effects(wavelength_nm):
    """how much larger the scalar polarizability of F = 2 is than that of F = 1, over that of 5S1/2: from the first effect alone, from the first two and from all three"""
    f, total, A = k.C / (float(wavelength_nm) * 1e-9), polarizability.at(wavelength_nm).S, k.LEVELS["5S1/2"]["A_MHz"]
    apart = lambda c: (lambda M: _scalar(M, structure.P2) - _scalar(M, structure.P1))(_sum(f, 0.0, c))
    return [q / total for q in (_lines(f, structure.UP * A) - _lines(f, structure.DOWN * A), apart(0.0), apart(change_of_elements()))]


@lru_cache(maxsize=None)
def operator(wavelength_nm, circular=0.0):
    """the polarizability of the ground sublevels over that of 5S1/2, in the product basis of core.structure: minus the light shift in units of the depth. The part that changes its sign with the sense of the light is taken over
    the scalar part of the two lines, as in core.structure.circular_field_G. A degree above 1 stands for circular light with a vector part larger by this factor. The couplings between sublevels of different m, 10^-5 of
    the depth, are left out: the field keeps these sublevels megahertz apart"""
    f, total, c, factor = k.C / (float(wavelength_nm) * 1e-9), polarizability.at(wavelength_nm).S, change_of_elements(), max(1.0, abs(circular))
    plus, minus = _sum(f, circular / factor, c), _sum(f, -circular / factor, c)
    M = np.real(0.5 * (plus + minus) + (total - _lines(f)) * np.eye(structure.N_STATES)) / total
    if VECTOR:
        M = M + factor * np.real(0.5 * (plus - minus)) / _lines(f)
    M = np.where(structure.M_TOTAL[:, None] == structure.M_TOTAL[None, :], M, 0.0)
    M.setflags(write=False)
    return M


def scalar(F, wavelength_nm):
    """the scalar part of the polarizability of the ground hyperfine level F over that of 5S1/2, less one"""
    return _scalar(operator(float(wavelength_nm)), structure.P2 if F == 2 else structure.P1) - 1
