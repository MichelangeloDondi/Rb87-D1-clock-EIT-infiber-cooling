"""The figures of chapter 8 and the generated parts of its pages, all from the files in results/ that run.py writes:

    python plots.py

The first five figures are those of every chapter on the D1 manifold (core.figures.manifold_figures), the scheme without its table, the
sixth shows the cooling across the fiber core, and the tables and numbers they share come from core.pages.manifold_content. The content is
written topic by topic, each part as the page details/X.md of its topic (PAGES), and core.pages.fold places every part in README.md, as one
of its sections with its figures and text, the table of the transitions of the level scheme among them, and the appendix and the validation
beside it. core.pages.form_content adds the navigation, the result and the contents of each page. The pages are rewritten from
page_content(), which checks.py compares with the pages.

Where a figure shows the content of a table better, the figure takes its place (FIGURES, core.pages.table_figure_blocks and
core.figures.table_figures): the seventh figure shows the light shifts and the scattering of the clock states by each tone, the eighth the
four initial internal states, and the two figures of the validation the convergence in the axial levels and the independent numerical
routes, the radial quadrature of the cloud among them. The optimum for the one initial temperature of the chapter is the table of the
optimum, and the text quotes the width of its narrow resonance and its loss. The tables that stay hold numbers that no figure gives: the
two optima, the transitions of the level scheme, the parameters and the optimum.
"""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads, so that a redraw is byte-identical
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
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
PAGES = {"README.md": ("far_note", "fano", "sites", "processes", "start_states", "highfield"), "details/MODEL.md": ("parameters", "processes_text"),
         "details/OPTIMUM.md": ("optimum", "start_states_text"), "details/FANO.md": ("fano_text",), "details/SITES.md": ("sites_text",)}
# the figures that take the place of tables: their numbers and image names
FIGURES = dict(processes=(7, "fig7_shifts"), start_states=(8, "fig8_start_states"), cloud=True, truncation="figV1_truncation",
               routes="figV2_routes")
# the section on the optimum at high field (core.pages.highfield_block): the numbers of its tables and figures, and the names of its images
HIGH_NUMBERS = dict(table=2, cooling=9, scheme=10, fano=11, shifts=12, fano_section="#fano-profile", fano_title="Fano profile")
HIGH_NAMES = dict(cooling="fig9_two_optima", scheme="fig10_highfield", fano="fig11_highfield_fano", shifts="fig12_highfield_shifts")


def second_detuning(model):
    """the two-photon detuning (MHz) of the probe and the control on the second Lambda system relative to the clock one, at the field of
    the model"""
    Eg = lambda g: model.S.Eg[model.S.g[g]]
    return (Eg((2, 2)) - Eg((1, 0))) - (Eg((2, 1)) - Eg((1, -1)))


def page_content():
    o = O.load(RESULTS, "optimum.json")
    PROBLEM.settings(np.array(o["refinement"]["x"]))                 # the model at the field of the optimum
    blocks, readme, vblocks, vvalues = pages.manifold_content(PROBLEM, RESULTS, PREVIOUS, CHAPTER, split=True)
    tables, vtables, vbounds = pages.table_figure_blocks(PROBLEM, RESULTS, CHAPTER, FIGURES)       # the figures in place of tables
    blocks.update(tables)
    vblocks.update(vtables)
    vvalues.update(vbounds)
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
    readme["lost"] = pages.lost_fraction(o["lost_10ms"], prose=True)    # the loss of the optimum, which the text quotes
    readme["change_below"] = vvalues["change_below"]           # the four highest bound levels of every site removed
    # the map (its grid and its lowest stationary <n>) and the times of the axial populations of Fig. 8.4b
    m = O.load(RESULTS, "map.json")
    low = min(m["points"], key=lambda p: p["n_ss"])
    times = ["%g" % (1e-3 * t) for t in o["dynamics_times_us"]]
    readme.update(map_grid="%d × %d" % (len(m["detunings"]), len(m["ratios"])), ss_low=pages.nval(low["n_ss"]), ss_low_ratio="%.4f" % low["ratio"],
                  dynamics_times=", ".join(times[:-1]) + " and " + times[-1])
    PROBLEM.settings(np.array(o["refinement"]["x"]))
    text = {"sites_text": blocks["sites_text"]}          # the full text of the section, beside its short form
    readme["annotations"] = pages.annotation_caption(HERE, list(PAGES), "fig6_sites", CLAUSES, blocks=text)
    blocks.update(text)
    if os.path.exists(os.path.join(RESULTS, "optimum_highfield.json")) and os.path.exists(os.path.join(RESULTS, "field_sweep.json")):
        blocks.update(pages.highfield_block(PROBLEM, RESULTS, CHAPTER, HIGH_NUMBERS, HIGH_NAMES,
                                            "that begins at the optimum at high field of chapter 7 and covers ±%g G" % PROBLEM.B_RANGE_G))
        PROBLEM.settings(np.array(o["refinement"]["x"]))
    blocks["far_note"] = pages.far_note(PROBLEM, RESULTS, CHAPTER)      # the couplings the scheme lists and does not draw
    content = {page: ({name: blocks[name] for name in names if name in blocks}, readme) for page, names in PAGES.items()}
    content["details/VALIDATION.md"] = (vblocks, vvalues)
    content = pages.form_content(HERE, content, PROBLEM, RESULTS, PREVIOUS, CHAPTER)        # navigation, result, contents
    PROBLEM.settings(np.array(o["refinement"]["x"]))
    return pages.restrict(HERE, content)


if __name__ == "__main__":
    figures.manifold_figures(PROBLEM, RESULTS, IMAGES, levels=15, previous=("optimum of chapter 7", os.path.join(PREVIOUS, "optimum.json")),
                             table_apart=True)
    if os.path.exists(os.path.join(RESULTS, "sites.json")):
        figures.sites_figure(O.load(RESULTS, "sites.json"), IMAGES, [os.path.join(RESULTS, "sites.json")], "fig6_sites", mark=MARK)
    figures.table_figures(PROBLEM, RESULTS, IMAGES, FIGURES)
    if os.path.exists(os.path.join(RESULTS, "optimum_highfield.json")) and os.path.exists(os.path.join(RESULTS, "field_sweep.json")):
        figures.highfield_figures(PROBLEM, RESULTS, IMAGES, HIGH_NAMES)
    pages.sync_all(HERE, page_content())
    print("figures and pages written")
