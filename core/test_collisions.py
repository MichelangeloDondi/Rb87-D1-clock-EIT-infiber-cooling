"""Checks of core.collisions: the cross section against its limits, the energy and the momentum of a collision, and the density of a partner.

    python core/test_collisions.py"""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core import collisions as CO, constants as C, trap                  # noqa: E402
from core.checks import finish, report                                   # noqa: E402

a = CO.LENGTH_A0
eta, _, k = CO.phase_shifts(1.0)
report("at 1 uK the phase shift of the s wave is that of the scattering length", abs(np.tan(eta) / (-k * a) - 1) < 0.02, "%.4f against %.4f" % (np.tan(eta), -k * a))
eta0, eta2, k = CO.phase_shifts(300.0)
top = 8 * np.pi / k ** 2 * 6 * (C.A0 * 1e6) ** 2
report("the cross section stays below its limit by unitarity", all(s < 8 * np.pi * 6 / (2 * CO.MU_AU * E / CO.HARTREE_UK) * (C.A0 * 1e6) ** 2 for E, s in zip(CO.ENERGIES_UK, CO.table()[0])),
       "%.2e of %.2e um^2 at 300 uK" % (CO.cross_section_um2(300.0), top))
rng, worst = np.random.default_rng(1), 0.0
for _ in range(200):
    v, w = rng.standard_normal((2, 2))
    p, q, z = CO.deflect(v, w, 2 * rng.random() - 1, rng.random())
    worst = max(worst, np.abs(p + q - v - w).max(), abs(np.sum(p ** 2) + np.sum(q ** 2) + 2 * z ** 2 - np.sum(v ** 2) - np.sum(w ** 2)))
report("a collision keeps the momentum and the energy of the two atoms", worst < 1e-12, "%.0e" % worst)
q = CO.Partners(1, 100.0)
harmonic = 1 / (4 * np.pi * 100.0 / (trap.depth_uK() * trap.U01 ** 2 / trap.core_radius_um() ** 2))          # of a Gaussian of the same curvature, T / (2 U (u01 / a)^2 / 2) per axis
mean = np.sum(2 * np.pi * q.r * q.rho ** 2) * q.r[1]
report("the mean density of a partner is below that of a harmonic trap of the same curvature", 0.6 < mean / harmonic < 1.0, "%.2f of it" % (mean / harmonic))
report("twice the partners collide twice as often", abs(CO.Partners(2, 100.0).rate(0.014) / q.rate(0.014) - 2) < 1e-12)
finish()
