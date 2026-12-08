"""The figures of chapter 10 and the generated parts of its pages, all from the files in results/ that run.py writes and from the optimum and
the orbits of chapter 9:

    python plots.py

The six figures are drawn by core.figures.trajectory_figures, and the tables and numbers they share come from core.pages.trajectories_content;
the pages are rewritten from page_content(), which checks.py compares with the pages.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)
import numpy as np                                                 # noqa: E402
from core import figures, pages, optimize as O                     # noqa: E402
from run import PROBLEM, RESULTS, PREVIOUS                         # noqa: E402

CHAPTER = 10
IMAGES = os.path.join(HERE, "images")


def page_content():
    o = O.load(RESULTS, "optimum.json")
    PROBLEM.settings(np.array(o["refinement"]["x"]))                 # the model at the field of the optimum
    blocks, readme, vblocks, vvalues = pages.trajectories_content(PROBLEM, RESULTS, PREVIOUS, CHAPTER)
    s = o["settings"]
    readme.update(aom=pages.signed(s["aom_MHz"], 1), R="%.2g" % s["R"], eom="%.1f" % s["eom_MHz"], beta="%.3f" % s["beta"])
    PROBLEM.settings(np.array(o["refinement"]["x"]))
    return pages.restrict(HERE, {"README.md": (blocks, readme), "VALIDATION.md": (vblocks, vvalues)})


if __name__ == "__main__":
    figures.trajectory_figures(PROBLEM, RESULTS, PREVIOUS, IMAGES)
    pages.sync_all(HERE, page_content())
    print("figures and pages written")
