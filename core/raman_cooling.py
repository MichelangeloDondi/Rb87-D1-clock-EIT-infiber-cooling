"""Raman sideband cooling of the moving cloud, pulsed or continuous, for the comparison with EIT cooling (chapters 36 and 37).

Two beams far below the D2 line travel in opposite directions along the fiber and couple the home sublevel a to a sublevel b of the other hyperfine level, both with the same m. A pulse of the two-photon
detuning delta below the transition takes an atom from the axial level n to n - 1 where the red sideband is resonant. Light on the D2 line then pumps it back to a. In the frame of the pulse the state of
an atom at the distance r from the axis evolves with

    H / hbar = sum_n omega_n(r) |n><n| + delta |b><b| + (Omega(t) p(r) / 2) [ |b><a| exp(i k_R z) + h.c. ],        k_R = k_1 + k_2,                                              (1)

where p(r) is the profile of the guided mode, since the Rabi frequency follows the product of the two amplitudes. The pumping light acts between the pulses. Each of its tones takes a ground sublevel g to
g' at the rate of core.interference, Eq. (1), with the recoil of the absorbed and of the emitted photon. The pumping keeps no coherence between ground sublevels. In continuous cooling both kinds of light
act at once: each time step applies Eq. (1) and then the decay of the amplitudes at half the pumping rates, with their quantum jumps.

The atoms are those of core.trajectories.Cloud and move across the core in the force of core.orbits, with their axial state followed from node to node as there. An atom is lost on the wall, by a recoil
above the levels kept, or on entering a site that binds fewer levels than it occupies."""
from dataclasses import dataclass
from functools import lru_cache

import numpy as np
from scipy.linalg import expm

from .collisions import Collisions
from . import constants as C, d1, ensemble as EN, motion as MO, orbits as OB, structure, trajectories as TR, trap

import config

NODES, LEVELS, STEP_US, SUBSTEP_US, DIRECTIONS = 40, 16, 2.0, 0.1, 6
PARTS = 4                                                          # of a time step, over which the shape of a pulse is held. Held over whole steps of 2 us its spectrum would repeat every 500 kHz, and drive
                                                                   # the blue sidebands
TILT_DEG = 0.0                                                   # of the field from the fiber: the light along the fiber then has parts of the other polarizations about the field
NG = len(structure.STATES)
FORCE_STEPS = 4                                                    # time steps after which the mean of the depth operator, which enters the radial force, is taken again
TENSOR = {"D1": "diagonal", "D2": "full"}                          # the tensor light shift of the excited sublevels by the lattice: "full" mixes them, "diagonal" leaves them at rest
ETA_RATIO = C.D1["wavelength_nm"] / C.D2["wavelength_nm"]          # of the Lamb-Dicke parameter of the light near 780 nm to that at 795 nm


@dataclass(frozen=True)
class Pump:
    """a tone of the pumping light: the ground level F and the excited level F' of its transition, its detuning from the resonance of a mean sublevel on the axis (MHz), its polarization (+1 or -1 about the
    fiber), its direction along the fiber, its Rabi frequency on the axis for a dipole factor of one (MHz) and its line. of names the polarizations whose transitions give the mean, its own one by default.
    The two parts of linearly polarized light have of = (1, -1) and thus one frequency, and the opposite component of an impure beam has the polarization of the beam"""
    F: int
    excited: int
    detuning_MHz: float
    q: int
    direction: int
    rabi_MHz: float
    line: str = "D2"
    of: tuple = None

    def resonances(self, axis):
        """the frequencies of its transitions on the axis (MHz), whose mean is its reference"""
        q = self.of or (self.q,)
        return [axis.transition_MHz(g, e) for g in structure.STATES for e in axis.excited if g[0] == self.F and e[0] == self.excited and e[1] - g[1] in q]


SAMPLED = "at the ends of the cycles"                              # where evaluate() reads <n>, an input of every stored cloud


def clocked(us):
    """a duration as the clock of the propagation gives it, whole steps of STEP_US and at least one"""
    return STEP_US * max(int(round(us / STEP_US)), 1)


@dataclass(frozen=True)
class Pulse:
    """a Raman pulse: its detuning below the carrier (kHz, positive on the red sidebands), at its start and at its end, its Rabi frequency on the axis at the peak (kHz), its duration (us) and its shape,
    "blackman" or "square". phase is that of its beams (rad) relative to the state that the pulse before it left, which matters where the light between the two leaves a part of the coherence"""
    delta_kHz: float
    rabi_kHz: float
    duration_us: float
    end_kHz: float = None
    shape: str = "blackman"
    phase: float = 0.0
    shift: float = 0.0                                             # the light shift of the transition over the Rabi frequency, and the part of it on the axis that the frequency of the beams follows (core.one_laser)
    follow: float = 0.0
    steady_kHz: float = 0.0                                        # a light shift of the transition on the axis by other light, which grows with the profile of the mode and stays while the pulse rises and falls

    def steps(self):
        """for each time step of the pulse the pairs (Rabi frequency, detuning), both in rad/us, of its PARTS parts"""
        n = PARTS * int(round(clocked(self.duration_us) / STEP_US))
        t = (np.arange(n) + 0.5) / n
        w = 0.42 - 0.5 * np.cos(2 * np.pi * t) + 0.08 * np.cos(4 * np.pi * t) if self.shape == "blackman" else np.ones(n)
        end = self.delta_kHz if self.end_kHz is None else self.end_kHz
        q = [(2e-3 * np.pi * self.rabi_kHz * a, 2e-3 * np.pi * (self.delta_kHz + (end - self.delta_kHz) * s)) for a, s in zip(w, t)]
        return [q[i:i + PARTS] for i in range(0, n, PARTS)]


@lru_cache(maxsize=512)
def _structure(B_G, U_MHz, tilt, line):
    """the sublevels of a line at one field and depth, which every tone of a search asks for again"""
    return d1.Structure(B_G, U_MHz, tilt, line, TENSOR[line])


@lru_cache(maxsize=512)
def _motion(p, levels):
    """the axial levels of a site where the lattice has the share p of its power on the axis: their number n, their energies E, the depth operator S, the recoil of the two Raman beams (raman) and that of
    a pumping photon absorbed along +z, along -z or from the side and emitted into each of the DIRECTIONS (kick). They do not depend on the light, and a search asks for the same sites again and again"""
    eta, m = trap.lamb_dicke(config.TRAP_POWER_W) * ETA_RATIO * p ** -0.25, MO.Lattice(config.TRAP_POWER_W * p)
    n, u = min(levels, m.bound), np.polynomial.legendre.leggauss(DIRECTIONS)[0]
    E = np.zeros(levels)
    E[:n] = m.energies(n)
    pad = lambda A: np.pad(A, ((0, levels - n), (0, levels - n)))
    return dict(n=n, E=E, S=pad(m.depth_operator(n)), raman=pad(m.recoil(n, 2 * eta)), kick={(s, k): pad(m.recoil(n, eta * (s - u[k]))) for s in (1, -1, 0) for k in range(DIRECTIONS)})


class Core:
    """the sites across the core at NODES radii up to the wall: their axial levels, the operators of the photons and of the depth, the propagators of the pulses and the rates of the pumping light, at the
    field B_G along the fiber"""

    def __init__(self, B_G, pumps, pulses, home=(1, -1), other=(2, -1), levels=LEVELS, nodes=NODES, photons=(0.0, 0.0), flips=0.0, echo=(0.0, 0.0), scattered=None, light=None):
        """photons: the photons that an atom on the axis scatters from the Raman beams in one pulse, and those of them that change its hyperfine level. flips: the probability on the axis that the phase
        noise of these beams transfers an atom in one pulse. echo: Raman light that a surface sends back along the fiber at its own frequency, as the amplitudes, over that of the two beams, of the
        pairs that travel in one direction, which give no recoil, and of the pair that travels against the two beams.
        scattered: for beams close to the line the probability on the axis that an atom scatters one of their photons in a pulse, from each ground sublevel (row) into each other one (column), in place of photons. light: the profile of the Raman beams
        and of the pumping light, where it is not that of the lattice (core.modes.guided)"""
        self.photons, self.flips, self.echo, self.scattered = photons, flips, echo, scattered
        self.r_cut, self.r_wall, self.N = OB.cut_radius_um(), TR.wall_radius_um(), levels
        self.dr = self.r_cut / (nodes - 1)
        self.radii = self.dr * np.arange(int(np.floor(self.r_wall / self.dr + 1e-9)) + 1)
        self.home, self.other = structure.STATES.index(home), structure.STATES.index(other)
        self.sites = []
        u, w = np.polynomial.legendre.leggauss(DIRECTIONS)
        self.directions = {True: np.cumsum(w * 3 / 8 * (1 + u ** 2)), False: np.cumsum(w * 3 / 4 * (1 - u ** 2))}           # of a sigma and of a pi photon
        for r in self.radii:
            p = float(trap.profile(r))
            beam = p if light is None else float(light(r))
            self.sites.append(dict(p=p, beam=beam, **_motion(round(p, 12), levels), **(self.pumping(pumps, B_G, p) if light is None else self.pumping(pumps, B_G, p, beam))))
        self.bound = np.array([q["n"] for q in self.sites])
        self.rate = np.array([q["rate"] for q in self.sites])                                                  # of the photons from each ground sublevel (1/us)
        self.pulses = [self.propagators(q) for q in pulses]
        self.side = pumps[0].q == 0                                # the pumping light comes from the side and gives no recoil along the fiber

    def pumping(self, pumps, B_G, p, beam=None):
        """the rate (1/us) at which the pumping light takes a photon from each ground sublevel at the node where the lattice has the profile p and this light the profile beam (p by default), and the cumulative shares of its channels (final sublevel, direction of the
        absorbed photon, whether the emitted one is a sigma photon)"""
        states, channels, weight, beam = structure.STATES, [], [], p if beam is None else beam
        for t in pumps:
            S, axis = (_structure(B_G, trap.depth_MHz() * q, np.radians(TILT_DEG), t.line) for q in (p, 1.0))
            G = S.gamma
            f = np.mean(t.resonances(axis)) + t.detuning_MHz
            drive = d1.TWO_PI * t.rabi_MHz * (np.sqrt(beam) * S.L[t.q] if t.q else S.A[0])                # pi light comes from the side, with the same intensity across the core and no recoil along the fiber
            D = d1.TWO_PI * (f - (S.Ee[:, None] - S.Eg[None, :]))
            a = 0.5 * drive / (D + 0.5j * np.sqrt(G ** 2 + 2 * np.abs(drive) ** 2))
            for q in (-1, 0, 1):
                R = G * np.abs(S.A[q].conj().T @ a) ** 2                                                       # (final, initial)
                for f2 in range(NG):
                    channels.append((f2, t.direction, q != 0))
                    weight.append(R[f2])
        weight = np.array(weight)
        total = weight.sum(axis=0)
        return dict(rate=total, channels=channels, cumulative=np.cumsum(weight, axis=0) / np.maximum(total, 1e-300))

    def propagators(self, pulse):
        """[steps][node] of the pulse on the states |a, n> and |b, n>, for the row of amplitudes"""
        N, out = self.N, []
        H = np.zeros((len(self.sites), 2 * N, 2 * N), complex)
        kick = [q["raman"] if self.echo == (0.0, 0.0) else q["raman"] + self.echo[0] * np.diag(1.0 * (np.arange(N) < q["n"])) + self.echo[1] * q["raman"].conj() for q in self.sites]
        last = None
        for step in pulse.steps():
            if step == last:                                       # a pulse of constant power and frequency has one propagator for all its steps
                out.append(out[-1])
                continue
            U, last = np.eye(2 * N, dtype=complex), step
            for rabi, delta in step:
                for h, q, R in zip(H, self.sites, kick):
                    h[:N, :N], h[N:, N:] = np.diag(q["E"]), np.diag(q["E"] + delta + (pulse.shift * rabi + 2e-3 * np.pi * pulse.steady_kHz) * (q["beam"] - pulse.follow))
                    h[N:, :N] = 0.5 * rabi * q["beam"] * R
                    h[:N, N:] = h[N:, :N].conj().T
                E, V = np.linalg.eigh(H)
                U = (V * np.exp(-1j * E * STEP_US / PARTS)[:, None, :]) @ V.conj().transpose(0, 2, 1) @ U
            out.append(U.transpose(0, 2, 1))
        if pulse.phase:
            out[0] = out[0].copy()
            out[0][:, N:] *= np.exp(1j * pulse.phase)
        return out


class _Sites:
    """the sites of a Core as core.collisions reads those of core.trajectories: their number of levels kept, and for each node the levels bound there and the operators of the motion"""

    def __init__(self, core):
        self.N, self.nodes = core.N, [dict(N=q["n"], motion=MO.Lattice(config.TRAP_POWER_W * q["p"])) for q in core.sites]


def follow(core, cycle, cld, times_us, seed, idx=None, partners=None, state=None):
    """the atoms idx of the cloud cld through the cycle, a list of ("pulse", number of the pulse), ("pump", duration in us) and ("both", number of the pulse), the pulse with the pumping light on, that
    repeats until the last of times_us and then ends whole. Returns <n> of each atom at times_us (nan once it is lost), the shares of its state in the home sublevel and in the axial ground level at the end, the photons it scattered, and upper, the share of its state in F = 2 at times_us
    (nan for an atom lost from F = 1, and one for an atom lost from F = 2). With partners (core.collisions.Partners) the atoms collide with those that share their sites,
    and hits is the number of collisions of each. state holds the positions, the velocities, the amplitudes and the atoms still trapped at the end, and another run can start from it"""
    idx = np.arange(len(cld)) if idx is None else np.asarray(idx)
    rng, N, M = np.random.default_rng((31, seed)), core.N, len(idx)
    pos, vel, level = cld.pos[idx].copy(), cld.vel[idx].copy(), np.minimum(cld.levels[idx], N - 1)
    psi = np.zeros((M, NG, N), complex)
    psi[np.arange(M), core.home, level] = 1.0
    alive, photons, ladder = np.ones(M, bool), np.zeros(M, int), np.arange(N)
    if state is not None:
        pos, vel, psi, alive = (np.array(state[k]) for k in ("pos", "vel", "psi", "alive"))
    S, E = np.array([q["S"] for q in core.sites]), np.array([q["E"] for q in core.sites])
    out, t, k, times, pair = np.full((len(times_us), M), np.nan), 0.0, 0, list(times_us), [core.home, core.other]
    upper, seen = np.full((len(times_us), M), np.nan), np.zeros(M)
    in_F2 = [i for i, g in enumerate(structure.STATES) if g[0] == 2]
    collisions, sites = (Collisions(partners, (31, seed)), _Sites(core)) if partners is not None else (None, None)
    in_upper = lambda k: np.sum(np.abs(psi[k][:, in_F2]) ** 2, axis=(1, 2)) / np.sum(np.abs(psi[k]) ** 2, axis=(1, 2))
    node_of = lambda x: np.minimum(np.rint(np.hypot(x[:, 0], x[:, 1]) / core.dr).astype(int), len(core.radii) - 1)

    def depth(node):
        both = np.concatenate([psi.real, psi.imag], axis=1)       # S is real and symmetric
        return np.sum(both * np.matmul(both, S[node]), axis=(1, 2)) / np.maximum(np.sum(both ** 2, axis=(1, 2)), 1e-300)
    s_now = depth(node_of(pos))
    acc = OB.acceleration(pos, s_now)

    def move():
        """one time step of the radial motion, with the losses. Returns the node of every atom at its middle"""
        nonlocal pos, vel, acc
        vel += 0.5 * STEP_US * acc
        mid = pos + 0.5 * STEP_US * vel
        pos += STEP_US * vel
        hit = alive & (np.maximum(np.hypot(*mid.T), np.hypot(*pos.T)) >= core.r_wall)
        seen[hit], alive[hit] = in_upper(hit), False
        node = node_of(mid)
        few = np.nonzero(alive & (core.bound[node] < N))[0]
        if len(few):
            above = np.arange(N)[None, :] >= core.bound[node[few]][:, None]
            p = np.sum(np.abs(psi[few]) ** 2, axis=1)
            high = (p * above).sum(axis=1) / p.sum(axis=1)
            gone = rng.random(len(few)) < high
            seen[few[gone]], alive[few[gone]] = in_upper(few[gone]), False
            stay = few[~gone]
            psi[stay] = np.where(above[~gone][:, None, :], 0.0, psi[stay]) / np.sqrt(1 - high[~gone])[:, None, None]
        return node

    def finish(node):
        nonlocal vel, acc, s_now
        if collisions is not None:
            for m in collisions.step(sites, psi.reshape(M, -1), node, pos, vel, alive, STEP_US):
                seen[m], alive[m] = in_upper(np.array([m]))[0], False
        psi[~alive] = 0.0
        psi[~alive, core.home, 0] = 1.0                            # a state that the steps leave alone
        if int(round(t / STEP_US)) % FORCE_STEPS == 0:
            s_now = depth(node_of(pos))
        acc = OB.acceleration(pos, s_now)
        vel += 0.5 * STEP_US * acc

    def scatter(node, free=True):
        """one time step of the pumping light, with the free evolution of the axial levels unless a pulse has just propagated them. The atoms wholly in the home sublevel, which is nearly dark, take it as
        a whole, and the others in steps SUBSTEP_US. With the pulse on, the atoms in the two sublevels of the pair take it as a whole unless a quantum jump falls into it"""
        R, w = core.rate[node], np.sum(np.abs(psi) ** 2, axis=2)
        total = w.sum(axis=1)
        if free:
            inside = w[:, core.home] > (1 - 1e-9) * total
            excited = rng.random(M) < 1 - np.exp(-R[:, core.home] * STEP_US)
            psi[:] *= np.where(inside & ~excited, 1.0, 0.0)[:, None, None] * (np.exp(-1j * E[node] * STEP_US)[:, None, :] - 1) + 1
        else:
            inside = w[:, pair].sum(axis=1) > (1 - 1e-9) * total
            fade = np.exp(-R * STEP_US)
            excited = rng.random(M) < 1 - np.sum(w * fade, axis=1) / total
            psi[:] *= np.where((inside & ~excited)[:, None], np.sqrt(fade), 1.0)[:, :, None]
        act = np.nonzero(alive & (~inside | excited))[0]
        if not len(act):
            return
        first, sub, r = inside[act], psi[act], R[act]
        turn, damp = np.exp(-1j * E[node[act]] * SUBSTEP_US * free)[:, None, :], np.exp(-0.5 * r * SUBSTEP_US)[:, :, None]
        for k in range(int(round(STEP_US / SUBSTEP_US))):
            w = np.sum(np.abs(sub) ** 2, axis=2)
            w /= np.maximum(w.sum(axis=1, keepdims=True), 1e-300)
            leave = w * (1 - damp[:, :, 0] ** 2)
            jump = alive[act] & ((rng.random(len(act)) < leave.sum(axis=1)) | (first if k == 0 else False))
            sub *= damp * turn
            rows = np.nonzero(jump)[0]
            for m, d in zip(rows, rng.random((len(rows), 4))):
                q, atom = core.sites[node[act[m]]], act[m]
                g = int(np.searchsorted(np.cumsum(leave[m]), d[0] * leave[m].sum()))
                f, s, sigma = q["channels"][min(int(np.searchsorted(q["cumulative"][:, g], d[1])), len(q["channels"]) - 1)]
                a = min(int(np.searchsorted(core.directions[sigma], d[2])), DIRECTIONS - 1)
                new = q["kick"][s, a] @ sub[m, g]
                size = np.sum(np.abs(new) ** 2)
                if d[3] * np.sum(np.abs(sub[m, g]) ** 2) > size:                 # a recoil above the levels kept
                    seen[atom], alive[atom] = structure.STATES[g][0] == 2, False
                    continue
                sub[m] = 0.0
                sub[m, f] = new / np.sqrt(size)
                photons[atom] += 1
        psi[act] = sub

    def disturb(node):
        """what the Raman beams do beside the pulse: a photon gives its recoil and may change the hyperfine level, and the phase noise transfers an atom on the carrier or on a sideband, with the recoil of
        both beams. The noise is the same at all of these frequencies"""
        p = np.array([q["beam"] for q in core.sites])[node]
        if core.scattered is not None:
            share = np.sum(np.abs(psi) ** 2, axis=2)
            each = share / np.maximum(share.sum(axis=1, keepdims=True), 1e-300) * core.scattered.sum(axis=1)[None, :]
            for m in np.nonzero(alive & (rng.random(M) < each.sum(axis=1) * p))[0]:
                g = int(np.searchsorted(np.cumsum(each[m]), rng.random() * each[m].sum()))
                f = int(np.searchsorted(np.cumsum(core.scattered[g]), rng.random() * core.scattered[g].sum()))
                a = min(int(np.searchsorted(core.directions[True], rng.random())), DIRECTIONS - 1)
                new = core.sites[node[m]]["kick"][rng.choice((1, -1)), a] @ psi[m, g]
                size = np.sum(np.abs(new) ** 2)
                if rng.random() * np.sum(np.abs(psi[m, g]) ** 2) > size:
                    seen[m], alive[m] = in_upper(np.array([m]))[0], False
                    continue
                psi[m] = 0.0
                psi[m, f] = new / np.sqrt(size)
                photons[m] += 1
        for m in np.nonzero(alive & (rng.random(M) < core.photons[0] * p))[0]:
            a = min(int(np.searchsorted(core.directions[True], rng.random())), DIRECTIONS - 1)
            new = psi[m] @ core.sites[node[m]]["kick"][rng.choice((1, -1)), a].T
            size = np.sum(np.abs(new) ** 2)
            if rng.random() * np.sum(np.abs(psi[m]) ** 2) > size:
                seen[m], alive[m] = in_upper(np.array([m]))[0], False
                continue
            psi[m] = new / np.sqrt(size)
            photons[m] += 1
            if rng.random() * core.photons[0] < core.photons[1]:
                psi[m][pair] = psi[m][pair[::-1]]
        for m in np.nonzero(alive & (rng.random(M) < core.flips * p ** 2))[0]:
            new = psi[m] @ core.sites[node[m]]["raman"].T
            size = np.sum(np.abs(new) ** 2)
            if rng.random() * np.sum(np.abs(psi[m]) ** 2) > size:
                seen[m], alive[m] = in_upper(np.array([m]))[0], False
                continue
            psi[m] = new / np.sqrt(size)
            psi[m][pair] = psi[m][pair[::-1]]

    def record():
        while times and t >= times[0] - 1e-6:
            p = np.sum(np.abs(psi) ** 2, axis=1)
            out[len(times_us) - len(times)] = np.where(alive, (p @ ladder) / p.sum(axis=1), np.nan)
            seen[alive] = in_upper(alive)
            upper[len(times_us) - len(times)] = np.where(alive, seen, np.where(seen > 0.5, 1.0, np.nan))
            times.pop(0)
    rest = [g for g in range(NG) if g not in pair]
    while times or k % len(cycle):
        kind, what = cycle[k % len(cycle)]
        k += 1
        if kind in ("pulse", "both"):
            for row in core.pulses[what]:
                node = move()
                for j in np.unique(node[alive]):
                    g = np.nonzero(alive & (node == j))[0]
                    psi[np.ix_(g, pair)] = (psi[np.ix_(g, pair)].reshape(len(g), 2 * N) @ row[j]).reshape(len(g), 2, N)
                psi[:, rest] *= np.exp(-1j * E[node] * STEP_US)[:, None, :]
                if kind == "both":
                    scatter(node, free=False)
                finish(node)
                t += STEP_US
                record()
            if core.photons[0] or core.flips or core.scattered is not None:
                disturb(node)
        else:
            for _ in range(int(round(clocked(what) / STEP_US))):
                node = move()
                scatter(node)
                finish(node)
                t += STEP_US
                record()
    p = np.abs(psi) ** 2
    share, ground = (q / p.sum(axis=(1, 2)) for q in (p[:, core.home].sum(axis=1), p[:, :, 0].sum(axis=1)))
    return dict(n=out, home=np.where(alive, share, np.nan), ground=np.where(alive, ground, np.nan), photons=photons, alive=alive, upper=upper, state=dict(pos=pos, vel=vel, psi=psi, alive=alive),
                hits=None if collisions is None else collisions.each)


def readings(core, cycle, times_us):
    """(all times, ends, late): the end of the cycle at or after each of times_us, and every end in the window of core.ensemble, or the last four of a run of another length"""
    period = sum(clocked(q) if kind == "pump" else STEP_US * len(core.pulses[q]) for kind, q in cycle)
    ends = period * np.ceil(np.asarray(times_us, float) / period - 1e-9)
    first, last = EN.WINDOW_US
    late = period * np.arange(np.ceil(first / period - 1e-9), np.floor(last / period + 1e-9) + 1) if times_us[-1] == last else ends[-4:]
    return np.unique(np.concatenate([ends, late])), ends, late


def evaluate(core, cycle, count, campaign, start="default", times_us=(1e3, 2e3, 3e3, 5e3, 7e3, 8e3, 9e3, 1e4), seed=0, partners=None, cld=None):
    """<n> of the cloud against the time with its standard error, the share of the atoms still trapped, the photons of each atom and the shares of the trapped atoms in the home
    sublevel and in the axial ground level at the end. During a pulse the atoms are in superpositions of the axial levels, so that every value is taken at the end of a cycle, the first one that ends at or
    after the time. n_window is the mean over all cycles that end in the window of core.ensemble, or over the last four times of a run of another length. cld: atoms of another population, in the place of
    those of core.ensemble.cloud"""
    cld = EN.cloud(count, campaign, core.N, start) if cld is None else cld
    every, ends, late = readings(core, cycle, times_us)
    r = follow(core, cycle, cld, every, seed, partners=partners)
    r["n"], window = r["n"][np.searchsorted(every, ends)], np.mean(r["n"][np.searchsorted(every, late)], axis=0)          # nan for an atom lost
    mean, sem, kept = TR.stratified(r["n"], cld.atom, cld.weights, cld.counts)
    late, late_sem, _ = TR.stratified(window[None, :], cld.atom, cld.weights, cld.counts)
    per = cld.weights[cld.atom] / cld.counts[cld.atom]
    mean_of = lambda a: float(np.nansum(per * a) / np.sum(per[np.isfinite(a)]))
    return dict(times_us=list(times_us), n_t=mean.tolist(), sem_t=sem.tolist(), kept_t=kept.tolist(), n_window=float(late[0]), sem_window=float(late_sem[0]), lost_10ms=float(1 - kept[-1]),
                home=mean_of(r["home"]), P0=mean_of(r["ground"]), photons=float(per @ r["photons"] / per.sum()))


# a quick estimate for searches --------------------------------------------------------------------------------------------------------------------
ORBIT_SAMPLES, QUICK_NODES = 400, 20


def visits(start, radii):
    """the weights of the orbits of the cloud and the share of its period that each orbit spends at each radius of the grid"""
    orbits, rows = TR.atoms(start)
    w, share = np.zeros(len(orbits)), np.zeros((len(orbits), len(radii)))
    for i, q, _, _ in rows:
        w[i] += q
    for i, o in enumerate(orbits):
        period, path = OB.motion(o["E_uK"], o["L"])
        y = path.sol((np.arange(ORBIT_SAMPLES) + 0.5) * period / ORBIT_SAMPLES)
        node = np.minimum(np.rint(np.hypot(y[0], y[1]) / (radii[1] - radii[0])).astype(int), len(radii) - 1)
        share[i] = np.bincount(node, minlength=len(radii)) / ORBIT_SAMPLES
    return w / w.sum(), share


def read_sidebands(kHz, share, low_kHz=140.0, high_kHz=440.0):
    """<n> as an experiment reads it from a spectrum, the share of the atoms transferred at each detuning from the carrier: the ratio r of the areas of the first red and of the first blue sideband, between
    low_kHz and high_kHz from the carrier, gives r / (1 - r), which is <n> for a thermal distribution"""
    f, y = np.asarray(kHz, float), np.asarray(share, float)
    red, blue = (np.sum(y[k]) for k in ((f >= -high_kHz) & (f <= -low_kHz), (f >= low_kHz) & (f <= high_kHz)))
    return float(red / (blue - red))


class Estimate:
    """<n> of the cloud of a start after repeated cycles of one pulse and one pumping time, from a Markov chain of the populations of the eight ground sublevels and their axial levels. An atom visits the
    distances of its orbit in proportion to the time that it spends there, and each cycle finds it at one of them. The coherence between two pulses and the motion during a pulse are left out. follow() gives
    the values that the chapter quotes"""

    def __init__(self, start, levels, B_G, nodes=QUICK_NODES, home=(1, -1), other=(2, -1)):
        self.home, self.other = home, other
        self.start, self.levels, self.B_G, self.nodes, self.orbits = start, levels, B_G, nodes, None

    def cycle(self, core, pump_us, shaken=0.0, pushed=0.0, struck=None):
        """the matrix of one cycle at every node, on the row of the populations of (sublevel, level). shaken is pi^2 nu^2 S(2 nu) of the noise of the lattice depth on the axis (1/us), which moves an
        atom by two levels, and pushed the quanta that a shaken lattice gives an atom on the axis in each us (core.level_rates.push_rate). struck holds the collisions of an atom in each us and the shares of
        the axial levels after one from n = 0 (core.level_rates.Estimate)"""
        N, out, pump_us = self.levels, [], clocked(pump_us)
        period = len(core.pulses[0]) * STEP_US + pump_us
        k, heat = np.arange(2, N), np.zeros((N, N))
        heat[k - 2, k] = heat[k, k - 2] = k * (k - 1) / 8
        heat -= np.diag(heat.sum(axis=1))
        push = np.diag(np.arange(1.0, N), 1) + np.diag(np.arange(1.0, N), -1)          # one level up or down
        push -= np.diag(push.sum(axis=1))
        pair = np.concatenate([core.home * N + np.arange(N), core.other * N + np.arange(N)])
        weight = np.diff(np.concatenate([[0.0], core.directions[True]]))
        for j, q in enumerate(core.sites):
            U = np.eye(2 * N, dtype=complex)
            for step in core.pulses[0]:
                U = U @ step[j]
            pulse = np.eye(NG * N)
            pulse[np.ix_(pair, pair)] = np.abs(U) ** 2
            kick = sum(0.5 * w * np.abs(q["kick"][s, a]) ** 2 for s in ((0, 0) if core.side else (1, -1)) for a, w in enumerate(weight)).T          # (level before, level after)
            if core.photons[0] or core.flips:                      # the photons and the phase noise of the Raman beams, as in follow
                swap = np.eye(NG)
                swap[np.ix_([core.home, core.other], [core.home, core.other])] = [[0.0, 1.0], [1.0, 0.0]]
                hit, turn, flip = core.photons[0] * q["beam"], core.photons[1] / max(core.photons[0], 1e-300), core.flips * q["beam"] ** 2
                pulse = pulse @ ((1 - hit) * np.eye(NG * N) + hit * np.kron((1 - turn) * np.eye(NG) + turn * swap, kick)) @ ((1 - flip) * np.eye(NG * N) + flip * np.kron(swap, np.abs(q["raman"]) ** 2))
            if core.scattered is not None:
                B = core.scattered * q["beam"]
                pulse = pulse @ (np.kron(np.diag(1 - B.sum(axis=1)), np.eye(N)) + np.kron(B, kick))
            W, R = np.diff(np.vstack([np.zeros(NG), q["cumulative"]]), axis=0) * q["rate"], np.zeros((NG, NG))
            for (f, _, _), row in zip(q["channels"], W):
                R[f] += row
            out.append(pulse @ expm((np.kron(R.T, kick) - np.kron(np.diag(R.sum(axis=0)), np.eye(N))) * pump_us))
            if shaken:
                out[-1] = out[-1] @ np.kron(np.eye(NG), expm(heat * shaken * q["p"] * period))
            if pushed:
                out[-1] = out[-1] @ np.kron(np.eye(NG), expm(push * pushed * q["p"] ** 1.5 * period))
            if struck:
                to = np.array(struck[1], float)[:N]
                out[-1] = out[-1] @ np.kron(np.eye(NG), (1 - struck[0] * period) * np.eye(N) + struck[0] * period * np.tile(to / to.sum(), (N, 1)))
        return np.array(out)

    def __call__(self, pumps, pulse, pump_us, times_us=(1e3, 3e3, 7e3, 8.5e3, 1e4), shaken=0.0, pushed=0.0, struck=None, **beams):
        """(<n> at times_us, the share of the atoms still in the levels kept)"""
        core = Core(self.B_G, pumps, (pulse,), self.home, self.other, levels=self.levels, nodes=self.nodes, **beams)
        if self.orbits is None:
            self.orbits = visits(self.start, core.radii)
        T, N, period = self.cycle(core, pump_us, shaken, pushed, struck), self.levels, len(core.pulses[0]) * STEP_US + clocked(pump_us)
        n, kept, ladder = np.zeros(len(times_us)), np.zeros(len(times_us)), np.tile(np.arange(N), NG)
        for w, share in zip(*self.orbits):
            q = core.sites[int(np.nonzero(share)[0][-1])]              # the atoms start at the outer turning point
            level = np.where(np.arange(N) < q["n"], np.exp(-q["E"] / (2 * np.pi) * 1e3 / (C.KHZ_PER_UK * config.STARTS[self.start][1])), 0.0)
            p, M, done = np.zeros(NG * N), np.tensordot(share, T, 1), 0
            p[core.home * N:(core.home + 1) * N] = level / level.sum()
            four = np.linalg.matrix_power(M, 4)                    # a row times a matrix takes far less time than the product of two matrices
            for i, t in enumerate(times_us):
                more, done = int(round(t / period)) - done, int(round(t / period))
                for step in [four] * (more // 4) + [M] * (more % 4):
                    p = p @ step
                n[i] += w * (p @ ladder)
                kept[i] += w * p.sum()
        return n / kept, kept
