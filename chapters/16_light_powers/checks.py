"""The checks of chapter 16, on the results that exist: the searches, the clouds of the design against the chapters before, the power of the tones at a low returned fraction,
the lattice at each power, and the pages and figures (core.chapter.refinement).

    python checks.py
"""
import os
import sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, HERE)
from core import chapter, trap                                # noqa: E402
from core.checks import report, finish                        # noqa: E402
import run                                                    # noqa: E402
import plots                                                  # noqa: E402

d = plots.load("light", "power", "cause", "tensor", "whole", "lowered")
for stage, key in (("light", "R"), ("power", "power_W")):
    for name, rows in d[stage]["clouds"].items():
        for r in rows:
            a, b = r["searched"], r["held"]
            if not a:                                          # no search holds at this power
                continue
            report("%s, %s = %g: the searched settings are no worse than those of the design within two standard errors" % (plots.NAMES[name], key, r[key]),
                   a["n_window"] - b["n_window"] < 2 * np.hypot(a["sem_window"], b["sem_window"]), "%.4f against %.4f" % (a["n_window"], b["n_window"]))
for name, rows in d["power"]["clouds"].items():
    report("%s: the depth and the axial frequency of every point are those of its power" % plots.NAMES[name], all(
        abs(r["depth_uK"] / trap.depth_uK(r["power_W"]) - 1) < 1e-9 and abs(r["axial_kHz"] / trap.axial_frequency_kHz(r["power_W"]) - 1) < 1e-9 for r in rows))
x = run.design("D2 tone")
for R in (0.5, run.CAUSE_R):
    y = x.copy()
    y[5] = np.log10(R)
    p = run.problem("D2 tone")
    s = p.settings(y)
    t = {q.name: q.rabi0_MHz for q in s.tones(p.model_at(s.B_G))[0]}
    report("R = %g: the F = 1 repumper carries the power of the probe over R and the F = 2 repumper that of the control times R" % R,
           abs(t["F = 1 repumper"] / (t["probe"] / np.sqrt(R)) - 1) < 1e-6 and abs(t["F = 2 repumper"] / (t["control"] * np.sqrt(R)) - 1) < 1e-6,
           "%.3f and %.3f MHz" % (t["F = 1 repumper"], t["F = 2 repumper"]))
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
