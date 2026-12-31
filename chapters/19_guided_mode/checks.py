"""The checks of chapter 19, on the results that exist: the light of two modes, the atoms in it, the clouds in one mode against the chapters before, and the pages and figures
(core.chapter.refinement).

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
from core import chapter, cloud, modes as M, optimize as O, orbits as OB, trap          # noqa: E402
from core.checks import report, finish                        # noqa: E402
import run                                                    # noqa: E402
import plots                                                  # noqa: E402

d = plots.load("shares", "optimized", "launch", "launches", "lengths")
r = np.linspace(0.5, 24.0, 48)
one, two = M.Two(), M.Two(0.01, 2.0)
report("without the second mode the profile and its slope are those of core.trap and core.orbits",
       np.allclose(one.profile(r), trap.profile(r), rtol=1e-12) and np.allclose(-trap.depth_uK() * one.gradient(r), OB._POTENTIAL[1](r), rtol=1e-9))
h = 1e-4
report("the slope of the profile of two modes is its derivative", np.allclose(two.gradient(r), (two.profile(r + h) - two.profile(r - h)) / (2 * h), rtol=1e-5, atol=1e-8))
report("the curvature on the axis is that of the profile", abs(two.curvature() / (2 * (two.profile(1e-2) - two.profile(0.0)) / 1e-4) - 1) < 1e-3)
x = np.linspace(0.0, trap.core_radius_um(), 20001)
power = [np.trapezoid(q.profile(x) * x, x) if hasattr(np, "trapezoid") else np.trapz(q.profile(x) * x, x) for q in (one, two, M.Two(0.03, np.pi))]
report("the light of two modes carries the power of the light of one", np.ptp(power) / power[0] < 1e-6, "%.1e" % (np.ptp(power) / power[0]))
kept = M.sample(one, 400, 16, (5,))[3]
report("the atoms in one mode are the population of core.cloud", abs(kept - cloud.left_out("default")["kept"]) < 0.01, "%.3f and %.3f of the atoms in the core" % (kept, cloud.left_out("default")["kept"]))
rows = O.load(os.path.join(os.path.dirname(HERE), "13_second_drive", "results"), "final.json")["lines"]
pairs = O.load(os.path.join(os.path.dirname(HERE), "17_stretched_pair", "results"), "final.json")["pairs"]
before = {"D2 tone": next(q for q in rows["D2"]["rows"] if q["name"] == "second tone on the EOM"), "D1": next(q for q in rows["D1"]["rows"] if q["name"] == "without the pump"),
          "D1 stretched": pairs["along"]["home"], "D2 stretched": pairs["D2 along"]["home"]}
for name, q in d["shares"]["clouds"].items():
    a, b = q["pure"], before[name]
    report("%s: the cloud in one mode agrees with that of its chapter within three standard errors" % plots.NAMES[name],
           abs(a["n_window"] - b["n_window"]) < 3 * np.hypot(a["sem_window"], b["sem_window"]), "%.4f and %.4f" % (a["n_window"], b["n_window"]))
turns = np.array(M.launched_phases(run.BATCHES, 0.5 * np.pi))
report("the phases of the two cooling beams have the same sum at every place, and those of each beam cover a whole turn evenly", np.allclose(turns[:, 1] + turns[:, 2], 0.5 * np.pi) and np.allclose(np.diff(np.sort(turns[:, 1])), 2 * np.pi / run.BATCHES))
a, b = (M.Two(0.01, f) for f in (0.7, -0.7))
report("two cooling beams whose phases add to zero have the same profile", np.allclose(a.profile(r), b.profile(r), rtol=1e-12))
shares = M.shares_of_gaussian(run.GAUSSIAN_UM, 40)
report("a Gaussian beam of the stage launch has no light in LP02, and its modes hold all the guided power", shares[1] < 2e-6 and abs(shares.sum() - 1) < 1e-9, "%.1e of the power in LP02, %.4f in LP01" % (shares[1], shares[0]))
value = lambda line, light: d["optimized"]["clouds"]["%s %s" % (line, light)]["clouds"]["searched"]["n_window"]
pairs = [(value("D1", light), value("D2", light)) for light in ("clock, EOM", "clock, AOMs", "stretched, EOM", "stretched, AOMs") if "D1 " + light in d["optimized"]["clouds"]]
report("with one percent in LP02 each configuration of the D1 line has a higher <n> than the same one of the D2 line, and the two with the shifting tone lie below all of them", len(pairs) == 4 and all(a > b for a, b in pairs)
       and max(value("D1", "clock, toned"), value("D1", "stretched, toned")) < min(a for a, _ in pairs), ", ".join("%.4f and %.4f" % q for q in pairs))
worst = {n: q["clouds"]["worst"]["n_window"] for n, q in d["optimized"]["clouds"].items() if "worst" in q["clouds"]}
best = {n: d["optimized"]["clouds"][n]["clouds"]["searched"]["n_window"] for n in worst}
report("at the least favorable launch the clock pair of the D1 line with a pump laser lies below that of the D2 line with one EOM, and each stretched pair of the D2 line below the same one of the D1 line", len(worst) == 11
       and worst["D1 clock, laser"] < worst["D2 clock, EOM"] and all(worst["D2 stretched, " + light] < worst["D1 stretched, " + light] for light in ("EOM", "AOMs")), ", ".join("%s %.4f" % q for q in worst.items()))
report("the launch changes no clock pair of the D1 line by more than a third, and both clock pairs of the D2 line by a factor of two or more", all(abs(worst[n] / best[n] - 1) < 1 / 3 for n in worst if n.startswith("D1 clock"))
       and all(worst[n] > 2 * best[n] for n in worst if n.startswith("D2 clock")), ", ".join("%s %.2f" % (n, worst[n] / best[n]) for n in worst))
lower = {n: (q["clouds"]["held"]["n_window"] - q["clouds"]["searched"]["n_window"]) / np.hypot(q["clouds"]["held"]["sem_window"], q["clouds"]["searched"]["sem_window"]) for n, q in d["optimized"]["clouds"].items()}
first = ("D1 clock, laser", "D1 stretched, EOM")
report("the search for two modes lowers <n> of the clock pair of the D1 line with a pump laser and of the stretched pair of this line with one EOM, and changes the others by less than three standard errors",
       all(lower[n] > 3 for n in first) and all(abs(v) < 3 for n, v in lower.items() if n not in first), ", ".join("%s %.1f" % q for q in lower.items()))
wider = {n: plots.width_kHz(n, q["y_two"]) / plots.width_kHz(n, q["y"]) for n, q in d["optimized"]["clouds"].items() if n.startswith("D1")}
report("the search for two modes widens the narrow resonance of every configuration of the D1 line", len(wider) == 7 and min(wider.values()) > 1.05, "%.2f to %.2f times" % (min(wider.values()), max(wider.values())))
if "launch" in d:
    q = d["launch"]["clouds"]["D2 clock, EOM"]["sums"]
    a, b = next(r for r in q if r["share"] == run.SEARCH_SHARE and not r["sum_over_pi"]), d["optimized"]["clouds"]["D2 clock, EOM"]["clouds"]["held"]
    spread = np.std(a["by_phase"], ddof=1) / np.sqrt(len(a["by_phase"]))          # the atoms at each phase of the lattice are one part of the error
    report("with equal profiles the clouds of the stages launch and optimized agree within three standard errors", abs(a["n_window"] - b["n_window"]) < 3 * np.hypot(max(a["sem_window"], spread), b["sem_window"]), "%.4f and %.4f" % (a["n_window"], b["n_window"]))
short, launched = {r["length_mm"]: r["estimate"] for r in d["lengths"]["rows"]}, d["launch"]["clouds"][d["lengths"]["name"]]["beams"]          # the estimate of the stage lengths and the trajectories of the stage launch
off = [short[b["length_mm"]] / b["held"]["n_window"] - 1 for b in launched]
report("in five fibers of about 0.1 m the estimate follows the trajectories within a tenth", max(map(abs, off)) < 0.1, ", ".join("%+.0f %%" % (100 * v) for v in off))
chapter.refinement(HERE, plots.page_content())
finish()
