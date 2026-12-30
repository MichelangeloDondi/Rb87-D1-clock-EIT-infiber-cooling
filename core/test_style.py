"""Tests of core/style.py: each figure rule that save() enforces refuses a figure that breaks it, the annotations of what a chapter adds
among them, and a clean figure is written with a white margin."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import tempfile
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core import style
from core.checks import report, finish
import matplotlib.colors
import matplotlib.pyplot as plt


def refused(build):
    fig = build()
    try:
        style.check(fig)
    except style.FigureError:
        return True
    finally:
        plt.close(fig)
    return False


def clean():
    fig, ax = style.figure("one", 5.0)
    x = np.linspace(0, 1, 50)
    ax.plot(x, x ** 2, color=style.COLOR["master equation"], label="data")
    ax.set_xlabel("time (ms)")
    ax.set_ylabel("mean occupation ⟨n⟩")
    ax.legend(loc="upper left")
    return fig


def small_font():
    fig = clean()
    fig.axes[0].text(0.5, 0.5, "small", fontsize=5.0)
    return fig


def wrong_width():
    fig = clean()
    fig.set_figwidth(10 * style.CM)
    return fig


def too_wide():
    fig = clean()
    fig.axes[0].text(0.5, 0.5, "a label that runs far beyond the right edge of a one-column figure")
    return fig


def no_label():
    fig = clean()
    fig.axes[0].set_xlabel("")
    return fig


def overlap():
    fig = clean()
    fig.axes[0].text(0.6, 0.2, "first label")
    fig.axes[0].text(0.62, 0.2, "second label")
    return fig


def legend_on_data():
    fig, ax = style.figure("one", 5.0)
    x = np.linspace(0, 1, 50)
    ax.plot(x, 1 - x, label="falling")
    ax.set_xlabel("time (ms)")
    ax.set_ylabel("signal (V)")
    ax.legend(loc="upper left")
    return fig


def label_near_peak(on_curve, marked=True):
    """a narrow peak on a logarithmic scale with a label on its flank or clear of it, in a figure marked TEXT_OFF_DATA or not"""
    fig, ax = style.figure("one", 5.0)
    if marked:
        fig.set_gid(style.TEXT_OFF_DATA)
    x = np.linspace(-700, 700, 801)
    ax.plot(x, 1e-3 + 1 / (1 + ((x - 300) / 20) ** 2), color=style.COLOR["interference sublevel"])
    ax.text(380 if on_curve else -500, 0.03 if on_curve else 0.5, "×830", ha="left", va="center")
    ax.set(yscale="log", xlabel="probe offset (kHz)", ylabel="spectrum S/S₀")
    return fig


def unlabeled_panels():
    fig, axs = style.figure("two", 5.0, ncols=2)
    for ax in axs:
        ax.plot([0, 1], [0, 1])
        ax.set_xlabel("time (ms)")
        ax.set_ylabel("signal (V)")
    return fig


def arrow_profile(make):
    """the colors along the axis of a dashed, half-transparent horizontal arrow drawn by make(posA, posB, lw), rendered at 300 dpi: those
    inside its head, from a fifth to four fifths of the head's length back from the tip, and those along the middle of its line"""
    style.setup()
    fig = plt.figure(figsize=(8.6 * style.CM, 2.0 * style.CM), dpi=300)
    ax = fig.add_axes([0.0, 0.0, 1.0, 1.0])
    ax.set(xlim=(0.0, 10.0), ylim=(-1.0, 1.0))
    ax.axis("off")
    lw = 2.0
    ax.add_patch(make((1.0, 0.0), (9.0, 0.0), lw))
    fig.canvas.draw()
    img = np.asarray(fig.canvas.buffer_rgba())[..., :3].astype(float)
    (x0, y), (x1, _) = ax.transData.transform([(1.0, 0.0), (9.0, 0.0)])
    row = int(round(img.shape[0] - y))
    length = style.HEAD_PT[0] + style.HEAD_PT[1] * lw
    head = img[row, [int(round(x1 - f * length * 300 / 72)) for f in np.linspace(0.2, 0.8, 12)]]
    line = img[row, int(x0 + 0.2 * (x1 - x0)):int(x0 + 0.6 * (x1 - x0))]
    plt.close(fig)
    return head, line


def even_head(make):
    """the head of the arrow is one even shade, and its line keeps its dashes"""
    head, line = arrow_profile(make)
    return np.ptp(head, axis=0).max() < 4.0 and line.min() < 200.0 and line.max() > 250.0


def annotated(size=None, over=None, outline_style=None, name="the new part"):
    """the clean figure with an annotation: a dashed outline around a stretch of the curve, and a block arrow of the given size pointing at
    it from the left with its name behind the tail; over moves the arrow's point onto the center of a text ('xlabel', 'legend') or of the
    outline ('outline'), and outline_style replaces the dashes of the outline"""
    fig = clean()
    ax = fig.axes[0]
    fig.canvas.draw()
    (x0, y0), (x1, y1) = ax.transData.transform([(0.72, 0.42), (0.92, 0.58)])
    o = style.outline(ax, style.stadium(x0, y0, x1, y1))
    if outline_style is not None:
        o.set_linestyle(outline_style)
    tip = np.array([x0 - 3.0 * fig.dpi / 72, 0.5 * (y0 + y1)])
    if over == "outline":
        tip = np.array([0.5 * (x0 + x1), 0.5 * (y0 + y1)])
    elif over is not None:
        r = fig.canvas.get_renderer()
        box = (ax.xaxis.label if over == "xlabel" else ax.get_legend().get_texts()[0]).get_window_extent(r)
        tip = np.array([0.5 * (box.x0 + box.x1), 0.5 * (box.y0 + box.y1)])
    style.block_arrow(ax, tip, (1.0, 0.0), name, size=size)
    return fig


def raises(fn):
    try:
        fn()
    except style.FigureError:
        return True
    finally:
        plt.close("all")
    return False


def lab(color):
    """CIELAB of an sRGB color, D65 white"""
    c = np.array(matplotlib.colors.to_rgb(color))
    c = np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    xyz = np.array([[0.4124, 0.3576, 0.1805], [0.2126, 0.7152, 0.0722], [0.0193, 0.1192, 0.9505]]) @ c / np.array([0.95047, 1.0, 1.08883])
    f = np.where(xyz > (6 / 29) ** 3, np.cbrt(xyz), xyz / (3 * (6 / 29) ** 2) + 4 / 29)
    return np.array([116 * f[1] - 16, 500 * (f[0] - f[1]), 200 * (f[1] - f[2])])


def red_line():
    fig = clean()
    fig.axes[0].plot([0.2, 0.4], [0.8, 0.8], color=style.ANNOTATION)
    return fig


new_arrow = lambda a, b, lw: style.Arrow(a, b, lw=lw, color=style.COLOR["control"], alpha=0.5, linestyle=(0, (3.0 / lw, 2.0 / lw)))
old_arrow = lambda a, b, lw: style.FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=6, lw=lw, color=style.COLOR["control"], alpha=0.5,
                                                   linestyle=(0, (3.0 / lw, 2.0 / lw)), shrinkA=0, shrinkB=0)
report("a clean figure passes", not refused(clean))
report("a dashed, half-transparent arrow has a head of one even shade (style.Arrow), which the plain matplotlib arrow does not",
       even_head(new_arrow) and not even_head(old_arrow))
report("text below 6.5 pt is refused", refused(small_font))
report("a printed width other than 8.6 or 17.8 cm is refused", refused(wrong_width))
report("a drawing wider than its printed width is refused", refused(too_wide))
report("an axis without a label is refused", refused(no_label))
report("overlapping texts are refused", refused(overlap))
report("a legend over plotted data is refused", refused(legend_on_data))
report("in a figure marked TEXT_OFF_DATA a text on a curve is refused and one clear of it is drawn; an unmarked figure is not held to it",
       refused(lambda: label_near_peak(True)) and not refused(lambda: label_near_peak(False))
       and not refused(lambda: label_near_peak(True, marked=False)))
report("panels without (a), (b) labels are refused", refused(unlabeled_panels))
others = [style.OKABE_ITO["vermilion"], style.OKABE_ITO["reddish_purple"]] + list(style.OKABE_ITO.values()) + list(style.TOL_MUTED.values())
report("the annotation red is a red that no color of the figures takes, far from the vermilion and the reddish purple of the dark states",
       style.ANNOTATION.lower() not in {c.lower() for c in list(style.COLOR.values()) + others} and
       min(np.linalg.norm(lab(style.ANNOTATION) - lab(c)) for c in others) > 25.0 and
       abs(np.degrees(np.arctan2(lab(style.ANNOTATION)[2], lab(style.ANNOTATION)[1]))) < 30.0,
       "CIE76 distance to the vermilion %.0f, to the reddish purple %.0f" % (np.linalg.norm(lab(style.ANNOTATION) - lab(others[0])),
                                                                          np.linalg.norm(lab(style.ANNOTATION) - lab(others[1]))))
report("an annotation, a dashed outline and a short, wide block arrow with its name, passes; without a name the block arrow is refused",
       not refused(annotated) and raises(lambda: annotated(name=" ")))
outside = (dict(length=style.BLOCK_LENGTH_PT[1] + 5.0), dict(length=style.BLOCK_LENGTH_PT[0] - 3.0, head=5.0),
           dict(width=style.BLOCK_WIDTH_PT[0] - 3.0, body=4.0), dict(width=style.BLOCK_WIDTH_PT[1] + 4.0))
report("a block arrow longer, shorter, narrower or wider than the bounds is refused",
       all(refused(lambda s=s: annotated(size=s)) for s in outside))
report("a block arrow over the label of an axis or a legend, or over another annotation, is refused",
       refused(lambda: annotated(over="xlabel")) and refused(lambda: annotated(over="legend")) and refused(lambda: annotated(over="outline")))
report("an outline that is not dashed, and a line of another kind in the annotation red, are refused",
       refused(lambda: annotated(outline_style="-")) and refused(red_line))


def bare(part):
    """the annotated figure with the black border of its outline ('border') or the black edge of its block arrow ('edge') taken off"""
    fig = annotated()
    ax = fig.axes[0]
    o = next(p for p in ax.patches if p.get_gid() == style.GID_OUTLINE)
    a = next(p for p in ax.patches if p.get_gid() == style.GID_ARROW)
    (o.annotation_parts[0] if part == "border" else a.annotation_parts[-1]).set_visible(False)
    (o.annotation_parts[0] if part == "border" else a.annotation_parts[-1]).set_linewidth(0.0)
    return fig


def gray_contrast():
    """the gray levels (0 black, 1 white) of the red of a block arrow, of its black edge, and of the vermilion of the dark states, as a
    grayscale print renders them (luma of the sRGB values)"""
    luma = lambda c: float(np.dot(matplotlib.colors.to_rgb(c), (0.299, 0.587, 0.114)))
    return luma(style.ANNOTATION), luma(style.INK), luma(style.OKABE_ITO["vermilion"])


report("an outline without its black border, and a block arrow without its black edge, are refused",
       refused(lambda: bare("border")) and refused(lambda: bare("edge")))


def cut():
    """the annotated figure with its block arrow moved left until its tail reaches out of the axes, which cut it"""
    fig = annotated()
    ax = fig.axes[0]
    a = next(p for p in ax.patches if p.get_gid() == style.GID_ARROW)
    v = style._display(a)
    style.move_block(a, v - np.array([v[:, 0].min() - ax.get_window_extent().x0 + 4.0, 0.0]))
    return fig


def free():
    """the clean figure annotated by core.style.annotate around a stretch of its curve, the arrow placed in free space"""
    fig = clean()
    ax = fig.axes[0]
    fig.canvas.draw()
    to = ax.transData.transform
    style.annotate(ax, [style.stadium_along(to((0.3, 0.3)), to((0.5, 0.5)), 6.0 * fig.dpi / 72)], "a stretch of the curve")
    return fig


def crowded():
    """a small axes filled with text, where annotate finds no free place for the block arrow"""
    fig = clean()
    ax = fig.axes[0]
    for x in np.linspace(0.05, 0.95, 7):
        for y in np.linspace(0.05, 0.95, 9):
            ax.text(x, y, "text", transform=ax.transAxes, ha="center", va="center", fontsize=style.TEXT_MIN_PT)
    fig.canvas.draw()
    to = ax.transData.transform
    style.annotate(ax, [style.stadium_along(to((0.3, 0.3)), to((0.5, 0.5)), 6.0 * fig.dpi / 72)], "a stretch of the curve")
    return fig


report("a block arrow cut by the edge of its axes is refused, the same arrow inside them passes",
       refused(cut) and not refused(annotated))
report("core.style.annotate places the block arrow in free space and passes, and refuses where there is none",
       not refused(free) and raises(crowded))
def body_turn(v):
    """the angle by which the shaft of a block arrow of vertices v turns from its tail to its head, from the directions of its axis at
    both ends"""
    left, right = style._sides(v)
    axis = 0.5 * (left + right)
    t0, t1 = axis[-2] - axis[-1], axis[0] - axis[1]
    return abs(np.arctan2(t0[1], t0[0]) - np.arctan2(t1[1], t1[0]))


def design():
    """the block arrow of annotated() and the one of the legend sample of the annotations: each shaft is straight and of one width, the
    head points along the direction given; the arrow is flat red, with no part but its shadow and its edge; and the shadow is soft, the
    faint copies of the arrow at its offset and around it, beneath the arrow. Returns (the turn of the arrow, of the sample, the breaches
    of their shapes, the copies of the shadow, the parts of the arrow, the heading of the arrow, whether the shadow lies beneath it)"""
    fig = annotated()
    a = next(p for p in fig.axes[0].patches if p.get_gid() == style.GID_ARROW)
    v = style._display(a)
    shadow, _ = a.annotation_parts
    key, label, handler = style.legend_entry()
    leg = fig.axes[0].legend([key], [label], handler_map=handler, loc="lower right")
    fig.canvas.draw()
    sample = next(iter(leg.findobj(lambda c: c.get_gid() == style.GID_KEY and type(c).__name__ == "Polygon" and c.get_fill() and
                                   matplotlib.colors.to_hex(c.get_facecolor()) == style.ANNOTATION.lower())))
    out = (body_turn(v), body_turn(sample.get_xy()), style.block_shape_problems(v) + style.block_shape_problems(sample.get_xy()),
           len(shadow.get_paths()), len(a.annotation_parts), style.block_heading(v), shadow.get_zorder() < a.get_zorder())
    plt.close(fig)
    return out


def changed(how):
    """the annotated figure with its block arrow changed: 'light', a white band clipped to it, as the highlight of a glossy arrow,
    'taper', a shaft that narrows to half its width at the tail, 'bend', a shaft that turns by twice BLOCK_BEND, 'translucent', a body
    half transparent, or 'shadow', no shadow"""
    from matplotlib.collections import PolyCollection
    fig = annotated()
    ax = fig.axes[0]
    a = next(p for p in ax.patches if p.get_gid() == style.GID_ARROW)
    v = style._display(a)
    if how == "light":
        band = PolyCollection([ax.transData.inverted().transform(v[:len(v) // 2])], facecolors=[(1.0, 1.0, 1.0, 0.4)],
                              zorder=a.get_zorder() + 0.01)
        ax.add_collection(band)
        band.set_clip_path(a)
    elif how == "taper":
        k = (len(v) - 4) // 2
        for j, f in enumerate(1.0 - 0.5 * np.arange(k) / (k - 1)):
            p, q = 2 + j, len(v) - 3 - j
            mid = 0.5 * (v[p] + v[q])
            v[p], v[q] = mid + f * (v[p] - mid), mid + f * (v[q] - mid)
        style.move_block(a, v)
    elif how == "bend":
        saved = style.BLOCK_BEND
        try:
            style.BLOCK_BEND = 2 * saved
            style._block_shape.cache_clear()
            style.move_block(a, style.block_polygon(v[0], style.block_heading(v), fig.dpi / 72, bend=1))
        finally:
            style.BLOCK_BEND = saved
            style._block_shape.cache_clear()
    elif how == "translucent":
        a.set_alpha(0.6)
    elif how == "shadow":
        a.annotation_parts[0].set_visible(False)
    return fig


turn, sample_turn, shape, copies, parts, heading, beneath = design()
report("the block arrow is that of a slide: a straight shaft of one width under its head, which points along its direction, flat red with "
       "only its thin black edge and a soft shadow of faint copies beneath it; the legend sample has the same shape",
       turn < 1e-9 and sample_turn < 1e-9 and not shape and copies == 1 + 2 * style.SHADOW_RINGS and parts == 2 and beneath and
       np.allclose(heading, (1.0, 0.0), atol=1e-6), "the shaft turns by %.3g rad in the figure and %.3g in the legend" % (turn, sample_turn))
report("a block arrow with a highlight, a tapered or a strongly bent shaft, a translucent body or no shadow is refused",
       all(refused(lambda h=h: changed(h)) for h in ("light", "taper", "bend", "translucent", "shadow")) and not refused(annotated))
red, ink, verm = gray_contrast()
report("in grayscale the red of a block arrow reads apart from its black edge and from the vermilion",
       red - ink > 0.2 and verm - red > 0.15, "gray %.2f, edge %.2f, vermilion %.2f" % (red, ink, verm))
with tempfile.TemporaryDirectory() as tmp:
    style.save(clean(), os.path.join(tmp, "f"))
    img = plt.imread(os.path.join(tmp, "f.png"))
    edge = np.concatenate([img[:10].reshape(-1, img.shape[2]), img[-10:].reshape(-1, img.shape[2])])
    report("saved as PDF and PNG with a white margin", os.path.exists(os.path.join(tmp, "f.pdf")) and np.all(edge[:, :3] > 0.999))
finish()
