"""The checks of chapter 6: the incoherent treatment of the tones outside the coherent blocks, the field inside its range of search, the choice
between the two searches of the default start, and the checks that every chapter on the D1 manifold runs (core/chapter.py) on the optimum of
each start, the map, the validation, the pages and the figures, with one recomputation of the optimum.
One line PASS or FAIL per check.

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
    inside = sum(o["internal_10ms"][0]) + sum(o["internal_10ms"][1])        # the two coherent blocks, both of which cool
    report("start %s: after 10 ms at least 95 percent of the atoms are in the clock pair and the second pair" % start, inside > 0.95,
           "%.4f" % inside)
    report("start %s: the field lies within its range of search" % start, abs(s.B_G) < plots.PROBLEM.B_RANGE_G - 1e-6, "%+.3f G" % s.B_G)
o = O.load(plots.RESULTS, "optimum.json")
report("the default optimum is the better of the searches at the two signs of the field",
       all(q["n_10ms"] >= o["n_10ms"] for q in o["refinement"].get("other_searches", [])) and len(o["refinement"].get("other_searches", [])) > 0)
plots.PROBLEM.settings(np.array(o["refinement"]["x"]))
chapter.manifold(HERE, plots.PROBLEM, plots.page_content())
chapter.field(HERE)
finish()
