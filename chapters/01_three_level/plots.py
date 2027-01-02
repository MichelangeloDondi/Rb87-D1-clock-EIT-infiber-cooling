"""The figures of chapter 1 and the generated parts of its pages, all from the files in results/ that run.py writes:

    python plots.py

The level scheme, the map and the optimum figure are those of core/figures.py, and the benchmark figure is specific to this chapter. The
content is written topic by topic, each part as the page details/X.md of its topic (PAGES), and core.pages.fold places every part in
README.md, as one of its sections with its figures and text, and the appendix and the validation beside it. core.pages.form_content adds the
navigation, the result and the contents of each page. The chapter has no previous chapter, and its results come from core.optimize, not
core.manifold, so that it composes the blocks of core.pages.chapter_content itself. The tables and the numbers quoted on the pages are
rewritten by core/pages.py from page_content(), which checks.py compares with the pages.

Where a figure shows the content of a table better, the figure takes its place (FIGURES): the seventh figure shows the optimum against the
initial temperature, and the four figures of the validation the closed forms against the master equation at a reduced Lamb-Dicke
parameter, the slowest relaxation rate against the number of axial levels, the convergence in the axial levels and the independent
numerical routes. The tables that stay hold numbers that no figure gives: the optimum, its settings and the parameters.
"""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads, so that a redraw is byte-identical
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import numpy as np
from matplotlib.lines import Line2D

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, HERE)
import config                                                                                    # noqa: E402
from core import style, figures, pages, parameters, published, threelevel as T, optimize, trap, dressed, constants, spectrum  # noqa: E402
from core import level_scheme as LS                                # noqa: E402
from run import MODEL, RESULTS                                                         # noqa: E402

CHAPTER = 1
IMAGES = os.path.join(HERE, "images")
# what Fig. 1.1 marks as added to the closed forms of the theory (core.level_scheme, rule 21): the axial motion of the atom, whose levels n
# each clock state now carries
ANNOTATIONS = (LS.Annotation("axial motion", sublevels=(("ground", 1, (-1,)), ("ground", 2, (1,)))),)
CLAUSES = ["the axial levels n of each clock state"]
ME, CF, RR = style.COLOR["master equation"], style.COLOR["closed form"], style.COLOR["reduced recoil"]
# the generated blocks of each page; every page also quotes the values it marks (core.pages.restrict)
PAGES = {"README.md": ("fano", "starts"), "details/MODEL.md": ("parameters",), "details/BENCHMARK.md": (),
         "details/OPTIMUM.md": ("optimum", "starts_text"), "details/FANO.md": ("fano_text",)}
# the figures that take the place of tables (core.figures and core.pages): their numbers and image names
FIGURES = dict(starts=(7, "fig7_starts"), benchmark=(1, "figV1_benchmark"), slowest=(2, "figV2_slowest"), truncation=(3, "figV3_truncation"),
               routes=(4, "figV4_routes"))
ROUTES = (("nodes", "n_10ms", "emission pattern: 16 in place of 8 nodes, ⟨n⟩ after 10 ms"),
          ("nodes", "n_ss", "emission pattern: 16 in place of 8 nodes, stationary ⟨n⟩"),
          ("krylov", "n_10ms", "Krylov space: 36 in place of 24 vectors"),
          ("krylov", "n_ss", "stationary state: Krylov space at N = %d, not direct at N = %d" % (T.N_BOUND, T.N_STATIONARY)),
          ("dense", "n_10ms", "⟨n⟩(t) against the dense generator at N = 16"))


def optima_and_validations():
    """the optimum and the validation of every initial temperature, by its name"""
    return ({st: optimize.load(RESULTS, optimize.filename("optimum", st)) for st in parameters.STARTS},
            {st: optimize.load(RESULTS, optimize.filename("validation", st)) for st in parameters.STARTS})


def routes(optima, validations):
    """the independent numerical routes at the optimum of each initial temperature, as rows (text, {start: relative change}) of
    core.figures.changes_figure: the emission pattern on 16 in place of 8 nodes, for <n> after 10 ms and stationary; a Krylov space of 36
    in place of 24 vectors; the stationary state from the Krylov space at the N of the optimum in place of the direct solution at N = 20; and
    the largest relative difference of <n>(t) from 0.1 us to 10 ms against the exact diagonalization of the dense generator, both at N = 16"""
    rows = []
    for key, q, text in ROUTES:
        change = {}
        for st, v in validations.items():
            if key == "dense":
                d = v[key][q]
                change[st] = max(abs(a / e - 1) for a, e in zip(d["krylov"], d["exact"]))
            else:
                change[st] = abs(v[key][q] / optima[st][q] - 1)
        rows.append((text, change))
    return rows


def source(name):
    return os.path.join(RESULTS, name)


def _scan_value(o, key, value):
    return next(q["n_10ms"] for q in o[key] if abs(q["value"] - value) < 1e-6)


def published_figure(q):
    """the independent master equation over the published value for a simulation and a measurement of EIT cooling (results/published.json)"""
    m, ion, C = q["morigi"], q["calcium"], published.CALCIUM
    span = lambda rows, key, value: (rows[0][key] / value, rows[1][key] / value, "range")
    figures.agreement_figure([("ground level, simulation [1]", (m["P0"] / 0.99, None), None), ("⟨n⟩, simulation [1]", (m["n_ss"] / m["n_rate"], None), None), ("cooling time, ion at 1.62 MHz", span(ion["y"], "time_s", C["y"][2]), None),
                              ("⟨n⟩, ion at 1.62 MHz", span(ion["y"], "n_ss", C["y"][3]), None), ("⟨n⟩, ion at 3.32 MHz", span(ion["z"], "n_ss", C["z"][3]), None)], IMAGES, [source("published.json")], "figV5_published",
                             xlabel="calculated over published value", log=True, xlim=(0.015, 3.0), ticks=(0.03, 0.1, 0.3, 1), line=1.0)


def weak_beam_figure(q):
    """<n> of the ion against the power of its weak beam: with sigma- light in the strong beam, with a heating by the trap, with the sigma- part of the weak beam and in pure light, beside the measured value (results/published.json)"""
    w, ion, C = q["weak_beam"], q["calcium"], published.CALCIUM
    fig, axs = style.figure("two", 6.4, ncols=2, sharey=True)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.17, top=0.80, wspace=0.06)
    x = 0.01 * np.array(w["powers"])
    for ax, mode, letter in zip(axs, "yz", "ab"):
        r, n = w["modes"][mode], C[mode][3]
        heated = np.array(r["pure"]) + (n - ion[mode][0]["n_ss"]) / np.array(w["powers"])          # the cooling rate goes with the power of the weak beam
        ax.axhspan(0.97 * n, 1.03 * n, color=style.LIGHT, lw=0, zorder=0)
        ax.plot(x, r["strong"], color=style.OKABE_ITO["vermilion"], marker="o", ms=4, lw=style.DATA_PT, label="σ⁻ light in the strong beam")
        ax.plot(x, heated, color=style.OKABE_ITO["bluish_green"], marker="^", ms=4, lw=style.DATA_PT, ls=style.DASHED, label="heating by the trap")
        ax.plot(x, r["plane"], color=style.OKABE_ITO["blue"], marker="s", ms=4, lw=style.DATA_PT, label="σ⁻ part of the weak beam")
        ax.plot(x, r["pure"], color=style.INK, marker="D", ms=3.4, lw=style.DATA_PT, ls=style.DOTTED, label="pure light")
        ax.text(0.0205, 1.07 * n, "measured", ha="right", va="bottom", fontsize=style.TEXT_MIN_PT)
        ax.set(xscale="log", yscale="log", xlim=(0.0047, 0.0213), ylim=(0.003, 0.7), xlabel="power of the weak beam over that of the strong one")
        ax.set_xticks([0.005, 0.01, 0.02], ["0.005", "0.01", "0.02"])
        ax.xaxis.set_minor_formatter(style.plt.NullFormatter())
        ax.set_title("mode at %.2f MHz" % (1e-6 * C[mode][0]), fontsize=style.LABEL_PT, pad=4)
        style.panel(ax, letter, x=0.0, y=1.02)
    axs[0].set_ylabel("stationary ⟨n⟩")
    axs[0].set_yticks([0.005, 0.01, 0.02, 0.05, 0.1, 0.2, 0.5], ["0.005", "0.01", "0.02", "0.05", "0.1", "0.2", "0.5"])
    axs[0].yaxis.set_minor_formatter(style.plt.NullFormatter())
    fig.legend(*axs[0].get_legend_handles_labels(), loc="upper center", ncol=4, frameon=False, fontsize=style.TEXT_MIN_PT, columnspacing=1.6)
    figures.save(fig, IMAGES, "figV6_ion", [source("published.json")])


def published_values(q, o):
    """the values of the section on the independent program and the two published results (results/published.json)"""
    m, ion, C = q["morigi"], q["calcium"], published.CALCIUM
    span = lambda rows, key, scale, digits: "%.*f to %.*f" % (digits, scale * rows[0][key], digits, scale * rows[1][key])
    return dict(independent=pages.bound(abs(q["chapter1"]["n_ss"] / o["n_ss"] - 1)), impurity="%.0f" % (ion["y"][1]["n_ss"] / ion["y"][0]["n_ss"]), morigi_ground="%.1f" % (100 * m["P0"]), morigi_n="%.4f" % m["n_ss"],
                morigi_rate="%.4f" % m["n_rate"], ion_time="%.0f" % (1e6 * C["y"][2]), ion_times=span(ion["y"], "time_s", 1e6, 0), ion_n="%.2f" % C["y"][3], ion_ns=span(ion["y"], "n_ss", 1.0, 3), ion_n_z="%.2f" % C["z"][3],
                ion_ns_z=span(ion["z"], "n_ss", 1.0, 3), **weak_beam_values(q))


def weak_beam_values(q):
    """the two explanations of the measured <n> of the ion that its dependence on the power of the weak beam excludes: the heating by the trap that gives the measured <n>, and sigma- light in the strong beam"""
    w, ion, C = q["weak_beam"], q["calcium"], published.CALCIUM
    two = lambda x: "%.0f" % float("%.1e" % x) if x >= 10 else "%.2g" % x
    return dict(ion_heating=two((C["y"][3] - ion["y"][0]["n_ss"]) / ion["y"][0]["time_s"]), ion_minus=two(100 * w["strong_minus"]), ion_strong_y="%.2f" % w["modes"]["y"]["strong"][w["powers"].index(1.0)], ion_strong_z="%.2f" % w["modes"]["z"]["strong"][w["powers"].index(1.0)],
                ion_strong_high="%.2f" % w["modes"]["y"]["strong"][0], ion_strong_low="%.2f" % w["modes"]["y"]["strong"][-1], ion_plane_low="%.3f" % w["modes"]["y"]["plane"][0], ion_plane_high="%.3f" % w["modes"]["y"]["plane"][-1])


def page_content():
    """the generated tables and the quoted numbers of each page, from the results"""
    o, b, v = (optimize.load(RESULTS, n) for n in ("optimum.json", "benchmark.json", "validation.json"))
    s, z = o["settings"], o["delta_zero"]
    pts = b["points"]
    weak = lambda limit: [p for p in pts if p["eta_scale"] == 0.1 and (p["kind"] == "detuning" or p["value"] <= limit)]
    real = sorted([p for p in pts if p["eta_scale"] == 1.0 and p["kind"] == "ratio"], key=lambda p: p["value"])
    power = 0.5 * (_scan_value(o, "scan_power", -pages.POWER_STEP) + _scan_value(o, "scan_power", pages.POWER_STEP)) / o["n_10ms"]
    detuning = 0.5 * (_scan_value(o, "scan_delta", s["delta_kHz"] - 2.4) + _scan_value(o, "scan_delta", s["delta_kHz"] + 2.4)) / o["n_10ms"]
    readme = dict(
        nstart="%.3f" % o["nbar_start"], n10=pages.nval(o["n_10ms"]), nss=pages.nval(o["n_ss"]), P0=pages.ground(o["populations"][-1][0]),
        floor=pages.sci((T.GAMMA / (4 * T.TWO_PI * s["Delta_MHz"])) ** 2), Delta="%.1f" % s["Delta_MHz"],
        delta=pages.signed(s["delta_kHz"], 2), shift="%.2f" % s["narrow_shift_kHz"], width="%.2f" % s["narrow_width_kHz"],
        gain="%.0f" % (100 * (1 - o["n_10ms"] / z["n_10ms"])), excess="%.0f" % (100 * (s["placement"] - 1)),
        p0="%.4f" % z["settings"]["placement"], power_rise="%.0f" % power, delta_rise="%.0f" % (100 * (detuning - 1)),
        Delta0="%.1f" % z["settings"]["Delta_MHz"], ratio0="%.4f" % z["settings"]["ratio"], n10_0=pages.nval(z["n_10ms"]),
        W_closed=pages.sci(z["closed"]["W"], 1), nss_closed=pages.sci(z["closed"]["n_ss"], 1), nss0=pages.sci(z["n_ss"], 1),
        probe_width="%.1f" % (100 * s["ratio"]), power_step="%g" % pages.POWER_STEP, T_radial="%g" % o["start"]["T_radial_uK"],
        T_axial="%g" % o["start"]["T_axial_uK"],
        bench_nss=pages.up(100 * max(abs(p["n_ss"] / p["n_ss_closed"] - 1) for p in weak(0.017))),
        bench_W=pages.up(100 * max(abs(p["W"] / p["W_closed"] - 1) for p in weak(0.03))),
        excess_real="%.0f" % (100 * (real[0]["n_ss"] / real[0]["n_ss_closed"] - 1)), r_min="%.3f" % real[0]["value"])
    strong = max([p for p in pts if p["eta_scale"] == 0.1 and p["kind"] == "ratio"], key=lambda p: p["value"])
    far = sorted([p for p in pts if p["eta_scale"] == 1.0 and p["kind"] == "detuning"], key=lambda p: p["value"])
    hot = optimize.load(RESULTS, optimize.filename("validation", "hotter"))
    sl = optimize.load(RESULTS, "slowest.json")
    N = o["N"]
    st = optimize.settings_of(o["refinement"])
    G = lambda x: dressed.resolvent(st.Delta + x, st.Delta, st.Omega, T.GAMMA)       # the propagator at x from the two-photon resonance
    r_tol, sigma = T.radial_tolerance(st), trap.radial_spread(parameters.STARTS["default"][0])
    readme.update(eta="%.3f" % b["eta"], bench_Delta="%g" % b["Delta_MHz"], weak_ratio="%g" % b["weak_ratio"],
                  W_sat="%.2f" % (strong["W"] / strong["W_closed"]),
                  slow_ratio="%.4f" % sl["ratio"], slow_first="%.0f" % sl["W"][0], slow_last="%.0f" % sl["W"][-1], slow_N_first="%d" % sl["levels"][0],
                  slow_N_last="%d" % sl["levels"][-1], slow_closed="%.0f" % sl["W_closed"],
                  heat_ratio="%.2f" % (abs(G(st.delta - T.OMEGA_Z)) ** 2 / abs(G(-T.OMEGA_Z)) ** 2),
                  carrier=pages.sci(T.GAMMA ** 2 * abs(G(st.delta)) ** 2 / 4, 0), inside="%.0f" % (100 * (1 - np.exp(-r_tol ** 2 / (2 * sigma ** 2)))),
                  excess_low="%.2f" % (far[0]["n_ss"] / far[0]["n_ss_closed"]), excess_high="%.2f" % (far[-1]["n_ss"] / far[-1]["n_ss_closed"]),
                  gain_hotter="%.0f" % (_at_default("hotter") / optimize.load(RESULTS, optimize.filename("optimum", "hotter"))["n_10ms"]),
                  hot_trunc="%.0f" % (100 * (1 - hot["N=%d" % (N - 4)]["n_10ms"] / hot["N=%d" % N]["n_10ms"])),
                  r_tol="%.1f" % r_tol, sigma_r="%.1f" % sigma, N_kept="%d" % N, recoil="%.2f" % trap.recoil_kHz(config.TRAP_WAVELENGTH_NM))
    vblocks, vvalues = pages.validation_content(o, v, split=True)
    # the figures in place of the tables of the validation: the closed forms at eta/10, the slowest rate, the truncation and the routes
    optima, validations = optima_and_validations()
    vblocks, bounds = pages.convergence_blocks(optima, validations, CHAPTER, FIGURES["truncation"][1], FIGURES["routes"][1],
                                               numbers=(FIGURES["truncation"][0], FIGURES["routes"][0]), rows=routes(optima, validations),
                                               routes_text="Four relative changes of the numerical routes. (1) ⟨n⟩ after 10 ms and the stationary ⟨n⟩ "
                                               "with 16 in place of 8 Gauss–Legendre nodes of the emission pattern. (2) ⟨n⟩ after 10 ms with a "
                                               "Krylov space of 36 in place of 24 vectors. (3) The stationary ⟨n⟩ from the Krylov space at the N of "
                                               "the optimum in place of the direct solution at N = 20. (4) The largest relative difference of "
                                               "⟨n⟩(t) from 0.1 µs to 10 ms against the exact diagonalization of the dense generator at N = 16",
                                               stationary=True)
    vvalues.update(bounds, start_change=pages.signed(100 * (v["start"]["n_10ms"] / o["n_10ms"] - 1), 1))
    vblocks["benchmark"] = ("![Closed forms against the master equation at η/10](../images/%s.png)\n\n*__Fig. V1.%d. Closed forms against the "
                            "master equation at η/10.__ (a) The stationary ⟨n⟩ over the limit (Γ/4Δ)² and the relaxation rate W over that of Eq. "
                            "(T.22) against the probe ratio. (c) The same against the detuning at r = %g. (b) The second and third slowest decay "
                            "rates of the populations over W against the probe ratio. A rate equation gives 2 and 3 (dotted).*"
                            % (FIGURES["benchmark"][1], FIGURES["benchmark"][0], b["weak_ratio"]))
    vblocks["slowest"] = ("![The slowest relaxation rate](../images/%s.png)\n\n*__Fig. V1.%d. The slowest relaxation rate.__ The slowest decay "
                          "rate of the populations against the number N of axial levels, at the lattice Lamb–Dicke parameter η and at η/10, "
                          "with W of Eq. (T.22) at each (dashed).*" % (FIGURES["slowest"][1], FIGURES["slowest"][0]))
    more = published_values(optimize.load(RESULTS, "published.json"), o)
    vvalues.update(more)
    ladder = max(abs(p["rates"][k] / p["W"] - (k + 1)) / (k + 1) for p in weak(0.03) for k in range(3))
    vvalues.update(slow_Delta="%g" % sl["Delta_MHz"], slow_ratio=readme["slow_ratio"], slow_closed=readme["slow_closed"])
    vvalues.update(eta_weak="%.4f" % (0.1 * b["eta"]), bench_Delta="%g" % b["Delta_MHz"], weak_ratio="%g" % b["weak_ratio"],
                   ladder=pages.up(100 * ladder), bench_nss=readme["bench_nss"], bench_W=readme["bench_W"])
    for st in ("colder", "hotter"):
        q = optima[st]
        readme.update({"n10_" + st: pages.nval(q["n_10ms"]), "Delta_" + st: "%.1f" % q["settings"]["Delta_MHz"],
                       "ratio_" + st: "%.4f" % q["settings"]["ratio"], "nstart_" + st: "%.3f" % q["nbar_start"],
                       "at_default_" + st: pages.sci(_at_default(st))})
    blocks = dict(parameters=pages.par_table(CHAPTER, split=True), optimum=pages.optimum_table(o, split=True))
    blocks.update(pages.starts_block(optima, CHAPTER, *FIGURES["starts"]))
    blocks.update(pages.fano_block(spectrum.threelevel(optimize.settings_of(o["refinement"]), MODEL.motion), CHAPTER, 6, "fig6_fano", split=True))
    appendix = dict(power="%g" % (1e3 * config.TRAP_POWER_W), a_c="%.2f" % trap.core_radius_um(), w="%g" % config.MODE_RADIUS_UM,
                    alpha="%.1f" % constants.ALPHA_5S_1064, U="%.2f" % trap.depth_MHz(), U_uK="%.1f" % trap.depth_uK(),
                    omega_z="%.2f" % trap.axial_frequency_kHz(), N="%d" % N, eta="%.3f" % trap.lamb_dicke(), omega_R="%.3f" % trap.recoil_kHz(),
                    dimension="%d" % (3 * N) ** 2, N_stationary="%d" % T.N_STATIONARY)
    readme["annotations"] = pages.annotation_caption(HERE, list(PAGES), "fig1_scheme", CLAUSES)
    content = {page: ({name: blocks[name] for name in names}, readme) for page, names in PAGES.items()}
    content["details/VALIDATION.md"] = (vblocks, vvalues)
    content["details/APPENDIX.md"] = ({}, appendix)
    content = pages.form_content(HERE, content, MODEL, RESULTS, None, CHAPTER)       # navigation, result, contents
    return pages.restrict(HERE, content)


def _at_default(start):
    """<n> after 10 ms from the given initial temperature at the settings of the default optimum"""
    return optimize.load(RESULTS, "transfer.json")[start]


def benchmark(b):
    pts = b["points"]
    fig, axs = style.figure("two", 6.2, ncols=3)
    fig.subplots_adjust(left=0.08, right=0.99, bottom=0.2, top=0.8, wspace=0.42)

    def series(kind, scale, key):
        p = sorted([q for q in pts if q["kind"] == kind and q["eta_scale"] == scale], key=lambda q: q["value"])
        return np.array([q["value"] for q in p]), np.array([q[key] for q in p])
    panels = ((axs[0], "ratio", "n_ss", "probe ratio Ω$_p$/Ω$_c$", "stationary ⟨n⟩"),
              (axs[1], "ratio", "W", "probe ratio Ω$_p$/Ω$_c$", "relaxation rate W (s$^{-1}$)"),
              (axs[2], "detuning", "n_ss", "detuning Δ/2π (MHz)", "stationary ⟨n⟩"))
    for ax, kind, key, xlabel, ylabel in panels:
        for scale, color, mk in ((1.0, ME, "o"), (0.1, RR, "^")):
            if key == "W" and scale == 1.0:              # beyond the Lamb-Dicke regime the slowest rate depends on the truncation
                continue
            ax.plot(*series(kind, scale, key), color=color, marker=mk, ls="-", lw=0.8)
            if key == "W" or scale == 1.0:
                ax.plot(*series(kind, scale, key + "_closed"), color=CF, ls=style.DASHED)
        ax.set(xscale="log", yscale="log", xlabel=xlabel, ylabel=ylabel)
    for ax, letter in zip(axs, "abc"):
        style.panel(ax, letter)
    handles = [Line2D([], [], color=ME, marker="o", lw=0.8), Line2D([], [], color=RR, marker="^", lw=0.8),
               Line2D([], [], color=CF, ls=style.DASHED)]
    fig.legend(handles, ["master equation, η = %.3f" % b["eta"], "master equation, η/10", "closed form"], loc="upper center",
               ncol=3, bbox_to_anchor=(0.5, 1.0))
    figures.save(fig, IMAGES, "fig2_benchmark", [source("benchmark.json")])


def benchmark_ratios(b):
    """the closed forms against the master equation at eta/10, as ratios (Fig. V1.1): the stationary <n> over (Gamma/4 Delta)^2 and W over
    Eq. (T.22) against the probe ratio (a) and the detuning (c), and the second and third slowest decay rates over W against the probe ratio
    (b), where the rate equation gives 2 and 3"""
    weak = lambda kind: sorted([q for q in b["points"] if q["eta_scale"] == 0.1 and q["kind"] == kind], key=lambda q: q["value"])
    fig, axs = style.figure("two", 6.4, ncols=3)
    fig.subplots_adjust(left=0.07, right=0.99, bottom=0.2, top=0.78, wspace=0.38)
    nss = dict(color=RR, lw=1.0, marker="^", ms=3.5)
    rate = dict(color=RR, lw=1.0, ls=style.DASHED, marker="s", ms=3.0, mfc="white", mew=0.8)
    for ax, kind in ((axs[0], "ratio"), (axs[2], "detuning")):
        p = weak(kind)
        x = [q["value"] for q in p]
        ax.axhline(1.0, color=style.LIGHT, lw=0.8, ls=figures.DOTTED, zorder=0)
        ax.plot(x, [q["n_ss"] / q["n_ss_closed"] for q in p], **nss)
        ax.plot(x, [q["W"] / q["W_closed"] for q in p], **rate)
        ax.set(xscale="log", ylabel="ratio to the closed form")
    p = weak("ratio")
    x = [q["value"] for q in p]
    second = dict(color=RR, lw=1.0, marker="o", ms=3.0)
    third = dict(color=RR, lw=1.0, ls=(0, (1.0, 1.5)), marker="D", ms=3.0)
    for level in (2.0, 3.0):
        axs[1].axhline(level, color=style.LIGHT, lw=0.8, ls=figures.DOTTED, zorder=0)
    axs[1].plot(x, [q["rates"][1] / q["W"] for q in p], **second)
    axs[1].plot(x, [q["rates"][2] / q["W"] for q in p], **third)
    axs[1].set(xscale="log", ylabel="decay rate / W", ylim=(0.8, 3.4))
    for ax in axs[:2]:
        ax.set(xlabel="probe ratio Ω$_p$/Ω$_c$")
    axs[2].set(xlabel="detuning Δ/2π (MHz)")
    for ax, letter in zip(axs, "abc"):
        style.panel(ax, letter)
    handles = [Line2D([], [], **nss), Line2D([], [], **rate), Line2D([], [], **second), Line2D([], [], **third)]
    labels = ["(a, c) stationary ⟨n⟩ / (Γ/4Δ)²", "(a, c) W / W of Eq. (T.22)", "(b) second slowest rate", "(b) third slowest rate"]
    fig.legend(handles, labels, loc="upper center", ncol=2, bbox_to_anchor=(0.5, 1.0), handlelength=2.4, columnspacing=2.0)
    figures.save(fig, IMAGES, FIGURES["benchmark"][1], [source("benchmark.json")])


def slowest(sl):
    """the slowest decay rate of the populations against the number of axial levels, at eta and at eta/10, with W of Eq. (T.22) (Fig. V1.2)"""
    fig, ax = style.figure("one", 6.2)
    fig.subplots_adjust(left=0.18, right=0.97, bottom=0.19, top=0.8)
    at = dict(color=ME, lw=1.0, marker="o", ms=3.5)
    weak = dict(color=RR, lw=1.0, marker="^", ms=3.5)
    for W in (sl["W_closed"], 1e-2 * sl["W_closed"]):                 # Eq. (T.22) at eta and at eta/10, where W scales as eta^2
        ax.axhline(W, color=CF, lw=1.0, ls=style.DASHED, zorder=0)
    ax.plot(sl["levels"], sl["W"], **at)
    ax.plot(sl["levels"], sl["W_weak"], **weak)
    for n, w, ww in zip(sl["levels"], sl["W"], sl["W_weak"]):
        ax.annotate("%.0f" % w, (n, w), textcoords="offset points", xytext=(0, -5), ha="center", va="top", fontsize=style.TEXT_MIN_PT)
        ax.annotate("%.1f" % ww, (n, ww), textcoords="offset points", xytext=(0, -5), ha="center", va="top", fontsize=style.TEXT_MIN_PT)
    ax.set(yscale="log", ylim=(0.3 * min(sl["W_weak"]), 3 * sl["W_closed"]), xlim=(min(sl["levels"]) - 2, max(sl["levels"]) + 2),
           xticks=sl["levels"], xlabel="number of axial levels N", ylabel="slowest decay rate (s$^{-1}$)")
    handles = [Line2D([], [], **at), Line2D([], [], **weak), Line2D([], [], color=CF, lw=1.0, ls=style.DASHED)]
    fig.legend(handles, ["η = %.3f" % trap.lamb_dicke(), "η/10", "W of Eq. (T.22) at each"], loc="upper center",
               ncol=3, bbox_to_anchor=(0.55, 1.0), handlelength=2.0, columnspacing=1.2)
    figures.save(fig, IMAGES, FIGURES["slowest"][1], [source("slowest.json")])


if __name__ == "__main__":
    opt = optimize.load(RESULTS, "optimum.json")
    figures.scheme(MODEL, optimize.settings_of(opt["refinement"]), IMAGES, [source("optimum.json")], annotations=ANNOTATIONS)
    benchmark(optimize.load(RESULTS, "benchmark.json"))
    figures.map_figure(optimize.load(RESULTS, "map.json"), opt, IMAGES, [source("map.json"), source("optimum.json")])
    figures.optimum_figure(opt, IMAGES, [source("optimum.json")], closed_form=True)
    figures.dynamics_figure({st: optimize.load(RESULTS, optimize.filename("optimum", st)) for st in parameters.STARTS}, IMAGES,
                            [source(optimize.filename("optimum", st)) for st in parameters.STARTS])
    figures.fano_figure(spectrum.threelevel(optimize.settings_of(opt["refinement"]), MODEL.motion), IMAGES, [source("optimum.json")],
                        "fig6_fano")
    # the figures in place of tables: the optimum against the initial temperature, and the validation
    optima, validations = optima_and_validations()
    figures.starts_figure(optima, optimize.load(RESULTS, "transfer.json"), IMAGES,
                          [source(optimize.filename("optimum", st)) for st in optima] + [source("transfer.json")], FIGURES["starts"][1])
    benchmark_ratios(optimize.load(RESULTS, "benchmark.json"))
    slowest(optimize.load(RESULTS, "slowest.json"))
    sources = [source(optimize.filename(kind, st)) for st in optima for kind in ("optimum", "validation")]
    figures.truncation_figure(optima, validations, IMAGES, sources, FIGURES["truncation"][1], stationary=True)
    figures.routes_figure(optima, validations, IMAGES, sources, FIGURES["routes"][1], rows=routes(optima, validations))
    published_figure(optimize.load(RESULTS, "published.json"))
    weak_beam_figure(optimize.load(RESULTS, "published.json"))
    pages.sync_all(HERE, page_content())
    print("figures and pages written")
