"""The figures of chapter 16 and the generated parts of its pages, all from the files in results/ that run.py writes:

    python plots.py

Fig. 16.1 (images/fig1_powers.png): the returned fraction R against the coupling of the returned light, and the lattice against the power of its beams.
Fig. 16.2 (images/fig2_light.png): <n> and the loss of four clouds against R, with every setting optimized at each value and with those of R = 0.5.
Fig. 16.3 (images/fig3_cause.png): the cloud at a low R with one repumper at a time at its power for R = 0.5.
Fig. 16.4 (images/fig4_lattice.png): <n> and the loss against the power of each lattice beam, with the light optimized at each power (chapter 28).
Fig. 16.5 (images/fig5_lowered.png): the design of chapter 13 in a lattice whose power falls after the capture, from two initial temperatures.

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
from matplotlib.lines import Line2D                                # noqa: E402
from core import curves, figures, optimize as O, pages, parameters as par, style, trap          # noqa: E402
import run                                                         # noqa: E402

CHAPTER = 16
IMAGES = os.path.join(HERE, "images")
RESULTS = run.RESULTS
ROOT = os.path.dirname(HERE)
NAMES = {"D2 tone": "D2 line, second EOM tone", "D1 tone": "D1 line, second EOM tone", "D1": "D1 line, no pump"}
LOOK = {"D2 tone": dict(color=style.COLOR["D2 line"], marker="s"), "D1 tone": dict(color=style.COLOR["master equation"], marker="D"),
        "D1": dict(color=style.MUTED, marker="o")}
COUPLING, PASS = 0.70, 0.85                                        # of the setup figure of the README: the light coupled at an entry into the fiber, diffracted at a pass of the AOM
NOW = 0.20                                                         # the transmission of the fiber in the vacuum chamber when last measured (docs/APPARATUS.md)
R_DESIGN, W_DESIGN = 0.5, run.DESIGN_W
minus = lambda text: str(text).replace("-", "−")


def load(*names):
    """the stored results, with the cloud of the D2 line at run.TENSOR_W from the search in the whole model"""
    d = {n: O.load(RESULTS, n + ".json") for n in names if os.path.exists(os.path.join(RESULTS, n + ".json"))}
    if "power" in d and "whole" in d:
        for r in d["power"]["clouds"]["D2 tone"]:
            if r["power_W"] == d["whole"]["power_W"]:
                r.update(searched=d["whole"]["cloud"], x=d["whole"]["x"])
    return d


def reference(name):
    """the final cloud of the design, at R = 0.5 and 0.5 W"""
    rows = O.load(os.path.join(ROOT, "13_second_drive", "results"), "final.json")["lines"][name[:2]]["rows"]
    return next(r for r in rows if r["name"] == ("second tone on the EOM" if "tone" in name else "without the pump"))


def series(d, stage, name):
    """(value, searched, held) of a stage, with the design among them"""
    key, at = ("R", R_DESIGN) if stage == "light" else ("power_W", W_DESIGN)
    q = [(r[key], r["searched"], r["held"]) for r in d[stage]["clouds"][name]] + [(at, reference(name), reference(name))]
    return sorted(q, key=lambda r: r[0])


def decimals(ax, *values):
    """a logarithmic axis of <n> with the values given as its labels"""
    ax.set_yscale("log")
    ax.yaxis.set_major_locator(style.plt.FixedLocator(values))
    ax.yaxis.set_major_formatter(style.plt.FixedFormatter(["%g" % v for v in values]))
    ax.yaxis.set_minor_formatter(style.plt.NullFormatter())


def ticks(ax, values):
    ax.set_xscale("log")
    ax.set_xticks(values, ["%g" % v for v in values])
    ax.xaxis.set_minor_formatter(style.plt.NullFormatter())
    ax.minorticks_off()


# the figures ---------------------------------------------------------------------------------------------------------------------------------
def powers_figure():
    fig, axs = style.figure("two", 6.4, ncols=2)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.17, top=0.91, wspace=0.26)
    ax, bx = axs
    c = np.linspace(0, 1, 50)
    for eff, ls in ((0.85, "-"), (0.75, style.DASHED), (0.65, (0, (1.2, 1.4)))):
        ax.plot(c, c * eff ** 2, color=style.INK, lw=1.2, ls=ls, label="%.0f percent" % (100 * eff))
    ax.plot([COUPLING], [COUPLING * PASS ** 2], ls="none", marker="s", ms=5, color=style.COLOR["D2 line"])
    ax.text(COUPLING - 0.02, COUPLING * PASS ** 2 + 0.03, "design", ha="right", va="bottom", color=style.COLOR["D2 line"], fontsize=style.TICK_PT)
    ax.plot([NOW], [NOW * PASS ** 2], ls="none", marker="s", ms=5, mfc="white", mec=style.COLOR["D2 line"])
    ax.text(0.015, NOW * PASS ** 2 + 0.05, "20 percent", ha="left", va="bottom", color=style.COLOR["D2 line"], fontsize=style.TICK_PT)
    ax.set(xlim=(0, 1), ylim=(0, 0.75), xlabel="light coupled back into the fiber", ylabel="returned fraction R")
    ax.legend(title="diffracted at each pass of the AOM", loc="upper left", frameon=False, fontsize=style.TEXT_MIN_PT, title_fontsize=style.TEXT_MIN_PT, handlelength=2.2)
    W = np.geomspace(0.2, 2.5, 40)
    bx.plot(W, [trap.depth_uK(w) for w in W], color=style.COLOR["lattice light"], lw=1.3)
    for w in (0.25, 0.5, 1.0, 2.0):
        bx.plot([w], [trap.depth_uK(w)], ls="none", marker="o", ms=4.5, color=style.COLOR["lattice light"], mfc=style.COLOR["lattice light"] if w == W_DESIGN else "white")
        bx.text(w * 1.06, trap.depth_uK(w) * 0.93, "%.0f kHz" % trap.axial_frequency_kHz(w), ha="left", va="top", fontsize=style.TICK_PT)
    decimals(bx, 200, 500, 1000, 2000)
    bx.set(xlim=(0.2, 3.2), ylim=(150, 3500), xlabel="power of each lattice beam (W)", ylabel="depth on the axis (µK)")
    ticks(bx, (0.25, 0.5, 1.0, 2.0))
    for a, letter in zip(axs, "ab"):
        style.panel(a, letter, y=1.02)
    figures.save(fig, IMAGES, "fig1_powers", [])


ALIKE = {"D2 clock, EOM": ("D2 line, clock pair", dict(color=style.OKABE_ITO["blue"], marker="s")), "D2 stretched, EOM": ("D2 line, stretched pair", dict(color=style.OKABE_ITO["vermilion"], marker="o")),
         "D1 clock, EOM": ("D1 line, clock pair", dict(color=style.INK, marker="D"))}
DESIGN_LOOK = dict(color=style.MUTED, marker="v", ls=style.DOTTED)


def alike_power():
    """{configuration: rows} of the clouds of chapter 28 at 1064 nm, whose light is optimized at each power"""
    rows = O.load(os.path.join(ROOT, "28_lattice_map", "results"), "equal.json")["rows"]
    return {n: sorted((q for q in rows if q["name"] == n and q["wavelength_nm"] == 1064.0), key=lambda q: q["power_W"]) for n in ALIKE}


def _both(axs, x, rows, shape, **look):
    """<n> with its error in the first panel, and the atoms lost (percent) in the second one"""
    curves.draw(axs[0], x, [q["n_window"] for q in rows], [q["sem_window"] for q in rows], shape, **look)
    curves.draw(axs[1], x, [100 * q["lost_10ms"] for q in rows], None, "falling", **look)


def light_figure(d):
    """<n> and the loss against R: with every setting optimized at each value, and with the light of R = 0.5 held, for three configurations in the light of one EOM and for the design of chapter 13"""
    fig, axs = style.figure("two", 7.4, ncols=2)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.15, top=0.77, wspace=0.24)
    for a in axs:
        a.set_xscale("log")
    axs[0].set_yscale("log")
    for name, (_, look) in ALIKE.items():
        rows = sorted((q for q in d["returned"]["rows"] if q["name"] == name), key=lambda q: q["R"])
        searched = [q for q in rows if not q["held"]]
        held = sorted([q for q in rows if q["held"]] + [q for q in searched if q["R"] == R_DESIGN], key=lambda q: q["R"])
        _both(axs, [q["R"] for q in held], held, "falling", ls=style.DASHED, lw=0.9, ms=3.8, mfc="white", **look)
        _both(axs, [q["R"] for q in searched], searched, "falling", ls="-", lw=1.3, ms=4.2, **look)
    now = series(d, "light", "D2 tone")
    _both(axs, [q[0] for q in now], [q[2] for q in now], "falling", lw=1.1, ms=3.8, **DESIGN_LOOK)
    decimals(axs[0], 0.005, 0.01, 0.02, 0.05, 0.1)
    axs[0].set(ylim=(0.004, 0.2), ylabel="⟨n⟩ from 7 to 10 ms")
    axs[1].set(ylim=(0, 8), ylabel="atoms lost in 10 ms (percent)")
    for a, letter in zip(axs, "ab"):
        ticks(a, (0.08, 0.15, 0.25, 0.35, 0.5))
        a.set(xlabel="returned fraction R", xlim=(0.07, 0.57))
        style.panel(a, letter, x=-0.13, y=1.06)
    hs = [Line2D([], [], lw=1.3, ms=4.2, label=said, **look) for said, look in ALIKE.values()] + [Line2D([], [], lw=1.1, ms=3.8, label="design of chapter 13", **DESIGN_LOOK)]
    hs += [Line2D([], [], color=style.MUTED, lw=1.3, label="light optimized at each R"), Line2D([], [], color=style.MUTED, lw=0.9, ls=style.DASHED, label="light of R = 0.5")]
    fig.legend(handles=hs, loc="upper center", ncol=3, frameon=False, fontsize=style.TICK_PT, columnspacing=1.6, handlelength=2.2)
    figures.save(fig, IMAGES, "fig2_light", [os.path.join(RESULTS, n + ".json") for n in ("returned", "light")])


def lattice_figure(d):
    """<n> and the loss of the same configurations against the power of each lattice beam, with the light optimized at each power (chapter 28)"""
    fig, axs = style.figure("two", 6.8, ncols=2)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.16, top=0.85, wspace=0.24)
    for a in axs:
        a.set_xscale("log")
    axs[0].set_yscale("log")
    for name, rows in alike_power().items():
        look = dict(ALIKE[name][1], ls="-", lw=1.3, ms=4.2)
        P = [q["power_W"] for q in rows]
        curves.draw(axs[0], P, [q["n_window"] for q in rows], [q["sem_window"] for q in rows], "minimum", **look)
        curves.draw(axs[1], P, [100 * q["lost_10ms"] for q in rows], None, "falling", **look)
    decimals(axs[0], 0.005, 0.01, 0.02, 0.05)
    axs[0].set(ylim=(0.003, 0.06), ylabel="⟨n⟩ from 7 to 10 ms")
    axs[1].set(ylim=(0, None), ylabel="atoms lost in 10 ms (percent)")
    for a, letter in zip(axs, "ab"):
        ticks(a, (0.125, 0.25, 0.5, 1.0, 2.0))
        a.set(xlabel="power of each lattice beam (W)", xlim=(0.11, 2.3))
        style.panel(a, letter, x=-0.13, y=1.06)
    fig.legend(handles=[Line2D([], [], lw=1.3, ms=4.2, label=said, **look) for said, look in ALIKE.values()], loc="upper center", ncol=3, frameon=False, fontsize=style.TICK_PT, columnspacing=1.8, handlelength=2.2)
    figures.save(fig, IMAGES, "fig4_lattice", [os.path.join(ROOT, "28_lattice_map", "results", "equal.json")])


def cause_figure(d):
    """the design at the returned fraction run.CAUSE_R, and with one repumper or both at the power of R = 0.5"""
    rows, best = d["cause"]["rows"], reference("D2 tone")
    fig, ax = style.figure("one", 5.4)
    fig.subplots_adjust(left=0.47, right=0.96, bottom=0.21, top=0.97)
    names = ["R = %g" % d["cause"]["R"]] + ["with the %s\nas at R = 0.5" % n for n in ("F = 1 repumper", "F = 2 repumper")] + ["with both as at R = 0.5", "R = 0.5"]
    v = [(r["n_window"], r["sem_window"]) for r in rows] + [(best["n_window"], best["sem_window"])]
    y = np.arange(len(v))[::-1]
    ax.barh(y, [q[0] for q in v], xerr=[q[1] for q in v], height=0.62, color=[style.COLOR["D2 line"]] * len(rows) + ["white"], ec=style.COLOR["D2 line"], ecolor=style.MUTED,
            error_kw=dict(lw=0.9))
    ax.set_yticks([])
    for yi, name in zip(y, names):
        ax.text(-0.03, yi, name, transform=ax.get_yaxis_transform(), ha="right", va="center", fontsize=style.TICK_PT)
    ax.set(xlim=(0, 0.1), ylim=(-0.6, len(v) - 0.4), xlabel="⟨n⟩ from 7 to 10 ms")
    figures.save(fig, IMAGES, "fig3_cause", [os.path.join(RESULTS, "cause.json")])


LOWERED_LOOK = {"default": dict(color=style.COLOR["D2 line"], marker="s", ls="-"), "colder": dict(color=style.OKABE_ITO["blue"], marker="o", mfc="white", ls=style.DASHED)}


def ends(r):
    """the share of the captured atoms that end trapped in the axial ground level"""
    return r["stay"] * (1 - r["cloud"]["lost_10ms"]) * r["cloud"]["P0"]


def lowered_figure(d):
    """(a) <n> and (b) the captured atoms that stay and those that end in the axial ground level, against the power of each beam during the cooling"""
    fig, axs = style.figure("two", 6.6, ncols=2)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.165, top=0.84, wspace=0.24)
    handles = {}
    for start, look in LOWERED_LOOK.items():
        rows = sorted((r for r in d["lowered"]["rows"] if r["start"] == start), key=lambda r: r["power_W"])
        P = [r["power_W"] for r in rows]
        handles[start] = axs[0].errorbar(P, [r["cloud"]["n_window"] for r in rows], yerr=[r["cloud"]["sem_window"] for r in rows], lw=1.2, ms=4, elinewidth=0.8, **look)
        axs[1].plot(P, [100 * r["stay"] for r in rows], lw=1.0, ms=3, **dict(look, ls=style.DOTTED, marker="."))
        axs[1].plot(P, [100 * ends(r) for r in rows], lw=1.2, ms=4, **look)
    decimals(axs[0], 0.01, 0.02, 0.03, 0.05)
    axs[0].set(ylim=(0.01, 0.05), ylabel="⟨n⟩ from 7 to 10 ms")
    axs[1].set(ylim=(0, 104), ylabel="captured atoms (%)")
    for a, letter in zip(axs, "ab"):
        ticks(a, (0.125, 0.18, 0.25, 0.35, 0.5))
        a.set(xlabel="power of each beam during the cooling (W)", xlim=(0.115, 0.55))
        style.panel(a, letter, x=-0.13, y=1.04)
    fig.legend(list(handles.values()) + [Line2D([], [], color=style.INK, lw=1.0, ls=style.DOTTED, marker=".", ms=3), Line2D([], [], color=style.INK, lw=1.2)],
               ["from %.0f/%.0f µK" % par.STARTS[s] for s in handles] + ["(b) after the ramp", "(b) in n = 0 at the end"], loc="upper center", ncol=4, frameon=False, fontsize=style.TICK_PT, columnspacing=1.6)
    figures.save(fig, IMAGES, "fig5_lowered", [os.path.join(RESULTS, "lowered.json")])


FIGURES = dict(returned=light_figure, power=lattice_figure, cause=cause_figure, lowered=lowered_figure)


# the numbers and tables of the pages ------------------------------------------------------------------------------------------------------------
two = pages.two_figures
pm = lambda r: "(%.1f ± %.1f) × 10⁻²" % (100 * r["n_window"], 100 * r["sem_window"]) if r["n_window"] < 0.0995 else "%.2f ± %.2f" % (r["n_window"], r["sem_window"])


def page_values(d):
    """the numbers that the pages quote"""
    v = dict(R_now="%.2f" % (NOW * PASS ** 2), R_least="%g" % min(run.LIGHT_R), cause_R="%g" % run.CAUSE_R, **pages.returned_content(os.path.dirname(os.path.dirname(HERE))))
    for stage, letter, key in (("light", "R", "R"), ("power", "P", "power_W")):
        for name, rows in d[stage]["clouds"].items():
            tag, base = name.lower().replace(" ", "_"), reference(name)
            v.update({"n_%s_%s%g" % (tag, letter, 0.5): two(base["n_window"]), "lost_%s_%s%g" % (tag, letter, 0.5): "%.1f" % (100 * base["lost_10ms"])})
            for r in rows:
                k = "%s_%s%g" % (tag, letter, r[key])
                v["held_" + k] = two(r["held"]["n_window"])
                v.update({"n_" + k: two(r["searched"]["n_window"]), "lost_" + k: "%.1f" % (100 * r["searched"]["lost_10ms"]),
                          "rise_" + k: pages.signed(100 * (r["searched"]["n_window"] / base["n_window"] - 1), 0), "over_" + k: "%.1f" % (r["searched"]["n_window"] / base["n_window"])})
    for name in ("D2 tone", "D1"):                                  # Delta/2pi (MHz) and delta_eff/2pi (kHz) at the ends of the two scans
        tag, x0 = name.lower().replace(" ", "_"), run.design(name)
        v.update({"Delta_%s_0" % tag: "%.0f" % 10 ** x0[0], "deff_%s_0" % tag: pages.signed(x0[3], 0)})
        for stage, letter, key in (("light", "R", "R"), ("power", "P", "power_W")):
            for r in d[stage]["clouds"][name]:
                if r["x"]:
                    v.update({"Delta_%s_%s%g" % (tag, letter, r[key]): "%.0f" % 10 ** r["x"][0], "deff_%s_%s%g" % (tag, letter, r[key]): pages.signed(r["x"][3], 0)})
    for q in d.get("returned", dict(rows=[]))["rows"]:              # every setting optimized at each R: again_CONFIGURATION_R, and with the light of R = 0.5 held: kept_
        k = "%s_%g" % (q["name"].split(",")[0].replace(" ", "_").lower(), q["R"])
        v[("kept_" if q["held"] else "again_") + k] = pages.plain(q["n_window"])
    for name, rows in alike_power().items():                        # and at each power of the lattice: power_ and gone_, the loss
        for q in rows:
            k = "%s_%g" % (name.split(",")[0].replace(" ", "_").lower(), q["power_W"])
            v.update({"power_" + k: pages.plain(q["n_window"]), "gone_" + k: "%.1f" % (100 * q["lost_10ms"])})
    r25 = next(r for r in d["light"]["clouds"]["D2 tone"] if r["R"] == 0.25)
    base = reference("D2 tone")                                      # with the standard error of the ratio
    rise = lambda r: "%.0f ± %.0f" % (100 * (r["n_window"] / base["n_window"] - 1), 100 * r["n_window"] / base["n_window"] * np.hypot(r["sem_window"] / r["n_window"], base["sem_window"] / base["n_window"]))
    v.update(rise_R25=rise(r25["searched"]), rise_R25_held=rise(r25["held"]))
    if "tensor" in d:
        v.update(tensor_full=two(d["tensor"]["full"]["n_window"]), tensor_diagonal=two(d["tensor"]["diagonal"]["n_window"]))
    if "whole" in d:
        v["whole_B"] = "%.1f" % d["whole"]["x"][6]
    if "cause" in d:
        q, base = d["cause"]["rows"], reference("D2 tone")["n_window"]
        back = lambda i: 100 * (q[0]["n_window"] - q[i]["n_window"]) / (q[0]["n_window"] - base)
        v.update(cause_all=two(q[0]["n_window"]), cause_1=two(q[1]["n_window"]), cause_2=two(q[2]["n_window"]), cause_both=two(q[3]["n_window"]),
                 back_1="%.0f" % back(1), back_2="%.0f" % back(2), back_both="%.0f" % back(3))
    if "lowered" in d:
        q = d["lowered"]
        v.update(captured="%d" % q["captured"], lowered_count="%d" % q["count"], ramp_gap="%.0f" % np.ceil(100 * max(abs(s - r["stay"]) for r in q["rows"] for s in r["stay_after"].values())))
    for r in d.get("lowered", dict(rows=[]))["rows"]:               # of the captured atoms, in percent: stay_ after the ramp, ends_ in the axial ground level at the end
        k = "%s_%g" % (r["start"], r["power_W"])
        v.update({"stay_" + k: "%.0f" % (100 * r["stay"]), "ends_" + k: "%.0f" % (100 * ends(r)), "low_" + k: two(r["cloud"]["n_window"]), "Tr_" + k: "%.0f" % r["radial_uK"]})
    for w in (0.25, 0.5, 1.0, 2.0):
        v.update({"depth_%g" % w: "%.0f" % float("%.2g" % trap.depth_uK(w)), "wz_%g" % w: "%.0f" % trap.axial_frequency_kHz(w)})
    return v


def settings_block(d):
    """Table 16.1: the settings of the clock pair of the D2 line in the light of one EOM, of the design of chapter 13 and optimized at every value of the two powers"""
    name, now = "D2 clock, EOM", run.design("D2 tone")
    columns = [("design of chapter 13", np.delete(now, 5))]
    columns += [("R = %g" % q["R"], np.array(q["y"])) for q in sorted((q for q in d["returned"]["rows"] if q["name"] == name and not q["held"]), key=lambda q: -q["R"])]
    light = O.load(os.path.join(ROOT, "28_lattice_map", "results"), "optima.json")["rows"]
    columns += [("%g W" % P, np.array(light["%s|1064|%g" % (name, P)]["y"])) for P in (0.125, 0.25, 1.0, 2.0)]
    line = lambda what, f: "| %s | %s |" % (what, " | ".join(minus(f(y)) for _, y in columns))
    return "\n".join(["| Setting | %s |" % " | ".join(n for n, _ in columns), "|---" * (1 + len(columns)) + "|", line("Δ/2π (MHz)", lambda y: "%.0f" % 10 ** y[0]), line("Ω_p/Ω_c", lambda y: "%.3f" % 10 ** y[1]),
                      line("ε/2π (kHz)", lambda y: "%+.0f" % y[2]), line("δ_eff/2π (kHz)", lambda y: "%+.0f" % y[3]), line("AOM, two passes (MHz)", lambda y: "%.0f" % y[4]), line("field (G)", lambda y: "%.1f" % y[5]),
                      line("detuning of the pump (MHz)", lambda y: "%+.0f" % y[6]), line("Ω⁽⁰⁾/2π of the pump (MHz)", lambda y: "%.2f" % 10 ** y[7])])


def page_content():
    d = load("light", "power", "cause", "tensor", "whole", "lowered", "returned")
    values, blocks = page_values(d), dict(settings=settings_block(d))
    contents = lambda page: pages.contents_block(os.path.join(HERE, page))
    return pages.restrict(HERE, {"README.md": (dict(nav=pages.nav_block(HERE, "README.md")), values),
                                 "APPENDIX.md": (dict(nav=pages.nav_block(HERE, "APPENDIX.md"), contents=contents("APPENDIX.md"), **blocks), values),
                                 "VALIDATION.md": (dict(nav=pages.nav_block(HERE, "VALIDATION.md"), contents=contents("VALIDATION.md")), values)})


if __name__ == "__main__":
    d = load("light", "power", "cause", "tensor", "whole", "lowered", "returned")
    which = sys.argv[1:]
    if not which or "powers" in which:
        powers_figure()
    for key, draw in FIGURES.items():
        if key in d and (not which or key in which):
            draw(d)
    if not which:
        pages.sync_all(HERE, page_content())
