"""The convergence of the radial force of Eq. (2) of core/orbits.py with its numerical parameters, a test of several minutes that is run by
hand (python core/slow_test_force.py) and not by run_checks.py: the energy of atoms whose axial level is held, with the lasers and the jumps
off, with a halved time step and with twice as many nodes of the local sites; the closure of chapter 9 with a table of the axial levels
twice as dense, and its orbits with a halved step; and, as a diagnostic that is reported and not asserted, <r^2> and the fraction beyond
15 um of the cloud of chapter 10 at several times within a radial period, the start being set in V alone."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
from dataclasses import replace
import numpy as np
from scipy.integrate import trapezoid
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config                                                                          # noqa: E402
from core import cloud, constants as C, d1, motion as MO, orbits as OB, trajectories as TR, trap  # noqa: E402
from core.checks import report, finish                                                 # noqa: E402

V, dV, curv, r_cut, a = OB._POTENTIAL
U, r_wall = trap.depth_uK(), cloud.wall_radius_um()
TOL = 1e-4 * U                                                                    # the energy scale of the checks: 1e-4 of the radial depth
site = lambda r: MO.Lattice(config.TRAP_POWER_W * float(trap.profile(r)))
absolute = lambda r, n: site(r).absolute(n + 1)[n] * 1e3 / C.KHZ_PER_UK                       # uK, above the bottom of the potential
P = OB.OrbitProblem(trap.depth_MHz())
x = np.array([1.70, -1.15, 1.0, -8.0, -990.0, -0.301, 0.05])
s = P.settings(x)
dark = d1.FixedTones(s.Delta_MHz, s.placement, s.ratio, s.delta_eff_kHz, s.aom_MHz, s.R, s.B_G,
                     tuple(replace(t, rabi0_MHz=0.0) for t in s.tones(P.model)[0]))          # the tones of the settings, without power

# the energy of atoms whose axial level is held: lasers and jumps off, no recoil
starts, speeds = OB._start_positions("default", OB.ENERGIES, OB.MOMENTA, OB.OUTER, 1)
picks = [8, 16, 24, 40]                                       # four orbits of increasing energy, from their outer turning points
levels = [0, 2, 5, 10]
pos0 = np.array([starts[i, 0] for i in picks for _ in levels])
vel0 = np.array([speeds[i, 0] for i in picks for _ in levels])
lev0 = np.array([n for _ in picks for n in levels])
times = [500.0, 1000.0, 2000.0, 5000.0, 10000.0]


built = {}


def held(nodes, step_us, force=TR.FORCE):
    """the largest change of the energy E_kin + V + E_n over 10 ms of the held atoms (uK), with E_n from an exact eigensolve at their radius,
    the largest change of E_kin + V less the work of the axial force (the integration's own balance), the photons and the largest change of
    <n>"""
    if (nodes, step_us) not in built:
        built[(nodes, step_us)] = TR.Sites(P, dark, nodes=nodes, step_us=step_us)
    sites = built[(nodes, step_us)]
    pops = np.eye(OB.LEVELS)[lev0] if force == "start" else None
    res = TR.follow(sites, pos0, vel0, lev0, times, [(9, 0, k) for k in range(len(lev0))], recoil=False, force=force, populations=pops)
    if np.isnan(res["R"]).any():
        raise ValueError("a held atom was lost")
    if force == "start":                   # E_n of the table of the closure: dE_n/dr = -V'(r) S_nn(r), with S_nn interpolated as it is there
        line = lambda r_from, r_to: np.linspace(r_from, r_to, 2001)
        E_n = np.array([[-trapezoid(dV(line(np.hypot(*p), r)) * OB.depth_at(line(np.hypot(*p), r), np.eye(OB.LEVELS)[n]), line(np.hypot(*p), r))
                         for p, r, n in zip(pos0, row, lev0)] for row in res["R"]])
        E_n0 = 0.0
    else:
        E_n = np.array([[absolute(r, n) for r, n in zip(row, lev0)] for row in res["R"]])
        E_n0 = np.array([absolute(np.hypot(*p), n) for p, n in zip(pos0, lev0)])
    return (float(np.max(np.abs(res["E"] + E_n - E_n0))), float(np.max(np.abs(res["B"]))), int(res["photons"].sum()),
            float(np.max(np.abs(res["n"] - lev0[None, :]))))


base = held(TR.NODES, TR.STEP_US)
fine_step, fine_nodes = held(TR.NODES, TR.STEP_US / 2), held(2 * TR.NODES, TR.STEP_US)
report("the energy converges at second order in the time step, a halved step dividing its change by more than 2, and the spacing of the "
       "nodes adds nothing measurable, 256 instead of 128 nodes changing it by less than 10 percent",
       fine_step[0] < base[0] / 2 and abs(fine_nodes[0] - base[0]) < 0.1 * base[0],
       "largest changes %.1e uK (1 us, 128 nodes), %.1e (0.5 us), %.1e (256 nodes)" % (base[0], fine_step[0], fine_nodes[0]))

# the closure of chapter 9: its table of the levels and the step of its orbits
populations = OB.start_levels("default").reshape(-1, OB.LEVELS)
r_a, period_a, _ = OB.atom_orbits("default")
reach = r_a.reshape(len(populations), -1).max(axis=1)
grid = np.linspace(0.0, 0.999 * r_wall, 400)
dense_points = 2 * OB.TABLE_POINTS - 1
coarse = OB.depth_at(grid[:, None], populations[None, :, :])
dense = OB.depth_at(grid[:, None], populations[None, :, :], points=dense_points)
change = np.where(grid[:, None] <= reach[None, :], np.abs(coarse - dense), 0.0).max() / dense.max()
r_c, period_c, _ = OB.atom_orbits("default", points=dense_points)
report("the closure of chapter 9 converges with its table of the levels: %d instead of %d radii change it by less than 1 percent of its "
       "largest value where the atoms go, and move their orbits by less than 0.05 um, a twenty-fifth of the spacing of the local quantities, "
       "and their periods by less than 0.3 percent" % (dense_points, OB.TABLE_POINTS),
       change < 1e-2 and np.abs(r_a - r_c).max() < 0.05 and np.abs(period_c / period_a - 1).max() < 3e-3,
       "largest change %.1e of the largest <S> %.4f, orbits moved by %.1e um, periods by %.1e"
       % (change, dense.max(), np.abs(r_a - r_c).max(), np.abs(period_c / period_a - 1).max()))
saved = OB.FINE_US
OB.FINE_US = saved / 2
r_b, period_b, _ = OB.atom_orbits("default")
OB.FINE_US = saved
report("the orbits of chapter 9 converge with the step of their integration: %.2f instead of %.1f us moves them by less than 1e-3 um and "
       "their periods by less than 1e-4" % (saved / 2, saved), np.abs(r_a - r_b).max() < 1e-3 and np.abs(period_b / period_a - 1).max() < 1e-4,
       "%.1e um, %.1e" % (np.abs(r_a - r_b).max(), np.abs(period_b / period_a - 1).max()))

# the cloud of chapter 10 at several times within a radial period, lasers off: a diagnostic of the start, set in V alone
sites, cld = built[(TR.NODES, TR.STEP_US)], TR.Cloud(P, "default", 3000)
moments = [1.0, 50.0, 100.0, 150.0, 200.0, 250.0]
per = cld.weights[cld.atom] / cld.counts[cld.atom]
rows = []
for force in ("state", None):
    res = TR.follow(sites, cld.pos, cld.vel, cld.levels, moments, [(9, 2, k) for k in range(len(cld))], recoil=False, force=force)
    r2 = [float((per @ np.nan_to_num(R ** 2)) / (per @ ~np.isnan(R))) for R in res["R"]]
    outer = [float((per @ (R > 15.0)) / (per @ ~np.isnan(R))) for R in res["R"]]
    rows.append("%s: <r^2> %s um^2, beyond 15 um %s" % ("force of the axial state" if force else "V alone", np.round(r2, 2).tolist(),
                                                         np.round(outer, 4).tolist()))
report("diagnostic, reported and not asserted: the cloud of chapter 10, lasers off, at %s us; %s; %s" % (moments, rows[0], rows[1]), True)
finish()
