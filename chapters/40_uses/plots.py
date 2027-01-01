"""The figures of chapter 40 and the generated parts of its pages, all from the files in results/ that run.py writes and from those of chapters 13, 37 and 39:

    python plots.py

Fig. 40.1 (images/fig1_uses.png): what the cooling and one further step gain for each use of the cloud, over the cloud as loaded.
Fig. 40.2 (images/fig2_release.png): the axial velocities after the release, and the share of the atoms that a pulse of two photons moves.
Fig. 40.3 (images/fig3_sensing.png): the atoms that a change of <n> needs to be seen, and the smallest rate of heating against the number of atoms, with and without their collisions.
Fig. 40.4 (images/fig4_merit.png): the figures of merit of three uses against the mean axial occupation or the number of atoms.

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
FILES = ("release", "sensing", "merit")
OTHER = {"storage": ("39_circular_lattice", "storage.json"), "after": ("37_best_scheme", "after.json"), "equal": ("14_polarization", "equal.json")}
VERMILION, BLUE, GREEN, ORANGE, SKY = (style.OKABE_ITO[c] for c in ("vermilion", "blue", "bluish_green", "orange", "sky_blue"))
INK = style.INK
LOOK = {"as loaded, sudden": ("as loaded, switched off", BLUE, style.DASHED), "as loaded, lowered": ("as loaded, lowered slowly", SKY, style.DASHED), "cooled, sudden": ("cooled, switched off", ORANGE, "-"), "cooled, lowered": ("cooled, lowered slowly", VERMILION, "-"), "1.1 uK": ("thermal at 1.1 µK", GREEN, style.DOTTED)}
PULSE_US = 20.0
MEASURED = 0.25                                                    # the lowest <n> measured in a hollow-core fiber (reference 6 of the README)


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
    """[(name, values of the cloud as loaded, cooled, cooled with the further step and as loaded with this step, larger is better, how to write a value, the further step, what the use gives up for it)]"""
    s, w = d["storage"]["cases"], d["sensing"]["shared"]
    loaded = 1 - d["release"]["loaded"][0]
    a = next(x for x in d["after"]["rows"] if x["case"] == "modulators" and x["eit_us"] == 1e4)
    pulses = a["n"][a["times_us"].index(200.0)]
    ms = lambda v: "%s ms" % two(1e-3 * v)
    one = next(x for x in d["sensing"]["rows"] if x["runs"] == 1)["rate_per_s"]          # with one atom in each site
    mean = lambda n, m: float(np.mean(s[n]["returned"][5:m]))
    return [("memory, both beams from one end:\ntime with 90 percent returned", (s["as loaded, linear"]["useful_us"], s["linear"]["useful_us"], s["circular, still field"]["useful_us"], s["as loaded, circular"]["useful_us"]), True, ms, "circular lattice light", "many atoms take a long\ncloud and an even field"),
            ("memory, beams from both ends:\npart returned", (mean("from both sides, as loaded", 25), mean("from both sides", 40), None, None), True, lambda v: "%.2f" % v, "", "the zero-point motion\nloses a tenth of the light"),
            ("interferometer: atoms that a pulse\nof %.0f µs moves" % PULSE_US, (moved(d, "as loaded, sudden"), moved(d, "cooled, sudden"), moved(d, "cooled, lowered"), moved(d, "as loaded, lowered")), True, lambda v: "%.0f%%" % (100 * v), "lattice lowered slowly", "the guide of one beam\nholds %.0f%% of the atoms" % (100 * next(g["kept"] for g in d["release"]["guide"] if (g["final"], g["ramp_ms"]) == (0.25, 5.0)))),
            ("motional states: atoms outside\nthe ground level", (loaded, 1 - d["release"]["levels"][0], pulses, None), False, lambda v: "%s%%" % two(100 * v), "ten cycles of pulses", "more atoms in a site\ncollide more often"),
            ("sensor of heating: smallest rate\nin one run", (min(w["loaded"]), min(w["rate_per_s"]), one["cooled"], one["as loaded"]), False, lambda v: "%s/s" % two(v), "one atom in each site", "fewer atoms or\na longer cloud")]


def uses_figure(d):
    rows = uses(d)
    tall = 2.4 + 1.08 * len(rows)
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, tall * style.CM))
    style.setup()
    ax = fig.add_axes([0.222, 1.1 / tall, 0.355, 1 - 2.35 / tall])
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
        ax.text(1.53, y, limit, linespacing=1.15, transform=ax.get_yaxis_transform(), ha="left", va="center", fontsize=style.TEXT_MIN_PT)
    figures.row_names(ax, range(len(rows)), [r[0] for r in rows])
    ax.axvline(1, color=style.FRAME, lw=0.6)
    ax.set(xscale="log", xlim=(0.8, 700), ylim=(len(rows) - 0.5, -0.5), xlabel="gain over the cloud as loaded", xticks=[1, 10, 100], xticklabels=["1", "10", "100"])
    ax.spines["left"].set_visible(False)
    head = dict(transform=ax.get_yaxis_transform(), ha="left", va="center", fontsize=style.TEXT_MIN_PT + 0.5, fontweight="bold")
    ax.text(1.04, -0.78, "further step", **head)
    ax.text(1.53, -0.78, "limit", **head)
    fig.legend(*ax.get_legend_handles_labels(), loc="upper left", bbox_to_anchor=(0.215, 1.005), ncol=3, frameon=False, fontsize=style.TEXT_MIN_PT, handletextpad=0.3, columnspacing=1.0)
    figures.save(fig, IMAGES, "fig1_uses", path("release", "sensing", "storage", "after"))


def release_figure(d):
    r = d["release"]
    fig, (ax, bx) = style.figure("two", 6.8, ncols=2)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.16, top=0.83, wspace=0.22)
    for name, (said, color, ls) in LOOK.items():
        q = r["cases"][name]
        v, f = np.array(q["v_mm_s"]), np.array(q["density"]) * 1e-3 * 100
        ax.plot(v, np.where(f > 0, f, np.nan), color=color, ls=ls, lw=style.DATA_PT, label=said)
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
    ax.set(xscale="log", yscale="log", xlabel="⟨n⟩", ylabel="atoms counted to resolve 0.01 quanta", xlim=(1e-3, 4), ylim=(5, 3e5), xticks=[0.001, 0.01, 0.1, 1], xticklabels=["0.001", "0.01", "0.1", "1"])
    w = s["shared"]
    for key, color, ls, said, at, side in (("loaded", BLUE, style.DASHED, "as loaded", (150, 6.5), "left"), ("rate_per_s", VERMILION, "-", "cooled", (1.6e4, 0.093), "left"),
                                           ("intensity_per_s", ORANGE, (0, (4, 1.4, 1, 1.4)), "cooled, intensity noise", (125, 0.72), "left"), ("alone", GREEN, style.DOTTED if hasattr(style, "DOTTED") else ":", "cooled, one atom\nin each site", (450, 0.024), "left")):
        bx.plot(w["atoms"], w[key], color=color, ls=ls, lw=style.DATA_PT)
        bx.text(*at, said, ha=side, va="center", fontsize=style.TEXT_MIN_PT, linespacing=1.15)
    i = int(np.argmin(w["rate_per_s"]))
    bx.plot([w["atoms"][i]], [w["rate_per_s"][i]], ls="none", marker="o", ms=5, color=VERMILION)
    bx.set(xscale="log", yscale="log", xlabel="atoms in one run", ylabel="smallest rate (quanta per s)", xlim=(1e2, 1e5), ylim=(5e-3, 12), yticks=[0.01, 0.1, 1, 10], yticklabels=["0.01", "0.1", "1", "10"], xticks=[1e2, 1e3, 1e4, 1e5])
    for a, letter in ((ax, "a"), (bx, "b")):
        style.panel(a, letter, x=0.0, y=1.02)
    figures.save(fig, IMAGES, "fig3_sensing", path("sensing"))


def one_laser(d):
    """<n> of the clock pair of the D2 line in the light of one laser with every setting searched, at 20 and at 10 dB (chapter 14)"""
    return [next(r["n_window"] for r in d["equal"]["rows"] if r["name"] == "D2 clock, EOM" and r["extinction_dB"] == dB) for dB in (20.0, 10.0)]


def merit_figure(d):
    q = d["merit"]
    fig, axs = style.figure("two", 5.6, ncols=3)
    fig.subplots_adjust(left=0.07, right=0.99, bottom=0.20, top=0.90, wspace=0.34)
    n = np.array(q["n"])
    for how, ls, said in (("lowered", "-", "lowered slowly"), ("sudden", style.DASHED, "switched off")):
        y = 100 * np.array(q[how]["transferred"])
        axs[0].plot(n, y, color=BLUE, ls=ls, lw=style.DATA_PT)
        axs[0].text(0.0038, y[0] * (0.92 if how == "lowered" else 1.08), said, ha="left", va="top" if how == "lowered" else "bottom", fontsize=style.TEXT_MIN_PT, color=BLUE)
    axs[1].plot(n, q["rate_per_s"], color=VERMILION, lw=style.DATA_PT)
    for ax in axs[:2]:
        ax.axvspan(*one_laser(d), color="0.90", lw=0, zorder=0)
        ax.axvline(MEASURED, color=style.FRAME, lw=0.8, ls=style.DOTTED if hasattr(style, "DOTTED") else ":", zorder=1)
        ax.set(xscale="log", xlim=(3e-3, 3.0), xlabel="⟨n⟩", xticks=[0.01, 0.1, 1], xticklabels=["0.01", "0.1", "1"])
    axs[0].set(ylim=(0, 104), yticks=[0, 25, 50, 75, 100], ylabel="atoms transferred (percent)")
    axs[1].set(yscale="log", ylim=(5e-3, 1.2), ylabel="smallest rate (quanta per s)", yticks=[0.01, 0.1, 1], yticklabels=["0.01", "0.1", "1"])
    for name, ls in (("stretched pair", "-"), ("clock pair", style.DASHED)):
        axs[2].plot(q["memory"]["atoms"], 100 * np.array(q["memory"]["efficiency"][name]), color=ORANGE, ls=ls, lw=style.DATA_PT)
    axs[2].set(xscale="log", xlim=(3e3, 1e7), ylim=(0, 104), xlabel="atoms", ylabel="light returned (percent)", xticks=[1e4, 1e5, 1e6, 1e7], yticks=[0, 25, 50, 75, 100])
    axs[2].text(4e3, 66, "stretched\npair", ha="left", va="center", fontsize=style.TEXT_MIN_PT, color=INK)
    axs[2].text(8e6, 40, "clock\npair", ha="right", va="center", fontsize=style.TEXT_MIN_PT, color=INK)
    for ax, letter in zip(axs, "abc"):
        style.panel(ax, letter, x=0.0, y=1.02)
    figures.save(fig, IMAGES, "fig4_merit", path("merit", "equal"))


def page_values(d):
    v, c = {}, d["release"]["cases"]
    if "merit" in d:                                               # at the occupations of the light of one laser from 20 to 10 dB, and at the lowest one measured in a fiber
        at = lambda y, n: float(np.interp(np.log(n), np.log(d["merit"]["n"]), y))
        for t, n in zip(("20", "10", "measured"), one_laser(d) + [MEASURED]):
            v.update({"merit_moved_" + t: "%.0f" % (100 * at(d["merit"]["lowered"]["transferred"], n)), "merit_rate_" + t: "%.3f" % at(d["merit"]["rate_per_s"], n), "merit_n_" + t: two(n)})
    tag = {"as loaded, sudden": "loaded", "as loaded, lowered": "loaded_low", "cooled, sudden": "cooled", "cooled, lowered": "low", "1.1 uK": "thermal"}
    for name, t in tag.items():
        v["v_" + t], v["T_" + t], v["moved_" + t] = "%.1f" % c[name]["rms_mm_s"], ("%.0f" % (1e3 * c[name]["T_uK"]) if t == "low" else two(c[name]["T_uK"])), "%.0f" % (100 * moved(d, name))
    guide = {(g["final"], g["ramp_ms"]): g for g in d["release"]["guide"]}
    v.update(recoil="%.1f" % d["release"]["recoil_mm_s"], chirp="%.0f" % d["release"]["chirp_kHz_per_ms"], across="%.0f" % (100 * d["release"]["across"]), stay_quarter="%.0f" % (100 * guide[0.25, 5.0]["kept"]), radial_quarter="%.1f" % guide[0.25, 5.0]["radial"])
    s = d["sensing"]
    w = s["shared"]
    i, per = int(np.argmin(w["rate_per_s"])), lambda key, n: float(np.exp(np.interp(np.log(n), np.log(w["atoms"]), np.log(w[key]))))
    rows = {int(r["runs"]): r for r in s["rows"]}
    wide = np.array(w["atoms"])[np.array(w["rate_per_s"]) < 1.1 * w["rate_per_s"][i]]          # the clouds within a tenth of the best one
    v.update(noise_best="%.0f" % abs(w["noise_dB"]), shake_best=pages.sci(w["shake_m"], 1), share_low="%d" % (500 * round(wide[0] / 500)), share_high="%d" % (1000 * round(wide[-1] / 1000)), share_lift="%.0f" % (w["collisions_per_s"] * w["lifted"]),
             share_stay="%.0f" % (100 * (1 - w["lifted"])), share_gives="%.1f" % (w["per_partner_per_s"] / w["collisions_per_s"]), share_noise=two(min(w["intensity_per_s"])), share_noise_alone=two(per("alone_intensity", 1e4)))
    v.update(share_heat="%.0f" % w["per_partner_per_s"], share_best="%d" % (100 * round(w["atoms"][i] / 100)), share_rate=two(w["rate_per_s"][i]), share_rate_1e4=two(per("rate_per_s", 1e4)), share_alone_1e4=two(per("alone", 1e4)), share_loaded=two(min(w["loaded"])),
             gain_sensor=two(min(w["loaded"]) / min(w["rate_per_s"])), gain_memory="%d" % (10 * round(0.1 * d["storage"]["cases"]["circular, still field"]["useful_us"] / d["storage"]["cases"]["as loaded, linear"]["useful_us"])), P_cooled=two(100 * (1 - d["release"]["levels"][0])))
    v.update(ratio="%.0f" % (10 * round(s["ratio"] / 10)) if s["ratio"] < 1000 else "%.0f" % (100 * round(s["ratio"] / 100)), rate_10=two(rows[10]["rate_per_s"]["cooled"]), rate_10_loaded=two(rows[10]["rate_per_s"]["as loaded"]), noise_1="%.0f" % abs(w["noise_alone_dB"]),
             twice="%.0f" % (2 * s["axial_kHz"]), axial="%.0f" % s["axial_kHz"], P_loaded="%.0f" % (100 * (1 - d["release"]["loaded"][0])))
    return v


def page_content():
    d = load()
    values = page_values(d)
    contents = lambda page: pages.contents_block(os.path.join(HERE, page))
    return pages.restrict(HERE, {"README.md": (dict(nav=pages.nav_block(HERE, "README.md")), values), "APPENDIX.md": (dict(nav=pages.nav_block(HERE, "APPENDIX.md"), contents=contents("APPENDIX.md")), values),
                                 "VALIDATION.md": (dict(nav=pages.nav_block(HERE, "VALIDATION.md"), contents=contents("VALIDATION.md")), values)})


FIGURES = {"uses": (uses_figure, ("release", "sensing", "storage", "after")), "release": (release_figure, ("release",)), "sensing": (sensing_figure, ("sensing",)), "merit": (merit_figure, ("merit", "equal"))}

if __name__ == "__main__":
    d = load()
    for name, (draw, needs) in FIGURES.items():
        if (not sys.argv[1:] or name in sys.argv[1:]) and all(k in d for k in needs):
            draw(d)
    if not sys.argv[1:]:
        pages.sync_all(HERE, page_content())
