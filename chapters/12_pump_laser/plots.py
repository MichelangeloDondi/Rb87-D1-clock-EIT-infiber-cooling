"""The figures of chapter 12 and the generated parts of its pages, all from the files in results/ that run.py writes:

    python plots.py

Fig. 12.1 (images/fig1_resonance.png): the pump transition and the rate at which the pump empties |1,0> against the distance from the fiber axis.
Fig. 12.2 (images/fig2_map.png): <n> after 10 ms of the cloud against the detuning and the power of the pump, on both lines.
Fig. 12.3 (images/fig3_clouds.png): <n> and the atoms lost of the final clouds on both lines.
Fig. 12.4 (images/fig4_sublevels.png): the population of each ground sublevel and the <n> of its atoms, without the pump and with it.
Fig. 12.5 (images/fig5_field.png): <n> of the cloud against the field along the fiber, without the pump and with it.
Fig. 12.6 (images/fig6_radius.png): <n> of the atoms in |1,-1> against the distance from the axis, and the narrow resonance against the red sideband.
Fig. V12.1 (images/figV1_direction.png): the cloud on the way to the optimum of one atom on the axis with the pump.

The numbers that the pages quote are page_values(), and the generated tables page_content(), written into their markers by core.pages.sync_all.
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
from matplotlib.patches import Patch                               # noqa: E402
from scipy.optimize import brentq                                      # noqa: E402
from core import cloud as CL, constants as KC, d1, ensemble as EN, figures, optimize as O, pages, parameters as par, pumping as PU, style, trap          # noqa: E402
import run                                                         # noqa: E402

CHAPTER = 12
IMAGES = os.path.join(HERE, "images")
RESULTS = run.RESULTS
INK = {"D1": style.COLOR["master equation"], "D2": style.COLOR["D2 line"]}
SUB = {"1,-1": "|1,−1⟩", "1,+0": "|1,0⟩", "1,+1": "|1,+1⟩", "2,-2": "|2,−2⟩", "2,-1": "|2,−1⟩", "2,+0": "|2,0⟩", "2,+1": "|2,+1⟩", "2,+2": "|2,+2⟩"}
minus = lambda text: str(text).replace("-", "−")
sci, two_figures = pages.sci, pages.two_figures
pm = lambda v, e, k=1: "%.3f ± %.3f" % (v, e) if v >= 0.1 else "(%.*f ± %.*f) × 10⁻²" % (k + 1, 100 * v, k + 1, 100 * e)


def power_text(W):
    return "%.0f pW" % (1e12 * W) if W < 1e-10 else "%.1f nW" % (1e9 * W) if W < 1e-6 else "%.1f µW" % (1e6 * W)


def load(*names):
    return {n: O.load(RESULTS, n + ".json") for n in names if os.path.exists(os.path.join(RESULTS, n + ".json"))}


def rows_of(d, line, start="|1,-1>"):
    """{name: row} of the final clouds of a line"""
    return {r["name"]: r for r in d["final"]["lines"][line]["rows"] if r["start"] == start}


# the figures ---------------------------------------------------------------------------------------------------------------------------------
RADII = np.linspace(0.0, 20.0, 161)


def resonance_figure(d):
    """the pump on the D1 line and on the D2 line for the cooling on the D1 line, across the core"""
    fig, axs = style.figure("two", 7.2, ncols=2)
    fig.subplots_adjust(left=0.08, right=0.985, bottom=0.16, top=0.81, wspace=0.26)
    U0, x = trap.depth_MHz(), run.base("D1")
    depth = U0 * trap.profile(RADII)
    B = float(x[6])
    dens = np.array([CL.radial_density(r, "default") for r in RADII])     # atoms per unit of the distance
    dens = dens / dens.max()
    ax = axs[0]
    for pump in run.LINES:
        S0 = d1.Structure(B, U0, 0.0, pump, "full" if pump == "D2" else "diagonal")
        y = [d1.Structure(B, U, 0.0, pump, "full" if pump == "D2" else "diagonal").transition_MHz((1, 0), (1, -1)) - S0.transition_MHz((1, 0), (1, -1)) for U in depth[::8]]
        ax.plot(RADII[::8], y, color=INK[pump], lw=1.2)
    ax.fill_between(RADII, -40, -40 + 12 * dens, color=style.LIGHT, lw=0)
    ax.set(xlabel="distance from the fiber axis (µm)", ylabel="shift of |1,0⟩ → |1′,−1⟩ (MHz)", ylim=(-40, 5), xlim=(0, 20))
    ax = axs[1]
    for pump in run.LINES:
        p = PU.PumpProblem("D1", "laser", pump)
        for D, ls in ((-18.0, style.DASHED), (-4.0, "-")):
            y = x.copy()
            y[7], y[8] = D, run.rabi_for(p, x, 1e4)
            ax.plot(RADII[::4], [1e-3 * PU.emptying_rate(p, y, U)[(1, 0)] for U in depth[::4]], color=INK[pump], ls=ls, lw=1.2)
    ax.fill_between(RADII, 0, 3 * dens, color=style.LIGHT, lw=0)
    ax.set(xlabel="distance from the fiber axis (µm)", ylabel="excitation of |1,0⟩ (10³ s⁻¹)", xlim=(0, 20), ylim=(0, None))
    for ax, letter in zip(axs, "ab"):
        style.panel(ax, letter, y=1.03)
    fig.legend([Line2D([], [], color=INK[p], lw=1.2) for p in run.LINES] + [Line2D([], [], color=style.INK, ls=style.DASHED, lw=1.2),
                Line2D([], [], color=style.INK, lw=1.2), Patch(color=style.LIGHT)],
               ["pump on the D1 line", "pump on the D2 line", "detuned by −18 MHz on the axis", "detuned by −4 MHz on the axis", "atoms at the start"], loc="upper left", ncol=3,
               bbox_to_anchor=(0.06, 1.0))
    figures.save(fig, IMAGES, "fig1_resonance", [os.path.join(os.path.dirname(HERE), "10_trajectories", "results", "optimum.json")])


MAP_STYLE = {-4.0: "-", -11.0: style.DASHED}
PANELS = (("D1", run.NEAR_ZERO), ("D1", run.CLOCK), ("D2", run.CLOCK))


def map_figure(d):
    """<n> of the cloud against the power of the pump, at two detunings of the pump on either line, near zero field and at the clock field"""
    fig, axs = style.figure("two", 6.6, ncols=3, sharey=True)
    fig.subplots_adjust(left=0.08, right=0.99, bottom=0.17, top=0.76, wspace=0.08)
    for ax, (line, place), letter in zip(axs, PANELS, "abc"):
        for pump in run.LINES:
            rows = d["map"]["maps"]["%s, %s, pump on %s" % (line, place, pump)]
            off = rows[0]
            if pump == "D1":
                ax.axhspan(off["n_window"] - off["sem_window"], off["n_window"] + off["sem_window"], color=style.LIGHT, lw=0)
                ax.axhline(off["n_window"], color=style.MUTED, lw=0.8)
            for D, ls in MAP_STYLE.items():
                r = sorted((q for q in rows if q["detuning_MHz"] == D), key=lambda q: q["rate_per_s"])
                ax.errorbar([q["rate_per_s"] for q in r], [q["n_window"] for q in r], yerr=[q["sem_window"] for q in r], color=INK[pump], ms=3.6, lw=1.0, marker="o",
                            ls=ls, mfc="white" if pump == "D2" else INK[pump], capsize=2)
        ax.set(title="%s line, %s" % (line, place), xscale="log", yscale="log", ylim=(1e-2, 1.0), xlabel="excitation rate of |1,0⟩ (s⁻¹)")
        style.panel(ax, letter, y=1.04)
    axs[0].set_ylabel("⟨n⟩ from 7 to 10 ms")
    fig.legend([Line2D([], [], color=INK[p], marker="o", ms=3.6, lw=1.0, mfc="white" if p == "D2" else INK[p]) for p in run.LINES]
               + [Line2D([], [], color=style.INK, lw=1.0, ls=ls) for ls in MAP_STYLE.values()] + [Line2D([], [], color=style.MUTED, lw=0.8)],
               ["pump on the D1 line", "pump on the D2 line"] + [minus("detuned by %.0f MHz" % D) for D in MAP_STYLE] + ["without the pump"], loc="upper left", ncol=3,
               bbox_to_anchor=(0.04, 1.0))
    figures.save(fig, IMAGES, "fig2_map", [os.path.join(RESULTS, "map.json")])


CLOUDS = {"D1": (("no pump, " + run.NEAR_ZERO, "white"), ("pump, " + run.NEAR_ZERO, "0.75"), ("pump, " + run.CLOCK, None)),
          "D2": (("no pump, " + run.HIGH, "white"), ("pump, " + run.CLOCK, None))}


def sublevel_figure(d):
    """the population of every ground sublevel and its share of <n>, for the clouds of CLOUDS"""
    fig, axs = style.figure("two", 11.0, nrows=2, ncols=2)
    fig.subplots_adjust(left=0.08, right=0.985, bottom=0.09, top=0.92, wspace=0.22, hspace=0.42)
    names = [n for n in SUB if n not in ("2,-1", "2,+0")]
    k = np.arange(len(names))
    for i, line in enumerate(run.LINES):
        r, here = rows_of(d, line), CLOUDS[line]
        w = 0.8 / len(here)
        for b, (name, face) in enumerate(here):
            g = r[name]["ground"]
            kw = dict(width=0.9 * w, edgecolor=INK[line], lw=0.8, facecolor=face or INK[line], label=name)
            at = k + (b - 0.5 * (len(here) - 1)) * w
            axs[i][0].bar(at, [g[n]["pop"] for n in names], **kw)
            axs[i][1].bar(at, [g[n]["pop"] * (g[n]["n"] or 0.0) * 100 for n in names], **kw)
        axs[i][0].set(ylabel="population after 10 ms", yscale="log", ylim=(1e-4, 1.5), title="%s line" % line)
        axs[i][1].set(ylabel="share of ⟨n⟩ (10⁻²)", title="%s line" % line)
        axs[i][1].legend(loc="upper right")
        for j in (0, 1):
            axs[i][j].set_xticks(k, [SUB[n] for n in names])
            axs[i][j].set_xlabel("ground sublevel")
            style.panel(axs[i][j], "abcd"[2 * i + j], y=1.03)
    figures.save(fig, IMAGES, "fig4_sublevels", [os.path.join(RESULTS, "final.json")])


def field_figure(d):
    """<n> of the cloud against the field along the fiber, without the pump and with it, and with every tone held around the clock field"""
    fig, axs = style.figure("two", 7.0, ncols=2, sharey=True)
    fig.subplots_adjust(left=0.08, right=0.985, bottom=0.16, top=0.85, wspace=0.08)
    kinds = (("without the pump", dict(mfc="white", ls=style.DASHED, marker="o")), ("with the pump", dict(ls="-", marker="o")), ("tones held", dict(ls="none", marker="x", mew=1.2)))
    for ax, line, letter in zip(axs, run.LINES, "ab"):
        for name, kw in kinds:
            r = sorted((q for q in d["field"]["lines"][line] if q["name"] == name), key=lambda q: q["B_G"])
            ax.errorbar([q["B_G"] for q in r], [q["n_window"] for q in r], yerr=[q["sem_window"] for q in r], color=INK[line] if name != "tones held" else style.INK, ms=4,
                        lw=1.0, capsize=2, **kw)
        ax.set_xscale("symlog", linthresh=0.1, linscale=0.6)
        ax.set(yscale="log", ylim=(1e-2, 1.0), xlabel="magnetic field B (G)", title="%s line" % line)
        ax.set_xticks([0, 0.1, 1, 10], ["0", "0.1", "1", "10"])
        style.panel(ax, letter, y=1.04)
    axs[0].set_ylabel("⟨n⟩ from 7 to 10 ms")
    fig.legend([Line2D([], [], color=style.INK, ms=4, lw=1.0, **kw) for _, kw in kinds],
               ["without the pump", "with the pump", "with the pump, tones held while the field moves"], loc="upper left", ncol=3, bbox_to_anchor=(0.06, 1.0))
    figures.save(fig, IMAGES, "fig5_field", [os.path.join(RESULTS, "field.json")])


def clouds_figure(d):
    """(a) <n> after 10 ms and (b) the atoms lost of the final clouds on both lines: without a pump, with the pump, with a pump resonant at every distance from the axis and from an
    even start over the eight ground sublevels"""
    clock = "pump, " + run.CLOCK
    rows = (("no pump, optimum of the line", lambda l, p, e: p[NONE[l]]), ("no pump, clock field", lambda l, p, e: p[NONE_CLOCK]), ("pump, near zero field", lambda l, p, e: p.get(PUMP)),
            ("pump, clock field", lambda l, p, e: p[clock]), ("pump resonant at every distance", lambda l, p, e: d["reach"]["lines"][l]["row"]),
            ("even start, no pump", lambda l, p, e: e[NONE[l]]), ("even start, pump, clock field", lambda l, p, e: e[clock]))
    fig, axs = style.figure("two", 6.6, ncols=2, sharey=True, gridspec_kw=dict(width_ratios=[1.6, 1]))
    fig.subplots_adjust(left=0.215, right=0.985, bottom=0.165, top=0.86, wspace=0.06)
    y = np.array([0, 1, 2, 3, 4.4, 5.8, 6.8])
    for line, dy, kw in (("D1", -0.14, dict(marker="o")), ("D2", 0.14, dict(marker="s", mfc="white", mew=1.1))):
        p, e = rows_of(d, line), rows_of(d, line, "even")
        for yi, (_, pick) in zip(y, rows):
            r = pick(line, p, e)
            if r:
                axs[0].errorbar([r["n_10ms"]], [yi + dy], xerr=[r["sem"]], color=INK[line], ms=4.8, lw=1.0, capsize=2, ls="none", zorder=3, **kw)
                axs[1].plot([100 * r["lost_10ms"]], [yi + dy], color=INK[line], ms=4.8, ls="none", zorder=3, **kw)
    for ax, letter in zip(axs, "ab"):
        for yi in y:
            ax.axhline(yi, color=style.LIGHT, lw=0.4, zorder=0)
        ax.tick_params(axis="y", which="both", left=False)
        style.panel(ax, letter, y=1.03)
    axs[0].set(xscale="log", xlim=(0.01, 1), ylim=(7.4, -0.6), xlabel="⟨n⟩ after 10 ms")
    axs[0].set_xticks([0.01, 0.1, 1], ["0.01", "0.1", "1"])
    axs[1].set(xlim=(0, 12), xlabel="atoms lost (percent)")
    figures.row_names(axs[0], y, [name for name, _ in rows])
    fig.legend([Line2D([], [], color=INK["D1"], marker="o", ls="none", ms=4.8), Line2D([], [], color=INK["D2"], marker="s", mfc="white", mew=1.1, ls="none", ms=4.8)], ["D1 line", "D2 line"],
               loc="upper right", ncol=2, bbox_to_anchor=(0.985, 1.0))
    figures.save(fig, IMAGES, "fig3_clouds", [os.path.join(RESULTS, n) for n in ("final.json", "reach.json")])


def radius_figure(d):
    """(a) <n> after 10 ms of the atoms in |1,-1> against their distance from the axis, without the pump and with it, from the joint record of core.ensemble; (b) the narrow
    resonance and the red sideband across the core at the settings of the D1 line"""
    fig, (ax, bx) = style.figure("two", 6.4, ncols=2)
    fig.subplots_adjust(left=0.08, right=0.985, bottom=0.18, top=0.93, wspace=0.24)
    middle = np.append(EN.RADII_UM[:-1] + 0.5 * np.diff(EN.RADII_UM), np.nan)
    for line, name, label, kw in (("D1", NONE["D1"], "D1 line, no pump, near zero field", dict(marker="o", mfc="white", ls=style.DASHED)), ("D1", PUMP_CLOCK, "D1 line, pump, clock field", dict(marker="o", ls="-")),
                                  ("D2", PUMP_CLOCK, "D2 line, pump, clock field", dict(marker="s", mfc="white", ls="-"))):
        rings = rows_of(d, line)[name]["joint"]["1,-1"]
        keep = [i for i, r in enumerate(rings) if sum(r) > 0.01]                      # the rings that hold more than a hundredth of the atoms
        ax.plot(middle[keep], [100 * sum(k * v for k, v in enumerate(rings[i])) / sum(rings[i]) for i in keep], color=INK[line], ms=4, lw=1.0, label=label, **kw)
    ax.set(xlabel="distance from the axis (µm)", ylabel="⟨n⟩ of the atoms in |1,−1⟩ (10⁻²)", xlim=(0, 20), ylim=(0, 6.2))
    ax.legend(loc="upper left", frameon=False)
    p, x, r = EN.problem("D1"), run.base("D1")[:7], np.linspace(0.0, 18.0, 37)
    q = [CL.local_resonance(p, x, a) for a in r]
    e, w = np.array([v["epsilon_kHz"] for v in q]), np.array([v["gamma_plus_kHz"] for v in q])
    bx.fill_between(r, e - w / 2, e + w / 2, color=style.COLOR["control"], alpha=0.25, lw=0)
    bx.plot(r, e, color=style.COLOR["control"], lw=style.DATA_PT)
    bx.axhline(0, color=style.INK, lw=style.FRAME_PT, ls=style.DASHED)
    bx.text(17.8, 6, "red sideband of the atom", ha="right", va="bottom", fontsize=style.TEXT_MIN_PT)
    bx.set(xlabel="distance from the axis (µm)", ylabel="narrow resonance from\nthe red sideband (kHz)", xlim=(0, 18))
    bx.yaxis.set_major_formatter(style.plt.FuncFormatter(lambda v, _: minus("%g" % v)))
    for a, letter in zip((ax, bx), "ab"):
        style.panel(a, letter, y=1.02)
    figures.save(fig, IMAGES, "fig6_radius", [os.path.join(RESULTS, "final.json"), os.path.join(os.path.dirname(HERE), "10_trajectories", "results", "optimum.json")])


def direction_figure(d):
    """<n> of the cloud of the D1 line with the pump on the way from its settings to those of the optimum that one atom on the axis has with the pump"""
    rows = d["direction"]["rows"]
    fig, ax = style.figure("one", 5.6)
    fig.subplots_adjust(left=0.17, right=0.965, bottom=0.2, top=0.95)
    ax.errorbar([r["way"] for r in rows], [100 * r["n_window"] for r in rows], yerr=[100 * r["sem_window"] for r in rows], color=INK["D1"], marker="o", ms=4.5, lw=1.0, capsize=2)
    ax.set(xlabel="part of the way to the optimum on the axis", ylabel="⟨n⟩ from 7 to 10 ms (10⁻²)", ylim=(0, None))
    ax.xaxis.set_major_formatter(style.plt.FuncFormatter(lambda v, _: minus("%g" % v)))
    figures.save(fig, IMAGES, "figV1_direction", [os.path.join(RESULTS, "direction.json")])


# the tables ----------------------------------------------------------------------------------------------------------------------------------
def change(r):
    """the change of <n> (percent) of a cloud from the first one, with its standard error from the pairs of trajectories"""
    a = r["n_10ms"] - r["difference"]
    return minus("%+.0f ± %.0f" % (100 * r["difference"] / a, 100 * r["difference_sem"] / a))


def settings_block(d):
    cols = [(line, name, r) for line in run.LINES for name, r in rows_of(d, line).items() if not name.startswith("no pump, clock")]
    out = ["| Setting | %s |" % " | ".join("%s, %s" % (line, name) for line, name, _ in cols), "|---|" + "---|" * len(cols)]
    q = [(PU.PumpProblem(line, "laser", r["pump"]), np.array(r["x"], float), name.startswith("pump"), r["pump"]) for line, name, r in cols]
    s = [p.describe(d1.FieldProblem.settings(p, x[:7])) for p, x, _, _ in q]
    row = lambda name, f: out.append("| %s | %s |" % (name, " | ".join(minus(f(a, b)) for a, b in zip(q, s))))
    row("magnetic field B", lambda a, b: "%.0f mG" % (1e3 * a[1][6]) if a[1][6] < 1 else "%.2f G" % a[1][6])
    row("detuning of the control Δ/2π", lambda a, b: "%.0f MHz" % b["Delta_MHz"])
    row("probe ratio Ω_p/Ω_c", lambda a, b: "%.3f" % b["ratio"])
    row("control Ω_c/2π", lambda a, b: "%.1f MHz" % b["Omega_c_MHz"])
    row("two-photon detuning δ_eff/2π", lambda a, b: "%+.0f kHz" % b["delta_eff_kHz"])
    row("pump: line, detuning on the axis", lambda a, b: "%s, %+.0f MHz" % (a[3], a[1][7]) if a[2] else "none")
    row("pump: excitation rate of \\|1,0⟩ on the axis, on resonance", lambda a, b: "%s s⁻¹" % sci(resonant_rate(a[0], a[1]), 1) if a[2] else "none")
    row("pump: power", lambda a, b: power_text(pump_power_W(a[0], a[1])) if a[2] else "none")
    return "\n".join(out)


def resonant_rate(p, x):
    """the rate (1/s) at which the pump excites |1,0> on the axis when it is resonant there"""
    y = np.array(x, float)
    y[7] = 0.0
    return PU.emptying_rate(p, y)[(1, 0)]


def pump_rabi(p, x):
    """Omega/2pi (MHz) of the pump on |1,0> -> |1',-1> on the axis"""
    line = p.pump_line or p.line
    S = d1.Structure(float(x[6]), p.U_MHz, 0.0, line, "full" if line == "D2" else "diagonal")
    return float(10 ** x[8] * S.a(-1, (1, 0), (1, -1)))


def pump_power_W(p, x):
    """the power (W) of the pump in the fiber: trap.power_W takes a Rabi frequency on the D1 line, whose dipole the ratio of the lines corrects"""
    line = p.pump_line or p.line
    return float(trap.power_W(10 ** x[8], 1.0) / d1.Structure(0.0, 0.0, 0.0, line).dipole_ratio ** 2)


def returned_rate(line, x):
    """the rate (1/s) at which the pump on the cooling line, returned by the acousto-optic modulator as sigma+ light, excites |1,-1> on the axis"""
    p = PU.PumpProblem(line, "laser", line, pump_return=10 ** x[5])
    s = p.settings(x)
    S = p.model_at(x[6]).S
    t = next(t for t in s.tones(p.model_at(x[6]))[0] if t.name == "pump laser, returned")
    Om = d1.TWO_PI * t.rabi0_MHz * S.L[t.q][:, S.g[(1, -1)]]
    D = d1.TWO_PI * (t.f_MHz - (S.Ee - S.Eg[S.g[(1, -1)]]))
    return float((S.gamma * Om ** 2 / (S.gamma ** 2 + 2 * Om ** 2 + 4 * D ** 2)).sum() * 1e6)


def ring_n(row, lo, hi):
    """<n> after 10 ms of the atoms in |1,-1> between lo and hi (um) from the axis, from the joint record of core.ensemble"""
    rings = [r for a, r in zip(EN.RADII_UM, row["joint"]["1,-1"]) if lo <= a < hi]
    return sum(k * v for r in rings for k, v in enumerate(r)) / sum(v for r in rings for v in r)


NONE = {line: "no pump, " + run.OPTIMUM[line] for line in run.LINES}
NONE_CLOCK, PUMP, PUMP_CLOCK = "no pump, " + run.CLOCK, "pump, " + run.NEAR_ZERO, "pump, " + run.CLOCK


def finer_change(a, b):
    """the change of <n> between 7 and 10 ms from the cloud a to the cloud b in percent, the errors added in quadrature"""
    return minus("%+.0f ± %.0f" % (100 * (b["n_window"] / a["n_window"] - 1), 100 * np.hypot(a["sem_window"], b["sem_window"]) / a["n_window"]))


def page_values(d):
    v = {}
    B = float(run.base("D1")[6])
    for line in run.LINES:
        q = PU.pump_cycle(line, B, trap.depth_MHz())
        low = line.lower()
        v.update({"dark_" + low: sci(1 / q["rates"][(1, -1)], 1), "photons_" + low: "%.1f" % q["photons"][0], "home_" + low: "%.0f" % (100 * q["ends"][0][(1, -1)])})
    axis = O.load(os.path.join(os.path.dirname(os.path.dirname(HERE)), "images"), "optics.json")["configs"]            # one atom on the axis, docs/OPTICS.md
    p, x = EN.problem("D1"), run.base("D1")[:7]                           # where the narrow resonance meets the red sideband on the D1 line
    offset = lambda r: CL.local_resonance(p, x, r)["epsilon_kHz"]
    edge = CL.local_resonance(p, x, 15.0)
    v.update(axis_gain="%.1f" % (axis["present"]["n_10ms"] / axis["present_pump"]["n_10ms"]), radial="%.1f" % trap.radial_frequency_kHz(),
             edge="%.0f" % abs(trap.depth_MHz() * (1 + abs(KC.ALPHA_5P12_1064) / KC.ALPHA_5S_1064)), clock="%.2f" % par.CLOCK_FIELD_G, near_zero="%.0f" % (1e3 * B),
             meets="%.1f" % brentq(offset, 0.0, 15.0), below="%.0f" % -edge["epsilon_kHz"], width="%.0f" % edge["gamma_plus_kHz"])
    share = lambda q: "%.0f" % (100 * q["ground"]["1,-1"]["pop"] * q["ground"]["1,-1"]["n"] / sum(g["pop"] * g["n"] for g in q["ground"].values()))
    hot = lambda q: two_figures(100 * (q["ground"]["1,+0"]["pop"] + q["ground"]["1,+1"]["pop"]))
    for line in run.LINES:
        low, r, e = line.lower(), rows_of(d, line), rows_of(d, line, "even")
        a, b = r[NONE[line]], r[PUMP_CLOCK]
        v.update({"n0_" + low: pm(a["n_10ms"], a["sem"]), "n1_" + low: pm(b["n_10ms"], b["sem"]), "off_" + low: pm(r[NONE_CLOCK]["n_10ms"], r[NONE_CLOCK]["sem"]),
                  "change_" + low: change(b), "factor_" + low: two_figures(a["n_10ms"] / b["n_10ms"]), "off_factor_" + low: two_figures(r[NONE_CLOCK]["n_10ms"] / a["n_10ms"]),
                  "gain_" + low: two_figures(r[NONE_CLOCK]["n_10ms"] / b["n_10ms"]), "hot0_" + low: hot(a), "hot1_" + low: hot(b),
                  "home1_" + low: "%.0f" % (100 * b["ground"]["1,-1"]["pop"]), "nclock0_" + low: sci(a["ground"]["1,-1"]["n"], 1),
                  "nclock1_" + low: sci(b["ground"]["1,-1"]["n"], 1), "share0_" + low: share(a), "share1_" + low: share(b), "nleak0_" + low: sci(a["ground"]["1,+0"]["n"], 1), "nleak1_" + low: two_figures(b["ground"]["1,+0"]["n"]),
                  "lost0_" + low: "%.1f" % (100 * a["lost_10ms"]), "lost1_" + low: "%.1f" % (100 * b["lost_10ms"]), "pumpline_" + low: b["pump"],
                  "even0_" + low: pm(e[NONE[line]]["n_10ms"], e[NONE[line]]["sem"]), "even1_" + low: pm(e[PUMP_CLOCK]["n_10ms"], e[PUMP_CLOCK]["sem"]),
                  "mid1_" + low: sci(ring_n(b, 5.0, 10.0), 1), "far1_" + low: sci(ring_n(b, 10.0, 25.0), 1),
                  "pump_power_" + low: power_text(pump_power_W(PU.PumpProblem(line, "laser", b["pump"]), np.array(b["x"])))})
        v["returned_" + low] = two_figures(returned_rate(line, np.array(b["x"])))                 # the returned pump of a laser on the cooling line, which the model leaves out
        w = d["reach"]["lines"][line]["row"]
        v["reach_" + low] = pm(w["n_10ms"], w["sem"])
        f = d["field"]["lines"][line]
        pick = lambda name, lo, hi: [q["n_window"] for q in f if q["name"] == name and lo <= q["B_G"] <= hi]
        near = next(q["n_window"] for q in f if q["name"] == "without the pump" and abs(q["B_G"] - a["x"][6]) < 1e-9)
        at = next(q for q in f if q["name"] == "with the pump" and abs(q["B_G"] - par.CLOCK_FIELD_G) < 1e-9)
        here = at["n_window"]
        far = pick("without the pump", 0.2, 10.0)

        def held(dB):
            """the largest change (percent) at the field errors +-dB with every tone held, with the errors of the two clouds in quadrature"""
            q = max((q for q in f if q["name"] == "tones held" and abs(abs(q["error_G"]) - dB) < 1e-9), key=lambda q: abs(q["n_window"] / here - 1))
            return minus("%+.0f ± %.0f" % (100 * (q["n_window"] / here - 1), 100 * np.hypot(q["sem_window"] / here, q["n_window"] * at["sem_window"] / here ** 2)))
        v.update({"rise0_lo_" + low: two_figures(min(far) / near), "rise0_hi_" + low: two_figures(max(far) / near),
                  "rise1_" + low: "%.1f" % (max(pick("with the pump", 0.0, 10.0)) / here), "held03_" + low: held(0.3), "held1_" + low: held(1.0)})
    v.update({"finer_" + line.lower(): finer_change(rows_of(d, line)[PUMP_CLOCK], d["numerics"]["lines"][line]["row"]) for line in run.LINES})
    v.update(pumped_f2="%.0f" % (100 * sum(PU.pump_cycle("D1", B, trap.depth_MHz())["ends"][0][(2, m)] for m in range(-2, 3))))
    v["peak1_d2"] = two_figures(max(q["n_window"] for q in d["field"]["lines"]["D2"] if q["name"] == "with the pump"))
    both = [rows_of(d, line) for line in run.LINES]
    v.update(lines0="%.1f" % (both[1][NONE["D2"]]["n_10ms"] / both[0][NONE["D1"]]["n_10ms"]), lines1="%.1f" % (both[1][PUMP_CLOCK]["n_10ms"] / both[0][PUMP_CLOCK]["n_10ms"]))
    # a stray field across the fiber: the tilt of the total field, and the pi component of the pump, resonant with |1,-1> -> |1',-1>
    on, stray = both[0][PUMP_CLOCK], 0.05
    field7 = O.load(os.path.join(os.path.dirname(HERE), "07_f1_interference", "results"), "optimum.json")["settings"]["B_G"]
    p1, x1, tilt = PU.PumpProblem("D1", "laser", on["pump"]), np.array(on["x"], float), np.arctan(stray / par.CLOCK_FIELD_G)
    v.update(stray="%.0f" % (1e3 * stray), tilt_clock="%.1f" % np.degrees(tilt), tilt_zero="%.0f" % np.degrees(np.arctan(stray / field7)),
             tilt_rate=two_figures(resonant_rate(p1, x1) * np.sin(tilt) ** 2 / 2), pump_dark=two_figures(PU.emptying_rate(p1, x1)[(1, -1)]))
    z = rows_of(d, "D1")[PUMP]
    ten = O.load(os.path.join(os.path.dirname(HERE), "10_trajectories", "results"), "trajectories.json")
    a = rows_of(d, "D1")[NONE["D1"]]
    v.update(change_zero=change(z), hot_zero=hot(z), n_zero=pm(z["n_10ms"], z["sem"]),
             fast_z="%.1f" % (abs(a["n_10ms"] - ten["n_10ms"]) / np.hypot(a["sem"], ten["sem_10ms"])), mid0_d1=sci(ring_n(a, 5.0, 10.0), 1),
             far0_d1=sci(ring_n(a, 10.0, 25.0), 1))
    whole, half = rows_of(d, "D2")[PUMP_CLOCK], d["block"]["row"]               # the second route to the pumped cloud of the D2 line
    v.update(whole_d2=pm(whole["n_window"], whole["sem_window"]), block_d2=pm(half["n_window"], half["sem_window"]), tensor_d2="%.0f" % (100 * (whole["n_window"] / half["n_window"] - 1)))
    rows = [r for m in d["map"]["maps"].values() for r in m]
    v.update(window_sem="%.1f" % np.median([r["sem_window"] / r["sem"] for r in rows]), window_bias="%.2f" % (np.mean([r["n_window"] for r in rows]) / np.mean([r["n_10ms"] for r in rows])))
    way = {r["way"]: r for r in d["direction"]["rows"]}
    v.update(way_factor="%.1f" % (way[1.0]["n_window"] / way[0.0]["n_window"]), way_count="{:,}".format(d["direction"]["count"]))
    return v


def page_content():
    d = load("map", "final", "field", "reach", "block", "numerics", "direction")
    nav = lambda page: pages.nav_block(HERE, page)
    contents = lambda page: pages.contents_block(os.path.join(HERE, page))
    values = page_values(d)
    content = {"README.md": (dict(nav=nav("README.md"), settings=settings_block(d)), values),
               "APPENDIX.md": (dict(nav=nav("APPENDIX.md"), contents=contents("APPENDIX.md")), values),
               "VALIDATION.md": (dict(nav=nav("VALIDATION.md"), contents=contents("VALIDATION.md")), values)}
    return pages.restrict(HERE, content)


if __name__ == "__main__":
    data = load("map", "final", "field", "reach", "direction")
    for draw in (resonance_figure, map_figure, clouds_figure, sublevel_figure, field_figure, radius_figure, direction_figure):
        draw(data)
    pages.sync_all(HERE, page_content())
