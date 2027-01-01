"""The checks of chapter 34, on the results that exist: the further tones against the settings without them, the estimate against the clouds, the settings against their bounds, and the pages and figures
(core.chapter.refinement). core/test_free.py tests the frame of a further tone.

    python checks.py
"""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, HERE)
import numpy as np                                            # noqa: E402
import run                                                    # noqa: E402
from core import chapter                                      # noqa: E402
from core.checks import finish, report                        # noqa: E402
import plots                                                  # noqa: E402

d = plots.load(*plots.FILES)
s, c = d["searches"]["87"], d["clouds"]["87"]
fewer = {"upper+lower": ("upper", "lower", "one"), "upper": ("one",), "lower": ("one",), "second": ("one",)}
pairs = [(case, case.rsplit(" ", 1)[0] + " " + less) for case in s for less in fewer.get(case.rsplit(" ", 1)[1], ()) if case.rsplit(" ", 1)[0] + " " + less in s]
worse = {"%s against %s" % (a, b): round(s[a]["n"] / s[b]["n"], 3) for a, b in pairs if s[a]["n"] > 1.1 * s[b]["n"]}
report("a further tone lowers the estimate of the search or leaves it within 10 percent", not worse, "%d pairs of searches" % len(pairs) if not worse else str(worse))
ratio = np.array([r["n_window"] / r["estimate"] for r in c.values()])
report("the moving clouds lie within a factor of two of the estimate", (np.abs(np.log(ratio)) < np.log(2)).all(), "ratios from %.2f to %.2f over %d clouds" % (ratio.min(), ratio.max(), len(ratio)))
a, b = c["D1 F'2 one"], c["D1 F'2 second"]
report("the second probe cools the clock pair of the D1 line further, by more than three standard errors", a["n_window"] - b["n_window"] > 3 * np.hypot(a["sem_window"], b["sem_window"]), "%.4f and %.4f, +- %.4f" % (a["n_window"], b["n_window"], np.hypot(a["sem_window"], b["sem_window"])))
q = d["across"]["87"]
wide = lambda case: float(np.ptp(np.array(q[case]["r_um"])[np.array(q[case]["cooling"]) > 0.25 * max(q[case]["cooling"])]))
report("one channel of the D2 line cools over more than twice the distances of one of the D1 line", wide("D2 F'2 one") > 2 * wide("D1 F'2 one"), "above a quarter of the largest rate over %.1f and %.1f um" % (wide("D2 F'2 one"), wide("D1 F'2 one")))
if "paths" in d:
    f = d["paths"]["87"]["followed"]
    gap = {line: float(np.abs(np.subtract(g["closed_kHz"], g["whole_kHz"])).max()) for line, g in f.items()}
    report("Eq. (34.1) gives the narrow resonance within 3 percent of the axial frequency on both lines", max(gap.values()) < 0.03 * f["D2"]["axial_kHz"], ", ".join("%s %.0f kHz" % q for q in gap.items()))
if "asked" in d:
    from core import narrow
    q = d["asked"]["87"]
    off = lambda rows, line, p: [narrow.counted(r["terms"]) - narrow.asked(r["terms"], p) for r in rows if r["name"].startswith(line)]
    rms = lambda v: float(np.sqrt(np.mean(np.square(v))))
    two, one, p_e = off(q["rows"], "D2", q["edge"]["p"]), off(q["rows"], "D1", q["edge"]["p"]), q["edge"]["p"]
    report("the optimized lights of the D2 line give the shift of Eq. (34.2) with a standard deviation below 0.05 of the axial frequency, and each within 0.1", rms(two) < 0.05 and max(map(abs, two)) < 0.1, "%.3f, at most %.2f, and %.2f on the D1 line" % (rms(two), max(map(abs, two)), rms(one)))
    report("their narrow resonance meets the sideband at the edge within 0.06 of the axial frequency", max(map(abs, two)) * (1 - p_e) < 0.06, "at most %.3f" % (max(map(abs, two)) * (1 - p_e)))
    deep = rms([v for e in q["depths"] for v in off(e["rows"], "D2", e["edge"]["p"])])
    report("the lights of the D2 line in the other depths have the shift with a standard deviation below 0.12", deep < 0.12, "%.2f" % deep)
    at = [r["rms"] for r in q["shares"]]
    report("no other share of the time brings the lights of the D2 line closer to Eq. (34.2) by more than a tenth", min(at) > 0.9 * rms(two), "smallest %.3f at %g" % (min(at), q["shares"][int(np.argmin(at))]["share"]))
if "closer" in d:
    rows = sorted(d["closer"]["rows"], key=lambda r: r["circular"])
    line, best = next(r for r in rows if r["circular"] == 0), min(rows, key=lambda r: r["n"])
    report("in linear lattice light the shift of the stretched pair of 85Rb exceeds Eq. (34.2), and the lowest estimate lies nearer to it", line["counted"] - line["asked"] > 0.1 and abs(best["counted"] - best["asked"]) < 0.6 * (line["counted"] - line["asked"]), "%+.2f, and %+.2f at a circular part of %g" % (line["counted"] - line["asked"], best["counted"] - best["asked"], best["circular"]))
    report("the estimate rises on both sides of its lowest value over the circular part", 0 < rows.index(best) < len(rows) - 1, "lowest at %g, inside %g to %g" % (best["circular"], rows[0]["circular"], rows[-1]["circular"]))
if "on_axis" in d:
    rows = {r["name"]: r for r in d["on_axis"]["rows"]}
    report("the light that is best for an atom at rest on the axis cools it below the light of the cloud", all(r["rest"] < r["rest_in_the_light_of_the_cloud"] for r in rows.values()), "%d configurations" % len(rows))
    report("the moving cloud stays above this atom in the same light", all(r["n_window"] - 3 * r["sem_window"] > r["rest"] for r in rows.values()), ", ".join("%.3f over %.4f" % (r["n_window"], r["rest"]) for r in rows.values()))
if "followed" in d and "terms" in d["followed"]["87"]["D1 F'2 one"]["shifting tone"]:
    g = d["followed"]["87"]["D1 F'2 one"]["shifting tone"]["terms"]
    report("with the shifting tone Eq. (34.1) gives the maximum of the spectrum within 5 kHz", np.abs(np.subtract(g["closed_kHz"], g["whole_kHz"])).max() < 5.0, "%.1f kHz" % np.abs(np.subtract(g["closed_kHz"], g["whole_kHz"])).max())
if "again" in d:
    q = [abs(r["second"][-1] / r["core"][-1] - 1) for rows in d["again"]["87"]["rows"].values() for r in rows]
    report("the independent program gives <n> of a held atom within ten percent, with the shifting tone and without it", max(q) < 0.10, "largest difference %.0f percent" % (100 * max(q)))
if "one_laser" in d:                                         # the light of chapter 14 with one EOM: the narrow resonance at three distances from the axis, against the stored one
    from core import optima, optimize as O, spectrum
    off, lights = [], {r["name"]: r["y"] for r in O.load(os.path.join(os.path.dirname(HERE), "14_polarization", "results"), "equal.json")["rows"] if r["extinction_dB"] is None}
    for name, q in d["one_laser"]["87"].items():
        problem, x = optima.point(name, lights[name])
        for k in (0, len(q["r_um"]) // 2, -1):
            f = spectrum.in_cloud(problem, x, q["r_um"][k])
            off.append(max(abs(1e3 * v / (2 * np.pi) - q[key][k]) for v, key in ((f.peak()[0], "resonance_kHz"), (f.narrow()[1], "width_kHz"), (f.sideband, "sideband_kHz"))))
    report("the narrow resonance in the light of one laser recomputes to the stored one", max(off) < 1e-3, "largest difference %.1e kHz at %d points" % (max(off), len(off)))
outside = []
for case, r in s.items():
    lower, upper = run.bounds(*case.split(" ", 1))
    outside += [(case, i) for i in (0, 1, 2, 3) if not lower[i] < r["x"][i] < upper[i]]
report("the settings of the pair lie inside their bounds", not outside, "%d searches" % len(s) if not outside else str(outside))
chapter.refinement(HERE, plots.page_content())
finish()
