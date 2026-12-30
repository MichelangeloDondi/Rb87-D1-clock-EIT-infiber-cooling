"""Tests of core/free.py, of the further coherent tones of core/d1.py and of core/level_rates.py: the frames of a second control and of a second probe against the time-dependent master equation, and the
trajectories and the rates of the axial levels against the master equation of an atom at rest."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys

import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import expm

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from dataclasses import replace

from core import cloud, d1, free, level_rates as LR, manifold as MF, structure, trajectories as TR
from core.checks import report, finish

ONE = free.FreeProblem(free.clock(2))
X1 = np.array([1.665, -0.944, 126.3, 1.7, 6.56, -7.1, 0.32, -87.5, 1.29])
TWO = free.FreeProblem(free.clock(1, ("upper",)))
X2 = np.array([1.406, -1.175, 327.4, -35.1, 1.49, -7.0, 0.38, 92.3, -1.65, 623.8, 800.6])

PAIRS = free.FreeProblem(free.clock(2, second=True))
X3 = np.concatenate([X1, [-0.8, -30.0]])


def turning(problem, x, weights, end=0.6):
    """the largest difference of the populations after the time end (us) between the static generator of core.d1.CoherentModel and the master equation in which the last tone turns at its distance from
    the tone of its ground level, with the distance"""
    tones, probe, control = problem.settings(x).tones(problem.model)
    model, last = problem.model, len(tones) - 1
    static = model.build(tones, probe, control, 1, eta=0.0, secular=False)
    off = model.build(tones[:last] + [replace(tones[last], rabi0_MHz=0.0)], probe, control, 1, eta=0.0, secular=False)
    n, ng = static.n, len(structure.STATES)
    part = np.zeros((n, n), complex)                                           # the couplings of the last tone alone, and the energies without the frame that turns with m
    part[ng:, :ng] = (static.H - off.H)[ng:, :ng]
    slope = d1.TWO_PI * model.rotation(tones, probe, control)
    q = {1: tones[probe].q, 2: tones[control].q}
    turn = np.array([slope * (m + q[F]) for F, m in structure.STATES] + [slope * m for _, m in model.S.excited])
    rest = static.H - part - part.conj().T + np.diag(turn) + (static.Heff - static.H)
    beat = d1.TWO_PI * (tones[last].f_MHz - tones[probe if tones[last].leg == 1 else control].f_MHz)
    channels = [(A, np.sum(w)) for As, w, Ms, _ in static.channels for A in As]

    def moving(t, y):
        rho = y.reshape(n, n)
        now = part * np.exp(-1j * beat * t)
        H = rest + now + now.conj().T
        out = -1j * (H @ rho - rho @ H.conj().T)
        for A, w in channels:
            out = out + w * A @ rho @ A.conj().T
        return out.ravel()
    start = np.zeros((n, n), complex)
    for g, w in weights.items():
        start[model.S.g[g], model.S.g[g]] = w
    moved = solve_ivp(moving, (0.0, end), start.ravel(), method="DOP853", rtol=1e-9, atol=1e-11).y[:, -1].reshape(n, n)
    whole = np.array([static.apply(e.reshape(n, n)).ravel() for e in np.eye(n * n, dtype=complex)]).T            # the generator, column by column
    kept = (expm(end * whole) @ start.ravel()).reshape(n, n)
    return np.abs(np.diag(moved - kept)).max(), beat / d1.TWO_PI


for name, problem, x, weights in (("a second control", TWO, X2, {(1, -1): 0.5, (2, -1): 0.3, (2, 1): 0.2}), ("a second probe", PAIRS, X3, {(1, -1): 0.5, (2, -1): 0.3, (2, 1): 0.2})):
    difference, beat = turning(problem, x, weights)
    report("the frame of %s gives the populations of the time-dependent master equation" % name, difference < 1e-5, "largest difference %.1e after 0.6 us, beat %.3f MHz" % (difference, beat))
s = TWO.settings(X2)
tones, probe, control = s.tones(TWO.model)
model, last = TWO.model, len(tones) - 1
try:
    model.build(tones + [replace(tones[last], q=1, leg=1, f_MHz=tones[probe].f_MHz + 1.0)], probe, control, 1, eta=0.0, secular=False)
    refused = False
except ValueError:
    refused = True
report("a further tone that no frame holds is refused", refused)

# the chains of core.level_rates against the master equation of an atom at rest, from the lowest KEPT levels of its thermal start: hotter atoms leave the N levels of the master equation
KEPT = 5
TIMES = (300.0, 1000.0, 3000.0, 10000.0)
for name, problem, x, r_um in (("one control", ONE, X1, 0.0), ("one control", ONE, X1, 8.0), ("two controls", TWO, X2, 0.0)):
    s = problem.settings(x)
    tones, probe, control = s.tones(problem.model)
    site, N = cloud.Site(problem, r_um), 14
    here = [replace(t, rabi0_MHz=np.sqrt(site.p) * t.rabi0_MHz) for t in tones]
    L = site.model(s).build(here, probe, control, N, eta=site.eta, nodes=4, secular=False)
    e = LR.Estimate(problem, x, rest_um=r_um)
    i, q = site.model(s).S.g[problem.scheme.probe], np.where(np.arange(N) < KEPT, (e.n0[0] / (1 + e.n0[0])) ** np.arange(N), 0.0)
    rho, t0, exact = np.zeros((L.d, L.d), complex), 0.0, []
    rho[i * N:(i + 1) * N, i * N:(i + 1) * N] = np.diag(q / q.sum())
    for t in TIMES:
        rho, t0 = L.evolve_quick(rho, t - t0, order=8), t
        exact.append(1 - np.sum(L.populations(rho).reshape(-1, N)[:, 0]))   # with the atoms that have left the N levels
    chain = 1 - e.levels(TIMES, KEPT)[0, :, 0]
    report("%s at %.0f um: the chains of axial levels follow the master equation" % (name, r_um), (np.abs(chain - exact) < 0.25 * np.array(exact) + 0.01).all(),
           "atoms above the axial ground level after 0.3, 1, 3 and 10 ms: %s against %s" % (np.round(chain, 4).tolist(), np.round(exact, 4).tolist()))

# the trajectories of a tripod at rest against its master equation
s = TWO.settings(X2)
tones, probe, control = s.tones(TWO.model)
sites = TR.sites_for(TWO, X2, 24, 12, 2.0)
M, times = 600, np.array([20.0, 100.0, 400.0])
out = TR.follow(sites, np.zeros((M, 2)), np.zeros((M, 2)), np.full(M, 2), times, TR.seeds("default", np.arange(M), 1, "tripod"), moving=False)
site, N = cloud.Site(TWO, 0.0), 12
L = site.model(s).build(tones, probe, control, N, eta=site.eta, nodes=4, secular=False)
i, rho, t0, exact = TWO.model.S.g[TWO.scheme.probe], np.zeros((L.d, L.d), complex), 0.0, []
rho[i * N + 2, i * N + 2] = 1.0
for t in times:
    rho, t0 = L.evolve_quick(rho, t - t0, order=8), t
    exact.append(MF.occupation(L, rho))
mean, sem = np.nanmean(out["n"], axis=1), np.nanstd(out["n"], axis=1) / np.sqrt(M)
report("the trajectories of a tripod at rest follow its master equation", (np.abs(mean - exact) < 3.5 * sem + 0.01).all(),
       "<n> %s +- %s against %s" % (np.round(mean, 3).tolist(), np.round(sem, 3).tolist(), np.round(exact, 3).tolist()))

finish()
