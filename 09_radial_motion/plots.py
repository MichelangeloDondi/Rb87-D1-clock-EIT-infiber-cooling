"""The figures of chapter 9 and the generated parts of its pages, all from the files in results/ that run.py writes:

    python plots.py

The first five figures are those of every chapter on the D1 manifold (core.figures.manifold_figures), the scheme without its table, the sixth
shows the radial motion at the optimum (core.figures.orbits_figure), and the tables and numbers they share come from
core.pages.manifold_content. The page is split (core.pages, split=True): README.md holds the result, the table of the two optima and every
figure with a short caption, and the pages of details/ hold the rest (PAGES), the table of the transitions of the level scheme among them;
core.pages.form_content adds the navigation, the result, the bar of the details pages and their contents. The pages are rewritten from
page_content(), which checks.py compares with the pages.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)
import numpy as np                                                 # noqa: E402
from core import figures, pages, optimize as O                     # noqa: E402
from run import PROBLEM, RESULTS, PREVIOUS                         # noqa: E402

CHAPTER = 9
IMAGES = os.path.join(HERE, "images")
# what Fig. 9.6 marks as added to the frozen cloud of chapter 8 (core.figures.orbits_figure, core.style.annotate): one passage of a moving
# atom through the region of best cooling
MARK = "radial motion"
CLAUSES = ["a passage of a moving atom through the region of best cooling"]
# the generated blocks of each page; every page also quotes the values it marks (core.pages.restrict)
PAGES = {"README.md": ("summary", "fano", "orbits"), "details/MODEL.md": ("parameters", "processes"),
         "details/OPTIMUM.md": ("optimum", "starts"), "details/FANO.md": ("fano_text",), "details/ORBITS.md": ("orbits_text",)}


def second_detuning(model):
    """the two-photon detuning (MHz) of the probe and the control on the second Lambda system relative to the clock one, at the field of
    the model"""
    Eg = lambda g: model.S.Eg[model.S.g[g]]
    return (Eg((2, 2)) - Eg((1, 0))) - (Eg((2, 1)) - Eg((1, -1)))


def page_content():
    o = O.load(RESULTS, "optimum.json")
    PROBLEM.settings(np.array(o["refinement"]["x"]))                 # the model at the field of the optimum
    blocks, readme, vblocks, vvalues = pages.manifold_content(PROBLEM, RESULTS, PREVIOUS, CHAPTER, split=True)
    blocks["parameters"] = pages.cloud_par_table(CHAPTER)             # in the words of the split page
    s = o["settings"]
    prev = O.load(PREVIOUS, "optimum.json")
    readme.update(B=pages.field_text(s["B_G"]), B_prev=pages.field_text(prev["settings"]["B_G"]),
                  second="%.0f" % (1e3 * abs(second_detuning(PROBLEM.model))))
    if os.path.exists(os.path.join(RESULTS, "orbits.json")):
        orbits = O.load(RESULTS, "orbits.json")
        blocks.update(pages.orbits_block(orbits, o, CHAPTER, 6, "fig6_orbits", split=True))
        readme.update(frozen=pages.sci(orbits["starts"]["default"]["frozen_10ms"]))
    # the map (its grid and its lowest stationary <n>) and the times of the axial populations of Fig. 9.4b
    m = O.load(RESULTS, "map.json")
    low = min(m["points"], key=lambda p: p["n_ss"])
    times = ["%g" % (1e-3 * t) for t in o["dynamics_times_us"]]
    readme.update(map_grid="%d × %d" % (len(m["detunings"]), len(m["ratios"])), ss_low=pages.nval(low["n_ss"]), ss_low_ratio="%.4f" % low["ratio"],
                  dynamics_times=", ".join(times[:-1]) + " and " + times[-1])
    PROBLEM.settings(np.array(o["refinement"]["x"]))
    text = {"orbits_text": blocks["orbits_text"]}          # on its page in details/ only: README.md stands at its 700 words
    readme["annotations"] = pages.annotation_caption(HERE, list(PAGES), "fig6_orbits", CLAUSES, blocks=text)
    blocks.update(text)
    content = {page: ({name: blocks[name] for name in names if name in blocks}, readme) for page, names in PAGES.items()}
    content["details/VALIDATION.md"] = (vblocks, vvalues)
    content = pages.form_content(HERE, content, PROBLEM, RESULTS, PREVIOUS, CHAPTER)        # navigation, result, details bar, contents
    PROBLEM.settings(np.array(o["refinement"]["x"]))
    return pages.restrict(HERE, content)


if __name__ == "__main__":
    figures.manifold_figures(PROBLEM, RESULTS, IMAGES, previous=("optimum of chapter 8", os.path.join(PREVIOUS, "optimum.json")),
                             table_apart=True)
    if os.path.exists(os.path.join(RESULTS, "orbits.json")):
        figures.orbits_figure(O.load(RESULTS, "orbits.json"), IMAGES, [os.path.join(RESULTS, "orbits.json")], "fig6_orbits", mark=MARK)
    pages.sync_all(HERE, page_content())
    print("figures and pages written")
