"""The figures of chapter 20 and the generated parts of its pages, all from the files in results/ that run.py writes:

    python plots.py

Fig. 20.1 (images/fig1_paths.png): the paths of atoms from the molasses into the core, and the energies that they carry there against the height at which they started.
Fig. 20.2 (images/fig2_conditions.png): the temperatures in the core and the number of atoms against the height and the temperature of the molasses and the power of the lattice.
Fig. 20.3 (images/fig3_stray.png): four motions of the lattice, and what arrives in the core against the power that a stray reflection of one beam returns.
Fig. 20.4 (images/fig4_clouds.png): the cooling of the atoms carried, beside that of the thermal cloud of the other chapters.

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
from scipy.ndimage import gaussian_filter1d                        # noqa: E402
from matplotlib.lines import Line2D                                # noqa: E402
import config                                                      # noqa: E402
from core import cloud, curves, figures, optimize as O, pages, style, transport as TP, trap          # noqa: E402
import run                                                         # noqa: E402

CHAPTER = 20
IMAGES = os.path.join(HERE, "images")
RESULTS = run.RESULTS
ROOT = os.path.dirname(HERE)
NAMES = {"D2 tone": "D2 line, clock pair, second EOM tone", "D1": "D1 line, clock pair, no pump", "D1 stretched": "D1 line, stretched pair", "D2 stretched": "D2 line, stretched pair"}
LOOK = {"D2 tone": dict(color=style.COLOR["D2 line"], marker="s", mfc="white", ls=style.DASHED), "D1": dict(color=style.INK, marker="D", mfc="white", ls=style.DASHED),
        "D1 stretched": dict(color=style.OKABE_ITO["vermilion"], marker="o"), "D2 stretched": dict(color=style.COLOR["D2 line"], marker="s")}
RADIAL, AXIAL = style.COLOR["lattice light"], style.OKABE_ITO["blue"]
minus = lambda text: str(text).replace("-", "−")


def load(*names):
    return {n: O.load(RESULTS, n + ".json") for n in names if os.path.exists(os.path.join(RESULTS, n + ".json"))}


def decimals(ax, *values):
    ax.set_yscale("log")
    ax.yaxis.set_major_locator(style.plt.FixedLocator(values))
    ax.yaxis.set_major_formatter(style.plt.FixedFormatter(["%g" % v for v in values]))
    ax.yaxis.set_minor_formatter(style.plt.NullFormatter())


def binned(z, values, edges):
    """the mean of values with its standard error in each interval of z that holds at least ten atoms"""
    rows = []
    for a, b in zip(edges[:-1], edges[1:]):
        q = values[(z >= a) & (z < b)]
        if len(q) >= 10:
            rows.append((0.5 * (a + b), q.mean(), q.std() / np.sqrt(len(q))))
    return np.array(rows).T


# the figures ---------------------------------------------------------------------------------------------------------------------------------
def paths_figure(d):
    fig, axs = style.figure("two", 7.0, ncols=2, width_ratios=(1.35, 1))
    fig.subplots_adjust(left=0.075, right=0.985, bottom=0.16, top=0.90, wspace=0.27)
    ax, bx = axs
    q, z = d["paths"], np.linspace(-2.5, 10.5, 400)
    w = np.where(z > 0, TP.W0 * np.sqrt(1 + (np.maximum(z, 0) * 1e3 / TP.ZR) ** 2), TP.W0)
    ax.fill_between(z, -w, w, color=style.COLOR["lattice light"], alpha=0.13, lw=0)
    wall = cloud.wall_radius_um()
    for side in (-1, 1):
        ax.fill_between([-2.5, 0], [side * wall] * 2, [side * 158.0] * 2, color="#c9ced6", lw=0)
    for k, (h, r, ok) in enumerate(zip(q["height_um"], q["radius_um"], q["carried"])):
        h, r, side = np.array(h) / 1e3, np.array(r), 1 if k % 2 else -1
        if not ok:                                                 # the path of a lost atom ends on the face of the fiber or where it leaves the lattice
            out = np.nonzero((r > 190) | ((h < 0) & (r > wall)))[0]
            h, r = (h[:out[0]], r[:out[0]]) if len(out) else (h, r)
        ax.plot(h, side * r, color=style.INK if ok else style.COLOR["lattice light"], lw=0.55, alpha=0.75)
    ax.set(xlim=(-2.5, 10.2), ylim=(-190, 190), xlabel="height above the fiber tip (mm)", ylabel="distance from the axis (µm)", xticks=(-2, 0, 2, 4, 6, 8, 10))
    ax.invert_xaxis()
    ax.text(-1.25, 100, "fiber", ha="center", va="center", fontsize=style.TICK_PT)
    if not all(q["carried"]):
        ax.legend(handles=[Line2D([], [], color=style.INK, lw=1.0, label="carried into the core"), Line2D([], [], color=style.COLOR["lattice light"], lw=1.0, label="lost")], loc="upper left",
                  frameon=False, fontsize=style.TEXT_MIN_PT, handlelength=1.6)
    ax.text(9.9, 172, "lattice beams", ha="left", va="center", fontsize=style.TICK_PT, color=style.COLOR["lattice light"])
    each = d["cases"]["rows"][0]["each"]
    h, edges = np.array(each["height_um"]) / 1e3, np.arange(3.5, 10.6, 1.0)
    for key, color, marker, power, label in (("kinetic", RADIAL, "o", 2, "radial"), ("axial", AXIAL, "s", 1, "axial")):
        x, y, e = binned(h, np.array(each[key]), edges)
        bx.errorbar(x, y, yerr=e, color=color, marker=marker, ms=4.2, lw=1.2, elinewidth=0.8, label=label)
        t = np.linspace(3.5, 10, 60)
        grow = 1 + (t * 1e3 / TP.ZR) ** 2
        ld = trap.loading()
        base = ld["T_radial_mode_uK"] / ld["compression"] ** 2 if key == "kinetic" else ld["T_axial_mode_uK"] / ld["compression"]
        bx.plot(t, base * grow ** (power / 2), color=color, lw=0.9, ls=style.DASHED)
    decimals(bx, 10, 20, 50, 100, 200, 500)
    bx.set(xlim=(3.4, 10.1), ylim=(6, 500), xlabel="height at the start (mm)", ylabel="temperature in the core (µK)")
    handles, labels = bx.get_legend_handles_labels()
    bx.legend(handles + [Line2D([], [], color=style.MUTED, lw=0.9, ls=style.DASHED)], labels + ["every atom kept, adiabatic"], loc="upper left", frameon=False, fontsize=style.TEXT_MIN_PT, handlelength=1.8)
    for a, letter, at in ((ax, "a", -0.10), (bx, "b", -0.15)):
        style.panel(a, letter, x=at, y=1.03)
    figures.save(fig, IMAGES, "fig1_paths", [])


SCANS = (("height", "height of the molasses (mm)"), ("temperature", "temperature of the molasses (µK)"), ("power", "power of each lattice beam (W)"))


def scan(d, key, loading="lattice"):
    """the cases of one condition with one loading, with the design among them"""
    rows, design = d["cases"]["rows"], dict(d["cases"]["design"], loading=loading)
    return sorted((r for r in rows if all(r[k] == design[k] for k in design if k != key)), key=lambda r: r[key])


def conditions_figure(d):
    fig, axs = style.figure("two", 9.8, nrows=2, ncols=3, sharey="row", sharex="col")
    fig.subplots_adjust(left=0.085, right=0.99, bottom=0.11, top=0.905, wspace=0.08, hspace=0.20)
    design = d["cases"]["design"]
    for k, (key, label) in enumerate(SCANS):
        ax, bx = axs[:, k]
        for loading, look in (("lattice", dict(ls="-", lw=1.3)), ("sites", dict(ls=style.DASHED, lw=0.9, mfc="white"))):
            rows = scan(d, key, loading)
            x = [r[key] for r in rows]
            for name, color, marker in (("T_radial_uK", RADIAL, "o"), ("T_axial_uK", AXIAL, "s")):
                ax.plot(x, [r[name] for r in rows], color=color, marker=marker, ms=4.2, **look)
        ax.axhline(config.STARTS["default"][0], color=RADIAL, lw=style.FRAME_PT, ls=":")
        ax.axhline(config.STARTS["default"][1], color=AXIAL, lw=style.FRAME_PT, ls=":")
        rows = scan(d, key)
        bx.plot(x, [1e6 * r["captured"] * r["carried"] for r in rows], color=style.INK, marker="D", ms=4.0, lw=1.3)
        for a in (ax, bx):
            a.axvline(design[key], color=style.LIGHT, lw=style.FRAME_PT, zorder=0)
            if key != "height":
                a.set_xscale("log")
                a.xaxis.set_minor_formatter(style.plt.NullFormatter())
        bx.set_xticks(x, ["%g" % v for v in x])
        bx.set_xlabel(label)
        style.panel(ax, "abc"[k], x=-0.03, y=1.02)
        style.panel(bx, "def"[k], x=-0.03, y=1.02)
    decimals(axs[0, 0], 10, 20, 50, 100, 200, 500)
    axs[0, 0].set_ylim(7, 700)
    axs[0, 0].set_ylabel("temperature in the core (µK)")
    decimals(axs[1, 0], 300, 1000, 3000)
    axs[1, 0].set_ylim(250, 8000)
    axs[1, 0].set_ylabel("atoms in the core per 10⁶")
    line = lambda label, **kw: Line2D([], [], label=label, **kw)
    fig.legend(handles=[line("radial", color=RADIAL, marker="o", ms=4.2, lw=1.3), line("axial", color=AXIAL, marker="s", ms=4.2, lw=1.3), line("cooled in every direction", color=style.INK, lw=1.3),
                        line("cooled along the lattice alone", color=style.INK, lw=0.9, ls=style.DASHED), line("start of the other chapters", color=style.INK, lw=style.FRAME_PT, ls=":")],
               loc="upper center", ncol=5, frameon=False, fontsize=style.TEXT_MIN_PT, handlelength=2.0, columnspacing=1.5)
    figures.save(fig, IMAGES, "fig2_conditions", [])


MOVED = {"slow": dict(color=style.OKABE_ITO["blue"], ls=style.DASHED, marker="s"), "design": dict(color=style.OKABE_ITO["vermilion"], ls=(0, (1, 1.2)), marker="^"), "smooth": dict(color=style.OKABE_ITO["reddish_purple"], ls=(0, (5, 1.5, 1, 1.5)), marker="D"), "fast": dict(color=style.OKABE_ITO["bluish_green"], ls="-", marker="o")}
SAID = {"slow": "5.3 cm/s, 246 ms", "design": "1 m/s, slow stop, 23 ms", "smooth": "one smooth curve, 24 ms", "fast": "0.7 m/s, fast stop, 24 ms"}


def path_of(name, count=2000):
    """a motion of the lattice as the height (mm) of the middle of the cloud, the difference of the frequencies of the two beams and the axial frequency of a site there (kHz)"""
    s, end = run.motion(name)
    t = np.linspace(0.0, end, count)
    z = 1e3 * run.DESIGN["height"] + np.array([s(x) for x in t])
    beat = 2 * np.abs(np.gradient(z, t)) / (config.TRAP_WAVELENGTH_NM * 1e-3) * 1e3
    return 1e-3 * z, beat, trap.axial_frequency_kHz() * np.sqrt(TP.depth(np.zeros(count), z)[0] / trap.depth_uK())


def stray_figure(d):
    fig, axs = style.figure("two", 6.2, ncols=3)
    ax, bx, cx = axs
    for q, (x0, w) in zip(axs, ((0.080, 0.345), (0.505, 0.195), (0.795, 0.195))):
        q.set_position([x0, 0.18, w, 0.66])
    z, _, nu = path_of("fast")
    ax.fill_between(z, nu, 2 * nu, color=style.LIGHT, alpha=0.55, lw=0, zorder=0)
    ax.text(-3.0, 1.42 * trap.axial_frequency_kHz(), "axial frequency\nto its double", ha="center", va="center", fontsize=style.TEXT_MIN_PT, color=style.MUTED, linespacing=1.0)
    for name, look in MOVED.items():
        z, beat, _ = path_of(name)
        ax.plot([z[0], *z, z[-1]], [1.0, *np.maximum(beat, 1.0), 1.0], color=look["color"], ls=look["ls"], lw=1.6, label=SAID[name])
    ax.axvline(0.0, color=style.MUTED, lw=style.FRAME_PT)
    for x, side, said in ((-0.35, "left", "in the fiber"), (0.35, "right", "above the tip")):
        ax.text(x, 14, said, ha=side, va="bottom", fontsize=style.TEXT_MIN_PT, color=style.MUTED)
    ax.set(xlim=(7.4, -6.4), ylim=(10, 3000), xticks=(6, 4, 2, 0, -2, -4, -6), xlabel="height of the cloud (mm)", ylabel="frequency difference (kHz)")
    decimals(ax, 10, 100, 1000)
    for a in (bx, cx):
        a.set_xscale("log")
    decimals(bx, 1, 2, 5, 10, 20)
    zero = 0.35 * run.REFLECTED[1]                                 # the place of the case without a reflection on the logarithmic axis
    for name, look in MOVED.items():
        rows = sorted((r for r in d["stray"]["rows"] if r["motion"] == name and not r["lowered"]), key=lambda r: r["reflected"])
        x, n, sem, kept = (np.array([r[k] for r in rows]) for k in ("reflected", "n", "sem", "carried"))
        off = np.sqrt(np.maximum(kept * (1 - kept), 1e-3) / d["stray"]["atoms"])
        for a, y, e, shape in ((bx, n, sem, "rising"), (cx, 100 * kept, 100 * off, "falling")):
            curves.draw(a, x[1:], y[1:], e[1:], shape=shape, ms=3.8, lw=1.4, **look)
            a.errorbar([zero], y[:1], yerr=e[:1], color=look["color"], marker=look["marker"], ms=3.8, ls="none", elinewidth=0.8)
    for a in (bx, cx):
        a.set(xlim=(0.6 * zero, 1.6 * run.REFLECTED[-1]), xlabel="reflected power")
        a.xaxis.set_major_locator(style.plt.FixedLocator((zero, 1e-5, 1e-4, 1e-3)))
        a.xaxis.set_major_formatter(style.plt.FixedFormatter(("0", "10⁻⁵", "10⁻⁴", "10⁻³")))
        a.xaxis.set_minor_formatter(style.plt.NullFormatter())
    bx.set(ylim=(0.6, 20), ylabel="⟨n⟩ in the core")
    cx.set(ylim=(0, 104), ylabel="atoms in the core (%)")
    fig.legend(*ax.get_legend_handles_labels(), loc="upper center", ncol=4, frameon=False, fontsize=style.TEXT_MIN_PT, handlelength=2.6, columnspacing=1.6)
    for a, letter, at in zip(axs, "abc", (-0.10, -0.22, -0.22)):
        style.panel(a, letter, x=at, y=1.03)
    figures.save(fig, IMAGES, "fig3_stray", [])


def before():
    """the clouds of the other chapters from the thermal start at 200/30 uK (chapter 18)"""
    q = O.load(os.path.join(ROOT, "18_initial_temperature", "results"), "starts.json")["clouds"]
    return {n: next(r for r in rows if r["start"] == "default")["held"] for n, rows in q.items()}


def clouds_figure(d):
    fig, axs = style.figure("two", 6.4, ncols=3)
    ax, bx, cx = axs
    for q, (x0, w) in zip(axs, ((0.075, 0.255), (0.405, 0.235), (0.775, 0.215))):
        q.set_position([x0, 0.17, w, 0.60])
    each, U = d["cases"]["rows"][0]["each"], trap.depth_uK()
    E = np.array(each["radial"]) / U
    edges = np.linspace(0, 1.0, 101)
    h = np.histogram(E, bins=edges)[0] / len(E) / edges[1]
    h = gaussian_filter1d(np.concatenate([-h[::-1], h, -h[::-1]]), 6.0)[100:200]          # smooth over 0.06 of the depth, for a finite number of atoms, and zero at both ends
    ax.plot(np.concatenate([[0], 0.5 * (edges[1:] + edges[:-1]), [1]]), np.concatenate([[0], h, [0]]), color=style.INK, lw=1.3)
    e = np.linspace(0, 1.5, 400)                                   # the thermal distribution of all the atoms in the core: the density of states times the Boltzmann factor
    V, r = lambda x: 1 - trap.profile(x), np.linspace(0, cloud.wall_radius_um(), 2000)
    states = np.array([np.sum(r[V(r) < v]) for v in e])
    p = states * np.exp(-e * U / config.STARTS["default"][0])
    far = np.linspace(0, 8, 4000)
    norm = np.trapz(np.interp(far, e, states) * np.exp(-far * U / config.STARTS["default"][0]), far) if hasattr(np, "trapz") else np.trapezoid(np.interp(far, e, states) * np.exp(-far * U / config.STARTS["default"][0]), far)
    ax.plot(e, p / norm, color=style.MUTED, lw=1.1, ls=style.DASHED)
    ax.axvline(1.0, color=style.LIGHT, lw=style.FRAME_PT, zorder=0)
    ax.set(xlim=(0, 1.5), xticks=(0, 0.5, 1, 1.5), xlabel="radial energy / depth of the trap", ylabel="atoms per unit of energy")
    ax.set_ylim(bottom=0)
    old = before()
    for name, q in d["clouds"]["clouds"].items():
        bx.errorbar(np.array(q["times_us"]) / 1e3, q["n_t"], yerr=q["sem_t"], lw=1.2, ms=3.6, elinewidth=0.7, **LOOK[name])
    decimals(bx, 0.01, 0.1, 1)
    bx.set(xlabel="cooling time (ms)", ylabel="⟨n⟩ of the atoms carried", xticks=(0, 5, 10), xlim=(0, 10.4))
    for y, name in enumerate(d["clouds"]["clouds"]):
        a, b, color = old[name], d["clouds"]["clouds"][name], LOOK[name]["color"]
        cx.errorbar([a["n_window"]], [y + 0.13], xerr=[a["sem_window"]], color=color, marker="o", mfc="white", ls="none", ms=4.4, elinewidth=0.8)
        cx.errorbar([b["n_window"]], [y - 0.13], xerr=[b["sem_window"]], color=color, marker="o", ls="none", ms=4.4, elinewidth=0.8)
    figures.row_names(cx, range(len(d["clouds"]["clouds"])), [{"D2 tone": "D2, clock", "D1": "D1, clock", "D2 stretched": "D2, stretched", "D1 stretched": "D1, stretched"}[n] for n in d["clouds"]["clouds"]])
    cx.set(xscale="log", xlim=(0.006, 0.06), ylim=(len(d["clouds"]["clouds"]) - 0.5, -0.5), xlabel="⟨n⟩ from 7 to 10 ms")
    cx.xaxis.set_major_locator(style.plt.FixedLocator((0.01, 0.02, 0.05)))
    cx.xaxis.set_major_formatter(style.plt.FixedFormatter(["0.01", "0.02", "0.05"]))
    cx.xaxis.set_minor_formatter(style.plt.NullFormatter())
    fig.legend(handles=[Line2D([], [], color=style.INK, marker="o", ls="-", ms=4.4, lw=1.3, label="atoms carried from the molasses"),
                        Line2D([], [], color=style.MUTED, marker="o", mfc="white", ls=style.DASHED, ms=4.4, lw=1.1, label="thermal cloud at 200/30 µK")], loc="upper left", bbox_to_anchor=(0.075, 1.0), ncol=1,
               frameon=False, fontsize=style.TEXT_MIN_PT, handlelength=2.2)
    fig.legend(handles=[Line2D([], [], lw=1.2, ms=3.6, label=NAMES[n], **LOOK[n]) for n in d["clouds"]["clouds"]], loc="upper right", bbox_to_anchor=(0.995, 1.0), ncol=2, frameon=False,
               fontsize=style.TEXT_MIN_PT, handlelength=2.2, columnspacing=1.4)
    for a, letter in zip(axs, "abc"):
        style.panel(a, letter, x=-0.14, y=1.03)
    figures.save(fig, IMAGES, "fig4_clouds", [])


FIGURES = {"fig1_paths": (paths_figure, ("paths", "cases")), "fig2_conditions": (conditions_figure, ("cases",)), "fig3_stray": (stray_figure, ("stray",)), "fig4_clouds": (clouds_figure, ("cases", "clouds"))}


# the numbers of the pages ---------------------------------------------------------------------------------------------------------------------
TAG = {"D2 tone": "d2_tone", "D1": "d1", "D1 stretched": "d1_stretched", "D2 stretched": "d2_stretched"}
two = pages.two_figures


def page_values(d):
    """the numbers that the pages quote"""
    rows, design = d["cases"]["rows"], d["cases"]["design"]
    q = rows[0]
    at = lambda **change: next(r for r in rows if all(r[k] == dict(design, **change)[k] for k in design))
    whole = lambda x: "%.0f" % x
    sites, late, low = at(loading="sites"), at(loading="late"), at(height=4.0)
    ld, G = trap.loading(), 2 * trap.core_radius_um() ** 2 * float(trap.j1(trap.U01)) ** 2 / TP.W0 ** 2
    grow = np.sqrt(1 + ((low["height"] * 1e3) ** 2 + d["cases"]["sigma_um"] ** 2) / TP.ZR ** 2)              # the beam radius over the waist, rms over the heights of the molasses
    law_r = low["start_radial_uK"] * grow ** 2 * ld["T_radial_mode_uK"] / ld["T_radial_uK"]
    law_z = low["start_axial_uK"] * grow * ld["T_axial_mode_uK"] / ld["T_axial_uK"]
    v = dict(height="%g" % design["height"], T_mol="%g" % design["temperature"], sigma="%.1f" % (1e-3 * d["cases"]["sigma_um"]), acceleration="%g" % design["acceleration"], time=whole(q["time_ms"]),
             T_r=whole(q["T_radial_uK"]), T_z=whole(q["T_axial_uK"]), captured="%.1f" % (1e3 * q["captured"]), core="%.1f" % (1e3 * q["captured"] * q["carried"]), carried_100=whole(100 * q["carried"]),
             carried_1000=whole(100 * at(acceleration=1000.0)["carried"]), followed=whole(100 * q["followed"]), sites_T_r=whole(sites["T_radial_uK"]), sites_T_z=whole(sites["T_axial_uK"]),
             late_T_r=whole(late["T_radial_uK"]), late_T_z=whole(late["T_axial_uK"]), low_height="%g" % low["height"], low_T_r=whole(low["T_radial_uK"]), count="{:,}".format(run.COUNT),
             steps="%d" % TP.STEPS_PER_PERIOD, adiabatic_r=whole(100 * abs(low["T_radial_uK"] / law_r - 1)), adiabatic_z=whole(100 * abs(low["T_axial_uK"] / law_z - 1)), entry="%.1f" % (100 * (G - 1)),
             hot_T_r=whole(at(temperature=16.0)["T_radial_uK"]), hot_number="%.1f" % (at(temperature=16.0)["captured"] / q["captured"]), strong_T_r=whole(at(power=2.0)["T_radial_uK"]),
             strong_number="%.1f" % (at(power=2.0)["captured"] * at(power=2.0)["carried"] / q["captured"] / q["carried"]), weak_T_r=whole(at(power=0.25)["T_radial_uK"]), depth_load=whole(ld["depth_uK"]),
             thermal_followed=whole(100 * cloud.left_out("default")["kept"]), carried_1e4=whole(100 * at(acceleration=1e4)["carried"]), start_r="%.1f" % q["start_radial_uK"],
             start_z="%.1f" % q["start_axial_uK"], grow_load="%.1f" % np.sqrt(1 + (1e3 * design["height"] / TP.ZR) ** 2), law_r=whole(ld["T_radial_uK"]), law_z=whole(ld["T_axial_uK"]))
    if at(acceleration=1e4)["carried"] > 0.03 or max(abs(at(speed=s)["T_radial_uK"] / q["T_radial_uK"] - 1) for s in run.SCANS["speed"]) > 0.1:
        raise ValueError("the page states that a lattice of two perfect beams may move at any speed and that 1e4 m/s^2 loses the atoms")
    if "stray" in d:
        shaken = lambda name, R, lowered=False: next(r for r in d["stray"]["rows"] if (r["motion"], r["reflected"], r["lowered"]) == (name, R, lowered))
        for name in run.MOTIONS:
            for word, R in (("still", 0.0), ("weak", 1e-4), ("strong", 1e-3)):
                r = shaken(name, R)
                v.update({"%s_%s_carried" % (word, name): whole(100 * r["carried"]), "%s_%s_n" % (word, name): "%.1f" % r["n"], "%s_%s_T" % (word, name): "%.0f" % (10 * round(r["T_radial_uK"] / 10))})
            v["ms_" + name] = whole(shaken(name, 0.0)["time_ms"])
        z, beat, nu = path_of("slow")
        r = shaken("fast", 0.0, True)
        v["stop_periods"] = "%.0f" % (1e-3 * run.MOTIONS["fast"]["stop_us"] * trap.axial_frequency_kHz())
        v.update(meets="%.0f" % z[int(np.argmin(abs(nu - beat[len(beat) // 2])))], beat_slow=whole(beat[len(beat) // 2]), beat_fast="%.2f" % (1e-3 * path_of("fast")[1].max()), shaken="{:,}".format(d["stray"]["atoms"]),
                 lowered_more="%.1f" % (r["captured"] * r["carried"] / shaken("fast", 0.0)["captured"] / shaken("fast", 0.0)["carried"]), lowered_T="%.0f" % (10 * round(r["T_radial_uK"] / 10)), lowered_n="%.1f" % r["n"])
    if "clouds" in d:
        old = before()
        v.update(atoms="{:,}".format(d["clouds"]["atoms"]), n_start="%.1f" % d["clouds"]["n_start"])
        for name, r in d["clouds"]["clouds"].items():
            t = TAG[name]
            v.update({"n_" + t: two(r["n_window"]), "old_" + t: two(old[name]["n_window"]), "lost_" + t: "%.1f" % (100 * r["lost_10ms"]),
                      "ground_" + t: whole(100 * q["carried"] * (1 - r["lost_10ms"]) * r["P0"]), "n3_" + t: two(float(np.interp(3e3, r["times_us"], r["n_t"])))})
    return v


def cases_block(d):
    """Table 20.1: every case of the loading in which the molasses cools the atoms in every direction, and the two other loadings of the design"""
    design, rows = d["cases"]["design"], d["cases"]["rows"]
    text = dict(speed="speed %g m/s", acceleration="acceleration %s m/s²", power="%g W per beam", height="molasses at %g mm", temperature="molasses at %g µK")
    loading = dict(sites="cooled along the lattice alone", late="lattice after the molasses")
    out = ["| Condition | Captured (10⁻³) | Carried (%) | Across the fiber (µK) | Along the fiber (µK) |", "|---|---|---|---|---|"]
    for q in rows:
        change = {k: q[k] for k in design if q[k] != design[k]}
        if len(change) > 1:
            continue
        name = "design" if not change else next(loading[v] if k == "loading" else text[k] % ("{:,g}".format(v) if k == "acceleration" else v) for k, v in change.items())
        out.append("| %s | %.1f | %.0f | %.0f | %.0f |" % (name, 1e3 * q["captured"], 100 * q["carried"], q["T_radial_uK"], q["T_axial_uK"]))
    return "\n".join(out)


def page_content():
    d = load("cases", "stray", "paths", "clouds")
    values = page_values(d)
    contents = lambda page: pages.contents_block(os.path.join(HERE, page))
    return pages.restrict(HERE, {"README.md": (dict(nav=pages.nav_block(HERE, "README.md")), values),
                                 "APPENDIX.md": (dict(nav=pages.nav_block(HERE, "APPENDIX.md"), cases=cases_block(d)), values),
                                 "VALIDATION.md": (dict(nav=pages.nav_block(HERE, "VALIDATION.md"), contents=contents("VALIDATION.md")), values)})


if __name__ == "__main__":
    d = load("cases", "stray", "paths", "clouds")
    for name, (draw, needs) in FIGURES.items():
        if (not sys.argv[1:] or name in sys.argv[1:]) and all(k in d for k in needs):
            draw(d)
    if not sys.argv[1:]:
        pages.sync_all(HERE, page_content())
