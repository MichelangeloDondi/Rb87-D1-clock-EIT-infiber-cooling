"""The checks of chapter 1, on the files that run.py wrote, and one recomputation of the optimum. One line PASS or FAIL per check.

    python checks.py
"""
import json
import os
import sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)
from core.checks import report, finish        # noqa: E402
import model as M                              # noqa: E402


def load(name):
    with open(os.path.join(HERE, "results", name)) as f:
        return json.load(f)


rel = lambda a, b: abs(a / b - 1)

# the closed forms against the master equation, where both expansions hold
b = load("benchmark.json")["points"]
weak = [p for p in b if p["eta_scale"] == 0.1 and (p["kind"] == "detuning" or p["value"] <= 0.017)]
worst_n = max(rel(p["n_ss"], p["n_ss_closed"]) for p in weak)
report("closed forms at eta/10 and Omega_p/Omega_c <= 0.017, 25 MHz to 1.6 GHz: stationary <n> within 2.1 percent", worst_n < 0.021,
       "largest deviation %.4f" % worst_n)
weak = [p for p in b if p["eta_scale"] == 0.1 and (p["kind"] == "detuning" or p["value"] <= 0.03)]
worst_W = max(rel(p["W"], p["W_closed"]) for p in weak)
report("closed forms at eta/10 and Omega_p/Omega_c <= 0.03: relaxation rate within 1 percent", worst_W < 0.01, "largest deviation %.4f" % worst_W)
ladder = max(abs(p["rates"][k] / p["W"] - (k + 1)) / (k + 1) for p in weak for k in range(3))
report("closed forms at eta/10 and Omega_p/Omega_c <= 0.03: the slowest rates are W, 2W, 3W within 3 percent", ladder < 0.03,
       "largest deviation %.4f" % ladder)
full = [p for p in b if p["eta_scale"] == 1.0 and p["kind"] == "ratio"]
report("at the real eta the stationary <n> exceeds the closed form at every probe ratio", all(p["n_ss"] > p["n_ss_closed"] for p in full),
       "smallest excess %.3f" % min(p["n_ss"] / p["n_ss_closed"] for p in full))

# the map
m = load("map.json")
pts = m["points"]
report("the map is complete", len(pts) == len(m["detunings"]) * len(m["ratios"]), "%d points" % len(pts))
report("after 10 ms <n> is never below its stationary value", all(p["n_10ms"] >= 0.999 * p["n_ss"] for p in pts),
       "smallest ratio %.4f" % min(p["n_10ms"] / p["n_ss"] for p in pts))
report("the best placement of every map point lies inside the searched interval", all(abs(p["x_10ms"]) < 1.98 and abs(p["x_ss"]) < 1.98 for p in pts),
       "largest |x| %.3f" % max(max(abs(p["x_10ms"]), abs(p["x_ss"])) for p in pts))

# the optimum
o = load("optimum.json")
best_map = min(p["n_10ms"] for p in pts)
report("the refined optimum is not worse than the best map point", o["delta_zero"]["n_10ms"] <= best_map * 1.0001, "%.4e at delta = 0 against %.4e" % (o["delta_zero"]["n_10ms"], best_map))
report("the refinement converged in all settings, and at delta = 0", o["refinement"]["converged"] and o["delta_zero"]["refinement"]["converged"],
       "%d and %d evaluations" % (o["refinement"]["evaluations"], o["delta_zero"]["refinement"]["evaluations"]))
report("the two-photon detuning lowers <n> after 10 ms below the best value at delta = 0", o["n_10ms"] <= o["delta_zero"]["n_10ms"] * 1.0001,
       "%.4e against %.4e" % (o["n_10ms"], o["delta_zero"]["n_10ms"]))
report("at the optimum the narrow resonance sits on the red sideband of the shifted carrier, delta_+ - delta = omega_z, within its width",
       abs(o["narrow_shift_kHz"] - o["settings"]["delta_kHz"] - o["omega_z_kHz"]) < o["narrow_width_kHz"],
       "delta_+ - delta - omega_z = %.2f kHz, width %.2f kHz" % (o["narrow_shift_kHz"] - o["settings"]["delta_kHz"] - o["omega_z_kHz"],
                                                                o["narrow_width_kHz"]))
for key, label in (("scan_power", "control power"), ("scan_delta", "two-photon detuning")):
    vals = [q["n_10ms"] for q in o[key]]
    i = int(np.argmin(vals))
    report("the optimum is a minimum in the %s" % label, abs(i - len(vals) // 2) <= 1 and min(vals) >= 0.995 * o["n_10ms"],
           "scan minimum at index %d of %d, %.4e" % (i, len(vals), min(vals)))
s = o["settings"]
report("the optimum lies inside the map", m["detunings"][0] < s["Delta_MHz"] < m["detunings"][-1] and m["ratios"][0] < s["ratio"] < m["ratios"][-1],
       "Delta/2pi %.1f MHz, ratio %.4f" % (s["Delta_MHz"], s["ratio"]))
report("no atom is lost in 10 ms", o["lost_10ms"] < 1e-5, "lost fraction %.1e" % o["lost_10ms"])
report("<n>(t) at the optimum ends at the value after 10 ms, within the tolerance of the curve", rel(o["n_t"][-1], o["n_10ms"]) < 1e-4,
       "%.6e against %.6e" % (o["n_t"][-1], o["n_10ms"]))

# the validation at the optimum
v = load("validation.json")
n37 = v["N=%d" % M.N_BOUND]["n_10ms"]
report("<n> after 10 ms converged in the axial levels: 33 to 37 within 2 percent", rel(v["N=33"]["n_10ms"], n37) < 0.02,
       "%.4e, %.4e, %.4e at N = 33, 37, 41" % (v["N=33"]["n_10ms"], n37, v["N=41"]["n_10ms"]))
report("<n> after 10 ms: 37 bound levels against 41 within 2 percent", rel(v["N=41"]["n_10ms"], n37) < 0.02, "%.4f" % rel(v["N=41"]["n_10ms"], n37))
report("stationary <n> converged in the axial levels: 20 against 41 within 0.1 percent", rel(v["N=20"]["n_ss"], v["N=41"]["n_ss"]) < 1e-3,
       "%.4e against %.4e" % (v["N=20"]["n_ss"], v["N=41"]["n_ss"]))
report("emission pattern: 8 against 16 quadrature nodes within 0.1 percent", rel(v["nodes"]["n_10ms"], o["n_10ms"]) < 1e-3 and
       rel(v["nodes"]["n_ss"], o["n_ss"]) < 1e-3, "%.1e and %.1e" % (rel(v["nodes"]["n_10ms"], o["n_10ms"]), rel(v["nodes"]["n_ss"], o["n_ss"])))
report("internal start state: an equal mixture of |g1> and |g2> raises <n> after 10 ms by less than 10 percent", rel(v["start"]["n_10ms"], o["n_10ms"]) < 0.1,
       "%.1e" % rel(v["start"]["n_10ms"], o["n_10ms"]))
report("Krylov dimension 24 against 36, and stationary state direct against Krylov", rel(v["krylov"]["n_10ms"], o["n_10ms"]) < 1e-4 and
       rel(v["krylov"]["n_ss"], o["n_ss"]) < 1e-4, "%.1e and %.1e" % (rel(v["krylov"]["n_10ms"], o["n_10ms"]), rel(v["krylov"]["n_ss"], o["n_ss"])))
d = v["dense"]["n_10ms"]
worst = max(rel(a, e) for a, e in zip(d["krylov"], d["exact"]))
report("<n>(t) of the Krylov route against exact diagonalization at 16 axial levels, 0.1 us to 10 ms", worst < 1e-3,
       "largest deviation %.1e" % worst)

# the numbers quoted on the page are those of the results files
SUP = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")


def sci(x, digits=2):
    """x as 1.23 × 10⁻⁴, the form of the page"""
    e = int(np.floor(np.log10(abs(x))))
    return "%.*f × 10%s" % (digits, x / 10 ** e, str(e).translate(SUP))


with open(os.path.join(HERE, "README.md")) as f:
    page = f.read()
quoted = ["%.1f MHz" % s["Delta_MHz"], "%.2f MHz" % s["Omega_c_MHz"], "%.3f MHz" % s["Omega_p_MHz"], "%.4f" % s["ratio"],
          "%.4f" % s["placement"], ("%+.2f kHz" % s["delta_kHz"]).replace("-", "−"), "%.2f µW" % s["P_control_uW"],
          "%.2f nW" % (1e3 * s["P_probe_uW"]), sci(o["n_10ms"]), sci(o["n_ss"]), sci((M.GAMMA / (4 * M.TWO_PI * s["Delta_MHz"])) ** 2)]
missing = [q for q in quoted if q not in page]
report("every number of the optimum table appears on the page as in the results", not missing, "missing: %s" % missing if missing else
       "%d numbers" % len(quoted))

# one recomputation of the optimum
st = M.Settings(s["Delta_MHz"], s["placement"], s["ratio"], s["delta_kHz"])
n10 = M.after(st)[0]
nss = M.stationary(st)[0]
report("the optimum recomputes to the stored values", rel(n10, o["n_10ms"]) < 1e-6 and rel(nss, o["n_ss"]) < 1e-6,
       "%.6e and %.6e" % (n10, nss))
finish()
