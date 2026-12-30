"""The checks of chapter 21, on the results that exist: the operator of the excited potential, the atoms on the axis, and the pages and figures (core.chapter.refinement).

    python checks.py
"""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, HERE)
from core import chapter, constants as C, d1, trap            # noqa: E402
from core.checks import report, finish                        # noqa: E402
import run                                                    # noqa: E402
import plots                                                  # noqa: E402

d, U = plots.load("rest", "scale"), trap.depth_MHz()
lift = lambda line, depth: d1.CoherentModel(d1.Structure(3.23, depth, 0.0, line, "full" if line == "D2" else "diagonal"), **plots.CLOCK).excited_lift()
report("on the D1 line every excited sublevel has the shift of the scalar polarizability of 5P1/2",
       np.allclose(lift("D1", U), (C.ALPHA_5P12_1064 / C.ALPHA_5S_1064 - 1) * U * np.eye(8), atol=1e-9))
W = lift("D2", U)
report("on the D2 line the operator is symmetric, and its mean is the shift of the scalar polarizability of 5P3/2",
       np.allclose(W, W.T, atol=1e-9) and abs(np.trace(W) / 16 - (C.ALPHA0_5P32_1064 / C.ALPHA_5S_1064 - 1) * U) < 1e-9)
report("the operator vanishes without the lattice", np.abs(lift("D2", 0.0)).max() < 1e-12)
on = {(r["name"], r["scale"]): r["n_10ms"] for r in d["scale"]["rows"] if r["levels"] == run.LEVELS}
rest = {(r["name"], r["scale"]): r["n_10ms"] for r in d["rest"]["rows"] if r["r_um"] == 0.0}
report("both stages give the same atoms on the axis", all(abs(on[k] / rest[k] - 1) < 1e-9 for k in rest))
chapter.refinement(HERE, plots.page_content())
finish()
