"""The checks of chapter 33: the lines against the ground splitting and the tables, the spectrum of the vapor, the sums of the drives against the tones, the lock, the drives against the range of the modulators, the power at hand, the light
left by an electro-optic modulator, the noise of the drives against a simulation of the dark state, and the pages and figures (core.chapter.refinement).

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
from core import aom, chapter                                 # noqa: E402
from core.checks import finish, report                        # noqa: E402
import plots                                                  # noqa: E402

d = plots.load(*plots.FILES)
MEASURED = {"85": 3035.732439, "87": 6834.682610904}                  # MHz, the ground splittings of the references of core/constants.py
CLOSED_MHZ = {"85": -1164.684, "87": -2291.170}                      # MHz, F = I + 1/2 -> F' = I + 3/2 from the center of the D2 line of 85Rb, from the tables of D. A. Steck
apart = [abs(plots.splitting(d, iso, line) - f) for iso, f in MEASURED.items() for line in ("D1", "D2")]
off = [abs(max(plots.levels(d, iso, plots.GROUND[iso][0])) - f) for iso, f in CLOSED_MHZ.items()]
report("the lines of the two ground levels lie the ground splitting apart, and the closed transitions stand at the frequencies of the tables", max(apart) < 2e-6 and max(off) < 0.2, "within %.1e and %.3f MHz" % (max(apart), max(off)))
# the vapor: the peaks of the spectrum against the lines, the two polarizations, and the absorption without the pump against the abundances
s = d["vapor"]["lines"]["D2"]
nu, signal = np.array(s["MHz"]), np.array(s["bare"]) - np.array(s["pumped"])
strong = [q for q in s["features"] if q["height"] > 0.3]
peaks = [abs(nu[k := np.argmax(np.where(np.abs(nu - q["MHz"]) < 8, signal, -np.inf))] - q["MHz"]) for q in strong]
report("the strong signals of the vapor peak at the lines and crossover resonances", max(peaks) <= 2.0, "%d of them within %.1f MHz" % (len(strong), max(peaks)))
bare = np.array(s["bare"])
between, area = 0.5 * (CLOSED_MHZ["85"] + CLOSED_MHZ["87"]), lambda y: float(np.sum(0.5 * (y[1:] + y[:-1]) * np.diff(nu)))
ratio = area(np.where(nu < between, bare, 0)) / area(np.where((nu > between) & (nu < 0), bare, 0))
want = 0.2783 * 5 / 8 / (0.7217 * 7 / 12)
report("the absorption of 87Rb, F = 2 over that of 85Rb, F = 3 follows the abundances and the sublevels", abs(ratio / want - 1) < 0.05, "%.3f and %.3f" % (ratio, want))
gap, locked, drives, enough = [], [], [], []
for iso, q in d["plan"].items():
    for case, c in q.items():
        for name, r in c["tones"].items():
            g = c["gigahertz"][r["arm"]]
            gap.append(abs(c["laser"] + g["sign"] * g["passes"] * g["drive"] + r["order"] * r["passes"] * r["drive"] - r["MHz"]))
            a, b = (aom.CLASSES if case.startswith("D2") else aom.FAR_CLASSES)[r["kind"]]
            drives.append(min(r["drive"] - a, b - r["drive"]) * r["passes"])
            enough += [1e9 * plots.at_hand_W(c, name) / r["power_nW"]] if case.startswith("D2") else []
        line = next(v for v in d["vapor"]["lines"][case.split()[0]]["features"] if [v["isotope"], v["F"], v["excited"]] == c["lock"])
        locked.append((abs(c["laser"] + c["cell_MHz"] - line["MHz"]), line["height"]))
report("the laser and the passes add up to every tone, with every drive a margin inside the range of its modulator", max(gap) < 1e-6 and min(drives) >= aom.MARGIN_MHZ - 1e-6, "within %.1e MHz, a margin of %.1f MHz" % (max(gap), min(drives)))
report("the laser of every plan stands at a line with a fifth of the strongest signal or more", max(a for a, _ in locked) < 1e-6 and min(h for _, h in locked) >= 0.2, "%d plans, the lowest at %.2f" % (len(locked), min(h for _, h in locked)))
fewest = {iso: sorted(v["modulators"] for v in max((f for k, f in q.items() if k.startswith("D2")), key=lambda f: len(f["cases"]))["best"]) for iso, q in d["layouts"].items()}
report("one reference alone takes the fewest modulators for each isotope", all(v[0] < v[1] for v in fewest.values()), str({k: v[:2] for k, v in fewest.items()}))
report("the laser has a thousand times the power that every tone of the D2 line needs", min(enough) > 1000, "%.0f times" % min(enough))
w = d["leftover"]["87"]
far = [abs(c["n"]["0"][w["offsets_MHz"].index(f)] / c["alone"] - 1) for c in w["cases"].values() for f in (-100, 100)]
report("light of the laser left in the arm of an electro-optic modulator changes the estimate by less than 2 percent at drives 100 MHz from the ground splitting", max(far) < 0.02, "%.1f percent" % (100 * max(far)))
# a dark and a bright state, whose amplitude the noise of the phase drives with theta dphi/dt: the photons against Eq. (A33.1). The noise is white up to 1.25 MHz, half of the rate of the steps
theta, bright, width, dt, steps, many, noise_dB = 0.08, 2 * np.pi * 0.33, 2 * np.pi * 0.02, 0.4, 20000, 400, -90.0          # rad/us, us
rng, c, photons = np.random.default_rng(33), np.zeros(many, complex), 0.0
sigma = np.sqrt(10 ** (noise_dB / 10) * 1e6 / dt)                      # of the phase in each step, for the two-sided density in rad^2/Hz
turn, before = np.exp(-(1j * bright + 0.5 * width) * dt), rng.normal(0, sigma, many)
for _ in range(steps):
    now = rng.normal(0, sigma, many)
    c, before = c * turn + theta * (now - before), now
    photons += width * dt * np.mean(np.abs(c) ** 2)
rate, want = photons / (steps * dt * 1e-6), aom.scattered_per_s(theta, 330.0, noise_dB)
report("the photons from the noise of the phase follow Eq. (A33.1)", abs(rate / want - 1) < 0.1, "%.1f and %.1f per second" % (rate, want))
chapter.refinement(HERE, plots.page_content())
finish()
