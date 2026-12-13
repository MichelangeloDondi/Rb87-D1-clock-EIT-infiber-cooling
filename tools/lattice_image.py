#!/usr/bin/env python3
"""The image of the atoms trapped in the lattice above the fiber tip, Fig. 3 of the README.

    python tools/lattice_image.py               images/apparatus/atoms_in_lattice_40ms.pdf and .png
    python tools/lattice_image.py --self-test

The image was received as a figure, SOURCE: the camera frame in the color map magma, with axes in camera pixels and a color bar. The
frame has N_COLS x N_ROWS camera pixels. The tick marks of the figure place each pixel, and the ticks of its color bar give the value
of each color. The value of a camera pixel is the color at the center of its cell, mapped to the nearest of the 256 colors of magma
and then through the color bar. The cells of the first and last columns are read one figure pixel inward, clear of the frame.

The figure is drawn again with one scale on both axes, UM_PER_PX micrometers per camera pixel at the atoms. It keeps HALF_MM on each
side of the column of atoms, and the columns cut away hold background only (checked by the self-test). x runs across the lattice from
the center of the column, and z along the lattice from the bottom edge of the frame.
"""

import argparse
import os
import sys
from pathlib import Path

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")

import numpy as np                                                                       # noqa: E402
import matplotlib                                                                        # noqa: E402
from PIL import Image                                                                    # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from core import style                                                                   # noqa: E402

APPARATUS = ROOT / "images" / "apparatus"
SOURCE = APPARATUS / "received" / "atoms_in_lattice_40ms.png"
OUT = APPARATUS / "atoms_in_lattice_40ms"

N_COLS, N_ROWS = 548, 125                        # the camera frame
X_TICKS = {0: 156.5, 500: 1303.5}               # figure column of the tick of camera column 0 and 500
Y_TICKS = {0: 1110.5, 120: 45.5}                # figure row of the tick of camera row 0 (bottom) and 120
BAR_TICKS = {30: 69.5, 20: 281.5, 10: 494.5, 0: 707.5, -10: 919.5}      # figure row of each tick of the color bar
BAR_COLS, BAR_ROWS = (1505, 1530), (10, 1111)   # the part of the color bar read for its scale
SOURCE_CMAP = "magma"
UM_PER_PX = 11.0                                 # the scale of the imaging at the atoms, about 11 um per camera pixel
HALF_MM = 1.5                                    # the half width kept on each side of the column
CMAP = "inferno"                                 # the color map of the photographs of the fiber face (tools/fiber_figures.py)


def lut():
    """the 256 colors of the source color map, as RGB in [0, 1]"""
    return matplotlib.colormaps[SOURCE_CMAP](np.linspace(0.0, 1.0, 256))[:, :3]


def nearest(rgb):
    """the index of the nearest color of the source map to each RGB triple, and the squared distance to it"""
    colors = lut()
    flat = rgb.reshape(-1, 3)
    d = np.empty((len(flat), len(colors)))
    for k, c in enumerate(colors):
        d[:, k] = ((flat - c) ** 2).sum(axis=1)
    return d.argmin(axis=1).reshape(rgb.shape[:-1]), d.min(axis=1).reshape(rgb.shape[:-1])


def source():
    """the received figure as RGB in [0, 1]"""
    return np.asarray(Image.open(SOURCE).convert("RGB")).astype(float) / 255.0


def cell_size():
    """the figure pixels per camera pixel, across and along the columns"""
    sx = (X_TICKS[500] - X_TICKS[0]) / 500.0
    sy = (Y_TICKS[0] - Y_TICKS[120]) / 120.0
    return sx, sy


def color_scale(fig_rgb):
    """the value of each of the 256 colors, a straight line fitted to the color bar against its ticks, and the largest residual"""
    rows = np.arange(*BAR_ROWS)
    index, _ = nearest(fig_rgb[rows, BAR_COLS[0]:BAR_COLS[1]].mean(axis=1))
    rv = np.polyfit(list(BAR_TICKS.values()), list(BAR_TICKS.keys()), 1)
    value = np.polyval(rv, rows)
    p = np.polyfit(index, value, 1)
    return np.polyval(p, np.arange(256)), np.abs(np.polyval(p, index) - value).max()


def frame(fig_rgb=None):
    """the camera frame, rows from the bottom, the value of each pixel read at the center of its cell"""
    fig_rgb = source() if fig_rgb is None else fig_rgb
    sx, sy = cell_size()
    cols = np.rint(X_TICKS[0] + sx * np.arange(N_COLS)).astype(int)
    # the first and last columns are read one figure pixel inward, clear of the smoothed edge of the frame
    cols = np.clip(cols, int(np.ceil(X_TICKS[0] - 0.5 * sx)) + 1, int(np.floor(X_TICKS[0] + sx * (N_COLS - 0.5))) - 2)
    rows = np.rint(Y_TICKS[0] - sy * np.arange(N_ROWS)).astype(int)
    index, dist = nearest(fig_rgb[np.ix_(rows, cols)])
    values, _ = color_scale(fig_rgb)
    return values[index], dist


def column_center(data):
    """the camera column at the center of the atoms, the mean of the profile across the frame over its positive part"""
    profile = np.clip(data.mean(axis=0), 0.0, None)
    return float((profile * np.arange(N_COLS)).sum() / profile.sum())


def crop(data):
    """the kept columns, HALF_MM on each side of the center of the column"""
    c = column_center(data)
    half = HALF_MM * 1e3 / UM_PER_PX
    return int(np.ceil(c - half)), int(np.floor(c + half)) + 1, c


def draw():
    data, _ = frame()
    lo, hi, c = crop(data)
    mm = UM_PER_PX * 1e-3
    extent = ((lo - 0.5 - c) * mm, (hi - 0.5 - c) * mm, 0.0, N_ROWS * mm)
    width, img_w = style.WIDTH_CM["one"], 5.9
    img_h = img_w * (extent[3] - extent[2]) / (extent[1] - extent[0])
    left, bottom, top = 1.05, 1.0, 0.25
    height = bottom + img_h + top
    fig, ax = style.figure("one", height_cm=height)
    ax.set_position([left / width, bottom / height, img_w / width, img_h / height])
    im = ax.imshow(data[:, lo:hi], origin="lower", extent=extent, cmap=CMAP, interpolation="none",
                   vmin=data.min(), vmax=data.max(), aspect="equal")
    ax.set_xlabel("x (mm)")
    ax.set_ylabel("z (mm)")
    ax.set_xticks(np.arange(-1.5, 1.51, 0.5))
    ax.set_yticks(np.arange(0.0, 1.31, 0.5))
    cax = fig.add_axes([(left + img_w + 0.15) / width, bottom / height, 0.25 / width, img_h / height])
    cax.set_label("<colorbar>")
    cb = fig.colorbar(im, cax=cax)
    cb.set_label("signal (arb. units)")
    cb.set_ticks(np.arange(-10, 31, 10))
    cb.outline.set_linewidth(style.FRAME_PT)
    cb.outline.set_edgecolor(style.FRAME)
    style.save(fig, str(OUT))
    print("wrote %s.pdf and .png: columns %d to %d of %d, column center %.1f" % (OUT.relative_to(ROOT), lo, hi - 1, N_COLS, c))


def self_test():
    results = []

    def report(name, ok, detail=""):
        results.append(ok)
        print("%s %s%s" % ("PASS" if ok else "FAIL", name, (": " + detail) if detail else ""))

    fig_rgb = source()
    dark = fig_rgb.max(axis=2) < 100 / 255
    xt = np.flatnonzero(dark[1118:1124].sum(axis=0) >= 4)
    yt = np.flatnonzero(dark[:, 146:152].sum(axis=1) >= 4)
    bt = np.flatnonzero(dark[:, 1548:1554].sum(axis=1) >= 4)
    report("the ticks of camera columns 0 and 500 are where X_TICKS says",
           all(np.abs(xt - v).min() <= 1 for v in X_TICKS.values()), "%s" % X_TICKS)
    report("the ticks of camera rows 0 and 120 are where Y_TICKS says",
           all(np.abs(yt - v).min() <= 1 for v in Y_TICKS.values()), "%s" % Y_TICKS)
    report("the ticks of the color bar are where BAR_TICKS says", all(np.abs(bt - v).min() <= 1 for v in BAR_TICKS.values()))
    sx, sy = cell_size()
    right = X_TICKS[0] + sx * (N_COLS - 0.5)
    top = Y_TICKS[0] - sy * (N_ROWS - 0.5)
    frame_cols = np.flatnonzero(dark[20:1100].mean(axis=0) > 0.9)
    frame_rows = np.flatnonzero(dark[:, 300:1300].mean(axis=1) > 0.9)
    report("N_COLS camera columns end at the right edge of the plot", abs(right - frame_cols[frame_cols > 1300].min()) < 1.5,
           "%.1f against %d" % (right, frame_cols[frame_cols > 1300].min()))
    report("N_ROWS camera rows end at the top edge of the plot", abs(top - frame_rows.min() - 1) < 1.5,
           "%.1f against %d" % (top, frame_rows.min() + 1))
    values, resid = color_scale(fig_rgb)
    report("the colors of the color bar follow its ticks within one step of the color map", resid < values[1] - values[0],
           "largest residual %.2f, step %.2f" % (resid, values[1] - values[0]))
    data, dist = frame(fig_rgb)
    report("every camera pixel is a color of the source map", dist.max() < 1e-3, "largest squared distance %.1e" % dist.max())
    step = values[1] - values[0]
    report("the values lie within the color bar, and the brightest pixel reaches its top",
           data.min() >= values[0] - step and data.max() >= values[-1] - step, "%.2f to %.2f, color bar %.2f to %.2f"
           % (data.min(), data.max(), values[0], values[-1]))
    lo, hi, c = crop(data)
    profile = data.mean(axis=0)
    noise = np.std(profile[np.r_[0:lo - 20, hi + 20:N_COLS]])
    cut = np.r_[0:lo, hi:N_COLS]
    report("the columns cut away hold background only: their mean over the frame stays within 4 standard deviations of zero",
           np.abs(profile[cut]).max() < 4 * noise, "largest %.2f, standard deviation %.2f" % (np.abs(profile[cut]).max(), noise))
    report("the kept columns hold the atoms: the profile peaks above 20 standard deviations inside them",
           profile[lo:hi].max() > 20 * noise, "peak %.1f" % profile[lo:hi].max())
    print("all passed" if all(results) else "%d failed" % results.count(False))
    return 0 if all(results) else 1


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--self-test", action="store_true", help="run the built-in tests and exit")
    args = parser.parse_args(argv)
    if args.self_test:
        return self_test()
    draw()
    return 0


if __name__ == "__main__":
    sys.exit(main())
