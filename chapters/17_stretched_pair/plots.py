"""The figures of chapter 17 and the generated parts of its pages, all from the files in results/ that run.py writes:

    python plots.py

Fig. 17.1 (images/fig1_scheme.png): the pair along the fiber as a level scheme on both lines.
Fig. 17.2 (images/fig2_geometry.png): the field, the light and the coils around the fiber.
Fig. 17.3 (images/fig3_angle.png): <n> of one atom on the axis against the angle between the field and the fiber, and the sublevels that hold the atom.
Fig. 17.4 (images/fig4_field.png): <n> against the field, for one atom on the axis and for the moving cloud, with the settings optimized at each field.
Fig. 17.5 (images/fig5_clouds.png): the moving clouds of both stretched pairs beside those of the clock pair.
Fig. 17.6 (images/fig6_errors.png): the cloud with an error of the magnitude or of the angle of the field and in light of a finite purity.
Fig. A17.1 (images/figA1_weak.png, APPENDIX.md): one atom on the axis in a weak field, where the Zeeman splitting meets the axial frequency.
Fig. A17.2 (images/figA2_light.png, APPENDIX.md): one atom on the axis against the purity of the light, for the stretched pair and for the clock pair.
Fig. V17.1 (images/figV1_models.png, VALIDATION.md): the block model of the searches against the model with every coherence.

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
from core import figures, optimize as O, overview, pages, style, stretched as ST, trap              # noqa: E402
import run                                                         # noqa: E402

CHAPTER = 17
IMAGES = os.path.join(HERE, "images")
RESULTS = run.RESULTS
ROOT = os.path.dirname(HERE)
LOOK = {"along": dict(color=style.OKABE_ITO["vermilion"], marker="o"), "across": dict(color=style.OKABE_ITO["reddish_purple"], marker="s"),
        "across, linear": dict(color=style.MUTED, marker="^"), "clock": dict(color=style.INK, marker="D"), "D2 along": dict(color=style.COLOR["D2 line"], marker="s")}
TOLERANCE = {"along": dict(color=LOOK["along"]["color"], marker="o"), "D2 along": dict(color=style.COLOR["D2 line"], marker="s")}      # the pair along the fiber on both lines
NAMES = {"along": "pair |1,+1⟩, |2,+1⟩, circular light", "across": "pair |1,+1⟩, |2,+2⟩, light without σ⁻", "across, linear": "the same pair, linear light"}
SUBLEVELS = (("1,+1", "|1,+1⟩"), ("1,+0", "|1,0⟩"), ("1,-1", "|1,−1⟩"), ("2,+2", "|2,+2⟩"), ("2,+1", "|2,+1⟩"))
minus = lambda text: str(text).replace("-", "−")


def load(*names):
    return {n: O.load(RESULTS, n + ".json") for n in names if os.path.exists(os.path.join(RESULTS, n + ".json"))}


def lowest(rows, pair):
    """the row of the lowest <n> of a pair at each angle, over the starts of its searches"""
    out = {}
    for r in rows:
        if r["pair"] == pair and (r["angle_deg"] not in out or r["n_10ms"] < out[r["angle_deg"]]["n_10ms"]):
            out[r["angle_deg"]] = r
    return [out[a] for a in sorted(out)]


def clock_axis():
    """<n> of one atom on the axis with the clock pair, at the optimum of chapter 7"""
    return O.load(os.path.join(ROOT, "07_f1_interference", "results"), "optimum.json")["n_10ms"]


def decimals(ax, *values):
    """a logarithmic axis of <n> with the values given as its labels"""
    ax.set_yscale("log")
    ax.yaxis.set_major_locator(style.plt.FixedLocator(values))
    ax.yaxis.set_major_formatter(style.plt.FixedFormatter(["%g" % v for v in values]))
    ax.yaxis.set_minor_formatter(style.plt.NullFormatter())


# the figures ---------------------------------------------------------------------------------------------------------------------------------
def scheme_figure(d):
    """the pair along the fiber at the settings of its clouds as a level scheme, on the D1 line (a) and on the D2 line (b)"""
    q, every = d["final"]["pairs"], ((1, 0), (1, 1), (2, 0), (2, 1), (2, 2))
    style.setup()
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, 11.4 * style.CM))
    ax, bx = fig.add_axes([0.01, 0.10, 0.36, 0.84]), fig.add_axes([0.49, 0.10, 0.38, 0.84])
    figures.stretched_scheme(ax, ST.StretchedProblem("along"), q["along"]["x"], ground=every)
    figures.stretched_scheme(bx, ST.StretchedProblem("along", "D2", "diagonal", pump=run.PUMP["D2 along"]), q["D2 along"]["x"], ground=every)
    for a, letter in ((ax, "a"), (bx, "b")):
        style.panel(a, letter, y=1.01)
    figures.save(fig, IMAGES, "fig1_scheme", [os.path.join(RESULTS, "final.json")])


def geometry_figure(d):
    style.setup()
    fig = style.plt.figure(figsize=(style.WIDTH_CM["one"] * style.CM, 8.0 * style.CM))
    geometry(fig.add_axes([0.02, 0.02, 0.96, 0.96]), d["final"]["pairs"]["along"]["x"])
    figures.save(fig, IMAGES, "fig2_geometry", [os.path.join(RESULTS, "final.json")])


def geometry(ax, x):
    """the fiber with the two circular beams, the field against the axis at its angle, and the two pairs of coils that make it"""
    from matplotlib.patches import Rectangle, FancyArrowPatch
    B, theta = abs(x[6]), np.deg2rad(x[7])
    ax.set(xlim=(-1.25, 1.25), ylim=(-1.45, 1.35), xticks=[], yticks=[])
    ax.set_aspect("equal", adjustable="box")
    ax.axis("off")
    for y in (0.16, -0.22):                                            # the glass above and below the core
        ax.add_patch(Rectangle((-0.62, y), 1.24, 0.06, fc=style.LIGHT, ec="none"))
    arrow = lambda a, b, color, lw=1.4, ls="-": ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=9, lw=lw, ls=ls, color=color, shrinkA=0, shrinkB=0))
    arrow((-1.2, 0.06), (1.05, 0.06), style.COLOR["control"])
    arrow((1.2, -0.06), (-1.05, -0.06), style.COLOR["probe"], ls=(0, (4, 1.6)))
    ax.text(-1.22, 0.12, "control, σ$^+$", color=style.COLOR["control"], fontsize=style.TICK_PT, ha="left", va="bottom")
    ax.text(1.22, -0.13, "probe, σ$^+$", color=style.COLOR["probe"], fontsize=style.TICK_PT, ha="right", va="top")
    for sx in (-1, 1):                                                 # the coils around the axis, seen in section, and the coils above and below
        for sy in (-1, 1):
            ax.add_patch(Rectangle((sx * 0.80 - 0.05, sy * 0.62 - 0.09), 0.10, 0.18, fc="none", ec=style.INK, lw=0.9))
            ax.add_patch(Rectangle((sx * 0.34 - 0.09, sy * 0.95 - 0.05), 0.18, 0.10, fc="none", ec=style.MUTED, lw=0.9))
    ax.text(0.90, 0.62, "axial\ncoils", fontsize=style.TICK_PT, ha="left", va="center")
    ax.text(0.47, 0.95, "transverse coils", fontsize=style.TICK_PT, ha="left", va="center", color=style.MUTED)
    o, L = np.array([0.45, -0.52]), 0.95                               # the field, drawn below the fiber
    tip = o + L * np.array([-np.cos(theta), -np.sin(theta)])
    ax.plot([o[0], o[0] - 1.05 * L], [o[1], o[1]], color=style.MUTED, lw=0.8, ls=(0, (1, 1.6)))
    arrow(tuple(o), tuple(tip), style.OKABE_ITO["vermilion"], lw=1.8)
    ax.text(tip[0] - 0.03, tip[1] - 0.05, "B = %.0f G" % B, color=style.OKABE_ITO["vermilion"], fontsize=style.TICK_PT, ha="left", va="top")
    ax.text(o[0] - 1.08 * L, o[1] + 0.02, "%.0f°" % x[7], fontsize=style.TICK_PT, ha="right", va="center", color=style.MUTED)
    arrow((-0.30, -1.25), (0.35, -1.25), style.INK, lw=1.0)
    ax.text(0.40, -1.25, "z, the axis of σ$^+$", fontsize=style.TICK_PT, ha="left", va="center")


def angle_figure(d):
    fig, axs = style.figure("two", 7.2, ncols=3)
    fig.subplots_adjust(left=0.075, right=0.99, bottom=0.155, top=0.72, wspace=0.12)
    ax, cx, bx = axs
    for q, rows_, title in ((ax, d["axis"]["rows"], "D1 line"), (cx, d["across"]["axis"], "D2 line")):
        for pair in [p for p in ("along", "across", "across, linear") if any(r["pair"] == p for r in rows_)]:
            rows = lowest(rows_, pair)
            q.plot([r["angle_deg"] for r in rows], [r["n_10ms"] for r in rows], lw=1.2, ms=4, label=NAMES[pair], **LOOK[pair])
        q.set(yscale="log", xlim=(0, 95), ylim=(1e-3, 0.1), xticks=range(0, 91, 30), xlabel="angle of the field (degrees)")
        q.text(0.04, 0.95, title, transform=q.transAxes, ha="left", va="top", fontsize=style.TICK_PT)
    ax.axhline(clock_axis(), color=style.INK, lw=style.FRAME_PT, ls=":", label="clock pair, optimum of chapter 7")
    ax.set_ylabel("⟨n⟩ after 10 ms")
    cx.set_yticklabels([])
    fig.legend(*ax.get_legend_handles_labels(), loc="upper left", bbox_to_anchor=(0.065, 1.0), ncol=1, frameon=False, fontsize=style.TEXT_MIN_PT, handlelength=1.8)
    rows = lowest(d["axis"]["rows"], "along") + [r for r in lowest(d["axis"]["rows"], "across") if r["angle_deg"] > 30]
    shades = (style.INK, style.OKABE_ITO["blue"], style.OKABE_ITO["sky_blue"], style.OKABE_ITO["orange"], style.OKABE_ITO["yellow"])
    for (g, name), color, marker in zip(SUBLEVELS, shades, "oDv^s"):
        bx.plot([r["angle_deg"] for r in rows], [max(r["ground"][g], 1e-5) for r in rows], color=color, marker=marker, ms=3.6, lw=1.0, label=name)
    bx.set(yscale="log", xlim=(0, 95), ylim=(1e-4, 2), xticks=range(0, 91, 30), xlabel="angle of the field (degrees)", ylabel="population after 10 ms")
    bx.text(0.96, 0.05, "D1 line", transform=bx.transAxes, ha="right", va="bottom", fontsize=style.TICK_PT)
    place = bx.get_position()
    bx.set_position([place.x0 + 0.045, place.y0, place.width - 0.045, place.height])
    fig.legend(*bx.get_legend_handles_labels(), loc="upper left", bbox_to_anchor=(0.70, 1.0), ncol=2, frameon=False, fontsize=style.TEXT_MIN_PT, columnspacing=1.4, handlelength=1.8)
    for a, letter, at in zip(axs, "abc", (-0.17, -0.05, -0.20)):
        style.panel(a, letter, x=at, y=1.04)
    figures.save(fig, IMAGES, "fig3_angle", [os.path.join(RESULTS, "axis.json"), os.path.join(RESULTS, "across.json")])


def clock_clouds(line="D1"):
    """the final clouds of the clock pair that this chapter compares with: without a pump, near zero field on the D1 line, and with the second tone on the EOM (chapter 13)"""
    rows = O.load(os.path.join(ROOT, "13_second_drive", "results"), "final.json")["lines"][line]["rows"]
    return {name: next(r for r in rows if r["name"] == key) for name, key in (("without a pump", "without the pump"), ("with a pump", "second tone on the EOM"))}


def by_field(rows):
    """the row of the lowest <n> at each field"""
    out = {}
    for r in rows:
        if r["B_G"] not in out or r["n_10ms"] < out[r["B_G"]]["n_10ms"]:
            out[r["B_G"]] = r
    return [out[b] for b in sorted(out)]


def cloud_points(d, pair):
    """(field, <n> between 7 and 10 ms, its standard error) of the clouds of the pair in the model of the final clouds"""
    q = d["final"]["pairs"][pair]
    rows = [(r["B_G"], r["n_window"], r["sem_window"]) for r in d["strength"]["pairs"][pair]] + [(q["x"][6], q["home"]["n_window"], q["home"]["sem_window"])]
    return sorted(rows)


def own_field_points(d, light):
    """(field, <n> between 7 and 10 ms, its standard error) of the clouds of the D2 pair with settings optimized at each field, in pure light ("pure") or at 10 dB ("10")"""
    return sorted((-float(b), q["n_window"], q["sem_window"]) for b, q in d["own_fields"]["pairs"]["D2 stretched"][light].items())


def field_figure(d):
    more = "own_fields" in d
    fig, axs = style.figure("two", 7.1 if more else 6.6, ncols=3 if more else 2, **(dict(gridspec_kw=dict(width_ratios=(1, 1.12, 0.92))) if more else {}))
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.155 if more else 0.165, top=0.83 if more else 0.91, wspace=0.36 if more else 0.24)
    ax, bx = axs[:2]
    rows = by_field(d["field"]["rows"])
    ax.plot([r["B_G"] for r in rows], [r["n_10ms"] for r in rows], lw=1.2, ms=4, **LOOK["along"])
    ax.axhline(clock_axis(), color=style.INK, lw=style.FRAME_PT, ls=":")
    ax.text(48, clock_axis() * 0.96, "clock pair", ha="right", va="top", fontsize=style.TICK_PT)
    ax.set(yscale="log", xlim=(-69, 54), ylim=(1e-3, 2e-2), xlabel="field along the axis of σ$^+$ (G)", ylabel="⟨n⟩ after 10 ms, on the axis")
    for pair, look in TOLERANCE.items():
        q, own = np.array(cloud_points(d, pair)), dict(look)
        if pair == "D2 along" and "weaker" in d:                       # optimized again at each field, with the scan at the settings of the final cloud behind it
            bx.plot(q[:, 0], q[:, 1], lw=0.9, ms=3.6, label="D2 line, settings of −%.0f G" % abs(d["final"]["pairs"][pair]["x"][6]), **dict(look, mfc="white", ls=style.DASHED))
            home = d["final"]["pairs"][pair]
            q = [(r["B_G"], r["n_window"], r["sem_window"]) for r in d["weaker"]["rows"]] + [(home["x"][6], home["home"]["n_window"], home["home"]["sem_window"])]
            if more:                                               # the lower of both searches at each field
                q = [min([v for v in q if abs(v[0] - b) < 0.5] + [w for w in own_field_points(d, "pure") if abs(w[0] - b) < 0.5], key=lambda v: v[1]) for b in sorted({round(v[0], 1) for v in q + own_field_points(d, "pure")})]
            q = np.array(sorted(q))
        bx.errorbar(q[:, 0], q[:, 1], yerr=q[:, 2], lw=1.2, ms=4, elinewidth=0.8, label="%s line" % run.LINE.get(pair, "D1"), **own)
    decimals(bx, 0.01, 0.02, 0.05, 0.1, 0.2)
    bx.set(xlim=(-69, 14), ylim=(5e-3 if more else 7e-3, 0.3), xlabel="field along the axis of σ$^+$ (G)", ylabel="⟨n⟩ from 7 to 10 ms, cloud")
    if more:
        fig.legend(*bx.get_legend_handles_labels(), loc="upper right", bbox_to_anchor=(0.99, 1.0), ncol=3, frameon=False, fontsize=style.TICK_PT, handlelength=2.0, columnspacing=1.4)
    else:
        bx.legend(loc="upper left", frameon=False, fontsize=style.TICK_PT, handlelength=2.0)
    if more:                                                       # the D2 line in impure light, with settings of its own at each field
        cx, clock = axs[2], {q["extinction_dB"]: q["n_window"] for q in d["own"]["pairs"]["D2 clock"]}
        q = np.array(own_field_points(d, "10"))
        cx.errorbar(q[:, 0], q[:, 1], yerr=q[:, 2], lw=1.2, ms=4, elinewidth=0.8, **TOLERANCE["D2 along"])
        cx.axhline(clock[10.0], color=style.INK, lw=style.FRAME_PT, ls=":")
        cx.text(-52, clock[10.0] * 1.06, "clock pair", ha="left", va="bottom", fontsize=style.TICK_PT)
        decimals(cx, 0.01, 0.02, 0.05, 0.1, 0.2)
        cx.set(xlim=(-54, -16), ylim=(5e-3, 0.3), xlabel="field along the axis of σ$^+$ (G)", ylabel="⟨n⟩, cloud at 10 dB")
    for a, letter in zip(axs, "abc"):
        style.panel(a, letter, y=1.02)
    figures.save(fig, IMAGES, "fig4_field", [os.path.join(RESULTS, n) for n in ("field.json", "strength.json", "weaker.json", "final.json", "own.json", "own_fields.json") if os.path.exists(os.path.join(RESULTS, n))])


def clouds_figure(d):
    """<n> of the final clouds against time, on the D1 line (a) and on the D2 line (b), for the stretched pairs and for the clock pair"""
    q, clock = d["final"]["pairs"], {l: clock_clouds(l) for l in ("D1", "D2")}
    open_ = lambda look: dict(look, mfc="white", ls=style.DASHED)
    rows = {"D1": [("stretched pair, near the fiber", LOOK["along"], "along"), ("second pair, best angle", LOOK["across"], "across"), ("second pair, near the normal", open_(LOOK["across"]), "normal")],
            "D2": [("stretched pair, near the fiber", dict(LOOK["along"]), "D2 along")]}
    fig, axs = style.figure("two", 7.6, ncols=2, sharey=True)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.145, top=0.80, wspace=0.07)
    handles = {}
    for ax, line, letter in zip(axs, ("D1", "D2"), "ab"):
        curves = [(name, look, q[pair]["home"]) for name, look, pair in rows[line] if pair in q]
        curves += [("clock pair, no pump", open_(LOOK["clock"]), clock[line]["without a pump"]), ("clock pair, second EOM tone", LOOK["clock"], clock[line]["with a pump"])]
        for name, look, r in curves:
            handles[name] = ax.errorbar(np.array(r["times_us"]) * 1e-3, r["n_t"], yerr=r["sem_t"], lw=1.2, ms=3.8, elinewidth=0.8, **look)
        ax.set(yscale="log", xlim=(0, 10.4), ylim=(6e-3, 4), xlabel="time (ms)")
        ax.set_title("%s line" % line, fontsize=style.LABEL_PT)
        style.panel(ax, letter, y=1.02)
    axs[0].set_ylabel("⟨n⟩ of the cloud")
    fig.legend(list(handles.values()), list(handles), loc="upper center", ncol=3, frameon=False, fontsize=style.TICK_PT, columnspacing=1.6, handlelength=2.2)
    figures.save(fig, IMAGES, "fig5_clouds", [os.path.join(RESULTS, "final.json")])


PURE_DB = 24.0                                                     # where Fig. 17.6c draws pure light


def at_dB(r):
    return PURE_DB if r["extinction_dB"] is None else r["extinction_dB"]


def worse(d, pair, line=True):
    """the clouds of a pair against the extinction ratio, each at the worse of the two phases, with the weak line of the D2 line or without it"""
    rows = [r for r in d["tolerance"]["pairs"][pair] if r["field_mG"] == 0 and r["angle_deg"] == 0 and r["R"] == 0.5] if line else [dict(d["second_line"]["rows"][0], extinction_dB=None)]
    rows = rows + [r for r in d.get("impure", dict(pairs={}))["pairs"].get(pair, []) if r["line"] == line]
    return [max((r for r in rows if at_dB(r) == x), key=lambda r: r["n_window"]) for x in sorted({at_dB(r) for r in rows}, reverse=True)]


def errors_figure(d):
    """the clouds of the pair along the fiber on both lines with every tone held: with an error of the magnitude (a) or of the angle (b) of the field, in light of a finite purity (c) and with less
    returned light (d), beside the clock pair on the D1 line without a pump (chapter 14) and with the second tone on the EOM (chapter 16)"""
    fig, axs = style.figure("two", 8.2, ncols=4, sharey=True)
    fig.subplots_adjust(left=0.075, right=0.985, bottom=0.14, top=0.735, wspace=0.10)
    handles, fractions = {}, (0.08, 0.25, 0.5)
    for pair, look in TOLERANCE.items():
        rows = d["tolerance"]["pairs"].get(pair)
        if rows is None:
            continue
        name = "stretched pair, %s line" % run.LINE.get(pair, "D1")
        still = lambda r, *free: all(r[k] == v for k, v in (("field_mG", 0), ("angle_deg", 0), ("extinction_dB", None), ("R", 0.5)) if k not in free)
        draw = lambda ax, t, q: ax.errorbar(t, [r["n_window"] for r in q], yerr=[r["sem_window"] for r in q], lw=1.2, ms=4, elinewidth=0.8, **look)
        for ax, key in ((axs[0], "field_mG"), (axs[1], "angle_deg")):
            q = sorted((r for r in rows if still(r, key)), key=lambda r: r[key])
            handles[name] = draw(ax, [r[key] for r in q], q)
        q = worse(d, pair)
        draw(axs[2], [at_dB(r) for r in q], q)
        q = [next(r for r in rows if r["R"] == R and still(r, "R")) for R in fractions]
        draw(axs[3], range(3), q)
    q = worse(d, "D2 along", line=False)
    if len(q) > 1:
        handles["the same without its weak line, in (c)"] = axs[2].errorbar([at_dB(r) for r in q], [r["n_window"] for r in q], yerr=[r["sem_window"] for r in q], elinewidth=0.8,
                                                                            **dict(TOLERANCE["D2 along"], ls=(0, (1.2, 1.4)), lw=1.2, marker="^", ms=4.6))
    open_ = lambda look: dict(look, mfc="white", ls=style.DASHED)
    light = os.path.join(ROOT, "16_light_powers", "results")
    clocks = (("D2 tone", "clock pair, second EOM tone, D2 line", open_(TOLERANCE["D2 along"]), "pump.json"), ("D1", "clock pair, no pump, D1 line", open_(LOOK["clock"]), "plain.json"))
    for cloud, name, look, file in clocks:                                   # at the settings for pure light and R = 0.5
        q = [r for r in O.load(os.path.join(ROOT, "14_polarization", "results"), file)["lines"][cloud] if r.get("power_step", 0) == 0]
        q = [next(r for r in q if r["extinction_dB"] == e) for e in (None, 20.0, 15.0, 10.0)]
        handles[name] = axs[2].errorbar([at_dB(r) for r in q], [r["n_window"] for r in q], yerr=[r["sem_window"] for r in q], lw=1.0, ms=4, elinewidth=0.8, **look)
        if os.path.exists(os.path.join(light, "light.json")) and cloud in O.load(light, "light.json")["clouds"]:
            at = {r["R"]: r["held"] for r in O.load(light, "light.json")["clouds"][cloud]}
            at[0.5] = clock_clouds(cloud[:2])["with a pump" if "tone" in cloud else "without a pump"]
            axs[3].errorbar(range(3), [at[R]["n_window"] for R in fractions], yerr=[at[R]["sem_window"] for R in fractions], lw=1.0, ms=4, elinewidth=0.8, **look)
    for case, name, look in (("D2 stretched", "stretched pair, D2 line, optimized at each ratio", TOLERANCE["D2 along"]), ("D2 clock", "clock pair, second EOM tone, optimized at each ratio", open_(TOLERANCE["D2 along"]))):
        q = sorted(d.get("own", dict(pairs={}))["pairs"].get(case, []), key=at_dB, reverse=True)
        if q:
            handles[name] = axs[2].errorbar([at_dB(r) for r in q], [r["n_window"] for r in q], yerr=[r["sem_window"] for r in q], elinewidth=0.8, **dict(look, marker="*", ms=7.0, ls=(0, (1.2, 1.4)), lw=1.0))
    decimals(axs[0], 0.01, 0.02, 0.05, 0.1, 0.2, 0.5)
    axs[0].set(ylim=(0.005, 0.8), xlabel="error of the field (mG)", ylabel="⟨n⟩ from 7 to 10 ms")
    axs[1].set(xlabel="error of the angle (°)")
    axs[2].set(xlim=(PURE_DB + 1, 9), xlabel="extinction ratio (dB)")
    axs[2].set_xticks([PURE_DB, 20, 15, 10], ["pure", "20", "15", "10"])
    axs[3].set(xlim=(-0.3, 2.3), xlabel="returned fraction R")
    axs[3].set_xticks(range(3), ["%g" % R for R in fractions])
    fig.legend(list(handles.values()), list(handles), loc="upper center", ncol=2, frameon=False, fontsize=style.TICK_PT, columnspacing=1.6, handlelength=2.2)
    for ax, letter in zip(axs, "abcd"):
        style.panel(ax, letter, x=0.02, y=1.02)
    figures.save(fig, IMAGES, "fig6_errors", [os.path.join(RESULTS, n) for n in ("tolerance.json", "impure.json", "own.json")])


def weak_figure(d):
    """<n> of one atom on the axis at fixed settings against a weak field, in the coherent and in the block model, with the fields at which the Zeeman splitting equals one and two
    axial frequencies"""
    fig, ax = style.figure("one", 6.2)
    fig.subplots_adjust(left=0.17, right=0.97, bottom=0.18, top=0.90)
    wz = trap.axial_frequency_kHz()
    for coherent, look, name in ((True, dict(color=LOOK["along"]["color"], lw=1.3), "every coherence"), (False, dict(color=style.MUTED, lw=1.1, ls=style.DASHED), "that of the pair alone")):
        rows = [r for r in d["weak"]["rows"] if r["coherent"] == coherent]
        ax.plot([r["B_G"] for r in rows], [r["n_10ms"] for r in rows], label=name, **look)
    for k in (1, 2):
        ax.axvline(k * wz / 700.0, color=style.LIGHT, lw=2.5, zorder=0)
        ax.text(k * wz / 700.0, 1.05, "ω$_z$" if k == 1 else "2ω$_z$", ha="center", va="bottom", fontsize=style.TICK_PT, transform=ax.get_xaxis_transform())
    ax.set(xscale="log", yscale="log", xlim=(0.09, 11), ylim=(2e-3, 3), xlabel="field (G)", ylabel="⟨n⟩ after 10 ms")
    ax.legend(loc="upper right", bbox_to_anchor=(1.02, 1.0), frameon=False, fontsize=style.TEXT_MIN_PT, handlelength=1.3, borderaxespad=0.0, handletextpad=0.5)
    figures.save(fig, IMAGES, "figA1_weak", [os.path.join(RESULTS, "weak.json")])


def purity_figure(d):
    """<n> of one atom on the axis against the extinction ratio of both beams, the band over the phases of the weak part"""
    fig, ax = style.figure("one", 6.4)
    fig.subplots_adjust(left=0.17, right=0.97, bottom=0.17, top=0.96)
    for pair, name in (("along", "|1,+1⟩, |2,+1⟩"), ("clock", "clock pair")):
        rows = [r for r in d["light"]["rows"] if r["pair"] == pair]
        db = sorted({r["extinction_dB"] for r in rows if r["extinction_dB"] is not None})
        band = np.array([[f(r["n_10ms"] for r in rows if r["extinction_dB"] == e) for f in (min, max)] for e in db])
        pure = next(r["n_10ms"] for r in rows if r["extinction_dB"] is None)
        ax.fill_between(db + [35.0], np.append(band[:, 0], pure), np.append(band[:, 1], pure), color=LOOK[pair]["color"], alpha=0.25, lw=0)
        ax.plot(db + [35.0], np.append(band.mean(axis=1), pure), lw=1.2, ms=4, label=name, **LOOK[pair])
    ax.set(yscale="log", xlim=(9, 36.5), ylim=(1e-3, 0.3), xlabel="extinction ratio (dB)", ylabel="⟨n⟩ after 10 ms")
    ax.set_xticks([10, 15, 20, 25, 30, 35], ["10", "15", "20", "25", "30", "pure"])
    ax.legend(loc="upper right", frameon=False, fontsize=style.TEXT_MIN_PT)
    figures.save(fig, IMAGES, "figA2_light", [os.path.join(RESULTS, "light.json")])


def lattice_figure(d):
    """the clouds of the pair on both lines against the power of each lattice beam, beside the clock pair with the second tone on the EOM (chapter 16), all at their settings for
    0.5 W, and on the D2 line with the settings optimized at each power"""
    fig, ax = style.figure("one", 7.4)
    fig.subplots_adjust(left=0.17, right=0.97, bottom=0.15, top=0.76)
    ax.set(xscale="log", yscale="log")
    draw = lambda rows, look, label: ax.errorbar([r[0] for r in rows], [r[1]["n_window"] for r in rows], yerr=[r[1]["sem_window"] for r in rows], lw=1.1, ms=4, elinewidth=0.8, label=label, **look)
    open_ = lambda look: dict(look, mfc="white", ls=style.DASHED)
    for pair, look in TOLERANCE.items():
        if pair in d["lattice"]["pairs"]:
            q, home, line = d["lattice"]["pairs"][pair], d["final"]["pairs"][pair]["home"], run.LINE.get(pair, "D1")
            draw(sorted([(r["power_W"], r["held"]) for r in q] + [(0.5, home)], key=lambda r: r[0]), open_(look), "stretched pair, %s line" % line)
            again = [(r["power_W"], r["searched"]) for r in q if "searched" in r]
            if again:
                draw(sorted(again + [(0.5, home)], key=lambda r: r[0]), look, "the same, settings optimized")
    power = O.load(os.path.join(ROOT, "16_light_powers", "results"), "power.json")["clouds"]["D2 tone"]
    draw(sorted([(r["power_W"], r["held"]) for r in power] + [(0.5, clock_clouds("D2")["with a pump"])], key=lambda r: r[0]), open_(LOOK["clock"]), "clock pair, D2 line")
    decimals(ax, 0.01, 0.02, 0.05, 0.1, 0.2, 0.5)
    ax.set(xlim=(0.22, 2.3), ylim=(0.006, 0.6), xlabel="power of each lattice beam (W)", ylabel="⟨n⟩ from 7 to 10 ms")
    ax.set_xticks((0.25, 0.5, 1.0, 2.0), ["0.25", "0.5", "1", "2"])
    ax.minorticks_off()
    fig.legend(*ax.get_legend_handles_labels(), loc="upper left", bbox_to_anchor=(0.15, 1.0), ncol=1, frameon=False, fontsize=style.TEXT_MIN_PT, handlelength=2.0, labelspacing=0.3)
    figures.save(fig, IMAGES, "figA3_lattice", [os.path.join(RESULTS, n) for n in ("lattice.json", "final.json")])


def models_figure(d):
    """<n> of the block model over that of the model with every coherence, for each search on the axis, and the clouds of both models at the same settings"""
    fig, ax = style.figure("one", 6.4)
    fig.subplots_adjust(left=0.17, right=0.97, bottom=0.17, top=0.96)
    rows = d["axis"]["rows"] + (d["field"]["rows"] if "field" in d else [])
    for pair in ("along", "across", "across, linear", "clock"):
        q = [r for r in rows if r["pair"] == pair and r["n_10ms"] < 0.3]
        if q:
            ax.plot([r["n_10ms"] for r in q], [r["block"] / r["n_10ms"] for r in q], ls="none", ms=3.4, mfc="none", mew=0.9, label=dict(NAMES, clock="clock pair")[pair].split(", c")[0],
                    **{k: v for k, v in LOOK[pair].items()})
    ax.axhline(1.0, color=style.MUTED, lw=0.8, ls=":")
    ax.set(xscale="log", xlim=(1e-3, 0.3), ylim=(0.3, 2.4), xlabel="⟨n⟩ on the axis with every coherence", ylabel="block model over it")
    ax.legend(loc="upper left", frameon=False, fontsize=style.TEXT_MIN_PT, handlelength=1.0)
    figures.save(fig, IMAGES, "figV1_models", [os.path.join(RESULTS, n + ".json") for n in ("axis", "field") if n in d])


FIGURES = dict(scheme=scheme_figure, geometry=geometry_figure, axis=angle_figure, strength=field_figure, final=clouds_figure, tolerance=errors_figure, weak=weak_figure, light=purity_figure, lattice=lattice_figure, models=models_figure)


# the numbers and tables of the pages ------------------------------------------------------------------------------------------------------------
pm = lambda v, e: "(%.1f ± %.1f) × 10⁻²" % (100 * v, 100 * e) if v < 0.0995 else "%.2f ± %.2f" % (v, e)
two = pages.two_figures


def page_values(d):
    """the numbers that the pages quote"""
    from core import d1
    x = d["final"]["pairs"]["along"]["x"]
    p = ST.StretchedProblem("along")
    p.lower[6] = -100.0
    s = p.settings(x)
    S = p.tilted(s.B_G, s.tilt).S
    along, clock = d["final"]["pairs"]["along"], clock_clouds()
    home = along["home"]
    at = lambda pair, angle: next(r for r in lowest(d["axis"]["rows"], pair) if r["angle_deg"] == angle)["n_10ms"]
    v = dict(field="%.0f" % abs(x[6]), angle="%.0f" % x[7], field_axial="%.0f" % abs(x[6] * np.cos(np.deg2rad(x[7]))), field_across="%.0f" % abs(x[6] * np.sin(np.deg2rad(x[7]))), delta="%.0f" % 10 ** x[0], f_A="%.1f" % (1e-3 * abs(x[4])), n_along=pm(home["n_10ms"], home["sem"]),
             n_along_window=two(home["n_window"]), gain_pump="%.1f" % (clock["with a pump"]["n_window"] / home["n_window"]), gain_plain="%.1f" % (clock["without a pump"]["n_window"] / home["n_window"]),
             pi_share="%.1f" % (100 * ST.fractions((1.0, 0.0), s.tilt)[2]), zeeman_step="%.0f" % abs(S.Eg[S.g[(2, 2)]] - S.Eg[S.g[(2, 1)]]),
             across_30=pages.nval(at("across", 30.0)), across_80=pages.nval(at("across", 80.0)), across_90=pages.nval(at("across, linear", 90.0)),
             home_share="%.0f" % (100 * home["share_home"]), p0_along="%.0f" % (100 * home["P0"]), lost_along="%.1f" % (100 * home["lost_10ms"]), photons_along="%.0f" % home["photons"],
             lost_clock="%.1f" % (100 * clock["with a pump"]["lost_10ms"]), photons_clock="%.0f" % clock["with a pump"]["photons"], n_even=two(along["even"]["n_window"]),
             raman_along="%.1f" % (lambda q: q["nbar_R"] / q["nbar"])(d["reading"]["pairs"]["along"]), slope="%.2f" % (1e3 * abs((lambda a, b: (a((2, 1)) - a((1, 1))) - (b((2, 1)) - b((1, 1))))(*[
                 (lambda T: lambda g: T.Eg[T.g[g]])(d1.Structure(B, trap.depth_MHz())) for B in (3.001, 2.999)])) / 2))
    clear = {r["B_G"]: r for r in by_field(d["field"]["rows"])}
    v.update(axis_50=pages.nval(clear[-50.0]["n_10ms"]), axis_p50=pages.nval(clear[50.0]["n_10ms"]), axis_3=pages.nval(clear[-3.0]["n_10ms"]), clock_axis=pages.nval(clock_axis()))
    for pair, tag in (("along", "cloud"), ("D2 along", "cloud_D2")):
        for r in d.get("strength", {}).get("pairs", {}).get(pair, []):
            k = "%s_%s%g" % (tag, "p" if r["B_G"] > 0 else "", abs(r["B_G"]))
            v.update({k: two(r["n_window"]), k + "_22": "%.0f" % (100 * r["ground"]["2,+2"]), k + "_photons": "%.0f" % r["photons"]})
    for pair in ("across", "normal"):
        if pair in d["final"]["pairs"]:
            q = d["final"]["pairs"][pair]
            v.update({"n_" + pair: two(q["home"]["n_window"]), pair + "_angle": "%.0f" % q["x"][7]})
    at_3ms = lambda q: float(np.interp(3e3, q["times_us"], q["n_t"]))
    v.update(n_3ms=two(at_3ms(home)), n_3ms_clock=two(at_3ms(clock["without a pump"])), n_along_window_pm=pm(home["n_window"], home["sem_window"]))
    if "D2 along" in d["final"]["pairs"]:
        q, design = d["final"]["pairs"]["D2 along"], clock_clouds("D2")["with a pump"]
        v.update(Delta_D2="%.0f" % 10 ** q["x"][0], n_D2_along=pm(q["home"]["n_10ms"], q["home"]["sem"]), n_D2_window=two(q["home"]["n_window"]), gain_D2="%.1f" % (design["n_window"] / q["home"]["n_window"]),
                 field_D2="%.0f" % abs(q["x"][6]), angle_D2="%.0f" % q["x"][7], home_D2="%.0f" % (100 * q["home"]["share_home"]), lost_D2="%.1f" % (100 * q["home"]["lost_10ms"]),
                 photons_D2="%.0f" % q["home"]["photons"], n_D2_3ms=two(at_3ms(q["home"])), raman_D2="%.1f" % (lambda r: r["nbar_R"] / r["nbar"])(d["reading"]["pairs"]["D2 along"]),
                 coil_turns="%.0f" % float("%.2g" % (1e-4 * abs(q["x"][6]) * 0.1 / (0.8 ** 1.5 * 4e-7 * np.pi))))        # of a Helmholtz pair of 10 cm radius
    if "light" in d:
        rows = d["light"]["rows"]
        for pair in ("along", "clock"):
            pure = next(r["n_10ms"] for r in rows if r["pair"] == pair and r["extinction_dB"] is None)
            v.update({"axis_pure_" + pair: pages.nval(pure), "axis_20_" + pair: two(max(r["n_10ms"] for r in rows if r["pair"] == pair and r["extinction_dB"] == 20.0))})
    if "second_line" in d:
        q, (bare, full) = d["second_line"], d["second_line"]["rows"]
        p2 = ST.StretchedProblem("along", "D2", pump=run.PUMP["D2 along"])
        t = {k.name: k.rabi0_MHz for k in p2.settings(q["x"]).fixed}
        v.update(line_power=pages.sci((t["dark-state pump"] / t["control"]) ** 2, 0), trapped_share="%.1f" % (100 * bare["ground"]["1,-1"]), trapped_n=two(bare["n_ground"]["1,-1"]),
                 n_no_line="%.3f ± %.3f" % (bare["n_window"], bare["sem_window"]), n_with_line="%.3f ± %.3f" % (full["n_window"], full["sem_window"]))
    if "impure" in d:
        bare = [r for r in d["impure"]["pairs"]["D2 along"] if not r["line"]]
        both = lambda rows, key="n_window", f=two: "%s to %s" % (f(min(r[key] for r in rows)), f(max(r[key] for r in rows)))
        of = lambda pair, dB: [r for r in d["impure"]["pairs"][pair] if r["line"] and r["extinction_dB"] == dB]
        clock = next(r["n_window"] for r in O.load(os.path.join(ROOT, "14_polarization", "results"), "pump.json")["lines"]["D2 tone"] if r["power_step"] == 0 and r["extinction_dB"] == 15.0)
        v.update(bare_20=both([r for r in bare if r["extinction_dB"] == 20.0]), bare_15=both([r for r in bare if r["extinction_dB"] == 15.0]), same_dB="%.0f" % pages.same_purity_dB(os.path.dirname(ROOT)),
                 collected_20=both([r for r in bare if r["extinction_dB"] == 20.0], "trapped", lambda x: "%.0f" % (100 * x)), line_15=both(of("D2 along", 15.0)), D1_15=both(of("along", 15.0)), clock_15=two(clock))
    if "own" in d and "D2 along" in d["final"]["pairs"]:          # the clock pair of the D2 line with its settings optimized alike, over this pair in 29 and in 50 G
        pure = {k: next(r["n_window"] for r in d["own"]["pairs"][k] if r["extinction_dB"] is None) for k in ("D2 clock", "D2 stretched")}
        v.update(alike_D2="%.1f" % (pure["D2 clock"] / d["final"]["pairs"]["D2 along"]["home"]["n_window"]))
    if "own_even" in d:                                           # from an even spread over the ground sublevels
        q = d["own_even"]["pairs"]["D2 stretched"]
        v.update(own_even_10=two(q["10"]["n_window"]), own_even_pure=two(q["pure"]["n_window"]),
                 own_line_off="%.1f" % abs(q["near"]["line_10"]), own_20="%.0f" % abs(q["near"]["control_20"]), own_probe="%.0f" % max(abs(b) for b in q["near"]["probe"]))
    if "own_weaker" in d:                                         # the clouds in weaker fields
        v.update({"own_at_%s" % f: two(r["n_window"]) for f, r in d["own_weaker"]["pairs"]["D2 stretched"]["fields"].items()})
    if "own_fields" in d:                                         # settings optimized at each field
        for light, tag in (("pure", "own_f_"), ("10", "own_f10_")):
            v.update({tag + b: two(q["n_window"]) for b, q in d["own_fields"]["pairs"]["D2 stretched"][light].items()})
        v["own_f10_gain"] = "%.0f" % (next(q["n_window"] for q in d["own"]["pairs"]["D2 clock"] if q["extinction_dB"] == 10.0) / d["own_fields"]["pairs"]["D2 stretched"]["10"]["30"]["n_window"])
    if "own_off" in d:                                            # without |2,+2> -> |2',+2>
        q = d["own_off"]["pairs"]["D2 stretched"]
        v.update(own_off=two(q["n_window"]), own_rates=two(q["rates"]), own_off_line=two(q["without_line"]), own_far="%.1f" % abs(q["detuning_MHz"]), own_far_pure="%.0f" % abs(q["detuning_pure_MHz"]))
    if "own_levels" in d:                                         # the same cloud with 16 and 24 axial levels
        v.update({"own_levels_" + n: pages.pm(q["n_window"], q["sem_window"]) for n, q in d["own_levels"]["levels"].items()})
    if "own_moves" in d:                                          # the largest <n> with one setting moved, over the two phases
        worst = lambda *parameters: two(max(np.mean(q["phases"]) for q in d["own_moves"]["pairs"]["D2 stretched"] if q["parameter"] in parameters))
        v.update(own_moved=worst("power", "probe", "angle", "laser"), own_weak=worst("weak"))
    for case, k in (("D2 stretched", "own_pair"), ("D2 clock", "own_clock")):
        for r in d.get("own", dict(pairs={}))["pairs"].get(case, []):
            v["%s_%s" % (k, run.said(r["extinction_dB"]))] = two(r["n_window"])
            if case == "D2 stretched" and r["extinction_dB"] == 10.0:
                v.update(own_field="%.0f" % abs(r["y"][4]), own_angle="%.0f" % r["y"][5], own_line="%.0f" % r["y"][6], own_turns="%.0f" % float("%.2g" % (1e-4 * abs(r["y"][4]) * 0.1 / (0.8 ** 1.5 * 4e-7 * np.pi))), own_error=two(max([e["n_window"] for e in r.get("errors", [])] or [r["n_window"]])),
                         own_phases="%s to %s" % tuple(two(f([e["n_window"] for e in r.get("further_phases", [])] + r["phases"])) for f in (min, max)))
    if "own" in d:                                                # how much lower the further searches of chapter 14 end
        alike = overview.alike(os.path.dirname(ROOT))
        v["own_further"] = "%.0f" % (100 * (1 - min(alike[case + ", EOM"][r["extinction_dB"]]["n_window"] / r["n_window"] for case in ("D2 stretched", "D2 clock") for r in d["own"]["pairs"][case])))
    estimates = os.path.join(os.path.dirname(ROOT), "images", "estimates.json")
    if os.path.exists(estimates):
        v["vector_mG"] = "%.1f" % O.load(os.path.dirname(estimates), "estimates.json")["vector_mG"]
    for pair, (two_us, one_us) in (d["step"]["pairs"] if "step" in d else {}).items():                       # the final clouds with half the time step
        change, sem = 100 * (one_us["n_window"] / two_us["n_window"] - 1), 100 * np.hypot(one_us["sem_window"], two_us["sem_window"]) / two_us["n_window"]
        v.update({"step_" + pair.replace(" ", "_"): "%s ± %.0f" % (pages.signed(change, 0), sem), "step_count_" + pair.replace(" ", "_"): "{:,}".format(two_us["atoms"])})
    if "numerics" in d:
        q = d["numerics"]["rows"]
        change = lambda r: "%s" % pages.signed(100 * (r["n_window"] / q[0]["n_window"] - 1), 0)
        v.update(num_levels="less than 1" if abs(q[2]["n_window"] / q[0]["n_window"] - 1) < 0.005 else change(q[2]), num_nodes=change(q[3]), num_count="{:,}".format(run.FINAL_COUNT["D1"]), num_sem="%.0f" % (100 * np.hypot(q[1]["sem_window"], q[0]["sem_window"]) / q[0]["n_window"]))
    if "plane" in d:
        pair = lambda q: "%.3f ± %.3f" % (q["n_window"], q["sem_window"])
        v.update(plane_across=pair(d["plane"]["across"]), plane_in=pair(d["final"]["pairs"]["D2 along"]["home"]))
    if "across" in d:
        q, test = d["across"], {(t["line"], t["without"]): t["n_10ms"] for t in d["across"]["test"]}
        cloud, x = q["pairs"]["across, linear"], q["pairs"]["across, linear"]["x"]
        v.update(across_90_D2=pages.nval(test["D2", False]), across_90_off=pages.nval(test["D1", True]), n_across_D2=two(cloud["n_window"]), field_across_D2="%.0f" % abs(x[6]),
                 angle_across_D2="%.0f" % x[7], lost_across_D2="%.1f" % (100 * cloud["lost_10ms"]))
        if not (test["D1", True] < 0.5 * test["D1", False] and test["D2", True] > 0.8 * test["D2", False]):
            raise ValueError("the page states that the sigma- part of the probe limits the D1 line alone")
    if "weaker" in d:
        for r in d["weaker"]["rows"]:
            v.update({"weaker_%g" % abs(r["B_G"]): two(r["n_window"]), "Delta_D2_%g" % abs(r["B_G"]): "%.0f" % 10 ** r["x"][0]})
    if "lattice" in d:
        there = os.path.join(ROOT, "16_light_powers", "results")
        v["clock_1W"] = two(next(r for r in O.load(there, "power.json")["clouds"]["D2 tone"] if r["power_W"] == 1.0)["held"]["n_window"])
        v["clock_1W_searched"] = two(O.load(there, "whole.json")["cloud"]["n_window"])
        for pair, tag in (("along", "D1"), ("D2 along", "D2")):
            for r in d["lattice"]["pairs"].get(pair, []):
                k = "%s_%gW" % (tag, r["power_W"])
                v.update({"held_" + k: two(r["held"]["n_window"]), "lost_" + k: "%.1f" % (100 * r["held"]["lost_10ms"])})
                if "searched" in r:
                    v["n_" + k] = two(r["searched"]["n_window"])
    rows = d["tolerance"]["pairs"]["along"]
    n0 = next(r for r in rows if r["field_mG"] == 0 and r["angle_deg"] == 0 and r["extinction_dB"] is None and r["R"] == 0.5)["n_window"]
    at_R = lambda R: next(r for r in rows if r["R"] == R and r["extinction_dB"] is None and r["field_mG"] == 0 and r["angle_deg"] == 0)["n_window"]
    v.update(D1_R008=two(at_R(0.08)), rise_R008="%.0f" % (100 * (at_R(0.08) / n0 - 1)), rise_R025="%.0f" % (100 * (at_R(0.25) / n0 - 1)))
    rise = lambda pick: max(100 * (r["n_window"] / n0 - 1) for r in rows if pick(r))
    v.update(D1_20mG=two(max(r["n_window"] for r in rows if r["field_mG"] != 0)), err_mG="%.0f" % max(run.FIELD_ERRORS_MG), err_field="%.0f" % rise(lambda r: r["field_mG"] != 0), err_field_10="%.0f" % rise(lambda r: abs(r["field_mG"]) == 10),
             err_deg="%.0f" % max(run.ANGLE_ERRORS_DEG), err_angle="%.0f" % rise(lambda r: r["angle_deg"] != 0),
             n_20dB=two(max(r["n_window"] for r in rows if r["extinction_dB"] == 20.0)), n_10dB=two(max(r["n_window"] for r in rows if r["extinction_dB"] == 10.0)))
    if "D2 along" in d["tolerance"]["pairs"]:
        q = d["tolerance"]["pairs"]["D2 along"]
        one = lambda **want: next(r for r in q if all(r[k] == want.get(k, v) for k, v in (("field_mG", 0), ("angle_deg", 0), ("extinction_dB", None), ("R", 0.5))))["n_window"]
        if not (max(one(field_mG=e) for e in (-20, -10, 0, 10)) < 0.02 and max(one(angle_deg=a) / one() for a in run.ANGLE_ERRORS_DEG) < 1.3):
            raise ValueError("the page states <n> below 0.02 between -20 and +10 mG, and that the angle may err by 4 degrees")
        v.update(D2_p20=two(one(field_mG=20)), D2_R008=two(one(R=0.08)), n_20dB_D2=two(max(r["n_window"] for r in q if r["extinction_dB"] == 20.0)),
                 uniform=pages.sci(1e-3 * 10 / abs(d["final"]["pairs"]["D2 along"]["x"][6]), 0))
        if round(float(np.log(abs(d["final"]["pairs"]["D2 along"]["x"][6]) / 1e-2))) != 8:
            raise ValueError("Eq. (17.1) states a settling time of 8 time constants")
    light = os.path.join(ROOT, "16_light_powers", "results")
    if os.path.exists(os.path.join(light, "light.json")):
        r = next(r for r in O.load(light, "light.json")["clouds"]["D2 tone"] if r["R"] == 0.08)
        every = next(q for q in O.load(light, "returned.json")["rows"] if (q["name"], q["R"], q["held"]) == ("D2 clock, EOM", 0.08, False))
        v.update(clock_R008=two(r["held"]["n_window"]), clock_R008_searched=two(every["n_window"]))
    impure = pages.polarization_values(os.path.dirname(ROOT)).get("pol_n_d2_tone_20")                    # the design of chapter 13 at 20 dB (chapter 14)
    if impure and "n_20dB_D2" in v:
        v.update(clock_20dB_D2=impure, gain_20dB_D2="%.1f" % (float(impure) / float(v["n_20dB_D2"])))
    v.update({k: q for k, q in pages.alike_content(os.path.dirname(os.path.dirname(HERE))).items() if k in ("eq_ratio_pure", "eq_d2_stretched_eom_10", "eq_d2_clock_eom_10")})          # the common search (chapter 14)
    return v


def settings_block(d):
    """Table 17.1: the settings of the final clouds"""
    names = {"along": "stretched pair, D1", "D2 along": "stretched pair, D2", "across": "second pair, best angle", "normal": "second pair, near the normal"}
    pairs_ = [k for k in run.PAIRS if k in d["final"]["pairs"]]
    q = {k: d["final"]["pairs"][k]["x"] for k in pairs_}
    line = lambda name, f: "| %s | %s |" % (name, " | ".join(minus(f(q[k])) for k in pairs_))
    return "\n".join(["| Setting | %s |" % " | ".join(names[k] for k in pairs_), "|---" * (1 + len(pairs_)) + "|",
                      line("magnetic field B along the axis of σ⁺", lambda x: "%.1f G" % x[6]), line("angle of the field from the fiber", lambda x: "%.0f°" % x[7]),
                      line("detuning of the pair Δ/2π", lambda x: "%.0f MHz" % 10 ** x[0]), line("probe ratio Ω_p/Ω_c", lambda x: "%.3f" % 10 ** x[1]),
                      line("offset of the narrow resonance ε/2π", lambda x: "%+.0f kHz" % x[2]), line("two-photon detuning δ_eff/2π", lambda x: "%+.0f kHz" % x[3]),
                      line("shift of the returned light f_A", lambda x: "%.0f MHz" % x[4])])


def own_block(d):
    """the settings of both pairs of the D2 line optimized for each extinction ratio, with their clouds"""
    q = d.get("own", dict(pairs={}))["pairs"]
    if not {"D2 stretched", "D2 clock"} <= set(q):
        return ""
    order = (None, 20.0, 15.0, 10.0)
    row = lambda case, dB: next(r for r in q[case] if r["extinction_dB"] == dB)
    sign = lambda x, f="%+.0f": minus(f % x)
    lines = ["| Setting | " + " | ".join("%s, %s" % (said, "pure" if dB is None else "%g dB" % dB) for said in ("stretched", "clock") for dB in order) + " |", "|---" * 9 + "|"]
    of = lambda f: [f(row("D2 stretched", dB)) for dB in order] + [f(row("D2 clock", dB)) for dB in order]
    clock = lambda r: len(r["y"]) == 8 and abs(r["y"][5]) < 5 and abs(r["y"][4]) > 60          # the fifth setting of the clock pair is f_A
    each = (("magnetic field (G)", lambda r: minus("%.1f" % (r["y"][5] if clock(r) else r["y"][4]))), ("angle of the field (°)", lambda r: "0" if clock(r) else "%.0f" % r["y"][5]), ("Δ/2π (MHz)", lambda r: "%.0f" % 10 ** r["y"][0]),
            ("Ω_p/Ω_c", lambda r: "%.3f" % 10 ** r["y"][1]), ("ε/2π (kHz)", lambda r: sign(r["y"][2])), ("δ_eff/2π (kHz)", lambda r: sign(r["y"][3])), ("shift of the returned light f_A (MHz)", lambda r: sign(r["y"][4] if clock(r) else run.AOM_MHZ)),
            ("second drive, detuning (MHz)", lambda r: sign(r["y"][6])),
            ("second drive, reduced Rabi frequency (MHz)", lambda r: "%.2f" % 10 ** r["y"][7]), ("⟨n⟩ of the cloud", lambda r: "%.4f ± %.4f" % (r["n_window"], r["sem_window"])))
    return "\n".join(lines + ["| " + " | ".join([said] + of(f)) + " |" for said, f in each])


def page_content():
    d = load("axis", "field", "weak", "light", "search", "final", "tolerance", "second_line", "impure", "numerics", "clouds", "strength", "weaker", "lattice", "plane", "reading", "across", "step", "own", "own_moves", "own_levels", "own_off", "own_fields", "own_even", "own_weaker")
    values, blocks = page_values(d), dict(settings=settings_block(d), own=own_block(d))
    contents = lambda page: pages.contents_block(os.path.join(HERE, page))
    return pages.restrict(HERE, {"README.md": (dict(nav=pages.nav_block(HERE, "README.md")), values),
                                 "APPENDIX.md": (dict(nav=pages.nav_block(HERE, "APPENDIX.md"), contents=contents("APPENDIX.md"), **blocks), values),
                                 "VALIDATION.md": (dict(nav=pages.nav_block(HERE, "VALIDATION.md"), contents=contents("VALIDATION.md")), values)})


if __name__ == "__main__":
    d = load("axis", "field", "weak", "light", "search", "final", "tolerance", "second_line", "impure", "numerics", "clouds", "strength", "weaker", "lattice", "plane", "reading", "across", "step", "own", "own_moves", "own_levels", "own_off", "own_fields", "own_even", "own_weaker")
    for key, draw in FIGURES.items():
        if key in dict(d, geometry=0, scheme=0, models=0) and (not sys.argv[1:] or key in sys.argv[1:]):
            draw(d)
    if not sys.argv[1:]:
        pages.sync_all(HERE, page_content())
