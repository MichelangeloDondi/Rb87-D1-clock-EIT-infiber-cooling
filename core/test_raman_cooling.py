"""Checks of core.raman_cooling: its pulses against those of the thermometry (core.raman), its pumping light against core.interference, and one atom on the axis: python core/test_raman_cooling.py"""
import json
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np                                                 # noqa: E402
from core import constants as C, d1, ensemble as EN, interference as IF, raman as RA, raman_cooling as RC, structure, trap          # noqa: E402
from core.collisions import Partners                               # noqa: E402
from core.checks import finish, report                             # noqa: E402

B_G, RABI_KHZ, TAU_US = 3.23, 73.5, 50.0
radii, levels, p, eta = RA.sites()
nu = levels[0][1] - levels[0][0]                                   # of the axis, kHz
pumps = (RC.Pump(1, 1, 0.0, -1, 1, 0.5), RC.Pump(2, 2, 3.0, -1, 1, 0.5), RC.Pump(2, 1, -2.0, 1, -1, 0.5))
core = RC.Core(B_G, pumps, (RC.Pulse(nu, RABI_KHZ, TAU_US), RC.Pulse(-nu, RABI_KHZ, TAU_US)))
area, worst = 0.42 * TAU_US * 2e-3 * np.pi * RABI_KHZ, 0.0
for n in range(3):
    pn = np.zeros(10)
    pn[n] = 1.0
    for k, side in enumerate((-nu, nu)):                           # the red sideband lies at negative detunings in core.raman
        psi = np.zeros((1, 2 * core.N), complex)
        psi[0, n] = 1.0
        for step in core.pulses[k]:
            psi = psi @ step[0]
        worst = max(worst, abs(float(np.sum(np.abs(psi[0, core.N:]) ** 2)) - float(RA.finite_pulse(levels[0], eta[0], p[0], pn, area, [side])[0])))
report("a pulse on the red and on the blue sideband transfers an atom on the axis as in core.raman", worst < 0.02, "within %.1e" % worst)



def leaves(parts):
    """the largest transfer from n = 0 on the axis by a short pulse below the red sideband and by a sweep over it, with their shape held over the given part of a time step"""
    before, RC.PARTS, out = RC.PARTS, parts, []
    q = RC.Core(B_G, pumps, (RC.Pulse(240.0, 130.0, 26.0), RC.Pulse(400.0, 160.0, 66.0, 70.0)), nodes=12)
    RC.PARTS = before
    for pulse in q.pulses:
        psi = np.zeros((1, 2 * q.N), complex)
        psi[0, 0] = 1.0
        for step in pulse:
            psi = psi @ step[0]
        out.append(float(np.sum(np.abs(psi[0, q.N:]) ** 2)))
    return max(out)


now, finer, coarse = leaves(RC.PARTS), leaves(4 * RC.PARTS), leaves(1)
report("the pulses leave an atom in n = 0 alone, as they do with a shape held four times shorter", now < 1e-4 and abs(now / finer - 1) < 0.1, "transfer %.1e and %.1e, and %.1e with a shape held over 2 us" % (now, finer, coarse))

axis = d1.Structure(B_G, trap.depth_MHz(), 0.0, "D2", "full")
tones = []
for t in pumps:
    f = np.mean([axis.transition_MHz(g, e) for g in structure.STATES for e in axis.excited if g[0] == t.F and e[0] == t.excited and e[1] == g[1] + t.q]) + t.detuning_MHz
    tones.append(d1.Tone("pump", f, t.q, t.direction, t.rabi_MHz))
R = IF.rates(axis, tones).sum(axis=0)
report("weak pumping light scatters from each ground sublevel at the rate of core.interference", np.abs(core.rate[0] / R - 1).max() < 0.03, "within %.1e" % np.abs(core.rate[0] / R - 1).max())
report("the shares of the channels of each sublevel sum to one", all(np.abs(q["cumulative"][-1] - 1).max() < 1e-9 for q in core.sites))


class AtRest:
    """count atoms on the axis in the level n = 1"""
    def __init__(self, count=200):
        self.weights, self.counts, self.atom = np.ones(1), np.array([count]), np.zeros(count, int)
        self.pos, self.vel, self.levels = np.zeros((count, 2)), np.zeros((count, 2)), np.ones(count, int)

    def __len__(self):
        return len(self.atom)


strong = RC.Core(B_G, (RC.Pump(1, 1, 0.0, -1, 1, 10.0), RC.Pump(2, 2, 0.0, -1, 1, 10.0), RC.Pump(2, 1, 0.0, 1, -1, 7.0)), (RC.Pulse(nu, 60.0, 60.0),))
q = RC.follow(strong, [("pulse", 0), ("pump", 10.0)], AtRest(), (70.0, 700.0), 0)
report("one pulse on the red sideband and the pumping take an atom from n = 1 toward n = 0, and ten of them leave less than 0.1 quanta", np.nanmean(q["n"][0]) < 0.6 and np.nanmean(q["n"][1]) < 0.1,
       "<n> = %.2f after one and %.3f after ten" % (np.nanmean(q["n"][0]), np.nanmean(q["n"][1])))


def master(core, pulse, times_us, dt_us=0.04):
    """<n> of an atom on the axis from n = 1 under the pulse with the pumping light on, from the master equation of the axial levels of the eight ground sublevels, stepped with fourth-order Runge-Kutta"""
    q, N, a, b = core.sites[0], core.N, core.home, core.other
    (rabi, delta), W = pulse.steps()[0][0], np.diff(np.vstack([np.zeros(8), q["cumulative"]]), axis=0) * q["rate"]
    weight = {s: np.diff(np.concatenate([[0.0], core.directions[s]])) for s in (True, False)}
    H = np.kron(np.eye(8), np.diag(q["E"])).astype(complex)
    H[b * N:(b + 1) * N, b * N:(b + 1) * N] += delta * np.eye(N)
    H[b * N:(b + 1) * N, a * N:(a + 1) * N] = 0.5 * rabi * q["p"] * q["raman"]
    H[a * N:(a + 1) * N, b * N:(b + 1) * N] = H[b * N:(b + 1) * N, a * N:(a + 1) * N].conj().T
    K = -1j * H - 0.5 * np.diag(np.repeat(q["rate"], N))
    feeds = [(f, g, W[c, g], q["kick"][s, k], weight[sigma][k]) for c, (f, s, sigma) in enumerate(q["channels"]) for g in range(8) if W[c, g] > 1e-9 for k in range(RC.DIRECTIONS)]
    F = np.array([w * u for _, _, w, _, u in feeds])
    kicks, to, of = np.array([k for _, _, _, k, _ in feeds]), np.array([f for f, *_ in feeds]), np.array([g for _, g, *_ in feeds])

    def slope(rho):
        out = K @ rho + rho @ K.conj().T
        blocks = rho.reshape(8, N, 8, N)[np.arange(8), :, np.arange(8), :]
        fed = F[:, None, None] * (kicks @ blocks[of] @ kicks.conj().transpose(0, 2, 1))
        for f in range(8):
            out[f * N:(f + 1) * N, f * N:(f + 1) * N] += fed[to == f].sum(axis=0)
        return out
    rho, t, n = np.zeros((8 * N, 8 * N), complex), 0.0, []
    rho[a * N + 1, a * N + 1] = 1.0
    ladder = np.tile(np.arange(N), 8)
    for end in times_us:
        for _ in range(int(round((end - t) / dt_us))):
            k1 = slope(rho)
            k2 = slope(rho + 0.5 * dt_us * k1)
            k3 = slope(rho + 0.5 * dt_us * k2)
            rho = rho + dt_us / 6 * (k1 + 2 * k2 + 2 * k3 + slope(rho + dt_us * k3))
        t = end
        w = np.real(np.diag(rho))
        n.append(float(w @ ladder / w.sum()))
    return np.array(n)


pulse, times = RC.Pulse(nu, 60.0, RC.STEP_US, shape="square"), (40.0, 100.0, 160.0)
still = RC.Core(B_G, (RC.Pump(1, 1, 0.0, -1, 1, 1.0), RC.Pump(2, 2, 0.0, -1, 1, 2.0), RC.Pump(2, 1, 0.0, 1, -1, 1.4)), (pulse,), levels=5)
q, exact = RC.follow(still, [("both", 0)], AtRest(6000), times, 1), master(still, pulse, times)
mean, error = np.nanmean(q["n"], axis=1), np.nanstd(q["n"], axis=1) / np.sqrt(6000)
report("with the pulse and the pumping light on together the trajectories of an atom at rest follow the master equation", np.all(np.abs(mean - exact) < 3 * error + 0.01),
       ", ".join("%.3f +- %.3f and %.3f at %g us" % (m, e, x, t) for m, e, x, t in zip(mean, error, exact, times)))
# without light, atoms that start in n = 0 gain quanta from the partners in their sites alone, at the rate of core.collisions
MS, NUMBER = 0.5, 30.0
dark = RC.Core(B_G, tuple(RC.Pump(t.F, t.excited, 0.0, t.q, t.direction, 1e-6) for t in pumps), (pulse,), levels=30, nodes=20)
cld, partners = EN.cloud(3000, "collisions of the pulses", 30), Partners(NUMBER)
cld.levels[:] = 0
q = RC.follow(dark, [("pump", 100.0)], cld, (1e3 * MS,), 3, partners=partners)
w, kept = cld.weights[cld.atom] / cld.counts[cld.atom], q["alive"]
hits, want = float(w @ q["hits"] / w.sum()), 1e3 * MS * partners.rate(1e-3 * trap.gravity()["x0_nm"])
gained, quanta = float(w[kept] @ q["n"][0][kept] / (w[kept] @ q["hits"][kept])), partners.rate(0.0, heat=True) * C.KHZ_PER_UK / trap.axial_frequency_kHz()
report("the atoms collide with the partners in their sites at the rate of core.collisions, within a quarter", abs(hits / want - 1) < 0.25, "%.3f and %.3f collisions of each atom in %g ms" % (hits, want, MS))
report("without light a collision leaves an atom of n = 0 with the quanta of core.collisions, within a fifth", abs(gained / quanta - 1) < 0.2, "%.2f and %.2f" % (gained, quanta))
finish()
