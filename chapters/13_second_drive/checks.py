"""The checks of chapter 13, on the results that exist: the second tone against the pump laser, the first clouds against those of chapter 12, the lines of the two
drives, the errors of the field, and the pages and figures (core.chapter.refinement). core/test_optics.py and core/test_ensemble.py test the comb of the two drives and the pump.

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
from core import chapter, optics as OP, optimize as O         # noqa: E402
from core.checks import report, finish                        # noqa: E402
import run                                                    # noqa: E402
import plots                                                  # noqa: E402

d = plots.load("check", "final", "field", "tilt", "map")
before = O.load(run.CHAPTER12, "final.json")["lines"]
for line in run.LINES:
    r = plots.rows_of(d, line)
    tone = r["second tone on the EOM"]
    laser = r["pump laser"]
    report("%s line: the second tone cools as the laser within a quarter" % line, abs(tone["n_10ms"] / laser["n_10ms"] - 1) < 0.25,
           "%.4f against %.4f" % (tone["n_10ms"], laser["n_10ms"]))
    off = next(q for q in before[line]["rows"] if q["start"] == "|1,-1>")
    report("%s line: the cloud without the pump, on the same atoms and random numbers, is that of chapter 12 within a standard error" % line,
           abs(r["without the pump"]["n_10ms"] - off["n_10ms"]) < off["sem"], "%.5f and %.5f +- %.5f" % (r["without the pump"]["n_10ms"], off["n_10ms"], off["sem"]))
    here = {q["error_G"]: q for q in d["field"]["lines"][line]}
    report("%s line: the cloud of the errors of the field agrees with the final one within three standard errors" % line,
           abs(here[0.0]["n_window"] - tone["n_window"]) < 3 * np.hypot(here[0.0]["sem_window"], tone["sem_window"]), "%.4f and %.4f" % (here[0.0]["n_window"], tone["n_window"]))
    across = [q["n_10ms"] for q in d["tilt"]["rows"] if q["line"] == line]
    report("%s line: <n> on the axis rises with the field across the fiber" % line, all(b > a for a, b in zip(across, across[1:])), " ".join("%.4f" % v for v in across))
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
q = d["map"]
low, here = min(q["rows"], key=lambda r: r["n_window"]), q["design"]
report("no setting of the map lies below the design by more than three standard errors, and the lowest one is the cell of the design",
       here["n_window"] - low["n_window"] < 3 * np.hypot(here["sem_window"], low["sem_window"]) and (low["Delta_MHz"], low["ratio"], low["epsilon_kHz"], low["delta_kHz"]) == (52.0, 0.086, 25.0, 0.0),
       "%.4f +- %.4f against %.4f +- %.4f" % (low["n_window"], low["sem_window"], here["n_window"], here["sem_window"]))
chapter.refinement(HERE, plots.page_content())
finish()
