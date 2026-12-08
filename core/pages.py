"""The generated parts of the chapter pages, so that no table and no quoted number can drift from the results.

A page marks a generated table as

    <!-- begin NAME -->
    ...
    <!-- end NAME -->

and a generated number inside the text as <!--v:NAME-->1.04 × 10⁻⁴<!--/v-->. Both markers are invisible on GitHub. sync() rewrites every
marked part from the given tables and values; check() returns the parts that differ, and every marker that names nothing. The chapter's
plots.py calls sync(), and its checks.py calls check() with the same content.
"""
import os
import re
import numpy as np

SUPERSCRIPT = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")
BLOCK = re.compile(r"(<!-- begin (\S+) -->\n)(.*?)(\n<!-- end \2 -->)", re.S)
VALUE = re.compile(r"(<!--v:(\S+?)-->)(.*?)(<!--/v-->)")


def sci(x, digits=2):
    """x as 1.04 × 10⁻⁴, with the mantissa rounded to the given digits and kept below 10"""
    e = int(np.floor(np.log10(abs(x))))
    if abs(float("%.*f" % (digits, x / 10 ** e))) >= 10:
        e += 1
    return "%.*f × 10%s" % (digits, x / 10 ** e, str(e).translate(SUPERSCRIPT))


def signed(x, digits):
    return ("%+.*f" % (digits, x)).replace("-", "−")


def pm(x, e, sign=False):
    """x with its standard error e at two significant digits, with a common power of ten: (7.62 ± 0.20) × 10⁻², and the sign of x if asked"""
    k = int(np.floor(np.log10(abs(x)))) if x != 0 else int(np.floor(np.log10(e)))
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
    return "%d × 10%s" % (m, str(e).translate(SUPERSCRIPT))


def factor(x):
    """a ratio quoted as a factor: three significant digits between 1 and 2, two otherwise below 100, an integer above"""
    if 1 <= x < 2:
        return "%.2f" % x
    return "%.0f" % x if x >= 99.5 else "%.*f" % (max(0, 1 - int(np.floor(np.log10(abs(x))))), x)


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


def start_row(opt):
    st = opt["start"]
    return "| start: radial and axial temperature, ⟨n⟩ | %g µK, %g µK, %.3f |" % (st["T_radial_uK"], st["T_axial_uK"], st["nbar"])


def optimum_table(opt, held=()):
    """the table of an optimum, the same in every chapter: the start, the settings and the results. The two-photon detuning is that of
    the tones, and, with the D1 manifold, also that between the light-shifted clock states. held names the coordinates that the chapter
    keeps at the values of the previous chapter (PROBLEM.frozen); their settings are marked as held"""
    from . import parameters as par
    s = opt["settings"]
    hold = lambda name: ", held" if name in held else ""
    rows = ["| setting | value |", "|---|---|", start_row(opt),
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
             "| probe ratio r = Ω_p/Ω_c; placement p = (Ω_c² + Ω_p²)/[4ω_z(Δ + ω_z)], 1 on the cooling condition of the three-level atom | %.4f; %.4f |" % (s["ratio"], s["placement"])]
    if "rep1_rabi_MHz" in s:
        rows += ["| F = 1 repumper: detuning from \\|1,+1⟩ → \\|1′,0⟩, Ω/2π, power | %s MHz, %.3f MHz, %.2f nW |"
                 % (signed(s["rep1_MHz"], 2), s["rep1_rabi_MHz"], 1e3 * s["P_rep1_uW"]),
                 "| F = 2 repumper: detuning from \\|2,−1⟩ → \\|1′,0⟩, Ω/2π, power | %s MHz, %.3f MHz, %.2f nW |"
                 % (signed(s["rep2_MHz"], 2), s["rep2_rabi_MHz"], 1e3 * s["P_rep2_uW"])]
    B = s.get("B_G", opt.get("model", {}).get("B_G"))
    if B is not None:                    # a setting from chapter 6 on; zero, or held at the clock field, before
        rows.append("| magnetic field along the fiber axis B | %s |" % ("%s G" % signed(B, 3) if "B_G" in s else
                                                                     "%s G, held at the clock field" % signed(B, 3) if B else "none"))
    if "aom_MHz" in s:
        f_A = s["aom_MHz"]
        rows += ["| acousto-optic modulator, passed twice by the backward beam: shift f_A, drive frequency \\|f_A\\|/2, diffraction order "
                 "| %s MHz, %.1f MHz, %s%s |" % (signed(f_A, 1), abs(f_A) / 2, "−1" if f_A < 0 else "+1", hold("f_A (MHz)")),
                 "| back-reflection R, a setting of at most %g | %.4f%s%s |" % (par.R_MAX, s["R"], ", at this bound"
                                                                               if s["R"] >= par.R_MAX * (1 - 1e-6) else "", hold("log10 R")),
                 "| electro-optic modulator: f_EOM, index β | %.1f MHz, %.4f |" % (s["eom_MHz"], s["beta"]),
                 "| forward power at the atoms | %.3f µW |" % s["P_forward_uW"],
                 "| repumpers: detunings from \\|1,+1⟩ → \\|1′,0⟩ and \\|2,−1⟩ → \\|1′,0⟩ | %s MHz, %s MHz |"
                 % (signed(s["rep1_detuning_MHz"], 1), signed(s["rep2_detuning_MHz"], 1))]
    if "n_10ms_sem" in opt:            # trajectories: the mean of the trajectories at 10 ms with its standard error, and at 20 ms
        rows += ["| ⟨n⟩ after 10 ms | %s |" % pm(opt["n_10ms"], opt["n_10ms_sem"])]
    else:
        rows += ["| ⟨n⟩ after %g ms | %s |" % (1e-3 * opt["times_us"][-1], sci(opt["n_10ms"]))]
    if "P0_10ms" in opt:
        rows.append("| population of the axial ground level after 10 ms | %.4f |" % opt["P0_10ms"])
    if "n_ss" in opt:
        rows += ["| stationary ⟨n⟩ | %s |" % sci(opt["n_ss"])]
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
    rows.append("| probe ratio r | %s |" % col(lambda o: "%.4f" % o["settings"]["ratio"]))
    rows.append("| narrow width γ₊/2π (kHz) | %s |" % col(lambda o: "%.2f" % o["settings"]["narrow_width_kHz"]))
    if "rep1_rabi_MHz" in optima[order[0]]["settings"]:
        rows.append("| F = 1 repumper: detuning, Ω/2π (MHz) | %s |" % col(lambda o: "%s, %.3f" % (signed(o["settings"]["rep1_MHz"], 1),
                                                                                                o["settings"]["rep1_rabi_MHz"])))
        rows.append("| F = 2 repumper: detuning, Ω/2π (MHz) | %s |" % col(lambda o: "%s, %.3f" % (signed(o["settings"]["rep2_MHz"], 1),
                                                                                                o["settings"]["rep2_rabi_MHz"])))
    if "aom_MHz" in optima[order[0]]["settings"]:
        rows.append("| f_A (MHz), R | %s |" % col(lambda o: "%s, %.4f" % (signed(o["settings"]["aom_MHz"], 1), o["settings"]["R"])))
    rows.append("| ⟨n⟩ after 10 ms | %s |" % col(lambda o: sci(o["n_10ms"])))
    rows.append("| stationary ⟨n⟩ | %s |" % col(lambda o: sci(o["n_ss"])))
    rows.append("| fraction lost in 10 ms | %s |" % col(lambda o: sci(o["lost_10ms"], 1) if o["lost_10ms"] > 1e-9 else "< 10⁻⁹"))
    return "\n".join(rows)


def validation_content(opt, v):
    """the tables and numbers of the validation that every chapter shares: the truncation of the axial motion, the numerical routes, and
    the fraction of atoms lost"""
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
        "| start in an equal mixture of \\|g₁⟩ and \\|g₂⟩ instead of \\|g₁⟩ | ⟨n⟩ after 10 ms changes by %s percent |"
        % signed(100 * (v["start"]["n_10ms"] / opt["n_10ms"] - 1), 1),
        "| Krylov space of 36 instead of 24 vectors | relative change %s of ⟨n⟩ after 10 ms |" % sci(rel(v["krylov"]["n_10ms"], opt["n_10ms"]), 1),
        "| stationary state from the Krylov space at N = %d instead of the direct solution at N = 20 | relative change %s |"
        % (kept, sci(rel(v["krylov"]["n_ss"], opt["n_ss"]), 1)),
        "| ⟨n⟩(t) from 0.1 µs to 10 ms against the exact diagonalization of the dense generator, both at N = 16 | largest relative "
        "difference %s |" % sci(max(rel(a, e) for a, e in zip(d["krylov"], d["exact"])), 1),
        "| recomputation of the optimum from the stored settings | agreement within 10⁻⁶ |"])
    n_kept = v["N=%d" % kept]["n_10ms"]
    values = dict(N_kept="%d" % kept, change_below="%.1f" % (100 * rel(v["N=%d" % (kept - 4)]["n_10ms"], n_kept)),
                  change_above="%.1f" % (100 * rel(v["N=%d" % (kept + 4)]["n_10ms"], n_kept)),
                  ss_spread=bound(max(rel(v["N=%d" % N]["n_ss"], v["N=%d" % levels[-1]]["n_ss"]) for N in levels)),
                  lost=sci(opt["lost_10ms"], 1))
    return dict(truncation=truncation, routes=routes), values


def manifold_validation(opt, v):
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
                                                   lost=sci(opt["lost_10ms"], 1), worst="%.1f" % (100 * worst))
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
    values = dict(N_kept="%d" % kept, change_below="%.1f" % (100 * rel(v["N=%d" % (kept - 4)], n_kept)),
                  change_below8="%.1f" % (100 * rel(v["N=%d" % (kept - 8)], n_kept)), lost=sci(opt["lost_10ms"], 1))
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


def sync_all(directory, content):
    """sync every page of a chapter: content maps a page file name to its (blocks, values). The table of the chapters in the README of the
    repository, which collects the optimum of every chapter, is rewritten with it"""
    for name, (blocks, values) in content.items():
        sync(os.path.join(directory, name), blocks, values)
    from . import figures
    root = os.path.dirname(os.path.abspath(directory))
    sync(os.path.join(root, "README.md"), *headline_content(root))
    figures.headline_figure(root)
    figures.tracking_figure(root)
    figures.setup_figure(root)
    figures.concept_figure(root)


def headline_content(root):
    """the table of the README of the repository that follows the optimum through the chapters: for every chapter with an optimum, <n>
    after 10 ms at the optimum of the previous chapter evaluated in its own model, and at its own optimum, with the population of the axial
    ground level and the detuning and probe ratio of the optimum, all for the default start"""
    from . import optimize as O
    rows = ["| chapter | ⟨n⟩ after 10 ms, optimum of the previous chapter | ⟨n⟩ after 10 ms, optimum | P₀ after 10 ms | Δ/2π (MHz) | r |",
            "|---|---|---|---|---|---|"]
    for chapter in sorted(d for d in os.listdir(root) if d[:2].isdigit() and os.path.isdir(os.path.join(root, d))):
        results = os.path.join(root, chapter, "results")
        if not os.path.exists(os.path.join(results, "optimum.json")):
            continue
        o = O.load(results, "optimum.json")
        with open(os.path.join(root, chapter, "README.md"), encoding="utf-8") as f:
            number, title = f.readline().lstrip("# ").strip().split(". ", 1)
        before = sci(np.exp(first_start(o)[1])) if "path" in o["refinement"] else "—"
        n10 = sci(o["n_10ms"])
        if "n_10ms_sem" in o:                             # the trajectories of chapter 10: means with their standard errors
            n10 = pm(o["n_10ms"], o["n_10ms_sem"])
            here = O.load(results, "previous.json")["with_recoil"]
            before = pm(here["n_10ms"], here["sem_10ms"])
        P0 = o["P0_10ms"] if "P0_10ms" in o else o["populations"][-1][0]
        rows.append("| [%s. %s](%s/README.md) | %s | %s | %.4f | %.1f | %.4f |" % (number, title, chapter, before, n10, P0,
                                                                              o["settings"]["Delta_MHz"], o["settings"]["ratio"]))
    blocks = {"headline": "\n".join(rows)}
    from . import figures
    latest = figures.latest_chapter(root, on_axis=True)
    values, blocks["approximations"] = _setup_content(root)
    c = O.load(os.path.join(root, latest, "results"), "optimum.json")
    # the clouds of chapters 8 to 10, each with its own model, beside the atom on the axis: the frozen cloud (chapter 8), with the fraction of its
    # initial distribution beyond the cut, and the cloud with the radial motion (chapter 9), with the fraction of the bound atoms whose
    # orbits cross the cut and that of the thermal distribution above the depth of the trap, which their averages leave out
    for key, folder, beyond in (("c8", "08_cloud", lambda r: dict(beyond=O.load(r, "sites.json")["distributions"]["default"]["beyond"])),
                                ("c9", "09_radial_motion", lambda r: O.load(r, "orbits.json")["starts"]["default"]["left_out"])):
        r = os.path.join(root, folder, "results")
        if os.path.exists(os.path.join(r, "optimum.json")):
            q = O.load(r, "optimum.json")
            values.update({key + "_nstart": "%.2f" % q["nbar_start"], key + "_n10": sci(q["n_10ms"]), key + "_P0": ground(q["P0_10ms"])})
            values.update({key + "_" + k: "%.1f" % (100 * v) for k, v in beyond(r).items()})
    r = os.path.join(root, "10_trajectories", "results")
    if os.path.exists(os.path.join(r, "optimum.json")):
        q = O.load(r, "optimum.json")
        # the atoms still trapped after 10 ms, as a fraction of the thermal distribution: those above the depth of the trap and those on
        # orbits that cross the cut count as lost, with the atoms the trajectories lose
        left = O.load(os.path.join(root, "09_radial_motion", "results"), "orbits.json")["starts"]["default"]["left_out"]
        kept = (1 - left["unbound"]) * (1 - left["beyond"]) * (1 - q["lost_10ms"])
        values.update(c10_n10=pm(q["n_10ms"], q["n_10ms_sem"]), c10_P0=ground(q["P0_10ms"]), c10_survival="%.0f" % (100 * kept),
                      c10_clock="%.0f" % (100 * clock_pair(q)))
        # the quasi-static description of chapter 9 at its optimum, against the trajectories with the radial recoil at the same settings
        full, q9 = O.load(r, "previous.json")["with_recoil"], O.load(os.path.join(root, "09_radial_motion", "results"), "optimum.json")
        excess = 100 * (q9["n_10ms"] / full["n_10ms"] - 1)
        values.update(c10_qs="%s ⟨n⟩ after 10 ms by %.0f percent" % ("overestimates" if excess > 0 else "underestimates", abs(excess)),
                      c10_where="its own optimum" + ("" if any(it["moved"] for it in q["search"]["iterations"]) else ", which is that of chapter 9"))
    values.update(tracking_values(root))
    values.update(concept_chapter=str(int(latest[:2])), concept_nstart="%.2f" % c["nbar_start"], concept_n10=sci(c["n_10ms"], 1),
                  concept_clock="%.0f" % (100 * clock_pair(c)),
                  noise_iso="%.0f" % noise_doubling(O.load(os.path.join(root, latest, "results"), "field.json"), c["n_10ms"]))
    return blocks, values


def clock_pair(opt):
    """the fraction of the atoms still trapped that is in the clock pair after 10 ms, from the internal populations of an optimum"""
    return float(sum(opt["internal_10ms"][0][:2]))


def noise_doubling(field, n0, key="isotropic"):
    """the rms of a quasi-static field noise, isotropic or along the axis (mG), at which <n> after 10 ms at the optimum is twice its value
    without noise, interpolated in log-log between the noise levels of the field study"""
    rows = field["noise"]["optimum"]["averages"]
    s, r = np.array([q["sigma_mG"] for q in rows]), np.array([q[key] for q in rows]) / n0
    assert r[-1] >= 2 > r[0], "the noise levels of the field study do not bracket a doubling"
    return float(np.exp(np.interp(np.log(2), np.log(r), np.log(s))))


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
    values = dict(power="%g" % (1e3 * config.TRAP_POWER_W), aom="%g" % config.CONVEYOR_AOM_MHZ, T_mol="%g" % config.MOLASSES_TEMPERATURE_UK,
                  height="%g" % config.LOADING_HEIGHT_MM, w0="%g" % config.MODE_RADIUS_UM, zR="%.2f" % ld["zR_mm"], w_load="%.0f" % ld["w_um"],
                  compression="%.1f" % ld["compression"], depth_load="%.0f" % ld["depth_uK"], T_ax="%.0f" % ld["T_axial_uK"],
                  T_rad="%.0f" % ld["T_radial_uK"], omega_z="%.1f" % trap.axial_frequency_kHz(), omega_r="%.2f" % wr, eta="%.3f" % eta,
                  nbar_z="%.1f" % lattice_n(par.STARTS["default"][1]), nbar_r="%.0f" % (k.KHZ_PER_UK * par.STARTS["default"][0] / wr))
    last = max([d for d in os.listdir(root) if d[:2].isdigit()                  # the latest chapter with the optimum of every start
                and all(os.path.exists(os.path.join(root, d, "results", O.filename("optimum", st))) for st, _ in starts)])
    lost = {st: O.load(os.path.join(root, last, "results"), O.filename("optimum", st))["lost_10ms"] for st, _ in starts}
    col = lambda f: " | ".join(f(st, T) for st, T in starts)
    lost_text = lambda x: sci(x, 1) if x > 1e-9 else "< 10⁻⁹"
    rows = ["| approximation | where it holds | " + " | ".join("%s, %g/%g µK" % (st, T[0], T[1]) for st, T in starts) + " |",
            "|---|---|---|---|---|",
            "| harmonic axial motion, %d levels below the depth | chapter 1; the %d bound states of the site from chapter 2 | %s |"
            % (trap.bound_levels(), site.bound, col(lambda st, T: "⟨n⟩ = %.3f, in the site %.3f" % (trap.thermal_occupation(T[1]), lattice_n(T[1])))),
            "| Lamb–Dicke expansion, (2η)²(2⟨n⟩ + 1) ≪ 1 | the closed forms of chapter 0; the master equation from chapter 1 does not expand | %s |"
            % col(lambda st, T: "%.2f" % ((2 * eta) ** 2 * (2 * lattice_n(T[1]) + 1))),
            "| only the bound levels: the start restricted to them, an atom recoiled above them lost | every chapter | %s |"
            % col(lambda st, T: "highest bound level populated at %s of the lowest; lost in 10 ms: %s" % (sci(np.exp(-top / (k.KHZ_PER_UK * T[1])), 0),
                                                                                       lost_text(lost[st]))),
            "| atoms on the fiber axis, at the bottom of a site | chapters 1 to 7; distributed from chapter 8 | %s |"
            % col(lambda st, T: "radial rms size %.1f µm" % trap.radial_spread(T[0])),
            "| radial motion not cooled | every chapter; radial cooling with the LP11 and LP21 modes is studied separately | %s |"
            % col(lambda st, T: "about %.0f radial quanta" % (k.KHZ_PER_UK * T[0] / wr))]
    return values, "\n".join(rows) + "\n\n*Table. The approximations of the model and their weight for each start. The losses are those of the optimum of chapter %d.*" % int(last[:2])


def check_all(directory, content):
    return ["%s: %s" % (name, p) for name, (blocks, values) in content.items() for p in check(os.path.join(directory, name), blocks, values)]


def sync(path, blocks, values):
    with open(path, encoding="utf-8") as f:
        text, unknown = render(f.read(), blocks, values)
    if unknown:
        raise KeyError("unknown markers in %s: %s" % (path, ", ".join(unknown)))
    with open(path, "w", encoding="utf-8") as f:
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


def first_start(opt):
    """(coordinates, log <n> after 10 ms) where the first search for an optimum began: for the chapters after chapter 1, the optimum of the
    previous chapter in the coordinates of this one"""
    return opt["refinement"].get("first_start", opt["refinement"]["path"][0])


def _scan(opt, key, value):
    """<n> after 10 ms at the point of a tolerance scan of the optimum whose value is the given one"""
    return next(e["n_10ms"] for e in opt[key] if abs(e["value"] - value) < 1e-6)


def chapter_content(problem, results, previous, chapter):
    """the generated tables and the quoted numbers that every chapter after chapter 1 shares (core.manifold): (README blocks, README values,
    VALIDATION blocks, VALIDATION values). previous is the results folder of the previous chapter"""
    from . import optimize as O, parameters as par
    o, v, prev = O.load(results, "optimum.json"), O.load(results, "validation.json"), O.load(previous, "optimum.json")
    optima = {st: O.load(results, O.filename("optimum", st)) for st in par.STARTS if os.path.exists(os.path.join(results, O.filename("optimum", st)))}
    s = o["settings"]
    readme = dict(
        nstart="%.3f" % o["nbar_start"], n10=sci(o["n_10ms"]), nss=sci(o["n_ss"]), n10_prev=sci(prev["n_10ms"]),
        n10_previous_config=sci(np.exp(first_start(o)[1])), gain=factor(np.exp(first_start(o)[1]) / o["n_10ms"]),
        factor=factor(o["n_10ms"] / prev["n_10ms"]), Delta="%.1f" % s["Delta_MHz"], Delta_prev="%.1f" % prev["settings"]["Delta_MHz"],
        ratio="%.4f" % s["ratio"], ratio_prev="%.4f" % prev["settings"]["ratio"], delta=signed(s["delta_kHz"], 1),
        Omega_c="%.2f" % s["Omega_c_MHz"], width="%.2f" % s["narrow_width_kHz"], P0=ground(o["P0_10ms"]))
    if "delta_eff_kHz" in s:
        readme["delta_eff"] = signed(s["delta_eff_kHz"], 1)
    # the tolerances: <n> after 10 ms at a common change of both powers by 1.6 percent, and its largest rise over the scan of the two-photon
    # detuning, at this optimum and at that of the previous chapter when it has the same scans
    tol = lambda q: 100 * (0.5 * (_scan(q, "scan_power", -1.6) + _scan(q, "scan_power", 1.6)) / q["n_10ms"] - 1)
    readme.update(power_tol="%.1f" % tol(o), delta_flat=up(100 * (max(e["n_10ms"] for e in o["scan_delta"]) / o["n_10ms"] - 1), 0))
    # the limit (Gamma / 4 Delta)^2 of the narrow resonance, and how far the stationary state and <n> after 10 ms lie above it
    floor = (o["Gamma_MHz"] / (4 * s["Delta_MHz"])) ** 2
    readme.update(floor=sci(floor, 1), above_floor=factor(o["n_ss"] / floor), close="%.0f" % (100 * (o["n_10ms"] / o["n_ss"] - 1)))
    if "path" in prev["refinement"]:
        readme["power_tol_prev"] = "%.1f" % tol(prev)
    for st in ("colder", "hotter"):
        if st in optima:
            readme["n10_" + st] = sci(optima[st]["n_10ms"])
            readme["Delta_" + st] = "%.1f" % optima[st]["settings"]["Delta_MHz"]
            readme["ratio_" + st] = "%.4f" % optima[st]["settings"]["ratio"]
            readme["P0_" + st] = "%.4f" % optima[st]["P0_10ms"]
            readme["width_" + st] = "%.2f" % optima[st]["settings"]["narrow_width_kHz"]
    if os.path.exists(os.path.join(results, "transfer.json")):
        transfer = O.load(results, "transfer.json")
        readme.update({"at_default_" + st: sci(transfer[st]) for st in ("colder", "hotter") if st in transfer})
        readme.update({"gain_" + st: factor(transfer[st] / optima[st]["n_10ms"]) for st in ("colder", "hotter") if st in transfer and st in optima})
    from . import spectrum as SP
    blocks = dict(parameters=par_table(chapter), optimum=optimum_table(o, held_names(problem, o)), starts=starts_table(optima),
                  fano=fano_block(SP.of(problem, problem.settings(np.array(o["refinement"]["x"]))), chapter, 5, "fig5_fano",
                                  SP.d1(problem, problem.settings(np.array(o["refinement"]["x"])), block=1)
                                  if len(getattr(problem.model, "coherent", [])) > 1 else None))
    vblocks, vvalues = manifold_validation(o, v)
    vvalues.update(n10=readme["n10"])
    vh = O.load(results, O.filename("validation", "hotter")) if os.path.exists(os.path.join(results, O.filename("validation", "hotter"))) else {}
    if "N=%d" % optima.get("hotter", {}).get("N", 0) in vh:
        N = optima["hotter"]["N"]
        vvalues["change_below_hotter"] = "%.1f" % (100 * abs(vh["N=%d" % (N - 4)] / vh["N=%d" % N] - 1))
    return blocks, readme, vblocks, vvalues


def manifold_content(problem, results, previous, chapter):
    """chapter_content with the tables and numbers of the D1 manifold: the light shifts and rates of every tone on the clock states, the
    population outside the clock pair, and the distance of the incoherent tones from a two-photon resonance"""
    from . import d1, optimize as O
    blocks, readme, vblocks, vvalues = chapter_content(problem, results, previous, chapter)
    o = O.load(results, "optimum.json")
    s = o["settings"]
    sv = problem.settings(np.array(o["refinement"]["x"]))
    tones, probe, control = sv.tones(problem.model)
    rates = d1.clock_rates(problem.model, tones, probe, control)
    shift = {g: {} for g in (d1.G1, d1.G2)}
    for j, g, e, Om, D in problem.model.couplings(tones):
        if g in shift and not (e in problem.model.block["excited"] and ((j == probe and g == d1.G1) or (j == control and g == d1.G2))):
            shift[g][tones[j].name] = shift[g].get(tones[j].name, 0.0) + Om ** 2 * D / (d1.GAMMA ** 2 + 2 * Om ** 2 + 4 * D ** 2)
    rows = ["| tone | light shift of \\\\|1,−1⟩/2π (kHz) | light shift of \\\\|2,+1⟩/2π (kHz) | rate out of \\\\|1,−1⟩ (s⁻¹) | rate out of "
            "\\\\|2,+1⟩ (s⁻¹) |", "|---|---|---|---|---|"]
    rate = lambda g, name: sci(rates[g][name], 1) if rates[g].get(name) else "0"
    for t in tones:
        rows.append("| %s | %s | %s | %s | %s |" % (t.name, signed(shift[d1.G1].get(t.name, 0.0) / d1.TWO_PI * 1e3, 2),
                                                   signed(shift[d1.G2].get(t.name, 0.0) / d1.TWO_PI * 1e3, 2), rate(d1.G1, t.name),
                                                   rate(d1.G2, t.name)))
    inside = o["internal_10ms"][0]
    secular = min(abs(r[-1]) for r in problem.model.raman_detunings(tones, probe, control))
    dominant = max(rates[d1.G1], key=rates[d1.G1].get)
    readme.update(shift_g1=signed(s["shift_g1_kHz"], 1), shift_g2=signed(s["shift_g2_kHz"], 1),
                  rate_g1=sci(sum(rates[d1.G1].values()), 1), dominant=dominant, rate_dominant=sci(rates[d1.G1][dominant], 1),
                  outside=_fraction(max(1 - sum(inside[:2]) - inside[2], 1e-30)), secular="%.0f" % secular)
    # the two most populated ground sublevels outside the clock pair after 10 ms
    pops = sorted(((o["internal_10ms"][b][i], g) for g, b, i in problem.model.layout()), reverse=True)
    ket = lambda g: "|%d,%s⟩" % (g[0], ("%+d" % g[1]).replace("-", "−") if g[1] else "0")
    readme.update(outside_1=ket(pops[0][1]), outside_1_pop=_fraction(pops[0][0]), outside_2=ket(pops[1][1]), outside_2_pop=_fraction(pops[1][0]))
    blocks["processes"] = "\n".join(rows)
    vvalues.update(secular=readme["secular"])
    return blocks, readme, vblocks, vvalues


def _small(x):
    """a positive number below one: three decimals from 0.01, otherwise as 1.2 × 10⁻³, and 0 below 10⁻¹²"""
    return "0" if x < 1e-12 else "%.3f" % x if x >= 0.01 else sci(x, 1)


def fano_block(f, chapter, number, image, second=None):
    """the generated section on the Fano profile (core.spectrum.Fano f) at the optimum: the figure of core.figures.fano_figure, its caption
    and the numbers it shows"""
    m = f.metrics()
    c = f.cancellation()
    _, _, names = f.poles()
    broad = names[:-1]
    several = len(broad) > 1
    caption = ("*Figure %d.%d. The Fano profile of the dark state at the optimum, built from its resonances. The probe, at the offset ν from "
               "its frequency at the optimum, excites the atom through each dressed state with the amplitude A_j(ν) = r_j/(ν − λ_j) (Eq. 2 "
               "of [`core/spectrum.py`](../core/spectrum.py)); the amplitudes add to A(ν), and the excitation rate is S(ν) = −2 Im A(ν). "
               "(a) Modulus of the amplitude of each resonance and of their sum over the whole spectrum, in units of S₀/2, with "
               "S₀ = Ω_p²/Γ the peak rate of the probe transition alone (dotted); the shaded band is the range of (c)–(e). (b) Their phases, "
               "those of the response −A_j, which turn by π across each resonance. (c, d) The same around the carrier and the motional "
               "sidebands, on a modulus scale that shows the cancellation at the carrier. (e) The spectrum S(ν)/S₀ there, on a logarithmic "
               "scale, with its values at the carrier (ν = 0), at the red sideband (ν = +(E₁ − E₀)/ħ, which cools) and at the blue sideband "
               "(ν = −(E₁ − E₀)/ħ, which heats); the arrow marks the full width at half maximum of the narrow peak.%s*"
               % (chapter, number, "" if second is None else " The dash-dotted line is the spectrum of the second Λ system."))
    text = ("The broad resonance%s (mostly %s) %s the probe transition, shifted by the control; the narrow one (mostly %s) is the F = 2 "
            "sublevel of the Λ system, which the control mixes with the excited state. The probe drives all of them from the same state "
            "and back, so their amplitudes add before the rate is taken, as those of two resonances do in a Fano profile (a, b). Below the "
            "narrow resonance its amplitude and that of the broad one%s have nearly opposite phases (d). Where their moduli are equal they "
            "cancel (c): the atom is dark, and the probe does not excite the carrier. Above the narrow resonance its phase has turned by π, "
            "the amplitudes add, and the narrow peak appears. The best cancellation lies at ν/2π = %s kHz, where the moduli are in the "
            "ratio %.3f and the phases %.3f π apart, and 2|A|/S₀ falls to %s.\n\n"
            "The narrow peak lies at ν/2π = %s kHz, %s kHz from the red sideband at %s kHz. It is %.2f S₀ high and γ/2π = %.1f kHz wide "
            "(full width at half maximum), %s Γ, whereas the probe transition alone is S₀ high and Γ wide. The spectrum is %.2f S₀ at "
            "the red sideband, %s S₀ at the blue sideband, a ratio of %.0f, and %s S₀ at the carrier (e)."
            % ("s" if several else "", " and ".join(broad), "are" if several else "is", names[-1], "s" if several else "",
               signed(c["nu_kHz"], 1), c["ratio"], c["phase"], _small(c["depth"]),
               signed(m["peak_kHz"], 1), signed(m["peak_kHz"] - m["sideband_kHz"], 1), signed(m["sideband_kHz"], 1), m["height"],
               m["width_kHz"], _small(m["width_rel"]), m["red"], _small(m["blue"]), m["asymmetry"], _small(m["carrier"])))
    if second is not None:
        m2 = second.metrics()
        names2 = second.poles()[2]
        text += (" The second Λ system, through %s, has its own Fano profile: its narrow peak lies at ν/2π = %s kHz, %s kHz from the "
                 "red sideband, %.2f S₀ high and %.1f kHz wide, with %.2f S₀ at the red sideband and %s S₀ at the blue sideband."
                 % (names2[0], signed(m2["peak_kHz"], 1), signed(m2["peak_kHz"] - m2["sideband_kHz"], 1), m2["height"], m2["width_kHz"],
                    m2["red"], _small(m2["blue"])))
    return "![Fano profile of the dark state at the optimum](images/%s.png)\n\n%s\n\n%s" % (image, caption, text)


def field_block(field, f, clock_field_G, chapter, number, image):
    """the generated section on the magnetic field: the figure of core.figures.field_figure, its caption and the numbers it shows, with the
    width of the narrow resonance from the Fano profile f"""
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
        up, down = change(1, factor), change(-1, factor)
        if up is None and down is None:
            return "stays below %g times its value within ±250 mG" % factor
        return "reaches %g times its value at %s" % (factor, " and ".join(
            ("%+.0f mG" % (s_ * v)).replace("-", "−") for s_, v in ((-1, down), (1, up)) if v is not None))
    transverse = {r["B_t_mG"]: r["n_10ms"] for r in field["transverse"]}
    sigmas = ", ".join("%g" % r["sigma_mG"] for r in field["noise"]["optimum"]["averages"])
    steps = {name: (half, step) for name, half, step in manifold.FIELD_SCANS}
    caption = ("*Figure %d.%d. ⟨n⟩ after 10 ms from the default initial temperature at the settings of the optimum, against the magnetic "
               "field. (a) Along the fiber axis, over ±%g G in steps of %g G (dots), with the scans around the optimum merged; the dotted "
               "line marks the clock field of chapter 5, +%.3f G, where the clock transition is stationary in the field (it is not at the opposite sign), and the star the optimum. (b) Along the axis within ±%g mG of the "
               "optimum, in steps of %g mG. (c) Against a transverse field at the axial field of the optimum; the dotted line is ⟨n⟩ without "
               "it. (d) Averaged over a quasi-static Gaussian field noise, along the axis (filled) or isotropic with the same rms in each "
               "Cartesian component (open), against the rms; the dotted line is ⟨n⟩ without noise.*"
               % (chapter, number, steps["wide"][0], steps["wide"][1], clock_field_G, 1e3 * steps["finest"][0], 1e3 * steps["finest"][1]))
    text = ("Along the axis, the field moves the two-photon resonance of the second Λ system against that of the clock pair by %.2f MHz/G, "
            "while the narrow resonance is γ/2π = %.1f kHz wide, so that the cooling changes on a field scale of about %.0f mG; the scans "
            "around the optimum resolve it in steps of %g mG within ±%g mG and of %g mG within ±%g mG. At the settings of the optimum, "
            "⟨n⟩ after 10 ms lies between %s and %s for 1 G ≤ |B| ≤ %g G, and is largest, %s, at B = %s G (Fig. %d.%da). Around the optimum, B = %s G, it %s, and %s (b). "
            "A transverse field B_t tilts the quantization axis by arctan(B_t/|B|), so that each beam, σ along the fiber, acquires a π "
            "component and a component of the opposite σ along the field, which open transitions out of the dark state; at B_t = 1, 10 "
            "and 50 mG, ⟨n⟩ after 10 ms is %s, %s and %s (c).\n\n"
            "Field noise slower than the 10 ms of cooling is quasi-static for each atom, and the averages of panel (d) treat all noise in "
            "this way. Drifts over seconds to hours, from the temperature and the currents of the laboratory, are of this kind, and a "
            "calibration of the field on the atoms, for instance by maximizing the cooling itself, removes them between runs. Noise at the "
            "line frequency, 50 or 60 Hz, changes the field within one cooling, so that for it the quasi-static average is an "
            "approximation. For scale, an unshielded laboratory typically shows field noise of order 1 to 10 mG at the line frequency, "
            "and a magnetic shield with active stabilization brings it to the order of 0.1 mG or below; the rms values of the averages, "
            "%s mG, span this range. The table gives ⟨n⟩ after 10 ms averaged over the noise, with its ratio to the value at the exact "
            "field%s."
            % (abs(slope), width, abs(width / slope), 1e3 * steps["finest"][1], 1e3 * steps["finest"][0], 1e3 * steps["fine"][1],
               1e3 * steps["fine"][0], sci(min(far)), sci(max(far)), steps["wide"][0], sci(top[1]), signed(top[0], 2), chapter, number, signed(B0, 3),
               within(1.1), within(2), sci(transverse[1.0]), sci(transverse[10.0]), sci(transverse[50.0]), sigmas,
               ", and the same averages at the other optimum of the search, B = %s G" % signed(field["noise"]["other"]["B_G"], 3)
               if "other" in field["noise"] else ""))
    other = "other" in field["noise"]
    lines = ["| rms of the noise (mG) | axial | ratio | isotropic | ratio |" + (" other optimum, axial | other optimum, isotropic |"
                                                                             if other else ""),
             "|" + "---|" * (7 if other else 5)]
    for k, r in enumerate(field["noise"]["optimum"]["averages"]):
        cells = ["%g" % r["sigma_mG"], sci(r["axial"]), "%.2f" % (r["axial"] / n0), sci(r["isotropic"]), "%.2f" % (r["isotropic"] / n0)]
        if other:
            q = field["noise"]["other"]["averages"][k]
            cells += [sci(q["axial"]), sci(q["isotropic"])]
        lines.append("| " + " | ".join(cells) + " |")
    text += "\n\n" + "\n".join(lines)
    return "![Cooling against the magnetic field](images/%s.png)\n\n%s\n\n%s" % (image, caption, text)


def sites_block(sites, opt, chapter, number, image):
    """the generated section on the cloud of chapter 8: the figure of core.figures.sites_figure, its caption and the numbers it shows"""
    rows = sites["sites"]
    n_axis = rows[0]["n_10ms"]
    double = next((q["r_um"] for q in rows if q["n_10ms"] >= 2 * n_axis), None)
    beyond = {start: d["beyond"] for start, d in sites["distributions"].items()}
    caption = ("*Figure %d.%d. (a) ⟨n⟩ after 10 ms from the default initial temperature at the default optimum, for an atom frozen at the "
               "distance r from the axis; the dotted line is the cut of the cloud, where the local depth falls to a tenth of its value on the "
               "axis. (b) The thermal radial distribution of the three initial temperatures, Eq. (1) of [`core/cloud.py`](../core/cloud.py).*"
               % (chapter, number))
    text = ("An atom off the axis sees a shallower site, with a lower axial frequency and a larger Lamb–Dicke parameter, and weaker cooling "
            "beams, while the laser frequencies stay those set on the axis: the narrow resonance moves away from the red sideband. At the "
            "default optimum, ⟨n⟩ after 10 ms is %s on the axis%s, and reaches %s at r = %.1f µm, where the intensity is %.2f of its value on the "
            "axis. The cloud of the default initial temperature has a fraction %.2f of its atoms beyond the cut at %.1f µm (%.2f for the "
            "colder and %.2f for the hotter cloud), which the average leaves out. Averaged over the cloud, ⟨n⟩ after 10 ms is %s, %s times "
            "its value on the axis."
            % (sci(n_axis), "" if double is None else ", doubles at r = %.1f µm" % double, sci(rows[-1]["n_10ms"]), rows[-1]["r_um"],
               rows[-1]["p"], beyond["default"], sites["r_cut_um"], beyond["colder"], beyond["hotter"], sci(opt["n_10ms"]),
               factor(opt["n_10ms"] / n_axis)))
    return "![Cooling across the fiber core](images/%s.png)\n\n%s\n\n%s" % (image, caption, text)


def orbits_block(orbits, opt, chapter, number, image, start="default"):
    """the generated section on the radial motion of chapter 9: the figure of core.figures.orbits_figure, its caption and the numbers it
    shows, at the optimum of the start"""
    d = orbits["starts"][start]
    local = d["local"]
    best = min(local, key=lambda q: q["n_s"])
    e = d["examples"][-1]
    caption = ("*Figure %d.%d. The radial motion at the optimum. (a) The stationary ⟨n⟩ n_s of an atom at rest at the distance r from the "
               "axis, and its ⟨n⟩ after 10 ms from the start, up to the cut of the cloud. (b) ⟨n⟩ of the cloud against time, for the moving "
               "atoms and for the same atoms at rest at their starting positions. (c) ⟨n⟩ of one atom against time on an orbit that reaches "
               "%.1f µm from the axis and passes %.1f µm from it, with n_s of the site where the atom is. (d) ⟨n⟩ after 10 ms of the atoms "
               "of each orbit, moving and at rest at their starting positions, against the largest distance of the orbit from the axis.*"
               % (chapter, number, e["r_max_um"], min(e["r_um"])))
    text = ("At the optimum an atom at rest cools best %.1f µm from the axis, to n_s = %s, against %s on the axis and %s at the cut, %.1f µm "
            "from the axis, where it relaxes at %.2f ms⁻¹ instead of %.1f ms⁻¹ (a). A moving atom passes through these sites in turn: its "
            "⟨n⟩ falls fastest while it crosses the region of best cooling and follows n_s of the site where it is with a delay set by the "
            "cooling rate (c). Averaged over the cloud, ⟨n⟩ after 10 ms is %s for the moving atoms, against %s for the same atoms at rest "
            "at their starting positions (b), and every orbit that reaches beyond the region of best cooling gains from the motion (d). "
            "The cloud counts the bound atoms whose orbits stay inside the cut; it leaves out those whose orbits cross it, a fraction %.2f "
            "of the bound atoms, and the atoms above the depth of the trap, a fraction %.2f of the thermal distribution at %g µK."
            % (best["r_um"], sci(best["n_s"]), sci(local[0]["n_s"]), sci(local[-1]["n_s"]), local[-1]["r_um"], local[-1]["w_slow_per_ms"],
               max(q["w_slow_per_ms"] for q in local), sci(d["n_10ms"]), sci(d["frozen_10ms"]), d["left_out"]["beyond"],
               d["left_out"]["unbound"], _radial_temperature(start)))
    return "![The radial motion at the optimum](images/%s.png)\n\n%s\n\n%s" % (image, caption, text)


def _radial_temperature(start):
    from . import parameters as par
    return par.STARTS[start][0]


def trajectories_content(problem, results, previous, chapter):
    """the generated tables and numbers of chapter 10 (core.trajectories): (README blocks, README values, VALIDATION blocks, VALIDATION
    values). previous is the results folder of chapter 9"""
    from . import constants as C, optimize as O, orbits as OB, parameters as par, spectrum as SP, trajectories as TR
    o, tr, prev = O.load(results, "optimum.json"), O.load(results, "trajectories.json"), O.load(results, "previous.json")
    fixed, v, qs = O.load(results, "fixed.json"), O.load(results, "validation.json"), O.load(previous, "optimum.json")
    qs_orbits = O.load(previous, "orbits.json")["starts"]["default"]["orbits"]
    s, sq = o["settings"], qs["settings"]
    bare, full = prev["without_recoil"], prev["with_recoil"]
    its = o["search"]["iterations"]
    moved = sum(it["moved"] for it in its)
    last = its[-1]
    resolution = 100 * SIGNIFICANCE_OF(o) * float(np.median([p["difference_sem"] for p in last["points"]])) / last["n_10ms"]
    k10 = TR.at_10ms(np.array(tr["times_us"]))
    lost = o["lost_by_10ms"]
    mp = O.load(results, "map.json")
    ratios = np.array([p["n_10ms"] / p["n_10ms_qs"] for p in mp["points"] if np.isfinite(p["n_10ms_qs"])])
    center = [p["n_10ms"] / p["n_10ms_qs"] for p in mp["points"]
              if np.isclose(p["Delta_MHz"], s["Delta_MHz"]) and np.isclose(p["ratio"], s["ratio"])]
    readme = dict(
        n10=pm(o["n_10ms"], o["n_10ms_sem"]), count="%d" % tr["trajectories"], nstart="%.3f" % o["nbar_start"],
        n10_qs=sci(qs["n_10ms"]), n10_without=pm(bare["n_10ms"], bare["sem_10ms"]), n10_with=pm(full["n_10ms"], full["sem_10ms"]),
        qs_excess="%.0f" % (100 * (qs["n_10ms"] / full["n_10ms"] - 1)), recoil=pm(prev["recoil_difference"], prev["recoil_difference_sem"], True),
        recoil_late=pm(prev["recoil_difference_late"], prev["recoil_difference_late_sem"], True),
        previous_count="%d" % prev["trajectories"], search_count="%d" % TR.SEARCH_COUNT, iterations="%d" % len(its), moves="%d" % moved,
        evaluations="%d" % o["refinement"]["evaluations"], resolution="%.0f" % resolution, significance="%g" % TR.SIGNIFICANCE,
        Delta="%.1f" % s["Delta_MHz"], Delta_prev="%.1f" % sq["Delta_MHz"], ratio="%.4f" % s["ratio"], ratio_prev="%.4f" % sq["ratio"],
        delta_eff=signed(s["delta_eff_kHz"], 1), delta_eff_prev=signed(sq["delta_eff_kHz"], 1), B=signed(s["B_G"], 3),
        B_prev=signed(sq["B_G"], 3), photons="%.0f" % tr["photons"],
        heating=quantity(tr["radial_gain_uK"][k10], tr["radial_gain_sem_uK"][k10], "µK"), T_radial="%g" % par.STARTS["default"][0],
        P0=ground(o["P0_10ms"]), lost=_fraction(o["lost_10ms"]), lost_wall=_fraction(lost["wall"]), lost_spill=_fraction(lost["spill"]),
        lost_recoil=_fraction(lost["recoil"]), n20=pm(o["n_20ms"], o["sem_20ms"]), n_late=pm(o["n_late"], o["sem_late"]),
        late_change=pm(100 * o["late_minus_10ms"] / o["n_10ms"], 100 * o["late_minus_10ms_sem"] / o["n_10ms"], True),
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
    readme["recoil_z"] = "%.1f" % abs(prev["recoil_difference"] / prev["recoil_difference_sem"])
    # the lowest point of the map, for the trajectories and for the quasi-static description
    lowest = {key: min((p for p in mp["points"] if np.isfinite(p[key])), key=lambda p: p[key]) for key in ("n_10ms", "n_10ms_qs")}
    here = lambda p: bool(np.isclose(p["Delta_MHz"], s["Delta_MHz"]) and np.isclose(p["ratio"], s["ratio"]))
    where = lambda p: "Δ/2π = %.1f MHz and r = %.4f" % (p["Delta_MHz"], p["ratio"])
    readme["map_lowest"] = (", where both are lowest" if here(lowest["n_10ms"]) and here(lowest["n_10ms_qs"]) else
                            "; the trajectories are lowest at %s, the quasi-static description at %s"
                            % (where(lowest["n_10ms"]), where(lowest["n_10ms_qs"])))
    if moved:
        readme["discussion_optimum"] = ("The search moves the optimum away from that of chapter %d (Sect. %d.4), so that the quasi-static "
                                        "description misjudges both ⟨n⟩ and the settings that minimize it." % (chapter - 1, chapter))
    else:
        higher = all(p["difference"] > 0 for p in last["points"])
        readme["discussion_optimum"] = (
            "The quasi-static description misjudges ⟨n⟩, which the trajectories put at %s to %s times its value over the map, but, within "
            "the resolution of the search, not the settings that minimize it: %s, and the trajectories of the map are lowest %s (Sect. %d.4)."
            % (readme["map_low"], readme["map_high"],
               "every neighbor of the optimum of chapter %d in the search raises ⟨n⟩ after 10 ms" % (chapter - 1) if higher else
               "no neighbor of the optimum of chapter %d lowers ⟨n⟩ after 10 ms by more than the resolution of the search, %s percent"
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
    blocks = dict(parameters=par_table(chapter), optimum=optimum_table(o, held_names(problem, o)),
                  check=check_block(fixed, prev, qs, qs_orbits, chapter, 2, "fig2_check"),
                  trajectories=trajectory_block(tr, o, chapter, 6, "fig6_trajectories"),
                  fano=fano_block(SP.of(problem, problem.settings(np.array(o["refinement"]["x"]))), chapter, 5, "fig5_fano",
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
    rows = ["| change | ⟨n⟩ after 10 ms | difference from the reference | in standard errors |", "|---|---|---|---|",
            "| none, the reference | %s | | |" % pm(v["reference"]["n_10ms"], v["reference"]["sem"])]
    worst = 0.0
    for key, what, _ in TR.VALIDATION:
        q = v[key]
        z = abs(q["difference"]) / q["difference_sem"]
        worst = max(worst, z)
        rows.append("| %s | %s | %s | %.1f |" % (what, pm(q["n_10ms"], q["sem"]), pm(q["difference"], q["difference_sem"], True), z))
    vblocks["numerics"] = "\n".join(rows)
    sems = [100 * v[key]["difference_sem"] / v["reference"]["n_10ms"] for key, _, _ in TR.VALIDATION]
    bal, bal_sem = tr["balance_10ms_uK"], tr["balance_10ms_sem_uK"]
    vvalues = dict(count="%d" % fixed["count"], validation_count="%d" % v["trajectories"], worst="%.1f" % worst,
                   balance=quantity(bal, bal_sem, "µK"), balance_z="%.1f" % (abs(bal) / bal_sem),
                   recoil_sum="%.2f" % tr["recoil_sum_uK"][k10], trajectories="%d" % tr["trajectories"], step=readme["step"],
                   spacing=readme["spacing"], move="%.2f" % (np.sqrt(C.KB * par.STARTS["default"][0] * 1e-6 / C.MASS) * TR.STEP_US),
                   significance="%g" % TR.SIGNIFICANCE, sem_low="%.1f" % min(sems), sem_high="%.1f" % max(sems),
                   reference=pm(v["reference"]["n_10ms"], v["reference"]["sem"]), n10=readme["n10"],
                   z_max="%.1f" % max(a["z_max"] for a in fixed["atoms"]))
    return blocks, readme, vblocks, vvalues


def search_outcome(o, start, chapter):
    """the sentence that reports the path of the search of the trajectories: where it ended, and how far each coordinate moved from the
    settings start of the previous optimum"""
    its = o["search"]["iterations"]
    moved = sum(it["moved"] for it in its)
    evaluations = o["refinement"]["evaluations"]
    if not moved:
        z = [p["difference"] / p["difference_sem"] for p in its[-1]["points"]]
        if min(z) > 0:
            return ("The search ended at its first iteration, after %d evaluations: every neighbor of the optimum of chapter %d raises ⟨n⟩ "
                    "after 10 ms, by %.1f to %.1f standard errors of the difference, and that optimum is the optimum of this chapter "
                    "(Fig. %d.4b)." % (evaluations, chapter - 1, min(z), max(z), chapter))
        return ("The search ended at its first iteration, after %d evaluations: no neighbor of the optimum of chapter %d lowers ⟨n⟩ after "
                "10 ms by more than the resolution, and that optimum is the optimum of this chapter (Fig. %d.4b)."
                % (evaluations, chapter - 1, chapter))
    names = {0: ("Δ/2π", "%.1f", " MHz"), 1: ("r", "%.4f", ""), 2: ("ε/2π", "%+.1f", " kHz"), 3: ("δ_eff/2π", "%+.1f", " kHz"),
             6: ("B", "%+.3f", " G")}
    x0, x = start, o["settings"]
    keys = {0: "Delta_MHz", 1: "ratio", 2: "epsilon_kHz", 3: "delta_eff_kHz", 6: "B_G"}
    changes = ["%s from %s to %s%s" % (n, (f % x0[keys[i]]).replace("-", "−"), (f % x[keys[i]]).replace("-", "−"), unit)
               for i, (n, f, unit) in names.items() if not np.isclose(o["x0"][i], o["refinement"]["x"][i])]
    changes[0] = changes[0].replace(" from ", " moves from ", 1)
    times = {1: "once", 2: "twice"}.get(moved, "%d times" % moved)
    return ("The search moved %s in %d iterations, %d evaluations in all, away from the optimum of chapter %d: %s (Fig. %d.4b)."
            % (times, len(its), evaluations, chapter - 1, ", ".join(changes[:-1]) + (" and " if len(changes) > 1 else "") + changes[-1],
               chapter))


def SIGNIFICANCE_OF(o):
    """the significance of the search of an optimum of the trajectories"""
    return o["model"]["trajectories"]["significance"]


def check_block(fixed, prev, qs, qs_orbits, chapter, number, image):
    """the generated section on the tests of the quasi-static description of chapter 9: the figure of core.figures.quasistatic_figure, its
    caption and the numbers it shows"""
    from . import trajectories as TR
    bare, full = prev["without_recoil"], prev["with_recoil"]
    a0, a1 = fixed["atoms"]
    k = TR.at_10ms(np.array(fixed["times_us"]))
    z = lambda a: abs(a["mean"][k] - a["master"][k]) / a["sem"][k]
    # the quasi-static description against the trajectories without the radial recoil, at 1 ms and after 10 ms
    at = lambda q, t: float(np.interp(np.log(t), np.log(np.array(q["times_us"])[np.array(q["times_us"]) > 0]),
                                      np.array(q["n_t"])[np.array(q["times_us"]) > 0]))
    over_1ms = 100 * (at(qs, 1e3) / at(dict(bare, times_us=prev["times_us"]), 1e3) - 1)
    caption = ("*Figure %d.%d. The quasi-static description of chapter %d tested. (a) ⟨n⟩ against time of %d trajectories of an atom at rest "
               "at r = %.1f µm (solid) and at r = %.1f µm (dash-dotted), with their standard errors (bands), and the master equation of chapter 8 "
               "at the same distances from the axis (dotted). (b) ⟨n⟩ of the cloud at the optimum of chapter %d: the quasi-static description of "
               "that chapter (dashed), and %d trajectories without and with the radial recoil (bands). (c) ⟨n⟩ after 10 ms of the atoms of each "
               "orbit at that optimum, against the largest distance of the orbit from the axis: quasi-static (open circles), and the "
               "trajectories without and with the radial recoil, with their standard errors.*"
               % (chapter, number, chapter - 1, fixed["count"], a0["r_um"], a1["r_um"], chapter - 1, prev["trajectories"]))
    text = ("The trajectories of an atom at rest reproduce the master equation of chapter 8 at its distance from the axis: after 10 ms they give "
            "%s on the axis and %s at r = %.1f µm, %.1f and %.1f standard errors from the master equation, and along the whole curve they "
            "stay within %.1f standard errors of it (a). At the optimum of chapter %d, the trajectories without the radial recoil follow the "
            "atoms of that chapter with the full state of each atom instead of its ⟨n⟩ alone. They give ⟨n⟩ after 10 ms = %s for the cloud, "
            "where the quasi-static description gives %s, %.0f percent more, while after 1 ms it gives %.0f percent %s (b). The quasi-static "
            "description therefore overestimates ⟨n⟩ by far more than the two percent to which the chapters converge their results, and "
            "this chapter keeps the explicit trajectories. The radial recoil, which chapter %d neglects, changes ⟨n⟩ after 10 ms by %s, and "
            "its mean over %g to %g ms by %s (b, c)."
            % (pm(a0["mean"][k], a0["sem"][k]), pm(a1["mean"][k], a1["sem"][k]), a1["r_um"], z(a0), z(a1),
               max(a0["z_max"], a1["z_max"]), chapter - 1, pm(bare["n_10ms"], bare["sem_10ms"]), sci(qs["n_10ms"]),
               100 * (qs["n_10ms"] / bare["n_10ms"] - 1), abs(over_1ms), "more" if over_1ms > 0 else "less", chapter - 1,
               pm(prev["recoil_difference"], prev["recoil_difference_sem"], True), 1e-3 * full["late_us"][0], 1e-3 * full["late_us"][1],
               pm(prev["recoil_difference_late"], prev["recoil_difference_late_sem"], True)))
    return "![The quasi-static description tested](images/%s.png)\n\n%s\n\n%s" % (image, caption, text)


def trajectory_block(tr, opt, chapter, number, image):
    """the generated section on the trajectories at the optimum: the figure of core.figures.trajectories_figure, its caption and its numbers"""
    from . import parameters as par, trajectories as TR
    h = np.array(tr["photon_histogram"])
    k = TR.at_10ms(np.array(tr["times_us"]))
    gain, gain_sem, kicks = tr["radial_gain_uK"][k], tr["radial_gain_sem_uK"][k], tr["recoil_sum_uK"][k]
    lost = opt["lost_by_10ms"]
    caption = ("*Figure %d.%d. The trajectories at the optimum. (a) ⟨n⟩ against time of %d single trajectories of the most populated atom of "
               "the cloud (gray), and of the cloud, the mean of %d trajectories with its standard error (band). (b) The distribution of the "
               "number of spontaneous photons that an atom scatters in 10 ms, over the cloud. (c) The mean radial energy gained since the start "
               "by the atoms still trapped, with its standard error (band), and the mean sum of the recoil energies E_R(1 − u²) of the "
               "photons they emitted (dashed).*" % (chapter, number, len(tr["samples"]), tr["trajectories"]))
    text = ("A single atom does not relax smoothly: each spontaneous photon moves it between the axial levels, and its ⟨n⟩ jumps and relaxes "
            "again in the dark state (a). Most of the time a trajectory is in the axial ground level, and the mean of the cloud comes from "
            "the few atoms that a recent photon has heated; the standard deviation of ⟨n⟩ over the trajectories is therefore several times "
            "its mean, and the standard error of the cloud falls only as the inverse square root of their number. An atom scatters %.0f "
            "photons in 10 ms on average, and a fraction %s of the atoms scatters none (b). The transverse recoil of the photons raises the "
            "mean radial energy of the atoms still trapped by %s in 10 ms (c), %.1f percent of the radial temperature of %g µK, so that "
            "the radial heating is slow during the cooling; the recoil energies E_R(1 − u²) of their photons sum to %.2f µK on average. "
            "After 10 ms %s of the atoms are in the axial ground level, and a "
            "fraction %s has been lost: %s on the wall of the core, %s by a recoil above the bound levels of its site, and %s on entering a "
            "site that binds fewer levels than the atom occupies."
            % (tr["photons"], _fraction(h[0]), quantity(gain, gain_sem, "µK"), 100 * gain / par.STARTS["default"][0], par.STARTS["default"][0],
               kicks, ground(opt["P0_10ms"]),
               _fraction(opt["lost_10ms"]), _fraction(lost["wall"]), _fraction(lost["recoil"]), _fraction(lost["spill"])))
    return "![The trajectories at the optimum](images/%s.png)\n\n%s\n\n%s" % (image, caption, text)


def par_table(chapter):
    from . import parameters
    return parameters.table(chapter)
