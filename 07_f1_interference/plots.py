"""The figures of chapter 7 and the generated parts of its pages, all from the files in results/ that run.py writes:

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

CHAPTER = 7
IMAGES = os.path.join(HERE, "images")


def second_detuning(model):
    """the two-photon detuning (MHz) of the probe and the control on the second Lambda system relative to the clock one, at the field of
    the model"""
    Eg = lambda g: model.S.Eg[model.S.g[g]]
    return (Eg((2, 2)) - Eg((1, 0))) - (Eg((2, 1)) - Eg((1, -1)))


def field():
    """the field study without the noise averages at the other search: that search, with the acousto-optic shift of the opposite sign, ends
    at its limit of iterations rather than at an optimum, so that its sensitivity to the field is not that of an optimum"""
    fd = O.load(RESULTS, "field.json")
    fd["noise"].pop("other", None)
    return fd


def previous_fano():
    """the Fano profile of the clock Lambda system at the optimum of chapter 6, in the model of chapter 6"""
    import importlib.util
    spec = importlib.util.spec_from_file_location("run6", os.path.join(os.path.dirname(PREVIOUS), "run.py"))
    run6 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(run6)
    return spectrum.of(run6.PROBLEM, run6.PROBLEM.settings(np.array(O.load(PREVIOUS, "optimum.json")["refinement"]["x"])))


def page_content():
    o = O.load(RESULTS, "optimum.json")
    PROBLEM.settings(np.array(o["refinement"]["x"]))                 # the model at the field of the optimum
    blocks, readme, vblocks, vvalues = pages.manifold_content(PROBLEM, RESULTS, PREVIOUS, CHAPTER)
    s = o["settings"]
    prev = O.load(PREVIOUS, "optimum.json")
    readme.update(B=pages.signed(s["B_G"], 3), B_prev=pages.signed(prev["settings"]["B_G"], 3), aom=pages.signed(s["aom_MHz"], 1), R="%.2g" % s["R"],
                  eom="%.1f" % s["eom_MHz"], beta="%.3f" % s["beta"], second="%.0f" % (1e3 * abs(second_detuning(PROBLEM.model))))
    f = spectrum.of(PROBLEM, PROBLEM.settings(np.array(o["refinement"]["x"])))
    r2, r1 = f.ratios()
    x6 = np.array(O.load(PREVIOUS, "optimum.json")["refinement"]["x"])
    other = o["refinement"]["other_searches"][0]                 # the search with the acousto-optic shift of the opposite sign
    readme.update(depth_closed=pages.sci(f.without_decay().cancellation()["depth"], 1), r2=pages.signed(r2, 4).lstrip("+"),
                  r1=pages.signed(r1, 4).lstrip("+"), depth_closed_prev=pages.sci(previous_fano().without_decay().cancellation()["depth"], 1),
                  red="%.3f" % f.metrics()["red"], red_prev_here="%.3f" % spectrum.of(PROBLEM, PROBLEM.settings(x6)).metrics()["red"],
                  aom_other=pages.signed(other["x"][4], 1), n10_other=pages.sci(other["n_10ms"]),
                  other_factor=pages.factor(other["n_10ms"] / o["n_10ms"]))
    PROBLEM.settings(np.array(o["refinement"]["x"]))
    if os.path.exists(os.path.join(RESULTS, "field.json")):
        blocks["field"] = pages.field_block(field(), f, par.CLOCK_FIELD_G, CHAPTER, 6, "fig6_field")
    PROBLEM.settings(np.array(o["refinement"]["x"]))
    return pages.restrict(HERE, {"README.md": (blocks, readme), "VALIDATION.md": (vblocks, vvalues)})


if __name__ == "__main__":
    figures.manifold_figures(PROBLEM, RESULTS, IMAGES, previous=("optimum of chapter 6", os.path.join(PREVIOUS, "optimum.json")))
    if os.path.exists(os.path.join(RESULTS, "field.json")):
        figures.field_figure(field(), par.CLOCK_FIELD_G, IMAGES, [os.path.join(RESULTS, "field.json")], "fig6_field")
    pages.sync_all(HERE, page_content())
    print("figures and pages written")
