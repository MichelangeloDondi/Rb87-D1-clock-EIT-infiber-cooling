"""The radial motion of the atoms, from chapter 9 on: every atom of the cloud moves on its own orbit across the core, and its axial cooling
follows the site where it is.

Time scales. The radial potential V(r) = U (1 - p(r)) of the guided mode (core.trap) gives radial periods of 0.15 to 0.25 ms. Over such a time
the axial levels, a hundred times faster, follow the local site adiabatically, each keeping its index n; the internal state is pumped into
the local dark state at the rate gamma_+, between about 40 and 400 per ms from the edge of the cloud to the axis, and follows the local
fields; and the axial cooling, at one to a few per ms, is neither much faster nor much slower than the radial motion. Each atom is therefore
quasi-static: at every instant it cools as an atom at rest at its present radius would, and its mean axial occupation obeys

    d<n>/dt = -w(r, e) e,    e = <n> - n_s(r),                                                                                  (1)

with n_s(r) the stationary <n> of the site at r and w(r, e) the rate at which that site relaxes an excess e of <n> over n_s(r). Averaging the
generators of the sites over the orbit would instead let the internal state follow the mean of fields that it follows one by one.

The radial force, the same in chapters 9 and 10. An atom at the distance r with the axial state psi has the energy V(r) + <psi|H_ax(r)|psi>.
V(r) = U (1 - p(r)) is the bottom of the local site, the light shift of the ground state by the lattice, counted once; H_ax(r) is the axial
Hamiltonian of the site from its bottom, p_z^2 / 2m + U(r) S(z), with the local depth U(r) = U p(r) and the depth operator S(z) of
core.motion, and its eigenvalues E_n(r) are the absolute energies of the axial levels, zero-point energy E_0(r) included, from one eigensolve
(core.motion.Lattice.absolute). The force is that of Hellmann and Feynman with the axial state held fixed,

    F = -V'(r) - U'(r) <psi|S|psi> = -V'(r) (1 - <psi|S|psi>),                                                                   (2)

since U'(r) = -V'(r); for an axial level it is -d(V + E_n)/dr, and the axial energy, whose levels lie closer where the site is shallower,
pushes the atom outwards. This chapter closes Eq. (2) with the populations p_n of the thermal start of the site where the atom begins, held
fixed along its motion, <S> = sum_n p_n S_nn(r): the levels follow the site adiabatically, and the populations are not updated as the atom
cools, which is the approximation of chapter 9; a level that the site no longer binds keeps the S_nn of its last bound radius. The force is then
conservative, each atom moves on an orbit of its own, periodic in r, and an atom whose orbit reaches the wall of the core is lost when it
reaches it. Chapter 10 (core.trajectories) evaluates Eq. (2) with the axial state of each trajectory. Neither chapter includes the curvature
of the potential of the excited state, which the lattice repels, nor the optical forces of the 795 nm light. The start is that of core.cloud:
the atoms of the loaded cloud on the orbits of V alone, each weighted with the axial partition function A(r) at its starting radius.

The local quantities. At each of RADII radii from the axis to the wall of the core, which the orbits of Eq. (2) can reach, local() solves the
master equation of chapter 8 for an atom at rest there, on LEVELS axial levels (fewer where the site keeps fewer), from the start of chapter
8. Its relaxation, marched in time with a Krylov space of core.lindblad for each span of the curve (relaxation), or computed in the whole
space of the density matrices where the site keeps at most seven levels (exact_curve), gives w = -(d<n>/dt) / e along the curve <n>(t) as a
function of the excess, from where the excess first falls to where it
reaches FLOOR of its initial value, so that Eq. (1) reproduces the relaxation of an atom at rest, including its departures from a single
exponential; below that, and for an atom below n_s(r), w is the rate at the smallest excess tabulated. The fraction of atoms lost, recoiled
above the bound levels, is the integral of the outgoing flux, which is never negative; it gives in the same way the local loss rate at the
same excess. Between the radii, n_s and the rates are interpolated
linearly. The axial populations of an atom are those of the atom at rest at the same <n>: along the curve of its site between n_s and the
start, a mixture of the stationary distribution with the ground level below n_s, and the thermal distribution of its <n> above the start of
the site (an atom from the edge of the cloud passing the axis). Its internal populations, which hardly vary across the core, are those of
the atom at rest at its present radius at the same time.

The orbits. In the plane of the core an orbit of radial energy E and angular momentum L oscillates in r between the turning points of
V(r) + L^2 / 2 m r^2, with the radial period T_r(E, L). The phase-space volume is 2 pi T_r(E, L) dE dL, so that the thermal cloud has the density
exp(-E / k_B T_r) T_r(E, L) in (E, L), and in E alone exp(-E / k_B T_r) times the area where V < E. The atoms are those of the population
of core.cloud, the same in chapters 8 to 10: every orbit below the depth of the trap that stays inside the cut, where the local depth falls
to cloud.PROFILE_MIN of its value on the axis. Below the energy V(r_cut) every orbit does; above it, up to the depth, the orbits whose
angular momentum keeps the effective potential at the cut above their energy. thermal_orbits() integrates them with ENERGIES and OUTER
Gauss-Legendre energies below and above V(r_cut) and MOMENTA angular momenta at each, and the fraction of the thermal distribution that the
population leaves out is reported. Each atom starts at a phase of its orbit uniform in time, PHASES per orbit, with the thermal axial
distribution of the site there (start_levels), and carries the weight of its orbit times the axial weight A(r) of core.cloud at its starting
radius, so that the cloud starts with the distribution of Eq. (2) of core.cloud. From its starting position and velocity each atom then
moves in the force of Eq. (2) (atom_orbits, velocity Verlet steps of FINE_US), and Eq. (1) is integrated along its own orbit with
exponential steps of STEP_US. <n> of the cloud is the mean over the atoms still trapped.
"""
import copy
from functools import lru_cache
import numpy as np
import scipy.linalg as sla
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq, minimize_scalar
from scipy.special import j0, j1
import config
from . import cloud, constants as C, d1, keep, lindblad as LB, motion as MO, parameters as par, threelevel as T, trap

RADII = 19                          # radii of the local quantities, uniform from the axis to the wall, 1.36 um apart
LEVELS = 32                         # axial levels of the local master equation, the start included: with them <n> of the cloud after 10 ms
                                    # and stationary lie within 1 percent of their values with every bound level of each site (46 on the axis)
ENERGIES, MOMENTA = 8, 4            # Gauss-Legendre orbits in the radial energy below V(r_cut) and in the angular momentum
OUTER = 4                           # Gauss-Legendre energies above V(r_cut), of the orbits that stay inside the cut
PHASES = 16                         # starting phases of each orbit, uniform in time
STEP_US = 2.5                       # time step of Eq. (1)
SAMPLES = 512                       # points of each orbit over one radial period
FINE_US = 0.2                       # time step of the velocity Verlet integration of the orbits in the force of Eq. (2)
FORCE = "start"                     # Eq. (2) closed with the thermal start of each atom; None: the force of V alone
TABLE_POINTS = 257                  # radii of the table of the axial levels of Eq. (2), uniform from the axis to the wall, 0.09 um apart
SHIFT_US = 1.0e3                    # shift of the Krylov space of the stationary state and the slowest rates (core.manifold.SHIFT_US)
CURVE_TOL = 1e-5                    # largest difference of the populations of the curve, relative to its trace, from KRYLOV_CHECK fewer vectors
FALL_TOL = 1e-3                     # largest fall of the fraction lost along a relaxation curve, relative to its largest value until then,
LOST_FLOOR = CURVE_TOL              # beyond an absolute CURVE_TOL. The fraction lost is one minus the trace of the kept levels, so it is
                                    # resolved only to the tolerance of the populations. The start of each span carries their error, and its
                                    # smallest eigenvalue reaches -8e-5 of the trace near the axis. The fraction lost then falls by up to 1.5e-7
                                    # at the optimum of chapter 9 and 1.4e-6 at a point of its scans, in spaces that agree with 6 fewer vectors
                                    # within 1e-8, an error common to both. Projecting each start onto the density matrices removes the falls
                                    # but adds up to 1e-3 to the trace
CURVE_GROWTH = 4                    # the largest Krylov space of a span that keeps a single time, in units of the dimension m
CURVE_LAST_TOL = 1e-4               # the largest difference of the populations accepted at a single time in that space, where
                                    # CURVE_TOL fails at outer radii: 1.5e-5 with 2m vectors at 1.87 ms, 1.1e-5 with 4m at 1.47 ms
SETTLE_MAX_US = 50.0                # the longest coherent transient after the light is switched on, during which an atom follows its start
CURVE_US = np.geomspace(1.0, 1.0e5, 241)          # times of the local relaxation curves
TRACE_TOL = 1e-2                    # the largest departure from one of the trace of the levels plus the fraction lost, at every time of a
                                    # span: far above the errors accumulated along the curves of the maps (below 1e-3), and far below the
                                    # values of a space whose projected generator grows, which a closed space is not compared to reject
CURVE_HALVINGS = 6                  # the step to a time of the curve that no space keeps is halved up to this many times, the state
                                    # advancing by internal steps of that length on spaces built at each: at the wall of the core in the
                                    # corner (6, 5) of chapter 9's map the space of 90 vectors grows over a step of 106 us at 2.26 ms
EXACT_DIM = 1764                    # the largest density matrix (stored entries) whose curve is computed in the whole space (exact_curve):
                                    # seven axial levels, the two outer radii of the core. At the corner (6, 5) of chapter 9's map the marched
                                    # curves there miss the trace plus the fraction lost by 2e-4 and 3e-4, the whole space by 6e-9 and 3e-8,
                                    # in about the same time; ten levels (3600 entries) would take several times longer than the marched curve
EXACT_CHECK_US = (1.0e5,)           # the times at which the exponential of the whole generator checks exact_curve: the last one, where the
                                    # error of the expansion in eigenvectors grows most (5e-9 at the wall, 1e-11 at 100 us)
EXACT_TOL = 1e-6                    # the largest difference of exact_curve from that exponential, in the populations relative to the trace
                                    # and in the fraction lost, and the largest departure from one of the trace plus the fraction lost
EXCESS = np.geomspace(1e-8, 1e2, 2001)            # the excesses at which w and the loss rate are tabulated
FLOOR = 1e-4                        # the tables follow the relaxation down to this fraction of the initial excess
OCCUPATIONS = np.concatenate([[0.0], np.geomspace(1e-6, 30.0, 400)])   # the <n> at which the axial populations are tabulated
LONG_US = 6.0e4                     # the time after which the cloud is in its periodic stationary state
EXAMPLE_US = np.arange(5.0, 2000.0 + 1e-9, 5.0)   # the times at which three example orbits are followed
KIN = C.MASS / C.KB * 1e6           # twice the kinetic energy (uK) of a speed of 1 m/s, that is 1 um/us
ACC = C.KB / C.MASS * 1e-6          # the acceleration (um/us^2) of a force of 1 uK/um; KIN ACC = 1


# the orbits ----------------------------------------------------------------------------------------------------------------------------------
def potential():
    """the radial potential V(r) = U (1 - p(r)) (uK) and dV/dr (uK/um) with r in um, V''(0), the radius of the cut, where
    p(r) = cloud.PROFILE_MIN, and the radius of the core"""
    U, a = trap.depth_uK(), trap.core_radius_um()
    k = trap.U01 / a
    V = lambda r: U * (1 - j0(k * r) ** 2)
    dV = lambda r: 2 * U * k * j0(k * r) * j1(k * r)
    r_cut = brentq(lambda r: j0(k * r) ** 2 - cloud.PROFILE_MIN, 0.0, a)
    return V, dV, U * k * k, r_cut, a


def cut_radius_um():
    return potential()[3]


_POTENTIAL = potential()


def orbit(E_uK, ell, samples=SAMPLES):
    """the orbit of radial energy E_uK (uK) and angular momentum ell per unit mass (um^2/us): its radial period (us) and the distance r (um)
    from the axis at samples times uniform over one period, from the outer turning point"""
    period, sol = motion(E_uK, ell)
    x, z = sol.sol(np.arange(samples) * period / samples)[:2]
    return period, np.hypot(x, z)


def motion(E_uK, ell):
    """the orbit of radial energy E_uK (uK) and angular momentum ell per unit mass (um^2/us), integrated in the plane of the core, where an
    orbit through the axis is regular, from the outer turning point: its radial period (us) and the dense solution (x, z, v_x, v_z) in um
    and um/us"""
    V, dV, curv, _, a = potential()
    r_E = brentq(lambda r: V(r) - E_uK, 0.0, a)
    if ell > 0:
        Veff = lambda r: V(r) + 0.5 * KIN * (ell / r) ** 2
        r_c = minimize_scalar(Veff, bounds=(1e-6 * r_E, r_E), method="bounded", options=dict(xatol=1e-10 * r_E)).x
        r_max = brentq(lambda r: Veff(r) - E_uK, r_c, r_E) if Veff(r_c) < E_uK else r_c
    else:
        r_max = r_E

    def f(t, y):
        x, z, vx, vz = y
        r = np.hypot(x, z)
        g = ACC * (dV(r) / r if r > 1e-12 else curv)
        return [vx, vz, -g * x, -g * z]
    turn = lambda t, y: y[0] * y[2] + y[1] * y[3] if t > 0 else -1.0       # r dr/dt, which falls through zero at the outer turning point
    turn.direction, turn.terminal = -1.0, True
    half = np.pi / np.sqrt(ACC * curv)                                       # the radial period of the harmonic orbits
    sol = solve_ivp(f, (0.0, 20 * half), [r_max, 0.0, 0.0, ell / r_max], events=turn, dense_output=True, method="DOP853", rtol=1e-10,
                    atol=1e-10 * r_max, max_step=0.01 * half)
    return float(sol.t_events[0][0]), sol


@lru_cache(maxsize=None)
def thermal_orbits(T_uK, energies=ENERGIES, momenta=MOMENTA, outer=OUTER):
    """the orbits of the population of core.cloud, those below the depth that stay inside the cut, for the radial temperature T_uK: a list of
    dicts (E_uK, ell the angular momentum over that of the circular orbit of E, L the angular momentum per unit mass in um^2/us, period_us,
    r_um at SAMPLES times over the period, r_min_um, r_max_um, weight, with the weights normalized over these orbits); and, without the axial
    weight of core.cloud, the fractions of the thermal distribution inside the core, up to its wall, of core.cloud.left_out (kept, unbound,
    beyond), with quadrature, the integral of the orbits over that of Eq. (1) of core.cloud in position, one within their accuracy.

    In the units of the density r_E^2 exp(-E / k_B T) of the energies below V(r_cut), whose orbits all stay inside the cut, the energies
    from V(r_cut) to the depth carry (2/pi) exp(-E / k_B T) times the integral of T_r over the angular momenta of the orbits that stay inside
    the cut, from L = r_cut (2 (E - V(r_cut)) / m)^1/2, where the effective potential at the cut equals E, to the circular orbit: below
    V(r_cut), where this interval starts at zero, the two agree, since the integral of T_r over |L| up to the circular orbit is pi r_E^2 / 2"""
    V, dV, _, r_cut, a = potential()
    U, E_cut = trap.depth_uK(), V(r_cut)
    r_of = lambda E: brentq(lambda r: V(r) - E, 0.0, a)
    dens = lambda E: r_of(E) ** 2 * np.exp(-E / T_uK)          # the density of states of energy E is the area where V < E
    u, wu = np.polynomial.legendre.leggauss(momenta)

    def shell(e, low, top):
        """the orbits of energy e with |L| from low to the circular orbit, whose radius lies below top, their weights T_r(e, L) and the
        integral of T_r over the interval"""
        r_c = brentq(lambda r: V(r) + 0.5 * r * dV(r) - e, 1e-9, top)                  # the circular orbit of energy e
        ell_max = r_c * np.sqrt(r_c * dV(r_c) / KIN)
        L_lo = min(low, ell_max)
        rows = []
        for ui, wi in zip(u, wu):
            L = L_lo + 0.5 * (ui + 1) * (ell_max - L_lo)
            period, r = orbit(e, L)
            rows.append(dict(E_uK=float(e), ell=float(L / ell_max), L=float(L), period_us=period, r_um=r, r_min_um=float(r.min()),
                             r_max_um=float(r.max()), weight=wi * period))
        return rows, 0.5 * (ell_max - L_lo) * sum(q["weight"] for q in rows)

    out = []
    x, w = np.polynomial.legendre.leggauss(energies)                # below V(r_cut): the density of the area where V < E
    for e, we in zip(0.5 * E_cut * (x + 1), 0.5 * E_cut * w):
        rows, integral = shell(e, 0.0, r_of(e))
        out += [dict(q, weight=we * dens(e) * q["weight"] / sum(p["weight"] for p in rows)) for q in rows]
    x, w = np.polynomial.legendre.leggauss(outer)                   # above it, to the depth: the orbits that stay inside the cut
    for e, we in zip(E_cut + 0.5 * (U - E_cut) * (x + 1), 0.5 * (U - E_cut) * w):
        rows, integral = shell(e, r_cut * np.sqrt(2 * (e - E_cut) / KIN), r_cut)
        out += [dict(q, weight=we * 2 / np.pi * np.exp(-e / T_uK) * integral * q["weight"] / sum(p["weight"] for p in rows)) for q in rows]
    total = sum(q["weight"] for q in out)
    for q in out:
        q["weight"] = float(q["weight"] / total)
    # the same population in position, Eq. (1) of core.cloud without the axial weight: in the density units above, the atoms with r in dr
    # that it keeps carry 2 k_B T r exp(-V(r) / k_B T) K(r) dr
    r_wall = cloud.wall_radius_um()
    base = lambda r: r * np.exp(-V(r) / T_uK)
    everything = quad(base, 0.0, r_wall, limit=400)[0]
    unbound = np.exp(-U / T_uK) * 0.5 * r_wall ** 2
    kept = quad(lambda r: base(r) * cloud.kept_fraction(r, T_uK), 0.0, r_cut, limit=400)[0]
    return out, dict(kept=float(kept / everything), unbound=float(unbound / everything), beyond=float(1 - kept / (everything - unbound)),
                     quadrature=float(total / (2 * T_uK * kept)))


# the radial force of the axial levels, Eq. (2) ----------------------------------------------------------------------------------------------
def axial_table(levels=LEVELS, points=None):
    """Eq. (2) for the axial levels, at radii uniform from the axis to the wall: the radii (um), the number of bound levels of each site, and
    for the lowest levels levels the absolute energies E_n (uK, above the bottom of the potential, E_0 included, from one eigensolve,
    core.motion.Lattice.absolute) and the diagonal S_nn of the depth operator; a level that the site no longer binds keeps the values of its
    last bound radius, so that the closure of Eq. (2) is continuous in r. points: the number of radii, TABLE_POINTS by default"""
    return _axial_table(int(levels), int(points or TABLE_POINTS))


@keep.kept("orbits.py", *keep.SITE_SOURCES)
def _axial_table(levels, points):
    radii = np.linspace(0.0, cloud.wall_radius_um(), points)
    E, S, bound = np.zeros((points, levels)), np.zeros((points, levels)), np.zeros(points, int)
    for g, r in enumerate(radii):                                   # the sites bind fewer levels as r grows
        site = MO.Lattice(config.TRAP_POWER_W * float(trap.profile(r)))
        m, bound[g] = min(levels, site.bound), site.bound
        E[g, :m], S[g, :m] = site.absolute(m) * 1e3 / C.KHZ_PER_UK, np.diag(site.depth_operator(m))
        E[g, m:], S[g, m:] = (E[g - 1, m:], S[g - 1, m:]) if g else (E[g, m - 1], S[g, m - 1])
    return radii, bound, E, S


def depth_at(r_um, populations, levels=LEVELS, points=None):
    """<S> = sum_n p_n S_nn(r) of the closure of Eq. (2), at the distances r_um for the populations p_n in the last axis of populations,
    linear in r between the radii of axial_table"""
    radii, _, _, S = axial_table(levels, points)
    r = np.asarray(r_um, float)
    g = np.clip(np.searchsorted(radii, r) - 1, 0, len(radii) - 2)
    f = np.clip((r - radii[g]) / (radii[g + 1] - radii[g]), 0.0, 1.0)[..., None]
    return np.sum(populations * ((1 - f) * S[g] + f * S[g + 1]), axis=-1)


def acceleration(pos, depth=0.0):
    """the acceleration (um/us^2) of Eq. (2) at the positions pos (M x 2, um) in the plane of the core, for the expectation depth of the
    depth operator (0 for the force of V alone)"""
    _, dV, curv, _, _ = _POTENTIAL
    r = np.hypot(pos[:, 0], pos[:, 1])
    safe = np.maximum(r, 1e-9)
    g = np.where(r > 1e-9, dV(safe) / safe, curv) * (1 - np.asarray(depth))
    return -ACC * g[:, None] * pos


def _start_positions(start, energies, momenta, outer, phases):
    """the starting positions and velocities (orbits x phases x 2, um and um/us) of the atoms of the start, at the phases uniform in time from
    the outer turning point of their orbits of V alone"""
    orbits, _ = thermal_orbits(par.STARTS[start][0], energies, momenta, outer)
    out = np.zeros((len(orbits), phases, 4))
    for i, o in enumerate(orbits):
        period, sol = motion(o["E_uK"], o["L"])
        for k in range(phases):
            out[i, k] = sol.sol(k * period / phases)
    return out[..., :2], out[..., 2:]


def start_levels(start, levels=LEVELS, energies=ENERGIES, momenta=MOMENTA, outer=OUTER, phases=PHASES):
    """the axial start of every atom of the start, orbits x phases x levels: the thermal distribution at the axial temperature of the start
    over the kept levels (at most levels) of the site at its starting radius, padded with zeros; the same in chapters 9 and 10"""
    return _start_levels(start, int(levels), int(energies), int(momenta), int(outer), int(phases))


@keep.kept("orbits.py", *keep.SITE_SOURCES)
def _start_levels(start, levels, energies, momenta, outer, phases):
    pos, _ = _start_positions(start, energies, momenta, outer, phases)
    out = np.zeros(pos.shape[:2] + (levels,))
    for index in np.ndindex(*pos.shape[:2]):
        site = MO.Lattice(config.TRAP_POWER_W * float(trap.profile(np.hypot(*pos[index]))))
        P = MO.thermal(site, min(levels, site.bound), par.STARTS[start][1])
        out[index + (slice(0, len(P)),)] = P
    return out


def atom_orbits(start, levels=LEVELS, energies=ENERGIES, momenta=MOMENTA, outer=OUTER, phases=PHASES, force=FORCE, points=None):
    """the radial motion of every atom of the start, orbits x phases, from its starting position and velocity in the force of Eq. (2) closed
    with its thermal start (force "start"), or in that of V alone (force None), by velocity Verlet steps of FINE_US: the distance r (um) at
    SAMPLES times uniform over its radial period from its start (orbits x phases x SAMPLES), the period (us), from one outer turning point to
    the next, and the time (us) at which the atom reaches the wall of the core, infinite for an atom that does not"""
    return _atom_orbits(start, int(levels), int(energies), int(momenta), int(outer), int(phases), force, FINE_US,
                        int(points or TABLE_POINTS))


@keep.kept("orbits.py", *keep.SITE_SOURCES)
def _atom_orbits(start, levels, energies, momenta, outer, phases, force, step_us, points):
    pos, vel = (a.reshape(-1, 2).copy() for a in _start_positions(start, energies, momenta, outer, phases))
    shape = (len(pos) // phases, phases)
    p = start_levels(start, levels, energies, momenta, outer, phases).reshape(len(pos), levels) if force == "start" else None
    depth = (lambda q: depth_at(np.hypot(q[:, 0], q[:, 1]), p, levels, points)) if p is not None else (lambda q: 0.0)
    span = 2.6 * max(o["period_us"] for o in thermal_orbits(par.STARTS[start][0], energies, momenta, outer)[0])
    r_wall = cloud.wall_radius_um()
    R, VR = [np.hypot(pos[:, 0], pos[:, 1])], [np.sum(pos * vel, axis=1) / np.maximum(np.hypot(pos[:, 0], pos[:, 1]), 1e-12)]
    acc = acceleration(pos, depth(pos))
    while True:                         # until every atom has passed two outer turning points or reached the wall
        for _ in range(int(np.ceil(span / step_us))):
            vel += 0.5 * step_us * acc
            pos += step_us * vel
            acc = acceleration(pos, depth(pos))
            vel += 0.5 * step_us * acc
            R.append(np.hypot(pos[:, 0], pos[:, 1]))
            VR.append(np.sum(pos * vel, axis=1) / np.maximum(R[-1], 1e-12))
        r, vr = np.array(R), np.array(VR)
        t = step_us * np.arange(len(r))
        out, period, wall = np.zeros((len(pos), SAMPLES)), np.zeros(len(pos)), np.full(len(pos), np.inf)
        for a in range(len(pos)):
            hit = np.nonzero(r[:, a] >= r_wall)[0]
            if len(hit):
                i = hit[0]
                wall[a] = t[i - 1] + step_us * (r_wall - r[i - 1, a]) / (r[i, a] - r[i - 1, a])
            down = np.nonzero((vr[:-1, a] > 0) & (vr[1:, a] <= 0))[0]               # the outer turning points
            turns = t[down] + step_us * vr[down, a] / (vr[down, a] - vr[down + 1, a])
            turns = turns[turns < wall[a]]
            if len(turns) >= 2:
                period[a] = turns[1] - turns[0]
            elif np.isfinite(wall[a]):
                period[a] = 2 * wall[a]
            else:
                break
            out[a] = np.minimum(np.interp(np.arange(SAMPLES) / SAMPLES * period[a], t, r[:, a]), r_wall)
        else:
            return out.reshape(shape + (SAMPLES,)), period.reshape(shape), wall.reshape(shape)
        if t[-1] > 20 * span:
            raise ValueError("an orbit of the start completes no radial period in %.0f us" % t[-1])


# the local quantities -----------------------------------------------------------------------------------------------------------------------
def _monotone(e, dn, floor):
    """the indices of the curve that tabulate Eq. (1): each new smallest excess while <n> falls, down to the excess floor"""
    rows, smallest = [], np.inf
    for k in range(len(e)):
        if e[k] <= floor:
            break
        if e[k] < smallest and dn[k] < 0:
            smallest = e[k]
            rows.append(k)
    return np.array(rows[::-1], int)                                         # in increasing excess


def propagate(G, beta, times):
    """the coefficients exp(t G) beta e_1 of the states of a Krylov space at the times t, and their integrals from 0 to t, from the
    exponential of the matrix augmented by beta e_1. Each time is exponentiated on its own, so that the result at a time does not depend on
    the other times asked for. A space whose projected generator grows, or whose exponential leaves the range of floating point, returns
    values that are not finite or that differ from those of fewer vectors, and relaxation() rejects it"""
    kk = len(G)
    A = np.zeros((kk + 1, kk + 1), complex)
    A[:kk, :kk], A[0, kk] = G, beta
    with np.errstate(over="ignore", invalid="ignore"):
        E = [sla.expm(tt * A) for tt in times]
    return np.array([e[:kk, 0] * beta for e in E]), np.array([e[:kk, kk] for e in E])


def relaxation(L, rho0, m=LB.KRYLOV_DIM):
    """the relaxation curve at CURVE_US: the populations, their time derivatives, the outgoing flux and the fraction lost, marched in
    time. Each span of the curve has its own Krylov space of core.lindblad, built on the state at the end of the previous span, with
    the shift a quarter of the geometric mean of its times counted from there: one space built on the start with a long shift
    misrepresents the transients of the first hundred microseconds, where the motional coherences oscillate at the axial frequency, and
    so does a larger space, through spurious Ritz values. The span keeps the times, from its first one, at which its space agrees with
    KRYLOV_CHECK fewer vectors within CURVE_TOL in the populations (relative to the trace). The fraction lost is the outgoing flux
    (Lindblad.outflow), which is not negative for a density matrix, integrated exactly along the curve of each space (propagate); the
    span also ends before the fraction lost turns negative or falls by more than FALL_TOL of itself, or the trace plus the fraction
    lost leaves one by more than TRACE_TOL. The next span is planned twice as long as the times kept, at most a decade; a space that
    keeps no time is built again on half as many, and at a single time with twice and then CURVE_GROWTH times the vectors, which keeps
    it within CURVE_LAST_TOL. Where no space keeps the time, the step to it is halved, up to CURVE_HALVINGS times, and the state
    advances by internal steps of that length, each on a space built at its start that must pass the same checks, a halving more where
    one fails; the loss along them joins that of the next time of the curve. The loss of the trace and the difference of the fraction
    lost from fewer vectors are kept as checks, the second also at every time (lost_err_t), accumulated over the spans. spans records
    every space kept, with its halvings, whether CURVE_LAST_TOL was used and whether its time is internal"""
    t = CURVE_US
    decade = int(round((len(t) - 1) / np.log10(t[-1] / t[0])))
    pops = dpops = None
    flux, gain, lost_err = np.zeros(len(t)), np.zeros(len(t)), np.zeros(len(t))
    err_before = 0.0
    spans = []
    x, t_x, k, width, mm = rho0, 0.0, 0, decade, m
    sub, h, carry, inner = 0, 0.0, 0.0, 0                  # the halvings of the step to t[k], the internal step, the loss along them, their number
    while k < len(t):
        idx = np.arange(k, min(k + width, len(t)))
        ts = t[idx] - t_x if not sub else np.array([h])
        gamma = 0.25 * np.sqrt(ts[0] * ts[-1])
        beta, V, Hm = L.krylov(x, gamma, mm)
        n = len(V)
        D = np.array([np.concatenate([np.diag(L.block(v, b)) for b in range(len(L.n))]) for v in V])
        F = np.array([L.outflow(v) for v in V])

        def part(kk):
            """populations, derivatives, flux, the fraction lost since the previous time and the coefficients of the states, from the
            first kk vectors; a singular projection returns values that are not finite, which the checks reject"""
            try:
                G = (np.eye(kk) - np.linalg.inv(Hm[:kk, :kk])) / gamma
            except np.linalg.LinAlgError:
                nan = np.full((len(ts), D.shape[1]), np.nan)
                return nan, nan, np.full(len(ts), np.nan), np.full(len(ts), np.nan), np.full((len(ts), kk), np.nan)
            C, I = propagate(G, beta, np.concatenate([[0.0], ts]))
            C = C[1:]                                      # the coefficients of the states, and I their integrals from the start of the span
            return (np.real(C @ D[:kk]), np.real(C @ G.T @ D[:kk]), np.real(C @ F[:kk]), np.real(np.diff(I, axis=0) @ F[:kk]), C)
        p, dp, fl, lost, C = part(n)
        tr = p.sum(axis=1)
        sound = np.isfinite(p).all(axis=1) & np.isfinite(dp).all(axis=1) & np.isfinite(fl) & np.isfinite(lost) & (tr > 0)
        if n < mm:                                         # the space closed: it is invariant under the resolvent, and the curve exact
            err_p, err_l = np.where(sound, 0.0, np.inf), np.zeros(len(ts))
        else:
            p2, _, _, lost2, _ = part(n - LB.KRYLOV_CHECK)
            with np.errstate(invalid="ignore", divide="ignore"):
                err_p = np.where(sound, np.max(np.abs(p - p2), axis=1) / np.where(sound, tr, 1.0), np.inf)
            err_l = np.abs(np.cumsum(lost - lost2))
        before = gain[:k].sum() + carry
        cum = before + np.cumsum(lost)                     # the fraction lost along the span
        top = np.maximum.accumulate(np.concatenate([[before], cum]))[1:]
        lost_ok = (cum >= -LOST_FLOOR) & (top - cum <= FALL_TOL * top + LOST_FLOOR) & (np.abs(p.sum(axis=1) + cum - 1) <= TRACE_TOL)
        good = (err_p <= CURVE_TOL) & lost_ok
        keep = len(good) if good.all() else int(np.argmin(good))          # the times kept, from the first one
        if keep == 0 and (width > 1 or mm < CURVE_GROWTH * m):
            width, mm = (width // 2, mm) if width > 1 else (1, 2 * mm)
            continue
        last = keep == 0 and err_p[0] <= CURVE_LAST_TOL and lost_ok[0]
        if last:
            keep = 1                                       # a single time in the largest space, within CURVE_LAST_TOL
        if keep == 0 and sub < CURVE_HALVINGS and inner < 4 * 2 ** CURVE_HALVINGS:
            sub, h, width, mm = sub + 1, 0.5 * ts[0], 1, m  # the step halved: internal steps, on spaces built from the present state
            continue
        if keep == 0:
            raise LB.SolverError("the relaxation curve at %.3g us differs by %.1e in the populations and %.1e in the fraction lost from "
                                 "%d fewer of %d Krylov vectors, at a single time after %d halvings of the step, where the fraction lost is "
                                 "%.3e after %.3e at most" % (t[k], err_p[0], err_l[0], LB.KRYLOV_CHECK, mm, sub, cum[0], top[0]))
        span = dict(shift_us=float(gamma), vectors=n, populations=float(err_p[:keep].max()), lost=float(err_l[keep - 1]),
                    flux_min=float(fl[:keep].min()), last_tol=bool(last), halvings=sub)
        x = L.hermitize(sum(c * v for c, v in zip(C[keep - 1], V)))
        err_before += float(err_l[keep - 1])
        if sub:                                            # an internal time: the state advances and nothing is stored
            spans.append(dict(from_us=float(t_x + h), to_us=float(t_x + h), internal=True, **span))
            carry += float(lost[0])
            t_x, width, mm, inner = float(t_x + h), 1, m, inner + 1
            if t[k] - t_x <= h * (1 + 1e-9):
                sub = 0                                    # the time of the curve is within one internal step
            continue
        idx = idx[:keep]
        if pops is None:
            pops, dpops = np.zeros((len(t), p.shape[1])), np.zeros((len(t), p.shape[1]))
        pops[idx], dpops[idx], flux[idx], gain[idx] = p[:keep], dp[:keep], fl[:keep], lost[:keep]
        gain[idx[0]] += carry                              # with the loss at the internal times since the previous time
        lost_err[idx] = err_before - float(err_l[keep - 1]) + err_l[:keep]   # the error of the fraction lost, accumulated along the curve
        spans.append(dict(from_us=float(t[idx[0]]), to_us=float(t[idx[-1]]), internal=False, **span))
        t_x, k, width, mm, carry, inner = float(t[idx[-1]]), int(idx[-1]) + 1, min(2 * keep, decade), m, 0.0, 0
    lost_t = np.cumsum(gain)
    return dict(pops=pops, dpops=dpops, flux=flux, lost_t=lost_t, lost_err_t=lost_err, krylov_error=max(sp["populations"] for sp in spans),
                lost_error=float(sum(sp["lost"] for sp in spans)), trace_error=float(np.max(np.abs(1 - pops.sum(axis=1) - lost_t))),
                spans=spans, method="krylov")


def exact_curve(L, rho0):
    """the relaxation curve at CURVE_US of a site with few levels, in the whole space of its density matrices, with the quantities of
    relaxation(). The generator A and the outgoing flux F are matrices, from L.apply and L.outflow on the basis vectors. With A U = U Lambda
    and U w = rho0, exp(t A) rho0 = U exp(t Lambda) w at every time at once, and the fraction lost is F U (t phi(t Lambda) w), with
    phi(z) = (exp(z) - 1)/z, every mode kept. The exponential of A augmented by F (scipy's Pade, another algorithm on the same matrix)
    checks the populations and the fraction lost at EXACT_CHECK_US within EXACT_TOL. U w must give rho0 back and the trace plus the
    fraction lost must stay one, both within EXACT_TOL. The fraction lost must not fall, and every block of the density matrix must stay
    Hermitian and positive within EXACT_TOL of the trace. A failed check raises. krylov_error and lost_error hold the differences from the
    Pade exponential, trace_error the larger departure of the two identities"""
    t = CURVE_US
    n = len(rho0)
    basis = np.eye(n, dtype=complex)
    A = np.column_stack([L.apply(e) for e in basis])
    F = np.array([L.outflow(e) for e in basis])
    if not (np.isfinite(A).all() and np.isfinite(F).all() and abs(L.trace(rho0) - 1) < 1e-10):
        raise LB.SolverError("the generator of a site of %d entries is not finite, or its start not of unit trace" % n)
    lam, U = sla.eig(A)
    w = sla.solve(U, rho0)
    z = t[:, None] * lam
    with np.errstate(over="ignore", invalid="ignore"):
        X = (np.exp(z) * w) @ U.T
        phi = np.ones_like(z)
        np.divide(np.expm1(z), z, out=phi, where=z != 0)
        lost = np.real((t[:, None] * phi * w) @ (F @ U))
        pops = np.array([L.populations(x) for x in X])
        dpops = np.array([L.populations(x) for x in X @ A.T])
        flux = np.real(X @ F)
    tr = pops.sum(axis=1)
    if not (np.isfinite(pops).all() and np.isfinite(dpops).all() and np.isfinite(lost).all() and (tr > 0).all()):
        raise LB.SolverError("the curve of a site of %d entries in its whole space is not finite, or its trace not positive" % n)
    M = np.zeros((n + 1, n + 1), complex)
    M[:n, :n], M[n, :n] = A, F
    err_p, err_l = 0.0, 0.0
    for tt in EXACT_CHECK_US:
        k = int(np.argmin(np.abs(t - tt)))
        y = sla.expm(t[k] * M)[:, :n] @ rho0
        err_p = max(err_p, float(np.max(np.abs(L.populations(y[:n]) - pops[k])) / tr[k]))
        err_l = max(err_l, float(abs(np.real(y[n]) - lost[k])))
    closure = max(float(np.max(np.abs(tr + lost - 1))), float(np.max(np.abs(U @ w - rho0))))
    herm = max(float(np.max(np.abs(x - L.hermitize(x)))) for x in X)
    low = min(float(np.linalg.eigvalsh(L.block(L.hermitize(x), b))[0] / tr[i]) for i, x in enumerate(X) for b in range(len(L.n)))
    fall = float(np.max(np.maximum.accumulate(lost) - lost))
    if not (err_p <= EXACT_TOL and err_l <= EXACT_TOL and closure <= EXACT_TOL and fall <= EXACT_TOL and herm <= EXACT_TOL
            and low >= -EXACT_TOL and lost[0] >= -EXACT_TOL):
        raise LB.SolverError("the curve of a site of %d entries in its whole space differs from the Pade exponential by %.1e and %.1e, "
                             "misses the trace plus the fraction lost by %.1e, or has a fall of %.1e, a Hermitian defect of %.1e or an "
                             "eigenvalue of %.1e" % (n, err_p, err_l, closure, fall, herm, low))
    return dict(pops=pops, dpops=dpops, flux=flux, lost_t=lost, lost_err_t=np.full(len(t), err_l), krylov_error=err_p, lost_error=err_l,
                trace_error=closure, spans=[dict(dimension=n, hermitian=herm, smallest=low)],
                method="exact")


def lost_checked(lost_t, err_t, r_um):
    """the fraction lost along a relaxation curve with its falls removed, so that it never falls, and its largest fall beyond LOST_FLOOR
    relative to itself, the lost_fall of local(). The fraction lost must start above -LOST_FLOOR, stay
    below 1, and fall by at most FALL_TOL of its largest value until then, beyond LOST_FLOOR and err_t, its difference from KRYLOV_CHECK
    fewer vectors accumulated along the curve: a fall within that error is numerical. Near the wall of the core the fraction lost is
    2e-5 after 50 us at the detunings and probe ratios of the lower corner of chapter 9's map, and it falls by 1.3e-5, within its
    error of 1.1e-5 plus LOST_FLOOR. Without err_t that fall raised, and those settings gave no value. Wherever it did not raise,
    the curve is the same"""
    top = np.maximum.accumulate(lost_t)
    fall = float(np.max(np.maximum(top - lost_t - LOST_FLOOR, 0.0) / np.maximum(top, LOST_FLOOR)))
    beyond = float(np.max(np.maximum(top - lost_t - LOST_FLOOR - err_t, 0.0) / np.maximum(top, LOST_FLOOR)))
    if not np.isfinite(lost_t).all() or lost_t[0] < -LOST_FLOOR or lost_t[-1] >= 1 or beyond > FALL_TOL:
        raise LB.SolverError("the fraction lost at %.2f um leaves [0, 1) or falls by %.1e of itself beyond its error" % (r_um, beyond))
    return np.maximum(top, 0.0), fall


def quick_curve(L, space):
    """the relaxation curve at CURVE_US from the one Krylov space of the stationary state, for searches: x(t) = beta V exp(t G) e_1. It takes a
    ninth of the time of relaxation(). It misses the oscillations of the first hundred microseconds, and at the optimum of chapter 9 <n>
    after 10 ms agrees within 0.4 percent. The fraction lost is one minus the trace, its falls removed. A curve that is not finite raises"""
    beta, V, Hm = space
    D = np.array([np.concatenate([np.diag(L.block(v, b)) for b in range(len(L.n))]) for v in V])
    G = (np.eye(len(V)) - np.linalg.inv(Hm)) / SHIFT_US
    Y = np.array([beta * sla.expm(t * G)[:, 0] for t in CURVE_US])
    pops, dpops = np.real(Y @ D), np.real(Y @ G.T @ D)
    tr = pops.sum(axis=1)
    if not (np.isfinite(pops).all() and (tr > 0).all()):
        raise LB.SolverError("the quick relaxation curve is not finite, or its trace not positive")
    lost = np.clip(np.maximum.accumulate(1 - tr), 0.0, None)
    return dict(pops=pops, dpops=dpops, flux=-dpops.sum(axis=1), lost_t=lost, lost_err_t=np.zeros(len(lost)), krylov_error=None, lost_error=None,
                trace_error=None, method="quick")


def local(problem, s, r_um, start="default", levels=LEVELS, m=LB.KRYLOV_DIM, nodes=None):
    """the quantities of Eq. (1) at the radius r_um for the settings s: the stationary <n> n_s with its loss rate (1/us) and populations, the
    start n0, the relaxation curve (<n>, the fraction lost, the axial and internal populations at CURVE_US, from relaxation()), the rates w
    and g (1/us) of Eq. (1) and of the loss at the excesses EXCESS, the differences of the curve from fewer Krylov vectors, and the slowest
    eigenvalues (1/ms). A site of at most EXACT_DIM entries has its curve from exact_curve(), the others from relaxation(), and curve
    names which. The fraction lost must stay in [0, 1) and fall by at most FALL_TOL of itself beyond its own error along the curve
    (lost_checked); those falls are then removed, so that it never falls"""
    from . import manifold as MF
    site = cloud.Site(problem, r_um)
    L = site.build(s, min(levels, site.N), nodes)
    N, blocks = L.N, list(L.n)
    rho0 = site.initial(L, start)
    quick = getattr(problem, "quick", False)               # a search (OrbitProblem.variant(quick=True)): one Krylov space with quick solves
    beta, V, Hm = space = L.krylov(rho0, SHIFT_US, m, quick=quick)
    x = L.ritz_state(space) if quick else L.stationary(rho0, SHIFT_US, space=space)
    level = np.concatenate([np.tile(np.arange(N), nb) for nb in blocks])                     # the axial level of each population
    state = np.concatenate([np.repeat(np.arange(nb) + sum(blocks[:b]), N) for b, nb in enumerate(blocks)])   # its internal state
    to_level = (level[:, None] == np.arange(N)[None, :]).astype(float)
    to_state = (state[:, None] == np.arange(sum(blocks))[None, :]).astype(float)
    if quick:
        c = quick_curve(L, space)
    else:
        c = exact_curve(L, rho0) if len(rho0) <= EXACT_DIM else relaxation(L, rho0, m)
    pops, dpops, lost_t = c["pops"], c["dpops"], c["lost_t"]
    lost_t, fall = lost_checked(lost_t, c["lost_err_t"], r_um)   # its falls removed: an atom is never gained (step_rates)
    tr, dtr = pops.sum(axis=1), dpops.sum(axis=1)
    n_t = pops @ level / tr
    dn = (dpops @ level - n_t * dtr) / tr
    p0 = MO.thermal(site.motion, N, par.STARTS[start][1])
    n0, n_s = float(p0 @ np.arange(N)), MF.occupation(L, x)
    loss = float(np.real(L.outflow(x) / L.trace(x)))                    # the loss rate of the stationary state, from its outgoing flux
    # the transient after the light is switched on: <n> oscillates, at the axial frequency, for some microseconds; the tables begin where
    # <n> falls for good, or at SETTLE_MAX_US
    late = np.nonzero(n_t - n_s <= FLOOR * (n0 - n_s))[0]
    rising = np.nonzero(dn[:late[0] if len(late) else len(dn)] >= 0)[0]
    k0 = min(rising[-1] + 1 if len(rising) else 0, int(np.searchsorted(CURVE_US, SETTLE_MAX_US)))
    rows = k0 + _monotone((n_t - n_s)[k0:], dn[k0:], FLOOR * (n0 - n_s))
    lam = np.sort_complex((1 - 1 / np.linalg.eigvals(Hm)) / SHIFT_US)[::-1]
    if len(rows) >= 2:
        ek = (n_t - n_s)[rows]
        w = np.interp(np.log(EXCESS), np.log(ek), -dn[rows] / ek)
        g = np.interp(np.log(EXCESS), np.log(ek), np.maximum(c["flux"][rows], 0.0) / (1 - lost_t[rows]))
    else:                                              # no relaxation from above: the slowest rate of the site, and its loss rate
        rates = -lam.real[np.abs(lam) > 1e-12]
        w, g = np.full(len(EXCESS), rates.min() if len(rates) else 0.0), np.full(len(EXCESS), loss)
    return dict(r_um=float(r_um), p=site.p, N=N, blocks=blocks, n0=n0, P_start=p0, n_s=n_s, loss_per_us=loss,
                loss_rayleigh_per_us=float(getattr(L, "loss_rate", loss)), P_s=MF.motional_populations(L, x), I_s=np.concatenate(MF.internal_populations(L, x)),
                n_t=n_t, lost_t=lost_t, P_t=(pops @ to_level) / tr[:, None], I_t=(pops @ to_state) / tr[:, None], rows=rows,
                settle_us=float(CURVE_US[k0]), w=w, g=g, curve=c["method"], krylov_error=c["krylov_error"], lost_error=c["lost_error"],
                trace_error=c["trace_error"], lost_fall=fall, energies_kHz=site.motion.energies(N) / T.TWO_PI * 1e3, slowest_per_ms=(lam[:8] * 1e3).tolist())


def _local_job(args):
    return local(*args)


def step_rates(q, dt):
    """the rates w and g (1/us) of Eq. (1) and of the loss over a step dt, at the excesses EXCESS: an atom at rest at the radius of q with the
    excess e has, one step later, the excess e exp(-w dt) and the fraction exp(-g dt) of its atoms still trapped, as along the relaxation
    curve of its site, so that Eq. (1) follows the curve at any step, through its fastest transients. Above the start of the site, the rates
    of its first step; below the floor, the rate at the floor and the stationary loss rate"""
    rows = q["rows"]
    if len(rows) < 2:
        return q["w"], q["g"]
    le, tk = np.log((q["n_t"] - q["n_s"])[rows]), CURVE_US[rows]          # increasing excess, decreasing time
    lk = np.log(1 - q["lost_t"][rows])
    slow = -q["w"][0]
    x = np.minimum(np.log(EXCESS), le[-1])
    tau = np.where(x >= le[0], np.interp(x, le, tk), tk[0] + (le[0] - x) / -slow)      # the time on the curve of each excess
    along = lambda t: np.where(t <= tk[0], np.interp(t, tk[::-1], le[::-1]), le[0] + slow * (t - tk[0]))
    kept = lambda t: np.where(t <= tk[0], np.interp(t, tk[::-1], lk[::-1]), lk[0] - q["loss_per_us"] * (t - tk[0]))
    return (along(tau) - along(tau + dt)) / dt, (kept(tau) - kept(tau + dt)) / dt


def occupation_table(q, levels):
    """the axial populations of an atom at the radius of the local quantities q against its <n>, at OCCUPATIONS, padded to levels: a mixture
    of the stationary distribution with the ground level below n_s, the populations along the relaxation curve between n_s and the start,
    and the thermal distribution of that <n> above; between the occupations tabulated the populations are linear in <n>, so that sum_n n P_n
    is the <n> of the atom"""
    N, n_s = q["N"], q["n_s"]
    rows = q["rows"]
    curve_n = np.concatenate([[n_s], q["n_t"][rows]])
    curve_P = np.vstack([q["P_s"], q["P_t"][rows]])
    temps = np.geomspace(0.01, 1e5, 2000)                          # the thermal distributions of the site, for the hottest atoms
    E = q["energies_kHz"]
    thermal = np.exp(-(E[None, :] - E[0]) / (C.KHZ_PER_UK * temps[:, None]))
    thermal /= thermal.sum(axis=1, keepdims=True)
    means = thermal @ np.arange(N)
    out = np.zeros((len(OCCUPATIONS), levels))
    ground = np.eye(N)[0]
    for i, v in enumerate(OCCUPATIONS):
        if v <= n_s:
            P = (v / n_s) * q["P_s"] + (1 - v / n_s) * ground
        elif v <= curve_n[-1]:
            P = np.array([np.interp(v, curve_n, curve_P[:, j]) for j in range(N)])
        else:
            v = min(v, means[-1])
            k = int(np.clip(np.searchsorted(means, v), 1, len(means) - 1))
            h = (v - means[k - 1]) / (means[k] - means[k - 1])
            P = (1 - h) * thermal[k - 1] + h * thermal[k]
        out[i, :N] = P
    return out


# the cloud ------------------------------------------------------------------------------------------------------------------------------------
_TABLES = {}

VALIDATION = (     # (key, what is compared, the change of the problem, the tolerance on <n> after 10 ms and stationary): the 2 percent
    ("radii", "28 instead of 19 distances from the axis", dict(radii=28), 2e-2),           # to which every quoted <n> is converged
    ("levels", "%d instead of %d axial levels at each distance" % (LEVELS + 6, LEVELS), dict(levels=LEVELS + 6), 2e-2),
    ("orbits", "(12 + 6) × 6 instead of (8 + 4) × 4 orbits", dict(energies=12, outer=6, momenta=6), 2e-2),
    ("phases", "32 instead of 16 starting phases of each orbit", dict(phases=32), 2e-2),
    ("step", "time step of 1.25 instead of 2.5 µs", dict(step_us=1.25), 2e-2),
    ("nodes", "emission pattern with 16 instead of 8 Gauss–Legendre nodes", dict(nodes=16), 2e-2),
    ("krylov", "Krylov space of 36 instead of 24 vectors", dict(m=36), 2e-2),
)


class OrbitProblem(d1.FieldProblem):
    """the problem of chapter 8 with the radial motion of the atoms (chapter 9): the local quantities at the radii, the thermal orbits of
    each start, and after(), stationary() and evolution() with the results of core.manifold for an atom, to which core.manifold dispatches"""
    quasistatic = True
    cloud = None

    def __init__(self, U_MHz, blocks=(d1.CLOCK_F1_BLOCK, d1.SECOND_F1_BLOCK), radii=RADII, levels=LEVELS, energies=ENERGIES,
                 momenta=MOMENTA, phases=PHASES, step_us=STEP_US, nodes=None, m=LB.KRYLOV_DIM, outer=OUTER, force=FORCE,
                 table_points=TABLE_POINTS, line="D1", tensor="diagonal"):
        super().__init__(U_MHz, blocks, line, tensor)
        self.radii = np.linspace(0.0, cloud.wall_radius_um(), radii)
        self.levels, self.energies, self.momenta, self.phases, self.step_us, self.nodes, self.m = levels, energies, momenta, phases, step_us, nodes, m
        self.outer, self.force, self.table_points = outer, force, table_points

    def variant(self, radii=None, **changes):
        """a copy of the problem with other numerical parameters (radii: their number)"""
        other = copy.copy(self)
        if radii is not None:
            other.radii = np.linspace(0.0, cloud.wall_radius_um(), radii)
        for key, value in changes.items():
            setattr(other, key, value)
        return other

    def orbits(self, start):
        """the orbits of the population of the start (thermal_orbits), and the fractions of the thermal distribution that it leaves out,
        with the axial weight, as in chapter 8 (core.cloud.left_out)"""
        return thermal_orbits(par.STARTS[start][0], self.energies, self.momenta, self.outer)[0], cloud.left_out(start)

    def atom_weights(self, start):
        """the weights of the atoms of the start, orbits x phases, summing to one: the weight of the orbit shared among its starting phases,
        which are uniform in time, times the axial weight A(r) of core.cloud at the starting radius of the atom"""
        orbits, _ = self.orbits(start)
        k = np.rint(np.arange(self.phases) / self.phases * SAMPLES).astype(int) % SAMPLES
        W = np.array([o["weight"] for o in orbits])[:, None] / self.phases * cloud.axial_weight(np.array([o["r_um"][k] for o in orbits]),
                                                                                               par.STARTS[start][1])
        return W / W.sum()

    def describe_model(self):
        d = super().describe_model()
        d["radial"] = dict(radii_um=self.radii.tolist(), levels=self.levels, energies=self.energies, outer=self.outer, momenta=self.momenta,
                           phases=self.phases, step_us=self.step_us, force=self.force, table_points=getattr(self, "table_points", TABLE_POINTS),
                           left_out={start: self.orbits(start)[1] for start in par.STARTS})
        return d

    def tables(self, s, start="default"):
        """the local quantities at every radius, kept for the settings last computed in this process"""
        key = (s, start, self.levels, tuple(self.radii), self.m, self.nodes, self.U_MHz, repr(self.blocks_spec), getattr(self, "transverse_G", 0.0),
               self.line, self.tensor, repr(getattr(self, "start_state", None)), getattr(self, "quick", False))
        if key not in _TABLES:
            if len(_TABLES) >= 4:
                _TABLES.clear()
            jobs = [(self, s, r, start, self.levels, self.m, self.nodes) for r in self.radii]
            workers = getattr(self, "radial_workers", 1)
            import multiprocessing as mp
            if workers > 1 and mp.current_process().name == "MainProcess":     # the radii in parallel, for one evaluation at a time
                from concurrent.futures import ProcessPoolExecutor
                with ProcessPoolExecutor(min(workers, len(jobs))) as pool:
                    _TABLES[key] = list(pool.map(_local_job, jobs))
            else:
                _TABLES[key] = [_local_job(job) for job in jobs]
        return _TABLES[key]

    def _geometry(self, start):
        """the orbits of V alone that define the start, and the motion of each atom in the force of the problem (atom_orbits): its distance
        from the axis at SAMPLES times over its period from its start (orbits x phases x SAMPLES), the bracketing radii of these samples with
        the weights of the linear interpolation (flattened), the periods and the times at which the atoms reach the wall (orbits x phases)"""
        orbits, _ = self.orbits(start)
        r, period, wall = atom_orbits(start, self.levels, self.energies, self.momenta, self.outer, self.phases, self.force,
                                      getattr(self, "table_points", TABLE_POINTS))
        j = np.clip(np.searchsorted(self.radii, r) - 1, 0, len(self.radii) - 2)
        f = np.clip((r - self.radii[j]) / (self.radii[j + 1] - self.radii[j]), 0.0, 1.0)
        return orbits, r, j.ravel(), f.ravel(), period, wall

    def integrate(self, s, start="default", times_us=(T.T_COOL_US,), from_stationary=False, populations=False):
        """Eq. (1) along the orbit of every atom of the start, PHASES per orbit of V alone: at each of times_us, <n> and the fraction still
        trapped of every atom (orbits x phases), zero once it has reached the wall, with the cloud's axial and internal populations if asked,
        and the same quantities of the atoms at rest at their starting radii"""
        tables = self.tables(s, start)
        orbits, _, j, f, period, wall = self._geometry(start)
        O, P, S = len(orbits), self.phases, SAMPLES
        along = lambda A: (1 - f)[:, None] * A[j] + f[:, None] * A[j + 1] if A.ndim > 1 else (1 - f) * A[j] + f * A[j + 1]
        stack = lambda key: np.array([q[key] for q in tables])
        rates = [step_rates(q, self.step_us) for q in tables]
        W, G = np.array([a for a, _ in rates]), np.array([b for _, b in rates])           # (radii, excesses)
        n_s, n0 = along(stack("n_s")), along(stack("n0"))
        base = (np.arange(O * P) * S).reshape(O, P)                         # each atom's samples begin at its own start
        where = lambda t: base + np.rint(t / period * S).astype(int) % S
        start_k = where(0.0)
        n = (n_s if from_stationary else n0)[start_k]
        log_kept = np.zeros((O, P))
        dt = self.step_us
        steps = np.rint(np.asarray(times_us, float) / dt).astype(int)
        lo, dlog, top = np.log(EXCESS[0]), np.log(EXCESS[1] / EXCESS[0]), len(EXCESS) - 1 - 1e-9
        # the transient after the light is switched on, much shorter than an orbit, at the starting radius of each atom
        rest = lambda key, t: along(np.array([[np.interp(np.log(t), np.log(CURVE_US), q[key])] for q in tables]))[:, 0][start_k]
        first = 0 if from_stationary else int(np.ceil(max(q["settle_us"] for q in tables) / dt))
        out = {}
        for i in range(int(steps.max()) + 1):
            if 0 < i <= first:
                n, log_kept = rest("n_t", i * dt), np.log(1 - rest("lost_t", i * dt))
            if i in steps:
                out[i] = (n.copy(), np.exp(log_kept) * (i * dt < wall), where(i * dt))
            if i == steps.max():
                break
            if i < first:
                continue
            k = where((i + 0.5) * dt)
            e = n - n_s[k]
            u = np.where(e > 0, np.clip((np.log(np.maximum(e, EXCESS[0])) - lo) / dlog, 0.0, top), 0.0)   # below n_s: the smallest excess
            q = u.astype(int)
            h = u - q
            a, b = j[k], f[k]
            table = lambda A: (1 - b) * ((1 - h) * A[a, q] + h * A[a, q + 1]) + b * ((1 - h) * A[a + 1, q] + h * A[a + 1, q + 1])
            log_kept -= table(G) * dt
            n = n_s[k] + e * np.exp(-table(W) * dt)
        result = dict(orbits=orbits, n=[out[i][0] for i in steps], kept=[out[i][1] for i in steps])
        # the atoms at rest at their starting radii
        result["frozen_n"] = [rest("n_t", t) for t in times_us]
        result["frozen_kept"] = [1 - rest("lost_t", t) for t in times_us]
        if populations:
            result["P"], result["I"] = [], []
            weights = self.atom_weights(start)
            for (nn, kept, k), t in zip([out[i] for i in steps], times_us):
                w = (weights * kept).ravel()
                result["P"].append(self._axial(tables, j, f, k.ravel(), nn.ravel(), w))
                result["I"].append(self._internal(tables, j, f, k.ravel(), t, w))
        return result

    def _axial(self, tables, j, f, k, n, w):
        """the axial populations of the atoms of weights w at the samples k with <n> n"""
        for q in tables:
            if "P_n" not in q:
                q["P_n"] = occupation_table(q, self.levels)
        A = np.array([q["P_n"] for q in tables])                           # (radii, occupations, levels)
        g = np.clip(np.searchsorted(OCCUPATIONS, n) - 1, 0, len(OCCUPATIONS) - 2)
        h = np.clip((n - OCCUPATIONS[g]) / (OCCUPATIONS[g + 1] - OCCUPATIONS[g]), 0.0, 1.0)
        a, b = j[k], f[k]
        mix = lambda jj: (1 - h)[:, None] * A[jj, g] + h[:, None] * A[jj, g + 1]
        P = (1 - b)[:, None] * mix(a) + b[:, None] * mix(a + 1)
        return w @ P / w.sum()

    def _internal(self, tables, j, f, k, t, w):
        """the internal populations of the atoms of weights w at the samples k at the time t: those of the atoms at rest there"""
        A = np.array([[np.interp(np.log(max(t, CURVE_US[0])), np.log(CURVE_US), q["I_t"][:, i]) for i in range(q["I_t"].shape[1])]
                      for q in tables])
        a, b = j[k], f[k]
        I = w @ ((1 - b)[:, None] * A[a] + b[:, None] * A[a + 1]) / w.sum()
        cuts = np.cumsum(tables[0]["blocks"])[:-1]
        return [list(map(float, part)) for part in np.split(I, cuts)]

    # the results of core.manifold -------------------------------------------------------------------------------------------------------
    def after(self, s, start="default", t_us=T.T_COOL_US):
        """<n> after the time t of the atoms still trapped, and the fraction of atoms lost"""
        r = self.integrate(s, start, [t_us])
        w = self.atom_weights(start) * r["kept"][0]
        return float(np.sum(w * r["n"][0]) / w.sum()), float(1 - w.sum())

    def stationary(self, s, start="default"):
        """<n> of the cloud in its periodic stationary state, reached after LONG_US from the stationary values at the starting radii, and the
        loss rate (1/s) of the stationary states along the orbits, over the atoms that do not reach the wall: the cloud's mean averaged over
        eight times spread over the longest radial period, since in the force of Eq. (2) the start, set in V alone, is not a stationary
        distribution, and the loss rate of each atom averaged over its orbit"""
        _, _, j, f, period, wall = self._geometry(start)
        stays = ~np.isfinite(wall)
        times = LONG_US + np.linspace(0.0, period[stays].max(), 8, endpoint=False)
        r = self.integrate(s, start, list(times), from_stationary=True)
        w = self.atom_weights(start) * stays
        tables = self.tables(s, start)
        loss = np.array([q["loss_per_us"] for q in tables])
        per_atom = ((1 - f) * loss[j] + f * loss[j + 1]).reshape(w.shape + (-1,)).mean(axis=-1)
        return float(np.mean([np.sum(w * nn) for nn in r["n"]]) / w.sum()), float(np.sum(w * per_atom) / w.sum()) * 1e6

    def evolution(self, s, times_us, start="default", kept=False):
        """<n>(t), the axial populations and the internal populations at the given times (t > 0) of the atoms still trapped, and with kept the
        fraction still trapped"""
        r = self.integrate(s, start, times_us, populations=True)
        w = self.atom_weights(start)
        n_t = [float(np.sum(w * kk * nn) / np.sum(w * kk)) for nn, kk in zip(r["n"], r["kept"])]
        out = (n_t, [list(map(float, P)) for P in r["P"]], r["I"])
        return out + ([float(np.sum(w * kk)) for kk in r["kept"]],) if kept else out

    def _start(self, start):
        """the thermal axial distribution of the start at every radius, padded to self.levels, averaged over each orbit with the axial weight
        A(r) of core.cloud at its samples, and the weights of the orbits times their mean of A(r), summing to one: the distribution of Eq. (2)
        of core.cloud, over every phase of the orbits of V alone, on which the start is set"""
        orbits, _ = self.orbits(start)
        samples = np.array([o["r_um"] for o in orbits])
        j = np.clip(np.searchsorted(self.radii, samples) - 1, 0, len(self.radii) - 2)
        f = np.clip((samples - self.radii[j]) / (self.radii[j + 1] - self.radii[j]), 0.0, 1.0)
        P0 = []
        for r in self.radii:
            site = cloud.Site(self, r)
            N = min(self.levels, site.N)
            P0.append(np.pad(MO.thermal(site.motion, N, par.STARTS[start][1]), (0, self.levels - N)))
        P0 = np.array(P0)
        per_sample = (1 - f)[..., None] * P0[j] + f[..., None] * P0[j + 1]
        A = cloud.axial_weight(samples, par.STARTS[start][1])
        w = np.array([o["weight"] for o in orbits]) * A.mean(axis=1)
        return np.einsum("os,osl->ol", A, per_sample) / A.sum(axis=1)[:, None], w / w.sum()

    def nbar(self, start):
        """<n> of the start over the atoms of the cloud: each with the thermal distribution of the site where it begins"""
        P0, w = self._start(start)
        return float(w @ P0 @ np.arange(self.levels))

    def initial_populations(self, start):
        """the axial populations of the start over the atoms of the cloud, padded to self.levels levels"""
        P0, w = self._start(start)
        return list(map(float, w @ P0))

    @staticmethod
    def validation_keys():
        return [key for key, _, _, _ in VALIDATION]

    def validate(self, key, s, start="default"):
        """<n> after 10 ms and stationary with the change key of VALIDATION"""
        other = self.variant(**{k: v for name, _, change, _ in VALIDATION if name == key for k, v in change.items()})
        return dict(n_10ms=other.after(s, start)[0], n_ss=other.stationary(s, start)[0])


def run_orbits(problem, directory, starts=None):
    """at the optimum of each start: <n> after 10 ms of each orbit, moving and at rest, the local quantities against the radius, and <n>(t)
    over the first EXAMPLE_US of three orbits from one phase, with the distance from the axis and the stationary <n> n_s of the site where
    the atom is; written to orbits.json"""
    from . import optimize as O
    out = {}
    for start in starts or list(par.STARTS):
        try:
            o = O.load(directory, O.filename("optimum", start))
        except FileNotFoundError:
            continue
        s = problem.settings(np.array(o["refinement"]["x"]))
        times = np.array([t for t in O.CURVE_TIMES_US if t > 0])
        r = problem.integrate(s, start, times)
        fine = problem.integrate(s, start, EXAMPLE_US)
        w = problem.atom_weights(start)
        rows = []
        for i, q in enumerate(r["orbits"]):
            kept, frozen_kept = w[i] * r["kept"][-1][i], w[i] * r["frozen_kept"][-1][i]
            rows.append(dict(E_uK=q["E_uK"], ell=q["ell"], period_us=q["period_us"], r_min_um=q["r_min_um"], r_max_um=q["r_max_um"],
                             weight=float(w[i].sum()), n_10ms=float(kept @ r["n"][-1][i] / kept.sum()),
                             frozen_10ms=float(frozen_kept @ r["frozen_n"][-1][i] / frozen_kept.sum())))
        mean = lambda n, kept: [float(np.sum(w * kk * nn) / np.sum(w * kk)) for nn, kk in zip(n, kept)]
        tables = problem.tables(s, start)
        local_rows = [dict(r_um=q["r_um"], p=q["p"], N=q["N"], n0=q["n0"], n_s=q["n_s"],
                           n_10ms=float(np.interp(np.log(T.T_COOL_US), np.log(CURVE_US), q["n_t"])),
                           w_first_per_ms=float(-np.log(max(np.interp(np.log(1e3), np.log(CURVE_US), q["n_t"]) - q["n_s"], 1e-12)
                                                        / (q["n0"] - q["n_s"]))),
                           w_slow_per_ms=float(q["w"][0] * 1e3), curve=q["curve"], krylov_error=q["krylov_error"]) for q in tables]
        # three orbits of the smallest angular momentum, which pass closest to the axis, reaching from the axis to 0.3, 0.6 and 0.9 times
        # the cut, each from its first phase, at the outer turning point, on the atom's own orbit in the force of the problem
        n_s = np.array([q["n_s"] for q in tables])
        picks = [int(np.argmin([abs(q["r_max_um"] - x * cut_radius_um()) + 10 * q["ell"] for q in r["orbits"]])) for x in (0.3, 0.6, 0.9)]
        _, own, _, _, own_period, _ = problem._geometry(start)
        examples = []
        for i in picks:
            q = r["orbits"][i]
            radius = own[i, 0][np.rint(EXAMPLE_US / own_period[i, 0] * SAMPLES).astype(int) % SAMPLES]
            examples.append(dict(index=i, E_uK=q["E_uK"], ell=q["ell"], period_us=float(own_period[i, 0]), r_max_um=float(own[i, 0].max()),
                                 times_us=EXAMPLE_US.tolist(), n=[float(nn[i, 0]) for nn in fine["n"]], r_um=radius.tolist(),
                                 n_s=np.interp(radius, problem.radii, n_s).tolist()))
        out[start] = dict(orbits=rows, n_t=mean(r["n"], r["kept"]), frozen_n_t=mean(r["frozen_n"], r["frozen_kept"]),
                          n_10ms=mean(r["n"], r["kept"])[-1], frozen_10ms=mean(r["frozen_n"], r["frozen_kept"])[-1],
                          left_out=problem.orbits(start)[1], local=local_rows, examples=examples)
    O.save(directory, "orbits.json", dict(times_us=[float(t) for t in O.CURVE_TIMES_US if t > 0], cut_um=cut_radius_um(), starts=out))


# one evaluation at given settings, shared by chapters 9 and 10 ------------------------------------------------------------------------------
def code_digests(extra=()):
    """the sha256 of the code that a computation uses: every module of core/ other than the tests, config.py, and the files extra"""
    import glob
    import hashlib
    import os
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    files = sorted(f for f in glob.glob(os.path.join(root, "core", "*.py")) if not os.path.basename(f).startswith("test_"))
    files += [os.path.join(root, "config.py")] + [os.path.abspath(f) for f in extra]
    return {os.path.relpath(f, root).replace(os.sep, "/"): hashlib.sha256(open(f, "rb").read()).hexdigest() for f in files}


def evaluation_settings(problem, source, chapter):
    """the settings of the optimum stored in the results folder source, of chapter chapter, in the coordinates of problem: the coordinates x,
    which the chapters share (core.d1.FieldProblem), checked to give the same laboratory tones in the problem of that chapter (for chapter 8,
    core.cloud.CloudProblem) and in this one, and the record of the source (chapter, file, sha256)"""
    import hashlib
    import os
    from . import optimize as O
    path = os.path.join(source, "optimum.json")
    x = np.array(O.load(source, "optimum.json")["refinement"]["x"], float)
    reference = (cloud.CloudProblem if chapter == 8 else d1.FieldProblem)(problem.U_MHz, problem.blocks_spec)
    mine, theirs = (p.settings(x).tones(p.model)[0] for p in (problem, reference))
    same = len(mine) == len(theirs) and all((a.q, a.direction) == (b.q, b.direction) and abs(a.f_MHz - b.f_MHz) < 1e-9
                                            and abs(a.rabi0_MHz - b.rabi0_MHz) < 1e-12 for a, b in zip(mine, theirs))
    if not same:
        raise ValueError("the settings of %s do not give the same tones in this chapter" % path)
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    file = os.path.relpath(path, root).replace(os.sep, "/")
    return x, dict(chapter=chapter, file=file, sha256=hashlib.sha256(open(path, "rb").read()).hexdigest())


def evaluation_record(problem, x, source_record, start, files=()):
    """the part of evaluation.json that chapters 9 and 10 share: the time, the source of the settings, the code, the settings with the
    laboratory tones, the start and the population of core.cloud with the denominator of <n>"""
    import datetime
    s = problem.settings(x)
    settings = problem.describe(s)
    T_r, T_ax = par.STARTS[start]
    return dict(evaluated_at=datetime.datetime.now().astimezone().isoformat(timespec="seconds"), source=source_record, code=code_digests(files),
                x=[float(v) for v in x], coordinates=list(problem.names), tones=settings.pop("tones"), settings=settings,
                start=dict(name=start, T_radial_uK=T_r, T_axial_uK=T_ax, nbar=problem.nbar(start)),
                population=dict(cloud.left_out(start), criterion="radially bound atoms, E < U, whose orbits stay inside the cut"),
                denominator="the atoms of the population still trapped at each time: <n> is their mean, and survival their fraction")


def run_evaluate(problem, directory, source, chapter=8, start="default", files=()):
    """chapter 9 at the settings of the optimum of chapter chapter (results folder source), without a search: <n>(t) to 10 ms with the
    survival and the internal populations, <n> and the survival after 10 ms with the largest changes that a halved step of Eq. (1), twice
    the starting phases or the radial grid halved make, and the time taken, to the curves and in all; written to
    directory/evaluation.json"""
    import time
    from . import optimize as O
    t0 = time.time()
    x, record = evaluation_settings(problem, source, chapter)
    s = problem.settings(x)
    times = [float(t) for t in O.CURVE_TIMES_US if t > 0]
    n_t, P_t, I_t, kept_t = problem.evolution(s, times, start, kept=True)
    k = times.index(T.T_COOL_US)
    curves = time.time() - t0
    table = getattr(problem, "table_points", TABLE_POINTS)
    variants = [problem.variant(step_us=problem.step_us / 2), problem.variant(phases=2 * problem.phases),
                problem.variant(radii=2 * len(problem.radii) - 1, table_points=2 * table - 1)]
    changes = [(lambda n, lost: (abs(n - n_t[k]), abs(1 - lost - kept_t[k])))(*v.after(s, start)) for v in variants]
    out = evaluation_record(problem, x, record, start, files)
    out.update(chapter=9, model=problem.describe_model(), times_us=times, n_t=n_t, survival_t=kept_t, n_10ms=n_t[k],
               n_10ms_uncertainty=float(max(c[0] for c in changes)), survival_10ms_uncertainty=float(max(c[1] for c in changes)),
               uncertainty="the largest change after 10 ms with a halved step of Eq. (1), twice the starting phases, or the radial grid halved "
               "(the radii of the local quantities and of the table of the axial levels)", survival_10ms=kept_t[k], axial_10ms=P_t[k],
               internal_10ms=I_t[k], seconds=dict(curves=curves, total=time.time() - t0))
    O.save(directory, "evaluation.json", out)
    return out


CUT_AT_WALL = 0.0065                # a cut of the population just inside the wall of the core, where p = 0.0060: it holds every bound
                                    # orbit that stays off the wall


def cut_point(script, profile_min, start="default"):
    """<n> after 10 ms and the fraction lost at the stored optimum of the start of the chapter whose run.py is script, with the cut of the
    population where the local depth falls to profile_min of its value on the axis (core.cloud.PROFILE_MIN), and the fractions of the
    thermal distribution in the core that the population keeps and leaves out. Only for a fresh process (run_cut): the population is built
    with the problem that script defines, so the cut is set before script runs"""
    import runpy
    from . import optimize as O
    cloud.PROFILE_MIN = float(profile_min)
    space = runpy.run_path(script)
    problem, results = space["PROBLEM"], space["RESULTS"]
    x = np.array(O.load(results, O.filename("optimum", start))["refinement"]["x"])
    n, lost = problem.after(problem.settings(x), start)
    return dict(profile_min=float(profile_min), r_cut_um=float(cloud.cut_radius_um()), n_10ms=float(n), lost_10ms=float(lost),
                left_out=cloud.left_out(start), x=[float(v) for v in x])


def run_cut(script, directory, profile_mins, start="default"):
    """<n> after 10 ms at the stored optimum of the start with the cut of the population at each value of profile_mins, each in a fresh
    process and all at once (cut_point); the first is the cut of the chapter, whose value reproduces the stored optimum. Written to
    directory/cut.json"""
    import json
    import os
    import subprocess
    import sys
    from . import optimize as O
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    code = "import json, sys; sys.path.insert(0, %r); from core import orbits; print(json.dumps(orbits.cut_point(%r, %r, %r)))"
    jobs = [subprocess.Popen([sys.executable, "-c", code % (root, os.path.abspath(script), float(p), start)], stdout=subprocess.PIPE,
                             encoding="utf-8") for p in profile_mins]
    rows = []
    for p, job in zip(profile_mins, jobs):
        out, _ = job.communicate()
        if job.returncode:
            raise RuntimeError("the cut at %g of the depth on the axis ended with exit %d" % (p, job.returncode))
        rows.append(json.loads(out.strip().splitlines()[-1]))
    O.save(directory, "cut.json", dict(start=start, rows=rows))
    return rows
