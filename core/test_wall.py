"""Tests of the wall of the core in core/trajectories.py (follow): an atom is lost on the wall when the middle or the end of a drift lies on
it or beyond, at the middle or at the end of the step, so that an atom that crosses the wall in the second half of a step is not counted
as trapped at the end of that step; an atom whose drifts stay inside is not lost. The local generators are replaced by one internal state on
one axial level without decay, so that the atoms make no jump and only the radial motion acts, in the force of V alone."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core import trajectories as TR                                                  # noqa: E402
from core.checks import report, finish                                               # noqa: E402


def still(step_us=1.0):
    """local generators of the nodes of core.trajectories.Sites with one internal state on one axial level and no decay"""
    sites = object.__new__(TR.Sites)
    sites.r_cut, sites.r_wall = TR.OB.cut_radius_um(), TR.wall_radius_um()
    sites.dr, sites.step = sites.r_cut / (TR.NODES - 1), step_us
    sites.radii = sites.dr * np.arange(int(np.floor(sites.r_wall / sites.dr + 1e-9)) + 1)
    sites.N, sites.n, sites.where = 1, [1], {("ground", (1, -1)): (0, 0)}
    sites.nodes = [dict(UT=[np.eye(1, dtype=complex)])] * len(sites.radii)
    sites.levels_of, sites.D, sites.level = np.ones(len(sites.radii), int), 1, np.zeros(1)
    return sites


sites = still()
R, v = sites.r_wall, 1.0                                      # um and um/us: a drift of 1 us moves an atom by 1 um
starts = [R - 0.75, R - 0.25, R - 2.75, R - 1.5]             # outward: wall in the second half of the first step, in its first half, in the
speeds = [v, v, v, -v]                                        # second half of the third step; and inward, away from the wall
pos = np.array([[r, 0.0] for r in starts])
vel = np.array([[u, 0.0] for u in speeds])
res = TR.follow(sites, pos, vel, np.zeros(len(starts), int), [1.0, 2.0, 3.0], [(0, 0, k) for k in range(len(starts))], recoil=False,
                force=None)
report("an atom that crosses the wall in the second half of a step is lost on it at the end of that step, not counted as trapped then",
       res["lost_us"][0] == 1.0 and res["cause"][0] == 1 and np.isnan(res["n"][0, 0]), "lost at %g us" % res["lost_us"][0])
report("an atom that crosses the wall in the first half of a step is lost on it at the middle of that step",
       res["lost_us"][1] == 0.5 and res["cause"][1] == 1, "lost at %g us" % res["lost_us"][1])
report("an atom that reaches the wall in its third step is trapped at the end of the first two and lost at the end of the third",
       np.all(np.isfinite(res["n"][:2, 2])) and res["lost_us"][2] == 3.0 and np.isnan(res["n"][2, 2]), "lost at %g us" % res["lost_us"][2])
report("an atom moving away from the wall is not lost", np.isinf(res["lost_us"][3]) and np.all(np.isfinite(res["n"][:, 3])),
       "radius %.3f um after 3 us" % res["R"][-1, 3])
finish()
