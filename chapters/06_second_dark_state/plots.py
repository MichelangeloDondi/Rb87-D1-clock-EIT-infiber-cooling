"""The figures of chapter 6 and the generated parts of its pages, all from the files in results/ that run.py writes:

    python plots.py

The first five figures are those of every chapter after chapter 1 (core.figures.manifold_figures), the scheme without its table, the sixth
shows the two Lambda systems side by side in the representation of Fano, the seventh the cooling against the magnetic field, and the tables
and numbers they share come from core.pages.manifold_content. The content is written topic by topic, each part as the page details/X.md of
its topic (PAGES), and core.pages.fold places every part in README.md, as one of its sections with its figures and text, the table of the
transitions of the level scheme among them, and the appendix and the validation beside it. core.pages.form_content adds the navigation, the
result and the contents of each page. The pages are rewritten from page_content(), which checks.py compares with the pages.

Where a figure shows the content of a table better, the figure takes its place (FIGURES, core.pages.table_figure_blocks and
core.figures.table_figures): the ninth figure shows the light shifts and the scattering of the clock states by each tone, the tenth the
optimum against the initial temperature, and the two figures of the validation the convergence in the axial levels and the independent
numerical routes; the averages over the field noise are left to the seventh figure, which draws them. The tables that stay hold numbers
that no figure gives: the two optima, the transitions of the level scheme, the parameters and the optimum.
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
from core import figures, pages, optimize as O, parameters as par, spectrum, level_scheme as LS  # noqa: E402
from run import PROBLEM, RESULTS, PREVIOUS                         # noqa: E402

CHAPTER = 6
IMAGES = os.path.join(HERE, "images")
# what Fig. 6.1 marks as added to the model of chapter 5 (core.level_scheme, rule 21): the second Lambda system, |1,0> - |2',+1> - |2,+2>,
# now coherent, the outline of |2',+1> taking in its two-photon resonance just above it
ANNOTATIONS = (LS.Annotation("second dark resonance", sublevels=(("ground", 1, (0,)), ("excited", 2, (1,)), ("ground", 2, (2,)))),)
CLAUSES = ["the coherent second Λ system |1,0⟩–|2′,+1⟩–|2,+2⟩ and its dark resonance"]
# the generated blocks of each page; every page also quotes the values it marks (core.pages.restrict)
PAGES = {"README.md": ("far", "far_note", "summary", "fano", "interference", "field", "processes", "starts", "highfield"),
         "details/MODEL.md": ("parameters", "processes_text"), "details/OPTIMUM.md": ("optimum", "starts_text"),
         "details/FANO.md": ("fano_text", "interference_text"), "details/FIELD.md": ("field_text",)}
# the figures that take the place of tables: their numbers and image names
FIGURES = dict(processes=(12, "fig12_shifts"), starts=(13, "fig13_starts"), truncation="figV1_truncation", routes="figV2_routes")
# the section on the optimum at high field (core.pages.highfield_block): the numbers of its tables and figures, and the names of its images
HIGH_NUMBERS = dict(table=4, cooling=8, scheme=9, fano=10, shifts=11)
HIGH_NAMES = dict(cooling="fig8_two_optima", scheme="fig9_highfield", fano="fig10_highfield_fano", shifts="fig11_highfield_shifts")
# how core.figures.fano_figure draws the spectrum of the second Lambda system in panel (e) (core.figures.SECOND and SYSTEM_MARKS)
SECOND_LINE = "solid purple line with square markers"


def high_field(o):
    """the optimum at high field: the best of the searches recorded beside the optimum with a field above 10 G"""
    return min((q for q in o["refinement"].get("other_searches", []) if abs(q["x"][6]) > 10.0), key=lambda q: q["n_10ms"])


def field():
    """the field study, without the noise averages at another search when they belong to a search point that is no longer the recorded
    one (the averages at the optimum at high field are those of its own field study)"""
    fd = O.load(RESULTS, "field.json")
    other = fd["noise"].get("other")
    best = min(O.load(RESULTS, "optimum.json")["refinement"].get("other_searches", []), key=lambda q: q["n_10ms"], default=None)
    if other is not None and (best is None or abs(other["B_G"] - best["x"][6]) > 1e-9):
        fd["noise"].pop("other")
    return fd


def page_content():
    o = O.load(RESULTS, "optimum.json")
    PROBLEM.settings(np.array(o["refinement"]["x"]))                 # the model at the field of the optimum
    blocks, readme, vblocks, vvalues = pages.manifold_content(PROBLEM, RESULTS, PREVIOUS, CHAPTER, split=True)
    tables, vtables, vbounds = pages.table_figure_blocks(PROBLEM, RESULTS, CHAPTER, FIGURES)       # the figures in place of tables
    blocks.update(tables)
    vblocks.update(vtables)
    vvalues.update(vbounds)
    s = o["settings"]
    # the table of the two optima, with the field of each: held at the clock field in chapter 5, a setting here
    blocks["summary"] = pages.summary_table(o, O.load(PREVIOUS, "optimum.json"), pages.previous_value(RESULTS, o), CHAPTER, extra=("field",))
    other = min(o["refinement"].get("other_searches", []), key=lambda q: q["n_10ms"])
    readme.update(B=pages.field_text(s["B_G"]), B_clock="%.3f" % par.CLOCK_FIELD_G, aom=pages.signed(s["aom_MHz"], 0), R="%.2g" % s["R"],
                  eom="%.0f" % s["eom_MHz"], beta="%.3f" % s["beta"], second="%.0f" % (1e3 * abs(pages.second_detuning(PROBLEM.model))),
                  B_other=pages.field_text(other["x"][6]), n10_other=pages.nval(other["n_10ms"]), other_factor=pages.factor(other["n_10ms"] / o["n_10ms"]))
    f = spectrum.of(PROBLEM, PROBLEM.settings(np.array(o["refinement"]["x"])))
    f2 = spectrum.d1(PROBLEM, PROBLEM.settings(np.array(o["refinement"]["x"])), 1)
    # the Fano profile, whose caption names the line of the second Lambda system in panel (e)
    blocks.update(pages.fano_block(f, CHAPTER, pages.FANO_NUMBER, "fig5_fano", f2, split=True, second_line=SECOND_LINE))
    readme.update(depth=pages.sci(f.cancellation()["depth"], 1), depth2=pages.sci(f2.cancellation()["depth"], 1),
                  depth_closed=pages.sci(f.without_decay().cancellation()["depth"], 1))
    blocks.update(pages.interference_block(f, f2, weights(o), CHAPTER, 6, "fig6_interference",
                                           zeeman_kHz=1e3 * pages.second_detuning(PROBLEM.model), B_G=s["B_G"], split=True))
    blocks.update(pages.highfield_block(PROBLEM, RESULTS, CHAPTER, HIGH_NUMBERS, HIGH_NAMES,
                                        "that begins at the optimum of chapter 5, at the clock field %.3f G," % par.CLOCK_FIELD_G))
    if os.path.exists(os.path.join(RESULTS, "field.json")):
        fd = field()
        blocks.update(pages.field_block(fd, f, par.CLOCK_FIELD_G, CHAPTER, 7, "fig7_field", split=True, table=False, f2=f2))
        # the optimum near zero field under the strongest noise along the axis of the field study, against the optimum at high field
        noisy = fd["fixed"]["averages"][-1]                       # with the tones held at their frequencies, as in a laboratory
        readme.update(noisy_sigma="%g" % noisy["sigma_mG"], noisy_n=pages.nval(noisy["axial"]),
                      noisy_compare="still below" if noisy["axial"] < other["n_10ms"] else "above",
                      cross_axial="%.0f" % pages.noise_crossing(fd, o["n_10ms"], other["n_10ms"], "axial"))
    # the grid of the map and the times of the axial populations of Fig. 6.4b
    m = O.load(RESULTS, "map.json")
    times = ["%g" % (1e-3 * t) for t in o["dynamics_times_us"]]
    readme.update(map_grid="%d × %d" % (len(m["detunings"]), len(m["ratios"])), dynamics_times=", ".join(times[:-1]) + " and " + times[-1])
    PROBLEM.settings(np.array(o["refinement"]["x"]))
    # the caption of the level scheme, in the section on the model
    readme["annotations"] = pages.annotation_caption(HERE, ["details/MODEL.md"], "fig1_scheme", CLAUSES)
    if os.path.exists(os.path.join(RESULTS, "far.json")):        # the couplings to the other ground hyperfine level (run.py far)
        PROBLEM.settings(np.array(O.load(RESULTS, "optimum.json")["refinement"]["x"]))
        blocks["far"] = pages.far_block(PROBLEM, RESULTS, CHAPTER, FIGURES["processes"][0])
    blocks["far_note"] = pages.far_note(PROBLEM, RESULTS, CHAPTER)      # the couplings the scheme lists and does not draw
    content = {page: ({name: blocks[name] for name in names if name in blocks}, readme) for page, names in PAGES.items()}
    if os.path.exists(os.path.join(RESULTS, "refined_field.json")):         # the field and delta_eff refined (run.py refine)
        vvalues.update(pages.refine_values(RESULTS))
    content["details/VALIDATION.md"] = (vblocks, vvalues)
    content = pages.form_content(HERE, content, PROBLEM, RESULTS, PREVIOUS, CHAPTER)        # navigation, result, contents
    PROBLEM.settings(np.array(o["refinement"]["x"]))
    return pages.restrict(HERE, content)


def weights(o):
    """the populations of the two Lambda systems after 10 ms at the optimum o: those of the ground sublevels of each coherent block"""
    internal = o["internal_10ms"]
    return internal[0][0] + internal[0][1], internal[1][0] + internal[1][1]


def interference():
    """the figure of the two Lambda systems side by side, each as the sum of its dressed states (core.figures.interference_figure)"""
    o = O.load(RESULTS, "optimum.json")
    s = PROBLEM.settings(np.array(o["refinement"]["x"]))
    figures.interference_figure(spectrum.d1(PROBLEM, s, 0), spectrum.d1(PROBLEM, s, 1), weights(o), IMAGES,
                                [os.path.join(RESULTS, "optimum.json")], "fig6_interference")


if __name__ == "__main__":
    figures.manifold_figures(PROBLEM, RESULTS, IMAGES, previous=("optimum of chapter 5", os.path.join(PREVIOUS, "optimum.json")),
                             table_apart=True, annotations=ANNOTATIONS)
    interference()
    if os.path.exists(os.path.join(RESULTS, "field.json")):
        figures.field_figure(field(), par.CLOCK_FIELD_G, IMAGES, [os.path.join(RESULTS, "field.json")], "fig7_field")
    figures.highfield_figures(PROBLEM, RESULTS, IMAGES, HIGH_NAMES)
    figures.table_figures(PROBLEM, RESULTS, IMAGES, FIGURES)
    pages.sync_all(HERE, page_content())
    print("figures and pages written")
