"""The checks of chapter 2: the spectrum of the lattice site that the model uses, and the checks that every chapter after chapter 1 runs
(core/chapter.py) on the optimum of each start, the map, the validation, the pages and the figures, with one recomputation of the optimum. One
line PASS or FAIL per check.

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
from core import chapter, optimize as O, motion as MO                # noqa: E402
from core.checks import report, finish                                # noqa: E402
import plots                                                           # noqa: E402

sb = O.load(plots.RESULTS, "sidebands.json")
lat = np.diff(MO.LATTICE.energies(plots.PROBLEM.N + 1)) / (2 * np.pi) * 1e3
stored = np.array(sb["lattice_kHz"])
report("the red sidebands of the results are those of the lattice site of core/motion.py (%d stored, %d now)" % (len(stored), len(lat)),
       len(stored) == len(lat) and np.abs(stored - lat).max() < 1e-9)
report("the red sideband decreases monotonically with n in the site", bool(np.all(np.diff(lat) < 0)))
report("the model keeps the %d converged bound levels of the site" % MO.LATTICE.bound, plots.PROBLEM.N == MO.LATTICE.bound)
chapter.manifold(HERE, plots.PROBLEM, plots.page_content())
finish()
