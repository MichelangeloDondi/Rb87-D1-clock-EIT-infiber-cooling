"""The checks of chapter 41, on the results that exist: the tables of the sequences against the light of the model, the wait for the field, the simulated laboratories and the pages and figures.

    python checks.py
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, HERE)
import numpy as np                                            # noqa: E402
import config                                                 # noqa: E402
from core import chapter, sequence as S, shelving as SH          # noqa: E402
from core.checks import finish, report                        # noqa: E402
import plots                                                  # noqa: E402

d = plots.load()
for name, make in S.ALL.items():
    faults = make().faults()
    report("the control system can play %s" % name, not faults, "; ".join(faults) or "%d events" % len(make().rows()))
s = S.measurement()
t0 = dict(zip([p.name for p in s.phases], s.starts))
for output in ("cooling light", "first drive of the EOM", "second drive of the EOM", "AOM of the returned light"):
    t, v = s.curve(output)
    on = [np.interp(x, t + 1e-7 * np.arange(len(t)), v) for x in (t0["cooling"] - 1, t0["cooling"] + 1, t0["cooling"] + S.COOLING_US - 1)]
    report("%s is on during the whole cooling and off before it" % output, on == [0.0, 1.0, 1.0], "%s" % on)
t, v = s.curve("lattice frequency difference")
path = float(np.sum(0.5 * (v[1:] + v[:-1]) * np.diff(t))) * 0.5 * config.TRAP_WAVELENGTH_NM * 1e-6
want = config.LOADING_HEIGHT_MM + S.INSIDE_MM
report("the lattice carries the atoms over the distance of chapter 20", abs(path / want - 1) < 1e-3, "%.2f mm against %.2f mm" % (path, want))
T = SH.Train()
rows = [e for _, p, e in s.rows() if p == "train of Raman pulses"]
report("the train of the table is that of chapter 35", sum(e.output == "Raman beams" for e in rows) == 16 * len(T.deltas_kHz) and {e.value for e in rows if e.output == "Raman detuning"} == set(T.deltas_kHz),
       "%d pulses at %s kHz" % (sum(e.output == "Raman beams" for e in rows), ", ".join("%g" % x for x in T.deltas_kHz)))
report("Eq. (A41.2) gives the strength and the light shift of a pulse within 4 percent of the largest Rabi frequency", plots.formula_gap() < 0.04, "%.3f" % plots.formula_gap())
if "settling" in d:
    for name, r in d["settling"]["pairs"].items():
        report("%s: after ten time constants <n> is that in a steady field" % name, max(abs(row[-1] / r["steady"] - 1) for row in r["n"]) < 0.05, ", ".join("%.4f" % row[-1] for row in r["n"]))
if "tuning" in d:
    for name, r in d["tuning"]["designs"].items():
        end = np.median(np.array(r["runs"]["10"])[:, -1])
        report("%s: with ten runs in each point the median laboratory ends near its design" % name, end < 1.35 * r["exact"], "%.4f against %.4f" % (end, r["exact"]))
chapter.refinement(HERE, plots.page_content())
finish()
