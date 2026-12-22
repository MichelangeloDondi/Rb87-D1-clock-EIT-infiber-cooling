"""The figures of chapter 3 and the generated parts of its pages, all from the files in results/ that run.py writes:

    python plots.py

The five figures are those of every chapter on the D1 manifold (core.figures.manifold_figures), the scheme without its table and with the
annotations of what this chapter adds (ANNOTATIONS), and the tables and numbers they share come from core.pages.manifold_content. The
content is written topic by topic, each part as the page details/X.md of its topic (PAGES), and core.pages.fold places every part in
README.md, as one of its sections with its figures and text, the table of the transitions of the level scheme among them, and the appendix
and the validation beside it. core.pages.form_content adds the navigation, the result and the contents of each page. The pages are rewritten
from page_content(), which checks.py compares with the pages.

Where a figure shows the content of a table better, the figure takes its place (FIGURES, core.pages.table_figure_blocks and
core.figures.table_figures): the sixth figure shows the light shifts and the scattering of the clock states by each tone, the seventh the
optimum against the initial temperature, and the two figures of the validation the convergence in the axial levels and the independent
numerical routes. The tables that stay hold numbers that no figure gives: the two optima, the transitions of the level scheme, the
parameters, the optimum and the atomic data.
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
from core import figures, pages, optimize as O, d1, level_scheme as LS, structure   # noqa: E402
from run import PROBLEM, RESULTS, PREVIOUS                         # noqa: E402

CHAPTER = 3
IMAGES = os.path.join(HERE, "images")
# what Fig. 3.1 marks as added to the three-level model of chapters 1 and 2 (core.level_scheme, rule 21): the thirteen further sublevels,
# one outline for each hyperfine level and side of the clock Lambda system; and F' = 1, whose |1',0> the probe and the control also reach
# from the clock states (core.level_scheme.SECOND_RESONANCE), a second resonance through which the dark state is no longer fully dark
ANNOTATIONS = (LS.Annotation("13 added sublevels", sublevels=LS.ADDED_SUBLEVELS),
               LS.Annotation("F′\u00a0=\u00a01: a second resonance", sublevels=(("excited", 1, (-1, 0, 1)),)))   # no-break spaces


def annotation_clauses():
    """the clauses of the caption of Fig. 3.1 that name its annotations, with the interval between |2',0> and |1',0> at the field and the
    depth of the chapter, from the diagonalization (core.structure)"""
    S = PROBLEM.model.S
    E = structure.eigenstates("5P1/2", S.B_G, S.U_MHz)[0]
    gap = E[structure.STATES.index((2, 0))] - E[structure.STATES.index((1, 0))]
    return ["the 13 further sublevels", "F′ = 1, where the probe and the control drive the clock states to |1′,0⟩ %.0f MHz below |2′,0⟩. "
            "Through this second resonance the dark state is no longer fully dark" % gap]
# the generated blocks of each page; every page also quotes the values it marks (core.pages.restrict)
PAGES = {"README.md": ("far_note", "summary", "fano", "processes", "starts", "far"), "details/MODEL.md": ("parameters", "processes_text"),
         "details/OPTIMUM.md": ("optimum", "starts_text"), "details/FANO.md": ("fano_text",)}
# the figures that take the place of tables: their numbers and image names
FIGURES = dict(processes=(6, "fig6_shifts"), starts=(7, "fig7_starts"), truncation="figV1_truncation", routes="figV2_routes")


def page_content():
    blocks, readme, vblocks, vvalues = pages.manifold_content(PROBLEM, RESULTS, PREVIOUS, CHAPTER, split=True)
    tables, vtables, vbounds = pages.table_figure_blocks(PROBLEM, RESULTS, CHAPTER, FIGURES)       # the figures in place of tables
    blocks.update(tables)
    vblocks.update(vtables)
    vvalues.update(vbounds)
    o, v = O.load(RESULTS, "optimum.json"), O.load(RESULTS, "validation.json")
    if os.path.exists(os.path.join(RESULTS, "far.json")):        # the couplings to the other ground hyperfine level (run.py far)
        PROBLEM.settings(np.array(o["refinement"]["x"]))
        blocks["far"] = pages.far_block(PROBLEM, RESULTS, CHAPTER, FIGURES["processes"][0])
    s, f1 = o["settings"], v["interference_f1"]
    readme.update(rep1=pages.signed(s["rep1_MHz"], 1), rep1_rabi="%.3f" % s["rep1_rabi_MHz"], rep2=pages.signed(s["rep2_MHz"], 1),
                  rep2_rabi="%.3f" % s["rep2_rabi_MHz"], f1_change=pages.signed(100 * (f1["n_10ms_with_f1"] / f1["n_10ms"] - 1), 0))
    vvalues.update(f1_n10=pages.sci(f1["n_10ms_with_f1"]), f1_change=readme["f1_change"])
    c = O.load(RESULTS, "comparison.json")
    prev = {st: O.load(PREVIOUS, O.filename("optimum", st)) for st in ("colder", "hotter")}
    here = {st: O.load(RESULTS, O.filename("optimum", st)) for st in ("colder", "hotter")}
    floor = (o["Gamma_MHz"] / (4 * s["Delta_MHz"])) ** 2
    sv = PROBLEM.settings(np.array(o["refinement"]["x"]))
    tones, probe, control = sv.tones(PROBLEM.model)
    # the strongest eliminated coupling out of |1,-1>: its detuning
    worst = max(((Om ** 2 / (d1.GAMMA ** 2 + 2 * Om ** 2 + 4 * D ** 2), D) for j, g, e, Om, D in PROBLEM.model.couplings(tones)
                 if g == d1.G1 and tones[j].name == readme["dominant"] and not (e in PROBLEM.model.block["excited"] and j == probe)))[1]
    r = o["refinement"]
    halvings = r["iterations"] - (len(r["path"]) - 1)
    readme.update(prev_reps=pages.sci(c["previous_lambda_with_repumpers"]), lambda_nss=pages.sci(c["lambda_n_ss"], 1),
                  lambda_above=pages.factor(c["lambda_n_ss"] / floor), scatter_factor=pages.factor(o["n_ss"] / c["lambda_n_ss"]),
                  dominant_D="%.2f" % (abs(worst) / d1.TWO_PI * 1e-3), rep_step="%g" % (PROBLEM.steps[4] / 2 ** (halvings - 1)),
                  shift_ratio=pages.factor((s["shift_g2_kHz"] - s["shift_g1_kHz"]) / s["narrow_width_kHz"]),
                  factor_colder=pages.factor(here["colder"]["n_10ms"] / prev["colder"]["n_10ms"]),
                  factor_hotter=pages.factor(here["hotter"]["n_10ms"] / prev["hotter"]["n_10ms"]),
                  close_colder="%.0f" % pages_ceil(100 * (here["colder"]["n_10ms"] / here["colder"]["n_ss"] - 1)))
    # the table of the two optima with the Rabi frequencies and powers of the tones, which the chapter sets independently
    blocks["summary"] = pages.summary_table(o, O.load(PREVIOUS, "optimum.json"), pages.previous_value(RESULTS, o), CHAPTER, extra=("tones",))
    readme["annotations"] = pages.annotation_caption(HERE, list(PAGES), "fig1_scheme", annotation_clauses())
    blocks["far_note"] = pages.far_note(PROBLEM, RESULTS, CHAPTER)      # the couplings the scheme lists and does not draw
    content = {page: ({name: blocks[name] for name in names}, readme) for page, names in PAGES.items()}
    content["details/VALIDATION.md"] = (vblocks, vvalues)
    content["details/APPENDIX.md"] = ({"atomic_data": pages.atomic_data_block()}, excited_shift(o))   # the atomic data, Sect. F
    content = pages.form_content(HERE, content, PROBLEM, RESULTS, PREVIOUS, CHAPTER, unshifted=True)   # navigation, result, contents; no field, no trap light
    return pages.restrict(HERE, content)


def pages_ceil(x):
    """a percentage rounded up, for a bound stated on the page"""
    return float(np.ceil(x))


def excited_shift(o):
    """the light shift of the excited sublevel |2',0> of the coherent block by the eliminated couplings, -Omega^2 / 4D for each tone and
    ground sublevel outside the block, at the optimum, and the move of the narrow resonance that it causes through Delta: d delta_+ / d Delta
    = (Delta / sqrt(Delta^2 + Omega^2) - 1) / 2"""
    sv = PROBLEM.settings(np.array(o["refinement"]["x"]))
    tones, probe, control = sv.tones(PROBLEM.model)
    each = {}
    for j, g, e, Om, D in PROBLEM.model.couplings(tones):
        if e == d1.E0 and not ((j == probe and g == d1.G1) or (j == control and g == d1.G2)):
            each[tones[j].name] = each.get(tones[j].name, 0.0) - Om ** 2 / (4 * D)
    total = sum(each.values())
    s = o["settings"]
    Delta, Omega2 = d1.TWO_PI * s["Delta_MHz"], (d1.TWO_PI * s["Omega_c_MHz"]) ** 2 + (d1.TWO_PI * s["Omega_p_MHz"]) ** 2
    slope = 0.5 * (Delta / np.sqrt(Delta ** 2 + Omega2) - 1)
    dominant = max(each, key=lambda name: abs(each[name]))
    return dict(e_dominant=dominant, e_shift=pages.signed(total / d1.TWO_PI * 1e3, 1),
                e_narrow="%.1f" % abs(slope * total / d1.TWO_PI * 1e6), width="%.2f" % s["narrow_width_kHz"])


if __name__ == "__main__":
    figures.manifold_figures(PROBLEM, RESULTS, IMAGES, previous=("optimum of chapter 2", os.path.join(PREVIOUS, "optimum.json")),
                             table_apart=True, annotations=ANNOTATIONS)
    figures.table_figures(PROBLEM, RESULTS, IMAGES, FIGURES)
    pages.sync_all(HERE, page_content())
    print("figures and pages written")
