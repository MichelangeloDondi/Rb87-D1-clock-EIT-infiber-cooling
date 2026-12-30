"""The checks of chapter 42, on the results that exist: the decay of a coherence with the jump operator of the beat, the mains at a small amplitude, the noise that a common laser leaves and the pages and figures.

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
from core import chapter, constants as C, level_rates as LR, structure as S          # noqa: E402
from core.checks import finish, report                        # noqa: E402
import plots                                                  # noqa: E402

d = plots.load()
# the ground sublevels alone, without light: the coherence of the clock pair decays at pi times the linewidth
n, width = len(S.STATES), 3.0
L = LR.dephased(LR.Matrices(np.zeros((n, n)), np.zeros((n, n)), [], (n, 1)), width)
a, b = S.STATES.index((1, -1)), S.STATES.index((2, 1))
rho = np.zeros((n, n), complex)
rho[a, b] = 1.0
back = -0.5 * (L.K @ rho + rho @ L.K) + sum(w * A @ rho @ A.conj().T for As, ws, Ms in L.channels for A in As for w in ws)
report("a beat of the linewidth w lets the coherence of the pair decay at pi w", abs(-back[a, b].real / (1e-3 * np.pi * width) - 1) < 1e-12, "%.5f per us against %.5f" % (-back[a, b].real, 1e-3 * np.pi * width))
if "beat" in d:
    q = d["beat"]
    for k in ("clock", "stretched"):
        w, x = np.array(q["widths_kHz"]), np.array(q[k])
        slope = [(x[i] - x[0]) / w[i] for i in (list(w).index(0.3), list(w).index(1.0))]
        report("%s pair: the rise of <n> is proportional to the linewidth below 1 kHz" % k, abs(slope[0] / slope[1] - 1) < 0.15, "%.2e and %.2e per kHz" % tuple(slope))
if "mains" in d:
    q = d["mains"]
    i = q["amplitudes_mG"].index(30.0)
    rise = np.mean(q["cancelled"][i]) / q["steady"] - 1
    report("with a tenth of 30 mG left the mean over the phases stays within two percent of the steady field", abs(rise) < 0.02, "%.1f percent" % (100 * rise))
if "common" in d:
    q = d["common"]
    f, w, x = q["lattice"]["f_Hz"], 10.0, 0.01
    small = 10 * np.log10(2 * np.pi * 1e3 * w * (x / C.C) ** 2)          # the limit of a short path
    report("the noise of a common laser has the limit 2 pi w (d / c)^2 for a short difference of the paths", abs(q["lattice"]["L"]["10"][q["paths_m"].index(x)] - small) < 0.01, "%.2f and %.2f dBc/Hz" % (q["lattice"]["L"]["10"][q["paths_m"].index(x)], small))
chapter.refinement(HERE, plots.page_content())
finish()
