"""The figures of chapter 37 and the generated parts of its pages, all from the files in results/ that run.py writes and from those of chapters 32, 34 and 36:

    python plots.py

Fig. 37.1 (images/fig1_against.png): the lowest <n> of EIT cooling and of the pulses in the same conditions of the apparatus, for three sources of light, from chapter 24.
Fig. 37.2 (images/fig2_methods.png): <n> of the Raman pulses and of EIT cooling against the scatter of the field, in pure light and at two extinction ratios.
Fig. 37.3 (images/fig3_schemes.png): every scheme of both isotopes under three conditions, and what each adds to the laboratory.
Fig. 37.4 (images/fig4_time.png): <n> against the time for four schemes from the three starts.
Fig. 37.5 (images/fig5_errors.png): the four schemes in laboratories with errors of every kind at once.
Fig. 37.6 (images/fig6_shared.png): the four schemes with several atoms in a site.
Fig. A37.1 (images/figa1_after.png): Raman pulses that follow EIT cooling.
Fig. V37.1 (images/figv1_crossed.png): the two leading schemes with five partners, for two numbers of axial levels and two distributions of the partners' velocities.
Fig. V37.2 (images/figv2_experiments.png): the model of EIT cooling with the light of two published experiments.
Fig. V37.3 (images/figv3_tweezer.png): the same for one atom in an optical tweezer.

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
import config                                                      # noqa: E402
from core import constants as C, curves, figures, lattice_eit as LE, optimize as O, overview, pages, raman_cooling as RC, style, trap          # noqa: E402

CHAPTER, ROOT = 37, os.path.dirname(HERE)
IMAGES, RESULTS = os.path.join(HERE, "images"), os.path.join(HERE, "results")
two = pages.plain
minus = lambda text: text.replace("-", "−")
FILES = ("one_laser", "light", "map", "after", "noise", "errors", "errors_d1", "shared", "together", "removal", "collisions", "experiments", "steady", "crossed", "longer", "longer_own", "vapor", "tweezer", "released", "stray")
OTHERS = {"free": ("32_free_tones", "clouds.json"), "channels": ("34_cooling_channels", "clouds.json"), "channel_conditions": ("34_cooling_channels", "conditions.json"), "pulses": ("36_raman_cooling", "pairs.json"),
          "published": ("36_raman_cooling", "published.json"), "levels": ("32_free_tones", "levels.json")}
STARTS, PURITIES, SCATTERS = ("colder", "default", "hotter"), (None, 20.0, 10.0), (0.0, 10.0, 20.0, 50.0, 100.0)
WINE, INDIGO = "#882255", "#332288"
LOOK = {"end": dict(color=WINE, marker="^"), "m = 0": dict(color=INDIGO, marker="v"), "D2 clock": dict(color=style.OKABE_ITO["blue"], marker="s"), "D2 stretched": dict(color=style.OKABE_ITO["vermilion"], marker="o")}
SAID = {"end": "pulses on |1,−1⟩", "m = 0": "pulses on |1,0⟩", "D2 clock": "EIT, clock pair", "D2 stretched": "EIT, stretched pair"}
ONE_LASER = dict(color=style.OKABE_ITO["vermilion"], marker="o", mfc="white", ls=(0, (2.2, 1.2)))          # the stretched pair in the light of one laser with an EOM, which in impure light ends below that of four free tones
FAMILIES = (("Raman pulses", ("end", "m = 0")), ("EIT cooling", ("D2 clock", "D2 stretched")))
STEADY = ("m = 0", "D2 clock")                                     # the schemes that a scatter of 100 mG leaves as they are


def load():
    d = {n: O.load(RESULTS, n + ".json") for n in FILES if os.path.exists(os.path.join(RESULTS, n + ".json"))}
    for name, (chapter, file) in OTHERS.items():
        if os.path.exists(os.path.join(ROOT, chapter, "results", file)):
            d[name] = O.load(os.path.join(ROOT, chapter, "results"), file)
    d["methods"] = overview.both_methods(os.path.dirname(ROOT))      # the same conditions for both methods, with every setting optimized
    common, shared = overview.alike(os.path.dirname(ROOT)), overview.occupied(os.path.dirname(ROOT))          # the common search of chapter 14, which replaces a row of the same scheme where its estimate is lower
    for case, rows in [q for n in ("free", "light") if n in d for q in (d[n]["87"] if n == "free" else d[n]).items()]:
        name = "%s, AOMs" % " ".join(case.split()[:2])
        if not case.endswith("1"):                                 # the pair through F' = 1 is not in that search
            rows[:] = [overview.better(r, common.get(name, {}).get(r["extinction_dB"])) if r["start"] == "default" and (not r["scatter_mG"]) else r for r in rows]
    for case, rows in d.get("together", {}).items():
        if case.startswith("D2"):
            rows[:] = [overview.better(r, shared.get("%s, AOMs" % " ".join(case.split()[:2]), {}).get(r["partners"])) for r in rows]
    return d


def path(*names):
    return [os.path.join(ROOT, *(OTHERS[n][0], "results", OTHERS[n][1])) if n in OTHERS else os.path.join(RESULTS, n + ".json") for n in names]


def table(d):
    """{scheme: {(start, extinction ratio, scatter of the field): its row}}, with every scatter for the schemes that do not feel it"""
    key = lambda r: (r["start"], r["extinction_dB"], r["scatter_mG"])
    out = {n: {key(r): r for r in rows} for n, rows in d["map"].items()}
    for case, rows in d["light"].items():
        out["D2 stretched" if "stretched" in case else "D2 clock"] = {key(r): r for r in rows}
    for n in STEADY:                                               # a row of its own where a scatter was computed, and that of the steady field for the others
        out[n] = {**{(s, dB, mG): out[n][s, dB, 0.0] for s in STARTS for dB in PURITIES for mG in SCATTERS if (s, dB, 0.0) in out[n]}, **out[n]}
    return out


def best_of(t, names, condition):
    """the schemes of the lowest <n> under a condition: the lowest one first, and with it the others that lie within a factor of 1.5 or within twice the error of the difference"""
    rows = sorted(((t[n][condition], n) for n in names if condition in t[n]), key=lambda q: q[0]["n_window"])
    low = rows[0][0]
    alike = lambda r: r["n_window"] < 1.5 * low["n_window"] or r["n_window"] - low["n_window"] < 2 * np.hypot(r["sem_window"], low["sem_window"])
    return [n for r, n in rows if alike(r)], low


def rising(x, y, e):
    """a smooth curve of <n> against the scatter of the field, even in the scatter. A scatter can only raise <n>, so that neighbors that fall share their weighted mean"""
    if len(x) < 3:
        return np.array(x, float), np.array(y, float)
    groups = []                                                    # [mean, weight, number of points]
    for a, w in zip(y, 1 / np.maximum(e, 0.02 * np.asarray(y)) ** 2):
        groups.append([a, w, 1])
        while len(groups) > 1 and groups[-2][0] > groups[-1][0]:
            (a, w, n), (b, v, m) = groups.pop(-2), groups.pop(-1)
            groups.append([(w * a + v * b) / (w + v), w + v, n + m])
    flat = np.concatenate([[a] * n for a, _, n in groups])
    u, v = curves.through(np.r_[-np.asarray(x)[:0:-1], x], np.r_[flat[:0:-1], flat], ylog=True, count=601)
    return u[u >= 0], v[u >= 0]


def one_laser(d, dB):
    """[(scatter of the field in mG, <n>, its error)] of the stretched pair of the D2 line in the light of one laser with an EOM, with its settings optimized for each point: in the steady field from chapter 14"""
    r = overview.alike(os.path.dirname(ROOT))["D2 stretched, EOM"][dB]
    return [(0.0, r["n_window"], r["sem_window"])] + sorted((r["scatter_mG"], r["n_window"], r["sem_window"]) for r in d.get("one_laser", dict(rows=[]))["rows"] if r["extinction_dB"] == dB and r["scatter_mG"] >= 10)


def draw_one_laser(ax, d, dB):
    x, y, e = np.array(one_laser(d, dB)).T
    ax.plot(*rising(x, y, e), color=ONE_LASER["color"], ls=ONE_LASER["ls"], lw=1.2, gid=curves.AS_COMPUTED, zorder=3)
    ax.errorbar(x, y, yerr=e, color=ONE_LASER["color"], marker=ONE_LASER["marker"], mfc="white", ls="none", ms=4.0, mew=0.9, elinewidth=0.8, zorder=5)


def methods_figure(d):
    """<n> of the Raman pulses and of EIT cooling against the scatter of the field, in pure light and at two extinction ratios, from 200/30 uK, with the range of the three starts"""
    t = table(d)
    fig, axs = style.figure("two", 7.2, ncols=3, sharey=True)
    fig.subplots_adjust(left=0.075, right=0.99, bottom=0.16, top=0.80, wspace=0.07)
    for ax, dB, letter in zip(axs, PURITIES, "abc"):
        for rows, look in [(t[n], LOOK[n]) for n in LOOK]:
            x = np.array([mG for mG in SCATTERS if ("default", dB, mG) in rows])
            y, e = (np.array([rows["default", dB, mG][k] for mG in x]) for k in ("n_window", "sem_window"))
            if len(x) > 2:
                ax.plot(*rising(x, y, e), color=look["color"], ls=look.get("ls", "-"), lw=1.6, gid=curves.AS_COMPUTED, zorder=3)
            of = np.array([[rows[s, dB, mG]["n_window"] for s in STARTS] for mG in x])          # the lowest and the highest of the three starts
            (u, low), (_, high) = (rising(x, q, 0.1 * q) for q in (of.min(1), of.max(1)))
            ax.fill_between(u, low, high, color=look["color"], alpha=0.16, lw=0, zorder=1)
            own = np.array([rows["default", dB, mG]["scatter_mG"] == mG for mG in x])                                # a cloud of its own, and not that of the steady field
            ax.errorbar(x[own], y[own], yerr=[np.minimum(e, 0.6 * y)[own], e[own]], color=look["color"], marker=look["marker"], mfc=look.get("mfc", look["color"]), ls="none", ms=4.0, mew=0.9, elinewidth=0.8, zorder=4)
        if dB is not None:
            draw_one_laser(ax, d, dB)
        ax.set(yscale="log", xlim=(-3, 103), ylim=(2.5e-4, 0.6), xlabel="scatter of the field (mG rms)", title="pure light" if dB is None else "extinction ratio %g dB" % dB)
        ax.title.set_fontsize(style.TICK_PT)
        style.panel(ax, letter, x=0.0, y=1.02)
    axs[0].set_ylabel("⟨n⟩ from 7 to 10 ms")
    looks = list(LOOK.items()) + [("one laser", ONE_LASER)]
    fig.legend([style.plt.Line2D([], [], color=q["color"], ls=q.get("ls", "-"), marker=q["marker"], mfc=q.get("mfc", q["color"]), ms=4.4, lw=1.5) for _, q in looks], [dict(SAID, **{"one laser": "EIT, stretched pair, one laser"})[n] for n, _ in looks],
               loc="upper center", ncol=3, frameon=False, fontsize=style.TICK_PT, columnspacing=1.3, handletextpad=0.5)
    figures.save(fig, IMAGES, "fig2_methods", path("map", "light", "pulses", "one_laser"))


CONDITIONS = {"pure": ("default", None, 0.0), "20 dB": ("default", 20.0, 0.0), "20 mG": ("default", None, 20.0)}
SHOWN = {"pure": ("pure light, steady field", style.OKABE_ITO["blue"], "o"), "20 dB": ("extinction ratio 20 dB", style.OKABE_ITO["orange"], "D"), "20 mG": ("field scatters by 20 mG", style.OKABE_ITO["bluish_green"], "^")}
ADDED = ("AOM for\neach tone", "laser at\n795 nm", "laser far\nfrom D2", "pulses\ntimed", "field\nheld to")
# scheme: its label, what it adds to the laboratory (True or False for the first four columns) and the field that it tolerates, which chapter 14 computes for its configurations (borne)
ROWS = (("Raman pulses", None), ("|1,−1⟩ → |2,−1⟩", ("pulses", "87", "end"), (0, 0, 1, 1), "20 mG"), ("|1,0⟩ → |2,0⟩", ("pulses", "87", "m = 0"), (0, 0, 1, 1), "1 G"), ("⁸⁵Rb, |2,−2⟩ → |3,−2⟩", ("pulses", "85", "end"), (0, 0, 1, 1), "20 mG"),
        ("EIT cooling, free tones", None), ("D2 line, stretched pair", ("free", "87", "D2 stretched"), (1, 0, 0, 0), "10 mG"), ("D2 line, clock pair", ("free", "87", "D2 clock"), (1, 0, 0, 0), "0.3 G"),
        ("D1 line, two probes", ("channels", "87", "D1 F'2 second"), (1, 1, 0, 0), "10 mG"), ("D1 line, stretched pair, shifting tone", ("vapor", "87", "D1 stretched"), (1, 1, 0, 0), "2 mG"),
        ("D1 line, clock pair, shifting tone", ("toned",), (1, 1, 0, 0), "0.2 G"), ("D1 line, stretched pair, circular lattice", ("circled", "AOMs"), (1, 1, 0, 0), "5 mG"),
        ("⁸⁵Rb, D2 line, stretched pair", ("vapor", "85", "D2 stretched"), (1, 0, 0, 0), "10 mG"), ("⁸⁵Rb, D1 line, stretched pair, shifting tone", ("vapor", "85", "D1 stretched"), (1, 1, 0, 0), "4 mG"),
        ("EIT cooling, one laser with an EOM", None), ("D2 line, stretched pair, 50 G", ("alike", "D2 stretched, EOM"), (0, 0, 0, 0), "10 mG"), ("D2 line, clock pair, design to build now", ("alike", "D2 clock, EOM"), (0, 0, 0, 0), "1 G"),
        ("D1 line, stretched pair, circular lattice", ("circled", "EOM"), (0, 1, 0, 0), "7 mG"))


LATER = {"toned": ("34_cooling_channels", "toned.json"), "toned_field": ("34_cooling_channels", "toned_field.json"), "circled": ("39_circular_lattice", "stretched.json")}          # results of other chapters, once they exist


def later(name):
    f = os.path.join(ROOT, LATER[name][0], "results", LATER[name][1])
    return O.load(os.path.dirname(f), LATER[name][1]) if os.path.exists(f) else None


def values_of(d, where):
    """{condition of CONDITIONS: (<n>, its error)} of a scheme of ROWS"""
    key = lambda r: (r.get("start", "default"), r["extinction_dB"], r["scatter_mG"])
    pick = lambda rows, flat=False: {n: (q["n_window"], q["sem_window"]) for n, c in CONDITIONS.items() for q in ({key(r): r for r in rows}.get(c) or ({key(r): r for r in rows}.get(CONDITIONS["pure"]) if flat and n == "20 mG" else None),) if q}
    if where[0] == "alike":                                        # the common search of chapter 14
        rows = overview.alike(os.path.dirname(ROOT)).get(where[1], {})
        return {n: (rows[dB]["n_window"], rows[dB]["sem_window"]) for n, dB in (("pure", None), ("20 dB", 20.0)) if dB in rows}
    if where[0] == "toned":                                        # the light of chapter 34 that shifts the two sublevels
        return pick([r for r in later("toned")["87"]["rows"] if not r["partners"]], True) if later("toned") else {}
    if where[0] == "circled":                                      # the lattice light of chapter 39
        rows = {r["extinction_dB"]: r for r in later("circled")["circular"]["-1"]["D1 stretched, " + where[1]]["rows"] if not r["partners"]} if later("circled") else {}
        return {n: (rows[dB]["n_window"], rows[dB]["sem_window"]) for n, dB in (("pure", None), ("20 dB", 20.0)) if dB in rows}
    if where[0] == "vapor":                                        # both isotopes in the light of AOMs, from chapter 33
        rows = overview.lone_rows(os.path.dirname(ROOT), *where[1:])
        return pick([dict(r, scatter_mG=r.get("scatter_mG") or 0.0) for r in rows])
    if where[0] not in d:
        return {}
    if where[0] == "pulses":
        return pick(d["pulses"].get(where[1], {}).get(where[2], []), where[2] == "m = 0")
    if where[0] == "free":
        return pick(next((r for case, r in d["free"].get(where[1], {}).items() if case.startswith(where[2])), []), "clock" in where[2])
    if where[0] == "channels":
        q = d["channels"][where[1]].get(where[2])
        return dict(pick(d.get("channel_conditions", {}).get(where[1], {}).get(where[2], [])), pure=(q["n_window"], q["sem_window"])) if q else {}
    q = overview.best_configurations(os.path.dirname(ROOT))[where[1]]
    return {"pure": (q["n"], q["sem"]), "20 dB": (q["impure"], 0.0)}


def borne(where, field):
    """the error of the field at which <n> of a scheme rises by half, from chapter 14 where it has the configuration"""
    if where[0] == "vapor":
        steady = overview.borne_with_aoms(os.path.dirname(ROOT))
        return overview.said_field(steady[where[1:]]) if where[1:] in steady else field
    if where[0] in ("toned", "circled"):
        q = later("toned_field")["87"] if where[0] == "toned" and later("toned_field") else later("circled")["circular"]["-1"]["D1 stretched, " + where[1]] if where[0] == "circled" and later("circled") else None
        if q is None:
            return field
        e, n = np.array(q["errors_mG"]), np.maximum.accumulate(q["n"] if "n" in q else q["errors"])
        return overview.said_field(float(np.interp(overview.BORNE_RISE * n[0], n, e)))
    name = {"alike": where[-1], "free": where[-1] + ", AOMs"}.get(where[0]) if "85" not in where else None
    found = overview.borne_mG(os.path.dirname(ROOT))
    return overview.said_field(found[name]) if name in found else field


def schemes_figure(d):
    """(a) <n> of every scheme under three conditions and (b) what each adds to the laboratory"""
    n = sum(1 if len(r) > 2 else 1.15 for r in ROWS)
    tall = 2.4 + 0.62 * n
    fig, (ax, bx) = style.figure("two", tall, ncols=2, gridspec_kw=dict(width_ratios=(1, 1.02)))
    fig.subplots_adjust(left=0.285, right=0.99, bottom=1.25 / tall, top=1 - 1.05 / tall, wspace=0.03)
    y, at = 0.0, np.arange(len(ADDED))
    for r in ROWS:
        if r[1] is None:
            y += 0.15
            ax.text(-0.82, y, r[0], transform=ax.get_yaxis_transform(), ha="left", va="center", fontsize=style.TICK_PT, fontweight="bold")
            y += 1.0
            continue
        name, where, adds, field = r[0], r[1], r[2], borne(r[1], r[3])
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
    figures.save(fig, IMAGES, "fig3_schemes", path(*[n for n in ("free", "channels", "channel_conditions", "pulses") if n in d]) + [os.path.join(os.path.dirname(HERE), "14_polarization", "results", f) for f in ("equal.json", "errors.json")] + [os.path.join(ROOT, *v[:1], "results", v[1]) for v in LATER.values() if os.path.exists(os.path.join(ROOT, v[0], "results", v[1]))])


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
              "D2 clock 2": ("clock", "EIT, clock pair, F′ = 2", LOOK["D2 clock"]), "D2 clock 1": ("other", "EIT, clock pair, F′ = 1", dict(LOOK["D2 clock"], mfc="white")),
              "toned": ("toned", "EIT on D1, shifting tone", dict(color=style.OKABE_ITO["bluish_green"], marker="P")), "circled": ("circled", "EIT on D1, circular lattice", dict(color=style.OKABE_ITO["reddish_purple"], marker="X"))}          # the tag of its values, label and look of a row


def laboratories_of(d):
    """{size of the errors: dict(exact, n)} of every scheme, those of the stage errors_d1 among them"""
    more = d.get("errors_d1", {}).get("sizes", {})
    return {size: dict(r, exact=dict(r["exact"], **more.get(size, {}).get("exact", {})), n=dict(r["n"], **more.get(size, {}).get("n", {}))) for size, r in d["errors"]["sizes"].items()}


def errors_figure(d):
    """<n> of the four schemes in laboratories with errors of every kind, for errors of two sizes"""
    q = laboratories_of(d)
    many = max(len(r["n"]) for r in q.values()) > 5
    fig, axs = style.figure("two", 8.6 if many else 6.8, ncols=len(q), sharey=True, sharex=True)
    fig.subplots_adjust(left=0.19, right=0.985, bottom=0.125 if many else 0.155, top=0.92 if many else 0.90, wspace=0.05)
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
    figures.save(fig, IMAGES, "fig5_errors", path(*[n for n in ("errors", "errors_d1") if n in d]))


LENGTH_MM = 1.1                                                    # the rms length of the cloud that the lattice captures from the molasses (chapters 20 and 23)


def partners_of(atoms):
    """the mean number of partners of an atom in a cloud of this length, Eq. (23.1) over the square root of two"""
    return 0.5e-6 * config.TRAP_WAVELENGTH_NM * atoms / (np.sqrt(2 * np.pi) * LENGTH_MM * np.sqrt(2))


def slope(rows):
    """the straight line of <n> against the number of partners, by least squares with the errors of the clouds: (at zero, per partner)"""
    N, n, s = (np.array([r[k] for r in rows]) for k in ("partners", "n_window", "sem_window"))
    b, a = np.polyfit(N, n, 1, w=1 / np.maximum(s, 0.02 * n))
    return float(a), float(b)


def bent(rows, alone):
    """(b, c) of <n> = alone + b N^c for the settings optimized for each number of partners N. The held settings heat by the same amount for each partner, c = 1, and the optimized ones follow the lower envelope of such lines"""
    x, y = np.log([r["partners"] for r in rows]), np.log([r["n_window"] - alone for r in rows])
    c = float(np.clip(np.polyfit(x, y, 1)[0], 0.0, 1.0))
    return float(np.exp(np.mean(y - c * x))), c


def shared_figure(d):
    """<n> of the four schemes against the number of partners of an atom in its site, with the settings optimized for each number (thick lines) and with those of one atom (thin lines), and the atoms of a cloud of the molasses above"""
    fig, ax = style.figure("one", 7.8)
    fig.subplots_adjust(left=0.17, right=0.97, bottom=0.145, top=0.735)
    ax.set_yscale("log")
    most, alone = max(r["partners"] for rows in d["together"].values() for r in rows), table(d)
    for name in LABORATORY:
        if name in d["shared"]:
            rows, best, (_, label, look), ls = d["shared"][name], d["together"][name], LABORATORY[name], "-" if name in ("end", "m = 0") else style.DASHED
            one, (a, slope_) = dict(alone[name.removesuffix(" 2")]["default", None, 0.0], partners=0.0), slope(rows)
            b, c = bent(best, one["n_window"])
            x = np.linspace(0, 1.05 * most, 300)
            ax.plot(x, one["n_window"] + b * x ** c, color=look["color"], lw=1.6, ls=ls)
            ax.errorbar([r["partners"] for r in [one] + best], [r["n_window"] for r in [one] + best], [r["sem_window"] for r in [one] + best], ls="none", ms=4.6, elinewidth=0.9, **look)
            ax.plot([], [], color=look["color"], lw=1.6, ls=ls, marker=look["marker"], ms=4.6, label=label)
            ax.plot(x[x < 10.5], a + slope_ * x[x < 10.5], color=look["color"], lw=0.7, ls=ls, alpha=0.7)
            ax.plot([r["partners"] for r in rows[1:]], [r["n_window"] for r in rows[1:]], ls="none", ms=2.6, alpha=0.7, **look)
    for atoms in (1e4, 1e5):
        if partners_of(atoms) < 1.05 * most:
            ax.axvline(partners_of(atoms), color=style.MUTED, lw=0.9, ls=style.DOTTED, zorder=0)
    ax.set(ylim=(3e-4, 0.3), xlim=(-0.03 * most, 1.05 * most), xlabel="other atoms in the site of an atom", ylabel="⟨n⟩ from 7 to 10 ms")
    top = ax.secondary_xaxis("top", functions=(lambda N: N / partners_of(1.0) / 1e4, lambda a: a * 1e4 * partners_of(1.0)))
    top.set_xlabel("atoms in a cloud of the molasses (10⁴)", fontsize=style.TICK_PT)
    top.tick_params(labelsize=style.TICK_PT)
    line = style.plt.Line2D
    handles, labels = ax.get_legend_handles_labels()
    fig.legend(handles + [line([], [], color=style.MUTED, lw=1.6), line([], [], color=style.MUTED, lw=0.7, alpha=0.8)], labels + ["light optimized for each number", "light of one atom"], loc="upper center", ncol=2, frameon=False,
               fontsize=style.TEXT_MIN_PT, columnspacing=1.0)
    figures.save(fig, IMAGES, "fig6_shared", path("shared", "together"))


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


# the cases of chapter 24 in which both methods were optimized alike, and the light of each panel with the configurations of EIT cooling and of the pulses that it allows
CASES = (("ideal", "ideal"), ("20 dB", "20 dB"), ("10 dB", "10 dB"), ("LP02 1 percent", "1 percent in LP₀₂"), ("1e4 atoms", "10⁴ atoms"), ("1e5 atoms", "10⁵ atoms"), ("10 mG", "field ±10 mG"), ("all", "all of them"), ("sets", "32 sets"))
SOURCES = (("⁸⁷Rb, the 780 nm laser with AOMs", ("87 D2 clock, AOMs", "87 D2 stretched, AOMs"), ("87 m = 0, near", "87 end, near")), ("⁸⁵Rb, the 780 nm laser with AOMs", ("85 D2 stretched, AOMs",), ("85 end, near",)),
           ("⁸⁷Rb, one EOM or a further laser", (overview.NOW_HIGH, "87 D2 stretched, EOM"), ("87 m = 0, far", "87 end, far")))
PAIR = {"clock": ("s", "EIT, clock pair", style.OKABE_ITO["blue"]), "stretched": ("o", "EIT, stretched pair", style.OKABE_ITO["vermilion"]), "m = 0": ("v", "pulses on |1,0⟩", WINE), "end": ("^", "pulses on |F,−F⟩", WINE)}
pair_of = lambda name: next(k for k in PAIR if k in name)


def lowest(q, names, case):
    """the configuration of names with the lowest <n> in a case, or None"""
    return min((n for n in names if case in q[n]), key=lambda n: q[n][case][0], default=None)


def against_figure(d):
    """the lowest configuration of EIT cooling and of the pulses in the same conditions, one flaw of the apparatus at a time, all of them together and the median over 32 apparatus, for three sources of light"""
    q = d["methods"]
    fig, axes = style.figure("two", 7.8, ncols=3, sharey=True)
    fig.subplots_adjust(left=0.125, right=0.99, bottom=0.205, top=0.925, wspace=0.06)
    for ax, letter, (title, *methods) in zip(axes, "abc", SOURCES):
        for i, (case, _) in enumerate(CASES):
            best = [lowest(q, names, case) for names in methods]
            if None in best:
                continue
            (a, b), colors = (q[n][case][0] for n in best), [PAIR[pair_of(n)][2] for n in best]
            ax.plot([a, b], [i, i], color=colors[0] if a < b else colors[1], lw=1.0, alpha=0.5, zorder=1)
            for n in methods[0]:                                  # the clock pair, which tolerates an error of the field of a few tenths of a gauss, where it is not the lowest
                if "clock" in n and n != best[0] and case in q[n]:
                    ax.plot([q[n][case][0]], [i + 0.15 * (case == "sets")], ls="none", marker=PAIR["clock"][0], ms=4.4, mfc="white", color=PAIR["clock"][2], mew=1.0, zorder=2)
            close = abs(np.log(a / b)) < 0.2                       # two markers that would cover each other stand one above the other
            for n, color, dy in zip(best, colors, (0.15, -0.15)):
                v, e = q[n][case]
                y = i + dy * (case == "sets" or close)
                ax.plot([v - e, v + e] if np.ndim(e) == 0 else e, [y, y], color=color, lw=1.2, zorder=2)
                ax.plot([v], [y], ls="none", marker=PAIR[pair_of(n)][0], ms=5, color=color, zorder=3)
        ax.axhspan(len(CASES) - 2.5, len(CASES) - 0.5, color=style.LIGHT, alpha=0.28, lw=0, zorder=0)
        ax.set(xscale="log", xlim=(3e-4, 0.25), ylim=(len(CASES) - 0.5, -0.5), yticks=[], xlabel="⟨n⟩")
        ax.text(0.09, 1.02, title, transform=ax.transAxes, ha="left", va="bottom", fontsize=style.TICK_PT)
        style.panel(ax, letter, x=0.075, y=1.02)
    for i, (_, said) in enumerate(CASES):
        axes[0].text(-0.03, i, said, transform=axes[0].get_yaxis_transform(), ha="right", va="center", fontsize=style.TICK_PT)
    handles = [style.plt.Line2D([], [], ls="none", marker=m, ms=5, color=color, mfc="white" if said == PAIR["clock"][1] else None, label=said) for m, said, color in PAIR.values()]
    fig.legend(handles=handles, loc="lower center", ncol=4, frameon=False, fontsize=style.TEXT_MIN_PT, columnspacing=1.6)
    figures.save(fig, IMAGES, "fig1_against", [os.path.join(ROOT, "24_tolerances", "results", f) for f in ("single.json", "optimized.json", "pulses.json")])


def in_the_tweezer(q, angle):
    """(<n> at the times, its late mean, the error of this mean) of the atom in the tweezer, as the mean over both modes across its axis, for the angle (degrees) between the probe and one of them"""
    rows = {r["angle_deg"]: r for r in q["rows"] if len(r["levels"]) == 4}
    a, b = rows[angle], rows[90.0 - angle]
    return 0.5 * (np.array(a["n_t"]) + b["n_t"]), 0.5 * (a["n"] + b["n"]), 0.5 * np.hypot(a["sem"], b["sem"]) if a is not b else a["sem"]


def experiments_figure(d):
    """the model of EIT cooling with the light of two published experiments: (a) <n> against the time for the lattice of three dimensions, (b) the share of the sites whose atoms end below <n>, for both, and (c) the momenta of the
    atoms of the plane lattice after its slow release, with the two Gaussians of a fit and the colder part that the paper states"""
    q = d["experiments"]
    fig, (ax, bx, cx) = style.figure("two", 6.3, ncols=3)
    fig.subplots_adjust(left=0.07, right=0.99, bottom=0.165, top=0.80, wspace=0.34)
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
    ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=3, frameon=False, fontsize=style.TEXT_MIN_PT, columnspacing=0.9, handletextpad=0.5)
    for kind, color, ls, said in (("six", style.OKABE_ITO["blue"], "-", "three dimensions, 2 ms"), ("plane", style.OKABE_ITO["orange"], style.DASHED, "plane, 3.5 ms")):
        c = q["cases"][kind]
        s = np.sort(min(c["rows"], key=lambda r: r["n"][2])["sites"])
        bx.step(np.maximum(s, 0.011), 100 * (np.arange(len(s)) + 1) / len(s), where="post", color=color, ls=ls, lw=style.DATA_PT, label=said)
        if kind == "six":                                          # the paper on the plane lattice states the colder part of the velocities alone (c)
            m, e = c["measured"]
            bx.axvspan(m - e, m + e, color=color, alpha=0.18, lw=0)
            bx.axvline(m, color=color, lw=0.9)
    bx.set(xscale="log", xlim=(0.01, 5), ylim=(0, 100), xlabel="⟨n⟩ of a site", ylabel="sites below ⟨n⟩ (percent)")
    bx.set_xticks((0.01, 0.1, 1), ["0.01", "0.1", "1"])
    bx.legend(loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=1, frameon=False, fontsize=style.TEXT_MIN_PT, columnspacing=1.2)
    r = best_release(d)
    edge, colder, P = 0.75, r["colder"], np.array(r["levels"])          # the edge of the first Brillouin zone is Q / 2 = 3 k / 4, along the line of the measurement
    x = np.linspace(-4.5, 4.5, 1801)
    f = np.append(P, 0.0)[np.minimum((np.abs(x) / edge).astype(int), len(P))] / (2 * edge)
    gauss = lambda s, a: a * np.exp(-0.5 * (x / s) ** 2) / (np.sqrt(2 * np.pi) * s)
    cx.fill_between(x, f, color=style.LIGHT, lw=0, label="model, all atoms")
    cx.plot(x, gauss(edge * colder["narrow"], colder["share"]) + gauss(edge * colder["wide"], 1 - colder["share"]), color=style.INK, lw=style.DATA_PT, label="fit of two Gaussians")
    cx.plot(x, gauss(edge * colder["narrow"], colder["share"]), color=style.OKABE_ITO["blue"], lw=style.DATA_PT, ls=style.DASHED, label="its colder part")
    cx.plot(x, gauss(np.sqrt(d["released"]["measured_nK"][0] / d["released"]["recoil_nK"]), colder["share"]), color=style.OKABE_ITO["vermilion"], lw=style.DATA_PT, ls=style.DOTTED, label="measured colder part")
    cx.set(xlim=(-3.2, 3.2), ylim=(0, None), xlabel="momentum (ħk)", ylabel="density of the atoms (1/ħk)")
    cx.legend(loc="lower right", bbox_to_anchor=(1.02, 1.0), ncol=2, frameon=False, fontsize=style.TEXT_MIN_PT, columnspacing=0.7, handlelength=1.3, handletextpad=0.35, borderaxespad=0.2)
    for a, letter in ((ax, "a"), (bx, "b"), (cx, "c")):
        style.panel(a, letter, x=-0.06, y=1.20)
    figures.save(fig, IMAGES, "figv2_experiments", path("experiments", "released"))


def best_release(d):
    """the row of results/released.json in the residual field with the probe held, at the Rabi frequency at which all its atoms have the lowest <n>"""
    return min((r for r in d["released"]["rows"] if (r["field_mG"], r["lowered"]) == (10.0, 1.0)), key=lambda r: r["n"])


def tweezer_figure(d):
    """<n> of one atom in an optical tweezer against the time in the light of a published experiment: the model for two angles of the probe, the measurement and the theory of three levels"""
    from scipy.optimize import curve_fit
    q, x = d["tweezer"], np.linspace(0, 20, 600)
    start, ms, (end, error), (three, three_ms) = q["start_n"], np.array(q["times_ms"]), q["measured"], q["three_levels"]
    fall = lambda t, last, share, one, two: last + (start - last) * (share * np.exp(-t / one) + (1 - share) * np.exp(-t / two))
    fig, ax = style.figure("one", 6.6)
    fig.subplots_adjust(left=0.135, right=0.965, bottom=0.16, top=0.865)
    for angle, marker, ls, color in ((45.0, "D", "-", style.OKABE_ITO["vermilion"]), (20.0, "o", "-.", style.OKABE_ITO["blue"])):
        n, late, _ = in_the_tweezer(q, angle)
        fit, _ = curve_fit(fall, ms, n, p0=(late, 0.8, 0.3, 1.5), sigma=0.15 * n, bounds=([0, 0, 0.05, 0.3], [3, 1, 2, 10]))
        ax.plot(x, fall(x, *fit), color=color, lw=style.DATA_PT, ls=ls, zorder=4)
        ax.plot(ms, n, ls="none", marker=marker, ms=3.4, mfc="white", mew=0.9, color=color, zorder=5)
        ax.plot([], [], color=color, lw=style.DATA_PT, ls=ls, marker=marker, ms=3.4, mfc="white", mew=0.9, label="model, probe at %.0f°" % angle)
    ax.plot(x, end + (start - end) * np.exp(-x / q["fall_ms"]), color=style.INK, lw=1.2, ls=style.DASHED, zorder=3, label="measured")
    ax.errorbar([20], [end], [error], color=style.INK, marker="s", ms=4.4, mfc=style.INK, elinewidth=0.9, zorder=6, clip_on=False)
    ax.plot(x, three + (start - three) * np.exp(-x / three_ms), color=style.MUTED, lw=1.2, ls=style.DOTTED, zorder=2, label="theory of three levels")
    ax.set(yscale="log", xlim=(0, 20.4), ylim=(1e-3, 6), xlabel="cooling time (ms)", ylabel="⟨n⟩")
    ax.set_yticks((0.001, 0.01, 0.1, 1), ["0.001", "0.01", "0.1", "1"])
    ax.set_xticks(range(0, 21, 5))
    fig.legend(loc="upper center", ncol=2, frameon=False, fontsize=style.TEXT_MIN_PT, columnspacing=1.4, handletextpad=0.5, labelspacing=0.3)
    figures.save(fig, IMAGES, "figv3_tweezer", path("tweezer"))


def crossed_figure(d):
    """<n> of the two leading schemes with five partners at fixed settings, for two numbers of axial levels and two distributions of the partners' velocities"""
    rows = {(r["scheme"], r["levels"], r["bound"]): r for r in d["crossed"]["rows"]}
    levels, names = sorted({k[1] for k in rows}), ("end", "D2 stretched")
    fig, ax = style.figure("one", 6.2)
    fig.subplots_adjust(left=0.155, right=0.98, bottom=0.17, top=0.84)
    for name, dx in zip(names, (-0.09, 0.09)):
        n = [rows[name, m, b] for m, b in ((levels[0], False), (levels[1], False), (levels[0], True), (levels[1], True))]
        ax.errorbar(np.arange(4) + dx, [1e3 * r["n_window"] for r in n], [1e3 * r["sem_window"] for r in n], ls="none", ms=5.5, elinewidth=1.0, capsize=2.5, label=SAID[name], **LOOK[name])
    ax.set(xlim=(-0.5, 3.5), xlabel="axial levels of the clouds, velocities of the partners", ylabel="⟨n⟩ (10⁻³)")
    ax.set_ylim(0, None)
    ax.set_xticks(range(4), ["%d\n%s" % (m, b) for b in ("all", "bound") for m in levels])
    ax.legend(loc="lower center", bbox_to_anchor=(0.45, 1.0), ncol=2, frameon=False, fontsize=style.TEXT_MIN_PT, columnspacing=1.2, handletextpad=0.4)
    figures.save(fig, IMAGES, "figv1_crossed", path("crossed"))


# the numbers of the pages -------------------------------------------------------------------------------------------------------------------------
KEY = {"end": "end", "m = 0": "zero", "D2 clock": "clock", "D2 stretched": "stretched"}


run_levels = lambda q: min(k[1] for k in q)                       # the axial levels of the clouds of the chapter


def page_values(d):
    """n_SCHEME_START of pure light and a steady field, with _20 and _10 (dB) and _mG10 to _mG100 from 200/30 uK, the time (ms) at which <n> falls below 0.1, and the ranges of the lowest values of both families"""
    v = {}
    if not ("map" in d and "light" in d):
        return v
    if "longer" in d:                                              # the light of one laser followed to 20 ms, beside the clouds of chapter 14 after 10 ms
        before = {(r["name"], r["extinction_dB"]): r["n_window"] for r in O.load(os.path.join(ROOT, "14_polarization", "results"), "equal.json")["rows"]}
        for r in d["longer"]["rows"]:
            if r["name"] in ("D2 clock, EOM", "D2 stretched, EOM"):
                key = "%s_%s" % ("clock" if "clock" in r["name"] else "stretched", "pure" if r["extinction_dB"] is None else "%.0f" % r["extinction_dB"])
                v.update({"long_" + key: pages.plain(r["n_window"]), "held_" + key: pages.plain(before[r["name"], r["extinction_dB"]])})
                if key == "clock_pure":
                    v.update({"lost_%dms" % t: "%.1f" % (100 * (1 - r["kept_t"][r["times_us"].index(1e3 * t)])) for t in (10, 20)})
    if "longer_own" in d:
        r = next(r for r in d["longer_own"]["rows"] if r["name"] == "D2 clock, EOM" and r["extinction_dB"] is None)
        v["long_gain"] = "%.0f" % (100 * (1 - r["estimate"] / r["held"]))
    t = table(d)
    for n, k in KEY.items():
        for s in STARTS:
            r = t[n].get((s, None, 0.0))
            if r:
                v["n_%s_%s" % (k, s)] = two(r["n_window"])
                x, y = 1e-3 * np.array(r["times_us"]), np.log(np.maximum(r["n_t"], 1e-6))
                v.update({"at%g_%s_%s" % (ms, k, s): two(r["n_t"][r["times_us"].index(1e3 * ms)]) for ms in (1, 2, 3) if 1e3 * ms in r["times_us"]})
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
            """the quanta times milliseconds that a collision adds among the levels kept, with the speed of the last interval above the highest level computed"""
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
        one = lambda name: table(d)[name]["default", None, 0.0]["n_window"]
        v.update(alone_ratio="%.0f" % (one("D2 stretched") / one("end")))
    tags = {"87 D2 clock, AOMs": "clock_aoms", "87 D2 stretched, AOMs": "stretched_aoms", "85 D2 stretched, AOMs": "heavy_aoms", "87 D2 clock, EOM": "clock_eom", overview.NOW_HIGH: "clock_high", "87 D2 stretched, EOM": "stretched_eom", "87 m = 0, near": "zero_near",
            "87 end, near": "end_near", "85 end, near": "heavy_near", "87 m = 0, far": "zero_far", "87 end, far": "end_far"}
    for name, q in d["methods"].items():                           # both methods in the same conditions (chapter 24)
        v.update({"vs_%s_%s" % (tags[name], k): two(q[case][0]) for k, case in (("ideal", "ideal"), ("20", "20 dB"), ("10", "10 dB"), ("lp02", "LP02 1 percent"), ("1e4", "1e4 atoms"), ("1e5", "1e5 atoms"), ("all", "all"), ("sets", "sets")) if case in q})
        if "sets" in q:
            v.update({"vs_%s_low" % tags[name]: two(q["sets"][1][0]), "vs_%s_high" % tags[name]: two(q["sets"][1][1])})
    first = lambda names, case: min((d["methods"][n][case][0] for n in names if case in d["methods"].get(n, {})), default=None)          # the lowest scheme of a method
    leads = []
    for tag, (_, eit, pulses) in zip(("near", "heavy", "far"), SOURCES):          # how many times lower the pulses end than EIT cooling
        for case, _ in CASES:
            a, b = first(eit, case), first(pulses, case)
            if a and b:
                k = {"LP02 1 percent": "lp02", "1e4 atoms": "1e4", "1e5 atoms": "1e5", "10 mG": "mG"}.get(case, case.replace(" dB", ""))
                v["lead_%s_%s" % (tag, k)] = "%.1f" % (a / b) if a / b < 9.5 else "%.0f" % (a / b)
                v["vs_%s_%s" % (tag, k)] = two(b)
                leads += [max(a / b, b / a)] * (tag != "far")
    if leads:
        v["vs_most"] = "%.0f" % np.ceil(max(leads))
    for tag, lead in overview.leads_in_sets(os.path.dirname(ROOT)).items():          # in how many of the 32 apparatus the better pulses end below the better pair of EIT cooling, and by what factor
        v.update({"count_" + tag: "%d" % np.sum(lead > 1), "ahead_" + tag: "%.1f" % np.median(lead)})
    q = overview.one_against_one(os.path.dirname(ROOT))
    v.update(wins_end="%d" % q["wins"], wins_zero="%d" % q["wins_zero"], ratio_end="%.1f" % q["ratio"], best_pulses=two(q["best_pulses"]), best_eit=two(q["best_eit"]), left_pulses="%.1f" % q["left_pulses"], left_eit="%.1f" % q["left_eit"])
    if "steady" in d:                                             # the largest change of <n> from a steady field to the largest scatter, from clouds with the same atoms
        q = {(r["scheme"], r["extinction_dB"], r["scatter_mG"]): np.array(r["clouds"]) for r in d["steady"]}
        far = {k: q[k[:2] + (max(SCATTERS),)] - n for k, n in q.items() if k[2] == 0.0}
        for name, key in (("m = 0", "zero"), ("D2 clock 2", "clock")):
            k = max((k for k in far if k[0] == name), key=lambda k: abs(far[k].mean() / q[k].mean()))
            v["steady_" + key] = minus("%+.0f ± %.0f" % (100 * far[k].mean() / q[k].mean(), 100 * far[k].std(ddof=1) / np.sqrt(len(far[k])) / q[k].mean()))
    if "crossed" in d:                                            # both approximations of the collisions removed, against the clouds of the chapter
        q = {(r["scheme"], r["levels"], r["bound"]): r for r in d["crossed"]["rows"]}
        most = max(k[1] for k in q)
        for name, key in (("end", "end"), ("D2 stretched", "stretched")):
            a, b = q[name, run_levels(q), False], q[name, most, True]
            v.update({"crossed_" + key: pages.pm(b["n_window"], b["sem_window"]), "crossed_base_" + key: pages.pm(a["n_window"], a["sem_window"]),
                      "crossed_change_" + key: minus("%+.0f ± %.0f" % (100 * (b["n_window"] / a["n_window"] - 1), 100 * b["n_window"] / a["n_window"] * np.hypot(a["sem_window"] / a["n_window"], b["sem_window"] / b["n_window"])))})
        v["crossed_partners"] = "%g" % d["crossed"]["partners"]
    if "levels" in d:                                             # the hot cloud of EIT cooling with more axial levels
        v["hot_levels"] = pages.pm(d["levels"]["24"]["n_window"], d["levels"]["24"]["sem_window"])
    q = overview.alike(os.path.dirname(ROOT))["D2 stretched, EOM"]          # the stretched pair with the EOM in 50 G
    lined = overview.alike(os.path.dirname(ROOT))["D2 stretched, AOMs"]          # the same in free tones with the weak fifth one
    v.update(own_pair_pure=two(q[None]["n_window"]), own_pair_20=two(q[20.0]["n_window"]), own_pair_10=two(q[10.0]["n_window"]), lined_20=two(lined[20.0]["n_window"]), lined_10=two(lined[10.0]["n_window"]))
    if "vapor" in d:                                              # the pulses on 85Rb in the clouds that the vapor of 1e4 and of 1e5 atoms of 87Rb gives
        v.update({"vapor_" + k: two(r["n_window"]) for k, r in zip(("small", "large"), sorted(d["vapor"]["rows"], key=lambda r: r["partners"]))})
    if "together" in d:                                           # the settings optimized for the partners: shared_ with those of a cloud of 1e4 atoms, five_ with five, and there_ the estimate of one atom in the first light
        q = {LABORATORY[n][0]: rows for n, rows in d["together"].items()}
        for k, rows in q.items():
            v.update({"shared_" + k: two(rows[0]["n_window"]), "five_" + k: two(rows[1]["n_window"]), "there_" + k: two(rows[0]["estimate_alone"])})
            v.update({"many_" + k: two(r["n_window"]) for r in rows if r["partners"] == 14.0})
            v.update({"yield_" + k: "%.0f" % (100 * r["P0"] * (1 - r["lost_10ms"])) for r in rows if r["partners"] == 14.0})          # of the atoms at the start, in the axial ground level
            v["each_" + k] = "%.4f" % np.polyfit([r["partners"] for r in rows], [r["n_window"] for r in rows], 1, w=[1 / r["sem_window"] for r in rows])[0]          # what each further partner adds
        v["shared_ratio"] = "%.1f" % (q["stretched"][0]["n_window"] / q["end"][0]["n_window"])
        if all(len(rows) > 2 for rows in q.values()):
            v["many_ratio"] = "%.1f" % (q["stretched"][2]["n_window"] / q["end"][2]["n_window"])
        x, y = np.array(q["end"][0]["x"]), np.array(d["pulses"]["87"]["end"][0]["x"])
        v.update(pump_more="%.0f" % 10 ** (2 * np.mean(x[4:6] - y[4:6])), pulse_shared="%.0f" % RC.clocked(x[1]), pulse_alone="%.0f" % RC.clocked(y[1]))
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
    if "stray" in d:                                               # the lattice of three dimensions in a field of 10 mG, at the Rabi frequency with the lowest <n>
        r = min(d["stray"]["rows"], key=lambda r: r["n"])
        v.update(stray_n="%.2f ± %.2f" % (r["n"], r["sem"]), stray_read="%.2f ± %.2f" % (r["read"], r["read_sem"]))
    if "released" in d:                                            # the plane lattice as its paper reads it: <n>, the share and the temperature of the colder part over the Rabi frequencies, with the probe held and lowered
        q, span = d["released"]["rows"], lambda values, digits: "%.*f to %.*f" % (digits, min(values), digits, max(values))
        of = lambda field, lowered: [r["colder"] for r in q if (r["field_mG"], r["lowered"]) == (field, lowered)]
        held, low, calm, best = of(10.0, 1.0), of(10.0, 0.05), of(0.1, 1.0), best_release(d)
        v.update(rel_all="%.2f ± %.2f" % (best["n"], best["sem"]), rel_MHz="%.0f" % best["rabi_MHz"], rel_n=span([r["n"] for r in held], 2), rel_lowered=span([r["n"] for r in low], 2), rel_calm=span([r["n"] for r in calm], 2), rel_share=span([100 * r["share"] for r in held], 0), rel_nK=span([10 * round(r["T_nK"] / 10) for r in held], 0), rel_sem="%.2f" % max(r["sem"] for r in held + low + calm),
                 rel_blur="%.0f" % max(100 * abs(LE.released(np.array(r["levels"]), blur)["n"] / r["colder"]["n"] - 1) for r in q if (r["field_mG"], r["lowered"]) == (10.0, 1.0) for blur in (0.5, 1.0)))
    if "tweezer" in d:                                             # the atom in the tweezer: <n> for two angles of the probe, the photons from F' = 3 and the same atom without this level
        rows = {(r["angle_deg"], len(r["levels"])): r for r in d["tweezer"]["rows"]}
        for angle in (45.0, 20.0):
            _, n, e = in_the_tweezer(d["tweezer"], angle)
            v["tw_%.0f" % angle] = "%.2f ± %.2f" % (n, e)
        two_alone, every = d["tweezer"]["dark_per_ms"]             # the photons of the dark state per ms with F' = 2 alone and with every level
        v.update(tw_dark="%.2f" % two_alone, tw_bright="%.0f" % every)
        v.update(tw_upper="%.0f" % (100 * rows[45.0, 4]["levels_share"][3]), tw_atoms="%d" % rows[45.0, 4]["atoms"], tw_median=two(rows[45.0, 4]["median"]), tw_without="%.3f" % rows[45.0, 3]["median"], tw_less="%.0f" % (rows[45.0, 4]["photons"][0] / rows[45.0, 3]["photons"][0]))
    if "Raman" in tried:
        v.update(tried_fiber="%.2f" % tried["Raman"][0], tried_fiber_low="%.2f" % tried["Raman"][1], tried_fiber_high="%.2f" % tried["Raman"][2])
    for r in d.get("after", {}).get("rows", []):
        k = "%s_%g" % ("free" if r["case"] == "free tones" else "eom", 1e-3 * r["eit_us"])
        v.update({"after0_" + k: two(r["n"][0]), "after02_" + k: two(r["n"][r["times_us"].index(200.0)]), "after1_" + k: two(r["n"][r["times_us"].index(1000.0)]), "after2_" + k: two(r["n"][-1])})
    if "errors" in d:
        v["laboratories"] = "%d" % len(d["errors"]["sizes"]["1"]["draws"])
        middle = lambda name: np.median([x for x in d["errors"]["sizes"]["1"]["n"][name] if x is not None])
        v["errors_ratio"] = "%.1f" % (middle("D2 stretched") / middle("end"))
    for size, r in (laboratories_of(d) if "errors" in d else {}).items():    # all_SCHEME_SIZE, the median over the laboratories, with _low and _high for 68 percent
        for name, values in r["n"].items():
            u = np.array([x for x in values if x is not None])
            k = "all_%s_%s" % (LABORATORY[name][0], size)
            v.update({k: two(np.median(u)), k + "_low": two(np.quantile(u, 0.16)), k + "_high": two(np.quantile(u, 0.84))})
    for name, where in (("heavy", ("pulses", "85", "end")), ("probes", ("channels", "87", "D1 F'2 second"))):
        for c, (m, _) in values_of(d, where).items():
            v["n_%s_%s" % (name, c.replace(" ", ""))] = two(m)
    v.update({"n_d1stretched_%g" % r["extinction_dB"]: two(r["n_window"]) for r in d["free"]["87"]["D1 stretched"] if r["extinction_dB"]})
    for key, where in (("n_toned", ("toned",)), ("n_circled", ("circled", "EOM")), ("n_circled_free", ("circled", "AOMs"))):          # the results of chapters 34 and 39
        if values_of(d, where):
            v[key] = two(values_of(d, where)["pure"][0])
    return v


def page_content():
    d = load()
    values = page_values(d)
    contents = lambda page: pages.contents_block(os.path.join(HERE, page))
    return pages.restrict(HERE, {"README.md": (dict(nav=pages.nav_block(HERE, "README.md")), values), "APPENDIX.md": (dict(nav=pages.nav_block(HERE, "APPENDIX.md"), contents=contents("APPENDIX.md")), values),
                                 "VALIDATION.md": (dict(nav=pages.nav_block(HERE, "VALIDATION.md"), contents=contents("VALIDATION.md")), values)})


FIGURES = {"methods": (methods_figure, ("map", "light", "pulses")), "schemes": (schemes_figure, ("free", "pulses")), "time": (time_figure, ("map", "light")), "after": (after_figure, ("after", "light")), "errors": (errors_figure, ("errors",)),
           "shared": (shared_figure, ("shared", "together")), "against": (against_figure, ("methods",)), "experiments": (experiments_figure, ("experiments", "released")), "tweezer": (tweezer_figure, ("tweezer",)),
           "crossed": (crossed_figure, ("crossed",))}

if __name__ == "__main__":
    d = load()
    for name, (draw, needs) in FIGURES.items():
        if (not sys.argv[1:] or name in sys.argv[1:]) and all(k in d for k in needs):
            draw(d)
    if not sys.argv[1:]:
        pages.sync_all(HERE, page_content())
