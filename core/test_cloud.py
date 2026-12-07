"""Tests of core/cloud.py: the radial quadrature, and an atom on the axis of the cloud against the atom of chapter 7."""
import os
import sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core import cloud, d1, parameters as par, trap                    # noqa: E402
from core.checks import report, finish                                   # noqa: E402

for start, (T_r, _) in par.STARTS.items():
    r, w, beyond = cloud.radial_nodes(T_r)
    report("start %s: the radial weights are positive and sum to one, the cut leaves out %.3f" % (start, beyond),
           np.all(w > 0) and abs(w.sum() - 1) < 1e-12 and 0 < beyond < 0.5)
r1, w1, b1 = cloud.radial_nodes(par.STARTS["default"][0], 6)
r2, w2, b2 = cloud.radial_nodes(par.STARTS["default"][0], 12)
report("the mean radius of the cloud converges in the number of nodes", abs(w1 @ r1 / (w2 @ r2) - 1) < 1e-3, "%.4f against %.4f um" % (w1 @ r1, w2 @ r2))

cp = cloud.CloudProblem(trap.depth_MHz())
axis = d1.FieldProblem(trap.depth_MHz(), blocks=(d1.CLOCK_F1_BLOCK, d1.SECOND_F1_BLOCK))
x = np.array([1.70, -1.15, 1.0, -8.0, -990.0, -0.301, 0.05])
site = cloud.Site(cp, 0.0)
report("an atom on the axis has the site, the Lamb-Dicke parameter and the depth of chapter 7",
       site.N == axis.N and abs(site.p - 1) < 1e-12 and abs(site.U_MHz - axis.U_MHz) < 1e-12)
La, Ls = axis.build(axis.settings(x), 6), site.build(cp.settings(x), 6)
ya = La.evolve_many(axis.initial(La, "default"), [5.0], per_decade=1, m=40, tol=1e-6)[0]
ys = Ls.evolve_many(site.initial(Ls, "default"), [5.0], per_decade=1, m=40, tol=1e-6)[0]
report("an atom on the axis evolves as the atom of chapter 7", np.max(np.abs(La.populations(ya) - Ls.populations(ys))) < 1e-12)
far = cloud.Site(cp, 15.0)
report("off the axis the site is shallower: fewer levels, a larger Lamb-Dicke parameter", far.N < site.N and far.eta > site.eta,
       "%d levels, eta %.3f at 15 um" % (far.N, far.eta))
# chapter 9: the average of generators
x0 = La.from_blocks([np.eye(n * La.N, dtype=complex) / (n * La.N * len(La.n)) for n in La.n])
L2 = cloud.averaged([La, La], [0.5, 0.5])
report("the average of a generator with itself is the generator", np.max(np.abs(L2.apply(x0) - La.apply(x0))) < 1e-12)
Lf = far.build(cp.settings(x), 6)
Lm = cloud.averaged([La, Lf], [0.3, 0.7])
report("the average of two generators acts as the weighted sum of their actions",
       np.max(np.abs(Lm.apply(x0) - 0.3 * La.apply(x0) - 0.7 * Lf.apply(x0))) < 1e-12)
for start, (T_r, _) in par.STARTS.items():
    orbits, w, beyond = cloud.orbit_nodes(T_r)
    report("start %s: the orbit weights sum to one, and so do the radii of each orbit; beyond the cut %.3f" % (start, beyond),
           abs(w.sum() - 1) < 1e-12 and all(abs(wr.sum() - 1) < 1e-12 for _, wr, _ in orbits))
finish()
