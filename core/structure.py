"""The sublevels of the D1 line of 87Rb, 5S1/2 and 5P1/2, as exact eigenstates of the hyperfine, Zeeman and trap Stark terms
diagonalized together.

Each level has J = 1/2 and I = 3/2. Its Hamiltonian is written in the eight-dimensional product basis |m_J> |m_I>,

    H = A I.J + mu_B B (g_J J_z + g_I I_z) + H_Stark,

with the magnetic field B along the quantization axis z, which is the fiber axis. The trap light shifts 5S1/2 by
H_Stark = -U (1 + eps), where U is the depth of the lattice at the atom and eps, below 10^-4, is the part that the hyperfine interaction
adds for each sublevel (core.ground_shift). It shifts 5P1/2 by +|alpha_5P| / alpha_5S U, the same for every sublevel. Both levels have
J = 1/2, so the electronic part of the polarizability has no tensor term, and the vector term vanishes for linear light (circular_field_G
gives its size for circular light). B along z and this Stark term conserve m = m_J + m_I, so each block of one m (at most two states) is
diagonalized exactly; nothing is expanded in B or U.

The excited level of the D2 line, 5P3/2, has J = 3/2: its Hamiltonian adds the electric-quadrupole term B_hfs of [Steck, Eq. 16] and the
tensor part of the light shift of the lattice, -(U / alpha_5S) alpha_2 (3 J_x^2 - J(J + 1)) / (J(2J - 1)) for light polarized along x across
the fiber. The tensor term couples m_J to m_J +- 2, so that its sixteen product states are diagonalized in the blocks that the Hamiltonian
leaves uncoupled, two blocks of one parity of m each. The switch tensor of its functions keeps this term in full ("full"), keeps only its
part diagonal in m_J ("diagonal"), or leaves it out ("off"); the line D1 has no such term.

Each eigenstate is named (F, m) after the field-free state it overlaps most, and that squared overlap is returned as its purity.
The dipole matrix elements between eigenstates follow from <J' m_J'| d_q |J m_J> = <J'||d||J> <J m_J; 1 q | J' m_J'> in the product basis
(Wigner-Eckart theorem, normalization of Steck), so a field component q = +1 (sigma+), 0 (pi) or -1 (sigma-) raises m by q.
Energies are in MHz, from the light-free hyperfine center of gravity of each level.
"""
import numpy as np
from scipy.optimize import brentq
from sympy import Rational
from sympy.physics.wigner import clebsch_gordan
import config
from . import constants as k, polarizability

J = Rational(1, 2)
I = Rational(int(2 * k.I_NUCLEAR), 2)
SHIFT = int(I - Rational(3, 2))                                                      # F less the label of a level: 0 for 87Rb and 1 for 85Rb
M_I = [I - j for j in range(int(2 * I) + 1)]
PRODUCT = [(mj, mi) for mj in (J, -J) for mi in M_I]                                 # |m_J> |m_I>
STATES = [(F, m) for F in (1, 2) for m in range(-F - SHIFT, F + SHIFT + 1)]          # the order of every array returned here, F as a label
N_STATES = len(STATES)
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
    V = np.array([[float(clebsch_gordan(J, I, Rational(F + SHIFT), mj, mi, Rational(m))) for F, m in STATES] for mj, mi in PRODUCT])
    return IJ, Jz, Iz, V


IJ, JZ, IZ, COUPLED = _angular()
UP, DOWN = float(I) / 2, -(float(I) + 1) / 2           # I.J on the upper and on the lower ground level, +3/4 and -5/4 for 87Rb
P2 = (IJ - DOWN * np.eye(N_STATES)) / (UP - DOWN)
P1 = (UP * np.eye(N_STATES) - IJ) / (UP - DOWN)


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


def hyperfine_polarizability(F, wavelength_nm=None):
    """eps_F: the scalar polarizability of the ground hyperfine level F over that of the center of gravity, less one (core.ground_shift)"""
    from . import ground_shift
    return ground_shift.scalar(F, config.TRAP_WAVELENGTH_NM if wavelength_nm is None else wavelength_nm)


def stark_operator(level, depth_MHz, circular=None):
    """H_Stark in the product basis, MHz, for the ground-state depth U = depth_MHz at the atom and the circular part of the lattice light, that of config.py if none is given"""
    if not depth_MHz:                                              # without the lattice light nothing depends on its polarization
        return np.zeros((N_STATES, N_STATES))
    A = config.LATTICE_CIRCULAR if circular is None else circular
    if level == "5S1/2":
        from . import ground_shift
        return -depth_MHz * ground_shift.operator(config.TRAP_WAVELENGTH_NM, A)
    alpha = polarizability.at()
    H = -alpha.P12 / alpha.S * depth_MHz * np.eye(N_STATES)
    return H - A * depth_MHz / alpha.S * polarizability.vector("5p1/2") * 2 * JZ if A else H


def hamiltonian(level, B_G, depth_MHz=0.0, circular=None):
    """the 8 x 8 Hamiltonian of 5S1/2 or 5P1/2 in the product basis, MHz"""
    p = k.LEVELS[level]
    return p["A_MHz"] * IJ + k.MU_B_MHZ_PER_G * B_G * (p["g_J"] * JZ + k.G_I * IZ) + stark_operator(level, depth_MHz, circular)


def eigenstates(level, B_G, depth_MHz=0.0, circular=None):
    """(energies in MHz, eigenvectors as columns in the product basis, purities), all in the order of STATES"""
    Hm = hamiltonian(level, B_G, depth_MHz, circular)
    off_block = np.abs(Hm[M_TOTAL[:, None] != M_TOTAL[None, :]])
    assert off_block.max(initial=0.0) < 1e-12, "a term mixes m: the block diagonalization no longer applies"
    w, v = np.zeros(N_STATES), np.zeros((N_STATES, N_STATES))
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


# the excited level of the D2 line, 5P3/2: J = 3/2, its sixteen product states, its sixteen field-free states |F' m'> and its operators
J2 = Rational(3, 2)
PRODUCT_D2 = [(mj, mi) for mj in (J2, J2 - 1, J2 - 2, J2 - 3) for mi in M_I]
STATES_D2 = [(F, m) for F in (0, 1, 2, 3) for m in range(-F - SHIFT, F + SHIFT + 1)]


def _angular_j(Jv, product, states):
    """I.J, J_z, J_x, I_z and the field-free |F m> (columns, in the order of states) in the product basis of a level of electronic angular
    momentum Jv"""
    n = len(product)
    IJ_, Jz, Jx, Iz = (np.zeros((n, n)) for _ in range(4))
    for a, (mj, mi) in enumerate(product):
        IJ_[a, a] = float(mj * mi)
        Jz[a, a], Iz[a, a] = float(mj), float(mi)
        for b, (mj2, mi2) in enumerate(product):
            for s in (1, -1):                                                        # (I+ J- + I- J+) / 2
                if mi2 == mi + s and mj2 == mj - s:
                    IJ_[b, a] += 0.5 * float((I * (I + 1) - mi * (mi + s)) ** 0.5 * (Jv * (Jv + 1) - mj * (mj - s)) ** 0.5)
            if mi2 == mi and abs(mj2 - mj) == 1:                                     # J_x = (J+ + J-) / 2
                Jx[b, a] = 0.5 * float((Jv * (Jv + 1) - mj * mj2) ** 0.5)
    V = np.array([[float(clebsch_gordan(Jv, I, Rational(F + SHIFT), mj, mi, Rational(m))) for F, m in states] for mj, mi in product])
    return IJ_, Jz, Jx, Iz, V


IJ_D2, JZ_D2, JX_D2, IZ_D2, COUPLED_D2 = _angular_j(J2, PRODUCT_D2, STATES_D2)


def tensor_operator(tensor="full", tilt=0.0):
    """(3 (J.e)^2 - J(J + 1)) / (J(2J - 1)) of 5P3/2 in its product basis quantized along the field, for the lattice light with the linear polarization e = x across the
    fiber: in full, its part diagonal in m_J, or zero. The field lies in the plane of e and the fiber, at the angle tilt (rad) from the fiber, so that
    e = cos(tilt) x' - sin(tilt) z' in the axes of the field (the rotation of core.d1.wigner_d1). Along the fiber the operator is that of J_x^2.
    Elliptical light with the circular part A = config.LATTICE_CIRCULAR has (J.e)^2 = c J_x^2 + (1 - c) J_y^2 with c = (1 + (1 - A^2)^(1/2)) / 2 along the fiber. Circular light has the diagonal part alone"""
    jj = float(J2 * (J2 + 1))
    norm = float(J2 * (2 * J2 - 1))
    n = len(PRODUCT_D2)
    if tensor == "full":
        Je = np.cos(tilt) * JX_D2 - np.sin(tilt) * JZ_D2 if tilt else JX_D2
        if config.LATTICE_CIRCULAR:
            c = 0.5 * (1 + np.sqrt(1 - config.LATTICE_CIRCULAR ** 2))
            return (3 * (c * Je @ Je + (1 - c) * (jj * np.eye(n) - JX_D2 @ JX_D2 - JZ_D2 @ JZ_D2)) - jj * np.eye(n)) / norm
        return (3 * Je @ Je - jj * np.eye(n)) / norm
    if tensor == "diagonal":
        return (1.5 * np.sin(tilt) ** 2 - 0.5) * (3 * JZ_D2 @ JZ_D2 - jj * np.eye(n)) / norm
    if tensor == "off":
        return np.zeros((n, n))
    raise ValueError("tensor is 'full', 'diagonal' or 'off', not %r" % (tensor,))


def hamiltonian_d2(B_G, depth_MHz=0.0, tensor="full", tilt=0.0):
    """the 16 x 16 Hamiltonian of 5P3/2 in its product basis, MHz: hyperfine (A and B), Zeeman, and the scalar and tensor light shifts of
    the lattice at the ground-state depth U = depth_MHz, in a field at the angle tilt from the fiber (tensor_operator)"""
    p = k.LEVELS["5P3/2"]
    Iv, Jv = float(I), float(J2)
    n = len(PRODUCT_D2)
    quad = (3 * IJ_D2 @ IJ_D2 + 1.5 * IJ_D2 - Iv * (Iv + 1) * Jv * (Jv + 1) * np.eye(n)) / (2 * Iv * (2 * Iv - 1) * Jv * (2 * Jv - 1))
    alpha = polarizability.at()
    stark = -depth_MHz / alpha.S * (alpha.P32 * np.eye(n) + alpha.P32_tensor * tensor_operator(tensor, tilt))
    if config.LATTICE_CIRCULAR:                                    # the vector part, along the fiber
        Jf = np.cos(tilt) * JZ_D2 + np.sin(tilt) * JX_D2 if tilt else JZ_D2
        stark = stark - config.LATTICE_CIRCULAR * depth_MHz / alpha.S * polarizability.vector("5p3/2") * Jf / Jv
    return p["A_MHz"] * IJ_D2 + p["B_MHz"] * quad + k.MU_B_MHZ_PER_G * B_G * (p["g_J"] * JZ_D2 + k.G_I * IZ_D2) + stark


def _blocks(H, tol=1e-12):
    """the index sets of the blocks that H leaves uncoupled (the connected components of its nonzero elements)"""
    n = len(H)
    seen, out = set(), []
    for start in range(n):
        if start in seen:
            continue
        stack, comp = [start], []
        seen.add(start)
        while stack:
            a = stack.pop()
            comp.append(a)
            for b in np.nonzero(np.abs(H[a]) > tol)[0]:
                if int(b) not in seen:
                    seen.add(int(b))
                    stack.append(int(b))
        out.append(sorted(comp))
    return out


def eigenstates_d2(B_G, depth_MHz=0.0, tensor="full", tilt=0.0):
    """(energies in MHz, eigenvectors as columns in the product basis, purities) of 5P3/2, in the order of STATES_D2. Each eigenstate is
    named by the assignment of eigenstates to field-free states that maximizes the sum of their squared overlaps; the tensor light shift
    and the field mix the sublevels of 5P3/2 at the depths and fields of the study, so that the purity is returned and not refused"""
    from scipy.optimize import linear_sum_assignment
    Hm = hamiltonian_d2(B_G, depth_MHz, tensor, tilt)
    n = len(Hm)
    w, v = np.zeros(n), np.zeros((n, n))
    col = 0
    for ix in _blocks(Hm):
        wb, vb = np.linalg.eigh(Hm[np.ix_(ix, ix)])
        for j in range(len(ix)):
            w[col] = wb[j]
            v[ix, col] = vb[:, j]
            col += 1
    overlap = (COUPLED_D2.T @ v) ** 2
    rows, cols = linear_sum_assignment(-overlap)
    order = np.empty(n, dtype=int)
    order[rows] = cols
    purity = overlap[np.arange(n), order]
    vec = v[:, order]
    sign = np.sign(np.sum(COUPLED_D2 * vec, axis=0))
    vec = vec * np.where(sign == 0, 1.0, sign)
    return w[order], vec, purity


def _dq_d2(q):
    """<m_J' m_I| d_q |m_J m_I> / <J||d||J'> between the excited product states of 5P3/2 (rows) and the ground ones (columns), with the
    Clebsch-Gordan coefficient <J m_J; 1 q | J' m_J'> of the J = 1/2 -> J' = 3/2 line"""
    M = np.zeros((len(PRODUCT_D2), len(PRODUCT)))
    for a, (mje, mie) in enumerate(PRODUCT_D2):
        for b, (mjg, mig) in enumerate(PRODUCT):
            if mie == mig:
                M[a, b] = float(clebsch_gordan(J, 1, J2, mjg, q, mje))
    return M


DQ_D2 = {q: _dq_d2(q) for q in (-1, 0, 1)}


def absorption_d2(B_G, depth_MHz=0.0, tensor="full", tilt=0.0):
    """{q: A_q}, A_q[e, g] = <e| d_q |g> between the eigenstates of 5P3/2 (16, the order of STATES_D2) and of 5S1/2 (8, the order of
    STATES), in units of <J||d||J'> sqrt((2J' + 1) / (2J + 1)): normalized as absorption, so that the decay rates of each excited eigenstate,
    Gamma sum_q |A_q[e, g]|^2, sum to Gamma over g. The Rabi frequency of a field E0 is then (d_eff E0 / hbar) |sum_q c_q A_q[e, g]| with
    d_eff = rabi_dipole_Cm("D2")"""
    _, vg, _ = eigenstates("5S1/2", B_G, depth_MHz)
    _, ve, _ = eigenstates_d2(B_G, depth_MHz, tensor, tilt)
    return {q: ve.T @ DQ_D2[q] @ vg for q in (-1, 0, 1)}


def rabi_dipole_Cm(line):
    """the dipole that multiplies the normalized factors A_q of absorption ("D1") or absorption_d2 ("D2") in a Rabi frequency: Steck's reduced
    element <J||er||J'> times sqrt((2J + 1) / (2J' + 1)), so that the decay rates sum to the natural linewidth of the line"""
    if line == "D1":
        return k.D1["dipole_Cm"]
    if line == "D2":
        return k.D2["dipole_Cm"] * np.sqrt(2.0 / 4.0)
    raise ValueError("the line is 'D1' or 'D2', not %r" % (line,))


def _dq(q):
    """<m_J' m_I| d_q |m_J m_I> / <J||d||J'> between excited (rows) and ground (columns) product states"""
    M = np.zeros((N_STATES, N_STATES))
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


def clock_field(depth_MHz=0.0, circular=None):
    """the field (G) at which the frequency of the clock pair |1,-1> - |2,+1> is stationary in B (its linear Zeeman shift vanishes)"""
    i1, i2 = STATES.index(CLOCK_PAIR[0]), STATES.index(CLOCK_PAIR[1])

    def slope(B, h=1e-4):
        f = lambda b: (lambda e: e[i2] - e[i1])(eigenstates("5S1/2", b, depth_MHz, circular)[0])
        return (f(B + h) - f(B - h)) / (2 * h)
    return brentq(slope, 0.05 if SHIFT else 1.0, 6.0, xtol=1e-12)          # 0.36 G for 85Rb and 3.23 G for 87Rb
