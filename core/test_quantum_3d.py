"""The atom whose whole motion is a wave function (core.quantum_3d): its radial states against the oscillator of the core, their orthogonality, and an atom in the dark state under the pulses of chapter 36 and in the
light of EIT cooling (core.eit_3d): python core/test_quantum_3d.py"""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np                                                 # noqa: E402
from core import constants as C, eit_3d as E3, free as F, lowering as LO, optima as OPT, orbits as OB, quantum_3d as Q3, raman_cooling as RC, raman_schemes as RS, trap          # noqa: E402
from core.checks import finish, report                             # noqa: E402

x, c = [233.7, 17.4, 209.4, 2.0, 1.324, 0.151, -11.2], F.Condition()          # the pulses on |1,-1> of chapter 36: detuning, length, peak, pumping
core = RC.Core(RS.FIELD_G, RS.light("end", x, c), (RS.pulse("end", x, c, 0.0),), *RS.SCHEMES["end"]["pair"], levels=16, nodes=80)
site = Q3.Site(core)
curve = 2e6 * np.pi * trap.depth_MHz() * float(-2 * (trap.profile(0.05) - 1) / 0.05 ** 2)          # V'' / hbar on the axis (1/s um^2), from the depth and the profile of the mode
omega = float(np.sqrt(curve * 1e12 * C.HBAR / C.MASS)) * 1e-6      # rad/us, of an atom in the axial ground level near the axis
zero = float(site.zero[0])
for L in (1, 7):                                                   # the lowest states of the angular momentum L of an oscillator: omega (2k + L + 1). follow takes L = 1 in place of 0
    e, B, first, last = site.basis(L, zero, zero + 14 * omega, 0)
    expected = zero + omega * (2 * np.arange(3) + L + 1)
    report("the lowest radial states of L = %d are those of an oscillator within 5 percent of its quantum" % L, np.abs(e[:3] - expected).max() < 0.05 * omega * (L + 5),
           "from %s, expected %s quanta" % (np.round((e[:3] - zero) / omega, 2).tolist(), np.round((expected - zero) / omega, 2).tolist()))
    report("they are orthogonal on the points of the wave function (L = %d)" % L, np.abs(B.T @ B - np.eye(len(e))).max() < 0.02, "largest overlap %.1e" % np.abs(B.T @ B - np.eye(len(e))).max())
cycle, speed = [("pulse", 0), ("pump", x[3])], np.sqrt(2 * 200.0 / OB.KIN)
rows = [Q3.follow(site, cycle, np.array([6.0, 0.0]), np.array([0.0, 0.6 * speed]), 0, (200.0,), k) for k in range(2)]
report("an atom of n = 0 stays there under the pulses", all(q["n"][0] < 0.01 for q in rows), "<n> after 0.2 ms: %s, photons %s" % (["%.1e" % q["n"][0] for q in rows], [q["photons"] for q in rows]))
hot = Q3.follow(site, cycle, np.array([6.0, 0.0]), np.array([0.0, 0.6 * speed]), 2, (200.0,), 3)
report("the energy windows keep the state of an atom that starts in n = 2", hot["cut"] < 0.01, "cut %.1e, <n> = %.2f after 0.2 ms and %d photons" % (hot["cut"], hot["n"][0], hot["photons"]))
near = RC.Core(RS.FIELD_G, RS.light("end", x, c), (RS.pulse("end", x, c, 0.0),), *RS.SCHEMES["end"]["pair"], levels=16, nodes=80, scattered=np.full((RC.NG, RC.NG), 0.05 / RC.NG))          # beams that scatter a photon in every twentieth pulse on the axis
place, speeds, ends = np.array([6.0, 0.0]), np.array([0.0, 0.6 * speed]), (400.0,)
one = Q3.Site(near)
waves = [Q3.follow(one, cycle, place, speeds, 0, ends, (5, k))["photons"] for k in range(10)]
many = RC.follow(near, cycle, LO.Atoms(np.tile(place, (400, 1)), np.tile(speeds, (400, 1)), np.zeros(400, int)), ends, 5)["photons"]
error = np.std(many, ddof=1) / np.sqrt(len(waves))
report("Raman beams close to the line scatter as many photons from a wave function as from an atom on its orbit", abs(np.mean(waves) - np.mean(many)) < 3 * error, "%.1f +- %.1f and %.2f in 0.4 ms, with those of the pumping light" % (np.mean(waves), error, np.mean(many)))
name = "D2 stretched, AOMs"                                         # the settings of core.optima, whose clouds chapter 14 compares with classical orbits
site = Q3.Site(E3.Light(*OPT.point(name, OPT.KNOWN[name][0]), OPT.home(name)))
start = np.array([6.0, 0.0]), np.array([0.0, 0.6 * speed])
rows = [E3.follow(site, *start, 0, (200.0,), k) for k in range(12)]
report("atoms of n = 0 stay there in the light of EIT cooling", np.mean([q["n"][0] for q in rows]) < 0.03, "<n> of %d atoms after 0.2 ms: %.1e, photons %s" % (len(rows), np.mean([q["n"][0] for q in rows]), [q["photons"] for q in rows]))
rows = [E3.follow(site, *start, 2, (300.0,), k) for k in range(6)]
report("atoms of n = 2 cool there", np.mean([q["n"][0] for q in rows]) < 1.0, "<n> after 0.3 ms: %s, photons %s" % ([round(q["n"][0], 2) for q in rows], [q["photons"] for q in rows]))
report("the energy windows keep their states", max(q["cut"] for q in rows) < 0.03, "cut %.1e at most" % max(q["cut"] for q in rows))
finish()
