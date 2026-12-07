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
import matplotlib.transforms
import matplotlib.ticker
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


# the Fano profile ---------------------------------------------------------------------------------------------------------------------------
FANO_STYLES = [dict(color=style.MUTED, ls="-"), dict(color=style.LIGHT, ls="-")]   # the broad resonances, the nearest to the narrow one first
FANO_NARROW = dict(color=style.COLOR["interference sublevel"], ls="-")                       # the narrow resonance
FANO_SUM = dict(color=ME, ls=style.DASHED)                                                    # their sum, the Fano profile
SECOND = dict(color=style.MUTED, ls=(0, (6.0, 1.5, 1.0, 1.5)))                                # the spectrum of a second Lambda system


def _phase(A):
    """the phase of the response -A in units of pi, continuous along the frequency axis and within [0, 2) at its lower end, so that each
    resonance turns it from 0 to 1 as the frequency crosses it"""
    phi = np.unwrap(np.angle(-A))
    return (phi - 2 * np.pi * np.floor(phi[0] / (2 * np.pi) + 0.25)) / np.pi


def _resonances(f, nu):
    """the amplitude of each dressed state, Eq. (2) of core.spectrum, at the frequencies nu, with its line style and its name: the broad
    ones by their distance from the narrow one, which comes last"""
    lam, res, names = f.poles()
    order = sorted(range(len(lam) - 1), key=lambda j: abs(np.real(lam[j] - lam[-1]))) + [len(lam) - 1]
    styles = FANO_STYLES[:len(lam) - 1] + [FANO_NARROW]
    return [(res[j] / (nu - lam[j]), st, names[j]) for j, st in zip(order, styles)]


def fano_figure(f, images, sources, name, second=None):
    """the Fano profile of the dark state at the optimum (core.spectrum.Fano f), drawn as the sum of its resonances, one per dressed state:
    (a) the modulus and (b) the phase of the amplitude of each resonance and of their sum over the whole spectrum, with the probe transition
    alone; (c, d) the same around the carrier and the motional sidebands; (e) the excitation spectrum S = -2 Im A there, on a logarithmic
    scale, with the values at the carrier and the two sidebands, and, when there is one, that of the second coherent Lambda system"""
    from . import spectrum as SP
    lam, res, names = f.poles()
    S0, MHz, kHz = f.S0, SP.TWO_PI, SP.TWO_PI * 1e-3
    fig, axs = style.figure("two", 15.5, nrows=3, ncols=2)
    gs = axs[2, 0].get_gridspec()
    for ax in axs[2]:
        ax.remove()
    ax5 = fig.add_subplot(gs[2, :])
    (ax1, ax2), (ax3, ax4) = axs[0], axs[1]
    fig.subplots_adjust(left=0.08, right=0.98, bottom=0.06, top=0.86, wspace=0.25, hspace=0.55)
    # (a, b) the whole spectrum
    lo = min(np.real(lam)) - 6 * SP.GAMMA
    hi = max(np.real(lam).max(), f.sideband) + 6 * SP.GAMMA
    nu = np.concatenate([np.linspace(lo, hi, 4000), np.real(lam[-1]) + np.linspace(-5, 5, 801) * (-2 * np.imag(lam[-1]))])
    nu.sort()
    ref = np.real(f.H[0, 0])
    bare = 0.5 * SP.GAMMA / np.abs(nu - ref + 0.5j * SP.GAMMA)        # 2|A|/S_0 of the probe transition alone
    ax1.plot(nu / MHz, bare, color=style.LIGHT, lw=0.9, ls=(0, (1.0, 1.5)))
    total = 0
    for A, st, _ in _resonances(f, nu):
        total = total + A
        ax1.plot(nu / MHz, 2 * np.abs(A) / S0, lw=1.0, **st)
        ax2.plot(nu / MHz, _phase(A), lw=1.0, **st)
    ax1.plot(nu / MHz, 2 * np.abs(total) / S0, lw=1.0, **FANO_SUM)
    ax2.plot(nu / MHz, _phase(total), lw=1.0, **FANO_SUM)
    w = 2.3 * f.sideband
    for ax in (ax1, ax2):
        ax.axvspan(-w / MHz, w / MHz, color=style.LIGHT, alpha=0.35, lw=0, zorder=0)
        ax.set(xlim=(lo / MHz, hi / MHz), xlabel="probe offset ν/2π (MHz)")
    ax1.set(ylabel="modulus 2|A|/S₀", ylim=(0, 1.15))
    ax2.set(ylabel="phase (π)", ylim=(-0.15, 2.15), yticks=[0, 0.5, 1, 1.5, 2], yticklabels=["0", "0.5", "1", "1.5", "2"])
    ax1.set_title("modulus", fontsize=8)
    ax2.set_title("phase", fontsize=8)
    style.panel(ax1, "a", y=1.05)
    style.panel(ax2, "b", y=1.05)
    # (c, d) around the carrier and the sidebands: the scale of (c) shows the interference, the narrow peak is clipped
    nu = np.linspace(-w, w, 3001)
    terms = _resonances(f, nu)
    total = sum(A for A, _, _ in terms)
    tail = 2 * abs(sum(A[len(nu) // 2] for A, _, _ in terms[:-1])) / S0
    for A, st, _ in terms:
        ax3.plot(nu / kHz, 2 * np.abs(A) / S0, lw=1.0, **st)
        ax4.plot(nu / kHz, _phase(A), lw=1.0, **st)
    ax3.plot(nu / kHz, 2 * np.abs(total) / S0, lw=1.0, **FANO_SUM)
    ax4.plot(nu / kHz, _phase(total), lw=1.0, **FANO_SUM)
    top = 3.0 * tail
    nu_peak, S_peak = f.peak()
    ax3.text(0.03, 0.96, "narrow peak above the scale:\n2|A|/S₀ = %.2f" % (2 * np.max(np.abs(total)) / S0), transform=ax3.transAxes,
             fontsize=style.TEXT_MIN_PT, ha="left", va="top", bbox=dict(fc="white", ec="none", pad=0.4), zorder=6)
    ax3.set(ylabel="modulus 2|A|/S₀", ylim=(0, top))
    ax4.set(ylabel="phase (π)", ylim=(-0.15, 2.15), yticks=[0, 0.5, 1, 1.5, 2], yticklabels=["0", "0.5", "1", "1.5", "2"])
    # (e) the spectrum
    ax5.plot(nu / kHz, 0.25 * SP.GAMMA ** 2 / ((nu - ref) ** 2 + 0.25 * SP.GAMMA ** 2), color=style.LIGHT, lw=0.9, ls=(0, (1.0, 1.5)))
    S = f.spectrum(nu) / S0
    ax5.plot(nu / kHz, S, color=ME, lw=1.2)
    if second is not None:
        ax5.plot(nu / kHz, second.spectrum(nu) / second.S0, lw=0.9, **SECOND)
    marks = ((0.0, "carrier"), (f.sideband, "red"), (-f.sideband, "blue"))
    where = {"carrier": ((-5, 0), "right", "center"), "red": ((6, 0), "left", "center"), "blue": ((-5, 3), "right", "bottom")}
    for x, label in marks:
        y = float(f.spectrum([x])[0] / S0)
        ax5.plot([x / kHz], [y], ls="none", marker="o", ms=3.0, color=ME, zorder=5)
        off, ha, va = where[label]
        ax5.annotate(_sci_mpl(y), xy=(x / kHz, y), xytext=off, textcoords="offset points", fontsize=style.TEXT_MIN_PT, ha=ha, va=va,
                     bbox=dict(fc="white", ec="none", pad=0.4), zorder=6)
        ax5.text(x / kHz, 1.02, label, transform=matplotlib.transforms.blended_transform_factory(ax5.transData, ax5.transAxes),
                 fontsize=style.TEXT_MIN_PT, ha="center", va="bottom")
    _, width, _ = f.narrow()
    ax5.annotate("", xy=((nu_peak + 0.5 * width) / kHz, 0.5 * S_peak / S0), xytext=((nu_peak - 0.5 * width) / kHz, 0.5 * S_peak / S0),
                 arrowprops=dict(arrowstyle="<->", color=ME, lw=0.6, shrinkA=0, shrinkB=0, mutation_scale=5))
    ax5.set(yscale="log", ylim=(max(1e-7, 0.3 * np.min(S)), 3.0), ylabel="spectrum S(ν)/S₀")
    for ax, letter in ((ax3, "c"), (ax4, "d"), (ax5, "e")):
        for x, _ in marks:
            ax.axvline(x / kHz, color=style.LIGHT, lw=0.6, zorder=0)
        ax.set(xlim=(-w / kHz, w / kHz), xlabel="probe offset ν/2π (kHz)")
        style.panel(ax, letter, y=1.05)                   # above a tick label at the top of the axis
    handles, labels = [], []
    for k, (_, st, nm) in enumerate(_resonances(f, np.array([0.0]))):
        handles.append(Line2D([], [], lw=1.0, **st))
        labels.append("resonance %d: %s dressed state, mostly %s" % (k + 1, "narrow" if k == len(lam) - 1 else "broad", nm))
    handles += [Line2D([], [], lw=1.0, **FANO_SUM), Line2D([], [], color=style.LIGHT, lw=0.9, ls=(0, (1.0, 1.5))),
                Line2D([], [], color=ME, lw=1.2)]
    labels += ["sum of the resonances: the Fano profile", "probe transition alone", "(e) spectrum of the clock Λ system"]
    if second is not None:
        handles.append(Line2D([], [], lw=0.9, **SECOND))
        labels.append("(e) spectrum of the second Λ system")
    fig.legend(handles, labels, loc="upper center", ncol=2, bbox_to_anchor=(0.5, 1.0), handlelength=2.4, columnspacing=1.6)
    save(fig, images, name, sources)


def _sci_mpl(x):
    """x as 1.2 × 10⁻³ for a figure label, or with three decimals from 0.01"""
    if x >= 0.01:
        return "%.3f" % x
    m, e = ("%.1e" % x).split("e")
    return "%s × 10$^{%d}$" % (m, int(e))


# the field ----------------------------------------------------------------------------------------------------------------------------------


def axial_scan(field):
    """the axial scans of core.manifold.run_field merged into one sorted array of (B, <n>), finite values only"""
    rows = {round(r["B_G"], 6): r["n_10ms"] for name in ("wide", "fine", "finest") for r in field.get(name, [])}
    a = np.array(sorted(rows.items()))
    return a[np.isfinite(a[:, 1])]


def field_figure(field, clock_field_G, images, sources, name):
    """<n> after 10 ms at the settings of the optimum against the magnetic field (core.manifold.run_field): (a) along the axis, the scans
    merged, with the clock field of chapter 5 of either sign; (b) along the axis within +-30 mG of the optimum, in steps of 1 mG;
    (c) against a transverse field; (d) averaged over a quasi-static Gaussian field noise, against its rms"""
    fig, axes = style.figure("two", 11.0, ncols=2, nrows=2)
    fig.subplots_adjust(left=0.09, right=0.98, bottom=0.09, top=0.88, wspace=0.28, hspace=0.42)
    (ax1, ax2), (ax3, ax4) = axes
    B0 = field["B_opt_G"]
    a = axial_scan(field)
    n0 = float(np.interp(B0, a[:, 0], a[:, 1]))
    star = dict(ls="none", marker="*", ms=7, mfc="white", mec=ME, mew=0.8, zorder=5)
    ax1.plot(a[:, 0], a[:, 1], color=ME, lw=1.0)
    w = np.array([[r["B_G"], r["n_10ms"]] for r in field["wide"]])
    ax1.plot(w[:, 0], w[:, 1], ls="none", marker="o", ms=2.0, color=ME)
    ax1.plot([B0], [n0], **star)
    ax1.axvline(clock_field_G, color=style.LIGHT, lw=0.8, ls=(0, (1.0, 1.5)), zorder=0)   # stationary for this sign of the field only
    ax1.set(yscale="log", xlabel="axial field B (G)", ylabel="⟨n⟩ after 10 ms", xlim=(w[0, 0], w[-1, 0]))
    style.panel(ax1, "a")
    f = np.array([[r["B_G"], r["n_10ms"]] for r in field["finest"]])
    f = f[np.isfinite(f[:, 1])]
    ax2.plot(1e3 * (f[:, 0] - B0), f[:, 1], color=ME, lw=1.0, marker="o", ms=1.2)
    ax2.plot([0.0], [n0], **star)
    ax2.set(yscale="log", xlabel="B − B_opt (mG)", ylabel="⟨n⟩ after 10 ms", xlim=(1e3 * (f[0, 0] - B0), 1e3 * (f[-1, 0] - B0)))
    style.panel(ax2, "b")
    t = np.array([[r["B_t_mG"], r["n_10ms"]] for r in field["transverse"]])
    ax3.plot(t[1:, 0], t[1:, 1], color=ME, lw=1.0, marker="o", ms=2.0)
    ax3.axhline(t[0, 1], color=style.LIGHT, lw=0.8, ls=(0, (1.0, 1.5)), zorder=0)
    ax3.set(xscale="log", yscale="log", xlabel="transverse field B_t (mG)", ylabel="⟨n⟩ after 10 ms", xlim=(t[1, 0], t[-1, 0]))
    style.panel(ax3, "c")
    styles = {"optimum": "-", "other": style.DASHED}
    for point, d in field["noise"].items():
        sig = np.array([r["sigma_mG"] for r in d["averages"]])
        for kind, marker in (("axial", "o"), ("isotropic", "s")):
            ax4.plot(sig, [r[kind] for r in d["averages"]], color=ME if point == "optimum" else PREVIOUS, lw=1.0, ls=styles[point],
                     marker=marker, ms=2.5, mfc="white" if kind == "isotropic" else None)
    ax4.axhline(n0, color=style.LIGHT, lw=0.8, ls=(0, (1.0, 1.5)), zorder=0)
    ax4.set(xscale="log", yscale="log", xlabel="rms of the field noise (mG)", ylabel="mean ⟨n⟩ after 10 ms")
    style.panel(ax4, "d")
    handles = [Line2D([], [], color=ME, lw=1.0), Line2D([], [], **star), Line2D([], [], color=style.LIGHT, lw=0.8, ls=(0, (1.0, 1.5))),
               Line2D([], [], color=ME, lw=1.0, marker="o", ms=2.5), Line2D([], [], color=ME, lw=1.0, marker="s", ms=2.5, mfc="white")]
    labels = ["⟨n⟩ at the optimum settings", "optimum", "(a) clock field, +%.3f G; (c, d) unperturbed" % clock_field_G,
              "(d) axial noise", "(d) isotropic noise"]
    if "other" in field["noise"]:
        handles.append(Line2D([], [], color=PREVIOUS, lw=1.0, ls=style.DASHED))
        labels.append("(d) the other optimum, B = %.2f G" % field["noise"]["other"]["B_G"])
    fig.legend(handles, labels, loc="upper center", ncol=3, bbox_to_anchor=(0.5, 1.0), handlelength=2.0, columnspacing=1.0)
    save(fig, images, name, sources)


# the cloud ----------------------------------------------------------------------------------------------------------------------------------
def sites_figure(sites, images, sources, name):
    """the cloud of chapter 8 (core.cloud.run_sites): (a) <n> after 10 ms against the distance from the axis at the default optimum, with
    the cut of the cloud; (b) the radial distribution of each start, Eq. (1) of core.cloud"""
    from . import parameters as par
    fig, (ax1, ax2) = style.figure("two", 6.4, ncols=2)
    fig.subplots_adjust(left=0.08, right=0.98, bottom=0.18, top=0.8, wspace=0.3)
    r = np.array([q["r_um"] for q in sites["sites"]])
    n = np.array([q["n_10ms"] for q in sites["sites"]])
    ax1.plot(r, n, color=ME, lw=1.0, marker="o", ms=2.5)
    ax1.axvline(sites["r_cut_um"], color=style.LIGHT, lw=0.8, ls=(0, (1.0, 1.5)))
    ax1.set(yscale="log", xlabel="distance from the axis r (µm)", ylabel="⟨n⟩ after 10 ms", xlim=(0, sites["grid_um"][-1]))
    style.panel(ax1, "a")
    g = np.array(sites["grid_um"])
    styles = {"colder": (0, (1.0, 1.5)), "default": "-", "hotter": style.DASHED}
    for start, d in sites["distributions"].items():
        ax2.plot(g, d["P"], color=ME, lw=1.0, ls=styles.get(start, "-"), label="%s, %g µK radially" % (start, par.STARTS[start][0]))
    ax2.axvline(sites["r_cut_um"], color=style.LIGHT, lw=0.8, ls=(0, (1.0, 1.5)))
    ax2.set(xlabel="distance from the axis r (µm)", ylabel="P(r) (1/µm)", xlim=(0, g[-1]), ylim=(0, None))
    style.panel(ax2, "b")
    handles, labels = ax2.get_legend_handles_labels()
    handles.append(Line2D([], [], color=style.LIGHT, lw=0.8, ls=(0, (1.0, 1.5))))
    labels.append("cut of the cloud, where the depth falls to a tenth")
    fig.legend(handles, labels, loc="upper center", ncol=2, bbox_to_anchor=(0.5, 1.0), handlelength=2.4, columnspacing=1.4)
    save(fig, images, name, sources)


def orbits_figure(orbits, images, sources, name):
    """the radial motion of chapter 9 (core.cloud.run_orbits): <n> after 10 ms of the atoms of each radial energy, against the largest radius
    they reach, for each start at its optimum"""
    fig, ax = style.figure("one", 6.4)
    fig.subplots_adjust(left=0.2, right=0.96, bottom=0.18, top=0.78)
    styles = {"colder": (0, (1.0, 1.5)), "default": "-", "hotter": style.DASHED}
    for start in ("colder", "default", "hotter"):
        rows = [q for q in orbits["orbits"] if q["start"] == start]
        if not rows:
            continue
        ax.plot([q["r_max_um"] for q in rows], [q["n_10ms"] for q in rows], color=ME, lw=1.0, marker="o", ms=2.5, ls=styles[start],
                label=start)
    ax.set(yscale="log", xlabel="largest radius of the orbit (µm)", ylabel="⟨n⟩ after 10 ms")
    fig.legend(*ax.get_legend_handles_labels(), loc="upper center", ncol=3, bbox_to_anchor=(0.55, 1.0), handlelength=2.4)
    save(fig, images, name, sources)


def trajectories_figure(tr, images, sources, name):
    """the trajectories of chapter 10 (core.trajectories.run_trajectories), default start: (a) <n>(t) of the cloud of trajectories against
    the master equation, with five single trajectories of the innermost orbit; (b) the number of jumps in 10 ms; (c) the radial energy
    gained in 10 ms"""
    d = tr["starts"]["default"]
    t = np.array(tr["times_us"]) * 1e-3
    fig, (ax1, ax2, ax3) = style.figure("two", 6.6, ncols=3)
    fig.subplots_adjust(left=0.07, right=0.99, bottom=0.18, top=0.8, wspace=0.42)
    for row in d["orbits"][0]["samples"]:
        ax1.plot(t, row, color=style.LIGHT, lw=0.6)
    m, e = np.array(d["mean"]), np.array(d["sem"])
    ax1.fill_between(t, m - e, m + e, color=PREVIOUS, alpha=0.3, lw=0)
    ax1.plot(t, m, color=PREVIOUS, lw=1.0)
    ax1.plot(t, d["master"], color=ME, lw=1.0, ls=style.DASHED)
    ax1.set(xscale="log", yscale="log", xlabel="time (ms)", ylabel="⟨n⟩", xlim=(t[0], t[-1]))
    style.panel(ax1, "a")
    jumps = np.concatenate([o["jumps"] for o in d["orbits"]])
    ax2.hist(jumps, bins=np.arange(-0.5, jumps.max() + 1.5), color=PREVIOUS, alpha=0.8)
    ax2.set(xlabel="spontaneous photons in 10 ms", ylabel="trajectories")
    style.panel(ax2, "b")
    radial = np.concatenate([o["radial"] for o in d["orbits"]]) * tr["recoil_uK"]
    ax3.hist(radial, bins=20, color=PREVIOUS, alpha=0.8)
    ax3.set(xlabel="radial energy gained (µK)", ylabel="trajectories")
    style.panel(ax3, "c")
    fig.legend([Line2D([], [], color=PREVIOUS, lw=1.0), Line2D([], [], color=ME, lw=1.0, ls=style.DASHED),
                Line2D([], [], color=style.LIGHT, lw=0.6)],
               ["mean of the trajectories, with its standard error", "master equation", "single trajectories, innermost orbit"],
               loc="upper center", ncol=3, bbox_to_anchor=(0.5, 1.0), handlelength=2.4, columnspacing=1.4)
    save(fig, images, name, sources)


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
        style.panel(ax, letter, y=1.04)                   # above a tick label at the top of the axis
    cax = fig.add_axes([0.9, 0.17, 0.018, 0.73], label="<colorbar>")
    fig.colorbar(mesh, cax=cax).set_label("⟨n⟩")
    save(fig, images, name, sources)


# the optimum --------------------------------------------------------------------------------------------------------------------------------
def optimum_figure(opt, images, sources, previous=None, closed_form=False, name="fig4_optimum",
                   delta_label="two-photon detuning δ/2π (kHz)", previous_here=None):
    """(a) <n>(t) at the optimum, at the best settings with delta = 0 and, if given, at the previous chapter's optimum in its own model
    (previous is (label, optimum dict)) and in the model of this chapter (previous_here is (label, dict of times_us and n_t)); with
    closed_form, the closed-form rate equation at the delta = 0 settings. (b, c) the tolerances"""
    OPT = style.OKABE_ITO["blue"]                          # this chapter's optimum, as in the headline figure; earlier optima in gray
    fig, axs = style.figure("two", 6.2, ncols=3)
    fig.subplots_adjust(left=0.08, right=0.99, bottom=0.2, top=0.8, wspace=0.42)
    t = np.array(opt["times_us"]) * 1e-3
    thin = 0.8
    handles, labels = [Line2D([], [], color=OPT, lw=1.2)], ["optimum"]
    ax = axs[0]
    ax.plot(t, opt["n_t"], color=OPT, lw=1.2)
    if "n_t_delta_zero" in opt:
        ax.plot(t, opt["n_t_delta_zero"], color=OPT, lw=thin, ls=style.DASHED)
        handles.append(Line2D([], [], color=OPT, lw=thin, ls=style.DASHED))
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
    ax.axhline(opt["n_ss"], color=OPT, lw=thin, ls=DOTTED)
    handles.append(Line2D([], [], color=OPT, lw=thin, ls=DOTTED))
    labels.append("stationary")
    # the axis spans the curves, with the stationary level near the bottom
    shown = [v for line in ax.get_lines() for v in np.asarray(line.get_ydata(), float).ravel() if np.isfinite(v) and v > 0]
    lo, hi = min(shown + [opt["n_ss"]]), max(shown)
    ax.set(yscale="log", xlim=(0, 10), ylim=(0.5 * lo, 2.0 * hi), xlabel="time (ms)", ylabel="⟨n⟩")
    for ax, key, xlabel in ((axs[1], "scan_power", "change of both powers (%)"), (axs[2], "scan_delta", delta_label)):
        x = [q["value"] for q in opt[key]]
        y = [q["n_10ms"] for q in opt[key]] + [q["n_ss"] for q in opt[key]]
        ax.plot(x, [q["n_10ms"] for q in opt[key]], color=OPT, lw=1.2)
        ax.plot(x, [q["n_ss"] for q in opt[key]], color=OPT, lw=thin, ls=DOTTED)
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
    from matplotlib.patches import FancyArrowPatch, Rectangle, FancyBboxPatch, Circle
    from . import trap
    ld = trap.loading()
    style.setup()
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, 11.5 * style.CM))
    ax = fig.add_axes([0.07, 0.09, 0.3, 0.85])
    mm = 1e-3                                                             # um to mm
    z = np.linspace(0.0, 10.0, 400)
    w = config.MODE_RADIUS_UM * mm * np.sqrt(1 + (z / ld["zR_mm"]) ** 2)
    h, R = config.LOADING_HEIGHT_MM, config.MOLASSES_RADIUS_MM
    ax.add_patch(Circle((0.0, h), R, color=style.COLOR["reduced recoil"], alpha=0.3, lw=0))
    ax.fill_betweenx(z, -w, w, color=style.COLOR["closed form"], alpha=0.5, lw=0)
    ax.plot(w, z, color=style.COLOR["closed form"], lw=0.6)
    ax.plot(-w, z, color=style.COLOR["closed form"], lw=0.6)
    a_c, outer = 0.5 * config.FIBER_CORE_DIAMETER_UM * mm, 0.5 * config.FIBER_CLADDING_DIAMETER_UM * mm     # the measured fiber
    for x0 in (-outer, a_c):
        ax.add_patch(Rectangle((x0, -1.0), outer - a_c, 1.0, color=style.LIGHT, lw=0))
    ax.add_patch(FancyArrowPatch((0.45, h - 1.0), (0.45, 1.0), arrowstyle="-|>", mutation_scale=8, color=style.INK, lw=0.8))
    ax.text(0.25, h + R + 0.2, "molasses, %g µK,\nradius %g mm" % (config.MOLASSES_TEMPERATURE_UK, R), fontsize=style.TEXT_MIN_PT,
            va="bottom")
    ax.text(0.6, 3.0, "moving\nlattice", fontsize=style.TEXT_MIN_PT, va="center")
    ax.text(0.35, -0.5, "fiber", fontsize=style.TEXT_MIN_PT, va="center")
    ax.set(xlim=(-2.0, 2.0), ylim=(-1.0, 10.0), xlabel="distance from the axis (mm)", ylabel="height above the fiber tip (mm)")
    ax.set_aspect("equal")
    style.panel(ax, "a", y=1.03)
    ax2 = fig.add_axes([0.42, 0.3, 0.57, 0.5])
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
    # (c) the cross section of the fiber, to scale, with the profile of the optical model
    ax3 = fig.add_axes([0.45, 0.02, 0.22, 0.25])
    ax3.set_gid("decoration")
    ax3.axis("off")
    ax3.set_aspect("equal")
    for d, color in ((config.FIBER_CLADDING_DIAMETER_UM, style.LIGHT), (config.FIBER_KAGOME_DIAMETER_UM, style.MUTED),
                     (config.FIBER_CORE_DIAMETER_UM, "white")):
        ax3.add_patch(Circle((0, 0), d / 2, color=color, alpha=0.6 if color == style.MUTED else 1.0, lw=0))
    ax3.add_patch(Circle((0, 0), config.MODE_RADIUS_UM, fill=False, ec=style.COLOR["closed form"], lw=1.0, ls=style.DASHED))
    r = 0.5 * config.FIBER_CLADDING_DIAMETER_UM
    ax3.set(xlim=(-r * 1.05, r * 1.05), ylim=(-r * 1.05, r * 1.05))
    style.panel(ax3, "c", x=0.0, y=1.0)
    fig.text(0.69, 0.145, "cladding %g µm\nkagome region %g µm\nhollow core %g µm (inscribed circle)\nmodel mode 1/e² diameter %g µm (dashed)"
             % (config.FIBER_CLADDING_DIAMETER_UM, config.FIBER_KAGOME_DIAMETER_UM, config.FIBER_CORE_DIAMETER_UM, 2 * config.MODE_RADIUS_UM),
             fontsize=style.TEXT_MIN_PT, va="center", linespacing=1.5)
    save(fig, os.path.join(root, "images"), "setup", [])


# the figure of the README of the repository ---------------------------------------------------------------------------------------------
def latest_chapter(root, on_axis=False):
    """the folder of the highest chapter with a stored optimum; with on_axis, of an atom on the fiber axis rather than a cloud"""
    def axis(d):
        with open(os.path.join(root, d, "run.py")) as f:
            return "cloud." not in f.read()
    return max(d for d in os.listdir(root) if d[:2].isdigit() and os.path.exists(os.path.join(root, d, "results", "optimum.json"))
               and (not on_axis or axis(d)))


def concept_figure(root):
    """the opening figure of the README of the repository: (a) the geometry, not to scale; (b) the Fano profile of the dark state and (c)
    <n> against time, at the default optimum of the latest chapter"""
    import importlib.util
    from matplotlib.patches import FancyArrowPatch, Rectangle, Ellipse
    from . import optimize as O, spectrum as SP
    chapter = latest_chapter(root, on_axis=True)
    spec = importlib.util.spec_from_file_location("chapter_run", os.path.join(root, chapter, "run.py"))
    run = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(run)
    o = O.load(os.path.join(root, chapter, "results"), "optimum.json")
    f = SP.of(run.PROBLEM, run.PROBLEM.settings(np.array(o["refinement"]["x"])))
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, 6.2 * style.CM))
    style.setup()
    ax = fig.add_axes([0.01, 0.12, 0.36, 0.74])
    ax.set(xlim=(0, 10), ylim=(-3.2, 3.2))
    ax.axis("off")
    ax.set_gid("decoration")                                                 # a drawing, without data axes
    for y0 in (1.3, -2.1):                                                   # the fiber wall around the hollow core
        ax.add_patch(Rectangle((0.3, y0), 9.4, 0.8, color=style.LIGHT, lw=0))
    for z in np.arange(0.6, 9.5, 0.55):                                      # the sites of the lattice, not to scale
        ax.add_patch(Ellipse((z, 0.0), 0.32, 1.6, color=style.COLOR["closed form"], alpha=0.35, lw=0))
    ax.plot([4.45], [0.0], marker="o", ms=5, color=style.INK, zorder=5)
    ax.add_patch(FancyArrowPatch((0.6, 0.65), (9.4, 0.65), arrowstyle="-|>", mutation_scale=8, color=style.COLOR["carrier"], lw=1.2))
    ax.add_patch(FancyArrowPatch((9.4, -0.65), (0.6, -0.65), arrowstyle="-|>", mutation_scale=8, color=style.COLOR["+1 sideband"], lw=1.2,
                                 linestyle=style.DASHED))
    ax.add_patch(FancyArrowPatch((6.8, 2.6), (9.4, 2.6), arrowstyle="-|>", mutation_scale=8, color=style.INK, lw=1.0))
    ax.text(6.6, 2.6, "B", fontsize=style.TEXT_MIN_PT + 1, ha="right", va="center")
    ax.text(0.4, 2.6, "hollow-core fiber", fontsize=style.TEXT_MIN_PT, va="center")
    ax.text(5.0, 0.95, "control, +z, σ⁻", fontsize=style.TEXT_MIN_PT, color=style.COLOR["carrier"], ha="center", va="bottom")
    ax.text(5.0, -0.95, "probe, −z, σ⁺", fontsize=style.TEXT_MIN_PT, color=style.COLOR["+1 sideband"], ha="center", va="top")
    ax.text(5.0, -2.75, "1064 nm lattice; ⁸⁷Rb atom in one site", fontsize=style.TEXT_MIN_PT, ha="center", va="center")
    style.panel(ax, "a", x=0.02, y=0.98)
    ax2 = fig.add_axes([0.45, 0.2, 0.24, 0.62])
    w = 2.3 * f.sideband
    nu = np.linspace(-w, w, 2001)
    kHz = SP.TWO_PI * 1e-3
    ax2.plot(nu / kHz, f.spectrum(nu) / f.S0, color=ME, lw=1.0)
    for x, label in ((0.0, "carrier"), (f.sideband, "red"), (-f.sideband, "blue")):
        ax2.axvline(x / kHz, color=style.LIGHT, lw=0.6, zorder=0)
        ax2.text(x / kHz, 1.02, label, transform=matplotlib.transforms.blended_transform_factory(ax2.transData, ax2.transAxes),
                 fontsize=style.TEXT_MIN_PT, ha="center", va="bottom")
    ax2.set(xlabel="probe offset ν/2π (kHz)", ylabel="S(ν)/S₀", xlim=(-w / kHz, w / kHz), ylim=(0, 1.1))
    style.panel(ax2, "b", y=1.1)
    ax3 = fig.add_axes([0.79, 0.2, 0.18, 0.62])
    t = np.array(o["times_us"]) * 1e-3
    keep = t >= 1e-2
    ax3.plot(t[keep], np.array(o["n_t"])[keep], color=ME, lw=1.2)
    ax3.axhline(o["n_ss"], color=PREVIOUS, lw=0.8, ls=style.DASHED)
    ax3.text(0.012, o["n_ss"] * 1.4, "stationary", fontsize=style.TEXT_MIN_PT, color=PREVIOUS, va="bottom")
    ax3.set(xscale="log", yscale="log", xlabel="time (ms)", ylabel="⟨n⟩", xlim=(1e-2, 10.0), ylim=(0.4 * o["n_ss"], 2.5 * o["n_t"][0]),
            xticks=[1e-2, 1e-1, 1.0, 10.0], xticklabels=["10⁻²", "10⁻¹", "10⁰", "10¹"])
    style.panel(ax3, "c", y=1.1)
    save(fig, os.path.join(root, "images"), "concept", [os.path.join(root, chapter, "results", "optimum.json")])


def headline_figure(root):
    """what each refinement of the model costs and what optimizing the settings again recovers: <n> after 10 ms from the default start at
    the optimum of each chapter (filled), and at the optimum of the previous chapter evaluated in the model of the chapter (open), with the
    factor gained by optimizing again; drawn from the optimum of every chapter into images/ of the repository"""
    import textwrap
    from matplotlib.patches import FancyArrowPatch
    from . import optimize as O
    rows = []
    for chapter in sorted(d for d in os.listdir(root) if d[:2].isdigit() and os.path.isdir(os.path.join(root, d))):
        path = os.path.join(root, chapter, "results", "optimum.json")
        if os.path.exists(path):
            o = O.load(os.path.dirname(path), "optimum.json")
            r = o["refinement"]
            first = r.get("first_start", r["path"][0]) if "path" in r else None
            with open(os.path.join(root, chapter, "README.md"), encoding="utf-8") as f:
                title = f.readline().lstrip("# ").strip().split(". ", 1)[1]
            with open(os.path.join(root, chapter, "run.py")) as f:
                cloud = "cloud." in f.read()
            rows.append((int(chapter[:2]), o["n_10ms"], np.exp(first[1]) if first else np.nan, path, title, cloud))
    x, n, before = (np.array([r[i] for r in rows], float) for i in range(3))
    blue, light_blue = style.OKABE_ITO["blue"], "#9CC5E3"
    fig, ax = style.figure("two", 8.6)
    fig.subplots_adjust(left=0.08, right=0.99, bottom=0.3, top=0.86)
    ax.yaxis.grid(True, which="major", color=style.LIGHT, lw=0.4)
    ax.set_axisbelow(True)
    if any(r[5] for r in rows):                                   # the chapters of a cloud, which a reader must not compare with the axis
        x0 = min(r[0] for r in rows if r[5]) - 0.5
        ax.axvspan(x0, x[-1] + 0.5, color=style.LIGHT, alpha=0.18, lw=0, zorder=0)
        ax.text(x0 + 0.1, 0.03, "Part III: a cloud,\nnot one atom on the axis", fontsize=style.TEXT_MIN_PT, color=PREVIOUS, va="bottom",
                transform=matplotlib.transforms.blended_transform_factory(ax.transData, ax.transAxes))
    ax.plot(x, n, color=light_blue, lw=1.0, zorder=2)
    for xi, a, b in zip(x, n, before):
        if np.isfinite(b) and b > 1.02 * a:
            ax.add_patch(FancyArrowPatch((xi, b), (xi, a), arrowstyle="-|>", mutation_scale=6, color=PREVIOUS, lw=0.7, shrinkA=3,
                                         shrinkB=3, zorder=3))
            g = b / a
            ax.text(xi + 0.12, np.sqrt(a * b), "×%s" % ("%.0f" % g if g >= 10 else "%.1f" % g if g >= 1.1 else "%.2f" % g),
                    fontsize=style.TEXT_MIN_PT, color=PREVIOUS, va="center", ha="left")
    ax.plot(x, before, ls="none", marker="s", ms=5.0, mfc="white", mec=PREVIOUS, mew=0.9, zorder=4)
    ax.plot(x, n, ls="none", marker="o", ms=5.5, color=blue, zorder=5)
    ax.set_xticks(x)
    ax.set_xticklabels(["%d\n%s" % (r[0], textwrap.fill(r[4], 13)) for r in rows], fontsize=style.TEXT_MIN_PT)
    ax.set(yscale="log", ylabel="⟨n⟩ after 10 ms", xlabel="chapter", xlim=(x[0] - 0.5, x[-1] + 0.5))
    fig.legend([Line2D([], [], ls="none", marker="o", ms=5.5, color=blue),
                Line2D([], [], ls="none", marker="s", ms=5.0, mfc="white", mec=PREVIOUS, mew=0.9),
                Line2D([], [], color=PREVIOUS, lw=0.7, marker=">", ms=3)],
               ["optimum of the chapter", "optimum of the previous chapter, evaluated in this model",
                "gain from optimizing the settings again"], loc="upper center", ncol=3, bbox_to_anchor=(0.5, 1.0), handlelength=1.6,
               columnspacing=1.4)
    save(fig, os.path.join(root, "images"), "headline", [r[3] for r in rows])


def apparatus_figure(root):
    """the fiber and the vacuum chamber in the laboratory, from the photographs in images/apparatus: (a) the cross section of the fiber,
    (b, c) its end face under the microscope, (d) the chamber through a viewport"""
    import matplotlib.image as mpimg
    names = ["fiber_cross_section.jpg", "fiber_facet_wide.jpg", "fiber_facet_core.jpg", "mot_chamber_viewport.jpg"]
    paths = [os.path.join(root, "images", "apparatus", n) for n in names]
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, 14.6 * style.CM))
    style.setup()
    rects = [[0.04, 0.52, 0.29, 0.44], [0.365, 0.52, 0.29, 0.44], [0.69, 0.52, 0.29, 0.44], [0.19, 0.02, 0.62, 0.46]]
    for k, (path, rect) in enumerate(zip(paths, rects)):
        ax = fig.add_axes(rect)
        img = mpimg.imread(path)
        ax.imshow(img, cmap="gray" if img.ndim == 2 else None)
        ax.axis("off")
        ax.set_gid("decoration")
        style.panel(ax, "abcd"[k], x=0.0, y=1.0)
    save(fig, os.path.join(root, "images"), "apparatus", paths)


# the figures of a chapter on the D1 manifold ----------------------------------------------------------------------------------------------
def manifold_figures(problem, results, images, previous=None, scheme=True):
    """the five figures of every chapter after chapter 1 (core.manifold): the scheme of the optimum, the map, the optimum against the
    previous chapter (previous is (label, path of its optimum.json)), the dynamics from the three starts, and the Fano profile. A chapter whose first figure is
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
    from . import spectrum as SP
    s = problem.settings(np.array(opt["refinement"]["x"]))
    second = SP.d1(problem, s, block=1) if len(getattr(problem.model, "coherent", [])) > 1 else None
    fano_figure(SP.of(problem, s), images, [path("optimum.json")], "fig5_fano", second=second)
