"""The figures of chapter 22 and the generated parts of its pages, from the files in results/ that run.py writes and from core.polarizability:

    python plots.py

Fig. 22.1 (images/fig1_polarizabilities.png): the polarizabilities against the wavelength of the lattice, the shifts of the two lines over the depth, and the power for the depth of
the design.
Fig. 22.2 (images/fig2_clouds.png): the four clouds against the wavelength, at the same depth and at the same power.
Fig. 22.3 (images/fig3_searched.png): the clouds at 852 nm with the settings optimized again, at the depth and at the power of the design, and the design for atoms at rest across the core.
Fig. 22.4 (images/fig4_light.png): the photons of the lattice that an atom scatters, and the depth of a lattice of two unequal beams.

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
from scipy.optimize import brentq                                  # noqa: E402
from core import clouds, figures, optimize as O, pages, places, polarizability as PZ, structure, style, trap          # noqa: E402
import run                                                         # noqa: E402

CHAPTER = 22
IMAGES = os.path.join(HERE, "images")
RESULTS = run.RESULTS
NAMES = {"D2 tone": "D2 line, clock pair, second EOM tone", "D1": "D1 line, clock pair, no pump", "D1 stretched": "D1 line, stretched pair", "D2 stretched": "D2 line, stretched pair"}
LOOK = {"D2 tone": dict(color=style.COLOR["D2 line"], marker="s", mfc="white", ls=style.DASHED), "D1": dict(color=style.INK, marker="D", mfc="white", ls=style.DASHED),
        "D1 stretched": dict(color=style.OKABE_ITO["vermilion"], marker="o"), "D2 stretched": dict(color=style.COLOR["D2 line"], marker="s")}
LINES = {"D1": dict(color=style.INK, ls="-"), "D2": dict(color=style.COLOR["D2 line"], ls=style.DASHED)}
AXIS_NM = (805.0, 1080.0)


def load(*names):
    return {n: O.load(RESULTS, n + ".json") for n in names if os.path.exists(os.path.join(RESULTS, n + ".json"))}


def axial_kHz(nm, power_W):
    """omega_z / 2 pi on the axis of a lattice of this wavelength and power"""
    return trap.axial_frequency_kHz() * run.STUDY_NM / nm * np.sqrt(power_W / run.STUDY_W * PZ.at(nm).S / PZ.at(run.STUDY_NM).S)


# the figures ---------------------------------------------------------------------------------------------------------------------------------
def polarizability_figure(d):
    fig, axs = style.figure("two", 6.6, ncols=3)
    fig.subplots_adjust(left=0.075, right=0.985, bottom=0.18, top=0.90, wspace=0.36)
    nm = np.linspace(*AXIS_NM, 400)
    a = [PZ.at(float(x)) for x in nm]
    ax, bx, cx = axs
    ax.plot(nm, [q.S / 1e3 for q in a], color=style.COLOR["lattice light"], label="5S$_{1/2}$")
    ax.plot(nm, [q.P12 / 1e3 for q in a], label="5P$_{1/2}$", **LINES["D1"])
    ax.plot(nm, [q.P32 / 1e3 for q in a], label="5P$_{3/2}$", **LINES["D2"])
    ax.plot(nm, [q.P32_tensor / 1e3 for q in a], color=style.COLOR["D2 line"], ls=style.DOTTED, label="5P$_{3/2}$, tensor")
    ax.axhline(0, color=style.LIGHT, lw=style.FRAME_PT, zorder=0)
    ax.set(ylim=(-5.4, 6.2), ylabel="polarizability (10³ a.u.)")
    ax.legend(loc="lower right", frameon=False, fontsize=style.TEXT_MIN_PT, handlelength=2.0)
    bx.plot(nm, [1 - q.P12 / q.S for q in a], label="D1 line", **LINES["D1"])
    bx.plot(nm, [1 - q.P32 / q.S for q in a], label="D2 line", **LINES["D2"])
    bx.plot(nm, [q.P32_tensor / q.S for q in a], color=style.COLOR["D2 line"], ls=style.DOTTED, label="D2 line, tensor")
    bx.set(ylim=(0, 3.6), ylabel="shift of the line over the depth")
    bx.legend(loc="upper left", frameon=False, fontsize=style.TEXT_MIN_PT, handlelength=2.0)
    cx.plot(nm, [run.power_for_depth(float(x)) for x in nm], color=style.COLOR["lattice light"])
    cx.plot(run.SAME_DEPTH_NM, [run.power_for_depth(x) for x in run.SAME_DEPTH_NM], color=style.COLOR["lattice light"], ls="none", marker="o", ms=4.0)
    cx.set(ylim=(0, 0.55), ylabel="power for the same depth (W)")
    for q, letter in zip(axs, "abc"):
        q.set(xlim=AXIS_NM, xlabel="wavelength of the lattice (nm)", xticks=(850, 950, 1050))
        style.panel(q, letter, x=-0.10, y=1.03)
    figures.save(fig, IMAGES, "fig1_polarizabilities", [])


def cloud_axis(ax, rows, names=NAMES):
    for name in names:
        q = [(r["wavelength_nm"], r["clouds"][name]) for r in rows if name in r["clouds"]]
        ax.errorbar([x for x, _ in q], [c["n_window"] for _, c in q], yerr=[c["sem_window"] for _, c in q], ms=4.2, lw=1.2, elinewidth=0.8, label=NAMES[name], **LOOK[name])
    ax.set(yscale="log", xlim=(800, 1085), xlabel="wavelength of the lattice (nm)")
    ax.yaxis.set_major_locator(style.plt.FixedLocator((0.005, 0.01, 0.02, 0.05, 0.1, 0.2)))
    ax.yaxis.set_major_formatter(style.plt.FixedFormatter(["0.005", "0.01", "0.02", "0.05", "0.1", "0.2"]))
    ax.yaxis.set_minor_formatter(style.plt.NullFormatter())


def clouds_figure(d):
    fig, axs = style.figure("two", 6.8, ncols=2, sharey=True)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.17, top=0.78, wspace=0.08)
    rows = sorted(d["held"]["rows"], key=lambda r: r["wavelength_nm"])
    cloud_axis(axs[0], [r for r in rows if r["same"] == "depth"])
    cloud_axis(axs[1], [r for r in rows if r["same"] == "power" or r["wavelength_nm"] == run.STUDY_NM])
    axs[0].set(ylabel="⟨n⟩ from 7 to 10 ms")
    for ax, title in zip(axs, ("the depth of the design", "0.5 W in each beam")):
        ax.set_title(title, fontsize=style.LABEL_PT, pad=5)
    fig.legend(*axs[0].get_legend_handles_labels(), loc="upper left", bbox_to_anchor=(0.075, 1.0), ncol=2, frameon=False, fontsize=style.TICK_PT, columnspacing=1.8, handlelength=2.4)
    for ax, letter in zip(axs, "ab"):
        style.panel(ax, letter, x=-0.03, y=1.03)
    figures.save(fig, IMAGES, "fig2_clouds", [])


CASES = (("1064 nm, 0.5 W", dict(marker="o", mfc="white")), ("852 nm, 0.17 W, settings of 1064 nm", dict(marker="D")), ("852 nm, 0.17 W, optimized again", dict(marker="s")),
         ("852 nm, 0.5 W, the better settings", dict(marker="^")))


def _case(d, name, k):
    """the cloud of the case k of CASES"""
    if k < 2:
        return next(r["clouds"] for r in d["held"]["rows"] if r["same"] == "depth" and r["wavelength_nm"] == (run.STUDY_NM, run.BEST_NM)[k])[name]
    if k == 2:
        return next(r["clouds"][name] for r in d["searched"]["rows"] if name in r["clouds"])
    return deep(d)[name]


def deep(d):
    """the clouds at 852 nm with the power of the design, each with the better of the settings of 1064 nm and of those searched. The search takes the block model, which fails for the D2 line
    in a deep lattice (chapter 16)"""
    held = next(r["clouds"] for r in d["held"]["rows"] if r["same"] == "power" and r["wavelength_nm"] == run.BEST_NM)
    found = {n: q for r in d["deeper"]["rows"] for n, q in r["clouds"].items()}
    return {n: min(held[n], found[n], key=lambda q: q["n_window"]) for n in found}


def searched_figure(d):
    fig, (ax, bx) = style.figure("two", 6.8, ncols=2)
    ax.set_position([0.215, 0.165, 0.375, 0.615])
    bx.set_position([0.70, 0.165, 0.285, 0.615])
    for y, name in enumerate(NAMES):
        for k, (_, look) in enumerate(CASES):
            q = _case(d, name, k)
            ax.errorbar([q["n_window"]], [y + 0.18 * (k - 1.5)], xerr=[q["sem_window"]], color=LOOK[name]["color"], ls="none", ms=4.4, elinewidth=0.9, **look)
    figures.row_names(ax, range(len(NAMES)), [NAMES[n].replace(", clock pair, ", ", ") for n in NAMES])
    ax.set(ylim=(len(NAMES) - 0.45, -0.55), xlabel="⟨n⟩ from 7 to 10 ms", xscale="log")
    ax.xaxis.set_major_locator(style.plt.FixedLocator((0.005, 0.01, 0.02, 0.05, 0.1)))
    ax.xaxis.set_major_formatter(style.plt.FixedFormatter(["0.005", "0.01", "0.02", "0.05", "0.1"]))
    ax.xaxis.set_minor_formatter(style.plt.NullFormatter())
    for r, (_, look), ls in zip(d["rest"]["rows"], CASES, (style.DASHED, style.DOTTED, "-")):
        bx.plot(r["r_um"], r["n"], color=LOOK["D2 tone"]["color"], ls=ls, ms=4.0, lw=1.2, **look)
    bx.set(yscale="log", xlim=(-0.6, 17.6), xlabel="distance from the axis (µm)", ylabel="⟨n⟩ at rest after 10 ms")
    bx.yaxis.set_major_locator(style.plt.FixedLocator((0.02, 0.1, 1.0)))
    bx.yaxis.set_major_formatter(style.plt.FixedFormatter(["0.02", "0.1", "1"]))
    bx.yaxis.set_minor_formatter(style.plt.NullFormatter())
    fig.legend(handles=[Line2D([], [], color=style.INK, ls="none", ms=4.4, label=label, **look) for label, look in CASES], loc="upper center", ncol=2, frameon=False, fontsize=style.TICK_PT,
               columnspacing=1.8)
    style.panel(ax, "a", x=-0.03, y=1.03)
    style.panel(bx, "b", x=-0.12, y=1.03)
    figures.save(fig, IMAGES, "fig3_searched", [])


def modulation(ratio):
    """the depth of the axial wells of two lattice beams with this ratio of their powers, over that of equal beams of the same total power"""
    return 2 * np.sqrt(ratio) / (1 + ratio)


def light_figure(d):
    fig, (ax, bx) = style.figure("two", 6.2, ncols=2)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.18, top=0.92, wspace=0.24)
    nm, U = np.linspace(812.0, 1075.0, 200), trap.depth_MHz()
    same = np.array([PZ.scattering(float(x), U) for x in nm]) * 1e-2
    grow = np.array([PZ.at(float(x)).S / PZ.at(run.STUDY_NM).S for x in nm])
    ax.plot(nm, same[:, 0], color=style.COLOR["lattice light"], label="same depth")
    ax.plot(nm, same[:, 0] * grow, color=style.COLOR["lattice light"], ls=style.DASHED, label="same power")
    ax.plot(nm, same[:, 1], color=style.INK, ls=style.DOTTED, label="same depth, change of state")
    ax.set(yscale="log", ylim=(1e-5, 10), xlim=(805, 1080), xlabel="wavelength of the lattice (nm)", ylabel="photons per atom in 10 ms", xticks=(850, 950, 1050))
    ax.legend(loc="upper right", frameon=False, fontsize=style.TEXT_MIN_PT, handlelength=2.2)
    ratio = np.linspace(0.02, 1, 200)
    bx.plot(ratio, modulation(ratio), color=style.COLOR["lattice light"], label="depth of the wells")
    bx.plot(ratio, 0.5 * (1 + modulation(ratio)), color=style.INK, ls=style.DASHED, label="light shift at the antinode")
    bx.plot(ratio, np.sqrt(modulation(ratio)), color=style.OKABE_ITO["blue"], ls=style.DOTTED, label="axial frequency")
    bx.set(xlim=(0, 1), ylim=(0, 1.05), xlabel="ratio of the powers of the two beams", ylabel="value over that of equal beams")
    bx.legend(loc="lower right", frameon=False, fontsize=style.TEXT_MIN_PT, handlelength=2.2)
    for q, letter in zip((ax, bx), "ab"):
        style.panel(q, letter, x=-0.10, y=1.03)
    figures.save(fig, IMAGES, "fig4_light", [])


FIGURES = {"fig1_polarizabilities": (polarizability_figure, ()), "fig2_clouds": (clouds_figure, ("held",)), "fig3_searched": (searched_figure, ("held", "searched", "deeper", "rest")), "fig4_light": (light_figure, ()), "figV1_clouds": (lambda d: before_figure(d), ("held",))}

# the numbers and tables of the pages ----------------------------------------------------------------------------------------------------------
EQUAL_SHIFTS = (("5P₁/₂", 787.633), ("5P₁/₂", 1350.801), ("5P₁/₂", 761.6221), ("5P₁/₂", 727.343), ("5P₃/₂, |m_J| = 1/2", 792.022), ("5P₃/₂, |m_J| = 1/2", 1414.83),
         ("5P₃/₂, |m_J| = 1/2", 740.063), ("5P₃/₂, |m_J| = 3/2", 790.018))          # of Arora and Sahoo (2012), Table VIII
minus = lambda text: str(text).replace("-", "−")


def equal_shifts():
    """(sublevel, wavelength from the sum, published wavelength) at which the sublevel and 5S1/2 have the same polarizability"""
    of = {"5P₁/₂": lambda a: a.P12, "5P₃/₂, |m_J| = 1/2": lambda a: a.P32 - a.P32_tensor, "5P₃/₂, |m_J| = 3/2": lambda a: a.P32 + a.P32_tensor}
    out = []
    for name, nm in EQUAL_SHIFTS:
        f = lambda x: (lambda a: a.S - of[name](a))(PZ.sum_over_states(x))
        out.append((name, brentq(f, nm - 0.15, nm + 0.15, xtol=1e-6), nm))
    return out


def before():
    """the clouds of the earlier chapters, at 1064 nm"""
    root = os.path.dirname(HERE)
    rows, pairs = O.load(os.path.join(root, "13_second_drive", "results"), "final.json")["lines"], O.load(os.path.join(root, "17_stretched_pair", "results"), "final.json")["pairs"]
    return {"D2 tone": next(q for q in rows["D2"]["rows"] if q["name"] == "second tone on the EOM"), "D1": next(q for q in rows["D1"]["rows"] if q["name"] == "without the pump"),
            "D1 stretched": pairs["along"]["home"], "D2 stretched": pairs["D2 along"]["home"]}


def before_figure(d):
    """the clouds at 1064 nm beside those of their chapters"""
    now, old = next(r for r in d["held"]["rows"] if r["wavelength_nm"] == run.STUDY_NM)["clouds"], before()
    short, value = {"D2 tone": "D2 line, clock pair", "D1": "D1 line, clock pair", "D1 stretched": "D1 line, stretched pair", "D2 stretched": "D2 line, stretched pair"}, lambda q: (q["n_window"], q["sem_window"])
    root = os.path.dirname(HERE)
    figures.agreement_figure([(short[n], value(now[n]), value(old[n])) for n in NAMES if n in now], IMAGES, [os.path.join(HERE, "results", "held.json")] + [
        os.path.join(root, c, "results", "final.json") for c in ("13_second_drive", "17_stretched_pair")], "figV1_clouds", ("this chapter", "chapters 13 and 17"), xlim=(0.0, 0.032))


LEVELS = (("5S₁/₂", "5s1/2", ("5p1/2", "5p3/2")), ("5P₁/₂", "5p1/2", ("5s1/2", "4d3/2", "6s1/2")), ("5P₃/₂", "5p3/2", ("5s1/2", "4d5/2", "4d3/2", "6s1/2")))


def terms_block():
    """Table 22.1: the largest terms of the sums at two wavelengths"""
    label = lambda k: k[0] + k[1].upper() + {"1/2": "₁/₂", "3/2": "₃/₂", "5/2": "₅/₂"}[k[2:]]
    out = ["| Level | Term | 1064 nm | %.0f nm |" % run.BEST_NM, "|---|---|---|---|"]
    row = lambda *a: out.append("| %s | %s | %s | %s |" % (a[0], a[1], minus("%.0f" % a[2]), minus("%.0f" % a[3])))
    for name, level, parts in LEVELS:
        q = [PZ.terms(level, nm) for nm in (run.STUDY_NM, run.BEST_NM)]
        whole = [PZ.scalar_and_tensor(level, nm) for nm in (run.STUDY_NM, run.BEST_NM)]
        for part in parts:
            row(name, label(part), q[0][part], q[1][part])
        row(name, "all others", *[w[0] - sum(t[p] for p in parts) for w, t in zip(whole, q)])
        row(name, "**sum**", whole[0][0], whole[1][0])
    row("5P₃/₂", "**tensor**", *[PZ.scalar_and_tensor("5p3/2", nm)[1] for nm in (run.STUDY_NM, run.BEST_NM)])
    return "\n".join(out)


TAG = {"D2 tone": "d2_tone", "D1": "d1", "D1 stretched": "d1_stretched", "D2 stretched": "d2_stretched"}
two = pages.plain


def page_values(d):
    """the numbers that the pages quote: those of the light, and for each cloud n_, its value in a lattice of the same depth, power_, at the power of the design, part_, with one part of
    the change, searched_ and change_ from 1064 to 852 nm in percent"""
    here, best = PZ.at(run.STUDY_NM), PZ.at(run.BEST_NM)
    U = trap.depth_MHz()
    v = dict(best="%.0f" % run.BEST_NM, power_best="%.2f" % run.power_for_depth(run.BEST_NM), grow="%.1f" % (best.S / here.S), wz="%.0f" % trap.axial_frequency_kHz(),
             wz_best="%.0f" % axial_kHz(run.BEST_NM, run.power_for_depth(run.BEST_NM)), depth="%.0f" % trap.depth_uK(), count="{:,}".format(run.COUNT), equal_most="%.3f" % max(abs(a - b) for _, a, b in equal_shifts()),
             sum_most="%.1f" % max(100 * abs(a / b - 1) for a, b in zip(PZ.sum_over_states(run.STUDY_NM), here)),
             two_lines="%.1f" % max(100 * abs((structure._alpha_d_lines(x) + PZ.CORE["5s1/2"]) / PZ.sum_over_states(x).S - 1) for x in np.linspace(820, 1064, 30)),
             unequal="%.0f" % (100 * (1 - modulation(0.5))), unequal_wz="%.0f" % (100 * (1 - np.sqrt(modulation(0.5)))))
    v.update({"vector_" + name: "%.1f" % (10 * abs(structure.circular_field_G(U, nm))) for name, nm in (("study", run.STUDY_NM), ("best", run.BEST_NM))})
    field = 10 * abs(structure.circular_field_G(U * run.STUDY_W / run.power_for_depth(run.BEST_NM), run.BEST_NM))          # at the power of the design
    v.update(vector_deep="%.0f" % field, stokes_deep="%.3f" % (0.01 * 10 / field))
    for name, a in (("study", here), ("best", best)):
        v.update({"d1_" + name: "%.1f" % (1 - a.P12 / a.S), "d2_" + name: "%.1f" % (1 - a.P32 / a.S), "tensor_" + name: "%.2f" % (a.P32_tensor / a.S)})
    for name, nm in (("study", run.STUDY_NM), ("best", run.BEST_NM), ("short", min(run.SAME_DEPTH_NM))):
        total, change = PZ.scattering(nm, U)
        v.update({"photons_" + name: "%.2f" % (0.01 * total), "change_" + name: "%.0e" % (0.01 * change) if 0.01 * change < 1e-3 else "%.3f" % (0.01 * change)})
    if "held" in d:
        for r in d["held"]["rows"]:
            for name, q in r["clouds"].items():
                v["%s_%.0f_%s" % ("n" if r["same"] == "depth" else "power", r["wavelength_nm"], TAG[name])] = two(q["n_window"])
        now, then = ({r["wavelength_nm"]: r["clouds"] for r in d["held"]["rows"] if r["same"] == "depth"}[x] for x in (run.BEST_NM, run.STUDY_NM))
        v.update({"change_" + TAG[n]: "%.0f" % abs(100 * (now[n]["n_window"] / then[n]["n_window"] - 1)) for n in now})
    if "cause" in d:
        for r in d["cause"]["rows"]:
            v.update({"%s_%s" % ("wave" if "wave" in r["changed"] else "shifts", TAG[n]): two(q["n_window"]) for n, q in r["clouds"].items()})
    if "searched" in d:
        v.update({"searched_" + TAG[n]: two(q["n_window"]) for r in d["searched"]["rows"] for n, q in r["clouds"].items()})
        v.update({"eps_" + TAG[n]: "%.0f" % q["x"][2] for r in d["searched"]["rows"] for n, q in r["clouds"].items()})
        v.update({"eps_study_" + t: "%.0f" % clouds.design(n)[2] for n, t in TAG.items()})
    if "rest" in d:
        a, _, b = d["rest"]["rows"]
        v.update(axis_study="%.2f" % a["n"][0], axis_best="%.3f" % b["n"][0], outer="%g" % a["r_um"][6], outer_study="%.3f" % a["n"][6], outer_best="%.3f" % b["n"][6])
    if "deeper" in d:
        v.update({"deeper_" + TAG[n]: two(q["n_window"]) for n, q in deep(d).items()})
        tone = next(r["clouds"]["D2 tone"] for r in d["deeper"]["rows"] if "D2 tone" in r["clouds"])
        v.update(block_deep=two(tone["block"]["n_window"]), whole_deep=two(tone["n_window"]))
    v.update({k: q for k, q in pages.lattice_content(places.top(HERE)).items() if k.startswith("lat_")})          # with the light optimized in each lattice (chapter 28)
    return v


def page_content():
    d = load("held", "cause", "searched", "deeper", "rest")
    values = page_values(d)
    contents = lambda page: pages.contents_block(os.path.join(HERE, page))
    return pages.restrict(HERE, {"README.md": (dict(nav=pages.nav_block(HERE, "README.md")), values),
                                 "APPENDIX.md": (dict(nav=pages.nav_block(HERE, "APPENDIX.md"), contents=contents("APPENDIX.md"), terms=terms_block()), values),
                                 "VALIDATION.md": (dict(nav=pages.nav_block(HERE, "VALIDATION.md")), values)})


if __name__ == "__main__":
    d = load("held", "cause", "searched", "deeper", "rest")
    for name, (draw, needs) in FIGURES.items():
        if (not sys.argv[1:] or name in sys.argv[1:]) and all(k in d for k in needs):
            draw(d)
    if not sys.argv[1:]:
        pages.sync_all(HERE, page_content())
