"""The Raman cooling of one atom at rest with its whole density matrix, for the test of core.raman_cooling, whose pumping light adds the rates of its tones and keeps no coherence between the ground sublevels.

The state holds the 8 ground and the 16 excited sublevels of the D2 line, every coherence between them, and N axial levels. Each tone of the pumping light couples its ground level to every excited sublevel
with its Rabi frequency and with the recoil of its direction,

    H / hbar = sum_i E_i |i><i| + sum_n omega_n |n><n| + sum_t [ (Omega_t / 2) p^(1/2) A_q(t) exp(i s_t k z) exp(-i nu_t t) + h.c. ],                                  (1)

where A_q holds the dipole factors of the polarization q, and nu_t is the distance of the tone from the first tone on its ground level, at whose frequency this level turns. The excited sublevels decay with

    L(rho) = Gamma sum_q int du N_q(u) A_q^+ exp(-i u k z) rho exp(i u k z) A_q - (Gamma / 2) { P_e, rho }.                                                              (2)

A time step applies the propagator of H - i Gamma P_e / 2, with half of the photons of the step before it and half after it. The pulses act between the pumping times on the pair of ground sublevels alone,
as in core.raman_cooling, since their light is 500 GHz from the lines."""
import numpy as np
import scipy.linalg as sla

import config
from . import d1, free as F, motion as MO, raman_cooling as RC, raman_schemes as RS, structure, trap

TWO_PI, STEP_US, DECAY_US, NG = 2 * np.pi, 4.1e-4, 0.3, len(structure.STATES)          # the longest time step, and the time for the excited atoms to decay after the light
DIRECTIONS = 4


class Whole:
    """one atom at the distance r_um from the axis in the light of the pumps"""

    def __init__(self, B_G, pumps, r_um, levels):
        N, p = levels, float(trap.profile(r_um))
        S, axis = (d1.Structure(B_G, trap.depth_MHz() * q, 0.0, "D2", "full") for q in (p, 1.0))
        lattice, eta = MO.Lattice(config.TRAP_POWER_W * p), trap.lamb_dicke(config.TRAP_POWER_W) * RC.ETA_RATIO * p ** -0.25
        states, ne, E = structure.STATES, len(S.Ee), lattice.energies(N)
        f = [np.mean(t.resonances(axis)) + t.detuning_MHz for t in pumps]
        first = {g: next(x for x, t in zip(f, pumps) if t.F == g) for g in (1, 2)}
        turn = np.concatenate([[TWO_PI * (S.Eg[i] + first[s[0]]) for i, s in enumerate(states)], TWO_PI * S.Ee])
        still = np.kron(np.diag(turn - turn.min()), np.eye(N)) + np.kron(np.eye(NG + ne), np.diag(E))
        steady, beats = still.astype(complex), {}
        for x, t in zip(f, pumps):
            W = np.zeros((NG + ne, NG + ne), complex)
            W[NG:, :NG] = 0.5 * TWO_PI * t.rabi_MHz * np.sqrt(p) * S.L[t.q] * np.array([s[0] == t.F for s in states])[None, :]
            up, nu = np.kron(W, lattice.recoil(N, t.direction * eta)), round(x - first[t.F], 6)
            if nu:
                beats[nu] = beats.get(nu, 0) + up
            else:
                steady += up + up.conj().T
        if len(beats) > 1:
            raise ValueError("the light has more than one beat frequency on its ground levels")
        self.N, self.ne, self.beats = N, ne, beats
        period = 1 / abs(next(iter(beats))) if beats else STEP_US
        steps = int(np.ceil(period / STEP_US))
        self.dt = period / steps
        decay = 0.5 * S.gamma * np.kron(np.diag([0.0] * NG + [1.0] * ne), np.eye(N))
        move = lambda H: sla.expm((-1j * H - decay) * self.dt)

        def at(t):
            drive = sum(up * np.exp(-1j * TWO_PI * nu * t) for nu, up in beats.items())
            return steady + (drive + drive.conj().T if beats else 0.0)
        self.light, self.dark = [move(at((k + 0.5) * self.dt)) for k in range(steps)], [move(still)]
        u, w = np.polynomial.legendre.leggauss(DIRECTIONS)
        self.jumps = [(np.sqrt(S.gamma * b * self.dt) * S.A[q].conj().T, lattice.recoil(N, -a * eta)) for q in (-1, 0, 1) for a, b in zip(u, w * (3 / 8 * (1 + u ** 2) if q else 3 / 4 * (1 - u ** 2)))]

    def photons(self, rho):
        """the ground block that the photons of one time step fill"""
        N, ne, g = self.N, self.ne, NG * self.N
        R, out = rho[g:, g:].reshape(ne, N, ne, N), np.zeros((NG, N, NG, N), complex)
        for A, M in self.jumps:
            X = np.tensordot(np.tensordot(A, R, (1, 0)), A.conj(), (2, 1))         # g n n' g'
            X = np.tensordot(M, X, (1, 1))                                         # n g n' g'
            out += np.tensordot(X, M.conj(), (2, 1)).transpose(1, 0, 2, 3)          # g n g' n'
        return out.reshape(g, g)

    def run(self, rho, us, propagators):
        g = NG * self.N
        for k in range(int(round(us / self.dt))):
            U = propagators[k % len(propagators)]
            before, x = 0.5 * self.photons(rho), rho.copy()
            x[:g, :g] += before
            x = U @ x @ U.conj().T
            x[:g, :g] += 0.5 * self.photons(U @ rho @ U.conj().T)
            rho = x
        return rho

    def pump(self, ground, us):
        """the ground density matrix after the pumping light and the decay that follows"""
        g = NG * self.N
        rho = np.zeros((g + self.ne * self.N,) * 2, complex)
        rho[:g, :g] = ground
        return self.run(self.run(rho, us, self.light), DECAY_US, self.dark)[:g, :g]


def compare(name, x, condition, r_um, cycles, levels=4, start=1, pumps=None):
    """<n> and the share of the atoms outside the home sublevel after each cycle of a scheme of core.raman_schemes, for an atom that starts in the axial level start of the home sublevel: from the whole density
    matrix and from the chain of core.raman_cooling. pumps replaces the light of the scheme"""
    N, pulse, pumps = levels, RS.pulse(name, x, condition, 0.0), pumps or RS.light(name, x, condition)
    est = RC.Estimate(condition.start, N, RS.FIELD_G, home=RS.SCHEMES[name]["pair"][0], other=RS.SCHEMES[name]["pair"][1])
    core = RC.Core(RS.FIELD_G, pumps, (pulse,), est.home, est.other, levels=N, nodes=est.nodes)
    j = int(round(r_um / core.dr))
    atom, chain = Whole(RS.FIELD_G, pumps, core.radii[j], N), est.cycle(core, x[3])[j]
    U, us = np.eye(2 * N, dtype=complex), len(core.pulses[0]) * RC.STEP_US
    for step in core.pulses[0]:
        U = U @ step[j]
    P = np.kron(np.eye(NG), np.diag(np.exp(-1j * core.sites[j]["E"] * us))).astype(complex)
    pair = np.concatenate([core.home * N + np.arange(N), core.other * N + np.arange(N)])
    P[np.ix_(pair, pair)] = U.T
    rho, row, ladder, home = np.zeros((NG * N, NG * N), complex), np.zeros(NG * N), np.tile(np.arange(N), NG), slice(core.home * N, (core.home + 1) * N)
    rho[core.home * N + start, core.home * N + start] = row[core.home * N + start] = 1.0
    out = dict(r_um=float(core.radii[j]), whole=[], chain=[], outside_whole=[], outside_chain=[], trace=[])
    for _ in range(cycles):
        rho, row = atom.pump(P @ rho @ P.conj().T, x[3]), row @ chain
        for key, v in (("whole", np.real(np.diag(rho))), ("chain", row)):
            out[key].append(float(v @ ladder / v.sum()))
            out["outside_" + key].append(float(1 - v[home].sum() / v.sum()))
        out["trace"].append(float(np.real(np.trace(rho))))
    return out
