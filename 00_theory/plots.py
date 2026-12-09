"""The figures of chapter 0 and the generated parts of its pages, from results/theory.json, which run.py writes:

    python plots.py

Closed forms are drawn in the color of core.style for closed forms, and the eigenvalues of the non-Hermitian Hamiltonian, which check
them, as black markers. The page is split (core.pages.form_content): README.md holds what the theory establishes, the table of the closed
forms at the settings of the illustration and every figure with a short caption, and the pages of details/ hold the derivations, each with
its full captions (PAGES), and the validation. The tables and the numbers quoted on the pages are rewritten by core/pages.py from
page_content(), which checks.py compares with the pages.
"""
import os
import sys
import numpy as np
from matplotlib.lines import Line2D

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)
import config                                                            # noqa: E402
from core import style, figures, pages, optimize, trap, threelevel as T, dressed as Dm    # noqa: E402
from run import RESULTS                                    # noqa: E402

IMAGES = os.path.join(HERE, "images")
SOURCE = [os.path.join(RESULTS, "theory.json")]
# the pages of the chapter and the generated blocks of each; every page also quotes the values it marks (core.pages.restrict)
PAGES = {"README.md": ("illustration",), "details/MODEL.md": (), "details/DRESSED_STATES.md": (), "details/MOTION.md": (),
         "details/RATES.md": ()}
CF, EX, GUIDE = style.COLOR["closed form"], style.COLOR["diagonalization"], style.MUTED
DOTTED = (0, (1, 1.5))
RATIO_LABEL = "Ω$^2$/[4ω$_z$(Δ + ω$_z$)]"          # 1 at the cooling condition, Eq. (0.19), where the light shift of the narrow state is omega_z


def _exact(ax, x, y):
    ax.plot(x, y, ls="none", marker="o", ms=3.2, mfc="none", mec=EX, mew=0.7)


def dressed_figure(t):
    d = t["dressed"]
    Om = np.array(d["Omega_MHz"])
    fig, axs = style.figure("two", 6.4, ncols=2)
    fig.subplots_adjust(left=0.08, right=0.98, bottom=0.2, top=0.82, wspace=0.3)
    wz = t["omega_z_kHz"] * 1e-3
    ax = axs[0]
    ax.plot(Om, d["shift_MHz"], color=CF)
    ax.plot(Om, Om ** 2 / (4 * d["Delta_MHz"]), color=GUIDE, lw=0.8, ls=DOTTED)
    _exact(ax, [c["Omega_MHz"] for c in d["check"]], [c["shift_MHz"] for c in d["check"]])
    ax.set(xscale="log", yscale="log", xlabel="Rabi frequency Ω/2π (MHz)", ylabel="light shift δ$_+$/2π (MHz)")
    ax = axs[1]
    ax.plot(Om, d["width_plus_MHz"], color=CF)
    ax.plot(Om, d["width_minus_MHz"], color=CF, ls=style.DASHED)
    _exact(ax, [c["Omega_MHz"] for c in d["check"]], [c["width_plus_MHz"] for c in d["check"]])
    _exact(ax, [c["Omega_MHz"] for c in d["check"]], [c["width_minus_MHz"] for c in d["check"]])
    ax.set(xscale="log", yscale="log", xlabel="Rabi frequency Ω/2π (MHz)", ylabel="width γ/2π (MHz)")
    for ax in axs:
        ax.axhline(wz, color=GUIDE, lw=0.8, ls=style.DASHED)
        ax.axvline(d["Omega_condition_MHz"], color=GUIDE, lw=0.8)
    for ax, letter in zip(axs, "ab"):
        style.panel(ax, letter, y=1.06)
    handles = [Line2D([], [], color=CF), Line2D([], [], color=CF, ls=style.DASHED), Line2D([], [], color=GUIDE, lw=0.8, ls=DOTTED),
               Line2D([], [], ls="none", marker="o", ms=3.2, mfc="none", mec=EX, mew=0.7),
               Line2D([], [], color=GUIDE, lw=0.8, ls=style.DASHED), Line2D([], [], color=GUIDE, lw=0.8)]
    fig.legend(handles, ["narrow state", "broad state", "Ω²/4Δ", "diagonalization", "ω$_z$/2π", "cooling condition"], loc="upper center",
               ncol=6, bbox_to_anchor=(0.5, 1.0), handlelength=2.0, columnspacing=1.0)
    figures.save(fig, IMAGES, "fig2_dressed_states", SOURCE)


def fano_figure(t):
    f = t["fano"]
    fig, axs = style.figure("two", 6.4, ncols=2)
    fig.subplots_adjust(left=0.08, right=0.98, bottom=0.2, top=0.82, wspace=0.3)
    wz = f["omega_z_MHz"] * 1e3
    masked = lambda y: np.where(np.array(y) > 0, y, np.nan)
    ax = axs[0]
    ax.plot(f["wide_MHz"], masked(f["wide"]), color=CF)
    chk = [c for c in f["check"] if abs(c["delta_MHz"]) > 1]
    _exact(ax, [c["delta_MHz"] for c in chk], [c["eigen"] for c in chk])
    ax.set(yscale="log", xlabel="two-photon detuning δ/2π (MHz)", ylabel="excitation rate S/S$_0$")
    ax = axs[1]
    x = np.array(f["zoom_MHz"]) * 1e3
    ax.plot(x, masked(f["zoom"]), color=CF)
    chk = [c for c in f["check"] if abs(c["delta_MHz"]) <= 1 and c["eigen"] > 0 and c["closed"] > 0]
    _exact(ax, [1e3 * c["delta_MHz"] for c in chk], [c["eigen"] for c in chk])
    marks = f["marks"]
    for xm, key, mk in ((wz, "red", "v"), (-wz, "blue", "^")):
        ax.axvline(xm, color=GUIDE, lw=0.8, ls=style.DASHED)
        ax.plot([xm], [marks[key]], marker=mk, ms=5, color=CF, ls="none")
    ax.axvline(0.0, color=GUIDE, lw=0.8)
    ax.set(yscale="log", xlabel="two-photon detuning δ/2π (kHz)", ylabel="excitation rate S/S$_0$", xlim=(x[0], x[-1]))
    for ax, letter in zip(axs, "ab"):
        style.panel(ax, letter, y=1.06)
    handles = [Line2D([], [], color=CF), Line2D([], [], ls="none", marker="o", ms=3.2, mfc="none", mec=EX, mew=0.7),
               Line2D([], [], color=GUIDE, lw=0.8), Line2D([], [], color=GUIDE, lw=0.8, ls=style.DASHED),
               Line2D([], [], marker="v", ms=5, color=CF, ls="none"), Line2D([], [], marker="^", ms=5, color=CF, ls="none")]
    fig.legend(handles, ["Eq. (0.10)", "diagonalization", "carrier", "sidebands, δ = ±ω$_z$", "cooling", "heating"],
               loc="upper center", ncol=6, bbox_to_anchor=(0.5, 1.0), handlelength=2.0, columnspacing=1.0)
    figures.save(fig, IMAGES, "fig1_excitation_spectrum", SOURCE)


def rates_figure(t):
    r, d = t["rates"], t["detuning"]
    fig, axs = style.figure("two", 6.0, ncols=3)
    fig.subplots_adjust(left=0.07, right=0.99, bottom=0.2, top=0.9, wspace=0.45)
    p = r["placement"]
    label = dict(fontsize=7, color=CF)
    ax = axs[0]
    ax.plot(p, r["A_minus"], color=CF)
    ax.plot(p, r["A_plus"], color=CF, ls=style.DASHED)
    ax.text(0.81, 300.0, "A$_-$", **label)
    ax.text(0.81, 0.3, "A$_+$", **label)
    ax.set(yscale="log", xlabel=RATIO_LABEL, ylabel="rate (s$^{-1}$)")
    ax = axs[1]
    ax.plot(p, r["n_ss"], color=CF)
    ax.axhline(r["floor"], color=GUIDE, lw=0.8, ls=DOTTED)
    ax.text(0.81, 1.6 * r["floor"], "(Γ/4Δ)$^2$", fontsize=7, color=GUIDE)
    ax.set(yscale="log", xlabel=RATIO_LABEL, ylabel="stationary ⟨n⟩")
    ax = axs[2]
    D = np.array(d["Delta_MHz"])
    ax.plot(D, d["n_ss"], color=CF)
    ax.plot(D, np.array(d["width_kHz"]) / t["omega_z_kHz"], color=CF, ls=style.DASHED)
    ax.text(25.0, 4e-6, "stationary ⟨n⟩", **label)
    ax.text(150.0, 0.12, "γ$_+$/ω$_z$", **label)
    ax.set(xscale="log", yscale="log", xlabel="detuning Δ/2π (MHz)", ylabel="value at the cooling condition")
    for ax, letter in zip(axs, "abc"):
        style.panel(ax, letter, y=1.06)
    figures.save(fig, IMAGES, "fig3_rates", SOURCE)


def radial(t):
    """the radial counterparts of the axial Lamb-Dicke numbers, for the default initial temperature: omega_r, eta_r = eta (omega_z / omega_r)^1/2,
    the thermal occupation of the radial levels and eta_r^2 (2 <n_r> + 1)"""
    from core import constants, parameters
    w_r = trap.radial_frequency_kHz()
    eta_r = t["eta"] * np.sqrt(t["omega_z_kHz"] / w_r)
    T_r = parameters.STARTS["default"][0]
    n_r = 1 / np.expm1(constants.H * w_r * 1e3 / (constants.KB * T_r * 1e-6))
    return dict(omega_r="%.1f" % w_r, ratio_r="%.0f" % (t["omega_z_kHz"] / w_r), eta_r="%.2f" % eta_r, T_r="%.0f" % T_r,
                n_r="%.0f" % n_r, ld_r="%.0f" % (eta_r ** 2 * (2 * n_r + 1)))


def co_propagating(W):
    """the fraction of k that co-propagating probe and control fields leave as k_p - k_c, the ratio of the ground hyperfine splitting to the
    optical frequency, the square of half of it, by which the cooling rate W (1/s) of counter-propagating fields falls, the rate that remains
    and its time constant in days"""
    from core import constants
    frac = constants.GROUND_HFS_MHZ * 1e6 / constants.D1["f_Hz"]
    factor = (frac / 2) ** 2
    return dict(co_fraction=pages.sci(frac, 1), co_factor=pages.sci(factor, 1), W_counter=pages.sci(W, 1), W_co=pages.sci(W * factor, 1),
                co_days="%.0f" % (1 / (W * factor) / 86400), hfs_GHz="%.2f" % (constants.GROUND_HFS_MHZ / 1e3),
                optical_THz="%.0f" % (constants.D1["f_Hz"] / 1e12))


def page_content():
    t = optimize.load(RESULTS, "theory.json")
    a, f, dr = t["rates"]["at_condition"], t["fano"], t["dressed"]
    rel = lambda x, y: abs(x / y - 1)
    readme = dict(
        Gamma="%.2f" % t["Gamma_MHz"], omega_z="%.2f" % t["omega_z_kHz"], eta="%.3f" % t["eta"], eta2="%.3f" % (2 * t["eta"]),
        Delta="%.0f" % t["Delta_MHz"], ratio="%.3f" % t["ratio"], Omega_c="%.2f" % a["Omega_c_MHz"], Omega_p="%.3f" % a["Omega_p_MHz"],
        shift="%.2f" % a["shift_kHz"], width="%.2f" % a["width_kHz"], A_minus=pages.sci(a["A_minus"]), A_plus=pages.sci(a["A_plus"]),
        W=pages.sci(a["W"]), n_ss=pages.nval(a["n_ss"]), floor=pages.sci(t["rates"]["floor"]),
        red="%.3f" % f["marks"]["red"], blue=pages.sci(f["marks"]["blue"]), resolved="%.3f" % (a["width_kHz"] / t["omega_z_kHz"]),
        ld="%.2f" % ((2 * t["eta"]) ** 2 * (2 * t["nbar_start"] + 1)), b1="%.2f" % T.B1,
        nbar_default="%.3f" % t["dynamics"]["starts"]["default"]["nbar"], nbar_colder="%.3f" % t["dynamics"]["starts"]["colder"]["nbar"],
        nbar_hotter="%.3f" % t["dynamics"]["starts"]["hotter"]["nbar"],
        delay="%.2f" % (1e3 * np.log(t["dynamics"]["starts"]["hotter"]["nbar"] / t["dynamics"]["starts"]["default"]["nbar"]) / a["W"]),
        advance="%.2f" % (1e3 * np.log(t["dynamics"]["starts"]["default"]["nbar"] / t["dynamics"]["starts"]["colder"]["nbar"]) / a["W"]), saturation="%.2f" % (t["nbar_start"] * a["A_minus"] / (T.B1 * 2 * np.pi * 1e3 * a["width_kHz"])),
        t_cool="%.1f" % (1e3 * np.log((t["nbar_start"] - a["n_ss"]) / a["n_ss"]) / a["W"]),
        recoil="%.2f" % trap.recoil_kHz(config.TRAP_WAVELENGTH_NM), **radial(t), **co_propagating(a["W"]),
        dir_start="%.2f" % t["directions"]["nbar"], dir_counter=pages.sci(t["directions"]["counter"]["n_10ms"], 1),
        dir_co="%.2f" % t["directions"]["co"]["n_10ms"])
    illustration = "\n".join([
        "| quantity | value |", "|---|---|",
        "| natural linewidth Γ/2π | %s MHz |" % readme["Gamma"], "| axial trap frequency ω_z/2π | %s kHz |" % readme["omega_z"],
        "| Lamb–Dicke parameter η, and 2η for the counter-propagating fields | %s, %s |" % (readme["eta"], readme["eta2"]),
        "| detuning Δ/2π | %s MHz |" % readme["Delta"], "| probe ratio Ω_p/Ω_c | %s |" % readme["ratio"],
        "| control and probe at the cooling condition, Ω_c/2π and Ω_p/2π | %s MHz, %s MHz |" % (readme["Omega_c"], readme["Omega_p"]),
        "| narrow dressed state: δ₊/2π, γ₊/2π | %s kHz, %s kHz |" % (readme["shift"], readme["width"]),
        "| cooling and heating rates A₋, A₊ | %s s⁻¹, %s s⁻¹ |" % (readme["A_minus"], readme["A_plus"]),
        "| stationary ⟨n⟩ = (Γ/4Δ)² | %s |" % readme["n_ss"]])
    for key in ("eta", "eta2", "Omega_c", "Omega_p", "shift", "A_plus", "W", "floor"):     # quoted in the table only
        readme.pop(key)
    vrows = ["| Ω/2π (MHz) | δ₊/2π, Eq. (0.7) (MHz) | δ₊/2π, diagonalization (MHz) | γ₊/2π, Eq. (0.8) (MHz) | γ₊/2π, diagonalization (MHz) |",
             "|---|---|---|---|---|"]
    Dl = 2 * np.pi * dr["Delta_MHz"]
    for c in dr["check"]:
        O = 2 * np.pi * c["Omega_MHz"]
        vrows.append("| %.2f | %s | %s | %s | %s |" % (c["Omega_MHz"], pages.sci(Dm.narrow_shift(Dl, O) / (2 * np.pi), 4),
                                                      pages.sci(c["shift_MHz"], 4),
                                                      pages.sci(Dm.dressed_widths(Dl, O, 2 * np.pi * t["Gamma_MHz"])[0] / (2 * np.pi), 4),
                                                      pages.sci(c["width_plus_MHz"], 4)))
    frows = ["| δ/2π (MHz) | S/S₀, Eq. (0.10) | S/S₀, diagonalization |", "|---|---|---|"]
    frows += ["| %s | %s | %s |" % (pages.signed(c["delta_MHz"], 3), pages.sci(c["closed"], 4) if c["closed"] > 0 else "0",
                                    pages.sci(c["eigen"], 4)) for c in f["check"]]
    rrows = ["| Ω²/[4ω_z(Δ + ω_z)] | A₋, Eq. (0.15) (s⁻¹) | A₋, diagonalization (s⁻¹) | A₊, Eq. (0.15) (s⁻¹) | A₊, diagonalization (s⁻¹) |",
             "|---|---|---|---|---|"]
    rrows += ["| %.3f | %s | %s | %s | %s |" % (c["placement"], pages.sci(c["A_minus_closed"], 4), pages.sci(c["A_minus"], 4),
                                                pages.sci(c["A_plus_closed"], 4), pages.sci(c["A_plus"], 4)) for c in t["rates"]["check"]]
    wrows = ["| Ω_p/Ω_c | A₋ / (2η)² S(+ω_z) | A₊ / (2η)² S(−ω_z) |", "|---|---|---|"]
    wrows += ["| %.4f | %.5f | %.5f |" % (c["ratio"], c["minus"], c["plus"]) for c in t["weak_probe"]]
    fano_dev = max(rel(c["eigen"], c["closed"]) for c in f["check"] if c["closed"] > 0)
    validation = dict(
        Delta=readme["Delta"], weak_ratio="%g" % t["weak_ratio"], eta_check="%.4f" % t["eta_check"], N_check="%d" % t["N_check"],
        shift_dev=pages.bound(max(rel(c["shift_MHz"], Dm.narrow_shift(Dl, 2 * np.pi * c["Omega_MHz"]) / (2 * np.pi)) for c in dr["check"])),
        width_dev=pages.bound(max(rel(c["width_plus_MHz"], Dm.dressed_widths(Dl, 2 * np.pi * c["Omega_MHz"], 2 * np.pi * t["Gamma_MHz"])[0]
                                    / (2 * np.pi)) for c in dr["check"])),
        fano_dev=pages.bound(fano_dev), dark=pages.sci(max(c["eigen"] for c in f["check"] if c["closed"] == 0), 0),
        rates_dev=pages.bound(max(max(rel(c["A_minus"], c["A_minus_closed"]), rel(c["A_plus"], c["A_plus_closed"]))
                                for c in t["rates"]["check"])))
    blocks = dict(illustration=illustration)
    content = {page: ({name: blocks[name] for name in names}, readme) for page, names in PAGES.items()}
    content["details/VALIDATION.md"] = (dict(dressed="\n".join(vrows), fano="\n".join(frows), rates="\n".join(rrows),
                                             weak_probe="\n".join(wrows)), validation)
    content = pages.form_content(HERE, content, None, None, None, 0)          # navigation, details bar, contents; no optimum
    return pages.restrict(HERE, content)


def dynamics_figure(t):
    """the shared dynamics figure, from the rate equation at the cooling condition"""
    dyn = t["dynamics"]
    optima = {k: dict(times_us=dyn["times_us"], n_t=v["n_t"], start=dict(T_radial_uK=v["T_radial_uK"], T_axial_uK=v["T_axial_uK"]),
                      dynamics_times_us=dyn["dynamics_times_us"], populations=v["populations"]) for k, v in dyn["starts"].items()}
    figures.dynamics_figure(optima, IMAGES, SOURCE, name="fig4_dynamics")


if __name__ == "__main__":
    t = optimize.load(RESULTS, "theory.json")
    dressed_figure(t)
    fano_figure(t)
    rates_figure(t)
    dynamics_figure(t)
    pages.sync_all(HERE, page_content())
    print("figures and pages written")
