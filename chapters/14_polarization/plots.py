"""The figures of chapter 14 and the generated parts of its pages, all from the files in results/ that run.py writes:

    python plots.py

Fig. 14.1 (images/fig1_paths.png): the opposite components of the tones on the D2 line, and how fast they excite the dark state in every cloud at 20 dB.
Fig. 14.2 (images/fig2_pump.png): <n> of the pumped clouds against the extinction ratio of the light, for each power of the pump.
Fig. 14.3 (images/fig3_configurations.png): <n> of every configuration against the extinction ratio, the pumped ones at the best power of the pump.
Fig. 14.4 (images/fig4_further.png): the further Lambda system of the impure probe, and its effect on one atom on the axis against the field.
Fig. 14.5 (images/fig5_field.png): <n> of the pumped clouds against the field along the fiber, with pure light and at the extinction ratio of run.FIELD_DB.
Fig. 14.6 (images/fig6_alike.png): every configuration with all its settings optimized at each extinction ratio.
Fig. V14.1 (images/figV1_axis.png): <n> of one atom on the axis with the two components of each tone coherent, and with the opposite one as a further incoherent tone.
Fig. V14.2 (images/figV2_angles.png): <n> of the same atom over the angles of the two ellipses.
Fig. V14.3 (images/figV3_waves.png): <n> against the time of clouds whose whole motion is a wave function, and on classical orbits across the core.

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
from core import cloud, curves, d1, figures, optimize as O, pages, places, pumping as PU, style        # noqa: E402
import run                                                         # noqa: E402

CHAPTER = 14
IMAGES = os.path.join(HERE, "images")
RESULTS = run.RESULTS
INK = {"D1": style.COLOR["master equation"], "D2": style.COLOR["D2 line"]}
NAMES = {"D1 tone": "D1 line, second EOM tone", "D1 laser": "D1 line, 780 nm pump laser", "D2 tone": "D2 line, second EOM tone",
         "D1": "D1 line, no pump, low field", "D1 high": "D1 line, no pump, high field", "D2 low": "D2 line, no pump, low field",
         "D2 high": "D2 line, no pump, high field"}
ORDERED = ("D2 tone", "D1 laser", "D1 tone")                       # the pumped clouds, the design to build now first
B_CLOCK = run.FIELDS_G[1]
PURE_AT = 35.0                                                     # where a figure draws the pure polarization on its axis in decibels
DASHES = ("-", (0, (5, 1.5)), (0, (3, 1.2)), (0, (1.5, 1.2)), (0, (0.8, 1.4)))
MARKERS = "osD^v"
minus = lambda text: str(text).replace("-", "−")
sci, two_figures = pages.sci, pages.two_figures
pm = lambda v, e: "%.2f ± %.2f" % (v, e) if v >= 0.1 else "(%.1f ± %.1f) × 10⁻²" % (100 * v, 100 * e)


def load(*names):
    return {n: O.load(RESULTS, n + ".json") for n in names if os.path.exists(os.path.join(RESULTS, n + ".json"))}


at_db = lambda db: PURE_AT if db is None else db
ratio_text = lambda db: "pure" if db is None else "%g dB" % db


def ratio_axis(ax):
    ax.set(xlabel="extinction ratio (dB)", xlim=(8.5, 36.5))
    ax.set_xticks([10, 15, 20, 25, 30, PURE_AT], ["10", "15", "20", "25", "30", "pure"])


def decimals(ax, *values):
    """a logarithmic axis of <n> with the values given as its labels"""
    ax.set_yscale("log")
    ax.yaxis.set_major_locator(style.plt.FixedLocator(values))
    ax.yaxis.set_major_formatter(style.plt.FixedFormatter(["%g" % v for v in values]))
    ax.yaxis.set_minor_formatter(style.plt.NullFormatter())


# the figures ---------------------------------------------------------------------------------------------------------------------------------
def pump_figure(d):
    fig, axs = style.figure("two", 7.2, ncols=3, sharey=True)
    fig.subplots_adjust(left=0.08, right=0.98, bottom=0.17, top=0.82, wspace=0.07)
    steps = max(run.POWERS.values(), key=len)
    for ax, name, letter in zip(axs, ORDERED, "abc"):
        for k, step in enumerate(run.POWERS[name]):
            r = [q for q in d["pump"]["lines"][name] if q["power_step"] == step]
            ax.errorbar([at_db(q["extinction_dB"]) for q in r], [q["n_window"] for q in r], yerr=[q["sem_window"] for q in r], color=INK[name[:2]], ls=DASHES[k], marker=MARKERS[k],
                        mfc="white" if k else INK[name[:2]], ms=3.6, lw=1.0, capsize=1.5)
        ax.set(title=NAMES[name])
        decimals(ax, 0.02, 0.05, 0.1, 0.2, 0.5)
        ratio_axis(ax)
        style.panel(ax, letter, y=1.04)
    axs[0].set_ylabel("⟨n⟩ from 7 to 10 ms")
    fig.legend([Line2D([], [], color=style.INK, ls=DASHES[k], marker=MARKERS[k], mfc="white" if k else style.INK, ms=3.6, lw=1.0) for k in range(len(steps))],
               ["full power of the pump" if s == 0 else "1/%s of it" % two_figures(10 ** (-2 * s)) for s in steps], loc="upper left", ncol=5, bbox_to_anchor=(0.06, 1.0))
    figures.save(fig, IMAGES, "fig2_pump", [os.path.join(RESULTS, "pump.json")])


def best(d, name):
    """{extinction ratio: the row of the map with the lowest mean} of a pumped cloud"""
    return pages.best_powers(d["pump"]["lines"][name])


STYLE = {"D1": dict(ls="-", marker="o"), "D1 high": dict(ls=style.DASHED, marker="^"), "D2 low": dict(ls="-", marker="o"), "D2 high": dict(ls=style.DASHED, marker="^"),
         "D1 tone": dict(ls="-", marker="s"), "D1 laser": dict(ls=style.DASHED, marker="D"), "D2 tone": dict(ls="-", marker="s")}


def configurations_figure(d):
    fig, axs = style.figure("two", 7.4, ncols=2, sharey=True)
    fig.subplots_adjust(left=0.08, right=0.985, bottom=0.16, top=0.78, wspace=0.06)
    handles = {}
    for ax, line, letter in zip(axs, ("D2", "D1"), "ab"):
        for n, q in ((n, q) for n, q in configurations(d).items() if n.startswith(line)):
            kw = dict(color=INK[line], ms=4, lw=1.0, mfc="white" if n in d["plain"]["lines"] else INK[line], **STYLE[n])
            ax.errorbar([at_db(db) for db in q], [r["n_window"] for r in q.values()], yerr=[r["sem_window"] for r in q.values()], capsize=1.5, **kw)
            handles[n] = Line2D([], [], **kw)
        ax.set(title="%s line" % line)
        decimals(ax, 0.02, 0.05, 0.1, 0.2, 0.5)
        ratio_axis(ax)
        style.panel(ax, letter, y=1.03)
    axs[0].set_ylabel("⟨n⟩ from 7 to 10 ms")
    fig.legend(list(handles.values()), [NAMES[n] for n in handles], loc="upper left", ncol=3, bbox_to_anchor=(0.06, 1.0))
    figures.save(fig, IMAGES, "fig3_configurations", [os.path.join(RESULTS, n + ".json") for n in ("plain", "pump")])


def further_rise(d):
    """{(field in G, whether the control drives |2,-1> -> |2',-2>): <n> with the returned beam at run.SEARCH_DB over <n> with pure light} of one atom on the axis"""
    n = {(r["B_G"], r["impure"], r["leg"]): r["n_10ms"] for r in d["further"]["rows"]}
    return {(B, leg): n[B, True, leg] / n[B, False, leg] for B in run.FURTHER_G for leg in (True, False)}


def further_peaks(d):
    """the fields (G) at which the narrow resonance of the further Lambda system meets the probe, where |1,-1> holds the fewest atoms, and its blue sideband, where <n> is highest"""
    q = {r["B_G"]: r for r in d["further"]["rows"] if r["impure"] and r["leg"]}
    return min(q, key=lambda B: q[B]["home"]), max(q, key=lambda B: q[B]["n_10ms"])


def further_figure(d):
    style.setup()
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, 8.0 * style.CM))
    p = PU.PumpProblem("D1", "eom")
    figures.further_scheme(fig.add_axes([0.0, 0.165, 0.37, 0.69]), p, p.settings(run.cloud("D1")))
    ax = fig.add_axes([0.63, 0.165, 0.355, 0.69])
    rise, B = further_rise(d), np.array(run.FURTHER_G)
    for leg, kw, label in ((True, dict(ls="-", marker="o"), "whole model"), (False, dict(ls=style.DASHED, marker="s", mfc="white"), "without the control on |2′,−2⟩")):
        ax.plot(B, [rise[b, leg] for b in B], color=INK["D1"], ms=2.4, lw=1.0, label=label, **kw)
    ax.axvline(B_CLOCK, color=style.LIGHT, lw=1.0, ls=":", zorder=1)
    ax.text(B_CLOCK * 1.1, 60, "clock\nfield", ha="left", va="center", linespacing=0.95, fontsize=style.TEXT_MIN_PT, color=style.MUTED)
    ax.set(xscale="log", yscale="log", xlim=(0.009, 11), ylim=(0.7, 100), xlabel="magnetic field B (G)", ylabel="⟨n⟩ at 20 dB over that of pure light")
    ax.set_xticks([0.01, 0.1, 1, 10], ["0.01", "0.1", "1", "10"])
    ax.set_yticks([1, 2, 5, 10, 20, 50], ["1", "2", "5", "10", "20", "50"])
    for B, text in zip(further_peaks(d), ("carrier", "blue\nsideband")):
        ax.annotate(text, (B, rise[B, True]), xytext=(0, 5), textcoords="offset points", ha="center", va="bottom", fontsize=style.TEXT_MIN_PT, linespacing=0.95)
    style.panel(ax, "b", x=-0.14, y=0.985)
    fig.legend(*ax.get_legend_handles_labels(), loc="upper right", bbox_to_anchor=(0.99, 1.0), ncol=2, handlelength=2.2, columnspacing=1.4, fontsize=style.TEXT_MIN_PT)
    fig.legend([Line2D([], [], color=style.tone_color("control"), lw=1.5), Line2D([], [], color=style.tone_color("probe"), lw=1.5, ls=style.DASHED)], ["control, σ⁻", "probe, σ⁺ and its σ⁻ part"],
               loc="upper left", bbox_to_anchor=(0.03, 1.0), ncol=2, handlelength=2.2, columnspacing=1.4, fontsize=style.TEXT_MIN_PT)
    figures.save(fig, IMAGES, "fig4_further", [os.path.join(RESULTS, "further.json"), os.path.join(run.CLOUDS11, "cloud.json")])


def field_figure(d):
    fig, axs = style.figure("two", 6.6, ncols=2, sharey=True)
    fig.subplots_adjust(left=0.08, right=0.98, bottom=0.18, top=0.82, wspace=0.07)
    for ax, name, letter in zip(axs, [n for n in ORDERED if n in d["field"]["lines"]], "ab"):
        for db, kw in ((None, dict(ls=style.DASHED, marker="o", mfc="white")), (run.FIELD_DB, dict(ls="-", marker="o"))):
            r = sorted((q for q in d["field"]["lines"][name] if q["extinction_dB"] == db), key=lambda q: q["B_G"])
            ax.errorbar([q["B_G"] for q in r], [q["n_window"] for q in r], yerr=[q["sem_window"] for q in r], color=INK[name[:2]], ms=4, lw=1.0, capsize=1.5, **kw)
        ax.axvline(B_CLOCK, color=style.LIGHT, lw=1.0, ls=":", zorder=1)
        ax.text(B_CLOCK + 0.4, 0.0193, "clock field", ha="left", va="bottom", fontsize=style.TEXT_MIN_PT, color=style.MUTED)
        ax.set(title=NAMES[name], xlabel="magnetic field B (G)", xlim=(0, 31), ylim=(0.0188, 0.076))
        decimals(ax, 0.02, 0.03, 0.04, 0.05, 0.06, 0.07)
        style.panel(ax, letter, y=1.04)
    axs[0].set_ylabel("⟨n⟩ from 7 to 10 ms")
    fig.legend([Line2D([], [], color=style.INK, ms=4, lw=1.0, ls=style.DASHED, marker="o", mfc="white"), Line2D([], [], color=style.INK, ms=4, lw=1.0, marker="o")],
               ["pure light", "extinction ratio of %g dB" % run.FIELD_DB], loc="upper left", ncol=2, bbox_to_anchor=(0.06, 1.0))
    figures.save(fig, IMAGES, "fig5_field", [os.path.join(RESULTS, "field.json")])


# the tables ----------------------------------------------------------------------------------------------------------------------------------
CLOUDS = tuple(n for n, _ in run.PLAIN) + tuple(run.PUMPED)


def paths(name, db=20.0, nodes=24):
    """how fast the opposite component of each tone excites the dark state of the clock pair, for atoms at rest: a list of (mean over the cloud at its start, rate on the axis,
    largest rate, its distance from the axis in um, tone, ground sublevel, excited sublevel on the axis), all rates per second, the fastest first. The dark state holds |2,+1>
    with the weight r^2 / (1 + r^2), r the ratio of the Rabi frequencies"""
    line, kind, pump_line = run.kind_of(name)
    p, x = run.problem(line, None, kind, pump_line), run.pumped(name) if name in run.PUMPED else run.cloud(name)
    s = p.settings(x)
    tones, r2 = s.tones(p.model_at(s.B_G))[0], s.ratio ** 2
    radii, weights, _ = cloud.radial_nodes("default", nodes)
    rates, state = {}, {}
    for r in [0.0, *radii]:
        site = cloud.Site(p, r)
        S0 = site.model(s).S
        for t in tones:
            S = S0 if t.line in ("", line) else d1._other(s.B_G, site.U_MHz, t.line)
            for g, w in ((d1.G1, 1 / (1 + r2)), (d1.G2, r2 / (1 + r2))):
                Om = d1.TWO_PI * 10 ** (-db / 20) * np.sqrt(site.p) * t.rabi0_MHz * np.abs(S.L[-t.q][:, S.g[g]])
                R = w * S.gamma * Om ** 2 / (S.gamma ** 2 + 2 * Om ** 2 + 4 * (d1.TWO_PI * (t.f_MHz - (S.Ee - S.Eg[S.g[g]]))) ** 2) * 1e6
                rates.setdefault((t.name, g), []).append(float(R.sum()))
                state.setdefault((t.name, g), next(e for e, j in S.ge.items() if j == int(np.argmax(R))))
    out = []
    for (tone, g), R in rates.items():
        k = int(np.argmax(R[1:]))
        out.append((float(np.dot(weights, R[1:]) / np.sum(weights)), R[0], R[1 + k], float(radii[k]), tone, g, state[tone, g]))
    return sorted(out, reverse=True)


TONES = {"dark-state pump": "pump", "pump laser": "pump", "dark-state pump, returned": "returned pump"}


PATH_TONES = ("probe", "control", "F = 1 repumper", "F = 2 repumper", "pump")
SHOWN = ("D2 tone", "D2 low", "D2 high", "D1 laser", "D1 tone", "D1", "D1 high")              # the rows of the figures, the design to build now first


def by_tone(name):
    """{tone: the rate at which its opposite component excites the dark state, as the mean over the cloud at its start}, per second"""
    out = {}
    for mean, _, _, _, tone, _, _ in paths(name):
        tone = TONES.get(tone, tone)
        if tone in PATH_TONES:
            out[tone] = out.get(tone, 0.0) + mean
    return out


def paths_figure():
    style.setup()
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, 9.0 * style.CM))
    p = PU.PumpProblem("D2", "eom", tensor="diagonal")                     # the block model, whose levels keep their names, as in Fig. 13.1
    letters = figures.opposite_scheme(fig.add_axes([0.0, 0.145, 0.40, 0.725]), p, p.settings(run.tone("D2")))
    ax = fig.add_axes([0.705, 0.135, 0.28, 0.715])
    for y, name in enumerate(SHOWN):
        rates, left = by_tone(name), 0.0
        for t in PATH_TONES:
            v = rates.get(t, 0.0)
            ax.barh([y], [v], left=left, height=0.62, fc=style.COLOR["dark-state pump"] if t == "pump" else style.tone_color(t), ec="white", lw=0.4)
            left += v
        ax.text(left + 25, y, two_figures(left), ha="left", va="center", fontsize=style.TEXT_MIN_PT)
    figures.row_names(ax, range(len(SHOWN)), [NAMES[n] for n in SHOWN])
    ax.set(xlim=(0, 1400), ylim=(len(SHOWN) - 0.45, -0.55), xlabel="excitation rate at 20 dB (s⁻¹)")
    style.panel(ax, "b", x=-0.62, y=0.985)
    handles, names = [], []
    for name, (letter, q, direction) in sorted(letters.items(), key=lambda kv: kv[1][0]):
        handles.append(Line2D([], [], color=style.tone_color(name), lw=1.5, ls="-" if direction > 0 else style.DASHED))
        names.append("%s: %s, %s part" % (letter, TONES.get(name, name), "σ⁺" if q > 0 else "σ⁻"))
    fig.legend(handles, names, loc="upper center", bbox_to_anchor=(0.5, 1.0), ncol=5, handlelength=2.0, columnspacing=1.3, fontsize=style.TEXT_MIN_PT)
    figures.save(fig, IMAGES, "fig1_paths", [os.path.join(run.CLOUDS11, "cloud.json"), os.path.join(run.CLOUDS12, "final.json"), os.path.join(run.CLOUDS13, "final.json")])


LINES = {"D2": style.COLOR["D2 line"], "D1": style.INK}
LIGHTS = {"EOM": dict(ls="-", marker="s"), "AOMs": dict(ls=style.DASHED, marker="o", mfc="white"), "laser": dict(ls=style.DOTTED, marker="D")}
SAID_LIGHT = {"EOM": "light of an EOM", "AOMs": "an AOM for each tone", "laser": "an EOM and a pump laser"}


def alike(d):
    """{(line, pair, light): {extinction ratio: row}} of the configurations with every setting optimized at each ratio"""
    out = {}
    for r in d["equal"]["rows"]:
        head, light = r["name"].split(", ")
        out.setdefault((*head.split(" "), light), {})[r["extinction_dB"]] = r
    return out


def alike_figure(d):
    """<n> of (a) the clock pair and (b) the stretched pair on both lines and with each light, against the extinction ratio, with every setting optimized at each ratio"""
    fig, axs = style.figure("two", 7.0, ncols=2, sharey=True)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.16, top=0.80, wspace=0.06)
    q, places_ = alike(d), {None: 0, 20.0: 1, 15.0: 2, 10.0: 3}
    for ax, pair, letter in zip(axs, ("clock", "stretched"), "ab"):
        ax.set_yscale("log")
        for (line, kind, light), rows in q.items():
            if kind == pair:
                x, n, e = np.array([(places_[db], r["n_window"], r["sem_window"]) for db, r in rows.items()]).T
                curves.draw(ax, x, n, e, "rising", color=LINES[line], ms=4.4, lw=1.3, **LIGHTS[light])
        ax.set(xlim=(-0.2, 3.2), ylim=(0.004, 0.12), xlabel="extinction ratio (dB)")
        ax.set_xticks(range(4), ["pure", "20", "15", "10"])
        ax.set_title("%s pair" % pair, fontsize=style.LABEL_PT, pad=4)
        style.panel(ax, letter, x=-0.02 if letter == "b" else -0.09, y=1.02)
    axs[0].set_ylabel("⟨n⟩ from 7 to 10 ms")
    axs[0].set_yticks([0.005, 0.01, 0.02, 0.05, 0.1], ["0.005", "0.01", "0.02", "0.05", "0.1"])
    axs[0].yaxis.set_minor_formatter(style.plt.NullFormatter())
    line = style.plt.Line2D
    fig.legend(handles=[line([], [], color=c, lw=1.8, label="%s line" % n) for n, c in LINES.items()] + [line([], [], color=style.MUTED, lw=1.3, ms=4.4, label=SAID_LIGHT[n], **look) for n, look in LIGHTS.items()],
               loc="upper center", ncol=5, frameon=False, fontsize=style.TICK_PT, columnspacing=1.6, handlelength=2.6)
    figures.save(fig, IMAGES, "fig6_alike", [os.path.join(RESULTS, "equal.json")])


FOLLOWED = ("D2 clock, EOM", "D2 stretched, EOM")                    # the clouds whose course fig. V14.3 shows
said_light = lambda name: "%s line, %s pair, %s" % (name.split()[0], name.split()[1].rstrip(","), {"EOM": "one EOM", "AOMs": "independent tones"}[name.split(", ")[1]])


def waves_figure(d):
    """the clouds of run.WAVES with the whole motion of every atom as a wave function in three dimensions, and the same atoms on classical orbits across the core with quantum states along the fiber: (a, b) <n> against the time for two
    of them, and (c) the ratio of both values from 7 to 10 ms for each, with the mean of all"""
    from core import waves_and_orbits as WO
    q = d["waves"]
    t, have = 1e-3 * np.array(q["times_us"]), {n: r for n, r in q["configurations"].items() if "waves" in r}
    shown = [n for n in FOLLOWED if n in have]
    shown_at = np.array([k for k, v in enumerate(t) if v < 7 or abs(v - round(v)) < 1e-6])          # of the window from 7 to 10 ms every millisecond
    tall = max(0.36 * len(have) + 3.4, 6.6)
    fig, axs = style.figure("two", tall, ncols=3, gridspec_kw=dict(width_ratios=(0.85, 0.85, 1.3)))
    fig.subplots_adjust(left=0.085, right=0.985, bottom=1.25 / tall, top=1 - 1.12 / tall, wspace=0.08)
    for k, (ax, name) in enumerate(zip(axs, shown)):
        r, color = have[name], style.OKABE_ITO["blue"] if "clock" in name else style.OKABE_ITO["vermilion"]
        ax.set(xscale="log", yscale="log")
        for key, look in (("orbits", dict(ls="-", marker="s", mfc="white", ms=3.6, lw=1.3)), ("waves", dict(ls=style.DASHED, marker="o", ms=4.0, lw=1.0))):
            n, e = np.array(r[key]["n"])[shown_at], np.array(r[key]["sem"])[shown_at]
            curves.draw(ax, t[shown_at], n, np.minimum(e, 0.9 * n), "falling", color=color, **look)
        ax.set(xlim=(0.17, 12), ylim=(0.002, 5), xlabel="time (ms)")
        ax.set_xticks([0.2, 1, 3, 10], ["0.2", "1", "3", "10"])
        ax.xaxis.set_minor_formatter(style.plt.NullFormatter())
        ax.set_title(said_light(name), fontsize=style.TICK_PT, pad=4)
        if k:
            ax.set_yticklabels([])
        style.panel(ax, "ab"[k], x=-0.02 if k else -0.12, y=1.02)
    axs[0].set_ylabel("⟨n⟩")
    ax = axs[2]
    box = ax.get_position()
    ax.set_position([box.x0 + 0.205, box.y0, box.width - 0.205, box.height])          # room for the names
    m, e, _ = WO.together(have.values())
    ax.axvspan(m - e, m + e, color=style.LIGHT, alpha=0.8, lw=0, zorder=0)
    ax.axvline(1, color=style.INK, lw=style.FRAME_PT, zorder=1)
    for k, (name, r) in enumerate(have.items()):
        color = style.OKABE_ITO["blue"] if "clock" in name else style.OKABE_ITO["vermilion"]
        ax.errorbar([r["ratio"]], [k], xerr=[r["ratio_error"]], ls="none", marker="o", ms=4.0, color=color, elinewidth=1.0, zorder=3)
    figures.row_names(ax, range(len(have)), [r["name"].replace("AOMs", "two EOMs").replace(", EOM", ", one EOM") + ("" if r["extinction_dB"] is None else ", %g dB" % r["extinction_dB"]) for r in have.values()])
    ax.set(ylim=(len(have) - 0.5, -0.5), xlim=(0.35, 1.65), xlabel="ratio of the two ⟨n⟩")
    style.panel(ax, "c", x=-0.05, y=1.02)
    fig.legend(handles=[Line2D([], [], color=style.MUTED, lw=1.0, ls=style.DASHED, marker="o", ms=4.0, label="wave functions in three dimensions"), Line2D([], [], color=style.MUTED, lw=1.3, marker="s", mfc="white", ms=3.6, label="classical orbits across the core")],
               loc="upper center", ncol=2, frameon=False, fontsize=style.TICK_PT, columnspacing=1.8, handlelength=2.6)
    figures.save(fig, IMAGES, "figV3_waves", [os.path.join(RESULTS, "waves.json")])


def _axis_names():
    short = {"no pump, near zero field": "no pump, low field", "no pump, high field": "no pump, high field", "second tone, clock field": "second EOM tone"}
    return [(name, line, "%s line, %s" % (line, short[name])) for name, line, _ in run.AXIS]


def axis_figure(d):
    """<n> of one atom on the axis against the extinction ratio, with the two components coherent and with the estimate that adds the opposite one"""
    q = axis_rows(d)
    fig, axs = style.figure("two", 8.6, ncols=3, nrows=2, sharex=True, sharey=True)
    fig.subplots_adjust(left=0.08, right=0.985, bottom=0.135, top=0.86, wspace=0.07, hspace=0.24)
    for ax, (name, line, label), letter in zip(axs.flat, _axis_names(), "abcdef"):
        for coherent, kw in ((True, dict(ls="-", marker="o", mfc=INK[line])), (False, dict(ls=style.DASHED, marker="s", mfc="white"))):
            db = [v for v in run.AXIS_DB if coherent or v is not None]
            ax.plot([at_db(v) for v in db], [q[name, line, v, coherent][0] for v in db], color=INK[line], ms=4, lw=1.0, **kw)
        ax.set(title=label, ylim=(0.02, 4))
        decimals(ax, 0.02, 0.1, 0.5, 2)
        style.panel(ax, letter, y=1.03)
    for ax in axs[1]:
        ratio_axis(ax)
    for ax in axs[:, 0]:
        ax.set_ylabel("⟨n⟩ after 10 ms")
    fig.legend([Line2D([], [], color=style.INK, ms=4, lw=1.0, marker="o"), Line2D([], [], color=style.INK, ms=4, lw=1.0, ls=style.DASHED, marker="s", mfc="white")],
               ["both components coherent", "opposite component as a further incoherent tone"], loc="upper center", ncol=2, bbox_to_anchor=(0.53, 1.0))
    figures.save(fig, IMAGES, "figV1_axis", [os.path.join(RESULTS, "axis.json")])


def angles_figure(d):
    """<n> of the same atom at run.SEARCH_DB over the angles of the ellipses: the range, the mean over every angle and that over the angles of the clouds"""
    q = axis_rows(d)
    fig, ax = style.figure("two", 5.6)
    fig.subplots_adjust(left=0.215, right=0.975, bottom=0.20, top=0.86)
    names = _axis_names()
    for y, (name, line, _) in enumerate(names):
        n, _, every = q[name, line, run.SEARCH_DB, True]
        ax.plot([min(every), max(every)], [y, y], color=style.LIGHT, lw=5, solid_capstyle="butt", zorder=1, label="range over the angles" if y == 0 else None)
        ax.plot([q[name, line, None, True][0]], [y], ls="none", marker="o", ms=4.6, mfc="white", mec=style.INK, zorder=3, label="pure light" if y == 0 else None)
        ax.plot([np.mean(every)], [y], ls="none", marker="|", ms=11, mew=1.6, color=style.INK, zorder=3, label="mean over every angle" if y == 0 else None)
        ax.plot([n], [y], ls="none", marker="D", ms=4.2, mfc=style.OKABE_ITO["vermilion"], mec=style.OKABE_ITO["vermilion"], zorder=4, label="mean over the angles of the clouds" if y == 0 else None)
    figures.row_names(ax, range(len(names)), [t for _, _, t in names])
    ax.set(xlim=(0, 0.36), ylim=(len(names) - 0.45, -0.55), xlabel="⟨n⟩ after 10 ms at %g dB" % run.SEARCH_DB)
    fig.legend(*ax.get_legend_handles_labels(), loc="upper center", bbox_to_anchor=(0.59, 1.0), ncol=4, handlelength=1.2, columnspacing=1.6, fontsize=style.TEXT_MIN_PT)
    figures.save(fig, IMAGES, "figV2_angles", [os.path.join(RESULTS, "axis.json")])


def configurations(d):
    """{cloud: {extinction ratio: its row}}, those with a pump at the best power of the pump"""
    out = {n: {r["extinction_dB"]: r for r in d["plain"]["lines"][n]} for n, _ in run.PLAIN}
    out.update({n: best(d, n) for n in run.PUMPED})
    return out


TOLERATED = 0.25                                                   # the rise of <n> that defines the purity a configuration needs


def needed(rows):
    """the extinction ratio (dB) at which <n> exceeds that of pure light by TOLERATED, from the weighted fit <n> = <n>_pure (1 + c 10^(-X/10)) to the points where <n> is below
    twice that of pure light"""
    n0, e0 = rows[None]["n_window"], rows[None]["sem_window"]
    use = [(10 ** (-db / 10), r["n_window"] / n0 - 1, np.hypot(r["sem_window"], e0) / n0) for db, r in rows.items() if db is not None and r["n_window"] < 2 * n0]
    eps, y, e = np.array(use).T
    c = np.sum(eps * y / e ** 2) / np.sum(eps ** 2 / e ** 2)
    return float(10 * np.log10(c / TOLERATED)) if c > 0 else float("nan")


ORDER = run.DESIGNS


def axis_rows(d):
    """{(name, line, extinction ratio, coherent): (<n> and the population of |1,-1>, as means over the angles that the clouds take, and <n> at every angle computed)}"""
    out = {}
    for r in d["axis"]["rows"]:
        out.setdefault((r["name"], r["line"], r["extinction_dB"], r["coherent"]), []).append(r)
    mean = lambda v, key: float(np.mean([r[key] for r in v if r["of_mean"]]))
    return {k: (mean(v, "n_10ms"), mean(v, "home"), [r["n_10ms"] for r in v]) for k, v in out.items()}


def page_values(d):
    """the numbers that the pages quote"""
    v = pages.polarization_values(places.top(HERE))
    c = configurations(d)
    v.update({"needed_" + n.lower().replace(" ", "_"): "%.0f" % needed(q) for n, q in c.items()})
    for name, line in (("d1", "D1"), ("d2", "D2")):                    # how far the transition of the opposite component of the pump lies from its own
        S = run.problem(line, None).model_at(run.tone(line)[6]).S
        v["gap_" + name] = minus("%+.0f" % (S.transition_MHz(d1.G1, (1, 0)) - S.transition_MHz((1, 0), (1, -1))))
    total = {n: sum(by_tone(n).values()) for n in SHOWN}               # the exposure of the dark state, and how much the pump adds on the same line near zero field
    more = [total["D2 tone"] / total["D2 low"], total["D1 laser"] / total["D1"], total["D1 tone"] / total["D1"]]
    v.update(more=" to ".join(dict.fromkeys(("%.0f" % min(more), "%.0f" % max(more)))), exposed_d2=two_figures(total["D2 tone"]), exposed_high=two_figures(total["D2 high"]))
    gain = lambda db: min(c[n][db]["n_window"] for n in ("D2 low", "D2 high")) / c["D2 tone"][db]["n_window"]          # the second tone against the better cloud without it
    v.update(gain_pure=two_figures(gain(None)), gain_20=two_figures(gain(20.0)), gain_10=two_figures(gain(10.0)))
    if "field" in d:
        f = {n: {(r["extinction_dB"], round(r["B_G"], 2)): r for r in q} for n, q in d["field"]["lines"].items()}
        for key, n, B in (("f_d2_1", "D2 tone", 1.0), ("f_d2_3", "D2 tone", 3.23), ("f_d2_10", "D2 tone", 10.0), ("f_d1_3", "D1 laser", 3.23), ("f_d1_20", "D1 laser", 20.0)):
            r = f[n][run.FIELD_DB, B]
            v[key] = "%.3f ± %.3f" % (r["n_window"], r["sem_window"])
    if "search" in d:
        s = d["search"]["lines"]
        v.update(searched_B="%.0f" % s["D1 laser"]["x"][6], searched_pump="%.0f" % (100 * 10 ** (2 * (s["D2 tone"]["x"][8] - run.pumped("D2 tone")[8]))))
    if "final" in d:
        for n in ORDER:
            for r in d["final"]["lines"][n]:
                key = "%s_%s" % (n.lower().replace(" ", "_"), "pure" if r["extinction_dB"] is None else "searched" if r["searched"] else "held")
                v.update({"final_n_" + key: pm(r["n_window"], r["sem_window"]), "final_out_" + key: "%.1f" % (100 * (1 - r["P0"])), "final_lost_" + key: "%.1f" % (100 * r["lost_10ms"])})
    q = axis_rows(d)
    off = {db: max(abs(q[name, line, db, False][0] / q[name, line, db, True][0] - 1) for name, line, _ in run.AXIS) for db in (30.0,)}
    apart = max(abs(q[name, line, 20.0, False][0] / q[name, line, 20.0, True][0] - 1) for name, line, _ in run.AXIS if "zero" not in name)
    v.update(estimate_30="%.0f" % (100 * off[30.0]), estimate_20="%.0f" % (100 * apart), mean_off="%.0f" % (100 * max(
        abs(q[name, line, run.SEARCH_DB, True][0] / np.mean(q[name, line, run.SEARCH_DB, True][2]) - 1) for name, line, _ in run.AXIS)))
    for key, name, line in (("d1_low", "no pump, near zero field", "D1"), ("d2_low", "no pump, near zero field", "D2"), ("d2_high", "no pump, high field", "D2"), ("d2_tone", "second tone, clock field", "D2")):
        for db in (20.0, 10.0):
            v.update({"model_%s_%.0f" % (key, db): two_figures(q[name, line, db, True][0]), "guess_%s_%.0f" % (key, db): two_figures(q[name, line, db, False][0])})
        every = q[name, line, run.SEARCH_DB, True][2]
        v.update({"angle_lo_" + key: two_figures(min(every)), "angle_hi_" + key: two_figures(max(every))})
    follow = {r["name"]: r["n_10ms"] for r in d["followed"]["rows"]}
    v.update(guess_high_10=two_figures(q["no pump, high field", "D1", 10.0, False][0]), model_high_10=two_figures(q["no pump, high field", "D1", 10.0, True][0]),
             followed_high_10=two_figures(follow["no pump, high field"]))
    beam = lambda which: float(np.mean([r["n_10ms"] for r in d["beams"]["rows"] if r["line"] == "D1" and "zero" in r["name"] and r["beam"] == which]))      # one beam elliptical
    v.update(beam_none=two_figures(q["no pump, near zero field", "D1", None, True][0]), beam_returned=two_figures(beam("returned")), beam_forward=two_figures(beam("forward")))
    rise, (carrier, blue), design = further_rise(d), further_peaks(d), run.cloud("D1")[6]
    near = min(run.FURTHER_G, key=lambda B: abs(B - design))
    v.update(further_carrier="%.0f" % (1e3 * carrier), further_blue="%.0f" % (1e3 * blue), further_design="%.0f" % (1e3 * design), further_at_design=two_figures(rise[near, True]),
             further_clock=two_figures(rise[B_CLOCK, True]))
    moved = []
    for name, line, key in run.AXIS:                                  # how far the frequency of the probe follows the light shifts of the opposite components
        x = run.tone(line) if key is None else run.cloud(key)
        f = lambda db, angles: (lambda p: (lambda s: s.tones(p.model_at(s.B_G))[0][1].f_MHz)(p.settings(x)))(run.problem(line, db, angles=angles))
        moved += [abs(1e3 * (f(10.0, a) - f(None, (0, 0)))) for a in run.ANGLES[key or line + " tone"]]
    v["shift"] = "%.0f" % max(moved)
    if "equal" in d:                                              # alike_LINE_PAIR_LIGHT_RATIO, with every setting optimized
        for (line, pair, light), rows in alike(d).items():
            v.update({"alike_%s_%s_%s_%s" % (line.lower(), pair, light.lower(), "pure" if db is None else "%g" % db): pages.plain(r["n_window"]) for db, r in rows.items()})
        for db, tag in ((None, "pure"), (10.0, "10")):                # the field (G) of the stretched pair of the D2 line with the EOM and its angle to the fiber (degrees)
            y = next(r["y"] for r in d["equal"]["rows"] if (r["name"], r["extinction_dB"]) == ("D2 stretched, EOM", db))
            v.update({"alike_field_" + tag: "%.0f" % abs(y[5]), "alike_tilt_" + tag: "%.0f" % abs(y[6])})
        v["alike_fA"] = "%.0f" % abs(next(r["y"][4] for r in d["equal"]["rows"] if (r["name"], r["extinction_dB"]) == ("D2 clock, EOM", None)))          # the shift of the returned light (MHz) of the clock pair
        fresh = [r for r in d["equal"]["rows"] if "chosen" in r]          # the rows whose clouds took no part in the choice of the settings, and the mean ratio of their values to those that did
        if fresh:
            ratios = [r["n_window"] / r["chosen"][0] for r in fresh]
            v.update(fresh_clouds="%d" % fresh[0]["clouds"], fresh_ratio="%.2f" % np.mean(ratios), fresh_ratio_error="%.2f" % (np.std(ratios, ddof=1) / np.sqrt(len(ratios))))
        errors = [100 * r["sem_window"] / r["n_window"] for r in d["equal"]["rows"]]          # the smallest and the largest standard error of these clouds, in percent of <n>
        v.update(alike_error_low="%.0f" % min(errors), alike_error_high="%.0f" % max(errors))
        v["alike_phase_most"] = "%.0f" % max(50 * abs(np.subtract(*r["phases"])) / np.mean(r["phases"]) for rows in alike(d).values() for db, r in rows.items() if db is not None)          # one phase against the mean of both
    v.update(pages.wave_content(places.top(HERE)))
    if "component" in d:                                           # the light of the D1 clock pair at 20 dB with one beam impure
        v.update({"component_" + k: two_figures(n) for k, n in d["component"]["n"].items()})
        v.update({"component_free_%s_%s" % (dB, k): two_figures(n) for dB, q in d["component"].get("free", dict(n={}))["n"].items() for k, n in q.items()})          # and that of the stretched pair with independent tones at 15 and 10 dB
    for name, r in d.get("waves", dict(configurations={}))["configurations"].items():
        if "waves" in r:
            key = name.replace(", ", "_").replace(" ", "_").lower()
            v.update({"wave_photons_" + key: "%.0f" % r["photons"], "orbit_photons_" + key: "%.0f" % r["orbit_photons"]})
    return v


def page_content():
    d = load("axis", "beams", "further", "followed", "pump", "plain", "field", "search", "final", "equal", "waves", "component")
    values = page_values(d)
    contents = lambda page: pages.contents_block(os.path.join(HERE, page))
    return pages.restrict(HERE, {"README.md": (dict(nav=pages.nav_block(HERE, "README.md")), values),
                                 "APPENDIX.md": (dict(nav=pages.nav_block(HERE, "APPENDIX.md"), contents=contents("APPENDIX.md")), values),
                                 "VALIDATION.md": (dict(nav=pages.nav_block(HERE, "VALIDATION.md"), contents=contents("VALIDATION.md")), values)})


if __name__ == "__main__":
    data = load("axis", "further", "pump", "plain", "field", "final", "equal", "waves")
    paths_figure()
    pump_figure(data)
    configurations_figure(data)
    further_figure(data)
    field_figure(data)
    if "equal" in data:
        alike_figure(data)
    if any("waves" in q for q in data.get("waves", dict(configurations={}))["configurations"].values()):
        waves_figure(data)
    axis_figure(data)
    angles_figure(data)
    pages.sync_all(HERE, page_content())
