"""The checks of chapter 16, on the results that exist: the searches, the clouds of the design against the chapters before, the power of the tones at a low returned fraction,
the lattice at each power, and the pages and figures (core.chapter.refinement).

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

d = plots.load("light", "power", "cause", "tensor", "whole", "lowered", "returned")
far = lambda a, b: (a["n_window"] - b["n_window"]) / np.hypot(a["sem_window"], b["sem_window"])
rows = [(r["searched"], r["held"]) for stage in ("light", "power") for q in d[stage]["clouds"].values() for r in q if r["searched"]]
worst = max(far(a, b) for a, b in rows)
report("no settings optimized for a returned fraction or a power of the lattice cool worse than those of the design there, by two standard errors", worst < 2, "%d pairs, %.1f at most" % (len(rows), worst))
every = d["returned"]["rows"]
held = {(q["name"], q["R"]): q for q in every if q["held"]}
worst = max(far(q, held[q["name"], q["R"]]) for q in every if (q["name"], q["R"]) in held and not q["held"])
report("no light optimized with every setting free cools worse than that of R = 0.5 held there, by two standard errors", worst < 2, "%d pairs, %.1f at most" % (len(held), worst))
line = {name: [q["estimate"] for q in sorted((q for q in every if q["name"] == name and not q["held"]), key=lambda q: -q["R"])] for name in run.SEARCHED_ALIKE}
report("the estimate of optimized light never falls when less light returns", all(b > 0.99 * a for v in line.values() for a, b in zip(v, v[1:])), ", ".join("%s from %.4f to %.4f" % (n, v[0], v[-1]) for n, v in line.items()))
off = max(max(abs(r["depth_uK"] / trap.depth_uK(r["power_W"]) - 1), abs(r["axial_kHz"] / trap.axial_frequency_kHz(r["power_W"]) - 1)) for q in d["power"]["clouds"].values() for r in q)
report("the depth and the axial frequency of every point are those of its power", off < 1e-9, "%.0e" % off)
x, off = run.design("D2 tone"), []
for R in (0.5, run.CAUSE_R):
    y = x.copy()
    y[5] = np.log10(R)
    p = run.problem("D2 tone")
    s = p.settings(y)
    t = {q.name: q.rabi0_MHz for q in s.tones(p.model_at(s.B_G))[0]}
    off += [abs(t["F = 1 repumper"] / (t["probe"] / np.sqrt(R)) - 1), abs(t["F = 2 repumper"] / (t["control"] * np.sqrt(R)) - 1)]
report("the F = 1 repumper carries the power of the probe over R and the F = 2 repumper that of the control times R", max(off) < 1e-6, "%.0e" % max(off))
q = d["cause"]["rows"]
held = next(r["held"] for r in d["light"]["clouds"]["D2 tone"] if r["R"] == run.CAUSE_R)
report("the cloud with every tone as it is repeats that of the stage light", abs(q[0]["n_window"] - held["n_window"]) < 3 * np.hypot(q[0]["sem_window"], held["sem_window"]),
       "%.4f and %.4f" % (q[0]["n_window"], held["n_window"]))
t, w = d["tensor"], d["whole"]
report("the diagonal part alone of the tensor light shift lowers <n> of the deeper lattice", t["diagonal"]["n_window"] < t["full"]["n_window"] - 3 * np.hypot(t["full"]["sem_window"], t["diagonal"]["sem_window"]),
       "%.4f against %.4f at %g W" % (t["diagonal"]["n_window"], t["full"]["n_window"], t["power_W"]))
report("the search in the whole model does not raise <n>", w["cloud"]["n_window"] < t["full"]["n_window"] + 2 * np.hypot(w["cloud"]["sem_window"], t["full"]["sem_window"]),
       "%.4f from %.4f" % (w["cloud"]["n_window"], t["full"]["n_window"]))
rows = d["lowered"]["rows"]
gap = max(abs(share - r["stay"]) for r in rows for share in r["stay_after"].values())
report("the atoms that stay after the ramp of the lattice hardly depend on its duration, from 1 to 10 ms", gap < 0.02, "within %.3f of the captured atoms" % gap)
chapter.refinement(HERE, plots.page_content())
finish()
