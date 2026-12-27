"""The one figure style of the study. Every plotting script imports it, draws with it, and saves through save(), which refuses a figure that
breaks a rule:

  - the printed width is 8.6 cm (one column) or 17.8 cm (two columns), everything drawn fits in it, and no text is smaller than 6.5 pt;
  - every visible axis carries a label, and a figure of several panels labels them (a), (b), ...;
  - no two pieces of text overlap, and no legend lies over plotted data; in a figure marked with TEXT_OFF_DATA (fig.set_gid), no text of a
    data panel lies on a plotted curve or point either;
  - colors come from the Okabe-Ito palette with the meanings of COLOR below, the same in every figure of the repository;
  - the annotations of what a chapter adds, a dashed outline and a block arrow with its name (outline() and block_arrow()), are in
    ANNOTATION, a red that nothing else takes: the dashes of an outline over a black border, and a block arrow of flat red with a thin
    black edge and a soft drop shadow, a triangular head on a straight shaft of one width (or, where no straight arrow fits, a shaft on a
    gentle arc of constant curvature), without highlight or gloss; each block arrow is short and very wide, within BLOCK_LENGTH_PT and
    BLOCK_WIDTH_PT, and carries its name; and no annotation covers a text, a legend or another annotation;
  - the files are PDF and a 300 dpi PNG, cut tight with a white margin of 0.25 inch.

The look is set once, in setup(): one sans-serif face in three sizes (TEXT_MIN_PT for the smallest texts of a drawing, TICK_PT for the
numbers of the axes, LABEL_PT for the labels of the axes and the panels), frames and ticks in a gray lighter than the ink of the text and the
data and only on the sides of an axes that carry a scale, and a small set of line weights (FRAME_PT for the frames and the finest lines,
DATA_PT for the curves). Arrows are drawn by Arrow, whose head is a slender filled triangle, solid whatever the line style of the arrow.
"""
import functools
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
# results, which never show a tone. The dark-state pump of the optics page (docs/OPTICS.md), the line of a second drive of the EOM, takes
# the sky blue in the level schemes, which never show a recoil: its CIEDE2000 difference from every other tone and dark state is 21 or more
# (12 or more under the three forms of color blindness of Machado et al.), and it drives the one transition that no other tone drives.
COLOR = {
    "control": OKABE_ITO["blue"],                 # the forward carrier of the electro-optic modulator
    "probe": OKABE_ITO["bluish_green"],           # the backward +1 sideband
    "F = 1 repumper": TOL_MUTED["indigo"],        # the forward +1 sideband
    "F = 2 repumper": TOL_MUTED["olive"],         # the backward carrier
    "dark-state pump": OKABE_ITO["sky_blue"],     # the forward +1 sideband of a second drive of the electro-optic modulator
    "pump laser": OKABE_ITO["sky_blue"],          # the same pump from an additional laser (chapter 12), never in one figure with the other
    "second probe": TOL_MUTED["indigo"],          # the probe of the second cooling channel (chapter 34), never in one figure with the F = 1 repumper
    "second control": TOL_MUTED["indigo"],        # the further control of a tripod (chapter 44), never in one figure with these two
    "interference sublevel": OKABE_ITO["vermilion"],     # the first (clock) Lambda system and its dark state
    "second dark state": OKABE_ITO["reddish_purple"],   # the second Lambda system and its dark state, from chapter 6
    "master equation": OKABE_ITO["black"],        # an exact numerical solution: the master equation or a diagonalization
    "diagonalization": OKABE_ITO["black"],
    "closed form": OKABE_ITO["orange"],
    "D2 line": "#8C510A",                         # the D2 line beside the D1 line, which is black: the dark brown of ColorBrewer's BrBG
    "reduced recoil": OKABE_ITO["sky_blue"],
    "lattice light": "#E31A1C",                   # the 1064 nm light in the drawings of the apparatus, a red apart from the annotation
    "carrier, one AOM pass": "#DDCC77",           # in the drawings of the optics, between the acousto-optic modulator and the mirror,
    "sideband, one AOM pass": "#882255",          # the carrier and the +1 sideband shifted by f_A/2 (P. Tol's sand and wine)
}
BEAM_HEAD = dict(ms=5.5, ls="none", zorder=4)     # the arrowheads that give the direction of a beam in the drawings of the optics,
                                                # as opaque as the beams
# The annotations of a figure mark what its chapter adds to the model of the previous chapter, and nothing else. They take one red, a
# crimson used for nothing else, apart from the vermilion and the reddish purple of the dark states (CIEDE2000 differences 23 and 29, still
# 12 and 33 under deuteranopia, G. M. Machado et al., IEEE Trans. Vis. Comput. Graph. 15, 1291 (2009)) and from every tone; and two shapes
# that nothing else in a figure takes, so that the color is never the only cue: a dashed outline around what is added (outline()), each
# dash bordered in black, and a short, very wide block arrow of flat red, straight, with a thin black edge and a soft drop shadow, that points
# at it, with its name in bold beside the tail (block_arrow()). The black borders also keep them apart from the vermilion marks of the dark
# states, which have none.
ANNOTATION = "#C8102E"
ANNOTATION_MEANING = "what this chapter adds to the model of the previous chapter"
SIDEBAND = {0: "carrier", 1: "+1 sideband", -1: "-1 sideband", "second +1": "+1 sideband of the second drive", "laser": "an additional laser", "own": "a modulator of its own"}
TONE_PALETTE = [OKABE_ITO["blue"], OKABE_ITO["bluish_green"], TOL_MUTED["olive"], TOL_MUTED["indigo"],
                OKABE_ITO["sky_blue"]]                                   # the colors a tone may take
# each tone of the repository: its sideband of the electro-optic modulator and its direction (+1 forward along +z, -1 backward along -z).
# The dark-state pump is the +1 sideband of a second drive of the same modulator (docs/OPTICS.md) or an additional laser (chapter 12). The second probe of chapter 34 has a modulator of its own
TONES = {"control": (0, +1), "probe": (1, -1), "F = 1 repumper": (1, +1), "F = 2 repumper": (0, -1),
         "dark-state pump": ("second +1", +1), "pump laser": ("laser", +1), "second probe": ("own", -1), "second control": ("own", +1)}


def tone_color(name):
    """the color of a tone of TONES, one per tone"""
    return COLOR[name]
DASHED = (0, (4.0, 2.0))
DOTTED = (0, (1.0, 1.5))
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
BLOCK_PT = dict(length=28.0, width=18.0, body=9.0, head=10.0)    # a block arrow: its length from its point to the middle of its tail, the
                                                                  # widths of its head and of its shaft, and the length of its head, points:
                                                                  # the proportions of a block arrow of a slide, its shaft half as wide as
                                                                  # its head and its point a right angle
BLOCK_LENGTH_PT, BLOCK_WIDTH_PT = (22.0, 36.0), (15.0, 24.0)     # the bounds of the length and of the width of a block arrow: short, and
                                                                  # at least seven times as wide as the widest arrow of a level scheme
BLOCK_BEND = 0.3                                    # the turn of the shaft of a block arrow on a gentle arc, from its tail to its head, radians,
                                                    # taken only where no straight arrow fits (annotate)
BLOCK_SAMPLES = 16                                  # the points along each side of the shaft
BLOCK_EDGE_PT = 0.6                                 # the thin black edge of a block arrow, points
SHADOW_PT, SHADOW_COLOR, SHADOW_ALPHA = (1.4, -1.6), "#202020", 0.35  # the drop shadow of a block arrow: its offset to the right and down,
                                                                      # points, its gray and its opacity where it is darkest
SHADOW_BLUR_PT = 1.4                                # the soft edge of the shadow, over which it fades out, points
SHADOW_RINGS = 8                                    # the shadow is the arrow drawn faintly at its offset and moved by half and by all of
                                                    # SHADOW_BLUR_PT in SHADOW_RINGS directions: a vector blur in every file
BENDS = ((0,), (1, -1))                             # the shafts tried in turn by the placements of block arrows: straight, then on a gentle
                                                    # arc to either side where no straight arrow fits
ANNOTATION_PT = 7.5                                # the size of the bold name of a block arrow
ANNOTATION_GAP_PT = 0.75                            # the least distance from an annotation to a text or to another annotation, points
NAME_GAP_PT = 3.0                                   # the distance from the tail of a block arrow to its name, beyond its shadow, points
GID_OUTLINE, GID_ARROW, GID_NAME, GID_KEY = "annotation:outline", "annotation:arrow", "annotation:name", "annotation:legend"
GID_PART = "annotation:part"                        # the black border of an outline, and the shadow and the edge of a block arrow
TEXT_OFF_DATA = "texts off data"                    # the gid of a figure whose texts keep off its plotted curves and points (check)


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


@functools.lru_cache(maxsize=64)
def _block_shape(length, width, body, head, bend):
    """the outline of a block arrow in points, with its point at the origin and its head along +x (block_polygon): the block arrow of a
    slide. The head is an isosceles triangle of base width and length head, its base square to the shaft. The shaft, of the constant width
    body, leaves the middle of that base and runs straight back to a square tail (bend 0), or on a circular arc that turns by BLOCK_BEND
    from the tail to the head, curving back to the right of the arrow (bend +1) or to its left (bend -1). The length of the shaft is the one
    that puts the middle of the tail at the distance length from the point"""
    nb = BLOCK_SAMPLES

    def axis(S):
        """the axis of the shaft at nb points from the base of the head (sigma = 0) back to its tail (sigma = S), and its unit tangent
        toward the head"""
        sig = np.linspace(0.0, S, nb)
        k = bend * BLOCK_BEND / S
        a = k * sig
        c = np.column_stack([-head - np.sin(a) / k, -(1.0 - np.cos(a)) / k]) if abs(k) > 1e-12 else \
            np.column_stack([-head - sig, 0.0 * sig])
        return c, np.column_stack([np.cos(a), np.sin(a)])
    lo, hi = 1e-3, 4.0 * length + head
    for _ in range(60):                               # the length of the shaft that puts the middle of its tail at the distance length
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if np.hypot(*axis(mid)[0][-1]) < length else (lo, mid)
    c, t = axis(0.5 * (lo + hi))
    n = 0.5 * body * np.column_stack([-t[:, 1], t[:, 0]])          # the half width, on the left of the arrow
    return np.concatenate([[(0.0, 0.0), (-head, 0.5 * width)], c + n, (c - n)[::-1], [(-head, -0.5 * width), (0.0, 0.0)]])


def block_polygon(tip, direction, px, size=None, bend=0):
    """the vertices, in display coordinates, of a block arrow with its point at tip and its head along direction, of the lengths and widths
    of size (default BLOCK_PT, points), px pixels per point, its shaft straight (bend 0) or on a gentle arc that curves back to the right of
    the arrow (bend +1) or to its left (-1) (_block_shape). The order is fixed: the point, the corner of the head on the left, the left side
    of the shaft from the head to the tail, the right side back to the head, the corner of the head on the right, and the point again; the
    k-th point of the left side and the k-th from the end of the right side lie across the shaft from each other"""
    s = dict(BLOCK_PT, **(size or {}))
    d = np.asarray(direction, float)
    d = d / np.hypot(*d)
    v = _block_shape(float(s["length"]), float(s["width"]), float(s["body"]), float(s["head"]), int(np.sign(bend)))
    return np.asarray(tip, float) + px * (v[:, :1] * d + v[:, 1:] * np.array([-d[1], d[0]]))


def _sides(poly):
    """the left and the right side of the shaft of a block arrow of vertices poly, as pairs of points across the shaft from the head to the
    tail"""
    poly = np.asarray(poly, float)
    k = (len(poly) - 4) // 2
    return poly[2:2 + k], poly[len(poly) - 3 - np.arange(k)]


def block_tail(poly):
    """the middle of the tail of a block arrow of vertices poly"""
    poly = np.asarray(poly, float)
    return 0.5 * (poly[len(poly) // 2 - 1] + poly[len(poly) // 2])


def block_heading(poly):
    """the unit direction in which the head of a block arrow of vertices poly points"""
    poly = np.asarray(poly, float)
    d = poly[0] - 0.5 * (poly[1] + poly[-2])
    return d / np.hypot(*d)


def _tail_frame(poly):
    """(the middle of the tail, the unit direction of the shaft at its tail toward the head, the width of the tail in the units of poly)"""
    left, right = _sides(poly)
    axis = 0.5 * (left + right)
    k = len(axis)
    d = axis[-1 - max(1, k // 4)] - axis[-1]
    return block_tail(poly), d / np.hypot(*d), float(np.max(np.hypot(*(left - right)[-max(1, k // 3):].T)))


def block_shape_problems(poly):
    """the breaches of the shape of a block arrow of vertices poly (block_polygon, in any coordinates of equal scales): a shaft that tapers
    or widens, one that turns by more than BLOCK_BEND or not on one circle, and a head that is not symmetric about the shaft or not wider
    than it"""
    poly = np.asarray(poly, float)
    if len(poly) < 8 or len(poly) % 2:
        return ["a block arrow of another shape than a head on a shaft"]
    out = []
    left, right = _sides(poly)
    w = np.hypot(*(left - right).T)
    if np.ptp(w) > 0.02 * np.mean(w):
        out.append("a block arrow whose shaft tapers or widens")
    axis = np.diff(0.5 * (left + right), axis=0)
    angle = np.unwrap(np.arctan2(axis[:, 1], axis[:, 0]))
    turns = np.diff(angle)
    if abs(angle[-1] - angle[0]) > BLOCK_BEND + 0.02 or (len(turns) and np.ptp(turns) > 0.01):
        out.append("a block arrow whose shaft bends more than a gentle arc, or not on one circle")
    a, b, tip = poly[1], poly[-2], poly[0]
    if abs(np.hypot(*(a - tip)) - np.hypot(*(b - tip))) > 0.02 * np.hypot(*(a - b)) or \
            np.hypot(*(0.5 * (a + b) - 0.5 * (left[0] + right[0]))) > 0.02 * np.hypot(*(a - b)):
        out.append("a block arrow whose head is not symmetric about its shaft")
    if np.hypot(*(a - b)) < 1.5 * np.mean(w):
        out.append("a block arrow whose head is not wider than its shaft")
    return out


def shadow_polygon(poly, px):
    """the drop shadow of a block arrow of vertices poly: the arrow moved SHADOW_PT, to the right and down; its soft edge reaches
    SHADOW_BLUR_PT further (shadow_copies)"""
    return np.asarray(poly, float) + np.array(SHADOW_PT) * px


def shadow_copies(poly, px):
    """the faint copies of the drop shadow whose sum is the soft shadow: at the offset of the shadow, and moved by half and by all of
    SHADOW_BLUR_PT in SHADOW_RINGS directions"""
    base = shadow_polygon(poly, px)
    a = 2 * np.pi * (np.arange(SHADOW_RINGS) + 0.5) / SHADOW_RINGS
    rings = [f * SHADOW_BLUR_PT * px * np.array([np.cos(x), np.sin(x)]) for f in (0.5, 1.0) for x in a]
    return [base] + [base + o for o in rings]


def shadow_each():
    """the opacity of each copy of the shadow, so that where they all overlap the shadow has SHADOW_ALPHA"""
    return 1.0 - (1.0 - SHADOW_ALPHA) ** (1.0 / (1 + 2 * SHADOW_RINGS))


def reach_inside(poly, px, frame):
    """whether a block arrow of vertices poly and its soft shadow lie inside the display box frame"""
    poly = np.asarray(poly, float)
    off, blur = np.array(SHADOW_PT) * px, SHADOW_BLUR_PT * px
    lo = np.minimum(poly.min(0), poly.min(0) + off - blur)
    hi = np.maximum(poly.max(0), poly.max(0) + off + blur)
    return frame.x0 <= lo[0] and frame.y0 <= lo[1] and hi[0] <= frame.x1 and hi[1] <= frame.y1


def bounds_near(a, b, margin):
    """whether the bounding boxes of the point sets a and b (N x 2) come within margin of each other"""
    return not (a[:, 0].max() + margin < b[:, 0].min() or b[:, 0].max() + margin < a[:, 0].min() or
                a[:, 1].max() + margin < b[:, 1].min() or b[:, 1].max() + margin < a[:, 1].min())


def name_anchor(tail, direction, px, beside=0, body=None):
    """where the name of a block arrow stands: NAME_GAP_PT behind the end of its tail (beside=0), or as far beside the tail, on the left
    (+1) or on the right (-1) of the arrow, from the edge of its tail of width body (points, default that of BLOCK_PT); direction is that
    of the body at its tail, toward the head; returns (x, y, ha, va) in display coordinates"""
    d = np.asarray(direction, float)
    d = d / np.hypot(*d)
    u = -d if beside == 0 else beside * np.array([-d[1], d[0]])
    off = NAME_GAP_PT if beside == 0 else NAME_GAP_PT + 0.5 * (BLOCK_PT["body"] if body is None else body)
    x, y = np.asarray(tail, float) + off * px * u
    e = u if beside == 0 else u - d                    # the name runs away from the arrow, and beside it away from the head
    ha = "left" if e[0] > 0.38 else "right" if e[0] < -0.38 else "center"
    va = "bottom" if e[1] > 0.38 else "top" if e[1] < -0.38 else "center"
    return x, y, ha, va


def name_place(poly, px, beside=0):
    """where the name of the block arrow of vertices poly (display coordinates) stands (name_anchor): behind or beside the end of its tail,
    along the direction of its body there; returns (x, y, ha, va)"""
    tail, d, width = _tail_frame(poly)
    return name_anchor(tail, d, px, beside, body=width / px)


def name_text(ax, x, y, text, ha="center", va="center", zorder=9.0):
    """the name of an annotation at the data point (x, y): bold, in the annotation red, with a thin white halo that keeps it legible where it
    crosses a line"""
    return ax.text(x, y, text, color=ANNOTATION, fontsize=ANNOTATION_PT, fontweight="bold", ha=ha, va=va, multialignment="center",
                   zorder=zorder, gid=GID_NAME, path_effects=[matplotlib.patheffects.withStroke(linewidth=2.2, foreground="white")])


def _block_artists(poly, px, to=None, zorder=9.0, edge_pt=None):
    """the artists of a block arrow of vertices poly (display coordinates, px pixels per point), their vertices mapped by to (unchanged
    when None): the soft drop shadow beneath it (a collection of its faint copies), the body in flat red, and its thin black edge, with
    round joins"""
    from matplotlib.collections import PolyCollection
    from matplotlib.patches import Polygon
    to = to or (lambda v: v)
    shadow = PolyCollection([to(q) for q in shadow_copies(poly, px)], facecolors=SHADOW_COLOR, edgecolors="none", linewidths=0.0,
                            alpha=shadow_each(), zorder=zorder - 0.03, gid=GID_PART)
    body = Polygon(to(poly), closed=True, facecolor=ANNOTATION, edgecolor="none", lw=0.0, zorder=zorder, gid=GID_ARROW)
    edge = Polygon(to(poly), closed=True, fill=False, edgecolor=INK, lw=BLOCK_EDGE_PT if edge_pt is None else edge_pt, joinstyle="round",
                   zorder=zorder + 0.02, gid=GID_PART)
    return shadow, body, edge


def block_arrow(ax, tip, direction, name, beside=0, size=None, zorder=9.0, bend=0):
    """the block arrow of an annotation, with its point at tip (display coordinates of the figure of ax as drawn now) and its head along
    direction, its shaft straight (bend 0) or on a gentle arc that curves back to the right (bend +1) or to the left (-1) (block_polygon),
    and its name beside its tail (name_place): a flat red arrow with a thin black edge and a soft drop shadow. All is stored in data
    coordinates. Returns (arrow, name); refused without a name"""
    if not name or not name.strip():
        raise FigureError("a block arrow without its name")
    px = ax.figure.dpi / 72
    poly = block_polygon(tip, direction, px, size, bend)
    inv = ax.transData.inverted()
    shadow, p, edge = _block_artists(poly, px, inv.transform, zorder)
    ax.add_artist(shadow)
    ax.add_patch(p)
    ax.add_patch(edge)
    x, y, ha, va = name_place(poly, px, beside)
    t = name_text(ax, *inv.transform((x, y)), name, ha=ha, va=va, zorder=zorder)
    p.annotation_name, p.annotation_parts, t.annotation_arrow = t, [shadow, edge], p
    return p, t


def move_block(p, poly):
    """a block arrow moved onto the vertices poly (display coordinates), with its shadow and its edge"""
    inv = p.axes.transData.inverted()
    shadow, edge = p.annotation_parts
    px = p.figure.dpi / 72
    p.set_xy(inv.transform(poly))
    shadow.set_verts([inv.transform(q) for q in shadow_copies(poly, px)])
    edge.set_xy(inv.transform(poly))


KEY_PT = dict(width=7.6, body=3.8, head=4.2)        # the block arrow of the sample in a legend: the proportions of BLOCK_PT, smaller


class AnnotationKey:
    """the sample of the annotations in a legend, drawn by the handler of annotation_key_handler(): a short black line in a dashed outline,
    and a block arrow that points at it"""


def annotation_key_handler():
    """the legend handler of AnnotationKey, for the handler_map of a legend: the sample fills the width of the handle, in points, and
    draws the outline and the block arrow of the figure, straight, flat red with its black edge and its drop shadow, at a smaller scale"""
    from matplotlib.legend_handler import HandlerBase
    from matplotlib.lines import Line2D
    from matplotlib.patches import Polygon

    class Handler(HandlerBase):
        def create_artists(self, legend, orig_handle, xdescent, ydescent, width, height, fontsize, trans):
            x0, cy = -xdescent, 0.5 * height - ydescent
            box = (x0 + 0.58 * width, cy - 3.4, x0 + width - 0.8, cy + 3.4)
            poly = block_polygon((box[0] - 1.4, cy), (1.0, 0.0), 1.0, dict(KEY_PT, length=min(11.0, 0.55 * width - 1.5)))
            shadow, body, edge = _block_artists(poly, 0.6, edge_pt=0.45)
            edge_w, red_w = 2.0, 1.3
            dash = lambda lw: (0, (2.6 / lw, 2.4 / lw))
            key = [shadow, body, edge,
                   Polygon(stadium(*box), closed=True, fill=False, edgecolor=INK, lw=edge_w, linestyle=dash(edge_w), capstyle="round"),
                   Polygon(stadium(*box), closed=True, fill=False, edgecolor=ANNOTATION, lw=red_w, linestyle=dash(red_w), capstyle="round"),
                   Line2D([box[0] + 2.2, box[2] - 2.2], [cy, cy], color=INK, lw=1.1, solid_capstyle="butt")]
            for a in key:
                a.set_transform(trans)
                a.set_gid(GID_KEY)
            return key
    return Handler()


def block_size(patch):
    """the length of a block arrow from its point to the end of its tail and the width of its head, points, from its vertices as drawn"""
    v = patch.get_transform().transform(patch.get_xy()) * 72 / patch.figure.dpi
    return float(np.hypot(*(v[0] - block_tail(v)))), float(np.hypot(*(v[1] - v[-2])))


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
    poly = np.asarray(poly, float)
    a, d = poly[:-1], np.diff(poly, axis=0)
    k = np.maximum(1, np.ceil(np.hypot(d[:, 0], d[:, 1]) / step).astype(int))
    seg = np.repeat(np.arange(len(a)), k)
    t = (np.arange(k.sum()) - np.repeat(np.cumsum(k) - k, k) + 1.0) / np.repeat(k, k)
    return np.concatenate([poly[:1], a[seg] + t[:, None] * d[seg]])


def annotation_parts(fig):
    """the annotations of the figure: (outlines, block arrows, names), the artists of outline() and block_arrow() that are drawn"""
    found = {GID_OUTLINE: [], GID_ARROW: [], GID_NAME: []}
    for a in fig.findobj(lambda a: a.get_gid() in found):
        if a.get_visible() and (a.axes is None or a.axes.get_visible()):
            found[a.get_gid()].append(a)
    return found[GID_OUTLINE], found[GID_ARROW], found[GID_NAME]


def _footprints(p, px):
    """[(display polygon, half width of its line in pixels, filled)]: what an annotation covers on the page. An outline: its path, as
    wide as its black border; a block arrow: its shape with its edge, and its shadow with its soft edge"""
    if p.get_gid() == GID_OUTLINE:
        return [(_display(p), 0.5 * outline_width() * px, False)]
    poly = _display(p)
    return [(poly, 0.5 * BLOCK_EDGE_PT * px, True), (shadow_polygon(poly, px), SHADOW_BLUR_PT * px, True)]


def block_look_problems(p):
    """the breaches of the look of the block arrow p (block_arrow), as drawn: its shape (block_shape_problems); a body that is not flat,
    opaque red, a highlight, a gloss or anything else clipped to the body, an edge that is not thin and black, and a shadow that is not a
    soft, dark, half-transparent copy of the arrow beneath it, offset to the right and down by SHADOW_PT"""
    out = block_shape_problems(_display(p))
    parts = getattr(p, "annotation_parts", [])
    face = matplotlib.colors.to_rgba(p.get_facecolor())
    if not p.get_fill() or matplotlib.colors.to_hex(face) != ANNOTATION.lower() or face[3] < 1.0 or (p.get_alpha() or 1.0) < 1.0 or \
            p.get_hatch():
        out.append("a block arrow that is not flat, opaque red")
    for a in p.figure.findobj(lambda a: a is not p and a.get_visible()):
        clip = a.get_clip_path() if hasattr(a, "get_clip_path") else None
        if getattr(clip, "_patch", None) is p:
            out.append("a block arrow with a highlight, a gloss or a shade over its flat red")
            break
    edge = parts[-1] if len(parts) == 2 else None
    if edge is None or not edge.get_visible() or edge.get_fill() or matplotlib.colors.to_hex(edge.get_edgecolor()) != INK or \
            not 0.5 * BLOCK_EDGE_PT <= edge.get_linewidth() <= 2.0 * BLOCK_EDGE_PT:
        out.append("a block arrow without its thin black edge")
    shadow = parts[0] if len(parts) == 2 else None
    ok = shadow is not None and shadow.get_visible() and len(shadow.get_paths()) == 1 + 2 * SHADOW_RINGS and \
        0.0 < (shadow.get_alpha() or 1.0) < 1.0 and shadow.get_zorder() < p.get_zorder()
    if ok:
        dark = np.dot(matplotlib.colors.to_rgba_array(shadow.get_facecolor())[:, :3], (0.299, 0.587, 0.114))
        off = shadow.get_transform().transform(shadow.get_paths()[0].vertices).mean(0) - _display(p).mean(0)
        want = np.array(SHADOW_PT) * p.figure.dpi / 72
        ok = bool(np.all(dark < 0.3)) and np.hypot(*(off - want)) < 0.25 * np.hypot(*want)
    if not ok:
        out.append("a block arrow without its soft drop shadow beneath it, dark and offset to the right and down")
    return out


def annotation_problems(fig, renderer, texts, boxes=()):
    """the breaches of the rules of the annotations: a block arrow without its name, or longer, shorter, narrower or wider than the bounds;
    an outline or a block arrow (its shadow included) that covers one of the texts (its name included) or one of the boxes (display
    coordinates, such as a legend), or comes within ANNOTATION_GAP_PT of another annotation, or lies inside it; a name that covers an outline
    or another block arrow; an outline without its dashes or its black border; a block arrow of another look than a flat red head on a shaft
    with a thin black edge and a soft drop shadow (block_look_problems), or with a highlight; and a part not in its red"""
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
        out += block_look_problems(p)
        frame = p.axes.get_window_extent(renderer).padded(0.5)
        if p.get_clip_on() and not reach_inside(_display(p), px, frame):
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
    known = {id(a) for q in outlines + arrows for a in getattr(q, "annotation_parts", [])}
    if any(id(a) not in known for a in fig.findobj(lambda a: a.get_gid() == GID_PART and a.get_visible())):
        out.append("a part of an annotation that is neither the border of an outline nor the shadow or the edge of a block arrow, as a "
                   "highlight would be")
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


def label_box(probe, r, inv, sizes, text, x, y, ha, va):
    """the display box of the text, in the font of the probe, anchored at the display point (x, y) by ha and va: measured once for each
    text and anchor and stored in sizes, then moved, since a box moves with its anchor"""
    key = (text, ha, va)
    if key not in sizes:
        probe.set_text(text)
        probe.set_ha(ha)
        probe.set_va(va)
        probe.set_position(tuple(inv.transform((x, y))))
        sizes[key] = (probe.get_window_extent(r), x, y)
    box, x0, y0 = sizes[key]
    return box.translated(x - x0, y - y0)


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


def annotate(ax, polys, label, tip_gaps=(2.5, 5.0, 8.0), clear_pt=5.0, drawn=None, free=False):
    """the annotation of a figure other than a level scheme: an outline along each closed polygon of polys (display coordinates of the figure
    as drawn now), and one block arrow with the label that points at one of them, straight, or on a gentle arc to either side where that
    covers fewer plotted points than any straight arrow (BENDS). Of the places at which
    the arrow, its shadow and its label lie inside the axes and cover no text, no legend and no annotation of the figure, the one taken has
    the fewest plotted points under it (the points along its arrows, Arrow, and along the edges of its broad lines among them), then the
    fewest plotted points and texts within clear_pt; refused when there is none. drawn gives the outlines when they are already drawn, as
    when several annotations share a panel and all outlines come first. With free, only a place with nothing plotted under the arrow, its
    shadow and its label, and nothing outside the outline between its point and the outline or 4 pt beyond, is taken, so that it points at
    the outline alone; and none is refused. Returns (outlines, arrow, name)"""
    fig = ax.figure
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    px = fig.dpi / 72
    outlines = list(drawn) if drawn is not None else [outline(ax, p) for p in polys]
    fig.canvas.draw()
    legends = [c for a in fig.axes for c in a.get_children() if isinstance(c, Legend)] + list(fig.legends)
    texts = [t.get_window_extent(r) for t in _texts(fig)] + [g.get_window_extent(r) for g in legends]
    frame = ax.get_window_extent(r).padded(-px)
    near_frame = lambda b: _overlap(b, frame.padded(40 * px)) > 0           # only what lies near the axes can meet the arrow
    texts = [b for b in texts if near_frame(b)]
    data = np.concatenate([_data_points(a) for a in fig.axes if a.get_visible()] + [_arrow_points(a) for a in fig.axes if a.get_visible()]
                          + [_band_points(a) for a in fig.axes if a.get_visible()] + [np.zeros((0, 2))])
    reach = frame.padded(40 * px)
    data = data[(data[:, 0] > reach.x0) & (data[:, 0] < reach.x1) & (data[:, 1] > reach.y0) & (data[:, 1] < reach.y1)]
    shapes = [_display(o) for o in outlines]
    all_outlines, all_arrows, _ = annotation_parts(fig)
    shapes += [_display(o) for o in all_outlines if not any(o is q for q in outlines)]       # every other annotation of the figure
    arrows = [_display(a) for a in all_arrows]
    w, gap, rim, near = 0.5 * outline_width() * px, ANNOTATION_GAP_PT * px, 0.5 * BLOCK_EDGE_PT * px, clear_pt * px
    blur = SHADOW_BLUR_PT * px
    probe = ax.text(0, 0, "", fontsize=ANNOTATION_PT, fontweight="bold", multialignment="center")
    inv = ax.transData.inverted()
    best, order, sizes = None, 0, {}

    def under(path, box, margin):
        """the plotted points under the arrow or its name, or within margin of them"""
        if not len(data):
            return 0.0
        hit = path.contains_points(data, radius=2 * margin) | path.contains_points(data, radius=-2 * margin)
        b = box.padded(margin)
        hit |= (data[:, 0] > b.x0) & (data[:, 0] < b.x1) & (data[:, 1] > b.y0) & (data[:, 1] < b.y1)
        return float(np.sum(hit))
    for bends in BENDS:                     # a straight arrow, and one on a gentle arc only where it covers fewer plotted points
        if best is not None and best[0][0] == 0:
            break
        for q in shapes[:len(outlines)]:                       # the block arrow points at one of its own outlines
            for (P, d), tip_gap, bend, beside, text in ((a, g_, s_, b, t) for a in approaches_around(q) for g_ in tip_gaps for s_ in bends
                                                        for b in (0, 1, -1) for t in label_lines(label)):
                order += 1
                d = np.array(d)
                tip = np.array(P) - (w + tip_gap * px) * d
                poly = block_polygon(tip, d, px, bend=bend)
                path, shade = Path(poly), Path(shadow_polygon(poly, px))
                if not reach_inside(poly, px, frame):
                    continue
                if any(path.intersects_bbox(b.padded(gap + rim), filled=True) or shade.intersects_bbox(b.padded(gap + blur), filled=True)
                       for b in texts):
                    continue
                edge = _dense(poly, px)
                if any(bounds_near(poly, s, w + rim + gap) and (_segment_distance(edge, s) < w + rim + gap or Path(s).contains_point(tip))
                       for s in shapes) or \
                        any(bounds_near(poly, a, 2 * rim + gap) and (path.intersects_path(Path(a), filled=True) or
                                                              _segment_distance(edge, a) < 2 * rim + gap) for a in arrows):
                    continue
                x, y, ha, va = name_place(poly, px, beside)
                box = label_box(probe, r, inv, sizes, text, x, y, ha, va)
                if not (frame.x0 <= box.x0 and box.x1 <= frame.x1 and frame.y0 <= box.y0 and box.y1 <= frame.y1) or \
                        any(_overlap(box.padded(1.0), b) > 0 for b in texts) or path.intersects_bbox(box.padded(gap + rim), filled=True) or \
                        shade.intersects_bbox(box.padded(gap + blur), filled=True) or \
                        any(Path(s).intersects_bbox(box.padded(w + gap), filled=False) or Path(s).contains_point(box.p0) for s in shapes) or \
                        any(Path(a).intersects_bbox(box.padded(gap + rim), filled=True) for a in arrows):
                    continue
                cost = under(path, box, 0.0)
                if (best is not None and cost > best[0][0]) or (free and (cost > 0 or len(data) and (np.any(
                        shade.contains_points(data, radius=2 * blur) | shade.contains_points(data, radius=-2 * blur)) or
                        np.any((np.hypot(*(data - tip).T) < w + (tip_gap + 4.0) * px) & ~Path(q).contains_points(data))))):
                    continue
                crowd = under(path, box, near) + 3.0 * sum(1 for b in texts if _overlap(box.padded(near), b) > 0 or
                                                             path.intersects_bbox(b.padded(near), filled=True))
                score = (cost, int(bend != 0), crowd, order)
                if best is None or score < best[0]:
                    best = (score, tip, d, beside, text, bend)
    probe.remove()
    if best is None:
        raise FigureError("no free place for the block arrow of %r" % label)
    _, tip, d, beside, text, bend = best
    arrow, name = block_arrow(ax, tip, d, text, beside, bend=bend)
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
    if fig.get_gid() == TEXT_OFF_DATA:                   # no text of a data panel on a curve or a point, guide lines included
        for ax in axes:
            pts = _data_points(ax)
            for t in ax.texts:
                if t.get_visible() and t.get_text().strip() and t.get_gid() != "panel":
                    box = t.get_window_extent(renderer)
                    if any(box.contains(*xy) for xy in pts):
                        raise FigureError("text %r lies on plotted data" % t.get_text())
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


def _arrow_points(ax):
    """the display coordinates of points along the arrows (Arrow) of ax, a pixel apart, which a block arrow keeps off as it keeps off
    plotted points (annotate)"""
    pts = []
    for p in ax.patches:
        if isinstance(p, Arrow) and p.get_visible():
            a, b = p.get_transform().transform(np.array([p._convert_xy_units(q) for q in p._posA_posB], float))
            k = max(2, int(np.hypot(*(b - a))))
            pts.append(a + np.linspace(0.0, 1.0, k)[:, None] * (b - a))
    return np.concatenate(pts) if pts else np.zeros((0, 2))


def _band_points(ax):
    """the display coordinates of points along both edges of the lines of ax at least 2 pt wide, such as the shading of a level, a pixel
    apart, which a block arrow keeps off as it keeps off plotted points (annotate)"""
    pts = []
    px = ax.figure.dpi / 72
    for line in ax.get_lines():
        if not line.get_visible() or line.get_linewidth() < 2.0:
            continue
        xy = line.get_transform().transform(np.column_stack(line.get_data()).astype(float))
        for a, b in zip(xy[:-1], xy[1:]):
            d = b - a
            n = np.hypot(*d)
            if not np.isfinite(n) or n == 0:
                continue
            k = max(2, int(n))
            v = np.array([-d[1], d[0]]) / n * 0.5 * line.get_linewidth() * px
            run = a + np.linspace(0.0, 1.0, k)[:, None] * d
            pts += [run + v, run - v]
    return np.concatenate(pts) if pts else np.zeros((0, 2))


def save(fig, stem, margin_inch=0.25):
    """make the curves of the results smooth (core.curves), check the figure, then write stem.pdf and stem.png (300 dpi) with a white margin"""
    from . import curves
    curves.smooth(fig)
    check(fig)
    for ext in ("pdf", "png"):
        # no creation date in the file, so that a figure drawn again from the same results is the same file
        meta = {"CreationDate": None} if ext == "pdf" else {}
        fig.savefig("%s.%s" % (stem, ext), dpi=300, bbox_inches="tight", pad_inches=margin_inch, facecolor="white", metadata=meta)
    plt.close(fig)
