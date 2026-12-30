"""The checks of chapter 44, on the results that exist: the closed forms against the spectrum and the density matrix, the four-level atom against the known limit, the searches with a further tone against those without it, the
moving cloud against chapter 34, and the pages and figures (core.chapter.refinement).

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
from core import chapter, tripod as T                         # noqa: E402
from core.checks import finish, report                        # noqa: E402
import plots                                                  # noqa: E402
import run                                                    # noqa: E402

d = plots.load()
q = d["theory"]["closed"]
report("the closed form gives the narrow resonances within one percent of the axial frequency", all(abs(a - b) < 3.0 for r in q for a, b in zip(r["closed_kHz"], r["peak_kHz"])), "largest difference %.1f kHz" % max(abs(a - b) for r in q for a, b in zip(r["closed_kHz"], r["peak_kHz"])))
report("their widths agree within three percent, and the population of the density matrix within five", all(abs(a / b - 1) < 0.03 for r in q for a, b in zip(r["width_kHz"], r["half_kHz"])) and all(abs(x - 1) < 0.05 for r in q for x in r["density"]))
one = {r["MHz"]: r for r in d["theory"]["four"] if r["part"] == 0.0}
report("one control on the four-level atom gives the limit of the Lambda system, to which the recoil of the photons adds", all(1.0 < r["n"] / r["limit"] < 2.0 for r in one.values()), "ratios %s" % [round(r["n"] / r["limit"], 2) for r in one.values()])
a, b = (T.stationary(80.0, 0.75 * 0.301, 0.5 * 0.301, -0.301, axial=0.301, N=n)["n"] for n in (7, 9))
report("two more axial levels leave <n> of the four-level atom as it is", abs(a / b - 1) < 1e-3, "%.4e and %.4e" % (a, b))
if "share" in d:
    for MHz in run.SHARE_MHZ:
        rows = sorted((r for r in d["share"]["rows"] if r["MHz"] == MHz), key=lambda r: r["share"])
        report("at %g MHz every larger share of the second control heats 87Rb" % MHz, (np.diff([r["rubidium"] for r in rows]) > 0).all())
for file in ("rest", "moving"):
    if file in d:
        n = {(r["line"], r["kind"], r["MHz"]): r["n"] for r in d[file]["rows"]}
        worse = [k for k, v in n.items() if k[1] != "one" and v > 1.06 * n[k[0], "one", k[2]]]
        report("a further tone that the search may turn off leaves <n> of the %s atom within 6 percent or lowers it" % ("resting" if file == "rest" else "moving"), not worse, "%d searches" % len(n) if not worse else str(worse))
if "moving" in d:
    best = min(r["n"] for r in d["moving"]["rows"] if (r["line"], r["kind"]) == ("D1", "one"))
    known = run.found("D1 F'2 one")["n"]
    report("the best detuning of the moving cloud gives the estimate of chapter 34", abs(best / known - 1) < 0.10, "%.4f and %.4f" % (best, known))
if "several" in d:
    known = {r["kind"]: r["n"] for r in d["wide"]["rows"] if r["line"] == "D1"}
    known["one and shift"] = float(run.O.load(os.path.join(run.ROOT, "chapters", "34_cooling_channels", "results"), "shifting.json")["87"]["D1 F'2 one"]["alone, shifting tone"]["n"])
    known.update({k: known["one and shift"] for k in ("upper and shift", "probes and shift", "both controls and shift")}, **{"both controls": known["upper"]})
    below = [(r["name"], r["seed"], round(r["n"], 5)) for r in d["several"]["rows"] if r["n"] < 0.95 * known[r["name"]]]
    report("no search with more tones or from random settings ends more than 5 percent below the settings of the page", not below, "%d searches" % len(d["several"]["rows"]) if not below else str(below))
if "across" in d:
    v = plots.page_values(d)
    report("the maxima of the cooling rate lie on the branches of Eq. (A44.7) within 5 percent of the axial frequency", float(v["apart_one"]) < 15 and float(v["apart_upper"]) < 15, "within %s and %s kHz" % (v["apart_one"], v["apart_upper"]))
chapter.refinement(HERE, plots.page_content())
finish()
