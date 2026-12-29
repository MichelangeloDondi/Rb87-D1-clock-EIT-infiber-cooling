"""The figures of chapter 24 and the generated parts of its pages, from the files in results/ that run.py writes:

    python plots.py

Fig. 24.1 (images/fig1_knobs.png): <n> of the two designs of the D2 line against the error of each knob, with what common equipment holds.
Fig. 24.2 (images/fig2_resonances.png): <n> against the shifts of the dark and of the narrow resonance that the errors cause.
Fig. 24.3 (images/fig3_tuning.png): <n> while a laboratory that starts from errors of every knob scans one knob after the other.
Fig. 24.4 (images/fig4_apparatus.png): <n> of the two designs over the apparatus that the laboratory may have, and what its properties explain of the spread.

Fig. 24.5 (images/fig5_optimized.png): <n> of every configuration over the same apparatus with every setting of the light optimized for each of them, and the factor of each property.
Fig. 24.6 (images/fig6_centers.png): <n> of both pairs against the center frequency of the AOM of the returned beam, and the light that its two passes return.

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
from matplotlib.colors import LogNorm                              # noqa: E402
from matplotlib.lines import Line2D                                # noqa: E402
from core import aom, bench as BE, clouds, curves, figures, optimize as O, overview, pages, style          # noqa: E402
import run                                                         # noqa: E402

CHAPTER = 24
IMAGES = os.path.join(HERE, "images")
RESULTS = run.RESULTS
NAMES = {"D2 tone": "clock pair, second EOM tone", "D2 stretched": "stretched pair"}
LOOK = {"D2 tone": dict(color=style.COLOR["D2 line"], marker="s", mfc="white", ls=style.DASHED), "D2 stretched": dict(color=style.COLOR["D2 line"], marker="s", ls="-")}
RISE = 1.25                                                        # the rise of <n> that defines the tolerance
# what common equipment holds: an offset lock, powers behind a fiber with a servo, synthesizers, a current supply of 1e-4 beside the noise of the mains
HELD = {"laser frequency": 1.0, "laser power": 2.0, "first drive, frequency": 1e-3, "first drive, power": 2.0, "second drive, frequency": 1e-3, "second drive, power": 2.0,
        "field along the fiber": 5.0}


def load(*names):
    return {n: O.load(RESULTS, n + ".json") for n in names if os.path.exists(os.path.join(RESULTS, n + ".json"))}


def curve(q, knob):
    """the errors of a knob and <n> over its value without errors, with the standard error of the ratio from the paired differences of the same atoms"""
    rows, n0 = sorted(q["knobs"][knob] + [dict(error=0.0, change=0.0, change_sem=0.0)], key=lambda r: r["error"]), q["base"]["n_window"]
    return np.array([r["error"] for r in rows]), 1 + np.array([r["change"] for r in rows]) / n0, np.array([r["change_sem"] for r in rows]) / n0


def tolerance(q, knob, rise=RISE):
    """the two errors, below and above the setting of the design, at which <n> has risen by the factor, on straight lines of ln <n> between the points. None where it does not rise so far"""
    e, n, _ = curve(q, knob)
    out = []
    for side in (-1, 1):
        k = np.argsort(side * e[side * e >= 0])
        x, y = e[side * e >= 0][k], np.log(n[side * e >= 0][k] / rise)
        above = np.nonzero(y >= 0)[0]
        out.append(float(x[above[0] - 1] - y[above[0] - 1] / (y[above[0]] - y[above[0] - 1]) * (x[above[0]] - x[above[0] - 1])) if len(above) else None)
    return out


def tone_check():
    """the largest difference of a frequency (Hz) and of an amplitude (relative) between the tones of the clock design and those that its knobs give without errors"""
    p, x = clouds.problem("D2 tone"), clouds.design("D2 tone")
    s = p.settings(x)
    here = s.tones(p.model_at(s.B_G))[0]
    there = BE.Bench({"laser power": 1e-12}).settings(x).fixed          # an error too small to matter takes the way through the lines of the modulator
    return 1e6 * max(abs(a.f_MHz - b.f_MHz) for a, b in zip(here, there)), max(abs(b.rabi0_MHz / a.rabi0_MHz - 1) for a, b in zip(here, there))


# the figures ---------------------------------------------------------------------------------------------------------------------------------
PANELS = (("laser frequency", "D2 tone D2 stretched"), ("laser power", "D2 tone D2 stretched"), ("first drive, frequency", "D2 tone D2 stretched"), ("first drive, power", "D2 tone D2 stretched"),
          ("second drive, frequency", "D2 tone D2 stretched"), ("second drive, power", "D2 tone D2 stretched"), ("field along the fiber", "D2 tone"), ("field along the fiber", "D2 stretched"))
UNIT = {"MHz": "MHz", "%": "%", "kHz": "kHz", "mG": "mG"}


def knobs_figure(d):
    fig, axs = style.figure("two", 10.4, nrows=2, ncols=4, sharey=True)
    fig.subplots_adjust(left=0.075, right=0.985, bottom=0.115, top=0.845, wspace=0.12, hspace=0.62)
    for k, (ax, (knob, names)) in enumerate(zip(axs.flat, PANELS)):
        wide = 0.0
        for name in LOOK:
            if name in names:
                e, n, s = curve(d["knobs"]["clouds"][name], knob)
                ax.errorbar(e, n, yerr=s, ms=3.8, lw=1.1, elinewidth=0.8, label=NAMES[name], **LOOK[name])
                wide = max(wide, np.abs(e).max())
        ax.axvspan(-HELD[knob], HELD[knob], color=style.LIGHT, alpha=0.6, lw=0, zorder=0)
        ax.axhline(1, color=style.LIGHT, lw=style.FRAME_PT, zorder=0)
        ax.set(yscale="log", ylim=(0.7, 12), xlim=(-1.12 * wide, 1.12 * wide), xlabel="%s (%s)" % (knob.replace(", ", ",\n"), BE.KNOBS[knob]))
        ax.set_yticks([1, 2, 5, 10], ["1", "2", "5", "10"])
        if wide > 500:
            ax.set_xticks([-1000, 0, 1000])
        style.panel(ax, "abcdefgh"[k], x=-0.02, y=1.06)
    for ax in axs[:, 0]:
        ax.set_ylabel("⟨n⟩ over that\nof the design")
    fig.legend(*axs[0, 0].get_legend_handles_labels(), loc="upper left", bbox_to_anchor=(0.065, 1.0), ncol=2, frameon=False, fontsize=style.TICK_PT, columnspacing=1.8, handlelength=2.4)
    figures.save(fig, IMAGES, "fig1_knobs", [])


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
            e, n, _ = curve(d["knobs"]["clouds"][name], knob)
            at = np.array([resonances(name, {knob: v}) if v else (0.0, 0.0) for v in e])
            ax.plot(at[:, 0], at[:, 1], color=style.MUTED, ls=kw["ls"], lw=1.0, zorder=1)
            keep = e != 0
            ax.scatter(at[keep, 0], at[keep, 1], c=np.maximum(n[keep], 1.0), cmap=cmap, norm=norm, marker=kw["marker"], s=46, edgecolor=style.INK, lw=0.8, zorder=2)
        ax.scatter([0], [0], c=[1.0], cmap=cmap, norm=norm, marker="*", s=110, edgecolor=style.INK, lw=0.8, zorder=3)
        ax.set(xlim=(-34, 34), ylim=(-62, 62), xlabel="shift of the dark resonance (kHz)", title=NAMES[name])
        style.panel(ax, letter, x=-0.04, y=1.03)
    axs[0].set_ylabel("change of the light shift (kHz)")
    bar = fig.colorbar(style.plt.cm.ScalarMappable(norm, cmap), cax=cax)
    bar.set_ticks([1, 2, 5], labels=["1", "2", "5"])
    bar.ax.minorticks_off()
    bar.set_label("⟨n⟩ over that of the design")
    fig.legend(handles=[Line2D([], [], color=style.MUTED, ls=kw["ls"], lw=1.0, marker=kw["marker"], ms=5, mfc="white", mec=style.INK, label=knob) for knob, kw in look.items()],
               loc="upper left", bbox_to_anchor=(0.075, 1.0), ncol=3, frameon=False, fontsize=style.TICK_PT, columnspacing=1.8, handlelength=2.8)
    figures.save(fig, IMAGES, "fig2_resonances", [])


def tuning_figure(d):
    fig, ax = style.figure("two", 6.6)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.225, top=0.86)
    names = []
    for name in LOOK:
        q = d["tuning"]["clouds"][name]
        n = [s["n"][2] for s in q["scans"]] + [q["n"]]
        e = [s["sem"][2] for s in q["scans"]] + [q["sem"]]
        ax.errorbar(range(len(n)), n, yerr=e, ms=4.2, lw=1.2, elinewidth=0.8, label=NAMES[name], **LOOK[name]).lines[0].set_gid(curves.AS_COMPUTED)          # one step after the other
        ax.axhline(d["knobs"]["clouds"][name]["base"]["n_window"], color=LOOK[name]["color"], lw=0.8, ls=style.DOTTED, zorder=0)
        names = ["start"] + [s["knob"].replace(", ", ",\n").replace("laser ", "laser\n") for s in q["scans"]]
    ax.set(yscale="log", xlabel="after the scan of", ylabel="⟨n⟩ from 7 to 10 ms", xlim=(-0.4, len(names) - 0.6))
    ax.set_xticks(range(len(names)), names)
    ax.set_yticks([0.01, 0.02, 0.05, 0.1, 0.2, 0.5], ["0.01", "0.02", "0.05", "0.1", "0.2", "0.5"])
    ax.legend(loc="lower left", bbox_to_anchor=(0.0, 1.0), ncol=2, frameon=False, fontsize=style.TICK_PT, columnspacing=1.8, handlelength=2.4)
    figures.save(fig, IMAGES, "fig3_tuning", [])


def spread(rows, case):
    """the median of <n> over the apparatus and its 16 and 84 percent quantiles"""
    n = np.array([r[case]["n_window"] for r in rows])
    return tuple(float(np.quantile(n, q)) for q in (0.5, 0.16, 0.84))


# the variables of Eq. (24.3): name, value for an apparatus, and the two ends of the range of the draws
PROPERTIES = (("returned light R", lambda q: np.log(0.5 / q["R"]), (0.0, np.log(0.5 / 0.08))), ("light in LP₀₂", lambda q: 100 * q["share"], (0.0, 3.0)),
              ("atoms in a site", lambda q: q["partners"], (0.0, 5.0)), ("impure light", lambda q: 100 * 10 ** (-q["dB"] / 10), (0.03, 1.6)),
              ("temperature", lambda q: q["T_uK"] / 100 - 1.0, (0.0, 1.0)), ("field", lambda q: (q["field_mG"] / 10.0) ** 2, (0.0, 0.25)))


def law(d, name):
    """the least-squares fit of ln <n> of all the apparatus with the tones set again to Eq. (24.3): <n> at the best end of every range, the coefficient of each property and the rms of the fit"""
    rows = [r for group in ("clouds", "coupled") for r in d["apparatus"].get(group, {}).get(name, [])]
    use = PROPERTIES if name == "D2 stretched" else PROPERTIES[:-1]          # the field errs by 50 mG in the clock pair, which does not notice it
    X = np.column_stack([np.ones(len(rows))] + [[f(r) - ends[0] for r in rows] for _, f, ends in use])
    y = np.log([r["set_again"]["n_window"] for r in rows])
    c = np.linalg.lstsq(X, y, rcond=None)[0]
    return float(np.exp(c[0])), dict(zip([k for k, _, _ in use], c[1:].tolist())), float(np.sqrt(np.sum((y - X @ c) ** 2) / (len(y) - len(c))))


def apparatus_figure(d):
    fig, (ax, bx) = style.figure("two", 7.8, ncols=2)
    ax.set_position([0.085, 0.145, 0.40, 0.665])
    bx.set_position([0.665, 0.145, 0.32, 0.665])
    shades = (("clouds", "held", 0.8, 0.45), ("clouds", "set_again", 1.4, 1.0), ("coupled", "set_again", 2.6, 1.0))
    for name in LOOK:
        for group, case, lw, alpha in shades:
            n = np.sort([r[case]["n_window"] for r in d["apparatus"][group][name]])
            ax.plot(np.append(n[0], n), np.arange(len(n) + 1) / len(n), color=LOOK[name]["color"], ls=LOOK[name]["ls"], alpha=alpha, lw=lw, drawstyle="steps-post")
        _, c, _ = law(d, name)
        for i, (k, _, ends) in enumerate(PROPERTIES):
            if k in c:                                         # the factor of <n> from the better to the worse end of the range
                bx.barh([i + (0.18 if name == "D2 stretched" else -0.18)], [np.exp(c[k] * (ends[1] - ends[0])) - 1], left=1, height=0.32, color=LOOK[name]["color"] if name == "D2 stretched" else "white",
                        edgecolor=LOOK[name]["color"], lw=1.0)
    ax.set(xscale="log", xlabel="⟨n⟩ from 7 to 10 ms", ylabel="share of the apparatus below", ylim=(0, 1))
    ax.set_xticks([0.01, 0.02, 0.05, 0.1, 0.2, 0.5, 1], ["0.01", "0.02", "0.05", "0.1", "0.2", "0.5", "1"])
    ink = dict(color=style.COLOR["D2 line"])
    fig.legend(handles=[Line2D([], [], lw=1.4, ls=style.DASHED, label="clock pair", **ink), Line2D([], [], lw=1.4, label="stretched pair", **ink), Line2D([], [], lw=0, label=" ")]
               + [Line2D([], [], lw=lw, alpha=alpha, label=label, **ink) for (_, _, lw, alpha), label in zip(shades, ("light of the design", "tones set again", "tones set again, better coupling"))],
               loc="upper left", bbox_to_anchor=(0.075, 1.0), ncol=2, frameon=False, fontsize=style.TICK_PT, columnspacing=1.8, handlelength=2.4)
    figures.row_names(bx, range(len(PROPERTIES)), [k for k, _, _ in PROPERTIES])
    bx.axvline(1, color=style.INK, lw=style.FRAME_PT)
    bx.set(xscale="log", ylim=(len(PROPERTIES) - 0.4, -0.6), xlabel="factor of ⟨n⟩ over the range")
    bx.set_xticks([1, 2, 3], ["1", "2", "3"])
    for q in (ax, bx):
        q.xaxis.set_minor_formatter(style.plt.NullFormatter())
    style.panel(ax, "a", x=-0.12, y=1.03)
    style.panel(bx, "b", x=-0.05, y=1.03)
    figures.save(fig, IMAGES, "fig4_apparatus", [])


PAIRS = {("D2 clock", 50.0): ("clock pair", dict(color=style.COLOR["D2 line"], marker="s", mfc="white")), ("D2 stretched", 10.0): ("stretched pair, 10 mG", dict(color=style.OKABE_ITO["vermilion"], marker="o")),
         ("D2 stretched", 20.0): ("stretched pair, 20 mG", dict(color=style.OKABE_ITO["bluish_green"], marker="^"))}


def impure_rows(d):
    """for each pair and scatter of the field of the stage impure: the extinction ratios of its apparatus and <n>"""
    return {(q["cloud"], q["field_sd_mG"]): (np.array([r["dB"] for r in q["clouds"]]), np.array([r["set_again"]["n_window"] for r in q["clouds"]])) for q in d["impure"]["rows"]}


# the configurations of the stages optimized and single: their key in the numbers of the pages, their label, color, marker and whether an EOM makes the light
SEARCHED = {"87 D2 clock, EOM": ("cn", "⁸⁷Rb, one EOM, clock pair", "blue", "s", True), "87 D2 clock, EOM, 25 G": ("ch", "⁸⁷Rb, one EOM, clock pair at 25 G", "sky_blue", "v", True), "87 D2 stretched, EOM": ("sn", "⁸⁷Rb, one EOM, stretched pair", "orange", "o", True),
            "87 D2 clock, AOMs": ("ac", "⁸⁷Rb, two EOMs, clock pair", "blue", "s", False), "87 D2 stretched, AOMs": ("as", "⁸⁷Rb, two EOMs, stretched pair", "orange", "o", False),
            "85 D2 stretched, AOMs": ("hs", "⁸⁵Rb, AOMs alone, stretched pair", "bluish_green", "D", False)}


def searched_rows(d, name):
    return list(d["optimized"]["clouds"].get(name, {}).values())


def evenly(name, wide, count=2001):
    """one property over its range of the draws, as an apparatus of evenly spaced values with the names of run.draws"""
    u, k = (np.arange(count) + 0.5) / count, run.RANGES["impure"]
    return {"returned light R": dict(R=k["R"][0] * (k["R"][1] / k["R"][0]) ** u), "light in LP₀₂": dict(share=k["share"][1] * u), "atoms in a site": dict(partners=wide["atoms in a site"] * u),
            "impure light": dict(dB=k["dB"][0] + (k["dB"][1] - k["dB"][0]) * u), "temperature": dict(T_uK=100.0 + 100.0 * u)}[name]


def searched_law(d, name):
    """the least-squares fit of ln <n> over the apparatus with the light searched again for each: {property: the factor of <n> between the two ends of its range}, and the share of the variance of ln <n> that each property
    makes over its range. The light of AOMs does not use the returned light, and 85Rb has 2.6 times the partners"""
    rows = searched_rows(d, name)
    wide = {"impure light": 100 * 10 ** (-run.RANGES["impure"]["dB"][0] / 10), "atoms in a site": 5.0 * (run.MORE_ATOMS if name.startswith("85") else 1.0)}          # the worse end where it is not that of PROPERTIES
    use = [(k, f, (ends[0], wide.get(k, ends[1]))) for k, f, ends in PROPERTIES[:-1] if not (k == "returned light R" and name.endswith("AOMs"))]
    X = np.column_stack([np.ones(len(rows))] + [[f(r) - ends[0] for r in rows] for _, f, ends in use])
    y = np.log([r["n_window"] for r in rows])
    c = np.linalg.lstsq(X, y, rcond=None)[0]
    rest = np.sum((y - X @ c) ** 2) / (len(y) - len(c))           # the variance that the fit leaves
    each = {k: float(c[i + 1] ** 2 * np.var(f(evenly(k, wide)))) for i, (k, f, _) in enumerate(use)}          # over the ranges themselves: 32 draws correlate by chance and move a share by up to 0.1
    part = {k: v / (sum(each.values()) + rest) for k, v in each.items()}
    return {k: float(np.exp(c[i + 1] * (ends[1] - ends[0]))) for i, (k, _, ends) in enumerate(use)}, part


def picked_again(d, name, count=200):
    """searched_law for apparatus picked again at random from those of a configuration, whose spread gives the errors of its factors and shares"""
    rows, pick = searched_rows(d, name), np.random.default_rng(24)
    return [searched_law(dict(optimized=dict(clouds={name: {str(j): rows[i] for j, i in enumerate(pick.integers(0, len(rows), len(rows)))}})), name) for _ in range(count)]


def optimized_figure(d):
    fig, (ax, bx) = style.figure("two", 8.6, ncols=2)
    ax.set_position([0.085, 0.13, 0.43, 0.60])
    bx.set_position([0.665, 0.13, 0.32, 0.60])
    steps = lambda n: (np.append(min(n), np.sort(n)), np.arange(len(n) + 1) / len(n))
    keys = [k for k, _, _ in PROPERTIES[:-1]]
    shown = [q for q in SEARCHED if len(searched_rows(d, q)) == run.OWN_DRAWS]
    for j, name in enumerate(shown):
        _, label, color, marker, eom = SEARCHED[name]
        ink = style.OKABE_ITO[color]
        ax.plot(*steps([r["n_window"] for r in searched_rows(d, name)]), color=ink, lw=2.2 if eom else 1.3, ls="-" if eom else style.DASHED, drawstyle="steps-post", label=label)
        (factor, _), again = searched_law(d, name), picked_again(d, name)
        for i, k in enumerate(keys):
            if k in factor:
                low, high = np.quantile([f[k] for f, _ in again], (0.16, 0.84))
                bx.errorbar([factor[k]], [i + 0.13 * (j - 0.5 * (len(shown) - 1))], xerr=[[max(factor[k] - low, 0)], [max(high - factor[k], 0)]], ls="none", marker=marker, ms=5, color=ink, mfc=ink if eom else "white", elinewidth=0.8)
    ax.set(xscale="log", xlabel="⟨n⟩ from 7 to 10 ms", ylabel="share of the apparatus below", ylim=(0, 1))
    every = [r["n_window"] for q in shown for r in searched_rows(d, q)]
    ax.set_xticks([0.01, 0.02, 0.05, 0.1], ["0.01", "0.02", "0.05", "0.1"])
    ax.set_xlim(min(0.0095, 0.95 * min(every)), 1.1 * max(every))
    fig.legend(*ax.get_legend_handles_labels(), loc="upper left", bbox_to_anchor=(0.075, 1.0), ncol=2, frameon=False, fontsize=style.TICK_PT, columnspacing=1.8, handlelength=2.4)
    figures.row_names(bx, range(len(keys)), keys)
    bx.axvline(1, color=style.INK, lw=style.FRAME_PT)
    bx.set(xscale="log", ylim=(len(keys) - 0.4, -0.6), xlabel="factor of ⟨n⟩ over the range")
    bx.set_xticks([1, 2, 3], ["1", "2", "3"])
    for q in (ax, bx):
        q.xaxis.set_minor_formatter(style.plt.NullFormatter())
    style.panel(ax, "a", x=-0.10, y=1.03)
    style.panel(bx, "b", x=-0.05, y=1.03)
    figures.save(fig, IMAGES, "fig5_optimized", [os.path.join(RESULTS, "optimized.json")])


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
    figures.save(fig, IMAGES, "fig6_drives", [os.path.join(RESULTS, "drives.json"), os.path.join(RESULTS, "now.json")])


FIGURES = {"fig6_drives": (drives_figure, ("drives", "now")), "fig5_optimized": (optimized_figure, ("optimized",)), "fig1_knobs": (knobs_figure, ("knobs",)), "fig2_resonances": (resonances_figure, ("knobs",)), "fig3_tuning": (tuning_figure, ("tuning", "knobs")), "fig4_apparatus": (apparatus_figure, ("apparatus",))}


# the numbers of the pages ---------------------------------------------------------------------------------------------------------------------
TAG = {"D2 tone": "tone", "D2 stretched": "stretched"}
KEY = {"laser frequency": "nu", "laser power": "P", "first drive, frequency": "f1", "first drive, power": "P1", "second drive, frequency": "f2", "second drive, power": "P2", "field along the fiber": "B"}
two = lambda x: "%.*f" % (2 if x >= 0.095 else 3 if x >= 0.0095 else 4, x)          # two significant digits


AOM_KEYS = ("eq_aom", "eq_d2_stretched_eom_pure", "eq_d2_stretched_eom_20", "eq_d2_stretched_eom_10", "fair_aom_from", "fair_aom_to")          # of the section on the AOM of the returned beam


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
    v = {"step_%d" % i: "%.0f" % step for i, (_, step) in enumerate(run.SCANS)}
    v["same_dB"] = "%.0f" % pages.same_purity_dB(os.path.dirname(os.path.dirname(HERE)))
    v.update(rise="%.0f" % (100 * (RISE - 1)), count="%d" % run.COUNT, tune_count="%d" % run.TUNE_COUNT, draws="%d" % run.DRAWS, atoms="%d" % run.ATOMS)
    for name, tag in TAG.items():
        q = d["knobs"]["clouds"][name]
        for knob, key in KEY.items():
            for side, value in zip(("low", "high"), tolerance(q, knob)):
                v["%s_%s_%s" % (key, side, tag)] = pages.signed(value, 0 if abs(value) >= 9.5 else 1) if value is not None else "none"
        v["base_" + tag] = two(q["base"]["n_window"])
        for knob, unit in (("laser frequency", 1.0), ("laser power", 1.0), ("first drive, frequency", 1.0), ("field along the fiber", 1.0)):          # what one unit of a knob moves
            a, b = resonances(name, {knob: unit})
            v["dark_%s_%s" % (KEY[knob], tag)], v["narrow_%s_%s" % (KEY[knob], tag)] = pages.signed(a, 1), pages.signed(b, 1)
        better = curve(q, "laser frequency")
        v["better_" + tag], v["better_err_" + tag] = "%.0f" % (100 * (1 - better[1][list(better[0]).index(2.0)])), "%.0f" % (100 * better[2][list(better[0]).index(2.0)])
        nu, P = resonances(name, {"laser frequency": 1.0}), resonances(name, {"laser power": 1.0})
        v["by_P_" + tag], v["by_f1_" + tag] = pages.signed(-nu[1] / P[1], 1), pages.signed(-(nu[0] - nu[1] / P[1] * P[0]), 1)          # the power and the first drive that undo 1 MHz of the laser
        if "tuning" in d:
            q = d["tuning"]["clouds"][name]
            v["start_" + tag], v["end_" + tag], v["two_" + tag] = two(q["scans"][0]["n"][2]), two(q["n"]), two(q["scans"][2]["n"][2])
            v["found_nu_" + tag] = pages.signed(q["scans"][-1]["found"], 1)
            v.update({"start_" + KEY[k]: pages.signed(e, 0) for k, e in run.ERRORS.items()})
        if "apparatus" in d:
            for group, case, key in (("clouds", "held", "held"), ("clouds", "set_again", "set_again"), ("coupled", "set_again", "coupled")):
                v.update({"%s_%s_%s" % (k, key, tag): two(a) for k, a in zip(("median", "low", "high"), spread(d["apparatus"][group][name], case))})
            n0, c, rms = law(d, name)
            v.update({"law_n0_" + tag: two(n0), "law_rms_" + tag: "%.0f" % (100 * rms)})
            v.update({"law_%d_%s" % (i, tag): pages.signed(c[k], 2) for i, (k, _, _) in enumerate(PROPERTIES) if k in c})
            v.update({"factor_%d_%s" % (i, tag): "%.1f" % np.exp(c[k] * (ends[1] - ends[0])) for i, (k, _, ends) in enumerate(PROPERTIES) if k in c})
    if "apparatus" in d:
        both = [a["set_again"]["n_window"] / b["set_again"]["n_window"] for a, b in zip(*(d["apparatus"]["clouds"][n] for n in ("D2 tone", "D2 stretched")))]          # the same apparatus
        v.update(ratio="%.0f" % np.median(both), ratio_low="%.1f" % min(both), ratio_high="%.0f" % max(both))
        v["median_error"] = "%.0f" % (100 * max(median_error([r["set_again"]["n_window"] for r in rows]) for rows in d["apparatus"]["clouds"].values()))
    if "scatter" in d:                                         # the stretched pair in a field that scatters more, beside the clock pair in the same apparatus
        v["sd_study"] = "%.0f" % d["apparatus"]["field_sd_mG"]["D2 stretched"]
        for row in d["scatter"]["rows"]:
            n = [r["set_again"]["n_window"] for r in row["clouds"]]
            v["median_sd%g" % row["field_sd_mG"]] = two(float(np.median(n)))
            v["warmer_sd%g" % row["field_sd_mG"]] = "%d" % sum(a > b["set_again"]["n_window"] for a, b in zip(n, d["apparatus"]["clouds"]["D2 tone"]))
    if "impure" in d:                                              # both pairs in light of any purity
        rows = impure_rows(d)
        dB, clock = rows["D2 clock", 50.0]
        low, high = dB < 20, dB >= 20
        for key, k in ((("D2 clock", 50.0), "clock"), (("D2 stretched", 10.0), "s10"), (("D2 stretched", 20.0), "s20")):
            n = rows[key][1]
            v.update({"imp_" + k: two(np.median(n)), "imp_low_" + k: two(np.median(n[low])), "imp_high_" + k: two(np.median(n[high])), "imp_from_" + k: two(np.quantile(n, 0.16)), "imp_to_" + k: two(np.quantile(n, 0.84))})
            if k != "clock":
                v.update({"imp_ratio_" + k: "%.1f" % np.median(clock / n), "imp_ratio_low_" + k: "%.1f" % np.median((clock / n)[low]), "imp_ratio_high_" + k: "%.1f" % np.median((clock / n)[high]), "imp_warmer_" + k: "%d" % np.sum(n > clock)})
        v["imp_count_low"] = "%d" % low.sum()
    if "87 D2 stretched, EOM" in d.get("optimized", {}).get("clouds", {}):          # the second minimum of the stretched pair in the light of one EOM, in a weaker field: its range (G), and in how many apparatus it is the lower one
        low = [r for r in d["optimized"]["clouds"]["87 D2 stretched, EOM"].values() if r["y"][7] < 10]          # there the weak line of the EOM lies below its transition, at 50 G about 40 MHz above it
        v.update(low_count="%d" % len(low), low_weak="%d" % sum(r["R"] < 0.25 for r in low), low_from="%.0f" % min(abs(r["y"][5]) for r in low), low_to="%.0f" % max(abs(r["y"][5]) for r in low))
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
                factor, part = searched_law(d, name)
                again = picked_again(d, name)
                v["opt_part_error_" + key] = "%.0f" % (100 * max(np.std([p[k] for _, p in again]) for k in part))
                even = [100 * part[k] for k, _, _ in PROPERTIES[:4] if k in part]          # the shares of the returned light, the light in LP02, the partners and the impurity
                v.update({"opt_even_lo_" + key: "%.0f" % min(even), "opt_even_hi_" + key: "%.0f" % max(even)})
                for i, (k, _, _) in enumerate(PROPERTIES[:-1]):
                    if k in factor:
                        v.update({"opt_factor_%d_%s" % (i, key): "%.1f" % factor[k], "opt_part_%d_%s" % (i, key): "%.0f" % (100 * part[k])})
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
        for q, key, names in zip(d["impure"]["rows"], ("clock", "s10", "s20"), (("dB", "R", "share"), ("dB", "field_mG", "partners"), ("dB", "field_mG", "partners"))):          # what follows ln <n> of each pair
            log = np.log([c["set_again"]["n_window"] for c in q["clouds"]])
            v.update({"imp_corr_%s_%s" % (key, name): ("%+.1f" % np.corrcoef(np.abs([c[name] for c in q["clouds"]]), log)[0, 1]).replace("-", "−") for name in names})
    if "pulses" in d:                                             # the Raman pulses in the same apparatus
        rows = [r for part in d["pulses"].values() for q in part.values() for r in q.values()]
        v.update(pulses_atoms="1,100", pulses_finer="%.0f" % (100 * np.quantile([abs(r["finer"] / r["estimate"] - 1) for r in rows], 0.9)))
    if "elsewhere_pulses" in d:                                   # searches of the pulses from random settings: their numbers, and how far the lowest end lies below the settings of the stage pulses
        rows = d["elsewhere_pulses"]["rows"]
        v.update(anywhere_look="%d" % d["elsewhere_pulses"]["look"], anywhere_cases="%d" % len(rows), anywhere_searches="%d" % sum(len(r["ends"]) for r in rows),
                 anywhere_most="%.0f" % np.ceil(100 * max(1 - min(e["n"] for e in r["ends"]) / r["known"] for r in rows)))
    return v


def law_block(d):
    """Table 24.2"""
    symbols = ("c_R", "c_s, per percent in LP₀₂", "c_p, per partner", "c_ε, per percent of the wrong polarization", "c_T", "c_B")
    fits = [law(d, n) for n in ("D2 tone", "D2 stretched")]
    base = [n0 * np.exp(-sum(c.get(k, 0.0) * ends[0] for k, _, ends in PROPERTIES)) * np.exp(-c["temperature"]) for n0, c, _ in fits]          # n_0 of Eq. (24.3), whose T_r starts from zero
    lines = ["| Coefficient | clock pair | stretched pair |", "|---|---|---|", "| n₀ | %s |" % " | ".join(two(b) for b in base)]
    lines += ["| %s | %s |" % (t, " | ".join(pages.signed(c[k], 2) if k in c else "none" for _, c, _ in fits)) for t, (k, _, _) in zip(symbols, PROPERTIES)]
    return "\n".join(lines + ["| rms of the fit | %s |" % " | ".join("%.0f percent" % (100 * r) for _, _, r in fits)])


def page_content():
    d = load("knobs", "tuning", "apparatus", "scatter", "impure", "optimized", "single", "now", "drives", "shielded", "pulses", "elsewhere_pulses")
    values = page_values(d)
    return pages.restrict(HERE, {"README.md": (dict(nav=pages.nav_block(HERE, "README.md")), values),
                                 "APPENDIX.md": (dict(nav=pages.nav_block(HERE, "APPENDIX.md"), contents=pages.contents_block(os.path.join(HERE, "APPENDIX.md")), law=law_block(d)), values),
                                 "VALIDATION.md": (dict(nav=pages.nav_block(HERE, "VALIDATION.md")), values)})


if __name__ == "__main__":
    d = load("knobs", "tuning", "apparatus", "scatter", "impure", "optimized", "single", "now", "drives", "shielded", "pulses", "elsewhere_pulses")
    for name, (draw, needs) in FIGURES.items():
        if (not sys.argv[1:] or name in sys.argv[1:]) and all(k in d for k in needs):
            draw(d)
    if not sys.argv[1:]:
        pages.sync_all(HERE, page_content())
