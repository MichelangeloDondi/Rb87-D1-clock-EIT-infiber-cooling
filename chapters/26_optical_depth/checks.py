"""The checks of chapter 26, on the results that exist: the balance of the photons, the march of the probe, and the pages and figures (core.chapter.refinement).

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
from core import chapter, optimize as O         # noqa: E402
from core.checks import report, finish                        # noqa: E402
import plots                                                  # noqa: E402
import run                                                    # noqa: E402

d = plots.load("photons", "transitions")
root = os.path.dirname(HERE)
q23 = O.load(os.path.join(root, "23_density", "results"), "probe.json")
names = list(d["photons"]["clouds"])
five = {n: (np.interp(5.0, plots.at_power(d, n, 1.0)["times_ms"], plots.at_power(d, n, 1.0)["photons"]), np.interp(5.0, q23["times_ms"], q23["clouds"][n][0]["photons"])) for n in names if n in q23["clouds"]}
report("the atoms of the clouds of chapter 23 scatter as many photons in 5 ms as there, within 10 percent", max(abs(a / b - 1) for a, b in five.values()) < 0.10,
       ", ".join("%.1f and %.1f" % q for q in five.values()))
share = [plots.at_power(d, n, 1.0)["lower"][-1] / plots.at_power(d, n, 1.0)["photons"][-1] for n in names]
report("between a fifth and four fifths of the photons end in F = 1", 0.2 < min(share) and max(share) < 0.8, ", ".join("%.2f" % x for x in share))
twice = [((lambda W: W[0][-1] + W[1][-1] / 2)(plots.taken(d, n)), plots.at_power(d, n, 2.0)["lower"][-1]) for n in names]
report("the photons at twice the power of the probe are those of Eq. (26.1), within 8 percent", max(abs(a / b - 1) for a, b in twice) < 0.08, ", ".join("%.1f and %.1f" % q for q in twice))
# an atom that takes photons at a constant rate: Beer's law
constant = dict(photons=dict(clouds={"D2 tone": [dict(power=f, times_ms=(k * run.TIMES_MS).tolist(), n=np.full(len(run.TIMES_MS), 1.0).tolist(), n_late=1.0, lower=(2.0 * run.TIMES_MS).tolist(),
                                                     photons=(4.0 * run.TIMES_MS).tolist()) for f, k in run.POWERS.items()]}))
atoms = plots.flux("D2 tone") / 2.0
end = plots.march(constant, "D2 tone", atoms, end_ms=2.0)[1][-1, -1]
report("the march returns Beer's law for an atom that takes photons at a constant rate", abs(end / np.exp(-1.0) - 1) < 0.01, "%.4f and %.4f" % (end, np.exp(-1.0)))
name = "D2 tone"
coarse, fine = plots.finer(d)
report("twice the slices and half the step change the last atoms by less than one percent", abs(fine / coarse - 1) < 0.01, "%.4f and %.4f" % (coarse, fine))
few = plots.march(d, name, 1e3)
report("without other atoms the last atom cools as the first", abs(few[2][-1, -1] / few[2][-1, 0] - 1) < 1e-3 and few[1][-1, -1] > 0.999)
chapter.refinement(HERE, plots.page_content())
finish()
