"""The figures that every chapter draws, by one function each, so that they cannot differ from chapter to chapter:

    scheme(model, settings, images)                 the level scheme of the optimum, with its table of transitions
    map_figure(map_results, optimum, images)        <n> after 10 ms and stationary over the detuning and the probe ratio
    optimum_figure(optimum, images, previous)       <n>(t) at the optimum, against the previous chapter's optimum, and the tolerances

save() checks a figure (core/style.py), writes it as PDF and PNG, and records in images/manifest.json the SHA-256 digest of every results
file it was drawn from; check_manifest() refuses an image without a record or drawn from a results file that has changed since.
"""
import hashlib
import json
import os
import numpy as np
from matplotlib.colors import LogNorm
from matplotlib.lines import Line2D
from . import style, level_scheme as LS, threelevel as T

ME, CF = style.COLOR["master equation"], style.COLOR["closed form"]
PREVIOUS = style.MUTED
DOTTED = (0, (1, 1.5))


def _digest(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def save(fig, images, name, sources, scheme_drawing=None):
    """check and save the figure images/name.{pdf,png}, and record the digests of its sources (paths of results files)"""
    os.makedirs(images, exist_ok=True)
    if scheme_drawing is not None:
        LS.save(fig, scheme_drawing, os.path.join(images, name))
    else:
        style.save(fig, os.path.join(images, name))
    path = os.path.join(images, "manifest.json")
    manifest = json.load(open(path)) if os.path.exists(path) else {}
    manifest[name] = {os.path.relpath(src, images): _digest(src) for src in sources}
    with open(path, "w") as f:
        json.dump(manifest, f, indent=1, sort_keys=True)


def check_manifest(images):
    """the problems of a folder of figures: an image without a record, or a record whose sources changed"""
    problems = []
    path = os.path.join(images, "manifest.json")
    manifest = json.load(open(path)) if os.path.exists(path) else {}
    for f in sorted(os.listdir(images)):
        if f.endswith(".png") and f[:-4] not in manifest:
            problems.append("%s has no record of its sources" % f)
    for name, sources in manifest.items():
        if not os.path.exists(os.path.join(images, name + ".png")):
            problems.append("%s is recorded but missing" % name)
        for rel, digest in sources.items():
            src = os.path.normpath(os.path.join(images, rel))
            if not os.path.exists(src) or _digest(src) != digest:
                problems.append("%s was drawn from %s, which has changed since" % (name, rel))
    return problems


# the level scheme ---------------------------------------------------------------------------------------------------------------------------
def scheme_tones(model, s):
    """the tones of the three-level model at the settings s, as core.level_scheme.Tone: the control and the probe"""
    lv = LS.levels(0.0, 0.0, keep=LS.LAMBDA)
    E = {(l.block, l.F, l.m): l.E for l in lv}
    f_control = s.Delta_MHz + E[("excited", 2, 0)] - E[("ground", 2, 1)]
    f_probe = s.Delta_MHz + 1e-3 * s.delta_kHz + E[("excited", 2, 0)] - E[("ground", 1, -1)]
    reduced_c, reduced_p = s.Omega_c / T.TWO_PI / T.DIPOLE_CONTROL, s.Omega_p / T.TWO_PI / T.DIPOLE_PROBE
    return [LS.Tone("control", f_control, {-1: 1.0}, reduced_c, ((2, 1), (2, 0))), LS.Tone("probe", f_probe, {1: 1.0}, reduced_p, ((1, -1), (2, 0)))]


def scheme(model, s, images, sources, name="fig1_scheme"):
    """the three levels of the model at the settings s, without field and trap light, with the tones of the model"""
    lv = LS.levels(0.0, 0.0, keep=LS.LAMBDA, interference=((2, 0),))
    tones = scheme_tones(model, s)
    style.setup()
    fig = style.plt.figure(figsize=(style.WIDTH_CM["one"] * style.CM, 13.0 * style.CM))
    ax = fig.add_axes([0.02, 0.27, 0.96, 0.43])
    dr = LS.draw(ax, lv, tones, 0.0, 0.0)
    LS.table(fig, dr, [0.0, 0.0, 1.0, 0.17])
    LS.legend(fig, dr, ncol=2)
    save(fig, images, name, sources, scheme_drawing=dr)
    return dr


# the map ------------------------------------------------------------------------------------------------------------------------------------
def map_figure(m, opt, images, sources, name="fig3_map"):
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
    fig.colorbar(mesh, cax=cax).set_label("⟨n⟩")
    save(fig, images, name, sources)


# the optimum --------------------------------------------------------------------------------------------------------------------------------
def optimum_figure(opt, images, sources, previous=None, closed_form=False, name="fig4_optimum"):
    """(a) <n>(t) at the optimum, at the best settings with delta = 0 and, if given, at the previous chapter's optimum (previous is
    (label, optimum dict)); with closed_form, the closed-form rate equation at the delta = 0 settings. (b, c) the tolerances"""
    fig, axs = style.figure("two", 6.2, ncols=3)
    fig.subplots_adjust(left=0.08, right=0.99, bottom=0.2, top=0.8, wspace=0.42)
    t = np.array(opt["times_us"]) * 1e-3
    thin = 0.8
    handles, labels = [Line2D([], [], color=ME, lw=1.2), Line2D([], [], color=ME, lw=thin, ls=style.DASHED)], ["optimum", "best at δ = 0"]
    ax = axs[0]
    ax.plot(t, opt["n_t"], color=ME, lw=1.2)
    ax.plot(t, opt["n_t_delta_zero"], color=ME, lw=thin, ls=style.DASHED)
    if previous is not None:
        label, prev = previous
        ax.plot(np.array(prev["times_us"]) * 1e-3, prev["n_t"], color=PREVIOUS, lw=1.0, ls=(0, (6, 2)))
        handles.append(Line2D([], [], color=PREVIOUS, lw=1.0, ls=(0, (6, 2))))
        labels.append(label)
    if closed_form:
        c = opt["delta_zero"]["closed"]
        tc = np.linspace(0.0, t[-1], 400)                    # the closed form is analytic, so it is drawn on a fine grid
        ax.plot(tc, c["n_ss"] + (opt["nbar_start"] - c["n_ss"]) * np.exp(-c["W"] * tc * 1e-3), color=CF, lw=thin, ls=style.DASHED)
        handles.append(Line2D([], [], color=CF, lw=thin, ls=style.DASHED))
        labels.append("closed form, best at δ = 0")
    ax.axhline(opt["n_ss"], color=ME, lw=thin, ls=DOTTED)
    handles.append(Line2D([], [], color=ME, lw=thin, ls=DOTTED))
    labels.append("stationary")
    ax.set(yscale="log", xlim=(0, 10), ylim=(1e-5, 5), xlabel="time (ms)", ylabel="⟨n⟩")
    for ax, key, xlabel in ((axs[1], "scan_power", "change of both powers (%)"), (axs[2], "scan_delta", "two-photon detuning δ/2π (kHz)")):
        x = [q["value"] for q in opt[key]]
        ax.plot(x, [q["n_10ms"] for q in opt[key]], color=ME, lw=1.2)
        ax.plot(x, [q["n_ss"] for q in opt[key]], color=ME, lw=thin, ls=DOTTED)
        ax.set(yscale="log", xlabel=xlabel, ylabel="⟨n⟩")
    for ax, letter in zip(axs, "abc"):
        style.panel(ax, letter)
    fig.legend(handles, labels, loc="upper center", ncol=len(labels), bbox_to_anchor=(0.5, 1.0))
    save(fig, images, name, sources)
