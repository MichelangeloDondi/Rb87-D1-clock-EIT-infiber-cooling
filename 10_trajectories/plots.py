"""The figure of chapter 10 and the generated parts of its pages, from results/trajectories.json, which run.py writes, and from the optimum of
chapter 9, whose settings the trajectories use:

    python plots.py

The pages are rewritten from page_content(), which checks.py compares with the pages.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)
from core import figures, pages, optimize as O, parameters as par    # noqa: E402
from run import RESULTS, PREVIOUS                                     # noqa: E402

CHAPTER = 10
IMAGES = os.path.join(HERE, "images")
SOURCE = os.path.join(RESULTS, "trajectories.json")


def page_content():
    tr = O.load(RESULTS, "trajectories.json")
    o = O.load(PREVIOUS, "optimum.json")
    d = tr["starts"]["default"]
    count = sum(len(q["jumps"]) for q in d["orbits"])
    blocks = dict(parameters=pages.par_table(CHAPTER), optimum=pages.optimum_table(o),
                  trajectories=pages.trajectories_block(tr, CHAPTER, 1, "fig1_trajectories"))
    readme = dict(n10=pages.sci(d["mean"][-1]), sem=pages.sci(d["sem"][-1], 1), master=pages.sci(d["master"][-1]), count="%d" % count,
                  orbits="%d" % len(d["orbits"]), per_orbit="%d" % len(d["orbits"][0]["jumps"]))
    rows = ["| start | trajectories, ⟨n⟩ after 10 ms | master equation | difference / standard error |", "|---|---|---|---|"]
    for start, q in tr["starts"].items():
        rows.append("| %s, %g/%g µK | %s ± %s | %s | %.1f |" % (start, par.STARTS[start][0], par.STARTS[start][1], pages.sci(q["mean"][-1]),
                                                             pages.sci(q["sem"][-1], 1), pages.sci(q["master"][-1]),
                                                             (q["mean"][-1] - q["master"][-1]) / q["sem"][-1]))
    vblocks = dict(starts="\n".join(rows))
    return pages.restrict(HERE, {"README.md": (blocks, readme), "VALIDATION.md": (vblocks, {})})


if __name__ == "__main__":
    figures.trajectories_figure(O.load(RESULTS, "trajectories.json"), IMAGES, [SOURCE], "fig1_trajectories")
    pages.sync_all(HERE, page_content())
    print("figures and pages written")
