"""The checks of chapter 20, on the results that exist: the forces of the moving lattice, the energy of an atom at rest in it, the adiabatic compression, and the pages and figures
(core.chapter.refinement).

    python checks.py
"""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, HERE)
from core import chapter, transport as TP, trap               # noqa: E402
from core.checks import report, finish                        # noqa: E402
import run                                                    # noqa: E402
import plots                                                  # noqa: E402

d = plots.load("cases", "paths", "clouds")
rng = np.random.default_rng(1)
z = np.array([9000.0, 7000.0, 3000.0, 400.0, -10.0, -800.0])
r, h = rng.uniform(2.0, 15.0, len(z)), 1e-4
for name, f in (("depth", TP.depth), ("phase", TP.phase)):
    a = f(r, z)
    report("the derivatives of the %s of a site are those of its value" % name, np.allclose(a[1], (f(r + h, z)[0] - f(r - h, z)[0]) / (2 * h), rtol=1e-4, atol=1e-6)
           and np.allclose(a[2], (f(r, z + h)[0] - f(r, z - h)[0]) / (2 * h), rtol=1e-4, atol=1e-5))
report("the depth on the axis is that of the lattice in the fiber and falls as the square of the radius above the tip",
       abs(TP.depth(np.zeros(1), np.array([-1.0]))[0][0] / trap.depth_uK() - 1) < 1e-9 and abs(TP.depth(np.zeros(1), np.array([7000.0]))[0][0] / trap.loading()["depth_uK"] - 1) < 0.03)
pos, vel, _ = TP.capture(60, 7000.0, 200.0, 4.0, seed=3)
end = TP.carry(pos, vel, TP.ramp(1e-3, 1e-6, 1e-6), hold_us=300.0)          # the lattice at rest
energy = lambda p, v: 0.5 * TP.KIN * np.sum(v ** 2, axis=1) - TP.depth(np.hypot(p[:, 0], p[:, 1]), p[:, 2])[0] * np.cos(TP.phase(np.hypot(p[:, 0], p[:, 1]), p[:, 2])[0]) ** 2 + TP.G / TP.ACC * p[:, 2]
change = np.abs(energy(end[0], end[1]) - energy(pos, vel))
report("an atom keeps its energy in the lattice at rest", change.max() < 0.01 * trap.loading()["depth_uK"], "%.3f of %.1f uK at most" % (change.max(), trap.loading()["depth_uK"]))
rows, design = d["cases"]["rows"], d["cases"]["design"]
report("the first case is the design", all(rows[0][k] == design[k] for k in design))
low = next(q for q in rows if q["height"] == 4.0 and q["loading"] == "lattice" and all(q[k] == design[k] for k in design if k != "height"))
v = plots.page_values(d)
report("from 4 mm the atoms arrive as an adiabatic compression takes them, within 20 percent", float(v["adiabatic_r"]) < 20 and float(v["adiabatic_z"]) < 20,
       "%s percent across the fiber, %s along it" % (v["adiabatic_r"], v["adiabatic_z"]))
chapter.refinement(HERE, plots.page_content())
finish()
