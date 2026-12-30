"""The checks of chapter 5: the incoherent treatment of the tones outside the coherent block, and the checks that every chapter on the D1
manifold runs (core/chapter.py) on the optimum of each start, the map, the validation, the pages and the figures, with one recomputation of
the optimum. One line PASS or FAIL per check.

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
from core import chapter, d1, optimize as O                     # noqa: E402
from core.checks import report, finish                          # noqa: E402
import plots                                                     # noqa: E402

for start in chapter.starts(plots.RESULTS):
    o = O.load(plots.RESULTS, O.filename("optimum", start))
    s = plots.PROBLEM.settings(np.array(o["refinement"]["x"]))
    tones, probe, control = s.tones(plots.PROBLEM.model)
    near = min(abs(r[-1]) for r in plots.PROBLEM.model.raman_detunings(tones, probe, control))
    report("start %s: no two tones treated incoherently are within %g MHz of a two-photon resonance" % (start, d1.SECULAR_MIN_MHZ),
           near >= d1.SECULAR_MIN_MHZ, "smallest two-photon detuning %.1f MHz" % near)
    inside = o["internal_10ms"][0]
    report("start %s: after 10 ms at least 95 percent of the atoms are in the clock pair" % start, sum(inside[:2]) > 0.95, "%.4f" % sum(inside[:2]))
chapter.manifold(HERE, plots.PROBLEM, plots.page_content())
finish()
