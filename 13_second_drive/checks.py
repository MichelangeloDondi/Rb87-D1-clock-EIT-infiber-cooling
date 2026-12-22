"""The checks of chapter 13, on the results that exist: the second tone against the pump laser, the lines of the two drives, and the pages and
figures (core.chapter.refinement). core/test_optics.py and core/test_ensemble.py test the comb of the two drives and the pump.

    python checks.py
"""
import os
import sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)
from core import chapter, optics as OP                        # noqa: E402
from core.checks import report, finish                        # noqa: E402
import run                                                    # noqa: E402
import plots                                                  # noqa: E402

d = plots.load("check", "final")
for line in run.LINES:
    r = plots.rows_of(d, line)
    tone = r["second tone on the EOM"]
    laser = r["pump laser"]
    report("%s line: the second tone cools as the laser within a quarter" % line, abs(tone["n_10ms"] / laser["n_10ms"] - 1) < 0.25,
           "%.4f against %.4f" % (tone["n_10ms"], laser["n_10ms"]))
    point = next(q for q in d["check"]["lines"][line] if q["x"] == tone["x"])
    report("%s line: the final cloud agrees with the point of the check within three standard errors" % line,
           abs(point["n_window"] - tone["n_window"]) < 3 * np.hypot(point["sem_window"], tone["sem_window"]), "%.4f and %.4f" % (tone["n_window"], point["n_window"]))
    p, x, s, model = plots.eom(d, line)
    tones, probe, control = s.tones(model)
    pump = [t for t in tones if t.name == "dark-state pump"]
    report("%s line: one forward sigma- line of the second drive is the pump, at its detuning from |1,0> -> |1',-1>" % line,
           len(pump) == 1 and pump[0].q == -1 and pump[0].direction == 1 and abs(pump[0].f_MHz - model.S.transition_MHz(*OP.PUMPED) - x[7]) < 1e-6)
    m = s.modulators(model)
    report("%s line: the pump lies at the control plus the frequency of the second drive" % line, abs(tones[control].f_MHz + m["second_tone_MHz"] - pump[0].f_MHz) < 1e-6)
    near = OP.raman_pairs(model, tones, probe, control)["near"]
    report("%s line: no near Raman pair of the further lines exceeds the limit of the model" % line, not near or near[0]["raman_ratio"] <= OP.RAMAN_MAX,
           "largest ratio %.2g" % (near[0]["raman_ratio"] if near else 0.0))
chapter.refinement(HERE, plots.page_content())
finish()
