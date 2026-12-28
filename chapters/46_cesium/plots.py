"""The figures of chapter 46 and the generated parts of its pages, all from the files in results/ that run.py writes:

    python plots.py

Fig. 46.1 (images/fig1_levels.png): the excited hyperfine levels of 87Rb and of 133Cs, what the lattice does to both atoms, and the two-photon resonances of their Lambda systems against the field.
Fig. 46.2 (images/fig2_across.png): the narrow resonance of the clock pair of both atoms against the distance from the axis, on both lines, and the rate of the cooling.
Fig. 46.3 (images/fig3_clouds.png): <n> of the best pairs of cesium and of rubidium on both lines, for three initial temperatures, impure light, a field that scatters and several atoms in a site.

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
from scipy.interpolate import CubicSpline                          # noqa: E402
from core import constants as C, figures, motion as MO, optima, optimize as O, overview, pages, polarizability as P, structure as S, style, trap              # noqa: E402

CHAPTER, ROOT = 46, os.path.dirname(HERE)
IMAGES, RESULTS = os.path.join(HERE, "images"), os.path.join(HERE, "results")
ATOMS = {"87": dict(color=style.MUTED, name="⁸⁷Rb", shift=0), "85": dict(color=style.OKABE_ITO["orange"], name="⁸⁵Rb", shift=1), "133": dict(color=style.OKABE_ITO["bluish_green"], name="¹³³Cs", shift=2)}


def load(*names):
    return {n: O.load(RESULTS, n + ".json") for n in names if os.path.exists(os.path.join(RESULTS, n + ".json"))}


def rubidium():
    """what results/lines.json holds for cesium, for 87Rb"""
    a, U = P.at(), trap.depth_MHz()
    q = O.load(os.path.join(ROOT, "31_rubidium85", "results"), "levels.json")["87"]
    return dict(q, depth_uK=trap.depth_uK(), recoil_kHz={"D1": trap.recoil_kHz(C.D1["wavelength_nm"]), "D2": trap.recoil_kHz(C.D2["wavelength_nm"])}, gamma_MHz={"D1": C.D1["gamma_MHz"], "D2": C.D2["gamma_MHz"]},
                shift_over_depth={"D1": 1 - a.P12 / a.S, "D2": 1 - a.P32 / a.S, "D2 tensor": a.P32_tensor / a.S}, photons=P.scattering(1064.0, U)[0])


def atoms(d):
    return {"87": rubidium(), "133": d["lines"]}


RATIOS = (("depth", lambda q: q["depth_uK"]), ("axial frequency", lambda q: q["axial_kHz"]), ("recoil quanta per photon", lambda q: q["recoil_kHz"]["D2"] / q["axial_kHz"]), ("linewidth of the D2 line", lambda q: q["gamma_MHz"]["D2"]),
          ("shift of the D2 line over the depth", lambda q: q["shift_over_depth"]["D2"]), ("tensor shift over the depth", lambda q: q["shift_over_depth"]["D2 tensor"]),
          ("photons of the lattice", lambda q: q["photons"]))


def levels_figure(d):
    """(a) the excited hyperfine levels of both lines, to scale above the lowest one, (b) the properties of cesium in the lattice of the study over those of 87Rb and (c) the two-photon resonance of every Lambda system of the
    sigma+ probe and the sigma- control against the field, relative to that of the clock pair"""
    q = atoms(d)
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, 7.6 * style.CM))
    style.setup()
    ax, bx, cx = fig.add_axes([0.065, 0.14, 0.275, 0.74]), fig.add_axes([0.565, 0.14, 0.13, 0.74]), fig.add_axes([0.80, 0.14, 0.19, 0.74])
    x = 0
    for line, key in (("D1 line", "d1_MHz"), ("D2 line", "d2_MHz")):
        first = x
        for iso, look in ((i, ATOMS[i]) for i in ("87", "133")):
            v = q[iso][key]
            steps = [0.0] + list(np.cumsum(v if isinstance(v, list) else [v]))
            low = (1 if line == "D1 line" else 0) + look["shift"]
            for e in steps:
                ax.plot([x - 0.32, x + 0.32], [e, e], color=look["color"], lw=1.8, solid_capstyle="butt")
            groups = [[0]]
            for k in range(1, len(steps)):
                groups.append([k]) if steps[k] - steps[k - 1] > 80 else groups[-1].append(k)
            for g in groups:
                ax.text(x + 0.36, np.mean([steps[k] for k in g]), "%s′" % ", ".join("%d" % (low + k) for k in g), ha="left", va="center", fontsize=style.TEXT_MIN_PT)
            ax.text(x, -60, look["name"], ha="center", va="top", fontsize=style.TEXT_MIN_PT, color=look["color"])
            x += 1.0
        ax.text(0.5 * (first + x - 1.0), 1250, line, ha="center", va="bottom", fontsize=style.TICK_PT)
        x += 0.35
    ax.set(xlim=(-0.5, x - 0.5), ylim=(-150, 1240), xticks=[], ylabel="excited hyperfine levels (MHz)", yticks=range(0, 1201, 200))
    ax.spines["bottom"].set_visible(False)
    for i, (name, f) in enumerate(RATIOS):
        v = f(q["133"]) / f(q["87"])
        bx.text(-0.06, i, name, transform=bx.get_yaxis_transform(), ha="right", va="center", fontsize=style.TEXT_MIN_PT)
        bx.plot([1, v], [i, i], color=ATOMS["133"]["color"], lw=1.0, zorder=2)
        bx.plot([v], [i], ls="none", marker="o", ms=5, color=ATOMS["133"]["color"], zorder=3)
        bx.text(1.04, i, "%.2g" % v, transform=bx.get_yaxis_transform(), ha="left", va="center", fontsize=style.TEXT_MIN_PT)
    bx.axvline(1, color=style.MUTED, lw=0.8)
    bx.set(xscale="log", xlim=(0.3, 4), ylim=(len(RATIOS) - 0.5, -0.5), yticks=[], xlabel="¹³³Cs over ⁸⁷Rb")
    bx.set_xticks([0.5, 1, 2], ["0.5", "1", "2"])
    bx.xaxis.set_minor_formatter(style.plt.NullFormatter())
    bx.spines["left"].set_visible(False)
    wz = 1e-3 * q["133"]["axial_kHz"]
    cx.axhspan(-wz, wz, color=style.LIGHT, alpha=0.5, lw=0)
    B = np.linspace(0, 4, 5)
    for iso, look in ((i, ATOMS[i]) for i in ("87", "133")):
        slope = lambda g: q[iso]["slopes_MHz_G"]["%d,%+d" % tuple(g)]
        base = slope((2, 1)) - slope((1, -1))
        for a, b in q[iso]["lambda_systems"]:
            cx.plot(B, (slope(b) - slope(a) - base) * B, color=look["color"], lw=1.3, ls="-" if a[1] == -1 else style.DASHED)
        cx.plot([q[iso]["clock_field_G"]], [0], ls="none", marker="o", ms=5, color=look["color"], mfc="white", mew=1.3, zorder=5)
    cx.set(xlim=(0, 4), ylim=(-6.2, 6.2), xlabel="field along the fiber (G)", ylabel="two-photon resonance (MHz)")
    for a, letter, at in ((ax, "a", -0.16), (bx, "b", -1.75), (cx, "c", -0.25)):
        style.panel(a, letter, x=at, y=1.05)
    figures.save(fig, IMAGES, "fig1_levels", [os.path.join(RESULTS, "lines.json"), os.path.join(ROOT, "31_rubidium85", "results", "levels.json")])


def across_figure(d):
    """(a), (b) the distance of the narrow resonance of the clock pair from the red sideband against the distance from the axis, with its full width at half maximum, and (c) the rate from n = 1 to n = 0"""
    fig, (ax, bx, cx) = style.figure("two", 6.2, ncols=3)
    fig.subplots_adjust(left=0.068, right=0.985, bottom=0.18, top=0.90, wspace=0.36)
    q = d["across"]
    r = np.array(q["r_um"])
    for a, line, ls in ((ax, "D1", "-"), (bx, "D2", style.DASHED)):
        for iso in ("87", "133"):
            v, look = q[iso][line], ATOMS[iso]
            at, half = np.array(v["resonance_kHz"]), 0.5 * np.array(v["width_kHz"])
            a.fill_between(r, at - half, at + half, color=look["color"], alpha=0.22, lw=0)
            a.plot(r, at, color=look["color"], ls=ls, lw=style.DATA_PT, label=look["name"])
        a.axhline(0, color=style.INK, lw=0.8)
        a.set(xlim=(0, 16), ylim=(-150, 125), xlabel="distance from the axis (µm)", ylabel="resonance above the red sideband (kHz)", title="")
        a.text(0.97, 0.95, line + " line", transform=a.transAxes, ha="right", va="top", fontsize=style.TICK_PT)
        a.legend(loc="lower left", frameon=False, fontsize=style.TICK_PT)
    for iso in ("87", "133"):
        for line, ls in (("D1", "-"), ("D2", style.DASHED)):
            v = q[iso][line]["rates"]
            x, y = np.array(v["r_um"]), np.array(v["cooling"])
            fine = np.linspace(x[0], x[-1], 400)
            cx.plot(fine, np.exp(CubicSpline(x, np.log(np.maximum(y, 1e-3)))(fine)), color=ATOMS[iso]["color"], ls=ls, lw=style.DATA_PT, label="%s, %s line" % (ATOMS[iso]["name"], line))
    cx.set(yscale="log", xlim=(0, 16), ylim=(0.1, 60), xlabel="distance from the axis (µm)", ylabel="rate from n = 1 to n = 0 (ms⁻¹)")
    cx.legend(loc="lower left", frameon=False, fontsize=style.TEXT_MIN_PT, labelspacing=0.3)
    for a, letter in ((ax, "a"), (bx, "b"), (cx, "c")):
        style.panel(a, letter, x=0.0, y=1.02)
    figures.save(fig, IMAGES, "fig2_across", [os.path.join(RESULTS, "across.json")])


PAIRS = ("D1 stretched", "D1 clock 2", "D2 stretched", "D2 clock 2")
SHOWN = (("(one atom in a site, three starts)", [("colder", None, 0.0, 0.0), ("default", None, 0.0, 0.0), ("hotter", None, 0.0, 0.0)]), ("20 and 10 dB", [("default", 20.0, 0.0, 0.0), ("default", 10.0, 0.0, 0.0)]),
         ("field that scatters", [("default", None, 10.0, 0.0), ("default", None, 20.0, 0.0)]), ("1.4 and 14 partners", [("default", None, 0.0, 1.4), ("default", None, 0.0, 14.0)]))


def results_of(iso, pair):
    """{(start, extinction ratio, scatter, partners): (<n>, its error)} of the best pair of an atom: on the D1 line with the further tone of chapter 34, on the D2 line with four tones"""
    other = lambda folder, name: O.load(os.path.join(ROOT, folder, "results"), name + ".json")
    if iso == "85":                                                # from chapter 33, whose end pair takes the place of the clock pair. No end pair of 85Rb cools on the D2 line
        file = os.path.join(ROOT, "33_aom_light", "results", "vapors.json")
        rows = other("33_aom_light", "vapors")["85"].get(pair.replace("clock 2", "clock 1"), {}).get("rows", []) if os.path.exists(file) else []
        return {("default", r["extinction_dB"], r.get("scatter_mG", 0.0), r["partners"]): (r["n_window"], r["sem_window"]) for r in rows}
    if iso == "133":
        rows = overview.cesium_rows(os.path.dirname(ROOT), pair)
    elif pair.startswith("D2"):
        rows = other("32_free_tones", "clouds")["87"][pair] + [dict(r, start="default", extinction_dB=None, scatter_mG=0.0) for r in other("37_best_scheme", "together")[pair]]
        rows += [dict(r, start="default", scatter_mG=0.0) for r in other("14_polarization", "equal")["rows"] if r["name"] == pair.replace("clock 2", "clock") + ", AOMs"]          # the common search, which comes last and stands
    elif pair == "D1 clock 2":
        rows = other("34_cooling_channels", "toned")["87"]["rows"]
    else:                                                          # the stretched pair of the D1 line, here from its three starts and in chapter 33
        rows = O.load(RESULTS, "further.json").get("87Rb " + pair, []) if os.path.exists(os.path.join(RESULTS, "further.json")) else []
        rows = rows + [dict(r, start="default") for r in other("33_aom_light", "vapors")["87"].get(pair, {}).get("rows", [])]
    return {(r["start"], r["extinction_dB"], r["scatter_mG"], r.get("partners", 0.0) or 0.0): (r["n_window"], r["sem_window"]) for r in rows}


def clouds_figure(d):
    """<n> of the best pairs of both atoms. Every value has its light optimized for the condition"""
    fig, axes = style.figure("two", 7.4, ncols=4)
    fig.subplots_adjust(left=0.125, right=0.985, bottom=0.165, top=0.83, wspace=0.10)
    for (title, cases), a in zip(SHOWN, axes):
        for i, pair in enumerate(PAIRS):
            for iso, side in (("87", -0.24), ("85", 0.0), ("133", 0.24)):
                v = results_of(iso, pair)
                points = [v[c] for c in cases if c in v]
                if not points:
                    continue
                look, y = ATOMS[iso], i + side
                a.plot([points[0][0], points[-1][0]], [y, y], color=look["color"], lw=1.6, solid_capstyle="butt", zorder=2)
                marks = {1: "o", 2: "os", 3: "|o|"}[len(points)]
                for (n, e), m in zip(points, marks):
                    a.errorbar([n], [y], xerr=[e], color=look["color"], elinewidth=0.8, zorder=3)
                    a.plot([n], [y], ls="none", marker=m, ms=5 if m != "|" else 7, mew=1.4 if m == "|" else 0.8, color=look["color"], mfc="white" if m == "s" else look["color"], zorder=4)
        a.set(xscale="log", xlim=(0.0015, 0.09), ylim=(3.6, -0.6), xlabel="⟨n⟩")
        a.set_xticks([0.003, 0.01, 0.03], ["0.003", "0.01", "0.03"])
        a.xaxis.set_minor_formatter(style.plt.NullFormatter())
        a.set_yticks([])
        a.spines["left"].set_visible(False)
        for y in (0.5, 1.5, 2.5):
            a.axhline(y, color=style.LIGHT, lw=0.5, zorder=0)
    for i, pair in enumerate(PAIRS):
        axes[0].text(-0.05, i, "%s,\n%s pair" % (pair.split()[0], {"clock": "end"}.get(pair.split()[1], pair.split()[1])), transform=axes[0].get_yaxis_transform(), ha="right", va="center", fontsize=style.TICK_PT)
    for a, (letter, title) in zip(axes, zip("abcd", ("100/15 to 400/60 µK", "20 dB, 10 dB", "10 mG, 20 mG", "1.4 and 14 partners"))):
        style.panel(a, letter, x=0.0, y=1.02)
        a.text(0.55, 1.045, title, transform=a.transAxes, ha="center", va="center", fontsize=style.TICK_PT)
    for iso in ("87", "85", "133"):
        axes[0].plot([], [], color=ATOMS[iso]["color"], lw=1.6, marker="o", ms=5, label=ATOMS[iso]["name"])
    fig.legend(*axes[0].get_legend_handles_labels(), loc="upper center", ncol=3, frameon=False, fontsize=style.TICK_PT, bbox_to_anchor=(0.55, 1.0))
    figures.save(fig, IMAGES, "fig3_clouds", [os.path.join(RESULTS, n + ".json") for n in ("further", "clouds") if os.path.exists(os.path.join(RESULTS, n + ".json"))])


# the numbers of the pages ---------------------------------------------------------------------------------------------------------------------------------------------
two = lambda x: "%.*f" % (2 if x >= 0.095 else 3 if x >= 0.0095 else 4, x)
TAG = {"D1 stretched": "d1_stretched", "D1 clock 2": "d1_clock", "D2 stretched": "d2_stretched", "D2 clock 2": "d2_clock"}


def page_values(d):
    v = {}
    if "lines" in d:
        q = d["lines"]
        rb = rubidium()
        slope = q["slopes_MHz_G"]
        v.update(d1_MHz="%.0f" % q["d1_MHz"], d2_top="%.0f" % q["d2_MHz"][-1], deeper="%.1f" % (q["depth_uK"] / rb["depth_uK"]), depth="%.2f" % (1e-3 * q["depth_uK"]), axial="%.0f" % q["axial_kHz"],
                 shift_d1="%.1f" % q["shift_over_depth"]["D1"], shift_d2="%.1f" % q["shift_over_depth"]["D2"], systems={2: "two", 4: "four"}[len(q["lambda_systems"])], clock_field="%.2f" % q["clock_field_G"],
                 slope_end="%.1f" % abs(slope["2,-1"] - slope["1,-3"]), slope_stretched="%.1f" % abs(slope["2,+3"] - slope["1,+3"]), photons="%.1f" % q["photons"], photons_87="%.1f" % rb["photons"])
    if "across" in d:
        q, r = d["across"], np.array(d["across"]["r_um"])
        inside = r <= 15
        cs, rb = (np.array(q[iso]["D1"]["resonance_kHz"]) for iso in ("133", "87"))
        v.update(cs_most="%.0f" % np.max(np.abs(cs[inside])), rb_axis="%.0f" % rb[0], rb_edge="%.0f" % -rb[-1], cs_S="%.0f" % q["133"]["D1"]["terms"]["others_kHz"], rb_S="%.0f" % -q["87"]["D1"]["terms"]["others_kHz"],
                 cs_ratio="%.2f" % (q["133"]["D1"]["terms"]["moved_MHz"] / q["133"]["D1"]["terms"]["Delta_MHz"]), rb_ratio="%.2f" % (q["87"]["D1"]["terms"]["moved_MHz"] / q["87"]["D1"]["terms"]["Delta_MHz"]),
                 cs_most_d2="%.0f" % np.max(np.abs(np.array(q["133"]["D2"]["resonance_kHz"])[r <= 14])), rb_most_d2="%.0f" % np.max(np.abs(np.array(q["87"]["D2"]["resonance_kHz"])[r <= 14])))
    if "collisions" in d:
        q = d["collisions"]
        at = dict(zip(q["energies_uK"], q["cross_section_um2"]))
        per_us, after = optima.struck(1.0)                          # those of 87Rb
        v.update(met="%.1f" % (1e3 * q["per_ms"]), quanta="%.1f" % q["mean_quanta"], met_87="%.1f" % (1e6 * per_us), quanta_87="%.1f" % (after @ np.arange(len(after))),
                 sigma_ratio="%.0f" % (at[20.0] / at[200.0]), sigma_20="%.1f" % (1e3 * at[20.0]), sigma_200="%.1f" % (1e5 * at[200.0]), density="%.1f" % (100 * q["density_um3"]),
                 **{"relaxed_" + end: "%.1f" % (100 * k * 1e12 * q["density_um3"] * 14 * 0.01) for end, k in (("lo", 1e-12), ("hi", 2e-12))})          # per cent in 10 ms with 14 partners, for a coefficient in cm3/s
    if "searches" in d:
        v.update({"four_" + TAG[p]: two(d["searches"]["133"][p]["n"]) for p in PAIRS})
    for iso, mark in (("133", "cs"), ("87", "rb"), ("85", "rb85")):
        for pair in PAIRS:
            for (start, dB, scatter, partners), (n, e) in results_of(iso, pair).items():
                v["%s_%s_%s" % (mark, TAG[pair], "%s%s%s%s" % ({"default": "", "colder": "cold", "hotter": "hot"}[start], "" if dB is None else "%gdB" % dB, "%gmG" % scatter if scatter else "", "%gp" % partners if partners else "") or "pure")] = two(n)
    if "finer" in d:
        for r in d["finer"]["rows"]:
            v["%s_%s" % ("finer" if r["finer"] else "base", TAG[r["case"]])] = "%.4f ± %.4f" % (r["n_window"], max(r["sem_window"], 1e-4))
        a, b = ({r["case"]: r for r in d["finer"]["rows"] if r["finer"] == f} for f in (False, True))
        lead = {c: (b[c]["n_window"] / a[c]["n_window"], np.hypot(b[c]["sem_window"], a[c]["sem_window"]) / a[c]["n_window"]) for c in a}
        v["finer_rise"] = "%.0f ± %.0f" % (100 * (lead["D2 stretched"][0] - 1), 100 * lead["D2 stretched"][1])
    return {k.replace(".", "_"): x for k, x in v.items()}


def data_block(d):
    """Table 46.1: the data of both atoms"""
    a, b = rubidium(), d["lines"]
    line = lambda name, f: "| %s | %s | %s |" % (name, f(a), f(b))
    return "\n".join(["| Quantity | ⁸⁷Rb | ¹³³Cs |", "|---|---|---|", "| nuclear spin I | 3/2 | 7/2 |", line("interval of the ground level (MHz)", lambda q: "%.2f" % q["ground_MHz"]),
                      line("interval of the upper level of the D1 line (MHz)", lambda q: "%.2f" % q["d1_MHz"]), line("intervals of the upper level of the D2 line (MHz)", lambda q: ", ".join("%.2f" % e for e in q["d2_MHz"])),
                      line("natural linewidths of the D1 and D2 lines (MHz)", lambda q: "%.3f, %.3f" % (q["gamma_MHz"]["D1"], q["gamma_MHz"]["D2"])), line("ground sublevels", lambda q: "%d" % q["sublevels"]),
                      line("field of the clock pair (G)", lambda q: "%.3f" % q["clock_field_G"]), line("depth of the lattice of 0.5 W (µK)", lambda q: "%.0f" % q["depth_uK"]), line("its axial frequency (kHz)", lambda q: "%.0f" % q["axial_kHz"]),
                      line("shift of the D1 and D2 lines over the depth", lambda q: "%.2f, %.2f" % (q["shift_over_depth"]["D1"], q["shift_over_depth"]["D2"])), line("lattice photons that an atom scatters in a second", lambda q: "%.1f" % q["photons"])])


def settings_block(d):
    """Table 46.2: the settings of the clouds of cesium in pure light"""
    minus, rows = lambda s: s.replace("-", "−"), {}
    for p in PAIRS:
        for r in overview.cesium_rows(os.path.dirname(ROOT), p):          # the last one stands
            if (r["start"], r["extinction_dB"], r["scatter_mG"], r.get("partners", 0.0) or 0.0) == ("default", None, 0.0, 0.0):
                rows[p] = r["x"]
    line = lambda name, f: "| %s | %s |" % (name, " | ".join(minus(f(rows[p])) for p in rows))
    tone = lambda k, f: lambda x: f(x[k]) if len(x) > k else "–"
    return "\n".join(["| Setting | %s |" % " | ".join("%s, %s pair" % (p.split()[0], {"clock": "end"}.get(p.split()[1], p.split()[1])) for p in rows), "|---" * (1 + len(rows)) + "|", line("detuning of the pair Δ/2π", lambda x: "%.0f MHz" % 10 ** x[0]),
                      line("probe ratio Ω_p/Ω_c", lambda x: "%.3f" % 10 ** x[1]), line("offset of the narrow resonance ε/2π", lambda x: "%+.0f kHz" % x[2]), line("two-photon detuning δ_eff/2π", lambda x: "%+.0f kHz" % x[3]),
                      line("magnetic field B", lambda x: "%.1f G" % x[4]), line("detuning of the pump", lambda x: "%+.0f MHz" % x[5]), line("its reduced Rabi frequency", lambda x: "%.1f MHz" % 10 ** x[6]),
                      line("detuning of the repumper", lambda x: "%+.0f MHz" % x[7]), line("its reduced Rabi frequency", lambda x: "%.1f MHz" % 10 ** x[8]), line("detuning of the further tone", tone(9, lambda y: "%+.0f MHz" % y)),
                      line("its reduced Rabi frequency", tone(10, lambda y: "%.0f MHz" % 10 ** y))])


def page_content():
    d = load(*FILES)
    values, blocks = page_values(d), dict(data=data_block(d), settings=settings_block(d))
    contents = lambda page: pages.contents_block(os.path.join(HERE, page))
    return pages.restrict(HERE, {"README.md": (dict(nav=pages.nav_block(HERE, "README.md")), values),
                                 "APPENDIX.md": (dict(nav=pages.nav_block(HERE, "APPENDIX.md"), contents=contents("APPENDIX.md"), **blocks), values),
                                 "VALIDATION.md": (dict(nav=pages.nav_block(HERE, "VALIDATION.md"), contents=contents("VALIDATION.md")), values)})


FILES = ("lines", "searches", "clouds", "across", "further", "collisions", "finer")
FIGURES = {"levels": (levels_figure, ("lines",)), "across": (across_figure, ("across",)), "clouds": (clouds_figure, ("further", "clouds"))}

if __name__ == "__main__":
    if sys.argv[1:] == ["check"]:                                  # for checks.py, whose own process holds cesium
        from core import chapter
        from core.checks import finish
        chapter.refinement(HERE, page_content())
        finish()
        sys.exit()
    data = load(*FILES)
    for name, (make, needs) in FIGURES.items():
        if name in sys.argv[1:] or (not sys.argv[1:] and all(k in data for k in needs)):
            make(data)
    if not sys.argv[1:]:
        pages.sync_all(HERE, page_content())
