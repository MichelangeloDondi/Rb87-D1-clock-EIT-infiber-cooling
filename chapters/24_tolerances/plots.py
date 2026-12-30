"""The figures of chapter 24 and the generated parts of its pages, from the files in results/ that run.py writes:

    python plots.py

Fig. 24.1 (images/fig1_knobs.png): <n> of both pairs in the light of one EOM against the error of each knob, with what common equipment holds.
Fig. 24.2 (images/fig2_resonances.png): <n> against the shifts of the dark and of the narrow resonance that the errors cause.
Fig. 24.3 (images/fig3_apparatus.png): <n> of every configuration over the apparatus that the laboratory may have, with every setting of the light optimized for each of them, and the factor of each property.
Fig. 24.4 (images/fig4_law.png): <n> of Eq. (24.3) against that of the clouds for both pairs in the light of one EOM, and what each source of heat adds.
Fig. 24.5 (images/fig5_drives.png): <n> of both pairs against the drive of the AOM of the returned beam.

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
from matplotlib.colors import LogNorm                              # noqa: E402
from matplotlib.lines import Line2D                                # noqa: E402
from core import aom, bench as BE, clouds, curves, figures, optimize as O, overview, pages, style          # noqa: E402
import run                                                         # noqa: E402

CHAPTER = 24
IMAGES = os.path.join(HERE, "images")
RESULTS = run.RESULTS
CLOCK, STRETCHED = run.CLOUDS                                      # the design to build now and the stretched pair, both in the light of one EOM (chapter 14)
NAMES = {CLOCK: "clock pair, design to build now", STRETCHED: "stretched pair, one EOM"}
LOOK = {CLOCK: dict(color=style.OKABE_ITO["blue"], marker="s", ls="-"), STRETCHED: dict(color=style.OKABE_ITO["orange"], marker="o", ls=style.DASHED)}
RISE = 1.25                                                        # the rise of <n> that defines the tolerance
# what common equipment holds: an offset lock, powers behind a fiber with a servo, synthesizers, a current supply of 1e-4 beside the noise of the mains
HELD = {"laser frequency": 1.0, "laser power": 2.0, "first drive, frequency": 1e-3, "first drive, power": 2.0, "second drive, frequency": 1e-3, "second drive, power": 2.0,
        "field along the fiber": 5.0}


def load(*names):
    return {n: O.load(RESULTS, n + ".json") for n in names if os.path.exists(os.path.join(RESULTS, n + ".json"))}


def curve(q, knob):
    """the errors of a knob and the estimate of <n> over its value without errors"""
    r = q["knobs"][knob]
    return np.array(r["errors"]), np.array(r["estimate"]) / q["estimate"]


def against(q):
    """[(the rise of <n> in a cloud over that of the curve, its standard error)] of every cloud with an error of a knob"""
    n0 = q["base"]["n_window"]
    return [((1 + r["change"] / n0) / m, r["change_sem"] / n0 / m) for knob in KEY for r in q["knobs"][knob]["clouds"] for m in [float(np.interp(r["error"], *curve(q, knob)))]]


def tolerance(q, knob, rise=RISE):
    """the two errors, below and above the setting of the design, at which <n> has risen by the factor, on straight lines of ln <n> between the points. None where it does not rise so far"""
    e, n = curve(q, knob)
    out = []
    for side in (-1, 1):
        k = np.argsort(side * e[side * e >= 0])
        x, y = e[side * e >= 0][k], np.log(n[side * e >= 0][k] / rise)
        above = np.nonzero(y >= 0)[0]
        out.append(float(x[above[0] - 1] - y[above[0] - 1] / (y[above[0]] - y[above[0] - 1]) * (x[above[0]] - x[above[0] - 1])) if len(above) else None)
    return out


def tone_check():
    """the largest difference of a frequency (Hz) and of an amplitude (relative) between the tones of the clock design and those that its knobs give without errors"""
    p, x = clouds.problem(CLOCK), clouds.design(CLOCK)
    s = p.settings(x)
    here = s.tones(p.model_at(s.B_G))[0]
    there = BE.bench(CLOCK, {"laser power": 1e-12}).settings(x).fixed          # an error too small to matter takes the way through the lines of the modulator
    return 1e6 * max(abs(a.f_MHz - b.f_MHz) for a, b in zip(here, there)), max(abs(b.rabi0_MHz / a.rabi0_MHz - 1) for a, b in zip(here, there))


# the figures ---------------------------------------------------------------------------------------------------------------------------------
PANELS = tuple((knob, run.CLOUDS) for knob in run.MOVES) + tuple(("field along the fiber", (name,)) for name in run.CLOUDS)
UNIT = {"MHz": "MHz", "%": "%", "kHz": "kHz", "mG": "mG"}


def knobs_figure(d):
    fig, axs = style.figure("two", 10.4, nrows=2, ncols=4, sharey=True)
    fig.subplots_adjust(left=0.075, right=0.985, bottom=0.115, top=0.845, wspace=0.12, hspace=0.62)
    for k, (ax, (knob, names)) in enumerate(zip(axs.flat, PANELS)):
        wide = 0.0
        for name in LOOK:
            if name in names:
                q, look = d["knobs"]["clouds"][name], LOOK[name]
                e, n = curve(q, knob)
                ax.plot(e, n, lw=1.3, color=look["color"], ls=look["ls"])
                rows, n0 = q["knobs"][knob]["clouds"], q["base"]["n_window"]
                ax.errorbar([r["error"] for r in rows], [1 + r["change"] / n0 for r in rows], yerr=[r["change_sem"] / n0 for r in rows], ls="none", ms=4.0, elinewidth=0.8, color=look["color"], marker=look["marker"], zorder=4)
                wide = max(wide, np.abs(e).max())
        ax.axvspan(-HELD[knob], HELD[knob], color=style.LIGHT, alpha=0.6, lw=0, zorder=0)
        ax.axhline(1, color=style.LIGHT, lw=style.FRAME_PT, zorder=0)
        ax.set(yscale="log", ylim=(0.7, 12), xlim=(-wide, wide), xlabel="%s (%s)" % (knob.replace(", ", ",\n"), BE.KNOBS[knob]))
        ax.set_yticks([1, 2, 5, 10], ["1", "2", "5", "10"])
        if wide > 500:
            ax.set_xticks([-1000, 0, 1000])
        style.panel(ax, "abcdefgh"[k], x=-0.02, y=1.06)
    for ax in axs[:, 0]:
        ax.set_ylabel("⟨n⟩ over that\nof the design")
    fig.legend(handles=[Line2D([], [], lw=1.3, ms=4.0, label=NAMES[n], **LOOK[n]) for n in LOOK], loc="upper left", bbox_to_anchor=(0.065, 1.0), ncol=2, frameon=False, fontsize=style.TICK_PT, columnspacing=1.8, handlelength=2.8)
    figures.save(fig, IMAGES, "fig1_knobs", [os.path.join(RESULTS, "knobs.json")])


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
    """by how much (kHz) errors of the knobs move, on the axis, the two-photon detuning of the probe and the control between the light-shifted sublevels, and the light shift of the narrow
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
        for knob, kw in look.items():
            e, n = curve(d["knobs"]["clouds"][name], knob)
            at = np.array([resonances(name, {knob: v}) if v else (0.0, 0.0) for v in e])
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
    fig.legend(handles=[Line2D([], [], color=style.MUTED, ls=kw["ls"], lw=1.0, marker=kw["marker"], ms=5, mfc="white", mec=style.INK, label=knob) for knob, kw in look.items()],
               loc="upper left", bbox_to_anchor=(0.075, 1.0), ncol=3, frameon=False, fontsize=style.TICK_PT, columnspacing=1.8, handlelength=2.8)
    figures.save(fig, IMAGES, "fig2_resonances", [os.path.join(RESULTS, "knobs.json")])


# the configurations of the stages optimized and single: their key in the numbers of the pages, their label, color, marker and whether an EOM makes the light
SEARCHED = {"87 D2 clock, EOM": ("cn", "⁸⁷Rb, one EOM, clock pair", "blue", "s", True), "87 D2 clock, EOM, 25 G": ("ch", "⁸⁷Rb, one EOM, clock pair at 25 G", "sky_blue", "v", True), "87 D2 stretched, EOM": ("sn", "⁸⁷Rb, one EOM, stretched pair", "orange", "o", True),
            "87 D2 clock, AOMs": ("ac", "⁸⁷Rb, two EOMs, clock pair", "blue", "s", False), "87 D2 stretched, AOMs": ("as", "⁸⁷Rb, two EOMs, stretched pair", "orange", "o", False),
            "85 D2 stretched, AOMs": ("hs", "⁸⁵Rb, AOMs alone, stretched pair", "bluish_green", "D", False)}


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
        ax.plot(*steps([r["n_window"] for r in searched_rows(d, name)]), color=ink, lw=2.2 if eom else 1.3, ls="-" if eom else style.DASHED, drawstyle="steps-post", label=label)
        for i, k in enumerate(PROPERTIES):
            q = d["law"]["clouds"][name]["factor"].get(k)
            if q:
                bx.errorbar([q["value"]], [i + 0.13 * (j - 0.5 * (len(shown) - 1))], xerr=[[max(q["value"] - q["low"], 0)], [max(q["high"] - q["value"], 0)]], ls="none", marker=marker, ms=5, color=ink, mfc=ink if eom else "white", elinewidth=0.8)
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
    figures.save(fig, IMAGES, "fig3_apparatus", [os.path.join(RESULTS, k + ".json") for k in ("optimized", "law", "unchanged")])


BAND = 1.2                                                         # around the diagonal of Fig. 24.4a


def law_figure(d):
    """<n> of Eq. (24.3) against that of the clouds, for both pairs in the light of one EOM, and its parts"""
    fig, (ax, bx) = style.figure("two", 8.2, ncols=2)
    ax.set_position([0.085, 0.145, 0.42, 0.66])
    bx.set_position([0.70, 0.145, 0.285, 0.66])
    rows = {n: d["law"]["clouds"]["87 " + n] for n in run.CLOUDS}
    ends = np.array([0.0045, 0.14])
    ax.fill_between(ends, ends / BAND, ends * BAND, color=style.LIGHT, alpha=0.7, lw=0, zorder=0)
    ax.plot(ends, ends, color=style.INK, lw=style.FRAME_PT, zorder=1)
    for name, q in rows.items():
        for kind, more in (("apparatus", dict(marker=LOOK[name]["marker"], ms=4.0)), ("one", dict(marker=LOOK[name]["marker"], ms=4.0, mfc="white")), ("apart", dict(marker="x", ms=5.0, mew=1.4))):
            r = [r for r in q["rows"] if (r["kind"] if r["kind"] in ("apparatus", "apart") else "one") == kind]
            ax.errorbar([a["n"] for a in r], [a["law"] for a in r], xerr=[a["sem"] for a in r], ls="none", color=LOOK[name]["color"], elinewidth=0.7, zorder=4 if kind == "apart" else 3, **more)
    ax.set(xscale="log", yscale="log", xlim=ends, ylim=ends, xlabel="⟨n⟩ of the clouds", ylabel="⟨n⟩ of Eq. (24.3)")
    ticks = [0.005, 0.01, 0.02, 0.05, 0.1]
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
               + [Line2D([], [], ls="none", color=style.MUTED, label=text, **more) for more, text in ((dict(marker="s", ms=4.5), "the 32 apparatus"), (dict(marker="s", ms=4.5, mfc="white"), "one condition changed"), (dict(marker="x", ms=5.0, mew=1.4), "no part in the fit"))],
               loc="upper left", bbox_to_anchor=(0.075, 1.0), ncol=3, frameon=False, fontsize=style.TICK_PT, columnspacing=1.8, handletextpad=0.4)
    style.panel(ax, "a", x=-0.12, y=1.02)
    style.panel(bx, "b", x=-0.05, y=1.02)
    figures.save(fig, IMAGES, "fig4_law", [os.path.join(RESULTS, "law.json")])


PAIR_LOOK = {"clock": dict(color=style.OKABE_ITO["blue"], marker="s", ls="-"), "stretched": dict(color=style.OKABE_ITO["orange"], marker="o", ls=style.DASHED)}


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


FIGURES = {"fig5_drives": (drives_figure, ("drives", "now")), "fig3_apparatus": (optimized_figure, ("optimized", "law", "unchanged")), "fig4_law": (law_figure, ("law",)), "fig1_knobs": (knobs_figure, ("knobs",)), "fig2_resonances": (resonances_figure, ("knobs",))}


# the numbers of the pages ---------------------------------------------------------------------------------------------------------------------
TAG = {CLOCK: "tone", STRETCHED: "stretched"}
KEY = {"laser frequency": "nu", "laser power": "P", "first drive, frequency": "f1", "first drive, power": "P1", "second drive, frequency": "f2", "second drive, power": "P2", "field along the fiber": "B"}
two = lambda x: "%.*f" % (2 if x >= 0.095 else 3 if x >= 0.0095 else 4, x)          # two significant digits


AOM_KEYS = ("eq_aom", "eq_d2_clock_eom_pure", "eq_d2_stretched_eom_pure", "eq_d2_stretched_eom_20", "eq_d2_stretched_eom_10", "fair_aom_from", "fair_aom_to")          # of the section on the AOM of the returned beam


def median_error(n, count=2000):
    """the relative statistical error of the median of the draws n, from resampled draws"""
    pick = np.random.default_rng(24).integers(0, len(n), (count, len(n)))
    return float(np.std(np.median(np.array(n)[pick], axis=1)) / np.median(n))


def median_errors(d):
    """of the medians of every configuration in the 32 apparatus, in percent: the error from the choice of the apparatus, that from the atoms of the clouds, and how far a second route lies from it, the estimates of the search, which
    have no statistical error, times the mean ratio of clouds and estimates"""
    out, rng = [], np.random.default_rng(24)
    for name in SEARCHED:
        rows = searched_rows(d, name)
        if len(rows) == run.OWN_DRAWS:
            n, sem, estimate = (np.array([r[k] for r in rows]) for k in ("n_window", "sem_window", "estimate"))
            m = np.median(n)
            out.append((100 * np.std(np.median(n[rng.integers(0, len(n), (8000, len(n)))], axis=1)) / m, 100 * np.std(np.median(n + sem * rng.standard_normal((8000, len(n))), axis=1)) / m,
                        100 * abs(n.sum() / estimate.sum() * np.median(estimate) / m - 1)))
    return np.array(out).T


def page_values(d):
    """the numbers that the pages quote: the tolerance of each knob, <n> at the start and at the end of the tuning, and the median and the range of <n> over the apparatus"""
    v = {}
    v["same_dB"] = "%.0f" % pages.same_purity_dB(os.path.dirname(os.path.dirname(HERE)))
    v.update(rise="%.0f" % (100 * (RISE - 1)), count="{:,}".format(run.COUNT), curve_points="%d" % run.POINTS, draws="%d" % run.OWN_DRAWS, atoms="%d" % run.ATOMS)
    for name, tag in TAG.items():
        q = d["knobs"]["clouds"][name]
        for knob, key in KEY.items():
            for side, value in zip(("low", "high"), tolerance(q, knob)):
                v["%s_%s_%s" % (key, side, tag)] = pages.signed(value, 0 if abs(value) >= 9.5 else 1) if value is not None else "none"
        v["base_" + tag] = two(q["base"]["n_window"])
        v["curve_mean_" + tag] = "%.2f" % np.mean([a for a, _ in against(q)])          # the clouds over the curves
        for knob, unit in (("laser frequency", 1.0), ("laser power", 1.0), ("first drive, frequency", 1.0), ("field along the fiber", 1.0)):          # what one unit of a knob moves
            a, b = resonances(name, {knob: unit})
            v["dark_%s_%s" % (KEY[knob], tag)], v["narrow_%s_%s" % (KEY[knob], tag)] = pages.signed(a, 1), pages.signed(b, 1)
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
                  "law_left_" + key: "%.0f" % (100 * q["left_out"]), "law_joint_" + key: "%.1f" % (100 * q["interactions"]["value"]), "law_rest_" + key: "%.0f" % (100 * q["rest"]), "law_median_" + key: two(q["median"]), "law_better_" + key: two(q["median_better"]), "law_worst_" + key: "%.1f" % q["worst"]})
        n0, (a, b, c) = q["ideal"], q["heats"]
        v.update({"law_ab_" + key: "%.0f" % (a / b), "law_dB_" + key: "%.0f" % (-10 * np.log10(0.01 * ((n0 + a) ** 2 - n0 ** 2) / c ** 2)), "law_apart_" + key: "%.0f" % (100 * q["rms_apart"]), "law_count_" + key: pages.number_word(q["apart"])})
    if "87 D2 stretched, EOM" in d.get("optimized", {}).get("clouds", {}):          # the second minimum of the stretched pair in the light of one EOM, in a weaker field: its range (G), and in how many apparatus it is the lower one
        low = [r for r in d["optimized"]["clouds"]["87 D2 stretched, EOM"].values() if r["y"][7] < 10]          # there the weak line of the EOM lies below its transition, at 50 G about 40 MHz above it
        v.update(low_count="%d" % len(low), low_weak="%d" % sum(r["R"] < 0.25 for r in low), low_from="%.0f" % min(abs(r["y"][5]) for r in low), low_to="%.0f" % max(abs(r["y"][5]) for r in low))
    if "unchanged" in d:                                           # the design to build now in the light of the ideal conditions, left as it is and with its tones set again: the median over the apparatus and the 68 percent range
        for word, key in (("unchanged", "left"), ("set_again", "again")):
            n = np.array([r[word]["n_window"] for r in d["unchanged"]["rows"]])
            v.update({"%s_%s" % (key, end): pages.plain(float(np.quantile(n, q))) for end, q in (("median", 0.5), ("from", 0.16), ("to", 0.84))})
        v.update(left_atoms="%d" % d["unchanged"]["atoms"])
    if "optimized" in d:                                           # the errors of the medians below, from the least to the largest one of the configurations
        for key, e in zip(("choice", "atoms", "second"), median_errors(d)):
            v.update({"opt_%s_low" % key: "%.0f" % e.min(), "opt_%s_high" % key: "%.0f" % e.max()})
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
        near, high = (d["optimized"]["clouds"].get(n, {}) for n in ("87 D2 clock, EOM", "87 D2 clock, EOM, 25 G"))
        if high:                                                   # in how many apparatus the clock pair ends lower in the field of 25 G, and the median of the ratio
            ratio = [near[k]["n_window"] / r["n_window"] for k, r in high.items()]
            v.update(high_lower="%d" % sum(q > 1 for q in ratio), high_ratio="%.1f" % np.median(ratio))
            for word, kept in (("impure", lambda dB: dB < 15.0), ("pure", lambda dB: dB > 22.0)):          # the same among the apparatus with impure and with nearly pure light
                q = [near[k]["n_window"] / r["n_window"] for k, r in high.items() if kept(r["dB"])]
                v.update({"high_%s" % word: "%d" % len(q), "high_%s_lower" % word: "%d" % sum(x > 1 for x in q), "high_%s_ratio" % word: "%.1f" % np.median(q)})
            alone = {n: O.load(run.RESULTS, "single.json")["clouds"][n]["LP02 3 percent"]["n_window"] for n in (overview.NOW_PARTS, overview.NOW_HIGH)}          # the condition that this field does not help with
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
    if "elsewhere_pulses" in d:                                   # searches of the pulses from random settings: their numbers, and how far the lowest end lies below the settings of the stage pulses
        rows = d["elsewhere_pulses"]["rows"]
        v.update(anywhere_look="%d" % d["elsewhere_pulses"]["look"], anywhere_cases="%d" % len(rows), anywhere_searches="%d" % sum(len(r["ends"]) for r in rows),
                 anywhere_most="%.0f" % np.ceil(100 * max(1 - min(e["n"] for e in r["ends"]) / r["known"] for r in rows)))
    return v


def page_content():
    d = load("knobs", "law", "unchanged", "optimized", "single", "now", "drives", "shielded", "pulses", "elsewhere_pulses")
    values = page_values(d)
    return pages.restrict(HERE, {"README.md": (dict(nav=pages.nav_block(HERE, "README.md")), values),
                                 "APPENDIX.md": (dict(nav=pages.nav_block(HERE, "APPENDIX.md"), contents=pages.contents_block(os.path.join(HERE, "APPENDIX.md"))), values),
                                 "VALIDATION.md": (dict(nav=pages.nav_block(HERE, "VALIDATION.md")), values)})


if __name__ == "__main__":
    d = load("knobs", "law", "unchanged", "optimized", "single", "now", "drives", "shielded", "pulses", "elsewhere_pulses")
    for name, (draw, needs) in FIGURES.items():
        if (not sys.argv[1:] or name in sys.argv[1:]) and all(k in d for k in needs):
            draw(d)
    if not sys.argv[1:]:
        pages.sync_all(HERE, page_content())
