"""Maps of a cloud over the wavelength and the power of the lattice (chapters 28 and 29), from the rows that chapters/28_lattice_map/run.py writes."""
import numpy as np
from matplotlib.lines import Line2D
from matplotlib.tri import LinearTriInterpolator, Triangulation
from scipy.interpolate import RBFInterpolator

import config
from . import polarizability as PZ, style, trap

OCCUPATION, SHARE = (0.005, 0.3), (0.0, 1.0)                       # the ranges of the colors
LABELS_NM = 960.0                                                  # where the contours carry their numbers


def best(q):
    return q["clouds"][q["low"]]


def share(q):
    """the part of the thermal atoms in the core that ends trapped in the axial ground level: the atoms that the cloud follows, bound and inside the cut, less those lost"""
    s = best(q)
    return q["followed"] * (1 - s["lost_10ms"]) * s["P0"]


def surface(rows, value, error, n=160):
    """a smooth surface through value(row) of the lattices computed, over the wavelength and the logarithm of the power, on a fine grid: wavelengths, powers and values. It is the thin plate
    that leaves deviations of the size error, the statistical one of the clouds, and it ends at the outer lattices"""
    x = np.array([[q["wavelength_nm"] / 100.0, np.log(q["power_W"])] for q in rows])
    z = np.array([value(q) for q in rows])
    X, Y = np.meshgrid(np.linspace(x[:, 0].min(), x[:, 0].max(), n), np.linspace(x[:, 1].min(), x[:, 1].max(), n))
    for smooth in np.geomspace(1.0, 1e-4, 17):                     # from the stiffest plate to one through every point
        f = RBFInterpolator(x, z, kernel="thin_plate_spline", smoothing=smooth)
        if np.sqrt(np.mean((f(x) - z) ** 2)) <= error:
            break
    inside = LinearTriInterpolator(Triangulation(*x.T), z)(X, Y)
    return 100.0 * X, np.exp(Y), np.ma.masked_array(f(np.column_stack([X.ravel(), Y.ravel()])).reshape(X.shape), np.ma.getmaskarray(inside))


def label_places(lines, X, Y, Z):
    """where the contours carry their numbers: on each line the point nearest to LABELS_NM that is far enough from the frame and from the edge of the map"""
    held = ~np.ma.getmaskarray(Z)

    def inside(x, y):
        i, j = np.abs(np.log(Y[:, 0] / y)).argmin(), np.abs(X[0] - x).argmin()
        near = held[max(i - 9, 0):i + 10, max(j - 14, 0):j + 15]
        return bool(near.all() and near.size == 19 * 29)
    return [min(points, key=lambda q: abs(q[0] - LABELS_NM)) for points in ([q for q in line if inside(*q)] for level in lines.allsegs for line in level) if points]


def draw_map(ax, rows, what):
    """one map: colors, contours, the lattices computed, the lattice of the study and the best lattice"""
    if what == "n":
        X, Y, Z = surface(rows, lambda q: np.log10(best(q)["n_window"]), 0.02)
        mesh = ax.pcolormesh(X, Y, Z, cmap="viridis", vmin=np.log10(OCCUPATION[0]), vmax=np.log10(OCCUPATION[1]), shading="gouraud", rasterized=True)
        lines = ax.contour(X, Y, 10 ** Z, levels=(0.01, 0.02, 0.05, 0.1), colors="white", linewidths=0.8)
        low = min(rows, key=lambda q: best(q)["n_window"])
    else:
        X, Y, Z = surface(rows, share, 0.01)
        mesh = ax.pcolormesh(X, Y, Z, cmap="cividis", vmin=SHARE[0], vmax=SHARE[1], shading="gouraud", rasterized=True)
        lines = ax.contour(X, Y, Z, levels=(0.2, 0.4, 0.6, 0.8), colors="white", linewidths=0.8)
        low = max(rows, key=share)
    ax.plot([q["wavelength_nm"] for q in rows], [q["power_W"] for q in rows], ls="none", marker=".", ms=3.0, color="white", mew=0)
    nm = np.linspace(810.0, 1064.0, 60)
    ax.plot(nm, [config.TRAP_POWER_W * PZ.at(config.TRAP_WAVELENGTH_NM).S / PZ.at(v).S for v in nm], color=style.OKABE_ITO["vermilion"], lw=1.1, ls=style.DASHED)
    ax.plot([config.TRAP_WAVELENGTH_NM], [config.TRAP_POWER_W], marker="o", ms=6.0, mfc="none", mec=style.OKABE_ITO["vermilion"], mew=1.3, ls="none", clip_on=False, zorder=6)
    ax.plot([low["wavelength_nm"]], [low["power_W"]], marker="*", ms=8.0, mfc="white", mec=style.INK, mew=0.6, ls="none", clip_on=False, zorder=6)
    ax.set(yscale="log", xlim=(810, 1064), ylim=(0.0625, 2.0))
    ax.set_xticks([850, 900, 950, 1000, 1050])
    ax.set_yticks([0.1, 0.2, 0.5, 1, 2], ["0.1", "0.2", "0.5", "1", "2"])
    ax.yaxis.set_minor_formatter(style.plt.NullFormatter())
    ax.set_autoscale_on(False)
    at = label_places(lines, X, Y, Z)
    if at:
        ax.clabel(lines, fmt="%g", fontsize=style.TEXT_MIN_PT, manual=at)
    return mesh


def key(fig, **place):
    fig.legend(handles=[Line2D([], [], color=style.OKABE_ITO["vermilion"], lw=1.1, ls=style.DASHED, label="depth of the study, %.0f µK" % trap.depth_uK()),
                        Line2D([], [], marker="o", ms=6.0, mfc="none", mec=style.OKABE_ITO["vermilion"], mew=1.3, ls="none", label="lattice of the study"),
                        Line2D([], [], marker="*", ms=8.0, mfc="white", mec=style.INK, mew=0.6, ls="none", label="best lattice")], frameon=False, fontsize=style.TICK_PT, columnspacing=1.8, handlelength=2.4, **place)


def bar(fig, mesh, what, **place):
    """the scale of the colors of a map"""
    b = fig.colorbar(mesh, **place)
    if what == "n":
        ticks = (0.005, 0.01, 0.02, 0.05, 0.1, 0.3)
        b.set_ticks(np.log10(ticks), labels=["%g" % t for t in ticks])
        b.set_label("⟨n⟩ from 7 to 10 ms")
    else:
        b.set_label("atoms in the ground level")
    b.ax.set_gid("decoration")


def grid(clouds, names, titles, height_cm=11.4):
    """the maps of several clouds, of <n> above and of the share of the atoms of the core that end in the axial ground level below. clouds gives the rows of each name"""
    fig, axs = style.figure("two", height_cm, nrows=2, ncols=len(names), sharex=True, sharey=True, squeeze=False)
    fig.subplots_adjust(left=0.07, right=0.90, bottom=0.095, top=0.885 if len(names) < 4 else 0.85, wspace=0.08, hspace=0.12)
    for i, what in enumerate(("n", "share")):
        for j, name in enumerate(names):
            ax = axs[i, j]
            mesh = draw_map(ax, clouds[name], what)
            if i == 0:
                ax.set_title(titles[name] if len(names) < 4 else titles[name].replace(", ", "\n"), fontsize=style.LABEL_PT, pad=4)
            else:
                ax.set_xlabel("wavelength of the lattice (nm)" if len(names) < 4 else "wavelength (nm)")
            if len(names) > 3:
                ax.set_xticks([850, 950, 1050])
            style.panel(ax, "abcdefgh"[i * len(names) + j], x=-0.02 if j else -0.10, y=1.01)
        axs[i, 0].set_ylabel("power of each beam (W)")
        place = axs[i, -1].get_position()
        bar(fig, mesh, what, cax=fig.add_axes([0.915, place.y0, 0.013, place.height]))
    key(fig, loc="upper center", ncol=3)
    return fig
