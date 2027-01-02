"""The figures of chapter 24 and the generated parts of its pages, from the files in results/ that run.py writes:

    python plots.py

Fig. 24.1 (images/fig1_parameters.png): <n> of both pairs in the light of one EOM against the error of each parameter, with what common equipment holds.
Fig. 24.2 (images/fig2_resonances.png): <n> against the shifts of the dark and of the narrow resonance that the errors cause.
Fig. 24.3 (images/fig3_apparatus.png): <n> of every configuration over the apparatus that the laboratory may have, with every setting of the light optimized for each of them, and the factor of each property.
Fig. 24.4 (images/fig4_law.png): <n> of Eq. (24.3) against that of the clouds for both pairs in the light of one EOM, and what each source of heat adds.
Fig. 24.5 (images/fig5_drives.png): <n> of both pairs against the drive of the AOM of the returned beam.
Fig. A24.1 (images/figA1_conditions.png): the 32 apparatus, <n> of both pairs in the light of one EOM against each of the seven properties.
Fig. A24.2 (images/figA2_rest.png): the clouds over Eq. (24.3) against four of the properties.
Fig. A24.3 (images/figA3_fields.png): <n> of the clock pair at 25 G over that near 4 G, against the purity and the light in LP02, and Eq. (24.3) against the clouds.
Fig. V24.1 (images/figV1_phases.png): <n> over the phases of the two guided modes, and its mean over a cloud.

The numbers that the pages quote are page_values(), written into their markers by core.pages.sync_all.
"""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads, so that a redraw is byte-identical
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
from functools import lru_cache

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, HERE)
import numpy as np                                                 # noqa: E402
from scipy.interpolate import CubicSpline                          # noqa: E402
from matplotlib.colors import LinearSegmentedColormap, LogNorm      # noqa: E402
from matplotlib.lines import Line2D                                # noqa: E402
from core import aom, bench as BE, clouds, curves, figures, optimize as O, overview, pages, style          # noqa: E402
import run                                                         # noqa: E402

CHAPTER = 24
IMAGES = os.path.join(HERE, "images")
RESULTS = run.RESULTS
CLOCK, STRETCHED = run.CLOUDS                                      # the design to build now and the stretched pair, both in the light of one EOM (chapter 14)
NAMES = {CLOCK: "clock pair, design to build now", STRETCHED: "stretched pair, one EOM"}
LOOK = {CLOCK: dict(color=style.OKABE_ITO["blue"], marker="s", ls="-"), STRETCHED: dict(color=style.OKABE_ITO["vermilion"], marker="o", ls=style.DASHED)}
RISE = 1.25                                                        # the rise of <n> that defines the tolerance
# what common equipment holds: an offset lock, powers behind a fiber with a servo, synthesizers, a current supply of 1e-4 beside the noise of the mains
HELD = {"laser frequency": 1.0, "laser power": 2.0, "first drive, frequency": 1e-3, "first drive, power": 2.0, "second drive, frequency": 1e-3, "second drive, power": 2.0,
        "field along the fiber": 5.0, "returned power": 2.0}


def load(*names):
    return {n: O.load(RESULTS, n + ".json") for n in names if os.path.exists(os.path.join(RESULTS, n + ".json"))}


def curve(q, parameter):
    """the errors of a parameter and the estimate of <n> over its value without errors"""
    r = q["parameters"][parameter]
    return np.array(r["errors"]), np.array(r["estimate"]) / q["estimate"]


def against(q):
    """[(the rise of <n> in a cloud over that of the curve, its standard error)] of every cloud with an error of a parameter"""
    n0 = q["base"]["n_window"]
    return [((1 + r["change"] / n0) / m, r["change_sem"] / n0 / m) for parameter in KEY for r in q["parameters"][parameter]["clouds"] for m in [float(np.interp(r["error"], *curve(q, parameter)))]]


def tolerance(q, parameter, rise=RISE):
    """the two errors, below and above the setting of the design, at which <n> has risen by the factor, on straight lines of ln <n> between the points. None where it does not rise so far"""
    e, n = curve(q, parameter)
    out = []
    for side in (-1, 1):
        k = np.argsort(side * e[side * e >= 0])
        x, y = e[side * e >= 0][k], np.log(n[side * e >= 0][k] / rise)
        above = np.nonzero(y >= 0)[0]
        out.append(float(x[above[0] - 1] - y[above[0] - 1] / (y[above[0]] - y[above[0] - 1]) * (x[above[0]] - x[above[0] - 1])) if len(above) else None)
    return out


def tone_check():
    """the largest difference of a frequency (Hz) and of an amplitude (relative) between the tones of the clock design and those that its parameters give without errors"""
    p, x = clouds.problem(CLOCK), clouds.design(CLOCK)
    s = p.settings(x)
    here = s.tones(p.model_at(s.B_G))[0]
    there = BE.bench(CLOCK, {"laser power": 1e-12}).settings(x).fixed          # an error too small to matter takes the way through the lines of the modulator
    return 1e6 * max(abs(a.f_MHz - b.f_MHz) for a, b in zip(here, there)), max(abs(b.rabi0_MHz / a.rabi0_MHz - 1) for a, b in zip(here, there))


# the figures ---------------------------------------------------------------------------------------------------------------------------------
PANELS = tuple((parameter, run.CLOUDS) for parameter in list(run.MOVES)[:2] + ["returned power"] + list(run.MOVES)[2:]) + tuple(("field along the fiber", (name,)) for name in run.CLOUDS)
UNIT = {"MHz": "MHz", "%": "%", "kHz": "kHz", "mG": "mG"}


def parameters_figure(d):
    fig, axs = style.figure("two", 14.2, nrows=3, ncols=3, sharey=True)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.085, top=0.905, wspace=0.10, hspace=0.62)
    for k, (ax, (parameter, names)) in enumerate(zip(axs.flat, PANELS)):
        wide = 0.0
        for name in LOOK:
            if name in names:
                q, look = d["parameters"]["clouds"][name], LOOK[name]
                e, n = curve(q, parameter)
                ax.plot(e, n, lw=1.3, color=look["color"], ls=look["ls"])
                rows, n0 = q["parameters"][parameter]["clouds"], q["base"]["n_window"]
                ax.errorbar([r["error"] for r in rows], [1 + r["change"] / n0 for r in rows], yerr=[r["change_sem"] / n0 for r in rows], ls="none", ms=4.0, elinewidth=0.8, color=look["color"], marker=look["marker"], zorder=4)
                wide = max(wide, np.abs(e).max())
        ax.axvspan(-HELD[parameter], HELD[parameter], color=style.LIGHT, alpha=0.6, lw=0, zorder=0)
        ax.axhline(1, color=style.LIGHT, lw=style.FRAME_PT, zorder=0)
        ax.set(yscale="log", ylim=(0.7, 12), xlim=(-wide, wide), xlabel="%s (%s)" % (parameter.replace(", ", ",\n"), BE.PARAMETERS[parameter]))
        ax.set_yticks([1, 2, 5, 10], ["1", "2", "5", "10"])
        if wide > 500:
            ax.set_xticks([-1000, 0, 1000])
        style.panel(ax, "abcdefghi"[k], x=-0.02, y=1.06)
    for ax in axs[:, 0]:
        ax.set_ylabel("⟨n⟩ over that\nof the design")
    fig.legend(handles=[Line2D([], [], lw=1.3, ms=4.0, label=NAMES[n], **LOOK[n]) for n in LOOK], loc="upper left", bbox_to_anchor=(0.065, 1.0), ncol=2, frameon=False, fontsize=style.TICK_PT, columnspacing=1.8, handlelength=2.8)
    figures.save(fig, IMAGES, "fig1_parameters", [os.path.join(RESULTS, "parameters.json")])


@lru_cache(maxsize=None)
def _resonances(name, errors):
    p, x = BE.bench(name, dict(errors)), clouds.design(name)
    s = p.settings(x)
    M = p.model_at(s.B_G)
    S, tones = M.S, s.tones(M)[0]
    i, k = (next(i for i, t in enumerate(tones) if t.name == n) for n in ("probe", "control"))
    g1, g2 = clouds.home(name), (2, 1)
    e = (2, g1[1] + 1)
    rabi = [tones[a].rabi0_MHz * abs(S.A[tones[a].q][S.ge[e], S.g[g]]) for a, g in ((i, g1), (k, g2))]
    D = tones[k].f_MHz - S.transition_MHz(g2, e)
    narrow = 5e2 * (np.sqrt(D ** 2 + rabi[0] ** 2 + rabi[1] ** 2) - D)
    shift = {g1: 0.0, g2: 0.0}
    for j, g, a, Om, d in M.couplings(tones):                  # the light shifts of the two ground sublevels by every other coupling
        if g in shift and not (a == e and (j, g) in ((i, g1), (k, g2))):
            shift[g] += abs(Om) ** 2 * d / (S.gamma ** 2 + 2 * abs(Om) ** 2 + 4 * d ** 2)
    dark = 1e3 * (tones[i].f_MHz - tones[k].f_MHz - S.transition_MHz(g1, e) + S.transition_MHz(g2, e) + (shift[g1] - shift[g2]) / (2 * np.pi))
    return dark, narrow


def resonances(name, errors=()):
    """by how much (kHz) errors of the parameters move, on the axis, the two-photon detuning of the probe and the control between the light-shifted sublevels, and the light shift of the narrow
    resonance, Eq. (24.2)"""
    a, b = _resonances(name, tuple(sorted(dict(errors).items()))), _resonances(name, (("laser power", 1e-9),))
    return a[0] - b[0], a[1] - b[1]


def resonances_figure(d):
    fig, axs = style.figure("two", 7.6, ncols=2, sharey=True)
    fig.subplots_adjust(left=0.085, right=0.89, bottom=0.155, top=0.845, wspace=0.08)
    cax = fig.add_axes([0.915, 0.155, 0.018, 0.69])
    cax.set_gid("decoration")
    norm, cmap = LogNorm(1, 6), style.plt.get_cmap("YlOrRd")
    look = {"laser power": dict(marker="o", ls="-"), "laser frequency": dict(marker="s", ls=style.DASHED), "first drive, frequency": dict(marker="D", ls=style.DOTTED)}
    for ax, name, letter in zip(axs, LOOK, "ab"):
        for parameter, kw in look.items():
            e, n = curve(d["parameters"]["clouds"][name], parameter)
            at = np.array([resonances(name, {parameter: v}) if v else (0.0, 0.0) for v in e])
            ax.plot(at[:, 0], at[:, 1], color=style.MUTED, ls=kw["ls"], lw=1.0, zorder=1)
            keep = (np.arange(len(e)) - len(e) // 2) % 3 == 0           # a symbol for every third point of the curve, without the design
            keep[len(e) // 2] = False
            ax.scatter(at[keep, 0], at[keep, 1], c=np.maximum(n[keep], 1.0), cmap=cmap, norm=norm, marker=kw["marker"], s=46, edgecolor=style.INK, lw=0.8, zorder=2)
        ax.scatter([0], [0], c=[1.0], cmap=cmap, norm=norm, marker="*", s=110, edgecolor=style.INK, lw=0.8, zorder=3)
        ax.set(xlim=(-34, 34), ylim=(-75, 75), xlabel="shift of the dark resonance (kHz)", title=NAMES[name])
        style.panel(ax, letter, x=-0.04, y=1.03)
    axs[0].set_ylabel("change of the light shift (kHz)")
    bar = fig.colorbar(style.plt.cm.ScalarMappable(norm, cmap), cax=cax)
    bar.set_ticks([1, 2, 5], labels=["1", "2", "5"])
    bar.ax.minorticks_off()
    bar.set_label("⟨n⟩ over that of the design")
    fig.legend(handles=[Line2D([], [], color=style.MUTED, ls=kw["ls"], lw=1.0, marker=kw["marker"], ms=5, mfc="white", mec=style.INK, label=parameter) for parameter, kw in look.items()],
               loc="upper left", bbox_to_anchor=(0.075, 1.0), ncol=3, frameon=False, fontsize=style.TICK_PT, columnspacing=1.8, handlelength=2.8)
    figures.save(fig, IMAGES, "fig2_resonances", [os.path.join(RESULTS, "parameters.json")])


# the configurations of the stages optimized and single: their key in the numbers of the pages, their label, color, marker and whether an EOM makes the light
SEARCHED = {"87 D2 clock, EOM": ("cn", "⁸⁷Rb, one EOM, clock pair", "blue", "s", True), "87 D2 clock, EOM, 25 G": ("ch", "⁸⁷Rb, one EOM, clock pair at 25 G", "sky_blue", "v", True), "87 D2 stretched, EOM": ("sn", "⁸⁷Rb, one EOM, stretched pair", "vermilion", "o", True),
            "87 D2 clock, AOMs": ("ac", "⁸⁷Rb, two EOMs, clock pair", "blue", "s", False), "87 D2 stretched, AOMs": ("as", "⁸⁷Rb, two EOMs, stretched pair", "vermilion", "o", False),
            "85 D2 stretched, AOMs": ("hs", "⁸⁵Rb, AOMs alone, stretched pair", "vermilion", "D", False)}


def searched_rows(d, name):
    return list(d["optimized"]["clouds"].get(name, {}).values())


PROPERTIES = ("returned light", "light in LP₀₂", "atoms in a site", "impure light")          # of results/law.json


def optimized_figure(d):
    fig, (ax, bx, cx) = style.figure("two", 8.6, ncols=3)
    ax.set_position([0.070, 0.13, 0.315, 0.60])
    bx.set_position([0.505, 0.13, 0.205, 0.60])
    cx.set_position([0.790, 0.13, 0.200, 0.60])
    steps = lambda n: (np.append(min(n), np.sort(n)), np.arange(len(n) + 1) / len(n))
    shown = [q for q in SEARCHED if len(searched_rows(d, q)) == run.OWN_DRAWS]
    for j, name in enumerate(shown):
        _, label, color, marker, eom = SEARCHED[name]
        ink = style.OKABE_ITO[color]
        ax.plot(*steps([r["n_window"] for r in searched_rows(d, name)]), color=ink, lw=2.2 if eom else 1.3, ls="-" if eom else style.DOTTED if marker == "D" else style.DASHED, drawstyle="steps-post", label=label)
        for i, k in enumerate(PROPERTIES):
            q = d["law"]["clouds"][name]["factor"].get(k)
            if q:
                bx.errorbar([q["value"]], [i + 0.13 * (j - 0.5 * (len(shown) - 1))], xerr=[[max(q["value"] - q["low"], 0)], [max(q["high"] - q["value"], 0)]], ls="none", marker=marker, ms=5, color=ink, fillstyle="left" if not eom and marker != "D" else "full", mfc="white" if marker == "D" else ink, markerfacecoloralt="white", elinewidth=0.8)
    ax.set(xscale="log", xlabel="⟨n⟩ from 7 to 10 ms", ylabel="share of the apparatus below", ylim=(0, 1))
    every = [r["n_window"] for q in shown for r in searched_rows(d, q)]
    ax.set_xticks([0.01, 0.02, 0.05, 0.1], ["0.01", "0.02", "0.05", "0.1"])
    ax.set_xlim(min(0.0095, 0.95 * min(every)), 1.1 * max(every))
    fig.legend(*ax.get_legend_handles_labels(), loc="upper left", bbox_to_anchor=(0.075, 1.0), ncol=2, frameon=False, fontsize=style.TICK_PT, columnspacing=1.8, handlelength=2.4)
    figures.row_names(bx, range(len(PROPERTIES)), PROPERTIES)
    bx.axvline(1, color=style.INK, lw=style.FRAME_PT)
    bx.set(xscale="log", ylim=(len(PROPERTIES) - 0.4, -0.6), xlabel="factor of ⟨n⟩ over the range")
    bx.set_xticks([1, 2, 3], ["1", "2", "3"])
    own = searched_rows(d, "87 " + run.UNCHANGED)                  # the clock pair in the light of the ideal conditions, left as it is or with its tones set again, and in the light optimized for each apparatus
    ways = [([r["unchanged"]["n_window"] for r in d["unchanged"]["rows"]], "left as it is", style.MUTED, style.DOTTED), ([r["set_again"]["n_window"] for r in d["unchanged"]["rows"]], "tones set again", style.INK, style.DASHED),
            ([r["n_window"] for r in own], "optimized", style.OKABE_ITO["blue"], "-")]
    if "launches" in d:                                            # the same light averaged over all launches of the two cooling beams
        ways.append(([r["n_window"] for r in d["launches"]["clouds"]["87 " + run.UNCHANGED].values()], "optimized, all launches", style.OKABE_ITO["blue"], style.DASHED))
    for n, label, ink, line in ways:
        cx.plot(*steps(n), color=ink, lw=1.6 if line != "-" else 2.2, ls=line, drawstyle="steps-post", label=label)
    cx.set(xscale="log", xlabel="⟨n⟩ from 7 to 10 ms", ylim=(0, 1), xlim=(0.02, 1.15 * max(max(n) for n, *_ in ways)))
    cx.set_xticks([0.03, 0.1, 0.3, 1], ["0.03", "0.1", "0.3", "1"])
    cx.set_yticks([0, 0.2, 0.4, 0.6, 0.8, 1.0], [""] * 6)
    fig.legend(*cx.get_legend_handles_labels(), loc="upper left", bbox_to_anchor=(0.775, 1.0), ncol=1, frameon=False, fontsize=style.TICK_PT, handlelength=2.0)
    for q in (ax, bx, cx):
        q.xaxis.set_minor_formatter(style.plt.NullFormatter())
    style.panel(ax, "a", x=-0.12, y=1.03)
    style.panel(bx, "b", x=-0.05, y=1.03)
    style.panel(cx, "c", x=-0.05, y=1.03)
    figures.save(fig, IMAGES, "fig3_apparatus", [os.path.join(RESULTS, k + ".json") for k in ("optimized", "law", "unchanged", "launches")])


BAND = 1.2                                                         # around the diagonal of Fig. 24.4a


MUCH_RETURNED = 0.4                                                # the returned light from which the page gives the distance of the clouds from the formula


def law_figure(d):
    """<n> of Eq. (24.3) against that of the clouds, for both pairs in the light of one EOM, and its parts"""
    fig, (ax, bx) = style.figure("two", 8.2, ncols=2)
    ax.set_position([0.085, 0.145, 0.42, 0.66])
    bx.set_position([0.70, 0.145, 0.285, 0.66])
    rows = {n: d["law"]["clouds"]["87 " + n] for n in run.CLOUDS}
    ends = np.array([0.0045, 0.21])
    ax.fill_between(ends, ends / BAND, ends * BAND, color=style.LIGHT, alpha=0.7, lw=0, zorder=0)
    ax.plot(ends, ends, color=style.INK, lw=style.FRAME_PT, zorder=1)
    for name, q in rows.items():
        for kind, more in (("apparatus", dict(marker=LOOK[name]["marker"], ms=4.0)), ("one", dict(marker=LOOK[name]["marker"], ms=4.0, mfc="white"))):
            r = [r for r in q["rows"] if r["kind"] != "apart" and (r["kind"] == "apparatus") == (kind == "apparatus")]
            ax.errorbar([a["n"] for a in r], [a["law"] for a in r], xerr=[a["sem"] for a in r], ls="none", color=LOOK[name]["color"], elinewidth=0.7, zorder=3, **more)
        r = d["fresh"]["clouds"].get("87 " + name, [])                 # the new apparatus, for the pairs that were followed in them
        ax.errorbar([a["n_window"] for a in r], [a["law"] for a in r], xerr=[a["sem_window"] for a in r], ls="none", color=LOOK[name]["color"], elinewidth=0.7, zorder=4, marker="x", ms=5.0, mew=1.4)
    ax.set(xscale="log", yscale="log", xlim=ends, ylim=ends, xlabel="⟨n⟩ of the clouds", ylabel="⟨n⟩ of Eq. (24.3)")
    ticks = [0.005, 0.01, 0.02, 0.05, 0.1, 0.2]
    for axis in (ax.xaxis, ax.yaxis):
        axis.set_ticks(ticks, ["%g" % v for v in ticks])
        axis.set_minor_formatter(style.plt.NullFormatter())
    names = ("ideal conditions, n₀", "1 percent in LP₀₂, n₀₂", "one partner, n$_M$", "light of 20 dB")
    for name, q in rows.items():
        side = 0.19 if name == STRETCHED else -0.19
        for i, (value, error) in enumerate([(q["ideal"], q["errors"][1]), (q["heats"][0], q["errors"][2]), (q["heats"][1], q["errors"][3]), (q["at_20_dB"], q["at_20_dB_error"])]):
            bx.barh([i + side], [1e3 * value], height=0.34, color=LOOK[name]["color"], lw=0, zorder=2)
            bx.errorbar([1e3 * value], [i + side], xerr=[1e3 * error], color=style.INK, lw=0.9, capsize=1.6, zorder=3)
            bx.text(1e3 * (value + error) + 0.5, i + side, "%.1f" % (1e3 * value), ha="left", va="center", fontsize=style.TICK_PT)
    figures.row_names(bx, range(len(names)), names)
    bx.set(xlim=(0, 22), ylim=(len(names) - 0.4, -0.6), xlabel="part of ⟨n⟩ (10⁻³)")
    fig.legend(handles=[Line2D([], [], ls="none", marker=LOOK[n]["marker"], ms=4.5, color=LOOK[n]["color"], label=NAMES[n]) for n in run.CLOUDS]
               + [Line2D([], [], ls="none", color=style.MUTED, label=text, **more) for more, text in ((dict(marker="s", ms=4.5), "the 32 apparatus"), (dict(marker="s", ms=4.5, mfc="white"), "one condition changed"), (dict(marker="x", ms=5.0, mew=1.4), "%d new apparatus" % run.FRESH_SETS))],
               loc="upper left", bbox_to_anchor=(0.075, 1.0), ncol=3, frameon=False, fontsize=style.TICK_PT, columnspacing=1.8, handletextpad=0.4)
    style.panel(ax, "a", x=-0.12, y=1.02)
    style.panel(bx, "b", x=-0.05, y=1.02)
    figures.save(fig, IMAGES, "fig4_law", [os.path.join(RESULTS, k + ".json") for k in ("law", "fresh")])


CONDITIONS = (("R", "returned fraction R", 1.0, (0.08, 0.5), 0.5), ("dB", "extinction ratio (dB)", 1.0, (10, 35), None), ("share", "light in LP₀₂ (%)", 100.0, (0, 3), 0.0), ("partners", "partners in a site", 1.0, (0, 5), 0.0),
              ("T_uK", "temperature across\nthe core (µK)", 1.0, (100, 200), 200.0), ("radius_um", "radius of the mode (µm)", 1.0, (18.2, 19.8), 19.0), ("power_W", "power of each\nlattice beam (W)", 1.0, (0.39, 0.6), 0.5))          # key, label, unit, range drawn, ideal conditions


def conditions_figure(d):
    """the 32 apparatus of the study: <n> of both pairs in the light of one EOM, optimized for each apparatus, against each of the seven properties that are drawn at random"""
    fig, axs = style.figure("two", 9.8, nrows=2, ncols=4, sharey=True)
    fig.subplots_adjust(left=0.080, right=0.985, bottom=0.135, top=0.955, wspace=0.12, hspace=0.52)
    for letter, ax, (key, label, unit, ends, ideal) in zip("abcdefg", axs.flat, CONDITIONS):
        for name in run.CLOUDS:
            rows = list(d["optimized"]["clouds"]["87 " + name].values())
            ax.errorbar([unit * r[key] for r in rows], [r["n_window"] for r in rows], yerr=[r["sem_window"] for r in rows], ls="none", marker=LOOK[name]["marker"], ms=3.4, color=LOOK[name]["color"], elinewidth=0.6, zorder=3)
        if key == "R":
            ax.set_xscale("log")
            ax.set_xticks([0.08, 0.2, 0.5], ["0.08", "0.2", "0.5"])
            ax.xaxis.set_minor_formatter(style.plt.NullFormatter())
        room = 0.05 * (np.log(ends[1] / ends[0]) if key == "R" else ends[1] - ends[0])
        ax.set_xlim(*((ends[0] * np.exp(-room), ends[1] * np.exp(room)) if key == "R" else (ends[0] - room, ends[1] + room)))
        if ideal is not None:
            ax.axvline(ideal, color=style.MUTED, lw=0.9, ls=style.DOTTED, zorder=1)
        ax.set(yscale="log", xlabel=label)
        style.panel(ax, letter, x=-0.02, y=1.03)
    axs[0, 1].set_xticks([10, 20, 30])
    axs[1, 1].set_xticks([18.5, 19, 19.5])
    axs[1, 2].set_xticks([0.4, 0.5, 0.6])
    every = [r["n_window"] for n in run.CLOUDS for r in d["optimized"]["clouds"]["87 " + n].values()]
    for ax in axs[:, 0]:
        ax.set_ylabel("⟨n⟩ from 7 to 10 ms")
        ax.set_ylim(0.85 * min(every), 1.2 * max(every))
        ax.set_yticks([v for v in (0.01, 0.02, 0.05, 0.1, 0.2) if 0.85 * min(every) <= v <= 1.2 * max(every)], ["%g" % v for v in (0.01, 0.02, 0.05, 0.1, 0.2) if 0.85 * min(every) <= v <= 1.2 * max(every)])
        ax.yaxis.set_minor_formatter(style.plt.NullFormatter())
    axs[1, 3].remove()
    fig.legend(handles=[Line2D([], [], ls="none", marker=LOOK[n]["marker"], ms=4.5, color=LOOK[n]["color"], label=NAMES[n].replace(", design to build now", ", one EOM")) for n in run.CLOUDS]
                     + [Line2D([], [], color=style.MUTED, lw=0.9, ls=style.DOTTED, label="ideal conditions")], loc="center left", bbox_to_anchor=(0.775, 0.32), frameon=False, fontsize=style.TICK_PT, handlelength=1.6, labelspacing=0.8)
    figures.save(fig, IMAGES, "figA1_conditions", [os.path.join(RESULTS, "optimized.json")])


def rest_figure(d):
    """the clouds of every apparatus over Eq. (24.3) against each of the four properties"""
    fig, axs = style.figure("two", 6.6, ncols=4, sharey=True)
    fig.subplots_adjust(left=0.075, right=0.99, bottom=0.19, top=0.83, wspace=0.10)
    places = (("R", "returned light R", 1.0), ("dB", "extinction ratio (dB)", 1.0), ("share", "light in LP₀₂ (%)", 100.0), ("partners", "partners in a site", 1.0))
    for letter, ax, (key, label, unit) in zip("abcd", axs, places):
        ax.axhspan(1 / BAND, BAND, color=style.LIGHT, alpha=0.7, lw=0, zorder=0)
        ax.axhline(1, color=style.INK, lw=style.FRAME_PT, zorder=1)
        for name in run.CLOUDS:
            look, known, new = LOOK[name], list(d["optimized"]["clouds"]["87 " + name].values()), d["fresh"]["clouds"].get("87 " + name, [])
            c = d["law"]["clouds"]["87 " + name]
            law = run.heat_law([c["exponent"], c["ideal"]] + c["heats"], *run.columns(known))
            ax.errorbar([unit * r[key] for r in known], [r["n_window"] / n for r, n in zip(known, law)], yerr=[r["sem_window"] / n for r, n in zip(known, law)], ls="none", marker=look["marker"], ms=3.4, color=look["color"], elinewidth=0.6, zorder=3)
            ax.errorbar([unit * r[key] for r in new], [r["n_window"] / r["law"] for r in new], yerr=[r["sem_window"] / r["law"] for r in new], ls="none", marker="x", ms=4.6, mew=1.3, color=look["color"], elinewidth=0.6, zorder=4)
        ax.set(yscale="log", ylim=(0.5, 2.3), xlabel=label)
        ax.set_yticks([0.5, 1, 2], ["0.5", "1", "2"])
        ax.yaxis.set_minor_formatter(style.plt.NullFormatter())
        style.panel(ax, letter, x=-0.02, y=1.03)
    axs[0].set_ylabel("⟨n⟩ of the clouds\nover Eq. (24.3)")
    fig.legend(handles=[Line2D([], [], ls="none", marker=LOOK[n]["marker"], ms=4.5, color=LOOK[n]["color"], label=NAMES[n]) for n in run.CLOUDS]
               + [Line2D([], [], ls="none", color=style.MUTED, marker="x", ms=5.0, mew=1.4, label="%d new apparatus" % run.FRESH_SETS)], loc="upper left", bbox_to_anchor=(0.065, 1.0), ncol=3, frameon=False, fontsize=style.TICK_PT, columnspacing=1.8, handletextpad=0.4)
    figures.save(fig, IMAGES, "figA2_rest", [os.path.join(RESULTS, k + ".json") for k in ("optimized", "law", "fresh")])


FIELD_LOOK = {0.5: dict(ls=style.DASHED, lw=1.3), 0.25: dict(ls="-", lw=2.0), 0.1: dict(ls=style.DOTTED, lw=1.5)}          # of Fig. A24.3a, by the returned fraction
MOST_RATIO, MOST_SHARE = 2.0, 3.2                                   # the ends of its color scale, as a ratio, and of its axis in percent


def fields_figure(d):
    """<n> of the clock pair at 25 G over that near 4 G: Eq. (24.3) for a quarter of the light returned against the purity and the light in LP02, with the lines of equal <n> for three returned fractions, and against the clouds"""
    q, blue, red = d["fields"], style.OKABE_ITO["blue"], style.OKABE_ITO["vermilion"]
    fig, (ax, bx) = style.figure("two", 7.8, ncols=2)
    ax.set_position([0.070, 0.155, 0.405, 0.735])
    bar = fig.add_axes([0.485, 0.155, 0.014, 0.735])
    bar.set_gid("decoration")
    bx.set_position([0.660, 0.155, 0.325, 0.735])
    norm, cmap = LogNorm(1 / MOST_RATIO, MOST_RATIO), LinearSegmentedColormap.from_list("fields", ["#6FA8D6", "#FFFFFF", "#EFA27A"])
    dB, share = np.meshgrid(np.linspace(10, 35, 101), np.linspace(0, MOST_SHARE, 97))
    n = [run.heat_law(q["numbers"][k], np.full(dB.size, np.log(0.5 / 0.25)), np.column_stack([share.ravel(), np.full(dB.size, q["partners"]), 100 * 10 ** (-dB.ravel() / 10)])).reshape(dB.shape)
         + (0.5 / 0.25) ** q["numbers"][k][0] * np.interp(dB, q["dB"], q["hot"][k]) for k in (run.NEAR, run.HIGH)]          # with the part of the hottest atoms
    ax.pcolormesh(dB, share, n[1] / n[0], norm=norm, cmap=cmap, shading="gouraud", rasterized=True)
    line = q["lines"]["0.25"]
    ax.fill_between(q["dB"], line["low"], line["high"], color=style.INK, alpha=0.18, lw=0, zorder=2)
    for R, look in FIELD_LOOK.items():
        ax.plot(q["dB"], q["lines"]["%g" % R]["share"], color=style.INK, zorder=3, label="R = %g" % R, **look)
    ax.text(10.4, 0.07, "lower ⟨n⟩\nat 25 G", color=blue, ha="left", va="bottom", fontsize=style.LABEL_PT, fontweight="bold")
    ax.text(34.0, 2.95, "lower ⟨n⟩\nnear 4 G", color=red, ha="right", va="top", fontsize=style.LABEL_PT, fontweight="bold")
    ax.set(xlim=(10, 35), ylim=(0, MOST_SHARE), xlabel="extinction ratio (dB)", ylabel="light in LP₀₂ (%)", xticks=(10, 15, 20, 25, 30, 35), yticks=(0, 1, 2, 3))
    fig.legend(*ax.get_legend_handles_labels(), loc="upper left", bbox_to_anchor=(0.065, 1.0), ncol=3, frameon=False, fontsize=style.TICK_PT, columnspacing=1.8, handlelength=2.4)
    scale = fig.colorbar(style.plt.cm.ScalarMappable(norm, cmap), cax=bar)
    scale.set_ticks([0.5, 0.7, 1, 1.4, 2], labels=["0.5", "0.7", "1", "1.4", "2"])
    scale.ax.minorticks_off()
    scale.set_label("⟨n⟩ at 25 G over ⟨n⟩ near 4 G")
    ends = (0.45, 2.4)
    bx.fill_between([ends[0], 1], 1, ends[1], color=style.LIGHT, alpha=0.7, lw=0, zorder=0)
    bx.fill_between([1, ends[1]], ends[0], 1, color=style.LIGHT, alpha=0.7, lw=0, zorder=0)
    bx.plot(ends, ends, color=style.INK, lw=style.FRAME_PT, zorder=1)
    for lower, ink, marker in ((True, blue, "o"), (False, red, "s")):
        r = [r for r in q["rows"] if (r["ratio"] < 1) == lower]
        bx.errorbar([a["ratio"] for a in r], [a["told"] for a in r], xerr=[a["sem"] for a in r], ls="none", marker=marker, ms=4.0, color=ink, elinewidth=0.7, zorder=3)
    bx.set(xscale="log", yscale="log", xlim=ends, ylim=ends, xlabel="ratio of the clouds", ylabel="ratio of Eq. (24.3)")
    for axis in (bx.xaxis, bx.yaxis):
        axis.set_ticks([0.5, 0.7, 1, 1.4, 2], ["0.5", "0.7", "1", "1.4", "2"])
        axis.set_minor_formatter(style.plt.NullFormatter())
    style.panel(ax, "a", x=-0.12, y=1.02)
    style.panel(bx, "b", x=-0.16, y=1.02)
    figures.save(fig, IMAGES, "figA3_fields", [os.path.join(RESULTS, "fields.json")])


def phases_figure(d):
    """<n> over the phases of the two guided modes in the lattice and in the cooling light for one apparatus, with the places of a cloud along the fiber, and the means over a cloud for the launches of the two colors"""
    fig, axs = style.figure("two", 6.4, ncols=2, gridspec_kw=dict(width_ratios=(1.0, 1.25)))
    fig.subplots_adjust(left=0.075, right=0.985, bottom=0.165, top=0.86, wspace=0.52)
    clouds_, ax = d["phases"]["clouds"], axs[0]
    q = max(clouds_["87 " + CLOCK], key=lambda r: r["share"])
    turn = np.linspace(0, 2 * np.pi, 181)
    n = np.exp(run.phase_series(np.log(q["n"]))(*np.meshgrid(turn, turn)))                                          # rows: the cooling light
    levels = np.geomspace(n.min(), n.max(), 25)
    filled = ax.contourf(turn / np.pi, turn / np.pi, n, levels=levels, norm=LogNorm(n.min(), n.max()), cmap="viridis_r")
    filled.set_edgecolor("face")
    z = np.linspace(-1.5, 1.5, 601) * d["phases"]["cloud_mm"]                                                         # the middle 87 percent of the atoms, from one launch
    a, b = (np.mod(at + 2 * z / length, 2) for at, length in zip((1.0, 0.6), run.BEATS_MM))
    for part in np.split(np.arange(len(z)), np.flatnonzero((np.abs(np.diff(a)) > 1) | (np.abs(np.diff(b)) > 1)) + 1):
        ax.plot(a[part], b[part], color="white", lw=2.6, zorder=3, solid_capstyle="butt")
        ax.plot(a[part], b[part], color=style.INK, lw=1.2, zorder=4, solid_capstyle="butt")
    ax.set(xlabel="phase in the lattice (π)", ylabel="phase in the cooling light (π)", xticks=(0, 1, 2), yticks=(0, 1, 2), xlim=(0, 2), ylim=(0, 2), aspect="equal")
    bar = fig.colorbar(filled, ax=ax, fraction=0.05, pad=0.04)
    ticks = [v for v in (0.02, 0.03, 0.05, 0.1, 0.2, 0.3, 0.5) if n.min() <= v <= n.max()]
    bar.set_ticks(ticks, labels=["%g" % v for v in ticks])
    bar.ax.minorticks_off()
    bar.set_label("⟨n⟩")
    rows = axs[1].get_subplotspec().subgridspec(2, 1, hspace=0.22)          # one row for each pair, over the same shares
    axs[1].remove()
    upper = fig.add_subplot(rows[0])
    lower = fig.add_subplot(rows[1], sharex=upper, sharey=upper)
    for ax, name in zip((upper, lower), run.CLOUDS):
        ax.axhline(1, color=style.INK, lw=style.FRAME_PT, zorder=1)
        for r in clouds_.get("87 " + name, []):
            x = 100 * r["share"]
            ax.plot([x, x], [r["least"], r["most"]], color=LOOK[name]["color"], lw=0.8, zorder=2)
            ax.plot([x, x], [r["low"], r["high"]], color=LOOK[name]["color"], lw=3.0, solid_capstyle="butt", zorder=3)
        ax.text(0.02, 0.95, NAMES[name].replace(", design to build now", ", one EOM"), transform=ax.transAxes, ha="left", va="top", fontsize=style.TICK_PT, color=style.INK)
    upper.set(xlim=(0.9, 3.1), xticks=(1, 1.5, 2, 2.5, 3), yticks=(0.9, 1.0, 1.1, 1.2))
    upper.tick_params(labelbottom=False)
    lower.set_xlabel("light in LP₀₂ (%)")
    for ax in (upper, lower):
        ax.set_ylabel("relative ⟨n⟩")
    for letter, ax in (("a", axs[0]), ("b", upper), ("c", lower)):
        style.panel(ax, letter, x=-0.16 if letter == "a" else -0.13, y=1.06 if letter == "a" else 1.02)
    figures.save(fig, IMAGES, "figV1_phases", [os.path.join(RESULTS, "phases.json")])


PAIR_LOOK = {"clock": dict(color=style.OKABE_ITO["blue"], marker="s", ls="-"), "stretched": dict(color=style.OKABE_ITO["vermilion"], marker="o", ls=style.DASHED)}


RANGES_SHOWN = ("80", "110", "200")                                  # of core.aom.CLASSES: the drives of common AOMs by their center frequencies


def drives_figure(d):
    """<n> of both pairs in light of 20 dB against the drive of the AOM of the returned beam, with every other setting optimized for it, and the ranges of the drive of common AOMs"""
    fig, ax = style.figure("two", 6.4)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.17, top=0.965)
    ax.set_yscale("log")
    for center in RANGES_SHOWN:
        low, high = aom.CLASSES[center]
        ax.axvspan(low, high, color=style.OKABE_ITO["blue"] if center == "110" else style.MUTED, alpha=0.13 if center == "110" else 0.10, lw=0, zorder=0)
        ax.text({"80": 72.5, "200": low + 14}.get(center, 0.5 * (low + high)), 0.97, "AOM for\n%s MHz" % center, transform=ax.get_xaxis_transform(), ha="center", va="top", fontsize=style.TICK_PT, color=style.INK if center == "110" else style.MUTED)
    for pair, look in PAIR_LOOK.items():
        rows = sorted((r for r in d["drives"]["rows"] if r["pair"] == pair), key=lambda r: r["drive_MHz"])
        ax.plot(*curves.through([r["drive_MHz"] for r in rows], [r["finer"] for r in rows], ylog=True), color=look["color"], ls=look["ls"], lw=1.4)
        found = [next(r for r in O.load(os.path.join(os.path.dirname(HERE), "14_polarization", "results"), "equal.json")["rows"] if r["name"] == "D2 %s, EOM" % pair and r["extinction_dB"] == 20.0)]
        if pair == "stretched":
            found.append(next(r for r in d["now"]["rows"] if r["extinction_dB"] == 20.0))
        for r in found:                                            # the clouds, at the best drive of the pair and at the best one in the range of the AOM for 110 MHz
            ax.errorbar([-0.5 * r["y"][4]], [r["n_window"]], yerr=[r["sem_window"]], ls="none", ms=4.8, elinewidth=0.8, color=look["color"], marker=look["marker"], zorder=4)
        ax.plot([], [], ms=4.4, lw=1.4, label=pair + " pair", **look)
    ax.set(xlim=(60, 225), xlabel="drive of the AOM (MHz)", ylabel="⟨n⟩ from 7 to 10 ms, 20 dB")
    ax.legend(loc="center right", bbox_to_anchor=(0.985, 0.31), frameon=False, fontsize=style.TICK_PT)
    figures.save(fig, IMAGES, "fig5_drives", [os.path.join(RESULTS, "drives.json"), os.path.join(RESULTS, "now.json")])


FIGURES = {"fig5_drives": (drives_figure, ("drives", "now")), "fig3_apparatus": (optimized_figure, ("optimized", "law", "unchanged")), "fig4_law": (law_figure, ("law", "fresh")), "figA1_conditions": (conditions_figure, ("optimized",)), "figA2_rest": (rest_figure, ("optimized", "law", "fresh")), "figA3_fields": (fields_figure, ("fields",)), "figV1_phases": (phases_figure, ("phases",)), "fig1_parameters": (parameters_figure, ("parameters",)), "fig2_resonances": (resonances_figure, ("parameters",))}


# the numbers of the pages ---------------------------------------------------------------------------------------------------------------------
TAG = {CLOCK: "tone", STRETCHED: "stretched"}
KEY = {"laser frequency": "nu", "laser power": "P", "first drive, frequency": "f1", "first drive, power": "P1", "second drive, frequency": "f2", "second drive, power": "P2", "field along the fiber": "B", "returned power": "back"}
two = pages.plain


AOM_KEYS = ("eq_aom", "eq_d2_clock_eom_pure", "eq_d2_stretched_eom_pure", "eq_d2_stretched_eom_20", "eq_d2_stretched_eom_10", "fair_aom_from", "fair_aom_to")          # of the section on the AOM of the returned beam


def median_error(n, count=2000):
    """the relative statistical error of the median of the draws n, from resampled draws"""
    pick = np.random.default_rng(24).integers(0, len(n), (count, len(n)))
    return float(np.std(np.median(np.array(n)[pick], axis=1)) / np.median(n))


def median_errors(d):
    """of the medians of every configuration in the 32 apparatus, in percent: the error from the choice of the apparatus, that from the atoms of the clouds, and how far above it a second route lies, the estimates of the search, which
    have no statistical error, times the mean ratio of clouds and estimates"""
    out, rng = [], np.random.default_rng(24)
    for name in SEARCHED:
        rows = searched_rows(d, name)
        if len(rows) == run.OWN_DRAWS:
            n, sem, estimate = (np.array([r[k] for r in rows]) for k in ("n_window", "sem_window", "estimate"))
            m = np.median(n)
            out.append((100 * np.std(np.median(n[rng.integers(0, len(n), (8000, len(n)))], axis=1)) / m, 100 * np.std(np.median(n + sem * rng.standard_normal((8000, len(n))), axis=1)) / m,
                        100 * (n.sum() / estimate.sum() * np.median(estimate) / m - 1)))
    return np.array(out).T


def page_values(d):
    """the numbers that the pages quote: the tolerance of each parameter, <n> at the start and at the end of the tuning, and the median and the range of <n> over the apparatus"""
    v = {}
    v["same_dB"] = "%.0f" % pages.same_purity_dB(os.path.dirname(os.path.dirname(HERE)))
    v.update(pages.returned_content(os.path.dirname(os.path.dirname(HERE))))
    v.update(rise="%.0f" % (100 * (RISE - 1)), count="{:,}".format(run.COUNT), curve_points="%d" % run.POINTS, draws="%d" % run.OWN_DRAWS, atoms="%d" % run.ATOMS)
    for name, tag in TAG.items():
        q = d["parameters"]["clouds"][name]
        for parameter, key in KEY.items():
            for side, value in zip(("low", "high"), tolerance(q, parameter)):
                v["%s_%s_%s" % (key, side, tag)] = pages.signed(value, 0 if abs(value) >= 9.5 else 1) if value is not None else "none"
        v["base_" + tag] = two(q["base"]["n_window"])
        v["curve_mean_" + tag] = "%.2f" % np.mean([a for a, _ in against(q)])          # the clouds over the curves
        for parameter, unit in (("laser frequency", 1.0), ("laser power", 1.0), ("first drive, frequency", 1.0), ("field along the fiber", 1.0), ("returned power", 1.0)):          # what one unit of a parameter moves
            a, b = resonances(name, {parameter: unit})
            v["dark_%s_%s" % (KEY[parameter], tag)], v["narrow_%s_%s" % (KEY[parameter], tag)] = pages.signed(a, 1), pages.signed(b, 1)
        v.update({"back_%s_%s" % (side, tag): "%.0f" % abs(value) if value is not None else "none" for side, value in zip(("less", "more"), tolerance(q, "returned power"))})          # percent less and more of the returned power for the same rise
        e, n = curve(q, "laser frequency")
        fine = np.linspace(e[0], e[-1], 2001)
        y = CubicSpline(e, np.log(n))(fine)                            # the lowest point of the curve
        v["best_nu_" + tag], v["better_" + tag] = pages.signed(fine[int(np.argmin(y))], 1), "%.0f" % (100 * (1 - np.exp(y.min())))
        nu, P = resonances(name, {"laser frequency": 1.0}), resonances(name, {"laser power": 1.0})
        v["by_P_" + tag], v["by_f1_" + tag] = pages.signed(-nu[1] / P[1], 1), pages.signed(-(nu[0] - nu[1] / P[1] * P[0]), 1)          # the power and the first drive that undo 1 MHz of the laser
    for name, q in d["law"]["clouds"].items() if "law" in d else ():          # Eq. (24.3): the ideal value and the part of each source of heat in units of 1e-3, the exponent of the returned light and the errors of the fit
        key, digits = SEARCHED[name][0], lambda value, error: "%.*f" % (1 if value < 0.0995 else 0, 1e3 * value)
        v.update({"law_%s_%s" % (k, key): digits(value, error) for k, value, error in zip(("n0", "a", "b", "c"), [q["ideal"]] + q["heats"], q["errors"][1:])})
        v.update({"law_%s_err_%s" % (k, key): "%.1f" % (1e3 * error) for k, error in zip(("n0", "a", "b", "c"), q["errors"][1:])})
        v.update({"law_exponent_" + key: "%.2f" % q["exponent"], "law_exponent_err_" + key: "%.2f" % q["errors"][0], "law_sets_" + key: "%.0f" % (100 * q["rms_sets"]), "law_single_" + key: "%.0f" % (100 * q["rms_single"]),
                  "law_left_" + key: "%.0f" % (100 * q["left_out"]), "law_told_" + key: "%.0f" % (100 * q["predicted"]), "law_joint_" + key: "%.1f" % (100 * q["interactions"]["value"]), "law_rest_" + key: "%.0f" % (100 * q["rest"]), "law_median_" + key: two(q["median"]), "law_better_" + key: two(q["median_better"]), "law_worst_" + key: "%.1f" % q["worst"]})
        n0, (a, b, c) = q["ideal"], q["heats"]
        v.update({"law_ab_" + key: "%.1f" % (a / b), "law_dB_" + key: "%.0f" % (-10 * np.log10(0.01 * ((n0 + a) ** 2 - n0 ** 2) / c ** 2)), "law_apart_" + key: "%.0f" % (100 * q["rms_apart"]), "law_count_" + key: pages.number_word(q["apart"])})
    if "fields" in d:                                              # the light in LP02 at which both fields give the same <n>, by Eq. (24.6) and by the ratio of the clouds alone, and in how many apparatus the formula names the better field
        q, digit = d["fields"], lambda x: "%.1f" % x
        v.update({"same_%d" % dB: digit(np.interp(dB, q["dB"], q["lines"]["0.25"]["share"])) for dB in (10, 15, 20)}, **{"same_%s_20" % word: digit(np.interp(20, q["dB"], q["lines"][R]["share"])) for word, R in (("half", "0.5"), ("tenth", "0.1"))})
        v.update({"cut_%d" % dB: digit(np.interp(dB, q["dB"], q["without"]["share"])) for dB in (10, 15, 20)}, **{"hot_part_" + tag: "%.1f" % (1e3 * np.mean(q["hot"][k])) for tag, k in (("cn", run.NEAR),)},
                 **{"hot_part_ch_%d" % dB: "%.1f" % (1e3 * np.interp(dB, q["dB"], q["hot"][run.HIGH])) for dB in (10, 20)})
        v.update({"direct_%.0f" % dB: digit(x) for dB, x in zip(q["direct"]["dB"], q["direct"]["share"])}, **{"direct_from_%.0f" % dB: digit(x) for dB, x in zip(q["direct"]["dB"], q["direct"]["low"])}, **{"direct_to_%.0f" % dB: digit(x) for dB, x in zip(q["direct"]["dB"], q["direct"]["high"])})
        v.update(same_right="%d" % q["right"], same_clear="%d" % q["clear"], same_clear_right="%d" % q["clear_right"], same_rms="%.0f" % (100 * q["rms"]), same_noise="%.0f" % (100 * q["noise"]))
    if "law" in d:                                                 # the share of the variance that the formula predicts where <n> is shuffled among the cases, from the least to the largest (percent)
        chance = [100 * a for q in d["law"]["clouds"].values() for a in q["shuffled"]]
        v.update(law_chance_low=pages.signed(min(chance), 0), law_chance_high=pages.signed(max(chance), 0))
    if "fresh" in d:                                               # the apparatus that had no part in the choice of the form of Eq. (24.3) or in its fit: the distance of their clouds from the formula, its largest factor, the error of the clouds and the part of the variance (percent)
        moved = []
        for name, rows in d["fresh"]["clouds"].items():
            key, off, q, c = SEARCHED[name][0], np.log([r["law"] / r["n_window"] for r in rows]), d["fresh"]["together"][name], d["law"]["clouds"][name]
            v.update({"fresh_rms_" + key: "%.0f" % (100 * np.sqrt(np.mean(off ** 2))), "fresh_worst_" + key: "%.1f" % np.exp(np.abs(off).max()), "fresh_sem_" + key: "%.0f" % (100 * np.sqrt(np.mean([(r["sem_window"] / r["n_window"]) ** 2 for r in rows]))),
                      "fresh_told_" + key: "%.0f" % (100 * (1 - np.mean(off ** 2) / np.var(np.log([r["n_window"] for r in rows])))), "fresh_left_" + key: "%.0f" % (100 * q["left_out"]), "fresh_part_" + key: "%.0f" % (100 * q["predicted"]),
                      "fresh_near_" + key: "%d" % np.sum(np.abs(off) < np.log(BAND))})
            ends = ["%.0f" % (100 * f(q["other_forms"].values())) for f in (min, max)]
            v["fresh_forms_" + key] = " to ".join(ends if ends[0] != ends[1] else ends[:1])
            high = [r for r in rows + list(d["optimized"]["clouds"][name].values()) if r["R"] > MUCH_RETURNED]
            high = np.array([np.log(r["n_window"] / run.heat_law([c["exponent"], c["ideal"]] + c["heats"], *run.columns([r]))[0]) for r in high])          # where much of the light returns: how far the clouds lie above the formula (percent)
            v.update({"much_returned": "%.0f" % (100 * MUCH_RETURNED), "much_above_" + key: "%.0f" % (100 * (np.exp(high.mean()) - 1)), "much_error_" + key: "%.0f" % (100 * np.exp(high.mean()) * high.std(ddof=1) / len(high) ** 0.5)})
            moved.append(np.max(np.abs(np.array(q["numbers"]) - np.array([c["exponent"], c["ideal"]] + c["heats"])) / np.array(c["errors"])))
        v.update(fresh_sets="%d" % run.FRESH_SETS, fresh_all="%d" % (run.OWN_DRAWS + run.FRESH_SETS), fresh_moved="%.1f" % max(moved), law_near=pages.formula_error(os.path.dirname(os.path.dirname(HERE))))
    if "87 D2 stretched, EOM" in d.get("optimized", {}).get("clouds", {}):          # the second minimum of the stretched pair in the light of one EOM, in a weaker field: its range (G), and in how many apparatus it is the lower one
        low = [r for r in d["optimized"]["clouds"]["87 D2 stretched, EOM"].values() if r["y"][7] < 10]          # there the weak line of the EOM lies below its transition, at 50 G about 40 MHz above it
        v.update(low_count="%d" % len(low), low_weak="%d" % sum(r["R"] < 0.25 for r in low), low_from="%.0f" % min(abs(r["y"][5]) for r in low), low_to="%.0f" % max(abs(r["y"][5]) for r in low))
    if "unchanged" in d:                                           # the design to build now in the light of the ideal conditions, left as it is and with its tones set again: the median over the apparatus and the 68 percent range
        for word, key in (("unchanged", "left"), ("set_again", "again")):
            n = np.array([r[word]["n_window"] for r in d["unchanged"]["rows"]])
            v.update({"%s_%s" % (key, end): pages.plain(float(np.quantile(n, q))) for end, q in (("median", 0.5), ("from", 0.16), ("to", 0.84))})
        v.update(left_atoms="%d" % d["unchanged"]["atoms"])
        less = np.array([100 * (r["R"] / 0.5 - 1) for r in run.draws()])          # percent of the returned power of the design
        dark = float(np.sqrt(np.mean([resonances(CLOCK, {"returned power": e})[0] ** 2 for e in less])))
        v.update(left_dark="%.0f" % dark, left_times="%.0f" % (2 * dark / np.sum(np.abs(tolerance(d["parameters"]["clouds"][CLOCK], "first drive, frequency")))))          # kHz rms, by which the returned light alone moves the dark resonance of the clock pair over the apparatus
    if "optimized" in d:                                           # the errors of the medians below, from the least to the largest one of the configurations
        for key, e in zip(("choice", "atoms", "second"), median_errors(d)):
            v.update({"opt_%s_low" % key: "%.0f" % np.abs(e).min(), "opt_%s_high" % key: "%.0f" % np.abs(e).max(), "opt_%s_mean" % key: "%.0f" % e.mean()})
        for name, q in d["optimized"].get("last_pass", {}).items():          # by how many percent the last pass of the search lowers <n>, and the error
            v.update({"pass_" + SEARCHED[name][0]: "%.0f" % (100 * (1 - q["factor"])), "pass_error_" + SEARCHED[name][0]: "%.0f" % max(1, 100 * q["sem"])})
    if "launches" in d:                                            # the clock pair with one EOM averaged over all launches of the two cooling beams
        n = np.array([r["n_window"] for r in d["launches"]["clouds"]["87 D2 clock, EOM"].values()])
        v.update(launch_median=two(np.median(n)), launch_from=two(np.quantile(n, 0.16)), launch_to=two(np.quantile(n, 0.84)))
        each, rng = np.array([r["each"] for r in d["launches"]["clouds"]["87 D2 clock, EOM"].values()]), np.random.default_rng(3)          # the errors of the median in percent: clouds drawn again in every apparatus, and apparatus drawn again
        again = [np.median(each[np.arange(len(each))[:, None], rng.integers(0, each.shape[1], each.shape)].mean(axis=1)) for _ in range(4000)]
        v.update(launch_atoms="%.0f" % (100 * np.std(again) / np.median(n)), launch_sets="%.0f" % (100 * np.std(np.median(n[rng.integers(0, len(n), (4000, len(n)))], axis=1)) / np.median(n)))
    if "optimized" in d:                                           # the light searched again for each apparatus: opt_median_KEY, the 68 percent range, the atoms in n = 0, and factor and share of each property
        for name, (key, *_) in SEARCHED.items():
            rows = searched_rows(d, name)
            if len(rows) == run.OWN_DRAWS:
                n = np.array([r["n_window"] for r in rows])
                v.update({"opt_median_" + key: two(np.median(n)), "opt_from_" + key: two(np.quantile(n, 0.16)), "opt_to_" + key: two(np.quantile(n, 0.84)), "opt_ground_" + key: "%.0f" % (100 * np.median([r["P0"] for r in rows])),
                          "opt_lost_" + key: "%.0f" % (100 * np.median([r["lost_10ms"] for r in rows]))})
                if name in d.get("shielded", {}).get("clouds", {}):          # in a field that repeats
                    gain, error = overview.shield_gain(os.path.dirname(os.path.dirname(HERE)))[name]
                    v.update({"opt_gain_" + key: "%.0f" % (100 * gain), "opt_gain_%s_error" % key: "%.0f" % max(1, 100 * error)})
                part = d["law"]["clouds"][name]["share"]
                v["opt_part_error_" + key] = "%.0f" % (100 * max(q["sem"] for q in part.values()))
                v.update({"opt_part_%d_%s" % (i, key): "%.0f" % (100 * part[k]["value"]) for i, k in enumerate(PROPERTIES) if k in part})
        finer = [abs(np.exp(np.mean(np.log([r["finer"] / r["estimate"] for r in searched_rows(d, n) if r.get("finer")]))) - 1) for n in SEARCHED if any(r.get("finer") for r in searched_rows(d, n))]          # the mean change of the estimate with the pairs of phases of the clouds and twice the distances from the axis
        v.update(finer_most="%.0f" % (100 * max(finer)) if finer else "0")
        turned = O.load(os.path.join(os.path.dirname(HERE), "14_polarization", "results"), "transitions.json").get("turned")
        if turned:                                                 # the median of the clock pair if the sets of low purity with ellipses far from the same direction had an <n> lower by the factor of the clouds of chapter 14 for crossed ones
            between = lambda a: abs((a[0] - a[1] + 90.0) % 180.0 - 90.0)
            rows = d["optimized"]["clouds"]["87 D2 clock, EOM"].values()
            apart = [r["dB"] < 15.0 and between(r["angles"]) > 15.0 for r in rows]
            n, less = np.array([r["n_window"] for r in rows]), turned[0]["n_window"] / turned[-1]["n_window"]
            v.update(apart_sets="%d" % sum(apart), apart_factor="%.1f" % less, apart_median="%.0f" % max(1, 100 * (1 - np.median(np.where(apart, n / less, n)) / np.median(n))))
        near, high = (d["optimized"]["clouds"].get(n, {}) for n in ("87 D2 clock, EOM", "87 D2 clock, EOM, 25 G"))
        if high:                                                   # in how many apparatus the clock pair ends lower in the field of 25 G, and the median of the ratio
            ratio = [near[k]["n_window"] / r["n_window"] for k, r in high.items()]
            v.update(high_lower="%d" % sum(q > 1 for q in ratio), high_ratio="%.1f" % np.median(ratio))
            for word, kept in (("impure", lambda dB: dB < 15.0), ("pure", lambda dB: dB > 22.0)):          # the same among the apparatus with impure and with nearly pure light
                q = [near[k]["n_window"] / r["n_window"] for k, r in high.items() if kept(r["dB"])]
                v.update({"high_%s" % word: "%d" % len(q), "high_%s_lower" % word: "%d" % sum(x > 1 for x in q), "high_%s_ratio" % word: "%.1f" % np.median(q)})
            for word, kept in (("all", lambda share: True), ("little", lambda share: share < 0.01), ("much", lambda share: share > 0.02)):          # <n> at 25 G over that near 4 G, set by set in the geometric mean, over the shares of the light in LP02
                q = np.log([r["n_window"] / near[k]["n_window"] for k, r in high.items() if kept(r["share"])])
                v.update({"high_by_" + word: "%.2f" % np.exp(q.mean()), "high_by_%s_error" % word: "%.2f" % (np.exp(q.mean()) * q.std(ddof=1) / len(q) ** 0.5)})
            alone = {n: O.load(run.RESULTS, "single.json")["clouds"][n]["LP02 3 percent"]["n_window"] for n in (overview.NOW_PARTS, overview.NOW_HIGH)}          # the condition in which this field does not lower <n>
            v.update(high_lp3="%.3f" % alone[overview.NOW_HIGH], near_lp3="%.3f" % alone[overview.NOW_PARTS])
            alone = {n: d["single"]["clouds"][n]["1e5 atoms"]["n_window"] for n in ("87 D2 clock, EOM", "87 D2 clock, EOM, 25 G")}
            v.update(high_many=two(alone["87 D2 clock, EOM, 25 G"]), near_many=two(alone["87 D2 clock, EOM"]))
        for r in d.get("now", {}).get("rows", []):                 # the stretched pair with the drive of the AOM that suits the clock pair: its clouds, and in pure light its estimate, the error and the atoms
            v["now_" + {None: "ideal", 20.0: "dB20", 10.0: "dB10"}[r["extinction_dB"]]] = two(r["n_window"])
            if r["extinction_dB"] is None:
                tag = r["name"].split()[2].rstrip(",")
                v.update({"now_estimate_" + tag: two(r["estimate"]), "now_n_" + tag: two(r["n_window"]), "now_sem_" + tag: "%.*f" % (len(two(r["n_window"]).split(".")[1]), r["sem_window"]), "now_atoms": pages.nval(1100 * len(r["clouds"]))})
        if "opened" in d.get("drives", {}):                        # the estimates of both pairs over the drive of the AOM, and what the transition |1,+1> -> |3',+2> does to the stretched pair
            at, opened = {(r["pair"], r["drive_MHz"]): r["finer"] for r in d["drives"]["rows"]}, d["drives"]["opened"]
            v.update(drive_low="97", drive_low_n=two(at["stretched", 97.0]), drive_high_n=two(at["stretched", 135.0]), drive_peak="%.0f" % opened["drive_MHz"], drive_peak_n=two(opened["with"]), drive_peak_off=two(opened["without"]),
                     drive_clock="%.0f" % (100 * (at["clock", 118.0] / at["clock", 134.0] - 1)))
        root = os.path.dirname(os.path.dirname(HERE))
        v.update({k: q for k, q in {**pages.fair_content(root), **pages.alike_content(root)}.items() if k in AOM_KEYS})
    if "pulses" in d:                                             # the Raman pulses in the same apparatus
        rows = [r for part in d["pulses"].values() for q in part.values() for r in q.values()]
        v.update(pulses_atoms="1,100", pulses_finer="%.0f" % (100 * np.quantile([abs(r["finer"] / r["estimate"] - 1) for r in rows], 0.9)))
    if "phases" in d:                                              # the means over a cloud for the launches of the two colors, over that for independent phases
        rows = d["phases"]["clouds"]
        v.update(ph_share="%.1f" % (100 * max(r["share"] for r in rows["87 " + CLOCK])), ph_mm="%.1f" % d["phases"]["cloud_mm"], ph_lattice="%.1f" % run.BEATS_MM[0], ph_cooling="%.1f" % run.BEATS_MM[1], ph_least="%.0f" % (100 * d["phases"]["least_share"]))
        for tag, name in (("cn", CLOCK), ("sn", STRETCHED)):
            q = rows["87 " + name]
            away = [100 * max(1 - r["low"], r["high"] - 1) for r in q]
            v.update({"ph_from_" + tag: "%.0f" % min(away), "ph_to_" + tag: "%.0f" % max(away), "ph_min_" + tag: "%.2f" % min(r["least"] for r in q), "ph_max_" + tag: "%.2f" % max(r["most"] for r in q)})
    if "elsewhere_pulses" in d:                                   # searches of the pulses from random settings: their numbers, and how far the lowest end lies below the settings of the stage pulses
        rows = d["elsewhere_pulses"]["rows"]
        v.update(anywhere_look="%d" % d["elsewhere_pulses"]["look"], anywhere_cases="%d" % len(rows), anywhere_searches="%d" % sum(len(r["ends"]) for r in rows),
                 anywhere_most="%.0f" % np.ceil(100 * max(1 - min(e["n"] for e in r["ends"]) / r["known"] for r in rows)))
    return v


def page_content():
    d = load("parameters", "law", "fresh", "unchanged", "optimized", "single", "now", "drives", "shielded", "pulses", "elsewhere_pulses", "phases", "fields", "launches")
    values = page_values(d)
    return pages.restrict(HERE, {"README.md": (dict(nav=pages.nav_block(HERE, "README.md")), values),
                                 "APPENDIX.md": (dict(nav=pages.nav_block(HERE, "APPENDIX.md"), contents=pages.contents_block(os.path.join(HERE, "APPENDIX.md"))), values),
                                 "VALIDATION.md": (dict(nav=pages.nav_block(HERE, "VALIDATION.md")), values)})


if __name__ == "__main__":
    d = load("parameters", "law", "fresh", "unchanged", "optimized", "single", "now", "drives", "shielded", "pulses", "elsewhere_pulses", "phases", "fields", "launches")
    for name, (draw, needs) in FIGURES.items():
        if (not sys.argv[1:] or name in sys.argv[1:]) and all(k in d for k in needs):
            draw(d)
    if not sys.argv[1:]:
        pages.sync_all(HERE, page_content())
