"""The figures of chapter 8 and the generated parts of its pages, all from the files in results/ that run.py writes:

    python plots.py

The first five figures are those of every chapter on the D1 manifold (core.figures.manifold_figures), the sixth shows the cooling across the
fiber core, and the tables and numbers they share come from core.pages.manifold_content; the pages are rewritten from page_content(),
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

CHAPTER = 8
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
    if os.path.exists(os.path.join(RESULTS, "sites.json")):
        blocks["sites"] = pages.sites_block(O.load(RESULTS, "sites.json"), o, CHAPTER, 6, "fig6_sites")
        readme["n_axis"] = pages.sci(O.load(RESULTS, "sites.json")["sites"][0]["n_10ms"])
    readme["eps"] = "%.0f" % s["epsilon_kHz"]
    readme["change_below"] = vvalues["change_below"]           # the four highest bound levels of every site removed
    PROBLEM.settings(np.array(o["refinement"]["x"]))
    return pages.restrict(HERE, {"README.md": (blocks, readme), "VALIDATION.md": (vblocks, vvalues)})


if __name__ == "__main__":
    figures.manifold_figures(PROBLEM, RESULTS, IMAGES, previous=("optimum of chapter 7", os.path.join(PREVIOUS, "optimum.json")))
    if os.path.exists(os.path.join(RESULTS, "sites.json")):
        figures.sites_figure(O.load(RESULTS, "sites.json"), IMAGES, [os.path.join(RESULTS, "sites.json")], "fig6_sites")
    pages.sync_all(HERE, page_content())
    print("figures and pages written")
