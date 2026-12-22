"""The figures of chapter 4 and the generated parts of its pages, all from the files in results/ that run.py writes:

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
parameters, the optimum and the tones that the modulators make.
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
from core import figures, pages, optimize as O, d1, dressed, threelevel as T, level_scheme as LS          # noqa: E402
from run import PROBLEM, RESULTS, PREVIOUS                         # noqa: E402

CHAPTER = 4
IMAGES = os.path.join(HERE, "images")
# what Fig. 4.1 marks as added to the model of chapter 3 (core.level_scheme, rule 21): the virtual levels of the F = 1 repumper, which the
# settings of the EOM and the AOM of one laser, stated above the scheme, now fix together with the other three tones
ANNOTATIONS = (LS.Annotation("one laser, an EOM and an AOM", tips=(("F = 1 repumper", None, 2),)),)
CLAUSES = ["the F = 1 repumper, now tied to the probe by the EOM and the AOM of one laser"]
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
    o, v = O.load(RESULTS, "optimum.json"), O.load(RESULTS, "validation.json")
    s, sb = o["settings"], v["all_sidebands"]
    # the table of the two optima, with the settings of the modulators, which chapter 3 does not have, and the detunings of the repumpers
    blocks["summary"] = pages.summary_table(o, O.load(PREVIOUS, "optimum.json"), pages.previous_value(RESULTS, o), CHAPTER,
                                            extra=("modulators", "repumpers"))
    readme.update(aom=pages.signed(s["aom_MHz"], 0), R="%.2g" % s["R"], eom="%.0f" % s["eom_MHz"], beta="%.3f" % s["beta"],
                  forward="%.3f" % s["P_forward_uW"], rep1=pages.signed(s["rep1_detuning_MHz"], 1), rep2=pages.signed(s["rep2_detuning_MHz"], 1),
                  lower="%.1f" % (100 * s["sidebands"]["-1"]), second="%.2f" % (100 * s["sidebands"]["2"]), Delta="%.1f" % s["Delta_MHz"])
    readme["sidebands_change"] = pages.signed(100 * (sb["n_10ms_all"] / sb["n_10ms"] - 1), 2)
    vvalues.update(all_n10=pages.sci(sb["n_10ms_all"]), sidebands_change=readme["sidebands_change"],
                   raman_ratio=pages.up(100 * sb["raman_ratio"], 1))
    readme.update(lower_pct="%.0f" % (100 * s["sidebands"]["-1"]), rabi_rep1="%.1f" % s["rabi0_rep1_MHz"],
                  inside="%.2f" % sum(o["internal_10ms"][0][:2]),
                  other_basin=pages.sci(min(q["n_10ms"] for q in o["refinement"].get("other_searches", [{"n_10ms": o["n_10ms"]}]))))
    # the scattering out of |1,-1> against that of chapter 3, at the two optima
    p3 = d1.IndependentProblem(d1.Model(d1.Structure(0.0, 0.0)))
    s3 = p3.settings(np.array(O.load(PREVIOUS, "optimum.json")["refinement"]["x"]))
    t3, pr3, c3 = s3.tones(p3.model)
    sv = PROBLEM.settings(np.array(o["refinement"]["x"]))
    t4, pr4, c4 = sv.tones(PROBLEM.model)
    out3 = sum(d1.clock_rates(p3.model, t3, pr3, c3)[d1.G1].values())
    out4 = d1.clock_rates(PROBLEM.model, t4, pr4, c4)[d1.G1]
    readme.update(out_ratio=pages.factor(sum(out4.values()) / out3), rep1_out=pages.sci(out4["F = 1 repumper"], 1))
    # the spectrum of the theory at the optimum: the blue sideband against its value at delta = 0, and the carrier, in units of S_0
    G = lambda x: dressed.resolvent(T.TWO_PI * (s["Delta_MHz"] + 1e-3 * x), T.TWO_PI * s["Delta_MHz"],
                                    T.TWO_PI * np.hypot(s["Omega_c_MHz"], s["Omega_p_MHz"]), T.GAMMA)
    wz = o["omega_z_kHz"]
    readme.update(heat_ratio="%.2f" % (abs(G(s["delta_eff_kHz"] - wz)) ** 2 / abs(G(-wz)) ** 2),
                  carrier=pages.sci(T.GAMMA ** 2 * abs(G(s["delta_eff_kHz"])) ** 2 / 4, 1), placement="%.2f" % s["placement"],
                  carrier_rate=pages.sci(1e6 * T.GAMMA * abs(G(s["delta_eff_kHz"])) ** 2 * (T.TWO_PI * s["Omega_p_MHz"]) ** 2 / 4, 1))
    # the grid of the map and the times of the axial populations of Fig. 4.4b
    m = O.load(RESULTS, "map.json")
    times = ["%g" % (1e-3 * t) for t in o["dynamics_times_us"]]
    readme.update(map_grid="%d × %d" % (len(m["detunings"]), len(m["ratios"])), dynamics_times=", ".join(times[:-1]) + " and " + times[-1])
    readme["annotations"] = pages.annotation_caption(HERE, list(PAGES), "fig1_scheme", CLAUSES)
    if os.path.exists(os.path.join(RESULTS, "far.json")):        # the couplings to the other ground hyperfine level (run.py far)
        PROBLEM.settings(np.array(O.load(RESULTS, "optimum.json")["refinement"]["x"]))
        blocks["far"] = pages.far_block(PROBLEM, RESULTS, CHAPTER, FIGURES["processes"][0])
    blocks["far_note"] = pages.far_note(PROBLEM, RESULTS, CHAPTER)      # the couplings the scheme lists and does not draw
    content = {page: ({name: blocks[name] for name in names if name in blocks}, readme) for page, names in PAGES.items()}
    content["details/VALIDATION.md"] = (vblocks, vvalues)
    # navigation, result, contents, and the table of the transitions, which this chapter takes without field and trap light
    content = pages.form_content(HERE, content, PROBLEM, RESULTS, PREVIOUS, CHAPTER, unshifted=True)
    return pages.restrict(HERE, content)


if __name__ == "__main__":
    figures.manifold_figures(PROBLEM, RESULTS, IMAGES, previous=("optimum of chapter 3", os.path.join(PREVIOUS, "optimum.json")),
                             table_apart=True, annotations=ANNOTATIONS)
    figures.table_figures(PROBLEM, RESULTS, IMAGES, FIGURES)
    pages.sync_all(HERE, page_content())
    print("figures and pages written")
