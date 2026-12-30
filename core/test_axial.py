"""Tests of the populations of the axial levels that core/trajectories.py records after 10 ms (follow, axial) and of their means over the
atoms of an orbit still trapped (_summary, P_n). The local generators are replaced by one fixed unitary on two internal states and three
axial levels, without decay, so that the atoms make no jump: the populations then follow from the starting level and the unitary alone.
They sum to one, they equal those of an independent propagation, their mean level is the <n> recorded at the same time, and the mean of
P_n over an orbit's atoms still trapped has the <n> of the orbit as its mean level, since the ratio estimator is linear in what it
averages."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core import trajectories as TR                                                  # noqa: E402
from core.checks import report, finish                                               # noqa: E402

N, S = 3, 2                                                   # axial levels, internal states of the block
rng = np.random.default_rng(5)
q, _ = np.linalg.qr(rng.normal(size=(N * S, N * S)) + 1j * rng.normal(size=(N * S, N * S)))


def mixing(step_us=1.0):
    """local generators: one block of S internal states on N axial levels, a fixed unitary U at every node, no decay"""
    sites = object.__new__(TR.Sites)
    sites.r_cut, sites.r_wall = TR.OB.cut_radius_um(), TR.wall_radius_um()
    sites.dr, sites.step = sites.r_cut / (TR.NODES - 1), step_us
    sites.radii = sites.dr * np.arange(int(np.floor(sites.r_wall / sites.dr + 1e-9)) + 1)
    sites.N, sites.n, sites.where = N, [S], {("ground", (1, -1)): (0, 0)}
    sites.nodes = [dict(UT=[q])] * len(sites.radii)
    sites.levels_of, sites.D, sites.level = np.full(len(sites.radii), N), N * S, np.tile(np.arange(N), S).astype(float)
    return sites


levels = np.array([0, 1, 2, 1])
pos = np.array([[2.0 + k, 0.0] for k in range(len(levels))])
res = TR.follow(mixing(), pos, np.zeros_like(pos), levels, [1.0, 2.0, 3.0], [(0, 0, k) for k in range(len(levels))], moving=False,
                recoil=False, force=None)
P = res["axial"]
psi = np.eye(N * S)[levels] @ q @ q @ q                       # three steps of 1 us, the state |internal 0, level> at the start
direct = (np.abs(psi) ** 2).reshape(len(levels), S, N).sum(axis=1)
report("the populations of the axial levels sum to one for every atom", np.allclose(P.sum(axis=1), 1.0, atol=1e-12),
       "largest defect %.1e" % np.abs(P.sum(axis=1) - 1).max())
report("they equal those of an independent propagation of the starting state", np.allclose(P, direct, atol=1e-12),
       "largest difference %.1e" % np.abs(P - direct).max())
report("their mean level is the <n> recorded at the same time", np.allclose(P @ np.arange(N), res["n"][-1], atol=1e-12))
report("the population of the axial ground level is the first of them", np.array_equal(res["P0"], P[:, 0]))

lost = P.copy()
lost[1] = np.nan                                              # an atom lost, as follow records it
n = lost @ np.arange(N)
atom, weights, counts = np.array([0, 0, 1, 1]), np.array([0.3, 0.7]), np.array([2, 2])
mean_P, _, _ = TR.stratified(lost.T, atom, weights, counts)
mean_n, _, _ = TR.stratified(n, atom, weights, counts)
report("over the atoms still trapped, the mean of the populations has the mean <n> as its mean level",
       abs(mean_P @ np.arange(N) - mean_n[0]) < 1e-12 and abs(mean_P.sum() - 1) < 1e-12,
       "%.12f against %.12f" % (mean_P @ np.arange(N), mean_n[0]))
finish()
