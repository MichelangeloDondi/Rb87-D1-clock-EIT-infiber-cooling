"""The checks that every chapter runs on its results, pages and figures (core.optimize and core.manifold write the results, core.figures the
figures, and core.pages the generated parts of the pages). The checks.py of chapter 1 calls standard(), those of the chapters on the D1
manifold call manifold(), and that of the theory calls pages_and_figures(); each adds its own checks. The checks of the optimum and of
the validation run for every start of core.parameters.STARTS whose results exist."""
import os
import numpy as np
from . import optimize, figures, pages, parameters as par
from .checks import report

rel = lambda a, b: abs(a / b - 1)


def pages_and_figures(directory, content):
    """the checks of every chapter on its pages and figures: content maps each page to its generated (blocks, values), as for
    core.pages.sync_all"""
    problems = pages.check_all(directory, content)
    report("the generated tables and numbers of the pages are those of the results", not problems, "; ".join(problems))
    problems = figures.check_manifest(os.path.join(directory, "images"))
    report("every figure was drawn from the current results", not problems, "; ".join(problems))


def starts(results):
    """the starts whose optimum exists, the default first"""
    return [s for s in par.STARTS if os.path.exists(os.path.join(results, optimize.filename("optimum", s)))]


def _after(v, N):
    """<n> after 10 ms at N axial levels from a validation file of either pipeline"""
    e = v["N=%d" % N]
    return e["n_10ms"] if isinstance(e, dict) else e


def _optimum(o, v, label, cloud=False):
    """the checks of an optimum and of its truncation that hold for every model. For a cloud (core.cloud), whose outer sites are shallow,
    the atoms recoiled above the few bound levels of those sites are a physical loss, and removing levels from every site raises that loss.
    It does not test the convergence of a basis, which keeps every bound level of every site"""
    for key, what in (("scan_power", "the common power"), ("scan_delta", "the two-photon detuning")):
        vals = [q["n_10ms"] for q in o[key]]
        i = int(np.argmin(vals))
        # the compass search moves along its coordinates, and a scan that combines them may find a slightly lower point off the center;
        # the optimum must lie within half a percent of the lowest point of the scan
        report("%s: the optimum lies within 0.5 percent of the minimum of the scan in %s" % (label, what), min(vals) >= 0.995 * o["n_10ms"],
               "minimum at index %d of %d, %.2f percent below the optimum" % (i, len(vals), 100 * (1 - min(vals) / o["n_10ms"])))
    # a recoil above the bound levels removes the atom from the site; <n> is that of the atoms still trapped, and the pages report the loss
    limit_lost = 0.05 if cloud else 1e-3
    report("%s: the fraction of atoms lost in 10 ms is below %g" % (label, limit_lost), o["lost_10ms"] < limit_lost, "%.1e" % o["lost_10ms"])
    report("%s: <n>(t) ends at the value after 10 ms, within the tolerance of the curve" % label, rel(o["n_t"][-1], o["n_10ms"]) < 1e-4)
    if "populations" in o:                             # the populations after 10 ms describe the same atoms as <n> after 10 ms
        P = np.array(o["populations"][-1])
        report("%s: the axial populations after 10 ms sum to one and give <n> after 10 ms" % label,
               abs(P.sum() - 1) < 1e-6 and rel(float(P @ np.arange(len(P))), o["n_10ms"]) < 1e-3,
               "sum %.6f, <n> %.5e against %.5e" % (P.sum(), P @ np.arange(len(P)), o["n_10ms"]))
    report("%s: after 10 ms <n> is not below its stationary value" % label, o["n_10ms"] >= 0.999 * o["n_ss"],
           "%.4e against %.4e" % (o["n_10ms"], o["n_ss"]))
    N = o["N"]
    pairs = [(a, b) for a, b in ((N - 4, N), (N, N + 4)) if "N=%d" % a in v and "N=%d" % b in v]
    # from the hotter start the thermal tail reaches the top of the site, whose levels the harmonic model does not describe (chapter 2) and
    # whose highest bound levels tunnel to the neighboring sites: there the check bounds that dependence, and the pages state it
    hotter = o["start"]["name"] == "hotter"
    limit = (0.15 if o.get("model", {}).get("motion", "harmonic") == "harmonic" else 0.05) if hotter else 0.02
    for a, b in [] if cloud else pairs:
        report("%s: <n> after 10 ms, %d against %d axial levels within %g percent" % (label, a, b, 100 * limit),
               rel(_after(v, a), _after(v, b)) < limit, "%.4e against %.4e" % (_after(v, a), _after(v, b)))


def fano(f):
    """the checks of the Fano profile at the optimum (core.spectrum): its dressed-state contributions add up to the spectrum, and its narrow
    peak lies on the red sideband within its width"""
    nu = np.linspace(-3.0, 3.0, 61) * f.sideband
    S = f.spectrum(nu)
    report("the dressed-state contributions add up to the excitation spectrum", np.max(np.abs(f.contributions(nu).sum(0) - S)) < 1e-9 * S.max())
    nu0, w, _ = f.narrow()
    report("the narrow dressed state lies on the red sideband within its width", abs(nu0 - f.sideband) < w,
           "offset %.2f kHz, width %.2f kHz" % ((nu0 - f.sideband) / (2e-3 * np.pi), w / (2e-3 * np.pi)))


def field(directory):
    """chapters 6 and 7 (core.manifold.run_field): the scan through the field of the default optimum reproduces <n> after 10 ms there, every
    node of the noise averages lies inside the model, and no noise average falls below <n> at the exact field"""
    results = os.path.join(directory, "results")
    if not os.path.exists(os.path.join(results, "field.json")):
        report("the field study exists", False, "results/field.json is missing")
        return
    fd, o = optimize.load(results, "field.json"), optimize.load(results, "optimum.json")
    at = min(fd["finest"], key=lambda r: abs(r["B_G"] - fd["B_opt_G"]))
    report("the field scan reproduces <n> after 10 ms at the optimum", abs(at["n_10ms"] / o["n_10ms"] - 1) < 1e-6,
           "%.6e against %.6e" % (at["n_10ms"], o["n_10ms"]))
    rows = [r for d in fd["noise"].values() for r in d["averages"]]
    report("every node of the noise averages lies inside the model", all(r["nan_nodes"] == 0 for r in rows))
    lowest = min(min(r["axial"], r["isotropic"]) for r in fd["noise"]["optimum"]["averages"])
    report("no noise average falls below <n> at the exact field", lowest >= (1 - 1e-6) * o["n_10ms"], "%.4e" % lowest)


def standard(directory, model, content):
    """chapter 1: content maps each page of the chapter to its generated (blocks, values), as for core.pages.sync_all"""
    results = os.path.join(directory, "results")
    m = optimize.load(results, "map.json")
    report("the map is complete", len(m["points"]) == len(m["detunings"]) * len(m["ratios"]), "%d points" % len(m["points"]))
    for start in starts(results):
        label = "start %s" % start
        mp = optimize.load(results, optimize.filename("map", start))["points"]
        o = optimize.load(results, optimize.filename("optimum", start))
        v = optimize.load(results, optimize.filename("validation", start))
        report("%s: after 10 ms <n> is never below its stationary value on the map" % label,
               all(p["n_10ms"] >= 0.999 * p["n_ss"] for p in mp), "smallest ratio %.4f" % min(p["n_10ms"] / p["n_ss"] for p in mp))
        # far from the optimum the best placement may reach the edge of the searched interval, and the value there is an upper bound; the
        # search for the optimum begins from the best map point, so that only the points near it must be exact
        near = [p for p in mp if p["n_10ms"] < 10 * min(q["n_10ms"] for q in mp)]
        edge = [p for p in mp if abs(p["x_10ms"]) >= 0.99 * optimize.PLACEMENT_BOUND]
        report("%s: the best placement lies inside the searched interval at every map point within a factor 10 of the best" % label,
               all(abs(p["x_10ms"]) < 0.99 * optimize.PLACEMENT_BOUND for p in near),
               "%d of %d points at the edge, the closest to the best at %.0f times its <n>" % (
                   len(edge), len(mp), min([p["n_10ms"] for p in edge] or [np.inf]) / min(q["n_10ms"] for q in mp)))
        report("%s: the refinement at delta = 0 is not worse than the best map point" % label,
               o["delta_zero"]["n_10ms"] <= min(p["n_10ms"] for p in mp) * 1.0001)
        report("%s: the refinement converged, with delta free and at delta = 0" % label,
               o["refinement"]["converged"] and o["delta_zero"]["refinement"]["converged"],
               "%d and %d evaluations" % (o["refinement"]["evaluations"], o["delta_zero"]["refinement"]["evaluations"]))
        report("%s: a free two-photon detuning does not raise <n> after 10 ms" % label, o["n_10ms"] <= o["delta_zero"]["n_10ms"] * 1.0001)
        s = o["settings"]
        report("%s: the narrow resonance lies on the red sideband of the carrier within its width, delta_+ - delta = omega_z" % label,
               abs(s["narrow_shift_kHz"] - s["delta_kHz"] - o["omega_z_kHz"]) < s["narrow_width_kHz"],
               "offset %.2f kHz, width %.2f kHz" % (s["narrow_shift_kHz"] - s["delta_kHz"] - o["omega_z_kHz"], s["narrow_width_kHz"]))
        report("%s: the optimum lies inside the map" % label,
               m["detunings"][0] < s["Delta_MHz"] < m["detunings"][-1] and m["ratios"][0] < s["ratio"] < m["ratios"][-1])
        _optimum(o, v, label)
        report("%s: stationary <n>, 20 against 41 axial levels within 0.1 percent" % label, rel(v["N=20"]["n_ss"], v["N=41"]["n_ss"]) < 1e-3)
        report("%s: emission pattern, 8 against 16 nodes within 0.1 percent" % label, rel(v["nodes"]["n_10ms"], o["n_10ms"]) < 1e-3)
        report("%s: Krylov dimension 24 against 36, and the stationary state direct against Krylov" % label,
               rel(v["krylov"]["n_10ms"], o["n_10ms"]) < 1e-4 and rel(v["krylov"]["n_ss"], o["n_ss"]) < 1e-4)
        d = v["dense"]["n_10ms"]
        report("%s: <n>(t) against exact diagonalization at 16 axial levels, 0.1 us to 10 ms" % label,
               max(rel(a, e) for a, e in zip(d["krylov"], d["exact"])) < 1e-3)
    pages_and_figures(directory, content)
    o = optimize.load(results, "optimum.json")
    st = optimize.settings_of(o["refinement"])
    from . import spectrum
    fano(spectrum.threelevel(st, model.motion))
    n10, nss = model.after(st)[0], model.stationary(st)[0]
    report("the optimum recomputes to the stored values", rel(n10, o["n_10ms"]) < 1e-6 and rel(nss, o["n_ss"]) < 1e-6,
           "%.6e and %.6e against %.6e and %.6e" % (n10, nss, o["n_10ms"], o["n_ss"]))


def manifold(directory, problem, content):
    """the chapters on the D1 manifold (core.manifold): content maps each page of the chapter to its generated (blocks, values)"""
    from . import manifold as MF
    results = os.path.join(directory, "results")
    moving = getattr(problem, "quasistatic", False)      # the moving cloud of chapter 9 (core.orbits)
    cloud = moving or getattr(problem, "cloud", None) is not None
    m = optimize.load(results, "map.json")
    finite = sum(bool(np.isfinite(p["n_10ms"]) and np.isfinite(p["n_ss"])) for p in m["points"])
    report("the map is complete", len(m["points"]) == len(m["detunings"]) * len(m["ratios"]) == finite,
           "%d points, %d of them with both values" % (len(m["points"]), finite))
    if not cloud:          # for a cloud <n> after 10 ms counts the atoms still trapped, the stationary value all of them
        report("after 10 ms <n> is never below its stationary value on the map", all(p["n_10ms"] >= 0.999 * p["n_ss"] for p in m["points"]))
    for start in starts(results):
        label = "start %s" % start
        o = optimize.load(results, optimize.filename("optimum", start))
        v = optimize.load(results, optimize.filename("validation", start))
        report("%s: the pattern search converged" % label, o["refinement"]["converged"],
               "%d evaluations in %d iterations" % (o["refinement"]["evaluations"], o["refinement"]["iterations"]))
        x = np.array(o["refinement"]["x"])
        inside = (x > np.array(problem.lower) + 1e-9) & (x < np.array(problem.upper) - 1e-9)
        report("%s: the optimum lies inside the bounds of the search, or on a bound the chapter names" % label,
               all(inside[i] or i in getattr(problem, "bounded", ()) for i in range(len(x))),
               "coordinates %s" % np.round(x, 4).tolist())
        _optimum(o, v, label, cloud=cloud)
        if moving:
            from . import orbits
            for key, what, _, tol in orbits.VALIDATION:
                worst = max(rel(v[key]["n_10ms"], o["n_10ms"]), rel(v[key]["n_ss"], o["n_ss"]))
                report("%s: %s, <n> after 10 ms and stationary within %g percent" % (label, what, 100 * tol), worst < tol, "%.1e" % worst)
            report("%s: the local relaxation curves, each span against %d fewer Krylov vectors, within %g of the populations"
                   % (label, orbits.LB.KRYLOV_CHECK, orbits.CURVE_TOL), v["krylov_curves"] <= orbits.CURVE_TOL, "%.1e" % v["krylov_curves"])
            report("%s: the fraction lost after 10 ms lies in [0, 1)" % label, 0.0 <= o["lost_10ms"] < 1.0, "%.3e" % o["lost_10ms"])
            continue
        report("%s: emission pattern, 8 against 16 nodes within 0.1 percent" % label, rel(v["nodes"], _after(v, o["N"])) < 1e-3,
               "%.1e" % rel(v["nodes"], _after(v, o["N"])))
        report("%s: Krylov dimension 24 against 36 within 1e-4" % label, rel(v["krylov"], _after(v, o["N"])) < 1e-4)
        report("%s: stationary <n>, 20 against 29 axial levels within 0.5 percent" % label, rel(v["stationary N=29"], o["n_ss"]) < 5e-3,
               "%.1e" % rel(v["stationary N=29"], o["n_ss"]))
    o = optimize.load(results, "optimum.json")
    if os.path.exists(os.path.join(results, "previous.json")):
        q = optimize.load(results, "previous.json")
        first = pages.first_start(o)
        if "x0" in o and not np.allclose(q["x"], first[0]):
            # a search begun at a stored start x0 (run.py refine), not at the optimum of the previous chapter: the curve of that optimum
            # is checked for its end, and the search for its start
            report("the curve at the optimum of the previous chapter ends at its value after 10 ms, and the search began at the stored "
                   "start x0, not at that optimum", np.allclose(o["x0"], first[0]) and rel(q["n_t"][-1], q["n_10ms"]) < 1e-4,
                   "%.4e and %.4e; the search from x0 at %.4e" % (q["n_10ms"], q["n_t"][-1], np.exp(first[1])))
        else:
            report("the curve at the optimum of the previous chapter starts where the search began and ends at its value after 10 ms",
                   # 1e-3 on the first value: a search resumed with a later version of the code keeps the value of its first point as first
                   # computed, while previous.json evaluates that point with the present code; with the previous laboratory tones held
                   # (core.manifold.run_previous) the first point of the search is the coordinates, not those tones, and is not compared
                   np.allclose(q["x"], first[0]) and ("held_tones" in q or rel(q["n_10ms"], np.exp(first[1])) < 1e-3) and
                   rel(q["n_t"][-1], q["n_10ms"]) < 1e-4,
                   "%.4e, %.4e and %.4e" % (np.exp(first[1]), q["n_10ms"], q["n_t"][-1]))
    if os.path.exists(os.path.join(results, "populations.json")):
        populations(optimize.load(results, "populations.json"), o, cloud)
    pages_and_figures(directory, content)
    from . import spectrum
    f = spectrum.of(problem, problem.settings(np.array(o["refinement"]["x"])))
    if not cloud:
        fano(f)
    else:                  # the optimum of a cloud places the narrow resonance of the atom on the axis for the whole cloud, not for it alone
        m = f.metrics()
        report("on the axis the red sideband is excited more than the blue one, so that the atom on the axis is cooled", m["asymmetry"] > 1,
               "ratio %.1f" % m["asymmetry"])
    n10 = MF.after(problem, problem.settings(np.array(o["refinement"]["x"])))[0]
    # the searches of chapters 6 to 9 took a light shift between the two ground levels that is 0.15 kHz smaller than that of core.ground_shift, which moves <n> by less than 0.1 percent
    report("the optimum recomputes to the stored value within 0.2 percent", rel(n10, o["n_10ms"]) < 2e-3, "%.6e against %.6e" % (n10, o["n_10ms"]))


def populations(q, o, cloud):
    """the populations of the ground sublevels against time (core.manifold.run_populations) at the stored default optimum o: the same
    settings, <n> after 10 ms and the stationary <n> of the optimum, and populations that sum to the atoms still trapped. For an atom on the
    axis the populations at the last time equal the stationary ones, so that the curve reaches the stationary state. A cloud weights its
    curve by the atoms still trapped and its stationary state by the initial atoms (core.manifold.stationary), and is not compared there"""
    from . import manifold as MF
    grid = MF.population_times(q["times_us"][-1])
    first, last, step = MF.POPULATION_RING_US
    report("the populations are sampled %d times per decade, uniformly in log t from 0.1 us, and every %g us from %g to %g us, where they "
           "oscillate while the dark state forms, so that the curves have no kinks of sampling" % (MF.POPULATION_PER_DECADE, step, first, last),
           len(grid) == len(q["times_us"]) and np.allclose(q["times_us"], grid, rtol=1e-12), "%d times" % len(q["times_us"]))
    i10 = int(np.argmin(np.abs(np.array(q["times_us"]) - 1e4)))
    report("the populations against time belong to the optimum: its settings, <n> after 10 ms and stationary within 1e-4",
           np.allclose(q["x"], o["refinement"]["x"]) and rel(q["n_t"][i10], o["n_10ms"]) < 1e-4 and rel(q["n_ss"], o["n_ss"]) < 1e-4,
           "%.6e against %.6e, %.6e against %.6e" % (q["n_t"][i10], o["n_10ms"], q["n_ss"], o["n_ss"]))
    total = np.sum(q["ground_t"], axis=1)
    report("the ground populations sum to at most the atoms still trapped, and to at least 0.99 of them",
           bool(np.all(total <= 1 + 1e-9) and np.all(total >= 0.99)), "from %.4f to %.4f" % (total.min(), total.max()))
    if not cloud:
        f = 1e3 * MF.ring_frequency(q["times_us"], q["ground_t"])
        report("while the dark state forms the populations oscillate at the trap frequency within 10 percent, where the cooling condition "
               "places the narrow dressed state (Sect. T.11)", abs(f / o["omega_z_kHz"] - 1) < 0.1, "%.0f kHz against %.0f kHz" % (f, o["omega_z_kHz"]))
        gap = float(np.max(np.abs(np.array(q["ground_t"][-1]) - np.array(q["ground_ss"]))))
        report("the populations at %.0f ms equal the stationary ones within 1e-4" % (1e-3 * q["times_us"][-1]), gap < 1e-4, "%.1e" % gap)


def refinement(directory, content):
    """the chapters of Part IV, each a refinement of the model of chapter 10 tested against chapter 10's optimum, the optimum of one tone in
    moving atoms, in paired trajectories: the pages and figures are those of the results. The checks specific to the refinement are those
    of the chapter's checks.py; content maps each page to its generated (blocks, values)"""
    pages_and_figures(directory, content)


def trajectories(directory, problem, content):
    """chapter 10 (core.trajectories): the atoms at rest reproduce the master equation, the search for the optimum converged inside its
    bounds, the numerical parameters leave <n> after 10 ms within SIGNIFICANCE standard errors, a second run reproduces <n> after 10 ms of the
    optimum, the map is complete, and the pages and figures are those of the results; content maps each page to its generated (blocks,
    values)"""
    from . import trajectories as TR
    results = os.path.join(directory, "results")
    fixed = optimize.load(results, "fixed.json")
    t = np.array(fixed["times_us"])
    for a in fixed["atoms"]:
        label = "atom at rest at r = %.1f um" % a["r_um"]
        for time in (100.0, 1e3, 1e4):
            k = int(np.argmin(np.abs(t - time)))
            report("%s: the trajectories reproduce the master equation at %g ms within three standard errors" % (label, 1e-3 * time),
                   abs(a["mean"][k] - a["master"][k]) < 3 * a["sem"][k], "%.4e +- %.1e against %.4e" % (a["mean"][k], a["sem"][k], a["master"][k]))
        report("%s: along the whole curve the trajectories stay within four standard errors of the master equation" % label, a["z_max"] < 4,
               "largest deviation %.1f standard errors, at %.3g ms" % (a["z_max"], 1e-3 * a["z_max_us"]))
        lost, master = 1 - a["kept"][-1], 1 - a["master_kept"][-1]
        # with no trajectory lost, the binomial standard error vanishes: one lost trajectory more is then the resolution
        report("%s: the fraction lost in 10 ms agrees with the master equation within three standard errors" % label,
               abs(lost - master) < 3 * max(a["kept_sem"][-1], 1.0 / fixed["count"]), "%.2e against %.2e" % (lost, master))
    o = optimize.load(results, "optimum.json")
    report("the search for the optimum converged", o["refinement"]["converged"],
           "%d evaluations in %d iterations" % (o["refinement"]["evaluations"], o["refinement"]["iterations"]))
    x = np.array(o["refinement"]["x"])
    inside = (x > np.array(problem.lower) + 1e-9) & (x < np.array(problem.upper) - 1e-9)
    report("the optimum lies inside the bounds of the search, or on a bound the chapter names",
           all(inside[i] or i in getattr(problem, "bounded", ()) for i in range(len(x))), "coordinates %s" % np.round(x, 4).tolist())
    last = o["search"]["iterations"][-1]
    report("no neighbor of the last center of the search lowers <n> after 10 ms by more than %g standard errors" % TR.SIGNIFICANCE,
           all(p["difference"] >= -TR.SIGNIFICANCE * p["difference_sem"] for p in last["points"]),
           "smallest %.1f standard errors" % min(p["difference"] / p["difference_sem"] for p in last["points"]))
    report("the fraction of atoms lost in 10 ms is below 0.05", o["lost_10ms"] < 0.05, "%.1e" % o["lost_10ms"])
    report("the losses by cause add up to the atoms lost in 10 ms", abs(sum(o["lost_by_10ms"].values()) - o["lost_10ms"]) < 1e-9,
           "%.3e against %.3e" % (sum(o["lost_by_10ms"].values()), o["lost_10ms"]))
    tr = optimize.load(results, "trajectories.json")
    k = TR.at_10ms(np.array(tr["times_us"]))
    bal, sem = tr["balance_10ms_uK"], tr["balance_10ms_sem_uK"]
    report("over every trajectory, each up to its loss, the radial energy gained in 10 ms less the recoil energies of its photons and the "
           "work of the axial term of the force is zero within three standard errors", abs(bal) < 3 * sem, "%+.3f +- %.3f uK, against a recoil sum of %.3f uK" % (bal, sem,
                                                                                                                     tr["recoil_sum_uK"][k]))
    v = optimize.load(results, optimize.filename("validation", "default"))
    for key, what, _ in TR.VALIDATION:
        q = v[key]
        report("%s: <n> after 10 ms stays within %g standard errors of the paired difference" % (what, TR.SIGNIFICANCE),
               abs(q["difference"]) < TR.SIGNIFICANCE * q["difference_sem"], "%+.2e +- %.1e, %.1f percent of <n>" % (
                   q["difference"], q["difference_sem"], 100 * q["difference_sem"] / v["reference"]["n_10ms"]))
    ref = v["reference"]
    report("the reference of the validation, an independent run with other random numbers, agrees with <n> after 10 ms of the optimum "
           "within three standard errors",
           abs(ref["n_10ms"] - o["n_10ms"]) < 3 * np.hypot(ref["sem"], o["n_10ms_sem"]),
           "%.4e +- %.1e against %.4e +- %.1e" % (ref["n_10ms"], ref["sem"], o["n_10ms"], o["n_10ms_sem"]))
    m = optimize.load(results, "map.json")
    report("the map is complete", len(m["points"]) == len(m["detunings"]) * len(m["ratios"]) and all(np.isfinite(p["n_10ms"]) for p in m["points"]),
           "%d points" % len(m["points"]))
    report("the map carries the quasi-static description of chapter 9 at every point", all(np.isfinite(p["n_10ms_qs"]) for p in m["points"]),
           "%d of %d points, %s" % (sum(np.isfinite(p["n_10ms_qs"]) for p in m["points"]), len(m["points"]), m["quasi_static"]))
    if m["quasi_static"] == "the map of chapter 9":
        q9 = optimize.load(os.path.join(os.path.dirname(directory), "09_radial_motion", "results"), "map.json")["points"]
        pairs = list(zip(m["points"], q9)) if len(q9) == len(m["points"]) else []
        report("the quasi-static column of the map is the stored map of chapter 9, point by point",
               bool(pairs) and all(np.isclose(p["Delta_MHz"], q["Delta_MHz"]) and np.isclose(p["ratio"], q["ratio"]) and p["n_10ms_qs"] == q["n_10ms"]
                                   for p, q in pairs),
               "largest difference %.1e of the value of chapter 9" % max((abs(p["n_10ms_qs"] / q["n_10ms"] - 1) for p, q in pairs), default=np.inf))
    prev = optimize.load(results, "previous.json")
    previous = optimize.load(os.path.join(os.path.dirname(directory), "09_radial_motion", "results"), "optimum.json")
    report("the cloud at the optimum of the previous chapter uses its settings", np.allclose(prev["x"], previous["refinement"]["x"]))
    for key, what in (("without_recoil", "without"), ("with_recoil", "with")):
        q = prev[key]
        excess = previous["n_10ms"] - q["n_10ms"]
        report("the description of the previous chapter gives <n> after 10 ms above that of the trajectories %s the radial recoil by more "
               "than two percent and three standard errors, as the pages state" % what,
               excess > max(0.02 * q["n_10ms"], 3 * q["sem_10ms"]),
               "%.1f percent, %.1f standard errors" % (100 * excess / q["n_10ms"], excess / q["sem_10ms"]))
    pages_and_figures(directory, content)
    from . import spectrum
    f = spectrum.of(problem, problem.settings(x))
    report("on the axis the red sideband is excited more than the blue one, so that the atom on the axis is cooled",
           f.metrics()["asymmetry"] > 1, "ratio %.1f" % f.metrics()["asymmetry"])
