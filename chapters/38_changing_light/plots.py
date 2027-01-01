"""The figures of chapter 38 and the generated parts of its pages, all from the files in results/ that run.py writes:

    python plots.py

Fig. 38.1 (images/fig1_ramps.png): the power and the frequency of each tone against the time, for both pairs of the D2 line.
Fig. 38.2 (images/fig2_held.png): the light of the start and that of the end held, against the ramp between them.
Fig. 38.3 (images/fig3_time.png): <n> of the moving clouds in constant and in changing light from three initial temperatures.
Fig. 38.4 (images/fig4_parameters.png): the programs of a few parameters of the laboratory.
Fig. 38.5 (images/fig5_gains.png): what a program gains in each light, and with several atoms in a site.
Fig. 38.6 (images/fig6_servo.png): <n> with one parameter of the laboratory off.

The numbers that the pages quote are page_values(), written into their markers by core.pages.sync_all.
"""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads, so that a redraw is byte-identical
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
import numpy as np                                                 # noqa: E402
import config                                                      # noqa: E402
from core import figures, free as F, optimize as O, overview, pages, style          # noqa: E402

CHAPTER, ROOT = 38, os.path.dirname(HERE)
IMAGES, RESULTS = os.path.join(HERE, "images"), os.path.join(HERE, "results")
two = pages.plain
FILES = ("searches", "clouds", "frozen", "held", "lab", "servo", "shared", "tests", "design", "aom")
SCHEMES = {"D2 clock": F.clock(2), "D2 stretched": F.stretched(), "D1 two probes": F.clock(2, second=True), "D1 stretched": F.stretched()}
SAID = {"D2 clock": "D2 line, clock pair", "D2 stretched": "D2 line, stretched pair", "D1 two probes": "D1 line, two probes", "D1 stretched": "D1 line, stretched pair",
        "modulators": "clock pair with the EOM", "pair of the modulators": "stretched pair with the EOM"}
STARTS = ("colder", "default", "hotter")
TONES = {"control": ("control", "-"), "probe": ("probe", style.DASHED), "dark-state pump": ("pump on F = 1", "-"), "F = 2 repumper": ("repumper on F = 2", style.DASHED), "second probe": ("second probe", style.DASHED)}
LOOK = {"constant": (style.OKABE_ITO["blue"], style.DASHED, "o"), "ramp": (style.OKABE_ITO["vermilion"], "-", "s")}


def load(*names):
    return {n: O.load(RESULTS, n + ".json") for n in names or FILES if os.path.exists(os.path.join(RESULTS, n + ".json"))}


def path(*names):
    return [os.path.join(RESULTS, n + ".json") for n in names]


def tones(case, x, a, tau_ms, times_ms):
    """{tone: (power over that at the end, shift of the frequency from the end in MHz)} of a ramp at the times"""
    p = F.FreeProblem(SCHEMES[case], case[:2])
    end = p.settings(np.array(x, float)).fixed
    out = {t.name: ([], []) for t in end}
    for t in times_ms:
        for u, v in zip(p.settings(np.array(x, float) + np.array(a, float) * np.exp(-t / tau_ms)).fixed, end):
            out[u.name][0].append((u.rabi0_MHz / v.rabi0_MHz) ** 2)
            out[u.name][1].append(u.f_MHz - v.f_MHz)
    return {k: tuple(np.array(q) for q in v) for k, v in out.items()}


def ramps_figure(d):
    """the power and the frequency of each tone against the time, for the two pairs of the D2 line from 200/30 uK"""
    fig, axs = style.figure("two", 9.4, nrows=2, ncols=2, sharex=True, sharey="row")
    fig.subplots_adjust(left=0.09, right=0.985, bottom=0.115, top=0.855, wspace=0.07, hspace=0.12)
    t = np.linspace(0, 8, 161)
    for column, case in zip(axs.T, ("D2 stretched", "D2 clock")):
        s = d["searches"][case]["default"]["ramp"]
        for name, (power, shift) in tones(case, s["x"], s["a"], s["tau_ms"], t).items():
            said, ls = TONES[name]
            column[0].plot(t, power, color=style.COLOR[name], ls=ls, lw=style.DATA_PT, label=said)
            column[1].plot(t, shift, color=style.COLOR[name], ls=ls, lw=style.DATA_PT)
        column[0].set(yscale="log", title=SAID[case])
        column[0].title.set_fontsize(style.LABEL_PT)
        column[1].set(xlabel="time (ms)", xlim=(0, 8))
    axs[0, 0].set_ylabel("relative power")
    axs[1, 0].set_ylabel("shift (MHz)")
    fig.legend(*axs[0, 0].get_legend_handles_labels(), loc="upper center", ncol=4, frameon=False, fontsize=style.TICK_PT)
    for ax, letter in zip(axs.flat, "abcd"):
        style.panel(ax, letter, x=0.0, y=1.02)
    figures.save(fig, IMAGES, "fig1_ramps", path("searches"))


def time_figure(d):
    """<n> of the clouds in constant and in changing light against the time, from three initial temperatures"""
    cases = [c for c in ("D2 stretched", "D2 clock", "pair of the modulators", "modulators", "D1 stretched", "D1 two probes") if all("%s, ramp" % s in d["clouds"].get(c, {}) for s in STARTS)]
    fig, axs = style.figure("two", 1.9 + 4.3 * len(cases), nrows=len(cases), ncols=3, sharex=True, sharey=True, squeeze=False)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=1.05 / (1.9 + 4.3 * len(cases)), top=1 - 1.35 / (1.9 + 4.3 * len(cases)), wspace=0.07, hspace=0.12)
    for i, (row, case) in enumerate(zip(axs, cases)):
        for ax, start in zip(row, STARTS):
            for kind, (color, ls, marker) in LOOK.items():
                r = d["clouds"][case]["%s, %s" % (start, kind)]
                ax.plot(1e-3 * np.array(r["times_us"]), r["n_t"], color=color, ls=ls, marker=marker, ms=3.4, lw=style.DATA_PT, label={"constant": "constant light", "ramp": "changing light"}[kind])
            if i == 0:
                ax.set_title("%.0f/%.0f µK" % tuple(config.STARTS[start]), fontsize=style.LABEL_PT)
            ax.set(yscale="log", ylim=(0.002, 5), xlim=(0, 10.4))
        row[0].set_ylabel("⟨n⟩, %s" % SAID[case])
    for ax in axs[-1]:
        ax.set_xlabel("cooling time (ms)")
    fig.legend(*axs[0, 0].get_legend_handles_labels(), loc="upper center", ncol=2, frameon=False, fontsize=style.TICK_PT)
    for ax, letter in zip(axs.flat, "abcdefghijkl"):
        style.panel(ax, letter, x=0.0, y=1.02)
    figures.save(fig, IMAGES, "fig3_time", path("clouds"))


def held_figure(d):
    """the estimate with the light of the start and with that of the end of the ramp held, with the ramp and in the best constant light, from 200/30 uK, up to 50 ms. The line marks the 10 ms of the searches"""
    fig, axs = style.figure("two", 7.0, ncols=2, sharey=True)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.155, top=0.84, wspace=0.07)
    look = {"start": ("light of the start, held", style.OKABE_ITO["orange"], style.DOTTED), "end": ("light of the end, held", style.OKABE_ITO["sky_blue"], style.DOTTED), "constant": ("best constant light",) + LOOK["constant"][:2],
            "ramp": ("ramp from the one to the other",) + LOOK["ramp"][:2]}
    for ax, case, letter in zip(axs, ("D2 stretched", "D2 clock"), "ab"):
        for name, (said, color, ls) in look.items():
            q = d["held"][case]["default, %s" % name]
            ax.plot(1e-3 * np.array(q["times_us"]), q["n"], color=color, ls=ls, lw=style.DATA_PT, label=said)
        ax.axvline(10, color=style.FRAME, lw=0.6, zorder=0)
        ax.set(xscale="log", yscale="log", ylim=(0.002, 3), xlim=(0.1, 50), xlabel="cooling time (ms)", title=SAID[case], xticks=[0.1, 1, 10], xticklabels=["0.1", "1", "10"])
        ax.title.set_fontsize(style.LABEL_PT)
        style.panel(ax, letter, x=0.0, y=1.02)
    axs[0].set_ylabel("⟨n⟩, estimate")
    fig.legend(*axs[0].get_legend_handles_labels(), loc="upper center", ncol=4, frameon=False, fontsize=style.TEXT_MIN_PT, columnspacing=1.4)
    figures.save(fig, IMAGES, "fig2_held", path("held"))


PROGRAMS = (("constant", "constant light"), ("laser", "frequency of the laser"), ("probe power", "power of the probe"), ("laser and probe", "power of the probe,\nfrequency of the laser"), ("powers of probe and pumps", "powers of probe\nand pumps"),
            ("laser, probe and control", "powers of probe and control,\nfrequency of the laser"), ("every setting", "every setting"))


def program_rows(d, case, start):
    """[(name, estimate, mean cloud or None)] of constant light, of the programs of a few parameters and of that of every setting"""
    s, clouds, lab = d["searches"][case][start], d["clouds"].get(case, {}), d["lab"].get(case, {})
    out = []
    for name, _ in PROGRAMS:
        if name in ("constant", "every setting"):
            kind = "constant" if name == "constant" else "ramp"
            out.append((name, s[kind]["n"], clouds.get("%s, %s" % (start, kind))))
        else:
            q = lab.get("%s, %s" % (start, name))
            out.append((name, q and q["n"], q and q.get("cloud")))
    return out


def parameters_figure(d):
    """<n> with programs of a few parameters, in moving clouds and in the estimate, for both pairs of the D2 line"""
    cases = [c for c in ("D2 stretched", "D2 clock") if c in d["lab"]]
    fig, axs = style.figure("two", 7.4, ncols=len(cases), sharey=True, squeeze=False)
    fig.subplots_adjust(left=0.225, right=0.985, bottom=0.145, top=0.83, wspace=0.06)
    looks = {"default": (style.OKABE_ITO["vermilion"], "s", -0.13), "hotter": (style.OKABE_ITO["blue"], "^", 0.13)}
    for ax, case, letter in zip(axs[0], cases, "ab"):
        for start, (color, marker, off) in looks.items():
            if start not in d["searches"][case]:
                continue
            rows = program_rows(d, case, start)
            y = np.arange(len(rows)) + off
            said = "from %.0f/%.0f µK" % tuple(config.STARTS[start])
            have = [k for k, q in enumerate(rows) if q[2]]
            ax.errorbar([1e3 * rows[k][2]["n_window"] for k in have], y[have], xerr=[1e3 * rows[k][2]["sem_window"] for k in have], color=color, marker=marker, ms=4.4, ls="none", capsize=2, lw=style.DATA_PT, label="moving cloud " + said)
            have = [k for k, q in enumerate(rows) if q[1]]
            ax.plot([1e3 * rows[k][1] for k in have], y[have], color=color, marker=marker, mfc="white", ms=4.4, ls="none", label="estimate " + said)
        ax.set(xlabel="⟨n⟩ (10⁻³)", title=SAID[case], ylim=(len(PROGRAMS) - 0.5, -0.5), yticks=[])
        ax.title.set_fontsize(style.LABEL_PT)
        ax.set_xlim(left=0)
        style.panel(ax, letter, x=0.0, y=1.02)
    figures.row_names(axs[0, 0], range(len(PROGRAMS)), [q for _, q in PROGRAMS])
    fig.legend(*axs[0, 0].get_legend_handles_labels(), loc="upper center", ncol=4, frameon=False, fontsize=style.TEXT_MIN_PT, columnspacing=1.2)
    figures.save(fig, IMAGES, "fig4_parameters", path("lab", "searches", "clouds"))


GAINS = {"D2 stretched": "stretched pair,\nfree tones, D2 line", "D2 clock": "clock pair,\nfree tones, D2 line", "pair of the modulators": "stretched pair in 50 G,\nEOM, D2 line", "modulators": "clock pair,\nEOM, D2 line",
         "D1 stretched": "stretched pair,\nfree tones, D1 line", "D1 two probes": "two probes,\nfree tones, D1 line"}


def gains_figure(d):
    """what a program gains in each light, in the moving clouds after 3 ms (a) and from 7 to 10 ms (b), and the estimate of the stretched pair of the D2 line against the number of partners in the site (c)"""
    cases = [c for c in GAINS if "default, ramp" in d["clouds"].get(c, {})]
    tall = 3.4 + 1.02 * len(cases)
    fig, (ax, bx, cx) = style.figure("two", tall, ncols=3, gridspec_kw=dict(width_ratios=(1, 1, 1.05)))
    fig.subplots_adjust(left=0.155, right=0.985, bottom=1.15 / tall, top=1 - 1.75 / tall, wspace=0.1)
    box = cx.get_position()
    cx.set_position([box.x0 + 0.05, box.y0, box.width - 0.05, box.height])
    looks = {"default": (style.OKABE_ITO["vermilion"], "s", -0.16), "hotter": (style.OKABE_ITO["blue"], "^", 0.16)}
    for a, value in ((ax, lambda q: q["n_t"][q["times_us"].index(3e3)]), (bx, lambda q: q["n_window"])):
        for y, case in enumerate(cases):
            for start, (color, marker, off) in looks.items():
                pair = [d["clouds"][case].get("%s, %s" % (start, kind)) for kind in ("constant", "ramp")]
                if not all(pair):
                    continue
                before, after = map(value, pair)
                a.annotate("", (after, y + off), (before, y + off), arrowprops=dict(arrowstyle="-|>", color=color, lw=0.9, shrinkA=0, shrinkB=0, mutation_scale=6), zorder=2)
                a.plot([before], [y + off], ls="none", marker=marker, ms=4.2, mfc="white", color=color, zorder=3)
        a.set(xscale="log", ylim=(len(cases) - 0.5, -0.5), yticks=[])
        for y in range(1, len(cases)):
            a.axhline(y - 0.5, color=style.LIGHT, lw=0.6, zorder=0)
    figures.row_names(ax, range(len(cases)), [GAINS[c] for c in cases])
    ax.set(xlabel="⟨n⟩ after 3 ms", xlim=(0.004, 0.3), xticks=[0.01, 0.1], xticklabels=["0.01", "0.1"])
    bx.set(xlabel="⟨n⟩ from 7 to 10 ms", xlim=(0.003, 0.04), xticks=[0.005, 0.01, 0.03], xticklabels=["0.005", "0.01", "0.03"])
    bx.xaxis.set_minor_formatter(style.plt.NullFormatter())
    look = {"constant, alone": ("constant, for one atom",) + LOOK["constant"], "ramp, alone": ("program, for one atom",) + LOOK["ramp"],
            "constant, together": ("constant, for 1.4 partners", style.OKABE_ITO["sky_blue"], style.DOTTED, "^"), "ramp, together": ("program, for 1.4 partners", style.OKABE_ITO["orange"], style.DOTTED, "D")}
    for name, (said, color, ls, marker) in look.items():
        q = d["shared"]["D2 stretched"][name]
        cx.plot(q["partners"], q["n"], color=color, ls=ls, lw=style.DATA_PT, label=said)
        if "cloud" in q:
            cx.errorbar([1.4], [q["cloud"]["n_window"]], [q["cloud"]["sem_window"]], color=color, marker=marker, ms=4.2, ls="none", elinewidth=0.9)
    cx.set(yscale="log", ylim=(0.002, 0.08), xlim=(0, 5), xlabel="partners in a site", yticks=[0.003, 0.01, 0.03], yticklabels=["0.003", "0.01", "0.03"])
    cx.yaxis.set_minor_formatter(style.plt.NullFormatter())
    cx.set_ylabel("⟨n⟩", labelpad=1)
    said = {s: "from %.0f/%.0f µK" % tuple(config.STARTS[s]) for s in looks}
    fig.legend([style.plt.Line2D([], [], color=c, marker=m, mfc="white", ms=4.2, ls="none") for c, m, _ in looks.values()], [said[s] for s in looks], loc="upper left", bbox_to_anchor=(0.15, 1.0), ncol=2,
               frameon=False, fontsize=style.TEXT_MIN_PT, columnspacing=1.0, handletextpad=0.3)
    fig.legend(*cx.get_legend_handles_labels(), loc="upper right", bbox_to_anchor=(0.995, 1.0), ncol=2, frameon=False, fontsize=style.TEXT_MIN_PT, columnspacing=1.0, handlelength=1.6)
    for a, letter in zip((ax, bx, cx), "abc"):
        style.panel(a, letter, x=0.0, y=1.03)
    figures.save(fig, IMAGES, "fig5_gains", path("clouds", "shared"))


ERRORS = (("lattice", "power of the lattice (percent)", 100), ("all", "power of all the tones (percent)", 100), ("first", "power of the control or\nof the Raman beams (percent)", 100),
          ("laser", "frequency of the laser (MHz)", 1), ("split", "difference of the two frequencies (kHz)", 1), ("field", "field (mG)", 1))
FOUR = {"end": ("pulses on |1,−1⟩", "#882255", "o", "-"), "m = 0": ("pulses on |1,0⟩", "#332288", "^", style.DASHED), "D2 stretched": ("EIT, stretched pair", style.OKABE_ITO["vermilion"], "D", "-"),
        "D2 clock 2": ("EIT, clock pair", style.COLOR["D2 line"], "s", style.DASHED)}


def servo_figure(d):
    """<n> of the four schemes with one parameter of the laboratory off, over that with exact light, at 20 dB"""
    fig, axs = style.figure("two", 9.8, nrows=2, ncols=3, sharey=True)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.115, top=0.89, wspace=0.08, hspace=0.58)
    s = d["servo"]
    for ax, (parameter, said, scale), letter in zip(axs.flat, ERRORS, "abcdef"):
        q = s["parameters"][parameter]
        for name, (label, color, marker, ls) in FOUR.items():
            x = [scale * v for v in q["offset"]] + [0.0]
            y = [np.nan if v is None else v / s["exact"][name] for v in q["n"][name]] + [1.0]
            order = np.argsort(x)
            ax.plot(np.array(x)[order], np.array(y)[order], color=color, marker=marker, ls=ls, ms=3.6, lw=style.DATA_PT, label=label)
        ax.axhline(1, color=style.FRAME, lw=0.5, zorder=0)
        ax.set(yscale="log", ylim=(0.8, 5), xlabel=said, yticks=[1, 2, 4], yticklabels=["1", "2", "4"], xticks=[scale * v for v in q["offset"] if scale == 100 or abs(v) != 5 or parameter == "laser"] + [0])
        ax.minorticks_off()
        style.panel(ax, letter, x=0.0, y=1.02)
    for ax in axs[:, 0]:
        ax.set_ylabel("relative ⟨n⟩")
    fig.legend(*axs[0, 0].get_legend_handles_labels(), loc="upper center", ncol=4, frameon=False, fontsize=style.TICK_PT)
    figures.save(fig, IMAGES, "fig6_servo", path("servo"))


SETTINGS = {"log10 Delta/2pi (MHz)": "detuning Δ of the pair", "log10 of the ratio of the Rabi frequencies": "ratio of the two Rabi frequencies", "epsilon/2pi (kHz)": "offset ε of the narrow resonance", "delta_eff/2pi (kHz)": "two-photon detuning"}


def aom_figure(d):
    """the estimate of the clock pair in the light of one EOM against the shift of the returned light, with the other settings optimized at each value"""
    fig, ax = style.figure("one", 6.2)
    fig.subplots_adjust(left=0.165, right=0.97, bottom=0.17, top=0.86)
    for name, said, color, marker, ls in (("10 dB", "10 dB", style.OKABE_ITO["vermilion"], "s", style.DASHED), ("pure", "pure light", style.OKABE_ITO["blue"], "o", "-")):
        rows = d["aom"][name]                                      # nan, a gap of the line, where the model has no estimate
        ax.plot([0.5 * abs(q["f_A_MHz"]) for q in rows], [np.nan if q["n"] is None else q["n"] for q in rows], color=color, marker=marker, ms=4.2, ls=ls, label=said)
    ax.axvline(99.1, color=style.MUTED, lw=0.7, ls=style.DASHED, zorder=0)
    ax.set(yscale="log", xlabel="frequency of the AOM (MHz)", ylabel="⟨n⟩ in the estimate")
    ax.set_yticks([0.02, 0.05, 0.1, 0.2], ["0.02", "0.05", "0.1", "0.2"])
    ax.yaxis.set_minor_formatter(style.plt.NullFormatter())
    fig.legend(*ax.get_legend_handles_labels(), loc="upper center", ncol=2, frameon=False, fontsize=style.TICK_PT)
    figures.save(fig, IMAGES, "figA1_aom", path("aom"))


def frozen_table(d):
    """Table 38.1: the estimate with one setting held at its last value, over that of the whole program"""
    columns = [(c, s) for c in ("D2 stretched", "D2 clock") for s in ("default", "hotter") if s in d["frozen"].get(c, {})]
    head = ["Setting held"] + ["%s, %.0f/%.0f µK" % ((SAID[c].split(", ")[1],) + tuple(config.STARTS[s])) for c, s in columns]
    names = d["frozen"][columns[0][0]][columns[0][1]]["names"]
    lines = ["| " + " | ".join(head) + " |", "|---" * len(head) + "|"]
    for k, name in enumerate(names):
        if name.startswith("B ("):
            continue
        said = SETTINGS.get(name) or name.replace("log10 rabi0 of the ", "power of the ").split(" (MHz)")[0].split("/2pi")[0].replace("dark-state pump", "pump on F = 1").replace("F = 2 repumper", "repumper on F = 2")
        lines.append("| " + " | ".join([said] + ["%.1f" % (d["frozen"][c][s]["without"][k] / d["frozen"][c][s]["ramp"]) for c, s in columns]) + " |")
    return "\n".join(lines)


def page_values(d):
    """c_ and r_CASE_START, <n> of the clouds in constant light and with the ramp, c2_ and r2_ the same after 2 ms, gain_ the gain in percent, and the numbers of the programs, of the lights held and of the tests"""
    v, short = {}, {"D2 stretched": "stretched", "D2 clock": "clock", "D1 two probes": "d1_clock", "D1 stretched": "d1_stretched", "modulators": "modulators", "pair of the modulators": "pair50"}
    for case, rows in d.get("clouds", {}).items():
        for start in STARTS:
            got = {k: rows.get("%s, %s" % (start, kind)) for k, kind in (("c", "constant"), ("r", "ramp"))}
            for k, q in got.items():
                if q:
                    v["%s_%s_%s" % (k, short[case], start)] = two(q["n_window"])
                    v.update({"%s%d_%s_%s" % (k, ms, short[case], start): two(q["n_t"][q["times_us"].index(1e3 * ms)]) for ms in (2, 3)})
            if all(got.values()):
                v["gain_%s_%s" % (short[case], start)] = "%.0f" % (100 * (1 - got["r"]["n_window"] / got["c"]["n_window"]))
                e = d["searches"][case][start]
                v.setdefault("gain_estimate_%s" % short[case], "%.0f" % (100 * (1 - e["ramp"]["n"] / e["constant"]["n"])))
    ratio = [rows["%s, %s" % (s, kind)]["n_window"] / d["searches"][case][s]["constant" if kind == "constant" else "ramp"]["n"] for case, rows in d.get("clouds", {}).items() for s in STARTS for kind in ("constant", "ramp")
             if "%s, %s" % (s, kind) in rows]
    if ratio:
        v.update(ratio_low="%.1f" % min(ratio), ratio_high="%.1f" % max(ratio))
    for case in ("D2 stretched", "D2 clock"):
        s, k = d["searches"][case]["default"], short[case]
        got = tones(case, s["ramp"]["x"], s["ramp"]["a"], s["ramp"]["tau_ms"], [0.0])
        v.update({"probe_" + k: "%.0f" % got["probe"][0][0], "laser_" + k: "%.0f" % abs(got["control"][1][0]), "repumper_" + k: "%.0f" % (100 * got["F = 2 repumper"][0][0]), "tau_" + k: "%.1f" % s["ramp"]["tau_ms"], "again_" + k: two(s["constant"]["n"])})
        if "held" in d:
            h = {n: d["held"][case]["default, " + n] for n in ("start", "end", "ramp", "constant")}
            at = lambda n, us: h[n]["n"][h[n]["times_us"].index(us)]
            v.update({"start_1500_" + k: two(at("start", 1500.0)), "start_limit_" + k: two(h["start"]["n"][-1]), "end_limit_" + k: two(h["end"]["n"][-1]), "limit_gain_" + k: "%.0f" % (100 * (1 - h["end"]["n"][-1] / h["constant"]["n"][-1]))})
        if "tests" in d:
            v.update({"zero_" + k: two(d["tests"][case]["zero"]["n_window"]), "fine_" + k: two(d["tests"][case]["fine"]["n_window"]), "same_c_" + k: two(d["tests"][case].get("constant", d["clouds"][case]["default, constant"])["n_window"]), "same_r_" + k: two(d["tests"][case].get("ramp", d["clouds"][case]["default, ramp"])["n_window"]), "known_" + k: two(d["tests"]["known"][case]["default"])})
    brief = {"laser": "chirp", "probe power": "probe", "laser and probe": "laser", "laser, probe and control": "three", "powers of probe and pumps": "pumps"}
    for case, rows in d.get("lab", {}).items():                    # the programs of a few parameters: <n> of the clouds, the estimates, and the parameters at the start
        for name, q in rows.items():
            start, name = name.split(", ", 1)
            if start != "default" or name not in brief:
                continue
            k = "%s_%s" % (brief[name], short[case])
            if "cloud" in q:
                v["lab_" + k] = two(q["cloud"]["n_window"])
            v.update({"labe_" + k: two(q["n"]), "labp_" + k: "%.0f" % np.exp(q["y"][1]), "labl_" + k: "%.0f" % abs(q["y"][0]), "labc_" + k: "%.0f" % (100 * abs(np.exp(q["y"][5]) - 1)), "labt_" + k: "%.1f" % q["tau_ms"], "labf_" + k: "%.0f" % abs(q["y"][2])})
    if "frozen" in d:                                              # the effect of one setting held at its last value
        cost = lambda case, start: {n: w / d["frozen"][case][start]["ramp"] for n, w in zip(d["frozen"][case][start]["names"], d["frozen"][case][start]["without"])}
        three = [100 * (w - 1) for n, w in cost("D2 stretched", "default").items() if w > 1.1]
        v.update(hold_repumper_clock="%.1f" % max(cost("D2 clock", "default").values()), hold_repumper_clock_hot="%.0f" % max(cost("D2 clock", "hotter").values()), hold_stretched="%.0f to %.0f" % (min(three), max(three)))
    if "design" in d:                                              # the modulators of the clock pair in the light of one EOM
        q = d["design"]["this chapter"]
        m, fields = q["modulators"], [r["n"] for r in q["rows"] if r["kind"] == "field"]
        old = {(r["kind"], r["returned"]): r["n"] for r in d["design"]["chapter 13"]["rows"] if r["kind"] != "field"}
        better = [1 - r["n"] / old[r["kind"], r["returned"]] for r in q["rows"] if r["kind"] == "returned light"]
        v.update(mod_eom="%.1f" % m["eom_MHz"], mod_beta="%.3f" % m["beta"], mod_second="%.1f" % m["second_tone_MHz"], mod_beta2="%.3f" % m["second_beta"], mod_aom="%.1f" % abs(m["aom_MHz"]), mod_field="%.2f" % q["B_G"],
                 mod_err="%.0f" % (100 * (max(fields) / fields[2] - 1)), mod_less="%.0f" % (100 * min(better)), mod_four=two(next(r["n"] for r in q["rows"] if r["kind"] == "four tones")), mod_four_old=two(old["four tones", None]))
    common = overview.alike(os.path.dirname(os.path.dirname(HERE))).get("D2 clock, EOM", {}).get(None)
    if common:                                                     # the common search of chapter 14, which goes on from there
        v.update(common_n=two(common["n_window"]), common_aom="%.0f" % (0.5 * abs(common["y"][4])))
    if "aom" in d:                                                 # the search at each shift of the returned light
        for name, k in (("pure", "pure"), ("10 dB", "10")):
            have = [q for q in d["aom"][name] if q["n"] is not None]
            best = min(have, key=lambda q: q["n"])
            near = [0.5 * abs(q["f_A_MHz"]) for q in have if q["n"] < 1.3 * best["n"]]
            v.update({"aom_best_" + k: "%.0f" % (0.5 * abs(best["f_A_MHz"])), "aom_n_" + k: two(best["n"]), "aom_from_" + k: "%.0f" % min(near), "aom_to_" + k: "%.0f" % max(near), "aom_100_" + k: two(next(q["n"] for q in have if q["f_A_MHz"] == -200.0))})
    if "shared" in d:                                              # with 1.4 partners in the site, for settings optimized for one atom and for this cloud
        q = d["shared"]["D2 stretched"]
        v.update({"sh_" + n: two(q[k]["cloud"]["n_window"]) for n, k in (("c1", "constant, alone"), ("r1", "ramp, alone"), ("c", "constant, together"), ("r", "ramp, together")) if "cloud" in q[k]})
    if "servo" in d:
        s = d["servo"]
        off = lambda parameter, scheme, low, high: [q / s["exact"][scheme] for x, q in zip(s["parameters"][parameter]["offset"], s["parameters"][parameter]["n"][scheme]) if low <= abs(x) <= high]
        most = lambda parameters, schemes, low, high: max(abs(q - 1) for k in parameters for n in schemes for q in off(k, n, low, high))
        pair = lambda q: "%.1f to %.1f" % (min(q), max(q))
        v.update(err_lattice="%.0f" % (100 * most(("lattice",), FOUR, 0, 1)), err_weak="%.0f" % (100 * most(("second", "third"), ("D2 clock 2", "D2 stretched"), 0.1, 0.1)), err_control=pair(off("first", "D2 clock 2", 0.1, 0.1)),
                 err_repumper=pair(off("fourth", "D2 clock 2", 0.1, 0.1)), err_common="%.0f" % (100 * most(("all",), ("D2 clock 2",), 0.1, 0.1)), err_laser_2="%.0f" % (100 * most(("laser",), FOUR, 2, 2)),
                 err_laser_5=pair(off("laser", "D2 clock 2", 5, 5) + off("laser", "D2 stretched", 5, 5)), err_split_10="%.0f" % (100 * most(("split",), FOUR, 10, 10)), err_split_20="%.1f" % (1 + most(("split",), FOUR, 20, 20)),
                 err_field_10="%.1f" % max(off("field", "D2 stretched", 10, 10)), err_field_20="%.1f" % max(off("field", "D2 stretched", 20, 20)), err_area="%.1f" % max(off("first", "end", 0.1, 0.1)))
    if "tests" in d:
        v["finer_estimate"] = "%.0f" % (100 * max(abs(r["intervals_16"] / r["intervals_8"] - 1) for r in d["tests"]["estimate"]))
    v.update({k: q for k, q in pages.alike_content(os.path.dirname(os.path.dirname(HERE))).items() if k in ("eq_d2_stretched_aoms_pure", "eq_d2_clock_aoms_pure")})          # constant light of the common search (chapter 14)
    return v


def page_content():
    d = load()
    values = page_values(d)
    contents = lambda page: pages.contents_block(os.path.join(HERE, page))
    return pages.restrict(HERE, {"README.md": (dict(nav=pages.nav_block(HERE, "README.md")), values), "APPENDIX.md": (dict(nav=pages.nav_block(HERE, "APPENDIX.md"), contents=contents("APPENDIX.md"), frozen=frozen_table(d)), values),
                                 "VALIDATION.md": (dict(nav=pages.nav_block(HERE, "VALIDATION.md"), contents=contents("VALIDATION.md")), values)})


FIGURES = {"ramps": (ramps_figure, ("searches",)), "time": (time_figure, ("clouds",)), "held": (held_figure, ("held",)), "parameters": (parameters_figure, ("lab", "searches", "clouds")),
           "servo": (servo_figure, ("servo",)), "gains": (gains_figure, ("clouds", "shared")), "aom": (aom_figure, ("aom",))}

if __name__ == "__main__":
    d = load()
    for name, (draw, needs) in FIGURES.items():
        if (not sys.argv[1:] or name in sys.argv[1:]) and all(k in d for k in needs):
            draw(d)
    if not sys.argv[1:]:
        pages.sync_all(HERE, page_content())
