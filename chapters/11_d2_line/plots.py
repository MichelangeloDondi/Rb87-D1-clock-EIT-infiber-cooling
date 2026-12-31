"""The figures of chapter 11 and the generated parts of its pages, all from the files in results/ that run.py writes:

    python plots.py

Fig. 11.1 (images/fig1_scheme.png): the four tones on the D2 line at the optimum of the block model near zero field.
Fig. 11.2 (images/fig2_field.png): <n> after 10 ms and the populations of |1,-1> and |1,0> against the magnetic field on both lines.
Fig. 11.3 (images/fig3_emptying.png): the line strength of |1,0> -> F' = 3 against the field, and the rates that empty |1,0> at the optima.
Fig. 11.4 (images/fig4_couplings.png): <n> after 10 ms on the D2 line with one feature left out.
Fig. 11.5 (images/fig5_rf.png): <n> after 10 ms against steps of the frequencies of the two modulators.
Fig. 11.6 (images/fig6_cloud.png): <n> and the atoms lost against the cooling time, for the moving cloud on both lines.
Fig. 11.7 (images/fig7_sublevels.png): where the atoms of the four clouds are, and which of them carry <n>.
Fig. 11.8 (images/fig8_tolerance.png): <n> of the four clouds with an error of the field.
Fig. V11.1 (images/figV1_numerics.png): <n> at the optima on the axis for other numerical parameters.
Fig. V11.2 (images/figV2_random.png): the ends of the searches from random settings against the sweep of the field.
Fig. V11.3 (images/figV3_low.png): the map with which the search of the D2 cloud near zero field begins.
Fig. V11.4 (images/figV4_beyond.png): <n> on the axis and in the clouds at fields beyond 50 G.

The numbers that the pages quote are page_values(), and the generated tables page_content(), written into their markers by core.pages.sync_all.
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
from matplotlib.lines import Line2D                                # noqa: E402
from matplotlib.ticker import FuncFormatter                        # noqa: E402
from core import constants as KC, d1, figures, optimize as O, pages, structure, style, trap          # noqa: E402
import run                                                         # noqa: E402

CHAPTER = 11
IMAGES = os.path.join(HERE, "images")
RESULTS = run.RESULTS
LINE_STYLE = {"D1": dict(color=style.COLOR["master equation"], ls="-", marker="o", mfc=style.COLOR["master equation"]),
              "D2": dict(color=style.COLOR["D2 line"], ls="-", marker="s", mfc="white")}
minus = lambda text: str(text).replace("-", "−")
sci, two_figures = pages.sci, pages.two_figures


def load(*names):
    return {n: O.load(RESULTS, n + ".json") for n in names if os.path.exists(os.path.join(RESULTS, n + ".json"))}


def best(d, line, lo, hi):
    """the refined minimum of the line in the range of the field"""
    return min((q for q in d["minima"]["minima"] if q["line"] == line and q["window_G"][0] >= lo and q["window_G"][1] <= hi), key=lambda q: q["n_10ms"])


# the figures ---------------------------------------------------------------------------------------------------------------------------------
def scheme():
    o = O.load(RESULTS, "d2_low.json")
    p = run.problem("D2")
    figures.manifold_scheme(p, p.settings(o["refinement"]["x"]), IMAGES, [os.path.join(RESULTS, "d2_low.json")], internal=o.get("internal_10ms"),
                            table_apart=True)


def field_figure(d):
    fig, axs = style.figure("two", 7.4, ncols=2)
    fig.subplots_adjust(left=0.075, right=0.985, bottom=0.17, top=0.84, wspace=0.26)
    rows = {line: d["sweep"]["lines"][line] for line in run.LINES}
    ax = axs[0]
    for line in run.LINES:
        B = [r["B_G"] for r in rows[line]]
        kw = dict(LINE_STYLE[line], ms=2.6, lw=1.0, mew=0.7)
        if line == "D2":
            kw.update(ls=figures.DOTTED, marker="")
        ax.plot(B, [r["n_10ms"] for r in rows[line]], **kw)
    t = d["tensor"]["rows"]
    ax.plot([r["B_G"] for r in t], [r["n_10ms"] for r in t], **dict(LINE_STYLE["D2"], ms=2.8, lw=1.0, mew=0.7))
    for q in d["minima"]["minima"]:
        if q["window_G"][0] >= 0:
            ax.plot([q["B_G"]], [q["n_10ms"]], marker="*", ms=6.5, color=LINE_STYLE[q["line"]]["color"], ls="none", zorder=5)
    ax.set(ylabel="⟨n⟩ after 10 ms", yscale="log")
    ax = axs[1]
    names = [tuple(s) for s in d["sweep"]["sublevels"]]
    for line in run.LINES:
        src = rows[line] if line == "D1" else t
        for g, ls in (((1, -1), "-"), ((1, 0), style.DASHED)):
            ax.plot([r["B_G"] for r in src if r["B_G"] > 0], [r["ground"][names.index(g)] for r in src if r["B_G"] > 0],
                    color=LINE_STYLE[line]["color"], ls=ls, lw=1.1)
    ax.set(ylabel="population after 10 ms", ylim=(0, 1.02))
    for ax, letter in zip(axs, "ab"):
        ax.set_xscale("symlog", linthresh=1.0, linscale=0.6)
        ax.set_xlabel("magnetic field B (G)")
        ax.set_xticks([-50, -10, -1, 0, 1, 10, 50] if letter == "a" else [0, 1, 10, 50])
        ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: minus("%g" % v)))
        style.panel(ax, letter, y=1.05)
    axs[0].set_xlim(-55, 55)
    axs[1].set_xlim(0, 55)
    c1, c2 = (LINE_STYLE[line]["color"] for line in run.LINES)
    fig.legend([Line2D([], [], **dict(LINE_STYLE["D1"], ms=3, lw=1.0)), Line2D([], [], color=c2, ls=figures.DOTTED, lw=1.0),
                Line2D([], [], **dict(LINE_STYLE["D2"], ms=3, lw=1.0)), Line2D([], [], color=style.INK, marker="*", ms=7, ls="none")],
               ["D1 line", "D2 line, block model", "D2 line, full tensor shift", "lowest points (Table 11.1)"], loc="upper left", ncol=2,
               bbox_to_anchor=(0.06, 1.0))
    fig.legend([Line2D([], [], color=c1, lw=1.1), Line2D([], [], color=c1, lw=1.1, ls=style.DASHED), Line2D([], [], color=c2, lw=1.1),
                Line2D([], [], color=c2, lw=1.1, ls=style.DASHED)], ["|1,−1⟩, D1 line", "|1,0⟩, D1 line", "|1,−1⟩, D2 line", "|1,0⟩, D2 line"],
               loc="upper left", ncol=2, bbox_to_anchor=(0.57, 1.0))
    figures.save(fig, IMAGES, "fig2_field", [os.path.join(RESULTS, n) for n in ("sweep.json", "tensor.json", "minima.json")])


def rf_figure(d):
    e = np.array(d["rf"]["steps_kHz"])
    fig, axs = style.figure("two", 7.8, ncols=2)
    fig.subplots_adjust(left=0.075, right=0.86, bottom=0.15, top=0.91, wspace=0.3)
    k = int(np.argmin(np.abs(e)))
    for ax, line, letter in zip(axs, run.LINES, "ab"):
        n = np.array(d["rf"]["n_10ms"][line])
        im = ax.contourf(e, e, np.log10(n / n[k, k]).T, levels=np.linspace(0.0, 1.2, 13), cmap="cividis", extend="both")
        ax.contour(e, e, (n / n[k, k]).T, levels=[1.1, 2.0], colors=["white"], linewidths=[0.8, 0.8], linestyles=["-", "--"])
        ax.plot(e, -e, color=style.INK, ls=style.DASHED, lw=1.0)
        ax.set(xlabel="step of f$_{EOM}$ (kHz)", ylabel="step of the shift f$_A$ (kHz)", xlim=(e[0], e[-1]), ylim=(e[0], e[-1]),
               title="%s line" % line)
        style.panel(ax, letter, y=1.03)
    cax = fig.add_axes([0.885, 0.15, 0.018, 0.76], label="<colorbar>")
    bar = fig.colorbar(im, cax=cax, ticks=np.log10([1, 2, 5, 10]))
    bar.ax.set_yticklabels(["1", "2", "5", "10"])
    bar.set_label("⟨n⟩ relative to its value without steps")
    figures.save(fig, IMAGES, "fig5_rf", [os.path.join(RESULTS, "rf.json")])


CLOUDS = (("D1", "D1 line, near zero field"), ("D1 high", "D1 line, high field"), ("D2 low", "D2 line, near zero field"), ("D2 high", "D2 line, high field"))
CLOUD_STYLE = {"D1": dict(color=style.COLOR["master equation"], ls="-", marker="o", mfc=style.COLOR["master equation"]),
               "D1 high": dict(color=style.COLOR["master equation"], ls=style.DASHED, marker="^", mfc="white"),
               "D2 low": dict(color=style.COLOR["D2 line"], ls="-", marker="s", mfc="white"),
               "D2 high": dict(color=style.COLOR["D2 line"], ls=style.DASHED, marker="D", mfc=style.COLOR["D2 line"])}


def cloud_figure(d):
    """<n> and the fraction of atoms lost against the cooling time, for the four clouds of cloud.json"""
    fig, axs = style.figure("two", 7.2, ncols=2)
    fig.subplots_adjust(left=0.08, right=0.985, bottom=0.16, top=0.82, wspace=0.26)
    for key, _ in CLOUDS:
        q = d["cloud"]["points"][key]["cloud"]
        t = 1e-3 * np.array(q["times_us"])
        axs[0].errorbar(t, q["n_t"], yerr=q["sem_t"], ms=3.6, lw=1.0, capsize=2, **CLOUD_STYLE[key])
        axs[1].plot(t, 100 * (1 - np.array(q["kept_t"])), ms=3.6, lw=1.0, **CLOUD_STYLE[key])
    axs[0].set(ylabel="⟨n⟩ of the trapped atoms", yscale="log")
    axs[1].set(ylabel="atoms lost (percent)", ylim=(0, None))
    for ax, letter in zip(axs, "ab"):
        ax.set(xscale="log", xlabel="cooling time (ms)")
        ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: "%g" % v))
        style.panel(ax, letter, y=1.03)
    fig.legend([Line2D([], [], ms=3.6, lw=1.0, **CLOUD_STYLE[k]) for k, _ in CLOUDS], [n for _, n in CLOUDS], loc="upper left", ncol=2, bbox_to_anchor=(0.06, 1.0))
    figures.save(fig, IMAGES, "fig6_cloud", [os.path.join(RESULTS, "cloud.json")])


def field_name(B):
    return "%.0f mG" % (1e3 * B) if B < 1 else "%.0f G" % B


def emptying_figure(d):
    """(a) the line strength of |1,0> -> F' = 3 in sigma- light against the field, with the light of the lattice and without it; (b) the rates at which the probe alone and the
    F = 1 repumper excite |1,0> at the optima, with the atoms that stay there"""
    fig, (ax, bx) = style.figure("two", 7.0, ncols=2)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.17, top=0.86, wspace=0.27)
    B = np.geomspace(0.03, 60, 45)
    strength = lambda b, U, tensor: sum(d1.Structure(b, U, 0.0, "D2", tensor).a(-1, (1, 0), e) ** 2 for e in structure.STATES_D2 if e[0] == 3)
    ax.plot(B, [strength(b, trap.depth_MHz(), "full") for b in B], color=LINE_STYLE["D2"]["color"], lw=style.DATA_PT, label="in the lattice")
    ax.plot(B, [strength(b, 0.0, "off") for b in B], color=LINE_STYLE["D2"]["color"], lw=style.DATA_PT, ls=style.DASHED, label="without its light")
    q = emptying(d)
    for r in q:
        if r["line"] == "D2":
            ax.plot([r["B_G"]], [r["repumper"][2]], marker="*", ms=8, color=LINE_STYLE["D2"]["color"], ls="none", zorder=4)
    ax.set(xscale="log", yscale="log", xlim=(0.03, 60), ylim=(1e-7, 2e-2), xlabel="magnetic field B (G)", ylabel="line strength of |1,0⟩ → F′ = 3")
    ax.legend(loc="lower right", frameon=False)
    x = np.arange(len(q))
    bx.plot(x, [r["probe"][0] for r in q], marker="o", color=style.COLOR["probe"], ls="none", ms=6, label="probe alone")
    bx.plot([i for i, r in zip(x, q) if r["line"] == "D2"], [r["repumper"][0] for r in q if r["line"] == "D2"], marker="s", mfc="white", mew=1.2, color=style.COLOR["F = 1 repumper"],
            ls="none", ms=6, label="F = 1 repumper")
    for i, r in zip(x, q):
        bx.text(i, 3.2e5, "%.2g %%" % (100 * r["pop"]), ha="center", va="center", fontsize=style.TEXT_MIN_PT)
    bx.text(-0.45, 9e5, "atoms in |1,0⟩ after 10 ms", ha="left", va="center", fontsize=style.TEXT_MIN_PT)
    bx.set(yscale="log", ylim=(8, 2e6), xlim=(-0.55, len(q) - 0.45), xlabel="line and field of the optimum", ylabel="excitation rate of |1,0⟩ (s⁻¹)")
    bx.set_xticks(x, ["%s\n%s" % (r["line"], field_name(r["B_G"])) for r in q])
    bx.xaxis.set_minor_locator(style.plt.NullLocator())
    bx.legend(loc="lower left", frameon=False)
    for a, letter in zip((ax, bx), "ab"):
        style.panel(a, letter, y=1.03)
    figures.save(fig, IMAGES, "fig3_emptying", [os.path.join(RESULTS, "minima.json")])


FEATURES = (("F' = 0", "without F′ = 0"), ("F' = 1", "without F′ = 1"), ("F' = 3", "without F′ = 3"), ("|2,-2> -> |3',-3>", "without |2,−2⟩ → |3′,−3⟩"),
            ("tensor light shift", "without the tensor light shift"), ("full", "with the whole tensor light shift"))


def couplings_figure(d):
    """<n> after 10 ms at the two optima of the D2 line when one feature is left out, over that of the model, with the tones held and set again"""
    n = {(q["optimum"], q["left_out"], q["tones"]): q["n_10ms"] for q in d["couplings"]["rows"]}
    fig, axs = style.figure("two", 6.0, ncols=2, sharey=True)
    fig.subplots_adjust(left=0.245, right=0.985, bottom=0.18, top=0.80, wspace=0.07)
    y = np.arange(len(FEATURES))
    for ax, f, title, letter in zip(axs, ("low", "high"), ("near zero field", "high field"), "ab"):
        for tones, dy, kw in (("frozen", -0.14, dict(marker="o", mfc="white")), ("set again", 0.14, dict(marker="o"))):
            ratio = [n[(f, key, tones)] / n[(f, "every coupling", tones)] if n[(f, key, tones)] else np.nan for key, _ in FEATURES]
            ax.plot(ratio, y + dy, color=LINE_STYLE["D2"]["color"], ls="none", ms=5, mew=1.1, zorder=3, **kw)
        ax.axvline(1, color=style.INK, lw=style.FRAME_PT, zorder=1)
        for yi in y:
            ax.axhline(yi, color=style.LIGHT, lw=0.4, zorder=0)
        ax.set(xscale="log", xlim=(0.6, 120), ylim=(len(FEATURES) - 0.5, -0.5), xlabel="⟨n⟩ over that of the whole model", title=title)
        ax.set_xticks([1, 10, 100], ["1", "10", "100"])
        ax.tick_params(axis="y", which="both", left=False)
        style.panel(ax, letter, y=1.03)
    figures.row_names(axs[0], y, [name for _, name in FEATURES])
    fig.legend([Line2D([], [], color=LINE_STYLE["D2"]["color"], marker="o", mfc=c, ls="none", ms=5) for c in ("white", LINE_STYLE["D2"]["color"])],
               ["tones held", "tones set again"], loc="upper right", ncol=2, bbox_to_anchor=(0.985, 1.0))
    figures.save(fig, IMAGES, "fig4_couplings", [os.path.join(RESULTS, "couplings.json")])


def sublevels_figure(d):
    """the four clouds after 10 ms: (a) the atoms in |1,-1>, in |1,0> and in the other sublevels; (b) the part of <n> that each carries, population times <n>"""
    fig, axs = style.figure("two", 5.2, ncols=2, sharey=True)
    fig.subplots_adjust(left=0.185, right=0.985, bottom=0.205, top=0.815, wspace=0.08)
    looks = (("|1,−1⟩", style.OKABE_ITO["blue"], None), ("|1,0⟩", style.OKABE_ITO["reddish_purple"], "///"), ("other sublevels", style.LIGHT, None))
    for y, (key, _) in enumerate(CLOUDS):
        g = d["cloud"]["points"][key]["cloud"]["ground"]
        pop = [g["1,-1"]["pop"], g["1,+0"]["pop"], sum(q["pop"] for s, q in g.items() if s not in ("1,-1", "1,+0"))]
        heat = [g["1,-1"]["pop"] * g["1,-1"]["n"], g["1,+0"]["pop"] * g["1,+0"]["n"], sum(q["pop"] * q["n"] for s, q in g.items() if s not in ("1,-1", "1,+0"))]
        for ax, parts in zip(axs, (pop, heat)):
            left = 0.0
            for v, (name, color, hatch) in zip(parts, looks):
                ax.barh([y], [100 * v], left=left, height=0.62, fc=color, ec="white", lw=0.4, hatch=hatch, label=name if y == 0 and ax is axs[0] else None, zorder=2)
                left += 100 * v
    axs[0].set(xlim=(0, 100), xlabel="atoms (percent)", ylim=(3.5, -0.5))
    axs[1].set(xlim=(0, 8), xlabel="part of ⟨n⟩ after 10 ms (10⁻²)")
    figures.row_names(axs[0], range(4), [name.replace(" line", "") for _, name in CLOUDS])
    axs[1].tick_params(axis="y", which="both", left=False)
    fig.legend(*axs[0].get_legend_handles_labels(), loc="upper left", ncol=3, bbox_to_anchor=(0.175, 1.0))
    for ax, letter in zip(axs, "ab"):
        style.panel(ax, letter, y=1.03)
    figures.save(fig, IMAGES, "fig7_sublevels", [os.path.join(RESULTS, "cloud.json")])


def tolerance_figure(d):
    """<n> of the four clouds between 7 and 10 ms with an error of the field and every tone held, over its value without an error, with the standard error of the pairs"""
    fig, axs = style.figure("two", 6.4, ncols=2)
    fig.subplots_adjust(left=0.08, right=0.985, bottom=0.185, top=0.84, wspace=0.25)
    for ax, keys, letter in zip(axs, (("D1", "D2 low"), ("D1 high", "D2 high")), "ab"):
        for k in keys:
            rows = d["cloud_field"]["clouds"][k]
            e = sorted(r["error_G"] for r in rows)
            change = [relative(rows, x) if x else (0.0, 0.0) for x in e]
            ax.errorbar(np.array(e) * (1e3 if letter == "a" else 1), [1 + 1e-2 * c for c, _ in change], yerr=[1e-2 * q for _, q in change], ms=4, lw=1.0, capsize=2,
                        label="%s line" % k[:2], **CLOUD_STYLE[k])
        ax.axhline(1, color=style.INK, lw=style.FRAME_PT, zorder=1)
        ax.set(ylabel="⟨n⟩ over that without error", ylim=(0, 6.3) if letter == "a" else (0, 2.6), xlabel="error of the field (%s)" % ("mG" if letter == "a" else "G"), title="near zero field" if letter == "a" else "high field")
        ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: minus("%g" % v)))
        ax.legend(loc="upper left" if letter == "a" else "upper center", frameon=False)
        style.panel(ax, letter, y=1.03)
    figures.save(fig, IMAGES, "fig8_tolerance", [os.path.join(RESULTS, "cloud_field.json")])


NUMERICS = (("quick, 28 levels", "quick evolution, 28 levels"), ("quick, 28 levels, order 8", "the same, order 8"), ("quick, 16 levels, 4 nodes", "16 levels, 4 nodes"),
            ("quick, 12 levels, 4 nodes", "12 levels, 4 nodes"), ("coherent model, 12 levels, 4 nodes", "coherent model, 12 levels"))
SPOTS = (("D1", "low", "D1, near zero field", dict(marker="o", color=LINE_STYLE["D1"]["color"])), ("D1", "high", "D1, high field", dict(marker="^", color=LINE_STYLE["D1"]["color"], mfc="white")),
         ("D2", "low", "D2, near zero field", dict(marker="s", color=LINE_STYLE["D2"]["color"], mfc="white")), ("D2", "high", "D2, high field", dict(marker="D", color=LINE_STYLE["D2"]["color"])))


def numerics_figure(d):
    """<n> after 10 ms at the two optima of each line for other numerical parameters, as the difference from the evolution of chapter 7 on all the levels"""
    n = {(q["case"], q["line"], q["optimum"]): q["n_10ms"] for q in d["validation"]["rows"]}
    fig, ax = style.figure("two", 5.6)
    fig.subplots_adjust(left=0.215, right=0.985, bottom=0.19, top=0.86)
    y = np.arange(len(NUMERICS))
    for k, (line, f, name, kw) in enumerate(SPOTS):
        here = n[("evolution of chapter 7, all levels", line, f)]
        ax.plot([100 * (n[(case, line, f)] / here - 1) for case, _ in NUMERICS], y + 0.13 * (k - 1.5), ls="none", ms=4.6, mew=1.0, label=name, zorder=3, **kw)
    ax.axvline(0, color=style.INK, lw=style.FRAME_PT, zorder=1)
    figures.row_names(ax, y, [name for _, name in NUMERICS])
    ax.set(xlim=(-8, 3), ylim=(len(NUMERICS) - 0.5, -0.5), xlabel="difference of ⟨n⟩ from the evolution of chapter 7 on all the levels (percent)")
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: minus("%g" % v)))
    fig.legend(loc="upper left", ncol=4, bbox_to_anchor=(0.2, 1.0), handletextpad=0.2, columnspacing=1.2)
    figures.save(fig, IMAGES, "figV1_numerics", [os.path.join(RESULTS, "validation.json")])


def random_figure(d):
    """the ends of the searches from random settings, in the block model on 16 levels, against the lowest point that the sweep found at each field in the same model"""
    fig, axs = style.figure("two", 6.4, ncols=2, sharey=True)
    fig.subplots_adjust(left=0.08, right=0.985, bottom=0.18, top=0.83, wspace=0.07)
    for ax, line, letter in zip(axs, run.LINES, "ab"):
        rows = sorted((r for r in d["sweep"]["lines"][line] if r["B_G"] >= 0), key=lambda r: r["B_G"])
        ax.plot([r["B_G"] for r in rows], [r["search_n_10ms"] for r in rows], color=LINE_STYLE[line]["color"], lw=style.DATA_PT, zorder=2, label="sweep of the field")
        ends = [r for r in d["random"]["searches"] if r["line"] == line]
        ax.plot([r["x"][6] for r in ends], [r["n_10ms"] for r in ends], marker="o", mfc="white", mew=1.0, ms=4, ls="none", color=style.OKABE_ITO["vermilion"], zorder=3, label="searches from random settings")
        ax.set_xscale("symlog", linthresh=1.0, linscale=0.6)
        ax.set(yscale="log", xlim=(0, 55), ylim=(3e-3, 0.8), xlabel="magnetic field B (G)", title="%s line" % line)
        ax.set_xticks([0, 1, 10, 50])
        ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: "%g" % v))
        style.panel(ax, letter, y=1.03)
    axs[0].set_ylabel("⟨n⟩ after 10 ms")
    fig.legend(*axs[0].get_legend_handles_labels(), loc="upper left", ncol=2, bbox_to_anchor=(0.07, 1.0))
    figures.save(fig, IMAGES, "figV2_random", [os.path.join(RESULTS, n) for n in ("sweep.json", "random.json")])


def low_figure(d):
    """the 24 settings of the map of run.cloud_low(): <n> of the D2 cloud against the offset of the narrow resonance, for two fields, two two-photon detunings and two probe
    ratios, and <n> of the final cloud"""
    q, final = d["cloud_low"]["map"], d["cloud"]["points"]["D2 low"]["cloud"]
    fig, axs = style.figure("two", 6.4, ncols=2, sharey=True)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.18, top=0.79, wspace=0.07)
    color = style.COLOR["D2 line"]
    for ax, B, letter in zip(axs, run.LOW_G, "ab"):
        ax.axhline(final["n_window"], color=style.LIGHT, lw=3.0, zorder=1)
        for delta, ls in zip(run.LOW_DELTA_KHZ, ("-", style.DASHED)):
            for ratio, marker in zip(run.LOW_RATIO, "os"):
                rows = sorted((r for r in q if abs(r["x"][6] - B) < 1e-9 and r["x"][3] == delta and r["x"][1] == ratio), key=lambda r: r["x"][2])
                ax.errorbar([r["x"][2] for r in rows], [r["n_window"] for r in rows], yerr=[r["sem"] for r in rows], color=color, ls=ls, marker=marker, mfc="white" if marker == "o" else color,
                            ms=4, lw=1.0, capsize=1.5, zorder=3)
        ax.set(yscale="log", ylim=(0.045, 0.6), xlim=(-8, 88), xlabel="offset of the narrow resonance ε/2π (kHz)", title="B = %.0f mG" % (1e3 * B))
        ax.set_yticks([0.05, 0.1, 0.2, 0.5], ["0.05", "0.1", "0.2", "0.5"])
        ax.yaxis.set_minor_formatter(FuncFormatter(lambda v, _: ""))
        style.panel(ax, letter, y=1.03)
    axs[0].set_ylabel("⟨n⟩ from 7 to 10 ms")
    handles = [Line2D([], [], color=color, ls=ls, marker=m, mfc="white" if m == "o" else color, ms=4, lw=1.0) for ls in ("-", style.DASHED) for m in "os"]
    names = ["δ$_{eff}$/2π = %s kHz, Ω$_p$/Ω$_c$ = %.2f" % (minus("%+.0f" % delta), 10 ** ratio) for delta in run.LOW_DELTA_KHZ for ratio in run.LOW_RATIO]
    fig.legend(handles + [Line2D([], [], color=style.LIGHT, lw=3.0)], names + ["the final cloud"], loc="upper center", ncol=3, bbox_to_anchor=(0.53, 1.0), fontsize=style.TEXT_MIN_PT)
    figures.save(fig, IMAGES, "figV3_low", [os.path.join(RESULTS, n) for n in ("cloud_low.json", "cloud.json")])


def beyond_figure(d):
    """<n> against the field from 45 to 65 G: (a) one atom on the axis, with the other settings optimized again; (b) the moving clouds at the settings of an optimum"""
    q = d["beyond"]
    fig, (ax, bx) = style.figure("two", 6.6, ncols=2)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.175, top=0.845, wspace=0.25)
    for line in run.LINES:
        rows = sorted((r for r in q["axis"] if r["line"] == line), key=lambda r: r["B_G"])
        ax.plot([r["B_G"] for r in rows], [1e2 * r["n_10ms"] for r in rows], ms=4, lw=1.0, label="%s line" % line, **LINE_STYLE[line])
    ax.set(xlabel="magnetic field B (G)", ylabel="⟨n⟩ after 10 ms (10⁻²)", ylim=(0, 2.6), xticks=run.BEYOND_G, title="one atom on the axis")
    ax.legend(loc="upper left", frameon=False)
    looks = {"D1 high": ("D1 line, settings of %.0f G", CLOUD_STYLE["D1 high"]), "D2 high": ("D2 line, settings of %.0f G", CLOUD_STYLE["D2 high"]),
             "D2 top": ("D2 line, settings of %.0f G", CLOUD_STYLE["D2 low"])}
    for key, (name, kw) in looks.items():
        rows = sorted(q["clouds"][key], key=lambda r: r["B_G"])
        own = next(r["B_G"] for r in rows if r["B_G"] not in run.BEYOND_G)
        bx.errorbar([r["B_G"] for r in rows], [r["n_window"] for r in rows], yerr=[r["sem_window"] for r in rows], ms=4, lw=1.0, capsize=2, label=name % own, **kw)
    bx.set(xlabel="magnetic field B (G)", ylabel="⟨n⟩ from 7 to 10 ms", ylim=(0, 0.72), title="moving clouds")
    bx.legend(loc="upper left", frameon=False)
    for a, letter in zip((ax, bx), "ab"):
        style.panel(a, letter, y=1.03)
    figures.save(fig, IMAGES, "figV4_beyond", [os.path.join(RESULTS, "beyond.json")])


# the tables ----------------------------------------------------------------------------------------------------------------------------------
pm = lambda v, e: "(%.2f ± %.2f) × 10⁻²" % (100 * v, 100 * e)


def relative(rows, e):
    """the change of the mean <n> between 7 and 10 ms and its standard error, in percent, of the cloud in a field with the error e"""
    here, q = next(r for r in rows if r["error_G"] == 0.0)["n_window"], next(r for r in rows if r["error_G"] == e)
    return 100 * q["difference"] / here, 100 * q["difference_sem"] / here


def beyond_values(d):
    """the clouds at the fields of their own optima, and those of the D2 line at 45 G from the settings of both of its minima on the axis"""
    c, at = d["beyond"]["clouds"], lambda rows, B: min(rows, key=lambda r: abs(r["B_G"] - B))
    x = {k: d["cloud"]["points"][k]["x"][6] for k in ("D1 high", "D2 high")}
    here = {k: at(c[k], B) for k, B in x.items()}
    top = min(c["D2 top"], key=lambda r: r["B_G"])
    return dict(beyond_max="%.0f" % max(run.BEYOND_G), beyond_d1=pm(here["D1 high"]["n_window"], here["D1 high"]["sem_window"]), beyond_d1_B="%.1f" % x["D1 high"],
                beyond_d2=pm(here["D2 high"]["n_window"], here["D2 high"]["sem_window"]), beyond_d2_B="%.1f" % x["D2 high"], beyond_top_B="%.1f" % top["B_G"],
                beyond_d2_45="%.1f" % (at(c["D2 high"], 45.0)["n_window"] / here["D2 high"]["n_window"]), beyond_top="%.1f" % (top["n_window"] / here["D2 high"]["n_window"]))


def emptying_values(d):
    """how often an atom on the axis leaves |1,-1> and |1,0> within the time of emptying.json, in percent, on both lines and with single features of the D2 line left out"""
    q = {(r["line"], r["left_out"], tuple(r["sublevel"])): "%.0f" % (100 * r["leaves"]) for r in d["emptying"]["rows"]}
    return dict(empt_d1=q["D1", "nothing", (1, -1)], empt_d2=q["D2", "nothing", (1, -1)], empt_d1_zero=q["D1", "nothing", (1, 0)], empt_d2_zero=q["D2", "nothing", (1, 0)],
                empt_f3=q["D2", "F' = 3", (1, -1)], empt_mixing=q["D2", "mixing by the tensor shift", (1, -1)], empt_alone=q["D2", "F' = 0, 1 and 3", (1, -1)])


def cloud_field_values(d):
    """the largest change of <n> of each cloud within an error of the field"""
    out = {"field_count_" + line.lower(): "{:,}".format(d["cloud_field"]["count"][line]) for line in run.LINES}
    for k, name in (("D1", "d1"), ("D2 low", "d2"), ("D1 high", "d1_high"), ("D2 high", "d2_high")):
        for e in sorted({abs(e) for e in run.FIELD_ERRORS_G[k]}):
            key = "held_%s_%s" % (name, ("%.0f" % (1e3 * e)) if e < 0.1 else ("%gG" % e).replace(".", ""))
            out[key] = "%.0f" % max(abs(relative(d["cloud_field"]["clouds"][k], s * e)[0]) for s in (-1, 1))
    return out


def cloud_values(d):
    p = {k: d["cloud"]["points"][k]["cloud"] for k, _ in CLOUDS}
    n = {k: q["n_10ms"] for k, q in p.items()}
    low = min(("D2 low", "D2 high"), key=n.get)
    m = d["cloud"]["block_model"]
    lost = lambda k: "%.1f" % (100 * p[k]["lost_10ms"])
    ten = O.load(os.path.join(os.path.dirname(HERE), "10_trajectories", "results"), "trajectories.json")["n_10ms"]
    return dict(cloud_d1=pm(n["D1"], p["D1"]["sem"]), cloud_d2=pm(n[low], p[low]["sem"]), cloud_ratio="%.1f" % (n[low] / min(n["D1"], n["D1 high"])),
                cloud_ch10=sci(ten, 2), cloud_d1_factor="%.1f" % (n["D1 high"] / n["D1"]), cloud_field="near zero field" if low == "D2 low" else "at high field",
                cloud_other="%.1f" % (max(n["D2 low"], n["D2 high"]) / n[low]), cloud_d1_high=pm(n["D1 high"], p["D1 high"]["sem"]), cloud_lost_d1=lost("D1"),
                cloud_lost_d1_high=lost("D1 high"), cloud_lost_d2=lost(low), cloud_photons_d1="%.0f" % p["D1"]["photons"],
                cloud_photons_d2="%.0f" % p[low]["photons"], cloud_block_n=pm(m["block"]["n_10ms"], m["block"]["sem"]), cloud_full_n=pm(m["full"]["n_10ms"], m["full"]["sem"]),
                low_zero="%.0f" % (100 * p["D2 low"]["ground"]["1,+0"]["pop"]), low_zero_d1="%.0f" % (100 * p["D1"]["ground"]["1,+0"]["pop"]),
                cloud_d2_low=pm(n["D2 low"], p["D2 low"]["sem"]), cloud_d2_high=pm(n["D2 high"], p["D2 high"]["sem"]))


def optima_block(d):
    """the settings of the optima of one atom on the axis and of the four clouds"""
    q = [("%s, axis" % r["line"], r["B_G"], r["settings"]) for r in (best(d, "D1", 0, 8), best(d, "D1", 8, 50), best(d, "D2", 0, 8), best(d, "D2", 8, 33), best(d, "D2", 33, 50))]
    q += [("%s, cloud" % k[:2], d["cloud"]["points"][k]["x"][6], d["cloud"]["points"][k]["settings"]) for k, _ in CLOUDS]
    out = ["| Setting | %s |" % " | ".join(name for name, _, _ in q), "|---|" + "---|" * len(q)]
    row = lambda name, f: out.append("| %s | %s |" % (name, " | ".join(minus(f(B, s)) for _, B, s in q)))
    row("magnetic field B", lambda B, s: "%.0f mG" % (1e3 * B) if abs(B) < 1 else "%.1f G" % B)
    row("detuning of the control Δ/2π (MHz)", lambda B, s: "%.0f" % s["Delta_MHz"])
    row("probe ratio Ω_p/Ω_c", lambda B, s: "%.3f" % s["ratio"])
    row("control Ω_c/2π (MHz)", lambda B, s: "%.1f" % s["Omega_c_MHz"])
    row("two-photon detuning δ_eff/2π (kHz)", lambda B, s: "%+.0f" % s["delta_eff_kHz"])
    row("EOM frequency (MHz)", lambda B, s: "%.0f" % s["eom_MHz"])
    row("EOM index β", lambda B, s: "%.2f" % s["beta"])
    row("AOM drive frequency (MHz)", lambda B, s: "%.0f" % (abs(s["aom_MHz"]) / 2))
    row("back-reflection R", lambda B, s: "%.2f" % s["R"])
    return "\n".join(out)


def rate(S, tone, g, e):
    """(the rate (1/s) at which a tone alone excites g -> e, its detuning (MHz), the line strength of the transition)"""
    a = float(S.A[tone.q][S.ge[e], S.g[g]])
    Om, D = d1.TWO_PI * tone.rabi0_MHz * a, d1.TWO_PI * (tone.f_MHz - S.transition_MHz(g, e))
    return float(1e6 * S.gamma * Om ** 2 / (S.gamma ** 2 + 2 * Om ** 2 + 4 * D ** 2)), float(D / d1.TWO_PI), a ** 2


def rate_to(S, tone, g, F):
    """rate() summed over every excited sublevel named in the hyperfine level F, with the detuning of the strongest and its name. The whole tensor light shift of 5P3/2 mixes
    sublevels whose m differ by two, so that one polarization reaches several of them"""
    every = {e: rate(S, tone, g, e) for e in S.ge if e[0] == F}
    top = max(every, key=lambda e: every[e][2])
    return sum(r[0] for r in every.values()), every[top][1], sum(r[2] for r in every.values()), top


def emptying(d):
    """for each optimum of Table 11.1: the two-photon detuning of the second Lambda system, and what the probe and the F = 1 repumper do to |1,0>, on the D2 line with the
    whole tensor light shift"""
    out = []
    for line, lo, hi in (("D1", 0, 8), ("D1", 8, 50), ("D2", 0, 8), ("D2", 8, 33), ("D2", 33, 50)):
        q = best(d, line, lo, hi)
        p = run.problem(line, "full" if line == "D2" else "diagonal")
        x = np.array(q["x"])
        S = p.model_at(x[6]).S
        t = {t.name: t for t in p.settings(x).tones(p.model_at(x[6]))[0]}
        out.append(dict(line=line, B_G=x[6], pop=q["ground"]["1,+0"]["pop"], probe=rate_to(S, t["probe"], (1, 0), 2),
                        two_photon=t["probe"].f_MHz - t["control"].f_MHz - (S.Eg[S.g[(2, 2)]] - S.Eg[S.g[(1, 0)]]),
                        repumper=rate_to(S, t["F = 1 repumper"], (1, 0), 3) if line == "D2" else (None,) * 4))
    return out


def peak_block():
    """<n> of the D2 line at 0.5 G over that at 0.06 G in the sweep of the block model, whose settings are optimized as those of the D1 line"""
    n = {r["B_G"]: r["n_10ms"] for r in O.load(RESULTS, "sweep.json")["lines"]["D2"]}
    return n[0.5] / n[0.06]


def page_values(d):
    U = trap.depth_MHz()
    lo, hi = {l: best(d, l, 0, 8) for l in run.LINES}, {"D1": best(d, "D1", 8, 50), "D2": best(d, "D2", 8, 33)}
    top = best(d, "D2", 33, 50)
    peak = 0.5
    sw = {l: {r["B_G"]: r for r in d["sweep"]["lines"][l]} for l in run.LINES}
    tn = {r["B_G"]: r for r in d["tensor"]["rows"]}
    at_peak = {"D1": sw["D1"][peak]["n_10ms"], "D2": tn[peak]["n_10ms"]}
    neg = {l: min(r["n_10ms"] for b, r in sw[l].items() if b < 0) / min(r["n_10ms"] for b, r in sw[l].items() if b > 0) for l in run.LINES}
    c = {(q["optimum"], q["left_out"], q["tones"]): q["n_10ms"] for q in d["couplings"]["rows"]}
    without = lambda level, *tones: [c[(f, level, t)] / c[(f, "every coupling", t)] for f in ("low", "high") for t in tones]
    span = lambda v: "%.2g to %.2g" % (min(v), max(v))
    cyc = max(abs(c[(f, "|2,-2> -> |3',-3>", t)] / c[(f, "every coupling", t)] - 1) for f in ("low", "high") for t in ("frozen", "set again"))
    e = list(d["rf"]["steps_kHz"])
    n = {l: np.array(d["rf"]["n_10ms"][l]) for l in run.LINES}
    k, ks = e.index(0.0), e.index(10.0)
    along = max(abs(n[l][i, len(e) - 1 - i] / n[l][k, k] - 1) for l in run.LINES for i in range(len(e)))
    across = {l: np.mean([n[l][ks, k], n[l][k, ks]]) / n[l][k, k] - 1 for l in run.LINES}
    over = lambda B: 100 * overlap(B)
    opened = [r["repumper"][2] for r in emptying(d) if r["line"] == "D2"]
    v = dict(open_high="%.0f" % (opened[1] / opened[0]), open_top="%.0f" % (opened[2] / opened[0]), gap12="157", gap12_d1="817", gap23="267", alpha2="%+.1f" % KC.ALPHA2_5P32_1064, alpha0=minus("%.1f" % KC.ALPHA0_5P32_1064),
             tensor_split="%.2f" % (U * KC.ALPHA2_5P32_1064 / KC.ALPHA_5S_1064), fields="%d" % len(run.FIELDS_G),
             d1_low=sci(lo["D1"]["n_10ms"], 1), d2_low=sci(lo["D2"]["n_10ms"], 1), d1_high=sci(hi["D1"]["n_10ms"], 1), d2_high=sci(hi["D2"]["n_10ms"], 1),
             d2_top=sci(top["n_10ms"], 1), d2_top_B="%.0f" % top["B_G"],
             d1_ch7=sci(O.load(run.CHAPTER7, "optimum_highfield.json")["n_10ms"], 1), d1_ch7_B="%.0f" % run.starts("D1")["high"][6],
             d1_high_B="%.0f" % hi["D1"]["B_G"], d2_high_B="%.0f" % hi["D2"]["B_G"], peak_B="%g" % peak,
             d1_peak="%.0f" % (at_peak["D1"] / lo["D1"]["n_10ms"]), d2_peak="%.0f" % (at_peak["D2"] / lo["D2"]["n_10ms"]), d2_peak_block="%.1f" % peak_block(),
             neg_d1="%.1f" % neg["D1"], neg_d2="%.1f" % neg["D2"], pop_high_d2="%.0f to %.0f" % tuple(sorted(100 * q["ground"]["1,-1"]["pop"] for q in (hi["D2"], top))),
             pop_low_d2="%.0f" % (100 * lo["D2"]["ground"]["1,-1"]["pop"]), ratio_low="%.1f" % (lo["D2"]["n_10ms"] / lo["D1"]["n_10ms"]),
             ratio_high="%.1f" % (min(hi["D2"]["n_10ms"], top["n_10ms"]) / hi["D1"]["n_10ms"]), aom_d2="%.0f to %.0f" % tuple(sorted(abs(q["settings"]["aom_MHz"]) / 2 for q in (lo["D2"], hi["D2"], top))[::2]),
             aom_d1="%.0f" % (abs(lo["D1"]["settings"]["aom_MHz"]) / 2), R_d2_low="%.2f" % lo["D2"]["settings"]["R"],
             R_d2_high="%.2f" % hi["D2"]["settings"]["R"], R_d2_top="%.2f" % top["settings"]["R"], rep_near="%.1f" % max(abs(r["repumper"][1]) for r in emptying(d) if r["line"] == "D2" and r["B_G"] > 8),
             rep_rate=sci(max(r["repumper"][0] for r in emptying(d) if r["line"] == "D2"), 1), n1m1_d2=sci(lo["D2"]["ground"]["1,-1"]["n"], 1),
             n1m1_d1=sci(lo["D1"]["ground"]["1,-1"]["n"], 1), f3_held=span(without("F' = 3", "frozen")), f3_set="%.1f to %.1f" % (min(without("F' = 3", "set again")), max(without("F' = 3", "set again"))),
             f1_off=span(without("F' = 1", "frozen", "set again")), f0_off="%.0f" % np.ceil(100 * max(1 / v - 1 for v in without("F' = 0", "frozen", "set again"))), cycling="%.0f" % max(1, np.ceil(100 * cyc)),
             rf_along="%.2g" % max(0.01, 100 * along), rf_step="10", rf_across_d1="%.0f" % (100 * across["D1"]), rf_across_d2="%.0f" % (100 * across["D2"]),
             low_B="%.0f" % (1e3 * lo["D2"]["B_G"]), high_B="%.0f" % hi["D2"]["B_G"], overlap_low="%.0f" % over(lo["D2"]["B_G"]),
             overlap_high="%.0f" % np.floor(over(hi["D2"]["B_G"])), t_block="0.2", t_full="5", N_all="46")
    val = {(q["case"], q["line"], q["optimum"]): q["n_10ms"] for q in d["validation"]["rows"]}
    keys = [(l, f) for l in run.LINES for f in ("low", "high")]
    ref = {q: val[("evolution of chapter 7, all levels",) + q] for q in keys}
    worst = lambda case, base: max(abs(val[(case,) + q] / base[q] - 1) for q in keys if (case,) + q in val)
    twelve = {q: val[("quick, 12 levels, 4 nodes",) + q] for q in keys}
    t12 = {q: val.get(("full tensor, 12 levels, 4 nodes",) + q) for q in keys}
    up1 = lambda x: "%.2g" % (np.ceil(1e3 * x) / 10)
    v.update(v_quick=up1(worst("quick, 28 levels", ref)), v_quick16=up1(worst("quick, 16 levels, 4 nodes", ref)),
             v_coherent=up1(worst("coherent model, 12 levels, 4 nodes", twelve)), v_tensor=up1(worst("full tensor, 16 levels, 4 nodes", t12)))
    if "cloud" in d:
        v.update(cloud_values(d))
        v.update(cloud_field_values(d), **emptying_values(d))
        v.update(beyond_values(d))
        for key, q in (("cloud_numerics", d["cloud_numerics"]["tests"]["block model"]), ("cloud_finer", d["cloud_numerics"]["tests"]["whole tensor"])):
            v[key] = "%s ± %.0f" % (minus("%+.0f" % (100 * q["window_difference"] / q["fast"]["n_window"])), 100 * q["window_difference_sem"] / q["fast"]["n_window"])
    at = {(r["optimum"], r["case"], r["tones"]): r["n_10ms"] for r in d["atomic_data"]["rows"]}
    moved = lambda cases, tones: up1(max(abs(at[(f, c, t)] / at[(f, "nominal", t)] - 1) for f in ("low", "high") for c in cases for t in tones))
    v.update(atomic_sd=moved([c for c, _ in run.ATOMIC_DATA if c.startswith("α")], ("frozen", "set again")), atomic_held=moved(["measured ratios"], ["frozen"]),
             atomic_set=moved(["measured ratios"], ["set again"]))
    more = {l: max(r["n_10ms"] / r["search_n_10ms"] - 1 for r in d["sweep"]["lines"][l] if r["B_G"] > 0) for l in run.LINES}
    v.update(levels_d1="%.0f" % np.ceil(100 * more["D1"]), levels_d2="%.0f" % np.ceil(100 * more["D2"]), random_starts="%d" % d["random"]["starts"])
    below = []
    for l in run.LINES:
        for a, b in run.WINDOWS_G[l]:
            least = min(r["search_n_10ms"] for r in d["sweep"]["lines"][l] if a <= r["B_G"] <= b and r["B_G"] > 0)
            below.append(1 - min(r["n_10ms"] for r in d["random"]["searches"] if r["line"] == l and r["window_G"] == [a, b]) / least)
    v.update(mirrored_count="%d" % len(d["mirrored"]["searches"]), mirrored_best=sci(min(r["n_10ms"] for r in d["mirrored"]["searches"]), 1))
    v.update(random_below="%.0f" % max(1, np.ceil(100 * max(below))))
    agree = d["sweep"]["agreement"]
    v.update(agree_d1="%d" % agree["D1"], agree_d2="%d" % agree["D2"])
    return v


def overlap(B_G):
    """the smallest overlap of an eigenstate of 5P3/2 with the full tensor light shift with its counterpart with the diagonal one"""
    U = trap.depth_MHz()
    full, diag = (structure.eigenstates_d2(B_G, U, t)[1] for t in ("full", "diagonal"))
    return float(np.min(np.sum(full * diag, axis=0) ** 2))


def page_content():
    d = load("sweep", "tensor", "minima", "couplings", "rf", "validation", "atomic_data", "random", "mirrored", "cloud", "cloud_numerics", "cloud_field", "emptying", "beyond")
    nav = lambda page: pages.nav_block(HERE, page)
    contents = lambda page: pages.contents_block(os.path.join(HERE, page))
    values = page_values(d)
    content = {"README.md": (dict(nav=nav("README.md"), optima=optima_block(d)), values),
               "APPENDIX.md": (dict(nav=nav("APPENDIX.md"), contents=contents("APPENDIX.md")), values),
               "VALIDATION.md": (dict(nav=nav("VALIDATION.md"), contents=contents("VALIDATION.md")), values)}
    return pages.restrict(HERE, content)                       # each page quotes the values it marks


if __name__ == "__main__":
    data = load("sweep", "tensor", "minima", "rf", "cloud", "couplings", "cloud_field", "cloud_low", "validation", "random", "beyond")
    scheme()
    for draw in (field_figure, emptying_figure, couplings_figure, rf_figure, cloud_figure, sublevels_figure, tolerance_figure, numerics_figure, random_figure, low_figure, beyond_figure):
        draw(data)
    pages.sync_all(HERE, page_content())
