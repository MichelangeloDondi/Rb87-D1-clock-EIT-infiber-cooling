"""The figures of chapter 6 and the generated parts of its pages, all from the files in results/ that run.py writes:

    python plots.py

The first five figures are those of every chapter after chapter 1 (core.figures.manifold_figures), the sixth shows the cooling against the magnetic field, and the tables and numbers they share come
from core.pages.manifold_content; the pages are rewritten from page_content(), which checks.py compares with the pages.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)
import numpy as np                                                 # noqa: E402
from core import figures, pages, optimize as O, parameters as par, spectrum  # noqa: E402
from run import PROBLEM, RESULTS, PREVIOUS                         # noqa: E402

CHAPTER = 6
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
    other = min(o["refinement"].get("other_searches", []), key=lambda q: q["n_10ms"])
    readme.update(B=pages.signed(s["B_G"], 3), B_clock="%.3f" % par.CLOCK_FIELD_G, aom=pages.signed(s["aom_MHz"], 1), R="%.2g" % s["R"],
                  eom="%.1f" % s["eom_MHz"], beta="%.3f" % s["beta"], second="%.0f" % (1e3 * abs(second_detuning(PROBLEM.model))),
                  B_other=pages.signed(other["x"][6], 3), n10_other=pages.sci(other["n_10ms"]), other_factor=pages.factor(other["n_10ms"] / o["n_10ms"]))
    f = spectrum.of(PROBLEM, PROBLEM.settings(np.array(o["refinement"]["x"])))
    f2 = spectrum.d1(PROBLEM, PROBLEM.settings(np.array(o["refinement"]["x"])), 1)
    readme.update(depth=pages.sci(f.cancellation()["depth"], 1), depth2=pages.sci(f2.cancellation()["depth"], 1),
                  depth_closed=pages.sci(f.without_decay().cancellation()["depth"], 1),
                  other_note=", the bound of the searched range," if abs(other["x"][6]) >= PROBLEM.B_RANGE_G - 1e-9 else "")
    if os.path.exists(os.path.join(RESULTS, "field.json")):
        blocks["field"] = pages.field_block(O.load(RESULTS, "field.json"), f, par.CLOCK_FIELD_G, CHAPTER, 6, "fig6_field")
    PROBLEM.settings(np.array(o["refinement"]["x"]))
    return pages.restrict(HERE, {"README.md": (blocks, readme), "VALIDATION.md": (vblocks, vvalues)})


if __name__ == "__main__":
    figures.manifold_figures(PROBLEM, RESULTS, IMAGES, previous=("optimum of chapter 5", os.path.join(PREVIOUS, "optimum.json")))
    if os.path.exists(os.path.join(RESULTS, "field.json")):
        figures.field_figure(O.load(RESULTS, "field.json"), par.CLOCK_FIELD_G, IMAGES, [os.path.join(RESULTS, "field.json")], "fig6_field")
    pages.sync_all(HERE, page_content())
    print("figures and pages written")
