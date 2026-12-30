"""The figures of chapter 15 and the generated parts of its pages, all from the files in results/ that run.py writes:

    python plots.py

Fig. 15.1 (images/fig1_setup.png): the optics that the Raman pulse adds, and the timing of one run.
Fig. 15.2 (images/fig2_spectra.png): the transfer against the detuning before and after the cooling, on both lines.
Fig. 15.3 (images/fig3_clouds.png): <n> of the final clouds and what the pulse reads of them.
Fig. 15.4 (images/fig4_background.png): the background and the light shift of the Raman beams against their detuning.
Fig. 15.5 (images/fig5_reach.png): the atoms per point that the reading needs.
Fig. 15.6 (images/fig6_budget.png): the systematic effects in the reading.
Fig. A15.1 (images/figA1_conditions.png): <n> of the atoms that the pulse addresses over that of the cloud, against four conditions of the apparatus.

The numbers that the pages quote are page_values(), written into their markers by core.pages.sync_all.
"""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads, so that a redraw is byte-identical
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, HERE)
import numpy as np                                                 # noqa: E402
from matplotlib.ticker import FuncFormatter                        # noqa: E402
from core import figures, optimize as O, pages, style              # noqa: E402
from core.raman import (AREA_SCAN, ATOMS_PER_SHOT, BIAS_LIMIT, COUNT_PHOTONS, absorption_count, PRECISION, RESIDUALS, TAU_US, raman_wavelength_nm, reach_points, sample_points)          # noqa: E402
import run                                                         # noqa: E402

CHAPTER = 15
IMAGES = os.path.join(HERE, "images")
RESULTS = run.RESULTS
INK = {"D1": style.COLOR["master equation"], "D2": style.COLOR["D2 line"]}
CLOUD_NAMES = {"no pump, near zero field": "no pump, low field", "no pump, high field": "no pump, high field", "pump laser, clock field": "pump laser",
               "second tone, clock field": "second EOM tone"}
minus = lambda text: str(text).replace("-", "−")


def load(*names):
    return {n: O.load(RESULTS, n + ".json") for n in names}


# the figures ---------------------------------------------------------------------------------------------------------------------------------
def setup_figure():
    """(a) the optics that the Raman pulse adds to those of the cooling, (b) the timing of one run. Neither is to scale"""
    from matplotlib.patches import Ellipse, FancyBboxPatch, Polygon, Rectangle
    style.setup()
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, 13.4 * style.CM))
    ax = fig.add_axes([0.0, 0.47, 1.0, 0.53])
    ax.set(xlim=(0, 17.8), ylim=(0, 7.1), xticks=[], yticks=[])
    ax.axis("off")
    raman, cooling, lattice, probe = "#882255", style.COLOR["control"], style.COLOR["lattice light"], style.COLOR["F = 2 repumper"]
    small = dict(fontsize=style.TEXT_MIN_PT, ha="center", va="center")

    def box(x, y, w, h, text):
        ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0,rounding_size=0.08", fc="white", ec=style.INK, lw=0.9, zorder=3))
        ax.text(x, y, text, zorder=4, **small)

    def path(points, color, ls="-", arrow=None):
        x, y = zip(*points)
        ax.plot(x, y, color=color, lw=1.3, ls=ls, zorder=2)
        if arrow is not None:
            (x0, y0), (x1, y1) = points[arrow], points[arrow + 1]
            xm, ym = 0.5 * (x0 + x1), 0.5 * (y0 + y1)
            n = float(np.hypot(x1 - x0, y1 - y0))
            u, v = (x1 - x0) / n * 0.16, (y1 - y0) / n * 0.16
            ax.add_patch(Polygon([(xm + u, ym + v), (xm - u - v, ym - v + u), (xm - u + v, ym - v - u)], fc=color, ec="none", zorder=3))
    Y = 2.6                                                              # the height of the fiber axis
    ax.add_patch(Rectangle((6.6, Y + 0.32), 4.6, 0.3, fc=style.LIGHT, ec="none"))
    ax.add_patch(Rectangle((6.6, Y - 0.62), 4.6, 0.3, fc=style.LIGHT, ec="none"))
    ax.text(8.9, Y - 0.95, "hollow-core fiber with the lattice", **small)
    for x, name in ((5.9, "L1"), (11.9, "L2")):
        ax.add_patch(Ellipse((x, Y), 0.22, 1.3, fc="#DCEBF5", ec=style.INK, lw=0.7, zorder=3))
        ax.text(x, Y + 0.9, name, **small)
    for x, side in ((4.7, -1), (13.1, 1)):                               # the dichroic mirrors of the lattice light
        ax.plot([x - 0.42, x + 0.42], [Y + 0.42 * side, Y - 0.42 * side], color=style.INK, lw=2.2, zorder=4)     # turns the lattice light into the fiber
        path([(x, 0.75), (x, Y - 0.07)], lattice, arrow=0)
        ax.text(x, 0.45, "1064 nm", **small)
    ax.text(4.7, Y + 0.82, "dichroic\nmirror", **small)
    ax.text(13.1, Y + 0.82, "dichroic\nmirror", **small)
    for x, name in ((2.75, "λ/2"), (3.45, "λ/4")):
        ax.add_patch(Rectangle((x - 0.08, Y - 0.55), 0.16, 1.1, fc="#DCEBF5", ec=style.INK, lw=0.7, zorder=3))
        ax.text(x, Y - 0.85, name, **small)
    path([(0.35, Y + 0.12), (13.9, Y + 0.12)], cooling, arrow=None)
    ax.text(0.95, Y + 0.45, "cooling light", **small)
    box(15.9, Y + 0.05, 1.9, 1.3, "AOM double\npass of the\ncooling light")
    path([(13.9, Y + 0.12), (14.95, Y + 0.12)], cooling)
    # the Raman light: one laser, beam 1 from the left behind the wave plates, beam 2 from the right
    top = 6.3
    box(8.9, top, 2.3, 0.75, "Raman laser\n%.2f nm" % raman_wavelength_nm())
    box(5.6, top, 1.7, 0.75, "AOM 1,\nswitch")
    box(11.75, top, 1.35, 0.75, "EOM\n6.8 GHz")
    box(13.45, top, 1.2, 0.75, "filter")
    box(15.2, top, 1.4, 0.75, "AOM 2,\nswitch")
    path([(7.75, top), (6.45, top)], raman, arrow=0)
    path([(4.75, top), (1.75, top), (1.75, Y - 0.12)], raman, arrow=1)
    path([(1.75, Y - 0.12), (8.7, Y - 0.12)], raman, arrow=None)
    path([(10.05, top), (11.05, top)], raman, arrow=0)
    path([(12.45, top), (12.85, top)], raman)
    path([(14.05, top), (14.5, top)], raman)
    path([(15.9, top), (16.75, top), (16.75, 4.3), (14.05, 4.3), (14.05, Y - 0.12)], raman, arrow=2)
    path([(14.05, Y - 0.12), (9.1, Y - 0.12)], raman, arrow=None)
    for x, side in ((1.75, -1), (14.05, 1)):                             # the beam splitters that add the Raman light
        ax.plot([x - 0.36, x + 0.36], [Y - 0.12 - 0.36 * side, Y - 0.12 + 0.36 * side], color=style.MUTED, lw=1.8, zorder=4)
    ax.text(1.75, Y - 0.85, "beam\nsplitter", **small)
    ax.text(14.25, Y - 0.95, "beam\nsplitter", **small)
    ax.text(3.2, 5.2, "beam 1, drives F = 1,\nlinear along an axis of the λ/4 plate", ha="left", va="center", fontsize=style.TEXT_MIN_PT)
    ax.text(13.75, 5.05, "beam 2, lower sideband,\ncrossed linear", ha="center", va="center", fontsize=style.TEXT_MIN_PT)
    path([(0.35, Y - 0.42), (0.35, 1.1), (2.0, 1.1)], probe)
    path([(0.35, Y - 0.12), (0.35, Y - 0.42)], probe)
    path([(1.75, Y - 0.12), (0.35, Y - 0.12)], probe, arrow=0)
    box(2.75, 1.1, 1.5, 0.75, "photodiode\nor camera")
    ax.text(0.35, 0.45, "detection light, from the right", ha="left", va="center", fontsize=style.TEXT_MIN_PT)
    style.panel(ax, "a", x=0.034, y=0.94)
    # (b) the timing
    bx = fig.add_axes([0.185, 0.075, 0.78, 0.35])
    rows = [("lattice, 1064 nm", lattice, [(0, 10)]), ("cooling tones", cooling, [(0.3, 3.0)]), ("optical pump", style.COLOR["dark-state pump"], [(0.3, 3.15)]),
            ("removal of F = 2", probe, [(3.5, 3.8)]), ("axial field", style.MUTED, None), ("Raman pulse", raman, None), ("detection of F = 2", probe, [(7.0, 7.7)]),
            ("detection of F = 1", probe, [(8.6, 9.3)])]
    n = len(rows)
    for k, (name, color, spans) in enumerate(rows):
        y = n - 1 - k
        bx.plot([0, 10], [y, y], color=style.LIGHT, lw=0.6, zorder=0)
        for a, b in spans or ():
            bx.add_patch(Rectangle((a, y), b - a, 0.62, fc=color, ec="none"))
        if name == "axial field":
            t = np.array([0, 4.0, 5.0, 8.0, 9.0, 10.0])
            bx.fill_between(t, y, y + np.array([0.08, 0.08, 0.62, 0.62, 0.62, 0.62]), color=color, lw=0)
        if name == "Raman pulse":
            t = np.linspace(5.6, 6.4, 81)
            u = (t - 5.6) / 0.8
            bx.fill_between(t, y, y + 0.62 * (0.42 - 0.5 * np.cos(2 * np.pi * u) + 0.08 * np.cos(4 * np.pi * u)), color=color, lw=0)
    note = dict(fontsize=style.TEXT_MIN_PT, va="center", ha="left")
    for y, x, text in ((n - 2, 3.3, "10 ms"), (n - 3, 3.4, "a little longer"), (n - 4, 4.0, "resonant, about 20 µs"), (n - 5, 5.2, "from the field of the cooling to a few gauss"),
                       (n - 6, 6.6, "%.0f µs, Blackman" % TAU_US)):
        bx.text(x, y + (0.31 if y != n - 5 else 0.9 - 0.59), text, color="white" if y == n - 5 else style.INK, **note)
    bx.text(7.35, n - 7 + 0.31, "", **note)
    bx.set(xlim=(0, 10), ylim=(-0.15, n - 0.2), xlabel="time within one run (not to scale)")
    for k, r in enumerate(rows):
        bx.text(-0.12, n - 1 - k + 0.31, r[0], fontsize=style.TEXT_MIN_PT, ha="right", va="center")
    bx.set(xticks=[], yticks=[])
    bx.spines["left"].set_visible(False)
    style.panel(bx, "b", x=-0.19, y=1.0)
    figures.save(fig, IMAGES, "fig1_setup", [os.path.join(RESULTS, "design.json")])


def spectra_figure(d):
    """the transfer of the propagated pulse against its detuning, before the cooling and for the atoms in |1,-1> of (a) the design of chapter 13 on the D2 line and (b) the cloud
    of the D1 line without a pump, with the points at which the measurement samples the sidebands and the background of the Raman beams"""
    s, b = d["spectra"], d["design"]["budget"]
    x = np.array(s["delta_kHz"])
    fig, axs = style.figure("two", 6.6, ncols=2, sharey=True)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.175, top=0.90, wspace=0.07)
    low, level = 1e-5, b["background"] + RESIDUALS[1]
    points = np.concatenate([-sample_points(), sample_points()])
    for ax, line, key, letter in zip(axs, ("D2", "D1"), ("D2, second tone, clock field", "D1, no pump, near zero field"), "ab"):
        ax.fill_between(x, low, level, color=style.LIGHT, alpha=0.35, lw=0)
        ax.plot(x, np.maximum(s["transfer"]["before"], low), color=style.MUTED, ls=style.DASHED, lw=1.0, label="before the cooling")
        y = np.maximum(s["transfer"][key], low)
        ax.plot(x, y, color=INK[line], lw=1.4, label="after 10 ms")
        ax.plot(points, np.interp(points, x, y), color=INK[line], ls="none", marker="o", ms=3.0, mfc="white", mew=0.8, zorder=4)
        ax.set(yscale="log", ylim=(low, 6.0), xlim=(-360, 360), xticks=(-300, -150, 0, 150, 300), xlabel="two-photon detuning δ/2π (kHz)",
               title={"D2": "D2 line, second EOM tone", "D1": "D1 line, no pump"}[line])
        ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: minus("%g" % v)))
        ax.legend(loc="upper left", frameon=False, fontsize=style.TEXT_MIN_PT)
        ax.text(-200, 0.32, "red", ha="center", fontsize=style.TEXT_MIN_PT)
        ax.text(200, 0.42, "blue", ha="center", fontsize=style.TEXT_MIN_PT)
        style.panel(ax, letter, y=1.03)
    axs[0].set_ylabel("transfer per atom")
    figures.save(fig, IMAGES, "fig2_spectra", [os.path.join(RESULTS, "spectra.json")])


def clouds_figure(d):
    """the reading of every final cloud of chapters 11 to 13: (a) <n> of all the atoms and of those in |1,-1>, and the reading, (b) the share of
    the atoms in |1,-1>, (c) the atoms per point that the reading needs"""
    rows = d["clouds"]["rows"]
    rows = [r for line in ("D2", "D1") for r in rows if r["line"] == line]
    style.setup()
    fig, axes = style.plt.subplots(1, 3, figsize=(style.WIDTH_CM["two"] * style.CM, 7.4 * style.CM), gridspec_kw=dict(width_ratios=[2.0, 1.0, 1.0]))
    fig.subplots_adjust(left=0.205, right=0.985, bottom=0.155, top=0.80, wspace=0.10)
    ax, bx, cx = axes
    y = [k + (0.5 if r["line"] == "D1" else 0.0) for k, r in enumerate(rows)]
    for k, (yi, r) in enumerate(zip(y, rows)):
        ax.plot([min(r["nbar"], r["nbar_1m1"], r["nbar_R"]), max(r["nbar"], r["nbar_1m1"], r["nbar_R"])], [yi, yi], color=style.LIGHT, lw=2.2, zorder=1)
        for key, marker, face, label in (("nbar", "o", style.INK, "all the atoms"), ("nbar_1m1", "s", "white", "the atoms in |1,−1⟩"), ("nbar_R", "D", style.COLOR["interference sublevel"], "read by the pulse")):
            ax.plot([r[key]], [yi], ls="none", marker=marker, mfc=face, mec=style.COLOR["interference sublevel"] if key == "nbar_R" else style.INK, ms=4.6, zorder=3, label=label if k == 0 else None)
        bx.barh([yi], [100 * r["share"]], height=0.55, fc=style.COLOR["control"], ec="none")
        inside = r["share"] > 0.3
        bx.text(100 * r["share"] + (-3 if inside else 3), yi, "%.0f" % (100 * r["share"]), ha="right" if inside else "left", va="center", fontsize=style.TEXT_MIN_PT, color="white" if inside else style.INK)
        cx.plot([300, r["atoms_per_point"]], [yi, yi], color=style.LIGHT, lw=2.2, zorder=1)
        cx.plot([r["atoms_per_point"]], [yi], ls="none", marker="o", mfc=style.INK, mec=style.INK, ms=4.2, zorder=3)
    figures.row_names(ax, y, ["%s, %s" % (r["line"], CLOUD_NAMES[r["name"]]) for r in rows])
    ax.set(xscale="log", xlim=(6e-3, 0.2), xlabel="⟨n⟩ after 10 ms")
    bx.set(xlim=(0, 100), xlabel="atoms in |1,−1⟩ (%)")
    cx.set(xscale="log", xlim=(300, 3e4), xlabel="atoms per point")
    for q, letter in zip(axes, "abc"):
        q.set(ylim=(max(y) + 0.6, -0.6), yticks=[])
        q.axhline(3.75, color=style.LIGHT, lw=style.FRAME_PT, zorder=0)
        style.panel(q, letter, y=1.02)
    fig.legend(*ax.get_legend_handles_labels(), loc="upper left", bbox_to_anchor=(0.195, 1.0), ncol=3, fontsize=style.TEXT_MIN_PT, handlelength=1.0, columnspacing=1.6)
    figures.save(fig, IMAGES, "fig3_clouds", [os.path.join(RESULTS, "clouds.json")])


def background_figure(d):
    """the choice of the Raman transition and its detuning: (a) the background per atom against the detuning of the Raman beams for the three transitions and polarizations,
    (b) the light shift of the transition |1,-1> -> |2,-1> by the beams of the same pulse for the two polarizations, with the shift that biases the reading by BIAS_LIMIT"""
    out = d["design"]
    style.setup()
    fig, (ax, bx) = style.plt.subplots(1, 2, figsize=(style.WIDTH_CM["two"] * style.CM, 6.4 * style.CM))
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.18, top=0.92, wspace=0.26)
    c, b = out["detuning_curve"], out["budget"]
    looks = {"clock": ((0, (1, 1.5)), style.MUTED, "|1,−1⟩ → |2,+1⟩, σ⁺ and σ⁻"), "sigma": (style.DASHED, style.COLOR["master equation"], "|1,−1⟩ → |2,−1⟩, σ⁺ and σ⁺"),
             "linear": ("-", style.COLOR["master equation"], "|1,−1⟩ → |2,−1⟩, crossed linear")}
    point = dict(ls="none", marker="o", mfc="white", mec=style.COLOR["master equation"], ms=4.5, zorder=4)
    for name, (ls, color, label) in looks.items():
        n = next((k for k, x in enumerate(c[name]) if x > 1.0), len(c[name]) - 1) + 1          # the clock transition up to where a first-order background stops to hold
        ax.plot(c["detuning_GHz"][:n], c[name][:n], ls=ls, color=color, lw=style.DATA_PT, label=label)
    ax.plot([b["detuning_GHz"]], [b["background"]], **point)
    ax.axhline(b["red_transfer"], color=style.LIGHT, lw=style.FRAME_PT, zorder=0)
    ax.text(12.0, 1.25 * b["red_transfer"], "red peak after 10 ms", fontsize=style.TEXT_MIN_PT, ha="left", va="bottom")
    ax.set(xscale="log", yscale="log", xlim=(10.0, 3000.0), ylim=(1e-6, 1.0), xlabel="detuning Δ$_R$/2π below the D2 line (GHz)", ylabel="background per atom b")
    ax.legend(loc="lower left", fontsize=style.TEXT_MIN_PT, handlelength=1.8)
    D = [r["detuning_GHz"] for r in out["detunings"]]
    for name in ("sigma", "linear"):
        ls, color, label = looks[name]
        bx.plot(D, [abs(r[name]["light_shift_kHz"]) for r in out["detunings"]], ls=ls, color=color, lw=style.DATA_PT, label=label)
    bx.plot([b["detuning_GHz"]], [abs(b["light_shift_kHz"])], **point)
    tol = min(r["shift"]["kHz"] for r in out["reach"])
    bx.axhline(tol, color=style.LIGHT, lw=style.FRAME_PT, zorder=0)
    bx.text(2800.0, 1.12 * tol, "changes the reading by %.0f percent" % (100 * BIAS_LIMIT), fontsize=style.TEXT_MIN_PT, ha="right", va="bottom")
    bx.set(xscale="log", yscale="log", xlim=(30.0, 3000.0), ylim=(0.1, 3e3), xlabel="detuning Δ$_R$/2π below the D2 line (GHz)", ylabel="light shift of the transition (kHz)")
    bx.legend(loc="upper right", fontsize=style.TEXT_MIN_PT, handlelength=1.8)
    for q, letter in ((ax, "a"), (bx, "b")):
        style.panel(q, letter, x=-0.05, y=1.035)
    figures.save(fig, IMAGES, "fig4_background", [os.path.join(RESULTS, "design.json")])


def reach_figure(d):
    """the reach of the measurement: the atoms per point that read <n> to PRECISION (a) against <n>, for the residuals RESIDUALS, (b) against the noise of the count of one
    shot, for the clouds of detection()"""
    out = d["design"]
    style.setup()
    fig, (ax, bx) = style.plt.subplots(1, 2, figsize=(style.WIDTH_CM["two"] * style.CM, 6.0 * style.CM), sharey=True)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.19, top=0.92, wspace=0.10)
    b, looks = out["budget"], ("-", style.DASHED, (0, (1, 1.5)))
    rows = out["reach_curve"]
    for eps, ls in zip(RESIDUALS, looks):
        label = "no atoms left in F = 2" if eps == 0 else "%s of the atoms left in F = 2" % ("10⁻⁴" if eps == 1e-4 else "10⁻³")
        ax.plot([r["nbar"] for r in rows], [r["eps_%g" % eps]["atoms_per_point"] for r in rows], ls=ls, color=style.COLOR["master equation"], lw=style.DATA_PT, label=label)
    for r in out["reach"][:2]:
        ax.plot([r["nbar"]], [r["eps_0.0001"]["atoms_per_point"]], ls="none", marker="o", mfc="white", mec=style.COLOR["master equation"], ms=4.5)
    ax.set(xscale="log", yscale="log", xlim=(0.01, 0.3), ylim=(3e2, 1e6), xlabel="⟨n⟩ of the cloud", ylabel="atoms per point")
    ax.legend(loc="upper right", fontsize=style.TEXT_MIN_PT, handlelength=1.8)
    sigma, count = np.linspace(0.0, 3.5, 71), absorption_count()["noise"]
    names = {"prediction": "the cloud after 10 ms", "0.05": "a cloud at ⟨n⟩ = 0.05", "0.1": "a cloud at ⟨n⟩ = 0.1"}
    for r, ls in zip(out["reach"], looks):
        q = [reach_points(r["red_points"], r["blue_points"], b["background"] + RESIDUALS[1], x ** 2 / ATOMS_PER_SHOT) for x in sigma]
        bx.plot(sigma, [(k["sigma_unit"] / (PRECISION * k["nbar_R"])) ** 2 for k in q], ls=ls, color=style.COLOR["master equation"], lw=style.DATA_PT, label=names[r["label"]])
    bx.axvline(count, color=style.MUTED, ls=style.DASHED, lw=0.8, zorder=0)
    bx.text(count - 0.06, 4.2e2, "%d photons\nabsorbed per atom" % COUNT_PHOTONS, ha="right", va="bottom", fontsize=style.TEXT_MIN_PT, color=style.MUTED)
    bx.set(xlim=(0.0, 3.5), xlabel="noise of the count (atoms per shot)")
    bx.tick_params(labelleft=False)
    bx.legend(loc="upper left", fontsize=style.TEXT_MIN_PT, handlelength=1.8)
    for q, letter in ((ax, "a"), (bx, "b")):
        style.panel(q, letter, x=-0.05, y=1.035)
    figures.save(fig, IMAGES, "fig5_reach", [os.path.join(RESULTS, "design.json")])


def budget_figure(d):
    """the systematic effects in the reading of the cloud after 10 ms, as the relative change of <n>_R that each causes"""
    out, q = d["design"], d["clouds"]
    moving, delayed = (max(abs(r[k] - 1) for r in q["rows"]) for k in ("moving_over_held", "delayed_over_now"))
    scan = [q["nbar_R"] for q in out["area_scan"]]
    tail = [abs(q["bias"]) for q in out["tail"]]
    field = min(r["shift"]["kHz"] for r in out["reach"]) / out["budget"]["field_kHz_per_mG"]
    rows = [("hot atoms off the axis", (min(tail[1:]), max(tail[1:]))), ("hotter sites off the axis", (tail[0], tail[0])), ("%.0f ms before the pulse" % (1e-3 * q["delay_us"]), (delayed, delayed)),
            ("axial field off by %.0f mG" % field, (BIAS_LIMIT, BIAS_LIMIT)),
            ("pulse area from %g to %g" % (AREA_SCAN[0], AREA_SCAN[-1]), ((max(scan) - min(scan)) / min(scan),) * 2), ("motion during the pulse", (moving, moving))]
    style.setup()
    fig, ax = style.figure("one", 5.4)
    fig.subplots_adjust(left=0.42, right=0.965, bottom=0.20, top=0.97)
    for y, (_, (lo, hi)) in enumerate(rows):
        color = style.COLOR["control"] if y < 2 else style.INK
        ax.plot([0.1, 100 * hi], [y, y], color=style.LIGHT, lw=0.8, ls=":", zorder=1)
        ax.plot([100 * lo, 100 * hi], [y, y], color=color, lw=1.4, zorder=2)
        ax.plot([100 * hi], [y], ls="none", marker="o" if y < 2 else "s", ms=5, mfc=color if y < 2 else "white", mec=color, zorder=3)
        ax.text(100 * hi * 1.3, y, "%.0f to %.0f" % (100 * lo, 100 * hi) if hi > 1.05 * lo else "%.1f" % (100 * hi), ha="left", va="center", fontsize=style.TEXT_MIN_PT, zorder=3)
    ax.axvline(100 * PRECISION, color=style.INK, lw=style.FRAME_PT, ls=style.DASHED, zorder=1)
    figures.row_names(ax, range(len(rows)), [r[0] for r in rows])
    ax.set(xscale="log", xlim=(0.1, 100.0), ylim=(len(rows) - 0.4, -0.6), xlabel="change of the reading (%)")
    ax.set_xticks([0.1, 1, 10, 100], ["0.1", "1", "10", "100"])
    figures.save(fig, IMAGES, "fig6_budget", [os.path.join(RESULTS, n) for n in ("design.json", "clouds.json")])


CONDITIONS = {"D2 tone": ("D2 line, second EOM tone", dict(color=style.COLOR["D2 line"], marker="s")), "D1": ("D1 line, no pump", dict(color=style.INK, marker="D", mfc="white", ls=style.DASHED))}


def addressed():
    """<n> of the atoms in |1,-1> over that of the cloud after 10 ms, for the clouds of CONDITIONS: {condition: {cloud: [(value, ratio)]}}, from chapters 14, 16 and 18. Every point has the
    settings optimized again at its value, but those of the purity, which hold them"""
    there = lambda folder: os.path.join(run.ROOT, folder, "results")
    out = {k: {} for k in ("purity", "R", "power", "start")}
    for name in CONDITIONS:
        rows = [r for r in O.load(there("14_polarization"), "final.json")["lines"][name] if not r["searched"]]
        ratio = lambda r: r["ground"]["1,-1"]["n"] / r["n_10ms"]
        out["purity"][name] = sorted([(r["extinction_dB"] or np.inf, ratio(r)) for r in rows], reverse=True)
        pure = out["purity"][name][0][1]
        cloud = lambda r: (r["searched"]["n_1m1"] / r["searched"]["n_10ms"])
        out["R"][name] = sorted([(r["R"], cloud(r)) for r in O.load(there("16_light_powers"), "light.json")["clouds"][name]] + [(0.5, pure)])
        whole = O.load(there("16_light_powers"), "whole.json")
        rows = [(r["power_W"], cloud(dict(searched=whole["cloud"]) if name == "D2 tone" and r["power_W"] == whole["power_W"] else r)) for r in O.load(there("16_light_powers"), "power.json")["clouds"][name]
                if name != "D2 tone" or r["power_W"] <= whole["power_W"]]
        out["power"][name] = sorted(rows + [(0.5, pure)])
        out["start"][name] = [(k, r["best"]["n_home"] / r["best"]["n_10ms"]) for k, r in enumerate(sorted(O.load(there("18_initial_temperature"), "starts.json")["clouds"][name],
                                                                                                    key=lambda r: ("colder", "default", "hotter").index(r["start"])))]
    return out


def conditions_figure(d):
    """the ratio of addressed() against the purity of the light, the returned light, the power of the lattice and the initial temperature"""
    import config
    q = addressed()
    fig, axs = style.figure("two", 5.6, ncols=4, sharey=True)
    fig.subplots_adjust(left=0.075, right=0.99, bottom=0.215, top=0.80, wspace=0.10)
    for ax, key in zip(axs, q):
        for name, (label, look) in CONDITIONS.items():
            x = range(len(q[key][name])) if key in ("purity", "start") else [v for v, _ in q[key][name]]
            ax.plot(x, [r for _, r in q[key][name]], lw=1.2, ms=4.2, label=label, **look)
        ax.axhline(1.0, color=style.LIGHT, lw=style.FRAME_PT, zorder=0)
    dB = [v for v, _ in q["purity"]["D2 tone"]]
    axs[0].set_xticks(range(len(dB)), ["pure" if np.isinf(v) else "%g" % v for v in dB])
    axs[0].set(xlabel="extinction ratio (dB)", ylabel="⟨n⟩, addressed / all atoms", ylim=(0, 1.6))
    axs[1].set(xlabel="returned fraction R", xlim=(0.03, 0.55), xticks=(0.1, 0.3, 0.5))
    axs[2].set_xscale("log")
    axs[2].set_xticks([v for v, _ in q["power"]["D1"]], ["%g" % v for v, _ in q["power"]["D1"]])
    axs[2].xaxis.set_minor_formatter(style.plt.NullFormatter())
    axs[2].set(xlabel="lattice beam power (W)", xlim=(0.21, 2.4))
    axs[3].set_xticks(range(3), ["%.0f/%.0f" % config.STARTS[s] for s in ("colder", "default", "hotter")])
    axs[3].set(xlabel="initial temperature (µK)", xlim=(-0.35, 2.35))
    for ax, letter in zip(axs, "abcd"):
        style.panel(ax, letter, x=-0.04, y=1.04)
    fig.legend(*axs[0].get_legend_handles_labels(), loc="upper center", ncol=2, frameon=False, fontsize=style.TICK_PT, columnspacing=1.8, handlelength=2.2)
    figures.save(fig, IMAGES, "figA1_conditions", [])


# the pages -----------------------------------------------------------------------------------------------------------------------------------
def page_values(d):
    """the numbers that the pages quote: those of core.pages.thermometry_content, the highest transfers of Fig. 15.2, and the atoms in |1,-1> of the impure clouds of chapter 14"""
    v = pages.thermometry_content(os.path.join(RESULTS, "design.json"))
    x, t = np.array(d["spectra"]["delta_kHz"]), d["spectra"]["transfer"]
    top = lambda key, side: max(y for y, e in zip(t[key], side * x) if e > 80)
    for k, key in (("start", "before"), ("d2", "D2, second tone, clock field"), ("d1", "D1, no pump, near zero field")):
        v["sp_red_" + k], v["sp_blue_" + k] = pages.sci(top(key, -1), 1) if top(key, -1) < 0.01 else "%.2f" % top(key, -1), "%.2f" % top(key, 1)
    lines = O.load(os.path.join(run.ROOT, "14_polarization", "results"), "final.json")["lines"]
    for k, name in (("d1", "D1"), ("d2", "D2 tone")):
        r = next(r for r in lines[name] if r["extinction_dB"] == 20.0 and not r["searched"])
        v["im_share_" + k], v["im_over_" + k] = "%.0f" % (100 * r["ground"]["1,-1"]["pop"]), "%.1f" % (r["ground"]["1,-1"]["n"] / r["n_10ms"])
    q = addressed()
    every = lambda name: [r for key in ("R", "power", "start") for _, r in q[key][name]]
    v.update(ad_lo_d2="%.1f" % min(every("D2 tone")), ad_hi_d2="%.1f" % max(every("D2 tone")), ad_lo_d1="%.1f" % min(every("D1")), ad_hi_d1="%.1f" % max(every("D1")))
    return v


def page_content():
    v = page_values(load("spectra"))
    block = lambda page, *names: ({n: {"nav": pages.nav_block(HERE, page), "contents": pages.contents_block(os.path.join(HERE, page))}[n] for n in names}, v)
    return pages.restrict(HERE, {"README.md": block("README.md", "nav"), "APPENDIX.md": block("APPENDIX.md", "nav", "contents"), "VALIDATION.md": block("VALIDATION.md", "nav", "contents")})


if __name__ == "__main__":
    data = load("design", "clouds", "spectra")
    setup_figure()
    for draw in (spectra_figure, clouds_figure, background_figure, reach_figure, budget_figure, conditions_figure):
        draw(data)
    pages.sync_all(HERE, page_content())
