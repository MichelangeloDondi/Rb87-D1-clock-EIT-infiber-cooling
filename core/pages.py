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
    """a population: two decimals above 0.01, and in scientific notation below"""
    return "%.2f" % x if x >= 0.01 else sci(x, 1)


def up(x, decimals=1):
    """x rounded up to the given decimals, for a bound stated on a page, as in: within 2.1 percent"""
    return "%.*f" % (decimals, np.ceil(x * 10 ** decimals - 1e-9) / 10 ** decimals)


def start_row(opt):
    st = opt["start"]
    return "| start: radial and axial temperature, ⟨n⟩ | %g µK, %g µK, %.3f |" % (st["T_radial_uK"], st["T_axial_uK"], st["nbar"])


def optimum_table(opt):
    """the table of an optimum, the same in every chapter: the start, the settings and the results. The two-photon detuning is that of
    the tones, and, with the D1 manifold, also that between the light-shifted clock states"""
    s = opt["settings"]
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
             "| probe ratio r = Ω_p/Ω_c, placement p | %.4f, %.4f |" % (s["ratio"], s["placement"])]
    if "rep1_rabi_MHz" in s:
        rows += ["| F = 1 repumper: detuning from \\|1,+1⟩ → \\|1′,0⟩, Ω/2π, power | %s MHz, %.3f MHz, %.2f nW |"
                 % (signed(s["rep1_MHz"], 2), s["rep1_rabi_MHz"], 1e3 * s["P_rep1_uW"]),
                 "| F = 2 repumper: detuning from \\|2,−1⟩ → \\|1′,0⟩, Ω/2π, power | %s MHz, %.3f MHz, %.2f nW |"
                 % (signed(s["rep2_MHz"], 2), s["rep2_rabi_MHz"], 1e3 * s["P_rep2_uW"])]
    if "aom_MHz" in s:
        rows += ["| acousto-optic shift f_A, back-reflection R | %s MHz, %.4f |" % (signed(s["aom_MHz"], 1), s["R"]),
                 "| electro-optic modulator: f_EOM, index β | %.1f MHz, %.4f |" % (s["eom_MHz"], s["beta"]),
                 "| forward power at the atoms | %.3f µW |" % s["P_forward_uW"],
                 "| repumpers: detunings from \\|1,+1⟩ → \\|1′,0⟩ and \\|2,−1⟩ → \\|1′,0⟩ | %s MHz, %s MHz |"
                 % (signed(s["rep1_detuning_MHz"], 1), signed(s["rep2_detuning_MHz"], 1))]
    rows += ["| ⟨n⟩ after %g ms | %s |" % (1e-3 * opt["times_us"][-1], sci(opt["n_10ms"]))]
    if "P0_10ms" in opt:
        rows.append("| population of the axial ground level after %g ms | %.4f |" % (1e-3 * opt["times_us"][-1], opt["P0_10ms"]))
    rows += ["| stationary ⟨n⟩ | %s |" % sci(opt["n_ss"])]
    return "\n".join(rows)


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
    routes"""
    rel = lambda a, b: abs(a / b - 1)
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
    figures.setup_figure(root)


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
        P0 = o["P0_10ms"] if "P0_10ms" in o else o["populations"][-1][0]
        rows.append("| [%s. %s](%s/README.md) | %s | %s | %.4f | %.1f | %.4f |" % (number, title, chapter, before, sci(o["n_10ms"]), P0,
                                                                              o["settings"]["Delta_MHz"], o["settings"]["ratio"]))
    blocks = {"headline": "\n".join(rows)}
    values, blocks["approximations"] = _setup_content(root)
    return blocks, values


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
    last = max([d for d in os.listdir(root) if d[:2].isdigit() and os.path.exists(os.path.join(root, d, "results", "optimum.json"))])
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
        Omega_c="%.2f" % s["Omega_c_MHz"], width="%.2f" % s["narrow_width_kHz"], P0="%.4f" % o["P0_10ms"])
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
    blocks = dict(parameters=par_table(chapter), optimum=optimum_table(o), starts=starts_table(optima))
    vblocks, vvalues = manifold_validation(o, v)
    vvalues.update(n10=readme["n10"])
    if os.path.exists(os.path.join(results, O.filename("validation", "hotter"))):
        vh, N = O.load(results, O.filename("validation", "hotter")), optima["hotter"]["N"]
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
    from . import structure
    others = [g for g in structure.STATES if g not in problem.model.block["ground"]]      # the order of the blocks of core.d1.Model.build
    pops = sorted(((o["internal_10ms"][1 + i][0], g) for i, g in enumerate(others)), reverse=True)
    ket = lambda g: "|%d,%s⟩" % (g[0], ("%+d" % g[1]).replace("-", "−") if g[1] else "0")
    readme.update(outside_1=ket(pops[0][1]), outside_1_pop=_fraction(pops[0][0]), outside_2=ket(pops[1][1]), outside_2_pop=_fraction(pops[1][0]))
    blocks["processes"] = "\n".join(rows)
    vvalues.update(secular=readme["secular"])
    return blocks, readme, vblocks, vvalues


def par_table(chapter):
    from . import parameters
    return parameters.table(chapter)
