"""The checks of chapter 40: the velocities after the release against closed forms, the pulse, the counting error against a simulation, and the pages and figures.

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
from core import chapter, constants as k, trap                # noqa: E402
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
w, n = d["sensing"]["shared"], d["sensing"]["n_cooled"]
want = (1 + n) * np.sqrt(2 * n / np.array(w["atoms"])) / 0.1
report("with one atom in each site the smallest rate of heating is that of Eq. (40.1)", np.allclose(w["alone"], want, rtol=5e-3), "%.4f and %.4f per second for %.0f atoms" % (w["alone"][0], want[0], w["atoms"][0]))
rng, count, rate, t = np.random.default_rng(41), 200000, 2.0, 0.05         # atoms that jump between the levels one by one, with half a partner in the site and intensity noise of two quanta per second
kick = np.cumsum(run.CO.after(200.0, levels=run.LEVELS), axis=0)
start = rng.geometric(1 / (1 + n), count) - 1
def followed(level, noise, steps=100):
    """the share of the atoms above the ground level after the time t"""
    level, dt = level.copy(), t / steps
    for _ in range(steps):
        up, down = (level + 1.0) * (level + 2) / 4 * noise * dt, level * (level - 1.0) / 4 * noise * dt
        u = rng.random(count)
        level = np.where(u < up, level + 2, np.where(u < up + down, level - 2, level))
        met = np.nonzero(rng.random(count) < 0.5 * w["collisions_per_s"] * dt)[0]
        level[met] = np.minimum((rng.random(len(met))[None] > kick[:, np.minimum(level[met], run.LEVELS - 1)]).sum(0), run.LEVELS - 1)
    return float(np.mean(level > 0))
G, P = w["collisions_per_s"] * (np.diff(kick, axis=0, prepend=0) - np.eye(run.LEVELS)) * 0.5 + rate * run.heating("intensity"), (n / (1 + n)) ** np.arange(run.LEVELS) / (1 + n)
got, want = followed(start, rate), 1 - (run.expm(G * t) @ P)[0]
report("the levels of Eq. (A40.5) with intensity noise and collisions are those of atoms that jump one by one", abs(got - want) < 4 * np.sqrt(want / count), "%.4f and %.4f of the atoms above the ground level" % (got, want))
cold = d["merit"]["lowered"]["transferred"][0]                # of the coldest cloud of Fig. 40.4, whose atoms fill the velocities up to one recoil evenly
u = np.linspace(0, run.V_LATTICE, 20001)
W, tau = np.hypot(np.pi / (1e-6 * run.PULSE_US), 4 * np.pi * u / 780.241e-9), 1e-6 * run.PULSE_US
moved = float(np.mean((np.pi / tau / W * np.sin(W * tau / 2)) ** 2))
report("a pulse transfers as many atoms of a cloud close to n = 0 as of velocities spread evenly over one recoil", abs(cold / moved - 1) < 0.01, "%.3f and %.3f of the atoms" % (cold, moved))
chapter.refinement(plots.HERE, plots.page_content())
finish()
