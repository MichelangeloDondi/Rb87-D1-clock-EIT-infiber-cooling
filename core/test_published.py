"""The independent master equations of core.published against the study: the stationary state of chapter 6 with ten axial levels. checks.py of chapter 1 compares that of
chapter 1 and the two published results."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core import constants as C, d1, manifold as MF, optimize as O, published, structure, trap
from core.checks import report, finish

N = 10
p = d1.FieldProblem(trap.depth_MHz())
s = p.settings(np.array(O.load(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "chapters", "06_second_dark_state", "results"), "optimum.json")["refinement"]["x"]))
model = p.model_at(s.B_G)
tones, probe, control = s.tones(model)
ratio = abs(C.ALPHA_5P12_1064 / C.ALPHA_5S_1064)
S, P = published.hyperfine(published.A_5S, published.GJ_5S, s.B_G, -trap.depth_MHz()), published.hyperfine(published.A_5P, published.GJ_5P, s.B_G, ratio * trap.depth_MHz())
worst = max(abs(P[e][0] - S[g][0] - model.S.transition_MHz(g, e)) for g in S for e in P)
report("the energies of the sixteen sublevels in the field and the lattice light agree within 1 kHz", worst < 1e-3, "largest difference %.2g kHz" % (1e3 * worst))
L = model.build(tones, probe, control, N)
rho = L.stationary(model.start(L, 30.0), model.S.gamma)
rho = rho[0] if isinstance(rho, tuple) else rho
here, there = MF.occupation(L, rho), MF.ground_populations(model, MF.internal_populations(L, rho))
n, populations = published.chapter6([(t.name, t.f_MHz, t.q, t.direction, t.rabi0_MHz) for t in tones], s.B_G, trap.depth_MHz(), ratio, trap.lamb_dicke(), N=N,
                                    apart_MHz=-trap.depth_MHz() * (structure.hyperfine_polarizability(2) - structure.hyperfine_polarizability(1)))
report("the stationary <n> of chapter 6 with ten axial levels agrees with the independent code within 0.1 percent", abs(n / here - 1) < 1e-3, "%.4e against %.4e" % (n, here))
gap = max(abs(populations[g] - there[g]) for g in there)
report("and every population of the ground sublevels within 0.001", gap < 1e-3, "largest difference %.1e" % gap)
finish()
