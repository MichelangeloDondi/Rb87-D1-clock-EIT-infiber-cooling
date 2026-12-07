"""The figures of chapter 9 and the generated parts of its pages, all from the files in results/ that run.py writes:

    python plots.py

The first five figures are those of every chapter on the D1 manifold (core.figures.manifold_figures), the sixth shows the cooling of the atoms of
each radial energy, and the tables and numbers they share come from core.pages.manifold_content; the pages are rewritten from page_content(),
which checks.py compares with the pages.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)
import numpy as np                                                 # noqa: E402
from core import figures, pages, optimize as O  # noqa: E402
from run import PROBLEM, RESULTS, PREVIOUS                         # noqa: E402

CHAPTER = 9
IMAGES = os.path.join(HERE, "images")


def second_detuning(model):
    """the two-photon detuning (MHz) of the probe and the control on the second Lambda system relative to the clock one, at the field of
    the model"""
    Eg = lambda g: model.S.Eg[model.S.g[g]]
    return (Eg((2, 2)) - Eg((1, 0))) - (Eg((2, 1)) - Eg((1, -1)))


def page_content():
    o = O.load(RESULTS, "optimum.json")
    PROBLEM.settings(np.array(o["refinement"]["x"]))                 # the model at the field of the optimum
    blocks, readme, vblocks, vvalues = pages.manifold_content(PROBLEM, RESULTS, PREVIOUS, CHAPTER)
    s = o["settings"]
    prev = O.load(PREVIOUS, "optimum.json")
    readme.update(B=pages.signed(s["B_G"], 3), B_prev=pages.signed(prev["settings"]["B_G"], 3), aom=pages.signed(s["aom_MHz"], 1), R="%.2g" % s["R"],
                  eom="%.1f" % s["eom_MHz"], beta="%.3f" % s["beta"], second="%.0f" % (1e3 * abs(second_detuning(PROBLEM.model))))
    if os.path.exists(os.path.join(RESULTS, "orbits.json")):
        blocks["orbits"] = pages.orbits_block(O.load(RESULTS, "orbits.json"), o, CHAPTER, 6, "fig6_orbits")
        rows = sorted((q for q in O.load(RESULTS, "orbits.json")["orbits"] if q["start"] == "default"), key=lambda q: q["r_max_um"])
        readme.update(r_inner="%.1f" % rows[0]["r_max_um"], n_inner=pages.sci(rows[0]["n_10ms"]), r_outer="%.1f" % rows[-1]["r_max_um"],
                      n_outer=pages.sci(rows[-1]["n_10ms"]))
    PROBLEM.settings(np.array(o["refinement"]["x"]))
    return pages.restrict(HERE, {"README.md": (blocks, readme), "VALIDATION.md": (vblocks, vvalues)})


if __name__ == "__main__":
    figures.manifold_figures(PROBLEM, RESULTS, IMAGES, previous=("optimum of chapter 8", os.path.join(PREVIOUS, "optimum.json")))
    if os.path.exists(os.path.join(RESULTS, "orbits.json")):
        figures.orbits_figure(O.load(RESULTS, "orbits.json"), IMAGES, [os.path.join(RESULTS, "orbits.json")], "fig6_orbits")
    pages.sync_all(HERE, page_content())
    print("figures and pages written")
