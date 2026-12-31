"""The moving cloud as a chain of axial levels, a deterministic estimate of <n> that takes a second where the trajectories of core.ensemble take minutes. The searches of
chapters 32 and 34 use it, and the trajectories then decide.

At every distance from the axis the rates n -> n - 1 and n - 1 -> n follow from second-order perturbation theory in the coupling of two neighboring axial levels, for the full
internal master equation of core.d1.CoherentModel at the light of that distance. The matrix elements of the recoil are those of the lattice site, so that the Lamb-Dicke
parameter is not expanded. The perturbation is small in the frame in which the first control gives no recoil: there its light shift is the same for every level, and the
probe carries the recoil of both beams (moving_frame).

A photon that cools leaves the atom outside the dark state with the probability b, for the time that the pumps need to bring it back. Its recoils heat it meanwhile. Each atom
is therefore in one of two chains, in the dark state or outside it, with rates that are the averages over its orbit. The orbits and their weights are those of
core.trajectories. The estimate leaves out the losses and the correlation of a photon with the place on the orbit."""
from dataclasses import replace
from functools import lru_cache, partial

import numpy as np
import scipy.linalg as sla
import scipy.sparse as sp
from scipy.sparse.linalg import splu

import config
from . import cloud, constants as C, d1, keep, lindblad as LB, orbits as OB, parameters as par, trajectories as TR, trap

LEVELS = 24                             # axial levels of the chains
PAIRS = (1, 2, 4, 7, 11)                # the upper levels n of the pairs (n - 1, n) that are computed, the rates of the others interpolated
RADII = 16                              # distances from the axis, from zero to the cut of core.orbits. The rates peak where the light shift meets the axial frequency, and with ten a search finds settings whose peaks lie on them
ORBIT_SAMPLES = 400
SPARSE = 400                            # linked elements of the density matrix above which pair_rates takes sparse matrices: a tilted field links all 576 of the D2 line
OUTSIDE_MAX = 0.4                       # above this population outside the dark state the light does not hold the atom there, and the return takes the time NO_RETURN
NO_RETURN = 1e4                         # us
KB_OVER_HBAR = 2 * np.pi * 0.0208366191 # rad/us per uK


class Matrices:
    """the matrices of a generator, without the eigenvectors that core.lindblad.Lindblad prepares for its solves"""

    def __init__(self, H, K, channels, dims):
        self.n, self.N = dims
        self.H, self.K = np.asarray(H, complex), np.asarray(K, complex)
        self.channels = [([np.asarray(A, complex) for A in As], np.array([w for w, _ in kernel], float), np.array([M for _, M in kernel], complex)) for As, kernel in channels]


_RECOILS = {}                           # of each site: the recoil matrices of its photons, which do not depend on the light


def _recoils(motion, site, N, eta, nodes, tilt):
    """core.d1._kernels of the site named site, a number that names its depth, kept in this process"""
    key = (site, N, round(eta, 12), nodes, tilt)
    if site is None or key not in _RECOILS:
        found = d1._kernels(N, eta, nodes, motion, tilt)
        if site is None:
            return found
        _RECOILS[key] = found
    return _RECOILS[key]


def moving_frame(model, tones, N, eta, site=None):
    """the Matrices of model.build in the frame in which the first tone, the control, gives no recoil. The excited sublevels carry its recoil instead: every other retained tone has the
    difference of its recoil to that of the control, and a photon emitted from them the sum. The Doppler term of the excited sublevels, smaller than the detuning by the ratio of the
    axial frequency to it, is left out. site names the depth of the site, for _recoils"""
    make, kernels, first, absorbed = LB.Lindblad, d1._kernels, tones[0].direction, {}

    def moved(N, eta, nodes, motion, tilt):
        d1._kernels = kernels
        out, index = _recoils(motion, site, N, eta, nodes, tilt)
        return out, {**index, **{(0, kind): index[(first, kind)] for kind in ("sigma", "pi")}}

    def absorb(N, tone, eta):
        turn, back = tone.direction - first, tone.reflected
        if (turn, back) not in absorbed:
            absorbed[turn, back] = model.motion.recoil(N, turn * eta) + (back * model.motion.recoil(N, (-tone.direction - first) * eta) if back else 0.0)
        return absorbed[turn, back]
    model.absorbed = absorb
    LB.Lindblad, d1._kernels = Matrices, moved
    try:
        return model.build(tones, 1, 0, N, eta=eta, nodes=4, secular=False)
    finally:
        LB.Lindblad, d1._kernels = make, kernels
        del model.absorbed


@lru_cache(maxsize=64)
def _linked(n, coupled, jumps):
    """the elements (row, column) of the internal density matrix that a generator links to the populations, from the bytes of the pattern of its couplings and those of the patterns of its jumps:
    (rows, columns, index of each element or -1, index of its transpose)"""
    I = np.eye(n)
    pattern = np.frombuffer(coupled, bool).reshape(n, n)
    linked = (np.kron(pattern, I) + np.kron(I, pattern)) > 0
    for bits in jumps:
        r, c = np.nonzero(np.frombuffer(bits, bool).reshape(n, n))
        linked[(r[:, None] * n + r).ravel(), (c[:, None] * n + c).ravel()] = True
    reach = I.ravel() > 0
    while True:
        more = linked[:, reach].any(axis=1) | reach
        if (more == reach).all():
            break
        reach = more
    ro, co = np.divmod(np.nonzero(reach)[0], n)
    place = np.full((n, n), -1)
    place[ro, co] = np.arange(len(ro))
    return ro, co, place, place[co, ro]


def pair_rates(L, E, home, pairs=PAIRS):
    """(down, up, populations, after) of an atom at rest: the rates (1/us) of n -> n - 1 and of n - 1 -> n for the upper levels n of pairs, the stationary populations of the internal states, and
    after = (b, time, share outside, quanta up, quanta down, steps down, steps up): the probability that a cooling photon leaves the atom outside the dark state, the time that an atom outside takes to return, the
    stationary share of the atoms outside, the expected number of transitions 0 -> 1 and 1 -> 0 after the photon, and the rates of the transitions 1 -> 0 and 0 -> 1 of an atom outside. home is the internal state of the
    probe, which the dark state is made of"""
    n, N = L.n, L.N
    I = np.eye(n)
    H, K = L.H.reshape(n, N, n, N), L.K.reshape(n, N, n, N)[:, 0, :, 0]
    ro, co, place, flip = _linked(n, (np.abs(H[:, 0, :, 0]) + np.abs(K) + I > 1e-14).tobytes(), tuple((A != 0).tobytes() for As, _, _ in L.channels for A in As))
    size, diag = len(ro), (ro == co).astype(float)
    large, every = size > SPARSE, np.arange(n)                               # the same equations with sparse matrices, which such a pattern fills to a few percent

    def placed(to, of, v):
        """the elements v of a matrix on the linked elements, as (rows, columns, values)"""
        keep = (to >= 0) & (of >= 0)
        return to[keep], of[keep], v[keep]

    def left(A):
        """X -> A X"""
        r, c = np.nonzero(A)
        return placed(place[r[:, None], every], place[c[:, None], every], np.repeat(A[r, c][:, None], n, axis=1))

    def right(A):
        """X -> X A^dagger"""
        r, c = np.nonzero(A)
        return placed(place[every, r[:, None]], place[every, c[:, None]], np.repeat(A[r, c].conj()[:, None], n, axis=1))

    def returned(As):
        """X -> sum A X A^dagger, from the few elements of each jump A"""
        found = []
        for A in As:
            r, c = np.nonzero(A)
            found.append(placed(place[r[:, None], r], place[c[:, None], c], A[r, c][:, None] * A[r, c].conj()))
        return tuple(np.concatenate(q) for q in zip(*found))

    def added(terms, make=sp.coo_matrix):
        """the sum of factor x matrix over terms, with the elements of every matrix as placed gives them. make is the kind of sparse matrix, for a product or for a solve"""
        to, of, v = np.concatenate([m[0] for _, m in terms]), np.concatenate([m[1] for _, m in terms]), np.concatenate([x * m[2] for x, m in terms])
        if large:
            return make((v, (to, of)), shape=(size, size))
        at = to * size + of
        return (np.bincount(at, v.real, size ** 2) + 1j * np.bincount(at, v.imag, size ** 2)).reshape(size, size)
    trace = lambda X, s: np.sum(X[co, ro] * s)                              # Tr X s
    jumps = [returned(As) for As, _, _ in L.channels]
    channels = [(w, M, added([(1.0, m)]), sum(A.conj().T @ A for A in As)) for (As, w, M), m in zip(L.channels, jumps)]
    overlap = lambda w, M, a, b, c, d: np.sum(w * M[:, a, b] * M[:, c, d].conj())
    Heff = {j: H[:, j, :, j] - E[j] * I - 0.5j * K for j in {q for k in pairs for q in (k - 1, k)}}
    first, solvers = pairs[0] - 1, {}
    # the internal state alone, in which every recoil keeps the atom: one matrix for every level, with the trace in the place of the first element, a population
    from_left, from_right = {j: left(A) for j, A in Heff.items()}, {j: right(A) for j, A in Heff.items()}
    below = lambda m: tuple(q[m[0] > 0] for q in m)                         # without the first row
    whole = (np.zeros(n, int), np.nonzero(diag)[0], np.ones(n, complex))
    G = added([(-1j, below(from_left[first])), (1j, below(from_right[first]))] + [(np.sum(w), below(m)) for (w, *_), m in zip(channels, jumps)] + [(1.0, whole)], sp.csc_matrix)
    factor = (lambda G: splu(G).solve) if large else (lambda G: partial(sla.lu_solve, sla.lu_factor(G, check_finite=False), check_finite=False))
    solve = factor(G)
    unit = np.zeros(size, complex)
    unit[0] = 1.0
    rho = solve(unit)

    def decay(v):
        """the integral over the time of the decay of the traceless vector v"""
        rhs = -v
        rhs[0] = 0.0
        return solve(rhs)

    def transitions(i, f, state):
        """the rate of the transitions from the level i to the level f in the internal state, and the coherence of the two levels that carries them"""
        V = H[:, f, :, i]
        if (i, f) not in solvers:
            if (f, i) in solvers:                                           # the Hermitian conjugate of the coherence follows the same equation
                back = solvers[f, i][0]
                invert = lambda v: back(v[flip].conj())[flip].conj()
            else:
                k = np.arange(size)
                invert = factor(added([(-1j, from_left[f]), (1j, from_right[i]), (-1j * (E[f] - E[i]), (k, k, np.ones(size)))] + [(overlap(w, M, f, f, i, i), m) for (w, M, *_), m in zip(channels, jumps)], sp.csc_matrix))
            solvers[i, f] = invert, added([(-1j, left(V))] + [(overlap(w, M, f, i, i, i), m) for (w, M, *_), m in zip(channels, jumps)])
        invert, start = solvers[i, f]
        s = -invert(start @ state)
        rate = 2 * np.real(1j * trace(V.conj().T, s) + sum(overlap(w, M, f, f, f, i) * trace(JJ, s) for w, M, _, JJ in channels))
        return rate + np.real(sum(overlap(w, M, f, i, f, i) * trace(JJ, state) for w, M, _, JJ in channels)), s
    up = np.array([transitions(k - 1, k, rho)[0] for k in pairs])
    found = [transitions(k, k - 1, rho) for k in pairs]
    down, populations = np.array([q[0] for q in found]), np.zeros(n)
    populations[ro[ro == co]] = np.real(rho[ro == co])
    # the internal state after a cooling photon, and the integrals of its approach to the stationary one
    f, i, cooled = pairs[0] - 1, pairs[0], found[0][1]
    Q = added([(1j, right(H[:, f, :, i]))]) @ cooled + sum(overlap(w, M, f, i, f, f) * (J @ cooled) for w, M, J, _ in channels)
    Q = Q + Q[flip].conj() + sum(overlap(w, M, f, i, f, i) * (J @ rho) for w, M, J, _ in channels)
    inside = max(populations[home], 1e-12)
    dark = inside + sum(abs(rho[place[home, c]]) ** 2 for c in range(n) if c != home and place[home, c] >= 0) / inside
    out = diag.copy()                                                       # the population outside the dark state, which holds a share of the control sublevels
    out[place[home, home]] -= dark / inside
    outside = float(np.clip(1 - dark, 0.0, 0.95))
    if outside > OUTSIDE_MAX:
        return down, up, populations, (1.0, NO_RETURN, outside, 0.0, 0.0, 0.0, 0.0)
    y1 = decay(Q / np.sum(diag * Q) - rho)
    m1 = float(np.real(out @ y1))                                           # the time that the photon takes, for one exponential b times the time of the return
    # the time of the return, from an atom outside as the stationary state holds it: its population outside falls from one to the stationary share
    z = np.zeros(size, complex)
    for g in range(n):
        if g != home and place[g, g] >= 0:
            z[place[g, g]] = max(populations[g] - (abs(rho[place[home, g]]) ** 2 / inside if place[home, g] >= 0 else 0.0), 0.0)
    y2 = decay(z / z.sum() - rho)
    m2 = max(float(np.real(out @ y2)), 1e-6)
    back = max(m2 / (1 - outside), m1)
    alone = lambda y: y - np.real(y[place[home, home]]) / inside * rho      # the atoms outside alone, integrated over the time of the return
    return down, up, populations, (max(m1, 0.0) / back, back, outside, transitions(f, i, alone(y1))[0], transitions(i, f, alone(y1))[0], transitions(i, f, alone(y2))[0] / m2, transitions(f, i, alone(y2))[0] / m2)


def dephased(L, width_kHz):
    """the Matrices L with a relative phase of the light on F = 1 and on F = 2 that diffuses, as between two beams without a common path: their beat has the Lorentzian linewidth width_kHz (FWHM), and the coherences
    between the two ground levels decay at pi times it. The jump operator is the square root of twice this rate times the projector on F = 2"""
    from .structure import STATES
    rate, P = 2e-3 * np.pi * width_kHz, np.zeros((L.n, L.n), complex)
    P[range(len(STATES)), range(len(STATES))] = [F == 2 for F, _ in STATES]
    L.K = L.K + rate * np.kron(P, np.eye(L.N))
    L.channels = L.channels + [([P], np.array([rate]), np.array([np.eye(L.N, dtype=complex)]))]
    return L


def local(problem, s, r_um, tones, pairs=PAIRS):
    """(pairs that the site binds, pair_rates) of an atom at rest at the distance r_um from the axis, for the settings s with the tones on the axis"""
    site = cloud.Site(problem, r_um)
    N = min(max(pairs) + 1, site.motion.bound)
    pairs = tuple(k for k in pairs if k < N)
    model = site.model(s)
    amp = 1.0 if site.uniform else np.sqrt(getattr(site, "light", site.p))          # core.modes gives the cooling light a profile of its own
    back = amp * getattr(site, "back", 1.0)                        # the same for the returned light, which may have another profile
    names = getattr(site, "returned", None)                        # of the returned tones that have it, or all of them
    here = [replace(t, rabi0_MHz=(back if t.direction < 0 and (names is None or t.name in names) else amp) * t.rabi0_MHz) for t in tones]
    L = moving_frame(model, here, N, site.eta, round(float(site.p), 12))
    if getattr(problem, "beat_kHz", 0.0):
        L = dephased(L, problem.beat_kHz)
    return pairs, pair_rates(L, site.motion.energies(N), model.S.g[problem.scheme.probe], pairs)


@keep.kept("level_rates.py", "orbits.py", "trajectories.py", *keep.SITE_SOURCES)
def orbits(start, count):
    """(radii, weights of the orbits, share of its period that each orbit spends at each radius) of the cloud of the start"""
    radii = np.linspace(0.0, OB.cut_radius_um(), count)
    found, rows = TR.atoms(start)
    w, share = np.zeros(len(found)), np.zeros((len(found), count))
    for i, q, _, _ in rows:
        w[i] += q
    for i, o in enumerate(found):
        period, path = OB.motion(o["E_uK"], o["L"])
        y = path.sol((np.arange(ORBIT_SAMPLES) + 0.5) * period / ORBIT_SAMPLES)
        node = np.minimum(np.rint(np.hypot(y[0], y[1]) / radii[1]).astype(int), count - 1)
        share[i] = np.bincount(node, minlength=count) / ORBIT_SAMPLES
    return radii, w / w.sum(), share


def push_rate(phase_noise_dB):
    """the quanta (1/us) that an atom on the axis gains when the relative phase of the two lattice beams fluctuates with the noise L in dBc/Hz at the axial frequency: omega_z^3 L / (16 omega_r), with omega_r the
    recoil frequency of a lattice photon"""
    w, k = 2e3 * np.pi * trap.axial_frequency_kHz(), 2e9 * np.pi / config.TRAP_WAVELENGTH_NM
    return 1e-6 * w ** 3 * 10 ** (phase_noise_dB / 10) / (16 * C.HBAR * k ** 2 / (2 * C.MASS))


class Estimate:
    """the chains of the cloud at the coordinates x of a problem of core.free, or of one atom that rests at the distance rest_um from the axis. paths takes the place of orbits() for the light of core.modes"""

    def __init__(self, problem, x, start="default", count=RADII, pairs=PAIRS, rest_um=None, paths=None):
        s = problem.settings(x)
        tones = list(s.tones(problem.model)[0])
        self.radii, self.weights, self.share = paths or (orbits(start, count) if rest_um is None else (np.array([rest_um]), np.ones(1), np.ones((1, 1))))
        count = len(self.radii)
        used, p, n = self.share.sum(0) > 0, trap.profile(self.radii), np.arange(1, LEVELS)
        self.down, self.up, self.after, self.populations = np.zeros((count, LEVELS - 1)), np.zeros((count, LEVELS - 1)), np.zeros((count, 7)), {}
        self.after[:, :2] = 1.0
        for i in np.nonzero(used)[0]:
            used_pairs, (down, up, self.populations[i], self.after[i]) = local(problem, s, self.radii[i], tones, pairs)
            back = max(self.after[i, 3] - self.after[i, 4], 0.0)            # the light that cooled the atom also takes it back up before it scatters: once per photon, for each n, with this probability
            down = np.maximum(down, 0.0) / (1 + back * np.array(used_pairs))
            self.down[i], self.up[i] = (n * np.interp(n, used_pairs, np.maximum(v, 0.0) / np.array(used_pairs)) for v in (down, up))
        b, lost, outside, _, _, fall, rise = self.after.T
        back, dark = 1 / lost, 1 - outside                                  # the rate of return to the dark state, and the share of the atoms in it
        fall = np.maximum(fall, 0.0)                                        # the steps down of an atom outside: its recoils, and the cooling by a further pair of sublevels whose red sideband lies near the probe
        rise = np.clip(rise, 0.0, fall)                                     # its steps up, at most as many as down: the recoils give as many up as down
        cold = np.maximum(self.up[:, 0] - outside * rise, 0.0) / dark       # the heating of an atom in the dark state
        mean = lambda v: self.share @ (v * used)
        self.cooling = self.share @ (self.down / dark[:, None])
        away = np.maximum(mean(outside), 1e-12)
        self.back = mean(back)
        self.leave = self.back * away / (1 - away)                          # an atom crosses the core much faster than it returns
        self.heat_out, self.cool_out, self.heat_in = mean(outside * rise) / away, mean(outside * fall) / away, mean(dark * cold) / (1 - away)
        self.b = mean(b * self.down[:, 0] / dark) / np.maximum(self.cooling[:, 0], 1e-12)
        self.pushed = 0.0                                                    # the quanta that the shaking of the lattice along the fiber gives an atom on the axis in each us (push_rate), which a caller may set
        self.depth, self.shaken = mean(p), 0.0                               # the mean depth of the lattice on the orbit, and pi^2 nu^2 S(2 nu) of its noise on the axis (1/us), which a caller may set
        self.struck = getattr(problem, "struck", None)                       # the collisions with the partners in the site: their number in each us, and the shares of the axial levels after one from n = 0
        T = par.STARTS[start][1]
        self.n0 = mean(np.minimum(1 / np.expm1(d1.TWO_PI * 1e-3 * trap.axial_frequency_kHz() * np.sqrt(p) / (KB_OVER_HBAR * T)), 12.0))

    def generator(self, o):
        """the matrix of the two chains of the orbit o: the levels in the dark state, then those outside it"""
        A, n, m = np.zeros((2 * LEVELS, 2 * LEVELS)), np.arange(1, LEVELS), np.arange(LEVELS)

        def flow(to, of, rate):
            A[to, of] += rate
            A[of, of] -= rate
        flow(n - 1, n, (1 - self.b[o]) * self.cooling[o])
        flow(LEVELS + n - 1, n, self.b[o] * self.cooling[o])
        flow(m, LEVELS + m, self.back[o])
        flow(LEVELS + m, m, self.leave[o])
        flow(n, n - 1, self.heat_in[o] * n)
        flow(LEVELS + n, LEVELS + n - 1, self.heat_out[o] * n)
        flow(LEVELS + n - 1, LEVELS + n, self.cool_out[o] * n)
        if self.shaken:                                                     # the noise moves an atom by two levels, and <n> grows by shaken (<n> + 1/2)
            k = np.arange(2, LEVELS)
            for chain in (0, LEVELS):
                flow(chain + k, chain + k - 2, self.shaken * self.depth[o] * k * (k - 1) / 8)
                flow(chain + k - 2, chain + k, self.shaken * self.depth[o] * k * (k - 1) / 8)
        if self.pushed:                                                     # the shaking moves an atom by one level, and <n> grows by pushed, as the cube of the axial frequency
            for chain in (0, LEVELS):
                flow(chain + n, chain + n - 1, self.pushed * self.depth[o] ** 1.5 * n)
                flow(chain + n - 1, chain + n, self.pushed * self.depth[o] ** 1.5 * n)
        if self.struck:                                                     # most atoms are in n = 0 when a collision counts, so that every level takes the shares of n = 0
            rate, to = self.struck[0], np.array(self.struck[1], float)[:LEVELS]
            for chain in (0, LEVELS):
                for k in range(LEVELS):
                    flow(chain + k, chain + m, rate * to[k] / to.sum())
        return A

    def levels(self, times_us, kept=LEVELS):
        """the populations of the axial levels of every orbit at the given times (orbits x times x levels), from the thermal start over the lowest kept levels"""
        out = np.zeros((len(self.weights), len(times_us), LEVELS))
        for o, n0 in enumerate(self.n0):
            A, start, t0 = self.generator(o), np.where(np.arange(LEVELS) < kept, (n0 / (1 + n0)) ** np.arange(LEVELS), 0.0), 0.0
            v = np.concatenate([start / start.sum(), np.zeros(LEVELS)])
            for j, t in enumerate(times_us):
                v, t0 = sla.expm(A * (t - t0)) @ v, t
                out[o, j] = v[:LEVELS] + v[LEVELS:]
        return out

    def n(self, times_us):
        """<n> of every orbit at the given times (orbits x times)"""
        return self.levels(times_us) @ np.arange(LEVELS)

    def mean(self, times_us=(7e3, 8.5e3, 1e4)):
        """<n> of the cloud over the window of core.ensemble, 7 to 10 ms"""
        return float(self.weights @ self.n(times_us).mean(axis=1))
