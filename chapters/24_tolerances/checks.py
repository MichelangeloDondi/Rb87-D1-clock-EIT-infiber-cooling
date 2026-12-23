"""The checks of chapter 24, on the results that exist: the knobs without errors against the tones of the designs, the clouds without errors against those of their chapters, the end of the
tuning against the designs, and the pages and figures (core.chapter.refinement).

    python checks.py
"""
import os
import sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, HERE)
from core import chapter, optimize as O          # noqa: E402
from core.checks import report, finish                        # noqa: E402
import plots                                                  # noqa: E402

d = plots.load("knobs", "tuning", "apparatus")
hertz, amplitude = plots.tone_check()
report("without errors the knobs return the tones of the clock design", hertz < 1.0 and amplitude < 1e-9, "%.1e Hz and %.0e of the amplitude" % (hertz, amplitude))
root = os.path.dirname(HERE)
tone = next(q for q in O.load(os.path.join(root, "13_second_drive", "results"), "final.json")["lines"]["D2"]["rows"] if q["name"] == "second tone on the EOM")
pair = O.load(os.path.join(root, "17_stretched_pair", "results"), "final.json")["pairs"]["D2 along"]["home"]
for name, b in (("D2 tone", tone), ("D2 stretched", pair)):
    q = d["knobs"]["clouds"][name]["base"]
    report("%s: the cloud without errors agrees with that of its chapter within three standard errors" % plots.NAMES[name],
           abs(q["n_window"] - b["n_window"]) < 3 * np.hypot(q["sem_window"], b["sem_window"]), "%.4f and %.4f" % (q["n_window"], b["n_window"]))
if "tuning" in d:
    for name, q in d["tuning"]["clouds"].items():
        b = d["knobs"]["clouds"][name]["base"]
        report("%s: the scans end within 40 percent of the design" % plots.NAMES[name], q["n"] < 1.4 * b["n_window"] + 3 * np.hypot(q["sem"], b["sem_window"]), "%.4f and %.4f" % (q["n"], b["n_window"]))
chapter.refinement(HERE, plots.page_content())
finish()
