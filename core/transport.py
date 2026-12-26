"""The loading of the moving lattice from the molasses and the transport of the atoms into the fiber, as classical trajectories, for chapter 20.

Above the tip of the fiber the two lattice beams are Gaussian beams with their waist w_0 at the tip, of radius w(z) = w_0 (1 + z^2 / z_R^2)^1/2 at the height z. Inside, at z < 0,
the lattice is the guided mode of core.trap. An atom at the distance r from the axis has the potential energy

    U(r, z, t) = -D(r, z) cos^2[theta(r, z) - k s(t)],      theta = k z + k r^2 / 2 R(z) - arctan(z / z_R),                                         (1)

with D the depth of the site, R(z) = z + z_R^2 / z the radius of the wavefronts and s(t) the displacement of the lattice, which the difference of the two frequencies sets.
Gravity acts along -z. The atoms start in the molasses, at its temperature and in the antinodes of the lattice at rest, and those of negative energy are captured. The lattice then
moves down and stops, so that every atom ends inside the fiber: at a constant acceleration up to the velocity v and with the same deceleration (ramp), with a smooth start and a smooth stop (glide), or along
one smooth curve (smooth).

A reflection of one lattice beam, of the amplitude rho relative to the beam and with the phase alpha, beats with both beams. The square of the cosine in (1) gains

    (rho / 2) [cos(2 theta - alpha) + cos(2 k s - alpha)].                                                                                        (2)

The first term is a lattice at rest. In the moving sites it shakes the atoms at the difference of the two frequencies. The second one changes the depth of every site at this frequency.

Lengths are in um, times in us, energies in uK (E / k_B), as in core.orbits: a speed of 1 um/us is 1 m/s."""
import numpy as np

import config
from . import constants as C, trap
from .orbits import ACC, KIN

K = 2 * np.pi / (config.TRAP_WAVELENGTH_NM * 1e-3)                 # 1/um
G = trap.STANDARD_GRAVITY * 1e-6                                   # um/us^2
W0 = config.MODE_RADIUS_UM
ZR = np.pi * W0 ** 2 / (config.TRAP_WAVELENGTH_NM * 1e-3)          # um
STEPS_PER_PERIOD = 25                                              # of the axial oscillation at the bottom of the deepest site that an atom has reached


def gaussian_depth_uK(power_W=config.TRAP_POWER_W):
    """the depth on the axis at the waist of two Gaussian beams of this power each"""
    a = trap.core_radius_um()
    return trap.depth_uK(power_W) * 2 * a ** 2 * float(trap.j1(trap.U01)) ** 2 / W0 ** 2


def depth(r, z, power_W=config.TRAP_POWER_W):
    """D(r, z) (uK) with its derivatives along r and z (uK/um)"""
    out = z > 0
    w2 = W0 ** 2 * (1 + (np.where(out, z, 0.0) / ZR) ** 2)
    D = gaussian_depth_uK(power_W) * W0 ** 2 / w2 * np.exp(-2 * r ** 2 / w2)
    Dr, Dz = -4 * r / w2 * D, D * (2 * r ** 2 / w2 - 1) / w2 * 2 * W0 ** 2 * z / ZR ** 2
    if not out.all():
        a = trap.core_radius_um()
        x, U = trap.U01 * np.minimum(r, a) / a, trap.depth_uK(power_W)
        inside = U * trap.j0(x) ** 2
        D, Dr, Dz = np.where(out, D, inside), np.where(out, Dr, -2 * U * trap.U01 / a * trap.j0(x) * trap.j1(x)), np.where(out, Dz, 0.0)
    return D, Dr, Dz


def phase(r, z):
    """theta(r, z) with its derivatives along r and z"""
    out = z > 0
    q = np.where(out, z, 0.0)
    curve = q / (q ** 2 + ZR ** 2)                                 # 1 / R(z)
    theta = K * z + 0.5 * K * r ** 2 * curve - np.arctan(q / ZR)
    return theta, K * r * curve, K + np.where(out, 0.5 * K * r ** 2 * (ZR ** 2 - q ** 2) / (q ** 2 + ZR ** 2) ** 2 - ZR / (q ** 2 + ZR ** 2), 0.0)


LOADING = ("late", "sites", "lattice")                             # of capture


def capture(count, height_um, sigma_um, T_uK, power_W=config.TRAP_POWER_W, seed=0, loading="sites"):
    """count captured atoms: positions (um) and velocities (um/us), as arrays count x 3, and the volume (um^3) of the molasses at its peak density that holds as many atoms as the
    lattice captures. The molasses has a Gaussian density of rms width sigma_um around height_um and its temperature T_uK everywhere. The atoms captured are those that it has within
    the beams with a negative energy. Three cases of loading differ in how far the molasses cools them in the lattice:

      late      not at all, since the lattice is switched on after it: the atoms are spread evenly along the lattice and across its beams
      sites     along the lattice: they are thermal within each site, and still spread evenly across the beams
      lattice   in every direction: they are thermal at T_uK in the whole potential at their height"""
    rng = np.random.default_rng((20, seed))
    pos, vel, tried, kept, volume = [], [], 0, 0, 0.0
    while kept < count:
        m = 100000
        z = height_um + sigma_um * rng.standard_normal(m)
        z = np.where(z > 0, z, height_um)
        reach = 1.6 * W0 * np.sqrt(1 + (z / ZR) ** 2)              # beyond it the lattice holds nothing at these temperatures
        r = reach * np.sqrt(rng.random(m))
        D = depth(r, z, power_W)[0]
        x = np.zeros(m)                                            # the phase from the antinode, with the density exp(-D sin^2 x / T)
        left = np.arange(m)
        while len(left):
            try_ = np.pi * (rng.random(len(left)) - 0.5)
            ok = (rng.random(len(left)) < np.exp(-D[left] * np.sin(try_) ** 2 / T_uK)) | (loading == "late")
            x[left[ok]] = try_[ok]
            left = left[~ok]
        v = np.sqrt(T_uK / KIN) * rng.standard_normal((m, 3))
        weight = reach ** 2 * (-D * np.cos(x) ** 2 + 0.5 * KIN * np.sum(v ** 2, axis=1) < 0)
        volume += np.sqrt(2 * np.pi) * sigma_um * np.pi * np.sum(weight)
        tried += m
        accept = np.nonzero(rng.random(m) * weight.max() < weight)[0][:count - kept]
        r, z, x, v, reach = r[accept], z[accept], x[accept], v[accept], reach[accept]
        if loading == "lattice":                                   # the atoms of each height again, thermal in the whole potential there
            top, left = depth(np.zeros(len(z)), z, power_W)[0], np.arange(len(z))
            while len(left):
                q, y = reach[left] * np.sqrt(rng.random(len(left))), np.pi * (rng.random(len(left)) - 0.5)
                u = np.sqrt(T_uK / KIN) * rng.standard_normal((len(left), 3))
                U = -depth(q, z[left], power_W)[0] * np.cos(y) ** 2
                ok = (rng.random(len(left)) < np.exp(-(U + top[left]) / T_uK)) & (U + 0.5 * KIN * np.sum(u ** 2, axis=1) < 0)
                r[left[ok]], x[left[ok]], v[left[ok]] = q[ok], y[ok], u[ok]
                left = left[~ok]
        theta = phase(r, z)[0]
        z = z + (np.pi * np.rint(theta / np.pi) - theta + x) / K   # the nearest antinode of the wavefront through (r, z), and the atom at the phase x from it
        a = 2 * np.pi * rng.random(len(z))
        pos.append(np.column_stack([r * np.cos(a), r * np.sin(a), z]))
        vel.append(v)
        kept += len(z)
    return np.concatenate(pos), np.concatenate(vel), volume / tried


def ramp(distance_um, v, a):
    """the displacement of the lattice s(t) (um, negative) and the end of the ramp (us): from rest at the acceleration a (um/us^2) to the speed v (um/us) and back to rest"""
    v = min(v, np.sqrt(distance_um * a))
    t1 = v / a
    t2 = (distance_um - v * t1) / v
    end = 2 * t1 + t2

    def s(t):
        t = min(max(t, 0.0), end)
        if t < t1:
            return -0.5 * a * t ** 2
        if t < t1 + t2:
            return -(0.5 * v * t1 + v * (t - t1))
        return -(distance_um - 0.5 * a * (end - t) ** 2)
    return s, end


def glide(distance_um, v, start_us, stop_us):
    """the displacement of the lattice s(t) (um, negative) and the end of the motion (us): the speed rises to v (um/us) along half a cosine within start_us and falls to zero in the same way within stop_us"""
    end = distance_um / v + 0.5 * (start_us + stop_us)
    way = lambda t, T: 0.5 * v * (t - T / np.pi * np.sin(np.pi * t / T))          # within a start of the length T

    def s(t):
        t = min(max(t, 0.0), end)
        if t < start_us:
            return -way(t, start_us)
        if t < end - stop_us:
            return -(0.5 * v * start_us + v * (t - start_us))
        return -(distance_um - way(end - t, stop_us))
    return s, end


def smooth(distance_um, end_us):
    """the displacement of the lattice s(t) (um, negative) and the end of the motion (us) along one polynomial of fifth order, whose velocity and acceleration vanish at both ends"""
    def s(t):
        x = min(max(t / end_us, 0.0), 1.0)
        return -distance_um * x ** 3 * (10 - 15 * x + 6 * x ** 2)
    return s, end_us


def acceleration(pos, s, power_W, stray=None):
    x, y, z = pos.T
    r = np.sqrt(x * x + y * y) + 1e-9
    D, Dr, Dz = depth(r, z, power_W)
    th, tr, tz = phase(r, z)
    c, d = np.cos(th - K * s) ** 2, -np.sin(2 * (th - K * s))      # the square of the cosine and its derivative with the phase
    if stray:                                                      # Eq. (2)
        rho, alpha = stray
        c, d = c + 0.5 * rho * (np.cos(2 * th - alpha) + np.cos(2 * K * s - alpha)), d - rho * np.sin(2 * th - alpha)
    fr, fz = Dr * c + D * d * tr, Dz * c + D * d * tz              # the force -dU/dr, -dU/dz (uK/um)
    return np.column_stack([ACC * fr * x / r, ACC * fr * y / r, ACC * fz - G])


def carry(pos, vel, motion, power_W=config.TRAP_POWER_W, hold_us=0.0, stray=None, watch=None, every=1000):
    """the atoms after a motion of the lattice, s(t) and its end from ramp(), glide() or smooth(), and a hold: positions, velocities, and whether each is trapped in the fiber. An atom is lost when its energy in
    the frame of the lattice is positive, when it reaches the wall of the core inside the fiber, or when it stays above the tip. The power of each beam is a number or a function of s, and
    stray = (rho, alpha) a reflection of one beam (Eq. 2). watch(t, positions) is called every so many steps"""
    from . import cloud
    s, end = motion
    power = power_W if callable(power_W) else (lambda _: power_W)
    pos, vel, wall = pos.copy(), vel.copy(), cloud.wall_radius_um()
    alive = np.ones(len(pos), bool)
    t, acc, n = 0.0, acceleration(pos, 0.0, power(0.0), stray), 0
    while t < end + hold_us:
        if n % 200 == 0:                                           # the step follows the deepest site reached, and the atoms that hit the wall are taken out
            r = np.hypot(pos[:, 0], pos[:, 1])
            alive &= ~((pos[:, 2] < 0) & (r > wall)) & (np.abs(vel).max(axis=1) < 21)
            low = max(float(pos[alive, 2].min()) if alive.any() else 0.0, 0.0)
            wz = K * np.sqrt(2 * gaussian_depth_uK(power(s(t))) / (1 + (max(low - 250.0, 0.0) / ZR) ** 2) * ACC)
            dt = 2 * np.pi / wz / STEPS_PER_PERIOD
        if watch is not None and n % every == 0:
            watch(t, pos)
        n += 1
        vel += 0.5 * dt * acc
        pos += dt * vel
        t += dt
        acc = acceleration(pos, s(t), power(s(t)), stray)
        vel += 0.5 * dt * acc
    r = np.hypot(pos[:, 0], pos[:, 1])
    D = depth(r, pos[:, 2], power(s(t)))[0]
    E = 0.5 * KIN * np.sum(vel ** 2, axis=1) - D * np.cos(phase(r, pos[:, 2])[0] - K * s(t)) ** 2
    return pos, vel, alive & (pos[:, 2] < 0) & (r < wall) & (E < 0), dict(time_us=t, steps=n)


def energies(pos, vel, s, power_W=config.TRAP_POWER_W):
    """for each atom (uK): kinetic, the kinetic energy across the axis, whose mean is k_B T_r; axial, the energy of the axial motion above the bottom of its site, whose mean is
    k_B T_z of a harmonic site; radial, the kinetic energy across the axis with the potential energy V(r) of the fiber; and followed, whether the atom belongs to the population of
    core.cloud, the radially bound atoms whose orbits stay inside the cut"""
    from . import cloud
    r = np.hypot(pos[:, 0], pos[:, 1])
    D = depth(r, pos[:, 2], power_W)[0]
    kinetic = 0.5 * KIN * np.sum(vel[:, :2] ** 2, axis=1)
    axial = 0.5 * KIN * vel[:, 2] ** 2 + D * np.sin(phase(r, pos[:, 2])[0] - K * s) ** 2
    U, r_cut = trap.depth_uK(power_W), cloud.cut_radius_um()
    V = lambda q: U * (1 - trap.profile(q))
    L = (pos[:, 0] * vel[:, 1] - pos[:, 1] * vel[:, 0])
    radial = kinetic + V(r)
    return dict(kinetic=kinetic, axial=axial, radial=radial, followed=(r < r_cut) & (radial < U) & (radial <= V(r_cut) + 0.5 * KIN * (L / r_cut) ** 2))


def quanta(axial, D):
    """the axial level of atoms of the energy axial (uK) above the bottom of a site of the depth D (uK): the integer part of the action of the motion over h. The action of a harmonic site is axial / nu, and
    the anharmonic one is larger by (4 / pi) times the integral of cos^2(x) / (1 - m sin^2(x))^1/2 from 0 to pi / 2, with m = axial / D"""
    axial, D = np.asarray(axial, float), np.asarray(D, float)
    x, m = np.pi * (np.arange(200) + 0.5) / 400, np.clip(axial / D, 0.0, 1 - 1e-6)[..., None]
    one = C.H / C.KB * 1e12 * K / (2 * np.pi) * np.sqrt(2 * D * ACC)                     # h nu (uK)
    return np.floor(axial / one * 2 * np.mean(np.cos(x) ** 2 / np.sqrt(1 - m * np.sin(x) ** 2), axis=-1)).astype(int)
