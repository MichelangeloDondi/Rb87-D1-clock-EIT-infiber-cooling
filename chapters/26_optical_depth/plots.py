"""The figures of chapter 26 and the generated parts of its pages, all from the files in results/ that run.py writes:

    python plots.py

Fig. 26.1 (images/fig1_light.png): the light of the two beams along a cloud, and the photons that one atom takes from the probe.
Fig. 26.2 (images/fig2_cloud.png): <n> along the cloud against time, and the first and the last atoms.
Fig. 26.3 (images/fig3_atoms.png): <n> of the warmest atoms after 20 ms against the number of atoms, with the probe from one end and from both ends in turn.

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
from scipy.optimize import nnls                                    # noqa: E402
from scipy.special import j0, j1                                   # noqa: E402
from core import clouds, constants as C, curves, figures, optimize as O, pages, style, trap          # noqa: E402
from core.collisions import Partners                               # noqa: E402
import run                                                         # noqa: E402

CHAPTER = 26
IMAGES = os.path.join(HERE, "images")
RESULTS = run.RESULTS
NAMES = {"D2 tone": "D2 line, clock pair, second EOM tone", "D1 tone": "D1 line, clock pair, second EOM tone", "D1 laser": "D1 line, clock pair, pump laser", "D1": "D1 line, clock pair, no pump", "D2 stretched": "D2 line, stretched pair",
         "D1 stretched": "D1 line, stretched pair"}
LOOK = {"D2 tone": dict(color=style.COLOR["D2 line"], ls=style.DASHED), "D2 stretched": dict(color=style.COLOR["D2 line"], ls="-"), "D1 tone": dict(color=style.INK, ls=style.DASHED),
        "D1 stretched": dict(color=style.INK, ls="-"), "D1 laser": dict(color=style.OKABE_ITO["reddish_purple"], ls="-."), "D1": dict(color=style.OKABE_ITO["orange"], ls=":")}
TAG = {"D2 tone": "d2_tone", "D1 tone": "d1_tone", "D1 laser": "d1_laser", "D1": "d1", "D1 stretched": "d1_stretched", "D2 stretched": "d2_stretched"}
QUARTER = 0.25
DEPTH = 100.0                                                      # of the cloud of Figs. 26.1 and 26.2, on the transition of the probe
SLICES, STEP_MS, COOLING_MS = 200, 0.02, 20.0                      # of a march, and the time of cooling of a thick cloud
two = pages.two_figures


def load(*names):
    return {n: O.load(RESULTS, n + ".json") for n in names if os.path.exists(os.path.join(RESULTS, n + ".json"))}


# the light -----------------------------------------------------------------------------------------------------------------------------------
@lru_cache(maxsize=None)
def flux(name, which="probe"):
    """the photons per ms of a tone of a cloud at the atoms"""
    p = clouds.problem(name)
    s = p.settings(clouds.design(name))
    M = p.model_at(s.B_G)
    line = C.D1 if clouds.line(name) == "D1" else C.D2
    power = trap.power_W(next(t for t in s.tones(M)[0] if t.name == which).rabi0_MHz, 1.0) / M.S.dipole_ratio ** 2
    return 1e-3 * power * line["wavelength_nm"] * 1e-9 / (2 * np.pi * C.HBAR * C.C)


@lru_cache(maxsize=None)
def depth_per_atom(name, T_uK=200.0):
    """Eq. (23.5) of chapter 23: the resonant optical depth of one atom of the cloud for guided light on the transition of the probe"""
    q, a, line = Partners(1, T_uK), trap.core_radius_um(), C.D1 if clouds.line(name) == "D1" else C.D2
    p, ground = clouds.problem(name), clouds.home(name)
    M = p.model_at(p.settings(clouds.design(name)).B_G)
    light = np.where(q.r < a, j0(trap.U01 * q.r / a) ** 2, 0.0) / (np.pi * a ** 2 * j1(trap.U01) ** 2)
    return float(3 * (1e-3 * line["wavelength_nm"]) ** 2 / (2 * np.pi) * M.S.a(1, ground, (2, ground[1] + 1)) ** 2 * np.sum(2 * np.pi * q.r * q.rho * light) * q.r[1])


# one atom ------------------------------------------------------------------------------------------------------------------------------------
def smooth(t, y):
    """a curve through the values y at the times t, smooth in the logarithms of both, with the slope of its last two intervals beyond the last time"""
    u, v = np.log(t), np.log(y)
    curve, first, last = PchipInterpolator(u, v), (v[1] - v[0]) / (u[1] - u[0]), (y[-1] - y[-3]) / (t[-1] - t[-3])

    def at(x):
        q = np.log(np.maximum(x, 1e-9))
        inner = np.exp(np.where(q < u[0], v[0] + first * (q - u[0]), curve(np.clip(q, u[0], u[-1]))))
        return np.where(np.asarray(x) > t[-1], y[-1] + last * (np.asarray(x) - t[-1]), inner)
    return at


def at_power(d, name, power):
    return next(q for q in d["photons"]["clouds"][name] if q["power"] == power)


def occupation(q):
    """<n> of one atom at the effective times run.TIMES_MS. From run.LATE_MS on it is the mean between these times, which fluctuates less than the value at one of them"""
    return np.where(run.TIMES_MS >= run.LATE_MS[0], q["n_late"], q["n"])


def taken(d, name):
    """W_p and W_0 at the effective times run.TIMES_MS: the photons that an atom takes from the probe at its power, and those that it takes meanwhile from the other light on F = 1. An atom in
    a probe of the power f has taken W_p(tau) + W_0(tau) / f at the effective time tau = f t, Eq. (26.1), so that the clouds at two powers give both"""
    full, quarter = (np.array(at_power(d, name, f)["lower"]) for f in (1.0, QUARTER))
    other = np.maximum((quarter - full) / (1 / QUARTER - 1), 0.0)
    return full - other, other


GRID_TAU, GRID_F, TABLES = np.linspace(np.log(0.02), np.log(60.0), 500), np.linspace(np.log(1e-3), np.log(4.0), 300), {}          # of the tables of <n>


def cold(d, name):
    """<n> of the cold atoms against the power f of the probe over that of the design, a + b/f + c f: the other light heats as long as the cooling by the probe lasts, and a strong probe widens the narrow resonance.
    The three constants come from the clouds at the powers computed, and none is negative"""
    rows = d["photons"]["clouds"][name]
    f, n, e = (np.array([q[k] if k in q else 0.05 * q["n_late"] for q in rows], float) for k in ("power", "n_late", "n_late_sem"))
    a, b, c = nnls(np.column_stack([np.ones(len(f)), 1 / f, f]) / e[:, None], n / e)[0]
    return lambda x: a + b / x + c * x


def table(d, name):
    """ln<n> of an atom at the logarithms GRID_TAU of the effective time and GRID_F of the power of the probe over that of the design: smooth curves through the clouds at the three powers, whose late part follows cold"""
    rows = d["photons"]["clouds"][name]
    key = (name, tuple(q["n_late"] for q in rows))
    if key not in TABLES:
        at = {}
        for q in rows:
            n, e = occupation(q), np.where(run.TIMES_MS >= run.LATE_MS[0], q.get("n_late_sem", 0.0), q.get("n_sem", 0.0))
            s, w, _ = curves.fit(run.TIMES_MS, n, e, "falling", True, True) if np.ptp(n) else (run.TIMES_MS, n, 0.0)
            at[q["power"]] = np.interp(GRID_TAU, np.log(s), np.log(w))
        powers = sorted(at)
        between = PchipInterpolator(np.log(powers), np.array([at[f] for f in powers]), axis=0)
        hot = np.exp(between(np.clip(GRID_F, np.log(powers[0]), np.log(powers[-1]))))
        TABLES[key] = np.log(hot + (1 - hot / hot[:, :1]) * (cold(d, name)(np.exp(GRID_F))[:, None] - hot[:, -1:]))
    return TABLES[key]


def looked_up(q, tau, f):
    """<n> from a table at the effective times tau and the powers f"""
    a = np.clip((np.log(np.maximum(tau, 1e-9)) - GRID_TAU[0]) / (GRID_TAU[1] - GRID_TAU[0]), 0, len(GRID_TAU) - 1.001)
    b = np.clip((np.log(np.maximum(f, 1e-9)) - GRID_F[0]) / (GRID_F[1] - GRID_F[0]), 0, len(GRID_F) - 1.001)
    i, j = a.astype(int), b.astype(int)
    u, v = a - i, b - j
    return np.exp((1 - v) * ((1 - u) * q[j, i] + u * q[j, i + 1]) + v * ((1 - u) * q[j + 1, i] + u * q[j + 1, i + 1]))


def march(d, name, atoms, ends=False, end_ms=COOLING_MS, entry=1.0):
    """the probe through the cloud, slice by slice, Eq. (26.2): the times, the power of the probe in every slice over that of the design, and <n> of its atoms. The probe enters with the
    power entry. With ends it comes from both ends in turn, so quickly that an atom experiences the mean of the two"""
    t, W = run.TIMES_MS, taken(d, name)[0]
    G, h = smooth(t, np.maximum.accumulate(np.maximum(W, 1e-6))), 1e-3
    n = table(d, name)
    times, tau, each = np.arange(0.0, end_ms + STEP_MS / 2, STEP_MS), np.zeros(SLICES), atoms / SLICES / flux(name)
    power, warm = np.zeros((len(times), SLICES)), np.zeros((len(times), SLICES))

    def through(k):
        """the mean power within each slice of the optical depth k"""
        front = np.exp(-np.concatenate([[0.0], np.cumsum(k)[:-1]]))
        return front * np.where(k > 1e-9, -np.expm1(-k) / np.maximum(k, 1e-9), 1.0)
    for i in range(len(times)):
        k = each * (G(tau + h) - G(tau)) / h                                                     # photons per atom and effective ms: the same share of a stronger and of a weaker probe
        f = entry * (0.5 * (through(k) + through(k[::-1])[::-1]) if ends else through(k))
        power[i], warm[i] = f, looked_up(n, tau, f)
        tau = tau + f * STEP_MS
    return times, power, warm


def finer(d, name="D2 tone"):
    """<n> of the last atoms at the optical depth DEPTH, and with twice the slices and half the step"""
    global SLICES, STEP_MS
    atoms = DEPTH / depth_per_atom(name)
    coarse = march(d, name, atoms)[2][-1, -1]
    SLICES, STEP_MS = 2 * SLICES, 0.5 * STEP_MS
    try:
        return float(coarse), float(march(d, name, atoms)[2][-1, -1])
    finally:
        SLICES, STEP_MS = SLICES // 2, 2 * STEP_MS


def settled(d, name, power=1.0):
    """<n> of one atom at the end, the mean between run.LATE_MS, with the probe at this power"""
    return float(at_power(d, name, power)["n_late"])


def warmest(d, name, atoms, ends=False):
    """<n> of the warmest atoms of the cloud after COOLING_MS, the last ones for a probe from one end and the middle ones for a probe from both"""
    return float(march(d, name, atoms, ends)[2][-1].max())


def crossing(d, name):
    """N_c of Eq. (26.3), and the photons that a cold atom takes from the probe per ms"""
    W, t = taken(d, name)[0], run.TIMES_MS
    rate = (W[-1] - W[-3]) / (t[-1] - t[-3])
    return flux(name) / rate, rate


# the figures ---------------------------------------------------------------------------------------------------------------------------------
def light_figure(d):
    name = "D2 tone"
    atoms = DEPTH / depth_per_atom(name)
    times, power, _ = march(d, name, atoms, end_ms=20.0)
    fig, (ax, bx) = style.figure("two", 6.6, ncols=2)
    fig.subplots_adjust(left=0.075, right=0.985, bottom=0.17, top=0.80, wspace=0.24)
    x = (np.arange(SLICES) + 0.5) / SLICES
    q = np.array(d["photons"]["clouds"][name][0]["photons"]) - np.array(d["photons"]["clouds"][name][0]["lower"])
    lost = atoms * np.gradient(q, run.TIMES_MS).max() / flux(name, "control")          # of the control, at most
    ax.fill_between(x, 1 - lost * (1 - x), 1.0, color=style.COLOR["control"], alpha=0.5, lw=0)
    ax.plot(x, 1 - lost * (1 - x), color=style.COLOR["control"], lw=1.6)
    for ms, ls in ((1.0, style.DOTTED), (5.0, style.DASHED), (20.0, "-")):
        i = int(round(ms / STEP_MS))
        ax.plot(x, power[i], color=style.COLOR["probe"], lw=1.4, ls=ls)
    ax.set(xlim=(0, 1), ylim=(0, 1.08), xlabel="atoms passed by the probe / N", ylabel="power / power in front")
    fig.legend(handles=[Line2D([], [], color=style.COLOR["control"], lw=1.6, label="control, from the right")] + [Line2D([], [], color=style.COLOR["probe"], lw=1.4, ls=ls, label="probe after %g ms" % ms)
                                                                                                                   for ms, ls in ((1.0, style.DOTTED), (5.0, style.DASHED), (20.0, "-"))],
               loc="upper left", bbox_to_anchor=(0.05, 1.0), ncol=2, frameon=False, fontsize=style.TEXT_MIN_PT, columnspacing=1.4, handlelength=2.4)
    for cloud, look in LOOK.items():
        if cloud in d["photons"]["clouds"]:
            bx.plot(run.TIMES_MS, taken(d, cloud)[0], lw=1.4, **look)
    bx.set(xscale="log", yscale="log", xlim=(0.02, 15), ylim=(0.05, 60), xlabel="time (ms)", ylabel="photons taken from the probe")
    bx.set_xticks([0.1, 1, 10], ["0.1", "1", "10"])
    bx.set_yticks([0.1, 1, 10], ["0.1", "1", "10"])
    fig.legend(handles=[Line2D([], [], lw=1.4, label=NAMES[n].split(",")[0].replace(" line", "") + "," + NAMES[n].split(",")[1], **LOOK[n]) for n in LOOK], loc="upper right", bbox_to_anchor=(0.995, 1.0),
               ncol=2, frameon=False, fontsize=style.TEXT_MIN_PT, columnspacing=1.4, handlelength=2.4)
    for a, letter in ((ax, "a"), (bx, "b")):
        style.panel(a, letter, x=-0.10, y=1.03)
    figures.save(fig, IMAGES, "fig1_light", [os.path.join(RESULTS, "photons.json")])


def cloud_figure(d):
    name = "D2 tone"
    times, _, warm = march(d, name, DEPTH / depth_per_atom(name), end_ms=30.0)
    fig, (ax, bx) = style.figure("two", 6.6, ncols=2, width_ratios=(1.12, 1))
    fig.subplots_adjust(left=0.07, right=0.985, bottom=0.17, top=0.91, wspace=0.26)
    x = (np.arange(SLICES) + 0.5) / SLICES
    keep = slice(None, None, 10)
    mesh = ax.pcolormesh(x, times[keep], np.log10(warm[keep]), cmap="viridis", vmin=np.log10(0.03), vmax=np.log10(3.0), shading="gouraud", rasterized=True)
    lines = ax.contour(x, times[keep], warm[keep], levels=(0.06, 0.1, 0.5), colors="white", linewidths=0.9)
    ax.clabel(lines, fmt="%g", fontsize=style.TEXT_MIN_PT)
    bar = fig.colorbar(mesh, ax=ax, pad=0.02, ticks=np.log10([0.03, 0.1, 0.3, 1, 3]))
    bar.ax.set_yticklabels(["0.03", "0.1", "0.3", "1", "3"])
    bar.set_label("⟨n⟩")
    bar.ax.set_gid("decoration")
    ax.set(xlabel="atoms passed by the probe / N", ylabel="time (ms)", xlim=(0, 1), ylim=(0, 30))
    for cloud in ("D2 tone", "D2 stretched"):
        if cloud in d["photons"]["clouds"]:
            t, _, n = march(d, cloud, DEPTH / depth_per_atom(cloud), end_ms=30.0)
            for k, lw in ((0, 0.9), (-1, 2.0)):
                bx.plot(t[1:], n[1:, k], lw=lw, **LOOK[cloud])
    bx.set(yscale="log", xlim=(0, 30), ylim=(0.008, 4), xlabel="time (ms)", ylabel="⟨n⟩")
    bx.set_yticks([0.01, 0.1, 1], ["0.01", "0.1", "1"])
    ink = dict(color=style.COLOR["D2 line"])
    bx.legend(handles=[Line2D([], [], ls=style.DASHED, lw=1.4, label="clock pair", **ink), Line2D([], [], lw=1.4, label="stretched pair", **ink), Line2D([], [], lw=0.9, label="first atoms", **ink),
                       Line2D([], [], lw=2.0, label="last atoms", **ink)], loc="upper right", ncol=2, frameon=False, fontsize=style.TEXT_MIN_PT, columnspacing=1.4, handlelength=2.4)
    for a, letter in ((ax, "a"), (bx, "b")):
        style.panel(a, letter, x=-0.10, y=1.03)
    figures.save(fig, IMAGES, "fig2_cloud", [os.path.join(RESULTS, "photons.json")])


ATOMS = np.concatenate([np.geomspace(1e5, 1.2e6, 6)[:-1], np.geomspace(1.2e6, 3e7, 36)])


def atoms_figure(d):
    fig, axs = style.figure("two", 7.2, ncols=2, sharey=True)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.155, top=0.73, wspace=0.08)
    for ax, ends, letter in zip(axs, (False, True), "ab"):
        for cloud, look in LOOK.items():
            if cloud in d["photons"]["clouds"]:
                s, w = curves.through(np.log(ATOMS), np.log([warmest(d, cloud, N, ends) for N in ATOMS]))
                ax.plot(np.exp(s), np.exp(w), lw=1.4, **look)
                N = DEPTH / depth_per_atom(cloud)
                ax.plot([N], [warmest(d, cloud, N, ends)], marker="o", ms=4.5, color=look["color"], mfc="white" if look["ls"] != "-" else look["color"], zorder=5)
        ax.set(xscale="log", yscale="log", xlim=(ATOMS[0], ATOMS[-1]), ylim=(0.007, 3), xlabel="atoms in the cloud")
        ax.set_yticks([0.01, 0.1, 1], ["0.01", "0.1", "1"])
        ax.set_title("probe from both ends in turn" if ends else "probe from one end", fontsize=style.LABEL_PT, pad=5)
        style.panel(ax, letter, x=-0.03, y=1.03)
    axs[0].set_ylabel("⟨n⟩ of the warmest atoms")
    fig.legend(handles=[Line2D([], [], lw=1.4, label=NAMES[n], **LOOK[n]) for n in LOOK], loc="upper center", ncol=2, frameon=False, fontsize=style.TICK_PT, columnspacing=1.8, handlelength=2.4)
    figures.save(fig, IMAGES, "fig3_atoms", [os.path.join(RESULTS, "photons.json")])


FIGURES = {"fig1_light": light_figure, "fig2_cloud": cloud_figure, "fig3_atoms": atoms_figure}

# the numbers of the pages --------------------------------------------------------------------------------------------------------------------------
def page_values(d):
    """the numbers that the pages quote: for each cloud the flux of the probe, what a cold atom takes from it, N_c, <n> of one atom and of the last atoms, and the light along the cloud"""
    v = dict(depth="%.0f" % DEPTH, atoms_most=pages.sci(ATOMS[-1], 0), count="{:,}".format(run.COUNT), slices="%d" % SLICES, step="%g" % STEP_MS, cooling="%.0f" % COOLING_MS,
             control_over_probe="%.0f" % (flux("D2 tone", "control") / flux("D2 tone")))
    at = lambda ms: int(round(ms / STEP_MS))
    for name in d["photons"]["clouds"]:
        tag, (Nc, rate), atoms = TAG[name], crossing(d, name), DEPTH / depth_per_atom(name)
        _, power, warm = march(d, name, atoms)
        v.update({"flux_" + tag: pages.sci(flux(name), 1), "rate_" + tag: two(rate) if rate < 0.95 else "%.1f" % rate, "Nc_" + tag: pages.nval(Nc), "settled_" + tag: two(settled(d, name)),
                  "quarter_" + tag: two(settled(d, name, QUARTER)), "atoms_" + tag: pages.nval(atoms), "first_20_" + tag: two(warm[-1, 0]), "last_20_" + tag: two(warm[-1, -1]),
                  "mean_20_" + tag: two(warm[-1].mean()), "last_10_" + tag: two(warm[at(10.0), -1]), "end_" + tag: "%.0f" % (100 * power[-1, -1])})
        if name == "D2 tone":
            q = at_power(d, name, 1.0)
            other = np.gradient(np.array(q["photons"]) - np.array(q["lower"]), run.TIMES_MS).max()
            v.update(end_1ms="%.0f" % (100 * power[at(1.0), -1]), end_20ms="%.0f" % (100 * power[-1, -1]), control_lost="%.0f" % np.ceil(100 * atoms * other / flux(name, "control")))
            coarse, fine = finer(d)
            v["finer"] = "%.0f" % max(1, np.ceil(100 * abs(fine / coarse - 1)))
            strong = march(d, name, atoms, entry=2.0)[2][-1]
            v["first_double_" + tag], v["last_double_" + tag] = two(strong[0]), two(strong[-1])
            M = clouds.problem(name).model_at(clouds.problem(name).settings(clouds.design(name)).B_G)
            v.update({"again_" + tag: "%.0f" % (100 * reabsorbed(name, 6e5, 10.0)), "again_d2_stretched": "%.0f" % (100 * reabsorbed("D2 stretched", 6e5, 10.0))})
            v["atoms_strong"] = pages.nval(atoms * (M.S.a(1, (1, -1), (2, 0)) / M.S.a(1, (1, -1), (1, 0))) ** 2)
    if "transitions" in d:
        q = d["transitions"]["probe_photons_per_ms"]
        show = lambda x: "%.1f" % x if x >= 0.95 else two(x)
        v.update({"rest_%s_%s" % (key, TAG[n]): show(q[n][case]) for n in q for key, case in (("all", "every transition"), ("without", "without them"))}, rest_um="%.0f" % d["transitions"]["r_um"],
                 rest_atoms="%d" % d["transitions"]["atoms"])
    names = list(d["photons"]["clouds"])
    double = [(np.array(at_power(d, n, 2.0)["lower"]), taken(d, n)) for n in names]                    # Eq. (26.1) against the clouds at twice the power, which it does not use
    v["photon_check"] = "%.0f" % np.ceil(100 * max(abs((W[0] + W[1] / 2)[-1] / q[-1] - 1) for q, W in double))
    hot = [at_power(d, n, 1.0)["n"][k] / at_power(d, n, f)["n"][k] for n in names for f in (QUARTER, 2.0) for k in range(len(run.TIMES_MS)) if at_power(d, n, 1.0)["n"][k] > 0.2]
    v["scaling"] = "%.1f" % max(max(hot), 1 / min(hot))
    v.update({"lost_%s" % TAG[n]: "%.0f" % (100 * (1 - at_power(d, n, 1.0)["trapped"])) for n in names})
    if "D1 tone" in d["photons"]["clouds"]:                        # both lines in the light of one EOM with a second drive
        v.update(more_d1="%.0f" % (crossing(d, "D1 tone")[0] / crossing(d, "D2 tone")[0]))
    if "D1" in d["photons"]["clouds"]:
        v.update(flux_ratio_d1="%.1f" % (flux("D1") / flux("D2 tone")))
    return v


def reabsorbed(name, atoms, length_mm, T_uK=200.0):
    """the largest share of the scattered photons that another atom absorbs, Eq. (A5) of chapter 23 times the resonant cross section of the probe transition"""
    q, line, ground = Partners(1, T_uK), C.D1 if clouds.line(name) == "D1" else C.D2, clouds.home(name)
    M = clouds.problem(name).model_at(clouds.problem(name).settings(clouds.design(name)).B_G)
    sigma_r = np.sqrt(np.sum(2 * np.pi * q.r ** 3 * q.rho) * q.r[1] / 2)
    column = atoms / (np.sqrt(2 * np.pi) * 1e3 * length_mm) * np.sqrt(np.pi) / (8 * sigma_r)
    return float(column * 3 * (1e-3 * line["wavelength_nm"]) ** 2 / (2 * np.pi) * M.S.a(1, ground, (2, ground[1] + 1)) ** 2)


def photons_block(d):
    """Table 26.1: one atom and the probe of each cloud"""
    rows = ["| Cloud | photons of the probe per ms | taken by a cold atom per ms | N_c | atoms for the optical depth %.0f |" % DEPTH, "|---|---|---|---|---|"]
    for name in d["photons"]["clouds"]:
        Nc, rate = crossing(d, name)
        rows.append("| %s | %s | %s | %s | %s |" % (NAMES[name], pages.sci(flux(name), 1), two(rate) if rate < 0.95 else "%.1f" % rate, pages.nval(Nc), pages.nval(DEPTH / depth_per_atom(name))))
    return "\n".join(rows)


def page_content():
    d = load("photons", "transitions")
    values = page_values(d)
    contents = lambda page: pages.contents_block(os.path.join(HERE, page))
    return pages.restrict(HERE, {"README.md": (dict(nav=pages.nav_block(HERE, "README.md")), values),
                                 "APPENDIX.md": (dict(nav=pages.nav_block(HERE, "APPENDIX.md"), contents=contents("APPENDIX.md"), photons=photons_block(d)), values),
                                 "VALIDATION.md": (dict(nav=pages.nav_block(HERE, "VALIDATION.md"), contents=contents("VALIDATION.md")), values)})


if __name__ == "__main__":
    d = load("photons", "transitions")
    for name, draw in FIGURES.items():
        if (not sys.argv[1:] or name in sys.argv[1:]) and "photons" in d:
            draw(d)
    if not sys.argv[1:]:
        pages.sync_all(HERE, page_content())
