"""The figures of chapter 36 and the generated parts of its pages, all from the files in results/ that run.py writes and, for EIT cooling, from those of chapter 18:

    python plots.py

Fig. 36.1 (images/fig1_cycle.png): the red sideband across the core with the frequencies of the pulses, and one cycle of pulse and pumping for the two kinds of pulses.
Fig. 36.2 (images/fig2_tests.png): three tests of the model, the published cooling in a hollow-core fiber, an atom with its whole density matrix and atoms whose whole motion is a wave function.
Fig. 36.3 (images/fig3_time.png): <n> against the time for the four schemes of Raman cooling and for EIT cooling of the two designs of the D2 line, from three initial temperatures.
Fig. 36.4 (images/fig4_across.png): the rate of the cooling against the distance from the axis for pulses of three lengths and for EIT cooling.
Fig. 36.5 (images/fig5_pairs.png): the pumping light of the pulses on m = 0, and the pulses on three pairs of sublevels in a field that scatters and in impure light.
Fig. 36.6 (images/fig6_errors.png): two schemes of Raman cooling and the EIT clouds in impure light, with an error of the field and with Raman beams of another power.
Fig. V36.1 (images/figv1_whole.png): one atom at rest with its whole density matrix against the chain of the model, cycle by cycle.
Fig. V36.2 (images/figv2_published.png): the published cooling against the detuning of its pulses and against the time, and short pulses in the same lattice.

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
import config                                                      # noqa: E402
from core import cloud, constants as C, curves, field_noise, figures, motion as MO, optimize as O, overview, pages, parameters as par, quantum_3d, raman_cooling as RC, raman_schemes as RS, structure, style, trap          # noqa: E402
import run                                                         # noqa: E402

CHAPTER = 36
IMAGES = os.path.join(HERE, "images")
RESULTS = run.RESULTS
STARTS_OF_EIT = os.path.join(os.path.dirname(HERE), "18_initial_temperature", "results")
WINE = "#882255"                                                   # of the Raman pulses, as in chapter 30
NAMES = {"one frequency": "Raman, one frequency, D2 pump", "one frequency, D1 pump": "Raman, one frequency, D1 pump", "swept": "Raman, swept, D2 pump", "swept, D1 pump": "Raman, swept, D1 pump", "continuous": "Raman, continuous, D2 pump"}
LOOK = {"one frequency": dict(color=WINE, marker="^", ls="-"), "one frequency, D1 pump": dict(color=WINE, marker="^", mfc="white", ls=style.DASHED),
        "swept": dict(color=style.OKABE_ITO["orange"], marker="v", ls="-"), "swept, D1 pump": dict(color=style.OKABE_ITO["orange"], marker="v", mfc="white", ls=style.DASHED),
        "continuous": dict(color=style.OKABE_ITO["blue"], marker="x", ls=style.DOTTED)}
EIT = {"D2 tone": "EIT, clock pair, D2 line", "D2 stretched": "EIT, stretched pair, D2 line"}
EIT_LOOK = {"D2 tone": dict(color=style.COLOR["D2 line"], marker="s", mfc="white", ls=style.DASHED), "D2 stretched": dict(color=style.COLOR["D2 line"], marker="s", ls="-")}
TAG = {n: n.replace(", ", "_").replace(" ", "_").lower() for n in list(NAMES) + list(EIT)}
two = pages.plain


def load(*names):
    d = {n: O.load(RESULTS, n + ".json")["clouds"] for n in names if os.path.exists(os.path.join(RESULTS, n + ".json"))}
    d.update({n: O.load(RESULTS, n + ".json") for n in ("pairs", "tolerance", "published", "remaining", "across", "motion", "whole") if os.path.exists(os.path.join(RESULTS, n + ".json"))})
    d["eit"] = {(n, r["start"]): r["best"] for n in EIT for r in O.load(STARTS_OF_EIT, "starts.json")["clouds"][n]}
    return d


def ran(t_us):
    """(us) the time that a pulse or a pumping time of the search lasts in the whole model, whose step is RC.STEP_US"""
    return RC.clocked(t_us)


def with_error(n, error):
    """n with its error as decimal numbers, 0.45 ± 0.05: the error with one digit, or with two when the first one is 1"""
    power = int(np.floor(np.log10(error)))
    digits = max(int(error / 10.0 ** power < 1.95) - power, 0)
    return "%.*f ± %.*f" % (digits, n, digits, error)


def decimals(ax, *values):
    """a logarithmic axis of <n> with the values given as its labels"""
    ax.set_yscale("log")
    ax.yaxis.set_major_locator(style.plt.FixedLocator(values))
    ax.yaxis.set_major_formatter(style.plt.FixedFormatter(["%g" % v for v in values]))
    ax.yaxis.set_minor_formatter(style.plt.NullFormatter())


def sidebands(r_um):
    """(kHz) the first and the second red sideband of an atom in the levels 1 and 2 at the distance r from the axis"""
    E = MO.Lattice(config.TRAP_POWER_W * float(trap.profile(r_um))).energies(4) / (2e-3 * np.pi)
    return E[1] - E[0], E[2] - E[0]


def cycle_figure(d):
    """(a) the red sidebands across the core, the distribution of the atoms and the frequencies of the pulses, (b) one cycle of each kind"""
    fig, axs = style.figure("two", 7.0, ncols=2, gridspec_kw=dict(width_ratios=(1, 1.15)))
    fig.subplots_adjust(left=0.075, right=0.985, bottom=0.16, top=0.9, wspace=0.22)
    ax, bx = axs
    r = np.linspace(0, 20, 81)
    first, second = np.array([sidebands(x) for x in r]).T
    nodes = cloud.cut_radius_um() * np.sin(0.5 * np.pi * np.linspace(0, 1, 160))
    p = np.array([cloud.radial_density(x, "default") for x in nodes])
    ax.fill_between(nodes, 0, 90 * p / p.max(), color=style.LIGHT, alpha=0.5, lw=0)
    ax.text(5.0, 25, "atoms", ha="center", va="center", fontsize=style.TEXT_MIN_PT, color=style.MUTED)
    ax.plot(r, first, color=style.INK, lw=1.4)
    ax.plot(r, second, color=style.INK, lw=1.0, ls=style.DASHED)
    ax.text(0.5, first[0] + 12, "first red sideband", va="bottom", fontsize=style.TEXT_MIN_PT)
    ax.text(0.5, second[0] + 12, "second red sideband", va="bottom", fontsize=style.TEXT_MIN_PT)
    one, swept = d["final"]["one frequency; default"]["x"], d["final"]["swept; default"]["x"]
    ax.axhline(one[0], color=LOOK["one frequency"]["color"], lw=1.2)
    ax.text(0.5, one[0] - 10, "one frequency", ha="left", va="top", fontsize=style.TEXT_MIN_PT, color=LOOK["one frequency"]["color"])
    ax.annotate("", xy=(17.5, swept[1]), xytext=(17.5, swept[0]), arrowprops=dict(arrowstyle="-|>", color=LOOK["swept"]["color"], lw=1.4, shrinkA=0, shrinkB=0))
    ax.text(17.2, swept[0] + 14, "sweep", ha="center", va="bottom", fontsize=style.TEXT_MIN_PT, color=LOOK["swept"]["color"], bbox=dict(fc="white", ec="none", pad=0.6))
    ax.set(xlabel="distance from the axis (µm)", ylabel="detuning below the carrier (kHz)", xlim=(0, 20), ylim=(0, 670), xticks=range(0, 21, 5))
    for k, (name, x, y) in enumerate((("one frequency", one, 1.0), ("swept", swept, 0.0))):
        tau, wait = (ran(t) for t in ((x[1], x[3]) if name == "one frequency" else (x[2], x[4])))
        t, c = 0.0, LOOK[name]["color"]
        while t < 250:
            u = np.linspace(0, 1, 80)
            bx.fill_between(t + tau * u, y, y + 0.62 * (0.42 - 0.5 * np.cos(2 * np.pi * u) + 0.08 * np.cos(4 * np.pi * u)), color=c, lw=0)
            bx.fill_between([t + tau, t + tau + wait], y, y + 0.35, color=style.COLOR["dark-state pump"], lw=0)
            t += tau + wait
        bx.plot([0, 250], [y, y], color=style.LIGHT, lw=0.6)
        bx.text(2, y + 0.8, {"one frequency": "pulses of one frequency", "swept": "swept pulses"}[name], ha="left", va="center", fontsize=style.TEXT_MIN_PT)
    bx.set(xlim=(0, 250), ylim=(-0.08, 1.95), yticks=[], xlabel="time (µs)")
    bx.spines["left"].set_visible(False)
    bx.legend(handles=[style.plt.Rectangle((0, 0), 1, 1, color=LOOK["one frequency"]["color"]), style.plt.Rectangle((0, 0), 1, 1, color=LOOK["swept"]["color"]), style.plt.Rectangle((0, 0), 1, 1, color=style.COLOR["dark-state pump"])],
              labels=["Raman pulse", "swept Raman pulse", "pumping light"], loc="upper right", ncol=3, frameon=False, fontsize=style.TEXT_MIN_PT, bbox_to_anchor=(1.0, 1.13), columnspacing=1.0, handlelength=1.2)
    for a, letter, x in zip(axs, "ab", (-0.13, -0.02)):
        style.panel(a, letter, x=x, y=1.03)
    figures.save(fig, IMAGES, "fig1_cycle", [os.path.join(RESULTS, "final.json")])


def time_figure(d):
    fig, axs = style.figure("two", 7.8, ncols=3, sharey=True)
    fig.subplots_adjust(left=0.08, right=0.985, bottom=0.135, top=0.775, wspace=0.07)
    handles = {}
    for ax, start, letter in zip(axs, run.STARTS, "abc"):
        for name in NAMES:
            q = d["final"].get("%s; %s" % (name, start))
            if q:
                handles[name] = ax.errorbar(1e-3 * np.array(q["times_us"]), q["n_t"], yerr=q["sem_t"], lw=1.1, ms=3.6, elinewidth=0.7, **LOOK[name])
        for name in EIT:
            q = d["eit"][name, start]
            t = np.array(q["times_us"])
            keep = t > 0
            handles[name] = ax.errorbar(1e-3 * t[keep], np.array(q["n_t"])[keep], yerr=np.array(q["sem_t"])[keep], lw=1.1, ms=3.4, elinewidth=0.7, **EIT_LOOK[name])
        decimals(ax, 0.0001, 0.0003, 0.001, 0.003, 0.01, 0.03, 0.1, 0.3, 1, 3)
        ax.set(xlim=(0, 10.4), ylim=(4e-5, 6), xlabel="cooling time (ms)")
        ax.set_title("from %.0f/%.0f µK" % config.STARTS[start], fontsize=style.LABEL_PT, pad=4)
        style.panel(ax, letter, x=0.02, y=1.03)
    axs[0].set_ylabel("⟨n⟩ of the trapped atoms")
    label = dict(NAMES, **EIT)
    fig.legend(list(handles.values()), [label[n] for n in handles], loc="upper center", ncol=3, frameon=False, fontsize=style.TICK_PT, columnspacing=1.4, handlelength=2.2)
    figures.save(fig, IMAGES, "fig3_time", [os.path.join(RESULTS, "final.json"), os.path.join(STARTS_OF_EIT, "starts.json")])


def followed():
    """the share of the thermal atoms in the core that the clouds follow, at each initial temperature: the bound atoms whose orbits stay inside the cut"""
    return {s: cloud.left_out(s)["kept"] for s in run.STARTS}


def ground(q, share):
    """the atoms of the core that end trapped in the axial ground level, in percent"""
    return 100 * share * (1 - q["lost_10ms"]) * q["P0"]


ACROSS = {"end": (WINE, "-", "pulses of 17 µs"), "pulses of 40 us": (WINE, style.DASHED, "pulses of 40 µs"), "pulses of 120 us": (WINE, style.DOTTED, "pulses of 120 µs"),
          "EIT, clock 2": (style.COLOR["D2 line"], style.DASHED, "EIT, clock pair")}
MOVING = {"end": (WINE, "^", "|1,−1⟩"), "m = 0": (style.OKABE_ITO["bluish_green"], "o", "|1,0⟩"), "pulses of 120 us": (style.MUTED, "s", "120 µs")}


def hot_share(q, edges=(200.0, 260.0, 290.0, 320.0, 345.0, 368.0)):
    """{detuning of the pulses: rows of (mean sideband (kHz), share of the atoms above half a quantum, its error)} of results/remaining.json, for the atoms whose mean sideband lies between two edges"""
    f, w, out = np.array(q["sideband_kHz"]), np.array(q["weight"]), {}
    for delta, n in zip(q["delta_kHz"], q["n"]):
        n, rows = np.array([np.nan if v is None else v for v in n]), []
        for low, high in zip(edges, edges[1:]):
            k = np.isfinite(n) & (f >= low) & (f < high)
            u, hot = w[k] / w[k].sum(), n[k] > 0.5
            share = float(u @ hot)
            rows.append((float(u @ f[k]), share, float(np.sqrt(np.sum(u ** 2 * (hot - share) ** 2)))))
        out[delta] = rows
    return out


def across_figure(d):
    """(a) the rate of the cooling of an atom at rest against its distance from the axis, and (b) the atoms that the long pulses of the published cooling leave above the ground level, against the sideband of
    their sites averaged over the orbit"""
    fig, (ax, bx) = style.figure("two", 7.2, ncols=2, gridspec_kw=dict(width_ratios=(1.25, 1)))
    fig.subplots_adjust(left=0.065, right=0.985, bottom=0.15, top=0.735, wspace=0.24)
    q, radii = d["across"], np.array(d["across"]["schemes"]["end"]["r_um"])
    share = np.array(q["visited"]) / (radii[1] - radii[0])
    s, w, _ = curves.fit(radii, share / share.max(), 0.12, "maximum")
    ax.fill_between(s, 0, 9 * np.maximum(w, 0.0) / w.max(), color=style.LIGHT, alpha=0.6, lw=0, label="atoms")
    for name, (color, ls, said) in ACROSS.items():
        s = q["schemes"][name]
        ax.plot(s["r_um"], s["rate"], color=color, ls=ls, lw=style.DATA_PT, label=said)
    ax.set(xlim=(0, 17), ylim=(0, 26), xlabel="distance from the axis (µm)", ylabel="rate from n = 1 to n = 0 (1/ms)")
    top = ax.secondary_xaxis("top")
    top.set_xlabel("red sideband below the carrier (kHz)")
    marks = [300, 280, 250, 220, 180, 150]
    top.set_xticks([float(np.interp(-f, -np.array(q["sideband_kHz"]), radii)) for f in marks], ["%d" % f for f in marks])
    ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.17), ncol=2, frameon=False, fontsize=style.TEXT_MIN_PT, columnspacing=1.0, handlelength=2.0, labelspacing=0.3)
    for (delta, rows), marker, color in zip(hot_share(d["remaining"]).items(), "os", (style.OKABE_ITO["blue"], style.OKABE_ITO["vermilion"])):
        f, hot, error = (np.array(v) for v in zip(*rows))
        bx.errorbar(f, 100 * hot, 100 * error, color=color, marker=marker, ms=4.2, lw=style.DATA_PT, elinewidth=0.8, label="250 µs pulses at %.0f kHz" % delta)
        bx.axvline(delta, color=color, lw=0.8, ls=style.DOTTED)
    bx.set(xlim=(372, 225), ylim=(0, 62), xlabel="mean sideband of the orbit (kHz)", ylabel="atoms above half a quantum (percent)")
    bx.legend(loc="lower center", bbox_to_anchor=(0.5, 1.0), frameon=False, fontsize=style.TEXT_MIN_PT, labelspacing=0.3)
    for a, letter in ((ax, "a"), (bx, "b")):
        style.panel(a, letter, x=-0.02, y=1.29)
    figures.save(fig, IMAGES, "fig4_across", [os.path.join(RESULTS, n + ".json") for n in ("across", "remaining")])


def tests_figure(d):
    """three tests of the model: (a) the measured spectra of the published cooling and those of the model with its light, (b) an atom at rest with its whole density matrix against the rates of the model, and
    (c) clouds with the whole motion of each atom as a wave function against classical orbits"""
    fig, (ax, bx, cx) = style.figure("two", 6.6, ncols=3, gridspec_kw=dict(width_ratios=(1.45, 1, 1)))
    fig.subplots_adjust(left=0.062, right=0.99, bottom=0.165, top=0.80, wspace=0.30)
    m, s = O.load(RESULTS, "measured.json"), d["published"]["spectra"]
    after = min(s["after"], key=lambda a: a["fit"][0])
    for name, share, fit, color, marker, said in (("without", s["before"], s["fit"], style.OKABE_ITO["orange"], "^", "before the cooling"), ("with_rsc", after["share"], after["fit"], style.OKABE_ITO["blue"], "o", "after 120 cycles")):
        ax.plot(m["MHz"], m[name], ls="none", marker=marker, ms=2.2, mew=0, color=color, alpha=0.75, label=said)
        ax.plot(1e-3 * np.array(s["kHz"]), fit[1] * np.array(share) + fit[2], color=color, lw=style.DATA_PT)
    ax.plot([], [], color=style.INK, lw=style.DATA_PT, label="model")
    ax.set(xlim=(-0.92, 0.92), ylim=(0, 1.35), xlabel="detuning from the carrier (MHz)", ylabel="optical depth of F = 3")
    places = {("end", 0.0): (WINE, "^", "|1,−1⟩, axis"), ("end", 7.0): (WINE, "v", "|1,−1⟩, 7 µm"), ("m = 0", 0.0): (style.OKABE_ITO["bluish_green"], "o", "|1,0⟩, axis")}
    for q in d["whole"]["rows"]:
        key = q["name"], min((0.0, 7.0, 11.0), key=lambda r: abs(r - q["r_um"]))
        if key not in places or q["start"] != 1 or q["extinction_dB"] or q["one_frequency"]:
            continue
        color, marker, said = places[key]
        k = np.arange(1, len(q["whole"]) + 1)
        bx.plot(k, q["chain"], color=color, lw=style.DATA_PT, ls="-" if key[1] == 0.0 else style.DASHED)
        bx.plot(k, q["whole"], ls="none", color=color, marker=marker, ms=4.0, mfc="white", label=said)
    bx.set(xlabel="cycles", ylabel="⟨n⟩", xlim=(0.4, 12.6), xticks=range(0, 13, 4))
    decimals(bx, 0.01, 0.03, 0.1, 0.3, 1.0)
    q = d["motion"]
    for name, (color, marker, said) in MOVING.items():
        if name in q["schemes"]:
            v, ms = q["schemes"][name], 1e-3 * np.array(q["times_us"])
            cx.plot(ms, v["orbits"]["n"], color=color, lw=style.DATA_PT)
            cx.errorbar(ms, v["whole"]["n"], v["whole"]["sem"], color=color, ls="none", marker=marker, ms=4.0, mfc="white", elinewidth=0.8, label=said)
    decimals(cx, 0.001, 0.003, 0.01, 0.03, 0.1, 0.3, 1.0, 3.0)
    cx.set(xscale="log", xlim=(0.04, 2.6), xlabel="cooling time (ms)", ylabel="⟨n⟩")
    cx.set_xticks((0.05, 0.2, 0.5, 2), ["0.05", "0.2", "0.5", "2"])
    for a, columns in ((ax, 3), (bx, 2), (cx, 2)):
        a.legend(loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=columns, frameon=False, fontsize=style.TEXT_MIN_PT, columnspacing=0.9, handlelength=1.6, handletextpad=0.5)
    for a, letter in ((ax, "a"), (bx, "b"), (cx, "c")):
        style.panel(a, letter, x=-0.04, y=1.18)
    figures.save(fig, IMAGES, "fig2_tests", [os.path.join(RESULTS, n + ".json") for n in ("published", "measured", "whole", "motion")])


def whole_figure(d):
    """<n> of an atom at rest that starts in n = 1 against the cycles, from the whole density matrix and from the chain of the model, (a) for the pulses on |1,-1> and (b) for those on |1,0>"""
    fig, axs = style.figure("two", 6.0, ncols=2, sharey=True)
    fig.subplots_adjust(left=0.075, right=0.985, bottom=0.175, top=0.90, wspace=0.06)
    places = {0.0: (style.OKABE_ITO["blue"], "o"), 7.0: (style.OKABE_ITO["bluish_green"], "s"), 11.0: (style.OKABE_ITO["vermilion"], "D")}
    for ax, name, letter in zip(axs, ("end", "m = 0"), "ab"):
        for q in d["whole"]["rows"]:
            if q["name"] != name or q["start"] != 1 or q["extinction_dB"]:
                continue
            near = min(places, key=lambda r: abs(r - q["r_um"]))
            color, marker = (style.MUTED, "x") if q["one_frequency"] else places[near]
            k = np.arange(1, len(q["whole"]) + 1)
            ax.plot(k, q["chain"], color=color, lw=style.DATA_PT, ls=style.DOTTED if q["one_frequency"] else "-")
            ax.plot(k, q["whole"], color=color, marker=marker, ms=4.2, mfc="white" if marker != "x" else None, ls="none", label="one frequency on F = 2, axis" if q["one_frequency"] else "%.0f µm" % near)
        ax.set(xlabel="cycles", xlim=(0.4, 12.6), xticks=range(0, 13, 4), title={"end": "pulses on |1,−1⟩", "m = 0": "pulses on |1,0⟩"}[name])
        ax.title.set_fontsize(style.LABEL_PT)
        ax.legend(loc="upper right", frameon=False, fontsize=style.TEXT_MIN_PT)
        style.panel(ax, letter, x=0.0, y=1.02)
    decimals(axs[0], 0.005, 0.01, 0.02, 0.05, 0.1, 0.2, 0.5)
    axs[0].set(ylabel="⟨n⟩")
    figures.save(fig, IMAGES, "figv1_whole", [os.path.join(RESULTS, "whole.json")])


ERROR_AXES = {"extinction ratio (dB)": ("purity", "extinction ratio (dB)"), "field (mG)": ("field", "error of the field (mG)"), "Rabi frequency (percent)": (None, "error of the Raman Rabi frequency (%)")}


def errors_figure(d):
    """two schemes of Raman cooling and two clouds of EIT cooling from 200/30 uK, (a) in light of a finite extinction ratio, (b) with an error of the field and (c) with Raman beams of another power, with every
    other setting held. Of two signs of the field the worse one is drawn"""
    eit = overview.configurations(os.path.dirname(os.path.dirname(HERE)))
    fig, axs = style.figure("two", 7.0, ncols=3, sharey=True)
    fig.subplots_adjust(left=0.075, right=0.985, bottom=0.15, top=0.82, wspace=0.08)
    handles = {}
    for ax, (kind, (condition, label)), letter in zip(axs, ERROR_AXES.items(), "abc"):
        place = {"purity": lambda v: 0.0 if v is None else {25.0: 1, 20.0: 2, 15.0: 3, 10.0: 4}[v], "field": lambda v: max(abs(v), 4.0), None: float}[condition]
        for name, rows in d["errors"].items():
            points = [(place(None if condition == "purity" and r["kind"] == "none" else r["value"]), r["n_window"], r["sem_window"]) for r in rows if r["kind"] in ("none", kind)]
            worst = [max((q for q in points if q[0] == x), key=lambda q: q[1]) for x in sorted({q[0] for q in points})]
            handles[name] = ax.errorbar(*np.array(worst).T[:2], yerr=np.array(worst).T[2], lw=1.1, ms=4, elinewidth=0.8, **LOOK[name])
        for name in EIT if condition else ():
            scale = 1e3 if condition == "field" else 1
            points = sorted((place(None if v is None else scale * v), n, e) for v, n, e in eit[condition][name])
            handles[name] = ax.errorbar(*np.array(points).T[:2], yerr=np.array(points).T[2], lw=1.1, ms=4, elinewidth=0.8, **EIT_LOOK[name])
        decimals(ax, 0.001, 0.003, 0.01, 0.03, 0.1, 0.3)
        ax.set(ylim=(0.0007, 0.8), xlabel=label)
        style.panel(ax, letter, x=0.02, y=1.03)
    axs[0].set_xticks(range(5), ["pure", "25", "20", "15", "10"])
    axs[0].set(xlim=(-0.3, 4.3))
    axs[1].set(xscale="log", xlim=(3, 1500))
    axs[1].set_xticks([4, 10, 100, 1000], ["0", "10", "100", "1000"])
    axs[1].xaxis.set_minor_locator(style.plt.NullLocator())
    axs[2].set(xlim=(-24, 24), xticks=(-20, -10, 0, 10, 20))
    axs[0].set_ylabel("⟨n⟩ from 7 to 10 ms")
    label = dict(NAMES, **EIT)
    fig.legend(list(handles.values()), [label[n] for n in handles], loc="upper center", ncol=2, frameon=False, fontsize=style.TICK_PT, columnspacing=1.4, handlelength=2.2)
    figures.save(fig, IMAGES, "fig6_errors", [os.path.join(RESULTS, "errors.json")])


PAIRS = {("87", "end"): ("⁸⁷Rb, |1,−1⟩ → |2,−1⟩", dict(color=WINE, marker="^", ls="-")), ("87", "m = 0"): ("⁸⁷Rb, |1,0⟩ → |2,0⟩", dict(color=style.OKABE_ITO["bluish_green"], marker="o", ls="-")),
         ("85", "end"): ("⁸⁵Rb, |2,−2⟩ → |3,−2⟩", dict(color=style.OKABE_ITO["vermilion"], marker="D", ls=style.DASHED))}


def pairs_figure(d):
    """(a) the pumping light of the pulses on m = 0, and <n> of the three pairs against (b) the scatter of the field and (c) the extinction ratio, with the settings optimized for each condition"""
    q = d["pairs"]
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, 8.6 * style.CM))
    style.setup()
    ax, bx, cx = fig.add_axes([0.012, 0.13, 0.30, 0.70]), fig.add_axes([0.555, 0.14, 0.205, 0.70]), fig.add_axes([0.785, 0.14, 0.205, 0.70])
    x = q["87"]["m = 0"][0]["x"]
    figures.center_scheme(ax, RS.FIELD_G, x[6], 10 ** x[5], 10 ** x[4])
    for (iso, name), (label, look) in PAIRS.items():
        rows = {(r["start"], r["extinction_dB"], r["scatter_mG"]): r for r in q.get(iso, {}).get(name, [])}
        if not rows:
            continue
        for a, points in ((bx, [(i, rows.get(("default", None, v))) for i, v in enumerate((0.0, 10.0, 20.0, 50.0, 100.0))]), (cx, [(i, rows.get(("default", v, 0.0))) for i, v in enumerate((None, 20.0, 10.0))])):
            pts = [(i, r) for i, r in points if r]
            a.errorbar([i for i, _ in pts], [r["n_window"] for _, r in pts], [r["sem_window"] for _, r in pts], ms=4.2, lw=1.1, elinewidth=0.8, label=label, **look)
    for a, ticks, label in ((bx, ("0", "10", "20", "50", "100"), "scatter of the field (mG rms)"), (cx, ("pure", "20", "10"), "extinction ratio (dB)")):
        decimals(a, 0.001, 0.003, 0.01, 0.03, 0.1, 0.3)
        a.set(ylim=(0.0003, 0.5), xlabel=label)
        a.set_xticks(range(len(ticks)), ticks)
        a.margins(x=0.1)
    cx.set_yticklabels([])
    bx.set_ylabel("⟨n⟩ from 7 to 10 ms")
    fig.legend(*bx.get_legend_handles_labels(), loc="upper right", ncol=3, frameon=False, fontsize=style.TEXT_MIN_PT, bbox_to_anchor=(0.995, 1.0), columnspacing=1.2)
    for a, letter, x0, y0 in ((ax, "a", 0.02, 1.06), (bx, "b", 0.0, 1.03), (cx, "c", 0.0, 1.03)):
        style.panel(a, letter, x=x0, y=y0)
    figures.save(fig, IMAGES, "fig5_pairs", [os.path.join(RESULTS, "pairs.json")])


MEASURED = (3.3, 0.25, 120 * 0.275)                                 # <n> of the published cooling before and after it, and its duration (ms)


def published_figure(d):
    """the published cooling with the model of this chapter: (a) <n> after its 120 cycles against the detuning of the pulses for each Rabi frequency, and (b) <n> against the time at the Rabi frequency of the fitted
    spectrum, and for short pulses in the same lattice. The sidebands give <n> as the paper reads it (core.raman_cooling.read_sidebands)"""
    q = d["published"]
    s = q["spectra"]
    long, short = [r for r in q["rows"] if r["shape"] == "square" and r["both"] == s["both"]], next(r for r in q["rows"] if r["shape"] == "blackman")
    rabis = sorted({r["rabi_kHz"] for r in long})
    colors = dict(zip(rabis, (style.OKABE_ITO["sky_blue"], style.OKABE_ITO["blue"], style.OKABE_ITO["bluish_green"], style.OKABE_ITO["vermilion"])))
    fig, (ax, bx) = style.figure("two", 7.4, ncols=2)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.155, top=0.74, wspace=0.24)
    for rabi, marker in zip(rabis, "vosD"):
        rows = sorted((r for r in long if r["rabi_kHz"] == rabi), key=lambda r: r["delta_kHz"])
        ax.errorbar([r["delta_kHz"] for r in rows], [r["n"][-1] for r in rows], [r["sem"][-1] for r in rows], color=colors[rabi], marker=marker, ms=4.2, lw=style.DATA_PT, elinewidth=0.8, label="%.0f kHz" % rabi)
        if rabi == s["rabi_kHz"]:
            for r, ls in zip(rows, (style.DOTTED, "-", style.DASHED, "-.")):
                bx.plot([0.0] + r["ms"], [q["start"]] + r["n"], color=colors[rabi], lw=style.DATA_PT, ls=ls, label="250 µs, %.0f kHz" % r["delta_kHz"])
    bx.errorbar([0.0] + short["ms"], [q["start"]] + short["n"], [0.0] + short["sem"], label="20 µs, %.0f kHz" % short["delta_kHz"], color=WINE, marker="^", ms=3.8, lw=style.DATA_PT, elinewidth=0.8)
    bx.plot([0.0, MEASURED[2]], MEASURED[:2], ls="none", marker="*", ms=10, color=style.INK, zorder=6, label="sidebands, measured [1]")
    read = sorted((a["delta_kHz"], RC.read_sidebands(s["kHz"], a["share"])) for a in s["after"])
    ax.plot(*zip(*read), color=style.INK, marker="o", ms=4.6, mfc="white", lw=style.DATA_PT, ls=style.DASHED, label="sidebands at %.0f kHz" % s["rabi_kHz"], zorder=5)
    ax.axhline(MEASURED[1], color=style.INK, lw=0.9, ls=style.DOTTED, label="sidebands, measured [1]")
    ax.set(ylim=(0.08, 2.5), xlabel="detuning of the pulses (kHz)", ylabel="⟨n⟩ after 120 cycles")
    bx.set(xlim=(-1, 35), ylim=(2e-4, 6), xlabel="time (ms)", ylabel="⟨n⟩")
    decimals(ax, 0.1, 0.3, 1.0)
    decimals(bx, 0.001, 0.01, 0.1, 1.0)
    for a, letter in ((ax, "a"), (bx, "b")):
        a.legend(loc="lower center", bbox_to_anchor=(0.5, 1.02), frameon=False, fontsize=style.TEXT_MIN_PT, ncol=2)
        style.panel(a, letter, x=0.0, y=1.22)
    figures.save(fig, IMAGES, "figv2_published", [os.path.join(RESULTS, "published.json")])


FIGURES = dict(cycle=cycle_figure, tests=tests_figure, time=time_figure, across=across_figure, errors=errors_figure, pairs=pairs_figure, published=published_figure, whole=whole_figure)


# the numbers and tables of the pages ------------------------------------------------------------------------------------------------------------
def late_values(rows):
    """{(scheme, extinction ratio, distance): (<n> after many cycles of the whole density matrix, of the rates)}: the runs from n = 0 and from n = 1 end at one value, and their difference decays by the same factor in every cycle"""
    each, out = {}, {}
    for q in rows:
        if not q["one_frequency"]:
            each.setdefault((q["name"], q["extinction_dB"], round(q["r_um"], 3)), {})[q["start"]] = q
    for key, q in each.items():
        ends = [(np.array(q[0][kind]), np.array(q[1][kind])) for kind in ("whole", "chain")]
        out[key] = tuple(float(a[-1] / (1 - (b[-1] - a[-1]) / (b[0] - a[0]))) for a, b in ends)
    return out


def page_values(d):
    """the numbers that the pages quote, for a scheme or an EIT cloud and a start: n_ (7 to 10 ms), ms_NUMBER_ at that time, lost_, photons_, ground_ (percent of the atoms of the core), and the settings"""
    v, share = dict(count="{:,}".format(run.FINAL_COUNT), count_search="{:,}".format(run.SEARCH_COUNT)), followed()
    rows = {(k.split("; ")[0], k.split("; ")[1]): q for k, q in d["final"].items()}
    rows.update(d["eit"])
    for name, key in (("end", "end"), ("m = 0", "zero")):              # across_KEY_B with a field of B mG across the fiber, relative to that without it, and area_KEY_F with F percent of the area of the pulse
        if "tolerance" in d:
            q = d["tolerance"]
            v.update({"across_%s_%g" % (key, mG): "%.1f" % (n / q["across"][name][0]) for mG, n in zip(q["mG"], q["across"][name])})
            v.update({"area_%s_%.0f" % (key, 100 * f): two(n) for f, n in zip(q["areas"], q["area"][name])})
            v.update({"turned_%s_%.0f" % (key, 100 * f): "%.0f" % (100 * max(t[6:12])) for f, t in zip(q["areas"], q["turned"][name])})
    if "across" in d:
        q = d["across"]["schemes"]
        rate = lambda name, um: float(np.interp(um, q[name]["r_um"], q[name]["rate"]))
        out = np.linspace(0, 17, 1701)
        v.update(sideband_11="%.0f" % np.interp(11.0, q["end"]["r_um"], d["across"]["sideband_kHz"]), rate_long_8=two(rate("pulses of 120 us", 8.0)), rate_flat="%.0f" % (100 * (1 - rate("end", 8.0) / rate("end", 0.0))),
                 half_um="%.0f" % out[np.nonzero(np.interp(out, q["end"]["r_um"], q["end"]["rate"]) > 0.5 * rate("end", 0.0))[0][-1]], rate_14="%.0f" % rate("end", 14.0), eit_slower="%.0f" % (rate("end", 0.0) / rate("EIT, clock 2", 0.0)))
    v["wave_nm"] = "%.0f" % float("%.1g" % (1e9 * 2 * np.pi * C.HBAR / np.sqrt(C.MASS * C.KB * 1e-6 * config.STARTS["default"][0])))
    if "whole" in d:
        tested = d["whole"]["rows"]
        same = [q for q in tested if q["start"] == 1 and not q["one_frequency"] and not q["extinction_dB"]]
        v["whole_gap"] = "%.0f" % (100 * max(abs(q["chain"][-1] / q["whole"][-1] - 1) for q in same))
        for q in tested:
            if q["one_frequency"]:
                v.update(whole_dark=two(q["whole"][4]), chain_dark=two(q["chain"][4]))
        for name, key in (("end", "end"), ("m = 0", "zero")):
            v["gap_" + key] = "%.0f" % (100 * max(abs(q["chain"][-1] / q["whole"][-1] - 1) for q in same if q["name"] == name))
        late = late_values(tested)
        for name, key in (("end", "end"), ("m = 0", "zero")):      # the whole density matrix against the rates after many cycles, in percent: the range over the distances in pure light, and the axis at 20 dB
            pure = [100 * (w / c - 1) for (n, dB, r), (w, c) in late.items() if n == name and dB is None]
            v.update({"late_first_" + key: "%.0f" % abs(max(pure)), "late_last_" + key: "%.0f" % abs(min(pure)), "late_impure_" + key: "%.0f" % abs(100 * (late[name, 20.0, 0.0][0] / late[name, 20.0, 0.0][1] - 1))})
            if max(pure) > 0 or (late[name, 20.0, 0.0][0] > late[name, 20.0, 0.0][1]) != (name == "end"):
                raise ValueError("the validation states another sign of the difference between the density matrix and the rates")
    if "published" in d:                                            # the cooling at the Rabi frequency of the fitted spectrum, at the detuning of the paper and over all of them
        s = d["published"]["spectra"]
        long = {r["delta_kHz"]: r for r in d["published"]["rows"] if r["shape"] == "square" and r["both"] == s["both"] and r["rabi_kHz"] == s["rabi_kHz"]}
        short = next(r for r in d["published"]["rows"] if r["shape"] == "blackman")
        read, true = {a["delta_kHz"]: RC.read_sidebands(s["kHz"], a["share"]) for a in s["after"]}, {delta: r["n"][-1] for delta, r in long.items()}
        axis = max(true)                                             # the pulses at the axial frequency on the axis, as the paper states, and the others, within the sideband of the atoms
        within = sorted(k for k in true if k != axis)
        v.update(spec_rabi="%.0f" % s["rabi_kHz"], spec_us="%.0f" % s["us"], spec_chi="%.1f" % s["fit"][0], after_chi="%.0f to %.0f" % (min(a["fit"][0] for a in s["after"]), max(a["fit"][0] for a in s["after"])),
                 pub_axial="%.0f" % d["published"]["axial_kHz"], within_low="%.0f" % within[0], within_high="%.0f" % within[-1], read_axis="%.2f" % read[axis], read_low="%.2f" % min(read[k] for k in within), read_high="%.2f" % max(read[k] for k in within), true_axis="%.1f" % true[axis],
                 more_low="%.1f" % min(true[k] / read[k] for k in true), more_high="%.1f" % max(true[k] / read[k] for k in true), cold_axis="%.0f" % (100 * long[axis]["P0"]), hot_quanta="%.0f" % (true[axis] / (1 - long[axis]["P0"])),
                 tried_low="%.2f" % min(true.values()), tried_high="%.1f" % max(true.values()), pub_short=pages.sci(short["n"][-1], 0))
    if "remaining" in d:
        stay = hot_share(d["remaining"])[max(d["remaining"]["delta_kHz"])]
        v.update(near_hot="%.0f" % (100 * stay[-1][1]), far_hot="%.0f" % (100 * stay[1][1]))
    if "motion" in d:
        q = d["motion"]
        at = {t_: i for i, t_ in enumerate(q["times_us"])}
        for name, key in (("end", "end"), ("m = 0", "zero"), ("pulses of 120 us", "long")):          # moved_KEY_US and orbit_KEY_US, <n> of the wave functions and of the orbits
            if name in q["schemes"]:
                for us in (200.0, 500.0, 1000.0, 2000.0):
                    s = q["schemes"][name]
                    v.update({"moved_%s_%.0f" % (key, us): with_error(s["whole"]["n"][at[us]], s["whole"]["sem"][at[us]]), "orbit_%s_%.0f" % (key, us): with_error(s["orbits"]["n"][at[us]], s["orbits"]["sem"][at[us]])})
        v["motion_atoms"] = "%d" % q["atoms"]
        v["nonadiabatic"] = pages.sci(quantum_3d.nonadiabatic(), 0)
    for (name, start), q in rows.items():
        k = "%s_%s" % (TAG[name], start)
        v.update({"n_" + k: pages.pm(q["n_window"], q["sem_window"]), "p_" + k: two(q["n_window"]), "lost_" + k: "%.1f" % (100 * q["lost_10ms"]),
                  "photons_" + k: "%.0f" % q["photons"], "ground_" + k: "%.0f" % ground(q, share[start]), "bound_" + k: "%.0f" % ground(q, 1.0)})
        for ms in (1, 3, 5):
            i = int(np.argmin(np.abs(np.array(q["times_us"]) - 1e3 * ms)))
            v["ms%d_%s" % (ms, k)] = two(q["n_t"][i])
        if name in NAMES:
            x = dict(zip([row[0] for row in run.SETTINGS[name]], q["x"]))
            for key, value in x.items():
                v["%s_%s" % (key.split(" (")[0].replace(", ", "_").replace(" ", "_").replace("=", "").replace("__", "_"), k)] = "%.0f" % value if value > 10 else "%.1f" % value
            if "pulse (us)" in x:
                v["cycles_" + k] = "%.0f" % float("%.2g" % (1e4 / (ran(x["pulse (us)"]) + ran(x["pump time (us)"]))))
    v["at_bound"] = ("neither", "one", "each")[sum(k.startswith("swept") and k.endswith("default") and q["x"][1] < 40.5 for k, q in d["final"].items())]
    v["sideband"], v["second"] = ("%.0f" % f for f in sidebands(0.0))
    v.update(degenerate())
    v["heat_on"], v["heat_off"] = (two(n) for n in pump_test(d))
    if "search" in d:
        v["estimate_gap"] = "%.0f" % estimate_gap(d)
    for name, rows in d.get("errors", {}).items():                  # e_db20_, e_mG-20_ and e_power+10_ with the scheme, and factor_ over the cloud without an error
        base = rows[0]["n_window"]
        for r in rows[1:]:
            k = "%s_%s" % ({"e": "db%g" % r["value"], "f": "mG%+g" % r["value"], "R": "power%+g" % r["value"], "u": "update%g" % r["value"]}[r["kind"][0]] + ("_on1" if "on F = 1" in r["kind"] else "_on2" if "on F = 2" in r["kind"] else ""), TAG[name])
            v.update({"e_" + k: two(r["n_window"]), "factor_" + k: "%.1f" % (r["n_window"] / base)})
    for (iso, name), key in ((("87", "end"), "end"), (("87", "m = 0"), "zero"), (("85", "end"), "heavy")):          # pairs.json: SCHEME_START, _20, _10 (dB) and _mG10 to _mG100
        for r in d.get("pairs", {}).get(iso, {}).get(name, []):
            v["%s_%s" % (key, "%g" % r["extinction_dB"] if r["extinction_dB"] else "mG%g" % r["scatter_mG"] if r["scatter_mG"] else r["start"])] = two(r["n_window"])
    purity = overview.configurations(os.path.dirname(os.path.dirname(HERE)))["purity"]["D2 tone"]          # of the design of chapter 13
    v.update({"eit_db%g" % dB: two(max(n for x, n, _ in purity if x == dB)) for dB in (20.0, 10.0)})
    there = lambda chapter, file: O.load(os.path.join(os.path.dirname(HERE), chapter, "results"), file)          # EIT cooling with settings of its own: at 10 dB, and from 400/60 uK after 3 ms
    own = overview.alike(os.path.dirname(os.path.dirname(HERE)))          # the common search of chapter 14
    v.update({"own_" + key: two(own[name][10.0]["n_window"]) for key, name in (("pair", "D2 stretched, EOM"), ("clock", "D2 clock, EOM"))}, own_clock_pure=two(own["D2 clock, EOM"][None]["n_window"]))
    r = next(r for r in there("37_best_scheme", "light.json")["D2 stretched"] if (r["start"], r["extinction_dB"], r["scatter_mG"]) == ("hotter", None, 0.0))
    v["ms3_free_hotter"] = two(r["n_t"][r["times_us"].index(3e3)])
    if "final" in d:                                                # the power of each Raman beam in the fiber at the settings from 200/30 uK, from the design of chapter 15
        budget = O.load(os.path.join(os.path.dirname(HERE), "15_raman_thermometry", "results"), "design.json")["budget"]
        for name in NAMES:
            q = d["final"].get("%s; default" % name)
            if q and not name.startswith("continuous"):
                v["beam_" + TAG[name]] = two(1e-3 * np.mean(budget["powers_uW"]) * q["x"][-4] / budget["raman_peak_kHz"])
        x, linewidth = d["final"]["one frequency; default"]["x"], 1e3 * C.D2["gamma_MHz"]          # kHz. The photons of both beams follow from the light shift that they share: its share linewidth / detuning
        rate = 2e3 * np.pi * linewidth * abs(budget["common_shift_kHz"]) / (1e6 * budget["detuning_GHz"]) * x[2] / budget["raman_peak_kHz"]          # 1/s, at the peak on the axis
        v["raman_photons"] = "%.0f" % (100 * 1e-2 * rate * 0.42 * ran(x[1]) / (ran(x[1]) + ran(x[3])) * budget["mean_profile"])          # from every hundred atoms, in the 10 ms
        v["beam_shift"] = ("%.1f" % (budget["light_shift_kHz"] * d["final"]["one frequency; default"]["x"][-4] / budget["raman_peak_kHz"])).replace("-", "−")
    return v


def pump_test(d):
    """the estimate of <n> from 200/30 uK with the pulses of one frequency at their settings, as it is and without the excitation of |1,-1> by the pumping tone on F = 1"""
    light, pulses, cycle = run.sequence("one frequency", d["final"]["one frequency; default"]["x"])

    class Dark(RC.Core):
        def pumping(self, pumps, B_G, p):
            first, rest = (super(Dark, self).pumping(q, B_G, p) for q in (pumps[:1], pumps[1:]))
            a, b = (np.diff(np.vstack([np.zeros(8), q["cumulative"]]), axis=0) * q["rate"] for q in (first, rest))
            a[:, self.home] = 0.0
            weight = np.vstack([a, b])
            return dict(rate=weight.sum(axis=0), channels=first["channels"] + rest["channels"], cumulative=np.cumsum(weight, axis=0) / np.maximum(weight.sum(axis=0), 1e-300))
    out, whole = [], RC.Core
    for core in (whole, Dark):
        RC.Core = core
        out.append(float(RC.Estimate("default", run.LEVELS["default"], par.CLOCK_FIELD_G)(light, pulses[0], cycle[1][1])[0][-1]))
    RC.Core = whole
    return tuple(out)


def estimate_gap(d):
    """the largest difference between the estimate of the search and the whole model at the settings where the search of the estimate ends, in percent of the whole model"""
    return max(100 * abs(q["estimate"][-1]["n"] / q["whole"][0]["start"] - 1) for q in d["search"].values() if q["estimate"])


def degenerate(polarization_deg=45.0, tilt_deg=15.0):
    """the coupling of |1,m; n> to |1,m-1; n-1> by the vector light shift of a lattice whose two linear polarizations stand at polarization_deg, in a field tilted by tilt_deg from the fiber, Eq. (36.2),
    and the field at which the two states are degenerate for an atom on the axis"""
    full = structure.circular_field_G(trap.depth_MHz())                          # the field that the lattice equals if its light is circular (G)
    z0 = 1e6 * np.sqrt(C.HBAR / (2 * C.MASS * 2e3 * np.pi * trap.axial_frequency_kHz()))          # um
    k = 2 * np.pi / (1e-3 * config.TRAP_WAVELENGTH_NM)                           # rad/um
    per_G = 1e3 * abs(field_noise.slopes(1.0, trap.depth_MHz())[structure.STATES.index((1, -1))])          # kHz/G of |1,-1>
    rabi = 2 * per_G * abs(full) * np.sin(np.deg2rad(polarization_deg)) * k * z0 * np.sin(np.deg2rad(tilt_deg)) / np.sqrt(2)
    edge = sidebands(0.0)[0] - sidebands(10.0)[0]
    moved, free = (100 * RS.one_frequency(along=q) for q in (True, False))          # two further beams of one frequency in place of the lattice
    return dict(dr_moved="%.0f" % moved, dr_moved_free="%.0f" % free, dr_rabi="%.1f" % rabi, dr_field="%.2f" % (trap.axial_frequency_kHz() / per_G), dr_full="%.2f" % abs(full), dr_spread="%.0f" % edge, dr_angle="%.0f" % polarization_deg, dr_tilt="%.0f" % tilt_deg,
                dr_pi="%.0f" % (100 * 0.5 * np.sin(np.deg2rad(tilt_deg)) ** 2))


def settings_block(d):
    """Table 36.1: the settings of every scheme"""
    out = ["| Scheme | Detuning (kHz) | Pulse (µs) | Ω_R/2π (kHz) | Pumping (µs) | F = 2 tones (MHz) | F = 1 tone (MHz) |", "|---|---|---|---|---|---|---|"]
    for name in NAMES:
        x = d["final"]["%s; default" % name]["x"]
        if len(x) == 4:                                            # the light stays on
            x = [x[0], None, x[1], None] + list(x[2:])
        head = ("%.0f" % x[0], "–" if x[1] is None else "%.0f" % ran(x[1])) if len(x) == 6 else ("%.0f to %.0f" % (x[0], x[1]), "%.0f" % ran(x[2]))
        out.append("| %s | %s | %s | %.0f | %s | %.1f | %.1f |" % ((NAMES[name].replace("Raman, ", ""),) + head + (x[-4], "–" if x[-3] is None else "%.0f" % ran(x[-3])) + tuple(x[-2:])))
    return "\n".join(out)


def page_content():
    d = load("final", "search", "errors")
    values, blocks = page_values(d), dict(settings=settings_block(d))
    contents = lambda page: pages.contents_block(os.path.join(HERE, page))
    return pages.restrict(HERE, {"README.md": (dict(nav=pages.nav_block(HERE, "README.md")), values),
                                 "APPENDIX.md": (dict(nav=pages.nav_block(HERE, "APPENDIX.md"), contents=contents("APPENDIX.md"), **blocks), values),
                                 "VALIDATION.md": (dict(nav=pages.nav_block(HERE, "VALIDATION.md"), contents=contents("VALIDATION.md")), values)})


if __name__ == "__main__":
    d = load("final", "errors")
    for key, draw in FIGURES.items():
        if all(k in d for k in {"across": ("across", "remaining"), "tests": ("published", "whole", "motion")}.get(key, (key if key in ("errors", "pairs", "published", "whole") else "final",))) and (not sys.argv[1:] or key in sys.argv[1:]):
            draw(d)
    if not sys.argv[1:]:
        pages.sync_all(HERE, page_content())
