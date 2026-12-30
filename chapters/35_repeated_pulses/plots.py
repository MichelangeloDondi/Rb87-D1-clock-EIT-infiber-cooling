"""The figures of chapter 35 and the generated parts of its pages, all from the files in results/ that run.py writes:

    python plots.py

Fig. 35.1 (images/fig1_sequence.png): the outputs of the control system during one run, and one cycle of the train.
Fig. 35.2 (images/fig2_train.png): the atoms of each axial level that the train counts, against the number of cycles and the distance from the axis.
Fig. 35.3 (images/fig3_apparatus.png): the true value over the reading of both measurements, for every apparatus.
Fig. 35.4 (images/fig4_trials.png): the uncertainty of <n> and the share of the measurements that hold the true value, against the number of atoms.
Fig. 35.5 (images/fig5_returned.png): Raman beams that return through the acousto-optic modulator of the cooling light, and Raman light that a surface sends back.

The numbers that the pages quote are page_values(), written into their markers by core.pages.sync_all.
"""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads, so that a redraw is byte-identical
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
import numpy as np                                                 # noqa: E402
from core import constants as C, curves, figures, optimize as O, pages, raman as RA, shelving as SH, style, trajectories as TR, trap              # noqa: E402

CHAPTER, ROOT = 35, os.path.dirname(HERE)
IMAGES, RESULTS = os.path.join(HERE, "images"), os.path.join(HERE, "results")
two = pages.plain
FILES = ("train", "apparatus", "trials", "echo", "phase")
READ, CLEAN_US, COUNT_US = 16, 200.0, 50.0                         # the cycles of a measurement, the clean-up and each count
RAMAN, SHELVE = "#882255", style.OKABE_ITO["bluish_green"]
NAMES = {"D2 tone": "clock pair", "D2 stretched": "stretched pair"}
LOOK = {"D2 tone": dict(color=style.OKABE_ITO["blue"], marker="s"), "D2 stretched": dict(color=style.OKABE_ITO["vermilion"], marker="D")}
WAYS = {"spectrum": "sideband ratio", "train": "repeated pulses"}


def load(*names):
    return {n: O.load(RESULTS, n + ".json") for n in names if os.path.exists(os.path.join(RESULTS, n + ".json"))}


def path(*names):
    return [os.path.join(RESULTS, n + ".json") for n in names]


def sequence_figure(d):
    """(a) the run from the end of the cooling to the counts and (b) one cycle"""
    T = SH.Train()
    start, end = CLEAN_US + 25.0, CLEAN_US + 25.0 + READ * T.cycle_us
    bell = lambda u: 0.42 - 0.5 * np.cos(2 * np.pi * u) + 0.08 * np.cos(4 * np.pi * u)
    style.setup()
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, 6.6 * style.CM))
    ax, bx = fig.add_axes([0.20, 0.175, 0.42, 0.66]), fig.add_axes([0.70, 0.175, 0.285, 0.66])
    rows = ("control and pump", "Raman beams", "Raman frequency", "σ⁺ light on F = 2 → F′ = 3", "σ⁺ light on F = 1 → F′ = 2")
    colors = (style.COLOR["control"], RAMAN, RAMAN, SHELVE, style.COLOR["dark-state pump"])
    pulses = [(start + c * T.cycle_us + k * (T.duration_us + T.shelve_us), delta) for c in range(READ) for k, delta in enumerate(T.deltas_kHz)]
    count = [(end + 10.0, end + 10.0 + COUNT_US), (end + 90.0, end + 90.0 + COUNT_US)]
    level = lambda delta: 0.15 + 0.5 * (delta - 140.0) / 160.0
    for a, inside in ((ax, None), (bx, (start, start + T.cycle_us))):
        for k, (name, color) in enumerate(zip(rows, colors)):
            y = len(rows) - 1 - k
            a.axhline(y, color=style.LIGHT, lw=0.6, zorder=0)
            if a is ax:
                a.text(-0.02, y + 0.3, name, transform=a.get_yaxis_transform(), ha="right", va="center", fontsize=style.TEXT_MIN_PT)
        shown = [p for p in pulses if inside is None or inside[0] <= p[0] < inside[1]]
        if inside is None:
            a.fill_between([-420, CLEAN_US], 4, 4.62, color=colors[0], lw=0)
            for t0, t1 in count:
                a.fill_between([t0, t1], 1, 1.62, color=SHELVE, lw=0)
            a.fill_between([count[0][1] + 8, count[1][0] - 8], 0, 0.62, color=colors[4], lw=0)
        for t0, delta in shown:
            t = np.linspace(t0, t0 + T.duration_us, 40)
            a.fill_between(t, 3, 3 + 0.62 * bell((t - t0) / T.duration_us), color=RAMAN, lw=0)
            a.plot([t0 - T.shelve_us, t0 + T.duration_us], [2 + level(delta)] * 2, color=RAMAN, lw=1.2, solid_capstyle="butt")
            a.fill_between([t0 + T.duration_us, t0 + T.duration_us + T.shelve_us], 1, 1.62, color=SHELVE, lw=0)
            if inside is not None:
                a.text(t0 + 0.5 * T.duration_us, 2 + level(delta) + 0.06, "−%.0f kHz" % delta, ha="center", va="bottom", fontsize=style.TEXT_MIN_PT)
        a.set(ylim=(-0.12, 5.0), yticks=[])
        a.spines["left"].set_visible(False)
    ax.set(xlim=(-420, count[1][1] + 60), xlabel="time after the cooling (µs)")
    bx.set(xlim=(start - 6, start + T.cycle_us + 6), xlabel="time (µs)")
    ticks = np.arange(0, T.cycle_us + 1, 40)
    bx.set_xticks(start + ticks, ["%.0f" % v for v in ticks])
    for t0, t1, text in ((-420, 0, "cooling"), (0, CLEAN_US, "clean-\nup"), (start, end, "%d cycles of the train" % READ), (count[0][0], count[1][1], "two\ncounts")):
        ax.text(0.5 * (t0 + t1), 5.02, text, ha="center", va="bottom", fontsize=style.TEXT_MIN_PT, linespacing=1.0)
        ax.axvspan(t0, t1, color=style.LIGHT, alpha=0.18, lw=0, zorder=0)
    bx.text(start + 0.5 * T.cycle_us, 5.02, "one cycle", ha="center", va="bottom", fontsize=style.TEXT_MIN_PT)
    style.panel(ax, "a", x=-0.45, y=1.06)
    style.panel(bx, "b", x=-0.08, y=1.06)
    figures.save(fig, IMAGES, "fig1_sequence", path("train"))


LEVEL = {0: dict(color=style.INK, marker="o"), 1: dict(color=style.OKABE_ITO["blue"], marker="s"), 2: dict(color=style.OKABE_ITO["vermilion"], marker="D"), 3: dict(color=style.OKABE_ITO["bluish_green"], marker="^")}


def train_figure(d):
    """(a) the atoms of each axial level that have left |1,-1> against the number of cycles and (b) against the distance from the axis, with the transfer of a single pulse"""
    q = d["train"]
    fig, (ax, bx) = style.figure("two", 7.0, ncols=2)
    fig.subplots_adjust(left=0.08, right=0.985, bottom=0.15, top=0.80, wspace=0.24)
    for r in q["levels"]:
        share = np.array(r["cycles"], float)
        look = dict(LEVEL[r["level"]], **({} if r["level"] else dict(ls="none")))          # so few atoms of n = 0 that a line would say too much
        ax.plot(q["cycles"], np.where(share > 0, share, np.nan), ms=4, lw=style.DATA_PT, label="n = %d" % r["level"], **look)
    ax.plot(q["cycles"], np.mean([r["cycles"] for r in q["carrier"]], axis=0), color=style.MUTED, lw=style.DATA_PT, marker="v", ms=4, mfc="white", label="on the carrier")
    ax.plot(q["cycles"], q["scattered"], color=style.MUTED, lw=style.DATA_PT, ls=style.DOTTED, label="Raman scattering")
    ax.set(yscale="log", ylim=(1e-4, 1.6), xlim=(0, 21), xlabel="number of cycles", ylabel="share of the atoms counted")
    ax.axvline(READ, color=style.LIGHT, lw=0.8, zorder=0)
    ax.legend(loc="lower center", frameon=False, fontsize=style.TEXT_MIN_PT, bbox_to_anchor=(0.53, 1.0), ncol=3)
    k = q["cycles"].index(READ)
    mid = 0.5 * (np.array(q["bins_um"][:-1]) + np.array(q["bins_um"][1:]))
    for r in q["levels"]:
        if r["level"]:
            pts = np.array([(m, v[k]) for m, v in zip(mid, r["rings"]) if v is not None])
            curves.draw(bx, *pts.T, 0.02 * np.ones(len(pts)), ms=4, lw=style.DATA_PT, label="train, n = %d" % r["level"], **LEVEL[r["level"]])
    one = [(s["r_um"], s["red"][1]) for s in q["single"] if len(s["red"]) > 1]
    bx.plot(*curves.fit([a for a, _ in one], np.array([b for _, b in one]) / one[0][1], 0.02, "falling")[:2], color=style.MUTED, lw=style.DATA_PT, ls=style.DASHED, label="single pulse, n = 1")
    bx.set(ylim=(0, 1.15), xlim=(0, 20), xlabel="distance from the axis (µm)", ylabel="share of the atoms counted")
    bx.legend(loc="lower center", frameon=False, fontsize=style.TEXT_MIN_PT, bbox_to_anchor=(0.53, 1.0), ncol=2)
    for a, letter in ((ax, "a"), (bx, "b")):
        a.set_xticks((0, 5, 10, 15, 20))
        style.panel(a, letter, x=0.0, y=1.03)
    figures.save(fig, IMAGES, "fig2_train", path("train"))


def apparatus_figure(d):
    """the true value over the reading, for <n> from the sideband ratio, for <n> from the train and for the share of the atoms above the ground level from the train"""
    fig, axs = style.figure("two", 6.4, ncols=3, sharey=True)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.17, top=0.84, wspace=0.07)
    cases = (("spectrum, n", "n", "⟨n⟩ over ⟨n⟩_R", "sideband ratio"), ("train, n", "n", "", "repeated pulses, ⟨n⟩ over the count"), ("train, P1", "P1", "", "repeated pulses, P(n ≥ 1) over the count"))
    for ax, (case, what, _, title), letter in zip(axs, cases, "abc"):
        for name, q in d["trials"]["clouds"].items():
            c = q["cases"][case]
            ax.plot(q["truth"][what], c["ratio"], ls="none", ms=3.6, mfc="none", mew=0.9, label="D2 line, %s" % NAMES[name], **LOOK[name])
            ax.axhspan(c["median"] - c["spread"], c["median"] + c["spread"], color=LOOK[name]["color"], alpha=0.13, lw=0)
        ax.axhline(1.0, color=style.MUTED, lw=0.7)
        ax.set(xscale="log", ylim=(0.6, 2.2), xlabel="true %s" % ("⟨n⟩" if what == "n" else "P(n ≥ 1)"))
        ax.set_title(title, fontsize=style.TICK_PT)
        style.panel(ax, letter, x=0.13, y=0.89)
    axs[0].set_ylabel("true value over the reading")
    fig.legend(*axs[0].get_legend_handles_labels(), loc="upper center", ncol=2, frameon=False, fontsize=style.TICK_PT)
    figures.save(fig, IMAGES, "fig3_apparatus", path("trials"))


def trials_figure(d):
    """(a) the uncertainty of the stated <n> and (b) the measurements whose uncertainty holds the true value, against the number of atoms"""
    fig, (ax, bx) = style.figure("two", 6.0, ncols=2)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.175, top=0.845, wspace=0.22)
    for name, q in d["trials"]["clouds"].items():
        for way, ls, mfc in (("spectrum", style.DASHED, "white"), ("train", "-", LOOK[name]["color"])):
            rows = q["cases"][way + ", n"]["atoms"]
            look = dict(ls=ls, mfc=mfc, ms=4, lw=style.DATA_PT, **LOOK[name])
            ax.plot([r["N"] for r in rows], [100 * r["error"] for r in rows], label="%s, %s" % (NAMES[name], WAYS[way]), **look)
            bx.plot([r["N"] for r in rows], [100 * r["inside"] for r in rows], **look)
    bx.axhline(68, color=style.MUTED, lw=0.7)
    ax.set(xscale="log", yscale="log", xlabel="atoms of the whole measurement", ylabel="uncertainty of ⟨n⟩ (percent)", ylim=(4, 200))
    ax.set_yticks((5, 10, 20, 50, 100), ["5", "10", "20", "50", "100"])
    bx.set(xscale="log", xlabel="atoms of the whole measurement", ylabel="true ⟨n⟩ inside (percent)", ylim=(0, 100))
    fig.legend(*ax.get_legend_handles_labels(), loc="upper center", ncol=4, frameon=False, fontsize=style.TEXT_MIN_PT)
    for a, letter in ((ax, "a"), (bx, "b")):
        style.panel(a, letter, x=0.0, y=1.03)
    figures.save(fig, IMAGES, "fig4_trials", path("trials"))


AOM_MHz = -198.2                                                   # the shift of the returned light in the design of chapter 13
EOM_GHz, INDEX = 1e-3 * C.GROUND_HFS_MHZ, 1.0                             # the drive of an electro-optic modulator that makes the second Raman frequency, and its index


def coupling(d_mm):
    """the Rabi frequency of the pairs of opposite directions, over its largest value, when a modulator puts all its lines into one beam that returns from a mirror at the distance d_mm: each pair of neighboring
    lines drives the transition, and their sum follows J_1(2 beta |sin(2 pi f d / c)|)"""
    from scipy.special import jv
    f = lambda x: np.abs(jv(1, 2 * INDEX * np.abs(np.sin(x))))
    return f(2 * np.pi * EOM_GHz * 1e9 * 1e-3 * np.asarray(d_mm) / 2.99792458e8) / f(np.linspace(0, np.pi, 2001)).max()


def returned_figure(d):
    """(a) the four pairs of fields of one returned beam against their two-photon frequency, (b) the coupling against the distance of the atoms from the mirror, and (c) the transfers with light that a surface
    sends back"""
    from matplotlib.patches import FancyArrowPatch
    fig, (ax, bx, cx) = style.figure("two", 6.2, ncols=3, gridspec_kw=dict(width_ratios=(1.25, 0.8, 1.0)))
    fig.subplots_adjust(left=0.02, right=0.985, bottom=0.18, top=0.88, wspace=0.42)
    for k, (f, arrows, said) in enumerate(((0.0, ((1, 1), (-1, 2)), "beam 1 forward,\nbeam 2 returned"), (-AOM_MHz, ((1, 1), (1, 2)), "both forward or\nboth returned"), (-2 * AOM_MHz, ((-1, 1), (1, 2)), "beam 1 returned,\nbeam 2 forward"))):
        ax.vlines(f, 0, 0.42, color=RAMAN, lw=2.0 if k == 0 else 1.2, ls="-" if k == 0 else style.DASHED)
        for sign, which in arrows:
            y = 0.62 if which == 1 else 0.52
            ax.add_patch(FancyArrowPatch((f - 38 * sign, y), (f + 38 * sign, y), arrowstyle="-|>", mutation_scale=7, color=RAMAN if which == 1 else style.MUTED, lw=1.3))
            if k == 0:
                ax.text(f - 50, y, "%d" % which, ha="right", va="center", fontsize=style.TEXT_MIN_PT, color=RAMAN if which == 1 else style.MUTED)
        ax.text(f, 0.70, said, ha="center", va="bottom", fontsize=style.TEXT_MIN_PT, linespacing=1.1)
        ax.text(f + 6, 0.20, ("sideband", "carrier\nalone", "far off")[k], ha="left", va="center", fontsize=style.TEXT_MIN_PT, linespacing=1.1)
    ax.set(xlim=(-75, 475), ylim=(0, 1.0), yticks=[], xlabel="two-photon detuning (MHz)")
    ax.set_xticks((0, -AOM_MHz, -2 * AOM_MHz), ["0", "%.0f" % -AOM_MHz, "%.0f" % (-2 * AOM_MHz)])
    ax.spines["left"].set_visible(False)
    x = np.linspace(0, 50, 1001)
    bx.plot(x, coupling(x), color=RAMAN, lw=style.DATA_PT)
    bx.set(xlim=(0, 50), ylim=(0, 1.05), xlabel="distance from a zero (mm)", ylabel="Rabi frequency (relative)")
    rows = [q for q in d["echo"]["single"] if q["r_um"] == 7.0]
    look = {"carrier": (style.MUTED, "o", "carrier, weak pulse"), "blue": (style.OKABE_ITO["blue"], "s", "blue sideband"), "red": (style.OKABE_ITO["vermilion"], "D", "red sideband")}
    for j, (key, (color, marker, said)) in enumerate(look.items()):
        for q in rows:
            at, base = 100 * q["share"] * (0.86, 1.0, 1.16)[j], q["alone"][key]
            cx.plot([at, at], [q["low"][key] / base, q["high"][key] / base], color=color, lw=2.2, solid_capstyle="butt", label=said if q is rows[0] else None)
    cx.axhline(1.0, color=style.LIGHT, lw=0.8, zorder=0)
    cx.set(xscale="log", xlim=(0.06, 9), ylim=(0, 2.4), xlabel="light sent back (percent)", ylabel="transfer over that without it")
    cx.set_xticks((0.1, 1, 5), ["0.1", "1", "5"])
    cx.legend(loc="upper left", frameon=False, fontsize=style.TEXT_MIN_PT, handlelength=1.0)
    for a, letter, at in ((ax, "a", 0.10), (bx, "b", 0.0), (cx, "c", 0.0)):
        style.panel(a, letter, x=at, y=1.02)
    figures.save(fig, IMAGES, "fig5_returned", path("echo"))


# the numbers of the pages -------------------------------------------------------------------------------------------------------------------------
def page_values(d):
    T = SH.Train()
    A = 2e-3 * np.pi * T.rabi_kHz * 0.42 * RA.TAU_US                # the area of a pulse of the design of chapter 15 with the same peak
    beams = RA.raman_design(RA.RAMAN_DETUNING_GHZ, RA.DESIGN, A)
    v = dict(shelve_from="%.0f" % abs(T.shelve_from_axis_MHz), rabi="%.0f" % T.rabi_kHz, pulse_us="%.0f" % T.duration_us, shelve_us="%.0f" % T.shelve_us, cycle_us="%.0f" % T.cycle_us, train_ms="%.1f" % (1e-3 * READ * T.cycle_us), power1="%.0f" % float("%.2g" % beams["powers_uW"][0]),
             power2="%.0f" % float("%.2g" % beams["powers_uW"][1]), scattered="%.1f" % (1e3 * T.scattered(READ)))
    if "phase" in d:
        v.update(phase_again="%.1f" % (100 * d["phase"]["again"][0]), phase_kept="%.1f" % (100 * d["phase"]["kept"][0]))
    if "train" in d:
        q = d["train"]
        k = q["cycles"].index(READ)
        up = [r["cycles"][k] for r in q["levels"] if r["level"]]
        v.update(up_low="%.0f" % (100 * min(up)), up_high="%.0f" % (100 * max(up)), stay="%.1g" % (100 * q["levels"][0]["cycles"][k]), first="%.0f" % (100 * q["levels"][1]["cycles"][0]))
        v.update(carrier="%.0f" % (100 * np.mean([r["cycles"][k] for r in q["carrier"]])), unmixed="%.0f" % (100 * np.mean([r["cycles"][k] for r in q["unmixed"]])))
        v["wrong"] = "%.0f" % (100 * max(abs(r["cycles"][k] - q["levels"][1]["cycles"][k]) for r in q["errors"].values()))
        photons = np.mean([r["photons"] for r in q["levels"][1:]])
        v.update(photons="%.0f" % float("%.1g" % photons), heat="%.0f" % float("%.1g" % (photons * 2 * TR.recoil_uK("D2"))), depth="%.0f" % float("%.2g" % (1e3 * trap.depth_MHz() / C.KHZ_PER_UK)))
    if "echo" in d:
        q = {(r["r_um"], r["share"]): r for r in d["echo"]["single"]}
        spread = lambda share, key: 100 * max(abs(r[side][key] / r["alone"][key] - 1) for (_, s), r in q.items() if s == share for side in ("low", "high"))
        v.update(echo_carrier="%.0f" % spread(0.01, "carrier"), echo_sideband="%.0f" % spread(0.01, "red"), echo_reading="%.1g" % max(spread(s, "reading") for s in (0.001, 0.01, 0.05)))
        one = d["echo"]["train"]["1"]
        v["echo_train"] = "%.1f" % (100 * max(abs(x / one["alone"] - 1) for x in one["shares"]["0.05"]))
        v["period_mm"] = "%.0f" % (1e3 * 2.99792458e8 / (2 * EOM_GHz * 1e9))
        v["strong_mm"] = "%.0f" % (np.mean(coupling(np.linspace(0, 1e3 * 2.99792458e8 / (2 * EOM_GHz * 1e9), 4001)) > 0.9) * 1e3 * 2.99792458e8 / (2 * EOM_GHz * 1e9))
        v["aom"] = "%.0f" % abs(AOM_MHz)
    for name, q in d.get("trials", {}).get("clouds", {}).items():
        t = "clock" if name == "D2 tone" else "stretched"
        for case, c in q["cases"].items():
            key = "%s_%s" % (case.replace(", ", "_").lower(), t)
            v.update({"factor_" + key: "%.2f" % c["median"], "spread_" + key: "%.2f" % c["spread"], "relative_" + key: "%.0f" % (100 * c["spread"] / c["median"])})
            for r in c["atoms"]:
                v["error_%s_%d" % (key, r["N"])] = "%.0f" % (100 * r["error"])
                v["inside_%s_%g" % (key, r["N"])] = "%.0f" % (100 * r["inside"])
        n = q["truth"]["n"]
        v.update({"n_low_" + t: two(min(n)), "n_high_" + t: two(max(n)), "n_mid_" + t: two(float(np.median(n)))})
    held = [100 * r["inside"] for q in d.get("trials", {}).get("clouds", {}).values() for r in q["cases"]["train, n"]["atoms"]]
    if held:
        v.update(inside_low="%.0f" % min(held), inside_high="%.0f" % max(held))
    return v


def page_content():
    d = load(*FILES)
    values = page_values(d)
    contents = lambda page: pages.contents_block(os.path.join(HERE, page))
    return pages.restrict(HERE, {"README.md": (dict(nav=pages.nav_block(HERE, "README.md")), values), "APPENDIX.md": (dict(nav=pages.nav_block(HERE, "APPENDIX.md"), contents=contents("APPENDIX.md")), values),
                                 "VALIDATION.md": (dict(nav=pages.nav_block(HERE, "VALIDATION.md"), contents=contents("VALIDATION.md")), values)})


FIGURES = {"sequence": (sequence_figure, ("train",)), "train": (train_figure, ("train",)), "apparatus": (apparatus_figure, ("trials",)), "trials": (trials_figure, ("trials",)), "returned": (returned_figure, ("echo",))}

if __name__ == "__main__":
    d = load(*FILES)
    for name, (draw, needs) in FIGURES.items():
        if (not sys.argv[1:] or name in sys.argv[1:]) and all(k in d for k in needs):
            draw(d)
    if not sys.argv[1:]:
        pages.sync_all(HERE, page_content())
