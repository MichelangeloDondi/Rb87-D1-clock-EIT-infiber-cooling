"""Tests of core/cloud.py: the radial quadrature, and an atom on the axis of the cloud against the atom of chapter 7."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core import cloud, d1, parameters as par, trap                    # noqa: E402
from core.checks import report, finish                                   # noqa: E402

for start in par.STARTS:
    r, w, left = cloud.radial_nodes(start)
    report("start %s: the radial weights are positive and sum to one, the population leaves out %.3f of the thermal distribution" % (start, left),
           np.all(w > 0) and abs(w.sum() - 1) < 1e-12 and 0 < left < 1)
r1, w1, b1 = cloud.radial_nodes("default", 6)
r2, w2, b2 = cloud.radial_nodes("default", 12)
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
finish()
