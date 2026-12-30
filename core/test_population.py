"""Tests of the trapped population of chapters 8 to 10 (core/cloud.py, core/orbits.py, core/trajectories.py): the radially bound atoms whose
orbit stays inside the cut, every such orbit included, with the axial partition function of the local site in their radial weights, the
same in the three chapters, and a thermal start that the kept axial levels hold. Every reference is computed here independently of the
modules: the kept fraction of the atoms at a radius from the Gaussian measure of their velocities in polar coordinates, the axial weight
from the levels of the site and the exact zero-point energy of its Hamiltonian, and the averages by adaptive quadrature in the distance from
the axis."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import numpy as np
from scipy.integrate import quad
from scipy.interpolate import PchipInterpolator
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config                                                                          # noqa: E402
from core import cloud, constants as k, motion, oscillator as osc, orbits as OB, parameters as par, trajectories as TR, trap  # noqa: E402
from core.checks import report, finish                                                 # noqa: E402

T_r, T_ax = par.STARTS["default"]
U, r_cut, r_wall = trap.depth_uK(), OB.cut_radius_um(), 0.5 * config.FIBER_CORE_DIAMETER_UM
V = lambda r: U * (1 - float(trap.profile(r)))
kT = k.KHZ_PER_UK * T_ax


def kept(r, T=T_r):
    """the fraction of the thermal atoms at r below the depth, E < U, whose orbits stay inside the cut, E <= V(r_cut) + m L^2 / 2 r_cut^2:
    the Gaussian measure of u_r^2 + c u_phi^2 <= 2 D and u_r^2 + u_phi^2 < 2 D_U, with c = 1 - r^2 / r_cut^2, D = (V(r_cut) - V(r)) / k_B T
    and D_U = (U - V(r)) / k_B T, in polar coordinates (rho, theta) of the velocity plane, where the radial integral is
    1 - exp(-rho_max^2 / 2)"""
    if r >= r_cut:
        return 0.0
    D, DU, c = (V(r_cut) - V(r)) / T, (U - V(r)) / T, 1 - (r / r_cut) ** 2
    theta = np.linspace(0, 2 * np.pi, 40001)[:-1]
    return float(np.mean(1 - np.exp(-np.minimum(D / (np.cos(theta) ** 2 + c * np.sin(theta) ** 2), DU))))


def site(r):
    """the bound levels (kHz, above the ground level) of the site at r, and the sum over them of exp(-E_n / k_B T_ax) with E_n above the
    bottom of the potential, the zero-point energy from the site Hamiltonian of core.motion"""
    P = config.TRAP_POWER_W * float(trap.profile(r))
    L = motion.Lattice(P)
    wz, Ud = trap.axial_frequency_kHz(P) * 1e-3, trap.depth_MHz(P)
    eta_t = k.D1["wavelength_nm"] / config.TRAP_WAVELENGTH_NM * trap.lamb_dicke(P)
    a = osc.lowering(motion.NB)
    lam, W = np.linalg.eigh(a + a.T)
    Vg = np.where(np.abs(eta_t * lam) <= np.pi / 2, Ud * np.sin(eta_t * lam) ** 2, Ud)
    E0 = np.linalg.eigvalsh(-(wz / 4) * ((a - a.T) @ (a - a.T)) + (W * Vg[None, :]) @ W.T)[0] * 1e3
    E = L.E[:L.bound] * 1e3
    return E, float(np.exp(-(E + E0) / kT).sum())


grid = np.linspace(0.0, r_wall, 49)
sites = [site(r) for r in grid]
A = PchipInterpolator(grid, [s[1] / sites[0][1] for s in sites])
inside = [r for r in grid if 0 < r < r_cut]
dens = lambda r: r * np.exp(-V(r) / T_r) * kept(r) * float(A(r))                      # Eq. (2) of core.cloud
norm = quad(dens, 0.0, r_cut, limit=400, points=inside)[0]
mean = lambda f: quad(lambda r: f(r) * dens(r), 0.0, r_cut, limit=400, points=inside)[0] / norm

# the orbits of chapters 9 and 10: every bound orbit that stays inside the cut, with the weights of the thermal distribution
rows, left = OB.thermal_orbits(T_r)
w = np.array([q["weight"] for q in rows])
bare = lambda r: r * np.exp(-V(r) / T_r) * kept(r)
r2 = quad(lambda r: r * r * bare(r), 0.0, r_cut, limit=400)[0] / quad(bare, 0.0, r_cut, limit=400)[0]
r2_orbits = float(w @ [np.mean(q["r_um"] ** 2) for q in rows])
report("the orbits are the bound thermal atoms whose orbits stay inside the cut, every one of them: <r^2> %.3f against %.3f um^2 within 0.3 "
       "percent, the largest outer turning point %.2f um inside the cut at %.2f um, the largest energy %.1f below the depth %.1f uK"
       % (r2_orbits, r2, max(q["r_max_um"] for q in rows), r_cut, max(q["E_uK"] for q in rows), U),
       abs(r2_orbits / r2 - 1) < 3e-3 and max(q["r_max_um"] for q in rows) <= r_cut and max(q["E_uK"] for q in rows) < U)

# chapter 8: the same population, radially bound, with the axial weight
c8 = cloud.CloudProblem(trap.depth_MHz()).cloud["default"]
r8 = float(c8["weights"] @ [s.r_um for s in c8["sites"]])
report("chapter 8 averages the same population: <r> of its six radii %.4f against %.4f um within 0.5 percent" % (r8, mean(lambda r: r)),
       abs(r8 / mean(lambda r: r) - 1) < 5e-3)
total = quad(lambda r: r * np.exp(-V(r) / T_r) * float(A(r)), 0.0, r_wall, limit=400, points=list(grid[1:-1]))[0]
report("chapter 8 leaves out the radially unbound atoms and those whose orbits reach beyond the cut: %.4f of the thermal distribution of the "
       "core against %.4f" % (c8["beyond"], 1 - norm / total), abs(c8["beyond"] - (1 - norm / total)) < 2e-3)

# the axial weight of the atoms of chapter 10, at their starting radii, and their population
orbits, atoms = TR.atoms("default")
widest = int(np.argmax([q["r_max_um"] - q["r_min_um"] for q in orbits]))
mine = [(wt, np.hypot(*p)) for i, wt, p, _ in atoms if i == widest]
ratio = np.array([wt / float(A(r)) for wt, r in mine])
report("the atoms of one orbit of chapter 10, from %.1f to %.1f um, carry the axial weight A(r) at their starting radii: weight over A "
       "constant within 1 percent (spread %.1e)" % (min(r for _, r in mine), max(r for _, r in mine), ratio.max() / ratio.min() - 1),
       ratio.max() / ratio.min() - 1 < 1e-2)
r10 = sum(wt * np.hypot(*p) for _, wt, p, _ in atoms) / sum(wt for _, wt, _, _ in atoms)
report("chapter 10 starts from the same population: <r> of its atoms %.4f against %.4f um within 1 percent" % (r10, mean(lambda r: r)),
       abs(r10 / mean(lambda r: r) - 1) < 1e-2)

# chapter 9: the start of the cloud, the thermal distribution of each site over its kept levels, averaged over the population
nbar_site = PchipInterpolator(grid, [float(np.exp(-s[0][:OB.LEVELS] / kT) @ np.arange(min(OB.LEVELS, len(s[0]))) / np.exp(-s[0][:OB.LEVELS] / kT).sum())
                                     for s in sites])
n9, n_exact = OB.OrbitProblem(trap.depth_MHz()).nbar("default"), mean(lambda r: float(nbar_site(r)))
report("chapter 9 starts from the same population: <n> at the start %.4f against %.4f within 1 percent" % (n9, n_exact), abs(n9 / n_exact - 1) < 1e-2)

# the kept axial levels hold the thermal start of every site of the population
above = max(float(np.exp(-s[0] / kT)[OB.LEVELS:].sum() / np.exp(-s[0] / kT).sum()) for r, s in zip(grid, sites) if r <= r_cut)
report("the %d kept axial levels hold all but %.1e of the thermal start of every site inside the cut, below 1e-3" % (OB.LEVELS, above), above < 1e-3)

# the implementation against the references
worst = max(abs(cloud.kept_fraction(r, T_r) - kept(r)) for r in np.linspace(0.0, 0.999 * r_cut, 23))
report("K(r) of core.cloud against the Gaussian measure of the kept velocities within 1e-6", worst < 1e-6, "%.1e" % worst)
worst = max(abs(float(cloud.axial_weight(r, T_ax)) / float(A(r)) - 1) for r in np.linspace(0.0, r_cut, 37))
report("A(r) of core.cloud, with its closed-form zero-point energy, against the exact levels within 1 percent inside the cut, where a site "
       "losing its top level changes A by less than 5 percent", worst < 1e-2, "%.1e" % worst)
report("the orbit quadrature against the population in position within 2e-3", abs(left["quadrature"] - 1) < 2e-3, "%.5f" % left["quadrature"])
W9 = OB.OrbitProblem(trap.depth_MHz()).atom_weights("default")
W10 = np.array([wt for _, wt, _, _ in atoms]).reshape(W9.shape)
report("the atoms of chapters 9 and 10 carry the same weights", np.max(np.abs(W10 - W9)) < 1e-12, "%.1e" % np.max(np.abs(W10 - W9)))
finish()
