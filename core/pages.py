"""The generated parts of the chapter pages, so that no table and no quoted number can drift from the results.

A page marks a generated table as

    <!-- begin NAME -->
    ...
    <!-- end NAME -->

and a generated number inside the text as <!--v:NAME-->1.04 × 10⁻⁴<!--/v-->. Both markers are invisible on GitHub. sync() rewrites every
marked part from the given tables and values; check() returns the parts that differ, and every marker that names nothing. The chapter's
plots.py calls sync(), and its checks.py calls check() with the same content.

A chapter writes its content topic by topic (split=True), each part as the page details/X.md of its topic, and fold() places every part
where it stands: the text of the topics in README.md, one section each with its figures, and the appendix and the validation beside
README.md, with their links rewritten (relink). A generated section with a figure (fano_block, interference_block, field_block) is two
blocks: NAME, the figure and a short caption, and NAME_text, the figure, its full caption and its text, which README.md shows. Without
split, every function returns a single block. A chapter may also request figures in place of tables, in the same two blocks: the light
shifts and the scattering of the clock states (processes_block), the optimum of each initial temperature (starts_block), the initial
internal states (start_states_block) and the validation (convergence_blocks), and the field section without its table of the noise averages
(field_block, table=False); core.figures draws each of them.

A chapter listed in PART_PAGES names its pages directly. Its README.md gives an overview and the list of the parts (parts_block), and each
part stands whole on a page of its own, with its navigation and its contents. The theory (folder THEORY) is read before the numbered
chapters NN_name and carries the letter T in place of a number: its sections, equations, figures and tables are T.1, T.2, ...
"""
import importlib.util
import json
import os
import posixpath
import re
import numpy as np
from . import places
from .places import THEORY

SUPERSCRIPT = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")
BLOCK = re.compile(r"(<!-- begin (\S+) -->\n)(.*?)(\n<!-- end \2 -->)", re.S)
VALUE = re.compile(r"(<!--v:(\S+?)-->)(.*?)(<!--/v-->)")


def sci(x, digits=2):
    """x as 1.04 × 10⁻⁴, with the mantissa rounded to the given digits and kept below 10"""
    e = int(np.floor(np.log10(abs(x))))
    if abs(float("%.*f" % (digits, x / 10 ** e))) >= 10:
        e += 1
    if e == 0:                                                     # 1.19, not 1.19 × 10⁰
        return "%.*f" % (digits, x)
    return "%.*f × 10%s" % (digits, x / 10 ** e, str(e).translate(SUPERSCRIPT))


def lost_fraction(x, prose=False):
    """the fraction of atoms lost in 10 ms, in powers of ten. A negative value, which only the numerical error of the survival gives, reads
    as below the power of ten above its size, and at least below 10⁻⁹ (the master equation of chapter 8 has an error of 10⁻¹⁰; the
    relaxation curves of chapter 9 never let the fraction lost fall, core.orbits.FALL_TOL and LOST_FLOOR); in a table, a value below 10⁻⁹ as
    < 10⁻⁹"""
    if x < 0:
        return ("below " if prose else "< ") + "10" + str(max(int(np.ceil(np.log10(-x))), -9)).translate(SUPERSCRIPT)
    return sci(x, 1) if prose or x > 1e-9 else "< 10⁻⁹"


def signed(x, digits):
    return ("%+.*f" % (digits, x)).replace("-", "−")


def plain2(x):
    """a rate to two significant figures, written plainly between 1 and 100 (53, 2.8) and as sci beyond"""
    if 1 <= abs(x) < 10:
        return "%.1f" % x
    if 10 <= abs(x) < 99.5:
        return "%.0f" % x
    return sci(x, 1)


def sci_signed(x, digits=1):
    """x as +6.8 × 10⁻⁴, with its sign"""
    return ("+" if x >= 0 else "") + sci(x, digits).replace("-", "−")


# The digits a page gives a searched result: no more than the search and the model resolve. The searches stop when a step changes log<n>
# by less than 1e-4, but their tolerances place an optimum to a few tenths of a percent in <n> (the field to 10 mG, f_A to 1 MHz), and the
# approximations of each model are larger, so that <n> at an optimum is given to two significant figures, a field below 1 G in whole mG,
# a field above it to 0.1 G, and the frequencies of the modulators in whole MHz beside the two-photon detuning in kHz, which fixes their
# difference. A table that gives no two-photon detuning (the optics page) gives the frequencies of the modulators to 1 kHz, since a
# rounding to whole MHz moves the two-photon resonance by hundreds of kHz, as far as the axial frequency.
def nval(x):
    """<n> at an optimum, or another result of a search, to two significant figures"""
    return sci(x, 1)


def field_text(B):
    """a searched axial field: in whole mG below 1 G, to 0.1 G above"""
    return "%s mG" % signed(1e3 * B, 0) if abs(B) < 1.0 else "%s G" % signed(B, 1)


def pm(x, e, sign=False):
    """x with its standard error e at two significant digits, with a common power of ten, that of the larger of the two: (7.62 ± 0.20) × 10⁻²,
    (+1.0 ± 2.7) × 10⁻⁴, and the sign of x if asked"""
    k = int(np.floor(np.log10(max(abs(x), e))))
    d = max(0, 1 - int(np.floor(np.log10(e / 10 ** k))))
    m = ("%+.*f" if sign else "%.*f") % (d, x / 10 ** k)
    body = "%s ± %.*f" % (m.replace("-", "−"), d, e / 10 ** k)
    return "(%s) × 10%s" % (body, str(k).translate(SUPERSCRIPT)) if k else body


def quantity(x, e, unit):
    """x with its standard error e at two significant digits and its unit, without a power of ten: (2.31 ± 0.04) µK"""
    d = max(0, 1 - int(np.floor(np.log10(e))))
    return "(%s ± %.*f) %s" % (("%.*f" % (d, x)).replace("-", "−"), d, e, unit)


def bound(x):
    """the smallest m × 10^e with a one-digit m that is not below x, as 2 × 10⁻⁵"""
    e = int(np.floor(np.log10(abs(x))))
    m = int(np.ceil(abs(x) / 10 ** e - 1e-9))
    if m == 10:
        m, e = 1, e + 1
    return "%d" % m if e == 0 else "%d × 10%s" % (m, str(e).translate(SUPERSCRIPT))


def ratio_text(x):
    """a large ratio: an integer below 1000, then with a power of ten at two significant digits, as 3.6 × 10⁴"""
    return "%.0f" % x if x < 999.5 else sci(x, 1)


def percent(x):
    """a change in percent at one decimal, and as less than 0.05 where it rounds to zero"""
    return "%.1f" % x if abs(x) >= 0.05 else "less than 0.05"


def _lowered(label):
    """a page label inside a sentence: its first letter in lower case, unless the first word is a name (Fano)"""
    return label if label.split()[0] in ("Fano",) else label[:1].lower() + label[1:]


def factor(x):
    """a ratio quoted as a factor: three significant digits between 1 and 2, two otherwise below 100, an integer above"""
    if 1 <= x < 2:
        return "%.2f" % x
    return "%.0f" % x if x >= 99.5 else "%.*f" % (max(0, 1 - int(np.floor(np.log10(abs(x))))), x)


def _loss(x):
    """a lost fraction and its parts, at two significant figures in scientific notation, so that the parts and their sum compare at a glance;
    0 when none"""
    return "0" if x == 0 else sci(x, 1)


def _fraction(x):
    """a population: two decimals above 0.01, in scientific notation below, and 0 when none"""
    if x == 0:
        return "0"
    return "%.2f" % x if x >= 0.01 else sci(x, 1)


def ground(P0):
    """the fraction of the atoms in the axial ground level, in prose: 99.5 percent above 0.99, two significant figures below, and more than
    99.9 percent above it"""
    if P0 > 0.999:
        return "more than 99.9 percent"
    return ("%.1f percent" if P0 >= 0.99 else "%.0f percent") % (100 * P0)


def up(x, decimals=1):
    """x rounded up to the given decimals, for a bound stated on a page, as in: within 2.1 percent"""
    return "%.*f" % (decimals, np.ceil(x * 10 ** decimals - 1e-9) / 10 ** decimals)


def temperature(start):
    """an initial temperature of core.parameters.STARTS as the pages write it, radial/axial: 200/30 µK"""
    from . import parameters as par
    return "%g/%g µK" % tuple(par.STARTS[start])


def start_row(opt, split=False):
    """the rows of the start: the internal state in which every atom begins (|g1> of the three-level atom, |1,-1> of the D1 manifold,
    every other sublevel empty, as after a complete optical pumping), and the initial temperatures with the initial <n>"""
    st = opt["start"]
    model = opt.get("model") or {}
    d1 = any(key in model for key in ("block", "blocks", "field"))
    state = ("\\|F = 1, m_F = −1⟩, every other sublevel empty" if d1 else "\\|g₁⟩, the ground state of the probe, \\|g₂⟩ and \\|e⟩ empty")
    label = "initial temperature, radial and axial, and initial ⟨n⟩" if split else "start: radial and axial temperature, ⟨n⟩"
    return "| initial internal state | %s |\n| %s | %g µK, %g µK, %.3f |" % (state, label, st["T_radial_uK"], st["T_axial_uK"], st["nbar"])


# the probe ratio and Omega^2 / [4 omega_z (Delta + omega_z)] (core.threelevel.Settings.placement), in the wording of each form of the page
RATIO_ROW = "light-shift ratio (Ω_c² + Ω_p²)/[4ω_z(Δ + ω_z)], 1 on the cooling condition of the three-level atom"
RATIO_ROW_SPLIT = ("Ω²/[4ω_z(Δ + ω_z)] with Ω² = Ω_c² + Ω_p², which is 1 where the light shift δ₊ of the narrow "
                   "dressed state of the three-level atom equals ω_z")


def optimum_table(opt, held=(), split=False):
    """the table of an optimum, the same in every chapter: the start, the settings and the results. The two-photon detuning is that of
    the tones, and, with the D1 manifold, also that between the light-shifted clock states. held names the coordinates that the chapter
    keeps at the values of the previous chapter (PROBLEM.frozen); their settings are marked as held. split words the first rows as the
    split form of the page does"""
    from . import parameters as par
    s = opt["settings"]
    hold = lambda name: ", held" if name in held else ""
    rows = ["| setting | value |", "|---|---|", start_row(opt, split),
            "| detuning of the control Δ/2π | %.1f MHz |" % s["Delta_MHz"]]
    if "delta_eff_kHz" in s:
        rows.append("| two-photon detuning of the tones δ/2π, and between the light-shifted clock states δ_eff/2π | %s kHz, %s kHz |"
                    % (signed(s["delta_kHz"], 1), signed(s["delta_eff_kHz"], 1)))
    else:
        rows.append("| two-photon detuning δ/2π | %s kHz |" % signed(s["delta_kHz"], 1))
    rows += ["| control: Ω_c/2π, power | %.2f MHz, %.2f µW |" % (s["Omega_c_MHz"], s["P_control_uW"]) if "P_control_uW" in s else
             "| control: Ω_c/2π | %.2f MHz |" % s["Omega_c_MHz"],
             "| probe: Ω_p/2π, power | %.3f MHz, %.2f nW |" % (s["Omega_p_MHz"], 1e3 * s["P_probe_uW"]) if "P_probe_uW" in s else
             "| probe: Ω_p/2π | %.3f MHz |" % s["Omega_p_MHz"],
             "| probe ratio Ω_p/Ω_c | %s |" % ratio3(s["ratio"]),
             "| %s | %s |" % (RATIO_ROW_SPLIT if split else RATIO_ROW, ratio3(s["placement"]))]
    if "rep1_rabi_MHz" in s:
        rows += ["| F = 1 repumper: detuning from \\|1,+1⟩ → \\|1′,0⟩, Ω/2π, power | %s MHz, %.3f MHz, %.2f nW |"
                 % (signed(s["rep1_MHz"], 2), s["rep1_rabi_MHz"], 1e3 * s["P_rep1_uW"]),
                 "| F = 2 repumper: detuning from \\|2,−1⟩ → \\|1′,0⟩, Ω/2π, power | %s MHz, %.3f MHz, %.2f nW |"
                 % (signed(s["rep2_MHz"], 2), s["rep2_rabi_MHz"], 1e3 * s["P_rep2_uW"])]
    B = s.get("B_G", opt.get("model", {}).get("B_G"))
    if B is not None:                    # a setting from chapter 6 on; zero, or held at the clock field, before
        rows.append("| magnetic field along the fiber axis B | %s |" % (field_text(B) if "B_G" in s else
                                                                     "%s G, held at the clock field" % signed(B, 3) if B else "none"))
    if "aom_MHz" in s:
        f_A = s["aom_MHz"]
        rows += ["| AOM, passed twice by the backward beam: shift f_A, drive frequency \\|f_A\\|/2, diffraction order "
                 "| %s MHz, %.0f MHz, %s%s |" % (signed(f_A, 0), abs(f_A) / 2, "−1" if f_A < 0 else "+1", hold("f_A (MHz)")),
                 "| back-reflection R, a setting of at most %g | %.2f%s%s |" % (par.R_MAX, s["R"], ", at this bound"
                                                                               if s["R"] >= par.R_MAX * (1 - 1e-6) else "", hold("log10 R")),
                 "| EOM: f_EOM, index β | %.0f MHz, %.3f |" % (s["eom_MHz"], s["beta"]),
                 "| forward power at the atoms | %.3f µW |" % s["P_forward_uW"],
                 "| repumpers: detunings from \\|1,+1⟩ → \\|1′,0⟩ and \\|2,−1⟩ → \\|1′,0⟩ | %s MHz, %s MHz |"
                 % (signed(s["rep1_detuning_MHz"], 0), signed(s["rep2_detuning_MHz"], 0))]
    if "n_10ms_sem" in opt:            # trajectories: the mean of the trajectories at 10 ms with its standard error, and at 20 ms
        rows += ["| ⟨n⟩ after 10 ms | %s |" % pm(opt["n_10ms"], opt["n_10ms_sem"])]
    else:
        rows += ["| ⟨n⟩ after %g ms | %s |" % (1e-3 * opt["times_us"][-1], nval(opt["n_10ms"]))]
    if "P0_10ms" in opt:
        rows.append("| population outside the axial ground level after 10 ms, 1 − P₀ | %s |" % excited(opt["P0_10ms"]))
    if "n_ss" in opt:
        rows += ["| stationary ⟨n⟩ | %s |" % nval(opt["n_ss"])]
    if "n_20ms" in opt:
        rows += ["| ⟨n⟩ after 20 ms, and its mean over %g to %g ms | %s, %s |" % (1e-3 * opt["late_us"][0], 1e-3 * opt["late_us"][1],
                                                                              pm(opt["n_20ms"], opt["sem_20ms"]), pm(opt["n_late"], opt["sem_late"]))]
    return "\n".join(rows)


def held_names(problem, opt):
    """the names of the coordinates that the problem holds at the values of the previous chapter (PROBLEM.frozen)"""
    names = opt.get("coordinates") or []
    return {names[i] for i in getattr(problem, "frozen", ()) if i < len(names)}


def starts_table(optima):
    """the optima of the three starts side by side: optima maps a start name to its optimum"""
    order = [k for k in ("colder", "default", "hotter") if k in optima]
    head = "| | " + " | ".join("%g/%g µK" % (optima[k]["start"]["T_radial_uK"], optima[k]["start"]["T_axial_uK"]) for k in order) + " |"
    rows = [head, "|---" * (len(order) + 1) + "|"]
    col = lambda f: " | ".join(f(optima[k]) for k in order)
    rows.append("| initial ⟨n⟩ | %s |" % col(lambda o: "%.3f" % o["start"]["nbar"]))
    rows.append("| Δ/2π (MHz) | %s |" % col(lambda o: "%.1f" % o["settings"]["Delta_MHz"]))
    key = "delta_eff_kHz" if "delta_eff_kHz" in optima[order[0]]["settings"] else "delta_kHz"
    rows.append("| %s/2π (kHz) | %s |" % ("δ_eff" if key == "delta_eff_kHz" else "δ",
                                           col(lambda o: signed(o["settings"][key], 1))))
    rows.append("| Ω_c/2π (MHz) | %s |" % col(lambda o: "%.2f" % o["settings"]["Omega_c_MHz"]))
    rows.append("| probe ratio Ω_p/Ω_c | %s |" % col(lambda o: ratio3(o["settings"]["ratio"])))
    rows.append("| narrow width γ₊/2π (kHz) | %s |" % col(lambda o: "%.2f" % o["settings"]["narrow_width_kHz"]))
    if "rep1_rabi_MHz" in optima[order[0]]["settings"]:
        rows.append("| F = 1 repumper: detuning, Ω/2π (MHz) | %s |" % col(lambda o: "%s, %.3f" % (signed(o["settings"]["rep1_MHz"], 1),
                                                                                                o["settings"]["rep1_rabi_MHz"])))
        rows.append("| F = 2 repumper: detuning, Ω/2π (MHz) | %s |" % col(lambda o: "%s, %.3f" % (signed(o["settings"]["rep2_MHz"], 1),
                                                                                                o["settings"]["rep2_rabi_MHz"])))
    if "aom_MHz" in optima[order[0]]["settings"]:
        rows.append("| f_A, drive \\|f_A\\|/2 (MHz) | %s |" % col(lambda o: "%s, %.0f" % (signed(o["settings"]["aom_MHz"], 0),
                                                                                    abs(o["settings"]["aom_MHz"]) / 2)))
        rows.append("| back-reflection R | %s |" % col(lambda o: "%.2f" % o["settings"]["R"]))
    rows.append("| ⟨n⟩ after 10 ms | %s |" % col(lambda o: nval(o["n_10ms"])))
    rows.append("| stationary ⟨n⟩ | %s |" % col(lambda o: nval(o["n_ss"])))
    rows.append("| fraction lost in 10 ms | %s |" % col(lambda o: lost_fraction(o["lost_10ms"])))
    return "\n".join(rows)


def validation_content(opt, v, split=False):
    """the tables and numbers of the validation that every chapter shares: the truncation of the axial motion, the numerical routes, and
    the fraction of atoms lost; split words the check of the initial internal state as the split form of the page does"""
    rel = lambda a, b: abs(a / b - 1)
    levels = sorted(int(key[2:]) for key in v if key.startswith("N="))
    kept = opt["N"]
    rows = ["| N | ⟨n⟩ after 10 ms | stationary ⟨n⟩ |", "|---|---|---|"]
    rows += ["| %d | %s | %s |" % (N, sci(v["N=%d" % N]["n_10ms"], 4), sci(v["N=%d" % N]["n_ss"], 5)) for N in levels]
    truncation = "\n".join(rows)
    d = v["dense"]["n_10ms"]
    routes = "\n".join([
        "| check | result |", "|---|---|",
        "| emission pattern with 16 in place of 8 Gauss–Legendre nodes | relative change %s of ⟨n⟩ after 10 ms and %s of the stationary "
        "⟨n⟩ |" % (sci(rel(v["nodes"]["n_10ms"], opt["n_10ms"]), 1), sci(rel(v["nodes"]["n_ss"], opt["n_ss"]), 1)),
        "| %s an equal mixture of \\|g₁⟩ and \\|g₂⟩ in place of \\|g₁⟩ | ⟨n⟩ after 10 ms changes by %s percent |"
        % ("initial internal state" if split else "start in", signed(100 * (v["start"]["n_10ms"] / opt["n_10ms"] - 1), 1)),
        "| Krylov space of 36 in place of 24 vectors | relative change %s of ⟨n⟩ after 10 ms |" % sci(rel(v["krylov"]["n_10ms"], opt["n_10ms"]), 1),
        "| stationary state from the Krylov space at N = %d in place of the direct solution at N = 20 | relative change %s |"
        % (kept, sci(rel(v["krylov"]["n_ss"], opt["n_ss"]), 1)),
        "| ⟨n⟩(t) from 0.1 µs to 10 ms against the exact diagonalization of the dense generator, both at N = 16 | largest relative "
        "difference %s |" % sci(max(rel(a, e) for a, e in zip(d["krylov"], d["exact"])), 1),
        "| recomputation of the optimum from the stored settings | agreement within 10⁻⁶ |"])
    n_kept = v["N=%d" % kept]["n_10ms"]
    values = dict(N_kept="%d" % kept, change_below=percent(100 * rel(v["N=%d" % (kept - 4)]["n_10ms"], n_kept)),
                  change_above="%.1f" % (100 * rel(v["N=%d" % (kept + 4)]["n_10ms"], n_kept)),
                  ss_spread=bound(max(rel(v["N=%d" % N]["n_ss"], v["N=%d" % levels[-1]]["n_ss"]) for N in levels)),
                  lost=lost_fraction(opt["lost_10ms"], prose=True))
    return dict(truncation=truncation, routes=routes), values


def cut_values(cut):
    """the numbers of the population with its cut at the wall of the core against the cut of the chapter (core.orbits.run_cut): the radii of
    the two cuts, the fractions of the thermal distribution in the core that they keep, the change of <n> after 10 ms and the atoms lost"""
    here, wall = cut["rows"][0], cut["rows"][-1]
    change = 100 * (wall["n_10ms"] / here["n_10ms"] - 1)
    return dict(cut_r0="%.1f" % here["r_cut_um"], cut_r="%.1f" % wall["r_cut_um"], cut_kept0="%.1f" % (100 * here["left_out"]["kept"]),
                cut_kept="%.1f" % (100 * wall["left_out"]["kept"]),
                cut_effect="%s by %s percent" % ("rises" if change > 0 else "falls", "%.0f" % abs(change)),
                cut_lost=percent(100 * max(wall["lost_10ms"], 0.0)))


def manifold_validation(opt, v, quadrature=None):
    """the tables and numbers of the validation of every chapter on the D1 manifold: the truncation of the axial motion and the numerical
    routes; for the moving cloud of chapter 9 (core.orbits.VALIDATION), its numerical parameters"""
    rel = lambda a, b: abs(a / b - 1)
    if "radii" in v:
        from . import orbits
        rows = ["| change | relative change of ⟨n⟩ after 10 ms | relative change of the stationary ⟨n⟩ |", "|---|---|---|"]
        rows += ["| %s | %s | %s |" % (what, sci(rel(v[key]["n_10ms"], opt["n_10ms"]), 1), sci(rel(v[key]["n_ss"], opt["n_ss"]), 1))
                 for key, what, _, _ in orbits.VALIDATION]
        worst = max(rel(v[key][q], opt[q]) for key, _, _, _ in orbits.VALIDATION for q in ("n_10ms", "n_ss"))
        return dict(routes="\n".join(rows)), dict(levels="%d" % orbits.LEVELS, krylov_curves=sci(v["krylov_curves"], 1),
                                                   lost=lost_fraction(opt["lost_10ms"], prose=True), worst="%.1f" % (100 * worst))
    levels = sorted(int(key[2:]) for key in v if key.startswith("N="))
    kept = opt["N"]
    rows = ["| N | ⟨n⟩ after 10 ms |", "|---|---|"] + ["| %d | %s |" % (N, sci(v["N=%d" % N], 4)) for N in levels]
    truncation = "\n".join(rows)
    n_kept = v["N=%d" % kept]
    routes = "\n".join([
        "| check | result |", "|---|---|",
        "| emission pattern with 16 in place of 8 Gauss–Legendre nodes | relative change %s of ⟨n⟩ after 10 ms |" % sci(rel(v["nodes"], n_kept), 1),
        "| Krylov space of 36 in place of 24 vectors | relative change %s of ⟨n⟩ after 10 ms |" % sci(rel(v["krylov"], n_kept), 1),
        "| stationary state at 29 in place of 20 axial levels | relative change %s of the stationary ⟨n⟩ |"
        % sci(rel(v["stationary N=29"], opt["n_ss"]), 1),
        "| recomputation of the optimum from the stored settings | agreement within 10⁻⁶ |"])
    if quadrature is not None:                 # the cloud of chapter 8: its radial quadrature with twice the radii
        routes += ("\n| radial quadrature of the cloud with %d in place of %d radii | relative change %s of ⟨n⟩ after 10 ms and %s of the "
                   "stationary ⟨n⟩ |" % (quadrature["nodes"], quadrature["nodes_optimum"], sci(abs(quadrature["change_10ms"]), 1),
                                        sci(abs(quadrature["change_ss"]), 1)))
    values = dict(N_kept="%d" % kept, change_below=percent(100 * rel(v["N=%d" % (kept - 4)], n_kept)),
                  change_below8=percent(100 * rel(v["N=%d" % (kept - 8)], n_kept)), lost=lost_fraction(opt["lost_10ms"], prose=True))
    return dict(truncation=truncation, routes=routes), values


def render(text, blocks, values):
    """the page with every marked part rewritten, and the list of markers that name no block or value"""
    unknown = []

    def block(m):
        if m.group(2) not in blocks:
            unknown.append("block " + m.group(2))
            return m.group(0)
        return m.group(1) + blocks[m.group(2)] + m.group(4)

    def value(m):
        if m.group(2) not in values:
            unknown.append("value " + m.group(2))
            return m.group(0)
        return m.group(1) + values[m.group(2)] + m.group(4)
    return VALUE.sub(value, BLOCK.sub(block, text)), unknown


def restrict(directory, content):
    """the content with only the values each page marks: for the shared values of core.pages.manifold_content, of which a chapter quotes
    a part. A marker without a value is still refused by check()"""
    out = {}
    for name, (blocks, values) in content.items():
        with open(os.path.join(directory, name), encoding="utf-8") as f:
            marked = {m.group(2) for m in VALUE.finditer(f.read())}
        out[name] = (blocks, {k: v for k, v in values.items() if k in marked})
    return out


def annotation_caption(directory, pages, image, clauses, blocks=None, name="annotations"):
    """the caption sentence of a figure with annotations of what the chapter adds (core.level_scheme, rule 21; core.style.annotate):
    "Red marks what this chapter adds: CLAUSES.", one short clause per annotation, the model it refines being named by the legend entry of
    the figure (core.style.ANNOTATION_ENTRY). In the pages of directory named in pages, a caption of
    images/IMAGE.png written in the page itself (the paragraph that follows the figure and opens with *__Fig.) is given the value marker NAME
    at its end when it has none, which the chapter's content then sets to the returned sentence; in a generated block of blocks that shows
    the figure, drawn anew at every sync, the sentence is written at the end of the caption"""
    if len(clauses) == 1:
        listed = clauses[0]
    elif any("," in c for c in clauses):           # clauses with commas of their own are numbered (i), (ii), ...
        marked = ["(%s) %s" % ("i ii iii iv v vi vii viii".split()[k], c) for k, c in enumerate(clauses)]
        listed = "%s and %s" % (", ".join(marked[:-1]), marked[-1])
    else:
        listed = "%s and %s" % (", ".join(clauses[:-1]), clauses[-1])
    sentence = "Red marks what this chapter adds: %s." % listed

    def end(text):
        """the index of the asterisk that closes the caption right below the figure in text, or -1"""
        i = text.find("images/%s.png)" % image)
        j = text.find("\n\n*__Fig.", i) if i >= 0 else -1
        j = j if j >= 0 and j == text.find("\n", i) else -1                  # the caption follows the line of the figure
        k = text.find("\n", j + 2) if j >= 0 else -1
        k = len(text) if j >= 0 and k < 0 else k
        return k - 1 if j >= 0 and text[k - 1] == "*" else -1
    for page in dict.fromkeys(located(directory, p) for p in pages):
        path = os.path.join(directory, page)
        with open(path, encoding="utf-8") as f:
            text = f.read()
        k = end(text)
        if k < 0 or any(m.start() < k < m.end() for m in BLOCK.finditer(text)) or "<!--v:%s-->" % name in text[text.rfind("\n", 0, k):k]:
            continue
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(text[:k] + " <!--v:%s--><!--/v-->" % name + text[k:])
    for key, text in (blocks or {}).items():
        k = end(text)
        if k >= 0:
            blocks[key] = text[:k] + " " + sentence + text[k:]
    return sentence


def sync_all(directory, content):
    """sync every page of a chapter: content maps a page file name to its (blocks, values). The table of the chapters in the README of the
    repository, which collects the optimum of every chapter, is rewritten with it"""
    for name, (blocks, values) in content.items():
        sync(os.path.join(directory, name), blocks, values)
    from . import figures, overview
    root = places.top(directory)
    for page, (blocks, values) in root_content(root).items():        # the README, START_HERE.md and the pages of docs/ that it links to
        sync(os.path.join(root, page), blocks, values)
    sync(os.path.join(root, "docs", "DESIGN.md"), *design_content(root))
    if os.path.exists(os.path.join(root, INDEX)):          # the index of the repository, after the pages it lists
        sync(os.path.join(root, INDEX), *index_content(root))
    figures.headline_figure(root)
    figures.tracking_figure(root)
    figures.setup_figure(root)
    figures.modulators_figures(root)
    figures.concept_figure(root)
    overview.draw_all(root)
    export = os.path.join(root, "tools", "latex.py")
    if os.path.exists(export):                              # the same pages as LaTeX, after every page has its numbers
        spec = importlib.util.spec_from_file_location("latex", export)
        latex = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(latex)
        latex.write()


def cloud_field_values(root):
    """the moving cloud of the D1 line at high field against that near zero field (chapter 11): the ratio of <n> after 10 ms, and the atoms lost, with the
    largest change of <n> near zero field with an error of the field by up to 20 mG, and <n> at the clock field with the pump of the second drive (chapter 13)"""
    from . import optimize as O
    q = O.load(os.path.join(places.folder(root, "11_d2_line"), "results"), "cloud.json")["points"]
    low, high = q["D1"]["cloud"], q["D1 high"]["cloud"]
    rows = O.load(os.path.join(places.folder(root, "13_second_drive"), "results"), "final.json")["lines"]["D1"]["rows"]
    tone = next(r for r in rows if r["name"] == "second tone on the EOM")
    held = O.load(os.path.join(places.folder(root, "11_d2_line"), "results"), "cloud_field.json")["clouds"]["D1"]
    here = next(r for r in held if r["error_G"] == 0.0)["n_window"]
    return dict(cloud_held="%.0f" % (100 * max(abs(r["difference"]) for r in held if abs(r["error_G"]) < 0.021) / here),
                cloud_high_factor="%.1f" % (high["n_10ms"] / low["n_10ms"]), cloud_high_lost="%.1f" % (100 * high["lost_10ms"]),
                cloud_low_lost="%.1f" % (100 * low["lost_10ms"]), pump_clock="(%.1f ± %.1f) × 10⁻²" % (100 * tone["n_10ms"], 100 * tone["sem"]))


def wavelength_content(root):
    """the values of chapter 22 that other pages quote: the wavelength searched there, its power at the depth of the study, and <n> of the design of chapter 13"""
    from . import optimize as O
    path = os.path.join(places.folder(root, "22_trapping_wavelength"), "results")
    if not os.path.exists(os.path.join(path, "searched.json")):
        return {}
    rows = O.load(path, "searched.json")["rows"]
    tone = next(r["clouds"]["D2 tone"] for r in rows if "D2 tone" in r["clouds"])
    return dict(tw_nm="%.0f" % rows[0]["wavelength_nm"], tw_power="%.2f" % rows[0]["power_W"])


def lattice_content(root):
    """the values of chapter 28 that other pages quote, those of core.lattice_maps.values with lat_ before their names, and how many more atoms than in the lattice of the study one at 852 nm brings into the core (lm_more)"""
    from . import lattice_maps as L, optimize as O
    path = os.path.join(places.folder(root, "28_lattice_map"), "results")
    if not all(os.path.exists(os.path.join(path, name + ".json")) for name in ("equal", "held", "pulses", "carried")):
        return {}
    arrive = {q["wavelength_nm"]: q["captured"] * q["carried"] * q["followed"] for q in O.load(path, "carried.json")["lattices"]}
    return dict({"lat_" + k: v for k, v in L.values(path).items()}, lm_more="%.1f" % (arrive[852.0] / arrive[1064.0]))


def density_content(root):
    """the values of chapter 23 that other pages quote: <n> of the design of chapter 13 in a cloud of 10^4 atoms and their mean number of partners in a site, and the range of what a partner
    adds to <n>"""
    from . import optimize as O
    path = os.path.join(places.folder(root, "23_density"), "results")
    if not os.path.exists(os.path.join(path, "headline.json")):
        return {}
    q = O.load(path, "headline.json")
    return dict(dn_tone=two_figures(q["clouds"]["D2 tone"]), dn_partners="%.1f" % q["partners"], dn_low="%.3f" % min(q["slopes"].values()), dn_high="%.3f" % max(q["slopes"].values()))


def last_chapters_content(root):
    """the values of chapters 25 and 26 that other pages quote: <n> of the clock pair in the lobe of an LP02 lattice and in the LP01 lattice of the study with the light optimized in both, and the power of the beams in LP02, <n> of the first and of the last
    atoms of a cloud of the optical depth 100, with the atoms that the D1 line cools over those of this design. From chapter 30, the factor between the reading of the
    Raman pulse after the clean-up and <n> of all the atoms of the design of chapter 13, over the extinction ratios of at least 20 dB"""
    from . import optimize as O
    v = {}
    for chapter, take in (("25_lp02_lattice", lambda q: dict(lo_n="%.3f" % q["n_window"], lo_study="%.3f" % q["study"], lo_W="%.2f" % q["power_W"])),
                          ("26_optical_depth", lambda q: dict(od_first=two_figures(q["first"]), od_last=two_figures(q["last"]), od_more="%.0f" % q["more_d1"]))):
        path = os.path.join(places.folder(root, chapter), "results") if chapter in places.numbered(root) else ""
        if os.path.exists(os.path.join(path, "headline.json")):
            v.update(take(O.load(path, "headline.json")))
    path = os.path.join(places.folder(root, "30_thermometry_claims"), "results", "trials.json") if "30_thermometry_claims" in places.numbered(root) else ""
    if os.path.exists(path):
        q = [r["n"] / r["reads"] for r in O.load(*os.path.split(path))["clouds"]["D2 tone"] if r["extinction_dB"] is None or r["extinction_dB"] >= 20]
        v["rt_factor"] = "%.2f ± %.2f" % (np.mean(q), 0.5 * (max(q) - min(q)))
    return v


def best_content(root):
    """the values of the section Results of the README: <n> between 7 and 10 ms of the five configurations of core.overview.BEST, the field of the stretched pair of the D1 line (G), <n> of the design of
    chapter 13 in the lattice of chapter 22, that of the clouds of 85Rb, and that of the clouds with free tones, with the cloud of the design to build now without the F = 1 repumper"""
    from . import optimize as O, overview
    if not all(c in places.numbered(root) for c in ("12_pump_laser", "13_second_drive", "17_stretched_pair", "22_trapping_wavelength")):
        return {}
    n = {k: q["n"] for k, q in overview.best_configurations(root).items()}
    read = lambda chapter, file: O.load(os.path.join(places.folder(root, chapter), "results"), file)
    heavy = {}
    for (line, kind), q in overview.best_free(root).items():
        heavy["free_%s_%s" % (line.lower(), kind)] = plain(q["n"])
    if "free_d2_clock" in heavy:
        heavy["free_lines"] = two_figures(next(r["n_window"] for r in read("32_free_tones", "steps.json")["lines"] if r["name"] == "every line but the F = 1 repumper"))
    if "34_cooling_channels" in places.numbered(root):                # the clouds of the clock pair of the D1 line without and with the tone that shifts its two sublevels
        q = read("34_cooling_channels", "shifting.json")["87"]["D1 F'2 one"]
        heavy.update(free_d1_shifted=plain(q["alone, shifting tone"]["cloud"]["n_window"]), free_d1_bare=plain(overview.alike(root)["D1 clock, AOMs"][None]["n_window"]))
    if "37_best_scheme" in places.numbered(root):                     # both methods in the same conditions, and the pulses after the cooling
        both = overview.both_methods(root)                            # the lowest scheme of each method in the same conditions (chapter 24)
        for tag, eit, pulses in (("near", ("87 D2 clock, AOMs", "87 D2 stretched, AOMs"), ("87 m = 0, near", "87 end, near")), ("far", ("87 D2 clock, EOM", overview.NOW_HIGH, "87 D2 stretched, EOM"), ("87 m = 0, far", "87 end, far")),
                                 ("heavy", ("85 D2 stretched, AOMs",), ("85 end, near",))):
            for key, case in (("ideal", "ideal"), ("20", "20 dB"), ("10", "10 dB"), ("many", "1e5 atoms"), ("all", "all"), ("sets", "sets")):
                a, b = (min((both[n][case][0] for n in names if case in both.get(n, {})), default=None) for names in (eit, pulses))
                if a and b:
                    heavy.update({"eit_%s_%s" % (tag, key): plain(a), "pulses_%s_%s" % (tag, key): plain(b)})
        heavy.update({"pulses_%s_ahead" % tag: "%.1f" % np.median(lead) for tag, lead in overview.leads_in_sets(root).items()})          # in one and the same apparatus
        heavy["pulses_near_wins"] = "%d" % overview.one_against_one(root)["wins"]
        r = next(r for r in read("37_best_scheme", "after.json")["rows"] if r["case"] == "modulators" and r["eit_us"] == 1e4)
        heavy.update(then_before=two_figures(r["n"][0]), then_after=plain(r["n"][r["times_us"].index(200.0)]))
    return dict(heavy, best_d1="%.3f" % n["D1"])


HOT_ATOMS = {"D2 clock, EOM": "clock", "D2 clock, EOM, 25 G": "field", "D1 stretched, EOM": "d1s", "D1 clock, laser": "laser"}          # the first pair of the study, and the three whose light hardly cools the atoms of the highest axial levels


def hot_content(rows, light=()):
    """what the atoms of the axial levels that the clouds leave out do to <n> (chapter 14, results/hot.json): their share of the cloud (hot_share, percent), and from 100/15 uK (hot_cold); for each pair of HOT_ATOMS <n> without them
    (hot_NAME_from) and with them (hot_NAME_all), with _20 and _10 at these extinction ratios (dB); and the most that they add to any other pair or to the pulses (hot_others)"""
    from . import optima as OPT
    v, whole = {}, lambda r: (r["n_window"] + r["adds"], (r["sem_window"] ** 2 + r["sem"] ** 2) ** 0.5)
    for r in rows:
        if r["name"] in HOT_ATOMS:
            key = "hot_" + HOT_ATOMS[r["name"]]
            dB = "" if r["extinction_dB"] is None else "_%g" % r["extinction_dB"]
            v.update({key + dB + "_from": plain(r["n_window"]), key + dB + "_all": "%.4f ± %.4f" % whole(r) if (key, dB) == ("hot_clock", "") else plain(whole(r)[0])})
    v.update({"hot_%s%s_light" % (HOT_ATOMS[r["name"]], "" if r["extinction_dB"] is None else "_%g" % r["extinction_dB"]): plain(min(r["after"]["n"], r["before"]["n"])) for r in light})          # in the light searched with these atoms (stage hot_light), or in the light before where that ends lower
    v.update({"hot_%s_%g_before" % (HOT_ATOMS[r["name"]], r["extinction_dB"]): plain(r["before"]["n"]) for r in light if r["extinction_dB"]})
    clock = next(r for r in rows if r["name"] == "D2 clock, EOM" and r["extinction_dB"] is None)
    v.update(hot_clock_two=plain(whole(clock)[0]), hot_share="%.1f" % (100 * next(g["share"] for g in clock["parts"] if g["low"] == 16)), hot_cold="%.2f" % (100 * OPT.starts("colder", 24)[2][:, 16:].sum()),
             hot_others="%.3f" % max(r["adds"] for r in rows if HOT_ATOMS.get(r["name"], "clock") == "clock"))
    return v


def second_mode_content(root):
    """<n> with one percent of every beam in LP02 (chapter 19), in light searched for it: lp_laser of the long-term design with its pump laser and lp_toned_clock of the clock pair with the shifting tone at the most favorable launch of the
    two cooling beams, and lp_laser_worst and lp_design_worst of the long-term design and of the design to build now at the least favorable one"""
    from . import optimize as O
    path = os.path.join(places.folder(root, "19_guided_mode"), "results") if "19_guided_mode" in places.numbered(root) else ""
    if not os.path.exists(os.path.join(path, "optimized.json")):
        return {}
    clouds = O.load(path, "optimized.json")["clouds"]
    v = {"lp_" + key: plain(clouds[name]["clouds"]["searched"]["n_window"]) for key, name in (("laser", "D1 clock, laser"), ("toned_clock", "D1 clock, toned")) if name in clouds}
    if os.path.exists(os.path.join(path, "launches.json")):
        worst = O.load(path, "launches.json")["clouds"]
        v.update({"lp_%s_worst" % key: plain(worst[name]["cloud"]["n_window"]) for key, name in (("laser", "D1 clock, laser"), ("design", "D2 clock, EOM")) if name in worst})
    return v


def alike_content(root):
    """<n> of the configurations of core.optima with every setting optimized at each extinction ratio (chapter 14): eq_LINE_PAIR_LIGHT_RATIO, such as eq_d2_clock_eom_pure, with the frequency of the acousto-optic modulator of the
    clock pair of the D2 line (MHz) and the field of its stretched pair (G) in the light of one EOM"""
    from . import optimize as O
    path = os.path.join(places.folder(root, "14_polarization"), "results") if "14_polarization" in places.numbered(root) else ""
    if not os.path.exists(os.path.join(path, "equal.json")):
        return {}
    v = {}
    for r in O.load(path, "equal.json")["rows"]:
        head, light = r["name"].split(", ")
        v["eq_%s_%s_%s" % (head.replace(" ", "_").lower(), light.lower(), "pure" if r["extinction_dB"] is None else "%g" % r["extinction_dB"])] = plain(r["n_window"])
        if r["extinction_dB"] is None and r["name"] == "D2 clock, EOM":
            v["eq_aom"] = "%.0f" % (0.5 * abs(r["y"][4]))
        if r["extinction_dB"] is None and r["name"] == "D2 stretched, EOM":
            v["eq_field"] = "%.0f" % abs(r["y"][5])
    n = {(r["name"], r["extinction_dB"]): r["n_window"] for r in O.load(path, "equal.json")["rows"]}
    v.update({"eq_ratio_" + ("pure" if dB is None else "%g" % dB): "%.1f" % (n["D2 clock, EOM", dB] / n["D2 stretched, EOM", dB]) for dB in (None, 20.0, 10.0) if ("D2 clock, EOM", dB) in n and ("D2 stretched, EOM", dB) in n})
    from . import overview
    if os.path.exists(os.path.join(path, "occupied.json")):       # in pure light with 1.4 and 14 partners in a site, of optimized light: oc_LINE_PAIR_LIGHT_PARTNERS
        for name, rows in overview.occupied(root).items():
            v.update({"oc_%s_%g" % (name.replace(", ", "_").replace(" ", "_").replace("'", "").lower(), n): plain(r["n_window"]) for n, r in rows.items()})
    if os.path.exists(os.path.join(path, "hot.json")):            # <n> in pure light with the atoms of the axial levels that the clouds leave out
        v.update(hot_content(O.load(path, "hot.json")["rows"], O.load(path, "hot_light.json")["rows"]))
    v.update(wave_content(root))
    return v


def wave_content(root):
    """<n> from 7 to 10 ms of the clouds of chapters 14 and 33 whose whole motion is a wave function, wave_LINE_PAIR_LIGHT, and on the classical orbits of the same atoms, orbit_LINE_PAIR_LIGHT, with their errors, the number of
    these atoms, and the mean ratio of the two over the configurations tested, wave_ratio, with how far the farther one lies from it in its own error"""
    from . import overview, waves_and_orbits as WO
    rows, v = overview.wave_rows(root), {}
    for name, r in rows.items():
        for kind, key in (("waves", "wave"), ("orbits", "orbit")):
            n, e = (r[kind][k] for k in ("n_window", "sem_window"))
            v["%s_%s" % (key, name.replace(", ", "_").replace(" ", "_").lower())] = "%.4f ± %.4f" % (n, e) if n < 0.02 or e < 0.00095 else "%.3f ± %.3f" % (n, e)
    if rows and all("ratio" in r for r in rows.values()):
        every = overview.every_wave(root)
        mean, error, each = WO.together(every)
        v.update(wave_cases="%d" % len(every), wave_shown="%d" % len(rows), wave_all="{:,}".format(sum(r["atoms"] for r in every)), wave_atoms="%d" % max(r["atoms"] for r in rows.values()), wave_fewer="%d" % min(r["atoms"] for r in rows.values()), wave_ratio="%.2f ± %.2f" % (mean, error), wave_far="%.1f" % WO.farthest(every), wave_least="%.0f" % (100 * min(each)), wave_most="%.0f" % (100 * max(each)), wave_percent="%.0f" % (100 * error))
    return v


def purity_clouds(root):
    """the clouds of the D2 line in impure light, by the extinction ratio (dB): of the clock pair with the second tone on the EOM at each power of its pump (chapter 14), and of the
    stretched pair at each phase of the ellipse, with its weak line (chapter 17)"""
    from . import optimize as O
    read = lambda chapter, file: O.load(os.path.join(places.folder(root, chapter), "results"), file)
    clock, pair = {}, {}
    for r in read("14_polarization", "pump.json")["lines"]["D2 tone"]:
        clock.setdefault(r["extinction_dB"], []).append(r)
    for r in read("17_stretched_pair", "tolerance.json")["pairs"]["D2 along"] + [r for r in read("17_stretched_pair", "impure.json")["pairs"]["D2 along"] if r["line"]]:
        if r["extinction_dB"]:
            pair.setdefault(r["extinction_dB"], []).append(r)
    return clock, pair


def same_purity_dB(root):
    """the extinction ratio below which the stretched pair on the D2 line is no colder than the clock pair with the second tone on the EOM, both at the settings for pure light and the
    stretched pair at the worse of two phases of the ellipse (chapters 14 and 17), linear in log <n> between the clouds computed"""
    clock, pair = purity_clouds(root)
    clock = {x: next(r["n_window"] for r in q if r["power_step"] == 0) for x, q in clock.items() if x}
    pair = {x: max(r["n_window"] for r in q) for x, q in pair.items()}
    dB = np.linspace(20.0, 10.0, 401)
    curve = lambda q: np.interp(dB, sorted(q), [np.log(q[k]) for k in sorted(q)])
    warmer = curve(pair) > curve(clock)
    if warmer[0] or not warmer[-1]:
        raise ValueError("the two pairs do not cross between 20 and 10 dB")
    return float(dB[int(np.argmax(warmer))])


def design_content(root):
    """the numbers of DESIGN.md on the sign of the field, at the optimum of chapter 7: the change of the two-photon frequency of the clock
    pair and the two-photon detuning of the second Lambda system from it, at the field of the optimum and reversed, from the
    diagonalization at the depth of the lattice, and <n> after 10 ms at both fields with the tones held at their frequencies at the optimum
    (core.manifold.run_field_fixed); the effect of the sidebands of the electro-optic modulator that the model omits (sidebands.json); and
    those of gravity along the vertical fiber (core.trap.gravity)"""
    from . import constants as k, optimize as O, structure, trap
    results = os.path.join(places.folder(root, "07_f1_interference"), "results")
    B0 = O.load(results, "optimum.json")["settings"]["B_G"]
    fixed = O.load(results, "field.json")["fixed"]
    U = trap.depth_MHz()

    def pair(B, g, e):
        E = structure.eigenstates("5S1/2", B, U)[0]
        return E[structure.STATES.index(e)] - E[structure.STATES.index(g)]
    clock = lambda B: pair(B, (1, -1), (2, 1))
    second = lambda B: pair(B, (1, 0), (2, 2)) - clock(B)
    values = dict(clock_reversal="%.2f" % abs(1e3 * (clock(-B0) - clock(B0))), B_opt=signed(1e3 * B0, 0),
                  second_offset=signed(1e3 * second(B0), 0), second_reversed=signed(1e3 * second(-B0), 0), **cloud_field_values(root),
                  n_forward=nval(fixed["finest"][len(fixed["finest"]) // 2]["n_10ms"]), n_reversed=nval(fixed["reversed"]["n_10ms"]))
    # the acousto-optic shift of every optimum of chapters 4 to 7, for each initial temperature, and the drive frequency |f_A|/2
    import glob
    shifts = [O.load(os.path.dirname(q), os.path.basename(q))["settings"]["aom_MHz"]
              for ch in ("04", "05", "06", "07") for q in glob.glob(os.path.join(root, "chapters", ch + "_*", "results", "optimum*.json"))]
    values.update(aom_low=("%.2f" % (1e-3 * max(shifts))).replace("-", "−"), aom_high=("%.2f" % (1e-3 * min(shifts))).replace("-", "−"),
                  drive_low="%.0f" % (0.5 * abs(max(shifts))), drive_high="%.0f" % (0.5 * abs(min(shifts))),
                  drive4_low="%.0f" % (0.25 * abs(max(shifts))), drive4_high="%.0f" % (0.25 * abs(min(shifts))))
    # the two configurations of the field (Two field configurations): the optimum near zero field and the optimum at high field of chapter 7,
    # and the rms of the field noise, the tones held, at which the first reaches the second, which the noise does not change
    opt7 = O.load(results, "optimum.json")
    high = min((q for q in opt7["refinement"].get("other_searches", []) if abs(q["x"][6]) > 10.0), key=lambda q: q["n_10ms"])
    field7 = O.load(results, "field.json")
    values.update(low_B=field_text(B0), low_n=nval(opt7["n_10ms"]), high_B=field_text(high["x"][6]), high_n=nval(high["n_10ms"]),
                  noise_axial7="%.0f" % noise_doubling(field7, opt7["n_10ms"], "axial"),
                  cross_axial="%.0f" % noise_crossing(field7, opt7["n_10ms"], high["n_10ms"], "axial"),
                  cross_iso="%.0f" % noise_crossing(field7, opt7["n_10ms"], high["n_10ms"], "isotropic"))
    if os.path.exists(os.path.join(results, "highfield.json")):         # its tolerance with the tones held, and the field reversed
        values.update({k: v for k, v in highfield_values(O.load(results, "highfield.json")).items() if k in ("hf_axial10", "hf_rel10")})
    values.update({k: v for k, v in designs_content(root).items() if k == "design_later"}, **wavelength_content(root),
                  **{k: v for k, v in alike_content(root).items() if k in ("eq_d2_clock_eom_pure", "eq_d1_clock_eom_pure", "eq_d1_clock_laser_pure", "eq_d2_clock_aoms_pure", "eq_d1_clock_aoms_pure")},
                  **{k: v for k, v in second_mode_content(root).items() if k != "lp_design_worst"})   # the choice of the line (Transition)
    sb = O.load(results, "sidebands.json")           # the sidebands of the electro-optic modulator that the model omits (run.py sidebands)
    values.update(sb_beta="%.3f" % sb["beta"], sb_share="%.1f" % (100 * sb["omitted_power_share"]), sb_change=signed(100 * sb["change"], 2),
                  sb_raman="%.2f" % (100 * sb["raman_ratio"]))
    # the radio frequency of the acousto-optic modulator in a double pass, |f_A| / 2, over the optima that carry it
    rf = [abs(O.load(os.path.join(places.folder(root, d), "results"), "optimum.json")["settings"]["aom_MHz"]) / 2 for d in places.numbered(root)
          if os.path.exists(os.path.join(places.folder(root, d), "results", "optimum.json"))
          and "aom_MHz" in O.load(os.path.join(places.folder(root, d), "results"), "optimum.json")["settings"]]
    if rf:
        values.update(aom_rf_low="%.0f" % min(rf), aom_rf_high="%.0f" % max(rf))
    from scipy.special import jv                     # the share of the power in the omitted orders at the optima of chapters 8 and 9
    for key, chapter in (("8", "08_cloud"), ("9", "09_radial_motion")):
        if os.path.exists(os.path.join(places.folder(root, chapter), "results", "optimum.json")):
            beta = O.load(os.path.join(places.folder(root, chapter), "results"), "optimum.json")["settings"]["beta"]
            values.update({"sb_beta" + key: "%.2f" % beta, "sb_share" + key: "%.0f" % (100 * (1 - jv(0, beta) ** 2 - jv(1, beta) ** 2))})
    import config
    Tr, Tz = config.STARTS["default"]               # two atoms in one site, at the default initial temperature and in the axial ground state
    collide = {"thermal": trap.pair_collision_time_s(Tr, Tz), "ground": trap.pair_collision_time_s(Tr, 0.0)}
    values.update(pair_thermal="%.2f" % collide["thermal"], pair_ground="%.2f" % collide["ground"],
                  pair_factor="%.0f" % (collide["ground"] / (1e-3 * config.COOLING_TIME_MS)))
    values.update({k: v for k, v in density_content(root).items() if k in ("dn_low", "dn_high")}, **{k: v for k, v in last_chapters_content(root).items() if k in ("lo_n", "lo_study", "lo_W")})
    tr = O.load(results, "transfer.json")           # the settings found at 200/30 uK, from the colder and the hotter start
    values.update(transfer_nc="%.2f" % O.load(results, "optimum_colder.json")["nbar_start"], transfer_c=nval(tr["colder"]),
                  transfer_nh="%.2f" % O.load(results, "optimum_hotter.json")["nbar_start"], transfer_h=nval(tr["hotter"]),
                  own_c=nval(O.load(results, "optimum_colder.json")["n_10ms"]), own_h=nval(O.load(results, "optimum_hotter.json")["n_10ms"]))
    g = trap.gravity()
    ld, up = trap.loading(), k.D2["wavelength_nm"]                             # the lattice above the tip of the fiber, at the molasses
    eta = trap.lamb_dicke(wavelength_nm=up)
    n_mol = 1.0 / np.expm1(trap.axial_frequency_kHz() / ld["compression"] / (k.KHZ_PER_UK * config.MOLASSES_TEMPERATURE_UK))
    values.update(tip_height="%g" % config.LOADING_HEIGHT_MM, tip_w="%.0f" % ld["w_um"], tip_wider="%.1f" % ld["compression"], tip_shallower="%.0f" % ld["compression"] ** 2,
                  tip_wz="%.0f" % (trap.axial_frequency_kHz() / ld["compression"]), tip_eta0="%.2f" % eta, tip_eta="%.2f" % (eta * np.sqrt(ld["compression"])),
                  tip_param0="%.1f" % ((2 * eta) ** 2 * (2 * trap.thermal_occupation(config.STARTS["default"][1]) + 1)),
                  tip_param="%.1f" % (4 * eta ** 2 * ld["compression"] * (2 * n_mol + 1)))
    values.update(gravity_site="%.2f" % g["site_kHz"], gravity_nu="%.0f" % trap.axial_frequency_kHz(), gravity_depth="%.2f" % U,
                  gravity_sag="%.1f" % g["sag_pm"], gravity_coupling="%.0f" % g["coupling_Hz"], gravity_x0="%.1f" % g["x0_nm"],
                  gravity_barrier=sci(g["barrier"], 0))
    best = best_content(root)
    values.update({k: best[k] for k in ("free_d2_clock", "free_d1_shifted", "free_lines", "pulses_near_wins") if k in best}, **{k: v for k, v in light_content(root).items() if k not in ("light_aom", "light_sum")}, **{k: v for k, v in cloud_cases_content(root).items() if k == "cc_sw1_now"}, **{k: v for k, v in fair_content(root).items() if k == "fair_ideal_cn"})
    values.update({k: v for k, v in uses_content(root).items() if k in ("use_shift", "use_home", "use_circle_d1", "use_circle_free", "use_t_held", "use_t_long", "use_free_gradient", "use_bear_stretched", "use_bear_end")})
    lattice = lattice_content(root)
    values.update({k: lattice[k] for k in ("lat_nm_852_d2c", "lat_at_0.5_d2c", "lat_range_lo_d2c", "lat_range_hi_d2c", "lat_tol_lo_d2c", "lat_tol_hi_d2c", "lat_deep_W", "lat_deep_clock", "lat_deep_share_clock") if k in lattice})
    return {}, values


FAIR_KEYS = {"87 D2 clock, EOM": "cn", "87 D2 clock, EOM, 25 G": "ch", "87 D2 stretched, EOM": "sn", "87 D2 clock, AOMs": "ac", "87 D2 stretched, AOMs": "as", "85 D2 stretched, AOMs": "hs"}
FAIR_CASES = {"ideal": "ideal", "20 dB": "dB20", "10 dB": "dB10", "R 0.25": "R25", "R 0.15": "R15", "LP02 1 percent": "lp1", "LP02 3 percent": "lp3", "10 mG": "g10", "1e4 atoms": "a4", "1e5 atoms": "a5", "100 uK": "cold", "all": "all"}


def fair_content(root):
    """the values of the configurations of the D2 line with every setting optimized for each condition of the apparatus (chapter 24): fair_CONDITION_CONFIGURATION, the medians and the 68 percent ranges over the unmeasured apparatus
    fair_median_, fair_from_ and fair_to_, and the clouds of both isotopes from the same vapor (chapter 33): vapor_ISOTOPE_PAIR_CONDITION"""
    from . import optimize as O
    two, out, there = plain, {}, lambda chapter, file: os.path.join(places.folder(root, chapter), "results", file)
    from . import overview
    for name, rows in overview.fair_rows(root).items():
        out.update({"fair_%s_%s" % (FAIR_CASES[case], FAIR_KEYS[name]): two(r["n_window"]) for case, r in rows.items() if case in FAIR_CASES})
    now = overview.fair_rows(root).get(overview.NOW_PARTS, {}).get("ideal")          # the design to build now with its light optimized: the atoms at the start that end in n = 0, and those lost, in percent
    if now:
        out.update(fair_held_cn="%.0f" % (100 * now["P0"] * (1 - now["lost_10ms"])), fair_lost_cn="%.0f" % (100 * now["lost_10ms"]))
    for name, key in ((overview.NOW_PARTS, "cn"), (overview.NOW_STRETCHED, "sn")):          # G and MHz, the field and the drive of the AOM in pure light
        r = overview.fair_rows(root).get(name, {}).get("ideal")
        if r:
            out.update({"fair_field_" + key: "%.*f" % (1 if abs(r["y"][5]) < 10 else 0, abs(r["y"][5])), "fair_drive_" + key: "%.0f" % (-0.5 * r["y"][4])})
    aom = [-0.5 * r["y"][4] for r in O.load(os.path.dirname(there("24_tolerances", "optimized.json")), "optimized.json")["clouds"].get("87 D2 clock, EOM", {}).values()] if os.path.exists(there("24_tolerances", "optimized.json")) else []
    out.update(dict(fair_aom_from="%.0f" % np.quantile(aom, 0.16), fair_aom_to="%.0f" % np.quantile(aom, 0.84)) if aom else {})          # MHz, the best drive of the clock pair over the apparatus that are not measured
    steady = [overview.fair_rows(root).get(overview.NOW_STRETCHED, {}).get(k) for k in ("ideal", "20 dB", "10 dB", "R 0.25", "LP02 1 percent", "10 mG")]          # one condition of the light or of the field at a time
    out.update({"fair_worst_sn": two(max(r["n_window"] for r in steady))} if all(steady) else {})
    if os.path.exists(there("24_tolerances", "now.json")):          # the stretched pair with the drive of the AOM that suits the clock pair
        out["fair_same_aom"] = two(next(r["n_window"] for r in O.load(os.path.dirname(there("24_tolerances", "now.json")), "now.json")["rows"] if r["extinction_dB"] is None))
    for name, (gain, error) in overview.shield_gain(root).items():          # percent, how much lower <n> is over the apparatus in a field that repeats
        if name in FAIR_KEYS:
            out.update({"fair_gain_" + FAIR_KEYS[name]: "%.0f" % (100 * gain), "fair_gain_%s_error" % FAIR_KEYS[name]: "%.0f" % max(1, 100 * error)})
    if overview.high_rows(root):                                  # G, the error of the field that the clock pair tolerates at 25 G
        out.update(high_bears="%.1f" % (1e-3 * overview.high_borne(root)), high_turned="%.0f" % overview.high_turned(root))
    if os.path.exists(there("24_tolerances", "fields.json")):          # percent, the light in LP02 at which the clock pair reaches the same <n> near 4 G and at 25 G with a quarter of the light returned
        same = O.load(os.path.dirname(there("24_tolerances", "fields.json")), "fields.json")
        out.update(same_20="%.1f" % np.interp(20, same["dB"], same["lines"]["0.25"]["share"]))
    dense = [rows["1e5 atoms"]["n_window"] for name, rows in overview.fair_rows(root).items() if "1e5 atoms" in rows]
    out.update({"fair_least_a5": two(min(dense))} if dense else {})          # the coldest configuration of the D2 line in a cloud of 1e5 atoms
    if os.path.exists(there("24_tolerances", "optimized.json")):
        for name, rows in O.load(os.path.dirname(there("24_tolerances", "optimized.json")), "optimized.json")["clouds"].items():
            if name not in FAIR_KEYS:                              # the configurations with a given AOM
                continue
            n = np.array([r["n_window"] for r in rows.values()])
            out.update({"fair_%s_%s" % (k, FAIR_KEYS[name]): two(np.quantile(n, q)) for k, q in (("median", 0.5), ("from", 0.16), ("to", 0.84))})
            out["fair_ground_" + FAIR_KEYS[name]] = "%.0f" % (100 * np.median([r["P0"] for r in rows.values()]))
    if os.path.exists(there("33_aom_light", "vapors.json")):
        light = O.load(os.path.dirname(there("33_aom_light", "vapors.json")), "vapors.json")
        for iso, cases in (("85", overview.heavy_rows(root)), ("87", {case: q["rows"] for case, q in light.get("87", {}).items()})):
            for case, rows in cases.items():
                for r in rows:
                    key = "%gdB" % r["extinction_dB"] if r["extinction_dB"] else "%gmG" % r["scatter_mG"] if r.get("scatter_mG") else "%.0f" % (10 * r["partners"]) if r["partners"] else "one"          # ten times the partners in a site
                    out["vapor_%s_%s_%s" % (iso, case.replace(" ", "_"), key)] = two(r["n_window"])
    return out


def noise_content(tolerances):
    """the smallest amplitudes of the noise of chapter 42 at which <n> of any scheme rises by half, for the pages that name them"""
    one = lambda x: "%.0f" % x if abs(x) >= 9.5 else "%.1f" % x
    least = lambda name: min(q["at"] for q in tolerances["rows"][name].values() if q["at"] is not None)
    return dict(tol_laser=one(least("laser frequency")), tol_ratio="%.0f" % least("control alone"), tol_field="%.0f" % least("field"), tol_phase="−%.0f" % abs(least("phase of the lattice, 300 kHz")), tol_mains="%.0f" % least("field at 50 Hz"), tol_trigger="%.0f" % tolerances.get("trigger_mG", 0))


def returned_content(root):
    """the design to build now with an error of the power of the returned beam (chapter 24): the errors in percent at which <n> has risen by a quarter, and <n> over that of the design with 10 percent less power, in the clouds, and
    in the estimate with the tones set again on the two resonances (percent)"""
    with open(os.path.join(root, "chapters", "24_tolerances", "results", "parameters.json"), encoding="utf-8") as fh:
        q = json.load(fh)["clouds"]["D2 clock, EOM"]
    r, n0 = q["parameters"]["returned power"], q["base"]["n_window"]
    e, n = np.array(r["errors"]), np.log(np.array(r["estimate"]) / q["estimate"] / 1.25)
    at = [float(np.interp(0.0, *(v[np.argsort(n[side])] for v in (n[side], e[side])))) for side in (e <= 0, e >= 0)]
    less = next(c for c in r["clouds"] if c["error"] == -10.0)
    return dict(back_less="%.0f" % abs(at[0]), back_more="%.0f" % at[1], returned_held="%.1f" % (1 + less["change"] / n0), returned_10="%.0f" % (100 * (r["set_again"][0] / q["estimate"] - 1)))


def formula_error(root):
    """how near the formula of chapter 24 comes to the clouds of the clock pair in an apparatus outside its fit, in percent to the nearest 5: the larger of the root mean squares over the apparatus drawn after its form was fixed and over
    the cases left out of the fit in turn"""
    there = os.path.join(root, "chapters", "24_tolerances", "results")
    with open(os.path.join(there, "fresh.json"), encoding="utf-8") as fh:
        off = [np.log(r["law"] / r["n_window"]) for rows in json.load(fh)["clouds"].values() for r in rows]
    with open(os.path.join(there, "law.json"), encoding="utf-8") as fh:
        left = json.load(fh)["clouds"]["87 D2 clock, EOM"]["left_out"]
    return "%.0f" % (5 * np.rint(20 * max(left, float(np.sqrt(np.mean(np.square(off)))))))


def first_content(root):
    """the numbers of docs/FIRST_EXPERIMENT.md beside those of the other pages: the clock pair with a quarter of the light returned and in the settings of the ideal conditions (chapter 24), the launch of the two cooling beams
    (chapter 19), and the atoms of one run from the molasses to the counts (chapter 45)"""
    from . import optimize as O, optima as OPT
    read = lambda c, f: O.load(os.path.join(places.folder(root, c), "results"), f + ".json")
    done = places.numbered(root)
    if "45_lattice_light" not in done or not os.path.exists(os.path.join(places.folder(root, "19_guided_mode"), "results", "launch.json")):
        return {}
    first, launch, run = read("24_tolerances", "first"), read("19_guided_mode", "launch"), read("45_lattice_light", "experiment")
    v = {"first_%g" % r["extinction_dB"]: plain(r["n_window"]) for r in first["rows"] if r["R"] == 0.25}
    for r in first["kept"]:
        v["first_kept_" + ("%g" % r["extinction_dB"] if r["extinction_dB"] else "R%g" % (100 * r["R"]))] = plain(r["n_window"])
    for name, tag in (("D2 clock, EOM", "cn"), ("D2 stretched, EOM", "sn")):
        q = launch["clouds"].get(name, {})
        for key, n in (("sums", [r["n_window"] for r in q.get("sums", []) if r["share"] == 0.01]), ("beams", [r["held"]["n_window"] for r in q.get("beams", [])])):
            if n:
                v.update({"launch_%s_%s_%s" % (key, tag, end): plain(value) for end, value in (("low", min(n)), ("high", max(n)), ("mean", float(np.mean(n))))})
    axis, beside, optics = (read("47_launch", f) for f in ("centered", "displaced", "optics"))          # five sets of phases near the length of the fiber in the vacuum chamber: Gaussian beams, an iris for every beam, and a focus 2 um from the axis
    for key, n in (("gauss", [r["n_window"] for r in axis["Gaussian"]]), ("iris", [r["n_window"] for r in beside["clouds"] if r["um"] == 0]), ("beside", [r["n_window"] for r in beside["clouds"] if r["um"] == 2.0])):
        v.update({"launch_%s_low" % key: plain(min(n)), "launch_%s_high" % key: plain(max(n)), "launch_%s_mean" % key: plain(float(np.mean(n)))})
    n = [r["iris"]["n_window"] for r in read("47_launch", "sets")["rows"]]          # the likely sets of conditions with an iris of fixed size for every beam
    v.update(law_near=formula_error(root))
    v.update(left_median=two_figures(float(np.median([r["unchanged"]["n_window"] for r in read("24_tolerances", "unchanged")["rows"]]))))          # the light of the ideal conditions, left as it is in the 32 sets of conditions
    v.update(launch_sets_iris=plain(float(np.median(n))), launch_sets_from=plain(float(np.quantile(n, 0.16))), launch_sets_to=plain(float(np.quantile(n, 0.84))))
    v.update(launch_gauss_other="%.1f" % (100 * optics["gaussian"]["outside"]), launch_iris_other="%.2f" % (100 * next(r for r in optics["sizes"] if abs(r["size"] - 1) < 1e-6)["outside"]))
    r, warm = next(q for q in run["rows"] if q["partners"] and q["extinction_dB"] == 20.0), next(q for q in read("45_lattice_light", "heated")["rows"] if q["power_mW"] is None)
    v["run_rise"] = plain(warm["heated"][0] - warm["still"][0])
    inside = run["captured"] * run["carried"]
    v.update(run_captured=plain(100 * run["captured"]), run_carried="%.0f" % (100 * run["carried"]), run_kept="%.0f" % (100 * r["trapped"]), run_home="%.0f" % (100 * r["home"]), run_whole=plain(100 * inside * r["trapped"] * r["home"]), run_level="%.1f" % run["level"], run_after=plain(r["after"]),
             run_across="%.0f" % run["across_uK"], run_along="%.0f" % run["along_uK"], run_molasses=sci(1e4 / inside, 1), run_ms="%.0f" % run["time_ms"])
    y, R = next(r["y"] for r in first["rows"] if (r["R"], r["extinction_dB"]) == (0.25, 20.0)), OPT.R
    OPT.R = float(np.log10(0.25))                                  # the parameters of the light with a quarter of it returned
    k, OPT.R = OPT.parameters("D2 clock, EOM", y, 20.0), R
    v.update(first_field="%.1f" % y[5], first_aom="%.0f" % abs(k["aom_MHz"]), first_drives=" and ".join("%.3f GHz" % (1e-3 * d[0]) for d in k["drives"]))
    return v


def uses_content(root):
    """the numbers of chapters 24, 39 and 40 that docs/APPLICATIONS.md quotes"""
    from . import constants as C, optimize as O, overview
    done = places.numbered(root)
    if "39_circular_lattice" not in done or "40_uses" not in done:
        return {}
    read = lambda c, f: O.load(os.path.join(places.folder(root, c), "results"), f + ".json")
    s, r, n, h = read("39_circular_lattice", "storage"), read("40_uses", "release"), read("40_uses", "sensing"), read("39_circular_lattice", "shield")
    ms = lambda name: 1e-3 * s["cases"][name]["useful_us"]
    own = next(q for q in read("17_stretched_pair", "own")["pairs"]["D2 clock"] if q["extinction_dB"] is None)
    shot = 1 / (2 * np.pi * 1e6 * C.GROUND_HFS_MHZ * 0.05 * 100)          # two pulses 50 ms apart, 1e4 atoms
    circular = [r["n_window"] for r in read("39_circular_lattice", "clouds")["rows"] if r["light"] == "EOM" and r["circular"] == 1 and r["extinction_dB"] is None]
    even = next(c["n_window"] for c in read("34_cooling_channels", "wide")["87"]["clouds"] if (c["line"], c["light"]) == ("D1", "uniform"))          # in cooling light as strong at every distance from the axis
    circled, freed = (next(r["n_window"] for r in read("39_circular_lattice", "stretched")["circular"]["-1"]["D1 stretched, " + light]["rows"] if r["extinction_dB"] is None and not r["partners"]) for light in ("EOM", "AOMs"))
    top = max(read("39_circular_lattice", "deep")["rows"], key=lambda r: r["power_W"])          # the deepest lattice, in circular and in linear light
    below = next(r["n_window"] for r in read("28_lattice_map", "equal")["rows"] if r["name"] == "D2 clock, EOM" and r["wavelength_nm"] == 1064.0 and r["power_W"] == top["power_W"])
    w, light = n["shared"], overview.both_methods(root)["87 D2 clock, EOM"]          # the smallest rate of heating with the collisions, and the light searched for the number of atoms
    guide, best = next(g["kept"] for g in r["guide"] if (g["final"], g["ramp_ms"]) == (0.25, 5.0)), int(np.argmin(w["rate_per_s"]))
    more = dict(use_best_atoms="%d" % (100 * round(w["atoms"][best] / 100)), use_best_rate=plain(w["rate_per_s"][best]), use_guide="%.0f" % (100 * guide),
                use_across="%.0f" % (100 * r["across"]), use_noise_best="%.0f" % abs(w["noise_dB"]), use_best_noise=plain(min(w["intensity_per_s"])), use_lift="%.0f" % (w["collisions_per_s"] * w["lifted"]), use_above=plain(100 * (1 - r["levels"][0])),
                **{"use_light_" + case.split()[0]: plain(light[case][0]) for case in ("ideal", "1e4 atoms", "1e5 atoms")})
    return dict(more, circular_eom=plain(min(circular)), circular_deep=plain(top["n_window"]), circular_deep_lin=plain(below), circular_deep_W="%g" % top["power_W"], use_wide=plain(even), use_circle_d1=plain(circled), use_circle_free=plain(freed), use_shift=plain(abs(1e3 * read("39_circular_lattice", "shifts")["others_kHz"]["clock"]["0"])), use_home="%.0f" % (100 * own["home"]), use_t_linear="%.2f" % ms("linear"), use_zero="%.2f" % s["zero_G"], use_t_still="%.0f" % ms("circular, still field"), use_t_held=plain(h["free_space_ms"]), use_t_long=plain(h["long_ms"]), use_free_gradient=plain(float(np.mean(h["gradient"]["free space"]))), use_bear_stretched="%.0f" % h["schemes"]["D2 stretched, EOM"]["twice_mG"], use_bear_end="%.0f" % h["schemes"]["end"]["twice_mG"], use_t_best="%.0f" % ms("lower field, gradient 0 mG"), use_lower="%.0f" % abs(1e3 * s["lower_G"]), use_T_low="%.0f" % (1e3 * r["cases"]["cooled, lowered"]["T_uK"]),
                use_moved="%.0f" % (100 * np.interp(20.0, r["taus_us"], r["cases"]["cooled, lowered"]["transferred"])), use_noise="%.0f" % abs(w["noise_alone_dB"]), use_clock=sci(shot, 1))


def _with_kept(left):
    """the fractions that the population of the cloud leaves out (core.cloud.left_out), with the fraction it keeps, (1 - unbound)(1 - beyond)"""
    return dict(left, kept=left.get("kept", (1 - left["unbound"]) * (1 - left["beyond"])))


# The chapters by theme, for the map of the chapters (core.overview.chapters_figure) and the list below it in chapters/README.md
# (chapters_block): (title, the sentence that says what the theme answers, its chapters). The number of a chapter is that of its folder and
# keeps the order in which the model grew. A new chapter joins a theme here, and its drawing and short title join ICONS and TITLES of core/overview.py.
THEMES = (
    ("One atom on the fiber axis",
     "From a three-level atom to the sixteen sublevels of the D1 line in the light of one laser.",
     (THEORY, "01_three_level", "02_lattice_motion", "03_d1_manifold", "04_eom_aom", "05_stark_zeeman", "06_second_dark_state", "07_f1_interference")),
    ("The cloud in the core",
     "The atoms fill the core, move through it, share sites and absorb the light.",
     ("08_cloud", "09_radial_motion", "10_trajectories", "21_anti_trapping", "23_density", "26_optical_depth")),
    ("The cooling light",
     "The D2 line, optical pumping, impure light and other pairs of sublevels.",
     ("11_d2_line", "12_pump_laser", "13_second_drive", "14_polarization", "17_stretched_pair", "18_initial_temperature", "27_dark_states")),
    ("Free tones and further couplings",
     "Every tone with its own frequency and power, further tones, and light that changes in time.",
     ("32_free_tones", "33_aom_light", "34_cooling_channels", "38_changing_light", "44_tripods")),
    ("The lattice and the guided mode",
     "The power, the wavelength, the mode and the polarization of the light that holds the atoms.",
     ("16_light_powers", "19_guided_mode", "22_trapping_wavelength", "25_lp02_lattice", "28_lattice_map", "39_circular_lattice", "47_launch")),
    ("Raman pulses",
     "They measure ⟨n⟩ inside the fiber and can also cool the atoms. The lattice laser can drive them.",
     ("15_raman_thermometry", "30_thermometry_claims", "35_repeated_pulses", "36_raman_cooling", "37_best_scheme", "45_lattice_light")),
    ("The experiment",
     "The loading and the tolerances, the noise and the sequences of a run, and the interpretation of a measurement.",
     ("20_transport", "24_tolerances", "29_field_noise", "41_sequences", "42_noise", "43_claims")),
    ("Applications and other atoms",
     "Applications of the cooled cloud, and the same design for another atom.",
     ("31_rubidium85", "40_uses", "46_cesium")),
)


def done_chapters():
    """the folders of the numbered chapters of THEMES, without the theory. The counts of the README come from THEMES alone, so that a chapter folder that it does not list yet changes none of them"""
    return [c for _, _, chapters in THEMES for c in chapters if c != THEORY]


def excited(P0):
    """the population outside the axial ground level, 1 - P0, to two significant figures, the digits of <n> at an optimum"""
    return sci(1 - P0, 1)


def ratio3(x):
    """a ratio of Rabi frequencies, or another searched dimensionless setting, to three significant figures, the resolution of a search"""
    return "%.*f" % (max(0, 2 - int(np.floor(np.log10(abs(x))))), x)


def number_word(k):
    """a count from 0 to 99 in words: eleven, twenty-two"""
    ones = ("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen "
            "nineteen").split()
    tens = "twenty thirty forty fifty sixty seventy eighty ninety".split()
    if k < 20:
        return ones[k]
    return tens[k // 10 - 2] + ("-" + ones[k % 10] if k % 10 else "")


def chapters_block(root):
    """the chapters by theme, for chapters/README.md: a heading for each theme, the sentence that says what it answers, and its chapters, each a link to its page"""
    out = []
    for title, intro, chapters in THEMES:
        links = []
        for c in chapters:
            with open(os.path.join(places.folder(root, c), "README.md"), encoding="utf-8") as f:
                name = f.readline().lstrip("# ").strip()
            links.append("[%s](%s/README.md)" % (name, posixpath.relpath(places.path(c), "chapters")))
        out += ["### %s" % title, "", intro, "", " · ".join(links), ""]
    return "\n".join(out).rstrip()


# the photographs of the guided 1064 nm light whose fits the pages quote (images/apparatus/profiles/NAME_widths.json)
MODE_PHOTO, MODE_PHOTO_10W = "6.5W__20", "10W__3"

# the pages of the repository that hold the generated parts of the README content (headline_content), each holding those it marks
ROOT_PAGES = ("README.md", "docs/RESULTS.md", "docs/IMPLEMENTATIONS.md", "START_HERE.md", "chapters/README.md", "docs/TESTING.md", "docs/NOTATION.md", "docs/OPEN_QUESTIONS.md", "docs/APPARATUS.md", "docs/LIMITATIONS.md", "docs/MEASUREMENT.md", "docs/FIRST_EXPERIMENT.md",
              "docs/APPLICATIONS.md", "docs/OPTICS.md", "docs/MODULATORS.md")


def thermometry_content(path):
    """the values of the Raman thermometry, from the results of chapter 15: the Raman spectrum of the cloud of
    chapter 10 before the cooling and after 10 ms, the reading of <n> from the ratio of its sidebands, the background of the Raman beams
    against their detuning, and the atoms that a reading of <n> needs"""
    with open(path, encoding="utf-8") as f:
        th = json.load(f)
    def figs(x, n=2):                                               # n significant figures, trailing zeros kept: 6.0, 0.60, 35, 120
        x = float("%.*g" % (n, x))
        if x == 0 or abs(x) >= 10 ** (n - 1):
            return "%.0f" % x
        return "%.*f" % (n - 1 - int(np.floor(np.log10(abs(x)))), x)
    two = figs
    b, a = th["budget"], th["after"]
    design = {r["detuning_GHz"]: r for r in th["detunings"]}[b["detuning_GHz"]]
    clock, sigma = design["clock"], design["sigma"]
    reach = {r["label"]: r for r in th["reach"]}
    pred, mid = reach["prediction"], reach["0.05"]
    atoms = lambda r, eps="0.0001": r["eps_" + eps]["atoms_per_point"]
    nR = pred["eps_0"]["nbar_R"]                                    # the reading of the propagated pulse after 10 ms, without residual
    if abs(pred["eps_0"]["ratio"] / (1 - pred["eps_0"]["ratio"]) / nR - 1) > 1e-9:
        raise ValueError("the README states that its sideband ratio of the sampled points reads <n>_R")
    scan = th["area_scan"]
    at_design = min(scan, key=lambda q: abs(q["area"] - b["pulse_area"]))
    if any(r["shift"]["side"] != "lower" for r in th["reach"]) or [r["label"] for r in th["reach"]] != ["prediction", "0.05", "0.1"]:
        raise ValueError("the page states the tolerance on a shift toward lower delta for the three clouds of the reach figure")
    tol = min(r["shift"]["kHz"] for r in th["reach"])               # the smallest shift of every line that biases a reading by BIAS_LIMIT
    spread = {q["power"]: q for q in th["spread"]}                  # the same mean <n> spread as p(r)^k over the radii
    if not (abs(spread[0.0]["bias"]) < 0.01 and spread[-1.0]["bias"] < 0 < spread[1.0]["bias"]):
        raise ValueError("the page states that an even spread is read within 1 percent, one toward the edge low and one toward the axis high")
    tail = th["tail"]                                               # the reading of clouds with the P0 of chapter 10: thermal, then hot parts
    if not ([q["n_hot"] for q in tail] == [0.0, 0.5, 1.0, 2.0] and all(q["bias"] < tail[0]["bias"] < 0 for q in tail[1:])):
        raise ValueError("the page states hot parts of mean 0.5, 1 and 2, and that each reads lower than the thermal rebuild, itself low")
    values = dict(th_eta="%.2f" % th["eta_R"], th_wz="%.0f" % th["omega_z_kHz"], th_wz_cut="%.0f" % th["omega_z_cut_kHz"],
                  th_tau="%.0f" % th["tau_us"],
                  th_period="%.2f to %.2f" % (th["radial_period_us"][0] * 1e-3, th["radial_period_us"][2] * 1e-3),
                  th_nR10=sci(nR, 2), th_bias10="%.0f" % abs(100 * (nR / a["nbar_chapter"] - 1)),
                  th_n10c3=sci(a["nbar_chapter"], 2),
                  th_axis01="%.2f" % at_design["axis_01"], th_levels="%d" % b["pulse_levels"],
                  th_r10="%.1f" % (100 * a["ratio"]),
                  th_blue="%.1f" % b["blue_transfer"],
                  th_area="%.1f" % b["pulse_area"], th_rabi="%.0f" % b["raman_peak_kHz"],
                  th_detuning="%.0f" % b["detuning_GHz"], th_b=nval(b["background"]), th_lambda="%.2f" % b["wavelength_nm"],
                  th_drift="%.1f" % (100.0 / b["detuning_GHz"]),
                  th_tail="%.0f" % (100 * (a["nbar_chapter"] - (1 - th["P0_10ms"])) / a["nbar_chapter"]),
                  th_tail_thermal="%.0f" % (100 * a["nbar_chapter"] / (1 + a["nbar_chapter"])),
                  th_tail_lo="%.0f" % min(abs(100 * q["bias"]) for q in tail[1:]),
                  th_tail_hi="%.0f" % max(abs(100 * q["bias"]) for q in tail[1:]),
                  th_share="%.1f" % (100 * b["background"] / b["red_transfer"]),
                  th_P1="%.0f" % b["powers_uW"][0], th_P2="%.0f" % b["powers_uW"][1],
                  th_shift_diff="%.1f" % abs(b["light_shift_kHz"]), th_shift_sigma="%.0f" % abs(sigma["light_shift_kHz"]),
                  th_shift_common="%.0f" % abs(b["common_shift_kHz"]), th_shift_depth="%.1f" % (100 * abs(b["common_shift_kHz"]) / b["depth_kHz"]),
                  th_clock_ratio="%.0f" % (clock["background"] / b["red_transfer"]),
                  th_clock_P1="%.0f" % (1e-3 * clock["powers_uW"][0]), th_clock_P2="%.0f" % (1e-3 * clock["powers_uW"][1]),
                  th_field="%.2f" % b["field_kHz_per_mG"],
                  th_tol_mG="%.0f" % (tol / b["field_kHz_per_mG"]),
                  th_nu02="%.0f" % th["nu02_kHz"], th_nu02_cut="%.0f" % th["nu02_cut_kHz"],
                  th_points="%d" % pred["eps_0"]["points"],
                  th_from="%.0f" % b["sample_kHz"][0], th_to="%.0f" % b["sample_kHz"][1],
                  th_atoms_pred=nval(atoms(pred)), th_atoms_mid=nval(atoms(mid)),
                  th_total_mid=nval(atoms(mid) * mid["eps_0"]["points"]),
                  th_eta_mw=sci(b["eta_microwave"], 0),
                  th_n_side="%d" % ((pred["eps_0"]["points"] - b["background_points"]) // 2),
                  th_res_pred="%.1f" % (atoms(pred, "0.001") / atoms(pred)),
                  th_red_atoms_mid="%.1f" % (1e3 * mid["eps_0.0001"]["red_mean"]),
                  th_spread_even="%.1f" % (np.ceil(1e3 * abs(spread[0.0]["bias"])) / 10),
                  th_spread_low="%.0f" % abs(100 * spread[-1.0]["bias"]), th_spread_high="%.0f" % (100 * spread[1.0]["bias"]), th_precision="%.0f" % (100 * b["precision"]))
    det_rows = {r["label"]: {q["sigma"]: q["atoms_per_point"] for q in r["noise"]} for r in th["detection"]}
    if any(r["atoms_per_shot"] != 1000 for r in th["detection"]) or list(det_rows) != ["prediction", "0.05", "0.1"]:
        raise ValueError("the page counts 10^3 atoms per shot for the three clouds of the reach figure")
    values.update(th_count1_factor="%.1f" % (det_rows["prediction"][1.0] / det_rows["prediction"][0.0]))
    from . import raman
    count = raman.absorption_count()                             # the atoms counted by their absorption, and the shots of the spectrum of a cloud at <n> = 0.05
    few, many = (raman.shots(mid, b["background"], count["noise"], n) for n in (1e3, 1e4))
    if many > 1:
        raise ValueError("the page states one shot per point at 10^4 atoms per shot")
    values.update(th_od=sci(count["share"], 1), th_photons="%d" % raman.COUNT_PHOTONS, th_count_noise="%.1f" % count["noise"],
                  th_count_heat="%.0f" % (100 * count["heat"]), th_shots="%.0f" % float("%.2g" % (few * mid["eps_0"]["points"])))
    par = th["parametric"]
    minus = lambda x: ("−%.0f" if x < 0 else "%.0f") % abs(x)
    values.update(th_par_2nuz="%.0f" % (2 * par["nu_z_kHz"]),
                  th_par_2nur="%.1f" % (2 * par["nu_r_kHz"]), th_par_W=two(par["W_per_s"]), th_par_nss=nval(par["n_ss"]),
                  th_par_Sz=minus(par["S_z_dB"]), th_par_Sr=minus(par["S_r_dB"]), th_par_rise="%.0f" % (100 * par["rise"]),
                  th_par_Sprobe=minus(par["S_probe_dB"]),
                  th_par_nu1m="%.0f" % par["S_nu_1m_Hz_per_rtHz"], th_par_Lphi=minus(par["S_phi_dB"] - 10 * np.log10(2)))
    final = os.path.join(os.path.dirname(path), "clouds.json")   # the final clouds of chapters 11 to 13 read by the same pulse
    if os.path.exists(final):
        with open(final, encoding="utf-8") as f:
            q = json.load(f)["rows"]
        low = {r["line"]: r for r in q if r["name"] == "no pump, near zero field"}
        read = lambda r: "%.1f" % (r["nbar_R"] / r["nbar"])
        pumped = sorted({read(r) for r in q if r["name"] in ("pump laser, clock field", "second tone, clock field")})
        now = next(r for r in q if r["line"] == "D2" and r["name"] == "second tone, clock field")               # the design for the present laser system
        values.update(th_clouds_now=read(now), th_atoms_now=nval(now["atoms_per_point"]))
        values.update(th_clouds_d1=read(low["D1"]), th_clouds_d2=read(low["D2"]), th_clouds_d2_share="%.0f" % (100 * low["D2"]["share"]),
                      th_clouds_pump=" to ".join(dict.fromkeys((pumped[0], pumped[-1]))) if pumped else "",
                      th_moving="%.1f" % (100 * max(abs(r["moving_over_held"] - 1) for r in q)),
                      th_delayed="%.0f" % (100 * max(abs(r["delayed_over_now"] - 1) for r in q)),
                      th_delayed_now="less than 1" if abs(now["delayed_over_now"] - 1) < 0.01 else "%.0f" % (100 * abs(now["delayed_over_now"] - 1)))
    return values
OPTICS_ORDER = ("present", "present_pump", "split", "split_pump")
OPTICS_GROUND = ("1,-1", "1,+0", "1,+1", "2,-2", "2,-1", "2,+0", "2,+1", "2,+2")


def table_ket(g):
    """a ground sublevel "1,-1" of the results as |1,−1⟩, escaped for a table"""
    F, m = g.split(",")
    return "\\|%s,%s⟩" % (F, "0" if int(m) == 0 else ("%+d" % int(m)).replace("-", "−"))


def plain(x):
    """a positive number to two significant figures, written plainly: 8200, 36, 5.1, 0.61, 0.0028"""
    y = float("%.2g" % x)
    return "%.0f" % y if y >= 10 else "%.*f" % (1 - int(np.floor(np.log10(y))), y)


def two_figures(x):
    """plain(x) of a rate or <n>, whose values below 0.005 the pages do not resolve"""
    return "< 0.01" if x < 0.005 else plain(x)


def optics_content(path):
    """the values and the settings of docs/OPTICS.md, from images/optics.json of tools/optics.py: the four configurations of the light for one
    atom on the fiber axis, the heat of each ground sublevel in the stationary state, the rates of the dark-state pump, the optima with their
    tolerances, the axial field and an extinction of 10 dB. The sentences of the page that compare two results are checked here, and a result
    that breaks one stops the page"""
    with open(path, encoding="utf-8") as f:
        op = json.load(f)
    C = op["configs"]
    pr, pp, sp, spp = (C[k] for k in OPTICS_ORDER)
    names = {"present": "one EOM", "present_pump": "one EOM with the pump", "split": "split beams", "split_pump": "split beams with the pump"}
    pc = lambda x: "%.0f" % (100 * x) if 100 * x >= 9.5 else "%.1f" % (100 * x) if 100 * x >= 0.95 else "%.2f" % (100 * x)
    def ss(r, g):                                                   # (population, <n> of its atoms) of a ground sublevel, stationary
        q = r["ss_by_sublevel"].get(g)
        return (q["pop"], q["n"]) if q and q["n"] is not None else (0.0, 0.0)
    def share(r, g):
        p, n = ss(r, g)
        return p * n / r["n_ss"]
    for k, r in C.items():
        total = sum(ss(r, g)[0] * ss(r, g)[1] for g in OPTICS_GROUND)
        if abs(total / r["n_ss"] - 1) > 1e-3 or abs(sum(ss(r, g)[0] for g in OPTICS_GROUND) - 1) > 1e-4:   # the excited sublevels
            raise ValueError("%s: the ground sublevels do not add up to the stationary <n> within the share of the excited ones" % k)
    # the heat of each ground sublevel, one EOM without and with the pump
    p1, n1 = ss(pr, "1,-1")
    q1, m1 = ss(pp, "1,-1")
    if not (share(pr, "1,-1") < 0.5 < share(pp, "1,-1") and m1 < n1 and q1 > p1):
        raise ValueError("the page states that the atoms outside |1,-1> carry most of <n> without the pump, and that the pump moves the atoms "
                         "into |1,-1> and cools them there further")
    hot = max((g for g in OPTICS_GROUND if g != "1,-1"), key=lambda g: share(pr, g))
    prose_ket = lambda g: table_ket(g).replace("\\", "")
    values = dict(op_n7=nval(op["chapter7"]["n_10ms"]), op_pop1m1="%.0f" % (100 * p1), op_hot=prose_ket(hot),
                  op_hot_pop=pc(ss(pr, hot)[0]), op_hot_share=pc(share(pr, hot)),
                  op_n1m1=nval(n1), op_eit=nval(pr["eit_limit"]),
                  op_above=factor(n1 / pr["eit_limit"]), op_minor_pop=pc(1 - p1), op_minor_share=pc(1 - share(pr, "1,-1")),
                  op_pp_pop1m1="%.1f" % (100 * q1), op_pp_n1m1=nval(m1), op_pp_delta="%.1f" % pp["settings"]["Delta_MHz"],
                  op_pp_eit=nval(pp["eit_limit"]), op_pp_minor_share=pc(1 - share(pp, "1,-1")))
    # the selection rule: the pump on |1,-1> through F' = 2 alone, against the rates of the other tones
    leak = pp["pump_on_1m1_per_s"]
    if any(F != "2" and v > 1e-9 * leak["2"] for F, v in leak.items()):
        raise ValueError("the page states that the pump reaches |1,-1> through F' = 2 alone")
    rates = pp["rates"]
    pump, control = rates["1,-1"]["dark-state pump"], rates["1,-1"]["control"]
    if not (pump < 0.1 * control and rates["1,+0"]["dark-state pump"] > 100 * control):
        raise ValueError("the page states that the pump scatters |1,-1> less than a tenth as fast as the control, and empties |1,0> far faster")
    values.update(op_pump_1m1=two_figures(pump), op_pump_10=two_figures(rates["1,+0"]["dark-state pump"]),
                  op_ctrl_1m1=two_figures(control),
                  op_pump_share=pc(pump / sum(rates["1,-1"].values())), op_hfs_e="%.2f" % op["excited_hfs_MHz"],
                  op_pump_rabi="%.3f" % pp["pump_rabi_MHz"])
    # the optima and their settings
    for k, c in op["control_of"].items():
        if not (C[k]["n_10ms"] < C[c]["n_10ms"] < C[k]["zero_pump"]):
            raise ValueError("the page states that the pump lowers <n> below its control, and that its optimum without the pump lies above it")
    if not sp["n_10ms"] < pr["n_10ms"]:
        raise ValueError("the page states that the split beams lower <n> against one EOM")
    values.update(op_gain_present=factor(pr["n_10ms"] / pp["n_10ms"]), op_gain_split=factor(sp["n_10ms"] / spp["n_10ms"]),
                  op_zero_present=nval(pp["zero_pump"]),
                  op_split_gain=percent_text(100 * (1 - sp["n_10ms"] / pr["n_10ms"])),
                  op_split_n10=nval(sp["n_10ms"]))
    o = pp["optics"]
    if not (o["second_tone_MHz"] > 0 and abs(o["pump_MHz"] - pp["pump_line_MHz"]) < 1e-3 and pp["settings"]["aom_MHz"] < 0):
        raise ValueError("the page states that the pump is the line (0,+1) of the second drive, and that its return lies below it")
    f2_bare = op["ground_hfs_MHz"] - op["excited_hfs_MHz"] - pp["settings"]["Delta_MHz"]     # Eq. (1) of the page
    if not abs(1e3 * (o["second_tone_MHz"] - f2_bare) - pp["f2_field_kHz"] - pp["f2_trap_kHz"]) < 0.1 or not abs(pp["f2_trap_kHz"]) < 10:
        raise ValueError("the page states that the field and the lattice alone move f2 from Eq. (1), and the lattice by a few kHz")
    values.update(
                  op_beta2="%.4f" % o["second_beta"], op_depletion=pc(1 - o["carrier_depletion"]), op_lines="%d" % o["lines"],
                  op_floor=sci(op["floor"], 0),
                  op_f2_fine="%.2f" % o["second_tone_MHz"],
                  op_f2_zeeman=signed(pp["f2_field_kHz"], 0), op_f2_trap=signed(pp["f2_trap_kHz"], 1),
                  op_b0="%.3f" % op["b0"], op_shift="%.0f" % op["shift_MHz"],
                  op_hfs_g="%.2f" % op["ground_hfs_MHz"], op_search_workers="%d" % op["search_workers"],
                  op_search_lo="%.0f" % (min(C[k]["search"]["seconds"] for k in OPTICS_ORDER) / 3600),
                  op_search_hi="%.0f" % (max(C[k]["search"]["seconds"] for k in OPTICS_ORDER) / 3600),
                  op_raman_max="%g" % (100 * op["raman_max"]),
                  op_secular="%g" % op["secular_min_MHz"])
    rows = [("Detuning Δ/2π of the control (MHz)", lambda r: "%.1f" % r["settings"]["Delta_MHz"]),
            ("Rabi frequency Ω_c/2π of the control (MHz)", lambda r: "%.2f" % r["settings"]["Omega_c_MHz"]),
            ("Rabi frequency Ω_p/2π of the probe (MHz)", lambda r: "%.3f" % r["settings"]["Omega_p_MHz"]),
            ("F = 2 repumper: frequency f_A from the control (MHz)", lambda r: ("%.3f" % r["settings"]["aom_MHz"]).replace("-", "−")),
            ("F = 2 repumper: power R against the control", lambda r: "%.3f" % r["settings"]["R"]),
            ("Axial field B (mG)", lambda r: "%.0f" % (1e3 * r["settings"]["B_G"])),
            ("Frequency of the EOM (MHz)", lambda r: "%.3f" % r["optics"].get("eom_MHz", r["optics"].get("backward_eom_MHz", 0.0))),
            ("Two-photon detuning δ_eff/2π between the light-shifted clock states (kHz)",
             lambda r: ("%+.1f" % r["settings"]["delta_eff_kHz"]).replace("-", "−")),
            ("Modulation index of the EOM", lambda r: "%.3f" % r["optics"].get("beta", r["optics"].get("backward_beta", 0.0))),
            ("Second drive of the EOM f₂ (MHz) and its index β₂", lambda r: "%.3f and %.4f" % (r["optics"]["second_tone_MHz"],
                                                                                               r["optics"]["second_beta"])
             if r["optics"].get("second_beta") else "—"),
            ("Rabi frequency of the pump on \\|1,0⟩ → \\|1′,−1⟩ (MHz)", lambda r: "%.3f" % r["pump_rabi_MHz"] if "pump_rabi_MHz" in r
             else "—")]
    st = ["| Setting | %s |" % " | ".join(names[k][:1].upper() + names[k][1:] for k in OPTICS_ORDER), "|---|---|---|---|---|"]
    st += ["| %s | %s |" % (label, " | ".join(f(C[k]) for k in OPTICS_ORDER)) for label, f in rows]
    # the tolerances: the largest change of <n> after 10 ms
    worst_rf = {k: max(abs(C[k]["rf"][E] / C[k]["n_10ms"] - 1) for E in C[k]["rf"]) for k in OPTICS_ORDER}
    pump_power = max(abs(C[k]["pump_power"][E] / C[k]["n_10ms"] - 1) for k in op["control_of"] for E in C[k]["pump_power"])
    pump_freq = max(abs(C[k]["pump_freq"][E] / C[k]["n_10ms"] - 1) for k in op["control_of"] for E in C[k]["pump_freq"])
    orders = max(abs(C[k]["orders"] / C[k]["n_10ms"] - 1) for k in OPTICS_ORDER)
    values.update(op_tol_pump_power=percent(100 * pump_power), op_tol_pump_freq=percent(100 * pump_freq), op_tol_orders=percent(100 * orders),
                  op_rf_spp=percent(100 * worst_rf["split_pump"]), op_rf_pp=percent(100 * worst_rf["present_pump"]))
    # the axial field: settings held, and recalibrated at each field (the last field is the clock field, tools/optics.py collect)
    held = lambda k: [(B, n / C[k]["frozen_opt"]) for B, n in C[k]["frozen"]]
    bare_high = [q for k in op["control_of"].values() for B, q in held(k) if B > 0.1 + 1e-9]
    pump_max = max(q for k in op["control_of"] for _, q in held(k))
    recal_low = max(abs(dict(C[k]["recal"])[B] / n - 1) for k in OPTICS_ORDER for B, n in C[k]["frozen"] if B <= 0.5 + 1e-9)
    clock_recal = {k: C[k]["recal"][-1][1] for k in op["control_of"]}
    n7 = op["chapter7"]["n_10ms"]
    if not (min(bare_high) > 3 * pump_max and max(clock_recal.values()) < n7
            and all(C[k]["recal"][-1][1] < C[k]["frozen"][-1][1] for k in OPTICS_ORDER)
            and all(C[k]["frozen"][i][1] < C[c]["frozen"][i][1] for k, c in op["control_of"].items() for i in range(len(C[k]["frozen"])))):
        raise ValueError("the page states that the pump keeps <n> within a few times its optimum at every field and below <n> without it, "
                         "and that the tones placed anew lower <n> at the clock field below the optimum of chapter 7")
    field_text = ("with the tones held, ⟨n⟩ after 10 ms rises above 0.1 G to %s to %s times its value at the optimum. "
                  "Near the field of the optima the second Λ system cools the atoms that decay into |1,0⟩ "
                  "([chapter 6](../chapters/06_second_dark_state/README.md)). Its two-photon resonance moves with the field, so that this cooling holds "
                  "only near the field of the optima. The pump returns the atoms of |1,0⟩ and |1,+1⟩ to |1,−1⟩ at every field, since it follows "
                  "its transition. With the pump following its transition and the other tones held, ⟨n⟩ stays within %s times its value at the optimum from %.0f mG to the "
                  "clock field. Placing the tones anew changes ⟨n⟩ by at most %s percent up to 0.5 G. At the clock field it lowers ⟨n⟩ with "
                  "the pump to %s with one EOM and %s with split beams. Both lie below the value of %s at the optimum of "
                  "chapter 7." % (factor(min(bare_high)), factor(max(bare_high)), factor(pump_max), 1e3 * C["present"]["frozen"][0][0],
                                  "%.1f" % (100 * recal_low), nval(clock_recal["present_pump"]), nval(clock_recal["split_pump"]), nval(n7)))
    # beyond the clock field, the tones placed anew (recal_high): the minimum without the pump where the Zeeman energy mu_B B / h of the
    # excited level matches the detuning Delta, as at the optimum of chapter 7 at high field, and the rise beyond it
    MU_B_MHZ_PER_G = 1.39962449                                         # Bohr magneton over h
    if all(C[k].get("recal_high") for k in OPTICS_ORDER):
        high = {k: [(B, n) for B, n in C[k]["recal_high"] if n is not None] for k in OPTICS_ORDER}
        lows = {k: min(high[k], key=lambda q: q[1]) for k in op["control_of"].values()}
        match = {k: C[k]["settings"]["Delta_MHz"] / MU_B_MHZ_PER_G for k in lows}
        flat = {k: max(n / C[k]["n_10ms"] for B, n in high[k] if B <= 40.0 + 1e-9) for k in op["control_of"]}
        if not all(abs(lows[k][0] - match[k]) < 0.25 * match[k] for k in lows):
            raise ValueError("the page places the minimum at high field where mu_B B / h matches the detuning, and it lies elsewhere")
        field_text += (" Without the pump the tones placed anew show a second minimum where μ_B B/h reaches the detuning, near %.0f G with "
                       "one EOM and %.0f G with split beams. The optimum of chapter 7 at high field arises there too. On the "
                       "fields of the scan ⟨n⟩ is there %s and %s times the optimum near zero field. With the pump it stays within %s and "
                       "%s times its optimum up to 40 G. Above 50 G ⟨n⟩ rises steeply."
                       % (match["present"], match["split"], factor(lows["present"][1] / C["present"]["n_10ms"]),
                          factor(lows["split"][1] / C["split"]["n_10ms"]), factor(flat["present_pump"]), factor(flat["split_pump"])))
        values.update()
    values.update(op_clock="%.2f" % op["clock_field_G"], op_field_text=field_text)
    # an extinction of 10 dB, as an incoherent estimate
    ext = {k: C[k]["extinction"] for k in OPTICS_ORDER}
    pump_impurity = ext["present_pump"]["rates_per_s"]["1,-1"]["dark-state pump impurity"]
    if not (pump_impurity == max(ext["present_pump"]["rates_per_s"]["1,-1"].values())
            and min(ext[k]["n_10ms"] / C[k]["n_10ms"] for k in op["control_of"]) > max(ext[k]["n_10ms"] / C[k]["n_10ms"]
                                                                                     for k in op["control_of"].values())):
        raise ValueError("the page states that the impure pump excites |1,-1> most, and that the pump makes the optics less tolerant")
    if not max(e["pairs_above"] for e in ext.values()) > 0:
        raise ValueError("the page states that the impurities form pairs of tones above the limit of the Raman coupling")
    values.update(op_ext_db="%.0f" % op["extinction_dB"], op_ext_pump_rate=two_figures(pump_impurity),
                  **{"op_ext_" + k: factor(ext[k]["n_10ms"] / C[k]["n_10ms"]) for k in ("present", "present_pump")})    # the page quotes one EOM
    # the restarts from each optimum
    moved = [k for k in OPTICS_ORDER if not C[k]["restart"]["ends_where_it_began"]]
    for k in moved:
        r = C[k]["restart"]
        if r["moved_coordinates"] != [4] or not (r["n_10ms"] < r["search_n_10ms"]) or abs(r["n_10ms"] / r["search_n_10ms"] - 1) > 1e-3:
            raise ValueError("the page states that a restart that moves changes f_A alone and lowers <n> by less than 0.1 percent")
    if moved != ["present_pump"]:
        raise ValueError("the page states that the restart of one EOM with the pump alone moves")
    r = pp["restart"]
    values.update(op_restart_same="%d" % (len(OPTICS_ORDER) - len(moved)),
                  op_restart_gain="%.2f" % (100 * (1 - r["n_10ms"] / r["search_n_10ms"])))
    return values, {"optics_settings": "\n".join(st)}

def root_content(root):
    """the generated parts of headline_content split over ROOT_PAGES: each page gets the blocks and values it marks. Every block and value
    must be on one of them at least, which root_missing checks"""
    blocks, values = headline_content(root)
    out = {}
    for page in ROOT_PAGES:
        with open(os.path.join(root, page), encoding="utf-8") as f:
            text = f.read()
        marked = {m.group(2) for m in BLOCK.finditer(text)} | {m.group(2) for m in VALUE.finditer(text)}
        out[page] = ({k: v for k, v in blocks.items() if k in marked}, {k: v for k, v in values.items() if k in marked})
    return out


OFFERED = ("eq_", "oc_", "lat_", "wave_", "orbit_", "free_", "fair_", "vapor_", "eit_", "pulses_", "run_", "first_", "launch_", "hot_", "cc_", "light_", "back_", "returned_")           # the values of chapters 14, 19, 24, 28, 32 and 45 for every scheme and case, of which the pages quote a few


def root_missing(root):
    """the generated blocks and values of headline_content that no page of ROOT_PAGES marks, but for the families OFFERED, which hold every configuration"""
    blocks, values = headline_content(root)
    values = {k: v for k, v in values.items() if not k.startswith(OFFERED)}
    marked = set()
    for page in ROOT_PAGES:
        with open(os.path.join(root, page), encoding="utf-8") as f:
            text = f.read()
        marked |= {m.group(2) for m in BLOCK.finditer(text)} | {m.group(2) for m in VALUE.finditer(text)}
    return sorted((set(blocks) | set(values)) - marked)


def worth_content(path):
    """the values of the section "Worth of each model" of chapters/README.md, from the results of tools/worth.py"""
    with open(path, encoding="utf-8") as f:
        rows = json.load(f)["rows"]
    q = {r["chapter"][:2]: r for r in rows}
    axis, last = q["07"], q["10"]
    ratio = axis["n_10ms"] / last["n_10ms"]
    v = dict(worth_axis="%.1f" % ratio, worth_axis_err="%.1f" % max(0.05, ratio * np.hypot(axis["sem"] / axis["n_10ms"], last["sem"] / last["n_10ms"])),
             worth_axis_factor="%.0f" % (axis["n_10ms"] / axis["own_n_10ms"]), worth_frozen="%.1f" % (q["08"]["own_n_10ms"] / q["08"]["n_10ms"]),
             worth_axis_n="(%.1f ± %.1f) × 10⁻²" % (100 * axis["n_10ms"], 100 * axis["sem"]), worth_frozen_n="(%.2f ± %.2f) × 10⁻²" % (100 * q["08"]["n_10ms"], 100 * q["08"]["sem"]),
             worth_early="%.0f to %.0f" % (min(q[c]["n_10ms"] / last["n_10ms"] for c in ("04", "05")), max(q[c]["n_10ms"] / last["n_10ms"] for c in ("04", "05"))))
    return v


def rise(value, reference):
    """how much value exceeds reference, for a sentence: a percentage below a factor of two, and the factor above"""
    q = value / reference
    return ("%.0f percent" % (100 * (q - 1))).replace("-", "−") if q < 1.95 else "a factor of %s" % two_figures(q)


def best_powers(rows):
    """{extinction ratio: the row with the lowest <n> over the window of core.ensemble} of a map of chapter 14 over the power of the pump"""
    out = {}
    for r in rows:
        if r["extinction_dB"] not in out or r["n_window"] < out[r["extinction_dB"]]["n_window"]:
            out[r["extinction_dB"]] = r
    return out


def polarization_values(root):
    """<n> of the clouds of chapters 11 to 13 between 7 and 10 ms against the extinction ratio of the light (chapter 14), those with a pump at the best power of the pump:
    pol_n_CLOUD_DB, its rise above pure light pol_rise_CLOUD_DB, the power of the pump pol_power_CLOUD_DB and <n> at its full power pol_full_CLOUD_DB"""
    from . import optimize as O
    results = os.path.join(places.folder(root, "14_polarization"), "results")
    plain, pump = (O.load(results, name + ".json")["lines"] for name in ("plain", "pump"))
    v = {}
    for name, rows in {**{n: {r["extinction_dB"]: r for r in q} for n, q in plain.items()}, **{n: best_powers(q) for n, q in pump.items()}}.items():
        for db, r in rows.items():
            key = "%s_%s" % (name.lower().replace(" ", "_"), "pure" if db is None else "%g" % db)
            v["pol_n_" + key] = two_figures(r["n_window"])
            if db is None:
                continue
            v["pol_rise_" + key] = rise(r["n_window"], rows[None]["n_window"])
            if name in pump:
                v["pol_power_" + key] = two_figures(10 ** (-2 * r["power_step"]))
                v["pol_full_" + key] = two_figures(next(q for q in pump[name] if q["extinction_dB"] == db and q["power_step"] == 0)["n_window"])
    return v


def cloud_cases_content(root):
    """the values of docs/LIMITATIONS.md from tools/cloud_cases.py: cc_CASE_now for the design to build now and cc_CASE_str for the stretched pair, factors of <n> with their errors for the large changes and percent for the small
    ones, over the <n> of chapter 14 (core.overview.case_rows)"""
    import config
    from . import overview
    rows, v = overview.case_rows(root), dict(guided_radius="%.1f ± %.1f" % config.GUIDED_RADIUS_MEASURED_UM)
    with open(os.path.join(root, "images", "cloud_cases.json"), encoding="utf-8") as f:
        stored = {r["name"]: r["lines"] for r in json.load(f)["rows"]}
    digits = lambda error: 2 if error < 0.095 else 1
    many = lambda q: "%.*f ± %.*f" % (digits(q[1]), q[0], digits(q[1]), q[1])
    for name, tag in (("D2 clock, EOM", "now"), ("D2 stretched, EOM", "str")):
        if sum(name in q for q in rows.values()) < 20:             # the clouds are not computed yet
            continue
        change = lambda word: 100 * (rows[word][name][0] - 1)
        most = lambda *words: up(max(abs(change(w)) for w in words), 0)
        v.update({"cc_%s_%s" % (k, tag): many(rows[w][name]) for k, w in (("R25", "returned light R = 0.25"), ("R10", "returned light R = 0.1"), ("dB20", "extinction ratio 20 dB"), ("dB10", "extinction ratio 10 dB"), ("lp", "1 percent in LP02"),
                  ("sw01", "0.1 percent of the control reflected"), ("sw1", "1 percent of the control reflected"), ("partners", "1.4 partners in a site"), ("cold", "start at 100/15 µK"),
                  ("hot", "start at 400/60 µK"), ("narrow", "mode radius 17 µm"), ("deep", "lattice power × 1.25"))})
        v.update({"cc_radius_" + tag: most("mode radius 17 µm", "mode radius 21 µm"), "cc_power_" + tag: most("lattice power × 0.8", "lattice power × 1.25"),
                  "cc_state_" + tag: most("start spread evenly over the eight sublevels", "start spread evenly over F = 2"), "cc_field_" + tag: most("field off by 10 mG")})
        own = rows["excited sublevels in their own potential"][name]
        v["cc_own_" + tag] = "%s ± %.0f" % (signed(change("excited sublevels in their own potential"), 0) if abs(own[0] - 1) >= 0.005 else "0", 100 * own[1])
        v.update({"cc_lost%s_%s" % (k, tag): "%.1f" % rows[w][name][2] for k, w in (("", "as designed"), ("_cold", "start at 100/15 µK"), ("_hot", "start at 400/60 µK"))})
        v.update({"cc_ground%s_%s" % (k, tag): "%.1f" % (100 * stored[w][name]["P0"]) for k, w in (("", "as designed"), ("_hot", "start at 400/60 µK"))})          # percent of the trapped atoms in the axial ground level
    return v


def start_content(root):
    """the values of the section "A start at 400/60 µK" of docs/LIMITATIONS.md, from chapter 18: the design of chapter 13 from 200/30 and from 400/60 uK, each with its own settings"""
    from . import cloud
    with open(os.path.join(places.folder(root, "18_initial_temperature"), "results", "starts.json"), encoding="utf-8") as f:
        q = {r["start"]: r["best"] for r in json.load(f)["clouds"]["D2 tone"]}
    share = lambda s: "%.0f" % (100 * cloud.left_out(s)["kept"] * (1 - q[s]["lost_10ms"]) * q[s]["P0"])
    return dict(hot_now0=two_figures(q["default"]["n_window"]), hot_now=two_figures(q["hotter"]["n_window"]), hot_ground0=share("default"), hot_ground=share("hotter"))


def examples_content(root):
    """the values of docs/TESTING.md: the runs of simulate.py and minimal.py that tools/examples.py stores, and the published flat lattice of chapter 37"""
    from . import overview
    with open(os.path.join(root, "images", "examples.json"), encoding="utf-8") as f:
        q = json.load(f)
    runs, flat = q["commands"], next(r for r in overview.published_experiments(root) if "flat lattice" in r[0])
    with open(os.path.join(places.folder(root, "16_light_powers"), "results", "returned.json"), encoding="utf-8") as f:
        same = next(r for r in json.load(f)["rows"] if (r["name"], r["R"], r["held"]) == ("D2 clock, EOM", 0.25, False))
    both = lambda n, sem: "%.3f ± %.3f" % (n, max(sem, 0.001))
    return dict(ex_minimal=sci(q["minimal"]["at_the_optimum"], 1), ex_flat="%.0f to %.0f" % flat[1:3], ex_quarter=both(same["n_window"], same["sem_window"]),
                **{k: both(runs[o]["n"], runs[o]["error"]) for k, o in (("ex_held", "--returned 0.25"), ("ex_again", "--returned 0.25 --optimize")) if o in runs})


def experiment_content(root):
    """the values of docs/TESTING.md from the simulated runs of experiment.py (chapter 45, stage experiment), with the factor that corrects a reading (stage factor)"""
    from . import optimize as O
    q, fit = (O.load(os.path.join(places.folder(root, "45_lattice_light"), "results"), f) for f in ("experiment.json", "factor.json"))
    out = dict(run_atoms="%d" % q["rows"][0]["atoms"], run_three="%.1f" % (q["moved"][3] / q["moved"][1]))
    for r in q["rows"]:
        key = "%.0f%s" % (r["extinction_dB"], "" if r["partners"] else "_alone")
        f = fit["line"][0] + fit["line"][1] * 10 ** (-0.1 * r["extinction_dB"])
        if not r["partners"]:                                          # how far the corrected reading of a cloud with one atom in a site lies above its <n>, with the errors of the reading and of the factor
            out["run_off_%.0f" % r["extinction_dB"]] = "%.0f ± %.0f" % (100 * (f * r["over"] - 1), 100 * f * np.hypot(r["over_sem"], r["over"] * fit["spread"] / f / np.sqrt(len(fit["rows"]))))
        out.update({"run_n_" + key: "%.3f ± %.3f" % (r["n"], r["sem"]), "run_read_" + key: "%.3f ± %.3f" % (r["reading"], r["reading_sem"]), "run_true_" + key: "%.3f ± %.3f" % (f * r["reading"], f * r["reading_sem"]), "run_factor_" + key: "%.2f" % f})
    w = fit["waited"]
    return dict(out, run_slope="%.0f" % w["slope_per_s"][0], run_slope_hit="%.0f" % w["slope_per_s"][1], run_hit="%.0f" % abs(100 * (w["ratio"] - 1)), run_partners="%g" % w["partners"], run_line="%.2f + %.1f" % tuple(fit["line"]), run_spread="%.0f" % (100 * fit["spread"]), run_clouds="%d" % len(fit["rows"]))


def estimates_content(path):
    """the values of the effects that the study leaves out because they are small, for docs/LIMITATIONS.md, from images/estimates.json of tools/estimates.py"""
    from .constants import MU_B_MHZ_PER_G
    with open(path, encoding="utf-8") as f:
        q = json.load(f)
    power = lambda v: "10%s" % str(int(np.ceil(np.log10(v)))).translate(str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹"))
    return dict(tunneling=power(q["tunneling_cut_Hz"]), lattice_photons="%.2f" % q["lattice_photons"],
                tensor_Hz="%.0f" % q["tensor_Hz"], light_force=nval(q["light_force"]), vector_mG="%.1f" % q["vector_mG"],
                vector_kHz="%.1f" % (q["vector_mG"] * MU_B_MHZ_PER_G))          # the vector light shift of 1 percent of circular lattice light, as a field and on the second Lambda system


def designs_content(root):
    """the values of the three designs that open the README (core.figures.designs): the design for the present laser system on the D2 line, the model system on the D1 line and
    the long-term design that cools on the D1 line and pumps on the D2 line"""
    from . import figures, optimize as O
    q = {k: r for k, (_, r) in figures.designs(root).items()}
    held = {r["error_G"]: r for r in O.load(os.path.join(places.folder(root, "13_second_drive"), "results"), "field.json")["lines"]["D2"]}
    worst = max(abs(r["difference"]) for r in held.values()) / held[0.0]["n_window"]
    pm_ = lambda r: "(%.1f ± %.1f) × 10⁻²" % (100 * r["n_10ms"], 100 * r["sem"])
    return dict(design_now=pm_(q["now"]), design_later=pm_(q["later"]), design_field="%.0f" % (100 * worst))


def light_content(root):
    """the light of the design to build now as its laser and its modulators make it (core.optima.modulators and parameters): the drives and the indices of the EOM, the AOM, the laser and the field"""
    from . import clouds, optima
    name = clouds.OPTIMIZED[0]
    y = clouds.optimized(name)
    q, k = optima.modulators(name, y), optima.parameters(name, y)
    return dict(light_f1="%.2f" % (1e-3 * q["eom_MHz"]), light_f2="%.2f" % (1e-3 * q["second_tone_MHz"]), light_beta="%.2f" % q["beta"], light_beta2="%.3f" % q["second_beta"], light_shift=("%.0f" % q["aom_MHz"]).replace("-", "−"),
                light_aom="%.0f" % k["aom_MHz"], light_sum="%.2f" % (1e-3 * (q["eom_MHz"] + q["aom_MHz"])), light_laser="%.0f" % -k["carrier_MHz"], light_field="%.1f" % k["field_G"])


def headline_content(root):
    """the generated parts of the README of the repository and of the pages of docs/: the blocks and the values, from the stored results of the chapters and the tools"""
    from . import optimize as O, overview
    worth = os.path.join(root, "images", "worth.json")
    worth_values = worth_content(worth) if os.path.exists(worth) else {}
    blocks = {"chapters": chapters_block(root)}
    cases = os.path.join(root, "images", "cloud_cases.json")
    if os.path.exists(cases):
        worth_values.update(cloud_cases_content(root))
    if "18_initial_temperature" in places.numbered(root):
        worth_values.update(start_content(root))
    small = os.path.join(root, "images", "estimates.json")
    if os.path.exists(small):
        worth_values.update(estimates_content(small))
    if os.path.exists(os.path.join(root, "images", "examples.json")):
        worth_values.update(examples_content(root))
    if os.path.exists(os.path.join(places.folder(root, "45_lattice_light"), "results", "experiment.json")):
        worth_values.update(experiment_content(root))
    final = os.path.join(places.folder(root, "13_second_drive"), "results", "final.json")
    if os.path.exists(final) and len(json.load(open(final, encoding="utf-8"))["lines"]) == 2:
        worth_values.update({k: v for k, v in designs_content(root).items() if k != "design_later"})          # which docs/DESIGN.md quotes alone
    light = os.path.join(places.folder(root, "14_polarization"), "results")          # the clouds with elliptical light (chapter 14)
    if os.path.exists(os.path.join(light, "final.json")):
        worth_values["pol_rise_d1_20"] = polarization_values(root)["pol_rise_d1_20"]
    values = {"done_count": number_word(len(done_chapters())), "theme_count": number_word(len(THEMES)), **worth_values}
    # the model values that START_HERE.md and the pages quote in their text: the axial trap frequency of config.py, the clock field at the
    # depth of the lattice and the natural linewidth of 5P1/2, so that a change of config.py fails their check (START_HERE.md, Try one change)
    from . import trap as trap_mod, parameters as par_mod, constants as const_mod
    values.update(start_wz="%.0f" % trap_mod.axial_frequency_kHz(),
                  clock_field3="%.3f" % par_mod.CLOCK_FIELD_G, gamma_d1="%.2f" % const_mod.D1["gamma_MHz"])
    from . import figures
    latest = figures.latest_chapter(root, on_axis=True)
    setup = _setup_content(root)
    values.update(setup)
    c = O.load(os.path.join(places.folder(root, latest), "results"), "optimum.json")
    # the cloud of chapters 8 to 10, one population in three descriptions (core.cloud): the fraction of the thermal distribution in the core
    # that it keeps and the fraction above the depth of the trap, and the cloud with the radial motion (chapter 9) beside the trajectories
    r = os.path.join(places.folder(root, "09_radial_motion"), "results")
    if os.path.exists(os.path.join(r, "optimum.json")):
        q, left = O.load(r, "optimum.json"), _with_kept(O.load(r, "orbits.json")["starts"]["default"]["left_out"])
        values.update(c9_n10=nval(q["n_10ms"]),
                      c9_kept="%.1f" % (100 * left["kept"]), c9_unbound="%.1f" % (100 * left["unbound"]))
        if os.path.exists(os.path.join(r, "cut.json")):
            values.update({"c9_" + key: value for key, value in cut_values(O.load(r, "cut.json")).items()
                           if key in ("cut_kept", "cut_effect")})              # those that the README quotes
    r = os.path.join(places.folder(root, "10_trajectories"), "results")
    if os.path.exists(os.path.join(r, "optimum.json")):
        q = O.load(r, "optimum.json")
        # the atoms the population keeps (c9_kept) and the fraction of them still trapped after 10 ms, apart, since the first is fixed by the
        # definition of the population and the second is a result of the trajectories
        values.update(c10_n10=nval(q["n_10ms"]), c10_sem="%.0f" % (100 * q["n_10ms_sem"] / q["n_10ms"]),
                      c10_clock="%.0f" % (100 * clock_pair(q)),
                      c10_lost="%.1f" % (100 * q["lost_10ms"]),
                      c10_wall="%.2f" % (100 * q["lost_by_10ms"]["wall"]),
                      c10_wall_with="%.2f" % (100 * O.load(r, "previous.json")["with_recoil"]["lost_by_10ms"]["wall"]),
                      c10_wall_free="%.3f" % (100 * O.load(r, "previous.json")["without_recoil"]["lost_by_10ms"]["wall"]),
                      c10_change_max=numerical_errors(O.load(r, "validation.json"))["change_max"])
        # the quasi-static description of chapter 9 at its optimum, against the trajectories at the same settings: the value beside it when
        # the search of the trajectories kept the settings of chapter 9, and otherwise the trajectories with the radial recoil at them
        full, q9 = O.load(r, "previous.json")["with_recoil"], O.load(os.path.join(places.folder(root, "09_radial_motion"), "results"), "optimum.json")
        moved = any(it["moved"] for it in q["search"]["iterations"])
        excess = 100 * (q9["n_10ms"] / (full["n_10ms"] if moved else q["n_10ms"]) - 1)
        values.update(c10_qs="%.0f percent %s" % (abs(excess), "above" if excess > 0 else "below"))
    r7 = os.path.join(places.folder(root, "07_f1_interference"), "results")
    o7 = O.load(r7, "optimum.json")
    r11 = os.path.join(places.folder(root, "11_d2_line"), "results")
    if os.path.exists(os.path.join(r11, "cloud.json")):           # and in the moving cloud
        c11 = {k: q["cloud"] for k, q in O.load(r11, "cloud.json")["points"].items()}
        best2 = min((k for k in c11 if k.startswith("D2")), key=lambda k: c11[k]["n_10ms"])
        if not best2.endswith("low"):
            raise ValueError("the first page states the best cloud of chapter 11 on the D2 line near zero field")
        values.update(d2_cloud="(%.1f ± %.1f) × 10⁻²" % (100 * c11[best2]["n_10ms"], 100 * c11[best2]["sem"]), d2_zero="%.0f" % (100 * c11["D2 low"]["ground"]["1,+0"]["pop"]),
                      **{k: v for k, v in cloud_field_values(root).items() if k in ("cloud_high_factor", "cloud_held")})
    for chapter, name, key in (("12_pump_laser", "pump, near zero field", "pump_laser_zero_d1_change"), ("12_pump_laser", "pump, clock field", "pump_laser_clock_d1"),
                               ("13_second_drive", "second tone on the EOM", "pump_tone_clock_d1")):   # the clouds of the D1 line with a pump on |1,0>
        results = os.path.join(places.folder(root, chapter), "results")
        if os.path.exists(os.path.join(results, "final.json")):
            b = next(q for q in O.load(results, "final.json")["lines"]["D1"]["rows"] if q["name"] == name and q.get("start", "|1,-1>") == "|1,-1>")
            a = b["n_10ms"] - b["difference"]
            values[key] = (("%+.0f ± %.0f" % (100 * b["difference"] / a, 100 * b["difference_sem"] / a)).replace("-", "−") if key.endswith("change")
                           else "(%.1f ± %.1f) × 10⁻²" % (100 * b["n_10ms"], 100 * b["sem"]))
    r8 = os.path.join(places.folder(root, "08_cloud"), "results")
    if os.path.exists(os.path.join(r8, "optimum.json")):          # the frozen cloud at the optimum of chapter 7 and at its own
        o8 = O.load(r8, "optimum.json")
        values.update(c8_prev=nval(previous_value(r8, o8)), c8_n10=nval(o8["n_10ms"]))
    values.update(last_chapters_content(root))
    values.update({k: v for k, v in best_content(root).items() if k != "free_lines"})          # which docs/DESIGN.md quotes alone
    values.update({k: v for k, v in density_content(root).items() if k == "dn_partners"})          # the cloud of 10^4 atoms (chapter 23)
    # the fits of the photographs of the guided light that the README and docs/APPARATUS.md show (tools/fiber_figures.py): the best one,
    # with the laser set to 6.5 W, and one with the laser at 10 W in the same fiber, at a slightly lower transmission. These are the output
    # powers of the laser. The power in the fiber was much lower
    for key, name in (("mode", MODE_PHOTO), ("mode10", MODE_PHOTO_10W)):
        path = os.path.join(root, "images", "apparatus", "profiles", name + "_widths.json")
        if not os.path.exists(path):
            continue
        with open(path, encoding="utf-8") as f:
            w = json.load(f)
        lh = w["logistic_hexagon"]
        values.update({key + "_photo": "with the laser at %s W" % w["photograph"].split("W__")[0],
                       key + "_rms_g": "%.1f" % w["rms_residual_percent_of_peak"]["gaussian"],
                       key + "_rms_f": "%.1f" % w["rms_residual_percent_of_peak"]["logistic_hexagon"],
                       key + "_hratio": "%.2f" % w["hV_over_hS"], key + "_r0": "%.1f" % lh["r0_um"], key + "_s": "%.1f" % lh["s_um"],
                       key + "_r90": "%.1f" % lh["inscribed_radius_90_um"], key + "_r10": "%.1f" % lh["inscribed_radius_10_um"]})
    path = os.path.join(places.folder(root, "15_raman_thermometry"), "results", "design.json")        # the Raman thermometry of chapter 15
    if os.path.exists(path):
        values.update({k: v for k, v in thermometry_content(path).items() if k == "th_clouds_now"})
    path = os.path.join(places.folder(root, "17_stretched_pair"), "results")      # the stretched pair on the D2 line beside the design (chapter 17)
    if os.path.exists(os.path.join(path, "final.json")):
        values["st_angle_D2"] = "%.0f" % O.load(path, "final.json")["pairs"]["D2 along"]["x"][7]
    path = os.path.join(places.folder(root, "19_guided_mode"), "results")         # the light of two guided modes (chapter 19)
    if os.path.exists(os.path.join(path, "shares.json")):
        from . import modes
        low, high = (100 * modes.match(n)[0] for n in ("10W__3", "6.5W__20"))
        values.update(md_low="%.1f" % low, md_high="%.1f" % high, md_beat="%.0f" % modes.beat_length_mm(1064.0))
        values.update({k: v for k, v in second_mode_content(root).items() if k != "lp_toned_clock"})          # which docs/DESIGN.md quotes alone
    path = os.path.join(places.folder(root, "20_transport"), "results")           # the atoms carried from the molasses into the core (chapter 20)
    if os.path.exists(os.path.join(path, "cases.json")):
        q = O.load(path, "cases.json")["rows"][0]
        values.update(tr_r="%.0f" % q["T_radial_uK"], tr_z="%.0f" % q["T_axial_uK"], tr_followed="%.0f" % (100 * q["followed"]))
    path = os.path.join(places.folder(root, "21_anti_trapping"), "results")       # the clouds whose excited sublevels move in their own potential (chapter 21)
    if os.path.exists(os.path.join(path, "clouds.json")):
        percent = {n: (100 * q["change"] / q["plain"]["n_window"], 100 * q["change_sem"] / q["plain"]["n_window"]) for n, q in O.load(path, "clouds.json")["clouds"].items()}
        values.update(an_most="%.0f" % max(abs(c) for c, _ in percent.values()))
    values.update(lattice_content(root))
    values.update(alike_content(root))
    values.update(light_content(root))
    path = os.path.join(root, "images", "optics.json")             # the optics of the cooling light on the axis, docs/OPTICS.md
    if os.path.exists(path):
        op_values, op_blocks = optics_content(path)
        values.update(op_values)
        blocks.update(op_blocks)
    r10 = os.path.join(places.folder(root, "10_trajectories"), "results")
    if os.path.exists(os.path.join(r10, "optimum.json")):         # the cloud as trajectories against one atom on the axis
        values["cloud_factor"] = factor(O.load(r10, "optimum.json")["n_10ms"] / o7["n_10ms"])
    values.update({k: v for k, v in uses_content(root).items() if k not in ("use_shift", "use_bear_stretched", "use_bear_end")})          # those of docs/DESIGN.md
    values.update(first_content(root))
    values.update(returned_content(root))
    if "41_sequences" in places.numbered(root):
        from . import sequence as SQ
        run = SQ.measurement()
        values.update(seq_run="%.0f" % (1e-3 * (run.length_us - SQ.LOADING_US)), seq_transport="%.0f" % (1e-3 * next(p.length_us for p in run.phases if p.name == "transport")))
        tuned = O.load(os.path.join(places.folder(root, "41_sequences"), "results"), "tuning.json")
        from .clouds import OPTIMIZED
        for design, k in zip(OPTIMIZED, ("clock", "stretched")):
            middle = np.median(np.array(tuned["designs"][design]["runs"]["1"]), axis=0)
            values.update({"seq_start_" + k: plain(middle[0]), "seq_tuned_" + k: plain(middle[2]), "seq_design_" + k: plain(tuned["designs"][design]["exact"])})
    if "42_noise" in places.numbered(root):
        values.update(noise_content(O.load(os.path.join(places.folder(root, "42_noise"), "results"), "tolerances.json")))
    values.update(fair_content(root))
    if "43_claims" in places.numbered(root):
        said = O.load(os.path.join(places.folder(root, "43_claims"), "results"), "limits.json")
        k = int(np.argmin(np.abs(np.array(said["atoms"]) - 1e5)))
        values.update({"claim_" + key: "%.0f" % (100 * next(q["both"][k] for q in said["rows"] if q["cloud"] == name)) for name, key in (("design to build now", "design"), ("after ten cycles of pulses", "after"))})
    path = os.path.join(places.folder(root, "44_tripods"), "results") if "44_tripods" in places.numbered(root) else ""
    if os.path.exists(os.path.join(path, "clouds.json")):
        values["tripod"] = two_figures(next(r["n_window"] for r in O.load(path, "clouds.json")["rows"] if (r["line"], r["kind"]) == ("D1", "upper")))
    path = os.path.join(places.folder(root, "45_lattice_light"), "results") if "45_lattice_light" in places.numbered(root) else ""
    if os.path.exists(os.path.join(path, "limits.json")):
        said, one = O.load(path, "limits.json"), next(r for r in O.load(path, "sweeps.json")["rows"] if (r["power_mW"], r["length_us"], r["level"]) == (10.0, 2000.0, 1))
        k = int(np.argmin(np.abs(np.array(said["atoms"]) - 1e5)))
        values.update(ll_one="%.0f" % (100 * one["share"]), ll_limit="%.0f" % (100 * said["rows"]["lattice light, 10 mW"][k]))
    for pair, key in (("D1 stretched", "d1s"), ("D2 stretched", "d2s")):          # cesium_PAIR: the clouds of chapter 46 in pure light with one atom in a site
        for r in overview.cesium_rows(root, pair):
            if (r["start"], r["extinction_dB"], r["scatter_mG"]) == ("default", None, 0.0) and not r.get("partners"):
                values["cesium_" + key] = plain(r["n_window"])
    if "38_changing_light" in places.numbered(root):
        q = O.load(os.path.join(places.folder(root, "38_changing_light"), "results"), "clouds.json")
        values.update({"program_" + k: plain(q["D2 " + k]["default, ramp"]["n_window"]) for k in ("clock", "stretched")})
    if os.path.exists(os.path.join(r7, "start_states.json")):
        ch = start_state_changes(O.load(r7, "start_states.json"))
        values.update(start_F1=signed(ch["F = 1, equal"], 0), start_F2=signed(ch["F = 2, equal"], 0), start_all=signed(ch["all eight, equal"], 0))
    high = min((q for q in o7["refinement"].get("other_searches", []) if abs(q["x"][6]) > 10.0), key=lambda q: q["n_10ms"])
    f7 = O.load(r7, "field.json")
    # the noise above which the optimum at high field cools better, in the same noise model as the doubling of noise_clause
    cross_key = "isotropic" if tilt_coherent(f7) else "axial"
    values.update(hf_B=field_text(high["x"][6]), hf_n10=nval(high["n_10ms"]), hf_factor=factor(high["n_10ms"] / o7["n_10ms"]),
                  hf_cross="%.0f mG rms %s" % (noise_crossing(f7, o7["n_10ms"], high["n_10ms"], cross_key),
                                               "in each of the three directions" if cross_key == "isotropic" else "along the fiber"))
    if os.path.exists(os.path.join(r7, "highfield.json")):
        values["hf_axial10"] = highfield_values(O.load(r7, "highfield.json"))["hf_axial10"]
    if os.path.exists(os.path.join(r7, "optimum_highfield.json")):      # |1,0> after 10 ms at the optimum at high field, in percent
        values["hf_10"] = "%g" % float("%.2g" % (100 * O.load(r7, "optimum_highfield.json")["internal_10ms"][1][0]))
    from . import trap
    one = lambda x: "%.0f" % float("%.1g" % x)        # a depth that rests on the assumed mode and power: one significant figure
    values.update(depth_load=one(trap.loading()["depth_uK"]))     # the lattice of Fig. 3b
    if os.path.exists(os.path.join(r7, "transfer.json")):          # the settings of 200/30 uK from the colder and the hotter start
        tr = O.load(r7, "transfer.json")
        values.update(transfer_nc="%.2f" % O.load(r7, "optimum_colder.json")["nbar_start"], transfer_c=nval(tr["colder"]),
                      transfer_nh="%.2f" % O.load(r7, "optimum_hotter.json")["nbar_start"], transfer_h=nval(tr["hotter"]))
    values.update(tracking_values(root))
    fano = figures.concept_fano(root)[2]                         # Fig. 1b: the sidebands, their ratio and the lowest S between them
    m, low = fano.metrics(), fano.lowest()
    values.update(concept_sideband="%.0f" % m["sideband_kHz"], concept_ratio="%.0f" % m["asymmetry"], concept_low=sci(low["S"], 1),
                  concept_low_kHz="%+.1f" % low["nu_kHz"])
    values.update(concept_chapter=str(int(latest[:2])), concept_nstart="%.2f" % c["nbar_start"], concept_n10=sci(c["n_10ms"], 1),
                  noise_clause=noise_clause(O.load(os.path.join(places.folder(root, latest), "results"), "field.json"), c["n_10ms"]),
                  noise_axial="%.0f" % noise_doubling(O.load(os.path.join(places.folder(root, latest), "results"), "field.json"), c["n_10ms"], "axial"),
                  held_max=_percent(max(max(h["scan"], h["noise"]) for h in (held_difference(fd) for fd in field_studies(root)
                                                                                         if "fixed" in fd))))
    # the residual heating of the README: the stationary <n> of the latest optimum on the axis against the limit (Gamma/4 Delta)^2 of a
    # three-level atom at its detuning, and the atoms outside the clock pair and in the second Lambda system after 10 ms
    values.update(heat_nss=sci(c["n_ss"], 1), heat_floor=sci((c["Gamma_MHz"] / (4 * c["settings"]["Delta_MHz"])) ** 2, 1),
                  heat_delta="%.1f" % c["settings"]["Delta_MHz"], heat_out="%.0f" % (100 * (1 - clock_pair(c))),
                  heat_second="%.0f" % (100 * sum(c["internal_10ms"][1][:2])))
    ss = stationary_ground(os.path.join(places.folder(root, latest), "results"))
    if ss is not None:                                  # the same two fractions in the stationary state
        values.update(heat_out_ss="%.0f" % (100 * (1 - ss[(1, -1)] - ss[(2, 1)])), heat_second_ss="%.0f" % (100 * (ss[(1, 0)] + ss[(2, 2)])))
    return blocks, values


def field_studies(root):
    """the field studies of the chapters that have one (core.manifold.run_field), in the order of the chapters"""
    from . import optimize as O
    out = []
    for ch in places.numbered(root):
        path = os.path.join(places.folder(root, ch), "results", "field.json")
        if os.path.exists(path):
            out.append(O.load(os.path.dirname(path), "field.json"))
    return out


def clock_pair(opt):
    """the fraction of the atoms still trapped that is in the clock pair after 10 ms, from the internal populations of an optimum"""
    return float(sum(opt["internal_10ms"][0][:2]))


def stationary_ground(results):
    """the populations of the ground sublevels, (F, m) -> population, in the stationary state at the default optimum
    (core.manifold.run_populations), or None for a chapter without them"""
    from . import optimize as O
    if not os.path.exists(os.path.join(results, "populations.json")):
        return None
    q = O.load(results, "populations.json")
    return {tuple(k): float(v) for k, v in zip(q["states"], q["ground_ss"])}


SETTLE_TOL = 0.1          # the population outside the clock pair counts as settled within 10 percent of its stationary value


def settle_ms(results):
    """the time (ms) from which on the population outside the clock pair stays within SETTLE_TOL of its stationary value, at the times of
    the record of core.manifold.run_populations"""
    from . import optimize as O
    q = O.load(results, "populations.json")
    states = [tuple(k) for k in q["states"]]
    g = np.array(q["ground_t"])
    out = 1 - g[:, states.index((1, -1))] - g[:, states.index((2, 1))]
    out_ss = 1 - q["ground_ss"][states.index((1, -1))] - q["ground_ss"][states.index((2, 1))]
    far = np.nonzero(np.abs(out - out_ss) > SETTLE_TOL * out_ss)[0]
    return 1e-3 * q["times_us"][far[-1] + 1 if len(far) else 0]


def atomic_data_block():
    """the table of the atomic data of the study (core.constants.ATOMIC_DATA) with the list of its sources, for Appendix 3"""
    from . import constants as k
    rows = ["| quantity | value | source |", "|---|---|---|"]
    rows += ["| %s | %s | %s |" % (q, v, src) for q, v, src in k.ATOMIC_DATA]
    cited = [key for key in k.ATOMIC_SOURCES if any("[%s]" % key in v + src for _, v, src in k.ATOMIC_DATA)]
    note = ("*Table A3.1. The atomic data of the study, with the value each source gives. Where the model uses a different value, the "
            "table gives it too ([`core/constants.py`](../../../core/constants.py)).*\n\nSources of Table A3.1:\n\n%s"
            % "\n".join("- [%s] %s." % (key, k.ATOMIC_SOURCES[key]) for key in cited))
    return "\n".join(rows) + "\n\n" + note


def radial_occupation(T_uK, w_r_kHz):
    """the thermal occupation 1/(exp(h nu_r / k_B T) - 1) of the radial oscillator of frequency w_r_kHz at the radial temperature T_uK, as in
    the theory (theory/plots.py, radial)"""
    from . import constants as k
    return 1.0 / np.expm1(w_r_kHz / (k.KHZ_PER_UK * T_uK))


def noise_clause(field, n0):
    """the clause of the README on the field noise that doubles <n> after 10 ms with the tones held: isotropic where the entries across the
    axis are computed with the coherent model of a tilted field (tilt_coherent), and along the fiber otherwise"""
    if tilt_coherent(field):
        return "a quasi-static field noise of %.0f mG rms in each of the three directions doubles ⟨n⟩ at fixed laser frequencies" % noise_doubling(field, n0)
    return "a quasi-static field noise of %.0f mG rms along the fiber doubles ⟨n⟩ at fixed laser frequencies" % noise_doubling(field, n0, "axial")


def tilt_coherent(field):
    """whether the entries of a field study across the axis, the transverse scan and the isotropic averages, were computed with the coherent
    model of a tilted field (core.d1.CoherentModel), which core.manifold.tilted_again records under "tilted", for the tones re-tuned and, where
    they are computed, held. The pages and the figure show those entries only then; the scans and averages along the axis always"""
    return "tilted" in field and ("fixed" not in field or "tilted" in field["fixed"])


def noise_doubling(field, n0, key="isotropic"):
    """the rms of a quasi-static field noise, isotropic or along the axis (mG), at which <n> after 10 ms at the optimum is twice its value
    without noise, interpolated in log-log between the noise levels of the field study, with the tones held at their frequencies at the
    optimum (core.manifold.run_field_fixed)"""
    rows = field["fixed"]["averages"]
    s, r = np.array([q["sigma_mG"] for q in rows]), np.array([q[key] for q in rows]) / n0
    assert r[-1] >= 2 > r[0], "the noise levels of the field study do not bracket a doubling"
    return float(np.exp(np.interp(np.log(2), np.log(r), np.log(s))))


def highfield_values(hf):
    """the tolerance of the optimum at high field (core.manifold.run_highfield_tolerance, highfield.json): the axial change of the field, with
    the tones held, at which <n> after 10 ms rises by 1 and by 10 percent (the smaller of the two sides, interpolated between the scan points),
    the change that the largest field across the axis gives against the same model at 1 uG, and <n> with the field reversed"""
    d = np.array([q["dB_G"] for q in hf["axial"]])
    n = np.array([q["n_10ms"] for q in hf["axial"]]) / hf["n_10ms"]

    def reach(level):
        sides = []
        for side in (d > 0, d < 0):
            x, y = np.abs(d[side]), n[side]
            order = np.argsort(x)
            x, y = np.concatenate([[0.0], x[order]]), np.concatenate([[1.0], y[order]])
            k = int(np.argmax(y >= level))
            assert y[k] >= level, "the scan does not reach the level"
            sides.append(x[k - 1] + (level - y[k - 1]) / (y[k] - y[k - 1]) * (x[k] - x[k - 1]))
        return min(sides)
    ref = hf["transverse"][0]["n_10ms"]
    big = hf["transverse"][-1]
    a10 = reach(1.10)
    return dict(hf_axial1="%.1f" % reach(1.01), hf_axial10="%.1f" % a10, hf_rel10="%.0f" % (100 * a10 / abs(hf["B_G"])),
                hf_trans_B="%g" % big["B_t_G"], hf_trans=signed(100 * (big["n_10ms"] / ref - 1), 0),
                hf_rev_B=field_text(hf["reversed"]["B_G"]),
                hf_rev_n="%.2f" % hf["reversed"]["n_10ms"] if hf["reversed"]["n_10ms"] >= 0.1 else nval(hf["reversed"]["n_10ms"]))


def start_states_table(st, chapter, number, cloud=False):
    """Table N.number: <n> after 10 ms at the default optimum from each internal state of core.manifold.START_STATES (start_states.json),
    its change against the start in |1,-1>, and the populations of the axial ground level and of the clock pair after 10 ms"""
    rows = st["rows"]
    ref = next(r for r in rows if r["state"] == "|1,-1>")["n_t"][-1]
    names = {"|1,-1>": "\\|1,−1⟩, the start of every chapter", "F = 1, equal": "equal over the three sublevels of F = 1",
             "F = 2, equal": "equal over the five sublevels of F = 2", "all eight, equal": "equal over all eight ground sublevels"}
    lines = ["| initial internal state | ⟨n⟩ after 10 ms | change | 1 − P₀ after 10 ms | clock pair after 10 ms |", "|---|---|---|---|---|"]
    for r in rows:
        change = "—" if r["state"] == "|1,-1>" else "%s percent" % signed(100 * (r["n_t"][-1] / ref - 1), 0)
        lines.append("| %s | %s | %s | %s | %.2f |" % (names[r["state"]], nval(r["n_t"][-1]), change, excited(r["P0_10ms"]), r["clock_pair_10ms"]))
    caption = ("*Table %d.%d. ⟨n⟩ after 10 ms at the optimum for %s from four internal states, each a mixture without coherence with the "
               "thermal %s of %s (`python run.py start_states`, core.manifold.run_start_states).*"
               % (chapter, number, temperature("default"), "distribution of the cloud" if cloud else "axial distribution",
                  temperature("default")))
    return "\n".join(lines) + "\n\n" + caption


def start_state_changes(st):
    """the changes (percent) of <n> after 10 ms from the equal mixtures over F = 1, over F = 2 and over all eight ground sublevels, against the
    start in |1,-1>"""
    n = {r["state"]: r["n_t"][-1] for r in st["rows"]}
    ref = n["|1,-1>"]
    return {k: 100 * (n[k] / ref - 1) for k in ("F = 1, equal", "F = 2, equal", "all eight, equal")}


# the figures that take the place of tables on a split page (chapter 7 requests them): each function returns the blocks NAME, the figure with
# its short caption for README.md, and NAME_text, the figure with its caption for a page of details/, whose images lie one folder further up;
# the figures are drawn by the functions of the same names in core/figures.py --------------------------------------------------------------
def _figure_blocks(name, alt, image, short, caption):
    return {name: "![%s](images/%s.png)\n\n%s" % (alt, image, short), name + "_text": "![%s](../images/%s.png)\n\n%s" % (alt, image, caption)}


def processes_block(rows, chapter, number, image, axis=False, far=None, span=None):
    """the light shifts and the scattering of the clock states by each tone (clock_processes) as Fig. chapter.number, drawn by
    core.figures.processes_figure; with axis, for a chapter of the cloud, whose rows are those of an atom on the fiber axis. far, the rows of
    clock_processes with far, gives the caption the share of the couplings to the other ground hyperfine level in the light shifts"""
    total = [sum(r[k] for r in rows) for k in (1, 2)]
    far_text = ""
    if far is not None:
        part = [sum(r[k] for r in far) for k in (1, 2)]
        far_text = (" The couplings to the other ground hyperfine level, %s GHz from resonance, shift |1,−1⟩ by %s kHz and |2,+1⟩ by %s kHz."
                    % (span, signed(part[0], 2), signed(part[1], 2)))
    title = "Light shifts and scattering of the clock states by each tone."
    short = ("*__Fig. %d.%d. %s__ Together the tones shift |1,−1⟩ by %s kHz and |2,+1⟩ by %s kHz.*"
             % (chapter, number, title, signed(total[0], 1), signed(total[1], 1)))
    caption = ("*__Fig. %d.%d. %s__ At the optimum%s, through the couplings that the master equation eliminates. (a) The light shift of |1,−1⟩ "
               "(filled) and of |2,+1⟩ (hatched) by each tone and by the four together. (b) The rate at which each tone excites them.%s%s*"
               % (chapter, number, title, " for an atom on the fiber axis" if axis else "", far_text, " A 0 marks a tone whose couplings the master equation keeps." if any(not r[k] for r in rows for k in (1, 2, 3, 4)) else ""))
    return _figure_blocks("processes", "Light shifts and scattering of the clock states", image, short, caption)


def starts_block(optima, chapter, number, image, transfer=True, high=False):
    """the optimum for each initial temperature (optima maps a start name to its optimum) as Fig. chapter.number, drawn by
    core.figures.starts_figure, with the panels of the settings that core.figures.starts_panels chooses for the chapter; transfer says whether
    panel (b) shows <n> at the settings of the optimum for the initial temperature of 200/30 µK (transfer.json), and high whether the figure
    adds the optimum at high field (optimum_highfield.json) as diamonds"""
    from . import figures, parameters as par
    order = [k for k in ("colder", "default", "hotter") if k in optima]
    first, last = optima[order[0]]["settings"], optima[order[-1]]["settings"]
    title = "The optimum against the initial temperature."
    short = ("*__Fig. %d.%d. %s__ From %s to %s, the probe ratio %s from %s to %s.*"
             % (chapter, number, title, temperature(order[0]).replace(" µK", ""), temperature(order[-1]), "rises" if last["ratio"] > first["ratio"]
                else "falls", ratio3(first["ratio"]), ratio3(last["ratio"])))
    last_panel = "defghijkl"[len(figures.starts_panels(first)) - 1]
    notes = ""
    if "R" in first:
        R = sorted({"%.2f" % optima[k]["settings"]["R"] for k in order})
        bounded = all(optima[k]["settings"]["R"] >= par.R_MAX * (1 - 1e-6) for k in order)
        notes += (" The back-reflection R is at its bound of %s at every initial temperature." % R[0] if bounded and len(R) == 1 else
                  " The back-reflection R is %s at every initial temperature." % (R[0] if len(R) == 1 else "between %s and %s" % (R[0], R[-1])))
    if "rep1_MHz" in first:
        detunings = {k: sorted({signed(optima[q]["settings"][k], 1) for q in order}) for k in ("rep1_MHz", "rep2_MHz")}
        if all(len(v) == 1 for v in detunings.values()):
            notes += (" The F = 1 and F = 2 repumpers lie %s and %s MHz from their reference transitions at every initial temperature."
                      % (detunings["rep1_MHz"][0], detunings["rep2_MHz"][0]))
    caption = ("*__Fig. %d.%d. %s__ Each initial temperature (radial/axial) has its own search. (a) The initial ⟨n⟩. (b) ⟨n⟩ after 10 ms and in the "
               "stationary state%s. (c) The atoms lost in 10 ms, with an upper bound where the master equation does not resolve them. (d to %s) The settings "
               "at the optimum.%s%s*"
               % (chapter, number, title, ", and after 10 ms at the settings for %s (squares)" % temperature("default") if transfer else "", last_panel, notes,
                  " Diamonds give the optimum at high field from %s, the open one its stationary ⟨n⟩."
                  % temperature("default") if high else ""))
    return _figure_blocks("starts", "Temperature dependence of the optimum", image, short, caption)


def start_states_block(st, chapter, number, image, cloud=False):
    """<n> at the optimum for 200/30 µK from each internal state of core.manifold.START_STATES (start_states.json) as Fig. chapter.number,
    drawn by core.figures.start_states_figure"""
    ch = start_state_changes(st)
    title = "Four initial internal states."
    low, high = min(ch.values()), max(ch.values())
    d = 0 if max(abs(low), abs(high)) >= 5 else 1                  # one decimal where the changes stay within a few percent
    effect = ("raise ⟨n⟩ after 10 ms by %.*f to %.*f percent" % (d, low, d, high) if low > 0 else
              "lower ⟨n⟩ after 10 ms by %.*f to %.*f percent" % (d, -high, d, -low) if high < 0 else
              "change ⟨n⟩ after 10 ms by %s to %s percent" % (signed(low, d), signed(high, d)))
    short = "*__Fig. %d.%d. %s__ Mixtures over several ground sublevels %s.*" % (chapter, number, title, effect)
    caption = ("*__Fig. %d.%d. %s__ At the optimum for %s, the atoms start from |1,−1⟩ or from an equal mixture. The mixtures hold the sublevels of F = 1, "
               "those of F = 2 or all eight. The atoms have the thermal %s of %s. (a) ⟨n⟩ from each mixture relative to ⟨n⟩ from |1,−1⟩, against time. (b) The change of ⟨n⟩ (filled) and of the population 1 − P₀ outside the axial ground level (hatched) after 10 "
               "ms, against the start in |1,−1⟩. (c) The population of the clock pair after 10 ms.*"
               % (chapter, number, title, temperature("default"), "distribution of the cloud" if cloud else "axial distribution",
                  temperature("default")))
    return _figure_blocks("start_states", "Four initial internal states", image, short, caption)


def convergence_blocks(optima, validations, chapter, truncation_image, routes_image, numbers=(1, 2), rows=None, routes_text=None,
                       stationary=False):
    """(blocks, values): the blocks truncation and routes of a validation page as Figs. V chapter.numbers
    (core.figures.truncation_figure and routes_figure), <n> after 10 ms against the number of axial levels and the relative changes of the
    independent numerical routes, for every initial temperature whose validation exists (validations maps a start name to its
    validation.json), and the value routes_largest, a bound on the largest of those changes. rows are the rows of the routes figure
    (core.figures.manifold_routes by default) and routes_text the words of its caption for them; stationary says that the truncation figure
    also shows the stationary <n> (chapter 1)"""
    from . import figures
    kept = optima["default"]["N"]
    levels = sorted(int(key[2:]) for key in validations["default"] if key.startswith("N="))
    each = "at the optimum of each initial temperature" if len(validations) > 1 else "at the optimum for %s" % temperature("default")
    truncation = ("![Convergence in the axial levels](../images/%s.png)\n\n*__Fig. V%d.%d. Convergence in the axial levels.__ (a) ⟨n⟩ after 10 "
                  "ms %s with %s axial levels. (b) Its relative change from its value with N = %d%s.*"
                  % (truncation_image, chapter, numbers[0], each, _listed(["%d" % N for N in levels]), kept,
                     ", with that of the stationary ⟨n⟩ (open markers)" if stationary else ""))
    rows = rows if rows is not None else figures.manifold_routes(optima, validations)
    routes_text = routes_text or ("The relative change of ⟨n⟩ after 10 ms with 16 in place of 8 Gauss–Legendre nodes of the emission pattern and "
                                  "with a Krylov space of 36 in place of 24 vectors. The relative change of the stationary ⟨n⟩ with 29 in place "
                                  "of 20 axial levels")
    routes = ("![Independent numerical routes](../images/%s.png)\n\n*__Fig. V%d.%d. Independent numerical routes.__ %s. The changes are "
              "shown %s, on a logarithmic scale.*" % (routes_image, chapter, numbers[1], routes_text, each))
    largest = max(v for _, vals in rows for v in vals.values())
    return dict(truncation=truncation, routes=routes), dict(routes_largest=bound(largest))


def optima_and_validations(results):
    """the optimum and the validation of every initial temperature that a chapter has computed, each by the name of its start"""
    from . import optimize as O, parameters as par
    have = [st for st in par.STARTS if os.path.exists(os.path.join(results, O.filename("optimum", st)))]
    return ({st: O.load(results, O.filename("optimum", st)) for st in have},
            {st: O.load(results, O.filename("validation", st)) for st in have
             if os.path.exists(os.path.join(results, O.filename("validation", st)))})


def table_figure_blocks(problem, results, chapter, spec):
    """(blocks, validation blocks, validation values): the figures that take the place of tables, for a chapter on the D1 manifold that asks
    for them in spec, a dict that may hold processes, starts and start_states, each (number of the figure, name of its image), and truncation
    and routes, the names of the images of Figs. V chapter.1 and V chapter.2 (core.figures.table_figures draws them). The light shifts and the
    scattering of the clock states (processes_block), the optimum against the initial temperature (starts_block, where more than one has
    been computed), the initial internal states (start_states_block, where start_states.json exists, with the distribution of the cloud for a
    chapter of the cloud, spec["cloud"]), and the convergence in the axial levels and the numerical routes (convergence_blocks), with the radial
    quadrature of a cloud where quadrature.json exists"""
    from . import optimize as O, figures
    o = O.load(results, "optimum.json")
    blocks, vblocks, vvalues = {}, {}, {}
    if "processes" in spec:
        blocks.update(processes_block(clock_processes(problem, o), chapter, *spec["processes"], axis=spec.get("cloud", False),
                                      far=clock_processes(problem, o, far=True), span=far_range(problem, o)))
    optima, validations = optima_and_validations(results)
    if "starts" in spec and len(optima) > 1:
        blocks.update(starts_block(optima, chapter, *spec["starts"], transfer=os.path.exists(os.path.join(results, "transfer.json")),
                                   high=os.path.exists(os.path.join(results, "optimum_highfield.json"))))
    if "start_states" in spec and os.path.exists(os.path.join(results, "start_states.json")):
        blocks.update(start_states_block(O.load(results, "start_states.json"), chapter, *spec["start_states"], cloud=spec.get("cloud", False)))
    if "truncation" in spec:
        quad = O.load(results, "quadrature.json") if os.path.exists(os.path.join(results, "quadrature.json")) else None
        text = None
        if quad is not None:
            text = ("The relative change of ⟨n⟩ after 10 ms with 16 in place of 8 Gauss–Legendre nodes of the emission pattern and with a "
                    "Krylov space of 36 in place of 24 vectors. Its relative change with a radial quadrature of the cloud on %d in place of %d "
                    "radii. The relative change of the stationary ⟨n⟩ with 29 in place of 20 axial levels" % (quad["nodes"], quad["nodes_optimum"]))
        vblocks, vvalues = convergence_blocks(optima, validations, chapter, spec["truncation"], spec["routes"],
                                              rows=figures.manifold_routes(optima, validations, quad), routes_text=text)
    return blocks, vblocks, vvalues


def noise_crossing(field, n0, n_other, key="axial"):
    """the rms of a quasi-static field noise (mG) at which <n> after 10 ms at the optimum, averaged over the noise with the tones held at
    their frequencies at the optimum (core.manifold.run_field_fixed), reaches the value n_other of another configuration that the noise does
    not change, interpolated in log-log between the noise levels of the field study"""
    rows = field["fixed"]["averages"]
    s, r = np.array([q["sigma_mG"] for q in rows]), np.array([q[key] for q in rows]) / n0
    target = n_other / n0
    assert r[-1] >= target > r[0], "the noise levels of the field study do not bracket the other configuration"
    return float(np.exp(np.interp(np.log(target), np.log(r), np.log(s))))


def chapter_ranges(chapters):
    """a sorted list of chapters as prose: 4 to 7, or 4, 5 and 9, or 4 to 6 and 8"""
    runs = []
    for c in sorted(chapters):
        if runs and c == runs[-1][1] + 1:
            runs[-1][1] = c
        else:
            runs.append([c, c])
    parts = [p for a, b in runs for p in (["%d to %d" % (a, b)] if b > a + 1 else ["%d" % c for c in range(a, b + 1)])]
    return parts[0] if len(parts) == 1 else ", ".join(parts[:-1]) + " and " + parts[-1]


def tracking_values(root):
    """the numbers of the README of the repository on the settings from chapter to chapter (core.figures.tracking_figure): the range of
    the optimal field where it is a setting, and the chapters that optimize the back-reflection, all of which take it at its bound"""
    from . import figures, parameters as par
    rows = figures.tracking_rows(root)
    B = [1e3 * r["B"] for r in rows if r["B_free"]]
    free = [r["chapter"] for r in rows if r["R_free"]]
    at_bound = [r["chapter"] for r in rows if r["R_free"] and r["s"]["R"] >= par.R_MAX * (1 - 1e-6)]
    assert at_bound == free, "the README states that every chapter that optimizes R takes it at its bound: %s against %s" % (at_bound, free)
    return dict(track_B_low="%.0f" % min(B), track_B_high="%.0f" % max(B), track_R=chapter_ranges(free), R_max="%g" % par.R_MAX)


def _setup_content(root):
    """the numbers of the experiment behind the simulation (core.trap, core.motion and config.py)"""
    import config
    from . import trap, motion, parameters as par
    ld = trap.loading()
    eta = trap.lamb_dicke()
    site = motion.LATTICE
    lattice_n = lambda T: float(motion.thermal(site, site.bound, T) @ np.arange(site.bound))
    wr = trap.radial_frequency_kHz()
    a_c, r_in = trap.core_radius_um(), 0.5 * config.FIBER_CORE_DIAMETER_UM          # the radius of the J0 profile, and of the inscribed circle
    w_in = r_in * config.MODE_RADIUS_UM / a_c                                        # the 1/e^2 radius of a J0 profile vanishing on that circle
    values = dict(power="%g" % (1e3 * config.TRAP_POWER_W), aom="%g" % config.CONVEYOR_AOM_MHZ, T_mol="%g" % config.MOLASSES_TEMPERATURE_UK,
                  a_c="%.1f" % a_c, r_in="%.1f" % r_in, w_in="%.1f" % w_in,
                  deeper="%.0f" % (100 * (trap.depth_MHz(radius_um=w_in) / trap.depth_MHz() - 1)),
                  height="%g" % config.LOADING_HEIGHT_MM, w0="%g" % config.MODE_RADIUS_UM, zR="%.2f" % ld["zR_mm"], w_load="%.0f" % ld["w_um"],
                  depth_load="%.0f" % float("%.1g" % ld["depth_uK"]), T_ax="%.0f" % ld["T_axial_uK"],
                  T_rad="%.0f" % ld["T_radial_uK"], T_ax_mode="%.0f" % ld["T_axial_mode_uK"], T_rad_mode="%.0f" % ld["T_radial_mode_uK"], omega_z="%.1f" % trap.axial_frequency_kHz(), omega_r="%.2f" % wr, eta="%.3f" % eta,
                  nbar_z="%.1f" % lattice_n(par.STARTS["default"][1]), nbar_r="%.0f" % radial_occupation(par.STARTS["default"][0], wr))
    return values


def check_all(directory, content):
    return ["%s: %s" % (name, p) for name, (blocks, values) in content.items() for p in check(os.path.join(directory, name), blocks, values)]


def sync(path, blocks, values):
    with open(path, encoding="utf-8") as f:
        text, unknown = render(f.read(), blocks, values)
    if unknown:
        raise KeyError("unknown markers in %s: %s" % (path, ", ".join(unknown)))
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def check(path, blocks, values):
    """the differences between the page and its generated parts, the unknown markers, and the blocks or values the page does not carry"""
    with open(path, encoding="utf-8") as f:
        text = f.read()
    new, unknown = render(text, blocks, values)
    problems = ["unknown marker: " + u for u in unknown]
    present = {m.group(2) for m in BLOCK.finditer(text)} | {m.group(2) for m in VALUE.finditer(text)}
    problems += ["not on the page: " + name for name in list(blocks) + list(values) if name not in present]
    if new != text:
        problems.append("the generated parts differ from the results")
    return problems


def previous_value(results, opt):
    """<n> after 10 ms at the optimum of the previous chapter in the model of this chapter: from previous.json, which holds the previous
    laboratory tones where the chapter's run.py asks for them (core.manifold.run_previous), or else the first point of the search"""
    path = os.path.join(results, "previous.json")
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            return json.load(f)["n_10ms"]
    return float(np.exp(first_start(opt)[1]))


def first_start(opt):
    """(coordinates, log <n> after 10 ms) where the first search for an optimum began: for the chapters after chapter 1, the optimum of the
    previous chapter in the coordinates of this one"""
    return opt["refinement"].get("first_start", opt["refinement"]["path"][0])


def _scan(opt, key, value):
    """<n> after 10 ms at the point of a tolerance scan of the optimum whose value is the given one"""
    return next(e["n_10ms"] for e in opt[key] if abs(e["value"] - value) < 1e-6)


POWER_STEP = 1.6         # percent: the common change of the two powers at which the pages quote the tolerance of an optimum


def chapter_content(problem, results, previous, chapter, split=False):
    """the generated tables and the quoted numbers that every chapter after chapter 1 shares (core.manifold): (README blocks, README values,
    VALIDATION blocks, VALIDATION values). previous is the results folder of the previous chapter. With split, for a split page, the blocks
    also hold the two blocks of the Fano profile, and the values the initial temperature and
    the ranges of the tolerance scans"""
    from . import optimize as O, parameters as par
    o, v, prev = O.load(results, "optimum.json"), O.load(results, "validation.json"), O.load(previous, "optimum.json")
    optima = {st: O.load(results, O.filename("optimum", st)) for st in par.STARTS if os.path.exists(os.path.join(results, O.filename("optimum", st)))}
    s = o["settings"]
    readme = dict(
        nstart="%.3f" % o["nbar_start"], n10=nval(o["n_10ms"]), nss=nval(o["n_ss"]), n10_prev=nval(prev["n_10ms"]),
        n10_previous_config=nval(previous_value(results, o)), gain=factor(previous_value(results, o) / o["n_10ms"]),
        factor=factor(o["n_10ms"] / prev["n_10ms"]), Delta="%.1f" % s["Delta_MHz"], Delta_prev="%.1f" % prev["settings"]["Delta_MHz"],
        ratio=ratio3(s["ratio"]), ratio_prev=ratio3(prev["settings"]["ratio"]), delta=signed(s["delta_kHz"], 1),
        Omega_c="%.2f" % s["Omega_c_MHz"], width="%.2f" % s["narrow_width_kHz"], P0=ground(o["P0_10ms"]))
    if "delta_eff_kHz" in s:
        readme["delta_eff"] = signed(s["delta_eff_kHz"], 1)
    # the tolerances: <n> after 10 ms at a common change of both powers by POWER_STEP, and its largest rise over the scan of the two-photon
    # detuning, at this optimum and at that of the previous chapter when it has the same scans
    tol = lambda q: 100 * (0.5 * (_scan(q, "scan_power", -POWER_STEP) + _scan(q, "scan_power", POWER_STEP)) / q["n_10ms"] - 1)
    readme.update(power_tol="%.1f" % tol(o), delta_flat=up(100 * (max(e["n_10ms"] for e in o["scan_delta"]) / o["n_10ms"] - 1), 0))
    if os.path.exists(os.path.join(results, "fixed_power.json")):     # the same scan with the powers of the four tones held (chapter 7)
        held = O.load(results, "fixed_power.json")["points"]
        rise = lambda q: "%.0f" % (100 * (q["n_10ms"] / o["n_10ms"] - 1))
        readme.update(delta_held_low=rise(held[0]), delta_held_high=rise(held[-1]), delta_held_span="%.0f" % held[-1]["offset_kHz"])
    # the limit (Gamma / 4 Delta)^2 of the narrow resonance, and how far the stationary state and <n> after 10 ms lie above it
    floor = (o["Gamma_MHz"] / (4 * s["Delta_MHz"])) ** 2
    readme.update(floor=sci(floor, 1), above_floor=factor(o["n_ss"] / floor), close="%.0f" % (100 * (o["n_10ms"] / o["n_ss"] - 1)))
    if "path" in prev["refinement"]:
        readme["power_tol_prev"] = "%.1f" % tol(prev)
    for st in ("colder", "hotter"):
        if st in optima:
            readme["n10_" + st] = nval(optima[st]["n_10ms"])
            readme["Delta_" + st] = "%.1f" % optima[st]["settings"]["Delta_MHz"]
            readme["ratio_" + st] = ratio3(optima[st]["settings"]["ratio"])
            readme["P0_" + st] = excited(optima[st]["P0_10ms"])
            readme["width_" + st] = "%.2f" % optima[st]["settings"]["narrow_width_kHz"]
    if os.path.exists(os.path.join(results, "transfer.json")):
        transfer = O.load(results, "transfer.json")
        readme.update({"at_default_" + st: sci(transfer[st]) for st in ("colder", "hotter") if st in transfer})
        readme.update({"gain_" + st: factor(transfer[st] / optima[st]["n_10ms"]) for st in ("colder", "hotter") if st in transfer and st in optima})
    from . import spectrum as SP
    fano = fano_block(SP.of(problem, problem.settings(np.array(o["refinement"]["x"]))), chapter, FANO_NUMBER, "fig5_fano",
                      SP.d1(problem, problem.settings(np.array(o["refinement"]["x"])), block=1)
                      if len(getattr(problem.model, "coherent", [])) > 1 else None, split=split)
    blocks = dict(parameters=par_table(chapter), optimum=optimum_table(o, held_names(problem, o), split), starts=starts_table(optima))
    if split:
        blocks.update(fano)
        readme.update(T_radial="%g" % o["start"]["T_radial_uK"], T_axial="%g" % o["start"]["T_axial_uK"], power_step="%g" % POWER_STEP,
                      delta_span="%.0f" % max(abs(e["value"] - s.get("delta_eff_kHz", s["delta_kHz"])) for e in o["scan_delta"]))
    else:
        blocks["fano"] = fano
    quadrature = O.load(results, "quadrature.json") if os.path.exists(os.path.join(results, "quadrature.json")) else None
    vblocks, vvalues = manifold_validation(o, v, quadrature)
    vvalues.update(n10=readme["n10"])
    if os.path.exists(os.path.join(results, "cut.json")):             # the population with its cut moved to the wall (core.orbits.run_cut)
        vvalues.update(cut_values(O.load(results, "cut.json")))
    vh = O.load(results, O.filename("validation", "hotter")) if os.path.exists(os.path.join(results, O.filename("validation", "hotter"))) else {}
    if "N=%d" % optima.get("hotter", {}).get("N", 0) in vh:
        N = optima["hotter"]["N"]
        vvalues["change_below_hotter"] = percent(100 * abs(vh["N=%d" % (N - 4)] / vh["N=%d" % N] - 1))
    return blocks, readme, vblocks, vvalues


FAR_MHZ = 3000.0    # a tone drives the other ground hyperfine level several GHz from resonance (far_range), and its own within 3 GHz


def far_couplings(problem, o):
    """the couplings of the tones at the optimum o as problem.model.couplings lists them (tone, ground, excited, Omega, D), those to the
    other ground hyperfine level, more than FAR_MHZ from resonance, and all of them"""
    from . import d1
    total = problem.model.couplings(problem.settings(np.array(o["refinement"]["x"])).tones(problem.model)[0])
    return [c for c in total if abs(c[4]) > d1.TWO_PI * FAR_MHZ], total


def far_range(problem, o):
    """the detunings of the couplings to the other ground hyperfine level at the optimum o, as the text gives them: 'X to Y' in GHz rounded
    outward to one decimal (core.level_scheme.ghz_range), as the legend and the notes of the level scheme give them"""
    from . import d1, level_scheme
    return level_scheme.ghz_range([abs(c[4]) / d1.TWO_PI for c in far_couplings(problem, o)[0]])


def far_note(problem, results, chapter):
    """the paragraph under the level scheme on the couplings of the tones to the other ground hyperfine level, which the table of the
    scheme lists in its rows without a letter and the scheme does not draw: their number at the optimum, and what a model without them
    would compute, from the chapter's own results/far.json (core.manifold.run_far) or, where the chapter has none, from that of chapter 7,
    the last chapter of one atom on the axis"""
    from . import optimize as O
    o = O.load(results, "optimum.json")
    far, _ = far_couplings(problem, o)
    span = far_range(problem, o)
    root = places.top(os.path.dirname(os.path.abspath(results)))
    own = os.path.exists(os.path.join(results, "far.json"))
    d = O.load(results if own else os.path.join(places.folder(root, "07_f1_interference"), "results"), "far.json")
    full, near = d["full"], d["without_far"]
    rel = 100 * (1 - near["n_10ms"] / full["n_10ms"])
    if own:         # the section of the chapter that gives their effect, so the note only points to it
        where = "[Clock-state light shifts and scattering](#clock-state-light-shifts-and-scattering) gives their effect at the optimum."
        return ("The rows without a letter in the table are %d couplings of the tones to the other ground hyperfine level, %s GHz from "
                "resonance. %s" % (len(far), span, where))
    place = "At the optimum of [chapter 7](../07_f1_interference/README.md#clock-state-light-shifts-and-scattering) for one atom on the axis"
    where = ("%s a model without them gives ⟨n⟩ = %s after 10 ms and the model with them %s, a difference of %s percent."
             % (place, sci(near["n_10ms"], 2), sci(full["n_10ms"], 2), percent_text(rel)))
    return ("The rows without a letter in the table are %d couplings of the tones to the other ground hyperfine level, %s GHz from "
            "resonance. %s" % (len(far), span, where))


def far_block(problem, results, chapter, number):
    """the paragraph on the couplings of each tone to the other ground hyperfine level (far_range), at the optimum: the light
    shift they give the clock states, the rate at which they excite the state that holds the dark state, and what a model without them
    would compute with the laboratory tones of the optimum held (results/far.json, core.manifold.run_far). number is that of the figure
    of the light shifts and the scattering of the clock states"""
    from . import optimize as O
    o, d = O.load(results, "optimum.json"), O.load(results, "far.json")
    far = clock_processes(problem, o, far=True)
    shift = [sum(r[k] for r in far) for k in (1, 2)]
    by = _listed(["the %s" % r[0] for r in far if abs(r[1]) > 1e-9])
    full, near = d["full"], d["without_far"]
    rel = lambda a, b: 100 * (1 - b / a)
    width = o["settings"].get("narrow_width_kHz")
    outside = ""
    if abs(near["outside_10ms"] / full["outside_10ms"] - 1) > 0.05:          # where the couplings change where the atoms are
        outside = ". Without them %s of the atoms are outside the clock pair after 10 ms, and with them %s" % (
            _pct_of(near["outside_10ms"]), _pct_of(full["outside_10ms"]))
    return ("Each tone also drives the sublevels of the other ground hyperfine level, %s GHz from resonance: %d of the %d couplings of "
            "the tones (Fig. %d.%d). The dark state lies mostly in |1,−1⟩, which these weak couplings shift and excite. "
            "Through them %s %s |1,−1⟩ by %s kHz%s. The probe must be placed with this shift. With them "
            "the eliminated couplings excite |1,−1⟩ at %s s⁻¹, and without them at %s s⁻¹. Every photon scattered heats the axial motion "
            "and may leave the atom outside the clock pair. In the unchanged tones of the optimum a model without these couplings "
            "gives ⟨n⟩ = %s after 10 ms, and the model with them %s. The first value is %s percent lower, and the stationary ⟨n⟩ is %s percent lower%s "
            "(`python run.py far`). The model keeps every coupling of every tone."
            % (far_range(problem, o), d["far_couplings"], d["couplings"], chapter, number, by, "lower" if shift[0] < 0 else "raise", "%.1f" % abs(shift[0]),
               ", against a narrow resonance %.0f kHz wide" % width if width else "", "%.0f" % full["rate_g1_per_s"],
               "%.0f" % near["rate_g1_per_s"], sci(near["n_10ms"], 2), sci(full["n_10ms"], 2), percent_text(rel(full["n_10ms"], near["n_10ms"])),
               percent_text(rel(full["n_ss"], near["n_ss"])), outside))


def _pct_of(x):
    """a population in percent: two significant figures"""
    v = 100 * x
    return "%s percent" % ("%.0f" % v if v >= 9.5 else "%.1f" % v if v >= 0.95 else "%.2f" % v)


def clock_processes(problem, o, far=False):
    """the light shift of each clock state by each tone, and the rate at which the tone excites it, through the couplings that the master
    equation eliminates, at the optimum o: one row (tone, shift of |1,-1>/2pi (kHz), shift of |2,+1>/2pi (kHz), rate out of |1,-1> (1/s),
    rate out of |2,+1> (1/s)) per tone, in the order of the tones, with 0 where the tone has no such coupling. With far, only the couplings of
    the tones to the clock state of the other ground hyperfine level, more than FAR_MHZ from resonance, enter the shifts"""
    from . import d1
    tones, probe, control = problem.settings(np.array(o["refinement"]["x"])).tones(problem.model)
    rates = d1.clock_rates(problem.model, tones, probe, control)
    shift = {g: {} for g in (d1.G1, d1.G2)}
    for j, g, e, Om, D in problem.model.couplings(tones):
        if far and abs(D) < d1.TWO_PI * FAR_MHZ:
            continue
        if g in shift and not (e in problem.model.block["excited"] and ((j == probe and g == d1.G1) or (j == control and g == d1.G2))):
            shift[g][tones[j].name] = shift[g].get(tones[j].name, 0.0) + Om ** 2 * D / (d1.GAMMA ** 2 + 2 * Om ** 2 + 4 * D ** 2)
    return [(t.name, shift[d1.G1].get(t.name, 0.0) / d1.TWO_PI * 1e3, shift[d1.G2].get(t.name, 0.0) / d1.TWO_PI * 1e3,
             rates[d1.G1].get(t.name, 0.0), rates[d1.G2].get(t.name, 0.0)) for t in tones]


def manifold_content(problem, results, previous, chapter, split=False):
    """chapter_content with the tables and numbers of the D1 manifold: the light shifts and rates of every tone on the clock states, the
    population outside the clock pair, and the distance of the incoherent tones from a two-photon resonance; split as for chapter_content"""
    from . import d1, optimize as O
    blocks, readme, vblocks, vvalues = chapter_content(problem, results, previous, chapter, split)
    o = O.load(results, "optimum.json")
    s = o["settings"]
    sv = problem.settings(np.array(o["refinement"]["x"]))
    tones, probe, control = sv.tones(problem.model)
    rates = d1.clock_rates(problem.model, tones, probe, control)
    rows = ["| tone | light shift of \\\\|1,−1⟩/2π (kHz) | light shift of \\\\|2,+1⟩/2π (kHz) | rate out of \\\\|1,−1⟩ (s⁻¹) | rate out of "
            "\\\\|2,+1⟩ (s⁻¹) |", "|---|---|---|---|---|"]
    rate = lambda x: sci(x, 1) if x else "0"
    for name, shift1, shift2, rate1, rate2 in clock_processes(problem, o):
        rows.append("| %s | %s | %s | %s | %s |" % (name, signed(shift1, 2), signed(shift2, 2), rate(rate1), rate(rate2)))
    inside = o["internal_10ms"][0]
    secular = min(abs(r[-1]) for r in problem.model.raman_detunings(tones, probe, control))
    dominant = max(rates[d1.G1], key=rates[d1.G1].get)
    readme.update(shift_g1=signed(s["shift_g1_kHz"], 1), shift_g2=signed(s["shift_g2_kHz"], 1),
                  rate_g1=plain2(sum(rates[d1.G1].values())), dominant=dominant, rate_dominant=plain2(rates[d1.G1][dominant]),
                  outside=_fraction(max(1 - sum(inside[:2]) - inside[2], 1e-30)), secular="%.0f" % secular)
    # the two most populated ground sublevels outside the clock pair after 10 ms
    pops = sorted(((o["internal_10ms"][b][i], g) for g, b, i in problem.model.layout()), reverse=True)
    ket = lambda g: "|%d,%s⟩" % (g[0], ("%+d" % g[1]).replace("-", "−") if g[1] else "0")
    readme.update(outside_1=ket(pops[0][1]), outside_1_pop=_fraction(pops[0][0]), outside_2=ket(pops[1][1]), outside_2_pop=_fraction(pops[1][0]))
    ss = stationary_ground(results)
    if ss is not None:                                  # the populations outside the clock pair in the stationary state (Fig. N.4c)
        readme.update(outside_ss=_fraction(1 - ss[(1, -1)] - ss[(2, 1)]), outside_1_ss=_fraction(ss[pops[0][1]]),
                      settle="%g" % float("%.2g" % settle_ms(results)))
    blocks["processes"] = "\n".join(rows)
    vvalues.update(secular=readme["secular"])
    return blocks, readme, vblocks, vvalues


def _small(x):
    """a positive number below one: three decimals from 0.01, otherwise as 1.2 × 10⁻³, and 0 below 10⁻¹²"""
    return "0" if x < 1e-12 else "%.3f" % x if x >= 0.01 else sci(x, 1)


SEARCH_PRECISION = 1e-9   # 2|A|/S0 at a minimum found by core.spectrum.Fano.cancellation is resolved only to about this, in double precision
FANO_NUMBER = 5            # the number of the figure of the Fano profile at the optimum, to which that at high field refers (chapters 6 to 8)


def depth_text(x):
    """2|A|/S0 at the minimum of a Fano profile as the pages state it: an exact cancellation, which the search resolves only to its
    precision, is stated as zero within that precision, and not as the value the search stopped at"""
    return "zero within the precision of the search (below 10⁻⁹)" if x < SEARCH_PRECISION else _small(x)


def _section(name, alt, image, caption, text, short=None):
    """a generated section with a figure: without short, one block, the figure, its caption and its text; with the short caption of a split
    page, the blocks NAME, the figure and its short caption for README.md, and NAME_text, the figure, its caption and its text for a page of
    details/, with its images and links one folder further up"""
    if short is None:
        return "![%s](images/%s.png)\n\n%s\n\n%s" % (alt, image, caption, text)
    up = lambda s: s.replace("](../", "](../../")
    return {name: "![%s](images/%s.png)\n\n%s" % (alt, image, short),
            name + "_text": "![%s](../images/%s.png)\n\n%s\n\n%s" % (alt, image, up(caption), up(text))}


def _from_red(offset_kHz):
    """the offset of a narrow peak from the red sideband in words: 0.1 kHz below the red sideband, or on the red sideband when the offset
    rounds to zero at that precision"""
    if abs(offset_kHz) < 0.05:
        return "on the red sideband, within 0.05 kHz"
    return "%.1f kHz %s the red sideband" % (abs(offset_kHz), "below" if offset_kHz < 0 else "above")


def lowest_text(f):
    """the sentence on the lowest excitation rate of the Fano profile f, where the rate at the best cancellation of the amplitudes exceeds
    it by more than 10 percent, and nothing otherwise. S = -2 Im A <= 2|A|, and with the paths through F' = 1 (chapter 7 on) Im A is
    smallest where A has a real part, away from the minimum of |A|, where A is nearly imaginary"""
    from . import spectrum as SP
    c, low = f.cancellation(), f.lowest()
    at = f.spectrum([c["nu_kHz"] * SP.TWO_PI * 1e-3])[0] / f.S0
    if at <= 1.1 * low["S"] or c["depth"] < SEARCH_PRECISION:          # the same place, or an exact dark state (depth_text)
        return ""
    return " The rate S = −2 Im A is lowest at ν/2π = %s kHz, where it is %s S₀." % (signed(low["nu_kHz"], 1), _small(low["S"]))


def match_text(c):
    """the moduli and the phases of the two amplitudes at the best cancellation c of a Fano profile (Fano.cancellation): equal and
    opposite where both agree to the three digits the pages print, their ratio and their difference otherwise"""
    if abs(c["ratio"] - 1) < 5e-4 and abs(c["phase"] - 1) < 5e-4:
        return "the two amplitudes have equal moduli and opposite phases within 0.1 percent"
    return "the moduli are in the ratio %.3f and the phases %.3f π apart" % (c["ratio"], c["phase"])


def fano_block(f, chapter, number, image, second=None, split=False, second_line=None, like=None):
    """the generated section on the Fano profile (core.spectrum.Fano f) at the optimum: the figure of core.figures.fano_figure, its caption
    and the numbers it shows; with split, the two blocks fano and fano_text of a split page (_section). second_line, on a split page, names
    the line with which core.figures.fano_figure draws the spectrum of the second Lambda system (core.figures.SECOND), and the caption then
    says so (chapter 6). like is the number of a figure of the same chapter that draws a Fano profile in the same panels: the caption and
    the text then refer to it and do not explain the panels again (the optimum at high field)"""
    m = f.metrics()
    c = f.cancellation()
    _, _, names = f.poles()
    broad = names[:-1]
    several = len(broad) > 1
    if second is not None and split and second_line:
        second_caption = " In (e) the %s is the spectrum of the second Λ system, in units of its own S₀." % second_line
    else:
        second_caption = ("" if second is None else " In (e) the spectrum of the second Λ system is drawn in units of its own S₀." if split
                          else " The dash-dotted line is the spectrum of the second Λ system.")
    caption = ("*__Fig. %d.%d. The Fano profile of the dark state at the optimum, built from its resonances.__ (a) The modulus of the amplitude "
               "A_j(ν) = r_j/(ν − λ_j) of each dressed state (Eq. 2 of [`core/spectrum.py`](../../core/spectrum.py)) and of their sum A, against the offset ν of "
               "the probe. The unit is S₀/2, with S₀ = Ω_p²/Γ the peak rate of the probe transition alone (dotted). (b) Their phases, those of −A_j. (c, d) The "
               "shaded band of (a). (e) The spectrum S(ν) = −2 Im A(ν) there, with its values at the carrier and at the two sidebands. The red one cools and the "
               "blue one heats. The arrow marks the full width at half maximum of the narrow peak.%s*"
               % (chapter, number, second_caption))
    first = split and chapter > 1 and like is None                # the first Fano profile of a later chapter: its panels are those of chapter 1
    if first:
        caption = ("*__Fig. %d.%d. The Fano profile of the dark state at the optimum, built from its resonances.__ The panels are those of "
                   "[Fig. 1.%d](../01_three_level/README.md#fano-profile). Panels a to d give the modulus and the phase of each amplitude and of their sum. Panel e "
                   "gives the excitation spectrum in units of the peak rate S₀ of the probe transition alone.%s*" % (chapter, number, FANO_NUMBER + 1, second_caption))
    if like is not None:
        caption = ("*__Fig. %d.%d. The Fano profile of the dark state at the optimum, built from its resonances.__ The panels are those of "
                   "Fig. %d.%d.%s*" % (chapter, number, chapter, like, second_caption))
    explain = ("The broad resonance%s (mostly %s) %s the probe transition, shifted by the control. The narrow one (mostly %s) is the F = 2 "
               "sublevel of the Λ system, which the control mixes with the excited state. The probe drives all of them from the same "
               "ground state and back. Their amplitudes therefore add before the rate is taken, and the resonances form a Fano profile "
               "(a, b). Below the narrow resonance its amplitude and that of the broad one%s have nearly opposite phases (d). Where their "
               "moduli are equal they cancel (c), and the atom is dark. Above the narrow resonance its phase has turned by π. There the "
               "amplitudes add and the narrow peak appears. "
               % ("s" if several else "", " and ".join(broad), "are" if several else "is", names[-1], "s" if several else ""))
    if first:
        explain = ("The broad resonance%s (mostly %s) %s the probe transition, shifted by the control. The narrow one (mostly %s) is the F = 2 sublevel "
                   "that the control mixes with the excited state. Below the narrow resonance the amplitudes cancel and the atom is dark (c). Above it "
                   "they add and the narrow peak appears. "
                   % ("s" if several else "", " and ".join(broad), "are" if several else "is", names[-1]))
    if like is not None:
        explain = "The profile has the structure of that of Fig. %d.%d. " % (chapter, like)
    text = (explain + "The best cancellation lies at ν/2π = %s kHz. There %s, and 2|A|/S₀ falls to %s.%s\n\n"
            "The narrow peak lies at ν/2π = %s kHz, %s kHz from the red sideband at %s kHz. It is %.2f S₀ high and γ/2π = %.1f kHz wide "
            "(full width at half maximum), %s Γ, whereas the probe transition alone is S₀ high and Γ wide. The spectrum is %.2f S₀ at "
            "the red sideband, %s S₀ at the blue sideband, a ratio of %s, and %s S₀ at the carrier (e)."
            % (signed(c["nu_kHz"], 1), match_text(c), depth_text(c["depth"]), lowest_text(f),
               signed(m["peak_kHz"], 1), signed(m["peak_kHz"] - m["sideband_kHz"], 1), signed(m["sideband_kHz"], 1), m["height"],
               m["width_kHz"], _small(m["width_rel"]), m["red"], _small(m["blue"]), ratio_text(m["asymmetry"]), _small(m["carrier"])))
    if second is not None:
        m2 = second.metrics()
        names2 = second.poles()[2]
        # the excited sublevels through which the second Lambda system is driven: |2',+1>, and |1',+1> where its block holds it
        through2 = " and ".join(sorted({x for x in names2 if "′" in x}, reverse=True))
        text += (" The second Λ system, through %s, has its own Fano profile: its narrow peak lies at ν/2π = %s kHz, %s kHz from the "
                 "red sideband, %.2f S₀ high and %.1f kHz wide, with %.2f S₀ at the red sideband and %s S₀ at the blue sideband."
                 % (through2, signed(m2["peak_kHz"], 1), signed(m2["peak_kHz"] - m2["sideband_kHz"], 1), m2["height"], m2["width_kHz"],
                    m2["red"], _small(m2["blue"])))
    short = None
    if split:
        short = ("*__Fig. %d.%d. The Fano profile at the optimum.__ Moduli (a, c) and phases (b, d) of the dressed-state amplitudes and "
                 "their sum, and the excitation rate S(ν) %s(e), against the offset ν of the probe frequency from its value at the optimum. "
                 "The narrow peak lies %s, where S is %s times its value at the blue sideband.*"
                 % (chapter, number, "" if second is None else "of each Λ system ", _from_red(m["peak_kHz"] - m["sideband_kHz"]),
                    ratio_text(m["asymmetry"])))
        # the values of the spectrum that panel (e) writes are left to the figure: the text gives the offset, the width and the ratio of the narrow peak
        ratio = lambda q: "%s times more strongly than the blue one" % ratio_text(q["asymmetry"])
        lead = ("The narrow peak lies %s at %s kHz (e). It is γ/2π = %.1f kHz wide at half maximum, %s Γ, and excites the red sideband %s."
                % (_from_red(m["peak_kHz"] - m["sideband_kHz"]), signed(m["sideband_kHz"], 1), m["width_kHz"], _small(m["width_rel"]), ratio(m)))
        if second is not None:
            lead += (" The second Λ system is driven through %s. Its narrow peak lies %s, is %.1f kHz wide and excites the red sideband %s."
                     % (through2, _from_red(m2["peak_kHz"] - m2["sideband_kHz"]), m2["width_kHz"], ratio(m2)))
        text = text.split("\n\n")[0] + "\n\n" + lead
    return _section("fano", "Fano profile of the dark state at the optimum", image, caption, text, short)


def interference_block(f, second, weights, chapter, number, image, paths=False, zeeman_kHz=None, B_G=None, split=False):
    """the generated section on the two Lambda systems of the probe and the control (core.figures.interference_figure): the clock system f
    and the second one, translated by one unit of m, each as a Fano profile of its own; with paths, each through its two paths, through F' = 2
    and through F' = 1, which interfere. zeeman_kHz is the offset of the two-photon resonance of the second system from that of the clock
    pair at the field B_G of the optimum, from the energies of the sublevels; weights are the populations of the two systems after 10 ms.
    With split, the two blocks interference and interference_text of a split page (_section)"""
    from . import spectrum as SP
    kHz = SP.TWO_PI * 1e-3
    S0, sb = f.S0, f.sideband
    p1, p2 = weights
    at = [sb, -sb]
    (red1, blue1), (red2, blue2) = [g.spectrum(at) / S0 for g in (f, second)]
    share = lambda a, b: "%.0f" % (100 * p2 * b / (p1 * a + p2 * b))
    d1, d2 = f.cancellation(), second.cancellation()
    k1, k2 = f.peak(), second.peak()
    states = "the clock system |1,−1⟩–|2′,0⟩–|2,+1⟩ and the second system |1,0⟩–|2′,+1⟩–|2,+2⟩"
    if paths:
        caption = ("*__Fig. %d.%d. The two Λ systems of the probe and the control at the optimum, in the representation of Fano.__ The clock "
                   "system (vermilion) and the second one, moved by one unit of m (reddish purple). (a, b) The modulus of the amplitude of each system through "
                   "each excited sublevel and of their sum A(ν) (Eq. (1) of [`core/spectrum.py`](../../core/spectrum.py)), in units of S₀/2 of the clock system. "
                   "(c, d) Their phases. (e) The spectrum S(ν) = −2 Im A(ν) of each system, and their sum weighted by the populations p after 10 ms. (f) The "
                   "weighted rates pS/S₀ at the blue sideband, the carrier and the red sideband.*" % (chapter, number))
        r1 = f.ratios()
        g1, g2 = f.without_decay(), second.without_decay()
        alone = max(h.only(k).cancellation()["depth"] for h in (g1, g2) for k in range(len(h.b) - 1))
        first = ("The probe and the control drive two Λ systems, %s. Each reaches its excited state through F′ = 2 and through F′ = 1, and "
                 "the amplitudes of the two paths add before the rate is taken (a to d). The ratio of the probe to the control coupling has "
                 "opposite signs on the two paths, %s and %s for the clock system. No superposition of the two ground sublevels is therefore "
                 "dark on both. Without the decay of the F = 2 sublevel through the other tones, 2|A|/S₀ falls to %s for each path alone. With "
                 "both paths it falls at best to %s for the clock system and to %s for the second one."
                 % (states, signed(r1[0], 4), signed(r1[1], 4), depth_text(alone),
                    _small(g1.cancellation()["depth"]), _small(g2.cancellation()["depth"])))
    else:
        caption = ("*__Fig. %d.%d. The two Λ systems of the probe and the control at the optimum, in the representation of Fano.__ The clock "
                   "system (vermilion) and the second one, moved by one unit of m (reddish purple). (a, b) The modulus of the amplitude of the broad and the "
                   "narrow resonance of each system (Eq. 2 of [`core/spectrum.py`](../../core/spectrum.py)) and of their sum A(ν), in units of S₀/2 of the clock "
                   "system. (c, d) Their phases. (e) The spectrum S(ν) = −2 Im A(ν) of each system, and their sum weighted by the populations p after 10 ms. (f) The "
                   "weighted rates pS/S₀ at the blue sideband, the carrier and the red sideband.*" % (chapter, number))
        offset = d2["nu_kHz"] - d1["nu_kHz"]
        first = ("The probe and the control drive two Λ systems, %s. Each has a Fano profile of its own. The amplitudes of its broad and its "
                 "narrow resonance cancel at its two-photon resonance, at ν/2π = %s kHz for the clock system and at %s kHz for the second one "
                 "(a to d). Of the difference of %.0f kHz the Zeeman shifts at B = %s mG give %.0f kHz, and the light shifts by the other tones "
                 "give %.0f kHz."
                 % (states, signed(d1["nu_kHz"], 1), signed(d2["nu_kHz"], 1), offset, signed(1e3 * B_G, 0), zeeman_kHz, offset - zeeman_kHz))
    second_par = ("The narrow peaks lie at %s kHz and at %s kHz, within %.1f kHz of the red sideband at %s kHz (e). The probe leg of the second "
                  "system has the dipole factor 1/4, against 1/12 for the clock system, so that each of its atoms is excited on the red sideband "
                  "%s times as fast."
                  % (signed(k1[0] / kHz, 1), signed(k2[0] / kHz, 1), max(abs(k1[0] - sb), abs(k2[0] - sb)) / kHz, signed(sb / kHz, 1),
                     factor(red2 / red1)))
    third = ("The two systems do not interfere, since their ground sublevels differ in m_F by an odd number ([Sect. T.20](%s)). An atom is in "
             "one system or in the other. The rates add with the populations of the systems after 10 ms as weights, %.2f and %.2f (f). The "
             "second system gives %s percent of the weighted rate on the red sideband, which cools. On the blue sideband, which heats, it "
             "gives %s percent."
             % ("../../theory/magnetic_field.md#t20-the-second-λ-system", p1, p2, share(red1, red2), share(blue1, blue2)))
    short = None
    if split:
        caption = caption.replace("(reddish purple)", "(purple)")        # the name of the color in the level scheme and its caption
        parts = "through F′ = 2, through F′ = 1" if paths else "of the broad and the narrow resonance"
        short = ("*__Fig. %d.%d. The two Λ systems at the optimum.__ The clock (vermilion) and the second (purple) Λ system: moduli (a, b) "
                 "and phases (c, d) of the amplitudes %s and of their sum, excitation rates (e), and rates weighted by the populations of the systems (f). %s*"
                 % (chapter, number, parts, "The path through F′ = 1 leaves neither system an exact dark state." if paths else
                    "Both narrow peaks lie within %.1f kHz of the red sideband." % (max(abs(k1[0] - sb), abs(k2[0] - sb)) / kHz)))
    return _section("interference", "The two Λ systems", image, caption, "%s\n\n%s\n\n%s" % (first, second_par, third), short)


def searched_fields(most_G):
    """the lowest and the highest <n> of an atom at rest on the D1 line between 1 G and most_G, over that at the best field, with the settings optimized at every field (chapter 11), as numbers of the pages"""
    path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "chapters", "11_d2_line", "results", "sweep.json")
    with open(path, encoding="utf-8") as f:
        rows = {r["B_G"]: r["n_10ms"] for r in json.load(f)["lines"]["D1"]}
    far = [n / min(rows.values()) for B, n in rows.items() if 1.0 <= abs(B) <= most_G]
    return "%.0f" % min(far), "%.0f" % max(far)


def field_block(field, f, clock_field_G, chapter, number, image, split=False, table=True, f2=None):
    """the generated section on the magnetic field: the figure of core.figures.field_figure, its caption and the numbers it shows, with the
    width of the narrow resonance from the Fano profile f; with split, the two blocks field and field_text of a split page (_section). Without
    table, the averages over the field noise are left to the panel of the figure that draws them, and the text quotes the ratios it needs
    (noise_summary). With the Fano profile f2 of the second Lambda system, the field scale is its width: the scans re-tune the tones to
    the clock pair at each field, so that the field moves the second system alone against the red sideband (Table T.7 of the theory)"""
    import numpy as np
    from . import structure
    from . import manifold
    from .figures import axial_scan
    B0 = field["B_opt_G"]
    a = axial_scan(field)
    near = [(b - B0, n) for b, n in a if abs(b - B0) <= 0.25 + 1e-9]
    n0 = float(np.interp(0.0, [d for d, _ in near], [n for _, n in near]))
    far = [r["n_10ms"] for r in field["wide"] if np.isfinite(r["n_10ms"]) and abs(r["B_G"]) >= 1.0]
    top = max(((b, n) for b, n in a), key=lambda p: p[1])
    # the slope of the two-photon detuning of the second Lambda system against that of the clock one, from the diagonalization
    E = lambda B, g: structure.eigenstates("5S1/2", B, 0.0)[0][structure.STATES.index(g)]
    second = lambda B: (E(B, (2, 2)) - E(B, (1, 0))) - (E(B, (2, 1)) - E(B, (1, -1)))
    slope = (second(0.01) - second(-0.01)) / 0.02
    width = f.metrics()["width_kHz"]

    def change(sign, factor):
        side = sorted(((abs(d), n) for d, n in near if d * sign > 0), key=lambda p: p[0])
        hit = next((d for d, n in side if n >= factor * n0), None)
        return None if hit is None else 1e3 * hit

    def within(factor):
        """the offsets of the field at which <n> reaches factor times its value at the optimum: each side, or beyond the finest scans, which reach 250 mG"""
        cell = lambda s_, v: ("%+.0f mG" % (s_ * v)).replace("-", "−") if v is not None else "beyond %s250 mG" % ("−" if s_ < 0 else "+")
        return "%s and %s" % (cell(-1, change(-1, factor)), cell(1, change(1, factor)))
    # the entries across the axis, shown only when computed with the coherent model of a tilted field (tilt_coherent); without them the
    # noise averages along the axis are panel (c)
    tilt = tilt_coherent(field)
    transverse = {r["B_t_mG"]: r["n_10ms"] for r in field["transverse"]}
    noise_panel = "d" if tilt else "c"
    steps = {name: (half, step) for name, half, step in manifold.FIELD_SCANS}
    # the wide axial scan and the transverse scan: their values, or on a split page, which shows the figure on its README.md, their ratios
    # to <n> at the optimum
    wide = ("⟨n⟩ after 10 ms lies between %s and %s for 1 G ≤ |B| ≤ %g G, and is largest, %s, at B = %s G (Fig. %d.%da)."
            % (sci(min(far)), sci(max(far)), steps["wide"][0], sci(top[1]), signed(top[0], 2), chapter, number))
    tilted = ("at B_t = 1, 10 and 50 mG, ⟨n⟩ after 10 ms is %s, %s and %s" % (nval(transverse[1.0]), nval(transverse[10.0]), nval(transverse[50.0]))
              if tilt else None)
    if split:
        wide = ("⟨n⟩ after 10 ms for 1 G ≤ |B| ≤ %g G is %s to %s times its value at the optimum field (Fig. %d.%da), with the other settings held. With the settings optimized at each field it is %s to %s times "
                "([chapter 11](../11_d2_line/README.md#the-magnetic-field))." % (steps["wide"][0], factor(min(far) / n0), factor(max(far) / n0), chapter, number, *searched_fields(steps["wide"][0])))
        tilted = ("a transverse field of 10 mG raises ⟨n⟩ after 10 ms by %s percent, and one of 50 mG by a factor of %s"
                  % (_percent(100 * (transverse[10.0] / n0 - 1)), factor(transverse[50.0] / n0)) if tilt else None)
    caption = ("*__Fig. %d.%d. Cooling against the magnetic field.__ ⟨n⟩ after 10 ms from %s at the settings "
               "of the optimum. (a) Along the fiber axis over ±%g G. The dotted line marks the clock field of chapter 5, +%.3f G, and the star the optimum. (b) Within "
               "±%g mG of the optimum. %s*"
               % (chapter, number, temperature("default"), steps["wide"][0], clock_field_G, 1e3 * steps["finest"][0],
                  "(c) Against a transverse field. (d) Averaged over a quasi-static Gaussian field noise along the axis (filled) or isotropic (open), "
                  "against its rms in each component. The dotted lines are ⟨n⟩ without the transverse field and without noise." + (
                      " The dashed line is the average at the other optimum, B = %s G." % signed(field["noise"]["other"]["B_G"], 1)
                      if "other" in field["noise"] else "") if tilt else
                  "(c) Averaged over a quasi-static Gaussian field noise along the axis, against its rms. The dotted line is ⟨n⟩ without "
                  "noise."))
    peak = "excitation spectrum"
    if f2 is not None:
        width, peak = f2.metrics()["width_kHz"], "second Λ system"
    text = ("The field moves the two-photon resonance of the second Λ system against that of the clock pair by %.2f MHz/G, and the narrow peak "
            "of the %s is γ/2π = %.1f kHz wide. The cooling therefore changes on the field scale\n\n```math\n"
            "\\frac{\\gamma/2\\pi}{%.2f\\ \\mathrm{MHz/G}} \\approx %.0f\\ \\mathrm{mG}.\n```\n\n⟨n⟩ reaches 1.1 times its "
            "value at offsets of %s from the optimum, and twice its value at %s (b). %s Along these scans every other setting is referred to "
            "the shifted transitions, so the tones follow the field.%s\n\n"
            "The averages of panel (%s) hold for noise slower than the 10 ms of cooling. An unshielded laboratory typically shows 1 to 10 mG at "
            "the line frequency, and a magnetic shield with active stabilization 0.1 mG or less. %s"
            % (abs(slope), peak, width, abs(slope), abs(width / slope), within(1.1), within(2), wide,
               ("\n\nA transverse field tilts the quantization axis. Each beam then also drives π transitions and those of the opposite σ out of "
                "the dark state (c). %s." % (tilted[0].upper() + tilted[1:]))
               if tilt else "", noise_panel,
               ("The table gives ⟨n⟩ after 10 ms averaged over the noise, with its ratio to the value at the exact field%s."
                % (", and the same averages at the other optimum of the search, B = %s G" % signed(field["noise"]["other"]["B_G"], 3)
                   if "other" in field["noise"] else "")) if table else noise_summary(field, n0, noise_panel)))
    other = "other" in field["noise"]
    if tilt:
        lines = ["| rms of the noise (mG) | axial | ratio | isotropic | ratio |" + (" other optimum, axial | other optimum, isotropic |"
                                                                                 if other else ""),
                 "|" + "---|" * (7 if other else 5)]
    else:
        lines = ["| rms of the noise along the axis (mG) | ⟨n⟩ after 10 ms | ratio |" + (" other optimum |" if other else ""),
                 "|" + "---|" * (4 if other else 3)]
    for k, r in enumerate(field["noise"]["optimum"]["averages"]):
        cells = ["%g" % r["sigma_mG"], nval(r["axial"]), "%.2f" % (r["axial"] / n0)]
        cells += [nval(r["isotropic"]), "%.2f" % (r["isotropic"] / n0)] if tilt else []
        if other:
            q = field["noise"]["other"]["averages"][k]
            cells += [nval(q["axial"]), nval(q["isotropic"])] if tilt else [nval(q["axial"])]
        lines.append("| " + " | ".join(cells) + " |")
    if table:
        text += "\n\n" + "\n".join(lines)
    fixed = field.get("fixed")
    if fixed:
        held = held_difference(field)
        n_rev = fixed["reversed"]["n_10ms"]
        # the condition of every number below comes first: the tones follow the field, as a recalibrated experiment would
        along = " Along these scans every other setting is referred to the shifted transitions, so the tones follow the field."
        assert along in text
        text = ("Every scan re-tunes the four tones at each field, as an experiment recalibrated at each field would. The dash-dotted curves "
                "hold them at their frequencies. " + text.replace(along, ""))
        text += ("\n\nWith the tones held, ⟨n⟩ after 10 ms differs by at most %s percent within ±%g mG of the optimum%s. The averages over the "
                 "noise change by at most %s percent. With the field reversed to B = %s G as well, ⟨n⟩ after 10 ms is %s times that at the "
                 "optimum. The two-photon resonance of the second Λ system then lies on the other side of that of the clock pair "
                 "([Design choices](../../docs/DESIGN.md#sign-of-the-field))."
                 % (_percent(held["scan"]), 1e3 * steps["finest"][0],
                    ", and by up to %s percent in a transverse field of %g mG" % (_percent(held["transverse"]), max(manifold.TRANSVERSE_MG)) if tilt else "",
                    _percent(max(held["noise"], held["noise_beyond"])), signed(fixed["reversed"]["B_G"], 3), factor(n_rev / n0)))
    short = None
    if split:
        rise = [("%+.0f mG" % (s_ * v)).replace("-", "−") for s_, v in ((-1, change(-1, 1.1)), (1, change(1, 1.1))) if v is not None]
        what = ("⟨n⟩ rises by 10 percent at %s from the optimum" % " and ".join(rise) if rise else
                "⟨n⟩ stays within 10 percent of its value within ±250 mG of the optimum")
        noise = [q for q in field["noise"]["optimum"]["averages"] if q["sigma_mG"] == HELD_NOISE_MG]
        if noise:
            what += (", and by a factor of %.2f under an isotropic noise of %g mG rms" % (noise[0]["isotropic"] / n0, HELD_NOISE_MG) if tilt else
                     ", and by a factor of %.2f under an axial noise of %g mG rms" % (noise[0]["axial"] / n0, HELD_NOISE_MG))
        short = ("*__Fig. %d.%d. Cooling against the magnetic field.__ ⟨n⟩ after 10 ms against the axial field B (a, b) and a transverse "
                 "field B_t (c), and averaged over a quasi-static field noise, against its rms (d). %s.*" % (chapter, number, what) if tilt else
                 "*__Fig. %d.%d. Cooling against the magnetic field.__ ⟨n⟩ after 10 ms against the axial field B (a, b), and averaged over a "
                 "quasi-static axial field noise, "
                 "against its rms (c). %s.*" % (chapter, number, what))
    return _section("field", "Cooling against the magnetic field", image, caption, text, short)


NOISE_CLOSE = 0.05        # the averages over the field noise that noise_summary counts as close to <n> at the exact field: within 5 percent


def refine_values(results):
    """the field and the two-photon detuning of the optimum refined to the tolerances of core.manifold.run_refine_field
    (refined_field.json), for the validation page: the stored and the refined values and the change of <n> after 10 ms"""
    from . import optimize as O
    r = O.load(results, "refined_field.json")
    st, rf = r["stored"], r["refined"]
    change = 100 * (rf["n_10ms"] / st["n_10ms_now"] - 1)
    return dict(refine_B_tol="%g" % (1e3 * r["tolerances"]["6"]), refine_d_tol="%g" % r["tolerances"]["3"],
                refine_B0=field_text(st["x"][6]), refine_d0=signed(st["x"][3], 2), refine_B="%+.1f mG" % (1e3 * rf["B_G"]),
                refine_d=signed(rf["delta_eff_kHz"], 2), refine_change="%.1f" % abs(change), refine_sign="lowers" if change < 0 else "raises",
                refine_evals="%d" % r["info"]["evaluations"])


def noise_summary(field, n0, panel):
    """the averages over the field noise at the optimum in words, for a page that shows them in a panel of the field figure without a table:
    the largest rms up to which they lie within NOISE_CLOSE of <n> at the exact field n0, and their ratios to n0 at every larger rms"""
    rows = field["noise"]["optimum"]["averages"]
    kinds = ("axial", "isotropic") if tilt_coherent(field) else ("axial",)
    worst = lambda r: max(r[k] / n0 - 1 for k in kinds)
    close = [r for r in rows if worst(r) <= NOISE_CLOSE and all(worst(q) <= NOISE_CLOSE for q in rows if q["sigma_mG"] < r["sigma_mG"])]
    far = [r for r in rows if r not in close]
    text = ""
    if close:
        text = ("Up to %g mG rms the averages lie within %s percent of ⟨n⟩ at the exact field. "
                % (close[-1]["sigma_mG"], up(100 * max(max(worst(r), 0.0) for r in close), 0)))
    if far:
        say = lambda r: ("%s times for a noise of %g mG rms along the axis and %s times for an isotropic one" % (factor(r["axial"] / n0), r["sigma_mG"], factor(r["isotropic"] / n0))
                         if len(kinds) == 2 else "%s times at %g mG rms" % (factor(r["axial"] / n0), r["sigma_mG"]))
        text += " ".join("The average rises %s%s." % (say(r), " (%s)" % panel if r is far[0] else "") for r in far)
    return text.strip()


def _percent(x):
    """a relative difference in percent: one decimal below 10, none above"""
    return "%.1f" % x if x < 10 else "%.0f" % x


HELD_NOISE_MG = 10.0       # the noise averages compared between the two protocols: up to this rms, where <n> has not yet doubled


def held_difference(field, sigma_max=HELD_NOISE_MG):
    """the largest relative difference (percent) of <n> after 10 ms with the tones held at their frequencies at the optimum from its value with
    the tones re-tuned at each field (core.manifold.run_field_fixed and run_field): along the finest axial scan, against the transverse field,
    and in the averages over the field noise up to the rms sigma_max (mG), and beyond it ("noise_beyond")"""
    fixed = field["fixed"]

    def worst(a, b):
        a, b = np.array(a, float), np.array(b, float)
        ok = np.isfinite(a) & np.isfinite(b)
        return 100 * float(np.max(np.abs(a[ok] / b[ok] - 1)))
    avg = field["noise"]["optimum"]["averages"]
    tilt = tilt_coherent(field)
    kinds = ("axial", "isotropic") if tilt else ("axial",)
    pairs = lambda keep: ([q[k] for q in fixed["averages"] if keep(q["sigma_mG"]) for k in kinds],
                          [q[k] for q in avg if keep(q["sigma_mG"]) for k in kinds])
    beyond = pairs(lambda sg: sg > sigma_max)
    out = dict(scan=worst([q["n_10ms"] for q in fixed["finest"]], [q["n_10ms"] for q in field["finest"]]),
               noise=worst(*pairs(lambda sg: sg <= sigma_max)), noise_beyond=worst(*beyond) if beyond[0] else 0.0)
    if tilt:
        out["transverse"] = worst([q["n_10ms"] for q in fixed["transverse"]], [q["n_10ms"] for q in field["transverse"]])
    return out


def _down_crossing(x, y):
    """the first x at which y falls from positive to zero or below, by linear interpolation, or None"""
    for i in range(len(y) - 1):
        if y[i] > 0 >= y[i + 1]:
            return x[i] + (x[i + 1] - x[i]) * y[i] / (y[i] - y[i + 1])
    return None


def _offset(eps_kHz):
    """the offset of the narrow resonance from the red sideband in words: '17 kHz below'"""
    return "%.0f kHz %s" % (abs(eps_kHz), "above" if eps_kHz > 0 else "below")


# the optimum at high field (chapters 6 and 7) ---------------------------------------------------------------------------------------
# the sublevels into which |2',0> decays out of the clock pair, with the tone that empties each and the excited hyperfine level it reaches
LEAKS = (("probe", (1, 1), 2), ("probe", (1, 0), 2), ("control", (2, -1), 2), ("control", (2, 0), 2))
HIGH_MEANING = "the transitions out of the sublevels that leak from the clock pair, which the field brings near the tones"
LEAKS_ANCHOR = "../../theory/d1_line.md#t18-leaks-out-of-the-clock-pair-and-repumpers"
HIGH_FIELD_ANCHOR = "../../theory/magnetic_field.md#t23-the-optimum-at-high-field"


def high_annotations():
    """the red marks of the level scheme at the optimum at high field (core.level_scheme, rule 21): the transitions out of the leak sublevels"""
    from . import level_scheme as LS
    return (LS.Annotation("the tones empty the leak sublevels", arrows=LEAKS),)


def second_detuning(model):
    """the two-photon detuning (MHz) of the probe and the control on the second Lambda system relative to the clock one, at the field of
    the model"""
    Eg = lambda g: model.S.Eg[model.S.g[g]]
    return (Eg((2, 2)) - Eg((1, 0))) - (Eg((2, 1)) - Eg((1, -1)))


def leak_detunings(problem, s):
    """the detunings (MHz) of the transitions of LEAKS, and of the clock transitions, from the tones at the settings s, as the transition
    table of the scheme gives them (transitions_block)"""
    import matplotlib.pyplot as plt
    from . import figures, level_scheme as LS
    _, dr = figures.scheme_drawing(problem, s, None, table_apart=True)
    rows = LS.transition_rows(dr)
    plt.close("all")
    ket = lambda F, m, e="": "|%d%s,%s⟩" % (F, e, ("%+d" % m).replace("+0", "0").replace("-", "−"))
    out = {}
    for tone, (F, m), Fe in LEAKS + (("probe", (1, -1), 2), ("control", (2, 1), 2)):
        me = m + (1 if tone == "probe" else -1)
        name = "%s→%s" % (ket(F, m), ket(Fe, me, "′"))
        out[(tone, F, m)] = next(r[5] for r in rows if r[0].name == tone and r[2] == name)
    return out


def two_optima(problem, results):
    """the optimum near zero field (optimum.json) and the optimum at high field (optimum_highfield.json, core.manifold.run_highfield_curves),
    each with the populations of the ground sublevels against time (ground_t, rows in the order of core.structure.STATES)"""
    from . import optimize as O, manifold as MF, structure
    low, high = O.load(results, "optimum.json"), O.load(results, "optimum_highfield.json")
    low = dict(low, times_us=high["times_us"], n_t=high["near_zero"]["n_t"])
    for o, internal in ((low, high["near_zero"]["internal_t"]), (high, high["internal_t"])):
        problem.settings(np.array(o["refinement"]["x"]))
        o["ground_t"] = [[MF.ground_populations(problem.model, groups)[g] for g in structure.STATES] for groups in internal]
    return low, high


def _crossing(x, y, level, side):
    """the change of x from its value at the minimum of y at which y first reaches level on the given side (+1 or -1), interpolated linearly,
    or None when y stays below it"""
    x, y = np.asarray(x, float), np.asarray(y, float)
    k = int(np.argmin(y))
    idx = range(k, len(x)) if side > 0 else range(k, -1, -1)
    prev = k
    for i in idx:
        if y[i] >= level:
            return float(np.interp(level, [y[prev], y[i]], [x[prev], x[i]]) - x[k]) if y[i] != y[prev] else float(x[i] - x[k])
        prev = i
    return None


def _range_text(lo, hi, unit, digits=1):
    """a tolerance on both sides in words: −a/+b unit, or ±a unit when the two agree at the precision, or beyond the scanned range"""
    if lo is None or hi is None:
        return None
    a, b = "%.*f" % (digits, abs(lo)), "%.*f" % (digits, abs(hi))
    return "±%s %s" % (a, unit) if a == b else "−%s/+%s %s" % (a, b, unit)


def highfield_block(problem, results, chapter, numbers, names, start_label):
    """the section on the optimum at high field: why the field has two optima, for a reader new to the subject, the table of the two optima
    (Table chapter.numbers["table"]), the level scheme at high field with the populations after 10 ms and the Rabi frequencies and
    detunings of its transitions, the comparison of the two optima (core.figures.two_optima_figure), the Fano profile and the light shifts
    and scattering of the clock states at high field, each figure as Fig. chapter.numbers[key] in images/names[key]. start_label names
    where the search at high field began. The figures and their text are one block, highfield"""
    from . import optimize as O, constants as K, spectrum as SP
    low, high = two_optima(problem, results)
    sweep = O.load(results, "field_sweep.json")
    s_low, s_high = low["settings"], high["settings"]
    x_high = np.array(high["refinement"]["x"])
    settings = problem.settings(x_high)
    D = leak_detunings(problem, settings)
    leaks = [D[("probe", 1, 1)], D[("probe", 1, 0)], D[("control", 2, -1)], D[("control", 2, 0)]]
    Bs = list(sweep["fields_G"])
    one = Bs.index(1.0)
    n1 = {k: sweep["curves"][k][one] for k in ("low", "high")}
    from .figures import leak_populations
    lp = {k: leak_populations(o["ground_t"]) for k, o in (("low", low), ("high", high))}
    t_ms = np.array(high["times_us"]) * 1e-3
    fig = lambda key: "Fig. %d.%d" % (chapter, numbers[key])
    pct = lambda x: "%s percent" % ("%.0f" % (100 * x) if x >= 0.095 else "%.1f" % (100 * x) if x >= 0.0095 else "%.2f" % (100 * x))
    muB = K.MU_B_MHZ_PER_G * abs(s_high["B_G"])
    second = abs(second_detuning(problem.model))
    # the tolerances of the two optima: a common change of the powers and of delta_eff that raises <n> after 10 ms by 10 percent
    tol = {}
    for k, o in (("low", low), ("high", high)):
        for scan in ("scan_power", "scan_delta"):
            x = [q["value"] for q in o[scan]]
            y = [q["n_10ms"] / o["n_10ms"] for q in o[scan]]
            tol[(k, scan)] = _range_text(_crossing(x, y, 1.1, -1), _crossing(x, y, 1.1, +1), "percent" if scan == "scan_power" else "kHz")
    paths = numbers.get("fano_section", "#fano-profile-and-the-two-λ-systems")
    # where the minimum lies: near mu_B B = hbar Delta the probe stands midway between the transitions out of |1,0> and |1,+1>
    # (Sect. T.23); farther from it, the tones meet the transitions out of the leak sublevels that lie nearest to them
    ratio = muB / s_high["Delta_MHz"]
    if abs(ratio - 1.0) < 0.1:
        match = "matches"
        minimum = ("The minimum lies near μ_B B = ħΔ, where the probe lies midway between the transitions out of |1,0⟩ and |1,+1⟩ and "
                   "empties both quickly ([Sect. T.23](%s))." % HIGH_FIELD_ANCHOR)
    else:
        match = "is %.2f times" % ratio
        near = sorted((("probe", 1, 1), ("probe", 1, 0), ("control", 2, -1), ("control", 2, 0)), key=lambda q: abs(D[q]))[:2]
        det = lambda q: ("%+.1f MHz" % D[q]).replace("-", "−")
        state = lambda q: "|%d,%s⟩" % (q[1], ("%+d" % q[2]).replace("+0", "0").replace("-", "−"))
        minimum = ("The %s lies %s from the transition out of %s and the %s %s from that out of %s, both within the natural width "
                   "Γ/2π = %.2f MHz, and empty these sublevels on resonance ([Sect. T.23](%s))."
                   % ( near[0][0], det(near[0]), state(near[0]), near[1][0], det(near[1]), state(near[1]),
                      high["Gamma_MHz"], HIGH_FIELD_ANCHOR))
    p1 = ("The two optima differ in the return of the atoms that leave the clock pair. Two times in three |2′,0⟩ decays out of this pair, into "
          "|1,0⟩, |1,+1⟩ or |2,−1⟩ ([Sect. T.18](%s)). At %s the narrow resonance of the second Λ system lies near that of the clock system "
          "([%s](%s)). The atoms in |1,0⟩ are cooled where they are.\n\n"
          "At %s the Zeeman energy %s the detuning of the probe and the control,\n\n```math\n\\mu_B B/h = %.1f\\ \\mathrm{MHz}, \\qquad "
          "\\Delta/2\\pi = %.1f\\ \\mathrm{MHz}.\n```\n\nThe tones then lie "
          "%.0f to %.0f MHz from the transitions out of the leak sublevels and %.1f MHz from those of the clock pair. The cooling light itself "
          "thus returns the leaked atoms. %s At 1 G neither mechanism acts, and with the other settings held ⟨n⟩ is %s to %s times its value at the two optima (%sa, b)."
          % (LEAKS_ANCHOR, field_text(s_low["B_G"]), numbers.get("fano_title", "Fano profile and the two Λ systems"), paths,
             field_text(s_high["B_G"]), match, muB, s_high["Delta_MHz"],
             min(abs(x) for x in leaks), max(abs(x) for x in leaks), D[("probe", 1, -1)], minimum,
             *sorted((factor(n1["low"] / low["n_10ms"]), factor(n1["high"] / high["n_10ms"])), key=float), fig("cooling")))
    p2 = ("The search %s converges at B = %s, with ⟨n⟩ after 10 ms = %s (Table %d.%d). "
          "This value is %s times that of the optimum near zero field, and %s of the atoms are in the axial ground level. The control is "
          "detuned by Δ/2π = %.1f MHz, against %.1f MHz near zero field."
          % (start_label.rstrip(","), field_text(s_high["B_G"]), nval(high["n_10ms"]), chapter, numbers["table"],
             factor(high["n_10ms"] / low["n_10ms"]), ground(high["P0_10ms"]), s_high["Delta_MHz"], s_low["Delta_MHz"]))
    rows = [("field B", field_text(s_low["B_G"]), field_text(s_high["B_G"])),
            ("⟨n⟩ after 10 ms", nval(low["n_10ms"]), nval(high["n_10ms"])),
            ("⟨n⟩ in the stationary state", nval(low["n_ss"]), nval(high["n_ss"])),
            ("atoms in the axial ground level after 10 ms", ground(low["P0_10ms"]), ground(high["P0_10ms"])),
            ("atoms outside the clock pair after 10 ms", pct(lp["low"]["outside"][-1]), pct(lp["high"]["outside"][-1])),
            ("detuning of the control Δ/2π", "%.1f MHz" % s_low["Delta_MHz"], "%.1f MHz" % s_high["Delta_MHz"]),
            ("probe ratio Ω_p/Ω_c", ratio3(s_low["ratio"]), ratio3(s_high["ratio"])),
            ("control and probe: Ω_c/2π, Ω_p/2π", "%.2f MHz, %.3f MHz" % (s_low["Omega_c_MHz"], s_low["Omega_p_MHz"]),
             "%.2f MHz, %.3f MHz" % (s_high["Omega_c_MHz"], s_high["Omega_p_MHz"])),
            ("two-photon detuning of the tones δ/2π", "%s kHz" % signed(s_low["delta_kHz"], 1), "%s kHz" % signed(s_high["delta_kHz"], 1)),
            ("EOM: frequency f_EOM, index β", "%.0f MHz, %.3f" % (s_low["eom_MHz"], s_low["beta"]), "%.0f MHz, %.3f" % (s_high["eom_MHz"], s_high["beta"])),
            ("frequency shift f_A of the AOM, its drive frequency \\|f_A\\|/2", "%s MHz, %.0f MHz" % (signed(s_low["aom_MHz"], 0), abs(s_low["aom_MHz"]) / 2),
             "%s MHz, %.0f MHz" % (signed(s_high["aom_MHz"], 0), abs(s_high["aom_MHz"]) / 2)),
            ("back-reflection R", "%.2f" % s_low["R"], "%.2f" % s_high["R"]),
            ("forward power at the atoms", "%.3f µW" % s_low["P_forward_uW"], "%.3f µW" % s_high["P_forward_uW"]),
            ("common change of the powers that raises ⟨n⟩ after 10 ms by 10 percent", tol[("low", "scan_power")] or "beyond ±8 percent",
             tol[("high", "scan_power")] or "beyond ±8 percent"),
            ("change of δ_eff that raises ⟨n⟩ after 10 ms by 10 percent", tol[("low", "scan_delta")] or "beyond ±12 kHz",
             tol[("high", "scan_delta")] or "beyond ±12 kHz")]
    table = folded("The two optima in numbers (Table %d.%d)" % (chapter, numbers["table"]), "\n".join(["| | near zero field | at high field |", "|---|---|---|"] + [
        "| %s | %s | %s |" % r for r in rows]) + "\n\n*Table %d.%d. The optimum near zero field and the optimum at high field for the initial temperature of %s (radial/axial), "
        "with every atom initially in |F = 1, m_F = −1⟩.*" % (chapter, numbers["table"], temperature("default")))
    scheme = ("![The level scheme at the optimum at high field](images/%s.png)\n\n*__%s. The level scheme at the optimum at high field.__ At "
              "B = %s, drawn as Fig. %d.1 with the population of each sublevel after 10 ms. Red marks the transitions out of the sublevels "
              "into which the atoms leak. The Zeeman shifts bring these transitions within %.0f to %.0f MHz of the tones, against %.1f MHz "
              "for the transitions of the clock pair.*"
              % (names["scheme"], fig("scheme"), field_text(s_high["B_G"]), chapter, min(abs(x) for x in leaks), max(abs(x) for x in leaks),
                 D[("probe", 1, -1)]))
    p3 = ("At %s the Zeeman shifts are %.0f MHz per unit of m in the ground state (μ_B B/2h) and %.0f MHz in F′ = 2 (μ_B B/6h, %s). The probe "
          "lies %s MHz from |1,+1⟩ → |2′,+2⟩ and %s MHz from |1,0⟩ → |2′,+1⟩. The control lies %s MHz from |2,−1⟩ → |2′,−2⟩ and %s MHz from "
          "|2,0⟩ → |2′,−1⟩. The second Λ system lies %.0f MHz from its two-photon resonance and no longer cools."
          % (field_text(s_high["B_G"]), muB / 2, muB / 6, fig("scheme"), signed(leaks[0], 1), signed(leaks[1], 1), signed(leaks[2], 1),
             signed(leaks[3], 1), second))
    # how fast the atoms that leak come back: the largest population of each leak sublevel and when, at each optimum
    peak = {k: {leak: (float(np.nanmax(lp[k][leak])), float(t_ms[int(np.nanargmax(lp[k][leak]))])) for leak in ("1,0", "1,+1", "2,-1")}
            for k in ("low", "high")}
    cooling = ("![Low-field and high-field operating points](images/%s.png)\n\n*__%s. The two optima of the field.__ (a, b) ⟨n⟩ and the population "
               "outside the clock pair after 10 ms against the axial field, with every other setting of the optimum near zero field (solid) or "
               "at high field (dashed) held. The stars mark the two optima. (c) ⟨n⟩ against time at each optimum, and its stationary value "
               "(dotted). (d) The populations of the leak sublevels |1,0⟩, |1,+1⟩ and |2,−1⟩ against time. (e, f) ⟨n⟩ after 10 ms relative to "
               "its value at each optimum, against a common change of the powers of the control and the probe and against δ_eff. The gray line "
               "marks a rise by 10 percent.*" % (names["cooling"], fig("cooling")))
    at1 = {k: float(np.exp(np.interp(np.log(1000.0), np.log(o["times_us"]), np.log(o["n_t"])))) for k, o in (("low", low), ("high", high))}
    p4 = ("Near zero field |1,0⟩ holds up to %s of the atoms after %s ms and still %s after 10 ms (%sd). At high field it holds up to %s after "
          "%s ms and %s after 10 ms, and |1,+1⟩ and |2,−1⟩ stay below %s and %s. After 1 ms ⟨n⟩ is %s at high field and %s near zero field (%sc)."
          % (pct(peak["low"]["1,0"][0]), "%.2g" % peak["low"]["1,0"][1], pct(lp["low"]["1,0"][-1]), fig("cooling"), pct(peak["high"]["1,0"][0]),
             "%.2g" % peak["high"]["1,0"][1], pct(lp["high"]["1,0"][-1]),
             pct(peak["high"]["1,+1"][0]), pct(peak["high"]["2,-1"][0]), nval(at1["high"]), nval(at1["low"]), fig("cooling")))
    # the field at high field: its tolerance with the tones held (results/highfield.json), its noise (results/field.json) and its sign
    p_field = []
    hf_path = os.path.join(results, "highfield.json")
    if os.path.exists(hf_path):
        hf = O.load(results, "highfield.json")
        ax = hf["axial"]
        x, y = [q["dB_G"] for q in ax], [q["n_10ms"] / hf["n_10ms"] for q in ax]
        span = _range_text(_crossing(x, y, 1.1, -1), _crossing(x, y, 1.1, +1), "G", 2)
        ref, far = hf["transverse"][0]["n_10ms"], hf["transverse"][-1]
        near = ""
        if os.path.exists(os.path.join(results, "field.json")):
            fine = O.load(results, "field.json")["fixed"]["finest"]
            xs, ys = [1e3 * q["B_G"] for q in fine], [q["n_10ms"] / low["n_10ms"] for q in fine]
            near_span = _range_text(_crossing(xs, ys, 1.1, -1), _crossing(xs, ys, 1.1, +1), "mG", 0)
            near = (" Near zero field and with the tones held as well, ⟨n⟩ rises by 10 percent when the field moves by %s. "
                    "[Magnetic field](#magnetic-field) gives the offsets with tones that follow the field."
                    % near_span) if near_span else ""
        p_field.append("With the tones held at their frequencies, the axial field at high field may move by %s before ⟨n⟩ after 10 ms rises "
                       "by 10 percent.%s A field of %g G across the axis %s ⟨n⟩ after 10 ms at high field by %s percent.%s"
                       % (span or "more than 1 G", near, far["B_t_G"], "raises" if far["n_10ms"] > ref else "lowers",
                          percent_text(abs(100 * (far["n_10ms"] / ref - 1))),
                          "" if far["n_10ms"] > ref else " The search varies the field along the axis alone, so this optimum may "
                          "still improve across it."))
        p_field.append("The sign of the field has an effect here as well. With the field reversed to B = %s and every other setting referred to "
                       "the shifted transitions, the Zeeman shifts move the tones away from the leak transitions. ⟨n⟩ after 10 ms is then %s."
                       % (field_text(hf["reversed"]["B_G"]), nval(hf["reversed"]["n_10ms"])))
    fd_path = os.path.join(results, "field.json")
    if os.path.exists(fd_path):
        other = O.load(results, "field.json")["noise"].get("other")
        if other is not None and abs(other["B_G"] - s_high["B_G"]) < 1e-9:
            rows = other["averages"]
            kinds = [k for k in ("axial", "isotropic") if all(k in r for r in rows)]
            worst = max(abs(r[k] / rows[0][k] - 1) for r in rows for k in kinds)
            p_field.append("⟨n⟩ after 10 ms at high field is averaged over a quasi-static field noise of up to %g mG rms %s. This average "
                           "changes by less than %s percent ([Magnetic field](#magnetic-field))."
                           % (rows[-1]["sigma_mG"], "along the axis or isotropic" if len(kinds) == 2 else "along the axis",
                              up(100 * worst, 1)))
    f_high = SP.of(problem, settings)
    fano = fano_block(f_high, chapter, numbers["fano"], names["fano"], None, split=True, like=FANO_NUMBER)["fano_text"]
    fano = fano.replace("](../images/", "](images/").replace("The Fano profile of the dark state at the optimum, built",
                                                              "The Fano profile of the dark state at the optimum at high field, built")
    fano = fano.replace("![Fano profile of the dark state at the optimum]", "![Fano profile of the dark state at the optimum at high field]")
    fano = fano.replace("](../../", "](../")
    proc = processes_block(clock_processes(problem, high), chapter, numbers["shifts"], names["shifts"],
                           far=clock_processes(problem, high, far=True), span=far_range(problem, high))["processes_text"]
    proc = proc.replace("](../images/", "](images/").replace("__ At the optimum,", "__ At the optimum at high field,")
    m_high = f_high.metrics()
    p5 = ("At high field the dark state of the clock pair keeps its Fano profile (%s). Its narrow peak lies %s. The second Λ system lies "
          "%.0f MHz from its two-photon resonance. It has no narrow peak near the motional sidebands of the clock pair, and the figure "
          "leaves it out. %s gives the light shifts and the scattering of the clock states by each tone there."
          % (fig("fano"), _from_red(m_high["peak_kHz"] - m_high["sideband_kHz"]), second, fig("shifts")))
    problem.settings(np.array(low["refinement"]["x"]))
    # the figure that shows the two minima and the mechanism first, then the optimum at high field and its scheme
    return {"highfield": "\n\n".join([cooling, p1, p4 + " " + p2, table, scheme, p3] + p_field + [p5, fano, proc])}


def sites_block(sites, opt, chapter, number, image, previous_n=None, split=False):
    """the generated section on the cloud of chapter 8: the figure of core.figures.sites_figure, its caption and the numbers it shows;
    previous_n is <n> of the cloud after 10 ms at the optimum of the previous chapter (results/previous.json); with split, the two blocks
    sites and sites_text of a split page (_section)"""
    rows, prev = sites["sites"], sites.get("previous", {}).get("sites")
    r = np.array([q["r_um"] for q in rows])
    n = np.array([q["n_10ms"] for q in rows])
    eps = np.array([q["epsilon_kHz"] for q in rows])
    best = rows[int(np.argmin(n))]
    r_star = _down_crossing(r, eps)
    g = np.array(sites["grid_um"])
    P = np.array(sites["distributions"]["default"]["P"])
    r_half = float(np.interp(0.5, np.concatenate([[0.0], np.cumsum(0.5 * (P[1:] + P[:-1]) * np.diff(g))]), g))
    beyond = {start: d["beyond"] for start, d in sites["distributions"].items()}
    caption = ("*__Fig. %d.%d. Cooling across the fiber core.__ (a) ⟨n⟩ after 10 ms from %s for an atom frozen at the distance r from the "
               "axis, at the optimum%s. (b) The offset ε(r) = δ₊ − ω_z − δ_eff of the narrow resonance from the local red sideband. The band is ±γ₊/2 at the optimum. "
               "(c) The radial distribution of Eq. (A2) of [Appendix B](APPENDIX.md#b-thermal-distribution-and-quadrature) at the initial temperatures of %s. "
               "The dotted lines mark the cut of the cloud, where the local depth falls to a tenth of its value on the axis.*"
               % (chapter, number, temperature("default"), "" if prev is None else " and at the optimum of chapter %d" % (chapter - 1),
                  _listed([temperature(k).replace(" µK", "") for k in ("colder", "default", "hotter")]) + " µK"))
    text = ("Off the axis the light shift of the narrow resonance falls faster than the local red sideband. The intensity falls, and the detuning "
            "of the control grows from %.1f MHz on the axis to %.1f MHz at the cut. The narrow resonance therefore moves down across the red "
            "sideband as r grows (b). " % (rows[0]["Delta_MHz"], rows[-1]["Delta_MHz"]))
    if r_star is not None:
        text += ("At the optimum it lies ε/2π = %.0f kHz above the red sideband on the axis, more than its half-width of %.0f kHz, and "
                 "reaches it at r = %.1f µm. Near this radius an atom has the lowest ⟨n⟩ (a). At r = %.1f µm it reaches ⟨n⟩ = %s after 10 ms, against "
                 "%s on the axis. Half of the atoms of the cloud lie within %.1f µm of the axis (c). The optimum gives up the cooling of the few "
                 "atoms on the axis for that of the many near this radius.\n\n"
                 % (eps[0], 0.5 * rows[0]["gamma_plus_kHz"], r_star, best["r_um"], nval(best["n_10ms"]), sci(n[0]), r_half))
        uniform = sites["uniform"]
        eps_u = np.array([q["epsilon_kHz"] for q in uniform])
        r_u = _down_crossing(r, eps_u)
        at_best = uniform[int(np.argmin(n))]["n_10ms"]
        text += ("The fall of the intensity brings the resonance onto the red sideband. With the 795 nm intensity of the axis at every radius it "
                 "%s. With the same settings the atom at r = %.1f µm then reaches ⟨n⟩ = %s (a, b). "
                 % ("stays at least %.0f kHz above the red sideband inside the cut" % eps_u.min() if r_u is None else
                    "reaches the red sideband only at r = %.1f µm" % r_u, best["r_um"], sci(at_best)))
    else:
        text += ("At the optimum it lies %s the red sideband on the axis and does not cross it inside the cut. ⟨n⟩ after 10 ms is "
                 "lowest at r = %.1f µm: %s against %s on the axis (a). " % (_offset(eps[0]), best["r_um"], nval(best["n_10ms"]), sci(n[0])))
    if prev is not None:
        n_prev = np.array([q["n_10ms"] for q in prev])
        r_cross = _down_crossing(r, np.log(n) - np.log(n_prev))
        text += ("At the optimum of chapter %d an atom on the axis cools to %s, %s times lower than here. %s%s"
                 % (chapter - 1, sci(n_prev[0]), factor(n[0] / n_prev[0]),
                    "Every atom beyond r = %.1f µm cools less there" % r_cross if r_cross is not None else "The atoms off the axis cool less there",
                    ", and the cloud reaches %s after 10 ms, against %s here. " % (nval(previous_n), nval(opt["n_10ms"]))
                    if previous_n is not None else ". "))
    # sites.json gives for each start the fraction of the thermal distribution in the core that the population leaves out (core.cloud.left_out)
    text += ("\n\nThe cloud leaves out the atoms above the depth of the trap and the bound atoms whose orbits reach beyond the cut at %.1f µm. They "
             "are a fraction %s of the thermal distribution at %s."
             % (sites["r_cut_um"], _listed(["%.2f" % beyond[k] for k in ("colder", "default", "hotter")]),
                _listed([temperature(k).replace(" µK", "") for k in ("colder", "default", "hotter")]) + " µK"))
    if split:
        # the short caption states where an atom cools best, and where the closed form brings the narrow resonance onto the red sideband
        short = ("*__Fig. %d.%d. Cooling across the fiber core.__ ⟨n⟩ after 10 ms of an atom frozen at the distance r from the axis (a), the offset of its narrow resonance "
                 "from the local red sideband (b), and the radial distribution of the atoms for each initial temperature (c). An atom "
                 "has the lowest ⟨n⟩ at r = %.1f µm%s.*" % (chapter, number, best["r_um"], "" if r_star is None else
                                                    ", and the narrow resonance reaches the red sideband at r = %.1f µm" % r_star))
        return _section("sites", "Cooling across the fiber core", image, caption, text, short)
    return "![Cooling across the fiber core](images/%s.png)\n\n%s\n\n%s" % (image, caption, text)


def orbits_block(orbits, opt, chapter, number, image, start="default", split=False):
    """the generated section on the radial motion of chapter 9: the figure of core.figures.orbits_figure, its caption and the numbers it
    shows, at the optimum of the start; with split, the two blocks orbits and orbits_text of a split page (_section)"""
    d = orbits["starts"][start]
    local = d["local"]
    best = min(local, key=lambda q: q["n_s"])
    from . import cloud
    edge = max((q for q in local if q["r_um"] <= cloud.cut_radius_um()), key=lambda q: q["r_um"])   # the last site of the grid inside the cut
    e = d["examples"][-1]
    caption = ("*__Fig. %d.%d. The radial motion at the optimum.__ (a) The stationary ⟨n⟩ n_s of an atom at rest at the distance r from the axis and its ⟨n⟩ "
               "after 10 ms, up to the cut of the cloud. (b) ⟨n⟩ of the cloud against time, for the moving atoms and for the same atoms at rest. (c) ⟨n⟩ of one "
               "atom on an orbit from %.1f µm to %.1f µm, with n_s of the site where it is. (d) ⟨n⟩ after 10 ms of the atoms of each orbit, moving and at rest, "
               "against the largest distance of the orbit from the axis.*"
               % (chapter, number, min(e["r_um"]), e["r_max_um"]))
    text = ("The stationary ⟨n⟩ n_s of an atom at rest is %s on the axis, falls to %s at %.1f µm and rises to %s at %.1f µm, near the cut (a). "
            "There an atom at rest relaxes at %.2f ms⁻¹, against %.2f ms⁻¹ on the axis. A moving atom passes through these sites in turn. Its ⟨n⟩ "
            "falls in steps, one at each passage through the region of best cooling, and stays above n_s of the sites it crosses (c). The "
            "cloud reaches %s after 10 ms, against %s for the same atoms at rest at their starting positions (b). Every orbit that reaches "
            "beyond the region of best cooling reaches a lower ⟨n⟩ through the motion (d).\n\n"
            "The cloud leaves out the bound atoms whose orbits cross the cut and the atoms above the depth of the trap "
            "([which atoms](../../docs/LIMITATIONS.md#cloud-selection-in-chapters-8-to-10))."
            % (sci(local[0]["n_s"]), sci(best["n_s"]), best["r_um"], sci(edge["n_s"]), edge["r_um"],
               edge["w_slow_per_ms"], local[0]["w_slow_per_ms"], nval(d["n_10ms"]), nval(d["frozen_10ms"])))
    if split:
        # the initial temperature named as the split form of the page names it; the short caption states what the motion gains
        caption = caption.replace("after 10 ms from the start.", "after 10 ms from the initial temperature of %s." % temperature(start))
        short = ("*__Fig. %d.%d. The radial motion at the optimum.__ The stationary ⟨n⟩ of an atom at rest against its distance from the axis (a), and ⟨n⟩ of the cloud against "
                 "time (b), of one atom along its orbit (c) and of the atoms of each orbit after 10 ms (d), moving and at rest. Moving through "
                 "the region of best cooling, the atoms end %s times below the same atoms at rest.*"
                 % (chapter, number, factor(d["frozen_10ms"] / d["n_10ms"])))
        return _section("orbits", "The radial motion at the optimum", image, caption, text, short)
    return "![The radial motion at the optimum](images/%s.png)\n\n%s\n\n%s" % (image, caption, text)


def excess_pm(reference, value, sem):
    """how much a reference exceeds a value of the trajectories, in percent, with the standard error that the value carries: 67 ± 5"""
    ratio = reference / value
    return "%.0f ± %.0f" % (100 * (ratio - 1), max(1.0, 100 * ratio * sem / value))


def _radial_temperature(start):
    from . import parameters as par
    return par.STARTS[start][0]


def trajectories_content(problem, results, previous, chapter, split=False):
    """the generated tables and numbers of chapter 10 (core.trajectories): (README blocks, README values, VALIDATION blocks, VALIDATION
    values). previous is the results folder of chapter 9. With split, for a split page, the sections with a figure are two blocks each
    (check_block, trajectory_block, fano_block), the blocks also hold the result alert
    (trajectories_result, which form_content keeps with own_result), and the values the initial temperature"""
    from . import constants as C, optimize as O, orbits as OB, parameters as par, spectrum as SP, trajectories as TR
    o, tr, prev = O.load(results, "optimum.json"), O.load(results, "trajectories.json"), O.load(results, "previous.json")
    fixed, v, qs = O.load(results, "fixed.json"), O.load(results, "validation.json"), O.load(previous, "optimum.json")
    qs_orbits = O.load(previous, "orbits.json")["starts"]["default"]["orbits"]
    s, sq = o["settings"], qs["settings"]
    bare, full = prev["without_recoil"], prev["with_recoil"]
    its = o["search"]["iterations"]
    moved = sum(it["moved"] for it in its)
    last = its[-1]
    resolution = search_resolution(o)
    k10 = TR.at_10ms(np.array(tr["times_us"]))
    lost = o["lost_by_10ms"]
    mp = O.load(results, "map.json")
    ratios = np.array([p["n_10ms"] / p["n_10ms_qs"] for p in mp["points"] if np.isfinite(p["n_10ms_qs"])])
    center = [p["n_10ms"] / p["n_10ms_qs"] for p in mp["points"]
              if np.isclose(p["Delta_MHz"], s["Delta_MHz"]) and np.isclose(p["ratio"], s["ratio"])]
    readme = dict(
        n10=pm(o["n_10ms"], o["n_10ms_sem"]), count="%d" % tr["trajectories"], nstart="%.3f" % o["nbar_start"],
        n10_qs=nval(qs["n_10ms"]), n10_without=pm(bare["n_10ms"], bare["sem_10ms"]), n10_with=pm(full["n_10ms"], full["sem_10ms"]),
        qs_excess=excess_pm(qs["n_10ms"], full["n_10ms"], full["sem_10ms"]), recoil=pm(*recoil_contrasts(prev)[2:], True),
        recoil_means=means_text(*recoil_contrasts(prev)[:2]), recoil_late_means=means_text(*recoil_contrasts(prev, True)[:2]),
        # chapter 9 against the value this chapter quotes: the larger run at the optimum, which is chapter 9's when the search kept it
        qs_excess_main=(excess_pm(qs["n_10ms"], o["n_10ms"], o["n_10ms_sem"]) if not moved
                        else excess_pm(qs["n_10ms"], full["n_10ms"], full["sem_10ms"])),
        recoil_late=pm(*recoil_contrasts(prev, True)[2:], True),
        previous_count="%d" % prev["trajectories"], search_count="%d" % TR.SEARCH_COUNT, iterations="%d" % len(its), moves="%d" % moved,
        evaluations="%d" % o["refinement"]["evaluations"], resolution="%.0f" % resolution, significance="%g" % TR.SIGNIFICANCE,
        Delta="%.1f" % s["Delta_MHz"], Delta_prev="%.1f" % sq["Delta_MHz"], ratio=ratio3(s["ratio"]), ratio_prev=ratio3(sq["ratio"]),
        delta_eff=signed(s["delta_eff_kHz"], 1), delta_eff_prev=signed(sq["delta_eff_kHz"], 1), B=signed(s["B_G"], 3),
        B_prev=signed(sq["B_G"], 3), photons="%.0f" % tr["photons"],
        heating=quantity(tr["radial_gain_uK"][k10], tr["radial_gain_sem_uK"][k10], "µK"), T_radial="%g" % par.STARTS["default"][0],
        recoil_heating="%.2f" % tr["recoil_sum_uK"][k10],
        # the loss on the wall of the core by 10 ms in the paired runs without and with the radial recoil (results/previous.json)
        wall_without=sci(prev["without_recoil"]["lost_by_10ms"]["wall"], 1), wall_with=sci(prev["with_recoil"]["lost_by_10ms"]["wall"], 1),
        P0=ground(o["P0_10ms"]), lost=_fraction(o["lost_10ms"]), lost_wall=_fraction(lost["wall"]), lost_spill=_fraction(lost["spill"]),
        lost_recoil=_fraction(lost["recoil"]), n20=pm(o["n_20ms"], o["sem_20ms"]), n_late=pm(o["n_late"], o["sem_late"]),
        late_change=pm(100 * late_common(o)[0] / o["n_10ms"], 100 * late_common(o)[1] / o["n_10ms"], True),
        late_means=(pm(100 * late_means(o)[0] / o["n_10ms"], 100 * late_means(o)[1] / o["n_10ms"], True) + " percent"
                    if late_means(o)[1] is not None else signed_percent(late_means(o)[0] / o["n_10ms"])),
        lost_20ms=_fraction(o["lost_20ms"]), wall_20ms=_fraction(o["lost_by_20ms"]["wall"]),
        late_from="%g" % (1e-3 * o["late_us"][0]), late_to="%g" % (1e-3 * o["late_us"][1]),
        map_points="%d" % len(ratios), map_low="%.2f" % ratios.min(), map_high="%.2f" % ratios.max(),
        map_center="%.2f" % center[0] if center else "", map_count="%d" % mp["count"],
        spacing="%.2f" % (OB.cut_radius_um() / (TR.NODES - 1)), cut="%.1f" % OB.cut_radius_um(), wall="%.1f" % TR.wall_radius_um(),
        step="%g" % TR.STEP_US, spread="%.0f" % (o["n_10ms_sem"] * np.sqrt(tr["trajectories"]) / o["n_10ms"]),
        E_R="%.3f" % tr["recoil_uK"],
        count_2pct=sci((o["n_10ms_sem"] * np.sqrt(tr["trajectories"]) / o["n_10ms"] / 0.02) ** 2, 0))
    readme["search_outcome"] = search_outcome(o, sq, chapter)
    readme["kept"] = "" if moved else ", which is also the optimum of this chapter,"
    readme["recoil_z"] = "%.1f" % abs(recoil_contrasts(prev)[2] / recoil_contrasts(prev)[3])
    # the lowest point of the map, for the trajectories and for the quasi-static description
    lowest = {key: min((p for p in mp["points"] if np.isfinite(p[key])), key=lambda p: p[key]) for key in ("n_10ms", "n_10ms_qs")}
    here = lambda p: bool(np.isclose(p["Delta_MHz"], s["Delta_MHz"]) and np.isclose(p["ratio"], s["ratio"]))
    where = lambda p: "Δ/2π = %.1f MHz and Ω_p/Ω_c = %s" % (p["Delta_MHz"], ratio3(p["ratio"]))
    readme["map_lowest"] = (", where both descriptions give their lowest ⟨n⟩" if here(lowest["n_10ms"]) and here(lowest["n_10ms_qs"]) else
                            ". The trajectories are lowest at %s, the quasi-static description at %s"
                            % (where(lowest["n_10ms"]), where(lowest["n_10ms_qs"])))
    if moved:
        readme["discussion_optimum"] = ("The search moves the optimum away from that of chapter %d (Sect. %d.4), so that the quasi-static "
                                        "description deviates in ⟨n⟩ and in the settings that minimize it." % (chapter - 1, chapter))
    else:
        higher = all(p["difference"] > 0 and p["n_10ms"] > last["n_10ms"] for p in last["points"])
        readme["discussion_optimum"] = (
            "The quasi-static description %s. Within the resolution of the search, it still finds the "
            "settings that minimize ⟨n⟩. %s. The trajectories of the map are lowest %s (Sect. %d.4)."
            % ("overestimates ⟨n⟩ over the whole map" if ratios.max() < 1 else "differs from the trajectories in ⟨n⟩ over the map",

               "Every neighbor of the optimum of chapter %d in the search raises ⟨n⟩ after 10 ms" % (chapter - 1) if higher else
               "No neighbor of the optimum of chapter %d lowers ⟨n⟩ after 10 ms by more than the resolution of the search (%s percent)"
               % (chapter - 1, readme["resolution"]),
               "at the same settings" if here(lowest["n_10ms"]) else "at " + where(lowest["n_10ms"]), chapter))
    # the steps of the search in epsilon, delta_eff and the field; a step in the field moves the two-photon resonance of the second Lambda
    # system, |1,0> - |2,+2>, by mu_B B / h against that of the clock pair, whose linear Zeeman shift is a thousand times smaller
    assert problem.steps[2] == problem.steps[3]
    readme.update(step_eps="%g" % problem.steps[2], step_B="%g" % problem.steps[6],
                  step_B_kHz="%.0f" % (1e3 * C.MU_B_MHZ_PER_G * problem.steps[6]),
                  step_B_width="%.2f" % (1e3 * C.MU_B_MHZ_PER_G * problem.steps[6] / sq["narrow_width_kHz"]))
    q9 = O.load(previous, "map.json")                                      # the quasi-static map of chapter 9, one step around its center
    grid = {(p["Delta_MHz"], p["ratio"]): p["n_10ms"] for p in q9["points"]}
    D9, R9 = q9["detunings"], q9["ratios"]
    i0, j0 = int(np.argmin(np.abs(np.log(np.array(D9) / sq["Delta_MHz"])))), int(np.argmin(np.abs(np.log(np.array(R9) / sq["ratio"]))))
    rises = [100 * (grid[(D9[i], R9[j])] / grid[(D9[i0], R9[j0])] - 1) for i, j in ((i0 + 1, j0), (i0 - 1, j0), (i0, j0 + 1), (i0, j0 - 1))
             if 0 <= i < len(D9) and 0 <= j < len(R9)]
    rises = [x for x in rises if np.isfinite(x)]
    readme.update(qs_step_low="%.0f" % min(rises), qs_step_high="%.0f" % max(rises))
    if split:
        # a split page: the sections with a figure as two blocks each, the result alert, and no numbered sections to refer to
        blocks = dict(parameters=cloud_par_table(chapter), optimum=optimum_table(o, held_names(problem, o), split=True),
                      result=trajectories_result(o, tr, prev, qs, chapter))
        for part in (check_block(fixed, prev, qs, qs_orbits, chapter, 2, "fig2_check", split=True),
                     trajectory_block(tr, o, chapter, 6, "fig6_trajectories", split=True),
                     fano_block(SP.of(problem, problem.settings(np.array(o["refinement"]["x"]))), chapter, FANO_NUMBER, "fig5_fano",
                                SP.d1(problem, problem.settings(np.array(o["refinement"]["x"])), block=1), split=True)):
            blocks.update(part)
        readme["T_axial"] = "%g" % par.STARTS["default"][1]
        readme["discussion_optimum"] = readme["discussion_optimum"].replace("(Sect. %d.4)" % chapter, "(Figs. %d.3 and %d.4)" % (chapter, chapter))
    else:
        blocks = dict(parameters=par_table(chapter), optimum=optimum_table(o, held_names(problem, o)),
                      check=check_block(fixed, prev, qs, qs_orbits, chapter, 2, "fig2_check"),
                      trajectories=trajectory_block(tr, o, chapter, 6, "fig6_trajectories"),
                      fano=fano_block(SP.of(problem, problem.settings(np.array(o["refinement"]["x"]))), chapter, FANO_NUMBER, "fig5_fano",
                                      SP.d1(problem, problem.settings(np.array(o["refinement"]["x"])), block=1)))
    # the validation: the atoms at rest against the master equation, and the numerical parameters
    times = np.array(fixed["times_us"])
    at = lambda q, key, t: q[key][int(np.argmin(np.abs(times - t)))]
    rows = ["| atom at rest | ⟨n⟩ after 0.1 ms | after 1 ms | after 10 ms | fraction lost in 10 ms | largest deviation |",
            "|---|---|---|---|---|---|"]
    for a in fixed["atoms"]:
        cells = ["%s / %s" % (pm(at(a, "mean", t), at(a, "sem", t)), sci(at(a, "master", t))) for t in (100.0, 1e3, 1e4)]
        lost_a = 1 - a["kept"][-1]
        cells.append("%s / %s" % (_fraction(lost_a), _fraction(1 - a["master_kept"][-1])))
        cells.append("%.1f at %s ms" % (a["z_max"], "%.3g" % (1e-3 * a["z_max_us"])))
        rows.append("| r = %.1f µm, p = %.3f | %s |" % (a["r_um"], a["p"], " | ".join(cells)))
    vblocks = dict(fixed="\n".join(rows))
    paired = all(validation_contrasts(v, key)[2] for key, _, _ in TR.VALIDATION)
    rows = ["| change | ⟨n⟩ after 10 ms | difference of the two means (%s error) | difference over the trajectories trapped in both runs |"
            % ("paired" if paired else "unpaired"), "|---|---|---|---|",
            "| none, the reference | %s | | |" % pm(v["reference"]["n_10ms"], v["reference"]["sem"])]
    worst = 0.0
    for key, what, _ in TR.VALIDATION:
        q = v[key]
        means, means_sem, _, common, common_sem = validation_contrasts(v, key)
        worst = max(worst, abs(means) / means_sem, abs(common) / common_sem)
        rows.append("| %s | %s | %s | %s |" % (what, pm(q["n_10ms"], q["sem"]), pm(means, means_sem, True), pm(common, common_sem, True)))
    vblocks["numerics"] = "\n".join(rows)
    errors = numerical_errors(v)
    bal, bal_sem = tr["balance_10ms_uK"], tr["balance_10ms_sem_uK"]
    vvalues = dict(count="%d" % fixed["count"], validation_count="%d" % v["trajectories"], worst="%.1f" % worst,
                   balance=quantity(bal, bal_sem, "µK"), balance_z="%.1f" % (abs(bal) / bal_sem),
                   recoil_sum="%.2f" % tr["recoil_sum_uK"][k10], trajectories="%d" % tr["trajectories"], step=readme["step"],
                   spacing=readme["spacing"], move="%.2f" % (np.sqrt(C.KB * par.STARTS["default"][0] * 1e-6 / C.MASS) * TR.STEP_US),
                   significance="%g" % TR.SIGNIFICANCE, sem_low=errors["err_low"], sem_high=errors["err_high"],
                   reference=pm(v["reference"]["n_10ms"], v["reference"]["sem"]), n10=readme["n10"],
                   z_max="%.1f" % max(a["z_max"] for a in fixed["atoms"]),
                   corr_low="%.2f" % min(v[key]["correlation"] for key, _, _ in TR.VALIDATION),
                   corr_high="%.2f" % max(v[key]["correlation"] for key, _, _ in TR.VALIDATION),
                   change_max=errors["change_max"],
                   ref_z="%.1f" % (abs(v["reference"]["n_10ms"] - o["n_10ms"]) / np.hypot(v["reference"]["sem"], o["n_10ms_sem"])))
    return blocks, readme, vblocks, vvalues


def trajectories_result(o, tr, prev, qs, chapter):
    """the main result of chapter 10 in the paragraph below its introduction (form_content with own_result), as result_block gives it, with the standard
    errors of the trajectories: <n> after 10 ms from the default initial temperature, the mean over the atoms still trapped, the population of
    the axial ground level, and, at the optimum of the previous chapter, the trajectories with the radial recoil (results/previous.json)
    against the quasi-static description of that chapter. Where the search of the trajectories keeps the optimum of the previous chapter, the
    two runs share their settings, and the alert says so"""
    here = prev["with_recoil"]
    same = bool(np.allclose(o["refinement"]["x"], qs["refinement"]["x"]))
    head = ("This chapter runs %d quantum trajectories from the initial temperature of %s at the optimum of chapter %d."
            % (tr["trajectories"], temperature("default"), chapter - 1) if same else
            "This chapter runs %d quantum trajectories at its optimum for the initial temperature of %s."
            % (tr["trajectories"], temperature("default")))
    text = ("%s Their mean axial occupation ⟨n⟩ falls from %.3f to %s in 10 ms, and %s of the atoms end in the axial ground level."
            % (head, o["nbar_start"], pm(o["n_10ms"], o["n_10ms_sem"]), ground(o["P0_10ms"])))
    if same:
        return text + (" A separate run of %d trajectories at the same settings gives %s. The quasi-static description of chapter %d gives "
                       "%s, and this chapter replaces it."
                       % (prev["trajectories"], pm(here["n_10ms"], here["sem_10ms"]), chapter - 1, nval(qs["n_10ms"])))
    return text + (" At the optimum of chapter %d a run of %d trajectories gives %s. The quasi-static description of that chapter gives %s"
                   ", and this chapter replaces it." % (chapter - 1, prev["trajectories"], pm(here["n_10ms"], here["sem_10ms"]), nval(qs["n_10ms"])))


def cloud_par_table(chapter):
    """the table of the parameters of a chapter of the cloud (chapters 8 to 10) in the words of the split form of the page, which names the
    initial temperatures"""
    from . import parameters
    return as_list(parameters.table(chapter).replace("at the temperatures of the start", "at the initial temperatures")
                   .replace("at the radial temperature of the start", "at the initial radial temperature"))


def search_outcome(o, start, chapter):
    """the sentence that reports the path of the search of the trajectories: where it ended, and how far each coordinate moved from the
    settings start of the previous optimum"""
    its = o["search"]["iterations"]
    moved = sum(it["moved"] for it in its)
    evaluations = o["refinement"]["evaluations"]
    if not moved:
        pts = its[-1]["points"]
        common = [(p["common_difference"], p["common_difference_sem"]) if "common_difference" in p else (p["difference"], p["difference_sem"])
                  for p in pts]
        z = [d / e for d, e in common]
        if min(z) > 0 and all(p["n_10ms"] > its[-1]["n_10ms"] for p in pts):
            return ("The search stopped at its first iteration, after %d evaluations. Every neighbor of the optimum of chapter %d raises ⟨n⟩ "
                    "after 10 ms. It does so in the difference of the two means and over the trajectories trapped in both runs. The second "
                    "rise is %.1f to %.1f standard errors (Fig. %d.4b). Among these neighbors the trajectories therefore keep the settings "
                    "of chapter %d within the resolution of the search." % (evaluations, chapter - 1, min(z), max(z), chapter, chapter - 1))
        return ("The search stopped at its first iteration, after %d evaluations. No neighbor of the optimum of chapter %d lowers ⟨n⟩ after "
                "10 ms by more than the resolution, so that the trajectories keep the settings of chapter %d (Fig. %d.4b)."
                % (evaluations, chapter - 1, chapter - 1, chapter))
    names = {0: ("Δ/2π", "%.1f", " MHz"), 1: ("Ω_p/Ω_c", "%.3g", ""), 2: ("ε/2π", "%+.1f", " kHz"), 3: ("δ_eff/2π", "%+.1f", " kHz"),
             6: ("B", "%+.3f", " G")}
    x0, x = start, o["settings"]
    keys = {0: "Delta_MHz", 1: "ratio", 2: "epsilon_kHz", 3: "delta_eff_kHz", 6: "B_G"}
    changes = ["%s moves from %s to %s%s." % (n, (f % x0[keys[i]]).replace("-", "−"), (f % x[keys[i]]).replace("-", "−"), unit)
               for i, (n, f, unit) in names.items() if not np.isclose(o["x0"][i], o["refinement"]["x"][i])]
    times = {1: "once", 2: "twice"}.get(moved, "%d times" % moved)
    return ("The search moved %s away from the optimum of chapter %d, in %d iterations and %d evaluations in all (Fig. %d.4b). %s"
            % (times, chapter - 1, len(its), evaluations, chapter, " ".join(changes)))


def SIGNIFICANCE_OF(o):
    """the significance of the search of an optimum of the trajectories"""
    return o["model"]["trajectories"]["significance"]


def search_resolution(o):
    """the smallest relative change, in percent, that the last iteration of the search of the trajectories accepts: the significance times
    the median standard error of the paired differences, over <n> at its center"""
    last = o["search"]["iterations"][-1]
    return 100 * SIGNIFICANCE_OF(o) * float(np.median([p["difference_sem"] for p in last["points"]])) / last["n_10ms"]


def signed_percent(x):
    """a relative change as a signed percentage of two significant figures"""
    return ("%+.2g percent" % (100 * x)).replace("-", "−")


def validation_contrasts(v, key):
    """one numerical test of validation.json as (means, means_sem, paired, common, common_sem): the difference of the two means, each over the
    atoms still trapped in its own run, with its standard error, paired when the file stores it, and the mean difference over the trajectories
    trapped in both runs with its paired standard error. A file that stores only the second holds it as difference, and the standard error of
    the first is then that of two independent runs (unpaired_sem), larger than the paired one when the runs are correlated"""
    q, ref = v[key], v["reference"]["n_10ms"]
    if "common_difference" in q:
        return q["difference"], q["difference_sem"], True, q["common_difference"], q["common_difference_sem"]
    return q["n_10ms"] - ref, q["unpaired_sem"], False, q["difference"], q["difference_sem"]


def means_text(value, sem):
    """a difference of two means, with its standard error when it is known"""
    return pm(value, sem, True) if sem is not None else sci_signed(value)


def late_common(o):
    """the mean over LATE_US less <n> after 10 ms over the trajectories trapped to the end of the window, with its standard error, from an
    optimum.json of either format (validation_contrasts)"""
    if "late_minus_10ms_common" in o:
        return o["late_minus_10ms_common"], o["late_minus_10ms_common_sem"]
    return o["late_minus_10ms"], o["late_minus_10ms_sem"]


def late_means(o):
    """the mean over LATE_US less <n> after 10 ms, each a mean over the atoms still trapped at its own time, with its standard error, or None
    for the format that stores only the difference over the trajectories trapped to the end of the window (late_common)"""
    if "late_minus_10ms_common" in o:
        return o["late_minus_10ms"], o["late_minus_10ms_sem"]
    return o["n_late"] - o["n_10ms"], None


def recoil_contrasts(prev, late=False):
    """the change that the radial recoil makes (previous.json), after 10 ms or over LATE_US with late, as (means, means_sem, common,
    common_sem): the difference of the two means, each over the atoms still trapped in its own run, with its paired standard error (None when
    the file stores only the second), and the mean difference over the trajectories trapped in both runs with its own"""
    key = "recoil_difference_late" if late else "recoil_difference"
    if key + "_common" in prev:
        return prev[key], prev[key + "_sem"], prev[key + "_common"], prev[key + "_common_sem"]
    bare, full = prev["without_recoil"], prev["with_recoil"]
    means = full["n_late"] - bare["n_late"] if late else full["n_10ms"] - bare["n_10ms"]
    return means, None, prev[key], prev[key + "_sem"]


def numerical_errors(v, prefix=""):
    """the numerical tests of the trajectories (validation.json) as the values of a page: the smallest and the largest standard error of
    their paired differences, in percent of the reference (err_low, err_high), and the largest change they find, in percent of the reference,
    over the two differences that the tests record, that over the trajectories trapped in both runs and that of the two means (change_max).
    The paired differences are both of them when the file stores the second with its paired standard error, else the first alone
    (validation_contrasts). The tests find no change beyond their errors, and so bound no numerical error below a few of them"""
    from . import trajectories as TR
    ref = v["reference"]["n_10ms"]
    tests = [validation_contrasts(v, key) for key, _, _ in TR.VALIDATION]
    sems = [100 * t[4] / ref for t in tests] + [100 * t[1] / ref for t in tests if t[2]]
    change = max(max(abs(t[0]), abs(t[3])) for t in tests)
    return {prefix + "err_low": "%.1f" % min(sems), prefix + "err_high": "%.1f" % max(sems), prefix + "change_max": "%.1f" % (100 * change / ref)}


def check_block(fixed, prev, qs, qs_orbits, chapter, number, image, split=False):
    """the generated section on the tests of the quasi-static description of chapter 9: the figure of core.figures.quasistatic_figure, its
    caption and the numbers it shows; with split, the two blocks check and check_text of a split page (_section)"""
    from . import trajectories as TR
    bare, full = prev["without_recoil"], prev["with_recoil"]
    a0, a1 = fixed["atoms"]
    k = TR.at_10ms(np.array(fixed["times_us"]))
    z = lambda a: abs(a["mean"][k] - a["master"][k]) / a["sem"][k]
    caption = ("*__Fig. %d.%d. The quasi-static description of chapter %d tested.__ (a) ⟨n⟩ against time of %d trajectories of an atom at rest "
               "at the optimum of chapter %d, at r = %.1f µm (solid) and %.1f µm (dash-dotted), with their standard errors (bands). The dotted "
               "lines are the master equation of chapter 8. (b) ⟨n⟩ of the cloud: the quasi-static description (dashed), and %d trajectories without and "
               "with the radial recoil (bands). (c) ⟨n⟩ after 10 ms of the atoms of each orbit against its largest distance from the axis, quasi-static "
               "(open circles) and from the trajectories.*"
               % (chapter, number, chapter - 1, fixed["count"], chapter - 1, a0["r_um"], a1["r_um"], prev["trajectories"]))
    text = ("The trajectories of an atom at rest reproduce the master equation of chapter 8 at its distance from the axis (a). On the axis they "
            "give ⟨n⟩ = %s after 10 ms and at r = %.1f µm %s, %.1f and %.1f standard errors from it. Along the whole curves they stay within "
            "%.1f standard errors.\n\n"
            "For the cloud at the optimum of chapter %d the trajectories without the radial recoil give ⟨n⟩ = %s after 10 ms. The description of "
            "that chapter gives %s, %s percent more (b). Over the trajectories trapped in both runs the recoil changes ⟨n⟩ after 10 ms by %s "
            "and its mean over %g to %g ms by %s (b, c)."
            % (pm(a0["mean"][k], a0["sem"][k]), a1["r_um"], pm(a1["mean"][k], a1["sem"][k]), z(a0), z(a1),
               max(a0["z_max"], a1["z_max"]), chapter - 1, pm(bare["n_10ms"], bare["sem_10ms"]), nval(qs["n_10ms"]),
               excess_pm(qs["n_10ms"], bare["n_10ms"], bare["sem_10ms"]),
               pm(*recoil_contrasts(prev)[2:], True), 1e-3 * full["late_us"][0], 1e-3 * full["late_us"][1],
               pm(*recoil_contrasts(prev, True)[2:], True)))
    shared = prev.get("without_recoil_shared_force")
    if shared is not None:                     # the difference split: the state carried along the orbit, and the force
        text += (" With the radial force of chapter %d, which holds the populations of the thermal start fixed, the trajectories without the "
                 "recoil give %s. The state carried along the orbit thus accounts for a change of %s, and the force of each atom's own state for "
                 "a further %s."
                 % (chapter - 1, pm(shared["n_10ms"], shared["sem_10ms"]), signed_percent(shared["n_10ms"] / qs["n_10ms"] - 1),
                    signed_percent(bare["n_10ms"] / shared["n_10ms"] - 1)))
    if split:
        short = ("*__Fig. %d.%d. The quasi-static description tested.__ Trajectories of atoms at rest against the master equation of chapter 8 (a), and the cloud at the optimum of "
                 "chapter %d, quasi-static and as trajectories, against time (b) and orbit by orbit (c). After 10 ms the description of "
                 "chapter %d gives %.0f percent more than the trajectories without the radial recoil.*"
                 % (chapter, number, chapter - 1, chapter - 1, 100 * (qs["n_10ms"] / bare["n_10ms"] - 1)))
        return _section("check", "Validation of the quasi-static approximation", image, caption, text, short)
    return "![Validation of the quasi-static approximation](images/%s.png)\n\n%s\n\n%s" % (image, caption, text)


def trajectory_block(tr, opt, chapter, number, image, split=False):
    """the generated section on the trajectories at the optimum: the figure of core.figures.trajectories_figure, its caption and its numbers;
    with split, the two blocks trajectories and trajectories_text of a split page (_section)"""
    from . import parameters as par, trajectories as TR
    h = np.array(tr["photon_histogram"])
    k = TR.at_10ms(np.array(tr["times_us"]))
    gain, gain_sem, kicks = tr["radial_gain_uK"][k], tr["radial_gain_sem_uK"][k], tr["recoil_sum_uK"][k]
    work = gain - kicks - tr["balance_10ms_uK"]           # the work of the axial term of the force: the balance is E - K - W (core.trajectories)
    times = np.array(tr["times_us"])
    early = tr["radial_gain_uK"][int(np.argmin(abs(times - 100.0)))]                 # the change within the first 0.1 ms
    lowest = int(np.argmin(tr["radial_gain_uK"]))
    lost = opt["lost_by_10ms"]
    caption = ("*__Fig. %d.%d. The trajectories at the optimum.__ (a) ⟨n⟩ against time of %d single trajectories of the atom of largest weight in "
               "the cloud (gray) and of the cloud, the mean of %d trajectories with its standard error (band). (b) The distribution of the "
               "number of spontaneous photons that an atom scatters in 10 ms. (c) The mean radial energy "
               "gained since the start by the atoms still trapped, with its standard error (band). The dashed line is the mean sum of the "
               "recoil energies E_R(1 − u²) of the photons they emitted.*" % (chapter, number, len(tr["samples"]), tr["trajectories"]))
    text = ("Each spontaneous photon moves an atom between the axial levels, and its ⟨n⟩ jumps and relaxes again in the dark state (a). Most of "
            "the time a trajectory is in the axial ground level, and the mean of the cloud comes from the few atoms that a recent photon has "
            "heated. An atom scatters %.0f photons in 10 ms on average, and a fraction %s of the atoms scatters none (b).\n\n"
            "The mean radial energy of the atoms still trapped changes by %s in 10 ms (c), %s percent of the radial temperature of %g µK. It "
            "falls by %.2f µK within the first 0.1 ms, through the work of the axial term of the force and the loss of the atoms that leave at "
            "once. After %.1f ms it rises again through the transverse recoil of the photons, whose energies E_R(1 − u²) sum to %.2f µK. The axial "
            "term does %s µK of work in all ([Appendix B](APPENDIX.md)).\n\n"
            "After 10 ms %s of the atoms are in the axial ground level. A fraction %s has been lost. The wall of the core takes %s, a recoil above "
            "the bound levels of the site %s, and a site that binds fewer levels than the atom occupies %s."
            % (tr["photons"], _fraction(h[0]), quantity(gain, gain_sem, "µK"), signed(100 * gain / par.STARTS["default"][0], 1),
               par.STARTS["default"][0], -early, 1e-3 * times[lowest], kicks, signed(work, 2), ground(opt["P0_10ms"]),
               _loss(opt["lost_10ms"]), _loss(lost["wall"]), _loss(lost["recoil"]), _loss(lost["spill"])))
    if split:
        # the time origin of the radial energy and the denominator of the losses, in the words of the split form of the page
        caption = caption.replace("gained since the start by", "gained since the beginning of the cooling by")
        text = text.replace("fraction %s has been lost." % _loss(opt["lost_10ms"]), "fraction %s of the atoms of the cloud has been lost." % _loss(opt["lost_10ms"]))
        short = ("*__Fig. %d.%d. The trajectories at the optimum.__ ⟨n⟩ against time of single trajectories and of the cloud (a), the number of spontaneous photons that an atom "
                 "scatters in 10 ms (b), and the radial energy gained by the atoms still trapped (c). An atom scatters %.0f photons in 10 ms on "
                 "average, and the radial energy of the trapped atoms changes by %s.*"
                 % (chapter, number, tr["photons"], quantity(gain, gain_sem, "µK")))
        return _section("trajectories", "The trajectories at the optimum", image, caption, text, short)
    return "![The trajectories at the optimum](images/%s.png)\n\n%s\n\n%s" % (image, caption, text)


def folded(title, text):
    """text under a title that the reader opens"""
    return "<details>\n<summary><b>%s</b></summary>\n\n%s\n\n</details>" % (title, text)


def as_list(table):
    """the rows of a table of parameters (core.parameters.table) as a list: the quantity, its value and what it does in the chapter"""
    out = []
    for line in table.split("\n")[2:]:
        name, value, enters = (c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", line)[1:-1])
        name = name.split(",")[0]                                                  # what follows a comma tells two rows of the same quantity apart
        text = "%s: %s" % (name[:1].upper() + name[1:], value) + (". " + enters[:1].upper() + enters[1:] if enters and enters != "derived" else "")
        out.append("- " + text.rstrip(".") + ".")
    return "\n".join(out)


def par_table(chapter, split=False):
    """the parameters of the chapter (core.parameters): the table of all of them in the first chapter, and the list of those that a later chapter adds or changes.
    split words the row of the initial state and temperatures as the split form of the page does"""
    table = _par_table(chapter, split)
    return table if chapter == 1 else as_list(table)


def _par_table(chapter, split):
    from . import parameters
    if split:
        # the initial temperatures by their values alone, from the lowest
        text = parameters.table(chapter).replace("| start: internal state, radial/axial temperature",
                                                 "| initial internal state and initial temperature, radial/axial")
        named = re.compile(r"Default (\S+ µK \(⟨n⟩ = [^)]*\)), colder (\S+ µK \(⟨n⟩ = [^)]*\)), hotter (\S+ µK \(⟨n⟩ = [^)]*\))")
        return named.sub(lambda m: "%s, %s and %s" % (m.group(2), m.group(1), m.group(3)), text)
    return parameters.table(chapter)


# the split form of the pages (PAGE_FORM.md in the notes of the study): the table of the transitions, the navigation, the result, the bar of
# the details pages, their contents, and the index of the repository; the same blocks for every chapter that opts in ---------------------
INDEX = "docs/INDEX.md"
DETAILS = "details"
DETAILS_FIRST = ("MODEL.md", "OPTIMUM.md")          # the details pages that open the bar of a chapter; the others follow alphabetically,
DETAILS_LAST = ("APPENDIX.md", "VALIDATION.md")     # and these two close it
CHAPTER_LIST = "chapters/README.md"    # the map and the list of the chapters
# the chapters whose text stands in one page per part, in reading order after README.md, which then gives an overview and the list of the
# parts. Each part page holds one part of the chapter whole, under its title as the first heading, with its figures and its references
PART_PAGES = {THEORY: ("two_level_atom.md", "dark_states.md", "motion.md", "cooling_rates.md", "d1_line.md", "magnetic_field.md",
                            "four_paths.md", "two_probe_tones.md", "stretched_pairs.md")}


def transitions_block(problem, s, chapter, internal=None, unshifted=False, figure=1, annotations=None):
    """the note under the level scheme of Fig. chapter.figure: the literature values of the two intervals that its visual cuts remove, with
    their uncertainties and their sources. The Rabi frequency and the detuning of every drawn transition stand in the table of the figure
    itself (core.level_scheme.compact_table), and the couplings beyond the drawn range are named in its legend. The other arguments are
    those of the scheme, which the note does not need"""
    from . import constants as k
    return ("The cuts of the frequency axis of Fig. %d.%d remove the D1 frequency, %s [2], and the ground hyperfine splitting. The vacuum "
            "wavelength is %s and the splitting %s [3], as listed by Steck [1].\n\n"
            "1. D. A. Steck, *Rubidium 87 D Line Data*, revision 2.3.4 (2025).\n"
            "2. G. P. Barwood et al., Appl. Phys. B **53**, 142 (1991).\n"
            "3. S. Bize et al., Europhys. Lett. **45**, 558 (1999)." % (chapter, figure, k.D1_F_TEXT, k.D1_WAVELENGTH_TEXT, k.GROUND_HFS_TEXT))


def _listed(items):
    """items as a list in prose, the last two joined by and"""
    return items[0] if len(items) == 1 else "%s and %s" % (", ".join(items[:-1]), items[-1])


def _chapter_folders(root):
    """the folders of the chapters in reading order: the theory (THEORY), then the numbered chapters NN_name"""
    return ([THEORY] if os.path.isdir(places.folder(root, THEORY)) else []) + places.numbered(root)


def chapter_number(folder):
    """the number of a chapter as its pages write it: T for the theory, 7 for the folder 07_name"""
    return "T" if folder == THEORY else str(int(folder[:2]))


def _title(path):
    """the title of a page: its first line without the marks of the heading"""
    with open(path, encoding="utf-8") as f:
        return f.readline().lstrip("#").strip()


def is_split(directory):
    return os.path.isdir(os.path.join(directory, DETAILS))


def details_pages(directory):
    """the pages of the details/ folder of a split chapter, in the order of its bar"""
    d = os.path.join(directory, DETAILS)
    names = [f for f in os.listdir(d) if f.endswith(".md")] if os.path.isdir(d) else []
    key = lambda f: (0, DETAILS_FIRST.index(f)) if f in DETAILS_FIRST else (2, DETAILS_LAST.index(f)) if f in DETAILS_LAST else (1, f)
    return [os.path.join(DETAILS, f) for f in sorted(names, key=key)]


def part_pages(directory):
    """the part pages of a chapter that exist (PART_PAGES), in reading order; none for a chapter whose text stands in README.md"""
    names = PART_PAGES.get(os.path.basename(os.path.abspath(directory)), ())
    return [p for p in names if os.path.exists(os.path.join(directory, p))]


def details_label(directory, page):
    """the name of a page of a chapter beside its README.md, in the bar and in the index: the part of its title after the colon, the title
    of a part page, or Appendix and Validation"""
    name = os.path.basename(page)
    if name in DETAILS_LAST:
        return name[:-3].capitalize()
    t = _title(os.path.join(directory, page))
    t = t.split(": ", 1)[1] if ": " in t else t
    return t[:1].upper() + t[1:]


def nav_block(directory, page="README.md"):
    """the navigation line at the top of a page of a chapter: the previous and the next chapter, the list of all chapters, the index of
    the repository and, on its appendix and validation, the chapter page. In a chapter with part pages (PART_PAGES) the parts are read in
    order between README.md and the next chapter: the README.md leads to the first part, and each part page leads back to the part
    before it, or to README.md for the first, and on to the next part, or to the next chapter for the last"""
    root, here = places.top(directory), os.path.basename(os.path.abspath(directory))
    chapters = _chapter_folders(root)
    k = chapters.index(here)
    up = "../" * (page.count("/") + places.path(here).count("/") + 1)
    to = lambda ch: posixpath.relpath(places.path(ch), posixpath.dirname(places.path(here) + "/" + page))
    title = lambda ch: _title(os.path.join(places.folder(root, ch), "README.md"))
    own = part_pages(directory)
    nxt = ["[%s →](%s/README.md)" % (title(chapters[k + 1]), to(chapters[k + 1]))] if k + 1 < len(chapters) else []
    if page in own:
        i = own.index(page)
        back = ["[← %s](README.md)" % title(chapters[k])] if i == 0 else \
            ["[← %s](%s)" % (details_label(directory, own[i - 1]), own[i - 1]), "[%s](README.md)" % title(chapters[k])]
        ahead = ["[%s →](%s)" % (details_label(directory, own[i + 1]), own[i + 1])] if i + 1 < len(own) else nxt
        return " · ".join(back + ["[All chapters](%s%s)" % (up, CHAPTER_LIST), "[Index](%s%s)" % (up, INDEX)] + ahead)
    parts = ["[← %s](%s/README.md)" % (title(chapters[k - 1]), to(chapters[k - 1]))] if k > 0 else []
    if page != "README.md":
        parts.append("[%s](%sREADME.md)" % (title(chapters[k]), "../" * page.count("/")))
    parts += ["[All chapters](%s%s)" % (up, CHAPTER_LIST), "[Index](%s%s)" % (up, INDEX)]
    if page == "README.md" and own:
        parts.append("[%s →](%s)" % (details_label(directory, own[0]), own[0]))
    else:
        parts += nxt
    return " · ".join(parts)


def parts_block(directory):
    """the list of the part pages of a chapter (PART_PAGES), near the top of its README.md, each named by its title after the colon
    (details_label)"""
    return "**Parts:** " + " · ".join("[%s](%s)" % (details_label(directory, p), p) for p in part_pages(directory))


def bar_block(directory):
    """the bar of the details pages of a split chapter, near the top of its README.md"""
    return "**Details:** " + " · ".join("[%s](%s)" % (details_label(directory, p), p) for p in details_pages(directory))


def result_block(results, previous, chapter, table=True):
    """the main result of a chapter, in one plain paragraph below its introduction: <n> after 10 ms at the optimum from the default initial
    temperature and the population of the axial ground level; from chapter 2 on, what the refinement of the chapter does by itself, at the
    settings of the previous optimum, and what re-optimizing the settings then gives. With table, it points to Table N.1, the
    settings of the optimum"""
    from . import optimize as O
    o = O.load(results, "optimum.json")
    text = ("With the settings optimized for the initial temperature of %s (radial/axial), the mean axial occupation ⟨n⟩ falls from %.3f to "
            "%s in 10 ms. After 10 ms %s of the atoms%s are in the axial ground level." % (temperature("default"), o["nbar_start"],
                                                                                    nval(o["n_10ms"]),
                                                                                    ground(o["P0_10ms"] if "P0_10ms" in o else o["populations"][-1][0]),
                                                                                    " of the cloud" if chapter >= 8 else ""))
    if previous is None or not os.path.exists(os.path.join(previous, "optimum.json")):           # chapter 1 has no previous optimum
        return text
    prev = O.load(previous, "optimum.json")
    path = os.path.join(results, "previous.json")
    held = os.path.exists(path) and "held_tones" in O.load(results, "previous.json")
    before, alone = prev["n_10ms"], previous_value(results, o)
    ratio = alone / before
    by = ("by %s percent" % percent_text(abs(100 * (ratio - 1))) if 0.5 < ratio < 2 else
          "by a factor of %s" % factor(ratio if ratio > 1 else 1 / ratio))
    return text + (" At the %s of the optimum of chapter %d, the refinement of this chapter alone %s ⟨n⟩ after 10 ms %s. ⟨n⟩ after 10 ms "
                   "goes from %s to %s, and re-optimizing the settings brings it to %s%s."
                   % ("laser frequencies and the field" if held else "settings", chapter - 1, "raises" if ratio > 1 else "lowers",
                      by, nval(before), nval(alone), nval(o["n_10ms"]), " (Table %d.1)" % chapter if table else ""))


def percent_text(x):
    """a change in percent in words: two significant figures, at least the units"""
    return "%.0f" % x if x >= 9.5 else "%.1f" % x


_HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*$")


def slug(text):
    """the anchor that GitHub gives a heading: lower case, without punctuation, spaces as hyphens"""
    return re.sub(r"[^\w\- ]", "", text.strip().lower()).replace(" ", "-")


def _sections(text):
    """(level, heading, anchor) of every heading of a page outside its code blocks, with GitHub's numbering of repeated anchors"""
    out, seen, code = [], {}, False
    for line in text.split("\n"):
        if line.startswith("```"):
            code = not code
        m = None if code else _HEADING.match(line)
        if m:
            a = slug(m.group(2))
            n = seen.get(a, 0)
            seen[a] = n + 1
            out.append((len(m.group(1)), m.group(2), a if n == 0 else "%s-%d" % (a, n)))
    return out


def contents_block(path):
    """the contents of a details page: a link to each of its sections"""
    with open(path, encoding="utf-8") as f:
        sections = [(h, a) for level, h, a in _sections(f.read()) if level == 2]
    return "**Contents:** " + " · ".join("[%s](#%s)" % (h, a) for h, a in sections)


def chapter_pages(directory):
    """the pages of a chapter, in reading order: its README.md, its part pages (PART_PAGES), and its details pages or its appendix and
    validation"""
    rest = details_pages(directory) if is_split(directory) else [f for f in ("APPENDIX.md", "VALIDATION.md")
                                                                 if os.path.exists(os.path.join(directory, f))]
    return ["README.md"] + part_pages(directory) + rest


CAPTION = re.compile(r"^\*(?:__)?(Fig\.|Table) (V?(?:\d+|T)\.\d+)\. (.*?)\*?$")     # a figure's caption opens with its bold title
QUESTIONS = (            # (question, the generated blocks or headings that answer it, in order of preference, and a page of the repository)
    ("optimum settings", ("optimum", "optima", "settings", "options"), None),
    ("Rabi frequencies and detunings of every transition", ("transitions", "optimum"), None),
    ("light shifts and scattering rates", ("processes_text", "processes"), None),
    ("Fano profile and the two Λ systems", ("fano_text", "fano"), None),
    ("magnetic field and field noise", ("field_text", "field", "#the magnetic field"), None),
    ("initial temperatures and initial states", ("starts_text", "starts", "reach"), ("docs/LIMITATIONS.md#approximations-and-initial-temperatures", "the weight of the approximations")),
    ("convergence and numerical checks", ("truncation", "routes", "numerics", "fast"), None),
    ("reproduction commands", ("#reproduction",), ("docs/REPRODUCTION.md", "all chapters")),
    ("apparatus parameters", ("parameters",), ("docs/APPARATUS.md", "apparatus")),
)


def _first_sentence(text):
    """the first sentence of a caption, which may hold abbreviations and decimal numbers"""
    m = re.search(r"(?<!\bFig)(?<!\bFigs)(?<!\bEq)(?<!\bEqs)(?<!\bSect)(?<!\be\.g)(?<!\bi\.e)\.(\s+(?=[A-Z(⟨|])|$)", text)
    return text[:m.start() + 1] if m else text


def index_content(root):
    """the generated parts of INDEX.md: every chapter with its pages, the pages that answer common questions, and the figures of every chapter with their titles"""
    chapters, questions, figures = [], {q: [] for q, _, _ in QUESTIONS}, {}
    for ch in _chapter_folders(root):
        d, link = places.folder(root, ch), "../" + places.path(ch)                          # INDEX.md is in docs/
        if not os.path.exists(os.path.join(d, "README.md")):
            continue
        number = chapter_number(ch)
        pages = chapter_pages(d)
        found = {}                                       # generated block or heading -> (page, anchor), first occurrence
        for p in pages:
            with open(os.path.join(d, p), encoding="utf-8") as f:
                text = f.read()
            anchor = ""
            secs = iter(_sections(text))
            code = False
            for line in text.split("\n"):
                if line.startswith("```"):
                    code = not code
                if not code and _HEADING.match(line):
                    level, h, a = next(secs)
                    anchor = "#" + a
                    bare = re.sub(r"^(?:\d+(?:\.\d+)*|T(?:\.\d+)+)\.?\s+", "", h)          # the heading without its number, 7.2 or T.11
                    found.setdefault("#" + bare.lower(), (p, anchor))
                m = re.match(r"<!-- begin (\S+) -->", line)
                if m:
                    found.setdefault(m.group(1), (p, anchor))
                c = CAPTION.match(re.sub(r"<!--v:\S+?-->(.*?)<!--/v-->", r"\1", line).strip())      # the values of a caption as text
                if c and c.group(1) == "Fig.":           # the title of a figure, or the first sentence of its caption, without the links
                    first = c.group(3).split(".__")[0] if ".__" in c.group(3) else _first_sentence(c.group(3).strip("*").replace("__", "")).rstrip(".")
                    figures.setdefault(c.group(2), (re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", first), "%s/%s%s" % (link, p, anchor)))
        labels = [details_label(d, p) for p in pages[1:]]          # Appendix and Validation, a details page or a part by its title
        chapters.append("- [%s](%s/README.md)%s" % (_title(os.path.join(d, "README.md")), link, ": " + " · ".join(
            "[%s](%s/%s)" % (_lowered(label), link, p) for label, p in zip(labels, pages[1:])) if labels else ""))
        for q, keys, _ in QUESTIONS:
            hit = next((found[k] for k in keys if k in found), None)
            if hit:
                questions[q].append("[%s](%s/%s%s)" % (number, link, hit[0], hit[1]))
    order = lambda n: tuple(int(x) if x.isdigit() else -1 for x in re.split(r"[.V]", n) if x)       # T, the theory, before 1
    rows = []
    for q, _, extra in QUESTIONS:
        cell = " · ".join(questions[q]) + (" · [%s](%s)" % (extra[1], os.path.basename(extra[0])) if extra else "")
        rows.append("- %s: %s" % (q[:1].upper() + q[1:], cell))
    of = lambda n: re.split(r"[.]", n.lstrip("V"))[0]                                             # the chapter of a figure, T for the theory
    fig_rows = []
    for ch in dict.fromkeys(of(n) for n in sorted(figures, key=lambda n: order(n)[0])):
        own = sorted((n for n in figures if of(n) == ch), key=lambda n: (n.startswith("V"), order(n)))
        fig_rows.append("- %s: %s" % ("Theory" if ch == "T" else "Chapter " + ch, " · ".join("[%s](%s) %s" % (n, figures[n][1], figures[n][0]) for n in own)))
    return dict(chapters="\n".join(chapters), questions="\n".join(rows), figures="\n".join(fig_rows)), {}


LINK_TARGET = re.compile(r"(\]\()([^)\s]+)(\))")       # the target of a markdown link or image
_SPLIT_PAGE = re.compile(r"^(.*/\d\d_[^/]+)/%s/([^/]+\.md)$" % DETAILS)


def located(directory, page):
    """where a page named in the split layout of a chapter (details/X.md) stands in a chapter folder without details/: its appendix and its
    validation in the chapter folder itself, every other page in README.md, which holds their text with the figures. A page joined with
    the separator of Windows is read with /"""
    page = page.replace(os.sep, "/")
    if not page.startswith(DETAILS + "/") or os.path.exists(os.path.join(directory, page)):
        return page
    name = os.path.basename(page)
    return name if name in DETAILS_LAST else "README.md"


def moved_page(path):
    """the absolute path at which a page of the split layout of any chapter now stands (located), or path itself"""
    m = _SPLIT_PAGE.match(path.replace(os.sep, "/"))
    if not m or os.path.exists(path):
        return path
    return os.path.normpath(os.path.join(m.group(1), m.group(2) if m.group(2) in DETAILS_LAST else "README.md"))


def relink(text, source, dest, anchors=None):
    """text written for the page at the absolute path source, with its relative links and images rewritten for the page dest, and every
    link into a details/ folder of the split layout taken to where that page now stands (moved_page). A link to the page dest itself becomes
    a link to its anchor; a link without an anchor to a page whose text README.md now holds takes the anchor of that text's section from
    anchors (old absolute path -> anchor), and is refused without one"""
    dest = os.path.normpath(dest)

    def sub(m):
        target = m.group(2)
        if "://" in target or target.startswith(("#", "mailto:")):
            return m.group(0)
        path, _, anchor = target.partition("#")
        old = os.path.normpath(os.path.join(os.path.dirname(source), path)) if path else source
        new = moved_page(old)
        if new != old and not anchor and new.endswith("README.md") and os.path.basename(old) != "README.md":
            if not anchors or old not in anchors:
                raise ValueError("a link to %s, whose text README.md now holds, needs an anchor" % old)
            anchor = anchors[old]
        if new == dest:
            return m.group(1) + ("#" + anchor if anchor else os.path.basename(dest)) + m.group(3)
        link = os.path.relpath(new, os.path.dirname(dest)).replace(os.sep, "/")      # a link of the page, also when written on Windows
        return m.group(1) + link + ("#" + anchor if anchor else "") + m.group(3)
    return LINK_TARGET.sub(sub, text)


def fold(directory, content):
    """the content of a chapter whose text stands in README.md, its appendix and its validation (no folder details/), from a content written
    for the split layout (core.pages, split=True): every page of details/ goes to where it now stands (located), its generated parts with
    their links rewritten (relink); on README.md, a part that a page of details/ gives in full (NAME beside NAME_text) is left out, and so is
    the bar of the details pages. Two pages that give one value differently are refused"""
    if is_split(directory):
        return content
    out, origin = {}, {}
    full = {name for blocks, _ in content.values() for name in blocks}
    # README.md first: a chapter that shares one dict of values among its pages writes a value with links for the page of details/ that
    # shows it, whose rewritten value then replaces that of README.md
    for page in sorted(content, key=lambda p: p != "README.md"):
        blocks, values = content[page]
        dest = located(directory, page)
        src, dst = os.path.join(directory, page), os.path.join(directory, dest)
        if page == "README.md":
            blocks = {k: v for k, v in blocks.items() if k + "_text" not in full and k != "bar"}
        moved = lambda s: relink(s, src, dst) if src != dst else s
        b, v = out.setdefault(dest, ({}, {}))
        for kind, have, given in (("block", b, blocks), ("value", v, values)):
            for k, s in given.items():
                s = moved(s)
                if k in have and have[k] != s and origin[(dest, kind, k)] != "README.md":
                    raise ValueError("the %s %s differs between the pages folded into %s" % (kind, k, dest))
                have[k] = s
                origin[(dest, kind, k)] = page
    return out


def form_content(directory, content, problem, results, previous, chapter, own_result=False, unshifted=False):
    """the blocks of the page form added to the content of a chapter (content as for sync_all, written for the split layout and folded into
    the pages that stand, fold): on README.md the navigation, the contents, or the list of the parts in a chapter with part pages, and the
    result; on its part pages, its appendix and its validation the navigation and their contents; on the page of the level scheme the table
    of its transitions. With own_result, the result that the content of README.md already holds is kept (chapter 10, trajectories_result,
    whose means carry their standard errors). With unshifted, the notes of the table of the transitions say that the chapter takes the
    transitions without field and trap light (transitions_block)"""
    from . import optimize as O
    out = fold(directory, dict(content))
    optimum = results is not None and os.path.exists(os.path.join(results, "optimum.json"))   # the theory has none
    scheme = located(directory, os.path.join(DETAILS, "MODEL.md"))
    for p in chapter_pages(directory):
        blocks, values = out.get(p, ({}, {}))
        blocks = dict(blocks, nav=nav_block(directory, p))
        if p == "README.md" and is_split(directory):
            blocks["bar"] = bar_block(directory)
        elif p == "README.md" and part_pages(directory):
            blocks["parts"] = parts_block(directory)
        else:
            blocks["contents"] = contents_block(os.path.join(directory, p))
        if p == "README.md" and optimum and not (own_result and "result" in blocks):
            blocks["result"] = result_block(results, previous, chapter)
        if p == scheme and optimum and chapter == 3:                                             # the chapter that draws the manifold first
            o = O.load(results, "optimum.json")
            blocks["transitions"] = transitions_block(problem, problem.settings(np.array(o["refinement"]["x"])), chapter, o.get("internal_10ms"),
                                                      unshifted=unshifted)
        out[p] = (blocks, values)
    return out
