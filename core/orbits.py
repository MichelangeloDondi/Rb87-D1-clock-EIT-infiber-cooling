"""The radial motion of the atoms, from chapter 9 on: every atom of the cloud moves on its own orbit across the core, and its axial cooling
follows the site where it is.

Time scales. The radial potential V(r) = U (1 - p(r)) of the guided mode (core.trap) gives radial periods of 0.15 to 0.25 ms. Over such a time
the axial levels, a hundred times faster, follow the local site adiabatically, each keeping its index n; the internal state is pumped into
the local dark state at the rate gamma_+, between about 40 and 400 per ms from the edge of the cloud to the axis, and follows the local
fields; and the axial cooling, at one to a few per ms, is neither much faster nor much slower than the radial motion. Each atom is therefore
quasi-static: at every instant it cools as an atom at rest at its present radius would, and its mean axial occupation obeys

    d<n>/dt = -w(r, e) e,    e = <n> - n_s(r),                                                                                  (1)

with n_s(r) the stationary <n> of the site at r and w(r, e) the rate at which that site relaxes an excess e of <n> over n_s(r). Averaging the
generators of the sites over the orbit would instead let the internal state follow the mean of fields that it in fact follows one by one.

The local quantities. At each of RADII radii from the axis to the cut, local() solves the master equation of chapter 8 for an atom at rest
there, on LEVELS axial levels (fewer where the site keeps fewer), from the start of chapter 8. Its relaxation, from one Krylov space of
core.lindblad, gives w = -(d<n>/dt) / e along the curve <n>(t) as a function of the excess, from where the excess first falls to where it
reaches FLOOR of its initial value, so that Eq. (1) reproduces the relaxation of an atom at rest, including its departures from a single
exponential; below that, and for an atom below n_s(r), w is the rate at the smallest excess tabulated. The fraction of atoms lost, recoiled
above the bound levels, follows in the same way the local loss rate at the same excess. Between the radii, n_s and the rates are interpolated
linearly. The axial populations of an atom are those of the atom at rest at the same <n>: along the curve of its site between n_s and the
start, a mixture of the stationary distribution with the ground level below n_s, and the thermal distribution of its <n> above the start of
the site (an atom from the edge of the cloud passing the axis). Its internal populations, which hardly vary across the core, are those of
the atom at rest at its present radius at the same time.

The orbits. In the plane of the core an orbit of radial energy E and angular momentum L oscillates in r between the turning points of
V(r) + L^2 / 2 m r^2, with the radial period T_r(E, L). The phase-space volume is 2 pi T_r(E, L) dE dL, so that the thermal cloud has the density
exp(-E / k_B T_r) T_r(E, L) in (E, L), and in E alone exp(-E / k_B T_r) times the area where V < E. thermal_orbits() integrates ENERGIES x
MOMENTA Gauss-Legendre orbits, with E up to the energy V(r_cut) of the cut, where the local depth falls to cloud.PROFILE_MIN of its value on
the axis, and |L| up to the circular orbit of each E. The bound atoms of higher energy, whose orbits cross the cut, and the atoms above the
depth of the trap are left out, and their fractions reported. Each atom starts at a phase of its orbit drawn uniformly in time, PHASES per
orbit, with the thermal axial distribution of the site there, and Eq. (1) is integrated along its orbit with exponential steps of STEP_US.
<n> of the cloud is the mean over the atoms still trapped.
"""
import copy
from functools import lru_cache
import numpy as np
import scipy.linalg as sla
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq, minimize_scalar
from scipy.special import j0, j1
from . import cloud, constants as C, d1, lindblad as LB, motion as MO, parameters as par, threelevel as T, trap

RADII = 16                          # radii of the local quantities, uniform from the axis to the cut
LEVELS = 20                         # axial levels of the local master equation
ENERGIES, MOMENTA = 8, 4            # Gauss-Legendre orbits in the radial energy and in the angular momentum
PHASES = 16                         # starting phases of each orbit, uniform in time
STEP_US = 2.5                       # time step of Eq. (1)
SAMPLES = 512                       # points of each orbit over one radial period
SHIFT_US = 1.0e3                    # shift of the Krylov space of the local relaxation (core.manifold.SHIFT_US)
CHECKED_US = 50.0                   # the Krylov difference of the curves is taken from this time on, after the fastest transients
SETTLE_MAX_US = 50.0                # the longest coherent transient after the light is switched on, during which an atom follows its start
CURVE_US = np.geomspace(1.0, 1.0e5, 241)          # times of the local relaxation curves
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
def thermal_orbits(T_uK, energies=ENERGIES, momenta=MOMENTA):
    """the orbits of the bound atoms inside the cut for the radial temperature T_uK: a list of dicts (E_uK, ell the angular momentum over that
    of the circular orbit of E, L the angular momentum per unit mass in um^2/us, period_us, r_um at SAMPLES times over the period, r_min_um,
    r_max_um, weight, with the weights normalized over these orbits), and the fractions of the bound atoms whose orbits cross the cut and of
    the atoms above the depth of the trap"""
    V, dV, _, r_cut, a = potential()
    U, E_cut = trap.depth_uK(), V(r_cut)
    r_of = lambda E: brentq(lambda r: V(r) - E, 0.0, a)
    dens = lambda E: r_of(E) ** 2 * np.exp(-E / T_uK)          # the density of states of energy E is the area where V < E
    x, w = np.polynomial.legendre.leggauss(energies)
    E = 0.5 * E_cut * (x + 1)
    wE = 0.5 * E_cut * w * np.array([dens(e) for e in E])
    inside = quad(dens, 0.0, E_cut, limit=200)[0]
    bound = inside + quad(dens, E_cut, U, limit=200)[0]
    unbound = a ** 2 * T_uK * np.exp(-U / T_uK)                  # above the depth, the area is that of the core
    u, wu = np.polynomial.legendre.leggauss(momenta)
    out = []
    for e, we in zip(E, wE / wE.sum()):
        r_c = brentq(lambda r: V(r) + 0.5 * r * dV(r) - e, 1e-9, r_of(e))        # the circular orbit of energy e
        ell_max = r_c * np.sqrt(r_c * dV(r_c) / KIN)
        rows = []
        for ui, wi in zip(u, wu):
            frac = 0.5 * (ui + 1)
            period, r = orbit(e, frac * ell_max)
            rows.append(dict(E_uK=float(e), ell=float(frac), L=float(frac * ell_max), period_us=period, r_um=r, r_min_um=float(r.min()),
                             r_max_um=float(r.max()), weight=wi * period))
        total = sum(q["weight"] for q in rows)
        for q in rows:
            q["weight"] = float(we * q["weight"] / total)
        out += rows
    return out, dict(beyond=float(1 - inside / bound), unbound=float(unbound / (bound + unbound)))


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


def local(problem, s, r_um, start="default", levels=LEVELS, m=LB.KRYLOV_DIM, nodes=None):
    """the quantities of Eq. (1) at the radius r_um for the settings s: the stationary <n> n_s with its loss rate (1/us) and populations, the
    start n0, the relaxation curve (<n>, the fraction lost, the axial and internal populations at CURVE_US), the rates w and g (1/us) of
    Eq. (1) and of the loss at the excesses EXCESS, the largest relative difference of <n> from CHECKED_US on with KRYLOV_CHECK fewer Krylov
    vectors, and the slowest eigenvalues (1/ms)"""
    from . import manifold as MF
    site = cloud.Site(problem, r_um)
    L = site.build(s, min(levels, site.N), nodes)
    N, blocks = L.N, list(L.n)
    rho0 = site.initial(L, start)
    beta, V, Hm = space = L.krylov(rho0, SHIFT_US, m)
    x = L.stationary(rho0, SHIFT_US, space=space)
    level = np.concatenate([np.tile(np.arange(N), nb) for nb in blocks])                     # the axial level of each population
    state = np.concatenate([np.repeat(np.arange(nb) + sum(blocks[:b]), N) for b, nb in enumerate(blocks)])   # its internal state
    to_level = (level[:, None] == np.arange(N)[None, :]).astype(float)
    to_state = (state[:, None] == np.arange(sum(blocks))[None, :]).astype(float)
    D = np.array([np.concatenate([np.diag(L.block(v, b)) for b in range(len(blocks))]) for v in V])   # the populations of the basis

    def curve(mm):
        """the populations along the curve and their derivatives, from the first mm vectors: x(t) = beta V exp(t G) e_1"""
        G = (np.eye(mm) - np.linalg.inv(Hm[:mm, :mm])) / SHIFT_US
        Y = np.array([beta * sla.expm(t * G)[:, 0] for t in CURVE_US])
        return np.real(Y @ D[:mm]), np.real(Y @ G.T @ D[:mm])
    pops, dpops = curve(len(V))
    tr, dtr = pops.sum(axis=1), dpops.sum(axis=1)
    n_t = pops @ level / tr
    dn = (dpops @ level - n_t * dtr) / tr
    if len(V) < m:                                     # the space closed: it is invariant under the resolvent, and the curve exact
        error = 0.0
    else:
        less = curve(len(V) - LB.KRYLOV_CHECK)[0]
        late = CURVE_US >= CHECKED_US
        error = float(np.max(np.abs(less @ level / less.sum(axis=1) - n_t)[late] / n_t[late]))
    p0 = MO.thermal(site.motion, N, par.STARTS[start][1])
    n0, n_s, loss = float(p0 @ np.arange(N)), MF.occupation(L, x), L.loss_rate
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
        g = np.interp(np.log(EXCESS), np.log(ek), -dtr[rows] / tr[rows])
    else:                                              # no relaxation from above: the slowest rate of the site, and its loss rate
        rates = -lam.real[np.abs(lam) > 1e-12]
        w, g = np.full(len(EXCESS), rates.min() if len(rates) else 0.0), np.full(len(EXCESS), loss)
    return dict(r_um=float(r_um), p=site.p, N=N, blocks=blocks, n0=n0, P_start=p0, n_s=n_s, loss_per_us=loss,
                P_s=MF.motional_populations(L, x), I_s=np.concatenate(MF.internal_populations(L, x)), n_t=n_t, lost_t=1 - tr,
                P_t=(pops @ to_level) / tr[:, None], I_t=(pops @ to_state) / tr[:, None], rows=rows, settle_us=float(CURVE_US[k0]), w=w,
                g=g, krylov_error=error,
                energies_kHz=site.motion.energies(N) / T.TWO_PI * 1e3, slowest_per_ms=(lam[:8] * 1e3).tolist())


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
    ("radii", "24 instead of 16 distances from the axis", dict(radii=24), 2e-2),           # to which every quoted <n> is converged
    ("levels", "26 instead of 20 axial levels at each distance", dict(levels=26), 2e-2),
    ("orbits", "12 × 6 instead of 8 × 4 orbits", dict(energies=12, momenta=6), 2e-2),
    ("phases", "32 instead of 16 starting phases of each orbit", dict(phases=32), 2e-2),
    ("step", "time step of 1.25 instead of 2.5 µs", dict(step_us=1.25), 2e-2),
    ("nodes", "emission pattern with 16 instead of 8 Gauss–Legendre nodes", dict(nodes=16), 2e-2),
    ("krylov", "Krylov space of 36 instead of 24 vectors", dict(m=36), 2e-2),
)
CURVES_TOL = 2e-2  # the largest relative change of a local relaxation curve, from CHECKED_US on, with the Krylov space of 18 vectors


class OrbitProblem(d1.FieldProblem):
    """the problem of chapter 8 with the radial motion of the atoms (chapter 9): the local quantities at the radii, the thermal orbits of
    each start, and after(), stationary() and evolution() with the results of core.manifold for an atom, to which core.manifold dispatches"""
    quasistatic = True
    cloud = None

    def __init__(self, U_MHz, blocks=(d1.CLOCK_F1_BLOCK, d1.SECOND_F1_BLOCK), radii=RADII, levels=LEVELS, energies=ENERGIES,
                 momenta=MOMENTA, phases=PHASES, step_us=STEP_US, nodes=None, m=LB.KRYLOV_DIM):
        super().__init__(U_MHz, blocks)
        self.radii = np.linspace(0.0, cut_radius_um(), radii)
        self.levels, self.energies, self.momenta, self.phases, self.step_us, self.nodes, self.m = levels, energies, momenta, phases, step_us, nodes, m

    def variant(self, radii=None, **changes):
        """a copy of the problem with other numerical parameters (radii: their number)"""
        other = copy.copy(self)
        if radii is not None:
            other.radii = np.linspace(0.0, cut_radius_um(), radii)
        for key, value in changes.items():
            setattr(other, key, value)
        return other

    def orbits(self, start):
        return thermal_orbits(par.STARTS[start][0], self.energies, self.momenta)

    def describe_model(self):
        d = super().describe_model()
        d["radial"] = dict(radii_um=self.radii.tolist(), levels=self.levels, energies=self.energies, momenta=self.momenta, phases=self.phases,
                           step_us=self.step_us, left_out={start: self.orbits(start)[1] for start in par.STARTS})
        return d

    def tables(self, s, start="default"):
        """the local quantities at every radius, kept for the settings last computed in this process"""
        key = (s, start, self.levels, tuple(self.radii), self.m, self.nodes, self.U_MHz, repr(self.blocks_spec), getattr(self, "transverse_G", 0.0))
        if key not in _TABLES:
            if len(_TABLES) >= 4:
                _TABLES.clear()
            _TABLES[key] = [local(self, s, r, start, self.levels, self.m, self.nodes) for r in self.radii]
        return _TABLES[key]

    def _geometry(self, start):
        """the orbits, the bracketing radii of their samples with the weights of the linear interpolation, and their periods"""
        orbits, _ = self.orbits(start)
        r = np.array([o["r_um"] for o in orbits])
        j = np.clip(np.searchsorted(self.radii, r) - 1, 0, len(self.radii) - 2)
        f = np.clip((r - self.radii[j]) / (self.radii[j + 1] - self.radii[j]), 0.0, 1.0)
        return orbits, j.ravel(), f.ravel(), np.array([o["period_us"] for o in orbits])

    def integrate(self, s, start="default", times_us=(T.T_COOL_US,), from_stationary=False, populations=False):
        """Eq. (1) along every orbit of the start, from PHASES phases each: at each of times_us, <n> and the fraction still trapped of every
        atom (orbits x phases), with the cloud's axial and internal populations if asked, and the same quantities of the atoms at rest at
        their starting radii"""
        tables = self.tables(s, start)
        orbits, j, f, period = self._geometry(start)
        O, P, S = len(orbits), self.phases, SAMPLES
        along = lambda A: (1 - f)[:, None] * A[j] + f[:, None] * A[j + 1] if A.ndim > 1 else (1 - f) * A[j] + f * A[j + 1]
        stack = lambda key: np.array([q[key] for q in tables])
        rates = [step_rates(q, self.step_us) for q in tables]
        W, G = np.array([a for a, _ in rates]), np.array([b for _, b in rates])           # (radii, excesses)
        n_s, n0 = along(stack("n_s")), along(stack("n0"))
        phase0 = (np.arange(P) / P)[None, :] * period[:, None]
        base = (np.arange(O) * S)[:, None]
        where = lambda t: base + np.rint((phase0 + t) / period[:, None] * S).astype(int) % S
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
                out[i] = (n.copy(), np.exp(log_kept), where(i * dt))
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
            for (nn, kept, k), t in zip([out[i] for i in steps], times_us):
                w = (np.array([o["weight"] for o in orbits])[:, None] / P * kept).ravel()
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
        w = np.array([o["weight"] for o in r["orbits"]])[:, None] / self.phases * r["kept"][0]
        return float(np.sum(w * r["n"][0]) / w.sum()), float(1 - w.sum())

    def stationary(self, s, start="default"):
        """<n> of the cloud in its periodic stationary state, reached after LONG_US from the stationary values at the starting radii, and the
        loss rate (1/s) of the stationary states along the orbits"""
        r = self.integrate(s, start, [LONG_US], from_stationary=True)
        w = np.array([o["weight"] for o in r["orbits"]])
        tables = self.tables(s, start)
        _, j, f, _ = self._geometry(start)
        loss = np.array([q["loss_per_us"] for q in tables])
        per_orbit = ((1 - f) * loss[j] + f * loss[j + 1]).reshape(len(w), -1).mean(axis=1)
        return float(w @ r["n"][0].mean(axis=1)), float(w @ per_orbit) * 1e6

    def evolution(self, s, times_us, start="default", kept=False):
        """<n>(t), the axial populations and the internal populations at the given times (t > 0) of the atoms still trapped, and with kept the
        fraction still trapped"""
        r = self.integrate(s, start, times_us, populations=True)
        w = np.array([o["weight"] for o in r["orbits"]])[:, None] / self.phases
        n_t = [float(np.sum(w * kk * nn) / np.sum(w * kk)) for nn, kk in zip(r["n"], r["kept"])]
        out = (n_t, [list(map(float, P)) for P in r["P"]], r["I"])
        return out + ([float(np.sum(w * kk)) for kk in r["kept"]],) if kept else out

    def _start(self, start):
        """the thermal axial distribution of the start at every radius, padded to self.levels, averaged over each orbit, and the weights"""
        orbits, j, f, _ = self._geometry(start)
        P0 = []
        for r in self.radii:
            site = cloud.Site(self, r)
            N = min(self.levels, site.N)
            P0.append(np.pad(MO.thermal(site.motion, N, par.STARTS[start][1]), (0, self.levels - N)))
        P0 = np.array(P0)
        per_orbit = ((1 - f)[:, None] * P0[j] + f[:, None] * P0[j + 1]).reshape(len(orbits), SAMPLES, -1).mean(axis=1)
        return per_orbit, np.array([o["weight"] for o in orbits])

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
        w = np.array([q["weight"] for q in r["orbits"]])
        rows = []
        for i, q in enumerate(r["orbits"]):
            kept, frozen_kept = r["kept"][-1][i], r["frozen_kept"][-1][i]
            rows.append(dict(E_uK=q["E_uK"], ell=q["ell"], period_us=q["period_us"], r_min_um=q["r_min_um"], r_max_um=q["r_max_um"],
                             weight=q["weight"], n_10ms=float(kept @ r["n"][-1][i] / kept.sum()),
                             frozen_10ms=float(frozen_kept @ r["frozen_n"][-1][i] / frozen_kept.sum())))
        mean = lambda n, kept: [float(np.sum(w[:, None] * kk * nn) / np.sum(w[:, None] * kk)) for nn, kk in zip(n, kept)]
        tables = problem.tables(s, start)
        local_rows = [dict(r_um=q["r_um"], p=q["p"], N=q["N"], n0=q["n0"], n_s=q["n_s"],
                           n_10ms=float(np.interp(np.log(T.T_COOL_US), np.log(CURVE_US), q["n_t"])),
                           w_first_per_ms=float(-np.log(max(np.interp(np.log(1e3), np.log(CURVE_US), q["n_t"]) - q["n_s"], 1e-12)
                                                        / (q["n0"] - q["n_s"]))),
                           w_slow_per_ms=float(q["w"][0] * 1e3), krylov_error=q["krylov_error"]) for q in tables]
        # three orbits of the smallest angular momentum, which pass closest to the axis, reaching from the axis to 0.3, 0.6 and 0.9 times
        # the cut, each from its first phase, at the outer turning point
        n_s = np.array([q["n_s"] for q in tables])
        picks = [int(np.argmin([abs(q["r_max_um"] - x * cut_radius_um()) + 10 * q["ell"] for q in r["orbits"]])) for x in (0.3, 0.6, 0.9)]
        examples = []
        for i in picks:
            q = r["orbits"][i]
            radius = q["r_um"][np.rint(EXAMPLE_US / q["period_us"] * SAMPLES).astype(int) % SAMPLES]
            examples.append(dict(index=i, E_uK=q["E_uK"], ell=q["ell"], period_us=q["period_us"], r_max_um=q["r_max_um"],
                                 times_us=EXAMPLE_US.tolist(), n=[float(nn[i, 0]) for nn in fine["n"]], r_um=radius.tolist(),
                                 n_s=np.interp(radius, problem.radii, n_s).tolist()))
        out[start] = dict(orbits=rows, n_t=mean(r["n"], r["kept"]), frozen_n_t=mean(r["frozen_n"], r["frozen_kept"]),
                          n_10ms=mean(r["n"], r["kept"])[-1], frozen_10ms=mean(r["frozen_n"], r["frozen_kept"])[-1],
                          left_out=problem.orbits(start)[1], local=local_rows, examples=examples)
    O.save(directory, "orbits.json", dict(times_us=[float(t) for t in O.CURVE_TIMES_US if t > 0], cut_um=cut_radius_um(), starts=out))
