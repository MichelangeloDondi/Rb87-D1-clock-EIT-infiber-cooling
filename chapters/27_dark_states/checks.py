"""The checks of chapter 27, on the results that exist: the slow states, the splittings of the two pairs, the recoil in a standing wave, the clouds, and the pages and figures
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
from core import chapter, clouds as CL, constants as k, d1, motion as MO, optimize as O, structure          # noqa: E402
from core.checks import report, finish                        # noqa: E402
import plots                                                  # noqa: E402
import run                                                    # noqa: E402

d = plots.load("states", "resonances", "standing", "rest", "impure", "other", "scaled")
root = os.path.dirname(HERE)
for name in run.CLOUDS:
    c = plots.curves(d, name)
    home = CL.home(name)
    report("%s: the dark state of the pair is the darkest one at every distance from the axis" % plots.NAMES[name], all(max(c[home][i] / c[g][i] for i in range(len(c[g]))) < 1 for g in c if g != home))
bare = plots.curves(d, run.WITHOUT)
report("without the weak line |1,-1> is darker than the pair on the D2 line", all(a < b for a, b in zip(bare[(1, -1)], bare[(1, 1)])))
B = abs(CL.design("D2 stretched")[6])
E = dict(zip(structure.STATES, structure.eigenstates("5S1/2", B)[0]))
x = (k.LEVELS["5S1/2"]["g_J"] - k.G_I) * k.MU_B_MHZ_PER_G * B / k.GROUND_HFS_MHZ
exact = (E[2, 2] - E[1, 0]) - (E[2, 1] - E[1, 1]) - 2 * k.G_I * k.MU_B_MHZ_PER_G * B
report("the splittings of the two pairs differ by the quadratic term of Eq. (A3), within 2 percent", abs(exact / (-k.GROUND_HFS_MHZ * x ** 2 / 8) - 1) < 0.02, "%.4f MHz" % exact)
model = d1.Model(d1.Structure(3.0, 0.0))
tone = d1.Tone("control", 0.0, 1, 1, 1.0, reflected=1.0)
W = model.absorbed(12, tone, 0.11)
report("light that runs back with its full power gives 2 cos(kz)", np.abs(W - W.conj().T).max() < 1e-12 and abs(W[0, 0] - 2 * MO.LATTICE.recoil(12, 0.11)[0, 0].real) < 1e-12)
if "scaled" in d:
    at, half = d["rest"]["r_um"].index(d["scaled"]["r_um"]), len(d["rest"]["phase"]) // 2
    off = max(abs(a / b - 1) for name, n in d["scaled"]["clouds"].items() for a, b in zip(n, (d["rest"]["clouds"][name][at]["n"][0], d["rest"]["clouds"][name][at]["n"][half])))
    report("an atom at rest at the two extreme phases of the standing wave ends as with the control that it sees there and no light running back, within a quarter", off < 0.25, "%.2f at most" % off)
if "standing" in d:
    q22 = {n: q for r in O.load(os.path.join(root, "22_trapping_wavelength", "results"), "held.json")["rows"] if r["wavelength_nm"] == 1064.0 for n, q in r["clouds"].items()}
    for name, rows in d["standing"]["clouds"].items():
        a, b = rows[0], q22[name]
        report("%s: without light running back the cloud agrees with that of chapter 22 within three standard errors" % plots.NAMES[name],
               abs(a["n_window"] - b["n_window"]) < 3 * np.hypot(a["sem_window"], b["sem_window"]), "%.4f and %.4f" % (a["n_window"], b["n_window"]))
chapter.refinement(HERE, plots.page_content())
finish()
