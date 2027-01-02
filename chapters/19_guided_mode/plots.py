"""The figures of chapter 19 and the generated parts of its pages, all from the files in results/ that run.py writes:

    python plots.py

Fig. 19.1 (images/fig1_modes.png): the depth of the lattice along the fiber with the light of two modes, and the photographed profile beside it.
Fig. 19.2 (images/fig2_shares.png): <n> of four clouds against the share of the LP02 mode, in the lattice, in the cooling light and in both.
Fig. 19.3 (images/fig3_clouds.png): the configurations of chapter 14 on both lines in one mode, in two modes, and in two modes with the settings optimized for them.
Fig. 19.4 (images/fig4_test.png): what shows the second mode in the laboratory, the spread of the axial frequency, and the share that a launched beam gives.
Fig. 19.5 (images/fig5_launch.png): two configurations against the sum of the phases of the two cooling beams for several shares of the LP02 mode, and in the light of Gaussian beams against the length of the fiber.

The numbers that the pages quote are page_values(), written into their markers by core.pages.sync_all.
"""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads, so that a redraw is byte-identical
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import json
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, HERE)
import numpy as np                                                 # noqa: E402
from matplotlib.lines import Line2D                                # noqa: E402
from scipy.ndimage import gaussian_filter1d                        # noqa: E402
from scipy.optimize import minimize_scalar                         # noqa: E402
from core import cloud, constants as k, figures, modes as M, narrow, optima as OPT, optimize as O, pages, style, trap          # noqa: E402
import run                                                         # noqa: E402

CHAPTER = 19
IMAGES = os.path.join(HERE, "images")
RESULTS = run.RESULTS
NAMES = {"D2 tone": "D2 line, clock pair, second EOM tone", "D1": "D1 line, clock pair, no pump", "D1 stretched": "D1 line, stretched pair", "D2 stretched": "D2 line, stretched pair"}
LOOK = {"D2 tone": dict(color=style.COLOR["D2 line"], marker="s", mfc="white", ls=style.DASHED), "D1": dict(color=style.INK, marker="D", mfc="white", ls=style.DASHED),
        "D1 stretched": dict(color=style.OKABE_ITO["vermilion"], marker="o"), "D2 stretched": dict(color=style.COLOR["D2 line"], marker="s")}
PHOTOGRAPHS = {"6.5 W": "6.5W__20", "10 W": "10W__3"}
DESIGN = "D2 clock, EOM"                                           # the design to build now
minus = lambda text: str(text).replace("-", "−")


def load(*names):
    """the results of these stages. In one mode the clouds are those of chapters 14, 33 and 34. For the two pairs of the D2 line with one EOM those in light searched
    for one percent in LP02 come from chapter 24, and that of the clock pair in the light for one mode from tools/cloud_cases.py. One case then has one value on every page"""
    d = {n: O.load(RESULTS, n + ".json") for n in names if os.path.exists(os.path.join(RESULTS, n + ".json"))}
    if "optimized" in d:
        there = lambda chapter, name: O.load(os.path.join(os.path.dirname(HERE), chapter, "results"), name)
        plain = lambda rows: next(r for r in rows if r.get("extinction_dB") is None and not r.get("partners"))
        again = [(r["name"], "one", r) for r in there("14_polarization", "equal.json")["rows"] if r["extinction_dB"] is None]
        again += [("D1 clock, toned", "one", plain(there("34_cooling_channels", "toned.json")["87"]["rows"])), ("D1 stretched, toned", "one", plain(there("33_aom_light", "vapors.json")["87"]["D1 stretched"]["rows"]))]
        again += [(name, "searched", there("24_tolerances", "single.json")["clouds"]["87 " + name]["LP02 1 percent"]) for name in (DESIGN, "D2 stretched, EOM")]
        again += [(DESIGN, "held", next(r for r in O.load(os.path.join(os.path.dirname(os.path.dirname(HERE)), "images"), "cloud_cases.json")["rows"] if r["name"] == "1 percent in LP02")["lines"][DESIGN])]
        for name, key, row in again:
            if name in d["optimized"]["clouds"]:
                d["optimized"]["clouds"][name]["clouds"][key].update({k: row[k] for k in ("n_window", "sem_window", "lost_10ms", "P0") if k in row})
        for name, q in O.load(RESULTS, "launches.json")["clouds"].items() if os.path.exists(os.path.join(RESULTS, "launches.json")) else ():
            d["optimized"]["clouds"][name]["clouds"]["worst"] = q["cloud"]
            d["optimized"]["clouds"][name]["returned_kHz"] = q["returned_kHz"]
    return d


def decimals(ax, *values):
    """a logarithmic axis of <n> with the values given as its labels"""
    ax.set_yscale("log")
    ax.yaxis.set_major_locator(style.plt.FixedLocator(values))
    ax.yaxis.set_major_formatter(style.plt.FixedFormatter(["%g" % v for v in values]))
    ax.yaxis.set_minor_formatter(style.plt.NullFormatter())


# the figures ---------------------------------------------------------------------------------------------------------------------------------
def modes_figure(d):
    share, length = M.match(PHOTOGRAPHS["6.5 W"])[0], M.beat_length_mm(1064.0)
    fig, axs = style.figure("two", 6.4, ncols=3, width_ratios=(1.3, 1, 1))
    fig.subplots_adjust(left=0.07, right=0.985, bottom=0.175, top=0.90, wspace=0.36)
    ax, bx, cx = axs
    z, r = np.linspace(0, 2 * length, 361), np.linspace(-cloud.wall_radius_um(), cloud.wall_radius_um(), 241)
    depth = np.array([trap.depth_uK() * M.Two(share, np.pi + 2 * np.pi * v / length).profile(np.abs(r)) for v in z]).T
    ax.pcolormesh(z, r, depth, cmap="Reds", vmin=0, shading="gouraud", rasterized=True)
    lines = ax.contour(z, r, depth, levels=(100, 300, 500, 700), colors=style.INK, linewidths=0.6)
    ax.clabel(lines, fmt="%.0f", fontsize=style.TEXT_MIN_PT)
    ax.plot([0], [0], marker=">", ms=5, color=style.INK, clip_on=False, zorder=5)
    ax.set(xlabel="distance along the fiber (mm)", ylabel="distance from the axis (µm)", xticks=(0, 1, 2, 3, 4), yticks=(-20, -10, 0, 10, 20))
    x = np.linspace(0, cloud.wall_radius_um(), 200)
    bx.plot(x, M.photograph(PHOTOGRAPHS["6.5 W"]).profile(x), color=style.COLOR["lattice light"], lw=2.6, alpha=0.45, label="photograph")
    bx.plot(x, M.Two().profile(x), color=style.MUTED, lw=1.1, ls=(0, (1.2, 1.4)), label="LP$_{01}$ alone")
    bx.plot(x, M.Two(share, np.pi).profile(x), color=style.INK, lw=1.2, label="two modes")
    bx.plot(x, M.Two(share, 0.0).profile(x), color=style.INK, lw=1.2, ls=style.DASHED, label="1 mm further")
    bx.set(xlim=(0, cloud.wall_radius_um()), ylim=(0, 1.6), xlabel="distance from the axis (µm)", ylabel="intensity / LP$_{01}$ on the axis")
    bx.legend(loc="upper right", frameon=False, fontsize=style.TEXT_MIN_PT, handlelength=2.0)
    shares, phases = np.linspace(0.0, 0.06, 61), np.linspace(0.5 * np.pi, np.pi, 46)
    for (label, name), look in zip(PHOTOGRAPHS.items(), (dict(ls="-"), dict(ls=style.DASHED))):
        cx.plot(100 * shares, [100 * min(M.difference(s, f, name) for f in phases) for s in shares], color=style.COLOR["lattice light"], lw=1.4, label="at %s" % label, **look)
    cx.set(xlim=(0, 6), ylim=(0, 24), xlabel="power in LP$_{02}$ (%)", ylabel="rms difference (%)", xticks=(0, 2, 4, 6))
    cx.legend(loc="upper right", frameon=False, fontsize=style.TEXT_MIN_PT, handlelength=2.0)
    for a, letter, at in ((ax, "a", -0.10), (bx, "b", -0.20), (cx, "c", -0.20)):
        style.panel(a, letter, x=at, y=1.03)
    figures.save(fig, IMAGES, "fig1_modes", [])


def _points(q, where):
    """the shares in percent, with the pure light at the left end of a logarithmic axis, <n> and its error"""
    rows = [q["pure"]] + q[where]
    return [0.1] + [100 * r["share"] for r in q[where]], [r["n_window"] for r in rows], [r["sem_window"] for r in rows]


def shares_figure(d):
    fig, axs = style.figure("two", 6.6, ncols=3, sharey=True)
    fig.subplots_adjust(left=0.075, right=0.99, bottom=0.165, top=0.77, wspace=0.09)
    handles = {}
    for ax, where in zip(axs, run.WHERE):
        for name, q in d["shares"]["clouds"].items():
            x, n, e = _points(q, where)
            handles[name] = ax.errorbar(x, n, yerr=e, lw=1.2, ms=4.2, elinewidth=0.8, **LOOK[name])
        ax.set_xscale("log")
        ax.set_xticks([0.1] + [100 * s for s in run.SHARES], ["0"] + ["%g" % (100 * s) for s in run.SHARES])
        ax.xaxis.set_minor_formatter(style.plt.NullFormatter())
        ax.minorticks_off()
        ax.set(xlim=(0.075, 4.0), xlabel="power in LP$_{02}$ (%)")
        ax.set_title({"lattice": "in the lattice beams", "cooling light": "in the cooling light", "both": "in both"}[where], fontsize=style.LABEL_PT, pad=5)
    decimals(axs[0], 0.01, 0.02, 0.05, 0.1, 0.2, 0.5)
    axs[0].set(ylabel="⟨n⟩ from 7 to 10 ms")
    for ax, letter in zip(axs, "abc"):
        style.panel(ax, letter, x=-0.03, y=1.03)
    fig.legend(list(handles.values()), [NAMES[n] for n in handles], loc="upper center", ncol=2, frameon=False, fontsize=style.TICK_PT, columnspacing=1.8, handlelength=2.4)
    figures.save(fig, IMAGES, "fig2_shares", [])


CASES = (("one", "one mode", dict(marker="o", mfc="white")), ("held", "1 percent in LP$_{02}$, settings of one mode", dict(marker="D")),
         ("searched", "1 percent in LP$_{02}$, settings optimized for it", dict(marker="s")), ("worst", "the same at the least favorable launch", dict(marker="v")))
LIGHTS = {"D2 clock, EOM": "clock pair, one EOM", "D2 clock, AOMs": "clock pair, AOMs", "D2 stretched, EOM": "stretched pair, one EOM", "D2 stretched, AOMs": "stretched pair, AOMs",
          "D1 clock, EOM": "clock pair, one EOM", "D1 clock, laser": "clock pair, pump laser", "D1 clock, AOMs": "clock pair, AOMs", "D1 clock, toned": "clock pair, AOMs, shifting tone",
          "D1 stretched, EOM": "stretched pair, one EOM", "D1 stretched, AOMs": "stretched pair, AOMs", "D1 stretched, toned": "stretched pair, AOMs, shifting tone"}


def clouds_figure(d):
    """the configurations of chapter 14, (a) on the D2 line and (b) on the D1 line, in one mode and with one percent of every beam in LP02, in the light for one mode, in light searched for two, and in light searched for the least
    favorable launch of the two cooling beams"""
    fig, axs = style.figure("two", 8.6, ncols=2)
    fig.subplots_adjust(left=0.165, right=0.985, bottom=0.13, top=0.80, wspace=0.84)
    for ax, line, color in zip(axs, ("D2", "D1"), (style.COLOR["D2 line"], style.INK)):
        rows = [n for n in LIGHTS if n.startswith(line) and n in d["optimized"]["clouds"]]
        for y, name in enumerate(rows):
            for k, (case, _, look) in enumerate(CASES):
                q = d["optimized"]["clouds"][name]["clouds"][case]
                ax.errorbar([q["n_window"]], [y + 0.2 * (k - 1.5)], xerr=[q["sem_window"]], color=color, ls="none", ms=4.6, elinewidth=0.9, **look)
        figures.row_names(ax, range(len(rows)), [LIGHTS[n] for n in rows])
        ax.set(ylim=(len(rows) - 0.45, -0.55), xlabel="⟨n⟩ from 7 to 10 ms", xscale="log", xlim=(0.0033, 0.085))
        ax.xaxis.set_major_locator(style.plt.FixedLocator((0.005, 0.01, 0.02, 0.05)))
        ax.xaxis.set_major_formatter(style.plt.FixedFormatter(["0.005", "0.01", "0.02", "0.05"]))
        ax.xaxis.set_minor_formatter(style.plt.NullFormatter())
        ax.set_title("%s line" % line, fontsize=style.LABEL_PT, pad=5)
    for ax, letter in zip(axs, "ab"):
        style.panel(ax, letter, x=-0.03, y=1.03)
    fig.legend(handles=[Line2D([], [], color=style.MUTED, ls="none", ms=4.6, label=label, **look) for _, label, look in CASES], loc="upper center", ncol=2, frameon=False, fontsize=style.TICK_PT,
               columnspacing=1.8)
    figures.save(fig, IMAGES, "fig3_clouds", [])


def frequencies(share, each=8000, batches=48):
    """the axial frequency (kHz) of the atoms of the cloud, over the phases of the lattice"""
    out = []
    for k, (a, _) in enumerate(M.phases(batches)):
        light = M.Two(share, a)
        pos = M.sample(light, each, 16, (3, k))[0]
        out.append(trap.axial_frequency_kHz() * np.sqrt(light.profile(np.hypot(*pos.T))))
    return np.concatenate(out)


def test_figure(d):
    fig, axs = style.figure("two", 6.2, ncols=2)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.18, top=0.92, wspace=0.26)
    ax, bx = axs
    edges = np.linspace(50, 450, 201)
    for share, look in ((0.0, dict(color=style.MUTED, ls="-", lw=1.0)), (0.003, dict(color=style.OKABE_ITO["blue"], ls=style.DASHED, lw=1.2)), (0.01, dict(color=style.COLOR["lattice light"], ls="-", lw=1.4)),
                        (0.03, dict(color=style.INK, ls=(0, (1.2, 1.4)), lw=1.3))):
        f = frequencies(share)
        h, _ = np.histogram(f, bins=edges, density=True)
        middle, last = 0.5 * (edges[1:] + edges[:-1]), f.max()        # a site on the axis has the largest frequency, where the distribution ends at once
        inside = middle < last
        y = gaussian_filter1d(h[inside], 1.6, mode="nearest")
        ax.plot(np.append(middle[inside], [last, last]), 1e3 * np.append(y, [y[-1], 0.0]), label="LP$_{01}$ alone" if share == 0 else "%g percent in LP$_{02}$" % (100 * share), **look)
    ax.set(xlim=(50, 450), xlabel="axial frequency ω$_z$/2π (kHz)", ylabel="atoms per kHz (10⁻³)")
    ax.set_ylim(0, 16)
    ax.legend(loc="upper left", frameon=False, fontsize=style.TEXT_MIN_PT, handlelength=2.0)
    a = trap.core_radius_um()
    w = np.linspace(0.45, 1.0, 111) * a
    power = np.array([M.share_of_gaussian(v) for v in w])
    bx.plot(w, 100 * power[:, 1] / power.sum(axis=1), color=style.INK, lw=1.4)
    for (label, name), marker in zip(PHOTOGRAPHS.items(), "os"):
        s = 100 * M.match(name)[0]
        bx.axhline(s, color=style.COLOR["lattice light"], lw=0.9, ls=style.DASHED if marker == "s" else "-")
        bx.plot([], [], color=style.COLOR["lattice light"], lw=0.9, ls=style.DASHED if marker == "s" else "-", label="photograph at %s" % label)
    best = minimize_scalar(lambda v: -M.share_of_gaussian(v)[0], bounds=(0.4 * a, a), method="bounded").x
    bx.axvline(best, color=style.LIGHT, lw=style.FRAME_PT, zorder=0)
    bx.set(yscale="log", ylim=(0.01, 20), xlim=(w[0], w[-1]), xlabel="1/e² radius of the launched beam (µm)", ylabel="power in LP$_{02}$ (%)")
    bx.set_yticks([0.01, 0.1, 1, 10], ["0.01", "0.1", "1", "10"])
    bx.legend(loc="lower right", frameon=False, fontsize=style.TEXT_MIN_PT, handlelength=1.8)
    for q, letter in ((ax, "a"), (bx, "b")):
        style.panel(q, letter, x=-0.10, y=1.03)
    figures.save(fig, IMAGES, "fig4_test", [])


PAIRS = {"D2 clock, EOM": ("clock pair", style.OKABE_ITO["blue"], "s"), "D2 stretched, EOM": ("stretched pair", style.OKABE_ITO["vermilion"], "o")}


def launch_figure(d):
    """<n> of the two pairs of the D2 line in the light of one EOM, whose settings are those for one mode: (a) against the sum of the phases of the two cooling beams, and (b) for Gaussian beams against the length of the fiber"""
    fig, (ax, bx) = style.figure("two", 6.6, ncols=2, sharey=True)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.17, top=0.86, wspace=0.07)
    looks, equal = {0.002: ":", 0.01: "-", 0.03: style.DASHED}, {r["name"]: r["n_window"] for r in O.load(os.path.join(os.path.dirname(HERE), "14_polarization", "results"), "equal.json")["rows"] if r["extinction_dB"] is None}
    for name, (said, color, marker) in PAIRS.items():
        q = d["launch"]["clouds"].get(name)
        if q is None:
            continue
        for share in sorted({r["share"] for r in q["sums"]}):
            rows = sorted((r for r in q["sums"] if r["share"] == share), key=lambda r: r["sum_over_pi"])
            x, n, e = (np.array([r[k] for r in rows]) for k in ("sum_over_pi", "n_window", "sem_window"))
            x, n, e = np.append(x, x[0] + 2), np.append(n, n[0]), np.append(e, e[0])          # the sum 2 pi is the sum 0
            wave = lambda s: np.cos(np.pi * np.outer(s, np.arange(3)))          # the sums s and -s give the same pairs of profiles, so that ln <n> is even and has the period 2 pi
            fine = np.linspace(0, 2, 200)
            ax.plot(fine, np.exp(wave(fine) @ np.linalg.lstsq(wave(x[:-1]), np.log(n[:-1]), rcond=None)[0]), color=color, ls=looks[share], lw=1.2)
            ax.errorbar(x, n, yerr=np.minimum(e, 0.9 * n), ls="none", marker=marker, ms=4.4, color=color, mfc=color if share == 0.01 else "white", elinewidth=0.9, zorder=3)
        x, held = [r["length_mm"] for r in q["beams"]], [r["held"] for r in q["beams"]]
        bx.errorbar(x, [r["n_window"] for r in held], yerr=[r["sem_window"] for r in held], ls="none", marker=marker, ms=4.6, color=color, elinewidth=0.9, zorder=3)
        for a in (ax, bx):
            a.axhline(equal[name], color=color, lw=0.8, ls=style.DOTTED, zorder=1)
    ax.set(yscale="log", ylim=(0.004, 0.5), xlim=(-0.08, 2.08), xlabel="sum of the phases of the two cooling beams", ylabel="⟨n⟩ from 7 to 10 ms")
    ax.set_xticks([0, 0.5, 1, 1.5, 2], ["0", "π/2", "π", "3π/2", "2π"])
    decimals(ax, 0.005, 0.01, 0.02, 0.05, 0.1, 0.2, 0.5)
    bx.set(xlim=(99.6, 103.8), xlabel="length of the fiber (mm)")
    bx.set_xticks([100, 101, 102, 103])
    for a, letter in ((ax, "a"), (bx, "b")):
        style.panel(a, letter, x=-0.03, y=1.03)
    handles = [Line2D([], [], color=color, ls="none", marker=marker, ms=4.6, label=said) for said, color, marker in PAIRS.values()]
    handles += [Line2D([], [], color=style.INK, lw=1.2, ls=looks[s], label="%g percent" % (100 * s)) for s in sorted(looks)] + [Line2D([], [], color=style.MUTED, lw=0.8, ls=style.DOTTED, label="LP$_{01}$ alone")]
    fig.legend(handles=handles, loc="upper center", ncol=6, frameon=False, fontsize=style.TICK_PT, columnspacing=1.4, handlelength=2.0, handletextpad=0.5)
    figures.save(fig, IMAGES, "fig5_launch", [os.path.join(RESULTS, "launch.json")])


FIGURES = {"fig1_modes": (modes_figure, ()), "fig2_shares": (shares_figure, ("shares",)), "fig3_clouds": (clouds_figure, ("optimized", "launches")), "fig4_test": (test_figure, ()), "fig5_launch": (launch_figure, ("launch",)), "figV1_clouds": (lambda d: pure_figure(d), ("shares",))}


# the numbers and tables of the pages ------------------------------------------------------------------------------------------------------------
TAG = {"D2 tone": "d2_tone", "D1": "d1", "D1 stretched": "d1_stretched", "D2 stretched": "d2_stretched"}
two = pages.two_figures


def width_kHz(name, y):
    """the full width of the narrow resonance on the axis at the settings y, Gamma s / (Delta + 2 s) with s the light shift by the two tones of the pair"""
    t = narrow.terms(name, y)
    s = 1e-3 * t["own_kHz"]
    return 1e3 * (k.D1 if name.startswith("D1") else k.D2)["gamma_MHz"] * s / (t["Delta_MHz"] + 2 * s)


def page_values(d):
    """the numbers that the pages quote: those of the light, and for each cloud pure_, lat_, cool_ and both_ with the share in tenths of a percent, held, searched_ and photo_"""
    a, wz, U = trap.core_radius_um(), trap.axial_frequency_kHz(), trap.depth_uK()
    axis = lambda s, phase: float(M.Two(s, phase).profile(0.0))
    s65, rms, rms0 = M.match(PHOTOGRAPHS["6.5 W"])
    share = lambda w: (lambda q: q[1] / sum(q))(M.share_of_gaussian(w))
    best = minimize_scalar(lambda w: -M.share_of_gaussian(w)[0], bounds=(0.4 * a, a), method="bounded").x
    none = minimize_scalar(share, bounds=(best, 0.8 * a), method="bounded").x
    smaller = minimize_scalar(lambda w: abs(share(w) - s65), bounds=(0.5 * a, best), method="bounded").x
    r = np.linspace(0.0, 0.76 * a, 400)
    bend = max(np.ptp(np.unwrap(np.angle(M.Two(0.01, f).field(r)))) for f in np.linspace(0, np.pi, 91)) / (2 * np.pi / 1064.0)
    from scipy.special import jn_zeros, jv
    u11 = jn_zeros(1, 1)[0]
    c = np.sqrt(0.01 * 2 * jv(1, trap.U01) ** 2 / jv(2, u11) ** 2)                     # the amplitude of one percent in LP11 at the maximum of LP01
    shift = minimize_scalar(lambda x: -(jv(0, trap.U01 * x / a) + c * jv(1, u11 * x / a)) ** 2, bounds=(0, 0.5 * a), method="bounded").x
    other = np.deg2rad(130.0)                                      # a phase further from pi, at which the photograph takes more light in LP02
    s_other, rms_other, _ = M.match(PHOTOGRAPHS["6.5 W"], other)
    v = dict(loss_ratio="%.1f" % (M.U02 / trap.U01) ** 2, phase_other="%.0f" % np.rad2deg(other), share_other="%.1f" % (100 * s_other), rms_other="%.0f" % (100 * rms_other), share_65="%.2f" % (100 * s65), rms_65="%.0f" % (100 * rms), rms0_65="%.0f" % (100 * rms0), share_10="%.2f" % (100 * M.match(PHOTOGRAPHS["10 W"])[0]),
             beat_1064="%.1f" % M.beat_length_mm(1064.0), beat_780="%.1f" % M.beat_length_mm(780.24), lo_1="%.2f" % axis(0.01, np.pi), hi_1="%.2f" % axis(0.01, 0.0),
             depth_lo="%.0f" % (U * axis(s65, np.pi)), depth_hi="%.0f" % (U * axis(s65, 0.0)), depth_ratio="%.1f" % (axis(s65, 0.0) / axis(s65, np.pi)), wz="%.0f" % wz,
             wz_hi_1="%.0f" % (wz * np.sqrt(axis(0.01, 0.0))), waist_best="%.1f" % best, power_best="%.0f" % (100 * M.share_of_gaussian(best)[0]), share_best="%.1f" % (100 * share(best)),
             waist_none="%.1f" % none, power_none="%.0f" % (100 * M.share_of_gaussian(none)[0]), waist_photo="%.0f" % (100 * (1 - smaller / best)), bend="%.0f" % bend,
             x0="%.0f" % trap.gravity()["x0_nm"], shift_11="%.0f" % shift, kept_one="%.0f" % (100 * M.sample(M.Two(), 400, 16, (5,))[3]), count="{:,}".format(run.COUNT), batches="%d" % run.BATCHES)
    for name, q in d["shares"]["clouds"].items():
        t, base = TAG[name], q["pure"]
        v.update({"pure_" + t: two(base["n_window"]), "lost_pure_" + t: "%.1f" % (100 * base["lost_10ms"])})
        for where, tag in (("lattice", "lat"), ("cooling light", "cool"), ("both", "both")):
            for r in q[where]:
                k = "%s%g_%s" % (tag, 1000 * r["share"], t)
                v.update({k: two(r["n_window"]), "rise_" + k: "%.0f" % (100 * (r["n_window"] / base["n_window"] - 1)), "lost_" + k: "%.1f" % (100 * r["lost_10ms"])})
    three = [next(r for r in q["both"] if r["share"] == 0.03)["n_window"] / q["pure"]["n_window"] for q in d["shares"]["clouds"].values()]
    v.update(factor_lo="%.1f" % min(three), factor_hi="%.1f" % max(three))
    deep = next(r for r in d["shares"]["clouds"]["D2 stretched"]["lattice"] if r["share"] == 0.01)["by_phase"]            # the first phases, near zero, have the peaked light
    v.update(deep_d2_stretched=two(float(np.mean(deep[:run.BATCHES // 5]))), rest_d2_stretched=two(float(np.mean(deep[run.BATCHES // 5:]))))
    strong = O.load(os.path.join(os.path.dirname(HERE), "17_stretched_pair", "results"), "lattice.json")["pairs"]["D2 along"]
    v["strong_d2_stretched"] = two(next(r["held"]["n_window"] for r in strong if r["power_W"] == 1.0))
    for name, q in d.get("optimized", dict(clouds={}))["clouds"].items():          # the configurations of chapter 14 in one mode, with one percent in LP02 at the same settings, and with every setting searched for this light
        tag = "two_" + name.lower().replace(", ", "_").replace(" ", "_")
        v.update({"%s_%s" % (tag, key): two(q["clouds"][key]["n_window"]) for key in ("one", "held", "searched", "worst") if key in q["clouds"]})
    if "optimized" in d:                                           # the factor of <n> by this light in the light for one mode, the width of the narrow resonance on the axis in the light for one mode and for two, and what the search gains in the estimate
        clouds_ = d["optimized"]["clouds"]
        for line in ("D2", "D1"):
            rise = [q["clouds"]["held"]["n_window"] / q["clouds"]["one"]["n_window"] for name, q in clouds_.items() if name.startswith(line)]
            v.update({"held_%s_%s" % (line.lower(), end): "%.1f" % value for end, value in (("low", min(rise, default=0)), ("high", max(rise, default=0)))})
        both = {name: (width_kHz(name, q["y"]), width_kHz(name, q["y_two"])) for name, q in clouds_.items()}
        v.update({"returned_" + key: minus("%.0f" % clouds_[name]["returned_kHz"]) for key, name in (("d2", DESIGN), ("d1", "D1 clock, laser")) if "returned_kHz" in clouds_.get(name, {})})
        v.update({"width_laser_" + key: "%.0f" % w for key, w in zip(("one", "two"), both.get("D1 clock, laser", ()))}, width_d2_most="%.0f" % np.ceil(100 * max(abs(b / a - 1) for name, (a, b) in both.items() if name.startswith("D2"))))
        v.update({"two_rise_" + name.lower().replace(", ", "_").replace(" ", "_"): "%.0f" % (100 * (q["estimates"]["searched"] / q["estimates"]["one"] - 1)) for name, q in d["optimized"]["clouds"].items()})
        v["two_gain"] = "%.0f" % max(100 * (1 - q["estimates"]["searched"] / q["estimates"]["held"]) for name, q in d["optimized"]["clouds"].items() if name.startswith("D2"))
    for name, q in d.get("launch", dict(clouds={}))["clouds"].items():          # launch_ with the share of every beam in tenths of a percent and the lowest, the highest or the mean value over the sums, and beams_ over the lengths
        t = {"D2 clock, EOM": "clock", "D2 stretched, EOM": "stretched"}[name]
        cases = {"launch%g" % (1000 * s): [r["n_window"] for r in q["sums"] if r["share"] == s] for s in {r["share"] for r in q["sums"]}}
        cases.update(beams=[r["held"]["n_window"] for r in q["beams"]])
        for key, n in cases.items():
            v.update({"%s_%s_%s" % (key, t, end): pages.plain(value) for end, value in (("low", min(n)), ("high", max(n)), ("mean", float(np.mean(n))))})
    if "launch" in d:
        for r in O.load(os.path.join(os.path.dirname(HERE), "14_polarization", "results"), "equal.json")["rows"]:          # the same two pairs in LP01 alone
            if r["extinction_dB"] is None and r["name"] in d["launch"]["clouds"]:
                v["alone_" + ("clock" if "clock" in r["name"] else "stretched")] = pages.plain(r["n_window"])
        s = 100 * np.array(d["launch"]["shares"])
        v.update(beam_other="%.1f" % (100 - s[0]), beam_third=two(s[2]), beam_fourth=two(s[3]), beam_radius="%.1f" % d["launch"]["radius_um"])
    if "tones" in d:
        v.update(tone_all=pages.plain(d["tones"]["estimate"]["all"]), tone_repumper=pages.plain(d["tones"]["estimate"]["F = 2 repumper"]), tone_probe=pages.plain(d["tones"]["estimate"]["probe"]))
    if "lengths" in d:                                             # the estimates for the beams of the stage launch: in the five short fibers, and near 1 m and 1.5 m
        for key, n in (("near", [r["estimate"] for r in d["lengths"]["rows"] if r["length_mm"] < 500]), ("lengths", [r["estimate"] for r in d["lengths"]["rows"] if r["length_mm"] > 500])):
            v.update({key + "_low": pages.plain(min(n)), key + "_high": pages.plain(max(n))})
    wide = [w for w in np.linspace(best, 0.85 * a, 400) if share(w) < 0.002]          # the radii that give the LP02 mode less than 0.2 percent of the guided power
    v.update(waist_from="%.1f" % min(wide), waist_to="%.1f" % max(wide))
    return v


def settings_block(d):
    """Table 19.1: the settings of each configuration for one mode and those searched with one percent in the second mode"""
    rows = ["| Light | Δ/2π (MHz) | Ω_p/Ω_c | ε/2π (kHz) | δ_eff/2π (kHz) | B (G) |", "|---|---|---|---|---|---|"]
    for name, q in ((n, d["optimized"]["clouds"][n]) for n in LIGHTS if n in d["optimized"]["clouds"]):
        field = next(i for i, n in enumerate(OPT.box(name)[0]) if n.startswith(("B (", "field (")))
        for label, x in (("one mode", q["y"]), ("two modes", q["y_two"])):
            rows.append("| %s line, %s, %s | %.0f | %.3f | %s | %s | %s |" % (name[:2], LIGHTS[name], label, 10 ** x[0], 10 ** x[1], minus("%+.0f" % x[2]), minus("%+.0f" % x[3]), minus("%.1f" % x[field])))
    return "\n".join(rows)


def pure_figure(d):
    """the clouds in one mode beside those of their chapters"""
    root = os.path.dirname(HERE)
    sources = [os.path.join(root, *q) for q in (("13_second_drive", "results", "final.json"), ("17_stretched_pair", "results", "final.json"))]
    rows, pairs = O.load(os.path.dirname(sources[0]), "final.json")["lines"], O.load(os.path.dirname(sources[1]), "final.json")["pairs"]
    before = {"D2 tone": next(q for q in rows["D2"]["rows"] if q["name"] == "second tone on the EOM"), "D1": next(q for q in rows["D1"]["rows"] if q["name"] == "without the pump"),
              "D1 stretched": pairs["along"]["home"], "D2 stretched": pairs["D2 along"]["home"]}
    short = {"D2 tone": "D2 line, clock pair", "D1": "D1 line, clock pair", "D1 stretched": "D1 line, stretched pair", "D2 stretched": "D2 line, stretched pair"}
    value = lambda q: (q["n_window"], q["sem_window"])
    figures.agreement_figure([(short[n], value(q["pure"]), value(before[n])) for n, q in d["shares"]["clouds"].items()], IMAGES, [os.path.join(HERE, "results", "shares.json")] + sources, "figV1_clouds", xlim=(0.0, 0.032))


def page_content():
    d = load("shares", "optimized", "launch", "launches", "lengths", "tones")
    values = page_values(d)
    contents = lambda page: pages.contents_block(os.path.join(HERE, page))
    return pages.restrict(HERE, {"README.md": (dict(nav=pages.nav_block(HERE, "README.md")), values),
                                 "APPENDIX.md": (dict(nav=pages.nav_block(HERE, "APPENDIX.md"), settings=settings_block(d)), values),
                                 "VALIDATION.md": (dict(nav=pages.nav_block(HERE, "VALIDATION.md"), contents=contents("VALIDATION.md")), values)})


if __name__ == "__main__":
    d = load("shares", "optimized", "launch", "launches", "lengths", "tones")
    for name, (draw, needs) in FIGURES.items():
        if (not sys.argv[1:] or name in sys.argv[1:]) and all(k in d for k in needs):
            draw(d)
    if not sys.argv[1:]:
        pages.sync_all(HERE, page_content())
