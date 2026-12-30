"""The checks of chapter 38, on the results that exist: a ramp of zero against constant light, the number of intervals, the gain of the ramps in the clouds, the state of the atoms through a change of the light,
and the pages and figures (core.chapter.refinement).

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
from core import chapter, free as F, level_rates as LR, ramps as R          # noqa: E402
from core.checks import finish, report                        # noqa: E402
import plots                                                  # noqa: E402

d = plots.load()
s = d["searches"]["D2 stretched"]["default"]
p, x = F.problem(F.stretched(), "D2"), np.array(s["constant"]["x"])
one = LR.Estimate(p, x, **F.COARSE).mean()
got = R.mean(p, x, R.Ramp(np.zeros(len(x))), **F.COARSE)
report("the estimate with a ramp of zero is that of constant light", abs(got / one - 1) < 1e-6, "%.6f and %.6f" % (got, one))
parts = R.Ramp(np.array(s["ramp"]["a"]), tau_ms=s["ramp"]["tau_ms"]).parts(p, s["ramp"]["x"])
middle = np.sum(np.diff(R.EDGES_MS)[:, None] * np.array([y for _, y in parts]), axis=0) / R.EDGES_MS[-1]
tau, T = s["ramp"]["tau_ms"], R.EDGES_MS[-1]
want = np.array(s["ramp"]["x"]) + np.array(s["ramp"]["a"]) * tau / T * (1 - np.exp(-T / tau))
report("the intervals keep the mean of the program over the cooling", np.allclose(middle, want, rtol=1e-9), "")
c = d["clouds"]
gain = {k: 1 - c[k[0]][k[1] + ", ramp"]["n_window"] / c[k[0]][k[1] + ", constant"]["n_window"] for k in [(a, b) for a in c for b in plots.STARTS] if k[1] + ", ramp" in c[k[0]] and k[1] + ", constant" in c[k[0]]}
report("every ramp lowers the <n> of its cloud, apart from that of the two probes, which the page names", all(v > 0 for k, v in gain.items() if k[0] != "D1 two probes"), ", ".join("%s %s: %.0f percent" % (k + (100 * v,)) for k, v in gain.items()))
if "tests" in d:
    t = d["tests"]
    for case in ("D2 stretched", "D2 clock"):
        a, b, e, f = (t[case][k] for k in ("zero", "constant", "fine", "ramp"))                  # with the same atoms
        far = lambda q, r: abs(q["n_window"] - r["n_window"]) / np.hypot(q["sem_window"], r["sem_window"])
        report("%s: the clouds with a ramp of zero agree with constant light" % case, far(a, b) < 3, "%.5f and %.5f" % (a["n_window"], b["n_window"]))
        report("%s: the clouds with twice the number of intervals agree" % case, far(e, f) < 3, "%.5f and %.5f" % (e["n_window"], f["n_window"]))
    worst = max(abs(r["intervals_16"] / r["intervals_8"] - 1) for r in t["estimate"])
    report("twice the number of intervals changes no estimate by more than 10 percent", worst < 0.1, "%.1f percent" % (100 * worst))
chapter.refinement(HERE, plots.page_content())
finish()
