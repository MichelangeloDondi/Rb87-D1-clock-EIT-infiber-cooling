"""The one figure style of the study. Every plotting script imports it, draws with it, and saves through save(), which refuses a figure that
breaks a rule:

  - the printed width is 8.6 cm (one column) or 17.8 cm (two columns), everything drawn fits in it, and no text is smaller than 6.5 pt;
  - every visible axis carries a label, and a figure of several panels labels them (a), (b), ...;
  - no two pieces of text overlap, and no legend lies over plotted data;
  - colors come from the Okabe-Ito palette with the meanings of COLOR below, the same in every figure of the repository;
  - the annotations of what a chapter adds, a dashed outline and a block arrow with its name (outline() and block_arrow()), are in
    ANNOTATION, a red that nothing else takes: the dashes of an outline over a black border, and a block arrow with a black edge, a drop
    shadow and a band of light; each block arrow is short and very wide, within BLOCK_LENGTH_PT and BLOCK_WIDTH_PT, and carries its name;
    and no annotation covers a text, a legend or another annotation;
  - the files are PDF and a 300 dpi PNG, cut tight with a white margin of 0.25 inch.

The look is set once, in setup(): one sans-serif face in three sizes (TEXT_MIN_PT for the smallest texts of a drawing, TICK_PT for the
numbers of the axes, LABEL_PT for the labels of the axes and the panels), frames and ticks in a gray lighter than the ink of the text and the
data and only on the sides of an axes that carry a scale, and a small set of line weights (FRAME_PT for the frames and the finest lines,
DATA_PT for the curves). Arrows are drawn by Arrow, whose head is a slender filled triangle, solid whatever the line style of the arrow.
"""
import itertools
import matplotlib
matplotlib.use("Agg")
import matplotlib.colors
import matplotlib.patheffects
import matplotlib.pyplot as plt
import matplotlib.text
import matplotlib.transforms
from matplotlib.collections import PathCollection, QuadMesh
from matplotlib.image import AxesImage
from matplotlib.legend import Legend
from matplotlib.patches import FancyArrowPatch
from matplotlib.path import Path
import numpy as np

CM = 1 / 2.54
WIDTH_CM = {"one": 8.6, "two": 17.8}
TEXT_MIN_PT, TICK_PT, LABEL_PT = 6.5, 7.0, 8.0     # the smallest texts; the numbers of the axes; the labels of the axes and the panels
INK, MUTED, LIGHT = "#000000", "#555555", "#B0B0B0"
FRAME = "#4D4D4D"                                   # the frames and the ticks, lighter than the ink of the text and the data
FRAME_PT, DATA_PT = 0.6, 1.2                        # the frames and the finest lines; the curves of the results, points
HEAD_PT = (2.4, 1.6, 0.9, 0.7)                      # the head of an arrow of width w points: length a + b w and half width c + d w

# M. Okabe and K. Ito, "Color Universal Design" (2008): distinguishable under the common forms of color blindness
OKABE_ITO = dict(black="#000000", orange="#E69F00", sky_blue="#56B4E9", bluish_green="#009E73", yellow="#F0E442", blue="#0072B2",
                 vermilion="#D55E00", reddish_purple="#CC79A7")

# P. Tol, "Colour schemes" (SRON, 2021), the muted scheme: two further colors that read on white under the same forms of color blindness
TOL_MUTED = dict(olive="#999933", indigo="#332288")

# the meaning of each color, the same in every figure of the repository. In level schemes each of the four tones has its own color, the
# same in every chapter, and the line style tells the forward from the backward beam. Vermilion and reddish purple mark the dark states:
# their ground sublevels and their arrows shaded, their excited sublevels drawn. The control and the probe take blue and bluish green; the
# repumpers take indigo (F = 1) and olive (F = 2), which stand apart from the blue of the control and from the shading of the dark states,
# as the orange and the sky blue of the palette do not. Orange and sky blue mark the closed forms and the reduced recoil in the plots of
# results, which never show a tone.
COLOR = {
    "control": OKABE_ITO["blue"],                 # the forward carrier of the electro-optic modulator
    "probe": OKABE_ITO["bluish_green"],           # the backward +1 sideband
    "F = 1 repumper": TOL_MUTED["indigo"],        # the forward +1 sideband
    "F = 2 repumper": TOL_MUTED["olive"],         # the backward carrier
    "interference sublevel": OKABE_ITO["vermilion"],     # the first (clock) Lambda system and its dark state
    "second dark state": OKABE_ITO["reddish_purple"],   # the second Lambda system and its dark state, from chapter 6
    "master equation": OKABE_ITO["black"],        # an exact numerical solution: the master equation or a diagonalization
    "diagonalization": OKABE_ITO["black"],
    "closed form": OKABE_ITO["orange"],
    "reduced recoil": OKABE_ITO["sky_blue"],
}
# The annotations of a figure mark what its chapter adds to the model of the previous chapter, and nothing else. They take one red, a
# crimson used for nothing else, apart from the vermilion and the reddish purple of the dark states (CIEDE2000 differences 23 and 29, still
# 12 and 33 under deuteranopia, G. M. Machado et al., IEEE Trans. Vis. Comput. Graph. 15, 1291 (2009)) and from every tone; and two shapes
# that nothing else in a figure takes, so that the color is never the only cue: a dashed outline around what is added (outline()), each
# dash bordered in black, and a short, very wide block arrow with a black edge and a drop shadow that points at it, with its name in bold
# beside the tail (block_arrow()). The black borders also keep them apart from the vermilion marks of the dark states, which have none.
ANNOTATION = "#C8102E"
ANNOTATION_MEANING = "what this chapter adds to the model of the previous chapter"
SIDEBAND = {0: "carrier", 1: "+1 sideband", -1: "-1 sideband"}
TONE_PALETTE = [OKABE_ITO["blue"], OKABE_ITO["bluish_green"], TOL_MUTED["olive"], TOL_MUTED["indigo"]]   # the colors a tone may take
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
    """the look of every figure: DejaVu Sans, which carries every symbol of the pages (kets, primes, subscripts), in the three sizes of
    the module docstring; frames and ticks in FRAME, thin, short and outward, on the left and bottom only; round ends and joins on the
    curves and butt ends on the dashes; a frameless legend with compact spacing"""
    plt.rcParams.update({
        "font.family": "DejaVu Sans", "font.size": LABEL_PT, "axes.labelsize": LABEL_PT, "axes.titlesize": LABEL_PT,
        "axes.titleweight": "normal", "xtick.labelsize": TICK_PT, "ytick.labelsize": TICK_PT, "legend.fontsize": TICK_PT,
        "text.color": INK, "axes.labelcolor": INK, "xtick.labelcolor": INK, "ytick.labelcolor": INK,
        "axes.edgecolor": FRAME, "xtick.color": FRAME, "ytick.color": FRAME, "axes.linewidth": FRAME_PT,
        "xtick.major.width": FRAME_PT, "ytick.major.width": FRAME_PT, "xtick.minor.width": 0.45, "ytick.minor.width": 0.45,
        "xtick.major.size": 2.8, "ytick.major.size": 2.8, "xtick.minor.size": 1.6, "ytick.minor.size": 1.6,
        "xtick.major.pad": 2.5, "ytick.major.pad": 2.5, "xtick.direction": "out", "ytick.direction": "out",
        "axes.labelpad": 3.0, "axes.titlepad": 4.0, "axes.spines.top": False, "axes.spines.right": False, "axes.axisbelow": True,
        "lines.linewidth": DATA_PT, "lines.markersize": 3.5, "lines.markeredgewidth": FRAME_PT, "lines.solid_capstyle": "round",
        "lines.solid_joinstyle": "round", "lines.dash_capstyle": "butt", "lines.dash_joinstyle": "round", "patch.linewidth": FRAME_PT,
        "hatch.linewidth": 0.5, "contour.linewidth": 0.5,
        "legend.frameon": False, "legend.handlelength": 2.4, "legend.handletextpad": 0.6, "legend.labelspacing": 0.4,
        "legend.columnspacing": 1.5, "legend.borderaxespad": 0.3,
        "mathtext.default": "regular", "pdf.fonttype": 42, "savefig.dpi": 300, "figure.dpi": 150,
    })


def figure(width="one", height_cm=6.0, **kw):
    """a figure of the printed width 'one' or 'two' and the given height"""
    setup()
    return plt.subplots(figsize=(WIDTH_CM[width] * CM, height_cm * CM), **kw)


def panel(ax, letter, x=-0.02, y=1.0):
    """the panel label (a), (b), ... above the top left corner of an axes"""
    t = ax.text(x, y, "(%s)" % letter, transform=ax.transAxes, fontsize=LABEL_PT, fontweight="bold", va="bottom", ha="right")
    t.set_gid("panel")
    return t


class Arrow(FancyArrowPatch):
    """a straight arrow from posA to posB. Its line has the width, color, opacity and line style of the patch; its head, at posB (head
    "end"), at both ends ("both") or absent (""), is a slender filled triangle with its point at the end of the arrow, of length and half
    width HEAD_PT for the width of the line. The head is solid whatever the line style, and the line stops at its base, so that the head
    of a dashed or half-transparent arrow is one even shade. shrinkA and shrinkB move the two ends inward, in points"""

    def __init__(self, posA, posB, head="end", shrinkA=0.0, shrinkB=0.0, **kw):
        kw.setdefault("capstyle", "butt")
        super().__init__(posA, posB, arrowstyle="-", shrinkA=0.0, shrinkB=0.0, **kw)
        self.head = {True: "end", False: "", None: ""}.get(head, head)
        self.ends = (shrinkA, shrinkB)

    def head_size(self):
        """the length and the half width of a head, points"""
        w = self.get_linewidth()
        return HEAD_PT[0] + HEAD_PT[1] * w, HEAD_PT[2] + HEAD_PT[3] * w

    def draw(self, renderer):
        if not self.get_visible():
            return
        self._dpi_cor = px = renderer.points_to_pixels(1.0)
        a, b = self.get_transform().transform(np.array([self._convert_xy_units(p) for p in self._posA_posB], float))
        n = np.hypot(*(b - a))
        if n == 0.0:
            return
        u = (b - a) / n
        a, b = a + self.ends[0] * px * u, b - self.ends[1] * px * u
        length, half = (s * px for s in self.head_size())
        length = min(length, 0.45 * np.hypot(*(b - a)))
        heads = {"end": [(b, -u)], "both": [(b, -u), (a, u)], "": []}[self.head]
        line = [a + length * u if self.head == "both" else a, b - length * u if heads else b]
        identity = matplotlib.transforms.IdentityTransform()
        self._draw_paths_with_artist_properties(renderer, [(Path(np.array(line)), identity, None)])
        if heads:
            v = np.array([-u[1], u[0]])
            paths = [(Path(np.array([p, p + length * back + half * v, p + length * back - half * v, p]),
                           [Path.MOVETO, Path.LINETO, Path.LINETO, Path.CLOSEPOLY]), identity, self._edgecolor) for p, back in heads]
            saved = self._dash_pattern, self._linewidth
            self._dash_pattern, self._linewidth = (0, None), 0.0          # the head filled, without an outline and without dashes
            try:
                self._draw_paths_with_artist_properties(renderer, paths)
            finally:
                self._dash_pattern, self._linewidth = saved


# the annotations ----------------------------------------------------------------------------------------------------------------------------
OUTLINE_PT, OUTLINE_EDGE_PT = 2.2, 1.2              # an outline: the width of its red dashes, and how much wider the black border under them
                                                    # is, points
OUTLINE_DASH_PT = (5.5, 5.0)                        # the dash and the gap of an outline, points; the round caps lengthen each dash by its width
BLOCK_PT = dict(length=28.0, width=19.0, body=10.0, head=12.5)   # a block arrow: its length, the widths of its head and of its body, and
                                                                  # the length of its head, points
BLOCK_LENGTH_PT, BLOCK_WIDTH_PT = (22.0, 36.0), (15.0, 24.0)     # the bounds of the length and of the width of a block arrow: short, and
                                                                  # at least seven times as wide as the widest arrow of a level scheme
BLOCK_EDGE_PT = 0.9                                 # the black edge of a block arrow, points
SHADOW_PT, SHADOW_COLOR, SHADOW_ALPHA = (1.5, -1.5), "#404040", 0.3   # the drop shadow of a block arrow: its offset to the right and down,
                                                                      # points, its gray and its opacity
LIGHT_ALPHA = 0.38                                  # the white band that lights the upper half of a block arrow, a vector polygon clipped
                                                    # to the arrow: its opacity
ANNOTATION_PT = 7.5                                 # the size of the bold name of a block arrow
ANNOTATION_GAP_PT = 0.75                            # the least distance from an annotation to a text or to another annotation, points
NAME_GAP_PT = 3.0                                   # the distance from the tail of a block arrow to its name, beyond its shadow, points
GID_OUTLINE, GID_ARROW, GID_NAME, GID_KEY = "annotation:outline", "annotation:arrow", "annotation:name", "annotation:legend"
GID_PART = "annotation:part"                        # the black border of an outline, and the shadow, the light and the edge of a block arrow


def stadium(x0, y0, x1, y1, n=16, radius=None):
    """the closed outline, in display coordinates (N x 2), of the rectangle [x0, x1] x [y0, y1] rounded into a stadium, its short sides
    half circles; or, with radius, rounded at its corners only, as around a block of text"""
    r = 0.5 * min(x1 - x0, y1 - y0) if radius is None else min(radius, 0.5 * min(x1 - x0, y1 - y0))
    arcs = []
    for cx, cy, a in ((x1 - r, y1 - r, 0.0), (x0 + r, y1 - r, 0.5), (x0 + r, y0 + r, 1.0), (x1 - r, y0 + r, 1.5)):
        t = np.pi * (a + np.linspace(0.0, 0.5, n))
        arcs.append(np.column_stack([cx + r * np.cos(t), cy + r * np.sin(t)]))
    return np.concatenate(arcs + [arcs[0][:1]])


def _dashes(lw):
    """the dash pattern of an outline drawn lw points wide: dashes and gaps of OUTLINE_DASH_PT whatever the width, so that the black
    border and the red dashes over it coincide (matplotlib scales a dash pattern by the width of the line)"""
    return (0, (OUTLINE_DASH_PT[0] / lw, OUTLINE_DASH_PT[1] / lw))


def outline_width():
    """the width of an outline as drawn, its black border included, points"""
    return OUTLINE_PT + OUTLINE_EDGE_PT


def outline(ax, poly, zorder=7.0):
    """the dashed outline of an annotation along the closed polygon poly, in display coordinates of the figure of ax as drawn now: the
    dashes in black OUTLINE_EDGE_PT wider, and the red dashes over them, with round caps, so that each red dash has a black border. Both are
    stored in data coordinates, so that they keep their place at any resolution; returns the red outline"""
    from matplotlib.patches import Polygon
    xy = ax.transData.inverted().transform(np.asarray(poly, float))
    edge = Polygon(xy, closed=True, fill=False, edgecolor=INK, lw=outline_width(), linestyle=_dashes(outline_width()), capstyle="round",
                   joinstyle="round", zorder=zorder, gid=GID_PART)
    p = Polygon(xy, closed=True, fill=False, edgecolor=ANNOTATION, lw=OUTLINE_PT, linestyle=_dashes(OUTLINE_PT), capstyle="round",
                joinstyle="round", zorder=zorder + 0.01, gid=GID_OUTLINE)
    ax.add_patch(edge)
    ax.add_patch(p)
    for a in (edge, p):
        a.set_clip_on(False)                          # an outline may stand outside the axes, around a text above them
    p.annotation_parts = [edge]
    return p


def block_polygon(tip, direction, px, size=None):
    """the vertices, in display coordinates, of a block arrow with its point at tip, pointing along direction: a triangular head and a
    rectangular body, of the lengths and widths of size (default BLOCK_PT, points), px pixels per point. The order is fixed: the point, the
    two corners of the head, the four corners of the body, and the point again"""
    s = dict(BLOCK_PT, **(size or {}))
    d = np.asarray(direction, float)
    d = d / np.hypot(*d)
    n = np.array([-d[1], d[0]])
    t = np.asarray(tip, float)
    b, e = t - s["head"] * px * d, t - s["length"] * px * d
    hw, bw = 0.5 * s["width"] * px * n, 0.5 * s["body"] * px * n
    return np.array([t, b + hw, b + bw, e + bw, e - bw, b - bw, b - hw, t])


def _upper(d):
    """the unit normal of the direction d on the side of the light, which falls from the top left of the page"""
    n = np.array([-d[1], d[0]]) / np.hypot(*d)
    return n if (n[1], -n[0]) > (0.0, 0.0) else -n


def light_polygon(poly):
    """the band that lights a block arrow of vertices poly (block_polygon): its upper half, from close to its axis to beyond its edge, from
    tail to point; clipped to the arrow, it is a vector polygon in every file"""
    tip, tail = poly[0], 0.5 * (poly[3] + poly[4])
    d = tip - tail
    u = _upper(d)
    body, width = np.hypot(*(poly[3] - poly[4])), np.hypot(*(poly[1] - poly[6]))
    v0, v1 = 0.12 * 0.5 * body, 0.6 * width
    return np.array([tail + v0 * u, tip + v0 * u, tip + v1 * u, tail + v1 * u, tail + v0 * u])


def shadow_polygon(poly, px):
    """the drop shadow of a block arrow of vertices poly: the arrow moved SHADOW_PT, to the right and down"""
    return np.asarray(poly, float) + np.array(SHADOW_PT) * px


def name_anchor(tail, direction, px, beside=0, body=None):
    """where the name of a block arrow stands: NAME_GAP_PT behind the middle of its tail (beside=0), or as far beside the tail, on the left
    (+1) or on the right (-1) of the arrow, from the edge of its body of width body (points, default that of BLOCK_PT); returns
    (x, y, ha, va) in display coordinates"""
    d = np.asarray(direction, float)
    d = d / np.hypot(*d)
    u = -d if beside == 0 else beside * np.array([-d[1], d[0]])
    off = NAME_GAP_PT if beside == 0 else NAME_GAP_PT + 0.5 * (BLOCK_PT["body"] if body is None else body)
    x, y = np.asarray(tail, float) + off * px * u
    e = u if beside == 0 else u - d                    # the name runs away from the arrow, and beside it away from the head
    ha = "left" if e[0] > 0.38 else "right" if e[0] < -0.38 else "center"
    va = "bottom" if e[1] > 0.38 else "top" if e[1] < -0.38 else "center"
    return x, y, ha, va


def name_text(ax, x, y, text, ha="center", va="center", zorder=9.0):
    """the name of an annotation at the data point (x, y): bold, in the annotation red, with a thin white halo that keeps it legible where it
    crosses a line"""
    return ax.text(x, y, text, color=ANNOTATION, fontsize=ANNOTATION_PT, fontweight="bold", ha=ha, va=va, multialignment="center",
                   zorder=zorder, gid=GID_NAME, path_effects=[matplotlib.patheffects.withStroke(linewidth=2.2, foreground="white")])


def block_arrow(ax, tip, direction, name, beside=0, size=None, zorder=9.0):
    """the block arrow of an annotation, with its point at tip (display coordinates of the figure of ax as drawn now) along direction, and
    its name beside its tail (name_anchor): a red arrow with a black edge, a soft drop shadow, and a white band of light over its upper half.
    All is stored in data coordinates. Returns (arrow, name); refused without a name"""
    from matplotlib.patches import Polygon
    if not name or not name.strip():
        raise FigureError("a block arrow without its name")
    px = ax.figure.dpi / 72
    poly = block_polygon(tip, direction, px, size)
    inv = ax.transData.inverted()
    shadow = Polygon(inv.transform(shadow_polygon(poly, px)), closed=True, facecolor=SHADOW_COLOR, edgecolor="none", lw=0.0,
                     alpha=SHADOW_ALPHA, zorder=zorder - 0.03, gid=GID_PART)
    p = Polygon(inv.transform(poly), closed=True, facecolor=ANNOTATION, edgecolor="none", lw=0.0, zorder=zorder, gid=GID_ARROW)
    light = Polygon(inv.transform(light_polygon(poly)), closed=True, facecolor="white", edgecolor="none", lw=0.0, alpha=LIGHT_ALPHA,
                    zorder=zorder + 0.01, gid=GID_PART)
    edge = Polygon(inv.transform(poly), closed=True, fill=False, edgecolor=INK, lw=BLOCK_EDGE_PT, joinstyle="miter", zorder=zorder + 0.02,
                   gid=GID_PART)
    for a in (shadow, p, light, edge):
        ax.add_patch(a)
    light.set_clip_path(p)
    x, y, ha, va = name_anchor(0.5 * (poly[3] + poly[4]), direction, px, beside, dict(BLOCK_PT, **(size or {}))["body"])
    t = name_text(ax, *inv.transform((x, y)), name, ha=ha, va=va, zorder=zorder)
    p.annotation_name, p.annotation_parts, t.annotation_arrow = t, [shadow, light, edge], p
    return p, t


def move_block(p, poly):
    """a block arrow moved onto the vertices poly (display coordinates), with its shadow, its light and its edge"""
    inv = p.axes.transData.inverted()
    shadow, light, edge = p.annotation_parts
    px = p.figure.dpi / 72
    p.set_xy(inv.transform(poly))
    shadow.set_xy(inv.transform(shadow_polygon(poly, px)))
    light.set_xy(inv.transform(light_polygon(poly)))
    edge.set_xy(inv.transform(poly))


class AnnotationKey:
    """the sample of the annotations in a legend, drawn by the handler of annotation_key_handler(): a short black line in a dashed outline,
    and a block arrow that points at it"""


def annotation_key_handler():
    """the legend handler of AnnotationKey, for the handler_map of a legend: the sample fills the width of the handle, in points, and
    draws the outline and the block arrow of the figure at a smaller scale"""
    from matplotlib.legend_handler import HandlerBase
    from matplotlib.lines import Line2D
    from matplotlib.patches import Polygon

    class Handler(HandlerBase):
        def create_artists(self, legend, orig_handle, xdescent, ydescent, width, height, fontsize, trans):
            x0, cy = -xdescent, 0.5 * height - ydescent
            box = (x0 + 0.5 * width, cy - 3.6, x0 + width - 0.8, cy + 3.6)
            poly = block_polygon((box[0] - 1.8, cy), (1.0, 0.0), 1.0, dict(length=min(10.5, 0.5 * width - 2.0), width=9.0, body=4.8, head=5.6))
            edge_w, red_w = 2.0, 1.3
            dash = lambda lw: (0, (2.6 / lw, 2.4 / lw))
            key = [Polygon(shadow_polygon(poly, 0.6), closed=True, facecolor=SHADOW_COLOR, edgecolor="none", lw=0.0, alpha=SHADOW_ALPHA),
                   Polygon(poly, closed=True, facecolor=ANNOTATION, edgecolor="none", lw=0.0),
                   Polygon(light_polygon(poly), closed=True, facecolor="white", edgecolor="none", lw=0.0, alpha=LIGHT_ALPHA),
                   Polygon(poly, closed=True, fill=False, edgecolor=INK, lw=0.6, joinstyle="miter"),
                   Polygon(stadium(*box), closed=True, fill=False, edgecolor=INK, lw=edge_w, linestyle=dash(edge_w), capstyle="round"),
                   Polygon(stadium(*box), closed=True, fill=False, edgecolor=ANNOTATION, lw=red_w, linestyle=dash(red_w), capstyle="round"),
                   Line2D([box[0] + 3.6, box[2] - 3.6], [cy, cy], color=INK, lw=1.1, solid_capstyle="butt")]
            for a in key:
                a.set_transform(trans)
                a.set_gid(GID_KEY)
            key[2].set_clip_path(key[1])
            return key
    return Handler()


def block_size(patch):
    """the length and the width of the head of a block arrow, points, from its vertices as drawn"""
    v = patch.get_transform().transform(patch.get_xy()) * 72 / patch.figure.dpi
    return float(np.hypot(*(v[0] - 0.5 * (v[3] + v[4])))), float(np.hypot(*(v[1] - v[6])))


def _display(patch):
    """the vertices of a patch in display coordinates"""
    return patch.get_transform().transform(patch.get_xy())


def _segment_distance(points, poly):
    """the least distance from the points (N x 2) to the segments of the polyline poly (M x 2)"""
    a, b = poly[:-1], poly[1:]
    ab = b - a
    t = np.clip(np.einsum("nmk,mk->nm", points[:, None, :] - a[None], ab) / np.maximum(np.einsum("mk,mk->m", ab, ab), 1e-12), 0.0, 1.0)
    return float(np.min(np.hypot(*np.moveaxis(points[:, None, :] - (a[None] + t[..., None] * ab[None]), -1, 0))))


def _dense(poly, step):
    """points along the polyline poly, at most step apart"""
    out = [poly[:1]]
    for a, b in zip(poly[:-1], poly[1:]):
        k = max(1, int(np.ceil(np.hypot(*(b - a)) / step)))
        out.append(a + np.linspace(0.0, 1.0, k + 1)[1:, None] * (b - a))
    return np.concatenate(out)


def annotation_parts(fig):
    """the annotations of the figure: (outlines, block arrows, names), the artists of outline() and block_arrow() that are drawn"""
    found = {GID_OUTLINE: [], GID_ARROW: [], GID_NAME: []}
    for a in fig.findobj(lambda a: a.get_gid() in found):
        if a.get_visible() and (a.axes is None or a.axes.get_visible()):
            found[a.get_gid()].append(a)
    return found[GID_OUTLINE], found[GID_ARROW], found[GID_NAME]


def _footprints(p, px):
    """[(display polygon, half width of its line in pixels, filled)]: what an annotation covers on the page. An outline: its path, as
    wide as its black border; a block arrow: its shape with its edge, and its shadow"""
    if p.get_gid() == GID_OUTLINE:
        return [(_display(p), 0.5 * outline_width() * px, False)]
    poly = _display(p)
    return [(poly, 0.5 * BLOCK_EDGE_PT * px, True), (shadow_polygon(poly, px), 0.0, True)]


def annotation_problems(fig, renderer, texts, boxes=()):
    """the breaches of the rules of the annotations: a block arrow without its name, or longer, shorter, narrower or wider than the bounds;
    an outline or a block arrow (its shadow included) that covers one of the texts (its name included) or one of the boxes (display
    coordinates, such as a legend), or comes within ANNOTATION_GAP_PT of another annotation, or lies inside it; a name that covers an outline
    or another block arrow; an outline without its dashes or its black border, a block arrow without its edge; and a part not in its red"""
    outlines, arrows, names = annotation_parts(fig)
    px = fig.dpi / 72
    gap = ANNOTATION_GAP_PT * px
    out = []
    for p in arrows:
        name = getattr(p, "annotation_name", None)
        if name is None or not name.get_visible() or not name.get_text().strip() or name not in names:
            out.append("a block arrow without its name")
        length, width = block_size(p)
        if not (BLOCK_LENGTH_PT[0] <= length <= BLOCK_LENGTH_PT[1] and BLOCK_WIDTH_PT[0] <= width <= BLOCK_WIDTH_PT[1]):
            out.append("a block arrow %.1f pt long and %.1f pt wide, outside %g to %g pt long and %g to %g pt wide"
                       % ((length, width) + BLOCK_LENGTH_PT + BLOCK_WIDTH_PT))
        parts = getattr(p, "annotation_parts", [])
        if len(parts) != 3 or parts[2].get_linewidth() < 0.5 * BLOCK_EDGE_PT or matplotlib.colors.to_hex(parts[2].get_edgecolor()) != INK:
            out.append("a block arrow without its black edge")
        frame = p.axes.get_window_extent(renderer).padded(0.5)
        if p.get_clip_on() and not all(frame.contains(*v) for v in np.concatenate([_display(p), shadow_polygon(_display(p), px)])):
            out.append("a block arrow reaches out of its axes, which cut it")
    covered = [(t.get_window_extent(renderer), repr(t.get_text())) for t in texts] + [(b, "a legend") for b in boxes]
    for kind, parts in (("an outline", outlines), ("a block arrow", arrows)):
        for p in parts:
            for poly, w, filled in _footprints(p, px):
                path = Path(poly)
                for box, what in covered:
                    if path.intersects_bbox(box.padded(w + gap), filled=filled):
                        out.append("%s covers the text %s" % (kind, what) if what != "a legend" else "%s covers a legend" % kind)
    shapes = [(p, poly, w) for p in outlines + arrows for poly, w, _ in _footprints(p, px)[:1]]
    for (p, a, wa), (q, b, wb) in itertools.combinations(shapes, 2):
        if _segment_distance(_dense(a, px), b) < wa + wb + gap or Path(a).contains_point(b[0]) or Path(b).contains_point(a[0]):
            out.append("two annotations overlap, or one lies inside the other")
    for t in names:
        box = t.get_window_extent(renderer)
        for p, poly, w in shapes:
            filled = p.get_gid() == GID_ARROW
            if p is not getattr(t, "annotation_arrow", None) and Path(poly).intersects_bbox(box.padded(w + gap), filled=filled):
                out.append("the name %r covers another annotation" % t.get_text())
    for p in outlines + arrows + names:
        c = p.get_color() if isinstance(p, matplotlib.text.Text) else p.get_edgecolor() if p.get_gid() == GID_OUTLINE else p.get_facecolor()
        if matplotlib.colors.to_hex(c) != ANNOTATION.lower():
            out.append("an annotation is not in the annotation red")
    for p in outlines:
        ls = p.get_linestyle()
        edge = getattr(p, "annotation_parts", [None])[0]
        if ls in ("-", "solid", "None", "none", "", " "):
            out.append("an outline is not dashed")
        if edge is None or matplotlib.colors.to_hex(edge.get_edgecolor()) != INK or edge.get_linewidth() < p.get_linewidth() + 0.5 * OUTLINE_EDGE_PT:
            out.append("an outline without its black border")
    return out


ANNOTATION_ENTRY = "dashed red outline and red block arrow: %s, named beside the arrow" % ANNOTATION_MEANING   # the one legend entry


def legend_entry(wrap=None):
    """(handle, label, handler map) of the one legend entry of the annotations, for a legend that already has its own handles; the label
    broken into lines of at most wrap characters when given"""
    import textwrap
    label = "\n".join(textwrap.wrap(ANNOTATION_ENTRY, wrap, break_on_hyphens=False)) if wrap else ANNOTATION_ENTRY
    return AnnotationKey(), label, {AnnotationKey: annotation_key_handler()}


def stadium_along(p0, p1, half):
    """the closed outline, in display coordinates, of a stadium whose axis runs from p0 to p1 and whose half width is half: a band along
    a sloping stretch of a curve, rounded at both ends"""
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float)
    d = (p1 - p0) / max(np.hypot(*(p1 - p0)), 1e-9)
    n = np.array([-d[1], d[0]])
    a = np.arctan2(n[1], n[0])
    t = np.linspace(0.0, np.pi, 17)
    end = [p1 + half * np.column_stack([np.cos(a - t), np.sin(a - t)])]
    start = [p0 + half * np.column_stack([np.cos(a + np.pi - t), np.sin(a + np.pi - t)])]
    out = np.concatenate(end + start)
    return np.concatenate([out, out[:1]])


def label_lines(label):
    """the label in one line, and in two to four lines of the most even lengths, broken at its spaces; a no-break space (U+00A0) keeps
    its neighbours on one line, as in F′ = 1"""
    words = [w for w in label.split(" ") if w]
    out = [" ".join(words)]
    for n in (2, 3, 4):
        if len(words) >= n:
            cuts = min(itertools.combinations(range(1, len(words)), n - 1), key=lambda c: max(
                len(" ".join(words[a:b])) for a, b in zip((0,) + c, c + (len(words),))))
            out.append("\n".join(" ".join(words[a:b]) for a, b in zip((0,) + cuts, cuts + (len(words),))))
    return out


def approaches_around(poly, k=24):
    """the places on a closed polygon (display) at which a block arrow may point, each (point, direction): k points along it, each with
    the direction toward the middle of the polygon and two at 30 degrees from it"""
    poly = np.asarray(poly, float)
    c = 0.5 * (poly.min(0) + poly.max(0))
    edge = _dense(poly, max(1e-9, np.sum(np.hypot(*np.diff(poly, axis=0).T)) / k))
    out = []
    for p in edge[::max(1, len(edge) // k)]:
        d = c - p
        if np.hypot(*d) < 1e-9:
            continue
        d = d / np.hypot(*d)
        for a in (0.0, np.pi / 6, -np.pi / 6):
            out.append((tuple(p), (d[0] * np.cos(a) - d[1] * np.sin(a), d[0] * np.sin(a) + d[1] * np.cos(a))))
    return out


def annotate(ax, polys, label, tip_gaps=(2.5, 5.0, 8.0), clear_pt=5.0, drawn=None):
    """the annotation of a figure other than a level scheme: an outline along each closed polygon of polys (display coordinates of the
    figure as drawn now), and one block arrow with the label that points at one of them. Of the places at which the arrow, its shadow and
    its label lie inside the axes and cover no text, no legend and no annotation of the figure, the one taken has the fewest plotted points
    under it, then the fewest plotted points and texts within clear_pt; refused when there is none. drawn gives the outlines when they are
    already drawn, as when several annotations share a panel and all outlines come first. Returns (outlines, arrow, name)"""
    fig = ax.figure
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    px = fig.dpi / 72
    outlines = list(drawn) if drawn is not None else [outline(ax, p) for p in polys]
    fig.canvas.draw()
    legends = [c for a in fig.axes for c in a.get_children() if isinstance(c, Legend)] + list(fig.legends)
    texts = [t.get_window_extent(r) for t in _texts(fig)] + [g.get_window_extent(r) for g in legends]
    data = np.concatenate([_data_points(a) for a in fig.axes if a.get_visible()] + [np.zeros((0, 2))])
    shapes = [_display(o) for o in outlines]
    all_outlines, all_arrows, _ = annotation_parts(fig)
    shapes += [_display(o) for o in all_outlines if not any(o is q for q in outlines)]       # every other annotation of the figure
    arrows = [_display(a) for a in all_arrows]
    frame = ax.get_window_extent(r).padded(-px)
    w, gap, rim, near = 0.5 * outline_width() * px, ANNOTATION_GAP_PT * px, 0.5 * BLOCK_EDGE_PT * px, clear_pt * px
    probe = ax.text(0, 0, "", fontsize=ANNOTATION_PT, fontweight="bold", multialignment="center")
    inv = ax.transData.inverted()
    best, order = None, 0

    def under(path, box, margin):
        """the plotted points under the arrow or its name, or within margin of them"""
        if not len(data):
            return 0.0
        hit = path.contains_points(data, radius=2 * margin) | path.contains_points(data, radius=-2 * margin)
        b = box.padded(margin)
        hit |= (data[:, 0] > b.x0) & (data[:, 0] < b.x1) & (data[:, 1] > b.y0) & (data[:, 1] < b.y1)
        return float(np.sum(hit))
    for q in shapes:
        for (P, d), tip_gap, beside, text in ((a, g_, b, t) for a in approaches_around(q) for g_ in tip_gaps for b in (0, 1, -1)
                                              for t in label_lines(label)):
            order += 1
            d = np.array(d)
            tip = np.array(P) - (w + tip_gap * px) * d
            poly = block_polygon(tip, d, px)
            path, shade = Path(poly), Path(shadow_polygon(poly, px))
            if not all(frame.contains(*v) for v in np.concatenate([poly, shadow_polygon(poly, px)])):
                continue
            if any(path.intersects_bbox(b.padded(gap + rim), filled=True) or shade.intersects_bbox(b.padded(gap), filled=True) for b in texts):
                continue
            edge = _dense(poly, px)
            if any(_segment_distance(edge, s) < w + rim + gap or Path(s).contains_point(tip) for s in shapes) or \
                    any(path.intersects_path(Path(a), filled=True) or _segment_distance(edge, a) < 2 * rim + gap for a in arrows):
                continue
            x, y, ha, va = name_anchor(0.5 * (poly[3] + poly[4]), d, px, beside)
            probe.set_text(text)
            probe.set_ha(ha)
            probe.set_va(va)
            probe.set_position(tuple(inv.transform((x, y))))
            box = probe.get_window_extent(r)
            if not (frame.x0 <= box.x0 and box.x1 <= frame.x1 and frame.y0 <= box.y0 and box.y1 <= frame.y1) or \
                    any(_overlap(box.padded(1.0), b) > 0 for b in texts) or path.intersects_bbox(box.padded(gap + rim), filled=True) or \
                    shade.intersects_bbox(box.padded(gap), filled=True) or \
                    any(Path(s).intersects_bbox(box.padded(w + gap), filled=False) or Path(s).contains_point(box.p0) for s in shapes) or \
                    any(Path(a).intersects_bbox(box.padded(gap + rim), filled=True) for a in arrows):
                continue
            cost = under(path, box, 0.0)
            if best is not None and cost > best[0][0]:
                continue
            crowd = under(path, box, near) + 3.0 * sum(1 for b in texts if _overlap(box.padded(near), b) > 0 or
                                                         path.intersects_bbox(b.padded(near), filled=True))
            score = (cost, crowd, order)
            if best is None or score < best[0]:
                best = (score, tip, d, beside, text)
    probe.remove()
    if best is None:
        raise FigureError("no free place for the block arrow of %r" % label)
    _, tip, d, beside, text = best
    arrow, name = block_arrow(ax, tip, d, text, beside)
    return outlines, arrow, name


def annotation_color_problems(fig):
    """the lines, patches, texts and plainly colored collections other than the annotations and their sample in a legend that take the
    annotation red, whose one meaning is what a chapter adds (a color map is not read)"""
    from matplotlib.collections import Collection
    from matplotlib.lines import Line2D
    from matplotlib.patches import Patch
    getters = {Line2D: ("get_color", "get_markeredgecolor", "get_markerfacecolor"), Patch: ("get_edgecolor", "get_facecolor"),
               matplotlib.text.Text: ("get_color",), Collection: ("get_edgecolor", "get_facecolor")}
    out = []
    for a in fig.findobj(lambda a: isinstance(a, tuple(getters))):
        if (a.get_gid() or "").startswith("annotation") or not a.get_visible():
            continue
        if (isinstance(a, matplotlib.text.Text) and not a.get_text().strip()) or (isinstance(a, Collection) and a.get_array() is not None):
            continue
        kind = next(k for k in getters if isinstance(a, k))
        colors = [c for g in getters[kind] for c in np.atleast_2d(matplotlib.colors.to_rgba_array(getattr(a, g)()))]
        if any(c[3] > 0 and matplotlib.colors.to_hex(c) == ANNOTATION.lower() for c in colors):
            out.append("%s takes the annotation red, which means only what a chapter adds" % type(a).__name__)
    return out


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
    legends = [c for ax in fig.axes for c in ax.get_children() if isinstance(c, Legend)] + list(fig.legends)
    problems = annotation_color_problems(fig) + annotation_problems(fig, renderer, texts, [g.get_window_extent(renderer) for g in legends])
    if problems:
        raise FigureError(problems[0])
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
