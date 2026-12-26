"""What each model of chapters 4 to 10 is worth: the settings that its search found, followed in the quantum trajectories of chapter 10, beside the <n>
that the model itself predicts and the computing time of its search.

    python tools/worth.py run         images/worth.json, on RUN_WORKERS processes (default 10)
    python tools/worth.py             the figure images/worth.png from images/worth.json
    python tools/worth.py --self-test the numbers of images/worth.json against the results of the chapters

Chapters 1 to 3 choose their tones without the constraint of one laser, so that their settings do not enter the model of chapter 10. Chapters 4 and 5
hold the field at zero and at the clock field. Every cloud holds the same atoms with the same random numbers (core.ensemble)."""
import json
import os
import sys

os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import numpy as np                                                 # noqa: E402
from core import places                                            # noqa: E402

OUT = os.path.join(ROOT, "images", "worth.json")
CHAPTERS = ("04_eom_aom", "05_stark_zeeman", "06_second_dark_state", "07_f1_interference", "08_cloud", "09_radial_motion", "10_trajectories")
COUNT, CAMPAIGN = 4400, "worth"


def optimum(chapter):
    with open(os.path.join(places.folder(ROOT, chapter), "results", "optimum.json"), encoding="utf-8") as f:
        return json.load(f)


def coordinates(chapter):
    """the seven coordinates of the cloud at the optimum of the chapter, with the field that chapters 4 and 5 hold"""
    from core import structure, trap
    x = list(optimum(chapter)["refinement"]["x"])
    if len(x) == 6:
        x.append(0.0 if chapter.startswith("04") else float(structure.clock_field(trap.depth_MHz())))
    return np.array(x, float)


def run():
    from multiprocessing import Pool
    from core import ensemble as EN
    p = EN.problem("D1")
    with Pool(int(os.environ.get("RUN_WORKERS", "10"))) as pool:
        res = EN.evaluate(p, [coordinates(c) for c in CHAPTERS], COUNT, CAMPAIGN, pool)
    rows = []
    for c, r in zip(CHAPTERS, res):
        o = optimum(c)
        rows.append(dict(chapter=c, own_n_10ms=o["n_10ms"], x=coordinates(c).tolist(), evaluations=o["refinement"].get("evaluations"),
                         hours=(o["refinement"].get("seconds") or o.get("seconds", 0.0)) / 3600, **{k: r[k] for k in ("n_10ms", "sem", "lost_10ms", "P0", "photons")}))
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        json.dump(dict(count=COUNT, rows=rows), f, indent=1)


def draw():
    from matplotlib.lines import Line2D
    from core import figures, style
    with open(OUT, encoding="utf-8") as f:
        rows = json.load(f)["rows"]
    x = [int(r["chapter"][:2]) for r in rows]
    fig, axs = style.figure("two", 7.6, ncols=2, gridspec_kw=dict(width_ratios=[1.55, 1.0]))
    fig.subplots_adjust(left=0.075, right=0.985, bottom=0.155, top=0.86, wspace=0.28)
    ax = axs[0]
    ink, light = style.COLOR["master equation"], style.MUTED
    ax.plot(x, [r["own_n_10ms"] for r in rows], color=light, marker="s", mfc="white", ms=4.5, lw=0.9, ls=style.DASHED, gid="as computed")
    ax.errorbar(x, [r["n_10ms"] for r in rows], yerr=[r["sem"] for r in rows], color=ink, marker="o", ms=4.5, lw=1.0, capsize=2, gid="as computed")
    ax.set(yscale="log", xlabel="chapter whose search chose the settings", ylabel="⟨n⟩ after 10 ms", xticks=x)
    ax = axs[1]
    ax.bar(x, [r["hours"] for r in rows], color=style.LIGHT, edgecolor=ink, lw=0.6, width=0.6)
    ax.set(xlabel="chapter", ylabel="time of its search (h)", xticks=x)
    for ax, letter in zip(axs, "ab"):
        style.panel(ax, letter, y=1.03)
    fig.legend([Line2D([], [], color=light, marker="s", mfc="white", ms=4.5, lw=0.9, ls=style.DASHED), Line2D([], [], color=ink, marker="o", ms=4.5, lw=1.0)],
               ["predicted by the model of the chapter", "the same settings in the trajectories of chapter 10"], loc="upper left", ncol=2, bbox_to_anchor=(0.06, 1.0))
    figures.save(fig, os.path.join(ROOT, "images"), "worth", [OUT])


def self_test():
    from core.checks import report, finish
    if not os.path.exists(OUT):
        report("images/worth.json exists", False, "written by python tools/worth.py run")
        return finish()
    with open(OUT, encoding="utf-8") as f:
        rows = json.load(f)["rows"]
    for r in rows:
        o = optimum(r["chapter"])
        report("%s: the settings and the prediction are those of its results" % r["chapter"], r["own_n_10ms"] == o["n_10ms"]
               and np.allclose(r["x"], coordinates(r["chapter"])), "%.4g predicted, %.4g +- %.2g in the trajectories" % (r["own_n_10ms"], r["n_10ms"], r["sem"]))
    q = rows[-1]
    report("chapter 10: the trajectories of this tool agree with those of the chapter", abs(q["n_10ms"] - q["own_n_10ms"]) < 3 * q["sem"],
           "%.4f +- %.4f against %.4f" % (q["n_10ms"], q["sem"], q["own_n_10ms"]))
    finish()


if __name__ == "__main__":
    if "--self-test" in sys.argv:
        self_test()
    elif "run" in sys.argv:
        run()
    else:
        draw()
