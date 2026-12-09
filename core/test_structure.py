"""Tests of core/structure.py against independent routes: the Breit-Rabi formula, the sum rule of the decay rates, the closed-form dipole
factors, the known clock field, and the hyperfine part of the polarizability from the derivative of the two-line formula."""
import os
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

# the hyperfine part of the polarizability from the derivative of omega_t / (omega_t^2 - omega^2) with respect to omega_t
w = 2 * np.pi * k.C / (config.TRAP_WAVELENGTH_NM * 1e-9)
num, den = 0.0, 0.0
for line in (k.D1, k.D2):
    wt = 2 * np.pi * line["f_Hz"]
    weight = line["dipole_Cm"] ** 2 * wt / (wt ** 2 - w ** 2)
    num += weight * (wt ** 2 + w ** 2) / (wt * (wt ** 2 - w ** 2))
    den += weight
alpha_lines = 2 * den / (3 * k.HBAR) / k.AU_POLARIZABILITY
estimate = 2 * np.pi * k.GROUND_HFS_MHZ * 1e6 * num / den * alpha_lines / k.ALPHA_5S_1064
exact = S.hyperfine_polarizability(2) - S.hyperfine_polarizability(1)
report("eps_2 - eps_1 against the first-order expansion in the hyperfine splitting", abs(exact / estimate - 1) < 0.01,
       "%.4e against %.4e" % (exact, estimate))

# the field equivalent to circular trap light, against the sum over the excited sublevels of the D1 and D2 lines with sympy
# Clebsch-Gordan coefficients: the shift of |1/2 m> in light of spherical component q is -sum |<J' m+q| d_q |1/2 m>|^2 r + |<J' m-q| d_-q
# |1/2 m>|^2 c, up to a common factor, and the shift of either m in linear (q = 0) light is the scalar shift -U
from sympy import Rational as Q                                     # noqa: E402
from sympy.physics.wigner import clebsch_gordan as cg               # noqa: E402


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
finish()
