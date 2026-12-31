"""Quantum trajectories of single atoms on their radial orbits (chapter 10).

Each atom of the cloud of chapter 9 is followed as a pure state of its internal sublevels and axial levels while it moves on its radial
orbit. Within a time step of STEP_US, the atom has the generator of the site (core.cloud.Site) at the node nearest to its distance from the
axis at the middle of the step: the nodes are uniform, NODES of them from the axis to the cut of the cloud and as many beyond it, with the same
spacing, up to the wall of the core, the circle inscribed in its contour, which an atom reaches and is lost on. Each axial level keeps its
index from one site to the next, as the levels follow the slow radial motion adiabatically. Between jumps the state evolves under the non-Hermitian Hamiltonian H - i K / 2 of
its block, propagated exactly over each step through the eigendecomposition of the block, and its squared norm decays; when the norm falls
to a uniform random number, a jump happens, at the time located by Brent's method. Each jump term (target, A, kernel) of the local generator
and each node k of its recoil kernel, with the weight w_k and the axial recoil operator M_k, is chosen with the probability
w_k ||(A (x) M_k) psi||^2 / <psi|K|psi>; the state becomes the normalized (A (x) M_k) psi in the target block, and the remaining probability,
that of a recoil above the bound levels of the site, removes the atom. An atom that enters a site with fewer bound levels than its state
occupies leaves it with the probability of the levels above, and is otherwise projected onto the levels below.

The momentum kicks. The photon emitted at the node k has the cosine u_k on the fiber axis and a uniform azimuth, so that the jump gives the
atom, besides the axial recoil in M_k, the transverse velocity v_R (1 - u_k^2)^1/2 opposite to the photon, with v_R = h / (m lambda) the
recoil velocity of one 795 nm photon. The absorbed photons travel along the axis: their recoil is axial and lies in M_k and in the coherent
couplings, and they give no transverse kick. No other kick is modeled; a jump adds its kick to the radial velocity and changes nothing else
of the radial motion.

The radial force. The radial motion is integrated in the plane of the core by the velocity Verlet method, with the force of Eq. (2) of
core.orbits, -V'(r) (1 - <psi|S|psi>), where <psi|S|psi> is the expectation of the depth operator of core.motion in the axial state of the
trajectory itself, its coherences between axial levels included, over its internal components, linear in r between the two nodes that
bracket the atom; V(r) = U (1 - p(r)) is the bottom of the local site, counted once, and for an axial level the force is -d(V + E_n)/dr with
the absolute energy E_n, zero point included (Hellmann and Feynman, with the state held fixed). A jump replaces the axial state by the
normalized M_k psi, a superposition of levels, and the force follows the new state from the next step on; the radial velocity is not
adjusted, so that a jump that cools the axial motion takes its energy away with the photon and does not return it to the radial motion.
With force "start" the trajectories feel instead the force of chapter 9, Eq. (2) closed with the thermal start of their atom, held fixed
(core.orbits.depth_at), the control in which the force is shared by the trajectories of one atom; with force None, that of V alone. Neither
the curvature of the potential of the excited state, which the lattice repels, nor the optical forces of the 795 nm light are included.
The work of the axial force is accumulated, so that the radial energy gained less the recoil energies and that work tests the integration.
Atoms at rest keep their starting radius, and their ensemble average reproduces the master equation of chapter 8 at that radius, which is
the check of the unraveling.

The atoms start as in chapter 9: the population of core.cloud, the bound orbits that stay inside the cut, each at PHASES phases uniform in time
from the outer turning point, with the weight of its orbit times the axial weight A(r) of core.cloud at its starting radius, in |1,-1> with
an axial level drawn from the thermal distribution of the site at its starting radius (core.orbits.start_levels, the start of chapter 9).
From then on the cut has no role: an atom is followed wherever its orbit goes, the transverse recoil included, and it is lost in three ways
only, on the wall of the core, on entering a site that binds fewer levels than its state occupies (the population of the levels that are no
longer bound is the probability of the loss, and a survivor is projected onto the bound ones), and by a recoil above the bound levels of its
site; an atom that its motion carries beyond the cut and back is still trapped. The trajectories are shared among these
atoms in proportion to their weights, and <n> of the cloud at a time is the mean over the atoms still trapped, each atom weighted by its
weight times the fraction of its trajectories still there. This mean is a ratio of two stratified means, and its standard error, from the
first-order linearization of the ratio (ratio, spread), includes the fluctuation of the number of atoms still trapped; <n> after 10 ms is
this mean at AFTER_US. The <n> of one trajectory is near zero most of the time and near one for a while after a heating jump, so that the
standard deviation of the trajectories is several times their mean, and the standard error falls only as the inverse square root of their
number. Two runs of the same trajectories are compared (contrast) by the difference of their two means, each over the atoms still trapped
in its own run, with the standard error of the pairs, and, as a secondary diagnostic, by the mean difference over the trajectories trapped
in both runs. The clouds at the optimum of chapter 9 and at the optimum of this chapter are followed to 20 ms, and give also the mean of
each trajectory over LATE_US, the last 5 ms.

The random numbers. Each campaign of the chapter (CAMPAIGNS) draws from a stream of its own: its label enters the seed of the axial level
that starts each trajectory (Cloud, Fixed) and, with the run mode and the index of the trajectory, the seed of the trajectory (seeds), so
that no two campaigns share random numbers. Within a campaign, the runs of one mode draw the same numbers for the same trajectory: the cloud
at the optimum of chapter 9 without and with the radial recoil and in the shared force (campaign previous, mode 1), the center and the
neighbors of one iteration of the search (search, mode 100 plus the iteration, so that every iteration draws new numbers), the reference
and the changes of the validation (validation, mode VALIDATION_MODE), the points of the map (map, mode 200), and the cloud in the two forces
of the evaluation (evaluation, mode 4); the cloud at the optimum (optimum, mode 2) and the atoms at rest (fixed, mode 3 plus the index of
the atom) stand alone. A trajectory draws the same numbers whatever the batch that carries it and the number of processes. The validation
alone draws with streams: each trajectory has one generator per purpose of STREAMS, the thresholds of its jumps, the channel of each jump,
the azimuth of each transverse kick and every other draw, seeded with its seed followed by the index of the purpose, so that the same
trajectory draws the same numbers for each purpose whatever it draws for the others. Every other campaign draws every number of a
trajectory from one generator, so that a change that alters the number of draws (a shorter step, more levels) shifts every later draw of
the trajectory. A Cloud or a Fixed without a label carries none in its seeds, and every such cloud draws the same starting levels.
The same numbers do not make the same trajectory twice. The sums of the arithmetic of arrays round differently from one run to the next,
by a few parts in 10^16, which moves the times of the jumps and the positions after them; the radial motion amplifies such a difference. In
two runs of one cloud at the same settings, about a quarter of the trajectories differ by more than 10^-5 after 10 ms, some by as much as
<n> of one atom. Each run remains a sample of the same statistics, and a paired difference keeps the standard error of its pairs.

The saved work. The validation saves each batch of trajectories as soon as it ends, with the fingerprint of its inputs (fingerprint: the
settings, the problem, the start, the seeds, the force, the numerical parameters, the output times, the run, and the sources
FINGERPRINT_SOURCES of the model), in a folder named by the fingerprint of the whole validation, and loads a batch only if its fingerprint
matches; the search keeps its record in the same way. A run with other inputs writes to another folder and leaves the earlier one in place.

The stages of chapter 10, each written to its own file: the atoms at rest against the master equation (run_fixed, fixed.json); the cloud at
the optimum of chapter 9, without and with the radial recoil, against the quasi-static description of chapter 9 (run_previous,
previous.json); the search for the optimum of the trajectories and the trajectories there (run_optimum, optimum.json in the format of
core.manifold, and trajectories.json); the numerical parameters (run_validation, validation.json); <n> after 10 ms over the detuning and
the probe ratio (run_map, map.json); and the cloud at the settings of another chapter's optimum, without a search, with the force of each
trajectory's axial state and, for a stratified subset of the trajectories with the same random numbers, the shared force of chapter 9
(run_evaluate, evaluation.json).
"""
import dataclasses
import hashlib
import os
import time
import numpy as np
from scipy.linalg import svd
from scipy.optimize import brentq
from scipy.sparse import csr_matrix
from . import cloud, constants as C, motion as MO, orbits as OB, parameters as par, trap

NODES = 128                     # radii of the local generators from the axis to the cut, and with the same spacing up to the wall
STEP_US = 1.0                   # time step: within a step, the generator of the node nearest to the radius at the middle of the step
AFTER_US = 10000.0              # <n> after 10 ms: the stratified mean of the trajectories at this time
LATE_US = (15000.0, 20000.0)    # for the clouds followed to 20 ms, the mean of each trajectory over this window
COUNT = 100000                  # trajectories of the cloud at the optimum, followed to 20 ms
PREVIOUS_COUNT = 40000          # trajectories of the cloud at the optimum of chapter 9, without and with the radial recoil, to 20 ms
SEARCH_COUNT = 20000            # trajectories of each point of the search
MAP_COUNT = 4000                # trajectories of each point of the map, on the grid of the map of chapter 9
FIXED_COUNT = 10000             # trajectories of each atom at rest of the check of the unraveling
FIXED_RADII = (0.0, 0.6)        # the atoms at rest of that check, on the axis and at this fraction of the cut
BATCH = 1000                    # trajectories integrated together by one process
JUMP_TIME_US = 1e-7             # the precision of the time of a jump
SLAVED_TIME_US = 1e-5           # the same for the trajectories with slaved excited amplitudes (SlavedSites)
TRANSIENT_US = 0.6              # after a photon the excited amplitudes follow the ground ones within exp(-Gamma t / 2) = 1e-5 (SlavedSites)
SAMPLES = 6                     # single trajectories kept for the figure
SEARCH_SCALE = 1.0              # the steps of the search, in units of the steps of the problem
SEARCH_HALVINGS = 1             # the search stops when its steps have been halved this many times, so that with one it stops at the first
                                # iteration without a move: smaller steps change <n> by less than the resolution of SEARCH_COUNT trajectories
SIGNIFICANCE = 2.5              # a move of the search lowers <n> by more than this many standard errors of the paired difference, and a
                                # change of a numerical parameter of the validation leaves <n> within this many standard errors
MAX_ITERATIONS = 8
VALIDATION = (                  # (key, what is changed, the change)
    ("nodes", "256 instead of 128 radii of the local generators", dict(nodes=256)),
    ("step", "time step of 0.5 instead of 1 µs", dict(step_us=0.5)),
    ("levels", "%d instead of %d axial levels of each site, the start included" % (OB.LEVELS + 6, OB.LEVELS), dict(levels=OB.LEVELS + 6)),
)
VALIDATION_COUNT = 120000       # trajectories of each run of the validation, a cloud of its own
VALIDATION_MODE = 300           # the run mode of the validation, whose random numbers no other run draws
VALIDATION_BATCH = 5000         # trajectories per batch of the validation, each batch saved as soon as it ends: one process takes
                                # 12 to 23 min for one batch, and about one hour for the four runs of the same trajectories
STREAMS = ("thresholds", "channels", "kicks", "other")   # with streams, the purposes of the generators of a trajectory, in the order of
                                                        # their index in its seeds
EVALUATION_COUNT = COUNT        # trajectories of the evaluation at given settings, followed to 10 ms
CONTROL_COUNT = SEARCH_COUNT    # of these, a stratified subset followed also in the shared force of chapter 9, with the same random numbers
FORCE = "state"                 # the radial force of Eq. (2) of core.orbits with each trajectory's axial state
CAMPAIGNS = ("fixed", "previous", "search", "optimum", "validation", "map", "evaluation")   # the labels of the streams of the stages
FINGERPRINT_SOURCES = ("trajectories.py", "cloud.py", "orbits.py", "lindblad.py")          # the modules of core whose source enters every
                                                                                            # fingerprint of saved work


# the fingerprints of saved work --------------------------------------------------------------------------------------------------------------
def _encode(value):
    """the bytes of a value of a fingerprint, distinct for distinct values: None, flags, integers, floats (by their exact representation),
    strings, arrays (type, shape and bytes), lists, tuples and dicts of them, and dataclasses by their name and fields; anything else is
    refused with a TypeError"""
    if value is None:
        return b"N"
    if isinstance(value, (bool, np.bool_)):
        return b"B1" if value else b"B0"
    if isinstance(value, (int, np.integer)):
        return b"I%d;" % int(value)
    if isinstance(value, (float, np.floating)):
        return b"F" + repr(float(value)).encode() + b";"
    if isinstance(value, str):
        text = value.encode()
        return b"S%d:" % len(text) + text
    if isinstance(value, np.ndarray):
        if value.dtype.hasobject:
            raise TypeError("a fingerprint takes no array of objects")
        a = np.ascontiguousarray(value)
        return b"A" + _encode(a.dtype.str) + _encode(list(a.shape)) + a.tobytes()
    if isinstance(value, (list, tuple)):
        return b"L%d:" % len(value) + b"".join(_encode(v) for v in value)
    if isinstance(value, dict):
        items = sorted(_encode(k) + _encode(v) for k, v in value.items())
        return b"D%d:" % len(items) + b"".join(items)
    if dataclasses.is_dataclass(value) and not isinstance(value, type):
        return b"C" + _encode(type(value).__qualname__) + _encode(dataclasses.asdict(value))
    raise TypeError("a fingerprint takes numbers, strings, arrays and containers of them, not %s" % type(value).__name__)


def _sources():
    """the digest of the sources FINGERPRINT_SOURCES, read when this module is imported, so that it describes the code of this process"""
    here = os.path.dirname(os.path.abspath(__file__))
    h = hashlib.sha256()
    for name in FINGERPRINT_SOURCES:
        with open(os.path.join(here, name), "rb") as f:
            h.update(_encode(name) + _encode(hashlib.sha256(f.read()).hexdigest()))
    return h.hexdigest()


SOURCES = _sources()


def fingerprint(*parts):
    """the fingerprint (hexadecimal SHA-256 digest) of saved work: of the parts, which _encode takes, and of the sources
    FINGERPRINT_SOURCES as this process imported them"""
    return hashlib.sha256(_encode(["sources", SOURCES, list(parts)])).hexdigest()


def problem_identity(problem):
    """the digest of what the local generators take from the problem: its class and each of its attributes that _encode takes (numbers,
    flags, strings, arrays and containers of them), the models that it caches being left out"""
    items = []
    for key, value in sorted(getattr(problem, "__dict__", {}).items()):
        try:
            items.append(_encode(key) + _encode(value))
        except TypeError:
            continue
    return hashlib.sha256(_encode(type(problem).__module__ + "." + type(problem).__qualname__) + b"".join(items)).hexdigest()


def batch_fingerprint(args, *more):
    """the fingerprint of one batch of trajectories: the arguments of _batch, the problem by its identity, with the precision of the
    jump times, and more"""
    return fingerprint(problem_identity(args[0]), list(args[1:]), JUMP_TIME_US, list(more))


def campaign_code(label):
    """the integer that the label of a campaign adds to the seeds of its trajectories: the first eight bytes of the SHA-256 digest of
    the label"""
    return int.from_bytes(hashlib.sha256(label.encode()).digest()[:8], "big")


def recoil_speed(line="D1"):
    """the speed h / (m lambda) of the recoil of one photon of the line, in um/us"""
    return C.H / (C.MASS * dict(D1=C.D1, D2=C.D2)[line]["wavelength_nm"] * 1e-9)


def recoil_uK(line="D1"):
    """the recoil energy of one photon of the line, m v_R^2 / 2, in uK"""
    return 0.5 * OB.KIN * recoil_speed(line) ** 2


class Sites:
    """the generators of the sites at the radii of the nodes for the settings s, embedded in the axial levels of the axis, the deepest site:
    for each node and block, the propagator over one step, the eigendecomposition of the effective Hamiltonian, the diagonal of the decay
    operator, and the jump channels with their recoil kernels. Every jump term of core.d1 carries one internal sublevel into one, so that a
    channel is its source sublevel, its target block and sublevel, its amplitude and its kernel. For the radial force of Eq. (2) of
    core.orbits, each node also holds the depth operator of its site between the kept levels (embedded, S) and their absolute energies (uK,
    zero point included, E_abs)"""
    landed = None                                                            # a list of the states after the photons of a step, while follow() counts those that end in F = 1

    def __init__(self, problem, s, nodes=NODES, levels=OB.LEVELS, step_us=STEP_US, emission=None):
        self.r_cut, self.r_wall = OB.cut_radius_um(), wall_radius_um()
        self.line = getattr(problem, "line", "D1")                       # the line of the light, whose photons give the transverse recoil
        self.dr, self.step = self.r_cut / (nodes - 1), step_us
        self.radii = self.dr * np.arange(int(np.floor(self.r_wall / self.dr + 1e-9)) + 1)
        self.N, self.nodes = None, []
        for r in self.radii:
            site = cloud.Site(problem, r)
            Nj = min(levels, site.N)
            L = site.build(s, Nj, emission)
            if self.N is None:
                self.N, self.n, self.where = Nj, list(L.n), dict(site._model.where)
            if list(L.n) != self.n or dict(site._model.where) != self.where or Nj > self.N:
                raise ValueError("the sites across the core differ in their internal states")
            _, _, K, jumps, kernels, _ = L.inputs
            emb = [np.array([i * self.N + k for i in range(nb) for k in range(Nj)]) for nb in L.n]
            UT, kdiag = [], []
            for b, (lam, S, Si) in enumerate(L._eig):
                D = L.n[b] * self.N
                U = np.zeros((D, D), complex)
                U[np.ix_(emb[b], emb[b])] = (S * np.exp(-1j * lam * step_us)) @ Si
                UT.append(np.ascontiguousarray(U.T))                        # applied to the states as rows: psi U^T
                if np.abs(K[b] - np.diag(np.diag(K[b]))).max() > 0:
                    raise ValueError("the decay operator is not diagonal")
                kdiag.append(np.real(np.diag(K[b])).copy())
            channels = {}
            for t, src, A, q in jumps:
                A = np.atleast_2d(np.asarray(A, complex))
                nonzero = list(zip(*np.nonzero(A)))
                if not nonzero:                                              # a term of no power carries no probability
                    continue
                (it, i_s), = nonzero                                         # one sublevel into one
                channels.setdefault(src, []).append((i_s, t, it, A[it, i_s], q))
            channels = {b: dict(source=np.array([c[0] for c in rows]), block=np.array([c[1] for c in rows]),
                                target=np.array([c[2] for c in rows]), amplitude=np.array([c[3] for c in rows]),
                                kernel=np.array([c[4] for c in rows])) for b, rows in channels.items()}
            w = np.array([np.asarray(k[0], float) for k in kernels])            # (kernels, emission nodes)
            Ms = np.array([np.asarray(k[1], complex) for k in kernels])         # (kernels, emission nodes, Nj, Nj)
            S, E_abs = np.zeros((self.N, self.N)), np.full(self.N, np.nan)
            S[:Nj, :Nj], E_abs[:Nj] = site.motion.depth_operator(Nj), site.motion.absolute(Nj) * 1e3 / C.KHZ_PER_UK
            self.nodes.append(dict(r_um=float(r), N=Nj, emb=emb, eig=L._eig, UT=UT, K=kdiag, channels=channels, w=w,
                                   Ms=np.ascontiguousarray(Ms.reshape(-1, Nj)), shape=Ms.shape[:3], S=S, E_abs=E_abs, motion=site.motion))
        cloud._lattice.cache_clear()
        self.collisions = self.lattice_photons = None                        # core.collisions, for atoms that share their sites, and core.lattice_photons
        self.levels_of = np.array([nd["N"] for nd in self.nodes])
        self.D = max(self.n) * self.N
        self.u = np.polynomial.legendre.leggauss(self.nodes[0]["w"].shape[1])[0]
        self.level = np.tile(np.arange(self.N), max(self.n)).astype(float)
        self.pairs = np.array([np.hstack([a["S"], b["S"]]) for a, b in zip(self.nodes[:-1], self.nodes[1:])])   # (S_j, S_j+1) of each interval

    def depth(self, psi, block, r, alive):
        """<psi|S|psi> / <psi|psi> of the axial states psi (rows, embedded, in the blocks block) at the distances r from the axis, linear in r
        between the two nodes that bracket it, summed over the internal components of each state; zero for the atoms not alive"""
        x = np.clip(np.asarray(r) / self.dr, 0.0, len(self.radii) - 1 - 1e-9)
        j = x.astype(int)
        f, out, rows = x - j, np.zeros(len(psi)), np.nonzero(alive)[0]
        P = psi[rows].reshape(len(rows), -1, self.N)
        P = np.concatenate([P.real, P.imag], axis=1)                         # S is real and symmetric, so that the two parts add up apart
        X = np.matmul(P, self.pairs[j[rows]])                                # S psi at both nodes of every atom
        at = lambda k: np.einsum("aij,aij->a", P, X[:, :, k * self.N:(k + 1) * self.N])
        out[rows] = ((1 - f[rows]) * at(0) + f[rows] * at(1)) / np.einsum("aij,aij->a", P, P)
        return out

    def bare(self, psi, j, b):
        """the amplitudes of the internal sublevels and axial levels of the states psi (rows, embedded) of the block b at the node j: psi itself here"""
        return psi

    def node(self, r):
        """the node nearest to the radius r, for r up to the wall"""
        return np.minimum(np.rint(np.asarray(r) / self.dr).astype(int), len(self.radii) - 1)

    def jump(self, j, b, phi, rng):
        """a jump from the unnormalized local state phi of the block b at the node j: (target block, its normalized local state, the cosine
        of the emitted photon on the axis), or None for a recoil above the bound levels"""
        nd = self.nodes[j]
        ch = nd["channels"][b]
        Nj = nd["N"]
        P = phi.reshape(-1, Nj)
        Q, E, _ = nd["shape"]
        Y = (nd["Ms"] @ P.T).reshape(Q, E, Nj, -1)                         # every recoil kernel and node on every source sublevel
        norm = np.einsum("qkms,qkms->sqk", Y.real, Y.real) + np.einsum("qkms,qkms->sqk", Y.imag, Y.imag)
        probs = (np.abs(ch["amplitude"]) ** 2)[:, None] * nd["w"][ch["kernel"]] * norm[ch["source"], ch["kernel"]]
        cum = np.cumsum(probs.ravel()) / float(nd["K"][b] @ (np.abs(phi) ** 2))
        i = int(np.searchsorted(cum, rng.random(), side="right"))
        if i >= len(cum):
            return None
        c, k = divmod(i, E)
        t = int(ch["block"][c])
        new = np.zeros((self.n[t], Nj), complex)
        new[ch["target"][c]] = ch["amplitude"][c] * Y[ch["kernel"][c], k, :, ch["source"][c]]
        new = new.ravel()
        new /= np.linalg.norm(new)
        if self.landed is not None:
            self.landed.append((t, Nj, new))
        return t, new, float(self.u[k])

    def within(self, j, b, psi, left, threshold, rng, channels=None):
        """the evolution of the state psi (unnormalized, embedded, block b) at the node j over the time left, with the jumps that it makes:
        (state, block, threshold of the norm, cosines of the photons emitted), with the state None after a loss. The norm decreases
        monotonically, and the time of a jump is found by Brent's method. The generator rng draws the new thresholds, and the channel of
        each jump unless the generator channels is given"""
        channels = rng if channels is None else channels
        nd = self.nodes[j]
        photons = []
        while True:
            lam, S, Si = nd["eig"][b]
            emb = nd["emb"][b]
            c = Si @ psi[emb]
            at = lambda tau: S @ (np.exp(-1j * lam * tau) * c)
            end = at(left)
            if np.vdot(end, end).real >= threshold:
                out = np.zeros(self.D, complex)
                out[emb] = end
                return out, b, threshold, photons
            tau = brentq(lambda t: np.linalg.norm(at(t)) ** 2 - threshold, 0.0, left, xtol=JUMP_TIME_US, rtol=1e-12)
            res = self.jump(j, b, at(tau), channels)
            left -= tau
            if res is None:
                return None, b, threshold, photons
            b, phi, u = res
            photons.append(u)
            psi = np.zeros(self.D, complex)
            psi[nd["emb"][b]] = phi
            threshold = rng.random()


def wall_radius_um():
    """the radius of the wall of the core: that of the circle inscribed in its contour (core.cloud.wall_radius_um)"""
    return cloud.wall_radius_um()


def axial_force(pos, depth):
    """the axial part of the radial force of Eq. (2) of core.orbits (uK/um), V'(r) <S> directed outwards, at the positions pos (M x 2, um) in
    the plane of the core, for the expectations depth of the depth operator"""
    _, dV, curv, _, _ = OB._POTENTIAL
    r = np.hypot(pos[:, 0], pos[:, 1])
    safe = np.maximum(r, 1e-9)
    return (np.where(r > 1e-9, dV(safe) / safe, curv) * depth)[:, None] * pos


def generators(seeds, streams=False):
    """the random generators of the trajectories with these seeds, a list for each purpose of STREAMS: with streams, one generator for
    each trajectory and purpose, seeded with the trajectory's seed followed by the index of the purpose; otherwise one generator for each
    trajectory, the same in the four lists, which serves every draw"""
    if not streams:
        one = [np.random.default_rng(sd) for sd in seeds]
        return [one] * len(STREAMS)
    key = lambda sd, k: (tuple(sd) if isinstance(sd, (tuple, list)) else (sd,)) + (k,)
    return [[np.random.default_rng(key(sd, k)) for sd in seeds] for k in range(len(STREAMS))]


def follow(sites, pos, vel, levels, times_us, seeds, moving=True, recoil=True, window_us=None, force=FORCE, populations=None,
           streams=False, sublevels=None, joint=False, lower=False):
    """the trajectories of atoms starting in |1,-1>, or each in its ground sublevel (F, m) of sublevels, on the axial levels levels at the positions pos and velocities vel (M x 2, um and um/us),
    each drawing its random numbers from its own seed, with one generator for every draw or, with streams, one for each purpose of STREAMS
    (generators); atoms not moving keep their starting radius. The radial force is that of Eq. (2) of
    core.orbits with each trajectory's axial state (force "state"), with the populations of each trajectory's thermal start (force "start",
    populations M x levels), or that of V alone (None). Returns a dict of: n, <n> at times_us (nan once the atom is lost); window, the mean
    <n> of each atom over window_us (nan if it is lost before the end of the window, or if no window is given); E, the radial energy gained
    since the start, kinetic energy and V(r), at times_us (uK); K, the sum of the recoil energies E_R (1 - u^2) of the photons emitted until
    times_us (uK); W, the work of the axial part of the force since the start (uK); B, E less K and W for an atom still trapped, and for an
    atom lost the same at its loss; R, the distance from the axis at times_us (um); beyond, the time spent beyond the cut (us);
    photons_t, the number of photons emitted until times_us; lost_us and cause, the time at which each atom was lost (inf if it was not) and how: 1 on the wall of the core, 2 on entering a site
    that binds fewer levels than it occupies, 3 by a recoil above the bound levels of its site; and at AFTER_US, or at the last of times_us
    if it comes first, photons, the number of photons emitted until then, P0, the population of the axial ground level, axial, the
    population of every axial level (atoms x levels, nan for an atom lost), and internal, the population of every internal state of every
    block (atoms x blocks x states). With joint, also joint, the population of every internal state of the block of each atom with every axial level at that
    time (atoms x states x levels, zero for an atom lost), and block, that block. A state after a photon is a superposition of sublevels with different axial
    states, so that joint is not the product of internal and axial. With lower, also lower_t, the number of the photons_t that left the atom in F = 1. Once the populations of
    the two hyperfine levels are steady, this is the number of photons that the atom took from the light on F = 1. An atom is lost on the wall when its position at the middle
    or at the end of a drift lies on it or beyond, at the middle or at the end of the step: a drift is a straight segment from a point inside
    the wall, which is a circle, so that it stays inside if its end does"""
    N, D, dt = sites.N, sites.D, sites.step
    M = len(levels)
    g_threshold, g_channel, g_kick, g_other = generators(seeds, streams)
    b0, i0 = np.array([sites.where[("ground", tuple(g))] for g in (sublevels if sublevels is not None else [(1, -1)] * M)]).T
    psi = np.zeros((M, D), complex)
    psi[np.arange(M), i0 * N + np.asarray(levels)] = 1.0
    new = np.zeros_like(psi)
    block = np.array(b0)
    alive = np.ones(M, bool)
    pos, vel = np.array(pos, float), np.array(vel, float) if moving else np.zeros((M, 2))
    radius = lambda q: np.hypot(q[:, 0], q[:, 1])
    if not moving or force is None:
        depth = lambda: np.zeros(M)
    elif force == "start":
        depth = lambda: OB.depth_at(radius(pos), populations, populations.shape[1])
    else:
        depth = lambda: sites.depth(psi, block, radius(pos), alive)
    s_now = depth()
    acc = OB.acceleration(pos, s_now)
    r_rest = radius(pos)
    threshold = np.array([g.random() for g in g_threshold])
    photons, beyond = np.zeros(M, int), np.zeros(M, int)
    line = getattr(sites, "line", "D1")                      # the line whose photons the atoms emit; the sites of a test carry none
    kick, work, E_R = np.zeros(M), np.zeros(M), recoil_uK(line)
    v_R = recoil_speed(line)
    lost_us, cause = np.full(M, np.inf), np.zeros(M, int)
    steps = np.rint(np.asarray(times_us, float) / dt).astype(int)
    record = {int(k): i for i, k in enumerate(steps)}
    first, last = (int(np.rint(window_us[0] / dt)), int(np.rint(window_us[1] / dt))) if window_us is not None else (0, 0)
    end = int(max(steps.max(), last))
    snap = min(int(np.rint(AFTER_US / dt)), end)                     # at AFTER_US, or at the end of a shorter run
    wsum = np.zeros(M)
    n_out, E_out, K_out, W_out, B_out, R_out = (np.full((len(steps), M), np.nan) for _ in range(6))
    emitted_out = np.zeros((len(steps), M), int)
    if lower:
        sites.landed, in_F1, lower_out = [], np.zeros(M), np.zeros((len(steps), M))
        rows_F1 = [np.array([i for (kind, g), (q, i) in sites.where.items() if kind == "ground" and g[0] == 1 and q == b], int) for b in range(len(sites.n))]
    V = OB._POTENTIAL[0]
    E0 = V(radius(pos)) + 0.5 * OB.KIN * np.sum(vel ** 2, axis=1)
    gained = lambda rows: V(radius(pos[rows])) + 0.5 * OB.KIN * np.sum(vel[rows] ** 2, axis=1) - E0[rows]
    frozen = np.full(M, np.nan)                # an atom lost: its radial energy gained less its recoil energies and the work, at the loss
    blocks = len(sites.n)
    occupation = lambda rows: (np.abs(psi[rows]) ** 2 @ sites.level) / np.sum(np.abs(psi[rows]) ** 2, axis=1)

    def snapshot():
        """the number of photons emitted, the populations of the axial levels (nan for an atom lost), that of the axial ground level and
        the internal populations of every atom now"""
        p = np.abs(psi) ** 2
        total = np.where(alive, p.sum(axis=1), 1.0)
        internal = np.zeros((M, blocks, max(sites.n)))
        internal[np.arange(M), block] = p.reshape(M, max(sites.n), N).sum(axis=2) / total[:, None]
        internal[~alive] = 0.0
        axial = np.where(alive[:, None], p.reshape(M, max(sites.n), N).sum(axis=1) / total[:, None], np.nan)
        return photons.copy(), axial, axial[:, 0].copy(), internal

    def resolved():
        """the population of every internal state of the block of every atom with every axial level now, at the node of the last step"""
        out = np.zeros((M, max(sites.n), N))
        for key in np.unique((node * blocks + block)[alive]):
            rows = np.nonzero(alive & (node * blocks + block == key))[0]
            p = np.abs(sites.bare(psi[rows], *divmod(int(key), blocks))) ** 2
            out[rows] = (p / np.sum(np.abs(psi[rows]) ** 2, axis=1, keepdims=True)).reshape(len(rows), max(sites.n), N)
        return dict(joint=out, block=block.copy())

    events = [e for e in (getattr(sites, name, None) for name in ("collisions", "lattice_photons", "field_noise")) if e is not None]          # of the modules core.collisions, ...
    turn = getattr(sites, "turn", None)                                      # the propagators of a step that depend on its phase in a beat (core.beat)
    for i in range(end):
        if turn is not None:
            turn(i)
        if moving:                                                           # velocity Verlet: the first half of the kick, and the drift
            vel += 0.5 * dt * acc
            mid = pos + 0.5 * dt * vel
            before, push = pos.copy(), axial_force(pos, s_now)
            pos += dt * vel
            r, outside = radius(mid), radius(pos) >= sites.r_wall           # the end of the drift too: a crossing in its second half
        else:
            r, outside = r_rest, np.zeros(M, bool)
        hit = np.nonzero(alive & ((r >= sites.r_wall) | outside))[0]      # an atom that reaches the wall of the core is lost on it
        if len(hit):
            alive[hit], lost_us[hit], cause[hit] = False, np.where(r[hit] >= sites.r_wall, i + 0.5, i + 1.0) * dt, 1
            frozen[hit] = gained(hit) - kick[hit] - work[hit]
            psi[hit] = new[hit] = 0.0
        node = sites.node(r)
        beyond += alive & (r > sites.r_cut)
        few = np.nonzero(alive & (sites.levels_of[node] < N))[0]           # in a site with fewer bound levels than the axis
        if len(few):
            p = np.abs(psi[few]) ** 2
            above = sites.level[None, :] >= sites.levels_of[node[few]][:, None]
            high = (p * above).sum(axis=1)
            for q in np.nonzero(high > 0)[0]:                                # the atom leaves with the probability of the levels above
                k, tot = few[q], p[q].sum()
                if g_other[k].random() < high[q] / tot:
                    alive[k], lost_us[k], cause[k] = False, (i + 0.5) * dt, 2
                    frozen[k] = gained([k])[0] - kick[k] - work[k]
                    psi[k] = new[k] = 0.0
                else:
                    psi[k] = np.where(above[q], 0.0, psi[k]) * np.sqrt(tot / (tot - high[q]))
        keys = node * blocks + block
        active = np.nonzero(alive)[0]
        order = active[np.argsort(keys[active], kind="stable")]
        for grp in np.split(order, np.flatnonzero(np.diff(keys[order])) + 1):
            if len(grp):
                j, b = divmod(int(keys[grp[0]]), blocks)
                d = sites.n[b] * N
                new[grp, :d] = psi[grp, :d] @ sites.nodes[j]["UT"][b]
                if d < D:
                    new[grp, d:] = 0.0
        norm = np.einsum("ij,ij->i", new.real, new.real) + np.einsum("ij,ij->i", new.imag, new.imag)
        for k in np.nonzero(alive & (norm < threshold))[0]:
            state, block[k], threshold[k], emitted = sites.within(int(node[k]), int(block[k]), psi[k], dt, threshold[k], g_threshold[k],
                                                                  g_channel[k])
            photons[k] += len(emitted)
            if lower:
                in_F1[k] += sum(float(np.sum(np.abs(q.reshape(-1, Nj)[rows_F1[b]]) ** 2)) for b, Nj, q in sites.landed)
                sites.landed.clear()
            for u in emitted:                                                # the transverse recoil, opposite to the emitted photon
                a = 2 * np.pi * g_kick[k].random()
                if moving and recoil:
                    vel[k] += v_R * np.sqrt(max(1 - u * u, 0.0)) * np.array([np.cos(a), np.sin(a)])
                    kick[k] += E_R * (1 - u * u)
            if state is None:
                frozen[k] = gained([k])[0] - kick[k] - work[k]
                alive[k], lost_us[k], cause[k] = False, (i + 1) * dt, 3
                new[k] = 0.0
            else:
                new[k] = state
        psi, new = new, psi
        psi[~alive] = 0.0
        for event in events:
            for k in event.step(sites, psi, node, pos, vel, alive, dt, block):
                alive[k], lost_us[k], cause[k] = False, (i + 1) * dt, 3
                frozen[k] = gained([k])[0] - kick[k] - work[k]
                psi[k] = 0.0
        if moving:                                                           # the force of the state at the end of the step, its second
            s_now = depth()                                                  # half kick, and the work of its axial part over the step
            acc = OB.acceleration(pos, s_now)
            vel += 0.5 * dt * acc
            work += np.sum(0.5 * (push + axial_force(pos, s_now)) * (pos - before), axis=1)
        if first < i + 1 <= last:
            rows = np.nonzero(alive)[0]
            wsum[rows] += occupation(rows)
        if i + 1 in record:
            row = record[i + 1]
            rows = np.nonzero(alive)[0]
            n_out[row, rows] = occupation(rows)
            E_out[row, rows] = gained(rows)
            K_out[row, rows] = kick[rows]
            W_out[row, rows] = work[rows]
            R_out[row, rows] = radius(pos[rows]) if moving else r_rest[rows]
            B_out[row] = np.where(alive, E_out[row] - K_out[row] - W_out[row], frozen)
            emitted_out[row] = photons
            if lower:
                lower_out[row] = in_F1
        if i + 1 == snap:
            photons_after, axial, P0, internal = snapshot()
            more = resolved() if joint else {}
    window = np.where(alive, wsum / max(last - first, 1), np.nan) if window_us is not None else np.full(M, np.nan)
    if lower:
        sites.landed, more = None, dict(more, lower_t=lower_out)
    return dict(n=n_out, window=window, photons=photons_after, photons_t=emitted_out, E=E_out, K=K_out, W=W_out, B=B_out, R=R_out, beyond=beyond * sites.step, lost_us=lost_us,
                cause=cause, P0=P0, axial=axial, internal=internal, **more)


# the cloud -----------------------------------------------------------------------------------------------------------------------------------
def atoms(start, phases=OB.PHASES):
    """the atoms of the cloud of chapter 9 for the start: for each orbit of the population (core.orbits.thermal_orbits) and each of the phases
    uniform in time from its outer turning point, the orbit index, the weight, and the position (um) and velocity (um/us) in the plane of the
    core. The weight is that of the orbit shared among its phases times the axial weight A(r) of core.cloud at the starting radius, and the
    weights sum to one, as those of core.orbits.OrbitProblem.atom_weights"""
    T_r, T_ax = par.STARTS[start]
    orbits, _ = OB.thermal_orbits(T_r, OB.ENERGIES, OB.MOMENTA, OB.OUTER)
    pos, vel = OB._start_positions(start, OB.ENERGIES, OB.MOMENTA, OB.OUTER, phases)
    rows = []
    for i, o in enumerate(orbits):
        for k in range(phases):
            rows.append((i, o["weight"] / phases * float(cloud.axial_weight(np.hypot(*pos[i, k]), T_ax)), tuple(pos[i, k]), tuple(vel[i, k])))
    total = sum(w for _, w, _, _ in rows)
    return orbits, [(i, w / total, p, v) for i, w, p, v in rows]


def allocate(weights, count):
    """the number of trajectories of each atom: count shared in proportion to the weights, at least two each"""
    w = np.asarray(weights, float)
    return np.maximum(2, np.rint(count * w / w.sum()).astype(int))


def ratio(n, atom, weights, counts):
    """the mean of n over the trajectories still trapped, as a ratio estimator, and its linearization. The values n have a row per time and
    a column per trajectory (nan once lost), atom gives the stratum (the atom of the cloud) of each trajectory, weights the weight w_a of
    each stratum and counts its number N_a of trajectories, each of which must be a column of n. With S the indicator of a trajectory still
    trapped, X its n (zero once lost) and the weights normalized to sum to one, the mean is mu = sum_a w_a mean_a(X) / D, where
    D = sum_a w_a mean_a(S) is the weighted fraction still trapped and each mean_a runs over the N_a trajectories of the stratum: the mean
    over the atoms still trapped, each weighted by its weight times the fraction of its trajectories still there. To first order in the
    stratum means, mu moves by the mean over the strata of Z = (X - mu S) / D, the influence of each trajectory, so that the variance of mu
    over repeated draws of the trajectories, survival included, is sum_a w_a^2 var_a(Z) / N_a (spread). Returns mu and D, a value per row,
    and Z, a value per element of n. Where they are undefined, mu and D are nan: on a row with no trajectory still trapped (D = 0), and on
    every row if a stratum of positive weight has no trajectory"""
    n = np.atleast_2d(np.asarray(n, float))
    atom, w, N = np.asarray(atom, int), np.asarray(weights, float), np.asarray(counts)
    A = len(w)
    if not np.array_equal(np.bincount(atom, minlength=A), N):
        raise ValueError("the counts are not the numbers of trajectories of the strata")
    kept = ~np.isnan(n)
    x = np.where(kept, n, 0.0)
    k = np.array([np.bincount(atom, row, A) for row in kept.astype(float)])
    s1 = np.array([np.bincount(atom, row, A) for row in x])
    present = N > 0
    with np.errstate(divide="ignore", invalid="ignore"):
        W = np.where(present, w[None, :] * k / np.where(present, N, 1)[None, :], np.where(w > 0, np.nan, 0.0))
        m = s1 / np.maximum(k, 1)
        total = W.sum(axis=1)
        mu = (W * m).sum(axis=1) / total
        D = total / np.sum(w)
        Z = (x - mu[:, None] * kept) / D[:, None]
    return mu, D, Z


def spread(Z, atom, weights, counts):
    """the standard error (sum_a w_a^2 var_a(Z) / N_a)^1/2 of the mean over the strata of the influences Z (a row per time and a column per
    trajectory, as ratio returns them), with the weights w_a normalized to sum to one and the sample variance var_a over the N_a trajectories
    of each stratum; nan on every row if a stratum of positive weight has fewer than two trajectories, whose variance is undefined"""
    Z = np.atleast_2d(Z)
    atom, w, N = np.asarray(atom, int), np.asarray(weights, float) / np.sum(weights), np.asarray(counts, float)
    A = len(w)
    ss = np.zeros((len(Z), A))
    for i, row in enumerate(Z):
        dev = row - (np.bincount(atom, row, A) / np.maximum(N, 1))[atom]      # two passes: the deviations from the mean of each stratum
        ss[i] = np.bincount(atom, dev * dev, A)
    var = ss / np.maximum(N - 1, 1)
    se = np.sqrt((w * w * var / np.maximum(N, 1)).sum(axis=1))
    return np.where(np.any((w > 0) & (N < 2)), np.nan, se)


def stratified(n, atom, weights, counts):
    """the mean of n over the trajectories still trapped (ratio, with the arguments of ratio), each atom weighted by its weight times the
    fraction of its trajectories still there: the mean, its standard error, which includes the fluctuation of the fraction still trapped
    (spread), and the weighted fraction still trapped, each a value per row of n and nan where it is undefined (ratio, spread)"""
    mu, D, Z = ratio(n, atom, weights, counts)
    return mu, spread(Z, atom, weights, counts), D


def contrast(b, a, atom, weights, counts):
    """the comparison of two runs b and a of the same trajectories, on the same atoms with the same seeds, each with a row per time and a
    column per trajectory as in ratio: a dict of values per row. difference is mu_b - mu_a, the difference of the two means, each over the
    atoms still trapped in its own run (ratio): the difference of the quantity that the search minimizes. difference_sem is its standard
    error from the pairs, (sum_a w_a^2 var_a(Z_b - Z_a) / N_a)^1/2, each influence Z with the mean and the fraction still trapped of its own
    run. common and common_sem are the mean of b - a over the trajectories trapped in both runs and its standard error (stratified), a
    secondary diagnostic that weights each atom by the fraction of its trajectories trapped in both. survival_a, survival_b and survival_both
    are the weighted fractions still trapped in a, in b and in both"""
    a, b = np.atleast_2d(np.asarray(a, float)), np.atleast_2d(np.asarray(b, float))
    mu_a, D_a, Z_a = ratio(a, atom, weights, counts)
    mu_b, D_b, Z_b = ratio(b, atom, weights, counts)
    common, common_sem, both = stratified(b - a, atom, weights, counts)
    return dict(difference=mu_b - mu_a, difference_sem=spread(Z_b - Z_a, atom, weights, counts), common=common, common_sem=common_sem,
                survival_a=D_a, survival_b=D_b, survival_both=both)


def thermal_levels(problem, r_um, T_uK, levels=OB.LEVELS):
    """the thermal distribution at T_uK over the kept axial levels of the site at the radius r_um, at most levels of them"""
    site = cloud.Site(problem, r_um)
    P = MO.thermal(site.motion, min(levels, site.N), T_uK)
    return P / P.sum()


class Cloud:
    """the atoms of the cloud of chapter 9 for a start, with count trajectories shared among them in proportion to their weights: the orbit,
    weight and number of trajectories of each atom, and the atom, position, velocity and axial level at t = 0 of each trajectory. The axial
    level is drawn from the axial start of the atom (core.orbits.start_levels, the thermal distribution over the kept levels, at most levels
    of them, of the site at its starting radius), which populations holds for the force of chapter 9. The draws of the atom a come from the
    seed (7, index of the start, a), followed by campaign_code(campaign) for a cloud of a campaign, whose trajectories carry the same code in
    their seeds (seeds): the clouds of two campaigns draw independent levels, while the clouds of one campaign draw the same random numbers,
    which give the same level for any number of trajectories of the atom and the matched level for any number of levels"""

    def __init__(self, problem, start, count, levels=OB.LEVELS, campaign=None):
        self.start, self.campaign = start, campaign
        self.orbits, rows = atoms(start)
        self.orbit = np.array([i for i, _, _, _ in rows])
        self.weights = np.array([w for _, w, _, _ in rows])
        self.counts = allocate(self.weights, count)
        self.atom = np.repeat(np.arange(len(rows)), self.counts)
        self.pos = np.array([rows[a][2] for a in self.atom], float)
        self.vel = np.array([rows[a][3] for a in self.atom], float)
        index = list(par.STARTS).index(start)
        code = () if campaign is None else (campaign_code(campaign),)
        self.populations = OB.start_levels(start, levels).reshape(len(rows), levels)
        self.levels = np.concatenate([np.random.default_rng((7, index, a) + code).choice(levels, size=m, p=P / P.sum())
                                      for a, (P, m) in enumerate(zip(self.populations, self.counts))])

    def __len__(self):
        return len(self.atom)

    def fingerprint(self):
        """the fingerprint of the trajectories of the cloud: its start, campaign, atoms, weights, counts, and the starting state of every
        trajectory"""
        return fingerprint(self.start, self.campaign, self.weights, self.counts, self.atom, self.pos, self.vel, self.levels)

    def estimate(self, values, idx=None):
        """the mean over the atoms still trapped of values (one per trajectory of idx, or of all, nan once lost), its standard error and the
        weighted fraction still trapped (stratified), the trajectories of idx being the draws of each atom: nan if an atom has none"""
        idx = np.arange(len(self)) if idx is None else np.asarray(idx, int)
        take = np.bincount(self.atom[idx], minlength=len(self.weights))
        m, e, f = stratified(values, self.atom[idx], self.weights, take)
        return float(m[0]), float(e[0]), float(f[0])

    def mean(self, values, idx=None):
        """the mean over the atoms still trapped of values and its standard error (estimate)"""
        return self.estimate(values, idx)[:2]

    def contrast(self, b, a, idx=None):
        """the comparison of the values b and a of two runs of the trajectories idx, or of all, with the same random numbers (contrast)"""
        idx = np.arange(len(self)) if idx is None else np.asarray(idx, int)
        take = np.bincount(self.atom[idx], minlength=len(self.weights))
        return {key: float(value[0]) for key, value in contrast(b, a, self.atom[idx], self.weights, take).items()}

    def subset(self, size):
        """the indices of a stratified subset of about size trajectories: the first ones of each atom, in proportion to its count, at least
        two"""
        first = np.concatenate([[0], np.cumsum(self.counts)[:-1]])
        take = np.minimum(self.counts, np.maximum(2, np.rint(self.counts * size / self.counts.sum()).astype(int)))
        return np.concatenate([f + np.arange(t) for f, t in zip(first, take)])


class Fixed:
    """count trajectories of one atom at rest at the radius r_um, with axial levels drawn from the thermal distribution of its site with the
    seed, followed by campaign_code(campaign) for an atom of a campaign"""

    def __init__(self, problem, start, r_um, count, seed, campaign=None):
        self.start, self.r_um, self.campaign = start, float(r_um), campaign
        self.pos, self.vel = np.tile((r_um, 0.0), (count, 1)), np.zeros((count, 2))
        P = thermal_levels(problem, r_um, par.STARTS[start][1])
        code = () if campaign is None else (campaign_code(campaign),)
        self.levels = np.random.default_rng(tuple(np.atleast_1d(seed).tolist()) + code).choice(len(P), size=count, p=P)

    def __len__(self):
        return len(self.levels)


def seeds(start, indices, mode, campaign=None):
    """the seeds of the trajectories of the start with these indices in the run mode, (mode, index of the start, index of the trajectory),
    followed by campaign_code(campaign) for a campaign: shared by every run of the same trajectories in one mode of one campaign, and
    independent of the batch that carries a trajectory"""
    code = () if campaign is None else (campaign_code(campaign),)
    return [(mode, list(par.STARTS).index(start), int(i)) + code for i in indices]


def merged(A, kernel, most=100):
    """the jump operators A (channels x sublevels x sublevels) and their recoil kernels, with the channels of every kernel that has more than most of them
    replaced by the orthogonal ones that the singular values of their stack give. The sum of A rho A^dagger, and with it the master equation, stays the
    same. The many lines of a modulator with two drives act through a few tens of independent operators"""
    out, index = [], []
    for q in np.unique(kernel):
        B = A[kernel == q]
        if len(B) > most:
            flat = B.reshape(len(B), -1)
            used = np.abs(flat).max(axis=0) > 0                                 # the pairs of sublevels that some jump links: those of the ground levels
            try:
                _, s, v = np.linalg.svd(flat[:, used], full_matrices=False)
            except np.linalg.LinAlgError:                                       # the divide and conquer of numpy fails on a few matrices, which the QR iteration takes
                _, s, v = svd(flat[:, used], full_matrices=False, lapack_driver="gesvd")
            flat = np.zeros((len(s), flat.shape[1]), complex)
            flat[:, used] = s[:, None] * v
            B = flat[s > 1e-9 * s[0]].reshape(-1, *A.shape[1:])
        out.append(B)
        index += [q] * len(B)
    return np.concatenate(out), np.array(index)


def drawing(A, kernel, w, Ms):
    """what CoherentSites.jump needs to draw a channel: T, the sum of w M^dagger M over the emission nodes of each kernel; W, the sparse matrix that takes the
    elements of conj(P) T P^T of all kernels to the weight of each channel; and parts, the target and source sublevels of each channel with its elements"""
    n = A.shape[1]
    keep = np.abs(A) > 1e-14 * np.abs(A).max(axis=(1, 2), keepdims=True)
    parts = [(np.nonzero(k.any(axis=1))[0], np.nonzero(k.any(axis=0))[0]) for k in keep]
    parts = [(to, of, a[np.ix_(to, of)]) for (to, of), a in zip(parts, A)]
    rows, columns, values = [], [], []
    for c, (_, of, a) in enumerate(parts):
        g = a.conj().T @ a
        rows.append(np.full(g.size, c))
        columns.append((kernel[c] * n * n + of[:, None] * n + of[None, :]).ravel())
        values.append(g.ravel())
    W = csr_matrix((np.concatenate(values), (np.concatenate(rows), np.concatenate(columns))), shape=(len(A), len(Ms) * n * n))
    return dict(T=np.array([np.einsum("k,kmn,kmp->np", a, M.conj(), M) for a, M in zip(w, Ms)]), W=W, parts=parts)


class CoherentSites(Sites):
    """the Sites of the coherent model (core.d1.CoherentModel), for the full tensor light shift of the D2 line. All internal sublevels form one
    block, and a jump carries several of them into several at once, with their coherence: a channel is its internal operator A and its kernel.
    With Y the state after the recoil of one kernel and emission node, one row for each sublevel, the channel has the weight
    Tr(A^dagger A Y Y^dagger), and A Y is the state after the jump. The decay operator is a matrix between the sublevels"""
    WHOLE = True                                                             # the propagator over a step acts on every sublevel

    def __init__(self, problem, s, nodes=NODES, levels=OB.LEVELS, step_us=STEP_US, emission=None):
        self.r_cut, self.r_wall = OB.cut_radius_um(), wall_radius_um()
        self.line = getattr(problem, "line", "D1")
        self.dr, self.step = self.r_cut / (nodes - 1), step_us
        self.radii = self.dr * np.arange(int(np.floor(self.r_wall / self.dr + 1e-9)) + 1)
        self.N, self.nodes = None, []
        for r in self.radii:
            site = cloud.Site(problem, r)
            Nj = min(levels, site.N)
            L = site.build(s, Nj, emission)
            if not hasattr(L, "_lam"):
                raise ValueError("the effective Hamiltonian of a site is not diagonalizable to the required condition")
            if self.N is None:
                self.N, self.n, self.where = Nj, [L.n], dict(site._model.where)
            n = L.n
            emb = np.array([i * self.N + k for i in range(n) for k in range(Nj)])
            U = np.zeros((n * self.N, n * self.N), complex) if self.WHOLE else np.zeros((0, 0), complex)
            if self.WHOLE:
                U[np.ix_(emb, emb)] = (L._S * np.exp(-1j * L._lam * step_us)) @ L._Si
            K = 1j * (L.Heff - L.Heff.conj().T)                              # the decay operator between the sublevels, the same at every level
            A, kernel, w, Ms = [], [], [], []
            for q, (operators, weights, M, _) in enumerate(L.channels):
                w.append(np.asarray(weights, float))
                Ms.append(np.asarray(M, complex))
                A += [np.asarray(a, complex) for a in operators]
                kernel += [q] * len(operators)
            A, kernel = merged(np.array(A), np.array(kernel))
            S, E_abs = np.zeros((self.N, self.N)), np.full(self.N, np.nan)
            S[:Nj, :Nj], E_abs[:Nj] = site.motion.depth_operator(Nj), site.motion.absolute(Nj) * 1e3 / C.KHZ_PER_UK
            self.nodes.append(dict(r_um=float(r), N=Nj, emb=[emb], eig=[(L._lam, L._S, L._Si)], UT=[np.ascontiguousarray(U.T)], K=K[::Nj, ::Nj], A=A,
                                   kernel=kernel, w=np.array(w), Mt=np.array(Ms).transpose(0, 1, 3, 2), S=S, E_abs=E_abs, motion=site.motion, **drawing(A, kernel, w, Ms)))
        cloud._lattice.cache_clear()
        self.collisions = self.lattice_photons = None
        self.levels_of = np.array([nd["N"] for nd in self.nodes])
        self.D = max(self.n) * self.N
        self.u = np.polynomial.legendre.leggauss(self.nodes[0]["w"].shape[1])[0]
        self.level = np.tile(np.arange(self.N), max(self.n)).astype(float)
        self.pairs = np.array([np.hstack([a["S"], b["S"]]) for a, b in zip(self.nodes[:-1], self.nodes[1:])])

    def jump(self, j, b, phi, rng):
        """a jump from the local state phi, as Sites.jump. The channel is drawn first, from its weight summed over the emission nodes, and then the node,
        so that one random number picks the same pair as the cumulative sum over all of them"""
        nd = self.nodes[j]
        Nj = nd["N"]
        P = phi.reshape(-1, Nj)                                              # one row for each sublevel
        cum = np.cumsum(np.maximum((nd["W"] @ (P.conj() @ nd["T"] @ P.T).ravel()).real, 0.0))
        target = rng.random() * float((P.conj() * (nd["K"] @ P)).sum().real)
        c = int(np.searchsorted(cum, target, side="right"))
        if c >= len(cum):
            return None
        q = nd["kernel"][c]
        to, of, a = nd["parts"][c]
        Z = a @ (P[of] @ nd["Mt"][q])                                         # the state after the jump for each emission node
        nodes = nd["w"][q] * (np.abs(Z) ** 2).sum(axis=(1, 2))
        k = min(int(np.searchsorted(np.cumsum(nodes), target - (cum[c - 1] if c else 0.0), side="right")), len(nodes) - 1)
        new = np.zeros((len(P), Nj), complex)
        new[to] = Z[k]
        new = new.ravel()
        new /= np.linalg.norm(new)
        if self.landed is not None:
            self.landed.append((0, Nj, new))
        return 0, new, float(self.u[k])


class Unslaved(ValueError):
    """raised by SlavedSites where a tone empties a ground sublevel about as fast as the excited ones decay, so that the excited amplitudes do not follow the ground ones"""


class SlavedSites(CoherentSites):
    """the CoherentSites with the excited amplitudes slaved to the ground ones. The excited sublevels decay within tens of nanoseconds, much faster than
    a step, so that after a short transient the state lies in the span of the slow eigenvectors R of the effective Hamiltonian, one for each ground
    state: psi_e = S psi_g with S = R_e R_g^-1. The state that follow() steps is phi = C psi_g with C = (1 + S^dagger S)^(1/2), whose norm is that of the
    whole state. Its propagator B exp(-i lambda t) B^-1 with B = C R_g has a third of the dimension. The transient after a photon is followed with every
    eigenvector (evolve). core/test_ensemble.py compares both classes trajectory by trajectory"""
    WHOLE = False                                                            # its propagator over a step acts on the ground sublevels alone

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        ground = sorted(i for (kind, g), (b, i) in self.where.items() if kind == "ground")
        if ground != list(range(len(ground))):
            raise ValueError("the ground sublevels do not come first in the block")
        n = len(ground)
        for nd in self.nodes:
            Nj, (lam, S, Si) = nd["N"], nd["eig"][0]
            order = np.argsort(-lam.imag)                                    # Im(lambda) = -decay / 2: the slow ones first
            slow, gap = np.sort(order[:n * Nj]), lam.imag[order[n * Nj - 1]] - lam.imag[order[n * Nj]]
            if gap * self.step < 10:
                raise Unslaved("the excited sublevels do not decay within a step")
            R = S[:, slow]
            Rg, Re = R[:n * Nj], R[n * Nj:]
            inv = np.linalg.inv(Rg)
            slave = Re @ inv
            m, v = np.linalg.eigh(np.eye(n * Nj) + slave.conj().T @ slave)
            Cs, Ci = (v * np.sqrt(m)) @ v.conj().T, (v / np.sqrt(m)) @ v.conj().T
            B, Bi = Cs @ Rg, inv @ Ci
            emb = np.array([i * self.N + k for i in range(n) for k in range(Nj)])
            U = np.zeros((n * self.N, n * self.N), complex)
            U[np.ix_(emb, emb)] = (B * np.exp(-1j * lam[slow] * self.step)) @ Bi
            nd.update(emb=[emb], UT=[np.ascontiguousarray(U.T)], slow=lam[slow], left=Si[slow], B=B, Bi=Bi, R=R, C=Cs, Ci=Ci, ground=n * Nj)
        self.n, self.D = [n], n * self.N
        self.level = np.tile(np.arange(self.N), n).astype(float)

    def bare(self, psi, j, b):
        """the ground amplitudes psi_g = C^-1 phi of the states phi. The excited amplitudes S psi_g hold the rest of the norm of phi"""
        nd = self.nodes[j]
        out = np.zeros_like(psi)
        out[:, nd["emb"][0]] = psi[:, nd["emb"][0]] @ nd["Ci"].T
        return out

    def evolve(self, nd, psi, left, threshold):
        """the local state psi after the time left, or its state at the time of its next photon: (state, time, whether it emits)"""
        lam, S, Si = nd["eig"][0]
        c = Si @ psi
        at = lambda tau: S @ (np.exp(-1j * lam * tau) * c)
        end = at(left)
        if np.vdot(end, end).real >= threshold:
            return end, left, False
        tau = brentq(lambda t: np.linalg.norm(at(t)) ** 2 - threshold, 0.0, left, xtol=SLAVED_TIME_US, rtol=1e-9)
        return at(tau), tau, True

    def within(self, j, b, phi, left, threshold, rng, channels=None):
        channels = rng if channels is None else channels
        nd = self.nodes[j]
        emb, lam, B, n = nd["emb"][0], nd["slow"], nd["B"], nd["ground"]
        c, photons, emits, first = nd["Bi"] @ phi[emb], [], False, True
        while True:
            at = lambda tau: B @ (np.exp(-1j * lam * tau) * c)
            if first or (left > TRANSIENT_US and np.linalg.norm(at(TRANSIENT_US)) ** 2 >= threshold):
                end = at(left)
                if np.vdot(end, end).real >= threshold:
                    out = np.zeros(self.D, complex)
                    out[emb] = end
                    return out, b, threshold, photons
                tau = brentq(lambda t: np.linalg.norm(at(t)) ** 2 - threshold, 0.0 if first else TRANSIENT_US, left, xtol=SLAVED_TIME_US, rtol=1e-9)
                state = nd["R"] @ (np.exp(-1j * lam * tau) * c)
            else:                                                            # the transient after a photon, with every eigenvector
                state, tau, emits = self.evolve(nd, psi, left, threshold)
                if not emits:
                    out = np.zeros(self.D, complex)
                    out[emb] = nd["C"] @ state[:n]
                    return out * np.linalg.norm(state) / np.linalg.norm(out), b, threshold, photons
            res = self.jump(j, b, state, channels)
            left -= tau
            if res is None:
                return None, b, threshold, photons
            b, psi, u = res
            photons.append(u)
            c, first = nd["left"] @ psi, False                               # the part of the new state in the slow eigenvectors
            threshold = rng.random()


_SITES = {}


def sites_for(problem, x, nodes=NODES, levels=OB.LEVELS, step_us=STEP_US):
    """the Sites of the settings x for the problem, kept for the last settings and problem (problem_identity) used in this process: with every coherence they are SlavedSites, or
    CoherentSites, with every eigenvector of the excited sublevels, where the excited amplitudes cannot follow the ground ones (Unslaved)"""
    key = (problem_identity(problem), tuple(np.round(np.asarray(x, float), 12)), nodes, levels, step_us)
    if key not in _SITES:
        _SITES.clear()
        kind = SlavedSites if getattr(problem, "tensor", "diagonal") == "full" or getattr(problem, "coherent", False) else Sites
        if getattr(problem, "beat", None):                                   # two tones on the acousto-optic modulator, imported here since core.beat imports this module
            from .beat import BeatSites as kind
        inputs = problem, problem.settings(np.asarray(x)), nodes, levels, step_us
        try:
            _SITES[key] = kind(*inputs)
        except Unslaved:
            _SITES[key] = CoherentSites(*inputs)
    return _SITES[key]


def _batch(args):
    problem, x, nodes, levels, step_us, pos, vel, lev, times, sds, moving, recoil, window_us, force, populations = args[:15]
    streams = bool(args[15]) if len(args) > 15 else False
    return follow(sites_for(problem, x, nodes, levels, step_us), pos, vel, lev, times, sds, moving, recoil, window_us, force, populations,
                  streams=streams)


def output_times(long=False):
    """the times (us) at which the trajectories are recorded: those of the curves of every chapter from 1 us on, on the grid of the steps,
    and for a cloud followed to 20 ms (long) every 250 us from 10 to 20 ms"""
    from . import optimize as O
    t = [t for t in O.CURVE_TIMES_US if t >= 1.0] + (list(np.arange(AFTER_US + 250.0, LATE_US[1] + 1.0, 250.0)) if long else [])
    return np.unique(np.rint(np.array(t)))


def at_10ms(times):
    """the index of AFTER_US among the recorded times"""
    k = int(np.searchsorted(times, AFTER_US))
    assert times[k] == AFTER_US
    return k


def dispatch_order(n, workers):
    """the order in which to queue n batches for a pool of this many processes: the batches written row by row in a table of `workers` rows
    are queued column by column, so that the process that takes the w-th batch of the queue takes in turn the batches of row w, which are
    consecutive"""
    rows = -(-n // workers)
    return [w * rows + r for r in range(rows) for w in range(workers) if w * rows + r < n]


class Runner:
    """runs trajectories in a pool of processes, in batches of BATCH trajectories, each process keeping the Sites of the settings it last
    used. The pool hands the batches out in turn, so that the k-th process to become free takes roughly every W-th batch, W the number of
    processes; the batches are queued in the order that gives each such sequence consecutive batches of one set of settings, so that a
    process builds few Sites. The results depend on this order only through rounding (see the random numbers in the module)"""

    def __init__(self, pool, problem):
        self.pool, self.problem = pool, problem
        self.workers = max(1, int(getattr(pool, "_processes", 1)))

    def jobs(self, cld, x, idx, moving, recoil, mode, nodes, levels, step_us, long, force=FORCE, streams=False, batch=BATCH):
        """the batches of the trajectories idx of cld (a Cloud or a Fixed) at the settings x, recorded at output_times(long), and with
        long over the window LATE_US, in the radial force force (with "start", the thermal start of each trajectory's atom), with one
        generator per purpose with streams (follow), in batches of batch trajectories. Each trajectory carries the seed of its index, its
        mode and the campaign of cld (seeds), whatever its batch"""
        out = []
        for a in range(0, len(idx), batch):
            c = idx[a:a + batch]
            populations = cld.populations[cld.atom[c]] if force == "start" else None
            out.append((self.problem, np.asarray(x, float), nodes, levels, step_us, cld.pos[c], cld.vel[c], cld.levels[c], output_times(long),
                        seeds(cld.start, c, mode, getattr(cld, "campaign", None)), moving, recoil, LATE_US if long else None, force,
                        populations, streams))
        return out

    def many(self, runs):
        """several runs, each a dict of the arguments of jobs (with idx an array of trajectory indices or None for all); the results of each
        run joined over its batches"""
        specs = []
        for spec in runs:
            spec = dict(dict(moving=True, recoil=True, mode=1, nodes=NODES, levels=OB.LEVELS, step_us=STEP_US, long=False, force=FORCE,
                             streams=False), **spec)
            spec["idx"] = np.arange(len(spec["cld"])) if spec.get("idx") is None else np.asarray(spec["idx"], int)
            specs.append(spec)
        jobs, owner = [], []
        for k, spec in enumerate(specs):
            more = self.jobs(**spec)
            jobs += more
            owner += [k] * len(more)
        order = dispatch_order(len(jobs), self.workers)
        parts = [None] * len(jobs)
        for i, part in zip(order, self.pool.map(_batch, [jobs[i] for i in order], chunksize=1)):
            parts[i] = part
        out = []
        for k in range(len(specs)):
            mine = [p for p, o in zip(parts, owner) if o == k]
            out.append({key: np.concatenate([q[key] for q in mine], axis=-1 if mine[0][key].ndim == 2 and key in ("n", "E", "K", "W", "B", "R") else 0)
                        for key in mine[0]})
        return out

    def run(self, **spec):
        return self.many([spec])[0]


# the stages of chapter 10 --------------------------------------------------------------------------------------------------------------------
def _pool(workers):
    from multiprocessing import Pool
    from . import manifold as MF
    return Pool(workers or MF.WORKERS)


def _start_x(previous, start):
    from . import optimize as O
    return np.array(O.load(previous, O.filename("optimum", start))["refinement"]["x"], float)


def run_fixed(problem, previous, directory, start="default", workers=None):
    """at the optimum of chapter 9 (in the results folder previous), FIXED_COUNT trajectories of an atom at rest at each radius of
    FIXED_RADII, a fraction of the cut on the grid of the nodes: <n> and the fraction still trapped against time with their standard errors,
    and the same quantities from the master equation of chapter 8 at that radius; written to fixed.json"""
    from . import optimize as O
    x = _start_x(previous, start)
    s = problem.settings(x)
    times = output_times()
    radii = np.linspace(0.0, OB.cut_radius_um(), NODES)
    atoms_at_rest = [Fixed(problem, start, float(radii[int(np.rint(f * (NODES - 1)))]), FIXED_COUNT, (5, k), campaign="fixed")
                     for k, f in enumerate(FIXED_RADII)]
    with _pool(workers) as pool:
        res = Runner(pool, problem).many([dict(cld=a, x=x, moving=False, recoil=False, mode=3 + k) for k, a in enumerate(atoms_at_rest)])
    out = dict(x=x.tolist(), times_us=times.tolist(), count=FIXED_COUNT, atoms=[])
    for a, r in zip(atoms_at_rest, res):
        n = r["n"]
        kept = ~np.isnan(n)
        q = OB.local(problem, s, a.r_um, start, OB.LEVELS)
        at = lambda key: np.interp(np.log(times), np.log(OB.CURVE_US), q[key])
        mean, sem, master = np.nanmean(n, axis=1), np.nanstd(n, axis=1, ddof=1) / np.sqrt(kept.sum(axis=1)), at("n_t")
        z = np.abs(mean - master) / sem
        out["atoms"].append(dict(r_um=a.r_um, p=float(trap.profile(a.r_um)), mean=mean.tolist(), sem=sem.tolist(), kept=kept.mean(axis=1).tolist(),
                                 kept_sem=np.sqrt(kept.mean(axis=1) * (1 - kept.mean(axis=1)) / kept.shape[1]).tolist(),
                                 master=master.tolist(), master_kept=(1 - at("lost_t")).tolist(), z_max=float(np.max(z)),
                                 z_max_us=float(times[int(np.argmax(z))]), photons=float(r["photons"].mean())))
    O.save(directory, "fixed.json", out)


def _local_fixed(args):
    problem, s, r_um, start, levels = args
    return OB.local(problem, s, r_um, start, levels)


def run_fixed_master(problem, directory, start="default", workers=None):
    """the master-equation columns of fixed.json (master, master_kept, z_max) computed again with the relaxation curves of core.orbits, the
    trajectories kept as they are: they do not depend on these curves. The columns they replace stay in the file under master_before"""
    from . import optimize as O
    out = O.load(directory, "fixed.json")
    s = problem.settings(np.array(out["x"], float))
    times = np.array(out["times_us"])
    with _pool(workers or len(out["atoms"])) as pool:
        qs = pool.map(_local_fixed, [(problem, s, a["r_um"], start, OB.LEVELS) for a in out["atoms"]], chunksize=1)
    for a, q in zip(out["atoms"], qs):
        at = lambda key: np.interp(np.log(times), np.log(OB.CURVE_US), q[key])
        master = at("n_t")
        z = np.abs(np.array(a["mean"]) - master) / np.array(a["sem"])
        a["master_before"] = {k: a[k] for k in ("master", "master_kept", "z_max", "z_max_us")}
        a.update(master=master.tolist(), master_kept=(1 - at("lost_t")).tolist(), z_max=float(np.max(z)),
                 z_max_us=float(times[int(np.argmax(z))]))
    O.save(directory, "fixed.json", out)


def _summary(cld, res, times, details=False):
    """the cloud of the trajectories res: <n> against time with its standard error and the fraction still trapped; <n> after 10 ms with its
    standard error, the same for each orbit (with its weight in core.orbits.thermal_orbits, before the axial weight A(r) of its starting
    radius, which the cloud adds, and before any loss) with the mean populations of
    its axial levels over its atoms still trapped (P_n, whose mean level is its <n>), and the fractions of the
    atoms lost by then on the wall of the core (wall), on entering a site that binds fewer levels (spill) and by a recoil above the bound levels of the site (recoil); the mean number of photons in 10 ms, the
    radial energy gained since the start against time with its standard error, the mean sum of the recoil energies of the photons emitted,
    the mean over every trajectory, each up to its loss, of the radial energy gained less these recoil energies and the work of the axial
    force after 10 ms, and the fraction of the time spent beyond the cut. For a cloud followed to 20 ms, also <n> at 20 ms and the mean over
    LATE_US, each with its standard error, the mean over LATE_US less <n> after 10 ms (contrast: the difference of the two means with the
    standard error of the pairs, and the mean difference over the trajectories trapped to the end of the window, labeled common), and the
    fractions lost by 20 ms. With details, also
    single trajectories of the heaviest atom, the distribution of the number of photons in 10 ms, the population of the axial ground level
    and the internal populations after 10 ms"""
    mean, sem, kept = stratified(res["n"], cld.atom, cld.weights, cld.counts)
    k = at_10ms(times)
    per = cld.weights[cld.atom] / cld.counts[cld.atom]                  # the weight of each trajectory
    gain, gain_sem, _ = stratified(res["E"], cld.atom, cld.weights, cld.counts)
    kicks, _, _ = stratified(res["K"], cld.atom, cld.weights, cld.counts)
    balance, balance_sem, _ = stratified(res["B"], cld.atom, cld.weights, cld.counts)     # over every trajectory, lost or not
    orbits = []
    for i, o in enumerate(cld.orbits):
        sel = np.nonzero(cld.orbit[cld.atom] == i)[0]
        mine = np.unique(cld.atom[sel])
        m, s, _ = stratified(res["n"][k, sel], np.searchsorted(mine, cld.atom[sel]), cld.weights[mine], cld.counts[mine])
        P, _, _ = stratified(res["axial"][sel].T, np.searchsorted(mine, cld.atom[sel]), cld.weights[mine], cld.counts[mine])
        orbits.append(dict(E_uK=o["E_uK"], L=o["L"], r_max_um=o["r_max_um"], weight=o["weight"], n_10ms=float(m[0]), sem=float(s[0]),
                           count=int(len(sel)), P_n=[float(q) for q in P]))
    lost = lambda t: {name: float(per @ ((res["cause"] == c) & (res["lost_us"] <= t)) / per.sum())
                      for c, name in ((1, "wall"), (2, "spill"), (3, "recoil"))}
    out = dict(n_t=mean.tolist(), sem_t=sem.tolist(), kept_t=kept.tolist(), n_10ms=float(mean[k]), sem_10ms=float(sem[k]),
               lost_10ms=float(1 - kept[k]), lost_by_10ms=lost(AFTER_US),
               radial_gain_uK=gain.tolist(), radial_gain_sem_uK=gain_sem.tolist(), recoil_sum_uK=kicks.tolist(),
               balance_10ms_uK=float(balance[k]), balance_10ms_sem_uK=float(balance_sem[k]),
               photons=float(per @ res["photons"] / per.sum()), beyond=float(per @ res["beyond"] / per.sum() / times[-1]),
               orbits=orbits)
    if times[-1] > AFTER_US:
        w, e = cld.mean(res["window"])
        c = cld.contrast(res["window"], res["n"][k])
        out.update(n_20ms=float(mean[-1]), sem_20ms=float(sem[-1]), lost_20ms=float(1 - kept[-1]), lost_by_20ms=lost(times[-1]),
                   late_us=list(LATE_US), n_late=w, sem_late=e, late_minus_10ms=c["difference"], late_minus_10ms_sem=c["difference_sem"],
                   late_minus_10ms_common=c["common"], late_minus_10ms_common_sem=c["common_sem"])
    if details:
        heaviest = np.nonzero(cld.atom == int(np.argmax(cld.weights)))[0][:SAMPLES]
        here = per * ~np.isnan(res["P0"])
        out.update(samples=[res["n"][:, j].tolist() for j in heaviest], sample_orbit=int(cld.orbit[cld.atom[heaviest[0]]]),
                   photon_histogram=(np.bincount(res["photons"], weights=per, minlength=res["photons"].max() + 1) / per.sum()).tolist(),
                   P0_10ms=cld.mean(res["P0"])[0], internal=(np.einsum("a,abs->bs", here, res["internal"]) / here.sum()).tolist())
    return out


def run_previous(problem, previous, directory, start="default", workers=None):
    """at the optimum of chapter 9, PREVIOUS_COUNT trajectories of the cloud without the radial recoil, the description of chapter 9 made
    explicit, and with it, the model of this chapter, with the same random numbers, followed to 20 ms. The same trajectories without the
    recoil in the radial force of chapter 9 (force "start": the populations of each atom's thermal start, held fixed), whose orbits are those
    of chapter 9 and stay inside the cut, separate the parts of the difference from chapter 9: the quasi-static description alone, between
    chapter 9 and these, and the force of each trajectory's own state with the losses that its orbits bring, between these and the bare
    trajectories. The difference with and without the recoil, after 10 ms and over LATE_US, is the difference of the two means with the
    standard error of the pairs, and, labeled common, the mean difference over the trajectories trapped in both runs (contrast). The
    trajectories draw from the stream of the campaign previous in mode 1. Written to previous.json"""
    from . import optimize as O
    x = _start_x(previous, start)
    cld = Cloud(problem, start, PREVIOUS_COUNT, campaign="previous")
    times = output_times(True)
    k = at_10ms(times)
    with _pool(workers) as pool:
        bare, full, shared = Runner(pool, problem).many([dict(cld=cld, x=x, recoil=False, mode=1, long=True),
                                                         dict(cld=cld, x=x, recoil=True, mode=1, long=True),
                                                         dict(cld=cld, x=x, recoil=False, mode=1, long=True, force="start")])
    c, cl = cld.contrast(full["n"][k], bare["n"][k]), cld.contrast(full["window"], bare["window"])
    full_summary = _summary(cld, full, times)
    O.save(directory, "previous.json", dict(x=x.tolist(), times_us=times.tolist(), trajectories=len(cld), campaign=cld.campaign,
                                            without_recoil=_summary(cld, bare, times), with_recoil=full_summary,
                                            without_recoil_shared_force=_summary(cld, shared, times),
                                            recoil_difference=c["difference"], recoil_difference_sem=c["difference_sem"],
                                            recoil_difference_common=c["common"], recoil_difference_common_sem=c["common_sem"],
                                            recoil_difference_late=cl["difference"], recoil_difference_late_sem=cl["difference_sem"],
                                            recoil_difference_late_common=cl["common"], recoil_difference_late_common_sem=cl["common_sem"],
                                            n_t=full_summary["n_t"], n_10ms=full_summary["n_10ms"]))


def lowest(values):
    """the index of the lowest finite value: a point whose evaluation failed (nan) never wins. With no finite value it raises"""
    v = np.asarray(values, float)
    if not np.isfinite(v).any():
        raise RuntimeError("no point of the search has a finite value")
    return int(np.nanargmin(np.where(np.isfinite(v), v, np.nan)))


def search(runner, problem, x0, cld, directory, name, steps, floor, max_iterations=MAX_ITERATIONS):
    """a compass search on <n> after 10 ms of the trajectories, whose values carry a statistical error: at each iteration the center and the
    2n points x +- step_i e_i are evaluated with the same trajectories of cld, with random numbers new at every iteration. Each point is
    compared with the center by the difference of their two means, each over its own atoms still trapped, with the standard error of the
    pairs (contrast), which the record keeps with the mean difference over the trajectories trapped in both, labeled common. The point of
    lowest <n> replaces the center if its <n> is lower by more than SIGNIFICANCE standard errors of that difference, and otherwise every step
    is halved, until each step is below its floor. The coordinates listed in problem.frozen stay at their values in x0. The record is written
    after every iteration to directory/name, with the fingerprint of the inputs of the search (fingerprint: the problem, x0, the steps and
    floors, the trajectories of cld and the numerical parameters) added to its file name, and the search resumes from the record of the same
    fingerprint only"""
    from . import optimize as O
    free = [i for i in range(len(x0)) if i not in getattr(problem, "frozen", ())]
    times = output_times()
    k = at_10ms(times)
    fp = fingerprint("search", problem_identity(problem), np.asarray(x0, float), np.asarray(steps, float), np.asarray(floor, float),
                     max_iterations, free, cld.fingerprint(), SIGNIFICANCE, times, NODES, STEP_US, OB.LEVELS, FORCE)
    base, ext = os.path.splitext(name)
    name = "%s_%s%s" % (base, fp[:16], ext or ".json")
    if os.path.exists(os.path.join(directory, name)):
        rec = O.load(directory, name)
        if rec.get("fingerprint") != fp:
            raise RuntimeError("the record %s holds another search: it is kept, and the search is not resumed from it" % name)
        x, steps = np.array(rec["x"], float), np.array(rec["steps"], float)
    else:
        rec = dict(x0=list(map(float, x0)), x=list(map(float, x0)), steps=list(map(float, steps)), iterations=[], evaluations=0,
                   seconds=0.0, converged=False, fingerprint=fp, file=name)
        x, steps = np.array(x0, float), np.array(steps, float)
    while len(rec["iterations"]) < max_iterations and not rec["converged"]:
        t0 = time.time()
        it = len(rec["iterations"])
        moves = [(i, sgn) for i in free for sgn in (1, -1)]
        cands = [x] + [problem.clip(x + sgn * steps[i] * np.eye(len(x))[i]) for i, sgn in moves]
        res = runner.many([dict(cld=cld, x=c, mode=100 + it) for c in cands])
        center = cld.estimate(res[0]["n"][k])
        points = []
        for (i, sgn), c, r in zip(moves, cands[1:], res[1:]):
            m, e, f = cld.estimate(r["n"][k])
            q = cld.contrast(r["n"][k], res[0]["n"][k])
            points.append(dict(coordinate=i, sign=sgn, x=list(map(float, c)), n_10ms=m, sem=e, trapped=f, difference=q["difference"],
                               difference_sem=q["difference_sem"], common_difference=q["common"], common_difference_sem=q["common_sem"],
                               trapped_both=q["survival_both"]))
        best = lowest([p["difference"] for p in points])
        moved = bool(points[best]["difference"] < -SIGNIFICANCE * points[best]["difference_sem"])
        rec["iterations"].append(dict(x=list(map(float, x)), n_10ms=center[0], sem=center[1], trapped=center[2], steps=list(map(float, steps)),
                                      points=points, moved=moved))
        if moved:
            x = np.array(points[best]["x"])
        else:
            steps = steps / 2
        rec.update(x=list(map(float, x)), steps=list(map(float, steps)), evaluations=rec["evaluations"] + len(cands),
                   seconds=rec["seconds"] + time.time() - t0, converged=bool(np.all(steps[free] < np.asarray(floor)[free])))
        O.save(directory, name, rec)
    return np.array(rec["x"], float), rec


def run_optimum(problem, previous, directory, start="default", workers=None):
    """the optimum of the trajectories for the start, searched from the optimum of chapter 9 with steps SEARCH_SCALE times those of the
    problem, halved SEARCH_HALVINGS times at most, and COUNT trajectories there, followed to 20 ms: written to optimum.json, in the format of
    core.manifold with <n> after 10 ms and its standard error, and to trajectories.json, with the orbits, single trajectories, the photons,
    the radial energy and the internal populations. The search draws from the stream of the campaign search, and the trajectories at the
    optimum from that of the campaign optimum, in mode 2"""
    from . import manifold as MF, optimize as O, threelevel as T
    t0 = time.time()
    x0 = _start_x(previous, start)
    steps = SEARCH_SCALE * np.array(problem.steps, float)
    name = O.filename("search", start)
    times = output_times(True)
    with _pool(workers) as pool:
        runner = Runner(pool, problem)
        x, rec = search(runner, problem, x0, Cloud(problem, start, SEARCH_COUNT, campaign="search"), directory, name, steps,
                        steps / 2 ** SEARCH_HALVINGS * (1 + 1e-9))
        t0 = time.time()                                # the search records its own time, over every resumption
        cld = Cloud(problem, start, COUNT, campaign="optimum")
        res = runner.run(cld=cld, x=x, mode=2, long=True)
    summary = _summary(cld, res, times, details=True)
    s = problem.settings(x)
    sizes = list(cloud.Site(problem, 0.0).build(s, 2).n)                  # the internal states of each block
    internal = [row[:nb] for row, nb in zip(summary["internal"], sizes)]
    first = MF.start_record(problem, start)
    model = problem.describe_model()
    model["trajectories"] = dict(nodes=NODES, step_us=STEP_US, after_us=AFTER_US, late_us=list(LATE_US), count=len(cld),
                                 search_count=SEARCH_COUNT, significance=SIGNIFICANCE, search_scale=SEARCH_SCALE, halvings=SEARCH_HALVINGS)
    refinement = dict(x=x.tolist(), n_10ms=summary["n_10ms"], sem=summary["sem_10ms"],
                      path=[(it["x"], float(np.log(it["n_10ms"]))) for it in rec["iterations"]], iterations=len(rec["iterations"]),
                      evaluations=rec["evaluations"], converged=rec["converged"], seconds=rec["seconds"] + time.time() - t0)
    late = {key: summary[key] for key in ("n_20ms", "sem_20ms", "lost_20ms", "lost_by_20ms", "late_us", "n_late", "sem_late",
                                          "late_minus_10ms", "late_minus_10ms_sem", "late_minus_10ms_common", "late_minus_10ms_common_sem")}
    O.save(directory, O.filename("optimum", start), dict(
        start=first, model=model, settings=problem.describe(s), coordinates=problem.names, refinement=refinement, search=rec,
        x0=x0.tolist(), n_10ms=summary["n_10ms"], n_10ms_sem=summary["sem_10ms"], lost_10ms=summary["lost_10ms"],
        lost_by_10ms=summary["lost_by_10ms"], P0_10ms=summary["P0_10ms"], omega_z_kHz=T.OMEGA_Z / T.TWO_PI * 1e3, N=OB.LEVELS,
        nbar_start=first["nbar"], **MF.line_constants(problem), times_us=times.tolist(), n_t=summary["n_t"], sem_t=summary["sem_t"],
        internal_10ms=internal, **late))
    O.save(directory, O.filename("trajectories", start), dict(
        start=start, x=x.tolist(), times_us=times.tolist(), trajectories=len(cld), recoil_uK=recoil_uK(problem.line),
        recoil_speed_um_per_us=recoil_speed(problem.line), nodes=NODES, step_us=STEP_US, campaign=cld.campaign, **summary))
    os.remove(os.path.join(directory, rec["file"]))


def _validation_batch(job):
    """one batch of the validation: its index, the values of its trajectories after 10 ms, and its cost"""
    try:
        import resource                                     # absent on Windows, where the peak memory is not recorded
    except ImportError:
        resource = None
    i, args, k = job
    c0, w0 = time.process_time(), time.time()
    sites_for(*args[:5])
    c1 = time.process_time()
    res = _batch(args)
    c2, w2 = time.process_time(), time.time()
    out = dict(n=np.ascontiguousarray(res["n"][k]), photons=res["photons"], cause=res["cause"], lost_us=res["lost_us"])
    info = dict(build_cpu=c1 - c0, follow_cpu=c2 - c1, wall=w2 - w0, count=len(args[7]),
                maxrss_gb=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 2 ** 30 if resource else None)
    return i, out, info


def _save_batch(path, out, info, idx, fingerprint):
    """a batch of the validation written to path at once (through a temporary file), with the indices of its trajectories and the
    fingerprint of its inputs (batch_fingerprint)"""
    tmp = path + ".tmp.npz"
    np.savez(tmp, idx=idx, fingerprint=np.array(fingerprint), **out, **{"info_" + key: np.array(value) for key, value in info.items()})
    os.replace(tmp, path)


def _load_batch(path, idx, fingerprint):
    """a saved batch of the validation, or None if it is absent, holds other trajectories, or was computed from other inputs: its
    fingerprint, written with it, differs from fingerprint or is missing"""
    if not os.path.exists(path):
        return None
    z = np.load(path)
    if not np.array_equal(z["idx"], idx) or "fingerprint" not in z.files or str(z["fingerprint"]) != fingerprint:
        return None
    return ({key: z[key] for key in ("n", "photons", "cause", "lost_us")},
            {key[5:]: z[key].item() for key in z.files if key.startswith("info_")})


def validation_folder(directory, start, count, runs, prints):
    """the folder of the saved batches of a validation of count trajectories with these runs, in directory/validation_parts: named by the
    fingerprint of its batches prints (batch_fingerprint), so that a validation with other inputs takes another folder"""
    signature = fingerprint(start, count, VALIDATION_MODE, VALIDATION_BATCH, list(runs), list(prints))
    name = "%s_count%d_mode%d_batch%d_%s" % (start, count, VALIDATION_MODE, VALIDATION_BATCH, signature[:16])
    return os.path.join(directory, "validation_parts", name), signature


def run_validation(problem, directory, start="default", workers=None, hours=None):
    """at the optimum of the trajectories, <n> after 10 ms of a cloud of VALIDATION_COUNT trajectories of its own (the campaign validation,
    in the run mode VALIDATION_MODE), with the parameters of the chapter (the reference) and with each change of VALIDATION, on the same
    atoms and seeds. Each trajectory draws its random numbers from one generator per purpose (follow, streams), so that a change that alters
    the number of draws of one purpose, such as a shorter step, leaves the others in step and the runs stay correlated. More axial levels
    apply to the start as well, whose levels the same random numbers draw from the larger thermal distribution.

    For each run, <n> after 10 ms with its standard error (Cloud.estimate), the weighted fraction still trapped, as the mean weights the
    atoms, with the plain fraction of the trajectories as trapped_unweighted, and the cost of its trajectories. For each change, its
    comparison with the reference (contrast): the difference of the two means, with the standard error of the pairs, which the test of the
    change uses, and the mean difference over the trajectories trapped in both runs (common) with its standard error; the standard error
    that two independent runs would give; the correlation of the two means, (e_a^2 + e_b^2 - e_d^2) / (2 e_a e_b), which sets the gain of
    the pairing, the same for the common difference, and the plain correlation of the pairs trapped in both. Written to validation.json, with
    the number of atoms of the cloud that the complete groups represent: an atom without any trajectory there leaves every mean undefined.

    The runs are computed in batches of VALIDATION_BATCH trajectories, queued group by group (a group: the same trajectories in every run),
    the groups in a fixed random order. Each batch is saved as soon as it ends, with the fingerprint of its inputs (batch_fingerprint), in a
    folder of validation_parts/ named by the fingerprint of every batch, so that a stopped run loses only the batches in flight and, started
    again with the same inputs, computes only the others, while a run with other inputs takes another folder. A batch is loaded only if its
    fingerprint matches, and a file of the folder that does not match is left in place and stops the run. With hours, no group is started
    after that many hours, and the runs are joined over the complete groups. The batches are joined in the order of the trajectories, so
    that the result does not depend on the order in which they ended. The saved batches are kept: they hold the values of every trajectory
    after 10 ms, from which every statistic of the file can be computed again"""
    from multiprocessing import Pool
    from . import manifold as MF, optimize as O
    x = np.array(O.load(directory, O.filename("optimum", start))["refinement"]["x"], float)
    workers = workers or MF.WORKERS
    cld = Cloud(problem, start, VALIDATION_COUNT, campaign="validation")
    more = {}

    def own(change):                                     # more axial levels apply to the start too, drawn with the same numbers
        if "levels" not in change:
            return cld
        if change["levels"] not in more:
            more[change["levels"]] = Cloud(problem, start, VALIDATION_COUNT, change["levels"], campaign="validation")
        return more[change["levels"]]
    idx = np.arange(len(cld))
    k = at_10ms(output_times())
    runs = [("reference", {})] + [(key, change) for key, _, change in VALIDATION]
    jobs, owner, group, names, ids, prints = [], [], [], [], [], []
    runner = Runner(None, problem)
    for r, (key, change) in enumerate(runs):
        batches = runner.jobs(own(change), x, idx, True, True, VALIDATION_MODE, change.get("nodes", NODES), change.get("levels", OB.LEVELS),
                              change.get("step_us", STEP_US), False, FORCE, streams=True, batch=VALIDATION_BATCH)
        for b, job in enumerate(batches):
            jobs.append(job)
            owner.append(r)
            group.append(b)
            names.append("%s_%04d.npz" % (key, b))
            ids.append(idx[b * VALIDATION_BATCH:(b + 1) * VALIDATION_BATCH])
            prints.append(batch_fingerprint(job, key, change, k, ids[-1]))
    parts, signature = validation_folder(directory, start, len(idx), [run for run, _ in runs], prints)
    os.makedirs(parts, exist_ok=True)
    paths = [os.path.join(parts, name) for name in names]
    groups = max(group) + 1
    rank = np.argsort(np.random.default_rng(VALIDATION_MODE).permutation(groups))     # the place of each group in the queue
    done = {}
    for i in range(len(jobs)):
        part = _load_batch(paths[i], ids[i], prints[i])
        if part is not None:
            done[i] = part
        elif os.path.exists(paths[i]):
            raise RuntimeError("%s holds a batch of other inputs: it is kept, and the validation stops" % paths[i])
    todo = sorted((i for i in range(len(jobs)) if i not in done), key=lambda i: (rank[group[i]], owner[i]))
    print("validation: %d runs, %d batches in %d groups, %d found in %s, %d to compute on %d processes"
          % (len(runs), len(jobs), groups, len(done), parts, len(todo), workers), flush=True)
    t0 = time.time()
    started = set()

    def queue():
        for i in todo:
            if hours and group[i] not in started and time.time() - t0 > hours * 3600:
                print("deadline of %g h: no further group started" % hours, flush=True)
                return
            started.add(group[i])
            yield i, jobs[i], k
    if todo:
        with Pool(workers) as pool:
            for m, (i, out, info) in enumerate(pool.imap_unordered(_validation_batch, queue(), chunksize=1)):
                _save_batch(paths[i], out, info, ids[i], prints[i])
                done[i] = (out, info)
                print("validation batch %d of %d (%s, group %d): %.0f s, %.1f h elapsed" % (m + 1, len(todo), runs[owner[i]][0], group[i],
                                                                                         info["wall"], (time.time() - t0) / 3600), flush=True)
    complete = set(b for b in range(groups) if all(i in done for i in range(len(jobs)) if group[i] == b))
    used = np.concatenate([ids[i] for i in range(len(jobs)) if owner[i] == 0 and group[i] in complete])
    result = {}
    for r, (key, _) in enumerate(runs):
        mine = [i for i in range(len(jobs)) if owner[i] == r and group[i] in complete]
        n = np.concatenate([done[i][0]["n"] for i in mine])
        infos = [done[i][1] for i in mine]
        count = sum(f["count"] for f in infos)
        cost = dict(trajectories=count, cpu_per_trajectory_s=sum(f["follow_cpu"] for f in infos) / count,
                    wall_per_trajectory_s=sum(f["wall"] for f in infos) / count, builds=int(sum(f["build_cpu"] > 1.0 for f in infos)),
                    build_cpu_s=sum(f["build_cpu"] for f in infos), max_process_gb=max(f["maxrss_gb"] for f in infos))
        result[key] = (n, cost)
    ref, cost = result["reference"]
    m0, e0, f0 = cld.estimate(ref, used)
    represented = int(np.count_nonzero(np.bincount(cld.atom[used], minlength=len(cld.weights))))
    out = dict(x=x.tolist(), start=start, campaign=cld.campaign, mode=VALIDATION_MODE, workers=workers, seconds=time.time() - t0,
               streams=list(STREAMS), cloud=len(cld), batch=VALIDATION_BATCH, groups=groups, complete_groups=len(complete),
               deadline_hours=hours, fingerprint=signature, atoms=len(cld.weights), atoms_represented=represented,
               trajectories=int(len(used)), significance=SIGNIFICANCE,
               reference=dict(n_10ms=m0, sem=e0, trapped=f0, trapped_unweighted=float(np.mean(~np.isnan(ref))), cost=cost))
    for key, what, _ in VALIDATION:
        n, cost = result[key]
        m, e, f = cld.estimate(n, used)
        c = cld.contrast(n, ref, used)
        d, de = c["difference"], c["difference_sem"]
        both = ~np.isnan(n) & ~np.isnan(ref)
        ea, eb = cld.mean(np.where(both, ref, np.nan), used)[1], cld.mean(np.where(both, n, np.nan), used)[1]
        out[key] = dict(what=what, n_10ms=m, sem=e, difference=d, difference_sem=de, difference_relative=d / m0,
                        difference_relative_sem=de / m0, within=bool(abs(d) <= SIGNIFICANCE * de), common_difference=c["common"],
                        common_difference_sem=c["common_sem"], unpaired_sem=float(np.hypot(e0, e)), pairs=int(both.sum()),
                        trapped_both=c["survival_both"], correlation=float((e0 ** 2 + e ** 2 - de ** 2) / (2 * e0 * e)),
                        common_correlation=float((ea ** 2 + eb ** 2 - c["common_sem"] ** 2) / (2 * ea * eb)),
                        correlation_pearson=float(np.corrcoef(ref[both], n[both])[0, 1]), trapped=f,
                        trapped_unweighted=float(np.mean(~np.isnan(n))), cost=cost)
    O.save(directory, O.filename("validation", start), out)


def run_map(problem, directory, previous, workers=None):
    """<n> after 10 ms over the detuning and the probe ratio, on the grid of the map of chapter 9 (in the results folder previous) moved with
    the optimum, with the other coordinates held at the optimum: the mean of MAP_COUNT trajectories at each point, and the quasi-static
    description of chapter 9 at the same settings, taken from the map of chapter 9 when the two optima coincide and computed otherwise;
    written to map.json"""
    from . import manifold as MF, optimize as O
    opt, qs, q9 = O.load(directory, "optimum.json"), O.load(previous, "map.json"), O.load(previous, "optimum.json")
    x, x9 = np.array(opt["refinement"]["x"]), np.array(q9["refinement"]["x"])
    D = opt["settings"]["Delta_MHz"] / q9["settings"]["Delta_MHz"] * np.array(qs["detunings"])
    R = opt["settings"]["ratio"] / q9["settings"]["ratio"] * np.array(qs["ratios"])
    cld = Cloud(problem, "default", MAP_COUNT, campaign="map")
    k = at_10ms(output_times())
    same = bool(np.array_equal(x, x9))
    runs, where, ys = [], [], []
    for i, d in enumerate(D):
        for j, r in enumerate(R):
            y = x.copy()
            y[0], y[1] = np.log10(d), np.log10(r)
            runs.append(dict(cld=cld, x=y, mode=200))
            where.append((i, j))
            ys.append(y)
    with _pool(workers) as pool:
        res = Runner(pool, problem).many(runs)
        if same:                                                             # the points of the map of chapter 9, in the same order
            assert all(np.isclose(p["Delta_MHz"], D[i]) and np.isclose(p["ratio"], R[j]) for p, (i, j) in zip(qs["points"], where))
            quasi = [p["n_10ms"] for p in qs["points"]]
        else:
            quasi = [v for _, _, v in pool.map(MF._map_point, [(problem, y, i, j, "10ms") for y, (i, j) in zip(ys, where)], chunksize=1)]
    points = []
    for (i, j), r, v in zip(where, res, quasi):
        m, e = cld.mean(r["n"][k])
        points.append(dict(Delta_MHz=float(D[i]), ratio=float(R[j]), n_10ms=m, sem=e, n_10ms_qs=v))
    O.save(directory, "map.json", dict(detunings=D.tolist(), ratios=R.tolist(), points=points, count=len(cld),
                                       quasi_static="the map of chapter 9" if same else "computed at these settings"))


def run_evaluate(problem, directory, source, chapter=8, start="default", workers=None, count=EVALUATION_COUNT, control=CONTROL_COUNT,
                 pool=None, files=()):
    """the cloud at the settings of the optimum of chapter chapter (results folder source), without a search, from the start and with the
    atoms of chapter 9: count trajectories to 10 ms in the force of each trajectory's axial state, and a stratified subset of about control
    of them (all of them with control None), with the same random numbers, in the force of chapter 9 shared by the trajectories of an atom;
    <n>(t) with its standard error, the survival and the losses, the internal populations after 10 ms, the difference of the two forces after
    10 ms (contrast), and the time each run took; the trajectories draw from the stream of the campaign evaluation, in mode 4. Written to
    directory/evaluation.json"""
    import contextlib
    from . import optimize as O
    x, record = OB.evaluation_settings(problem, source, chapter)
    cld = Cloud(problem, start, count, campaign="evaluation")
    sub = np.arange(len(cld)) if control is None else cld.subset(control)
    times = output_times()
    k = at_10ms(times)
    with (_pool(workers) if pool is None else contextlib.nullcontext(pool)) as p:
        runner = Runner(p, problem)
        t0 = time.time()
        state = runner.run(cld=cld, x=x, mode=4)
        t1 = time.time()
        shared = runner.run(cld=cld, x=x, idx=sub, mode=4, force="start")
        t2 = time.time()
    summary = _summary(cld, state, times, details=True)
    take = np.bincount(cld.atom[sub], minlength=len(cld.weights))
    n_shared, sem_shared, kept_shared = stratified(shared["n"], cld.atom[sub], cld.weights, take)
    c = cld.contrast(shared["n"][k], state["n"][k][sub], sub)
    out = OB.evaluation_record(problem, x, record, start, files)
    model = problem.describe_model()
    model["trajectories"] = dict(nodes=NODES, step_us=STEP_US, force=FORCE, count=len(cld))
    out.update(chapter=10, model=model, trajectories=len(cld), times_us=times.tolist(), n_t=summary["n_t"], sem_t=summary["sem_t"],
               survival_t=summary["kept_t"], n_10ms=summary["n_10ms"], n_10ms_uncertainty=summary["sem_10ms"],
               uncertainty="the standard error of the mean over the atoms still trapped, the fluctuation of their number included",
               survival_10ms=1 - summary["lost_10ms"],
               lost_by_10ms=summary["lost_by_10ms"], P0_10ms=summary["P0_10ms"], internal_10ms=summary["internal"],
               photons=summary["photons"], balance_10ms_uK=summary["balance_10ms_uK"], balance_10ms_sem_uK=summary["balance_10ms_sem_uK"],
               shared_force=dict(force="start", trajectories=int(len(sub)), n_t=n_shared.tolist(), sem_t=sem_shared.tolist(),
                                 survival_t=kept_shared.tolist(), n_10ms=float(n_shared[k]), sem_10ms=float(sem_shared[k]),
                                 survival_10ms=float(kept_shared[k]), difference_10ms=c["difference"],
                                 difference_10ms_sem=c["difference_sem"], difference_10ms_common=c["common"],
                                 difference_10ms_common_sem=c["common_sem"],
                                 difference="<n> after 10 ms in the shared force less that in the force of each axial state, each over the "
                                            "atoms still trapped in its own run, on the same trajectories, with the standard error of the "
                                            "pairs; common: the mean difference over the trajectories trapped in both"),
               seconds=dict(state=t1 - t0, shared=t2 - t1))
    O.save(directory, "evaluation.json", out)
    return out
