"""The figures of chapter 47 and the generated numbers of its pages, from the files in results/ that run.py writes.

Fig. 47.1 (images/fig1_iris.png): the launch through an iris, the field that three beams have at the end of the fiber, and the light outside LP01 against the radius of the iris.
Fig. 47.2 (images/fig2_centered.png): <n> of the clock pair for five fiber lengths with Gaussian beams and with an iris for every beam, and against the radius of the iris.
Fig. 47.3 (images/fig3_beside.png): the light in LP11 and the power lost from LP01 and from all modes against a displacement of the focus, a tilt of the beam and a displacement of the iris.
Fig. 47.4 (images/fig4_cooling.png): the center of the two cooling beams along the fiber, and <n> against the displacement of the focus.
Fig. 47.5 (images/fig5_images.png): the light at the end of the fiber for four phases of LP11, and the centers of the near and of the far field against this phase.
Fig. 47.6 (images/fig6_sets.png): <n> over the 32 likely sets of conditions with light in LP02, with an iris for every beam and with LP01 alone, and its rise against the light outside LP01.
Fig. V47.1 (images/figv1_modes.png): the light outside LP01 against the number of modes that the computation keeps.

The numbers that the pages quote are page_values(), written into their markers by core.pages.sync_all."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, HERE)
import numpy as np                                                 # noqa: E402
from matplotlib.lines import Line2D                                # noqa: E402
from matplotlib.patches import FancyArrowPatch, Polygon, Rectangle # noqa: E402
from scipy.integrate import trapezoid                              # noqa: E402
from scipy.interpolate import CubicSpline                          # noqa: E402
from scipy.special import j0, j1, jn_zeros, jv                     # noqa: E402
import config                                                      # noqa: E402
import run                                                         # noqa: E402
from core import curves, figures, launch as L, modes as M, optimize as O, pages, style, trap          # noqa: E402

IMAGES, RESULTS = os.path.join(HERE, "images"), os.path.join(HERE, "results")
FILES = ("optics", "centered", "displaced", "sets")
IRIS, GAUSS, OTHER = (style.OKABE_ITO[k] for k in ("blue", "vermilion", "bluish_green"))
A_UM, INSCRIBED_UM = trap.core_radius_um(), 24.5                   # the radius of the round core whose LP01 has the measured mode radius, and that of the inscribed circle of the fiber (docs/APPARATUS.md)


ALL_LAUNCHES = os.path.join(os.path.dirname(HERE), "24_tolerances", "results", "launches.json")


def load():
    d = {n: O.load(RESULTS, n + ".json") for n in FILES if os.path.exists(os.path.join(RESULTS, n + ".json"))}
    if os.path.exists(ALL_LAUNCHES):                               # the sets of chapter 24 averaged over all launches of the two cooling beams
        d["launches"] = np.array([r["n_window"] for r in O.load(os.path.dirname(ALL_LAUNCHES), "launches.json")["clouds"]["87 D2 clock, EOM"].values()])
    return d


def alone():
    """<n> of the same pair with every beam in LP01"""
    return next(r["n_window"] for r in O.load(os.path.join(os.path.dirname(HERE), "14_polarization", "results"), "equal.json")["rows"] if r["name"] == run.NAME and r["extinction_dB"] is None)


def on_axis(d):
    """the clouds behind the irises with the focus on the axis, for the five lengths, with the atoms of those beside it"""
    return [r for r in d["displaced"]["clouds"] if r["um"] == 0]


def average(rows):
    """the mean of <n> over the lengths and its standard error"""
    return float(np.mean([r["n_window"] for r in rows])), float(np.sqrt(np.sum([r["sem_window"] ** 2 for r in rows])) / len(rows))


def decimals(ax, *ticks):
    ax.set_yticks(ticks, ["%g" % t for t in ticks])
    ax.yaxis.set_minor_formatter(style.plt.NullFormatter())


def scheme(ax):
    """the beam, the iris, the lens and the end of the fiber, with the displacement of the focus and the tilt"""
    ax.set(xlim=(0, 10), ylim=(-3.3, 3.3), xticks=[], yticks=[])
    ax.axis("off")
    ax.add_patch(Polygon([(0.2, -2.0), (2.2, -2.0), (2.2, 2.0), (0.2, 2.0)], closed=True, fc=IRIS, alpha=0.16, lw=0))
    ax.add_patch(Polygon([(2.2, -1.3), (4.2, -1.3), (8.0, 0.0), (4.2, 1.3), (2.2, 1.3)], closed=True, fc=IRIS, alpha=0.30, lw=0))
    for s in (-1, 1):
        ax.add_patch(Rectangle((2.13, 1.3 if s > 0 else -2.7), 0.16, 1.4, fc=style.INK, lw=0))
    y = np.linspace(-2.0, 2.0, 60)
    bulge = 0.22 * (1 - (y / 2.0) ** 2)
    ax.fill_betweenx(y, 4.2 - bulge, 4.2 + bulge, fc=style.LIGHT, ec=style.INK, lw=0.8)
    ax.add_patch(Rectangle((8.0, 0.32), 1.9, 0.42, fc=style.LIGHT, ec=style.INK, lw=0.7))
    ax.add_patch(Rectangle((8.0, -0.74), 1.9, 0.42, fc=style.LIGHT, ec=style.INK, lw=0.7))
    say = lambda x, y, s, **k: ax.text(x, y, s, fontsize=style.TICK_PT, va="center", **{**dict(ha="center", color=style.INK), **k})
    say(1.1, 2.45, "beam", color=IRIS)
    say(2.21, -3.0, "iris")
    say(4.2, 2.45, "lens")
    say(8.95, -1.3, "core")
    ax.add_patch(FancyArrowPatch((4.2, -2.5), (8.0, -2.5), arrowstyle="<->", mutation_scale=7, lw=0.8, color=style.INK, shrinkA=0, shrinkB=0))
    say(6.1, -2.05, "%.0f mm" % run.FOCAL_MM)


def iris_figure(d):
    q = d["optics"]
    fig, (ax, bx, cx) = style.figure("two", 6.2, ncols=3)
    fig.subplots_adjust(left=0.01, right=0.985, bottom=0.19, top=0.84, wspace=0.42)
    scheme(ax)
    r, k = np.linspace(0, 1.55 * A_UM, 400), np.linspace(0, run.EDGE, 1501)
    through = trapezoid(j0(np.outer(r / A_UM, k)) * np.exp(-(k / run.RADIUS) ** 2) * k, k, axis=1)
    bx.axhline(0, color=style.FRAME, lw=0.6)
    bx.axvline(A_UM, color=style.FRAME, lw=0.8, ls=style.DOTTED)
    bx.text(A_UM + 0.8, 0.97, "wall", ha="left", va="center", fontsize=style.TEXT_MIN_PT)
    bx.plot(r[r <= A_UM], j0(trap.U01 * r[r <= A_UM] / A_UM), color=style.INK, lw=1.5)
    bx.plot(r, through / through[0], color=IRIS, lw=1.4, ls=style.DASHED)
    bx.plot(r, np.exp(-(r / run.GAUSSIAN_UM) ** 2), color=GAUSS, lw=1.2, ls=style.DASHDOT if hasattr(style, "DASHDOT") else "-.")
    bx.set(xlim=(0, r[-1]), ylim=(-0.2, 1.08), xlabel="distance from the axis (µm)", ylabel="field at the end of the fiber")
    x = q["iris_mm"] * np.array([s["size"] for s in q["sizes"]])
    cx.plot(x, [100 * s["outside"] for s in q["sizes"]], color=IRIS, lw=1.4, ls=style.DASHED)
    cx.axhline(100 * q["gaussian"]["outside"], color=GAUSS, lw=1.2, ls="-.")
    cx.set(xlim=(x[0], x[-1]), ylim=(0, 1.9), yticks=[0, 0.5, 1.0, 1.5], xlabel="radius of the iris (mm)", ylabel="light outside LP$_{01}$ (%)")
    for b, letter in ((bx, "b"), (cx, "c")):
        style.panel(b, letter, x=0.0, y=1.02)
    style.panel(ax, "a", x=0.04, y=1.02)
    fig.legend(handles=[Line2D([], [], color=style.INK, lw=1.5, label="LP$_{01}$"), Line2D([], [], color=IRIS, lw=1.4, ls=style.DASHED, label="through the iris"), Line2D([], [], color=GAUSS, lw=1.2, ls="-.", label="Gaussian beam")],
               loc="upper center", bbox_to_anchor=(0.66, 1.0), ncol=3, frameon=False, fontsize=style.TICK_PT, columnspacing=1.4, handlelength=2.2, handletextpad=0.5)
    figures.save(fig, IMAGES, "fig1_iris", [os.path.join(RESULTS, "optics.json")])


def centered_figure(d):
    q, best = d["centered"], alone()
    fig, (ax, bx) = style.figure("two", 6.4, ncols=2)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.175, top=0.85, wspace=0.26)
    x = np.array(q["lengths_mm"]) - q["lengths_mm"][0]
    for rows, color, marker in ((q["Gaussian"], GAUSS, "s"), (on_axis(d), IRIS, "o")):
        ax.errorbar(x, [r["n_window"] for r in rows], [r["sem_window"] for r in rows], ls="none", marker=marker, ms=4.5, color=color, elinewidth=0.9, zorder=3)
    ax.set(xlim=(-0.6, x[-1] + 0.6), xlabel="length of the fiber beyond 1.5 m (mm)", ylabel="⟨n⟩ from 7 to 10 ms")
    size = 100 * (np.array(q["sizes"]) - 1)
    for j in range(len(x)):
        n = np.array(q["estimates"])[:, j]
        curves.draw(bx, size, n, 0.02 * n, "minimum", color=IRIS, lw=1.0, alpha=0.8, marker="")
    n = [r["n_window"] for r in q["Gaussian"]]
    bx.axhspan(min(n), max(n), color=GAUSS, alpha=0.16, lw=0, zorder=0)
    bx.set(xlim=(size[0], size[-1]), xlabel="error of the radius of the iris (%)", ylabel="⟨n⟩, estimate")
    for a, letter in ((ax, "a"), (bx, "b")):
        a.set(yscale="log", ylim=(0.01, 0.12))
        a.axhline(best, color=style.INK, lw=0.9, ls=style.DOTTED)
        decimals(a, 0.01, 0.02, 0.05, 0.1)
        style.panel(a, letter, x=0.0, y=1.02)
    fig.legend(handles=[Line2D([], [], color=GAUSS, marker="s", ls="none", ms=4.5, label="Gaussian beams"), Line2D([], [], color=IRIS, marker="o", ls="none", ms=4.5, label="an iris for every beam"), Line2D([], [], color=style.INK, lw=0.9, ls=style.DOTTED, label="LP$_{01}$ alone")],
               loc="upper center", ncol=3, frameon=False, fontsize=style.TICK_PT, columnspacing=1.6, handletextpad=0.5)
    figures.save(fig, IMAGES, "fig2_centered", [os.path.join(RESULTS, f) for f in ("centered.json", "displaced.json")])


def beside_figure(d):
    q = d["optics"]
    fig, axes = style.figure("two", 5.6, ncols=3)
    fig.subplots_adjust(left=0.075, right=0.985, bottom=0.20, top=0.84, wspace=0.12)
    for ax, (name, key, label, marks) in zip(axes, (("focus", "um", "focus from the axis (µm)", [0, 1, 2, 3]), ("tilt", "mrad", "tilt of the beam (mrad)", [0, 1, 2]), ("iris", "mm", "iris from the beam (mm)", [0, 0.1, 0.2, 0.3]))):
        x, full = np.array([r[key] for r in q[name]]), q[name][0]["LP01"]
        fine = np.linspace(0, x[-1], 121)
        line = lambda v, **look: ax.plot(fine, 100 * CubicSpline(x, v, bc_type=((1, 0.0), "not-a-knot"))(fine), **look)          # each share is even in the error
        line([r["LP11"] for r in q[name]], color=IRIS, lw=1.5)
        line([1 - r["LP01"] / full for r in q[name]], color=OTHER, lw=1.3, ls=style.DASHED)
        line([1 - r["LP01"] / full * (1 - q[name][0]["outside"]) / (1 - r["outside"]) for r in q[name]], color=style.INK, lw=1.1, ls=style.DOTTED)
        ax.set(xlim=(0, x[-1]), ylim=(0, 3.6), yticks=[0, 1, 2, 3], xticks=marks, xlabel=label)
    axes[0].set_ylabel("share of the power (%)")
    for ax in axes[1:]:
        ax.tick_params(labelleft=False)
    for ax, letter in zip(axes, "abc"):
        style.panel(ax, letter, x=0.0, y=1.02)
    fig.legend(handles=[Line2D([], [], color=IRIS, lw=1.5, label="guided light in LP$_{11}$"), Line2D([], [], color=OTHER, lw=1.3, ls=style.DASHED, label="power lost from LP$_{01}$"), Line2D([], [], color=style.INK, lw=1.1, ls=style.DOTTED, label="power lost from all modes")], loc="upper center", ncol=3, frameon=False, fontsize=style.TICK_PT, handletextpad=0.5)
    figures.save(fig, IMAGES, "fig3_beside", [os.path.join(RESULTS, "optics.json")])


def centers(light, z=None):
    """the center of the light along x, um"""
    r, w = np.polynomial.legendre.leggauss(60)
    r, w = 0.5 * A_UM * (r + 1), 0.5 * A_UM * w
    phi = np.pi * (np.arange(48) + 0.5) / 48
    I = np.array([light.at(r, f) for f in phi])
    return float((I * r * r * w * np.cos(phi)[:, None]).sum() / (I * r * w).sum())


def cooling_figure(d):
    fig, (ax, bx) = style.figure("two", 6.6, ncols=2)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.17, top=0.86, wspace=0.26)
    z, c, length = np.linspace(0.0, 12.0, 301), L.launched(run.EDGE, run.RADIUS, 1.0), run.LENGTHS_MM[0]
    ax.axvspan(run.BELOW_MM - run.RMS_MM, run.BELOW_MM + run.RMS_MM, color=style.LIGHT, alpha=0.4, lw=0, zorder=0)
    ax.axhline(0, color=style.FRAME, lw=0.6)
    ax.plot(z, [centers(L.Light(c, length - v)) for v in z], color=style.INK, lw=1.4, label="forward beam")
    ax.plot(z, [centers(L.Light(c, length + v)) for v in z], color=IRIS, lw=1.4, ls=style.DASHED, label="returned, cat's eye")
    ax.plot(z, [centers(L.Light(c, length + v, inverted=True)) for v in z], color=GAUSS, lw=1.2, ls="-.", label="returned, flat mirror")
    ax.set(xlim=(0, 12), ylim=(-1.35, 1.35), xlabel="depth in the fiber (mm)", ylabel="center of the light (µm)")
    ax.text(run.BELOW_MM, -1.2, "atoms", ha="center", va="center", fontsize=style.TICK_PT, color=style.MUTED)
    files = ["optics.json"]
    if "displaced" in d:
        files = ["displaced.json"]
        q = d["displaced"]
        start = next(r for r in q["rows"] if r["um"] == 0)
        for image, color, ls, marker in ((run.IMAGES[0], IRIS, style.DASHED, "o"), (run.IMAGES[1], GAUSS, "-.", "s")):
            rows = [start] + [r for r in q["rows"] if r["image"] == image and r["um"] > 0]
            x, n = np.array([r["um"] for r in rows]), np.array([r["estimates"] for r in rows])
            bx.fill_between(x, n.min(1), n.max(1), color=color, alpha=0.14, lw=0)
            curves.draw(bx, x, n.mean(1), 0.02 * n.mean(1), "rising", color=color, ls=ls, lw=1.4, marker="")
        for i, length in enumerate(run.LENGTHS_MM):
            rows = [r for r in q["clouds"] if r["length_mm"] == length]
            bx.errorbar([r["um"] + 0.03 * (i - 2) for r in rows], [r["n_window"] for r in rows], [r["sem_window"] for r in rows], ls="none", marker="o", ms=3.8, color=IRIS, elinewidth=0.9, zorder=3)
        bx.axhline(alone(), color=style.INK, lw=0.9, ls=style.DOTTED)
    bx.set(yscale="log", xlim=(-0.1, 3.1), ylim=(0.01, 0.12), xlabel="focus from the axis (µm)", ylabel="⟨n⟩ from 7 to 10 ms")
    decimals(bx, 0.01, 0.02, 0.05, 0.1)
    for a, letter in ((ax, "a"), (bx, "b")):
        style.panel(a, letter, x=0.0, y=1.02)
    fig.legend(handles=[Line2D([], [], color=style.INK, lw=1.4, label="forward beam"), Line2D([], [], color=IRIS, lw=1.4, ls=style.DASHED, label="returned by a cat's eye"), Line2D([], [], color=GAUSS, lw=1.2, ls="-.", label="returned by a flat mirror")],
               loc="upper center", ncol=3, frameon=False, fontsize=style.TICK_PT, columnspacing=1.6, handletextpad=0.5)
    figures.save(fig, IMAGES, "fig4_cooling", [os.path.join(RESULTS, f) for f in files])


SHOWN = 0.01                                                       # the share in LP11 of Fig. 47.5


def two_modes(share, phase, way_mm=0.0):
    """LP01 with this share of the power in LP11 along x, at this phase of LP11 against LP01, after a further way in the fiber"""
    c = np.zeros((2, 1), complex)
    c[0, 0], c[1, 0] = np.sqrt(1 - share), np.sqrt(share) * np.exp(1j * phase)
    return L.Light(c, way_mm)


def center_amplitudes(share):
    """the largest distances of the center from the axis: that of the near field (um), and that of the far field (mrad). The first follows the cosine of the phase between the two modes, the second its sine"""
    u0, u1, k = trap.U01, jn_zeros(1, 1)[0], 2 * np.pi / 0.78024          # 1/um
    x = np.linspace(0, 1, 4001)
    moment = A_UM * trapezoid(x ** 2 * j0(u0 * x) * j1(u1 * x), x) / np.sqrt(0.5) / abs(j1(u0)) / abs(jv(2, u1)) / np.sqrt(0.5) / np.sqrt(2)          # <LP01| x |LP11>
    return 2 * np.sqrt(share * (1 - share)) * moment, 1e3 * 2 * np.sqrt(share * (1 - share)) * moment * (u1 ** 2 - u0 ** 2) / (2 * A_UM ** 2) / k


def images_figure(d):
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, 6.0 * style.CM))
    grid = np.linspace(-A_UM, A_UM, 161)
    X, Y = np.meshgrid(grid, grid)
    r, phi = np.hypot(X, Y), np.arctan2(Y, X)
    for i, (turn, said) in enumerate(((0.0, "0"), (0.5, "π/2"), (1.0, "π"), (1.5, "3π/2"))):
        ax = fig.add_axes([0.03 + 0.118 * i, 0.36, 0.11, 0.33])
        ax.imshow(np.where(r < A_UM, two_modes(SHOWN, turn * np.pi).at(r, phi), 0.0), origin="lower", extent=(-A_UM, A_UM, -A_UM, A_UM), cmap="inferno", vmin=0, vmax=1.3)
        ax.axvline(0, color="white", lw=0.6)
        ax.set(xticks=[], yticks=[])
        ax.axis("off")
        ax.set_title(said, fontsize=style.TICK_PT, pad=3)
        if i == 0:
            style.panel(ax, "a", x=0.0, y=1.22)
        else:
            ax.set_gid("decoration")
    fig.text(0.03 + 0.118 * 2 - 0.004, 0.24, "phase between LP$_{11}$ and LP$_{01}$", ha="center", va="center", fontsize=style.TICK_PT)
    bx = fig.add_axes([0.60, 0.19, 0.31, 0.65])
    f, (near, far) = np.linspace(0, 2, 201), center_amplitudes(SHOWN)
    bx.axhline(0, color=style.FRAME, lw=0.6)
    bx.plot(f, near * np.cos(np.pi * f), color=IRIS, lw=1.5)
    bx.plot(f, near * np.sin(np.pi * f), color=GAUSS, lw=1.4, ls=style.DASHED)
    bx.set(xlim=(0, 2), ylim=(-2.4, 2.4), xlabel="phase between LP$_{11}$ and LP$_{01}$ (π)", ylabel="center of the near field (µm)")
    other = bx.secondary_yaxis("right", functions=(lambda v: v * far / near, lambda v: v * near / far))
    other.set_ylabel("center of the far field (mrad)")
    bx.text(0.10, near + 0.25, "near", color=IRIS, fontsize=style.TICK_PT, ha="left", va="center")
    bx.text(0.62, near + 0.25, "far", color=GAUSS, fontsize=style.TICK_PT, ha="left", va="center")
    style.panel(bx, "b", x=0.0, y=1.02)
    figures.save(fig, IMAGES, "fig5_images", [os.path.join(RESULTS, "optics.json")])


def sets_figure(d):
    """(a) the share of the 32 sets of conditions below a value of <n>, with the light in LP02 of chapter 24, behind irises of fixed size and with LP01 alone, and (b) <n> over that of LP01 alone against the light outside LP01"""
    rows = d["sets"]["rows"]
    fig, (ax, bx) = style.figure("two", 6.6, ncols=2)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.17, top=0.85, wspace=0.27)
    cases = ((GAUSS, "s", "up to 3 percent in LP₀₂, best launch", [r["before"] for r in rows], [100 * r["before"]["share"] for r in rows]), (IRIS, "o", "irises of fixed size", [r["iris"] for r in rows], [100 * r["outside"] for r in rows]))
    steps = lambda n: (np.append(min(n), np.sort(n)), np.arange(len(n) + 1) / len(n))
    ax.plot(*steps([r["alone"]["n_window"] for r in rows]), color=style.INK, lw=1.1, ls=style.DOTTED, drawstyle="steps-post")
    if "launches" in d:
        ax.plot(*steps(d["launches"]), color=GAUSS, lw=1.3, ls=style.DASHED, drawstyle="steps-post")
    for color, marker, _, got, outside in cases:
        ax.plot(*steps([q["n_window"] for q in got]), color=color, lw=2.0, drawstyle="steps-post")
        ratio = np.array([q["n_window"] / r["alone"]["n_window"] for q, r in zip(got, rows)])
        error = ratio * np.array([np.hypot(q["sem_window"] / q["n_window"], r["alone"]["sem_window"] / r["alone"]["n_window"]) for q, r in zip(got, rows)])
        bx.errorbar(outside, ratio, yerr=error, ls="none", marker=marker, ms=4.0, color=color, elinewidth=0.7, alpha=0.85)
    ax.set(xscale="log", xlim=(0.02, 0.25), ylim=(0, 1), xlabel="⟨n⟩ from 7 to 10 ms", ylabel="share of the sets below")
    ax.set_xticks([0.02, 0.05, 0.1, 0.2], ["0.02", "0.05", "0.1", "0.2"])
    ax.xaxis.set_minor_formatter(style.plt.NullFormatter())
    bx.axhline(1, color=style.INK, lw=0.9, ls=style.DOTTED)
    bx.set(xlim=(0, 3), ylim=(0.5, 2.5), xlabel="light outside LP₀₁ (%)", ylabel="⟨n⟩ over that in LP₀₁ alone")
    for a, letter in ((ax, "a"), (bx, "b")):
        style.panel(a, letter, x=0.0, y=1.045)
    handles = [Line2D([], [], color=c, marker=m, lw=2.0, ms=4.5, label=label) for c, m, label, *_ in cases]
    fig.legend(handles=handles[:1] + [Line2D([], [], color=GAUSS, lw=1.3, ls=style.DASHED, label="the same, all launches")] + handles[1:] + [Line2D([], [], color=style.INK, lw=1.1, ls=style.DOTTED, label="LP₀₁ alone")],
               loc="upper center", ncol=4, frameon=False, fontsize=style.TICK_PT, columnspacing=1.6, handletextpad=0.5)
    figures.save(fig, IMAGES, "fig6_sets", [os.path.join(RESULTS, "sets.json")] + [ALL_LAUNCHES] * ("launches" in d))


def modes_figure(d):
    """the light outside LP01 against the number of modes that the computation keeps"""
    fig, ax = style.figure("one", 6.6)
    fig.subplots_adjust(left=0.17, right=0.97, bottom=0.18, top=0.88)
    rows = d["optics"]["kept"]
    for key, color, marker, label in (("gaussian", GAUSS, "s", "Gaussian beam"), ("lattice", OTHER, "^", "lattice, iris"), ("iris", IRIS, "o", "cooling, iris")):
        ax.plot([r["modes"] for r in rows], [100 * r[key] for r in rows], color=color, marker=marker, ms=4, lw=1.2, label=label)
    ax.axvline(L.MODES, color=style.MUTED, lw=0.9, ls=style.DOTTED)
    ax.set(xscale="log", yscale="log", xlim=(3.5, 190), ylim=(0.05, 3), xlabel="modes LP$_{0m}$ kept", ylabel="light outside LP$_{01}$ (%)")
    ax.set_xticks([4, 8, 16, 40, 160], ["4", "8", "16", "40", "160"])
    ax.xaxis.set_minor_formatter(style.plt.NullFormatter())
    decimals(ax, 0.05, 0.1, 0.2, 0.5, 1, 2)
    fig.legend(loc="upper center", frameon=False, fontsize=style.TICK_PT, ncol=3, columnspacing=1.0, handletextpad=0.4)
    figures.save(fig, IMAGES, "figv1_modes", [os.path.join(RESULTS, "optics.json")])


FIGURES = {"fig6_sets": (sets_figure, ("sets",)), "figv1_modes": (modes_figure, ("optics",)), "fig1_iris": (iris_figure, ("optics",)), "fig2_centered": (centered_figure, ("centered", "displaced")), "fig3_beside": (beside_figure, ("optics",)), "fig4_cooling": (cooling_figure, ("optics",)), "fig5_images": (images_figure, ("optics",))}



def page_values(d):
    """the numbers that the pages quote"""
    plain, percent = pages.plain, lambda v, digits=1: "%.*f" % (digits, 100 * v)
    q = d["optics"]
    at = lambda name, key, x: next(r for r in q[name] if abs(r[key] - x) < 1e-6)
    beat = lambda l, m: 1e3 * 4 * np.pi * 2e9 * np.pi / 780.24 * (1e-6 * A_UM) ** 2 / (jn_zeros(l, m)[-1] ** 2 - trap.U01 ** 2)
    size3 = [np.interp(s, [r["size"] for r in q["sizes"]], [r["outside"] for r in q["sizes"]]) for s in (0.97, 1.03)]
    at_size = lambda s: min(q["sizes"], key=lambda r: abs(r["size"] - s))
    same = lambda name, key: float(np.interp(np.sqrt(at("focus", "um", 1.0)["LP11"]), [np.sqrt(r["LP11"]) for r in q[name]], [r[key] for r in q[name]]))          # the error that puts as much light into LP11 as a focus 1 um from the axis
    near, far = center_amplitudes(at("focus", "um", 1.0)["LP11"])
    X, Theta = (v / (2 * np.sqrt(0.01 * 0.99)) for v in center_amplitudes(0.01))
    kept = {r["modes"]: r for r in q["kept"]}
    lost = [1 - r["LP01"] / q["focus"][0]["LP01"] for r in q["focus"]]
    blind = float(np.interp(0.1, np.sqrt(np.maximum(lost, 0)), [r["um"] for r in q["focus"]]))          # the displacement that takes one percent of the power from LP01
    um, core = (np.array([r[k] for r in q["scan"]]) for k in ("um", "core"))
    core = core / core[0]
    half, wide = float(np.interp(-0.5, -core, um)), q["width"][-1]
    half_error, width_error = 0.01 / abs(np.interp(half, um, np.gradient(core, um))), 0.01 * wide["rms"] ** 2 / wide["mrad"]          # um and mrad, for readings within one percent
    left = 2 * (half_error ** 2 * at("focus", "um", 1.0)["LP11"] + width_error ** 2 * at("tilt", "mrad", 1.0)["LP11"])
    wrong = lambda e: percent(max(r["outside"] for r in q["mode"] if abs(abs(r["error"]) - e) < 1e-9), 2)          # a mode wider or narrower by this part than that of the iris
    v = dict(narrow_02=percent(next(r["LP02"] for r in q["aperture"] if r["radii"] == 1.5), 2), core_um="%.1f" % A_UM, mode_um="%g" % config.MODE_RADIUS_UM, mode3_other=wrong(0.03), mode6_other=wrong(0.06), iris_inscribed="%.1f" % (q["iris_mm"] * A_UM / INSCRIBED_UM), left_11=percent(left), all_um="%.1f" % np.interp(-0.99, -core, um), half_um="%.0f" % half, half_error="%.1f" % half_error, width_0="%.0f" % q["width"][0]["rms"], width_tilt="%.0f" % wide["mrad"], width_1="%.0f" % wide["rms"],
             width_error="%.1f" % width_error, alone=plain(alone()), gauss_um="%g" % run.GAUSSIAN_UM, focal="%g" % run.FOCAL_MM, beam_mm="%.1f" % q["beam_mm"], iris_mm="%.2f" % q["iris_mm"], lattice_iris_mm="%.1f" % q["lattice_iris_mm"], lattice_beam_mm="%.1f" % q["lattice_beam_mm"],
             iris_other=percent(at("sizes", "size", 1.0)["outside"], 2), gauss_other=percent(q["gaussian"]["outside"]), large_other=percent(size3[1], 2), large_02=percent(at_size(1.03)["LP02"], 2), iris_power=percent(at("sizes", "size", 1.0)["LP01"], 0), gauss_power=percent(q["gaussian"]["LP01"], 0),
             lattice_power=percent(q["lattice"]["LP01"], 0), lattice_other=percent(q["lattice"]["outside"], 2), focus1_11=percent(at("focus", "um", 1.0)["LP11"], 2), over_02="%.0f" % (at("focus", "um", 1.0)["LP11"] / at("focus", "um", 1.0)["LP02"]),
             tilt_same="%.1f" % same("tilt", "mrad"), offset_same="%.2f" % same("iris", "mm"), focus1_lost=percent(1 - at("focus", "um", 1.0)["LP01"] / q["focus"][0]["LP01"]), beat_11="%.1f" % beat(1, 1), beat_02="%.1f" % beat(0, 2), half_11="%.1f" % (0.5 * beat(1, 1)),
             blind_um="%.1f" % blind, blind_11=percent(np.interp(blind, [r["um"] for r in q["focus"]], [r["LP11"] for r in q["focus"]])), shown="%.0f" % (100 * SHOWN), X="%.1f" % X, Theta="%.1f" % Theta, near1="%.1f" % near, far1="%.1f" % far, iris_8=percent(kept[8]["iris"], 2), gauss_8=percent(kept[8]["gaussian"]), most_modes="%d" % max(kept), rings="%d" % L.RINGS, sectors="%d" % L.SECTORS,
             loss_11="%.1f" % (jn_zeros(1, 1)[0] / trap.U01) ** 2, loss_02="%.1f" % (jn_zeros(0, 2)[1] / trap.U01) ** 2, loss_08="%.0f" % (jn_zeros(0, 8)[7] / trap.U01) ** 2)
    if "centered" in d:
        c = d["centered"]
        n = [r["n_window"] for r in c["Gaussian"]]
        P0 = {kind: [100 * r["P0"] for r in c[kind]] for kind in ("iris", "Gaussian")}
        v.update(iris_above="%.1f" % (100 - np.mean(P0["iris"])), gauss_above_low="%.1f" % (100 - max(P0["Gaussian"])), gauss_above_high="%.1f" % (100 - min(P0["Gaussian"])), gauss_low=plain(min(n)), gauss_high=plain(max(n)), gauss_mean="%.3f ± %.3f" % average(c["Gaussian"]))
        near = [r["held"]["n_window"] for r in O.load(os.path.join(os.path.dirname(HERE), "19_guided_mode", "results"), "launch.json")["clouds"][run.NAME]["beams"]]          # Gaussian beams in fibers near 100 mm
        v.update(near_low=plain(min(near)), near_high=plain(max(near)))
        n = np.array(c["estimates"])
        rise = np.array(c["more_modes"]) / n[c["sizes"].index(1.0)] - 1
        v.update(size3_small=plain(float(np.max(c["more_sizes"][0]))), size3_large=plain(float(np.max(c["more_sizes"][1]))), without_large=plain(float(np.max(c["without_02"][1]))), more_low=percent(rise.min(), 0), more_high=percent(rise.max(), 0), same_distances="%.4f ± %.4f" % average(c["iris"]), hot_mm="%g" % c["iris"][-1]["length_mm"], hot_cloud="%.3f ± %.3f" % (c["iris"][-1]["n_window"], c["iris"][-1]["sem_window"]))
    if "displaced" in d:
        s = d["displaced"]
        v.update(iris_mean="%.4f ± %.4f" % average(on_axis(d)), same_places="%.4f ± %.4f" % average(on_axis(d)))
        for um, key in ((0.0, "iris"), (1.0, "one"), (2.0, "two")):
            n = [r["n_window"] for r in s["clouds"] if r["um"] == um]
            v.update({key + "_low": plain(min(n)), key + "_high": plain(max(n))})
        for r in s["rows"]:
            key = "est%g_%s" % (r["um"], "same" if r["image"] == run.IMAGES[0] else "opposite")
            v.update({key + "_low": plain(min(r["estimates"])), key + "_high": plain(max(r["estimates"])), key + "_mean": plain(float(np.mean(r["estimates"])))})
        n, b = s["tests"], next(r["estimates"] for r in s["rows"] if (r["um"], r["image"]) == (s["tests"]["um"], run.IMAGES[0]))
        v.update(equal_low=plain(min(n["equal"])), equal_high=plain(max(n["equal"])), deeper_mm="%.1f" % n["deeper_mm"], deeper_gain=percent(1 - np.mean(n["deeper"]) / np.mean(b), 0))
        alike = n["equal_cloud"]                                      # both cooling beams with the profile of the forward one, in trajectories
        v.update(alike_mm="%g" % alike["length_mm"], alike_cloud="%.4f ± %.4f" % (alike["n_window"], alike["sem_window"]), alike_own=plain(s["clouds"][-1]["n_window"]))          # the last cloud has the same length and displacement
    if "sets" in d:                                                # the likely sets of conditions: the medians with their errors from sets picked again at random, and the range of 68 percent
        rows, pick = d["sets"]["rows"], np.random.default_rng(47).integers(0, len(d["sets"]["rows"]), (4000, len(d["sets"]["rows"])))
        for key, n in (("iris", [r["iris"]["n_window"] for r in rows]), ("alone", [r["alone"]["n_window"] for r in rows]), ("before", [r["before"]["n_window"] for r in rows])):
            n = np.array(n)
            v.update({"sets_" + key: plain(np.median(n)), "sets_%s_err" % key: "%.3f" % np.std(np.median(n[pick], axis=1)), "sets_%s_from" % key: plain(np.quantile(n, 0.16)), "sets_%s_to" % key: plain(np.quantile(n, 0.84))})
        gain = np.array([r["iris"]["n_window"] / r["before"]["n_window"] for r in rows])
        v.update(sets_lower="%d" % sum(gain < 1), sets_count="%d" % len(rows), sets_out_low="%.2f" % (100 * min(r["outside"] for r in rows)), sets_out_high="%.2f" % (100 * max(r["outside"] for r in rows)),
                 sets_over="%.0f" % (100 * (np.median([r["iris"]["n_window"] / r["alone"]["n_window"] for r in rows]) - 1)))
        if "launches" in d:
            v.update(sets_all=plain(np.median(d["launches"])), sets_all_gain="%.1f" % (np.median(d["launches"]) / np.median([r["iris"]["n_window"] for r in rows])))
    return v


def page_content():
    d = load()
    values = page_values(d)
    contents = lambda page: pages.contents_block(os.path.join(HERE, page))
    return pages.restrict(HERE, {"README.md": (dict(nav=pages.nav_block(HERE, "README.md")), values),
                                 "APPENDIX.md": (dict(nav=pages.nav_block(HERE, "APPENDIX.md"), contents=contents("APPENDIX.md")), values),
                                 "VALIDATION.md": (dict(nav=pages.nav_block(HERE, "VALIDATION.md"), contents=contents("VALIDATION.md")), values)})


if __name__ == "__main__":
    if sys.argv[1:] == ["check"]:                                  # for checks.py
        from core import chapter
        from core.checks import finish
        chapter.refinement(HERE, page_content())
        finish()
        sys.exit()
    d = load()
    for name, (draw, needs) in FIGURES.items():
        if name in sys.argv[1:] or (not sys.argv[1:] and all(n in d for n in needs)):
            draw(d)
    if not sys.argv[1:]:
        pages.sync_all(HERE, page_content())
