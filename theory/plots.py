"""The figures of the theory and the generated parts of its pages, from results/theory.json, which run.py writes, and from the results of
chapters 6 and 7, whose optima the pages on the magnetic field and on the four paths read:

    python plots.py

Closed forms are drawn in the color of core.style for closed forms, an exact computation in black, the clock Lambda system in vermilion and
the second one in reddish purple, as in the level schemes, and the probe and the control in their colors. README.md gives an overview of
the seven steps of the theory, the table of the closed forms at the settings of the illustration and the list of the parts. Each part holds
the derivations of its topic with their figures on a page of its own (core.pages.PART_PAGES), with the appendix and the validation beside
them. The tables and the numbers quoted on the pages are rewritten by core/pages.py from page_content(), which checks.py compares with the
pages."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads, so that a redraw is byte-identical
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import numpy as np
import matplotlib.ticker
from matplotlib.lines import Line2D
from matplotlib.patches import FancyBboxPatch
from matplotlib.ticker import LogLocator, NullFormatter, FixedLocator

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
sys.path.insert(0, HERE)
import config                                                            # noqa: E402
from core import beat, style, figures, pages, optimize, trap, structure, threelevel as T, dressed as Dm, constants as K   # noqa: E402
from run import RESULTS                                    # noqa: E402

IMAGES = os.path.join(HERE, "images")
SOURCE = [os.path.join(RESULTS, "theory.json")]
CH6 = os.path.join(ROOT, "chapters", "06_second_dark_state", "results")
CH7 = os.path.join(ROOT, "chapters", "07_f1_interference", "results")
FIELD_SOURCE = SOURCE + [os.path.join(CH6, "optimum.json"), os.path.join(CH7, "optimum.json"), os.path.join(CH7, "field_sweep.json")]
# the pages of the theory and the generated blocks of each; every page also quotes the values it marks (core.pages.restrict)
PAGES = {"README.md": ("illustration",), **{page: () for page in pages.PART_PAGES[os.path.basename(HERE)]}, "APPENDIX.md": (),
         "VALIDATION.md": ()}
CF, EX, GUIDE, LIGHT = style.COLOR["closed form"], style.COLOR["diagonalization"], style.MUTED, style.LIGHT
CLOCK, SECOND = style.COLOR["interference sublevel"], style.COLOR["second dark state"]
PROBE, CONTROL = style.COLOR["probe"], style.COLOR["control"]
DOTTED, DASHDOT, DASHED = (0, (1, 1.5)), (0, (5, 1.5, 1, 1.5)), style.DASHED
RATIO_LABEL = "Ω$^2$/[4ω$_z$(Δ + ω$_z$)]"          # 1 at the cooling condition, Eq. (T.26), where the light shift of the narrow state is omega_z
THIN = 0.8
WEAK_RMAX, WEAK_TOL = 0.02, 1e-3     # the identity of Eq. (T.23) holds within WEAK_TOL for probe ratios up to WEAK_RMAX (checks.py)


def _exact(ax, x, y, **kw):
    """the points of an exact computation: open black circles"""
    ax.plot(x, y, ls="none", marker="o", ms=3.2, mfc="none", mec=EX, mew=0.7, **kw)


EXACT = Line2D([], [], ls="none", marker="o", ms=3.2, mfc="none", mec=EX, mew=0.7)


def _phase(A):
    """the phase of the response -A in units of pi, continuous and within [0, 2) at its lower end, as in the Fano figures of the chapters
    (core.figures)"""
    phi = np.unwrap(np.angle(-np.asarray(A)))
    return (phi - 2 * np.pi * np.floor(phi[0] / (2 * np.pi) + 0.25)) / np.pi


def _phase_axis(ax):
    ax.set(ylim=(-0.15, 2.15), yticks=[0, 0.5, 1, 1.5, 2], yticklabels=["0", "0.5", "1", "1.5", "2"], ylabel="phase of −A (π)")


def _log_ticks(ax, axis="y", numticks=8):
    a = ax.yaxis if axis == "y" else ax.xaxis
    a.set_major_locator(LogLocator(numticks=numticks))
    a.set_minor_formatter(NullFormatter())


def _legend(fig, handles, labels, ncol, y=1.0, x=0.5, loc="upper center"):
    fig.legend(handles, labels, loc=loc, ncol=ncol, bbox_to_anchor=(x, y), handlelength=2.2, columnspacing=1.2)


# the figures of the theory -------------------------------------------------------------------------------------------------------------
def two_level_figure(t):
    d = t["two_level"]
    fig, axs = style.figure("two", 6.6, ncols=2)
    fig.subplots_adjust(left=0.08, right=0.98, bottom=0.19, top=0.8, wspace=0.3)
    ax = axs[0]
    x = np.array(d["D_lin_MHz"])
    ax.plot(x, d["E_up_MHz"], color=CF)
    ax.plot(x, d["E_down_MHz"], color=CF)
    ax.plot(x, x, color=GUIDE, lw=THIN, ls=DASHED)
    ax.plot(x, 0 * x, color=GUIDE, lw=THIN, ls=DASHED)
    Om = d["Omega_MHz"]
    ax.add_patch(style.Arrow((0.0, -0.5 * Om), (0.0, 0.5 * Om), head="both", color=GUIDE, lw=0.6))
    ax.text(-2.0, 4.0, "Ω", fontsize=style.TICK_PT, color=GUIDE, ha="right", va="center", bbox=dict(fc="white", ec="none", pad=0.3))
    ax.text(-50, -38, "|g⟩", fontsize=style.TICK_PT, color=GUIDE, ha="center", va="bottom")
    ax.text(-57, 2.5, "|e⟩", fontsize=style.TICK_PT, color=GUIDE, ha="left", va="bottom")
    ax.set(xlim=(-60, 60), ylim=(-70, 70), xlabel="detuning D/2π (MHz)", ylabel="energy E/h (MHz)")
    ax = axs[1]
    D = np.array(d["D_MHz"])
    ax.plot(D, d["shift_MHz"], color=CF)
    ax.plot(D, d["rate_MHz"], color=CF, ls=DASHED)
    G = t["Gamma_MHz"] * 2 * np.pi
    ax.plot(D, Om ** 2 / (4 * D), color=GUIDE, lw=THIN, ls=DOTTED)
    ax.plot(D, G * Om ** 2 / (4 * D ** 2) / (2 * np.pi), color=GUIDE, lw=THIN, ls=DOTTED)
    a = d["at_Delta"]
    ax.axvline(a["D_MHz"], color=LIGHT, lw=0.6, zorder=0)
    ax.axhline(1e-3 * t["omega_z_kHz"], color=GUIDE, lw=THIN, ls=DASHED)
    ax.plot([a["D_MHz"]] * 2, [1e-3 * a["shift_kHz"], 1e-3 * a["rate_kHz"]], ls="none", marker="o", ms=3.5, color=CF)
    ax.text(1.3, 1.25e-3 * t["omega_z_kHz"], "ω$_z$/2π", fontsize=style.TEXT_MIN_PT, color=GUIDE, ha="left", va="bottom")
    ax.set(xscale="log", yscale="log", xlim=(1.0, 3000.0), ylim=(1e-4, 20.0), xlabel="detuning D/2π (MHz)", ylabel="frequency/2π (MHz)")
    _log_ticks(ax)
    for ax, letter in zip(axs, "ab"):
        style.panel(ax, letter, y=1.04)
    handles = [Line2D([], [], color=CF), Line2D([], [], color=GUIDE, lw=THIN, ls=DASHED), Line2D([], [], color=CF, ls=DASHED),
               Line2D([], [], color=GUIDE, lw=THIN, ls=DOTTED)]
    _legend(fig, handles, ["(a) dressed states, (b) light shift of |g⟩", "(a) uncoupled states, (b) ω$_z$",
                           "(b) scattering rate Γ$_{sc}$", "(b) Ω²/4D and ΓΩ²/4D²"], 2)
    figures.save(fig, IMAGES, "fig1_two_level", SOURCE)


def interference_figure(t):
    d = t["interference"]
    fig, axs = style.figure("two", 6.4, ncols=2)
    fig.subplots_adjust(left=0.08, right=0.98, bottom=0.2, top=0.8, wspace=0.3)
    ax = axs[0]
    phi = np.array(d["phi"]) / np.pi
    ax.plot(phi, d["probe"], color=PROBE, ls=DASHED)
    ax.plot(phi, d["control_re"], color=CONTROL, ls=DOTTED)
    ax.plot(phi, d["total"], color=CLOCK)
    ax.axhline(0.0, color=LIGHT, lw=0.6, zorder=0)
    ax.text(0.03, 2.05, "bright", fontsize=style.TEXT_MIN_PT, ha="left", va="bottom")
    ax.text(0.97, 0.12, "dark", fontsize=style.TEXT_MIN_PT, ha="right", va="bottom")
    ax.set(xlim=(0, 2), ylim=(-1.2, 2.45), xticks=[0, 0.5, 1, 1.5, 2], xlabel="relative phase Φ (π)", ylabel="amplitude (Ω$_p$Ω$_c$/2Ω)")
    ax = axs[1]
    z = np.array(d["z_over_lambda"])
    ax.plot(z, np.maximum(d["counter"], 1e-12), color=CLOCK)
    ax.plot(z, np.maximum(d["co"], 1e-12), color=CLOCK, ls=DASHED)
    ax.axvline(d["z0_over_lambda"], color=GUIDE, lw=THIN, ls=DOTTED)
    ax.text(d["z0_over_lambda"] * 1.35, 0.9, "z$_0$", fontsize=style.TEXT_MIN_PT, color=GUIDE, ha="left", va="center")
    ax.set(yscale="log", xlim=(0, 1), ylim=(1e-7, 3.0), xlabel="position z/λ", ylabel="amplitude (Ω$_p$Ω$_c$/Ω)")
    _log_ticks(ax)
    for ax, letter in zip(axs, "ab"):
        style.panel(ax, letter, y=1.04)
    handles = [Line2D([], [], color=PROBE, ls=DASHED), Line2D([], [], color=CONTROL, ls=DOTTED), Line2D([], [], color=CLOCK),
               Line2D([], [], color=CLOCK, ls=DASHED)]
    _legend(fig, handles, ["(a) path of the probe", "(a) path of the control, real part", "(a) modulus of the sum, (b) counter-propagating fields",
                           "(b) co-propagating fields"], 2)
    figures.save(fig, IMAGES, "fig2_interference", SOURCE)


def dressed_figure(t):
    d = t["dressed"]
    fig, axs = style.figure("two", 7.4, ncols=2)
    fig.subplots_adjust(left=0.08, right=0.98, bottom=0.17, top=0.72, wspace=0.3)
    ax = axs[0]
    x = np.array(d["x"])
    ax.plot(x, d["narrow_over_Delta"], color=CF)
    ax.plot(x, d["broad_over_Delta"], color=CF, ls=DASHED)
    ax.plot(x, 0 * x, color=CLOCK, lw=THIN)
    ax.plot(x, -0.5 + 0.5 * x, color=GUIDE, lw=THIN, ls=DOTTED)
    ax.plot(x, -0.5 - 0.5 * x, color=GUIDE, lw=THIN, ls=DOTTED)
    ax.axvline(d["x_condition"], color=GUIDE, lw=THIN)
    ax.text(3.95, 0.08, "dark state", fontsize=style.TEXT_MIN_PT, color=CLOCK, ha="right", va="bottom")
    ax.set(xlim=(0, 4), ylim=(-3.2, 1.8), xlabel="Rabi frequency Ω/Δ", ylabel="energy from the dark state (Δ)")
    ax = axs[1]
    Om = np.array(d["Omega_MHz"])
    ax.plot(Om, d["shift_MHz"], color=CF)
    ax.plot(Om, Om ** 2 / (4 * d["Delta_MHz"]), color=GUIDE, lw=THIN, ls=DOTTED)
    ax.plot(Om, d["width_plus_MHz"], color=CF, ls=DASHED)
    ax.plot(Om, d["width_minus_MHz"], color=CF, ls=DASHDOT)
    ax.axhline(1e-3 * t["omega_z_kHz"], color=GUIDE, lw=THIN, ls=DASHED)
    ax.axvline(d["Omega_condition_MHz"], color=GUIDE, lw=THIN)
    ax.text(1.1, 1.25e-3 * t["omega_z_kHz"], "ω$_z$/2π", fontsize=style.TEXT_MIN_PT, color=GUIDE, ha="left", va="bottom")
    ax.set(xscale="log", yscale="log", xlim=(1, 100), ylim=(3e-5, 30), xlabel="Rabi frequency Ω/2π (MHz)", ylabel="frequency/2π (MHz)")
    _log_ticks(ax)
    for ax, letter in zip(axs, "ab"):
        style.panel(ax, letter, y=1.04)
    handles = [Line2D([], [], color=CF), Line2D([], [], color=CF, ls=DASHED), Line2D([], [], color=CF, ls=DASHDOT),
               Line2D([], [], color=GUIDE, lw=THIN, ls=DOTTED), Line2D([], [], color=GUIDE, lw=THIN)]
    _legend(fig, handles, ["narrow state: (a) energy, (b) light shift δ$_+$", "(a) broad state, (b) width γ$_+$ of the narrow state",
                           "(b) width γ$_-$ of the broad state", "(a) ±Ω/2 from −Δ/2, (b) Ω²/4Δ", "the cooling condition"], 2)
    figures.save(fig, IMAGES, "fig3_dressed_states", SOURCE)


def autler_townes_figure(t):
    d = t["autler_townes"]
    fig, axs = style.figure("two", 6.4, ncols=2)
    fig.subplots_adjust(left=0.08, right=0.98, bottom=0.2, top=0.84, wspace=0.3)
    ax = axs[0]
    x = np.array(d["near_MHz"])
    ax.plot(x, d["bare"], color=GUIDE, lw=THIN, ls=DOTTED)
    ax.plot(x, d["resonant"], color=CF)
    ax.set(xlim=(x[0], x[-1]), ylim=(0, 1.1), xlabel="two-photon detuning δ/2π (MHz)", ylabel="excitation rate S/S$_0$")
    ax.set_title("Δ = 0", fontsize=style.LABEL_PT)
    ax = axs[1]
    x = np.array(d["wide_MHz"])
    ax.plot(x, d["bare_wide"], color=GUIDE, lw=THIN, ls=DOTTED)
    ax.plot(x, np.maximum(d["detuned"], 1e-30), color=CF)
    ax.text(-250, 1.6, "broad", fontsize=style.TEXT_MIN_PT, ha="center", va="bottom")
    ax.text(0.0, 1.6, "narrow", fontsize=style.TEXT_MIN_PT, ha="center", va="bottom")
    ax.set(yscale="log", xlim=(-320, 40), ylim=(1e-6, 8.0), xlabel="two-photon detuning δ/2π (MHz)", ylabel="excitation rate S/S$_0$")
    _log_ticks(ax)
    ax.set_title("Δ/2π = %g MHz" % d["Delta_MHz"], fontsize=style.LABEL_PT)
    for ax, letter in zip(axs, "ab"):
        style.panel(ax, letter, y=1.04)
    _legend(fig, [Line2D([], [], color=CF), Line2D([], [], color=GUIDE, lw=THIN, ls=DOTTED)],
            ["with the control, Eq. (T.13)", "without the control"], 2)
    figures.save(fig, IMAGES, "fig4_autler_townes", SOURCE)


def fano_figure(t):
    f = t["fano"]
    style.setup()
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, 12.6 * style.CM))
    gs = fig.add_gridspec(2, 2, left=0.08, right=0.98, bottom=0.09, top=0.86, wspace=0.3, hspace=0.45)
    ax1, ax2, ax3 = fig.add_subplot(gs[0, 0]), fig.add_subplot(gs[0, 1]), fig.add_subplot(gs[1, :])
    x = np.array(f["zoom_MHz"]) * 1e3
    narrow = np.array(f["narrow_re"]) + 1j * np.array(f["narrow_im"])
    broad = np.array(f["broad_re"]) + 1j * np.array(f["broad_im"])
    total = narrow + broad
    for A, ls, lw in ((broad, DASHED, 1.0), (narrow, DOTTED, 1.0), (total, "-", 1.5)):
        ax1.plot(x, np.maximum(np.abs(A), 1e-30), color=CLOCK, ls=ls, lw=lw)
        ax2.plot(x, _phase(A), color=CLOCK, ls=ls, lw=lw)
    ax1.set(yscale="log", ylim=(1e-6, 3.0), ylabel="modulus 2|A|/S$_0$")
    _log_ticks(ax1)
    _phase_axis(ax2)
    S = np.array(f["zoom"])
    ax3.plot(x, np.maximum(S, 1e-30), color=CLOCK, lw=1.5)
    ax3.plot(x, np.maximum(f["form"], 1e-30), color=CF, ls=DASHED, lw=1.0)
    wz = f["omega_z_MHz"] * 1e3
    for xm, key, mk in ((wz, "red", "v"), (-wz, "blue", "^"), (0.0, "carrier", None)):
        if mk:
            ax3.plot([xm], [f["marks"][key]], marker=mk, ms=5, color=CLOCK, ls="none")
    ax3.set(yscale="log", ylim=(1e-9, 3.0), ylabel="excitation rate S/S$_0$")
    _log_ticks(ax3)
    for ax in (ax1, ax2, ax3):
        for xm in (-wz, 0.0, wz):
            ax.axvline(xm, color=LIGHT, lw=0.6, zorder=0)
        ax.set(xlim=(x[0], x[-1]), xlabel="two-photon detuning δ/2π (kHz)")
    import matplotlib.transforms as mt
    for xm, label in ((-wz, "blue"), (0.0, "carrier"), (wz, "red")):
        ax3.text(xm, 1.02, label, transform=mt.blended_transform_factory(ax3.transData, ax3.transAxes), fontsize=style.TEXT_MIN_PT,
                 ha="center", va="bottom")
    for ax, letter in zip((ax1, ax2, ax3), "abc"):
        style.panel(ax, letter, y=1.05)
    handles = [Line2D([], [], color=CLOCK, ls=DASHED), Line2D([], [], color=CLOCK, ls=DOTTED), Line2D([], [], color=CLOCK, lw=1.5),
               Line2D([], [], color=CF, ls=DASHED), Line2D([], [], marker="v", ms=5, color=CLOCK, ls="none"),
               Line2D([], [], marker="^", ms=5, color=CLOCK, ls="none")]
    _legend(fig, handles, ["broad dressed state, mostly |e⟩", "narrow dressed state, mostly |g$_2$⟩", "their sum: the Fano profile",
                           "(c) Eq. (T.16)", "(c) red sideband, cooling", "(c) blue sideband, heating"], 3)
    figures.save(fig, IMAGES, "fig5_fano", SOURCE)


def motion_figure(t):
    s, d = t["sidebands"], t["directions"]
    fig, axs = style.figure("two", 6.6, ncols=2)
    fig.subplots_adjust(left=0.08, right=0.98, bottom=0.19, top=0.8, wspace=0.3)
    ax = axs[0]
    n = np.array(s["n"])
    ax.plot(n[1:], np.array(s["red"])[1:], ls="none", marker="v", ms=3.5, color=EX)
    ax.plot(n, s["blue"], ls="none", marker="^", ms=3.5, color=EX)
    ax.plot(n[3:], np.array(s["red3"])[3:], ls="none", marker="v", ms=3.5, mfc="none", mec=EX, mew=0.7)
    ax.plot(n, s["blue3"], ls="none", marker="^", ms=3.5, mfc="none", mec=EX, mew=0.7)
    ax.plot(n[1:], np.array(s["red_ld"])[1:], color=CF, lw=THIN)
    ax.plot(n, s["blue_ld"], color=CF, lw=THIN, ls=DASHED)
    ax.set(yscale="log", xlim=(-0.5, n[-1] + 0.5), ylim=(1e-7, 10.0), xlabel="axial level n", ylabel="coupling (Ω$_p$Ω$_c$/2Ω)$^2$")
    _log_ticks(ax)
    ax = axs[1]
    tt = np.array(d["times_us"]) * 1e-3
    ax.plot(tt, d["counter"]["n_t"], color=EX)
    ax.plot(tt, d["co"]["n_t"], color=EX, ls=DASHED)
    ax.set(yscale="log", xlim=(0, 10), ylim=(3e-5, 5), xlabel="time (ms)", ylabel="⟨n⟩")
    _log_ticks(ax)
    for ax, letter in zip(axs, "ab"):
        style.panel(ax, letter, y=1.04)
    handles = [Line2D([], [], ls="none", marker="v", ms=3.5, color=EX), Line2D([], [], ls="none", marker="^", ms=3.5, color=EX),
               Line2D([], [], ls="none", marker="v", ms=3.5, mfc="none", mec=EX, mew=0.7), Line2D([], [], color=CF, lw=THIN),
               Line2D([], [], color=EX), Line2D([], [], color=EX, ls=DASHED)]
    _legend(fig, handles, ["(a) n → n − 1", "(a) n → n + 1", "(a) n → n ∓ 3", "(a) (2η)²n and (2η)²(n + 1)",
                           "(b) counter-propagating fields", "(b) co-propagating fields"], 3)
    figures.save(fig, IMAGES, "fig6_motion", SOURCE)


def rates_figure(t):
    r, d = t["rates"], t["detuning"]
    fig, axs = style.figure("two", 6.0, ncols=3)
    fig.subplots_adjust(left=0.07, right=0.99, bottom=0.2, top=0.9, wspace=0.45)
    p = r["ratio_axis"]
    label = dict(fontsize=style.TEXT_MIN_PT + 0.5, color=CF)
    ax = axs[0]
    ax.plot(p, r["A_minus"], color=CF)
    ax.plot(p, r["A_plus"], color=CF, ls=DASHED)
    ax.text(0.81, 300.0, "A$_-$", **label)
    ax.text(0.81, 0.3, "A$_+$", **label)
    ax.set(yscale="log", xlabel=RATIO_LABEL, ylabel="rate (s$^{-1}$)")
    ax = axs[1]
    ax.plot(p, r["n_ss"], color=CF)
    ax.axhline(r["floor"], color=GUIDE, lw=THIN, ls=DOTTED)
    ax.text(0.81, 1.6 * r["floor"], "(Γ/4Δ)$^2$", fontsize=style.TEXT_MIN_PT + 0.5, color=GUIDE)
    ax.set(yscale="log", xlabel=RATIO_LABEL, ylabel="stationary ⟨n⟩")
    ax = axs[2]
    D = np.array(d["Delta_MHz"])
    ax.plot(D, d["n_ss"], color=CF)
    ax.plot(D, np.array(d["width_kHz"]) / t["omega_z_kHz"], color=CF, ls=DASHED)
    ax.text(25.0, 4e-6, "stationary ⟨n⟩", **label)
    ax.text(150.0, 0.12, "γ$_+$/ω$_z$", **label)
    ax.set(xscale="log", yscale="log", xlabel="detuning Δ/2π (MHz)", ylabel="value at the cooling condition")
    for ax, letter in zip(axs, "abc"):
        style.panel(ax, letter, y=1.06)
    figures.save(fig, IMAGES, "fig7_rates", SOURCE)


def dynamics_figure(t):
    """the shared dynamics figure, from the rate equation at the cooling condition"""
    dyn = t["dynamics"]
    optima = {k: dict(times_us=dyn["times_us"], n_t=v["n_t"], start=dict(T_radial_uK=v["T_radial_uK"], T_axial_uK=v["T_axial_uK"]),
                      dynamics_times_us=dyn["dynamics_times_us"], populations=v["populations"]) for k, v in dyn["starts"].items()}
    figures.dynamics_figure(optima, IMAGES, SOURCE, name="fig8_dynamics")


def _level_color(F, m, excited):
    """the color of a sublevel: the clock Lambda system in vermilion, the second one in reddish purple, the others gray"""
    clock = {(1, -1), (2, 1)} if not excited else {(2, 0), (1, 0)}
    second = {(1, 0), (2, 2)} if not excited else {(2, 1), (1, 1)}
    return CLOCK if (F, m) in clock else SECOND if (F, m) in second else GUIDE


def zeeman_figure(t):
    z = t["zeeman"]
    B = np.array(z["B_G"])
    style.setup()
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, 12.4 * style.CM))
    gs = fig.add_gridspec(2, 2, left=0.08, right=0.98, bottom=0.09, top=0.84, wspace=0.3, hspace=0.45)
    axs = [fig.add_subplot(gs[i, j]) for i in range(2) for j in range(2)]
    groups = {"5S1/2": [((2, 2),), ((1, -1), (2, 1)), ((1, 0), (2, 0)), ((1, 1), (2, -1)), ((2, -2),)],
              "5P1/2": [((2, 2),), ((2, 1), (1, -1)), ((2, 0), (1, 0)), ((2, -1), (1, 1)), ((2, -2),)]}
    for ax, level, excited in ((axs[0], "5S1/2", False), (axs[1], "5P1/2", True)):
        E = np.array(z[level]["shift_MHz"])
        for k, (F, m) in enumerate(z["states"]):
            ax.plot(B, E[:, k], color=_level_color(F, m, excited), lw=1.0, ls="-" if F == 2 else DASHED)
        for grp in groups[level]:
            k = z["states"].index(list(grp[0]))
            ket = lambda F, m: "|%d%s,%s⟩" % (F, "′" if excited else "", ("%+d" % m).replace("+0", "0").replace("-", "−"))
            colors = {_level_color(F, m, excited) for F, m in grp}
            down = E[-1, k] < -0.1 * np.ptp(E)                 # below a line that falls, above one that rises or stays
            ax.text(B[-1] - 0.6, E[-1, k] + (-0.05 if down else 0.03) * np.ptp(E), ", ".join(ket(F, m) for F, m in grp),
                    fontsize=style.TEXT_MIN_PT, va="top" if down else "bottom", ha="right", color=colors.pop() if len(colors) == 1 else EX)
        span = 1.3 * np.max(np.abs(E))
        ax.set(xlim=(0, B[-1]), ylim=(-span, span), xlabel="field B (G)", ylabel="Zeeman shift/h (MHz)")
        ax.set_title("5S$_{1/2}$" if not excited else "5P$_{1/2}$", fontsize=style.LABEL_PT)
    ax = axs[2]
    near = np.array(z["near_G"])
    ax.plot(near, z["clock_kHz"], color=CLOCK)
    ax.plot(near, z["clock_expansion_kHz"], color=CF, ls=DASHED, lw=1.0)
    ax.axvline(z["clock_field_G"], color=GUIDE, lw=THIN, ls=DOTTED)
    ax.text(z["clock_field_G"] + 0.15, 4.0, "B$_0$", fontsize=style.TEXT_MIN_PT, color=GUIDE, ha="left", va="bottom")
    ax.set(xlim=(0, near[-1]), ylim=(-6, 12), xlabel="field B (G)", ylabel="shift of the clock pair/h (kHz)")
    ax = axs[3]
    Bs = np.array(z["slope_B_G"])
    ax.plot(Bs, np.abs(z["second_slope_Hz_per_mG"]), color=SECOND)
    ax.plot(Bs, np.maximum(np.abs(z["clock_slope_Hz_per_mG"]), 1e-3), color=CLOCK)
    ax.axvline(z["clock_field_G"], color=GUIDE, lw=THIN, ls=DOTTED)
    ax.set(yscale="log", xlim=(0, Bs[-1]), ylim=(0.1, 1e4), xlabel="field B (G)", ylabel="field sensitivity/h (Hz/mG)")
    _log_ticks(ax)
    for ax, letter in zip(axs, "abcd"):
        style.panel(ax, letter, y=1.05)
    handles = [Line2D([], [], color=GUIDE, lw=1.0), Line2D([], [], color=GUIDE, lw=1.0, ls=DASHED), Line2D([], [], color=CLOCK),
               Line2D([], [], color=SECOND), Line2D([], [], color=CF, ls=DASHED)]
    _legend(fig, handles, ["F = 2 or F′ = 2", "F = 1 or F′ = 1", "clock pair |1,−1⟩, |2,+1⟩ and its excited sublevels",
                           "second pair |1,0⟩, |2,+2⟩ and its excited sublevels", "(c) Eq. (T.33)"], 2)
    figures.save(fig, IMAGES, "fig9_zeeman", SOURCE)


def exit_rates(B, st):
    """the closed forms of the rates (1/s) at which the tones empty the sublevels into which |2',0> decays outside the clock pair, against the
    field B (G), at the settings st of an optimum (Omega_c, Omega_p on the transitions of the clock pair, Delta), with the detunings of
    Eq. (T.39): |1,0> by the probe, as the ground state of the second Lambda system at its two-photon detuning -delta_Z (core.dressed.absorption),
    |1,+1> by the probe alone, and |2,-1> by the control alone, each with the line strength of its transition"""
    MHZ = 2 * np.pi
    A = structure.absorption(0.0, 0.0)
    i = {g: k for k, g in enumerate(structure.STATES)}
    strength = lambda q, g, e: abs(A[q][i[e], i[g]] / A[q][i[(2, 0)], i[(1, -1) if q == 1 else (2, 1)]])
    x = K.MU_B_MHZ_PER_G * np.asarray(B) * MHZ
    Delta, Oc, Op, G = st["Delta_MHz"] * MHZ, st["Omega_c_MHz"] * MHZ, st["Omega_p_MHz"] * MHZ, T.GAMMA
    Dp = lambda m: Delta - 2.0 / 3.0 * (m + 1) * x                    # Eq. (T.39), the probe on |1,m> -> |2',m+1>
    Dc = lambda m: Delta - (1 - m) / 3.0 * x                          # and the control on |2,m> -> |2',m-1>
    two = lambda D, Om: G * 0.25 * Om ** 2 / (D ** 2 + 0.25 * G ** 2)
    out = {"1,0": Dm.absorption(Dp(0) - Dc(2), Dc(2), strength(-1, (2, 2), (2, 1)) * Oc, strength(1, (1, 0), (2, 1)) * Op, G),
           "1,+1": two(Dp(1), strength(1, (1, 1), (2, 2)) * Op), "2,-1": two(Dc(-1), strength(-1, (2, -1), (2, -2)) * Oc)}
    return {k: 1e6 * np.asarray(v) for k, v in out.items()}


def _groups(ground):
    """the populations after 10 ms of the clock pair, of |1,0>, of |1,+1> and of the other F = 2 sublevels, from the populations of the
    ground sublevels in the order of core.structure.STATES"""
    g = np.array([[np.nan] * 8 if row is None else row for row in ground])
    k = {s: n for n, s in enumerate(structure.STATES)}
    clock = g[:, k[(1, -1)]] + g[:, k[(2, 1)]]
    return {"clock": clock, "outside": 1.0 - clock, "1,0": g[:, k[(1, 0)]], "1,+1": g[:, k[(1, 1)]],
            "F2": sum(g[:, k[(2, m)]] for m in (-2, -1, 0, 2))}


def field_figure(t, ch):
    """(a) <n> after 10 ms of chapter 7 against the field, from 1 mG to 50 G, at the settings of its two optima, and (b) where the atoms are
    after 10 ms, at the settings of the optimum at high field (results/field_sweep.json of chapter 7); (c) the offset delta_Z of the second
    two-photon resonance against the field, with the two frequency scales it reaches at the two optima; (d) the closed forms of the rates at
    which the tones empty the sublevels into which the atoms leak, at the settings of the optimum at high field; (e) near zero field, the
    dark resonance and the narrow peak of each system against the field; (f) at high field, the detunings of the probe and the control from
    the transitions out of the leak sublevels"""
    import json
    fl, z = t["field"], t["zeeman"]
    with open(os.path.join(CH7, "field_sweep.json"), encoding="utf-8") as f:
        sweep = json.load(f)
    style.setup()
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, 24.0 * style.CM))
    gs = fig.add_gridspec(3, 2, left=0.08, right=0.98, bottom=0.045, top=0.815, wspace=0.3, hspace=0.45)
    ax0, axp = fig.add_subplot(gs[0, 0]), fig.add_subplot(gs[0, 1])
    ax1, axr = fig.add_subplot(gs[1, 0]), fig.add_subplot(gs[1, 1])
    ax2, ax3 = fig.add_subplot(gs[2, 0]), fig.add_subplot(gs[2, 1])
    Bs = np.array(sweep["fields_G"])
    B_hf = ch["hf_Delta_MHz"] / K.MU_B_MHZ_PER_G                     # Eq. (T.40)
    # (a) <n> against the field at the settings of the two optima
    for name, ls in (("low", "-"), ("high", DASHED)):
        n = np.array([np.nan if v is None else v for v in sweep["curves"][name]])
        ax0.plot(Bs, n, color=EX, ls=ls, marker="o", ms=2.0, lw=style.DATA_PT)
    ax0.plot([ch["B7"], ch["hf_B"]], [ch["o7"]["n_10ms"], ch["hf_n"]], marker="*", ms=8, color=EX, ls="none", zorder=5)
    # (b) the populations after 10 ms at the settings of the optimum at high field
    pops = _groups(sweep["ground"]["high"])
    for key, color, ls in (("outside", EX, "-"), ("1,0", SECOND, "-"), ("1,+1", PROBE, DASHED), ("F2", CONTROL, DOTTED)):
        axp.plot(Bs, np.maximum(pops[key], 1e-4), color=color, ls=ls, lw=style.DATA_PT)
    axp.set(yscale="log", ylim=(1e-4, 1.0), ylabel="population after 10 ms")
    _log_ticks(axp)
    # (d) the closed forms of the exit rates at the settings of the optimum at high field
    Bl = np.logspace(-3, np.log10(50.0), 400)
    rates_hf = exit_rates(Bl, sweep["optima"]["high"]["settings"])
    for key, color, ls in (("1,0", SECOND, "-"), ("1,+1", PROBE, DASHED), ("2,-1", CONTROL, DOTTED)):
        axr.plot(Bl, rates_hf[key], color=color, ls=ls, lw=style.DATA_PT)
    axr.set(yscale="log", ylabel="exit rate (s$^{-1}$)")
    for ax in (ax0, axp, axr):
        ax.axvline(B_hf, color=GUIDE, lw=THIN, ls=DOTTED)
        ax.set(xscale="log", xlim=(1e-3, 50.0), xlabel="field B (G)")
        _log_ticks(ax, "x")
    ax0.set(yscale="log", ylabel="⟨n⟩ after 10 ms")
    _log_ticks(ax0)
    ax0.text(B_hf * 0.9, 0.95, "μ$_B$B = ħΔ", fontsize=style.TEXT_MIN_PT, color=GUIDE, ha="right", va="top",
             transform=ax0.get_xaxis_transform())
    # (c) the two frequency scales of the field
    B = np.logspace(-3, np.log10(50.0), 300)
    dz = fl["slope_kHz_per_G"] * 1e-3 * B                    # MHz; the diagonalization gives the same within 0.6 percent up to 40 G
    ax1.plot(B, dz, color=SECOND)
    ax1.plot(z["log_G"], 1e-3 * np.maximum(np.abs(z["clock_log_kHz"]), 1e-12), color=CLOCK)
    need = 1e-3 * (fl["omega_z_kHz"] - fl["narrow2_kHz"])
    ax1.axhline(need, color=SECOND, lw=THIN, ls=DOTTED)
    ax1.axhline(ch["hf_Delta_MHz"], color=GUIDE, lw=THIN, ls=DOTTED)
    ax1.plot([fl["B_star_G"]], [need], marker="o", ms=4, color=SECOND, ls="none")
    ax1.plot([ch["hf_Delta_MHz"] / K.MU_B_MHZ_PER_G], [ch["hf_Delta_MHz"]], marker="o", ms=4, color=GUIDE, ls="none")
    for B0, n0 in ((ch["B7"], fl["slope_kHz_per_G"] * 1e-3 * ch["B7"]), (ch["hf_B"], fl["slope_kHz_per_G"] * 1e-3 * ch["hf_B"])):
        ax1.plot([B0], [n0], marker="*", ms=7, color=EX, ls="none")
    ax1.text(1.2e-3, need * 1.3, "ω$_z$ − δ$_+^{(2)}$", fontsize=style.TEXT_MIN_PT, color=SECOND, ha="left", va="bottom")
    ax1.text(1.2e-3, ch["hf_Delta_MHz"] * 1.3, "Δ at high field", fontsize=style.TEXT_MIN_PT, color=GUIDE, ha="left", va="bottom")
    ax1.set(xscale="log", yscale="log", xlim=(1e-3, 50.0), ylim=(1e-5, 300.0), xlabel="field B (G)", ylabel="frequency/2π (MHz)")
    _log_ticks(ax1)
    _log_ticks(ax1, "x")
    # (e) near zero field
    Bl = np.array(fl["B_low_G"]) * 1e3
    dzl = np.array(fl["delta_Z_kHz"])
    wz, n1, n2, w2 = fl["omega_z_kHz"], fl["narrow_kHz"], fl["narrow2_kHz"], fl["width2_kHz"]
    for y, ls in ((wz, DASHED), (0.0, "-"), (-wz, DASHED)):
        ax2.axhline(y, color=LIGHT, lw=0.8, ls=ls, zorder=0)
    ax2.plot(Bl, 0 * Bl, color=CLOCK, lw=THIN, ls=DOTTED)
    ax2.plot(Bl, 0 * Bl + n1, color=CLOCK)
    ax2.plot(Bl, dzl, color=SECOND, lw=THIN, ls=DOTTED)
    ax2.fill_between(Bl, dzl + n2 - 0.5 * w2, dzl + n2 + 0.5 * w2, color=SECOND, alpha=0.25, lw=0)
    ax2.plot(Bl, dzl + n2, color=SECOND)
    ax2.plot([1e3 * fl["B_star_G"]], [wz], marker="o", ms=4, color=SECOND, ls="none")
    for B0 in (ch["B6"], ch["B7"]):
        ax2.axvline(1e3 * B0, color=EX, lw=0.6, ls=DOTTED)
    for y, label in ((wz, "red"), (0.0, "carrier"), (-wz, "blue")):
        ax2.text(147, y + 22, label, fontsize=style.TEXT_MIN_PT, color=GUIDE, ha="right", va="bottom")
    ax2.set(xlim=(Bl[0], Bl[-1]), ylim=(-420, 620), xlabel="field B (mG)", ylabel="probe offset/2π (kHz)")
    # (f) at high field
    Bh = np.array(fl["B_G"])
    Dh = ch["hf_Delta_MHz"]
    styles = {"probe 1,0": (PROBE, "-"), "probe 1,1": (PROBE, DASHED), "control 2,-1": (CONTROL, "-"), "control 2,0": (CONTROL, DASHED),
              "control 2,2": (CONTROL, DOTTED)}
    for key, (c, ls) in styles.items():                       # the probe on |1,0> and the control on |2,-1> coincide: the first drawn wider
        ax3.plot(Bh, Dh + np.array(fl["leaks"][key]), color=c, ls=ls, lw=2.6 if key == "probe 1,0" else style.DATA_PT)
    ax3.axhline(Dh, color=GUIDE, lw=THIN)
    ax3.axhline(0.0, color=LIGHT, lw=0.8, zorder=0)
    ax3.axvline(Dh / K.MU_B_MHZ_PER_G, color=GUIDE, lw=THIN, ls=DOTTED)
    ax3.plot([ch["hf_B"]], [Dh], marker="*", ms=7, color=EX, ls="none")
    ax3.set(xlim=(0, Bh[-1]), ylim=(-50, 110), xlabel="field B (G)", ylabel="detuning D/2π (MHz)")
    for ax, letter in zip((ax0, axp, ax1, axr, ax2, ax3), "abcdef"):
        style.panel(ax, letter, y=1.05)
    handles = [Line2D([], [], color=EX, marker="o", ms=2.0), Line2D([], [], color=EX, ls=DASHED, marker="o", ms=2.0),
               Line2D([], [], color=EX), Line2D([], [], color=SECOND), Line2D([], [], color=PROBE, ls=DASHED),
               Line2D([], [], color=CONTROL, ls=DOTTED),
               Line2D([], [], color=SECOND), Line2D([], [], color=CLOCK), Line2D([], [], color=SECOND, lw=THIN, ls=DOTTED),
               Line2D([], [], color=CLOCK, lw=THIN, ls=DOTTED), Line2D([], [], marker="*", ms=7, color=EX, ls="none"),
               Line2D([], [], color=PROBE, lw=2.6), Line2D([], [], color=PROBE, ls=DASHED), Line2D([], [], color=CONTROL),
               Line2D([], [], color=CONTROL, ls=DASHED), Line2D([], [], color=CONTROL, ls=DOTTED), Line2D([], [], color=GUIDE, lw=THIN)]
    labels = ["(a) settings of the optimum near zero field", "(a) settings of the optimum at high field",
              "(b) outside the clock pair", "(b) |1,0⟩, (d) its exit by the probe", "(b) |1,+1⟩, (d) its exit by the probe",
              "(b) other F = 2 sublevels, (d) exit of |2,−1⟩ by the control",
              "(c) δ$_Z$/2π, (e) narrow peak of the second Λ system", "(c) shift of the clock pair, (e) its narrow peak",
              "(e) dark resonance of the second Λ system", "(e) dark resonance of the clock Λ system", "optima of chapter 7",
              "(f) probe on |1,0⟩ → |2′,+1⟩", "(f) probe on |1,+1⟩ → |2′,+2⟩", "(f) control on |2,−1⟩ → |2′,−2⟩",
              "(f) control on |2,0⟩ → |2′,−1⟩", "(f) control on |2,+2⟩ → |2′,+1⟩", "(f) both on the clock pair"]
    _legend(fig, handles, labels, 2)
    figures.save(fig, IMAGES, "fig10_field", FIELD_SOURCE)


def _node(ax, xy, text, color, w=0.2, h=0.085):
    ax.add_patch(FancyBboxPatch((xy[0] - w / 2, xy[1] - h / 2), w, h, boxstyle="round,pad=0.008,rounding_size=0.02", fc="white", ec=color,
                                lw=1.4, zorder=3))
    ax.text(xy[0], xy[1], text, ha="center", va="center", fontsize=style.TICK_PT, zorder=4)


def _fraction(x):
    """a signed dipole amplitude as the fraction it is: +1/2, -1/(2 sqrt 3), +1/sqrt 6, ..."""
    forms = {1 / 2: "1/2", 1 / (2 * np.sqrt(3)): "1/(2√3)", 1 / np.sqrt(6): "1/√6", 1 / np.sqrt(2): "1/√2", 1 / np.sqrt(3): "1/√3",
             1.0: "1", np.sqrt(3): "√3", 2 / 3: "2/3", 1 / 3: "1/3", 1 / 4: "1/4", 1 / 6: "1/6", 1 / 12: "1/12", 4 / 3: "4/3"}
    for v, s in forms.items():
        if abs(abs(x) - v) < 1e-9:
            return ("+" if x > 0 else "−") + s
    raise ValueError("no fraction for %r" % x)


def paths_scheme_figure(t):
    """the coupling graph of the two Lambda systems: the ground and excited sublevels as nodes, the couplings of the probe and the control as
    lines with their signed dipole amplitudes, without an energy axis"""
    dp = t["field"]["dipoles"]
    style.setup()
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, 6.8 * style.CM))
    axs = [fig.add_axes([0.04, 0.05, 0.44, 0.78]), fig.add_axes([0.53, 0.05, 0.44, 0.78])]
    for ax, name, m, color, title in ((axs[0], "clock", -1, CLOCK, "clock Λ system"), (axs[1], "second", 0, SECOND, "second Λ system")):
        ax.set(xlim=(0, 1), ylim=(0, 1), xticks=[], yticks=[])
        ax.axis("off")
        ket = lambda F, mm, e=False: "|%d%s,%s⟩" % (F, "′" if e else "", ("%+d" % mm).replace("+0", "0").replace("-", "−"))
        g1, g2, e2, e1 = (0.13, 0.1), (0.87, 0.1), (0.5, 0.9), (0.5, 0.58)
        for (xy, text) in ((g1, ket(1, m)), (g2, ket(2, m + 2)), (e2, ket(2, m + 1, True)), (e1, ket(1, m + 1, True))):
            _node(ax, xy, text, color)
        lines = ((g1, e2, PROBE, DASHED, dp[name]["probe"][0], 1), (g1, e1, PROBE, DASHED, dp[name]["probe"][1], -1),
                 (g2, e2, CONTROL, "-", dp[name]["control"][0], 1), (g2, e1, CONTROL, "-", dp[name]["control"][1], -1))
        for a, b, c, ls, amp, side in lines:
            a2 = (a[0] + (0.06 if a[0] < 0.5 else -0.06), a[1] + 0.045)
            b2 = (b[0] + (-0.1 if a[0] < 0.5 else 0.1), b[1] - 0.01)
            ax.add_patch(style.Arrow(a2, b2, head="", color=c, lw=1.3, ls=ls))
            # the label beside its line: outside the system for the path through F' = 2, inside it for the path through F' = 1
            frac = 0.55 if side > 0 else 0.45
            x, y = a2[0] + frac * (b2[0] - a2[0]), a2[1] + frac * (b2[1] - a2[1])
            outward = (side > 0) == (a[0] < 0.5)                 # the label lies on the left of its line
            ax.text(x + (-0.025 if outward else 0.03), y, _fraction(amp), fontsize=style.TICK_PT, color=c, va="center",
                    ha="right" if outward else "left")
        ax.text(0.5, 0.74, "%g MHz" % K.EXCITED_HFS_MHZ, fontsize=style.TEXT_MIN_PT, color=GUIDE, ha="center", va="center")
        kc, kp = dp[name]["control"][1] / dp[name]["control"][0], dp[name]["probe"][1] / dp[name]["probe"][0]
        ax.text(0.5, 0.1, "κ$_c$ = %s, κ$_p$ = %s" % (_fraction(kc), _fraction(kp)), fontsize=style.TICK_PT, ha="center", va="center")
        ax.set_title(title, fontsize=style.LABEL_PT, color=color)
    for ax, letter in zip(axs, "ab"):
        style.panel(ax, letter, x=0.02, y=1.02)
    handles = [Line2D([], [], color=PROBE, ls=DASHED, lw=1.3), Line2D([], [], color=CONTROL, lw=1.3)]
    _legend(fig, handles, ["probe, σ$^+$, along −z", "control, σ$^-$, along +z"], 2)
    figures.save(fig, IMAGES, "fig11_paths_scheme", SOURCE)


def paths_figure(t):
    p = t["paths"]
    nu = np.array(p["nu_kHz"])
    style.setup()
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, 15.0 * style.CM))
    gs = fig.add_gridspec(3, 2, height_ratios=[1.0, 0.8, 1.1], left=0.085, right=0.985, bottom=0.07, top=0.85, wspace=0.3, hspace=0.6)
    ax_mod = [fig.add_subplot(gs[0, 0]), fig.add_subplot(gs[0, 1])]
    ax_ph = [fig.add_subplot(gs[1, 0]), fig.add_subplot(gs[1, 1])]
    ax_s = fig.add_subplot(gs[2, :])
    wz = p["omega_z_kHz"]
    marks = ((-wz, "blue"), (0.0, "carrier"), (wz, "red"))
    for k, (name, color, title) in enumerate((("clock", CLOCK, "clock Λ system"), ("second", SECOND, "second Λ system"))):
        q = p[name]
        P2 = np.array(q["path2_re"]) + 1j * np.array(q["path2_im"])
        P1 = np.array(q["path1_re"]) + 1j * np.array(q["path1_im"])
        for A, ls, lw in ((P2, DASHED, 1.0), (P1, DASHDOT, 1.0), (P1 + P2, "-", 1.5)):
            ax_mod[k].plot(nu, np.maximum(2 * np.abs(A) / _S0(p), 1e-30), color=color, ls=ls, lw=lw)
            ax_ph[k].plot(nu, _phase(A), color=color, ls=ls, lw=lw)
        ax_mod[k].set(yscale="log", ylim=(1e-5, 5.0), ylabel="modulus 2|A|/S$_0$")
        _log_ticks(ax_mod[k], numticks=7)
        _phase_axis(ax_ph[k])
        ax_mod[k].set_title(title, fontsize=style.LABEL_PT, color=color)
        ax_s.plot(nu, np.maximum(q["spectrum"], 1e-30), color=color, lw=1.5, **figures.SYSTEM_MARKS[k])
        ax_s.plot(nu, np.maximum(q["single"], 1e-30), color=color, lw=1.0, ls=DOTTED)
    ax_s.set(yscale="log", ylim=(1e-7, 10.0), ylabel="excitation rate S/S$_0$")
    _log_ticks(ax_s)
    import matplotlib.transforms as mt
    for ax in ax_mod + ax_ph + [ax_s]:
        for x, _ in marks:
            ax.axvline(x, color=LIGHT, lw=0.6, zorder=0)
        ax.set(xlim=(nu[0], nu[-1]), xlabel="probe offset ν/2π (kHz)")
    for x, label in marks:
        ax_s.text(x, 1.02, label, transform=mt.blended_transform_factory(ax_s.transData, ax_s.transAxes), fontsize=style.TEXT_MIN_PT,
                  ha="center", va="bottom")
    for ax, letter in zip(ax_mod + ax_ph + [ax_s], "abcde"):
        style.panel(ax, letter, y=1.05)
    handles = [Line2D([], [], color=GUIDE, lw=1.5), Line2D([], [], color=GUIDE, ls=DASHED), Line2D([], [], color=GUIDE, ls=DASHDOT),
               Line2D([], [], color=GUIDE, ls=DOTTED), Line2D([], [], color=CLOCK, lw=1.5, marker="o", ms=3.0),
               Line2D([], [], color=SECOND, lw=1.5, marker="s", ms=3.0)]
    _legend(fig, handles, ["sum of the two paths", "path through F′ = 2", "path through F′ = 1", "(e) without the path through F′ = 1",
                           "clock Λ system", "second Λ system"], 3)
    figures.save(fig, IMAGES, "fig12_paths", SOURCE)


INK = {"D1": style.COLOR["master equation"], "D2": style.COLOR["D2 line"]}
LINE_LOOK = {("D1", "default"): dict(marker="o", ls="-"), ("D1", "hotter"): dict(marker="o", ls=style.DASHED, mfc="white"),
             ("D2", "default"): dict(marker="s", ls="-"), ("D2", "hotter"): dict(marker="s", ls=style.DASHED, mfc="white")}


def probe_tones_figure(q):
    """one and two probe tones across the core: (a) the offset of the narrow resonance from the red sideband on both lines, with its half-width; (b) an atom that crosses the
    ring where the offset vanishes, and its cooling rate by the main probe and by a component 60 kHz lower; (c) the powers of the three components of two drive tones whose peak is
    that of one tone; (d) the closed form of <n> with two tones over that with one, with the power of the probe free"""
    fig = style.figure("two", 10.6)[0]
    for ax in list(fig.axes):
        ax.remove()
    grid = fig.add_gridspec(2, 2, left=0.085, right=0.985, bottom=0.105, top=0.935, wspace=0.24, hspace=0.42)
    ax, cx, dx = fig.add_subplot(grid[0, 0]), fig.add_subplot(grid[1, 0]), fig.add_subplot(grid[1, 1])
    side = grid[0, 1].subgridspec(2, 1, height_ratios=[1, 1.25], hspace=0.14)
    b1, b2 = fig.add_subplot(side[0]), fig.add_subplot(side[1])
    b2.set_gid("decoration")                                                       # the lower half of panel (b)
    for line, e in q["lines"].items():
        r, eps, half = (np.array(e[k]) for k in ("r_um", "epsilon_kHz", "width_kHz"))
        ax.fill_between(r, eps - half / 2, eps + half / 2, color=INK[line], alpha=0.16, lw=0)
        ax.plot(r, eps, color=INK[line], lw=1.4)
        ax.plot(e["rings_um"][:1], [0.0], ls="none", marker="o", ms=5, mfc="white", mec=INK[line], mew=1.2, zorder=5)
    ax.axhline(0.0, color=GUIDE, lw=THIN, ls=DOTTED)
    ax.text(14.6, -74.0, "D1 line", color=INK["D1"], fontsize=style.TICK_PT)
    ax.text(12.6, 17.0, "D2 line", color=INK["D2"], fontsize=style.TICK_PT)
    ax.set(xlim=(0, 20), ylim=(-130, 125), xlabel="distance from the axis r (µm)", ylabel="offset ε(r)/2π (kHz)")
    e = q["lines"]["D1"]
    o, ring = e["orbit"], e["rings_um"][0]
    t = np.array(o["t_us"])
    b1.plot(t, o["r_um"], color=style.INK, lw=1.2)
    b1.axhline(ring, color=GUIDE, lw=THIN, ls=DOTTED)
    b1.set(xlim=(0, t[-1]), ylim=(0, 14), ylabel="r (µm)", yticks=[0, 5, 10])
    b1.tick_params(labelbottom=False)
    b2.plot(t, np.array(o["main"]) / 1e3, color=PROBE, lw=1.4, label="probe of the design")
    b2.plot(t, np.array(o["lower"]) / 1e3, color=style.COLOR["second dark state"], lw=1.2, ls=DASHED, label="component 60 kHz lower")
    b2.set(xlim=(0, t[-1]), ylim=(0, 58), xlabel="time (µs)", ylabel="rate (10³ s⁻¹)", yticks=[0, 20, 40])
    b2.legend(loc="upper center", ncol=2, frameon=False, fontsize=style.TEXT_MIN_PT, handlelength=1.8, columnspacing=1.0)
    xi, power = q["power"]["xi"], np.array(q["power"]["lines"])
    for k, (ls, name, xy) in enumerate((("-", "−2f$_1$", (0.13, 0.52)), (DASHED, "−(f$_1$ + f$_2$)", (0.70, 0.35)), (DASHDOT, "−2f$_2$", (0.60, 0.05)))):
        cx.plot(xi, power[:, k], color=PROBE, lw=1.4, ls=ls)
        cx.text(*xy, name, color=PROBE, fontsize=style.TICK_PT)
    cx.plot(xi, q["power"]["total"], color=GUIDE, lw=1.2)
    cx.text(0.42, 0.56, "all lines", color=GUIDE, fontsize=style.TICK_PT)
    cx.set(xlim=(0, 1), ylim=(0, 1.04), xlabel="amplitude ratio ξ of the two drive tones", ylabel="power over that of one tone")
    for (line, start), look in LINE_LOOK.items():
        best = q["lines"][line]["starts"][start]["best"]
        dx.plot([v["xi"] for v in best], [v["over_one"] for v in best], color=INK[line], ms=3.6, lw=1.1, label="%s line, %s µK" % (line, {"default": "200/30", "hotter": "400/60"}[start]), **look)
    dx.axhline(1.0, color=GUIDE, lw=THIN, ls=DOTTED, zorder=1)
    dx.set(xlim=(-0.02, 1.02), ylim=(0.7, 1.24), xlabel="amplitude ratio ξ of the two drive tones", ylabel="⟨n⟩, two tones over one")
    dx.legend(loc="upper center", ncol=2, frameon=False, fontsize=style.TEXT_MIN_PT, handlelength=2.2, columnspacing=1.2)
    for a, letter, y in ((ax, "a", 1.03), (b1, "b", 1.07), (cx, "c", 1.03), (dx, "d", 1.03)):
        style.panel(a, letter, y=y)
    figures.save(fig, IMAGES, "fig13_probe_tones", [os.path.join(RESULTS, "probe_tones.json")])


def _S0(p):
    """S_0 of the probe of the clock system in the units of the amplitudes of core.spectrum (rad/us), from the probe Rabi frequency"""
    return (2 * np.pi * p["Omega_p_MHz"]) ** 2 / (2 * np.pi * K.D1["gamma_MHz"])


# the validation figures -----------------------------------------------------------------------------------------------------------------
def _rel(a, b):
    return np.abs(np.asarray(a) / np.asarray(b) - 1)


def _below(ax, x, y, **kw):
    ax.plot(x, np.maximum(y, 1e-17), ls="none", marker="o", ms=3.0, mfc="none", mec=EX, mew=0.7, **kw)


def validation_two_level(t):
    c = t["two_level"]["check"]
    fig, axs = style.figure("two", 11.0, nrows=2, ncols=2, gridspec_kw=dict(height_ratios=[1.6, 1.0]))
    fig.subplots_adjust(left=0.09, right=0.98, bottom=0.1, top=0.83, wspace=0.32, hspace=0.3)
    strong = [q for q in c if q["Omega_MHz"] > 5.0 and q["D_MHz"] > 0]
    weak = [q for q in c if q["Omega_MHz"] < 5.0 and q["D_MHz"] > 0]
    D = np.logspace(-1, np.log10(3000.0), 300)
    G = 2 * np.pi * t["Gamma_MHz"]
    for rows, ls in ((strong, "-"), (weak, DASHED)):
        Om = 2 * np.pi * rows[0]["Omega_MHz"]
        axs[0, 0].plot(D, Dm.scattering_rate(2 * np.pi * D, Om, G) / (2 * np.pi), color=CF, ls=ls)
        _exact(axs[0, 0], [q["D_MHz"] for q in rows], [q["rate_bloch"] for q in rows])
        _below(axs[1, 0], [q["D_MHz"] for q in rows], [abs(q["rate_bloch"] / q["rate_closed"] - 1) for q in rows])
        axs[0, 1].plot(D, Dm.light_shift(2 * np.pi * D, Om) / (2 * np.pi), color=CF, ls=ls)
        _exact(axs[0, 1], [q["D_MHz"] for q in rows], [q["shift_eigen"] for q in rows])
        _below(axs[1, 1], [q["D_MHz"] for q in rows], [abs(q["shift_eigen"] / q["shift_closed"] - 1) for q in rows])
    axs[0, 0].set(ylabel="scattering rate Γ$_{sc}$/2π (MHz)")
    axs[0, 1].set(ylabel="light shift/2π (MHz)")
    axs[1, 0].set(ylabel="relative difference")
    axs[1, 1].set(ylabel="relative difference")
    for ax in axs.flat:
        ax.set(xscale="log", yscale="log", xlim=(0.08, 4000.0))
        _log_ticks(ax, numticks=6)
    for ax in axs[0]:
        ax.tick_params(labelbottom=False)
    for ax in axs[1]:
        ax.set(xlabel="detuning D/2π (MHz)")
    axs[1, 0].set(ylim=(1e-17, 1e-6))
    axs[1, 1].set(ylim=(1e-9, 10.0))
    for ax, letter in zip(axs.flat, "abcd"):
        style.panel(ax, letter, y=1.07)
    _legend(fig, [Line2D([], [], color=CF), Line2D([], [], color=CF, ls=DASHED), EXACT],
            ["Eqs. (T.2) and (T.3), Ω/2π = %.2f MHz" % strong[0]["Omega_MHz"], "the same, Ω/2π = %.2f MHz" % weak[0]["Omega_MHz"],
             "(a) master equation, (b) non-Hermitian Hamiltonian"], 3)
    figures.save(fig, IMAGES, "figV1_two_level", SOURCE)


def validation_dressed(t):
    d = t["dressed"]
    c = d["check"]
    fig, axs = style.figure("two", 11.0, nrows=2, ncols=2, gridspec_kw=dict(height_ratios=[1.6, 1.0]))
    fig.subplots_adjust(left=0.09, right=0.98, bottom=0.1, top=0.83, wspace=0.32, hspace=0.3)
    Om = np.array(d["Omega_MHz"])
    O = np.array([q["Omega_MHz"] for q in c])
    Dl, G = 2 * np.pi * d["Delta_MHz"], 2 * np.pi * t["Gamma_MHz"]
    axs[0, 0].plot(Om, d["shift_MHz"], color=CF)
    _exact(axs[0, 0], O, [q["shift_MHz"] for q in c])
    _below(axs[1, 0], O, _rel([q["shift_MHz"] for q in c], Dm.narrow_shift(Dl, 2 * np.pi * O) / (2 * np.pi)))
    axs[0, 1].plot(Om, d["width_plus_MHz"], color=CF)
    axs[0, 1].plot(Om, d["width_minus_MHz"], color=CF, ls=DASHDOT)
    _exact(axs[0, 1], O, [q["width_plus_MHz"] for q in c])
    _exact(axs[0, 1], O, [q["width_minus_MHz"] for q in c])
    wp, wm = Dm.dressed_widths(Dl, 2 * np.pi * O, G)
    _below(axs[1, 1], O, _rel([q["width_plus_MHz"] for q in c], wp / (2 * np.pi)))
    axs[1, 1].plot(O, np.maximum(_rel([q["width_minus_MHz"] for q in c], wm / (2 * np.pi)), 1e-17), ls="none", marker="s", ms=3.0,
                   mfc="none", mec=EX, mew=0.7)
    bound = (G / np.hypot(Dl, 2 * np.pi * Om)) ** 2
    for ax in axs[1]:
        ax.plot(Om, bound, color=GUIDE, lw=THIN, ls=DOTTED)
    axs[0, 0].set(ylabel="light shift δ$_+$/2π (MHz)")
    axs[0, 1].set(ylabel="width γ/2π (MHz)")
    for ax in axs[1]:
        ax.set(ylabel="relative difference", ylim=(1e-7, 1e-2), xlabel="Rabi frequency Ω/2π (MHz)")
    for ax in axs.flat:
        ax.set(xscale="log", yscale="log", xlim=(0.9, 110))
        _log_ticks(ax, numticks=6)
    for ax in axs[0]:
        ax.tick_params(labelbottom=False)
    for ax, letter in zip(axs.flat, "abcd"):
        style.panel(ax, letter, y=1.07)
    _legend(fig, [Line2D([], [], color=CF), Line2D([], [], color=CF, ls=DASHDOT), EXACT, Line2D([], [], color=GUIDE, lw=THIN, ls=DOTTED)],
            ["(a) Eq. (T.10), (b) γ$_+$ of Eq. (T.11)", "(b) γ$_-$ of Eq. (T.11)", "non-Hermitian Hamiltonian (squares: γ$_-$)",
             "(c, d) (Γ/(Δ² + Ω²)$^{1/2}$)²"], 2)
    figures.save(fig, IMAGES, "figV2_dressed", SOURCE)


def validation_spectrum(t):
    f = t["fano"]
    c = f["check"]
    fig, axs = style.figure("two", 11.0, nrows=2, ncols=2, gridspec_kw=dict(height_ratios=[1.6, 1.0]))
    fig.subplots_adjust(left=0.09, right=0.98, bottom=0.1, top=0.83, wspace=0.32, hspace=0.3)
    wide = [q for q in c if abs(q["delta_MHz"]) >= 1.0]
    near = [q for q in c if abs(q["delta_MHz"]) < 1.0 and q["closed"] > 0]
    axs[0, 0].plot(f["wide_MHz"], np.maximum(f["wide"], 1e-30), color=CF)
    _exact(axs[0, 0], [q["delta_MHz"] for q in wide], [q["eigen"] for q in wide])
    _below(axs[1, 0], [q["delta_MHz"] for q in wide], [abs(q["eigen"] / q["closed"] - 1) for q in wide])
    x = np.array(f["zoom_MHz"]) * 1e3
    axs[0, 1].plot(x, np.maximum(f["zoom"], 1e-30), color=CF)
    axs[0, 1].plot(x, np.maximum(f["form"], 1e-30), color=CF, ls=DASHED, lw=1.0)
    _exact(axs[0, 1], [1e3 * q["delta_MHz"] for q in near], [q["eigen"] for q in near])
    _below(axs[1, 1], [1e3 * q["delta_MHz"] for q in near], [abs(q["eigen"] / q["closed"] - 1) for q in near])
    axs[1, 1].plot([1e3 * q["delta_MHz"] for q in near], [abs(q["form"] / q["closed"] - 1) for q in near], ls="none", marker="s", ms=3.0,
                   color=CF)
    axs[0, 0].set(xlim=(-320, 40), ylabel="excitation rate S/S$_0$")
    axs[0, 1].set(xlim=(-850, 850), ylabel="excitation rate S/S$_0$")
    axs[1, 0].set(xlim=(-320, 40), xlabel="two-photon detuning δ/2π (MHz)")
    axs[1, 1].set(xlim=(-850, 850), xlabel="two-photon detuning δ/2π (kHz)")
    for ax in axs.flat:
        ax.set(yscale="log")
        _log_ticks(ax, numticks=6)
    for ax in axs[1]:
        ax.set(ylabel="relative difference", ylim=(1e-12, 1.0))
    axs[0, 0].set(ylim=(1e-6, 3.0))
    axs[0, 1].set(ylim=(1e-7, 3.0))
    for ax in axs[0]:
        ax.tick_params(labelbottom=False)
    for ax, letter in zip(axs.flat, "abcd"):
        style.panel(ax, letter, y=1.07)
    _legend(fig, [Line2D([], [], color=CF), Line2D([], [], color=CF, ls=DASHED), EXACT,
                  Line2D([], [], ls="none", marker="s", ms=3.0, color=CF)],
            ["Eq. (T.13)", "(b) Eq. (T.16)", "non-Hermitian Hamiltonian, against Eq. (T.13)", "(d) Eq. (T.16) against Eq. (T.13)"], 2)
    figures.save(fig, IMAGES, "figV3_spectrum", SOURCE)


def validation_rates(t):
    r = t["rates"]
    c = r["check"]
    fig, axs = style.figure("two", 11.0, nrows=2, ncols=2, gridspec_kw=dict(height_ratios=[1.6, 1.0]))
    fig.subplots_adjust(left=0.09, right=0.98, bottom=0.1, top=0.83, wspace=0.32, hspace=0.3)
    x = [q["ratio"] for q in c]
    p = np.linspace(0.88, 1.12, 241)
    D = 2 * np.pi * t["Delta_MHz"]
    WZ = 2 * np.pi * t["omega_z_kHz"] * 1e-3
    Om = np.sqrt(p * Dm.cooling_condition(D, WZ))
    Oc, Op = Om / np.sqrt(1 + t["ratio"] ** 2), t["ratio"] * Om / np.sqrt(1 + t["ratio"] ** 2)
    Am, Ap, _, _ = Dm.rates(D, Oc, Op, WZ, 2 * np.pi * t["Gamma_MHz"], 2 * t["eta_check"])
    axs[0, 0].plot(p, Am * 1e6, color=CF)
    axs[0, 0].plot(p, Ap * 1e6, color=CF, ls=DASHED)
    _exact(axs[0, 0], x, [q["A_minus"] for q in c])
    _exact(axs[0, 0], x, [q["A_plus"] for q in c])
    _below(axs[1, 0], x, [abs(q["A_minus"] / q["A_minus_closed"] - 1) for q in c])
    axs[1, 0].plot(x, [abs(q["A_plus"] / q["A_plus_closed"] - 1) for q in c], ls="none", marker="s", ms=3.0, mfc="none", mec=EX, mew=0.7)
    w = t["weak_probe"]
    axs[0, 1].plot([q["ratio"] for q in w], [q["minus"] for q in w], color=CF, marker="v", ms=3.5)
    axs[0, 1].plot([q["ratio"] for q in w], [q["plus"] for q in w], color=CF, ls=DASHED, marker="^", ms=3.5)
    axs[1, 1].plot([q["ratio"] for q in w], [max(abs(q["minus"] - 1), 1e-17) for q in w], color=CF, marker="v", ms=3.5)
    axs[1, 1].plot([q["ratio"] for q in w], [max(abs(q["plus"] - 1), 1e-17) for q in w], color=CF, ls=DASHED, marker="^", ms=3.5)
    axs[0, 0].set(yscale="log", xlim=(0.88, 1.12), ylabel="rate (s$^{-1}$)")
    axs[1, 0].set(yscale="log", xlim=(0.88, 1.12), ylim=(1e-7, 1e-2), xlabel=RATIO_LABEL, ylabel="relative difference")
    axs[0, 1].set(xscale="log", yscale="log", ylabel="A$_∓$/(2η)²S(±ω$_z$)")
    axs[1, 1].set(xscale="log", yscale="log", ylim=(1e-7, 1e3), xlabel="probe ratio Ω$_p$/Ω$_c$", ylabel="difference from 1")
    for ax in axs.flat:
        _log_ticks(ax, numticks=6)
    for ax in axs[0]:
        ax.tick_params(labelbottom=False)
    for ax, letter in zip(axs.flat, "abcd"):
        style.panel(ax, letter, y=1.07)
    _legend(fig, [Line2D([], [], color=CF), Line2D([], [], color=CF, ls=DASHED), EXACT],
            ["A$_-$: (a) Eq. (T.22), (b) the identity Eq. (T.23)", "A$_+$, the same", "(a, c) non-Hermitian Hamiltonian (squares: A$_+$)"], 3)
    figures.save(fig, IMAGES, "figV4_rates", SOURCE)


def validation_zeeman(t):
    z, fl = t["zeeman"], t["field"]
    fig, axs = style.figure("two", 6.4, ncols=3)
    fig.subplots_adjust(left=0.07, right=0.99, bottom=0.2, top=0.8, wspace=0.5)
    B = np.array(z["B_G"])
    for level, mk in (("5S1/2", "o"), ("5P1/2", "s")):                 # the rounding of the eigenvalues, every eighth field
        axs[0].plot(B[1::8], np.maximum(z[level]["breit_rabi_dev_Hz"][1::8], 1e-9), ls="none", marker=mk, ms=3.0, mfc="none", mec=EX, mew=0.7)
    axs[0].set(yscale="log", xlim=(0, B[-1]), ylim=(1e-9, 1.0), xlabel="field B (G)", ylabel="|Breit–Rabi − diagonalization|/h (Hz)")
    near = np.array(z["near_G"])
    axs[1].plot(near, np.abs(np.array(z["clock_expansion_kHz"]) - np.array(z["clock_kHz"])) * 1e3, color=CLOCK)
    axs[1].axvline(z["clock_field_G"], color=GUIDE, lw=THIN, ls=DOTTED)
    axs[1].set(yscale="log", xlim=(0, near[-1]), ylim=(1e-4, 1e3), xlabel="field B (G)", ylabel="|Eq. (T.33) − diagonalization|/h (Hz)")
    Bh = np.array(fl["B_G"])
    for key, (c, ls) in {"probe 1,0": (PROBE, "-"), "probe 1,1": (PROBE, DASHED), "control 2,-1": (CONTROL, "-"),
                         "control 2,0": (CONTROL, DASHED), "control 2,2": (CONTROL, DOTTED)}.items():
        axs[2].plot(Bh, np.array(fl["leaks_first"][key]) - np.array(fl["leaks"][key]), color=c, ls=ls)
    axs[2].set(xlim=(0, Bh[-1]), xlabel="field B (G)", ylabel="Eq. (T.39) − diagonalization (MHz)")
    for ax in axs[:2]:
        _log_ticks(ax, numticks=6)
    for ax, letter in zip(axs, "abc"):
        style.panel(ax, letter, y=1.04)
    _legend(fig, [EXACT, Line2D([], [], ls="none", marker="s", ms=3.0, mfc="none", mec=EX, mew=0.7), Line2D([], [], color=PROBE),
                  Line2D([], [], color=CONTROL)],
            ["(a) 5S$_{1/2}$, largest over the sublevels", "(a) 5P$_{1/2}$", "(c) probe", "(c) control"], 4)
    figures.save(fig, IMAGES, "figV5_zeeman", SOURCE)


def validation_paths(t):
    sc = t["paths"]["scan"]
    fig, axs = style.figure("two", 11.0, nrows=2, ncols=2, gridspec_kw=dict(height_ratios=[1.6, 1.0]))
    fig.subplots_adjust(left=0.09, right=0.98, bottom=0.1, top=0.83, wspace=0.32, hspace=0.3)
    for name, color, mk in (("clock", CLOCK, "o"), ("second", SECOND, "s")):
        rows = [q for q in sc if q["system"] == name]
        D = np.array([q["Delta_MHz"] for q in rows])
        for key, ckey, ls in (("minimum_kHz", "closed_minimum_kHz", "-"), ("narrow_kHz", "closed_narrow_kHz", DASHED)):
            axs[0, 0].plot(D, [q[ckey] for q in rows], color=color, ls=ls)
            axs[0, 0].plot(D, [q[key] for q in rows], ls="none", marker=mk, ms=3.0, mfc="none", mec=EX, mew=0.7)
            axs[1, 0].plot(D, [abs(q[key] / q[ckey] - 1) for q in rows], color=color, ls=ls, marker=mk, ms=2.5)
        axs[0, 1].plot(D, [q["closed_height"] for q in rows], color=color)
        axs[0, 1].plot(D, [q["peak"] for q in rows], ls="none", marker=mk, ms=3.0, mfc="none", mec=EX, mew=0.7)
        axs[0, 1].plot(D, [q["closed_depth"] for q in rows], color=color, ls=DASHED)
        axs[0, 1].plot(D, [q["depth"] for q in rows], ls="none", marker=mk, ms=3.0, mfc="none", mec=EX, mew=0.7)
        axs[1, 1].plot(D, [abs(q["peak"] / q["closed_height"] - 1) for q in rows], color=color, marker=mk, ms=2.5)
        axs[1, 1].plot(D, [abs(q["depth"] / q["closed_depth"] - 1) for q in rows], color=color, ls=DASHED, marker=mk, ms=2.5)
    axs[0, 0].set(ylabel="probe offset ν/2π (kHz)")
    axs[0, 1].set(ylabel="height S/S$_0$ and depth 2|A|/S$_0$")
    axs[0, 0].yaxis.set_major_locator(FixedLocator([20, 50, 100, 200, 500]))
    axs[0, 0].yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: "%g" % v))
    axs[0, 0].yaxis.set_minor_formatter(NullFormatter())
    for ax in axs[1]:
        ax.set(ylabel="relative difference", xlabel="detuning Δ/2π (MHz)", ylim=(1e-6, 1.0))
    for ax in axs.flat:
        ax.set(xscale="log", yscale="log", xlim=(8, 2500))
        if ax is not axs[0, 0]:
            _log_ticks(ax, numticks=6)
    for ax in axs[0]:
        ax.tick_params(labelbottom=False)
    for ax, letter in zip(axs.flat, "abcd"):
        style.panel(ax, letter, y=1.07)
    _legend(fig, [Line2D([], [], color=GUIDE), Line2D([], [], color=GUIDE, ls=DASHED), EXACT, Line2D([], [], color=CLOCK),
                  Line2D([], [], color=SECOND)],
            ["(a) minimum of |A|, Eq. (T.44), (b) height, Eq. (T.45)", "(a) narrow peak, Eq. (T.43), (b) depth, Eq. (T.46)",
             "core.spectrum (squares: second system)", "clock Λ system", "second Λ system"], 3)
    figures.save(fig, IMAGES, "figV6_paths", SOURCE)


# the generated parts of the pages ----------------------------------------------------------------------------------------------------
def radial(t):
    """the radial counterparts of the axial Lamb-Dicke numbers, for the default initial temperature: omega_r, eta_r = eta (omega_z / omega_r)^1/2,
    the thermal occupation of the radial levels and eta_r^2 (2 <n_r> + 1)"""
    from core import constants, parameters
    w_r = trap.radial_frequency_kHz()
    eta_r = t["eta"] * np.sqrt(t["omega_z_kHz"] / w_r)
    T_r = parameters.STARTS["default"][0]
    n_r = 1 / np.expm1(constants.H * w_r * 1e3 / (constants.KB * T_r * 1e-6))
    return dict(omega_r="%.1f" % w_r, ratio_r="%.0f" % (t["omega_z_kHz"] / w_r), eta_r="%.2f" % eta_r, T_r="%.0f" % T_r,
                n_r="%.0f" % n_r, ld_r="%.0f" % (eta_r ** 2 * (2 * n_r + 1)))


def co_propagating(W):
    """the fraction of k that co-propagating probe and control fields leave as k_p - k_c, the ratio of the ground hyperfine splitting to the
    optical frequency, the square of half of it, by which the cooling rate W (1/s) of counter-propagating fields falls, the rate that remains
    and its time constant in days"""
    frac = K.GROUND_HFS_MHZ * 1e6 / K.D1["f_Hz"]
    factor = (frac / 2) ** 2
    return dict(co_fraction=pages.sci(frac, 1), co_factor=pages.sci(factor, 1), W_counter=pages.sci(W, 1), W_co=pages.sci(W * factor, 1),
                co_days="%.0f" % (1 / (W * factor) / 86400), hfs_GHz="%.2f" % (K.GROUND_HFS_MHZ / 1e3),
                optical_THz="%.0f" % (K.D1["f_Hz"] / 1e12))


def chapter_results():
    """the optima of chapters 6 and 7 that the pages and the field figure read: the fields of the optima near zero field and at high field,
    the detuning of the optimum at high field, the settings of the optimum of chapter 7 that the four paths explain, and the numbers of the
    field configurations of DESIGN.md (core.pages.design_content)"""
    o6, o7 = optimize.load(CH6, "optimum.json"), optimize.load(CH7, "optimum.json")
    high = min((q for q in o7["refinement"].get("other_searches", []) if abs(q["x"][6]) > 10.0), key=lambda q: q["n_10ms"])
    return dict(B6=o6["settings"]["B_G"], B7=o7["settings"]["B_G"], hf_B=high["x"][6], hf_Delta_MHz=10 ** high["x"][0], hf_n=high["n_10ms"],
                o6=o6, o7=o7)


def _frac(x):
    """a positive fraction as text, 1/12, from core.plots._fraction"""
    return _fraction(x).lstrip("+")


def _ten(x):
    """a power of ten as text, 10⁻³"""
    return "10" + str(int(round(np.log10(x)))).translate(pages.SUPERSCRIPT)


def _two_path_closed(Delta_MHz, Omega_c_MHz, Omega_p_MHz, kc, kp):
    """the closed forms of Sect. T.27 at a detuning and Rabi frequencies in MHz (core.dressed.two_paths): the narrow peak Re sigma, the
    minimum Re delta_0 and the width, in kHz, and the height over S_0"""
    MHZ = 2 * np.pi
    cf = Dm.two_paths(np.array([0.0]), MHZ * Delta_MHz, MHZ * K.EXCITED_HFS_MHZ, MHZ * Omega_c_MHz, MHZ * Omega_p_MHz, kc, kp,
                      MHZ * K.D1["gamma_MHz"])
    return dict(sigma=cf["sigma"].real / MHZ * 1e3, nu0=cf["nu0"].real / MHZ * 1e3, width=-2 * cf["sigma"].imag / MHZ * 1e3,
                height=cf["height"])


PAIR_INK = {"along": style.OKABE_ITO["vermilion"], "across": style.OKABE_ITO["reddish_purple"]}


def stretched_figure(q):
    """the stretched pairs: (a) the pair in a field near the fiber axis and (b) the pair in a field near the normal, as level schemes; (c) the shares of the polarizations of
    the light about the field; (d) <n> of the pair along the fiber from the closed form and from the master equation"""
    from core import stretched as ST
    style.setup()
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, 15.0 * style.CM))
    ax, bx = fig.add_axes([0.015, 0.55, 0.385, 0.40]), fig.add_axes([0.515, 0.55, 0.385, 0.40])
    cx, dx = fig.add_axes([0.085, 0.075, 0.385, 0.32]), fig.add_axes([0.595, 0.075, 0.385, 0.32])
    figures.stretched_scheme(ax, ST.StretchedProblem("along"), list(q["x"]) + [10.0])
    figures.stretched_scheme(bx, ST.StretchedProblem("across"), list(q["x"]) + [60.0])
    a = np.array(q["grid_deg"])
    for (name, lw), ls in zip((("circular", 1.4), ("in plane", 1.1)), ("-", DASHED)):
        for k, (label, color) in enumerate((("σ$^+$", style.INK), ("σ$^-$", GUIDE), ("π", SECOND))):
            if name == "in plane" and k == 1:
                continue                                                          # equal to sigma+ for a linear polarization
            cx.plot(a, np.array(q["shares"][name])[:, k], color=color, lw=lw, ls=ls)
    cx.text(16, 0.83, "σ$^+$", color=style.INK), cx.text(76, 0.05, "σ$^-$", color=GUIDE), cx.text(33, 0.06, "π", color=SECOND)
    cx.set(xlim=(0, 90), ylim=(0, 1.02), xticks=range(0, 91, 15), xlabel="angle between field and fiber θ$_B$ (degrees)", ylabel="share of the intensity")
    cx.legend([Line2D([], [], color=GUIDE, lw=1.4), Line2D([], [], color=GUIDE, lw=1.1, ls=DASHED)], ["circular light", "linear light in the plane of the field"], loc="lower center",
              bbox_to_anchor=(0.53, 0.99), ncol=2, frameon=False, fontsize=style.TEXT_MIN_PT, handlelength=2.0, columnspacing=1.2)
    c, rows = q["curve"], q["rows"]
    t = [r["angle_deg"] for r in rows]
    dx.plot(c["angle_deg"], c["n"], color=GUIDE, lw=1.2, label="closed form, Eq. (T.57)")
    dx.plot(t, [r["closed_set"]["n_10ms"] for r in rows], ls="none", marker="o", ms=4, mfc="white", mec=PAIR_INK["along"], mew=1.1, label="|2,+2⟩ emptied by π light alone")
    dx.plot(t, [r["exact"]["n_10ms"] for r in rows], color=PAIR_INK["along"], marker="s", ms=3.6, lw=1.0, label="every transition")
    dx.axhline(c["floor"], color=GUIDE, lw=THIN, ls=DOTTED)
    dx.text(4.0, c["floor"] * 0.93, "(Γ/4Δ)²", color=GUIDE, fontsize=style.TICK_PT, va="top")
    dx.set(yscale="log", xlim=(2.5, 25.5), ylim=(1e-3, 0.13), xlabel="angle between field and fiber θ$_B$ (degrees)", ylabel="⟨n⟩ after 10 ms")
    dx.legend(loc="upper right", frameon=False, fontsize=style.TEXT_MIN_PT, handlelength=1.8)
    for b, letter, y in ((ax, "a", 1.01), (bx, "b", 1.01), (cx, "c", 1.03), (dx, "d", 1.03)):
        style.panel(b, letter, y=y)
    figures.save(fig, IMAGES, "fig14_stretched", [os.path.join(RESULTS, "stretched.json")])


def strong_field_figure(q):
    """the pair along the fiber against the field: (a) the rates at which the control empties |2,+2> and the probe |1,0>, (b) <n> from the closed form and from the master equation"""
    c, rows = q["strong_curve"], q["strong"]
    fig, (ax, bx) = style.figure("two", 6.6, ncols=2)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.17, top=0.91, wspace=0.24)
    ax.plot(c["B_G"], c["emptying"], color=PAIR_INK["along"], lw=1.4)
    ax.plot(c["B_G"], c["emptying_10"], color=SECOND, lw=1.4, ls=DASHED)
    ax.text(-20, 2.0e4, "|2,+2⟩, by the π part\nof the control", color=PAIR_INK["along"], ha="left", va="bottom", fontsize=style.TICK_PT)
    ax.text(-57, 1.4e3, "|1,0⟩, by the σ$^+$ part\nof the probe", color=SECOND, ha="left", va="top", fontsize=style.TICK_PT)
    ax.set(yscale="log", xlim=(-62, 52), ylim=(1e2, 3e6), xlabel="field along the axis of σ$^+$ (G)", ylabel="emptying rate (s$^{-1}$)")
    bx.plot(c["B_G"], c["n"], color=GUIDE, lw=1.2, label="closed form, Eq. (T.57)")
    bx.plot([r["B_G"] for r in rows], [r["exact"]["n_10ms"] for r in rows], color=PAIR_INK["along"], marker="s", ms=3.6, lw=1.0, label="every transition")
    bx.axhline(rows[0]["floor"], color=GUIDE, lw=THIN, ls=DOTTED)
    bx.text(48, rows[0]["floor"] * 0.95, "(Γ/4Δ)²", color=GUIDE, fontsize=style.TICK_PT, va="top", ha="right")
    bx.set(yscale="log", xlim=(-62, 52), ylim=(1e-3, 3e-2), xlabel="field along the axis of σ$^+$ (G)", ylabel="⟨n⟩ after 10 ms")
    bx.legend(loc="upper left", frameon=False, fontsize=style.TEXT_MIN_PT, handlelength=1.8)
    for b, letter in ((ax, "a"), (bx, "b")):
        style.panel(b, letter, y=1.02)
    figures.save(fig, IMAGES, "fig15_strong_field", [os.path.join(RESULTS, "stretched.json")])


def probe_tone_values():
    """the numbers of the page on two probe tones"""
    q = optimize.load(RESULTS, "probe_tones.json")["lines"]
    v = {}
    for line, e in q.items():
        k, eps = line.lower(), np.array(e["epsilon_kHz"])
        v.update({"pt_axis_" + k: pages.signed(eps[0], 0), "pt_min_" + k: pages.signed(eps.min(), 0), "pt_rmin_" + k: "%.0f" % e["r_um"][int(eps.argmin())],
                  "pt_ring_" + k: "%.1f" % e["rings_um"][0], "pt_half_" + k: "%.0f" % (e["width_kHz"][0] / 2), "pt_spread_" + k: "%.1f" % ((eps[0] - eps.min()) / e["width_kHz"][0])})
    a, b = q["D1"]["starts"]["default"], q["D1"]["starts"]["hotter"]
    best = {n: min(s["best"], key=lambda r: r["n"]) for n, s in (("", a), ("_hot", b))}
    v.update(pt_period="%.1f" % (1e-3 * a["period_us"]), pt_in="%.0f" % (100 * a["inside"]), pt_out="%.0f" % (100 * a["outside"]), pt_cross="%d" % (100 - round(100 * a["inside"]) - round(100 * a["outside"])), pt_wz_axis="%.0f" % q["D1"]["omega_z_kHz"][0],
             pt_in_hot="%.0f" % (100 * b["inside"]), pt_out_hot="%.0f" % (100 * b["outside"]), pt_xi_d1="%g" % best[""]["xi"], pt_gap_d1="%.0f" % abs(best[""]["gap_kHz"]),
             pt_gain_d1="%.0f" % (100 * (1 - best[""]["over_one"])), pt_gain_d1_hot="%.0f" % (100 * (1 - best["_hot"]["over_one"])),
             pt_xi_d1_hot="%g" % best["_hot"]["xi"], pt_gap_d1_hot="%.0f" % abs(best["_hot"]["gap_kHz"]), pt_first="%.2f" % beat.lines(0.2)[0][0], pt_second="%.2f" % beat.lines(0.2)[0][1],
             pt_total="%.2f" % beat.lines(0.2)[1], pt_total_one="%.2f" % beat.lines(1.0)[1], pt_wz_edge="%.0f" % q["D1"]["omega_z_kHz"][-1])
    return v


def stretched_values():
    """the numbers of the page on the stretched pairs"""
    q = optimize.load(RESULTS, "stretched.json")
    rows, slope, width = q["rows"], q["slope_kHz_per_mG"], q["width_kHz"]
    along, across = abs(slope["1,+1 2,+1"]), abs(slope["1,+1 2,+2"])
    strong = {r["B_G"]: r for r in q["strong"]}
    if min(q["strong"], key=lambda r: r["exact"]["n_10ms"])["B_G"] not in (-50.0, -40.0) or any(strong[-b]["exact"]["n_10ms"] >= strong[b]["exact"]["n_10ms"] for b in (10.0, 20.0, 30.0, 50.0)):
        raise ValueError("Sect. T.38 states the lowest <n> between -40 and -50 G and the lower one of two opposite fields")
    vector = optimize.load(os.path.join(ROOT, "images"), "estimates.json")["vector_mG"]      # of the lattice light with S3 / S0 = 0.01, as a field along the fiber
    return dict(sp_field="%.0f" % q["x"][6], sp_delta="%.0f" % 10 ** q["x"][0], sp_w10=pages.sci(next(r["emptying"] for r in rows if r["angle_deg"] == 10), 1),
                sp_closed_dev="%.0f" % (100 * max(abs(r["n"] / r["closed_set"]["n_10ms"] - 1) for r in rows)), sp_best="%.0f" % min(rows, key=lambda r: r["exact"]["n_10ms"])["angle_deg"],
                sp_slope_along="%.2f" % along, sp_slope_across="%.2f" % across, sp_slope_second="%.2f" % abs(slope["1,+0 2,+2"]), sp_width="%.0f" % width,
                sp_tol_along="%.0f" % (width / 2 / along), sp_tol_across="%.0f" % (width / 2 / across),
                sp_vector_mG="%.0f" % (10 * vector), sp_uniform_low="%.1f" % (100 * 1e-3 * width / 2 / along / 3.0), sp_uniform_high="%.2f" % (100 * 1e-3 * width / 2 / along / 50.0),
                sp_d22="%.0f" % abs(strong[-50.0]["detuning_22_MHz"]), sp_d10="%.0f" % abs(strong[-50.0]["detuning_10_MHz"]),
                sp_ratio="%.0f" % (strong[50.0]["exact"]["n_10ms"] / strong[-50.0]["exact"]["n_10ms"]), sp_n_strong=pages.nval(strong[-50.0]["exact"]["n_10ms"]))


def page_content():
    t = optimize.load(RESULTS, "theory.json")
    a, f, dr, z, fl, p = t["rates"]["at_condition"], t["fano"], t["dressed"], t["zeeman"], t["field"], t["paths"]
    ch = chapter_results()
    rel = lambda x, y: abs(x / y - 1)
    G, hfs = t["Gamma_MHz"], K.EXCITED_HFS_MHZ
    v = dict(
        Gamma="%.2f" % G, omega_z="%.2f" % t["omega_z_kHz"], eta="%.3f" % t["eta"], eta2="%.3f" % (2 * t["eta"]),
        Delta="%.0f" % t["Delta_MHz"], ratio="%.3f" % t["ratio"], Omega_c="%.2f" % a["Omega_c_MHz"], Omega_p="%.3f" % a["Omega_p_MHz"],
        shift="%.2f" % a["shift_kHz"], width="%.2f" % a["width_kHz"], A_minus=pages.sci(a["A_minus"]), A_plus=pages.sci(a["A_plus"]),
        W=pages.sci(a["W"]), n_ss=pages.nval(a["n_ss"]), floor=pages.sci(t["rates"]["floor"]),
        red="%.3f" % f["marks"]["red"], blue=pages.sci(f["marks"]["blue"]), resolved="%.3f" % (a["width_kHz"] / t["omega_z_kHz"]),
        ld="%.2f" % ((2 * t["eta"]) ** 2 * (2 * t["nbar_start"] + 1)), b1="%.2f" % T.B1,
        nbar_default="%.3f" % t["dynamics"]["starts"]["default"]["nbar"], nbar_colder="%.3f" % t["dynamics"]["starts"]["colder"]["nbar"],
        nbar_hotter="%.3f" % t["dynamics"]["starts"]["hotter"]["nbar"],
        delay="%.2f" % (1e3 * np.log(t["dynamics"]["starts"]["hotter"]["nbar"] / t["dynamics"]["starts"]["default"]["nbar"]) / a["W"]),
        advance="%.2f" % (1e3 * np.log(t["dynamics"]["starts"]["default"]["nbar"] / t["dynamics"]["starts"]["colder"]["nbar"]) / a["W"]),
        saturation="%.2f" % (t["nbar_start"] * a["A_minus"] / (T.B1 * 2 * np.pi * 1e3 * a["width_kHz"])),
        t_cool="%.1f" % (1e3 * np.log((t["nbar_start"] - a["n_ss"]) / a["n_ss"]) / a["W"]),
        recoil="%.2f" % trap.recoil_kHz(config.TRAP_WAVELENGTH_NM), **radial(t), **co_propagating(a["W"]),
        dir_start="%.2f" % t["directions"]["nbar"], dir_counter=pages.sci(t["directions"]["counter"]["n_10ms"], 1),
        dir_co="%.2f" % t["directions"]["co"]["n_10ms"], T_axial="%.0f" % config.STARTS["default"][1],
        period="%.0f" % (config.TRAP_WAVELENGTH_NM / 2), wavelength="%.0f" % K.D1["wavelength_nm"], trap_nm="%.0f" % config.TRAP_WAVELENGTH_NM)
    # the two-level atom and the dressed states
    tl = t["two_level"]
    v.update(Gamma_over_wz="%.0f" % (1e3 * G / t["omega_z_kHz"]), tl_shift="%.2f" % tl["at_Delta"]["shift_kHz"],
             tl_rate="%.2f" % tl["at_Delta"]["rate_kHz"], tl_narrow="%.0f" % (t["omega_z_kHz"] / tl["at_Delta"]["rate_kHz"]),
             z0_nm="%.1f" % (1e9 * t["eta"] * K.D1["wavelength_nm"] * 1e-9 / (2 * np.pi)), x_condition="%.3f" % dr["x_condition"],
             asymmetry="%.0f" % f["asymmetry"])
    # the D1 line
    gF = z["g_F"]
    br, dp = fl["branching"], fl["dipoles"]
    U = fl["depth_MHz"]
    ratio_5p = abs(K.ALPHA_5P12_1064 / K.ALPHA_5S_1064)
    from core import structure
    Bs = np.array(z["slope_B_G"])
    v.update(hfs_ground="%.3f" % (K.GROUND_HFS_MHZ / 1e3), hfs="%.2f" % hfs, B_max="%.0f" % z["B_G"][-1],
             br_dev=pages.bound(max(max(z[lv]["breit_rabi_dev_Hz"]) for lv in ("5S1/2", "5P1/2"))),
             gF2=pages.signed(gF["5S1/2"][1], 4), gF1=pages.signed(gF["5S1/2"][0], 4), gF2e=pages.signed(gF["5P1/2"][1], 4),
             gF1e=pages.signed(gF["5P1/2"][0], 4), zeeman_ground="%.2f" % (abs(gF["5S1/2"][1]) * K.MU_B_MHZ_PER_G),
             zeeman_excited="%.2f" % (abs(gF["5P1/2"][1]) * K.MU_B_MHZ_PER_G), clock_linear=pages.signed(z["linear_Hz_per_G"] / 1e3, 2),
             clock_quad="%.0f" % z["quadratic_Hz_per_G2"], clock_estimate="%.3f" % z["clock_field_estimate_G"],
             clock_field="%.3f" % z["clock_field_G"], hf_B_short="%.0f" % ch["hf_B"],
             clock_slope30="%.0f" % np.interp(ch["hf_B"], Bs, z["clock_slope_Hz_per_mG"]),
             clock_slope0="%.1f" % (abs(z["linear_Hz_per_G"]) / 1e3), mode_um="%.0f" % config.MODE_RADIUS_UM,
             longitudinal=pages.sci(K.D1["wavelength_nm"] * 1e-9 / (2 * np.pi * config.MODE_RADIUS_UM * 1e-6), 0),
             dip_probe=_frac(dp["clock"]["probe"][0] ** 2), dip_control=_frac(dp["clock"]["control"][0] ** 2),
             dip_probe2=_frac(dp["second"]["probe"][0] ** 2), dip_control2=_frac(dp["second"]["control"][0] ** 2),
             br_1m1=_frac(br["1,-1"]), br_2p1=_frac(br["2,1"]), br_10=_frac(br["1,0"]), br_1p1=_frac(br["1,1"]), br_2m1=_frac(br["2,-1"]),
             U_ground="%.2f" % U, U_excited="%.2f" % (ratio_5p * U), U_D1="%.2f" % ((1 + ratio_5p) * U),
             U_hfs=pages.signed(-1e3 * U * (structure.hyperfine_polarizability(2) - structure.hyperfine_polarizability(1)), 2),
             circ="%.3f" % structure.circular_field_G(U))
    # the magnetic field: Table T.1, the optima of chapters 6 and 7, and the numbers of DESIGN.md on the two configurations
    o6, o7 = ch["o6"]["settings"], ch["o7"]["settings"]
    second = lambda B: 1e3 * (_pair_shift(B, U, (1, 0), (2, 2)) - _pair_shift(B, U, (1, -1), (2, 1)))      # kHz
    k = p["kappa"]
    sc = (dp["second"]["control"][0] / dp["clock"]["control"][0], dp["second"]["probe"][0] / dp["clock"]["probe"][0])
    need6 = 1e3 * (Dm.narrow_shift(o6["Delta_MHz"], np.hypot(o6["Omega_c_MHz"], o6["Omega_p_MHz"]))
                   - Dm.narrow_shift(o6["Delta_MHz"], np.hypot(sc[0] * o6["Omega_c_MHz"], sc[1] * o6["Omega_p_MHz"])))
    c7 = _two_path_closed(o7["Delta_MHz"], o7["Omega_c_MHz"], o7["Omega_p_MHz"], *k["clock"])
    s7 = _two_path_closed(o7["Delta_MHz"], sc[0] * o7["Omega_c_MHz"], sc[1] * o7["Omega_p_MHz"], *k["second"])
    design = pages.design_content(ROOT)[1]
    field7 = optimize.load(CH7, "field.json")
    dz_slope = fl["slope_kHz_per_G"] / 1e3                          # kHz/mG
    leak = lambda key: ch["hf_Delta_MHz"] + np.interp(ch["hf_B"], fl["B_G"], fl["leaks"][key])
    # the optimum at high field: <n> and the populations against the field at the settings of each optimum (field_sweep.json of chapter 7),
    # and the closed forms of the rates at which the tones empty the leak sublevels, at the settings of the optimum at high field
    sweep = optimize.load(CH7, "field_sweep.json")
    Bs = np.array(sweep["fields_G"])
    at = lambda name, B: sweep["curves"][name][int(np.argmin(np.abs(Bs - B)))]
    ex = lambda key, B: float(exit_rates(np.array([B]), sweep["optima"]["high"]["settings"])[key][0])
    pops = _groups(sweep["ground"]["high"])
    pat = lambda key, B: float(pops[key][int(np.argmin(np.abs(Bs - B)))])
    pct = lambda x: "%.0f" % (100 * x) if x >= 0.095 else "%.1f" % (100 * x) if x >= 0.0095 else "%.2f" % (100 * x)
    nh = np.array([np.inf if q is None else q for q in sweep["curves"]["high"]])
    leaked = pops["1,0"] + pops["1,+1"]
    high = Bs > 10.0
    mid = (Bs > 0.12) & (Bs < 3.5)
    v.update(nbar7="%.2f" % ch["o7"]["nbar_start"], p10_1mG=pct(pat("1,0", 1e-3)), p10_1G=pct(pat("1,0", 1.0)), p11_1G=pct(pat("1,+1", 1.0)),
             p10_hf=pct(pat("1,0", ch["hf_B"])), p11_hf=pct(pat("1,+1", ch["hf_B"])), p11_50=pct(pat("1,+1", Bs[-1])),
             leak_min=pct(leaked[high].min()), leak_min_B="%.0f" % Bs[high][np.argmin(leaked[high])],
             n_min_B="%.0f" % Bs[high][np.argmin(nh[high])], n_50=pages.nval(nh[-1]), f_50=pages.factor(nh[-1] / nh[high].min()),
             n_peak=pages.nval(nh[mid].max()), n_peak_B="%.1f" % Bs[mid][np.argmax(nh[mid])], B_last="%.0f" % Bs[-1])
    v.update(sw_mid_factor=pages.factor(min(at("low", 1.0) / ch["o7"]["n_10ms"], at("high", 1.0) / ch["hf_n"])),
             ex21_1G=pages.sci(ex("2,-1", 1.0), 1), ex10_1mG=pages.sci(ex("1,0", 1e-3), 1), ex10_1G=pages.sci(ex("1,0", 1.0), 1),
             ex11_1G=pages.sci(ex("1,+1", 1.0), 1), wait10_1G="%.1f" % (1e3 / ex("1,0", 1.0)), ex10_hf=pages.sci(ex("1,0", ch["hf_B"]), 1),
             ex11_hf=pages.sci(ex("1,+1", ch["hf_B"]), 1), ex10_gain="%.0f" % (ex("1,0", ch["hf_B"]) / ex("1,0", 1.0)),
             ex11_gain="%.0f" % (ex("1,+1", ch["hf_B"]) / ex("1,+1", 1.0)))
    v.update(dz_slope="%.2f" % dz_slope,
             narrow2="%.0f" % fl["narrow2_kHz"], dz_need="%.0f" % (fl["omega_z_kHz"] - fl["narrow2_kHz"]), B_star=pages.field_text(fl["B_star_G"]),
             B6=pages.field_text(ch["B6"]), B7=pages.field_text(ch["B7"]), need6="%.0f" % need6, need7="%.0f" % (c7["sigma"] - s7["sigma"]),
             dz6="%.0f" % second(ch["B6"]), dz7="%.0f" % second(ch["B7"]), S2_carrier=pages.sci(fl["S2_carrier"], 1),
             hf_Delta="%.1f" % ch["hf_Delta_MHz"], hf_estimate="%.1f" % (ch["hf_Delta_MHz"] / K.MU_B_MHZ_PER_G), hf_B=pages.field_text(ch["hf_B"]),
             hf_p0=pages.signed(leak("probe 1,0"), 1), hf_p1=pages.signed(leak("probe 1,1"), 1), hf_c1=pages.signed(leak("control 2,-1"), 1),
             hf_c0=pages.signed(leak("control 2,0"), 1), width2_7="%.0f" % s7["width"], field_scale="%.0f" % (s7["width"] / dz_slope),
             noise_iso7="%.0f" % pages.noise_doubling(field7, ch["o7"]["n_10ms"], "isotropic"),
             tilt_low="%.1f" % np.degrees(np.arctan(0.010 / ch["B7"])), tilt_high="%.2f" % (1e3 * 0.010 / ch["hf_B"]),
             high_factor=pages.factor(ch["hf_n"] / ch["o7"]["n_10ms"]),
             **{key: design[key] for key in ("n_forward", "n_reversed", "low_n", "high_B", "high_n", "noise_axial7", "cross_axial", "cross_iso")},
             **pages.highfield_values(optimize.load(CH7, "highfield.json")))
    # the four paths
    depth = lambda kc, kp: (G / (2 * hfs)) ** 2 * (kc - kp) ** 2 * (1 + kp ** 2)
    pc = p["clock"]
    v.update(kc_clock=_fraction(k["clock"][0]), kp_clock=_fraction(k["clock"][1]), kc_second=_fraction(k["second"][0]),
             kp_second=_fraction(k["second"][1]), raman_cut0="%.0f" % (100 * t["Delta_MHz"] / (t["Delta_MHz"] + hfs)),
             raman_cut7="%.1f" % (100 * o7["Delta_MHz"] / (o7["Delta_MHz"] + hfs)), depth_clock=pages.sci(depth(*k["clock"]), 1),
             depth_second=pages.sci(depth(*k["second"]), 1), path_scale="%.3f" % p["scale"], path_Oc="%.2f" % p["Omega_c_MHz"],
             path_shift="%.0f" % (1e3 * p["Omega_c0_MHz"] ** 2 / (4 * (t["Delta_MHz"] + hfs))), path_min="%.1f" % pc["minimum_kHz"],
             path_min_cf="%.1f" % pc["closed"]["nu0_kHz"], path_depth=pages.sci(pc["depth"], 1), path_height="%.3f" % pc["peak"],
             path_height_cf="%.3f" % pc["closed"]["height"], path_zero2="%.1f" % pc["zero2_kHz"], path_zero1="%.1f" % pc["zero1_kHz"],
             path_carrier=pages.sci(pc["carrier"], 1), path_dz="%.0f" % p["delta_Z_kHz"],
             min6=pages.signed(-o6["delta_eff_kHz"], 1), min7_a="%.0f" % c7["nu0"], min7_b="%.0f" % o7["delta_eff_kHz"],
             min7="%.0f" % (round(c7["nu0"]) - round(o7["delta_eff_kHz"])),
             sep6="%.0f" % (1e3 * Dm.narrow_shift(o6["Delta_MHz"], np.hypot(o6["Omega_c_MHz"], o6["Omega_p_MHz"]))),
             sep7="%.0f" % (c7["sigma"] - c7["nu0"]), height7="%.3f" % c7["height"], width7="%.1f" % c7["width"])
    # the validation and the appendix
    c = tl["check"]
    far = 10.0
    fc = [q for q in f["check"] if q["closed"] > 0]
    between = [q for q in fc if abs(q["delta_MHz"]) <= 1e-3 * t["omega_z_kHz"] + 1e-9]
    form_dev = max(rel(q["form"], q["closed"]) for q in between)
    scan = p["scan"]
    Dl = 2 * np.pi * dr["Delta_MHz"]
    hf_i = int(np.argmin(np.abs(np.array(fl["B_G"]) - ch["hf_B"])))
    v.update(tl_rate_dev=pages.bound(max(rel(q["rate_bloch"], q["rate_closed"]) for q in c)),
             tl_shift_dev=pages.bound(max(rel(q["shift_eigen"], q["shift_closed"]) for q in c if abs(q["D_MHz"]) >= far * G)),
             tl_far="%.0f" % far,
             shift_dev=pages.bound(max(rel(q["shift_MHz"], Dm.narrow_shift(Dl, 2 * np.pi * q["Omega_MHz"]) / (2 * np.pi)) for q in dr["check"])),
             width_dev=pages.bound(max(max(rel(q["width_plus_MHz"], Dm.dressed_widths(Dl, 2 * np.pi * q["Omega_MHz"], 2 * np.pi * G)[0] / (2 * np.pi)),
                                           rel(q["width_minus_MHz"], Dm.dressed_widths(Dl, 2 * np.pi * q["Omega_MHz"], 2 * np.pi * G)[1] / (2 * np.pi)))
                                       for q in dr["check"])),
             fano_dev=pages.bound(max(rel(q["eigen"], q["closed"]) for q in fc)),
             dark=pages.sci(max(q["eigen"] for q in f["check"] if q["closed"] == 0), 0), weak_ratio="%g" % t["weak_ratio"],
             form_dev=pages.up(100 * form_dev, 0), form_dev_rel=pages.bound(form_dev), N_check="%d" % t["N_check"],
             eta_check="%.4f" % t["eta_check"],
             rates_dev=pages.bound(max(max(rel(q["A_minus"], q["A_minus_closed"]), rel(q["A_plus"], q["A_plus_closed"])) for q in t["rates"]["check"])),
             weak_tol=_ten(WEAK_TOL), weak_rmax="%.2f" % WEAK_RMAX,
             clock_field_dev=pages.bound(abs(z["clock_field_estimate_G"] - z["clock_field_free_G"])),
             leak_dev="%.1f" % max(abs(fl["leaks_first"][key][hf_i] - fl["leaks"][key][hf_i]) for key in fl["leaks"]),
             pmin_dev=pages.bound(max(rel(q["minimum_kHz"], q["closed_minimum_kHz"]) for q in scan)),
             pdepth_dev=pages.bound(max(rel(q["depth"], q["closed_depth"]) for q in scan)),
             pnarrow_dev=pages.up(100 * max(rel(q["narrow_kHz"], q["closed_narrow_kHz"]) for q in scan), 0),
             pheight_dev=pages.bound(max(rel(q["peak"], q["closed_height"]) for q in scan)),
             scan_lo="%.0f" % min(q["Delta_MHz"] for q in scan), scan_hi="%.0f" % max(q["Delta_MHz"] for q in scan))
    v.update(probe_tone_values(), **stretched_values())
    illustration = "\n".join([
        "| quantity | value |", "|---|---|",
        "| natural linewidth Γ/2π | %s MHz |" % v["Gamma"], "| axial trap frequency ω_z/2π | %s kHz |" % v["omega_z"],
        "| Lamb–Dicke parameter η, and 2η for the counter-propagating fields | %s, %s |" % (v["eta"], v["eta2"]),
        "| detuning Δ/2π | %s MHz |" % v["Delta"], "| probe ratio Ω_p/Ω_c | %s |" % v["ratio"],
        "| control and probe at the cooling condition, Ω_c/2π and Ω_p/2π | %s MHz, %s MHz |" % (v["Omega_c"], v["Omega_p"]),
        "| narrow dressed state: δ₊/2π, γ₊/2π | %s kHz, %s kHz |" % (v["shift"], v["width"]),
        "| cooling and heating rates A₋, A₊ | %s s⁻¹, %s s⁻¹ |" % (v["A_minus"], v["A_plus"]),
        "| stationary ⟨n⟩ = (Γ/4Δ)² | %s |" % v["n_ss"]])
    blocks = dict(illustration=illustration)
    content = {page: ({name: blocks[name] for name in names}, v) for page, names in PAGES.items()}
    content = pages.form_content(HERE, content, None, None, None, None)       # navigation, contents; no optimum and no number
    return pages.restrict(HERE, content)


def _pair_shift(B, depth, g, e):
    """the frequency (MHz) of the pair of ground sublevels g, e at the field B and the lattice depth, from core.structure"""
    from core import structure
    E = structure.eigenstates("5S1/2", B, depth)[0]
    return E[structure.STATES.index(e)] - E[structure.STATES.index(g)]


if __name__ == "__main__":
    t = optimize.load(RESULTS, "theory.json")
    ch = chapter_results()
    which = sys.argv[1:]                         # names of single figures to draw, for a quick look; none draws all and syncs the pages
    todo = [("two_level", lambda: two_level_figure(t)), ("interference", lambda: interference_figure(t)),
            ("dressed", lambda: dressed_figure(t)), ("autler_townes", lambda: autler_townes_figure(t)), ("fano", lambda: fano_figure(t)),
            ("motion", lambda: motion_figure(t)), ("rates", lambda: rates_figure(t)), ("dynamics", lambda: dynamics_figure(t)),
            ("zeeman", lambda: zeeman_figure(t)), ("field", lambda: field_figure(t, ch)), ("paths_scheme", lambda: paths_scheme_figure(t)),
            ("paths", lambda: paths_figure(t)), ("probe_tones", lambda: probe_tones_figure(optimize.load(RESULTS, "probe_tones.json"))),
            ("stretched", lambda: stretched_figure(optimize.load(RESULTS, "stretched.json"))),
            ("strong_field", lambda: strong_field_figure(optimize.load(RESULTS, "stretched.json"))), ("V1", lambda: validation_two_level(t)), ("V2", lambda: validation_dressed(t)),
            ("V3", lambda: validation_spectrum(t)), ("V4", lambda: validation_rates(t)), ("V5", lambda: validation_zeeman(t)),
            ("V6", lambda: validation_paths(t))]
    for name, fn in todo:
        if not which or name in which:
            fn()
    if not which:
        pages.sync_all(HERE, page_content())
        print("figures and pages written")
