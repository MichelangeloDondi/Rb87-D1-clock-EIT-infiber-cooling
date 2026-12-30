"""The checks of chapter 39, on the results that exist: the light shift of the clock pair in linear and in circular light, the three published measurements, the memory against a closed form for a harmonic
guide, the clouds and the pages and figures.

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
from core import chapter, constants as k, polarizability as P, storage as ST, structure as S, trap          # noqa: E402
from core.checks import finish, report                        # noqa: E402
import plots                                                  # noqa: E402

d = plots.load()
clock, U = ((1, -1), (2, 1)), trap.depth_MHz()
eps = S.hyperfine_polarizability(2) - S.hyperfine_polarizability(1)
report("the light shift of the clock pair in linear light is the depth times the difference of the two polarizabilities", abs(ST.pair_shift(clock, 3.229, U) / (-1e3 * U * eps) - 1) < 0.01,
       "%.1f Hz against %.1f Hz" % (1e3 * ST.pair_shift(clock, 3.229, U), -1e6 * U * eps))
report("reversing the field and the sense of the light together changes nothing", abs(ST.pair_shift(((1, 1), (2, -1)), -3.229, U, -1.0) - ST.pair_shift(clock, 3.229, U, 1.0)) < 1e-6, "%.2f Hz" % (1e3 * ST.pair_shift(clock, 3.229, U, 1.0)))
q = P.circular("5p3/2", 1064.0)
a = P.sum_over_states(1064.0)
parts = [a.P32 + P.vector("5p3/2", 1064.0) * m / 1.5 - 0.5 * a.P32_tensor * (3 * m * m - 3.75) / 3 for m in (-1.5, -0.5, 0.5, 1.5)]
report("the sums over states of the sublevels of 5P3/2 in circular light are their scalar, vector and tensor parts", max(abs(x / y - 1) for x, y in zip(parts, (q[m] for m in (-1.5, -0.5, 0.5, 1.5)))) < 0.01,
       ", ".join("%.0f" % v for v in q.values()))
s = d["shifts"]["published"]
report("the model leaves as little of the shift at 806 nm as measured, within twice the error", abs(100 * s["model_ratio"] - (100 - s["reduction_percent"])) < 2 * s["error_percent"], "%.1f percent against %.0f +- %.0f" % (
    100 * s["model_ratio"], 100 - s["reduction_percent"], s["error_percent"]))
e = d["published"]["interferometer"]
lower = d["published"]["interferometer, 77 uK"]
report("the contrast of the interferometer in a fiber falls as measured, within 20 percent at the temperature of the paper and within its error at 77 uK", abs(e["model_ms"] / e["measured_ms"] - 1) < 0.20 and abs(lower["model_ms"] - e["measured_ms"]) < e["error_ms"],
       "%.2f and %.2f ms against %.1f +- %.1f ms" % (e["model_ms"], lower["model_ms"], e["measured_ms"], e["error_ms"]))
# in a harmonic guide the mean potential energy of an atom is half its energy E, and P(E) ~ E exp(-E / k_B T), so that |<exp(i phi)>|^2 = 1 / (1 + (w t)^2)^2 with w = 2 pi eps k_B T / 2h. A cold cloud tests it
T = 10.0
o = ST.Orbits("default", 2000, 14000.0, T_uK=T)
w, t = np.pi * 1e6 * U * eps * T / trap.depth_uK(), o.times_us * 1e-6
C, i = np.abs(np.exp(1j * o.phases(clock, 3.229)) @ o.weights) ** 2, int(np.argmin(np.abs(o.times_us * 1e-6 - 0.5 / w)))
report("a cloud at 10 uK loses its coherence as in a harmonic guide", abs(C[i] - (1 + (w * t[i]) ** 2) ** -2) < 0.05, "%.3f against %.3f after %.1f ms" % (C[i], (1 + (w * t[i]) ** 2) ** -2, 1e3 * t[i]))
c = d["storage"]["cases"]
report("circular light at the field without a shift keeps the pulse at least 50 times longer than linear light", not c["circular, still field"]["useful_us"] < 50 * c["linear"]["useful_us"], "%.1f ms against %.2f ms" % (
    1e-3 * c["circular, still field"]["useful_us"], 1e-3 * c["linear"]["useful_us"]))
if "clouds" in d:
    low = min(r["home"] for r in d["clouds"]["rows"] if r["extinction_dB"] is None)
    report("every cloud in pure light ends in |1,-1>", low > 0.9, "at least %.3f of the atoms" % low)
chapter.refinement(plots.HERE, plots.page_content())
finish()
