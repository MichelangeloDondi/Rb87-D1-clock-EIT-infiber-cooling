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
atoms in proportion to their weights, and <n> of the cloud at a time is the weighted mean over the atoms still trapped, with the standard
error of a stratified mean; <n> after 10 ms is this mean at AFTER_US. The <n> of one trajectory is near zero most of the time and near one
for a while after a heating jump, so that the standard deviation of the trajectories is several times their mean, and the standard error
falls only as the inverse square root of their number. The clouds at the optimum of chapter 9 and at the optimum of this chapter are followed
to 20 ms, and give also the mean of each trajectory over LATE_US, the last 5 ms. The random numbers of a trajectory depend only on its index
and on the run, so that the same atom with and without the radial recoil, or at the neighboring settings of one iteration of the search,
draws the same numbers.

The stages of chapter 10, each written to its own file: the atoms at rest against the master equation (run_fixed, fixed.json); the cloud at
the optimum of chapter 9, without and with the radial recoil, against the quasi-static description of chapter 9 (run_previous,
previous.json); the search for the optimum of the trajectories and the trajectories there (run_optimum, optimum.json in the format of
core.manifold, and trajectories.json); the numerical parameters (run_validation, validation.json); <n> after 10 ms over the detuning and
the probe ratio (run_map, map.json); and the cloud at the settings of another chapter's optimum, without a search, with the force of each
trajectory's axial state and, for a stratified subset of the trajectories with the same random numbers, the shared force of chapter 9
(run_evaluate, evaluation.json).
"""
import os
import time
import numpy as np
from scipy.optimize import brentq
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
VALIDATION_COUNT = 30000        # trajectories of each run of the validation
EVALUATION_COUNT = COUNT        # trajectories of the evaluation at given settings, followed to 10 ms
CONTROL_COUNT = SEARCH_COUNT    # of these, a stratified subset followed also in the shared force of chapter 9, with the same random numbers
FORCE = "state"                 # the radial force of Eq. (2) of core.orbits with each trajectory's axial state


def recoil_speed():
    """the speed h / (m lambda) of the recoil of one 795 nm photon, in um/us"""
    return C.H / (C.MASS * C.D1["wavelength_nm"] * 1e-9)


def recoil_uK():
    """the recoil energy of one 795 nm photon, m v_R^2 / 2, in uK"""
    return 0.5 * OB.KIN * recoil_speed() ** 2


class Sites:
    """the generators of the sites at the radii of the nodes for the settings s, embedded in the axial levels of the axis, the deepest site:
    for each node and block, the propagator over one step, the eigendecomposition of the effective Hamiltonian, the diagonal of the decay
    operator, and the jump channels with their recoil kernels. Every jump term of core.d1 carries one internal sublevel into one, so that a
    channel is its source sublevel, its target block and sublevel, its amplitude and its kernel. For the radial force of Eq. (2) of
    core.orbits, each node also holds the depth operator of its site between the kept levels (embedded, S) and their absolute energies (uK,
    zero point included, E_abs)"""

    def __init__(self, problem, s, nodes=NODES, levels=OB.LEVELS, step_us=STEP_US, emission=None):
        self.r_cut, self.r_wall = OB.cut_radius_um(), wall_radius_um()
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
                                   Ms=np.ascontiguousarray(Ms.reshape(-1, Nj)), shape=Ms.shape[:3], S=S, E_abs=E_abs))
        cloud._lattice.cache_clear()
        self.levels_of = np.array([nd["N"] for nd in self.nodes])
        self.D = max(self.n) * self.N
        self.u = np.polynomial.legendre.leggauss(self.nodes[0]["w"].shape[1])[0]
        self.level = np.tile(np.arange(self.N), max(self.n)).astype(float)
        self.pairs = np.array([np.hstack([a["S"], b["S"]]) for a, b in zip(self.nodes[:-1], self.nodes[1:])])   # (S_j, S_j+1) of each interval

    def depth(self, psi, block, r, alive):
        """<psi|S|psi> / <psi|psi> of the axial states psi (rows, embedded, in the blocks block) at the distances r from the axis, linear in r
        between the two nodes that bracket it, summed over the internal components of each state; zero for the atoms not alive"""
        N, blocks = self.N, len(self.n)
        x = np.clip(np.asarray(r) / self.dr, 0.0, len(self.radii) - 1 - 1e-9)
        j = x.astype(int)
        f = x - j
        out = np.zeros(len(psi))
        keys = j * blocks + block
        active = np.nonzero(alive)[0]
        order = active[np.argsort(keys[active], kind="stable")]
        for grp in np.split(order, np.flatnonzero(np.diff(keys[order])) + 1):
            if len(grp):
                jj, b = divmod(int(keys[grp[0]]), blocks)
                P = psi[grp, :self.n[b] * N].reshape(-1, N)
                X = P @ self.pairs[jj]                                       # S psi at both nodes, S being real and symmetric
                s0 = (P.conj() * X[:, :N]).real.sum(axis=1).reshape(len(grp), -1).sum(axis=1)
                s1 = (P.conj() * X[:, N:]).real.sum(axis=1).reshape(len(grp), -1).sum(axis=1)
                norm = (np.abs(P) ** 2).sum(axis=1).reshape(len(grp), -1).sum(axis=1)
                out[grp] = ((1 - f[grp]) * s0 + f[grp] * s1) / norm
        return out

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
        return t, new / np.linalg.norm(new), float(self.u[k])

    def within(self, j, b, psi, left, threshold, rng):
        """the evolution of the state psi (unnormalized, embedded, block b) at the node j over the time left, with the jumps that it makes:
        (state, block, threshold of the norm, cosines of the photons emitted), with the state None after a loss. The norm decreases
        monotonically, and the time of a jump is found by Brent's method"""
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
            res = self.jump(j, b, at(tau), rng)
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


def follow(sites, pos, vel, levels, times_us, seeds, moving=True, recoil=True, window_us=None, force=FORCE, populations=None):
    """the trajectories of atoms starting in |1,-1> on the axial levels levels at the positions pos and velocities vel (M x 2, um and um/us),
    each drawing its random numbers from its own seed; atoms not moving keep their starting radius. The radial force is that of Eq. (2) of
    core.orbits with each trajectory's axial state (force "state"), with the populations of each trajectory's thermal start (force "start",
    populations M x levels), or that of V alone (None). Returns a dict of: n, <n> at times_us (nan once the atom is lost); window, the mean
    <n> of each atom over window_us (nan if it is lost before the end of the window, or if no window is given); E, the radial energy gained
    since the start, kinetic energy and V(r), at times_us (uK); K, the sum of the recoil energies E_R (1 - u^2) of the photons emitted until
    times_us (uK); W, the work of the axial part of the force since the start (uK); B, E less K and W for an atom still trapped, and for an
    atom lost the same at its loss; R, the distance from the axis at times_us (um); beyond, the number of steps spent beyond the cut;
    lost_us and cause, the time at which each atom was lost (inf if it was not) and how: 1 on the wall of the core, 2 on entering a site
    that binds fewer levels than it occupies, 3 by a recoil above the bound levels of its site; and at AFTER_US, or at the last of times_us
    if it comes first, photons, the number of photons emitted until then, P0, the population of the axial ground level, and internal, the
    population of every internal state of every block (atoms x blocks x states)"""
    N, D, dt = sites.N, sites.D, sites.step
    M = len(levels)
    rngs = [np.random.default_rng(sd) for sd in seeds]
    b0, i0 = sites.where[("ground", (1, -1))]
    psi = np.zeros((M, D), complex)
    psi[np.arange(M), i0 * N + np.asarray(levels)] = 1.0
    new = np.zeros_like(psi)
    block = np.full(M, b0)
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
    threshold = np.array([g.random() for g in rngs])
    photons, beyond = np.zeros(M, int), np.zeros(M, int)
    kick, work, E_R = np.zeros(M), np.zeros(M), recoil_uK()
    lost_us, cause = np.full(M, np.inf), np.zeros(M, int)
    steps = np.rint(np.asarray(times_us, float) / dt).astype(int)
    record = {int(k): i for i, k in enumerate(steps)}
    first, last = (int(np.rint(window_us[0] / dt)), int(np.rint(window_us[1] / dt))) if window_us is not None else (0, 0)
    end = int(max(steps.max(), last))
    snap = min(int(np.rint(AFTER_US / dt)), end)                     # at AFTER_US, or at the end of a shorter run
    wsum = np.zeros(M)
    n_out, E_out, K_out, W_out, B_out, R_out = (np.full((len(steps), M), np.nan) for _ in range(6))
    V = OB._POTENTIAL[0]
    E0 = V(radius(pos)) + 0.5 * OB.KIN * np.sum(vel ** 2, axis=1)
    gained = lambda rows: V(radius(pos[rows])) + 0.5 * OB.KIN * np.sum(vel[rows] ** 2, axis=1) - E0[rows]
    frozen = np.full(M, np.nan)                # an atom lost: its radial energy gained less its recoil energies and the work, at the loss
    blocks = len(sites.n)
    occupation = lambda rows: (np.abs(psi[rows]) ** 2 @ sites.level) / np.sum(np.abs(psi[rows]) ** 2, axis=1)

    def snapshot():
        """the number of photons emitted, the population of the axial ground level and the internal populations of every atom now"""
        p = np.abs(psi) ** 2
        total = np.where(alive, p.sum(axis=1), 1.0)
        internal = np.zeros((M, blocks, max(sites.n)))
        internal[np.arange(M), block] = p.reshape(M, max(sites.n), N).sum(axis=2) / total[:, None]
        internal[~alive] = 0.0
        return photons.copy(), np.where(alive, p.reshape(M, max(sites.n), N)[:, :, 0].sum(axis=1) / total, np.nan), internal

    for i in range(end):
        if moving:                                                           # velocity Verlet: the first half of the kick, and the drift
            vel += 0.5 * dt * acc
            mid = pos + 0.5 * dt * vel
            before, push = pos.copy(), axial_force(pos, s_now)
            pos += dt * vel
            r = radius(mid)
        else:
            r = r_rest
        hit = np.nonzero(alive & (r >= sites.r_wall))[0]                  # an atom that reaches the wall of the core is lost on it
        if len(hit):
            alive[hit], lost_us[hit], cause[hit] = False, (i + 0.5) * dt, 1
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
                if rngs[k].random() < high[q] / tot:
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
            state, block[k], threshold[k], emitted = sites.within(int(node[k]), int(block[k]), psi[k], dt, threshold[k], rngs[k])
            photons[k] += len(emitted)
            for u in emitted:                                                # the transverse recoil, opposite to the emitted photon
                a = 2 * np.pi * rngs[k].random()
                if moving and recoil:
                    vel[k] += recoil_speed() * np.sqrt(max(1 - u * u, 0.0)) * np.array([np.cos(a), np.sin(a)])
                    kick[k] += E_R * (1 - u * u)
            if state is None:
                frozen[k] = gained([k])[0] - kick[k] - work[k]
                alive[k], lost_us[k], cause[k] = False, (i + 1) * dt, 3
                new[k] = 0.0
            else:
                new[k] = state
        psi, new = new, psi
        psi[~alive] = 0.0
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
        if i + 1 == snap:
            photons_after, P0, internal = snapshot()
    window = np.where(alive, wsum / max(last - first, 1), np.nan) if window_us is not None else np.full(M, np.nan)
    return dict(n=n_out, window=window, photons=photons_after, E=E_out, K=K_out, W=W_out, B=B_out, R=R_out, beyond=beyond, lost_us=lost_us,
                cause=cause, P0=P0, internal=internal)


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


def stratified(n, atom, weights, counts):
    """the mean of n over the trajectories (a row per time, a column per trajectory, nan once lost), each atom weighted by its weight times
    the fraction of its trajectories still there: the mean, the standard error of this stratified mean, and the fraction still there"""
    n = np.atleast_2d(n)
    A = len(weights)
    kept = ~np.isnan(n)
    x = np.where(kept, n, 0.0)
    k = np.array([np.bincount(atom, row, A) for row in kept.astype(float)])
    s1 = np.array([np.bincount(atom, row, A) for row in x])
    s2 = np.array([np.bincount(atom, row, A) for row in x * x])
    W = np.asarray(weights)[None, :] * k / np.asarray(counts)[None, :]
    m = s1 / np.maximum(k, 1)
    var = np.where(k > 1, np.maximum(s2 - k * m * m, 0.0) / np.maximum(k - 1, 1), 0.0)     # rounding can make it slightly negative
    total = W.sum(axis=1)
    return (W * m).sum(axis=1) / total, np.sqrt((W * W * var / np.maximum(k, 1)).sum(axis=1)) / total, total / np.sum(weights)


def thermal_levels(problem, r_um, T_uK, levels=OB.LEVELS):
    """the thermal distribution at T_uK over the kept axial levels of the site at the radius r_um, at most levels of them"""
    site = cloud.Site(problem, r_um)
    P = MO.thermal(site.motion, min(levels, site.N), T_uK)
    return P / P.sum()


class Cloud:
    """the atoms of the cloud of chapter 9 for a start, with count trajectories shared among them in proportion to their weights: the orbit,
    weight and number of trajectories of each atom, and the atom, position, velocity and axial level at t = 0 of each trajectory. The axial
    level is drawn from the axial start of the atom (core.orbits.start_levels, the thermal distribution over the kept levels, at most levels
    of them, of the site at its starting radius), which populations holds for the force of chapter 9; the same random numbers draw the level
    for any number of levels"""

    def __init__(self, problem, start, count, levels=OB.LEVELS):
        self.start = start
        self.orbits, rows = atoms(start)
        self.orbit = np.array([i for i, _, _, _ in rows])
        self.weights = np.array([w for _, w, _, _ in rows])
        self.counts = allocate(self.weights, count)
        self.atom = np.repeat(np.arange(len(rows)), self.counts)
        self.pos = np.array([rows[a][2] for a in self.atom], float)
        self.vel = np.array([rows[a][3] for a in self.atom], float)
        index = list(par.STARTS).index(start)
        self.populations = OB.start_levels(start, levels).reshape(len(rows), levels)
        self.levels = np.concatenate([np.random.default_rng((7, index, a)).choice(levels, size=m, p=P / P.sum())
                                      for a, (P, m) in enumerate(zip(self.populations, self.counts))])

    def __len__(self):
        return len(self.atom)

    def mean(self, values, idx=None):
        """the stratified mean and standard error of values (one per trajectory of idx, or of all)"""
        idx = np.arange(len(self)) if idx is None else idx
        take = np.bincount(self.atom[idx], minlength=len(self.weights))
        m, e, _ = stratified(values, self.atom[idx], self.weights, np.maximum(take, 1))
        return float(m[0]), float(e[0])

    def subset(self, size):
        """the indices of a stratified subset of about size trajectories: the first ones of each atom, in proportion to its count, at least
        two"""
        first = np.concatenate([[0], np.cumsum(self.counts)[:-1]])
        take = np.minimum(self.counts, np.maximum(2, np.rint(self.counts * size / self.counts.sum()).astype(int)))
        return np.concatenate([f + np.arange(t) for f, t in zip(first, take)])


class Fixed:
    """count trajectories of one atom at rest at the radius r_um, with axial levels drawn from the thermal distribution of its site"""

    def __init__(self, problem, start, r_um, count, seed):
        self.start, self.r_um = start, float(r_um)
        self.pos, self.vel = np.tile((r_um, 0.0), (count, 1)), np.zeros((count, 2))
        P = thermal_levels(problem, r_um, par.STARTS[start][1])
        self.levels = np.random.default_rng(seed).choice(len(P), size=count, p=P)

    def __len__(self):
        return len(self.levels)


def seeds(start, indices, mode):
    """the seeds of the trajectories of the start with these indices in the run mode: shared by every run of the same atoms in one mode"""
    return [(mode, list(par.STARTS).index(start), int(i)) for i in indices]


_SITES = {}


def sites_for(problem, x, nodes=NODES, levels=OB.LEVELS, step_us=STEP_US):
    """the Sites of the settings x, kept for the last settings used in this process"""
    key = (tuple(np.round(np.asarray(x, float), 12)), nodes, levels, step_us)
    if key not in _SITES:
        _SITES.clear()
        _SITES[key] = Sites(problem, problem.settings(np.asarray(x)), nodes, levels, step_us)
    return _SITES[key]


def _batch(args):
    problem, x, nodes, levels, step_us, pos, vel, lev, times, sds, moving, recoil, window_us, force, populations = args
    return follow(sites_for(problem, x, nodes, levels, step_us), pos, vel, lev, times, sds, moving, recoil, window_us, force, populations)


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
    process builds few Sites. The results do not depend on this order"""

    def __init__(self, pool, problem):
        self.pool, self.problem = pool, problem
        self.workers = max(1, int(getattr(pool, "_processes", 1)))

    def jobs(self, cld, x, idx, moving, recoil, mode, nodes, levels, step_us, long, force=FORCE):
        """the batches of the trajectories idx of cld (a Cloud or a Fixed) at the settings x, recorded at output_times(long), and with
        long over the window LATE_US, in the radial force force (with "start", the thermal start of each trajectory's atom)"""
        out = []
        for a in range(0, len(idx), BATCH):
            c = idx[a:a + BATCH]
            populations = cld.populations[cld.atom[c]] if force == "start" else None
            out.append((self.problem, np.asarray(x, float), nodes, levels, step_us, cld.pos[c], cld.vel[c], cld.levels[c], output_times(long),
                        seeds(cld.start, c, mode), moving, recoil, LATE_US if long else None, force, populations))
        return out

    def many(self, runs):
        """several runs, each a dict of the arguments of jobs (with idx an array of trajectory indices or None for all); the results of each
        run joined over its batches"""
        specs = []
        for spec in runs:
            spec = dict(dict(moving=True, recoil=True, mode=1, nodes=NODES, levels=OB.LEVELS, step_us=STEP_US, long=False, force=FORCE), **spec)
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
    atoms_at_rest = [Fixed(problem, start, float(radii[int(np.rint(f * (NODES - 1)))]), FIXED_COUNT, (5, k))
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


def _summary(cld, res, times, details=False):
    """the cloud of the trajectories res: <n> against time with its standard error and the fraction still trapped; <n> after 10 ms with its
    standard error, the same for each orbit, and the fractions of the atoms lost by then on the wall of the core (wall), on entering a site
    that binds fewer levels (spill) and by a recoil above the bound levels of the site (recoil); the mean number of photons in 10 ms, the
    radial energy gained since the start against time with its standard error, the mean sum of the recoil energies of the photons emitted,
    the mean over every trajectory, each up to its loss, of the radial energy gained less these recoil energies and the work of the axial
    force after 10 ms, and the fraction of the time spent beyond the cut. For a cloud followed to 20 ms, also <n> at 20 ms and the mean over
    LATE_US, each with its standard error, the mean over LATE_US less <n> after 10 ms, and the fractions lost by 20 ms. With details, also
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
        orbits.append(dict(E_uK=o["E_uK"], L=o["L"], r_max_um=o["r_max_um"], weight=o["weight"], n_10ms=float(m[0]), sem=float(s[0]),
                           count=int(len(sel))))
    lost = lambda t: {name: float(per @ ((res["cause"] == c) & (res["lost_us"] <= t)) / per.sum())
                      for c, name in ((1, "wall"), (2, "spill"), (3, "recoil"))}
    out = dict(n_t=mean.tolist(), sem_t=sem.tolist(), kept_t=kept.tolist(), n_10ms=float(mean[k]), sem_10ms=float(sem[k]),
               lost_10ms=float(1 - kept[k]), lost_by_10ms=lost(AFTER_US),
               radial_gain_uK=gain.tolist(), radial_gain_sem_uK=gain_sem.tolist(), recoil_sum_uK=kicks.tolist(),
               balance_10ms_uK=float(balance[k]), balance_10ms_sem_uK=float(balance_sem[k]),
               photons=float(per @ res["photons"] / per.sum()), beyond=float(per @ res["beyond"] / per.sum() * STEP_US / times[-1]),
               orbits=orbits)
    if times[-1] > AFTER_US:
        w, e = cld.mean(res["window"])
        d, de = cld.mean(res["window"] - res["n"][k])
        out.update(n_20ms=float(mean[-1]), sem_20ms=float(sem[-1]), lost_20ms=float(1 - kept[-1]), lost_by_20ms=lost(times[-1]),
                   late_us=list(LATE_US), n_late=w, sem_late=e, late_minus_10ms=d, late_minus_10ms_sem=de)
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
    trajectories. Written to previous.json"""
    from . import optimize as O
    x = _start_x(previous, start)
    cld = Cloud(problem, start, PREVIOUS_COUNT)
    times = output_times(True)
    k = at_10ms(times)
    with _pool(workers) as pool:
        bare, full, shared = Runner(pool, problem).many([dict(cld=cld, x=x, recoil=False, mode=1, long=True),
                                                         dict(cld=cld, x=x, recoil=True, mode=1, long=True),
                                                         dict(cld=cld, x=x, recoil=False, mode=1, long=True, force="start")])
    d, e = cld.mean(full["n"][k] - bare["n"][k])
    dl, el = cld.mean(full["window"] - bare["window"])
    full_summary = _summary(cld, full, times)
    O.save(directory, "previous.json", dict(x=x.tolist(), times_us=times.tolist(), trajectories=len(cld),
                                            without_recoil=_summary(cld, bare, times), with_recoil=full_summary,
                                            without_recoil_shared_force=_summary(cld, shared, times),
                                            recoil_difference=d, recoil_difference_sem=e, recoil_difference_late=dl,
                                            recoil_difference_late_sem=el, n_t=full_summary["n_t"], n_10ms=full_summary["n_10ms"]))


def search(runner, problem, x0, cld, directory, name, steps, floor, max_iterations=MAX_ITERATIONS):
    """a compass search on <n> after 10 ms of the trajectories, whose values carry a statistical error: at each iteration the center and the
    2n points x +- step_i e_i are evaluated with the same trajectories of cld, with random numbers new at every iteration; the best point
    replaces the center if its <n> is lower by more than SIGNIFICANCE standard errors of the paired difference, and otherwise every step is
    halved, until each step is below its floor. The record is written to directory/name after every iteration and the search resumes from
    it. The coordinates listed in problem.frozen stay at their values in x0"""
    from . import optimize as O
    free = [i for i in range(len(x0)) if i not in getattr(problem, "frozen", ())]
    k = at_10ms(output_times())
    if os.path.exists(os.path.join(directory, name)):
        rec = O.load(directory, name)
        x, steps = np.array(rec["x"], float), np.array(rec["steps"], float)
    else:
        rec = dict(x0=list(map(float, x0)), x=list(map(float, x0)), steps=list(map(float, steps)), iterations=[], evaluations=0,
                   seconds=0.0, converged=False)
        x, steps = np.array(x0, float), np.array(steps, float)
    while len(rec["iterations"]) < max_iterations and not rec["converged"]:
        t0 = time.time()
        it = len(rec["iterations"])
        moves = [(i, sgn) for i in free for sgn in (1, -1)]
        cands = [x] + [problem.clip(x + sgn * steps[i] * np.eye(len(x))[i]) for i, sgn in moves]
        res = runner.many([dict(cld=cld, x=c, mode=100 + it) for c in cands])
        center = cld.mean(res[0]["n"][k])
        points = []
        for (i, sgn), c, r in zip(moves, cands[1:], res[1:]):
            m, e = cld.mean(r["n"][k])
            d, de = cld.mean(r["n"][k] - res[0]["n"][k])
            points.append(dict(coordinate=i, sign=sgn, x=list(map(float, c)), n_10ms=m, sem=e, difference=d, difference_sem=de))
        best = int(np.argmin([p["difference"] for p in points]))
        moved = bool(points[best]["difference"] < -SIGNIFICANCE * points[best]["difference_sem"])
        rec["iterations"].append(dict(x=list(map(float, x)), n_10ms=center[0], sem=center[1], steps=list(map(float, steps)), points=points,
                                      moved=moved))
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
    the radial energy and the internal populations"""
    from . import manifold as MF, optimize as O, threelevel as T
    t0 = time.time()
    x0 = _start_x(previous, start)
    steps = SEARCH_SCALE * np.array(problem.steps, float)
    name = O.filename("search", start)
    times = output_times(True)
    with _pool(workers) as pool:
        runner = Runner(pool, problem)
        x, rec = search(runner, problem, x0, Cloud(problem, start, SEARCH_COUNT), directory, name, steps,
                        steps / 2 ** SEARCH_HALVINGS * (1 + 1e-9))
        cld = Cloud(problem, start, COUNT)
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
                                          "late_minus_10ms", "late_minus_10ms_sem")}
    O.save(directory, O.filename("optimum", start), dict(
        start=first, model=model, settings=problem.describe(s), coordinates=problem.names, refinement=refinement, search=rec,
        x0=x0.tolist(), n_10ms=summary["n_10ms"], n_10ms_sem=summary["sem_10ms"], lost_10ms=summary["lost_10ms"],
        lost_by_10ms=summary["lost_by_10ms"], P0_10ms=summary["P0_10ms"], omega_z_kHz=T.OMEGA_Z / T.TWO_PI * 1e3, eta=T.ETA, N=OB.LEVELS,
        nbar_start=first["nbar"], Gamma_MHz=T.GAMMA / T.TWO_PI, times_us=times.tolist(), n_t=summary["n_t"], sem_t=summary["sem_t"],
        internal_10ms=internal, **late))
    O.save(directory, O.filename("trajectories", start), dict(
        start=start, x=x.tolist(), times_us=times.tolist(), trajectories=len(cld), recoil_uK=recoil_uK(),
        recoil_speed_um_per_us=recoil_speed(), nodes=NODES, step_us=STEP_US, **summary))
    os.remove(os.path.join(directory, name))


def run_validation(problem, directory, start="default", workers=None):
    """at the optimum of the trajectories, <n> after 10 ms of a stratified subset of VALIDATION_COUNT trajectories with each change of
    VALIDATION, against the same trajectories with the parameters of the chapter and the same random numbers; more axial levels apply to
    the start as well, whose levels the same random numbers draw from the larger thermal distribution; written to validation.json"""
    from . import optimize as O
    x = np.array(O.load(directory, O.filename("optimum", start))["refinement"]["x"], float)
    cld = Cloud(problem, start, COUNT)
    idx = cld.subset(VALIDATION_COUNT)
    k = at_10ms(output_times())
    with _pool(workers) as pool:
        own = lambda change: Cloud(problem, start, COUNT, change["levels"]) if "levels" in change else cld
        runs = [dict(cld=cld, x=x, idx=idx, mode=2)] + [dict(cld=own(change), x=x, idx=idx, mode=2, **change) for _, _, change in VALIDATION]
        res = Runner(pool, problem).many(runs)
    ref = res[0]["n"][k]
    out = dict(trajectories=int(len(idx)), significance=SIGNIFICANCE, reference=dict(zip(("n_10ms", "sem"), cld.mean(ref, idx))))
    for (key, what, _), r in zip(VALIDATION, res[1:]):
        m, e = cld.mean(r["n"][k], idx)
        d, de = cld.mean(r["n"][k] - ref, idx)
        out[key] = dict(what=what, n_10ms=m, sem=e, difference=d, difference_sem=de)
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
    cld = Cloud(problem, "default", MAP_COUNT)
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
    <n>(t) with its standard error, the survival and the losses, the internal populations after 10 ms, the paired difference of the two forces
    after 10 ms, and the time each run took; written to directory/evaluation.json"""
    import contextlib
    from . import optimize as O
    x, record = OB.evaluation_settings(problem, source, chapter)
    cld = Cloud(problem, start, count)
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
    take = np.maximum(np.bincount(cld.atom[sub], minlength=len(cld.weights)), 1)
    n_shared, sem_shared, kept_shared = stratified(shared["n"], cld.atom[sub], cld.weights, take)
    d, de = cld.mean(shared["n"][k] - state["n"][k][sub], sub)
    out = OB.evaluation_record(problem, x, record, start, files)
    model = problem.describe_model()
    model["trajectories"] = dict(nodes=NODES, step_us=STEP_US, force=FORCE, count=len(cld))
    out.update(chapter=10, model=model, trajectories=len(cld), times_us=times.tolist(), n_t=summary["n_t"], sem_t=summary["sem_t"],
               survival_t=summary["kept_t"], n_10ms=summary["n_10ms"], n_10ms_uncertainty=summary["sem_10ms"],
               uncertainty="the standard error of the stratified mean of the trajectories", survival_10ms=1 - summary["lost_10ms"],
               lost_by_10ms=summary["lost_by_10ms"], P0_10ms=summary["P0_10ms"], internal_10ms=summary["internal"],
               photons=summary["photons"], balance_10ms_uK=summary["balance_10ms_uK"], balance_10ms_sem_uK=summary["balance_10ms_sem_uK"],
               shared_force=dict(force="start", trajectories=int(len(sub)), n_t=n_shared.tolist(), sem_t=sem_shared.tolist(),
                                 survival_t=kept_shared.tolist(), n_10ms=float(n_shared[k]), sem_10ms=float(sem_shared[k]),
                                 survival_10ms=float(kept_shared[k]), difference_10ms=d, difference_10ms_sem=de,
                                 difference="<n> after 10 ms in the shared force less that in the force of each axial state, over the same "
                                            "trajectories"),
               seconds=dict(state=t1 - t0, shared=t2 - t1))
    O.save(directory, "evaluation.json", out)
    return out
