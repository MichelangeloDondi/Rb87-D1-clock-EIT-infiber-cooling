"""The figures of chapter 5 and the generated parts of its pages, all from the files in results/ that run.py writes:

    python plots.py

The five figures are those of every chapter after chapter 1 (core.figures.manifold_figures), the scheme without its table, and the tables
and numbers they share come from core.pages.manifold_content. The content is written topic by topic, each part as the page details/X.md of
its topic (PAGES), and core.pages.fold places every part in README.md, as one of its sections with its figures and text, the table of the
transitions of the level scheme among them, and the appendix and the validation beside it. core.pages.form_content adds the navigation, the
result and the contents of each page. The pages are rewritten from page_content(), which checks.py compares with the pages.

Where a figure shows the content of a table better, the figure takes its place (FIGURES, core.pages.table_figure_blocks and
core.figures.table_figures): the sixth figure shows the light shifts and the scattering of the clock states by each tone, the seventh the
optimum against the initial temperature, and the two figures of the validation the convergence in the axial levels and the independent
numerical routes. The tables that stay hold numbers that no figure gives: the two optima, the transitions of the level scheme, the
parameters, the optimum and the parts of the light shift of the lattice.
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
from core import figures, pages, optimize as O, d1, structure, constants as k  # noqa: E402
from run import PROBLEM, RESULTS, PREVIOUS                         # noqa: E402

CHAPTER = 5
IMAGES = os.path.join(HERE, "images")
# what Fig. 5.1 marks as added to the model of chapter 4, in the panels of its zoom column (core.level_scheme, rule 21): the Stark shift of
# the lattice light, from the light-free to the shifted sublevels, and the Zeeman splitting at the clock field
ZOOM_MARKS = (("excited", 1, "stark", "Stark shift"), ("excited", 1, "zeeman", "Zeeman splitting"))   # in the panel of F' = 1, which has room
CLAUSES = ["the Stark shift of F′ = 1 in panel (c)", "the Zeeman splitting of its sublevels"]
# the generated blocks of each page; every page also quotes the values it marks (core.pages.restrict)
PAGES = {"README.md": ("far", "far_note", "summary", "fano", "processes", "starts"), "details/MODEL.md": ("parameters", "processes_text"),
         "details/OPTIMUM.md": ("optimum", "starts_text"), "details/FANO.md": ("fano_text",)}
# the figures that take the place of tables: their numbers and image names
FIGURES = dict(processes=(6, "fig6_shifts"), starts=(7, "fig7_starts"), truncation="figV1_truncation", routes="figV2_routes")


def page_content():
    blocks, readme, vblocks, vvalues = pages.manifold_content(PROBLEM, RESULTS, PREVIOUS, CHAPTER, split=True)
    tables, vtables, vbounds = pages.table_figure_blocks(PROBLEM, RESULTS, CHAPTER, FIGURES)       # the figures in place of tables
    blocks.update(tables)
    vblocks.update(vtables)
    vvalues.update(vbounds)
    o = O.load(RESULTS, "optimum.json")
    s = o["settings"]
    # the table of the two optima, with the field of each: none in chapter 4, held at the clock field here
    blocks["summary"] = pages.summary_table(o, O.load(PREVIOUS, "optimum.json"), pages.previous_value(RESULTS, o), CHAPTER, extra=("field",))
    S = PROBLEM.model.S
    Eg = lambda g: S.Eg[S.g[g]]
    second = (Eg((2, 2)) - Eg((1, 0))) - (Eg((2, 1)) - Eg((1, -1)))      # the two-photon detuning of the second Lambda system
    readme.update(second="%.1f" % abs(second), B0="%.3f" % S.B_G)
    readme.update(B="%.3f" % PROBLEM.model.S.B_G, U="%.2f" % PROBLEM.model.S.U_MHz, aom=pages.signed(s["aom_MHz"], 0), R="%.2g" % s["R"],
                  eom="%.0f" % s["eom_MHz"], beta="%.3f" % s["beta"])
    # the scattering out of |1,-1> at the optimum of chapter 4, in its model without field and lattice light
    p4 = d1.CombProblem(d1.Model(d1.Structure(0.0, 0.0)))
    t4, pr4, c4 = p4.settings(np.array(O.load(PREVIOUS, "optimum.json")["refinement"]["x"])).tones(p4.model)
    readme.update(rate4=pages.sci(sum(d1.clock_rates(p4.model, t4, pr4, c4)[d1.G1].values()), 1),
                  self_change=pages.factor(np.exp(pages.first_start(o)[1]) / O.load(PREVIOUS, "optimum.json")["n_10ms"]))
    # the grid of the map and the times of the axial populations of Fig. 5.4b
    m = O.load(RESULTS, "map.json")
    times = ["%g" % (1e-3 * t) for t in o["dynamics_times_us"]]
    readme.update(map_grid="%d × %d" % (len(m["detunings"]), len(m["ratios"])), dynamics_times=", ".join(times[:-1]) + " and " + times[-1])
    U, ratio = PROBLEM.model.S.U_MHz, -k.ALPHA_5P12_1064 / k.ALPHA_5S_1064
    hfs = structure.hyperfine_polarizability(2) - structure.hyperfine_polarizability(1)
    appendix = dict(U_ground=pages.signed(-U, 2), U_excited=pages.signed(ratio * U, 2), U_D1="%.2f" % ((1 + ratio) * U),
                    U_hfs=pages.signed(-1e3 * U * hfs, 2), U_err="%.2f" % (0.01 * ratio * U), circ="%.3f" % structure.circular_field_G(U),
                    circ_pc="%.1f" % (10 * structure.circular_field_G(U)))
    readme["annotations"] = pages.annotation_caption(HERE, list(PAGES), "fig1_scheme", CLAUSES)
    if os.path.exists(os.path.join(RESULTS, "far.json")):        # the couplings to the other ground hyperfine level (run.py far)
        PROBLEM.settings(np.array(O.load(RESULTS, "optimum.json")["refinement"]["x"]))
        blocks["far"] = pages.far_block(PROBLEM, RESULTS, CHAPTER, FIGURES["processes"][0])
    blocks["far_note"] = pages.far_note(PROBLEM, RESULTS, CHAPTER)      # the couplings the scheme lists and does not draw
    content = {page: ({name: blocks[name] for name in names if name in blocks}, readme) for page, names in PAGES.items()}
    content["details/VALIDATION.md"] = (vblocks, vvalues)
    content["details/APPENDIX.md"] = ({}, appendix)
    content = pages.form_content(HERE, content, PROBLEM, RESULTS, PREVIOUS, CHAPTER)        # navigation, result, contents
    return pages.restrict(HERE, content)


if __name__ == "__main__":
    figures.manifold_figures(PROBLEM, RESULTS, IMAGES, previous=("optimum of chapter 4", os.path.join(PREVIOUS, "optimum.json")),
                             table_apart=True, zoom_marks=ZOOM_MARKS)
    figures.table_figures(PROBLEM, RESULTS, IMAGES, FIGURES)
    pages.sync_all(HERE, page_content())
    print("figures and pages written")
