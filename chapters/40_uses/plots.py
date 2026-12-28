"""The figures of chapter 40 and the generated parts of its pages, all from the files in results/ that run.py writes and from those of chapters 13, 37 and 39:

    python plots.py

Fig. 40.1 (images/fig1_uses.png): what the cooling and one further step gain for each use of the cloud, over the cloud as loaded.
Fig. 40.2 (images/fig2_release.png): the axial velocities after the release, and the share of the atoms that a pulse of two photons moves.
Fig. 40.3 (images/fig3_sensing.png): the atoms that a change of <n> needs to be seen, and the smallest rate of heating against the number of runs.
Fig. 40.4 (images/fig4_rydberg.png): the coherence of a Rydberg excitation against the time, and the blockade radius against the level.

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
import config                                                      # noqa: E402
from core import figures, optimize as O, pages, style, trap        # noqa: E402

CHAPTER, ROOT = 40, os.path.dirname(HERE)
IMAGES, RESULTS = os.path.join(HERE, "images"), os.path.join(HERE, "results")
two = pages.plain
FILES = ("release", "sensing", "rydberg")
OTHER = {"storage": ("39_circular_lattice", "storage.json"), "final": ("13_second_drive", "final.json"), "after": ("37_best_scheme", "after.json")}
VERMILION, BLUE, GREEN, ORANGE, SKY = (style.OKABE_ITO[c] for c in ("vermilion", "blue", "bluish_green", "orange", "sky_blue"))
INK = style.INK
LOOK = {"as loaded, sudden": ("as loaded, switched off", BLUE, style.DASHED), "as loaded, lowered": ("as loaded, lowered slowly", SKY, style.DASHED), "cooled, sudden": ("cooled, switched off", ORANGE, "-"), "cooled, lowered": ("cooled, lowered slowly", VERMILION, "-"), "1.1 uK": ("thermal at 1.1 µK", GREEN, style.DOTTED)}
PULSE_US = 20.0


def load():
    d = {n: O.load(RESULTS, n + ".json") for n in FILES if os.path.exists(os.path.join(RESULTS, n + ".json"))}
    for n, (c, f) in OTHER.items():
        if os.path.exists(os.path.join(ROOT, c, "results", f)):
            d[n] = O.load(os.path.join(ROOT, c, "results"), f)
    return d


def path(*names):
    return [os.path.join(RESULTS, n + ".json") if n in FILES else os.path.join(ROOT, OTHER[n][0], "results", OTHER[n][1]) for n in names]


def moved(d, name, tau=PULSE_US):
    return float(np.interp(tau, d["release"]["taus_us"], d["release"]["cases"][name]["transferred"]))


def uses(d):
    """[(name, values of the cloud as loaded, cooled, cooled with the further step and as loaded with this step, larger is better, how to write a value, the further step, what limits it then)]"""
    s, r, y = d["storage"]["cases"], d["release"], d["rydberg"]["coherence"]
    q = next(r_ for r_ in d["final"]["lines"]["D2"]["rows"] if r_["name"] == "second tone on the EOM")
    loaded = 1 - d["release"]["loaded"][0]
    a = next(x for x in d["after"]["rows"] if x["case"] == "modulators" and x["eit_us"] == 1e4)
    pulses = a["n"][a["times_us"].index(200.0)]
    ms, us = (lambda v: "%s ms" % two(1e-3 * v)), (lambda v: "%s µs" % two(v))
    ten = next(x for x in d["sensing"]["rows"] if x["runs"] == 10)["rate_per_s"]
    mean = lambda n, m: float(np.mean(s[n]["returned"][5:m]))
    return [("memory, both beams from one end:\ntime with 90 percent returned", (s["as loaded, linear"]["useful_us"], s["linear"]["useful_us"], s["circular, still field"]["useful_us"], s["as loaded, circular"]["useful_us"]), True, ms, "circular lattice light", "field along the cloud"),
            ("memory, beams from both ends:\npart returned", (mean("from both sides, as loaded", 25), mean("from both sides", 40), None, None), True, lambda v: "%.2f" % v, "", "zero-point motion"),
            ("interferometer: atoms that a pulse\nof %.0f µs moves" % PULSE_US, (moved(d, "as loaded, sudden"), moved(d, "cooled, sudden"), moved(d, "cooled, lowered"), moved(d, "as loaded, lowered")), True, lambda v: "%.0f%%" % (100 * v), "lattice lowered slowly", "motion across the core"),
            ("Rydberg excitation:\ncoherence time", (y["as loaded, sudden"]["fall_us"], y["cooled, sudden"]["fall_us"], y["cooled, lowered"]["fall_us"], y["as loaded, lowered"]["fall_us"]), True, us, "lattice lowered slowly", "optical depth in the blockade"),
            ("motional states: atoms outside\nthe ground level", (loaded, 1 - q["P0"], pulses, None), False, lambda v: "%s%%" % two(100 * v), "ten cycles of pulses", "atoms in one site"),
            ("sensor of heating: smallest rate\nin ten runs", (ten["as loaded"], ten["cooled"], None, None), False, lambda v: "%s/s" % two(v), "", "number of atoms")]


def uses_figure(d):
    rows = uses(d)
    tall = 2.4 + 1.08 * len(rows)
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, tall * style.CM))
    style.setup()
    ax = fig.add_axes([0.222, 1.1 / tall, 0.375, 1 - 2.35 / tall])
    for y, (name, (a, b, c, e), larger, say, step, limit) in enumerate(rows):
        gain = [(v / a if larger else a / v) if v is not None else None for v in (a, b, c, e)]
        ax.axhspan(y - 0.5, y + 0.5, color=style.LIGHT, alpha=0.25 if y % 2 == 0 else 0.0, lw=0, zorder=0)
        ax.plot([1, gain[1]], [y, y], color=BLUE, lw=3.0, alpha=0.45, solid_capstyle="butt", zorder=2)
        ax.plot([gain[1]], [y], ls="none", marker="o", ms=5, color=BLUE, zorder=4, label="after the cooling" if y == 1 else None)
        if gain[2]:
            ax.plot([gain[1], gain[2]], [y, y], color=VERMILION, lw=3.0, alpha=0.45, solid_capstyle="butt", zorder=2)
            ax.plot([gain[2]], [y], ls="none", marker="D", ms=5, color=VERMILION, zorder=4, label="with a further step" if y == 0 else None)
        if gain[3]:
            ax.plot([gain[3]], [y], ls="none", marker="D", ms=5, mfc="white", mec=VERMILION, mew=1.1, zorder=5, label="this step without the cooling" if y == 0 else None)
        text = "%s → %s" % (say(a), say(b)) + (" → %s" % say(c) if c is not None else "")
        ax.text(1.05, y - 0.2, text, ha="left", va="center", fontsize=style.TEXT_MIN_PT, zorder=5)
        ax.text(1.04, y, step or "–", transform=ax.get_yaxis_transform(), ha="left", va="center", fontsize=style.TEXT_MIN_PT)
        ax.text(1.50, y, limit, transform=ax.get_yaxis_transform(), ha="left", va="center", fontsize=style.TEXT_MIN_PT)
    figures.row_names(ax, range(len(rows)), [r[0] for r in rows])
    ax.axvline(1, color=style.FRAME, lw=0.6)
    ax.set(xscale="log", xlim=(0.8, 700), ylim=(len(rows) - 0.5, -0.5), xlabel="gain over the cloud as loaded", xticks=[1, 10, 100], xticklabels=["1", "10", "100"])
    ax.spines["left"].set_visible(False)
    head = dict(transform=ax.get_yaxis_transform(), ha="left", va="center", fontsize=style.TEXT_MIN_PT + 0.5, fontweight="bold")
    ax.text(1.04, -0.78, "further step", **head)
    ax.text(1.50, -0.78, "what limits it then", **head)
    fig.legend(*ax.get_legend_handles_labels(), loc="upper left", bbox_to_anchor=(0.215, 1.005), ncol=3, frameon=False, fontsize=style.TEXT_MIN_PT, handletextpad=0.3, columnspacing=1.0)
    figures.save(fig, IMAGES, "fig1_uses", path(*(FILES + tuple(OTHER))))


def release_figure(d):
    r = d["release"]
    fig, (ax, bx) = style.figure("two", 6.8, ncols=2)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.16, top=0.83, wspace=0.22)
    for name, (said, color, ls) in LOOK.items():
        q = r["cases"][name]
        v, f = np.array(q["v_mm_s"]), np.array(q["density"]) * 1e-3 * 100
        ax.plot(v, np.maximum(f, 1e-9), color=color, ls=ls, lw=style.DATA_PT, label=said)
        bx.plot(r["taus_us"], q["transferred"], color=color, ls=ls, lw=style.DATA_PT)
    ax.set(yscale="log", xlim=(-60, 60), ylim=(0.01, 30), xlabel="velocity along the fiber (mm/s)", ylabel="atoms (percent per mm/s)")
    bx.axvline(PULSE_US, color=style.FRAME, lw=0.5, zorder=0)
    bx.set(xscale="log", xlim=(1, 1000), ylim=(0, 1.03), xlabel="duration of the pulse (µs)", ylabel="part of the atoms moved", xticks=[1, 10, 100, 1000], xticklabels=["1", "10", "100", "1000"])
    fig.legend(*ax.get_legend_handles_labels(), loc="upper center", ncol=4, frameon=False, fontsize=style.TICK_PT, columnspacing=1.4, handlelength=2.0)
    for a, letter in ((ax, "a"), (bx, "b")):
        style.panel(a, letter, x=0.0, y=1.02)
    figures.save(fig, IMAGES, "fig2_release", path("release"))


def sensing_figure(d):
    s = d["sensing"]
    fig, (ax, bx) = style.figure("two", 6.4, ncols=2)
    fig.subplots_adjust(left=0.095, right=0.985, bottom=0.17, top=0.91, wspace=0.30)
    ax.plot(s["grid"], s["atoms"], color=INK, lw=style.DATA_PT)
    for n, color, said, side in ((s["n_cooled"], VERMILION, "cooled", "left"), (s["n_loaded"], BLUE, "as loaded", "right")):
        y = float(np.interp(n, s["grid"], s["atoms"]))
        ax.plot([n], [y], ls="none", marker="o", ms=5, color=color)
        ax.text(n * (1.25 if side == "left" else 0.75), y * (0.72 if side == "left" else 1.25), said, ha=side, va="center", fontsize=style.TICK_PT)
    ax.set(xscale="log", yscale="log", xlabel="⟨n⟩", ylabel="atoms counted to see 0.01 quanta", xlim=(1e-3, 4), ylim=(5, 3e5), xticks=[0.001, 0.01, 0.1, 1], xticklabels=["0.001", "0.01", "0.1", "1"])
    runs = [r["runs"] for r in s["rows"]]
    for name, color, ls, marker in (("as loaded", BLUE, style.DASHED, "s"), ("cooled", VERMILION, "-", "o")):
        bx.plot(runs, [r["rate_per_s"][name] for r in s["rows"]], color=color, ls=ls, marker=marker, ms=4, lw=style.DATA_PT, label=name)
    for r in s["rows"][:3]:
        bx.text(r["runs"] * 1.15, r["rate_per_s"]["cooled"] * 1.12, "−%.0f dB/Hz" % abs(r["intensity_dB"]), ha="left", va="bottom", fontsize=style.TEXT_MIN_PT)
    bx.set(xscale="log", yscale="log", xlabel="runs with %.0f ms of waiting" % s["wait_ms"], ylabel="smallest rate (quanta per s)", xlim=(0.8, 1500), ylim=(4e-4, 0.8), yticks=[1e-3, 1e-2, 1e-1], yticklabels=["0.001", "0.01", "0.1"], xticks=[1, 10, 100, 1000], xticklabels=["1", "10", "100", "1000"])
    bx.legend(loc="upper right", frameon=False, fontsize=style.TICK_PT)
    for a, letter in ((ax, "a"), (bx, "b")):
        style.panel(a, letter, x=0.0, y=1.02)
    figures.save(fig, IMAGES, "fig3_sensing", path("sensing"))


def rydberg_figure(d):
    q = d["rydberg"]
    fig, (ax, bx) = style.figure("two", 6.8, ncols=2, gridspec_kw=dict(width_ratios=(1.25, 1)))
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.16, top=0.83, wspace=0.24)
    for name, (said, color, ls) in LOOK.items():
        ax.plot(q["times_us"], q["coherence"][name]["kept"], color=color, ls=ls, lw=style.DATA_PT, label=said)
    ax.set(xscale="log", xlim=(0.3, 300), ylim=(0, 1.03), xlabel="time after the excitation (µs)", ylabel="coherence kept, squared", xticks=[1, 10, 100], xticklabels=["1", "10", "100"])
    bx.plot(q["levels"], q["radius_um"], color=INK, marker="o", ms=4, lw=style.DATA_PT)
    bx.axhline(config.MODE_RADIUS_UM, color=SKY, lw=1.0, ls=style.DASHED)
    bx.text(41, config.MODE_RADIUS_UM + 0.4, "radius of the mode", ha="left", va="bottom", fontsize=style.TICK_PT)
    bx.set(xlabel="Rydberg level nS", ylabel="blockade radius (µm)", ylim=(0, 23), xlim=(38, 102))
    fig.legend(*ax.get_legend_handles_labels(), loc="upper center", ncol=4, frameon=False, fontsize=style.TICK_PT, columnspacing=1.4, handlelength=2.0)
    for a, letter in ((ax, "a"), (bx, "b")):
        style.panel(a, letter, x=0.0, y=1.02)
    figures.save(fig, IMAGES, "fig4_rydberg", path("rydberg"))


def page_values(d):
    v, c = {}, d["release"]["cases"]
    tag = {"as loaded, sudden": "loaded", "as loaded, lowered": "loaded_low", "cooled, sudden": "cooled", "cooled, lowered": "low", "1.1 uK": "thermal"}
    for name, t in tag.items():
        v["v_" + t], v["T_" + t], v["moved_" + t] = "%.1f" % c[name]["rms_mm_s"], ("%.0f" % (1e3 * c[name]["T_uK"]) if t == "low" else two(c[name]["T_uK"])), "%.0f" % (100 * moved(d, name))
        v["ryd_" + t] = two(d["rydberg"]["coherence"][name]["fall_us"])
    guide = {(g["final"], g["ramp_ms"]): g for g in d["release"]["guide"]}
    v.update(recoil="%.1f" % d["release"]["recoil_mm_s"], chirp="%.0f" % d["release"]["chirp_kHz_per_ms"], across="%.0f" % (100 * d["release"]["across"]), stay_quarter="%.0f" % (100 * guide[0.25, 5.0]["kept"]), radial_quarter="%.1f" % guide[0.25, 5.0]["radial"])
    s = d["sensing"]
    rows = {int(r["runs"]): r for r in s["rows"]}
    v.update(ratio="%.0f" % (10 * round(s["ratio"] / 10)) if s["ratio"] < 1000 else "%.0f" % (100 * round(s["ratio"] / 100)), rate_10=two(rows[10]["rate_per_s"]["cooled"]), rate_10_loaded=two(rows[10]["rate_per_s"]["as loaded"]), noise_1="%.0f" % abs(rows[1]["intensity_dB"]),
             noise_100="%.0f" % abs(rows[100]["intensity_dB"]), shake="%.0f" % (1e15 * rows[1]["shake_m"]), twice="%.0f" % (2 * s["axial_kHz"]), axial="%.0f" % s["axial_kHz"], P_loaded="%.0f" % (100 * (1 - d["release"]["loaded"][0])))
    y = d["rydberg"]
    at = dict(zip(y["levels"], y["radius_um"]))
    per_reach = 2e-3 * at[90] / 10.0 * 6.3e5                       # atoms within the blockade diameter, for the cloud of the optical depth 100 spread over a centimeter
    alpha = dict(zip(y["levels"], y["polarizability"]))[100]            # MHz / (V/cm)^2
    v.update(alpha_100="%.1f" % (1e-3 * alpha), stark_100="%.1f" % (0.5 * alpha * 0.010 ** 2))
    v.update(radius_60="%.0f" % at[60], radius_90="%.0f" % at[90], radius_100="%.0f" % at[100], depth_reach="%.1f" % (100.0 * 2e-3 * at[90] / 10.0))
    return v


def page_content():
    d = load()
    values = page_values(d)
    contents = lambda page: pages.contents_block(os.path.join(HERE, page))
    return pages.restrict(HERE, {"README.md": (dict(nav=pages.nav_block(HERE, "README.md")), values), "APPENDIX.md": (dict(nav=pages.nav_block(HERE, "APPENDIX.md"), contents=contents("APPENDIX.md")), values),
                                 "VALIDATION.md": (dict(nav=pages.nav_block(HERE, "VALIDATION.md"), contents=contents("VALIDATION.md")), values)})


FIGURES = {"uses": (uses_figure, ("release", "sensing", "rydberg", "storage", "final", "after")), "release": (release_figure, ("release",)), "sensing": (sensing_figure, ("sensing",)), "rydberg": (rydberg_figure, ("rydberg",))}

if __name__ == "__main__":
    d = load()
    for name, (draw, needs) in FIGURES.items():
        if (not sys.argv[1:] or name in sys.argv[1:]) and all(k in d for k in needs):
            draw(d)
    if not sys.argv[1:]:
        pages.sync_all(HERE, page_content())
