"""The figures of chapter 30 and the generated parts of its pages, all from the files in results/ that run.py writes:

    python plots.py

Fig. 30.1 (images/fig1_sequence.png): the outputs of the control system during one run, from the cooling to the count of the atoms.
Fig. 30.2 (images/fig2_clouds.png): the atoms outside the home sublevel and <n> of all the atoms and of those in it, against the extinction ratio.
Fig. 30.3 (images/fig3_readings.png): what the pulse reads before and after the clean-up, and the share of the atoms that it then addresses.
Fig. 30.4 (images/fig4_claim.png): the uncertainty of <n> of all the atoms against the atoms per point of the spectrum.

The numbers that the pages quote are page_values(), written into their markers by core.pages.sync_all.
"""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads, so that a redraw is byte-identical
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, HERE)
import numpy as np                                                 # noqa: E402
from matplotlib.patches import Rectangle                           # noqa: E402
from core import figures, optimize as O, pages, raman as RA, style              # noqa: E402
import run                                                         # noqa: E402

CHAPTER = 30
IMAGES = os.path.join(HERE, "images")
RESULTS = run.RESULTS


def load(*names):
    return {n: O.load(RESULTS, n + ".json") for n in names if os.path.exists(os.path.join(RESULTS, n + ".json"))}


COLORS = {"lattice beams": "lattice light", "coils, field along the fiber": "MUTED", "laser AOM: control": "control", "EOM drive 1: probe": "probe", "EOM drive 2: pump": "dark-state pump",
          "AOM of the returned beam": "control", "light on F = 2 → F′ = 3": "probe", "Raman beams": "raman", "Raman synthesizer": "MUTED", "light on F = 1 → F′ = 2": "dark-state pump",
          "gate of the detector": "MUTED"}


def sequence_figure(d):
    """one row for each output, against the time after the cooling. The 10 ms of cooling are cut"""
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, 7.6 * style.CM))
    style.setup()
    ax = fig.add_axes([0.21, 0.13, 0.775, 0.74])
    channels, steps, end = d["sequence"]["outputs"], d["sequence"]["steps"], d["sequence"]["end_us"]
    n, cut = len(channels), -90.0
    place = lambda t: max(float(t), cut)
    shade = {"MUTED": style.MUTED, "raman": "#882255"}
    for k, (name, parts) in enumerate((q["output"], q["segments"]) for q in channels):
        color = COLORS[name]
        y, c = n - 1 - k, shade.get(color, style.COLOR.get(color, style.INK))
        ax.plot([cut, end], [y, y], color=style.LIGHT, lw=0.6, zorder=0)
        ax.text(cut - 8, y + 0.3, name, ha="right", va="center", fontsize=style.TEXT_MIN_PT)
        for a, b, shape in parts:
            t = np.linspace(place(a), place(b), 60)
            u = (t - t[0]) / max(t[-1] - t[0], 1e-9)
            h = {"on": np.full_like(t, 0.62), "moved": np.full_like(t, 0.62), "low": np.full_like(t, 0.25), "ramp": 0.62 * (1 - u), "bell": 0.62 * (0.42 - 0.5 * np.cos(2 * np.pi * u) + 0.08 * np.cos(4 * np.pi * u))}[shape]
            ax.fill_between(t, y, y + h, color=c, lw=0)
    at = {k: tuple(v) for k, v in steps.items()}
    for a, b, text in ((cut, 0, "cooling\n10 ms"), at["clean-up"] + ("collection\n%.0f µs" % np.ptp(at["clean-up"]),), at["removal"] + ("removal\n%.0f µs" % np.ptp(at["removal"]),),
                       at["Raman pulse"] + ("Raman\n%.0f µs" % np.ptp(at["Raman pulse"]),), (at["first count"][0], at["second count"][1], "two counts\n%.0f µs each" % np.ptp(at["first count"]))):
        ax.axvspan(a, b, color=style.LIGHT, alpha=0.22, lw=0, zorder=0)
        ax.text(0.5 * (a + b), n + 0.05, text, ha="center", va="bottom", fontsize=style.TEXT_MIN_PT, linespacing=1.05)
    ax.set(xlim=(cut, end), ylim=(-0.15, n), yticks=[], xlabel="time after the cooling (µs)", xticks=range(0, int(end), 100))
    ax.spines["left"].set_visible(False)
    figures.save(fig, IMAGES, "fig1_sequence", [os.path.join(RESULTS, "sequence.json")])


NAMES = {"D2 tone": "D2 line, clock pair", "D2 stretched": "D2 line, stretched pair"}
LOOK = {"D2 tone": dict(color=style.COLOR["D2 line"], marker="s", mfc="white", ls=style.DASHED), "D2 stretched": dict(color=style.COLOR["D2 line"], marker="s", ls="-")}
TAG = {"D2 tone": "d2_tone", "D2 stretched": "d2_stretched"}
AT = {None: 0, 25.0: 1, 20.0: 2, 15.0: 3, 10.0: 4}
TICKS = ["pure", "25", "20", "15", "10"]
two = pages.plain


def by_purity(rows, value):
    """{extinction ratio: [value(row) of each orientation]}"""
    out = {}
    for r in rows:
        out.setdefault(r["extinction_dB"], []).append(value(r))
    return out


def band(ax, rows, value, look, label=None):
    """the mean over the two orientations of the ellipse at each extinction ratio, with a bar from one to the other"""
    q = by_purity(rows, value)
    x = [AT[k] + (0.06 if look.get("mfc") == "white" else -0.06) for k in q]          # the two clouds side by side
    mean, low, high = (np.array([f(v) for v in q.values()]) for f in (np.mean, np.min, np.max))
    ax.errorbar(x, mean, yerr=[mean - low, high - mean], ms=4, lw=1.1, capsize=2, label=label, **look)


def cloud_figure(d):
    """(a) the share of the atoms outside the home sublevel and (b) <n> of all the atoms and of those in the home sublevel, against the extinction ratio"""
    q = d["readings"]["clouds"]
    fig, axs = style.figure("two", 6.2, ncols=2)
    fig.subplots_adjust(left=0.09, right=0.985, bottom=0.18, top=0.86, wspace=0.25)
    for name in NAMES:
        band(axs[0], q[name], lambda r: 100 * (1 - r["share_home"]), LOOK[name])
        band(axs[1], q[name], lambda r: r["n"], LOOK[name])
        band(axs[1], q[name], lambda r: r["n_home"], dict(LOOK[name], ls=style.DOTTED, marker="."))
    axs[0].set(yscale="log", ylabel="atoms outside the\naddressed sublevel (percent)", ylim=(2, 30))
    axs[1].set(yscale="log", ylabel="⟨n⟩ after 10 ms", ylim=(0.006, 0.25))
    axs[0].set_yticks([2, 5, 10, 20], ["2", "5", "10", "20"])
    axs[1].set_yticks([0.01, 0.02, 0.05, 0.1, 0.2], ["0.01", "0.02", "0.05", "0.1", "0.2"])
    for ax in axs:
        ax.yaxis.set_minor_formatter(style.plt.NullFormatter())
    for ax, letter in zip(axs, "ab"):
        ax.set_xticks(range(5), TICKS)
        ax.set_xlabel("extinction ratio (dB)")
        style.panel(ax, letter, y=1.02)
    fig.legend([style.plt.Line2D([], [], ms=4, lw=1.1, **LOOK[n]) for n in NAMES] + [style.plt.Line2D([], [], color=style.INK, lw=1.1, ls=style.DOTTED, marker=".")],
               list(NAMES.values()) + ["(b) atoms in the addressed sublevel"], loc="upper left", ncol=3, bbox_to_anchor=(0.07, 1.0))
    figures.save(fig, IMAGES, "fig2_clouds", [os.path.join(RESULTS, "readings.json")])


def reading_figure(d):
    """the reading of the pulse over <n> of all the atoms after the cooling: (a) right after the cooling and (b) after the clean-up, and (c) the atoms that the pulse then addresses"""
    q, t = d["readings"]["clouds"], d["trials"]["clouds"]
    fig, axs = style.figure("two", 6.2, ncols=3)
    fig.subplots_adjust(left=0.075, right=0.985, bottom=0.18, top=0.86, wspace=0.32)
    for name in NAMES:
        band(axs[0], q[name], lambda r: r["read_home"] / r["n"], LOOK[name])
        band(axs[1], t[name], lambda r: r["reads"] / r["n"], LOOK[name])
        band(axs[2], t[name], lambda r: 100 * r["share"], LOOK[name])
    for ax in axs[:2]:
        ax.axhline(1.0, color=style.INK, lw=style.FRAME_PT)
        ax.set(ylabel="reading over ⟨n⟩", ylim=(0, 1.15), yticks=(0, 0.2, 0.4, 0.6, 0.8, 1.0))
    axs[2].set(ylabel="atoms addressed (percent)", ylim=(79, 102), yticks=(80, 85, 90, 95, 100))
    for ax, letter in zip(axs, "abc"):
        ax.set_xticks(range(5), TICKS)
        ax.set_xlabel("extinction ratio (dB)")
        style.panel(ax, letter, y=1.02)
    fig.legend([style.plt.Line2D([], [], ms=4, lw=1.1, **LOOK[n]) for n in NAMES], list(NAMES.values()), loc="upper left", ncol=3, bbox_to_anchor=(0.06, 1.0))
    figures.save(fig, IMAGES, "fig3_readings", [os.path.join(RESULTS, n) for n in ("readings.json", "trials.json")])


def factor(d, name, least_dB=20.0):
    """(the mean of <n> of all the atoms over the reading after the clean-up, half its range) over the clouds of an extinction ratio of at least least_dB: the correction of an analysis that does not
    know the purity, and its uncertainty"""
    v = [r["n"] / r["reads"] for r in d["trials"]["clouds"][name] if r["extinction_dB"] is None or r["extinction_dB"] >= least_dB]
    return float(np.mean(v)), float(0.5 * (max(v) - min(v)))


def claim_figure(d):
    """the relative uncertainty of <n> of all the atoms against the atoms per point of the spectrum: the counting noise, the correction and both together, for the two designs of the D2 line at 20 dB"""
    fig, axs = style.figure("two", 6.2, ncols=2, sharey=True)
    fig.subplots_adjust(left=0.08, right=0.985, bottom=0.18, top=0.86, wspace=0.08)
    for ax, name, letter in zip(axs, ("D2 tone", "D2 stretched"), "ab"):
        N = np.array(d["trials"]["atoms_per_point"])
        rows = [r for r in d["trials"]["clouds"][name] if r["extinction_dB"] == 20.0]
        stat = np.array([np.mean([r["noisy"]["%g" % n]["sd"] / r["reads"] for r in rows]) for n in N])
        c, half = factor(d, name)
        ax.loglog(N, 100 * stat, color=LOOK[name]["color"], marker="o", ms=4, mfc="white", lw=1.1, ls=style.DASHED)
        ax.axhline(100 * half / c, color=style.MUTED, lw=1.1, ls=style.DOTTED)
        ax.loglog(N, 100 * np.hypot(stat, half / c), color=LOOK[name]["color"], marker="s", ms=4, lw=1.4)
        ax.set(xlabel="atoms per point of the spectrum")
        ax.set_title(NAMES[name], fontsize=style.LABEL_PT, pad=4)
        style.panel(ax, letter, y=1.02)
    axs[0].set(ylabel="uncertainty of ⟨n⟩ (percent)", ylim=(1, 60))
    axs[0].set_yticks([1, 2, 5, 10, 20, 50], ["1", "2", "5", "10", "20", "50"])
    axs[0].yaxis.set_minor_formatter(style.plt.NullFormatter())
    fig.legend([style.plt.Line2D([], [], color=style.INK, marker="o", ms=4, mfc="white", lw=1.1, ls=style.DASHED), style.plt.Line2D([], [], color=style.MUTED, lw=1.1, ls=style.DOTTED),
                style.plt.Line2D([], [], color=style.INK, marker="s", ms=4, lw=1.4)], ["counting noise", "correction for an unknown purity above 20 dB", "both"], loc="upper left", ncol=3, bbox_to_anchor=(0.07, 1.0))
    figures.save(fig, IMAGES, "fig4_claim", [os.path.join(RESULTS, "trials.json")])


FIGURES = {"sequence": (sequence_figure, ("sequence",)), "clouds": (cloud_figure, ("readings",)), "readings": (reading_figure, ("readings", "trials")), "claim": (claim_figure, ("trials",))}


# the numbers and tables of the pages ------------------------------------------------------------------------------------------------------------
def impure_raman(extinction_dB=20.0):
    """crossed linear Raman beams, each with an ellipse of the extinction ratio given: the largest loss of the Rabi frequency of |1,-1> -> |2,-1> over the two senses of the ellipses, and the largest coupling to
    another sublevel of F = 2, both over the Rabi frequency in pure light"""
    e = 10 ** (-extinction_dB / 20)

    def beam(main, other, sense):
        return {q: (main[q] + 1j * sense * e * other[q]) / np.sqrt(1 + e ** 2) for q in main}

    def coupling(one, two, m, g=(1, -1)):
        total = 0.0
        for J, F, k, E, _ in RA._levels():
            drive = lambda s, pol: sum(c * RA.dipole(s[0], s[1], J, F, k, q) for q, c in pol.items())
            total += drive(g, one) * np.conj(drive((2, m), two)) / (2 * (-RA.below_d1(RA.RAMAN_DETUNING_GHZ) - E))
        return abs(total)
    pure = coupling(RA.X_POL, RA.Y_POL, -1)
    beams = [(beam(RA.X_POL, RA.Y_POL, a), beam(RA.Y_POL, RA.X_POL, b)) for a in (-1, 1) for b in (-1, 1)]
    return max(1 - coupling(*q, -1) / pure for q in beams), max(coupling(*q, m) / pure for q in beams for m in (-2, 0, 1, 2))


def page_values(d):
    """the numbers that the pages quote. For a cloud and an extinction ratio (pure, 25, 20, 15, 10) the mean over the two orientations: out_ (percent outside the home sublevel), n_, home_ (<n> of the
    atoms in it), reads_ and ratio_ (before the clean-up), share_, after_ and ratio2_ (after it), left_ (share left in F = 2), and photons_"""
    v = dict(count="{:,}".format(run.COUNT), trials="%d" % d["trials"]["trials"])
    loss, other = impure_raman()
    v.update(raman_loss="%.0f" % (100 * loss), raman_other=pages.sci(10 ** np.ceil(np.log10(other)), 0).replace("1 × ", ""))
    tag = lambda dB: "pure" if dB is None else "%g" % dB
    for name in d["readings"]["clouds"]:
        r, t = d["readings"]["clouds"][name], d["trials"]["clouds"][name]
        mean = lambda rows, f: {k: float(np.mean(q)) for k, q in by_purity(rows, f).items()}
        for key, values, form in (("out_", mean(r, lambda q: 100 * (1 - q["share_home"])), "%.1f"), ("share_", mean(t, lambda q: 100 * q["share"]), "%.1f"),
                                  ("ratio_", mean(r, lambda q: q["read_home"] / q["n"]), "%.2f"), ("ratio2_", mean(t, lambda q: q["reads"] / q["n"]), "%.2f")):
            v.update({"%s%s_%s" % (key, TAG[name], tag(k)): form % x for k, x in values.items()})
        for key, values in (("n_", mean(r, lambda q: q["n"])), ("home_", mean(r, lambda q: q["n_home"])), ("reads_", mean(r, lambda q: q["read_home"])), ("after_", mean(t, lambda q: q["reads"]))):
            v.update({"%s%s_%s" % (key, TAG[name], tag(k)): pages.two_figures(x) for k, x in values.items()})
        v.update({"left_%s_%s" % (TAG[name], tag(k)): pages.sci(x, 1) for k, x in mean(r, lambda q: q["clean_F2"]).items()})
        c, half = factor(d, name)
        v["factor_" + TAG[name]] = "%.2f ± %.2f" % (c, half)
        at10 = [q["n"] / q["reads"] for q in t if q["extinction_dB"] == 10.0]
        v["factor10_" + TAG[name]] = "%.2f ± %.2f" % (np.mean(at10), 0.5 * (max(at10) - min(at10)))
        pure = next(q for q in d["causes"]["clouds"] if q["cloud"] == name and q["extinction_dB"] is None)
        v.update({"cause_" + TAG[name]: "%.2f" % pure["as read"], "cause_both_" + TAG[name]: "%.2f" % pure["both"]})
        for N in d["trials"]["atoms_per_point"]:
            rows = [q for q in t if q["extinction_dB"] == 20.0]
            stat = float(np.mean([q["noisy"]["%g" % N]["sd"] / q["reads"] for q in rows]))
            v["stat_%s_%d" % (TAG[name], N)], v["whole_%s_%d" % (TAG[name], N)] = "%.0f" % (100 * stat), "%.0f" % (100 * np.hypot(stat, half / c))
    q = next(q for q in d["removal"]["rows"] if (q["saturation"], q["detuning_MHz"]) == run.REMOVAL)
    v.update(free="%.0f" % (100 * q["free"]), seen="%.0f" % (100 * q["seen"]), velocity="%.0f" % q["velocity_m_s"], home_photons="%.3f" % q["home_photons"], shift="%.0f" % d["removal"]["shift_MHz"])
    return v


def sequence_block(d):
    """Table 30.1: every output with the times at which it changes"""
    shapes = {"on": "on", "low": "first frequency", "ramp": "falls to zero", "bell": "Blackman pulse", "moved": "frequency of the run"}
    out = ["| Output | From (µs) | To (µs) | State |", "|---|---|---|---|"]
    for q in d["sequence"]["outputs"]:
        for k, (a, b, shape) in enumerate(q["segments"]):
            out.append("| %s | %s | %s | %s |" % (q["output"] if k == 0 else "", ("%g" % a).replace("-", "−"), "end" if b == d["sequence"]["end_us"] else "%g" % b, shapes[shape]))
    return "\n".join(out)


def page_content():
    d = load("readings", "trials", "removal", "causes", "sequence")
    values = page_values(d) if len(d) == 5 else {}
    contents = lambda page: pages.contents_block(os.path.join(HERE, page))
    return pages.restrict(HERE, {"README.md": (dict(nav=pages.nav_block(HERE, "README.md")), values),
                                 "APPENDIX.md": (dict(nav=pages.nav_block(HERE, "APPENDIX.md"), contents=contents("APPENDIX.md"), sequence=sequence_block(d)), values),
                                 "VALIDATION.md": (dict(nav=pages.nav_block(HERE, "VALIDATION.md"), contents=contents("VALIDATION.md")), values)})


if __name__ == "__main__":
    d = load("clouds", "readings", "trials", "removal", "causes", "sequence")
    for name, (draw, needs) in FIGURES.items():
        if (not sys.argv[1:] or name in sys.argv[1:]) and all(k in d for k in needs):
            draw(d)
    if not sys.argv[1:]:
        pages.sync_all(HERE, page_content())
