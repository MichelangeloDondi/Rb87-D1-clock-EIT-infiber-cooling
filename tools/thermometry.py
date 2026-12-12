#!/usr/bin/env python3
"""Sideband thermometry of the axial motion inside the fiber (docs/THERMOMETRY.md): the Raman spectrum that the trapped cloud of chapter 10
should show before and after the cooling, the ratio of its sidebands, and what limits the reading of <n> from it.

    python tools/thermometry.py              images/thermometry.json, and the figure images/thermometry.pdf and .png drawn from it
    python tools/thermometry.py --draw       the figure again from images/thermometry.json
    python tools/thermometry.py --self-test  the identities that the page rests on, without the model of the cloud

The transition. Two counter-propagating Raman beams along the fiber, far detuned from 5P1/2, drive |1,-1> -> |2,+1> of the clock pair. Their
wave vectors differ by 2k of a 795 nm photon, so that the axial Lamb-Dicke parameter of the transition is eta_R(r) = 2 eta p(r)^-1/4 at the
distance r from the axis, with eta that of one 795 nm photon on the axis and p(r) the profile of the guided mode (core.trap, core.cloud). Both
beams are guided, so that the two-photon Rabi frequency is Omega p(r). A pulse of envelope Omega w(t) / max(w), of area A = Omega int w dt /
max(w), transfers an atom from the axial level n to the level m with the probability, to second order in A (a weak pulse),

    P_nm(delta) = (A / 2)^2 p(r)^2 |<m| exp(i eta_R (a + a^dag)) |n>|^2 |F(delta - delta_nm)|^2,                                    (1)

with delta_nm = (E_m - E_n) / h the frequency of the transition between the bound levels of the local site (core.cloud._axial_levels) and
F the Fourier transform of w normalized to F(0) = 1, here a Blackman window of duration TAU_US, whose side lobes fall below 1e-5 of its
peak beyond 3 / TAU_US. The matrix element is that of the harmonic oscillator (coupling2). The spectrum is Eq. (1) summed over the atoms, in
units of (A / 2)^2, so that the carrier of an atom on the axis in the Lamb-Dicke limit has the peak 1.

The ratio. The area of a sideband, its integral over delta, is independent of the pulse shape and, by Parseval's theorem, of how the
resonance of the atom moves during the pulse as it moves across the core: int |F|^2 d delta is the same for every line. The ratio of the
area of the red sideband (m = n - 1) to that of the blue one (m = n + 1) is, for one site with the populations p_n,

    R = sum_n p_n M_n,n-1 / sum_n p_n M_n,n+1,         M_nm = |<m| exp(i eta_R (a + a^dag)) |n>|^2 = M_mn,                         (2)

and for a thermal distribution p_n+1 = q p_n detailed balance gives R = q = <n> / (<n> + 1) exactly, at every eta_R. For other
distributions R = <n> / (<n> + 1) to order eta_R^2. Across the cloud the areas sum over the sites, each weighted by p(r)^2 eta_R(r)^2, so that
<n>_R = R / (1 - R) is a weighted mean of the local <n>; its bias against the mean over the atoms is computed for the cloud before the
cooling and after 10 ms.

The populations. Before the cooling the atoms are those of Eq. (2) of core.cloud for the default start: at the radius r with the weight
P(r) dr, and thermal at the axial temperature of the start in the bound levels of the site there. After 10 ms they are the orbits of chapter
10 (10_trajectories/results/trajectories.json), each with its weight and its mean occupation <n>_o after 10 ms, spread over the radii it
passes in proportion to the time it spends there (core.orbits.thermal_orbits), and with the thermal distribution of its <n>_o in the local
site. That distribution is an assumption: chapter 10 records the mean occupation of each orbit, and Eq. (2) holds at the order eta_R^2
whatever the distribution.

The budget. With the pulse that transfers BLUE_TRANSFER at the peak of the blue sideband after the cooling, each atom scatters on average
Gamma A / Delta_R photons from the two beams of equal power at the detuning Delta_R from 5P1/2, with the dipole factors of order one; about
half of them leave it in F = 2, a background b per atom. RAMAN_DETUNING_GHZ is the detuning at which b is BACKGROUND_SHARE of the transfer at
the peak of the red sideband, and the atoms per point that measure that transfer to PRECISION are N = (P_r + 2 b) / (PRECISION^2 P_r^2), the
binomial variance of the red point and of the background point measured apart.
"""
import argparse
import json
import os
import sys

os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np                                                                       # noqa: E402
from scipy.integrate import trapezoid                                                    # noqa: E402
from scipy.special import eval_genlaguerre, gammaln                                      # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from core import style                                                                   # noqa: E402

IMAGES = os.path.join(ROOT, "images")
RESULTS = os.path.join(IMAGES, "thermometry.json")
TRAJECTORIES = os.path.join(ROOT, "10_trajectories", "results", "trajectories.json")
OPTIMUM = os.path.join(ROOT, "10_trajectories", "results", "optimum.json")
TAU_US = 50.0                          # the duration of the Blackman pulse
BLUE_TRANSFER = 0.2                    # the transfer at the peak of the blue sideband after the cooling, within the weak-pulse limit
BACKGROUND_SHARE = 0.1                 # the background from scattering, as a share of the transfer at the peak of the red sideband
PRECISION = 0.2                        # the relative uncertainty of the red point that the atom number is sized for
TABLE_MS = (0.1, 0.3, 1.0, 3.0, 10.0)  # the cooling times of the table of the page
SPAN_KHZ, STEP_KHZ = 450.0, 0.25       # the half width and the step of the spectrum
EDGE_KHZ = 80.0                        # the red and blue sidebands are read beyond this distance from the carrier


# the identities ------------------------------------------------------------------------------------------------------------------------------
def coupling2(n, m, eta):
    """M_nm = |<m| exp(i eta (a + a^dag)) |n>|^2 of the harmonic oscillator, symmetric in n and m:
    exp(-eta^2) eta^(2 d) (n_< ! / n_> !) L_{n_<}^(d)(eta^2)^2 with d = |m - n|"""
    n, m = np.broadcast_arrays(np.asarray(n), np.asarray(m))
    lo, d = np.minimum(n, m), np.abs(m - n)
    x = np.asarray(eta, dtype=float) ** 2
    log = -x + d * np.log(x) + gammaln(lo + 1) - gammaln(lo + d + 1)
    return np.exp(log) * eval_genlaguerre(lo, d, x) ** 2


def blackman(tau_us, f_kHz):
    """|F(f)|^2 of the Blackman window of duration tau_us at the frequencies f_kHz, with F(0) = 1"""
    t = np.linspace(0.0, tau_us, 1601)
    w = 0.42 - 0.5 * np.cos(2 * np.pi * t / tau_us) + 0.08 * np.cos(4 * np.pi * t / tau_us)
    f = np.atleast_1d(np.asarray(f_kHz, dtype=float))
    F = trapezoid(w[None, :] * np.exp(2j * np.pi * 1e-3 * f[:, None] * t[None, :]), t, axis=1) / trapezoid(w, t)
    return np.abs(F) ** 2


def areas(pn, eta):
    """the areas of the red and blue sidebands of one site, in units of (A / 2)^2, for the populations pn of its bound levels: the blue
    sideband counts the transitions to bound levels only"""
    n = np.arange(len(pn))
    red = float(np.sum(pn[1:] * coupling2(n[1:], n[1:] - 1, eta)))
    blue = float(np.sum(pn[:-1] * coupling2(n[:-1], n[:-1] + 1, eta)))
    return red, blue


def thermal(nbar, levels):
    """the thermal populations of mean occupation nbar over the first levels, renormalized there"""
    q = nbar / (1.0 + nbar)
    p = q ** np.arange(levels)
    return p / p.sum()


def self_test():
    ok = True

    def check(name, cond):
        nonlocal ok
        ok &= bool(cond)
        print("%s %s" % ("PASS" if cond else "FAIL", name))
    # the matrix elements: unitarity of the displacement over a long ladder, symmetry, and the Lamb-Dicke limit
    eta = 0.3
    check("the couplings out of a level sum to one", abs(coupling2(4, np.arange(200), eta).sum() - 1) < 1e-12)
    check("the couplings are symmetric in n and m", abs(coupling2(3, 5, eta) - coupling2(5, 3, eta)) < 1e-15)
    check("the first sideband is eta^2 (n + 1) in the Lamb-Dicke limit", abs(coupling2(2, 3, 1e-3) / (1e-6 * 3) - 1) < 1e-5)
    # Eq. (2): the ratio of a thermal distribution is q at any eta, and that of another distribution only to order eta^2
    for eta in (0.05, 0.22, 0.6):
        red, blue = areas(thermal(0.7, 400), eta)
        check("thermal ratio <n>/(<n> + 1) at eta = %g" % eta, abs(red / blue - 0.7 / 1.7) < 1e-10)
    p = np.zeros(400)
    p[[0, 2]] = 0.9, 0.1                                               # a mean occupation of 0.2 that is not thermal
    for eta, tol in ((0.01, 1e-3), (0.22, 0.1)):
        red, blue = areas(p, eta)
        check("non-thermal ratio within %g of <n>/(<n> + 1) at eta = %g" % (tol, eta), abs(red / blue / (0.2 / 1.2) - 1) < tol)
    # Parseval: the area of a line does not depend on its position or on the motion of the resonance during the pulse
    f = np.arange(-2000.0, 2000.0, 0.5)
    t = np.linspace(0.0, TAU_US, 1601)
    w = 0.42 - 0.5 * np.cos(2 * np.pi * t / TAU_US) + 0.08 * np.cos(4 * np.pi * t / TAU_US)
    chirp = 2 * np.pi * 1e-3 * 30.0 * np.sin(2 * np.pi * t / 80.0) * 80.0 / (2 * np.pi)          # a resonance moving by 30 kHz
    F = trapezoid(w[None, :] * np.exp(2j * np.pi * 1e-3 * f[:, None] * t[None, :] + 1j * chirp[None, :]), t, axis=1)
    moving = trapezoid(np.abs(F / trapezoid(w, t)) ** 2, f)
    still = trapezoid(blackman(TAU_US, f), f)
    check("the area of a line is unchanged by a moving resonance (Parseval)", abs(moving / still - 1) < 1e-3)
    check("the Blackman window keeps its side lobes below 1e-5 beyond 3 / tau", blackman(TAU_US, np.arange(3e3 / TAU_US, 1000.0, 0.5)).max() < 1e-5)
    return 0 if ok else 1


# the cloud -----------------------------------------------------------------------------------------------------------------------------------
def sites():
    """the radii of the table of core.cloud, the bound levels of the local site at each (kHz above its ground level), the profile p(r) and
    the Lamb-Dicke parameter eta_R(r) of the Raman transition"""
    from core import cloud, trap
    radii, levels = cloud._axial_levels()
    p = np.array([float(trap.profile(r)) for r in radii])
    eta = 2 * trap.lamb_dicke() * p ** -0.25
    return radii, [np.asarray(E) for E, _ in levels], p, eta


def before(start="default"):
    """the weights of the radii and the populations of the bound levels at each, before the cooling: Eq. (2) of core.cloud, thermal at the
    axial temperature of the start"""
    from core import cloud, constants as K, parameters as par
    radii, levels, _, _ = sites()
    T_ax = par.STARTS[start][1]
    dr = np.gradient(radii)
    W = np.array([cloud.radial_density(r, start) for r in radii]) * dr
    pops = []
    for E in levels:
        b = np.exp(-E / (K.KHZ_PER_UK * T_ax))
        pops.append(b / b.sum())
    return W / W.sum(), pops


def after():
    """the weights of the radii and the populations of the bound levels at each, after 10 ms: each orbit of chapter 10 spread over its
    radii in proportion to the time it spends there, with the thermal distribution of its mean occupation"""
    from core import orbits, parameters as par
    radii, levels, _, _ = sites()
    with open(TRAJECTORIES) as f:
        done = json.load(f)
    paths, _ = orbits.thermal_orbits(par.STARTS[done["start"]][0])
    W = np.zeros(len(radii))
    mean = np.zeros(len(radii))                      # the weighted <n> at each radius
    for o in done["orbits"]:
        path = min(paths, key=lambda q: abs(q["E_uK"] - o["E_uK"]) + abs(q["L"] - o["L"]))
        assert abs(path["E_uK"] - o["E_uK"]) < 1e-6 * max(1.0, o["E_uK"]) and abs(path["L"] - o["L"]) < 1e-9 + 1e-6 * o["L"]
        idx = np.abs(np.asarray(path["r_um"])[:, None] - radii[None, :]).argmin(axis=1)
        share = np.bincount(idx, minlength=len(radii)) / len(idx)
        W += o["weight"] * share
        mean += o["weight"] * share * o["n_10ms"]
    keep = W > 0
    mean[keep] /= W[keep]
    pops = [thermal(mean[i], len(E)) for i, E in enumerate(levels)]
    return W / W.sum(), pops


def spectrum(W, pops, tau_us=TAU_US):
    """the spectrum of Eq. (1) per atom against delta (kHz), in units of (A / 2)^2: the carrier and the first and second sidebands of every
    bound level at every radius; and the areas of the red and blue sidebands, the mean occupation and the Raman reading <n>_R"""
    radii, levels, p, eta = sites()
    grid = np.arange(-SPAN_KHZ, SPAN_KHZ + STEP_KHZ / 2, STEP_KHZ)
    lines = np.zeros(len(grid))
    red = blue = nbar = 0.0
    for i, E in enumerate(levels):
        if W[i] <= 0:
            continue
        pn, n = pops[i], np.arange(len(E))
        r_i, b_i = areas(pn, eta[i])
        red, blue, nbar = red + W[i] * p[i] ** 2 * r_i, blue + W[i] * p[i] ** 2 * b_i, nbar + W[i] * float(np.sum(n * pn))
        for d in (-2, -1, 0, 1, 2):
            m = n + d
            ok = (m >= 0) & (m < len(E))
            pos = E[m[ok]] - E[n[ok]]
            s = W[i] * p[i] ** 2 * pn[ok] * coupling2(n[ok], m[ok], eta[i])
            k = np.rint((pos + SPAN_KHZ) / STEP_KHZ).astype(int)
            inside = (k >= 0) & (k < len(grid))
            np.add.at(lines, k[inside], s[inside])
    kernel = blackman(tau_us, np.arange(-SPAN_KHZ, SPAN_KHZ + STEP_KHZ / 2, STEP_KHZ))
    S = np.convolve(lines, kernel, mode="same")
    R = red / blue
    return dict(delta_kHz=grid, S=S, red=red, blue=blue, ratio=R, nbar=nbar, nbar_R=R / (1 - R))


def run():
    """compute the two spectra, the readings and the budget, write images/thermometry.json and draw the figure"""
    from core import constants as K, orbits, parameters as par, trap, cloud
    with open(OPTIMUM) as f:
        opt = json.load(f)
    radii, levels, p, eta = sites()
    first = np.array([E[1] - E[0] for E in levels])
    out = {"tau_us": TAU_US, "eta_R": float(eta[0]), "omega_z_kHz": float(trap.axial_frequency_kHz()),
           "omega_z_cut_kHz": float(np.interp(cloud.cut_radius_um(), radii, first)),
           "carrier_leak": float(blackman(TAU_US, [np.interp(cloud.cut_radius_um(), radii, first)])[0])}
    paths, _ = orbits.thermal_orbits(par.STARTS["default"][0])
    w = np.array([q["weight"] for q in paths])
    T = np.array([q["period_us"] for q in paths])
    order = np.argsort(T)
    cum = np.cumsum(w[order]) / w.sum()
    out["radial_period_us"] = [float(T[order][np.searchsorted(cum, x)]) for x in (0.1, 0.5, 0.9)]
    spectra = {}
    for name, (W, pops) in (("before", before()), ("after", after())):
        s = spectrum(W, pops)
        red_side, blue_side = s["delta_kHz"] < -EDGE_KHZ, s["delta_kHz"] > EDGE_KHZ
        keep = slice(0, None, 4)                                         # the spectrum on a 1 kHz grid, which the figure draws
        spectra[name] = dict(delta_kHz=s["delta_kHz"][keep].round(2).tolist(), S=[float("%.4g" % x) for x in s["S"][keep]])
        out[name] = dict(nbar=s["nbar"], ratio=s["ratio"], nbar_R=s["nbar_R"], bias=s["nbar_R"] / s["nbar"] - 1,
                         red_peak=float(s["S"][red_side].max()), blue_peak=float(s["S"][blue_side].max()),
                         carrier_peak=float(s["S"].max()))
    a = out["after"]
    A = 2 * np.sqrt(BLUE_TRANSFER / a["blue_peak"])                     # the pulse area that transfers BLUE_TRANSFER at the blue peak
    P_r = (A / 2) ** 2 * a["red_peak"]
    gamma_GHz = K.D1["gamma_MHz"] * 1e-3
    detuning = 0.5 * gamma_GHz * A / (BACKGROUND_SHARE * P_r)             # Delta_R / 2 pi (GHz) at which b = BACKGROUND_SHARE P_r
    b = BACKGROUND_SHARE * P_r
    out["budget"] = dict(blue_transfer=BLUE_TRANSFER, pulse_area=float(A), red_transfer=float(P_r), raman_detuning_GHz=float(detuning),
                         background=float(b), atoms_per_point=float((P_r + 2 * b) / (PRECISION ** 2 * P_r ** 2)),
                         atoms_per_point_clean=float(1 / (PRECISION ** 2 * P_r)), precision=PRECISION)
    t = np.array(opt["times_us"]) * 1e-3
    n_t, sem_t = np.array(opt["n_t"]), np.array(opt["sem_t"])
    out["spectra"] = spectra
    out["table"] = [dict(t_ms=x, nbar=float(np.interp(x, t, n_t)), sem=float(np.interp(x, t, sem_t))) for x in TABLE_MS]
    out["lost_10ms"], out["P0_10ms"] = opt["lost_10ms"], opt["P0_10ms"]
    with open(RESULTS, "w") as f:
        json.dump(out, f, indent=1)
        f.write("\n")
    draw()
    return out


def draw():
    """the figure of docs/THERMOMETRY.md, from images/thermometry.json and the curve <n>(t) of chapter 10: (a) the spectra before and
    after 10 ms, (b) the ratio of the areas against the cooling time"""
    from core import figures
    with open(RESULTS) as f:
        out = json.load(f)
    with open(OPTIMUM) as f:
        opt = json.load(f)
    spectra = {k: {q: np.array(v) for q, v in s.items()} for k, s in out["spectra"].items()}
    t, n_t, sem_t = np.array(opt["times_us"]) * 1e-3, np.array(opt["n_t"]), np.array(opt["sem_t"])
    style.setup()
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, 6.6 * style.CM))
    ax = fig.add_axes([0.075, 0.17, 0.5, 0.74])
    floor = 1e-6
    for name, ls, color, label in (("before", style.DASHED, style.MUTED, "before the cooling"),
                                   ("after", "-", style.COLOR["master equation"], "after 10 ms of cooling")):
        s = spectra[name]
        ax.plot(s["delta_kHz"], np.maximum(s["S"], floor), ls=ls, color=color, lw=style.DATA_PT, label=label)
    top = 3e-2                                                           # the marks of the axial frequency on the axis end below the labels
    for x, label in ((-out["omega_z_kHz"], "−ω$_z$"), (out["omega_z_kHz"], "ω$_z$")):
        ax.plot([x, x], [1e-5, top], color=style.LIGHT, lw=style.FRAME_PT, ls=(0, (1, 1.5)), zorder=0)
        ax.text(x, 1.3 * top, label, ha="center", va="bottom", fontsize=style.TEXT_MIN_PT)
    ax.set(yscale="log", xlim=(-SPAN_KHZ, SPAN_KHZ), ylim=(1e-5, 10.0), xlabel="two-photon detuning δ/2π (kHz)",
           ylabel="transfer per atom, units of (A/2)²")
    kw = dict(fontsize=style.TEXT_MIN_PT, ha="center", va="bottom")
    ax.text(-190, 0.06, "red\nsideband", **kw)
    ax.text(190, 0.06, "blue\nsideband", **kw)
    ax.text(0, 0.75, "carrier", **kw)
    ax.set_yticks([10.0 ** k for k in range(-5, 1)])
    ax.legend(loc="upper left", ncol=2, fontsize=style.TEXT_MIN_PT, bbox_to_anchor=(0.0, 1.0))
    style.panel(ax, "a")
    bx = fig.add_axes([0.69, 0.17, 0.29, 0.74])
    r = n_t / (1 + n_t)
    lo, hi = (n_t - sem_t) / (1 + n_t - sem_t), (n_t + sem_t) / (1 + n_t + sem_t)
    bx.fill_between(t, lo, hi, color=style.LIGHT, lw=0)
    bx.plot(t, r, color=style.COLOR["master equation"], lw=style.DATA_PT, label="⟨n⟩/(⟨n⟩ + 1), chapter 10")
    for k, (x, name) in enumerate(((0.0, "before"), (10.0, "after"))):           # one point per call: the check samples along a line
        bx.plot([x], [out[name]["ratio"]], ls="none", marker="o", mfc="white", mec=style.COLOR["master equation"], ms=4.5,
                label="ratio of the areas, Eq. (2)" if k == 0 else None)
    bx.set(yscale="log", xlim=(-0.3, 10.5), ylim=(8e-3, 1.0), xlabel="cooling time (ms)", ylabel="red area / blue area")
    bx.legend(loc="upper right", fontsize=style.TEXT_MIN_PT)
    style.panel(bx, "b", y=1.05)
    figures.save(fig, IMAGES, "thermometry", [OPTIMUM, TRAJECTORIES, RESULTS])


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--draw", action="store_true")
    args = ap.parse_args()
    if args.self_test:
        return self_test()
    if args.draw:
        draw()
        return 0
    out = run()
    print(json.dumps({k: v for k, v in out.items() if k not in ("table", "spectra")}, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
