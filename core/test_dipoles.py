"""Tests of the dipole matrix elements of core/structure.py against an independent route. The module couples the electron and the nucleus in
the product basis |m_J> |m_I> and diagonalizes the hyperfine, Zeeman and Stark terms numerically. Without field and trap light, its
elements between the eigenstates must equal those of the Wigner-Eckart theorem in the hyperfine basis, with the reduced element of each
pair of hyperfine levels from a 6j symbol, sign included; the relative strengths of the four hyperfine lines of D1 must be the closed
values S_FF', and the decay rates out of every excited sublevel must sum to Gamma."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import numpy as np
from sympy import Rational, sqrt
from sympy.physics.wigner import clebsch_gordan, wigner_6j
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core import structure as S
from core.checks import report, finish

J, I = Rational(1, 2), Rational(3, 2)
A = S.absorption(0.0, 0.0)


def hyperfine(q, Fe, me, Fg, mg):
    """<F' m'| d_q |F m> / <J'||d||J> from the Wigner-Eckart theorem in the hyperfine basis, the electron coupled first"""
    reduced = (-1) ** int(J + I + Fg + 1) * sqrt((2 * Fg + 1) * (2 * J + 1)) * wigner_6j(J, Fe, I, Fg, J, 1)
    return float(clebsch_gordan(Rational(Fg), 1, Rational(Fe), mg, q, me) * reduced)


worst = max(abs(hyperfine(q, Fe, me, Fg, mg) - A[q][e, g]) for q in (-1, 0, 1) for e, (Fe, me) in enumerate(S.STATES)
            for g, (Fg, mg) in enumerate(S.STATES))
report("without field and trap light every dipole element equals that of the hyperfine basis, sign included", worst < 1e-12,
       "largest difference %.1e" % worst)

flipped = max(abs(-hyperfine(q, Fe, me, Fg, mg) - A[q][e, g]) for q in (-1, 0, 1) for e, (Fe, me) in enumerate(S.STATES)
              for g, (Fg, mg) in enumerate(S.STATES) if Fe == 1 and Fg == 2)
report("the test sees a sign: the elements of one hyperfine line with the opposite sign differ", flipped > 0.1, "%.2f" % flipped)

strengths = {(1, 1): 1 / 6, (1, 2): 5 / 6, (2, 1): 1 / 2, (2, 2): 1 / 2}           # S_FF' of the D1 line, summing to 1 over F'
for (Fg, Fe), exact in strengths.items():
    g = [k for k, (F, _) in enumerate(S.STATES) if F == Fg]
    e = [k for k, (F, _) in enumerate(S.STATES) if F == Fe]
    value = sum(float(A[q][a, b] ** 2) for q in (-1, 0, 1) for a in e for b in g) / len(g)
    report("the line F = %d to F' = %d has the relative strength %s" % (Fg, Fe, {1 / 6: "1/6", 5 / 6: "5/6", 1 / 2: "1/2"}[exact]),
           abs(value - exact) < 1e-12, "%.15f" % value)

for B in (0.0, 0.059, 30.0):
    A_B = S.absorption(B, 0.0)
    rates = [sum(float(np.sum(np.abs(A_B[q][e]) ** 2)) for q in (-1, 0, 1)) for e in range(len(S.STATES))]
    report("at %g G the decay rates out of every excited sublevel sum to Gamma" % B, max(abs(r - 1) for r in rates) < 1e-12,
           "largest deviation %.1e" % max(abs(r - 1) for r in rates))

finish()
