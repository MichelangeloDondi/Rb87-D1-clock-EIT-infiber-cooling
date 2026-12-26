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
from core import curves, figures, free as F, motion as MO, optimize as O, pages, structure, style, trap              # noqa: E402

CHAPTER, ROOT = 34, os.path.dirname(HERE)
IMAGES, RESULTS = os.path.join(HERE, "images"), os.path.join(HERE, "results")
two = pages.plain
FILES = ("searches", "clouds", "conditions", "across", "paths", "field", "occupied")
INK = {"D1": style.INK, "D2": style.COLOR["D2 line"]}
# the cases in the order of the figures: (name in the results, what it holds, number of channels, marker)
SHOWN = (("F'2 one", "clock pair", 1), ("stretched one", "stretched pair", 1), ("F'2 second", "clock pair and stretched pair, |1,−1⟩", 2), ("stretched second", "stretched pair and clock pair, |1,+1⟩", 2),
         ("F'2 upper", "clock pair and |2,−1⟩, two controls", 2), ("F'1 one", "clock pair through F′ = 1", 1), ("F'1 upper", "the same and |2,−1⟩", 2), ("F'1 lower", "the same and |1,+1⟩", 2),
         ("F'1 upper+lower", "the same with both", 3))
MARK = {1: "o", 2: "s", 3: "^"}


def load(*names):
    return {n: O.load(RESULTS, n + ".json") for n in names if os.path.exists(os.path.join(RESULTS, n + ".json"))}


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
        c = all_of.get("%s F'2 one, without F' = 3" % line)
        if c:
            ax.plot(c["r_um"], c["cooling"], lw=1.2, color=style.OKABE_ITO["reddish_purple"], ls="-.", label="clock pair alone, without F′ = 3")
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
    if "D2 F'2 one, without F' = 3" in a:
        one, less = a["D2 F'2 one"], a["D2 F'2 one, without F' = 3"]
        wide = np.array(one["r_um"])[np.array(one["cooling"]) > 0.25 * max(one["cooling"])]
        v.update(r_d2="%.0f" % wide.max(), r_less="%.1f" % less["r_um"][int(np.argmax(less["cooling"]))], n_with=two(one["n"]), n_less=two(less["n"]))
    if "paths" in d:                                                   # the light shifts of |2,+1> through F' = 3 by both tones on F = 2, and the estimate without each of these paths
        q = d["paths"]["87"]
        f = q["followed"]
        for line, g in f.items():
            v.update({"own_" + line.lower(): "%.0f" % g["own_kHz"], "others_" + line.lower(): ("%.0f" % g["others_kHz"]).replace("-", "−"), "moved_" + line.lower(): "%.2f" % (g["moved_MHz"] / g["Delta_MHz"])})
        v.update({"S_" + line.lower(): ("%.2f" % (f[line]["others_kHz"] / f[line]["axial_kHz"])).replace("-", "−") for line in f}, **{"rule_gap_" + line.lower(): "%.0f" % max(1, abs(np.subtract(g["closed_kHz"], g["whole_kHz"])).max()) for line, g in f.items()})
        v.update({"f3_" + k: "%.0f" % abs(q["shifts_kHz"][n + ", F' = 3"]) for k, n in (("control", "control"), ("repumper", "F = 2 repumper"))}, **{"n_less_" + k: two(q["without"][k]["n"]) for k in ("control", "repumper")})
    for line in ("D1", "D2"):                                          # the narrow resonance above the red sideband on the axis and at 14 um, its largest distance from it within 14 um, and both in its full width
        q = a.get("%s F'2 one" % line, {})
        if "resonance_kHz" in q:
            r, k, w = np.array(q["r_um"]), np.array(q["resonance_kHz"]), np.array(q["width_kHz"])
            v.update({"res_axis_" + line.lower(): "%.0f" % k[0], "res_edge_" + line.lower(): "%.0f" % abs(np.interp(14.0, r, k)), "res_most_" + line.lower(): "%.0f" % np.abs(k[r <= 14.0]).max(),
                      "width_axis_" + line.lower(): "%.0f" % w[0], "width_edge_" + line.lower(): "%.0f" % np.interp(14.0, r, w), "widths_axis_" + line.lower(): two(k[0] / w[0]), "widths_edge_" + line.lower(): "%.0f" % abs(np.interp(14.0, r, k) / np.interp(14.0, r, w)),
                      "widths_most_" + line.lower(): "%.2f" % np.abs(k / w)[r <= 14.0].max()})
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


def page_content():
    d = load(*FILES)
    values, blocks = page_values(d), {"settings": settings_block(d)} if "searches" in d else {}
    contents = lambda page: pages.contents_block(os.path.join(HERE, page))
    return pages.restrict(HERE, {"README.md": (dict(nav=pages.nav_block(HERE, "README.md")), values), "APPENDIX.md": (dict(nav=pages.nav_block(HERE, "APPENDIX.md"), contents=contents("APPENDIX.md"), **blocks), values),
                                 "VALIDATION.md": (dict(nav=pages.nav_block(HERE, "VALIDATION.md"), contents=contents("VALIDATION.md")), values)})


FIGURES = {"scheme": (scheme_figure, ("searches",)), "channels": (channels_figure, ("clouds",)), "across": (across_figure, ("across",)), "conditions": (conditions_figure, ("field", "conditions", "clouds"))}

if __name__ == "__main__":
    d = load(*FILES)
    for name, (draw, needs) in FIGURES.items():
        if (not sys.argv[1:] or name in sys.argv[1:]) and all(k in d for k in needs):
            draw(d)
    if not sys.argv[1:]:
        pages.sync_all(HERE, page_content())
