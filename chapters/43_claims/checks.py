"""The checks of chapter 43, on the results that exist: the speeds of the Brillouin zones, the pulses against the formulas of Rabi and of Landau and Zener, the uncertainty against simulated counts and the pages and figures.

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
from core import band_mapping as B, chapter, trap             # noqa: E402
from core.checks import finish, report                        # noqa: E402
import plots                                                  # noqa: E402
import run                                                    # noqa: E402

d = plots.load()
if "mapping" in d:
    edges = np.array(d["mapping"]["edges"])
    v2 = (0.5 * (edges[1:] + edges[:-1])) ** 2
    H = np.array(next(r["histogram"] for r in d["mapping"]["rows"] if (r["time_us"], r["T_uK"]) == (5000.0, None)))
    ratio = [float(H[n] @ v2) / (n ** 2 + n + 1 / 3) for n in range(4)]
    report("after 5 ms on the axis the level n fills the zone n + 1: its mean square speed is n^2 + n + 1/3 within two percent", max(abs(x - 1) for x in ratio) < 0.02, "ratios %s" % np.round(ratio, 4).tolist())
fine, coarse = [B.beyond(0, 1.2, time_us=2000.0, quasimomenta=12, step_us=s) for s in (0.5, 1.0)]
report("half the time step changes the share of n = 0 beyond 1.2 recoils by less than 1e-5", abs(fine - coarse) < 1e-5, "%.6f and %.6f" % (fine, coarse))
steps = int(2000.0 / B.CORE_STEP_US)
v, w = B.along(B.exponential((np.arange(steps) + 0.5) / steps), 2, 80)
one, other = [float(w[0][np.abs(v) > c].sum()) for c in (1.0, 1.2)], [B.beyond(0, c, time_us=2000.0) for c in (1.0, 1.2)]
report("the program for the moving atoms agrees with the diagonalization in every step for an atom on the axis", abs(one[0] - other[0]) < 1e-3 and abs(one[1] - other[1]) < 1e-3, "%s and %s" % (np.round(one, 5).tolist(), np.round(other, 5).tolist()))
f, T = 0.7, 1000.0                                            # kHz and us
turned = abs(float(B.transferred(0.0, f, T)) - np.sin(1e-3 * np.pi * f * 0.42 * T) ** 2)
f, T, w = 1.0, 6000.0, 80.0
zener = 1 - np.exp(-np.pi ** 2 * f ** 2 * 1e-3 * T / w)
moved = float(np.mean(B.transferred(np.linspace(-8, 8, 33), f, T, w)))
report("a pulse on resonance turns the atom by the area of its envelope, and a sweep of constant rate moves the share of Landau and Zener", turned < 1e-5 and abs(moved / zener - 1) < 0.02, "%.1e, %.4f against %.4f" % (turned, moved, zener))
D, a2 = B.displaced(4, 1.0, 0.1), (0.1 / (4 * trap.lamb_dicke(wavelength_nm=1064.0))) ** 2
report("a step of the lattice keeps the atoms in the site and agrees with a displaced harmonic oscillator", abs(D.sum(axis=1) - 1).max() < 1e-6 and abs(D[0, 0] / np.exp(-a2) - 1) < 0.01, "1 - D00 = %.4f and %.4f" % (1 - D[0, 0], 1 - np.exp(-a2)))
P, even = run.tail(0.03, 0.973), np.array([[0.0, 0.3, 0, 0, 0, 0], [0.0, 0.0, 0.7, 0.7, 0.7, 0.7]])          # two windows that count one group of levels each
M = run.moved(run.STEP_RAD)
wide = np.concatenate([even, np.repeat(even[:, -1:], M.shape[1] - 6, axis=1)], axis=1)
got = run.solved(wide @ (P @ M[:6]) / (even @ P), M)
report("Eq. (43.2) returns the share of the excited atoms when each window counts one group of levels", abs(got / (1 - P[0]) - 1) < 0.01, "%.5f against %.5f" % (got, 1 - P[0]))
if "known" in d:
    over = [q["over"]["exact"] for q in d["known"]["rows"] if q["cloud"] == "design to build now"]
    report("steps of 0.1, 0.2 and 0.3 rad give the share of the excited atoms within three percent", max(abs(x - 1) for x in over) < 0.03, "%s times the true one" % np.round(over, 3).tolist())
if "limits" in d and "reading" in d:
    r, rng, N = d["reading"]["rows"][0], np.random.default_rng(1), 1e5
    a, b, _ = run.SHARES
    c, dark = sum(r["counts"]) * (1 - r["background"]) / r["P1"], d["limits"]["scattered"] + sum(q[0] for q in d["reading"]["counted"])
    seen, back = rng.binomial(int(a * N), c * r["P1"] + dark, 20000) / (a * N), rng.binomial(int(b * N), dark, 20000) / (b * N)
    got, said = float(np.std((seen - back) / c)) / r["P1"], run.uncertainty(r["P1"], N, c, dark, 0.0)
    report("the uncertainty of the counting agrees with simulated counts within three percent", abs(got / said - 1) < 0.03, "%.4f against %.4f" % (got, said))
if "order" in d:
    q = d["order"]
    said = 2 * q["noise"] / np.sqrt(q["runs"])
    report("without drifts the error of the difference is that of the counting", all(abs(x / said - 1) < 0.05 for x in q["rms"]["counting"].values()), "%s against %.5f" % (np.round(list(q["rms"]["counting"].values()), 5).tolist(), said))
if "tone" in d:
    still, probe = (run.toned_light(None, 0, 60.0, x)[1]["tones"] for x in (0.0, 50.0))
    over = [r["n_window"] / r["n"] for r in d["tone"]["rows"] if "n_window" in r]
    report("a step of the probe leaves the power of every tone as it is, and the clouds with the further tone end at 0.9 to 1.3 times the estimate", max(abs(a["rabi0_MHz"] - b["rabi0_MHz"]) for a, b in zip(still, probe)) < 1e-9
           and 0.9 < min(over) and max(over) < 1.3, "clouds over estimate %s" % np.round(over, 2).tolist())
if "free" in d:
    rows, p = d["free"]["rows"], plots.O.load(run.folder(34), "asked.json")["87"]["edge"]["p"]
    left, tuned = [r["terms"]["others_kHz"] / r["terms"]["axial_kHz"] for r in rows], [r["terms"]["delta_eff_kHz"] / r["terms"]["axial_kHz"] for r in rows]
    a = [p / (1 + r["terms"]["moved_MHz"] / r["terms"]["Delta_MHz"] * (1 - p)) for r in rows]
    asked, held = [(x - np.sqrt(p)) / (1 - x) for x in a], {r["extinction_dB"]: r["n"] for r in d["tone"]["rows"] if r["target"] == 0.0 and not r["rest"]}
    report("the light searched while the tone cancels S lies below that of the design with this tone, and its tones stand within 0.1 omega_z of the detuning that Eq. (34.2) gives for S = 0", max(map(abs, left)) < 0.01 and all(r["n"] < held[r["extinction_dB"]] for r in rows)
           and all(abs(x - y) < 0.1 for x, y in zip(tuned, asked)), "S / omega_z %s, delta_eff / omega_z %s for %s" % (np.round(left, 4).tolist(), np.round(tuned, 2).tolist(), np.round(asked, 2).tolist()))
chapter.refinement(HERE, plots.page_content())
finish()
