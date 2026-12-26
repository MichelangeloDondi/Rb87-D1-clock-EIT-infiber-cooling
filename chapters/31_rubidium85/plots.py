"""The figures of chapter 31 and the generated parts of its pages, all from the files in results/ that run.py writes:

    python plots.py

Fig. 31.1 (images/fig1_levels.png): the hyperfine intervals of both isotopes, and the two-photon resonances of their Lambda systems against the field.
Fig. 31.2 (images/fig2_scheme.png): the stretched pair of 85Rb as a level scheme on both lines, drawn in a process whose config.py names this isotope.
Fig. 31.3 (images/fig3_line.png): the rates at which the sublevels of F = 2 leave their states across the core, with and without the weak line.
Fig. 31.4 (images/fig4_clouds.png): <n> of the moving clouds, with that in impure light, and the share of the atoms in the sublevel of the probe, for both isotopes.

The numbers that the pages quote are page_values(), written into their markers by core.pages.sync_all.
"""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads, so that a redraw is byte-identical
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
import subprocess                                                  # noqa: E402
import config                                                      # noqa: E402
if sys.argv[1:] == ["scheme"]:                                     # the other figures and the pages hold the data of 87Rb
    config.ISOTOPE = 85
import numpy as np                                                 # noqa: E402
from core import figures, optimize as O, overview, pages, stretched as ST, style              # noqa: E402

CHAPTER, ROOT = 31, os.path.dirname(HERE)
IMAGES, RESULTS = os.path.join(HERE, "images"), os.path.join(HERE, "results")
two = pages.plain


def load(*names):
    return {n: O.load(RESULTS, n + ".json") for n in names if os.path.exists(os.path.join(RESULTS, n + ".json"))}


ISOTOPES = {"87": dict(color=style.MUTED, name="⁸⁷Rb", shift=0), "85": dict(color=style.OKABE_ITO["vermilion"], name="⁸⁵Rb", shift=1)}


def levels_figure(d):
    """(a) the excited hyperfine levels of both lines of both isotopes, to scale above the lowest, and (b) the two-photon resonance of every Lambda system against the field, relative to that of the clock pair"""
    fig, (ax, bx) = style.figure("two", 7.2, ncols=2, gridspec_kw=dict(width_ratios=(1.15, 1)))
    fig.subplots_adjust(left=0.075, right=0.985, bottom=0.155, top=0.90, wspace=0.24)
    x = 0
    for line, key in (("D1 line", "d1_MHz"), ("D2 line", "d2_MHz")):
        first = x
        for iso, look in ISOTOPES.items():
            q = d["levels"][iso][key]
            steps = [0.0] + list(np.cumsum(q if isinstance(q, list) else [q]))
            low = (1 if line == "D1 line" else 0) + look["shift"]
            for e in steps:
                ax.plot([x - 0.34, x + 0.34], [e, e], color=look["color"], lw=1.8, solid_capstyle="butt")
            groups = [[0]]                                         # levels closer than the height of a label share one
            for k in range(1, len(steps)):
                groups.append([k]) if steps[k] - steps[k - 1] > 50 else groups[-1].append(k)
            for g in groups:
                ax.text(x + 0.38, np.mean([steps[k] for k in g]), "F′ = " + ", ".join("%d" % (low + k) for k in g), ha="left", va="center", fontsize=style.TEXT_MIN_PT)
            ax.text(x, -48, look["name"], ha="center", va="top", fontsize=style.TICK_PT, color=look["color"])
            x += 1.25
        ax.text(0.5 * (first + x - 1.25), 905, line, ha="center", va="bottom", fontsize=style.LABEL_PT)
        x += 0.35
    ax.set(xlim=(-0.55, x - 0.75), ylim=(-110, 900), xticks=[], ylabel="excited hyperfine levels (MHz)", yticks=range(0, 801, 200))
    ax.spines["bottom"].set_visible(False)
    wz = 1e-3 * d["levels"]["87"]["axial_kHz"]
    bx.axhspan(-wz, wz, color=style.LIGHT, alpha=0.5, lw=0)
    B = np.linspace(0, 4, 5)
    for iso, look in ISOTOPES.items():
        q, K = d["levels"][iso], look["shift"]
        slope = lambda g: q["slopes_MHz_G"]["%d,%+d" % tuple(g)]
        base = slope((2, 1)) - slope((1, -1))
        for a, b in q["lambda_systems"]:
            s = slope(b) - slope(a) - base
            bx.plot(B, s * B, color=look["color"], lw=1.3, ls="-" if a[1] == -1 else style.DASHED)
            if a[1] != -1:
                at = 3.55 if abs(s) < 1.2 else 1.72 if abs(s) > 1.6 else 2.6
                bx.text(at, s * at, "|%d,%s⟩" % (a[0] + K, ("%+d" % a[1]).replace("-", "−").replace("+0", "0")), ha="center", va="center", fontsize=style.TEXT_MIN_PT, color=look["color"],
                        bbox=dict(fc="white", ec="none", pad=0.6))
        bx.plot([q["clock_field_G"]], [0], ls="none", marker="o", ms=5, color=look["color"], mfc="white", mew=1.3, zorder=5)
    bx.set(xlim=(0, 4), ylim=(-4.2, 6.6), xlabel="field along the fiber (G)", ylabel="two-photon resonance (MHz)")
    bx.legend([style.plt.Line2D([], [], color=q["color"], lw=1.3) for q in ISOTOPES.values()] + [style.plt.Line2D([], [], ls="none", marker="o", ms=5, mfc="white", mew=1.3, color=style.INK)],
              [q["name"] for q in ISOTOPES.values()] + ["clock field"], loc="upper left", frameon=False, fontsize=style.TEXT_MIN_PT, ncol=1, handlelength=1.8)
    for a, letter in ((ax, "a"), (bx, "b")):
        style.panel(a, letter, x=-0.09, y=1.03)
    figures.save(fig, IMAGES, "fig1_levels", [os.path.join(RESULTS, "levels.json")])


def scheme_figure(d):
    """the stretched pair at the settings of its clouds, in a process of its own for the isotope"""
    r = subprocess.run([sys.executable, os.path.abspath(__file__), "scheme"], capture_output=True, text=True)
    if r.returncode:
        sys.exit(r.stderr[-2000:])


def scheme(d):
    style.setup()
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, 10.6 * style.CM))
    axs = fig.add_axes([0.01, 0.10, 0.36, 0.84]), fig.add_axes([0.49, 0.10, 0.38, 0.84])
    for ax, line, letter in zip(axs, ("D1", "D2"), "ab"):
        names = {("excited", 0): "", ("excited", 1): "", ("excited", 2): "5P₃/₂ F′ = 1 to 3"} if line == "D2" else None          # at this field three levels lie on top of one another
        dr = figures.stretched_scheme(ax, ST.StretchedProblem("along", line, "diagonal"), d["clouds"]["clouds"][line + " stretched"]["x"][:8], ground=((1, 2), (2, 2), (2, 3)), names=names)
        for text in dr.tag_texts.values() if line == "D2" else ():
            if abs(text.get_position()[0] - 3) < 0.5:              # the row of the tags crosses |4',+3>, so that those of m' = 3 stand below it
                text.set_y(text.get_position()[1] - 62)
    for ax, letter in zip(axs, "ab"):
        style.panel(ax, letter, y=1.01)
    figures.save(fig, IMAGES, "fig2_scheme", [os.path.join(RESULTS, "clouds.json")])


SUBLEVELS = {"1,+2": style.INK, "1,+1": style.OKABE_ITO["orange"], "1,+0": style.OKABE_ITO["bluish_green"], "1,-1": style.OKABE_ITO["blue"], "1,-2": style.OKABE_ITO["reddish_purple"]}
MARKERS = dict(zip(SUBLEVELS, "osD^v"))


def ket(F, m):
    return "|%d,%s⟩" % (F, ("%+d" % m).replace("-", "−").replace("+0", "0"))


def line_figure(d):
    """the decay rates of the five sublevels of F = 2 in the light of the stretched pair, against the distance from the axis: dotted without the weak line, solid with it"""
    q = d["emptying"]
    fig, axs = style.figure("two", 6.4, ncols=2, sharey=True)
    fig.subplots_adjust(left=0.08, right=0.985, bottom=0.17, top=0.83, wspace=0.07)
    for ax, line, letter in zip(axs, ("D1", "D2"), "ab"):
        for g, color in SUBLEVELS.items():
            for way, ls, ms in (("without it", style.DOTTED, 0), ("with the line", "-", 3.6)):
                ax.plot(q["r_um"], [r.get(g, np.nan) for r in q["clouds"][line + " stretched"][way]], color=color, ls=ls, lw=1.2, marker=MARKERS[g], ms=ms)
        ax.set(yscale="log", xlim=(0, 14.3), ylim=(80, 2e5), xlabel="distance from the axis (µm)")
        ax.set_title("%s line" % line, fontsize=style.LABEL_PT, pad=4)
        style.panel(ax, letter, x=0.03, y=1.03)
    axs[0].set_ylabel("decay rate (s⁻¹)")
    fig.legend([style.plt.Line2D([], [], color=c, lw=1.2, marker=MARKERS[g], ms=3.6) for g, c in SUBLEVELS.items()] + [style.plt.Line2D([], [], color=style.INK, lw=1.2, ls=style.DOTTED)],
               [ket(2, int(g.split(",")[1])) for g in SUBLEVELS] + ["without the weak line"], loc="upper center", ncol=6, frameon=False, fontsize=style.TICK_PT, columnspacing=1.3, handlelength=2.0)
    figures.save(fig, IMAGES, "fig3_line", [os.path.join(RESULTS, "emptying.json")])


CASES = {("clock", "D1"): "D1 line, clock pair", ("end", "D1"): "D1 line, end pair, pump", ("along", "D1"): "D1 line, stretched pair", ("along", "D2"): "D2 line, stretched pair"}
CLOUD = {("clock", "D1"): "D1 clock", ("end", "D1"): "D1 end", ("along", "D1"): "D1 stretched", ("along", "D2"): "D2 stretched"}
OF_87 = {("clock", "D1"): "D1", ("end", "D1"): "D1 laser", ("along", "D1"): "D1 stretched", ("along", "D2"): "D2 stretched"}          # the cloud of the other chapters that each one stands beside. The end pair of
                                                                   # 87Rb is the clock pair, with a pump laser on the other line
MARK = {"87": dict(marker="o", mfc="white"), "85": dict(marker="s")}


def states(scheme, K):
    """the two ground sublevels of a pair, for the isotope whose levels F carry the labels F - K"""
    ket = lambda F, m: "|%d,%s⟩" % (F + K, ("%+d" % m).replace("-", "−").replace("+0", "0"))
    pair = {"clock": ((1, -1), (2, 1)), "end": ((1, -1 - K), (2, 1 - K)), "along": ((1, 1 + K), (2, 1 + K))}[scheme]
    return "%s, %s" % tuple(ket(*g) for g in pair)


def rows(ax, number):
    for i in range(0, number, 2):
        ax.axhspan(i - 0.5, i + 0.5, color=style.LIGHT, alpha=0.25, lw=0, zorder=0)
    ax.set(ylim=(number - 0.5, -0.5), yticks=[])
    ax.spines["left"].set_visible(False)


def clouds_figure(d):
    """for every scheme and both isotopes (a) <n> of the moving cloud in pure light and in light of 20 dB, and (b) the atoms in the sublevel of the probe"""
    best = overview.best_configurations(os.path.dirname(ROOT))
    fig, axs = style.figure("two", 7.4, ncols=2, gridspec_kw=dict(width_ratios=(1.7, 1)))
    fig.subplots_adjust(left=0.215, right=0.985, bottom=0.16, top=0.90, wspace=0.05)
    for i, case in enumerate(CASES):
        axs[0].text(-0.03, i, "%s\n%s" % (CASES[case], states(case[0], 1)), transform=axs[0].get_yaxis_transform(), ha="right", va="center", fontsize=style.TICK_PT, linespacing=1.05)
        q, old = d["clouds"]["clouds"].get(CLOUD[case]), best[OF_87[case]]
        for iso, dy in (("87", -0.16), ("85", 0.16)):
            look = dict(color=ISOTOPES[iso]["color"], ls="none", ms=5, **MARK[iso])
            now = (old["n"], old["sem"], old["share"]) if iso == "87" else (q["n_window"], q["sem_window"], q["share_home"]) if q else None
            impure = old["impure"] if iso == "87" else max((r["n_window"] for r in d.get("errors", dict(clouds={}))["clouds"].get(CLOUD[case], []) if r["kind"] == "extinction"), default=None)
            if now:
                axs[0].errorbar([now[0]], [i + dy], xerr=[now[1]], elinewidth=0.9, zorder=3, **look)
                axs[1].plot([100 * now[2]], [i + dy], **look)
                if impure:
                    axs[0].plot([now[0], impure], [i + dy] * 2, color=look["color"], lw=0.7, ls=style.DOTTED, zorder=2)
                    axs[0].plot([impure], [i + dy], ls="none", marker="x", ms=4.6, mew=1.4, color=look["color"], zorder=3)
    for ax, letter in zip(axs, "ab"):
        rows(ax, len(CASES))
        style.panel(ax, letter, x=0.0, y=1.03)
    axs[0].set(xscale="log", xlim=(0.008, 0.08), xlabel="⟨n⟩ from 7 to 10 ms")
    axs[0].set_xticks((0.01, 0.02, 0.03, 0.05), ["0.01", "0.02", "0.03", "0.05"])
    axs[0].xaxis.set_minor_formatter(style.plt.NullFormatter())
    axs[1].set(xlim=(0, 104), xticks=(0, 25, 50, 75, 100), xlabel="atoms in the sublevel of the probe (%)")
    fig.legend([style.plt.Line2D([], [], color=q["color"], ls="none", ms=5, **MARK[iso]) for iso, q in ISOTOPES.items()] + [style.plt.Line2D([], [], ls="none", marker="x", ms=4.6, mew=1.4, color=style.INK)],
               [q["name"] for q in ISOTOPES.values()] + ["in light of 20 dB"], loc="lower left", bbox_to_anchor=(0.005, -0.005), ncol=1, frameon=False, fontsize=style.TEXT_MIN_PT, handletextpad=0.4)
    figures.save(fig, IMAGES, "fig4_clouds", [os.path.join(RESULTS, n + ".json") for n in ("clouds", "errors") if os.path.exists(os.path.join(RESULTS, n + ".json"))])


# the numbers and tables of the pages ------------------------------------------------------------------------------------------------------------
TAG = {n: n.replace(", ", "_").replace(" ", "_").lower() for n in ("D1 clock", "D1 end", "D1 stretched", "D2 stretched", "D2 stretched, no line")}
FILES = ("levels", "clouds", "emptying", "errors", "models", "paths")


def page_values(d):
    """the numbers that the pages quote: the levels, and for a cloud n_ and n10_ (7 to 10 ms and at 10 ms), share_, lost_, photons_ and home_ (<n> of its home sublevel),
    db20_ (the worse phase) and mG10_, mG20_ (the worse sign)"""
    a, b = d["levels"]["85"], d["levels"]["87"]
    slope = lambda q, F, m: q["slopes_MHz_G"]["%d,%+d" % (F, m)]
    step = lambda q: abs(slope(q, 2, 2) - slope(q, 1, 0) - slope(q, 2, 1) + slope(q, 1, -1))          # MHz/G between neighboring Lambda systems
    pair = lambda q, m: abs(slope(q, 2, m) - slope(q, 1, m))          # MHz/G of the stretched pair
    v = dict(ground="%.2f" % (1e-3 * a["ground_MHz"]), ground_87="%.2f" % (1e-3 * b["ground_MHz"]), pair_85="%.2f" % pair(a, 2), pair_87="%.2f" % pair(b, 1), d2_top="%.0f" % a["d2_MHz"][-1], step="%.2f" % step(a), step_87="%.2f" % step(b), clock_85="%.2f" % a["clock_field_G"], clock_87="%.2f" % b["clock_field_G"],
             neighbor="%.2f" % (step(a) * a["clock_field_G"]), neighbor_87="%.1f" % (step(b) * b["clock_field_G"]), sideband="%.2f" % (1e-3 * a["axial_kHz"]),
             rates_gap="%.2f" % max(0.01, 100 * max(r["gap"] for q in (a, b) for r in q["rates"])))
    for iso, q in O.load(os.path.join(os.path.dirname(HERE), "32_free_tones", "results"), "clouds.json").items():          # free_ISOTOPE_LINE, the stretched pair with free tones
        v.update({"free_%s_%s" % (iso, line.lower()): two(q["%s stretched" % line][0]["n_window"]) for line in ("D1", "D2")})
    for name, q in d.get("clouds", dict(clouds={}))["clouds"].items():
        k, home = TAG[name], max(q["ground"].items(), key=lambda g: g[1]["pop"])
        v.update({"n_" + k: pages.pm(q["n_window"], q["sem_window"]), "p_" + k: two(q["n_window"]), "n10_" + k: pages.pm(q["n_10ms"], q["sem"]), "share_" + k: "%.0f" % (100 * q["share_home"]), "lost_" + k: "%.1f" % (100 * q["lost_10ms"]),
                  "photons_" + k: "%.0f" % q["photons"], "home_" + k: two(home[1]["n"])})
        if name == "D1 clock":
            v["share_end_" + k] = "%.0f" % (100 * q["ground"]["1,-2"]["pop"])
    best = overview.best_configurations(os.path.dirname(ROOT))
    for case, name in CLOUD.items():
        if name in d.get("clouds", dict(clouds={}))["clouds"]:
            old = best[OF_87[case]]["n"]
            v.update({"p87_" + TAG[name]: two(old), "over_" + TAG[name]: "%.1f" % (d["clouds"]["clouds"][name]["n_window"] / old)})
    for name, rows_ in d.get("errors", dict(clouds={}))["clouds"].items():
        worst = lambda keep: max(r["n_window"] for r in rows_ if keep(r))
        v.update({"db20_" + TAG[name]: two(worst(lambda r: r["kind"] == "extinction")), "mG10_" + TAG[name]: two(worst(lambda r: r["kind"] == "field" and abs(r["value"]) == 10)),
                  "mG20_" + TAG[name]: two(worst(lambda r: r["kind"] == "field" and abs(r["value"]) == 20))})
        if any(abs(r["value"]) == 50 for r in rows_):
            v["mG50_" + TAG[name]] = two(worst(lambda r: r["kind"] == "field" and abs(r["value"]) == 50))
    if "emptying" in d:                                             # 1/s, without the weak line and with it: on the D1 line |2,-2> on the axis, on the D2 line the slowest sublevel but |2,+2> at 10 um
        k = d["emptying"]["r_um"].index(10.0)
        big = lambda x: "{:,.0f}".format(float("%.2g" % x))
        for way, tag in (("without it", "slow"), ("with the line", "fast")):
            v[tag + "_d1_stretched"] = big(d["emptying"]["clouds"]["D1 stretched"][way][0]["1,-2"])
            v[tag + "_d2_stretched"] = big(min(x for g, x in d["emptying"]["clouds"]["D2 stretched"][way][k].items() if g != "1,+2"))
        v["slow_um"] = "10"
    for name, rows_ in d.get("models", dict(clouds={}))["clouds"].items():
        v.update({"%s_%s" % (tag, TAG[name]): two(r["n_window"]) for tag, r in zip(("base", "finer", "block"), rows_)})
    if "paths" in d:
        n = {(r["r_um"], r["without"]): r["n_10ms"] for r in d["paths"]["rows"]}
        v["fourth"] = "%.0f" % max(100 * abs(n[r, True] / n[r, False] - 1) for r, off in n if off)
    return v


def data_block(d):
    """Table 31.1: the data of both isotopes"""
    a, b = d["levels"]["87"], d["levels"]["85"]
    line = lambda name, f: "| %s | %s | %s |" % (name, f(a), f(b))
    return "\n".join(["| Quantity | ⁸⁷Rb | ⁸⁵Rb |", "|---|---|---|", "| nuclear spin I | 3/2 | 5/2 |", line("interval of the ground level (MHz)", lambda q: "%.2f" % q["ground_MHz"]),
                      line("interval of 5P₁/₂ (MHz)", lambda q: "%.2f" % q["d1_MHz"]), line("intervals of 5P₃/₂ (MHz)", lambda q: ", ".join("%.2f" % e for e in q["d2_MHz"])),
                      line("ground sublevels", lambda q: "%d" % q["sublevels"]), line("Λ systems of the clock scheme", lambda q: "%d" % len(q["lambda_systems"])),
                      line("field of the clock pair (G)", lambda q: "%.3f" % q["clock_field_G"]), line("curvature of its frequency (Hz/G²)", lambda q: "%.0f" % q["clock_curve_Hz_G2"])])


def settings_block(d):
    """Table 31.2: the settings of the clouds of 85Rb"""
    minus, shown = lambda s: s.replace("-", "−"), [n for n in TAG if n in d["clouds"]["clouds"]]
    names = {"D1 clock": "D1, clock pair", "D1 end": "D1, end pair", "D1 stretched": "D1, stretched pair", "D2 stretched": "D2, stretched pair", "D2 stretched, no line": "D2, stretched pair without the weak line"}
    x = {n: d["clouds"]["clouds"][n]["x"] for n in shown}
    line = lambda name, f: "| %s | %s |" % (name, " | ".join(minus(f(x[n])) for n in shown))
    more = lambda k, f: lambda q: f(q[k]) if len(q) > 8 else "–"
    return "\n".join(["| Setting | %s |" % " | ".join(names[n] for n in shown), "|---" * (1 + len(shown)) + "|",
                      line("magnetic field B", lambda q: "%.3f G" % q[6] if abs(q[6]) < 1 else "%.0f G" % q[6]), line("angle of the field from the fiber", lambda q: "%.0f°" % (q[7] if len(q) > 7 else 0)),
                      line("detuning of the pair Δ/2π", lambda q: "%.0f MHz" % 10 ** q[0]), line("probe ratio Ω_p/Ω_c", lambda q: "%.3f" % 10 ** q[1]),
                      line("offset of the narrow resonance ε/2π", lambda q: "%+.0f kHz" % q[2]), line("two-photon detuning δ_eff/2π", lambda q: "%+.0f kHz" % q[3]), line("shift of the returned light f_A", lambda q: "%.0f MHz" % q[4]),
                      line("detuning of the pump or the weak line", more(8, lambda y: "%.0f MHz" % y if abs(y) < 0.5 else "%+.0f MHz" % y)), line("its reduced Rabi frequency", more(9, lambda y: "%.2f MHz" % 10 ** y))])


def page_content():
    d = load(*FILES)
    values, blocks = page_values(d), dict(data=data_block(d), settings=settings_block(d))
    contents = lambda page: pages.contents_block(os.path.join(HERE, page))
    return pages.restrict(HERE, {"README.md": (dict(nav=pages.nav_block(HERE, "README.md")), values),
                                 "APPENDIX.md": (dict(nav=pages.nav_block(HERE, "APPENDIX.md"), contents=contents("APPENDIX.md"), **blocks), values),
                                 "VALIDATION.md": (dict(nav=pages.nav_block(HERE, "VALIDATION.md"), contents=contents("VALIDATION.md")), values)})


FIGURES = {"levels": (levels_figure, ("levels",)), "scheme": (scheme_figure, ("clouds",)), "line": (line_figure, ("emptying",)), "clouds": (clouds_figure, ("clouds",))}

if __name__ == "__main__":
    d = load(*FILES)
    if sys.argv[1:] == ["scheme"]:
        scheme(d)
        sys.exit()
    for name, (draw, needs) in FIGURES.items():
        if (not sys.argv[1:] or name in sys.argv[1:]) and all(k in d for k in needs):
            draw(d)
    if not sys.argv[1:]:
        pages.sync_all(HERE, page_content())
