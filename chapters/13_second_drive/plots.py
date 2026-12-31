"""The figures of chapter 13 and the generated parts of its pages, all from the files in results/ that run.py writes, beside those of chapter 12:

    python plots.py

Fig. 13.1 (images/fig1_scheme.png): the tones of one laser with the two drives of the modulator on the D2 line.
Fig. 13.2 (images/fig2_lines.png): the lines of the modulator with its two drives, on the frequency axis of the transitions, on both lines.
Fig. 13.3 (images/fig3_check.png): <n> of the cloud with the second tone around the settings of the pump laser.
Fig. 13.4 (images/fig4_options.png): <n> after 10 ms and the atoms lost without a pump, with the pump laser and with the second tone, on both lines.
Fig. 13.5 (images/fig5_tolerance.png): <n> with the second tone with an error of the field along the fiber and across it.
Fig. 13.6 (images/fig6_paths.png): the paths of a photon through the excited hyperfine levels, the leak of the clock pair, and the clouds with their rates or amplitudes added.
Fig. V13.1 (images/figV1_map.png): <n> of the cloud of the D2 line with the second tone far around its settings.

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
from matplotlib.colors import LogNorm                              # noqa: E402
from matplotlib.patches import Patch, Rectangle                    # noqa: E402
from core import figures, optimize as O, pages, parameters as par, pumping as PU, style          # noqa: E402
import run                                                         # noqa: E402

CHAPTER = 13
IMAGES = os.path.join(HERE, "images")
RESULTS = run.RESULTS
INK = {"D1": style.COLOR["master equation"], "D2": style.COLOR["D2 line"]}
OPTIONS = ("without the pump", "pump laser", "second tone on the EOM")
FILES = ("check", "final", "field", "tilt", "map", "paths", "interference", "around")
minus = lambda text: str(text).replace("-", "−")
sci = pages.sci
pm = lambda v, e: "(%.2f ± %.2f) × 10⁻²" % (100 * v, 100 * e)


def load(*names):
    return {n: O.load(RESULTS, n + ".json") for n in names if os.path.exists(os.path.join(RESULTS, n + ".json"))}


def rows_of(d, line):
    return {r["name"]: r for r in d["final"]["lines"][line]["rows"]}


def eom(d, line):
    """the problem and the settings of the second tone on a line, at the point that the final cloud uses"""
    p = PU.PumpProblem(line, "eom")
    x = np.array(rows_of(d, line)["second tone on the EOM"]["x"], float)
    return p, x, p.settings(x), p.model_at(x[6])


# the figures ---------------------------------------------------------------------------------------------------------------------------------
def scheme(d):
    """the tones of the final cloud on the D2 line in the block model of chapter 11, whose tensor light shift is diagonal, as the drawing asks; the further lines of the
    two drives are not drawn (Fig. 13.2 shows them)"""
    p = PU.PumpProblem("D2", "eom", tensor="diagonal")
    s = p.settings(np.array(rows_of(d, "D2")["second tone on the EOM"]["x"], float))
    figures.manifold_scheme(p, s, IMAGES, [os.path.join(RESULTS, "final.json")], table_apart=True)


def lines_figure(d):
    """the power of every line of the two drives against its frequency from |2,+1> -> |2',0>, forward and returned"""
    fig, axs = style.figure("two", 9.4, nrows=2, sharex=True)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.12, top=0.89, hspace=0.22)
    for ax, line, letter in zip(axs, run.LINES, "ab"):
        p, x, s, model = eom(d, line)
        tones, probe, control = s.tones(model)
        ref = model.S.transition_MHz((2, 1), (2, 0))
        top = tones[control].rabi0_MHz ** 2
        for t in tones:
            color = style.tone_color(t.name) if t.name in style.TONES else style.MUTED
            f, power = 1e-3 * (t.f_MHz - ref), t.rabi0_MHz ** 2 / top
            ax.plot([f, f], [1e-7, power], color=color, lw=1.6 if t.name in style.TONES else 0.9, ls="-" if t.direction > 0 else style.DASHED)
            ax.plot([f], [power], marker=">" if t.direction > 0 else "<", color=color, ms=4, ls="none")
        for (g, e) in (((1, -1), (2, 0)), ((1, 0), (1, -1)), ((2, 1), (2, 0))):
            ax.axvline(1e-3 * (model.S.transition_MHz(g, e) - ref), color=style.LIGHT, lw=3, zorder=0)
        ax.set(yscale="log", ylim=(1e-7, 3), ylabel="power / control", title="%s line" % line)
        style.panel(ax, letter, y=1.02)
    axs[1].set_xlabel("frequency from |2,+1⟩ → |2′,0⟩ (GHz)")
    named = [n for n in style.TONES if n != "pump laser"]
    fig.legend([Line2D([], [], color=style.tone_color(n), lw=1.6, ls="-" if style.TONES[n][1] > 0 else style.DASHED) for n in named]
               + [Line2D([], [], color=style.MUTED, lw=0.9)], named + ["other lines"], loc="upper left", ncol=6, bbox_to_anchor=(0.05, 1.0), columnspacing=1.1,
               handlelength=1.6)
    figures.save(fig, IMAGES, "fig2_lines", [os.path.join(RESULTS, "final.json")])


def check_figure(d):
    fig, axs = style.figure("two", 6.4, ncols=2, sharey=True)
    fig.subplots_adjust(left=0.08, right=0.985, bottom=0.17, top=0.9, wspace=0.08)
    for line, kw in (("D1", dict(marker="o", mfc=INK["D1"])), ("D2", dict(marker="s", mfc="white"))):
        q = {r["name"]: r for r in d["check"]["lines"][line]}
        for ax, keys, at in ((axs[0], [run.MOVES[1][0], run.MOVES[0][0], run.MOVES[2][0]], [-6, 0, 6]), (axs[1], [run.MOVES[3][0], run.MOVES[0][0], run.MOVES[4][0]], [1 / 3, 1, 3])):
            ax.errorbar(at, [100 * q[k]["n_window"] for k in keys], yerr=[100 * q[k]["sem_window"] for k in keys], color=INK[line], ms=4, lw=1.0, capsize=2, **kw)
    axs[0].set(xlabel="step of the detuning of the pump (MHz)", ylabel="⟨n⟩ from 7 to 10 ms (10⁻²)", ylim=(0, None))
    axs[1].set(xlabel="power of the pump over that of the laser", xscale="log")
    axs[1].set_xticks([1 / 3, 1, 3], ["1/3", "1", "3"])
    axs[1].minorticks_off()
    for ax, letter in zip(axs, "ab"):
        style.panel(ax, letter, y=1.02)
    fig.legend([Line2D([], [], color=INK["D1"], marker="o", ms=4, lw=1.0), Line2D([], [], color=INK["D2"], marker="s", mfc="white", ms=4, lw=1.0)],
               ["D1 line", "D2 line"], loc="upper left", ncol=2, bbox_to_anchor=(0.1, 1.0))
    figures.save(fig, IMAGES, "fig3_check", [os.path.join(RESULTS, "check.json")])


def options_figure(d):
    fig, axs = style.figure("two", 6.6, ncols=2)
    fig.subplots_adjust(left=0.08, right=0.985, bottom=0.22, top=0.86, wspace=0.24)
    k, w = np.arange(len(OPTIONS)), 0.36
    for a, line in enumerate(run.LINES):
        r = rows_of(d, line)
        at = k + (a - 0.5) * w
        kw = dict(width=0.9 * w, edgecolor=INK[line], lw=0.8, facecolor=INK[line] if a == 0 else "white")
        axs[0].bar(at, [100 * r[o]["n_10ms"] for o in OPTIONS], yerr=[100 * r[o]["sem"] for o in OPTIONS], error_kw=dict(lw=0.9, capsize=2.5, ecolor=style.MUTED), **kw)
        axs[1].bar(at, [100 * r[o]["lost_10ms"] for o in OPTIONS], **kw)
    axs[0].set(ylabel="⟨n⟩ after 10 ms (10⁻²)")
    axs[1].set(ylabel="atoms lost in 10 ms (percent)")
    for ax, letter in zip(axs, "ab"):
        ax.set_xticks(k, ["no pump,\noptimum field", "pump laser,\nclock field", "second tone,\nclock field"])
        ax.set_xlabel("pump on |1,0⟩ and |1,+1⟩")
        style.panel(ax, letter, y=1.06)
    fig.legend([Patch(facecolor=INK["D1"], edgecolor=INK["D1"]), Patch(facecolor="white", edgecolor=INK["D2"])], ["D1 line", "D2 line"], loc="upper left", ncol=2,
               bbox_to_anchor=(0.1, 1.0))
    figures.save(fig, IMAGES, "fig4_options", [os.path.join(RESULTS, "final.json")])


def tolerance_figure(d):
    """<n> with the second tone at the clock field over its value without an error, every tone held: (a) the moving cloud against an error along the fiber, with the errors of the
    pairs of trajectories; (b) one atom on the axis against a field across the fiber"""
    fig, axs = style.figure("two", 6.2, ncols=2)
    fig.subplots_adjust(left=0.08, right=0.985, bottom=0.19, top=0.89, wspace=0.24)
    for line, kw in (("D1", dict(marker="o", ls="-")), ("D2", dict(marker="s", mfc="white", ls=style.DASHED))):
        rows = sorted(d["field"]["lines"][line], key=lambda r: r["error_G"])
        here = next(r for r in rows if r["error_G"] == 0.0)["n_window"]
        change = [(r["error_G"], 1 + r["difference"] / here if r["error_G"] else 1.0, r["difference_sem"] / here if r["error_G"] else 0.0) for r in rows]
        axs[0].errorbar(*np.array(change).T[:2], yerr=np.array(change).T[2], color=INK[line], ms=4, lw=1.0, capsize=2, label="%s line" % line, **kw)
        across = sorted((r["across_G"], r["n_10ms"]) for r in d["tilt"]["rows"] if r["line"] == line)
        axs[1].plot([1e3 * B for B, _ in across], [n / across[0][1] for _, n in across], color=INK[line], ms=4, lw=1.0, label="%s line" % line, **kw)
    for ax, letter in zip(axs, "ab"):
        ax.axhline(1, color=style.INK, lw=style.FRAME_PT, zorder=1)
        ax.set(ylim=(0, 1.75), ylabel="⟨n⟩ over that without error", xlabel="error of the field along the fiber (G)" if letter == "a" else "field across the fiber (mG)")
        ax.legend(loc="lower left", frameon=False)
        style.panel(ax, letter, y=1.03)
    axs[0].set_xticks([-1, -0.3, 0, 0.3, 1], ["−1", "−0.3", "0", "0.3", "1"])
    figures.save(fig, IMAGES, "fig5_tolerance", [os.path.join(RESULTS, n) for n in ("field.json", "tilt.json")])


NAMES = {"D1 stretched": "D1, stretched", "D1 laser": "D1, clock, pump", "D1": "D1, clock", "D2 stretched": "D2, stretched", "D2 tone": "D2, clock, pump"}
WAYS = {"rates": ("added as rates", dict(color=style.MUTED, marker="o", mfc="white")), "amplitudes": ("added as amplitudes", dict(color=style.COLOR["D2 line"], marker="s")),
        "second program": ("independent program", dict(color=style.INK, marker="x"))}


def paths_figure(d):
    """(a) the amplitudes of the paths by which the probe of the design takes |1,-1> to |1,+1> on the D2 line; (b) the rate of this leak against the detuning, with the paths added as rates and as
    amplitudes, on both lines; (c) the sublevels of one atom at rest after 10 ms; (d) <n> of the five clouds"""
    q, c = d["paths"], d["interference"]["clouds"]
    fig, axs = style.figure("two", 6.6, ncols=4, gridspec_kw=dict(width_ratios=(0.75, 1.05, 0.95, 1.25)))
    fig.subplots_adjust(left=0.07, right=0.985, bottom=0.2, top=0.8, wspace=0.52)
    way = leak_ways(d)
    at = np.arange(len(way) + 1)
    axs[0].axhline(0, color=style.INK, lw=style.FRAME_PT)
    axs[0].bar(at, [v for _, v in way] + [sum(v for _, v in way)], width=0.62, color=[style.LIGHT] * len(way) + [style.COLOR["D2 line"]], edgecolor=style.INK, lw=0.6)
    axs[0].set_xticks(at, [F for F, _ in way] + ["sum"])
    axs[0].set(ylabel="amplitude of |1,−1⟩ → |1,+1⟩", xlabel="path through F′")
    for line, color, name in (("D2", style.COLOR["D2 line"], "D2"), ("D1", style.COLOR["master equation"], "D1")):
        r = q["leak"][line]
        D, top = np.array(r["detuning_MHz"]), q["leak"]["D2"]["as_rates"][0]
        axs[1].loglog(D, np.array(r["as_rates"]) / top, color=color, ls=style.DASHED, lw=1.0)
        axs[1].loglog(D, np.array(r["as_amplitudes"]) / top, color=color, lw=1.4)
        axs[1].text(D[-1], r["as_rates"][-1] / top * 1.8, name, color=color, ha="right", va="bottom", fontsize=style.TEXT_MIN_PT)
    axs[1].axvline(design_detuning(d), color=style.LIGHT, lw=3, zorder=0)
    axs[1].set(xlabel="detuning from F′ = 2 (MHz)", ylabel="rate of |1,−1⟩ → |1,+1⟩")
    states = ("1,+0", "1,+1", "2,+1", "2,+2")
    for k, (key, (label, kw)) in enumerate(WAYS.items()):
        axs[2].semilogy(np.arange(4) + 0.18 * (k - 1), [100 * q["rest"]["D2 tone"][key][g] for g in states], ls="none", ms=4.5, label=label, **kw)
    axs[2].set_xticks(range(4), ["|%s⟩" % g.replace("+0", "0") for g in states], rotation=45)
    axs[2].set(xlabel="sublevel", ylabel="atoms at rest (percent)", ylim=(0.1, 20))
    names = [n for n in NAMES if n in c]
    for k, key in enumerate(("rates", "amplitudes")):
        axs[3].errorbar([c[n][key]["n_window"] for n in names], np.arange(len(names)) + 0.14 * (1 - 2 * k), xerr=[c[n][key]["sem_window"] for n in names], ls="none", ms=4.5, capsize=2, lw=1.0, **WAYS[key][1])
    axs[3].set_yticks(range(len(names)), [NAMES[n] for n in names])
    axs[3].set(xlabel="⟨n⟩ from 7 to 10 ms", ylabel="moving cloud", xlim=(0, None), ylim=(-0.5, len(names) - 0.5))
    fig.canvas.draw()
    box = axs[3].get_position()                                    # space for the names of the clouds
    axs[3].set_position([box.x0 + 0.075, box.y0, box.width - 0.075, box.height])
    for ax, letter in zip(axs, "abcd"):
        style.panel(ax, letter, y=1.03)
    fig.legend([Line2D([], [], ls="none", ms=4.5, **kw) for _, kw in WAYS.values()] + [Line2D([], [], color=style.INK, lw=1.0, ls=style.DASHED), Line2D([], [], color=style.INK, lw=1.4)],
               [label for label, _ in WAYS.values()] + ["(b) as rates", "(b) as amplitudes"], loc="upper left", ncol=5, bbox_to_anchor=(0.05, 1.0), columnspacing=1.2, handlelength=1.6)
    figures.save(fig, IMAGES, "fig6_paths", [os.path.join(RESULTS, n) for n in ("paths.json", "interference.json", "final.json")])


def design_detuning(d):
    """the detuning (MHz) of the probe of the design from |1,-1> -> |2',0> on the D2 line"""
    p, x, s, model = eom(d, "D2")
    tones, probe, _ = s.tones(model)
    return tones[probe].f_MHz - model.S.transition_MHz((1, -1), (2, 0))


def leak_ways(d):
    """[(F', the amplitude w / Delta of the path through it at the design, in units of that through F' = 2)] of the leak in a free atom"""
    D, q = design_detuning(d), d["paths"]["leak"]["D2"]
    way = {F: w / (D + q["below_MHz"][F]) for F, w in q["weights"].items()}
    return [(F, v / way["2"]) for F, v in way.items()]


# the tables ----------------------------------------------------------------------------------------------------------------------------------
def drives_block(d):
    from core import optics as OP
    q = {}
    for line in run.LINES:
        p, x, s, model = eom(d, line)
        near = OP.raman_pairs(model, *s.tones(model))["near"]
        q[line] = (s.modulators(model), near[0]["raman_ratio"] if near else 0.0)
    row = lambda name, f: "| %s | %s | %s |" % (name, minus(f(*q["D1"])), minus(f(*q["D2"])))
    return "\n".join(["| | D1 line | D2 line |", "|---|---|---|",
                      row("first drive f_EOM, index β", lambda m, r: "%.0f MHz, %.3f" % (m["eom_MHz"], m["beta"])),
                      row("second drive f₂, index β₂", lambda m, r: "%.0f MHz, %.3f" % (m["second_tone_MHz"], m["second_beta"])),
                      row("AOM: drive frequency", lambda m, r: "%.0f MHz" % (abs(m["aom_MHz"]) / 2)),
                      row("power that the control loses to the second drive", lambda m, r: "%.2g percent" % (100 * (1 - m["carrier_depletion"]))),
                      row("lines kept in the model", lambda m, r: "%d" % m["lines"]),
                      row("strongest near Raman pair of the further lines over the clock pair", lambda m, r: sci(r, 1) if r else "none")])


def change(b):
    """the change of <n> (percent) of the cloud b from the one without the pump, with the standard error of the pairs of trajectories"""
    return percent(b["ratio"] - 1, b["ratio_sem"])


percent = lambda v, e: minus("%+.0f ± %.0f" % (100 * v, 100 * e))
in_ground = lambda b: "%.1f percent" % (100 * (1 - b["lost_10ms"]) * b["P0"])         # of the atoms at the start


def map_figure(d):
    """<n> of the cloud of the D2 line with the second tone at the settings of run.settings_map(): one panel for each detuning of the control (columns) and each two-photon detuning
    (rows). The frame marks the cell of the design"""
    q = d["map"]
    n = {(r["Delta_MHz"], r["ratio"], r["epsilon_kHz"], r["delta_kHz"]): r["n_window"] for r in q["rows"]}
    fig, axs = style.figure("two", 8.6, nrows=3, ncols=3, sharex="col", sharey=True)
    fig.subplots_adjust(left=0.135, right=0.985, bottom=0.135, top=0.925, wspace=0.05, hspace=0.1)
    norm = LogNorm(0.03, 1.0)
    for i, k in enumerate(reversed(run.MAP_DELTA_KHZ)):
        for j, (D, offsets) in enumerate(run.MAP_EPSILON_KHZ.items()):
            ax = axs[i, j]
            g = np.array([[n[D, r, e, k] for e in offsets] for r in run.MAP_RATIO])
            ax.pcolormesh(np.arange(5) - 0.5, np.arange(4) - 0.5, g, norm=norm, cmap="cividis", shading="flat")
            for (a, b), v in np.ndenumerate(g):
                ax.text(b, a, ("%.3f" if v < 0.0995 else "%.2f" if v < 9.95 else "%.0f") % v, ha="center", va="center", fontsize=style.TEXT_MIN_PT, color="white" if v < 0.17 else style.INK)
            if (D, k) == (52.0, 0.0):                                # the settings of the design lie within 5 kHz and 1 percent of this cell
                ax.add_patch(Rectangle((0.53, 0.53), 0.94, 0.94, fill=False, ec=style.COLOR["probe"], lw=1.8))
            ax.set(xticks=range(4), xticklabels=[minus("%.0f" % e) for e in offsets], yticks=range(3), yticklabels=["%g" % r for r in run.MAP_RATIO])
            ax.tick_params(length=0)
            if i == 0:
                ax.set_title("Δ/2π = %.0f MHz" % D)
                style.panel(ax, "abc"[j], y=1.04)
            else:                                                    # the lower two panels of the column
                ax.set_gid("decoration")
            if i == 2:
                ax.set_xlabel("offset ε/2π (kHz)")
            if j == 0:
                ax.set_ylabel("Ω$_p$/Ω$_c$")
                ax.text(-0.42, 0.5, "δ$_{eff}$/2π = %s kHz" % (minus("%+.0f" % k) if k else "0"), transform=ax.transAxes, rotation=90, ha="center", va="center", fontsize=style.TEXT_MIN_PT)
    figures.save(fig, IMAGES, "figV1_map", [os.path.join(RESULTS, "map.json")])


def page_values(d):
    from core import optics as OP
    near = {line: {r["name"]: r["n_window"] for r in d["check"]["lines"][line]} for line in run.LINES}
    third = [near[line]["power × 1/3"] / near[line]["at the settings of the laser"] - 1 for line in run.LINES]
    v = dict(third_d1="%.0f" % (100 * np.mean(third)), raman_max="%g" % (100 * OP.RAMAN_MAX), floor="10%s" % str(int(round(-2 * np.log10(OP.FLOOR)))).translate(str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")))
    for line in run.LINES:
        low = line.lower()
        r = rows_of(d, line)
        a, las, tone = (r[o] for o in OPTIONS)
        m = d["final"]["lines"][line]["modulators"]
        v.update({"n_off_" + low: pm(a["n_10ms"], a["sem"]), "n_laser_" + low: pm(las["n_10ms"], las["sem"]), "n_tone_" + low: pm(tone["n_10ms"], tone["sem"]),
                  "change_laser_" + low: change(las), "change_tone_" + low: change(tone), "f2_" + low: "%.0f" % m["second_tone_MHz"],
                  "beta2_" + low: "%.3f" % m["second_beta"], "lines_" + low: "%d" % m["lines"], "excess_" + low: percent(tone["over_laser"] - 1, tone["over_laser_sem"]),
                  "ground_off_" + low: in_ground(a), "ground_tone_" + low: in_ground(tone), "runs_" + low: "{:,}".format(tone["trajectories"])})
        here = {r["error_G"]: r for r in d["field"]["lines"][line]}
        worst = max(run.ERRORS_G, key=lambda e: abs(here[e]["difference"]))
        across = {r["across_G"]: r["n_10ms"] for r in d["tilt"]["rows"] if r["line"] == line}
        v.update({"field_" + low: percent(here[worst]["difference"] / here[0.0]["n_window"], here[worst]["difference_sem"] / here[0.0]["n_window"]),
                  "across_" + low: minus("%+.0f" % (100 * (across[0.1] / across[0.0] - 1)))})
    v["clock"] = "%.2f" % par.CLOCK_FIELD_G
    way, c, rest = [a for _, a in leak_ways(d)], d["interference"]["clouds"], d["paths"]["rest"]
    v.update(leak_less="%.0f" % (sum(a * a for a in way) / sum(way) ** 2), pair_count="{:,}".format(d["interference"]["count"]),
             home_before="%.1f" % (100 * c["D2 tone"]["rates"]["share_home"]), home_after="%.1f" % (100 * c["D2 tone"]["amplitudes"]["share_home"]),
             second_gap="%.2f" % (100 * max(abs(q["amplitudes"][g] - q["second program"][g]) for q in rest.values() for g in q["amplitudes"])),
             rest_rates="%.1f" % (100 * rest["D2 tone"]["rates"]["1,+1"]), rest_second="%.1f" % (100 * rest["D2 tone"]["second program"]["1,+1"]))
    for name, q in c.items():
        v["paths_" + name.lower().replace(" ", "_")] = percent(q["difference"] / q["rates"]["n_window"], q["difference_sem"] / q["rates"]["n_window"])
    r = d["around"]["round"]
    here, low = r["points"][0]["n_window"], r["points"][r["best"]]["n_window"]
    v.update(around_count="{:,}".format(d["around"]["count"]), around_gain="%.0f" % (100 * (1 - low / here)), around_error="%.0f" % (100 * r["difference_sem"] / here))
    q = d["map"]
    low = min(q["rows"], key=lambda r: r["n_window"])
    v.update(map_count="%d" % len(q["rows"]), map_design=pm(q["design"]["n_window"], q["design"]["sem_window"]), map_low=pm(low["n_window"], low["sem_window"]),
             map_low_80="%.3f" % min(r["n_window"] for r in q["rows"] if r["Delta_MHz"] == 80.0), map_low_35="%.3f" % min(r["n_window"] for r in q["rows"] if r["Delta_MHz"] == 35.0))
    v["field_runs_d1"], v["field_runs_d2"] = ("{:,}".format(run.FIELD_COUNT[line]) for line in run.LINES)
    return v


def page_content():
    d = load(*FILES)
    nav = lambda page: pages.nav_block(HERE, page)
    values = page_values(d)
    contents = lambda page: pages.contents_block(os.path.join(HERE, page))
    return pages.restrict(HERE, {"README.md": (dict(nav=nav("README.md"), drives=drives_block(d)), values),
                                 "APPENDIX.md": (dict(nav=nav("APPENDIX.md"), contents=contents("APPENDIX.md")), values),
                                 "VALIDATION.md": (dict(nav=nav("VALIDATION.md"), contents=contents("VALIDATION.md")), values)})


if __name__ == "__main__":
    data = load(*FILES)
    for draw in (scheme, lines_figure, check_figure, options_figure, tolerance_figure, paths_figure, map_figure):
        draw(data)
    pages.sync_all(HERE, page_content())
