"""Tests of core/launch.py: the modes that a displaced beam excites against an integral over the end of the fiber, their power, the symmetry of an inverted beam, and the cooling in light without a displacement against
core.modes, for the estimate and for quantum trajectories. python core/test_launch.py takes about two minutes on one core"""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import numpy as np
from scipy.integrate import trapezoid
from scipy.special import j0, j1, jn_zeros, jv
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core import launch as L, modes as M, trap  # noqa: E402
from core.checks import report, finish          # noqa: E402

EDGE, RADIUS, a = 3.83, 5.745, trap.core_radius_um()

# a focus 2 um from the axis: the field at the end of the fiber is that of the centered beam around the displaced point
d, q = 2.0, np.linspace(0.0, EDGE, 1501)
r, phi = np.linspace(0.0, 1.0, 401), 2 * np.pi * (np.arange(96) + 0.5) / 96
away = np.hypot(np.outer(r, np.cos(phi)) - d / a, np.outer(r, np.sin(phi)))
s = np.linspace(0.0, 1.2, 1201)
centered = trapezoid(j0(np.outer(s, q)) * np.exp(-(q / RADIUS) ** 2) * q, q, axis=1)
field = np.interp(away, s, centered)
direct = {}
for l, m in ((0, 0), (0, 1), (1, 0), (1, 1), (2, 0)):
    u, turn = jn_zeros(l, m + 1)[m], np.pi if l else 2 * np.pi
    direct[l, m] = trapezoid(np.sum(field * np.cos(l * phi), axis=1) * 2 * np.pi / 96 * jv(l, u * r) * r, r) / np.sqrt(0.5 * turn) / abs(jv(l + 1, u)) / np.sqrt(0.5 * np.pi * RADIUS ** 2)
found = L.launched(EDGE, RADIUS, d)
worst = max(abs(abs(found[k]) - abs(v)) for k, v in direct.items())
report("a focus 2 um off the axis: five modes agree with an integral over the end of the fiber", worst < 2e-5, "largest difference of an amplitude %.1e, LP11 holds %.3f percent" % (worst, 100 * L.shares(found)[1, 0]))

first, second = (L.shares(L.launched(EDGE, RADIUS, d))[1, 0] for d in (0.5, 1.0))
report("the share in LP11 grows with the square of a small displacement", abs(second / first / 4 - 1) < 0.01, "factor %.3f from 0.5 to 1 um" % (second / first))

old = np.array(M.of_iris(EDGE, RADIUS / EDGE, L.MODES))
new = L.launched(EDGE, RADIUS)[0]
new = new / new[0] * old[0]
ours = np.array([new[m].real * abs(j1(jn_zeros(0, L.MODES)[0])) / abs(j1(u)) for m, u in enumerate(jn_zeros(0, L.MODES))])
report("a centered beam excites the modes of core.modes.of_iris", np.abs(np.abs(ours) - np.abs(old)).max() < 1e-4, "largest difference %.1e" % np.abs(np.abs(ours) - np.abs(old)).max())

turn = L.per_mm(150.0)
both, tilt = L.shares(L.launched(EDGE, RADIUS, 0.0, 0.1 * turn, 0.1 * turn, panels=100, angles=256))[1, 0], 0.1 * turn
small = (tilt * trapezoid(r ** 2 * j0(jn_zeros(0, 1)[0] * r) * j1(jn_zeros(1, 1)[0] * r), r) / np.sqrt(0.5) / abs(j1(jn_zeros(0, 1)[0])) / abs(jv(2, jn_zeros(1, 1)[0])) / np.sqrt(0.5) / np.sqrt(2)) ** 2
report("beam and iris displaced together tilt the light: LP11 follows from the phase ramp over LP01", abs(both / small - 1) < 0.05, "%.4f percent against %.4f percent" % (100 * both, 100 * small))

light = L.Light(L.launched(EDGE, RADIUS, 1.5), way_mm=3.0)
r_um, half = np.linspace(0.0, a, 801), np.pi * (np.arange(64) + 0.5) / 64
power = 2 * np.mean([trapezoid(light.at(r_um, p) * r_um, r_um) for p in half]) / (a * j1(trap.U01)) ** 2
report("the light carries the power of the LP01 mode at every distance in the fiber", abs(power - 1) < 1e-4, "%.6f" % power)
back = L.Light(L.launched(EDGE, RADIUS, 1.5), way_mm=3.0, inverted=True)
gap = max(abs(float(light.at(x, p)) - float(back.at(x, np.pi - p))) for x in (4.0, 11.0) for p in (0.2, 1.1))
report("an inverted beam is the beam turned by pi", gap < 1e-12, "%.1e" % gap)

# the clock pair of the D2 line with one EOM, in LP01 light: the same rates and the same atoms as in core.modes
from core import ensemble as EN, optima as OPT, optimize as O, places          # noqa: E402
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
y = next(q["y"] for q in O.load(os.path.join(places.folder(root, "14_polarization"), "results"), "equal.json")["rows"] if q["name"] == "D2 clock, EOM" and q["extinction_dB"] is None)
p, x = OPT.point("D2 clock, EOM", y)
plain = L.Light([[1.0]])
one, two = M.estimate_in(p, x, [(M.Two(), M.Two(), M.Two())]), L.estimate(p, x, M.Two(), plain, plain, sectors=2)[0]
report("the estimate over places (r, phi) in LP01 light is that over distances", abs(two / one - 1) < 0.02, "<n> = %.5f against %.5f" % (two, one))
# the sites of the trajectories hold the light of their place, both beams of it: a site in light that is as strong everywhere as at this place has the same effective Hamiltonian
from core import cloud          # noqa: E402


class Even:
    def __init__(self, strength):
        self.profile = lambda r_um: strength


s = p.settings(np.asarray(x))
forward, returned = L.Light(L.launched(EDGE, RADIUS, 2.0), 100.0), L.Light(L.launched(EDGE, RADIUS, 2.0), 103.0)
worst, least = 0.0, np.inf
for r_um, phi in ((0.0, 0.0), (5.0, 0.4), (9.0, 2.6)):
    with L.uneven(M.Two(), forward, returned):
        here = cloud.Site(p, L.place(r_um, phi)).build(s, 4, None).Heff
    with M.guided(M.Two(), Even(float(forward.at(r_um, phi))), Even(float(returned.at(r_um, phi)))):
        same = cloud.Site(p, r_um).build(s, 4, None).Heff
    with M.guided(M.Two(), M.Two(), M.Two()):
        other = cloud.Site(p, r_um).build(s, 4, None).Heff
    worst, least = max(worst, np.abs(here - same).max()), min(least, np.abs(other - same).max())
report("the trajectories see the light of their place, forward and returned", worst < 1e-9 and least > 1.0, "largest difference of an element %.1e rad/us, against %.2f or more in the light of LP01" % (worst, least))
kept, res = L.batch(p, x, M.Two(), plain, plain, 24, 3, "evaluation", rings=12, sectors=2)
n = res["n"][3]
report("quantum trajectories run in light that depends on the angle", np.isfinite(n).mean() > 0.8 and np.nanmean(n) < 1.0, "<n> = %.2f after 2 ms, 24 atoms" % np.nanmean(n))
finish()
