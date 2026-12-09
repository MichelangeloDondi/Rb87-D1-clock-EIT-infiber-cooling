"""The figures of chapter 6 and the generated parts of its pages, all from the files in results/ that run.py writes:

    python plots.py

The first five figures are those of every chapter after chapter 1 (core.figures.manifold_figures), the scheme without its table, the sixth
shows the two Lambda systems side by side in the representation of Fano, the seventh the cooling against the magnetic field, and the tables
and numbers they share come from core.pages.manifold_content. The page is split (core.pages, split=True): README.md holds the result, the
table of the two optima, with the field of each, and every figure with a short caption, and the pages of details/ hold the rest (PAGES), the
table of the transitions of the level scheme among them; core.pages.form_content adds the navigation, the result, the bar of the details
pages and their contents. The pages are rewritten from page_content(), which checks.py compares with the pages.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)
import numpy as np                                                 # noqa: E402
from core import figures, pages, optimize as O, parameters as par, spectrum, level_scheme as LS  # noqa: E402
from run import PROBLEM, RESULTS, PREVIOUS                         # noqa: E402

CHAPTER = 6
IMAGES = os.path.join(HERE, "images")
# what Fig. 6.1 marks as added to the model of chapter 5 (core.level_scheme, rule 21): the second Lambda system, |1,0> - |2',+1> - |2,+2>,
# now coherent, the outline of |2',+1> taking in its two-photon resonance just above it
ANNOTATIONS = (LS.Annotation("second dark resonance", sublevels=(("ground", 1, (0,)), ("excited", 2, (1,)), ("ground", 2, (2,)))),)
CLAUSES = ["the second Λ system, |1,0⟩–|2′,+1⟩–|2,+2⟩, now coherent, and its dark resonance"]
# the generated blocks of each page; every page also quotes the values it marks (core.pages.restrict)
PAGES = {"README.md": ("summary", "fano", "interference", "field"), "details/MODEL.md": ("parameters", "processes"),
         "details/OPTIMUM.md": ("optimum", "starts"), "details/FANO.md": ("fano_text", "interference_text"), "details/FIELD.md": ("field_text",)}
# how core.figures.fano_figure draws the spectrum of the second Lambda system in panel (e) (core.figures.SECOND and SYSTEM_MARKS)
SECOND_LINE = "solid purple line with square markers"


def second_detuning(model):
    """the two-photon detuning (MHz) of the probe and the control on the second Lambda system relative to the clock one, at the field of
    the model"""
    Eg = lambda g: model.S.Eg[model.S.g[g]]
    return (Eg((2, 2)) - Eg((1, 0))) - (Eg((2, 1)) - Eg((1, -1)))


def page_content():
    o = O.load(RESULTS, "optimum.json")
    PROBLEM.settings(np.array(o["refinement"]["x"]))                 # the model at the field of the optimum
    blocks, readme, vblocks, vvalues = pages.manifold_content(PROBLEM, RESULTS, PREVIOUS, CHAPTER, split=True)
    s = o["settings"]
    # the table of the two optima, with the field of each: held at the clock field in chapter 5, a setting here
    blocks["summary"] = pages.summary_table(o, O.load(PREVIOUS, "optimum.json"), pages.previous_value(RESULTS, o), CHAPTER, extra=("field",))
    other = min(o["refinement"].get("other_searches", []), key=lambda q: q["n_10ms"])
    readme.update(B=pages.signed(s["B_G"], 3), B_clock="%.3f" % par.CLOCK_FIELD_G, aom=pages.signed(s["aom_MHz"], 1), R="%.2g" % s["R"],
                  eom="%.1f" % s["eom_MHz"], beta="%.3f" % s["beta"], second="%.0f" % (1e3 * abs(second_detuning(PROBLEM.model))),
                  B_other=pages.signed(other["x"][6], 3), n10_other=pages.sci(other["n_10ms"]), other_factor=pages.factor(other["n_10ms"] / o["n_10ms"]))
    f = spectrum.of(PROBLEM, PROBLEM.settings(np.array(o["refinement"]["x"])))
    f2 = spectrum.d1(PROBLEM, PROBLEM.settings(np.array(o["refinement"]["x"])), 1)
    # the Fano profile, whose caption names the line of the second Lambda system in panel (e)
    blocks.update(pages.fano_block(f, CHAPTER, 5, "fig5_fano", f2, split=True, second_line=SECOND_LINE))
    readme.update(depth=pages.sci(f.cancellation()["depth"], 1), depth2=pages.sci(f2.cancellation()["depth"], 1),
                  depth_closed=pages.sci(f.without_decay().cancellation()["depth"], 1),
                  other_note=", the bound of the searched range," if abs(other["x"][6]) >= PROBLEM.B_RANGE_G - 1e-9 else "")
    blocks.update(pages.interference_block(f, f2, weights(o), CHAPTER, 6, "fig6_interference",
                                           zeeman_kHz=1e3 * second_detuning(PROBLEM.model), B_G=s["B_G"], split=True))
    PROBLEM.settings(np.array(other["x"]))                          # the model at the field of the other optimum
    readme.update(second_other="%.0f" % abs(second_detuning(PROBLEM.model)))
    if os.path.exists(os.path.join(RESULTS, "field.json")):
        fd = O.load(RESULTS, "field.json")
        blocks.update(pages.field_block(fd, f, par.CLOCK_FIELD_G, CHAPTER, 7, "fig7_field", split=True))
        # the optimum near zero field under the strongest noise along the axis of the field study, against the optimum at high field
        noisy = fd["noise"]["optimum"]["averages"][-1]
        readme.update(noisy_sigma="%g" % noisy["sigma_mG"], noisy_n=pages.sci(noisy["axial"]),
                      noisy_compare="still below" if noisy["axial"] < other["n_10ms"] else "above")
    # the grid of the map and the times of the axial populations of Fig. 6.4b
    m = O.load(RESULTS, "map.json")
    times = ["%g" % (1e-3 * t) for t in o["dynamics_times_us"]]
    readme.update(map_grid="%d × %d" % (len(m["detunings"]), len(m["ratios"])), dynamics_times=", ".join(times[:-1]) + " and " + times[-1])
    PROBLEM.settings(np.array(o["refinement"]["x"]))
    # on details/MODEL.md only: README.md stands at its 700 words without it (core/test_chapters.py)
    readme["annotations"] = pages.annotation_caption(HERE, ["details/MODEL.md"], "fig1_scheme", CLAUSES)
    content = {page: ({name: blocks[name] for name in names if name in blocks}, readme) for page, names in PAGES.items()}
    content["details/VALIDATION.md"] = (vblocks, vvalues)
    content = pages.form_content(HERE, content, PROBLEM, RESULTS, PREVIOUS, CHAPTER)        # navigation, result, details bar, contents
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
        figures.field_figure(O.load(RESULTS, "field.json"), par.CLOCK_FIELD_G, IMAGES, [os.path.join(RESULTS, "field.json")], "fig7_field")
    pages.sync_all(HERE, page_content())
    print("figures and pages written")
