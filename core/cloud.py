"""The cloud across the fiber core, from chapter 8 on: atoms frozen at thermal radial positions.

An atom at the distance r from the fiber axis sees the LP01 intensity profile p(r) of core.trap.profile in every beam: the lattice is
p(r) times as deep, so that its site is that of a lattice of p(r) times the power (core.motion.Lattice), with the axial frequency
omega_z p^1/2 and the Lamb-Dicke parameter eta p^-1/4; the Stark shifts of the lattice scale with p(r); and the Rabi frequency of every
795 nm tone scales with p(r)^1/2, since the 795 nm mode has the profile of the lattice mode (core.parameters). The frequencies of the tones
are those set on the axis, so that the local detunings follow the local Stark shifts. The atoms are distributed in r as in thermal
equilibrium in the radial potential U (1 - p(r)) at the radial temperature of the start,

    P(r) dr ∝ r exp(-U (1 - p(r)) / k_B T_r) dr,   r < a,                                       (1)

with a the core radius, and the cloud is cut where the local depth falls below PROFILE_MIN of the axial depth; the weight of the atoms
beyond the cut is reported. The radial integral is a Gauss-Legendre quadrature of NODES points on [0, r_cut]. <n> of the cloud is the mean
over the atoms still trapped: sum_k w_k (1 - l_k) n_k / sum_k w_k (1 - l_k), with n_k and l_k the occupation and the lost fraction at r_k.
"""
from dataclasses import replace
from functools import lru_cache
import os
import numpy as np
from scipy.integrate import quad, trapezoid
from scipy.optimize import brentq
import config
from . import d1, motion as MO, parameters as par, threelevel as T, trap

NODES = 6
PROFILE_MIN = 0.1


@lru_cache(maxsize=None)
def _lattice(power_W):
    return MO.Lattice(power_W)


def radial_nodes(T_uK, n=NODES):
    """the radii (um), the normalized weights of Eq. (1) inside the cut, and the weight beyond it, for the radial temperature T_uK"""
    U, a = trap.depth_uK(), trap.core_radius_um()
    P = lambda r: r * np.exp(-U * (1 - float(trap.profile(r))) / T_uK)
    r_cut = brentq(lambda r: float(trap.profile(r)) - PROFILE_MIN, 0.0, 0.999 * a)
    x, w = np.polynomial.legendre.leggauss(n)
    r = 0.5 * r_cut * (x + 1)
    w = 0.5 * r_cut * w * np.array([P(ri) for ri in r])
    total = quad(P, 0.0, a, limit=200)[0]
    return r, w / w.sum(), 1 - w.sum() / total


class Site:
    """an atom frozen at the radius r_um, for the problem of the cloud (a core.d1.FieldProblem): build and initial as for a problem"""

    def __init__(self, problem, r_um):
        self.problem, self.r_um = problem, float(r_um)
        self.p = float(trap.profile(self.r_um))
        self.power_W = config.TRAP_POWER_W * self.p
        self.eta = T.ETA * self.p ** -0.25
        self.U_MHz = problem.U_MHz * self.p
        self._model = None

    @property
    def motion(self):
        return _lattice(self.power_W)

    @property
    def N(self):
        return self.motion.bound

    def model(self, s):
        B, Bt = s.B_G, getattr(self.problem, "transverse_G", 0.0)
        size = np.hypot(B, Bt)
        S = d1.Structure(size if B >= 0 else -size, self.U_MHz, np.arctan2(abs(Bt), abs(B)))
        spec = self.problem.blocks_spec
        return d1.Model(S, block=spec[0], motion=self.motion, extra_blocks=spec[1:])

    def build(self, s, N=None, nodes=None):
        tones, probe, control = s.tones(self.problem.model_at(s.B_G, getattr(self.problem, "transverse_G", 0.0)))
        amp = np.sqrt(self.p)
        tones = [replace(t, rabi0_MHz=amp * t.rabi0_MHz) for t in tones]
        self._model = self.model(s)
        return self._model.build(tones, probe, control, N or self.N, eta=self.eta, nodes=nodes)

    def initial(self, L, start):
        return self._model.start(L, par.STARTS[start][1])

    def thermal(self, T_uK):
        return MO.thermal(self.motion, self.N, T_uK)


class CloudProblem(d1.FieldProblem):
    """the problem of chapter 7 for the cloud of Eq. (1): cloud[start] holds the sites, their weights and the weight beyond the cut"""

    def __init__(self, U_MHz, blocks=(d1.CLOCK_F1_BLOCK, d1.SECOND_F1_BLOCK), n=NODES):
        super().__init__(U_MHz, blocks)
        self.cloud = {}
        for start, (T_r, _) in par.STARTS.items():
            r, w, beyond = radial_nodes(T_r, n)
            self.cloud[start] = dict(sites=[Site(self, ri) for ri in r], weights=w, beyond=beyond)

    def describe_model(self):
        d = super().describe_model()
        d["cloud"] = {start: dict(r_um=[s.r_um for s in c["sites"]], weights=list(map(float, c["weights"])), beyond=float(c["beyond"]))
                      for start, c in self.cloud.items()}
        return d


def _site_point(args):
    from . import manifold as MF
    problem, r_um, x = args
    site = Site(problem, r_um)
    n, lost = MF.after(site, problem.settings(np.array(x)))
    return dict(r_um=float(r_um), p=site.p, N=site.N, n_10ms=float(n), lost=float(lost))


def run_sites(problem, directory, points=12, workers=None):
    """<n> after 10 ms from the default start at the settings of the default optimum against the distance from the axis, at points radii
    from the axis to the cut, and the radial distribution of Eq. (1) of each start; written to sites.json"""
    from multiprocessing import Pool
    from . import manifold as MF, optimize as O
    x = O.load(directory, "optimum.json")["refinement"]["x"]
    r_cut = brentq(lambda r: float(trap.profile(r)) - PROFILE_MIN, 0.0, 0.999 * trap.core_radius_um())
    radii = np.linspace(0.0, r_cut, points)
    with Pool(workers or MF.WORKERS) as pool:
        rows = pool.map(_site_point, [(problem, r, x) for r in radii], chunksize=1)
    U, a = trap.depth_uK(), trap.core_radius_um()
    grid = np.linspace(0.0, a, 200)
    dist = {}
    for start, (T_r, _) in par.STARTS.items():
        P = grid * np.exp(-U * (1 - np.array([float(trap.profile(r)) for r in grid])) / T_r)
        dist[start] = dict(T_radial_uK=T_r, P=list(map(float, P / trapezoid(P, grid))), beyond=float(problem.cloud[start]["beyond"]))
    O.save(directory, "sites.json", dict(r_cut_um=float(r_cut), sites=rows, grid_um=list(map(float, grid)), distributions=dist))


# chapter 9: the radial motion, averaged over each atom's orbit ------------------------------------------------------------------------------
ORBIT_ENERGIES, ORBIT_RADII = 4, 3


def averaged(Ls, weights):
    """the generator sum_k w_k L_k of generators with the same blocks and axial levels (core.lindblad.BlockLindblad): the Hamiltonians and
    decay operators averaged, the jumps of every L_k kept with their amplitudes scaled by w_k^1/2"""
    from . import lindblad as LB
    blocks, _, _, _, _, N = Ls[0].inputs
    H = [sum(w * L.inputs[1][b] for w, L in zip(weights, Ls)) for b in range(len(blocks))]
    K = [sum(w * L.inputs[2][b] for w, L in zip(weights, Ls)) for b in range(len(blocks))]
    jumps, kernels = [], []
    for w, L in zip(weights, Ls):
        offset = len(kernels)
        kernels += L.inputs[4]
        jumps += [(t, src, np.sqrt(w) * np.asarray(A, complex), q + offset) for t, src, A, q in L.inputs[3]]
    return LB.BlockLindblad(blocks, H, K, jumps, kernels, N)


def orbit_nodes(T_uK, energies=ORBIT_ENERGIES, radii=ORBIT_RADII):
    """the orbits of a thermal cloud of radial temperature T_uK in the radial potential V(r) = U (1 - p(r)): for each radial energy E, the
    radii that the atoms of that energy visit and their weights. In two dimensions the atoms of one energy, over all their angular momenta,
    fill the area V(r) < E uniformly, since the integral of delta(E - p^2/2m - V) over the momentum plane is 2 pi m for every r; the
    energies are thermal with the density of states proportional to that area, P(E) ∝ pi r_E^2 exp(-E / k_B T_r). Returns a list of
    (radii, weights within the orbit, energy in uK), the weights of the energies, and the weight of the energies beyond that of the cut"""
    U = trap.depth_uK()
    r_cut = brentq(lambda r: float(trap.profile(r)) - PROFILE_MIN, 0.0, 0.999 * trap.core_radius_um())
    E_cut = U * (1 - PROFILE_MIN)
    r_of = lambda E: brentq(lambda r: U * (1 - float(trap.profile(r))) - E, 0.0, r_cut) if E < E_cut else r_cut
    PE = lambda E: r_of(E) ** 2 * np.exp(-E / T_uK)
    x, w = np.polynomial.legendre.leggauss(energies)
    E = 0.5 * E_cut * (x + 1)
    wE = 0.5 * E_cut * w * np.array([PE(e) for e in E])
    total = quad(PE, 0.0, E_cut, limit=200)[0] + quad(lambda e: r_cut ** 2 * np.exp(-e / T_uK), E_cut, U, limit=200)[0]
    u, wu = np.polynomial.legendre.leggauss(radii)            # uniform in area: r = r_E (v)^1/2 with v uniform on [0, 1]
    v, wv = 0.5 * (u + 1), 0.5 * wu
    orbits = [(r_of(e) * np.sqrt(v), wv / wv.sum(), float(e)) for e in E]
    return orbits, wE / wE.sum(), 1 - wE.sum() / total


class Orbit:
    """the atoms of one radial energy: the generator averaged over the radii they visit, on the axial levels that every one of these sites
    keeps (each level following adiabatically the site it is in, since the radial motion is a hundred times slower than the axial one)"""

    def __init__(self, problem, radii, weights, E_uK=None):
        self.E_uK = E_uK
        self.sites = [Site(problem, r) for r in radii]
        self.weights = np.asarray(weights, float)
        self.r_um = float(np.sqrt(self.weights @ np.asarray(radii) ** 2))
        self._model = None

    @property
    def N(self):
        return min(site.N for site in self.sites)

    def build(self, s, N=None, nodes=None):
        N = N or self.N
        Ls = [site.build(s, N, nodes) for site in self.sites]
        self._model = self.sites[0]._model
        return averaged(Ls, self.weights)

    def thermal(self, T_uK):
        p = sum(w * MO.thermal(site.motion, self.N, T_uK) for w, site in zip(self.weights, self.sites))
        return p / p.sum()

    def initial(self, L, start):
        b, i = self._model.where[("ground", (1, -1))]
        out = [np.zeros((n * L.N, n * L.N), complex) for n in L.n]
        out[b][i * L.N:(i + 1) * L.N, i * L.N:(i + 1) * L.N] = np.diag(self.thermal(par.STARTS[start][1])[:L.N] /
                                                                      self.thermal(par.STARTS[start][1])[:L.N].sum())
        return L.from_blocks(out)


class OrbitProblem(d1.FieldProblem):
    """the problem of chapter 7 for the thermal cloud with its radial motion (chapter 9): cloud[start] holds one Orbit per radial energy,
    the weights of the energies and the weight beyond the cut"""

    def __init__(self, U_MHz, blocks=(d1.CLOCK_F1_BLOCK, d1.SECOND_F1_BLOCK)):
        super().__init__(U_MHz, blocks)
        self.cloud = {}
        for start, (T_r, _) in par.STARTS.items():
            orbits, w, beyond = orbit_nodes(T_r)
            self.cloud[start] = dict(sites=[Orbit(self, r, wr, E) for r, wr, E in orbits], weights=w, beyond=beyond)

    def describe_model(self):
        d = super().describe_model()
        d["orbits"] = {start: dict(r_rms_um=[o.r_um for o in c["sites"]], weights=list(map(float, c["weights"])), beyond=float(c["beyond"]))
                       for start, c in self.cloud.items()}
        return d


def _orbit_point(args):
    from . import manifold as MF
    problem, start, k, x = args
    orbit = problem.cloud[start]["sites"][k]
    n, lost = MF.after(orbit, problem.settings(np.array(x)), start=start)
    return dict(start=start, E_uK=orbit.E_uK, r_rms_um=orbit.r_um, r_max_um=float(max(site.r_um for site in orbit.sites)), N=orbit.N,
                n_10ms=float(n),
                lost=float(lost))


def _frozen_point(args):
    from . import manifold as MF
    problem, start, x = args
    return start, MF.after(problem, problem.settings(np.array(x)), start=start)[0]


def run_orbits(problem, directory, workers=None, starts=None):
    """<n> after 10 ms of each orbit of each of the starts (all by default) whose optimum exists, at that optimum, and of the frozen cloud of chapter 8 (CloudProblem) at
    the same settings; written to orbits.json"""
    from multiprocessing import Pool
    from . import manifold as MF, optimize as O
    starts = [start for start in (starts or par.STARTS) if os.path.exists(os.path.join(directory, O.filename("optimum", start)))]
    xs = {start: O.load(directory, O.filename("optimum", start))["refinement"]["x"] for start in starts}
    frozen = CloudProblem(problem.U_MHz, problem.blocks_spec)
    with Pool(workers or MF.WORKERS) as pool:
        rows = pool.map(_orbit_point, [(problem, start, k, xs[start]) for start in starts
                                       for k in range(len(problem.cloud[start]["sites"]))], chunksize=1)
        froz = dict(pool.map(_frozen_point, [(frozen, start, xs[start]) for start in starts], chunksize=1))
    O.save(directory, "orbits.json", dict(orbits=rows, weights={start: list(map(float, problem.cloud[start]["weights"])) for start in starts},
                                          beyond={start: float(problem.cloud[start]["beyond"]) for start in starts}, frozen=froz))
