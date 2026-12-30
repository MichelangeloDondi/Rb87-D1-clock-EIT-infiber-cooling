"""Elastic collisions between the atoms of one site of the lattice, as random events of the quantum trajectories (chapter 23).

An atom shares its site with N partners in thermal equilibrium across the core. In a time step dt an atom at the distance r from the axis and at the velocity v collides with the probability

    P = sigma(E) g n(r) dt,        n(r) = N rho(r) / (2 pi^1/2 z_0(r)),        g = |v - v'|,        E = m g^2 / 4,                                               (1)

with rho(r) the density of a partner across the core, v' the velocity of a partner from the thermal distribution, and the axial density of two atoms in the axial ground level, whose
zero-point amplitude is z_0. The transverse motion is hot, k_B T_r >> hbar omega_z, so that the two atoms scatter as in free space, also along the axis. The direction of g after the
collision, the unit vector n, follows the differential cross section. The atom then has the transverse velocity and the axial kick

    v -> (v + v') / 2 + (g / 2) n_transverse,        psi -> exp(i k z) psi,        hbar k = (m g / 2) n_z.                                                        (2)

The cross section. Two identical bosons scatter in even partial waves alone. Below 1 mK the s and the d wave matter,

    f(chi) = sum_(l = 0, 2) (2l + 1) (exp(2 i eta_l) - 1) P_l(cos chi) / (i k),        sigma(E) = (8 pi / k^2) sum_l (2l + 1) sin^2 eta_l.                          (3)

phase_shifts() solves the radial Schroedinger equation for the van der Waals potential -C6 / r^6 with a repulsive core, whose radius sets the scattering length. C6 and the scattering
length of 87Rb are those of N. R. Thomas, N. Kjaergaard, P. S. Julienne, and A. C. Wilson, Phys. Rev. Lett. 93, 173201 (2004). The d wave has a shape resonance near 0.3 mK, where the cross
section is four times 8 pi a^2, as they found. The atoms of 85Rb collect in F = 2, m = 2 or -2. Two of them attract, with a = -443 a_0 [1 - 10.71 G / (B - 155.04 G)] for m = -2, as measured by N. R. Claussen,
S. J. J. M. F. Kokkelmans, S. T. Thompson, E. A. Donley, E. Hodby, and C. E. Wieman, Phys. Rev. A 67, 060701 (2003). For m = 2 the sign of the field turns. In the fields of the cooling this is -470 a_0 within 2 percent.
Their s wave then has no phase shift near 0.37 mK, a Ramsauer-Townsend minimum, and the cross section is small from 0.2 to 0.5 mK.

The partners stay in equilibrium at T_r, and only the atom that is followed changes."""
from functools import lru_cache

import numpy as np
from scipy.optimize import brentq
from scipy.special import eval_genlaguerre, gammaln, spherical_jn, spherical_yn

import config
from . import constants as C, trap

# C6 (E_h a_0^6) and the scattering length (a_0) of two atoms in the sublevel of the probe, and two core radii that hold one solution. Cesium: C. Chin et al., Phys. Rev. Lett. 85, 2717 (2000), and P. J. Leo et al., ibid., 2721
SPECIES = {87: (4707.0, 98.96, (20.05, 20.15)), 85: (4707.0, -470.0, (20.50, 20.60)), 133: (6860.0, 2440.0, (20.0, 20.012))}
C6_AU, LENGTH_A0, CORES_A0 = SPECIES[config.ISOTOPE]
HARTREE_UK = 4.3597447222071e-18 / C.KB * 1e6
MU_AU = 0.5 * C.MASS / 9.1093837015e-31                            # the reduced mass of two atoms in electron masses
ENERGIES_UK = np.concatenate([np.arange(2.0, 60.0, 8.0), np.arange(60.0, 700.0, 10.0), np.arange(700.0, 2001.0, 100.0)])
COSINES = np.linspace(-1.0, 1.0, 401)


def _wave(E_uK, l, core, end):
    """the radial wave function u and its slope at the distance end (a_0), by the Numerov method on grids that follow the local wavelength"""
    E = E_uK / HARTREE_UK
    well = lambda r: -C6_AU / r ** 6 * (1 - (core / r) ** 6)
    edges = [0.72 * core, 1.3 * core, 2 * core, 4 * core, 8 * core, 20 * core, end]
    value = slope = None
    for a, b in zip(edges[:-1], edges[1:]):
        k = np.sqrt(2 * MU_AU * (E + np.max(-well(np.linspace(a, b, 200)))))
        n = int(np.ceil((b - a) * k / 0.12)) + 8
        r, h = np.linspace(a, b, n + 1), (b - a) / n
        q = 2 * MU_AU * (E - well(r)) - l * (l + 1) / r ** 2
        w, u = 1 + h * h * q / 12, np.zeros(n + 1)
        u[0], u[1] = (0.0, 1e-20) if value is None else (value, value * (1 - h * h * q[0] / 2) + h * slope * (1 - h * h * q[0] / 6))
        for i in range(1, n):
            u[i + 1] = ((12 - 10 * w[i]) * u[i] - w[i - 1] * u[i - 1]) / w[i + 1]
            if abs(u[i + 1]) > 1e100:
                u /= 1e100
        value, slope = u[n], (u[n] - u[n - 1]) / h - h * (2 * q[n] * u[n] + q[n - 1] * u[n - 1]) / 6
    return value, slope


@lru_cache(maxsize=None)
def core_radius(low=CORES_A0[0], high=CORES_A0[1]):
    """the radius (a_0) of the repulsive core that gives the scattering length, between two values that hold one solution. The phase shifts below 1 mK do not depend on which"""
    def length(core):
        u, slope = _wave(0.0, 0, core, 3000.0)
        return 3000.0 - u / slope
    return brentq(lambda core: length(core) - LENGTH_A0, low, high, xtol=1e-9)


def phase_shifts(E_uK, core=None):
    """eta_0 and eta_2 at the collision energy E (uK), and the wave number k (1/a_0)"""
    k = np.sqrt(2 * MU_AU * E_uK / HARTREE_UK)
    end = max(1500.0, 60 / k)
    out = []
    for l in (0, 2):
        u, slope = _wave(E_uK, l, core or core_radius(), end)
        x, L = k * end, slope / u / k
        j, y, jp, yp = spherical_jn(l, x), spherical_yn(l, x), spherical_jn(l, x, derivative=True), spherical_yn(l, x, derivative=True)
        out.append(np.arctan2(L * x * j - j - x * jp, L * x * y - y - x * yp) % np.pi)
    return out[0], out[1], k


@lru_cache(maxsize=None)
def table():
    """sigma (um^2) and the cumulative distribution of cos(chi) at ENERGIES_UK"""
    sigma, cumulative = [], []
    for E in ENERGIES_UK:
        e0, e2, k = phase_shifts(E)
        sigma.append(8 * np.pi / k ** 2 * (np.sin(e0) ** 2 + 5 * np.sin(e2) ** 2) * (C.A0 * 1e6) ** 2)
        f = (np.exp(2j * e0) - 1) + 5 * (np.exp(2j * e2) - 1) * (1.5 * COSINES ** 2 - 0.5)
        p = np.cumsum(0.5 * (np.abs(f[1:]) ** 2 + np.abs(f[:-1]) ** 2))
        cumulative.append(np.concatenate([[0.0], p / p[-1]]))
    return np.array(sigma), np.array(cumulative)


def cross_section_um2(E_uK):
    return np.interp(E_uK, ENERGIES_UK, table()[0])


def deflect(v, w, c, turn):
    """a collision of two atoms with the transverse velocities v and w (um/us), whose relative velocity turns by the angle of the cosine c, about its old direction by the fraction turn of a
    circle: the new transverse velocities, and the axial velocity that the first atom gains and the second one loses"""
    g = v - w
    speed = np.hypot(g[0], g[1])
    s, e = np.sqrt(1 - c * c), g / speed
    across, along = s * np.sin(2 * np.pi * turn), s * np.cos(2 * np.pi * turn)
    half = 0.5 * speed * (c * e + across * np.array([-e[1], e[0]]))
    return 0.5 * (v + w) + half, 0.5 * (v + w) - half, 0.5 * speed * along


def _kicks(T_uK, z0_um, count):
    """the squares of the axial kicks of drawn collisions, in units of hbar / z0_um: the quanta that each one gives an atom of the ground level on average"""
    from . import motion as MO
    from .orbits import KIN
    z0 = z0_um or MO.LATTICE.eta_t / (2 * np.pi / (config.TRAP_WAVELENGTH_NM * 1e-3))
    rng, s = np.random.default_rng(23), np.sqrt(T_uK / KIN)
    v, w = s * rng.standard_normal((2, 2 * count, 2))
    speed = np.hypot(*(v - w).T)
    E = 0.25 * KIN * speed ** 2
    p = cross_section_um2(E) * speed
    drawn = rng.choice(len(E), size=count, p=p / p.sum())
    c = np.array([np.interp(q, table()[1][np.argmin(np.abs(ENERGIES_UK - E[i]))], COSINES) for q, i in zip(rng.random(count), drawn)])
    kick = np.array([deflect(v[i], w[i], x, q)[2] for i, x, q in zip(drawn, c, rng.random(count))])
    return (C.MASS * kick / C.HBAR * 1e-6 * z0) ** 2


def quanta(T_uK=config.STARTS["default"][0], z0_um=None, count=20000, levels=40):
    """the probability that a collision leaves an atom of the axial ground level in each axial level of a harmonic site with the zero-point amplitude z0_um (that of a site on the axis by default), when
    both atoms have the temperature T_uK across the core: the mean over drawn collisions of the Poisson distribution of the kick"""
    eta2 = _kicks(T_uK, z0_um, count)[:, None]
    each = np.exp(-eta2) * np.cumprod(np.hstack([np.ones((count, 1)), eta2 / np.arange(1, levels)]), axis=1)
    return each.mean(axis=0)


def after(T_uK=config.STARTS["default"][0], z0_um=None, count=4000, levels=60):
    """the matrix of the probabilities that a collision takes an atom from each axial level (column) to each one (row): |<m| exp(i k z) |n>|^2 of a harmonic site, the mean over drawn collisions. Its first column is quanta(). The
    highest level collects what goes beyond"""
    eta2, out = np.maximum(_kicks(T_uK, z0_um, count), 1e-300), np.zeros((levels, levels))
    for m in range(levels):
        for n in range(m + 1):
            out[m, n] = out[n, m] = np.mean(np.exp(-eta2 + (m - n) * np.log(eta2) + gammaln(n + 1) - gammaln(m + 1)) * eval_genlaguerre(n, m - n, eta2) ** 2)
    out[-1] += 1 - out.sum(axis=0)
    return out


def met(count=4000, rounds=200, start="default", atoms=None):
    """the collisions of an atom of the cloud with one partner in each millisecond: the mean over the thermal cloud and over drawn velocities of the partner. The zero-point amplitude follows the depth of the lattice at
    the distance of the atom from the axis. atoms gives the positions and the velocities of the cloud where core.modes.sample has drawn them. Without rounds the function returns the mean density of the partner at the
    atom (1/um^3)"""
    from . import ensemble as EN, motion as MO, orbits as OB
    P, z = Partners(1.0, config.STARTS[start][0]), MO.LATTICE.eta_t / (2 * np.pi / (config.TRAP_WAVELENGTH_NM * 1e-3))
    rng = np.random.default_rng(37)
    if atoms is None:
        cld = EN.cloud(count, "collisions", 24, start)
        w, vel, r = cld.weights[cld.atom] / cld.counts[cld.atom], np.array(cld.vel), np.hypot(*np.array(cld.pos).T)
    else:
        w, vel, r = np.ones(len(atoms[0])), np.array(atoms[1]), np.hypot(*np.array(atoms[0]).T)
    w, z0, out = w / w.sum(), z * trap.profile(r) ** -0.25, 0.0
    if not rounds:
        return float(np.sum(w * P.density(r) / (2 * np.sqrt(np.pi) * z0)))
    for _ in range(rounds):
        speed, angle = np.sqrt(-2 * P.T_uK / OB.KIN * np.log(1 - rng.random(len(r)))), 2 * np.pi * rng.random(len(r))
        g = np.hypot(vel[:, 0] - speed * np.cos(angle), vel[:, 1] - speed * np.sin(angle))
        out += 1e3 * np.sum(w * cross_section_um2(0.25 * OB.KIN * g ** 2) * g * P.density(r) / (2 * np.sqrt(np.pi) * z0)) / rounds
    return float(out)


class Partners:
    """the other atoms of a site: their number and their temperature across the core (uK). They have the velocities of the whole thermal distribution, or with bound those of the atoms that the lattice holds,
    whose energy lies below the edge of the site"""

    def __init__(self, number, T_uK=config.STARTS["default"][0], bound=False):
        from . import orbits as OB
        self.number, self.T_uK, self.bound = float(number), float(T_uK), bound
        self.r = np.linspace(0.0, trap.core_radius_um(), 2001)
        U = trap.depth_uK()
        V = np.minimum(OB._POTENTIAL[0](self.r), U)
        rho = np.exp(-V / self.T_uK) - np.exp(-U / self.T_uK)      # the bound part of the thermal distribution, integrated over the transverse velocities
        self.rho, self.left = rho / (np.sum(2 * np.pi * self.r * rho) * self.r[1]), np.exp((V - U) / self.T_uK)          # left: the share of the whole distribution that no site holds at each distance
        self.speed = np.sqrt(self.T_uK / OB.KIN)                   # the rms velocity of a partner along one direction, um/us

    def velocities(self, normal, r_um):
        """the transverse velocities (um/us) of partners at the distances r_um from pairs of normal random numbers"""
        v = self.speed * normal
        if self.bound:                                             # exp(-s^2 / 2) of a pair with the length s is uniform. The bound part of the distribution takes the values above left
            s2, left = np.sum(normal ** 2, axis=1), np.interp(r_um, self.r, self.left)
            v = v * np.sqrt(-2 * np.log(left + (1 - left) * np.exp(-0.5 * s2)) / np.maximum(s2, 1e-300))[:, None]
        return v

    def density(self, r_um):
        """rho(r), the density across the core of one partner (um^-2)"""
        return np.interp(r_um, self.r, self.rho)

    def rate(self, z0_um, heat=False):
        """the mean rate (1/us) at which an atom of the same distribution collides, with the zero-point amplitude z0_um. With heat, the mean axial energy (uK) that a collision gives
        each of the two atoms"""
        E = np.linspace(0.0, 14 * self.T_uK, 4001)[1:]             # the distribution of the collision energy in two dimensions, exp(-E / T) / T, times g ~ E^1/2
        w = np.exp(-E / self.T_uK) * np.sqrt(E) * cross_section_um2(E)
        if heat:
            sigma, cumulative = table()
            share = [np.sum(np.diff(c) * 0.5 * (1 - (0.5 * (COSINES[1:] + COSINES[:-1])) ** 2)) for c in cumulative]          # <n_z^2> about an axis across the fiber
            return float(np.sum(w * E * np.interp(E, ENERGIES_UK, share)) / np.sum(w) / 2)
        from . import orbits as OB
        g = np.sqrt(4 / OB.KIN) * np.sum(w) / np.sum(np.exp(-E / self.T_uK))          # <sigma g>, with E = m g^2 / 4
        mean = np.sum(2 * np.pi * self.r * self.rho ** 2) * self.r[1]
        return float(self.number * mean * g / (2 * np.sqrt(np.pi) * z0_um))


class CoolingPartners:
    """partners whose temperature follows a curve T(t) (us, uK), for a site in which every atom cools"""

    def __init__(self, number, times_us, T_uK, steps=60):
        self.times_us, self.T_uK = np.asarray(times_us, float), np.asarray(T_uK, float)
        self.grid = np.geomspace(self.T_uK.max(), self.T_uK.min(), steps)
        self.each = [Partners(number, T) for T in self.grid]

    def at(self, t_us):
        return self.each[int(np.argmin(np.abs(self.grid - np.interp(t_us, self.times_us, self.T_uK))))]


class Collisions:
    """the collisions of the atoms of one batch of trajectories with the partners of their sites. The random numbers come from one generator for the batch, the same ones for every
    number of partners"""

    def __init__(self, partners, seed):
        self.partners, self.rng, self.count, self.z0_um = partners, np.random.default_rng((23,) + tuple(int(q) for q in seed)), 0, None
        self.time_us, self.each = 0.0, None                        # the collisions of each trajectory

    def step(self, sites, psi, node, pos, vel, alive, dt, block=None):
        """one time step dt (us): the atoms that collide get a new axial state in psi and a new transverse velocity in vel. Returns the atoms that leave the levels kept"""
        from .orbits import KIN
        M, q = len(psi), self.partners.at(self.time_us) if hasattr(self.partners, "at") else self.partners
        self.time_us += dt
        self.each = np.zeros(M, int) if self.each is None else self.each
        if self.z0_um is None:                                     # the zero-point amplitude of each site, eta_t / k_t of core.motion.Lattice
            self.z0_um = np.array([nd["motion"].eta_t for nd in sites.nodes]) / (2 * np.pi / (config.TRAP_WAVELENGTH_NM * 1e-3))
        other = q.velocities(self.rng.standard_normal((M, 2)), np.hypot(pos[:, 0], pos[:, 1]))
        u, chi, turn, stay = self.rng.random((4, M))
        g = vel - other
        speed = np.hypot(g[:, 0], g[:, 1])
        E, z0 = 0.25 * KIN * speed ** 2, self.z0_um[node]
        P = q.number * cross_section_um2(E) * speed * q.density(np.hypot(pos[:, 0], pos[:, 1])) / (2 * np.sqrt(np.pi) * z0) * dt
        lost = []
        for k in np.nonzero(alive & (u < P))[0]:
            c = np.interp(chi[k], table()[1][np.argmin(np.abs(ENERGIES_UK - E[k]))], COSINES)          # the cosine of the angle from g
            after_v, _, kick = deflect(vel[k], other[k], c, turn[k])
            nd = sites.nodes[node[k]]
            Nj = nd["N"]
            A = nd["motion"].recoil(Nj, C.MASS * kick / C.HBAR * 1e-6 * z0[k])
            state = psi[k].reshape(-1, sites.N)
            new = np.zeros_like(state)
            new[:, :Nj] = state[:, :Nj] @ A.T
            before, after = np.sum(np.abs(state) ** 2), np.sum(np.abs(new) ** 2)
            if stay[k] * before > after:
                lost.append(k)
                continue
            psi[k] = (new * np.sqrt(before / after)).ravel()
            vel[k] = after_v
            self.count += 1
            self.each[k] += 1
        return lost
