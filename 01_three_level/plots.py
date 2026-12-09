"""The figures of chapter 1 and the generated parts of its pages, all from the files in results/ that run.py writes:

    python plots.py

The level scheme, the map and the optimum figure are those of core/figures.py, and the benchmark figure is specific to this chapter. The
page is split (core.pages, split=True): README.md holds the result, the table of the optimum and every figure with a short caption, and the
pages of details/ hold the rest (PAGES); core.pages.form_content adds the navigation, the result, the bar of the details pages and their
contents. The chapter has no previous chapter, and its results come from core.optimize, not core.manifold, so that it composes the blocks
of core.pages.chapter_content itself. The tables and the numbers quoted on the pages are rewritten by core/pages.py from page_content(),
which checks.py compares with the pages.
"""
import os
import sys
import numpy as np
from matplotlib.lines import Line2D

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)
import config                                                                                    # noqa: E402
from core import style, figures, pages, parameters, threelevel as T, optimize, trap, dressed, constants, spectrum  # noqa: E402
from core import level_scheme as LS                                # noqa: E402
from run import MODEL, RESULTS                                                         # noqa: E402

CHAPTER = 1
IMAGES = os.path.join(HERE, "images")
# what Fig. 1.1 marks as added to the closed forms of chapter 0 (core.level_scheme, rule 21): the axial motion of the atom, whose levels n
# each clock state now carries
ANNOTATIONS = (LS.Annotation("axial motion", sublevels=(("ground", 1, (-1,)), ("ground", 2, (1,)))),)
CLAUSES = ["the axial levels n of each clock state"]
ME, CF, RR = style.COLOR["master equation"], style.COLOR["closed form"], style.COLOR["reduced recoil"]
# the generated blocks of each page; every page also quotes the values it marks (core.pages.restrict)
PAGES = {"README.md": ("summary", "fano"), "details/MODEL.md": ("parameters",), "details/BENCHMARK.md": (),
         "details/OPTIMUM.md": ("optimum", "starts"), "details/FANO.md": ("fano_text",)}


def source(name):
    return os.path.join(RESULTS, name)


def _scan_value(o, key, value):
    return next(q["n_10ms"] for q in o[key] if abs(q["value"] - value) < 1e-6)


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
    rows = ["| Ω_p/Ω_c | stationary ⟨n⟩ / (Γ/4Δ)² | W / W(Eq. 0.15) | second rate / W | third rate / W |", "|---|---|---|---|---|"]
    rows += ["| %.4f | %.4f | %.4f | %.3f | %.3f |" % (p["value"], p["n_ss"] / p["n_ss_closed"], p["W"] / p["W_closed"], p["rates"][1] / p["W"],
                                                     p["rates"][2] / p["W"])
             for p in sorted([p for p in pts if p["eta_scale"] == 0.1 and p["kind"] == "ratio"], key=lambda p: p["value"])]
    vblocks["benchmark_ratio"] = "\n".join(rows)
    rows = ["| N | slowest rate at η (s⁻¹) | slowest rate at η/10 (s⁻¹) |", "|---|---|---|"]
    rows += ["| %d | %.1f | %.4f |" % (n, w, ww) for n, w, ww in zip(sl["levels"], sl["W"], sl["W_weak"])]
    vblocks["slowest"] = "\n".join(rows)
    rows = ["| Δ/2π (MHz) | stationary ⟨n⟩ / (Γ/4Δ)² | W / W(Eq. 0.15) |", "|---|---|---|"]
    rows += ["| %g | %.4f | %.4f |" % (p["value"], p["n_ss"] / p["n_ss_closed"], p["W"] / p["W_closed"])
             for p in sorted([p for p in pts if p["eta_scale"] == 0.1 and p["kind"] == "detuning"], key=lambda p: p["value"])]
    vblocks["benchmark_detuning"] = "\n".join(rows)
    ladder = max(abs(p["rates"][k] / p["W"] - (k + 1)) / (k + 1) for p in weak(0.03) for k in range(3))
    vvalues.update(slow_Delta="%g" % sl["Delta_MHz"], slow_ratio=readme["slow_ratio"], slow_closed=readme["slow_closed"])
    vvalues.update(eta_weak="%.4f" % (0.1 * b["eta"]), bench_Delta="%g" % b["Delta_MHz"], weak_ratio="%g" % b["weak_ratio"],
                   ladder=pages.up(100 * ladder), bench_nss=readme["bench_nss"], bench_W=readme["bench_W"])
    optima = {st: optimize.load(RESULTS, optimize.filename("optimum", st)) for st in parameters.STARTS}
    for st in ("colder", "hotter"):
        q = optima[st]
        readme.update({"n10_" + st: pages.nval(q["n_10ms"]), "Delta_" + st: "%.1f" % q["settings"]["Delta_MHz"],
                       "ratio_" + st: "%.4f" % q["settings"]["ratio"], "nstart_" + st: "%.3f" % q["nbar_start"],
                       "at_default_" + st: pages.sci(_at_default(st))})
    blocks = dict(parameters=pages.par_table(CHAPTER, split=True), optimum=pages.optimum_table(o, split=True), starts=pages.starts_table(optima),
                  summary=pages.summary_table(o, None, None, CHAPTER, extra=("tones",)))
    blocks.update(pages.fano_block(spectrum.threelevel(optimize.settings_of(o["refinement"]), MODEL.motion), CHAPTER, 6, "fig6_fano", split=True))
    appendix = dict(power="%g" % (1e3 * config.TRAP_POWER_W), a_c="%.2f" % trap.core_radius_um(), w="%g" % config.MODE_RADIUS_UM,
                    alpha="%.1f" % constants.ALPHA_5S_1064, U="%.2f" % trap.depth_MHz(), U_uK="%.1f" % trap.depth_uK(),
                    omega_z="%.2f" % trap.axial_frequency_kHz(), N="%d" % N, eta="%.3f" % trap.lamb_dicke(), omega_R="%.3f" % trap.recoil_kHz(),
                    dimension="%d" % (3 * N) ** 2, N_stationary="%d" % T.N_STATIONARY)
    readme["annotations"] = pages.annotation_caption(HERE, list(PAGES), "fig1_scheme", CLAUSES)
    content = {page: ({name: blocks[name] for name in names}, readme) for page, names in PAGES.items()}
    content["details/VALIDATION.md"] = (vblocks, vvalues)
    content["details/APPENDIX.md"] = ({}, appendix)
    content = pages.form_content(HERE, content, MODEL, RESULTS, None, CHAPTER)       # navigation, result, details bar, contents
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
    pages.sync_all(HERE, page_content())
    print("figures and pages written")
