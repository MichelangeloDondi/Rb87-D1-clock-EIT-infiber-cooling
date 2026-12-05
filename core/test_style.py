"""Tests of core/style.py: each figure rule that save() enforces refuses a figure that breaks it, and a clean figure is written with a white
margin."""
import os
import sys
import tempfile
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core import style
from core.checks import report, finish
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


def unlabeled_panels():
    fig, axs = style.figure("two", 5.0, ncols=2)
    for ax in axs:
        ax.plot([0, 1], [0, 1])
        ax.set_xlabel("time (ms)")
        ax.set_ylabel("signal (V)")
    return fig


report("a clean figure passes", not refused(clean))
report("text below 6.5 pt is refused", refused(small_font))
report("a printed width other than 8.6 or 17.8 cm is refused", refused(wrong_width))
report("a drawing wider than its printed width is refused", refused(too_wide))
report("an axis without a label is refused", refused(no_label))
report("overlapping texts are refused", refused(overlap))
report("a legend over plotted data is refused", refused(legend_on_data))
report("panels without (a), (b) labels are refused", refused(unlabeled_panels))
with tempfile.TemporaryDirectory() as tmp:
    style.save(clean(), os.path.join(tmp, "f"))
    img = plt.imread(os.path.join(tmp, "f.png"))
    edge = np.concatenate([img[:10].reshape(-1, img.shape[2]), img[-10:].reshape(-1, img.shape[2])])
    report("saved as PDF and PNG with a white margin", os.path.exists(os.path.join(tmp, "f.pdf")) and np.all(edge[:, :3] > 0.999))
finish()
