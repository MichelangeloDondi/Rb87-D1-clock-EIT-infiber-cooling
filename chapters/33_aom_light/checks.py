"""The checks of chapter 33: the lines against the ground splitting, the sums of the drives against the tones, the lock of one arm, the drives against the range of common modulators, the power at hand, the light
left by an electro-optic modulator, the noise of the drives against a simulation of the dark state, and the pages and figures (core.chapter.refinement).

    python checks.py
"""
import os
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
for iso, f in MEASURED.items():
    report("%s: twice the shift of an arm is the ground splitting on both lines" % plots.NAME[iso], all(abs(2 * plots.shift(d, iso, line) - f) < 2e-6 for line in ("D1", "D2")), "%.6f MHz" % (2 * plots.shift(d, iso)))
gap, locked, drives, power = [], [], [], []
for iso, q in d["plan"].items():
    for case, c in q.items():
        for name, r in c["tones"].items():
            low = name in ("control", "F = 2 repumper")
            start = c["lower"] if low else c["upper"]
            gap += [abs(c["laser"] + (-1 if low else 1) * c["passes"] * c["drive"] - start), abs(start + r["order"] * r["drive"] - r["MHz"])]
            drives += [r["drive"]] if case.startswith("D2") else []
            power += [r["power_nW"]] if case.startswith("D2") else []
        if c["lock"]:
            line = next(v["MHz"] for v in d["lines"][iso][case.split()[0]]["lines"] if v["F"] == c["lock"][0] and v["excited"] == c["lock"][1])
            locked.append(abs((c["lower"] if c["lock"][0] == plots.GROUND[iso][0] else c["upper"]) - line))
        elif case.startswith("D2"):
            locked.append(np.inf)
report("the laser and the passes of the modulators add up to every tone", max(gap) < 1e-6, "within %.1e MHz" % max(gap))
report("one arm of every plan of the D2 line stands at a line or a crossover resonance", max(locked) < 1e-6, "%d plans" % len(locked))
report("the tones of the D2 line take drives of common modulators", min(drives) > aom.COMMON_MHZ[0] - 1e-6 and max(drives) <= aom.COMMON_MHZ[1], "from %.0f to %.0f MHz" % (min(drives), max(drives)))
have = 1e9 * min(plots.at_hand_W(iso) for iso in ("85", "87"))
report("the laser has a hundred times the power that the strongest tone of the D2 line needs", have > 100 * max(power), "%.0f nW at hand, %.0f nW needed" % (have, max(power)))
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
