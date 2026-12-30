"""Checks of the atom of both isotopes of rubidium and of cesium, config.ISOTOPE = 87, 85 and 133, each in a process of its own: python core/test_isotope.py"""
import json
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np                                                 # noqa: E402


def one(isotope):
    """the largest difference from the Breit-Rabi formula at 30 G (Hz), the largest difference of a sum of decay rates from one, the largest difference of the energies in the lattice from those of the
    second program (MHz), the Lambda systems of the clock scheme and the clock field (G)"""
    import config
    config.ISOTOPE = isotope
    from core import constants as C, d1, product_states as PS, structure as S, trap
    B, I, A, gJ = 30.0, C.I_NUCLEAR, C.LEVELS["5S1/2"]["A_MHz"], C.LEVELS["5S1/2"]["g_J"]
    dE, mu = A * (I + 0.5), C.MU_B_MHZ_PER_G
    x, w, gap = (gJ - C.G_I) * mu * B / dE, S.eigenstates("5S1/2", B)[0], []
    for e, (F, m) in zip(w, S.STATES):
        if abs(m) == I + 0.5:
            v = dE * I / (2 * I + 1) + np.sign(m) * 0.5 * (gJ + 2 * I * C.G_I) * mu * B
        else:
            v = -dE / (2 * (2 * I + 1)) + C.G_I * mu * m * B + (1 if F == 2 else -1) * dE / 2 * np.sqrt(1 + 4 * m * x / (2 * I + 1) + x * x)
        gap.append(abs(e - v))
    U, tilt, field = trap.depth_MHz(), np.deg2rad(11.0), 28.0
    axis, apart, sums = np.array([-np.sin(tilt), 0.0, np.cos(tilt)]), 0.0, 0.0
    for line in ("D1", "D2"):
        s = d1.Structure(field, U, tilt, line, "full")
        apart = max(apart, np.abs(np.sort(s.Eg) - PS.ground(field * axis, U)[0]).max(), np.abs(np.sort(s.Ee) - PS.excited(line, field * axis, U)[0]).max())
        sums = max(sums, np.abs(sum(np.abs(a) ** 2 for a in s.A.values()).sum(axis=1) - 1).max())
    return dict(breit_rabi_Hz=1e6 * float(max(gap)), sums=float(sums), apart_MHz=float(apart), lambdas=len(d1.LAMBDA_BLOCKS), clock_G=float(S.clock_field()), states=len(S.STATES), depth_MHz=float(U))


if len(sys.argv) > 1:
    print(json.dumps(one(int(sys.argv[1]))))
    sys.exit()
from core.checks import finish, report                             # noqa: E402

for isotope, lambdas, clock, states in ((87, 2, 3.2289, 8), (85, 4, 0.3573, 12), (133, 4, 1.3931, 16)):
    name = {87: "87Rb", 85: "85Rb", 133: "133Cs"}[isotope]
    r = subprocess.run([sys.executable, os.path.abspath(__file__), str(isotope)], capture_output=True, text=True)
    q = json.loads(r.stdout) if r.returncode == 0 else sys.exit(r.stderr[-2000:])
    report("%s: the ground sublevels follow the Breit-Rabi formula without the lattice" % name, q["breit_rabi_Hz"] < 1e-3, "within %.1e Hz at 30 G" % q["breit_rabi_Hz"])
    report("%s: the decay rates of every excited sublevel add to the natural linewidth" % name, q["sums"] < 1e-10, "within %.1e" % q["sums"])
    report("%s: the energies in the lattice and a tilted field are those of core.product_states" % name, q["apart_MHz"] < 1.2e-4 * q["depth_MHz"], "within %.1e MHz, by the shift of the two ground levels against each other, which that program leaves out" % q["apart_MHz"])
    report("%s: %d ground sublevels, %d Lambda systems of the clock scheme" % (name, states, lambdas), (q["states"], q["lambdas"]) == (states, lambdas))
    report("%s: the clock field" % name, abs(q["clock_G"] - clock) < 1e-3, "%.4f G" % q["clock_G"])
finish()
