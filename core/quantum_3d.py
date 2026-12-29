"""Raman cooling of one atom in one site of the lattice with its motion in all three dimensions as a wave function, for the test of core.raman_cooling, which moves the atoms across the core on classical
orbits (chapter 36).

The site and its light are symmetric about the axis of the fiber. The angular momentum L about this axis is then conserved between two photons, and the state is

    psi = r^(-1/2) exp(i L phi) sum_(g, n) u_gn(r) |g> |n; r>,                                                                                                          (1)

with the ground sublevels g and the axial levels n of the site at the distance r from the axis. The light couples g and n at every r. The motion across the core follows

    H_L / hbar = -(hbar / 2m) [ d^2/dr^2 - (L^2 - 1/4) / r^2 ] + V_0(r) / hbar,                                                                                         (2)

where V_0 is the energy of one axial level, the one nearest to <n> at the last photon. The functions u_gn are sums over the stationary states of Eq. (2) in a window of energies. A time step applies the phases
of these states for half of the step, the propagator of the pulse at every r, which holds the energies of the other levels from V_0, and the phases again.

The photons of the pumping light are quantum jumps. The rate of their emission does not depend on the azimuth, so that each photon can be given a definite angular momentum about the axis. One that leaves
at the angle theta from the fiber changes L by m with the operator J_m(k r sin theta), a Bessel function, beside its recoil along the fiber. This choice of the jumps gives the same mean values as photons of
definite directions. After a photon the state spreads over many radial energies. Parts that lie more than some tens of radial states apart no longer interfere in <n>, since the light changes slowly with r.
One part of the width WINDOW_MHZ is therefore drawn with its probability.

Left out is the coupling of the axial levels by the change of the site along the way of the atom. It takes about one atom in 10^5 from its level (nonadiabatic)."""
import numpy as np
import scipy.linalg as sla
from scipy.interpolate import CubicSpline
from scipy.special import jv

import config
from . import constants as C, motion as MO, orbits as OB, raman_cooling as RC, structure, trap

VERSION = 4                                                        # of the method, for the stored parts of a run
HBAR_M = 1e6 * C.HBAR / C.MASS                                     # hbar / m in um^2/us
MHZ_PER_UK = 1e-3 * C.KHZ_PER_UK
WAVE = 2 * np.pi / (1e-3 * C.D2["wavelength_nm"])                  # of a pumping photon, 1/um
STEP_UM, FINER = 0.0055, 3                                         # the distance of the points of the wave function, below pi / k at the largest wave number k = 440 / um, and the points of Eq. (2)
                                                                   # for each of them (odd). The finite differences of Eq. (2) change the kinetic energy by at most 3 percent
WINDOW_MHZ, MARGIN_MHZ = 0.6, 0.2                                  # of the radial energies that a state holds, and what is kept beside it for the coupling by the light
SPREAD_MHZ = 0.10                                                  # what is kept beside it for each quantum of the axial level, since the levels near it follow other potentials. With 0.04 the windows cut
                                                                   # more than 1 percent of the state of the atoms that start above n = 5
REACH_MHZ = 0.40                                                   # the largest change of the radial energy by one photon, v k at the largest speed
EMPTY = 1e-18                                                      # the weight below which a sublevel is left out of a step
EDGE_UM = 1.0                                                      # the width of the layer before the wall that takes the atoms away


def real_times(A, x):
    """the product of a real matrix and a complex one"""
    return (A @ x.view(float).reshape(len(x), -1)).view(complex) if x.flags.c_contiguous else A @ x


class Site:
    """the radial grid, the potential V_0 and the local operators of a core.raman_cooling.Core"""

    def __init__(self, core):
        self.core, self.N, self.cells = core, core.N, len(core.radii) - 1
        POINTS = self.points = int(np.ceil(core.dr / STEP_UM))
        self.h, self.fine = core.dr / POINTS, core.dr / POINTS / FINER
        self.r = self.h * (np.arange(self.cells * POINTS) + 0.5)
        self.cell, self.part = np.divmod(np.arange(len(self.r)), POINTS)[0], (np.arange(POINTS) + 0.5) / POINTS
        nodes = core.radii
        zero = np.array([MO.Lattice(config.TRAP_POWER_W * q["p"]).E0 for q in core.sites])                                      # MHz, above the bottom of each site
        self.rf = self.fine * (np.arange(self.cells * POINTS * FINER) + 0.5)
        self.zero = 2 * np.pi * CubicSpline(nodes, zero)(self.rf)
        self.V = 2 * np.pi * trap.depth_MHz() * (1 - trap.profile(self.rf)) + self.zero                                           # rad/us, of the axial ground level
        E = np.array([q["E"] for q in core.sites])
        filled = np.array([[E[min(j, np.nonzero(core.bound > n)[0][-1]), n] for n in range(self.N)] for j in range(len(nodes))])          # with the last value beyond the radius where a level is not bound
        self.E = self.between(filled)                                                                                             # of the axial levels above the ground level
        self.level = [np.interp(self.rf, nodes, filled[:, n]) for n in range(self.N)]
        few = core.bound[np.minimum(self.cell + 1, self.cells)]
        self.keep = (np.arange(self.N)[None, :] < few[:, None]) * np.clip((nodes[-1] - self.r) / EDGE_UM, 0.0, 1.0)[:, None] ** 0.25
        self.rate = self.between(core.rate)
        turn = np.exp(0.5j * E * RC.STEP_US)
        turn = np.concatenate([turn, turn], axis=1)
        self.pulses = [[turn[:, :, None] * step * turn[:, None, :] for step in pulse] for pulse in core.pulses]              # without the energies of the levels, so that they change slowly with r

    def between(self, at_nodes):
        """an array over the nodes at the points of the wave function, by straight lines"""
        f = np.tile(self.part, self.cells).reshape((-1,) + (1,) * (at_nodes.ndim - 1))
        return (1 - f) * at_nodes[self.cell] + f * at_nodes[self.cell + 1]

    def apply(self, W, psi, first, last):
        """the row of amplitudes psi at the points of the cells first to last, times the matrices W of the nodes"""
        M = W.shape[-1]
        q, f = psi.reshape(last - first, self.points, M), self.part[None, :, None]
        return (((1 - f) * q) @ W[first:last] + (f * q) @ W[first + 1:last + 1]).reshape(-1, M)

    def basis(self, L, low, high, n):
        """(energies, functions at the points of the cells first to last, first, last) of the stationary states of Eq. (2) between two energies (rad/us), with V_0 that of the axial level n"""
        t = 0.5 * HBAR_M / self.fine ** 2 * (1 + 0.5 * (low + high) / HBAR_M * self.fine ** 2 / 12)          # with the finite differences corrected at half of the energy, the mean kinetic one
        d = 2 * t + self.V + self.level[n] + 0.5 * HBAR_M * (L * L - 0.25) / self.rf ** 2
        inside = np.nonzero(d - 2 * t < high)[0]                    # some decay lengths beyond the turning points
        a, b = max(inside[0] - int(0.25 / self.fine), 0), min(inside[-1] + int(0.6 / self.fine), len(d))
        e, v = sla.eigh_tridiagonal(d[a:b], np.full(b - a - 1, -t), select="v", select_range=(low, high), check_finite=False)
        first, last = a // (self.points * FINER), min(-(-b // (self.points * FINER)), self.cells)
        whole = np.zeros(((last - first) * self.points * FINER, len(e)))
        whole[a - first * self.points * FINER:b - first * self.points * FINER] = v
        return e, whole[FINER // 2::FINER] * np.sqrt(FINER), first, last


def nonadiabatic():
    """the largest probability with which the change of the site along the way of an atom takes it from the axial ground level to n = 2, |<2|d/dr|0> v|^2 / (2 omega_z)^2, over the distances from the axis, for
    an atom whose orbit reaches the cut"""
    V, _, _, cut, _ = OB._POTENTIAL
    r = np.linspace(0.0, 0.99 * cut, 400)
    speed = np.sqrt(2 * np.maximum(V(cut) - V(r), 0.0) / OB.KIN)
    w = 2e-3 * np.pi * trap.axial_frequency_kHz() * np.sqrt(trap.profile(r))
    slope = np.abs(np.gradient(np.log(w), r))
    return float(np.max((np.sqrt(2) / 4 * slope * speed / (2 * w)) ** 2))


def follow(site, cycle, pos, vel, level, times_us, seed):
    """one atom that starts in the stationary state of Eq. (2) nearest to the radial energy and the angular momentum of the classical position and velocity, in the home sublevel and the axial level given,
    through the cycle of core.raman_cooling.follow. Returns <n> at times_us (nan once the atom is lost), the number of its photons, the share in the home sublevel and the weight that the windows
    of energy cut off"""
    core, N, rng, dt = site.core, site.N, np.random.default_rng((36,) + tuple(np.atleast_1d(seed).tolist())), RC.STEP_US
    G, home, pair = RC.NG, core.home, [core.home, core.other]
    L = max(int(round(abs(pos[0] * vel[1] - pos[1] * vel[0]) / HBAR_M)), 1)
    energy = 2 * np.pi * MHZ_PER_UK * (0.5 * OB.KIN * float(np.dot(vel, vel)) + float(OB._POTENTIAL[0](np.hypot(*pos))))          # without the axial zero-point energy
    ref, axial = level, lambda n: site.zero[FINER // 2::FINER] + site.E[:, n]
    near = float(axial(ref)[np.searchsorted(site.r, min(np.hypot(*pos), site.r[-1]))])
    wide = 2 * np.pi * (0.5 * WINDOW_MHZ + MARGIN_MHZ + SPREAD_MHZ * ref)
    e, B, first, last = site.basis(L, energy + near - wide, energy + float(axial(ref)[0]) + wide, ref)
    zero = np.sum(B ** 2 * axial(ref)[first * site.points:last * site.points, None], axis=0)
    c = np.zeros((len(e), G, N), complex)
    c[np.argmin(np.abs(e - zero - energy)), home, level] = 1.0
    out, cut, photons, t, k, times, ladder, some = [], 0.0, 0, 0.0, 0, list(times_us), np.arange(N), np.arange(G)
    threshold, norm = rng.random(), 1.0
    rows = lambda: slice(first * site.points, last * site.points)

    def expand(psi, shots):
        """the state psi at the points in the stationary states of the present L, after a number of photons: one window of energies"""
        nonlocal e, B, first, last, c, cut, ref
        full = np.zeros((site.cells * site.points, G * N), complex)
        full[rows()] = psi.reshape(-1, G * N)
        p = np.abs(full.reshape(-1, G, N)) ** 2
        total = p.sum()
        now = min(int(round(float(np.sum(p, axis=(0, 1)) @ ladder) / total)), N - 1)
        center = middle + float(np.sum(p, axis=(1, 2)) @ (site.E[:, now] - site.E[:, ref])) / total          # the same energy with V_0 of the new level
        margin = 2 * np.pi * (MARGIN_MHZ + SPREAD_MHZ * max(ref, now))
        ref, reach = now, 2 * np.pi * (0.5 * WINDOW_MHZ + REACH_MHZ * np.sqrt(shots)) + margin - 2 * np.pi * MARGIN_MHZ
        e, B, first, last = site.basis(L, center - reach, center + reach, ref)
        a = real_times(B.T, full[rows()])
        w = np.sum(np.abs(a) ** 2, axis=1)
        cut += 1 - w.sum() / total
        edges = np.arange(e[0] - 2 * np.pi * WINDOW_MHZ * rng.random(), e[-1] + 2 * np.pi * WINDOW_MHZ, 2 * np.pi * WINDOW_MHZ)
        part = np.digitize(e, edges)
        chosen = part == rng.choice(np.unique(part), p=np.array([w[part == q].sum() for q in np.unique(part)]) / w.sum())
        near = (e > e[chosen][0] - margin) & (e < e[chosen][-1] + margin)
        a = np.where(chosen[:, None], a, 0.0)[near]
        e, B = e[near], B[:, near]
        c = (a / np.sqrt(np.sum(np.abs(a) ** 2))).reshape(-1, G, N)

    def held():
        """the ground sublevels that hold a part of the state, the pair of the pulses among them"""
        w = np.sum(np.abs(c) ** 2, axis=(0, 2))
        w[pair] = 1.0
        return np.nonzero(w > EMPTY)[0]

    def at_points():
        nonlocal c, some
        some = held()
        c = c[:, some] * np.exp(-0.5j * e * dt)[:, None, None]
        psi = np.zeros((len(B), G, N), complex)
        psi[:, some] = real_times(B, c.reshape(len(e), -1)).reshape(-1, len(some), N)
        return psi

    def back(psi):
        """from the points to the stationary states, with the losses at the wall and into levels that are not bound"""
        nonlocal c, cut
        psi = psi[:, some]
        before = np.sum(np.abs(psi) ** 2)
        psi = psi * site.keep[rows()][:, None, :]
        after = np.sum(np.abs(psi) ** 2)
        if rng.random() * before > after:
            return False
        a = real_times(B.T, psi.reshape(len(psi), -1)).reshape(-1, len(some), N)
        now = np.sum(np.abs(a) ** 2)
        cut += 1 - now / after
        c = np.zeros((len(e), G, N), complex)
        c[:, some] = a * np.exp(-0.5j * e * dt)[:, None, None] * np.sqrt(before / now)
        return True

    def jump(psi):
        """one photon of the pumping light from the state at the points: the new state, or None for a recoil above the levels kept"""
        nonlocal L
        here = np.sum(np.abs(psi) ** 2, axis=2)                    # points x sublevels
        rate = np.sum(site.rate[rows()] * here, axis=0)
        g = int(rng.choice(G, p=rate / rate.sum()))
        node = np.minimum(np.rint(site.r[rows()] / core.dr).astype(int), site.cells)
        channels = core.sites[0]["channels"]
        steps = np.array([np.diff(np.concatenate([[0.0], q["cumulative"][:, g]])) * q["rate"][g] for q in core.sites])          # nodes x channels
        share = (np.bincount(node, weights=here[:, g], minlength=len(core.sites)) @ steps)
        j = int(rng.choice(len(share), p=share / share.sum()))
        f, s, sigma = channels[j]
        a = min(int(np.searchsorted(core.directions[sigma], rng.random())), RC.DIRECTIONS - 1)
        u = np.polynomial.legendre.leggauss(RC.DIRECTIONS)[0][a]
        across = WAVE * np.sqrt(1 - u * u) * site.r[rows()]
        orders = np.arange(int(np.ceil(across.max())) + 12)
        q = np.arange(0, len(here), 6)                             # the Bessel functions change over 0.1 um, so that every sixth point is enough for their weights
        w = jv(orders[:, None], across[None, np.minimum(q + 3, len(here) - 1)]) ** 2 @ np.add.reduceat(here[:, g], q) * np.where(orders > 0, 2.0, 1.0)
        m = int(rng.choice(orders, p=w / w.sum()))
        J = jv(m, across)
        new = np.zeros_like(psi)
        kick = np.array([q["kick"][s, a].T for q in core.sites])
        new[:, f] = np.sqrt(np.interp(site.r[rows()], core.radii, steps[:, j]))[:, None] * J[:, None] * site.apply(kick, psi[:, g], first, last)
        before = np.sum(np.interp(site.r[rows()], core.radii, steps[:, j]) * J ** 2 * here[:, g])
        size = np.sum(np.abs(new) ** 2)
        if rng.random() * before > size:
            return None
        L = max(abs(L + (m if rng.random() < 0.5 else -m)), 1)
        return new / np.sqrt(size)

    def beside():
        """at the end of a pulse, at most one photon that the atom scatters from Raman beams close to the line, as in core.raman_cooling.follow: its recoil along the fiber and the sublevel in which it leaves the atom. False for a recoil above
        the levels kept"""
        nonlocal photons, middle
        psi = real_times(B, c.reshape(len(e), -1)).reshape(-1, G, N)
        beam = np.interp(site.r[rows()], core.radii, [q["beam"] for q in core.sites])
        each = beam @ np.sum(np.abs(psi) ** 2, axis=2) * core.scattered.sum(axis=1)
        if rng.random() >= each.sum():
            return True
        g = int(rng.choice(G, p=each / each.sum()))
        f = int(rng.choice(G, p=core.scattered[g] / core.scattered[g].sum()))
        a, s = min(int(np.searchsorted(core.directions[True], rng.random())), RC.DIRECTIONS - 1), int(rng.choice((1, -1)))
        new = np.zeros_like(psi)
        new[:, f] = np.sqrt(beam)[:, None] * site.apply(np.array([q["kick"][s, a].T for q in core.sites]), psi[:, g], first, last)
        size = np.sum(np.abs(new) ** 2)
        if rng.random() * float(beam @ np.sum(np.abs(psi[:, g]) ** 2, axis=1)) > size:
            return False
        middle, photons = float(np.sum(np.abs(c) ** 2 * e[:, None, None]) / np.sum(np.abs(c) ** 2)), photons + 1
        expand(new / np.sqrt(size), 1)
        return True

    middle = 0.0
    while times:
        kind, what = cycle[k % len(cycle)]
        k += 1
        for step in site.pulses[what] if kind == "pulse" else [None] * max(int(round(what / dt)), 1):
            psi, above, alive = at_points(), site.E[rows()] - site.E[rows()][:, [ref]], True
            half = np.exp(-0.5j * above * dt)[:, None, :]
            if step is not None:
                psi[:, some] *= half
                psi[:, pair] = site.apply(step, psi[:, pair].reshape(len(psi), 2 * N), first, last).reshape(-1, 2, N)
                psi[:, some] *= half
                alive = back(psi)
            else:
                shots, middle = 0, float(np.sum(np.abs(c) ** 2 * e[:, None, None]) / np.sum(np.abs(c) ** 2))
                if np.sum(site.rate[rows()] * np.sum(np.abs(psi) ** 2, axis=2)) * dt < 0.2 * (norm - threshold) / norm:          # no photon within this step
                    psi[:, some] *= (np.exp(-0.5 * site.rate[rows()] * dt)[:, :, None] * np.exp(-1j * above * dt)[:, None, :])[:, some]
                    norm *= float(np.sum(np.abs(psi) ** 2))
                    alive = back(psi / np.sqrt(np.sum(np.abs(psi) ** 2)))
                    psi = None
                if psi is not None:
                    fade, stay = np.exp(-0.5 * site.rate[rows()] * RC.SUBSTEP_US)[:, :, None], np.exp(-1j * above * RC.SUBSTEP_US)[:, None, :]
                size = np.sum(np.abs(psi) ** 2) if psi is not None else 1.0
                for _ in range(int(round(dt / RC.SUBSTEP_US)) if psi is not None else 0):
                    psi *= fade * stay
                    now = np.sum(np.abs(psi) ** 2)
                    if norm * now / size < threshold:              # the photon of this waiting time
                        psi = jump(psi)
                        photons, shots, threshold, norm = photons + 1, shots + 1, rng.random(), 1.0
                        if psi is None:
                            alive = False
                            break
                        size = 1.0
                if alive and psi is not None:
                    norm *= np.sum(np.abs(psi) ** 2) / size
                    if shots:
                        expand(psi, shots)
                        c *= np.exp(-0.5j * e * dt)[:, None, None]
                    else:
                        alive = back(psi / np.sqrt(np.sum(np.abs(psi) ** 2)))
            t += dt
            while times and t >= times[0] - 1e-6:
                p = np.sum(np.abs(c) ** 2, axis=(0, 1))
                out.append(float(p @ ladder / p.sum()) if alive else np.nan)
                times.pop(0)
            if not alive:
                return dict(n=out + [np.nan] * len(times), photons=photons, home=np.nan, cut=cut, L=L)
            if not times:
                break
        if kind == "pulse" and core.scattered is not None and times and not beside():
            return dict(n=out + [np.nan] * len(times), photons=photons, home=np.nan, cut=cut, L=L)
    p = np.sum(np.abs(c) ** 2, axis=(0, 2))
    return dict(n=out, photons=photons, home=float(p[home] / p.sum()), cut=cut, L=L)
