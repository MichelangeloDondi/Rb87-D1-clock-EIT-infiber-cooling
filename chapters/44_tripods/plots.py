"""The figures of chapter 44 and the generated numbers of its pages.

Fig. 44.1 (images/fig1_scheme.png): the light of the clock pair of the D1 line with a second control.
Fig. 44.2 (images/fig2_dark_points.png): the excitation by a weak probe with one control and with two, and <n> of an atom at rest against the share of the second control, for a four-level atom and for 87Rb.
Fig. 44.3 (images/fig3_detuning.png): <n> against the detuning for an atom at rest and for the moving cloud, with each further tone.
Fig. 44.4 (images/fig4_across.png): the rate of cooling across the core for any axial frequency, with one control, with two and with a second probe.
Fig. 44.5 (images/fig5_one_more.png): <n> of the clock pair with one more tone used in three ways, and its estimate against an error of the field."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, HERE)
import numpy as np                                                 # noqa: E402
from core import curves, figures, free as F, optimize as O, pages, style, trap, tripod as T          # noqa: E402
import run                                                         # noqa: E402

IMAGES, RESULTS = os.path.join(HERE, "images"), os.path.join(HERE, "results")
FILES = ("theory", "share", "paths", "rest", "moving", "wide", "clouds", "hot", "across", "field", "several")
C, line = style.OKABE_ITO, style.plt.Line2D
LOOK = {"one": (C["blue"], "o", "-", "one control and one probe"), "upper": (C["vermilion"], "s", style.DASHED, "a second control"), "probes": (C["bluish_green"], "D", "-.", "a second probe")}
SHOWN = (80.0, 0.25)                                               # the detuning (MHz) and the share of the second control in Figs. 44.1 and 44.2a
two = pages.plain


def path(*names):
    return [os.path.join(RESULTS, n + ".json") for n in names]


def other(name):
    """a result of chapter 34"""
    folder = os.path.join(os.path.dirname(HERE), "34_cooling_channels", "results")
    return O.load(folder, name + ".json") if os.path.exists(os.path.join(folder, name + ".json")) else None


def load():
    return {n: O.load(RESULTS, n + ".json") for n in FILES if os.path.exists(os.path.join(RESULTS, n + ".json"))}


def row(rows, **q):
    return next(r for r in rows if all(r[k] == v for k, v in q.items()))


def scheme_figure(d):
    """the light with a second control on the D1 line, whose dark point lies on the blue sideband"""
    style.setup()
    fig = style.plt.figure(figsize=(style.WIDTH_CM["one"] * style.CM, 12.6 * style.CM))
    ax = fig.add_axes([0.03, 0.09, 0.66, 0.68])
    figures.free_scheme(ax, F.FreeProblem(F.clock(2, ("upper",)), "D1"), row(d["share"]["rows"], MHz=SHOWN[0], share=SHOWN[1])["x"])
    names = (("control", "control, +z", "-"), ("second control", "second control, +z", "-"), ("probe", "probe, −z", style.DASHED), ("dark-state pump", "pump on F = 1, +z", "-"), ("F = 2 repumper", "repumper on F = 2, −z", style.DASHED))
    fig.legend([line([], [], color=style.COLOR[n], ls=ls, lw=1.2) for n, _, ls in names], [t for _, t, _ in names], loc="upper center", ncol=2, frameon=False, fontsize=style.TEXT_MIN_PT, handlelength=2.2)
    figures.save(fig, IMAGES, "fig1_scheme", path("share"))


def dark_points_figure(d):
    fig, (ax, bx) = style.figure("two", 7.4, ncols=2)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.15, top=0.80, wspace=0.26)
    wz, (MHz, g) = 1e-3 * trap.axial_frequency_kHz(), SHOWN
    x = np.linspace(-0.55, 0.55, 4001)
    for part, color, ls in ((0.0, C["blue"], style.DASHED), (g, C["vermilion"], "-")):
        ax.plot(1e3 * x, T.excitation(x, MHz, T.rabi(MHz, (1 - part) * wz), T.rabi(MHz, 2 * part * wz) if part else 0.0, -wz), color=color, ls=ls, lw=1.4)
    for v, said in ((-wz, "blue\nsideband"), (0.0, "carrier"), (wz, "red\nsideband")):
        ax.axvline(1e3 * v, color=style.LIGHT, lw=0.8, zorder=0)
        ax.text(1e3 * v, 1.02, said, transform=ax.get_xaxis_transform(), ha="center", va="bottom", fontsize=style.TEXT_MIN_PT, color=style.MUTED)
    ax.set(yscale="log", ylim=(1e-8, 3), xlim=(-550, 550), xlabel="two-photon detuning (kHz)", ylabel="excitation over that on resonance")
    bx.set(yscale="log", xlim=(-0.03, 0.83), xlabel="share of the light shift from the second control", ylabel="⟨n⟩ of an atom at rest")
    for v, ls, mfc in ((40.0, style.DASHED, "white"), (80.0, "-", None)):
        q = [r for r in d["share"]["rows"] if r["MHz"] == v]
        for key, color, m in (("rubidium", C["vermilion"], "s"), ("four", C["blue"], "o")):
            curves.draw(bx, [r["share"] for r in q], [r[key] for r in q], color=color, ls=ls, marker=m, ms=4.4, lw=1.3, mfc=mfc)
    fig.legend([line([], [], color=C["blue"], ls=style.DASHED, lw=1.4), line([], [], color=C["vermilion"], lw=1.4)], ["one control", "with a second control"], loc="upper left", bbox_to_anchor=(0.08, 1.0), ncol=2, frameon=False, fontsize=style.TEXT_MIN_PT)
    fig.legend([line([], [], color=C["vermilion"], marker="s", ms=4.4, lw=1.3), line([], [], color=C["blue"], marker="o", ms=4.4, lw=1.3), line([], [], color=style.MUTED, lw=1.3), line([], [], color=style.MUTED, ls=style.DASHED, lw=1.3)],
               ["⁸⁷Rb, D1 line", "four-level atom", "Δ/2π = 80 MHz", "Δ/2π = 40 MHz"], loc="upper right", bbox_to_anchor=(0.995, 1.0), ncol=2, frameon=False, fontsize=style.TEXT_MIN_PT)
    for a, letter in ((ax, "a"), (bx, "b")):
        style.panel(a, letter, x=-0.02, y=1.03)
    figures.save(fig, IMAGES, "fig2_dark_points", path("share"))


def detuning_figure(d):
    fig, axs = style.figure("two", 6.4, ncols=2, sharey=True)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.175, top=0.85, wspace=0.08)
    for ax, rows, said in ((axs[0], d["rest"]["rows"], "atom at rest on the axis"), (axs[1], d["moving"]["rows"], "moving cloud")):
        ax.set(xscale="log", yscale="log", xlabel="detuning Δ/2π of the pair (MHz)")
        for kind, (color, m, ls, name) in LOOK.items():
            q = [r for r in rows if (r["line"], r["kind"]) == ("D1", kind)]
            curves.draw(ax, [r["MHz"] for r in q], [r["n"] for r in q], color=color, marker=m, ls=ls, ms=4.6, lw=1.4, label=name if ax is axs[0] else None)
        ax.set_title(said, fontsize=style.LABEL_PT, pad=5)
        ticks = [10, 20, 40, 80, 160, 320] if ax is axs[0] else [20, 40, 80, 160]
        ax.set_xticks(ticks, ["%d" % t for t in ticks])
        ax.xaxis.set_minor_locator(style.plt.NullLocator())
    axs[0].set_ylabel("⟨n⟩, estimate")
    axs[0].set_yticks([0.001, 0.002, 0.005, 0.01, 0.02], ["0.001", "0.002", "0.005", "0.01", "0.02"])
    fig.legend(*axs[0].get_legend_handles_labels(), loc="upper center", ncol=3, frameon=False, fontsize=style.TEXT_MIN_PT)
    for a, letter in zip(axs, "ab"):
        style.panel(a, letter, x=0.0, y=1.03)
    figures.save(fig, IMAGES, "fig3_detuning", path("rest", "moving"))


ACROSS = (("one", "one control", C["blue"], "-"), ("upper", "a second control", C["vermilion"], style.DASHED), ("probes", "a second probe", C["bluish_green"], (0, (5, 1.5, 1, 1.5))))


def across_figure(d):
    """(a) to (c) the rate of cooling at every distance from the axis for any axial frequency, with that of the site as a line, and (d) the rate at this frequency"""
    from matplotlib.colors import LogNorm
    q = d["across"]
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, 10.8 * style.CM))
    style.setup()
    r, f, rows = np.array(q["r_um"]), np.array(q["kHz"]), {x["kind"]: x for x in q["rows"] if x["line"] == "D1"}
    axs = [fig.add_axes([0.075 + 0.285 * k, 0.575, 0.262, 0.35]) for k in range(3)]
    for ax, (kind, name, _, _) in zip(axs, ACROSS):
        mesh = ax.pcolormesh(r, f, np.maximum(np.array(rows[kind]["rate"]).T, 1e-3), norm=LogNorm(0.3, 60), cmap="cividis", shading="gouraud", rasterized=True)
        ax.plot(r, q["sideband_kHz"], color="white", lw=1.6)
        ax.plot(r, q["sideband_kHz"], color=style.INK, lw=0.7)
        found = [b for b in rows[kind].get("branches_kHz", []) if b]
        for k in range(max(map(len, found), default=0)):           # the branches of the closed form
            x = [(v, b[k]) for v, b in zip(r, rows[kind]["branches_kHz"]) if len(b) > k]
            ax.plot(*np.transpose(x), color="white", lw=0.9, ls=(0, (2, 2)))
        ax.set(xlim=(0, 16), ylim=(60, 420), xticks=(0, 5, 10, 15), yticks=(100, 200, 300, 400), xlabel="distance from the axis (µm)")
        ax.set_title(name, fontsize=style.LABEL_PT, pad=4)
        if ax is not axs[0]:
            ax.set_yticklabels([])
    axs[0].set_ylabel("axial frequency (kHz)")
    bar = fig.add_axes([0.922, 0.575, 0.014, 0.35], label="<colorbar>")
    fig.colorbar(mesh, cax=bar, ticks=(0.3, 1, 3, 10, 30))
    bar.set_yticklabels(("0.3", "1", "3", "10", "30"))
    bar.minorticks_off()
    bar.set_ylabel("cooling rate (1/ms)")
    bx = fig.add_axes([0.075, 0.095, 0.547, 0.35])
    for kind, name, color, ls in ACROSS:
        bx.plot(*curves.through(r, rows[kind]["own"], ylog=True), color=color, ls=ls, lw=1.5, label=name)
    v, w = np.array(q["visited_um"]), np.array(q["visited"])
    vx, vy, _ = curves.fit(v, w / w.max(), 0.12, "maximum")
    bx.fill_between(vx, 0.05, 0.05 * 100 ** np.clip(vy, 0, 1), color=style.LIGHT, alpha=0.45, lw=0, zorder=0)
    bx.set(yscale="log", xlim=(0, 16), ylim=(0.05, 100), xlabel="distance from the axis (µm)", ylabel="cooling rate (1/ms)")
    bx.set_yticks([0.1, 1, 10, 100], ["0.1", "1", "10", "100"])
    fig.legend(*bx.get_legend_handles_labels(), loc="center left", bbox_to_anchor=(0.66, 0.30), frameon=False, fontsize=style.TICK_PT)
    for ax, letter in zip((*axs, bx), "abcd"):
        style.panel(ax, letter, x=0.0, y=1.03)
    figures.save(fig, IMAGES, "fig4_across", path("across"))


FURTHER = (("one", "no further tone"), ("upper", "a second control"), ("probes", "a second probe"), ("shift", "a shifting tone"))


def one_more(d, line="D1"):
    """{kind: (<n> of the moving clouds, its standard error)} of the clock pair of a line without and with each further tone, from chapter 34, which holds the lowest cloud of each case. That of the second control on the D1 line
    comes from the stage clouds"""
    rows = {kind: other("clouds")["87"]["%s F'2 %s" % (line, name)] for kind, name in (("one", "one"), ("upper", "upper"), ("probes", "second"))}
    rows["shift"] = other("shifting")["87"]["%s F'2 one" % line]["alone, shifting tone"]["cloud"]
    return {kind: (rows[kind]["n_window"], rows[kind]["sem_window"]) for kind, _ in FURTHER}


def every_atom(d):
    """{kind: (<n>, its standard error)} on the D1 line of clouds that start in every axial level: with a second control and with a second probe from the stage hot, in the light searched for them where that is lower, without a further tone and with
    the shifting tone from chapter 14"""
    rows = {r["name"]: r for r in O.load(os.path.join(run.ROOT, "chapters", "14_polarization", "results"), "hot.json")["rows"] if r["extinction_dB"] is None}
    v = {kind: (rows[name]["n_window"] + rows[name]["adds"], float(np.hypot(rows[name]["sem_window"], rows[name]["sem"]))) for kind, name in (("one", "D1 clock, AOMs"), ("shift", "D1 clock, toned"))}
    for r in d["hot"]["rows"]:
        best = min((q for q in (r["before"], r["after"]) if q), key=lambda q: q["n"])
        v[r["kind"]] = best["n"], best["sem"]
    return v


def one_more_figure(d):
    fig, (ax, bx) = style.figure("two", 6.2, ncols=2)
    fig.subplots_adjust(left=0.145, right=0.985, bottom=0.18, top=0.86, wspace=0.26)
    for line, color, m, up in (("D1", C["vermilion"], "o", 0.12), ("D2", C["blue"], "s", -0.12)):
        q = one_more(d, line)
        ax.errorbar([q[k][0] for k, _ in FURTHER], [3 - i + up for i in range(4)], xerr=[q[k][1] for k, _ in FURTHER], ls="none", marker=m, ms=4.6, color=color, elinewidth=0.9, label="%s line" % line)
    whole = every_atom(d)
    ax.errorbar([whole[k][0] for k, _ in FURTHER], [3 - i + 0.12 for i in range(4)], xerr=[whole[k][1] for k, _ in FURTHER], ls="none", marker="o", ms=4.6, mfc="white", color=C["vermilion"], elinewidth=0.9, zorder=2, label="D1, all levels")
    for y in range(4):
        ax.axhline(y, color=style.LIGHT, lw=0.6, zorder=0)
    ax.set(xscale="log", xlim=(0.004, 0.02), ylim=(-0.5, 3.5), xlabel="⟨n⟩ of the clock pair after the cooling", ylabel="light with a further tone")
    ax.set_yticks(range(4)[::-1], [name for _, name in FURTHER])
    ax.set_xticks([0.005, 0.01, 0.02], ["0.005", "0.01", "0.02"])
    ax.xaxis.set_minor_formatter(style.plt.NullFormatter())
    ax.tick_params(axis="y", length=0)
    ax.legend(loc="lower left", bbox_to_anchor=(0.06, 1.0), ncol=3, frameon=False, fontsize=style.TICK_PT, columnspacing=1.2, handletextpad=0.4)
    q = d["field"]
    for (kind, name), color, ls in zip(FURTHER, (C["blue"], C["vermilion"], C["bluish_green"], C["reddish_purple"]), ("-", style.DASHED, (0, (5, 1.5, 1, 1.5)), style.DOTTED)):
        n = np.array(q["n"][kind])                                 # the radii of the estimate leave ripples of a few percent
        x, y, _ = curves.fit(q["error_mG"], n, 0.06 * n, "minimum" if n.max() > 1.1 * n.min() else None, ylog=True)
        bx.plot(x[y < 0.098], y[y < 0.098], color=color, ls=ls, lw=1.5, label=name)
    bx.set(yscale="log", xlim=(-60, 60), ylim=(0.003, 0.1), xlabel="error of the field (mG)", ylabel="⟨n⟩ on the D1 line, estimate")
    bx.set_yticks([0.003, 0.01, 0.03, 0.1], ["0.003", "0.01", "0.03", "0.1"])
    bx.yaxis.set_minor_formatter(style.plt.NullFormatter())
    bx.legend(loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=2, frameon=False, fontsize=style.TEXT_MIN_PT, columnspacing=1.2, handlelength=2.0)
    for a, letter in ((ax, "a"), (bx, "b")):
        style.panel(a, letter, x=0.0, y=1.03)
    figures.save(fig, IMAGES, "fig5_one_more", path("clouds", "field", "hot"))


def page_values(d):
    v = {}
    if "theory" in d:
        q = d["theory"]["closed"]
        apart = [abs(a - b) for r in q for a, b in zip(r["closed_kHz"], r["peak_kHz"])]
        v.update(peak_gap="%.0f" % np.ceil(max(apart)), width_gap="%.0f" % np.ceil(max(100 * abs(a / b - 1) for r in q for a, b in zip(r["width_kHz"], r["half_kHz"]))), density_gap="%.0f" % np.ceil(max(100 * abs(x - 1) for r in q for x in r["density"])))
        four = {(r["MHz"], r["part"]): r for r in d["theory"]["four"]}
        gain = [four[m, 0.0]["n"] / four[m, 0.5]["n"] for m in (10.0, 20.0, 40.0, 80.0)]
        v.update(four_lo="%.0f" % min(gain), four_hi="%.0f" % max(gain), four_one=pages.sci(four[80.0, 0.0]["n"], 1))
    if "share" in d:
        r = lambda part, MHz=80.0: row(d["share"]["rows"], MHz=MHz, share=part)
        v.update(rest_one=two(r(0.0)["rubidium"]), rest_quarter=two(r(0.25)["rubidium"]), rest_most=two(r(0.8)["rubidium"]), limit_80="%.5f" % ((T.GAMMA / 320.0) ** 2), blue_part="%.0f" % (100 * (T.GAMMA / 320.0) ** 2 / r(0.0)["rubidium"]))
    if "paths" in d:
        r = lambda off, MHz=40.0, part=0.03: row(d["paths"]["rows"], MHz=MHz, share=part, off=off)["n"]
        a, b = list(run.OFF)
        v.update(path_whole=two(r(a)), path_less=two(r(b)), path_one=two(r(a, part=0.0)), path_whole_80=two(r(a, 80.0)), path_less_80=two(r(b, 80.0)), path_one_80=two(r(a, 80.0, 0.0)))
    for file, tag in (("rest", "r"), ("moving", "m")):
        if file in d:
            for l in ("D1", "D2"):
                for kind in run.KINDS:
                    q = [r for r in d[file]["rows"] if (r["line"], r["kind"]) == (l, kind)]
                    if q:
                        best = min(q, key=lambda r: r["n"])
                        v.update({"%s_%s_%s" % (tag, l.lower(), kind): two(best["n"]), "%s_%s_%s_MHz" % (tag, l.lower(), kind): "%.0f" % best["MHz"]})
    if "moving" in d:                                             # the detuning at which a second control lowers the estimate of the moving cloud of the D1 line most, and by how much
        n = {(r["kind"], r["MHz"]): r["n"] for r in d["moving"]["rows"] if r["line"] == "D1"}
        gain, MHz = max((1 - n[kind, m] / n["one", m], m) for kind, m in n if kind in ("upper", "lower"))
        v.update(keep_gain="%.0f" % (100 * gain), keep_MHz="%.0f" % MHz)
    if "clouds" in d:
        for line, tag in (("D1", "more"), ("D2", "more2")):
            q = one_more(d, line)
            v.update({"%s_%s" % (tag, key): two(q[kind][0]) for key, kind in (("none", "one"), ("control", "upper"), ("probe", "probes"), ("shift", "shift"))})
        r = row(d["clouds"]["rows"], line="D1", kind="one")
        v.update(less="%.0f" % (100 * (1 - one_more(d)["upper"][0] / one_more(d)["one"][0])), again=pages.pm(r["n_window"], r["sem_window"]), known=pages.pm(*one_more(d)["one"]))
    if "hot" in d:                                                # with every axial level of the start on the D1 line
        q = every_atom(d)
        v.update({"whole_" + key: two(q[kind][0]) for key, kind in (("none", "one"), ("control", "upper"), ("probe", "probes"), ("shift", "shift"))})
    if "wide" in d:
        w = {(r["line"], r["kind"]): r for r in d["wide"]["rows"]}
        for l in ("D1", "D2"):
            for kind in run.KINDS:
                v.update({"w_%s_%s" % (l.lower(), kind): two(w[l, kind]["n"]), "w_%s_%s_MHz" % (l.lower(), kind): "%.0f" % 10 ** w[l, kind]["x"][0]})
        lowest = {key: min(r["n"] for r in d["moving"]["rows"] if (r["line"], r["kind"]) == key) for key in w}
        v["wide_gain"] = "%.0f" % np.ceil(max(100 * (1 - w[key]["n"] / n) for key, n in lowest.items()))
        x = w["D1", "upper"]["x"]
        v.update(second_power="%.0f" % (100 * x[9] / (run.trap.axial_frequency_kHz() + x[2])), second_at="%.0f" % x[10])
    if "across" in d:
        q = d["across"]
        r, own = np.array(q["r_um"]), {(k["line"], k["kind"]): np.array(k["own"]) for k in q["rows"]}
        tops = lambda y: [r[i] for i in range(1, len(y) - 1) if y[i] > y[i - 1] and y[i] >= y[i + 1]]
        a, b = tops(own["D1", "upper"])[:2]
        apart = []
        for k in q["rows"]:
            if k["line"] == "D1" and "branches_kHz" in k:
                for y, found, at in zip(k["rate"], k["branches_kHz"], r):
                    tops_here = [q["kHz"][i] for i in range(1, len(y) - 1) if y[i] > y[i - 1] and y[i] >= y[i + 1]]
                    if at <= 14 and len(tops_here) == len([u for u in found if u < 417]):
                        apart += [(k["kind"], abs(m - u)) for m, u in zip(tops_here, found)]
        v.update({"apart_" + kind: "%.0f" % np.ceil(max(v for name, v in apart if name == kind)) for kind in ("one", "upper")})
        v.update(top_one="%.1f" % tops(own["D1", "one"])[0], top_near="%.1f" % a, top_far="%.1f" % b)
        seen = np.interp(r, q["visited_um"], q["visited"])          # the time that the atoms spend at each distance
        v.update({"reach_" + k["line"].lower(): "%.0f" % (100 * (seen @ np.array(k["own"])) / (seen @ np.maximum(np.max(k["rate"], axis=1), k["own"]))) for k in q["rows"] if k["kind"] == "one"})          # percent of the highest rate for any axial frequency
    if "several" in d:
        low = {}
        for r in d["several"]["rows"]:
            low[r["name"]] = min(r["n"], low.get(r["name"], 9.0))
        v.update({"s_" + k.replace(" ", "_"): two(n) for k, n in low.items()}, s_starts="%d" % sum(r["seed"] > 0 for r in d["several"]["rows"]))
        v["s_shift"] = two(O.load(os.path.join(run.ROOT, "chapters", "34_cooling_channels", "results"), "shifting.json")["87"]["D1 F'2 one"]["alone, shifting tone"]["n"])
    if "field" in d:
        q, one = d["field"], d["field"]["n"]["one"][0]
        inside = lambda kind: max(abs(e) for e in q["error_mG"] if max(n for f, n in zip(q["error_mG"], q["n"][kind]) if abs(f) <= abs(e)) < one)
        at = lambda key, x: q[{"offset_kHz": "moved", "shift": "weaker"}[key]][q[key].index(x)]
        v.update(away_low=two(at("offset_kHz", -300.0)), away_high=two(at("offset_kHz", 300.0)), away_off=two(at("shift", 0.0)))
        v.update(holds_control="%g" % inside("upper"), holds_probe="%g" % inside("probes"))
    return v


def page_content():
    d = load()
    values, contents = page_values(d), lambda page: pages.contents_block(os.path.join(HERE, page))
    return pages.restrict(HERE, {"README.md": (dict(nav=pages.nav_block(HERE, "README.md")), values), "APPENDIX.md": (dict(nav=pages.nav_block(HERE, "APPENDIX.md"), contents=contents("APPENDIX.md")), values),
                                 "VALIDATION.md": (dict(nav=pages.nav_block(HERE, "VALIDATION.md"), contents=contents("VALIDATION.md")), values)})


FIGURES = {"scheme": (scheme_figure, ("share",)), "dark_points": (dark_points_figure, ("share",)), "detuning": (detuning_figure, ("rest", "moving")), "across": (across_figure, ("across",)), "one_more": (one_more_figure, ("clouds", "field", "hot"))}

if __name__ == "__main__":
    d = load()
    for name, (draw, needs) in FIGURES.items():
        if (not sys.argv[1:] or name in sys.argv[1:]) and all(k in d for k in needs):
            draw(d)
    if not sys.argv[1:]:
        pages.sync_all(HERE, page_content())
