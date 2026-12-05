"""The figures of chapter 1 and the generated parts of its pages, all from the files in results/ that run.py writes:

    python plots.py

The level scheme, the map and the optimum figure are those of core/figures.py, and the benchmark figure is specific to this chapter. The
tables and the numbers quoted on README.md and VALIDATION.md are rewritten by core/pages.py from page_content(), which checks.py compares
with the pages.
"""
import os
import sys
import numpy as np
from matplotlib.lines import Line2D

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)
from core import style, figures, pages, parameters, threelevel as T, optimize          # noqa: E402
from run import MODEL, RESULTS                                                         # noqa: E402

CHAPTER = 1
IMAGES = os.path.join(HERE, "images")
ME, CF, RR = style.COLOR["master equation"], style.COLOR["closed form"], style.COLOR["reduced recoil"]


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
    power = 0.5 * (_scan_value(o, "scan_power", -1.6) + _scan_value(o, "scan_power", 1.6)) / o["n_10ms"]
    detuning = 0.5 * (_scan_value(o, "scan_delta", s["delta_kHz"] - 2.4) + _scan_value(o, "scan_delta", s["delta_kHz"] + 2.4)) / o["n_10ms"]
    readme = dict(
        nstart="%.3f" % o["nbar_start"], n10=pages.sci(o["n_10ms"]), nss=pages.sci(o["n_ss"]),
        floor=pages.sci((T.GAMMA / (4 * T.TWO_PI * s["Delta_MHz"])) ** 2), Delta="%.1f" % s["Delta_MHz"],
        delta=pages.signed(s["delta_kHz"], 2), shift="%.2f" % s["narrow_shift_kHz"], width="%.2f" % s["narrow_width_kHz"],
        gain="%.0f" % (100 * (1 - o["n_10ms"] / z["n_10ms"])), excess="%.0f" % (100 * (s["placement"] - 1)),
        p0="%.4f" % z["settings"]["placement"], power_rise="%.0f" % power, delta_rise="%.0f" % (100 * (detuning - 1)),
        Delta0="%.1f" % z["settings"]["Delta_MHz"], ratio0="%.4f" % z["settings"]["ratio"], n10_0=pages.sci(z["n_10ms"]),
        W_closed=pages.sci(z["closed"]["W"], 1), nss_closed=pages.sci(z["closed"]["n_ss"], 1), nss0=pages.sci(z["n_ss"], 1),
        probe_width="%.1f" % (100 * s["ratio"]),
        bench_nss="%.1f" % (100 * max(abs(p["n_ss"] / p["n_ss_closed"] - 1) for p in weak(0.017))),
        bench_W="%.1f" % (100 * max(abs(p["W"] / p["W_closed"] - 1) for p in weak(0.03))),
        excess_real="%.0f" % (100 * (real[0]["n_ss"] / real[0]["n_ss_closed"] - 1)), r_min="%.3f" % real[0]["value"],
        W_max=pages.sci(max(p["W"] for p in real), 1))
    vblocks, vvalues = pages.validation_content(o, v)
    rows = ["| r | stationary ⟨n⟩ / (Γ/4Δ)² | W / W(Eq. 0.15) | second rate / W | third rate / W |", "|---|---|---|---|---|"]
    rows += ["| %.4f | %.4f | %.4f | %.3f | %.3f |" % (p["value"], p["n_ss"] / p["n_ss_closed"], p["W"] / p["W_closed"], p["rates"][1] / p["W"],
                                                     p["rates"][2] / p["W"])
             for p in sorted([p for p in pts if p["eta_scale"] == 0.1 and p["kind"] == "ratio"], key=lambda p: p["value"])]
    vblocks["benchmark_ratio"] = "\n".join(rows)
    rows = ["| Δ/2π (MHz) | stationary ⟨n⟩ / (Γ/4Δ)² | W / W(Eq. 0.15) |", "|---|---|---|"]
    rows += ["| %g | %.4f | %.4f |" % (p["value"], p["n_ss"] / p["n_ss_closed"], p["W"] / p["W_closed"])
             for p in sorted([p for p in pts if p["eta_scale"] == 0.1 and p["kind"] == "detuning"], key=lambda p: p["value"])]
    vblocks["benchmark_detuning"] = "\n".join(rows)
    ladder = max(abs(p["rates"][k] / p["W"] - (k + 1)) / (k + 1) for p in weak(0.03) for k in range(3))
    vvalues.update(eta_weak="%.4f" % (0.1 * b["eta"]), bench_Delta="%g" % b["Delta_MHz"], weak_ratio="%g" % b["weak_ratio"],
                   ladder="%.1f" % (100 * ladder), bench_nss=readme["bench_nss"], bench_W=readme["bench_W"])
    return {"README.md": (dict(parameters=parameters.table(CHAPTER), optimum=pages.optimum_table(o)), readme),
            "VALIDATION.md": (vblocks, vvalues)}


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
    figures.scheme(MODEL, optimize.settings_of(opt["refinement"]), IMAGES, [source("optimum.json")])
    benchmark(optimize.load(RESULTS, "benchmark.json"))
    figures.map_figure(optimize.load(RESULTS, "map.json"), opt, IMAGES, [source("map.json"), source("optimum.json")])
    figures.optimum_figure(opt, IMAGES, [source("optimum.json")], closed_form=True)
    pages.sync_all(HERE, page_content())
    print("figures and pages written")
