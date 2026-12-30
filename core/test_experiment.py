"""Test of the steps of experiment.py that core/experiment.py adds to the shared models: the noise of the lattice phase adds the stated number of quanta per second, during the cooling and between the cooling and the sweep, the draws from
the state of an atom follow its populations, and the analysis of ideal counts gives the ratio of the excited atoms to those in the ground level at the end of the cooling. core/test_programs.py runs the whole program."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from types import SimpleNamespace                                       # noqa: E402
import numpy as np                                                      # noqa: E402
from core import experiment as X                                        # noqa: E402
from core.checks import report, finish                                  # noqa: E402

atoms, levels, dt, rate = 6000, 12, 0.5, 400.0
psi = np.zeros((atoms, 2 * levels), complex)
psi[:, 0], psi[:, levels + 1] = np.sqrt(0.5), np.sqrt(0.5)              # two sublevels, one in n = 0 and one in n = 1
noise, sites = X.Heating((1, 2), rate), SimpleNamespace(N=levels)
for _ in range(600):
    noise.step(sites, psi, None, None, None, None, dt, None)
n = float(np.mean((np.abs(psi) ** 2).reshape(atoms, 2, levels).sum(axis=1) @ np.arange(levels)))
want = 0.5 + 1e-6 * rate * 600 * dt
report("the noise of the lattice phase adds the stated quanta per second within five percent", abs((n - 0.5) / (want - 0.5) - 1) < 0.05 and abs(np.linalg.norm(psi[0]) - 1) < 1e-10, "%.4f against %.4f" % (n, want))

rng = np.random.default_rng(3)
m = X.heated(np.zeros(40000, int), 10.0, 28.0, rng)
report("the levels after a wait hold the same heating within five percent", abs(m.mean() / 0.28 - 1) < 0.05, "%.4f against 0.28" % m.mean())

pop = np.zeros((20000, len(X.STATES), X.LEVELS))
pop[:, 1, 0], pop[:, 4, 3] = 0.7, 0.3
g, k = X.drawn(pop, np.ones(len(pop), bool), (1, 2, 3))
report("the draws follow the populations within three percent", abs(np.mean(g == 4) / 0.3 - 1) < 0.03 and bool(np.all(k[g == 4] == 3)) and bool(np.all(k[g == 1] == 0)), "%.4f against 0.3" % np.mean(g == 4))

odds, grow, far, moved = 0.03, 0.28, 0.01, 0.25                         # a thermal cloud whose <n> grows by grow in WAIT_MS, of which the sweep moves the share moved of every atom that has the sideband, with far of the atoms in F = 2
late = 1e-3 * (X.COLLECT_US + 0.5 * X.SWEEP_US)


def ideal(t):
    n = odds + grow * t / X.WAIT_MS
    excited = n / (1 + n)
    return [far + (1 - far) * moved * v for v in (excited, 1.0)] + [far]


got = X.reading(ideal(late), ideal(late + X.WAIT_MS))
report("the analysis of ideal counts of a thermal cloud gives <n> at the end of the cooling", abs(got - odds) < 1e-12, "%.6f against %.6f" % (got, odds))

rng, many, size, apart, wide = np.random.default_rng(9), 60, 96, 0.01, 0.02          # runs that differ by apart from each other, as by their field, whose atoms scatter by wide
means = 0.05 + apart * rng.standard_normal(many)
runs = [dict(n=(m + wide * rng.standard_normal(size)).tolist(), ground=[0.95] * size, trapped=[True] * size, n_t=np.full((len(X.TIMES_US), size), m).tolist(), atom=list(range(size)), addressed=[1.0, 0.05], home=1.0, after=0.05) for m in means]
counts = lambda share: dict(up=[share] * (X.DRAWN * size), before=[0] * (X.DRAWN * size))
pairs = [(counts(0.01 + 0.1 * m), counts(0.25)) for m in means]
r = X.summary(runs, [k % 2 for k in range(many)], pairs, pairs)
want = float(np.hypot(np.std(means, ddof=1), wide / np.sqrt(size)) / np.sqrt(many))
report("the error of <n> holds the differences between the runs, within a fifth", abs(r["sem"] / want - 1) < 0.2, "%.5f against %.5f, and %.5f from single atoms" % (r["sem"], want, np.hypot(apart, wide) / np.sqrt(many * size)))
finish()
