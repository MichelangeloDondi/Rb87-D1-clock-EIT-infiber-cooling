"""Tests of the random generators of the trajectories (core/trajectories.py) and of the saved batches of the validation: without streams one
generator per trajectory serves every draw, as the runs of the chapter use it; with streams each trajectory has one generator per purpose,
seeded with its seed followed by the index of the purpose, so that the draws of one purpose do not depend on how many the others make; a
saved batch is used again only for the same trajectories."""
import os
import sys
import tempfile
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core import trajectories as TR
from core.checks import report, finish

seeds = TR.seeds("default", [0, 1, 7], TR.VALIDATION_MODE)

plain = TR.generators(seeds)
report("without streams the four purposes share one generator per trajectory",
       len(plain) == len(TR.STREAMS) and all(plain[k][j] is plain[0][j] for k in range(len(TR.STREAMS)) for j in range(len(seeds))))
report("without streams a trajectory draws the numbers of its own seed", plain[0][1].random() == np.random.default_rng(seeds[1]).random())

split = TR.generators(seeds, streams=True)
first = [[g.random() for g in gens] for gens in split]
expected = [[np.random.default_rng(tuple(sd) + (k,)).random() for sd in seeds] for k in range(len(TR.STREAMS))]
report("with streams each purpose draws from the seed of the trajectory followed by the index of the purpose", first == expected)
report("with streams the purposes of one trajectory draw different numbers", len(set(row[0] for row in first)) == len(TR.STREAMS))

a, b = TR.generators(seeds, streams=True), TR.generators(seeds, streams=True)
for _ in range(17):                                           # one run draws more channels than the other, as a shorter step would
    a[1][0].random()
report("with streams the thresholds do not depend on the number of channels drawn",
       [a[0][0].random() for _ in range(5)] == [b[0][0].random() for _ in range(5)])

with tempfile.TemporaryDirectory() as tmp:
    path = os.path.join(tmp, "reference_0000.npz")
    idx = np.arange(5, 9)
    out = dict(n=np.array([0.1, np.nan, 0.3, 0.0]), photons=np.arange(4.0), cause=np.zeros(4, int), lost_us=np.full(4, np.nan))
    TR._save_batch(path, out, dict(count=4, wall=1.5), idx)
    back = TR._load_batch(path, idx)
    report("a saved batch of the validation is read back with its values and its cost",
           back is not None and np.array_equal(back[0]["n"], out["n"], equal_nan=True) and back[1] == dict(count=4, wall=1.5))
    report("a saved batch of other trajectories is not used", TR._load_batch(path, idx + 1) is None)
    report("an absent batch is computed", TR._load_batch(os.path.join(tmp, "absent.npz"), idx) is None)

finish()
