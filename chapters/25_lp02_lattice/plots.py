"""The figures of chapter 25 and the generated parts of its pages, all from the files in results/ that run.py writes:

    python plots.py

Fig. 25.1 (images/fig1_modes.png): the lattice in the two modes, and the radius of the mode at 780 and 795 nm over that at 1064 nm.
Fig. 25.2 (images/fig2_light.png): <n> of four clouds against the radius of the mode of the cooling light.
Fig. 25.3 (images/fig3_rest.png): atoms at rest across the lobe of the LP02 mode, with the settings of the study and with the best ones for them.
Fig. 25.4 (images/fig4_clouds.png): the clouds in the LP01 lattice and in the lobe of the LP02 lattice.
Fig. 25.5 (images/fig5_launch.png): the light that a phase step sends into the LP02 mode, and the clouds with a part of the lattice left in the LP01 mode.

The numbers that the pages quote are page_values(), written into their markers by core.pages.sync_all.
"""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads, so that a redraw is byte-identical
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
from dataclasses import replace
from functools import lru_cache

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, HERE)
import numpy as np                                                 # noqa: E402
from matplotlib.lines import Line2D                                # noqa: E402
from scipy.integrate import trapezoid                              # noqa: E402
from scipy.optimize import brentq                                  # noqa: E402
from scipy.special import j0, j1, jn_zeros                         # noqa: E402
from core import cloud, clouds, constants as C, d1, dressed, figures, modes as M, optimize as O, overview, pages, style, threelevel, trap, tube          # noqa: E402
import run                                                         # noqa: E402

CHAPTER = 25
IMAGES = os.path.join(HERE, "images")
RESULTS = run.RESULTS
NAMES = {"D2 tone": "D2 line, clock pair, second EOM tone", "D1": "D1 line, clock pair, no pump", "D1 stretched": "D1 line, stretched pair", "D2 stretched": "D2 line, stretched pair"}
LOOK = {"D2 tone": dict(color=style.COLOR["D2 line"], marker="s", mfc="white", ls=style.DASHED), "D1": dict(color=style.INK, marker="D", mfc="white", ls=style.DASHED),
        "D1 stretched": dict(color=style.OKABE_ITO["vermilion"], marker="o"), "D2 stretched": dict(color=style.COLOR["D2 line"], marker="s")}
TAG = {"D2 tone": "d2_tone", "D1": "d1", "D1 stretched": "d1_stretched", "D2 stretched": "d2_stretched"}
LINES_UM = {"780 nm": 1e-3 * C.D2["wavelength_nm"], "795 nm": 1e-3 * C.D1["wavelength_nm"]}
LATTICE_UM, MOLASSES_MM = 1.064, 7.0                               # and the height of the molasses above the tip of the fiber (docs/APPARATUS.md)
two = pages.plain


def load(*names):
    return {n: O.load(RESULTS, n + ".json") for n in names if os.path.exists(os.path.join(RESULTS, n + ".json"))}


# the modes -----------------------------------------------------------------------------------------------------------------------------------
def ratio(wall_um, wavelength_um):
    """the radius of the LP01 mode at a wavelength over that at 1064 nm, Eq. (25.1)"""
    return tube.zero_um(cloud.wall_radius_um(), wall_um, wavelength_um) / tube.zero_um(cloud.wall_radius_um(), wall_um, LATTICE_UM)


def guided(wall_um, *wavelengths, most=1.0):
    """whether the wall is far from its resonances at every wavelength: |cot(phi)| at most `most`, the middle half of a transmission band for one"""
    return np.all([np.abs(1 / np.tan(tube.phase(wall_um, w))) <= most for w in wavelengths], axis=0)


@lru_cache(maxsize=None)
def spread(step=0.0005):
    """the least and the largest ratio() of both lines with every wavelength in the middle half of a transmission band, for walls up to 1.2 um"""
    walls = np.arange(0.15, 1.2, step)
    q = [ratio(walls[ok], w) for w in LINES_UM.values() for ok in (guided(walls, w, LATTICE_UM),)]
    return float(min(v.min() for v in q)), float(max(v.max() for v in q))


def shares(waist_um, step_um):
    """the power of a centered Gaussian beam of this 1/e^2 radius that enters the LP01 and the LP02 mode, with the light beyond step_um shifted by half a wave"""
    a = trap.core_radius_um()
    r = np.linspace(0.0, a, 8001)
    field = np.exp(-(r / waist_um) ** 2) * np.where(r < step_um, 1.0, -1.0)
    return tuple(float(trapezoid(field * j0(u * r / a) * r, r) ** 2 / (0.25 * waist_um ** 2 * trapezoid(j0(u * r / a) ** 2 * r, r))) for u in (trap.U01, M.U02))


@lru_cache(maxsize=None)
def step_radius(waist_um):
    """the radius of the phase step (um) for which a beam of this waist sends nothing into the LP01 mode"""
    a = trap.core_radius_um()
    r = np.linspace(0.0, a, 8001)
    inside = lambda x: trapezoid(np.exp(-(r / waist_um) ** 2) * np.where(r < x, 1.0, -1.0) * j0(trap.U01 * r / a) * r, r)
    return brentq(inside, 0.1 * a, 0.95 * a, xtol=1e-4)


def carved():
    """the largest share of the power of a Gaussian beam that a mask of amplitude and phase turns into the LP02 mode, over the waists of the beam"""
    a = trap.core_radius_um()
    r = np.linspace(0.0, a, 8001)
    e = j0(M.U02 * r / a) / np.sqrt(trapezoid(j0(M.U02 * r / a) ** 2 * r, r))
    keep = np.abs(e) > 1e-9
    return max(float(np.min(np.exp(-(r[keep] / w) ** 2) / np.abs(e[keep])) ** 2 / (0.25 * w ** 2)) for w in np.linspace(12, 30, 73))


def wrong_step(error, waist_um=run.WAIST_UM):
    """the light in LP01 over that in LP02 behind a phase step that differs from half a wave by this fraction"""
    a = trap.core_radius_um()
    r = np.linspace(0.0, a, 8001)
    f = np.exp(-(r / waist_um) ** 2) * np.where(r < step_radius(waist_um), 1.0, np.exp(1j * np.pi * (1 + error)))
    low, high = (abs(trapezoid(f * j0(u * r / a) * r, r)) ** 2 / trapezoid(j0(u * r / a) ** 2 * r, r) for u in (trap.U01, M.U02))
    return float(low / high)


def above_tip(z_mm, order):
    """the intensity on the axis at the distance z_mm from the end of the fiber over that of the LP01 mode at the tip, for light of the LP01 (order 1) or of the LP02 mode of the same power:
    the diffraction of the field of the mode"""
    a, k, z = trap.core_radius_um(), 2 * np.pi / LATTICE_UM, 1e3 * z_mm
    r = np.linspace(0.0, a, 20001)
    u, height = ((trap.U01, 1.0), (M.U02, run.BRIGHTER))[order - 1]
    return float(height * abs(k / z * trapezoid(j0(u * r / a) * np.exp(1j * k * r ** 2 / (2 * z)) * r, r)) ** 2)


# the figures ---------------------------------------------------------------------------------------------------------------------------------
def modes_figure(d):
    fig, (ax, bx) = style.figure("two", 6.8, ncols=2, width_ratios=(1, 1.15))
    fig.subplots_adjust(left=0.075, right=0.985, bottom=0.165, top=0.76, wspace=0.24)
    x = np.linspace(-cloud.wall_radius_um(), cloud.wall_radius_um(), 601)
    r = np.abs(x)
    ax.plot(x, M.Two(1.0).profile(r), color=style.COLOR["lattice light"], lw=1.7, label="lattice in LP$_{02}$")
    ax.plot(x, M.Two().profile(r), color=style.COLOR["lattice light"], lw=1.2, ls=style.DASHED, label="lattice in LP$_{01}$")
    ax.plot(x, M.Two().profile(r), color=style.COLOR["D2 line"], lw=1.4, ls=style.DOTTED, label="cooling light in LP$_{01}$")
    ax.set(xlim=(x[0], x[-1]), ylim=(0, 2.5), xticks=(-20, -10, 0, 10, 20), xlabel="distance from the axis (µm)", ylabel="intensity / LP$_{01}$ on the axis")
    fig.legend(*ax.get_legend_handles_labels(), loc="upper left", bbox_to_anchor=(0.06, 1.0), ncol=1, frameon=False, fontsize=style.TEXT_MIN_PT, handlelength=2.4)
    walls = np.arange(0.2, 1.0001, 0.0005)
    for (label, w), look in zip(LINES_UM.items(), (dict(color=style.COLOR["D2 line"], ls="-"), dict(color=style.INK, ls=style.DASHED))):
        y = np.where(guided(walls, w, LATTICE_UM, most=3.0), 100 * (ratio(walls, w) - 1), np.nan)
        bx.plot(1e3 * walls, y, lw=0.9, **look)
        bx.plot(1e3 * walls, np.where(guided(walls, w, LATTICE_UM), y, np.nan), lw=2.6, label="%s, both bands at their middle" % label, **dict(look, ls="-"))
    bx.axhline(0, color=style.LIGHT, lw=style.FRAME_PT, zorder=0)
    bx.set(xlim=(200, 1000), ylim=(-6, 6), xlabel="thickness of the glass wall (nm)", ylabel="change of the radius (%)")
    fig.legend(*bx.get_legend_handles_labels(), loc="upper left", bbox_to_anchor=(0.52, 1.0), frameon=False, fontsize=style.TEXT_MIN_PT, handlelength=1.6)
    for q, letter in ((ax, "a"), (bx, "b")):
        style.panel(q, letter, x=-0.09, y=1.05)
    figures.save(fig, IMAGES, "fig1_modes", [])


def light_figure(d):
    fig, ax = style.figure("one", 6.2)
    fig.subplots_adjust(left=0.155, right=0.97, bottom=0.18, top=0.83)
    lo, hi = spread()
    ax.axvspan(trap.MODE_RADIUS_UM * lo, trap.MODE_RADIUS_UM * hi, color=style.LIGHT, alpha=0.6, lw=0)
    for name, rows in d["light"]["clouds"].items():
        ax.errorbar([r["radius_um"] for r in rows], [r["n_window"] for r in rows], yerr=[r["sem_window"] for r in rows], lw=1.2, ms=4.2, elinewidth=0.8, label=NAMES[name], **LOOK[name])
    ax.set(xlabel="mode radius of the cooling light (µm)", ylabel="⟨n⟩ from 7 to 10 ms", yscale="log", ylim=(0.008, 0.2), xlim=(16.4, 27.6), xticks=(17, 19, 21, 23, 25, 27))
    ax.set_yticks([0.01, 0.02, 0.05, 0.1], ["0.01", "0.02", "0.05", "0.1"])
    ax.yaxis.set_minor_formatter(style.plt.NullFormatter())
    fig.legend(loc="upper center", ncol=1, frameon=False, fontsize=style.TEXT_MIN_PT, handlelength=2.4)
    figures.save(fig, IMAGES, "fig2_light", [os.path.join(RESULTS, "light.json")])


def offset(x, r_um, lattice, cooling=M.Two(), name="D2 tone"):
    """the offset of the narrow resonance from the red sideband (kHz) for an atom at the distance r_um from the axis, as core.cloud.local_resonance, with the cooling light of its own profile"""
    p = clouds.problem(name, True)
    with M.guided(lattice, cooling):
        s = p.settings(np.asarray(x, float))
        tones, probe, control = s.tones(p.model_at(s.B_G))
        site, amp = cloud.Site(p, r_um), np.sqrt(float(cooling.profile(r_um)))
        model = site.model(s)
        line = lambda g: model.S.transition_MHz(g, d1.E0)
        shift = dressed.narrow_shift(threelevel.TWO_PI * (tones[control].f_MHz - line(d1.G2)), s.Omega * amp)
        s1, s2 = d1.clock_shifts(model, [replace(t, rabi0_MHz=amp * t.rabi0_MHz) for t in tones], probe, control)
        bare = 1e3 * (tones[probe].f_MHz - tones[control].f_MHz - (line(d1.G1) - line(d1.G2)))
        return 1e3 / threelevel.TWO_PI * (shift - site.motion.wz - (s1 - s2)) - bare


def rest_figure(d):
    name = "D2 tone"
    q = d["lobe"]["clouds"][name]["depth"]
    fig, (ax, bx) = style.figure("two", 6.6, ncols=2)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.17, top=0.78, wspace=0.26)
    there, old = run.lobe(), clouds.design(name)
    red = style.COLOR["lattice light"]
    cases = (("LP$_{01}$, settings of the design", old, M.Two(), np.linspace(0, 19, 20), dict(color=style.MUTED, ls="-")), ("LP$_{02}$, settings of the design", old, there, np.linspace(0, 8.6, 18), dict(color=red, ls=style.DASHED)),
             ("LP$_{02}$, settings optimized", q["x"], there, np.linspace(0, 8.6, 18), dict(color=red, ls="-")))
    for label, x, lattice, r, look in cases:
        ax.plot(lattice.profile(r), [offset(x, v, lattice) for v in r], lw=1.5, label=label, **look)
    ax.axhline(0, color=style.LIGHT, lw=style.FRAME_PT, zorder=0)
    ax.set(xlim=(1.02, 0.08), ylim=(-60, 100), xlabel="depth of the site / depth on the axis", ylabel="offset of the resonance (kHz)")
    r = q["rest"]["r_um"]
    bx.plot(r, q["rest"]["n_before"], color=red, ls=style.DASHED, marker="o", mfc="white", ms=4.2, lw=1.2)
    bx.plot(r, q["rest"]["n"], color=red, marker="o", ms=4.2, lw=1.2)
    bx.set(yscale="log", ylim=(0.01, 3), xlim=(0, 9), xlabel="distance from the axis (µm)", ylabel="⟨n⟩ of atoms at rest")
    bx.set_yticks([0.01, 0.1, 1], ["0.01", "0.1", "1"])
    fig.legend(*ax.get_legend_handles_labels(), loc="upper center", ncol=2, frameon=False, fontsize=style.TICK_PT, columnspacing=1.8, handlelength=2.4)
    for a, letter in ((ax, "a"), (bx, "b")):
        style.panel(a, letter, x=-0.10, y=1.03)
    figures.save(fig, IMAGES, "fig3_rest", [os.path.join(RESULTS, "lobe.json")])


CASES = (("LP$_{01}$, 0.5 W per lattice beam", dict(marker="o", mfc="white")), ("LP$_{02}$, 0.21 W", dict(marker="D")), ("LP$_{02}$, 0.5 W", dict(marker="s")))


def in_modes(d, name):
    """the cloud of a design in the lattice of the study, for the stretched pairs that of chapter 22, and in the two lobes"""
    q = d["lobe"]["clouds"][name]
    if name in d["light"]["clouds"]:
        pure = next(r for r in d["light"]["clouds"][name] if r["radius_um"] == trap.MODE_RADIUS_UM)
    else:
        held = O.load(os.path.join(os.path.dirname(HERE), "22_trapping_wavelength", "results"), "held.json")["rows"]
        pure = next(r for r in held if r["wavelength_nm"] == 1064.0)["clouds"][name]
    return [pure, q["depth"]["cloud"], q["power"]["cloud"] if "power" in q else None]


def clouds_figure(d):
    rows = [(NAMES[n].replace(", clock pair, ", ", ").replace("second EOM tone", "design of chapter 13"), LOOK[n]["color"], in_modes(d, n)) for n in NAMES if n in d["lobe"]["clouds"]]
    if "later" in d:
        rows.insert(1, ("D2 line, clock pair, optimized alike", LOOK["D2 tone"]["color"], [d["later"]["study"]["cloud"], d["later"]["lobe"]["cloud"], None]))
    fig, axs = style.figure("two", 5.4, ncols=2, sharey=True, width_ratios=(1.35, 1))
    fig.subplots_adjust(left=0.235, right=0.985, bottom=0.21, top=0.76, wspace=0.08)
    for y, (_, color, found) in enumerate(rows):
        for k, (q, (_, look)) in enumerate(zip(found, CASES)):
            if q:
                at = y + 0.22 * (k - 1)
                axs[0].errorbar([q["n_window"]], [at], xerr=[q["sem_window"]], color=color, ls="none", ms=4.6, elinewidth=0.9, **look)
                axs[1].plot([100 * q["lost_10ms"]], [at], color=color, ls="none", ms=4.6, **look)
    figures.row_names(axs[0], range(len(rows)), [label for label, _, _ in rows])
    axs[0].set(ylim=(len(rows) - 0.45, -0.55), xlabel="⟨n⟩ from 7 to 10 ms", xscale="log")
    axs[0].xaxis.set_major_locator(style.plt.FixedLocator((0.003, 0.005, 0.01, 0.02, 0.05)))
    axs[0].xaxis.set_major_formatter(style.plt.FixedFormatter(["0.003", "0.005", "0.01", "0.02", "0.05"]))
    axs[0].xaxis.set_minor_formatter(style.plt.NullFormatter())
    axs[1].set(xlabel="atoms lost in 10 ms (%)")
    axs[1].set_xlim(left=-0.15)
    for ax, letter in zip(axs, "ab"):
        style.panel(ax, letter, x=-0.03, y=1.03)
    fig.legend(handles=[Line2D([], [], color=style.INK, ls="none", ms=4.6, label=label, **look) for label, look in CASES], loc="upper center", ncol=3, frameon=False, fontsize=style.TICK_PT, columnspacing=1.8)
    figures.save(fig, IMAGES, "fig4_clouds", [os.path.join(RESULTS, n + ".json") for n in ("lobe", "light") + ("later",) * ("later" in d)])


def launch_figure(d):
    fig, axs = style.figure("two", 7.0, ncols=2)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.16, top=0.755, wspace=0.26)
    ax, bx = axs
    w = np.linspace(8, 28, 41)
    plain, stepped = np.array([shares(v, 1e3) for v in w]), np.array([shares(v, step_radius(v)) for v in w])
    red = style.COLOR["lattice light"]
    ax.plot(w, 100 * stepped[:, 1], color=red, lw=1.6, label="LP$_{02}$, with the step")
    ax.plot(w, 100 * plain[:, 1], color=red, lw=1.1, ls=style.DASHED, label="LP$_{02}$, without it")
    ax.plot(w, 100 * plain[:, 0], color=style.INK, lw=1.1, ls=style.DASHED, label="LP$_{01}$, without it")
    ax.set(xlim=(8, 28), xticks=(10, 15, 20, 25), ylim=(0, 100), xlabel="1/e² radius of the beam at the fiber (µm)", ylabel="power in the mode (%)")
    for name, rows in d["admixture"]["clouds"].items():
        x = [0.5] + [100 * r["share"] for r in rows]
        n = [d["lobe"]["clouds"][name]["depth"]["cloud"]] + rows
        bx.errorbar(x, [r["n_window"] for r in n], yerr=[r["sem_window"] for r in n], lw=1.2, ms=4.2, elinewidth=0.8, label=NAMES[name], **LOOK[name])
    q = [d["lobe"]["clouds"]["D2 tone"]["depth"]["cloud"]] + d["higher"]["rows"]
    bx.errorbar([0.5] + [100 * r["share"] for r in d["higher"]["rows"]], [r["n_window"] for r in q], yerr=[r["sem_window"] for r in q], lw=1.2, ms=5.0, elinewidth=0.8, color=style.COLOR["lattice light"], marker="^",
                ls=style.DOTTED, label="D2 line, clock pair, share in LP$_{03}$")
    bx.set(xscale="log", yscale="log", xlabel="power in LP$_{01}$, or in LP$_{03}$ (%)", ylabel="⟨n⟩ from 7 to 10 ms", xlim=(0.4, 13), ylim=(0.002, 0.2))
    bx.set_xticks([0.5, 1, 3, 10], ["0", "1", "3", "10"])
    bx.set_yticks([0.01, 0.1], ["0.01", "0.1"])
    for a in (bx.xaxis, bx.yaxis):
        a.set_minor_formatter(style.plt.NullFormatter())
    fig.legend(*ax.get_legend_handles_labels(), loc="upper left", bbox_to_anchor=(0.06, 1.0), ncol=1, frameon=False, fontsize=style.TEXT_MIN_PT, handlelength=2.4)
    fig.legend(*bx.get_legend_handles_labels(), loc="upper right", bbox_to_anchor=(0.995, 1.0), ncol=2, frameon=False, fontsize=style.TEXT_MIN_PT, columnspacing=1.4, handlelength=2.4)
    for a, letter in ((ax, "a"), (bx, "b")):
        style.panel(a, letter, x=-0.10, y=1.03)
    figures.save(fig, IMAGES, "fig5_launch", [os.path.join(RESULTS, n) for n in ("admixture.json", "higher.json", "lobe.json")])


FIGURES = {"fig1_modes": (modes_figure, ()), "fig2_light": (light_figure, ("light",)), "fig3_rest": (rest_figure, ("lobe",)), "fig4_clouds": (clouds_figure, ("lobe", "light")), "fig5_launch": (launch_figure, ("admixture", "higher", "lobe"))}

# the numbers of the pages ---------------------------------------------------------------------------------------------------------------------
def spread_of_atoms(light, T_uK, axis_W):
    """the rms distance from the axis of the thermal atoms in this light (um), along one direction, for a lattice as deep on the axis as an LP01 lattice of axis_W"""
    r = np.linspace(0.0, M.cut_radius_um(light), 4001)
    w = r * np.exp(-trap.depth_uK(axis_W) * (1 - light.profile(r)) / T_uK)
    return float(np.sqrt(np.sum(w * r ** 2) / np.sum(w) / 2))


def in_ring(T_uK, axis_W):
    """the atoms that the ring of the LP02 lattice binds in thermal equilibrium over those that its lobe binds: with an energy below the dark ring between them"""
    light, U = M.Two(1.0, 0.0, 1 / run.BRIGHTER), trap.depth_uK(axis_W)
    r = np.linspace(0.0, cloud.wall_radius_um(), 9801)
    p = light.profile(r)
    w = r * np.exp(-U * (1 - p) / T_uK) * -np.expm1(-U * p / T_uK)
    node = M.node_um(light)
    return float(w[r > node].sum() / w[r < node].sum())


def density(light, T_uK, axis_W):
    """the mean density of a partner across the core (1/um^2), to which the rate of the collisions in a site is proportional (chapter 23), for thermal atoms in this light"""
    r = np.linspace(0.0, M.cut_radius_um(light), 4001)
    rho = np.exp(-trap.depth_uK(axis_W) * (1 - light.profile(r)) / T_uK)
    return float(np.sum(r * rho ** 2) / (2 * np.pi * r[1] * np.sum(r * rho) ** 2))


def page_values(d):
    """the numbers that the pages quote: those of the modes and of their launch, <n> of the clouds with the radius of the cooling light and in the lobes, and the settings in the lobe"""
    lo, hi = spread()
    pure, there = M.Two(1.0, 0.0, 1 / run.BRIGHTER), run.lobe()
    r = np.linspace(M.node_um(pure), cloud.wall_radius_um(), 2001)
    three = lambda x: "%.*f" % (3 if x < 0.0095 else 2, x) if x < 0.095 else "%.2f" % x
    v = dict(brighter="%.1f" % run.BRIGHTER, narrower="%.1f" % (M.U02 / trap.U01), node="%.1f" % M.node_um(pure), ring_depth="%.2f" % pure.profile(r).max(), ring_um="%.0f" % r[np.argmax(pure.profile(r))], power_depth="%.2f" % (run.STUDY_W / run.BRIGHTER),
             spread_lo=pages.signed(100 * (lo - 1), 1), spread_hi=pages.signed(100 * (hi - 1), 1), spread_most="%.1f" % (100 * max(1 - lo, hi - 1)), radius_lo="%.1f" % (trap.MODE_RADIUS_UM * lo),
             radius_hi="%.1f" % (trap.MODE_RADIUS_UM * hi), sigma_01="%.1f" % spread_of_atoms(M.Two(), 200.0, run.STUDY_W), sigma_depth="%.1f" % spread_of_atoms(there, 200.0, run.STUDY_W),
             sigma_power="%.1f" % spread_of_atoms(there, 200.0, run.LATTICES["power"]), step="%.0f" % step_radius(trap.MODE_RADIUS_UM), launch="%.0f" % (100 * shares(trap.MODE_RADIUS_UM, step_radius(trap.MODE_RADIUS_UM))[1]),
             collide="%.0f" % (density(there, 200.0, run.STUDY_W) / density(M.Two(), 200.0, run.STUDY_W)), molasses="%.0f" % MOLASSES_MM, above="%.0f" % (above_tip(MOLASSES_MM, 1) / above_tip(MOLASSES_MM, 2)), count="{:,}".format(run.COUNT), count_search="{:,}".format(run.SEARCH_COUNT))
    v.update({"ring_%s_%d" % (same, T): three(in_ring(T, W)) for same, W in run.LATTICES.items() for T in (100, 200)})
    for name, rows in d["light"]["clouds"].items():
        n = {q["radius_um"]: q["n_window"] for q in rows}
        v.update({"light_%g_%s" % (w, TAG[name]): two(n[w]) for w in n}, **{"pure_" + TAG[name]: two(n[trap.MODE_RADIUS_UM])})
        v["light_most_" + TAG[name]] = "%.0f" % np.ceil(100 * max(abs(n[w] / n[trap.MODE_RADIUS_UM] - 1) for w in (18.0, 20.0, 21.0)))
    if "lobe" in d:
        for name, q in d["lobe"]["clouds"].items():
            for same, s in q.items():
                v.update({"%s_%s" % (same, TAG[name]): two(s["cloud"]["n_window"]), "lost_%s_%s" % (same, TAG[name]): "%.1f" % (100 * s["cloud"]["lost_10ms"]),
                          "block_%s_%s" % (same, TAG[name]): two(s["rounds"][-1])})
                pure_n = in_modes(d, name)[0]["n_window"]
                v["gain_%s_%s" % (same, TAG[name])], v["pure_" + TAG[name]] = "%.1f" % (pure_n / s["cloud"]["n_window"]), two(pure_n)
        q, old, wz = d["lobe"]["clouds"]["D2 tone"]["depth"], clouds.design("D2 tone"), trap.axial_frequency_kHz()
        x, inside = q["x"], np.linspace(0.0, 8.6, 25)
        v.update(shift_old="%.0f" % (wz + old[2] + old[3]), shift_new="%.0f" % (wz + x[2] + x[3]), delta_old=pages.signed(old[3], 0), delta_new=pages.signed(x[3], 0),
                 offset_old="%.0f" % max(offset(old, b, there) for b in inside), offset_new="%.0f" % max(abs(offset(x, b, there)) for b in inside))
    if "held" in d:
        v["old_d2_tone"] = two(d["held"]["n_window"])
    if "later" in d:                                              # every setting free in both modes
        one, two_ = (d["later"][k]["cloud"] for k in ("lobe", "study"))
        v.update(later_lobe=two(one["n_window"]), later_study=two(two_["n_window"]), pm_later_lobe=pages.pm(one["n_window"], one["sem_window"]), pm_later_study=pages.pm(two_["n_window"], two_["sem_window"]),
                 later_gain="%.1f" % (two_["n_window"] / one["n_window"]), later_lost_lobe="%.1f" % (100 * one["lost_10ms"]), later_lost_study="%.1f" % (100 * two_["lost_10ms"]), later_f_A="%.0f" % abs(d["later"]["lobe"]["x"][4]))
    alike = overview.alike(os.path.dirname(os.path.dirname(HERE))).get("D1 stretched, EOM")
    if alike:                                                      # with every setting free in LP01 (chapter 14)
        v["alike_d1_stretched"] = two(alike[None]["n_window"])
    if "shared" in d:
        few = d["shared"]["rows"][0]
        dense = O.load(os.path.join(os.path.dirname(HERE), "23_density", "results"), "headline.json")
        v.update(partners="%.1f" % few["partners"], shared_low=two(few["n_window"]), shared_01=two(dense["clouds"]["D2 tone"]))
        if abs(dense["partners"] - few["partners"]) > 0.05:
            raise ValueError("the page compares clouds with the same number of partners")
    if "scan" in d:
        q = d["scan"]
        mean = np.array(q["n"]) @ np.array(q["weights"])
        v.update(scan_small=two(mean[0].min()), scan_large=two(mean[-1].min()))
    if "ring" in d:
        v["ring_n"] = "%.1f" % d["ring"]["n"]
    if "admixture" in d:
        for name, rows in d["admixture"]["clouds"].items():
            v.update({"mixed_%g_%s" % (100 * r["share"], TAG[name]): two(r["n_window"]) for r in rows})
    if "higher" in d:
        v.update({"higher_%g" % (100 * r["share"]): two(r["n_window"]) for r in d["higher"]["rows"]})
        u = jn_zeros(0, 3)
        v["third_brighter"] = "%.1f" % abs(j1(u[1]) / j1(u[2])) ** 2
        pure = {name: q["depth"]["cloud"]["n_window"] for name, q in d["lobe"]["clouds"].items()}
        one = [r["n_window"] / pure[name] for name, rows in d["admixture"]["clouds"].items() for r in rows if r["share"] == 0.01] + [r["n_window"] / pure["D2 tone"] for r in d["higher"]["rows"] if r["share"] == 0.01]
        v["one_most"] = "%.0f" % np.ceil(100 * (max(one) - 1))
    if "plate" in d:
        q = d["plate"]
        v.update(plate_n=two(q["n_window"]), plate_waist="%.0f" % q["waist_um"], plate_launch="%.0f" % (100 * q["shares"][1]), plate_others="%.0f" % (100 * sum(q["shares"][2:])),
                 plate_shares=", ".join("%.1f" % (100 * x) for x in q["shares"][2:-1]) + " and %.1f" % (100 * q["shares"][-1]), plate_sets="%d" % run.PLATE_SETS, plate_lo="%.1f" % min(q["depth"]), plate_hi="%.1f" % max(q["depth"]), plate_modes="%d" % len(q["shares"]))
        v.update(carved="%.0f" % (100 * carved()), wrong_step="%.1f" % (100 * wrong_step(0.05)))
    return v


def settings_block(d):
    """Table 25.1: the settings of each cloud in the lattice of the study and in the two lobes"""
    minus = lambda text: str(text).replace("-", "−")
    rows = ["| Cloud | Lattice | Δ/2π (MHz) | Ω_p/Ω_c | ε/2π (kHz) | δ_eff/2π (kHz) | B (G) |", "|---|---|---|---|---|---|---|"]
    for name, q in d["lobe"]["clouds"].items():
        for label, x in (("LP₀₁, 0.5 W", clouds.design(name)), ("LP₀₂, 0.21 W", q["depth"]["x"]), ("LP₀₂, 0.5 W", q.get("power", {}).get("x"))):
            if x is None:
                continue
            rows.append("| %s | %s | %.0f | %.3f | %s | %s | %s |" % (NAMES[name], label, 10 ** x[0], 10 ** x[1], minus("%+.0f" % x[2]), minus("%+.0f" % x[3]), minus("%.2f" % x[6] if abs(x[6]) < 10 else "%.0f" % x[6])))
    return "\n".join(rows)


def page_content():
    d = load("light", "lobe", "later", "held", "shared", "scan", "ring", "admixture", "higher", "plate")
    values = page_values(d)
    contents = lambda page: pages.contents_block(os.path.join(HERE, page))
    return pages.restrict(HERE, {"README.md": (dict(nav=pages.nav_block(HERE, "README.md")), values),
                                 "APPENDIX.md": (dict(nav=pages.nav_block(HERE, "APPENDIX.md"), settings=settings_block(d)), values),
                                 "VALIDATION.md": (dict(nav=pages.nav_block(HERE, "VALIDATION.md"), contents=contents("VALIDATION.md")), values)})


if __name__ == "__main__":
    d = load("light", "lobe", "later", "held", "shared", "scan", "ring", "admixture", "higher", "plate")
    for name, (draw, needs) in FIGURES.items():
        if (not sys.argv[1:] or name in sys.argv[1:]) and all(k in d for k in needs):
            draw(d)
    if not sys.argv[1:]:
        pages.sync_all(HERE, page_content())
