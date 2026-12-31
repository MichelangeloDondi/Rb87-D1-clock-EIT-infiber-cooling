"""The coherence of a pair of ground sublevels in the lattice, and the share of a stored light pulse that it returns (chapter 39).

A light pulse under electromagnetically induced transparency writes the coherence of the two sublevels into every atom. Both beams have the profile of the guided mode, so that their ratio, and with it the
stored amplitude, is the same at every distance from the axis. After the time t the atom j returns it into the guided mode with the product of both amplitudes at its place, which is the profile
p(r_j(t)) of core.trap, and with the phase that its coherence has collected. The returned share of the pulse, relative to a pulse returned at once, is

    R(t) = | <p(r_j(t)) exp(i phi_j(t)) M_j(t)> |^2 / <p(r_j(0))>^2,        phi_j(t) = 2 pi int_0^t delta(r_j(t')) dt',                              (1)

with the mean over the atoms. delta(r) is the light shift of the transition between the two sublevels at the depth that the atom experiences, from the whole ground-level Hamiltonian of core.structure with the
polarizability of each sublevel (core.ground_shift), in a field B along the fiber (pair_shift). Circular lattice light of the degree A adds a field that acts on the electron alone, not on the nucleus. For the clock
pair this difference leaves a shift at the clock field, where a real field has none.

M_j(t) is the overlap of the axial motion with itself after the kick by the two photons. For light that runs in the same direction the kick is that of the ground splitting and M = 1. For light that runs
in opposite directions it is dk = 2 k, and an atom in the axial level n of a harmonic site of the frequency omega_z and the zero-point spread x_0 has

    M_n(t) = exp[-q / 2 - i l_0 l sin theta] L_n[q],        q = l_0^2 + l^2 - 2 l_0 l cos theta,        l = dk x_0(r_j(t)),        theta = int_0^t omega_z(r_j(t')) dt',                     (2)

with L_n the Laguerre polynomial and l_0 the value of l at the time of the writing. The atom keeps its level while the site changes along the orbit, since omega_z changes slowly. The formula is the
expectation of the two displacements of the oscillator, that of the writing and that of the reading.

A field that differs along the cloud adds a phase to each atom, with the slope of the transition in the light that the atom experiences (slope_curve). The offsets of the field are independent and normal, so
that their mean over each atom is exact: a factor exp(-s^2 / 2), with s the rms phase of this atom.

The atoms move on the orbits of the final cloud: the start of core.orbits with the axial level that each atom keeps, in the force of its Eq. (2)."""
from functools import lru_cache

import numpy as np
from scipy.special import eval_laguerre

import config
from . import cloud, constants as k, ground_shift, motion as MO, orbits as OB, parameters as par, structure, trap

STEP_US, STORE_US = 1.0, 10.0                                      # the step of the orbits, and the interval at which a phase is added


def pair_shift(pair, B_G, U_MHz, circular=0.0, wavelength_nm=None):
    """the light shift (kHz) of the transition from pair[0] to pair[1], (F, m) each, at the local depth U/h = U_MHz in the field B_G along the fiber, in lattice light of a wavelength (nm, that of the
    lattice by default) with the degree of circular polarization circular, positive for sigma+ about the fiber axis"""
    nm = config.TRAP_WAVELENGTH_NM if wavelength_nm is None else float(wavelength_nm)
    p, out = k.LEVELS["5S1/2"], []
    for depth in (U_MHz, 0.0):
        H = p["A_MHz"] * structure.IJ + k.MU_B_MHZ_PER_G * B_G * (p["g_J"] * structure.JZ + k.G_I * structure.IZ) - depth * ground_shift.operator(nm, float(circular))
        w, v = np.linalg.eigh(H)
        # each sublevel by its overlap with the coupled state of its name
        out.append([w[int(np.argmax((structure.COUPLED[:, structure.STATES.index(s)] @ v) ** 2))] for s in pair])
    return 1e3 * ((out[0][1] - out[0][0]) - (out[1][1] - out[1][0]))


def field_slope(pair, B_G, step_G=1e-3):
    """the change of the transition with the field along the fiber (kHz/G), without light"""
    def nu(b):
        w, v = np.linalg.eigh(structure.hamiltonian("5S1/2", b, 0.0))
        e = [w[int(np.argmax((structure.COUPLED[:, structure.STATES.index(s)] @ v) ** 2))] for s in pair]
        return e[1] - e[0]
    return 1e3 * (nu(B_G + step_G) - nu(B_G - step_G)) / (2 * step_G)


@lru_cache(maxsize=None)
def shift_curve(pair, B_G, circular=0.0, points=41):
    """polynomial of pair_shift (kHz) in the local depth over that on the axis, of the fourth order"""
    p, U = np.linspace(0, 1, points), trap.depth_MHz()
    y = np.array([pair_shift(pair, B_G, q * U, circular) for q in p])
    c = np.polynomial.polynomial.polyfit(p, y, 4)
    assert np.abs(np.polynomial.polynomial.polyval(p, c) - y).max() < 1e-3 * max(np.abs(y).max(), 1e-3)
    return c


@lru_cache(maxsize=None)
def slope_curve(pair, B_G, circular=0.0, step_G=1e-2):
    """polynomial of the change of the whole transition with the field (kHz/G) in the local depth over that on the axis: that of the free atom and that of the light shift"""
    c = (shift_curve(pair, B_G + step_G, circular) - shift_curve(pair, B_G - step_G, circular)) / (2 * step_G)
    c[0] += field_slope(pair, B_G)
    return c


def thermal_atoms(start, count, seed=39, T_uK=None):
    """positions (um) and velocities (um/us) across the core of count atoms drawn at random from the population of core.cloud (Eqs. (1) and (2) there), and the generator of the random numbers. T_uK is the
    temperature across the core, by default that of the start"""
    rng, (T, T_ax) = np.random.default_rng(seed), par.STARTS[start]
    T = T if T_uK is None else float(T_uK)
    cut, U = cloud.cut_radius_um(), trap.depth_uK()
    grid = np.linspace(0.0, cut, 401)
    P = np.array([r * np.exp(-float(cloud.radial_potential_uK(r)) / T) * cloud.kept_fraction(r, T) * float(cloud.axial_weight(r, T_ax)) for r in grid])
    steps = np.concatenate([[0.0], np.cumsum(0.5 * (P[1:] + P[:-1]))])
    r = np.interp(rng.random(count), steps / steps[-1], grid)
    # the velocities of the atoms that the population holds (core.cloud, Eq. (1)), by rejection
    vel, V = np.zeros((count, 2)), cloud.radial_potential_uK(r)
    left, sigma = np.arange(count), np.sqrt(k.KB * T * 1e-6 / k.MASS)          # um/us = m/s
    kinetic = 0.5 * k.MASS / k.KB * 1e6                        # of a velocity squared (m/s)^2, in uK
    while len(left):
        v = sigma * rng.standard_normal((len(left), 2))        # radial and azimuthal
        good = (kinetic * (v[:, 0] ** 2 + (1 - (r[left] / cut) ** 2) * v[:, 1] ** 2) <= cloud.radial_potential_uK(cut) - V[left]) & (kinetic * (v ** 2).sum(axis=1) < U - V[left])
        vel[left[good]] = v[good]
        left = left[~good]
    angle = 2 * np.pi * rng.random(count)
    c, s_ = np.cos(angle), np.sin(angle)
    pos, vel = np.stack([r * c, r * s_], axis=1), np.stack([vel[:, 0] * c - vel[:, 1] * s_, vel[:, 0] * s_ + vel[:, 1] * c], axis=1)
    return pos, vel, rng


class Orbits:
    """the distance from the axis (um) of count atoms at the times STORE_US apart. The atoms are drawn at random from the population of core.cloud, thermal across the core at the temperature of the start or at
    T_uK, and keep their axial level (levels, one for each atom, one number for all, or None for the thermal levels of the start). The light is written after settle_us, when the orbits have forgotten the
    start"""

    def __init__(self, start, count, time_us, levels=0, seed=39, settle_us=1000.0, T_uK=None):
        pos, vel, rng = thermal_atoms(start, count, seed, T_uK)
        self.weights = np.full(count, 1.0 / count)
        if levels is None:                                         # the thermal axial levels of the start
            levels = np.array([rng.choice(len(q), p=q / q.sum()) for q in (MO.thermal(MO.Lattice(config.TRAP_POWER_W * float(trap.profile(x))), min(OB.LEVELS, MO.Lattice(config.TRAP_POWER_W * float(trap.profile(x))).bound), par.STARTS[start][1]) for x in np.hypot(pos[:, 0], pos[:, 1]))])
        self.levels = np.array(np.broadcast_to(np.asarray(levels, int), (count,)))
        radii, _, _, S = OB.axial_table()
        S = S[:, np.minimum(self.levels, S.shape[1] - 1)]          # radii x atoms: the expectation of the depth operator in the level of each atom
        col, step = np.arange(S.shape[1]), radii[1] - radii[0]
        assert np.allclose(np.diff(radii), step)

        def depth(r):
            g = np.clip((r / step).astype(int), 0, len(radii) - 2)
            f = np.clip(r / step - g, 0.0, 1.0)
            return (1 - f) * S[g, col] + f * S[g + 1, col]
        every, settle, steps = int(round(STORE_US / STEP_US)), int(round(settle_us / STEP_US)), int(round(time_us / STEP_US))
        R = np.empty((steps // every + 1, len(pos)), np.float32)
        D = np.empty_like(R)
        r = np.hypot(pos[:, 0], pos[:, 1])
        d = depth(r)
        acc = OB.acceleration(pos, d)
        for i in range(settle + steps + 1):
            if i >= settle and (i - settle) % every == 0:
                R[(i - settle) // every], D[(i - settle) // every] = r, d
            vel += 0.5 * STEP_US * acc
            pos += STEP_US * vel
            r = np.hypot(pos[:, 0], pos[:, 1])
            d = depth(r)
            acc = OB.acceleration(pos, d)
            vel += 0.5 * STEP_US * acc
        self.r_um, self.times_us = R, STORE_US * np.arange(len(R))
        self.profile = np.asarray(trap.profile(R), np.float32)
        self.seen = self.profile * (1 - D)                         # the depth at the atom, over that on the axis
        self.at_once = float(np.mean(self.profile @ self.weights)) ** 2          # the denominator of Eq. (1). The distribution of the orbits is stationary, so that the mean over all times has less noise than the start

    def phases(self, pair, B_G, circular=0.0):
        """phi_j(t) of Eq. (1), times x atoms (rad)"""
        return self._collected(shift_curve(pair, B_G, circular))

    def _collected(self, curve_kHz):
        """the phases (rad), times x atoms, that a shift collects along the orbits. curve_kHz is its polynomial in the local depth"""
        rate = 2 * np.pi * 1e-3 * np.polynomial.polynomial.polyval(self.seen, curve_kHz)          # rad/us
        return np.vstack([np.zeros(rate.shape[1]), np.cumsum(0.5 * (rate[1:] + rate[:-1]) * STORE_US, axis=0)])

    def axial_kicks(self, wavelength_nm):
        """l of Eq. (2), times x atoms, for light of this wavelength from both sides"""
        w = 2 * np.pi * 1e3 * trap.axial_frequency_kHz()
        return 4 * np.pi / (wavelength_nm * 1e-9) * np.sqrt(k.HBAR / (2 * k.MASS * w)) * np.maximum(self.profile, 0.02) ** -0.25

    def formula(self, l, theta):
        """M_j(t) of Eq. (2) from l and theta, times x atoms each"""
        q = l[0] ** 2 + l ** 2 - 2 * l[0] * l * np.cos(theta)
        return np.exp(-0.5 * q - 1j * l[0] * l * np.sin(theta)) * eval_laguerre(self.levels[None, :], q)

    def overlap(self, wavelength_nm):
        """M_j(t) of Eq. (2) for light of this wavelength from both sides"""
        w = 2 * np.pi * 1e3 * trap.axial_frequency_kHz()
        theta = np.vstack([np.zeros(self.profile.shape[1]), np.cumsum(0.5 * (np.sqrt(self.profile[1:]) + np.sqrt(self.profile[:-1])) * w * STORE_US * 1e-6, axis=0)])
        return self.formula(self.axial_kicks(wavelength_nm), theta)

    def amplitude(self, pair, B_G, circular=0.0, opposite_nm=None, spread_mG=0.0):
        """the mean over the atoms in the numerator of Eq. (1), before its modulus is taken. spread_mG is the rms spread of the field along the cloud"""
        a = self.profile * np.exp(1j * self.phases(pair, B_G, circular))
        if opposite_nm:
            a = a * self.overlap(opposite_nm)
        if spread_mG:
            a = a * np.exp(-0.5 * (1e-3 * spread_mG * self._collected(slope_curve(pair, B_G, circular))) ** 2)
        return a @ self.weights

    def returned(self, *args, **kwargs):
        """R(t) of Eq. (1), with the arguments of amplitude"""
        return np.abs(self.amplitude(*args, **kwargs)) ** 2 / self.at_once

    def without(self, share):
        """leaves out the share of the atoms with the widest orbits, the first that a cooling loses, and returns self"""
        far = np.argsort(-self.r_um.max(axis=0))[:int(round(share * len(self.weights)))]
        self.weights = self.weights.copy()
        self.weights[far] = 0.0
        self.weights /= self.weights.sum()
        self.at_once = float(np.mean(self.profile @ self.weights)) ** 2
        return self


    def echoed(self, pair, B_G, times_us, pulses=1, circular=0.0, wrong=0.0):
        """R of Eq. (1) after each of the times when pulses pi pulses, at (2 j - 1) / 2 N of the storage time, exchange the two sublevels in every atom, so that the phase of the next interval counts with the
        opposite sign. A pulse that leaves the share wrong of each atom behind keeps the amplitude 1 - wrong"""
        P, out = self.phases(pair, B_G, circular), []

        def at(t):
            i = min(int(t / STORE_US), len(self.times_us) - 2)
            f = t / STORE_US - i
            return (1 - f) * P[i] + f * P[i + 1]
        for t in times_us:
            edges = [0.0] + [t * (2 * j - 1) / (2 * pulses) for j in range(1, pulses + 1)] + [t]
            phi = sum((-1) ** j * (at(edges[j + 1]) - at(edges[j])) for j in range(len(edges) - 1))
            a = self.profile[int(round(t / STORE_US))] * np.exp(1j * phi)
            out.append(float(np.abs(a @ self.weights) ** 2 / self.at_once * (1 - wrong) ** (2 * pulses)))
        return np.array(out)


NOISE = 0.012                                                      # of the light that 2000 atoms return, from their finite number


def smooth_fall(times, R, noise=NOISE, first_us=20.0):
    """(times, returned light) of the smooth falling curve through the light of a finite number of atoms, from first_us on"""
    from . import curves
    t, R = np.asarray(times, float), np.asarray(R, float)
    keep = t >= first_us
    return curves.fit(t[keep], R[keep], np.full(int(keep.sum()), noise), "falling", True)[:2]


def falls_to(times, R, level=np.exp(-1)):
    """the first time at which R falls to the level of its value at the start of its slow decay, linear between the points, or nan"""
    k_ = np.nonzero(R <= level * R[0])[0]
    if not len(k_):
        return np.nan
    i = k_[0]
    return float(times[i - 1] + (times[i] - times[i - 1]) * (R[i - 1] - level * R[0]) / (R[i - 1] - R[i]))
