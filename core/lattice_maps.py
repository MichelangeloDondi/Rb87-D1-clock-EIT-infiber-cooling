"""The schemes of the study in other lattices, from the rows that chapters/28_lattice_map/run.py writes: curves against the depth and the wavelength, and maps over the wavelength and the power (chapters 28 and 29)."""
import os

import numpy as np
from matplotlib.lines import Line2D
from matplotlib.tri import LinearTriInterpolator, Triangulation
from scipy.interpolate import RBFInterpolator

import config
from . import curves, optimize as O, polarizability as PZ, style, trap

OCCUPATION, SHARE = (0.0035, 0.03), (0.0, 1.0)                       # the ranges of the colors
LABELS_NM = 960.0                                                  # where the contours carry their numbers


STUDY_NM, STUDY_W = 1064.0, 0.5
BLUE, RED, GREEN = style.OKABE_ITO["blue"], style.OKABE_ITO["vermilion"], style.OKABE_ITO["bluish_green"]
# scheme: its column, its name within the column and its look. The color tells the pair, and the line and the filling tell the light
SCHEMES = {"D2 clock, EOM": ("D2", "clock pair, EOM", dict(color=BLUE, marker="s", ls="-")), "D2 stretched, EOM": ("D2", "stretched pair, EOM", dict(color=RED, marker="o", ls="-")),
           "D2 clock, AOMs": ("D2", "clock pair, AOMs", dict(color=BLUE, marker="s", ls=style.DASHED, mfc="white")), "D2 stretched, AOMs": ("D2", "stretched pair, AOMs", dict(color=RED, marker="o", ls=style.DASHED, mfc="white")),
           "D1 clock, EOM": ("D1", "clock pair, EOM", dict(color=BLUE, marker="s", ls="-")), "D1 stretched, EOM": ("D1", "stretched pair, EOM", dict(color=RED, marker="o", ls="-")),
           "pulses, |1,-1>": ("pulses", "|1,−1⟩", dict(color=style.INK, marker="^", ls="-")), "pulses, |1,0>": ("pulses", "|1,0⟩", dict(color=GREEN, marker="D", ls=style.DASHED, mfc="white"))}
COLUMNS = {"D2": "EIT cooling, D2 line", "D1": "EIT cooling, D1 line", "pulses": "Raman pulses"}
FACTOR = 1.5                                                       # the rise of <n> that gives the tolerance


def series(path, name, held):
    """the rows of a scheme in the folder path with the light optimized in each lattice, or with the tones of the study held. The lattice of the study, with its searched light, belongs to both"""
    file = "pulses.json" if name.startswith("pulses") else "held.json" if held else "equal.json"
    rows = [q for q in O.load(path, file)["rows"] if q["name"] == name and q["held"] == held] if os.path.exists(os.path.join(path, file)) else []
    if held and rows:
        rows += [q for q in series(path, name, False) if (q["wavelength_nm"], q["power_W"]) == (STUDY_NM, STUDY_W)]
    return rows


def against_depth(rows):
    """(depth over that of the study, <n>, its error) at the wavelength of the study"""
    return np.array(sorted((r["power_W"] / STUDY_W, r["n_window"], r["sem_window"]) for r in rows if r["wavelength_nm"] == STUDY_NM)).T


def against_wavelength(rows):
    """(wavelength in nm, <n>, its error) at the depth of the study"""
    U = trap.depth_uK(STUDY_W)
    return np.array(sorted((r["wavelength_nm"], r["n_window"], r["sem_window"]) for r in rows if abs(r["depth_uK"] / U - 1) < 0.02)).T


def tolerated(path, name, factor=FACTOR):
    """the depths, over that of the study, between which <n> with the tones held stays below factor times its value there, from the smooth curve, and whether each end lies beyond the lattices computed"""
    x, n, e = against_depth(series(path, name, True))
    cx, cy = curves.fit(x, n, e, "minimum", True, True)[:2]
    limit = factor * np.interp(1.0, cx, cy)
    below, above = [q for q, v in zip(cx, cy) if q < 1 and v > limit], [q for q, v in zip(cx, cy) if q > 1 and v > limit]
    return (max(below) if below else x[0]), (min(above) if above else x[-1]), not below, not above


def tolerance_bars(ax, path, names, size=style.TICK_PT):
    """the depths, over that of the study, between which <n> of each scheme with its light held stays below FACTOR times its value there, as horizontal bars. An arrow marks an end beyond the depths computed"""
    for y, name in enumerate(names):
        low, high, open_low, open_high = tolerated(path, name)
        column, said, look = SCHEMES[name]
        ax.plot([low, high], [y, y], color=look["color"], lw=5.0, solid_capstyle="butt", alpha=0.85 if look["ls"] == "-" else 0.45)
        for x, beyond, m in ((low, open_low, "<"), (high, open_high, ">")):
            if beyond:
                ax.plot([x], [y], marker=m, ms=5.0, color=look["color"], ls="none")
        ax.text(-0.02, y, "%s, %s" % (dict(D2="D2 line", D1="D1 line", pulses="pulses")[column], said), transform=ax.get_yaxis_transform(), ha="right", va="center", fontsize=size)
    ax.axvline(1.0, color=style.LIGHT, lw=0.8, zorder=0)
    ax.set(xscale="log", xlim=(0.57, 1.58), ylim=(len(names) - 0.4, -0.6), yticks=[])
    ax.set_xticks([0.6, 0.8, 1.0, 1.25, 1.5], ["0.6", "0.8", "1", "1.25", "1.5"])
    ax.xaxis.set_minor_locator(style.plt.NullLocator())
    ax.spines["left"].set_visible(False)


def columns(path, held):
    """the schemes with results, by their column"""
    return {c: [n for n, (column, _, _) in SCHEMES.items() if column == c and series(path, n, held)] for c in COLUMNS}


TAGS = {"D2 clock, EOM": "d2c", "D2 stretched, EOM": "d2s", "D2 clock, AOMs": "d2ca", "D2 stretched, AOMs": "d2sa", "D1 clock, EOM": "d1c", "D1 stretched, EOM": "d1s", "pulses, |1,-1>": "end", "pulses, |1,0>": "zero"}


def values(path):
    """what the pages quote of each scheme (TAGS) from the folder path: tol_lo_ and tol_hi_, how far in percent the depth may fall and grow before <n> with the tones held reaches FACTOR times its value, held_DEPTH_ and
    heldnm_WAVELENGTH_, <n> with the tones held, at_POWER_ and nm_WAVELENGTH_, <n> with the light optimized there, and range_lo_ and range_hi_, its range from 0.25 to 2 W per beam. Of the maps of both pairs: the lattice of
    the lowest <n> (map_) and the one that keeps the most atoms in the axial ground level at an <n> that is no higher than in the study (most_)"""
    from .pages import plain as two
    v = dict(tolerance="%.1f" % FACTOR)
    for name, tag in TAGS.items():
        rows = series(path, name, False)
        if rows:
            x, n, _ = against_depth(rows)
            v.update({"at_%g_%s" % (round(STUDY_W * a, 4), tag): two(b) for a, b in zip(x, n)})
            near = [b for a, b in zip(STUDY_W * x, n) if 0.249 < a < 2.01]
            v.update({"range_lo_" + tag: two(min(near)), "range_hi_" + tag: two(max(near)), "lowest_" + tag: two(min(n)), "highest_" + tag: two(max(n))})
            v.update({"nm_%g_%s" % (a, tag): two(b) for a, b in against_wavelength(rows)[:2].T})
            v.update({"lost_%g_%s" % (r["power_W"], tag): "%.2g" % (100 * r["lost_10ms"]) if r["lost_10ms"] >= 0.0095 else "%.1f" % (100 * r["lost_10ms"]) for r in rows if r["wavelength_nm"] == STUDY_NM and "lost_10ms" in r})
        rows = series(path, name, True)
        if rows:
            low, high, _, _ = tolerated(path, name)
            v.update({"tol_lo_" + tag: "%.0f" % (100 * (1 - low)), "tol_hi_" + tag: "%.0f" % (100 * (high - 1))})
            v.update({"held_%g_%s" % (round(a, 3), tag): two(b) for a, b in against_depth(rows)[:2].T})
            v.update({"heldnm_%g_%s" % (a, tag): two(b) for a, b in against_wavelength(rows)[:2].T})
    for name, tag in (("D2 clock, EOM", "clock"), ("D2 stretched, EOM", "stretched")):
        rows = alike(path, name) if os.path.exists(os.path.join(path, "equal.json")) else []
        if rows:
            n = lambda r: best(r)["n_window"]
            low, here = min(rows, key=n), next(r for r in rows if (r["wavelength_nm"], r["power_W"]) == (STUDY_NM, STUDY_W))
            most = max((r for r in rows if n(r) <= n(here)), key=share)
            deep = max((r for r in rows if r["wavelength_nm"] == 852.0), key=lambda r: r["power_W"])          # the deepest lattice of the map at 852 nm
            v.update({"deep_" + tag: two(n(deep)), "deep_share_" + tag: "%.0f" % (100 * share(deep)), "deep_W": "%.2g" % deep["power_W"], "deep_times": "%.1f" % (deep["depth_uK"] / here["depth_uK"])})
            v.update({"map_n_" + tag: two(n(low)), "map_nm_" + tag: "%.0f" % low["wavelength_nm"], "map_W_" + tag: "%.2g" % low["power_W"], "map_share_" + tag: "%.0f" % (100 * share(here)), "map_count": "%d" % len(rows),
                      "most_share_" + tag: "%.0f" % (100 * share(most)), "most_nm_" + tag: "%.0f" % most["wavelength_nm"], "most_W_" + tag: "%.2g" % most["power_W"], "most_n_" + tag: two(n(most))})
    return v


def scheme_key(fig, thin=None, thick=None, **place):
    """the legend of the schemes, with what the thin and the thick lines show"""
    line = lambda label, **look: Line2D([], [], ms=3.8, lw=1.2, label=label, **look)
    first = [Line2D([], [], color=style.MUTED, lw=0.7, alpha=0.8, label=thin)] if thin else []
    first += [Line2D([], [], color=style.MUTED, lw=2.0, label=thick)] if thick else []
    fig.legend(handles=first + [line("clock pair", **SCHEMES["D2 clock, EOM"][2]), line("stretched pair", **SCHEMES["D2 stretched, EOM"][2]), line("light of an EOM", color=style.MUTED),
                                line("an AOM for each tone", color=style.MUTED, ls=style.DASHED), line("pulses on |1,−1⟩", **SCHEMES["pulses, |1,-1>"][2]), line("pulses on |1,0⟩", **SCHEMES["pulses, |1,0>"][2])],
               **dict(dict(loc="upper center", ncol=6 + bool(thin) + bool(thick), frameon=False, fontsize=style.TEXT_MIN_PT, columnspacing=1.5, handlelength=2.3), **place))


def best(q):
    return q["clouds"][q["low"]]


def share(q):
    """the part of the thermal atoms in the core that ends trapped in the axial ground level: the atoms that the cloud follows, bound and inside the cut, less those lost"""
    s = best(q)
    return q["followed"] * (1 - s["lost_10ms"]) * s["P0"]


def alike(path, name):
    """the lattices of one configuration whose light was optimized in each of them (results/equal.json of chapter 28), as rows of these maps"""
    return [dict(wavelength_nm=q["wavelength_nm"], power_W=q["power_W"], depth_uK=q["depth_uK"], followed=q["followed"], clouds=[q], low=0) for q in O.load(path, "equal.json")["rows"] if q["name"] == name]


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


def label_places(lines, X, Y, Z, rows):
    """where the contours carry their numbers: on each line the point nearest to LABELS_NM that is far enough from the frame, from the edge of the map and from the lattices computed (rows), or the point farthest from them"""
    held, dots = ~np.ma.getmaskarray(Z), np.array([[q["wavelength_nm"], np.log(q["power_W"])] for q in rows])

    def inside(x, y):
        i, j = np.abs(np.log(Y[:, 0] / y)).argmin(), np.abs(X[0] - x).argmin()
        near = held[max(i - 9, 0):i + 10, max(j - 14, 0):j + 15]
        return bool(near.all() and near.size == 19 * 29)
    apart = lambda q: np.hypot((dots[:, 0] - q[0]) / (0.10 * np.ptp(X)), (dots[:, 1] - np.log(q[1])) / (0.09 * np.ptp(np.log(Y)))).min()          # from the nearest dot, over the half lengths of a label
    out = []
    for points in ([q for q in line if inside(*q)] for level in lines.allsegs for line in level):
        if points:
            free = [q for q in points if apart(q) > 1]
            out.append(min(free, key=lambda q: abs(q[0] - LABELS_NM)) if free else max(points, key=apart))
    return out


def draw_map(ax, rows, what):
    """one map: colors, contours, the lattices computed, the lattice of the study and the best lattice"""
    if what == "n":
        X, Y, Z = surface(rows, lambda q: np.log10(best(q)["n_window"]), 0.02)
        mesh = ax.pcolormesh(X, Y, Z, cmap="viridis", vmin=np.log10(OCCUPATION[0]), vmax=np.log10(OCCUPATION[1]), shading="gouraud", rasterized=True)
        lines = ax.contour(X, Y, 10 ** Z, levels=(0.006, 0.01, 0.015, 0.02), colors="white", linewidths=0.8)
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
    at = label_places(lines, X, Y, Z, rows)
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
        ticks = (0.004, 0.005, 0.007, 0.01, 0.015, 0.02, 0.03)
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
