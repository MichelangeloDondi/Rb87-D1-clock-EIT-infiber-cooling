"""The figures of chapter 29 and the generated parts of its pages, all from the files in results/ that run.py writes:

    python plots.py

Fig. 29.1 (images/fig1_rates.png): the rates at which the light takes each ground sublevel to each other one.
Fig. 29.2 (images/fig2_slow.png): the clouds with an error of the field, and the mean over runs whose field scatters.
Fig. 29.3 (images/fig3_noise.png): the clouds in a field that oscillates at 50 Hz and at other frequencies, and in a field with a flat noise.
Fig. 29.4 (images/fig4_lattice.png): the clouds in a lattice with a circular component.
Fig. 29.5 (images/fig5_direction.png): one atom at rest against the size and the direction of the field.
Fig. 29.6 (images/fig6_tolerance.png): the errors of the field that each cloud tolerates.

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
from scipy.optimize import brentq                                  # noqa: E402
from matplotlib.colors import LogNorm                              # noqa: E402
from matplotlib.lines import Line2D                                # noqa: E402
from matplotlib.patches import Rectangle                           # noqa: E402
from core import clouds as CL, ensemble as EN, field_noise as FN, figures, optimize as O, pages, product_states as PS, structure, style, trap          # noqa: E402
import run                                                         # noqa: E402

CHAPTER = 29
IMAGES = os.path.join(HERE, "images")
RESULTS = run.RESULTS
FILES = ("rates", "paths", "offsets", "mains", "frequency", "white", "lattice", "direction", "fields")
SHORT = {"D2 stretched": "D2, stretched pair", "D1 stretched": "D1, stretched pair", "D2 tone": "D2, clock pair", "D1": "D1, clock pair"}
LOOK = {"D2 tone": dict(color=style.COLOR["D2 line"], marker="s", mfc="white", ls=style.DASHED), "D1": dict(color=style.INK, marker="D", mfc="white", ls=style.DASHED),
        "D2 stretched": dict(color=style.COLOR["D2 line"], marker="s", ls="-"), "D1 stretched": dict(color=style.OKABE_ITO["vermilion"], marker="o", ls="-")}
TAG = {"D2 tone": "d2_tone", "D1": "d1", "D1 stretched": "d1_stretched", "D2 stretched": "d2_stretched"}
SPREADS_MG = np.linspace(0.0, 20.0, 41)
two = pages.plain
name_of = lambda g: "|%s⟩" % g.replace("+0", "0").replace("-", "−")


def load(*names):
    return {n: O.load(RESULTS, n + ".json") for n in names if os.path.exists(os.path.join(RESULTS, n + ".json"))}


def rates_figure(d):
    q = d["rates"]
    titles = ("D2, clock pair", "D2, stretched pair,\nfield along the fiber", "D2, stretched pair", "D1, stretched pair")
    fig, axs = style.figure("two", 6.4, ncols=4, sharey=True)
    fig.subplots_adjust(left=0.07, right=0.905, bottom=0.2, top=0.84, wspace=0.09)
    for ax, c, title, letter in zip(axs, q["cases"], titles, "abcd"):
        image = ax.imshow(np.maximum(np.array(c["rates"]), 1e-3), norm=LogNorm(1e1, 1e6), cmap="cividis", origin="upper")
        image.cmap.set_under("white")
        home = q["states"].index("%d,%+d" % CL.home(c["cloud"]))
        ax.add_patch(Rectangle((home - 0.5, -0.5), 1, 8, fill=False, ec=style.COLOR["probe"], lw=1.6))
        ax.set_xticks(range(8), [name_of(g) for g in q["states"]], rotation=90)
        ax.set_yticks(range(8), [name_of(g) for g in q["states"]])
        ax.tick_params(length=0)
        ax.set(xlabel="from")
        ax.set_title(title, fontsize=style.LABEL_PT, pad=4)
        style.panel(ax, letter, x=0.0 if letter != "a" else -0.1, y=1.13)
    axs[0].set_ylabel("to")
    bar = fig.colorbar(image, cax=fig.add_axes([0.92, 0.2, 0.012, 0.64]), extend="min")
    bar.set_label("rate (1/s)")
    bar.ax.set_gid("decoration")
    figures.save(fig, IMAGES, "fig1_rates", [os.path.join(RESULTS, "rates.json")])


def decimals(ax, *values):
    """a logarithmic axis of <n> with the values given as its labels"""
    ax.set_yscale("log")
    ax.yaxis.set_major_locator(style.plt.FixedLocator(values))
    ax.yaxis.set_major_formatter(style.plt.FixedFormatter(["%g" % v for v in values]))
    ax.yaxis.set_minor_formatter(style.plt.NullFormatter())


def slow(d, name):
    """(error of the field in mG, positive where the field is too strong, <n>, its standard error) of the clouds with an error of the field, in order. The clock pair of the D1 line, near zero field, is that of
    chapter 11, which has more errors"""
    if name == "D1":
        rows = O.load(os.path.join(os.path.dirname(HERE), "11_d2_line", "results"), "cloud_field.json")["clouds"]["D1"]
        return np.array(sorted((1e3 * r["error_G"], r["n_window"], r["sem_window"]) for r in rows if abs(r["error_G"]) < 0.035)).T
    side = np.sign(CL.design(name)[6])
    rows = sorted((1e3 * side * r["case"].get("offset_G", 0.0) + 0.0, r["n_window"], r["sem_window"]) for r in d["offsets"]["clouds"][name])
    return np.array(rows).T


def scattered(d, name, spread_mG, z=np.linspace(-3.0, 3.0, 61)):
    """the mean <n> over runs with a normal error of the field of this rms, from slow() with ln <n> linear between the points and along the last two beyond them"""
    b, n, _ = slow(d, name)
    at, y = spread_mG * z, np.log(n)
    v = np.interp(at, b, y)
    for edge, inner, side in ((0, 1, at < b[0]), (-1, -2, at > b[-1])):
        v = np.where(side, y[edge] + (at - b[edge]) * (y[edge] - y[inner]) / (b[edge] - b[inner]), v)
    w = np.exp(-0.5 * z ** 2)
    return float(np.sum(w * np.exp(v)) / np.sum(w))


def slow_figure(d):
    fig, axs = style.figure("two", 6.4, ncols=2, sharey=True)
    fig.subplots_adjust(left=0.075, right=0.985, bottom=0.17, top=0.86, wspace=0.08)
    for name in run.CLOUDS:
        b, n, e = slow(d, name)
        axs[0].errorbar(b, n, yerr=e, ms=4, lw=1.1, capsize=2, **LOOK[name])
        axs[1].plot(SPREADS_MG, [scattered(d, name, s) for s in SPREADS_MG], lw=1.2, color=LOOK[name]["color"], ls=LOOK[name]["ls"])
        axs[1].plot(SPREADS_MG[::10], [scattered(d, name, s) for s in SPREADS_MG[::10]], ms=4, **dict(LOOK[name], ls="none"))
    decimals(axs[0], 0.01, 0.02, 0.05, 0.1, 0.2)
    axs[0].set(xlabel="error of the field, positive if too strong (mG)", ylabel="⟨n⟩ from 7 to 10 ms")
    axs[1].set(xlabel="rms scatter of the field from run to run (mG)", xticks=range(0, int(SPREADS_MG[-1]) + 1, 5))
    for ax, letter in zip(axs, "ab"):
        style.panel(ax, letter, y=1.02)
    fig.legend([Line2D([], [], ms=4, lw=1.1, **LOOK[n]) for n in run.CLOUDS], [SHORT[n] for n in run.CLOUDS], loc="upper left", ncol=4, bbox_to_anchor=(0.06, 1.0))
    figures.save(fig, IMAGES, "fig2_slow", [os.path.join(RESULTS, "offsets.json")])


def case(rows, **keys):
    """the row whose case has these values, or None"""
    return next((r for r in rows if all((r["case"].get(k) is None and v is None) or (v is not None and r["case"].get(k) is not None and abs(r["case"][k] - v) < 1e-12) for k, v in keys.items())), None)


def noise_figure(d):
    fig, axs = style.figure("two", 6.4, ncols=3, sharey=True)
    fig.subplots_adjust(left=0.075, right=0.985, bottom=0.17, top=0.8, wspace=0.08)
    styles = {"random phase": "-", "to the stronger field": style.DASHED, "to the weaker field": style.DOTTED}
    for name in run.STRETCHED:
        rows, here = d["mains"]["clouds"][name], d["mains"]["clouds"][name][0]
        for label, side in run.SWINGS.items():
            q = [here] + [case(rows, mains_G=1e-3 * b, mains_phase=run.swing_phase(name, side)) for b in run.MAINS_MG]
            axs[0].errorbar([0.0] + list(run.MAINS_MG), [r["n_window"] for r in q], yerr=[r["sem_window"] for r in q], ms=4 if styles[label] == "-" else 2.6, lw=1.1, capsize=2,
                            **dict(LOOK[name], ls=styles[label]))
    for name in run.CLOUDS:
        rows = d["white"]["clouds"][name]
        q = [(1e6 * r["case"].get("white", 0.0), r["n_window"], r["sem_window"]) for r in rows]
        axs[2].errorbar(*np.array(q).T[:2], yerr=np.array(q).T[2], ms=4, lw=1.1, capsize=2, **LOOK[name])
    for name in run.STRETCHED:                                      # the amplitude of the stage frequency, with that of the stage mains at 50 Hz
        rows = [case(d["mains"]["clouds"][name], mains_G=1e-3 * run.FREQUENCY_MG, mains_phase=None)] + d["frequency"]["clouds"][name][1:]
        q = sorted((r["case"]["mains_Hz"], r["n_window"], r["sem_window"]) for r in rows)
        axs[1].errorbar(*np.array(q).T[:2], yerr=np.array(q).T[2], ms=4, lw=1.1, capsize=2, **LOOK[name])
    decimals(axs[0], 0.01, 0.02, 0.05, 0.1, 0.2)
    axs[0].set(xlabel="amplitude at 50 Hz (mG)", ylabel="⟨n⟩ from 7 to 10 ms")
    axs[1].set(xlabel="frequency at %g mG (Hz)" % run.FREQUENCY_MG, xscale="log", xlim=(30, 4e5))
    axs[2].set(xlabel="spectral density (µG/Hz$^{1/2}$)")
    for ax, letter in zip(axs, "abc"):
        style.panel(ax, letter, y=1.02)
    fig.legend([Line2D([], [], ms=4, lw=1.1, **LOOK[n]) for n in run.CLOUDS] + [Line2D([], [], color=style.INK, lw=1.1, ls=ls) for ls in styles.values()],
               [SHORT[n] for n in run.CLOUDS] + ["(a) %s" % s for s in styles], loc="upper left", ncol=4, bbox_to_anchor=(0.06, 1.0))
    figures.save(fig, IMAGES, "fig3_noise", [os.path.join(RESULTS, n) for n in ("mains.json", "frequency.json", "white.json")])


def lattice_figure(d):
    fig, ax = style.figure("one", 6.6)
    fig.subplots_adjust(left=0.15, right=0.98, bottom=0.16, top=0.8)
    for name in run.CLOUDS:
        rows = d["lattice"]["clouds"][name]
        q = sorted((r["case"].get("circular", 0.0), r["n_window"], r["sem_window"]) for r in rows if "offset_G" not in r["case"])
        ax.errorbar(*np.array(q).T[:2], yerr=np.array(q).T[2], ms=4, lw=1.1, capsize=2, **LOOK[name])
        if name in run.STRETCHED:
            q = sorted([(0.0, rows[0]["n_window"], rows[0]["sem_window"])] + [(r["case"]["circular"], r["n_window"], r["sem_window"]) for r in rows if "offset_G" in r["case"]])
            ax.errorbar(*np.array(q).T[:2], yerr=np.array(q).T[2], ms=2.6, lw=1.1, capsize=2, **dict(LOOK[name], ls=style.DOTTED))
    decimals(ax, 0.01, 0.02, 0.05, 0.1, 0.2)
    ax.set(xlabel="circular part S$_3$/S$_0$ of the lattice light", ylabel="⟨n⟩ from 7 to 10 ms", xticks=(-0.2, -0.1, 0, 0.1, 0.2))
    fig.legend([Line2D([], [], ms=4, lw=1.1, **LOOK[n]) for n in run.CLOUDS] + [Line2D([], [], color=style.INK, lw=1.1, ls=style.DOTTED)], [SHORT[n] for n in run.CLOUDS] + ["field set again"],
               loc="upper left", ncol=2, bbox_to_anchor=(0.1, 1.0), fontsize=style.TEXT_MIN_PT, columnspacing=1.2, handlelength=2.0)
    figures.save(fig, IMAGES, "fig4_lattice", [os.path.join(RESULTS, "lattice.json")])


def direction_figure(d):
    fig, axs = style.figure("two", 6.6, ncols=2, sharey=True)
    fig.subplots_adjust(left=0.075, right=0.89, bottom=0.17, top=0.88, wspace=0.08)
    for ax, name, letter in zip(axs, run.STRETCHED, "ab"):
        g = np.array([[next(r["n"] for r in d["direction"]["rows"] if (r["cloud"], r["B_G"], r["angle_deg"]) == (name, B, a)) or np.nan for B in run.FIELDS_G] for a in run.ANGLES_DEG], float)
        image = ax.pcolormesh(np.arange(len(run.FIELDS_G) + 1) - 0.5, np.arange(len(run.ANGLES_DEG) + 1) - 0.5, g, norm=LogNorm(0.01, 1.0), cmap="cividis", shading="flat")
        for (i, j), v in np.ndenumerate(g):
            text = "–" if not np.isfinite(v) else ("%.3f" if v < 0.0995 else "%.2f" if v < 0.995 else "%.1f") % v
            ax.text(j, i, text, ha="center", va="center", fontsize=style.TEXT_MIN_PT, color="white" if np.isfinite(v) and v < 0.1 else style.INK)
        ax.set_xticks(range(len(run.FIELDS_G)), [("%g" % B).replace("-", "−") for B in run.FIELDS_G])
        ax.set_yticks(range(len(run.ANGLES_DEG)), ["%g" % a for a in run.ANGLES_DEG])
        ax.tick_params(length=0)
        ax.set(xlabel="field (G)")
        ax.set_title(SHORT[name], fontsize=style.LABEL_PT, pad=4)
        style.panel(ax, letter, x=0.0 if letter == "b" else -0.05, y=1.03)
    axs[0].set_ylabel("angle from the fiber (degrees)")
    bar = fig.colorbar(image, cax=fig.add_axes([0.905, 0.17, 0.014, 0.71]), extend="both")
    bar.set_label("⟨n⟩ after 10 ms at rest")
    bar.ax.set_gid("decoration")
    figures.save(fig, IMAGES, "fig5_direction", [os.path.join(RESULTS, "direction.json")])


RISE = 1.5                                                          # the factor on <n> that a cloud tolerates, in tolerance()


def tolerance(values, n):
    """the value at which <n> passes RISE times that of the first point, with ln <n> linear between the points, or None if it does not within them"""
    y = np.log(np.asarray(n, float) / (RISE * n[0]))
    for i in range(1, len(y)):
        if y[i] > 0:
            return float(values[i - 1] + (values[i] - values[i - 1]) * (0 - y[i - 1]) / (y[i] - y[i - 1]))
    return None


def tolerances(d):
    """{kind of error: {cloud: (the milligauss that it tolerates, whether this is only a lower limit)}}"""
    out = {k: {} for k in ("too weak", "too strong", "scatter, rms", "50 Hz, amplitude")}
    clock = O.load(os.path.join(os.path.dirname(HERE), "13_second_drive", "results"), "field.json")["lines"]["D2"]
    for name in run.CLOUDS:
        if name == "D1":
            rows = O.load(os.path.join(os.path.dirname(HERE), "11_d2_line", "results"), "cloud_field.json")["clouds"]["D1"]
            b, n = np.array(sorted((1e3 * r["error_G"], r["n_window"]) for r in rows)).T
        elif name == "D2 tone":
            b, n = np.array(sorted((1e3 * r["error_G"], r["n_window"]) for r in clock)).T
        else:
            b, n, _ = slow(d, name)
        for kind, side in (("too weak", -1), ("too strong", 1)):
            keep = np.argsort(side * b)[np.sort(side * b) >= 0]
            at = tolerance(np.abs(b[keep]), n[keep])
            out[kind][name] = (at or float(np.abs(b[keep]).max()), at is None)
        if name in run.STRETCHED:
            out["scatter, rms"][name] = (tolerance(SPREADS_MG, [scattered(d, name, s) for s in SPREADS_MG]) or SPREADS_MG[-1], False)
            rows = d["mains"]["clouds"][name]
            q = [rows[0]] + [case(rows, mains_G=1e-3 * b_, mains_phase=None) for b_ in run.MAINS_MG]
            out["50 Hz, amplitude"][name] = (tolerance([0.0] + list(run.MAINS_MG), [r["n_window"] for r in q]) or run.MAINS_MG[-1], False)
    return out


def tolerance_figure(d):
    """the milligauss that each cloud tolerates for a rise of <n> by half, for each kind of error"""
    q = tolerances(d)
    fig, ax = style.figure("one", 5.6)
    fig.subplots_adjust(left=0.32, right=0.97, bottom=0.2, top=0.78)
    for i, (kind, clouds) in enumerate(q.items()):
        ax.axhline(i, color=style.LIGHT, lw=0.6, zorder=0)
        for k, (name, (at, least)) in enumerate(clouds.items()):
            y = i + {"D2 stretched": -0.16, "D1 stretched": 0.16, "D2 tone": 0.0, "D1": 0.0}[name]
            ax.plot([at], [y], ms=5, **dict(LOOK[name], ls="none"))
            if least:
                ax.annotate("", xy=(1.7 * at, y), xytext=(1.12 * at, y), arrowprops=dict(arrowstyle="->", color=LOOK[name]["color"], lw=0.9, shrinkA=0, shrinkB=0))
    ax.set(xscale="log", xlim=(3, 2500), ylim=(len(q) - 0.5, -0.5), yticks=[], xlabel="error at which ⟨n⟩ rises by half (mG)")
    for i, kind in enumerate(q):
        ax.text(-0.03, i, kind, transform=ax.get_yaxis_transform(), ha="right", va="center", fontsize=style.TICK_PT)
    ax.set_xticks([10, 100, 1000], ["10", "100", "1000"])
    fig.legend([Line2D([], [], ms=5, **dict(LOOK[n], ls="none")) for n in run.CLOUDS], [SHORT[n] for n in run.CLOUDS], loc="upper left", ncol=2, bbox_to_anchor=(0.12, 1.0), fontsize=style.TEXT_MIN_PT, columnspacing=1.2, handletextpad=0.4)
    figures.save(fig, IMAGES, "fig6_tolerance", [os.path.join(RESULTS, n) for n in ("offsets.json", "mains.json")])


FIGURES = {"rates": (rates_figure, ("rates",)), "slow": (slow_figure, ("offsets",)), "noise": (noise_figure, ("mains", "frequency", "white")), "lattice": (lattice_figure, ("lattice",)),
           "direction": (direction_figure, ("direction",)), "tolerance": (tolerance_figure, ("offsets", "mains"))}


def rates_gap(d, least=10.0):
    """the largest relative difference between the rates of Fig. 29.1 and those of core.product_states, among those above least (1/s)"""
    worst = 0.0
    for c in d["rates"]["cases"]:
        name, p, x = c["cloud"], CL.problem(c["cloud"]), CL.design(c["cloud"])
        if c["tilt_deg"] is not None:
            x[7] = c["tilt_deg"]
        s = p.settings(x)
        tilt = getattr(s, "tilt", 0.0)
        model = p.tilted(s.B_G, tilt) if CL.kind(name) == "stretched" else p.model_at(s.B_G)
        axis = np.array([-np.sin(tilt), 0.0, np.cos(tilt)])
        R, vg = PS.rates(p.line, s.B_G * axis, p.U_MHz, PS.tones(s.tones(model)[0]))
        order = [PS.names(vg, axis).index(g) for g in structure.STATES]
        a, b = np.array(c["rates"]), R[np.ix_(order, order)]
        worst = max(worst, float(np.max(np.abs(b[a > least] / a[a > least] - 1))))
    return worst


def two_ways(d):
    """[(difference in standard errors, relative difference)] between the clouds of the D2 stretched pair with an offset here and with an error of the field in chapter 17, at 10 and 20 mG, in rising order"""
    rows = {r["field_mG"]: r for r in O.load(os.path.join(os.path.dirname(HERE), "17_stretched_pair", "results"), "tolerance.json")["pairs"]["D2 along"]
            if r["angle_deg"] == 0 and r["extinction_dB"] is None and r["R"] == 0.5}
    mine = {round(1e3 * r["case"].get("offset_G", 0.0)): r for r in d["offsets"]["clouds"]["D2 stretched"]}
    return sorted((float(abs(mine[b]["n_window"] - rows[b]["n_window"]) / np.hypot(mine[b]["sem_window"], rows[b]["sem_window"])), float(abs(mine[b]["n_window"] / rows[b]["n_window"] - 1))) for b in (-20, -10, 10, 20))


def mean_depth(joint):
    """the mean depth of the sites of the atoms still trapped, over that of the axis, from their numbers in the rings of the joint record"""
    J = sum(np.array(q).sum(axis=1) for q in joint.values())
    return float(J @ trap.profile(EN.RADII_UM + 0.5 * (EN.RADII_UM[1] - EN.RADII_UM[0])) / J.sum())


def page_values(d):
    v = dict(count="{:,}".format(run.COUNT))
    B = {n: abs(CL.design(n)[6]) for n in run.STRETCHED}
    slope = lambda name: (lambda s: s[structure.STATES.index((2, 1))] - s[structure.STATES.index((1, 1) if name in run.STRETCHED else (1, -1))])(FN.slopes(CL.design(name)[6], trap.depth_MHz()))
    v.update({"slope_" + TAG[n]: "%.2f" % abs(slope(n)) for n in run.STRETCHED})
    v.update({"field_" + TAG[n]: "%.0f" % B[n] for n in B}, part="%.0f × 10⁻⁴" % (1e4 * 0.01 / B["D2 stretched"]))
    pair = os.path.join(os.path.dirname(HERE), "17_stretched_pair", "results")          # the stretched pair of the D2 line with every setting optimized at two fields
    v.update(searched_20=two(next(r["n_window"] for r in O.load(pair, "weaker.json")["rows"] if r["B_G"] == -20.0)), searched_50=two(next(r["n_window"] for r in O.load(pair, "own.json")["pairs"]["D2 stretched"] if r["extinction_dB"] is None)))
    if "rates" in d:
        q = d["rates"]
        i = {g: k for k, g in enumerate(q["states"])}
        out = lambda k, g: sum(r[i[g]] for j, r in enumerate(q["cases"][k]["rates"]) if j != i[g])
        big = lambda x: "{:,.0f}".format(float("%.2g" % x))
        v.update(out_22_along=big(out(1, "2,+2")), out_22=big(out(2, "2,+2")), out_home_clock=big(out(0, "1,-1")), out_home=big(out(2, "1,+1")))
    for name in run.STRETCHED:
        if "offsets" in d and name in d["offsets"]["clouds"]:
            b, n, _ = slow(d, name)
            v.update({"slow_%s%g_%s" % ("m" if x < 0 else "p" if x > 0 else "", abs(x), TAG[name]): two(y) for x, y in zip(b, n)})
            v.update({"scatter_%g_%s" % (s, TAG[name]): two(scattered(d, name, s)) for s in (5.0, 10.0, 20.0)})
        if "mains" in d and name in d["mains"]["clouds"]:
            for side, tag in zip(run.SWINGS.values(), ("random", "strong", "weak")):
                for b in run.MAINS_MG:
                    q = case(d["mains"]["clouds"][name], mains_G=1e-3 * b, mains_phase=run.swing_phase(name, side))
                    if q:
                        v["mains_%s_%g_%s" % (tag, b, TAG[name])] = two(q["n_window"])
        if "mains" in d and name in d.get("frequency", dict(clouds={}))["clouds"]:          # the range over the frequencies, with that of the mains
            n = [r["n_window"] for r in d["frequency"]["clouds"][name][1:]] + [case(d["mains"]["clouds"][name], mains_G=1e-3 * run.FREQUENCY_MG, mains_phase=None)["n_window"]]
            v.update({"freq_low_" + TAG[name]: two(min(n)), "freq_high_" + TAG[name]: two(max(n))})
    for name in run.CLOUDS:
        if "white" in d and name in d["white"]["clouds"]:
            v.update({"white_%g_%s" % (1e6 * r["case"].get("white", 0.0), TAG[name]): two(r["n_window"]) for r in d["white"]["clouds"][name]})
        if "lattice" in d and name in d["lattice"]["clouds"]:
            for r in d["lattice"]["clouds"][name]:
                c = r["case"].get("circular", 0.0)
                v["circular_%s%g%s_%s" % ("m" if c < 0 else "", 100 * abs(c), "_set" if "offset_G" in r["case"] else "", TAG[name])] = two(r["n_window"])
    s = abs(slope("D2 stretched"))
    v["dephasing_20"] = "{:,.0f}".format(float("%.2g" % (np.pi ** 2 * (1e6 * s) ** 2 * 4e-10)))
    v["mean_depth"] = "%.2f" % run.MEAN_DEPTH
    if "rates" in d:
        v["rates_gap"] = "%.1g" % (100 * rates_gap(d))
    if "paths" in d:                                                # atoms at rest at the larger of the two distances
        rows = [r for r in d["paths"]["rows"] if r["r_um"] == max(run.PATHS_UM)]
        a, b, c = (next(r["n_10ms"] for r in rows if (r["cloud"], r["without_paths"]) == k) for k in (("D2 tone", False), ("D2 tone", True), ("D2 stretched", False)))
        v.update(paths_um="%g" % max(run.PATHS_UM), paths_with=two(a), paths_without=two(b), paths_pair=two(c))
    if "offsets" in d and "D2 stretched" in d["offsets"]["clouds"]:
        v["two_ways"], v["two_ways_last"] = "%.1f" % two_ways(d)[-2][0], "%.0f" % (100 * two_ways(d)[-1][1])
        if "D2 tone" in d["offsets"]["clouds"]:                     # the scatter from run to run at which the stretched pair is no colder than the clock pair
            clock = d["offsets"]["clouds"]["D2 tone"][0]["n_window"]
            v.update(n_clock=two(clock), equal_mG="%.0f" % float(brentq(lambda s: scattered(d, "D2 stretched", s) - clock, 1.0, 30.0)))
            v["equal_part"] = "%.0f × 10⁻⁴" % (10 * float(v["equal_mG"]) / B["D2 stretched"])
    v["white_part"] = "%.1f" % (20.0 / B["D2 stretched"])            # of the field per Hz^1/2, in units of 1e-6, for 20 uG/Hz^1/2
    v["circular_mG"] = "%.1f" % abs(10 * structure.circular_field_G(trap.depth_MHz()))              # of a circular part of one percent, on the axis
    if "direction" in d:
        q = {(r["cloud"], r["B_G"], r["angle_deg"]): r["n"] for r in d["direction"]["rows"] if r["n"]}
        some = lambda name, keep: [n for (c, B, a), n in q.items() if c == name and keep(B, a)]
        v.update(d1_along=two(min(some("D1 stretched", lambda B, a: a == 0))), d1_low=two(min(some("D1 stretched", lambda B, a: B < 0 and 4 <= a <= 14))),
                 d1_high=two(max(some("D1 stretched", lambda B, a: B < 0 and 4 <= a <= 14))), d2_30_low=two(min(some("D2 stretched", lambda B, a: B == -30 and a <= 10))),
                 d2_30_high=two(max(some("D2 stretched", lambda B, a: B == -30 and a <= 10))), d2_45=two(q["D2 stretched", -45.0, 10.0]), d2_60=two(q["D2 stretched", -60.0, 30.0]),
                 d2_forward=two(min(some("D2 stretched", lambda B, a: B > 0))))
    for name, rows in d.get("fields", dict(clouds={}))["clouds"].items():
        for r in rows[1:]:
            v["cloud_%s%.0f_%s" % ("m" if r["B_G"] < 0 else "", abs(r["B_G"]), TAG[name])] = two(r["n_window"])
        v["cloud_own_" + TAG[name]] = two(rows[0]["n_window"])
    return v


def page_content():
    d = load(*FILES)
    values, contents = page_values(d), lambda page: pages.contents_block(os.path.join(HERE, page))
    return pages.restrict(HERE, {"README.md": (dict(nav=pages.nav_block(HERE, "README.md")), values),
                                 "APPENDIX.md": (dict(nav=pages.nav_block(HERE, "APPENDIX.md"), contents=contents("APPENDIX.md")), values),
                                 "VALIDATION.md": (dict(nav=pages.nav_block(HERE, "VALIDATION.md"), contents=contents("VALIDATION.md")), values)})


if __name__ == "__main__":
    d = load(*FILES)
    for name, (draw, needs) in FIGURES.items():
        if (not sys.argv[1:] or name in sys.argv[1:]) and all(k in d for k in needs):
            draw(d)
    if not sys.argv[1:]:
        pages.sync_all(HERE, page_content())
