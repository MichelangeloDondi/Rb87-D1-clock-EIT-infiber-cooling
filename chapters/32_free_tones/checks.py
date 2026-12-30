"""The checks of chapter 32, on the results that exist: the numerics of the clouds, the estimate against the clouds, the four tones of the modulators in two models, the gain of each freedom, the settings against
their bounds, and the pages and figures (core.chapter.refinement). core/test_free.py tests the estimate against the master equation of an atom at rest.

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
import run                                                    # noqa: E402
from core import chapter, free as F                           # noqa: E402
from core.checks import finish, report                        # noqa: E402
import plots                                                  # noqa: E402

d = plots.load(*plots.FILES)
rows = d["numerics"]["rows"]
for a, b in zip(rows[::2], rows[1::2]):
    s = np.hypot(a["sem_window"], b["sem_window"])
    report("%s: finer radii, levels and time steps leave <n> within three standard errors" % a["case"], abs(a["n_window"] - b["n_window"]) < 3 * s, "%.4f and %.4f, +- %.4f" % (a["n_window"], b["n_window"], s))
ratio = np.array([r["n_window"] / r["estimate"] for iso in d["clouds"].values() for c in iso.values() for r in c])
report("the moving clouds lie within a factor of two of the estimate", (np.abs(np.log(ratio)) < np.log(2)).all(), "ratios from %.2f to %.2f over %d clouds" % (ratio.min(), ratio.max(), len(ratio)))
q, four = d["freedoms"]["rows"], d["freedoms"]["lines"][-1]
s = np.hypot(q[0]["sem_window"], four["sem_window"])
report("four tones of the modulators give the same cloud in the model of chapter 13 and in that of free tones", abs(q[0]["n_window"] - four["n_window"]) < 3 * s, "%.4f and %.4f, +- %.4f" % (q[0]["n_window"], four["n_window"], s))
report("every freedom lowers the estimate or leaves it", all(b["n"] < 1.01 * a["n"] for a, b in zip(q, q[1:])), ", ".join("%.4f" % r["n"] for r in q))
better = {c: (row["n_window"], o[0]) for c, r in plots.cases(d).items() for row, o in [(plots.row(r), plots.modulators("87", *c))]}
report("free tones cool every pair of 87Rb further than the light of one laser, except for the stretched pair of the D1 line, whose light from one laser works in a tilted field", all((a < b) == (c != ("D1", "stretched")) for c, (a, b) in better.items()), ", ".join("%s %s %.4f against %.4f" % (*c, a, b) for c, (a, b) in better.items()))
outside = []
for iso in ("87",):
    for case, r in d["conditions"][iso].items():
        line, name = case.split(" ", 1)
        lower, upper = run.bounds(line, name)
        outside += [(case, i) for x in (q["x"] for q in r) for i in (0, 1, 2, 3) if not lower[i] < x[i] < upper[i]]
report("the settings of the pair lie inside their bounds", not outside, "%d searches" % sum(len(r) for r in d["conditions"]["87"].values()) if not outside else str(outside))
x, c = np.array(d["clouds"]["87"]["D1 stretched"][0]["x"]), F.Condition()
n = [F.estimate((F.stretched(), "D1", c, c.parts()[0], (x + v * (np.arange(len(x)) == k)).tolist())) for k, v in ((5, 0.0), (5, -2.0), (5, 2.0), (7, -2.0), (7, 2.0))]          # MHz, the detunings of the pump and of the repumper
report("the pump and the repumper of the stretched pair of the D1 line can leave their two-photon resonance", max(abs(v / n[0] - 1) for v in n[1:]) < 0.03, ", ".join("%.5f" % v for v in n))
chapter.refinement(HERE, plots.page_content())
finish()
