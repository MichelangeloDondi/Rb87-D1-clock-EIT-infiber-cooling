"""The moving cloud under two radio-frequency tones on the acousto-optic modulator of the returned beam (chapter 18).

The two tones, xi in amplitude and Delta f apart, give the sound wave an envelope e = 1 + xi exp(i phi) with phi = 2 pi Delta f t. A pass of the modulator diffracts the
amplitude sin(k |e|) e / |e|, with k set by the EFFICIENCY at the peak of the drive (Eq. T.51 of the theory). The light passes twice, so that every returned tone of the
settings carries the square of this amplitude. It is a first line at the frequency of the settings, a second one lower by Delta f and weaker ones, 2 xi and xi^2 in amplitude
where the modulator diffracts little (Eq. T.50). A negative Delta f puts them above the first. envelope() has the first line at the amplitude 1.

The probe on the coherent blocks enters the Hamiltonian with E(t), so that the generator of core.d1.Model is periodic in time. Every other coupling of a returned tone is
eliminated, and its rates and shifts take the mean |E|^2, since they are slow against the beat. The period of the beat holds a whole number of time steps of
the trajectories (core.trajectories.follow), and each step is split into PARTS parts. Within a part the envelope has its value at the middle of the part, and the propagator is
exact. This replaces the phase of the beat by steps of 2 pi Delta f dt / PARTS, and the false lines of such a staircase lie 1 / (part) = 2 MHz away from the true ones, far from
every narrow resonance.

The excited amplitudes follow those of the two ground sublevels of a block within some ten nanoseconds. The state holds the ground amplitudes alone, and the excited ones are
S(phi) times them, with S from the slow eigenvectors of the effective Hamiltonian at the phase phi (as core.trajectories.SlavedSites). A photon is emitted at the end of the part
in which the norm falls below its threshold, 0.25 us too late on average."""
from dataclasses import replace

import numpy as np

from . import cloud, constants as C, orbits as OB, trajectories as TR

PARTS = 4
EFFICIENCY = 0.85                       # of one pass of the modulator at the peak of its drive, as in the setup figure of the README
_PHASES = 2 * np.pi * np.arange(256) / 256


def separation_kHz(steps, step_us):
    """the separation of the two drive tones whose beat has a period of steps time steps"""
    return 1e3 / (steps * step_us)


def field(xi, phase, efficiency=EFFICIENCY):
    """the returned field at the phase of the beat over that of one tone, for a drive whose peak is that of one tone"""
    e, k = 1 + xi * np.exp(1j * np.asarray(phase)), np.arcsin(np.sqrt(efficiency))
    size = np.maximum(np.abs(e), 1e-12)
    return (np.sin(k * size / (1 + xi)) * e / size) ** 2 / efficiency


def lines(xi, count=3, efficiency=EFFICIENCY):
    """the powers of the first lines, each lower by Delta f than the one before, over the power that one tone returns, and the sum of all of them"""
    amplitude = np.fft.fft(field(xi, _PHASES, efficiency)) / len(_PHASES)
    return [float(abs(a) ** 2) for a in amplitude[:count]], float(np.sum(np.abs(amplitude) ** 2))


def envelope(xi, phase):
    """the returned field with its first line at the amplitude 1"""
    return field(xi, phase) / np.mean(field(xi, _PHASES))


def mean_power(xi):
    """the mean of |E|^2: the power of all the lines over that of the first"""
    return float(np.mean(np.abs(envelope(xi, _PHASES)) ** 2))


class BeatSites(TR.Sites):
    """the Sites of a problem with the attribute beat = (xi, the steps in one period, the sign of Delta f). turn(i) sets the propagators of the time step i"""

    def __init__(self, problem, s, nodes=TR.NODES, levels=OB.LEVELS, step_us=TR.STEP_US, emission=None):
        xi, period, sign = problem.beat
        self.period = int(period)
        self.r_cut, self.r_wall = OB.cut_radius_um(), TR.wall_radius_um()
        self.line = getattr(problem, "line", "D1")
        self.dr, self.step = self.r_cut / (nodes - 1), step_us
        self.radii = self.dr * np.arange(int(np.floor(self.r_wall / self.dr + 1e-9)) + 1)
        phases = sign * 2 * np.pi * (np.arange(self.period * PARTS) + 0.5) / (self.period * PARTS)       # at the middle of each part of the period
        self.E = envelope(xi, phases)
        axis, probe, control = s.tones(problem.model_at(s.B_G))
        self.N, self.nodes = None, []
        for r in self.radii:
            site = cloud.Site(problem, r)
            Nj = min(levels, site.N)
            model = site.model(s)
            tones = s.local(axis, model.S, np.sqrt(site.p)) if hasattr(s, "local") else [replace(t, rabi0_MHz=np.sqrt(site.p) * t.rabi0_MHz) for t in axis]
            strong = [replace(t, rabi0_MHz=np.sqrt(mean_power(xi)) * t.rabi0_MHz) if t.direction < 0 else t for t in tones]
            L = model.build(strong, probe, control, Nj, eta=site.eta, nodes=emission, secular=getattr(problem, "secular", True))
            blocks, H, K, jumps, kernels, _ = L.inputs
            if self.N is None:
                self.N, self.n, self.where = Nj, [2 if n > 1 else 1 for n in blocks], {k: v for k, v in model.where.items() if k[0] == "ground"}
            nd = dict(r_um=float(r), N=Nj, emb=[np.array([i * self.N + k for i in range(n) for k in range(Nj)]) for n in self.n], part=[], slave=[], turns=[], K=[])
            for b, n in enumerate(blocks):
                kb = np.real(np.diag(K[b])).copy()
                if np.abs(K[b] - np.diag(np.diag(K[b]))).max() > 0:
                    raise ValueError("the decay operator is not diagonal")
                nd["K"].append(kb)
                if n == 1:                                                   # a ground sublevel outside the blocks: the same at every phase
                    u = np.diag(np.exp((-1j * np.real(np.diag(H[b])) - 0.5 * kb) * step_us / PARTS))
                    nd["part"].append([u] * len(self.E))
                    nd["slave"].append([np.zeros((0, Nj), complex)] * len(self.E))
                else:
                    V = self._probe(model, tones[probe], b, Nj, site.eta)
                    still = H[b] - 0.5j * K[b] - np.sqrt(mean_power(xi)) * (V + V.conj().T)
                    if np.abs(still[2 * Nj:, :Nj]).max() > 1e-9 * np.abs(V).max():
                        raise ValueError("the coupling of the probe is not that of the model")
                    pairs = [self._slow(still + e * V + np.conj(e) * V.conj().T, 2 * Nj, step_us / PARTS) for e in self.E]
                    nd["part"].append([p[0] for p in pairs])
                    nd["slave"].append([p[1] for p in pairs])
            for k in range(self.period):                                     # the propagators of the whole steps, applied to the states as rows
                turn = []
                for b, n in enumerate(self.n):
                    u = np.eye(n * Nj, dtype=complex)
                    for part in range(PARTS):
                        u = nd["part"][b][k * PARTS + part] @ u
                    U = np.zeros((n * self.N, n * self.N), complex)
                    U[np.ix_(nd["emb"][b], nd["emb"][b])] = u
                    turn.append(np.ascontiguousarray(U.T))
                nd["turns"].append(turn)
            nd.update(self._channels(jumps, kernels, Nj))
            S, E_abs = np.zeros((self.N, self.N)), np.full(self.N, np.nan)
            S[:Nj, :Nj], E_abs[:Nj] = site.motion.depth_operator(Nj), site.motion.absolute(Nj) * 1e3 / C.KHZ_PER_UK
            nd.update(S=S, E_abs=E_abs)
            self.nodes.append(nd)
        cloud._lattice.cache_clear()
        self.levels_of = np.array([nd["N"] for nd in self.nodes])
        self.D = max(self.n) * self.N
        self.u = np.polynomial.legendre.leggauss(self.nodes[0]["w"].shape[1])[0]
        self.level = np.tile(np.arange(self.N), max(self.n)).astype(float)
        self.pairs = np.array([np.hstack([a["S"], b["S"]]) for a, b in zip(self.nodes[:-1], self.nodes[1:])])
        self.turn(0)

    @staticmethod
    def _probe(model, t, b, N, eta):
        """half the coupling of the probe t on the block b, from its first ground sublevel to its excited ones"""
        blk = model.coherent[b]
        V = np.zeros(((2 + len(blk["excited"])) * N,) * 2, complex)
        for i, e in enumerate(blk["excited"]):
            Om = 2 * np.pi * t.rabi0_MHz * model.S.L[t.q][model.S.ge[e], model.S.g[blk["ground"][0]]]
            V[(2 + i) * N:(3 + i) * N, :N] = 0.5 * Om * model.motion.recoil(N, t.direction * eta)
        return V

    @staticmethod
    def _slow(h, ground, time_us):
        """(the propagator of the ground amplitudes over the time, the matrix that gives the excited amplitudes from them), from the slow eigenvectors of h"""
        lam, S = np.linalg.eig(h)
        slow = np.argsort(-lam.imag)[:ground]                                # Im(lambda) = -decay / 2
        R = S[:, slow]
        inv = np.linalg.inv(R[:ground])
        return (R[:ground] * np.exp(-1j * lam[slow] * time_us)) @ inv, R[ground:] @ inv

    @staticmethod
    def _channels(jumps, kernels, N):
        """the jump channels and the recoil kernels in the form that core.trajectories.Sites.jump reads"""
        rows = {}
        for t, src, A, q in jumps:
            A = np.atleast_2d(np.asarray(A, complex))
            nonzero = list(zip(*np.nonzero(A)))
            if nonzero:
                (it, i_s), = nonzero
                rows.setdefault(src, []).append((i_s, t, it, A[it, i_s], q))
        w, Ms = np.array([np.asarray(k[0], float) for k in kernels]), np.array([np.asarray(k[1], complex) for k in kernels])
        return dict(channels={b: dict(zip(("source", "block", "target", "amplitude", "kernel"), map(np.array, zip(*v)))) for b, v in rows.items()}, w=w,
                    Ms=np.ascontiguousarray(Ms.reshape(-1, N)), shape=Ms.shape[:3])

    def turn(self, i):
        self.now = i % self.period
        for nd in self.nodes:
            nd["UT"] = nd["turns"][self.now]

    def within(self, j, b, psi, left, threshold, rng, channels=None):
        """core.trajectories.Sites.within over one whole step, part by part"""
        channels = rng if channels is None else channels
        nd, photons = self.nodes[j], []
        state = psi[nd["emb"][b]]
        for part in range(self.now * PARTS, (self.now + 1) * PARTS):
            state = nd["part"][b][part] @ state
            if np.vdot(state, state).real < threshold:
                res = self.jump(j, b, np.concatenate([state, nd["slave"][b][part] @ state]), channels)
                if res is None:
                    return None, b, threshold, photons
                b, state, u = res
                photons.append(u)
                threshold = rng.random()
        out = np.zeros(self.D, complex)
        out[nd["emb"][b]] = state
        return out, b, threshold, photons


class TwoDrives:
    """a problem of core.ensemble with a second drive tone on the modulator of the returned beam. Its coordinates are those of the problem base and, last, the amplitude xi of the
    second tone over the first. The first returned line carries the Rabi frequencies that the coordinates give, so that the search is free to raise the power of the probe, and the
    returned fraction of the coordinates is that of one tone: the first line returns with the share lines(xi)[0] of it. period is the number of time steps in one beat, and a positive
    sign puts the further lines below the first"""

    def __init__(self, base, period, sign=1):
        self.base, self.period, self.sign, self.beat = base, int(period), sign, (0.0, int(period), sign)
        self.base_identity = TR.problem_identity(base)                       # the sites of two problems are kept apart by their attributes, which a problem inside is not
        self.lower, self.upper = list(base.lower) + [0.0], list(base.upper) + [1.0]
        self.steps, self.tolerances, self.names = list(base.steps) + [0.1], list(base.tolerances) + [0.01], list(base.names) + ["amplitude of the second drive tone"]

    def __getattr__(self, name):
        if name.startswith("__") or name == "base":
            raise AttributeError(name)
        return getattr(self.base, name)

    def inner(self, x):
        """the coordinates of the problem base for the first line"""
        y = np.array(x, float)[:-1]
        y[5] += np.log10(lines(float(x[-1]))[0][0])
        return y

    def settings(self, x):
        self.beat = (float(x[-1]), self.period, self.sign)
        return self.base.settings(self.inner(x))

    def accepts(self, x):
        return self.base.accepts(self.inner(x)) if hasattr(self.base, "accepts") else True

    def clip(self, y):
        return np.clip(np.asarray(y, float), self.lower, self.upper)
