"""The figures of chapter 9 and the generated parts of its pages, all from the files in results/ that run.py writes:

    python plots.py

The first five figures are those of every chapter on the D1 manifold (core.figures.manifold_figures), the scheme without its table and
the maps with their surfaces, the sixth shows the radial motion at the optimum (core.figures.orbits_figure), and the tables and numbers
they share come from core.pages.manifold_content. The content is written topic by topic, each part as the page details/X.md of its topic
(PAGES), and core.pages.fold places every part in README.md, as one of its sections with its figures and text, the table of the
transitions of the level scheme among them, and the appendix and the validation beside it. core.pages.form_content adds the navigation,
the result and the contents of each page. The pages are rewritten from page_content(), which checks.py compares with the pages.

Where a figure shows the content of a table better, the figure takes its place (FIGURES): the seventh figure shows the light shifts and the
scattering of the clock states by each tone (core.pages.table_figure_blocks and core.figures.table_figures), and the figure of the
validation the relative changes of the numerical parameters of the moving cloud (core.figures.changes_figure). The optimum for the one
initial temperature of the chapter is the table of the optimum, and the text quotes the width of its narrow resonance and its loss. The
tables that stay hold numbers that no figure gives: the two optima, the transitions of the level scheme, the parameters and the optimum.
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

CHAPTER = 9
IMAGES = os.path.join(HERE, "images")
# what Fig. 9.6 marks as added to the frozen cloud of chapter 8 (core.figures.orbits_figure, core.style.annotate): one passage of a moving
# atom through the region of best cooling
MARK = "radial motion"
CLAUSES = ["a passage of a moving atom through the region of best cooling"]
# the generated blocks of each page; every page also quotes the values it marks (core.pages.restrict)
PAGES = {"README.md": ("far_note", "fano", "orbits", "processes"), "details/MODEL.md": ("parameters", "processes_text"),
         "details/OPTIMUM.md": ("optimum",), "details/FANO.md": ("fano_text",), "details/ORBITS.md": ("orbits_text",)}
# the figures that take the place of tables: their numbers and image names
FIGURES = dict(processes=(7, "fig7_shifts"), cloud=True, changes="figV1_changes")


def changes(o, v):
    """the relative changes of <n> after 10 ms and of the stationary <n> of the moving cloud with each numerical parameter refined
    (core.orbits.VALIDATION), as rows of core.figures.changes_figure"""
    from core import orbits
    return [(what, {q: abs(v[key][q] / o[q] - 1) for q in ("n_10ms", "n_ss")}) for key, what, _, _ in orbits.VALIDATION]


def second_detuning(model):
    """the two-photon detuning (MHz) of the probe and the control on the second Lambda system relative to the clock one, at the field of
    the model"""
    Eg = lambda g: model.S.Eg[model.S.g[g]]
    return (Eg((2, 2)) - Eg((1, 0))) - (Eg((2, 1)) - Eg((1, -1)))


def page_content():
    o = O.load(RESULTS, "optimum.json")
    PROBLEM.settings(np.array(o["refinement"]["x"]))                 # the model at the field of the optimum
    blocks, readme, vblocks, vvalues = pages.manifold_content(PROBLEM, RESULTS, PREVIOUS, CHAPTER, split=True)
    blocks.update(pages.table_figure_blocks(PROBLEM, RESULTS, CHAPTER, FIGURES)[0])      # the light shifts in place of their table
    vblocks["routes"] = ("![Numerical parameters of the moving cloud](../images/%s.png)\n\n*__Fig. V%d.1. Numerical parameters of the moving "
                         "cloud.__ The relative change of ⟨n⟩ after 10 ms (filled) and of the stationary ⟨n⟩ (open) at the optimum when each "
                         "numerical parameter is refined in turn, on a logarithmic scale.*" % (FIGURES["changes"], CHAPTER))
    readme["lost"] = pages.lost_fraction(o["lost_10ms"], prose=True)    # the loss of the optimum, which the text quotes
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
    text = {"orbits_text": blocks["orbits_text"]}          # the full text of the section, beside its short form
    readme["annotations"] = pages.annotation_caption(HERE, list(PAGES), "fig6_orbits", CLAUSES, blocks=text)
    blocks.update(text)
    blocks["far_note"] = pages.far_note(PROBLEM, RESULTS, CHAPTER)      # the couplings the scheme lists and does not draw
    content = {page: ({name: blocks[name] for name in names if name in blocks}, readme) for page, names in PAGES.items()}
    content["details/VALIDATION.md"] = (vblocks, vvalues)
    content = pages.form_content(HERE, content, PROBLEM, RESULTS, PREVIOUS, CHAPTER)        # navigation, result, contents
    PROBLEM.settings(np.array(o["refinement"]["x"]))
    return pages.restrict(HERE, content)


if __name__ == "__main__":
    figures.manifold_figures(PROBLEM, RESULTS, IMAGES, levels=15, noise=0.005, previous=("optimum of chapter 8", os.path.join(PREVIOUS, "optimum.json")),
                             table_apart=True, surfaces=True)
    if os.path.exists(os.path.join(RESULTS, "orbits.json")):
        figures.orbits_figure(O.load(RESULTS, "orbits.json"), IMAGES, [os.path.join(RESULTS, "orbits.json")], "fig6_orbits", mark=MARK)
    figures.table_figures(PROBLEM, RESULTS, IMAGES, FIGURES)
    o, v = O.load(RESULTS, "optimum.json"), O.load(RESULTS, "validation.json")
    figures.changes_figure(changes(o, v), figures.TWO_SERIES, IMAGES,
                           [os.path.join(RESULTS, "optimum.json"), os.path.join(RESULTS, "validation.json")], FIGURES["changes"])
    pages.sync_all(HERE, page_content())
    print("figures and pages written")
