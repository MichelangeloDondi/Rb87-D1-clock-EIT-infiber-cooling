"""The checks of chapter 40: the velocities after the release against closed forms, the pulse, the counting error against a simulation, C6 against a published fit, and the pages and figures.

    python checks.py
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, HERE)
import numpy as np                                            # noqa: E402
from core import chapter, constants as k, rydberg as RY, trap          # noqa: E402
from core.checks import finish, report                        # noqa: E402
import plots                                                  # noqa: E402
import run                                                    # noqa: E402

d = plots.load()
r = d["release"]
report("every distribution of the velocities is normalized", max(abs(c["norm"] - 1) for c in r["cases"].values()) < 2e-3, ", ".join("%.4f" % c["norm"] for c in r["cases"].values()))
v, b = np.linspace(-0.4, 0.4, 64001), 0.5
P = (1 - b) * b ** np.arange(60)
f = run.zones(P, v)
T, closed = k.MASS * np.sum(f * v ** 2) / np.sum(f) / k.KB, k.MASS * run.V_LATTICE ** 2 / 3 * (1 + 4 * b + b * b) / (1 - b) ** 2 / k.KB
report("the zones of a thermal distribution have the temperature of Eq. (A40.2)", abs(T / closed - 1) < 0.01, "%.3f uK against %.3f uK" % (1e6 * T, 1e6 * closed))
w = 2 * np.pi * 1e3 * trap.axial_frequency_kHz()
f = run.velocities(np.array([[1.0]]), np.array([0.0]), v)
report("the ground level on the axis has the zero-point velocity", abs(np.sqrt(np.sum(f * v ** 2) / np.sum(f)) / np.sqrt(k.HBAR * w / (2 * k.MASS)) - 1) < 1e-3, "%.2f mm/s" % (1e3 * np.sqrt(np.sum(f * v ** 2) / np.sum(f))))
rng, n, N = np.random.default_rng(40), 0.03, 20000
counts = rng.binomial(N, n / (1 + n), 4000) / N
spread = np.std(counts / (1 - counts))
report("the counting error of <n> is that of Eq. (A40.4)", abs(spread / (np.sqrt(n / (1 + n) * (1 - n / (1 + n)) / N) * (1 + n) ** 2) - 1) < 0.05, "%.2e" % spread)
ratio = [a / c for a, c in zip(d["rydberg"]["c6_GHz_um6"], d["rydberg"]["fit_GHz_um6"])]
report("C6 of nS agrees with the published fit", max(abs(q - 1) for q in ratio) < 0.03, "ratios from %.3f to %.3f" % (min(ratio), max(ratio)))
report("the polarizability of 29S is that of the literature, 1.14 MHz / (V/cm)^2 in reference 6 of the README", abs(d["rydberg"]["polarizability_29"] / 1.14 - 1) < 0.1, "%.2f MHz / (V/cm)^2" % d["rydberg"]["polarizability_29"])
report("C6 does not change with a finer grid", abs(RY.overlap(60, "S1/2", 60, "P3/2", 0.005) / RY.overlap(60, "S1/2", 60, "P3/2") - 1) < 1e-3, "%.1f a0" % RY.overlap(60, "S1/2", 60, "P3/2"))
chapter.refinement(plots.HERE, plots.page_content())
finish()
