"""The figures of chapter 1, drawn from the files in results/ that run.py writes, and saved in images/ through core.style.save.

    python plots.py
"""
import json
import os
import sys
import numpy as np
from matplotlib.colors import LogNorm
from matplotlib.lines import Line2D

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)
from core import style, level_scheme as LS                     # noqa: E402
import model as M                                                # noqa: E402

IMAGES = os.path.join(HERE, "images")
ME, CF, RR = style.COLOR["master equation"], style.COLOR["closed form"], style.COLOR["reduced recoil"]


def load(name):
    with open(os.path.join(HERE, "results", name)) as f:
        return json.load(f)


def scheme(opt):
    """the three levels of the model at the optimum, with the control and the probe"""
    s = opt["settings"]
    B, U = M.FIELD_G, M.STARK_MHZ
    lv = LS.levels(B, U, keep=LS.LAMBDA, interference=((2, 0),))
    E = {(l.block, l.F, l.m): l.E for l in lv}
    f_control = s["Delta_MHz"] + E[("excited", 2, 0)] - E[("ground", 2, 1)]
    f_probe = s["Delta_MHz"] + s["delta_kHz"] * 1e-3 + E[("excited", 2, 0)] - E[("ground", 1, -1)]
    tones = [LS.Tone("control", f_control, {-1: 1.0}, s["Omega_c_MHz"] / M.DIPOLE_CONTROL, ((2, 1), (2, 0))),
             LS.Tone("probe", f_probe, {1: 1.0}, s["Omega_p_MHz"] / M.DIPOLE_PROBE, ((1, -1), (2, 0)))]
    style.setup()
    fig = style.plt.figure(figsize=(style.WIDTH_CM["one"] * style.CM, 13.0 * style.CM))
    ax = fig.add_axes([0.02, 0.27, 0.96, 0.43])
    dr = LS.draw(ax, lv, tones, B, U)
    LS.table(fig, dr, [0.0, 0.0, 1.0, 0.17])
    LS.legend(fig, dr, ncol=1)
    LS.save(fig, dr, os.path.join(IMAGES, "fig1_scheme"))


def benchmark(b):
    pts = b["points"]
    fig, axs = style.figure("two", 6.2, ncols=3)
    fig.subplots_adjust(left=0.08, right=0.99, bottom=0.2, top=0.8, wspace=0.42)

    def series(kind, scale, key):
        p = sorted([q for q in pts if q["kind"] == kind and q["eta_scale"] == scale], key=lambda q: q["value"])
        return np.array([q["value"] for q in p]), np.array([q[key] for q in p])
    # (a) the stationary occupation against the probe ratio
    ax = axs[0]
    for scale, color, mk in ((1.0, ME, "o"), (0.1, RR, "^")):
        x, y = series("ratio", scale, "n_ss")
        ax.plot(x, y, color=color, marker=mk, ls="-", lw=0.8)
    x, y = series("ratio", 1.0, "n_ss_closed")
    ax.plot(x, y, color=CF, ls=style.DASHED)
    ax.set(xscale="log", yscale="log", xlabel="probe ratio Ω$_p$/Ω$_c$", ylabel="stationary ⟨n⟩")
    # (b) the relaxation rate against the probe ratio
    ax = axs[1]
    for scale, color, mk in ((1.0, ME, "o"), (0.1, RR, "^")):
        x, y = series("ratio", scale, "W")
        ax.plot(x, y, color=color, marker=mk, ls="-", lw=0.8)
        x, y = series("ratio", scale, "W_closed")
        ax.plot(x, y, color=CF, ls=style.DASHED)
    ax.set(xscale="log", yscale="log", xlabel="probe ratio Ω$_p$/Ω$_c$", ylabel="relaxation rate W (s$^{-1}$)")
    # (c) the stationary occupation against the detuning, weak probe
    ax = axs[2]
    for scale, color, mk in ((1.0, ME, "o"), (0.1, RR, "^")):
        x, y = series("detuning", scale, "n_ss")
        ax.plot(x, y, color=color, marker=mk, ls="-", lw=0.8)
    x, y = series("detuning", 1.0, "n_ss_closed")
    ax.plot(x, y, color=CF, ls=style.DASHED)
    ax.set(xscale="log", yscale="log", xlabel="detuning Δ/2π (MHz)", ylabel="stationary ⟨n⟩")
    for ax, letter in zip(axs, "abc"):
        style.panel(ax, letter)
    handles = [Line2D([], [], color=ME, marker="o", lw=0.8), Line2D([], [], color=RR, marker="^", lw=0.8),
               Line2D([], [], color=CF, ls=style.DASHED)]
    fig.legend(handles, ["master equation, η = %.3f" % b["eta"], "master equation, η/10", "closed form"], loc="upper center",
               ncol=3, bbox_to_anchor=(0.5, 1.0))
    style.save(fig, os.path.join(IMAGES, "fig2_benchmark"))


def opt_map(m, opt):
    D, R = np.array(m["detunings"]), np.array(m["ratios"])
    grid = {key: np.full((len(R), len(D)), np.nan) for key in ("n_10ms", "n_ss")}
    for p in m["points"]:
        i, j = R.tolist().index(p["ratio"]), D.tolist().index(p["Delta_MHz"])
        for key in grid:
            grid[key][i, j] = p[key]
    edges = lambda v: np.exp(np.concatenate([[1.5 * np.log(v[0]) - 0.5 * np.log(v[1])], 0.5 * (np.log(v[1:]) + np.log(v[:-1])),
                                            [1.5 * np.log(v[-1]) - 0.5 * np.log(v[-2])]]))
    lo = min(np.nanmin(g) for g in grid.values())
    norm = LogNorm(vmin=10 ** np.floor(np.log10(lo)), vmax=1.0)
    fig, axs = style.figure("two", 7.0, ncols=2)
    fig.subplots_adjust(left=0.08, right=0.88, bottom=0.17, top=0.9, wspace=0.25)
    s = opt["settings"]
    for ax, key, letter in zip(axs, ("n_10ms", "n_ss"), "ab"):
        mesh = ax.pcolormesh(edges(D), edges(R), grid[key], norm=norm, cmap="cividis", shading="flat")
        cs = ax.contour(D, R, np.log10(grid[key]), levels=[-4, -3, -2, -1], colors="white", linewidths=0.5, linestyles="solid")
        ax.clabel(cs, fmt={v: "10$^{%d}$" % v for v in cs.levels}, fontsize=style.TEXT_MIN_PT, inline=True, inline_spacing=2)
        ax.plot([s["Delta_MHz"]], [s["ratio"]], marker="*", ms=9, mfc="white", mec=style.INK, mew=0.8, ls="none")
        ax.set(xscale="log", yscale="log", xlabel="detuning Δ/2π (MHz)", ylabel="probe ratio Ω$_p$/Ω$_c$")
        style.panel(ax, letter)
    cax = fig.add_axes([0.9, 0.17, 0.018, 0.73], label="<colorbar>")
    cb = fig.colorbar(mesh, cax=cax)
    cb.set_label("⟨n⟩")
    style.save(fig, os.path.join(IMAGES, "fig3_map"))


def optimum(opt):
    fig, axs = style.figure("two", 6.6, ncols=3)
    fig.subplots_adjust(left=0.08, right=0.99, bottom=0.19, top=0.76, wspace=0.42)
    t = np.array(opt["times_us"]) * 1e-3
    dotted, thin = (0, (1, 1.5)), 0.8
    c = opt["delta_zero"]["closed"]                       # the closed-form rate equation at the best settings with delta = 0
    closed = c["n_ss"] + (opt["nbar_start"] - c["n_ss"]) * np.exp(-c["W"] * t * 1e-3)
    ax = axs[0]
    ax.plot(t, opt["n_t"], color=ME, lw=1.2)
    ax.plot(t, opt["n_t_delta_zero"], color=ME, lw=thin, ls=style.DASHED)
    ax.plot(t, closed, color=CF, lw=thin, ls=style.DASHED)
    ax.axhline(opt["n_ss"], color=style.MUTED, lw=0.6, ls=dotted)
    ax.set(yscale="log", xlim=(0, 10), ylim=(1e-5, 5), xlabel="time (ms)", ylabel="⟨n⟩")
    ax = axs[1]
    x = [q["value"] for q in opt["scan_power"]]
    ax.plot(x, [q["n_10ms"] for q in opt["scan_power"]], color=ME, lw=1.2)
    ax.plot(x, [q["n_ss"] for q in opt["scan_power"]], color=ME, lw=thin, ls=dotted)
    ax.set(yscale="log", xlabel="change of both powers (%)", ylabel="⟨n⟩")
    ax = axs[2]
    x = [q["value"] for q in opt["scan_delta"]]
    ax.plot(x, [q["n_10ms"] for q in opt["scan_delta"]], color=ME, lw=1.2)
    ax.plot(x, [q["n_ss"] for q in opt["scan_delta"]], color=ME, lw=thin, ls=dotted)
    ax.set(yscale="log", xlabel="two-photon detuning δ/2π (kHz)", ylabel="⟨n⟩")
    for ax, letter in zip(axs, "abc"):
        style.panel(ax, letter)
    handles = [Line2D([], [], color=ME, lw=1.2), Line2D([], [], color=ME, lw=thin, ls=style.DASHED),
               Line2D([], [], color=CF, lw=thin, ls=style.DASHED), Line2D([], [], color=ME, lw=thin, ls=dotted),
               Line2D([], [], color=style.MUTED, lw=0.6, ls=dotted)]
    fig.legend(handles, ["master equation at the optimum: ⟨n⟩(t) in (a), after 10 ms in (b, c)", "master equation, best settings at δ = 0",
                         "closed-form rate equation, best settings at δ = 0", "master equation, stationary ⟨n⟩",
                         "stationary ⟨n⟩ at the optimum"], loc="upper center", ncol=2, bbox_to_anchor=(0.5, 1.04))
    style.save(fig, os.path.join(IMAGES, "fig4_optimum"))


if __name__ == "__main__":
    os.makedirs(IMAGES, exist_ok=True)
    opt = load("optimum.json")
    scheme(opt)
    benchmark(load("benchmark.json"))
    opt_map(load("map.json"), opt)
    optimum(opt)
    print("figures written to", IMAGES)
