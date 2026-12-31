"""The figures of chapter 33 and the generated parts of its pages, all from the files in results/ that run.py writes:

    python plots.py

Fig. 33.1 (images/fig1_arms.png): the laser, its two arms near the hyperfine lines of the D2 line and the tones that a modulator each makes from them, for both isotopes.
Fig. 33.2 (images/fig2_layout.png): the path of the light from the laser to the two ends of the fiber.
Fig. 33.3 (images/fig3_power.png): the efficiency of published modulators against the shift that the arms need, and the power of every tone in the fiber against the power at hand.
Fig. 33.4 (images/fig4_leftover.png): the estimate of <n> with light of the laser itself in the fiber, when an electro-optic modulator makes the light on the lower ground level, and with a tone that runs back along the fiber.
Fig. 33.5 (images/fig5_combs.png): every line of two electro-optic modulators, one for each beam, against the transitions of the atom.
Fig. 33.6 (images/fig6_isotopes.png): <n> of both isotopes from the same vapor, and the atoms that end in the axial ground level.
Fig. A33.1 (images/figA1_ranking.png): the signal of every line of the vapor and the modulators of the best plan with the laser there.
Fig. V33.1 (images/figV1_pump.png): the signal of the closed lines against the intensity of the pump beam.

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
from core import aom, figures, optimize as O, overview, pages, style         # noqa: E402

CHAPTER, ROOT = 33, os.path.dirname(HERE)
IMAGES, RESULTS = os.path.join(HERE, "images"), os.path.join(HERE, "results")
LASER_W, SYNTHESIZER_dBc, POOR_dBc = 20e-3, -130.0, -110.0          # the laser at 780 nm, and the noise of a good and of a poor synthesizer a few hundred kilohertz from its carrier (dBc/Hz)
FILES = ("lines", "vapor", "layouts", "plan", "leftover", "two_modulators", "mirrored", "leak", "guarded", "clouds", "collisions", "alike", "vapors", "one_aom")
MORE = 0.7217 / 0.2783                                             # atoms of 85Rb for each atom of 87Rb from the same vapor
LOADED = (0.0, 1.4, 14.0)                                          # the partners of an atom of 87Rb with one atom in a site, 1e4 and 1e5 atoms. An atom of 85Rb has MORE times as many
INK = {"85": style.OKABE_ITO["vermilion"], "87": style.MUTED}
NAME = {"85": "⁸⁵Rb", "87": "⁸⁷Rb"}
GROUND = {"85": (3, 2), "87": (2, 1)}                              # the upper ground level first, whose lines have the lower frequency
SHOWN = {"85": "D2 stretched", "87": "D2 clock 2"}                 # the pair whose plan stands in the figures
SAID = {"control": "control", "probe": "probe", "dark-state pump": "pump", "F = 2 repumper": "repumper"}


two = pages.plain


def load(*names):
    return {n: O.load(RESULTS, n + ".json") for n in names if os.path.exists(os.path.join(RESULTS, n + ".json"))}


def path(*names):
    return [os.path.join(RESULTS, n + ".json") for n in names]


def levels(d, isotope, F, line="D2"):
    return [q["MHz"] for q in d["lines"][isotope][line]["lines"] if q["F"] == F and len(q["excited"]) == 1]


def splitting(d, isotope, line="D2"):
    """the distance between the lines of the two ground levels to one excited level"""
    a, b = ({tuple(q["excited"]): q["MHz"] for q in d["lines"][isotope][line]["lines"] if q["F"] == F} for F in GROUND[isotope])
    common = next(e for e in a if e in b and len(e) == 1)
    return b[common] - a[common]


def at_hand_W(plan, name):
    """the power that a tone of the plan can have in the fiber"""
    return aom.at_hand_W(LASER_W, plan, name)


def shown(d, isotope):
    """the plan of the figures: that of the pair SHOWN, or the first one that is computed"""
    q = d.get("plan", {}).get(isotope, {})
    return q.get(SHOWN[isotope]) or next(iter(q.values()), None)


ARM = {"lower": ("control", "F = 2 repumper"), "upper": ("probe", "dark-state pump")}          # the tones of each arm
SPAN_MHZ = {"85": (-290.0, 285.0), "87": (-565.0, 235.0)}          # of the panels of Fig. 33.1, from the line to the highest excited level


def times(r, digits=0):
    """a shift as the passes times the drive"""
    return "%s%s%.*f MHz" % ("+" if r["order"] > 0 else "−", "" if r["passes"] == 1 else "%d × " % r["passes"], digits, r["drive"])


def arms_figure(d):
    """the absorption of the cell with the laser of each isotope and its second arm, and below it the signal near the lines of each ground level with the arm and its two tones"""
    style.setup()
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, 14.6 * style.CM))
    ax, s = fig.add_axes([0.075, 0.750, 0.905, 0.215]), d["vapor"]["lines"]["D2"]
    nu, bare, pumped = (np.array(s[k]) for k in ("MHz", "bare", "pumped"))
    ax.plot(1e-3 * nu, bare, color=style.LIGHT, lw=1.0, label="without the pump beam")
    ax.plot(1e-3 * nu, pumped, color=style.INK, lw=0.8, label="with the pump beam")
    ax.set(xlim=(-3.1, 4.9), ylim=(0, 1.62), yticks=(0, 0.5, 1.0), xlabel="frequency from the center of the D2 line of ⁸⁵Rb (GHz)", ylabel="absorption (relative)")
    ax.yaxis.set_label_coords(-0.052, 0.36)
    ax.legend(loc="upper left", bbox_to_anchor=(0.03, 1.10), ncol=2, frameon=False, fontsize=style.TEXT_MIN_PT)
    for iso, F, x in (("87", 2, -2.62), ("85", 3, -0.60), ("85", 2, 1.17), ("87", 1, 4.42)):
        ax.text(x, 0.42 if iso == "87" and F == 2 else 0.50 if iso == "85" else 0.27, "%s\nF = %d" % (NAME[iso], F), ha="center", va="bottom", fontsize=style.TICK_PT, color=INK[iso], linespacing=1.05)
    for iso, y in (("85", 1.17), ("87", 1.38)):
        q = shown(d, iso)
        a, b, g = 1e-3 * q["laser"], 1e-3 * q["upper"], q["gigahertz"]["upper"]
        for x in (a, b):
            ax.plot([x, x], [pumped[np.argmin(np.abs(1e-3 * nu - x))], y], color=INK[iso], lw=0.7, ls=style.DOTTED, zorder=1)
        ax.add_patch(style.Arrow((a, y), (b, y), color=INK[iso], lw=1.1))
        ax.plot([a], [y], marker="D", ms=5.0, color=INK[iso], ls="none", zorder=5)
        ax.text(0.5 * (a + b), y + 0.03, "%s, %d × %.2f GHz" % (NAME[iso], g["passes"], 1e-3 * g["drive"]), ha="center", va="bottom", fontsize=style.TICK_PT, color=INK[iso])
    style.panel(ax, "a", x=-0.045, y=1.03)
    for row, iso in enumerate(("85", "87")):
        q = shown(d, iso)
        found = {(r["F"], tuple(r["excited"])): r["MHz"] for r in d["lines"][iso]["D2"]["lines"]}
        for k, (side, F) in enumerate(zip(("lower", "upper"), GROUND[iso])):
            bx = fig.add_axes([0.075 + 0.480 * k, 0.405 - 0.335 * row, 0.425, 0.205])
            rows = {e[0]: f for (g, e), f in found.items() if g == F and len(e) == 1}
            zero, arm = rows[max(rows)], q[side]
            x = nu - zero
            near = (x > SPAN_MHZ[iso][0]) & (x < SPAN_MHZ[iso][1])
            y = (bare - pumped)[near]
            bx.plot(x[near], 0.62 + 0.42 * y / y.max(), color=INK[iso], lw=0.9)
            for e, f in rows.items():
                bx.vlines(f - zero, 1.10, 1.16, color=INK[iso], lw=0.9)
                bx.text(f - zero, 1.18, "%d" % e, ha="center", va="bottom", fontsize=style.TEXT_MIN_PT, color=INK[iso])
            bx.text(SPAN_MHZ[iso][0], 1.14, "F′ =", ha="left", va="bottom", fontsize=style.TEXT_MIN_PT, color=INK[iso])
            first = side == "lower"
            bx.plot([arm - zero] * 2, [0.10, 1.06 if first else 0.50], color=style.INK, lw=0.7, ls=style.DOTTED, zorder=1)
            for n, name in enumerate(ARM[side]):
                r, y0 = q["tones"][name], 0.40 - 0.25 * n
                z = r["MHz"] - zero
                bx.add_patch(style.Arrow((arm - zero, y0), (z, y0), color=style.COLOR[name], lw=1.3))
                bx.vlines(z, y0 - 0.07, y0 + 0.07, color=style.COLOR[name], lw=1.6)
                bx.text(arm - zero - 0.022 * (SPAN_MHZ[iso][1] - SPAN_MHZ[iso][0]) * r["order"], y0, "%s\n%s" % (SAID[name], times(r)), ha="left" if r["order"] < 0 else "right", va="center", fontsize=style.TEXT_MIN_PT, linespacing=1.05)
                bx.plot([arm - zero], [y0], marker="D", ms=4.2, mfc=style.INK if first else "white", mec=style.INK, mew=0.8, ls="none", zorder=5)
            bx.set(xlim=SPAN_MHZ[iso], ylim=(0, 1.20), yticks=[], xlabel="frequency from F = %d → F′ = %d (MHz)" % (F, max(rows)))
            bx.set_xticks(range(-200 if iso == "85" else -500, 201, 100))
            bx.spines["left"].set_visible(False)
            style.panel(bx, "bcde"[2 * row + k], x=0.0, y=1.13)
            bx.text(0.075, 1.13, "%s, %s" % (NAME[iso], "laser and lower arm" if first else "upper arm"), transform=bx.transAxes, ha="left", va="bottom", fontsize=style.TICK_PT, color=INK[iso])
    figures.save(fig, IMAGES, "fig1_arms", path("lines", "plan", "vapor"))


def power_figure(d):
    """(a) the shift and the total efficiency of published modulators, with the shifts that the upper arms need, and (b) for every tone the power that the atoms need and the power at hand"""
    fig, (ax, bx) = style.figure("two", 7.4, ncols=2, gridspec_kw=dict(width_ratios=(1, 1.1)))
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.145, top=0.91, wspace=0.50)
    for name, (drive, passes, eta, ref) in aom.PUBLISHED.items():
        x = 1e-3 * drive * passes
        ax.plot([x], [100 * eta], marker="s" if drive > 1000 else "o", ms=5.5, color=style.OKABE_ITO["blue"] if drive > 1000 else style.INK, ls="none")
        at, ha, va = {"two passes": ((2.72, 5.0), "right", "center"), "four passes": ((1.60, 42.0), "center", "bottom"), "eight passes": ((3.08, 21.0), "left", "center"), "twelve passes": ((4.45, 8.6), "center", "top")}[name]
        ax.text(*at, "%d × %s [%d]" % (passes, "%.1f GHz" % (1e-3 * drive) if drive > 1000 else "%.0f MHz" % drive, ref), ha=ha, va=va, fontsize=style.TEXT_MIN_PT)
    for iso in ("85", "87"):
        g = shown(d, iso)["gigahertz"]["upper"]
        x, eta = 1e-3 * g["passes"] * g["drive"], 100 * aom.left(g["passes"])
        ax.axvline(x, color=INK[iso], lw=1.0, ls=style.DASHED if iso == "85" else "-", zorder=0)
        ax.text(x - 0.10, 0.125, "%s, upper arm" % NAME[iso], ha="right", va="bottom", fontsize=style.TEXT_MIN_PT, color=INK[iso])
        if g["passes"] > 2:
            ax.plot([x], [eta], marker="s", ms=5.5, mfc="white", mec=style.OKABE_ITO["blue"], mew=1.1, ls="none", zorder=4)
            ax.text(x - 0.22, eta, "%d × %.1f GHz" % (g["passes"], 1e-3 * g["drive"]), ha="right", va="center", fontsize=style.TEXT_MIN_PT)
    ax.set(yscale="log", ylim=(0.1, 100), xlim=(0, 7.0), xlabel="shift (GHz)", ylabel="light in the shifted beam (%)")
    ax.set_yticks((0.1, 1, 10, 100), ["0.1", "1", "10", "100"])
    y, marks = 0.0, {"control": "o", "F = 2 repumper": "D", "probe": "s", "dark-state pump": "^"}
    for iso in ("85", "87"):
        for case, q in d["plan"][iso].items():
            if not case.startswith("D2"):
                continue
            bx.text(-0.02, y + 1.5, "%s\n%s pair" % (NAME[iso], "stretched" if "stretched" in case else "clock"), transform=bx.get_yaxis_transform(), ha="right", va="center", fontsize=style.TICK_PT, linespacing=1.1)
            for name, marker in marks.items():
                need, have = q["tones"][name]["power_nW"], 1e9 * at_hand_W(q, name)
                bx.plot([need, have], [y, y], color=style.COLOR[name], lw=1.0, zorder=2)
                bx.plot([need], [y], marker=marker, color=style.COLOR[name], ms=4.4, ls="none", zorder=3)
                bx.plot([have], [y], marker=marker, mfc="white", mec=style.COLOR[name], mew=1.0, ms=4.4, ls="none", zorder=3)
                y += 1
            y += 0.9
    bx.set(xscale="log", xlim=(3e-3, 3e6), ylim=(y - 0.9, -1.0), yticks=[], xlabel="power in the fiber (nW)")
    bx.set_xticks((1e-2, 1, 1e2, 1e4, 1e6), ["0.01", "1", "100", "10⁴", "10⁶"])
    bx.spines["left"].set_visible(False)
    keys = [style.plt.Line2D([], [], color=style.COLOR[n], marker=m, ms=4.4, ls="none") for n, m in marks.items()]
    bx.legend(keys, [SAID[n] for n in marks], loc="upper center", bbox_to_anchor=(0.40, 1.12), ncol=4, frameon=False, fontsize=style.TEXT_MIN_PT, handletextpad=0.3, columnspacing=1.0)
    for a, letter in ((ax, "a"), (bx, "b")):
        style.panel(a, letter, x=-0.10 if letter == "a" else -0.33, y=1.04)
    figures.save(fig, IMAGES, "fig3_power", path("lines", "plan"))


def layout_figure(d):
    """in centimeters, the light from the laser through the modulators to both ends of the fiber"""
    style.setup()
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, 6.9 * style.CM))
    ax = fig.add_axes([0.0, 0.0, 1.0, 1.0])
    ax.set_gid("decoration")
    ax.set_axis_off()
    ax.set(xlim=(0, 17.8), ylim=(0.95, 7.85))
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
    box(2.55, 4.4, 1.0, 0.75, "beam\nsplitter")
    beam([(1.65, 4.4), (2.05, 4.4)], light)
    said = "\n".join("%s: %d × %.2f GHz" % (NAME[iso], q["gigahertz"]["upper"]["passes"], 1e-3 * q["gigahertz"]["upper"]["drive"]) for iso, q in plans.items())
    beam([(2.55, 4.78), (2.55, 6.4), (6.20, 6.4)], light, at=0)
    box(4.32, 6.4, 2.65, 1.25, "gigahertz AOM\n" + said, fc=grey)
    ax.text(5.78, 6.52, "upper\narm", ha="left", va="bottom", linespacing=1.0, **small)
    beam([(2.55, 4.02), (2.55, 2.4), (6.20, 2.4)], light, at=0)
    ax.text(5.78, 2.28, "lower\narm", ha="left", va="top", linespacing=1.0, **small)
    locks = "\n".join("%s: F = %d → F′ = %s" % (NAME[iso], q["lock"][1], " and ".join(map(str, q["lock"][2]))) for iso, q in plans.items())
    beam([(3.05, 4.4), (3.72, 4.4)], light, ls=style.DOTTED, at=0)
    box(4.98, 4.4, 2.5, 0.95, "vapor cell, lock\n" + locks)

    def passes(name):
        k = sorted({q["tones"][name]["passes"] for q in plans.values()})
        return "%s pass%s" % (" or ".join(map(str, k)), "" if k == [1] else "es")
    for s, tones in ((1, ("probe", "dark-state pump")), (-1, ("F = 2 repumper", "control"))):
        y = 4.4 + 2.0 * s
        for k, tone in enumerate(tones):
            yt = y + (0.62 if k == 0 else -0.62)
            beam([(6.20, y), (6.50, y), (6.50, yt), (6.90, yt)], light)
            box(7.85, yt, 2.02, 0.80, "AOM, %s\n%s" % (SAID[tone], passes(tone)), fc=grey)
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


def ranking_figure(d):
    """for each isotope the lines and crossovers of the cell that a laser can be locked to, with the height of their signal and the number of modulators of the best layout with and without one in front of the cell"""
    style.setup()
    fig, axes = style.figure("two", 8.6, ncols=2)
    fig.subplots_adjust(left=0.125, right=0.985, bottom=0.12, top=0.90, wspace=0.42)
    heights = {(v["isotope"], v["F"], tuple(v["excited"])): v for v in d["vapor"]["lines"]["D2"]["features"]}
    for ax, iso, letter in zip(axes, ("85", "87"), "ab"):
        found = d["layouts"][iso]
        case = max((k for k in found if k.startswith("D2") and "D1" not in k), key=lambda k: len(found[k]["cases"]))
        best = {}
        for v in found[case]["best"]:
            best.setdefault((v["isotope"], v["F"], tuple(v["excited"])), {})[v["cell_passes"] > 0] = v
        plan = shown(d, iso)["lock"]
        rows = sorted((k for k in heights if k in best or k[0] == iso and heights[k]["height"] > 0), key=lambda k: -heights[k]["MHz"])
        for y, k in enumerate(rows):
            chosen = [k[0], k[1], list(k[2])] == plan
            ax.barh(y, heights[k]["height"], height=0.62, color=INK[k[0]], alpha=1.0 if chosen else 0.35, zorder=2)
            text = " or ".join("%d%s" % (best[k][c]["modulators"], "*" if c else "") for c in (False, True) if k in best and c in best[k]) or "none"
            ax.text(1.12, y, text, ha="center", va="center", fontsize=style.TICK_PT, fontweight="bold" if chosen else "normal")
            ax.text(-0.02, y, "%s, %d → %s" % (NAME[k[0]], k[1], ", ".join(map(str, k[2]))), ha="right", va="center", fontsize=style.TICK_PT, color=INK[k[0]])
        ax.axvline(d["layouts"].get("least", 0.2), color=style.MUTED, lw=0.7, ls=style.DOTTED, zorder=1)
        ax.set(xlim=(0, 1.25), ylim=(len(rows) - 0.4, -0.6), yticks=[], xlabel="height of the signal (relative)")
        ax.set_xticks((0, 0.5, 1.0))
        ax.text(1.12, -0.95, "AOMs", ha="center", va="bottom", fontsize=style.TICK_PT)
        ax.spines["left"].set_visible(False)
        style.panel(ax, letter, x=-0.27, y=1.03)
        ax.text(0.0, 1.03, "cooling light for %s" % NAME[iso], transform=ax.transAxes, ha="left", va="bottom", fontsize=style.LABEL_PT, color=INK[iso])
    figures.save(fig, IMAGES, "figA1_ranking", path("vapor", "layouts", "plan"))


def pumps_figure(d):
    """the height of the signal of the closed line of each isotope against the intensity of the pump beam, with crossed and with parallel polarizations of the two beams"""
    fig, ax = style.figure("one", 5.8)
    fig.subplots_adjust(left=0.16, right=0.97, bottom=0.185, top=0.95)
    for iso in ("85", "87"):
        for crossed in (True, False):
            x, y = np.array([(q["saturation"], q[iso]) for q in d["vapor"]["pumps"] if q["crossed"] == crossed]).T
            ax.plot(x, 100 * y, color=INK[iso], lw=1.4, ls="-" if crossed else style.DASHED, label="%s, %s" % (NAME[iso], "crossed" if crossed else "parallel"))
    ax.axhline(0, color=style.LIGHT, lw=0.8, zorder=0)
    ax.axvline(d["vapor"]["saturation"], color=style.LIGHT, lw=0.8, zorder=0)
    ax.set(xscale="log", xlim=(0.1, 10), ylim=(-8, 42), xlabel="pump intensity over saturation", ylabel="signal over the absorption (%)")
    ax.set_xticks((0.1, 1, 10), ["0.1", "1", "10"])
    ax.legend(loc="upper left", frameon=False, fontsize=style.TEXT_MIN_PT, handlelength=2.2)
    figures.save(fig, IMAGES, "figV1_pump", path("vapor"))


PAIR_COLOR = {("87", "D2 clock 2"): style.OKABE_ITO["blue"], ("87", "D2 stretched"): style.OKABE_ITO["vermilion"], ("85", "D2 stretched"): style.INK}


def pair_name(iso, case):
    return "%s, %s pair" % (NAME[iso], "stretched" if "stretched" in case else "clock")


def leftover_figure(d):
    """the estimate of <n> over that of the tones alone, (a) with light of the laser itself in the fiber, against its frequency, (b) with the light of the laser that an electro-optic modulator leaves in its arm, against the drive
    of the modulator, and (c) with a part of one tone that runs back along the fiber, against its share"""
    fig, (ax, bx, cx) = style.figure("two", 6.6, ncols=3, gridspec_kw=dict(width_ratios=(1.15, 1.15, 1)))
    fig.subplots_adjust(left=0.065, right=0.985, bottom=0.155, top=0.78, wspace=0.36)
    for iso in ("85", "87"):
        q = d["leak"][iso]
        for case, v in q["cases"].items():
            n = np.array(v["scan"]) / v["alone"]
            ax.plot(q["MHz"], n, color=PAIR_COLOR[iso, case], lw=1.2, ls=style.DASHED if iso == "85" else "-", label=pair_name(iso, case))
    ax.axvline(0, color=style.MUTED, lw=0.7, ls=style.DOTTED, zorder=1)
    ax.plot([0], [0.85], marker="D", ms=4.5, color=style.INK, ls="none", clip_on=False, zorder=5)
    ax.set(yscale="log", xlim=(-560, 200), ylim=(0.85, 5), xlabel="laser from the closed line (MHz)", ylabel="⟨n⟩ over that of the tones alone")
    ax.legend(loc="lower center", bbox_to_anchor=(0.46, 1.0), ncol=1, frameon=False, fontsize=style.TEXT_MIN_PT, handlelength=1.9)
    q = d["leftover"]["87"]
    for case, v in q["cases"].items():
        for dB, n in v["n"].items():
            bx.plot(q["offsets_MHz"], np.array(n) / v["alone"], color=PAIR_COLOR["87", case], ls="-" if dB == "0" else style.DASHED, lw=1.2, label="%s pair, %s" % ("stretched" if "stretched" in case else "clock", "equal power" if dB == "0" else "a tenth"))
    bx.set(yscale="log", xlim=(-300, 300), ylim=(0.75, 150), xlabel="drive above the splitting (MHz)", ylabel="⟨n⟩ over that of the tones alone")
    bx.legend(loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=1, frameon=False, fontsize=style.TEXT_MIN_PT, handlelength=1.9)
    m = d["mirrored"]["87"]
    for case, v in m["cases"].items():
        for tone, ls in (("control", "-"), ("F = 2 repumper", style.DASHED), ("probe", style.DOTTED)):
            cx.plot(100 * np.array(m["shares"]), np.array(v["n"][tone]) / v["alone"], color=PAIR_COLOR["87", case], ls=ls, lw=1.3)
    for tone, ls in (("control", "-"), ("F = 2 repumper", style.DASHED), ("probe", style.DOTTED)):
        cx.plot([], [], color=style.MUTED, ls=ls, lw=1.3, label=SAID[tone])          # the colors are those of (a)
    cx.set(xscale="log", yscale="log", ylim=(0.92, 8), xlabel="power that runs back (%)", ylabel="⟨n⟩ over that of the tones alone")
    cx.set_xticks((0.01, 0.1, 1), ["0.01", "0.1", "1"])
    cx.set_yticks((1, 2, 5), ["1", "2", "5"])
    cx.yaxis.set_minor_formatter(style.plt.NullFormatter())
    cx.legend(loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=1, frameon=False, fontsize=style.TEXT_MIN_PT, handlelength=2.2)
    for a, ticks in ((ax, (1, 2, 5)), (bx, (1, 10, 100))):
        a.set_yticks(ticks, [str(v) for v in ticks])
        a.yaxis.set_minor_formatter(style.plt.NullFormatter())
    for a, letter in ((ax, "a"), (bx, "b"), (cx, "c")):
        a.axhline(1.0, color=style.LIGHT, lw=0.8, zorder=0)
        style.panel(a, letter, x=-0.05, y=1.18)
    figures.save(fig, IMAGES, "fig4_leftover", path("leftover", "mirrored", "leak"))


# the numbers of the pages -------------------------------------------------------------------------------------------------------------------------
def vapor_rows(d, isotope, case):
    """the clouds of a pair under every condition. Those of 87Rb that other chapters hold for the same light come from there, so that a case has one value: the D2 line from chapters 14 and 37 and the clock pair of the D1 line
    from chapter 34"""
    root = os.path.dirname(os.path.dirname(HERE))
    if isotope == "85":
        return overview.heavy_rows(root).get(case, [])
    rows = d.get("vapors", {}).get(isotope, {}).get(case, {}).get("rows", [])
    if isotope == "87" and case.startswith("D2"):
        name = "D2 stretched, AOMs" if "stretched" in case else "D2 clock, AOMs"
        return [dict(r, partners=0.0) for r in overview.alike(root)[name].values()] + [dict(r, extinction_dB=None) for r in overview.occupied(root).get(name, {}).values()]
    if (isotope, case) == ("87", "D1 clock 2"):
        return [r for r in O.load(os.path.join(os.path.dirname(HERE), "34_cooling_channels", "results"), "toned.json")["87"]["rows"] if r["start"] == "default"]
    return rows


def same_vapor(d, isotope, case):
    """the clouds of a pair in pure light with the partners that the same vapor gives, in the order of LOADED, or None where one is missing"""
    rows = {r["partners"]: r for r in vapor_rows(d, isotope, case) if r["extinction_dB"] is None and not r.get("scatter_mG")}
    wanted = [n * (MORE if isotope == "85" else 1.0) for n in LOADED]
    found = [next((r for q, r in rows.items() if abs(q - n) <= 0.02 * n), None) for n in wanted]
    return found if all(found) else None


VAPOR = (("87", "D2 stretched"), ("87", "D2 clock 2"), ("85", "D2 stretched"), ("87", "D1 stretched"), ("87", "D1 clock 2"), ("85", "D1 stretched"), ("85", "D1 clock 1"))
ENDS = {"87": "clock pair", "85": "end pair"}


def combs_figure(d):
    """every line of two electro-optic modulators, one for each beam, at the atoms (run.two_modulators): its power against its frequency for the clock pair (a) and the stretched pair (b) of 87Rb in pure light. The beam of the
    control points up and the other one down, each over the strongest line of the control's beam. The bands hold the transitions of the two ground levels"""
    rows = [r for r in d["two_modulators"]["87"] if "lines" in r]
    fig, axes = style.figure("two", 7.4, ncols=2)
    fig.subplots_adjust(left=0.080, right=0.985, bottom=0.150, top=0.865, wspace=0.05)
    floor, side = 8.0, {1: 1, -1: -1}                               # the decades drawn on each side of the zero line
    for ax, r, letter in zip(axes, rows, "ab"):
        most = max(q["rabi0_MHz"] for q in r["lines"]) ** 2
        for g in (2, 1):
            x = [1e-3 * f for (F, _), f in aom.lines("D2").items() if F == g]
            ax.axvspan(min(x) - 0.12, max(x) + 0.12, color=style.LIGHT, lw=0, zorder=0)
            ax.text(0.5 * (min(x) + max(x)), floor + 0.45, "F = %d" % g, ha="center", va="bottom", fontsize=style.TEXT_MIN_PT)
        for q in r["lines"]:
            y = np.log10(q["rabi0_MHz"] ** 2 / most) + floor
            if y <= 0:
                continue
            up, own = side[q["direction"]], q["name"] in SAID
            color = style.COLOR[q["name"]] if own else style.MUTED
            x = 1e-3 * q["f_MHz"]
            alone = q["q"] != next(p["q"] for p in r["lines"] if p["name"] in ("control", "probe") and p["direction"] == q["direction"])          # in the other polarization, from an AOM
            ax.plot([x, x], [0, up * y], color=color, lw=1.8 if own else 1.1, ls=style.DASHED if alone else "-", zorder=3 if own else 2)
            ax.plot([x], [up * y], marker="o" if own else "_", ms=4.2 if own else 6, mew=1.1, color=color, ls="none", zorder=4)
            order = q["name"].split()[1].replace("-", "−") if q["name"].startswith("line") else ""
            if order:
                ax.text(x, up * (y + 0.25), order, ha="center", va="bottom" if up > 0 else "top", fontsize=style.TEXT_MIN_PT, color=color)
            else:
                left = q["name"] == "parked carrier"
                ax.text(x + (-0.5 if left else 0.55), up * (y - 0.1), SAID.get(q["name"], q["name"].replace(" ", "\n")), ha="right" if left else "left", va="center", fontsize=style.TEXT_MIN_PT, linespacing=1.0,
                        bbox=dict(fc="white", ec="none", pad=0.4, alpha=0.85), zorder=6)
        ax.axhline(0, color=style.INK, lw=0.7, zorder=5)
        ax.set(xlim=(-22, 14), ylim=(-floor - 0.3, floor + 0.3), xlabel="frequency from the center of the D2 line (GHz)")
        ticks = [(s * (floor - k), "1" if k == 0 else "10%s" % {2: "⁻²", 4: "⁻⁴", 6: "⁻⁶"}[k]) for s in (1, -1) for k in (0, 2, 4, 6)]
        ax.set_yticks([v for v, _ in ticks], [t if ax is axes[0] else "" for _, t in ticks])
        ax.text(-21.5, floor + 0.2, "beam of the control", ha="left", va="top", fontsize=style.TICK_PT)
        ax.text(-21.5, -floor - 0.1, "beam of the probe", ha="left", va="bottom", fontsize=style.TICK_PT)
        ax.set_title("%s pair" % r["name"].split()[1].rstrip(","), fontsize=style.LABEL_PT, pad=13)
        style.panel(ax, letter, x=0.0, y=1.075)
    axes[0].set_ylabel("power over that of the control")
    figures.save(fig, IMAGES, "fig5_combs", path("two_modulators"))


def isotopes_figure(d):
    shown = [(iso, case, same_vapor(d, iso, case)) for iso, case in VAPOR]
    shown = [q for q in shown if q[2]]
    fig, axes = style.figure("two", 7.2, ncols=3, gridspec_kw=dict(width_ratios=(1, 1, 0.95)))
    fig.subplots_adjust(left=0.075, right=0.985, bottom=0.235, top=0.90, wspace=0.10)
    x = np.arange(3)
    for ax, line in zip(axes, ("D2", "D1")):
        for iso, case, rows in shown:
            if case.startswith(line):
                pair = "stretched" in case
                look = dict(color=INK[iso], marker="o" if pair else "s", mfc=INK[iso] if pair else "white", ms=5, lw=style.DATA_PT, ls="-" if pair else style.DASHED)
                ax.errorbar(x, [r["n_window"] for r in rows], [r["sem_window"] for r in rows], elinewidth=0.8, label="%s, %s" % (NAME[iso], "stretched pair" if pair else ENDS[iso]), gid="as computed", **look)
        ax.set(yscale="log", xlim=(-0.3, 2.3), ylim=(0.003, 0.12))
        ax.set_xticks(x, ["one in\na site", "10⁴ or\n2.6 × 10⁴", "10⁵ or\n2.6 × 10⁵"])
        ax.set_xlabel("atoms of ⁸⁷Rb or of ⁸⁵Rb")
        ax.legend(loc="upper left", fontsize=style.TICK_PT)
        ax.text(0.98, 0.03, "%s line" % line, transform=ax.transAxes, ha="right", va="bottom", fontsize=style.TICK_PT)
    ticks = [0.003, 0.01, 0.03, 0.1]
    axes[0].set_ylabel("⟨n⟩ from 7 to 10 ms")
    for ax in axes[:2]:
        ax.set_yticks(ticks, ["%g" % v for v in ticks] if ax is axes[0] else [""] * 4)
        ax.yaxis.set_minor_formatter(style.plt.NullFormatter())
    bx, k = axes[2], 0
    for line in ("D2", "D1"):
        for iso in ("87", "85"):
            own = [q for q in shown if q[0] == iso and q[1].startswith(line)]
            if own:
                _, case, rows = min(own, key=lambda q: q[2][1]["n_window"])
                r = rows[1]
                bx.barh([k], [(MORE if iso == "85" else 1.0) * (1 - r["lost_10ms"]) * r["P0"]], height=0.62, color=INK[iso], lw=0)
                bx.text(0.06, k, "%s, %s line" % (NAME[iso], line), va="center", ha="left", color="white", fontsize=style.TICK_PT)
                k += 1
    bx.set(xlim=(0, 2.75), ylim=(k - 0.45, -0.55), xlabel="atoms in n = 0 for each\natom of ⁸⁷Rb that is loaded")
    bx.set_yticks([])
    for ax, letter in zip(axes, "abc"):
        style.panel(ax, letter, x=0.0, y=1.02)
    figures.save(fig, IMAGES, "fig6_isotopes", path("vapors"))


def page_values(d):
    from core import polarizability as PZ, trap
    v = {"split_" + iso: "%.2f" % (1e-3 * splitting(d, iso)) for iso in ("85", "87")}
    v["laser_mW"] = "%.0f" % (1e3 * LASER_W)
    clouds = O.load(os.path.join(ROOT, "32_free_tones", "results"), "clouds.json")
    clock = next(rows[0] for case, rows in clouds["87"].items() if case.startswith("D2 clock"))
    v.update(n_clock=pages.plain(overview.alike(os.path.dirname(ROOT))["D2 clock, AOMs"][None]["n_window"]), photons="%.0f" % clock["photons"])
    weak = os.path.join(RESULTS, "weak.json")                      # the pairs in a field of at most 5 G
    if os.path.exists(weak):
        for iso, q in O.load(RESULTS, "weak.json").items():
            for case, rows in q["pairs"].items():
                v.update({"weak_%s_%s_%s" % (iso, "clock" if "clock" in case else "stretched", "pure" if r["extinction_dB"] is None else "%g" % r["extinction_dB"]): pages.plain(r["n_window"]) for r in rows if "n_window" in r})
    v.update({"n_stretched_" + iso: pages.plain(q["D2 stretched"][0]["n_window"]) for iso, q in clouds.items() if "D2 stretched" in q})
    cooling = {iso: max(levels(d, iso, GROUND[iso][0])) for iso in ("85", "87")}                                    # F -> F' = F + 1
    repump = {iso: max(levels(d, iso, GROUND[iso][1])) for iso in ("85", "87")}
    v.update(mot_cooling="%.1f" % (1e-3 * (cooling["85"] - cooling["87"])), mot_repump="%.1f" % (1e-3 * (repump["87"] - repump["85"])))
    # the reference line and the layouts
    lines = d["vapor"]["lines"]["D2"]["features"]
    height = lambda iso, F, *excited: next(q["height"] for q in lines if (q["isotope"], q["F"], tuple(q["excited"])) == (iso, F, excited))
    least = 0.2
    v.update(least="%.0f" % (100 * least), candidates="%d" % sum(q["height"] >= least for q in lines), weak_line="%.0f" % (100 * height("87", 2, 1)), closed_85="%.0f" % (100 * height("85", 3, 4)), closed_87="%.0f" % (100 * height("87", 2, 3)))
    words = {5: "five", 6: "six", 7: "seven", 8: "eight"}
    on = {iso: {case: q for case, q in d["plan"][iso].items() if case.startswith("D2")} for iso in ("85", "87")}
    for iso in ("85", "87"):
        q = shown(d, iso)
        g = q["gigahertz"]["upper"]
        v.update({"mods_" + iso: words[q["modulators"]], "giga_" + iso: "%.2f" % (1e-3 * g["drive"]), "noise_" + iso: "%.0f" % q["noise_dB"], "left_" + iso: pages.plain(100 * aom.left(g["passes"])),
                  "have_weak_" + iso: pages.plain(1e6 * min(at_hand_W(c, n) for c in on[iso].values() for n in ARM["upper"])),
                  "found_" + iso: "%d" % max((f for k, f in d["layouts"][iso].items() if k.startswith("D2")), key=lambda f: len(f["cases"]))["found"]})
    tones = [(c, n, r) for q in on.values() for c in q.values() for n, r in c["tones"].items()]
    drives = [r["drive"] for _, _, r in tones]
    v.update(need=pages.plain(1e-3 * max(r["power_nW"] for _, _, r in tones)), need_weak=pages.plain(max(r["power_nW"] for _, n, r in tones if n in ARM["upper"])), have_strong="%.1f" % (1e3 * min(at_hand_W(c, "control") for c, _, _ in tones)),
             reserve="%d" % (1000 * int(min(1e9 * at_hand_W(c, n) / r["power_nW"] for c, n, r in tones) / 1000)), drive_low="%.0f" % min(drives), drive_high="%.0f" % max(drives))
    a = PZ.at()
    shift = trap.depth_MHz() * (1 - a.P32 / a.S)
    v.update(line_shift="%.0f" % shift, margin="%.0f" % aom.MARGIN_MHZ, depth_margin="%d" % (5 * int(100 * aom.MARGIN_MHZ / shift / 5)))
    q = on["87"][SHOWN["87"]]
    v.update(theta="%.3f" % q["ratio"], bright="%.2f" % (1e-3 * q["bright_kHz"]), theta2="%.1f" % (100 * q["ratio"] ** 2 / (1 + q["ratio"] ** 2)))
    v.update({"scatter_" + key: pages.plain(aom.scattered_per_s(q["ratio"], q["bright_kHz"], noise + q["noise_dB"])) for key, noise in (("87", SYNTHESIZER_dBc), ("poor", POOR_dBc))})
    near = lambda iso, crossed: next(q[iso] for q in d["vapor"]["pumps"] if q["crossed"] == crossed and abs(q["saturation"] - 1) < 1e-6)
    v.update({"%s_%s" % (key, iso): "%.0f" % (100 * near(iso, crossed)) for iso in ("85", "87") for key, crossed in (("crossed", True), ("parallel", False))})
    # the light beside the tones
    rise = lambda share: [100 * (c["worst"][q["shares"].index(share)] / c["alone"] - 1) for q in d["leak"].values() for c in q["cases"].values()]
    v.update(share="%g" % (100 * d["leak"]["87"]["share"]), leak3_low="%.0f" % min(rise(1e-3)), leak3_high="%.0f" % max(rise(1e-3)), leak4_high="%.0f" % np.ceil(max(rise(1e-4))))
    q, c = d["leak"]["87"], d["leak"]["87"]["cases"][SHOWN["87"]]
    k = int(np.argmax(c["scan"]))
    pair = q["cases"]["D2 stretched"]
    m = int(np.argmax(pair["scan"]))
    v.update(worst_below="%.0f" % -q["MHz"][m], worst_pair="%.1f" % (pair["scan"][m] / pair["alone"]))
    v.update(worst_above="%.0f" % q["MHz"][k], worst_factor="%.1f" % (c["scan"][k] / c["alone"]), **{"guard_" + key: "%.0f" % d["guarded"][iso][case]["below_MHz"] for key, iso, case in (("clock", "87", "D2 clock 2"), ("stretched", "87", "D2 stretched"), ("85", "85", "D2 stretched"))})
    m = d["mirrored"]["87"]                                        # back_TONE_KIND_PERCENT, the estimate, and base_KIND
    for case, c in m["cases"].items():
        kind = "stretched" if "stretched" in case else "clock"
        v["base_" + kind] = pages.plain(c["alone"])
        for tone, key in (("control", "control"), ("F = 2 repumper", "repumper"), ("probe", "probe")):
            v.update({"back_%s_%s_%g" % (key, kind, 100 * s): pages.plain(n) for s, n in zip(m["shares"], c["n"][tone])})
            v["rise_%s_%s" % (key, kind)] = "%.0f" % (100 * (c["n"][tone][-1] / c["alone"] - 1))
    for iso, q in d.get("clouds", {}).items():                     # rise_cloud_KIND_ISOTOPE, that of <n> in the clouds with its error, and rise_estimate_KIND_ISOTOPE
        for case, c in q.items():
            key = "%s_%s" % ("stretched" if "stretched" in case else "clock", iso)
            v.update({"rise_cloud_" + key: "%.0f ± %.0f" % (100 * c["rise"], np.ceil(100 * c["rise_error"])), "rise_estimate_" + key: "%.0f" % (100 * (c["estimate"][1] / c["estimate"][0] - 1))})
    if "collisions" in d:                                         # one partner in a site: the collisions in a second, the quanta of one, and how much less the cloud of 85Rb from the same vapor is heated
        c = d["collisions"]
        heat = {iso: q["per_ms"] * q["mean_quanta"] for iso, q in c.items()}
        v.update({"met_" + iso: "%.1f" % (1e3 * q["per_ms"]) for iso, q in c.items()}, **{"quanta_" + iso: "%.1f" % q["mean_quanta"] for iso, q in c.items()}, heat_partner="%.0f" % (heat["87"] / heat["85"]),
                 heat_vapor="%.1f" % (heat["87"] / heat["85"] / MORE), more="%.1f" % MORE)
    dense = next((rows[2] for rows in [same_vapor(d, "85", "D1 stretched") if "vapors" in d else None] if rows), None)
    if dense:                                                      # an atom out of the sublevel of the probe stands for one in F = 3, an upper limit. Of two atoms either one may be there
        v.update(upper_85="%d" % np.ceil(100 * (1 - dense["home"])), exchange=pages.plain(100 * 1e-11 * 1e12 * d["collisions"]["85"]["density_um3"] * dense["partners"] * 2 * (1 - dense["home"]) * 0.01))
    if "vapors" in d:                                              # sv_ISOTOPE_PAIR_CLOUD: <n> of the clouds of LOADED, and the atoms in n = 0 for each atom of 87Rb that is loaded
        tag = {"D2 stretched": "d2s", "D2 clock 2": "d2c", "D1 stretched": "d1s", "D1 clock 2": "d1c", "D1 clock 1": "d1e"}
        for iso, case in VAPOR:
            rows = same_vapor(d, iso, case)
            if rows:
                v.update({"sv_%s_%s_%s" % (iso, tag[case], k): two(r["n_window"]) for k, r in zip(("one", "4", "5"), rows)}, **{"cold_%s_%s" % (iso, tag[case]): "%.1f" % ((MORE if iso == "85" else 1.0) * (1 - rows[1]["lost_10ms"]) * rows[1]["P0"])})
            for r in vapor_rows(d, iso, case):
                if r["extinction_dB"] in (20.0, 10.0) or r.get("scatter_mG") == 10.0:
                    v["sv_%s_%s_%s" % (iso, tag[case], "%gdB" % r["extinction_dB"] if r["extinction_dB"] else "%gmG" % r["scatter_mG"])] = two(r["n_window"])
    for (iso, case), mG in overview.borne_with_aoms(os.path.dirname(os.path.dirname(HERE))).items():          # borne_ISOTOPE_PAIR: the error of the field (mG) at which the estimate rises by half
        v["borne_%s_%s" % (iso, {"D2 stretched": "d2s", "D2 clock 2": "d2c", "D1 stretched": "d1s", "D1 clock 2": "d1c", "D1 clock 1": "d1e"}[case])] = "%.0f" % mG
    q = d["leftover"]["87"]
    good = [np.array(c["n"]["0"])[[q["offsets_MHz"].index(f) for f in (-100, 100)]] / c["alone"] for c in q["cases"].values()]
    v.update(leftover_good="%.0f" % np.ceil(100 * np.max(np.abs(np.array(good) - 1))))
    rows = d["two_modulators"]["87"]                               # an electro-optic modulator for each beam: the drives, the indices and the change of the estimate by every further line
    comb = {(r["name"], c["sideband"]): c for r in rows if r["extinction_dB"] is None for c in r["comb"]}
    pump, probe = (comb["D2 clock, AOMs", t] for t in ("dark-state pump", "probe"))
    v.update(two_pump="%.0f" % pump["drive_MHz"], two_probe="%.0f" % probe["drive_MHz"], two_index_pump="%.3f" % pump["index"], two_index_probe="%.2f" % probe["index"], two_apart="%.0f" % abs(pump["carrier_MHz"] - probe["carrier_MHz"]),
             two_parked="%.1f" % (1e-3 * comb["D2 stretched, AOMs", "probe"]["drive_MHz"]), two_change="%.1f" % (0.1 * np.ceil(1000 * max(abs(r["modulators"] / r["alone"] - 1) for r in rows))))
    if "one_aom" in d:                                             # one AOM for the control and the repumper of 85Rb: how far apart they are in the plan, and the rise of the estimate
        t, rise = d["plan"]["85"]["D2 stretched"]["tones"], {r["extinction_dB"]: "%.0f" % (100 * (r["n"] / r["free"] - 1)) for r in d["one_aom"]["rows"]}
        v.update(one_apart="%.0f" % abs(t["control"]["MHz"] - t["F = 2 repumper"]["MHz"]), one_pure=rise[None], one_10=rise[10.0])
    return v


def tones_block(d, isotope, line):
    """the plan of every pair of an isotope on a line: the lock of the laser, the arms and the drive of the modulator of each tone"""
    names = (("control", "control"), ("F = 2 repumper", "repumper"), ("probe", "probe"), ("dark-state pump", "pump"))
    said = lambda case: "%s pair" % ("stretched" if "stretched" in case else "clock" if isotope == "87" else "end")
    lock = lambda q: "%s, F = %d → F′ = %s" % (NAME[q["lock"][0]], q["lock"][1], " and ".join(str(e) for e in q["lock"][2]))
    times_ = lambda sign, passes, drive: "%s%s%.1f" % ("+" if sign > 0 else "−", "" if passes == 1 else "%d × " % passes, drive)
    arm = lambda g: "laser" if g["passes"] == 0 else times_(g["sign"], g["passes"], g["drive"])
    rows = ["| Pair | lock | lower arm | upper arm | %s |" % " | ".join(n for _, n in names), "|---" * (4 + len(names)) + "|"]
    for case, q in d["plan"][isotope].items():
        if case.startswith(line):
            cells = [times_(q["tones"][n]["order"], q["tones"][n]["passes"], q["tones"][n]["drive"]) for n, _ in names]
            rows.append("| %s, %s | %s | %s | %s | %s |" % (NAME[isotope], said(case), lock(q), arm(q["gigahertz"]["lower"]), arm(q["gigahertz"]["upper"]), " | ".join(cells)))
    return rows


def settings_block(d):
    """Table A33.4: the settings of every pair of VAPOR for one atom in a site in pure light"""
    minus, rows = lambda s: s.replace("-", "−"), {}
    for iso, case in VAPOR:
        q = next((r for r in d.get("alike", {}).get(iso, {}).get(case, {}).get("rows", []) if r["extinction_dB"] is None and not r["partners"] and not r.get("scatter_mG")), None)
        if q:
            rows[iso, case] = q["x"]
    line = lambda name, f: "| %s | %s |" % (name, " | ".join(minus(f(x)) for x in rows.values()))
    off = lambda x: 10 ** x[10] < 0.5                              # MHz, a tone that shifts the pair by less than a kilohertz
    return "\n".join(["| Setting | %s |" % " | ".join("%s, %s, %s" % (NAME[iso], case.split()[0], "stretched" if "stretched" in case else ENDS[iso].split()[0]) for iso, case in rows), "|---" * (1 + len(rows)) + "|",
                      line("magnetic field B (G)", lambda x: "%.1f" % x[4]), line("detuning of the pair Δ/2π (MHz)", lambda x: "%.0f" % 10 ** x[0]), line("probe ratio Ω_p/Ω_c", lambda x: "%.3f" % 10 ** x[1]),
                      line("offset of the narrow resonance ε/2π (kHz)", lambda x: "%+.0f" % x[2]), line("two-photon detuning δ_eff/2π (kHz)", lambda x: "%+.0f" % x[3]), line("detuning of the pump (MHz)", lambda x: "%+.0f" % x[5]),
                      line("its reduced Rabi frequency (MHz)", lambda x: "%.1f" % 10 ** x[6]), line("detuning of the repumper (MHz)", lambda x: "%+.0f" % x[7]), line("its reduced Rabi frequency  (MHz)", lambda x: "%.1f" % 10 ** x[8]),
                      line("detuning of the shifting tone (MHz)", lambda x: "off" if off(x) else "%+.0f" % x[9]), line("its reduced Rabi frequency   (MHz)", lambda x: "off" if off(x) else "%.0f" % 10 ** x[10])])


def page_content():
    d = load(*FILES)
    found = {line: [tones_block(d, iso, line) for iso in ("85", "87") if iso in d.get("plan", {})] for line in ("D1", "D2")}
    blocks = {"tones_" + line: "\n".join(rows[0][:2] + [row for part in rows for row in part[2:]]) for line, rows in found.items() if rows}
    if "alike" in d:
        blocks["settings"] = settings_block(d)
    contents = lambda page: pages.contents_block(os.path.join(HERE, page))
    values = page_values(d)
    return pages.restrict(HERE, {"README.md": (dict(nav=pages.nav_block(HERE, "README.md")), values), "APPENDIX.md": (dict(nav=pages.nav_block(HERE, "APPENDIX.md"), contents=contents("APPENDIX.md"), **blocks), values),
                                 "VALIDATION.md": (dict(nav=pages.nav_block(HERE, "VALIDATION.md"), contents=contents("VALIDATION.md")), values)})


def beside_figure(d):
    """the rise of <n> by light of the laser beside the tones, in moving clouds and in the estimate"""
    said = {("87", True): "⁸⁷Rb, stretched pair", ("87", False): "⁸⁷Rb, clock pair", ("85", True): "⁸⁵Rb, stretched pair"}
    rows = [(said[iso, "stretched" in case], (100 * c["rise"], 100 * c["rise_error"]), (100 * (c["estimate"][1] / c["estimate"][0] - 1), None)) for iso, q in d["clouds"].items() for case, c in q.items()]
    figures.agreement_figure(sorted(rows, reverse=True), IMAGES, [os.path.join(RESULTS, "clouds.json")], "figV2_beside", ("moving clouds", "estimate"), "rise of ⟨n⟩ (percent)", xlim=(0, 65))


FIGURES = {"isotopes": (isotopes_figure, ("vapors",)), "combs": (combs_figure, ("two_modulators",)), "arms": (arms_figure, ("lines", "plan", "vapor")), "layout": (layout_figure, ("lines", "plan")), "power": (power_figure, ("lines", "plan")), "pumps": (pumps_figure, ("vapor",)), "ranking": (ranking_figure, ("vapor", "layouts", "plan")), "leftover": (leftover_figure, ("leftover", "mirrored", "leak")), "beside": (beside_figure, ("clouds",))}

if __name__ == "__main__":
    d = load(*FILES)
    for name, (draw, needs) in FIGURES.items():
        if (not sys.argv[1:] or name in sys.argv[1:]) and all(k in d for k in needs):
            draw(d)
    if not sys.argv[1:]:
        pages.sync_all(HERE, page_content())
