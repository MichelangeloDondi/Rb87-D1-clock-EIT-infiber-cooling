"""The memory of core.storage against direct calculations: the overlap of the axial motion for two beams from opposite ends against the wave function of an oscillator whose frequency follows an orbit, the mean over the
spread of the field against offsets drawn at random, and the slope of the clock pair against the levels in a shifted field.

    python core/test_storage.py"""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np                                                 # noqa: E402

from scipy.optimize import brentq                                  # noqa: E402
from core import constants as k, storage as ST, trap               # noqa: E402
from core.checks import finish, report                             # noqa: E402

PAIR, B_G, NM = ((1, -1), (2, 1)), 5.246, 780.241


def wave_function(profile_of, n, times_us, nm=NM, points=512, step_us=0.004):
    """<n(t)| exp(-i dk z) U(t) exp(i dk z) |n> of a harmonic site whose frequency follows sqrt(profile_of(t)), where |n(t)> is the level n that U(t) has made of |n>: both states are propagated on a grid of z by the split
    operator"""
    w0, dk = 2 * np.pi * trap.axial_frequency_kHz() * 1e-3, 4 * np.pi / (nm * 1e-3)          # rad/us, 1/um
    hm = k.HBAR / k.MASS * 1e6                                     # um^2/us
    x0 = np.sqrt(hm / (2 * w0 * np.sqrt(profile_of(0.0))))
    z = np.linspace(-14 * x0, 14 * x0, points, endpoint=False)
    q = 2 * np.pi * np.fft.fftfreq(points, z[1] - z[0])
    u = z / (np.sqrt(2) * x0)
    level = np.polynomial.hermite.hermval(u, [0] * n + [1]) * np.exp(-0.5 * u ** 2)
    level = level / np.sqrt(np.sum(np.abs(level) ** 2))
    kick, both, out, t = np.exp(1j * dk * z), None, [], 0.0
    both = np.stack([level, kick * level]).astype(complex)
    kinetic = np.exp(-0.5j * hm * q ** 2 * step_us)
    for stop in times_us:
        for _ in range(int(round((stop - t) / step_us))):
            half = np.exp(-0.25j * w0 ** 2 * profile_of(t + 0.5 * step_us) * z ** 2 / hm * step_us)
            both = half * np.fft.ifft(kinetic * np.fft.fft(half * both, axis=1), axis=1)
            t += step_us
        out.append(np.vdot(kick * both[0], both[1]))
    return np.array(out)


# an atom that moves from the axis to a place with a third of the depth and back
period = 400.0
profile_of = lambda t: 1 - 0.65 * np.sin(np.pi * t / period) ** 2
o = ST.Orbits.__new__(ST.Orbits)
o.times_us = ST.STORE_US * np.arange(31)
o.profile = np.array([[profile_of(t)] for t in o.times_us])
t = np.linspace(0, o.times_us[-1], 30001)
w = 2 * np.pi * trap.axial_frequency_kHz() * 1e-3 * np.sqrt([profile_of(v) for v in t])
theta = np.interp(o.times_us, t, np.concatenate([[0], np.cumsum(0.5 * (w[1:] + w[:-1]) * np.diff(t))]))          # the exact integral, so that only the formula is tested
for n in (0, 2):
    o.levels = np.array([n])
    exact = np.abs(wave_function(profile_of, n, o.times_us))
    gap = np.abs(exact - np.abs(o.formula(o.axial_kicks(NM), theta[:, None])[:, 0])).max()
    report("the overlap of the level n = %d along an orbit is that of its wave function" % n, gap < 1e-3, "%.0e" % gap)
    gap = np.abs(exact - np.abs(o.overlap(NM)[:, 0])).max()
    report("so it is with the phase from the stored places", gap < 0.03, "%.0e" % gap)

# the factor of each atom against the mean over many offsets of the field
o = ST.Orbits("default", 60, 3000.0, T_uK=200.0)
exact, whole = o.amplitude(PAIR, B_G, 1.0, spread_mG=30.0), o.profile * np.exp(1j * o.phases(PAIR, B_G, 1.0))
C, z = o._collected(ST.slope_curve(PAIR, B_G, 1.0)), np.random.default_rng(2).standard_normal(4000)
gap = np.abs(exact - np.mean([(whole * np.exp(0.03j * v * C)) @ o.weights for v in z], axis=0)).max() / np.abs(exact[0])
report("the mean over a spread of the field is that over 4000 offsets", gap < 0.05, "%.3f" % gap)

# the slope along the depth against the whole transition in a field 3 mG higher and lower
found = []
for p in (0.0, 0.5, 1.0):
    U = p * trap.depth_MHz()
    shifted = (ST.pair_shift(PAIR, B_G + 3e-3, U, 1.0) - ST.pair_shift(PAIR, B_G - 3e-3, U, 1.0)) / 6e-3 + ST.field_slope(PAIR, B_G)
    found.append((shifted, np.polynomial.polynomial.polyval(p, ST.slope_curve(PAIR, B_G, 1.0))))
report("the slope of the clock pair in the lattice is that of its levels", max(abs(a / b - 1) for a, b in found) < 2e-3, "%.3f kHz/G without light and %.3f on the axis" % (found[0][1], found[-1][1]))

# the fields at which circular light of 1063.8 nm leaves a transition without a shift, in a lattice 48 to 64 uK deep [Y. O. Dudin, R. Zhao, T. A. B. Kennedy, and A. Kuzmich, Phys. Rev. A 81, 041805 (2010)]
MEASURED_G = {((1, 0), (2, 0)): 4.20, ((1, -1), (2, 1)): 5.37, ((1, 1), (2, -1)): 5.93}
model = {pair: brentq(lambda b: ST.pair_shift(pair, b, 1.34, 1.0, 1063.8), 3.0, 9.0) for pair in MEASURED_G}
report("the fields without a light shift in circular light are the measured ones within 1 percent", max(abs(model[p] / G - 1) for p, G in MEASURED_G.items()) < 0.01,
       ", ".join("%.3f G against %.2f G" % (model[p], G) for p, G in MEASURED_G.items()))
finish()
