"""The figures of chapter 34 and the generated parts of its pages, all from the files in results/ that run.py writes:

    python plots.py

Fig. 34.1 (images/fig1_scheme.png): the light of two cooling channels, the clock pair and the stretched pair with one control and two probes.
Fig. 34.2 (images/fig2_channels.png): <n> of the moving clouds with one, two and three channels.
Fig. 34.3 (images/fig3_across.png): the rate of cooling against the distance from the axis for each channel alone and for both.
Fig. 34.4 (images/fig4_conditions.png): one and two channels against an error of the field, and in impure light and a field that scatters.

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
import config                                                      # noqa: E402
from core import constants as C, curves, figures, free as F, motion as MO, narrow, optimize as O, overview, pages, structure, style, trap              # noqa: E402

CHAPTER, ROOT = 34, os.path.dirname(HERE)
IMAGES, RESULTS = os.path.join(HERE, "images"), os.path.join(HERE, "results")
two = pages.plain
FILES = ("searches", "clouds", "conditions", "across", "paths", "shifting", "followed", "toned", "asked", "strength", "place", "wide", "still", "again", "field", "occupied", "one_laser", "on_axis", "closer")
INK = {"D1": style.INK, "D2": style.COLOR["D2 line"]}
# the cases in the order of the figures: (name in the results, what it holds, number of channels, marker)
SHOWN = (("F'2 one", "clock pair", 1), ("stretched one", "stretched pair", 1), ("F'2 second", "clock pair and stretched pair, |1,−1⟩", 2), ("stretched second", "stretched pair and clock pair, |1,+1⟩", 2),
         ("F'2 upper", "clock pair and |2,−1⟩, two controls", 2), ("F'1 one", "clock pair through F′ = 1", 1), ("F'1 upper", "the same and |2,−1⟩", 2), ("F'1 lower", "the same and |1,+1⟩", 2),
         ("F'1 upper+lower", "the same with both", 3))
MARK = {1: "o", 2: "s", 3: "^"}


def load(*names):
    d = {n: O.load(RESULTS, n + ".json") for n in names if os.path.exists(os.path.join(RESULTS, n + ".json"))}
    if "shifting" in d:                                            # one value for one case: the clouds of chapter 14 without the further tone, and for the stretched pair of the D1 line with it those of chapter 33. On the D2 line the tone ends off
        common, toned = overview.alike(os.path.dirname(ROOT)), overview.toned_rows(os.path.dirname(ROOT))
        for case, name in (("D1 F'2 one", "D1 clock, AOMs"), ("D1 stretched one", "D1 stretched, AOMs"), ("D2 F'2 one", "D2 clock, AOMs"), ("D2 stretched one", "D2 stretched, AOMs")):
            bare = common.get(name, {}).get(None)
            for key, r in (("alone, no further tone", bare), ("alone, shifting tone", toned.get(name, {}).get((None, 0.0)) if case.startswith("D1") else bare)):
                if case in d["shifting"]["87"] and r:
                    d["shifting"]["87"][case][key]["cloud"].update(n_window=r["n_window"], sem_window=r["sem_window"])
    return d


def path(*names):
    return [os.path.join(RESULTS, n + ".json") for n in names]


def scheme_figure(d):
    """the light of the two channels of the D1 line, whose dark state holds three ground sublevels"""
    style.setup()
    fig = style.plt.figure(figsize=(style.WIDTH_CM["one"] * style.CM, 12.6 * style.CM))
    ax = fig.add_axes([0.03, 0.09, 0.66, 0.68])
    figures.free_scheme(ax, F.FreeProblem(F.clock(2, second=True), "D1"), d["searches"]["87"]["D1 F'2 second"]["x"])
    names = (("control", "control, +z", "-"), ("probe", "probe, −z", style.DASHED), ("second probe", "second probe, −z", style.DASHED), ("dark-state pump", "pump on F = 1, +z", "-"), ("F = 2 repumper", "repumper on F = 2, −z", style.DASHED))
    fig.legend([style.plt.Line2D([], [], color=style.COLOR[n], ls=ls, lw=1.2) for n, _, ls in names], [t for _, t, _ in names], loc="upper center", ncol=2, frameon=False, fontsize=style.TEXT_MIN_PT, handlelength=2.2)
    figures.save(fig, IMAGES, "fig1_scheme", path("searches"))


def channels_figure(d):
    """<n> of the clouds and of the estimate for every case of 87Rb on both lines"""
    q = d["clouds"]["87"]
    lines = [(line, case, said, k) for line in ("D1", "D2") for case, said, k in SHOWN if "%s %s" % (line, case) in q]
    fig, ax = style.figure("two", 1.6 + 0.62 * len(lines))
    fig.subplots_adjust(left=0.40, right=0.985, bottom=1.2 / (1.6 + 0.62 * len(lines)), top=1 - 0.75 / (1.6 + 0.62 * len(lines)))
    for i, (line, case, said, k) in enumerate(lines):
        r = q["%s %s" % (line, case)]
        if i % 2 == 0:
            ax.axhspan(i - 0.5, i + 0.5, color=style.LIGHT, alpha=0.25, lw=0, zorder=0)
        ax.text(-0.015, i, "%s, %s" % (line, said), transform=ax.get_yaxis_transform(), ha="right", va="center", fontsize=style.TICK_PT)
        ax.plot([r["estimate"]], [i], ls="none", marker="|", ms=8, mew=1.3, color=style.MUTED, zorder=2)
        ax.errorbar([r["n_window"]], [i], xerr=[r["sem_window"]], color=INK[line], marker=MARK[k], mfc=INK[line] if k > 1 else "white", ms=5, ls="none", elinewidth=0.9, zorder=3)
    ax.set(xscale="log", xlim=(0.003, 0.05), ylim=(len(lines) - 0.5, -0.5), yticks=[], xlabel="⟨n⟩ from 7 to 10 ms")
    ax.set_xticks((0.003, 0.005, 0.01, 0.02, 0.05), ["0.003", "0.005", "0.01", "0.02", "0.05"])
    ax.xaxis.set_minor_formatter(style.plt.NullFormatter())
    ax.spines["left"].set_visible(False)
    point = lambda **kw: style.plt.Line2D([], [], ls="none", color=style.INK, **kw)
    fig.legend([point(marker="o", mfc="white", ms=5), point(marker="s", ms=5), point(marker="^", ms=5), style.plt.Line2D([], [], ls="none", marker="|", ms=8, mew=1.3, color=style.MUTED)],
               ["one channel", "two channels", "three channels", "estimate"], loc="upper center", ncol=4, frameon=False, fontsize=style.TICK_PT, bbox_to_anchor=(0.62, 1.0))
    figures.save(fig, IMAGES, "fig2_channels", path("clouds"))


LOOK = {"F'2 one": dict(color=style.OKABE_ITO["blue"], ls="-", label="clock pair alone"), "stretched one": dict(color=style.OKABE_ITO["vermilion"], ls=style.DASHED, label="stretched pair alone"),
        "F'2 second": dict(color=style.INK, ls=style.DOTTED, label="both channels")}


def across_figure(d):
    """(a) the red sideband and the narrow resonance of the clock pair with its full width against the distance from the axis on both lines, and (b) and (c) the rates of cooling of an atom in the dark state"""
    fig, (rx, *axs) = style.figure("two", 7.2, ncols=3, gridspec_kw=dict(width_ratios=(1.02, 1, 1)))
    fig.subplots_adjust(left=0.068, right=0.99, bottom=0.145, top=0.755, wspace=0.27)
    all_of = d["across"]["87"]
    c = all_of["D2 F'2 one"]
    r = np.array(c["r_um"])
    s, w, _ = curves.fit(r, np.array(c["visited"]) / max(c["visited"]), 0.12, "maximum")
    w = np.maximum(w, 0.0) / max(w)
    rx.fill_between(s, 0, 75 * w, color=style.LIGHT, alpha=0.45, lw=0, zorder=0)
    level = np.array([1e3 * np.diff(MO.Lattice(config.TRAP_POWER_W * float(trap.profile(q))).energies(2))[0] / (2 * np.pi) for q in r])          # from n = 1 to n = 0 (kHz)
    rx.plot(*curves.through(r, level), color=style.INK, lw=2.2, label="red sideband")
    for line, color, ls in (("D2", style.OKABE_ITO["vermilion"], "-"), ("D1", style.OKABE_ITO["blue"], style.DASHED)):
        at, half = np.array(all_of["%s F'2 one" % line]["resonance_kHz"]), np.array(all_of["%s F'2 one" % line]["width_kHz"]) / 2
        (s, low), (_, high) = curves.through(r, level + at - half), curves.through(r, level + at + half)
        rx.fill_between(s, low, high, color=color, alpha=0.22, lw=0, zorder=1)
        rx.plot(*curves.through(r, level + at), color=color, ls=ls, lw=1.5, label="narrow resonance, %s line" % line)
    rx.set(xlim=(0, 18), ylim=(0, 405), xticks=range(0, 19, 6), yticks=(0, 100, 200, 300), xlabel="distance from the axis (µm)", ylabel="two-photon detuning (kHz)")
    rx.legend(loc="lower center", bbox_to_anchor=(0.45, 1.04), frameon=False, fontsize=style.TEXT_MIN_PT, labelspacing=0.3)
    for ax, line, letter in zip(axs, ("D1", "D2"), "bc"):
        for case, look in LOOK.items():
            c = all_of.get("%s %s" % (line, case))
            if c:
                ax.plot(c["r_um"], c["cooling"], lw=style.DATA_PT + 0.3, **look)
        ax.fill_between(s, 0.05, 0.05 * (60 / 0.05) ** (0.32 * w), color=style.LIGHT, alpha=0.45, lw=0, zorder=0, label="time of the atoms (arbitrary scale)")
        ax.set(yscale="log", ylim=(0.05, 90), xlim=(0, 18), xticks=range(0, 19, 6), xlabel="distance from the axis (µm)")
        ax.text(0.97, 0.95, "%s line" % line, transform=ax.transAxes, ha="right", va="top", fontsize=style.TICK_PT)
        style.panel(ax, letter, x=0.0, y=1.03)
    style.panel(rx, "a", x=0.0, y=1.03)
    axs[0].set_ylabel("cooling rate for n = 1 (ms⁻¹)")
    axs[1].tick_params(labelleft=False)
    box = axs[1].get_position()
    axs[1].set_position([box.x0 - 0.045, box.y0, box.width + 0.045, box.height])
    fig.legend(*axs[1].get_legend_handles_labels(), loc="upper right", bbox_to_anchor=(0.995, 1.0), ncol=2, frameon=False, fontsize=style.TEXT_MIN_PT, labelspacing=0.3, columnspacing=1.2)
    figures.save(fig, IMAGES, "fig3_across", path("across"))


def conditions_figure(d):
    """(a) the estimate against a steady error of the field at fixed settings, and (b) the clouds in impure light and in a field that scatters, each with settings of its own"""
    fig, (ax, bx) = style.figure("two", 7.0, ncols=2, sharey=True)
    fig.subplots_adjust(left=0.08, right=0.985, bottom=0.16, top=0.80, wspace=0.07)
    looks = {**LOOK, "F'2 second": dict(LOOK["F'2 second"], label="both channels, cooled in |1,−1⟩"), "stretched second": dict(color=style.OKABE_ITO["reddish_purple"], ls="-.", label="both channels, cooled in |1,+1⟩")}
    line = "D1" if "D1 F'2 second" in d["field"]["87"] else "D2"
    for case, look in looks.items():
        q = d["field"]["87"]["%s %s" % (line, case)]
        ax.plot(q["errors_mG"], np.minimum(q["n"], 1.0), lw=style.DATA_PT + 0.3, **look)
        rows = d["conditions"]["87"]["%s %s" % (line, case)]
        base = d["clouds"]["87"]["%s %s" % (line, case)]
        find = lambda dB, mG: next((r for r in rows if (r["extinction_dB"], r["scatter_mG"]) == (dB, mG)), base if case == "F'2 one" and mG else None)
        pts = [(0, base)] + [(i, find(*k)) for i, k in ((1, (None, 10.0)), (2, (None, 20.0)), (3.4, (20.0, 0.0)))]
        pts = [(i, r) for i, r in pts if r]
        first = [(i, r) for i, r in pts if i < 3]
        bx.errorbar([i for i, _ in first], [r["n_window"] for _, r in first], [r["sem_window"] for _, r in first], color=look["color"], ls=look["ls"], marker="o", ms=4.4, lw=style.DATA_PT, elinewidth=0.9)
        last = [(i, r) for i, r in pts if i > 3]
        bx.errorbar([i for i, _ in last], [r["n_window"] for _, r in last], [r["sem_window"] for _, r in last], color=look["color"], ls="none", marker="o", ms=4.4, elinewidth=0.9)
    ax.set(yscale="log", ylim=(0.003, 1.0), xlim=(-100, 100), xlabel="error of the field (mG)", ylabel="⟨n⟩ from 7 to 10 ms")
    bx.set(xlim=(-0.4, 3.9), xlabel="condition of the settings")
    bx.set_xticks((0, 1, 2, 3.4), ["steady,\npure", "10 mG\nrms", "20 mG\nrms", "20 dB"])
    fig.legend(*ax.get_legend_handles_labels(), loc="upper center", ncol=2, frameon=False, fontsize=style.TICK_PT)
    for a, letter in ((ax, "a"), (bx, "b")):
        style.panel(a, letter, x=0.0, y=1.03)
    figures.save(fig, IMAGES, "fig4_conditions", path("field", "conditions", "clouds"))


# the numbers of the pages -------------------------------------------------------------------------------------------------------------------------
KEY = {"F'2 one": "clock", "stretched one": "stretched", "F'2 second": "both", "stretched second": "mirror", "F'2 upper": "controls", "F'1 one": "one1", "F'1 upper": "upper1", "F'1 lower": "lower1", "F'1 upper+lower": "three1"}


EDGE = O.load(RESULTS, "asked.json")["87"]["edge"] if os.path.exists(os.path.join(RESULTS, "asked.json")) else None          # p_e in the lattice of the study


def rule(q, p=None):
    """S of Eq. (34.2) in units of the axial frequency for the terms q, with p_e of the lattice of the study or of another one"""
    return narrow.asked(q, EDGE["p"] if p is None else p)


def shift(q):
    """S in units of the axial frequency as it counts at the edge of the cloud (Appendix 34B)"""
    return narrow.counted(q)


def on_axis(q):
    """S on the axis in the same units"""
    return (q["others_kHz"] + q.get("lattice_kHz", 0.0)) / q["axial_kHz"]


def page_values(d):
    v = {}
    for case, r in d.get("clouds", {}).get("87", {}).items():
        line, name = case.split(" ", 1)
        k = "%s_%s" % (KEY[name], line.lower())
        v.update({"n_" + k: two(r["n_window"]), "pm_" + k: pages.pm(r["n_window"], r["sem_window"]), "estimate_" + k: two(r["estimate"]), "lost_" + k: "%.0f" % (100 * r["lost_10ms"]), "photons_" + k: "%.0f" % r["photons"], "home_" + k: "%.0f" % (100 * r["home"])})
    for case, rows in d.get("conditions", {}).get("87", {}).items():
        line, name = case.split(" ", 1)
        for r in rows:
            v["n_%s_%s_%s" % (KEY[name], line.lower(), "20dB" if r["extinction_dB"] else "mG%g" % r["scatter_mG"])] = two(r["n_window"])
    if "searches" in d and "D2 F'2 second" in d["searches"]["87"]:
        v["off_both_d2"] = "%.0f" % (100 * 10 ** min(d["searches"]["87"]["D2 F'2 second"]["x"][i] for i in (1, 9)))          # the weaker of the two probes over the control
    a = d.get("across", {}).get("87", {})
    if "D1 F'2 second" in a:                                          # the distances (um) at which the channels of the D1 line cool fastest, and the rates there and between them (1/ms)
        one, both = ((np.array(a[c]["r_um"]), np.array(a[c]["cooling"])) for c in ("D1 F'2 one", "D1 F'2 second"))
        i, near = int(np.argmax(one[1])), both[0] < one[0][np.argmax(one[1])]
        j, k = int(np.argmax(np.where(near, both[1], 0.0))), int(np.argmax(np.where(near, 0.0, both[1])))
        v.update(r_one="%.1f" % one[0][i], axis_less="%.0f" % (one[1][i] / one[1][0]), r_near="%.1f" % both[0][j], r_far="%.1f" % both[0][k], rate_one="%.0f" % one[1][i], rate_near="%.0f" % both[1][j], rate_far="%.0f" % both[1][k],
                 between="%.1f" % both[1][j:k].min())
    if "D2 F'2 one" in a:
        one = a["D2 F'2 one"]
        v["r_d2"] = "%.0f" % np.array(one["r_um"])[np.array(one["cooling"]) > 0.25 * max(one["cooling"])].max()
    if "shifting" in d:                                                # tone_ with and bare_ without the shifting tone: <n> of the clouds, and of the estimate at 20 dB and with 14 partners, and the mean rates (1/ms)
        for case, q in d["shifting"]["87"].items():
            key = "%s_%s" % (case.split()[0].lower(), "clock" if "F'2" in case else "stretched")
            for word, name in (("bare", "no further tone"), ("tone", "shifting tone")):
                v.update({"%s_%s" % (word, key): two(q["alone, " + name]["cloud"]["n_window"]), "%s_%s_20" % (word, key): two(q["impure, " + name]["n"]), "%s_%s_dense" % (word, key): two(q["dense, " + name]["n"]),
                          "%s_%s_cooling" % (word, key): "%.1f" % q["alone, " + name]["rates"]["mean_cooling"], "%s_%s_heating" % (word, key): two(q["alone, " + name]["rates"]["mean_heating"])})
    if "toned" in d:                                                   # the clock pair with the tone under the conditions of the study: its purity, a field that scatters by 100 mG, the start and the partners in a site
        for r in d["toned"]["87"]["rows"]:
            key = "few" if r["partners"] and r["partners"] < 5 else "many" if r["partners"] else "100mG" if r["scatter_mG"] else r["start"] if r["start"] != "default" else "pure" if r["extinction_dB"] is None else "%g" % r["extinction_dB"]
            v["toned_" + key] = two(r["n_window"])
    if "followed" in d:
        q = d["followed"]["87"]["D1 F'2 one"]["shifting tone"]
        v.update(tone_GHz="%.1f" % abs(1e-3 * q["detuning_MHz"]), tone_control="%.0f" % abs(q["control_kHz"]), tone_probe="%.0f" % abs(q["probe_kHz"]), tone_uW=two(q["power_uW"]), tone_more="%.0f" % (q["power_uW"] / q["control_uW"]),
                 tone_B="%.0f" % abs(q["field_G"]))
        D, gamma = abs(q["detuning_MHz"]), 2e6 * np.pi * C.D1["gamma_MHz"]          # the photons of the tone that an atom scatters in 10 ms in each sublevel of the pair: the light shift over the detuning, times Gamma
        v.update(tone_ratio="%.1f" % ((D + C.GROUND_HFS_MHZ) / D), tone_more_S="%.0f" % abs(q["control_kHz"] - q["probe_kHz"]), tone_photons=two(1e-2 * gamma * 1e-3 * abs(q["probe_kHz"]) / (D + C.GROUND_HFS_MHZ)),
                 tone_rate=two(1e-3 * gamma * 1e-3 * abs(q["control_kHz"]) / D), tone_over="%.0f" % np.sqrt(D / (4e-3 * abs(q["control_kHz"]))), tone_excited=two(100 * 1e-3 * abs(q["control_kHz"]) / D))
        v.update(tone_slope="%.0f" % abs(q["slope_Hz_mG"]), tone_aom="%.1f" % (1e-3 * q["aom_MHz"]), tone_beat="%.1f" % (1e-3 * np.floor(q["beat_MHz"] / 100) * 100))
        for key, g in (("tone", q["terms"]), ("dense", d["followed"]["87"]["D1 F'2 one"]["dense"]["terms"])):
            v.update({key + "_S": "%.2f" % (g["others_kHz"] / g["axial_kHz"]), key + "_rule": "%.2f" % rule(g)})
        v.update(edge_um="%.0f" % EDGE["r_um"], edge_p="%.2f" % EDGE["p"], edge_share="%.0f" % (100 * EDGE["share"]))
        at, e = d["followed"]["87"]["factors"].index, q["errors"]
        v.update(tone_less=two(e["shifting tone"][at(0.95)]), tone_excess=two(e["shifting tone"][at(1.05)]))      # the estimate with an error of 2 percent in one power, and of 5 percent in all of them
        v.update(tone_est=two(e["control"][at(1.0)]), tone_one_2=two(max(e[k][at(f)] for k in ("control", "shifting tone") for f in (0.98, 1.02))), tone_all_5=two(max(e["every tone"][at(f)] for f in (0.95, 1.05))))
    if "place" in d:                                                   # the detunings of the tone between which the estimate lies within a tenth of its lowest value
        D, n = np.array(sorted((-r["detuning_MHz"], r["n"]) for r in d["place"]["87"]["rows"])).T
        x, y = curves.through(D, n, True, True)
        near = x[y < 1.1 * y.min()]
        v.update(place_lo="%.1f" % (1e-3 * near.min()), place_hi="%.1f" % (1e-3 * near.max()))
    if "asked" in d:                                                   # the standard deviation of S from the value of Eq. (34.2) over the lights of the D2 line, their number, and the range of S on the D1 line
        gap = [shift(r["terms"]) - rule(r["terms"]) for r in d["asked"]["87"]["rows"] if r["name"].startswith("D2")]
        rms = lambda e: "%.2f" % np.sqrt(np.mean(np.square(e)))
        S1 = [on_axis(r["terms"]) for r in d["asked"]["87"]["rows"] if r["name"].startswith("D1")]
        deep = d["asked"]["87"]["depths"]                              # the same in the other depths of the lattice, with p_e of each
        off = [shift(r["terms"]) - rule(r["terms"], q["edge"]["p"]) for q in deep for r in q["rows"] if r["name"].startswith("D2")]
        v.update(deep_count="%d" % len(off), deep_rms=rms(off), deep_lo="%.2f" % (1e-3 * deep[0]["depth_uK"]), deep_hi="%.1f" % (1e-3 * deep[-1]["depth_uK"]), deep_um_lo="%.0f" % deep[-1]["edge"]["r_um"], deep_um_hi="%.0f" % deep[0]["edge"]["r_um"])
        for key, name in (("near", "D2 clock, EOM"), ("high", "D2 clock, EOM, 25 G")):          # S of the clock pair with one EOM in its two fields
            S2, S3 = ([f(r["terms"]) for r in d["asked"]["87"]["rows"] if r["name"] == name] for f in (on_axis, rule))
            if S2:
                v.update({"asked_%s_lo" % key: "%.2f" % min(S2), "asked_%s_hi" % key: "%.2f" % max(S2), "asked_%s_eq_lo" % key: "%.2f" % min(S3), "asked_%s_eq_hi" % key: "%.2f" % max(S3)})
        near = [r for r in d["asked"]["87"].get("shares", []) if 0.79 < r["share"] < 0.91]
        if near:
            v.update(share_most="%.2f" % (np.ceil(100 * max(r["rms"] for r in near)) / 100), share_best="%.0f" % (100 * min(near, key=lambda r: r["rms"])["share"]))
        far = [(shift(r["terms"]) - rule(r["terms"])) * r["terms"]["axial_kHz"] * (1 - EDGE["p"]) for r in d["asked"]["87"]["rows"] if r["name"].startswith("D2")]
        v.update(asked_kHz="%.0f" % np.sqrt(np.mean(np.square(far))))  # the standard deviation of the resonance from the sideband at the edge of the cloud
        v.update(asked_spread="%.2f" % np.std([shift(r["terms"]) for r in d["asked"]["87"]["rows"] if r["name"].startswith("D2")]))
        v.update(less_87="%.2f" % max(on_axis(r["terms"]) - shift(r["terms"]) for r in d["asked"]["87"]["rows"] if r["name"].startswith("D2")))
        v.update(asked_all="%d" % len(d["asked"]["87"]["rows"]), asked_rms=rms(gap), asked_count="%d" % len(gap), asked_d1_lo=("%.2f" % min(S1)).replace("-", "−"), asked_d1_hi=("%.2f" % max(S1)).replace("-", "−"))
    if "on_axis" in d:                                                 # an atom at rest on the axis (rest_) and the moving clouds (rested_) in the light that is best for this atom
        for r in d["on_axis"]["rows"]:
            key = r["name"].lower().replace(",", "").replace(" ", "_")
            low = lambda n: "%.2g" % n if n < 0.0095 else two(n)
            v.update({"rest_" + key: low(r["rest"]), "rest_est_" + key: low(r["estimate"]), "rest_own_" + key: low(r["rest_in_the_light_of_the_cloud"]), "rested_" + key: two(r["n_window"])})
        others = [r["n_window"] for r in d["on_axis"]["rows"] if r["name"] != "D1 clock, AOMs"]
        v.update(rested_least=two(min(others)), rested_most=two(max(others)), rested_count=("no", "one", "two", "three", "four")[len(others)])
    if "wide" in d:                                                    # the clouds of the clock pair in light much wider than the lattice and in guided light, the detunings of the lowest estimate, the light shift of the line by the lattice and the detuning of Eq. (A34.5)
        for c in d["wide"]["87"]["clouds"]:
            key, q = "wide_%s_%s" % (c["line"].lower(), c["light"]), c["terms"]
            v.update({key: two(c["n_window"]), key + "_MHz": "%.0f" % c["MHz"]})
            if c["light"] == "uniform":
                v[key + "_gap"] = "%.0f" % np.ceil(np.abs(np.subtract(q["closed_kHz"], q["whole_kHz"])).max())
                e = np.sqrt(EDGE["p"])
                v.update({key + "_line": "%.0f" % q["moved_MHz"], key + "_rule": "%.0f" % (q["moved_MHz"] * (1 + e) * (e + q["delta_eff_kHz"] / q["axial_kHz"])), key + "_ratio": "%.1f" % (c["MHz"] / q["moved_MHz"])})
    if "still" in d:                                                   # the lowest estimate in wide light while the lattice leaves the line unshifted, beside those with its shift in wide and in guided light
        low = lambda light: min(r["n"] for r in d["wide"]["87"]["rows"] if (r["line"], r["light"]) == ("D1", light))
        v.update(still_n=two(min(r["n"] for r in d["still"]["87"]["rows"])), wide_low=two(low("uniform")), guided_low=two(low("guided")))
    if "closer" in d:                                                  # 85Rb: S_e less the shift of Eq. (34.2) in linear lattice light and at the lowest estimate, this circular part, and the estimates and clouds of both
        rows = sorted(d["closer"]["rows"], key=lambda r: r["circular"])
        line, best = next(r for r in rows if r["circular"] == 0), min(rows, key=lambda r: r["n"])
        x, y = curves.through(np.array([r["circular"] for r in rows]), np.array([r["n"] for r in rows]))
        over = np.array(sorted((r["counted"] - r["asked"], r["n"]) for r in rows)).T
        meet = np.interp(0.0, *curves.through(*over))              # the estimate where Eq. (34.2) is fulfilled
        v.update(closer_more="%.0f" % (100 * (meet / y.min() - 1)), closer_linear="%.0f" % (100 * (line["n"] / y.min() - 1)))
        v.update(closer_over="%.2f" % (line["counted"] - line["asked"]), closer_part="%.1f" % x[np.argmin(y)], closer_left=("%.2f" % (best["counted"] - best["asked"])).replace("-", "−"), closer_line=two(line["n"]), closer_low=two(best["n"]),
                 less_85="%.2f" % (line["S"] - line["counted"]), closer_meet="%.1f" % np.interp(0.0, *zip(*sorted((r["counted"] - r["asked"], r["circular"]) for r in rows))))
        v.update({key: two(r["n_window"]) for key, r in (("closer_cloud_line", line), ("closer_cloud_low", best)) if "n_window" in r})
    if "strength" in d:                                                # the lowest estimate and the shift there, the range of S within a tenth of it, and where the tone gives the shift of Eq. (34.2)
        rows = sorted(d["strength"]["87"]["rows"], key=lambda r: r["terms"]["others_kHz"])
        s, n, asked = (np.array(a) for a in zip(*[(shift(r["terms"]), r["n"], rule(r["terms"])) for r in rows]))
        u, w = curves.through(s, n)
        flat = u[w < 1.1 * w.min()]
        v.update(strong_lo="%.1f" % flat.min(), strong_hi="%.1f" % flat.max(), strong_meet="%.1f" % np.interp(0.0, s - asked, s))
    if "again" in d:                                                   # the largest difference (percent) of the two programs for a held atom after 10 ms, and <n> on the axis and at the outermost distance
        q = d["again"]["87"]["rows"]
        v["again_gap"] = "%.0f" % np.ceil(100 * max(abs(r["second"][-1] / r["core"][-1] - 1) for rows in q.values() for r in rows))
        for key, word in (("no further tone", "bare"), ("shifting tone", "tone")):
            n = [r["core"][-1] for r in q[key]]
            v.update({"again_axis_" + word: two(n[0]), "again_edge_" + word: two(n[-1]), "again_most_" + word: two(max(n)), "again_least_" + word: two(min(n))})
        v["again_r"] = "%.0f" % q["no further tone"][-1]["r_um"]
    if "paths" in d:                                                   # the light shifts of |2,+1> through F' = 3 by both tones on F = 2
        q = d["paths"]["87"]
        f = q["followed"]
        for line, g in f.items():
            v.update({"own_" + line.lower(): "%.0f" % g["own_kHz"], "others_" + line.lower(): ("%.0f" % g["others_kHz"]).replace("-", "−"), "moved_" + line.lower(): "%.2f" % (g["moved_MHz"] / g["Delta_MHz"])})
        v.update({"rule_" + line.lower(): "%.2f" % rule(g) for line, g in f.items()})
        if all("carrier" in g for g in f.values()):                    # the largest excitation on the carrier over that on the red sideband (percent) on both lines
            v["carrier_most"] = "%.1g" % (100 * max(max(g["carrier"]) for g in f.values()))
        v.update({"S_" + line.lower(): ("%.2f" % (f[line]["others_kHz"] / f[line]["axial_kHz"])).replace("-", "−") for line in f}, **{"rule_gap_" + line.lower(): "%.0f" % max(1, abs(np.subtract(g["closed_kHz"], g["whole_kHz"])).max()) for line, g in f.items()})
        v.update({"f3_" + k: "%.0f" % abs(q["shifts_kHz"][n + ", F' = 3"]) for k, n in (("control", "control"), ("repumper", "F = 2 repumper"))})
    for line in ("D1", "D2"):                                          # the narrow resonance above the red sideband on the axis and at 14 um, its largest distance from it within 14 um, and both in its full width
        q = a.get("%s F'2 one" % line, {})
        if "resonance_kHz" in q:
            r, k, w = np.array(q["r_um"]), np.array(q["resonance_kHz"]), np.array(q["width_kHz"])
            v.update({"res_axis_" + line.lower(): "%.0f" % k[0], "res_edge_" + line.lower(): "%.0f" % abs(np.interp(14.0, r, k)), "res_most_" + line.lower(): "%.0f" % np.abs(k[r <= 14.0]).max(),
                      "width_axis_" + line.lower(): "%.0f" % w[0], "width_edge_" + line.lower(): "%.0f" % np.interp(14.0, r, w), "widths_axis_" + line.lower(): two(k[0] / w[0]), "widths_edge_" + line.lower(): "%.0f" % abs(np.interp(14.0, r, k) / np.interp(14.0, r, w)),
                      "widths_most_" + line.lower(): "%.2f" % np.abs(k / w)[r <= 14.0].max()})
    for name, q in d.get("one_laser", {}).get("87", {}).items():      # the same in the light of one laser
        r, k, w, key = np.array(q["r_um"]), np.subtract(q["resonance_kHz"], q["sideband_kHz"]), np.array(q["width_kHz"]), "laser_" + name[:2].lower()
        v.update({key + "_S": ("%.2f" % (q["terms"]["others_kHz"] / q["terms"]["axial_kHz"])).replace("-", "−"), key + "_most": "%.0f" % np.abs(k[r <= 14.0]).max(), key + "_width": "%.0f" % w[0], key + "_width_edge": "%.0f" % w[r <= 14.0][-1]})
        j = np.nonzero(np.diff(np.sign(k[r < 14.0])))[0]
        v[key + "_meets"] = "%.0f" % (r[j[0]] - k[j[0]] * (r[j[0] + 1] - r[j[0]]) / (k[j[0] + 1] - k[j[0]]))
    v.update({"n_both_%g" % r["partners"]: two(r["n_window"]) for r in d.get("occupied", dict(rows=[]))["rows"]})          # the two probes with several atoms in a site
    f = d.get("field", {}).get("87", {})
    for case, key in (("D1 F'2 second", "both"), ("D1 F'2 one", "clock"), ("D1 stretched one", "stretched"), ("D1 stretched second", "swapped")):
        if case in f:
            n = dict(zip(f[case]["errors_mG"], f[case]["n"]))
            v.update({"field_%s_%d" % (key, e): two(max(n[e], n[-e])) for e in (0, 10, 20, 100)})
    ratio = [r["n_window"] / r["estimate"] for r in d.get("clouds", {}).get("87", {}).values()]
    if ratio:
        v.update(ratio_low="%.1f" % min(ratio), ratio_high="%.1f" % max(ratio))
    for line in ("d1", "d2"):
        if "n_both_" + line in v and "n_clock_" + line in v:
            c = d["clouds"]["87"]
            L = line.upper()
            v["gain_both_" + line] = "%.1f" % (c[L + " F'2 one"]["n_window"] / c[L + " F'2 second"]["n_window"])
    return v


PAIRS = (("D1 F'2 one", "clock pair, D1"), ("D2 F'2 one", "clock pair, D2"), ("D1 stretched one", "stretched pair, D1"), ("D2 stretched one", "stretched pair, D2"))
BARE, TONED = dict(color=style.OKABE_ITO["blue"], marker="o"), dict(color=style.OKABE_ITO["vermilion"], marker="D")


def shifting_figure(d):
    """(a) the narrow resonance of the clock pair of the D1 line without and with the shifting tone beside the red sideband, (b) its cooling rate, and (c) <n> of every pair without and with the tone"""
    q, f = d["shifting"]["87"], d["followed"]["87"]
    fig, (ax, bx, cx) = style.figure("two", 7.0, ncols=3, gridspec_kw=dict(width_ratios=(1, 1, 1.05)))
    fig.subplots_adjust(left=0.068, right=0.985, bottom=0.15, top=0.80, wspace=0.30)
    r, red, case = np.array(f["r_um"]), np.array(f["sideband_kHz"]), "D1 F'2 one"
    ax.plot(r, red, color=style.INK, lw=2.2, label="red sideband")
    for key, look, ls in (("no further tone", BARE, style.DASHED), ("shifting tone", TONED, "-")):
        ax.plot(*curves.through(r, red + np.array(f[case][key]["resonance_kHz"])), color=look["color"], ls=ls, lw=1.5)
        e = q[case]["alone, " + key]["rates"]
        bx.plot(*curves.through(e["r_um"], e["cooling"], ylog=True), color=look["color"], ls=ls, lw=1.5)
    ax.set(xlim=(0, 18), ylim=(0, 430), xticks=range(0, 19, 6), yticks=(0, 100, 200, 300), xlabel="distance from the axis (µm)", ylabel="two-photon detuning (kHz)")
    ax.legend(loc="lower left", frameon=False, fontsize=style.TEXT_MIN_PT)
    bx.set(yscale="log", ylim=(0.05, 90), xlim=(0, 18), xticks=range(0, 19, 6), xlabel="distance from the axis (µm)", ylabel="cooling rate for n = 1 (ms⁻¹)")
    shown = [(case, label) for case, label in PAIRS if case in q]
    for k, (case, label) in enumerate(shown):
        y = len(shown) - 1 - k
        for name, shift, small in (("alone", 0.16, False), ("dense", -0.20, True)):
            both = [q[case]["%s, %s" % (name, key)] for key in ("no further tone", "shifting tone")]
            n = [v["cloud"]["n_window"] if "cloud" in v else v["n"] for v in both]
            cx.plot(n, [y + shift] * 2, color=style.LIGHT, lw=1.2, zorder=1)
            for v, look in zip(n, (BARE, TONED)):
                cx.plot([v], [y + shift], ls="none", ms=5.0, mfc="white" if small else look["color"], mec=look["color"], marker=look["marker"], zorder=3)
        cx.text(1.0, y + 0.42, label, transform=cx.get_yaxis_transform(), ha="right", va="center", fontsize=style.TICK_PT)
    cx.set(xscale="log", xlim=(3e-3, 0.12), ylim=(-0.55, len(shown) - 0.35), yticks=[], xlabel="⟨n⟩")
    cx.set_xticks([0.005, 0.01, 0.02, 0.05, 0.1], ["0.005", "0.01", "0.02", "0.05", "0.1"])
    cx.xaxis.set_minor_formatter(style.plt.NullFormatter())
    cx.spines["left"].set_visible(False)
    line = style.plt.Line2D
    fig.legend([line([], [], color=BARE["color"], ls=style.DASHED, marker="o", ms=4.6, lw=1.4), line([], [], color=TONED["color"], marker="D", ms=4.6, lw=1.4), line([], [], ls="none", marker="o", ms=4.6, mfc=style.MUTED, mec=style.MUTED),
                line([], [], ls="none", marker="o", ms=4.6, mfc="white", mec=style.MUTED)], ["without a further tone", "with the shifting tone", "one atom in a site, clouds", "cloud of 10⁵ atoms, estimate"], loc="upper center", ncol=4, frameon=False,
               fontsize=style.TEXT_MIN_PT, columnspacing=1.3)
    for a, letter in ((ax, "a"), (bx, "b"), (cx, "c")):
        style.panel(a, letter, x=0.0, y=1.03)
    figures.save(fig, IMAGES, "fig5_shifting", path("shifting", "followed"))


def settings_block(d):
    """the settings of the clouds with a second probe"""
    minus, names = lambda s: s.replace("-", "−"), ("F'2 second", "stretched second")
    shown = [(line, n) for line in ("D1", "D2") for n in names if "%s %s" % (line, n) in d["searches"]["87"]]
    x = {k: d["searches"]["87"]["%s %s" % k]["x"] for k in shown}
    row = lambda name, f: "| %s | %s |" % (name, " | ".join(minus(f(x[k])) for k in shown))
    return "\n".join(["| Setting | %s |" % " | ".join("%s, cooled in %s" % (l, "|1,−1⟩".replace("|", "\\|") if n.startswith("F") else "|1,+1⟩".replace("|", "\\|")) for l, n in shown), "|---" * (1 + len(shown)) + "|",
                      row("magnetic field B", lambda q: "%.1f G" % q[4]), row("detuning of the pair Δ/2π", lambda q: "%.0f MHz" % 10 ** q[0]), row("probe ratio Ω_p/Ω_c", lambda q: "%.3f" % 10 ** q[1]),
                      row("offset of the narrow resonance ε/2π", lambda q: "%+.0f kHz" % q[2]), row("two-photon detuning δ_eff/2π", lambda q: "%+.0f kHz" % q[3]), row("detuning of the pump", lambda q: "%+.0f MHz" % q[5]),
                      row("its reduced Rabi frequency", lambda q: "%.1f MHz" % 10 ** q[6]), row("detuning of the repumper", lambda q: "%+.0f MHz" % q[7]), row("its reduced Rabi frequency ", lambda q: "%.1f MHz" % 10 ** q[8]),
                      row("ratio of the second probe", lambda q: "%.3f" % 10 ** q[9]), row("two-photon detuning of the second pair", lambda q: "%+.0f kHz" % q[10])])


OTHER = style.OKABE_ITO["reddish_purple"]                          # 85Rb


def met(ax, S, n, asked):
    """a star on the smooth curve n(S) where S is the one given by Eq. (34.2)"""
    u, w = curves.through(S, n)
    at = float(np.interp(0.0, S - asked, S))
    ax.plot([at], [np.interp(at, u, w)], ls="none", marker="*", ms=9, mfc="white", color=style.INK, mew=0.9, zorder=6)


def strength_figure(d):
    """the estimate of the clock pair of the D1 line (a) against the shift S that the tone gives it, with every other setting searched at each point, and (b) against an error of the power of one tone or of all of them, with every setting held"""
    rows, q = d["strength"]["87"]["rows"], d["followed"]["87"]
    fig, (sx, ax, bx) = style.figure("two", 7.2, ncols=3)
    fig.subplots_adjust(left=0.07, right=0.988, bottom=0.145, top=0.79, wspace=0.31)
    sx.plot([-0.27, 1.05], [-0.27, 1.05], color=style.LIGHT, lw=1.2, zorder=0)
    share = shift
    for r, p, small in [(r, None, False) for r in d["asked"]["87"]["rows"]] + [(r, q["edge"]["p"], True) for q in d["asked"]["87"]["depths"] for r in q["rows"]]:
        line, pair = r["name"].split(",")[0].split()
        sx.plot([rule(r["terms"], p)], [share(r["terms"])], ls="none", marker="o" if pair == "clock" else "s", ms=2.4 if small else 4.4, color=INK[line], mfc=INK[line] if line == "D2" else "white", mew=0.6 if small else 1.0, alpha=0.6 if small else 1.0, zorder=2 if small else 3)
    for key in ("shifting tone", "dense"):
        g = q["D1 F'2 one"][key]["terms"]
        sx.plot([rule(g)], [share(g)], ls="none", marker=TONED["marker"], ms=5.6, color=TONED["color"], zorder=4)
    closer = d["closer"]["rows"] if "closer" in d else []          # the stretched pair of 85Rb in linear lattice light and with the circular part of the lowest estimate
    for r in [r for r in closer if "n_window" in r]:
        sx.plot([r["asked"]], [r["counted"]], ls="none", marker="v", ms=5.4, color=OTHER, mfc="white" if r["circular"] == 0 else OTHER, mew=1.0, zorder=5)
    sx.set(xlim=(-0.27, 1.32), ylim=(-0.27, 1.05), xticks=(0, 0.5, 1), yticks=(0, 0.5, 1), xlabel="S/ω$_z$ from Eq. (34.2)", ylabel="S$_e$/ω$_z$ of the optimized light")
    line2 = style.plt.Line2D
    fig.legend([line2([], [], ls="none", marker="o", ms=4.4, color=INK["D2"]), line2([], [], ls="none", marker="s", ms=4.4, color=INK["D2"]), line2([], [], ls="none", marker="o", ms=4.4, color=INK["D1"], mfc="white"), line2([], [], ls="none", marker="s", ms=4.4, color=INK["D1"], mfc="white"),
                line2([], [], ls="none", marker=TONED["marker"], ms=5.6, color=TONED["color"]), line2([], [], ls="none", marker="v", ms=5.4, color=OTHER)], ["D2 line, clock pair", "D2 line, stretched pair", "D1 line, clock pair", "D1 line, stretched pair", "D1 line, clock pair with the shifting tone", "⁸⁵Rb, D2 line, stretched pair"], loc="upper left", bbox_to_anchor=(0.055, 1.0), ncol=3, frameon=False,
               fontsize=style.TEXT_MIN_PT, columnspacing=1.6, handletextpad=0.3)
    S, n, asked = (np.array(a) for a in zip(*[(shift(r["terms"]), r["n"], rule(r["terms"])) for r in rows]))
    order = np.argsort(S)
    S, n, asked = S[order], n[order], asked[order]
    curves.draw(ax, S, n, color=TONED["color"], marker=TONED["marker"], ls="-", lw=1.5, ms=5.0)
    met(ax, S, n, asked)
    if closer:
        S2, n2, asked2 = (np.array(a) for a in zip(*sorted((r["counted"], r["n"], r["asked"]) for r in closer)))
        curves.draw(ax, S2, n2, color=OTHER, marker="v", ls=style.DASHED, lw=1.5, ms=5.0)
        met(ax, S2, n2, asked2)
    ax.plot([], [], ls="none", marker="*", ms=9, mfc="white", color=style.INK, mew=0.9, label="Eq. (34.2) fulfilled")
    ax.legend(loc="upper center", frameon=False, fontsize=style.TEXT_MIN_PT, handletextpad=0.3)
    ax.set(ylim=(0, 1.2 * n.max()), xlabel="light shift S$_e$/ω$_z$ of the pair", ylabel="⟨n⟩, estimate")
    bx.set(yscale="log", xticks=(-10, -5, 0, 5, 10), xlabel="error of the power (%)", ylabel="⟨n⟩, estimate")
    e = 100 * (np.array(q["factors"]) - 1)
    for (name, y), color, ls, m in zip(q["D1 F'2 one"]["shifting tone"]["errors"].items(), (style.OKABE_ITO["blue"], TONED["color"], style.INK), ("-", style.DASHED, "-."), ("o", "D", "s")):
        curves.draw(bx, e, y, color=color, ls=ls, marker=m, lw=1.4, ms=4.4, label=dict(control="the control alone").get(name, {"shifting tone": "the shifting tone alone", "every tone": "every tone"}.get(name)))
    bx.set_ylim(bx.get_ylim()[0], 6 * bx.get_ylim()[1])            # space for the legend
    ticks = [t for t in (0.005, 0.01, 0.02, 0.05) if bx.get_ylim()[0] < t < bx.get_ylim()[1]]
    bx.set_yticks(ticks, ["%g" % t for t in ticks])
    bx.legend(loc="upper center", frameon=False, fontsize=style.TEXT_MIN_PT)
    for a, letter in ((sx, "a"), (ax, "b"), (bx, "c")):
        style.panel(a, letter, x=0.0, y=1.03)
    figures.save(fig, IMAGES, "fig6_strength", path("asked", "strength", "followed"))


def wide_figure(d):
    """the clock pair in the light of the guided mode and in light much wider than the lattice: (a) the estimate on both lines against the detuning of the control, and (b) the narrow resonance on the D1 line across the core at the best detuning"""
    rows, clouds = d["wide"]["87"]["rows"], {(c["line"], c["light"]): c for c in d["wide"]["87"]["clouds"]}
    fig, (ax, bx) = style.figure("two", 6.6, ncols=2)
    fig.subplots_adjust(left=0.075, right=0.985, bottom=0.155, top=0.83, wspace=0.24)
    shift_MHz = clouds["D1", "uniform"]["terms"]["moved_MHz"]
    ax.axvspan(np.log10(shift_MHz * (1 + np.sqrt(EDGE["p"])) * np.sqrt(EDGE["p"])), np.log10(2 * shift_MHz), color=style.LIGHT, alpha=0.45, lw=0, zorder=0)          # from Eq. (A34.5) with d = 0, for p_e of the cloud and for p_e = 1
    for line in ("D2", "D1"):
        for light, ls in (("guided", style.DASHED), ("uniform", "-")):
            q = sorted((r["MHz"], r["n"]) for r in rows if (r["line"], r["light"]) == (line, light))
            x, y = np.array(q).T
            wide = light == "uniform"
            curves.draw(ax, np.log10(x), y, color=INK[line], ls=ls, lw=1.5 if wide else 1.1, marker="o" if line == "D2" else "s", ms=4.4, mfc=INK[line] if wide else "white", label="%s line, %s light" % (line, "wide" if wide else "guided"))
    ticks = (20, 50, 100)
    ax.set(yscale="log", xlabel="detuning of the control Δ/2π (MHz)", ylabel="⟨n⟩, estimate")
    ax.set_xticks(np.log10(ticks), ["%d" % t for t in ticks])
    at = [t for t in (0.002, 0.005, 0.01, 0.02, 0.05, 0.1) if ax.get_ylim()[0] < t < ax.get_ylim()[1]]
    ax.set_yticks(at, ["%g" % t for t in at])
    fig.legend(*ax.get_legend_handles_labels(), loc="upper left", bbox_to_anchor=(0.06, 1.0), ncol=2, frameon=False, fontsize=style.TEXT_MIN_PT, columnspacing=1.4)
    r = np.array(clouds["D1", "uniform"]["r_um"])                  # the sideband, and the resonance from the formulas (lines) and from the computed spectrum (symbols)
    bx.plot(*curves.through(r, clouds["D1", "uniform"]["terms"]["sideband_kHz"]), color=style.LIGHT, lw=3.4, label="red sideband", zorder=0)
    for light, ls in (("guided", style.DASHED), ("uniform", "-")):
        q, wide = clouds["D1", light]["terms"], light == "uniform"
        bx.plot(*curves.through(r, q["closed_kHz"]), color=INK["D1"], ls=ls, lw=1.5 if wide else 1.1, label="%s light" % ("wide" if wide else "guided"))
        bx.plot(r, q["whole_kHz"], ls="none", marker="s", ms=4.4, color=INK["D1"], mfc=INK["D1"] if wide else "white")
    bx.set(xlim=(-0.35, 14.5), ylim=(0, None), xticks=range(0, 15, 2), xlabel="distance from the axis (µm)", ylabel="narrow resonance (kHz)")
    bx.legend(loc="lower left", frameon=False, fontsize=style.TEXT_MIN_PT)
    for a, letter in ((ax, "a"), (bx, "b")):
        style.panel(a, letter, x=0.0, y=1.03)
    figures.save(fig, IMAGES, "figA1_wide", path("wide", "asked"))


def again_figure(d):
    """<n> of an atom held at a distance from the axis after 10 ms, without and with the shifting tone, from the model (lines) and from the program of product states (symbols)"""
    q = d["again"]["87"]
    fig, ax = style.figure("one", 6.4)
    fig.subplots_adjust(left=0.16, right=0.97, bottom=0.16, top=0.87)
    for key, look, ls in (("no further tone", BARE, style.DASHED), ("shifting tone", TONED, "-")):
        rows = q["rows"][key]
        r = [v["r_um"] for v in rows]
        ax.plot(*curves.through(r, [v["core"][-1] for v in rows], ylog=True), color=look["color"], ls=ls, lw=1.4)
        ax.plot(r, [v["second"][-1] for v in rows], ls="none", marker=look["marker"], ms=5.0, mfc="white", mec=look["color"], mew=1.2)
    ax.set(yscale="log", xlim=(-0.6, 14.6), xticks=range(0, 15, 2), xlabel="distance from the axis (µm)", ylabel="⟨n⟩ after 10 ms")
    ticks = [v for v in (0.002, 0.005, 0.01, 0.02, 0.05, 0.1, 0.2) if ax.get_ylim()[0] < v < ax.get_ylim()[1]]
    ax.set_yticks(ticks, ["%g" % v for v in ticks])
    line = style.plt.Line2D
    fig.legend([line([], [], color=BARE["color"], ls=style.DASHED, lw=1.4), line([], [], color=TONED["color"], lw=1.4), line([], [], color=style.MUTED, lw=1.4), line([], [], ls="none", marker="o", ms=5.0, mfc="white", mec=style.MUTED, mew=1.2)],
               ["without a further tone", "with the shifting tone", "the model", "second program"], loc="upper center", ncol=2, frameon=False, fontsize=style.TEXT_MIN_PT, columnspacing=1.3)
    figures.save(fig, IMAGES, "figV1_again", path("again"))


def tone_block(d):
    """the settings of the clock pair of the D1 line without and with the shifting tone, for one atom in a site"""
    minus, q = lambda s: s.replace("-", "−"), d["shifting"]["87"]["D1 F'2 one"]
    x = [q["alone, no further tone"]["x"], q["alone, shifting tone"]["x"]]
    row = lambda name, f: "| %s | %s |" % (name, " | ".join(minus(f(y)) for y in x))
    return "\n".join(["| Setting | without the tone | with the tone |", "|---|---|---|", row("magnetic field B", lambda y: "%.1f G" % y[4]), row("detuning of the pair Δ/2π", lambda y: "%.0f MHz" % 10 ** y[0]),
                      row("probe ratio Ω_p/Ω_c", lambda y: "%.3f" % 10 ** y[1]), row("offset of the narrow resonance ε/2π", lambda y: "%+.0f kHz" % y[2]), row("two-photon detuning δ_eff/2π", lambda y: "%+.0f kHz" % y[3]),
                      row("detuning of the pump", lambda y: "%+.0f MHz" % y[5]), row("its reduced Rabi frequency", lambda y: "%.1f MHz" % 10 ** y[6]), row("detuning of the repumper", lambda y: "%+.0f MHz" % y[7]),
                      row("its reduced Rabi frequency ", lambda y: "%.1f MHz" % 10 ** y[8]), row("detuning of the shifting tone", lambda y: "%+.2f GHz" % (1e-3 * y[9]) if len(y) > 9 else "none"),
                      row("its reduced Rabi frequency  ", lambda y: "%.0f MHz" % 10 ** y[10] if len(y) > 9 else "none")])


def page_content():
    d = load(*FILES)
    values, blocks = page_values(d), {"settings": settings_block(d)} if "searches" in d else {}
    if "shifting" in d:
        blocks["tone"] = tone_block(d)
    contents = lambda page: pages.contents_block(os.path.join(HERE, page))
    return pages.restrict(HERE, {"README.md": (dict(nav=pages.nav_block(HERE, "README.md")), values), "APPENDIX.md": (dict(nav=pages.nav_block(HERE, "APPENDIX.md"), contents=contents("APPENDIX.md"), **blocks), values),
                                 "VALIDATION.md": (dict(nav=pages.nav_block(HERE, "VALIDATION.md"), contents=contents("VALIDATION.md")), values)})


FIGURES = {"scheme": (scheme_figure, ("searches",)), "channels": (channels_figure, ("clouds",)), "across": (across_figure, ("across",)), "conditions": (conditions_figure, ("field", "conditions", "clouds")), "shifting": (shifting_figure, ("shifting", "followed")), "strength": (strength_figure, ("asked", "strength", "followed")), "wide": (wide_figure, ("wide", "asked")), "again": (again_figure, ("again",))}

if __name__ == "__main__":
    d = load(*FILES)
    for name, (draw, needs) in FIGURES.items():
        if (not sys.argv[1:] or name in sys.argv[1:]) and all(k in d for k in needs):
            draw(d)
    if not sys.argv[1:]:
        pages.sync_all(HERE, page_content())
