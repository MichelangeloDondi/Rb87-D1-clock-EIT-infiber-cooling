"""The checks of chapter 14, on the results that exist: the clouds with pure light against those of chapters 11 to 13, the coherent model against the incoherent estimate
where the field separates the sublevels, the mean over the angles of the ellipses, the searches, and the pages and figures (core.chapter.refinement).
core/test_ensemble.py compares elliptical trajectories with the master equation.

    python checks.py
"""
import os
import sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, HERE)
from core import chapter, optimize as O, trap                 # noqa: E402
from core.checks import report, finish                        # noqa: E402
import run                                                    # noqa: E402
import plots                                                  # noqa: E402

d = plots.load("axis", "beams", "further", "followed", "pump", "plain", "field", "search", "final")
before = {k: q["cloud"] for k, q in O.load(run.CLOUDS11, "cloud.json")["points"].items()}
before.update({"%s tone" % l: next(r for r in O.load(run.CLOUDS13, "final.json")["lines"][l]["rows"] if r["name"].startswith("second tone")) for l in run.LINES})
before["D1 laser"] = next(r for r in O.load(run.CLOUDS12, "final.json")["lines"]["D1"]["rows"] if r["name"] == "pump, clock field" and r["start"] == "|1,-1>")
for name in list(d["plain"]["lines"]) + list(d["pump"]["lines"]):
    rows = d["plain"]["lines"].get(name) or [r for r in d["pump"]["lines"][name] if r["power_step"] == 0]
    here, there = next(r for r in rows if r["extinction_dB"] is None), before[name]
    report("%s: pure light in the coherent model gives the cloud of the earlier chapter within three standard errors" % plots.NAMES[name],
           abs(here["n_window"] - there["n_window"]) < 3 * np.hypot(here["sem_window"], there["sem_window"]), "%.4f +- %.4f against %.4f +- %.4f" % (
               here["n_window"], here["sem_window"], there["n_window"], there["sem_window"]))
q = plots.axis_rows(d)
follow = {(r["name"], r["line"], r["extinction_dB"]): r["n_10ms"] for r in d["followed"]["rows"]}                   # the estimate that follows the light shifts of the opposite components
for (name, line, db, coherent), (n, home, every) in q.items():
    if coherent and db == run.SEARCH_DB:
        report("%s line, %s: the mean over the angles of the clouds lies within 10 percent of that over every angle" % (line, name), abs(n / np.mean(every) - 1) < 0.10,
               "%.4f against %.4f" % (n, np.mean(every)))
    if coherent and db is not None and line == "D1" and "zero" not in name:             # the field separates the sublevels, and no axis orients the ellipses
        guess = follow.get((name, line, db), q[name, line, db, False][0])
        report("%s line, %s, %g dB: the incoherent estimate%s lies within 15 percent of the coherent model" % (line, name, db, ", at the frequencies of the elliptical light,"
                                                                                                                 if (name, line, db) in follow else ""),
               abs(guess / n - 1) < 0.15, "%.4f against %.4f" % (guess, n))
carrier, blue = plots.further_peaks(d)                                      # the pair |1,-1>, |2,-1> moves by 1.40 kHz/mG
wz = trap.axial_frequency_kHz()
report("the further Lambda system meets the probe and its blue sideband at fields one axial quantum apart", abs(1.40e3 * (blue - carrier) - wz) < 30,
       "%.0f and %.0f mG, %.0f kHz apart against %.0f kHz" % (1e3 * carrier, 1e3 * blue, 1.40e3 * (blue - carrier), wz))
rise = plots.further_rise(d)
report("without the leg of the control the impure probe has at most a tenth of the effect at the two resonances", all(rise[B, False] - 1 < 0.1 * (rise[B, True] - 1) for B in (carrier, blue)),
       ", ".join("%.2f and %.2f" % (rise[B, True], rise[B, False]) for B in (carrier, blue)))
for name in run.PUMPED:
    low = {db: r["n_window"] for db, r in plots.best(d, name).items()}
    report("%s: ⟨n⟩ at the best power is higher at 10 dB than at 20 dB and there than with pure light" % plots.NAMES[name], low[10.0] > low[20.0] > low[None],
           "%.3f, %.3f, %.3f" % (low[10.0], low[20.0], low[None]))
for name, rows in d["final"]["lines"].items():
    maps = d["pump"]["lines"].get(name) or d["plain"]["lines"][name]
    for r in (r for r in rows if not r["searched"]):
        m = next(p for p in maps if p["extinction_dB"] == r["extinction_dB"] and p.get("power_step") == r.get("power_step"))
        report("%s, %s: the final cloud agrees with its point of the map within three standard errors" % (plots.NAMES[name], plots.ratio_text(r["extinction_dB"])),
               abs(m["n_window"] - r["n_window"]) < 3 * np.hypot(m["sem_window"], r["sem_window"]), "%.4f and %.4f" % (r["n_window"], m["n_window"]))
for name, s in d["search"]["lines"].items():
    path = [q["points"][0]["n_window"] for q in s["rounds"]] + [min(p["n_window"] for p in s["rounds"][-1]["points"])]
    report("%s: every round of the search ends at or below its center" % plots.NAMES[name], all(b <= a for a, b in zip(path, path[1:])), " → ".join("%.4f" % v for v in path))
    searched, held = (next(r for r in d["final"]["lines"][name] if r["extinction_dB"] == run.SEARCH_DB and r["searched"] == k) for k in (True, False))
    report("%s: the end of the search is no worse than the held settings within two standard errors" % plots.NAMES[name],
           searched["n_window"] - held["n_window"] < 2 * np.hypot(searched["sem_window"], held["sem_window"]), "%.4f against %.4f" % (searched["n_window"], held["n_window"]))
chapter.refinement(HERE, plots.page_content())
finish()
