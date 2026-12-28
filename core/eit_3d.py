"""EIT cooling of one atom in one site of the lattice with its motion in all three dimensions as a wave function, for the test of core.trajectories, which moves the atoms across the core on classical orbits.

The state is that of Eq. (1) of core.quantum_3d, with the ground sublevels g and the axial levels n of the site at the distance r from the axis. The motion across the core follows Eq. (2) there in its stationary
states. The light acts at every r with the effective Hamiltonian of core.d1, whose excited amplitudes follow the ground ones (core.trajectories.SlavedSites). A time step applies the phases of the stationary states
for half of the step, the propagator of the light and of the axial levels at every r, and the phases again. The energies of the light count from that of the first sublevel of the pair at the same r, whose potential
is that of Eq. (2).

A photon is a quantum jump. Its internal operator and its recoil along the fiber are those of the generator, and across the core it changes the angular momentum about the axis as in core.quantum_3d. It leaves the
atom in the ground sublevels, whose part in the slow states of the light is kept: the rest, below one percent, would scatter one more photon within tens of nanoseconds."""
import numpy as np
from scipy.special import jv

from . import cloud, constants as C, orbits as OB, quantum_3d as Q3, raman_cooling as RC, structure, trajectories as TR

STEP_US, HALVINGS = 4.0, 7                                          # the time step, and how often it is halved to find the moment of a photon, here within 0.03 us. Between two photons steps of 1 us change <n> by less than 2 percent
                                                                   # and the norm by 1e-4
NODES, LEVELS = 64, 16                                             # the radii up to the cut at which the light is computed, and the axial levels
EMPTY = 1e-7                                                       # the weight below which a sublevel is left out of a step
MARGIN = 3                                                         # the axial levels kept above the highest one with a weight of EMPTY: the light joins levels that far apart with an amplitude below 1e-3
DECAYED = 5.0                                                      # the least exponent by which the amplitudes of the excited sublevels fall within a microsecond against those of the ground sublevels: their weight is then below 1e-4. Resonant light on
                                                                   # |2,+2> makes it small for the stretched pair
NG = len(structure.STATES)


class Light:
    """the sites across the core in the light of the problem at the settings x, with what core.quantum_3d.Site reads of a core.raman_cooling.Core, and at every radius the propagators of a step and of its halves, the map
    from the slow states to the whole state, the one back after a photon, the operators of the photons and their recoils"""

    def __init__(self, problem, x, home, levels=LEVELS, nodes=NODES, step_us=STEP_US):
        s = problem.settings(np.asarray(x, float))
        self.r_cut, self.r_wall, self.N, self.step, self.pulses = OB.cut_radius_um(), TR.wall_radius_um(), levels, step_us, []
        self.dr = self.r_cut / (nodes - 1)
        self.radii = self.dr * np.arange(int(np.floor(self.r_wall / self.dr + 1e-9)) + 1)
        self.home, self.sites = structure.STATES.index(tuple(home)), []
        self.wave = 2 * np.pi / (1e-3 * (C.D1 if getattr(problem, "line", "D1") == "D1" else C.D2)["wavelength_nm"])
        steps, full, land, jumps, recoil = [[] for _ in range(HALVINGS + 1)], [], [], [], []
        for r in self.radii:
            site = cloud.Site(problem, r)
            q = RC._motion(round(float(site.p), 12), levels)
            n = min(levels, site.N)
            L = site.build(s, n)
            size, ng = L.n, NG * n
            order = np.argsort(-L._lam.imag)
            slow = np.sort(order[:ng])
            if L._lam.imag[order[ng - 1]] - L._lam.imag[order[ng]] < DECAYED:
                raise ValueError("the excited sublevels do not decay within a microsecond")
            R = L._S[:, slow]
            inv = np.linalg.inv(R[:ng])
            slave = R[ng:] @ inv
            m, v = np.linalg.eigh(np.eye(ng) + slave.conj().T @ slave)
            Cs, Ci = (v * np.sqrt(m)) @ v.conj().T, (v / np.sqrt(m)) @ v.conj().T
            B, Bi = Cs @ R[:ng], inv @ Ci
            zero = L.H[self.home * n, self.home * n].real           # the energy of the first sublevel of the pair with the axial ground level, in the frame of the light
            at, every = (np.array([i * levels + k for i in range(w) for k in range(n)]) for w in (NG, size))

            def embedded(M, rows, columns, shape):
                out = np.zeros(shape, complex)
                out[np.ix_(rows, columns)] = M
                return out
            turn = np.tile(q["E"], NG)                               # without the energies of the axial levels, so that the propagators change slowly with r
            for k, store in enumerate(steps):
                dt = step_us / 2 ** k
                U = embedded((B * np.exp(-1j * (L._lam[slow] - zero) * dt)) @ Bi, at, at, (NG * levels, NG * levels))
                store.append((np.exp(0.5j * turn * dt)[:, None] * U * np.exp(0.5j * turn * dt)[None, :]).T)
            full.append(embedded(np.vstack([np.eye(ng), slave]) @ Ci, every, at, (size * levels, NG * levels)).T)
            land.append(embedded(B @ L._Si[slow][:, :ng], at, at, (NG * levels, NG * levels)).T)
            jumps.append([np.asarray(A, complex)[:NG] for As, _, _, _ in L.channels for A in As])
            recoil.append([[embedded(M, range(n), range(n), (levels, levels)).T for M in Ms] for _, _, Ms, _ in L.channels])
            self.weights = [np.asarray(w, float) for _, w, _, _ in L.channels]
            self.kernel = [k for k, (As, _, _, _) in enumerate(L.channels) for _ in As]
            self.size = size
            self.sites.append(dict(p=float(site.p), E=q["E"]))
        self.bound = np.array([RC._motion(round(q["p"], 12), levels)["n"] for q in self.sites])
        self.rate = np.zeros((len(self.radii), NG))
        self.whole, self.full, self.land = (np.array(v) for v in (steps[0], full, land))
        self.cells = [np.array([0.5 * (a + b) for a, b in zip(v[:-1], v[1:])], np.complex64) for v in steps]          # of the step halved k times, in the cell between two radii, in single precision, which the
                                                                     # ten thousand steps of an atom hardly feel
        self.recoil = [np.array([rows[k] for rows in recoil]) for k in range(len(self.weights))]          # for each kernel: radii x emission nodes x levels x levels, for rows of amplitudes
        self.u = np.polynomial.legendre.leggauss(len(self.weights[0]))[0]
        self.photons = []                                            # for each operator: its final and its initial sublevels, and its elements at every radius
        for i in range(len(self.kernel)):
            A = np.array([rows[i] for rows in jumps])
            size_ = np.abs(A).max(axis=0)
            keep = size_ > 1e-12 * size_.max()
            to, of = np.nonzero(keep.any(axis=1))[0], np.nonzero(keep.any(axis=0))[0]
            self.photons.append((to, of, A[:, to][:, :, of]))
        # the sublevels that the light joins coherently
        joined = (np.abs(self.whole).max(axis=0).reshape(NG, levels, NG, levels).max(axis=(1, 3)) > 1e-12) | np.eye(NG, dtype=bool)
        for _ in range(3):
            joined = (joined.astype(int) @ joined.astype(int)) > 0
        self.joined = joined


def through(site, table, rows, first, last):
    """the rows of amplitudes at the points of the cells first to last, times the matrices table of the nodes, by straight lines between them"""
    q, f = rows.reshape(last - first, site.points, table.shape[1]), site.part[None, :, None]
    return (((1 - f) * q) @ table[first:last] + (f * q) @ table[first + 1:last + 1]).reshape(-1, table.shape[2])


def follow(site, pos, vel, level, times_us, seed):
    """one atom that starts in the stationary state across the core nearest to the energy and the angular momentum of the classical position and velocity, in the home sublevel and the axial level given, in the light
    of site.core. Returns <n> and the share P0 of the axial ground level at times_us (nan once the atom is lost), the number of its photons, the share in the home sublevel and the weight that the windows of energies cut off"""
    light, N, rng, dt = site.core, site.N, np.random.default_rng((39,) + tuple(np.atleast_1d(seed).tolist())), site.core.step
    L = max(int(round(abs(pos[0] * vel[1] - pos[1] * vel[0]) / Q3.HBAR_M)), 1)
    energy = 2 * np.pi * Q3.MHZ_PER_UK * (0.5 * OB.KIN * float(np.dot(vel, vel)) + float(OB._POTENTIAL[0](np.hypot(*pos))))
    zero = site.zero[Q3.FINER // 2::Q3.FINER]
    ref, axial = level, lambda n: zero + site.E[:, n]
    near = float(axial(ref)[np.searchsorted(site.r, min(np.hypot(*pos), site.r[-1]))])
    wide = 2 * np.pi * (0.5 * Q3.WINDOW_MHZ + Q3.MARGIN_MHZ + Q3.SPREAD_MHZ * ref)
    e, B, first, last = site.basis(L, energy + near - wide, energy + float(axial(ref)[0]) + wide, ref)
    shift = np.sum(B ** 2 * axial(ref)[first * site.points:last * site.points, None], axis=0)
    c = np.zeros((len(e), NG, N), complex)
    c[np.argmin(np.abs(e - shift - energy)), light.home, level] = 1.0
    out, ground, cut, photons, t, ladder = [], [], 0.0, 0, 0.0, np.arange(N)
    threshold, norm, times, some = rng.random(), 1.0, list(times_us), np.arange(NG)
    rows = lambda: slice(first * site.points, last * site.points)

    def active(psi_or_c):
        w = np.sum(np.abs(psi_or_c) ** 2, axis=(0, 2))
        return np.nonzero(light.joined[np.nonzero(w > EMPTY * w.sum())[0]].any(axis=0))[0]

    def held(c):
        """the number of axial levels that the state needs in a step"""
        w = np.sum(np.abs(c) ** 2, axis=(0, 1))
        return min(int(np.nonzero(w > EMPTY * w.sum())[0][-1]) + 1 + MARGIN, N)

    chosen = {}

    def act(table, psi, which):
        """the rows psi (points x sublevels which x the lowest axial levels) through the propagators of the step halved table times"""
        key = (table, tuple(which), psi.shape[2], first, last)
        if key not in chosen:
            if len(chosen) > 24:
                chosen.clear()
            ix = (which[:, None] * N + ladder[:psi.shape[2]]).ravel()
            chosen[key] = light.cells[table][first:last][:, ix][:, :, ix].copy()
        return (psi.reshape(last - first, site.points, -1).astype(np.complex64) @ chosen[key]).reshape(psi.shape)

    def jump(psi):
        """one photon from the state psi (points x sublevels x levels): the new state, or None for a recoil above the levels kept"""
        nonlocal L
        state = through(site, light.full, psi.reshape(len(psi), -1), first, last).reshape(len(psi), light.size, N)
        node = np.minimum(np.rint(site.r[rows()] / light.dr).astype(int), site.cells)
        edges = np.flatnonzero(np.diff(node)) + 1
        nodes, rho = node[np.concatenate([[0], edges])], []
        for part in np.split(state, edges):
            v = part.transpose(1, 0, 2).reshape(light.size, -1)
            rho.append(v @ v.conj().T)
        rho = np.array(rho)
        w = np.array([np.einsum("jab,jbc,jac->", a[nodes], rho[:, of][:, :, of], a[nodes].conj(), optimize=True).real for to, of, a in light.photons])
        i = int(rng.choice(len(w), p=np.maximum(w, 0.0) / np.maximum(w, 0.0).sum()))
        to, of, a = light.photons[i]
        k = light.kernel[i]
        q = int(rng.choice(len(light.weights[k]), p=light.weights[k] / light.weights[k].sum()))
        f = np.tile(site.part, last - first)[:, None, None]
        cell = np.repeat(np.arange(first, last), site.points)
        new = np.einsum("pab,pbn->pan", (1 - f) * a[cell] + f * a[cell + 1], state[:, of])
        across = light.wave * np.sqrt(1 - light.u[q] ** 2) * site.r[rows()]
        orders, step = np.arange(int(np.ceil(across.max())) + 12), np.arange(0, len(new), 6)          # the Bessel functions change over 0.1 um, so that every sixth point is enough for their weights
        here = np.add.reduceat(np.sum(np.abs(new) ** 2, axis=(1, 2)), step)
        p = jv(orders[:, None], across[None, np.minimum(step + 3, len(new) - 1)]) ** 2 @ here * np.where(orders > 0, 2.0, 1.0)
        m = int(rng.choice(orders, p=p / p.sum()))
        new = new * jv(m, across)[:, None, None]
        before = np.sum(np.abs(new) ** 2)
        kicked = np.stack([through(site, light.recoil[k][:, q], new[:, j], first, last) for j in range(len(to))], axis=1)
        if rng.random() * before > np.sum(np.abs(kicked) ** 2):
            return None
        out_ = np.zeros((len(new), NG, N), complex)
        out_[:, to] = kicked
        out_ = through(site, light.land, out_.reshape(len(new), -1), first, last).reshape(len(new), NG, N)
        L = max(abs(L + (m if rng.random() < 0.5 else -m)), 1)
        return out_ / np.sqrt(np.sum(np.abs(out_) ** 2))

    def expand(psi, shots, middle):
        """the state psi at the points in the stationary states of the present L, after a number of photons: one window of energies (core.quantum_3d)"""
        nonlocal e, B, first, last, c, cut, ref
        full = np.zeros((site.cells * site.points, NG * N), complex)
        full[rows()] = psi.reshape(-1, NG * N)
        p = np.abs(full.reshape(-1, NG, N)) ** 2
        total = p.sum()
        now = min(int(round(float(np.sum(p, axis=(0, 1)) @ ladder) / total)), N - 1)
        center = middle + float(np.sum(p, axis=(1, 2)) @ (site.E[:, now] - site.E[:, ref])) / total
        margin = 2 * np.pi * (Q3.MARGIN_MHZ + Q3.SPREAD_MHZ * max(ref, now))
        ref, reach = now, 2 * np.pi * (0.5 * Q3.WINDOW_MHZ + Q3.REACH_MHZ * np.sqrt(shots)) + margin - 2 * np.pi * Q3.MARGIN_MHZ
        e, B, first, last = site.basis(L, center - reach, center + reach, ref)
        a = Q3.real_times(B.T, full[rows()])
        w = np.sum(np.abs(a) ** 2, axis=1)
        cut += 1 - w.sum() / total
        edges = np.arange(e[0] - 2 * np.pi * Q3.WINDOW_MHZ * rng.random(), e[-1] + 2 * np.pi * Q3.WINDOW_MHZ, 2 * np.pi * Q3.WINDOW_MHZ)
        part = np.digitize(e, edges)
        kinds = np.unique(part)
        chosen = part == rng.choice(kinds, p=np.array([w[part == q].sum() for q in kinds]) / w.sum())
        near = (e > e[chosen][0] - margin) & (e < e[chosen][-1] + margin)
        a = np.where(chosen[:, None], a, 0.0)[near]
        e, B = e[near], B[:, near]
        c = (a / np.sqrt(np.sum(np.abs(a) ** 2))).reshape(-1, NG, N)

    small = {}

    def B32():
        """the stationary states in single precision"""
        if small.get("of") is not B:
            small.update(of=B, B=np.ascontiguousarray(B.astype(np.float32)))
        return small["B"]

    while times:
        some, top = active(c), held(c)
        middle = float(np.sum(np.abs(c) ** 2 * e[:, None, None]) / np.sum(np.abs(c) ** 2))
        a = c[:, some, :top] * np.exp(-0.5j * e * dt)[:, None, None]
        psi = (B32() @ a.reshape(len(e), -1).astype(np.complex64).view(np.float32)).view(np.complex64).reshape(-1, len(some), top)
        above = site.E[rows()] - site.E[rows()][:, [ref]]
        half = np.exp(-0.5j * above[:, :top] * dt)[:, None, :]
        after = act(0, psi * half, some) * half
        size, alive, shots = float(np.sum(np.abs(after) ** 2)), True, 0
        if norm * size >= threshold:
            norm *= size
            before = np.sum(np.abs(after) ** 2)
            after = after * site.keep[rows()][:, None, :top]
            left = np.sum(np.abs(after) ** 2)
            if rng.random() * before > left:
                alive = False
            else:
                a = (B32().T @ after.reshape(len(after), -1).astype(np.complex64).view(np.float32)).view(np.complex64).reshape(-1, len(some), top)
                now = np.sum(np.abs(a) ** 2)
                cut += 1 - now / left
                c = np.zeros((len(e), NG, N), complex)
                c[:, some, :top] = a * np.exp(-0.5j * e * dt)[:, None, None] / np.sqrt(now)
        else:                                                      # a photon falls into this step: the state goes on at the points, in pieces of the step that grow shorter toward each photon
            state, left, turns = np.zeros((len(psi), NG, N), complex), 2 ** HALVINGS, {}          # what is left of the step, in units of its shortest piece
            state[:, some, :top] = psi
            while left and alive:
                k = min(int(np.log2(left)), HALVINGS - 1)          # the longest piece that fits, of 2^k units
                while True:
                    which, top, h = active(state), held(state), HALVINGS - k
                    if h not in turns:
                        turns[h] = np.exp(-0.5j * above * dt / 2 ** h)[:, None, :]
                    new = np.zeros_like(state)
                    new[:, which, :top] = act(h, state[:, which, :top] * turns[h][:, :, :top], which) * turns[h][:, :, :top]
                    size = float(np.sum(np.abs(new) ** 2))
                    if norm * size >= threshold or k == 0:
                        break
                    k -= 1
                left, state = left - 2 ** k, new / np.sqrt(size)
                if norm * size >= threshold:
                    norm *= size
                else:
                    state = jump(state)
                    photons, shots, threshold, norm, alive = photons + 1, shots + 1, rng.random(), 1.0, state is not None
            if alive:
                expand(state, max(shots, 1), middle)
                c *= np.exp(-0.5j * e * dt)[:, None, None]
        t += dt
        while times and t >= times[0] - 1e-6:
            p = np.sum(np.abs(c) ** 2, axis=(0, 1))
            out.append(float(p @ ladder / p.sum()) if alive else np.nan)
            ground.append(float(p[0] / p.sum()) if alive else np.nan)
            times.pop(0)
        if not alive:
            return dict(n=out + [np.nan] * len(times), P0=ground + [np.nan] * len(times), photons=photons, home=np.nan, cut=cut, L=L)
    p = np.sum(np.abs(c) ** 2, axis=(0, 2))
    return dict(n=out, P0=ground, photons=photons, home=float(p[light.home] / p.sum()), cut=cut, L=L)
