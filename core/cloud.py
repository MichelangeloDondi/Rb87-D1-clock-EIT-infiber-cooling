"""The cloud across the fiber core, from chapter 8 on: atoms frozen at thermal radial positions.

An atom at the distance r from the fiber axis experiences the LP01 intensity profile p(r) of core.trap.profile in every beam: the lattice is
p(r) times as deep, so that its site is that of a lattice of p(r) times the power (core.motion.Lattice), with the axial frequency
omega_z p^1/2 and the Lamb-Dicke parameter eta p^-1/4; the Stark shifts of the lattice scale with p(r); and the Rabi frequency of every
795 nm tone scales with p(r)^1/2, since the 795 nm mode has the profile of the lattice mode (core.parameters). The frequencies of the tones
are those set on the axis, so that the local detunings follow the local Stark shifts.

The trapped population, the same in chapters 8, 9 and 10. The atoms are thermal in the radial potential V(r) = U (1 - p(r)) at the radial
temperature T_r of the start, and in the bound axial levels of the site where they are at its axial temperature T_ax. The population is
the radially bound atoms, of radial energy E below the depth U, whose radial orbit stays inside the cut r_cut, where the local depth falls to
PROFILE_MIN of its value on the axis: with the angular momentum m L, the outer turning point lies inside the cut when
E <= V(r_cut) + m L^2 / 2 r_cut^2. Above the depth an orbit of large angular momentum can also turn inside the cut, but only the exact
conservation of the angular momentum holds it there, which a core that is not exactly circular breaks; such atoms are left out with the
others above the depth. The criterion leaves out every atom that can reach the wall of the core, and the bound atoms whose orbits reach
beyond the cut; their weight is reported (left_out). Of the atoms at the distance r, whose velocities have the two-dimensional
Maxwell-Boltzmann distribution, it keeps the fraction

    K(r) = Prob[ v_r^2 + (1 - r^2 / r_cut^2) v_phi^2 <= 2 (V(r_cut) - V(r)) / m  and  v_r^2 + v_phi^2 < 2 (U - V(r)) / m ],     (1)

and the atoms of the population are distributed in r as

    P(r) dr ∝ r exp(-V(r) / k_B T_r) K(r) A(r) dr,      A(r) = sum_n exp(-E_n(r) / k_B T_ax),                              (2)

with E_n(r) the energy of the bound axial level n of the local site above the bottom of the potential. A(r) is the axial partition function
of the site times exp(-E_0(r) / k_B T_ax): off the axis the site is shallower and its levels lie closer, so that A(r) is about three times
larger at the cut than on the axis at 30 uK. The energies E_n - E_0 are those of the diagonalized site (core.motion.Lattice), and the
zero-point energy E_0 = hbar omega_z / 2 - E_r / 4, with E_r the recoil energy of a lattice photon, is that of the expansion of the site to
fourth order in z (core/motion.py); its next order changes it by less than 1e-4 k_B T_ax at 15 uK, out to the wall. The radial integral is
a Gauss-Legendre quadrature of NODES points on [0, r_cut]. <n> of the cloud is the mean over the atoms still trapped:
sum_k w_k (1 - l_k) n_k / sum_k w_k (1 - l_k), with n_k and l_k the occupation and the lost fraction at r_k.
"""
from dataclasses import replace
from functools import lru_cache
import numpy as np
from scipy.integrate import quad, trapezoid
from scipy.optimize import brentq
from scipy.special import erf
import config
from . import constants as k, d1, motion as MO, parameters as par, threelevel as T, trap

NODES = 6
PROFILE_MIN = 0.1
AXIAL_POINTS = 65                  # radii of the table of A(r), uniform from the axis to the wall of the core


@lru_cache(maxsize=None)
def _lattice(power_W):
    return MO.Lattice(power_W)


def cut_radius_um():
    """the radius of the cut, where the local depth falls to PROFILE_MIN of its value on the axis"""
    return brentq(lambda r: float(trap.profile(r)) - PROFILE_MIN, 0.0, 0.999 * trap.core_radius_um())


def wall_radius_um():
    """the radius of the wall of the core: that of the circle inscribed in its contour (config.FIBER_CORE_DIAMETER_UM). It must lie inside
    the zero of the guided mode, beyond which trap.profile is set to zero"""
    r = 0.5 * config.FIBER_CORE_DIAMETER_UM
    if r >= trap.core_radius_um():
        raise ValueError("the wall of the core, %.2f um, lies beyond the zero of the mode, %.2f um" % (r, trap.core_radius_um()))
    return r


def radial_potential_uK(r_um):
    """V(r) = U (1 - p(r)), uK"""
    return trap.depth_uK() * (1 - trap.profile(r_um))


def kept_fraction(r_um, T_uK):
    """K(r) of Eq. (1): the fraction of the thermal atoms at the distance r_um from the axis, at the radial temperature T_uK, that are
    radially bound and whose orbits stay inside the cut. With the velocity components u_r, u_phi in units of (k_B T / m)^1/2, which are
    standard normal, K is the probability of u_r^2 + c u_phi^2 <= 2 D and u_r^2 + u_phi^2 < 2 D_U, with c = 1 - r^2 / r_cut^2,
    D = (V(r_cut) - V(r)) / k_B T and D_U = (U - V(r)) / k_B T, integrated over u_phi"""
    r_cut, r = cut_radius_um(), float(r_um)
    if r >= r_cut:
        return 0.0
    U = trap.depth_uK()
    D = U * (float(trap.profile(r)) - PROFILE_MIN) / T_uK
    DU = (U - float(radial_potential_uK(r))) / T_uK
    c = 1.0 - (r / r_cut) ** 2
    top = min(np.sqrt(2 * D / c), np.sqrt(2 * DU))
    f = lambda u: np.exp(-0.5 * u * u) * erf(np.sqrt(max(min(2 * D - c * u * u, 2 * DU - u * u), 0.0) / 2))
    return float(np.sqrt(2 / np.pi) * quad(f, 0.0, top, limit=200)[0])


@lru_cache(maxsize=None)
def _axial_levels(points=AXIAL_POINTS):
    """at radii uniform from the axis to the wall: the energies (kHz) of the bound axial levels of the local site above its ground level,
    and its zero-point energy E_0 = hbar omega_z / 2 - E_r / 4 (kHz)"""
    radii = np.linspace(0.0, wall_radius_um(), points)
    Er = trap.recoil_kHz(config.TRAP_WAVELENGTH_NM)
    levels = []
    for r in radii:
        site = MO.Lattice(config.TRAP_POWER_W * float(trap.profile(r)))
        levels.append((site.E[:site.bound] * 1e3, 0.5 * site.wz / (2 * np.pi) * 1e3 - 0.25 * Er))
    return radii, levels


@lru_cache(maxsize=None)
def _axial_weights(T_uK):
    radii, levels = _axial_levels()
    kT = k.KHZ_PER_UK * T_uK
    A = np.array([np.exp(-E0 / kT) * np.exp(-E / kT).sum() for E, E0 in levels])
    return radii, A / A[0]


def axial_weight(r_um, T_uK):
    """A(r) of Eq. (2) at the axial temperature T_uK, relative to its value on the axis: linear between the radii of the table, which reach
    the wall of the core"""
    radii, A = _axial_weights(float(T_uK))
    return np.interp(r_um, radii, A)


def radial_density(r_um, start):
    """P(r) of Eq. (2) for the start, unnormalized: the density of the atoms of the population in the distance from the axis"""
    T_r, T_ax = par.STARTS[start]
    r = float(r_um)
    return r * np.exp(-float(radial_potential_uK(r)) / T_r) * kept_fraction(r, T_r) * float(axial_weight(r, T_ax))


@lru_cache(maxsize=None)
def left_out(start):
    """the population of the start against the thermal distribution of the atoms inside the core, up to its wall, both with the axial weight
    A(r): kept, the fraction in the population; unbound, the fraction above the depth U; and beyond, the fraction of the bound atoms whose
    orbits reach beyond the cut, so that (1 - unbound) (1 - beyond) = kept"""
    T_r, T_ax = par.STARTS[start]
    U, r_cut, r_wall = trap.depth_uK(), cut_radius_um(), wall_radius_um()
    base = lambda r: r * np.exp(-float(radial_potential_uK(r)) / T_r) * float(axial_weight(r, T_ax))
    knots = lambda top: dict(limit=400, points=[r for r in _axial_levels()[0] if 0.0 < r < top])      # where A(r) is interpolated
    total = quad(base, 0.0, r_wall, **knots(r_wall))[0]
    unbound = quad(lambda r: base(r) * np.exp(-(U - float(radial_potential_uK(r))) / T_r), 0.0, r_wall, **knots(r_wall))[0]
    kept = quad(lambda r: base(r) * kept_fraction(r, T_r), 0.0, r_cut, **knots(r_cut))[0]
    return dict(kept=float(kept / total), unbound=float(unbound / total), beyond=float(1 - kept / (total - unbound)))


def radial_nodes(start, n=NODES):
    """the radii (um) and the normalized weights of Eq. (2) at n Gauss-Legendre points on [0, r_cut], and the fraction of the thermal
    distribution inside the core that the population leaves out (left_out), for the start"""
    r_cut = cut_radius_um()
    x, w = np.polynomial.legendre.leggauss(n)
    r = 0.5 * r_cut * (x + 1)
    w = 0.5 * r_cut * w * np.array([radial_density(ri, start) for ri in r])
    return r, w / w.sum(), 1 - left_out(start)["kept"]


class Site:
    """an atom frozen at the radius r_um, for the problem of the cloud (a core.d1.FieldProblem): build and initial as for a problem. With
    uniform, the cooling light keeps its Rabi frequencies on the axis while the lattice follows the profile, as beams much wider than the
    lattice do. A problem with the attribute wide has such light everywhere"""
    uniform = False

    def __init__(self, problem, r_um, uniform=None):
        self.problem, self.r_um, self.uniform = problem, float(r_um), getattr(problem, "wide", False) if uniform is None else uniform
        self.p = float(trap.profile(self.r_um))
        self.power_W = config.TRAP_POWER_W * self.p
        line = getattr(getattr(problem, "model", None), "S", None)       # the line of the light: its photons set the Lamb-Dicke parameter
        self.eta = T.ETA * getattr(line, "eta_ratio", 1.0) * self.p ** -0.25
        self.U_MHz = problem.U_MHz * self.p
        self._model = None

    @property
    def motion(self):
        return _lattice(self.power_W)

    @property
    def N(self):
        return self.motion.bound

    def model(self, s):
        """the model of the site at the settings s. A field across the axis is refused: its coherent model (core.d1.CoherentModel), its
        initial states and its populations are tested for one atom on the axis only (core.d1.FieldProblem.model_at)"""
        B, Bt = s.B_G, getattr(self.problem, "transverse_G", 0.0)
        if Bt != 0:
            raise NotImplementedError("the cloud is computed with a field along the axis only, not with %g G across it" % Bt)
        line, tensor = getattr(self.problem, "line", "D1"), getattr(self.problem, "tensor", "diagonal")
        S = d1.Structure(B, self.U_MHz, getattr(s, "tilt", 0.0), line, tensor)                    # settings of core.stretched carry the angle of the field
        spec = self.problem.blocks_spec
        coherent = tensor == "full" or getattr(self.problem, "coherent", False)
        kind = d1.CoherentModel if coherent else d1.Model                 # as core.d1.FieldProblem.model_at
        model = kind(S, block=spec[0], motion=self.motion, extra_blocks=spec[1:])
        model.emission_tilt = getattr(s, "tilt", 0.0)
        model.every_path = getattr(self.problem, "every_path", False)
        return model

    def build(self, s, N=None, nodes=None):
        tones, probe, control = s.tones(self.problem.model_at(s.B_G, getattr(self.problem, "transverse_G", 0.0)))
        amp = 1.0 if self.uniform else np.sqrt(self.p)
        self._model = self.model(s)
        tones = s.local(tones, self._model.S, amp) if hasattr(s, "local") else [replace(t, rabi0_MHz=amp * t.rabi0_MHz) for t in tones]
        # a problem that has weighed its own near Raman pairs (core.pumping.PumpProblem) sets secular to False
        return self._model.build(tones, probe, control, N or self.N, eta=self.eta, nodes=nodes, secular=getattr(self.problem, "secular", True))

    def initial(self, L, start):
        return self._model.start(L, par.STARTS[start][1], state=getattr(self.problem, "start_state", (1, -1)))

    def thermal(self, T_uK):
        return MO.thermal(self.motion, self.N, T_uK)


class CloudProblem(d1.FieldProblem):
    """the problem of chapter 7 for the population of Eq. (2): cloud[start] holds the sites, their weights and the fraction of the thermal
    distribution that the population leaves out"""

    def __init__(self, U_MHz, blocks=(d1.CLOCK_F1_BLOCK, d1.SECOND_F1_BLOCK), n=NODES, line="D1", tensor="diagonal"):
        super().__init__(U_MHz, blocks, line, tensor)
        self.cloud = {}
        for start in par.STARTS:
            r, w, beyond = radial_nodes(start, n)
            self.cloud[start] = dict(sites=[Site(self, ri) for ri in r], weights=w, beyond=beyond)

    def describe_model(self):
        d = super().describe_model()
        d["cloud"] = {start: dict(r_um=[s.r_um for s in c["sites"]], weights=list(map(float, c["weights"])), beyond=float(c["beyond"]))
                      for start, c in self.cloud.items()}
        return d


def local_resonance(problem, x, r_um, uniform=False):
    """the closed-form position of the narrow resonance for an atom at the distance r_um from the axis, at the settings of the coordinates x,
    whose tones are set on the axis: the local control detuning Delta(r) (MHz), which grows off the axis as the Stark shift of the lattice
    falls; the light shift delta_+(r) of the narrow dressed state and its width gamma_+(r) (kHz), from core.dressed at Delta(r) and the local
    Rabi frequency Omega p(r)^1/2; the local axial frequency omega_z(r) (kHz); the local two-photon detuning delta_eff(r) between the
    light-shifted clock states (kHz); and the offset epsilon(r) = delta_+ - omega_z - delta_eff of the narrow resonance from the red
    sideband (kHz), which on the axis is the coordinate epsilon of x. With uniform, the Rabi frequencies keep their values on the axis"""
    from . import dressed
    s = problem.settings(np.asarray(x, float))
    tones, probe, control = s.tones(problem.model)
    site = Site(problem, r_um, uniform)
    amp = 1.0 if uniform else np.sqrt(site.p)
    M = site.model(s)
    S = M.S
    Delta = tones[control].f_MHz - S.transition_MHz(d1.G2, d1.E0)
    D, Om = T.TWO_PI * Delta, s.Omega * amp
    dplus = dressed.narrow_shift(D, Om) / T.TWO_PI * 1e3
    gplus = dressed.dressed_widths(D, Om, S.gamma)[0] / T.TWO_PI * 1e3
    local = [replace(t, rabi0_MHz=amp * t.rabi0_MHz) for t in tones]
    s1, s2 = d1.clock_shifts(M, local, probe, control)
    bare = tones[probe].f_MHz - tones[control].f_MHz - (S.transition_MHz(d1.G1, d1.E0) - S.transition_MHz(d1.G2, d1.E0))
    delta_eff = 1e3 * bare + (s1 - s2) / T.TWO_PI * 1e3
    wz = site.motion.wz / T.TWO_PI * 1e3
    return dict(Delta_MHz=float(Delta), delta_plus_kHz=float(dplus), gamma_plus_kHz=float(gplus), omega_z_kHz=float(wz),
                delta_eff_kHz=float(delta_eff), epsilon_kHz=float(dplus - wz - delta_eff))


def _site_point(args):
    from . import manifold as MF
    problem, r_um, x, uniform = args
    site = Site(problem, r_um, uniform)
    n, lost = MF.after(site, problem.settings(np.array(x)))
    return dict(r_um=float(r_um), p=site.p, N=site.N, n_10ms=float(n), lost=float(lost), **local_resonance(problem, x, r_um, uniform))


def _quadrature_site(args):
    """<n> after 10 ms with the fraction lost, and the stationary <n>, of the site at r_um, with the levels that the cloud gives it"""
    from . import manifold as MF
    problem, r_um, x, start = args
    site, s = Site(problem, r_um), problem.settings(np.array(x))
    n, lost = MF.after(site, s, None, start)
    n_ss = MF.stationary(site, s, MF._local_N(problem, site, MF.N_STATIONARY, cap=True))[0]
    return n, lost, n_ss


def run_quadrature(problem, directory, start="default", nodes=2 * NODES, workers=None):
    """the radial quadrature of Eq. (2) tested at the optimum of the start: <n> after 10 ms of the atoms still trapped and the stationary
    <n>, with nodes Gauss-Legendre radii in place of NODES, against the values at the optimum; written to quadrature.json"""
    from multiprocessing import Pool
    from . import manifold as MF, optimize as O
    opt = O.load(directory, O.filename("optimum", start))
    x = opt["refinement"]["x"]
    r, w, _ = radial_nodes(start, nodes)
    with Pool(workers or MF.WORKERS) as pool:
        out = np.array(pool.map(_quadrature_site, [(problem, ri, x, start) for ri in r], chunksize=1))
    kept = w * (1 - out[:, 1])
    n_10ms, n_ss = float(kept @ out[:, 0] / kept.sum()), float(w @ out[:, 2])
    O.save(directory, "quadrature.json", dict(start=start, nodes=nodes, nodes_optimum=NODES, r_um=r.tolist(), weights=w.tolist(),
                                              n_10ms=n_10ms, n_ss=n_ss, n_10ms_optimum=opt["n_10ms"], n_ss_optimum=opt["n_ss"],
                                              change_10ms=n_10ms / opt["n_10ms"] - 1, change_ss=n_ss / opt["n_ss"] - 1))


def run_sites(problem, directory, points=12, workers=None, previous=None):
    """<n> after 10 ms from the default start at the settings of the default optimum against the distance from the axis, at points radii
    from the axis to the cut, with the closed-form position of the narrow resonance at each radius (local_resonance); the same at the
    coordinates previous, the optimum of the previous chapter, found for an atom on the axis, when they are given; the same at the default
    optimum with the 795 nm intensity held at its value on the axis (Site, uniform); and the radial distribution of Eq. (2) of each start,
    from the axis to the wall; written to sites.json"""
    from multiprocessing import Pool
    from . import manifold as MF, optimize as O
    x = O.load(directory, "optimum.json")["refinement"]["x"]
    r_cut = cut_radius_um()
    radii = np.linspace(0.0, r_cut, points)
    jobs = [(problem, r, list(x), False) for r in radii] + [(problem, r, list(x), True) for r in radii]
    if previous is not None:
        jobs += [(problem, r, list(map(float, previous)), False) for r in radii]
    with Pool(workers or MF.WORKERS) as pool:
        rows = pool.map(_site_point, jobs, chunksize=1)
    grid = np.linspace(0.0, wall_radius_um(), 200)
    dist = {}
    for start, (T_r, _) in par.STARTS.items():
        P = np.array([radial_density(r, start) for r in grid])
        dist[start] = dict(T_radial_uK=T_r, P=list(map(float, P / trapezoid(P, grid))), beyond=float(problem.cloud[start]["beyond"]))
    out = dict(r_cut_um=float(r_cut), sites=rows[:points], uniform=rows[points:2 * points], grid_um=list(map(float, grid)),
               distributions=dist)
    if previous is not None:
        out["previous"] = dict(x=list(map(float, previous)), sites=rows[2 * points:])
    O.save(directory, "sites.json", out)
