"""The one figure style of the study. Every plotting script imports it, draws with it, and saves through save(), which refuses a figure that
breaks a rule:

  - the printed width is 8.6 cm (one column) or 17.8 cm (two columns), everything drawn fits in it, and no text is smaller than 6.5 pt;
  - every visible axis carries a label, and a figure of several panels labels them (a), (b), ...;
  - no two pieces of text overlap, and no legend lies over plotted data;
  - colors come from the Okabe-Ito palette with the meanings of COLOR below, the same in every figure of the repository;
  - the files are PDF and a 300 dpi PNG, cut tight with a white margin of 0.25 inch.
"""
import itertools
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import PathCollection, QuadMesh
from matplotlib.image import AxesImage
from matplotlib.legend import Legend
import numpy as np

CM = 1 / 2.54
WIDTH_CM = {"one": 8.6, "two": 17.8}
TEXT_MIN_PT = 6.5
INK, MUTED, LIGHT = "#000000", "#555555", "#B0B0B0"

# M. Okabe and K. Ito, "Color Universal Design" (2008): distinguishable under the common forms of color blindness
OKABE_ITO = dict(black="#000000", orange="#E69F00", sky_blue="#56B4E9", bluish_green="#009E73", yellow="#F0E442", blue="#0072B2",
                 vermilion="#D55E00", reddish_purple="#CC79A7")

# the meaning of each color, the same in every figure of the repository. In level schemes each of the four tones has its own color, the
# same in every chapter, and the line style tells the forward from the backward beam. Vermilion and reddish purple mark the dark states:
# their ground sublevels shaded, their excited sublevels drawn. The tones take the four other colors of the palette that read on white
# (yellow does not, and black is the ink), so orange and sky blue also mark the closed forms and the reduced recoil in the plots of
# results, which never show a tone.
COLOR = {
    "control": OKABE_ITO["blue"],                 # the forward carrier of the electro-optic modulator
    "probe": OKABE_ITO["bluish_green"],           # the backward +1 sideband
    "F = 1 repumper": OKABE_ITO["orange"],        # the forward +1 sideband
    "F = 2 repumper": OKABE_ITO["sky_blue"],      # the backward carrier
    "interference sublevel": OKABE_ITO["vermilion"],     # the first (clock) Lambda system and its dark state
    "second dark state": OKABE_ITO["reddish_purple"],   # the second Lambda system and its dark state, from chapter 6
    "master equation": OKABE_ITO["black"],        # an exact numerical solution: the master equation or a diagonalization
    "diagonalization": OKABE_ITO["black"],
    "closed form": OKABE_ITO["orange"],
    "reduced recoil": OKABE_ITO["sky_blue"],
}
SIDEBAND = {0: "carrier", 1: "+1 sideband", -1: "-1 sideband"}
# each tone of the repository: its sideband of the electro-optic modulator and its direction (+1 forward along +z, -1 backward along -z)
TONES = {"control": (0, +1), "probe": (1, -1), "F = 1 repumper": (1, +1), "F = 2 repumper": (0, -1)}


def tone_color(name):
    """the color of a tone of TONES, one per tone"""
    return COLOR[name]
DASHED = (0, (4.0, 2.0))
LINESTYLE = {"master equation": "-", "closed form": DASHED, "reduced recoil": (0, (1.0, 1.5))}
MARKER = {"master equation": "o", "closed form": "s", "reduced recoil": "^"}


class FigureError(AssertionError):
    pass


def setup():
    plt.rcParams.update({
        "font.family": "DejaVu Sans", "font.size": 8, "axes.labelsize": 8, "axes.titlesize": 8, "xtick.labelsize": 7,
        "ytick.labelsize": 7, "legend.fontsize": 7, "axes.linewidth": 0.6, "lines.linewidth": 1.2, "lines.markersize": 3.5,
        "xtick.major.width": 0.6, "ytick.major.width": 0.6, "xtick.minor.width": 0.4, "ytick.minor.width": 0.4,
        "xtick.major.size": 3, "ytick.major.size": 3, "xtick.minor.size": 1.8, "ytick.minor.size": 1.8,
        "axes.edgecolor": INK, "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK, "text.color": INK,
        "axes.spines.top": False, "axes.spines.right": False, "legend.frameon": False, "legend.handlelength": 2.4,
        "mathtext.default": "regular", "pdf.fonttype": 42, "savefig.dpi": 300, "figure.dpi": 150,
    })


def figure(width="one", height_cm=6.0, **kw):
    """a figure of the printed width 'one' or 'two' and the given height"""
    setup()
    return plt.subplots(figsize=(WIDTH_CM[width] * CM, height_cm * CM), **kw)


def panel(ax, letter, x=-0.02, y=1.0):
    """the panel label (a), (b), ... above the top left corner of an axes"""
    t = ax.text(x, y, "(%s)" % letter, transform=ax.transAxes, fontsize=8, fontweight="bold", va="bottom", ha="right")
    t.set_gid("panel")
    return t


# the checks -------------------------------------------------------------------------------------------------------------------------------
def _texts(fig):
    """every text the figure draws: the tick labels of the ticks inside the view, and every other visible, non-empty text"""
    ticklabels, drawn = set(), []
    for ax in fig.axes:
        for axis in (ax.xaxis, ax.yaxis):
            for tick in axis.get_major_ticks() + axis.get_minor_ticks():
                ticklabels.update((id(tick.label1), id(tick.label2)))
            if ax.get_visible() and ax.axison and axis.get_visible():
                for tick in axis._update_ticks():                       # the ticks matplotlib draws
                    drawn += [lab for lab in (tick.label1, tick.label2) if lab.get_visible() and lab.get_text().strip()]
    out = list(drawn)
    for t in fig.findobj(matplotlib.text.Text):
        if id(t) in ticklabels:
            continue
        if t.get_visible() and t.get_text().strip() and (t.axes is None or t.axes.get_visible()):
            out.append(t)
    return out


def _data_axes(fig):
    return [ax for ax in fig.axes if ax.get_visible() and ax.get_gid() != "decoration" and ax.get_label() != "<colorbar>"]


def check(fig):
    """refuse a figure that breaks a rule of the module docstring; returns the list of breaches when none is fatal"""
    width_cm = fig.get_figwidth() / CM
    if not any(abs(width_cm - w) < 0.01 for w in WIDTH_CM.values()):
        raise FigureError("printed width %.2f cm is neither 8.6 nor 17.8 cm" % width_cm)
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    content_cm = fig.get_tightbbox(renderer).width / CM
    if content_cm > width_cm + 0.05:
        raise FigureError("the drawing is %.2f cm wide, wider than its printed width of %.1f cm" % (content_cm, width_cm))
    texts = _texts(fig)
    for t in texts:
        if t.get_fontsize() < TEXT_MIN_PT - 1e-9:
            raise FigureError("text %r is %.2f pt, below %.1f pt" % (t.get_text(), t.get_fontsize(), TEXT_MIN_PT))
    axes = _data_axes(fig)
    for ax in axes:
        for name, axis, label in (("x", ax.xaxis, ax.get_xlabel()), ("y", ax.yaxis, ax.get_ylabel())):
            ticks = [t for t in axis._update_ticks() if t.label1.get_visible() and t.label1.get_text()] if axis.get_visible() else []
            if ticks and not label.strip():
                raise FigureError("an %s axis with tick labels has no label" % name)
    if len(axes) > 1:
        labels = [t for t in texts if t.get_gid() == "panel"]
        if len(labels) < len(axes):
            raise FigureError("%d panels but %d panel labels" % (len(axes), len(labels)))
    boxes = [(t, t.get_window_extent(renderer)) for t in texts]
    for (t1, b1), (t2, b2) in itertools.combinations(boxes, 2):
        if _overlap(b1, b2) > 1.0:
            raise FigureError("texts %r and %r overlap" % (t1.get_text(), t2.get_text()))
    for ax in axes:
        for leg in [c for c in ax.get_children() if isinstance(c, Legend)]:
            box = leg.get_window_extent(renderer)
            if any(isinstance(c, (QuadMesh, AxesImage)) for c in ax.get_children()) and _overlap(box, ax.get_window_extent(renderer)) > 0:
                raise FigureError("a legend lies over an image")
            for xy in _data_points(ax):
                if box.contains(*xy):
                    raise FigureError("a legend lies over plotted data")
    return True


def _overlap(b1, b2):
    w = min(b1.x1, b2.x1) - max(b1.x0, b2.x0)
    h = min(b1.y1, b2.y1) - max(b1.y0, b2.y0)
    return max(w, 0.0) * max(h, 0.0)


def _data_points(ax):
    """the display coordinates of the plotted points of lines and scatter plots, densely sampled along lines"""
    pts = []
    for line in ax.get_lines():
        if not line.get_visible():
            continue
        xy = np.column_stack(line.get_data()).astype(float)
        xy = xy[np.all(np.isfinite(xy), axis=1)]
        if len(xy) > 1:
            t = np.linspace(0, 1, 20)[:, None]
            xy = np.concatenate([a + t * (b - a) for a, b in zip(xy[:-1], xy[1:])])
        if len(xy):
            pts.append(line.get_transform().transform(xy))
    for c in ax.collections:
        if isinstance(c, PathCollection) and c.get_visible():
            off = c.get_offsets()
            if len(off):
                pts.append(c.get_offset_transform().transform(off))
    return np.concatenate(pts) if pts else np.zeros((0, 2))


def save(fig, stem):
    """check the figure, then write stem.pdf and stem.png (300 dpi) with a white margin of 0.25 inch"""
    check(fig)
    for ext in ("pdf", "png"):
        # no creation date in the file, so that a figure drawn again from the same results is the same file
        meta = {"CreationDate": None} if ext == "pdf" else {}
        fig.savefig("%s.%s" % (stem, ext), dpi=300, bbox_inches="tight", pad_inches=0.25, facecolor="white", metadata=meta)
    plt.close(fig)
