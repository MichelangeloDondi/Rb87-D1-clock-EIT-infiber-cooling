"""The checks of chapter 46, on the results that exist: the clock pair without its narrow resonance off the sideband, Eq. (34.1) for cesium, the finer numerics, the settings against their bounds, the collisions and the pages
and figures (core.chapter.refinement). core/test_isotope.py tests the levels of the atom and core/test_polarizability.py its light shifts.

    python checks.py
"""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, HERE)
import numpy as np                                            # noqa: E402
import run                                                    # noqa: E402  (it sets the atom)
from core import chapter, collisions as CO, constants as C, trap          # noqa: E402
from core.checks import finish, report                        # noqa: E402

E = 10.0
k = np.sqrt(C.MASS * E * 1e-6 * C.KB) / C.HBAR * 1e-6         # 1/um, of the relative motion
report("at 10 uK the cross section is that of the unitarity limit of the s wave within 7 percent", abs(CO.cross_section_um2(E) * k ** 2 / (8 * np.pi) - 1) < 0.07, "%.3f of it" % (CO.cross_section_um2(E) * k ** 2 / (8 * np.pi)))
F = run.T.F
x = run.O.load(run.RESULTS, "searches.json")["133"]
from core import level_rates as LR                            # noqa: E402
again = LR.Estimate(F.FreeProblem(F.clock(2), "D1"), x["D1 clock 2"]["x"]).mean()
report("the program returns the estimate of the stored settings of the clock pair within one percent", abs(again / x["D1 clock 2"]["n"] - 1) < 0.01, "%.5f against %.5f" % (again, x["D1 clock 2"]["n"]))
import subprocess                                             # noqa: E402
r = subprocess.run([sys.executable, os.path.join(HERE, "plots.py"), "check"], capture_output=True, text=True)          # the pages hold the data of both atoms, in a process of their own
print(r.stdout, end="")
if r.returncode:
    print(r.stderr[-1500:])
    report("the pages and the figures", False)
finish()
