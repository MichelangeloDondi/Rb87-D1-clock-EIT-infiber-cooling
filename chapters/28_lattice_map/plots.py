"""The figures of chapter 28 and the generated parts of its pages, all from the files in results/ that run.py writes:

    python plots.py

Fig. 28.1 (images/fig1_photons.png): the photons that the atoms scatter from the lattice, and the clouds with these photons many times more often.
Fig. 28.2 (images/fig2_design.png): the map of the design to build now, <n> and the share of the atoms of the core that end in the axial ground level.
Fig. 28.3 (images/fig3_others.png): the same maps for the three other clouds.
Fig. 28.4 (images/fig4_shifts.png): the two clouds of the D2 line at 1064 nm, and what each light shift does to them.
Fig. 28.5 (images/fig5_settings.png): the searched settings against the depth of the lattice.
Fig. 28.6 (images/fig6_longer.png): clouds followed for 50 ms.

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
from core import constants as C, figures, motion as MO, optimize as O, pages, polarizability as PZ, structure, style, trap          # noqa: E402
from core.lattice_photons import spin_shares                       # noqa: E402
from core.lattice_maps import bar, best, draw_map, grid, key, share          # noqa: E402
import run                                                         # noqa: E402

CHAPTER = 28
IMAGES = os.path.join(HERE, "images")
RESULTS = run.RESULTS
NAMES = {"D2 tone": "D2 line, clock pair, second EOM tone", "D1": "D1 line, clock pair, no pump", "D2 stretched": "D2 line, stretched pair", "D1 stretched": "D1 line, stretched pair"}
LOOK = {"D2 tone": dict(color=style.COLOR["D2 line"], marker="s", mfc="white", ls=style.DASHED), "D1": dict(color=style.INK, marker="D", mfc="white", ls=style.DASHED),
        "D2 stretched": dict(color=style.COLOR["D2 line"], marker="s"), "D1 stretched": dict(color=style.OKABE_ITO["vermilion"], marker="o")}
TAG = {"D2 tone": "d2_tone", "D1": "d1", "D1 stretched": "d1_stretched", "D2 stretched": "d2_stretched"}
STARTS = {"200/30": "", "400/60": "_400_60", "100/15": "_100_15"}
two = pages.plain


def load():
    """the results that exist, by the stage and the start"""
    return {(stage, start): O.load(RESULTS, stage + tag + ".json") for stage in ("photons", "numerics", "anchors", "lattices", "shifts", "longer", "carried") for start, tag in STARTS.items() if os.path.exists(os.path.join(RESULTS, stage + tag + ".json"))}


def design_figure(d, start="200/30", name="D2 tone", file="fig2_design"):
    rows = d["lattices", start]["clouds"][name]
    fig, axs = style.figure("two", 7.2, ncols=2)
    fig.subplots_adjust(left=0.07, right=0.965, bottom=0.155, top=0.875, wspace=0.30)
    for ax, what, letter in zip(axs, ("n", "share"), "ab"):
        bar(fig, draw_map(ax, rows, what), what, ax=ax, pad=0.03)
        ax.set(xlabel="wavelength of the lattice (nm)", ylabel="power of each beam (W)")
        style.panel(ax, letter, x=-0.10, y=1.02)
    key(fig, loc="upper center", ncol=3)
    figures.save(fig, IMAGES, file, [os.path.join(RESULTS, "lattices%s.json" % STARTS[start])])


def others_figure(d, start="200/30", file="fig3_others"):
    rows = d["lattices", start]["clouds"]
    figures.save(grid(rows, [n for n in run.CLOUDS[1:] if n in rows], NAMES), IMAGES, file, [os.path.join(RESULTS, "lattices%s.json" % STARTS[start])])


def photons_figure(d):
    fig, (ax, bx) = style.figure("two", 6.4, ncols=2)
    fig.subplots_adjust(left=0.08, right=0.985, bottom=0.17, top=0.79, wspace=0.26)
    nm, U0, red = np.linspace(805, 1064, 131), trap.depth_MHz(run.STUDY_W), style.COLOR["lattice light"]
    ratio = np.array([PZ.at(float(v)).S / PZ.at(run.STUDY_NM).S for v in nm])
    same = np.array([PZ.scattering(float(v), U0) for v in nm])
    ax.plot(nm, same[:, 0] * ratio, color=red, lw=1.6, label="0.5 W per beam")
    ax.plot(nm, same[:, 0], color=red, lw=1.6, ls=style.DASHED, label="depth of the study")
    ax.plot(nm, same[:, 1] * ratio, color=style.INK, lw=1.2, ls=style.DOTTED, label="0.5 W, through the spin")
    ax.axhline(100, color=style.MUTED, lw=style.FRAME_PT, zorder=0)
    ax.text(1058, 115, "one photon in 10 ms", ha="right", va="bottom", fontsize=style.TEXT_MIN_PT, color=style.MUTED)
    ax.set(yscale="log", xlim=(805, 1064), ylim=(0.01, 2000), xlabel="wavelength of the lattice (nm)", ylabel="photons per second")
    ax.set_yticks([0.01, 0.1, 1, 10, 100, 1000], ["0.01", "0.1", "1", "10", "100", "1000"])
    for name, rows in d["photons", "200/30"]["clouds"].items():
        q = sorted((r for r in rows if r["wavelength_nm"] == 852.0), key=lambda r: r["photons"])
        x = [0.2] + [r["photons"] for r in q[1:]]
        bx.errorbar(x, [best(r)["n_window"] for r in q], yerr=[best(r)["sem_window"] for r in q], lw=1.2, ms=4.2, elinewidth=0.8, label=NAMES[name], **LOOK[name])
    bx.set(xscale="log", yscale="log", xlim=(0.12, 1900), ylim=(0.004, 0.4), xlabel="rate of the photons / its value at 852 nm, 0.5 W", ylabel="⟨n⟩ from 7 to 10 ms")
    bx.set_xticks([0.2, 1, 10, 100, 1000], ["0", "1", "10", "100", "1000"])
    bx.set_yticks([0.01, 0.1], ["0.01", "0.1"])
    bx.xaxis.set_minor_formatter(style.plt.NullFormatter())
    fig.legend(*ax.get_legend_handles_labels(), loc="upper left", bbox_to_anchor=(0.06, 1.0), ncol=1, frameon=False, fontsize=style.TEXT_MIN_PT, handlelength=2.6)
    fig.legend(*bx.get_legend_handles_labels(), loc="upper right", bbox_to_anchor=(0.995, 1.0), ncol=1, frameon=False, fontsize=style.TEXT_MIN_PT, handlelength=2.6)
    for a, letter in ((ax, "a"), (bx, "b")):
        style.panel(a, letter, x=-0.09, y=1.03)
    figures.save(fig, IMAGES, "fig1_photons", [os.path.join(RESULTS, "photons.json")])


CASES = {"whole": ("the whole model", dict(color=style.INK, marker="o", ls="-")),
         "unmixed": ("without the mixing by the tensor light shift", dict(color=style.OKABE_ITO["blue"], marker="^", ls=style.DASHED)),
         "shifts": ("with the light shifts of a lattice at %.0f nm" % run.SHIFTED_NM, dict(color=style.OKABE_ITO["vermilion"], marker="s", ls=style.DOTTED))}


def shifts_figure(d):
    fig, axs = style.figure("two", 6.2, ncols=2, sharey=True)
    fig.subplots_adjust(left=0.075, right=0.985, bottom=0.175, top=0.83, wspace=0.08)
    for ax, name, letter in zip(axs, ("D2 tone", "D2 stretched"), "ab"):
        for what, (label, look) in CASES.items():
            q = sorted((r for r in d["shifts", "200/30"]["clouds"] if (r["cloud"], r["what"]) == (name, what)), key=lambda r: r["power_W"])
            ax.errorbar([r["power_W"] for r in q], [best(r)["n_window"] for r in q], yerr=[best(r)["sem_window"] for r in q], ms=4.4, lw=1.3, elinewidth=0.8, label=label, **look)
        ax.set(xscale="log", yscale="log", xlim=(0.45, 2.2), ylim=(0.005, 1.0), xlabel="power of each beam at 1064 nm (W)")
        ax.set_xticks([0.5, 1, 2], ["0.5", "1", "2"])
        ax.set_yticks([0.01, 0.1, 1], ["0.01", "0.1", "1"])
        ax.xaxis.set_minor_formatter(style.plt.NullFormatter())
        ax.set_title(NAMES[name].replace(", second EOM tone", ""), fontsize=style.LABEL_PT, pad=4)
        style.panel(ax, letter, x=-0.10 if letter == "a" else -0.03, y=1.02)
    axs[0].set_ylabel("⟨n⟩ from 7 to 10 ms")
    fig.legend(*axs[0].get_legend_handles_labels(), loc="upper center", ncol=3, frameon=False, fontsize=style.TICK_PT, handlelength=2.6)
    figures.save(fig, IMAGES, "fig4_shifts", [os.path.join(RESULTS, "shifts.json")])


SETTINGS = ((0, "Δ/2π (MHz)", lambda x: 10 ** x), (1, "Ω$_p$/Ω$_c$", lambda x: 10 ** x), (2, "ε/2π (kHz)", lambda x: x), (3, "δ$_{eff}$/2π (kHz)", lambda x: x))


def settings_figure(d, start="200/30"):
    fig, axs = style.figure("two", 6.0, ncols=4)
    fig.subplots_adjust(left=0.065, right=0.99, bottom=0.18, top=0.79, wspace=0.42)
    marks = {1064.0: "o", 900.0: "s", 830.0: "^"}
    for ax, (i, label, take), letter in zip(axs, SETTINGS, "abcd"):
        for name, rows in d["anchors", start]["clouds"].items():
            look = {k: v for k, v in LOOK[name].items() if k in ("color", "ls")}
            for nm, mark in marks.items():
                q = sorted((r for r in rows if r["wavelength_nm"] == nm), key=lambda r: r["depth_uK"])
                ax.plot([1e-3 * r["depth_uK"] for r in q], [take(r["x"][i]) for r in q], marker=mark, ms=3.4, lw=0.8, mfc="white", **look)
        ax.set(xscale="log", xlim=(0.1, 6), xlabel="depth (mK)", ylabel=label)
        ax.set_xticks([0.1, 1], ["0.1", "1"])
        style.panel(ax, letter, x=-0.18, y=1.02)
    clouds = [Line2D([], [], lw=1.2, label=NAMES[n], color=LOOK[n]["color"], ls=LOOK[n].get("ls", "-")) for n in d["anchors", start]["clouds"]]
    lattices = [Line2D([], [], color=style.MUTED, marker=m, mfc="white", ms=3.8, ls="none", label="%g nm" % nm) for nm, m in marks.items()]
    rows = [h for pair in zip(clouds, lattices) for h in pair] + clouds[len(lattices):]          # the clouds above, the wavelengths below
    fig.legend(handles=rows, loc="upper center", ncol=4, frameon=False, fontsize=style.TEXT_MIN_PT, columnspacing=1.6, handlelength=2.4)
    figures.save(fig, IMAGES, "fig5_settings", [os.path.join(RESULTS, "anchors.json")])


def longer_figure(d, start="200/30"):
    names = [n for n in run.CLOUDS if d["longer", start]["clouds"].get(n)]
    fig, axs = style.figure("two", 6.4, ncols=len(names), sharey=True, squeeze=False)
    fig.subplots_adjust(left=0.07, right=0.99, bottom=0.17, top=0.80, wspace=0.07)
    colors, shade = style.plt.get_cmap("plasma"), lambda uK: 0.9 * np.clip(np.log(uK / run.DEPTHS_UK[0]) / np.log(run.DEPTHS_UK[1] / run.DEPTHS_UK[0]), 0, 1)
    for ax, name, letter in zip(axs[0], names, "abcd"):
        for q in sorted(d["longer", start]["clouds"][name], key=lambda q: q["depth_uK"]):
            s = q["clouds"][0]
            c = colors(shade(q["depth_uK"]))
            here = (q["wavelength_nm"], q["power_W"]) == (run.STUDY_NM, run.STUDY_W)
            ax.plot(1e-3 * np.array(s["times_us"]), s["n_t"], color=style.INK if here else c, lw=2.0 if here else 1.0)
        ax.set(xscale="log", yscale="log", xlim=(1, 50), ylim=(0.004, 2), xlabel="time (ms)")
        ax.set_xticks([1, 3, 10, 30], ["1", "3", "10", "30"])
        ax.set_title(NAMES[name].split(", ")[0] + ", " + NAMES[name].split(", ")[1], fontsize=style.LABEL_PT, pad=4)
        ax.xaxis.set_minor_formatter(style.plt.NullFormatter())
        style.panel(ax, letter, x=0.0 if letter != "a" else -0.10, y=1.02)
    axs[0, 0].set_ylabel("⟨n⟩")
    axs[0, 0].set_yticks([0.01, 0.1, 1], ["0.01", "0.1", "1"])
    fig.legend(handles=[Line2D([], [], color=style.INK, lw=2.0, label="lattice of the study")] + [Line2D([], [], color=colors(shade(1e3 * mK)), lw=1.2, label="%g mK" % mK) for mK in (0.12, 0.5, 2.0)],
               loc="upper center", ncol=4, frameon=False, fontsize=style.TICK_PT)
    figures.save(fig, IMAGES, "fig6_longer", [os.path.join(RESULTS, "longer.json")])


FIGURES = {"fig1_photons": (photons_figure, "photons"), "fig2_design": (design_figure, "lattices"), "fig3_others": (others_figure, "lattices"), "fig4_shifts": (shifts_figure, "shifts"), "fig5_settings": (settings_figure, "anchors"),
           "fig6_longer": (longer_figure, "longer")}


# the numbers of the pages ---------------------------------------------------------------------------------------------------------------------
def of(rows, nm, power_W):
    return next(q for q in rows if (q["wavelength_nm"], q["power_W"]) == (nm, power_W))


def late(s):
    """the change of <n> from 10 to 50 ms over its standard error"""
    n, e = dict(zip(s["times_us"], s["n_t"])), dict(zip(s["times_us"], s["sem_t"]))
    return abs(n[5e4] - n[1e4]) / np.hypot(e[1e4], e[5e4])


def page_values(d):
    """the photons of the lattice at three wavelengths, the clouds with more of them, and of each cloud the lattice of the study, the coldest one, the one with the most atoms in the ground level
    and the change in 50 ms"""
    U0, eta = trap.depth_MHz(run.STUDY_W), MO.LATTICE.eta_t
    recoil_uK = C.H ** 2 / (2 * C.MASS * (1e-9 * run.STUDY_NM) ** 2) / C.KB * 1e6
    v = dict( wavelengths="%d" % len(run.WAVELENGTHS_NM), powers="%d" % len(run.POWERS_W), lattices="%d" % len(run.shown()),
             least_depth="%.0f" % run.DEPTHS_UK[0], most_depth="%.1f" % (1e-3 * run.DEPTHS_UK[1]), full_mK="%.1f" % (1e-3 * run.FULL_UK), quanta_study=two(0.4 * eta ** 2), radial_uK=two(0.6 * recoil_uK))
    for nm in (1064, 852, 830, 810):
        grow = PZ.at(float(nm)).S / PZ.at(run.STUDY_NM).S
        rate, change = PZ.scattering(float(nm), U0)
        v.update({"rate_%d" % nm: two(rate * grow), "rate_depth_%d" % nm: two(rate), "in10_%d" % nm: two(1e-2 * rate * grow), "in50_%d" % nm: two(5e-2 * rate * grow), "spin_%d" % nm: "%.1f" % (100 * change / rate) if change / rate < 0.02 else "%.0f" % (100 * change / rate),
                  "depth_mK_%d" % nm: two(1e-3 * trap.depth_uK(run.STUDY_W) * grow)})
    z, y = spin_shares()                                            # after the cooling, at the power of the study: the heating of a cold atom, and the time until a photon takes it out of |1,-1>
    i = structure.STATES.index((1, -1))
    leaves = 1 - 0.5 * (z[i, i] + y[i, i])
    stay = lambda r: 1 / (PZ.scattering(r["wavelength_nm"], r["depth_uK"] * trap.depth_MHz() / trap.depth_uK())[1] * leaves)          # s, in the lattice of the row r
    for nm in (1064, 852):
        grow = PZ.at(float(nm)).S / PZ.at(run.STUDY_NM).S
        rate, change = (grow * q for q in PZ.scattering(float(nm), U0))
        eta2 = eta ** 2 * (run.STUDY_NM / nm) / np.sqrt(grow)       # the recoil energy over the axial frequency of this lattice
        v.update({"heat_%d" % nm: two(rate * 0.4 * eta2), "stay_%d" % nm: "%.0f" % float("%.1g" % (1 / (change * leaves)))})
    q = d.get(("photons", "200/30"))
    if q:
        for name, rows in q["clouds"].items():
            for nm in (1064.0, 852.0):
                mine = sorted((r for r in rows if r["wavelength_nm"] == nm), key=lambda r: r["photons"])
                v.update({"ph_%g_%g_%s" % (nm, r["photons"], TAG[name]): two(best(r)["n_window"]) for r in mine})
        change = [abs(best(of1)["n_window"] / best(of0)["n_window"] - 1) for rows in q["clouds"].values() for nm in (1064.0, 852.0)
                  for of0, of1 in [[next(r for r in rows if r["wavelength_nm"] == nm and r["photons"] == k) for k in (0.0, 1.0)]]]
        v["ph_most"] = "%.0f" % np.ceil(100 * max(change))
        for k in (100.0, 1000.0):                                   # the rise of <n> at 852 nm with k times the photons
            rise = [best(next(r for r in rows if (r["wavelength_nm"], r["photons"]) == (852.0, k)))["n_window"] / best(next(r for r in rows if (r["wavelength_nm"], r["photons"]) == (852.0, 0.0)))["n_window"]
                    for rows in q["clouds"].values()]
            v.update({"ph_lo_%g" % k: "%.1f" % min(rise), "ph_hi_%g" % k: "%.1f" % max(rise), "ph_rise_%g" % k: "%.0f" % (100 * (max(rise) - 1))})
    q = d.get(("numerics", "200/30"))
    if q:
        for r in q["clouds"]:
            v["%s_%s" % ("fine" if r["fine"] else "coarse", TAG[r["cloud"]])] = two(best(r)["n_window"])
    q = d.get(("carried", "200/30"))
    if q:                                                           # the atoms that arrive in the core, and how many more than in the lattice of the study
        rows = q["lattices"]
        arrive = lambda r: r["captured"] * r["carried"] * r["followed"]
        here = of(rows, run.STUDY_NM, run.STUDY_W)
        v.update({"more_%g" % r["wavelength_nm"]: "%.1f" % (arrive(r) / arrive(here)) for r in rows if r is not here}, arrive_lo="%.0f" % min(r["radial_uK"] for r in rows), arrive_hi="%.0f" % max(r["radial_uK"] for r in rows),
                 arrive_z_lo="%.0f" % min(r["axial_uK"] for r in rows), arrive_z_hi="%.0f" % max(r["axial_uK"] for r in rows), arrive_followed="%.0f" % np.floor(100 * min(r["followed"] for r in rows)))
    q = d.get(("shifts", "200/30"))
    for r in q["clouds"] if q else ():                              # at 1064 nm, by the power: the whole model, without the mixing by the tensor light shift, and with the light shifts of 900 nm
        v["%s_%g_%s" % (r["what"], r["power_W"], TAG[r["cloud"]])] = two(best(r)["n_window"])
    for start, label in STARTS.items():
        q = d.get(("lattices", start))
        for name, rows in (q["clouds"] if q else {}).items():
            tag = TAG[name] + label
            low, here = min(rows, key=lambda r: best(r)["n_window"]), of(rows, run.STUDY_NM, run.STUDY_W)
            most = max((r for r in rows if best(r)["n_window"] <= best(here)["n_window"]), key=share)          # the most atoms in the ground level at an <n> that is no higher than in the study
            v.update({"low_n_" + tag: two(best(low)["n_window"]), "low_nm_" + tag: "%.0f" % low["wavelength_nm"], "low_W_" + tag: "%g" % low["power_W"], "low_mK_" + tag: two(1e-3 * low["depth_uK"]),
                      "study_n_" + tag: two(best(here)["n_window"]), "study_share_" + tag: "%.0f" % (100 * share(here)), "most_share_" + tag: "%.0f" % (100 * share(most)), "most_nm_" + tag: "%.0f" % most["wavelength_nm"],
                      "most_W_" + tag: "%g" % most["power_W"], "most_n_" + tag: two(best(most)["n_window"]), "most_mK_" + tag: two(1e-3 * most["depth_uK"]), "low_share_" + tag: "%.0f" % (100 * share(low)),
                      "worst_n_" + tag: two(max(best(r)["n_window"] for r in rows))})
        if q and start == "200/30":
            v.update({"map_%g_%s" % (r["power_W"], TAG[name]): two(best(r)["n_window"]) for name, rows in q["clouds"].items() for r in rows if r["wavelength_nm"] == run.STUDY_NM})          # at 1064 nm, by the power
            v.update({"deep_%g_d2_tone" % nm: two(best(max((r for r in q["clouds"]["D2 tone"] if r["wavelength_nm"] == nm), key=lambda r: r["depth_uK"]))["n_window"]) for nm in run.WAVELENGTHS_NM})
            pairs = [r for rows in q["clouds"].values() for r in rows if len(r["clouds"]) > 1]
            v["near_better"] = "%.0f percent" % (100 * np.mean([r["low"] == 1 for r in pairs]))
            pair = min(q["clouds"]["D2 stretched"], key=lambda r: best(r)["n_window"])          # the circular part of the light of its coldest lattice acts as a field on the stretched pair
            mG = 10 * abs(structure.circular_field_G(pair["depth_uK"] * trap.depth_MHz() / trap.depth_uK(), pair["wavelength_nm"]))
            cold = min(q["clouds"]["D2 tone"], key=lambda r: best(r)["n_window"])               # the time until a photon of the coldest lattice of the design takes an atom out of |1,-1>
            v.update(vector_pair="%.0f" % mG, stokes_pair="%.3f" % (0.01 * 10 / mG),
                     stay_low="%.1g" % stay(cold))
            at852 = of(q["clouds"]["D2 tone"], 852.0, 0.25)
            lowest = [min(best(r)["n_window"] for r in q["clouds"]["D2 tone"] if r["wavelength_nm"] == nm) for nm in run.WAVELENGTHS_NM if nm != run.STUDY_NM]          # of each shorter wavelength
            v.update(n_852=two(best(at852)["n_window"]), stay_852_0=("%.1g" % stay(at852)), valley_lo=two(min(lowest)), valley_hi=two(max(lowest)))
            v["cooling_photons"] = "%.0f" % float("%.1g" % np.mean([best(of(rows, run.STUDY_NM, run.STUDY_W))["photons"] for rows in q["clouds"].values()]))
        q = d.get(("longer", start))
        if q:
            v["long_sigma" + label] = "%.1f" % max(late(r["clouds"][0]) for rows in q["clouds"].values() for r in rows)
        for name, rows in (q["clouds"] if q else {}).items():
            here = [r for r in rows if (r["wavelength_nm"], r["power_W"]) == (run.STUDY_NM, run.STUDY_W)]
            if here:
                s = here[0]["clouds"][0]
                n = dict(zip(s["times_us"], s["n_t"]))
                v.update({"long_%g_%s" % (1e-3 * t, TAG[name] + label): two(n[t]) for t in (1e4, 2e4, 5e4)})
                v.update({"long_lost_%g_%s" % (1e-3 * t, TAG[name] + label): "%.0f" % (100 * (1 - k)) for t, k in zip(s["times_us"], s.get("kept_t", ())) if t in (1e4, 5e4)})
    return v


def page_content():
    d = load()
    values = page_values(d)
    contents = lambda page: pages.contents_block(os.path.join(HERE, page))
    return pages.restrict(HERE, {"README.md": (dict(nav=pages.nav_block(HERE, "README.md")), values),
                                 "APPENDIX.md": (dict(nav=pages.nav_block(HERE, "APPENDIX.md"), contents=contents("APPENDIX.md")), values),
                                 "VALIDATION.md": (dict(nav=pages.nav_block(HERE, "VALIDATION.md"), contents=contents("VALIDATION.md")), values)})


if __name__ == "__main__":
    d = load()
    for name, (draw, needs) in FIGURES.items():
        if (not sys.argv[1:] or name in sys.argv[1:]) and (needs, "200/30") in d:
            draw(d)
    if not sys.argv[1:]:
        pages.sync_all(HERE, page_content())
