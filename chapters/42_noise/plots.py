"""The figures of chapter 42 and the generated numbers of its pages.

Fig. 42.1 (images/fig1_tolerances.png): what each scheme tolerates of every kind of noise, beside what a laboratory holds without and with the technique that reduces it.
Fig. 42.2 (images/fig2_mains.png): the stretched pair in the field of the power line, with a trigger, with the light set to it and with a coil that cancels it.
Fig. 42.3 (images/fig3_phase.png): the relative phase of two beams, <n> against the linewidth of their beat and the noise that a common laser leaves between two paths."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, HERE)
import numpy as np                                                 # noqa: E402
from core import figures, optimize as O, pages, style              # noqa: E402

IMAGES, RESULTS = os.path.join(HERE, "images"), os.path.join(HERE, "results")
FILES = ("mains", "beat", "common", "tolerances")
SCHEMES = {"D2 clock 2": ("clock pair, EIT", style.OKABE_ITO["blue"], "s"), "D2 stretched": ("stretched pair, EIT", style.OKABE_ITO["vermilion"], "o"), "end": ("pulses on |1,−1⟩", style.OKABE_ITO["bluish_green"], "^"),
           "m = 0": ("pulses on |1,0⟩", style.OKABE_ITO["reddish_purple"], "D")}
# for each kind of noise: its name in the results, what the figure calls it, the unit, the amplitude that a laboratory has without a remedy and with it (assumed), and the remedy
SOURCES = (("field", "slow error of the field", "mG", 20.0, 2.0, "calibration between the runs, a shield"),
           ("field at 50 Hz", "field at 50 Hz", "mG", 5.0, 0.5, "trigger on the power line, a coil that cancels it"),
           ("laser frequency", "frequency of the laser", "MHz", 10.0, 0.5, "lock to a line of rubidium"),
           ("two-photon frequency", "two-photon frequency", "kHz", 1.0, 0.001, "sources with a common clock"),
           ("beat of probe and control", "beat of probe and control", "kHz", 0.5, 0.01, "one laser, a common path"),
           ("power of every tone", "power of all tones", "%", 10.0, 1.0, "servo at the exit of the fiber"),
           ("control alone", "ratio of two tones", "%", 5.0, 0.5, "one servo for each tone"),
           ("power of the lattice", "power of the lattice", "%", 5.0, 0.5, "servo at its AOMs"),
           ("depth of the lattice, 600 kHz", "depth of the lattice, 600 kHz", "dB/Hz", -120.0, -140.0, "a quiet laser and amplifier"),
           ("phase of the lattice, 300 kHz", "phase of the lattice, 300 kHz", "dBc/Hz", -120.0, -140.0, "equal paths, quiet synthesizers"))
two = pages.plain


def path(*names):
    return [os.path.join(RESULTS, n + ".json") for n in names]


def load():
    return {n: O.load(RESULTS, n + ".json") for n in FILES if os.path.exists(os.path.join(RESULTS, n + ".json"))}


def over(value, tolerance, unit):
    """an amplitude over the tolerance of the design, as a ratio of amplitudes. The noises in dB are powers"""
    return 10 ** ((value - tolerance) / 20) if unit.startswith("dB") else value / tolerance


def tolerances_figure(d):
    rows = d["tolerances"]["rows"]
    tall = 2.30 + 0.72 * len(SOURCES)
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, tall * style.CM))
    style.setup()
    ax = fig.add_axes([0.30, 1.15 / tall, 0.37, 1 - 2.30 / tall])
    for y, (name, said, unit, without, with_, remedy) in enumerate(SOURCES):
        ax.axhspan(y - 0.5, y + 0.5, color=style.LIGHT, alpha=0.25 if y % 2 == 0 else 0.0, lw=0, zorder=0)
        got = {s: q["at"] for s, q in rows[name].items() if q["at"] is not None}
        least = min(got.values()) if got else min(q["largest"] for q in rows[name].values())          # the tolerance of the most sensitive scheme is the unit of the row
        for s, q in rows[name].items():
            _, color, marker = SCHEMES[s]
            z = y + 0.23 * (list(SCHEMES).index(s) - 1.5)          # each scheme on a line of its own
            if s in got:
                ax.plot([over(got[s], least, unit)], [z], ls="none", marker=marker, ms=4, color=color, zorder=3)
            else:                                                  # the scheme tolerates more than the largest amplitude computed
                x = max(over(q["largest"], least, unit), 1.0)
                ax.plot([x], [z], ls="none", marker=marker, ms=3.6, color=color, mfc="white", zorder=3)
                ax.annotate("", (1.9 * x, z), (1.12 * x, z), arrowprops=dict(arrowstyle="-|>", color=color, lw=0.8, shrinkA=0, shrinkB=0, mutation_scale=5), zorder=3)
        a, b = over(without, least, unit), over(with_, least, unit)
        ax.annotate("", (max(b, 1.3e-3), y), (max(a, 1.3e-3), y), arrowprops=dict(arrowstyle="-|>", color=style.MUTED, lw=1.1, shrinkA=0, shrinkB=0, mutation_scale=7), zorder=2)
        ax.text(1.03, y, remedy, transform=ax.get_yaxis_transform(), ha="left", va="center", fontsize=style.TEXT_MIN_PT)
    ax.axvline(1, color=style.INK, lw=style.FRAME_PT, zorder=1)
    def named(name, said, unit):
        """what the figure calls a row, with the tolerance of its most sensitive scheme"""
        got = [q["at"] for q in rows[name].values() if q["at"] is not None]
        value = min(got) if got else min(q["largest"] for q in rows[name].values())
        number = ("%.0f" % value if abs(value) >= 9.5 else "%.1f" % value).replace("-", "−")
        return "%s, %s%s%s" % (said, "" if got else "> ", number, unit if unit == "%" else " " + unit)
    figures.row_names(ax, range(len(SOURCES)), [named(q[0], q[1], q[2]) for q in SOURCES])
    ax.set(xscale="log", xlim=(1e-3, 100), ylim=(len(SOURCES) - 0.5, -0.5), xlabel="amplitude over the tolerance of the most sensitive scheme")
    ax.spines["left"].set_visible(False)
    ax.text(1.03, -0.85, "technique", transform=ax.get_yaxis_transform(), ha="left", va="center", fontsize=style.TEXT_MIN_PT + 1, fontweight="bold")
    handles = [style.plt.Line2D([], [], ls="none", marker=m, ms=5, color=c, label=said) for said, c, m in SCHEMES.values()] + [style.plt.Line2D([], [], color=style.MUTED, lw=1.1, marker="<", markevery=[0], ms=4, label="laboratory, without and with the technique")]
    fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.0, 1.0), ncol=5, frameon=False, fontsize=style.TEXT_MIN_PT, handletextpad=0.2, columnspacing=1.2)
    figures.save(fig, IMAGES, "fig1_tolerances", path("tolerances"))


def mains_figure(d):
    q = d["mains"]
    fig, (ax, bx) = style.figure("two", 6.4, ncols=2)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.17, top=0.84, wspace=0.25)
    A, n = np.array(q["amplitudes_mG"]), np.array(q["n"])
    for i, (color, marker, ls) in zip((1, 3, 5), ((style.OKABE_ITO["blue"], "o", "-"), (style.OKABE_ITO["bluish_green"], "^", style.DOTTED), (style.OKABE_ITO["vermilion"], "s", style.DASHED))):
        ax.plot(list(q["phases_deg"]) + [360], n[i].tolist() + [n[i][0]], color=color, marker=marker, ms=3.8, ls=ls, label="%g mG" % A[i])
    ax.axhline(q["steady"], color=style.MUTED, lw=0.7, ls=style.DASHED, zorder=0)
    ax.set(yscale="log", xlabel="phase of the power line at the start (degrees)", ylabel="⟨n⟩ from 7 to 10 ms", xticks=range(0, 361, 90), xlim=(0, 360))
    ax.legend(loc="lower left", bbox_to_anchor=(0.0, 1.0), ncol=3, frameon=False, fontsize=style.TEXT_MIN_PT, columnspacing=1.2)
    best = n.min(axis=1)
    lines = (("no trigger, worst phase", n.max(axis=1), style.OKABE_ITO["vermilion"], "s", "-"), ("no trigger, mean", n.mean(axis=1), style.INK, "o", style.DASHED), ("trigger at the best phase", best, style.OKABE_ITO["blue"], "^", "-"),
             ("cancelled to a tenth, mean", np.mean(q["cancelled"], axis=1), style.OKABE_ITO["reddish_purple"], "v", style.DASHED))
    for said, v, color, marker, ls in lines:
        bx.plot(A, v, color=color, marker=marker, ms=3.8, ls=ls, label=said)
    bx.axhline(q["steady"], color=style.MUTED, lw=0.7, ls=style.DASHED, zorder=0)
    bx.set(xscale="log", yscale="log", xlabel="amplitude at 50 Hz (mG)", ylabel="⟨n⟩ from 7 to 10 ms", xticks=[3, 10, 30, 100], xticklabels=["3", "10", "30", "100"])
    bx.xaxis.set_minor_formatter(style.plt.NullFormatter())
    bx.legend(loc="upper left", frameon=False, fontsize=style.TEXT_MIN_PT)
    style.panel(ax, "a", x=0.0, y=1.10)
    style.panel(bx, "b", x=0.0, y=1.10)
    figures.save(fig, IMAGES, "fig2_mains", path("mains"))


def phase_figure(d):
    b, c = d["beat"], d["common"]
    fig, (ax, bx) = style.figure("two", 6.4, ncols=2)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.17, top=0.86, wspace=0.27)
    w = np.maximum(b["widths_kHz"], 0.03)
    for k, s in (("clock", "D2 clock 2"), ("stretched", "D2 stretched")):
        said, color, marker = SCHEMES[s]
        ax.plot(w[1:], b[k][1:], color=color, marker=marker, ms=4, label=said)
        ax.axhline(b[k][0], color=color, lw=0.7, ls=style.DASHED, zorder=0)
    ax.set(xscale="log", yscale="log", xlabel="linewidth of the beat of probe and control (kHz)", ylabel="⟨n⟩ in the estimate", xticks=[0.1, 1, 10], xticklabels=["0.1", "1", "10"])
    ax.set_yticks([0.004, 0.006, 0.01, 0.02], ["0.004", "0.006", "0.01", "0.02"])
    ax.yaxis.set_minor_formatter(style.plt.NullFormatter())
    ax.legend(loc="upper left", frameon=False, fontsize=style.TICK_PT)
    for (width, L), color, ls in zip(c["lattice"]["L"].items(), (style.OKABE_ITO["bluish_green"], style.OKABE_ITO["blue"], style.OKABE_ITO["vermilion"]), (style.DOTTED, style.DASHED, "-")):
        bx.plot(c["paths_m"], L, color=color, ls=ls, label="%s kHz" % width)
    bx.axhspan(-120, -90, color=style.LIGHT, alpha=0.5, lw=0, zorder=0)
    bx.text(0.012, -93.5, "warms the atoms", fontsize=style.TEXT_MIN_PT, va="top")
    bx.set(xscale="log", xlabel="difference of the two paths (m)", ylabel="phase noise at 300 kHz (dBc/Hz)", ylim=(-175, -90), xticks=[0.01, 0.1, 1, 10], xticklabels=["0.01", "0.1", "1", "10"], xlim=(0.01, 10))
    bx.legend(loc="lower right", frameon=False, fontsize=style.TEXT_MIN_PT, title="linewidth of the laser", title_fontsize=style.TEXT_MIN_PT)
    style.panel(ax, "a", x=0.0, y=1.02)
    style.panel(bx, "b", x=0.0, y=1.02)
    figures.save(fig, IMAGES, "fig3_phase", path("beat", "common"))


# the numbers of the pages ---------------------------------------------------------------------------------------------------------------------------
def page_values(d):
    v, one = {}, lambda x: "%.0f" % x if abs(x) >= 9.5 else "%.1f" % x
    v.update(pages.returned_content(os.path.dirname(os.path.dirname(HERE))))          # the returned beam of one EOM, from chapter 24
    if "tolerances" in d:
        rows = d["tolerances"]["rows"]
        least = lambda name: min(q["at"] for q in rows[name].values() if q["at"] is not None)
        eit, quiet = ("D2 clock 2", "D2 stretched"), ("depth of the lattice, 600 kHz", "phase of the lattice, 300 kHz")
        gap = [rows[k][s]["at"] - rows[k]["end"]["at"] for k in quiet for s in eit]
        v.update(pages.noise_content(d["tolerances"]), tol_beat=one(least("beat of probe and control")), louder="%.0f to %.0f" % (min(gap), max(gap)))
    far = O.load(os.path.join(os.path.dirname(HERE), "36_raman_cooling", "results"), "errors.json")["clouds"]["one frequency"]
    v["pulses_50"] = one(max(r["n_window"] for r in far if r["kind"] == "field (mG)" and abs(r["value"]) == 50.0) / next(r["n_window"] for r in far if r["kind"] == "none"))
    if "mains" in d:
        q = d["mains"]
        v.update(steady=two(q["steady"]), best_deg="%.0f" % q["best_deg"][q["amplitudes_mG"].index(30.0)], cancel_100=two(float(np.mean(q["cancelled"][q["amplitudes_mG"].index(100.0)]))))
        for A in (10.0, 20.0, 30.0):
            row = q["n"][q["amplitudes_mG"].index(A)]
            v.update({"trigger_%g" % A: two(min(row)), "phases_%g" % A: two(float(np.mean(row)))})
    if "beat" in d:
        q = d["beat"]
        i = q["widths_kHz"].index(1.0)
        v.update({"beat_1_" + k: "%.0f" % (100 * (q[k][i] / q[k][0] - 1)) for k in ("clock", "stretched")})
    if "common" in d:
        q = d["common"]
        for width in ("10", "100"):
            v["path_" + width] = "%.1f" % 10 ** np.interp(-120.0, q["lattice"]["L"][width], np.log10(q["paths_m"]))
    return v


def sources_table():
    """Table 42.1: the noise of a laboratory without and with the technique of each row"""
    show = lambda x, unit: (("−%.0f" % -x) if x < 0 else "%g" % x) + ("" if unit == "%" else " ") + ("percent" if unit == "%" else unit)
    lines = ["| Noise | Without | With | Technique |", "|---|---|---|---|"]
    return "\n".join(lines + ["| %s | %s | %s | %s |" % (said, show(a, unit).replace("percent", " percent"), show(b, unit).replace("percent", " percent"), remedy) for _, said, unit, a, b, remedy in SOURCES])


def page_content():
    values = page_values(load())
    contents = lambda page: pages.contents_block(os.path.join(HERE, page))
    return pages.restrict(HERE, {"README.md": (dict(nav=pages.nav_block(HERE, "README.md")), values), "APPENDIX.md": (dict(nav=pages.nav_block(HERE, "APPENDIX.md"), contents=contents("APPENDIX.md"), sources=sources_table()), values),
                                 "VALIDATION.md": (dict(nav=pages.nav_block(HERE, "VALIDATION.md"), contents=contents("VALIDATION.md")), values)})


FIGURES = {"tolerances": (tolerances_figure, ("tolerances",)), "mains": (mains_figure, ("mains",)), "phase": (phase_figure, ("beat", "common"))}


if __name__ == "__main__":
    d = load()
    for name, (make, needs) in FIGURES.items():
        if (not sys.argv[1:] or name in sys.argv[1:]) and all(k in d for k in needs):
            make(d)
    if not sys.argv[1:]:
        pages.sync_all(HERE, page_content())
