"""The checks of chapter 22, on the results that exist: the polarizabilities against published wavelengths, the lattices, the clouds at 1064 nm against the chapters before, and the pages and
figures (core.chapter.refinement). core/test_polarizability.py tests the sums over states.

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
from core import chapter, trap                                # noqa: E402
from core.checks import report, finish                        # noqa: E402
import run                                                    # noqa: E402
import plots                                                  # noqa: E402

d = plots.load("held")
rows = plots.equal_shifts()
report("the sum returns the published wavelengths of equal light shifts within 0.01 nm", all(abs(a - b) < 0.01 for _, a, b in rows), "%.3f nm at most" % max(abs(a - b) for _, a, b in rows))
report("every lattice of the same depth has the depth of the design", all(abs(r["depth_uK"] / trap.depth_uK() - 1) < 1e-3 for r in d["held"]["rows"] if r["same"] == "depth"))
report("two equal beams have the whole modulation, and a ratio of two loses 6 percent of it", abs(plots.modulation(1.0) - 1) < 1e-12 and abs(plots.modulation(0.5) - 0.9428) < 1e-3)
before, now = plots.before(), next(r for r in d["held"]["rows"] if r["wavelength_nm"] == run.STUDY_NM)["clouds"]
for name, q in now.items():
    b = before[name]
    report("%s: the cloud at 1064 nm agrees with that of its chapter within three standard errors" % plots.NAMES[name], abs(q["n_window"] - b["n_window"]) < 3 * np.hypot(q["sem_window"], b["sem_window"]),
           "%.4f and %.4f" % (q["n_window"], b["n_window"]))
chapter.refinement(HERE, plots.page_content())
finish()
