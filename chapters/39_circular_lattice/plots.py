"""The figures of chapter 39 and the generated parts of its pages, all from the files in results/ that run.py writes:

    python plots.py

Fig. 39.1 (images/fig1_shift.png): the light shift of the clock pair against the field in linear and in circular lattice light, and the field without a shift against the wavelength of the lattice.
Fig. 39.2 (images/fig2_storage.png): the light that a memory returns against the time.
Fig. 39.3 (images/fig3_tolerance.png): the light shift against the depth at the field without a shift on the axis and at the field of the longest storage, and the time of the memory against the field, the polarization and the
    spread of the field along the cloud.
Fig. 39.4 (images/fig4_cooling.png): <n> of the moving clouds of the clock pair in linear and in circular lattice light, and against the power of the lattice.
Fig. 39.5 (images/fig5_stretched.png): the stretched pairs against the circular part of the lattice light, with the offset of the dark resonance and the moving clouds.
Fig. 39.6 (images/fig6_shield.png): <n> of the cooling schemes against an error of the field, and the time of the memory against the gradient of the field, with measured fields without and with a magnetic shield.
Fig. A39.1 (images/figA1_limits.png): the stretched pair of the D1 line against the field, its error and the share of a second guided mode.
Fig. V39.1 (images/figv1_published.png): the model against four published measurements.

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
from core import collisions, constants as k, curves, figures, ground_shift, optimize as O, overview, pages, places, storage, structure, style, trap        # noqa: E402

CHAPTER, ROOT = 39, os.path.dirname(HERE)
IMAGES, RESULTS = os.path.join(HERE, "images"), os.path.join(HERE, "results")
two = pages.plain
CLOUD_MM = 1.1                                                     # the rms length of the atoms captured from the molasses (chapter 23), as in run.py
FILES = ("shifts", "storage", "echo", "published", "searches", "clouds", "causes", "deep", "stretched", "sense", "waves", "second", "two_modes", "fields", "shield")
VERMILION, BLUE, GREEN, PURPLE, ORANGE, INK = (style.OKABE_ITO["vermilion"], style.OKABE_ITO["blue"], style.OKABE_ITO["bluish_green"], style.OKABE_ITO["reddish_purple"], style.OKABE_ITO["orange"], style.INK)
LIGHT = {"0": ("linear", BLUE, style.DASHED), "1": ("circular, σ$^+$", VERMILION, "-"), "-1": ("circular, σ$^−$", PURPLE, style.DOTTED)}


def load(*names):
    return {n: O.load(RESULTS, n + ".json") for n in names or FILES if os.path.exists(os.path.join(RESULTS, n + ".json"))}


def path(*names):
    return [os.path.join(RESULTS, n + ".json") for n in names]


def shift_figure(d):
    s = d["shifts"]
    fig, (ax, bx) = style.figure("two", 6.6, ncols=2)
    fig.subplots_adjust(left=0.095, right=0.985, bottom=0.165, top=0.91, wspace=0.26)
    for key, (said, color, ls) in LIGHT.items():
        ax.plot(s["fields_G"], np.array(s["clock_kHz"][key]) * 1e3, color=color, ls=ls, lw=style.DATA_PT, label=said)
    ax.axhline(0, color=style.FRAME, lw=0.5, zorder=0)
    ax.axvline(3.229, color=style.FRAME, lw=0.6, ls=":", zorder=0)
    ax.plot([s["zero_G"]], [0], ls="none", marker="o", ms=4.5, color=VERMILION, zorder=4)
    ax.text(3.229 - 0.08, 660, "clock field", rotation=90, ha="right", va="top", fontsize=style.TEXT_MIN_PT)
    ax.text(s["zero_G"] + 0.1, -60, "%.2f G" % s["zero_G"], ha="left", va="top", fontsize=style.TICK_PT, color=INK)
    ax.set(xlim=(2, 7), ylim=(-2100, 700), xlabel="field along the fiber (G)", ylabel="light shift of the clock pair (Hz)")
    for key, x, up in (("0", 6.9, True), ("1", 6.1, True), ("-1", 6.0, False)):
        y = 1e3 * np.interp(x, s["fields_G"], s["clock_kHz"][key])
        ax.text(x, y + (60 if up else -90), LIGHT[key][0], ha="right", va="bottom" if up else "top", fontsize=style.TICK_PT, color=LIGHT[key][1])
    q = [r for r in s["scan"] if r["zero_G"]]
    bx.plot([r["wavelength_nm"] for r in q], [r["zero_G"] for r in q], color=VERMILION, lw=style.DATA_PT)
    p = s["published"]
    bx.errorbar([p["wavelength_nm"]], [p["zero_G"]], yerr=[p["zero_error_G"]], color=INK, marker="s", ms=4.2, ls="none", capsize=2, lw=style.DATA_PT)
    f = s["free_space"]
    bx.errorbar([f["wavelength_nm"]], [f["fields_G"]["clock"][0]], yerr=[f["fields_G"]["clock"][1]], color=INK, marker="s", ms=4.2, ls="none", capsize=2, lw=style.DATA_PT)
    bx.annotate("measured [2]", (p["wavelength_nm"], p["zero_G"]), (840, 3.42), fontsize=style.TICK_PT, va="center", arrowprops=dict(arrowstyle="-", lw=0.5, color=INK, shrinkB=3))
    bx.text(1050, f["fields_G"]["clock"][0] + 0.06, "measured [1]", ha="right", va="bottom", fontsize=style.TICK_PT)
    bx.plot([1064], [s["zero_G"]], ls="none", marker="o", ms=4.5, color=VERMILION)
    bx.text(1076, s["zero_G"] - 0.27, "this lattice", ha="right", va="top", fontsize=style.TICK_PT)
    bx.set(xlim=(790, 1080), ylim=(3.2, 5.65), xlabel="wavelength of the lattice (nm)", ylabel="field without a light shift (G)")
    for a, letter in ((ax, "a"), (bx, "b")):
        style.panel(a, letter, y=1.02)
    figures.save(fig, IMAGES, "fig1_shift", path("shifts"))


CURVES = (("linear", "linear light", BLUE, style.DASHED), ("circular, clock field", "circular, 3.23 G", style.OKABE_ITO["orange"], "-"), ("circular, still field", "circular, %.2f G", VERMILION, "-"),
          ("at 10 uK", "linear, 10 µK across the core", GREEN, style.DOTTED), ("stretched, gradient 0.1 mG", "stretched pair, 0.1 mG along the cloud", PURPLE, style.DOTTED))


def storage_figure(d):
    s = d["storage"]
    fig, ax = style.figure("two", 7.2)
    fig.subplots_adjust(left=0.085, right=0.60, bottom=0.15, top=0.955)
    for name, said, color, ls in CURVES:
        q = s["cases"][name]
        t, light = storage.smooth_fall(q["times_us"], q["returned"])
        ax.plot(1e-3 * t, light, color=color, ls=ls, lw=style.DATA_PT + 0.2, label=said % s["zero_G"] if "%" in said else said)
    if "echo" in d:
        ax.plot(d["echo"]["times_ms"], d["echo"]["99 percent"], color=CURVES[0][2], ls="none", marker="o", ms=3.4, mfc="white", label="linear light, two echo\npulses of 99 percent")
    ax.axhline(s["kept"], color=style.FRAME, lw=0.5, zorder=0)
    ax.set(xscale="log", xlim=(0.02, 200), ylim=(0, 1.08), xlabel="storage time (ms)", ylabel="returned light, relative", xticks=[0.1, 1, 10, 100], xticklabels=["0.1", "1", "10", "100"])
    ax.legend(loc="center left", bbox_to_anchor=(1.02, 0.5), frameon=False, fontsize=style.TICK_PT, handlelength=2.4, labelspacing=0.9)
    figures.save(fig, IMAGES, "fig2_storage", path("storage", "echo"))


def useful(q):
    """the time (ms) up to which 90 percent of the light comes back, or the longest time followed"""
    v = q["useful_us"]
    return 1e-3 * (v if v == v else q["times_us"][-1]), v == v


def tolerance_figure(d):
    s, q = d["storage"]["cases"], d["storage"]["depths"]
    fig, axes = style.figure("two", 10.6, nrows=2, ncols=2)
    (ax, bx), (cx, dx) = axes
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.105, top=0.945, wspace=0.24, hspace=0.48)
    # (a) the shift against the depth at both fields, with the distribution of the mean depth of the orbits along the lower edge
    low, high = -5.6, 0.9
    ax.fill_between(np.repeat(q["edges"], 2)[1:-1], low, low + 1.9 * np.repeat(q["share"], 2) / max(q["share"]), color="#DCDCDC", lw=0, zorder=0)
    for name, color, ls, said, at, up in (("still", VERMILION, "-", "%.2f G" % d["storage"]["zero_G"], 0.21, 0.5), ("lower", ORANGE, style.DASHED, "%.0f mG lower" % abs(1e3 * d["storage"]["lower_G"]), 0.30, -0.45)):
        y = np.array(q["shift_Hz"][name])
        ax.plot(q["depth"], y, color=color, ls=ls, lw=style.DATA_PT)
        k_ = int(np.argmin(y))
        ax.plot([q["depth"][k_]], [y[k_]], ls="none", marker="o", ms=4, color=color)
        ax.text(at, float(np.interp(at, q["depth"], y)) + up, said, ha="left" if up > 0 else "right", va="center", fontsize=style.TICK_PT, color=INK)
    ax.axhline(0, color=style.FRAME, lw=0.5, zorder=0)
    ax.text(0.27, low + 0.45, "mean depth\nof the orbits", ha="right", va="center", fontsize=style.TICK_PT)
    ax.set(xlim=(0, 1), ylim=(low, high), xlabel="depth at the atom, over that on the axis", ylabel="light shift of the clock pair (Hz)")

    def draw(a, points, **look):
        points = sorted(points, key=lambda p: p[0])
        a.plot([p[0] for p in points], [useful(p[1])[0] for p in points], **look)
    still, best = s["circular, still field"], s["lower field, gradient 0 mG"]
    draw(bx, [(1e3 * float(n.split()[1]), r) for n, r in s.items() if n.startswith("field ") and abs(float(n.split()[1])) <= 0.15 and n != "field -0.02"] + [(0.0, still), (1e3 * d["storage"]["lower_G"], best)], color=VERMILION, marker="o", ms=4, lw=style.DATA_PT)
    bx.plot([1e3 * d["storage"]["lower_G"]], [useful(best)[0]], ls="none", marker="o", ms=5.5, color=ORANGE, zorder=5)
    bx.set(xlabel="field from that without a shift on the axis (mG)", ylabel="time to 90 percent (ms)", xlim=(-160, 160), ylim=(0, 155), xticks=[-150, -100, -50, 0, 50, 100, 150])
    draw(cx, [(float(n.split()[1].rstrip(",")), r) for n, r in s.items() if n.startswith("part") and "own" in n] + [(1.0, still)], color=VERMILION, marker="o", ms=4, lw=style.DATA_PT, label="field set again")
    draw(cx, [(float(n.split()[1]), r) for n, r in s.items() if n.startswith("part") and "own" not in n] + [(1.0, still)], color=BLUE, marker="s", ms=4, lw=style.DATA_PT, ls=style.DASHED, label="field held")
    cx.set(xlabel="circular part S$_3$/S$_0$ of the lattice light", ylabel="time to 90 percent (ms)", xlim=(0.78, 1.01), ylim=(0, 155))
    cx.legend(loc="center left", bbox_to_anchor=(0.0, 0.32), frameon=False, fontsize=style.TICK_PT)
    for start, color, marker, ls, said in (("lower field, gradient ", ORANGE, "s", style.DASHED, "clock pair, lower field"), ("gradient ", VERMILION, "o", "-", "clock pair"), ("stretched, gradient ", PURPLE, "D", style.DOTTED, "stretched pair")):
        points = [(float(n[len(start):].split()[0]), r) for n, r in s.items() if n.startswith(start)]
        draw(dx, [p for p in points if p[0]], color=color, marker=marker, ms=4, lw=style.DATA_PT, ls=ls, label=said)
    dx.set(xscale="log", yscale="log", xlim=(0.025, 40), ylim=(0.012, 250), xlabel="spread of the field along the cloud (mG rms)", ylabel="time to 90 percent (ms)", xticks=[0.1, 1, 10], xticklabels=["0.1", "1", "10"], yticks=[0.1, 1, 10, 100], yticklabels=["0.1", "1", "10", "100"])
    dx.legend(loc="lower right", bbox_to_anchor=(1.02, -0.02), frameon=False, fontsize=style.TICK_PT)
    for a, letter in ((ax, "a"), (bx, "b"), (cx, "c"), (dx, "d")):
        style.panel(a, letter, x=0.0, y=1.02)
    figures.save(fig, IMAGES, "fig3_tolerance", path("storage"))


ROWS = (("free", "clock", "an AOM for each tone, %.2f G"), ("free", "still", "an AOM for each tone, %.2f G"), ("EOM", "clock", "one laser with the EOM, %.2f G"), ("EOM", "still", "one laser with the EOM, %.2f G"))


def powers(d):
    """[(power per lattice beam in W, <n>, its error)] of the light of the EOM with every setting optimized: in linear light from chapter 28, and in circular light at the field without a light shift"""
    linear = O.load(os.path.join(os.path.dirname(HERE), "28_lattice_map", "results"), "equal.json")["rows"]
    study = next(r for r in d["clouds"]["rows"] if (r["light"], r["field"], r["extinction_dB"], r["circular"]) == ("EOM", "still", None, 1))
    row = lambda r: (r.get("power_W", 0.5), r["n_window"], r["sem_window"])
    return {"0": sorted(row(r) for r in linear if r["name"] == "D2 clock, EOM" and r["wavelength_nm"] == 1064.0), "1": sorted([row(r) for r in d["deep"]["rows"]] + [row(study)])}


def cooling_figure(d):
    rows = d["clouds"]["rows"]
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, 6.8 * style.CM))
    style.setup()
    ax, bx = fig.add_axes([0.205, 0.165, 0.36, 0.68]), fig.add_axes([0.675, 0.165, 0.31, 0.68])
    off, marks = {"0": -0.22, "1": 0.0, "-1": 0.22}, {"0": "s", "1": "o", "-1": "v"}
    for key, (said, color, ls) in LIGHT.items():
        q = [(y + off[key], r) for y, (light, field, _) in enumerate(ROWS) for r in rows if (r["light"], r["field"], r["extinction_dB"], "%g" % r["circular"]) == (light, field, None, key)]
        ax.errorbar([r["n_window"] for _, r in q], [y for y, _ in q], xerr=[r["sem_window"] for _, r in q], color=color, marker=marks[key], ms=4.4, ls="none", capsize=2, lw=style.DATA_PT, label=said)
    ax.set(xscale="log", xlim=(0.007, 0.03), ylim=(len(ROWS) - 0.5, -0.5), yticks=[], xlabel="⟨n⟩ from 7 to 10 ms")
    ax.set_xticks([0.01, 0.02, 0.03], ["0.01", "0.02", "0.03"])
    ax.xaxis.set_minor_formatter(style.plt.NullFormatter())
    for y in range(1, len(ROWS)):
        ax.axhline(y - 0.5, color=style.LIGHT, lw=0.6, zorder=0)
    figures.row_names(ax, range(len(ROWS)), [said % next(r["B_G"] for r in rows if (r["light"], r["field"]) == (light, field)) for light, field, said in ROWS])
    for key, q in powers(d).items():
        said, color, ls = LIGHT[key]
        curves.draw(bx, *np.array(q).T, shape="minimum", xlog=True, ylog=True, color=color, marker=marks[key], ms=4.0, ls=ls, lw=style.DATA_PT)
    bx.set(xscale="log", yscale="log", xlim=(0.11, 2.3), ylim=(0.0072, 0.047), xlabel="power per lattice beam (W)", ylabel="⟨n⟩ from 7 to 10 ms")
    bx.set_xticks([0.125, 0.25, 0.5, 1, 2], ["0.125", "0.25", "0.5", "1", "2"])
    bx.set_yticks([0.008, 0.01, 0.02, 0.03, 0.04], ["0.008", "0.01", "0.02", "0.03", "0.04"])
    for axis in (bx.xaxis, bx.yaxis):
        axis.set_minor_locator(style.plt.NullLocator())
    fig.legend(*ax.get_legend_handles_labels(), loc="upper center", bbox_to_anchor=(0.59, 1.0), ncol=3, frameon=False, fontsize=style.TICK_PT)
    for a, letter in ((ax, "a"), (bx, "b")):
        style.panel(a, letter, x=0.0, y=1.02)
    figures.save(fig, IMAGES, "fig4_cooling", path("clouds", "deep"))


CIRCLED = {"D1 stretched, EOM": ("D$_1$, one laser with the EOM", VERMILION, "o", "-"), "D1 stretched, AOMs": ("D$_1$, an AOM for each tone", ORANGE, "s", style.DASHED),
           "D2 stretched, EOM": ("D$_2$, one laser with the EOM", BLUE, "^", "-"), "D2 stretched, AOMs": ("D$_2$, an AOM for each tone", style.OKABE_ITO["sky_blue"], "v", style.DASHED)}
SHOWN = "D1 stretched, EOM"                                        # the configuration of panels b and c and of the text


def circled(d, name=SHOWN):
    """(circular part of the lattice light, estimate, terms of the narrow resonance) of a configuration, in order"""
    q = d["stretched"]["circular"]
    return sorted((float(A), r[name]["rows"][0]["n"], r[name]["terms"]) for A, r in q.items())


def offset(S, kappa, p):
    """delta_eff / omega_z for which Eq. (34.2) holds with the shift S (in omega_z) of the pair, kappa = delta_L / Delta and p_e = p"""
    g = p / (1 + kappa * (1 - p))
    return (S * (1 - p) - np.sqrt(p) + g) / (1 - g)


def by_hand():
    """how far circular light separates the two sublevels of the stretched pair (kHz), from the two D lines alone: g_F m_F differs by one between them"""
    f, lines = 299792.458 / config.TRAP_WAVELENGTH_NM, (377.107463, 384.230484)          # THz
    near, far = [1 / (q - f) for q in lines], [1 / (q + f) for q in lines]
    scalar = 2 * (near[1] + far[1]) + near[0] + far[0]
    return 1e3 * trap.depth_MHz() * abs((near[1] - far[1]) - (near[0] - far[0])) / scalar


def conditions(d):
    """[(name of the condition, <n> in linear and in circular lattice light, each with its error)] of the pair SHOWN with the light optimized for each"""
    there = lambda f: O.load(os.path.join(os.path.dirname(HERE), "14_polarization", "results"), f)["rows"]
    pure = next(r for r in d["stretched"]["circular"]["0"][SHOWN]["rows"] if r["extinction_dB"] is None and not r["partners"])
    linear = {(r["extinction_dB"], 0.0): r for r in there("equal.json") if r["name"] == SHOWN}
    linear.update({(None, r["partners"]): r for r in there("occupied.json") if r["name"] == SHOWN and r["partners"]})
    linear[None, 0.0] = min((linear[None, 0.0], pure), key=lambda r: r["n_window"])
    circular = {(r["extinction_dB"], r["partners"]): r for r in d["stretched"]["circular"]["-1"][SHOWN]["rows"]}
    names = (("one atom, pure light", (None, 0.0)), ("extinction ratio of 20 dB", (20.0, 0.0)), ("extinction ratio of 10 dB", (10.0, 0.0)), ("1.4 partners in the site", (None, 1.4)), ("14 partners in the site", (None, 14.0)))
    return [(name, linear[key], circular[key]) for name, key in names if key in linear and key in circular]


def stretched_figure(d):
    from core import narrow
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, 6.8 * style.CM))
    style.setup()
    ax, bx, cx = fig.add_axes([0.065, 0.16, 0.25, 0.63]), fig.add_axes([0.40, 0.16, 0.25, 0.63]), fig.add_axes([0.815, 0.16, 0.175, 0.63])
    for name, (said, color, marker, ls) in CIRCLED.items():
        A, n, _ = zip(*circled(d, name))
        curves.draw(ax, np.array(A), np.array(n), color=color, marker=marker, ls=ls, ms=4.0, lw=style.DATA_PT, label=said)
    ax.set(xlabel="circular part S$_3$/S$_0$", ylabel="⟨n⟩, estimate", yscale="log")
    ax.set_yticks([0.002, 0.005, 0.01], ["0.002", "0.005", "0.01"])
    ax.yaxis.set_minor_formatter(style.plt.NullFormatter())
    A, _, q = zip(*circled(d))
    A, p, wz = np.array(A), d["stretched"]["edge"]["p"], q[0]["axial_kHz"]
    S = np.array([(t["others_kHz"] + t["lattice_kHz"]) / wz for t in q])
    curves.draw(bx, A, np.array([offset(s, t["moved_MHz"] / t["Delta_MHz"], p) for s, t in zip(S, q)]), color=INK, marker=None, ls="-", lw=1.1, label="Eq. (34.2)")
    bx.plot(A, [t["delta_eff_kHz"] / wz for t in q], ls="none", marker="o", ms=4.2, color=VERMILION, label="found by the search")
    bx.axhline(0, color=style.LIGHT, lw=0.8, zorder=0)
    bx.set(xlabel="circular part S$_3$/S$_0$", ylabel="offset δ$_{eff}$/ω$_z$")
    bx.legend(loc="lower left", frameon=False, fontsize=style.TEXT_MIN_PT)
    rows = conditions(d)
    for y, (_, a, b) in enumerate(rows):
        cx.plot([a["n_window"], b["n_window"]], [y, y], color=style.LIGHT, lw=1.6, zorder=0)
        for r, color, marker in ((a, BLUE, "s"), (b, VERMILION, "o")):
            cx.errorbar([r["n_window"]], [y], xerr=[r["sem_window"]], color=color, marker=marker, ms=4.4, ls="none", lw=0.9)
    cx.set(xscale="log", ylim=(len(rows) - 0.5, -0.5), yticks=[], xlabel="⟨n⟩ from 7 to 10 ms", xlim=(0.002, 0.07))
    cx.set_xticks([0.003, 0.01, 0.03], ["0.003", "0.01", "0.03"])
    cx.xaxis.set_minor_formatter(style.plt.NullFormatter())
    figures.row_names(cx, range(len(rows)), [r[0] for r in rows])
    fig.legend(*ax.get_legend_handles_labels(), loc="upper left", bbox_to_anchor=(0.055, 1.0), ncol=2, frameon=False, fontsize=style.TEXT_MIN_PT, columnspacing=1.4)
    line = style.plt.Line2D
    fig.legend([line([], [], ls="none", marker="s", ms=4.4, color=BLUE), line([], [], ls="none", marker="o", ms=4.4, color=VERMILION)], ["linear", "circular"], loc="upper right", bbox_to_anchor=(0.995, 1.0), ncol=2, frameon=False,
               fontsize=style.TEXT_MIN_PT)
    for a, letter in ((ax, "a"), (bx, "b"), (cx, "c")):
        style.panel(a, letter, x=0.0, y=1.02)
    figures.save(fig, IMAGES, "fig5_stretched", path("stretched"))


def limits_figure(d):
    """the stretched pair of the D1 line with one laser: (a) against the field in circular light, with every other setting searched, (b) against an error of the field and (c) against the share of every beam in the LP02 mode, both at
    the settings of the right field and of one mode, in linear and in circular light"""
    fig, (ax, bx, cx) = style.figure("two", 6.0, ncols=3)
    fig.subplots_adjust(left=0.075, right=0.985, bottom=0.18, top=0.83, wspace=0.34)
    rows = d["fields"]["rows"]
    curves.draw(ax, np.array([r["B_G"] for r in rows]), np.array([r["n"] for r in rows]), color=VERMILION, marker="o", ms=4.2, lw=style.DATA_PT)
    ax.set(xlabel="field (G)", ylabel="⟨n⟩, estimate", xlim=(0, 53), ylim=(0, None))
    looks = {"0": dict(color=BLUE, marker="s", ls=style.DASHED, label="linear lattice light"), "-1": dict(color=VERMILION, marker="o", ls="-", label="circular lattice light")}
    for A, look in looks.items():
        q = d["stretched"]["circular"][A][SHOWN]
        curves.draw(bx, np.array(q["errors_mG"]), np.array(q["errors"]), ms=4.2, lw=style.DATA_PT, **look)
        curves.draw(cx, 100 * np.array(d["two_modes"]["shares"]), np.array(d["two_modes"]["n"][A][0]), ms=4.2, lw=style.DATA_PT, **look)
    q = [d["stretched"]["circular"]["-1"][SHOWN]["rows"][0], d["two_modes"]["cloud"]]
    cx.errorbar([0.0, 100 * q[1]["share"]], [r["n_window"] for r in q], yerr=[r["sem_window"] for r in q], color=VERMILION, marker="o", mfc="white", ls="none", ms=5.0, elinewidth=0.9, label="moving cloud, circular light")
    bx.set(xlabel="error of the field (mG)", ylabel="⟨n⟩, estimate", yscale="log")
    cx.set(xlabel="power in LP$_{02}$ (%)", ylabel="⟨n⟩", ylim=(0, None))
    fig.legend(*cx.get_legend_handles_labels(), loc="upper center", ncol=3, frameon=False, fontsize=style.TICK_PT)
    for a, letter in ((ax, "a"), (bx, "b"), (cx, "c")):
        style.panel(a, letter, x=0.0, y=1.02)
    figures.save(fig, IMAGES, "figA1_limits", path("fields", "stretched", "two_modes"))


def programs_figure(d):
    """two tests of the stretched pair of the D1 line: (a) <n> after 10 ms of an atom held at a distance from the axis in the model and in the program of product states, in linear and in circular lattice light, and (b) <n> of the
    pair SHOWN in circular light against the time with the whole motion of the atoms as a wave function and on classical orbits across the core"""
    fig, (ax, bx) = style.figure("two", 6.4, ncols=2)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.17, top=0.80, wspace=0.26)
    ax.set(yscale="log")                                            # before the curves, which are smooth on the scales of their axes
    bx.set(xscale="log", yscale="log")
    for A, said, color in (("0", "linear", BLUE), ("-1", "circular", VERMILION)):
        r = np.array([q["r_um"] for q in d["second"][A]])
        curves.draw(ax, r, np.array([q["model"] for q in d["second"][A]]), color=color, marker=None, lw=style.DATA_PT, ls="-" if A == "-1" else style.DASHED, label="model, %s" % said)
        ax.plot(r, [q["second"] for q in d["second"][A]], ls="none", marker="o" if A == "-1" else "s", ms=4.6, mfc="white", mew=1.1, color=color, label="second program, %s" % said)
    ax.set(xlabel="distance from the axis (µm)", ylabel="⟨n⟩ after 10 ms", ylim=(0.0012, 0.04))
    ax.set_yticks([0.002, 0.005, 0.01, 0.02], ["0.002", "0.005", "0.01", "0.02"])
    ax.yaxis.set_minor_formatter(style.plt.NullFormatter())
    ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.06), ncol=2, frameon=False, fontsize=style.TEXT_MIN_PT, columnspacing=1.2, handlelength=2.2)
    q = d["waves"]["configurations"][SHOWN]
    t = 1e-3 * np.array(d["waves"]["times_us"])
    for key, said, look in (("orbits", "classical orbits", dict(ls="-", marker="s", mfc="white", ms=3.8, lw=1.3)), ("waves", "wave functions", dict(ls=style.DASHED, marker="o", ms=4.0, lw=1.0))):
        n, e = np.array(q[key]["n"]), np.array(q[key]["sem"])
        curves.draw(bx, t, n, np.minimum(e, 0.9 * n), "falling", color=VERMILION, label=said, **look)
    bx.set(xlim=(0.17, 12), xlabel="time (ms)", ylabel="⟨n⟩")
    bx.set_xticks([0.2, 1, 3, 10], ["0.2", "1", "3", "10"])
    bx.xaxis.set_minor_formatter(style.plt.NullFormatter())
    bx.legend(loc="lower center", bbox_to_anchor=(0.5, 1.06), ncol=2, frameon=False, fontsize=style.TEXT_MIN_PT, columnspacing=1.2, handlelength=2.2)
    for a, letter in ((ax, "a"), (bx, "b")):
        style.panel(a, letter, x=0.0, y=1.02)
    figures.save(fig, IMAGES, "figv2_programs", path("second", "waves"))


# the magnetic field without and with a shield -----------------------------------------------------------------------------------------------------------------------
SCHEMES = (("D2 clock, EOM", "EIT cooling, clock pair", BLUE, "-", 1.18), ("D2 stretched, EOM", "EIT cooling, stretched pair", VERMILION, style.DASHED, 1.18), ("m = 0", "Raman pulses on |1,0⟩", GREEN, "-.", 1.18),
           ("end", "Raman pulses on |1,−1⟩", PURPLE, style.DOTTED, 1.18))


def shield_figure(d):
    fig, (ax, bx) = style.figure("two", 8.2, ncols=2)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.135, top=0.93, wspace=0.24)
    shade = {"shield": "#F3F3F3", "held": "#E2E2E2", "found": "#CDCDCD"}
    ax.set(xscale="log", yscale="log", xlim=(0.0026, 1000), ylim=(3e-4, 0.4), xlabel="error of the field in a run (mG)", ylabel="⟨n⟩ from 7 to 10 ms")
    h = d["shield"]
    for key, (low, high) in h["time_mG"].items():
        ax.axvspan(low, high, color=shade[key], lw=0, zorder=0)
    for key, said in (("shield", "in a\nshield"), ("held", "no shield,\nfeedback"), ("found", "no shield,\nas found")):
        ax.text(np.sqrt(np.prod(h["time_mG"][key])), 0.30, said, ha="center", va="top", fontsize=style.TEXT_MIN_PT)
    for name, said, color, ls, up in SCHEMES:
        e, n = (np.array(h["schemes"][name][key]) for key in ("errors_mG", "n"))
        x = np.geomspace(0.0026, e[-1], 400)
        y = np.exp(np.interp(np.log(x), *(lambda c: (np.log(c[0]), np.log(c[1])))(curves.through(np.concatenate([[0.002, 0.05], e]), np.concatenate([[n[0], n[0]], np.maximum.accumulate(n)]), True, True))))
        ax.plot(x, y, color=color, ls=ls, lw=style.DATA_PT + 0.2)
        ax.text(0.0034, n[0] * up, said, ha="left", va="bottom", fontsize=style.TICK_PT, color=color)
    ax.set_xticks([0.01, 0.1, 1, 10, 100, 1000], ["0.01", "0.1", "1", "10", "100", "1000"])
    ax.set_yticks([0.001, 0.01, 0.1], ["0.001", "0.01", "0.1"])
    bx.set(xscale="log", xlim=(0.02, 60), ylim=(0, 175), xlabel="gradient of the field along the fiber (mG/cm)", ylabel="time to 90 percent (ms)")
    held, found = h["gradient"]["free space"], h["gradient"]["found"]
    bx.axvspan(min(held), max(held), color=shade["held"], lw=0, zorder=0)
    bx.axvspan(*found, color=shade["found"], lw=0, zorder=0)
    bx.text(np.sqrt(min(held) * max(held)), 172, "no shield,\nfree space [1]", ha="center", va="top", fontsize=style.TEXT_MIN_PT)
    bx.text(np.sqrt(np.prod(found)), 172, "no shield, as\nfound [6, 7]", ha="center", va="top", fontsize=style.TEXT_MIN_PT)
    bx.annotate("in a shield [8]", (0.0215, 163), (0.05, 163), ha="left", va="center", fontsize=style.TEXT_MIN_PT, arrowprops=dict(arrowstyle="->", lw=0.7, color=INK, shrinkB=0))
    for (L, y), color, ls in zip(h["times_ms"].items(), (VERMILION, ORANGE, BLUE), ("-", style.DASHED, style.DOTTED)):
        L, g, y = float(L), np.array(h["gradients"]), np.array(y)
        bx.plot(g, y, color=color, ls=ls, lw=style.DATA_PT + 0.2)
        i = int(np.argmin(np.abs(y - 62)))
        bx.text(g[i] * (1.12 if L < 9 else 0.9), 62, "%g mm" % L, ha="left" if L < 9 else "right", va="center", fontsize=style.TICK_PT, color=color)
    bx.text(0.024, 20, "rms length\nof the cloud", ha="left", va="center", fontsize=style.TICK_PT)
    bx.set_xticks([0.1, 1, 10], ["0.1", "1", "10"])
    for a, letter in ((ax, "a"), (bx, "b")):
        style.panel(a, letter, x=0.0, y=1.02)
    figures.save(fig, IMAGES, "fig6_shield", path("shield"))


def published_figure(d):
    p, s = d["published"], d["shifts"]
    fig, ((ax, bx), (cx, dx)) = style.figure("two", 10.6, nrows=2, ncols=2)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.105, top=0.945, wspace=0.24, hspace=0.46)
    law = lambda t, Tc: (1 + (t / Tc) ** 2) ** -1.5
    for a, name, key, top, label in ((ax, "interferometer", "contrast", 9.0, "contrast"), (bx, "memory, 70 uK", "returned", 3.0, "returned light, relative")):
        q = p[name]
        t = 1e-3 * np.array(q["times_us"])
        m = t <= top
        a.fill_between(t[m], law(t[m], q["measured_ms"] - q["error_ms"]), law(t[m], q["measured_ms"] + q["error_ms"]), color=INK, alpha=0.25, lw=0)
        a.plot(t[m], law(t[m], q["measured_ms"]), color=INK, lw=0.9, ls=style.DASHED, label="measured, as fitted")
        still = lambda y: curves.fit(t[m], np.array(y)[m], np.where(t[m] > 0, 2 * storage.NOISE, 1e-4), "falling")[:2]          # the start is exact
        a.plot(*still(q[key]), color=VERMILION, lw=style.DATA_PT, label="model")
        if name.startswith("memory"):
            a.plot(*still(p["memory"][key]), color=VERMILION, lw=0.9, ls=style.DOTTED, label="model at 90 µK")
        a.set(xlim=(0, top), ylim=(0, 1.05), xlabel="time (ms)", ylabel=label)
        a.legend(loc="upper right", frameon=False, fontsize=style.TEXT_MIN_PT, handlelength=1.8)
    q = [r for r in s["scan"] if r["wavelength_nm"] <= 830]
    cx.plot([r["wavelength_nm"] for r in q], [100 * r["ratio"] for r in q], color=VERMILION, lw=style.DATA_PT, label="model")
    e = s["published"]
    cx.errorbar([e["wavelength_nm"]], [100 - e["reduction_percent"]], yerr=[e["error_percent"]], color=INK, marker="s", ms=4, ls="none", capsize=2, lw=0.9, label="measured")
    cx.set(xlim=(797, 831), ylim=(0, 22), xlabel="wavelength of the lattice (nm)", ylabel="shift left (percent)")
    cx.legend(loc="upper center", frameon=False, fontsize=style.TEXT_MIN_PT)
    f = s["free_space"]
    rows = [("806 nm, |1,−1⟩, |2,+1⟩ [3]", e["zero_G"], e["zero_error_G"], e["model_zero_G"])] + [("1064 nm, %s [4]" % said, *f["fields_G"][name], f["model_G"][name]) for name, said in (("m = 0", "|1,0⟩, |2,0⟩"), ("clock", "|1,−1⟩, |2,+1⟩"), ("other clock", "|1,+1⟩, |2,−1⟩"))]
    for i, (said, G, error, model) in enumerate(rows):
        dx.errorbar([G], [i], xerr=[error], color=INK, marker="s", ms=4, ls="none", capsize=2, lw=0.9, label="measured" if not i else None)
        dx.plot([model], [i], ls="none", marker="o", ms=5.5, mfc="none", mew=1.2, color=VERMILION, label="model" if not i else None)
        dx.text(3.12, i - 0.32, said, ha="left", va="center", fontsize=style.TICK_PT)
    dx.set(xlim=(3.0, 6.4), ylim=(3.6, -0.75), yticks=[], xlabel="field without a light shift (G)")
    dx.legend(loc="upper right", frameon=False, fontsize=style.TEXT_MIN_PT)
    for a, letter in ((ax, "a"), (bx, "b"), (cx, "c"), (dx, "d")):
        style.panel(a, letter, x=0.0, y=1.02)
    figures.save(fig, IMAGES, "figv1_published", path("published", "shifts"))


def without_change(nm):
    """the part of the light shift of the clock pair at 3.23 G that circular light leaves at a wavelength (nm) when the vector part is the same for both hyperfine levels, over the shift in linear light"""
    pair, U = ((1, -1), (2, 1)), 0.1
    even, odd = ground_shift.operator(nm, 0.0), 0.5 * (ground_shift.operator(nm, 1.0) - ground_shift.operator(nm, -1.0))
    M = even + np.trace(odd @ structure.JZ) / np.trace(structure.JZ @ structure.JZ) * structure.JZ
    p = k.LEVELS["5S1/2"]

    def nu(depth):
        w, v = np.linalg.eigh(p["A_MHz"] * structure.IJ + k.MU_B_MHZ_PER_G * 3.229 * (p["g_J"] * structure.JZ + k.G_I * structure.IZ) - depth * M)
        e = [w[int(np.argmax((structure.COUPLED[:, structure.STATES.index(s)] @ v) ** 2))] for s in pair]
        return e[1] - e[0]
    return abs(1e3 * (nu(U) - nu(0.0)) / storage.pair_shift(pair, 3.229, U, 0.0, nm))


def page_values(d):
    v = {}
    if "shifts" in d:
        s = d["shifts"]
        at = lambda key: s["clock_kHz"][key][int(np.argmin(np.abs(np.array(s["fields_G"]) - 3.2)))]
        exact = s["others_kHz"]["clock"]
        p = s["published"]
        v.update(zero="%.2f" % s["zero_G"], shift_linear=two(abs(1e3 * exact["0"])), shift_circular=two(abs(1e3 * exact["1"])), left="%.0f" % (100 * abs(exact["1"] / exact["0"])), stretched_circular="%.0f" % abs(s["others_kHz"]["stretched"]["1"]),
                 pub_left="%.0f" % (100 * p["model_ratio"]), pub_zero="%.2f" % p["model_zero_G"], zero_percent="%.2f" % (abs(s["zero_09_G"] - s["zero_G"]) / 10), **{"%s_%s" % (key, name): form % q[at] for name, q in s["vector"].items() for key, at, form in (("vector", "field_G", "%.3f"), ("still", "zero_G", "%.2f"))}, zero_low="%.1f" % min(r["zero_G"] for r in s["scan"] if r["zero_G"]))
    if "storage" in d:
        c = d["storage"]["cases"]
        say = lambda name, key="useful_us": ("%#.2g" % (1e-3 * c[name][key]) if c[name][key] < 9950 else "%.0f" % (1e-3 * c[name][key])) if c[name][key] == c[name][key] else "%.0f" % (1e-3 * c[name]["times_us"][-1])
        v.update(t_linear=say("linear"), t_linear_e="%.1f" % (1e-3 * c["linear"]["fall_us"]), t_clock=say("circular, clock field"), t_still=say("circular, still field"), t_other=say("other sense"), t_100mG=say("field +0.1"),
                 t_50mG=say("field +0.05"), t_part=say("part 0.9"), t_own=say("part 0.9, own field"), t_cold=say("at 10 uK"), t_1mG=say("gradient 1 mG"), t_10mG=say("gradient 10 mG"), t_03mG=say("gradient 0.3 mG"), t_best_03mG=say("lower field, gradient 0.3 mG"), t_best=say("lower field, gradient 0 mG"),
                 half_Hz=("%.0f" % d["storage"]["half_Hz"]).replace("-", "−"), lower_mG="%.0f" % abs(1e3 * d["storage"]["lower_G"]), least_depth="%.2f" % d["storage"]["depths"]["least"]["lower"], mean_depth="%.2f" % d["storage"]["depths"]["mean"], regressed="%.2f" % d["storage"]["depths"]["regressed"], late_flat="%.0f" % (100 * d["storage"]["depths"]["late_flat"]), cloud_mm="%.1f" % CLOUD_MM, gradient="%.0f" % (10 / CLOUD_MM),
                 late_still="%.0f" % (100 * c["circular, still field"]["after_100ms"]), late_best="%.0f" % (100 * c["lower field, gradient 0 mG"]["after_100ms"]), t_cooled=say("after the cooling"), t_best_cooled=say("after the cooling, lower field"), cooled_photons="%.0f" % d["storage"]["photons"],
                 cooled_uK="%.1f" % (d["storage"]["warmer_uK"] - 200.0), sets_ms="%.0f" % (1e-3 * np.std(c["circular, still field"]["useful_each_us"], ddof=1)), orbits="%d" % d["storage"]["atoms"], lattice_photons="%.2g" % (1.9e-6 * c["circular, still field"]["useful_us"]), t_stretched=say("stretched, gradient 0.1 mG"),
                 slope="%.1f" % d["storage"]["slope_kHz_per_G"]["clock"], slope_axis="%.2f" % d["storage"]["slope_kHz_per_G"]["clock"], gain="%.0f" % (c["circular, still field"]["useful_us"] / c["linear"]["useful_us"]) if c["circular, still field"]["useful_us"] == c["circular, still field"]["useful_us"] else "200",
                 both="%.2f" % np.mean(c["from both sides"]["returned"][5:40]), both_loaded="%.2f" % np.mean(c["from both sides, as loaded"]["returned"][5:25]))
    crowd = collisions.Partners(1)                                 # the mean density of one other atom of the site at the place of an atom, and the shift of the pair by it
    density = float(np.sum(2 * np.pi * crowd.r * crowd.rho ** 2) * crowd.r[1] / (2 * np.sqrt(np.pi) * 1e6 * np.sqrt(k.HBAR / (2 * k.MASS * 2e3 * np.pi * trap.axial_frequency_kHz()))))          # um^-3
    v.update(partner_density="%.0f" % (100 * density), partner_Hz="%.1g" % (0.4 * density))
    if "shifts" in d:                                              # the three effects that shift the two hyperfine levels against each other
        near, excited, whole = (1e6 * d["shifts"]["depth_MHz"] * q for q in ground_shift.effects(config.TRAP_WAVELENGTH_NM))
        v.update(effect_near=two(near), effect_excited=("%.0f" % (excited - near)).replace("-", "−"), effect_elements=two(whole - excited), miss_806="%.0f" % (100 * without_change(806.0) / (100 - d["shifts"]["published"]["reduction_percent"])))
    if "shield" in d:                                              # the field without and with a shield
        h, f = d["shield"], d["shifts"]["free_space"]
        v.update(high_bears="%.1f" % (1e-3 * overview.high_borne(places.top(HERE))), bear_stretched="%.0f" % h["schemes"]["D2 stretched, EOM"]["twice_mG"], bear_end="%.0f" % h["schemes"]["end"]["twice_mG"], t_found=two(h["fiber_ms"]), t_held=two(h["free_space_ms"]), t_long=two(h["long_ms"]), free_gradient=two(float(np.mean(h["gradient"]["free space"]))),
                 fields_percent="%.1f" % max([100 * abs(f["model_G"][n] / f["fields_G"][n][0] - 1) for n in f["model_G"]] + [100 * abs(d["shifts"]["published"]["model_zero_G"] / d["shifts"]["published"]["zero_G"] - 1)]), coil_10=two(h["coils_mG"]["10"]), coil_20=two(h["coils_mG"]["20"]),
                 **{"free_%s" % n.replace(" ", "").replace("=", ""): "%.2f" % G for n, G in f["model_G"].items()}, **{"measured_%s" % n.replace(" ", "").replace("=", ""): "%.2f ± %.2f" % tuple(G) for n, G in f["fields_G"].items()})
    if "echo" in d:
        v.update(echo_low="%.0f" % (100 * min(d["echo"]["99 percent"])), echo_left="%.0f" % (1e4 * 2 * 0.01))
    if "published" in d:
        p = d["published"]
        v.update(pub_contrast="%.1f" % p["interferometer"]["model_ms"], pub_contrast_77="%.1f" % p["interferometer, 77 uK"]["model_ms"], pub_memory="%.2f" % p["memory"]["model_ms"], pub_memory_70="%.2f" % p["memory, 70 uK"]["model_ms"])
    if "clouds" in d:
        for r in d["clouds"]["rows"]:
            v["n_%s_%s_%s_%s" % (r["light"].lower(), {0: "lin", 1: "plus", -1: "minus"}[int(r["circular"])], r["field"], "pure" if r["extinction_dB"] is None else "%.0f" % r["extinction_dB"])] = two(r["n_window"])
    if "searches" in d:                                            # the estimates at the clock field in pure light, and those of circular light without its vector parts
        for r in d["searches"]["rows"]:
            if r["extinction_dB"] is None and r["field"] == "clock":
                v["est_%s_%s" % (r["light"].lower(), {0: "lin", 1: "plus", -1: "minus"}[int(r["circular"])])] = two(r["n"])
    if "deep" in d and "clouds" in d:                              # <n> in the deepest and in the shallowest lattice, in linear and in circular light
        ends = powers(d)
        v.update({"%s_%s" % (at, {"0": "lin", "1": "plus"}[key]): two(q[k][1]) for key, q in ends.items() for at, k in (("deep", -1), ("shallow", 0))}, deep_W="%g" % ends["1"][-1][0])
    if "two_modes" in d:                                           # one percent of every beam in the second guided mode, for one laser with the EOM
        q = d["two_modes"]["n"]
        v.update(modes_plus=two(q["-1"][0][-1]), modes_lin=two(q["0"][0][-1]), modes_plus_0=two(q["-1"][0][0]), modes_lin_0=two(q["0"][0][0]), modes_times="%.0f" % max(q["-1"][0][-1] / q["-1"][0][0], q["0"][0][-1] / q["0"][0][0]))
        v.update({"modes_%s" % part: two(d["two_modes"][part + "_alone"]["-1"][0]) for part in ("lattice", "cooling")}, modes_cloud=two(d["two_modes"]["cloud"]["n_window"]))
    if "fields" in d:                                              # the weakest field at which the pair stays within half of its lowest estimate
        rows = d["fields"]["rows"]
        v["field_weak"] = "%.0f" % min(r["B_G"] for r in rows if r["n"] < 1.5 * rows[0]["n"])
    if "second" in d:                                              # an atom held on the axis in the model and in the second program
        for side, A in (("lin", "0"), ("plus", "-1")):
            v.update({"%s_axis_%s" % (key, side): two(d["second"][A][0][key]) for key in ("model", "second")})
    if "stretched" in d:                                           # the pair SHOWN: its clouds in linear and in circular lattice light, the shift of the pair by this light, and the offsets of the dark resonance
        c, ends = conditions(d), {A: q for A, _, q in circled(d)}
        v.update({"circle_free_%g" % r["extinction_dB"]: two(r["n_window"]) for r in d["stretched"]["circular"]["-1"]["D1 stretched, AOMs"]["rows"] if r["extinction_dB"] and not r["partners"]})          # with an AOM for each tone
        v["circle_lin_own"] = two(d["stretched"]["circular"]["0"][SHOWN]["rows"][0]["n_window"])          # at the settings of the lowest estimate in linear light
        v["pulses_many"] = two(next(r["n_window"] for r in O.load(os.path.join(os.path.dirname(HERE), "37_best_scheme", "results"), "together.json")["end"] if r["partners"] == 14.0))          # the Raman pulses with as many partners
        v.update({"circle_%s_%s" % (key, side): two(r[k]["n_window"]) for key, r in zip(("one", "20", "10", "few", "many"), c) for side, k in (("lin", 1), ("plus", 2))})
        v.update(circle_hand="%.0f" % by_hand(), circle_kHz="%.0f" % abs(ends[-1.0]["lattice_kHz"]), circle_percent="%.1f" % (1e-2 * abs(ends[-1.0]["lattice_kHz"])), circle_S="%.2f" % ((ends[-1.0]["lattice_kHz"] + ends[-1.0]["others_kHz"]) / ends[-1.0]["axial_kHz"]),
                 circle_d_lin=("%.2f" % (ends[0.0]["delta_eff_kHz"] / ends[0.0]["axial_kHz"])).replace("-", "−"), circle_d_plus=("%.2f" % (ends[-1.0]["delta_eff_kHz"] / ends[-1.0]["axial_kHz"])).replace("-", "−"))
        for name, tag in (("D1 stretched, AOMs", "d1_aoms"), ("D2 stretched, EOM", "d2_eom"), ("D2 stretched, AOMs", "d2_aoms")):
            own = next(r["n_window"] for r in O.load(os.path.join(os.path.dirname(HERE), "14_polarization", "results"), "equal.json")["rows"] if r["name"] == name and r["extinction_dB"] is None)          # the value of chapter 14, which stands on the other pages too
            v.update({"circle_%s_lin" % tag: two(own), "circle_%s_plus" % tag: two(d["stretched"]["circular"]["-1"][name]["rows"][0]["n_window"])})
        q = d["stretched"]["circular"]["-1"][SHOWN]
        borne = np.interp(1.5 * q["errors"][0], q["errors"], q["errors_mG"])          # an error of the field moves the pair by 1.4 kHz/mG, and one of the power of the lattice by its share of the vector shift
        v.update(circle_mG="%.0f" % borne, circle_power="%.0f" % (100 * 1.4 * borne / abs(ends[-1.0]["lattice_kHz"])))
        v.update({"circle_est_%s" % side: two(next(n for A, n, _ in circled(d) if A == at)) for side, at in (("lin", 0.0), ("half", -0.4), ("plus", -1.0))})
    if "waves" in d:                                               # the pair SHOWN with its whole motion as a wave function, and on the orbits of the same atoms
        r = d["waves"]["configurations"][SHOWN]
        v.update(wave_atoms="%d" % r["atoms"], wave_photons="%.0f" % r["photons"], wave_chance="%.2f" % min(r["chance"]), **{key: "%.4f ± %.4f" % (r[kind]["n_window"], r[kind]["sem_window"]) for key, kind in (("wave_circle", "waves"), ("orbit_circle", "orbits"))},
                 **{key: "%.1f" % (100 * r["P0"][kind]) for key, kind in (("wave_ground", "waves"), ("orbit_ground", "orbits"))})
    if "sense" in d:                                               # the moving clouds in both senses of a circular part of 0.4
        n = {side: d["sense"][A][SHOWN]["n_window"] for side, A in (("right", "-0.4"), ("wrong", "0.4"))}
        v.update(sense_right=two(n["right"]), sense_wrong=two(n["wrong"]), sense_ratio="%.0f" % (n["wrong"] / n["right"]))
    if "causes" in d:
        v.update({"cause_%s" % r["light"].lower(): two(r["n"]) for r in d["causes"]["rows"] if r["without"] == "vector parts"})
    return v


def page_content():
    d = load()
    values = page_values(d)
    contents = lambda page: pages.contents_block(os.path.join(HERE, page))
    return pages.restrict(HERE, {"README.md": (dict(nav=pages.nav_block(HERE, "README.md")), values), "APPENDIX.md": (dict(nav=pages.nav_block(HERE, "APPENDIX.md"), contents=contents("APPENDIX.md")), values),
                                 "VALIDATION.md": (dict(nav=pages.nav_block(HERE, "VALIDATION.md"), contents=contents("VALIDATION.md")), values)})


FIGURES = {"shift": (shift_figure, ("shifts",)), "storage": (storage_figure, ("storage", "echo")), "tolerance": (tolerance_figure, ("storage",)), "cooling": (cooling_figure, ("clouds", "deep")),
           "stretched": (stretched_figure, ("stretched",)), "limits": (limits_figure, ("fields", "stretched", "two_modes")), "programs": (programs_figure, ("second", "waves")), "published": (published_figure, ("published", "shifts")), "shield": (shield_figure, ("shield",))}

if __name__ == "__main__":
    d = load()
    for name, (draw, needs) in FIGURES.items():
        if (not sys.argv[1:] or name in sys.argv[1:]) and all(k in d for k in needs):
            draw(d)
    if not sys.argv[1:]:
        pages.sync_all(HERE, page_content())
