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
split, every function returns a single block. A chapter may also ask for figures in place of tables, in the same two blocks: the light
shifts and the scattering of the clock states (processes_block), the optimum of each initial temperature (starts_block), the initial
internal states (start_states_block) and the validation (convergence_blocks), and the field section without its table of the noise averages
(field_block, table=False); core.figures draws each of them.

A chapter listed in PART_PAGES names its pages directly. Its README.md gives an overview and the list of the parts (parts_block), and each
part stands whole on a page of its own, with its navigation and its contents. The theory (folder THEORY) is read before the numbered
chapters NN_name and carries the letter T in place of a number: its sections, equations, figures and tables are T.1, T.2, ...
"""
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


def summary_table(opt, prev, previous_n10, chapter, extra=()):
    """the table of the README.md of a split page: the optimum of the previous chapter (prev) and that of this chapter (opt) side by side,
    with <n> after 10 ms at the first in the model of either chapter, previous_n10 being its value in this model (previous_value), and the
    settings that the laboratory sets, which the tones of an optimum keep in either model (core.manifold.run_previous with previous).
    extra names the rows that a chapter adds to the default ones: "field", the axial field of either chapter also where it is held at the
    clock field or absent, as in optimum_table; "modulators", the settings of the modulators with a dash for a previous chapter that has
    none; "repumpers", the detunings of the two repumpers from their transitions to F′ = 1; "tones", the Rabi frequency and power of every
    tone that the chapter sets independently (chapters 1 to 3, TONE_ROWS), with a dash for a tone that the previous chapter does not have.
    With prev None (chapter 1, which has no previous chapter) the table holds the optimum of this chapter alone"""
    if prev is None:
        b = opt["settings"]
        rows = ["| | optimum of chapter %d |" % chapter, "|---|---|", "| ⟨n⟩ after 10 ms, model of chapter %d | %s |" % (chapter, nval(opt["n_10ms"])),
                "| detuning of the control Δ/2π | %.1f MHz |" % b["Delta_MHz"],
                "| two-photon detuning of the tones δ/2π | %s kHz |" % signed(b["delta_kHz"], 1)]
        return "\n".join(rows + (tone_rows([b]) if "tones" in extra else []))
    a, b = prev["settings"], opt["settings"]
    both = lambda f: "%s | %s" % (f(a), f(b))
    rows = ["| | optimum of chapter %d | optimum of chapter %d |" % (chapter - 1, chapter), "|---|---|---|",
            "| ⟨n⟩ after 10 ms, model of chapter %d | %s | — |" % (chapter - 1, nval(prev["n_10ms"])),
            "| ⟨n⟩ after 10 ms, model of chapter %d | %s | %s |" % (chapter, nval(previous_n10), nval(opt["n_10ms"])),
            "| detuning of the control Δ/2π | %s |" % both(lambda s: "%.1f MHz" % s["Delta_MHz"]),
            "| two-photon detuning of the tones δ/2π | %s |" % both(lambda s: "%s kHz" % signed(s["delta_kHz"], 1))]
    if "B_G" in a and "B_G" in b:
        rows.append("| axial magnetic field B | %s |" % both(lambda s: field_text(s["B_G"])))
    elif "field" in extra:
        def field(q):
            B = q["settings"].get("B_G", q.get("model", {}).get("B_G"))
            return field_text(B) if "B_G" in q["settings"] else "%s G, held at the clock field" % signed(B, 3) if B else "none"
        rows.append("| axial magnetic field B | %s | %s |" % (field(prev), field(opt)))
    modulators = [("EOM: frequency f_EOM, index β", lambda s: "%.0f MHz, %.3f" % (s["eom_MHz"], s["beta"])),
                  ("frequency shift f_A of the AOM, its drive frequency \\|f_A\\|/2",
                   lambda s: "%s MHz, %.0f MHz" % (signed(s["aom_MHz"], 0), abs(s["aom_MHz"]) / 2)),
                  ("back-reflection R", lambda s: "%.2f" % s["R"]),
                  ("forward power at the atoms", lambda s: "%.3f µW" % s["P_forward_uW"])]
    if "aom_MHz" in a and "aom_MHz" in b:
        rows += ["| %s | %s |" % (label, both(f)) for label, f in modulators]
    elif "modulators" in extra and "aom_MHz" in b:
        rows += ["| %s | — | %s |" % (label, f(b)) for label, f in modulators]
    if "repumpers" in extra:
        detuning = lambda s, k: signed(s["rep%d_MHz" % k] if "rep%d_MHz" % k in s else s["rep%d_detuning_MHz" % k], 1)
        rows.append("| repumpers: detunings from \\|1,+1⟩ → \\|1′,0⟩ and \\|2,−1⟩ → \\|1′,0⟩ | %s |"
                    % both(lambda s: "%s MHz, %s MHz" % (detuning(s, 1), detuning(s, 2))))
    if "tones" in extra:
        rows += tone_rows([a, b])
    return "\n".join(rows)


# the tones that chapters 1 to 3 set independently, for summary_table (extra "tones"): the label of the row, the setting that a chapter with the
# tone holds, and its value
TONE_ROWS = (("control: Ω_c/2π, power", "Omega_c_MHz", lambda s: "%.2f MHz, %.2f µW" % (s["Omega_c_MHz"], s["P_control_uW"])),
             ("probe: Ω_p/2π, power", "Omega_p_MHz", lambda s: "%.3f MHz, %.2f nW" % (s["Omega_p_MHz"], 1e3 * s["P_probe_uW"])),
             ("F = 1 repumper: detuning from \\|1,+1⟩ → \\|1′,0⟩, Ω/2π, power", "rep1_rabi_MHz",
              lambda s: "%s MHz, %.3f MHz, %.2f nW" % (signed(s["rep1_MHz"], 2), s["rep1_rabi_MHz"], 1e3 * s["P_rep1_uW"])),
             ("F = 2 repumper: detuning from \\|2,−1⟩ → \\|1′,0⟩, Ω/2π, power", "rep2_rabi_MHz",
              lambda s: "%s MHz, %.3f MHz, %.2f nW" % (signed(s["rep2_MHz"], 2), s["rep2_rabi_MHz"], 1e3 * s["P_rep2_uW"])))


def tone_rows(columns):
    """the rows of TONE_ROWS for the settings of each column, for every tone that the last column has, with a dash where a column has none"""
    return ["| %s | %s |" % (label, " | ".join(f(s) if key in s else "—" for s in columns)) for label, key, f in TONE_ROWS if key in columns[-1]]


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
        "| emission pattern with 16 instead of 8 Gauss–Legendre nodes | relative change %s of ⟨n⟩ after 10 ms and %s of the stationary "
        "⟨n⟩ |" % (sci(rel(v["nodes"]["n_10ms"], opt["n_10ms"]), 1), sci(rel(v["nodes"]["n_ss"], opt["n_ss"]), 1)),
        "| %s an equal mixture of \\|g₁⟩ and \\|g₂⟩ instead of \\|g₁⟩ | ⟨n⟩ after 10 ms changes by %s percent |"
        % ("initial internal state" if split else "start in", signed(100 * (v["start"]["n_10ms"] / opt["n_10ms"] - 1), 1)),
        "| Krylov space of 36 instead of 24 vectors | relative change %s of ⟨n⟩ after 10 ms |" % sci(rel(v["krylov"]["n_10ms"], opt["n_10ms"]), 1),
        "| stationary state from the Krylov space at N = %d instead of the direct solution at N = 20 | relative change %s |"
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
        "| emission pattern with 16 instead of 8 Gauss–Legendre nodes | relative change %s of ⟨n⟩ after 10 ms |" % sci(rel(v["nodes"], n_kept), 1),
        "| Krylov space of 36 instead of 24 vectors | relative change %s of ⟨n⟩ after 10 ms |" % sci(rel(v["krylov"], n_kept), 1),
        "| stationary state at 29 instead of 20 axial levels | relative change %s of the stationary ⟨n⟩ |"
        % sci(rel(v["stationary N=29"], opt["n_ss"]), 1),
        "| recomputation of the optimum from the stored settings | agreement within 10⁻⁶ |"])
    if quadrature is not None:                 # the cloud of chapter 8: its radial quadrature with twice the radii
        routes += ("\n| radial quadrature of the cloud with %d instead of %d radii | relative change %s of ⟨n⟩ after 10 ms and %s of the "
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
    from . import figures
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


def cloud_field_values(root):
    """the moving cloud of the D1 line at high field against that near zero field (chapter 11): the ratio of <n> after 10 ms, and the atoms lost, with the
    largest change of <n> near zero field while the field errs by up to 20 mG, and <n> at the clock field with the pump of the second drive (chapter 13)"""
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


def design_content(root):
    """the numbers of DESIGN.md on the sign of the field, at the optimum of chapter 7: the change of the two-photon frequency of the clock
    pair and the two-photon detuning of the second Lambda system from it, at the field of the optimum and reversed, from the
    diagonalization at the depth of the lattice, and <n> after 10 ms at both fields with the tones held at their frequencies at the optimum
    (core.manifold.run_field_fixed); the effect of the sidebands of the electro-optic modulator that the model omits (sidebands.json); and
    those of gravity along the vertical fiber (core.trap.gravity)"""
    from . import optimize as O, structure, trap, constants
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
                  high_factor=factor(high["n_10ms"] / opt7["n_10ms"]),
                  noise_axial7="%.0f" % noise_doubling(field7, opt7["n_10ms"], "axial"),
                  cross_axial="%.0f" % noise_crossing(field7, opt7["n_10ms"], high["n_10ms"], "axial"),
                  cross_iso="%.0f" % noise_crossing(field7, opt7["n_10ms"], high["n_10ms"], "isotropic"))
    if os.path.exists(os.path.join(results, "highfield.json")):         # its tolerance with the tones held, and the field reversed
        hf = O.load(results, "highfield.json")
        values.update(highfield_values(hf))
    values.update({k: v for k, v in designs_content(root)[1].items() if k in ("design_now", "design_later")})   # the choice of the line (Transition)
    r8 = os.path.join(places.folder(root, "08_cloud"), "results")                    # the two optima for the cloud across the core, chapter 8
    if os.path.exists(os.path.join(r8, "optimum_highfield.json")):
        low8, high8 = O.load(r8, "optimum.json"), O.load(r8, "optimum_highfield.json")
        values.update(low8_n="%.2f" % low8["n_10ms"], high8_n="%.2f" % high8["n_10ms"], high8_B=field_text(high8["settings"]["B_G"]),
                      high8_factor=factor(high8["n_10ms"] / low8["n_10ms"]),
                      high8_ratio="%.2f" % (constants.MU_B_MHZ_PER_G * abs(high8["settings"]["B_G"]) / high8["settings"]["Delta_MHz"]))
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
    Tr, Tz = config.STARTS["default"]               # two atoms in one site, at the default initial temperature and in the axial ground state,
    collide = {"thermal": trap.pair_collision_time_s(Tr, Tz), "ground": trap.pair_collision_time_s(Tr, 0.0)}    # and one atom of four
    values.update(pair_thermal="%.2f" % collide["thermal"], pair_ground="%.2f" % collide["ground"],
                  pair_factor="%.0f" % (collide["ground"] / (1e-3 * config.COOLING_TIME_MS)),
                  pair4_thermal="%.2f" % (collide["thermal"] / 3), pair4_ground="%.2f" % (collide["ground"] / 3),
                  pair4_factor="%.0f" % (collide["ground"] / 3 / (1e-3 * config.COOLING_TIME_MS)),
                  radial_kHz="%.1f" % trap.radial_frequency_kHz())
    tr = O.load(results, "transfer.json")           # the settings found at 200/30 uK, from the colder and the hotter start
    values.update(transfer_nc="%.2f" % O.load(results, "optimum_colder.json")["nbar_start"], transfer_c=nval(tr["colder"]),
                  transfer_nh="%.2f" % O.load(results, "optimum_hotter.json")["nbar_start"], transfer_h=nval(tr["hotter"]),
                  own_c=nval(O.load(results, "optimum_colder.json")["n_10ms"]), own_h=nval(O.load(results, "optimum_hotter.json")["n_10ms"]))
    g = trap.gravity()
    values.update(gravity_site="%.2f" % g["site_kHz"], gravity_nu="%.0f" % trap.axial_frequency_kHz(), gravity_depth="%.2f" % U,
                  gravity_sag="%.1f" % g["sag_pm"], gravity_coupling="%.0f" % g["coupling_Hz"], gravity_x0="%.1f" % g["x0_nm"],
                  gravity_barrier=sci(g["barrier"], 0))
    return {}, values


def _with_kept(left):
    """the fractions that the population of the cloud leaves out (core.cloud.left_out), with the fraction it keeps, (1 - unbound)(1 - beyond)"""
    return dict(left, kept=left.get("kept", (1 - left["unbound"]) * (1 - left["beyond"])))


# The chapters in parts, for the table of the chapters in the README of the repository (chapters_block). A part is (title, the sentence
# that says what it does and from which model it starts, its chapters). A chapter done is its folder, a planned chapter its title; each
# carries the sentence that says what it adds to the model and why. Planned chapters are numbered in order after the last folder.
PARTS = (
    ("Part I. EIT cooling of one atom on the fiber axis",
     "From the closed forms of a three-level atom to the sixteen D1 sublevels driven by the tones of one laser, in the field and the "
     "lattice light. Chapters 3 to 5 treat the second Λ system incoherently. At the zero field of chapters 3 and 4 it is resonant with the "
     "first, and chapter 6 treats it coherently.",
     (THEORY, "01_three_level", "02_lattice_motion", "03_d1_manifold", "04_eom_aom", "05_stark_zeeman")),
    ("Part II. Dark states and the magnetic field",
     "From chapter 6, the magnetic field along the fiber becomes a setting of the search. Chapter 6 treats the second Λ system coherently, "
     "and chapter 7 adds the paths through F′ = 1.",
     ("06_second_dark_state", "07_f1_interference")),
    ("Part III. A thermal cloud in the core",
     "From chapter 8, the atoms spread across the core. There the lattice is shallower and the cooling light weaker.",
     ("08_cloud", "09_radial_motion", "10_trajectories")),
    ("Part IV. The D2 line and optical pumping",
     "The same four tones on the D2 line, compared with the D1 line on the axis and in the moving cloud. Further light then empties |1,0⟩ and "
     "|1,+1⟩ into the clock pair. The values are those of the moving cloud, on the D2 line for chapters 11 and 13 and on the D1 line with the "
     "pump laser for chapter 12.",
     ("11_d2_line", "12_pump_laser", "13_second_drive")),
    ("Part V. Additional coupling mechanisms",
     "From the end of Part IV, the reference design. Each chapter adds one effect that the model still omits, from the interference of the "
     "decay channels to the scattering of the lattice light.",
     (("Interference of the decay channels", "decay_interference"),
      ("The other sidebands of the EOM", "modulator_sidebands"),
      ("Photon scattering from the lattice", "lattice_scattering"))),
    ("Part VI. Engineering the light and the trap",
     "In the cloud ⟨n⟩ after 10 ms is {cloud_factor} times that of one atom on the axis. The two differ in their start, their motion and "
     "their settings. The profile of the light matters at fixed settings. At the optimum of chapter 8 an atom at rest {c8_r} µm off the "
     "axis reaches ⟨n⟩ = {c8_n} after 10 ms. With the light of the axis there it reaches {c8_uniform}. "
     "The first two chapters vary the initial temperature of the cloud and the back-reflection of the cooling light, which no "
     "measurement fixes yet. Each later variant changes one element of the apparatus, first the light and then the trap. The measured "
     "mode and the flat profiles form a chain, and the other variants branch from Part IV.",
     (("Initial temperature of the cloud", "initial_temperature"),
      ("Back-reflection of the cooling light", "back_reflection"),
      ("The measured guided mode", "measured_mode"),
      ("Flat profile of one cooling beam", "flat_one_beam"),
      ("Flat profiles of both cooling beams", "flat_both_beams"),
      ("Flat lattice", "flat_lattice"),
      ("Elliptical polarization", "elliptical_polarization"),
      ("Probe and control separated before the fiber", "separated_probe_control"),
      ("Fiber with a 10 µm mode", "fiber_10um"),
      ("Lattice power", "lattice_power"),
      ("Lattice in the LP02 mode", "lattice_lp02"),
      ("Shorter lattice wavelength", "shorter_lattice_wavelength"))),
    ("Part VII. Alternative cooling schemes and subsequent manipulation",
     "Starting from Part IV, each scheme is optimized with its own settings in the same apparatus and compared with the clock scheme. "
     "Delta-kick cooling then narrows the axial momentum of the atoms released along the fiber.",
     (("Transverse stretched Λ system", "transverse_stretched"),
      ("Stretched states and swapped roles", "stretched_swapped"),
      ("Double EIT in a tripod and a quadrupod", "double_eit"),
      ("Raman and degenerate Raman sideband cooling", "raman_sideband"),
      ("⁸⁵Rb on the D1 line", "rb85"),
      ("Cesium on the D1 line", "cs"),
      ("Delta-kick cooling", "delta_kick"),
      ("Comparison with free space and with other fiber experiments", "comparisons"))),
    ("Part VIII. Refinements of the reference design",
     "From chapter 10. Two or three tones on the acousto-optic modulator may bring the cloud closer to one atom on the axis. The excited state, "
     "which the lattice repels, moves in its own potential.",
     (("Two tones on the AOM", "two_aom_tones"),
      ("Anti-trapped excited state", "anti_trapped_excited_state"))),
)
PLANNED_DIR = "docs/planned"       # the page of each planned chapter: what it asks and how it will answer, before its computations
# the base of each planned part, in the list of docs/planned/README.md
PLANNED_BASES = {"Part V": "each from the end of Part IV, the reference design",
                 "Part VI": "the initial temperature and the back-reflection, then one change of the apparatus each against a stated base "
                            "in Part IV",
                 "Part VII": "each optimized with its own settings, from Part IV",
                 "Part VIII": "each from chapter 10"}


def done_chapters():
    """the folders of the numbered chapters done, in the order of PARTS, without the theory. The counts and the numbers of the README come
    from PARTS alone, so that a chapter folder that PARTS does not list yet changes neither"""
    return [entry for _, _, chapters in PARTS for entry in chapters if not isinstance(entry, tuple) and entry != THEORY]


def planned_pages():
    """(number, title, path) of every planned chapter, numbered after the last chapter done, in the order of PARTS"""
    number = int(done_chapters()[-1][:2])
    out = []
    for _, _, chapters in PARTS:
        for entry in chapters:
            if isinstance(entry, tuple):
                number += 1
                out.append((number, entry[0], "%s/%02d_%s.md" % (PLANNED_DIR, number, entry[1])))
    return out


def planned_index():
    """the list of docs/planned/README.md: each planned part of PARTS with its base (PLANNED_BASES) and its chapters, numbered and linked as on
    the README, so that the two lists cannot differ"""
    planned = {title: (number, path) for number, title, path in planned_pages()}
    out = []
    for title, _, chapters in PARTS:
        if not all(isinstance(c, tuple) for c in chapters):
            continue
        base = PLANNED_BASES.get(title.split(". ", 1)[0])
        out += ["**%s**%s" % (title, " (%s)" % base if base else ""), "", "| Chapter |", "| --- |"]
        out += ["| [%d. %s](%s) |" % (planned[t][0], t, os.path.basename(planned[t][1])) for t, _ in chapters] + [""]
    return "\n".join(out[:-1])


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


def chapters_block(root, planned_parts=False):
    """the chapters of the README of the repository, one table for each part: for the parts done, each chapter with <n> after 10 ms at its
    own optimum from the default initial temperature, the population outside the axial ground level there, 1 - P0, and the initial
    temperatures it has been optimized for; for the planned parts (planned_parts=True), the title of each chapter, linked to its page in
    planned/"""
    from . import optimize as O, parameters as par
    planned = {title: (number, path) for number, title, path in planned_pages()}
    axis, cloud = (O.load(os.path.join(places.folder(root, ch), "results"), "optimum.json")["n_10ms"] for ch in ("07_f1_interference", "10_trajectories"))
    sites = O.load(os.path.join(places.folder(root, "08_cloud"), "results"), "sites.json")       # the site of chapter 8 that cools best, and the same
    k = int(np.argmin([q["n_10ms"] for q in sites["sites"]]))                         # site with the light of the axis at every radius
    fill = {"{cloud_factor}": factor(cloud / axis), "{c8_r}": "%.1f" % sites["sites"][k]["r_um"],
            "{c8_n}": "%.2g" % sites["sites"][k]["n_10ms"], "{c8_uniform}": "%.2g" % sites["uniform"][k]["n_10ms"]}
    out = []
    for title, intro, chapters in PARTS:
        if len({isinstance(c, tuple) for c in chapters}) > 1:
            raise ValueError("the part %r of PARTS lists both chapter folders and planned chapters. A part lists one kind only, so a promoted "
                             "chapter goes in a part of its own (START_HERE.md, Registering the chapter)" % title)
        if all(isinstance(c, tuple) for c in chapters) != planned_parts:
            continue
        for key, value in fill.items():
            intro = intro.replace(key, value)
        out += ["### %s" % title, "", "*%s*" % intro, ""]
        if all(isinstance(c, tuple) for c in chapters):
            out += ["| | chapter |", "|--:|:--|"]
            out += ["| %d | [%s](%s) |" % (planned[t][0], t, planned[t][1]) for t, _ in chapters]
        else:
            out += ["| | chapter | ⟨n⟩ after 10 ms | 1 − P₀ | initial temperatures |", "|--:|:--|--:|--:|:--|"]
            for chapter in chapters:
                with open(os.path.join(places.folder(root, chapter), "README.md"), encoding="utf-8") as f:
                    head = f.readline().lstrip("# ").strip()
                # the theory has no number and no optimum; a numbered chapter drops the number of its title, which the first column gives
                number = "" if chapter == THEORY else "%d" % int(chapter[:2])
                head = head if chapter == THEORY else head.split(". ", 1)[1]
                results = os.path.join(places.folder(root, chapter), "results")
                n10 = P0 = temps = ""
                if os.path.exists(os.path.join(results, "optimum.json")):
                    o = O.load(results, "optimum.json")
                    n10 = nval(o["n_10ms"])
                    P0 = excited(o["P0_10ms"] if "P0_10ms" in o else o["populations"][-1][0])
                    three = all(os.path.exists(os.path.join(results, O.filename("optimum", st))) for st in ("colder", "hotter"))
                    temps = ", ".join("%g/%g" % par.STARTS[st] for st in (("colder", "default", "hotter") if three else ("default",))) + " µK"
                elif os.path.exists(os.path.join(results, "headline.json")):      # a chapter outside the progression of chapters 1 to 10
                    o = O.load(results, "headline.json")
                    n10 = "(%.1f ± %.1f) × 10⁻²" % (100 * o["n_10ms"], 100 * o["sem"]) if "sem" in o else nval(o["n_10ms"])
                    P0, temps = excited(o["P0_10ms"]), "%g/%g µK" % par.STARTS[o["start"]]
                out.append("| %s | [%s](%s/README.md) | %s | %s | %s |" % (number, head, places.path(chapter), n10, P0, temps))
        out.append("")
    return "\n".join(out).rstrip()


# the photographs of the guided 1064 nm light whose fits the pages quote (images/apparatus/profiles/NAME_widths.json)
MODE_PHOTO, MODE_PHOTO_10W = "6.5W__20", "10W__3"

# the pages of the repository that hold the generated parts of the README content (headline_content), each holding those it marks
ROOT_PAGES = ("README.md", "START_HERE.md", "docs/planned/README.md", "docs/CHAPTERS.md", "docs/APPARATUS.md", "docs/APPROXIMATIONS.md", "docs/LIMITATIONS.md", "docs/MEASUREMENT.md",
              "docs/THERMOMETRY.md", "docs/APPLICATIONS.md", "docs/OPTICS.md")


def thermometry_content(path):
    """the values and the tables of docs/THERMOMETRY.md, from the results of tools/thermometry.py: the Raman spectrum of the cloud of
    chapter 10 before the cooling and after 10 ms, the reading of <n> from the ratio of its sidebands, the background of the Raman beams
    against their detuning, and the atoms that a reading of <n> needs"""
    with open(path, encoding="utf-8") as f:
        th = json.load(f)
    small = lambda x: "%.2f" % x if x >= 0.1 else nval(x)
    def figs(x, n=2):                                               # n significant figures, trailing zeros kept: 6.0, 0.60, 35, 120
        x = float("%.*g" % (n, x))
        if x == 0 or abs(x) >= 10 ** (n - 1):
            return "%.0f" % x
        return "%.*f" % (n - 1 - int(np.floor(np.log10(abs(x)))), x)
    two = figs
    b, a, before = th["budget"], th["after"], th["before"]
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
    scan_nR = [q["nbar_R"] for q in scan]
    if any(r["shift"]["side"] != "lower" for r in th["reach"]) or [r["label"] for r in th["reach"]] != ["prediction", "0.05", "0.1"]:
        raise ValueError("the page states the tolerance on a shift toward lower delta for the three clouds of the reach table")
    tol = min(r["shift"]["kHz"] for r in th["reach"])               # the smallest shift of every line that biases a reading by BIAS_LIMIT
    spread = {q["power"]: q for q in th["spread"]}                  # the same mean <n> spread as p(r)^k over the radii
    if not (abs(spread[0.0]["bias"]) < 0.01 and spread[-1.0]["bias"] < 0 < spread[1.0]["bias"]):
        raise ValueError("the page states that an even spread is read within 1 percent, one toward the edge low and one toward the axis high")
    tail = th["tail"]                                               # the reading of clouds with the P0 of chapter 10: thermal, then hot parts
    if not ([q["n_hot"] for q in tail] == [0.0, 0.5, 1.0, 2.0] and all(q["bias"] < tail[0]["bias"] < 0 for q in tail[1:])):
        raise ValueError("the page states hot parts of mean 0.5, 1 and 2, and that each reads lower than the thermal rebuild, itself low")
    with open(os.path.join(places.folder(os.path.dirname(os.path.dirname(path)), "10_trajectories"), "results", "optimum.json"), encoding="utf-8") as f:
        r2 = json.load(f)["settings"]["ratio"] ** 2                 # (Omega_p / Omega_c)^2, the population of |2,+1> over that of |1,-1> in the dark state
    values = dict(th_dark2="%.1f" % (100 * r2 / (1 + r2)), th_eta="%.2f" % th["eta_R"], th_wz="%.0f" % th["omega_z_kHz"], th_wz_cut="%.0f" % th["omega_z_cut_kHz"],
                  th_tau="%.0f" % th["tau_us"], th_leak=nval(th["carrier_leak"]),
                  th_period="%.2f to %.2f" % (th["radial_period_us"][0] * 1e-3, th["radial_period_us"][2] * 1e-3),
                  th_n0="%.2f" % before["nbar"], th_nR0="%.2f" % before["nbar_R"], th_bias0="%.0f" % abs(100 * before["bias"]),
                  th_nR10=sci(nR, 2), th_bias10="%.0f" % abs(100 * (nR / a["nbar_chapter"] - 1)),
                  th_n10r3=sci(a["nbar"], 2), th_n10c3=sci(a["nbar_chapter"], 2), th_bias_areas="%.0f" % abs(100 * (nR / a["nbar"] - 1)),
                  th_share1m1="%.0f" % (100 * a["share_1m1"]), th_area_weak="%.1f" % b["pulse_area_weak"],
                  th_axis01="%.2f" % at_design["axis_01"], th_levels="%d" % b["pulse_levels"], th_w01="%.0f" % b["first_spacing_kHz"],
                  th_scan_lo="%.0f" % scan[0]["area"], th_scan_hi="%.0f" % scan[-1]["area"],
                  th_sat="%.1f" % (100 * (max(scan_nR) - min(scan_nR)) / min(scan_nR)),
                  th_r10="%.1f" % (100 * a["ratio"]),
                  th_blue="%.1f" % b["blue_transfer"], th_red=nval(b["red_transfer"]),
                  th_area="%.1f" % b["pulse_area"], th_rabi="%.0f" % b["raman_peak_kHz"],
                  th_detuning="%.0f" % b["detuning_GHz"], th_b=nval(b["background"]), th_lambda="%.2f" % b["wavelength_nm"],
                  th_drift="%.1f" % (100.0 / b["detuning_GHz"]),
                  th_tail="%.0f" % (100 * (a["nbar_chapter"] - (1 - th["P0_10ms"])) / a["nbar_chapter"]),
                  th_tail_thermal="%.0f" % (100 * a["nbar_chapter"] / (1 + a["nbar_chapter"])),
                  th_tail_0="%.0f" % abs(100 * tail[0]["bias"]), th_tail_lo="%.0f" % min(abs(100 * q["bias"]) for q in tail[1:]),
                  th_tail_hi="%.0f" % max(abs(100 * q["bias"]) for q in tail[1:]),
                  th_share="%.1f" % (100 * b["background"] / b["red_transfer"]),
                  th_P1="%.0f" % b["powers_uW"][0], th_P2="%.0f" % b["powers_uW"][1],
                  th_shift_diff="%.1f" % abs(b["light_shift_kHz"]), th_shift_sigma="%.0f" % abs(sigma["light_shift_kHz"]),
                  th_shift_common="%.0f" % abs(b["common_shift_kHz"]), th_shift_depth="%.1f" % (100 * abs(b["common_shift_kHz"]) / b["depth_kHz"]),
                  th_depth_MHz="%.0f" % (1e-3 * b["depth_kHz"]),
                  th_b_clock=nval(clock["background"]), th_b_clock_far=nval(th["detuning_curve"]["clock"][-1]), th_clock_ratio="%.0f" % (clock["background"] / b["red_transfer"]),
                  th_clock_P1="%.0f" % (1e-3 * clock["powers_uW"][0]), th_clock_P2="%.0f" % (1e-3 * clock["powers_uW"][1]),
                  th_clock_common="%.0f" % abs(1e-3 * clock["common_shift_kHz"]), th_clock_diff="%.1f" % abs(1e-3 * clock["light_shift_kHz"]),
                  th_mean_profile="%.0f" % (100 * b["mean_profile"]),
                  th_field="%.2f" % b["field_kHz_per_mG"], th_tol_three="%.0f, %.0f and %.0f" % tuple(r["shift"]["kHz"] for r in th["reach"]),
                  th_tol_other="%.1f" % (np.ceil(1e3 * max(r["shift"]["bias_other"] for r in th["reach"])) / 10), th_tol_min="%.0f" % tol,
                  th_tol_mG="%.0f" % (tol / b["field_kHz_per_mG"]),
                  th_bg_counts_mid="%.2f" % mid["eps_0.0001"]["background_counts"],
                  th_bg_zero_mid="%.0f" % (100 * mid["eps_0.0001"]["background_zero"]),
                  th_nu02="%.0f" % th["nu02_kHz"], th_nu02_cut="%.0f" % th["nu02_cut_kHz"],
                  th_points="%d" % pred["eps_0"]["points"], th_spacing="%.0f" % b["sample_kHz"][2],
                  th_from="%.0f" % b["sample_kHz"][0], th_to="%.0f" % b["sample_kHz"][1],
                  th_atoms_pred=nval(atoms(pred)), th_atoms_mid=nval(atoms(mid)),
                  th_total_mid=nval(atoms(mid) * mid["eps_0"]["points"]),
                  th_detect_mid="%.1f" % (1e3 * mid["eps_0.0001"]["red_mean"]) ** 0.5,
                  th_eta_mw=sci(b["eta_microwave"], 0), th_bias_limit="%.0f" % (100 * b["bias_limit"]),
                  th_n_side="%d" % ((pred["eps_0"]["points"] - b["background_points"]) // 2),
                  th_res_mid="%.1f" % (atoms(mid, "0.001") / atoms(mid)), th_res_pred="%.1f" % (atoms(pred, "0.001") / atoms(pred)),
                  th_res4_pred="%.0f" % (100 * (atoms(pred) / atoms(pred, "0") - 1)),
                  th_red_atoms_mid="%.1f" % (1e3 * mid["eps_0.0001"]["red_mean"]),
                  th_spread_even="%.1f" % (np.ceil(1e3 * abs(spread[0.0]["bias"])) / 10), th_spread_edge="%.0f" % spread[-1.0]["edge_over_axis"],
                  th_spread_low="%.0f" % abs(100 * spread[-1.0]["bias"]), th_spread_high="%.0f" % (100 * spread[1.0]["bias"]), th_precision="%.0f" % (100 * b["precision"]), th_lost="%.1f" % (100 * th["lost_10ms"]))
    rows = ["| Cooling time | ⟨n⟩ of chapter 10 | R_sb = ⟨n⟩/(⟨n⟩ + 1) |", "|---|---|---|",
            "| 0 | %s | %s |" % (small(before["nbar"]), small(before["nbar"] / (1 + before["nbar"])))]
    rows += ["| %g ms | %s | %s |" % (q["t_ms"], small(q["nbar"]), small(q["nbar"] / (1 + q["nbar"]))) for q in th["table"]]
    det = ["| Δ_R/2π below D2 (GHz) | b, crossed linear | b / red peak (%) | Power per beam (µW) | Differential light shift (kHz) | b, clock transition |",
           "|---|---|---|---|---|---|"]
    for r in th["detunings"]:
        q = r[b["design"]]
        det.append("| %.0f | %s | %s | %s and %s | %s | %s |" % (
            r["detuning_GHz"], nval(q["background"]), two(100 * q["background"] / b["red_transfer"]), figs(q["powers_uW"][0], 3),
            figs(q["powers_uW"][1], 3), two(abs(q["light_shift_kHz"])), nval(r["clock"]["background"])))
    names = {"prediction": "prediction after 10 ms", "0.05": "a cloud at ⟨n⟩ = 0.05", "0.1": "a cloud at ⟨n⟩ = 0.1"}
    rea = ["| Cloud | ⟨n⟩ | ⟨n⟩_R read | No atoms left in F = 2 | Residual 10⁻⁴ | Residual 10⁻³ |", "|---|---|---|---|---|---|"]
    for r in th["reach"]:
        rea.append("| %s | %s | %s | %s | %s | %s |" % (
            names[r["label"]], "%.3f" % r["nbar"], "%.3f" % r["eps_0"]["nbar_R"], nval(atoms(r, "0")), nval(atoms(r)), nval(atoms(r, "0.001"))))
    det_rows = {r["label"]: {q["sigma"]: q["atoms_per_point"] for q in r["noise"]} for r in th["detection"]}
    if any(r["atoms_per_shot"] != 1000 for r in th["detection"]) or list(det_rows) != ["prediction", "0.05", "0.1"]:
        raise ValueError("the page counts 10^3 atoms per shot for the three clouds of the reach table")
    sigmas = list(det_rows["prediction"])
    noise = ["| Noise of the count per shot | %s |" % " | ".join(names[k] for k in det_rows), "|---|---|---|---|"]
    for sg in sigmas:
        noise.append("| %s | %s |" % ("none" if sg == 0 else "%g atom%s" % (sg, "" if sg == 1 else "s"),
                                      " | ".join(nval(det_rows[k][sg]) for k in det_rows)))
    values.update(th_count1_factor="%.1f" % (det_rows["prediction"][1.0] / det_rows["prediction"][0.0]))
    par = th["parametric"]
    minus = lambda x: ("−%.0f" if x < 0 else "%.0f") % abs(x)
    values.update(th_par_2nuz="%.0f" % (2 * par["nu_z_kHz"]), th_par_nur="%.1f" % par["nu_r_kHz"],
                  th_par_2nur="%.1f" % (2 * par["nu_r_kHz"]), th_par_W=two(par["W_per_s"]), th_par_Wearly=two(par["W_early_per_s"]), th_par_Wlate=two(par["W_late_per_s"]), th_par_nss=nval(par["n_ss"]),
                  th_par_Sz=minus(par["S_z_dB"]), th_par_Sr=minus(par["S_r_dB"]), th_par_rise="%.0f" % (100 * par["rise"]),
                  th_par_Sprobe=minus(par["S_probe_dB"]),
                  th_par_nu1m="%.0f" % par["S_nu_1m_Hz_per_rtHz"], th_par_Lphi=minus(par["S_phi_dB"] - 10 * np.log10(2)))
    blocks = {"thermometry": "\n".join(rows), "thermometry_detuning": "\n".join(det), "thermometry_reach": "\n".join(rea),
              "thermometry_detection": "\n".join(noise)}
    final = os.path.join(os.path.dirname(path), "thermometry_clouds.json")   # the final clouds of chapters 11 to 13 read by the same pulse
    if os.path.exists(final):
        with open(final, encoding="utf-8") as f:
            q = json.load(f)["rows"]
        out = ["| Line | Cloud | ⟨n⟩ of all atoms | atoms in \\|1,−1⟩ (%) | their ⟨n⟩ | ⟨n⟩_R read | read over ⟨n⟩ of all | atoms per point |", "|---|---|---|---|---|---|---|---|"]
        for r in q:
            out.append("| %s | %s | (%.2f ± %.2f) × 10⁻² | %.0f | %s | %s | %.2f | %s |" % (
                r["line"], r["name"], 100 * r["nbar"], 100 * r["sem"], 100 * r["share"], nval(r["nbar_1m1"]), nval(r["nbar_R"]), r["nbar_R"] / r["nbar"], nval(r["atoms_per_point"])))
        blocks["thermometry_clouds"] = "\n".join(out)
        low = {r["line"]: r for r in q if r["name"] == "no pump, near zero field"}
        read = lambda r: "%.1f" % (r["nbar_R"] / r["nbar"])
        pumped = sorted({read(r) for r in q if r["name"] in ("pump laser, clock field", "second tone, clock field")})
        now = next(r for r in q if r["line"] == "D2" and r["name"] == "second tone, clock field")               # the design for the present laser system
        values.update(th_clouds_now=read(now), th_atoms_now=nval(now["atoms_per_point"]))
        values.update(th_clouds_d1=read(low["D1"]), th_clouds_d2=read(low["D2"]), th_clouds_d2_share="%.0f" % (100 * low["D2"]["share"]),
                      th_clouds_pump=" to ".join(dict.fromkeys((pumped[0], pumped[-1]))) if pumped else "",
                      th_moving="%.1f" % (100 * max(abs(r["moving_over_held"] - 1) for r in q)))
    return values, blocks


OPTICS_ORDER = ("present", "present_pump", "split", "split_pump")
OPTICS_GROUND = ("1,-1", "1,+0", "1,+1", "2,-2", "2,-1", "2,+0", "2,+1", "2,+2")


def table_ket(g):
    """a ground sublevel "1,-1" of the results as |1,−1⟩, escaped for a table"""
    F, m = g.split(",")
    return "\\|%s,%s⟩" % (F, "0" if int(m) == 0 else ("%+d" % int(m)).replace("-", "−"))


def two_figures(x):
    """a positive rate or <n> to two significant figures, written plainly: 8200, 36, 5.1, 0.61"""
    if x < 0.005:
        return "< 0.01"
    y = float("%.2g" % x)
    return "%.0f" % y if y >= 10 else "%.*f" % (1 - int(np.floor(np.log10(y))), y)


def optics_content(path):
    """the values and the tables of docs/OPTICS.md, from images/optics.json of tools/optics.py: the four configurations of the light for one
    atom on the fiber axis, the heat of each ground sublevel in the stationary state, the rates of the dark-state pump, the optima with their
    tolerances, the axial field and an extinction of 10 dB. The sentences of the page that compare two results are checked here, and a result
    that breaks one stops the page"""
    with open(path, encoding="utf-8") as f:
        op = json.load(f)
    C = op["configs"]
    pr, pp, sp, spp = (C[k] for k in OPTICS_ORDER)
    names = {"present": "present optics", "present_pump": "present optics with the pump", "split": "split optics",
             "split_pump": "split optics with the pump"}
    pc = lambda x: "%.0f" % (100 * x) if 100 * x >= 9.5 else "%.1f" % (100 * x) if 100 * x >= 0.95 else "%.2f" % (100 * x)
    rel = lambda a, b: signed(100 * (a / b - 1), 1) if abs(100 * (a / b - 1)) >= 0.05 else "0.0"     # no signed zero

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
    # the heat of each ground sublevel, present optics without and with the pump
    shown = [g for g in OPTICS_GROUND if max(ss(pr, g)[0], ss(pp, g)[0]) >= 1e-3]
    heat = ["| Ground sublevel | Population (%) | ⟨n⟩ of its atoms | Share of ⟨n⟩ (%) | Population with the pump (%) | ⟨n⟩ with the pump | "
            "Share with the pump (%) |", "|---|---|---|---|---|---|---|"]
    cell = lambda r, g: "%s | %s | %s" % (pc(ss(r, g)[0]), nval(ss(r, g)[1]) if ss(r, g)[0] > 0 else "—", pc(share(r, g)))
    for g in shown:
        heat.append("| %s | %s | %s |" % (table_ket(g), cell(pr, g), cell(pp, g)))
    rest = [g for g in OPTICS_GROUND if g not in shown]
    if rest:
        part = lambda r: (sum(ss(r, g)[0] for g in rest), sum(share(r, g) for g in rest))
        heat.append("| the other %d | %s | | %s | %s | | %s |" % (len(rest), pc(part(pr)[0]), pc(part(pr)[1]), pc(part(pp)[0]),
                                                                      pc(part(pp)[1])))
    heat.append("| all | 100 | %s | 100 | 100 | %s | 100 |" % (nval(pr["n_ss"]), nval(pp["n_ss"])))
    p1, n1 = ss(pr, "1,-1")
    q1, m1 = ss(pp, "1,-1")
    if not (share(pr, "1,-1") < 0.5 < share(pp, "1,-1") and m1 < n1 and q1 > p1):
        raise ValueError("the page states that the atoms outside |1,-1> carry most of <n> without the pump, and that the pump moves the atoms "
                         "into |1,-1> and cools them there further")
    hot = max((g for g in OPTICS_GROUND if g != "1,-1"), key=lambda g: share(pr, g))
    prose_ket = lambda g: table_ket(g).replace("\\", "")
    values = dict(op_n7=nval(op["chapter7"]["n_10ms"]), op_pop1m1="%.0f" % (100 * p1), op_hot=prose_ket(hot),
                  op_hot_pop=pc(ss(pr, hot)[0]), op_hot_share=pc(share(pr, hot)),
                  op_n1m1=nval(n1), op_delta="%.1f" % pr["settings"]["Delta_MHz"], op_eit=nval(pr["eit_limit"]),
                  op_above=factor(n1 / pr["eit_limit"]), op_minor_pop=pc(1 - p1), op_minor_share=pc(1 - share(pr, "1,-1")),
                  op_pp_pop1m1="%.1f" % (100 * q1), op_pp_n1m1=nval(m1), op_pp_delta="%.1f" % pp["settings"]["Delta_MHz"],
                  op_pp_eit=nval(pp["eit_limit"]), op_pp_above=factor(m1 / pp["eit_limit"]), op_pp_minor_share=pc(1 - share(pp, "1,-1")))
    # the selection rule: the pump on |1,-1> through F' = 2 alone, against the rates of the other tones
    leak = pp["pump_on_1m1_per_s"]
    if any(F != "2" and v > 1e-9 * leak["2"] for F, v in leak.items()):
        raise ValueError("the page states that the pump reaches |1,-1> through F' = 2 alone")
    rates = pp["rates"]
    pump, control = rates["1,-1"]["dark-state pump"], rates["1,-1"]["control"]
    if not (pump < 0.1 * control and rates["1,+0"]["dark-state pump"] > 100 * control):
        raise ValueError("the page states that the pump scatters |1,-1> less than a tenth as fast as the control, and empties |1,0> far faster")
    values.update(op_pump_1m1=two_figures(pump), op_pump_10=two_figures(rates["1,+0"]["dark-state pump"]),
                  op_pump_1p1=two_figures(rates["1,+1"]["dark-state pump"]), op_ctrl_1m1=two_figures(control),
                  op_pump_share=pc(pump / sum(rates["1,-1"].values())), op_hfs_e="%.2f" % op["excited_hfs_MHz"],
                  op_pump_rabi="%.3f" % pp["pump_rabi_MHz"])
    named = ("dark-state pump", "control", "probe", "F = 1 repumper", "F = 2 repumper", "dark-state pump, returned")
    rt = ["| Tone | \\|1,−1⟩ (s⁻¹) | \\|1,0⟩ (s⁻¹) | \\|1,+1⟩ (s⁻¹) |", "|---|---|---|---|"]
    for t in named:
        if any(t in rates[g] for g in ("1,-1", "1,+0", "1,+1")):
            rt.append("| %s | %s |" % (t, " | ".join(two_figures(rates[g].get(t, 0.0)) for g in ("1,-1", "1,+0", "1,+1"))))
    others = [sum(v for k, v in rates[g].items() if k not in named) for g in ("1,-1", "1,+0", "1,+1")]
    rt.append("| the other %d lines of the EOM | %s |" % (pp["tones"] - sum(t in rates["1,-1"] for t in named),
                                                          " | ".join(two_figures(v) for v in others)))
    # the optima and their settings
    opts = ["| Configuration | ⟨n⟩ after 10 ms | Stationary ⟨n⟩ | Stationary population of \\|1,−1⟩ (%) | ⟨n⟩ after 10 ms, pump off |",
            "|---|---|---|---|---|"]
    for k in OPTICS_ORDER:
        r = C[k]
        opts.append("| %s | %s | %s | %s | %s |" % (names[k][:1].upper() + names[k][1:], nval(r["n_10ms"]), nval(r["n_ss"]),
                                                   "%.1f" % (100 * ss(r, "1,-1")[0]), nval(r["zero_pump"]) if "zero_pump" in r else "—"))
    for k, c in op["control_of"].items():
        if not (C[k]["n_10ms"] < C[c]["n_10ms"] < C[k]["zero_pump"]):
            raise ValueError("the page states that the pump lowers <n> below its control, and that its optimum without the pump lies above it")
    if not sp["n_10ms"] < pr["n_10ms"]:
        raise ValueError("the page states that the split optics lower <n> against the present ones")
    values.update(op_gain_present=factor(pr["n_10ms"] / pp["n_10ms"]), op_gain_split=factor(sp["n_10ms"] / spp["n_10ms"]),
                  op_zero_present=nval(pp["zero_pump"]), op_zero_split=nval(spp["zero_pump"]),
                  op_split_gain=percent_text(100 * (1 - sp["n_10ms"] / pr["n_10ms"])), op_rsplit="%g" % op["r_split_max"],
                  op_split_n10=nval(sp["n_10ms"]))
    o = pp["optics"]
    if not (o["second_tone_MHz"] > 0 and abs(o["pump_MHz"] - pp["pump_line_MHz"]) < 1e-3 and pp["settings"]["aom_MHz"] < 0):
        raise ValueError("the page states that the pump is the line (0,+1) of the second drive, and that its return lies below it")
    q = pr["optics"]
    f2_bare = op["ground_hfs_MHz"] - op["excited_hfs_MHz"] - pp["settings"]["Delta_MHz"]     # Eq. (1) of the page
    if not abs(1e3 * (o["second_tone_MHz"] - f2_bare) - pp["f2_field_kHz"] - pp["f2_trap_kHz"]) < 0.1 or not abs(pp["f2_trap_kHz"]) < 10:
        raise ValueError("the page states that the field and the lattice alone move f2 from Eq. (1), and the lattice by a few kHz")
    values.update(op_feom="%.0f" % o["eom_MHz"], op_beta="%.3f" % o["beta"], op_f2="%.0f" % o["second_tone_MHz"],
                  op_beta2="%.4f" % o["second_beta"], op_depletion=pc(1 - o["carrier_depletion"]), op_lines="%d" % o["lines"],
                  op_lines_present="%d" % q["lines"], op_floor=sci(op["floor"], 0), op_floor_more=sci(op["floor_more"], 0),
                  op_f2_bare="%.2f" % f2_bare, op_f2_fine="%.2f" % o["second_tone_MHz"],
                  op_f2_zeeman=signed(pp["f2_field_kHz"], 0), op_f2_trap=signed(pp["f2_trap_kHz"], 1),
                  op_b0="%.3f" % op["b0"], op_shift="%.0f" % op["shift_MHz"],
                  op_pp_fa="%.3f" % -pp["settings"]["aom_MHz"],
                  op_raman_sum="%.2f" % (100 * max(sum(p["raman_ratio"] for p in C[k]["pairs"]["near"]) for k in OPTICS_ORDER)),
                  op_hfs_g="%.2f" % op["ground_hfs_MHz"], op_search_workers="%d" % op["search_workers"],
                  op_search_lo="%.0f" % (min(C[k]["search"]["seconds"] for k in OPTICS_ORDER) / 3600),
                  op_search_hi="%.0f" % (max(C[k]["search"]["seconds"] for k in OPTICS_ORDER) / 3600),
                  op_orders="%d" % op["orders"], op_orders_more="%d" % op["orders_more"], op_raman_max="%g" % (100 * op["raman_max"]),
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
    # the tolerances: the change of <n> after 10 ms in percent
    tol = ["| Change | %s |" % " | ".join(names[k][:1].upper() + names[k][1:] for k in OPTICS_ORDER), "|---|---|---|---|---|"]
    change = lambda r, v: rel(v, r["n_10ms"]) if v is not None else "refused"
    for E in sorted(C["present"]["rf"], key=float):
        tol.append("| RF power of the EOM %s %% | %s |" % (signed(100 * float(E), 0), " | ".join(change(C[k], C[k]["rf"][E]) for k in OPTICS_ORDER)))
    for key, label, unit in (("pump_power", "Power of the pump", "%"), ("pump_freq", "Frequency of the pump", "MHz")):
        for E in sorted(pp[key], key=float):
            v = 100 * float(E) if unit == "%" else float(E)
            tol.append("| %s %s %s | %s |" % (label, signed(v, 0 if unit == "%" else 1), unit, " | ".join(
                change(C[k], C[k][key][E]) if key in C[k] else "—" for k in OPTICS_ORDER)))
    tol.append("| More lines of the EOM | %s |" % " | ".join(change(C[k], C[k]["orders"]) for k in OPTICS_ORDER))
    worst_rf = {k: max(abs(C[k]["rf"][E] / C[k]["n_10ms"] - 1) for E in C[k]["rf"]) for k in OPTICS_ORDER}
    pump_power = max(abs(C[k]["pump_power"][E] / C[k]["n_10ms"] - 1) for k in op["control_of"] for E in C[k]["pump_power"])
    pump_freq = max(abs(C[k]["pump_freq"][E] / C[k]["n_10ms"] - 1) for k in op["control_of"] for E in C[k]["pump_freq"])
    orders = max(abs(C[k]["orders"] / C[k]["n_10ms"] - 1) for k in OPTICS_ORDER)
    values.update(op_tol_pump_power=percent(100 * pump_power), op_tol_pump_freq=percent(100 * pump_freq), op_tol_orders=percent(100 * orders),
                  op_rf_spp=percent(100 * worst_rf["split_pump"]), op_rf_pp=percent(100 * worst_rf["present_pump"]),
                  op_rf_present=percent(100 * worst_rf["present"]), op_rf_split=percent(100 * worst_rf["split"]))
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
    field_text = ("Without the pump and with the tones held, ⟨n⟩ after 10 ms rises above 0.1 G to %s to %s times its value at the optimum. "
                  "Near the field of the optima the second Λ system cools the atoms that decay into |1,0⟩ "
                  "([chapter 6](../chapters/06_second_dark_state/README.md)). Its two-photon resonance moves with the field, so that this cooling holds "
                  "only near the field of the optima. The pump returns the atoms of |1,0⟩ and |1,+1⟩ to |1,−1⟩ at every field, since it follows "
                  "its transition. With the pump following its transition and the other tones held, ⟨n⟩ stays within %s times its value at the optimum from %.0f mG to the "
                  "clock field. Placing the tones anew changes ⟨n⟩ by at most %s percent up to 0.5 G. At the clock field it lowers ⟨n⟩ with "
                  "the pump to %s in the present optics and %s in the split optics. Both lie below the value of %s at the optimum of "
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
        last = max(B for B, _ in high["present"])
        if not all(abs(lows[k][0] - match[k]) < 0.25 * match[k] for k in lows):
            raise ValueError("the page places the minimum at high field where mu_B B / h matches the detuning, and it lies elsewhere")
        field_text += (" Without the pump the tones placed anew show a second minimum where μ_B B/h reaches the detuning, near %.0f G in "
                       "the present optics and %.0f G in the split optics. The optimum of chapter 7 at high field arises there too. On the "
                       "fields of the scan ⟨n⟩ is there %s and %s times the optimum near zero field. With the pump it stays within %s and "
                       "%s times its optimum up to 40 G. Above 50 G ⟨n⟩ rises steeply."
                       % (match["present"], match["split"], factor(lows["present"][1] / C["present"]["n_10ms"]),
                          factor(lows["split"][1] / C["split"]["n_10ms"]), factor(flat["present_pump"]), factor(flat["split_pump"])))
        values.update(op_B_to="%.0f" % last)
    values.update(op_clock="%.2f" % op["clock_field_G"], op_B_from="%.0f" % (1e3 * C["present"]["frozen"][0][0]), op_field_text=field_text)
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
                  op_ext_pairs="%d" % max(e["pairs_above"] for e in ext.values()),
                  **{"op_ext_" + k: factor(ext[k]["n_10ms"] / C[k]["n_10ms"]) for k in ("present", "present_pump")},    # the page quotes the present optics
                  op_ext_n_present=nval(ext["present"]["n_10ms"]), op_ext_n_pp=nval(ext["present_pump"]["n_10ms"]))
    xt = ["| Configuration | ⟨n⟩ after 10 ms | ⟨n⟩ at %.0f dB | Factor | Impurity that excites \\|1,−1⟩ fastest | Its rate (s⁻¹) |"
          % op["extinction_dB"], "|---|---|---|---|---|---|"]
    for k in OPTICS_ORDER:
        tone, rate = max(ext[k]["rates_per_s"]["1,-1"].items(), key=lambda q: q[1])
        xt.append("| %s | %s | %s | %s | %s | %s |" % (names[k][:1].upper() + names[k][1:], nval(C[k]["n_10ms"]), nval(ext[k]["n_10ms"]),
                                                     factor(ext[k]["n_10ms"] / C[k]["n_10ms"]), tone.replace(" impurity", ""),
                                                     two_figures(rate)))
    # the restarts from each optimum
    moved = [k for k in OPTICS_ORDER if not C[k]["restart"]["ends_where_it_began"]]
    for k in moved:
        r = C[k]["restart"]
        if r["moved_coordinates"] != [4] or not (r["n_10ms"] < r["search_n_10ms"]) or abs(r["n_10ms"] / r["search_n_10ms"] - 1) > 1e-3:
            raise ValueError("the page states that a restart that moves changes f_A alone and lowers <n> by less than 0.1 percent")
    if moved != ["present_pump"]:
        raise ValueError("the page states that the restart of the present optics with the pump alone moves")
    r = pp["restart"]
    values.update(op_restart_same="%d" % (len(OPTICS_ORDER) - len(moved)), op_restart_from=signed(pp["x"][4], 1),
                  op_restart_to=signed(r["x"][4], 1), op_restart_gain="%.2f" % (100 * (1 - r["n_10ms"] / r["search_n_10ms"])))
    return values, {"optics_heat": "\n".join(heat), "optics_rates": "\n".join(rt), "optics_options": "\n".join(opts),
                    "optics_settings": "\n".join(st), "optics_tolerances": "\n".join(tol),
                    "optics_extinction": "\n".join(xt)}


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


def root_missing(root):
    """the generated blocks and values of headline_content that no page of ROOT_PAGES marks"""
    blocks, values = headline_content(root)
    marked = set()
    for page in ROOT_PAGES:
        with open(os.path.join(root, page), encoding="utf-8") as f:
            text = f.read()
        marked |= {m.group(2) for m in BLOCK.finditer(text)} | {m.group(2) for m in VALUE.finditer(text)}
    return sorted((set(blocks) | set(values)) - marked)


def worth_content(path):
    """the table and the values of the section "Worth of each model" of docs/CHAPTERS.md, from the results of tools/worth.py"""
    with open(path, encoding="utf-8") as f:
        rows = json.load(f)["rows"]
    out = ["| Settings from chapter | ⟨n⟩ that its model predicts | the same settings in the trajectories | atoms lost | evaluations of its search | time of its search |",
           "|---|---|---|---|---|---|"]
    q = {r["chapter"][:2]: r for r in rows}
    for r in rows:
        hours = r["hours"]
        out.append("| %d | %s | (%.2f ± %.2f) × 10⁻² | %.1f percent | %s | %s |" % (
            int(r["chapter"][:2]), nval(r["own_n_10ms"]), 100 * r["n_10ms"], 100 * r["sem"], 100 * r["lost_10ms"], r["evaluations"] or "not recorded",
            "%.0f min" % (60 * hours) if 0 < hours < 1 else "%.1f h" % hours if hours else "not recorded"))
    axis, last = q["07"], q["10"]
    ratio = axis["n_10ms"] / last["n_10ms"]
    v = dict(worth_axis="%.1f" % ratio, worth_axis_err="%.1f" % max(0.05, ratio * np.hypot(axis["sem"] / axis["n_10ms"], last["sem"] / last["n_10ms"])),
             worth_axis_factor="%.0f" % (axis["n_10ms"] / axis["own_n_10ms"]), worth_frozen="%.1f" % (q["08"]["own_n_10ms"] / q["08"]["n_10ms"]),
             worth_axis_n="(%.1f ± %.1f) × 10⁻²" % (100 * axis["n_10ms"], 100 * axis["sem"]), worth_frozen_n="(%.2f ± %.2f) × 10⁻²" % (100 * q["08"]["n_10ms"], 100 * q["08"]["sem"]),
             worth_early="%.0f to %.0f" % (min(q[c]["n_10ms"] / last["n_10ms"] for c in ("04", "05")), max(q[c]["n_10ms"] / last["n_10ms"] for c in ("04", "05"))))
    return "\n".join(out), v


def cloud_cases_content(path):
    """the two tables and the values of the section "The mode radius, the lattice and the start" of docs/LIMITATIONS.md, from tools/cloud_cases.py: the clouds without
    a pump, and those with the second tone on the EOM"""
    import config
    with open(path, encoding="utf-8") as f:
        rows = json.load(f)["rows"]
    plain, tone = ("D1", "D2"), ("D1, second tone", "D2, second tone")
    pm_ = lambda q: "(%.2f ± %.2f) × 10⁻²" % (100 * q["n_10ms"], 100 * q["sem"])

    def table(names):
        out = ["| Case | depth | ω_z/2π | D1 line: ⟨n⟩, atoms lost | D2 line: ⟨n⟩, atoms lost |", "|---|---|---|---|---|"]
        for r in rows:
            out.append("| %s | %.2f mK | %.0f kHz | %s |" % (r["name"].replace("the cloud of chapter 10", "none"), 1e-3 * r["depth_uK"], r["axial_kHz"], " | ".join(
                "%s, %.1f percent" % (pm_(r["lines"][l]), 100 * r["lines"][l]["lost_10ms"]) for l in names)))
        return "\n".join(out)

    # the changes of the mean between 7 and 10 ms, which fluctuates less than <n> after 10 ms on the same atoms
    step = lambda r, l: 100 * (r["lines"][l]["n_window"] / rows[0]["lines"][l]["n_window"] - 1)
    change = lambda word, names: up(max(abs(step(r, l)) for r in rows if word in r["name"] for l in names), 0)
    row = lambda word: next(r for r in rows if word in r["name"])
    v = dict(guided_radius="%.1f ± %.1f" % config.GUIDED_RADIUS_MEASURED_UM)
    for key, word in (("radius", "mode radius"), ("power", "lattice power"), ("state", "evenly"), ("start", "µK")):
        v["case_" + key], v["tone_" + key] = change(word, plain), change(word, tone)
    v.update(all_start=change("µK", plain + tone), all_state=change("evenly", plain + tone))
    for key, word in (("cold", "100/15"), ("hot", "400/60")):
        lost = [100 * row(word)["lines"][l]["lost_10ms"] for l in plain + tone]
        v["lost_" + key] = "%.1f to %.1f" % (min(lost), max(lost))
    for key, word in (("R25", "R = 0.25"), ("R10", "R = 0.1")):
        for l, name in zip(plain + tone, ("case_%s_d1", "case_%s_d2", "tone_%s_d1", "tone_%s_d2")):
            v[name % key] = ("%+.0f" % step(row(word), l)).replace("-", "−")
    rises = [step(row("R = 0.25"), l) for l in plain + tone]
    v["R25_range"] = "%.0f to %.0f" % (min(rises), max(rises))
    return dict(cloud_cases=table(plain), cloud_cases_tone=table(tone)), v


def estimates_content(path):
    """the table of the effects that the study leaves out because they are small, for docs/LIMITATIONS.md, from images/estimates.json of tools/estimates.py"""
    with open(path, encoding="utf-8") as f:
        q = json.load(f)
    power = lambda v: "10%s" % str(int(np.ceil(np.log10(v)))).translate(str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹"))
    t = q["collision_time_s"]
    rows = [("Tunneling between sites", "below %s Hz for the lowest band where the site is a tenth as deep as on the axis" % power(q["tunneling_cut_Hz"]), "none"),
            ("Collisions of two atoms in one site", "one in %.2f to %.2f s" % (min(t), max(t)), "%.0f to %.0f percent of such atoms collide once" % (1 / max(t), 1 / min(t))),
            ("Absorption of the probe along the fiber", "below %.1f and %.1f percent for %d atoms on the D1 and the D2 line" % (
                *(100 * q["absorption"][l] for l in ("D1", "D2")), q["atoms"]), "the dark state absorbs less still"),
            ("Scattering of the lattice light", "%.2f photons per atom" % q["lattice_photons"], "%s quanta" % nval(q["lattice_quanta"])),
            ("Tensor light shift of the ground level", "at most %.0f Hz" % q["tensor_Hz"], "far below the width of the narrow resonance"),
            ("Radial force of the cooling light", "%s of that of the lattice on an atom in \\|1,−1⟩" % nval(q["light_force"]), "negligible")]
    return "\n".join(["| Effect | Size | In the 10 ms of cooling |", "|---|---|---|"] + ["| %s | %s | %s |" % r for r in rows])


def configurations_content(root):
    """the table of the configurations of chapters 11 to 13 in the moving cloud, for the README: both lines without a pump, near zero field and at high field, and at
    the clock field with a pump laser and with a second tone on the EOM"""
    from . import optimize as O
    results = lambda chapter: os.path.join(places.folder(root, chapter), "results")
    clouds = O.load(results("11_d2_line"), "cloud.json")["points"]
    pumped = O.load(results("13_second_drive"), "final.json")["lines"]
    out = ["| Line and field | Pump of \\|1,0⟩ | ⟨n⟩ after 10 ms | atoms lost | trapped in n = 0 | AOM drive | beyond one laser, one EOM and one AOM |", "|---|---|---|---|---|---|---|"]
    v = {}
    field = lambda B: "%.0f mG" % (1e3 * B) if abs(B) < 1 else "%.1f G" % B
    for line in ("D1", "D2"):
        low, high = clouds["D1" if line == "D1" else "D2 low"], clouds["%s high" % line]
        rows = [(low["cloud"], low["x"], "none", "a field held to some ten milligauss"), (high["cloud"], high["x"], "none", "coils for tens of gauss")]
        for r in pumped[line]["rows"]:
            if r["name"] != "without the pump":
                rows.append((r, r["x"], r["name"], {"pump laser": "a second laser with its lock, coils for a few gauss",
                                                    "second tone on the EOM": "a synthesizer and a combiner, coils for a few gauss"}[r["name"]]))
        for r, x, pump, hardware in rows:
            pump = pump + (" at %d nm" % {"D1": 795, "D2": 780}[line] if pump == "pump laser" else "")          # chapter 13 takes it on the line of the cooling light
            out.append("| %s, %s | %s | (%.1f ± %.1f) × 10⁻² | %.1f percent | %.1f percent | %.0f MHz | %s |" % (
                line, field(x[6]), pump, 100 * r["n_10ms"], 100 * r["sem"], 100 * r["lost_10ms"], 100 * (1 - r["lost_10ms"]) * r["P0"], abs(x[4]) / 2, hardware))
    n_tone = {}
    for line in pumped:
        tone = next(r for r in pumped[line]["rows"] if r["name"] == "second tone on the EOM")
        n_tone[line] = tone["n_10ms"]
        if line == "D1":
            v["conf_tone_d1"] = "(%.1f ± %.1f) × 10⁻²" % (100 * tone["n_10ms"], 100 * tone["sem"])
    v["conf_ratio"] = "%.1f" % (n_tone["D2"] / n_tone["D1"])
    return "\n".join(out), v


def designs_content(root):
    """the table and the values of the three designs that open the README (core.figures.designs): the design for the present laser system on the D2 line, the model system on
    the D1 line, with the optimum of chapter 10, and the long-term design that cools on the D1 line and pumps on the D2 line"""
    from . import constants as C, figures, optimize as O
    q = {k: r for k, (_, r) in figures.designs(root).items()}
    ten = O.load(os.path.join(places.folder(root, "10_trajectories"), "results"), "optimum.json")
    n = {k: "(%.2f ± %.2f) × 10⁻²" % (100 * r["n_10ms"], 100 * r["sem"]) for k, r in q.items()}
    n["model"] = "(%.2f ± %.2f) × 10⁻²" % (100 * ten["n_10ms"], 100 * ten["n_10ms_sem"])
    ground = {k: "%.0f percent" % (100 * (1 - r["lost_10ms"]) * r["P0"]) for k, r in q.items()}
    aom = {k: "%.0f" % (abs(r["x"][4]) / 2) for k, r in q.items()}
    eom = {k: "%.1f" % (1e-3 * (C.GROUND_HFS_MHZ + abs(r["x"][4]))) for k, r in q.items()}               # f_EOM + f_A bridges the ground hyperfine splitting, to some megahertz
    held = {r["error_G"]: r for r in O.load(os.path.join(places.folder(root, "13_second_drive"), "results"), "field.json")["lines"]["D2"]}
    out = ["| | Design to build now | Model system | Long-term design |", "|---|---|---|---|",
           "| Cooling light | D2 line, one laser at 780 nm | D1 line, one laser at 795 nm | D1 line, one laser at 795 nm |",
           "| Light that empties \\|1,0⟩ | second radio-frequency tone on the EOM | none | a laser at 780 nm |",
           "| Magnetic field along the fiber | 3.23 G, to about a gauss | %.0f mG, to some ten milligauss | 3.23 G, to about a gauss |" % (1e3 * q["model"]["x"][6]),
           "| ⟨n⟩ after 10 ms | %s | %s | %s |" % (n["now"], n["model"], n["later"]),
           "| Atoms of the start trapped in n = 0 | %s | %s | %s |" % (ground["now"], ground["model"], ground["later"]),
           "| Modulators | EOM near %s GHz with two tones, AOM near %s MHz | EOM near %s GHz with one tone, AOM near %s MHz | EOM near %s GHz with one tone, AOM near %s MHz |" % (
               eom["now"], aom["now"], eom["model"], aom["model"], eom["later"], aom["later"]),
           "| Where to read it | [chapters 11](chapters/11_d2_line/README.md) and [13](chapters/13_second_drive/README.md) | [chapters 1 to 10](#chapters) | [chapter 12](chapters/12_pump_laser/README.md) |"]
    worst = max(abs(r["difference"]) for r in held.values()) / held[0.0]["n_window"]
    return "\n".join(out), dict(design_now="(%.1f ± %.1f) × 10⁻²" % (100 * q["now"]["n_10ms"], 100 * q["now"]["sem"]), design_later="(%.1f ± %.1f) × 10⁻²" % (100 * q["later"]["n_10ms"], 100 * q["later"]["sem"]),
                                design_field="%.0f" % (100 * worst), design_ground=ground["now"], design_out="%.1f" % (100 * (1 - q["now"]["P0"])),
                                design_gain="%.0f" % (0.25 / q["now"]["n_10ms"]))                                # against <n> = 0.25, measured after Raman sideband cooling in a fiber


def headline_content(root):
    """the table of the README of the repository that follows the optimum through the chapters: for every chapter with an optimum, <n>
    after 10 ms at the optimum of the previous chapter evaluated in its own model, and at its own optimum, with the population of the axial
    ground level and the detuning and probe ratio of the optimum, all for the default start"""
    from . import optimize as O
    rows = ["| chapter | ⟨n⟩ after 10 ms, optimum of the previous chapter | ⟨n⟩ after 10 ms, optimum | 1 − P₀ after 10 ms | Δ/2π (MHz) | Ω_p/Ω_c |",
            "|---|---|---|---|---|---|"]
    for chapter in places.numbered(root):
        results = os.path.join(places.folder(root, chapter), "results")
        if not os.path.exists(os.path.join(results, "optimum.json")):
            continue
        o = O.load(results, "optimum.json")
        with open(os.path.join(places.folder(root, chapter), "README.md"), encoding="utf-8") as f:
            number, title = f.readline().lstrip("# ").strip().split(". ", 1)
        # the value the page of the chapter and the headline figure quote: previous.json where the chapter stores it, which holds the
        # previous laboratory tones where they are held (core.manifold.run_previous), or else the first point of the search
        before = nval(previous_value(results, o)) if "path" in o["refinement"] else "—"
        n10 = nval(o["n_10ms"])
        if "n_10ms_sem" in o:                             # the trajectories of chapter 10: means with their standard errors
            n10 = pm(o["n_10ms"], o["n_10ms_sem"])
            here = O.load(results, "previous.json")["with_recoil"]
            # a search that kept the settings of chapter 9 leaves one value for both columns, that of the larger run at those settings
            moved = any(it["moved"] for it in o["search"]["iterations"])
            before = pm(here["n_10ms"], here["sem_10ms"]) if moved else n10
        P0 = o["P0_10ms"] if "P0_10ms" in o else o["populations"][-1][0]
        rows.append("| [%s. %s](../chapters/%s/README.md) | %s | %s | %s | %.1f | %s |" % (number, title, chapter, before, n10, excited(P0),
                                                                          o["settings"]["Delta_MHz"], ratio3(o["settings"]["ratio"])))
    worth = os.path.join(root, "images", "worth.json")
    worth_table, worth_values = worth_content(worth) if os.path.exists(worth) else (None, {})
    blocks = {"headline": "\n".join(rows), "chapters": chapters_block(root), "roadmap": chapters_block(root, planned_parts=True),
              "planned_index": planned_index()}
    if worth_table:
        blocks["worth"] = worth_table
    cases = os.path.join(root, "images", "cloud_cases.json")
    if os.path.exists(cases):
        tables, more = cloud_cases_content(cases)
        blocks.update(tables)
        worth_values.update(more)
    small = os.path.join(root, "images", "estimates.json")
    if os.path.exists(small):
        blocks["estimates"] = estimates_content(small)
        from .constants import MU_B_MHZ_PER_G
        with open(small, encoding="utf-8") as f:                       # the vector light shift of 1 percent of circular lattice light, as a field and on the second Lambda system
            mG = json.load(f)["vector_mG"]
        worth_values.update(vector_mG="%.1f" % mG, vector_kHz="%.1f" % (mG * MU_B_MHZ_PER_G))
    final = os.path.join(places.folder(root, "13_second_drive"), "results", "final.json")
    if os.path.exists(final) and len(json.load(open(final, encoding="utf-8"))["lines"]) == 2:
        blocks["configurations"], conf = configurations_content(root)
        worth_values.update(conf)
        blocks["designs"], conf = designs_content(root)
        worth_values.update(conf)
    # the range of the chapters done and the first planned part, from PARTS, so that a promoted chapter moves both with the count
    first_planned = next(title for title, _, chapters in PARTS if all(isinstance(c, tuple) for c in chapters))
    values = {"done_count": number_word(len(done_chapters())), "planned_count": number_word(len(planned_pages())),
              "done_range": "%d to %d" % (int(done_chapters()[0][:2]), int(done_chapters()[-1][:2])),
              "next_part": first_planned.split(". ", 1)[0], **worth_values}
    # the model values that START_HERE.md and the pages quote in their text: the axial trap frequency of config.py, the clock field at the
    # depth of the lattice and the natural linewidth of 5P1/2, so that a change of config.py fails their check (START_HERE.md, Try one change)
    from . import trap as trap_mod, parameters as par_mod, constants as const_mod
    values.update(start_wz="%.0f" % trap_mod.axial_frequency_kHz(), clock_field2="%.2f" % par_mod.CLOCK_FIELD_G,
                  clock_field3="%.3f" % par_mod.CLOCK_FIELD_G, gamma_d1="%.2f" % const_mod.D1["gamma_MHz"])
    from . import figures
    latest = figures.latest_chapter(root, on_axis=True)
    setup, blocks["approximations"] = _setup_content(root)
    values.update(setup)
    c = O.load(os.path.join(places.folder(root, latest), "results"), "optimum.json")
    # the cloud of chapters 8 to 10, one population in three descriptions (core.cloud): the fraction of the thermal distribution in the core
    # that it keeps and the fraction above the depth of the trap, and the cloud with the radial motion (chapter 9) beside the trajectories
    r = os.path.join(places.folder(root, "09_radial_motion"), "results")
    if os.path.exists(os.path.join(r, "optimum.json")):
        q, left = O.load(r, "optimum.json"), _with_kept(O.load(r, "orbits.json")["starts"]["default"]["left_out"])
        values.update(c9_nstart="%.2f" % q["nbar_start"], c9_n10=nval(q["n_10ms"]), c9_P0=ground(q["P0_10ms"]),
                      c9_kept="%.1f" % (100 * left["kept"]), c9_unbound="%.1f" % (100 * left["unbound"]))
        if os.path.exists(os.path.join(r, "cut.json")):
            values.update({"c9_" + key: value for key, value in cut_values(O.load(r, "cut.json")).items()
                           if key in ("cut_kept", "cut_kept0", "cut_effect")})              # those that the README quotes
    r = os.path.join(places.folder(root, "10_trajectories"), "results")
    if os.path.exists(os.path.join(r, "optimum.json")):
        q = O.load(r, "optimum.json")
        # the atoms the population keeps (c9_kept) and the fraction of them still trapped after 10 ms, apart, since the first is fixed by the
        # definition of the population and the second is a result of the trajectories
        values.update(c10_n10=nval(q["n_10ms"]), c10_sem="%.0f" % (100 * q["n_10ms_sem"] / q["n_10ms"]),
                      c10_P0=ground(q["P0_10ms"]),
                      c10_clock="%.0f" % (100 * clock_pair(q)), c10_trapped="%.1f" % (100 * (1 - q["lost_10ms"])),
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
        values.update(c10_qs="%.0f percent %s" % (abs(excess), "above" if excess > 0 else "below"),
                      c10_where=("its own optimum" if moved else "the optimum of chapter 9 (its own search did not move it at a resolution "
                                 "of about %.0f percent)" % search_resolution(q)))
    r7 = os.path.join(places.folder(root, "07_f1_interference"), "results")
    o7 = O.load(r7, "optimum.json")
    r11 = os.path.join(places.folder(root, "11_d2_line"), "results")
    if os.path.exists(os.path.join(r11, "cloud.json")):           # and in the moving cloud
        c11 = {k: q["cloud"] for k, q in O.load(r11, "cloud.json")["points"].items()}
        best2 = min((k for k in c11 if k.startswith("D2")), key=lambda k: c11[k]["n_10ms"])
        values.update(d2_cloud="(%.1f ± %.1f) × 10⁻²" % (100 * c11[best2]["n_10ms"], 100 * c11[best2]["sem"]),
                      d2_cloud_field="near zero field" if best2.endswith("low") else "at high field",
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
    import config                                   # one atom of four in one site: its mean time between collisions (docs/APPROXIMATIONS.md)
    from . import trap as pair_trap
    Tr = config.STARTS["default"][0]
    values.update(pair4_thermal="%.2f" % (pair_trap.pair_collision_time_s(Tr, config.STARTS["default"][1]) / 3),
                  pair4_ground="%.2f" % (pair_trap.pair_collision_time_s(Tr, 0.0) / 3))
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
    path = os.path.join(root, "images", "thermometry.json")        # the sideband thermometry of docs/THERMOMETRY.md
    if os.path.exists(path):
        th_values, th_blocks = thermometry_content(path)
        values.update(th_values)
        blocks.update(th_blocks)
    path = os.path.join(root, "images", "optics.json")             # the optics of the cooling light on the axis, docs/OPTICS.md
    if os.path.exists(path):
        op_values, op_blocks = optics_content(path)
        values.update(op_values)
        blocks.update(op_blocks)
    r10 = os.path.join(places.folder(root, "10_trajectories"), "results")
    if os.path.exists(os.path.join(r10, "optimum.json")):         # the cloud as trajectories against one atom on the axis
        values["cloud_factor"] = factor(O.load(r10, "optimum.json")["n_10ms"] / o7["n_10ms"])
    if os.path.exists(os.path.join(r7, "start_states.json")):
        ch = start_state_changes(O.load(r7, "start_states.json"))
        values.update(start_F1=signed(ch["F = 1, equal"], 0), start_F2=signed(ch["F = 2, equal"], 0), start_all=signed(ch["all eight, equal"], 0))
    r8 = os.path.join(places.folder(root, "08_cloud"), "results")
    if os.path.exists(os.path.join(r8, "start_states.json")):
        ch8 = start_state_changes(O.load(r8, "start_states.json")).values()
        low, high = signed(min(ch8), 0), signed(max(ch8), 0)
        values["start_cloud"] = low if low == high else "%s to %s" % (low, high)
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
    values.update(depth_tip=one(trap.depth_uK()), depth_load=one(trap.loading()["depth_uK"]))     # the lattice of Fig. 1b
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
                  concept_clock="%.0f" % (100 * clock_pair(c)),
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


# the figures that take the place of tables on a split page (chapter 7 asks for them): each function returns the blocks NAME, the figure with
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
        by = [_listed(["the %s" % r[0] for r in far if abs(r[k]) > 1e-9]) for k in (1, 2)]
        far_text = (" Every tone also drives the clock state of the other ground hyperfine level, %s GHz from resonance. Through %s "
                    "these couplings shift |1,−1⟩ by %s kHz. Through %s they shift |2,+1⟩ by %s kHz."
                    % (span, by[0], signed(part[0], 2), by[1], signed(part[1], 2)))
    title = "Light shifts and scattering of the clock states by each tone."
    short = ("*__Fig. %d.%d. %s__ Together the tones shift |1,−1⟩ by %s kHz and |2,+1⟩ by %s kHz.*"
             % (chapter, number, title, signed(total[0], 1), signed(total[1], 1)))
    caption = ("*__Fig. %d.%d. %s__ At the optimum%s, through the couplings that the master equation eliminates. (a) The light shift of |1,−1⟩ "
               "(filled) and of |2,+1⟩ (hatched) by each tone and by the four together. (b) The rate at which each tone excites them, on "
               "a logarithmic scale.%s%s*" % (chapter, number, title, " for an atom on the fiber axis" if axis else "", far_text, " A 0 marks a tone whose couplings to a clock state all lie in its coherent "
                                             "block, which the master equation keeps." if any(not r[k] for r in rows for k in (1, 2, 3, 4)) else ""))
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
    panels = [phrase for _, _, _, phrase in figures.starts_panels(first)]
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
    # one sentence for each of the panels (d) to (i)
    listed = " ".join("(%s) %s." % (letter, phrase[:1].upper() + phrase[1:]) for letter, phrase in zip("defghijkl", panels))
    caption = ("*__Fig. %d.%d. %s__ The optimum of each initial temperature (radial/axial), found by its own search. (a) The initial ⟨n⟩. "
               "(b) ⟨n⟩ after 10 ms and in the stationary state%s. (c) The fraction of atoms lost in 10 ms, with an upper bound where it lies "
               "below the resolution of the master equation. %s%s%s*"
               % (chapter, number, title, ", and after 10 ms at the settings of the optimum for %s (squares)" % temperature("default")
                  if transfer else "", listed, notes,
                  " Diamonds outlined in vermilion give the optimum at high field from %s. In (b) the open diamond is its stationary ⟨n⟩."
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
    caption = ("*__Fig. %d.%d. %s__ At the optimum for %s, the atoms start from |1,−1⟩ or from equal mixtures without coherence. The "
               "mixtures are over the three sublevels of F = 1, the five of F = 2 and all eight ground sublevels. In each case the atoms have the "
               "thermal %s of %s (`python run.py start_states`, core.manifold.run_start_states). (a) ⟨n⟩ from each mixture relative to ⟨n⟩ from |1,−1⟩, "
               "against time. (b) The change of ⟨n⟩ (filled) and of the population 1 − P₀ outside the axial ground level (hatched) after 10 "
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
    routes_text = routes_text or ("The relative change of ⟨n⟩ after 10 ms with 16 instead of 8 Gauss–Legendre nodes of the emission pattern and "
                                  "with a Krylov space of 36 instead of 24 vectors. The relative change of the stationary ⟨n⟩ with 29 instead "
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
            text = ("The relative change of ⟨n⟩ after 10 ms with 16 instead of 8 Gauss–Legendre nodes of the emission pattern and with a "
                    "Krylov space of 36 instead of 24 vectors. Its relative change with a radial quadrature of the cloud on %d instead of %d "
                    "radii. The relative change of the stationary ⟨n⟩ with 29 instead of 20 axial levels" % (quad["nodes"], quad["nodes_optimum"]))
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
    """the numbers of the experiment behind the simulation and the table of the approximations for the three starts (core.trap, core.motion,
    config.py, and the results of the last chapter of the axis)"""
    import config
    from . import trap, motion, parameters as par, optimize as O, constants as k
    ld = trap.loading()
    starts = [("colder", par.STARTS["colder"]), ("default", par.STARTS["default"]), ("hotter", par.STARTS["hotter"])]
    eta = trap.lamb_dicke()
    site = motion.LATTICE
    lattice_n = lambda T: float(motion.thermal(site, site.bound, T) @ np.arange(site.bound))
    top = site.E[site.bound - 1] * 1e3                                    # kHz, the highest bound level
    wr = trap.radial_frequency_kHz()
    a_c, r_in = trap.core_radius_um(), 0.5 * config.FIBER_CORE_DIAMETER_UM          # the radius of the J0 profile, and of the inscribed circle
    w_in = r_in * config.MODE_RADIUS_UM / a_c                                        # the 1/e^2 radius of a J0 profile vanishing on that circle
    values = dict(power="%g" % (1e3 * config.TRAP_POWER_W), aom="%g" % config.CONVEYOR_AOM_MHZ, T_mol="%g" % config.MOLASSES_TEMPERATURE_UK,
                  a_c="%.1f" % a_c, r_in="%.1f" % r_in, w_in="%.1f" % w_in,
                  deeper="%.0f" % (100 * (trap.depth_MHz(radius_um=w_in) / trap.depth_MHz() - 1)),
                  height="%g" % config.LOADING_HEIGHT_MM, w0="%g" % config.MODE_RADIUS_UM, zR="%.2f" % ld["zR_mm"], w_load="%.0f" % ld["w_um"],
                  compression="%.1f" % ld["compression"], depth_load="%.0f" % float("%.1g" % ld["depth_uK"]), T_ax="%.0f" % ld["T_axial_uK"],
                  T_rad="%.0f" % ld["T_radial_uK"], T_ax_mode="%.0f" % ld["T_axial_mode_uK"], T_rad_mode="%.0f" % ld["T_radial_mode_uK"], omega_z="%.1f" % trap.axial_frequency_kHz(), omega_r="%.2f" % wr, eta="%.3f" % eta,
                  nbar_z="%.1f" % lattice_n(par.STARTS["default"][1]), nbar_r="%.0f" % radial_occupation(par.STARTS["default"][0], wr))
    last = max([d for d in places.numbered(root)                                # the latest chapter with the optimum of every start
                if all(os.path.exists(os.path.join(places.folder(root, d), "results", O.filename("optimum", st))) for st, _ in starts)])
    lost = {st: O.load(os.path.join(places.folder(root, last), "results"), O.filename("optimum", st))["lost_10ms"] for st, _ in starts}
    col = lambda f: " | ".join(f(st, T) for st, T in starts)
    lost_text = lost_fraction
    rows = ["| approximation | where it holds | " + " | ".join("%s, %g/%g µK" % (st, T[0], T[1]) for st, T in starts) + " |",
            "|---|---|---|---|---|",
            "| harmonic axial motion, %d levels below the depth | chapter 1, replaced by the lowest %d bound states of the site from chapter 2 on | %s |"
            % (trap.bound_levels(), site.bound, col(lambda st, T: "⟨n⟩ = %.3f, in the site %.3f" % (trap.thermal_occupation(T[1]), lattice_n(T[1])))),
            "| Lamb–Dicke expansion, (2η)²(2⟨n⟩ + 1) ≪ 1, at the thermal ⟨n⟩ of the lattice site | the closed forms of the theory, while the master equation from chapter 1 on does not expand | %s |"
            % col(lambda st, T: "%.2f" % ((2 * eta) ** 2 * (2 * lattice_n(T[1]) + 1))),
            "| only the bound levels: the start restricted to them, an atom recoiled above them lost | every chapter | %s |"
            % col(lambda st, T: "highest bound level populated at %s of the lowest. Lost in 10 ms: %s" % (sci(np.exp(-top / (k.KHZ_PER_UK * T[1])), 0),
                                                                                       lost_text(lost[st]))),
            "| atoms on the fiber axis, at the bottom of a site | chapters 1 to 7, while the clouds from chapter 8 on fill the core | %s |"
            % col(lambda st, T: "radial rms size %.1f µm" % trap.radial_spread(T[0])),
            "| radial motion not cooled | every chapter | %s |"
            % col(lambda st, T: "about %.0f radial quanta" % radial_occupation(T[0], wr))]
    return values, "\n".join(rows) + "\n\n*Table. The approximations of the model and their weight for each initial temperature. The losses are those of the optimum of chapter %d.*" % int(last[:2])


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
    also hold the table of the two optima (summary_table) and the two blocks of the Fano profile, and the values the initial temperature and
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
        blocks.update(fano, summary=summary_table(o, prev, previous_value(results, o), chapter))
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
    far, total = far_couplings(problem, o)
    span = far_range(problem, o)
    root = places.top(os.path.dirname(os.path.abspath(results)))
    own = os.path.exists(os.path.join(results, "far.json"))
    d = O.load(results if own else os.path.join(places.folder(root, "07_f1_interference"), "results"), "far.json")
    full, near = d["full"], d["without_far"]
    rel = 100 * (1 - near["n_10ms"] / full["n_10ms"])
    if own:         # the section of the chapter that gives what they cost, so the note only points to it
        where = ("[Clock-state light shifts and scattering](#clock-state-light-shifts-and-scattering) gives what they cost at the "
                 "optimum.")
        return ("The rows without a letter in the table under the scheme are the couplings of the tones to the other ground hyperfine "
                "level, %s GHz from resonance. These are %d of the %d couplings that the model includes. The scheme does not draw "
                "them, since they lie far beyond its range. They shift the clock states and excite the dark state. %s"
                % (span, len(far), len(total), where))
    place = "At the optimum of [chapter 7](../07_f1_interference/README.md#clock-state-light-shifts-and-scattering) for one atom on the axis"
    where = ("%s, a model without them would give ⟨n⟩ after 10 ms = %s instead of %s. That model keeps the laboratory tones of the optimum, "
             "and its ⟨n⟩ is %s percent lower. The difference comes from the excitation of |1,−1⟩ through these couplings, which that model "
             "misses. This sublevel is the main component of the dark state. These couplings give %.0f s⁻¹ of the %.0f s⁻¹ at which the "
             "light excites it%s."
             % (place, sci(near["n_10ms"], 2), sci(full["n_10ms"], 2), percent_text(rel), full["rate_g1_per_s"] - near["rate_g1_per_s"],
                full["rate_g1_per_s"],
                " ([Clock-state light shifts and scattering](#clock-state-light-shifts-and-scattering))" if own else ""))
    return ("The rows without a letter in the table under the scheme are the couplings of the tones to the other ground hyperfine "
            "level, %s GHz from resonance. These are %d of the %d couplings that the model includes. The scheme does not draw them, "
            "since they lie far beyond its range. They shift the clock states and excite the dark state, and so cost cooling. %s"
            % (span, len(far), len(total), where))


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
        outside = ". That model would also leave %s of the atoms outside the clock pair after 10 ms instead of %s" % (
            _pct_of(near["outside_10ms"]), _pct_of(full["outside_10ms"]))
    return ("Each tone also drives the sublevels of the other ground hyperfine level, %s GHz from resonance: %d of the %d couplings of "
            "the tones (Fig. %d.%d). The dark state lies mostly in |1,−1⟩, and there these weak couplings act in two ways. They "
            "shift it: through them %s %s |1,−1⟩ by %s kHz%s. The probe must be placed with this shift. And they excite it: with "
            "them, the eliminated couplings excite |1,−1⟩ at %s s⁻¹ instead of %s s⁻¹. Every photon scattered heats the axial motion "
            "and may leave the atom outside the clock pair. With the laboratory tones of the optimum held, a model that neglected them "
            "would give ⟨n⟩ after 10 ms = %s instead of %s. This value is %s percent lower, and the stationary ⟨n⟩ is %s percent lower%s "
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
    return " The rate S = −2 Im A is lowest at ν/2π = %s kHz instead, where it is %s S₀." % (signed(low["nu_kHz"], 1), _small(low["S"]))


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
    caption = ("*__Fig. %d.%d. The Fano profile of the dark state at the optimum, built from its resonances.__ The probe is offset by ν "
               "from its frequency at the optimum. Through each dressed state it excites the atom with the amplitude A_j(ν) = r_j/(ν − λ_j) "
               "(Eq. 2 of [`core/spectrum.py`](../../core/spectrum.py)). The amplitudes add to A(ν), and the excitation rate is "
               "S(ν) = −2 Im A(ν). (a) Modulus of the amplitude of each resonance and of their sum over the whole spectrum, in units of "
               "S₀/2. Here S₀ = Ω_p²/Γ is the peak rate of the probe transition alone (dotted). The shaded band is the range of (c) to (e). "
               "(b) Their phases, those of the response −A_j. The phases turn by π across each resonance. (c, d) The same around the carrier "
               "and the motional sidebands. Their modulus scale shows the cancellation near the carrier. (e) The spectrum S(ν)/S₀ there on a "
               "logarithmic scale, with its values at the carrier (ν = 0) and at the two motional sidebands. The red sideband at "
               "ν = +(E₁ − E₀)/ħ cools, and the blue sideband at ν = −(E₁ − E₀)/ħ heats. The arrow marks the full width at half maximum of "
               "the narrow peak.%s*"
               % (chapter, number, second_caption))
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
        # the values of the spectrum that panel (e) writes are left to the figure: a table gives the offset, the width and the ratio of
        # the narrow peak, of each Lambda system where there are two
        rows = [("offset from the red sideband", "%s kHz" % signed(m["peak_kHz"] - m["sideband_kHz"], 1)),
                ("width γ/2π (full width at half maximum)", "%.1f kHz, %s Γ" % (m["width_kHz"], _small(m["width_rel"]))),
                ("excitation of the red sideband relative to the blue one", ratio_text(m["asymmetry"]))]
        if second is None:
            table = ["| | narrow peak |", "|---|---|"] + ["| %s | %s |" % r for r in rows]
            lead = "The table gives the narrow peak and its offset from the red sideband at %s kHz (e)." % signed(m["sideband_kHz"], 1)
        else:
            values2 = ("%s kHz" % signed(m2["peak_kHz"] - m2["sideband_kHz"], 1), "%.1f kHz" % m2["width_kHz"], ratio_text(m2["asymmetry"]))
            table = (["| | clock Λ system | second Λ system |", "|---|---|---|"] +
                     ["| %s | %s | %s |" % (r + (v,)) for r, v in zip(rows, values2)])
            lead = ("The second Λ system is driven through %s. The table gives the narrow peak of each Λ system and its offset from the "
                    "red sideband at %s kHz (e)." % (through2, signed(m["sideband_kHz"], 1)))
        text = text.split("\n\n")[0] + "\n\n" + lead + "\n\n" + "\n".join(table)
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
    at = [sb, -sb, 0.0]
    (red1, blue1, c1), (red2, blue2, c2) = [g.spectrum(at) / S0 for g in (f, second)]
    share = lambda a, b: "%.0f" % (100 * p2 * b / (p1 * a + p2 * b))
    d1, d2 = f.cancellation(), second.cancellation()
    n1, n2 = f.narrow()[0] / kHz, second.narrow()[0] / kHz
    k1, k2 = f.peak(), second.peak()
    states = ("the clock system |1,−1⟩–|2′,0⟩–|2,+1⟩ and the second system |1,0⟩–|2′,+1⟩–|2,+2⟩, the same three sublevels translated "
              "by one unit of m")
    if paths:
        caption = ("*__Fig. %d.%d. The two Λ systems of the probe and the control at the optimum, in the representation of Fano.__ The colors "
                   "are those of the level scheme: the clock system (vermilion) and the second system translated by one unit of m (reddish purple). "
                   "Each reaches its excited state through F′ = 2 and through F′ = 1. (a, b) The modulus of the amplitude of the path of each system "
                   "through each excited sublevel and of their sum A(ν). The amplitude of a path is A_k(ν) = b_k[(ν − H)⁻¹b]_k with the "
                   "Hamiltonian H and the probe couplings b of Eq. (1) of [`core/spectrum.py`](../../core/spectrum.py). The moduli are in units of "
                   "S₀/2 of the probe transition of the clock system, around the carrier and the motional sidebands. (c, d) Their phases. "
                   "(e) The spectrum S(ν) = −2 Im A(ν) of each "
                   "system, and the sum of the two weighted by the populations of the systems after 10 ms at the optimum. (f) The weighted rates "
                   "pS/S₀ at the blue sideband, the carrier and the red sideband. Here p is the population of each system.*" % (chapter, number))
        r1, r2 = f.ratios(), second.ratios()
        g1, g2 = f.without_decay(), second.without_decay()
        alone = max(h.only(k).cancellation()["depth"] for h in (g1, g2) for k in range(len(h.b) - 1))
        first = ("The probe and the control drive two Λ systems at once. These systems are %s. Each reaches its excited state through two paths, "
                 "through F′ = 2 and through F′ = 1. The two paths of one system start and end in the same ground sublevels: their amplitudes add "
                 "before the rate is taken, and they interfere (a to d). The table gives the ratio of the probe to the control coupling on "
                 "each path.\n\n"
                 "| path | clock system | second system |\n|---|---|---|\n"
                 "| through F′ = 2 | %s | %s |\n"
                 "| through F′ = 1 | %s | %s |\n\n"
                 "The two ratios of each system have opposite signs, so that "
                 "no superposition of the two ground sublevels is dark on both paths. Without the decay of the F = 2 sublevel through the "
                 "other tones, each path alone has an exact dark state. There 2|A|/S₀ falls to %s. With both paths the sum falls at best to %s for "
                 "the clock system at ν/2π = %s kHz. For the second system it falls to %s at %s kHz."
                 % (states, signed(r1[0], 4), signed(r2[0], 4), signed(r1[1], 4), signed(r2[1], 4), depth_text(alone),
                    _small(g1.cancellation()["depth"]), signed(g1.cancellation()["nu_kHz"], 1), _small(g2.cancellation()["depth"]),
                    signed(g2.cancellation()["nu_kHz"], 1)))
    else:
        caption = ("*__Fig. %d.%d. The two Λ systems of the probe and the control at the optimum, in the representation of Fano.__ The colors "
                   "are those of the level scheme: the clock system (vermilion) and the second system, translated by one unit of m (reddish purple). (a, b) "
                   "The modulus of the amplitude of the broad and the narrow resonance of each system (Eq. 2 of "
                   "[`core/spectrum.py`](../../core/spectrum.py)) and of their sum A(ν). The moduli are in units of S₀/2 of the probe transition of "
                   "the clock system, around the carrier and the motional sidebands. (c, d) Their phases. (e) The spectrum S(ν) = −2 Im A(ν) of each "
                   "system, and the sum of the two weighted by the populations of the systems after 10 ms at the optimum. (f) The weighted rates "
                   "pS/S₀ at the blue sideband, the carrier and the red sideband. Here p is the population of each system.*" % (chapter, number))
        offset = d2["nu_kHz"] - d1["nu_kHz"]
        first = ("The probe and the control drive two Λ systems at once. These systems are %s. Each has a Fano profile of its own. Below its "
                 "narrow resonance the broad and the narrow amplitude have nearly opposite phases. They cancel where their moduli are equal, at "
                 "the two-photon resonance of the system. This resonance lies at ν/2π = %s kHz for the clock system and %s kHz for the second "
                 "(a to d). The two resonances lie %.0f kHz apart. The Zeeman shifts at the field of the optimum (B = %s mG) give %.0f kHz of "
                 "this. The light shifts of the two pairs of ground sublevels by the other tones give the remaining %.0f kHz."
                 % (states, signed(d1["nu_kHz"], 1), signed(d2["nu_kHz"], 1), offset, signed(1e3 * B_G, 0), zeeman_kHz, offset - zeeman_kHz))
    second_par = ("Above the minimum of its sum each narrow amplitude turns by π and the narrow peak appears. The table compares the narrow "
                  "peaks of the two systems (e).\n\n"
                  "| | clock system | second system |\n|---|---|---|\n"
                  "| dipole factor of the control leg | 1/4 | 1/6 |\n"
                  "| shift of the narrow peak from the minimum by the control | %.0f kHz | %.0f kHz |\n"
                  "| narrow peak ν/2π | %s kHz | %s kHz |\n"
                  "| dipole factor of the probe leg | 1/12 | 1/4 |\n"
                  "| height of the narrow peak | %.2f S₀ | %.2f S₀ |\n\n"
                  "The control leg of the second system has the smaller dipole factor, and the control shifts its peak less. The offset of the "
                  "two minima makes up the difference. Both narrow peaks therefore lie on the red sideband at %s kHz. The probe leg of the "
                  "second system has the larger dipole factor. Its peak is therefore higher, and each of its atoms is excited on the red "
                  "sideband %s times as fast."
                  % (n1 - d1["nu_kHz"], n2 - d2["nu_kHz"], signed(k1[0] / kHz, 1), signed(k2[0] / kHz, 1), k1[1] / S0, k2[1] / S0,
                     signed(sb / kHz, 1), factor(red2 / red1)))
    third = ("With σ light and the field along the axis the two systems do not interfere. Their ground sublevels differ in m_F by an odd "
             "number, and a pair of σ couplings changes m_F by 0 or ±2 ([Sect. T.20](%s)). An atom is thus in one system or the other, and their rates add. The weights are the populations of the systems "
             "after 10 ms, %.2f and %.2f. An atom passes from one system to the other only through an excitation and a spontaneous emission. "
             "The second system gives %s percent of the weighted rate on the red sideband, which cools. It gives %s percent of the weighted "
             "rate on the blue sideband, which heats. The carrier lies %s kHz from the lowest rate of the second system. At the carrier this system "
             "scatters %s S₀ against %s S₀ for the clock system and gives %s percent of the weighted rate (f)."
             % ("../../theory/magnetic_field.md#t20-the-second-λ-system", p1, p2, share(red1, red2), share(blue1, blue2),
                "%.0f" % abs(second.lowest()["nu_kHz"]), _small(c2), _small(c1),
                share(c1, c2)))
    short = None
    if split:
        caption = caption.replace("(reddish purple)", "(purple)")        # the name of the color in the level scheme and its caption
        parts = "through F′ = 2, through F′ = 1" if paths else "of the broad and the narrow resonance"
        short = ("*__Fig. %d.%d. The two Λ systems at the optimum.__ The clock (vermilion) and the second (purple) Λ system: moduli (a, b) "
                 "and phases (c, d) of the amplitudes %s and of their sum, excitation rates (e), and rates weighted by the populations of the systems (f). %s*"
                 % (chapter, number, parts, "The path through F′ = 1 leaves neither system an exact dark state." if paths else
                    "Both narrow peaks lie within %.1f kHz of the red sideband." % (max(abs(k1[0] - sb), abs(k2[0] - sb)) / kHz)))
    return _section("interference", "The two Λ systems", image, caption, "%s\n\n%s\n\n%s" % (first, second_par, third), short)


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
        """the row of the table of the offsets of the field at which <n> reaches factor times its value at the optimum: each side, or
        beyond the finest scans, which reach 250 mG"""
        cell = lambda s_, v: ("%+.0f mG" % (s_ * v)).replace("-", "−") if v is not None else "beyond %s250 mG" % ("−" if s_ < 0 else "+")
        return "| %g times its value | %s | %s |" % (factor, cell(-1, change(-1, factor)), cell(1, change(1, factor)))
    # the entries across the axis, shown only when computed with the coherent model of a tilted field (tilt_coherent); without them the
    # noise averages along the axis are panel (c)
    tilt = tilt_coherent(field)
    transverse = {r["B_t_mG"]: r["n_10ms"] for r in field["transverse"]}
    noise_panel = "d" if tilt else "c"
    sigmas = ", ".join("%g" % r["sigma_mG"] for r in field["noise"]["optimum"]["averages"])
    steps = {name: (half, step) for name, half, step in manifold.FIELD_SCANS}
    # the wide axial scan and the transverse scan: their values, or on a split page, which shows the figure on its README.md, their ratios
    # to <n> at the optimum
    wide = ("⟨n⟩ after 10 ms lies between %s and %s for 1 G ≤ |B| ≤ %g G, and is largest, %s, at B = %s G (Fig. %d.%da)."
            % (sci(min(far)), sci(max(far)), steps["wide"][0], sci(top[1]), signed(top[0], 2), chapter, number))
    tilted = ("at B_t = 1, 10 and 50 mG, ⟨n⟩ after 10 ms is %s, %s and %s" % (nval(transverse[1.0]), nval(transverse[10.0]), nval(transverse[50.0]))
              if tilt else None)
    if split:
        wide = ("⟨n⟩ after 10 ms for 1 G ≤ |B| ≤ %g G is %s to %s times its value at the optimum field (Fig. %d.%da)."
                % (steps["wide"][0], factor(min(far) / n0), factor(max(far) / n0), chapter, number))
        tilted = ("a transverse field of 10 mG raises ⟨n⟩ after 10 ms by %s percent, and one of 50 mG by a factor of %s"
                  % (_percent(100 * (transverse[10.0] / n0 - 1)), factor(transverse[50.0] / n0)) if tilt else None)
    caption = ("*__Fig. %d.%d. Cooling against the magnetic field.__ ⟨n⟩ after 10 ms from %s at the settings "
               "of the optimum. (a) Along the fiber axis over ±%g G in steps of %g G (dots), with the scans around the optimum merged. The "
               "dotted line marks the clock field of chapter 5, +%.3f G. There the clock transition is stationary in the field (it is not at "
               "the opposite sign). The star marks the optimum. (b) Along the axis within ±%g mG of the "
               "optimum, in steps of %g mG. %s*"
               % (chapter, number, temperature("default"), steps["wide"][0], steps["wide"][1], clock_field_G, 1e3 * steps["finest"][0],
                  1e3 * steps["finest"][1],
                  "(c) Against a transverse field at the axial field of the optimum. The dotted line is ⟨n⟩ without it. (d) Averaged over a "
                  "quasi-static Gaussian field noise against its rms. The noise is along the axis (filled) or isotropic with the same rms in "
                  "each Cartesian component (open). The dotted line is ⟨n⟩ without noise." + (
                      " The dashed line is the same average at the other optimum of the search, B = %s G." % signed(field["noise"]["other"]["B_G"], 1)
                      if "other" in field["noise"] else "") if tilt else
                  "(c) Averaged over a quasi-static Gaussian field noise along the axis, against its rms. The dotted line is ⟨n⟩ without "
                  "noise."))
    peak = "excitation spectrum"
    if f2 is not None:
        width, peak = f2.metrics()["width_kHz"], "second Λ system"
    text = ("Along the axis the field moves the two-photon resonance of the second Λ system against that of the clock pair by %.2f MHz/G. "
            "The narrow peak of the %s is γ/2π = %.1f kHz wide at half maximum. The cooling therefore changes on a field "
            "scale of about %.0f mG. The scans "
            "around the optimum resolve it in steps of %g mG within ±%g mG and of %g mG within ±%g mG. At the settings of the optimum, "
            "%s Around the optimum at B = %s G, the table gives the offsets of the field at which ⟨n⟩ reaches a multiple of its value (b). "
            "Along these scans every other setting is referred to the shifted transitions, so the tones follow the field."
            "\n\n| ⟨n⟩ after 10 ms | offset below the optimum | offset above the optimum |\n|---|---|---|\n%s\n%s%s\n\n"
            "Field noise slower than the 10 ms of cooling is quasi-static for each atom, and the averages of panel (%s) treat all noise in "
            "this way. Drifts over seconds to hours from the temperature and the currents of the laboratory are of this kind. A "
            "calibration of the field on the atoms removes them between runs, for instance by maximizing the cooling itself. Noise at the "
            "line frequency of 50 or 60 Hz changes the field within one cooling. For it the quasi-static average is an approximation. For "
            "scale, an unshielded laboratory typically shows field noise of order 1 to 10 mG at the line frequency. A magnetic shield with "
            "active stabilization brings it to the order of 0.1 mG or below. The averages span this range with the rms values "
            "%s mG. %s"
            % (abs(slope), peak, width, abs(width / slope), 1e3 * steps["finest"][1], 1e3 * steps["finest"][0], 1e3 * steps["fine"][1],
               1e3 * steps["fine"][0], wide, signed(B0, 3), within(1.1), within(2),
               ("\n\nA transverse field B_t tilts the quantization axis by arctan(B_t/|B|). Each beam is σ with respect to the fiber. With "
                "respect to the field it also has a π component and a component of the opposite σ. These components open transitions out of the dark state. "
                "In panel (c) %s." % tilted)
               if tilt else "", noise_panel, sigmas,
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
        text = ("Every scan and average of this section re-tunes the four tones at each field, as an experiment recalibrated at each "
                "field would. The dash-dotted curves hold the tones at their frequencies instead. " + text.replace(along, ""))
        text += ("\n\nThe re-tuned control and probe keep their detunings from the shifted clock transitions. They also keep the two-photon detuning "
                 "δ_eff between the light-shifted clock states. Noise faster than any recalibration leaves the tones at their laboratory "
                 "frequencies instead. The tones may thus be held at their frequencies, powers and polarizations at the optimum (dash-dotted "
                 "in %s). ⟨n⟩ after 10 ms then differs from its re-tuned value by at most the amounts of the table.\n\n"
                 "| with the tones held | largest difference of ⟨n⟩ after 10 ms |\n|---|---|\n"
                 "| axial field within ±%g mG | %s percent |\n%s"
                 "| averages over a noise of up to %g mG rms | %s percent |\n"
                 "| averages over a larger noise | %s percent |\n\n"
                 "Up to %g mG rms %s for both protocols. With the tones held and the field "
                 "reversed to B = %s G, ⟨n⟩ after 10 ms is %s. This value is %s times that at the optimum. The two-photon resonance of the "
                 "second Λ system then lies on the other side of that of the clock pair ([Design choices](../../docs/DESIGN.md#sign-of-the-field))."
                 % ("b to d" if tilt else "b and c", 1e3 * steps["finest"][0], _percent(held["scan"]),
                    "| transverse field of up to %g mG | %s percent |\n" % (max(manifold.TRANSVERSE_MG), _percent(held["transverse"]))
                    if tilt else "", HELD_NOISE_MG, _percent(held["noise"]), _percent(held["noise_beyond"]), HELD_NOISE_MG,
                    "the averages of the table above hold" if table else "the averages of panel (%s) hold" % noise_panel,
                    signed(fixed["reversed"]["B_G"], 3), sci(n_rev), factor(n_rev / n0)))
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
        text += ("At larger rms the table gives them as multiples of that value (%s)." if close else
                 "The table gives them as multiples of ⟨n⟩ at the exact field (%s).") % panel
        head = "| rms of the noise | along the axis | isotropic |\n|---|---|---|" if len(kinds) == 2 else \
            "| rms of the noise along the axis | multiple of ⟨n⟩ at the exact field |\n|---|---|"
        text += "\n\n" + head + "".join("\n| %g mG | %s |" % (r["sigma_mG"], " | ".join(factor(r[k] / n0) for k in kinds)) for r in far)
    other = field["noise"].get("other")
    if other:
        q = other["averages"]
        dev = max(abs(r[k] / q[0][k] - 1) for r in q for k in kinds)
        text += ("\n\n" if far else " ") + (
            "At the other optimum of the search at B = %s G, the averages stay within %s percent of their value at the smallest rms up "
            "to %g mG rms (dashed)." % (signed(other["B_G"], 1), up(100 * dev, 0) if dev >= 0.01 else up(100 * dev, 1), q[-1]["sigma_mG"]))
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
    out1 = {k: float(leak_populations([sweep["ground"][k][one]])["outside"][0]) for k in ("low", "high")}
    lp = {k: leak_populations(o["ground_t"]) for k, o in (("low", low), ("high", high))}
    t_ms = np.array(high["times_us"]) * 1e-3
    fig = lambda key: "Fig. %d.%d" % (chapter, numbers[key])
    pct = lambda x: "%s percent" % ("%.0f" % (100 * x) if x >= 0.095 else "%.1f" % (100 * x) if x >= 0.0095 else "%.2f" % (100 * x))
    muB = K.MU_B_MHZ_PER_G * abs(s_high["B_G"])
    second = abs(second_detuning(problem.model))
    gF = lambda F, e=False: (0.5 if F == 2 else -0.5) if not e else (1 / 6 if F == 2 else -1 / 6)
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
        minimum = ("The minimum lies near μ_B B = ħΔ, where the probe stands midway between the transitions out of |1,0⟩ and |1,+1⟩ and "
                   "empties both quickly ([Sect. T.23](%s))." % HIGH_FIELD_ANCHOR)
    else:
        match = "is %.2f times" % ratio
        near = sorted((("probe", 1, 1), ("probe", 1, 0), ("control", 2, -1), ("control", 2, 0)), key=lambda q: abs(D[q]))[:2]
        det = lambda q: ("%+.1f MHz" % D[q]).replace("-", "−")
        state = lambda q: "|%d,%s⟩" % (q[1], ("%+d" % q[2]).replace("+0", "0").replace("-", "−"))
        minimum = ("The minimum lies at μ_B B = %.2f ħΔ and not near μ_B B = ħΔ, where the probe would stand midway between the transitions "
                   "out of |1,0⟩ and |1,+1⟩ ([Sect. T.23](%s)). There the %s lies %s from the transition out of %s and the %s %s from that "
                   "out of %s. Both lie within the natural width Γ/2π = %.2f MHz and so empty these sublevels on resonance."
                   % (ratio, HIGH_FIELD_ANCHOR, near[0][0], det(near[0]), state(near[0]), near[1][0], det(near[1]), state(near[1]),
                      high["Gamma_MHz"]))
    p1 = ("The magnetic field has two optima, and the second one cools by another mechanism (%sa). The difference lies in what happens to "
          "the atoms that leave the clock pair:\n\n"
          "* **Where the atoms leak.** The probe and the control excite the clock pair almost only to |2′,0⟩. Two times in three this "
          "state decays out of the clock pair into |1,0⟩, |1,+1⟩ or |2,−1⟩ ([Sect. T.18](%s)). There the clock Λ system no longer "
          "cools the atom, and the photons that return it to the clock pair heat it.\n"
          "* **Near zero field at %s,** |1,0⟩ is a ground sublevel of the second Λ system. The field places the narrow resonance of this "
          "system near that of the clock system ([%s](%s)). The atoms that land there are cooled where they are.\n"
          "* **At %s,** the Zeeman energy μ_B B/h = %.1f MHz %s the detuning Δ/2π = %.1f MHz of the probe and the control. The Zeeman "
          "shifts then bring the tones within %.0f to %.0f MHz of the transitions out of these three sublevels and |2,0⟩. Both tones stay %.1f MHz "
          "from the transitions of the clock pair. The cooling light itself thus returns the leaked atoms to the clock pair.\n"
          "* **At the intermediate field of 1 G,** neither happens. The table gives the cooling there with the settings of each optimum "
          "(%sa, b).\n\n"
          "| at 1 G, with the settings of | the optimum near zero field | the optimum at high field |\n|---|---|---|\n"
          "| ⟨n⟩ after 10 ms, as a multiple of its value at the optimum | %s | %s |\n"
          "| atoms outside the clock pair after 10 ms | %s | %s |\n\n"
          "%s"
          % (fig("cooling"), LEAKS_ANCHOR, field_text(s_low["B_G"]), numbers.get("fano_title", "Fano profile and the two Λ systems"), paths,
             field_text(s_high["B_G"]), muB, match, s_high["Delta_MHz"],
             min(abs(x) for x in leaks), max(abs(x) for x in leaks), D[("probe", 1, -1)], fig("cooling"), factor(n1["low"] / low["n_10ms"]),
             factor(n1["high"] / high["n_10ms"]), pct(out1["low"]), pct(out1["high"]), minimum))
    p2 = ("The optimum at high field comes from the search %s. This search converges at B = %s, with ⟨n⟩ after 10 ms = %s (Table %d.%d). "
          "This value is %s times that of the optimum near zero field, and %s of the atoms are in the axial ground level. Apart from the "
          "field, the settings of this optimum differ little from those of the optimum near zero field. The control is detuned by "
          "Δ/2π = %.1f MHz, against %.1f MHz."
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
    table = "\n".join(["| | near zero field | at high field |", "|---|---|---|"] + ["| %s | %s | %s |" % r for r in rows])
    table += ("\n\n*Table %d.%d. The optimum near zero field and the optimum at high field for the initial temperature of %s (radial/axial), "
              "with every atom initially in |F = 1, m_F = −1⟩.*" % (chapter, numbers["table"], temperature("default")))
    scheme = ("![The level scheme at the optimum at high field](images/%s.png)\n\n*__%s. The level scheme at the optimum at high field.__ At "
              "B = %s, drawn as Fig. %d.1 with the population of each sublevel after 10 ms. Red marks the transitions out of the sublevels "
              "into which the atoms leak. The Zeeman shifts bring these transitions within %.0f to %.0f MHz of the tones, against %.1f MHz "
              "for the transitions of the clock pair.*"
              % (names["scheme"], fig("scheme"), field_text(s_high["B_G"]), chapter, min(abs(x) for x in leaks), max(abs(x) for x in leaks),
                 D[("probe", 1, -1)]))
    p3 = ("Near zero field the Zeeman shifts are tens of kilohertz, and every transition of the probe and the control lies at nearly the same "
          "detuning Δ. At %s they are %.0f MHz per unit of m in the ground state (μ_B B/2h) and %.0f MHz in F′ = 2 (μ_B B/6h, %s). They "
          "separate the transitions by tens of megahertz. The table gives the detunings of the tones from the transitions out of the leak "
          "sublevels.\n\n"
          "| tone | transition | detuning |\n|---|---|---|\n"
          "| probe | \\|1,+1⟩ → \\|2′,+2⟩ | %s MHz |\n"
          "| probe | \\|1,0⟩ → \\|2′,+1⟩ | %s MHz |\n"
          "| control | \\|2,−1⟩ → \\|2′,−2⟩ | %s MHz |\n"
          "| control | \\|2,0⟩ → \\|2′,−1⟩ | %s MHz |\n\n"
          "Both tones stay %.1f MHz from the transitions of the clock pair. Closer to resonance, the tones scatter the atoms out of the leak sublevels several times faster than near zero field. "
          "The dark state of the clock pair keeps the detuning that sets its narrow resonance. The second Λ system lies %.0f MHz from its "
          "two-photon resonance and no longer cools."
          % (field_text(s_high["B_G"]), muB / 2, muB / 6, fig("scheme"), signed(leaks[0], 1), signed(leaks[1], 1), signed(leaks[2], 1),
             signed(leaks[3], 1), D[("probe", 1, -1)], second))
    # how fast the atoms that leak come back: the largest population of each leak sublevel and when, at each optimum
    peak = {k: {leak: (float(np.nanmax(lp[k][leak])), float(t_ms[int(np.nanargmax(lp[k][leak]))])) for leak in ("1,0", "1,+1", "2,-1")}
            for k in ("low", "high")}
    cooling = ("![Low-field and high-field operating points](images/%s.png)\n\n*__%s. The two optima of the field.__ (a) ⟨n⟩ after 10 ms against the "
               "axial field, and the two optima (stars). Every other setting of the optimum near zero field (solid) or of the optimum at high "
               "field (dashed) is held, referred to the transitions shifted at each field. (b) The population outside the clock pair after "
               "10 ms, the same way. (c) ⟨n⟩ against time at each optimum, and its stationary value (dotted). (d) The populations of |1,0⟩, "
               "|1,+1⟩ and |2,−1⟩ against time at each optimum. These are the sublevels into which |2′,0⟩ decays out of the clock pair. "
               "(e, f) ⟨n⟩ after 10 ms relative to its value at each optimum with every other setting held. It is drawn against a common "
               "change of the powers of the control and the probe and against the two-photon detuning δ_eff between the light-shifted clock "
               "states. The gray line marks a rise by 10 percent.*" % (names["cooling"], fig("cooling")))
    at1 = {k: float(np.exp(np.interp(np.log(1000.0), np.log(o["times_us"]), np.log(o["n_t"])))) for k, o in (("low", low), ("high", high))}
    p4 = ("The populations of %sd show the two mechanisms. The table gives the population of |1,0⟩ at each optimum.\n\n"
          "| population of \\|1,0⟩ | near zero field | at high field |\n|---|---|---|\n"
          "| largest | %s at %s ms | %s at %s ms |\n| after 10 ms | %s | %s |\n\n"
          "Near zero field the second Λ system cools the atoms in |1,0⟩. At high field the sublevels |1,+1⟩ and "
          "|2,−1⟩ stay below %s and %s. The tones return the atoms that leak to the clock pair instead of cooling them where they land. "
          "After 1 ms ⟨n⟩ is %s at high field and %s near zero field "
          "(%sc). Table %d.%d gives the changes of the powers and of δ_eff that raise ⟨n⟩ after 10 ms by 10 percent within the "
          "scanned ranges (%se, f)."
          % (fig("cooling"), pct(peak["low"]["1,0"][0]), "%.2g" % peak["low"]["1,0"][1], pct(peak["high"]["1,0"][0]),
             "%.2g" % peak["high"]["1,0"][1], pct(lp["low"]["1,0"][-1]), pct(lp["high"]["1,0"][-1]),
             pct(peak["high"]["1,+1"][0]), pct(peak["high"]["2,-1"][0]), nval(at1["high"]), nval(at1["low"]), fig("cooling"),
             chapter, numbers["table"], fig("cooling")))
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
            near = (" Near zero field and with the tones held as well, ⟨n⟩ rises by 10 percent when the field moves by %s. The table of "
                    "[Magnetic field](#magnetic-field) gives the offsets with tones that follow the field."
                    % near_span) if near_span else ""
        p_field.append("With the tones held at their frequencies, the axial field at high field may move by %s before ⟨n⟩ after 10 ms rises "
                       "by 10 percent.%s A field of %g G across the axis %s ⟨n⟩ after 10 ms at high field by %s percent.%s"
                       % (span or "more than 1 G", near, far["B_t_G"], "raises" if far["n_10ms"] > ref else "lowers",
                          percent_text(abs(100 * (far["n_10ms"] / ref - 1))),
                          "" if far["n_10ms"] > ref else " The search varies the field along the axis alone, so this optimum may "
                          "still improve across it."))
        p_field.append("The sign of the field matters here as well. With the field reversed to B = %s and every other setting referred to "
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
    # the two optima first, the figure that shows the two minima and the mechanism, then the optimum at high field and its scheme
    return {"highfield": "\n\n".join([p1, cooling, p4, p2, table, scheme, p3] + p_field + [p5, fano, proc])}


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
               "axis, at the optimum%s. (b) The offset ε(r) = δ₊ − ω_z − δ_eff of the narrow resonance from the local red sideband. The offset "
               "follows from Eq. (T.10) at the local detuning, Rabi frequency, axial frequency and two-photon detuning between the "
               "light-shifted clock states (`local_resonance` in [`core/cloud.py`](../../core/cloud.py)). The band is ±γ₊/2 at the optimum. "
               "(c) The radial distribution of Eq. (A2) of [Appendix B](APPENDIX.md#b-thermal-distribution-and-quadrature) for the atoms of the cloud and the initial "
               "temperatures of %s. "
               "The dotted lines mark the cut of the cloud, where the local depth falls to a tenth of its value on the axis.*"
               % (chapter, number, temperature("default"), "" if prev is None else " and at the optimum of chapter %d" % (chapter - 1),
                  _listed([temperature(k).replace(" µK", "") for k in ("colder", "default", "hotter")]) + " µK"))
    text = ("The laser frequencies and powers are set on the axis. Off the axis the light shift of the narrow resonance falls faster than "
            "the local red sideband at ω_z √p(r). By Eq. (T.10) this shift is δ₊ ≃ Ω²p(r)/4Δ(r). The intensity p(r) enters it linearly. "
            "The control detuning Δ(r) grows as the Stark shift of the lattice light on the D1 line falls, from %.1f MHz on the axis to "
            "%.1f MHz at the cut. The narrow resonance therefore moves down across the red sideband as r grows (b). "
            % (rows[0]["Delta_MHz"], rows[-1]["Delta_MHz"]))
    if r_star is not None:
        text += ("At the optimum the closed form places it ε/2π = %.0f kHz above the red sideband on the axis. This offset is the "
                 "coordinate ε of the search, while the Fano profile of Sect. %d.6 gives the peak of the full model. The offset is more than "
                 "the half-width of the narrow resonance, %.0f kHz. The resonance reaches the red sideband at r = %.1f µm, where p(r) = %.2f. "
                 "Near this radius an atom cools best (a).\n\n"
                 "| frozen atom | ⟨n⟩ after 10 ms |\n|---|---|\n| at r = %.1f µm, where it cools best | %s |\n| on the axis | %s |\n\n"
                 "Half of the atoms "
                 "of the cloud lie within %.1f µm of the axis (c). Few atoms are on the axis. The optimum thus gives up the cooling there for "
                 "the cooling where most of them are. "
                 % (eps[0], chapter, 0.5 * rows[0]["gamma_plus_kHz"], r_star, float(np.interp(r_star, r, [q["p"] for q in rows])),
                    best["r_um"], nval(best["n_10ms"]), sci(n[0]), r_half))
        uniform = sites["uniform"]
        eps_u = np.array([q["epsilon_kHz"] for q in uniform])
        r_u = _down_crossing(r, eps_u)
        at_best = uniform[int(np.argmin(n))]["n_10ms"]
        text += ("With the 795 nm intensity of the axis at every radius, the resonance %s. The atom at r = %.1f µm then reaches ⟨n⟩ = %s "
                 "after 10 ms instead (a, b). The fall of the intensity of the cooling light is thus what brings the resonance onto the red "
                 "sideband away from the axis. "
                 % ("stays above the red sideband inside the cut by at least %.0f kHz" % eps_u.min() if r_u is None else
                    "reaches the red sideband only at r = %.1f µm" % r_u, best["r_um"], sci(at_best)))
    else:
        text += ("At the optimum it lies %s the red sideband on the axis and does not cross it inside the cut. ⟨n⟩ after 10 ms is "
                 "lowest at r = %.1f µm: %s against %s on the axis (a). " % (_offset(eps[0]), best["r_um"], nval(best["n_10ms"]), sci(n[0])))
    if prev is not None:
        n_prev = np.array([q["n_10ms"] for q in prev])
        r_cross = _down_crossing(r, np.log(n) - np.log(n_prev))
        eps_prev = np.array([q["epsilon_kHz"] for q in prev])
        where = ("farther below it at every other radius" if np.all(eps_prev[1:] < min(eps_prev[0], 0)) else
                 "below it at every other radius" if np.all(eps_prev[1:] < 0) else
                 "above it at every other radius" if np.all(eps_prev[1:] > 0) else "on both sides of it across the core")
        text += ("The optimum of chapter %d was found for an atom on the axis. At that optimum the closed form places the narrow resonance %s "
                 "the red sideband on the axis and %s. An atom on the axis then cools to %s, %s times lower than at the optimum of this chapter. "
                 % (chapter - 1, _offset(eps_prev[0]), where, sci(n_prev[0]), factor(n[0] / n_prev[0])))
        text += ("However, every atom beyond r = %.1f µm cools less" % r_cross if r_cross is not None else
                 "However, the atoms off the axis cool less")
        text += (". The cloud reaches %s after 10 ms, against %s at the optimum of this chapter. " % (nval(previous_n), nval(opt["n_10ms"]))
                 if previous_n is not None else ". ")
    # sites.json gives for each start the fraction of the thermal distribution in the core that the population leaves out (core.cloud.left_out)
    text += ("The population leaves out a fraction of the thermal distribution in the core. These are the atoms above the depth of the trap "
             "and the bound atoms whose orbits reach beyond the cut at %.1f µm. The table gives this fraction for each initial temperature."
             "\n\n"
             "| initial temperature | fraction left out |\n|---|---|\n%s\n\n"
             "Averaged over the cloud, ⟨n⟩ after 10 ms is %s. This value is %s times that on the axis."
             % (sites["r_cut_um"], "\n".join("| %s | %.2f |" % (temperature(k), beyond[k]) for k in ("colder", "default", "hotter")),
                nval(opt["n_10ms"]), factor(opt["n_10ms"] / n[0])))
    if split:
        # a split page has no numbered sections: the Fano profile is named by its figure; the short caption states where an atom cools
        # best, and where the closed form brings the narrow resonance onto the red sideband
        text = text.replace("the Fano profile of Sect. %d.6" % chapter, "the Fano profile of Fig. %d.5" % chapter)
        short = ("*__Fig. %d.%d. Cooling across the fiber core.__ ⟨n⟩ after 10 ms of an atom frozen at the distance r from the axis (a), the offset of its narrow resonance "
                 "from the local red sideband (b), and the radial distribution of the atoms for each initial temperature (c). An atom "
                 "cools best at r = %.1f µm%s.*" % (chapter, number, best["r_um"], "" if r_star is None else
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
    caption = ("*__Fig. %d.%d. The radial motion at the optimum.__ (a) For an atom at rest at the distance r from the axis, its stationary "
               "⟨n⟩ n_s and its ⟨n⟩ after 10 ms from the start. Both are shown up to the cut of the cloud. (b) ⟨n⟩ of the cloud against "
               "time, for the moving atoms and for the same atoms at rest at their starting positions. (c) ⟨n⟩ of one atom against time, "
               "with n_s of the site where the atom is. Its orbit reaches %.1f µm from the axis and passes %.1f µm from it. (d) ⟨n⟩ after "
               "10 ms of the atoms of each orbit against the largest distance of the orbit from the axis. Both the moving atoms and the atoms "
               "at rest at their starting positions are shown.*"
               % (chapter, number, e["r_max_um"], min(e["r_um"])))
    text = ("At the optimum the stationary ⟨n⟩ n_s of an atom at rest depends on its distance from the axis (a).\n\n"
            "| atom at rest | n_s |\n|---|---|\n| on the axis | %s |\n| %.1f µm from the axis, where it cools best | %s |\n"
            "| %.1f µm from the axis, near the cut | %s |\n\n"
            "Near the cut an atom at rest relaxes at %.2f ms⁻¹, against %.2f ms⁻¹ on the axis. A moving atom passes through these sites "
            "in turn. Its ⟨n⟩ falls in steps, one at each passage through the region of best cooling, and stays above n_s of the sites "
            "it crosses (c). The table compares ⟨n⟩ after 10 ms averaged over the cloud for the moving atoms and for the "
            "same atoms at rest at their starting positions (b).\n\n"
            "| atoms of the cloud | ⟨n⟩ after 10 ms |\n|---|---|\n| moving | %s |\n| at rest at their starting positions | %s |\n\n"
            "Every orbit that reaches beyond the region of best cooling gains from the "
            "motion (d). The cloud counts the bound atoms whose orbits stay inside the cut. These are all those with an energy below the "
            "radial potential at the cut, and those above it whose angular momentum turns them inside it. The cloud leaves out the bound "
            "atoms whose orbits cross the cut, a fraction %.2f of the bound atoms. It also leaves out the atoms above the depth of the "
            "trap, a fraction %.2f of the thermal distribution at %g µK."
            % (sci(local[0]["n_s"]), best["r_um"], sci(best["n_s"]), edge["r_um"], sci(edge["n_s"]),
               edge["w_slow_per_ms"], local[0]["w_slow_per_ms"], nval(d["n_10ms"]), nval(d["frozen_10ms"]),
               d["left_out"]["beyond"],
               d["left_out"]["unbound"], _radial_temperature(start)))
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
    (check_block, trajectory_block, fano_block), the blocks also hold Table 10.1 (trajectories_summary) and the result alert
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
                                        "description errs on both ⟨n⟩ and the settings that minimize it." % (chapter - 1, chapter))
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
        # a split page: the sections with a figure as two blocks each, Table 10.1 and the result alert, and no numbered sections to refer to
        blocks = dict(parameters=cloud_par_table(chapter), optimum=optimum_table(o, held_names(problem, o), split=True),
                      summary=trajectories_summary(o, qs, prev, chapter, tr["trajectories"]), result=trajectories_result(o, tr, prev, qs, chapter))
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


def trajectories_summary(o, qs, prev, chapter, count=None):
    """Table 10.1 of a split page: <n> after 10 ms at the optimum of the previous chapter (qs, its optimum.json) in its quasi-static description,
    and as trajectories with the radial recoil there (prev, results/previous.json) and at the optimum of the trajectories (o), each mean with
    its standard error; then the settings of the two optima as summary_table gives them"""
    here = prev["with_recoil"]
    rows = summary_table(o, qs, here["n_10ms"], chapter).split("\n")
    assert rows[2].startswith("| ⟨n⟩ after 10 ms, model of chapter") and rows[3].startswith("| ⟨n⟩ after 10 ms, model of chapter")
    rows[2] = "| ⟨n⟩ after 10 ms, quasi-static description of chapter %d | %s | — |" % (chapter - 1, nval(qs["n_10ms"]))
    rows[3] = "| ⟨n⟩ after 10 ms, quantum trajectories | %s | %s |" % (pm(here["n_10ms"], here["sem_10ms"]), pm(o["n_10ms"], o["n_10ms_sem"]))
    # where the search kept the settings of the previous chapter, one column holds them, with the quasi-static value and the count
    cells = [[c.strip() for c in re.split(r"(?<!\\)\|", r)[1:-1]] for r in rows[4:]]
    if count is not None and all(len(c) == 3 and c[1] == c[2] for c in cells):
        rows = ["| | optimum of chapters %d and %d |" % (chapter - 1, chapter), "|---|---|",
                "| ⟨n⟩ after 10 ms, quasi-static description of chapter %d | %s |" % (chapter - 1, nval(qs["n_10ms"])),
                "| ⟨n⟩ after 10 ms, %d quantum trajectories | %s |" % (count, pm(o["n_10ms"], o["n_10ms_sem"]))]
        rows += ["| %s | %s |" % (c[0], c[1]) for c in cells]
    return "\n".join(rows)


def trajectories_result(o, tr, prev, qs, chapter):
    """the key result of chapter 10 in the paragraph below its introduction (form_content with own_result), as result_block gives it, with the standard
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
                       "%s (Table %d.1), and this chapter replaces it."
                       % (prev["trajectories"], pm(here["n_10ms"], here["sem_10ms"]), chapter - 1, nval(qs["n_10ms"]), chapter))
    return text + (" At the optimum of chapter %d a run of %d trajectories gives %s. The quasi-static description of that chapter gives %s "
                   "(Table %d.1), and this chapter replaces it." % (chapter - 1, prev["trajectories"], pm(here["n_10ms"], here["sem_10ms"]),
                                                                  nval(qs["n_10ms"]), chapter))


def cloud_par_table(chapter):
    """the table of the parameters of a chapter of the cloud (chapters 8 to 10) in the words of the split form of the page, which names the
    initial temperatures"""
    from . import parameters
    return (parameters.table(chapter).replace("at the temperatures of the start", "at the initial temperatures")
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
            return ("The search ended at its first iteration, after %d evaluations. Every neighbor of the optimum of chapter %d raises ⟨n⟩ "
                    "after 10 ms. It does so in the difference of the two means and over the trajectories trapped in both runs. The second "
                    "rise is %.1f to %.1f standard errors (Fig. %d.4b). Among these neighbors the trajectories therefore keep the settings "
                    "of chapter %d within the resolution of the search." % (evaluations, chapter - 1, min(z), max(z), chapter, chapter - 1))
        return ("The search ended at its first iteration, after %d evaluations. No neighbor of the optimum of chapter %d lowers ⟨n⟩ after "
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
    # the quasi-static description against the trajectories without the radial recoil, at 1 ms and after 10 ms
    at = lambda q, t: float(np.interp(np.log(t), np.log(np.array(q["times_us"])[np.array(q["times_us"]) > 0]),
                                      np.array(q["n_t"])[np.array(q["times_us"]) > 0]))
    over_1ms = 100 * (at(qs, 1e3) / at(dict(bare, times_us=prev["times_us"]), 1e3) - 1)
    caption = ("*__Fig. %d.%d. The quasi-static description of chapter %d tested.__ (a) ⟨n⟩ against time of %d trajectories of an atom at rest "
               "at the optimum of chapter %d, at r = %.1f µm (solid) and at r = %.1f µm (dash-dotted). The bands are their standard errors. The dotted lines are the "
               "master equation of chapter 8 at the same distances from the axis. (b) ⟨n⟩ of the cloud at the same optimum: the "
               "quasi-static description of that chapter (dashed), and %d trajectories without and with the radial recoil (bands). (c) ⟨n⟩ "
               "after 10 ms of the atoms of each orbit at that optimum against the largest distance of the orbit from the axis. The values "
               "are quasi-static (open circles) or from the trajectories without and with the radial recoil, with their standard errors.*"
               % (chapter, number, chapter - 1, fixed["count"], chapter - 1, a0["r_um"], a1["r_um"], prev["trajectories"]))
    text = ("The trajectories of an atom at rest reproduce the master equation of chapter 8 at its distance from the axis. The table gives "
            "their ⟨n⟩ after 10 ms.\n\n"
            "| atom at rest | ⟨n⟩ after 10 ms from the trajectories | distance from the master equation |\n|---|---|---|\n"
            "| on the axis | %s | %.1f standard errors |\n| at r = %.1f µm | %s | %.1f standard errors |\n\n"
            "Along the whole curve they stay within %.1f standard errors of it (a). At the optimum of chapter %d, the trajectories without the radial "
            "recoil follow the atoms of that chapter with the full state of each atom instead of its ⟨n⟩ alone. They give ⟨n⟩ after 10 ms = "
            "%s for the cloud. The description of that chapter gives %s, %s percent more. After 1 ms %s (b). The difference "
            "lies far above the two percent to which the chapters converge their results, and this chapter keeps the explicit trajectories. "
            "The difference combines the three ways in which they differ from that description, named below. Chapter %d neglects the "
            "radial recoil. Over the trajectories trapped in both runs the recoil changes ⟨n⟩ after 10 ms by %s. It changes the mean over %g "
            "to %g ms by %s (b, c). The differences of the two means over the atoms still trapped in each run are %s and %s."
            % (pm(a0["mean"][k], a0["sem"][k]), z(a0), a1["r_um"], pm(a1["mean"][k], a1["sem"][k]), z(a1),
               max(a0["z_max"], a1["z_max"]), chapter - 1, pm(bare["n_10ms"], bare["sem_10ms"]), nval(qs["n_10ms"]),
               excess_pm(qs["n_10ms"], bare["n_10ms"], bare["sem_10ms"]),
               "it gives %.0f percent %s" % (abs(over_1ms), "more" if over_1ms > 0 else "less") if abs(over_1ms) >= 0.5
               else "the two differ by less than 1 percent", chapter - 1,
               pm(*recoil_contrasts(prev)[2:], True), 1e-3 * full["late_us"][0], 1e-3 * full["late_us"][1],
               pm(*recoil_contrasts(prev, True)[2:], True), means_text(*recoil_contrasts(prev)[:2]),
               means_text(*recoil_contrasts(prev, True)[:2])))
    shared = prev.get("without_recoil_shared_force")
    if shared is not None:                     # the difference split: the quasi-static description, and the force with its losses
        frac = lambda v: sci(v, 1) if v > 0 else "none"
        text += (" In the radial force of chapter %d the populations of each atom's thermal start are held fixed. In this force the orbits "
                 "stay those of that chapter, and the trajectories without the radial recoil give %s. From the description of chapter %d "
                 "to these trajectories ⟨n⟩ after 10 ms changes by %s. From this force to that of each atom's own state it changes by %s. "
                 "These two steps follow one order of the changes. The trajectories also lose atoms that the description of chapter %d "
                 "keeps, and they use another time grid and another interpolation in r. The two steps therefore do not divide the "
                 "difference among single causes. The table gives the fractions of the cloud lost by 10 ms in the three runs without the "
                 "radial recoil.\n\n"
                 "| model | on entering a site that binds fewer levels | on the wall of the core | by a recoil above the bound levels |\n"
                 "|---|---|---|---|\n| trajectories, radial force of each atom's own state | %s | %s | %s |\n"
                 "| trajectories, radial force of chapter %d | %s | %s | %s |\n| quasi-static description of chapter %d | none | none | %s |"
                 % (chapter - 1, pm(shared["n_10ms"], shared["sem_10ms"]), chapter - 1,
                    signed_percent(shared["n_10ms"] / qs["n_10ms"] - 1), signed_percent(bare["n_10ms"] / shared["n_10ms"] - 1), chapter - 1,
                    frac(bare["lost_by_10ms"]["spill"]), frac(bare["lost_by_10ms"]["wall"]), frac(bare["lost_by_10ms"]["recoil"]), chapter - 1,
                    frac(shared["lost_by_10ms"]["spill"]), frac(shared["lost_by_10ms"]["wall"]), frac(shared["lost_by_10ms"]["recoil"]),
                    chapter - 1, frac(qs["lost_10ms"])))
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
               "the cloud (gray) and of the cloud. The cloud is the mean of %d trajectories, with its standard error (band). (b) The "
               "distribution of the number of spontaneous photons that an atom scatters in 10 ms, over the cloud. (c) The mean radial energy "
               "gained since the start by the atoms still trapped, with its standard error (band). The dashed line is the mean sum of the "
               "recoil energies E_R(1 − u²) of the photons they emitted.*" % (chapter, number, len(tr["samples"]), tr["trajectories"]))
    text = ("A single atom does not relax smoothly: each spontaneous photon moves it between the axial levels, and its ⟨n⟩ jumps and relaxes "
            "again in the dark state (a). Most of the time a trajectory is in the axial ground level, and the mean of the cloud comes from "
            "the few atoms that a recent photon has heated. The standard deviation of ⟨n⟩ over the trajectories is therefore several times "
            "its mean. The standard error of the cloud falls only as the inverse square root of their number. An atom scatters %.0f "
            "photons in 10 ms on average, and a fraction %s of the atoms scatters none (b). The mean radial energy of the atoms still "
            "trapped changes by %s in 10 ms (c), %s percent of the radial temperature of %g µK. This energy falls by %.2f µK within the "
            "first 0.1 ms. The fall comes from the work of the axial term of the force on atoms whose start is drawn in the potential V "
            "alone. The atoms that leave at once also lower this mean. The energy rises again after %.1f ms, when the transverse recoil of the photons "
            "outweighs that work. The recoil energies E_R(1 − u²) of their photons sum to %.2f µK on average, and the axial term does %s µK "
            "of work in all ([Appendix B](APPENDIX.md)). After 10 ms %s of the atoms are in the axial ground level. A "
            "fraction %s has been lost. The table divides this fraction among the ways in which the atoms are lost.\n\n"
            "| atoms lost by 10 ms | fraction of the cloud |\n|---|---|\n| on the wall of the core | %s |\n"
            "| by a recoil above the bound levels of its site | %s |\n"
            "| on entering a site that binds fewer levels than the atom occupies | %s |"
            % (tr["photons"], _fraction(h[0]), quantity(gain, gain_sem, "µK"), signed(100 * gain / par.STARTS["default"][0], 1),
               par.STARTS["default"][0], -early, 1e-3 * times[lowest], kicks, signed(work, 2), ground(opt["P0_10ms"]),
               _loss(opt["lost_10ms"]), _loss(lost["wall"]), _loss(lost["recoil"]), _loss(lost["spill"])))
    if split:
        # the time origin of the radial energy and the denominator of the losses, in the words of the split form of the page
        caption = caption.replace("gained since the start by", "gained since the beginning of the cooling by")
        text = text.replace("fraction %s has been lost." % _loss(opt["lost_10ms"]),
                            "fraction %s of the atoms of the cloud has been lost." % _loss(opt["lost_10ms"]))
        short = ("*__Fig. %d.%d. The trajectories at the optimum.__ ⟨n⟩ against time of single trajectories and of the cloud (a), the number of spontaneous photons that an atom "
                 "scatters in 10 ms (b), and the radial energy gained by the atoms still trapped (c). An atom scatters %.0f photons in 10 ms on "
                 "average, and the radial energy of the trapped atoms changes by %s.*"
                 % (chapter, number, tr["photons"], quantity(gain, gain_sem, "µK")))
        return _section("trajectories", "The trajectories at the optimum", image, caption, text, short)
    return "![The trajectories at the optimum](images/%s.png)\n\n%s\n\n%s" % (image, caption, text)


def par_table(chapter, split=False):
    """the table of the parameters of the chapter (core.parameters.table); split words the row of the initial state and temperatures as the
    split form of the page does"""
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
CHAPTER_LIST = "README.md#chapters"    # the list of the chapters in the README of the repository
# the chapters whose text stands in one page per part, in reading order after README.md, which then gives an overview and the list of the
# parts. Each part page holds one part of the chapter whole, under its title as the first heading, with its figures and its references
PART_PAGES = {THEORY: ("two_level_atom.md", "dark_states.md", "motion.md", "cooling_rates.md", "d1_line.md", "magnetic_field.md",
                            "four_paths.md")}


def transitions_block(problem, s, chapter, internal=None, unshifted=False, figure=1, annotations=None):
    """the note under the level scheme of Fig. chapter.figure: the literature values of the two intervals that its visual cuts remove, with
    their uncertainties and their sources. The Rabi frequency and the detuning of every drawn transition stand in the table of the figure
    itself (core.level_scheme.compact_table), and the couplings beyond the drawn range are named in its legend. The other arguments are
    those of the scheme, which the note does not need"""
    from . import constants as k
    return ("The visual cuts of Fig. %d.%d remove the D1 frequency and the ground hyperfine splitting. Their literature values carry "
            "their uncertainties in the last digits.\n\n"
            "| interval | value | measured by |\n|---|---|---|\n"
            "| D1 frequency | %s | Barwood et al. [2] |\n"
            "| D1 wavelength in vacuum | %s | from the frequency |\n"
            "| ground hyperfine splitting | %s | Bize et al. [3] |\n\n"
            "Tables 4 and 5 of Steck [1] give both values from these measurements.\n\n"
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
    """the key result of a chapter, in one plain paragraph below its introduction: <n> after 10 ms at the optimum from the default initial
    temperature and the population of the axial ground level; from chapter 2 on, what the refinement of the chapter does by itself, at the
    settings of the previous optimum, and what re-optimizing the settings then gives. With table, it points to Table N.1, which compares
    the two optima"""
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
    ("initial temperatures and initial states", ("starts_text", "starts", "reach"), ("docs/APPROXIMATIONS.md", "approximations")),
    ("convergence and numerical checks", ("truncation", "routes", "numerics", "fast"), None),
    ("reproduction commands", ("#reproduction",), ("docs/REPRODUCTION.md", "all chapters")),
    ("apparatus parameters", ("parameters",), ("docs/APPARATUS.md", "apparatus")),
)


def _first_sentence(text):
    """the first sentence of a caption, which may hold abbreviations and decimal numbers"""
    m = re.search(r"(?<!\bFig)(?<!\bFigs)(?<!\bEq)(?<!\bEqs)(?<!\bSect)(?<!\be\.g)(?<!\bi\.e)\.(\s+(?=[A-Z(⟨|])|$)", text)
    return text[:m.start() + 1] if m else text


def index_content(root):
    """the generated parts of INDEX.md: every chapter with its pages, the pages that answer common questions, the figures and the tables with
    the first sentence of their captions, and every heading of the chapter pages in alphabetical order"""
    chapters, questions, figures, tables, headings = [], {q: [] for q, _, _ in QUESTIONS}, {}, {}, {}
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
                    headings.setdefault(bare, []).append((number, "%s/%s%s" % (link, p, anchor)))
                    found.setdefault("#" + bare.lower(), (p, anchor))
                m = re.match(r"<!-- begin (\S+) -->", line)
                if m:
                    found.setdefault(m.group(1), (p, anchor))
                c = CAPTION.match(re.sub(r"<!--v:\S+?-->(.*?)<!--/v-->", r"\1", line).strip())      # the values of a caption as text
                if c:
                    target = figures if c.group(1) == "Fig." else tables
                    # the title of a figure, or the first sentence of the caption of a table, its links reduced to their text: their
                    # targets are relative to the page
                    first = c.group(3).split(".__")[0] + "." if ".__" in c.group(3) else _first_sentence(c.group(3).strip("*"))
                    target.setdefault(c.group(2), (re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", first),
                                                   "%s/%s%s" % (link, p, anchor)))
        labels = [details_label(d, p) for p in pages[1:]]          # Appendix and Validation, a details page or a part by its title
        chapters.append("- [%s](%s/README.md)%s" % (_title(os.path.join(d, "README.md")), link, ": " + " · ".join(
            "[%s](%s/%s)" % (_lowered(label), link, p) for label, p in zip(labels, pages[1:])) if labels else ""))
        for q, keys, _ in QUESTIONS:
            hit = next((found[k] for k in keys if k in found), None)
            if hit:
                questions[q].append("[%s](%s/%s%s)" % (number, link, hit[0], hit[1]))
    order = lambda n: tuple(int(x) if x.isdigit() else -1 for x in re.split(r"[.V]", n) if x)       # T, the theory, before 1
    rows = ["| question | chapters |", "|---|---|"]
    for q, _, extra in QUESTIONS:
        cell = " · ".join(questions[q]) + (" · [%s](%s)" % (extra[1], os.path.basename(extra[0])) if extra else "")
        rows.append("| %s | %s |" % (q[:1].upper() + q[1:], cell))
    fig_rows = ["| figure | caption |", "|---|---|"] + ["| [%s](%s) | %s |" % (n, link, s.replace("|", "\\|"))
                                                      for n, (s, link) in sorted(figures.items(), key=lambda kv: (kv[0].startswith("V"),
                                                                                                                   order(kv[0])))]
    tab_rows = ["| table | caption |", "|---|---|"] + ["| [%s](%s) | %s |" % (n, link, s.replace("|", "\\|"))
                                                     for n, (s, link) in sorted(tables.items(), key=lambda kv: (kv[0].startswith("V"),
                                                                                                                 order(kv[0])))]
    entries = ["| heading | chapters |", "|---|---|"] + ["| %s | %s |" % (h.replace("|", "\\|"), " · ".join("[%s](%s)" % (n, link)
                                                                                               for n, link in refs))
                                                   for h, refs in sorted(headings.items(), key=lambda kv: kv[0].lower())]
    return dict(chapters="\n".join(chapters), questions="\n".join(rows), figures="\n".join(fig_rows), tables="\n".join(tab_rows),
                headings="\n".join(entries)), {}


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
            blocks["result"] = result_block(results, previous, chapter, table="summary" in blocks)
        if p == scheme and optimum and hasattr(getattr(problem, "model", None), "coherent"):   # chapter 3 on
            o = O.load(results, "optimum.json")
            blocks["transitions"] = transitions_block(problem, problem.settings(np.array(o["refinement"]["x"])), chapter, o.get("internal_10ms"),
                                                      unshifted=unshifted)
        out[p] = (blocks, values)
    return out
