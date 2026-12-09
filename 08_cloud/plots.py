"""The figures of chapter 8 and the generated parts of its pages, all from the files in results/ that run.py writes:

    python plots.py

The first five figures are those of every chapter on the D1 manifold (core.figures.manifold_figures), the scheme without its table, the sixth
shows the cooling across the fiber core, and the tables and numbers they share come from core.pages.manifold_content. The page is split
(core.pages, split=True): README.md holds the result, the table of the two optima and every figure with a short caption, and the pages of
details/ hold the rest (PAGES), the table of the transitions of the level scheme among them; core.pages.form_content adds the navigation, the
result, the bar of the details pages and their contents. The pages are rewritten from page_content(), which checks.py compares with the pages.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)
import numpy as np                                                 # noqa: E402
from core import figures, pages, optimize as O                     # noqa: E402
from run import PROBLEM, RESULTS, PREVIOUS                         # noqa: E402

CHAPTER = 8
IMAGES = os.path.join(HERE, "images")
# what Fig. 8.6 marks as added to the model of chapter 7 (core.figures.sites_figure, core.style.annotate): the radius r+ at which the
# narrow resonance of an atom off the axis meets the red sideband, and the cut of the cloud
MARK = "atoms across the core"
CLAUSES = ["r₊ and the cut of the cloud"]
# the generated blocks of each page; every page also quotes the values it marks (core.pages.restrict)
PAGES = {"README.md": ("summary", "fano", "sites"), "details/MODEL.md": ("parameters", "processes"),
         "details/OPTIMUM.md": ("optimum", "starts", "start_states"), "details/FANO.md": ("fano_text",), "details/SITES.md": ("sites_text",)}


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
    if os.path.exists(os.path.join(RESULTS, "sites.json")):
        sites = O.load(RESULTS, "sites.json")
        blocks.update(pages.sites_block(sites, o, CHAPTER, 6, "fig6_sites", O.load(RESULTS, "previous.json")["n_10ms"], split=True))
        readme["n_axis"] = pages.sci(sites["sites"][0]["n_10ms"])
    readme["eps"] = "%.0f" % s["epsilon_kHz"]
    if os.path.exists(os.path.join(RESULTS, "start_states.json")):         # Table 8.7: the initial internal state
        blocks["start_states"] = pages.start_states_table(O.load(RESULTS, "start_states.json"), CHAPTER, 7, cloud=True)
    readme["change_below"] = vvalues["change_below"]           # the four highest bound levels of every site removed
    # the map (its grid and its lowest stationary <n>) and the times of the axial populations of Fig. 8.4b
    m = O.load(RESULTS, "map.json")
    low = min(m["points"], key=lambda p: p["n_ss"])
    times = ["%g" % (1e-3 * t) for t in o["dynamics_times_us"]]
    readme.update(map_grid="%d × %d" % (len(m["detunings"]), len(m["ratios"])), ss_low=pages.nval(low["n_ss"]), ss_low_ratio="%.4f" % low["ratio"],
                  dynamics_times=", ".join(times[:-1]) + " and " + times[-1])
    PROBLEM.settings(np.array(o["refinement"]["x"]))
    text = {"sites_text": blocks["sites_text"]}          # on its page in details/ only: README.md stands at its 700 words
    readme["annotations"] = pages.annotation_caption(HERE, list(PAGES), "fig6_sites", CLAUSES, blocks=text)
    blocks.update(text)
    content = {page: ({name: blocks[name] for name in names if name in blocks}, readme) for page, names in PAGES.items()}
    content["details/VALIDATION.md"] = (vblocks, vvalues)
    content = pages.form_content(HERE, content, PROBLEM, RESULTS, PREVIOUS, CHAPTER)        # navigation, result, details bar, contents
    PROBLEM.settings(np.array(o["refinement"]["x"]))
    return pages.restrict(HERE, content)


if __name__ == "__main__":
    figures.manifold_figures(PROBLEM, RESULTS, IMAGES, previous=("optimum of chapter 7", os.path.join(PREVIOUS, "optimum.json")),
                             table_apart=True)
    if os.path.exists(os.path.join(RESULTS, "sites.json")):
        figures.sites_figure(O.load(RESULTS, "sites.json"), IMAGES, [os.path.join(RESULTS, "sites.json")], "fig6_sites", mark=MARK)
    pages.sync_all(HERE, page_content())
    print("figures and pages written")
