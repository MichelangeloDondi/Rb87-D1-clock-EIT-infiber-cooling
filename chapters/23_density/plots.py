"""The figures of chapter 23 and the generated parts of its pages, from the files in results/ that run.py writes and from core.collisions:

    python plots.py

Fig. 23.1 (images/fig1_sites.png): the atoms that share a site against the number of atoms in the core, and the time between their collisions.
Fig. 23.2 (images/fig2_clouds.png): <n> of four clouds against the number of partners in a site, and the occupation that a collision leaves against time.
Fig. 23.3 (images/fig3_probe.png): the photons that an atom scatters against time, and the power of the probe behind a cloud.
Fig. 23.4 (images/fig4_depth.png): the best efficiency of a memory, and <n> of the cloud for three lengths, against the optical depth.
Fig. 23.5 (images/fig5_radial.png): the radial temperature that the collisions leave while the light cools the axial motion.
Fig. 23.6 (images/fig6_light.png): <n> of EIT cooling and of the Raman pulses against the atoms in the cloud, with the light optimized for each number (chapter 24, stage shared).
Fig. V23.1 (images/figV1_half.png): the clouds at half the power of the probe against half the time.

The numbers that the pages quote are page_values(), written into their markers by core.pages.sync_all.
"""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads, so that a redraw is byte-identical
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
from functools import lru_cache

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, HERE)
import numpy as np                                                 # noqa: E402
from matplotlib.lines import Line2D                                # noqa: E402
from scipy.interpolate import PchipInterpolator                    # noqa: E402
from scipy.special import ive, j0, j1                              # noqa: E402
import config                                                      # noqa: E402
from core import clouds, collisions as CO, constants as C, curves, figures, optimize as O, orbits as OB, overview, pages, style, trajectories as TR, trap          # noqa: E402
from core.collisions import Partners                               # noqa: E402
import run                                                         # noqa: E402

CHAPTER = 23
IMAGES = os.path.join(HERE, "images")
RESULTS = run.RESULTS
NAMES = {"D2 tone": "D2 line, clock pair, second EOM tone", "D1": "D1 line, clock pair, no pump", "D1 stretched": "D1 line, stretched pair", "D2 stretched": "D2 line, stretched pair"}
LOOK = {"D2 tone": dict(color=style.COLOR["D2 line"], marker="s", mfc="white", ls=style.DASHED), "D1": dict(color=style.INK, marker="D", mfc="white", ls=style.DASHED),
        "D1 stretched": dict(color=style.OKABE_ITO["vermilion"], marker="o"), "D2 stretched": dict(color=style.COLOR["D2 line"], marker="s")}
LENGTHS_MM = (1.1, 3.0, 10.0)                                      # rms length of the atoms along the fiber: that of the atoms that the lattice captures (chapter 20), and two longer ones
ATOMS_OF = {"ideal": 0.0, "3e3 atoms": 3e3, "1e4 atoms": 1e4, "3e4 atoms": 3e4, "1e5 atoms": 1e5}          # the cases of chapter 24 in Fig. 23.6: one atom in a site, and clouds of 87Rb
LIGHT = (("⁸⁷Rb, one EOM", ("87 D2 clock, EOM", "87 D2 stretched, EOM")), ("⁸⁷Rb, light from AOMs", ("87 D2 clock, AOMs", "87 D2 stretched, AOMs", "87 m = 0, near", "87 end, near")), ("⁸⁵Rb, light from AOMs", ("85 D2 stretched, AOMs", "85 end, near")))
PARTNERS_OF = (0.42, 1.4, 4.2, 14.0)                              # of an atom of 87Rb in these clouds, in the runs of chapter 24
WINE, PAIR = "#882255", {"clock": ("o", "EIT, clock pair"), "stretched": ("D", "EIT, stretched pair"), "m = 0": ("s", "pulses on |1,0⟩"), "end": ("^", "pulses on |F,−F⟩")}
CLOUDS_OF = (1e4, 1e5)                                             # the atoms of the clouds of Fig. 23.3b


def load(*names):
    out = {n: O.load(RESULTS, n + ".json") for n in names if os.path.exists(os.path.join(RESULTS, n + ".json"))}
    if os.path.exists(os.path.join(os.path.dirname(HERE), "24_tolerances", "results", "shared.json")):
        out["light"] = with_light()
    return out


def per_site(atoms, length_mm):
    """the mean number of atoms in a site at the middle of a cloud with a Gaussian density along the fiber"""
    return atoms * config.TRAP_WAVELENGTH_NM * 0.5e-6 / (np.sqrt(2 * np.pi) * length_mm)


def partners_of(atoms, length_mm):
    """the mean number of partners of an atom of this cloud, whose sites hold random numbers of atoms"""
    return per_site(atoms, length_mm) / np.sqrt(2)


def alone(atoms, length_mm):
    """the share of the atoms of this cloud that have a site for themselves"""
    m = per_site(atoms, length_mm) * np.exp(-0.5 * np.linspace(-5, 5, 2001) ** 2)
    return float(np.sum(m * np.exp(-m)) / np.sum(m))


def zero_point_um():
    return 1e-3 * trap.gravity()["x0_nm"]


def pair_rate(T_uK):
    """the collisions per second of an atom with one partner in its site"""
    return 1e6 * Partners(1, T_uK).rate(zero_point_um())


def quanta(T_uK):
    """the axial quanta that a collision gives each of the two atoms on average"""
    return Partners(1, T_uK).rate(zero_point_um(), heat=True) * C.KHZ_PER_UK / trap.axial_frequency_kHz()


def light_assisted(name, T_uK=100.0):
    """estimates of the share of the atoms that the light excites together with one partner in 10 ms: by the probe on its transition, from which the dark state protects, and by the other
    transitions and tones. Light at the detuning D above a transition meets the repulsive potential C3 / R^3 = hbar D at R_c, with C3 = 3/4 hbar Gamma (lambda / 2 pi)^3, and the atoms pass
    it twice with the probability of Landau and Zener. The dark state itself is left out"""
    p, x = clouds.problem(name), clouds.design(name)
    s, q = p.settings(x), Partners(1, T_uK)
    M = p.model_at(s.B_G)
    line = C.D1 if clouds.line(name) == "D1" else C.D2
    gamma, length = 2 * np.pi * 1e6 * line["gamma_MHz"], 1e-9 * line["wavelength_nm"] / (2 * np.pi)
    g = np.sqrt(np.pi * C.KB * T_uK * 1e-6 / C.MASS)               # the mean relative velocity in two dimensions
    density = np.sum(2 * np.pi * q.r * q.rho ** 2) * q.r[1] / (2 * np.sqrt(np.pi) * zero_point_um()) * 1e18
    ground, out = clouds.home(name), {True: 0.0, False: 0.0}
    for t in s.tones(M)[0]:
        for e, i in M.S.ge.items():
            omega = 2 * np.pi * 1e6 * t.rabi0_MHz * abs(M.S.A[t.q][i, M.S.g[ground]])
            delta = 2 * np.pi * 1e6 * (t.f_MHz - M.S.transition_MHz(ground, e))
            if 0 < delta < 2 * np.pi * 1e9 and omega > 0:
                R = length * (0.75 * gamma / delta) ** (1 / 3)
                P = 2 * (1 - np.exp(-np.pi / 6 * omega ** 2 * R / (g * delta)))
                out[t.name == "probe" and e == (2, ground[1] + 1)] += np.pi * R ** 2 * g * P * density * 0.01
    return out[True], out[False]


def events(d, name="D2 stretched", partners=10, T_uK=100.0, end_ms=100.0):
    """the same two shares, as events per atom, while the partners cool the motion across the core for end_ms (Fig. 23.5)"""
    t, T = radial(d, partners, T_uK, end_ms=end_ms)
    grid = np.linspace(T.min(), T.max(), 8)
    each = np.array([light_assisted(name, x) for x in grid])
    return tuple(float(np.sum(np.interp(T, grid, each[:, k])) * (t[1] - t[0]) / 10.0 * partners) for k in (0, 1))


def depth_per_atom(name, T_uK=200.0):
    """Eq. (23.5): the resonant optical depth of one atom of the cloud for guided light on the transition of the probe"""
    q, a, line = Partners(1, T_uK), trap.core_radius_um(), C.D1 if clouds.line(name) == "D1" else C.D2
    M, ground = clouds.problem(name).model_at(clouds.problem(name).settings(clouds.design(name)).B_G), clouds.home(name)
    light = np.where(q.r < a, j0(trap.U01 * q.r / a) ** 2, 0.0) / (np.pi * a ** 2 * j1(trap.U01) ** 2)          # the intensity over the power
    return 3 * (1e-3 * line["wavelength_nm"]) ** 2 / (2 * np.pi) * M.S.a(1, ground, (2, ground[1] + 1)) ** 2 * np.sum(2 * np.pi * q.r * q.rho * light) * q.r[1]


DEPTHS = (10.0, 100.0, 1000.0)                                     # whose best efficiencies the page quotes


@lru_cache(maxsize=None)
def storage(depth, points=160):
    """the largest efficiency of a memory that stores a pulse and returns it backward, at the resonant optical depth [3]: the square of the largest eigenvalue of the kernel
    (d/2) exp(-d (z + z') / 2) I_0(d (z z')^1/2) on [0, 1], with d half the optical depth"""
    x, w = np.polynomial.legendre.leggauss(points)
    z, d = np.sqrt(0.5 * (x + 1)), 0.5 * depth
    kernel = 0.5 * d * np.exp(-0.5 * d * (z[:, None] - z) ** 2) * ive(0, d * np.outer(z, z))
    return float(np.linalg.eigvalsh(np.sqrt(np.outer(w, w)) / 2 * kernel)[-1] ** 2)


# the probe -----------------------------------------------------------------------------------------------------------------------------------
@lru_cache(maxsize=None)
def tone(name, which="probe"):
    """the power (nW) of a tone of a cloud at the atoms, and its photons per ms"""
    p, x = clouds.problem(name), clouds.design(name)
    s = p.settings(x)
    M = p.model_at(s.B_G)
    line = C.D1 if clouds.line(name) == "D1" else C.D2
    P = trap.power_W(next(t for t in s.tones(M)[0] if t.name == which).rabi0_MHz, 1.0) / M.S.dipole_ratio ** 2
    return 1e9 * P, 1e-3 * P * line["wavelength_nm"] * 1e-9 / (2 * np.pi * C.HBAR * C.C)


def scattered(d, name):
    """G(t): the photons that an atom scatters until t (ms), at the full power of the probe, as a smooth curve of log G against log t through the values of the stage probe"""
    x, y = np.log(d["probe"]["times_ms"]), np.log(d["probe"]["clouds"][name][0]["photons"])
    curve, first = PchipInterpolator(x, y), (y[1] - y[0]) / (x[1] - x[0])

    def G(t):
        q = np.log(np.maximum(t, 1e-12))
        return np.exp(np.where(q < x[0], y[0] + first * (q - x[0]), curve(np.clip(q, x[0], x[-1]))))
    return G


def behind(d, name, atoms, t_ms):
    """Eq. (23.4): the effective time (ms) for which the light has acted behind this number of atoms, and the power of the probe there over that in front"""
    G, grid = scattered(d, name), np.geomspace(1e-4, 10.0, 8000)
    I = np.concatenate([[0.0], np.cumsum(0.5 * (1 / G(grid[1:]) + 1 / G(grid[:-1])) * np.diff(grid))])
    t = np.asarray(t_ms, float)
    tau = np.exp(np.interp(np.interp(np.log(t), np.log(grid), I) - atoms / tone(name)[1], I, np.log(grid)))
    return tau, G(tau) / G(t)


def second_atom(name, atoms=1e4, T_uK=100.0):
    """the largest share of the scattered photons that another atom absorbs, Eq. (A5) times the resonant cross section of the probe transition"""
    q, line = Partners(1, T_uK), C.D1 if clouds.line(name) == "D1" else C.D2
    M = clouds.problem(name).model_at(clouds.problem(name).settings(clouds.design(name)).B_G)
    ground = clouds.home(name)
    a2 = M.S.a(1, ground, (2, ground[1] + 1)) ** 2
    sigma_r = np.sqrt(np.sum(2 * np.pi * q.r ** 3 * q.rho) * q.r[1] / 2)
    column = per_site(atoms, LENGTHS_MM[0]) / (0.5e-3 * config.TRAP_WAVELENGTH_NM) * np.sqrt(np.pi) / (8 * sigma_r)
    return 3 * (1e-3 * line["wavelength_nm"]) ** 2 / (2 * np.pi) * a2 * column


def scattering(d, name="D2 stretched"):
    """the photons per ms of a cold atom without partners, from the last 5 ms of the stage probe, and the photons that one more collision costs, from the clouds with 10 partners and none"""
    t, G = np.array(d["probe"]["times_ms"]), np.array(d["probe"]["clouds"][name][0]["photons"])
    rows = {r["partners"]: r["photons"] for r in d["clouds"]["clouds"][name]}
    return (G[-1] - np.interp(5.0, t, G)) / 5.0, (rows[10] - rows[0]) / (10 * 1e-2 * pair_rate(200.0))


def radial(d, partners, T_uK, end_ms=200.0, step_ms=0.5):
    """Eq. (A6): the radial temperature against time while the light holds the atoms in the axial ground level. Each collision takes from the radial energy 2 k_B T_r of an atom what it gives
    to the axial motion, and each photon that the atom scatters adds two thirds of the recoil energy. The curve ends where k_B T_r reaches hbar omega_z, since a collision then no longer
    excites the axial motion"""
    cold, each = scattering(d)
    grid = np.linspace(10.0, T_uK, 25)
    rate = np.array([1e3 * Partners(partners, T).rate(zero_point_um()) for T in grid])          # collisions per ms
    heat = np.array([Partners(1, T).rate(zero_point_um(), heat=True) for T in grid])
    change = 0.5 * (-rate * heat + (cold + rate * each) * 2 / 3 * TR.recoil_uK("D2"))          # uK per ms
    t, T, stop = [0.0], [T_uK], trap.axial_frequency_kHz() / C.KHZ_PER_UK
    while t[-1] < end_ms and T[-1] > stop:
        T.append(T[-1] + step_ms * np.interp(T[-1], grid, change))
        t.append(t[-1] + step_ms)
    return np.array(t), np.array(T)


def radial_energy(T_uK):
    """the mean energy (uK) across the core of the bound atoms of a thermal cloud, kinetic energy and potential energy above the axis"""
    q, U = Partners(1, T_uK), trap.depth_uK()
    V = np.minimum(OB._POTENTIAL[0](q.r), U)
    x = (U - V) / T_uK
    kinetic = T_uK * (1 - x * np.exp(-x) / np.maximum(1 - np.exp(-x), 1e-12))
    w = q.r * q.rho
    return float(np.sum(w * (V + kinetic)) / np.sum(w))


# the figures ---------------------------------------------------------------------------------------------------------------------------------
def sites_figure(d):
    fig, (ax, bx, cx) = style.figure("two", 6.4, ncols=3)
    fig.subplots_adjust(left=0.075, right=0.985, bottom=0.175, top=0.91, wspace=0.40)
    N = np.logspace(3, 5.3, 100)
    for length, look in zip(LENGTHS_MM, (dict(ls="-"), dict(ls=style.DASHED), dict(ls=style.DOTTED))):
        ax.plot(N, per_site(N, length), color=style.INK, label="%g mm" % length, **look)
    ax.axhline(1, color=style.LIGHT, lw=style.FRAME_PT, zorder=0)
    ax.set(xscale="log", yscale="log", xlim=(1e3, 2e5), ylim=(0.02, 60), xlabel="atoms in the core", ylabel="atoms per site at the middle")
    ax.set_yticks([0.1, 1, 10], ["0.1", "1", "10"])
    ax.legend(loc="upper left", frameon=False, fontsize=style.TEXT_MIN_PT, handlelength=2.2, title="rms length", title_fontsize=style.TEXT_MIN_PT)
    E, ref = np.linspace(5, 700, 300), 8 * np.pi * (CO.LENGTH_A0 * C.A0 * 1e6) ** 2
    bx.plot(E, CO.cross_section_um2(E) / ref, color=style.OKABE_ITO["blue"])
    for T, look in ((100.0, dict(ls=style.DASHED)), (200.0, dict(ls=style.DOTTED))):
        w = np.sqrt(E / T) * np.exp(-E / T)
        bx.plot(E, 2 * w / w.max(), color=style.MUTED, label="collisions at %.0f µK" % T, **look)
    bx.set(xlim=(0, 700), ylim=(0, 5.6), xlabel="collision energy (µK)", ylabel="cross section / 8πa²")
    bx.legend(loc="upper right", frameon=False, fontsize=style.TEXT_MIN_PT, handlelength=2.2)
    T = np.linspace(20, 250, 30)
    for n, look in zip((1, 5, 20), (dict(ls="-"), dict(ls=style.DASHED), dict(ls=style.DOTTED))):
        cx.plot(T, [1e3 / (n * pair_rate(x)) for x in T], color=style.OKABE_ITO["blue"], label="%d partner%s" % (n, "s" if n > 1 else ""), **look)
    cx.set(yscale="log", ylim=(1, 1000), xlim=(20, 250), xlabel="radial temperature (µK)", ylabel="time between collisions (ms)")
    cx.set_yticks([1, 10, 100, 1000], ["1", "10", "100", "1000"])
    cx.legend(loc="upper left", frameon=False, fontsize=style.TEXT_MIN_PT, handlelength=2.2)
    for q, letter in zip((ax, bx, cx), "abc"):
        style.panel(q, letter, x=-0.12, y=1.03)
    figures.save(fig, IMAGES, "fig1_sites", [])


def clouds_figure(d):
    fig, (ax, bx) = style.figure("two", 7.4, ncols=2)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.155, top=0.70, wspace=0.26)
    for name in LOOK:
        rows = d["clouds"]["clouds"][name]
        ax.errorbar([r["partners"] for r in rows], [r["n_window"] for r in rows], yerr=[r["sem_window"] for r in rows], ms=4.2, lw=1.2, elinewidth=0.8, label=NAMES[name], **LOOK[name])
        q = d["response"]["clouds"][name]
        bx.plot(q["times_ms"], q["n"], ms=3.6, lw=1.2, **LOOK[name])
    ax.set(xlabel="partners in a site", ylabel="⟨n⟩ from 7 to 10 ms", ylim=(0, None), xlim=(-0.6, 20.6), xticks=run.PARTNERS)
    each = partners_of(1e4, LENGTHS_MM[0])
    top = ax.secondary_xaxis("top", functions=(lambda x: x / each, lambda x: x * each))
    top.set_xlabel("atoms in the core (10⁴)")
    top.set_xticks(range(0, 16, 5))
    bx.set(xlabel="time after a collision (ms)", ylabel="mean occupation Δn", xlim=(-0.06, 3.06), ylim=(-0.02, 1.9), xticks=(0, 1, 2, 3), yticks=(0, 0.5, 1, 1.5))
    fig.legend(*ax.get_legend_handles_labels(), loc="upper left", bbox_to_anchor=(0.075, 1.0), ncol=2, frameon=False, fontsize=style.TICK_PT, columnspacing=1.8, handlelength=2.4)
    for q, letter in zip((ax, bx), "ab"):
        style.panel(q, letter, x=-0.10, y=1.03)
    figures.save(fig, IMAGES, "fig2_clouds", [])


def probe_figure(d):
    fig, (ax, bx) = style.figure("two", 6.8, ncols=2)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.17, top=0.78, wspace=0.24)
    t = np.geomspace(0.05, 10.0, 300)
    for name, look in LOOK.items():
        q = d["probe"]["clouds"][name][0]
        ax.plot(d["probe"]["times_ms"], q["photons"], ms=3.6, lw=1.2, label=NAMES[name], **look)
    for name in ("D2 tone", "D2 stretched"):
        for atoms, lw in zip(CLOUDS_OF, (0.9, 1.7)):
            bx.plot(t, behind(d, name, atoms, t)[1], color=LOOK[name]["color"], ls=LOOK[name].get("ls", "-"), lw=lw)
    ax.set(xscale="log", yscale="log", xlim=(0.017, 12), xlabel="time (ms)", ylabel="photons per atom")
    bx.legend(handles=[Line2D([], [], color=style.COLOR["D2 line"], lw=lw, label="10%s atoms" % "⁴⁵"[k]) for k, lw in enumerate((0.9, 1.7))], loc="lower right", frameon=False,
              fontsize=style.TICK_PT, handlelength=2.4)
    bx.set(xscale="log", xlim=(0.045, 12), ylim=(0, 1.05), xlabel="time (ms)", ylabel="share of the probe power")
    for q in (ax, bx):
        q.set_xticks([0.1, 1, 10], ["0.1", "1", "10"])
    ax.set_yticks([1, 10], ["1", "10"])
    fig.legend(*ax.get_legend_handles_labels(), loc="upper left", bbox_to_anchor=(0.075, 1.0), ncol=2, frameon=False, fontsize=style.TICK_PT, columnspacing=1.8, handlelength=2.4)
    for q, letter in zip((ax, bx), "ab"):
        style.panel(q, letter, x=-0.10, y=1.03)
    figures.save(fig, IMAGES, "fig3_probe", [])


def depth_figure(d):
    fig, (ax, bx) = style.figure("two", 6.4, ncols=2)
    fig.subplots_adjust(left=0.075, right=0.985, bottom=0.175, top=0.78, wspace=0.24)
    D = np.geomspace(1, 1000, 61)
    ax.plot(D, [100 * storage(v) for v in D], color=style.INK, lw=1.5)
    for v, off in zip(DEPTHS, ((9, -9), (7, -10), (-2, 10))):
        ax.plot([v], [100 * storage(v)], "o", color=style.INK, ms=4.5, clip_on=False)
        ax.annotate("%.0f percent" % (100 * storage(v)), (v, 100 * storage(v)), xytext=off, textcoords="offset points", ha="left" if off[0] > 0 else "right", va="center", fontsize=style.TICK_PT)
    ax.set(xscale="log", xlim=(1, 1000), ylim=(0, 115), yticks=(0, 25, 50, 75, 100), xlabel="resonant optical depth", ylabel="largest efficiency (%)")
    for name in ("D2 tone", "D2 stretched"):
        rows, one = d["clouds"]["clouds"][name], depth_per_atom(name)
        for length, lw in zip(LENGTHS_MM, (0.8, 1.4, 2.2)):
            depth = np.geomspace(1, one * run.PARTNERS[-1] / partners_of(1, length), 200)
            bx.plot(depth, rows[0]["n_window"] + partners_of(depth / one, length) * slope(rows), color=LOOK[name]["color"], ls=LOOK[name].get("ls", "-"), lw=lw)
    bx.set(xscale="log", xlim=(1, 1000), yscale="log", ylim=(0.008, 0.4), xlabel="resonant optical depth", ylabel="⟨n⟩ from 7 to 10 ms")
    bx.set_yticks([0.01, 0.02, 0.05, 0.1, 0.2], ["0.01", "0.02", "0.05", "0.1", "0.2"])
    for q in (ax, bx):
        q.set_xticks([1, 10, 100, 1000], ["1", "10", "100", "1000"])
    bx.yaxis.set_minor_formatter(style.plt.NullFormatter())
    ink = dict(color=style.COLOR["D2 line"])
    fig.legend(handles=[Line2D([], [], lw=1.4, ls=style.DASHED, label="clock pair", **ink), Line2D([], [], lw=1.4, label="stretched pair", **ink)]
               + [Line2D([], [], lw=lw, label="rms length %g mm" % length, **ink) for length, lw in zip(LENGTHS_MM, (0.8, 1.4, 2.2))], loc="upper right", bbox_to_anchor=(0.995, 1.0), ncol=3,
               frameon=False, fontsize=style.TEXT_MIN_PT, columnspacing=1.4, handlelength=2.4)
    for q, letter in ((ax, "a"), (bx, "b")):
        style.panel(q, letter, x=-0.10, y=1.03)
    figures.save(fig, IMAGES, "fig4_depth", [])


def radial_figure(d):
    fig, (ax, bx) = style.figure("two", 6.2, ncols=2)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.185, top=0.93, wspace=0.24)
    for n, look in zip((2, 5, 10, 20), (dict(ls=style.DOTTED), dict(ls=(0, (5, 1.6, 1, 1.6))), dict(ls=style.DASHED), dict(ls="-"))):
        ax.plot(*radial(d, n, 100.0), color=style.OKABE_ITO["blue"], label="%d partners" % n, **look)
    ax.set(xlim=(0, 200), ylim=(0, 125), xlabel="time of cooling (ms)", ylabel="radial temperature (µK)")
    ax.legend(loc="upper right", ncol=2, frameon=False, fontsize=style.TEXT_MIN_PT, handlelength=2.4)
    q = d["long"]
    t = np.linspace(0, 100.0, 60)
    bx.plot(t, [radial_energy(T) for T in np.interp(t, q["curve_ms"], q["curve_uK"])], color=style.OKABE_ITO["blue"], ls=style.DASHED, label="partners, Eq. (A6)")
    bx.errorbar(q["times_ms"], q["E_t"], yerr=q["E_sem"], color=style.INK, marker="o", ls="none", ms=3.8, elinewidth=0.8, label="trajectories")
    bx.set(xlabel="time of cooling (ms)", ylabel="energy across the core (µK)", xlim=(-2, 102), ylim=(0, 230))
    bx.legend(loc="lower left", frameon=False, fontsize=style.TEXT_MIN_PT, handlelength=2.4)
    for a, letter in zip((ax, bx), "ab"):
        style.panel(a, letter, x=-0.10, y=1.03)
    figures.save(fig, IMAGES, "fig5_radial", [])


def half_figure(d):
    """<n> at half the power of the probe against half of the time, on that at the full power"""
    fig, ax = style.figure("one", 6.8)
    fig.subplots_adjust(left=0.17, right=0.97, bottom=0.17, top=0.84)
    t = np.array(d["probe"]["times_ms"])
    for name, look in LOOK.items():
        full, half = d["probe"]["clouds"][name]
        ax.plot(*curves.fit(t, full["n"], full["n_sem"], "falling", True, True)[:2], color=look["color"], ls=look.get("ls", "-"), lw=1.1)
        ax.plot(t / 2, half["n"], color=look["color"], ls="none", marker=look["marker"], mfc=look.get("mfc", look["color"]), ms=3.8, label=NAMES[name])
    ax.set(xscale="log", yscale="log", xlabel="time × power of the probe / full power (ms)", ylabel="⟨n⟩", xlim=(0.017, 12))
    ax.set_xticks([0.1, 1, 10], ["0.1", "1", "10"])
    ax.set_yticks([0.1, 1], ["0.1", "1"])
    fig.legend(*ax.get_legend_handles_labels(), loc="upper center", ncol=2, frameon=False, fontsize=style.TEXT_MIN_PT, handlelength=1.2, columnspacing=1.2)
    figures.save(fig, IMAGES, "figV1_half", [])


def with_light():
    """{scheme: {case: (<n>, its standard error)}} of the cases of ATOMS_OF, with the light searched for each, and the same of the pairs with one EOM in the light for one atom, under held"""
    root = os.path.dirname(HERE)
    more = O.load(os.path.join(root, "24_tolerances", "results"), "shared.json")
    row = lambda r: (r["n_window"], r["sem_window"])
    out = {name: {**{k: v for k, v in q.items() if k in ATOMS_OF}, **{k: row(r) for k, r in more["clouds"].get(name, {}).items() if k in ATOMS_OF}} for name, q in overview.both_methods(os.path.dirname(root)).items()}
    held = {name: {k: row(r) for k, r in q.items()} for name, q in more["held"].items()}
    for r in O.load(os.path.join(root, "14_polarization", "results"), "occupied.json")["rows"]:          # clouds of 1e4 and 1e5 atoms in the light for one atom
        if r["name"].endswith("EOM") and r["name"].startswith("D2") and "held" in r:
            held.setdefault("87 " + r["name"], {})[{1.4: "1e4 atoms", 14.0: "1e5 atoms"}[r["partners"]]] = r["held"], r["held_sem"]
    return out, held


def light_figure(d):
    q, held = with_light()
    fig, axs = style.figure("two", 7.0, ncols=3, sharey=True)
    fig.subplots_adjust(left=0.085, right=0.99, bottom=0.265, top=0.80, wspace=0.07)
    cases = list(ATOMS_OF)
    for ax, letter, (title, names) in zip(axs, "abc", LIGHT):
        for name in names:
            color = WINE if "D2" not in name else style.OKABE_ITO["blue"]
            marker = next(m for key, (m, _) in PAIR.items() if key in name)
            x = [k for k, c in enumerate(cases) if c in q[name]]
            n, e = np.array([q[name][cases[k]] for k in x]).T
            ax.plot(x, n, color=color, lw=1.2)
            ax.errorbar(x, n, yerr=np.minimum(e, 0.9 * n), ls="none", marker=marker, ms=4.6, color=color, mfc="white" if marker == "o" else color, elinewidth=0.9, zorder=3)
            if name in held:                                       # the light for one atom, from the same value on
                x = [0] + [k for k, c in enumerate(cases) if c in held[name]]
                ax.plot(x, [q[name]["ideal"][0]] + [held[name][cases[k]][0] for k in x[1:]], color=color, lw=1.0, ls=style.DASHED)
        ax.set(yscale="log", ylim=(1.5e-3, 0.25), xlim=(-0.35, len(cases) - 0.65), xlabel="atoms of ⁸⁷Rb in the cloud")
        ax.set_xticks(range(len(cases)), ["one in\na site", "3·10³", "10⁴", "3·10⁴", "10⁵"], fontsize=style.TEXT_MIN_PT)
        ax.set_yticks([0.002, 0.01, 0.03, 0.1], ["0.002", "0.01", "0.03", "0.1"])
        more = run_more_atoms() if "⁸⁵" in title else 1.0
        top = ax.secondary_xaxis("top")
        top.set_xticks(range(len(cases)), ["0"] + ["%.2g" % (more * v) for v in PARTNERS_OF], fontsize=style.TEXT_MIN_PT)
        ax.text(0.5, 1.115, "partners", transform=ax.transAxes, ha="center", va="bottom", fontsize=style.TEXT_MIN_PT)
        ax.text(0.10, 1.21, title, transform=ax.transAxes, ha="left", va="bottom", fontsize=style.TICK_PT)
        style.panel(ax, letter, x=0.085, y=1.21)
    axs[0].set_ylabel("⟨n⟩ from 7 to 10 ms")
    handles = [Line2D([], [], marker=m, ms=4.6, lw=1.2, color=style.OKABE_ITO["blue"] if said.startswith("EIT") else WINE, mfc="white" if m == "o" else None, label=said) for m, said in PAIR.values()]
    handles.append(Line2D([], [], color=style.OKABE_ITO["blue"], lw=1.0, ls=style.DASHED, label="light for one atom"))
    fig.legend(handles=handles, loc="lower center", ncol=5, frameon=False, fontsize=style.TEXT_MIN_PT, columnspacing=1.2, handletextpad=0.5)
    figures.save(fig, IMAGES, "fig6_light", [os.path.join(os.path.dirname(HERE), "24_tolerances", "results", f) for f in ("single.json", "pulses.json", "shared.json")])


def light_change(name="87 D2 clock, EOM"):
    """{case: (power of the probe over that for one atom in a site, mean rate from n = 1 to n = 0 over the atoms (1/ms))} of a configuration of chapter 24 at the settings searched for each case"""
    from core import level_rates as LR, optima as OPT
    rows, out = O.load(os.path.join(os.path.dirname(HERE), "24_tolerances", "results"), "single.json")["clouds"][name], {}
    for case in ("ideal", "1e4 atoms", "1e5 atoms"):
        p, x = OPT.point(name[3:], rows[case]["y"])
        s, e = p.settings(x), LR.Estimate(p, x, "default", **OPT.FINE)
        out[case] = next(t.rabi0_MHz for t in s.tones(p.model_at(s.B_G))[0] if t.name == "probe"), float(1e3 * e.weights @ e.cooling[:, 0] / e.weights.sum())
    return {k: ((v / out["ideal"][0]) ** 2, rate) for k, (v, rate) in out.items()}


def light_values(d):
    """the numbers of the section on light for several atoms"""
    q, held = d["light"]
    v, change = {}, light_change()
    if os.path.exists(os.path.join(RESULTS, "few.json")):
        few, many, one, line = few_partners()
        said = lambda q: "%.4f ± %.4f" % q if q[0] < 0.1 else "%.3f ± %.3f" % q
        v.update(few_clouds="%d" % few[0], few_n=said(few[1:]), many_clouds="%d" % many[0], many_n=said(many[1:]), few_none=said(one), few_line=said(line), few_over="%.0f" % (100 * (few[1] / line[0] - 1)), few_sigma="%.1f" % (abs(few[1] - line[0]) / np.hypot(few[2], line[1])))
    for name, tag in (("87 D2 clock, EOM", "clock"), ("87 D2 stretched, EOM", "stretched")):
        for case in ("1e4", "1e5"):
            v["light_%s_%s" % (tag, case)] = two(q[name][case + " atoms"][0])
            if case + " atoms" in held.get(name, {}):
                v["light_held_%s_%s" % (tag, case)] = two(held[name][case + " atoms"][0])
    for case, tag in (("ideal", "one"), ("1e4 atoms", "1e4"), ("1e5 atoms", "1e5")):
        v.update({"light_probe_" + tag: "%.1f" % change[case][0], "light_rate_" + tag: "%.0f" % change[case][1]})
        for (_, names), light in zip(LIGHT[1:], ("87", "85")):
            v["light_lead_%s_%s" % (light, tag)] = "%.1f" % (min(q[n][case][0] for n in names if "D2" in n) / min(q[n][case][0] for n in names if "D2" not in n))
    return v


CLOUDS14 = 4                                                       # the clouds of chapter 14 in the light for one atom, OCCUPIED_HELD of its run.py


def few_partners():
    """whether <n> of the clock pair with one EOM on the D2 line rises in proportion to the partners, in the light for one atom: (the clouds with few partners, <n> and its error), the same with many, <n> without partners in sites
    that keep as many axial levels (chapter 14, hot.json), and the straight line between the first and the last at the few partners, each with its error"""
    read = lambda f: O.load(os.path.join(os.path.dirname(HERE), "14_polarization", "results"), f)["rows"]
    name, mine = run.FEW, lambda rows, **more: next(r for r in rows if r["name"] == run.FEW and all(r[k] == v for k, v in more.items()))
    hot, out = mine(read("hot.json"), extinction_dB=None), []
    for r in O.load(RESULTS, "few.json")["rows"]:                  # with the clouds of chapter 14 at the same settings
        q, new, old = mine(read("occupied.json"), partners=r["partners"]), len(r["clouds"]), CLOUDS14
        out.append((new + old, (new * r["n_window"] + old * q["held"]) / (new + old), float(np.hypot(new * r["sem_window"], old * q["held_sem"])) / (new + old), r["partners"]))
    one, one_sem = hot["n_window"] + hot["adds"], float(np.hypot(hot["sem_window"], hot["sem"]))
    share = out[0][3] / out[1][3]
    return out[0][:3], out[1][:3], (one, one_sem), ((1 - share) * one + share * out[1][1], float(np.hypot((1 - share) * one_sem, share * out[1][2])))


def run_more_atoms():
    """the atoms of 85Rb for each of 87Rb from the same vapor"""
    return 0.7217 / 0.2783


FIGURES = {"fig1_sites": (sites_figure, ()), "fig2_clouds": (clouds_figure, ("clouds", "response")), "fig3_probe": (probe_figure, ("probe",)), "fig4_depth": (depth_figure, ("clouds",)), "fig5_radial": (radial_figure, ("long", "probe", "clouds")),
           "fig6_light": (light_figure, ("light",)), "figV1_half": (half_figure, ("probe",))}


# the numbers of the pages ---------------------------------------------------------------------------------------------------------------------
TAG = {"D2 tone": "d2_tone", "D1": "d1", "D1 stretched": "d1_stretched", "D2 stretched": "d2_stretched"}
two = lambda x: "%.3f" % x if x >= 0.0095 else "%.4f" % x


def before():
    """the clouds of the chapters before, with one atom in a site"""
    root = os.path.dirname(HERE)
    rows, pairs = O.load(os.path.join(root, "13_second_drive", "results"), "final.json")["lines"], O.load(os.path.join(root, "17_stretched_pair", "results"), "final.json")["pairs"]
    return {"D2 tone": next(q for q in rows["D2"]["rows"] if q["name"] == "second tone on the EOM"), "D1": next(q for q in rows["D1"]["rows"] if q["name"] == "without the pump"),
            "D1 stretched": pairs["along"]["home"], "D2 stretched": pairs["D2 along"]["home"]}


@lru_cache(maxsize=None)
def trajectory_test(T_uK, atoms=20000):
    """the collisions of one step of core.collisions for atoms in the axial ground level, over Eq. (23.2), and the quanta that they gain over the mean of Eq. (A1)"""
    p = clouds.problem("D1")
    S = TR.sites_for(p, clouds.design("D1"), 24, run.LEVELS, 2.0)
    q, rng = Partners(1, T_uK), np.random.default_rng(23)
    w = 2 * np.pi * q.r * q.rho
    r, a = np.interp(rng.random(atoms), np.cumsum(w) / np.sum(w), q.r), 2 * np.pi * rng.random(atoms)
    pos, vel, alive = np.column_stack([r * np.cos(a), r * np.sin(a)]), q.speed * rng.standard_normal((atoms, 2)), r < S.radii[-1]
    psi = np.zeros((atoms, S.D), complex)
    psi[:, 0] = 1.0
    col = CO.Collisions(Partners(3000, T_uK), (23, int(T_uK)))
    lost = col.step(S, psi, S.node(np.minimum(r, S.radii[-1])), pos, vel, alive, 1.0)
    hit = alive & (np.abs(psi[:, 0]) ** 2 < 1 - 1e-12)
    return (col.count + len(lost)) / alive.sum() / (3000 * q.rate(zero_point_um())), float((np.abs(psi[hit]) ** 2 @ S.level).mean()) / quanta(T_uK)


def slope(rows):
    """<n> per partner, from a weighted fit of a line to a cloud of Fig. 23.2a"""
    x, n, e = (np.array([r[k] for r in rows], float) for k in ("partners", "n_window", "sem_window"))
    return np.polyfit(x, n, 1, w=1 / e)[0]


def response_slope(q):
    """the right side of Eq. (23.3), from the occupation that a collision leaves"""
    t, n = np.array([0.0] + q["times_ms"]), np.array(q["n"][:1] + q["n"])
    return 1e-3 * pair_rate(200.0) * float(np.sum(0.5 * (n[1:] + n[:-1]) * np.diff(t)))


def slowdown(d, level=0.5):
    """by how much longer <n> takes to fall to the level with half the power of the probe, for each cloud, and by how much more than half of the photons an atom then scatters in the same time"""
    t, out = np.log(d["probe"]["times_ms"]), []
    when = lambda q: np.interp(-np.log(level), -np.log(q["n"]), t)
    for full, half in d["probe"]["clouds"].values():
        out.append((np.exp(when(half) - when(full)), 2 * np.interp(np.log(0.3), t, half["photons"]) / np.interp(np.log(0.3), t, full["photons"])))
    return np.array(out).T


def page_values(d):
    """the numbers that the pages quote: for each cloud n and P with the number of partners, the slope of <n>, <n> of a cloud of 10^4 atoms and the power, the photons and the delay of its probe"""
    E, sigma = CO.ENERGIES_UK, CO.table()[0]
    top = np.argmax(np.where(E > 150, sigma, 0))
    rate, heat = trajectory_test(100.0)
    v = dict(length="%.1f" % LENGTHS_MM[0], one_per_site="{:,.0f}".format(round(1 / per_site(1, LENGTHS_MM[0]), -2)), pair_ms="%.0f" % (1e3 / pair_rate(200.0)),
             quanta_200="%.1f" % quanta(200.0), floor="%.0f" % (trap.axial_frequency_kHz() / C.KHZ_PER_UK), resonance="%.0f" % E[top],
             peak="%.1f" % (sigma[top] / (8 * np.pi * (CO.LENGTH_A0 * C.A0 * 1e6) ** 2)), rate_check="%.0f" % np.ceil(100 * abs(rate - 1)), heat_check="%.0f" % np.ceil(100 * abs(heat - 1)),
             count="{:,}".format(run.COUNT), levels="%d" % run.LEVELS, elastic="%.0f" % (pair_rate(100.0)), uniform="%.1f" % (1e4 * 0.5e-3 * config.TRAP_WAVELENGTH_NM / (1e3 * LENGTHS_MM[0])),
             partners_1e4="%.1f" % partners_of(1e4, LENGTHS_MM[0]), partners_1e5="%.0f" % partners_of(1e5, LENGTHS_MM[0]), alone_1e3="%.0f" % (100 * alone(1e3, LENGTHS_MM[0])),
             alone_1e4="%.0f" % (100 * alone(1e4, LENGTHS_MM[0])))
    for name in ("D2 tone", "D2 stretched"):
        dark, rest = light_assisted(name)
        one, rows = depth_per_atom(name), d["clouds"]["clouds"][name]
        v.update({"assisted_" + TAG[name]: "%.0f" % (100 * dark), "rest_" + TAG[name]: "%.2f" % (100 * rest) if rest < 0.0095 else "%.1f" % (100 * rest), "depth_" + TAG[name]: "%.1f" % (1e4 * one),
                  "atoms100_" + TAG[name]: pages.nval(100 / one)})
        k = partners_of(100 / one, LENGTHS_MM[-1])
        v.update({"partners100_" + TAG[name]: "%.0f" % k if k >= 9.5 else "%.1f" % k, "n100_" + TAG[name]: two(rows[0]["n_window"] + k * slope(rows))})
    M = clouds.problem("D2 tone").model_at(clouds.problem("D2 tone").settings(clouds.design("D2 tone")).B_G)
    stronger = (M.S.a(1, (1, -1), (1, 0)) / M.S.a(1, (1, -1), (2, 0))) ** 2                 # the depth of the clock pair on |1,-1> -> |1',0> over that on the transition of the probe
    many = 100 / (stronger * depth_per_atom("D2 tone"))
    v.update({"eff_%g" % D: "%.0f" % (100 * storage(D)) for D in DEPTHS}, stronger="%.1f" % stronger, atoms100_strong=pages.nval(many), partners100_strong="%.0f" % partners_of(many, LENGTHS_MM[-1]))
    each = partners_of(1e4, LENGTHS_MM[0])
    for name, rows in d["clouds"]["clouds"].items():
        k = slope(rows)
        v["slope_" + TAG[name]] = "%.3f" % k
        v["n1e4_" + TAG[name]] = two(rows[0]["n_window"] + each * k)
        v.update({"n%d_%s" % (r["partners"], TAG[name]): two(r["n_window"]) for r in rows})
        v.update({"P%d_%s" % (r["partners"], TAG[name]): "%.0f" % (100 * r["P0"]) for r in rows})
    v["lost_20"] = "%.0f to %.0f" % tuple(f(100 * rows[-1]["lost_10ms"] for rows in d["clouds"]["clouds"].values()) for f in (min, max))
    if "response" in d:
        ratio = [response_slope(q) / slope(d["clouds"]["clouds"][n]) for n, q in d["response"]["clouds"].items()]
        v["response_count"] = "{:,}".format(d["response"]["count"])
        v["slope_check"] = "%.0f" % np.ceil(100 * max(abs(r - 1) for r in ratio))
    if "probe" in d:
        t = np.geomspace(0.05, 10.0, 400)
        for name in TAG:
            P, flux = tone(name)
            tag = TAG[name]
            v.update({"P_" + tag: "%.1f" % P, "flux_" + tag: pages.nval(flux), "first_" + tag: "%.1f" % scattered(d, name)(0.1),
                      "taken_" + tag: "%.0f" % (100 * (1 - behind(d, name, 1e4, t)[1].min())), "delay_" + tag: "%.2f" % (10.0 - behind(d, name, 1e4, 10.0)[0]),
                      "second_" + tag: "%.1f" % (100 * second_atom(name))})
        cold, each = scattering(d)
        t, T = radial(d, 10, 100.0)
        v.update(half_10="%.0f" % np.interp(-50.0, -T, t), cold_rate="%.1f" % cold, per_collision="%.0f" % each, recoil="%.2f" % (2 / 3 * TR.recoil_uK("D2")))
        if "long" in d:
            v["long_n"] = "%.2f" % np.mean([n for x, n in zip(d["long"]["times_ms"], d["long"]["n_t"]) if x >= 10])
        dark, rest = events(d)
        v.update(events_dark="%.0f" % dark, events_rest="%.0f" % (100 * rest), events_tone="%.0f" % events(d, "D2 tone")[1])
        v["delay_most"] = "%.0f" % np.ceil(max(10.0 - behind(d, name, 1e5, 10.0)[0] for name in TAG))
        v["second"] = "%.0f" % np.ceil(100 * max(second_atom(name) for name in TAG))
    if "light" in d:
        v.update(light_values(d))
    if "probe" in d:
        slow, more = slowdown(d)
        v.update(slow_low="%.1f" % slow.min(), slow_high="%.1f" % slow.max(), more="%.0f" % (100 * (more.max() - 1)))
    return v


def page_content():
    d = load("clouds", "response", "probe", "long")
    values = page_values(d)
    contents = lambda page: pages.contents_block(os.path.join(HERE, page))
    return pages.restrict(HERE, {"README.md": (dict(nav=pages.nav_block(HERE, "README.md")), values),
                                 "APPENDIX.md": (dict(nav=pages.nav_block(HERE, "APPENDIX.md"), contents=contents("APPENDIX.md")), values),
                                 "VALIDATION.md": (dict(nav=pages.nav_block(HERE, "VALIDATION.md")), values)})


if __name__ == "__main__":
    d = load("clouds", "response", "probe", "long")
    for name, (draw, needs) in FIGURES.items():
        if (not sys.argv[1:] or name in sys.argv[1:]) and all(k in d for k in needs):
            draw(d)
    if not sys.argv[1:]:
        pages.sync_all(HERE, page_content())
