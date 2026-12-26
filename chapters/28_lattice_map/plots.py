"""The figures of chapter 28 and the generated parts of its pages, all from the files in results/ that run.py writes:

    python plots.py

Fig. 28.1 (images/fig1_optimized.png): every scheme with its light optimized in each lattice, against the depth and against the wavelength.
Fig. 28.2 (images/fig2_held.png): every scheme against the depth of the lattice, with its light held, and the depths that it tolerates.
Fig. 28.3 (images/fig3_map.png): both pairs of the D2 line in the light of an EOM over the wavelength and the power of the lattice.
Fig. 28.4 (images/fig4_shifts.png): the tensor light shift, which mixes the excited sublevels of the D2 line, and what it costs the clock pair.
Fig. 28.5 (images/fig5_photons.png): the photons that the atoms scatter from the lattice, and the clouds with these photons many times more often.
Fig. 28.6 (images/fig6_longer.png): clouds followed for 50 ms.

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
from core import constants as C, curves, figures, motion as MO, optimize as O, pages, polarizability as PZ, structure, style, trap          # noqa: E402
from core.lattice_photons import spin_shares                       # noqa: E402
from core.lattice_maps import COLUMNS, DESIGN, FACTOR, SCHEMES, TAGS, against_depth, against_wavelength, alike, bar, best, columns, draw_map, key, scheme_key, series, tolerance_bars, values          # noqa: E402
import run                                                         # noqa: E402

CHAPTER = 28
IMAGES = os.path.join(HERE, "images")
RESULTS = run.RESULTS
NAMES = {"D2 tone": "D2 line, clock pair, second EOM tone", "D1": "D1 line, clock pair, no pump", "D2 stretched": "D2 line, stretched pair", "D1 stretched": "D1 line, stretched pair"}
LOOK = {"D2 tone": dict(color=style.COLOR["D2 line"], marker="s", mfc="white", ls=style.DASHED), "D1": dict(color=style.INK, marker="D", mfc="white", ls=style.DASHED),
        "D2 stretched": dict(color=style.COLOR["D2 line"], marker="s"), "D1 stretched": dict(color=style.OKABE_ITO["vermilion"], marker="o")}
TAG = {"D2 tone": "d2_tone", "D1": "d1", "D1 stretched": "d1_stretched", "D2 stretched": "d2_stretched"}
STARTS = {"200/30": "", "400/60": "_400_60", "100/15": "_100_15"}
two = pages.plain


def load():
    """the results that exist, by the stage and the start"""
    return {(stage, start): O.load(RESULTS, stage + tag + ".json") for stage in ("photons", "numerics", "anchors", "lattices", "scalar", "spread", "longer", "carried", "optima", "equal", "held", "pulses", "causes") for start, tag in STARTS.items() if os.path.exists(os.path.join(RESULTS, stage + tag + ".json"))}


# every scheme against the depth of the lattice ------------------------------------------------------------------------------------------------------------
def optimized_figure(d):
    """the light optimized in each lattice: (a) to (c) <n> against the depth at 1064 nm, and (d) to (f) against the wavelength at the depth of the study, with the tones of the study held in the thin lines"""
    shown = {c: v for c, v in columns(RESULTS, False).items() if v}
    fig, axs = style.figure("two", 11.6, nrows=2, ncols=len(shown), sharey=True)
    fig.subplots_adjust(left=0.075, right=0.985, bottom=0.095, top=0.90, wspace=0.10, hspace=0.33)
    U = 1e-3 * trap.depth_uK(run.STUDY_W)
    for k, (c, names) in enumerate(shown.items()):
        ax, bx, held = axs[0, k], axs[1, k], False
        for a in (ax, bx):
            a.set_yscale("log")
        ax.set_xscale("log")
        for name in names:
            look, rows = SCHEMES[name][2], series(RESULTS, name, False)
            q = against_depth(rows)
            if q.size:
                curves.draw(ax, U * q[0], q[1], q[2], "minimum", ms=3.6, lw=1.2, **look)
            curves.draw(bx, *against_wavelength(rows), ms=3.6, lw=1.2, **look)
            q = against_wavelength(series(RESULTS, name, True))
            if q.size:
                curves.draw(bx, *q, ms=2.0, lw=0.7, alpha=0.55, **look)
                held = True
        ax.axvline(U, color=style.LIGHT, lw=0.8, zorder=0)
        ax.set(xlim=(0.12, 2.4), xlabel="depth at 1064 nm (mK)")
        ax.set_xticks([0.2, 0.5, 1, 2], ["0.2", "0.5", "1", "2"])
        ax.xaxis.set_minor_formatter(style.plt.NullFormatter())
        bx.set(xlim=(802, 1072), xlabel="wavelength at %.2f mK (nm)" % U)
        bx.set_xticks([850, 900, 950, 1000, 1050])
        ax.set_title(COLUMNS[c], fontsize=style.LABEL_PT, pad=5)
        style.panel(ax, "abc"[k], x=0.0, y=1.03)
        style.panel(bx, "def"[k], x=0.0, y=1.03)
        ax.text(0.95, 0.94, "light optimized\nat each depth", transform=ax.transAxes, ha="right", va="top", fontsize=style.TEXT_MIN_PT, color=style.MUTED)
        eit = bx is not axs[1, -1]                                 # below the curves of EIT cooling, and above those of the pulses
        bx.text(0.95, 0.05 if eit else 0.94, "light optimized at each wavelength" + "\nthin: tones of 1064 nm" * held, transform=bx.transAxes, ha="right", va="bottom" if eit else "top", fontsize=style.TEXT_MIN_PT, color=style.MUTED)
    axs[0, 0].set_ylim(1e-4, 2.0)
    axs[0, 0].set_yticks([1e-3, 1e-2, 0.1, 1], ["0.001", "0.01", "0.1", "1"])
    for a in axs[:, 0]:
        a.set_ylabel("⟨n⟩ from 7 to 10 ms")
    scheme_key(fig)
    figures.save(fig, IMAGES, "fig1_optimized", [os.path.join(RESULTS, n + ".json") for n in ("equal", "held", "pulses")])


def held_figure(d):
    """(a) to (c) <n> against the depth at 1064 nm, while every tone keeps its frequency and its power, beside the light optimized at each depth (thin), and (d) the depths that each scheme tolerates"""
    shown = {c: v for c, v in columns(RESULTS, True).items() if v}
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, 12.0 * style.CM))
    style.setup()
    first = None
    for k, (c, names) in enumerate(shown.items()):
        ax = fig.add_axes([0.075 + 0.313 * k, 0.555, 0.283, 0.318], sharey=first)
        first = first or ax
        ax.set(xscale="log", yscale="log")
        for name in names:
            look, best = SCHEMES[name][2], against_depth(series(RESULTS, name, False))
            if best.size:
                curves.draw(ax, *best, "minimum", lw=0.7, alpha=0.6, **dict(look, marker=None))
            curves.draw(ax, *against_depth(series(RESULTS, name, True)), "minimum", ms=3.8, lw=1.2, **look)
        ax.axvline(1.0, color=style.LIGHT, lw=0.8, zorder=0)
        ax.set(xlim=(0.57, 1.58), xlabel="depth over that of the study")
        ax.set_xticks([0.6, 0.8, 1.0, 1.25, 1.5], ["0.6", "0.8", "1", "1.25", "1.5"])
        ax.xaxis.set_minor_locator(style.plt.NullLocator())
        ax.set_title(COLUMNS[c], fontsize=style.LABEL_PT, pad=5)
        style.panel(ax, "abc"[k], x=0.0, y=1.03)
        ax.text(0.96, 0.95, "light held at its\noptimum for %.2f mK" % (1e-3 * trap.depth_uK(run.STUDY_W)), transform=ax.transAxes, ha="right", va="top", fontsize=style.TEXT_MIN_PT, color=style.MUTED)
        if k:
            ax.tick_params(labelleft=False)
    first.set_ylabel("⟨n⟩ from 7 to 10 ms")
    first.set(ylim=(3e-4, 2.0))
    first.set_yticks([1e-3, 1e-2, 0.1, 1], ["0.001", "0.01", "0.1", "1"])
    bx = fig.add_axes([0.30, 0.095, 0.60, 0.345])
    names = [n for v in shown.values() for n in v]
    tolerance_bars(bx, RESULTS, names)
    bx.set_xlabel("depth over that of the study, with ⟨n⟩ below %.1f times its value there" % FACTOR)
    style.panel(bx, "d", x=-0.40, y=1.02)
    scheme_key(fig, DESIGN in names, "light optimized at each depth", ncol=4)
    figures.save(fig, IMAGES, "fig2_held", [os.path.join(RESULTS, n + ".json") for n in ("held", "equal", "pulses")])


def map_figure(d):
    """both pairs of the D2 line in the light of an EOM over the wavelength and the power: <n>, and the share of the thermal atoms of the core that end trapped in the axial ground level"""
    fig, axs = style.figure("two", 12.6, nrows=2, ncols=2, sharex=True)
    fig.subplots_adjust(left=0.07, right=0.965, bottom=0.085, top=0.90, wspace=0.30, hspace=0.20)
    for row, (name, title) in zip(axs, (("D2 clock, EOM", "clock pair"), ("D2 stretched, EOM", "stretched pair"))):
        rows = alike(RESULTS, name)
        for ax, what in zip(row, ("n", "share")):
            bar(fig, draw_map(ax, rows, what), what, ax=ax, pad=0.03)
            ax.set_ylabel("power of each beam (W)")
            ax.set_title(title, fontsize=style.LABEL_PT, pad=4)
    for ax in axs[1]:
        ax.set_xlabel("wavelength of the lattice (nm)")
    for ax, letter in zip(axs.ravel(), "abcd"):
        style.panel(ax, letter, x=-0.10, y=1.02)
    key(fig, loc="upper center", ncol=3)
    figures.save(fig, IMAGES, "fig3_map", [os.path.join(RESULTS, "equal.json")])


def photons_figure(d):
    fig, (ax, bx) = style.figure("two", 6.4, ncols=2)
    fig.subplots_adjust(left=0.08, right=0.985, bottom=0.17, top=0.79, wspace=0.26)
    nm, U0, red = np.linspace(805, 1064, 131), trap.depth_MHz(run.STUDY_W), style.COLOR["lattice light"]
    ratio = np.array([PZ.at(float(v)).S / PZ.at(run.STUDY_NM).S for v in nm])
    same = np.array([PZ.scattering(float(v), U0) for v in nm])
    ax.plot(nm, same[:, 0] * ratio, color=red, lw=1.6, label="0.5 W per beam")
    ax.plot(nm, same[:, 0], color=red, lw=1.6, ls=style.DASHED, label="depth of the study")
    ax.plot(nm, same[:, 1] * ratio, color=style.INK, lw=1.2, ls=style.DOTTED, label="0.5 W, through the spin")
    ax.axhline(100, color=style.MUTED, lw=style.FRAME_PT, zorder=0)
    ax.text(1058, 115, "one photon in 10 ms", ha="right", va="bottom", fontsize=style.TEXT_MIN_PT, color=style.MUTED)
    ax.set(yscale="log", xlim=(805, 1064), ylim=(0.01, 2000), xlabel="wavelength of the lattice (nm)", ylabel="photons per second")
    ax.set_yticks([0.01, 0.1, 1, 10, 100, 1000], ["0.01", "0.1", "1", "10", "100", "1000"])
    for name, rows in d["photons", "200/30"]["clouds"].items():
        q = sorted((r for r in rows if r["wavelength_nm"] == 852.0), key=lambda r: r["photons"])
        x = [0.2] + [r["photons"] for r in q[1:]]
        bx.errorbar(x, [best(r)["n_window"] for r in q], yerr=[best(r)["sem_window"] for r in q], lw=1.2, ms=4.2, elinewidth=0.8, label=NAMES[name], **LOOK[name])
    bx.set(xscale="log", yscale="log", xlim=(0.12, 1900), ylim=(0.004, 0.4), xlabel="rate of the photons / its value at 852 nm, 0.5 W", ylabel="⟨n⟩ from 7 to 10 ms")
    bx.set_xticks([0.2, 1, 10, 100, 1000], ["0", "1", "10", "100", "1000"])
    bx.set_yticks([0.01, 0.1], ["0.01", "0.1"])
    bx.xaxis.set_minor_formatter(style.plt.NullFormatter())
    fig.legend(*ax.get_legend_handles_labels(), loc="upper left", bbox_to_anchor=(0.06, 1.0), ncol=1, frameon=False, fontsize=style.TEXT_MIN_PT, handlelength=2.6)
    fig.legend(*bx.get_legend_handles_labels(), loc="upper right", bbox_to_anchor=(0.995, 1.0), ncol=1, frameon=False, fontsize=style.TEXT_MIN_PT, handlelength=2.6)
    for a, letter in ((ax, "a"), (bx, "b")):
        style.panel(a, letter, x=-0.09, y=1.03)
    figures.save(fig, IMAGES, "fig5_photons", [os.path.join(RESULTS, "photons.json")])


def admixture(depths_mK, B_G=3.23, state=(2, 0), other=(2, -2)):
    """the share of the excited sublevel other in the eigenstate that comes from state, at each of the rising depths of a lattice at 1064 nm: the tensor light shift mixes sublevels whose m differ by two. The eigenstate is
    followed from the first depth, near zero, through the crossings with others"""
    out, last = [], None
    for u in depths_mK:
        v = structure.COUPLED_D2.T @ structure.eigenstates_d2(B_G, u * C.KHZ_PER_UK, "full")[1]
        k = structure.STATES_D2.index(state) if last is None else int(np.argmax(np.abs(last @ v)))
        last = v[:, k]
        out.append(float(last[structure.STATES_D2.index(other)] ** 2))
    return out


def shifts_figure(d):
    """(a) the part of |2',-2> in the excited state of the clock pair of the D2 line against the depth at 1064 nm, in two fields, and (b) the estimate for the clock pairs of both lines with their light optimized at each depth, for
    the D2 line with and without the tensor part of the light shift"""
    q, rows = d["scalar", "200/30"], d["optima", "200/30"]["rows"]
    fig, (ax, bx) = style.figure("two", 6.8, ncols=2)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.165, top=0.83, wspace=0.27)
    U = np.linspace(0.0, 2.3, 231)
    for B, ls in ((3.23, "-"), (23.0, style.DASHED)):
        ax.plot(U, 100 * np.array(admixture(U, B)), color=style.OKABE_ITO["blue"], lw=1.4, ls=ls, label="%.3g G" % B)
    ax.axvline(1e-3 * trap.depth_uK(run.STUDY_W), color=style.LIGHT, lw=0.8, zorder=0)
    ax.set(xlim=(0, 2.3), ylim=(0, None), xlabel="depth at 1064 nm (mK)", ylabel="part of |2′,−2⟩ (%)")
    ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=2, frameon=False, fontsize=style.TEXT_MIN_PT, columnspacing=1.2, handlelength=2.2)
    curve = lambda name: np.array(sorted((r["depth_uK"] * 1e-3, r["n"]) for r in rows.values() if r["name"] == name and r["wavelength_nm"] == run.STUDY_NM and r["power_W"] >= run.SCALAR_W[0])).T
    bx.set(xscale="log", yscale="log")
    for (x, n), look, label in ((curve("D2 clock, EOM"), dict(color=style.OKABE_ITO["blue"], marker="s"), "D2 line"),
                                (np.array(sorted((r["depth_uK"] * 1e-3, r["n"]) for r in q["rows"])).T, dict(color=style.OKABE_ITO["blue"], marker="s", mfc="white", ls=style.DASHED), "D2 line, no tensor shift"),
                                (curve("D1 clock, EOM"), dict(color=style.INK, marker="D"), "D1 line")):
        curves.draw(bx, x, n, 0.03 * n, "minimum", ms=4.0, lw=1.3, label=label, **look)
    bx.axvline(1e-3 * trap.depth_uK(run.STUDY_W), color=style.LIGHT, lw=0.8, zorder=0)
    bx.set(xlim=(0.24, 2.4), ylim=(0.005, 0.05), xlabel="depth at 1064 nm (mK), light optimized at each", ylabel="⟨n⟩ in the estimate")
    bx.set_xticks([0.3, 0.5, 1, 2], ["0.3", "0.5", "1", "2"])
    bx.set_yticks([0.005, 0.01, 0.02, 0.05], ["0.005", "0.01", "0.02", "0.05"])
    for a in (bx.xaxis, bx.yaxis):
        a.set_minor_formatter(style.plt.NullFormatter())
    bx.legend(loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=3, frameon=False, fontsize=style.TEXT_MIN_PT, columnspacing=1.2, handlelength=2.2)
    for a, letter in ((ax, "a"), (bx, "b")):
        style.panel(a, letter, x=-0.16, y=1.03)
    figures.save(fig, IMAGES, "fig4_shifts", [os.path.join(RESULTS, n) for n in ("scalar.json", "optima.json")])


def longer_figure(d, start="200/30"):
    names = [n for n in run.CLOUDS if d["longer", start]["clouds"].get(n)]
    fig, axs = style.figure("two", 6.4, ncols=len(names), sharey=True, squeeze=False)
    fig.subplots_adjust(left=0.07, right=0.99, bottom=0.17, top=0.80, wspace=0.07)
    colors, shade = style.plt.get_cmap("plasma"), lambda uK: 0.9 * np.clip(np.log(uK / run.DEPTHS_UK[0]) / np.log(run.DEPTHS_UK[1] / run.DEPTHS_UK[0]), 0, 1)
    for ax, name, letter in zip(axs[0], names, "abcd"):
        for q in sorted(d["longer", start]["clouds"][name], key=lambda q: q["depth_uK"]):
            s = q["clouds"][0]
            c = colors(shade(q["depth_uK"]))
            here = (q["wavelength_nm"], q["power_W"]) == (run.STUDY_NM, run.STUDY_W)
            keep = np.array(s["times_us"]) >= 1e3
            t, n, e = (np.array(s[k])[keep] for k in ("times_us", "n_t", "sem_t"))
            ax.plot(*curves.fit(1e-3 * t, n, e, "falling", True, True)[:2], color=style.INK if here else c, lw=2.0 if here else 1.0)
        ax.set(xscale="log", yscale="log", xlim=(1, 50), ylim=(0.004, 2), xlabel="time (ms)")
        ax.set_xticks([1, 3, 10, 30], ["1", "3", "10", "30"])
        ax.set_title(NAMES[name].split(", ")[0] + ", " + NAMES[name].split(", ")[1], fontsize=style.LABEL_PT, pad=4)
        ax.xaxis.set_minor_formatter(style.plt.NullFormatter())
        style.panel(ax, letter, x=0.0 if letter != "a" else -0.10, y=1.02)
    axs[0, 0].set_ylabel("⟨n⟩")
    axs[0, 0].set_yticks([0.01, 0.1, 1], ["0.01", "0.1", "1"])
    fig.legend(handles=[Line2D([], [], color=style.INK, lw=2.0, label="lattice of the study")] + [Line2D([], [], color=colors(shade(1e3 * mK)), lw=1.2, label="%g mK" % mK) for mK in (0.12, 0.5, 2.0)],
               loc="upper center", ncol=4, frameon=False, fontsize=style.TICK_PT)
    figures.save(fig, IMAGES, "fig6_longer", [os.path.join(RESULTS, "longer.json")])


FIGURES = {"fig1_optimized": (optimized_figure, ("equal", "held", "pulses")), "fig2_held": (held_figure, ("held", "equal", "pulses")), "fig3_map": (map_figure, ("equal",)), "fig4_shifts": (shifts_figure, ("scalar", "optima")),
           "fig5_photons": (photons_figure, ("photons",)), "fig6_longer": (longer_figure, ("longer",))}


# the numbers of the pages ---------------------------------------------------------------------------------------------------------------------
def of(rows, nm, power_W):
    return next(q for q in rows if (q["wavelength_nm"], q["power_W"]) == (nm, power_W))


def late(s):
    """the change of <n> from 10 to 50 ms over its standard error"""
    n, e = dict(zip(s["times_us"], s["n_t"])), dict(zip(s["times_us"], s["sem_t"]))
    return abs(n[5e4] - n[1e4]) / np.hypot(e[1e4], e[5e4])


RADIUS_UM, RADIUS_ERROR_UM = 18.7, 0.8                             # of the guided light in the photographs (docs/APPARATUS.md)


def scheme_values(d):
    """the values of every scheme (core.lattice_maps.values), and cause_CASE_, the estimates that change the axial frequency and the lines alone or together"""
    v = dict(values(RESULTS), radius_error="%g" % RADIUS_ERROR_UM, radius_depth="%.0f" % (200 * RADIUS_ERROR_UM / RADIUS_UM))
    for q in d[("causes", "200/30")]["rows"] if ("causes", "200/30") in d else ():
        v["cause_%s%s_%s" % (q["case"], "" if q["case"] == "none" else "_lo" if q["factor"] < 1 else "_hi", TAGS[q["name"]])] = two(q["n"])
    for name in {q["name"] for q in d["causes", "200/30"]["rows"]}:          # the largest rise (percent) from one of the two changes alone
        mine = {(q["case"], q["factor"]): q["n"] for q in d["causes", "200/30"]["rows"] if q["name"] == name}
        v["cause_most_" + TAGS[name]] = "%.0f" % (100 * (max(n for (case, _), n in mine.items() if case in ("frequency", "lines")) / mine["none", 1.0] - 1))
    v.update(apart_lo="%g" % run.APART[0], apart_hi="%g" % run.APART[1])
    found = d[("optima", "200/30")]["rows"].values() if ("optima", "200/30") in d else []
    v.update({"field_%g_d2c" % q["power_W"]: "%.2g" % abs(q["y"][5]) for q in found if (q["name"], q["wavelength_nm"]) == ("D2 clock, EOM", run.STUDY_NM)})          # the field of the best light (G)
    estimates = {(q["name"], q["wavelength_nm"], q["power_W"]): q["n"] for q in found}
    if estimates and ("equal", "200/30") in d:                     # the clouds over the estimate that led to their settings, and the estimate with the tones as numbers over that of the search
        ratios = [r["n_window"] / estimates[r["name"], r["wavelength_nm"], r["power_W"]] for r in d["equal", "200/30"]["rows"]]
        v.update(ratio_lo="%.1f" % min(ratios), ratio_hi="%.1f" % max(ratios), ratio_mid="%.2f" % np.median(ratios))
    off = [abs(q["n"] / estimates[q["name"], run.STUDY_NM, run.STUDY_W] - 1) for q in (d[("causes", "200/30")]["rows"] if ("causes", "200/30") in d else ()) if q["case"] == "none" and (q["name"], run.STUDY_NM, run.STUDY_W) in estimates]
    if off:
        v["frozen_off"] = "%g" % float("%.1g" % max(100 * max(off), 0.1))
    return v


def page_values(d):
    """the values of every scheme, the photons of the lattice at three wavelengths, the clouds with more of them, those with other light shifts, and the change in 50 ms"""
    U0, eta = trap.depth_MHz(run.STUDY_W), MO.LATTICE.eta_t
    recoil_uK = C.H ** 2 / (2 * C.MASS * (1e-9 * run.STUDY_NM) ** 2) / C.KB * 1e6
    v = dict(scheme_values(d), quanta_study=two(0.4 * eta ** 2), radial_uK=two(0.6 * recoil_uK))
    found = [q["n"] for q in O.load(RESULTS, "optima.json")["rows"].values() if (q["name"], q["wavelength_nm"]) == ("D2 stretched, EOM", run.STUDY_NM)]
    v["rise_d2s"] = "%.1f" % (max(found) / min(found))
    for nm in (1064, 852, 830, 810):
        grow = PZ.at(float(nm)).S / PZ.at(run.STUDY_NM).S
        rate, change = PZ.scattering(float(nm), U0)
        v.update({"rate_%d" % nm: two(rate * grow), "rate_depth_%d" % nm: two(rate), "in10_%d" % nm: two(1e-2 * rate * grow), "in50_%d" % nm: two(5e-2 * rate * grow), "spin_%d" % nm: "%.1f" % (100 * change / rate) if change / rate < 0.02 else "%.0f" % (100 * change / rate),
                  "depth_mK_%d" % nm: two(1e-3 * trap.depth_uK(run.STUDY_W) * grow)})
    z, y = spin_shares()                                            # after the cooling, at the power of the study: the heating of a cold atom, and the time until a photon takes it out of |1,-1>
    i = structure.STATES.index((1, -1))
    leaves = 1 - 0.5 * (z[i, i] + y[i, i])
    stay = lambda r: 1 / (PZ.scattering(r["wavelength_nm"], r["depth_uK"] * trap.depth_MHz() / trap.depth_uK())[1] * leaves)          # s, in the lattice of the row r
    for nm in (1064, 852):
        grow = PZ.at(float(nm)).S / PZ.at(run.STUDY_NM).S
        rate, change = (grow * q for q in PZ.scattering(float(nm), U0))
        eta2 = eta ** 2 * (run.STUDY_NM / nm) / np.sqrt(grow)       # the recoil energy over the axial frequency of this lattice
        v.update({"heat_%d" % nm: two(rate * 0.4 * eta2), "stay_%d" % nm: "%.0f" % float("%.1g" % (1 / (change * leaves)))})
    q = d.get(("photons", "200/30"))
    if q:
        for name, rows in q["clouds"].items():
            for nm in (1064.0, 852.0):
                mine = sorted((r for r in rows if r["wavelength_nm"] == nm), key=lambda r: r["photons"])
                v.update({"ph_%g_%g_%s" % (nm, r["photons"], TAG[name]): two(best(r)["n_window"]) for r in mine})
        change = [abs(best(of1)["n_window"] / best(of0)["n_window"] - 1) for rows in q["clouds"].values() for nm in (1064.0, 852.0)
                  for of0, of1 in [[next(r for r in rows if r["wavelength_nm"] == nm and r["photons"] == k) for k in (0.0, 1.0)]]]
        v["ph_most"] = "%.0f" % np.ceil(100 * max(change))
        for k in (100.0, 1000.0):                                   # the rise of <n> at 852 nm with k times the photons
            rise = [best(next(r for r in rows if (r["wavelength_nm"], r["photons"]) == (852.0, k)))["n_window"] / best(next(r for r in rows if (r["wavelength_nm"], r["photons"]) == (852.0, 0.0)))["n_window"]
                    for rows in q["clouds"].values()]
            v.update({"ph_lo_%g" % k: "%.1f" % min(rise), "ph_hi_%g" % k: "%.1f" % max(rise), "ph_rise_%g" % k: "%.0f" % (100 * (max(rise) - 1))})
    q = d.get(("numerics", "200/30"))
    if q:
        for r in q["clouds"]:
            v["%s_%s" % ("fine" if r["fine"] else "coarse", TAG[r["cloud"]])] = two(best(r)["n_window"])
    q = d.get(("carried", "200/30"))
    if q:                                                           # the atoms that arrive in the core, and how many more than in the lattice of the study
        rows = q["lattices"]
        arrive = lambda r: r["captured"] * r["carried"] * r["followed"]
        here = of(rows, run.STUDY_NM, run.STUDY_W)
        v.update({"more_%g" % r["wavelength_nm"]: "%.1f" % (arrive(r) / arrive(here)) for r in rows if r is not here}, arrive_lo="%.0f" % min(r["radial_uK"] for r in rows), arrive_hi="%.0f" % max(r["radial_uK"] for r in rows),
                 arrive_z_lo="%.0f" % min(r["axial_uK"] for r in rows), arrive_z_hi="%.0f" % max(r["axial_uK"] for r in rows), arrive_followed="%.0f" % np.floor(100 * min(r["followed"] for r in rows)))
    q = d.get(("scalar", "200/30"))
    for r in q["rows"] if q else ():                                # the clock pair of the D2 line with the light optimized at 1064 nm, by the power: the estimate without the tensor light shift, and that of the whole model
        v.update({"scalar_%g" % r["power_W"]: two(r["n"]), "tensor_%g" % r["power_W"]: two(r["n_whole"]), "mixed_%g" % r["power_W"]: two(100 * admixture(np.linspace(0.0, 1e-3 * r["depth_uK"], 100))[-1])})
    q = d.get(("spread", "200/30"))
    for r in q["rows"] if q else ():                                # the estimate at 0.5 and at 2 W for clouds that fill the core as those of 200/30 uK do at the other depth (cold_, hot_), and for 200/30 uK there
        tag = TAGS[r["name"]]
        v.update({("cold_" if r["power_W"] < 1 else "hot_") + tag: two(r["n"]), **{"same_%s_%s" % (W, tag): two(n) for W, n in r["at_200_30"].items()}})
    q = d.get(("lattices", "200/30"))
    if q:
        v["cooling_photons"] = "%.0f" % float("%.1g" % np.mean([best(of(rows, run.STUDY_NM, run.STUDY_W))["photons"] for rows in q["clouds"].values()]))
    for start, label in STARTS.items():
        q = d.get(("longer", start))
        if q:
            v["long_sigma" + label] = "%.1f" % max(late(r["clouds"][0]) for rows in q["clouds"].values() for r in rows)
        for name, rows in (q["clouds"] if q else {}).items():
            here = [r for r in rows if (r["wavelength_nm"], r["power_W"]) == (run.STUDY_NM, run.STUDY_W)]
            if here:
                s = here[0]["clouds"][0]
                n = dict(zip(s["times_us"], s["n_t"]))
                v.update({"long_%g_%s" % (1e-3 * t, TAG[name] + label): two(n[t]) for t in (1e4, 2e4, 5e4)})
                v.update({"long_lost_%g_%s" % (1e-3 * t, TAG[name] + label): "%.0f" % (100 * (1 - k)) for t, k in zip(s["times_us"], s.get("kept_t", ())) if t in (1e4, 5e4)})
    return v


def page_content():
    d = load()
    found = page_values(d)
    contents = lambda page: pages.contents_block(os.path.join(HERE, page))
    return pages.restrict(HERE, {"README.md": (dict(nav=pages.nav_block(HERE, "README.md")), found),
                                 "APPENDIX.md": (dict(nav=pages.nav_block(HERE, "APPENDIX.md"), contents=contents("APPENDIX.md")), found),
                                 "VALIDATION.md": (dict(nav=pages.nav_block(HERE, "VALIDATION.md"), contents=contents("VALIDATION.md")), found)})


if __name__ == "__main__":
    d = load()
    for name, (draw, needs) in FIGURES.items():
        if (not sys.argv[1:] or name in sys.argv[1:]) and all((need, "200/30") in d for need in needs):
            draw(d)
    if not sys.argv[1:]:
        pages.sync_all(HERE, page_content())
