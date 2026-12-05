"""The figures that every chapter draws, by one function each, so that they cannot differ from chapter to chapter:

    scheme(model, settings, images)                 the level scheme of the three-level model at the optimum, with its table
    manifold_scheme(problem, settings, images)      the level scheme of the D1 manifold with its four tones at the optimum
    map_figure(map_results, optimum, images)        <n> after 10 ms and stationary over the detuning and the probe ratio
    optimum_figure(optimum, images, previous)       <n>(t) at the optimum, against the previous chapter's optimum, and the tolerances
    dynamics_figure(optima, images)                 <n>(t) for the three starts, each at its own optimum, and the axial distribution

save() checks a figure (core/style.py), writes it as PDF and PNG, and records in images/manifest.json the SHA-256 digest of every results
file it was drawn from; check_manifest() refuses an image without a record or drawn from a results file that has changed since.
"""
import hashlib
import json
import os
import numpy as np
from matplotlib.colors import LogNorm
from matplotlib.lines import Line2D
from matplotlib.ticker import FuncFormatter, LogLocator, NullFormatter
from . import style, level_scheme as LS, threelevel as T

ME, CF = style.COLOR["master equation"], style.COLOR["closed form"]
PREVIOUS = style.MUTED
DOTTED = (0, (1, 1.5))
DASHDOT = (0, (5, 1.5, 1, 1.5))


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
    lv = LS.levels(0.0, 0.0, keep=LS.LAMBDA, blocks=[LS.CLOCK])
    # the two tones are independent; the modulators enter in chapter 4
    fig, dr = LS.figure(lv, scheme_tones(model, s), 0.0, 0.0, sidebands=False)
    save(fig, images, name, sources, scheme_drawing=dr)
    return dr


def manifold_scheme(problem, s, images, sources, name="fig1_scheme"):
    """the D1 manifold at the field and lattice depth of the problem, with the four tones of the settings s"""
    from . import d1
    S = problem.model.S
    lv = LS.levels(S.B_G, S.U_MHz, blocks=problem.model.coherent)
    refs = {"control": (d1.G2, d1.E0), "probe": (d1.G1, d1.E0), "F = 1 repumper": d1.REP1_REFERENCE, "F = 2 repumper": d1.REP2_REFERENCE}
    tones = [LS.Tone(t.name, t.f_MHz, {t.q: 1.0}, t.rabi0_MHz, refs[t.name]) for t in s.tones(problem.model)[0]]
    # the tones are sidebands of the modulator only from chapter 4 on
    fig, dr = LS.figure(lv, tones, S.B_G, S.U_MHz, sidebands=getattr(problem, "sidebands", False))
    # the scheme is the model: every transition drawn or listed has the Rabi frequency and the detuning of the model's own couplings
    model = {(j, g, e): (abs(Om) / d1.TWO_PI, D / d1.TWO_PI) for j, g, e, Om, D in problem.model.couplings(s.tones(problem.model)[0])}
    drawn = {(a.tone, (a.g.F, a.g.m), (a.e.F, a.e.m)): (a.rabi, a.detuning) for a in dr.arrows + dr.outside}
    if set(drawn) != set(model) or any(abs(drawn[k][0] - model[k][0]) > 1e-9 * model[k][0] or abs(drawn[k][1] - model[k][1]) > 1e-9
                                       for k in model):
        raise AssertionError("the level scheme does not show the couplings of the model at these settings")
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
    lo, hi = min(np.nanmin(g) for g in grid.values()), max(np.nanmax(g) for g in grid.values())
    norm = LogNorm(vmin=10 ** np.floor(np.log10(lo)), vmax=10 ** np.ceil(np.log10(hi)))
    fig, axs = style.figure("two", 7.0, ncols=2)
    fig.subplots_adjust(left=0.08, right=0.88, bottom=0.17, top=0.9, wspace=0.25)
    s = opt["settings"]
    for ax, key, letter in zip(axs, ("n_10ms", "n_ss"), "ab"):
        mesh = ax.pcolormesh(edges(D), edges(R), grid[key], norm=norm, cmap="cividis", shading="flat")
        cs = ax.contour(D, R, np.log10(grid[key]), levels=[-4, -3, -2, -1], colors="white", linewidths=0.5, linestyles="solid")
        ax.clabel(cs, fmt={v: "10$^{%d}$" % v for v in cs.levels}, fontsize=style.TEXT_MIN_PT, inline=True, inline_spacing=2)
        ax.plot([s["Delta_MHz"]], [s["ratio"]], marker="*", ms=9, mfc="white", mec=style.INK, mew=0.8, ls="none")
        ax.set(xscale="log", yscale="log", xlabel="detuning Δ/2π (MHz)", ylabel="probe ratio Ω$_p$/Ω$_c$")
        for axis in (ax.xaxis, ax.yaxis):                 # plain numbers at 1, 2 and 5 times a power of ten, also within one decade
            axis.set_major_locator(LogLocator(base=10, subs=(1.0, 2.0, 5.0)))
            axis.set_major_formatter(FuncFormatter(lambda v, _: "%g" % v))
            axis.set_minor_formatter(NullFormatter())
        style.panel(ax, letter)
    cax = fig.add_axes([0.9, 0.17, 0.018, 0.73], label="<colorbar>")
    fig.colorbar(mesh, cax=cax).set_label("⟨n⟩")
    save(fig, images, name, sources)


# the optimum --------------------------------------------------------------------------------------------------------------------------------
def optimum_figure(opt, images, sources, previous=None, closed_form=False, name="fig4_optimum",
                   delta_label="two-photon detuning δ/2π (kHz)", previous_here=None):
    """(a) <n>(t) at the optimum, at the best settings with delta = 0 and, if given, at the previous chapter's optimum in its own model
    (previous is (label, optimum dict)) and in the model of this chapter (previous_here is (label, dict of times_us and n_t)); with
    closed_form, the closed-form rate equation at the delta = 0 settings. (b, c) the tolerances"""
    fig, axs = style.figure("two", 6.2, ncols=3)
    fig.subplots_adjust(left=0.08, right=0.99, bottom=0.2, top=0.8, wspace=0.42)
    t = np.array(opt["times_us"]) * 1e-3
    thin = 0.8
    handles, labels = [Line2D([], [], color=ME, lw=1.2)], ["optimum"]
    ax = axs[0]
    ax.plot(t, opt["n_t"], color=ME, lw=1.2)
    if "n_t_delta_zero" in opt:
        ax.plot(t, opt["n_t_delta_zero"], color=ME, lw=thin, ls=style.DASHED)
        handles.append(Line2D([], [], color=ME, lw=thin, ls=style.DASHED))
        labels.append("best at δ = 0")
    if previous is not None:
        label, prev = previous
        ax.plot(np.array(prev["times_us"]) * 1e-3, prev["n_t"], color=PREVIOUS, lw=1.0, ls=(0, (6, 2)))
        handles.append(Line2D([], [], color=PREVIOUS, lw=1.0, ls=(0, (6, 2))))
        labels.append(label)
    if previous_here is not None:
        label, here = previous_here
        ax.plot(np.array(here["times_us"]) * 1e-3, here["n_t"], color=PREVIOUS, lw=1.0, ls=DASHDOT)
        handles.append(Line2D([], [], color=PREVIOUS, lw=1.0, ls=DASHDOT))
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
    for ax, key, xlabel in ((axs[1], "scan_power", "change of both powers (%)"), (axs[2], "scan_delta", delta_label)):
        x = [q["value"] for q in opt[key]]
        y = [q["n_10ms"] for q in opt[key]] + [q["n_ss"] for q in opt[key]]
        ax.plot(x, [q["n_10ms"] for q in opt[key]], color=ME, lw=1.2)
        ax.plot(x, [q["n_ss"] for q in opt[key]], color=ME, lw=thin, ls=DOTTED)
        # a logarithmic axis for a variation of more than a decade, and a linear one, in units of 10^-k, for a flatter optimum
        if max(y) / min(y) > 10:
            ax.set(yscale="log", xlabel=xlabel, ylabel="⟨n⟩")
        else:
            e = int(np.floor(np.log10(max(y))))
            span = max(y) - min(y)
            ax.set(xlabel=xlabel, ylabel="⟨n⟩ (10$^{%d}$)" % e, ylim=(min(y) - 0.1 * span, max(y) + 0.3 * span))
            ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _, e=e: "%g" % round(v / 10 ** e, 3)))
    for ax, letter in zip(axs, "abc"):
        style.panel(ax, letter, y=1.1)
    fig.legend(handles, labels, loc="upper center", ncol=len(labels), bbox_to_anchor=(0.5, 1.0))
    save(fig, images, name, sources)


# the dynamics ------------------------------------------------------------------------------------------------------------------------
START_STYLE = {"colder": (0, (1, 1.5)), "default": "-", "hotter": style.DASHED}


def dynamics_figure(optima, images, sources, name="fig5_dynamics"):
    """(a) <n>(t) from each start, each at its own optimum (optima maps a start name to its optimum); (b) the axial distribution P_n at a
    few times, from the default start"""
    from matplotlib import colormaps
    fig, axs = style.figure("two", 6.4, ncols=2)
    fig.subplots_adjust(left=0.08, right=0.98, bottom=0.2, top=0.8, wspace=0.3)
    ax = axs[0]
    handles, labels = [], []
    shade = lambda i, n: cmap(0.78 * i / max(n - 1, 1))                # the dark end of cividis, readable on white
    for start in ("colder", "default", "hotter"):
        if start not in optima:
            continue
        o = optima[start]
        ax.plot(np.array(o["times_us"]) * 1e-3, o["n_t"], color=ME, lw=1.2, ls=START_STYLE[start])
        handles.append(Line2D([], [], color=ME, lw=1.2, ls=START_STYLE[start]))
        labels.append("%g/%g µK" % (o["start"]["T_radial_uK"], o["start"]["T_axial_uK"]))
    ax.set(yscale="log", xlim=(0, 10), xlabel="time (ms)", ylabel="⟨n⟩")
    fig.legend(handles, labels, loc="upper left", ncol=len(labels), bbox_to_anchor=(0.04, 1.0), handlelength=1.8, columnspacing=0.9)
    ax = axs[1]
    o = optima["default"]
    cmap = colormaps["cividis"]
    times = o["dynamics_times_us"]
    handles, labels = [], []
    for i, (t, p) in enumerate(zip(times, o["populations"])):
        p = np.array(p)
        n = np.arange(len(p))
        keep = p > 1e-12
        ax.plot(n[keep], p[keep], color=shade(i, len(times)), lw=1.0, marker="o", ms=2.5)
        handles.append(Line2D([], [], color=shade(i, len(times)), lw=1.0, marker="o", ms=2.5))
        labels.append("%g ms" % (1e-3 * t))
    ax.set(yscale="log", ylim=(1e-12, 1.5), xlabel="axial level n", ylabel="population P$_n$")
    for ax, letter in zip(axs, "ab"):
        style.panel(ax, letter, y=1.06)
    fig.legend(handles, labels, loc="upper right", ncol=len(labels), bbox_to_anchor=(0.99, 1.0), handlelength=1.4, columnspacing=0.7)
    save(fig, images, name, sources)


# the figures of the README of the repository --------------------------------------------------------------------------------------------
def setup_figure(root):
    """the apparatus behind the simulation, from config.py: (a) the loading of the atoms from the molasses into the fiber by the moving
    lattice, with the Gaussian envelope w(z) of the lattice beams above the fiber tip; (b) the path of the 795 nm light"""
    import config
    from matplotlib.patches import FancyArrowPatch, Rectangle, FancyBboxPatch
    from . import trap
    ld = trap.loading()
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, 8.0 * style.CM))
    style.setup()
    ax = fig.add_axes([0.08, 0.14, 0.26, 0.78])
    z = np.linspace(0.0, 8.0, 200)
    w = config.MODE_RADIUS_UM * np.sqrt(1 + (z / ld["zR_mm"]) ** 2)
    ax.fill_betweenx(z, -w, w, color=style.COLOR["closed form"], alpha=0.25, lw=0)
    ax.plot(w, z, color=style.COLOR["closed form"], lw=0.8)
    ax.plot(-w, z, color=style.COLOR["closed form"], lw=0.8)
    a_c = trap.core_radius_um()
    for x0 in (-170.0, a_c):
        ax.add_patch(Rectangle((x0, -1.5), 170.0 - a_c, 1.5, color=style.LIGHT, lw=0))
    for zi in np.linspace(0.6, 6.4, 12):                                  # the planes of the lattice, not to scale
        wi = config.MODE_RADIUS_UM * np.sqrt(1 + (zi / ld["zR_mm"]) ** 2)
        ax.plot([-0.8 * wi, 0.8 * wi], [zi, zi], color=style.INK, lw=0.4)
    h = config.LOADING_HEIGHT_MM
    ax.add_patch(Rectangle((-170.0, h - 0.35), 340.0, 0.7, color=style.COLOR["reduced recoil"], alpha=0.35, lw=0))
    ax.add_patch(FancyArrowPatch((0, h - 0.5), (0, 0.3), arrowstyle="-|>", mutation_scale=8, color=style.INK, lw=1.0))
    ax.text(-160, h + 0.5, "molasses, %g µK" % config.MOLASSES_TEMPERATURE_UK, fontsize=style.TEXT_MIN_PT, va="bottom")
    ax.text(75, 1.8, "moving\nlattice", fontsize=style.TEXT_MIN_PT, va="center")
    ax.text(-160, -0.75, "fiber", fontsize=style.TEXT_MIN_PT, va="center")
    ax.set(xlim=(-170, 170), ylim=(-1.5, 8.6), xlabel="distance from the axis (µm)", ylabel="height above the fiber tip (mm)")
    style.panel(ax, "a", y=1.03)
    ax2 = fig.add_axes([0.38, 0.06, 0.61, 0.86])
    ax2.set_axis_off()
    ax2.xaxis.set_visible(False)
    ax2.yaxis.set_visible(False)
    ax2.set(xlim=(0, 10), ylim=(0, 6))
    boxes = [(0.2, "laser\n795 nm"), (2.2, "fiber EOM\nf$_{EOM}$, β"), (4.4, "hollow-core\nfiber, atoms"), (6.6, "AOM, twice\nf$_A$ in all"),
             (8.6, "λ/4 and\nmirror")]
    for x0, label in boxes:
        ax2.add_patch(FancyBboxPatch((x0, 2.4), 1.3, 1.2, boxstyle="round,pad=0.05", fc="white", ec=style.INK, lw=0.8))
        ax2.text(x0 + 0.65, 3.0, label, fontsize=style.TEXT_MIN_PT, ha="center", va="center")
    for x0, x1 in ((1.55, 2.15), (3.55, 4.35), (5.75, 6.55), (7.95, 8.55)):
        ax2.add_patch(FancyArrowPatch((x0, 3.3), (x1, 3.3), arrowstyle="-|>", mutation_scale=7, color=style.COLOR["carrier"], lw=1.0))
    for x0, x1 in ((8.55, 7.95), (6.55, 5.75)):
        ax2.add_patch(FancyArrowPatch((x0, 2.7), (x1, 2.7), arrowstyle="-|>", mutation_scale=7, color=style.COLOR["carrier"], lw=1.0,
                                      linestyle=style.DASHED))
    ax2.text(5.0, 4.4, "forward, +z, σ⁻: carrier = control,\nupper sideband = F = 1 repumper", fontsize=style.TEXT_MIN_PT, ha="center",
             va="bottom")
    ax2.text(5.0, 1.6, "backward, −z, σ⁺, shifted by f$_A$, power R:\ncarrier = F = 2 repumper, upper sideband = probe",
             fontsize=style.TEXT_MIN_PT, ha="center", va="top")
    style.panel(ax2, "b", x=0.0, y=1.03)
    save(fig, os.path.join(root, "images"), "setup", [])


# the figure of the README of the repository ---------------------------------------------------------------------------------------------
def headline_figure(root):
    """<n> after 10 ms from the default start through the chapters: at the optimum of each chapter, and at the optimum of the previous
    chapter evaluated in the model of the chapter, which shows the effect of each refinement before and after the settings are optimized
    again; drawn from the optimum of every chapter into images/ of the repository"""
    from . import optimize as O
    rows = []
    for chapter in sorted(d for d in os.listdir(root) if d[:2].isdigit() and os.path.isdir(os.path.join(root, d))):
        path = os.path.join(root, chapter, "results", "optimum.json")
        if os.path.exists(path):
            o = O.load(os.path.dirname(path), "optimum.json")
            r = o["refinement"]
            first = r.get("first_start", r["path"][0]) if "path" in r else None
            rows.append((int(chapter[:2]), o["n_10ms"], np.exp(first[1]) if first else np.nan, path))
    x, n, before = (np.array([r[i] for r in rows], float) for i in range(3))
    fig, ax = style.figure("one", 7.0)
    fig.subplots_adjust(left=0.2, right=0.96, bottom=0.17, top=0.76)
    for xi, a, b in zip(x, n, before):
        if np.isfinite(b):
            ax.plot([xi, xi], [b, a], color=style.LIGHT, lw=1.0, zorder=1)
    ax.plot(x, before, ls="none", marker="s", ms=4.5, mfc="white", mec=PREVIOUS, zorder=2)
    ax.plot(x, n, color=ME, lw=1.0, marker="o", ms=4.0, zorder=3)
    ax.set(yscale="log", xlabel="chapter", ylabel="⟨n⟩ after 10 ms", xticks=x, xlim=(x[0] - 0.5, x[-1] + 0.5))
    fig.legend([Line2D([], [], color=ME, lw=1.0, marker="o", ms=4.0), Line2D([], [], ls="none", marker="s", ms=4.5, mfc="white", mec=PREVIOUS)],
               ["optimum of the chapter", "optimum of the previous chapter, in this model"], loc="upper center", ncol=1,
               bbox_to_anchor=(0.55, 1.0), handlelength=1.6)
    save(fig, os.path.join(root, "images"), "headline", [r[3] for r in rows])


# the figures of a chapter on the D1 manifold ----------------------------------------------------------------------------------------------
def manifold_figures(problem, results, images, previous=None, scheme=True):
    """the four figures of every chapter after chapter 1 (core.manifold): the scheme of the optimum, the map, the optimum against the
    previous chapter (previous is (label, path of its optimum.json)), and the dynamics from the three starts. A chapter whose first figure is
    its own passes scheme=False"""
    from . import optimize as O, parameters as par
    path = lambda name: os.path.join(results, name)
    opt = O.load(results, "optimum.json")
    if scheme:
        manifold_scheme(problem, problem.settings(np.array(opt["refinement"]["x"])), images, [path("optimum.json")])
    map_figure(O.load(results, "map.json"), opt, images, [path("map.json"), path("optimum.json")], name="fig2_map")
    prev = None if previous is None else (previous[0], O.load(os.path.dirname(previous[1]), os.path.basename(previous[1])))
    here = None
    if previous is not None and os.path.exists(path("previous.json")):
        here = (previous[0] + ", this model", O.load(results, "previous.json"))
    optimum_figure(opt, images, [path("optimum.json")] + ([previous[1]] if previous else []) + ([path("previous.json")] if here else []),
                   previous=prev, name="fig3_optimum", previous_here=here,
                   delta_label="two-photon detuning δ$_{eff}$/2π (kHz)" if "delta_eff_kHz" in opt["settings"] else "two-photon detuning δ/2π (kHz)")
    optima = {s: O.load(results, O.filename("optimum", s)) for s in par.STARTS if os.path.exists(path(O.filename("optimum", s)))}
    dynamics_figure(optima, images, [path(O.filename("optimum", s)) for s in optima], name="fig4_dynamics")
