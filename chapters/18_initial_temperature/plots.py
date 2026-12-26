"""The figures of chapter 18 and the generated parts of its pages, all from the files in results/ that run.py writes:

    python plots.py

Fig. 18.1 (images/fig1_starts.png): <n> of the five clouds from the three initial temperatures, and the atoms of the core that end trapped in the axial ground level.
Fig. 18.2 (images/fig2_map.png): <n> with two drive tones on the AOM over that with one, against the separation and the amplitude of the second tone.
Fig. 18.3 (images/fig3_tones.png): the final clouds with one tone and with two on the same atoms.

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
from matplotlib.lines import Line2D                                # noqa: E402
import config                                                      # noqa: E402
from core import cloud, curves, figures, optimize as O, pages, style       # noqa: E402
import run                                                         # noqa: E402

CHAPTER = 18
IMAGES = os.path.join(HERE, "images")
RESULTS = run.RESULTS
NAMES = {"D2 tone": "D2 line, clock pair, second EOM tone", "D1": "D1 line, clock pair, no pump", "D1 laser": "D1 line, clock pair, 780 nm pump",
         "D1 stretched": "D1 line, stretched pair", "D2 stretched": "D2 line, stretched pair"}
LOOK = {"D2 tone": dict(color=style.COLOR["D2 line"], marker="s", mfc="white", ls=style.DASHED), "D1": dict(color=style.INK, marker="D", mfc="white", ls=style.DASHED),
        "D1 laser": dict(color=style.INK, marker="D"), "D1 stretched": dict(color=style.OKABE_ITO["vermilion"], marker="o"), "D2 stretched": dict(color=style.COLOR["D2 line"], marker="s")}
ORDER = ("colder", "default", "hotter")
minus = lambda text: str(text).replace("-", "−")


def load(*names):
    return {n: O.load(RESULTS, n + ".json") for n in names if os.path.exists(os.path.join(RESULTS, n + ".json"))}


def decimals(ax, *values):
    """a logarithmic axis of <n> with the values given as its labels"""
    ax.set_yscale("log")
    ax.yaxis.set_major_locator(style.plt.FixedLocator(values))
    ax.yaxis.set_major_formatter(style.plt.FixedFormatter(["%g" % v for v in values]))
    ax.yaxis.set_minor_formatter(style.plt.NullFormatter())


def temperature_axis(ax):
    ax.set_xticks(range(3), ["%.0f/%.0f" % config.STARTS[s] for s in ORDER])
    ax.set(xlim=(-0.35, 2.35), xlabel="initial temperature, radial/axial (µK)")


def followed():
    """the share of the thermal atoms in the core that the clouds follow, at each initial temperature: the bound atoms whose orbits stay inside the cut"""
    return {s: cloud.left_out(s)["kept"] for s in ORDER}


# the figures ---------------------------------------------------------------------------------------------------------------------------------
def starts_figure(d):
    fig, axs = style.figure("two", 7.6, ncols=2)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.145, top=0.77, wspace=0.24)
    share, handles = followed(), {}
    for name, rows in d["starts"]["clouds"].items():
        q = {r["start"]: r for r in rows}
        look = LOOK[name]
        handles[name] = axs[0].errorbar(range(3), [q[s]["best"]["n_window"] for s in ORDER], yerr=[q[s]["best"]["sem_window"] for s in ORDER], lw=1.2, ms=4.2, elinewidth=0.8, **look)
        axs[1].plot(range(3), [100 * share[s] * (1 - q[s]["best"]["lost_10ms"]) * q[s]["best"]["P0"] for s in ORDER], lw=1.2, ms=4.2, **look)
    decimals(axs[0], 0.01, 0.02, 0.05, 0.1)
    axs[0].set(ylim=(0.007, 0.06), ylabel="⟨n⟩ from 7 to 10 ms")
    axs[1].set(ylim=(0, 100), ylabel="atoms of the core in n = 0 (%)")
    for ax, letter in zip(axs, "ab"):
        temperature_axis(ax)
        style.panel(ax, letter, x=-0.13, y=1.05)
    fig.legend(list(handles.values()), [NAMES[n] for n in handles], loc="upper center", ncol=2, frameon=False, fontsize=style.TICK_PT, columnspacing=1.6, handlelength=2.2)
    figures.save(fig, IMAGES, "fig1_starts", [os.path.join(RESULTS, "starts.json")])


SHORT = {"D2 tone": "D2, clock pair,\nsecond EOM tone", "D1": "D1, clock pair,\nno pump", "D1 laser": "D1, clock pair,\n780 nm pump", "D1 stretched": "D1,\nstretched pair", "D2 stretched": "D2,\nstretched pair"}


def map_figure(d):
    """<n> with two tones over <n> with one on the same atoms at the same settings, against the separation of the further lines from the first, for each cloud"""
    clouds = [(n, d["tones"]["clouds"][n]) for n in run.CLOUDS if n in d["tones"]["clouds"]]
    fig, axs = style.figure("two", 7.0, ncols=len(clouds), sharey=True)
    fig.subplots_adjust(left=0.075, right=0.985, bottom=0.165, top=0.74, wspace=0.10)
    starts = (("default", dict(color=style.OKABE_ITO["blue"], marker="o")), ("hotter", dict(color=style.OKABE_ITO["vermilion"], marker="^")))
    for ax, letter, (name, rows) in zip(np.atleast_1d(axs), "abcde", clouds):
        ax.set_yscale("log")
        for start, look in starts:
            r = next(q for q in rows if q["start"] == start)
            for xi, fill in zip(run.XI_MAP, ("white", None)):
                one = r["one_in_map"]["n_window"]
                for side in (-1, 1):                              # the further tone on each side of the first is a curve of its own
                    p = np.array(sorted((-q["side"] * q["separation_kHz"], q["n_window"] / one, q["sem_window"] / one) for q in r["map"] if q["xi"] == xi and q["side"] == side)).T
                    curves.draw(ax, *p, lw=0.9, ms=3.8, mfc=fill or look["color"], **look)
        ax.axhline(1.0, color=style.MUTED, lw=0.8, ls=":")
        ax.set(xlabel="separation (kHz)", xlim=(-145, 145), xticks=(-100, 0, 100), ylim=(0.6, 7))
        ax.yaxis.set_major_locator(style.plt.FixedLocator((0.7, 1, 2, 4)))
        ax.yaxis.set_major_formatter(style.plt.FixedFormatter(("0.7", "1", "2", "4")))
        ax.yaxis.set_minor_formatter(style.plt.NullFormatter())
        ax.text(0.5, 1.03, SHORT[name], transform=ax.transAxes, ha="center", va="bottom", fontsize=style.TEXT_MIN_PT, linespacing=1.1)
        style.panel(ax, letter, x=0.02, y=1.12)
    np.atleast_1d(axs)[0].set_ylabel("⟨n⟩ with two tones over one")
    hs = [Line2D([], [], lw=0.9, ms=3.8, label="from %.0f/%.0f µK" % config.STARTS[s], **look) for s, look in starts]
    hs += [Line2D([], [], ls="none", marker="o", ms=3.8, color=style.INK, mfc=f, label="ξ = %g" % xi) for xi, f in zip(run.XI_MAP, ("white", style.INK))]
    fig.legend(handles=hs, loc="upper center", ncol=4, frameon=False, fontsize=style.TICK_PT, columnspacing=1.8)
    figures.save(fig, IMAGES, "fig2_map", [os.path.join(RESULTS, "tones.json")])


def tones_figure(d):
    """the final clouds with one drive tone and with two on the same atoms, and the change that the second tone makes"""
    clouds = [(n, d["tones"]["clouds"][n]) for n in run.CLOUDS if n in d["tones"]["clouds"]]
    fig, axs = style.figure("two", 8.4, nrows=2, sharex=True, gridspec_kw=dict(height_ratios=(1.35, 1)))
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.235, top=0.91, hspace=0.16)
    ax, bx = axs
    x, ticks = 0.0, []
    for name, rows in clouds:
        color = LOOK[name]["color"]
        for start in ("default", "hotter"):
            r = next(q for q in rows if q["start"] == start)
            for shift, key, fill in ((-0.12, "one", "white"), (0.12, "two", color)):
                ax.errorbar([x + shift], [r[key]["n_window"]], yerr=[r[key]["sem_window"]], ls="none", marker="o", ms=4.6, color=color, mfc=fill, elinewidth=0.9)
            bx.errorbar([x], [100 * r["difference"] / r["one"]["n_window"]], yerr=[100 * r["difference_sem"] / r["one"]["n_window"]], ls="none", marker="D", ms=4, color=color, elinewidth=0.9)
            ticks.append((x, "%.0f/%.0f" % config.STARTS[start]))
            x += 0.8
        bx.text(x - 1.2, -0.30, SHORT[name], ha="center", va="top", transform=bx.get_xaxis_transform(), fontsize=style.TEXT_MIN_PT, linespacing=1.1)
        x += 0.5
    decimals(ax, 0.01, 0.02, 0.05)
    ax.set(ylim=(0.007, 0.06), ylabel="⟨n⟩ from 7 to 10 ms")
    ax.tick_params(axis="x", labelbottom=False)
    bx.axhline(0.0, color=style.MUTED, lw=0.8, ls=":")
    bx.set_xticks([a for a, _ in ticks], [b for _, b in ticks], fontsize=style.TEXT_MIN_PT)
    bx.set(xlim=(-0.5, x - 0.8), ylim=(-40, 40), ylabel="change (%)")
    bx.set_xlabel("initial temperature, radial/axial (µK)", labelpad=30)
    fig.legend(handles=[Line2D([], [], ls="none", marker="o", ms=4.6, color=style.INK, mfc=f, label=t) for f, t in (("white", "one drive tone"), (style.INK, "two drive tones"))],
               loc="upper center", ncol=2, frameon=False, fontsize=style.TICK_PT)
    for a, letter in zip(axs, "ab"):
        style.panel(a, letter, x=-0.055, y=1.02)
    figures.save(fig, IMAGES, "fig3_tones", [os.path.join(RESULTS, "tones.json")])


FIGURES = dict(starts=(starts_figure, "starts"), map=(map_figure, "tones"), tones=(tones_figure, "tones"))


# the numbers and tables of the pages ------------------------------------------------------------------------------------------------------------
two = pages.two_figures
TAG = {name: name.lower().replace(" ", "_") for name in run.CLOUDS}


def page_values(d):
    """the numbers that the pages quote: for a cloud and a start n_, held_, lost_ and ground_ (percent of the atoms of the core), and for two drive tones one_, two_ and gain_"""
    v, share = dict(count_d1="{:,}".format(run.FINAL_COUNT["D1"]), count_d2="{:,}".format(run.FINAL_COUNT["D2"]), count_search="{:,}".format(run.SEARCH_COUNT)), followed()
    v.update({"followed_" + s: "%.0f" % (100 * share[s]) for s in ORDER})
    for name, rows in d["starts"]["clouds"].items():
        for r in rows:
            k, a, b = "%s_%s" % (TAG[name], r["start"]), r["best"], r["held"]
            v.update({"n_" + k: two(a["n_window"]), "held_" + k: two(b["n_window"]), "lost_" + k: "%.1f" % (100 * a["lost_10ms"]),
                      "ground_" + k: "%.0f" % (100 * share[r["start"]] * (1 - a["lost_10ms"]) * a["P0"])})
    for name, rows in d.get("tones", dict(clouds={}))["clouds"].items():
        for r in rows:
            k = "%s_%s" % (TAG[name], r["start"])
            if r["difference"] < -r["difference_sem"]:
                raise ValueError("the page states that no cloud gains from the second tone beyond its error")
            v.update({"one_" + k: two(r["one"]["n_window"]), "two_" + k: two(r["two"]["n_window"]), "xi_" + k: "%.2f" % r["xi"], "Df_" + k: "%.0f" % r["separation_kHz"],
                      "gain_" + k: "%s ± %.0f" % (pages.signed(100 * r["difference"] / r["one"]["n_window"], 0), 100 * r["difference_sem"] / r["one"]["n_window"])})
    return v


def settings_block(d):
    """Table 18.1: the settings of every cloud at the three temperatures"""
    rows = ["| Cloud | Start (µK) | Δ/2π (MHz) | Ω_p/Ω_c | ε/2π (kHz) | δ_eff/2π (kHz) | B (G) |", "|---|---|---|---|---|---|---|"]
    for name, q in d["starts"]["clouds"].items():
        for r in q:
            x = r["x"]
            rows.append("| %s | %.0f/%.0f | %.0f | %.3f | %s | %s | %s |" % ((NAMES[name].replace(" line,", ","),) + config.STARTS[r["start"]][:2] + (
                10 ** x[0], 10 ** x[1], minus("%+.0f" % x[2]), minus("%+.0f" % x[3]), minus("%.2f" % x[6] if abs(x[6]) < 10 else "%.0f" % x[6]))))
    return "\n".join(rows)


def page_content():
    d = load("starts", "tones")
    values, blocks = page_values(d), dict(settings=settings_block(d))
    contents = lambda page: pages.contents_block(os.path.join(HERE, page))
    return pages.restrict(HERE, {"README.md": (dict(nav=pages.nav_block(HERE, "README.md")), values),
                                 "APPENDIX.md": (dict(nav=pages.nav_block(HERE, "APPENDIX.md"), contents=contents("APPENDIX.md"), **blocks), values),
                                 "VALIDATION.md": (dict(nav=pages.nav_block(HERE, "VALIDATION.md"), contents=contents("VALIDATION.md")), values)})

if __name__ == "__main__":
    d = load("starts", "tones")
    for key, (draw, needs) in FIGURES.items():
        if needs in d and (not sys.argv[1:] or key in sys.argv[1:]):
            draw(d)
    if not sys.argv[1:]:
        pages.sync_all(HERE, page_content())
