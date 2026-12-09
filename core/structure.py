"""The sublevels of the D1 line of 87Rb, 5S1/2 and 5P1/2, as exact eigenstates of the hyperfine, Zeeman and trap Stark terms
diagonalized together.

Each level has J = 1/2 and I = 3/2. Its Hamiltonian is written in the eight-dimensional product basis |m_J> |m_I>,

    H = A I.J + mu_B B (g_J J_z + g_I I_z) + H_Stark,

with the magnetic field B along the quantization axis z, which is the fiber axis. The trap light shifts 5S1/2 by
H_Stark = -U (1 + eps_1 P_1 + eps_2 P_2), where U is the depth of the lattice at the atom, P_F the projector on F written through I.J,
and eps_F the hyperfine part of the polarizability (from the D1 and D2 lines, whose detunings from 1064 nm differ for F = 1 and F = 2 by the
hyperfine energy). It shifts 5P1/2 by +|alpha_5P| / alpha_5S U, the same for every sublevel. Both levels have J = 1/2, so the electronic
part of the polarizability has no tensor term; the tensor term that the hyperfine interaction admits for F >= 1 is neglected, and the vector
term vanishes for the linear polarization assumed here (circular_field_G gives its size for circular light). B along z and this Stark term
conserve m = m_J + m_I, so each block of one m (at most two states) is diagonalized exactly; nothing is expanded in B or U.

Each eigenstate is named (F, m) after the field-free state it overlaps most, and that squared overlap is returned as its purity.
The dipole matrix elements between eigenstates follow from <J' m_J'| d_q |J m_J> = <J'||d||J> <J m_J; 1 q | J' m_J'> in the product basis
(Wigner-Eckart theorem, normalization of Steck), so a field component q = +1 (sigma+), 0 (pi) or -1 (sigma-) raises m by q.
Energies are in MHz, from the light-free hyperfine center of gravity of each level.
"""
from functools import lru_cache
import numpy as np
from scipy.optimize import brentq
from sympy import Rational
from sympy.physics.wigner import clebsch_gordan
import config
from . import constants as k

J = Rational(1, 2)
I = Rational(3, 2)
PRODUCT = [(mj, mi) for mj in (J, -J) for mi in (I, I - 1, I - 2, I - 3)]          # |m_J> |m_I>
STATES = [(1, -1), (1, 0), (1, 1), (2, -2), (2, -1), (2, 0), (2, 1), (2, 2)]        # the order of every array returned here
M_TOTAL = np.array([float(mj + mi) for mj, mi in PRODUCT])
CLOCK_PAIR = ((1, -1), (2, 1))                                                       # the two ground states of the clock transition
PURITY_MIN = 0.9                                                                     # a name carried by less overlap is refused


def _angular():
    """I.J, J_z, I_z and the field-free |F m> (columns, in the order of STATES) in the product basis"""
    n = len(PRODUCT)
    IJ = np.zeros((n, n))
    for a, (mj, mi) in enumerate(PRODUCT):
        IJ[a, a] = float(mj * mi)
        for b, (mj2, mi2) in enumerate(PRODUCT):
            for s in (1, -1):                                                        # (I+ J- + I- J+) / 2
                if mi2 == mi + s and mj2 == mj - s:
                    IJ[b, a] += 0.5 * float((I * (I + 1) - mi * (mi + s)) ** 0.5 * (J * (J + 1) - mj * (mj - s)) ** 0.5)
    Jz = np.diag([float(mj) for mj, mi in PRODUCT])
    Iz = np.diag([float(mi) for mj, mi in PRODUCT])
    V = np.array([[float(clebsch_gordan(J, I, Rational(F), mj, mi, Rational(m))) for F, m in STATES] for mj, mi in PRODUCT])
    return IJ, Jz, Iz, V


IJ, JZ, IZ, COUPLED = _angular()
P2 = (IJ + 1.25 * np.eye(8)) / 2                     # I.J = +3/4 on F = 2 and -5/4 on F = 1
P1 = (0.75 * np.eye(8) - IJ) / 2


def _alpha_d_lines(wavelength_nm, offset_Hz=0.0):
    """the scalar polarizability (a.u.) of a ground level offset_Hz above the center of gravity, from the D1 and D2 lines alone, with the
    counter-rotating terms: alpha = sum_lines 2 omega_t d^2 / (3 hbar (omega_t^2 - omega^2)), d = <J||er||J'>"""
    w = 2 * np.pi * k.C / (wavelength_nm * 1e-9)
    s = 0.0
    for line in (k.D1, k.D2):
        wt = 2 * np.pi * (line["f_Hz"] - offset_Hz)
        s += 2 * wt * line["dipole_Cm"] ** 2 / (3 * k.HBAR * (wt ** 2 - w ** 2))
    return s / k.AU_POLARIZABILITY


def circular_field_G(depth_MHz, wavelength_nm=config.TRAP_WAVELENGTH_NM):
    """the magnetic field (G) along the beam that splits m_J = +-1/2 of 5S1/2 as trap light of depth U = depth_MHz does when it is circularly
    polarized, sigma+ about the beam. From the D1 and D2 lines with the counter-rotating terms, as _alpha_d_lines: the splitting
    E(+1/2) - E(-1/2) over the scalar shift is [(d2^2/6)(r2 - c2) - (d1^2/3)(r1 - c1)] / [(d1^2/6)(r1 + c1) + (d2^2/6)(r2 + c2)], with
    r = 1/(omega_t - omega) and c = 1/(omega_t + omega) for each line, and the field is that splitting over g_J mu_B. Light with a degree of
    circular polarization A gives A times this field; linear light, which the model assumes, gives none"""
    w = 2 * np.pi * k.C / (wavelength_nm * 1e-9)
    (S1, r1, c1), (S2, r2, c2) = [(line["dipole_Cm"] ** 2, 1 / (2 * np.pi * line["f_Hz"] - w), 1 / (2 * np.pi * line["f_Hz"] + w))
                                  for line in (k.D1, k.D2)]
    ratio = (S2 / 6 * (r2 - c2) - S1 / 3 * (r1 - c1)) / (S1 / 6 * (r1 + c1) + S2 / 6 * (r2 + c2))
    return -depth_MHz * ratio / (k.LEVELS["5S1/2"]["g_J"] * k.MU_B_MHZ_PER_G)


@lru_cache(maxsize=None)
def hyperfine_polarizability(F, wavelength_nm=config.TRAP_WAVELENGTH_NM):
    """eps_F: the polarizability of the ground hyperfine level F over that of the center of gravity, less one, relative to alpha(5S1/2).
    F = 2 lies 3/8 of the splitting above the center of gravity, F = 1 lies 5/8 below it"""
    offset = (3 / 8 if F == 2 else -5 / 8) * k.GROUND_HFS_MHZ * 1e6
    return (_alpha_d_lines(wavelength_nm, offset) - _alpha_d_lines(wavelength_nm)) / k.ALPHA_5S_1064


def stark_operator(level, depth_MHz):
    """H_Stark in the product basis, MHz, for the ground-state depth U = depth_MHz at the atom"""
    if level == "5S1/2":
        return -depth_MHz * (np.eye(8) + hyperfine_polarizability(1) * P1 + hyperfine_polarizability(2) * P2)
    return -k.ALPHA_5P12_1064 / k.ALPHA_5S_1064 * depth_MHz * np.eye(8)


def hamiltonian(level, B_G, depth_MHz=0.0):
    """the 8 x 8 Hamiltonian of 5S1/2 or 5P1/2 in the product basis, MHz"""
    p = k.LEVELS[level]
    return p["A_MHz"] * IJ + k.MU_B_MHZ_PER_G * B_G * (p["g_J"] * JZ + k.G_I * IZ) + stark_operator(level, depth_MHz)


def eigenstates(level, B_G, depth_MHz=0.0):
    """(energies in MHz, eigenvectors as columns in the product basis, purities), all in the order of STATES"""
    Hm = hamiltonian(level, B_G, depth_MHz)
    off_block = np.abs(Hm[M_TOTAL[:, None] != M_TOTAL[None, :]])
    assert off_block.max(initial=0.0) < 1e-12, "a term mixes m: the block diagonalization no longer applies"
    w, v = np.zeros(8), np.zeros((8, 8))
    for mt in np.unique(M_TOTAL):
        ix = np.where(M_TOTAL == mt)[0]
        wb, vb = np.linalg.eigh(Hm[np.ix_(ix, ix)])
        w[ix], v[np.ix_(ix, ix)] = wb, vb
    overlap = (COUPLED.T @ v) ** 2
    order = [int(np.argmax(overlap[c])) for c in range(len(STATES))]
    assert len(set(order)) == len(STATES), "two states carry one name"
    purity = np.array([overlap[c, order[c]] for c in range(len(STATES))])
    assert purity.min() >= PURITY_MIN, "an eigenstate is too mixed to carry its field-free name"
    vec = v[:, order]
    vec = vec * np.sign(np.sum(COUPLED * vec, axis=0))          # the sign that makes the overlap with the field-free state positive
    return w[order], vec, purity


def _dq(q):
    """<m_J' m_I| d_q |m_J m_I> / <J||d||J'> between excited (rows) and ground (columns) product states"""
    M = np.zeros((8, 8))
    for a, (mje, mie) in enumerate(PRODUCT):
        for b, (mjg, mig) in enumerate(PRODUCT):
            if mie == mig:
                M[a, b] = float(clebsch_gordan(J, 1, J, mjg, q, mje))
    return M


DQ = {q: _dq(q) for q in (-1, 0, 1)}


def absorption(B_G, depth_MHz=0.0):
    """{q: A_q}, A_q[e, g] = <e| d_q |g> / <J||d||J'> between the excited and ground eigenstates (indices in the order of STATES).
    A field E0 (sum_q c_q e_q) cos(omega t) drives g -> e with the Rabi frequency Omega = (d E0 / hbar) |sum_q c_q A_q[e, g]|, d = <J||er||J'>.
    The decay rate from e to g is Gamma sum_q |A_q[e, g]|^2, and these rates sum to Gamma over g"""
    _, vg, _ = eigenstates("5S1/2", B_G, depth_MHz)
    _, ve, _ = eigenstates("5P1/2", B_G, depth_MHz)
    return {q: ve.T @ DQ[q] @ vg for q in (-1, 0, 1)}


def clock_field(depth_MHz=0.0):
    """the field (G) at which the frequency of the clock pair |1,-1> - |2,+1> is stationary in B (its linear Zeeman shift vanishes)"""
    i1, i2 = STATES.index(CLOCK_PAIR[0]), STATES.index(CLOCK_PAIR[1])

    def slope(B, h=1e-4):
        f = lambda b: (lambda e: e[i2] - e[i1])(eigenstates("5S1/2", b, depth_MHz)[0])
        return (f(B + h) - f(B - h)) / (2 * h)
    return brentq(slope, 1.0, 6.0, xtol=1e-12)
