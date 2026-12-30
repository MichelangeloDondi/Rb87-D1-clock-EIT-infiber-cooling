"""The figures of chapter 41 and the generated numbers of its pages.

Fig. 41.1 (images/fig1_run.png): every output of the control system during one run.
Fig. 41.2 (images/fig2_settling.png): <n> against the wait after the switching of the coils.
Fig. 41.3 (images/fig3_tuning.png): laboratories that find the settings of the light, scan after scan.
Fig. 41.4 (images/fig4_others.png): the outputs of the other sequences after the cooling.
Fig. 41.5 (images/fig5_pulses.png): the pulses of a second laser and the cooling by them.
Fig. 41.6 (images/fig6_one_laser.png): the cooling laser as Raman light."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, HERE)
import numpy as np                                                 # noqa: E402
import config                                                      # noqa: E402
from core import curves, figures, optimize as O, pages, sequence as S, style, trap          # noqa: E402
import run                                                         # noqa: E402

IMAGES, RESULTS = os.path.join(HERE, "images"), os.path.join(HERE, "results")
FILES = ("settling", "tuning", "found", "one_laser", "second_laser", "near", "trains", "pumped")
WINE = style.OKABE_ITO["reddish_purple"]
COLORS = {"trap and molasses light": style.OKABE_ITO["vermilion"], "upper lattice beam": style.COLOR["lattice"] if "lattice" in style.COLOR else "#8B0000", "lower lattice beam": style.COLOR["lattice"] if "lattice" in style.COLOR else "#8B0000",
          "lattice frequency difference": style.COLOR["lattice"] if "lattice" in style.COLOR else "#8B0000", "field along the fiber": style.INK, "cooling light": style.COLOR["control"], "first drive of the EOM": style.COLOR["probe"],
          "second drive of the EOM": style.COLOR["dark-state pump"], "AOM of the returned light": style.COLOR["probe"], "Raman beams": WINE, "Raman detuning": WINE, "light on F = 2 → F′ = 3": style.OKABE_ITO["vermilion"],
          "light on F = 1 → F′ = 2": style.OKABE_ITO["vermilion"], "photon counter": style.INK, "control of the memory": style.COLOR["control"], "signal pulse": style.COLOR["probe"], "pulses of the interferometer": WINE}
two = lambda x: "%.*f" % (2 if x >= 0.095 else 3 if x >= 0.0095 else 4, x)


def path(*names):
    return [os.path.join(RESULTS, n + ".json") for n in names]


def load():
    return {n: O.load(RESULTS, n + ".json") for n in FILES if os.path.exists(os.path.join(RESULTS, n + ".json"))}


def outputs_used(s):
    return [n for n in S.NAMES if any(e.output == n for _, _, e in s.rows())]


def draw(ax, s, names, window, per_us, height=0.62, zero_us=None):
    """the outputs names of a sequence in the window (us), one above the other, each over its largest value there. The time runs in units of per_us from zero_us, or from the start of the window"""
    a, b = window
    zero = a if zero_us is None else zero_us
    for k, n in enumerate(names):
        y, (t, v) = len(names) - 1 - k, s.curve(n)
        keep = (t >= a - 1e-9) & (t < b - 1e-9)
        ends = [float(np.interp(at, t + 1e-7 * np.arange(len(t)), v)) for at in (a - 1e-3, b - 1e-3)]          # the values just before the window and just before its end
        x, q = np.concatenate([[a], t[keep], [b]]), np.concatenate([ends[:1], v[keep], ends[1:]])
        q = y + height * q / (q.max() if q.max() > 1e-4 * v.max() else max(v.max(), 1e-12))          # an output that is off in the window stays at zero
        ax.fill_between((x - zero) / per_us, y, q, color=COLORS[n], alpha=0.35, lw=0)
        ax.plot((x - zero) / per_us, q, color=COLORS[n], lw=0.9)
        ax.axhline(y, color=style.LIGHT, lw=0.5, zorder=0)
    ax.set(xlim=((a - zero) / per_us, (b - zero) / per_us), ylim=(-0.15, len(names) - 0.05), yticks=[])
    ax.spines["left"].set_visible(False)


SHORT = {"trap and molasses light": "trap and molasses light", "lattice frequency difference": "lattice frequency difference, %.2f MHz" % (2 * S.SPEED / (config.TRAP_WAVELENGTH_NM * 1e-3)), "upper lattice beam": "upper lattice beam, 0.5 W", "lower lattice beam": "lower lattice beam, 0.5 W",
         "field along the fiber": "field along the fiber, %.1f G" % S.FIELD_G, "first drive of the EOM": "EOM, first drive", "second drive of the EOM": "EOM, second drive", "Raman detuning": "Raman detuning, 280 to 160 kHz"}


SOURCES = True                          # the chapter that gives each duration, below the titles of Fig. 41.1


def run_figure(d):
    """one run with the train, in five windows with times of their own"""
    s = S.measurement()
    names = outputs_used(s)
    t = dict(zip([p.name for p in s.phases], s.starts))
    windows = (("molasses in\nthe lattice", (t["molasses in the lattice"] - 5e3, t["transport"]), 1e3, "ms", "assumed", (0, 10, 20)), ("transport", (t["transport"], t["cooling"]), 1e3, "ms", "chapter 20", (0, 10, 20)),
               ("cooling", (t["cooling"], t["clean-up"]), 1e3, "ms", "chapter 13", (0, 4, 8)), ("clean-up and first\ncycles of the train", (t["clean-up"], t["train of Raman pulses"] + 238.0), 1.0, "µs", "chapters 30, 35", (0, 100, 200, 300, 400)),
               ("last pulses\nand counts", (t["two counts"] - 60.0, s.length_us), 1.0, "µs", "chapters 30, 35", (0, 100, 200)))
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, 10.6 * style.CM))
    style.setup()
    x, widths = 0.262, (0.105, 0.125, 0.10, 0.215, 0.135)
    for k, ((title, window, per, unit, source, ticks), w) in enumerate(zip(windows, widths)):
        ax = fig.add_axes([x, 0.125, w, 0.735])
        x += w + 0.0135
        draw(ax, s, names, window, per)
        ax.set_xticks(ticks)
        ax.set_xlabel("time (%s)" % unit, fontsize=style.TICK_PT)
        ax.text(0.5, 1.055, title, transform=ax.transAxes, ha="center", va="bottom", fontsize=style.TICK_PT, linespacing=1.0)
        if SOURCES:
            ax.text(0.5, 1.012, source, transform=ax.transAxes, ha="center", va="bottom", fontsize=style.TEXT_MIN_PT, color=style.MUTED)
        style.panel(ax, "abcde"[k], x=0.0, y=1.135)
        if k == 0:
            for j, n in enumerate(names):
                ax.text(-0.10, len(names) - 1 - j + 0.28, SHORT.get(n, n), transform=ax.get_yaxis_transform(), ha="right", va="center", fontsize=style.TEXT_MIN_PT)
    figures.save(fig, IMAGES, "fig1_run", [os.path.join(os.path.dirname(os.path.dirname(HERE)), "core", "sequence.py")])


def settling_figure(d):
    """<n> against the time between the switching of the coils and the start of the cooling, in time constants of the field"""
    q = d["settling"]
    fig, (ax, bx) = style.figure("two", 6.4, ncols=2, sharey=True)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.17, top=0.80, wspace=0.08)
    looks = ((style.OKABE_ITO["blue"], "o", "-"), (style.OKABE_ITO["vermilion"], "s", style.DASHED), (style.OKABE_ITO["bluish_green"], "^", style.DOTTED))
    for a, (name, r), letter in zip((ax, bx), q["pairs"].items(), "ab"):
        for tau, n, (color, marker, ls) in zip(q["taus_ms"], r["n"], looks):
            a.plot(q["waits"], n, color=color, marker=marker, ms=3.8, ls=ls, label="%g ms" % tau)
        a.axhline(r["steady"], color=style.MUTED, lw=0.7, ls=style.DASHED, zorder=0)
        a.set(yscale="log", xlabel="wait before the cooling (time constants)", title="%s, %g G" % (name, r["field_G"]), xlim=(-0.3, 10.3))
        a.title.set_fontsize(style.LABEL_PT)
        style.panel(a, letter, x=0.0, y=1.02)
    ax.set_ylabel("⟨n⟩ from 7 to 10 ms")
    h, l = ax.get_legend_handles_labels()
    fig.legend(h, l, title="time constant of the field", loc="upper center", ncol=3, frameon=False, fontsize=style.TICK_PT, title_fontsize=style.TICK_PT)
    figures.save(fig, IMAGES, "fig2_settling", path("settling"))


DESIGNS = {run.DESIGNS[0]: "clock pair, 4.4 G", run.DESIGNS[1]: "stretched pair, 50 G"}


def tuning_figure(d):
    """<n> of simulated laboratories at the start and after each scan: the median and 68 percent of them, for one, three and ten runs in each point"""
    q = d["tuning"]
    fig, axs = style.figure("two", 6.8, ncols=2, sharey=True)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.235, top=0.80, wspace=0.08)
    looks = {"1": (style.OKABE_ITO["blue"], "o", -0.13), "3": (style.OKABE_ITO["vermilion"], "s", 0.0), "10": (style.OKABE_ITO["bluish_green"], "^", 0.13)}
    names = ["start"] + ["%s,\n± %g %s" % (k.replace("first drive, frequency", "first drive").replace("laser power", "power"), 2 * s, "%" if "power" in k else "kHz") for k, s in q["steps"]]
    for a, (design, r), letter in zip(axs, q["designs"].items(), "ab"):
        for runs, (color, marker, off) in looks.items():
            v = np.array(r["runs"][runs])
            low, mid, high = np.quantile(v, (0.16, 0.5, 0.84), axis=0)
            x = np.arange(v.shape[1]) + off
            a.errorbar(x, mid, yerr=[mid - low, high - mid], color=color, marker=marker, ms=4.2, lw=1.0, elinewidth=0.8, capsize=2, gid="as computed", label="%s run%s per point" % (runs, "" if runs == "1" else "s"))
        a.axhline(r["exact"], color=style.MUTED, lw=0.7, ls=style.DASHED, zorder=0)
        a.set(yscale="log", xlabel="after the scan of", title=DESIGNS[design], xlim=(-0.4, len(names) - 0.6))
        a.set_xticks(range(len(names)), names, fontsize=style.TEXT_MIN_PT)
        a.title.set_fontsize(style.LABEL_PT)
        style.panel(a, letter, x=0.0, y=1.02)
    axs[0].set_yticks([0.005, 0.01, 0.02, 0.05, 0.1], ["0.005", "0.01", "0.02", "0.05", "0.1"])
    axs[0].set_ylim(0.0045, 0.15)
    axs[0].yaxis.set_minor_formatter(style.plt.NullFormatter())
    axs[0].set_ylabel("⟨n⟩ from 7 to 10 ms")
    fig.legend(*axs[0].get_legend_handles_labels(), loc="upper center", ncol=3, frameon=False, fontsize=style.TICK_PT)
    figures.save(fig, IMAGES, "fig3_tuning", path("tuning"))


def others_figure(d):
    """the outputs after the clean-up for the storage of light, with the writing of a pulse, and for the release"""
    memory, release = S.memory(), S.interferometer()
    began = lambda s, phase: s.starts[[p.name for p in s.phases].index(phase)]
    a, b = began(memory, "storage of light"), began(release, "release and interferometer")
    stored = ("upper lattice beam", "field along the fiber", "control of the memory", "signal pulse", "photon counter")
    released = ("upper lattice beam", "lower lattice beam", "lattice frequency difference", "pulses of the interferometer", "light on F = 2 → F′ = 3", "light on F = 1 → F′ = 2", "photon counter")
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, 6.8 * style.CM))
    style.setup()
    for k, (s, names, window, zero, per, unit, title, box) in enumerate(((memory, stored, (a - 300.0, memory.length_us), a, 1e3, "ms", "storage of light", (0.165, 0.185)), (memory, stored, (a + 1998.0, a + 2009.0), a + 2000.0, 1.0, "µs", "writing a pulse", (0.37, 0.135)),
                                                                             (release, released, (b - 300.0, release.length_us), b, 1e3, "ms", "release and three pulses", (0.745, 0.24)))):
        ax = fig.add_axes([box[0], 0.17, box[1], 0.655])
        draw(ax, s, names, window, per, zero_us=zero)
        ax.set_xlabel("time (%s)" % unit)
        ax.set_title(title, fontsize=style.LABEL_PT)
        if k != 1:
            for j, n in enumerate(names):
                ax.text(-0.03, len(names) - 1 - j + 0.28, n, transform=ax.get_yaxis_transform(), ha="right", va="center", fontsize=style.TEXT_MIN_PT)
        style.panel(ax, "abc"[k], x=0.0, y=1.04)
    figures.save(fig, IMAGES, "fig4_others", [os.path.join(os.path.dirname(os.path.dirname(HERE)), "core", "sequence.py")])


# the numbers of the pages ---------------------------------------------------------------------------------------------------------------------------
ONE = {(1, 0.5): ("one laser, half returned", style.OKABE_ITO["vermilion"], "o", "-"), (1, 0.1): ("one laser, a tenth returned", style.OKABE_ITO["bluish_green"], "D", style.DASHED), (2, 0.5): ("one line in each beam", style.OKABE_ITO["blue"], "s", "-.")}
READS = (("two", "one line in each beam", style.OKABE_ITO["blue"], "s"), ("one 0.5", "one laser, half returned", style.OKABE_ITO["vermilion"], "o"), ("one 0.1", "one laser, a tenth returned", style.OKABE_ITO["bluish_green"], "D"), ("still", "drive at a fixed frequency", style.MUTED, "x"))


def halfway(d):
    """the rows of near.json with the light halfway between the two ground levels"""
    rows = d.get("near", dict(rows=[]))["rows"]
    return [r for r in rows if r["below_GHz"] == max(q["below_GHz"] for q in rows)]


def one_laser_figure(d):
    """the cooling laser below the line as Raman light: (a) the photons of a pulse, (b) its strength against the position of the mirror, (c) the reading of the cooled clouds and (d) the cooling by its pulses"""
    from core import one_laser as OL
    q = d["one_laser"]
    fig, ((ax, bx), (cx, dx)) = style.figure("two", 12.4, nrows=2, ncols=2)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.085, top=0.90, wspace=0.26, hspace=0.42)
    dx.set_position([dx.get_position().x0 + 0.045, dx.get_position().y0, dx.get_position().width - 0.045, dx.get_position().height])          # room for the names of the rows
    ax.set(xscale="log", yscale="log")
    for (lasers, R), (said, color, m, ls) in ONE.items():
        r = [s for s in q["lights"] if (s["lasers"], s["R"]) == (lasers, R)]
        ax.plot(*curves.through([s["below_GHz"] for s in r], [s["photons"] for s in r], xlog=True, ylog=True), color=color, ls=ls, lw=1.4)
    ax.axvline(q["step_GHz"], color=style.LIGHT, lw=0.9, zorder=0)
    ax.set(xlabel="laser below the D2 line (GHz)", ylabel="photons of one pulse")
    ax.set_xticks([20, 50, 100, 200, 500], ["20", "50", "100", "200", "500"])
    ax.xaxis.set_minor_formatter(style.plt.NullFormatter())
    period = OL.path_period_cm(OL.SPLITTING_GHZ + 0.268)
    at = np.array([p["theta"] for p in q["phases"]]) / (2 * np.pi) * period
    bx.plot(np.concatenate([at, at[1:] + period]), [p["part"] for p in q["phases"]] + [p["part"] for p in q["phases"][1:]], color=ONE[1, 0.5][1], lw=1.5)
    bx.set(xlim=(0, 2 * period), ylim=(0, 0.7), xlabel="position of the mirror (cm)", ylabel="strength over one line each")
    names = ["pure" if r["extinction_dB"] is None else "%g dB" % r["extinction_dB"] for r in q["reads"]]
    for key, said, color, m in READS:
        cx.plot(np.arange(len(names)) + 0.09 * (("two", "one 0.5", "one 0.1", "still").index(key) - 1.5), [r[key] / r["addressed"] for r in q["reads"]], ls="none", marker=m, ms=4.8, color=color, mew=1.4 if m == "x" else 0.8)
    cx.axhline(1.0, color=style.LIGHT, lw=0.9, zorder=0)
    cx.set(xlim=(-0.5, len(names) - 0.5), ylim=(0, 1.35), xlabel="extinction ratio of the cooling light", ylabel="reading over ⟨n⟩ of |1,−1⟩")
    cx.set_xticks(range(len(names)), names)
    known = O.load(os.path.join(os.path.dirname(HERE), "36_raman_cooling", "results"), "pairs.json")["87"]
    cases = [("end", None, "|1,−1⟩, pure"), ("m = 0", None, "|1,0⟩, pure"), ("end", 10.0, "|1,−1⟩, 10 dB"), ("m = 0", 10.0, "|1,0⟩, 10 dB")]
    for i, (name, dB, said) in enumerate(cases):
        y = len(cases) - 1 - i
        two_lasers = next(r["n_window"] for r in known[name] if (r["extinction_dB"], r["start"], r["scatter_mG"]) == (dB, "default", 0.0))
        dx.axhline(y, color=style.LIGHT, lw=0.6, zorder=0)
        dx.plot([two_lasers], [y], ls="none", marker="s", ms=4.8, color=ONE[2, 0.5][1], zorder=3)
        for r in q["pulses"]:
            if (r["name"], r["extinction_dB"]) == (name, dB):
                dx.errorbar([r["n_window"]], [y], xerr=[r["sem_window"]], ls="none", marker=ONE[1, r["R"]][2], ms=4.8, color=ONE[1, r["R"]][1], elinewidth=0.9, zorder=3)
        for r in halfway(d):
            if (r["scheme"], r["extinction_dB"]) == (name, dB):
                dx.errorbar([r["n_window"]], [y], xerr=[r["sem_window"]], ls="none", marker="^", ms=4.8, color=WINE, elinewidth=0.9, zorder=3)
    dx.set(xscale="log", ylim=(-0.5, len(cases) - 0.5), xlabel="⟨n⟩ after cooling by pulses", ylabel="sublevel and purity")
    dx.set_yticks(range(len(cases))[::-1], [c[2] for c in cases])
    dx.tick_params(axis="y", length=0)
    line = style.plt.Line2D
    fig.legend([line([], [], color=c, ls=ls, marker=m, ms=4.8, lw=1.4) for _, c, m, ls in ONE.values()] + [line([], [], color=style.MUTED, ls="none", marker="x", ms=4.8, mew=1.4), line([], [], color=WINE, ls="none", marker="^", ms=4.8)], [v[0] for v in ONE.values()] + [READS[3][1], "one laser through AOMs"], loc="upper center", ncol=3, frameon=False, fontsize=style.TEXT_MIN_PT,
               columnspacing=1.6)
    for a, letter in zip((ax, bx, cx, dx), "abcd"):
        style.panel(a, letter, x=0.0, y=1.03)
    figures.save(fig, IMAGES, "fig6_one_laser", path("one_laser", "near"))


def pulses_figure(d):
    """the pulses of a second laser: (a) the lines of its two beams, (b) the strength and the light shift of a pulse against the polarization, (c) the atoms in n = 1 that a train counts against its length, with this laser and with the
    light of the lattice, and (d) the clouds that pulses and EIT cooling leave"""
    from scipy.special import jv
    from core import one_laser as OL
    q, t = d["second_laser"], d["trains"]
    color = {k: style.OKABE_ITO[k] for k in ("reddish_purple", "bluish_green", "sky_blue", "vermilion", "blue", "orange")}
    fig, ((ax, bx), (cx, dx)) = style.figure("two", 11.8, nrows=2, ncols=2)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.09, top=0.955, wspace=0.24, hspace=0.42)
    f = OL.SPLITTING_GHZ
    for n in range(-3, 4):
        ax.plot([(n - 1) * f] * 2, [0, jv(n, q["index"]) ** 2], color=color["blue"], lw=2.6, solid_capstyle="butt")
    ax.plot([-f, -f], [-0.62, -0.62 + 0.5], color=color["vermilion"], lw=2.6, solid_capstyle="butt")
    for y in (0.0, -0.62):
        ax.axhline(y, color=style.LIGHT, lw=0.8, zorder=0)
    ax.annotate("", (0.0, -0.05), (-f, -0.05), arrowprops=dict(arrowstyle="<->", lw=0.9, color=style.INK, shrinkA=0, shrinkB=0))
    ax.text(0.35, -0.08, "%.2f GHz" % f, ha="left", va="center", fontsize=style.TEXT_MIN_PT)
    ax.text(-26.5, 0.42, "first beam,\nwith the EOM", ha="left", va="top", fontsize=style.TEXT_MIN_PT, color=color["blue"], linespacing=1.1)
    ax.text(-26.5, -0.20, "second beam", ha="left", va="top", fontsize=style.TEXT_MIN_PT, color=color["vermilion"])
    ax.set(xlim=(-28, 16), ylim=(-0.64, 0.46), yticks=[], xlabel="distance from the resonant line of the first beam (GHz)")
    ax.spines[["left", "right", "top"]].set_visible(False)
    p = q["polarization"]
    for key, c, ls, said in (("strength_opposite", "blue", "-", "strength, opposite circular parts"), ("shift_alike", "vermilion", style.DASHED, "light shift, equal circular parts")):
        x, y = np.array(p["circular"]), np.array(p[key])
        fine = np.sin(np.linspace(0, np.pi / 2, 300))
        bx.plot(*((fine, np.sqrt(1 - fine ** 2)) if key.startswith("strength") else curves.through(x, y)), color=color[c], ls=ls, lw=1.6)          # two beams of the circular parts s and -s have the strength (1 - s^2)^(1/2)
        bx.plot(x, y, ls="none", marker="o" if ls == "-" else "s", ms=4.2, color=color[c], clip_on=False)
        bx.plot([], [], color=color[c], ls=ls, marker="o" if ls == "-" else "s", ms=4.2, lw=1.6, label=said)
    bx.set(xlim=(0, 1), ylim=(0, 2.15), xlabel="circular part of both beams", ylabel="in units of Ω₀")
    bx.legend(loc="upper left", frameon=False)
    for P, c, m, ls, said in ((0.0, "blue", "o", "-", "780 nm, 0.2 mW"), (100.0, "orange", "D", style.DASHED, "100 mW"), (50.0, "bluish_green", "s", "-.", "50 mW"), (25.0, "reddish_purple", "^", ":", "25 mW")):
        r = next(r for r in t["rows"] if (r["power_mW"], r["level"]) == (P, 1))
        x, y = np.array(r["cycles"]) * r["cycle_ms"], 100 * np.array(r["counted"])
        cx.plot(*curves.through(x, y, xlog=True), color=color[c], ls=ls, lw=1.5)
        cx.plot(x, y, ls="none", marker=m, ms=4.4, color=color[c])
        cx.text(*((9.0, y[-1]) if P else (0.115, 91)), said, color=color[c], ha="left", va="center", fontsize=style.TEXT_MIN_PT)
    cx.set(xscale="log", xlim=(0.1, 20), ylim=(0, 106), xlabel="length of the train (ms)", ylabel="atoms in n = 1 counted (%)")
    cx.set_xticks([0.1, 0.3, 1, 3, 10], ["0.1", "0.3", "1", "3", "10"])
    cx.xaxis.set_minor_formatter(style.plt.NullFormatter())
    cx.text(9.0, 101, "1064 nm", color=style.INK, ha="left", va="center", fontsize=style.TEXT_MIN_PT)
    names = [None, 20.0, 15.0, 10.0]
    eit = {r["extinction_dB"]: r["n_window"] for r in O.load(os.path.join(os.path.dirname(HERE), "14_polarization", "results"), "equal.json")["rows"] if r["name"] == "D2 clock, EOM"}
    r = {k["extinction_dB"]: k for k in q["rows"]}
    dx.errorbar(range(4), [r[k]["n_window"] for k in names], yerr=[r[k]["sem_window"] for k in names], color=color["vermilion"], marker="o", ms=4.8, ls="-", lw=1.4, elinewidth=0.9, label="Raman pulses on |1,0⟩")
    dx.plot(range(4), [eit[k] for k in names], color=color["blue"], marker="s", ms=4.8, ls="-.", lw=1.4, label="EIT cooling, clock pair")
    dx.set(yscale="log", ylim=(0.002, 0.6), xlabel="extinction ratio of the cooling light", ylabel="⟨n⟩ after cooling")
    dx.set_xticks(range(4), ["pure", "20 dB", "15 dB", "10 dB"])
    dx.legend(loc="upper left", frameon=False)
    for a, letter in zip((ax, bx, cx, dx), "abcd"):
        style.panel(a, letter, x=0.0, y=1.03)
    figures.save(fig, IMAGES, "fig5_pulses", path("second_laser", "trains"))


def waited(q, name, i, rise=0.10):
    """the shortest wait, in time constants, from which on <n> of a pair stays within rise of that in a steady field, interpolated in ln of the excess"""
    w, n, steady = np.array(q["waits"]), np.array(q["pairs"][name]["n"][i]), q["pairs"][name]["steady"]
    over = np.maximum(n / steady - 1, 1e-6)
    above = np.nonzero(over > rise)[0]
    if not len(above):
        return 0.0
    k = above[-1]
    return float(np.interp(-np.log(rise), -np.log(over[k:k + 2]), w[k:k + 2]))


def page_values(d):
    s = S.measurement()
    phase = {p.name: p.length_us for p in s.phases}
    v = dict(run_ms="%.0f" % (1e-3 * (s.length_us - S.LOADING_US)), transport_ms="%.1f" % (1e-3 * phase["transport"]), top_MHz="%.2f" % max(e.value for _, _, e in s.rows() if e.output == "lattice frequency difference"),
             path_mm="%.1f" % (config.LOADING_HEIGHT_MM + 3 * trap.molasses_sigma_mm()),
             events="%d" % len(s.rows()), outputs="%d" % len(S.OUTPUTS), train_ms="%.1f" % (1e-3 * phase["train of Raman pulses"]))
    if "settling" in d:
        q = d["settling"]
        for tau, key in ((1.0, "1"), (3.0, "3"), (0.3, "03")):
            w = waited(q, "stretched pair", q["taus_ms"].index(tau))
            v.update({"wait_" + key: "%.0f" % w, "wait_ms_" + key: two_(w * tau), "wait_error_" + key: "%.0f" % (5e4 * np.exp(-w))})
        v.update(steady_clock=two(q["pairs"]["clock pair"]["steady"]), steady_stretched=two(q["pairs"]["stretched pair"]["steady"]), tau_max="%.1f" % (1e-3 * phase["transport"] / waited(q, "stretched pair", q["taus_ms"].index(3.0))),
                 clock_change="%.0f" % max(1, np.ceil(100 * max(abs(x / q["pairs"]["clock pair"]["steady"] - 1) for row in q["pairs"]["clock pair"]["n"] for x in row))))
    if "one_laser" in d:
        from core import one_laser as OL
        q = d["one_laser"]
        light = lambda R, lasers=1, GHz=q["step_GHz"]: next(s for s in q["lights"] if (s["lasers"], s["R"], s["below_GHz"]) == (lasers, R, GHz))
        pulse = lambda name, dB, R: next(r for r in q["pulses"] if (r["name"], r["extinction_dB"], r["R"]) == (name, dB, R))
        v.update(one_GHz="%g" % q["step_GHz"], one_photons="%.2g" % light(0.5)["photons"], one_photons_tenth="%.2g" % light(0.1)["photons"], two_photons="%.1g" % light(0.5, 2, 500.0)["photons"], one_shift="%.2f" % abs(light(0.5)["shift"]),
                 one_period="%.1f" % OL.path_period_cm(OL.SPLITTING_GHZ + 0.268), one_follow="%g" % q["follow"], one_gap="%.0f" % np.ceil(100 * max(abs(r["one %g" % R] / r["two"] - 1) for r in q["reads"] for R in (0.5, 0.1))),
                 one_still="%.0f" % (100 * max(abs(r["still"] / r["two"] - 1) for r in q["reads"])), one_best="%.2f" % max(p["part"] for p in q["phases"]), one_worst="%.2f" % min(p["part"] for p in q["phases"]),
                 **{"one_%s_%s_%s" % (key, "pure" if dB is None else "%g" % dB, tag): two(pulse(name, dB, R)["n_window"]) for name, key in (("end", "end"), ("m = 0", "zero")) for dB, R, tag in ((None, 0.5, "half"), (10.0, 0.5, "half"), (None, 0.1, "tenth"))})
    if "pumped" in d:
        ends = {(r["rabi_MHz"], r["detuning_MHz"], r["start"]): (r["whole"][-1], r["chain"][-1]) for r in d["pumped"]["rows"]}
        resonant = [w / c - 1 for (rabi, detuning, start), (w, c) in ends.items() if start == 0 and not detuning and rabi >= 8.0]
        v.update(whole_cycles="%d" % d["pumped"]["cycles"], whole_us="%g" % d["pumped"]["pump_us"], whole_low="%.0f" % (100 * min(resonant)), whole_high="%.0f" % (100 * max(resonant)), whole_off="%.0f" % (ends[14.0, -12.0, 1][0] / ends[14.0, -12.0, 1][1]))
    if "second_laser" in d and "trains" in d:
        from core import one_laser as OL
        q, row = d["second_laser"], {r["extinction_dB"]: r for r in d["second_laser"]["rows"]}
        x, clock = row[20.0]["x"], lambda us: "%d" % (2 * round(0.5 * us))          # in the steps of 2 us of the clouds
        eit = {r["extinction_dB"]: r["n_window"] for r in O.load(os.path.join(os.path.dirname(HERE), "14_polarization", "results"), "equal.json")["rows"] if r["name"] == "D2 clock, EOM"}
        train = {(r["power_mW"], r["level"]): r for r in d["trains"]["rows"]}
        here = next(r for r in q["distance"] if r["below_GHz"] == q["below_GHz"])
        v.update(far_GHz="%g" % q["below_GHz"], far_other="%.2f" % (100 * here["other"]), far_shift="%.2f" % abs(q["shift"]), far_shift_circular="%.1f" % q["polarization"]["shift_alike"][-1], far_uW="%.0f" % (10 * round(q["power_uW"] / 10)), **{"cool_mW_%d" % dB: "%.2f" % (1e-3 * q["power_uW"] * row[dB]["x"][2] / 60.0) for dB in (20, 10)},          # the power for the pulse of the measurement, of 60 kHz, and for those that cool
                 vector="%.0f" % (100 * run.LATTICE_LIGHT["vector"]), train_1064="%.0f" % (100 * train[100.0, 1]["counted"][-1]), train_ms_780="%.1f" % (8 * train[0.0, 1]["cycle_ms"]), far_pulse=clock(x[1]), far_pump=clock(x[3]),
                 far_20=two(row[20.0]["n_window"]), far_10=two(row[10.0]["n_window"]), far_pure=two(row[None]["n_window"]), far_eit_20=two(eit[20.0]), far_eit_10=two(eit[10.0]), formula_gap="%.2f" % formula_gap())
    if "near" in d:
        rows = halfway(d)
        v.update({"near_%s_%s" % ("end" if r["scheme"] == "end" else "zero", "pure" if r["extinction_dB"] is None else "%g" % r["extinction_dB"]): two(r["n_window"]) for r in rows})
        v.update(near_GHz="%.1f" % rows[0]["below_GHz"], near_photons_low="%.2g" % min(r["pulse_photons"] for r in rows), near_photons_high="%.2g" % max(r["pulse_photons"] for r in rows), near_uW="%.1f" % max(r["power_uW"] for r in rows))
        both = {r["extinction_dB"]: r["n_window"] for r in O.load(os.path.join(os.path.dirname(HERE), "14_polarization", "results"), "equal.json")["rows"] if r["name"] == "D2 stretched, AOMs"}
        v.update(near_eit_pure=two(both[None]), near_eit_10=two(both[10.0]))
    if "found" in d:                                               # moving clouds at the settings that the first laboratories find: the lowest and the highest of each pair, beside the design
        rows, light = d["found"]["rows"], {r["name"]: r["n_window"] for r in O.load(os.path.join(os.path.dirname(HERE), "14_polarization", "results"), "equal.json")["rows"] if r["extinction_dB"] is None}
        for design, k in zip(run.DESIGNS, ("clock", "stretched")):
            n = [r["n_window"] for r in rows if r["design"] == design]
            v.update({"found_count": pages.number_word(len(n)), "found_" + k: "%s to %s" % (two(min(n)), two(max(n))), "eq_" + k: two(light[design])})
    if "tuning" in d:
        q = d["tuning"]
        n = q["designs"][run.DESIGNS[0]]["exact"]
        seen = q["atoms"] * run.COUNTED * n / (1 + n)                  # the atoms above the ground level that the train counts, over a known background
        counted = seen + q["atoms"] * run.BACKGROUND
        v.update(tuning_runs="%d" % (2 * q["points"]), counted="%.0f" % (10 * round(0.1 * counted)), count_error="%.0f" % (100 * np.sqrt(counted) / seen), laboratories="%d" % len(q["designs"][run.DESIGNS[0]]["runs"]["3"]), atoms_run="10⁴")
        for design, k in zip(run.DESIGNS, ("clock", "stretched")):
            r = q["designs"][design]
            v["design_" + k] = two(r["exact"])
            for runs in ("1", "3", "10"):
                x = np.array(r["runs"][runs])
                low, mid, high = np.quantile(x, (0.16, 0.5, 0.84), axis=0)
                v.update({"near_%s_%s" % (runs, k): "%.0f" % (100 * (mid[2] / r["exact"] - 1)), "first_%s_%s" % (runs, k): two(mid[1]), "start_" + k: two(mid[0]), "second_%s_%s" % (runs, k): two(mid[2]), "end_%s_%s" % (runs, k): two(mid[-1]), "end_low_%s_%s" % (runs, k): two(low[-1]), "end_high_%s_%s" % (runs, k): two(high[-1])})
    return v


def formula_gap():
    """the largest difference between Eq. (A41.2) and the sum over the excited sublevels, for beams of one line each, over the largest Rabi frequency"""
    from core import one_laser as OL
    nu, gaps, base = OL.RA.fine_structure_GHz() - OL.RA._ground_GHz(1) - OL.FAR_GHZ, [], None
    for ca, cb, angle in ((0, 0, 0.5 * np.pi), (1, 1, 0), (1, -1, 0), (0.5, 0.2, 0.5 * np.pi), (-0.8, 0.3, 0.7), (0.3, -0.6, 1.2)):
        a, b = (nu, 1.0, OL.ellipse(0.0, ca)), (nu - OL.SPLITTING_GHZ, 1.0, OL.ellipse(angle, cb))
        q = OL.response([a], [b], [(a, b)])
        base = base or q["rabi"]
        strength, S = abs(a[2][1] * np.conj(b[2][1]) - a[2][-1] * np.conj(b[2][-1])), lambda p: abs(p[1]) ** 2 - abs(p[-1]) ** 2
        gaps += [abs(q["rabi"] / base - strength), abs(abs(q["shift"]) * q["rabi"] / base - abs(S(a[2]) + S(b[2])) / np.sqrt(3))]
    return max(gaps)


two_ = lambda x: "%.0f" % x if x >= 9.5 else "%.1f" % x


def page_content():
    values = page_values(load())
    contents = lambda page: pages.contents_block(os.path.join(HERE, page))
    return pages.restrict(HERE, {"README.md": (dict(nav=pages.nav_block(HERE, "README.md")), values), "APPENDIX.md": (dict(nav=pages.nav_block(HERE, "APPENDIX.md"), contents=contents("APPENDIX.md")), values),
                                 "VALIDATION.md": (dict(nav=pages.nav_block(HERE, "VALIDATION.md"), contents=contents("VALIDATION.md")), values)})


FIGURES = {"run": (run_figure, ()), "settling": (settling_figure, ("settling",)), "tuning": (tuning_figure, ("tuning",)), "others": (others_figure, ()), "pulses": (pulses_figure, ("second_laser", "trains")), "one_laser": (one_laser_figure, ("one_laser",))}


if __name__ == "__main__":
    d = load()
    for name, (make, needs) in FIGURES.items():
        if (not sys.argv[1:] or name in sys.argv[1:]) and all(k in d for k in needs):
            make(d)
    if not sys.argv[1:]:
        pages.sync_all(HERE, page_content())
