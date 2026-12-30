"""The figures of chapter 43 and the generated numbers of its pages.

Fig. 43.1 (images/fig1_velocities.png): the velocities of the atoms of each axial level after the lattice is lowered, and the swept pulse that counts the fast ones.
Fig. 43.2 (images/fig2_errors.png): the reading of the velocities with errors of the pulse and of the ramp, for four clouds, without and with a known step of the lattice.
Fig. 43.3 (images/fig3_estimators.png): the reading of five estimators over the true value in 64 apparatus.
Fig. 43.4 (images/fig4_limits.png): the uncertainty of the share of the excited atoms from two measurements and from both.
Fig. 43.5 (images/fig5_tone.png): the design with a further tone that shifts the two sublevels of its pair apart, across the core and in the clouds.
Fig. 43.6 (images/fig6_order.png): the error of a difference between two settings for five orders of the runs."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, HERE)
import numpy as np                                                 # noqa: E402
from scipy.ndimage import gaussian_filter1d                        # noqa: E402
import config                                                      # noqa: E402
from core import aom, curves, figures, motion, narrow, optimize as O, pages, style, trap          # noqa: E402
import run                                                         # noqa: E402

STEP_RAD = 0.2                             # the step of the lattice in the measurement
IMAGES, RESULTS = os.path.join(HERE, "images"), os.path.join(HERE, "results")
FILES = ("mapping", "held", "pulse", "reading", "known", "estimators", "limits", "order", "tone", "free", "again")
LEVEL = ((style.INK, "-"), (style.OKABE_ITO["vermilion"], "-"), (style.OKABE_ITO["blue"], style.DASHED), (style.OKABE_ITO["bluish_green"], style.DOTTED))
CLOUDS = {"design to build now": (style.OKABE_ITO["blue"], "o"), "stretched pair with a program": (style.OKABE_ITO["vermilion"], "s"), "after ten cycles of pulses": (style.OKABE_ITO["reddish_purple"], "D")}
two = lambda x: "%.*f" % (2 if x >= 0.095 else 3 if x >= 0.0095 else 4, x)


def path(*names):
    return [os.path.join(RESULTS, n + ".json") for n in names]


def load():
    return {n: O.load(RESULTS, n + ".json") for n in FILES if os.path.exists(os.path.join(RESULTS, n + ".json"))}


def velocities_figure(d):
    q, p = d["mapping"], d["pulse"]
    fig, (ax, bx) = style.figure("two", 6.6, ncols=2)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.165, top=0.90, wspace=0.24)
    edges = np.array(q["edges"])
    centers, width = 0.5 * (edges[1:] + edges[:-1]), edges[1] - edges[0]
    for n, (color, ls) in enumerate(LEVEL):
        h = np.array(next(r["histogram"] for r in q["rows"] if (r["time_us"], r["T_uK"]) == (run.RAMP_US, 200.0))[n])
        ax.plot(centers, gaussian_filter1d(h, 3.0, mode="reflect") / width, color=color, ls=ls, lw=style.DATA_PT, label="n = %d" % n)          # smooth over 0.075 recoils
    ax.set(xlim=(0, 4.4), ylim=(0, 1.15), xlabel="axial speed (recoils of a lattice photon)", ylabel="share of the atoms per recoil")
    ax.legend(loc="lower left", bbox_to_anchor=(0.05, 1.0), ncol=4, frameon=False, fontsize=style.TEXT_MIN_PT, columnspacing=1.0, handlelength=1.8)
    for c, (color, ls), z in zip([c for c in p["curves"] if c["shift_kHz"] == 0.0], (LEVEL[0], LEVEL[2], (LEVEL[1][0], style.DOTTED)), (2.2, 2.4, 2.0)):
        for k, moved in enumerate(c["moved"]):
            bx.plot(p["v"], moved, color=color, ls=ls, lw=1.1, zorder=z, label="%.0f%% light" % (100 * c["power"]) if k == 0 else None)
    for n in range(4):                                             # the zones of the levels
        bx.axvspan(n, n + 1, color=style.LIGHT, alpha=0.45 if n % 2 == 0 else 0.0, lw=0, zorder=0)
        bx.text(n + 0.5 if n else 0.5, 1.09, "n = %d" % n, ha="center", va="center", fontsize=style.TEXT_MIN_PT)
    bx.set(xlim=(0, 4), ylim=(-0.02, 1.16), xlabel="axial speed (recoils of a lattice photon)", ylabel="share of the atoms counted")
    bx.legend(loc="lower left", bbox_to_anchor=(0.05, 1.0), ncol=3, frameon=False, fontsize=style.TEXT_MIN_PT, columnspacing=1.0, handlelength=1.8, title=None)
    style.panel(ax, "a", x=0.0, y=1.02)
    style.panel(bx, "b", x=0.0, y=1.02)
    figures.save(fig, IMAGES, "fig1_velocities", path("mapping", "pulse"))


WRONG = (("power 0.7", "30 percent less light"), ("power 0.85", "15 percent less light"), ("frequency +0.3 kHz", "frequency 0.3 kHz too high"), ("frequency -0.3 kHz", "frequency 0.3 kHz too low"), ("160 uK", "160 µK across the core"), ("240 uK", "240 µK across the core"))


def errors_figure(d):
    rows, steps = d["reading"]["rows"], [q for q in d["known"]["rows"] if q["step_rad"] == STEP_RAD]
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, 6.6 * style.CM))
    style.setup()
    ax, bx = fig.add_axes([0.215, 0.18, 0.36, 0.66]), fig.add_axes([0.615, 0.18, 0.36, 0.66])
    for a in (ax, bx):
        for y in range(0, len(WRONG), 2):
            a.axhspan(y - 0.5, y + 0.5, color=style.LIGHT, alpha=0.25, lw=0, zorder=0)
        a.axvline(0, color=style.INK, lw=style.FRAME_PT, zorder=1)
        a.set(xlabel="error of P(n ≥ 1) (percent)", ylim=(len(WRONG) - 0.5, -0.5), xlim=(-20, 20), yticks=[])
        a.spines["left"].set_visible(False)
    for r in rows:
        color, marker = CLOUDS[r["cloud"]]
        ax.plot([100 * (r["wrong"].get(k, 1.0) - 1) for k, _ in WRONG], np.arange(len(WRONG)), ls="none", marker=marker, ms=5, color=color, label=r["cloud"])
        one = next(q["over"] for q in steps if q["cloud"] == r["cloud"])
        bx.plot([100 * (one[k] - 1) for k, _ in WRONG], np.arange(len(WRONG)), ls="none", marker=marker, ms=5, color=color)
    figures.row_names(ax, range(len(WRONG)), [q for _, q in WRONG])
    ax.set_title("factor of the simulation", fontsize=style.TICK_PT)
    bx.set_title("step of the lattice, no factor", fontsize=style.TICK_PT)
    fig.legend(*ax.get_legend_handles_labels(), loc="upper center", ncol=4, frameon=False, fontsize=style.TEXT_MIN_PT, columnspacing=1.0, handletextpad=0.2)
    style.panel(ax, "a", x=0.0, y=1.02)
    style.panel(bx, "b", x=0.0, y=1.02)
    figures.save(fig, IMAGES, "fig2_errors", path("reading", "known"))


ESTIMATORS = (("ratio of the sidebands", "ratio of the sidebands, ⟨n⟩"), ("train, <n>", "train of pulses, ⟨n⟩"), ("train, P1", "train of pulses, P(n ≥ 1)"), ("velocities, P1", "velocities, P(n ≥ 1)"), ("velocities with a step, P1", "velocities and a step, P(n ≥ 1)"), ("every atom", "addressed over all atoms, P(n ≥ 1)"))
DESIGNS = (("D2 tone", "clock pair", style.OKABE_ITO["blue"], "s"), ("D2 stretched", "stretched pair", style.OKABE_ITO["vermilion"], "o"))


def estimators_figure(d):
    q, rng = d["estimators"]["over"], np.random.default_rng(3)
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, 7.2 * style.CM))
    style.setup()
    ax = fig.add_axes([0.27, 0.165, 0.70, 0.74])
    for y in range(0, len(ESTIMATORS), 2):
        ax.axhspan(y - 0.5, y + 0.5, color=style.LIGHT, alpha=0.25, lw=0, zorder=0)
    for k, (design, said, color, marker) in enumerate(DESIGNS):
        for y, (name, _) in enumerate(ESTIMATORS):
            x, at = np.array(q[design][name]), y - 0.2 + 0.4 * k
            ax.plot(x, at + 0.09 * (rng.random(len(x)) - 0.5) * 2, ls="none", marker=marker, ms=2.6, color=color, alpha=0.35, mew=0)
            low, mid, high = np.quantile(x, (0.16, 0.5, 0.84))
            ax.plot([low, high], [at, at], color=color, lw=1.6, zorder=3)
            ax.plot([mid], [at], marker=marker, ms=6, color=color, mec="white", mew=0.7, ls="none", zorder=4, label=said if y == 0 else None)
    ax.axvline(1, color=style.INK, lw=style.FRAME_PT, zorder=1)
    figures.row_names(ax, range(len(ESTIMATORS)), [s for _, s in ESTIMATORS])
    ax.set(xlabel="reading over the true value", ylim=(len(ESTIMATORS) - 0.5, -0.5), xlim=(0.45, 1.35))
    ax.spines["left"].set_visible(False)
    fig.legend(*ax.get_legend_handles_labels(), loc="upper center", ncol=2, frameon=False, fontsize=style.TICK_PT, columnspacing=2.0)
    figures.save(fig, IMAGES, "fig3_estimators", path("estimators"))


def limits_figure(d):
    q = d["limits"]
    fig, axs = style.figure("two", 6.4, ncols=3, sharey=True)
    fig.subplots_adjust(left=0.08, right=0.985, bottom=0.17, top=0.86, wspace=0.07)
    shown = ("design to build now", "stretched pair with a program", "after ten cycles of pulses")
    for ax, name, letter in zip(axs, shown, "abc"):
        r = next(r for r in q["rows"] if r["cloud"] == name)
        for key, said, color, ls in (("train", "train of pulses", style.OKABE_ITO["blue"], style.DASHED), ("speed", "velocities", style.OKABE_ITO["vermilion"], style.DOTTED), ("both", "both", style.INK, "-")):
            ax.plot(q["atoms"], 100 * np.array(r[key]), color=color, ls=ls, label=said)
        ax.set(xscale="log", yscale="log", xlabel="atoms", title="%s,\nP(n ≥ 1) = %s" % (name, two(r["P1"])), ylim=(1, 300))
        ax.title.set_fontsize(style.TICK_PT)
        ax.set_yticks([2, 5, 10, 20, 50, 100, 200], ["2", "5", "10", "20", "50", "100", "200"])
        ax.yaxis.set_minor_formatter(style.plt.NullFormatter())
        ax.axhline(100 / 1.645, color=style.MUTED, lw=0.7, ls=style.DASHED, zorder=0)
        style.panel(ax, letter, x=0.0, y=1.02)
    axs[0].set_ylabel("uncertainty of P(n ≥ 1) (percent)")
    axs[0].legend(loc="upper right", frameon=False, fontsize=style.TEXT_MIN_PT)
    figures.save(fig, IMAGES, "fig4_limits", path("limits"))


KINDS = (("line", "a line over an hour", style.OKABE_ITO["blue"], "o"), ("walk", "a random walk", style.OKABE_ITO["bluish_green"], "^"), ("wave", "a wave of 20 minutes", style.OKABE_ITO["reddish_purple"], "D"), ("all", "all three", style.OKABE_ITO["vermilion"], "s"))


def order_figure(d):
    q = d["order"]
    names = list(q["rms"]["all"])
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, 5.6 * style.CM))
    style.setup()
    ax = fig.add_axes([0.235, 0.205, 0.70, 0.68])
    for y in range(0, len(names), 2):
        ax.axhspan(y - 0.5, y + 0.5, color=style.LIGHT, alpha=0.25, lw=0, zorder=0)
    for k, (kind, said, color, marker) in enumerate(KINDS):
        ax.plot([100 * q["rms"][kind][n] for n in names], np.arange(len(names)) + 0.14 * (k - 1.5), ls="none", marker=marker, ms=4.6, color=color, label=said)
    ax.axvline(100 * q["rms"]["counting"][names[2]], color=style.INK, lw=style.FRAME_PT, zorder=1)
    figures.row_names(ax, range(len(names)), names)
    ax.set(xscale="log", xlabel="rms error of the difference of two settings (percent of ⟨n⟩)", ylim=(len(names) - 0.5, -0.5), xlim=(0.6, 8), xticks=[1, 2, 5], xticklabels=["1", "2", "5"])
    ax.xaxis.set_minor_formatter(style.plt.NullFormatter())
    ax.spines["left"].set_visible(False)
    fig.legend(*ax.get_legend_handles_labels(), loc="upper center", ncol=4, frameon=False, fontsize=style.TICK_PT, columnspacing=1.4, handletextpad=0.2)
    figures.save(fig, IMAGES, "fig6_order", path("order"))


def shift(r):
    """S of Eq. (34.1) in units of the axial frequency in the light of a row"""
    return r["terms"]["others_kHz"] / r["terms"]["axial_kHz"]


def toned(d, dB, rest):
    """the rows of the stage tone in the order of S"""
    return sorted((r for r in d["tone"]["rows"] if r["extinction_dB"] == dB and r["rest"] == rest), key=shift)


def asked(r):
    """S / omega_z that Eq. (34.2) asks for in the light of a row"""
    return float(narrow.asked(r["terms"], O.load(run.folder(34), "asked.json")["87"]["edge"]["p"]))


def meets(rows):
    """S / omega_z at which the lights of rows fulfill Eq. (34.2)"""
    S = np.array([shift(r) for r in rows])
    return float(np.interp(0.0, S - [asked(r) for r in rows], S))


def tone_figure(d, equation="Eq. (34.2)", name="fig5_tone"):
    """(a) the narrow resonance across the core for three values of S beside the red sideband, and (b) <n> against S, with the frequency of the probe set again for each. Without a name it returns the figure"""
    fig, (ax, bx) = style.figure("two", 7.2, ncols=2)
    fig.subplots_adjust(left=0.075, right=0.988, bottom=0.145, top=0.93, wspace=0.22)
    r, pure = np.linspace(0.0, 18.0, 73), toned(d, None, False)
    p = np.array([float(trap.profile(q)) for q in r])
    crossed = O.load(run.folder(34), "across.json")["87"]["D2 F'2 one"]
    u, w, _ = curves.fit(np.array(crossed["r_um"]), np.array(crossed["visited"]) / max(crossed["visited"]), 0.12, "maximum")
    ax.fill_between(u, 0, 90 * np.maximum(w, 0.0) / max(w), color=style.LIGHT, alpha=0.55, lw=0, zorder=0)
    ax.text(8.0, 22, "atoms", ha="center", color=style.MUTED, fontsize=style.TICK_PT)
    ax.plot(r, [1e3 * np.diff(motion.Lattice(config.TRAP_POWER_W * q).energies(2))[0] / (2 * np.pi) for q in p], color=style.INK, lw=2.4, label="red sideband")
    for target, color, ls in ((0.0, style.OKABE_ITO["blue"], style.DASHED), (None, style.OKABE_ITO["bluish_green"], "-"), (1.6, style.OKABE_ITO["vermilion"], "-.")):
        q = next(x for x in pure if x["target"] == target)
        ax.plot(r, narrow.resonance(q["terms"], p), color=color, ls=ls, lw=1.6, label="narrow resonance, S = %s" % ("0" if target == 0 else "%.1f ω$_z$%s" % (shift(q), ", no tone" if target is None else "")))
    ax.set(xlim=(0, 18), ylim=(0, 620), xticks=range(0, 19, 3), xlabel="distance from the axis (µm)", ylabel="two-photon detuning (kHz)")
    ax.legend(loc="upper right", frameon=False, fontsize=style.TEXT_MIN_PT)
    for dB, rest, look, said in ((None, False, dict(color=style.INK, ls="-", marker="o", mfc=style.INK, ms=4.2, zorder=4), "moving cloud, pure light"), (20.0, False, dict(color=style.INK, ls=style.DASHED, marker="s", mfc="white", ms=6.0, zorder=3), "moving cloud, 20 dB"),
                                 (20.0, True, dict(color=style.OKABE_ITO["orange"], ls=style.DOTTED, marker=None, ms=4.2, zorder=2), "atom at rest on the axis, 20 dB")):
        rows = toned(d, dB, rest)
        bx.plot(*curves.through([shift(q) for q in rows], [q["n"] for q in rows], ylog=True), color=look["color"], ls=look["ls"], lw=1.5, zorder=1)
        clouds = [q for q in rows if "n_window" in q]
        if clouds:
            bx.errorbar([shift(q) for q in clouds], [q["n_window"] for q in clouds], yerr=[q["sem_window"] for q in clouds], elinewidth=0.9, **dict(look, ls="none"))
        bx.plot([], [], label=said, lw=1.5, **look)
    meet = meets(pure)
    bx.axvline(meet, ymax=0.70, color=style.MUTED, ls=":", lw=1.2, zorder=0)
    bx.text(meet - 0.02, 0.03, equation, transform=bx.get_xaxis_transform(), ha="right", va="bottom", fontsize=style.TEXT_MIN_PT, color=style.MUTED)
    bx.set(yscale="log", ylim=(0.006, 2.0), xticks=(0, 0.4, 0.8, 1.2, 1.6), xlabel="light shift S/ω$_z$ of the pair", ylabel="⟨n⟩")
    bx.set_yticks([0.01, 0.03, 0.1, 0.3], ["0.01", "0.03", "0.1", "0.3"])
    bx.minorticks_off()
    bx.legend(loc="upper left", frameon=False, fontsize=style.TEXT_MIN_PT)
    for a, letter in ((ax, "a"), (bx, "b")):
        style.panel(a, letter, x=0.0, y=1.02)
    if not name:
        return fig
    figures.save(fig, IMAGES, name, path("tone"))


# the numbers of the pages ---------------------------------------------------------------------------------------------------------------------------
def page_values(d):
    v = {}
    if "pulse" in d:
        low, high = d["pulse"]["curves"][0]["counted"]              # of the levels in the two windows
        v.update(c0="%.2f" % (100 * low[0]), c1="%.0f" % (100 * low[1]), c2="%.0f" % (100 * high[2]))
    if "mapping" in d:
        q = {(r["time_us"], r["T_uK"]): r for r in d["mapping"]["rows"]}
        one = q[run.RAMP_US, 200.0]["beyond"]
        v.update(cross="%.1f" % (100 * one["1"][0]), leak="%.2f" % (100 * one["1.6"][0]), ramp_ms="%g" % (1e-3 * run.RAMP_US), axis_cross="%.1f" % (100 * q[run.RAMP_US, None]["beyond"]["1"][0]))
        v.update({"leak_%g" % (1e-3 * t): "%.2f" % (100 * q[t, 200.0]["beyond"]["1.6"][0]) for t in run.RAMPS_US})
        v.update({"axis_%g" % (1e-3 * t): "%.1f" % (100 * q[t, None]["beyond"]["1"][0]) for t in run.RAMPS_US})
    if "held" in d:
        q = {r["T_uK"]: r for r in d["held"]["rows"]}
        v.update(held="%.0f" % (100 * q[200.0]["held"]), held_over="%.2f" % q[200.0]["over"], held_lo="%.2f" % min(r["over"] for r in q.values()), held_hi="%.2f" % max(r["over"] for r in q.values()), raised_leak="%.1f" % (100 * d["held"]["raised"]["beyond"]["1.6"][0]))
    if "reading" in d:
        q = {r["cloud"]: r for r in d["reading"]["rows"]}
        a, b = q["design to build now"], q["after ten cycles of pulses"]
        v.update(n_high=two(a["n"]), P_design=two(a["P1"]), shift_design="%.0f" % (100 * max(abs(a["wrong"][k] - a["over"]) for k in ("frequency +0.3 kHz", "frequency -0.3 kHz"))), shift_after="%.0f" % (100 * max(abs(b["wrong"][k] - b["over"]) for k in ("frequency +0.3 kHz", "frequency -0.3 kHz"))),
                 shake_130=two(100 * a["shaken"]["-130"]), shake_120=two(100 * a["shaken"]["-120"]), leak_after="%.0f" % (100 * b["background"]))
    if "known" in d:
        one = next(q for q in d["known"]["rows"] if q["cloud"] == "design to build now" and q["step_rad"] == STEP_RAD)
        w = one["over"]
        last = next(q["over"] for q in d["known"]["rows"] if q["cloud"] == "after ten cycles of pulses" and q["step_rad"] == STEP_RAD)
        v.update(step_after="%.0f" % (100 * max(abs(last[k] - last["exact"]) for k in ("frequency +0.3 kHz", "frequency -0.3 kHz"))))
        v.update(step_rad="%g" % STEP_RAD, added="%.0f" % (100 * one["added"]), step_design="%.0f" % np.ceil(100 * max(abs(w[k] - 1) for k, _ in WRONG[:4])), step_T="%.0f" % (100 * max(abs(w[k] - w["exact"]) for k in ("160 uK", "240 uK"))))
    if "estimators" in d:
        for design, k in (("D2 tone", "clock"), ("D2 stretched", "stretched")):
            for name, key in (("ratio of the sidebands", "ratio"), ("train, P1", "train"), ("velocities with a step, P1", "step"), ("every atom", "every")):
                low, mid, high = np.quantile(d["estimators"]["over"][design][name], (0.16, 0.5, 0.84))
                v.update({"est_%s_%s" % (key, k): "%.2f" % mid, "est_%s_width_%s" % (key, k): "%.0f" % (50 * (high - low) / mid)})
    if "limits" in d:
        q = d["limits"]
        i, rows = int(np.argmin(np.abs(np.array(q["atoms"]) - 1e5))), {r["cloud"]: r for r in q["rows"]}
        for name, k in (("design to build now", "design"), ("stretched pair with a program", "program"), ("after ten cycles of pulses", "after")):
            v["both_" + k] = "%.0f" % (100 * rows[name]["both"][i])
        a = rows["design to build now"]
        v.update(clash="%.0f" % (196 * np.hypot(a["train"][i], a["speed"][i])), atoms_design="10⁵", atoms_after="10⁴", spread_design="%.0f" % (100 * rows["design to build now"]["spread"]), spread_after="%.0f" % (100 * rows["after ten cycles of pulses"]["spread"]), scattered="%.2f" % (100 * q["scattered"]))
        b = rows["after ten cycles of pulses"]
        assert b["P1"] * (1 + 1.645 * b["both"][int(np.argmin(np.abs(np.array(q["atoms"]) - 1e4)))]) < 0.005
    if "order" in d:
        q = d["order"]["rms"]
        v.update(order_first="%.1f" % (100 * q["all"]["one setting after the other"]), order_noise="%.1f" % (100 * q["counting"]["in turn"]), order_random="%.1f" % (100 * q["all"]["at random"]))
    if "tone" in d:                                                    # the clouds with the tone at 20 dB, its power, the estimate of an atom at rest, S without the tone, where the estimate is lowest and where Eq. (34.2) is fulfilled
        cloud, rest = ({r["target"]: r for r in toned(d, 20.0, held)} for held in (False, True))
        low = [r["n"] for r in rest.values() if shift(r) > -0.1]
        v.update(tone_GHz="%.0f" % (1e-3 * d["tone"]["apart_MHz"]), tone_none=two(cloud[None]["n_window"]), tone_rest_low=two(min(low)), tone_rest_high=two(max(low)), tone_S="%.1f" % shift(cloud[None]), tone_meet="%.1f" % meets(toned(d, 20.0, False)))
        over = [r["n_window"] / r["n"] for r in d["tone"]["rows"] if "n_window" in r]
        v.update(tone_over_low="%.1f" % min(over), tone_over_high="%.1f" % max(over))
        for word, target in (("red", 1.2), ("far", 1.6), ("blue", 0.0)):
            r = cloud[target]
            v.update({"tone_" + word: two(r["n_window"]), "tone_S_" + word: "%.1f" % shift(r) if target else "0", "tone_uW_" + word: "%.1f" % (1e6 * aom.power_W("D2", abs(r["rabi_MHz"])))})
    if "free" in d:                                                    # the light without the shift of the pair, with every other setting searched again, beside the lowest light of chapter 14 with the same freedom, that at 25 G
        free = {r["extinction_dB"]: r for r in d["free"]["rows"]}
        own = {r["extinction_dB"]: r for r in O.load(run.folder(14), "high_field.json")["rows"] if r["name"] == run.DESIGN and r["R"] == 0.5 and r["tag"] == "held"}
        q, p = free[None]["terms"], O.load(run.folder(34), "asked.json")["87"]["edge"]["p"]
        at = p / (1 + q["moved_MHz"] / q["Delta_MHz"] * (1 - p))
        v.update(free_none=two(free[None]["n_window"]), free_20=two(free[20.0]["n_window"]), free_own=two(own[None]["n_window"]), free_own_20=two(own[20.0]["n_window"]), free_delta="%.2f" % abs(q["delta_eff_kHz"] / q["axial_kHz"]),
                 free_rule="%.2f" % ((np.sqrt(p) - at) / (1 - at)), free_field="%.0f" % free[None]["y"][5], free_photons="%.0f" % free[None]["photons"], free_photons_own="%.0f" % own[None]["photons"])
        assert q["delta_eff_kHz"] < 0
    if "again" in d:                                                   # the largest difference (percent) of the two programs for an atom held at a distance from the axis
        edge = {r["target"]: r for r in d["again"]["rows"] if r["r_um"] == max(run.AGAIN_UM)}
        v.update(again_um="%.0f" % max(run.AGAIN_UM), again_none=two(edge[None]["core"]), again_far=two(edge[1.6]["core"]), again_none_second=two(edge[None]["second"]), again_far_second=two(edge[1.6]["second"]))
        v["tone_again"] = "%.0f" % np.ceil(100 * max(abs(r["second"] / r["core"] - 1) for r in d["again"]["rows"]))
    light = {r["R"]: r["held"]["n_window"] for r in O.load(os.path.join(os.path.dirname(HERE), "16_light_powers", "results"), "light.json")["clouds"]["D2 tone"]}
    design = next(r["n_window"] for r in O.load(os.path.join(os.path.dirname(HERE), "13_second_drive", "results"), "final.json")["lines"]["D2"]["rows"] if r["name"] == "second tone on the EOM")
    v["returned_10"] = "%.0f" % (100 * (light[0.35] / design - 1) * np.log(0.9) / np.log(0.35 / 0.5))          # the rise of <n> with 10 percent less returned light, from that with 30 percent less
    servo = O.load(os.path.join(os.path.dirname(HERE), "38_changing_light", "results"), "servo.json")
    split = servo["knobs"]["split"]
    far = [n / servo["exact"]["D2 clock 2"] for x, n in zip(split["offset"], split["n"]["D2 clock 2"]) if abs(x) == 20]
    v["refute"] = "%.1f to %.1f" % (min(far), max(far))
    return v


def page_content():
    values = page_values(load())
    contents = lambda page: pages.contents_block(os.path.join(HERE, page))
    return pages.restrict(HERE, {"README.md": (dict(nav=pages.nav_block(HERE, "README.md")), values), "APPENDIX.md": (dict(nav=pages.nav_block(HERE, "APPENDIX.md"), contents=contents("APPENDIX.md")), values),
                                 "VALIDATION.md": (dict(nav=pages.nav_block(HERE, "VALIDATION.md"), contents=contents("VALIDATION.md")), values)})


FIGURES = {"velocities": (velocities_figure, ("mapping", "pulse")), "errors": (errors_figure, ("reading", "known")), "estimators": (estimators_figure, ("estimators",)), "limits": (limits_figure, ("limits",)), "order": (order_figure, ("order",)), "tone": (tone_figure, ("tone",))}


if __name__ == "__main__":
    d = load()
    for name, (make, needs) in FIGURES.items():
        if (not sys.argv[1:] or name in sys.argv[1:]) and all(k in d for k in needs):
            make(d)
    if not sys.argv[1:]:
        pages.sync_all(HERE, page_content())
