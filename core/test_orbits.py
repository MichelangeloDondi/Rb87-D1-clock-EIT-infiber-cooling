"""Tests of core/orbits.py: the orbits against the harmonic limit and the uniform filling of an energy shell, the thermal weights, the rates
of Eq. (1) against a relaxation curve they must reproduce, the axial populations of the closure, and the integration of Eq. (1) along the
orbits against the atoms at rest when every distance from the axis has the same site."""
import os
import sys
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core import orbits as OB, parameters as par, trap               # noqa: E402
from core.checks import report, finish                                # noqa: E402

V, dV, curv, r_cut, a = OB.potential()
T_uK = par.STARTS["default"][0]

# the orbits: an orbit of small energy is harmonic, with the distance from the axis oscillating at twice the radial frequency
period, _ = OB.orbit(0.01, 0.0)
harmonic = np.pi / np.sqrt(OB.ACC * curv)
report("an orbit of small energy has the harmonic radial period pi/omega_r", abs(period / harmonic - 1) < 1e-4,
       "%.3f against %.3f us" % (period, harmonic))
# at one energy, the orbits of all angular momenta, each weighted by its radial period, fill the area V(r) < E uniformly: <r^2> = r_E^2/2
E = 0.6 * V(r_cut)
r_E = brentq(lambda r: V(r) - E, 0.0, a)
u, wu = np.polynomial.legendre.leggauss(12)
r_c = brentq(lambda r: V(r) + 0.5 * r * dV(r) - E, 1e-9, r_E)
ell_max = r_c * np.sqrt(r_c * dV(r_c) / OB.KIN)
shell = [OB.orbit(E, 0.5 * (x + 1) * ell_max) for x in u]
mean_r2 = sum(w * T * np.mean(r ** 2) for w, (T, r) in zip(wu, shell)) / sum(w * T for w, (T, _) in zip(wu, shell))
report("the orbits of one energy fill the area that the energy reaches uniformly, <r^2> = r_E^2 / 2 within 0.5 percent",
       abs(mean_r2 / (0.5 * r_E ** 2) - 1) < 5e-3, "%.3f against %.3f um^2" % (mean_r2, 0.5 * r_E ** 2))
# the thermal weights: positive, normalized, and below V(r_cut), where every orbit stays inside the cut, with the mean energy of the thermal
# distribution there (core/test_population.py tests the orbits above it)
rows, left = OB.thermal_orbits(T_uK)
w = np.array([q["weight"] for q in rows])
E = np.array([q["E_uK"] for q in rows])
below = E < V(r_cut)
dens = lambda e: brentq(lambda r: V(r) - e, 0.0, a) ** 2 * np.exp(-e / T_uK)
mean_E = quad(lambda e: e * dens(e), 0, V(r_cut), limit=200)[0] / quad(dens, 0, V(r_cut), limit=200)[0]
report("the orbit weights are positive and sum to one, and those below V(r_cut) give the mean thermal energy there within 0.1 percent",
       np.all(w > 0) and abs(w.sum() - 1) < 1e-12 and abs(w[below] @ E[below] / w[below].sum() / mean_E - 1) < 1e-3,
       "%.2f against %.2f uK" % (w[below] @ E[below] / w[below].sum(), mean_E))
report("the fractions left out lie between zero and one half", 0 < left["beyond"] < 0.5 and 0 < left["unbound"] < 0.5, str(left))

# the rates of Eq. (1): a relaxation curve with two exponentials and a loss, as local() tabulates it, is reproduced step by step
t = OB.CURVE_US
n_s, A1, A2, k1, k2, g = 0.05, 1.5, 0.6, 2e-3, 2e-2, 3e-6
n_t = n_s + A1 * np.exp(-k1 * t) + A2 * np.exp(-k2 * t)
dn = -k1 * A1 * np.exp(-k1 * t) - k2 * A2 * np.exp(-k2 * t)
rows_k = OB._monotone(n_t - n_s, dn, OB.FLOOR * (A1 + A2))
ek = (n_t - n_s)[rows_k]
q = dict(rows=rows_k, n_t=n_t, n_s=n_s, lost_t=1 - np.exp(-g * t), loss_per_us=g,
         w=np.interp(np.log(OB.EXCESS), np.log(ek), -dn[rows_k] / ek))
dt = 2.5
W, G = OB.step_rates(q, dt)
steps = np.arange(4000)
n, kept, worst = n_t[0], np.exp(-g * t[0]), 0.0
for i in steps:
    u_ = np.clip((np.log(max(n - n_s, OB.EXCESS[0])) - np.log(OB.EXCESS[0])) / np.log(OB.EXCESS[1] / OB.EXCESS[0]), 0, len(OB.EXCESS) - 1.000001)
    k_, h = int(u_), u_ - int(u_)
    n = n_s + (n - n_s) * np.exp(-((1 - h) * W[k_] + h * W[k_ + 1]) * dt)
    kept *= np.exp(-((1 - h) * G[k_] + h * G[k_ + 1]) * dt)
    tt = t[0] + (i + 1) * dt
    exact = n_s + A1 * np.exp(-k1 * tt) + A2 * np.exp(-k2 * tt)
    worst = max(worst, abs(n - exact) / exact)
report("Eq. (1) with the rates over a step reproduces a relaxation curve of two exponentials over 10 ms within 1e-4", worst < 1e-4,
       "largest relative difference %.1e" % worst)
report("and its fraction still trapped within 1e-6", abs(kept / np.exp(-g * (t[0] + len(steps) * dt)) - 1) < 1e-6)

# the axial populations of the closure: normalized, and with the <n> of the atom, below, along and above the relaxation curve
N = 12
E_kHz = 300.0 * np.arange(N)
temps = lambda nbar: np.exp(-E_kHz / (300.0 / np.log(1 + 1 / nbar)))
thermal = lambda nbar: temps(nbar) / temps(nbar).sum()
n_curve = np.geomspace(1.2, 0.06, 30)
q = dict(N=N, n_s=0.05, rows=np.arange(30)[::-1], n_t=n_curve, P_s=thermal(0.05), P_t=np.array([thermal(v) for v in n_curve]),
         energies_kHz=E_kHz)
q["n_t"] = np.array([P @ np.arange(N) for P in q["P_t"]])
q["n_s"] = float(q["P_s"] @ np.arange(N))
P = OB.occupation_table(q, 14)
occ = OB.OCCUPATIONS[OB.OCCUPATIONS < 4.0]
P = P[:len(occ)]
report("the axial populations of the closure sum to one and give the <n> of the atom, from zero to four quanta",
       np.max(np.abs(P.sum(axis=1) - 1)) < 1e-9 and np.max(np.abs(P @ np.arange(14) - occ)) < 1e-6 * max(1.0, occ.max()),
       "largest differences %.1e and %.1e" % (np.max(np.abs(P.sum(axis=1) - 1)), np.max(np.abs(P @ np.arange(14) - occ))))

# the integration along the orbits: when every distance has the same site, a moving atom relaxes as the atom at rest, whatever its orbit
# (here those of V alone; core/test_force.py tests the force of Eq. (2))
problem = OB.OrbitProblem(trap.depth_MHz(), levels=8, force=None)
x = np.array([1.70, -1.15, 1.0, -8.0, -990.0, -0.301, 0.05])
s = problem.settings(x)
local = OB.local(problem, s, 0.0, "default", 8)
problem.tables = lambda s, start="default": [local] * len(problem.radii)
times = [100.0, 1000.0, 10000.0]
res = problem.integrate(s, "default", times)
worst = max(np.max(np.abs(m - f) / f) for m, f in zip(res["n"], res["frozen_n"]))
report("with the same site at every distance, Eq. (1) along the orbits reproduces the atoms at rest within 2e-3 from 0.1 ms on",
       worst < 2e-3, "largest relative difference %.1e" % worst)
# the fraction lost is small, and over the first microseconds the Krylov space resolves it to about 1e-5 only: the fraction still trapped is
# compared absolutely at every time, and the fraction lost after 10 ms relatively
trapped = max(np.max(np.abs(m - f)) for m, f in zip(res["kept"], res["frozen_kept"]))
lost = np.max(np.abs(res["kept"][-1] - res["frozen_kept"][-1]) / (1 - res["frozen_kept"][-1]))
report("and the fraction of atoms still trapped within 2e-5 at every time, the fraction lost after 10 ms within 2 percent of itself",
       trapped < 2e-5 and lost < 0.02, "largest differences %.1e and %.1e" % (trapped, lost))
finish()
