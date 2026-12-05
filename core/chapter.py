"""The checks that every chapter runs on its results, pages and figures (core.optimize writes the results, core.figures the figures, and
core.pages the generated parts of the page). The checks.py of a chapter that optimizes the settings calls standard(), and that of the theory
chapter calls pages_and_figures(); each adds its own."""
import os
import numpy as np
from . import threelevel as T, optimize, figures, pages
from .checks import report

rel = lambda a, b: abs(a / b - 1)


def pages_and_figures(directory, content):
    """the checks of every chapter on its pages and figures: content maps each page to its generated (blocks, values), as for
    core.pages.sync_all"""
    problems = pages.check_all(directory, content)
    report("the generated tables and numbers of the pages are those of the results", not problems, "; ".join(problems))
    problems = figures.check_manifest(os.path.join(directory, "images"))
    report("every figure was drawn from the current results", not problems, "; ".join(problems))


def standard(directory, model, content):
    """content maps each page of the chapter to its generated (blocks, values), as for core.pages.sync_all"""
    results = os.path.join(directory, "results")
    o = optimize.load(results, "optimum.json")
    m = optimize.load(results, "map.json")
    v = optimize.load(results, "validation.json")
    pts = m["points"]
    # the map
    report("the map is complete", len(pts) == len(m["detunings"]) * len(m["ratios"]), "%d points" % len(pts))
    report("after 10 ms <n> is never below its stationary value", all(p["n_10ms"] >= 0.999 * p["n_ss"] for p in pts),
           "smallest ratio %.4f" % min(p["n_10ms"] / p["n_ss"] for p in pts))
    report("the best placement of every map point lies inside the searched interval",
           all(abs(p["x_10ms"]) < 0.99 * optimize.PLACEMENT_BOUND and abs(p["x_ss"]) < 0.99 * optimize.PLACEMENT_BOUND for p in pts),
           "largest |x| %.3f" % max(max(abs(p["x_10ms"]), abs(p["x_ss"])) for p in pts))
    # the optimum
    best_map = min(p["n_10ms"] for p in pts)
    report("the refinement at delta = 0 is not worse than the best map point", o["delta_zero"]["n_10ms"] <= best_map * 1.0001,
           "%.4e against %.4e" % (o["delta_zero"]["n_10ms"], best_map))
    report("the refinement converged, with delta free and at delta = 0", o["refinement"]["converged"] and o["delta_zero"]["refinement"]["converged"],
           "%d and %d evaluations" % (o["refinement"]["evaluations"], o["delta_zero"]["refinement"]["evaluations"]))
    report("a free two-photon detuning does not raise <n> after 10 ms", o["n_10ms"] <= o["delta_zero"]["n_10ms"] * 1.0001,
           "%.4e against %.4e" % (o["n_10ms"], o["delta_zero"]["n_10ms"]))
    s = o["settings"]
    report("the narrow resonance lies on the red sideband of the carrier within its width, delta_+ - delta = omega_z",
           abs(s["narrow_shift_kHz"] - s["delta_kHz"] - o["omega_z_kHz"]) < s["narrow_width_kHz"],
           "offset %.2f kHz, width %.2f kHz" % (s["narrow_shift_kHz"] - s["delta_kHz"] - o["omega_z_kHz"], s["narrow_width_kHz"]))
    for key, label in (("scan_power", "power"), ("scan_delta", "two-photon detuning")):
        vals = [q["n_10ms"] for q in o[key]]
        i = int(np.argmin(vals))
        report("the optimum is a minimum in the %s" % label, abs(i - len(vals) // 2) <= 1 and min(vals) >= 0.995 * o["n_10ms"],
               "minimum at index %d of %d" % (i, len(vals)))
    report("the optimum lies inside the map", m["detunings"][0] < s["Delta_MHz"] < m["detunings"][-1] and m["ratios"][0] < s["ratio"] < m["ratios"][-1],
           "Delta/2pi %.1f MHz, ratio %.4f" % (s["Delta_MHz"], s["ratio"]))
    report("the fraction of atoms lost in 10 ms is below 1e-5", o["lost_10ms"] < 1e-5, "%.1e" % o["lost_10ms"])
    report("<n>(t) ends at the value after 10 ms, within the tolerance of the curve", rel(o["n_t"][-1], o["n_10ms"]) < 1e-4)
    # the validation
    n37 = v["N=%d" % T.N_BOUND]["n_10ms"]
    report("<n> after 10 ms: 33 against 37 axial levels within 2 percent", rel(v["N=33"]["n_10ms"], n37) < 0.02,
           "%.4e, %.4e, %.4e at N = 33, 37, 41" % (v["N=33"]["n_10ms"], n37, v["N=41"]["n_10ms"]))
    report("<n> after 10 ms: 37 against 41 axial levels within 2 percent", rel(v["N=41"]["n_10ms"], n37) < 0.02)
    report("stationary <n>: 20 against 41 axial levels within 0.1 percent", rel(v["N=20"]["n_ss"], v["N=41"]["n_ss"]) < 1e-3)
    report("emission pattern: 8 against 16 nodes within 0.1 percent", rel(v["nodes"]["n_10ms"], o["n_10ms"]) < 1e-3 and
           rel(v["nodes"]["n_ss"], o["n_ss"]) < 1e-3)
    report("start in an equal mixture of |g1> and |g2>: <n> after 10 ms within 10 percent", rel(v["start"]["n_10ms"], o["n_10ms"]) < 0.1,
           "%.1e" % rel(v["start"]["n_10ms"], o["n_10ms"]))
    report("Krylov dimension 24 against 36, and the stationary state direct against Krylov",
           rel(v["krylov"]["n_10ms"], o["n_10ms"]) < 1e-4 and rel(v["krylov"]["n_ss"], o["n_ss"]) < 1e-4)
    d = v["dense"]["n_10ms"]
    report("<n>(t) against exact diagonalization at 16 axial levels, 0.1 us to 10 ms",
           max(rel(a, e) for a, e in zip(d["krylov"], d["exact"])) < 1e-3)
    pages_and_figures(directory, content)
    # one recomputation
    st = optimize.settings_of(o["refinement"])
    n10, nss = model.after(st)[0], model.stationary(st)[0]
    report("the optimum recomputes to the stored values", rel(n10, o["n_10ms"]) < 1e-6 and rel(nss, o["n_ss"]) < 1e-6,
           "%.6e and %.6e" % (n10, nss))
