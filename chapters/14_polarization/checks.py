"""The checks of chapter 14, on the results that exist: the clouds with pure light against those of chapters 11 to 13, the coherent model against the incoherent estimate
where the field separates the sublevels, the mean over the angles of the ellipses, the searches, and the pages and figures (core.chapter.refinement).
core/test_ensemble.py compares elliptical trajectories with the master equation.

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
from core import chapter, optimize as O, trap                 # noqa: E402
from core.checks import report, finish                        # noqa: E402
import run                                                    # noqa: E402
import plots                                                  # noqa: E402

d = plots.load("axis", "beams", "further", "followed", "pump", "plain", "field", "search", "final", "equal", "occupied", "waves", "hot")
far = lambda a, b: abs(a["n_window"] - b["n_window"]) / np.hypot(a["sem_window"], b["sem_window"])                  # the distance of two clouds in standard errors
before = {k: q["cloud"] for k, q in O.load(run.CLOUDS11, "cloud.json")["points"].items()}
before.update({"%s tone" % l: next(r for r in O.load(run.CLOUDS13, "final.json")["lines"][l]["rows"] if r["name"].startswith("second tone")) for l in run.LINES})
before["D1 laser"] = next(r for r in O.load(run.CLOUDS12, "final.json")["lines"]["D1"]["rows"] if r["name"] == "pump, clock field" and r["start"] == "|1,-1>")
pure = {name: next(r for r in (d["plain"]["lines"].get(name) or [r for r in d["pump"]["lines"][name] if r["power_step"] == 0]) if r["extinction_dB"] is None) for name in list(d["plain"]["lines"]) + list(d["pump"]["lines"])}
report("pure light in the coherent model gives the clouds of the earlier chapters within three standard errors", max(far(r, before[n]) for n, r in pure.items()) < 3, "%.1f at most over %d clouds" % (max(far(r, before[n]) for n, r in pure.items()), len(pure)))
q = plots.axis_rows(d)
follow = {(r["name"], r["line"], r["extinction_dB"]): r["n_10ms"] for r in d["followed"]["rows"]}                   # the estimate that follows the light shifts of the opposite components
off = [abs(n / np.mean(every) - 1) for (name, line, db, coherent), (n, home, every) in q.items() if coherent and db == run.SEARCH_DB]
report("the mean over the angles of the clouds lies within 10 percent of that over every angle", max(off) < 0.10, "%.0f percent at most" % (100 * max(off)))
off = [abs(follow.get((name, line, db), q[name, line, db, False][0]) / n - 1) for (name, line, db, coherent), (n, home, every) in q.items() if coherent and db is not None and line == "D1" and "zero" not in name]
report("on the D1 line, where the field separates the sublevels, the incoherent estimate lies within 15 percent of the coherent model", max(off) < 0.15, "%.0f percent at most over %d points" % (100 * max(off), len(off)))
carrier, blue = plots.further_peaks(d)                                      # the pair |1,-1>, |2,-1> moves by 1.40 kHz/mG
wz, rise = trap.axial_frequency_kHz(), plots.further_rise(d)
report("the further Lambda system meets the probe and its blue sideband at fields one axial quantum apart, and only with the leg of the control",
       abs(1.40e3 * (blue - carrier) - wz) < 30 and all(rise[B, False] - 1 < 0.1 * (rise[B, True] - 1) for B in (carrier, blue)), "%.0f kHz against %.0f kHz" % (1.40e3 * (blue - carrier), wz))
again = [far(next(p for p in (d["pump"]["lines"].get(name) or d["plain"]["lines"][name]) if p["extinction_dB"] == r["extinction_dB"] and p.get("power_step") == r.get("power_step")), r)
         for name, rows in d["final"]["lines"].items() for r in rows if not r["searched"]]
report("the final clouds agree with their points of the map within three standard errors", max(again) < 3, "%.1f at most over %d clouds" % (max(again), len(again)))
ends = [next(r for r in d["final"]["lines"][name] if r["extinction_dB"] == run.SEARCH_DB and r["searched"])["n_window"] - next(r for r in d["final"]["lines"][name] if r["extinction_dB"] == run.SEARCH_DB and not r["searched"])["n_window"] for name in d["search"]["lines"]]
report("the searches at %g dB end no worse than the held settings" % run.SEARCH_DB, max(ends) < 2e-3, "%.4f at most" % max(ends))
if "equal" in d:
    rows = {}
    for r in d["equal"]["rows"]:
        rows.setdefault(r["name"], {})[r["extinction_dB"]] = r
    line = {n: [q[db]["estimate"] for db in run.EQUAL_DB if db in q] for n, q in rows.items()}
    report("the lowest estimate of every configuration is highest at 10 dB, and below 20 dB it only rises", all(v[-1] == max(v) and all(b > a for a, b in zip(v[1:], v[2:])) for v in line.values()), ", ".join("%s %.4f to %.4f" % (n, v[0], v[-1]) for n, v in line.items()))
    ratio = [r["n_window"] / r["estimate"] for r in d["equal"]["rows"]]
    report("the clouds lie between 0.8 and 2 times the estimate that the searches lowered", 0.8 < min(ratio) and max(ratio) < 2, "from %.2f to %.2f over %d points" % (min(ratio), max(ratio), len(ratio)))
if "occupied" in d and "equal" in d:
    more = [r for r in d["occupied"]["rows"] if "held" in r]
    alone = {n: q[None]["estimate"] for n, q in rows.items()}
    grows = all(alone[r["name"]] < r["estimate"] for r in more)
    better = max((r["n_window"] - r["held"]) / np.hypot(r["sem_window"], r["held_sem"]) for r in more)
    report("atoms that share a site raise the lowest estimate, and the light optimized for them cools no worse than that of one atom", grows and better < 2, "%d clouds, %.1f standard errors at most" % (len(more), better))
if "waves" in d:
    from core import waves_and_orbits as WO
    rows = list(d["waves"]["configurations"].values())
    (mean, error, _), far = WO.together(rows), WO.farthest(rows)
    report("clouds whose whole motion is a wave function end as those on classical orbits: the mean ratio is one within three errors, and no configuration lies three errors from it", abs(mean - 1) < 3 * error and far < 3,
           "%.2f +- %.2f from %d configurations, the farthest %.1f errors away" % (mean, error, len(rows), far))
if "hot" in d:
    gap = [(r["lower"] / r["lower_sem"], r["name"]) for r in d["hot"]["rows"] if "lower" in r]
    least = min(r["adds"] / r["sem"] for r in d["hot"]["rows"])
    report("atoms that start in the levels 8 to 11 end alike in sites with 16 and with 24 levels within three standard errors, and the levels above 15 lower no value", max(abs(g) for g, _ in gap) < 3 and least > -3, "%.1f standard errors at most over %d clouds" % (max(abs(g) for g, _ in gap), len(gap)))
chapter.refinement(HERE, plots.page_content())
finish()
