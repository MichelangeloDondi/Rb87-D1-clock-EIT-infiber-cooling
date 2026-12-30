"""The checks of chapter 29, on the results that exist: the rates against core.product_states, a static error in two descriptions, the growth with the noise, the mean depth of the atoms, and the pages
and figures (core.chapter.refinement).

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
from core import chapter, clouds as CL, ensemble as EN, optimize as O, product_states as PS, structure, trap          # noqa: E402
from core.checks import finish, report                        # noqa: E402
import plots                                                  # noqa: E402
import run                                                    # noqa: E402

d = plots.load(*plots.FILES)
if "rates" in d:
    report("the rates of Fig. 29.1 agree with those of core.product_states", plots.rates_gap(d) < 0.02, "within %.2g of the rate, among those above 10 1/s" % plots.rates_gap(d))
if "offsets" in d:
    q = plots.two_ways(d)
    report("a static error gives the clouds of chapter 17 in the phases of the ground sublevels too", q[-2][0] < 2 and q[-1][1] < 0.3,
           "three of four within %.1f standard errors, the last within %.0f percent" % (q[-2][0], 100 * q[-1][1]))
    rows = d["offsets"]["clouds"]["D2 tone"]
    report("D2, clock pair: an error of 30 mG leaves <n> within three standard errors", all(abs(r["difference"]) < 3 * r["difference_sem"] for r in rows[1:]),
           ", ".join("%+.4f +- %.4f" % (r["difference"], r["difference_sem"]) for r in rows[1:]))
if "white" in d:
    for name in run.STRETCHED:
        q = {round(1e6 * r["case"].get("white", 0.0)): r for r in d["white"]["clouds"][name]}
        ratio = q[100]["difference"] / q[50]["difference"]
        report("%s: <n> grows about with the square of the spectral density" % plots.SHORT[name], 2.5 < ratio < 5.5, "%.1f times more at twice the density" % ratio)
q = next(r for r in O.load(os.path.join(os.path.dirname(HERE), "13_second_drive", "results"), "final.json")["lines"]["D2"]["rows"] if r["name"].startswith("second tone"))
report("the mean depth of the sites after the cooling is that of run.MEAN_DEPTH", abs(plots.mean_depth(q["joint"]) - run.MEAN_DEPTH) < 0.02, "%.3f" % plots.mean_depth(q["joint"]))
chapter.refinement(HERE, plots.page_content())
finish()
