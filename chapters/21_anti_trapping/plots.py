"""The figures of chapter 21 and the generated parts of its pages, all from the files in results/ that run.py writes:

    python plots.py

Fig. 21.1 (images/fig1_potentials.png): the light shifts of the ground and of the excited level along a site and across the core.
Fig. 21.2 (images/fig2_change.png): the change of <n> of atoms at rest against their distance from the axis, and that of the four moving clouds.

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
from core import cloud, clouds, constants as C, d1, figures, motion, optimize as O, pages, style, trap          # noqa: E402
import run                                                         # noqa: E402

CHAPTER = 21
IMAGES = os.path.join(HERE, "images")
RESULTS = run.RESULTS
NAMES = {"D2 tone": "D2 line, clock pair, second EOM tone", "D1": "D1 line, clock pair, no pump", "D1 stretched": "D1 line, stretched pair", "D2 stretched": "D2 line, stretched pair"}
LOOK = {"D2 tone": dict(color=style.COLOR["D2 line"], marker="s", mfc="white", ls=style.DASHED), "D1": dict(color=style.INK, marker="D", mfc="white", ls=style.DASHED),
        "D1 stretched": dict(color=style.OKABE_ITO["vermilion"], marker="o"), "D2 stretched": dict(color=style.COLOR["D2 line"], marker="s")}
CLOCK = dict(block=dict(ground=((1, -1), (2, 1)), excited=((2, 0),)), extra_blocks=())


def load(*names):
    return {n: O.load(RESULTS, n + ".json") for n in names if os.path.exists(os.path.join(RESULTS, n + ".json"))}


def excited_shift(line):
    """the light shift of |2',0> at an antinode on the axis over the depth of the ground state, at the clock field"""
    S = d1.Structure(3.23, trap.depth_MHz(), 0.0, line, "full" if line == "D2" else "diagonal")
    k = S.ge[(2, 0)]
    return float(-d1.CoherentModel(S, **CLOCK).excited_lift()[k, k] / trap.depth_MHz() - 1)


# the figures ---------------------------------------------------------------------------------------------------------------------------------
def potentials_figure(d):
    fig, axs = style.figure("two", 6.4, ncols=2, sharey=True)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.17, top=0.84, wspace=0.10)
    U = trap.depth_MHz()
    z, r = np.linspace(-266, 266, 300), np.linspace(-cloud.wall_radius_um(), cloud.wall_radius_um(), 300)
    along, across = np.cos(np.pi * z / 532) ** 2, trap.profile(np.abs(r))
    for ax, x, p in ((axs[0], z, along), (axs[1], r, across)):
        ax.plot(x, -U * p, color=style.INK, lw=1.5, label="5S$_{1/2}$")
        ax.plot(x, excited_shift("D1") * U * p, color=style.OKABE_ITO["vermilion"], lw=1.4, label="5P$_{1/2}$, |2′,0⟩")
        ax.plot(x, excited_shift("D2") * U * p, color=style.COLOR["D2 line"], lw=1.4, ls=style.DASHED, label="5P$_{3/2}$, |2′,0⟩")
        ax.axhline(0, color=style.LIGHT, lw=style.FRAME_PT, zorder=0)
    axs[0].set(xlabel="distance from the antinode (nm)", ylabel="light shift (MHz)", xlim=(-266, 266), xticks=(-200, -100, 0, 100, 200))
    axs[1].set(xlabel="distance from the axis (µm)", xlim=(r[0], r[-1]))
    fig.legend(*axs[0].get_legend_handles_labels(), loc="upper left", bbox_to_anchor=(0.075, 1.0), ncol=3, frameon=False, fontsize=style.TICK_PT, columnspacing=2.0, handlelength=2.4)
    for ax, letter in zip(axs, "ab"):
        style.panel(ax, letter, x=-0.04, y=1.03)
    figures.save(fig, IMAGES, "fig1_potentials", [])


def changes(d):
    """{cloud: [(distance, change in percent)]}"""
    rows, out = d["rest"]["rows"], {}
    for a, b in zip(rows[::2], rows[1::2]):
        out.setdefault(a["name"], []).append((a["r_um"], 100 * (b["n_10ms"] / a["n_10ms"] - 1)))
    return out


def change_figure(d):
    fig, axs = style.figure("two", 6.4, ncols=2)
    ax, bx = axs
    ax.set_position([0.085, 0.17, 0.40, 0.61])
    bx.set_position([0.745, 0.17, 0.24, 0.61])
    for name, rows in changes(d).items():
        ax.plot([r for r, _ in rows], [c for _, c in rows], ms=4.2, lw=1.2, label=NAMES[name], **LOOK[name])
    ax.axhline(0, color=style.LIGHT, lw=style.FRAME_PT, zorder=0)
    ax.set(xlabel="distance from the axis (µm)", ylabel="change of ⟨n⟩ at rest (%)", xlim=(-0.6, 17.2))
    names = [n for n in NAMES if n in d["clouds"]["clouds"]]
    for y, name in enumerate(names):
        q = d["clouds"]["clouds"][name]
        look = {k: v for k, v in LOOK[name].items() if k != "ls"}
        bx.errorbar([100 * q["change"] / q["plain"]["n_window"]], [y], xerr=[100 * q["change_sem"] / q["plain"]["n_window"]], ls="none", ms=4.6, elinewidth=1.0, capsize=2.0, **look)
    bx.axvline(0, color=style.LIGHT, lw=style.FRAME_PT, zorder=0)
    figures.row_names(bx, range(len(names)), [NAMES[n].replace(", clock pair, ", ", ") for n in names])
    bx.set(ylim=(len(names) - 0.5, -0.5), xlabel="change of ⟨n⟩ of the cloud (%)")
    fig.legend(*ax.get_legend_handles_labels(), loc="upper left", bbox_to_anchor=(0.075, 1.0), ncol=2, frameon=False, fontsize=style.TICK_PT, columnspacing=1.8, handlelength=2.4)
    style.panel(ax, "a", x=-0.12, y=1.03)
    style.panel(bx, "b", x=-0.10, y=1.03)
    figures.save(fig, IMAGES, "fig2_change", [])


FIGURES = {"fig1_potentials": (potentials_figure, ()), "fig2_change": (change_figure, ("rest", "clouds"))}


# the numbers of the pages ---------------------------------------------------------------------------------------------------------------------
def page_values(d):
    U = trap.depth_MHz()
    v = dict(U_ground="%.1f" % U, U_d1="%.1f" % (excited_shift("D1") * U), U_d2="%.1f" % (excited_shift("D2") * U), a_d1="%.1f" % excited_shift("D1"), a_d2="%.1f" % excited_shift("D2"),
             levels="%d" % run.LEVELS, more="%d" % run.MORE,
             natural="%.0f" % (1e3 / (2 * np.pi * C.D1["gamma_MHz"])))
    test = {(r["name"], r["scale"], r["levels"]): r["n_10ms"] for r in d["scale"]["rows"]}
    v["change_levels"] = "%.1f" % max(abs(100 * (test[n, 1.0, run.MORE] / test[n, 0.0, run.MORE] - test[n, 1.0, run.LEVELS] / test[n, 0.0, run.LEVELS])) for n in run.CLOUDS)
    for r in d["mean"]["rows"]:
        v.update({"mean_%g" % r["r_um"]: pages.signed(100 * r["change"], 1), "whole_%g" % r["r_um"]: pages.signed(100 * r["whole"], 1)})
    percent = lambda q: (100 * q["change"] / q["plain"]["n_window"], 100 * q["change_sem"] / q["plain"]["n_window"])
    for name, q in d["clouds"]["clouds"].items():
        v["cloud_" + {"D2 tone": "d2_tone", "D1": "d1", "D1 stretched": "d1_stretched", "D2 stretched": "d2_stretched"}[name]] = "%s ± %.0f" % ((lambda c, e: (pages.signed(c, 0), e))(*percent(q)))
    lower = (excited_shift("D1") + 1) * U * np.diag(motion.Lattice().depth_operator(2))                       # the mean shift of the transition in the two lowest axial levels, MHz
    v.update(shift_0="%.2f" % lower[0], shift_step="%.2f" % (lower[1] - lower[0]), Delta_d1="%.0f" % 10 ** clouds.design("D1")[0])
    v.update(atoms_d1="{:,}".format(run.COUNT["D1"]), atoms_d2="{:,}".format(run.COUNT["D2"]))
    v["cloud_most"] = "%.0f" % max(abs(percent(q)[0]) for q in d["clouds"]["clouds"].values())
    v["change_two"] = "%.0f" % max(abs(100 * (test[n, 2.0, run.LEVELS] / test[n, 0.0, run.LEVELS] - 1)) for n in run.CLOUDS)
    return v


def rest_block(d):
    """Table 21.1: <n> after 10 ms of the atoms at rest, in the potential of the ground state and in their own"""
    rows, radii = {(r["name"], r["r_um"], r["scale"]): r["n_10ms"] for r in d["rest"]["rows"]}, run.RADII_UM
    out = ["| Cloud | Excited potential | " + " | ".join("%g µm" % r for r in radii) + " |", "|" + "---|" * (len(radii) + 2)]
    two = lambda x: "%.1f" % x if x >= 1 else "%.2f" % x if x >= 0.095 else "%.3f" % x if x >= 0.0095 else "%.4f" % x
    for name in NAMES:
        for scale, label in ((0.0, "of the ground state"), (1.0, "own")):
            out.append("| %s | %s | " % (NAMES[name].replace(" line,", ","), label) + " | ".join(two(rows[name, r, scale]) for r in radii) + " |")
    return "\n".join(out)


def page_content():
    d = load("rest", "scale", "mean", "clouds")
    values = page_values(d)
    return pages.restrict(HERE, {"README.md": (dict(nav=pages.nav_block(HERE, "README.md")), values),
                                 "APPENDIX.md": (dict(nav=pages.nav_block(HERE, "APPENDIX.md"), rest=rest_block(d)), values),
                                 "VALIDATION.md": (dict(nav=pages.nav_block(HERE, "VALIDATION.md")), values)})


if __name__ == "__main__":
    d = load("rest", "scale", "mean", "clouds")
    for name, (draw, needs) in FIGURES.items():
        if (not sys.argv[1:] or name in sys.argv[1:]) and all(k in d for k in needs):
            draw(d)
    if not sys.argv[1:]:
        pages.sync_all(HERE, page_content())
