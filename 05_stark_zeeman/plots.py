"""The figures of chapter 5 and the generated parts of its pages, all from the files in results/ that run.py writes:

    python plots.py

The four figures are those of every chapter on the D1 manifold (core.figures.manifold_figures), and the tables and numbers they share come
from core.pages.manifold_content; the pages are rewritten from page_content(), which checks.py compares with the pages.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)
import numpy as np                                                 # noqa: E402
from core import figures, pages, optimize as O, d1                     # noqa: E402
from run import PROBLEM, RESULTS, PREVIOUS                         # noqa: E402

CHAPTER = 5
IMAGES = os.path.join(HERE, "images")


def page_content():
    blocks, readme, vblocks, vvalues = pages.manifold_content(PROBLEM, RESULTS, PREVIOUS, CHAPTER)
    o = O.load(RESULTS, "optimum.json")
    s = o["settings"]
    S = PROBLEM.model.S
    Eg = lambda g: S.Eg[S.g[g]]
    second = (Eg((2, 2)) - Eg((1, 0))) - (Eg((2, 1)) - Eg((1, -1)))      # the two-photon detuning of the second Lambda system
    readme.update(second="%.1f" % abs(second), B0="%.3f" % S.B_G)
    readme.update(B="%.3f" % PROBLEM.model.S.B_G, U="%.2f" % PROBLEM.model.S.U_MHz, aom=pages.signed(s["aom_MHz"], 1), R="%.2g" % s["R"],
                  eom="%.1f" % s["eom_MHz"], beta="%.3f" % s["beta"])
    # the scattering out of |1,-1> at the optimum of chapter 4, in its model without field and lattice light
    p4 = d1.CombProblem(d1.Model(d1.Structure(0.0, 0.0)))
    t4, pr4, c4 = p4.settings(np.array(O.load(PREVIOUS, "optimum.json")["refinement"]["x"])).tones(p4.model)
    readme.update(rate4=pages.sci(sum(d1.clock_rates(p4.model, t4, pr4, c4)[d1.G1].values()), 1),
                  self_change=pages.factor(np.exp(pages.first_start(o)[1]) / O.load(PREVIOUS, "optimum.json")["n_10ms"]))
    return pages.restrict(HERE, {"README.md": (blocks, readme), "VALIDATION.md": (vblocks, vvalues)})


if __name__ == "__main__":
    figures.manifold_figures(PROBLEM, RESULTS, IMAGES, previous=("optimum of chapter 4", os.path.join(PREVIOUS, "optimum.json")))
    pages.sync_all(HERE, page_content())
    print("figures and pages written")
