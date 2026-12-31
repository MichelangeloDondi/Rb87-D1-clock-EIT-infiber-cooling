"""The figures of chapter 10 and the generated parts of its pages, all from the files in results/ that run.py writes and from the optimum and
the orbits of chapter 9:

    python plots.py

The six figures are drawn by core.figures.trajectory_figures, the scheme then again without its table, and the tables and numbers they share
come from core.pages.trajectories_content. The content is written topic by topic, each part as the page details/X.md of its topic (PAGES),
and core.pages.fold places every part in README.md, as one of its sections with its figures and text, and the appendix and the validation
beside it, the table of the transitions of the level scheme among them; core.pages.form_content adds the navigation, the bar of the details
pages and their contents, and keeps the result of trajectories_content (own_result). The pages are rewritten from page_content(), which
checks.py compares with the pages.

Where a figure shows the content of a table better, the figure takes its place (FIGURES): the two figures of the validation show the atoms
at rest against the master equation and the changes of the numerical parameters. The tables that stay hold numbers that no figure gives:
the two optima, the transitions of the level scheme, the parameters and the optimum.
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

CHAPTER = 10
IMAGES = os.path.join(HERE, "images")
# what Fig. 10.6 marks as added to the model of chapter 9 (core.figures.trajectories_figure, core.style.annotate): one quantum jump of a
# single trajectory, in which one emission gives the axial kick and the radial recoil together
MARK = "quantum jump"
CLAUSES = ["a quantum jump of one trajectory"]
# the generated blocks of each page; every page also quotes the values it marks (core.pages.restrict)
PAGES = {"README.md": ("far_note", "result", "check", "fano", "trajectories"), "details/MODEL.md": ("parameters",),
         "details/OPTIMUM.md": ("optimum",), "details/CHECK.md": ("check_text",), "details/FANO.md": ("fano_text",),
         "details/TRAJECTORIES.md": ("trajectories_text",)}
# the figures that take the place of tables: the names of the images of the validation
FIGURES = dict(rest="figV1_rest", numerics="figV2_numerics", losses="figV3_losses")


def numerics(v):
    """the changes of the numerical parameters at the optimum (validation.json, core.trajectories.VALIDATION) as rows of
    core.figures.deviations_figure, two for each change (core.pages.validation_contrasts): the difference of the two means with its standard
    error, and the mean difference over the trajectories trapped in both runs with its paired standard error, in percent of <n> after 10 ms
    of the reference"""
    from core import trajectories as TR
    ref = v["reference"]["n_10ms"]
    rows = []
    for key, what, _ in TR.VALIDATION:
        means, means_sem, paired, common, common_sem = pages.validation_contrasts(v, key)
        rows += [(what, 100 * means / ref, 100 * means_sem / ref), ("the same, over the trajectories trapped in both runs", 100 * common / ref,
                                                                    100 * common_sem / ref)]
    return rows


def validation_blocks(fixed, v):
    """the blocks fixed and numerics of details/VALIDATION.md, Figs. V10.1 and V10.2, and the fractions of the atoms at rest lost in 10 ms in
    the trajectories and in the master equation, which the text quotes"""
    blocks = dict(fixed="![Atoms at rest against the master equation](../images/%s.png)\n\n*__Fig. V%d.1. Atoms at rest against the master "
                        "equation.__ %d trajectories of an atom at rest on the axis and off it, against the master equation of chapter 8 at the "
                        "same distance from the axis. Here p is the intensity of the guided mode relative to its value on the axis. (a) Their "
                        "mean over the master equation with its standard error (band). (b) Their difference in standard errors, with the band "
                        "of two standard errors (dotted).*" % (FIGURES["rest"], CHAPTER, fixed["count"]),
                  numerics="![Numerical parameters](../images/%s.png)\n\n*__Fig. V%d.2. Numerical parameters.__ The change of ⟨n⟩ after 10 ms "
                           "with each numerical parameter, from the reference. Each change is given twice. The first is the difference of the two "
                           "means, each over the atoms still trapped in its own run. The second is the mean difference over the trajectories "
                           "trapped in both runs. Each is in percent of the reference, with its standard error (bar) and %g standard errors "
                           "(dotted). %s*"
                           % (FIGURES["numerics"], CHAPTER, v["significance"],
                              "Both standard errors are paired." if all(pages.validation_contrasts(v, key)[2] for key in ("nodes", "step", "levels"))
                              else "The standard error of the first is unpaired and that of the second paired."))
    lost = lambda x: pages._fraction(max(x, 0.0)) if x > 0 else "0"
    values = {}
    for k, atom in enumerate(fixed["atoms"]):
        values.update({"rest_r%d" % k: "%.1f" % atom["r_um"], "rest_lost%d" % k: lost(1 - atom["kept"][-1]),
                       "rest_master%d" % k: lost(1 - atom["master_kept"][-1])})
    return blocks, values


def loss_values(q):
    """the values of the section on the losses (loss.json, run.run_loss)"""
    import run
    import config
    from core import motion
    E, E0 = (motion._site(float(config.TRAP_POWER_W), run.LOSS_BASIS / motion.NB)[i] for i in (0, 4))
    e, a = q["every_level"], q["reference"]
    return dict(loss_bound="%d" % (E0 + E < motion.LATTICE.U_MHz).sum(), loss_kept="%d" % motion.LATTICE.bound, loss_basis0="%d" % motion.NB, loss_basis="%d" % run.LOSS_BASIS,
                loss_change=("(%+.2f ± %.2f) × 10⁻²" % (100 * e["difference"], 100 * e["difference_sem"])).replace("-", "−"),
                loss_moved="%.2f" % abs(100 * (e["lost_10ms"] - a["lost_10ms"])), loss_atoms="{:,}".format(a["trajectories"]), loss_all="%.1f" % (100 * a["lost_10ms"]),
                loss_wall="%.1f" % (100 * a["lost_by_10ms"]["wall"]), loss_spill="%.1f" % (100 * a["lost_by_10ms"]["spill"]), loss_recoil="%.1f" % (100 * a["lost_by_10ms"]["recoil"]),
                loss_dark="%.1f" % (100 * q["dark"]["lost_10ms"]), loss_light="%.1f" % (100 * (a["lost_10ms"] - q["dark"]["lost_10ms"])))


def losses_figure(q):
    """the atoms lost within 10 ms in the cooling light and without it, by the way in which they are lost, with the statistical error of each share"""
    def lost(name, way):
        r = q[name]
        share = r["lost_by_10ms"][way] if way else r["lost_10ms"]
        return 100 * share, 100 * (share * (1 - share) / r["trajectories"]) ** 0.5
    rows = [(said, lost("reference", way), lost("dark", way)) for said, way in (("all", None), ("site without the level", "spill"), ("wall of the core", "wall"), ("recoil", "recoil"))]
    figures.agreement_figure(rows, IMAGES, [os.path.join(RESULTS, "loss.json")], FIGURES["losses"], ("cooling light", "no light"), "atoms lost within 10 ms (percent)", xlim=(-0.05, 2.4))


def page_content():
    o = O.load(RESULTS, "optimum.json")
    PROBLEM.settings(np.array(o["refinement"]["x"]))                 # the model at the field of the optimum
    blocks, readme, vblocks, vvalues = pages.trajectories_content(PROBLEM, RESULTS, PREVIOUS, CHAPTER, split=True)
    figure_blocks, lost = validation_blocks(O.load(RESULTS, "fixed.json"), O.load(RESULTS, "validation.json"))   # in place of the tables
    vblocks.update(figure_blocks)
    vvalues.update(lost)
    more = loss_values(O.load(RESULTS, "loss.json"))
    vvalues.update(more)
    PROBLEM.settings(np.array(o["refinement"]["x"]))
    text = {"trajectories_text": blocks["trajectories_text"]}          # the full text of the section, beside its short form
    readme["annotations"] = pages.annotation_caption(HERE, list(PAGES), "fig6_trajectories", CLAUSES, blocks=text)
    blocks.update(text)
    blocks["far_note"] = pages.far_note(PROBLEM, RESULTS, CHAPTER)      # the couplings the scheme lists and does not draw
    content = {page: ({name: blocks[name] for name in names if name in blocks}, readme) for page, names in PAGES.items()}
    content["details/VALIDATION.md"] = (vblocks, vvalues)
    content = pages.form_content(HERE, content, PROBLEM, RESULTS, PREVIOUS, CHAPTER, own_result=True)   # navigation, contents
    PROBLEM.settings(np.array(o["refinement"]["x"]))
    return pages.restrict(HERE, content)


if __name__ == "__main__":
    figures.trajectory_figures(PROBLEM, RESULTS, PREVIOUS, IMAGES, mark=MARK)
    # the scheme of a split page, without its table, which details/MODEL.md gives as text (core.pages.transitions_block)
    o = O.load(RESULTS, "optimum.json")
    figures.manifold_scheme(PROBLEM, PROBLEM.settings(np.array(o["refinement"]["x"])), IMAGES, [os.path.join(RESULTS, "optimum.json")],
                            internal=o.get("internal_10ms"), table_apart=True)
    path = lambda name: os.path.join(RESULTS, name)
    figures.rest_figure(O.load(RESULTS, "fixed.json"), IMAGES, [path("fixed.json")], FIGURES["rest"])
    v = O.load(RESULTS, "validation.json")
    figures.deviations_figure(numerics(v), IMAGES, [path("validation.json")], FIGURES["numerics"], significance=v["significance"])
    losses_figure(O.load(RESULTS, "loss.json"))
    pages.sync_all(HERE, page_content())
    print("figures and pages written")
