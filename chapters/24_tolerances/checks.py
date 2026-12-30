"""The checks of chapter 24, on the results that exist: the knobs without errors against the tones of the designs, the clouds without errors against those of chapter 14, the clouds with
errors against the curves of the estimate, the light of the ideal conditions in the 32 apparatus against the light optimized for each, the empirical formula and its Sobol indices, the light for an AOM of 110 MHz against its stored estimates and its clouds, and the pages and figures (core.chapter.refinement).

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
from core import chapter, optimize as O          # noqa: E402
from core.checks import report, finish                        # noqa: E402
import plots                                                  # noqa: E402
import run                                                    # noqa: E402

d = plots.load("knobs", "law", "unchanged", "optimized")
hertz, amplitude = plots.tone_check()
report("without errors the knobs return the tones of the clock design", hertz < 1.0 and amplitude < 1e-9, "%.1e Hz and %.0e of the amplitude" % (hertz, amplitude))
rows = O.load(os.path.join(os.path.dirname(HERE), "14_polarization", "results"), "equal.json")["rows"]
rows_ideal = next(r["n_window"] for r in rows if r["name"] == "D2 clock, EOM" and r["extinction_dB"] is None)
for name in run.CLOUDS:
    q, b = d["knobs"]["clouds"][name]["base"], next(r for r in rows if r["name"] == name and r["extinction_dB"] is None)
    report("%s: the cloud without errors agrees with that of chapter 14 within three standard errors" % plots.NAMES[name],
           abs(q["n_window"] - b["n_window"]) < 3 * np.hypot(q["sem_window"], b["sem_window"]), "%.4f and %.4f" % (q["n_window"], b["n_window"]))
    ratio = plots.against(d["knobs"]["clouds"][name])
    report("%s: every cloud with an error of a knob agrees with the curves of the estimate within 25 percent or 2.5 standard errors" % plots.NAMES[name], all(abs(a - 1) < max(0.25, 2.5 * s) for a, s in ratio),
           "%.2f to %.2f, mean %.2f" % (min(a for a, _ in ratio), max(a for a, _ in ratio), np.mean([a for a, _ in ratio])))
from core import level_rates as LR, optima as OP                    # noqa: E402
found = O.load(os.path.join(HERE, "results"), "single.json")["clouds"][run.NOW_STRETCHED]
low, high = run.held(run.NOW_STRETCHED)["aom_range_MHz"]
report("the light of the stretched pair keeps the drive of the AOM in its range", all(low - 1e-6 <= -0.5 * r["y"][4] <= high + 1e-6 for r in found.values()), "%g to %g MHz" % (low, high))
r = next(r for r in O.load(os.path.join(HERE, "results"), "now.json")["rows"] if r["extinction_dB"] is None)
again = LR.Estimate(*OP.point("D2 stretched, EOM", r["y"]), "default", **OP.FINE).mean()
report("%s: the estimate at the stored settings" % r["name"], abs(again / r["estimate"] - 1) < 0.10, "%.4f and %.4f" % (again, r["estimate"]))


def together(rows, q):
    """the estimate of the apparatus q from those with one condition changed at a time: the ideal value with the change that each condition makes alone, between the values of the stage single on straight lines"""
    ideal = rows["ideal"]["estimate"]
    change = lambda case: rows[case]["estimate"] - ideal if case in rows else 0.0
    along = lambda v, points, cases: np.interp(v, points, [change(c) if c else 0.0 for c in cases])
    slope = (change("R 0.15") - change("R 0.25")) / np.log(0.25 / 0.15)                          # for less returned light than in the case R 0.15
    returned = lambda R: along(R, (0.15, 0.25, 0.5), ("R 0.15", "R 0.25", None)) + slope * np.log(max(0.15 / R, 1.0))
    return (ideal + change("10 mG") + along(10 ** (-q["dB"] / 10), (0.0, 0.01, 0.1), (None, "20 dB", "10 dB")) + along(q["share"], (0.0, 0.01, 0.03), (None, "LP02 1 percent", "LP02 3 percent"))
            + along(q["partners"], [rows[c]["partners"] if c else 0.0 for c in (None, "1e4 atoms", "1e5 atoms")], (None, "1e4 atoms", "1e5 atoms")) + returned(q["R"])
            + along(q["T_uK"], (100.0, 200.0), ("100 uK", None)))


ratios = []                                                        # a search that ends in a poor minimum stands out here
for alone, sets in ((O.load(run.RESULTS, "single.json")["clouds"], O.load(run.RESULTS, "optimized.json")["clouds"]), tuple(O.load(run.RESULTS, "pulses.json")[k] for k in ("single", "sets"))):
    ratios += [r["estimate"] / together(alone[name], r) for name, rows in sets.items() for r in list(rows.values()) + ([alone[name]["all"]] if "all" in alone[name] else [])]
report("every search with all conditions at once ends within a factor of 2 of the sum of their single changes", min(ratios) > 0.5 and max(ratios) < 2.0, "%.2f to %.2f in %d searches" % (min(ratios), max(ratios), len(ratios)))
alone, sets = (O.load(run.RESULTS, f)["clouds"] for f in ("single.json", "optimized.json"))
free = max(rows["87 D2 %s, AOMs" % pair][k]["estimate"] / rows["87 D2 %s, EOM" % pair][k]["estimate"] for rows in (alone, sets) for pair in ("clock", "stretched") for k in rows["87 D2 %s, AOMs" % pair])
report("independent tones end no higher than the light of one EOM in the same apparatus", free < 1.1, "at most %.2f times its estimate" % free)
rows, best = d["unchanged"]["rows"], d["optimized"]["clouds"]["87 " + run.UNCHANGED]
left, again, found = (np.array(v) for v in zip(*((r["unchanged"]["n_window"], r["set_again"]["n_window"], best[str(k)]["n_window"]) for k, r in enumerate(rows))))
error = np.array([np.hypot(r["unchanged"]["sem_window"], best[str(k)]["sem_window"]) for k, r in enumerate(rows)])
report("in no apparatus the light of the ideal conditions, left as it is, ends below the light optimized for it by more than two standard errors", len(rows) == run.OWN_DRAWS and bool(np.all(found < left + 2 * error)),
       "medians %.3f, %.3f with the tones set again and %.3f, below in %d of %d" % (np.median(left), np.median(again), np.median(found), (found < left).sum(), len(rows)))
laws = d["law"]["clouds"]
apart = {n: abs(q["median"] / np.median([r["n_window"] for r in d["optimized"]["clouds"][n].values()]) - 1) for n, q in laws.items()}
report("the formula of Eq. (24.3) returns the median of every configuration over the 32 apparatus within 15 percent", max(apart.values()) < 0.15, "%.0f percent at most" % (100 * max(apart.values())))
rng, worst = np.random.default_rng(1), 0.0                       # the first-order Sobol indices by the estimator of Saltelli with other random numbers
for name, q in laws.items():
    back, more = "returned light" in q["share"], run.MORE_ATOMS if name.startswith("85") else 1.0
    c, k = [q["exponent"], q["ideal"]] + q["heats"], run.RANGES

    def ln_n(u):
        returned = np.log(0.5 / (k["R"][0] * (k["R"][1] / k["R"][0]) ** u[:, 0]))
        return np.log(run.heat_law(c, returned if back else 0.0 * returned, np.column_stack([100 * k["share"][1] * u[:, 1], more * k["partners"][1] * u[:, 2], 100 * 10 ** (-(k["dB"][0] + (k["dB"][1] - k["dB"][0]) * u[:, 3]) / 10)])))
    A, B = rng.random((2 ** 17, 4)), rng.random((2 ** 17, 4))
    a, b = ln_n(A), ln_n(B)
    for i, key in enumerate(("returned light",) + tuple(h for h, _ in run.HEATS)):
        if key in q["share"]:
            M = A.copy()
            M[:, i] = B[:, i]
            worst = max(worst, abs(np.mean((b - b.mean()) * (ln_n(M) - a)) / np.var(a) * (1 - q["rest"]) - q["share"][key]["value"]))
report("the first-order Sobol indices agree with those of a second estimator within 0.01", worst < 0.01, "%.3f at most" % worst)
report("the ideal value of the formula for the clock pair agrees with its cloud within two errors", abs(laws["87 D2 clock, EOM"]["ideal"] - rows_ideal) < 2 * laws["87 D2 clock, EOM"]["errors"][1], "%.4f and %.4f" % (laws["87 D2 clock, EOM"]["ideal"], rows_ideal))
chapter.refinement(HERE, plots.page_content())
finish()
