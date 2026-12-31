"""The figures of chapter 32 and the generated parts of its pages, all from the files in results/ that run.py writes:

    python plots.py

Fig. 32.1 (images/fig1_scheme.png): the free tones of the clock pair and of the stretched pair of 87Rb on the D2 line as level schemes.
Fig. 32.2 (images/fig2_clouds.png): <n> of the moving clouds in the light of one laser with its modulators and in free light, for both isotopes.
Fig. 32.3 (images/fig3_freedoms.png): <n> after each freedom, and the rates of cooling across the core.
Fig. 32.4 (images/fig4_conditions.png): <n> against the extinction ratio, the scatter of the field and the initial temperature.
Fig. 32.5 (images/fig5_powers.png): <n> against the power of each tone.
Fig. V32.1 (images/figv1_estimate.png): the estimate of the searches against the moving clouds.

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
from core import constants as C, curves, figures, free as F, optimize as O, overview, pages, structure, style              # noqa: E402

CHAPTER, ROOT = 32, os.path.dirname(HERE)
IMAGES, RESULTS = os.path.join(HERE, "images"), os.path.join(HERE, "results")
two = pages.plain
FILES = ("searches", "conditions", "clouds", "freedoms", "steps", "powers", "other", "retuned", "atoms", "across", "numerics", "levels")


def load(*names):
    return {n: O.load(RESULTS, n + ".json") for n in names if os.path.exists(os.path.join(RESULTS, n + ".json"))}


def path(*names):
    return [os.path.join(RESULTS, n + ".json") for n in names]


INK = {"D1": style.INK, "D2": style.COLOR["D2 line"]}
MARKER = {"clock": "s", "stretched": "D"}
LINE = {"clock": "-", "stretched": style.DASHED}
PAIR = {"clock": {"87": "|1,−1⟩, |2,+1⟩", "85": "|2,−2⟩, |3,0⟩"}, "stretched": {"87": "|1,+1⟩, |2,+1⟩", "85": "|2,+2⟩, |3,+2⟩"}}


def cases(d, isotope="87", own=False):
    """{(line, kind): the rows of the clouds} of an isotope. For 87Rb in a steady field a row is that of the common search of chapter 14 with the same tones where its estimate is lower, unless own selects this chapter alone"""
    q = d.get("clouds", {}).get(isotope, {})
    out = {(c.split()[0], "stretched" if "stretched" in c else "clock"): rows for c, rows in sorted(q.items())}
    if own or isotope != "87":
        return out
    common = overview.alike(os.path.dirname(ROOT))
    other = lambda key, r: common.get("%s %s, AOMs" % key, {}).get(r["extinction_dB"]) if (r["start"], r["scatter_mG"]) == ("default", 0.0) else None
    return {key: [overview.better(r, o) if o and len(o["y"]) == len(r["x"]) else r for r in rows for o in [other(key, r)]] for key, rows in out.items()}


def row(rows, start="default", dB=None, mG=0.0):
    return next((r for r in rows if (r["start"], r["extinction_dB"], r["scatter_mG"]) == (start, dB, mG)), None)


def scheme_figure(d):
    """the tones of the two pairs of the D2 line at the settings of their clouds"""
    style.setup()
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, 11.2 * style.CM))
    keep = [e for e in structure.STATES_D2 if e[0] < 3]
    for letter, left, case, scheme in (("a", 0.02, "D2 clock 2", F.clock(2)), ("b", 0.52, "D2 stretched", F.stretched())):
        ax = fig.add_axes([left, 0.115, 0.335, 0.78])
        figures.free_scheme(ax, F.FreeProblem(scheme, "D2", tensor="diagonal"), d["searches"]["87"][case]["x"], excited=keep)
        style.panel(ax, letter, x=0.045, y=1.045)
    names = (("control", "control, +z", "-"), ("probe", "probe, −z", style.DASHED), ("dark-state pump", "pump on F = 1, +z", "-"), ("F = 2 repumper", "repumper on F = 2, −z", style.DASHED))
    fig.legend([style.plt.Line2D([], [], color=style.COLOR[n], ls=ls, lw=1.2) for n, _, ls in names], [t for _, t, _ in names], loc="upper center", ncol=4, frameon=False, fontsize=style.TICK_PT, handlelength=2.2)
    figures.save(fig, IMAGES, "fig1_scheme", path("searches"))


OF_MODULATORS = {("85", "D1", "clock"): "D1 end", ("85", "D1", "stretched"): "D1 stretched", ("85", "D2", "stretched"): "D2 stretched"}          # of chapter 31


def modulators(isotope, line, kind):
    """<n>, its error and <n> at 20 dB of the same pair in the light of one laser with its modulators: with every setting optimized as here for 87Rb (chapter 14), from chapter 31 for 85Rb"""
    if isotope == "87":
        q = overview.alike(os.path.dirname(ROOT)).get("%s %s, EOM" % (line, kind))
        return q and (q[None]["n_window"], q[None]["sem_window"], q[20.0]["n_window"])
    name = OF_MODULATORS.get((isotope, line, kind))
    if name is None:
        return None
    q, e = (O.load(os.path.join(ROOT, "31_rubidium85", "results"), f)["clouds"][name] for f in ("clouds.json", "errors.json"))
    return q["n_window"], q["sem_window"], max(r["n_window"] for r in e if r["kind"] == "extinction")


def clouds_figure(d):
    """<n> of every pair in both lights, in pure light and at 20 dB"""
    rows = [(iso, line, kind, r) for iso in ("87",) for (line, kind), r in sorted(cases(d, iso).items(), key=lambda q: (q[0][0] == "D1", q[0][1]))]
    fig, ax = style.figure("two", 1.9 + 0.95 * len(rows))
    fig.subplots_adjust(left=0.31, right=0.985, bottom=1.25 / (1.9 + 0.95 * len(rows)), top=1 - 0.75 / (1.9 + 0.95 * len(rows)))
    for i, (iso, line, kind, r) in enumerate(rows):
        if i % 2 == 0:
            ax.axhspan(i - 0.5, i + 0.5, color=style.LIGHT, alpha=0.25, lw=0, zorder=0)
        now, impure, old = row(r), row(r, dB=20.0), modulators(iso, line, kind)
        ax.text(-0.015, i, "%sRb, %s line, %s pair\n%s" % ("⁸⁷" if iso == "87" else "⁸⁵", line, {"clock": "clock" if iso == "87" else "end"}.get(kind, kind), PAIR[kind][iso]), transform=ax.get_yaxis_transform(), ha="right", va="center",
                fontsize=style.TICK_PT, linespacing=1.05)
        for q, dy, look in ((old, -0.17, dict(mfc="white")), ((now["n_window"], now["sem_window"], impure and impure["n_window"]), 0.17, {})):
            if q is None:
                continue
            ax.errorbar([q[0]], [i + dy], xerr=[q[1]], color=INK[line], marker=MARKER[kind], ms=5, ls="none", elinewidth=0.9, zorder=3, **look)
            if q[2]:
                ax.plot([q[0], q[2]], [i + dy] * 2, color=INK[line], lw=0.7, ls=style.DOTTED, zorder=2)
                ax.plot([q[2]], [i + dy], ls="none", marker="x", ms=4.6, mew=1.4, color=INK[line], zorder=3)
    ax.set(xscale="log", xlim=(0.003, 0.1), ylim=(len(rows) - 0.5, -0.5), yticks=[], xlabel="⟨n⟩ from 7 to 10 ms")
    ax.set_xticks((0.003, 0.005, 0.01, 0.02, 0.05, 0.1), ["0.003", "0.005", "0.01", "0.02", "0.05", "0.1"])
    ax.xaxis.set_minor_formatter(style.plt.NullFormatter())
    ax.spines["left"].set_visible(False)
    point = lambda **kw: style.plt.Line2D([], [], ls="none", color=style.INK, ms=5, **kw)
    fig.legend([point(marker="s", mfc="white"), point(marker="s"), style.plt.Line2D([], [], ls="none", marker="x", ms=4.6, mew=1.4, color=style.INK)], ["one laser with its modulators", "free tones", "in light of 20 dB"],
               loc="upper center", ncol=3, frameon=False, fontsize=style.TICK_PT, bbox_to_anchor=(0.62, 1.0))
    figures.save(fig, IMAGES, "fig2_clouds", path("clouds"))


ACROSS = {"modulators": dict(color=style.MUTED, ls=style.DOTTED, label="one laser, clock pair"), "free, clock pair": dict(color=INK["D2"], ls="-", label="free tones, clock pair"),
          "free, stretched pair": dict(color=INK["D2"], ls=style.DASHED, label="free tones, stretched pair")}


LINES = {"every line": "every line of the modulators", "every line but the F = 1 repumper": "without the F = 1 repumper", "four tones": "the four tones of Fig. 32.1 alone"}


def freed(d):
    """the steps from the light of the modulators with every setting optimized again, or from the design of chapter 13 where they are not computed"""
    return d.get("steps") or d.get("freedoms") or dict(rows=[], lines=[])


def steps(d):
    """the rows of the freedoms, the last one with the larger cloud of the stage clouds when its settings are the same"""
    rows, clock = [dict(r) for r in freed(d)["rows"]], cases(d, own=True).get(("D2", "clock"))
    if rows and clock and np.allclose(rows[-1]["x"], row(clock)["x"]):
        rows[-1].update({k: row(clock)[k] for k in ("n_window", "sem_window")})
    return rows


def freedoms_figure(d):
    """(a) <n> of the clock pair of the D2 line with the lines of the modulators, with the four tones alone and after each freedom, and (b) the rate of cooling against the distance from the axis"""
    q = [dict(r, name=LINES[r["name"]]) for r in freed(d)["lines"]] + [dict(r, name="+ " + r["name"]) for r in steps(d)[1:]]
    fig, (ax, bx) = style.figure("two", 7.0, ncols=2, gridspec_kw=dict(width_ratios=(1.0, 1.0)))
    fig.subplots_adjust(left=0.265, right=0.985, bottom=0.155, top=0.91, wspace=0.24)
    for i, r in enumerate(q):
        ax.errorbar([r["n_window"]], [i], xerr=[r["sem_window"]], color=INK["D2"], marker="s", mfc="white" if i < 2 else INK["D2"], ms=5, ls="none", elinewidth=0.9, zorder=3)
        if "n" in r:
            ax.plot([r["n"]], [i], ls="none", marker="|", ms=9, mew=1.4, color=style.MUTED, zorder=2)
        ax.text(-0.04, i, r["name"], transform=ax.get_yaxis_transform(), ha="right", va="center", fontsize=style.TICK_PT)
    ax.set(ylim=(len(q) - 0.5, -0.5), yticks=[], xlim=(0, None), xlabel="⟨n⟩ from 7 to 10 ms")
    ax.set_xticks(np.arange(0.0, ax.get_xlim()[1], 0.005), ["%g" % v for v in np.arange(0.0, ax.get_xlim()[1], 0.005)])
    ax.spines["left"].set_visible(False)
    ax.legend([style.plt.Line2D([], [], color=INK["D2"], marker="s", ms=5, ls="none"), style.plt.Line2D([], [], ls="none", marker="|", ms=9, mew=1.4, color=style.MUTED)], ["moving cloud", "estimate"], loc="upper left", frameon=False, fontsize=style.TEXT_MIN_PT)
    for name, look in ACROSS.items():
        c = d["across"].get(name + ", searched", d["across"][name])
        bx.plot(c["r_um"], c["cooling"], lw=style.DATA_PT, **look)
    c = d["across"]["free, clock pair"]
    s, w, _ = curves.fit(c["r_um"], np.array(c["visited"]) / max(c["visited"]), 0.12, "maximum")
    bx.fill_between(s, 0.05, 0.05 * (60 / 0.05) ** (0.32 * np.maximum(w, 0.0) / max(w)), color=style.LIGHT, alpha=0.45, lw=0, zorder=0, label="time of the atoms (arbitrary scale)")
    bx.set(yscale="log", ylim=(0.05, 100), xlim=(0, max(c["r_um"])), xlabel="distance from the axis (µm)", ylabel="cooling rate for n = 1 (ms⁻¹)")
    bx.legend(loc="upper right", frameon=False, fontsize=style.TEXT_MIN_PT)
    for a, letter in ((ax, "a"), (bx, "b")):
        style.panel(a, letter, x=0.0, y=1.03)
    figures.save(fig, IMAGES, "fig3_freedoms", path("steps" if "steps" in d else "freedoms", "across", "clouds"))


def conditions_figure(d):
    """<n> of the pairs of 87Rb against (a) the extinction ratio, (b) the scatter of the field and (c) the start, each with its settings optimized again"""
    c = cases(d)
    fig, axs = style.figure("two", 6.6, ncols=3, sharey=True)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.17, top=0.83, wspace=0.10)
    panels = ((axs[0], [dict(), dict(dB=20.0), dict(dB=10.0)], ("pure", "20", "10"), "extinction ratio (dB)"), (axs[1], [dict(), dict(mG=10.0), dict(mG=20.0)], ("0", "10", "20"), "scatter of the field (mG rms)"),
              (axs[2], [dict(start=s) for s in ("colder", "default", "hotter")], ("100/15", "200/30", "400/60"), "start, radial/axial (µK)"))
    for (line, kind), rows in c.items():
        for ax, points, _, _ in panels:
            got = [(i, row(rows, **p) or (row(rows) if "mG" in p and kind == "clock" else None)) for i, p in enumerate(points)]
            got = [(i, r) for i, r in got if r]
            ax.errorbar([i for i, _ in got], [r["n_window"] for _, r in got], [r["sem_window"] for _, r in got], color=INK[line], marker=MARKER[kind], ls=LINE[kind], lw=style.DATA_PT, ms=4.4, elinewidth=0.9,
                        label="%s line, %s pair" % (line, kind) if ax is axs[0] else None)
    for (ax, points, ticks, label), letter in zip(panels, "abc"):
        ax.set_xticks(range(len(ticks)), ticks)
        ax.set(xlabel=label, yscale="log", ylim=(0.003, 0.2))
        ax.margins(x=0.12)
        style.panel(ax, letter, x=0.0, y=1.03)
    axs[0].set_ylabel("⟨n⟩ from 7 to 10 ms")
    fig.legend(*axs[0].get_legend_handles_labels(), loc="upper center", ncol=4, frameon=False, fontsize=style.TICK_PT)
    figures.save(fig, IMAGES, "fig4_conditions", path("clouds"))


TONES = {"control": "o", "probe": "s", "dark-state pump": "^", "F = 2 repumper": "D", "every tone": "o"}
SAID = {"control": "control", "probe": "probe", "dark-state pump": "pump on F = 1", "F = 2 repumper": "repumper on F = 2", "every tone": "all the powers"}
SOLID = ("control", "dark-state pump", "every tone")
COLOR = dict({n: style.COLOR[n] for n in list(TONES)[:4]}, **{"every tone": style.INK})


def powers_figure(d):
    """<n> against the power of each tone, the others held: lines for the estimate, scaled to the cloud at the settings, points for the clouds, and dotted lines for the probe set again to its best frequency"""
    shown = [(case, q, row(cases(d, own=True)["D2", "stretched" if "stretched" in case else "clock"])) for case, q in sorted(d["powers"].items())] + [(case, q, q["cloud"]) for case, q in d.get("other", {}).items()]
    shown.sort(key=lambda s: ("stretched" in s[0], -int(s[0][-1]) if s[0][-1].isdigit() else 0))
    fig, axs = style.figure("two", 6.8, ncols=len(shown), sharey=True)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.16, top=0.80, wspace=0.06)
    for ax, letter, (case, q, base) in zip(axs, "abc", shown):
        title = "stretched pair" if "stretched" in case else "clock pair, F′ = %s" % case[-1]
        f = np.array(q["factors"])
        for name, mk in TONES.items():
            if name not in q["estimate"]:
                continue
            e = np.array(q["estimate"][name], float)
            ax.plot(f, e * base["n_window"] / e[len(f) // 2], color=COLOR[name], lw=style.DATA_PT, ls="-" if name in SOLID else style.DASHED)
            pts = [r for r in q["clouds"] if r["tone"] == name]
            ax.errorbar([r["factor"] for r in pts], [r["n_window"] for r in pts], [r["sem_window"] for r in pts], color=COLOR[name], marker=mk, ms=4.4, ls="none", elinewidth=0.9)
            again = d.get("retuned", {}).get(case, {}).get(name)
            if again:
                one = next(r["n"] for r in again if r["factor"] == 1.0)
                ax.plot([r["factor"] for r in again], [r["n"] * base["n_window"] / one for r in again], color=COLOR[name], lw=style.DATA_PT + 0.2, ls=style.DOTTED)
        ax.errorbar([1.0], [base["n_window"]], [base["sem_window"]], color=style.INK, marker="o", mfc="white", ms=5, ls="none", elinewidth=0.9, zorder=5)
        ax.set(xscale="log", yscale="log", xlim=(0.47, 2.13), ylim=(0.003, 0.6), xlabel="power over its setting", title=title)
        ax.set_xticks((0.5, 0.8, 1.0, 1.25, 2.0), ["0.5", "0.8", "1", "1.25", "2"])
        ax.xaxis.set_minor_locator(style.plt.NullLocator())
        ax.title.set_fontsize(style.LABEL_PT)
        style.panel(ax, letter, x=0.0, y=1.03)
    axs[0].set_ylabel("⟨n⟩ from 7 to 10 ms")
    line = style.plt.Line2D
    fig.legend([line([], [], color=COLOR[n], marker=m, ms=4.4, lw=style.DATA_PT, ls="-" if n in SOLID else style.DASHED) for n, m in TONES.items()] + [line([], [], color=style.MUTED, lw=style.DATA_PT + 0.2, ls=style.DOTTED)],
               [SAID[n] for n in TONES] + ["with the probe set again"], loc="upper center", ncol=3, frameon=False, fontsize=style.TICK_PT)
    figures.save(fig, IMAGES, "fig5_powers", path(*[n for n in ("powers", "other", "clouds", "retuned") if n in d]))


def estimate_figure(d):
    """the estimate of the searches against the moving cloud, for every condition of both isotopes"""
    fig, ax = style.figure("one", 8.0)
    fig.subplots_adjust(left=0.17, right=0.97, bottom=0.14, top=0.97)
    for iso, mfc in (("87", None), ("85", "white")):
        for (line, kind), rows in cases(d, iso, own=True).items():
            ax.errorbar([r["estimate"] for r in rows], [r["n_window"] for r in rows], [r["sem_window"] for r in rows], color=INK[line], marker=MARKER[kind], mfc=mfc or INK[line], ms=4.4, ls="none", elinewidth=0.9,
                        label="%sRb, %s, %s pair" % ("⁸⁷" if iso == "87" else "⁸⁵", line, kind if iso == "87" or kind == "stretched" else "end"))
    x = np.array([0.003, 0.3])
    ax.plot(x, x, color=style.MUTED, lw=0.8)
    ax.fill_between(x, x / 1.5, x * 1.5, color=style.LIGHT, alpha=0.35, lw=0)
    ax.set(xscale="log", yscale="log", xlim=x, ylim=x, xlabel="⟨n⟩ of the estimate", ylabel="⟨n⟩ of the moving cloud")
    ax.legend(loc="upper left", frameon=False, fontsize=style.TEXT_MIN_PT)
    figures.save(fig, IMAGES, "figv1_estimate", path("clouds"))


# the numbers and tables of the pages ------------------------------------------------------------------------------------------------------------
def tolerance(x, e, rise=1.5):
    """the distances from the middle of x, below and above it, at which the curve e exceeds rise times its value there, or None where it does not. Between the middle and the next point the curve is a
    parabola, and a straight line beyond"""
    x, e, k = np.asarray(x, float), np.log(np.asarray(e, float) / e[len(x) // 2]), len(x) // 2
    out = []
    for s in (-1, 1):
        a, b = np.abs(x[k::s] - x[k]), e[k::s]
        over = np.nonzero(b > np.log(rise))[0]
        k0 = over[0] if len(over) else None
        out.append(None if k0 is None else float(a[1] * np.sqrt(np.log(rise) / b[1])) if k0 == 1 else float(np.interp(np.log(rise), b[k0 - 1:k0 + 1], a[k0 - 1:k0 + 1])))
    return out


def slope_kHz_per_G(kind, B_G):
    """the change of the two-photon frequency of a pair with the field, from the diagonalization of the ground sublevels"""
    pair = [structure.STATES.index(g) for g in ((F.stretched() if kind == "stretched" else F.clock(2)).probe, (2, 1))]
    a, b = (np.subtract(*structure.eigenstates("5S1/2", B_G + s)[0][pair]) for s in (-0.01, 0.01))
    return 1e3 * (b - a) / 0.02


def moved(q, name):
    """{moved_low_NAME, moved_high_NAME: the lowest and the highest <n> with the control or the repumper changed by 20 percent, moved_5 and moved_10 the same for 5 and 10 percent}"""
    out = {}
    for tag, size in (("moved", 0.2), ("moved_10", 0.1), ("moved_5", 0.05)):
        n = [r["n_window"] for r in q["clouds"] if r["tone"] in ("control", "F = 2 repumper") and abs(abs(r["factor"] - 1) - size) < 1e-6]
        if n:
            out.update({"%s_low_%s" % (tag, name): two(min(n)), "%s_high_%s" % (tag, name): two(max(n))})
    return out


def page_values(d):
    """the numbers that the pages quote: n_LINE_KIND of 87Rb in pure light, with _20, _10 (dB), _mG10, _mG20, _colder, _hotter; old_ and gain_ against the light of the modulators; the same with 85_ for 85Rb"""
    v = {}
    for iso, head in (("87", ""), ("85", "85_")):
        for (line, kind), rows in cases(d, iso).items():
            k, now = "%s%s_%s" % (head, line.lower(), kind), row(rows)
            v.update({"n_" + k: two(now["n_window"]), "pm_" + k: pages.pm(now["n_window"], now["sem_window"]), "home_" + k: "%.0f" % (100 * now["home"]), "lost_" + k: "%.0f" % (100 * now["lost_10ms"]), "photons_" + k: "%.0f" % now["photons"], "pair_MHz_" + k: "%.0f" % 10 ** now["x"][0], "field_" + k: "%.0f" % abs(now["x"][4])})
            for t, p in (("20", dict(dB=20.0)), ("10", dict(dB=10.0)), ("mG10", dict(mG=10.0)), ("mG20", dict(mG=20.0)), ("colder", dict(start="colder")), ("hotter", dict(start="hotter"))):
                if row(rows, **p):
                    v["n_%s_%s" % (k, t)] = two(row(rows, **p)["n_window"])
            impure = row(rows, dB=10.0)
            if impure:
                v.update({"field_%s_10" % k[len(head) + 3:]: "%.0f" % abs(impure["x"][4]), "repumper_%s_10" % k[len(head) + 3:]: "%.0f" % abs(impure["x"][7])}) if line == "D2" and iso == "87" else None
            old = modulators(iso, line, kind)
            if old:
                v.update({"old_" + k: two(old[0]), "gain_" + k: "%.1f" % (old[0] / now["n_window"]), "old20_" + k: two(old[2])})
    alike = overview.alike(os.path.dirname(ROOT))                  # the stretched pair in the light of one laser with its modulators, with settings optimized for 10 dB, and in free tones with the weak fifth one
    v.update(own_pair_10=two(alike["D2 stretched, EOM"][10.0]["n_window"]), **{"lined_%.0f" % dB: two(alike["D2 stretched, AOMs"][dB]["n_window"]) for dB in (20.0, 10.0)})
    for head, q in (("", freed(d)), ("now_", d.get("freedoms", {}))):
        for k, r in zip(("lines", "lines_no_repumper", "lines_four"), q.get("lines", [])):
            v.update({head + k: two(r["n_window"]), "pm_" + head + k: pages.pm(r["n_window"], r["sem_window"])})
        if q.get("lines"):
            v[head + "lines_share"] = "%.0f" % (100 * (q["lines"][0]["n_window"] / q["lines"][1]["n_window"] - 1))
    for i, r in enumerate(steps(d)):
        v.update({"step_%d" % i: two(r["n_window"]), "pm_step_%d" % i: pages.pm(r["n_window"], r["sem_window"]), "step_estimate_%d" % i: two(r["n"])})
    v["step_2"] = two(alike["D2 clock, AOMs"][None]["n_window"])          # with every tone free this is the pair of chapter 14
    for n, q in d.get("levels", {}).items():                       # the cloud from 400/60 uK with n axial levels
        v.update({"hot_n_" + n: pages.pm(q["n_window"], q["sem_window"]), "hot_share_" + n: "%.2g" % (100 * q["above_7"]), "hot_part_" + n: "%.0f" % (100 * q["part_above_7"]), "hot_P0_" + n: "%.1f" % (100 * q["P0"])})
    for r in d.get("numerics", dict(rows=[]))["rows"]:
        v["%s_%s" % ("finer" if r["finer"] else "base", "stretched" if "stretched" in r["case"] else "clock")] = pages.pm(r["n_window"], r["sem_window"])
    for case, q in d.get("other", {}).items():                      # the clock pair of the D2 line through the other excited level
        v.update(n_other=two(q["cloud"]["n_window"]), pm_other=pages.pm(q["cloud"]["n_window"], q["cloud"]["sem_window"]), other_level=case[-1], field_other="%.1f" % abs(q["x"][4]), **moved(q, "other"))
    if "across" in d:
        a, b = d["across"].get("modulators, searched", d["across"]["modulators"]), d["across"]["free, clock pair"]
        v.update(axis_cooling="%.1f" % (b["cooling"][0] / a["cooling"][0]), axis_heating="%.0f" % (100 * (1 - b["heating"][0] / a["heating"][0])))
    ratio = [r["n_window"] / r["estimate"] for iso in d.get("clouds", {}).values() for rows in iso.values() for r in rows]
    if ratio:
        v.update(ratio_low="%.2f" % np.quantile(ratio, 0.1), ratio_high="%.2f" % np.quantile(ratio, 0.9), ratio_mid="%.2f" % np.median(ratio), ratio_count="%d" % len(ratio))
    for case, q in d.get("powers", {}).items():
        kind = "stretched" if "stretched" in case else "clock"
        base = row(cases(d, own=True)["D2", kind])["n_window"]
        for r in q["clouds"]:
            v["power_%s_%s_%g" % (kind, r["tone"].replace("F = 2 ", "").replace("dark-state ", "").replace(" ", "_"), 100 * r["factor"])] = two(r["n_window"])
        v.update({"highest_" + kind: two(max(r["n_window"] for r in q["clouds"])), **moved(q, kind)})
        again = [r["n"] / next(o["n"] for o in rows if o["factor"] == 1.0) for rows in d.get("retuned", {}).get(case, {}).values() for r in rows if 0.8 <= r["factor"] <= 1.2]
        if again:
            v["again_" + kind] = "%.1f" % max(again)
            v.update({"shift_%s_%s" % (kind, tone.replace("F = 2 ", "")): ("%+.0f" % r["shift_kHz"]).replace("-", "−") for tone, rows in d["retuned"][case].items() for r in rows if r["factor"] == 0.8})
        reach = {n: tolerance(np.log(q["factors"]), e) for n, e in q["estimate"].items()}
        v.update({"%s_%s_%s" % (side, kind, n.replace("F = 2 ", "").replace("dark-state ", "").replace(" ", "_")): "%.0f" % (100 * abs(np.exp(s * z) - 1)) for n, r in reach.items() for side, s, z in zip(("weaker", "stronger"), (-1, 1), r) if z is not None})
        v["within_" + kind] = "%.0f" % (100 * min(abs(np.exp(s * z) - 1) for n in ("control", "F = 2 repumper") for s, z in zip((-1, 1), reach[n]) if z is not None))
        if "detuned" in q:
            error = min(z for z in tolerance(q["detuned_kHz"], q["detuned"]) if z is not None)
            v.update({"detuned_" + kind: "%.0f" % error, "path_speed_" + kind: "%.1f" % (error * C.D2["wavelength_nm"] * 1e-3)})         # lambda times the error
            v["field_error_" + kind] = two(error / abs(slope_kHz_per_G(kind, row(cases(d, own=True)["D2", kind])["x"][4])))
    today = next(r["n_window"] for r in O.load(os.path.join(ROOT, "16_light_powers", "results"), "returned.json")["rows"] if (r["name"], r["R"], r["held"]) == ("D2 clock, EOM", 0.15, False))
    if "D2" in {line for line, _ in cases(d)}:
        v.update(returned_today=two(today), returned_factor="%.1f" % (today / row(cases(d)["D2", "clock"])["n_window"]))
    many = lambda x: "%s × 10%s" % (("%.2g" % (x / 10 ** np.floor(np.log10(x)))), "".join("⁰¹²³⁴⁵⁶⁷⁸⁹"[int(c)] for c in "%d" % np.floor(np.log10(x))))
    for case, q in d.get("atoms", {}).items():
        kind = "stretched" if "stretched" in case else "clock"
        half, base, strong = q["n"]
        v.update({"pump_photons_" + kind: many(q["photons"]), "cloud_photons_" + kind: many(1e4 * q["scattered"]), "pump_share_" + kind: "%.0f" % (1e6 * q["scattered"] / q["photons"]), "half_pump_" + kind: "%.0f" % (100 * (half / base - 1)),
                  "strong_pump_" + kind: "%.0f" % (100 * (strong / base - 1)), "strong_factor_" + kind: {3.0: "three", 10.0: "ten"}[q["factors"][-1]]})
        if kind == "stretched":
            v["half_pump_under"] = "%.0f" % max(1, np.ceil(100 * abs(half / base - 1)))
    return v


def settings_block(d, isotope):
    """the settings of the clouds of an isotope in pure light and a steady field"""
    minus, c = lambda s: s.replace("-", "−"), cases(d, isotope)
    shown = sorted(c, key=lambda q: (q[0] == "D1", q[1]))
    x = {k: row(c[k])["x"] for k in shown}
    level = {k: "F′ = %d" % ((1 if [q for q in d["clouds"][isotope] if q == "%s clock 1" % k[0]] else 2) + (isotope == "85")) if k[1] == "clock" else "F′ = %d" % (2 + (isotope == "85")) for k in shown}
    line = lambda name, f: "| %s | %s |" % (name, " | ".join(minus(f(x[k])) for k in shown))
    return "\n".join(["| Setting | %s |" % " | ".join("%s, %s pair" % (l, k if isotope == "87" or k == "stretched" else "end") for l, k in shown), "|---" * (1 + len(shown)) + "|",
                      "| excited level of the pair | %s |" % " | ".join(level[k] for k in shown), line("magnetic field B", lambda q: "%.1f G" % q[4]), line("detuning of the pair Δ/2π", lambda q: "%.0f MHz" % 10 ** q[0]),
                      line("probe ratio Ω_p/Ω_c", lambda q: "%.3f" % 10 ** q[1]), line("offset of the narrow resonance ε/2π", lambda q: "%+.0f kHz" % q[2]), line("two-photon detuning δ_eff/2π", lambda q: "%+.0f kHz" % q[3]),
                      line("detuning of the pump", lambda q: "%+.0f MHz" % q[5]), line("its reduced Rabi frequency", lambda q: "%.1f MHz" % 10 ** q[6]), line("detuning of the repumper", lambda q: "%+.0f MHz" % q[7]),
                      line("its reduced Rabi frequency ", lambda q: "%.1f MHz" % 10 ** q[8])])


def page_content():
    d = load(*FILES)
    values, blocks = page_values(d), {"settings_87": settings_block(d, "87")}
    contents = lambda page: pages.contents_block(os.path.join(HERE, page))
    return pages.restrict(HERE, {"README.md": (dict(nav=pages.nav_block(HERE, "README.md")), values),
                                 "APPENDIX.md": (dict(nav=pages.nav_block(HERE, "APPENDIX.md"), contents=contents("APPENDIX.md"), **blocks), values),
                                 "VALIDATION.md": (dict(nav=pages.nav_block(HERE, "VALIDATION.md"), contents=contents("VALIDATION.md")), values)})


def numerics_figure(d):
    """three clouds with the numerics of the chapter and with finer ones"""
    rows = {(r["case"], r["finer"]): (1e2 * r["n_window"], 1e2 * r["sem_window"]) for r in d["numerics"]["rows"]}
    hot = {n: (1e2 * q["n_window"], 1e2 * q["sem_window"]) for n, q in d["levels"].items()}
    figures.agreement_figure([("clock pair, 200/30 µK", rows["87_D2_clock_2", False], rows["87_D2_clock_2", True]), ("stretched pair, 200/30 µK", rows["87_D2_stretched", False], rows["87_D2_stretched", True]),
                              ("stretched pair, 400/60 µK", hot["16"], hot["24"])], IMAGES, [os.path.join(RESULTS, n + ".json") for n in ("numerics", "levels")], "figV1_numerics", ("numerics of the chapter", "finer numerics"),
                             "10² ⟨n⟩ from 7 to 10 ms", xlim=(0.0, 1.4))


FIGURES = {"scheme": (scheme_figure, ("searches",)), "clouds": (clouds_figure, ("clouds",)), "freedoms": (freedoms_figure, ("freedoms", "steps", "across", "clouds")), "conditions": (conditions_figure, ("clouds",)),
           "powers": (powers_figure, ("powers", "clouds")), "estimate": (estimate_figure, ("clouds",)), "numerics": (numerics_figure, ("numerics", "levels"))}

if __name__ == "__main__":
    d = load(*FILES)
    for name, (draw, needs) in FIGURES.items():
        if (not sys.argv[1:] or name in sys.argv[1:]) and all(k in d for k in needs):
            draw(d)
    if not sys.argv[1:]:
        pages.sync_all(HERE, page_content())
