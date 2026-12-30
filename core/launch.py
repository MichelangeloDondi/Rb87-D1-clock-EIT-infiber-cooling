"""The launch of a beam into the core, and clouds in light that is not symmetric about the axis (chapter 47).

core.modes holds beams that are centered on the core, whose light fills the modes LP0m. A focus, a beam or an iris beside the axis excites modes with an angular order as well. The mode LP(l, m) has the field

    J_l(u r / a) cos(l phi),    J_l(u) = 0,                                                                                                     (1)

with phi from the direction of the displacement, x. All displacements lie along x here.

The plane of the lens. A Gaussian beam crosses a round iris in front of the launch lens of the focal length f. A point of this plane at the distance s from the axis is seen from the end of the fiber at the angle s / f,
and q = k a s / f measures it, with a the radius of the core. The field at the end of the fiber is the Fourier transform of that in this plane. A focus at the distance d from the axis is therefore a phase
exp(-i q d cos(psi) / a) there, and light that is tilted by the angle theta a displacement of beam and iris together by k a theta. launched() projects this field on the modes. Their Fourier transforms are known,

    int_0^1 J_l(u x) J_l(q x) x dx = u J_(l+1)(u) J_l(q) / (u^2 - q^2),                                                                         (2)

so that each amplitude is one integral over q.

The atoms. Light holds the amplitudes of the modes at unit guided power, and at(r, phi) gives its intensity over that of the LP01 mode on the axis. The lattice stays symmetric. The cooling light then depends on the angle,
and so do the sites of the atoms. uneven() gives this light to the model. estimate() averages the rates of core.level_rates over the places (r, phi) that each orbit visits, and Places holds the sites of the quantum
trajectories of core.trajectories at these places. The motion of the atoms, their jumps and the random numbers are those of core.trajectories."""
import inspect
from contextlib import contextmanager
from copy import copy
from functools import lru_cache

import numpy as np
from scipy.special import jn_zeros, jv

from . import cloud, ensemble as EN, level_rates as LR, modes as M, orbits as OB, trajectories as TR, trap

ORDERS, MODES = 5, 8                    # the modes that the light keeps: l < ORDERS and m <= MODES
RINGS, SECTORS = 24, 6                  # the places of the trajectories: distances from the axis to the cut, and angles from 0 to pi


def per_mm(focal_mm, wavelength_nm=780.24):
    """q of a point one millimeter from the axis in the plane of the lens"""
    return 2e3 * np.pi * trap.core_radius_um() / (wavelength_nm * focal_mm)


@lru_cache(maxsize=None)
def launched(edge, radius, focus_um=0.0, beam=0.0, iris=0.0, orders=ORDERS, modes=MODES, panels=40, angles=64):
    """the amplitudes (l, m) of the modes for unit power of the beam in front of the iris. In units of q, edge is the radius of the iris (None without one), radius the 1/e^2 radius of the beam, and beam and iris are the
    distances of the two from the axis of the lens. focus_um is the distance of the focus from the axis of the core"""
    psi, top = 2 * np.pi * np.arange(angles) / angles, edge + abs(iris) if edge else 3.6 * radius + abs(beam)
    x, w = np.polynomial.legendre.leggauss(32)                             # in each of the panels between 0 and top
    q, dq = ((np.arange(panels)[:, None] + 0.5 * (x + 1)) * top / panels).ravel(), np.tile(0.5 * w * top / panels, panels)
    X, Y = np.outer(q, np.cos(psi)), np.outer(q, np.sin(psi))
    field = np.exp(-((X - beam) ** 2 + Y ** 2) / radius ** 2 - 1j * X * focus_um / trap.core_radius_um())
    if edge and iris:
        field = field * (np.hypot(X - iris, Y) < edge)
    out = np.zeros((orders, modes), complex)
    for l in range(orders):
        part, turn, u = field @ np.cos(l * psi) / angles * (2 if l else 1), np.pi if l else 2 * np.pi, jn_zeros(l, modes)[:, None]
        out[l] = 1j ** l * np.sqrt(2 * turn) * np.sign(jv(l + 1, u[:, 0])) * ((u / (u ** 2 - q ** 2)) @ (part * jv(l, q) * q * dq))          # Eq. (2)
    return out / np.sqrt(0.5 * np.pi * radius ** 2)


def shares(amplitudes):
    """the shares of the guided power in the modes"""
    p = np.abs(np.asarray(amplitudes)) ** 2
    return p / p.sum()


class Light:
    """a beam in the modes of launched(), after way_mm in the fiber. The modes run apart, each with its own propagation constant. inverted turns the beam by pi about the axis, as a flat mirror in the plane of the lens does"""

    def __init__(self, amplitudes, way_mm=0.0, inverted=False, wavelength_nm=780.24):
        c, a, k = np.array(amplitudes, complex), 1e-6 * trap.core_radius_um(), 2e9 * np.pi / wavelength_nm
        l = np.arange(len(c))[:, None]
        self.u = np.array([jn_zeros(o, c.shape[1]) for o in range(len(c))])
        self.amplitudes = c / np.sqrt(np.sum(np.abs(c) ** 2)) * np.exp(-1j * (self.u ** 2 - self.u[0, 0] ** 2) * 1e-3 * way_mm / (2 * k * a ** 2)) * ((-1.0) ** l if inverted else 1.0)
        self.on_axis = np.where(l > 0, np.sqrt(2), 1.0) * abs(jv(1, self.u[0, 0])) / np.abs(jv(l + 1, self.u))          # the field of a mode at unit power over that of LP01 on the axis

    def at(self, r_um, phi):
        """the intensity over that of the LP01 mode on the axis at the same guided power"""
        r = np.asarray(r_um, float) / trap.core_radius_um()
        e = sum(c * h * jv(l, u * r) * np.cos(l * np.asarray(phi)) for l, row in enumerate(zip(self.amplitudes, self.on_axis, self.u)) for c, h, u in zip(*row) if abs(c) > 1e-7)
        return np.where(r < 1, np.abs(e) ** 2, 0.0)


class Place(float):
    """a distance from the axis (um) with its angle to x"""
    phi = 0.0


def place(r_um, phi):
    out = Place(r_um)
    out.phi = float(phi)
    return out


@contextmanager
def uneven(lattice, forward, returned):
    """core.modes.guided with cooling beams that depend on the angle. The sites are those of a Place"""
    with M.guided(lattice, M.Two(), M.Two()) as cut:
        Base = cloud.Site

        class Site(Base):
            def __init__(self, problem, r_um, *args, **more):
                super().__init__(problem, float(r_um), *args, **more)
                phi = getattr(r_um, "phi", 0.0)
                self.light = float(forward.at(self.r_um, phi))
                self.back = float(np.sqrt(returned.at(self.r_um, phi) / max(self.light, 1e-12)))
        cloud.Site = Site
        try:
            yield cut
        finally:
            cloud.Site = Base


def _index(ring, pos, sectors):
    """the number of the place of atoms at the positions pos (um) on these rings. The middle of the core is one place, and the two halves of the core are mirror images"""
    sector = np.minimum((np.abs(np.arctan2(pos[:, 1], pos[:, 0])) / np.pi * sectors).astype(int), sectors - 1)
    return np.where(ring == 0, 0, 1 + (ring - 1) * sectors + sector)


def _places(radii, sectors):
    return [place(r, (j + 0.5) * np.pi / sectors if i else 0.0) for i, r in enumerate(radii) for j in range(sectors if i else 1)]


@lru_cache(maxsize=None)
def paths(lattice, start="default", rings=12, sectors=8, atoms=128, levels=16, time_us=1e4, step_us=0.5):
    """core.modes.paths with the places (r, phi)"""
    pos, vel, _, kept = M.sample(lattice, atoms, levels, (19, atoms), start)
    U, radii = trap.depth_uK(), np.linspace(0.0, M.cut_radius_um(lattice), rings)
    places = _places(radii, sectors)
    share, row, steps = np.zeros((atoms, len(places))), np.arange(atoms), int(time_us / step_us)
    pull = lambda q: (U / OB.KIN * lattice.gradient(np.hypot(*q.T)) / np.maximum(np.hypot(*q.T), 1e-9))[:, None] * q
    a = pull(pos)
    for _ in range(steps):
        vel = vel + 0.5 * step_us * a
        pos = pos + step_us * vel
        a = pull(pos)
        vel = vel + 0.5 * step_us * a
        ring = np.minimum(np.rint(np.hypot(*pos.T) / radii[1]).astype(int), rings - 1)
        np.add.at(share, (row, _index(ring, pos, sectors)), 1.0 / steps)
    return (np.array(places, dtype=object), np.full(atoms, 1.0 / atoms), share), kept


def estimate(p, x, lattice, forward, returned, start="default", levels=(1, 3, 8), **grid):
    """(<n> of core.level_rates in this light, the share of the thermal atoms that the lattice keeps)"""
    with uneven(lattice, forward, returned):
        way, kept = paths(lattice, start, **grid)
        return LR.Estimate(p, x, start, pairs=levels, paths=way).mean(), kept


class Places(TR.SlavedSites):
    """core.trajectories.SlavedSites at the places (r, phi). The eigenvectors have single precision, which halves the memory"""

    def __init__(self, problem, s, rings, levels, step_us, sectors):
        self.r_cut, self.r_wall = OB.cut_radius_um(), TR.wall_radius_um()
        self.line, self.sectors = getattr(problem, "line", "D1"), sectors
        self.dr, self.step = self.r_cut / (rings - 1), step_us
        self.radii = self.dr * np.arange(int(np.floor(self.r_wall / self.dr + 1e-9)) + 1)
        self.N, depth = None, {}
        self.nodes = [self._node(problem, s, q, levels, depth) for q in _places(self.radii, sectors)]
        cloud._lattice.cache_clear()
        self.collisions = self.lattice_photons = None
        self.levels_of = np.array([nd["N"] for nd in self.nodes])
        self.D, self.n = self.ground * self.N, [self.ground]
        self.u = np.polynomial.legendre.leggauss(self.nodes[0]["w"].shape[1])[0]
        self.level = np.tile(np.arange(self.N), self.ground).astype(float)
        S = [depth[float(r)] for r in self.radii]
        self.pairs = np.array([np.hstack([a, b]) for a, b in zip(S[:-1], S[1:])])

    def _node(self, problem, s, at, levels, depth):
        site = cloud.Site(problem, at)
        N = min(levels, site.N)
        L = site.build(s, N, None)
        if self.N is None:
            self.N, self.where = N, dict(site._model.where)
            self.ground = sum(kind == "ground" for kind, _ in self.where)
        if float(at) not in depth:
            depth[float(at)] = np.zeros((self.N, self.N))
            depth[float(at)][:N, :N] = site.motion.depth_operator(N)
        A, kernel, w, Ms = [], [], [], []
        for q, (operators, weights, recoils, _) in enumerate(L.channels):
            w.append(np.asarray(weights, float))
            Ms.append(np.asarray(recoils, complex))
            A += [np.asarray(a, complex) for a in operators]
            kernel += [q] * len(operators)
        A, kernel = TR.merged(np.array(A), np.array(kernel))
        g, lam, V, Vi = self.ground * N, L._lam, L._S, L._Si
        order = np.argsort(-lam.imag)                                        # Im(lambda) = -decay / 2: the slow ones first
        slow = np.sort(order[:g])
        if (lam.imag[order[g - 1]] - lam.imag[order[g]]) * self.step < 10:
            raise TR.Unslaved("the excited sublevels do not decay within a step")
        R = V[:, slow]
        inv = np.linalg.inv(R[:g])
        slave = R[g:] @ inv
        m, v = np.linalg.eigh(np.eye(g) + slave.conj().T @ slave)
        Cs, Ci = (v * np.sqrt(m)) @ v.conj().T, (v / np.sqrt(m)) @ v.conj().T
        B, Bi, emb = Cs @ R[:g], inv @ Ci, np.array([i * self.N + k for i in range(self.ground) for k in range(N)])
        U = np.zeros((self.ground * self.N,) * 2, complex)
        U[np.ix_(emb, emb)] = (B * np.exp(-1j * lam[slow] * self.step)) @ Bi
        single = lambda q: np.ascontiguousarray(q.astype(np.complex64))
        return dict(r_um=float(at), N=N, emb=[emb], eig=[(lam, single(V), single(Vi))], UT=[np.ascontiguousarray(U.T)], K=1j * (L.Heff - L.Heff.conj().T)[::N, ::N], kernel=kernel, w=np.array(w),
                    Mt=np.array(Ms).transpose(0, 1, 3, 2), slow=lam[slow], left=single(Vi[slow]), B=B, Bi=Bi, R=single(R), C=Cs, Ci=Ci, ground=g, **TR.drawing(A, kernel, w, Ms))

    def at(self, r, pos):
        """the numbers of the nodes nearest to the atoms"""
        return _index(np.minimum(np.rint(np.asarray(r) / self.dr).astype(int), len(self.radii) - 1), pos, self.sectors)


def _follow():
    """core.trajectories.follow with the node of an atom from its place in the core, where it takes the distance from the axis alone"""
    text, line = inspect.getsource(TR.follow), "node = sites.node(r)"
    if text.count(line) != 1:
        raise ValueError("core.trajectories.follow has changed")
    names = dict(TR.__dict__)
    exec(compile(text.replace(line, "node = sites.at(r, mid if moving else pos)"), "core.launch.follow", "exec"), names)
    return names["follow"]


def batch(p, x, lattice, forward, returned, count, seed, campaign, start="default", state=(1, -1), rings=RINGS, sectors=SECTORS):
    """the quantum trajectories of count atoms in this light: (the share of the thermal atoms that the lattice keeps, the result of core.ensemble). The atoms and the random numbers are those of core.modes.evaluate for the batch seed"""
    before, TR.follow = TR.follow, _follow()
    try:
        with uneven(lattice, forward, returned):
            q = copy(p)
            q.sites = lambda x, nodes, levels, step: Places(p, p.settings(np.asarray(x)), rings, levels, step, sectors)
            pos, vel, level, kept = M.sample(lattice, count, EN.FAST_TENSOR["levels"], (seed,), start)
            times = np.array([100.0, 300.0, 1e3, 2e3, 3e3, 5e3, 7e3, 1e4])
            seeds = [(17, seed, i, TR.campaign_code(campaign)) for i in range(count)]
            return kept, EN._job((q, np.asarray(x, float), EN.FAST_TENSOR, pos, vel, level, times, seeds, EN.sublevels(state, count, campaign)))
    finally:
        TR.follow = before


def mean(parts):
    """(<n> over the window of core.ensemble, its standard error, the share of the atoms lost, the means of the batches) of the batches (kept, result), each weighted by the atoms that it holds"""
    n = [r["window"][np.isfinite(r["window"])] for _, r in parts]
    w = np.array([kept * len(v) / len(r["window"]) for v, (kept, r) in zip(n, parts)])
    each, all_kept = np.array([v.mean() for v in n]), sum(kept for kept, _ in parts)
    lost = 1 - w.sum() / all_kept
    w = w / w.sum()
    return float(w @ each), float(np.sqrt(np.sum(w ** 2 * [v.var(ddof=1) / len(v) for v in n]))), float(lost), each.tolist()
