"""The figures of chapter 2 and the generated parts of its pages, all from the files in results/ that run.py writes:

    python plots.py

The first figure, the red sidebands of the lattice site against the narrow resonance, is specific to this chapter; the map, the optimum and
the dynamics are those of every chapter after chapter 1 (core.figures.manifold_figures), and the tables and numbers they share come from
core.pages.chapter_content. The content is written topic by topic, each part as the page details/X.md of its topic (PAGES), and
core.pages.fold places every part in README.md, as one of its sections with its figures and text, and the appendix and the validation beside
it. core.pages.form_content adds the navigation, the result and the contents of each page. The pages are rewritten from page_content(),
which checks.py compares with the pages.

Where a figure shows the content of a table better, the figure takes its place (FIGURES, core.pages.table_figure_blocks and
core.figures.table_figures): the sixth figure shows the optimum against the initial temperature, and the two figures of the validation the
convergence in the axial levels and the independent numerical routes. The tables that stay hold numbers that no figure gives: the two
optima, the optimum and the parameters.
"""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads, so that a redraw is byte-identical
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import numpy as np
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, HERE)
import config                                                          # noqa: E402
from core import style, figures, pages, optimize as O, trap, threelevel as T, motion as MO, parameters as par          # noqa: E402
from run import PROBLEM, RESULTS, PREVIOUS                            # noqa: E402

CHAPTER = 2
IMAGES = os.path.join(HERE, "images")
ME, CF = style.COLOR["master equation"], style.COLOR["closed form"]
EARLIER = style.MUTED                                                  # the settings of chapter 1
# the generated blocks of each page; every page also quotes the values it marks (core.pages.restrict)
# what Fig. 2.1 marks as added to the harmonic model of chapter 1 (core.style.annotate): the red sideband of the site, which falls with n,
# and its last bound levels, above which an atom is lost
ANNOTATION_LABELS = ("anharmonic site", "loss above the bound levels")
CLAUSES = ["the red sideband of the anharmonic site", "the loss above its bound levels"]
PAGES = {"README.md": ("summary", "fano", "starts"), "details/MODEL.md": ("parameters",), "details/OPTIMUM.md": ("optimum", "starts_text"),
         "details/FANO.md": ("fano_text",), "details/SIDEBANDS.md": ()}
# the figures that take the place of tables: their numbers and image names
FIGURES = dict(starts=(6, "fig6_starts"), truncation="figV1_truncation", routes="figV2_routes")


def source(name):
    return os.path.join(RESULTS, name)


def sideband_figure(sb, shown=20):
    """(a) the red-sideband frequency (E_n - E_(n-1))/h of the lowest axial levels in the harmonic oscillator and in the lattice site, with
    the narrow resonance (its position and its full width) at the optimum of chapter 1 and at that of this chapter; (b) the cooling rate per
    quantum that the narrow resonance gives each level of the site at the two optima"""
    n = np.array(sb["n"])
    fig, axs = style.figure("two", 7.0, ncols=2)
    fig.subplots_adjust(left=0.08, right=0.98, bottom=0.18, top=0.74, wspace=0.32)
    ax = axs[0]
    k = n <= shown
    ax.plot(n[k], np.array(sb["harmonic_kHz"])[k], color=CF, lw=1.0, ls=style.DASHED)
    ax.plot(n[k], np.array(sb["lattice_kHz"])[k], color=ME, lw=1.2, marker="o", ms=2.0)
    c, w = sb["chapter2"]["narrow_kHz"], sb["chapter2"]["width_kHz"]
    ax.axhspan(c - w / 2, c + w / 2, facecolor=style.LIGHT, alpha=0.5, lw=0)
    c, w = sb["chapter1"]["narrow_kHz"], sb["chapter1"]["width_kHz"]
    ax.axhspan(c - w / 2, c + w / 2, facecolor="none", edgecolor=EARLIER, hatch="////", lw=0)
    ax.set(xlabel="axial level n", ylabel="red sideband (E$_n$ − E$_{n−1}$)/h (kHz)", xlim=(0, shown + 1), xticks=range(0, shown + 1, 5))
    ax = axs[1]
    ax.plot(n, sb["chapter1"]["lattice"], color=EARLIER, lw=1.0, marker="o", ms=2.0)
    ax.plot(n, sb["chapter2"]["lattice"], color=ME, lw=1.2, marker="o", ms=2.0)
    ax.plot(n, sb["chapter1"]["harmonic"], color=CF, lw=1.0, ls=style.DASHED)
    ax.set(yscale="log", xlabel="axial level n", ylabel="cooling rate per quantum (s$^{-1}$)", xlim=(0, n[-1] + 1))
    for ax, letter in zip(axs, "ab"):
        style.panel(ax, letter, y=1.06)
    handles = [Line2D([], [], color=CF, lw=1.0, ls=style.DASHED), Line2D([], [], color=ME, lw=1.2, marker="o", ms=2.0),
               Line2D([], [], color=EARLIER, lw=1.0, marker="o", ms=2.0), Patch(facecolor=style.LIGHT, alpha=0.5, lw=0),
               Patch(facecolor="none", edgecolor=EARLIER, hatch="////", lw=0)]
    labels = ["harmonic oscillator", "site, optimum of chapter 2", "site, optimum of chapter 1", "narrow resonance, chapter 2",
              "narrow resonance, chapter 1"]
    key, entry, handler = style.legend_entry(wrap=44)            # the annotations of what this chapter adds (core.style.annotate)
    fig.legend(handles + [key], labels + [entry], loc="upper center", ncol=3, bbox_to_anchor=(0.5, 1.0), handler_map=handler)
    fig.canvas.draw()
    # (a) the red sideband of the site, falling with n along the drawn levels; (b) the last bound levels, above which an atom is lost
    to = axs[0].transData.transform
    lat = np.array(sb["lattice_kHz"])
    style.annotate(axs[0], [style.stadium_along(to((n[k][0], lat[k][0])), to((n[k][-1], lat[k][-1])), 7.0 * fig.dpi / 72)],
                   ANNOTATION_LABELS[0])
    to = axs[1].transData.transform
    tail = [sb["chapter1"]["lattice"][-1], sb["chapter2"]["lattice"][-1]]
    (x0, y0), (x1, y1) = to((n[-3], min(tail))), to((n[-1], max(tail)))
    pad = 6.0 * fig.dpi / 72
    style.annotate(axs[1], [style.stadium(x0 - pad, y0 - pad, x1 + pad, y1 + pad)], ANNOTATION_LABELS[1])
    figures.save(fig, IMAGES, "fig1_sidebands", [source("sidebands.json")])


def page_content():
    blocks, readme, vblocks, vvalues = pages.chapter_content(PROBLEM, RESULTS, PREVIOUS, CHAPTER, split=True)
    tables, vtables, vbounds = pages.table_figure_blocks(PROBLEM, RESULTS, CHAPTER, FIGURES)       # the figures in place of tables
    blocks.update(tables)
    vblocks.update(vtables)
    vvalues.update(vbounds)
    sb = O.load(RESULTS, "sidebands.json")
    lat, harm = np.array(sb["lattice_kHz"]), np.array(sb["harmonic_kHz"])
    c1, c2 = sb["chapter1"], sb["chapter2"]
    # the first level whose red sideband lies outside the narrow resonance of chapter 1, by more than half its width
    off = lambda c: int(np.argmax(np.abs(lat - c["narrow_kHz"]) > c["width_kHz"] / 2)) + 1
    o, prev = O.load(RESULTS, "optimum.json"), O.load(PREVIOUS, "optimum.json")
    floor = lambda q: (q["Gamma_MHz"] / (4 * q["settings"]["Delta_MHz"])) ** 2
    readme.update(spacing1="%.1f" % lat[0], spacing2="%.1f" % lat[1], spacing_top="%.1f" % lat[-1], harmonic="%.2f" % harm[0],
                  N_lattice="%d" % PROBLEM.N, last1="%d" % (off(c1) - 1), last2="%d" % (off(c2) - 1), width1="%.2f" % c1["width_kHz"],
                  width2="%.2f" % c2["width_kHz"], rate_drop="%.0f" % (c1["lattice"][0] / c1["lattice"][9]),
                  narrow1="%.1f" % c1["narrow_kHz"], narrow2="%.1f" % c2["narrow_kHz"], recoil="%.2f" % trap.recoil_kHz(config.TRAP_WAVELENGTH_NM),
                  nstart_prev="%.3f" % prev["nbar_start"], floor=pages.sci(floor(o), 1), floor_prev=pages.sci(floor(prev), 1),
                  tail="%.0f" % (100 * sum(n * q for n, q in enumerate(o["populations"][-1]) if n >= 5) / o["n_10ms"]))
    scan = lambda q, key, v: next(e["n_10ms"] for e in q[key] if abs(e["value"] - v) < 1e-6)
    p1 = O.load(PREVIOUS, "optimum.json")
    r_tol, sigma = T.radial_tolerance(PROBLEM.settings(np.array(o["refinement"]["x"]))), trap.radial_spread(par.STARTS["default"][0])
    readme.update(U="%.2f" % trap.depth_MHz(), probe_gain="%.1f" % ((o["settings"]["Omega_p_MHz"] / p1["settings"]["Omega_p_MHz"]) ** 2),
                  power_rise_prev="%.0f" % (0.5 * (scan(p1, "scan_power", -1.6) + scan(p1, "scan_power", 1.6)) / p1["n_10ms"]),
                  r_tol="%.1f" % r_tol, r_tol_prev="%.1f" % T.radial_tolerance(O.settings_of(p1["refinement"])),
                  inside="%.0f" % (100 * (1 - np.exp(-r_tol ** 2 / (2 * sigma ** 2)))))
    Er = trap.recoil_kHz(config.TRAP_WAVELENGTH_NM)
    appendix = dict(U_Er="%.0f" % (trap.depth_MHz() * 1e3 / Er), NB="%d" % MO.NB, NB_larger="%d" % int(1.5 * MO.NB), N="%d" % PROBLEM.N,
                    semi="%.1f" % (4 / np.pi * trap.depth_MHz() * 1e3 / trap.axial_frequency_kHz()))
    # the spacings near the bottom of the site against perturbation theory, hbar omega_z - n E_r
    pert = harm[:6] - trap.recoil_kHz(config.TRAP_WAVELENGTH_NM) * np.arange(1, 7)
    vvalues.update(pert_dev=pages.up(np.abs(lat[:6] - pert).max(), 2), N_lattice=readme["N_lattice"])
    # the wording of the split page: the initial state and temperatures in the table of the parameters, and the Rabi frequencies and powers
    # of the two tones, which the chapter sets independently, in the table of the two optima
    blocks.update(parameters=pages.par_table(CHAPTER, split=True),
                  summary=pages.summary_table(o, prev, pages.previous_value(RESULTS, o), CHAPTER, extra=("tones",)))
    readme["annotations"] = pages.annotation_caption(HERE, list(PAGES), "fig1_sidebands", CLAUSES)
    content = {page: ({name: blocks[name] for name in names}, readme) for page, names in PAGES.items()}
    content["details/VALIDATION.md"] = (vblocks, vvalues)
    content["details/APPENDIX.md"] = ({}, appendix)
    content = pages.form_content(HERE, content, PROBLEM, RESULTS, PREVIOUS, CHAPTER)       # navigation, result, contents
    return pages.restrict(HERE, content)


if __name__ == "__main__":
    sideband_figure(O.load(RESULTS, "sidebands.json"))
    figures.manifold_figures(PROBLEM, RESULTS, IMAGES, previous=("optimum of chapter 1", os.path.join(PREVIOUS, "optimum.json")), scheme=False)
    figures.table_figures(PROBLEM, RESULTS, IMAGES, FIGURES)
    pages.sync_all(HERE, page_content())
    print("figures and pages written")
