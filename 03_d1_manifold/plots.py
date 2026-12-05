"""The figures of chapter 3 and the generated parts of its pages, all from the files in results/ that run.py writes:

    python plots.py

The four figures are those of every chapter on the D1 manifold (core.figures.manifold_figures), and the tables and numbers they share come
from core.pages.manifold_content; the pages are rewritten from page_content(), which checks.py compares with the pages.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)
import numpy as np                                                 # noqa: E402
from core import figures, pages, optimize as O, d1                 # noqa: E402
from run import PROBLEM, RESULTS, PREVIOUS                         # noqa: E402

CHAPTER = 3
IMAGES = os.path.join(HERE, "images")


def page_content():
    blocks, readme, vblocks, vvalues = pages.manifold_content(PROBLEM, RESULTS, PREVIOUS, CHAPTER)
    o, v = O.load(RESULTS, "optimum.json"), O.load(RESULTS, "validation.json")
    s, f1 = o["settings"], v["interference_f1"]
    readme.update(rep1=pages.signed(s["rep1_MHz"], 1), rep1_rabi="%.3f" % s["rep1_rabi_MHz"], rep2=pages.signed(s["rep2_MHz"], 1),
                  rep2_rabi="%.3f" % s["rep2_rabi_MHz"], f1_change=pages.signed(100 * (f1["n_10ms_with_f1"] / f1["n_10ms"] - 1), 0))
    vvalues.update(f1_n10=pages.sci(f1["n_10ms_with_f1"]), f1_change=readme["f1_change"])
    c = O.load(RESULTS, "comparison.json")
    prev = {st: O.load(PREVIOUS, O.filename("optimum", st)) for st in ("colder", "hotter")}
    here = {st: O.load(RESULTS, O.filename("optimum", st)) for st in ("colder", "hotter")}
    floor = (o["Gamma_MHz"] / (4 * s["Delta_MHz"])) ** 2
    sv = PROBLEM.settings(np.array(o["refinement"]["x"]))
    tones, probe, control = sv.tones(PROBLEM.model)
    # the strongest eliminated coupling out of |1,-1>: its detuning
    worst = max(((Om ** 2 / (d1.GAMMA ** 2 + 2 * Om ** 2 + 4 * D ** 2), D) for j, g, e, Om, D in PROBLEM.model.couplings(tones)
                 if g == d1.G1 and tones[j].name == readme["dominant"] and not (e in PROBLEM.model.block["excited"] and j == probe)))[1]
    r = o["refinement"]
    halvings = r["iterations"] - (len(r["path"]) - 1)
    readme.update(prev_reps=pages.sci(c["previous_lambda_with_repumpers"]), lambda_nss=pages.sci(c["lambda_n_ss"], 1),
                  lambda_above=pages.factor(c["lambda_n_ss"] / floor), scatter_factor=pages.factor(o["n_ss"] / c["lambda_n_ss"]),
                  dominant_D="%.2f" % (abs(worst) / d1.TWO_PI * 1e-3), rep_step="%g" % (PROBLEM.steps[4] / 2 ** (halvings - 1)),
                  shift_ratio=pages.factor((s["shift_g2_kHz"] - s["shift_g1_kHz"]) / s["narrow_width_kHz"]),
                  factor_colder=pages.factor(here["colder"]["n_10ms"] / prev["colder"]["n_10ms"]),
                  factor_hotter=pages.factor(here["hotter"]["n_10ms"] / prev["hotter"]["n_10ms"]),
                  close_colder="%.0f" % pages_ceil(100 * (here["colder"]["n_10ms"] / here["colder"]["n_ss"] - 1)))
    return pages.restrict(HERE, {"README.md": (blocks, readme), "VALIDATION.md": (vblocks, vvalues), "APPENDIX.md": ({}, excited_shift(o))})


def pages_ceil(x):
    """a percentage rounded up, for a bound stated on the page"""
    return float(np.ceil(x))


def excited_shift(o):
    """the light shift of the excited sublevel |2',0> of the coherent block by the eliminated couplings, -Omega^2 / 4D for each tone and
    ground sublevel outside the block, at the optimum, and the move of the narrow resonance that it causes through Delta: d delta_+ / d Delta
    = (Delta / sqrt(Delta^2 + Omega^2) - 1) / 2"""
    sv = PROBLEM.settings(np.array(o["refinement"]["x"]))
    tones, probe, control = sv.tones(PROBLEM.model)
    each = {}
    for j, g, e, Om, D in PROBLEM.model.couplings(tones):
        if e == d1.E0 and not ((j == probe and g == d1.G1) or (j == control and g == d1.G2)):
            each[tones[j].name] = each.get(tones[j].name, 0.0) - Om ** 2 / (4 * D)
    total = sum(each.values())
    s = o["settings"]
    Delta, Omega2 = d1.TWO_PI * s["Delta_MHz"], (d1.TWO_PI * s["Omega_c_MHz"]) ** 2 + (d1.TWO_PI * s["Omega_p_MHz"]) ** 2
    slope = 0.5 * (Delta / np.sqrt(Delta ** 2 + Omega2) - 1)
    dominant = max(each, key=lambda name: abs(each[name]))
    return dict(e_dominant=dominant, e_shift=pages.signed(total / d1.TWO_PI * 1e3, 1),
                e_narrow="%.1f" % abs(slope * total / d1.TWO_PI * 1e6), width="%.2f" % s["narrow_width_kHz"])


if __name__ == "__main__":
    figures.manifold_figures(PROBLEM, RESULTS, IMAGES, previous=("optimum of chapter 2", os.path.join(PREVIOUS, "optimum.json")))
    pages.sync_all(HERE, page_content())
    print("figures and pages written")
