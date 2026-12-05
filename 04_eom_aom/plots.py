"""The figures of chapter 4 and the generated parts of its pages, all from the files in results/ that run.py writes:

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
from core import figures, pages, optimize as O, d1, dressed, threelevel as T          # noqa: E402
from run import PROBLEM, RESULTS, PREVIOUS                         # noqa: E402

CHAPTER = 4
IMAGES = os.path.join(HERE, "images")


def page_content():
    blocks, readme, vblocks, vvalues = pages.manifold_content(PROBLEM, RESULTS, PREVIOUS, CHAPTER)
    o, v = O.load(RESULTS, "optimum.json"), O.load(RESULTS, "validation.json")
    s, sb = o["settings"], v["all_sidebands"]
    readme.update(aom=pages.signed(s["aom_MHz"], 1), R="%.2g" % s["R"], eom="%.1f" % s["eom_MHz"], beta="%.3f" % s["beta"],
                  forward="%.3f" % s["P_forward_uW"], rep1=pages.signed(s["rep1_detuning_MHz"], 1), rep2=pages.signed(s["rep2_detuning_MHz"], 1),
                  lower="%.1f" % (100 * s["sidebands"]["-1"]), second="%.2f" % (100 * s["sidebands"]["2"]), Delta="%.1f" % s["Delta_MHz"])
    readme["sidebands_change"] = pages.signed(100 * (sb["n_10ms_all"] / sb["n_10ms"] - 1), 2)
    vvalues.update(all_n10=pages.sci(sb["n_10ms_all"]), sidebands_change=readme["sidebands_change"],
                   raman_ratio=pages.up(100 * sb["raman_ratio"], 1))
    readme.update(lower_pct="%.0f" % (100 * s["sidebands"]["-1"]), rabi_rep1="%.1f" % s["rabi0_rep1_MHz"],
                  inside="%.2f" % sum(o["internal_10ms"][0][:2]),
                  other_basin=pages.sci(min(q["n_10ms"] for q in o["refinement"].get("other_searches", [{"n_10ms": o["n_10ms"]}]))))
    # the scattering out of |1,-1> against that of chapter 3, at the two optima
    p3 = d1.IndependentProblem(d1.Model(d1.Structure(0.0, 0.0)))
    s3 = p3.settings(np.array(O.load(PREVIOUS, "optimum.json")["refinement"]["x"]))
    t3, pr3, c3 = s3.tones(p3.model)
    sv = PROBLEM.settings(np.array(o["refinement"]["x"]))
    t4, pr4, c4 = sv.tones(PROBLEM.model)
    out3 = sum(d1.clock_rates(p3.model, t3, pr3, c3)[d1.G1].values())
    out4 = d1.clock_rates(PROBLEM.model, t4, pr4, c4)[d1.G1]
    readme.update(out_ratio=pages.factor(sum(out4.values()) / out3), rep1_out=pages.sci(out4["F = 1 repumper"], 1))
    # the spectrum of chapter 0 at the optimum: the blue sideband against its value at delta = 0, and the carrier, in units of S_0
    G = lambda x: dressed.resolvent(T.TWO_PI * (s["Delta_MHz"] + 1e-3 * x), T.TWO_PI * s["Delta_MHz"],
                                    T.TWO_PI * np.hypot(s["Omega_c_MHz"], s["Omega_p_MHz"]), T.GAMMA)
    wz = o["omega_z_kHz"]
    readme.update(heat_ratio="%.2f" % (abs(G(s["delta_eff_kHz"] - wz)) ** 2 / abs(G(-wz)) ** 2),
                  carrier=pages.sci(T.GAMMA ** 2 * abs(G(s["delta_eff_kHz"])) ** 2 / 4, 1), placement="%.2f" % s["placement"],
                  carrier_rate=pages.sci(1e6 * T.GAMMA * abs(G(s["delta_eff_kHz"])) ** 2 * (T.TWO_PI * s["Omega_p_MHz"]) ** 2 / 4, 1))
    return pages.restrict(HERE, {"README.md": (blocks, readme), "VALIDATION.md": (vblocks, vvalues)})


if __name__ == "__main__":
    figures.manifold_figures(PROBLEM, RESULTS, IMAGES, previous=("optimum of chapter 3", os.path.join(PREVIOUS, "optimum.json")))
    pages.sync_all(HERE, page_content())
    print("figures and pages written")
