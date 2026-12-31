"""Light in two guided modes of the core, for the clouds of chapter 19.

The other chapters take every beam in the LP01 mode J0(u01 r / a) of the core. Here a share s of the power of a beam travels in the LP02 mode, whose radial symmetry is that
of the model. The field at the distance r from the axis, over that of the LP01 mode on the axis at the same power, is

    e(r, phi) = (1 - s)^1/2 J0(u01 r / a) + s^1/2 |J1(u01) / J1(u02)| exp(i phi) J0(u02 r / a).                                                  (1)

The two modes have different propagation constants, so that the phase phi grows along the fiber and returns after the beat length

    L = 4 pi k a^2 / (u02^2 - u01^2),                                                                                                             (2)

with k the wave number. A cloud longer than L holds sites at every phase. The two lattice beams are taken with the same |e|, so that the depth of a site is U |e(r, phi)|^2 and
its axial frequency omega_z |e(r, phi)|. The Rabi frequencies of the cooling light follow the |e| of its own share and phase. The returned light, whose tones run along -z, can have a share and a phase of its own.

guided() gives this light to the model in one process: it stands in for the profile of core.trap, the radial potential of core.orbits and the sites of core.cloud. GuidedCloud
holds the atoms: at every phase of the lattice they are thermal in its potential, and the population is that of core.cloud, the bound atoms whose orbits stay inside the
cut. evaluate() is core.ensemble.evaluate for this light, with one batch of atoms for each pair of phases."""
import json
import os
from contextlib import contextmanager
from copy import copy
from dataclasses import dataclass, replace
from functools import lru_cache
from itertools import permutations

import numpy as np
from scipy.integrate import trapezoid
from scipy.optimize import brentq, minimize_scalar
from scipy.special import erfinv, j0, j1, jn_zeros
from scipy.stats import qmc

import config
from . import cloud, constants as C, ensemble as EN, keep, level_rates as LR, motion as MO, orbits as OB, parameters as par, trajectories as TR, trap

U02 = 5.520078110286311                    # second zero of J0
DARK = 1e-3                                # the least intensity of the light of a Part
FIELD = abs(j1(trap.U01) / j1(U02))        # the field on the axis of the LP02 mode over that of the LP01 mode, at the same power


def beat_length_mm(wavelength_nm):
    """Eq. (2)"""
    return 4 * np.pi * 2 * np.pi / (wavelength_nm * 1e-9) * (trap.core_radius_um() * 1e-6) ** 2 / (U02 ** 2 - trap.U01 ** 2) * 1e3


def share_of_gaussian(waist_um):
    """the power that a Gaussian beam of the 1/e^2 radius waist_um, centered on the core, gives to the LP01 and to the LP02 mode"""
    a, r = trap.core_radius_um(), np.linspace(0.0, trap.core_radius_um(), 20001)
    inside = lambda f: trapezoid(f * r, r)
    g = np.exp(-(r / waist_um) ** 2)
    return tuple(float(inside(g * j0(u * r / a)) ** 2 / (0.25 * waist_um ** 2 * inside(j0(u * r / a) ** 2))) for u in (trap.U01, U02))


@dataclass(frozen=True)
class Two:
    """a beam with the share of its power in the LP02 mode, at the phase (rad) between the two modes, and with its power over that of the study"""
    share: float = 0.0
    phase: float = 0.0
    power: float = 1.0

    def _amplitudes(self):
        return np.sqrt(self.power * (1 - self.share)), np.sqrt(self.power * self.share) * FIELD * np.exp(1j * self.phase)

    def field(self, r_um):
        r, (b, c) = np.asarray(r_um, float) / trap.core_radius_um(), self._amplitudes()
        return b * j0(trap.U01 * r) + c * j0(U02 * r)

    def slope(self, r_um):
        a, (b, c) = trap.core_radius_um(), self._amplitudes()
        r = np.asarray(r_um, float) / a
        return -(b * trap.U01 * j1(trap.U01 * r) + c * U02 * j1(U02 * r)) / a

    def profile(self, r_um):
        """the intensity over that of the LP01 mode on the axis at the same power"""
        r = np.asarray(r_um, float)
        return np.where(r < trap.core_radius_um(), np.abs(self.field(r)) ** 2, 0.0)

    def gradient(self, r_um):
        """d profile / d r (1/um)"""
        return 2 * np.real(np.conj(self.field(r_um)) * self.slope(r_um))

    def curvature(self):
        """the second derivative of the profile on the axis (1/um^2)"""
        a, (b, c) = trap.core_radius_um(), self._amplitudes()
        e, d2 = b + c, -0.5 * (b * trap.U01 ** 2 + c * U02 ** 2) / a ** 2
        return float(2 * np.real(np.conj(e) * d2))


@dataclass(frozen=True)
class Several:
    """a beam in the modes LP0m, m = 1, 2, ..., with their amplitudes on the axis over that of the LP01 mode of the study, complex, so that they carry the phases of the modes"""
    amplitudes: tuple

    def _sum(self, r_um, function, power=0):
        r = np.asarray(r_um, float) / trap.core_radius_um()
        return sum(complex(a) * u ** power * function(u * r) for a, u in zip(self.amplitudes, jn_zeros(0, len(self.amplitudes))))

    def field(self, r_um):
        return self._sum(r_um, j0)

    def slope(self, r_um):
        return -self._sum(r_um, j1, 1) / trap.core_radius_um()

    profile, gradient = Two.profile, Two.gradient

    def curvature(self):
        """the second derivative of the profile on the axis (1/um^2)"""
        d2 = -0.5 * sum(complex(a) * u ** 2 for a, u in zip(self.amplitudes, jn_zeros(0, len(self.amplitudes)))) / trap.core_radius_um() ** 2
        return float(2 * np.real(np.conj(sum(map(complex, self.amplitudes))) * d2))


@dataclass(frozen=True)
class Crossed:
    """the lattice of two beams with different profiles. The depth of a site and the square of its axial frequency follow the product of the two fields. Where the fields differ by a tenth, this depth is right within a percent"""
    one: object
    two: object

    def profile(self, r_um):
        return np.sqrt(self.one.profile(r_um) * self.two.profile(r_um))

    def gradient(self, r_um):
        p, q = self.one.profile(r_um), self.two.profile(r_um)
        return (self.one.gradient(r_um) * q + p * self.two.gradient(r_um)) / (2 * np.sqrt(np.maximum(p * q, 1e-18)))

    def curvature(self):
        """the second derivative of the profile on the axis (1/um^2)"""
        p, q = float(self.one.profile(0.0)), float(self.two.profile(0.0))
        return (self.one.curvature() * q + p * self.two.curvature()) / (2 * np.sqrt(p * q))


def of_gaussian(radius_um, modes):
    """the fields on the axis of the modes LP0m, m = 1 to modes, that a centered Gaussian beam of the 1/e^2 radius radius_um excites at the end of the fiber, over that of the LP01 mode of the study at the same guided power.
    Their phases are equal there"""
    a, u = trap.core_radius_um(), jn_zeros(0, modes)
    r = np.linspace(0.0, a, 20001)
    g = np.exp(-(r / radius_um) ** 2)
    c = np.array([2 / (a * j1(v)) ** 2 * trapezoid(g * j0(v * r / a) * r, r) for v in u])
    return c / np.sqrt(np.sum((c * j1(u)) ** 2)) * abs(j1(u[0]))


@lru_cache(maxsize=None)
def of_iris(edge, over, modes, shift_mm=0.0, wavelength_nm=780.24):
    """the fields on the axis of the modes that the focus of a Gaussian beam excites when a round iris stands in front of the lens, as of_gaussian gives them. The rim of the iris is seen from the fiber end at an angle whose sine is
    edge / (k a), with a the radius of the core, and the beam is over times as wide as the iris. shift_mm moves the focus along the fiber"""
    a, u, k = trap.core_radius_um(), jn_zeros(0, modes), 2 * np.pi / (1e-9 * wavelength_nm)
    r, q = np.linspace(0.0, 1.0, 1501), np.linspace(0.0, edge, 1501)
    far = np.exp(-(q / (edge * over)) ** 2 - 1j * q ** 2 * 1e-3 * shift_mm / (2 * k * (1e-6 * a) ** 2))          # the field in the plane of the iris, which the lens turns into that of the focus
    near = trapezoid(j0(np.outer(r, q)) * far * q, q, axis=1)
    c = np.array([2 / j1(v) ** 2 * trapezoid(near * j0(v * r) * r, r) for v in u])
    return tuple(c / np.sqrt(np.sum(np.abs(c * j1(u)) ** 2)) * abs(j1(u[0])))


def through_iris(edge, over):
    """the share of the power of a Gaussian beam that reaches the LP01 mode when a round iris stands in front of the launch lens, with the arguments of of_iris"""
    r, q, w = np.linspace(0.0, 1.0, 1501), np.linspace(0.0, edge, 1501), edge * over          # the far field exp(-(q / w)^2) holds the power w^2 / 4
    near = trapezoid(j0(np.outer(r, q)) * np.exp(-(q / w) ** 2) * q, q, axis=1)
    return float((trapezoid(near * j0(trap.U01 * r) * r, r) * np.sqrt(2) / j1(trap.U01)) ** 2 / (0.25 * w ** 2))


def shares_of(fields):
    """the shares of the guided power in the modes LP0m whose fields on the axis are given"""
    return np.abs(np.array(fields) * j1(jn_zeros(0, len(fields))) / j1(trap.U01)) ** 2


def shares_of_gaussian(radius_um, modes):
    """the shares of the guided power of such a beam in its modes"""
    return shares_of(of_gaussian(radius_um, modes))


def further(light, wavelength_nm, way_mm):
    """a light in several modes after a further way_mm in the fiber. The modes run apart, each with its own propagation constant"""
    a, u, k = 1e-6 * trap.core_radius_um(), jn_zeros(0, len(light.amplitudes)), 2 * np.pi / (1e-9 * wavelength_nm)
    return Several(tuple(complex(v) for v in np.array(light.amplitudes) * np.exp(-1j * (u ** 2 - u[0] ** 2) * 1e-3 * way_mm / (2 * k * a ** 2))))


def inside(radius_um, modes, wavelength_nm, way_mm):
    """the light of such a beam at the distance way_mm from the end where it enters"""
    return further(Several(tuple(of_gaussian(radius_um, modes))), wavelength_nm, way_mm)


@lru_cache(maxsize=None)
def _free_space(modes, wavelength_nm, way_mm):
    """what a way in free space makes of each mode at the end of the fiber, as amplitudes of the modes at unit power. The Hankel transform of a mode is that of a Bessel function that ends at the wall"""
    q, u, k = np.linspace(1e-6, 120.0, 60001), jn_zeros(0, modes), 2 * np.pi / (1e-9 * wavelength_nm)          # q is the transverse wave number times the radius of the core
    f = np.sqrt(2) * u[:, None] * np.sign(j1(u))[:, None] * j0(q) / (u[:, None] ** 2 - q ** 2)
    return (f * q * (q[1] - q[0]) * np.exp(-1j * q ** 2 * 1e-3 * way_mm / (2 * k * (1e-6 * trap.core_radius_um()) ** 2))) @ f.T


def image(light, wavelength_nm, shift_mm=0.0):
    """(what the image of the end of the fiber on itself excites in it, at the same guided power, and the share of the light that stays guided). Lenses and a mirror bring the light back that leaves the fiber, with every mode at its own
    phase, and its focus lies shift_mm from the end. In first order a shift turns the phases of the modes as a longer fiber does, and does not mix them, since they vanish at the wall"""
    u = jn_zeros(0, len(light.amplitudes))
    unit = np.abs(j1(u)) / j1(u[0])                                # the field of a mode on the axis times this is its amplitude at unit power
    c = _free_space(len(u), wavelength_nm, shift_mm) @ (np.array(light.amplitudes) * unit)
    before, after = float(np.sum(np.abs(np.array(light.amplitudes) * unit) ** 2)), float(np.sum(np.abs(c) ** 2))
    return Several(tuple(complex(v) for v in c / unit * np.sqrt(before / after))), after / before


@dataclass(frozen=True)
class Fundamental:
    """light in an LP01 mode whose field vanishes at the distance a_um from the axis, as intense on the axis as that of the study"""
    a_um: float

    def profile(self, r_um):
        r = np.asarray(r_um, float)
        return np.where(r < self.a_um, j0(trap.U01 * r / self.a_um) ** 2, 0.0)


@dataclass(frozen=True)
class Part:
    """the light between two distances from the axis (um), such as the lobe of an LP02 mode. Elsewhere it is as weak as DARK, so that an atom that gets there is lost"""
    light: object
    inner_um: float
    outer_um: float

    def _inside(self, r_um):
        r = np.asarray(r_um, float)
        return (r >= self.inner_um) & (r <= self.outer_um)

    def profile(self, r_um):
        return np.maximum(np.where(self._inside(r_um), self.light.profile(r_um), 0.0), DARK)

    def gradient(self, r_um):
        return np.where(self._inside(r_um) & (self.light.profile(r_um) > DARK), self.light.gradient(r_um), 0.0)

    def curvature(self):
        return self.light.curvature()


def node_um(light):
    """the distance from the axis of the darkest ring of a beam mostly in the LP02 mode, between its lobe and its ring"""
    a = trap.core_radius_um()
    return float(minimize_scalar(lambda r: float(light.profile(r)), bounds=(0.35 * a, 0.52 * a), method="bounded", options=dict(xatol=1e-6)).x)


def cut_radius_um(light):
    """the distance from the axis beyond which the lattice stays shallower than the cut of core.cloud, PROFILE_MIN of the LP01 mode on the axis"""
    r = np.linspace(0.0, 0.999 * trap.core_radius_um(), 4000)
    last = np.nonzero(light.profile(r) >= cloud.PROFILE_MIN)[0][-1]
    return brentq(lambda x: float(light.profile(x)) - cloud.PROFILE_MIN, r[last], r[last + 1])


class Only:
    """the profile of the returned light for the returned tones of these names. The other ones keep the profile of the forward beam, which shows what each tone contributes"""

    def __init__(self, light, names):
        self._light, self.names = light, tuple(names)

    def __getattr__(self, name):
        if name.startswith("__"):
            raise AttributeError(name)
        return getattr(self._light, name)


class Against:
    """the settings s with the amplitudes of the tones along -z multiplied by a factor, or of those of these names"""

    def __init__(self, s, factor, names=None):
        self._s, self._factor, self._names = s, factor, names

    def __getattr__(self, name):
        return getattr(self._s, name)

    def tones(self, *args, **more):
        tones, probe, control = self._s.tones(*args, **more)
        return [replace(t, rabi0_MHz=self._factor * t.rabi0_MHz) if t.direction < 0 and (self._names is None or t.name in self._names) else t for t in tones], probe, control


@contextmanager
def guided(lattice, cooling, returned=None):
    """the model of this process with the lattice beams and the cooling beams in the light of the first two arguments, and the tones along -z in that of the third one where it is given"""
    U, r_cut = trap.depth_uK(), cut_radius_um(lattice)
    potential = (lambda r: U * (1 - lattice.profile(r)), lambda r: -U * lattice.gradient(r), -U * lattice.curvature(), r_cut, trap.core_radius_um())

    class Site(cloud.Site):
        def __init__(self, *args, **more):
            super().__init__(*args, **more)
            self.light = float(cooling.profile(self.r_um))         # for build() and core.level_rates
            self.back = 1.0 if returned is None else float(np.sqrt(returned.profile(self.r_um) / max(self.light, 1e-12)))
            self.returned = getattr(returned, "names", None)       # the names of the tones that have it, of an Only

        def build(self, s, N=None, nodes=None):
            depth, self.p = self.p, self.light                     # core.cloud.Site scales the tones with p, which is that of the lattice elsewhere
            try:
                return super().build(s if returned is None else Against(s, self.back, self.returned), N, nodes)
            finally:
                self.p = depth

    wall = min(cloud.wall_radius_um(), getattr(lattice, "outer_um", np.inf))                  # an atom that leaves a Part is lost
    before = trap.profile, OB._POTENTIAL, OB.potential, cloud.Site, TR.wall_radius_um
    TR._SITES.clear()
    trap.profile, OB._POTENTIAL, OB.potential, cloud.Site, TR.wall_radius_um = lambda r_um, radius_um=None: lattice.profile(r_um), potential, lambda: potential, Site, lambda: wall
    try:
        yield r_cut
    finally:
        trap.profile, OB._POTENTIAL, OB.potential, cloud.Site, TR.wall_radius_um = before
        TR._SITES.clear()


@keep.kept("modes.py", *keep.SITE_SOURCES)
def _levels(levels):
    """the bound levels of a site against its depth over that of the axis of the LP01 mode, p: a table of p, and for each p the energies above the bottom of the potential (uK) of the
    lowest levels, infinite where the site binds fewer"""
    p, E = np.geomspace(5e-4, 2.5, 160), np.full((160, levels), np.inf)
    for i, q in enumerate(p):
        site = MO.Lattice(config.TRAP_POWER_W * float(q))
        m = min(levels, site.bound)
        E[i, :m] = site.absolute(m) * 1e3 / C.KHZ_PER_UK
    return p, E


def levels_at(p, levels):
    """the energies of _levels at the depths p, linear in p^1/2 between the depths of the table that bind the level"""
    table, E = _levels(levels)
    x = np.clip(np.sqrt(np.asarray(p, float)), np.sqrt(table[0]), np.sqrt(table[-1]) * (1 - 1e-12))
    i = np.clip(np.searchsorted(np.sqrt(table), x) - 1, 0, len(table) - 2)
    f = ((x - np.sqrt(table[i])) / (np.sqrt(table[i + 1]) - np.sqrt(table[i])))[:, None]
    with np.errstate(invalid="ignore"):
        return np.where(np.isfinite(E[i]), (1 - f) * np.where(np.isfinite(E[i]), E[i], 0.0) + f * E[i + 1], np.inf)


def sample(lattice, count, levels, seed, start="default"):
    """count atoms of the population of core.cloud in this lattice: positions and velocities in the plane of the core (um, um/us), axial levels, and the share of the thermal
    distribution in the core that the population keeps. The points of a scrambled Sobol sequence take the place of independent random numbers"""
    T_r, T_ax = par.STARTS[start]
    U, r_cut, r_wall = trap.depth_uK(), cut_radius_um(lattice), cloud.wall_radius_um()
    V = lambda r: U * (1 - lattice.profile(r))
    grid = np.linspace(0.0, r_wall, 801)
    axial = np.exp(-levels_at(lattice.profile(grid), levels) / T_ax).sum(axis=1)                        # the partition function A(r) of core.cloud
    weight = grid * np.exp(-V(grid) / T_r) * axial
    cdf = np.concatenate([[0.0], np.cumsum(0.5 * (weight[1:] + weight[:-1]) * np.diff(grid))])
    u = qmc.Sobol(5, seed=np.random.default_rng(seed)).random(2 ** int(np.ceil(np.log2(8 * count))))
    normal = lambda x: np.sqrt(2) * erfinv(2 * np.clip(x, 1e-12, 1 - 1e-12) - 1)
    r = np.interp(u[:, 0] * cdf[-1], cdf, grid)
    v = np.sqrt(T_r / OB.KIN) * np.column_stack([normal(u[:, 1]), normal(u[:, 2])])                      # radial and azimuthal, KIN v^2 = 2 E / k_B per direction
    E = V(r) + 0.5 * OB.KIN * np.sum(v ** 2, axis=1)
    kept = (r < r_cut) & (E < U) & (E <= V(r_cut) + 0.5 * OB.KIN * (r * v[:, 1] / r_cut) ** 2)
    take = np.nonzero(kept)[0][:count]
    if len(take) < count:
        raise ValueError("the sample keeps %d of the %d atoms asked for" % (len(take), count))
    turn = 2 * np.pi * u[take, 3]
    along, across = np.column_stack([np.cos(turn), np.sin(turn)]), np.column_stack([-np.sin(turn), np.cos(turn)])
    pos, vel = r[take, None] * along, v[take, :1] * along + v[take, 1:] * across
    P = np.exp(-levels_at(lattice.profile(r[take]), levels) / T_ax)
    level = np.minimum((np.cumsum(P, axis=1) < u[take, 4:5] * P.sum(axis=1, keepdims=True)).sum(axis=1), (P > 0).sum(axis=1) - 1)
    return pos, vel, level, float(kept.mean())


@dataclass(frozen=True)
class Photograph:
    """the light of a photograph of the guided 1064 nm light: the mean over the angle of the rounded logistic hexagon fitted to it (docs/APPARATUS.md), at the power of the
    LP01 mode that the other profiles have. r0 is the inscribed radius at half the height, s the width of the edge and kappa the rounding of the corners"""
    r0_um: float
    s_um: float
    kappa: float

    def _shape(self, r_um):
        """the mean over the angle of the intensity over its height, from one of the twelve equal sectors"""
        t = (np.arange(64) + 0.5) / 64 * np.pi / 6
        r = np.atleast_1d(np.asarray(r_um, float))[:, None]
        x, y = r * np.cos(t), r * np.sin(t)                                          # a vertex along x: the side gives the distance x cos 30 + y sin 30
        side, beta = np.sqrt(3) / 2 * x + 0.5 * y, 2 * (1 - self.kappa) / np.sqrt(3)
        corner = r ** 2 / np.maximum(beta * x + np.sqrt(np.maximum((self.kappa * r) ** 2 - (beta * y) ** 2, 0.0)), 1e-12)
        d = np.where(y < 0.5 * self.kappa * side, corner, side)
        return np.mean(1 / (1 + np.exp((d - self.r0_um) / self.s_um)), axis=1)

    def _height(self):
        a = trap.core_radius_um()
        r = np.linspace(0.0, 3 * a, 3001)
        return np.pi * a ** 2 * j1(trap.U01) ** 2 / (2 * np.pi * trapezoid(self._shape(r) * r, r))

    def profile(self, r_um):
        r = np.asarray(r_um, float)
        q = self._height() * self._shape(np.ravel(r)).reshape(r.shape)
        return np.where(r < trap.core_radius_um(), q, 0.0)

    def gradient(self, r_um, h=1e-3):
        r = np.asarray(r_um, float)
        q = np.ravel(r)
        return (self._height() * (self._shape(q + h) - self._shape(np.abs(q - h))) / (2 * h)).reshape(r.shape)

    def curvature(self, h=0.05):
        return float(2 * self._height() * (self._shape(h) - self._shape(0.0))[0] / h ** 2)


def photograph(name="6.5W__20"):
    """the fit stored with the photograph images/apparatus/profiles/NAME.png"""
    with open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "images", "apparatus", "profiles", name + "_widths.json"), encoding="utf-8") as fh:
        q = json.load(fh)["logistic_hexagon"]
    return Photograph(q["r0_um"], q["s_um"], q["kappa"])


def difference(share, phase=np.pi, name="6.5W__20"):
    """the rms difference over the core between a photograph and the light of two modes scaled to it, relative to the rms of the photograph"""
    r = np.linspace(0.0, cloud.wall_radius_um(), 491)
    p, q = photograph(name).profile(r), Two(share, phase).profile(r)
    q = q * np.sum(r * q * p) / np.sum(r * q * q)
    return float(np.sqrt(np.sum(r * (q - p) ** 2) / np.sum(r * p * p)))


def match(name="6.5W__20", phase=np.pi):
    """the share of the LP02 mode whose light comes closest to a photograph at a phase of the two modes, with the difference there and that of the LP01 mode alone. The phase at the end
    of the fiber is not known. In antiphase the share is smallest, so that the default gives its lower limit"""
    best = minimize_scalar(lambda s: difference(s, phase, name), bounds=(1e-4, 0.05), method="bounded", options=dict(xatol=1e-6))
    return float(best.x), float(best.fun), difference(0.0, phase, name)


class GuidedCloud:
    """the atoms of the batches, one batch for each pair of phases, with the weight of each batch: the share of its thermal atoms that the population keeps"""

    def __init__(self, kept, each):
        self.weights = np.asarray(kept, float) / np.sum(kept)
        self.counts = np.full(len(kept), each)
        self.atom = np.repeat(np.arange(len(kept)), each)

    def __len__(self):
        return len(self.atom)

    contrast = TR.Cloud.contrast


COUPLED = {(1, 1): -0.40, (1, 2): 0.40, (1, 3): -0.10, (2, 1): 0.04, (2, 2): 0.08, (2, 3): -0.03, (3, 1): 0.05}          # the terms cos(k a) cos(l b) of <n> over its mean, for the phase a of the lattice and b of the cooling light, in the sets
                                                                   # of conditions of chapter 24 with more than 2 percent of the light in LP02. <n> is highest where the lattice is narrow and the cooling light wide


@lru_cache(maxsize=None)
def phases(count):
    """count pairs of phases (lattice, cooling light): the midpoints of count intervals of [0, pi], in which |e|^2 takes each of its values once, and a permutation of them. The two phases do not depend on each other, so that the mean of
    every cos(k a) cos(l b) should vanish. The permutation is the one for which these means change <n> least (COUPLED), of all of them for up to four pairs and of i -> i step + first for more. With more than 2 percent of the light in LP02
    four pairs give <n> within 4 percent of the mean over all phases, and eight within 3 percent"""
    mid, i = (np.arange(count) + 0.5) * np.pi / count, np.arange(count)
    ways = [np.array(q) for q in permutations(range(count))] if count <= 4 else [(i * step + first) % count for step in range(1, count) if np.gcd(step, count) == 1 for first in range(count)]

    def error(way):
        part = [size * float(np.mean(np.cos(k * mid) * np.cos(l * mid[way]))) for (k, l), size in COUPLED.items()]
        return round(abs(sum(part)) + 0.3 * float(np.sqrt(np.sum(np.square(part)))), 9)          # the second term for light whose terms have other sizes
    best = min(ways, key=error)
    return tuple((float(a), float(b)) for a, b in zip(mid, mid[best]))


def back_phases(count, seed=0):
    """count phases of the returned light, one for each pair of phases(): the midpoints of the same intervals in a random order, so that they do not follow those of the other beams"""
    return [float(v) for v in np.random.default_rng([19, count, seed]).permutation((np.arange(count) + 0.5) * np.pi / count)]


def launched_phases(count, total, seed=0):
    """count triples of phases (lattice, forward cooling light, returned cooling light) at places spread evenly over a beat length. The two cooling beams run in opposite directions, so that the phases of their two modes have the
    same sum total at every atom. The launch of the light at the two ends of the fiber sets it. For total = 0 both beams have the same profile at every atom, and the mean over total is that of phases() with back_phases()"""
    turn = 2 * np.pi * (np.arange(count) + 0.5) / count
    lattice = np.random.default_rng([23, count, seed]).permutation((np.arange(count) + 0.5) * np.pi / count)
    return [(float(a), float(b), float(total - b)) for a, b in zip(lattice, turn)]


@lru_cache(maxsize=None)
def paths(lattice, start="default", count=12, atoms=128, levels=16, time_us=3000.0, step_us=0.5):
    """what core.level_rates.orbits gives in the LP01 mode, for a lattice of two modes: (radii, weights of the atoms, share of its time that each atom spends at each radius), and the share of the thermal atoms that the
    population keeps. Each of the atoms of sample() moves for time_us in the potential of the lattice"""
    pos, vel, _, kept = sample(lattice, atoms, levels, (19, atoms), start)
    U, radii, share = trap.depth_uK(), np.linspace(0.0, cut_radius_um(lattice), count), np.zeros((atoms, count))
    pull = lambda q: (U / OB.KIN * lattice.gradient(np.hypot(*q.T)) / np.maximum(np.hypot(*q.T), 1e-9))[:, None] * q
    a, steps, row = pull(pos), int(time_us / step_us), np.arange(atoms)
    for _ in range(steps):
        vel = vel + 0.5 * step_us * a
        pos = pos + step_us * vel
        a = pull(pos)
        vel = vel + 0.5 * step_us * a
        np.add.at(share, (row, np.minimum(np.rint(np.hypot(*pos.T) / radii[1]).astype(int), count - 1)), 1.0 / steps)
    return (radii, np.full(atoms, 1.0 / atoms), share), kept


def estimate_in(p, x, lights, start="default", levels=(1, 3, 8)):
    """<n> of core.level_rates averaged over the lights, a list of (lattice, forward cooling light, returned cooling light)"""
    out = []
    for lattice, cooling, returned in lights:
        with guided(lattice, cooling, returned):
            way, kept = paths(lattice, start)
            out.append((kept, LR.Estimate(p, x, start, pairs=levels, paths=way).mean()))
    w, n = np.array(out).T
    return float(w @ n / w.sum())


def estimate(p, x, share, pairs=5, start="default", levels=(1, 3, 8), returned=None, order=0):
    """<n> of core.level_rates with this share of the power of every beam in the LP02 mode, over pairs of phases of the two modes. The returned light has the share of the last argument where it is given"""
    return estimate_in(p, x, [(Two(share, a), Two(share, b), None if returned is None else Two(returned, c)) for (a, b), c in zip(phases(pairs), back_phases(pairs, order))], start, levels)


def _job(args):
    p, x, lattice, cooling, returned, numerics, each, times, seed, campaign, start, state = args
    with guided(lattice, cooling, returned):
        if callable(getattr(p, "partners", None)):                 # the atoms that share a site (core.collisions.Partners), in the light of this lattice
            p = copy(p)
            p.partners = p.partners()
        pos, vel, level, kept = sample(lattice, each, numerics["levels"], seed, start)
        states = EN.sublevels(state, each, campaign)
        seeds = [(17, *seed, i, TR.campaign_code(campaign)) for i in range(each)]
        job = (p, x, numerics, pos, vel, level, times, seeds, states)
        return kept, EN._job(job)


def evaluate(points, count, campaign, pool, numerics, batches=10, state=(1, -1), start="default", keep=False, order=0, total=None, draw=0):
    """the summary of core.ensemble of each point (problem, coordinates, share of the lattice beams, share of the cooling beams, and that of the returned light where it is another one), averaged over batches pairs of phases with
    count / batches atoms each. A share given as an object with the methods of Two is taken as it is, at every phase, and a function of the number of the batch gives the
    light of each batch. All the points hold the same random numbers, and order gives the order of the phases of the returned light. The atoms of the start depend on draw alone: two campaigns follow the same atoms with other photons. total is the sum of the phases of the two
    cooling beams for one launch (launched_phases)"""
    times, each, pairs = np.array([100.0, 300.0, 1e3, 2e3, 3e3, 5e3, 7e3, 1e4]), count // batches, phases(batches)
    light = lambda s, phase, k: s(k) if callable(s) else s if hasattr(s, "profile") else Two(float(s), phase if s else 0.0)
    back = back_phases(batches, order)
    if total is not None:
        pairs, back = zip(*[((a, b), c) for a, b, c in launched_phases(batches, total, order)])
    jobs = [(p, np.asarray(x, float), light(s, a, k), light(c, b, k), light(more[0], back[k], k) if more else None, numerics, each, times, (k + batches * draw,), campaign, start, state) for p, x, s, c, *more in points for k, (a, b) in enumerate(pairs)]
    parts, out = pool.map(_job, jobs, chunksize=1), []
    for i in range(len(points)):
        mine = parts[i * batches:(i + 1) * batches]
        cld = GuidedCloud([k for k, _ in mine], each)
        res = {key: np.concatenate([q[key] for _, q in mine], axis=-1 if key == "n" else 0) for key in mine[0][1] if key not in ("names", "cpu")}
        res["names"], res["cpu"] = mine[0][1]["names"], sum(q["cpu"] for _, q in mine)
        s = EN.summary(cld, res, times)
        s.update(times_us=times.tolist(), kept=[k for k, _ in mine], by_phase=[float(np.nanmean(q["window"])) for _, q in mine])
        out.append((s, cld, res) if keep else s)
    return out
