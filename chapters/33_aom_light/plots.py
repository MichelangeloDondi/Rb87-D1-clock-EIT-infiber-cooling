"""The figures of chapter 33 and the generated parts of its pages, all from the files in results/ that run.py writes:

    python plots.py

Fig. 33.1 (images/fig1_arms.png): the laser, its two arms near the hyperfine lines of the D2 line and the tones that a modulator each makes from them, for both isotopes.
Fig. 33.2 (images/fig2_layout.png): the path of the light from the laser to the two ends of the fiber.
Fig. 33.3 (images/fig3_power.png): the efficiency of published modulators against the shift that the arms need, and the power of every tone in the fiber against the power at hand.
Fig. 33.4 (images/fig4_leftover.png): the estimate of <n> when an electro-optic modulator makes the light on the lower ground level, against its drive, and with a tone that runs back along the fiber.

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
from matplotlib.patches import Ellipse, FancyBboxPatch, Rectangle  # noqa: E402
from core import aom, figures, optimize as O, pages, style         # noqa: E402

CHAPTER, ROOT = 33, os.path.dirname(HERE)
IMAGES, RESULTS = os.path.join(HERE, "images"), os.path.join(HERE, "results")
LASER_W, SYNTHESIZER_dBc, POOR_dBc = 20e-3, -130.0, -110.0          # the laser at 780 nm, and the noise of a good and of a poor synthesizer a few hundred kilohertz from its carrier (dBc/Hz)
FILES = ("lines", "plan", "leftover", "mirrored")
INK = {"85": style.OKABE_ITO["vermilion"], "87": style.MUTED}
NAME = {"85": "⁸⁵Rb", "87": "⁸⁷Rb"}
GROUND = {"85": (3, 2), "87": (2, 1)}                              # the upper ground level first, whose lines have the lower frequency
SHOWN = {"85": "D2 stretched", "87": "D2 clock 2"}                 # the pair whose plan stands in the figures
SPAN_MHZ = 600.0                                                   # of each panel of Fig. 33.1
SAID = {"control": "control", "probe": "probe", "dark-state pump": "pump", "F = 2 repumper": "repumper"}


def load(*names):
    return {n: O.load(RESULTS, n + ".json") for n in names if os.path.exists(os.path.join(RESULTS, n + ".json"))}


def path(*names):
    return [os.path.join(RESULTS, n + ".json") for n in names]


def levels(d, isotope, F, line="D2"):
    return [q["MHz"] for q in d["lines"][isotope][line]["lines"] if q["F"] == F and len(q["excited"]) == 1]


def shift(d, isotope, line="D2"):
    """half the distance between the lines of the two ground levels"""
    a, b = ({tuple(q["excited"]): q["MHz"] for q in d["lines"][isotope][line]["lines"] if q["F"] == F} for F in GROUND[isotope])
    common = next(e for e in a if e in b and len(e) == 1)
    return 0.5 * (b[common] - a[common])


def at_hand_W(isotope):
    """the power that a tone of the plan of the isotope can have in the fiber"""
    return aom.at_hand_W(LASER_W, isotope)


def shown(d, isotope):
    """the plan of the figures: that of the pair SHOWN, or the first one that is computed"""
    q = d.get("plan", {}).get(isotope, {})
    return q.get(SHOWN[isotope]) or next(iter(q.values()), None)


def arms_figure(d):
    """for each isotope a panel near the lines of each ground level, with the arm and its two tones, and between the panels the laser with the shifts to both arms"""
    style.setup()
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, 9.6 * style.CM))
    over = fig.add_axes([0, 0, 1, 1])
    over.set_axis_off()
    over.set_gid("decoration")
    over.set(xlim=(0, 1), ylim=(0, 1))
    left, width, height = (0.075, 0.685), 0.30, 0.285
    for row, iso in enumerate(("85", "87")):
        q, y0, axes = shown(d, iso), 0.60 - 0.475 * row, []
        line = next(k for k, v in d["plan"][iso].items() if v is q).split()[0]
        found = {(r["F"], tuple(r["excited"])): r["MHz"] for r in d["lines"][iso][line]["lines"]}
        for k, F in enumerate(GROUND[iso]):
            ax, arm = fig.add_axes([left[k], y0, width, height]), q[("lower", "upper")[k]]
            axes.append(ax)
            rows = {e[0]: f for (g, e), f in found.items() if g == F and len(e) == 1}
            zero = rows[max(rows)]                                   # the line to the highest excited level
            for e, f in rows.items():
                ax.vlines(f - zero, 0.80, 0.98, color=INK[iso], lw=1.2)
                ax.text(f - zero, 1.03, "%d" % e, ha="center", va="bottom", fontsize=style.TICK_PT, color=INK[iso])
            if q["lock"] and q["lock"][0] == F:
                ax.plot([arm - zero] * 2, [0.36, 0.80], color=style.MUTED, lw=0.8, ls=style.DOTTED, zorder=1)
                ax.text(arm - zero, 0.60, " lock", ha="left", va="center", fontsize=style.TEXT_MIN_PT, color=style.MUTED)
            ax.plot([arm - zero], [0.30], marker="D", ms=5.0, color=style.INK, ls="none", zorder=5)
            pair = [q["tones"][n] for n in (("control", "F = 2 repumper") if k == 0 else ("probe", "dark-state pump"))]
            alike = pair[0]["order"] == pair[1]["order"]           # both tones on one side of the arm: the label of the farther one stands beside its line
            for name in ("control", "F = 2 repumper") if k == 0 else ("probe", "dark-state pump"):
                f = q["tones"][name]
                ax.add_patch(style.Arrow((arm - zero, 0.30), (f["MHz"] - zero, 0.30), color=style.COLOR[name], lw=1.2))
                ax.vlines(f["MHz"] - zero, 0.30, 0.72, color=style.COLOR[name], lw=1.4)
                x, y = (f["MHz"] - zero + 12 * f["order"], 0.70) if alike and f["drive"] == max(p["drive"] for p in pair) else (arm - zero + 12 * f["order"], 0.22)
                ax.text(x, y, "%s\n%s%.0f MHz" % (SAID[name], "+" if f["order"] > 0 else "−", f["drive"]), ha="left" if f["order"] > 0 else "right", va="top", fontsize=style.TEXT_MIN_PT, linespacing=1.05)
            inside = [f - zero for f in rows.values()] + [q["tones"][n]["MHz"] - zero for n in (("control", "F = 2 repumper") if k == 0 else ("probe", "dark-state pump"))]
            center = 0.5 * (min(inside) + max(inside))
            ax.set(xlim=(center - SPAN_MHZ / 2, center + SPAN_MHZ / 2), ylim=(0, 1.0), yticks=[], xlabel="frequency from F = %d → F′ = %d (MHz)" % (F, max(rows)))
            ax.text(0.10, 1.20, "%s, lines from F = %d" % (NAME[iso], F), transform=ax.transAxes, ha="left", va="bottom", fontsize=style.LABEL_PT, color=INK[iso])
            style.panel(ax, "abcd"[2 * row + k], x=0.0, y=1.20)
            ax.spines["left"].set_visible(False)
        y = y0 + 0.30 * height
        middle = 0.53
        over.plot([middle], [y], marker="D", ms=6.5, color=style.INK, ls="none", zorder=5)
        over.text(middle, y - 0.035, "laser", ha="center", va="top", fontsize=style.TICK_PT)
        for k, s in enumerate((-1, 1)):
            x1 = left[0] + width + 0.012 if s < 0 else left[1] - 0.012
            over.add_patch(style.Arrow((middle + 0.012 * s, y), (x1, y), color=style.INK, lw=1.2))
            over.text(0.5 * (middle + x1), y + 0.02, "%s%s%.2f GHz" % ("−" if s < 0 else "+", "" if q["passes"] == 1 else "%d × " % q["passes"], 1e-3 * q["drive"]), ha="center", va="bottom", fontsize=style.TICK_PT, linespacing=1.05)
    figures.save(fig, IMAGES, "fig1_arms", path("lines", "plan"))


def power_figure(d):
    """(a) the shift and the total efficiency of published modulators, with the shifts that the arms need, and (b) the power that every tone needs in the fiber against that at hand"""
    fig, (ax, bx) = style.figure("two", 6.4, ncols=2, gridspec_kw=dict(width_ratios=(1, 1.15)))
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.17, top=0.91, wspace=0.44)
    for name, (drive, passes, eta, ref) in aom.PUBLISHED.items():
        x = 1e-3 * drive * passes
        ax.plot([x], [100 * eta], marker="s" if drive > 1000 else "o", ms=5.5, color=style.OKABE_ITO["blue"] if drive > 1000 else style.INK, ls="none")
        at, ha, va = {"two passes": ((2.58, 3.8), "center", "top"), "four passes": ((1.74, 30.0), "left", "center"), "eight passes": ((2.50, 15.0), "center", "top"), "twelve passes": ((4.42, 8.4), "center", "top")}[name]
        ax.text(*at, "%d × %s [%d]" % (passes, "%.1f GHz" % (1e-3 * drive) if drive > 1000 else "%.0f MHz" % drive, ref), ha=ha, va=va, fontsize=style.TEXT_MIN_PT)
    for iso in ("85", "87"):
        x = 1e-3 * shift(d, iso)
        ax.axvline(x, color=INK[iso], lw=1.2, ls=style.DASHED if iso == "85" else "-", zorder=0)
        ax.text(x + 0.06, 1.15, "%s,\narm" % NAME[iso], ha="left", va="bottom", fontsize=style.TEXT_MIN_PT, color=INK[iso], linespacing=1.05)
    ax.set(yscale="log", ylim=(1, 100), xlim=(0, 5.4), xlabel="shift (GHz)", ylabel="light in the shifted beam (%)")
    ax.set_yticks((1, 10, 100), ["1", "10", "100"])
    y, ticks = 0, []
    for iso in ("85", "87"):
        if iso not in d.get("plan", {}):
            continue
        have = 1e9 * at_hand_W(iso)
        first = y
        for case, q in d["plan"][iso].items():
            if not case.startswith("D2"):
                continue
            for name, r in q["tones"].items():
                bx.plot([r["power_nW"]], [y], marker={"control": "o", "probe": "s", "dark-state pump": "^", "F = 2 repumper": "D"}[name], color=style.COLOR[name], ms=4.6, ls="none", zorder=3)
            ticks.append((y, "%s, %s pair" % (NAME[iso], "stretched" if "stretched" in case else "clock" if iso == "87" else "end")))
            y += 1
        if y > first:
            bx.plot([have, have], [first - 0.4, y - 0.6], color=INK[iso], lw=2.0)
    for v, text in ticks:
        bx.text(-0.02, v, text, transform=bx.get_yaxis_transform(), ha="right", va="center", fontsize=style.TICK_PT)
    bx.set(xscale="log", xlim=(3e-3, 3e6), ylim=(max(y, 1) - 0.5, -0.5), yticks=[], xlabel="power in the fiber (nW)")
    bx.spines["left"].set_visible(False)
    names = {"control": "control", "probe": "probe", "dark-state pump": "pump", "F = 2 repumper": "repumper"}
    bx.legend([style.plt.Line2D([], [], color=style.COLOR[n], marker=m, ms=4.6, ls="none") for n, m in (("control", "o"), ("probe", "s"), ("dark-state pump", "^"), ("F = 2 repumper", "D"))] + [style.plt.Line2D([], [], color=style.INK, lw=2.0)],
              list(names.values()) + ["at hand"], loc="upper center", bbox_to_anchor=(0.42, 1.13), ncol=5, frameon=False, fontsize=style.TEXT_MIN_PT, handletextpad=0.3, columnspacing=0.9)
    for a, letter in ((ax, "a"), (bx, "b")):
        style.panel(a, letter, x=-0.10 if letter == "a" else -0.36, y=1.04)
    figures.save(fig, IMAGES, "fig3_power", path("lines", "plan"))


def layout_figure(d):
    """in centimeters, the light from the laser through the modulators to both ends of the fiber"""
    style.setup()
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, 6.7 * style.CM))
    ax = fig.add_axes([0.0, 0.0, 1.0, 1.0])
    ax.set_gid("decoration")
    ax.set_axis_off()
    ax.set(xlim=(0, 17.8), ylim=(1.05, 7.75))
    small = dict(fontsize=style.TEXT_MIN_PT)

    def box(x, y, w, h, label, fc="white"):
        ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.02", fc=fc, ec=style.INK, lw=0.7, zorder=5))
        ax.text(x, y, label, ha="center", va="center", linespacing=1.15, zorder=6, **small)

    def beam(points, color, ls="-", at=None, lw=1.1):
        xs, ys = zip(*points)
        ax.plot(xs, ys, color=color, lw=lw, ls=ls, solid_capstyle="butt", solid_joinstyle="miter", zorder=3)
        if at is not None:
            (x0, y0), (x1, y1) = points[at], points[at + 1]
            m = ">" if x1 > x0 else "<" if x1 < x0 else "^" if y1 > y0 else "v"
            ax.plot([0.5 * (x0 + x1)], [0.5 * (y0 + y1)], marker=m, color=color, ms=3.6, ls="none", zorder=4)
    light, grey, plans = "#8C1C13", "#E8E8E8", {iso: shown(d, iso) for iso in ("85", "87")}
    box(0.95, 4.4, 1.4, 0.95, "laser\n780 nm\n20 mW")
    box(2.45, 4.4, 1.0, 0.75, "beam\nsplitter")
    beam([(1.65, 4.4), (1.95, 4.4)], light)
    said = "\n".join("%s\n%s%.2f GHz" % (NAME[iso], "" if q["passes"] == 1 else "%d × " % q["passes"], 1e-3 * q["drive"]) for iso, q in plans.items() if q)
    box(4.35, 4.4, 1.55, 5.1, "AOM 1\n\n" + said, fc=grey)
    for s in (1, -1):
        y = 4.4 + 2.0 * s
        beam([(2.45, 4.4 + 0.38 * s), (2.45, y), (3.57, y)], light, at=1)
        beam([(5.13, y), (6.55, y)], light)
        ax.text(5.2, y + 0.10 * s, "order %s1" % ("+" if s == 1 else "−"), ha="left", va="bottom" if s == 1 else "top", **small)
    names = {"probe": "AOM 2\nprobe", "dark-state pump": "AOM 3\npump", "F = 2 repumper": "AOM 4\nrepumper", "control": "AOM 5\ncontrol"}
    for s, tones in ((1, ("probe", "dark-state pump")), (-1, ("F = 2 repumper", "control"))):
        y = 4.4 + 2.0 * s
        for k, tone in enumerate(tones):
            yt = y + (0.62 if k == 0 else -0.62)
            beam([(6.55, y), (6.55, yt), (6.95, yt)], light)
            box(7.85, yt, 1.75, 0.72, names[tone], fc=grey)
    box(6.62, 4.4, 2.0, 0.72, "vapor cell,\nlock of one arm")
    beam([(5.75, 2.4), (5.75, 4.03)], light, ls=style.DOTTED, at=0)
    box(10.35, 5.78, 1.2, 0.72, "coupler\n2 × 2")
    box(10.35, 3.02, 1.2, 0.72, "coupler\n2 × 2")
    c = style.COLOR
    beam([(8.74, 7.02), (10.35, 7.02), (10.35, 6.16)], c["probe"], at=0)
    beam([(8.74, 3.02), (9.42, 3.02), (9.42, 5.78), (9.74, 5.78)], c["F = 2 repumper"], at=1)
    beam([(8.74, 5.78), (9.12, 5.78), (9.12, 3.2), (9.74, 3.2)], c["dark-state pump"], at=1)
    beam([(8.74, 1.78), (10.35, 1.78), (10.35, 2.64)], c["control"], at=0)
    y0, x0, x1 = 4.4, 12.1, 16.0                                     # the fiber with its core and the lattice
    ax.add_patch(Rectangle((x0, y0 - 0.75), x1 - x0, 1.5, fc=style.LIGHT, ec="none", zorder=1))
    ax.add_patch(Rectangle((x0, y0 - 0.42), x1 - x0, 0.84, fc="white", ec="none", zorder=1))
    for v in np.arange(x0 + 0.12, x1 - 0.05, 0.2):
        ax.add_patch(Ellipse((v, y0), 0.09, 0.66, fc=c["lattice light"], alpha=0.22, ec="none", zorder=2))
    ax.text(0.5 * (x0 + x1), y0 - 1.0, "hollow-core fiber", ha="center", va="center", **small)
    for h, tone in ((0.10, "control"), (0.24, "dark-state pump")):
        beam([(10.95, 2.92 + h), (11.6, 2.92 + h), (11.6, y0 - 0.26 + h), (x1, y0 - 0.26 + h)], c[tone], at=2)
    for h, tone in ((0.10, "probe"), (0.24, "F = 2 repumper")):
        beam([(10.95, 5.68 + h), (16.7 + 0.8 * h, 5.68 + h), (16.7 + 0.8 * h, y0 - 0.04 + h), (x0, y0 - 0.04 + h)], c[tone], ls=style.DASHED, at=2)
    figures.save(fig, IMAGES, "fig2_layout", path("lines", "plan"))


def leftover_figure(d):
    """the estimate of <n> over that of the tones alone, (a) with the light of the laser itself in the arm of an electro-optic modulator, against the drive of the modulator, and (b) with a part of one tone that
    runs back along the fiber, against its share"""
    q = d["leftover"]
    cases = [(iso, case, v) for iso in ("85", "87") if iso in q for case, v in q[iso]["cases"].items()]
    fig, (ax, bx) = style.figure("two", 6.2, ncols=2, gridspec_kw=dict(width_ratios=(1.2, 1)))
    fig.subplots_adjust(left=0.075, right=0.985, bottom=0.165, top=0.85, wspace=0.25)
    colors = {"D2 clock 2": style.OKABE_ITO["blue"], "D2 clock 1": style.OKABE_ITO["sky_blue"], "D2 stretched": style.OKABE_ITO["vermilion"]}
    for iso, case, v in cases:
        if iso != "87":
            continue
        for dB, n in v["n"].items():
            ax.plot(q[iso]["offsets_MHz"], np.array(n) / v["alone"], color=colors[case], ls="-" if dB == "0" else style.DASHED, lw=1.4 if dB == "0" else 1.1, label="%s pair, %s" % ("stretched" if "stretched" in case else "clock", "equal power" if dB == "0" else "a tenth"))
    ax.axhline(1.0, color=style.LIGHT, lw=0.8, zorder=0)
    ax.set(yscale="log", xlim=(-300, 300), ylim=(0.9, 200), xlabel="drive above the ground splitting (MHz)", ylabel="⟨n⟩ relative to a pure sideband")
    ax.set_yticks((1, 10, 100), ["1", "10", "100"])
    ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=2, frameon=False, fontsize=style.TEXT_MIN_PT, handlelength=1.9, columnspacing=1.0)
    m = d["mirrored"]["87"]
    for case, v in m["cases"].items():
        for tone, ls, marker in (("control", "-", "o"), ("F = 2 repumper", style.DASHED, "D"), ("probe", style.DOTTED, "s")):
            bx.plot(100 * np.array(m["shares"]), np.array(v["n"][tone]) / v["alone"], color=colors[case], ls=ls, marker=marker, ms=3.6, lw=1.3)
    for tone, ls, marker in (("control", "-", "o"), ("F = 2 repumper", style.DASHED, "D"), ("probe", style.DOTTED, "s")):
        bx.plot([], [], color=style.MUTED, ls=ls, marker=marker, ms=3.6, lw=1.3, label=SAID[tone])          # the colors are those of (a)
    bx.axhline(1.0, color=style.LIGHT, lw=0.8, zorder=0)
    bx.set(xscale="log", yscale="log", ylim=(0.9, 8), xlabel="power that runs back (percent)", ylabel="⟨n⟩ relative to no light back")
    bx.set_xticks((0.01, 0.1, 1), ["0.01", "0.1", "1"])
    bx.set_yticks((1, 2, 5), ["1", "2", "5"])
    bx.yaxis.set_minor_formatter(style.plt.NullFormatter())
    bx.legend(loc="lower center", bbox_to_anchor=(0.52, 1.0), ncol=3, frameon=False, fontsize=style.TEXT_MIN_PT, handlelength=2.2, columnspacing=1.0)
    for a, letter in ((ax, "a"), (bx, "b")):
        style.panel(a, letter, x=-0.03, y=1.12)
    figures.save(fig, IMAGES, "fig4_leftover", path("leftover", "mirrored"))


# the numbers of the pages -------------------------------------------------------------------------------------------------------------------------
def page_values(d):
    v = {"half_87": "%.1f" % shift(d, "87"), "half_85_GHz": "%.1f" % (1e-3 * shift(d, "85")), "half_87_GHz": "%.1f" % (1e-3 * shift(d, "87")), "half_85_twice": "%.2f" % (2e-3 * shift(d, "85")), "half_87_twice": "%.2f" % (2e-3 * shift(d, "87")),
         "laser_mW": "%.0f" % (1e3 * LASER_W)}
    clouds = O.load(os.path.join(ROOT, "32_free_tones", "results"), "clouds.json")
    clock = next(rows[0] for case, rows in clouds["87"].items() if case.startswith("D2 clock"))
    v.update(n_clock=pages.plain(clock["n_window"]), photons="%.0f" % clock["photons"])
    v.update({"n_stretched_" + iso: pages.plain(q["D2 stretched"][0]["n_window"]) for iso, q in clouds.items() if "D2 stretched" in q})
    cooling = {iso: max(levels(d, iso, GROUND[iso][0])) for iso in ("85", "87")}                                    # F -> F' = F + 1
    repump = {iso: max(levels(d, iso, GROUND[iso][1])) for iso in ("85", "87")}
    v.update(mot_cooling="%.1f" % (1e-3 * (cooling["85"] - cooling["87"])), mot_repump="%.1f" % (1e-3 * (repump["87"] - repump["85"])))
    v.update({"left_" + iso: "%.0f" % (100 * aom.left(aom.PASSES[iso])) for iso in ("85", "87")})
    v.update({"have_" + iso: "%.0f" % float("%.2g" % (1e6 * at_hand_W(iso))) for iso in ("85", "87")})
    on = {iso: {case: q for case, q in d.get("plan", {}).get(iso, {}).items() if case.startswith("D2")} for iso in ("85", "87")}
    every, drives = ([r[k] for q in on.values() for c in q.values() for r in c["tones"].values()] for k in ("power_nW", "drive"))
    for iso in ("85", "87"):
        q = shown(d, iso)
        if q:
            v.update({"drive_" + iso: "%.2f" % (1e-3 * q["drive"]), "noise_" + iso: "%.0f" % q["noise_dB"]})
    if on["87"]:
        q = on["87"][SHOWN["87"]]
        v.update(need=pages.plain(1e-3 * max(every)), drive_low="%.0f" % min(drives), drive_high="%.0f" % max(drives), theta="%.3f" % q["ratio"], bright="%.2f" % (1e-3 * q["bright_kHz"]), control_drive="%.0f" % q["tones"]["control"]["drive"],
                 repumper_drive="%.0f" % q["tones"]["F = 2 repumper"]["drive"], theta2="%.1f" % (100 * q["ratio"] ** 2 / (1 + q["ratio"] ** 2)))
        v.update({"scatter_" + key: pages.plain(aom.scattered_per_s(q["ratio"], q["bright_kHz"], noise + q["noise_dB"])) for key, noise in (("87", SYNTHESIZER_dBc), ("poor", POOR_dBc))})
    if "mirrored" in d and "87" in d["mirrored"]:                 # back_TONE_KIND_PERCENT, the estimate, and base_KIND
        m = d["mirrored"]["87"]
        for case, c in m["cases"].items():
            kind = "stretched" if "stretched" in case else "clock"
            v["base_" + kind] = pages.plain(c["alone"])
            for tone, key in (("control", "control"), ("F = 2 repumper", "repumper"), ("probe", "probe")):
                v.update({"back_%s_%s_%g" % (key, kind, 100 * s): pages.plain(n) for s, n in zip(m["shares"], c["n"][tone])})
                v["rise_%s_%s" % (key, kind)] = "%.0f" % (100 * (c["n"][tone][-1] / c["alone"] - 1))
    if "leftover" in d and "87" in d["leftover"]:
        q = d["leftover"]["87"]
        good = [np.array(c["n"]["0"])[[q["offsets_MHz"].index(f) for f in (-100, 100)]] / c["alone"] for c in q["cases"].values()]
        v.update(leftover_good="%.0f" % np.ceil(100 * np.max(np.abs(np.array(good) - 1))), leftover_worst="%.1f" % max(max(c["n"]["0"]) / c["alone"] for c in q["cases"].values()), leftover_10dB="%.0f" % np.ceil(100 * max(max(c["n"]["10"]) / c["alone"] - 1 for c in q["cases"].values())))
    return v


def tones_block(d, isotope, line):
    """the drive of every modulator for the pairs of an isotope on a line"""
    names = (("control", "control"), ("F = 2 repumper", "repumper"), ("probe", "probe"), ("dark-state pump", "pump"))
    said = lambda case: "%s pair" % ("stretched" if "stretched" in case else "clock" if isotope == "87" else "end")
    lock = lambda q: "none" if not q["lock"] else "F = %d → F′ = %s" % (q["lock"][0], " and ".join(str(e) for e in q["lock"][1]))
    drive = lambda r: "%s%.1f" % ("+" if r["order"] > 0 else "−", r["drive"])
    rows = ["| Pair | arms | lock | %s |" % " | ".join(n for _, n in names), "|---" * (3 + len(names)) + "|"]
    for case, q in d["plan"][isotope].items():
        if case.startswith(line):
            rows.append("| %s, %s | ±%s%.1f | %s | %s |" % (NAME[isotope], said(case), "" if q["passes"] == 1 else "%d × " % q["passes"], q["drive"], lock(q), " | ".join(drive(q["tones"][n]) for n, _ in names)))
    return rows


def page_content():
    d = load(*FILES)
    found = {line: [tones_block(d, iso, line) for iso in ("85", "87") if iso in d.get("plan", {})] for line in ("D1", "D2")}
    blocks = {"tones_" + line: "\n".join(rows[0][:2] + [row for part in rows for row in part[2:]]) for line, rows in found.items() if rows}
    contents = lambda page: pages.contents_block(os.path.join(HERE, page))
    values = page_values(d)
    return pages.restrict(HERE, {"README.md": (dict(nav=pages.nav_block(HERE, "README.md")), values), "APPENDIX.md": (dict(nav=pages.nav_block(HERE, "APPENDIX.md"), contents=contents("APPENDIX.md"), **blocks), values),
                                 "VALIDATION.md": (dict(nav=pages.nav_block(HERE, "VALIDATION.md"), contents=contents("VALIDATION.md")), values)})


FIGURES = {"arms": (arms_figure, ("lines", "plan")), "layout": (layout_figure, ("lines", "plan")), "power": (power_figure, ("lines", "plan")), "leftover": (leftover_figure, ("leftover", "mirrored"))}

if __name__ == "__main__":
    d = load(*FILES)
    for name, (draw, needs) in FIGURES.items():
        if (not sys.argv[1:] or name in sys.argv[1:]) and all(k in d for k in needs):
            draw(d)
    if not sys.argv[1:]:
        pages.sync_all(HERE, page_content())
