"""Tests of the times at which core.manifold.run_populations follows the populations of the ground sublevels (population_times) and of
the frequency at which they oscillate while the dark state forms (ring_frequency). The references are written here: the powers of ten and
the uniform segment that the times must hold, and populations made of a slow change and damped oscillations of known frequency."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core import manifold as MF                                                 # noqa: E402
from core.checks import report, finish                                          # noqa: E402

t = MF.population_times()
first, last, step = MF.POPULATION_RING_US
decade = 10.0 ** (np.arange(-MF.POPULATION_PER_DECADE, 6 * MF.POPULATION_PER_DECADE + 1) / MF.POPULATION_PER_DECADE)
ring = first + step * np.arange(int(round((last - first) / step)) + 1)
report("the times rise strictly from 0.1 us to 1 s and hold 10 ms exactly", bool(np.all(np.diff(t) > 0)) and t[0] == 0.1 and t[-1] == 1e6
       and 1e4 in t, "%d times" % len(t))
report("the times hold %d per decade and every %g us from %g to %g us, and no other" % (MF.POPULATION_PER_DECADE, step, first, last),
       len(t) == len(np.unique(np.round(np.concatenate([decade, ring]), 9))) and np.allclose(np.sort(np.unique(np.round(np.concatenate(
           [decade, ring]), 9))), t), "%d and %d times, %d in both" % (len(decade), len(ring), len(decade) + len(ring) - len(t)))


def populations(f_MHz, times, decay_us=8.0):
    """eight populations: a slow change toward a stationary value, and a damped oscillation of frequency f_MHz with its own phase and size"""
    rng = np.random.default_rng(3)
    p = []
    for j in range(8):
        slow = 0.1 + 0.05 * j + 0.3 * np.exp(-times / (20.0 + 30 * j))
        p.append(slow * (1 + rng.uniform(0.02, 0.3) * np.exp(-times / decay_us) * np.cos(2 * np.pi * f_MHz * times + rng.uniform(0, 6.3))))
    return np.array(p).T


for f in (0.301, 0.45, 0.12):
    got = MF.ring_frequency(t, populations(f, t))
    report("populations that oscillate at %g MHz give %g MHz within 1 percent" % (f, f), abs(got / f - 1) < 0.01, "%.4f MHz" % got)
try:
    MF.ring_frequency(decade, populations(0.301, decade))
    refused = False
except ValueError:
    refused = True
report("times without the uniform segment are refused", refused)

# the drawing: panel (c) of Fig. N.4 joins the samples by straight segments, so where the times do not resolve a curve it draws a corner
# that the populations do not have. populations_panel refuses a corner of more than half a line width (core.figures.drawn_kink)
from core import figures as F, style, structure                                 # noqa: E402
style.setup()


def drawn(times, p):
    """the largest corner in line widths of the eight curves drawn in panel (c), and whether populations_panel refused them"""
    fig, _ = style.figure("two", F.POPULATIONS_HEIGHT_CM, ncols=2)
    ax = fig.add_axes(F.POPULATIONS_RECT)
    record = dict(states=[list(k) for k in structure.STATES], times_us=list(times), ground_t=p.tolist(), ground_ss=p[-1].tolist())
    try:
        F.populations_panel(ax, record)
        refused = False
    except style.FigureError:
        refused = True
    corner = max(F.drawn_kink(ax, np.asarray(times) * 1e-3, np.maximum(p[:, j], 1e-6), 1.0) for j in range(8))
    style.plt.close(fig)
    return corner, refused


line = np.array([[1e-4 * (x / 0.1) ** 0.5] * 8 for x in t])
corner, refused = drawn(t, line)
report("a power law, a straight line on the log axes, is drawn with no corner", corner < 1e-6 and not refused, "%.1e line widths" % corner)
for decay in (4.0, 14.0):                     # the damping times of the oscillation measured at the optima of chapters 3 to 7
    corner, refused = drawn(t, populations(0.301, t, decay))
    report("populations that oscillate at the trap frequency and decay in %g us are drawn on these times with corners under half a line "
           "width" % decay, corner < F.KINK_LW and not refused, "%.2f line widths" % corner)
corner, refused = drawn(decade, populations(0.301, decade, 14.0))     # the slowest damping, where the oscillation lasts longest
report("the same decaying in 14 us on %d times per decade alone are refused, since the segments cut the oscillation"
       % MF.POPULATION_PER_DECADE, corner > F.KINK_LW and refused, "%.2f line widths" % corner)
finish()
