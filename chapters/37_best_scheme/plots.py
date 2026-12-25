"""The figures of chapter 37 and the generated parts of its pages, all from the files in results/ that run.py writes and from those of chapters 32, 34 and 36:

    python plots.py

Fig. 37.1 (images/fig1_answers.png): <n> of both methods for one atom in a site, in laboratories with errors, in a cloud of 1e4 atoms and in the published experiments.
Fig. 37.2 (images/fig2_regions.png): the lowest <n> of Raman pulses and of EIT cooling for every start, extinction ratio and scatter of the field, with the scheme that reaches it.
Fig. 37.3 (images/fig3_schemes.png): every scheme of both isotopes under three conditions, and what each adds to the laboratory.
Fig. 37.4 (images/fig4_time.png): <n> against the time for four schemes from the three starts.
Fig. 37.5 (images/fig5_errors.png): the four schemes in laboratories with errors of every kind at once.
Fig. 37.6 (images/fig6_shared.png): the four schemes with several atoms in a site.
Fig. A37.1 (images/figa1_after.png): Raman pulses that follow EIT cooling.
Fig. V37.1 (images/figv1_experiments.png): the model of EIT cooling with the light of two published experiments.

The numbers that the pages quote are page_values(), written into their markers by core.pages.sync_all.
"""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads, so that a redraw is byte-identical
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
import numpy as np                                                 # noqa: E402
from matplotlib.patches import Rectangle                           # noqa: E402
import config                                                      # noqa: E402
from core import constants as C, figures, optimize as O, overview, pages, raman_cooling as RC, style, trap          # noqa: E402

CHAPTER, ROOT = 37, os.path.dirname(HERE)
IMAGES, RESULTS = os.path.join(HERE, "images"), os.path.join(HERE, "results")
two = pages.plain
FILES = ("light", "map", "after", "noise", "errors", "shared", "together", "removal", "collisions", "experiments")
OTHERS = {"free": ("32_free_tones", "clouds.json"), "channels": ("34_cooling_channels", "clouds.json"), "channel_conditions": ("34_cooling_channels", "conditions.json"), "pulses": ("36_raman_cooling", "pairs.json"),
          "published": ("36_raman_cooling", "published.json"), "own": ("17_stretched_pair", "own.json"), "levels": ("32_free_tones", "levels.json")}
STARTS, PURITIES, SCATTERS = ("colder", "default", "hotter"), (None, 20.0, 10.0), (0.0, 10.0, 20.0, 50.0, 100.0)
WINE, INDIGO = "#882255", "#332288"
LOOK = {"end": dict(color=WINE, marker="o"), "m = 0": dict(color=INDIGO, marker="^"), "D2 clock": dict(color=style.COLOR["D2 line"], marker="s"), "D2 stretched": dict(color=style.OKABE_ITO["vermilion"], marker="D")}
SAID = {"end": "pulses on |1,−1⟩", "m = 0": "pulses on |1,0⟩", "D2 clock": "EIT, clock pair", "D2 stretched": "EIT, stretched pair"}
FAMILIES = (("Raman pulses", ("end", "m = 0")), ("EIT cooling", ("D2 clock", "D2 stretched")))
STEADY = ("m = 0", "D2 clock")                                     # the schemes that a scatter of 100 mG leaves as they are


def load():
    d = {n: O.load(RESULTS, n + ".json") for n in FILES if os.path.exists(os.path.join(RESULTS, n + ".json"))}
    for name, (chapter, file) in OTHERS.items():
        if os.path.exists(os.path.join(ROOT, chapter, "results", file)):
            d[name] = O.load(os.path.join(ROOT, chapter, "results"), file)
    return d


def path(*names):
    return [os.path.join(ROOT, *(OTHERS[n][0], "results", OTHERS[n][1])) if n in OTHERS else os.path.join(RESULTS, n + ".json") for n in names]


def table(d):
    """{scheme: {(start, extinction ratio, scatter of the field): its row}}, with every scatter for the schemes that do not feel it"""
    key = lambda r: (r["start"], r["extinction_dB"], r["scatter_mG"])
    out = {n: {key(r): r for r in rows} for n, rows in d["map"].items()}
    for case, rows in d["light"].items():
        out["D2 stretched" if "stretched" in case else "D2 clock"] = {key(r): r for r in rows}
    for n in STEADY:
        out[n].update({(s, dB, mG): out[n][s, dB, 0.0] for s in STARTS for dB in PURITIES for mG in SCATTERS if (s, dB, 0.0) in out[n]})
    return out


def best_of(t, names, condition):
    """the schemes of the lowest <n> under a condition: the lowest one first, and with it the others that lie within a factor of 1.5 or within twice the error of the difference"""
    rows = sorted(((t[n][condition], n) for n in names if condition in t[n]), key=lambda q: q[0]["n_window"])
    low = rows[0][0]
    alike = lambda r: r["n_window"] < 1.5 * low["n_window"] or r["n_window"] - low["n_window"] < 2 * np.hypot(r["sem_window"], low["sem_window"])
    return [n for r, n in rows if alike(r)], low


def regions_figure(d):
    """the lowest <n> of each family for every condition, in units of 10^-3"""
    t = table(d)
    fig, axs = style.figure("two", 10.4, nrows=2, ncols=3, sharex=True, sharey=True)
    fig.subplots_adjust(left=0.115, right=0.985, bottom=0.105, top=0.885, wspace=0.06, hspace=0.28)
    for row, (family, names) in zip(axs, FAMILIES):
        for ax, start in zip(row, STARTS):
            for i, dB in enumerate(PURITIES):
                for j, mG in enumerate(SCATTERS):
                    alike, low = best_of(t, names, (start, dB, mG))
                    ax.add_patch(Rectangle((j - 0.5, i - 0.5), 1, 1, fc=LOOK[alike[0]]["color"], alpha=0.16, ec="none", zorder=0))
                    for k, n in enumerate(alike):
                        ax.plot([j + 0.18 * (k - 0.5 * (len(alike) - 1)) * 2], [i - 0.24], ls="none", ms=4.0, zorder=3, **LOOK[n])
                    ax.text(j, i + 0.18, two(1e3 * low["n_window"]), ha="center", va="center", fontsize=style.TICK_PT)
            ax.set(xlim=(-0.5, 4.5), ylim=(2.5, -0.5), title="%s, %.0f/%.0f µK" % ((family,) + tuple(config.STARTS[start])))
            ax.title.set_fontsize(style.TICK_PT)
            ax.set_xticks(range(5), ["%g" % v for v in SCATTERS])
            ax.set_yticks(range(3), ["pure", "20", "10"])
            ax.tick_params(length=0)
            ax.set_xticks(np.arange(0.5, 4), minor=True)
            ax.set_yticks(np.arange(0.5, 2), minor=True)
            ax.grid(which="minor", color="white", lw=1.5)
        row[0].set_ylabel("extinction ratio (dB)")
    for ax in axs[1]:
        ax.set_xlabel("scatter of the field (mG rms)")
    for ax, letter in zip(axs.flat, "abcdef"):
        style.panel(ax, letter, x=0.0, y=1.03)
    fig.legend([style.plt.Line2D([], [], ls="none", ms=4.6, **LOOK[n]) for n in LOOK], [SAID[n] for n in LOOK], loc="upper center", ncol=4, frameon=False, fontsize=style.TICK_PT)
    figures.save(fig, IMAGES, "fig2_regions", path("map", "light"))


CONDITIONS = {"pure": ("default", None, 0.0), "20 dB": ("default", 20.0, 0.0), "20 mG": ("default", None, 20.0)}
SHOWN = {"pure": ("pure light, steady field", style.OKABE_ITO["blue"], "o"), "20 dB": ("extinction ratio 20 dB", style.OKABE_ITO["orange"], "D"), "20 mG": ("field scatters by 20 mG", style.OKABE_ITO["bluish_green"], "^")}
ADDED = ("AOM for\neach tone", "laser at\n795 nm", "laser 500 GHz\nfrom D2", "pulses\ntimed", "field\nheld to")
# scheme: its label, what it adds to the laboratory (True or False for the first four columns) and the field that it bears
ROWS = (("Raman pulses", None), ("|1,−1⟩ → |2,−1⟩", ("pulses", "87", "end"), (0, 0, 1, 1), "20 mG"), ("|1,0⟩ → |2,0⟩", ("pulses", "87", "m = 0"), (0, 0, 1, 1), "1 G"), ("⁸⁵Rb, |2,−2⟩ → |3,−2⟩", ("pulses", "85", "end"), (0, 0, 1, 1), "20 mG"),
        ("Degenerate Raman cooling", None), ("|1,−1⟩ → |1,0⟩", ("pulses", "87", "degenerate"), (0, 0, 1, 0), "20 mG"),
        ("EIT cooling, free tones", None), ("D2 line, stretched pair", ("free", "87", "D2 stretched"), (1, 0, 0, 0), "10 mG"), ("D2 line, clock pair", ("free", "87", "D2 clock"), (1, 0, 0, 0), "0.3 G"),
        ("D1 line, two probes", ("channels", "87", "D1 F'2 second"), (1, 1, 0, 0), "10 mG"), ("D1 line, stretched pair", ("free", "87", "D1 stretched"), (1, 1, 0, 0), "10 mG"), ("D1 line, clock pair", ("free", "87", "D1 clock"), (1, 1, 0, 0), "0.3 G"),
        ("⁸⁵Rb, D2 line, stretched pair", ("free", "85", "D2 stretched"), (1, 0, 0, 0), "10 mG"),
        ("EIT cooling, one laser with an EOM", None), ("D2 line, clock pair", ("modulators", "D2 tone"), (0, 0, 0, 0), "1 G"), ("D2 line, stretched pair, 50 G", ("modulators", "D2 stretched"), (0, 0, 0, 0), "10 mG"))


def values_of(d, where):
    """{condition of CONDITIONS: (<n>, its error)} of a scheme of ROWS"""
    key = lambda r: (r.get("start", "default"), r["extinction_dB"], r["scatter_mG"])
    pick = lambda rows, flat=False: {n: (q["n_window"], q["sem_window"]) for n, c in CONDITIONS.items() for q in ({key(r): r for r in rows}.get(c) or ({key(r): r for r in rows}.get(CONDITIONS["pure"]) if flat and n == "20 mG" else None),) if q}
    if where[0] not in d and where[0] != "modulators":
        return {}
    if where[0] == "pulses":
        return pick(d["pulses"].get(where[1], {}).get(where[2], []), where[2] == "m = 0")
    if where[0] == "free":
        return pick(next((r for case, r in d["free"].get(where[1], {}).items() if case.startswith(where[2])), []), "clock" in where[2])
    if where[0] == "channels":
        q = d["channels"][where[1]].get(where[2])
        return dict(pick(d.get("channel_conditions", {}).get(where[1], {}).get(where[2], [])), pure=(q["n_window"], q["sem_window"])) if q else {}
    if where[1] == "D2 stretched" and "own" in d:                  # with the settings searched for each extinction ratio (chapter 17)
        own = {r["extinction_dB"]: (r["n_window"], r["sem_window"]) for r in d["own"]["pairs"][where[1]]}
        return {"pure": own[None], "20 dB": own[20.0]}
    q = overview.best_configurations(os.path.dirname(ROOT))[where[1]]
    return {"pure": (q["n"], q["sem"]), "20 dB": (q["impure"], 0.0)}


def schemes_figure(d):
    """(a) <n> of every scheme under three conditions and (b) what each adds to the laboratory"""
    n = sum(1 if len(r) > 2 else 1.15 for r in ROWS)
    tall = 2.4 + 0.62 * n
    fig, (ax, bx) = style.figure("two", tall, ncols=2, gridspec_kw=dict(width_ratios=(1, 1.02)))
    fig.subplots_adjust(left=0.235, right=0.99, bottom=1.25 / tall, top=1 - 1.05 / tall, wspace=0.03)
    y, at = 0.0, np.arange(len(ADDED))
    for r in ROWS:
        if r[1] is None:
            y += 0.15
            ax.text(-0.60, y, r[0], transform=ax.get_yaxis_transform(), ha="left", va="center", fontsize=style.TICK_PT, fontweight="bold")
            y += 1.0
            continue
        name, where, adds, field = r
        ax.axhline(y, color=style.LIGHT, lw=0.4, zorder=0)
        bx.plot([-0.6, len(adds) - 0.6], [y, y], color=style.LIGHT, lw=0.4, zorder=0)
        for (c, (m, e)), shift in zip(values_of(d, where).items(), (0.0, 0.0, 0.0)):
            ax.errorbar([m], [y + shift], xerr=[[min(e, 0.6 * m)], [e]], color=SHOWN[c][1], marker=SHOWN[c][2], ms=5.0, mec="white", mew=0.5, ls="none", elinewidth=0.8, zorder=4 if c == "pure" else 3)
        ax.text(-0.02, y, name, transform=ax.get_yaxis_transform(), ha="right", va="center", fontsize=style.TICK_PT)
        for k, on in enumerate(adds):
            bx.plot([k], [y], ls="none", marker="o", ms=6.0 if on else 2.2, color=style.INK if on else style.MUTED)
        bx.text(len(adds), y, field, ha="center", va="center", fontsize=style.TICK_PT, fontweight="normal" if field.endswith(" G") else "bold")
        y += 1.0
    ax.set(xscale="log", xlim=(2.5e-4, 0.2), ylim=(y - 0.4, -0.5), yticks=[], xlabel="⟨n⟩ from 7 to 10 ms")
    ax.spines["left"].set_visible(False)
    for k, text in enumerate(ADDED):
        bx.text(k, -0.6, text, ha="center", va="bottom", fontsize=style.TEXT_MIN_PT, linespacing=1.05)
    bx.set(xlim=(-0.6, len(ADDED) - 0.4), ylim=ax.get_ylim(), xticks=[], yticks=[])
    bx.set_axis_off()
    fig.legend([style.plt.Line2D([], [], color=c, marker=m, ls="none", ms=5.0, mec="white", mew=0.5) for _, c, m in SHOWN.values()], [t for t, _, _ in SHOWN.values()], loc="lower left", bbox_to_anchor=(0.10, -0.01), ncol=3, frameon=False,
               fontsize=style.TEXT_MIN_PT)
    for a, letter in ((ax, "a"), (bx, "b")):
        style.panel(a, letter, x=0.0, y=1 + 0.45 / (tall - 2.3))
    figures.save(fig, IMAGES, "fig3_schemes", path(*[n for n in ("free", "channels", "channel_conditions", "pulses", "own") if n in d]))


def time_figure(d):
    """<n> of the four schemes against the time from the three starts, in pure light and a steady field"""
    t = table(d)
    fig, axs = style.figure("two", 6.4, ncols=3, sharey=True)
    fig.subplots_adjust(left=0.08, right=0.985, bottom=0.165, top=0.80, wspace=0.07)
    for ax, start, letter in zip(axs, STARTS, "abc"):
        for n in LOOK:
            r = t[n].get((start, None, 0.0))
            if r:
                ax.plot(1e-3 * np.array(r["times_us"]), r["n_t"], ms=3.6, lw=style.DATA_PT, ls="-" if n in FAMILIES[0][1] else style.DASHED, label=SAID[n], **LOOK[n])
        ax.set(yscale="log", ylim=(2e-4, 4), xlim=(0, 10.3), xlabel="cooling time (ms)", title="%.0f/%.0f µK" % tuple(config.STARTS[start]))
        ax.title.set_fontsize(style.LABEL_PT)
        style.panel(ax, letter, x=0.0, y=1.03)
    axs[0].set_ylabel("⟨n⟩")
    fig.legend(*axs[1].get_legend_handles_labels(), loc="upper center", ncol=4, frameon=False, fontsize=style.TICK_PT)
    figures.save(fig, IMAGES, "fig4_time", path("map", "light"))


LIGHTS = {"modulators": "the light of the EOM", "free tones": "free tones"}


def after_figure(d):
    """<n> against the time from the start of the cooling when pulses on |1,-1> follow EIT cooling of 3 and of 10 ms"""
    fig, axs = style.figure("two", 6.0, ncols=2, sharey=True)
    fig.subplots_adjust(left=0.08, right=0.985, bottom=0.175, top=0.90, wspace=0.07)
    begun = O.load(os.path.join(os.path.dirname(HERE), "18_initial_temperature", "results"), "starts.json")["clouds"]["D2 tone"]
    cooled = {"modulators": next(r["best"] for r in begun if r["start"] == "default"), "free tones": table(d)["D2 clock"]["default", None, 0.0]}
    for ax, case, letter in zip(axs, LIGHTS, "ab"):
        c = cooled[case]
        k = np.array(c["times_us"]) <= 1e4
        ax.plot(1e-3 * np.array(c["times_us"])[k], np.array(c["n_t"])[k], color=LOOK["D2 clock"]["color"], lw=style.DATA_PT, ls=style.DASHED, label="EIT cooling alone")
        for r, look in zip([r for r in d["after"]["rows"] if r["case"] == case], (dict(color=WINE, marker="o"), dict(color=INDIGO, marker="^"))):
            ax.plot(1e-3 * (r["eit_us"] + np.array(r["times_us"])), r["n"], ms=3.6, lw=style.DATA_PT, label="pulses after %g ms" % (1e-3 * r["eit_us"]), **look)
        ax.set(yscale="log", ylim=(1e-4, 4), xlim=(0, 12.5), xlabel="time from the start of the cooling (ms)", title="EIT cooling with %s" % LIGHTS[case])
        ax.title.set_fontsize(style.LABEL_PT)
        ax.legend(loc="upper right", frameon=False, fontsize=style.TEXT_MIN_PT)
        style.panel(ax, letter, x=0.0, y=1.03)
    axs[0].set_ylabel("⟨n⟩")
    figures.save(fig, IMAGES, "figa1_after", path("after", "light") + [os.path.join(os.path.dirname(HERE), "18_initial_temperature", "results", "starts.json")])


LABORATORY = {"end": ("end", SAID["end"], LOOK["end"]), "m = 0": ("zero", SAID["m = 0"], LOOK["m = 0"]), "D2 stretched": ("stretched", SAID["D2 stretched"], LOOK["D2 stretched"]),
              "D2 clock 2": ("clock", "EIT, clock pair, F′ = 2", LOOK["D2 clock"]), "D2 clock 1": ("other", "EIT, clock pair, F′ = 1", dict(LOOK["D2 clock"], marker="v"))}          # the tag of its values, label and look of a row


def errors_figure(d):
    """<n> of the four schemes in laboratories with errors of every kind, for errors of two sizes"""
    q = d["errors"]["sizes"]
    fig, axs = style.figure("two", 6.8, ncols=len(q), sharey=True, sharex=True)
    fig.subplots_adjust(left=0.18, right=0.985, bottom=0.155, top=0.90, wspace=0.05)
    rng = np.random.default_rng(1)
    for ax, letter, (size, r) in zip(axs, "ab", q.items()):
        shown = [name for name in LABORATORY if name in r["n"]]
        for i, name in enumerate(shown):
            v, (_, label, look) = np.array([x for x in r["n"][name] if x is not None]), LABORATORY[name]
            low, mid, high = np.quantile(v, (0.16, 0.5, 0.84))
            ax.plot(v, i + 0.26 * (rng.random(len(v)) - 0.5), ls="none", ms=2.8, mew=0, alpha=0.4, **look)
            ax.plot([low, high], [i, i], color=look["color"], lw=2.2)
            ax.plot([mid, mid], [i - 0.26, i + 0.26], color=look["color"], lw=2.0)
            ax.plot([r["exact"][name]], [i + 0.36], ls="none", marker="|", ms=6, mew=1.5, color=style.INK)
            ax.text(0.985, i, two(mid), transform=ax.get_yaxis_transform(), ha="right", va="center", fontsize=style.TICK_PT)
            if ax is axs[0]:
                ax.text(-0.02, i, label, transform=ax.get_yaxis_transform(), ha="right", va="center", fontsize=style.TICK_PT)
        ax.text(0.985, -0.62, "median", transform=ax.get_yaxis_transform(), ha="right", va="center", fontsize=style.TICK_PT, color=style.MUTED)
        ax.set(xscale="log", xlim=(4e-4, 20), ylim=(len(shown) - 0.4, -0.95), yticks=[], xlabel="⟨n⟩ from 7 to 10 ms", title="errors of 5 percent and 10 mG" if size == "1" else "errors of 10 percent and 20 mG")
        ax.title.set_fontsize(style.LABEL_PT)
        ax.spines["left"].set_visible(False)
        style.panel(ax, letter, x=0.0, y=1.03)
    figures.save(fig, IMAGES, "fig5_errors", path("errors"))


LENGTH_MM = 1.1                                                    # the rms length of the cloud that the lattice captures from the molasses (chapters 20 and 23)


def partners_of(atoms):
    """the mean number of partners of an atom in a cloud of this length, Eq. (23.1) over the square root of two"""
    return 0.5e-6 * config.TRAP_WAVELENGTH_NM * atoms / (np.sqrt(2 * np.pi) * LENGTH_MM * np.sqrt(2))


def slope(rows):
    """the straight line of <n> against the number of partners, by least squares with the errors of the clouds: (at zero, per partner)"""
    N, n, s = (np.array([r[k] for r in rows]) for k in ("partners", "n_window", "sem_window"))
    b, a = np.polyfit(N, n, 1, w=1 / np.maximum(s, 0.02 * n))
    return float(a), float(b)


def shared_figure(d):
    """<n> of the four schemes against the number of partners of an atom in its site, with the settings of one atom and with those searched for the partners, and the atoms of a cloud of the molasses above"""
    fig, ax = style.figure("one", 7.2)
    fig.subplots_adjust(left=0.17, right=0.97, bottom=0.155, top=0.755)
    x = np.linspace(0, 10.4, 50)
    for name in LABORATORY:
        if name in d["shared"]:
            rows, (_, label, look) = d["shared"][name], LABORATORY[name]
            a, b = slope(rows)
            ax.plot(x, a + b * x, color=look["color"], lw=style.DATA_PT, ls="-" if name in ("end", "m = 0") else style.DASHED)
            ax.errorbar([r["partners"] for r in rows], [r["n_window"] for r in rows], [r["sem_window"] for r in rows], ls="none", ms=4.2, elinewidth=0.9, label=label, **look)
            best = d["together"][name]
            ax.errorbar([r["partners"] for r in best], [r["n_window"] for r in best], [r["sem_window"] for r in best], ls="none", ms=6.0, elinewidth=0.9, mfc="white", mew=1.2, zorder=4, **look)
    ax.axvline(partners_of(1e4), color=style.MUTED, lw=0.9, ls=style.DOTTED)
    ax.set(yscale="log", ylim=(2e-4, 0.3), xlim=(-0.4, 10.4), xlabel="partners in a site", ylabel="⟨n⟩ from 7 to 10 ms")
    top = ax.secondary_xaxis("top", functions=(lambda N: N / partners_of(1.0) / 1e4, lambda a: a * 1e4 * partners_of(1.0)))
    top.set_xlabel("atoms in a cloud of the molasses (10⁴)", fontsize=style.TICK_PT)
    top.tick_params(labelsize=style.TICK_PT)
    fig.legend(*ax.get_legend_handles_labels(), loc="upper center", ncol=2, frameon=False, fontsize=style.TEXT_MIN_PT, columnspacing=1.0)
    figures.save(fig, IMAGES, "fig6_shared", path("shared", "together"))


# <n> measured in one group with its error, or None where the paper gives none, the place of the atoms and the year, and the side of the marker on which this label stands
MEASURED = {"Raman": ((0.25, None, "fiber, 2020", "right"), (0.22, None, "2021", "left"), (0.06, 0.04, "2023", "above")), "EIT": ((0.07, 0.04, "2021", "below"), (0.17, 0.04, "2025", "below"))}


def of_the_model(d):
    """{method: (<n>, lowest, highest)} of the model for the published experiments, read as they read it: from the areas of the sidebands after the cooling in the fiber, for pulses at the axial frequency and
    over all their detunings, and for the lattice of three dimensions from the atoms above the ground level, with a thermal distribution in each site"""
    out = {}
    if "published" in d and "spectra" in d["published"]:
        s = d["published"]["spectra"]
        n = {a["delta_kHz"]: RC.read_sidebands(s["kHz"], a["share"]) for a in s["after"]}
        out["Raman"] = (n[max(n)], min(n.values()), max(n.values()))
    if "experiments" in d:
        q = min(d["experiments"]["cases"]["six"]["rows"], key=lambda r: r["n"][2])
        above = np.mean([m / (1 + m) for m in q["sites"]])
        n = above / (1 - above)
        out["EIT"] = (n, n * (1 - q["sem"][2] / q["n"][2]), n * (1 + q["sem"][2] / q["n"][2]))
    return out


def answers_figure(d):
    """<n> of both methods for one atom in each site in exact light, in laboratories with errors, with the partners of a cloud of 1e4 atoms, and for the published experiments, computed and measured"""
    fig, ax = style.figure("two", 7.4)
    fig.subplots_adjust(left=0.235, right=0.985, bottom=0.14, top=0.89)
    e = d["errors"]["sizes"]["1"]["n"]
    first = {"end": d["pulses"]["87"]["end"][0], "m = 0": d["pulses"]["87"]["m = 0"][0], **{n: next(r for case, r in d["free"]["87"].items() if case.startswith(n))[0] for n in ("D2 clock", "D2 stretched")}}
    case = {"end": "end", "m = 0": "m = 0", "D2 clock": "D2 clock 2", "D2 stretched": "D2 stretched"}
    place = {"end": -0.27, "m = 0": -0.09, "D2 stretched": 0.09, "D2 clock": 0.27}
    for n, dy in place.items():
        look = LOOK[n]
        ax.errorbar([first[n]["n_window"]], [dy], xerr=[first[n]["sem_window"]], ls="none", ms=5, elinewidth=1.0, label=SAID[n], **look)
        low, mid, high = np.quantile([v for v in e[case[n]] if v is not None], (0.16, 0.5, 0.84))
        ax.plot([low, high], [1 + dy] * 2, color=look["color"], lw=1.8)
        ax.plot([mid], [1 + dy], ls="none", ms=5, **look)
        r = d["together"][case[n]][0]
        ax.errorbar([r["n_window"]], [2 + dy], xerr=[r["sem_window"]], ls="none", ms=5, elinewidth=1.0, **look)
    colors = {"Raman": (WINE, "o", -0.15), "EIT": (LOOK["D2 clock"]["color"], "s", 0.15)}
    for method, (n, low, high) in of_the_model(d).items():
        color, marker, dy = colors[method]
        ax.plot([low, high], [3 + dy] * 2, color=color, lw=1.8)
        ax.plot([n], [3 + dy], ls="none", marker=marker, ms=5, color=color)
    for method, values in MEASURED.items():
        color, marker, dy = colors[method]
        for n, s, said, side in values:
            ax.errorbar([n], [4 + dy], xerr=None if s is None else [s], ls="none", marker=marker, ms=5, mfc="white", mew=1.1, color=color, elinewidth=1.0)
            x, y, ha, va = {"right": (1.09, 0.0, "left", "center"), "left": (1 / 1.09, 0.0, "right", "center"), "above": (1.0, -0.13, "center", "bottom"), "below": (1.0, 0.13, "center", "top")}[side]
            ax.text(n * x, 4 + dy + y, said, ha=ha, va=va, fontsize=style.TEXT_MIN_PT, color=color)
    names = ("one atom in a site,\nexact light", "errors of 5 percent\nand 10 mG", "cloud of 10⁴ atoms,\ncollisions in a site", "published experiments,\ncomputed", "published experiments,\nmeasured")
    for i, text in enumerate(names):
        ax.text(-0.02, i, text, transform=ax.get_yaxis_transform(), ha="right", va="center", fontsize=style.TICK_PT, linespacing=1.1)
        if i:
            ax.axhline(i - 0.5, color=style.LIGHT, lw=0.5 if i != 3 else 1.1, zorder=0)
    ax.set(xscale="log", xlim=(2.5e-4, 1.0), ylim=(4.62, -0.5), yticks=[], xlabel="⟨n⟩")
    ax.spines["left"].set_visible(False)
    fig.legend(*ax.get_legend_handles_labels(), loc="upper center", ncol=4, frameon=False, fontsize=style.TEXT_MIN_PT, columnspacing=1.2)
    figures.save(fig, IMAGES, "fig1_answers", path("pulses", "free", "errors", "together", "published", "experiments"))


def experiments_figure(d):
    """the model of EIT cooling with the light of two published experiments: (a) <n> against the time for the lattice of three dimensions and (b) the share of the sites whose atoms end below <n>, for both"""
    q = d["experiments"]
    fig, (ax, bx) = style.figure("two", 6.3, ncols=2)
    fig.subplots_adjust(left=0.08, right=0.985, bottom=0.165, top=0.85, wspace=0.24)
    six = q["cases"]["six"]
    best = min(six["rows"], key=lambda r: r["n"][2])["rabi_MHz"]
    colors = (style.OKABE_ITO["sky_blue"], style.OKABE_ITO["blue"], style.OKABE_ITO["bluish_green"], style.OKABE_ITO["vermilion"])
    rows = [r for r in six["rows"] if 0.6 * best < r["rabi_MHz"] < 1.7 * best]
    for r, color, marker in zip(rows, colors, "vosD"):
        ax.errorbar(six["ms"] * np.array(q["fractions"]), r["n"], r["sem"], color=color, marker=marker, ms=3.8, lw=style.DATA_PT, elinewidth=0.8, label="%.0f MHz" % r["rabi_MHz"])
    ax.errorbar([six["ms"]], [six["measured"][0]], [six["measured"][1]], ls="none", marker="*", ms=9, color=style.INK, elinewidth=1.0, label="measured", zorder=5)
    decimals = (0.1, 0.2, 0.5, 1.0, 2.0)
    ax.set(yscale="log", ylim=(0.08, 3), xlim=(0, 5.4), xlabel="cooling time (ms)", ylabel="⟨n⟩")
    ax.set_yticks(decimals, ["%g" % v for v in decimals])
    ax.yaxis.set_minor_formatter(style.plt.NullFormatter())
    ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=5, frameon=False, fontsize=style.TEXT_MIN_PT, columnspacing=0.9, handletextpad=0.5)
    for kind, color, ls, said in (("six", style.OKABE_ITO["blue"], "-", "three dimensions, 2 ms"), ("plane", style.OKABE_ITO["orange"], style.DASHED, "plane, 3.5 ms")):
        c = q["cases"][kind]
        s = np.sort(min(c["rows"], key=lambda r: r["n"][2])["sites"])
        bx.step(np.maximum(s, 0.011), 100 * (np.arange(len(s)) + 1) / len(s), where="post", color=color, ls=ls, lw=style.DATA_PT, label=said)
        m, e = c["measured"]
        bx.axvspan(m - e, m + e, color=color, alpha=0.18, lw=0)
        bx.axvline(m, color=color, lw=0.9)
    bx.set(xscale="log", xlim=(0.01, 5), ylim=(0, 100), xlabel="⟨n⟩ of a site", ylabel="sites below ⟨n⟩ (percent)")
    bx.set_xticks((0.01, 0.1, 1), ["0.01", "0.1", "1"])
    bx.legend(loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=2, frameon=False, fontsize=style.TEXT_MIN_PT, columnspacing=1.2)
    for a, letter in ((ax, "a"), (bx, "b")):
        style.panel(a, letter, x=-0.05, y=1.09)
    figures.save(fig, IMAGES, "figv1_experiments", path("experiments"))


# the numbers of the pages -------------------------------------------------------------------------------------------------------------------------
KEY = {"end": "end", "m = 0": "zero", "D2 clock": "clock", "D2 stretched": "stretched"}


def page_values(d):
    """n_SCHEME_START of pure light and a steady field, with _20 and _10 (dB) and _mG10 to _mG100 from 200/30 uK, the time (ms) at which <n> falls below 0.1, and the ranges of the lowest values of both families"""
    v = {}
    if not ("map" in d and "light" in d):
        return v
    t = table(d)
    for n, k in KEY.items():
        for s in STARTS:
            r = t[n].get((s, None, 0.0))
            if r:
                v["n_%s_%s" % (k, s)] = two(r["n_window"])
                x, y = 1e-3 * np.array(r["times_us"]), np.log(np.maximum(r["n_t"], 1e-6))
                under = np.nonzero(y < np.log(0.1))[0]
                if len(under) and under[0]:
                    i = under[0]
                    v["ms_%s_%s" % (k, s)] = "%.1f" % float(np.interp(np.log(0.1), [y[i], y[i - 1]], [x[i], x[i - 1]]))
        for tag, c in [("20", ("default", 20.0, 0.0)), ("10", ("default", 10.0, 0.0))] + [("mG%g" % m, ("default", None, m)) for m in SCATTERS[1:]]:
            if c in t[n]:
                v["n_%s_%s" % (k, tag)] = two(t[n][c]["n_window"])
    lows = {f: [best_of(t, names, (s, dB, mG))[1]["n_window"] for s in STARTS for dB in PURITIES for mG in SCATTERS if any((s, dB, mG) in t[n] for n in names)] for f, names in FAMILIES}
    ratio = np.array(lows["EIT cooling"]) / np.array(lows["Raman pulses"])
    still = [r["n_window"] for r in t["m = 0"].values()]
    v.update(zero_low=two(min(still)), zero_high=two(max(still)), pulses_low=two(min(lows["Raman pulses"])), pulses_high=two(max(lows["Raman pulses"])), eit_low=two(min(lows["EIT cooling"])), eit_high=two(max(lows["EIT cooling"])), ratio_low="%.1f" % ratio.min(), ratio_high="%.0f" % ratio.max(),
             conditions="%d" % len(ratio))
    ratio = [r["n_window"] / r["estimate"] for rows in list(d["map"].values()) + list(d["light"].values()) for r in rows]
    v.update(ratio_mid="%.1f" % np.median(ratio), ratio_first="%.1f" % np.quantile(ratio, 0.1), ratio_last="%.1f" % np.quantile(ratio, 0.9))
    if "noise" in d:
        for kind, few, many in (("depth", -115.0, -105.0), ("phase", -130.0, -120.0)):          # the rise of <n> by the noise: the largest one at the lower level, and two schemes at the higher one
            rise = {n: np.array(q["n"]) - q["n"][0] for n, q in d["noise"][kind].items()}
            at = lambda dB: next(iter(d["noise"][kind].values()))["noise_dB"].index(dB)
            v.update({kind + "_few": two(max(q[at(few)] for q in rise.values())), kind + "_end": two(rise["end"][at(many)]), kind + "_clock": two(next(q for n, q in rise.items() if n.startswith("D2 clock"))[at(many)])})
    if "removal" in d and "collisions" in d:                      # quanta that the light takes away in a millisecond from an atom in n = 5 and n = 1, and what a collision leaves
        q, P = d["removal"], np.array(d["removal"]["collision"])
        k5, k1, n = q["started"].index(5), q["started"].index(1), np.arange(len(P))
        for name, key in (("end", "end"), ("stretched", "stretched"), ("clock", "clock")):
            v.update({"fifth_" + key: "%.0f" % (12.5 / q["quanta_ms"][name][k5]), "first_" + key: "%.0f" % (1 / q["quanta_ms"][name][k1])})
        s = {k: np.atleast_1d(a) for k, a in d["collisions"].items()}
        often = s["amplitude"][0]                                 # the collisions of an atom of the clouds with one partner in a millisecond

        def cost(name, levels):
            """the quanta times milliseconds that a collision costs among the levels kept, with the speed of the last interval above the highest level computed"""
            s, a, m = np.r_[0, q["started"]], np.r_[0, q["quanta_ms"][name]], n[:levels]
            above = a[-1] + (m ** 2 - s[-1] ** 2) * (a[-1] - a[-2]) / (s[-1] ** 2 - s[-2] ** 2)
            return float(P[:levels] @ np.where(m > s[-1], above, np.interp(m, s, a)) / P[:levels].sum())
        for name in ("end", "stretched", "clock"):
            v.update({"cost_" + name: "%.1f" % cost(name, 24), "sum_" + name: two(often * cost(name, 24)), "all_levels_" + name: two(often * cost(name, 40))})
        v.update(collisions_s="%.1f" % (1e3 * often), between_ms="%.0f" % float("%.2g" % (1 / often)), collision_mean="%.0f" % (P @ n), more_levels="%.0f" % (100 * (cost("end", 40) / cost("end", 24) - 1)), less_often="%.2f" % (often / s["equation"][0]), counted_s="%.1f" % (1e3 * q["per_ms"]))
        order = ("equation", "places", "velocities", "amplitude", "partners")
        v.update({"less_" + b: "%.0f" % (100 * (1 - s[b][0] / s[a][0])) for a, b in zip(order, order[1:])}, less_heat="%.0f" % (100 * (1 - s["partners"][1] / s["amplitude"][1])))
        v.update(collision_cold="%.0f" % (100 * P[0]), collision_hard="%.0f" % (100 * P[5:].sum()), hard_quanta="%.0f" % (100 * (P[5:] @ n[5:]) / (P @ n)), radial_quanta="%.0f" % (config.STARTS["default"][0] * C.KHZ_PER_UK / trap.axial_frequency_kHz()))
    if "shared" in d:
        v.update(levels_24=pages.pm(*(d["shared"]["end"][0][k] for k in ("n_window", "sem_window"))), levels_16=pages.pm(*(t["end"]["default", None, 0.0][k] for k in ("n_window", "sem_window"))))
        each = partners_of(1e4)
        v["cold_one"] = "%.1f" % (100 * next(r["P0"] for r in d["shared"]["end"] if r["partners"] == 1))
        lines = {LABORATORY[n][0]: slope(rows) for n, rows in d["shared"].items()}
        v.update(partners="%.1f" % each, **{"per_partner_" + k: two(b) for k, (a, b) in lines.items()}, **{"kept_" + k: two(a + b * each) for k, (a, b) in lines.items()})
        v.update(alone_ratio="%.0f" % (lines["stretched"][0] / lines["end"][0]))
    if "levels" in d:                                             # the hot cloud of EIT cooling with more axial levels
        v["hot_levels"] = pages.pm(d["levels"]["24"]["n_window"], d["levels"]["24"]["sem_window"])
    if "own" in d:                                                # the stretched pair with the EOM in 50 G
        q = {r["extinction_dB"]: r["n_window"] for r in d["own"]["pairs"]["D2 stretched"]}
        v.update(own_pair_pure=two(q[None]), own_pair_10=two(q[10.0]))
    if "together" in d:                                           # the settings searched for the partners: shared_ with those of a cloud of 1e4 atoms, five_ with five, and there_ the estimate of one atom in the first light
        q = {LABORATORY[n][0]: rows for n, rows in d["together"].items()}
        for k, rows in q.items():
            v.update({"shared_" + k: two(rows[0]["n_window"]), "five_" + k: two(rows[1]["n_window"]), "there_" + k: two(rows[0]["estimate_alone"])})
        v["shared_ratio"] = "%.1f" % (q["stretched"][0]["n_window"] / q["end"][0]["n_window"])
        x, y = np.array(q["end"][0]["x"]), np.array(d["pulses"]["87"]["end"][0]["x"])
        v.update(pump_more="%.0f" % 10 ** (2 * np.mean(x[4:6] - y[4:6])), pulse_shared="%.0f" % x[1], pulse_alone="%.0f" % y[1])
        probe = lambda s: 10 ** (s[0] + 2 * s[1]) * (301.0 + s[2])          # the power of the probe but for a constant: the detuning, the ratio of the two Rabi frequencies and the light shift of the control
        v["probe_more"] = "%.1f" % (probe(q["stretched"][0]["x"]) / probe(next(r for case, r in d["free"]["87"].items() if case.startswith("D2 stretched"))[0]["x"]))
    tried = of_the_model(d)
    if "EIT" in tried:
        v.update(tried_six="%.2f" % tried["EIT"][0], tried_six_sem="%.2f" % (tried["EIT"][2] - tried["EIT"][0]))
        for kind, c in d["experiments"]["cases"].items():           # of each experiment at its best power: <n> at the end and 2.5 times later, and the sites at a tenth and at nine tenths
            best, kind = min(c["rows"], key=lambda r: r["n"][2]), kind.replace(" ", "")
            v.update({"try_%s" % kind: "%.2f ± %.2f" % (best["n"][2], best["sem"][2]), "try_%s_later" % kind: "%.2f ± %.2f" % (best["n"][3], best["sem"][3]), "try_%s_MHz" % kind: "%.0f" % best["rabi_MHz"],
                      "try_%s_low" % kind: two(np.quantile(best["sites"], 0.1)), "try_%s_high" % kind: two(np.quantile(best["sites"], 0.9)), "try_%s_cold" % kind: two(np.mean(best["sites"][:len(best["sites"]) // 2]))})
        v["try_sites"], v["try_runs"] = "%d" % d["experiments"]["sites"], "%d" % d["experiments"]["runs"]
    if "Raman" in tried:
        v.update(tried_fiber="%.2f" % tried["Raman"][0], tried_fiber_low="%.2f" % tried["Raman"][1], tried_fiber_high="%.2f" % tried["Raman"][2])
    for r in d.get("after", {}).get("rows", []):
        k = "%s_%g" % ("free" if r["case"] == "free tones" else "eom", 1e-3 * r["eit_us"])
        v.update({"after0_" + k: two(r["n"][0]), "after02_" + k: two(r["n"][r["times_us"].index(200.0)]), "after1_" + k: two(r["n"][r["times_us"].index(1000.0)]), "after2_" + k: two(r["n"][-1])})
    if "errors" in d:
        v["laboratories"] = "%d" % len(d["errors"]["sizes"]["1"]["draws"])
        middle = lambda name: np.median([x for x in d["errors"]["sizes"]["1"]["n"][name] if x is not None])
        v["errors_ratio"] = "%.1f" % (middle("D2 stretched") / middle("end"))
    for size, r in d.get("errors", {}).get("sizes", {}).items():    # all_SCHEME_SIZE, the median over the laboratories, with _low and _high for 68 percent
        for name, values in r["n"].items():
            u = np.array([x for x in values if x is not None])
            k = "all_%s_%s" % (LABORATORY[name][0], size)
            v.update({k: two(np.median(u)), k + "_low": two(np.quantile(u, 0.16)), k + "_high": two(np.quantile(u, 0.84))})
    for name, where in (("degenerate", ("pulses", "87", "degenerate")), ("heavy", ("pulses", "85", "end")), ("probes", ("channels", "87", "D1 F'2 second"))):
        for c, (m, _) in values_of(d, where).items():
            v["n_%s_%s" % (name, c.replace(" ", ""))] = two(m)
    v.update({"n_d1stretched_%g" % r["extinction_dB"]: two(r["n_window"]) for r in d["free"]["87"]["D1 stretched"] if r["extinction_dB"]})
    return v


def page_content():
    d = load()
    values = page_values(d)
    contents = lambda page: pages.contents_block(os.path.join(HERE, page))
    return pages.restrict(HERE, {"README.md": (dict(nav=pages.nav_block(HERE, "README.md")), values), "APPENDIX.md": (dict(nav=pages.nav_block(HERE, "APPENDIX.md"), contents=contents("APPENDIX.md")), values),
                                 "VALIDATION.md": (dict(nav=pages.nav_block(HERE, "VALIDATION.md"), contents=contents("VALIDATION.md")), values)})


FIGURES = {"regions": (regions_figure, ("map", "light")), "schemes": (schemes_figure, ("free", "pulses")), "time": (time_figure, ("map", "light")), "after": (after_figure, ("after", "light")), "errors": (errors_figure, ("errors",)),
           "shared": (shared_figure, ("shared", "together")), "answers": (answers_figure, ("together", "errors", "pulses", "free", "published", "experiments")), "experiments": (experiments_figure, ("experiments",))}

if __name__ == "__main__":
    d = load()
    for name, (draw, needs) in FIGURES.items():
        if (not sys.argv[1:] or name in sys.argv[1:]) and all(k in d for k in needs):
            draw(d)
    if not sys.argv[1:]:
        pages.sync_all(HERE, page_content())
