"""The checks of chapter 24, on the results that exist: the knobs without errors against the tones of the designs, the clouds without errors against those of their chapters, the end of the
tuning against the designs, the light for an AOM of 110 MHz against its stored estimates and its clouds, and the pages and figures (core.chapter.refinement).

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
import run                                                    # noqa: E402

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
from core import level_rates as LR, optima as OP                    # noqa: E402
found = O.load(os.path.join(HERE, "results"), "single.json")["clouds"][run.NOW_STRETCHED]
low, high = run.modulator(run.NOW_STRETCHED)["aom_range_MHz"]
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
chapter.refinement(HERE, plots.page_content())
finish()
