"""The figures of chapter 27 and the generated parts of its pages, all from the files in results/ that run.py writes:

    python plots.py

Fig. 27.1 (images/fig1_states.png): the rates at which the light excites the eight ground states across the core.
Fig. 27.2 (images/fig2_resonances.png): the two-photon detunings of the other pairs of tones and sublevels.
Fig. 27.3 (images/fig3_second.png): the second dark state of the stretched pair on the D2 line in impure light, and its clouds.
Fig. 27.4 (images/fig4_standing.png): atoms at rest and moving clouds in a standing wave of the control.

The numbers that the pages quote are page_values(), written into their markers by core.pages.sync_all.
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
from core import clouds as CL, constants as k, figures, optimize as O, pages, style          # noqa: E402
import run                                                         # noqa: E402

CHAPTER = 27
IMAGES = os.path.join(HERE, "images")
RESULTS = run.RESULTS
NAMES = {"D2 tone": "D2 line, clock pair, second EOM tone", "D1": "D1 line, clock pair, no pump", "D2 stretched": "D2 line, stretched pair", "D1 stretched": "D1 line, stretched pair"}
SHORT = {"D2 tone": "D2 line, clock pair", "D1": "D1 line, clock pair", "D2 stretched": "D2 line, stretched pair", "D1 stretched": "D1 line, stretched pair"}
LOOK = {"D2 tone": dict(color=style.COLOR["D2 line"], marker="s", mfc="white", ls=style.DASHED), "D1": dict(color=style.INK, marker="D", mfc="white", ls=style.DASHED),
        "D2 stretched": dict(color=style.COLOR["D2 line"], marker="s"), "D1 stretched": dict(color=style.OKABE_ITO["vermilion"], marker="o")}
TAG = {"D2 tone": "d2_tone", "D1": "d1", "D1 stretched": "d1_stretched", "D2 stretched": "d2_stretched"}
COLORS = {g: (label, color) for g, label, color in figures.SUBLEVEL_COLORS}
two = pages.plain


def load(*names):
    return {n: O.load(RESULTS, n + ".json") for n in names if os.path.exists(os.path.join(RESULTS, n + ".json"))}


def curves(d, name):
    """the rate (1/s) of the state with the largest share of each ground sublevel, against the distance from the axis"""
    q, sublevels = d["states"]["clouds"][name], [tuple(g) for g in d["states"]["sublevels"]]
    out = {}
    for rates, shares in zip(q["rate_per_s"], q["shares"]):
        for rate, share in zip(rates, shares):
            out.setdefault(sublevels[int(np.argmax(share))], []).append(rate)
    if any(len(v) != len(q["rate_per_s"]) for v in out.values()):
        raise ValueError("two states of one site have their largest share in the same sublevel")
    return out


def line_of(g):
    return "-" if g[0] == 1 else style.DASHED if g[1] % 2 else style.DOTTED


def states_figure(d):
    fig, axs = style.figure("two", 6.6, ncols=4, sharey=True)
    fig.subplots_adjust(left=0.078, right=0.99, bottom=0.165, top=0.74, wspace=0.07)
    r = d["states"]["r_um"]
    for ax, name, letter in zip(axs, run.CLOUDS, "abcd"):
        for g, rate in sorted(curves(d, name).items()):
            ax.plot(r, rate, color=COLORS[g][1], ls=line_of(g), lw=2.8 if g == CL.home(name) else 1.3, zorder=4 if g == CL.home(name) else 3)
        if name == "D2 stretched":
            ax.plot(r, curves(d, run.WITHOUT)[(1, -1)], color=COLORS[(1, -1)][1], lw=0.8, marker="o", ms=2.4, mfc="white", mew=0.7, markevery=2)
        ax.set(yscale="log", xlim=(0, 16), ylim=(30, 6e6), xticks=(0, 5, 10, 15), xlabel="distance from the axis (µm)")
        ax.set_title(SHORT[name], fontsize=style.LABEL_PT, pad=5)
        style.panel(ax, letter, x=0.0 if letter != "a" else -0.08, y=1.02)
    axs[0].set_ylabel("rate of excitation (1/s)")
    handles = [Line2D([], [], color=COLORS[g][1], ls=line_of(g), lw=1.3, label=COLORS[g][0]) for g in ((1, -1), (1, 0), (1, 1), (2, -2), (2, -1), (2, 0), (2, 1), (2, 2))]
    handles += [Line2D([], [], color=style.MUTED, lw=2.8, label="dark state of the pair"), Line2D([], [], color=COLORS[(1, -1)][1], lw=0.8, marker="o", ms=2.4, mfc="white", mew=0.7, label="without the weak line")]
    fig.legend(handles=handles, loc="upper center", ncol=5, frameon=False, fontsize=style.TICK_PT, columnspacing=1.8, handlelength=2.6)
    figures.save(fig, IMAGES, "fig1_states", [os.path.join(RESULTS, "states.json")])


def pairs(d, name):
    """the two-photon detunings (MHz) of the pairs of the main tones"""
    return d["resonances"]["clouds"][name]


def resonances_figure(d):
    fig, ax = style.figure("two", 4.6)
    fig.subplots_adjust(left=0.19, right=0.985, bottom=0.25, top=0.90)
    for y, name in enumerate(run.CLOUDS):
        x = np.array([q["detuning_MHz"] for q in pairs(d, name)])
        ax.plot(x, np.full(len(x), y), color=LOOK[name]["color"], marker="|", ms=9, mew=0.7, ls="none")
        ax.plot([0], [y], color=style.OKABE_ITO["reddish_purple"], marker="D", ms=4.6, ls="none", zorder=5)
    figures.row_names(ax, range(len(run.CLOUDS)), [SHORT[n] for n in run.CLOUDS])
    ax.set_xscale("symlog", linthresh=10, linscale=0.6)
    ax.set(xlim=(-3000, 3000), ylim=(len(run.CLOUDS) - 0.5, -0.5), xlabel="two-photon detuning (MHz)")
    ticks = (-1000, -100, -10, 0, 10, 100, 1000)
    ax.set_xticks(ticks, [str(t).replace("-", "−") for t in ticks])
    fig.legend(handles=[Line2D([], [], color=style.OKABE_ITO["reddish_purple"], marker="D", ms=4.6, ls="none", label="the pair, by the control and the probe"),
                        Line2D([], [], color=style.MUTED, marker="|", ms=9, mew=0.7, ls="none", label="other tones and sublevels")], loc="upper center", ncol=2, frameon=False, fontsize=style.TICK_PT)
    figures.save(fig, IMAGES, "fig2_resonances", [os.path.join(RESULTS, "resonances.json")])


PURE = 26.0                                                        # where the axis of the extinction ratio shows pure light


def in_impure_light(d):
    """the clouds of the D2 line against the extinction ratio, at the worse of two phases of the ellipse: the stretched pair as it is, without the second coherence and with the further line,
    and the clock pair at the power of its pump that is best for each ratio. Each is a list of abscissas, rows and a look"""
    clock, pair = pages.purity_clouds(os.path.dirname(os.path.dirname(HERE)))
    worse = lambda rows: max(rows, key=lambda r: r["n_window"])
    here = lambda case, rabi, dB: [q["cloud"] for q in d["impure"]["clouds"] if (q["case"], q["rabi_MHz"], q["dB"]) == (case, rabi, dB)]
    pure = next(r["clouds"]["D2 stretched"] for r in O.load(os.path.join(os.path.dirname(HERE), "22_trapping_wavelength", "results"), "held.json")["rows"] if r["wavelength_nm"] == 1064.0)
    color = style.COLOR["D2 line"]
    as_is = {None: pure, **{dB: worse(here(run.CASES[0], run.FURTHER[3], dB) or pair[dB]) for dB in (20.0, 15.0, 10.0)}}
    lined = {dB: worse(q) for dB in (None, 20.0, 15.0, 10.0) for q in [here(run.CASES[2], run.STRONG_MHZ, dB)] if q}
    test = {dB: worse(here(run.CASES[1], run.FURTHER[3], dB)) for dB in run.PURITIES_DB}
    best = {dB: min(clock[dB], key=lambda r: r["n_window"]) for dB in (None, 20.0, 15.0, 10.0)}
    return [([PURE if dB is None else dB for dB in q], list(q.values()), look) for q, look in (
        (as_is, dict(color=color, marker="s", ls="-", label="stretched pair")), (test, dict(color=color, marker="^", mfc="white", ls="none", label="without the second coherence")),
        (lined, dict(color=color, marker="D", ls=style.DOTTED, label="with a further weak line")), (best, dict(color=style.INK, marker="s", mfc="white", ls=style.DASHED, label="clock pair, second EOM tone")))]


def second_figure(d):
    fig, (ax, bx) = style.figure("two", 6.6, ncols=2, width_ratios=(1, 1.15))
    fig.subplots_adjust(left=0.08, right=0.985, bottom=0.17, top=0.79, wspace=0.24)
    r, sublevels, color = d["states"]["r_um"], [tuple(g) for g in d["states"]["sublevels"]], COLORS[(1, 0)][1]
    k = sublevels.index((1, 0))

    def rate(q):
        """the rate of the state with the largest share of |1,0>"""
        return [rates[int(np.argmax([s[k] for s in shares]))] for rates, shares in zip(q["rate_per_s"], q["shares"])]
    ax.plot(r, rate(d["states"]["clouds"]["D2 stretched"]), color=color, lw=2.4, label="pure light")
    for dB, ls in ((20.0, style.DASHED), (15.0, style.DOTTED)):
        for further, lw in ((False, 1.5), (True, 0.8)):
            q = next(s for s in d["impure"]["states"] if (s["dB"], s["phase"], s["further"]) == (dB, 0.0, further))
            ax.plot(r, rate(q), color=color if not further else style.INK, lw=lw, ls=ls, label="%.0f dB%s" % (dB, ", further line" if further else ""))
    ax.set(yscale="log", xlim=(0, 16), ylim=(1e3, 3e5), xticks=(0, 5, 10, 15), xlabel="distance from the axis (µm)", ylabel="rate of excitation (1/s)")
    for x, rows, look in in_impure_light(d):
        bx.errorbar(x, [r["n_window"] for r in rows], yerr=[r["sem_window"] for r in rows], ms=4.4, lw=1.2, elinewidth=0.8, **look)
    bx.set(yscale="log", ylim=(0.008, 0.8), xlim=(27.2, 9.0), xlabel="extinction ratio (dB)", ylabel="⟨n⟩ from 7 to 10 ms")
    bx.set_xticks([PURE, 20, 15, 10], ["pure", "20", "15", "10"])
    bx.set_yticks([0.01, 0.03, 0.1, 0.3], ["0.01", "0.03", "0.1", "0.3"])
    bx.yaxis.set_minor_formatter(style.plt.NullFormatter())
    fig.legend(*ax.get_legend_handles_labels(), loc="upper left", bbox_to_anchor=(0.05, 1.0), ncol=2, frameon=False, fontsize=style.TEXT_MIN_PT, columnspacing=1.4, handlelength=2.6)
    fig.legend(*bx.get_legend_handles_labels(), loc="upper right", bbox_to_anchor=(0.99, 1.0), ncol=1, frameon=False, fontsize=style.TEXT_MIN_PT, handlelength=2.6)
    for a, letter in ((ax, "a"), (bx, "b")):
        style.panel(a, letter, x=-0.09, y=1.03)
    figures.save(fig, IMAGES, "fig3_second", [os.path.join(RESULTS, n) for n in ("states.json", "impure.json")])


def standing_figure(d):
    fig, (ax, bx) = style.figure("two", 6.6, ncols=2)
    fig.subplots_adjust(left=0.08, right=0.985, bottom=0.17, top=0.79, wspace=0.24)
    q = d["rest"]
    phase = np.append(q["phase"], 2 * np.pi) / np.pi
    for name in run.CLOUDS:
        n = q["clouds"][name][1]
        look = dict(LOOK[name], marker=None)
        ax.plot(phase, np.append(n["n"], n["n"][0]), lw=1.4, **look)
        rows = d["standing"]["clouds"][name]
        x = [3e-4] + [r["share"] for r in rows[1:]]
        bx.errorbar(100 * np.array(x), [r["n_window"] for r in rows], yerr=[r["sem_window"] for r in rows], lw=1.2, ms=4.2, elinewidth=0.8, label=NAMES[name], **LOOK[name])
    ax.set(yscale="log", xlim=(0, 2), ylim=(0.002, 0.3), xticks=(0, 0.5, 1, 1.5, 2), xlabel="phase of the standing wave at the site (π)", ylabel="⟨n⟩ at rest, at %.0f µm" % q["r_um"][1])
    bx.set(xscale="log", yscale="log", xlim=(0.02, 4.5), ylim=(0.008, 0.4), xlabel="power of the control that runs back (%)", ylabel="⟨n⟩ from 7 to 10 ms")
    bx.set_xticks([0.03, 0.1, 0.3, 1, 3], ["0", "0.1", "0.3", "1", "3"])
    bx.set_yticks([0.01, 0.02, 0.05, 0.1], ["0.01", "0.02", "0.05", "0.1"])
    ax.set_yticks([0.01, 0.1], ["0.01", "0.1"])
    for a in (bx.xaxis, bx.yaxis, ax.yaxis):
        a.set_minor_formatter(style.plt.NullFormatter())
    fig.legend(*bx.get_legend_handles_labels(), loc="upper center", ncol=2, frameon=False, fontsize=style.TICK_PT, columnspacing=1.8, handlelength=2.6)
    for a, letter in ((ax, "a"), (bx, "b")):
        style.panel(a, letter, x=-0.09, y=1.03)
    figures.save(fig, IMAGES, "fig4_standing", [os.path.join(RESULTS, n) for n in ("rest.json", "standing.json")])


FIGURES = {"fig1_states": (states_figure, ("states",)), "fig2_resonances": (resonances_figure, ("resonances",)), "fig3_second": (second_figure, ("states", "impure")), "fig4_standing": (standing_figure, ("rest", "standing"))}

# the numbers of the pages ---------------------------------------------------------------------------------------------------------------------
def page_values(d):
    v = dict(count="{:,}".format(run.COUNT), phases="%d" % run.PHASES)
    big = lambda x: "{:,.0f}".format(float("%.2g" % x))
    for name in run.CLOUDS:
        c, tag = curves(d, name), TAG[name]
        home = CL.home(name)
        others = {g: rate for g, rate in c.items() if g != home}
        slowest = min(others, key=lambda g: min(others[g]))
        v.update({"dark_" + tag: big(c[home][0]), "next_" + tag: big(min(others[slowest])), "next_most_" + tag: big(max(others[slowest])), "next_ms_" + tag: "%.1f" % (1e3 / min(others[slowest]))})
        near = min(pairs(d, name), key=lambda q: abs(q["detuning_MHz"]))
        v["near_" + tag] = "%.0f" % abs(near["detuning_MHz"])
    q = {name: d["resonances"]["beats"][name] for name in ("D2 stretched", "D1 stretched")}
    v.update(beat_f="%.0f" % max(b["f_MHz"] for b in q.values()), beat_shift=two(max(abs(b["shift_MHz"]["2,+1"]) for b in q.values())), beat_phase="%.0e" % max(b["phase_rad"] for b in q.values()))
    bare = curves(d, run.WITHOUT)[(1, -1)]
    B_G = abs(CL.design("D2 stretched")[6])
    x = 2 * k.MU_B_MHZ_PER_G * B_G / k.GROUND_HFS_MHZ
    v.update(second_MHz=two(abs(d["states"]["second_MHz"])), quadratic=two(k.GROUND_HFS_MHZ * x ** 2 / 8))
    v.update(bare_axis=big(bare[0]), bare_least=big(min(bare)), bare_ms="%.0f" % (1e3 / min(bare)), empty_least=big(min(curves(d, "D2 stretched")[(1, -1)])))
    if "impure" in d:
        for q in (q for q in d["impure"]["clouds"] if q["rabi_MHz"] != run.FURTHER[3]):
            v["further_%s_%g_%g" % ("pure" if q["dB"] is None else "%g" % q["dB"], q["phase"], q["rabi_MHz"])] = two(q["cloud"]["n_window"])
        for q in (q for q in d["impure"]["clouds"] if q["rabi_MHz"] == run.FURTHER[3]):
            v["impure_%g_%g_%d" % (q["dB"], q["phase"], run.CASES.index(q["case"]))] = two(q["cloud"]["n_window"])
            v["share_%g_%g_%d" % (q["dB"], q["phase"], run.CASES.index(q["case"]))] = two(100 * q["cloud"]["ground"]["1,+0"]["pop"])
        for tag, (x, rows, _) in zip(("pair", "test", "line", "clock"), in_impure_light(d)):          # the points of Fig. 27.3b, the worse of the two phases
            v.update({"%s_%s" % (tag, "pure" if dB == PURE else "%g" % dB): two(r["n_window"]) for dB, r in zip(x, rows)})
        i, at = [tuple(g) for g in d["states"]["sublevels"]].index((1, 0)), d["states"]["r_um"].index(8.0)
        rate = lambda q: q["rate_per_s"][at][int(np.argmax([s[i] for s in q["shares"][at]]))]
        v["second_pure"] = big(rate(d["states"]["clouds"]["D2 stretched"]))
        for q in d["impure"]["states"]:
            v["second_%g_%g_%d" % (q["dB"], q["phase"], q["further"])] = big(rate(q))
    if "other" in d:
        at = d["other"]["r_um"].index(8.0)
        rates = {q["dB"]: [] for q in d["other"]["rows"]}
        for q in d["other"]["rows"]:
            rates[q["dB"]].append(q["rate_per_s"][at])
        v.update(d1_pure=big(rates[None][0]), d1_15=big(min(rates[15.0])))
    if "standing" in d:
        for name, rows in d["standing"]["clouds"].items():
            for r in rows:
                v["standing_%g_%s" % (100 * r["share"], TAG[name])] = two(r["n_window"])
        change = lambda share: max(abs(next(r for r in rows if r["share"] == share)["n_window"] / rows[0]["n_window"] - 1) for rows in d["standing"]["clouds"].values())
        v.update({"most_%g" % (100 * s): "%.0f" % np.ceil(100 * change(s)) for s in run.SHARES}, wave="%.0f" % (200 * run.SHARES[2] ** 0.5))
        q = d["standing"]["clouds"]["D1 stretched"][0]["ground"]
        v["share_1m1"] = "%.1f" % (100 * q["1,-1"]["pop"])
    if "rest" in d:
        for name, rows in d["rest"]["clouds"].items():
            v.update({"rest_lo_" + TAG[name]: two(min(rows[1]["n"])), "rest_hi_" + TAG[name]: two(max(rows[1]["n"])), "rest_" + TAG[name]: two(rows[1]["without"])})
        v["rest_share"] = "%.0f" % (100 * d["rest"]["share"])
    if "scaled" in d:
        at, half = d["rest"]["r_um"].index(d["scaled"]["r_um"]), len(d["rest"]["phase"]) // 2
        v["scaled_most"] = "%.0f" % np.ceil(100 * max(abs(a / b - 1) for name, n in d["scaled"]["clouds"].items() for a, b in zip(n, (d["rest"]["clouds"][name][at]["n"][0], d["rest"]["clouds"][name][at]["n"][half]))))
    own = os.path.join(os.path.dirname(HERE), "17_stretched_pair", "results")
    if os.path.exists(os.path.join(own, "own.json")):              # the settings of 50 G searched for impure light
        v["own_pair_10"] = pages.plain(next(r["n_window"] for r in O.load(own, "own.json")["pairs"]["D2 stretched"] if r["extinction_dB"] == 10.0))
    return v


def page_content():
    d = load("states", "resonances", "standing", "rest", "impure", "other", "scaled")
    values = page_values(d)
    contents = lambda page: pages.contents_block(os.path.join(HERE, page))
    return pages.restrict(HERE, {"README.md": (dict(nav=pages.nav_block(HERE, "README.md")), values),
                                 "APPENDIX.md": (dict(nav=pages.nav_block(HERE, "APPENDIX.md"), contents=contents("APPENDIX.md")), values),
                                 "VALIDATION.md": (dict(nav=pages.nav_block(HERE, "VALIDATION.md"), contents=contents("VALIDATION.md")), values)})


if __name__ == "__main__":
    d = load("states", "resonances", "standing", "rest", "impure", "other", "scaled")
    for name, (draw, needs) in FIGURES.items():
        if (not sys.argv[1:] or name in sys.argv[1:]) and all(k in d for k in needs):
            draw(d)
    if not sys.argv[1:]:
        pages.sync_all(HERE, page_content())
