"""Tests of core/raman_apparatus.py: the photons of light near the line against a second calculation with matrices, for both isotopes in processes of their own, the pulses in an ideal apparatus against core.one_laser, and the light
shift by circular parts: python core/test_raman_apparatus.py"""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import config                                                      # noqa: E402

if len(sys.argv) > 1:
    config.ISOTOPE = int(sys.argv[1])
import numpy as np                                                 # noqa: E402
from scipy.linalg import block_diag                                # noqa: E402
from core import constants as C, one_laser as ONE, raman as RA, structure          # noqa: E402
from core.checks import finish, report                             # noqa: E402


def spin(j):
    """(J_x, J_y, J_z) of a spin j"""
    m = np.arange(j, -j - 1, -1)
    up = np.diag(np.sqrt(j * (j + 1) - m[1:] * (m[1:] + 1)), 1)
    return 0.5 * (up + up.T), -0.5j * (up - up.T), np.diag(m)


def fine_dipoles(q):
    """the operators d_q from 5P1/2 and 5P3/2 to 5S1/2 in units of the reduced element of the D1 line, from the products of an electron spin and an orbital state: <s|d_q|p> joins the orbital m = -q to the ground state"""
    out = []
    for J in (0.5, 1.5):
        mj, D = np.arange(J, -J - 1, -1), np.zeros((2, int(2 * J + 1)))
        for k, m in enumerate(mj):
            for i, s in enumerate((0.5, -0.5)):
                l = m - s
                if abs(l) <= 1 and l == q:                         # absorption of q takes m_l = 0 to m_l = q
                    # the Clebsch-Gordan coefficient of l = 1 and s = 1/2
                    sign = 1.0 if J > 1 else (-1.0 if s > 0 else 1.0)
                    root = np.sqrt((1.5 + (m if s > 0 else -m)) / 3) if J > 1 else np.sqrt((1.5 - (m if s > 0 else -m)) / 3)
                    D[i, k] = sign * root
        out.append(D)
    return out


def photons(m, below_GHz, R):
    """what core.one_laser.near computes, from the matrices of the hyperfine interaction in the product basis"""
    I = C.I_NUCLEAR
    iz, one = spin(I), np.eye(int(2 * I + 1))

    def level(J, A, B, offset):
        jz = spin(J)
        dot = sum(np.kron(a, b) for a, b in zip(jz, iz)).real
        H = A * dot
        if J > 1:
            H = H + B * (3 * dot @ dot + 1.5 * dot - I * (I + 1) * J * (J + 1) * np.eye(len(dot))) / (2 * I * (2 * I - 1) * J * (2 * J - 1))
        Fz = np.kron(jz[2], one) + np.kron(np.eye(int(2 * J + 1)), iz[2])
        E, V = np.linalg.eigh(H + 1e-7 * Fz.real)                  # a field far below every splitting, in MHz, orders the sublevels
        return 1e-3 * E + offset, V, np.rint(np.diag(V.T @ Fz.real @ V)).astype(int)
    fine = RA.fine_structure_GHz()
    ground, half, three = level(0.5, C.LEVELS["5S1/2"]["A_MHz"], 0.0, 0.0), level(0.5, C.LEVELS["5P1/2"]["A_MHz"], 0.0, 0.0), level(1.5, C.LEVELS["5P3/2"]["A_MHz"], C.LEVELS["5P3/2"]["B_MHz"], fine)
    E, V, mF = ground
    Ee, Ve = np.concatenate([half[0], three[0]]), block_diag(half[1], three[1])
    gamma = np.repeat([1e-3 * C.D1["gamma_MHz"], 1e-3 * C.D2["gamma_MHz"]], [len(half[0]), len(three[0])])
    ratio = C.D2["dipole_Cm"] / C.D1["dipole_Cm"] / np.sqrt(2)     # of the reduced elements of the two lines, over that of the products of spin and orbit
    D = {}
    for q in (-1, 0, 1):
        a, b = fine_dipoles(q)
        D[q] = V.T @ np.kron(np.hstack([a, b * ratio]), one) @ np.kron(np.eye(6), one) @ Ve * np.sqrt(3)
    lower = E < 0
    g, h = (int(np.nonzero(side & (mF == m))[0][0]) for side in (lower, ~lower))
    nu = fine - E[g] - below_GHz
    beams = [(nu, 1.0, ONE.X), (nu - (E[h] - E[g]), np.sqrt(R), ONE.Y)]
    amplitude = [a * sum(c * D[q] for q, c in pol.items()) / (2 * (f - (Ee[None, :] - E[:, None]))) for f, a, pol in beams]
    rabi = abs(np.sum(amplitude[0][g] * np.conj(beams[1][1] * sum(c * D[q][h] for q, c in ONE.Y.items()))))
    total = sum(D[q] ** 2 for q in D).sum(axis=0)
    P = sum(abs(np.einsum("se,fe,e->sf", a, D[q], np.sqrt(gamma / total))) ** 2 for a in amplitude for q in D)
    order = [int(np.nonzero((lower if F == 1 else ~lower) & (mF == k))[0][0]) for F, k in structure.STATES]
    return P[np.ix_(order, order)] / rabi * ONE.AREA


if len(sys.argv) > 1:
    K = structure.SHIFT
    m, d = (-1 - K, 0.5 * ONE.SPLITTING_GHZ)
    a, b = ONE.near(m, 0.7, d)["scattered"], photons(m, d, 0.7)
    report("%dRb: the photons of light halfway between the two ground levels agree with those from the matrices of the hyperfine interaction" % config.ISOTOPE, np.allclose(a, b, atol=2e-3 * b.max()),
           "largest difference %.1e of the largest probability" % (np.abs(a - b).max() / b.max()))
    finish()
    sys.exit()

from core import raman_apparatus as A                              # noqa: E402

for isotope in ("87", "85"):
    r = subprocess.run([sys.executable, os.path.abspath(__file__), isotope], stdout=subprocess.PIPE, text=True, cwd=ROOT)
    print("\n".join(line for line in r.stdout.splitlines() if not line.startswith("ALL")), flush=True)
    report("the tests of %sRb pass" % isotope, r.returncode == 0, "code %d" % r.returncode)
SETTINGS = {'m = 0': [239.078, 18.193, 176.748, 6.368, 1.2, 0.077, -7.983, -4.0, 0.557, 0.714], 'end': [220.686, 18.973, 184.085, 2.072, 1.591, 0.446, -13.428, 0.335, 0.4]}          # near the optimum in pure light (chapter 41)
ideal = dict(dB=None, angles=[0.0, 0.0], share=0.0, partners=0.0, T_uK=200.0, scatter_mG=0.0)
for name in ("m = 0", "end"):
    x = SETTINGS[name]
    new, old = A.estimate(name, "near", 3.417, x, ideal, nodes=20), ONE.estimate_near((name, x, None, 1, 3.417))
    report("the pulses on |1,%s> in an ideal apparatus end where core.one_laser puts them, within three percent" % ("0" if name == "m = 0" else "-1"), abs(new / old - 1) < 0.03, "%.5f and %.5f" % (new, old))
shift = {(name, angle): A.raman_light(name, "far", 500.0, 1.0, 15.0, (angle, 0.0))["shift"] for name in ("m = 0", "end") for angle in (0.0, 45.0, 135.0)}
part = 2 * 10 ** (-15.0 / 20) / (1 + 10 ** (-15.0 / 10))
moved = [shift["end", a] - shift["end", 0.0] for a in (45.0, 135.0)]
report("an ellipse of either sense shifts |1,-1> and |2,-1> against each other by equal and opposite amounts, close to its circular part times the Rabi frequency", abs(sum(moved)) < 0.02 * abs(moved[0]) and abs(abs(moved[0]) / part - 1) < 0.05,
       "%.3f and %.3f for the circular part %.3f" % (*moved, part))
report("it leaves |1,0> and |2,0> where they are", max(abs(shift["m = 0", a] - shift["m = 0", 0.0]) for a in (45.0, 135.0)) < 0.02 * abs(moved[0]), "%.1e" % max(abs(shift["m = 0", a] - shift["m = 0", 0.0]) for a in (45.0, 135.0)))
finish()
