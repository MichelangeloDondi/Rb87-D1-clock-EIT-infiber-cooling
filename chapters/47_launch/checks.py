"""The checks of chapter 47, on the results that exist: the light behind the iris against the bound of a free shape, the share in LP11 against the displacement, the center of the light against Eq. (A47.5), the clouds
against the estimate, and the pages and figures (core.chapter.refinement).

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
import plots                                                  # noqa: E402
import run                                                    # noqa: E402
from core import chapter, launch as L                         # noqa: E402
from core.checks import finish, report                        # noqa: E402

d = plots.load()
q = d["optics"]
best = min(q["sizes"], key=lambda r: r["outside"])
report("the iris of the clouds lies within one percent of the best radius", abs(best["size"] - 1) < 0.011, "%.2f" % best["size"])
rule = 0.61 * 0.78024e-3 * run.FOCAL_MM / (1e-3 * plots.A_UM)                             # mm
report("the iris has the radius 0.61 lambda f / a within one percent, and the beam 1.5 times this radius", abs(q["iris_mm"] / rule - 1) < 0.01 and abs(q["beam_mm"] / q["iris_mm"] - 1.5) < 0.001, "%.3f and %.3f mm, beam %.3f mm" % (q["iris_mm"], rule, q["beam_mm"]))
small, large = (min(q["sizes"], key=lambda r: abs(r["size"] - s))["LP02"] for s in (0.97, 1.03))
report("an iris 3 percent too small leaves less than 0.01 percent of the light in LP02, and one 3 percent too large more than 0.2", small < 1e-4 and large > 2e-3, "%.4f and %.3f percent" % (100 * small, 100 * large))
report("the iris leaves less than a sixth of the light that a Gaussian beam puts outside LP01", best["outside"] < q["gaussian"]["outside"] / 6, "%.3f against %.3f percent" % (100 * best["outside"], 100 * q["gaussian"]["outside"]))
X, Theta = (v / (2 * np.sqrt(0.01 * 0.99)) for v in plots.center_amplitudes(0.01))          # um and mrad
k = 2 * np.pi / 0.78024                                                                # 1/um
for name, key, law in (("focus", "um", (1e-3 * k * Theta) ** 2), ("tilt", "mrad", (1e-3 * k * X) ** 2)):
    one = next(r for r in q[name] if r[key] == 1.0)
    report("the share in LP11 follows Eq. (A47.3) within 5 percent, %s of 1 %s" % (name, key), abs(one["LP11"] / law - 1) < 0.05, "%.4f and %.4f percent" % (100 * one["LP11"], 100 * law))
worst = max(abs(plots.centers(plots.two_modes(0.01, f)) - plots.center_amplitudes(0.01)[0] * np.cos(f)) for f in (0.0, 1.0, 2.0, 3.0))
report("the center of the light follows Eq. (A47.5)", worst < 2e-3, "largest difference %.1e um" % worst)
slope = lambda f, way: (plots.centers(plots.two_modes(0.01, f, way)) - plots.centers(plots.two_modes(0.01, f, -way))) / (2 * way)          # um per mm, or mrad
worst = max(abs(slope(f, 0.02) - plots.center_amplitudes(0.01)[1] * np.sin(f)) for f in (0.5, 1.5, 2.5, 4.0))
report("the way of the center along the fiber has the slope of Eq. (A47.6)", worst < 5e-3, "largest difference %.1e mrad" % worst)
wide = {r["radii"]: r["LP02"] for r in q["aperture"]}
report("an aperture of 2.5 times the radius of the returned light puts less than 0.01 percent into LP02", wide[2.5] < 1e-4, "%.4f percent, and %.3f percent at 1.5 times" % (100 * wide[2.5], 100 * wide[1.5]))
grown = [np.sqrt(r["rms"] ** 2 - q["width"][0]["rms"] ** 2) - r["mrad"] for r in q["width"]]
report("the width of the far field follows Eq. (A47.7) within one percent", max(abs(v) for v in grown) < 0.05, " ".join("%.3f" % v for v in grown) + " mrad")
guided = [r["LP01"] / (1 - r["outside"]) for r in q["focus"]]
core = {r["um"]: r["core"] / q["scan"][0]["core"] for r in q["scan"]}
report("the light that falls into the core equals that in all modes for a focus beside the axis", max(abs(g / guided[0] - core[r["um"]]) for g, r in zip(guided, q["focus"]) if r["um"] in core) < 1e-3, "%.5f and %.5f at 3 um" % (guided[-1] / guided[0], core[3.0]))
light = L.Light(L.launched(run.EDGE, run.RADIUS, 1.0), run.LENGTHS_MM[0])
back = L.Light(L.launched(run.EDGE, run.RADIUS, 1.0), run.LENGTHS_MM[0] + 1e-9)
report("behind a cat's eye the two beams have the same center at the end of the fiber", abs(plots.centers(light) - plots.centers(back)) < 1e-4, "%.3f um" % plots.centers(light))
if "centered" in d:
    c = d["centered"]
    report("behind an iris 3 percent too large the estimate without LP02 lies within 15 percent of that for LP01 alone", abs(np.max(c["without_02"][1]) / plots.alone() - 1) < 0.15, "%.4f against %.4f" % (np.max(c["without_02"][1]), plots.alone()))
    report("for every length the iris gives a colder cloud than Gaussian beams", all(a["n_window"] < b["n_window"] for a, b in zip(plots.on_axis(d), c["Gaussian"])), "%d lengths" % len(c["Gaussian"]))
    P0 = [r["P0"] for r in c["iris"]]
    report("behind the irises the share of the trapped atoms in n = 0 is the same for the five lengths within 0.5 percent", max(P0) - min(P0) < 0.005, "%.4f to %.4f" % (min(P0), max(P0)))
    (a, ea), (b, eb) = plots.average(plots.on_axis(d)), plots.average(c["iris"])
    report("on the axis the clouds of the two programs agree within three standard errors", abs(a - b) < 3 * np.hypot(ea, eb), "%.4f +- %.4f and %.4f +- %.4f" % (a, ea, b, eb))
if "displaced" in d:
    s = d["displaced"]
    e = {(r["um"], length): v for r in s["rows"] if r["image"] == run.IMAGES[0] for length, v in zip(s["lengths_mm"], r["estimates"])}
    ratio = [r["n_window"] / e[r["um"], r["length_mm"]] for r in s["clouds"]] + [s["tests"]["equal_cloud"]["n_window"] / s["tests"]["equal"][-1]]
    report("the clouds on the axis and beside it lie within 40 percent of the estimate", max(abs(v - 1) for v in ratio) < 0.4, "%.2f to %.2f" % (min(ratio), max(ratio)))
chapter.refinement(HERE, plots.page_content())
finish()
