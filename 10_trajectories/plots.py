"""The figures of chapter 10 and the generated parts of its pages, all from the files in results/ that run.py writes and from the optimum and
the orbits of chapter 9:

    python plots.py

The six figures are drawn by core.figures.trajectory_figures, the scheme then again without its table, and the tables and numbers they share
come from core.pages.trajectories_content. The page is split (core.pages, split=True): README.md holds the result, with the standard errors
of the trajectories, the table of the two optima and every figure with a short caption, and the pages of details/ hold the rest (PAGES), the
table of the transitions of the level scheme among them; core.pages.form_content adds the navigation, the bar of the details pages and their
contents, and keeps the result of trajectories_content (own_result). The pages are rewritten from page_content(), which checks.py compares
with the pages.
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
# what Fig. 10.6 marks as added to the model of chapter 9 (core.figures.trajectories_figure, core.style.annotate): one quantum jump of a
# single trajectory, in which one emission gives the axial kick and the radial recoil together
MARK = "quantum jump"
CLAUSES = ["a quantum jump of one trajectory"]
# the generated blocks of each page; every page also quotes the values it marks (core.pages.restrict)
PAGES = {"README.md": ("result", "summary", "check", "fano", "trajectories"), "details/MODEL.md": ("parameters",),
         "details/OPTIMUM.md": ("optimum",), "details/CHECK.md": ("check_text",), "details/FANO.md": ("fano_text",),
         "details/TRAJECTORIES.md": ("trajectories_text",)}


def page_content():
    o = O.load(RESULTS, "optimum.json")
    PROBLEM.settings(np.array(o["refinement"]["x"]))                 # the model at the field of the optimum
    blocks, readme, vblocks, vvalues = pages.trajectories_content(PROBLEM, RESULTS, PREVIOUS, CHAPTER, split=True)
    PROBLEM.settings(np.array(o["refinement"]["x"]))
    text = {"trajectories_text": blocks["trajectories_text"]}          # on its page in details/ only: README.md stands at its 700 words
    readme["annotations"] = pages.annotation_caption(HERE, list(PAGES), "fig6_trajectories", CLAUSES, blocks=text)
    blocks.update(text)
    content = {page: ({name: blocks[name] for name in names if name in blocks}, readme) for page, names in PAGES.items()}
    content["details/VALIDATION.md"] = (vblocks, vvalues)
    content = pages.form_content(HERE, content, PROBLEM, RESULTS, PREVIOUS, CHAPTER, own_result=True)   # navigation, details bar, contents
    PROBLEM.settings(np.array(o["refinement"]["x"]))
    return pages.restrict(HERE, content)


if __name__ == "__main__":
    figures.trajectory_figures(PROBLEM, RESULTS, PREVIOUS, IMAGES, mark=MARK)
    # the scheme of a split page, without its table, which details/MODEL.md gives as text (core.pages.transitions_block)
    o = O.load(RESULTS, "optimum.json")
    figures.manifold_scheme(PROBLEM, PROBLEM.settings(np.array(o["refinement"]["x"])), IMAGES, [os.path.join(RESULTS, "optimum.json")],
                            internal=o.get("internal_10ms"), table_apart=True)
    pages.sync_all(HERE, page_content())
    print("figures and pages written")
