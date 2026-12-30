"""Tests of the initial state of core/d1.py (Model.start and CoherentModel.start, core.d1.start_weights): a distribution over the ground
sublevels gives a mixture of unit trace whose sublevel populations are the normalized weights, each with the thermal axial distribution;
the start in one sublevel is unchanged by the distribution that puts everything in it; and the evolution from a mixture, by the exact
exponential of the generator, is the mixture of the evolutions, so that a start adds no coherence between sublevels."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import json
import numpy as np
from scipy.linalg import expm
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from core import d1, places, structure, trap, motion as MO  # noqa: E402
from core.checks import report, finish  # noqa: E402

T_UK = 30.0
x = np.array(json.load(open(os.path.join(places.folder(ROOT, "07_f1_interference"), "results", "optimum.json"), encoding="utf-8"))["refinement"]["x"])
STARTS = {"|1,-1>": (1, -1), "equal over F = 1": {(1, m): 1.0 for m in (-1, 0, 1)}, "equal over F = 2": {(2, m): 1.0 for m in range(-2, 3)},
          "equal over the eight": {g: 1.0 for g in structure.STATES}, "unequal": {(1, -1): 0.7, (2, 1): 0.2, (2, -2): 0.1}}


def generator(transverse_G, N):
    """the model and the generator at the chapter 7 optimum, with N axial levels"""
    p = d1.FieldProblem(trap.depth_MHz(), blocks=(d1.CLOCK_F1_BLOCK, d1.SECOND_F1_BLOCK))
    p.transverse_G = transverse_G
    s = p.settings(x)
    return p.model, p.build(s, N)


def sublevels(model, L, rho):
    """the population of each ground sublevel and the axial distribution in each"""
    out = {}
    for g in structure.STATES:
        b, i = model.where[("ground", g)]
        r = rho if isinstance(L.n, int) else L.block(rho, b)
        out[g] = np.real(np.diag(r)[i * L.N:(i + 1) * L.N])
    return out


def matrix(L):
    """the generator as a dense matrix on the flat state, column by column"""
    size = L._zeros().size
    return np.array([np.ravel(L.apply(L._native(v))) for v in np.eye(size, dtype=complex)]).T


for label, transverse_G in (("block model, field along the axis", 0.0), ("coherent model, 10 mG across the axis", 0.01)):
    model, L = generator(transverse_G, 6)
    p0 = MO.thermal(model.motion, L.N, T_UK)
    default = model.start(L, T_UK)
    report("%s: the start in |1,-1> is unchanged by the distribution that puts everything there, whatever its weight" % label,
           np.array_equal(default, model.start(L, T_UK, (1, -1))) and np.array_equal(default, model.start(L, T_UK, {(1, -1): 2.5})))
    for name, state in STARTS.items():
        rho = model.start(L, T_UK, state)
        pops = sublevels(model, L, rho)
        w = d1.start_weights(state)
        worst = max(np.abs(pops[g] - w.get(g, 0.0) * p0).max() for g in structure.STATES)
        report("%s, start %s: unit trace, the sublevel populations are the normalized weights, each with the thermal axial distribution"
               % (label, name), abs(np.real(L.trace(rho)) - 1) < 1e-14 and worst < 1e-15 and np.allclose(rho, np.conj(rho).T),
               "trace - 1 = %.1e, largest deviation %.1e" % (np.real(L.trace(rho)) - 1, worst))
    # the evolution from a mixture against the mixture of the evolutions, by the exact exponential of the generator (N = 2)
    model, L = generator(transverse_G, 2)
    G = matrix(L)
    E = expm(100.0 * G)
    state = STARTS["unequal"]
    mixed = E @ np.ravel(model.start(L, T_UK, state))
    parts = sum(wt * (E @ np.ravel(model.start(L, T_UK, g))) for g, wt in d1.start_weights(state).items())
    report("%s: the evolution over 100 us from a mixture is the mixture of the evolutions from its sublevels (N = 2)" % label,
           np.abs(mixed - parts).max() < 1e-12, "largest difference %.1e" % np.abs(mixed - parts).max())
finish()
