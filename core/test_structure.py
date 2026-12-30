"""Tests of core/structure.py against independent routes: the Breit-Rabi formula, the sum rule of the decay rates, the closed-form dipole
factors, the known clock field, and the hyperfine part of the polarizability from the derivative of the two-line formula."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config  # noqa: E402
from core import structure as S, constants as k, trap
from core.checks import report, finish


def breit_rabi(level, F, m, B):
    """the energy of |F m> of a J = 1/2 level in the field B (Steck, Rubidium 87 D Line Data, Eq. 24), from the center of gravity"""
    p = k.LEVELS[level]
    I = k.I_NUCLEAR
    dE = p["A_MHz"] * (I + 0.5)
    x = (p["g_J"] - k.G_I) * k.MU_B_MHZ_PER_G * B / dE
    s = 1 if F == I + 0.5 else -1
    root = (1 - x) if m == -(I + 0.5) else np.sqrt(1 + 4 * m * x / (2 * I + 1) + x * x)
    return -dE / (2 * (2 * I + 1)) + k.G_I * k.MU_B_MHZ_PER_G * m * B + s * dE / 2 * root


worst = 0.0
for level in ("5S1/2", "5P1/2"):
    for B in (0.0, 0.5, 3.229, 20.0, 200.0):
        E, _, _ = S.eigenstates(level, B)
        worst = max(worst, max(abs(E[i] - breit_rabi(level, F, m, B)) for i, (F, m) in enumerate(S.STATES)))
report("diagonalization against the Breit-Rabi formula, both levels, 0 to 200 G", worst < 1e-9, "largest difference %.1e MHz" % worst)

U = trap.depth_MHz()
for B in (0.0, 3.229, 50.0):
    A = S.absorption(B, U)
    total = sum(np.abs(A[q]) ** 2 for q in (-1, 0, 1)).sum(axis=1)
    report("decay rates of every excited eigenstate sum to Gamma at %.3g G" % B, np.allclose(total, 1, atol=1e-12),
           "largest deviation %.1e" % np.abs(total - 1).max())

A = S.absorption(0.0)
e, g1, g2 = S.STATES.index((2, 0)), S.STATES.index((1, -1)), S.STATES.index((2, 1))
report("D1 dipole factors of the clock legs at zero field: 1/12 and 1/4", abs(A[1][e, g1] ** 2 - 1 / 12) < 1e-12 and abs(A[-1][e, g2] ** 2 - 0.25) < 1e-12,
       "|A|^2 = %.6f and %.6f" % (A[1][e, g1] ** 2, A[-1][e, g2] ** 2))

B0 = S.clock_field()
report("clock field of |1,-1> and |2,+1> without the trap: 3.2289 G", abs(B0 - 3.2289) < 1e-3, "%.5f G" % B0)

E, _, _ = S.eigenstates("5S1/2", 0.0, U)
E0, _, _ = S.eigenstates("5S1/2", 0.0, 0.0)
shift = E - E0
exp1, exp2 = -U * (1 + S.hyperfine_polarizability(1)), -U * (1 + S.hyperfine_polarizability(2))
ok = np.allclose(shift[:3], exp1, atol=1e-9) and np.allclose(shift[3:], exp2, atol=1e-9)
report("ground Stark shift at zero field is -U (1 + eps_F)", ok, "U = %.4f MHz, eps_2 - eps_1 = %.3e" % (U, S.hyperfine_polarizability(2) - S.hyperfine_polarizability(1)))
Ee, _, _ = S.eigenstates("5P1/2", 0.0, U)
Ee0, _, _ = S.eigenstates("5P1/2", 0.0, 0.0)
report("excited Stark shift is +|alpha_5P / alpha_5S| U", np.allclose(Ee - Ee0, -k.ALPHA_5P12_1064 / k.ALPHA_5S_1064 * U, atol=1e-9),
       "%.4f MHz" % (Ee - Ee0)[0])

# the scalar part of each ground hyperfine level, against the sum over the excited hyperfine levels F' with the relative strengths (2F' + 1) 2 {1/2 J' 1; F' F I}^2 of [Steck]
from core import ground_shift as G                                  # noqa: E402
from sympy import Rational as Q                                     # noqa: E402
from sympy.physics.wigner import clebsch_gordan as cg, wigner_6j    # noqa: E402
f = k.C / (config.TRAP_WAVELENGTH_NM * 1e-9)


def alpha_F(F):
    E, out = (S.UP if F == 2 else S.DOWN) * k.LEVELS["5S1/2"]["A_MHz"], 0.0
    for J, level, line in ((Q(1, 2), k.LEVELS["5P1/2"], k.D1), (Q(3, 2), k.LEVELS["5P3/2"], k.D2)):
        j = float(J)
        for x in range(int(abs(J - Q(3, 2))), int(J + Q(3, 2)) + 1):
            K = x * (x + 1) - 3.75 - j * (j + 1)
            e = level["A_MHz"] * K / 2 + (level["B_MHz"] * (1.5 * K * (K + 1) - 7.5 * j * (j + 1)) / (12 * j * (2 * j - 1)) if j == 1.5 else 0.0)
            strength = (2 * x + 1) * 2 * float(wigner_6j(Q(1, 2), J, 1, x, F, Q(3, 2))) ** 2
            f0 = line["f_Hz"] + 1e6 * (e - E)
            out += line["dipole_Cm"] ** 2 / (3 * k.H * k.AU_POLARIZABILITY) * strength * (1 / (f0 - f) + 1 / (f0 + f)) * (1 + 2 * G.change_of_elements() * E)
    return out


by_hand = (alpha_F(2) - alpha_F(1)) / k.ALPHA_5S_1064
exact = S.hyperfine_polarizability(2) - S.hyperfine_polarizability(1)
report("eps_2 - eps_1 against the sum over the excited hyperfine levels with the 6j symbols", abs(exact / by_hand - 1) < 1e-6, "%.5e against %.5e" % (exact, by_hand))

# the field equivalent to circular trap light, against the sum over the excited sublevels of the D1 and D2 lines with sympy
# Clebsch-Gordan coefficients: the shift of |1/2 m> in light of spherical component q is -sum |<J' m+q| d_q |1/2 m>|^2 r + |<J' m-q| d_-q
# |1/2 m>|^2 c, up to a common factor, and the shift of either m in linear (q = 0) light is the scalar shift -U
w = 2 * np.pi * f


def shift(m, q):
    total = 0.0
    for line, Jp in ((k.D1, Q(1, 2)), (k.D2, Q(3, 2))):
        wt = 2 * np.pi * line["f_Hz"]
        for qq, den in ((q, 1 / (wt - w)), (-q, 1 / (wt + w))):
            mp = m + qq
            if abs(mp) <= Jp:
                total -= line["dipole_Cm"] ** 2 * float(cg(Q(1, 2), 1, Jp, m, qq, mp)) ** 2 / (2 * Jp + 1) * den
    return total


split = -U * (shift(Q(1, 2), 1) - shift(-Q(1, 2), 1)) / shift(Q(1, 2), 0) / (k.LEVELS["5S1/2"]["g_J"] * k.MU_B_MHZ_PER_G)
report("field equivalent to circular trap light against the sum over excited sublevels", abs(S.circular_field_G(U) / split - 1) < 1e-9,
       "%.4f G against %.4f G, %.2f mG per percent of circular polarization" % (S.circular_field_G(U), split, 10 * S.circular_field_G(U)))

# the excited level of the D2 line, 5P3/2, against independent routes ----------------------------------------------------------------------
E, _, _ = S.eigenstates_d2(0.0, 0.0)
level = {F: np.mean([E[i] for i, (FF, m) in enumerate(S.STATES_D2) if FF == F]) for F in (0, 1, 2, 3)}
gaps = (level[3] - level[2], level[2] - level[1], level[1] - level[0])
pA, pB = k.LEVELS["5P3/2"]["A_MHz"], k.LEVELS["5P3/2"]["B_MHz"]
report("5P3/2 without field and light: the hyperfine intervals are the closed forms 3A + B, 2A - B and A - B",
       np.allclose(gaps, (3 * pA + pB, 2 * pA - pB, pA - pB), atol=1e-9), "%.4f, %.4f and %.4f MHz" % gaps)
report("and they agree with the measured intervals of [Steck], 266.650(9), 156.947(7) and 72.218(6) MHz, within 1.5 standard errors",
       all(abs(g - m) <= 1.5 * u for g, m, u in zip(gaps, (266.650, 156.947, 72.218), (0.009, 0.007, 0.006))),
       "differences %+.4f, %+.4f and %+.4f MHz" % tuple(g - m for g, m in zip(gaps, (266.650, 156.947, 72.218))))

p = k.LEVELS["5P3/2"]
lin = []
for B in (0.0, 10.0, 100.0, 1000.0):
    E, _, _ = S.eigenstates_d2(B, 0.0)
    lin.append(E[S.STATES_D2.index((3, 3))])
slope = k.MU_B_MHZ_PER_G * 1.5 * (p["g_J"] + k.G_I)
report("5P3/2: the stretched state |3', 3'> shifts linearly by mu_B (g_J + g_I) 3/2 B up to 1000 G",
       max(abs(e - lin[0] - slope * B) for e, B in zip(lin, (0.0, 10.0, 100.0, 1000.0))) < 1e-9,
       "largest deviation %.1e MHz" % max(abs(e - lin[0] - slope * B) for e, B in zip(lin, (0.0, 10.0, 100.0, 1000.0))))

A2 = S.absorption_d2(0.0, 0.0)
decay = sum(np.abs(A2[q]) ** 2 for q in (-1, 0, 1)).sum(axis=1)
absorb = sum(np.abs(A2[q]) ** 2 for q in (-1, 0, 1)).sum(axis=0)
report("D2: the decay rates of every excited eigenstate sum to Gamma, and every ground sublevel reaches the excited level with the weight "
       "(2J' + 1) / (2J + 1) = 2", np.allclose(decay, 1, atol=1e-12) and np.allclose(absorb, 2, atol=1e-12),
       "largest deviations %.1e and %.1e" % (np.abs(decay - 1).max(), np.abs(absorb - 2).max()))
S_FF = {(1, 0): 1 / 6, (1, 1): 5 / 12, (1, 2): 5 / 12, (2, 1): 1 / 20, (2, 2): 1 / 4, (2, 3): 7 / 10}
worst = 0.0
for (F, Fp), want in S_FF.items():
    for g, (FF, m) in enumerate(S.STATES):
        if FF != F:
            continue
        got = sum(np.abs(A2[q][e, g]) ** 2 for q in (-1, 0, 1) for e, (FFp, mp) in enumerate(S.STATES_D2) if FFp == Fp) / 2
        worst = max(worst, abs(got - want))
report("D2: the relative hyperfine line strengths S_FF' of [Steck], 1/6, 5/12, 5/12 from F = 1 and 1/20, 1/4, 7/10 from F = 2, from every "
       "sublevel", worst < 1e-12, "largest difference %.1e" % worst)
report("D2: the dipole of the Rabi frequencies, <J||er||J'> (2/4)^(1/2), is within 0.2 percent of that of D1",
       abs(S.rabi_dipole_Cm("D2") / S.rabi_dipole_Cm("D1") - 1) < 2e-3, "%.4e against %.4e C m" % (S.rabi_dipole_Cm("D2"), S.rabi_dipole_Cm("D1")))

saved = dict(k.LEVELS["5P3/2"])
k.LEVELS["5P3/2"].update(A_MHz=0.0, B_MHz=0.0)
E, _, _ = S.eigenstates_d2(0.0, U)
k.LEVELS["5P3/2"].update(saved)
want = -U / k.ALPHA_5S_1064 * (k.ALPHA0_5P32_1064 + np.array([-1.0, 1.0]) * k.ALPHA2_5P32_1064)
lo, hi = np.sort(E)[:8], np.sort(E)[8:]
report("5P3/2 without hyperfine structure: the light shifts are -(U / alpha_5S)(alpha_0 +- alpha_2), eight sublevels each",
       np.allclose(lo, min(want), atol=1e-9) and np.allclose(hi, max(want), atol=1e-9), "%.4f and %.4f MHz" % tuple(sorted(want)))

E0, _, _ = S.eigenstates_d2(0.0, 0.0)
mean_shift = {t: np.mean(S.eigenstates_d2(0.0, U, t)[0] - E0) for t in ("full", "diagonal", "off")}
report("5P3/2: the tensor term is traceless, so the mean light shift is -(alpha_0 / alpha_5S) U with the tensor in full, diagonal or off",
       all(abs(v + k.ALPHA0_5P32_1064 / k.ALPHA_5S_1064 * U) < 1e-9 for v in mean_shift.values()),
       ", ".join("%s %.4f MHz" % kv for kv in mean_shift.items()))

Jy2 = float(S.J2 * (S.J2 + 1)) * np.eye(16) - S.JX_D2 @ S.JX_D2 - S.JZ_D2 @ S.JZ_D2
Ty = (3 * Jy2 - float(S.J2 * (S.J2 + 1)) * np.eye(16)) / float(S.J2 * (2 * S.J2 - 1))
H_x = S.hamiltonian_d2(3.0, U)
H_y = H_x - (-U / k.ALPHA_5S_1064 * k.ALPHA2_5P32_1064) * (S.tensor_operator("full") - Ty)
report("5P3/2: the lattice polarized along y in place of x leaves the spectrum in a field along z unchanged",
       np.allclose(np.linalg.eigvalsh(H_x), np.linalg.eigvalsh(H_y), atol=1e-9),
       "largest difference %.1e MHz" % np.abs(np.linalg.eigvalsh(H_x) - np.linalg.eigvalsh(H_y)).max())

M_D2 = np.array([float(mj + mi) for mj, mi in S.PRODUCT_D2])
blocks_off = S._blocks(S.hamiltonian_d2(3.0, U, "off"))
blocks_full = S._blocks(S.hamiltonian_d2(3.0, U, "full"))
report("5P3/2: without the tensor term each block has one m, and with it the blocks are the two parities of m",
       all(len(set(M_D2[b])) == 1 for b in blocks_off) and len(blocks_full) == 2
       and all(len(set(M_D2[b] % 2)) == 1 for b in blocks_full), "%d and %d blocks" % (len(blocks_off), len(blocks_full)))
finish()
