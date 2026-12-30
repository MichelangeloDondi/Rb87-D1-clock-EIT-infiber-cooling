"""The checks of chapter 18, on the results that exist: the searches, the clouds at 200/30 uK against the chapters before, two drive tones with a second one of no amplitude
against one, and the pages and figures (core.chapter.refinement).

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
from core import beat, chapter, optimize as O                 # noqa: E402
from core.checks import report, finish                        # noqa: E402
import run                                                    # noqa: E402
import plots                                                  # noqa: E402

d = plots.load("starts", "tones")
near = lambda a, b, k=3.0: abs(a["n_window"] - b["n_window"]) < k * np.hypot(a["sem_window"], b["sem_window"])
for name, rows in d["starts"]["clouds"].items():
    for r in rows:
        a, b = r["searched"], r["held"]
        report("%s from %s: the settings kept are the better ones of the design and of the search" % (plots.NAMES[name], r["start"]),
               r["best"]["n_window"] == min(a["n_window"], b["n_window"]), "%.4f, of %.4f and %.4f" % (r["best"]["n_window"], b["n_window"], a["n_window"]))
rows = O.load(os.path.join(run.ROOT, "13_second_drive", "results"), "final.json")["lines"]["D2"]["rows"]
before = {"D2 tone": next(r for r in rows if r["name"] == "second tone on the EOM")}
pairs = O.load(os.path.join(run.ROOT, "17_stretched_pair", "results"), "final.json")["pairs"]
before.update({"D1 stretched": pairs["along"]["home"], "D2 stretched": pairs["D2 along"]["home"]})
for name, q in before.items():
    if name in d["starts"]["clouds"]:
        a = next(r for r in d["starts"]["clouds"][name] if r["start"] == "default")["held"]
        report("%s: the cloud at 200/30 uK agrees with that of its chapter within three standard errors" % plots.NAMES[name], near(a, q), "%.4f and %.4f" % (a["n_window"], q["n_window"]))
x = run.design("D1 stretched")
p = run.problem("D1 stretched", True)
two = beat.TwoDrives(p, 6, 1)
s, t = p.settings(x), two.settings(np.append(x, 0.0))
report("a second drive tone of no amplitude leaves the tones of the settings", all(abs(a.rabi0_MHz / b.rabi0_MHz - 1) < 1e-9 for a, b in zip(s.fixed, t.fixed)))
if "tones" in d:
    for name, rows in d["tones"]["clouds"].items():
        for r in rows:
            report("%s from %s: the paired difference is that of the two clouds" % (plots.NAMES[name], r["start"]),
                   abs(r["difference"] - (r["two"]["n_window"] - r["one"]["n_window"])) < 0.2 * r["one"]["n_window"], "%+.4f and %+.4f" % (r["difference"], r["two"]["n_window"] - r["one"]["n_window"]))
chapter.refinement(HERE, plots.page_content())
finish()
