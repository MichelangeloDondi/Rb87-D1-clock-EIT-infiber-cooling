"""The figures of chapter 45 and the generated numbers of its pages.

Fig. 45.1 (images/fig1_pairs.png): the two pairs of photons at the site of an atom, the levels with the first sidebands, and the strength of both across the core.
Fig. 45.2 (images/fig2_sweeps.png): the share of the atoms that one sweep moves, against the power and against an error of the frequency, and the two sides of the carrier in elliptical lattice light.
Fig. 45.3 (images/fig3_reading.png): the spectrum before and after the cooling, and the uncertainty of the share of the excited atoms against the number of atoms.
Fig. 45.4 (images/fig4_cooling.png): <n> against the time while the sweeps cool, for several powers and purities.
Fig. 45.5 (images/fig5_microwave.png): the light of two beams whose polarizations stand at an angle, the sweep of a microwave, and the EIT cooling in such a lattice.
Fig. 45.6 (images/fig6_modulator.png): the power in the lines of a modulated beam, the atoms that a sweep moves with the modulator in a lattice beam against the ellipse of its light, and the heating by the patterns that the second beam forms with the lattice."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, HERE)
import numpy as np                                                 # noqa: E402
from scipy.interpolate import PchipInterpolator                    # noqa: E402
from scipy.ndimage import gaussian_filter1d                        # noqa: E402
from scipy.special import jv                                       # noqa: E402
from core import curves, figures, lattice_raman as L, optimize as O, pages, style          # noqa: E402
import run                                                         # noqa: E402

IMAGES, RESULTS = os.path.join(HERE, "images"), os.path.join(HERE, "results")
FILES = ("theory", "sweeps", "errors", "elliptical", "felt", "alone", "spectrum", "cooling", "heated", "microwave", "turned", "modulator", "arm", "searched", "moving", "limits", "route")
BLUE, GREEN, VERM, ORANGE, PURPLE = (style.OKABE_ITO[k] for k in ("blue", "bluish_green", "vermilion", "orange", "reddish_purple"))
LEVEL = {2: (ORANGE, "^", style.DASHED), 1: (GREEN, "o", "-"), 0: (style.INK, "s", "-")}
BEFORE, AFTER = 1.7, 0.027                                         # the mean occupations of the spectrum
two = lambda x: "%.*f" % (2 if x >= 0.095 else 3 if x >= 0.0095 else 4, x)


def path(*names):
    return [os.path.join(RESULTS, n + ".json") for n in names]


def load():
    return {n: O.load(RESULTS, n + ".json") for n in FILES if os.path.exists(os.path.join(RESULTS, n + ".json"))}


def thermal(n, levels):
    p = (n / (1 + n)) ** np.arange(levels) / (1 + n)
    return p / p.sum()


def shares(ax, x, y, color, marker, ls, label, hollow=False, shape="rising", part=1.0):
    """the shares y (percent) of the computed clouds and the flattest curve of the shape that their number of atoms allows. part is the share of their error that belongs to one point alone: the clouds of (b) hold the same atoms"""
    p = np.clip(np.asarray(y) / 100, 1e-6, 1)
    err, look = part * 100 * np.sqrt(p * (1 - p) / run.COUNTED), dict(color=color, marker=marker, ms=4, mfc="white" if hollow else color)
    line = curves.fit(x, y, err, shape, xlog=ax.get_xscale() == "log")[:2] if max(y) > 1 else (x, y)
    ax.plot(*line, color=color, ls=ls, lw=style.DATA_PT)
    ax.plot(x, y, ls="none", **look)
    ax.plot([], [], ls=ls, lw=style.DATA_PT, label=label, **look)


def arrow(ax, a, b, color, ls="-"):
    ax.annotate("", xy=b, xytext=a, arrowprops=dict(arrowstyle="-|>", color=color, lw=1.2, ls=ls, shrinkA=0, shrinkB=0, mutation_scale=8), zorder=5)


def pairs_figure(d):
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, 6.4 * style.CM))
    style.setup()
    ax, bx = fig.add_axes([0.005, 0.02, 0.60, 0.90]), fig.add_axes([0.70, 0.175, 0.275, 0.70])
    ax.axis("off")
    ax.set(xlim=(0, 11.2), ylim=(-0.8, 7.9), xticks=[], yticks=[])
    small = dict(fontsize=style.TICK_PT)
    for x, first, said, momentum in ((1.2, -1, "same direction", "0"), (3.9, 1, "opposite directions", "2ħk")):          # the photon of the lattice comes from below or from above, that of the second beam goes up
        arrow(ax, (x - 0.32, 3.6 + first * 2.3), (x - 0.32, 3.6 + first * 0.3), VERM)
        arrow(ax, (x + 0.32, 3.9), (x + 0.32, 5.9), PURPLE)
        ax.plot([x], [3.6], "o", ms=6, color=BLUE, zorder=6)
        ax.text(x, 6.75, said, ha="center", va="center", **small)
        ax.text(x, 0.55, momentum, ha="center", va="center", fontsize=style.LABEL_PT)
    ax.text(2.55, -0.35, "momentum transferred", ha="center", va="center", **small)
    ax.text(0.62, 2.2, "lattice", ha="right", va="center", color=VERM, rotation=90, **small)
    ax.text(1.98, 4.9, "second beam", ha="center", va="center", color=PURPLE, rotation=90, **small)
    a, b = 7.2, 9.9
    for y0, color, name in ((0.0, BLUE, "|1,−1⟩"), (5.0, VERM, "|2,−1⟩")):
        for n in range(3):
            ax.plot([a, b], [y0 + 0.75 * n] * 2, color=color, lw=1.3)
            ax.text(b + 0.12, y0 + 0.75 * n, "n = 2" if n == 2 else "%d" % n, ha="left", va="center", color=color, **small)
        ax.text(a - 0.15, y0 + 0.75, name, ha="right", va="center", color=color, fontsize=style.LABEL_PT)
    arrow(ax, (7.95, 0.75), (7.95, 5.0), style.INK)
    arrow(ax, (9.15, 0.0), (9.15, 5.75), style.MUTED, style.DASHED)
    ax.text(7.83, 3.1, "red\nsideband", ha="right", va="center", **small)
    ax.text(9.28, 3.1, "blue\nsideband", ha="left", va="center", color=style.MUTED, **small)
    q = d["theory"]
    p = np.array(q["profile"])
    for key, color, ls, said in (("light", VERM, "-", "lattice light"), ("microwave", PURPLE, style.DASHED, "microwave")):
        s = np.array(q[key]["sideband"]) * (p if key == "light" else 1.0)
        s = s / s[-1]
        bx.plot(p, s, color=color, ls=ls, lw=style.DATA_PT, label=said)
    bx.set(xlim=(0.2, 1.0), ylim=(0, 1.05), xlabel="depth over that on the axis", ylabel="strength of the first sideband")
    bx.legend(loc="lower right", frameon=False, fontsize=style.TICK_PT)
    style.panel(ax, "a", x=0.012, y=1.0)
    style.panel(bx, "b", x=0.0, y=1.03)
    figures.save(fig, IMAGES, "fig1_pairs", path("theory"))


def sweeps_figure(d):
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, 6.4 * style.CM))
    style.setup()
    ax, bx, cx = (fig.add_axes([x, 0.18, w, 0.70]) for x, w in ((0.062, 0.265), (0.395, 0.265), (0.735, 0.250)))
    rows = d["sweeps"]["rows"]
    ax.set(xscale="log")
    for n, us in ((2, 2000.0), (1, 2000.0), (1, 1000.0), (0, 2000.0)):
        color, marker, ls = LEVEL[n]
        x, y = np.array(sorted((r["power_mW"], 100 * r["share"]) for r in rows if r["level"] == n and r["length_us"] == us)).T
        shares(ax, x, y, color, marker, style.DOTTED if us == 1000.0 else ls, "n = %d, %g ms" % (n, 1e-3 * us), us == 1000.0)
    ax.set(xlim=(2.6, 118), ylim=(-3, 70), xlabel="power in the resonant line (mW)", ylabel="atoms moved to F = 2 (percent)")
    ax.set_xticks([3, 10, 30, 100], ["3", "10", "30", "100"])
    ax.set_yticks([0, 20, 40, 60])
    ax.xaxis.set_minor_formatter(style.plt.NullFormatter())
    ax.legend(loc="upper left", frameon=False, fontsize=style.TICK_PT)
    for start, color, marker, ls, said in (("colder", BLUE, "s", style.DASHED, "from 100/15 µK"), ("default", GREEN, "o", "-", "from 200/30 µK"), ("hotter", VERM, "^", style.DOTTED, "from 400/60 µK")):
        x, y = np.array(sorted((-r["off_kHz"], 100 * r["share"]) for r in d["errors"]["rows"] if (r["start"], r["shape"]) == (start, "constant"))).T
        shares(bx, x, y, color, marker, ls, said, shape="maximum", part=0.3)
    bx.set(xlim=(-66, 66), ylim=(0, 34), xlabel="error of the frequency (kHz)", ylabel="atoms of n = 1 moved (percent)")
    bx.legend(loc="lower center", frameon=False, fontsize=style.TICK_PT)
    cx.axvspan(-circular(15.0), circular(15.0), color=style.LIGHT, alpha=0.45, lw=0, zorder=0)
    cx.axhline(1.0, color=style.MUTED, ls=style.DASHED, lw=1.0, zorder=1)
    for key, color, marker, ls, said in (("share", VERM, "o", "-", "from 345 kHz"), ("wider", BLUE, "s", style.DASHED, "from 405 kHz")):
        c, ratio, err = two_sides(d["elliptical"], key)
        x, y, _ = curves.fit(c, np.log(ratio), np.maximum(err / ratio, 1e-3), "falling")
        cx.plot(x, np.exp(y), color=color, ls=ls, lw=style.DATA_PT)
        cx.errorbar(c, ratio, yerr=err, color=color, marker=marker, ms=4, ls="none", elinewidth=0.8)
        cx.plot([], [], color=color, ls=ls, marker=marker, ms=4, lw=style.DATA_PT, label=said)
    cx.legend(loc="lower left", frameon=False, fontsize=style.TICK_PT)
    cx.set(yscale="log", xlim=(-0.9, 0.9), ylim=(0.45, 2.2), xlabel="circular part of the lattice light", ylabel="red over blue side")
    cx.set_xticks([-0.8, -0.4, 0, 0.4, 0.8])
    cx.set_yticks([0.5, 0.7, 1.0, 1.4, 2.0], ["0.5", "0.7", "1", "1.4", "2"])
    cx.yaxis.set_minor_formatter(style.plt.NullFormatter())
    for a, letter in ((ax, "a"), (bx, "b"), (cx, "c")):
        style.panel(a, letter, x=0.0, y=1.02)
    figures.save(fig, IMAGES, "fig2_sweeps", path("sweeps", "errors", "elliptical"))


def circular(dB):
    """the largest circular part of light of an extinction ratio (dB), when its two linear components are a quarter of a period apart"""
    wrong = 10 ** (-dB / 10) / (1 + 10 ** (-dB / 10))
    return 2 * np.sqrt(wrong * (1 - wrong))


def two_sides(q, key="share"):
    """the circular parts of the lattice light, and the share of n = 1 that the sweep on the red side moves over that of n = 0 on the blue side, which is the share on the red side with the other sense of the circular part, with the
    standard error from the samples of the orbits"""
    c, s = np.array(q["circular"]), np.array(q["samples" if key == "share" else "wider_samples"])
    ratio = s / s[:, ::-1]
    return c, ratio.mean(0), ratio.std(0, ddof=1) / np.sqrt(len(s)) * (c != 0)


def reading_figure(d):
    fig, (ax, bx) = style.figure("two", 6.4, ncols=2)
    fig.subplots_adjust(left=0.075, right=0.985, bottom=0.17, top=0.90, wspace=0.24)
    q = d["spectrum"]
    off, share = -np.array(q["below_kHz"]), np.array(q["share"])
    k, fine = np.argsort(off), np.linspace(-420, 420, 841)
    for n, color, ls, said in ((BEFORE, ORANGE, style.DASHED, "before, ⟨n⟩ = %.1f" % BEFORE), (AFTER, GREEN, "-", "after, ⟨n⟩ = %.3f" % AFTER)):
        y = PchipInterpolator(off[k], np.log(np.maximum((thermal(n, len(share)) @ share)[k], 1e-6)))(fine)
        wide = 0.5 * (1 - np.tanh((np.abs(fine) - 255) / 8))              # the 880 orbits leave ripples on the wide side of each sideband, which a mean over 15 kHz takes away. Its edge near 300 kHz is steep
        y = np.where(np.abs(fine) > 45, wide * gaussian_filter1d(y, 15.0) + (1 - wide) * gaussian_filter1d(y, 5.0), y)
        ax.plot(fine, 100 * np.exp(y), color=color, ls=ls, lw=style.DATA_PT, label=said)
    ax.set(yscale="log", xlim=(-400, 400), ylim=(0.01, 300), xlabel="distance of the pulse from the carrier (kHz)", ylabel="atoms moved to F = 2 (percent)")
    ax.set_yticks([0.01, 0.1, 1, 10, 100], ["0.01", "0.1", "1", "10", "100"])
    ax.legend(loc="upper center", ncol=2, frameon=False, fontsize=style.TICK_PT, columnspacing=1.0, handlelength=1.8)
    q = d["limits"]
    for name, color, ls in (("lattice light, 10 mW", VERM, "-"), ("microwave, 33 kHz", PURPLE, style.DASHED), ("train at 780 nm", style.INK, style.DOTTED)):
        bx.plot(q["train_atoms"] if name.startswith("train") else q["atoms"], 100 * np.array(q["rows"][name]), color=color, ls=ls, lw=style.DATA_PT, label=name)
    bx.set(xscale="log", yscale="log", xlim=(1e3, 1e7), ylim=(1, 220), xlabel="atoms in all the runs together", ylabel="uncertainty of P(n ≥ 1) (percent)")
    bx.set_yticks([1, 3, 10, 30, 100], ["1", "3", "10", "30", "100"])
    bx.yaxis.set_minor_formatter(style.plt.NullFormatter())
    bx.legend(loc="upper right", frameon=False, fontsize=style.TICK_PT)
    style.panel(ax, "a", x=0.0, y=1.02)
    style.panel(bx, "b", x=0.0, y=1.02)
    figures.save(fig, IMAGES, "fig3_reading", path("spectrum", "limits"))


def cooling_figure(d):
    fig, (ax, bx) = style.figure("two", 6.4, ncols=2)
    fig.subplots_adjust(left=0.075, right=0.985, bottom=0.17, top=0.96, wspace=0.24)
    q = d["cooling"]
    t = 1e-3 * np.array(q["times_us"])
    colors = {200.0: (BLUE, "-", "o"), 100.0: (GREEN, style.DASHED, "s"), 50.0: (ORANGE, style.DOTTED, "^"), 20.0: (PURPLE, (0, (5, 1.5, 1, 1.5)), "D")}
    for P, (color, ls, m) in colors.items():
        r = next(r for r in q["rows"] if (r["power_mW"], r["extinction_dB"]) == (P, 20.0))
        fine = np.linspace(t[0], t[-1], 200)
        ax.plot(fine, np.exp(PchipInterpolator(t, np.polyval(np.polyfit(t, np.log(r["n_t"]), 4), t))(fine)), color=color, ls=ls, lw=style.DATA_PT)
        ax.errorbar(t, r["n_t"], yerr=r["sem_t"], color=color, marker=m, ms=3.6, ls="none", elinewidth=0.8, label="%g mW" % P)
    ax.set(yscale="log", xlim=(0, 21), ylim=(0.003, 4), xlabel="cooling time (ms)", ylabel="mean axial occupation ⟨n⟩")
    ax.set_xticks([0, 5, 10, 15, 20])
    ax.legend(loc="lower left", frameon=False, fontsize=style.TICK_PT)
    for dB, color, m, said in ((None, BLUE, "o", "pure light"), (20.0, GREEN, "s", "20 dB"), (10.0, VERM, "^", "10 dB")):
        r = sorted((r for r in q["rows"] if r["extinction_dB"] == dB), key=lambda r: r["power_mW"])
        x, y = [v["power_mW"] for v in r], [v["n_t"][-1] for v in r]
        bx.plot(x, y, color=color, marker=m, ms=4, lw=style.DATA_PT, ls={None: "-", 20.0: style.DASHED, 10.0: style.DOTTED}[dB], label=said + " after 20 ms")
        bx.errorbar(x, y, yerr=[v["sem_t"][-1] for v in r], color=color, ls="none", elinewidth=0.8)
    h = {r["power_mW"]: r["heated"][1] - r["still"][1] for r in d["heated"]["rows"] if r["power_mW"]}          # after 20 ms
    r = sorted((r for r in q["rows"] if r["extinction_dB"] == 20.0), key=lambda r: r["power_mW"])
    bx.plot([v["power_mW"] for v in r], [v["n_t"][-1] + h[v["power_mW"]] for v in r], color=GREEN, marker="s", mfc="white", ms=4, lw=1.0, ls=(0, (1, 1.2)), label="20 dB, a lattice that heats")
    bx.set(xscale="log", yscale="log", xlim=(17, 240), ylim=(0.003, 4), xlabel="power of the second beam in its resonant line (mW)", ylabel="mean axial occupation ⟨n⟩")
    bx.set_xticks([20, 50, 100, 200], ["20", "50", "100", "200"])
    bx.xaxis.set_minor_formatter(style.plt.NullFormatter())
    bx.legend(loc="upper right", frameon=False, fontsize=style.TICK_PT)
    style.panel(ax, "a", x=0.0, y=1.02)
    style.panel(bx, "b", x=0.0, y=1.02)
    figures.save(fig, IMAGES, "fig4_cooling", path("cooling", "heated"))


def microwave_figure(d):
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, 6.2 * style.CM))
    style.setup()
    ax, bx, cx = (fig.add_axes([x, 0.18, w, 0.70]) for x, w in ((0.062, 0.255), (0.395, 0.255), (0.735, 0.250)))
    z = np.linspace(-0.5, 0.5, 201)
    ax.plot(532 * z, 1 + np.cos(np.pi / 4) * np.cos(2 * np.pi * z), color=style.INK, lw=style.DATA_PT)
    ax.plot(532 * z, np.sin(np.pi / 4) * np.sin(2 * np.pi * z), color=PURPLE, ls=style.DASHED, lw=style.DATA_PT)
    ax.axhline(0, color=style.LIGHT, lw=0.5, zorder=0)
    ax.text(0, 1.05, "intensity", ha="center", va="center", fontsize=style.TICK_PT)
    ax.text(150, -0.42, "circular part", ha="center", va="center", fontsize=style.TICK_PT, color=PURPLE)
    ax.set(xlim=(-266, 266), ylim=(-0.9, 2.0), xlabel="z (nm)", ylabel="light over the sum of both beams")
    ax.set_xticks([-200, 0, 200])
    ax.set_yticks([-0.5, 0.0, 0.5, 1.0, 1.5])
    rows = d["microwave"]["rows"]
    bx.set(xscale="log")
    for n, us in ((2, 2000.0), (1, 2000.0), (1, 1000.0), (0, 2000.0)):
        color, marker, ls = LEVEL[n]
        x, y = np.array(sorted((r["rabi_kHz"], 100 * r["share"]) for r in rows if r["level"] == n and r["length_us"] == us)).T
        shares(bx, x, y, color, marker, style.DOTTED if us == 1000.0 else ls, "n = %d, %g ms" % (n, 1e-3 * us), us == 1000.0)
    bx.set(xlim=(8.5, 118), ylim=(-3, 85), xlabel="Rabi frequency of the microwave (kHz)", ylabel="atoms moved to F = 2 (percent)")
    bx.set_xticks([10, 30, 100], ["10", "30", "100"])
    bx.xaxis.set_minor_formatter(style.plt.NullFormatter())
    bx.legend(loc="upper left", frameon=False, fontsize=style.TEXT_MIN_PT, labelspacing=0.3)
    for name, color, m, ls, said in (("D2 clock, EOM", BLUE, "o", "-", "clock pair"), ("D2 stretched, EOM", VERM, "s", style.DASHED, "stretched pair")):
        r = [r for r in d["turned"]["rows"] if r["name"] == name]
        x, y, e = (np.array([v[k] for v in r]) for k in ("angle_deg", "n_window", "sem_window"))
        c = np.polyfit(np.tan(np.radians(x)) ** 2, y, 1, w=1 / e)       # the displacement grows with tan(angle), and what it adds to <n> with its square
        fine = np.linspace(0, 62, 100)
        cx.plot(fine, np.polyval(c, np.tan(np.radians(fine)) ** 2), color=color, ls=ls, lw=style.DATA_PT)
        cx.errorbar(x, y, yerr=e, color=color, marker=m, ms=4, ls="none", elinewidth=0.8, label=said)
    cx.set(xlim=(-3, 64), ylim=(0, 0.031), xlabel="angle of the polarizations (degrees)", ylabel="⟨n⟩ after EIT cooling")
    cx.set_xticks([0, 30, 45, 60])
    cx.legend(loc="upper left", frameon=False, fontsize=style.TICK_PT)
    for a, letter in ((ax, "a"), (bx, "b"), (cx, "c")):
        style.panel(a, letter, x=0.0, y=1.02)
    figures.save(fig, IMAGES, "fig5_microwave", path("microwave", "turned"))


def scan(q, **about):
    """the rows of the stage arm with pure modulation, the long axis on the polarization of the other beam, the first sample of orbits and n = 1, unless about says otherwise"""
    want = dict(turned=0.0, level=1, carrier_kHz=0.0, later=0, **{k: v for k, v in about.items() if k not in ("turned", "level", "carrier_kHz", "later")})
    want.update({k: v for k, v in about.items() if k in ("turned", "level", "carrier_kHz", "later")})
    return [r for r in q["rows"] if all(v is None or r[k] == v for k, v in want.items())]


def modulator_figure(d):
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, 6.2 * style.CM))
    style.setup()
    ax, bx, cx = (fig.add_axes([x, 0.185, w, 0.70]) for x, w in ((0.062, 0.265), (0.395, 0.250), (0.735, 0.250)))
    q = d["modulator"]
    names = ["−3", "−2", "−1", "0", "+1", "+2", "+3"]
    for beta, side, color, look, said in ((run.ARM["index"], -1, GREEN, None, "lattice beam, index %.2f"), (run.INDICES[0], 1, BLUE, "////", "second beam, index %.2f")):
        ax.bar(np.arange(7) + 0.2 * side, [100 * jv(abs(n), beta) ** 2 for n in range(-3, 4)], width=0.36, color=color, hatch=look, edgecolor="white", lw=0.4, label=said % beta)
    ax.set_xticks(range(7), names)
    ax.tick_params(axis="x", length=0)
    ax.set(ylim=(0, 125), xlabel="line of the modulated beam, 0 the carrier", ylabel="share of the power (percent)")
    ax.set_yticks([0, 25, 50, 75, 100])
    ax.legend(loc="upper left", frameon=False, fontsize=style.TICK_PT)
    for side, color, marker, ls, said in ((1, GREEN, "o", "-", "red side, n = 1"), (-1, VERM, "s", style.DASHED, "blue side, n = 0")):
        x, y = np.array(sorted((r["ratio"], 100 * r["share"]) for r in scan(d["arm"], index=run.ARM["index"], side=side))).T
        shares(bx, x, y, color, marker, ls, said, hollow=side < 0, part=0.3)
    level = 100 * q["second"]["%g" % run.INDICES[0]]
    bx.axhline(level, color=BLUE, ls=style.DOTTED, lw=style.DATA_PT)
    bx.text(0.0, level + 0.8, "second beam", ha="left", va="bottom", color=BLUE, fontsize=style.TICK_PT)
    bx.legend(loc="upper left", frameon=False, fontsize=style.TICK_PT)
    bx.set(xlim=(-0.02, 0.52), ylim=(-1.5, 56), xlabel="ratio of the axes of the ellipse", ylabel="atoms moved (percent)")
    bx.set_xticks([0, 0.1, 0.2, 0.3, 0.4, 0.5], ["0", "0.1", "0.2", "0.3", "0.4", "0.5"])
    bx.set_yticks(range(0, 51, 10))
    q = d["moving"]
    x, y = np.array(q["apart_MHz"]), np.array(q["n"])
    cx.plot(x, y, color=VERM, lw=style.DATA_PT, gid=curves.AS_COMPUTED)          # the sharp maxima belong to the transitions of the axial motion
    k = int(np.argmin(abs(x - 110.0)))
    cx.plot(x[k], y[k], ls="none", marker="o", ms=4, color=VERM)
    cx.annotate("second beam,\n110 MHz", (x[k], y[k]), xytext=(60, 3e-3), ha="center", va="bottom", fontsize=style.TICK_PT, arrowprops=dict(arrowstyle="-", color=style.MUTED, lw=0.6, shrinkB=3))
    cx.set(xscale="log", yscale="log", xlim=(0.19, 7000), ylim=(1e-10, 60), xlabel="difference of the frequencies (MHz)", ylabel="⟨n⟩ after 10 ms, from n = 0")
    cx.set_xticks([1, 10, 100, 1000], ["1", "10", "100", "1000"])
    cx.xaxis.set_minor_formatter(style.plt.NullFormatter())
    for a, letter in ((ax, "a"), (bx, "b"), (cx, "c")):
        style.panel(a, letter, x=0.0, y=1.02)
    figures.save(fig, IMAGES, "fig6_modulator", path("modulator", "arm", "moving"))


# the numbers of the pages ---------------------------------------------------------------------------------------------------------------------------------------------
def page_values(d):
    v = {}
    if "theory" in d:
        q = d["theory"]
        at = lambda P, key="rabi_kHz": q[key][list(q["powers_mW"]).index(P)]
        v.update(kappa="%.3f" % q["kappa"], rabi_10="%.0f" % at(10.0), rabi_100="%.0f" % at(100.0), side="%.2f" % q["light"]["sideband"][-1], apart="%.1f" % L.displacement_nm(45.0), mw_side="%.0f" % (100 * q["microwave"]["sideband"][-1]), whole="%.0f" % (10 / 0.3386),
                 whole_100="%.0f" % (10 * round(10 / 0.3386)))
    if "sweeps" in d:
        s = {(r["power_mW"], r["length_us"], r["level"]): 100 * r["share"] for r in d["sweeps"]["rows"]}
        v.update(one="%.0f" % s[10.0, 2000.0, 1], none="0.01" if s[10.0, 2000.0, 0] < 0.01 else "%.2f" % s[10.0, 2000.0, 0], two_="%.0f" % s[10.0, 2000.0, 2], one_short="%.0f" % s[10.0, 1000.0, 1], one_100="%.0f" % s[100.0, 2000.0, 1])
    if "errors" in d:
        e = {(r["start"], r["shape"], r["off_kHz"]): r["share"] for r in d["errors"]["rows"]}
        f = lambda x: e["default", "constant", x]
        v.update(ratio_40="%.0f" % (100 * max(abs(f(x) / f(-x) - 1) for x in (20.0, 40.0))), blackman="%.0f" % (100 * e["default", "blackman", 0.0]), cold_start="%.0f" % (100 * e["colder", "constant", 0.0]), hot_start="%.0f" % (100 * e["hotter", "constant", 0.0]))
    if "elliptical" in d:
        c, ratio, _ = two_sides(d["elliptical"])
        at = lambda x: ratio[int(np.argmin(abs(c - x)))]
        off = lambda key, x: max((abs(r - 1), e) for u, r, e in zip(*two_sides(d["elliptical"], key)) if abs(abs(u) - x) < 1e-6)          # the larger change of the two senses, and its standard error
        q = run.across_fiber(circular(6.0))
        v.update(vec_axis="%.0f" % run.moved_kHz(1.0), ell_15="%.0f" % (100 * off("share", 0.34)[0]), ell_15_error="%.0f" % (100 * off("share", 0.34)[1]), ell_wide_10="%.0f" % (100 * off("wider", 0.57)[0]), ell_wide_6="%.0f" % (100 * off("wider", 0.8)[0]),
                 ell_wide_6_error="%.0f" % (100 * off("wider", 0.8)[1]), ell_10="%.1f" % max(at(0.57), at(-0.57)), vec_along="%.0f" % run.moved_kHz(circular(6.0)), vec_across="%.0f" % q["whole_kHz"],
                 across_whole="%.1f" % q["whole_kHz"], across_formula="%.1f" % q["formula_kHz"])
    if "felt" in d:
        q = {(r["name"], r["circular"]): r["n"] for r in d["felt"]["rows"]}
        for name, tag in (("D2 clock, EOM", "clock"), ("D2 stretched, EOM", "stretched")):
            v["felt_" + tag] = "%.0f" % (100 * (max(q[name, c] for c in (-0.1, 0.1) if q[name, c]) / q[name, 0.0] - 1))
    if "alone" in d and "limits" in d:
        q, base = d["alone"], 1
        pump = {r["extinction_dB"]: r for r in q["pump"]}
        v.update(alone_mW="%g" % q["powers_mW"][base], alone_one="%.0f" % (100 * q["share"][base]), alone_up="%.0f" % (100 * pump[None]["moved"]), alone_wrong_20="%.1f" % (100 * pump[20.0]["kept"]),
                 alone_over_20="%.0f" % (pump[20.0]["kept"] / (d["limits"]["P1"] * q["share"][base] * pump[20.0]["moved"])))
    if "cooling" in d:
        q = d["cooling"]
        r = {(r["power_mW"], r["extinction_dB"]): r for r in q["rows"]}
        ten, last = q["times_us"].index(1e4), len(q["times_us"]) - 1
        for P in (200, 100, 50):
            for dB, tag in ((None, "pure"), (20.0, "20"), (10.0, "10")):
                v.update({"c%d_%s_ten" % (P, tag): two(r[P, dB]["n_t"][ten]), "c%d_%s_end" % (P, tag): two(r[P, dB]["n_t"][last])})
        v.update(tau="%.0f" % r[100.0, 20.0]["time_ms"])
        v["eit_20"] = two(next(x for x in O.load(run.folder(14), "equal.json")["rows"] if (x["name"], x["extinction_dB"]) == ("D2 clock, EOM", 20.0))["n_window"])
    if "heated" in d:
        q = d["heated"]
        rise = {r["power_mW"]: [b - a for a, b in zip(r["still"], r["heated"])] for r in q["rows"]}
        v.update(heating="%g" % q["quanta_per_s"], rise_100=two(rise[100.0][1]), rise_20=two(rise[20.0][1]), rise_eit=two(rise[None][0]))
    if "microwave" in d:
        s = {(r["rabi_kHz"], r["length_us"], r["level"]): 100 * r["share"] for r in d["microwave"]["rows"]}
        v.update(mw_one="%.0f" % s[33.0, 1000.0, 1], mw_20="%.0f" % s[20.0, 2000.0, 1])
    if "turned" in d:
        r = {(r["name"], r["angle_deg"]): r for r in d["turned"]["rows"]}
        for name, tag in (("D2 clock, EOM", "clock"), ("D2 stretched, EOM", "stretched")):
            v.update({"t_%s_%g" % (tag, a): two(r[name, a]["n_window"]) for a in run.ANGLES})
    if "theory" in d:
        from core import product_states as PS
        v.update(kappa_five="%.5f" % d["theory"]["kappa"], kappa_closed="%.5f" % abs(PS.twist()), counted="%d" % run.COUNTED)
    if "route" in d:
        for r in d["route"]["rows"]:
            tag = r.get("arm") or "%g" % r["power_mW"]
            v.update({"route_" + tag: "%.1f" % (100 * r["share"]), "known_" + tag: "%.1f" % (100 * r["program"])})
    if "modulator" in d:
        q = d["modulator"]
        a, b = (q["lines"]["%g" % k] for k in run.INDICES)
        v.update(m_first="%.0f" % (100 * a[1]), m_carrier="%.0f" % (100 * a[0]), m_first_empty="%.0f" % (100 * b[1]), m_total="%g" % q["modulated_mW"], m_second="%.0f" % (100 * q["second"]["%g" % run.INDICES[0]]),
                 m_second_empty="%.0f" % (100 * q["second"]["%g" % run.INDICES[1]]), m_line="%.0f" % (q["modulated_mW"] * b[1]))
    if "arm" in d:
        q, a, b = d["arm"], run.ARM["ratio"], run.ARM["index"]
        red, blue = (np.array([r["share"] for r in scan(q, ratio=a, index=b, side=s, later=None)]) for s in (1, -1))
        both = lambda **about: [scan(q, ratio=a, index=b, side=s, **about)[0]["share"] for s in (1, -1)]
        same = both()
        change = lambda v: max(abs(x / y - 1) for x, y in zip(v, same))
        v.update(arm_one="%.0f" % (100 * red.mean()), arm_blue="%.0f" % (100 * blue.mean()), arm_ratio="%.2f" % (red / blue).mean(), arm_ratio_error="%.2f" % ((red / blue).std(ddof=1) / np.sqrt(len(red))), arm_ratio_axes="%g" % a, arm_plate="%.0f" % np.degrees(np.arctan(a)), arm_power="%.0f" % (100 * a ** 2), arm_less="%.0f" % (100 * (1 - q["depth"])), arm_index="%.2f" % b,
                 arm_circular="%.2f" % q["circular"], arm_shift="%.0f" % run.moved_kHz(q["circular"]), arm_line="%.0f" % (4 * q["line_mW"]), arm_ms="%.1f" % (1e-3 * q["length_us"]), arm_side="%.1f" % q["strengths"]["ellipse"]["sideband"],
                 arm_turned_10="%.1f" % q["strengths"]["turned"]["10"]["carrier"], arm_turned_5="%.1f" % q["strengths"]["turned"]["5"]["carrier"], arm_linear="%.0f" % q["strengths"]["linear"]["carrier"], arm_imperfect="%.0f" % np.ceil(100 * change(both(carrier_kHz=run.IMPERFECT_KHZ))),
                 arm_false="%g" % (100 * 10 ** np.ceil(np.log10(max(r["share"] for r in scan(q, ratio=a, index=b, side=1, level=0, turned=None, carrier_kHz=None) if r["turned"] <= 10)))))
    if "searched" in d:
        rows = {(r["name"], np.sign(r["circular"]), r["extinction_dB"]): r["n"] for r in d["searched"]["rows"]}
        clock, stretched = run.TURNED
        v.update(ell_clock="%.0f" % (100 * max(abs(n / rows[name, 0, dB] - 1) for (name, s, dB), n in rows.items() if name == clock)), ell_minus=two(min(rows[stretched, s, 20.0] for s in (1, -1))), ell_plus=two(max(rows[stretched, s, 20.0] for s in (1, -1))), ell_zero=two(rows[stretched, 0, 20.0]))
        held = sorted(r["held"] for r in d["searched"]["rows"] if r["name"] == stretched and r["circular"] and r["extinction_dB"] == 20.0)          # with the settings of linear light
        v.update(ell_held_low=two(held[0]), ell_held_high=two(held[1]))
    if "moving" in d:
        q = d["moving"]
        x, y = np.array(q["apart_MHz"]), np.array(q["n"])
        plain = lambda n: ("%.*f" % (int(np.ceil(-np.log10(n))), n))   # one digit, without an exponent
        v.update(beat_110=plain(y[int(np.argmin(abs(x - 110.0)))]), beat_formula=plain(run.driven(110.0)), beat_top="%.0f" % y.max(), beat_2="%.1g" % np.exp(np.interp(np.log(2.0), np.log(x), np.log(y))))
    if "limits" in d:
        q = d["limits"]
        i = int(np.argmin(abs(np.array(q["atoms"]) - 1e5)))
        v.update(P1=two(q["P1"]), limit_light="%.0f" % (100 * q["rows"]["lattice light, 10 mW"][i]), limit_mw="%.0f" % (100 * q["rows"]["microwave, 33 kHz"][i]), limit_train="%.0f" % (100 * q["rows"]["train at 780 nm"][int(np.argmin(abs(np.array(q["train_atoms"]) - 1e5)))]))
    if os.path.exists(os.path.join(RESULTS, "experiment.json")):
        v.update(pages.experiment_content(os.path.dirname(os.path.dirname(HERE))))
    return v


def page_content():
    values = page_values(load())
    contents = lambda page: pages.contents_block(os.path.join(HERE, page))
    return pages.restrict(HERE, {"README.md": (dict(nav=pages.nav_block(HERE, "README.md")), values), "APPENDIX.md": (dict(nav=pages.nav_block(HERE, "APPENDIX.md"), contents=contents("APPENDIX.md")), values),
                                 "VALIDATION.md": (dict(nav=pages.nav_block(HERE, "VALIDATION.md"), contents=contents("VALIDATION.md")), values)})


FIGURES = {"pairs": (pairs_figure, ("theory",)), "sweeps": (sweeps_figure, ("sweeps", "errors", "elliptical")), "reading": (reading_figure, ("spectrum", "limits")), "cooling": (cooling_figure, ("cooling", "heated")), "microwave": (microwave_figure, ("microwave", "turned")),
           "modulator": (modulator_figure, ("modulator", "arm", "moving"))}

if __name__ == "__main__":
    d = load()
    for name, (make, needs) in FIGURES.items():
        if (not sys.argv[1:] or name in sys.argv[1:]) and all(k in d for k in needs):
            make(d)
    if not sys.argv[1:]:
        pages.sync_all(HERE, page_content())
