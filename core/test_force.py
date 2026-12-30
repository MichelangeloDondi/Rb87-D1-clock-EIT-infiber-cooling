"""Tests of the radial force of Eq. (2) of core/orbits.py in chapters 9 and 10, a few minutes long: the force of Hellmann and Feynman on an
axial level against finite differences of the absolute axial energies, zero point included; the conservation of the energy of an atom whose
axial level is held, with the lasers and the jumps off, for several levels including the ground level, over 10 ms, in the force of its axial
state (chapter 10) and in the closure of chapter 9; and the fate of atoms launched towards the wall just below and just above its barrier,
in both. The checks are repeated with the force of V alone, which lacks the axial term, and each must fail there: they are sensitive to that
term. The convergence of these quantities with the numerical parameters of the force is tested by core/slow_test_force.py, which is run by
hand."""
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

# the force on an axial level against the finite differences of V + E_n, E_n the absolute energy of one eigensolve
worst, without, h = 0.0, np.inf, 2e-3
for r in (0.5, 5.0, 10.0, 15.0, 19.0, 22.0):
    for n in (0, 1, 4, 10):
        if n < site(r).bound:
            fd = -(V(r + h) + absolute(r + h, n) - V(r - h) - absolute(r - h, n)) / (2 * h)
            force = OB.acceleration(np.array([[r, 0.0]]), site(r).depth_operator(n + 1)[n, n])[0, 0] / OB.ACC
            worst = max(worst, abs(force / fd - 1))
            without = min(without, abs(OB.acceleration(np.array([[r, 0.0]]))[0, 0] / OB.ACC / fd - 1))
report("the force of Eq. (2) on an axial level, n = 0 to 10, against -d(V + E_n)/dr from finite differences of the absolute energies, "
       "from the axis to beyond the cut, within 1e-6; the force of V alone differs from it by more than 1e-3 everywhere",
       worst < 1e-6 and without > 1e-3, "largest relative difference %.1e; smallest with V alone %.1e" % (worst, without))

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


base, alone = held(TR.NODES, TR.STEP_US), held(TR.NODES, TR.STEP_US, force=None)
report("with the lasers off, atoms held in the levels n = 0, 2, 5, 10 on four orbits keep E_kin + V + E_n within 1e-4 of the radial depth, "
       "%.3f uK, over 10 ms, emit no photon and keep their level; in the force of V alone the same energy changes by more than that"
       % TOL, base[0] < TOL and base[2] == 0 and base[3] < 1e-9 and alone[0] > TOL,
       "largest change %.1e uK, balance of the integration %.1e uK, %d photons, <n> moved by %.0e; with V alone %.2f uK" % (base + (alone[0],)))
closure = held(TR.NODES, TR.STEP_US, force="start")
report("in the closure of chapter 9 with all the population in one level, n = 0, 2, 5, 10, the same atoms keep E_kin + V + E_n of the table "
       "of the closure within %.3f uK over 10 ms" % TOL, closure[0] < TOL, "largest change %.1e uK" % closure[0])
# the wall: atoms launched outwards from 15 um along a radius, lasers off, with an energy TOL below or above the barrier at the wall in their
# level, in the potential that each force integrates, V(r) less the work of the axial term with <S> interpolated as the integration does it
sites = built[(TR.NODES, TR.STEP_US)]
b0, i0 = sites.where[("ground", (1, -1))]
r0, line = 15.0, np.linspace(15.0, r_wall, 4001)
work = lambda S: trapezoid(dV(line) * S, line)                                  # the work of the axial term from r0 to the wall (uK)


def state_depth(n):
    """<S> of the axial level n along the line, as core.trajectories.follow interpolates it between the nodes"""
    psi = np.zeros((len(line), sites.D), complex)
    psi[:, i0 * sites.N + n] = 1.0
    return sites.depth(psi, np.full(len(line), b0), line, np.ones(len(line), bool))


onehot = lambda n: np.eye(OB.LEVELS)[n]
launch = lambda barrier, excess: np.sqrt(2 * (barrier + excess) / OB.KIN)
pairs = [(n, e) for n in (0, 2) for e in (-TOL, TOL)]
state_speed = [launch(V(r_wall) - V(r0) - work(state_depth(n)), e) for n, e in pairs]
closure_speed = [launch(V(r_wall) - V(r0) - work(OB.depth_at(line, onehot(n))), e) for n, e in pairs]
exact = max(abs(work(state_depth(n)) - (absolute(r0, n) - absolute(r_wall, n))) for n in (0, 2))
spill = 6                                                                         # a level that the sites near the wall no longer bind:
radii_t, bound_t = OB.axial_table()[:2]                                           # the atom reaches 3 uK beyond the energy at which it
last = radii_t[(radii_t >= r0) & (bound_t > spill)].max()                         # would turn there
first = radii_t[(radii_t >= r0) & (bound_t <= spill)].min()
spill_speed = np.sqrt(2 * (V(first) + absolute(last, spill) + 3.0 - V(r0) - absolute(r0, spill)) / OB.KIN)
run = lambda speeds, lev, force, pops=None: TR.follow(sites, np.tile([r0, 0.0], (len(speeds), 1)), np.array([[v, 0.0] for v in speeds]),
                                                      np.array(lev), [400.0], [(9, 1, k) for k in range(len(speeds))], recoil=False,
                                                      force=force, populations=pops)["cause"].tolist()
causes10 = run(state_speed + [spill_speed], [n for n, _ in pairs] + [spill], "state")
causes9 = run(closure_speed, [n for n, _ in pairs], "start", np.array([onehot(n) for n, _ in pairs]))
causes_alone = run(state_speed, [n for n, _ in pairs], None)
expected = [0, 1, 0, 1]                                                           # 0 trapped, 1 lost on the wall, 2 lost on entering a site
report("an atom in the level n = 0 or 2 launched with %.3f uK less than the barrier of the wall survives, and with %.3f uK more is lost on "
       "the wall, in the force of its axial state (chapter 10) and in the closure of chapter 9; an atom whose level the sites near the wall no "
       "longer bind is lost on entering them; in the force of V alone the same launches give other fates" % (TOL, TOL),
       causes10 == expected + [2] and causes9 == expected and causes_alone != expected,
       "causes %s (chapter 10) and %s (chapter 9) against %s; with V alone %s; the work of the axial term from 15 um to the wall differs from "
       "E_n(15 um) - E_n(wall) of the eigensolve by %.1e uK" % (causes10, causes9, expected + [2], causes_alone, exact))

finish()
