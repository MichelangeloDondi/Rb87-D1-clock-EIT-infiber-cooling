"""The figures of the first page that show results of several chapters side by side, all from the files that the chapters and the tools store:

    designs_figure(root)        images/designs.png       the light of the three designs, and their <n> with an error of the field along the fiber
    clouds_figure(root)         images/clouds.png        <n> of the ten final clouds, what the Raman pulse reads of them, and the atoms that reach the axial ground level
    limits_figure(root)         images/limits.png        by how much each source of residual heat raises <n>
    conditions_figure(root)     images/conditions.png    the configurations of the D2 line with one condition of the apparatus changed at a time, with the light optimized for each
"""
import json
import os
import re
import sys
import textwrap
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.special import j0
from matplotlib.lines import Line2D
from matplotlib.patches import Circle, Ellipse, FancyBboxPatch, Rectangle
import config
from . import keep, optimize as O, pages, places, polarizability, structure, style, trap
from . import level_scheme as LS
from .figures import _sci_text, designs, optics_axes, row_names, save

INK, SMALL = {"D1": style.COLOR["master equation"], "D2": style.COLOR["D2 line"]}, dict(fontsize=style.TEXT_MIN_PT)
LOOKS = {"now": dict(color=INK["D2"], ls="-", marker="s"), "model": dict(color=INK["D1"], ls=style.DASHED, marker="o", mfc="white"), "later": dict(color=INK["D1"], ls="-", marker="D")}

DESIGNS = {"now": "to build now, on the D2 line", "model": "the model system, on the D1 line", "later": "for the long term, on both lines"}

def _load(root, chapter, name):
    return O.load(os.path.join(places.folder(root, chapter), "results"), name)

def now_row(root):
    """the clock pair of the design to build now in pure light, with its light optimized (chapter 14) and its AOM driven at 134 MHz"""
    return next(r for r in _load(root, "14_polarization", "equal.json")["rows"] if r["name"] == "D2 clock, EOM" and r["extinction_dB"] is None)


def field_errors(root):
    """{design: [(error of the field along the fiber in G, <n> between 7 and 10 ms, its standard error)]} with every tone held"""
    row = lambda r: (r["error_G"], r["n_window"], r["sem_window"])
    q = _load(root, "12_pump_laser", "field.json")["lines"]["D1"]
    base = min((r for r in q if r["name"] == "with the pump"), key=lambda r: abs(r["B_G"] - 3.229))
    later = [(r["B_G"] - base["B_G"], r["n_window"], r["sem_window"]) for r in q if r["name"] == "tones held"] + [(0.0, base["n_window"], base["sem_window"])]
    light = now_row(root)
    here = [row(r) for r in _load(root, "24_tolerances", "now.json")["field"]] + [(0.0, light["n_window"], light["sem_window"])]
    return {k: sorted(v) for k, v in {"now": here,
                                      "model": [row(r) for r in _load(root, "11_d2_line", "cloud_field.json")["clouds"]["D1"]], "later": later}.items()}

def designs_figure(root):
    """(a to c) the light of the three designs: the lasers, the two modulators and the tones that each beam carries into the fiber, in the colors of the level schemes;
    (d) <n> of the moving cloud with an error of the field along the fiber and every tone held"""
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, 8.6 * style.CM))
    style.setup()
    ax = fig.add_axes([0.004, 0.0, 0.6, 1.0])
    ax.set_gid("decoration")
    ax.set_axis_off()
    ax.set(xlim=(0, 10.68), ylim=(0, 8.6))                                       # centimeters
    rows = {k: q for k, (_, q) in designs(root).items()}
    y = now_row(root)["y"]                                         # its settings, with the returned light in the place that it has in those of the other designs
    rows["now"] = dict(x=y[:5] + [0.0] + y[5:])
    text = dict(ha="center", va="center", **SMALL)

    def box(x, y, w, h, label, **kw):
        ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.02", fc=kw.pop("fc", "white"), ec=style.INK, lw=0.7, zorder=5))
        ax.text(x, y, label, zorder=6, linespacing=1.05, **text)

    def beam(x0, x1, y, tone, at):
        """a beam from x0 to x1 with its arrowhead at the fraction at of the way, so that no two heads stand side by side"""
        ax.plot([x0, x1], [y, y], color=style.COLOR[tone], lw=1.1, ls="-" if x1 > x0 else style.DASHED, solid_capstyle="butt", zorder=3)
        ax.plot([x0 + at * (x1 - x0)], [y], marker=">" if x1 > x0 else "<", color=style.COLOR[tone], ms=3.6, ls="none", zorder=4)

    for k, (key, laser, drives) in enumerate((("now", "780 nm", ("f$_{EOM}$", "f$_2$")), ("model", "795 nm", ("f$_{EOM}$",)), ("later", "795 nm", ("f$_{EOM}$",)))):
        y, x = 7.05 - 2.75 * k, np.array(rows[key]["x"])
        style.panel(ax, "abc"[k], x=0.028, y=(y + 0.95) / 8.6)
        ax.plot([0.95, 1.75], [y + 1.09] * 2, lw=1.2, ms=4, **LOOKS[key])
        ax.text(1.95, y + 1.09, DESIGNS[key], ha="left", va="center", fontsize=style.TEXT_MIN_PT + 1)
        tones = [("control", -0.10), ("F = 1 repumper", -0.22)] + ([("dark-state pump", -0.34)] if key == "now" else [])
        back = [("F = 2 repumper", 0.02), ("probe", 0.14)]
        box(0.85, y - 0.05, 1.15, 0.72, "laser\n" + laser)
        ax.plot([1.45, 2.25], [y - 0.10] * 2, color=style.COLOR["control"], lw=1.1, zorder=3)
        box(2.75, y - 0.05, 0.98, 0.72, "EOM")
        for i, f in enumerate(drives):                                                       # the drives of the modulator
            xd = 2.75 + (0.0 if len(drives) == 1 else (-0.34, 0.34)[i])
            ax.add_patch(style.Arrow((xd, y - 0.88), (xd, y - 0.43), color=style.MUTED, lw=0.8))
            ax.text(xd, y - 1.02, f, color=style.INK, **text)
        for x0, x1 in ((4.35, 7.65),):                                                       # the fiber, its core and the lattice
            ax.add_patch(Rectangle((x0, y - 0.64), x1 - x0, 1.18, fc=style.LIGHT, ec="none", zorder=1))
            ax.add_patch(Rectangle((x0, y - 0.45), x1 - x0, 0.80, fc="white", ec="none", zorder=1))
            for s in np.arange(x0 + 0.12, x1 - 0.05, 0.2):
                ax.add_patch(Ellipse((s, y - 0.05), 0.09, 0.68, fc=style.COLOR["lattice light"], alpha=0.22, ec="none", zorder=2))
        aom = 8.85
        box(aom, y - 0.05, 1.34, 0.72, "AOM\n%.0f MHz" % (abs(x[4]) / 2), fc="#E8E8E8")
        for i, (tone, h) in enumerate(tones):
            beam(3.26, aom - 0.69, y + h, tone, 0.64 + 0.07 * i)
        for i, (tone, h) in enumerate(back):
            beam(aom - 0.69, 3.26, y + h, tone, 0.62 + 0.07 * i)
        field = "%.2f G" % x[6] if x[6] > 1 else "%.0f mG" % (1e3 * x[6])
        ax.text(6.0, y - 0.86, "B = %s" % field, ha="center", va="center", **SMALL)
        if key == "later":                                                                  # the pump enters the far end of the fiber, beside the double pass
            box(8.85, y + 0.98, 1.34, 0.62, "laser\n780 nm")
            ax.plot([8.16, 7.95, 7.95, 4.35], [y + 0.98, y + 0.98, y + 0.26, y + 0.26], color=style.COLOR["dark-state pump"], lw=1.1, ls=style.DASHED, zorder=3)
            ax.plot([5.55], [y + 0.26], marker="<", color=style.COLOR["dark-state pump"], ms=3.6, ls="none", zorder=4)
    names = (("control", "control"), ("F = 1 repumper", "F = 1 repumper"), ("dark-state pump", "pump"), ("F = 2 repumper", "F = 2 repumper"), ("probe", "probe"))
    bx = fig.add_axes([0.70, 0.32, 0.285, 0.58])
    for key, points in field_errors(root).items():
        e, n, s = np.array(points).T
        bx.errorbar(e, 100 * n, yerr=100 * s, lw=style.DATA_PT, ms=4, capsize=1.5, zorder=3, **LOOKS[key])
    bx.set_xscale("symlog", linthresh=0.01, linscale=0.45)
    bx.set(xlim=(-1.6, 1.6), ylim=(0, 6.6), xlabel="error of the field along the fiber (G)", ylabel="⟨n⟩ from 7 to 10 ms (10⁻²)")
    bx.set_xticks([-1, -0.1, 0, 0.1, 1], ["−1", "−0.1", "0", "0.1", "1"])
    bx.xaxis.set_minor_locator(style.plt.FixedLocator([-0.01, 0.01]))
    style.panel(bx, "d", y=1.04)
    fig.legend([Line2D([], [], color=style.COLOR[t], lw=1.1, ls=style.DASHED if t in ("F = 2 repumper", "probe") else "-") for t, _ in names], [n for _, n in names], loc="lower left",
               bbox_to_anchor=(0.655, 0.0), ncol=2, handlelength=2.0, columnspacing=1.0, **SMALL)
    sources = [p for p, _ in designs(root).values()] + [os.path.join(places.folder(root, c), "results", n) for c, n in (("13_second_drive", "field.json"), ("11_d2_line", "cloud_field.json"), ("12_pump_laser", "field.json"))]
    save(fig, os.path.join(root, "images"), "designs", sorted(set(sources)))

def clouds_figure(root):
    """the eight final clouds of chapters 11 to 13 and the two of chapter 17: (a) <n> of all the atoms still trapped, that of the atoms in the sublevel that the Raman pulse of
    chapter 15 addresses, |1,-1> or |1,+1> in the stretched pairs, and what the pulse reads; (b) the share of the atoms of the start that end trapped in the axial ground level"""
    with open(os.path.join(places.folder(root, "15_raman_thermometry"), "results", "clouds.json"), encoding="utf-8") as f:
        read = {(r["line"], r["name"]): r for r in json.load(f)["rows"]}
    clouds = _load(root, "11_d2_line", "cloud.json")["points"]
    pumped = {(c, l): q["rows"] for c, name in (("12", "12_pump_laser"), ("13", "13_second_drive")) for l, q in _load(root, name, "final.json")["lines"].items()}
    pick = lambda rows, name: next(r for r in rows if r["name"] == name and r.get("start", "|1,-1>") == "|1,-1>")
    order = [("D2", "second tone, clock field", "second EOM tone, 3.2 G", pick(pumped["13", "D2"], "second tone on the EOM")),
             ("D2", "pump laser, clock field", "pump laser, 3.2 G", pick(pumped["12", "D2"], "pump, clock field")),
             ("D2", "no pump, high field", "no pump, %.0f G" % clouds["D2 high"]["x"][6], clouds["D2 high"]["cloud"]), ("D2", "no pump, near zero field", "no pump, %.0f mG" % (1e3 * clouds["D2 low"]["x"][6]), clouds["D2 low"]["cloud"]),
             ("D1", "second tone, clock field", "second EOM tone, 3.2 G", pick(pumped["13", "D1"], "second tone on the EOM")),
             ("D1", "pump laser, clock field", "pump laser, 3.2 G", pick(pumped["12", "D1"], "pump, clock field")),
             ("D1", "no pump, high field", "no pump, %.0f G" % clouds["D1 high"]["x"][6], clouds["D1 high"]["cloud"]), ("D1", "no pump, near zero field", "no pump, %.0f mG" % (1e3 * clouds["D1"]["x"][6]), clouds["D1"]["cloud"])]
    own, seen = _load(root, "17_stretched_pair", "final.json")["pairs"], _load(root, "17_stretched_pair", "reading.json")["pairs"]
    for at, line, pair in ((4, "D1", "along"), (0, "D2", "D2 along")):                       # the stretched pair first in each line
        order.insert(at, (line, pair, "stretched pair, %.0f G" % abs(own[pair]["x"][6]), own[pair]["home"]))
        read[line, pair] = dict(nbar_R=seen[pair]["nbar_R"], nbar_1m1=own[pair]["home"]["n_home"])
    fig, (ax, bx) = style.figure("two", 8.8, ncols=2, sharey=True, gridspec_kw=dict(width_ratios=[2.4, 1]))
    fig.subplots_adjust(left=0.215, right=0.985, bottom=0.135, top=0.88, wspace=0.06)
    y = np.array([0, 1, 2, 3, 4, 5.6, 6.6, 7.6, 8.6, 9.6])
    for yi, (line, name, label, q) in zip(y, order):
        r, color = read[line, name], INK[line]
        marks = [100 * v for v in (r["nbar_R"], q["n_10ms"], r["nbar_1m1"])]
        ax.plot([min(marks), max(marks)], [yi, yi], color=style.LIGHT, lw=2.2, zorder=1, solid_capstyle="butt")
        ax.errorbar([100 * q["n_10ms"]], [yi], xerr=[100 * q["sem"]], color=color, marker="o", ms=5.5, lw=1.0, capsize=2, zorder=4)
        ax.plot([100 * r["nbar_1m1"]], [yi], color=color, marker="|", ms=9, mew=1.4, ls="none", zorder=3)
        ax.plot([100 * r["nbar_R"]], [yi], color=color, marker="D", mfc="white", ms=4.6, mew=1.0, ls="none", zorder=5)
        bx.axhline(yi, color=style.LIGHT, lw=style.FRAME_PT, zorder=1)
        bx.plot([100 * (1 - q["lost_10ms"]) * q["P0"]], [yi], color=color, marker="o", ms=5.5, ls="none", zorder=3)
    ax.set(xlim=(0, 7), ylim=(10.25, -0.65), xlabel="⟨n⟩ after 10 ms (10⁻²)")
    row_names(ax, y, [q[2] for q in order])
    bx.tick_params(axis="y", which="both", left=False, labelleft=False)
    bx.set(xlim=(86, 100), xlabel="atoms in n = 0 (%)")
    for line, yi in (("D2", 3.0), ("D1", 8.6)):
        ax.text(-0.325, yi, line + " line", transform=ax.get_yaxis_transform(), rotation=90, ha="center", va="center", fontsize=style.TEXT_MIN_PT + 1, color=INK[line])
    fig.legend([Line2D([], [], color=style.INK, marker="o", ms=5.5, ls="none"), Line2D([], [], color=style.INK, marker="|", ms=9, mew=1.4, ls="none"),
                Line2D([], [], color=style.INK, marker="D", mfc="white", ms=4.6, ls="none")], ["all the atoms still trapped", "those in the addressed sublevel", "read by the Raman pulse on them"], loc="upper left",
               bbox_to_anchor=(0.205, 1.0), ncol=3, handletextpad=0.4, columnspacing=1.4, **SMALL)
    style.panel(ax, "a", y=1.02)
    style.panel(bx, "b", y=1.02)
    save(fig, os.path.join(root, "images"), "clouds", [os.path.join(places.folder(root, "15_raman_thermometry"), "results", "clouds.json")] + [
        os.path.join(places.folder(root, c), "results", n) for c, n in (("11_d2_line", "cloud.json"), ("12_pump_laser", "final.json"), ("13_second_drive", "final.json"), ("17_stretched_pair", "final.json"), ("17_stretched_pair", "reading.json"))])

CASES = (("mode radius", ("mode radius 17 µm", "17 µm"), ("mode radius 21 µm", "21 µm")), ("lattice power", ("lattice power × 0.8", "× 0.8"), ("lattice power × 1.25", "× 1.25")),
         ("returned light", ("returned light R = 0.25", "R = 0.25"), ("returned light R = 0.1", "R = 0.1")), ("extinction ratio", ("extinction ratio 20 dB", "20 dB"), ("extinction ratio 10 dB", "10 dB")),
         ("light in LP₀₂", ("1 percent in LP02", "1 percent")), ("control reflected", ("0.1 percent of the control reflected", "0.1 percent"), ("1 percent of the control reflected", "1 percent")),
         ("field", ("field off by 10 mG", "off by 10 mG")), ("atoms in a site", ("1.4 partners in a site", "1.4 partners")), ("initial temperature", ("start at 100/15 µK", "100/15 µK"), ("start at 400/60 µK", "400/60 µK")),
         ("initial sublevels", ("start spread evenly over the eight sublevels", "all eight"), ("start spread evenly over F = 2", "F = 2")), ("excited sublevels", ("excited sublevels in their own potential", "own potential")),
         ("hottest atoms", ("hottest atoms", "included")))          # the groups of the cases of tools/cloud_cases.py, and the atoms of the highest axial levels (chapter 14)
CASE_CLOUDS = (("D2 clock, EOM", "D2 tone", "clock pair, design to build now", "blue"), ("D2 stretched, EOM", "D2 stretched", "stretched pair, one EOM", "orange"))          # each beside the one of chapter 13 or 17


def case_base(root):
    """{cloud of tools/cloud_cases.py: (<n> as designed, its standard error)} from the chapters of the four lights, whose clouds hold more atoms than those of the cases"""
    own = {r["name"]: r for r in _load(root, "14_polarization", "equal.json")["rows"] if r["extinction_dB"] is None}
    tone = next(r for r in _load(root, "13_second_drive", "final.json")["lines"]["D2"]["rows"] if r["name"].startswith("second tone"))
    rows = {"D2 clock, EOM": own["D2 clock, EOM"], "D2 stretched, EOM": own["D2 stretched, EOM"], "D2 tone": tone, "D2 stretched": _load(root, "17_stretched_pair", "final.json")["pairs"]["D2 along"]["home"]}
    return {k: (r["n_window"], r["sem_window"]) for k, r in rows.items()}


def case_rows(root):
    """{case: {cloud: (factor of <n> over the cloud as designed, its error, the atoms lost in percent or None)}} of tools/cloud_cases.py, with the hottest atoms of the start from chapter 14"""
    with open(os.path.join(root, "images", "cloud_cases.json"), encoding="utf-8") as f:
        rows = {r["name"]: r["lines"] for r in json.load(f)["rows"]}
    base, out = case_base(root), {}
    for name, lines in rows.items():
        for k, q in lines.items():
            ratio = q["n_window"] / base[k][0]
            out.setdefault(name, {})[k] = (ratio, ratio * float(np.hypot(q["sem_window"] / q["n_window"], base[k][1] / base[k][0])), 100 * q["lost_10ms"])
    for r in _load(root, "14_polarization", "hot.json")["rows"]:
        if r["extinction_dB"] is None and r["name"] in (c[0] for c in CASE_CLOUDS):
            out.setdefault("hottest atoms", {})[r["name"]] = (1 + r["adds"] / r["n_window"], r["sem"] / r["n_window"], None)
    return out


def cases_figure(root):
    """the factor of <n> when one assumption changes and the settings of the light are held, (a) for the design to build now and (b) for the stretched pair in the light of the same parts, beside those of the designs of chapters 13 and
    17 (open), and the atoms lost in the 10 ms (docs/LIMITATIONS.md). The tones are set again on the light shifts and the axial frequency of each case (tools/cloud_cases.py)"""
    rows = case_rows(root)
    fig, axs = style.figure("two", 12.2, ncols=2, sharey=True)
    fig.subplots_adjust(left=0.265, right=0.985, bottom=0.10, top=0.875, wspace=0.10)
    labels, ys, yi = [], [], 0.0
    for group, *cases in CASES:
        first = yi
        for case, label in cases:
            labels.append(label)
            ys.append(yi)
            for ax, (own, old, _, color) in zip(axs, CASE_CLOUDS):
                ratio, err, lost = rows[case][own]
                ax.barh([yi], [ratio - 1], left=1, height=0.62, color=style.OKABE_ITO[color], alpha=0.9, zorder=2)
                ax.errorbar([ratio], [yi], xerr=[err], color=style.INK, lw=0.9, capsize=1.6, zorder=3)
                if old in rows[case]:
                    ax.plot([rows[case][old][0]], [yi], ls="none", marker="o", ms=4.0, mfc="white", mec=style.INK, mew=0.8, zorder=4)
                if lost is not None:
                    ax.text(0.985, yi, "%.1f" % lost, transform=ax.get_yaxis_transform(), ha="right", va="center", **SMALL)
            yi += 1.0
        axs[0].text(-0.30, 0.5 * (first + yi - 1.0), group, transform=axs[0].get_yaxis_transform(), ha="right", va="center", **SMALL)
        yi += 0.45
    row_names(axs[0], ys, labels)
    most = max(q[0] for case in rows.values() for q in case.values())
    for ax, (_, _, title, _), letter in zip(axs, CASE_CLOUDS, "ab"):
        ax.axvline(1.0, color=style.INK, lw=style.FRAME_PT, zorder=5)
        ax.set(xscale="log", xlim=(0.6, 3.0 * most), ylim=(yi - 0.75, -0.75), xlabel="⟨n⟩ over that of the design")
        ax.set_xticks([v for v in (1, 2, 5, 10, 20, 50) if v < 1.6 * most], ["%g" % v for v in (1, 2, 5, 10, 20, 50) if v < 1.6 * most])
        ax.xaxis.set_minor_formatter(style.plt.NullFormatter())
        ax.text(0.985, -0.95, "lost\n(%)", transform=ax.get_yaxis_transform(), ha="right", va="bottom", linespacing=0.95, **SMALL)
        ax.set_title(title, fontsize=style.LABEL_PT, loc="left", x=0.07)
        style.panel(ax, letter, x=0.0, y=1.015)
    line = style.plt.Line2D
    fig.legend(handles=[line([], [], color=style.MUTED, lw=5, label="light of chapter 14, held"), line([], [], ls="none", marker="o", ms=4.0, mfc="white", mec=style.INK, mew=0.8, label="light of chapter 13 (a) and of chapter 17 (b), held")],
               loc="upper left", bbox_to_anchor=(0.255, 1.0), ncol=2, frameon=False, fontsize=style.TEXT_MIN_PT, columnspacing=1.8, handlelength=1.6)
    save(fig, os.path.join(root, "images"), "cloud_cases", [os.path.join(root, "images", "cloud_cases.json"), os.path.join(places.folder(root, "14_polarization"), "results", "hot.json")])


@keep.kept("cloud.py", "trap.py", "motion.py")
def _atoms_across(points=300):
    """the thermal distribution at 200/30 uK over points radii from the axis to the wall, all the atoms, those above the depth of the trap and those that the model follows,
    unnormalized, and the shares of core.cloud.left_out for each start"""
    from . import cloud, parameters as par
    cut, (T_r, T_ax) = cloud.cut_radius_um(), par.STARTS["default"]
    r = np.linspace(0.0, cloud.wall_radius_um(), points)
    U = np.array([float(cloud.radial_potential_uK(x)) for x in r])
    radii, A = cloud._axial_weights(float(T_ax))
    whole = (radii < 22.3) | (radii == radii[-1])                 # near the wall the bound axial levels end one after the other. The figure takes a smooth curve across these steps
    every = r * np.exp(-U / T_r) * PchipInterpolator(radii[whole], A[whole])(r)
    kept = np.array([e * float(cloud.kept_fraction(x, T_r)) if x < cut else 0.0 for x, e in zip(r, every)])
    return r, every, every * np.exp(-(trap.depth_uK() - U) / T_r), kept, {k: cloud.left_out(k) for k in ("colder", "default", "hotter")}

def atoms_figure(root):
    """the atoms that chapters 8 to 10 follow: (a) the thermal distribution of 200/30 uK across the core, split into the atoms whose radial orbits stay inside the cut, the
    other bound atoms and those above the depth of the trap; (b) the three shares for each initial temperature (core.cloud)"""
    from . import cloud, parameters as par
    cut, wall = cloud.cut_radius_um(), cloud.wall_radius_um()
    r, every, unbound, kept, shares = _atoms_across()
    total = every.sum() * (r[1] - r[0])
    fig, (ax, bx) = style.figure("two", 5.6, ncols=2, gridspec_kw=dict(width_ratios=[1.35, 1]))
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.19, top=0.80, wspace=0.42)
    looks = (("followed by the model", style.COLOR["control"], None), ("bound, beyond the cut", style.COLOR["probe"], "///"), ("above the depth of the trap", style.LIGHT, None))
    base = np.zeros_like(r)
    for part, (name, color, hatch) in zip((kept, every - unbound - kept, unbound), looks):
        ax.fill_between(r, 100 * base / total, 100 * (base + part) / total, fc=color, ec="white", lw=0.4, hatch=hatch, label=name, zorder=2)
        base = base + part
    ax.axvline(cut, color=style.INK, lw=style.FRAME_PT, ls=style.DASHED, zorder=3)
    ax.text(cut - 0.35, 0.985 * 1.12 * 100 * every.max() / total, "cut", ha="right", va="top", **SMALL)
    ax.set(xlim=(0, wall), ylim=(0, 1.12 * 100 * every.max() / total), xlabel="distance from the axis (µm)", ylabel="atoms (% per µm)")
    for y, q in enumerate(shares.values()):
        parts, x = (q["kept"], (1 - q["unbound"]) * q["beyond"], q["unbound"]), 0.0
        for share, (name, color, hatch) in zip(parts, looks):
            bx.barh([y], [100 * share], left=x, height=0.6, fc=color, ec="white", lw=0.4, hatch=hatch, zorder=2)
            if share > 0.09:
                bx.text(x + 50 * share, y, "%.0f" % (100 * share), ha="center", va="center", color="white" if color == style.COLOR["control"] else style.INK, zorder=3, **SMALL)
            x += 100 * share
    row_names(bx, range(3), ["%g/%g µK" % par.STARTS[start] for start in shares])
    bx.set(xlim=(0, 100), ylim=(2.6, -0.6), xlabel="share of the atoms in the core (%)")
    fig.legend(*ax.get_legend_handles_labels(), loc="upper left", bbox_to_anchor=(0.075, 1.0), ncol=3, handlelength=1.4, columnspacing=1.6, **SMALL)
    style.panel(ax, "a", y=1.03)
    style.panel(bx, "b", y=1.03)
    save(fig, os.path.join(root, "images"), "atoms", [os.path.join(places.folder(root, "09_radial_motion"), "results", "orbits.json")])

def limits_figure(root):
    """by how much each source of residual heat raises <n>, for one atom on the axis or for the cloud, beside what would remove it: from the optima of chapters 6, 7, 10 and
    11, the noise of the field of chapter 7 and the optics on the axis (tools/optics.py)"""
    from .pages import noise_doubling
    n = lambda chapter, name="optimum.json": _load(root, chapter, name)["n_10ms"]
    with open(os.path.join(root, "images", "optics.json"), encoding="utf-8") as f:
        C = {k: q["n_10ms"] for k, q in json.load(f)["configs"].items()}
    low = {}
    for q in _load(root, "11_d2_line", "minima.json")["minima"]:
        if q["window_G"][0] >= 0 and (q["line"] not in low or q["B_G"] < low[q["line"]]["B_G"]):
            low[q["line"]] = q
    axis = n("07_f1_interference")
    noise = noise_doubling(_load(root, "07_f1_interference", "field.json"), axis, "axial")
    rows = (("levels near F′ = 2, on the D2 line", low["D2"]["n_10ms"] / low["D1"]["n_10ms"], "a stretched pair, or the D1 line at 795 nm"),
            ("light that varies across the core", n("10_trajectories") / axis, "beams with flat profiles"),
            ("atoms that collect in |1,0⟩", C["present"] / C["present_pump"], "a pump, from a second EOM tone or a laser"),
            ("field noise of %.0f mG along the fiber" % noise, 2.0, "a pump at 3.23 G, or a magnetic shield"),
            ("path through F′ = 1, on the D1 line", n("07_f1_interference", "previous.json") / n("06_second_dark_state"), "only the detuning of the control acts on it"),
            ("sideband of the EOM that only scatters", C["present"] / C["split"], "probe and control separated before the fiber"))
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, 6.4 * style.CM))
    style.setup()
    ax = fig.add_axes([0.262, 0.165, 0.33, 0.70])
    y = np.arange(len(rows))
    ax.barh(y, [r[1] - 1 for r in rows], left=1, height=0.62, color=[INK["D2"] if "D2" in r[0] else INK["D1"] for r in rows], alpha=0.9, zorder=2)
    for yi, (name, value, cure) in zip(y, rows):
        ax.text(value + 0.06, yi, "×%s" % ("%.1f" % value if value > 1.5 else "%.2f" % value), ha="left", va="center", **SMALL)
        ax.text(1.05, yi, cure, transform=ax.get_yaxis_transform(), ha="left", va="center", **SMALL)
    row_names(ax, y, [r[0] for r in rows])
    ax.set(xlim=(1, 4.6), ylim=(len(rows) - 0.4, -0.6), xlabel="factor on ⟨n⟩ after 10 ms")
    head = dict(transform=ax.transAxes, va="bottom", fontsize=style.TEXT_MIN_PT + 1)
    ax.text(-0.012, 1.03, "source of the residual ⟨n⟩", ha="right", **head)
    ax.text(1.05, 1.03, "remedy", ha="left", **head)
    save(fig, os.path.join(root, "images"), "limits", [os.path.join(root, "images", "optics.json")] + [os.path.join(places.folder(root, c), "results", f) for c, f in (
        ("06_second_dark_state", "optimum.json"), ("07_f1_interference", "optimum.json"), ("07_f1_interference", "previous.json"), ("07_f1_interference", "field.json"),
        ("10_trajectories", "optimum.json"), ("11_d2_line", "minima.json"))])


def alike(root):
    """{configuration of core.optima: {extinction ratio: row}} with every setting optimized at each ratio (chapter 14)"""
    out = {}
    for r in _load(root, "14_polarization", "equal.json")["rows"]:
        out.setdefault(r["name"], {})[r["extinction_dB"]] = r
    return out


def implementation_rows(root):
    """[(name, {None: <n> in pure light, 20.0: at 20 dB, 10.0: at 10 dB}, what is added)] of the ways to build the setup"""
    common = alike(root)
    of = lambda name: {dB: q["n_window"] for dB, q in common[name].items()}
    now = {name: {dB: rows[c]["n_window"] for c, (dB, number) in SHARED_CASES.items() if not number and c in rows} for name, rows in fair_rows(root).items() if name in (NOW_PARTS, NOW_STRETCHED)}
    circular = {q["extinction_dB"]: q["n_window"] for q in _load(root, "39_circular_lattice", "clouds.json")["rows"] if q["light"] == "EOM" and q["circular"] == 1 and q["field"] == "clock"}
    after = next(q for q in _load(root, "37_best_scheme", "after.json")["rows"] if q["case"] == "modulators" and q["eit_us"] == 1e4)
    shifted = os.path.join(places.folder(root, "34_cooling_channels"), "results", "toned.json")          # the clock pair of the D1 line with a tone that shifts its two sublevels
    toned = {q["extinction_dB"]: q["n_window"] for q in _load(root, "34_cooling_channels", "toned.json")["87"]["rows"] if q["start"] == "default" and not q["scatter_mG"] and not q["partners"]} if os.path.exists(shifted) else {}
    there, circled, borne = os.path.join(places.folder(root, "39_circular_lattice"), "results", "stretched.json"), {}, ""
    if os.path.exists(there):                                      # the stretched pair of the D1 line in the light of one laser, in circular lattice light, and the error of the field at which its estimate rises by half
        q = _load(root, "39_circular_lattice", "stretched.json")["circular"]["-1"]["D1 stretched, EOM"]
        circled, borne = {r["extinction_dB"]: r["n_window"] for r in q["rows"] if not r["partners"]}, "%.0f" % np.interp(1.5 * q["errors"][0], q["errors"], q["errors_mG"])
    heavy = {dB: r["n_window"] for (dB, partners), r in same_vapor(root).get("D2 stretched", {}).items() if not partners}          # 85Rb
    return [("one EOM,\nclock pair, %.1f G" % fair_rows(root)[NOW_PARTS]["ideal"]["y"][5], now[NOW_PARTS], "780 nm laser, EOM, AOM, coils"), ("circular lattice light", circular, "two wave plates"),
            ("stretched pair, 50 G", now[NOW_STRETCHED], "a second pair of coils, field to 10 mG"), ("two EOMs,\nclock pair", of("D2 clock, AOMs"), "a second EOM, light from both ends"),
            ("two EOMs,\nstretched pair", of("D2 stretched, AOMs"), "a second EOM, light from both ends, field to 10 mG"),
            *([("AOMs alone,\nstretched pair of ⁸⁵Rb", heavy, "five AOMs, field to 10 mG, 2.6 times the atoms")] if heavy else []), *([("D1 line, clock pair with\na shifting tone", toned, "795 nm laser, five tones, field to 0.2 G")] if toned else []),
            *([("D1 line, stretched pair in\ncircular lattice light", circled, "795 nm laser, two wave plates, field to %s mG" % borne)] if circled else []),
            ("Raman pulses after\nthe cooling", {None: after["n"][after["times_us"].index(200.0)]}, "second laser and timed pulses")]


def implementations_figure(root):
    """the ways to build the setup: <n> in light of three purities, and what each adds to the design to build now"""
    if not os.path.exists(os.path.join(places.folder(root, "39_circular_lattice"), "results", "clouds.json")) if "39_circular_lattice" in places.numbered(root) else True:
        return
    rows = implementation_rows(root)
    tall = 2.0 + 0.98 * len(rows)
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, tall * style.CM))
    style.setup()
    ax = fig.add_axes([0.175, 1.15 / tall, 0.46, 1 - 1.95 / tall])
    looks = {None: ("pure light", INK["D1"], "o"), 20.0: ("20 dB", style.OKABE_ITO["blue"], "s"), 10.0: ("10 dB", style.OKABE_ITO["vermilion"], "^")}
    for y, (name, n, adds) in enumerate(rows):
        ax.axhspan(y - 0.5, y + 0.5, color=style.LIGHT, alpha=0.25 if y % 2 == 0 else 0.0, lw=0, zorder=0)
        v = [n[k] for k in looks if k in n]
        ax.plot([min(v), max(v)], [y, y], color=GRAY, lw=0.7, zorder=1)
        for k, (said, color, marker) in looks.items():
            if k in n:
                ax.plot([n[k]], [y], ls="none", marker=marker, ms=5.5, color=color, zorder=3, label=said if y == 0 else None)
        ax.text(1.03, y, adds, transform=ax.get_yaxis_transform(), ha="left", va="center", **SMALL)
    row_names(ax, range(len(rows)), [q[0] for q in rows])
    ax.set(xscale="log", xlim=(0.0015, 0.25), ylim=(len(rows) - 0.5, -0.5), xlabel="⟨n⟩ from 7 to 10 ms")
    ax.set_xticks([0.003, 0.01, 0.03, 0.1], ["0.003", "0.01", "0.03", "0.1"])
    ax.xaxis.set_minor_formatter(style.plt.NullFormatter())
    ax.spines["left"].set_visible(False)
    ax.text(1.03, -0.80, "additional components", transform=ax.get_yaxis_transform(), ha="left", va="center", fontsize=style.TEXT_MIN_PT + 1, fontweight="bold")
    fig.legend(*ax.get_legend_handles_labels(), loc="upper left", bbox_to_anchor=(0.17, 1.0), ncol=3, frameon=False, fontsize=style.TICK_PT, handletextpad=0.3)
    save(fig, os.path.join(root, "images"), "implementations", [os.path.join(places.folder(root, c), "results", f) for c, f in (
        ("14_polarization", "equal.json"), ("34_cooling_channels", "clouds.json"), ("37_best_scheme", "after.json"), ("39_circular_lattice", "clouds.json"))])


FIBERS = ((14.0, "Wang 2022"), (19.0, "this study"), (22.0, "Xin 2019"))          # 1/e^2 radii (um) of the guided mode of fibers that hold cold atoms


def captured_volume(w_um, height_um, count=8000):
    """the volume (um^3) of the molasses at its peak density that holds as many atoms as the lattice captures above a fiber with the mode radius w_um, for the lattice depth of this study at its tip"""
    from . import transport as TP
    kept = TP.W0, TP.ZR, TP.gaussian_depth_uK
    depth = TP.gaussian_depth_uK()
    try:
        TP.W0, TP.ZR, TP.gaussian_depth_uK = w_um, np.pi * w_um ** 2 / (config.TRAP_WAVELENGTH_NM * 1e-3), lambda power_W=None: depth
        return TP.capture(count, height_um, 1e3 * trap.molasses_sigma_mm(), config.MOLASSES_TEMPERATURE_UK, seed=1, loading="sites")[2]
    finally:
        TP.W0, TP.ZR, TP.gaussian_depth_uK = kept


def fiber_figure(root):
    """the mode radius of the fiber at the lattice depth of this study: the power of the lattice, the atoms that it captures from the molasses, and the optical depth of these atoms in the core"""
    w = np.array([8, 9, 10, 11, 12, 13, 14, 15, 16, 17.5, 19, 20.5, 22, 23.5, 25.0])
    fig, (ax, bx, cx) = style.figure("two", 6.4, ncols=3)
    fig.subplots_adjust(left=0.07, right=0.985, bottom=0.185, top=0.80, wspace=0.27)
    power = lambda nm: config.TRAP_POWER_W * (w / config.MODE_RADIUS_UM) ** 2 * polarizability.at().S / polarizability.at(nm).S
    ax.plot(w, power(config.TRAP_WAVELENGTH_NM), color=INK["D1"], label="1064 nm")
    ax.plot(w, power(852.0), color=style.OKABE_ITO["vermilion"], ls=style.DASHED, label="852 nm")
    ax.set(xlabel="mode radius w (µm)", ylabel="power per lattice beam (W)", xlim=(7.5, 25.5), ylim=(0, 0.95))
    for x, said in FIBERS:
        y = config.TRAP_POWER_W * (x / config.MODE_RADIUS_UM) ** 2
        ax.plot([x], [y], ls="none", marker="o", ms=4.5, color=INK["D1"])
        ax.text(x - 0.5, y + 0.03, said, ha="right", va="bottom", **SMALL)
    ax.legend(loc="upper left", frameon=False, fontsize=style.TEXT_MIN_PT)
    base = captured_volume(config.MODE_RADIUS_UM, 1e3 * config.LOADING_HEIGHT_MM)
    for h, color, ls, marker in ((7.0, INK["D1"], "-", "o"), (5.0, style.OKABE_ITO["blue"], style.DASHED, "s"), (3.0, style.OKABE_ITO["vermilion"], style.DOTTED, "^")):
        v = np.array([captured_volume(x, 1e3 * h) for x in w]) / base
        for a, y in ((bx, v), (cx, v * (config.MODE_RADIUS_UM / w) ** 2)):
            a.plot(w, y, color=color, ls=ls, marker=marker, ms=3.2, label="%.0f mm above the tip" % h)
    for a, said in ((bx, "atoms captured"), (cx, "optical depth")):
        a.set(xlabel="mode radius w (µm)", ylabel=said + " (relative)", xlim=(7.5, 25.5), ylim=(0, None))
        a.axvline(config.MODE_RADIUS_UM, color=GRAY, lw=0.6, ls=style.DASHED, zorder=0)
    fig.legend(*bx.get_legend_handles_labels(), loc="upper center", bbox_to_anchor=(0.68, 1.0), ncol=3, frameon=False, fontsize=style.TICK_PT)
    for a, letter in zip((ax, bx, cx), "abc"):
        style.panel(a, letter, x=0.0, y=1.02)
    save(fig, os.path.join(root, "images"), "fiber", [os.path.join(root, "config.py"), os.path.join(root, "core", "transport.py")])


# the configurations of the D2 line of conditions_figure and of chapter 24: (their name there, their label, color, marker, whether an EOM makes the light)
NOW_PARTS, NOW_STRETCHED = "87 D2 clock, EOM", "87 D2 stretched, EOM"          # the parts of the design to build now, for both pairs, each with the best drive of the AOM of its returned beam: 134 and 206 MHz
NOW_HIGH = "87 D2 clock, EOM, 25 G"                                # the same light sources for the clock pair in a field of 25 G (chapter 14)
SEARCHED = ((NOW_PARTS, "⁸⁷Rb, one EOM, clock pair", "blue", "s", True), (NOW_HIGH, "⁸⁷Rb, one EOM, clock pair at 25 G", "sky_blue", "v", True), (NOW_STRETCHED, "⁸⁷Rb, one EOM, stretched pair", "orange", "o", True),
                  ("87 D2 clock, AOMs", "⁸⁷Rb, two EOMs, clock pair", "blue", "s", False), ("87 D2 stretched, AOMs", "⁸⁷Rb, two EOMs, stretched pair", "orange", "o", False),
                  ("85 D2 stretched, AOMs", "⁸⁵Rb, AOMs alone, stretched pair", "bluish_green", "D", False))
ONE_AT_A_TIME = (("ideal", "one atom in a site, pure light,\nhalf of the light returned"), ("20 dB", "extinction ratio of 20 dB"), ("10 dB", "extinction ratio of 10 dB"), ("R 0.25", "a quarter of the light returned"),
              ("LP02 1 percent", "1 percent of the light in LP₀₂"), ("10 mG", "a field that scatters by 10 mG"), ("1e4 atoms", "a cloud of 10⁴ atoms"), ("1e5 atoms", "a cloud of 10⁵ atoms"),
              ("all", "15 dB, a quarter returned, 1 percent\nin LP₀₂, 10 mG and 10⁴ atoms"))
RETURNS = ("R 0.25",)                                              # the conditions that concern the returned light alone, which AOMs do not use
SHARED_CASES = {"ideal": (None, 0.0), "20 dB": (20.0, 0.0), "10 dB": (10.0, 0.0), "1e4 atoms": (None, 1.4), "1e5 atoms": (None, 14.0)}          # the conditions of ONE_AT_A_TIME that other chapters hold: extinction ratio, partners


def fair_rows_alone(root):
    """the clouds of the stage single of chapter 24 alone, without those for a given AOM, whose names have three parts as that of NOW_HIGH has"""
    path = os.path.join(places.folder(root, "24_tolerances"), "results", "single.json")
    return {n: dict(rows) for n, rows in _load(root, "24_tolerances", "single.json")["clouds"].items() if n.count(",") == 1 or n == NOW_HIGH} if os.path.exists(path) else {}


def high_rows(root, R=0.5):
    """{extinction ratio: row} of the clock pair of the D2 line with one EOM in a field of 25 G, when the fraction R of the light returns (chapter 14)"""
    path = os.path.join(places.folder(root, "14_polarization"), "results", "high_field.json")
    return {r["extinction_dB"]: r for r in _load(root, "14_polarization", "high_field.json")["rows"] if r["tag"] == "held" and r["R"] == R} if os.path.exists(path) else {}


def fair_rows(root):
    """{configuration of chapter 24: {condition of the apparatus: row}}, with every setting of the light optimized for each condition. The cases of SHARED_CASES are the clouds of chapters 14, 33 and 37, so that a case has one
    value on every page. Less returned light comes from chapter 16, and one percent of the light of AOMs in LP02 from chapter 19"""
    out, one, more, heavy = fair_rows_alone(root), alike(root), occupied(root), same_vapor(root)
    for name, rows in out.items():
        case = name[3:]
        for condition, (dB, number) in SHARED_CASES.items():
            if name.startswith("85"):
                r = next((r for (d, p), r in heavy.get(case.split(",")[0], {}).items() if d == dB and abs(p - number * MORE_85) <= 0.02 * number * MORE_85), None)
            else:
                r = more.get(case, {}).get(number) if number else one.get(case, {}).get(dB)
            if r:
                rows[condition] = r
        for r in _load(root, "16_light_powers", "returned.json")["rows"]:          # less returned light for the light of one EOM
            if name == "87 " + r["name"] and not r["held"] and "R %g" % r["R"] in rows:
                rows["R %g" % r["R"]] = r
        if name in ("87 D2 clock, AOMs", "87 D2 stretched, AOMs"):          # with one percent of the light in LP02 the clouds of chapter 19 hold five times the atoms
            rows["LP02 1 percent"] = _load(root, "19_guided_mode", "optimized.json")["clouds"][case]["clouds"]["searched"]
        if name == NOW_HIGH:                                       # the clouds of chapter 14 in this field
            rows.update({c: high_rows(root)[dB] for c, (dB, number) in SHARED_CASES.items() if not number}, **{"R 0.25": high_rows(root, 0.25)[None]})
        if "clock" in case and "ideal" in rows:                    # a scatter of 10 mG leaves the clock pair as it is
            rows["10 mG"] = rows["ideal"]
        elif name == "87 D2 stretched, AOMs":
            rows["10 mG"] = next(r for r in _load(root, "32_free_tones", "clouds.json")["87"]["D2 stretched"] if (r["start"], r["extinction_dB"], r["scatter_mG"]) == ("default", None, 10.0))
        elif name.startswith("85"):
            rows.update({"10 mG": r for r in heavy_rows(root).get(case.split(",")[0], []) if r.get("scatter_mG")})
    return out


def shield_gain(root):
    """configuration: (the share by which <n> falls, its standard error), in a field that repeats against one that scatters, as the mean of the logarithm of the ratio over the same apparatus. Both values come from the further clouds of
    the stages finer, or else both from the first cloud"""
    quiet, noisy = (_load(root, "24_tolerances", f)["clouds"] if os.path.exists(os.path.join(places.folder(root, "24_tolerances"), "results", f)) else {} for f in ("shielded.json", "optimized.json"))
    out = {}
    for name, rows in quiet.items():
        both = [(q, noisy[name][k]) for k, q in rows.items() if k in noisy.get(name, {})]
        further = all("first" in p and "first" in q for p, q in both)
        n = lambda q: (q if further else q.get("first", q))["n_window"]
        r = np.array([np.log(n(p) / n(q)) for p, q in both])
        if len(r) > 1:
            out[name] = (1 - float(np.exp(r.mean())), float(np.exp(r.mean()) * r.std(ddof=1) / np.sqrt(len(r))))
    return out


def spread_rows(root, file="optimized.json"):
    """{configuration of chapter 24: (median, 16 and 84 percent of <n>)} over the apparatus that the laboratory may have, with every setting of the light optimized for each of them: in a field that varies by 10 mG from run to
    run, as without a magnetic shield, and with shielded.json for the stretched pairs in a field that repeats"""
    path = os.path.join(places.folder(root, "24_tolerances"), "results", file)
    if not os.path.exists(path):
        return {}
    return {name: tuple(float(np.quantile([r["n_window"] for r in rows.values()], q)) for q in (0.5, 0.16, 0.84)) for name, rows in _load(root, "24_tolerances", file)["clouds"].items()}


def conditions_figure(root):
    """the configurations of the D2 line under one condition of the apparatus at a time, each with every setting of its light optimized for this condition (chapter 24). A cloud of 85Rb has 2.6 times the atoms"""
    path, q, tall = os.path.join(places.folder(root, "24_tolerances"), "results", "single.json"), fair_rows(root), 11.4
    if not q:
        return
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, tall * style.CM))
    style.setup()
    ax = fig.add_axes([0.285, 1.15 / tall, 0.70, 1 - 2.75 / tall])
    shown = [c for c in SEARCHED if c[0] in q]
    for k, (name, label, color, marker, eom) in enumerate(shown):
        ink = style.OKABE_ITO[color]
        for i, (key, _) in enumerate(ONE_AT_A_TIME):
            r = q[name].get("ideal" if key in RETURNS and not eom else key)
            if r:
                y = i + 0.145 * (k - 0.5 * (len(shown) - 1))
                ax.errorbar([r["n_window"]], [y], xerr=[r["sem_window"]], ls="none", marker=marker, ms=5, color=ink, mfc=ink if eom else "white", elinewidth=0.9, zorder=3, label=label if i == 0 else None)
    for i in range(len(ONE_AT_A_TIME)):
        if i % 2 == 0:
            ax.axhspan(i - 0.5, i + 0.5, color=style.LIGHT, alpha=0.25, lw=0, zorder=0)
    row_names(ax, np.arange(len(ONE_AT_A_TIME), dtype=float), [n for _, n in ONE_AT_A_TIME])
    ax.set(xscale="log", ylim=(len(ONE_AT_A_TIME) - 0.5, -0.5), xlabel="⟨n⟩ from 7 to 10 ms, with every setting optimized for the condition")
    ax.set_xticks([0.003, 0.01, 0.03, 0.1], ["0.003", "0.01", "0.03", "0.1"])
    ax.xaxis.set_minor_formatter(style.plt.NullFormatter())
    fig.legend(*ax.get_legend_handles_labels(), loc="upper left", bbox_to_anchor=(0.15, 1.0), ncol=2, columnspacing=1.6, handletextpad=0.5, **SMALL)
    save(fig, os.path.join(root, "images"), "conditions", [path])


def first_rows(root):
    """the clock pair of the D2 line in the light of one EOM near 4 G when one condition of the apparatus changes, and when several do: [(what changes, <n> with the light optimized for it, <n> in the settings of the ideal conditions, in
    which the tones follow the two resonances, or the lowest, the mean and the highest of several launches)], first one condition at a time and then several (chapters 14, 19, 23, 24, 45 and 47)"""
    own, first = both_methods(root)["87 D2 clock, EOM"], _load(root, "24_tolerances", "first.json")
    launch, more = _load(root, "19_guided_mode", "launch.json")["clouds"]["D2 clock, EOM"], _load(root, "24_tolerances", "shared.json")["held"].get("87 D2 clock, EOM", {})
    held = {(r["R"], r["extinction_dB"]): r["n_window"] for r in first["kept"]}
    crowd = {{1.4: "1e4 atoms", 14.0: "1e5 atoms"}[r["partners"]]: r["held"] for r in _load(root, "14_polarization", "occupied.json")["rows"] if r["name"] == "D2 clock, EOM" and "held" in r}
    crowd.update({k: r["n_window"] for k, r in more.items()})
    warm = _load(root, "45_lattice_light", "heated.json")
    cold = next(r for r in warm["rows"] if r["power_mW"] is None)          # EIT cooling in a lattice that heats
    span = lambda values: (min(values), float(np.mean(values)), max(values))
    sums, axis, beside = [r["n_window"] for r in launch["sums"] if r["share"] == 0.01], _load(root, "47_launch", "centered.json"), _load(root, "47_launch", "displaced.json")
    ideal = own["ideal"][0]
    one = [("a lattice that heats by %g quanta/s" % warm["quanta_per_s"], ideal + cold["heated"][0] - cold["still"][0], None), ("a quarter of the light returned", own["R 0.25"][0], held[0.25, None]), ("0.15 of the light returned", own["R 0.15"][0], held[0.15, None]), ("10⁴ atoms in the cloud", own["1e4 atoms"][0], crowd["1e4 atoms"]),
           ("extinction ratio of 20 dB", own["20 dB"][0], held[0.5, 20.0]), ("extinction ratio of 10 dB", own["10 dB"][0], held[0.5, 10.0]), ("10⁵ atoms in the cloud", own["1e5 atoms"][0], crowd["1e5 atoms"]),
           ("centered Gaussian beams", None, span([r["n_window"] for r in axis["Gaussian"]])), ("an iris in front of every launch lens", None, span([r["n_window"] for r in beside["clouds"] if r["um"] == 0])),
           ("irises, cooling light 2 µm off the axis", None, span([r["n_window"] for r in beside["clouds"] if r["um"] == 2.0])),
           ("1 percent in LP₀₂, all launches", None, span(sums))]
    top = lambda q: max(np.max(v) for v in q[1:] if v is not None)
    several = [("a quarter returned, %g dB" % r["extinction_dB"], r["n_window"], None) for r in first["rows"] if r["R"] == 0.25]
    several += [("whole run, %g dB" % r["extinction_dB"], r["n"], None) for r in _load(root, "45_lattice_light", "experiment.json")["rows"] if r["partners"]]
    return ideal, sorted(one, key=top), sorted(several, key=lambda q: q[1])


def first_figure(root):
    """what the conditions of the apparatus do to <n> of the clock pair in a first experiment, for docs/FIRST_EXPERIMENT.md"""
    ideal, one, several = first_rows(root)
    rows, tall, ink = [("ideal conditions", ideal, None)] + one + several, 9.6, style.OKABE_ITO["blue"]
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, tall * style.CM))
    style.setup()
    ax = fig.add_axes([0.285, 1.15 / tall, 0.70, 1 - 2.05 / tall])
    for i, (_, best, stay) in enumerate(rows):
        for shift, v, face in ((0.12 if stay is not None and best is not None else 0.0, stay, "white"), (-0.12 if stay is not None and best is not None else 0.0, best, ink)):
            if v is None:
                continue
            if isinstance(v, tuple):
                ax.plot(v[::2], [i + shift] * 2, color=ink, lw=1.0, marker="|", ms=5, zorder=2)
                v = v[1]
            ax.plot([v], [i + shift], ls="none", marker="o", ms=5, mfc=face, mec=ink, color=ink, zorder=3)
    ax.axhspan(len(rows) - len(several) - 0.5, len(rows) - 0.5, color=style.LIGHT, alpha=0.35, lw=0, zorder=0)
    ax.axvline(ideal, color=style.MUTED, lw=0.8, ls=style.DOTTED, zorder=1)
    ax.axvline(0.1, color=style.INK, lw=0.9, ls=style.DASHED, zorder=1)
    row_names(ax, np.arange(len(rows), dtype=float), [r[0] for r in rows])
    ax.set(xscale="log", xlim=(0.011, 0.25), ylim=(len(rows) - 0.5, -0.5), xlabel="⟨n⟩ of the clock pair")
    ax.set_xticks([0.02, 0.05, 0.1, 0.2], ["0.02", "0.05", "0.1", "0.2"])
    ax.xaxis.set_minor_formatter(style.plt.NullFormatter())
    look = dict(ls="none", marker="o", ms=5, mec=ink)
    fig.legend(handles=[Line2D([], [], mfc=ink, label="light optimized for the condition", **look), Line2D([], [], mfc="white", label="settings of the ideal conditions", **look)], loc="upper left", bbox_to_anchor=(0.275, 1.0), ncol=2, columnspacing=1.6, handletextpad=0.3, **SMALL)
    save(fig, os.path.join(root, "images"), "first", [os.path.join(places.folder(root, c), "results", f) for c, f in (("24_tolerances", "first.json"), ("19_guided_mode", "launch.json"), ("45_lattice_light", "experiment.json"), ("47_launch", "centered.json"), ("47_launch", "displaced.json"))])


def atom_number_figure(root):
    """the atoms of the simulated experiment (experiment.py) from the molasses to the counts: (a) the share of the molasses after each step, with that of the step before, and (b) <n> after each step"""
    q = _load(root, "45_lattice_light", "experiment.json")
    r = next(v for v in q["rows"] if v["partners"] and v["extinction_dB"] == 20.0)
    red, blue, none = r["at_once"]
    steps = [("molasses", 1.0), ("in the moving lattice", q["captured"]), ("in the core", q["carried"]), ("after the cooling", r["trapped"]), ("collected in |1,−1⟩", r["home"]), ("in F = 2, blue sideband", blue - none), ("in F = 2, red sideband", red - none)]
    share, y = [1.0], np.arange(len(steps), dtype=float)
    for _, part in steps[1:5]:
        share.append(share[-1] * part)
    share += [share[3] * v for _, v in steps[5:]]                  # the sweep counts all the atoms that the light has collected
    ink, tall = style.OKABE_ITO["blue"], 7.0
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, tall * style.CM))
    style.setup()
    ax, bx = fig.add_axes([0.205, 1.2 / tall, 0.40, 1 - 1.85 / tall]), fig.add_axes([0.715, 1.2 / tall, 0.27, 1 - 1.85 / tall])
    ax.barh(y, [100 * s for s in share], left=1e-3, height=0.62, color=[style.OKABE_ITO["sky_blue"] if k < 5 else style.OKABE_ITO["orange"] for k in range(len(steps))], lw=0, zorder=2)
    for k, (s, (_, part)) in enumerate(zip(share, steps)):
        if k:
            ax.text((1e-3 + 100 * s) * 1.2, k, "%s%%" % pages.plain(100 * part), ha="left", va="center", fontsize=style.TEXT_MIN_PT)
    row_names(ax, y, [n for n, _ in steps])
    ax.set(xscale="log", xlim=(1e-3, 300), ylim=(len(steps) - 0.5, -0.6), xlabel="atoms of the molasses (percent)")
    ax.set_xticks([0.001, 0.01, 0.1, 1, 10, 100], ["0.001", "0.01", "0.1", "1", "10", "100"])
    ax.xaxis.set_minor_formatter(style.plt.NullFormatter())
    levels = [("in the core", q["level"], None), ("after the cooling", r["n"], r["sem"]), ("collected", r["after"], None), ("read from the counts", r["reading"], r["reading_sem"])]
    for k, (name, n, e) in enumerate(levels):
        bx.errorbar([k], [n], yerr=None if e is None else [e], ls="none", marker="o", ms=5, color=ink, mfc=ink if k < 3 else "white", elinewidth=0.9)
        bx.annotate(pages.plain(n), (k, n), xytext=(0, 7), textcoords="offset points", ha="center", va="bottom", fontsize=style.TEXT_MIN_PT)
    bx.set(yscale="log", ylim=(0.02, 2.2), xlim=(-0.6, 3.6), ylabel="⟨n⟩", xlabel="step of the run")
    bx.set_yticks([0.03, 0.1, 0.3, 1], ["0.03", "0.1", "0.3", "1"])
    bx.yaxis.set_minor_formatter(style.plt.NullFormatter())
    bx.set_xticks(range(4), ["in the\ncore", "after the\ncooling", "collected", "from the\ncounts"], fontsize=style.TEXT_MIN_PT)
    for a, letter, x in ((ax, "a", 0.0), (bx, "b", 0.0)):
        style.panel(a, letter, x=x, y=1.02)
    save(fig, os.path.join(root, "images"), "atom_number", [os.path.join(places.folder(root, "45_lattice_light"), "results", "experiment.json")])


LATTICE_NOISE_DB = -115                    # the relative intensity noise of the lattice light near twice the axial frequency (dB/Hz) of rates_figure and of docs/LIMITATIONS.md

def rates_figure(root):
    """the rates in the trap on one logarithmic axis, against one event in the 10 ms of cooling: the motion and the cooling, and the processes that scatter, heat or collide,
    from chapters 7 and 14, tools/estimates.py and the noise of the lattice light (LATTICE_NOISE_DB)"""
    from .pages import sci
    axis, now = _load(root, "07_f1_interference", "optimum.json"), now_row(root)
    with open(os.path.join(root, "images", "estimates.json"), encoding="utf-8") as f:
        e = json.load(f)

    def falling(q, last):                                                            # 1 / the time in which <n> - last falls to 1/e of its start
        t, n = np.array(q["times_us"]), np.array(q["n_t"]) - last
        return 1e6 / float(np.interp(-n[0] / np.e, -n, t))
    nu = 1e3 * trap.axial_frequency_kHz()
    heating = 0.5 * np.pi ** 2 * nu ** 2 * 10 ** (LATTICE_NOISE_DB / 10)             # quanta per second in the axial ground level, with the energy of half a quantum
    MOVES, HEATS = style.OKABE_ITO["blue"], style.OKABE_ITO["vermilion"]
    rows = (("axial trap frequency", nu, MOVES), ("cooling of one atom on the axis, D1 line", falling(axis, axis["n_ss"]), MOVES), ("radial trap frequency", 1e3 * trap.radial_frequency_kHz(), MOVES),
            ("cooling of the cloud, design to build now", falling(now, now["n_t"][-1]), MOVES), ("collisions of two atoms in one site", 1 / min(e["collision_time_s"]), HEATS),
            ("photons scattered from the lattice", 100 * e["lattice_photons"], HEATS), ("quanta from lattice noise at −%d dB/Hz" % -LATTICE_NOISE_DB, heating, HEATS),
            ("quanta from the photons of the lattice", 100 * e["lattice_quanta"], HEATS))
    fig, ax = style.figure("two", 5.8)
    fig.subplots_adjust(left=0.36, right=0.965, bottom=0.175, top=0.90)
    y = np.arange(len(rows))
    ax.axvline(100, color=style.INK, lw=style.FRAME_PT, ls=style.DASHED, zorder=1)
    ax.text(100, -0.72, "one event in 10 ms", ha="center", va="bottom", **SMALL)
    for yi, (name, rate, color) in zip(y, rows):
        ax.plot([1e-2, rate], [yi, yi], color=style.LIGHT, lw=style.FRAME_PT, zorder=1)
        ax.plot([rate], [yi], marker="o" if color == MOVES else "s", color=color, ms=5.5, ls="none", zorder=3)
        ax.text(rate * 1.7, yi, sci(rate, 1) if rate >= 1000 else "%.2g" % rate, ha="left", va="center", **SMALL)
    ax.set_xscale("log")
    ax.set(xlim=(1e-2, 6e6), ylim=(len(rows) - 0.4, -0.6), xlabel="rate (s⁻¹)")
    ax.xaxis.set_minor_locator(style.plt.NullLocator())
    row_names(ax, y, [r[0] for r in rows])
    save(fig, os.path.join(root, "images"), "rates", [os.path.join(root, "images", "estimates.json"), os.path.join(places.folder(root, "07_f1_interference"), "results", "optimum.json"),
                                                      os.path.join(places.folder(root, "13_second_drive"), "results", "final.json")])

def _canvas(height_cm):
    """an axes over the whole figure, two columns wide, in centimeters"""
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, height_cm * style.CM))
    ax = fig.add_axes([0.0, 0.0, 1.0, 1.0])
    ax.set(xlim=(0, style.WIDTH_CM["two"]), ylim=(0, height_cm), xticks=[], yticks=[])
    ax.axis("off")
    return fig, ax

def _box(ax, x, y, w, h, text, fc="white", tc=style.INK, ls="-"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.12", fc=fc, ec=style.OKABE_ITO["blue"], lw=0.9, ls=ls, zorder=2))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", color=tc, linespacing=1.15, zorder=3, **SMALL)

def _to(ax, start, end, bend=0.0, color=style.INK):
    ax.annotate("", xy=end, xytext=start, arrowprops=dict(arrowstyle="-|>", color=color, lw=0.9, shrinkA=0, shrinkB=0, mutation_scale=7, connectionstyle="arc3,rad=%g" % bend), zorder=1)

def mode_figure(root):
    """the fits of the photographs of the guided light (images/apparatus/profiles): (a) the intensity of the rounded hexagon against its inscribed radius for both powers of the laser,
    with the guided mode of the model, (b) the rms residual of the three models of each photograph"""
    folder = os.path.join(root, "images", "apparatus", "profiles")
    photos = [("6.5 W", "6.5W__20", style.OKABE_ITO["blue"], "-"), ("10 W", "10W__3", style.OKABE_ITO["vermilion"], style.DASHED)]
    fits = {}
    for name, stem, _, _ in photos:
        with open(os.path.join(folder, stem + "_widths.json"), encoding="utf-8") as f:
            fits[name] = json.load(f)
    fig, (ax, bx) = style.figure("two", 5.8, ncols=2, gridspec_kw=dict(width_ratios=[1.5, 1]))
    fig.subplots_adjust(left=0.075, right=0.985, bottom=0.19, top=0.90, wspace=0.36)
    d = np.linspace(0, 30, 301)
    for name, _, color, ls in photos:
        q = fits[name]["logistic_hexagon"]
        family = np.array([1 / (1 + np.exp((d - q["r0_um"] - i * q["r0_um_err"]) / (q["s_um"] + j * q["s_um_err"]))) for i in (-1, 0, 1) for j in (-1, 0, 1)])
        ax.fill_between(d, family.min(axis=0), family.max(axis=0), color=color, alpha=0.18, lw=0)
        ax.plot(d, 1 / (1 + np.exp((d - q["r0_um"]) / q["s_um"])), color=color, lw=style.DATA_PT, ls=ls, label="fit, laser at %s" % name)
    r = d[d <= trap.core_radius_um()]
    ax.plot(r, [float(trap.profile(x)) for x in r], color=style.INK, lw=style.DATA_PT, ls=style.DOTTED, label="mode of the model")
    ax.set(xlim=(0, 30), ylim=(0, 1.05), xlabel="distance from the axis (µm)", ylabel="intensity / maximum")
    ax.legend(loc="upper right", handlelength=2.0, **SMALL)
    models = (("gaussian", "Gaussian"), ("logistic_hexagon_sharp", "hexagon,\nsharp corners"), ("logistic_hexagon", "hexagon,\nrounded corners"))
    y = np.arange(len(models))
    for k, (name, _, color, _) in enumerate(photos):
        rms = [fits[name]["rms_residual_percent_of_peak"][m] for m, _ in models]
        bx.barh(y + (k - 0.5) * 0.36, rms, height=0.34, fc=color, ec="none", hatch="///" if k else None, label="laser at %s" % name, zorder=2)
        for yi, v in zip(y, rms):
            bx.text(v + 0.2, yi + (k - 0.5) * 0.36, "%.1f" % v, ha="left", va="center", **SMALL)
    row_names(bx, y, [m for _, m in models])
    bx.set(xlim=(0, 12), ylim=(len(models) - 0.4, -0.6), xlabel="rms residual (% of the peak)")
    for q, letter in ((ax, "a"), (bx, "b")):
        style.panel(q, letter, y=1.02)
    save(fig, os.path.join(root, "images"), "mode", [os.path.join(folder, stem + "_widths.json") for _, stem, _, _ in photos])

ATOMS = (("⁸⁷Rb", 6.835, 816.66, 8), ("⁸⁵Rb", 3.036, 361.6, 12), ("¹³³Cs", 9.193, 1167.7, 16))     # hyperfine intervals of the ground level (GHz) and of the D1 line (MHz), ground sublevels

def isotopes_figure(root):
    """for the comparison of atoms: the hyperfine intervals of the ground level and of the excited level of the D1 line and the number of ground sublevels (ATOMS)"""
    fig, axs = style.figure("two", 4.2, ncols=3)
    fig.subplots_adjust(left=0.075, right=0.985, bottom=0.27, top=0.88, wspace=0.18)
    y = np.arange(len(ATOMS))
    for ax, k, name, top, letter in zip(axs, (1, 2, 3), ("ground interval (GHz)", "excited interval, D1 (MHz)", "ground sublevels"), (12, 1500, 20), "abc"):
        ax.barh(y, [q[k] for q in ATOMS], height=0.58, fc=style.OKABE_ITO["blue"], ec="none")
        for yi, q in zip(y, ATOMS):
            ax.text(q[k] + 0.02 * top, yi, "%g" % q[k], ha="left", va="center", **SMALL)
        ax.set(xlim=(0, top), ylim=(len(ATOMS) - 0.45, -0.55), xlabel=name, yticks=[])
        style.panel(ax, letter, y=1.02)
    row_names(axs[0], y, [q[0] for q in ATOMS])
    save(fig, os.path.join(root, "images"), "isotopes", [])

def loading_figure(root):
    """the way of the atoms from the molasses to the fiber tip (core.trap.loading): (a) the depth of the lattice and the radius of its beams against the height above the tip,
    (b) the axial and the radial temperature of an adiabatic compression, with the values for the guided mode inside the fiber and the default start of the chapters"""
    import config
    from . import parameters as par
    ld, h = trap.loading(), np.linspace(0.0, config.LOADING_HEIGHT_MM, 300)
    w = trap.MODE_RADIUS_UM * np.sqrt(1 + (h / ld["zR_mm"]) ** 2)
    c = ld["w_um"] / w
    fig, (ax, bx) = style.figure("two", 6.0, ncols=2)
    fig.subplots_adjust(left=0.08, right=0.985, bottom=0.19, top=0.91, wspace=0.24)
    ax.plot(h, trap.depth_uK() * (trap.MODE_RADIUS_UM / w) ** 2, color=style.COLOR["lattice light"], lw=style.DATA_PT, label="depth of the lattice (µK)")
    ax.plot(h, w, color=style.INK, lw=style.DATA_PT, ls=style.DASHED, label="radius of the beams (µm)")
    ax.set(yscale="log", ylim=(5, 1500), ylabel="depth (µK), radius (µm)")
    ax.legend(loc="upper right", handlelength=2.0, **SMALL)
    T = config.MOLASSES_TEMPERATURE_UK
    for power, ls, name, inside, start in ((2, "-", "radial", ld["T_radial_mode_uK"], par.STARTS["default"][0]), (1, style.DASHED, "axial", ld["T_axial_mode_uK"], par.STARTS["default"][1])):
        bx.plot(h, T * c ** power, color=style.OKABE_ITO["blue"], lw=style.DATA_PT, ls=ls, label="%s temperature" % name)
        bx.plot([0], [inside], ls="none", marker="o", mfc="white", mec=style.OKABE_ITO["blue"], ms=5, zorder=4, clip_on=False, label="in the guided mode" if power == 2 else None)
        bx.plot([0], [start], ls="none", marker="D", mfc=style.INK, mec=style.INK, ms=4, zorder=4, clip_on=False, label="default of the model" if power == 2 else None)
    bx.set(yscale="log", ylim=(2, 900), ylabel="temperature (µK)")
    bx.legend(loc="upper right", handlelength=2.0, **SMALL)
    for q, letter in ((ax, "a"), (bx, "b")):
        q.set(xlim=(0, config.LOADING_HEIGHT_MM), xlabel="height above the fiber tip (mm)")
        style.panel(q, letter, y=1.02)
    save(fig, os.path.join(root, "images"), "loading", [])

def weights(root):
    """for each initial temperature the numbers behind the approximations of the model: the parameter (2 eta)^2 (2 <n> + 1) of the Lamb-Dicke expansion at the thermal <n> of the site,
    the population of the highest bound level over that of the lowest, the atoms lost in 10 ms at the optimum of the last chapter of one atom, the rms radius of the cloud (um)
    and the thermal <n> of the harmonic oscillator and of the site"""
    from . import constants as k, motion, parameters as par
    site, eta, out = motion.LATTICE, trap.lamb_dicke(), {}
    for key in ("colder", "default", "hotter"):
        T_r, T_ax = par.STARTS[key]
        n = float(motion.thermal(site, site.bound, T_ax) @ np.arange(site.bound))
        q = np.exp(-trap.axial_frequency_kHz() / (k.KHZ_PER_UK * T_ax))
        N = trap.bound_levels()
        P = q ** np.arange(N)
        lost = _load(root, "07_f1_interference", O.filename("optimum", key))["lost_10ms"]
        out[key] = dict(lamb_dicke=(2 * eta) ** 2 * (2 * n + 1), top=float(np.exp(-(site.E[site.bound - 1] - site.E[0]) * 1e3 / (k.KHZ_PER_UK * T_ax))), lost=float(lost), n_site=n,
                        n_harmonic=float(P @ np.arange(N) / P.sum()), rms_um=float(np.sqrt(k.KB * T_r * 1e-6 / k.MASS) / (2 * np.pi * 1e3 * trap.radial_frequency_kHz()) * 1e6))
    return out

def approximations_figure(root):
    """the weight of the approximations of the model for the three initial temperatures (weights)"""
    from . import cloud, parameters as par
    q = weights(root)
    names, x = ["%g/%g" % par.STARTS[key] for key in q], np.arange(len(q))
    fig, axs = style.figure("two", 5.4, ncols=4)
    fig.subplots_adjust(left=0.07, right=0.985, bottom=0.22, top=0.88, wspace=0.52)
    bar = dict(width=0.62, ec="none", zorder=2)
    axs[0].bar(x, [r["lamb_dicke"] for r in q.values()], fc=style.OKABE_ITO["blue"], **bar)
    axs[0].set(ylabel="(2η)²(2⟨n⟩ + 1)", ylim=(0, 0.6))
    axs[1].bar(x - 0.17, [r["n_harmonic"] for r in q.values()], fc=style.LIGHT, label="harmonic", **dict(bar, width=0.32))
    axs[1].bar(x + 0.17, [r["n_site"] for r in q.values()], fc=style.OKABE_ITO["blue"], label="site", **dict(bar, width=0.32))
    axs[1].set(ylabel="thermal ⟨n⟩", ylim=(0, 6))
    axs[1].legend(loc="upper left", handlelength=1.0, **SMALL)
    axs[2].plot(x, [r["top"] for r in q.values()], ls="none", marker="o", ms=5, color=style.OKABE_ITO["blue"], label="highest level")
    shown = [(a, r["lost"]) for a, r in zip(x, q.values()) if r["lost"] > 1e-12]
    axs[2].plot([a for a, _ in shown], [b for _, b in shown], ls="none", marker="s", ms=5, mfc="white", mec=style.OKABE_ITO["vermilion"], label="lost in 10 ms")
    axs[2].set(yscale="log", ylabel="fraction", ylim=(1e-17, 1e2))
    axs[2].legend(loc="upper left", handlelength=1.0, **SMALL)
    axs[3].bar(x, [r["rms_um"] for r in q.values()], fc=style.OKABE_ITO["blue"], **bar)
    axs[3].axhline(cloud.wall_radius_um(), color=style.INK, lw=style.FRAME_PT, ls=style.DASHED)
    axs[3].text(-0.45, cloud.wall_radius_um() - 0.7, "wall of the core", ha="left", va="top", **SMALL)
    axs[3].set(ylabel="rms radius (µm)", ylim=(0, 28))
    for ax, letter in zip(axs, "abcd"):
        ax.set(xlim=(-0.6, len(x) - 0.4), xlabel="start (µK)")
        ax.set_xticks(x, names, fontsize=style.TEXT_MIN_PT)
        style.panel(ax, letter, x=-0.12, y=1.03)
    save(fig, os.path.join(root, "images"), "approximations", [os.path.join(places.folder(root, "07_f1_interference"), "results", O.filename("optimum", key)) for key in q])

STEPS = (("atoms in the\nlattice above\nthe fiber", "shown", ""), ("atoms carried\ninto the core", "test", ""), ("sidebands read\nwithout cooling", "model", ""), ("axial\nground level", "model", "⟨n⟩ = %.2g to %.2g,\n20 to 10 dB"),
         ("heating of the\nlattice read", "model", "%.2g quanta/s\nin one run"), ("cooling across\nthe core", "planned", "LP11, LP21 modes"), ("interferometer,\nmemory", "planned", "more atoms"))

def steps_figure(root):
    """the experimental steps from the atoms above the fiber to an interferometer or a memory, each with where it stands"""
    rows, heat = _load(root, "14_polarization", "equal.json")["rows"], _load(root, "40_uses", "sensing.json")["shared"]
    cold = tuple(next(r["n_window"] for r in rows if r["name"] == "D2 clock, EOM" and r["extinction_dB"] == dB) for dB in (20.0, 10.0))
    fills = {"shown": (style.OKABE_ITO["blue"], "white", "-"), "test": (style.OKABE_ITO["sky_blue"], style.INK, "-"), "model": ("#DCE7F2", style.INK, "-"), "planned": ("white", style.INK, "--")}
    words = {"shown": "shown in our apparatus", "test": "under test", "model": "computed in this study", "planned": "later steps"}
    fig, ax = _canvas(3.4)
    w, gap = 2.12, 0.40
    x0 = 0.5 * (17.8 - 7 * w - 6 * gap)
    for k, (text, state, note) in enumerate(STEPS):
        x, (fc, tc, ls) = x0 + k * (w + gap), fills[state]
        _box(ax, x, 1.35, w, 1.2, text, fc, tc, ls)
        note = note % cold if "dB" in note else note % min(heat["rate_per_s"]) if "%" in note else note
        ax.text(x + w / 2, 1.18, note, ha="center", va="top", color=style.INK, linespacing=1.15, **SMALL)
        if k:
            _to(ax, (x - gap + 0.04, 1.95), (x - 0.04, 1.95))
    for k, state in enumerate(("shown", "test", "model", "planned")):
        fc, _, ls = fills[state]
        x = 1.2 + 4.1 * k
        ax.add_patch(Rectangle((x, 2.93), 0.42, 0.24, fc=fc, ec=style.OKABE_ITO["blue"], lw=0.8, ls=ls))
        ax.text(x + 0.55, 3.05, words[state], ha="left", va="center", **SMALL)
    save(fig, os.path.join(root, "images"), "steps", [os.path.join(places.folder(root, "14_polarization"), "results", "equal.json"), os.path.join(places.folder(root, "40_uses"), "results", "sensing.json")])

def needs(root):
    """{chapter: the chapters whose results its run.py reads}, from the names of the folders in the file and from the clouds of core.clouds that it follows"""
    clouds, out = (('"D2 tone"', 13), ('"D1 tone"', 13), ('"D1"', 10), ('stretched"', 17), ('"D1 pump"', 12)), {}
    for name in places.numbered(root):
        with open(os.path.join(places.folder(root, name), "run.py"), encoding="utf-8") as f:
            text = f.read()
        read = {int(k) for k in re.findall(r'"(\d\d)_[a-z0-9_]+"', text)}
        if "clouds as CL" in text:
            read |= {k for word, k in clouds if word in text}
        out[int(name[:2])] = sorted(read - {int(name[:2])})
    return out

def workflow_figure(root):
    """for START_HERE.md: (a) the files of a chapter in the order in which they are used, (b) which chapter reads the results of which"""
    read = needs(root)
    rows = sorted({k for q in read.values() for k in q})
    top, low = 4.35, max(8.3, 1.75 + 0.275 * len(rows))            # the heights of the two parts (cm), the second one with space for a label in each row
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, (top + low) * style.CM))
    ax = fig.add_axes([0.0, low / (top + low), 1.0, top / (top + low)])
    ax.set(xlim=(0, style.WIDTH_CM["two"]), ylim=(1.95, 1.95 + top), xticks=[], yticks=[])
    ax.axis("off")
    ax.set_gid("decoration")
    BLUE, PALE = style.OKABE_ITO["blue"], "#DCE7F2"
    w, h, y, gap = 2.42, 1.15, 3.95, 0.46
    boxes = (("config.py\nmodeling choices", PALE), ("core/\nphysics and\nnumerical methods", PALE), ("run.py\ncomputes", BLUE), ("results/\nstored numbers", PALE), ("plots.py\ndraws and writes", BLUE),
             ("figures and\nnumbers of\nthe pages", PALE))
    x = [0.55 + k * (w + gap) for k in range(len(boxes))]
    for k, (text, fc) in enumerate(boxes):
        _box(ax, x[k], y, w, h, text, fc, "white" if fc == BLUE else style.INK)
        if k:
            _to(ax, (x[k] - gap + 0.03, y + h / 2), (x[k] - 0.03, y + h / 2))
    _box(ax, x[2], 2.55, x[5] + w - x[2], 0.62, "checks.py compares the code, the stored numbers, the figures and the pages", BLUE, "white")
    for k in (2, 3, 4, 5):
        _to(ax, (x[k] + w / 2, y - 0.03), (x[k] + w / 2, 3.20))
    ax.text(0.15, 5.45, "(a)", ha="left", va="center", fontweight="bold", fontsize=style.LABEL_PT)
    bx = fig.add_axes([0.075, 1.35 / (top + low), 0.91, (low - 1.75) / (top + low)])
    for n, q in read.items():
        if n % 2 == 0:
            bx.axvspan(n - 0.5, n + 0.5, color=style.LIGHT, alpha=0.25, lw=0, zorder=0)
        for k in q:
            later = k > n
            bx.plot([n], [rows.index(k)], ls="none", marker="o", ms=3.6, mfc="white" if later else BLUE, mec=style.OKABE_ITO["vermilion"] if later else BLUE, mew=0.9, zorder=3)
    bx.set(xlim=(0.5, max(read) + 0.5), ylim=(len(rows) - 0.4, -0.6), xlabel="chapter that reads", ylabel="chapter read")
    bx.set_xticks([k for k in read if k % 2 == 0])
    bx.set_yticks(range(len(rows)), [str(k) for k in rows], fontsize=style.TEXT_MIN_PT)
    bx.tick_params(length=2.0)
    bx.spines[["top", "right"]].set_visible(False)
    style.panel(bx, "b", x=-0.045, y=1.07)
    save(fig, os.path.join(root, "images"), "workflow", [])

# the computing time of every chapter and of two tools (hours), the processes and the memory of each (GB), as measured on a ten-core computer
COST = (("theory", 0.012, 1, 0.1), ("1", 1.334, 8, 0.6), ("2", 0.42, 8, 0.2), ("3", 4, 6, 0.2), ("4", 19, 2, 0.2), ("5", 5.5, 2, 0.2), ("6", 7, 14, 0.3), ("7", 6, 14, 0.5), ("8", 16, 6, 0.5), ("9", 48, 8, 1.0),
        ("10", 9, 8, 1.1), ("11", 2, 10, 0.6), ("12", 2, 10, 0.6), ("13", 0.5, 10, 0.6), ("14", 4, 10, 0.6), ("15", 0.08, 10, 0.4), ("tools/worth.py", 0.083, 10, 0.6), ("tools/cloud_cases.py", 0.42, 10, 0.6))

def cost_figure(root):
    """for docs/REPRODUCTION.md: the time that recomputing each chapter takes and the memory of its processes (COST)"""
    fig, (ax, bx) = style.figure("two", 8.6, ncols=2, gridspec_kw=dict(width_ratios=[1.6, 1]))
    fig.subplots_adjust(left=0.175, right=0.985, bottom=0.13, top=0.93, wspace=0.10)
    y = np.arange(len(COST))
    text = lambda t: "%.0f h" % t if t >= 1.5 else "%.0f min" % (60 * t) if t > 1 / 60 else "under 1 min"
    ax.barh(y, [c[1] for c in COST], left=0, height=0.6, fc=style.OKABE_ITO["blue"], ec="none", zorder=2)
    bx.barh(y, [c[2] * c[3] for c in COST], height=0.6, fc=style.OKABE_ITO["sky_blue"], ec="none", zorder=2)
    for yi, (_, t, n, g) in zip(y, COST):
        ax.text(1.12 * t, yi, text(t), ha="left", va="center", **SMALL)
        bx.text(n * g + 0.15, yi, "%d × %g GB" % (n, g), ha="left", va="center", **SMALL)
    row_names(ax, y, ["chapter %s" % c[0] if c[0].isdigit() else c[0] for c in COST])
    ax.set(xscale="log", xlim=(0.01, 200), xlabel="computing time (h)")
    bx.set(xlim=(0, 12), xlabel="memory, processes × GB of each")
    bx.set_yticks([])
    for q, letter in ((ax, "a"), (bx, "b")):
        q.set(ylim=(len(COST) - 0.4, -0.6))
        style.panel(q, letter, y=1.01)
    save(fig, os.path.join(root, "images"), "computing_time", [])

# the map of the chapters: a small drawing for each, on axes that run from 0 to 1 -----------------------------------------------------------------------------------------
GRAY, FILL = style.MUTED, "#DCE7F2"

def _levels(ax, y, xs, half=0.055, **kw):
    for x in xs:
        ax.plot([x - half, x + half], [y, y], solid_capstyle="butt", **{**dict(color=style.INK, lw=1.4), **kw})

def _go(ax, a, b, color=style.INK, lw=1.0):
    ax.add_patch(style.Arrow(a, b, color=color, lw=lw))

def _lambda(ax, center=0.5, excited=((0.80, 1.0),)):
    _levels(ax, 0.10, (center - 0.28,), 0.11)
    _levels(ax, 0.24, (center + 0.28,), 0.11)
    for y, _ in excited:
        _levels(ax, y, (center,), 0.12)

def _three_level(ax):
    _lambda(ax)
    _go(ax, (0.24, 0.10), (0.46, 0.88), style.COLOR["probe"])
    _go(ax, (0.76, 0.24), (0.54, 0.88), style.COLOR["control"], 1.6)

def _site(ax):
    x = np.linspace(0, 1, 301)
    depth = 0.88 * np.cos(np.pi * (x - 0.5) / 0.98) ** 2
    ax.plot(x, 0.95 - depth, color=style.COLOR["lattice light"], lw=1.4)
    for k in range(6):
        y = 0.13 + 0.125 * k - 0.004 * k ** 2
        half = 0.98 / np.pi * np.arccos(np.sqrt((0.95 - y) / 0.88))
        ax.plot([0.5 - half, 0.5 + half], [y, y], color=style.INK, lw=0.9)

def _manifold(ax):
    for y, m in ((0.10, 1), (0.24, 2), (0.72, 1), (0.90, 2)):
        _levels(ax, y, 0.5 + 0.17 * np.arange(-m, m + 1), 0.06, lw=1.2)

def _tones(ax, second=False):
    ax.plot([0.04, 0.96], [0.12, 0.12], color=GRAY, lw=style.FRAME_PT)
    for x, h, tone, ls in ((0.24, 0.80, "control", "-"), (0.16, 0.66, "F = 2 repumper", style.DASHED), (0.86, 0.42, "F = 1 repumper", "-"), (0.76, 0.32, "probe", style.DASHED)):
        ax.plot([x, x], [0.12, 0.12 + h], color=style.COLOR[tone], lw=1.8, ls=ls)
    if second:
        ax.plot([0.60, 0.60], [0.12, 0.36], color=style.COLOR["dark-state pump"], lw=2.4)

def _shifts(ax):
    b = np.linspace(0, 1, 50)
    for F, y, g in ((1, 0.30, -0.16), (2, 0.72, 0.13)):
        for m in range(-F, F + 1):
            ax.plot(0.06 + 0.88 * b, y + g * m * b, color=style.COLOR["control"] if (F, m) in ((1, -1), (2, 1)) else GRAY, lw=1.6 if (F, m) in ((1, -1), (2, 1)) else 0.8)

def _fano(ax, second=True):
    x = np.linspace(-3.2, 3.2, 500)
    line = lambda c, w: (x - c) ** 2 / ((x - c) ** 2 + 0.02) * (0.10 + 0.72 / (1 + ((x - c - 1.15) / w) ** 2))
    ax.plot((x + 3.2) / 6.4, 0.08 + line(-0.45, 0.22), color=style.COLOR["interference sublevel"], lw=1.3)
    if second:
        ax.plot((x + 3.2) / 6.4, 0.08 + 0.8 * line(-0.05, 0.24), color=LS.DARK_COLORS[1], lw=1.3, ls=style.DASHED)

def _two_paths(ax):
    _lambda(ax, excited=((0.92, 1), (0.62, 1)))
    for y in (0.92, 0.62):
        _go(ax, (0.23, 0.10), (0.45, y), style.COLOR["probe"], 0.9)
        _go(ax, (0.77, 0.24), (0.55, y), style.COLOR["control"], 1.3)

def _core(ax, dots):
    t = np.linspace(0, 2 * np.pi, 200)
    ax.plot(0.5 + 0.44 * np.cos(t), 0.5 + 0.44 * np.sin(t), color=GRAY, lw=1.4)
    if dots:
        xy = np.random.default_rng(4).normal(0, 0.155, (34, 2))
        xy = xy[np.hypot(*xy.T) < 0.36]
        ax.plot(0.5 + xy[:, 0], 0.5 + xy[:, 1], ls="none", marker="o", ms=1.9, color=style.INK)

def _orbit(ax):
    _core(ax, False)
    t = np.linspace(0, 2 * np.pi * 3.1, 700)
    r = np.array([0.31 * np.cos(t), 0.15 * np.sin(t)])
    a = 0.12 * t
    x, y = r[0] * np.cos(a) - r[1] * np.sin(a), r[0] * np.sin(a) + r[1] * np.cos(a)
    ax.plot(0.5 + x, 0.5 + y, color=style.COLOR["control"], lw=0.9)
    ax.plot([0.5 + x[-1]], [0.5 + y[-1]], marker="o", ms=3.4, color=style.INK)

def _jumps(ax):
    t = [0, 0.14, 0.14, 0.27, 0.27, 0.36, 0.36, 0.55, 0.55, 0.62, 0.62, 1.0]
    n = [4, 4, 3, 3, 2, 2, 1, 1, 0, 0, 0, 0]
    ax.plot([0.08, 0.08, 0.97], [0.95, 0.10, 0.10], color=GRAY, lw=style.FRAME_PT)
    ax.plot(0.08 + 0.88 * np.array(t), 0.14 + 0.18 * np.array(n), color=style.INK, lw=1.4)

def _d2(ax):
    _levels(ax, 0.06, 0.5 + 0.15 * np.arange(-1, 2), 0.05, lw=1.2)
    _levels(ax, 0.18, 0.5 + 0.15 * np.arange(-2, 3), 0.05, lw=1.2)
    for y, F in ((0.52, 0), (0.60, 1), (0.76, 2), (0.96, 3)):
        _levels(ax, y, 0.5 + 0.15 * np.arange(-F, F + 1), 0.05, lw=1.2, color=INK["D2"])

def _pump(ax):
    _levels(ax, 0.10, (0.2, 0.5, 0.8), 0.10)
    _levels(ax, 0.90, (0.2, 0.5), 0.10)
    for x in (0.5, 0.8):
        _go(ax, (x, 0.10), (x - 0.28, 0.90), style.COLOR["dark-state pump"], 1.5)
    ax.plot([0.2], [0.17], marker="o", ms=4.5, color=style.INK)

def _ellipse(ax):
    ax.add_patch(Ellipse((0.5, 0.5), 0.86, 0.62, angle=25, fc="none", ec=style.COLOR["probe"], lw=1.5))
    a = np.deg2rad(25)
    _go(ax, (0.5, 0.5), (0.5 + 0.42 * np.cos(a), 0.5 + 0.42 * np.sin(a)), style.INK, 0.9)
    _go(ax, (0.5, 0.5), (0.5 - 0.30 * np.sin(a), 0.5 + 0.30 * np.cos(a)), style.INK, 0.9)

NUMBER = "⟨n⟩ = %s"
def _sidebands(ax):
    """the red sideband, the carrier and the blue sideband of a Raman pulse after the cooling"""
    x = np.linspace(0, 1, 200)
    for c, h, color in ((0.15, 0.10, style.OKABE_ITO["vermilion"]), (0.5, 0.95, style.INK), (0.85, 0.5, style.COLOR["control"])):
        y = 0.06 + h * np.exp(-((x - c) / 0.055) ** 2)
        near = np.abs(x - c) < 0.17
        ax.plot(x[near], y[near], color=color, lw=1.4)
    ax.plot([0, 1], [0.05, 0.05], color=GRAY, lw=0.7)


def _powers(ax):
    """the returned light, weaker than the forward light, and the lattice"""
    ax.add_patch(Rectangle((0.06, 0.22), 0.88, 0.07, fc=GRAY, ec="none"))
    ax.add_patch(Rectangle((0.06, 0.71), 0.88, 0.07, fc=GRAY, ec="none"))
    for x in np.linspace(0.14, 0.86, 7):
        ax.add_patch(Ellipse((x, 0.5), 0.06, 0.34, fc=style.COLOR["lattice light"], alpha=0.28, ec="none"))
    _go(ax, (0.02, 0.57), (0.98, 0.57), style.COLOR["control"], 2.4)
    _go(ax, (0.98, 0.43), (0.02, 0.43), style.COLOR["probe"], 0.9)


def _stretched(ax):
    """two sublevels of m = +1 and |2,+2> under |2',+2>, with the field at an angle"""
    _levels(ax, 0.06, (0.24,), 0.12)
    _levels(ax, 0.30, (0.24, 0.66), 0.12)
    _levels(ax, 0.92, (0.66,), 0.12)
    _go(ax, (0.24, 0.06), (0.62, 0.90), style.COLOR["probe"])
    _go(ax, (0.24, 0.30), (0.58, 0.90), style.COLOR["control"], 1.6)
    _go(ax, (0.68, 0.30), (0.68, 0.90), style.COLOR["control"], 0.8)
    _go(ax, (0.98, 0.62), (0.90, 0.16), style.OKABE_ITO["vermilion"], 1.4)


def _temperature(ax):
    """the radial distribution of a cold and of a hot cloud across the core, with the distances at which two tones cool"""
    x = np.linspace(-1, 1, 200)
    for width, height, color in ((0.22, 0.92, style.COLOR["control"]), (0.48, 0.55, style.OKABE_ITO["vermilion"])):
        ax.plot(0.5 + 0.48 * x, 0.06 + height * np.exp(-0.5 * (x / width) ** 2), color=color, lw=1.4)
    for r in (0.30, 0.62):
        for side in (-1, 1):
            ax.plot([0.5 + side * 0.48 * r] * 2, [0.06, 0.40], color=GRAY, lw=0.9, ls=(0, (1.4, 1.2)))
    ax.plot([0.02, 0.98], [0.05, 0.05], color=GRAY, lw=0.7)


def _guided_mode(ax):
    """the light of two modes along the core, narrow and bright at one place and wide a little further"""
    z, r = np.linspace(0, 1, 60), np.linspace(-1, 1, 40)
    width = 0.42 + 0.16 * np.cos(2 * np.pi * (z - 0.25) * 2)
    light = (0.42 / width) ** 2 * np.exp(-2 * (r[:, None] / width) ** 2)
    ax.imshow(light, extent=(0.04, 0.96, 0.24, 0.76), cmap="Reds", vmin=0, vmax=2.0, aspect="auto", interpolation="bicubic", zorder=1)
    ax.add_patch(Rectangle((0.04, 0.16), 0.92, 0.07, fc=GRAY, ec="none"))
    ax.add_patch(Rectangle((0.04, 0.77), 0.92, 0.07, fc=GRAY, ec="none"))
    ax.set(xlim=(-0.02, 1.02), ylim=(-0.02, 1.02), aspect="equal")


def _launch(ax):
    """a beam that passes an iris and a lens into the core"""
    blue = style.OKABE_ITO["blue"]
    ax.fill([0.02, 0.22, 0.22, 0.02], [0.20, 0.20, 0.80, 0.80], color=blue, alpha=0.18, lw=0)
    ax.fill([0.22, 0.38, 0.72, 0.38, 0.22], [0.34, 0.34, 0.50, 0.66, 0.66], color=blue, alpha=0.38, lw=0)
    for y in (0.08, 0.66):
        ax.add_patch(Rectangle((0.205, y), 0.03, 0.26, fc=style.INK, ec="none"))
    y = np.linspace(0.22, 0.78, 40)
    bulge = 0.035 * (1 - ((y - 0.5) / 0.28) ** 2)
    ax.fill_betweenx(y, 0.38 - bulge, 0.38 + bulge, fc="white", ec=style.INK, lw=0.8)
    for y in (0.37, 0.56):
        ax.add_patch(Rectangle((0.72, y), 0.26, 0.07, fc=GRAY, ec="none"))


def _transport(ax):
    """the beams of the lattice that narrow toward the tip of the fiber below, with atoms that move into it"""
    y = np.linspace(0.40, 0.98, 40)
    w = 0.075 * np.sqrt(1 + ((y - 0.40) / 0.13) ** 2)
    ax.fill_betweenx(y, 0.5 - w, 0.5 + w, color=style.COLOR["lattice light"], alpha=0.25, lw=0)
    ax.fill_betweenx([0.02, 0.40], [0.425] * 2, [0.575] * 2, color=style.COLOR["lattice light"], alpha=0.25, lw=0)
    for x in (0.30, 0.61):
        ax.add_patch(Rectangle((x, 0.02), 0.09, 0.38, fc=GRAY, ec="none"))
    for x, h in ((0.42, 0.92), (0.60, 0.84), (0.48, 0.76), (0.54, 0.63), (0.47, 0.52), (0.51, 0.30), (0.49, 0.14)):
        ax.add_patch(Circle((x, h), 0.026, fc=style.INK, ec="none", zorder=3))
    _go(ax, (0.90, 0.88), (0.90, 0.30), style.INK, 1.2)


def _anti(ax):
    """the ground level in a well of the lattice and the excited one on a hill above it"""
    x = np.linspace(-1, 1, 100)
    ax.plot(0.5 + 0.46 * x, 0.36 - 0.28 * np.cos(np.pi * x / 2) ** 2, color=style.INK, lw=1.5)
    ax.plot(0.5 + 0.46 * x, 0.56 + 0.36 * np.cos(np.pi * x / 2) ** 2, color=style.OKABE_ITO["vermilion"], lw=1.5)
    ax.add_patch(Circle((0.5, 0.125), 0.036, fc=style.INK, ec="none", zorder=3))
    ax.add_patch(Circle((0.5, 0.965), 0.036, fc=style.OKABE_ITO["vermilion"], ec="none", zorder=3))
    _go(ax, (0.5, 0.20), (0.5, 0.86), GRAY, 0.9)


def _wavelength(ax):
    """the wells of a lattice at 1064 nm above those of a lattice of a shorter wavelength"""
    x = np.linspace(0.04, 0.96, 300)
    for low, periods, color in ((0.56, 3.0, style.COLOR["lattice light"]), (0.08, 3.75, style.OKABE_ITO["vermilion"])):
        ax.plot(x, low + 0.34 * np.sin(np.pi * periods * (x - 0.04) / 0.92) ** 2, color=color, lw=1.5)


def _shared_site(ax):
    """a well that holds three atoms, two of which approach each other"""
    x = np.linspace(0.04, 0.96, 200)
    ax.plot(x, 0.90 - 0.80 * np.cos(np.pi * (x - 0.5) / 0.92) ** 2, color=style.COLOR["lattice light"], lw=1.5)
    for px, py in ((0.36, 0.42), (0.64, 0.42), (0.50, 0.22)):
        ax.plot([px], [py], "o", color=style.INK, ms=4.6)
    for a, b in (((0.27, 0.62), (0.335, 0.47)), ((0.73, 0.62), (0.665, 0.47))):
        ax.add_patch(style.Arrow(a, b, color=GRAY, lw=1.0))


def _lobe(ax):
    """the light of the LP02 mode across the core, a narrow lobe between two weak ones, with an atom in the lobe, and the wider cooling light"""
    x = np.linspace(0.04, 0.96, 240)
    u = 2 * np.abs(x - 0.5) / 0.92
    ax.plot(x, 0.12 + 0.36 * j0(2.405 * u) ** 2, color=GRAY, lw=1.1)
    ax.plot(x, 0.12 + 0.78 * j0(5.520 * u) ** 2, color=style.COLOR["lattice light"], lw=1.6)
    ax.plot([0.5], [0.70], "o", color=style.INK, ms=4.6)


def _thick(ax):
    """a row of atoms that a beam from the left crosses and loses its light in"""
    x = np.linspace(0.02, 0.98, 60)
    ax.imshow(np.exp(-1.8 * x)[None, :], extent=(0.02, 0.98, 0.36, 0.64), cmap="Greens", vmin=0.0, vmax=1.3, aspect="auto", interpolation="bicubic", zorder=1)
    for k, px in enumerate(np.linspace(0.12, 0.88, 6)):
        ax.plot([px], [0.50], "o", color=style.INK, ms=4.2, zorder=3)
    ax.add_patch(style.Arrow((0.10, 0.80), (0.62, 0.80), color=style.COLOR["probe"], lw=1.4))
    ax.add_patch(style.Arrow((0.90, 0.20), (0.38, 0.20), color=style.COLOR["control"], lw=1.4))
    ax.set(xlim=(-0.02, 1.02), ylim=(-0.02, 1.02), aspect="equal")


def _standing(ax):
    """the ground sublevels, one of them dark, over a standing wave of the control"""
    x = np.linspace(0.02, 0.98, 240)
    ax.fill_between(x, 0.10, 0.27 + 0.13 * np.cos(2 * np.pi * x / 0.24), color=style.COLOR["control"], alpha=0.75, lw=0)
    for k, px in enumerate(np.linspace(0.14, 0.86, 4)):
        _levels(ax, 0.62, (px,), 0.075, color=style.COLOR["interference sublevel"] if k == 2 else style.INK, lw=3.4 if k == 2 else 2.0)
    ax.plot([0.62], [0.72], "o", color=style.INK, ms=4.6)


def _lattice_map(ax):
    """a map of the occupation against two settings, with the best point"""
    x, y = np.meshgrid(np.linspace(-1, 1, 40), np.linspace(-1, 1, 40))
    ax.imshow(np.hypot(0.9 * (x - 0.15) + 0.5 * (y + 0.1), 1.3 * (y + 0.1) - 0.3 * (x - 0.15)), extent=(0.10, 0.94, 0.12, 0.92), origin="lower", cmap="viridis", vmin=0.0, vmax=1.9, aspect="auto",
              interpolation="bicubic", zorder=1)
    ax.plot([0.58], [0.48], marker="*", color="white", ms=7.5, mec=style.INK, mew=0.6, zorder=3)
    ax.set(xlim=(-0.02, 1.02), ylim=(-0.02, 1.02), aspect="equal")


def _three_starts(ax):
    """the occupation of three clouds that start at different temperatures and cool to nearly the same end"""
    t = np.linspace(0.0, 1.0, 120)
    ax.plot([0.08, 0.08, 0.96], [0.94, 0.08, 0.08], color=GRAY, lw=0.9, solid_joinstyle="miter")
    for top, end, color, ls in ((0.92, 0.22, style.OKABE_ITO["vermilion"], "-"), (0.64, 0.19, style.INK, style.DASHED), (0.40, 0.16, style.OKABE_ITO["blue"], style.DOTTED)):
        ax.plot(0.08 + 0.86 * t, end + (top - end) * np.exp(-5 * t), color=color, lw=1.6, ls=ls)


def _field_noise(ax):
    """a magnetic field that oscillates and fluctuates about its value, within a band"""
    x = np.linspace(0.04, 0.96, 260)
    rough = 0.05 * np.sin(61.0 * x) * np.sin(23.0 * x + 1.0) + 0.03 * np.sin(97.0 * x + 0.4)
    ax.add_patch(style.plt.Rectangle((0.04, 0.34), 0.92, 0.32, fc=style.LIGHT, ec="none", alpha=0.6))
    ax.plot([0.04, 0.96], [0.50, 0.50], color=GRAY, lw=0.8, ls=style.DASHED)
    ax.plot(x, 0.50 + 0.24 * np.sin(2 * np.pi * (x - 0.04) / 0.62) + rough, color=style.INK, lw=1.3)


def _reading(ax):
    """the two sidebands of a Raman spectrum, dashed with the hot atoms that the pulse misses in impure light"""
    x = np.linspace(0.04, 0.96, 300)
    peak = lambda c, h: h * np.exp(-((x - c) / 0.075) ** 2)
    ax.plot([0.04, 0.96], [0.10, 0.10], color=GRAY, lw=0.9)
    ax.plot(x, 0.10 + peak(0.27, 0.46), color=style.OKABE_ITO["vermilion"], lw=1.4, ls=style.DASHED)
    ax.plot(x, 0.10 + peak(0.27, 0.22) + peak(0.73, 0.76), color=style.INK, lw=1.5)


def _heavier(ax):
    """the ground sublevels of 87Rb and of 85Rb"""
    for y, m, color in ((0.62, 1, GRAY), (0.80, 2, GRAY), (0.14, 2, style.OKABE_ITO["vermilion"]), (0.32, 3, style.OKABE_ITO["vermilion"])):
        _levels(ax, y, 0.5 + 0.14 * np.arange(-m, m + 1), 0.05, color=color)


def _parameters(ax):
    """a curve of the occupation against a setting, with the range of the errors of a laboratory"""
    x = np.linspace(0.06, 0.94, 200)
    ax.add_patch(style.plt.Rectangle((0.36, 0.06), 0.30, 0.86, fc=style.LIGHT, ec="none", alpha=0.6))
    ax.plot([0.06, 0.94], [0.06, 0.06], color=GRAY, lw=0.9)
    ax.plot(x, 0.16 + 0.76 * np.where(x < 0.5, ((x - 0.5) / 0.44) ** 2, 0.45 * ((x - 0.5) / 0.44) ** 2), color=style.INK, lw=1.5)


def _free_tones(ax):
    """four tones of their own colors and powers that enter the core from both ends"""
    ax.add_patch(Rectangle((0.06, 0.12), 0.88, 0.07, fc=GRAY, ec="none"))
    ax.add_patch(Rectangle((0.06, 0.81), 0.88, 0.07, fc=GRAY, ec="none"))
    for y, tone, lw, side in ((0.70, "control", 2.2, 1), (0.57, "dark-state pump", 0.9, 1), (0.43, "probe", 1.2, -1), (0.30, "F = 2 repumper", 1.8, -1)):
        _go(ax, (0.02 if side > 0 else 0.98, y), (0.98 if side > 0 else 0.02, y), style.COLOR[tone], lw)


def _two_arms(ax):
    """a laser between the lines of the two ground levels, shifted to both by modulators"""
    ax.plot([0.04, 0.96], [0.40, 0.40], color=GRAY, lw=0.9)
    for x in (0.10, 0.15, 0.24, 0.80, 0.84, 0.92):
        ax.plot([x, x], [0.40, 0.66], color=style.OKABE_ITO["vermilion"], lw=1.3)
    ax.plot([0.50], [0.40], marker="D", ms=5.5, color=style.INK)
    _go(ax, (0.43, 0.24), (0.14, 0.24), style.INK, 1.2)
    _go(ax, (0.57, 0.24), (0.86, 0.24), style.INK, 1.2)


def _channels(ax):
    """two Lambda systems that share the sublevel of the probe"""
    _levels(ax, 0.08, (0.50,), 0.11)
    _levels(ax, 0.32, (0.16, 0.84), 0.11)
    _levels(ax, 0.92, (0.30, 0.70), 0.11)
    _go(ax, (0.47, 0.08), (0.31, 0.90), style.COLOR["second probe"])
    _go(ax, (0.53, 0.08), (0.69, 0.90), style.COLOR["probe"])
    _go(ax, (0.16, 0.32), (0.28, 0.90), style.COLOR["control"], 1.6)
    _go(ax, (0.84, 0.32), (0.72, 0.90), style.COLOR["control"], 1.6)


def _pulse_train(ax):
    """a train of Raman pulses, with the light that follows each of them"""
    x = np.linspace(0, 1, 40)
    for k in range(4):
        ax.fill_between(0.05 + 0.23 * k + 0.17 * x, 0.42, 0.42 + 0.42 * np.sin(np.pi * x) ** 2, color="#882255", lw=0)
        ax.add_patch(Rectangle((0.225 + 0.23 * k, 0.12), 0.035, 0.20, fc=style.OKABE_ITO["bluish_green"], ec="none"))
    for y in (0.42, 0.12):
        ax.plot([0.03, 0.97], [y, y], color=GRAY, lw=0.8)


def _raman(ax):
    """a Raman pulse down one level of the well and the light that pumps the atom back"""
    x = np.linspace(-1, 1, 100)
    for c in (0.27, 0.73):
        ax.plot(c + 0.20 * x, 0.12 + 0.62 * x ** 2 + (0.18 if c > 0.5 else 0.0), color=GRAY, lw=1.1)
    _levels(ax, 0.26, (0.27,), 0.09)
    _levels(ax, 0.50, (0.27,), 0.13)
    _levels(ax, 0.44, (0.73,), 0.09)
    _go(ax, (0.33, 0.50), (0.68, 0.46), "#882255", 1.6)
    _go(ax, (0.70, 0.42), (0.36, 0.27), style.COLOR["dark-state pump"], 1.4)


def _regions(ax):
    """a map whose fields have the color of the best scheme"""
    c = {"a": style.OKABE_ITO["blue"], "b": style.OKABE_ITO["vermilion"], "c": style.OKABE_ITO["bluish_green"]}
    for i, row in enumerate(("aabb", "abbb", "acbb", "cccc")):
        for j, k in enumerate(row):
            ax.add_patch(Rectangle((0.08 + 0.215 * j, 0.08 + 0.215 * i), 0.195, 0.195, fc=c[k], ec="none", alpha=0.8))


def _program(ax):
    """the power of two tones that relax to their last values"""
    x = np.linspace(0, 1, 60)
    ax.plot(0.1 + 0.8 * x, 0.25 + 0.6 * np.exp(-5 * x), color=style.OKABE_ITO["vermilion"], lw=1.8, solid_capstyle="round")
    ax.plot(0.1 + 0.8 * x, 0.6 - 0.42 * np.exp(-5 * x), color=style.OKABE_ITO["blue"], lw=1.8, solid_capstyle="round")


def _turning(ax):
    """the field of circular light, which turns about the fiber axis"""
    a = np.linspace(0.25 * np.pi, 2.05 * np.pi, 80)
    ax.plot(0.5 + 0.32 * np.cos(a), 0.5 + 0.32 * np.sin(a), color=style.OKABE_ITO["vermilion"], lw=1.8, solid_capstyle="round")
    ax.annotate("", (0.5 + 0.32 * np.cos(a[-1] + 0.14), 0.5 + 0.32 * np.sin(a[-1] + 0.14)), (0.5 + 0.32 * np.cos(a[-1]), 0.5 + 0.32 * np.sin(a[-1])), arrowprops=dict(arrowstyle="-|>", color=style.OKABE_ITO["vermilion"], lw=1.4, mutation_scale=8))
    ax.plot([0.5], [0.5], ls="none", marker="o", ms=4, color=style.INK)


def _pulse_stored(ax):
    """a light pulse before and after its storage in the atoms"""
    x = np.linspace(0, 1, 160)
    for c, color in ((0.2, style.OKABE_ITO["blue"]), (0.8, style.OKABE_ITO["vermilion"])):
        ax.plot(x, 0.3 + 0.5 * np.exp(-0.5 * ((x - c) / 0.06) ** 2), color=color, lw=1.6, clip_on=True)
    ax.plot([0.38, 0.46, 0.54, 0.62], [0.36] * 4, ls="none", marker="o", ms=3.4, color=style.INK, zorder=4)


def _timeline(ax):
    """the outputs of a control system, one above the other"""
    for y, color, on in ((0.70, style.OKABE_ITO["vermilion"], ((0.0, 0.28),)), (0.42, style.OKABE_ITO["blue"], ((0.28, 0.66),)), (0.14, style.OKABE_ITO["bluish_green"], ((0.70, 0.76), (0.80, 0.86), (0.90, 0.96)))):
        ax.plot([0.02, 0.98], [y, y], color=GRAY, lw=0.8)
        for a, b in on:
            ax.add_patch(Rectangle((max(a, 0.02), y), b - max(a, 0.02), 0.18, fc=color, ec="none"))


def _noisy(ax):
    """a noisy signal and what a servo leaves of it"""
    x, rng = np.linspace(0.02, 0.98, 70), np.random.default_rng(7)
    ax.plot(x, 0.68 + 0.10 * rng.standard_normal(70), color=style.OKABE_ITO["vermilion"], lw=0.9)
    ax.plot(x, 0.24 + 0.018 * rng.standard_normal(70), color=style.OKABE_ITO["blue"], lw=1.1)


def _two_readings(ax):
    """two independent measurements of one value"""
    ax.axvspan(0.44, 0.56, color=style.LIGHT, alpha=0.7, lw=0)
    for y, x, e, color in ((0.68, 0.52, 0.15, style.OKABE_ITO["blue"]), (0.30, 0.47, 0.11, style.OKABE_ITO["vermilion"])):
        ax.plot([x - e, x + e], [y, y], color=color, lw=1.4)
        ax.plot([x], [y], ls="none", marker="o", ms=5, color=color)


def _tripod(ax):
    """three ground sublevels on one excited sublevel"""
    _levels(ax, 0.08, (0.16,), 0.11)
    _levels(ax, 0.30, (0.50, 0.84), 0.11)
    _levels(ax, 0.92, (0.50,), 0.13)
    _go(ax, (0.16, 0.08), (0.42, 0.90), style.COLOR["probe"])
    _go(ax, (0.50, 0.30), (0.50, 0.90), style.COLOR["control"], 1.6)
    _go(ax, (0.84, 0.30), (0.58, 0.90), style.OKABE_ITO["vermilion"], 1.6)


def _two_beams(ax):
    """an atom in its site, with the light of the lattice from both ends and a second beam"""
    x = np.linspace(0, 1, 160)
    ax.plot(x, 0.30 - 0.20 * np.cos(2 * np.pi * (x - 0.5)), color=style.OKABE_ITO["vermilion"], lw=1.3)
    ax.plot([0.5], [0.17], ls="none", marker="o", ms=5, color=style.OKABE_ITO["blue"], zorder=4)
    for a, b, y, color in ((0.04, 0.38, 0.84, style.OKABE_ITO["vermilion"]), (0.96, 0.62, 0.84, style.OKABE_ITO["vermilion"]), (0.04, 0.38, 0.66, style.OKABE_ITO["reddish_purple"])):
        _go(ax, (a, y), (b, y), color, 1.5)


def _cesium(ax):
    """the sixteen ground sublevels of cesium with the end pair in color"""
    for y, F, pair in ((0.22, 3, -3), (0.52, 4, -1)):
        for m in range(-F, F + 1):
            _levels(ax, y, (0.5 + 0.115 * m,), 0.045, lw=2.2 if m == pair else 1.2, color=style.OKABE_ITO["vermilion"] if m == pair else style.INK)
    ax.text(0.5, 0.86, "Cs", ha="center", va="center", fontsize=style.TEXT_MIN_PT + 5, fontweight="bold")


ICONS = {"launch": _launch, "cesium": _cesium, "lattice_light": _two_beams, "tripods": _tripod, "sequences": _timeline, "noise": _noisy, "claims": _two_readings, "three_level": _three_level, "lattice_motion": _site, "d1_manifold": _manifold, "eom_aom": _tones, "stark_zeeman": _shifts, "second_dark_state": _fano, "f1_interference": _two_paths,
         "cloud": lambda ax: _core(ax, True), "radial_motion": _orbit, "trajectories": _jumps, "d2_line": _d2, "pump_laser": _pump, "second_drive": lambda ax: _tones(ax, True),
         "polarization": _ellipse, "raman_thermometry": _sidebands, "light_powers": _powers, "stretched_pair": _stretched, "initial_temperature": _temperature,
         "guided_mode": _guided_mode, "transport": _transport, "anti_trapping": _anti, "trapping_wavelength": _wavelength, "density": _shared_site, "tolerances": _parameters,
         "lp02_lattice": _lobe, "optical_depth": _thick, "dark_states": _standing, "lattice_map": _lattice_map, "field_noise": _field_noise, "thermometry_claims": _reading, "rubidium85": _heavier, "three_starts": _three_starts,
         "free_tones": _free_tones, "aom_light": _two_arms, "cooling_channels": _channels, "repeated_pulses": _pulse_train, "raman_cooling": _raman, "best_scheme": _regions, "changing_light": _program, "circular_lattice": _turning, "uses": _pulse_stored}
TITLES = {"launch": "launch into\nthe fiber", "cesium": "cesium in the\nsame lattice", "lattice_light": "pulses with the\nlattice light", "tripods": "tripods and\ndouble EIT", "sequences": "experimental\nsequences", "noise": "noise and its\nmitigation", "claims": "estimators of\nthe occupation", "three_level": "three-level\nmodel", "lattice_motion": "lattice-site\nmotion", "d1_manifold": "sixteen D1\nsublevels", "eom_aom": "four tones\nof one laser",
          "stark_zeeman": "Zeeman and\nStark shifts", "second_dark_state": "second dark\nresonance", "f1_interference": "paths through\nF′ = 1", "cloud": "thermal\ncloud",
          "radial_motion": "radial\nmotion", "trajectories": "quantum\ntrajectories", "d2_line": "the D2 line", "pump_laser": "pump laser,\nD1 line", "second_drive": "second EOM\ntone, D2 line",
          "polarization": "polarization\npurity", "raman_thermometry": "Raman\nthermometry", "light_powers": "returned light,\nlattice power", "stretched_pair": "stretched pair,\nD2 line", "initial_temperature": "temperature,\ntwo AOM tones", "guided_mode": "light in two\nguided modes",
          "transport": "loading and\ntransport", "anti_trapping": "anti-trapped\nexcited state", "trapping_wavelength": "trapping\nwavelength", "density": "atomic\ndensity", "tolerances": "tolerances\nand tuning",
          "lp02_lattice": "lattice in\nLP$_{02}$", "optical_depth": "optically\nthick cloud",
          "dark_states": "dark states,\nstanding wave", "lattice_map": "map of the\nlattice", "field_noise": "noise of the\nmagnetic field", "thermometry_claims": "thermometry in\nimpure light", "rubidium85": "isotope\n⁸⁵Rb", "free_tones": "independent\ntones", "aom_light": "light from\nAOMs alone", "cooling_channels": "two and three\nchannels",
          "repeated_pulses": "repeated\nRaman pulses", "raman_cooling": "Raman sideband\ncooling", "best_scheme": "schemes under\nequal conditions", "changing_light": "time-dependent\nlight", "circular_lattice": "circularly\npolarized lattice", "uses": "applications of\nthe cooled cloud", "three_starts": "three initial\ntemperatures"}

# The five steps of the model for model_figure: the name, the drawing, what the step holds, its equation and its files
MODEL = (
    ("light", lambda ax: _tones(ax, True), "the tones of one laser,\none EOM and one AOM", r"$\mathit{\nu} = \mathit{\nu}_\mathrm{L} + \mathit{n}\mathit{f}_\mathrm{EOM} + \mathit{f}_\mathrm{A}$", "free.py\ntrap.py"),
    ("atom", _manifold, "every sublevel, from the\nfull diagonalization", r"$\mathit{A}\,\mathbf{I}\cdot\mathbf{J} + \mathit{\mu}_\mathrm{B}\,\mathit{g}\,\mathit{B} - \mathit{\alpha E}^2/2$", "structure.py\nd1.py"),
    ("lattice site", _site, "the bound levels and the\nrecoil of every photon", r"$\mathit{p}^2/2\mathit{m} + \mathit{U}(\mathit{r})\,\sin^2 \mathit{k}_\mathrm{t}\mathit{z}$", "trap.py\nmotion.py"),
    ("moving atom", _orbit, "an orbit across the core,\nwith quantum jumps", r"$\mathit{i}\mathit{\hbar}\,\dot{\mathit{\psi}} = (\mathit{H} - \mathit{i\hbar}\Gamma/2)\,\mathit{\psi}$", "orbits.py\ntrajectories.py"),
    ("cloud", lambda ax: _core(ax, True), "the mean over the atoms\nof a thermal cloud", r"$\langle\mathit{n}\rangle \pm$ standard error", "ensemble.py\noptima.py"))

def model_figure(root):
    """how the model works: the five steps from the light to the mean axial occupation of the cloud, each with its equation and its files in core/"""
    H, WIDE, GAP = 5.7, 3.24, 0.36
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, H * style.CM))
    style.setup()
    page = fig.add_axes([0, 0, 1, 1])
    page.set_gid("decoration")
    page.set_axis_off()
    page.set(xlim=(0, 17.8), ylim=(0, H))
    for k, (name, draw, holds, equation, files) in enumerate(MODEL):
        x0 = 0.08 + (WIDE + GAP) * k
        page.add_patch(FancyBboxPatch((x0, 0.08), WIDE, H - 0.16, boxstyle="round,pad=0.0,rounding_size=0.10", fc="white", ec=style.LIGHT, lw=0.8))
        page.add_patch(FancyBboxPatch((x0 + 0.04, H - 0.72), WIDE - 0.08, 0.60, boxstyle="round,pad=0.0,rounding_size=0.08", fc="#EAF1F7", ec="none"))
        page.text(x0 + WIDE / 2, H - 0.42, "%d  %s" % (k + 1, name), ha="center", va="center", fontsize=style.TEXT_MIN_PT + 1.5)
        side = 1.75
        ax = fig.add_axes([(x0 + (WIDE - side) / 2) / 17.8, (H - 0.90 - side) / H, side / 17.8, side / H])
        ax.set_gid("decoration")
        ax.set_axis_off()
        ax.set(xlim=(-0.02, 1.02), ylim=(-0.02, 1.02), aspect="equal")
        draw(ax)
        page.text(x0 + WIDE / 2, 2.42, holds, ha="center", va="center", linespacing=1.2, **SMALL)
        page.text(x0 + WIDE / 2, 1.52, equation, ha="center", va="center", fontsize=style.TEXT_MIN_PT + 0.5)
        page.text(x0 + WIDE / 2, 0.62, files, ha="center", va="center", family="monospace", color=style.OKABE_ITO["blue"], linespacing=1.25, **SMALL)
        if k + 1 < len(MODEL):
            page.add_patch(style.Arrow((x0 + WIDE + 0.02, H - 1.78), (x0 + WIDE + GAP - 0.02, H - 1.78), color=style.INK, lw=1.1))
    save(fig, os.path.join(root, "images"), "model", [])

def _dots_and_bars(ax):
    for y, x, w, color in ((0.86, 0.30, 0.10, INK["D2"]), (0.62, 0.44, 0.14, INK["D2"]), (0.38, 0.60, 0.10, INK["D1"]), (0.14, 0.78, 0.16, INK["D1"])):
        ax.plot([x - w, x + w], [y, y], color=color, lw=2.4)
        ax.plot([x], [y], marker="o", ms=8, color=color)
    ax.plot([0.02, 0.02, 1.0], [0.98, 0.0, 0.0], color=GRAY, lw=1.8)

def _diagonal(ax):
    ax.plot([0.02, 0.02, 1.0], [0.98, 0.0, 0.0], color=GRAY, lw=1.8)
    ax.plot([0.06, 0.96], [0.04, 0.94], color=GRAY, lw=1.8, ls=style.DASHED)
    for x, e in ((0.18, 0.015), (0.32, -0.02), (0.46, 0.02), (0.61, -0.01), (0.77, 0.02), (0.90, -0.015)):
        ax.plot([x], [x - 0.02 + e], marker="s", ms=8, color=INK["D2"])

def _prompt(ax):
    ax.add_patch(FancyBboxPatch((0.0, 0.10), 1.0, 0.80, boxstyle="round,pad=0.0,rounding_size=0.05", fc="#22303C", ec="none"))
    ax.plot([0.10, 0.20, 0.10], [0.74, 0.65, 0.56], color="white", lw=2.8)
    ax.plot([0.28, 0.66], [0.65, 0.65], color=style.OKABE_ITO["sky_blue"], lw=4.4)
    ax.plot([0.10, 0.80], [0.42, 0.42], color=style.LIGHT, lw=2.8)
    ax.plot([0.10, 0.56], [0.27, 0.27], color=style.LIGHT, lw=2.8)

def _page(ax):
    ax.add_patch(Rectangle((0.14, 0.0), 0.72, 1.0, fc="white", ec=style.INK, lw=2))
    x = np.linspace(0.24, 0.76, 60)
    ax.plot(x, 0.60 + 0.28 * np.exp(-((x - 0.5) / 0.09) ** 2), color=style.COLOR["control"], lw=2.6)
    ax.plot([0.24, 0.24, 0.76], [0.90, 0.58, 0.58], color=GRAY, lw=1.6)
    for y, w in ((0.44, 0.52), (0.34, 0.52), (0.24, 0.52), (0.14, 0.34)):
        ax.plot([0.24, 0.24 + w], [y, y], color=GRAY, lw=2.2)

CARDS = (("results", _dots_and_bars, "Results", "every scheme,\nevery condition"), ("testing", _diagonal, "Tests", "one command,\none minute"),
         ("start", _prompt, "Run and extend", "a guide and the\nopen questions"), ("latex", _page, "Text and figures", "LaTeX, PDF and\nvector figures"))

def cards_figure(root):
    """the four entries of the first page, one image each (images/card_NAME.png), which the README links to a page"""
    W, H = style.WIDTH_CM["one"], 5.8
    for name, draw, title, line in CARDS:
        fig = style.plt.figure(figsize=(W * style.CM, H * style.CM))
        style.setup()
        page = fig.add_axes([0, 0, 1, 1])
        page.set_gid("decoration")
        page.set_axis_off()
        page.set(xlim=(0, W), ylim=(0, H))
        page.add_patch(FancyBboxPatch((0.05, 0.05), W - 0.10, H - 0.10, boxstyle="round,pad=0.0,rounding_size=0.28", fc="#F4F8FB", ec=style.OKABE_ITO["blue"], lw=1.6))
        ax = fig.add_axes([0.70 / W, 2.45 / H, 2.8 / W, 2.8 / H])
        ax.set_gid("decoration")
        ax.set_axis_off()
        ax.set(xlim=(-0.04, 1.04), ylim=(-0.04, 1.04), aspect="equal")
        draw(ax)
        page.text(3.95, 3.85, line, ha="left", va="center", linespacing=1.25, fontsize=2 * style.TEXT_MIN_PT)
        page.text(W / 2, 1.18, title, ha="center", va="center", fontsize=3.1 * style.TEXT_MIN_PT, color=style.OKABE_ITO["blue"], fontweight="bold")
        save(fig, os.path.join(root, "images"), "card_" + name, [], margin_inch=0.05)


def on_map(chapter, q):
    """[(height, text)] that the map of the chapters prints for the headline q of a chapter: "%s at 20 dB" as a value of <n> with its condition, which takes a line of its own, and other words as they are. The numbers have the form
    that they have on the pages, powers of ten up to chapter 10 and decimals after it"""
    n = q["n_10ms"] if "n_10ms" in q else q["n_window"]            # after 10 ms, or the mean from 7 to 10 ms
    said = _sci_text(n) if n < 0.01 and int(chapter[:2]) < 11 else pages.plain(n)
    label = q.get("label") or NUMBER
    of_n = label.startswith("%s") and "µK" not in label
    rows = ((0.47, NUMBER), (0.18, label[2:].lstrip(", "))) if of_n else ((0.47 if label == NUMBER else 0.33, label),)
    return [(y, words % said if "%s" in words else words) for y, words in rows]


def chapters_figure(root):
    """the map of the chapters: a row for each theme of core.pages.THEMES, and for each chapter a drawing of what it adds and <n> after 10 ms at its end"""
    from .pages import THEMES
    WIDE, HIGH, ROW, LEFT = 2.15, 2.76, 2.90, 2.38                    # a card, the step from row to row and the column of the themes (cm)
    H = ROW * len(THEMES) + 0.12
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, H * style.CM))
    style.setup()
    page = fig.add_axes([0, 0, 1, 1])
    page.set_gid("decoration")
    page.set_axis_off()
    page.set(xlim=(0, 17.8), ylim=(0, H))
    sources = []
    for i, (name, _, chapters) in enumerate(THEMES):
        y0 = H - ROW * (i + 1) + 0.04
        page.add_patch(FancyBboxPatch((0.06, y0), LEFT - 0.22, HIGH, boxstyle="round,pad=0.0,rounding_size=0.08", fc="#EAF1F7", ec="none"))
        page.text(0.06 + (LEFT - 0.22) / 2, y0 + HIGH / 2, "\n".join(textwrap.wrap(name, 12)), ha="center", va="center", fontsize=style.TEXT_MIN_PT + 1.5, linespacing=1.25)
        for j, c in enumerate(c for c in chapters if c[3:] in ICONS):
            x0 = LEFT + (WIDE + 0.05) * j
            results = os.path.join(places.folder(root, c), "results")
            source = next((p for p in (os.path.join(results, "headline.json"), os.path.join(results, "optimum.json")) if os.path.exists(p)), None)
            if source is None:                                     # a chapter that is still being computed
                continue
            sources.append(source)
            with open(source, encoding="utf-8") as f:
                q = json.load(f)
            page.add_patch(FancyBboxPatch((x0, y0), WIDE, HIGH, boxstyle="round,pad=0.0,rounding_size=0.08", fc="white", ec=style.LIGHT, lw=0.8))
            page.text(x0 + 0.12, y0 + HIGH - 0.24, "%d" % int(c[:2]), ha="left", va="center", fontsize=style.TEXT_MIN_PT + 1.5, fontweight="bold")
            side = 1.14
            ax = fig.add_axes([(x0 + (WIDE - side) / 2 + 0.08) / 17.8, (y0 + HIGH - side - 0.10) / H, side / 17.8, side / H])
            ax.set_gid("decoration")
            ax.set_axis_off()
            ax.set(xlim=(-0.02, 1.02), ylim=(-0.02, 1.02), aspect="equal")
            ICONS[c[3:]](ax)
            page.text(x0 + WIDE / 2, y0 + 1.08, TITLES[c[3:]], ha="center", va="center", linespacing=1.05, **SMALL)
            for y, words in on_map(c, q):
                page.text(x0 + WIDE / 2, y0 + y, words, ha="center", va="center", linespacing=1.05, **SMALL)
    save(fig, os.path.join(root, "images"), "chapters", sources)

def lines_figure(root):
    """the excited sublevels of the two lines on one frequency scale, without the light of the lattice (gray) and at its antinode on the axis (thick), from the diagonalization of
    core.structure near zero field, with the frequency at which the probe and the control meet at the optimum of each line on the axis (chapter 11)"""
    U, B = trap.depth_MHz(), 0.06
    low = {}
    for q in _load(root, "11_d2_line", "minima.json")["minima"]:
        if q["window_G"][0] >= 0 and (q["line"] not in low or q["B_G"] < low[q["line"]]["B_G"]):
            low[q["line"]] = q
    fig, axs = style.figure("two", 6.6, ncols=2, sharey=True)
    fig.subplots_adjust(left=0.095, right=0.985, bottom=0.165, top=0.895, wspace=0.06)
    for j, (line, ax) in enumerate(zip(("D1", "D2"), axs)):
        states = structure.STATES if line == "D1" else structure.STATES_D2
        free, held = ((structure.eigenstates("5P1/2", B, u) if line == "D1" else structure.eigenstates_d2(B, u, "full"))[0] for u in (0.0, U))
        zero = float(np.mean([e for e, (F, m) in zip(free, states) if F == 2]))
        top = float(held[list(states).index((2, 0))]) - zero + low[line]["settings"]["Delta_MHz"]
        for (F, m), e0, e1 in zip(states, free, held):
            ax.plot([m - 0.42, m + 0.42], [e0 - zero] * 2, color=style.LIGHT, lw=1.0, solid_capstyle="butt", zorder=2)
            ax.plot([m - 0.42, m + 0.42], [e1 - zero] * 2, color=INK[line], lw=2.0, solid_capstyle="butt", zorder=3)
        ax.axhline(top, color=style.COLOR["control"], lw=1.0, ls=style.DASHED, zorder=1)
        ax.text(-3.65, top + 12, "probe and control", color=style.COLOR["control"], ha="left", va="bottom", **SMALL)
        for F in sorted({F for F, _ in states}):
            level = float(np.mean([e for e, (G, m) in zip(held, states) if G == F])) - zero
            ax.text(4.85, level - (28 if F == 2 else 0), "F′ = %d" % F, ha="right", va="center", **SMALL)
        ax.set(xlim=(-3.75, 5.0), ylim=(-880, 350), xticks=range(-3, 4), xlabel="magnetic quantum number m", title="%s line" % line)
        ax.set_xticklabels(["−3", "−2", "−1", "0", "+1", "+2", "+3"])
        style.panel(ax, "ab"[j], y=1.02)
    axs[0].set_ylabel("frequency from F′ = 2 (MHz)")
    save(fig, os.path.join(root, "images"), "lines", [os.path.join(places.folder(root, "11_d2_line"), "results", "minima.json")])

@keep.kept("cloud.py", "trap.py", "motion.py", "d1.py", "structure.py", "ensemble.py")
def _resonances(x, points=45):
    """core.cloud.local_resonance on the D1 line at the coordinates x, at points radii from the axis to the cut: (r, the axial frequency, the narrow resonance seen from the
    two-photon resonance of the light-shifted clock states, its width), in um and kHz"""
    from . import cloud, ensemble
    p, r = ensemble.problem("D1"), np.linspace(0.0, cloud.cut_radius_um(), points)
    q = [cloud.local_resonance(p, np.array(x), a) for a in r]
    return r, np.array([v["omega_z_kHz"] for v in q]), np.array([v["omega_z_kHz"] + v["epsilon_kHz"] for v in q]), np.array([v["gamma_plus_kHz"] for v in q])

def schemes_figure(root):
    """the red sideband of an atom across the core against the resonance that cools it: that of EIT, which the control light places, and one placed by the laser frequencies or
    by the field, as in Raman sideband cooling. The settings are those of the cloud of chapter 10"""
    from . import cloud
    r, wz, narrow, width = _resonances(tuple(_load(root, "10_trajectories", "optimum.json")["refinement"]["x"]))
    fig, ax = style.figure("one", 6.6)
    fig.subplots_adjust(left=0.17, right=0.965, bottom=0.165, top=0.80)
    R = r[-1] * np.sin(0.5 * np.pi * np.linspace(0, 1, 160))         # dense at the cut, where the density falls as a root
    P = np.array([cloud.radial_density(x, "default") for x in R])
    ax.fill_between(R, 60, 60 + 70 * P / P.max(), color=style.LIGHT, alpha=0.6, lw=0, zorder=1)
    ax.text(9.0, 72, "atoms at 200/30 µK", ha="center", va="center", **SMALL)
    ax.fill_between(r, narrow - width / 2, narrow + width / 2, color=style.COLOR["control"], alpha=0.25, lw=0, zorder=2)
    ax.plot(r, narrow, color=style.COLOR["control"], lw=style.DATA_PT, zorder=3, label="resonance of EIT cooling, with its width")
    ax.plot(r, wz, color=style.INK, lw=style.DATA_PT, ls=style.DASHED, zorder=4, label="red sideband of the atom")
    ax.axhline(float(np.interp(8.0, r, wz)), color=style.OKABE_ITO["vermilion"], lw=style.DATA_PT, ls=":", zorder=2, label="a resonance fixed by lasers or field")
    ax.set(xlim=(0, r[-1]), ylim=(60, 400), xlabel="distance from the axis (µm)", ylabel="frequency (kHz)")
    fig.legend(*ax.get_legend_handles_labels(), loc="upper left", bbox_to_anchor=(0.14, 1.0), labelspacing=0.25, **SMALL)
    save(fig, os.path.join(root, "images"), "schemes", [os.path.join(places.folder(root, "10_trajectories"), "results", "optimum.json")])

def pairs_figure(root):
    """how far the two-photon resonance of each pair of ground sublevels moves for an error of the field along the fiber, from the diagonalization at the depth of the lattice, against
    the width of the narrow resonance at the optimum of chapter 7"""
    from . import cloud, parameters as par
    U, B0 = trap.depth_MHz(), par.CLOCK_FIELD_G

    def pair(g, e, B):
        E = structure.eigenstates("5S1/2", B, U)[0]
        return 1e3 * (E[structure.STATES.index(e)] - E[structure.STATES.index(g)])
    dB = np.geomspace(1e-3, 10, 60)
    clock = lambda B: pair((1, -1), (2, 1), B)
    rows = (("stretched pair |1,+1⟩, |2,+2⟩", [abs(pair((1, 1), (2, 2), b) - pair((1, 1), (2, 2), 0.0)) for b in dB], style.OKABE_ITO["vermilion"], style.DASHED),
            ("second Λ system |1,0⟩, |2,+2⟩", [abs(pair((1, 0), (2, 2), b) - pair((1, 0), (2, 2), 0.0)) for b in dB], style.OKABE_ITO["reddish_purple"], "-"),
            ("clock pair near zero field", [abs(clock(b) - clock(0.0)) for b in dB], style.COLOR["control"], style.DASHED),
            ("clock pair at %.2f G" % B0, [abs(clock(B0 + b) - clock(B0)) for b in dB], style.COLOR["control"], "-"))
    w = _load(root, "07_f1_interference", "optimum.json")["refinement"]["x"]
    width = cloud.local_resonance(_seven(), np.array(w), 0.0)["gamma_plus_kHz"]
    fig, ax = style.figure("one", 7.0)
    fig.subplots_adjust(left=0.18, right=0.965, bottom=0.155, top=0.76)
    for name, y, color, ls in rows:
        shown = dB <= (1.0 if "near zero" in name else 10.0)
        ax.plot(dB[shown], np.array(y)[shown], color=color, ls=ls, lw=style.DATA_PT, label=name, zorder=3)
    ax.axhline(width, color=style.INK, lw=style.FRAME_PT, ls=":", zorder=2)
    ax.text(3.0, width / 1.35, "width of the narrow resonance", ha="right", va="top", **SMALL)
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set(xlim=(1e-3, 10), ylim=(1e-3, 1e5), xlabel="error of the field along the fiber (G)", ylabel="shift of the resonance (kHz)")
    fig.legend(*ax.get_legend_handles_labels(), loc="upper left", bbox_to_anchor=(0.15, 1.0), labelspacing=0.25, **SMALL)
    save(fig, os.path.join(root, "images"), "pairs", [os.path.join(places.folder(root, "07_f1_interference"), "results", "optimum.json")])

def _seven():
    """the problem of chapter 7 in the form that core.cloud.local_resonance takes"""
    from . import ensemble
    return ensemble.problem("D1")

CONFIGURATIONS = {"D2 tone": ("clock pair, D2 line, second EOM tone", dict(color=INK["D2"], marker="s", ls=style.DASHED, mfc="white")),
                  "D1": ("clock pair, D1 line, no pump", dict(color=style.INK, marker="D", ls=style.DASHED, mfc="white")),
                  "D2 stretched": ("stretched pair, D2 line", dict(color=INK["D2"], marker="s", ls="-")),
                  "D1 stretched": ("stretched pair, D1 line", dict(color=style.OKABE_ITO["vermilion"], marker="o", ls="-")),
                  "D2 further line": ("stretched pair, D2 line, one more weak line", dict(color=INK["D2"], marker="v", ls=style.DOTTED))}
FURTHER_MHZ = 0.8                         # the Rabi frequency of the further weak line of chapter 27 in the last of these

def configurations(root):
    """{condition: {configuration: [(value, <n> between 7 and 10 ms, its standard error)]}} with every setting held at the design, for the error of the field (G), the extinction
    ratio (dB, None for pure light), the returned fraction, the power of each lattice beam (W) and the initial temperature. Of two signs or phases the worse one counts"""
    q = lambda r: (r["n_window"], r["sem_window"])
    have = lambda chapter, name: os.path.exists(os.path.join(places.folder(root, chapter), "results", name)) if chapter in places.numbered(root) else False
    out = {k: {} for k in ("field", "purity", "light", "lattice", "start", "modes")}
    def add(condition, name, rows):
        worst = {}
        for value, r in rows:
            if value not in worst or r["n_window"] > worst[value]["n_window"]:
                worst[value] = r
        out[condition][name] = [(value,) + q(r) for value, r in worst.items()]
    add("field", "D2 tone", [(abs(r["error_G"]), r) for r in _load(root, "13_second_drive", "field.json")["lines"]["D2"]])
    add("field", "D1", [(abs(r["error_G"]), r) for r in _load(root, "11_d2_line", "cloud_field.json")["clouds"]["D1"]])
    for name, file in (("D2 tone", "pump.json"), ("D1", "plain.json")):
        add("purity", name, [(r["extinction_dB"], r) for r in _load(root, "14_polarization", file)["lines"][name] if r.get("power_step", 0) == 0 and r["extinction_dB"] in (None, 20.0, 10.0)])
    design = {"D2 tone": "second tone on the EOM", "D1": "without the pump"}
    final = {n: next(r for r in _load(root, "13_second_drive", "final.json")["lines"][n[:2]]["rows"] if r["name"] == design[n]) for n in design}
    for condition, file, key, center in (("light", "light.json", "R", 0.5), ("lattice", "power.json", "power_W", 0.5)):
        if have("16_light_powers", file):
            for name in design:
                add(condition, name, [(r[key], r["held"]) for r in _load(root, "16_light_powers", file)["clouds"][name]] + [(center, final[name])])
    if have("17_stretched_pair", "tolerance.json"):
        pairs = {"D1 stretched": "along", "D2 stretched": "D2 along"}
        home = {n: _load(root, "17_stretched_pair", "final.json")["pairs"][k]["home"] for n, k in pairs.items()}
        for name, pair in pairs.items():
            rows = _load(root, "17_stretched_pair", "tolerance.json")["pairs"][pair]
            still = lambda r, free: all(r[k] == v for k, v in (("field_mG", 0), ("angle_deg", 0), ("extinction_dB", None), ("R", 0.5)) if k != free)
            add("field", name, [(1e-3 * abs(r["field_mG"]), r) for r in rows if still(r, "field_mG")])
            add("purity", name, [(r["extinction_dB"], r) for r in rows if still(r, "extinction_dB")])
            add("light", name, [(r["R"], r) for r in rows if still(r, "R")])
        if have("17_stretched_pair", "lattice.json"):
            for name, pair in pairs.items():
                rows = _load(root, "17_stretched_pair", "lattice.json")["pairs"].get(pair, [])
                if rows:
                    add("lattice", name, [(r["power_W"], r["held"]) for r in rows] + [(0.5, home[name])])
    if have("27_dark_states", "impure.json"):
        rows = [r for r in _load(root, "27_dark_states", "impure.json")["clouds"] if (r["case"], r["rabi_MHz"]) == ("with a further line", FURTHER_MHZ) and r["dB"] in (None, 20.0, 10.0)]
        add("purity", "D2 further line", [(r["dB"], r["cloud"]) for r in rows])
    if have("18_initial_temperature", "starts.json"):
        for name, rows in _load(root, "18_initial_temperature", "starts.json")["clouds"].items():
            if name in CONFIGURATIONS:
                add("start", name, [(r["start"], r["held"]) for r in rows])
    if have("19_guided_mode", "shares.json"):
        for name, cloud_ in _load(root, "19_guided_mode", "shares.json")["clouds"].items():
            add("modes", name, [(0.0, cloud_["pure"])] + [(100 * r["share"], r) for r in cloud_["both"]])
    return out

# of a configuration: its electro-optic modulators with the one of the Raman pulses that read <n> (chapter 45), whether both beams enter the core from outside, a laser for the D1 line, the field, its error that raises <n> by half,
# and whether the field is tilted from the fiber, which takes a second pair of coils
ADDED = ("EOMs\nin all", "light from\nboth ends", "795 nm\nlaser", "field\n(G)", "held\nto", "tilted\nfield")
_CLOCK, _STRETCHED = "clock pair |1,−1⟩, |2,+1⟩", "stretched pair |1,+1⟩, |2,+1⟩"
# configuration: its label, its additions in the order of ADDED, and the error of the field that it tolerates
BEST = {"D2 tone": ("D2 line, second EOM tone,\n" + _CLOCK, (1, 0, 0, 0, 0, 0), "1 G"), "D2 stretched": ("D2 line,\n" + _STRETCHED, (1, 0, 0, 0, 1, 1), "10 mG"), "D1": ("D1 line, no pump,\n" + _CLOCK, (0, 0, 1, 0, 1, 0), "20 mG"),
        "D1 laser": ("D1 line, 780 nm pump,\n" + _CLOCK, (0, 0, 1, 1, 0, 0), "1 G"), "D1 stretched": ("D1 line,\n" + _STRETCHED, (0, 0, 1, 0, 1, 1), "20 mG")}
_HEAVY = "stretched pair |2,+2⟩, |3,+2⟩"
# the clouds of chapter 32, whose modulators take the place of the EOM
BEST_FREE = {("D2", "clock"): ("D2 line, free tones,\n" + _CLOCK, (0, 1, 0, 0, 0, 0), "0.3 G"), ("D2", "stretched"): ("D2 line, free tones,\n" + _STRETCHED, (0, 1, 0, 0, 1, 0), "10 mG"),
             ("D1", "stretched"): ("D1 line, free tones,\n" + _STRETCHED, (0, 1, 1, 0, 1, 0), "10 mG"),
             ("D1", "probes"): ("D1 line, two probes,\nclock and stretched pair", (0, 1, 1, 0, 1, 0), "10 mG")}          # the last one from chapter 34


def best_configurations(root):
    """{configuration: <n> between 7 and 10 ms and its standard error in pure light, from its final cloud and from the cloud of the study of its tolerances together, <n> at 20 dB, the share of the atoms
    in the sublevel of the probe after 10 ms}"""
    d, out = configurations(root), {}
    pumped = {r["name"]: r for r in _load(root, "12_pump_laser", "final.json")["lines"]["D1"]["rows"] if r.get("start", "|1,-1>") == "|1,-1>"}
    tone = next(r for r in _load(root, "13_second_drive", "final.json")["lines"]["D2"]["rows"] if r["name"] == "second tone on the EOM")
    pairs = _load(root, "17_stretched_pair", "final.json")["pairs"]
    final = {"D2 tone": tone, "D1": pumped["no pump, near zero field"], "D1 laser": pumped["pump, clock field"], "D2 stretched": pairs["D2 along"]["home"], "D1 stretched": pairs["along"]["home"]}
    for name in BEST:
        q, runs = final[name], [(final[name]["n_window"], final[name]["sem_window"])]
        if name == "D1 laser":                                     # chapter 14, with the power of the pump that is best at 20 dB
            impure = min(r["n_window"] for r in _load(root, "14_polarization", "pump.json")["lines"][name] if r["extinction_dB"] == 20.0)
        else:
            rows = {v: (n, e) for v, n, e in d["purity"][name]}
            runs, impure = runs + [rows[None]], rows[20.0][0]
        w = np.array([1 / e ** 2 for _, e in runs])
        out[name] = dict(n=float(w @ [n for n, _ in runs] / w.sum()), sem=float(w.sum() ** -0.5), impure=impure, share=q["share_home"] if "share_home" in q else q["ground"]["1,-1"]["pop"])
    return out


BEST_OWN = ("D2 line, 50 G,\n" + _STRETCHED, (1, 0, 0, 0, 1, 1), "10 mG")          # the same light and pair with settings optimized for impure light (chapter 17)


def best_own(root):
    """the same numbers for BEST_OWN, where the stage own of chapter 17 stands"""
    if not os.path.exists(os.path.join(places.folder(root, "17_stretched_pair"), "results", "own.json")):
        return None
    rows = {r["extinction_dB"]: r for r in _load(root, "17_stretched_pair", "own.json")["pairs"]["D2 stretched"]}
    return dict(n=rows[None]["n_window"], sem=rows[None]["sem_window"], impure=rows[20.0]["n_window"], share=rows[None]["home"], worst=rows[10.0]["n_window"])


def better(own, other):
    """the row own of a search, or the one of another search of the same scheme under the same condition whose estimate is lower, with its settings and its clouds"""
    if other is None or other["estimate"] >= own["estimate"]:
        return own
    return dict(own, x=other["y"] if "y" in other else other["x"], **{k: other[k] for k in ("estimate", "n_window", "sem_window", "lost_10ms", "P0", "photons", "home") if k in own and k in other})


def best_free(root):
    """the same numbers for the clouds of BEST_FREE, where chapter 32 stands: of its search or of the common one of chapter 14, whichever lowers the estimate further"""
    if "32_free_tones" not in places.numbered(root):
        return {}
    out, q, common = {}, _load(root, "32_free_tones", "clouds.json")["87"], alike(root)
    for (line, kind) in BEST_FREE:
        if kind == "probes":
            if "34_cooling_channels" in places.numbered(root):
                now, then = (_load(root, "34_cooling_channels", f + ".json")["87"]["D1 F'2 second"] for f in ("clouds", "conditions"))
                out[line, kind] = dict(n=now["n_window"], sem=now["sem_window"], impure=next(r["n_window"] for r in then if r["extinction_dB"] == 20.0), share=now["home"])
            continue
        rows = next(r for case, r in q.items() if case.startswith("%s %s" % (line, kind)))
        find = lambda dB: better(next(r for r in rows if (r["start"], r["extinction_dB"], r["scatter_mG"]) == ("default", dB, 0.0)), common.get("%s %s, AOMs" % (line, kind), {}).get(dB))
        out[line, kind] = dict(n=find(None)["n_window"], sem=find(None)["sem_window"], impure=find(20.0)["n_window"], share=find(None)["home"])
    return out


_NOW, _NOW_HIGH, _NOW_STRETCHED = "design to build now, D2,\n" + _CLOCK, "D2 line, field of 25 G,\n" + _CLOCK, "D2 line,\n" + _STRETCHED
# the light of the configurations by its electro-optic modulators: the group of each configuration of core.optima. With independent tones both beams enter the core from outside. Two EOMs, one for each beam, make these tones for 87Rb, and
# AOMs alone as well where they cross the ground splitting
ONE_EOM, TWO_EOMS, NO_EOM = "cooling with one EOM, the light returns", "cooling with two EOMs or AOMs alone", "cooling with AOMs alone"
# configuration of core.optima: its label, and whether it takes the laser of the D1 line, a field that holds and a second pair of coils
ALIKE = {"D1 clock, EOM": ("D1 line, one EOM,\n" + _CLOCK, (1, 0, 0)), "D1 stretched, EOM": ("D1 line, one EOM,\n" + _STRETCHED, (1, 1, 1)),
         "D2 clock, AOMs": ("D2 line, independent tones,\n" + _CLOCK, (0, 0, 0)), "D2 stretched, AOMs": ("D2 line, independent tones,\n" + _STRETCHED, (0, 1, 0)),
         "D1 clock, AOMs": ("D1 line, independent tones,\n" + _CLOCK, (1, 0, 0)), "D1 stretched, AOMs": ("D1 line, independent tones,\n" + _STRETCHED, (1, 1, 0))}
MORE_85 = 0.7217 / 0.2783                                          # atoms of 85Rb for each atom of 87Rb from the same vapor
HEAVY = {"D2 stretched": "⁸⁵Rb, D2 line,\n" + _HEAVY, "D1 clock 1": "⁸⁵Rb, D1 line,\nend pair |2,−2⟩, |3,0⟩", "D1 stretched": "⁸⁵Rb, D1 line,\n" + _HEAVY}
BORNE_RISE = 1.5                                                   # of <n>, which gives the error of the field that a configuration tolerates


def borne_mG(root):
    """{configuration of core.optima: the error of the field (mG), of the worse sign, at which the estimate rises to BORNE_RISE times its value}, from chapter 14"""
    path = os.path.join(places.folder(root, "14_polarization"), "results")
    if not os.path.exists(os.path.join(path, "errors.json")):
        return {}
    d, out = _load(root, "14_polarization", "errors.json"), {}
    for name, q in d["configurations"].items():
        out[name] = rises_at(d["errors_mG"], q["rise"])
    for (iso, case), mG in borne_with_aoms(root).items():          # with the tone that shifts the two sublevels
        if iso == "87" and case.startswith("D1"):
            out["%s, AOMs" % case.replace("clock 2", "clock")] = mG
    return out


def rises_at(errors_mG, rise):
    """the error of the field (mG) at which <n> over its value in the right field reaches BORNE_RISE, on a line of the logarithms between the points"""
    x, y = np.log([0.3] + list(errors_mG)), np.maximum.accumulate([1.0] + list(rise))
    k = next((k for k, v in enumerate(y) if v > BORNE_RISE), None)
    return float(np.exp(x[-1])) if k is None else float(np.exp(np.interp(BORNE_RISE, y[k - 1:k + 1], x[k - 1:k + 1])))


def high_borne(root):
    """the error of the field (mG) that the clock pair with one EOM tolerates in the field of 25 G, in pure light and at 20 dB, from chapter 14"""
    out = []
    for q in _load(root, "14_polarization", "high_field.json")["errors"]:
        if q["field_G"] > 10:
            mG = sorted({abs(int(k)) for k in q["rise"]})
            out.append(rises_at(mG, [max(q["rise"]["%d" % m], q["rise"]["%d" % -m]) for m in mG]))
    return min(out)


def high_turned(root):
    """the angle of the field of 25 G from the fiber (degrees) at which the estimate of the clock pair with one EOM has risen by half, the smallest over the purities of chapter 14"""
    return min(rises_at([float(k) for k in q["rise"]], list(q["rise"].values())) for q in _load(root, "14_polarization", "high_field.json")["tilted"] if q["field_G"] > 10 and max(q["rise"].values()) > BORNE_RISE)


def borne_with_aoms(root):
    """{(isotope, pair of chapter 33): the error of the field (mG) that it tolerates in the light of AOMs}, from chapter 33, and for the clock pair of the D1 line of 87Rb from chapter 34"""
    out, there = {}, lambda chapter, file: chapter in places.numbered(root) and os.path.exists(os.path.join(places.folder(root, chapter), "results", file))
    if there("33_aom_light", "fields.json"):
        out = {(iso, case): rises_at(q["errors_mG"], q["rise"]) for iso, rows in _load(root, "33_aom_light", "fields.json").items() for case, q in rows.items()}
    if there("34_cooling_channels", "toned_field.json"):
        q = _load(root, "34_cooling_channels", "toned_field.json")["87"]
        out["87", "D1 clock 2"] = rises_at(q["errors_mG"][1:], [v / q["n"][0] for v in q["n"][1:]])
    return out


def said_field(mG):
    """an error of the field with one figure, rounded down"""
    step = 10 ** np.floor(np.log10(mG * 1.0001))
    v = step * np.floor(mG * 1.0001 / step)
    return "%g G" % (1e-3 * v) if v >= 100 else "%g mG" % v


def alike_rows(root):
    """the rows of results_figure, as dicts: the group and the label, the pair, <n> by the extinction ratio (n), the standard error in pure light (sem), whether the configuration takes a laser at 795 nm, a field that holds and
    a tilted field (additions), the field in pure light (strength, in G) and its error that it tolerates (field), and (median, low, high) over the apparatus without and with a shield (open, shielded) or None"""
    borne, wide, quiet = borne_mG(root), spread_rows(root), spread_rows(root, "shielded.json")
    rows = []

    def add(group, label, pair, n, additions, field, name=None):
        name = (name or "").replace("D1 clock, AOMs", "D1 clock, toned").replace("D1 stretched, AOMs", "D1 stretched, toned")          # on the D1 line the independent tones hold the one that shifts the two sublevels
        there, light = wide.get(name), n[None].get("y") or n[None]["x"]
        rows.append(dict(group=group, label=label, pair=pair, n={dB: n[dB]["n_window"] for dB in (None, 20.0, 10.0) if dB in n}, sem=n[None]["sem_window"], additions=additions, field=field, open=there, strength=abs(light[5 if group == ONE_EOM else 4]),
                         shielded=there if pair == "clock" else quiet.get(name)))
    fair = fair_rows(root)
    for label, pair, name, additions, field in ((_NOW, "clock", NOW_PARTS, (0, 0, 0), "1 G"), (_NOW_STRETCHED, "stretched", NOW_STRETCHED, (0, 1, 1), said_field(borne[NOW_STRETCHED[3:]]))):
        now = fair.get(name, {})                                   # the parts of the design to build now with their light optimized for each case, as that of every other row
        if "ideal" in now:
            add(ONE_EOM, label, pair, {dB: now[c] for c, (dB, number) in SHARED_CASES.items() if not number and c in now}, additions, field, name)
        if name == NOW_PARTS and high_rows(root):                  # the same parts and a pair of coils for 25 G
            add(ONE_EOM, _NOW_HIGH, "clock", high_rows(root), (0, 0, 0), said_field(high_borne(root)), NOW_HIGH)
    found = {}
    for r in _load(root, "14_polarization", "equal.json")["rows"]:
        found.setdefault(r["name"], {})[r["extinction_dB"]] = r
    for name, rows_ in toned_rows(root).items():                  # independent tones hold every one that lowers <n>
        found[name] = {dB: r for (dB, partners), r in rows_.items() if not partners}
    for group, light in ((ONE_EOM, "EOM"), (TWO_EOMS, "AOMs")):
        for name, (label, additions) in ALIKE.items():
            if name in found and name.endswith(light):
                add(group, label, name.split(", ")[0].split(" ")[1], found[name], additions, said_field(borne[name]) if name in borne else "", "87 " + name)
        for label, (pair, own, additions, field, mine) in shifted_rows(root).items():
            if own == light:
                add(group, label, pair, {dB: r for (dB, partners), r in mine.items() if not partners}, additions, field)
    if "32_free_tones" in places.numbered(root):
        same, steady = same_vapor(root), borne_with_aoms(root)
        for case, additions in (("D2 stretched", (0, 1, 0)), ("D1 stretched", (1, 1, 0)), ("D1 clock 1", (1, 1, 0))):
            if case in same:
                add(NO_EOM, HEAVY[case], "stretched" if "stretched" in case else "clock", {dB: r for (dB, partners), r in same[case].items() if not partners}, additions,
                    said_field(steady["85", case]) if ("85", case) in steady else "10 mG", "85 %s, AOMs" % case)
    return rows


def heavy_rows(root):
    """{pair of 85Rb: the rows of its clouds in the light of AOMs alone}, from chapter 33 for the D1 line, and from the stage single of chapter 24 for the stretched pair of the D2 line"""
    path = os.path.join(places.folder(root, "33_aom_light"), "results", "vapors.json") if "33_aom_light" in places.numbered(root) else ""
    out = {case: q["rows"] for case, q in _load(root, "33_aom_light", "vapors.json").get("85", {}).items()} if os.path.exists(path) else {}
    q = {c: {k: v for k, v in r.items() if k != "start"} for c, r in fair_rows_alone(root).get("85 D2 stretched, AOMs", {}).items()}          # there start is the estimate from which the search began
    if q and "D2 stretched" not in out:
        out["D2 stretched"] = [dict(q[c], extinction_dB=dB, partners=MORE_85 * number, scatter_mG=0.0) for c, (dB, number) in SHARED_CASES.items() if c in q] + ([dict(q["10 mG"], extinction_dB=None, partners=0.0, scatter_mG=10.0)] if "10 mG" in q else [])
    return out


def lone_rows(root, isotope, case):
    """the rows of a pair with one atom in a site, in the light of AOMs alone with every tone that lowers <n>: of 85Rb those of heavy_rows, of 87Rb those of chapter 33"""
    path = os.path.join(places.folder(root, "33_aom_light"), "results", "vapors.json") if "33_aom_light" in places.numbered(root) else ""
    rows = heavy_rows(root).get(case, []) if isotope == "85" else _load(root, "33_aom_light", "vapors.json").get(isotope, {}).get(case, {}).get("rows", []) if os.path.exists(path) else []
    return [r for r in rows if not r["partners"]]


def cesium_rows(root, pair):
    """the clouds of a pair of cesium (chapter 46): on the D1 line with the further tone, on the D2 line with four tones, at 10 dB those of its stage followed where they lower the estimate, and last those of the stage minima whose clouds end lower"""
    if "46_cesium" not in places.numbered(root):
        return []
    here = os.path.join(places.folder(root, "46_cesium"), "results")
    read = lambda name: _load(root, "46_cesium", name) if os.path.exists(os.path.join(here, name)) else {}
    rows = list(read("further.json").get(pair, [])) + (read("clouds.json").get("133", {}).get(pair, []) if pair.startswith("D2") else [])
    last = read("followed.json").get(pair, {})
    return rows + ([dict(last, start="default", extinction_dB=10.0, scatter_mG=0.0)] if "n_window" in last else []) + [r for r in read("minima.json").get(pair, []) if r["n_window"] < r["before"]]


def same_vapor(root):
    """{pair of 85Rb: {(extinction ratio, partners): row}} of these clouds in a steady field"""
    return {case: {(r["extinction_dB"], r["partners"]): r for r in rows if not r.get("scatter_mG")} for case, rows in heavy_rows(root).items()}


def toned_rows(root):
    """{configuration of core.optima: {(extinction ratio, partners): row}} of the D1 line of 87Rb in the light of AOMs with the tone that shifts the two sublevels apart: the clock pair (chapter 34) and the stretched pair
    (chapter 33)"""
    out, there = {}, lambda chapter, file: chapter in places.numbered(root) and os.path.exists(os.path.join(places.folder(root, chapter), "results", file))
    if there("34_cooling_channels", "toned.json"):
        out["D1 clock, AOMs"] = {(r["extinction_dB"], r["partners"]): r for r in _load(root, "34_cooling_channels", "toned.json")["87"]["rows"] if r["start"] == "default" and not r["scatter_mG"]}
    if there("33_aom_light", "vapors.json"):
        rows = _load(root, "33_aom_light", "vapors.json").get("87", {}).get("D1 stretched", {}).get("rows", [])
        out.update({"D1 stretched, AOMs": {(r["extinction_dB"], r["partners"]): r for r in rows if not r.get("scatter_mG")}} if rows else {})
    return out


def shifted_rows(root):
    """{label: (pair, light, additions, error of the field that it tolerates, {(extinction ratio, partners): row})} of the stretched pair of the D1 line in circular lattice light (chapter 39)"""
    out, there = {}, lambda chapter, file: chapter in places.numbered(root) and os.path.exists(os.path.join(places.folder(root, chapter), "results", file))
    if there("39_circular_lattice", "stretched.json"):
        q = _load(root, "39_circular_lattice", "stretched.json")["circular"]["-1"]["D1 stretched, EOM"]
        out["D1 line, circular lattice,\n" + _STRETCHED] = ("stretched", "EOM", (1, 1, 1), said_field(float(np.interp(BORNE_RISE * q["errors"][0], q["errors"], q["errors_mG"]))), {(r["extinction_dB"], r["partners"]): r for r in q["rows"]})
    return out


def occupied(root):
    """{configuration of core.optima: {partners of an atom in its site: row}} in pure light, with every setting optimized for the collisions (chapters 14 and 34, and chapter 37 for the light of AOMs on the D2 line)"""
    out, there = {}, lambda chapter, file: chapter in places.numbered(root) and os.path.exists(os.path.join(places.folder(root, chapter), "results", file))
    for chapter in ("14_polarization", "34_cooling_channels"):
        if there(chapter, "occupied.json"):
            for r in _load(root, chapter, "occupied.json")["rows"]:
                out.setdefault(r["name"], {})[r["partners"]] = r
    for name, rows in toned_rows(root).items():
        out[name] = {partners: r for (dB, partners), r in rows.items() if dB is None and partners}
    for label, (_, _, _, _, mine) in shifted_rows(root).items():
        out[label] = {partners: r for (dB, partners), r in mine.items() if dB is None and partners}
    for case, rows in same_vapor(root).items():                   # a cloud of 85Rb from the vapor that gives 1e4 or 1e5 atoms of 87Rb
        near = lambda n: next((r for (dB, partners), r in rows.items() if dB is None and abs(partners - n * MORE_85) < 0.02 * n * MORE_85), None)
        out[HEAVY[case]] = {n: near(n) for n in (1.4, 14.0) if near(n)}
    high = fair_rows_alone(root).get(NOW_HIGH, {})
    out.update({NOW_PARTS: out["D2 clock, EOM"], NOW_STRETCHED: out["D2 stretched, EOM"], **({NOW_HIGH: {1.4: high["1e4 atoms"], 14.0: high["1e5 atoms"]}} if "1e5 atoms" in high else {})})
    if there("37_best_scheme", "together.json"):
        q = _load(root, "37_best_scheme", "together.json")
        for case, name in (("D2 clock 2", "D2 clock, AOMs"), ("D2 stretched", "D2 stretched, AOMs")):
            for r in q.get(case, []):
                rows = out.setdefault(name, {})
                rows[r["partners"]] = better(r, rows.get(r["partners"]))
    return out


def hottest_rows(root):
    """{(configuration of core.optima, extinction ratio): (<n> of its cloud, <n> with the atoms of every axial level, the error of the difference)} of chapter 14"""
    folder = os.path.join(places.folder(root, "14_polarization"), "results")
    read = lambda name: O.load(folder, name)["rows"] if os.path.exists(os.path.join(folder, name)) else []
    out = {(r["name"], r["extinction_dB"]): (r["n_window"], r["n_window"] + r["adds"], r["sem"]) for r in read("hot.json")}
    out.update({(r["name"], r["extinction_dB"]): (out[r["name"], r["extinction_dB"]][0], r["after"]["n"], r["after"]["sem"]) for r in read("hot_light.json") if r["after"]["n"] < r["before"]["n"] and (r["name"], r["extinction_dB"]) in out})          # in the light searched with these atoms, where it ends lower
    labels = {"85 D2 stretched": HEAVY["D2 stretched"], "85 D1 stretched": HEAVY["D1 stretched"], "circular D1 stretched": "D1 line, circular lattice,\n" + _STRETCHED}          # by the label of their row in results_figure
    out.update({(labels[r["case"]], None): (r["n_window"], r["n"], float(np.hypot(r["sem"], r["sem_window"]))) for r in read("hot_elsewhere.json") if r["case"] in labels})
    return out


def results_figure(root):
    """the configurations of the study by the electro-optic modulators of their light: <n> of the moving cloud (a) with one atom in each site in pure light, at 20 dB and at 10 dB, with the range over the apparatus that are not
    measured, without and with a magnetic shield, (b) in pure light with one, a few and many atoms in each site, and (c) what each configuration takes"""
    rows, pairs = alike_rows(root), {"clock": dict(color=style.OKABE_ITO["blue"], marker="s"), "stretched": dict(color=style.OKABE_ITO["vermilion"], marker="o")}
    shared, names = occupied(root), {_NOW: NOW_PARTS, _NOW_HIGH: NOW_HIGH, _NOW_STRETCHED: NOW_STRETCHED, **{label: name for name, (label, _) in ALIKE.items()}, **{label: label for label in shifted_rows(root)}, **{label: label for label in HEAVY.values()}}
    groups, hottest = [g for g in (ONE_EOM, TWO_EOMS, NO_EOM) if any(r["group"] == g for r in rows)], {k[0]: v for k, v in hottest_rows(root).items() if k[1] is None}
    head, y, at_group, place = 0.55, 0.0, {}, []                    # the height of the line that names a group, over that of a row
    for g in groups:
        at_group[g], y = y, y + head
        for r in rows:
            if r["group"] == g:
                place.append((y + 0.5, r))
                y += 1.0
    tall = 3.9 + 0.84 * y
    fig, (ax, bx, cx) = style.figure("two", tall, ncols=3, gridspec_kw=dict(width_ratios=(1.1, 0.85, 1.4)))
    fig.subplots_adjust(left=0.190, right=0.99, bottom=2.5 / tall, top=1 - 1.15 / tall, wspace=0.05)
    at, said = (0.0, 1.45, 2.85, 3.85, 4.75, 5.75), {ONE_EOM: "2", TWO_EOMS: "3 or 1", NO_EOM: "1"}          # the columns of (c), and the electro-optic modulators of each group with the one of the reading
    for g, top in at_group.items():
        for a in (ax, bx, cx):
            a.axhspan(top, top + head, color=style.LIGHT, alpha=0.75, lw=0, zorder=0)
        ax.add_patch(Rectangle((-0.565, top), 0.565, head, transform=ax.get_yaxis_transform(), color=style.LIGHT, alpha=0.75, lw=0, clip_on=False, zorder=0))
        ax.text(-0.555, top + 0.52 * head, g, transform=ax.get_yaxis_transform(), ha="left", va="center", fontsize=style.TEXT_MIN_PT, fontweight="bold", clip_on=False, zorder=6)
    for k, (y0, r) in enumerate(place):
        look = dict(pairs[r["pair"]], ls="none")
        for a in (ax, bx, cx):
            a.axhspan(y0 - 0.5, y0 + 0.5, color=style.LIGHT, alpha=0.22 if k % 2 == 0 else 0.0, lw=0, zorder=0)
        for band, up, strong in ((r["shielded"], -0.27, 0.42), (r["open"], 0.27, 0.20)):          # with a shield above the points, without one below them
            if band:
                ax.plot(band[1:], [y0 + up] * 2, color=look["color"], lw=4.4, alpha=strong, solid_capstyle="butt", zorder=1)
                ax.plot([band[0]] * 2, [y0 + up - 0.13, y0 + up + 0.13], color=look["color"], lw=1.6, zorder=2)
        n, more = r["n"], shared.get(names.get(r["label"]), {})
        ax.plot([min(n.values()), max(n.values())], [y0, y0], color=look["color"], lw=0.8, zorder=2)
        for a in (ax, bx) if more else (ax,):
            a.errorbar([n[None]], [y0], xerr=[r["sem"]], ms=4.6, elinewidth=0.9, zorder=5, **look)
        for dB, m in ((20.0, "x"), (10.0, "|")):
            if dB in n:
                ax.plot([n[dB]], [y0], ls="none", marker=m, ms=4.6 if m == "x" else 7, mew=1.5, color=look["color"], zorder=4)
        name = names.get(r["label"], "")
        same = [hottest[k] for k in (name.replace("87 ", "", 1), name.replace("AOMs", "toned")) if k in hottest and abs(hottest[k][0] / n[None] - 1) < 1e-3]          # the row of this cloud with the atoms of every axial level
        if same and same[0][1] > 1.05 * same[0][0]:
            ax.plot([same[0][1]], [y0], ls="none", marker=look["marker"], ms=4.6, mfc="white", color=look["color"], mew=1.0, zorder=4.5)
        if more:
            bx.plot([n[None], max(q["n_window"] for q in more.values())], [y0, y0], color=look["color"], lw=0.8, zorder=2)
        for partners, m in ((1.4, "^"), (14.0, "*")):
            if partners in more:
                bx.errorbar([more[partners]["n_window"]], [y0], xerr=[more[partners]["sem_window"]], ls="none", marker=m, ms=5.0 if m == "^" else 7.5, color=look["color"], elinewidth=0.9, zorder=4)
        ax.text(-0.03, y0, r["label"].replace(", independent tones", "").replace(", one EOM", ""), transform=ax.get_yaxis_transform(), ha="right", va="center", fontsize=style.TEXT_MIN_PT, linespacing=1.05)
        laser, holds, tilted = r["additions"]
        cx.text(at[0], y0, said[r["group"]], ha="center", va="center", fontsize=style.TICK_PT, fontweight="bold")
        for x, on in ((at[1], r["group"] != ONE_EOM), (at[2], laser), (at[5], tilted)):
            cx.plot([x], [y0], ls="none", marker="o", ms=6.0 if on else 2.0, color=style.INK if on else GRAY)
        cx.text(at[3], y0, "%.0f" % r["strength"], ha="center", va="center", fontsize=style.TICK_PT)
        cx.text(at[4], y0, r["field"], ha="center", va="center", fontsize=style.TEXT_MIN_PT, fontweight="bold" if holds else "normal", color=style.INK if holds else GRAY)
    for a in (ax, bx):
        a.axvline(0.25, color=GRAY, lw=1.0, ls=style.DASHED, zorder=1)
        a.set(xscale="log", xlim=(0.0022, 0.4), ylim=(y, 0.0), yticks=[], xlabel="⟨n⟩ from 7 to 10 ms")
        a.set_xticks([0.003, 0.01, 0.03, 0.1, 0.3], ["0.003", "0.01", "0.03", "0.1", "0.3"])
        a.xaxis.set_minor_formatter(style.plt.NullFormatter())
        a.spines["left"].set_visible(False)
    ax.set_title("one atom in a site", fontsize=style.LABEL_PT, pad=5)
    bx.set_title("10⁴ and 10⁵ atoms", fontsize=style.LABEL_PT, pad=5)
    for x, label in zip(at, ADDED):
        cx.text(x, -0.12, label, ha="center", va="bottom", fontsize=style.TEXT_MIN_PT, linespacing=1.05)
    cx.set(xlim=(-0.65, 6.3), ylim=(y, 0.0), xticks=[], yticks=[])
    cx.set_axis_off()
    point, bar = lambda **kw: Line2D([], [], ls="none", color=style.INK, **kw), lambda alpha: Line2D([], [], color=style.INK, lw=4.4, alpha=alpha, solid_capstyle="butt")
    fig.legend([point(marker="o", ms=4.6), point(marker="o", ms=4.6, mfc="white"), point(marker="x", ms=4.6, mew=1.5), point(marker="|", ms=7, mew=1.5), point(marker="^", ms=5.0), point(marker="*", ms=7.5), bar(0.5), bar(0.25), Line2D([], [], color=GRAY, lw=1.0, ls=style.DASHED)],
               ["pure light, one atom", "the same with every axial level", "light of 20 dB", "light of 10 dB", "cloud of 10⁴ atoms", "cloud of 10⁵ atoms", "over 32 sets of conditions, shielded", "the same without a shield", "measured by Raman cooling in a fiber"],
               loc="lower center", bbox_to_anchor=(0.5, 0.0), ncol=3, frameon=False, fontsize=style.TEXT_MIN_PT, columnspacing=1.6, handletextpad=0.5)
    for a, letter in ((ax, "a"), (bx, "b"), (cx, "c")):
        style.panel(a, letter, x=0.0, y=1 + 0.18 / (tall - 3.65))
    files = [("14_polarization", "equal.json"), ("14_polarization", "hot.json"), ("14_polarization", "hot_elsewhere.json"), ("14_polarization", "hot_light.json"), ("14_polarization", "high_field.json"), ("14_polarization", "occupied.json"), ("14_polarization", "errors.json"), ("24_tolerances", "single.json"), ("24_tolerances", "optimized.json"), ("24_tolerances", "shielded.json"), ("33_aom_light", "vapors.json"),
             ("33_aom_light", "fields.json"), ("37_best_scheme", "together.json"), ("34_cooling_channels", "occupied.json"), ("34_cooling_channels", "toned.json"), ("34_cooling_channels", "toned_field.json"), ("39_circular_lattice", "stretched.json")]
    paths = [os.path.join(places.folder(root, c), "results", f) for c, f in files if c in places.numbered(root)]
    save(fig, os.path.join(root, "images"), "results", [p for p in paths if os.path.exists(p)])


def depth_figure(root):
    """the schemes in lattices of other depths and wavelengths (chapter 28), with the light of an EOM or as pulses: <n> against the depth at 1064 nm (a) on the D2 line and (b) on the D1 line and with the Raman pulses, and (c) on
    the D2 line against the wavelength at the depth of the study. The thick lines have the light optimized in each lattice, and the thin ones hold that of the study. (d) The depths that every scheme tolerates with its light held"""
    path = os.path.join(places.folder(root, "28_lattice_map"), "results")
    if not all(os.path.exists(os.path.join(path, name + ".json")) for name in ("equal", "held", "pulses")):
        return
    from . import curves, lattice_maps as L, trap
    style.setup()
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, 11.8 * style.CM))
    ax = fig.add_axes([0.075, 0.555, 0.425, 0.315])
    bx = fig.add_axes([0.560, 0.555, 0.425, 0.315], sharey=ax)
    cx = fig.add_axes([0.075, 0.095, 0.425, 0.315], sharey=ax)
    dx = fig.add_axes([0.735, 0.095, 0.250, 0.315])
    U = 1e-3 * trap.depth_uK(L.STUDY_W)
    for a in (ax, bx, cx):
        a.set_yscale("log")
    for a in (ax, bx):
        a.set_xscale("log")
        a.axvline(U, color=style.LIGHT, lw=0.8, zorder=0)
    thin, thick = dict(ms=2.4, lw=0.7, alpha=0.6), dict(ms=3.8, lw=1.6)
    for name, (column, _, look) in L.SCHEMES.items():
        if name.endswith("AOMs"):
            continue
        a, again, held = ax if column == "D2" else bx, L.series(path, name, False), L.series(path, name, True)
        for rows, how in ((again, thick), (held, thin)):
            if rows:
                x, n, e = L.against_depth(rows)
                curves.draw(a, U * x, n, e, "minimum", **how, **look)
                if column == "D2":
                    curves.draw(cx, *L.against_wavelength(rows), "falling" if how is thin else None, **how, **look)
    L.tolerance_bars(dx, path, [n for n in L.SCHEMES if L.series(path, n, True)], style.TEXT_MIN_PT)
    dx.set_xlabel("depth over that of the study")
    for a in (ax, bx):
        a.set(xlim=(0.12, 2.4), xlabel="depth at 1064 nm (mK)")
        a.set_xticks([0.2, 0.5, 1, 2], ["0.2", "0.5", "1", "2"])
        a.xaxis.set_minor_formatter(style.plt.NullFormatter())
    cx.set(xlim=(802, 1072), xlabel="wavelength at %.2f mK (nm)" % U, ylabel="⟨n⟩ from 7 to 10 ms")
    cx.set_xticks([850, 900, 950, 1000, 1050])
    ax.set(ylim=(2e-4, 2.0), ylabel="⟨n⟩ from 7 to 10 ms")
    bx.tick_params(labelleft=False)
    ax.set_yticks([1e-3, 1e-2, 0.1, 1], ["0.001", "0.01", "0.1", "1"])
    for a, letter, title in zip((ax, bx, cx, dx), "abcd", ("D2 line, one EOM", "D1 line, one EOM, and Raman pulses", "D2 line, one EOM", "depths tolerated, light held")):
        a.set_title(title, fontsize=style.LABEL_PT, pad=5)
        style.panel(a, letter, x=-0.72 if a is dx else 0.0, y=1.03)
    line = lambda label, **look: style.plt.Line2D([], [], label=label, **look)
    looks = {n: q[2] for n, q in L.SCHEMES.items()}
    fig.legend(handles=[line("clock pair", ms=3.8, lw=1.6, **looks["D2 clock, EOM"]), line("stretched pair", ms=3.8, lw=1.6, **looks["D2 stretched, EOM"]), line("pulses on |1,−1⟩", ms=3.8, lw=1.6, **looks["pulses, |1,-1>"]),
                        line("pulses on |1,0⟩", ms=3.8, lw=1.6, **looks["pulses, |1,0>"]), line("light optimized in each lattice", color=style.MUTED, lw=1.6), line("light held as at %.2f mK" % U, color=style.MUTED, lw=0.7, alpha=0.8)],
               loc="upper center", ncol=3, frameon=False, fontsize=style.TEXT_MIN_PT, columnspacing=1.5, handlelength=2.3)
    save(fig, os.path.join(root, "images"), "depth", [os.path.join(path, name + ".json") for name in ("equal", "held", "pulses")])


def lattice_figure(root):
    """the two pairs on the D2 line in the light of an EOM over the wavelength and the power of the lattice (chapter 28): <n> of both, and the atoms of the core that end in the axial ground level of the clock pair"""
    path = os.path.join(places.folder(root, "28_lattice_map"), "results")
    if not os.path.exists(os.path.join(path, "equal.json")):
        return
    from . import lattice_maps as L
    fig, axs = style.figure("two", 7.2, ncols=3, sharey=True)
    fig.subplots_adjust(left=0.07, right=0.845, bottom=0.155, top=0.825, wspace=0.08)
    for ax, (name, what, title), letter in zip(axs, (("D2 clock, EOM", "n", "clock pair"), ("D2 stretched, EOM", "n", "stretched pair"), ("D2 clock, EOM", "share", "clock pair")), "abc"):
        mesh = L.draw_map(ax, L.alike(path, name), what)
        ax.set_title(title, fontsize=style.LABEL_PT, pad=4)
        ax.set_xlabel("wavelength of the lattice (nm)")
        style.panel(ax, letter, x=-0.02 if letter != "a" else -0.12, y=1.01)
        if letter != "a":                                          # the scale of <n> beside that of the atoms
            place = axs[-1].get_position()
            L.bar(fig, mesh, what, cax=fig.add_axes([0.858 if letter == "b" else 0.945, place.y0, 0.012, place.height]))
    axs[0].set_ylabel("power of each beam (W)")
    L.key(fig, loc="upper center", ncol=3)
    save(fig, os.path.join(root, "images"), "lattice", [os.path.join(path, "equal.json")])


def optics_figure(root):
    """the optics of the cooling light alone, panel (a) of the setup figure of the README"""
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, 0.43 * style.WIDTH_CM["two"] * style.CM))
    style.setup()
    ax = fig.add_axes([0.004, 0.0, 0.985, 1.0])
    optics_axes(ax, root)
    save(fig, os.path.join(root, "images"), "optics_path", [os.path.join(places.folder(root, "14_polarization"), "results", "equal.json")])

def wave_rows(root):
    """{configuration: row} of the clouds whose whole motion is a wave function, beside the classical orbits of the same atoms: those of chapter 14 and the pair of 85Rb of chapter 33"""
    out = {}
    for chapter in ("14_polarization", "33_aom_light"):
        path = os.path.join(places.folder(root, chapter), "results", "waves.json") if chapter in places.numbered(root) else ""
        if os.path.exists(path):
            out.update({n: r for n, r in _load(root, chapter, "waves.json")["configurations"].items() if "waves" in r})
    return out


def every_wave(root):
    """the rows of wave_rows and those of further settings, among them the light of the first experiment (stage waves_more of chapter 14), for the ratio over all the atoms"""
    path = os.path.join(places.folder(root, "14_polarization"), "results", "waves_more.json")
    return [*wave_rows(root).values(), *(_load(root, "14_polarization", "waves_more.json")["configurations"].values() if os.path.exists(path) else ())]


def second_calculations(root):
    """{kind of the second calculation: [(its value, that of the study, their errors)]} of <n>, or of a share of the atoms, for the cases that a second program computed"""
    pairs = lambda x, y, dx=None, dy=None: [(a, b, da, db) for a, b, da, db in zip(x, y, dx or [0.0] * len(x), dy or [0.0] * len(y)) if a > 0 and b > 0]
    both = lambda r: pairs(r["waves"]["n"], r["orbits"]["n"], r["waves"]["sem"], r["orbits"]["sem"])
    waves = [q for r in [*wave_rows(root).values(), *_load(root, "39_circular_lattice", "waves.json")["configurations"].values()] for q in both(r)]
    waves += [q for r in _load(root, "36_raman_cooling", "motion.json")["schemes"].values() for q in pairs(r["whole"]["n"], r["orbits"]["n"], r["whole"]["sem"], r["orbits"]["sem"])]
    states = [q for rows in _load(root, "34_cooling_channels", "again.json")["87"]["rows"].values() for r in rows for q in pairs(r["second"], r["core"])]
    states += [q for rows in _load(root, "39_circular_lattice", "second.json").values() for r in rows for q in pairs([r["second"]], [r["model"]])]
    whole = [q for r in _load(root, "36_raman_cooling", "whole.json")["rows"] if not r["one_frequency"] for q in pairs(r["whole"], r["chain"])]
    first = pairs([_load(root, "01_three_level", "published.json")["chapter1"]["n_ss"]], [_load(root, "01_three_level", "optimum.json")["n_ss"]])
    sweeps = [q for r in _load(root, "45_lattice_light", "route.json")["rows"] for q in pairs([r["share"]], [r["program"]])]
    return {"wave functions": waves, "product states": states, "density matrix": whole, "two-level atom": sweeps, "from scratch": first}


def published_experiments(root):
    """[(what was measured, the lowest and the highest value of the model over the measured one, the relative error of the measurement)] for published experiments whose light the model takes as it is stated"""
    from . import raman_cooling as RC
    ion, lattices, fiber = _load(root, "01_three_level", "published.json")["calcium"], _load(root, "37_best_scheme", "experiments.json")["cases"], _load(root, "36_raman_cooling", "published.json")
    light, shifts = _load(root, "39_circular_lattice", "published.json"), _load(root, "39_circular_lattice", "shifts.json")
    free, more = shifts["free_space"], shifts["published"]
    beam = _load(root, "37_best_scheme", "tweezer.json")
    tweezer, quanta = {r["angle_deg"]: r["n"] for r in beam["rows"] if len(r["levels"]) == 4}, beam["measured"]          # for the two angles of the probe of chapter 37
    ends = lambda values, measured: (min(values) / measured, max(values) / measured)
    read = [RC.read_sidebands(s["kHz"], a["share"]) for s in [fiber["spectra"]] for a in s["after"]]
    best = {k: min(c["rows"], key=lambda r: r["n"][2]) for k, c in lattices.items()}
    six, plane = best["six"], best["plane"]
    colder = float(np.mean(plane["sites"][:len(plane["sites"]) // 2]))
    above = float(np.mean([m / (1 + m) for m in six["sites"]]))          # the paper reads the sidebands of a thermal distribution, which count the atoms above the ground level (chapter 37)
    cubic, part = above / (1 - above), six["sem"][2] / six["n"][2]
    rows = [("four fields without a light shift", *ends([free["model_G"][n] / G[0] for n, G in free["fields_G"].items()] + [more["model_zero_G"] / more["zero_G"]], 1.0), more["zero_error_G"] / more["zero_G"]),
            ("coherence of an interferometer in a fiber", *ends([light[k]["model_ms"] for k in ("interferometer", "interferometer, 77 uK")], light["interferometer"]["measured_ms"]), light["interferometer"]["error_ms"] / light["interferometer"]["measured_ms"]),
            ("lifetime of a memory in a fiber", *ends([light[k]["model_ms"] for k in ("memory", "memory, 70 uK")], light["memory"]["measured_ms"]), light["memory"]["error_ms"] / light["memory"]["measured_ms"]),
            ("cooling time of one ion", *ends([r["time_s"] for r in ion["y"]], 250e-6), 0.0),
            ("⟨n⟩ after Raman cooling in a fiber", *ends(read, 0.25), 0.0),
            ("⟨n⟩ after EIT cooling in a cubic lattice", cubic * (1 - part) / 0.17, cubic * (1 + part) / 0.17, 0.04 / 0.17),
            ("⟨n⟩ after EIT cooling in a flat lattice", colder / 0.07, plane["n"][2] / 0.07, 0.04 / 0.07),
            ("⟨n⟩ after EIT cooling in a tweezer", *ends([0.5 * (tweezer[u] + tweezer[90.0 - u]) for u in (45.0, 20.0)], quanta[0]), quanta[1] / quanta[0]),
            ("⟨n⟩ of one ion after EIT cooling", *ends([r["n_ss"] for r in ion["y"]], 0.18), 0.0)]
    return rows


def tests_figure(root):
    """(a) every value that a second program computed against that of the study and (b) the model over the measured values of published experiments"""
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, 7.4 * style.CM))
    style.setup()
    ax, bx = fig.add_axes([0.075, 0.155, 0.37, 0.77]), fig.add_axes([0.745, 0.155, 0.245, 0.77])
    looks = dict(zip(("wave functions", "product states", "density matrix", "two-level atom", "from scratch"),
                     (("sky_blue", "o"), ("bluish_green", "s"), ("orange", "^"), ("vermilion", "D"), ("reddish_purple", "*"))))
    line = np.array([3e-5, 4.0])
    ax.fill_between(line, line / 1.2, line * 1.2, color=style.LIGHT, alpha=0.6, lw=0)
    ax.plot(line, line, color=style.INK, lw=0.8)
    for name, points in second_calculations(root).items():
        color, marker = looks[name]
        x, y, dx, dy = np.array(points).T
        ax.errorbar(x, y, xerr=dx, yerr=dy, ls="none", marker=marker, ms=7 if marker == "*" else 3.6, color=style.OKABE_ITO[color], mfc="white" if marker in "o^" else style.OKABE_ITO[color], elinewidth=0.6, label=name, zorder=4 if marker == "*" else 3)
    ax.set(xscale="log", yscale="log", xlim=line, ylim=line, xlabel="value of a second calculation", ylabel="value of the study")
    ax.legend(loc="upper left", frameon=False, fontsize=style.TICK_PT, labelspacing=0.35, handletextpad=0.4)
    rows = published_experiments(root)
    bx.axvline(1.0, color=style.INK, lw=0.8)
    for i, (name, low, high, error) in enumerate(rows):
        if error:
            bx.fill_betweenx([i - 0.32, i + 0.32], 1 / (1 + error), 1 + error, color=style.LIGHT, lw=0)
        bx.plot([low, high], [i, i], color=style.OKABE_ITO["blue"], lw=2.6, solid_capstyle="round", zorder=4)
        bx.text(-0.04, i, name, transform=bx.get_yaxis_transform(), ha="right", va="center", fontsize=style.TICK_PT)
    bx.set(xscale="log", xlim=(0.02, 12), ylim=(len(rows) - 0.4, -0.6), yticks=[], xlabel="model over measurement")
    bx.set_xticks([0.1, 1, 10], ["0.1", "1", "10"])
    bx.spines["left"].set_visible(False)
    style.panel(ax, "a", x=0.0, y=1.02)
    style.panel(bx, "b", x=0.0, y=1.02)
    sources = [("01_three_level", "published.json"), ("01_three_level", "optimum.json"), ("14_polarization", "waves.json"), ("33_aom_light", "waves.json"), ("34_cooling_channels", "again.json"), ("36_raman_cooling", "motion.json"), ("36_raman_cooling", "whole.json"),
               ("36_raman_cooling", "published.json"), ("37_best_scheme", "experiments.json"), ("37_best_scheme", "tweezer.json"), ("39_circular_lattice", "waves.json"), ("39_circular_lattice", "second.json"), ("39_circular_lattice", "published.json"),
               ("39_circular_lattice", "shifts.json"), ("45_lattice_light", "route.json")]
    save(fig, os.path.join(root, "images"), "tests", [os.path.join(places.folder(root, c), "results", n) for c, n in sources])


def examples_figure(root):
    """what simulate.py gives for the commands of docs/TESTING.md (tools/examples.py): the estimate from rates, the cloud with its standard error, and the value of the study where it has the same case"""
    sys.path.insert(0, os.path.join(root, "tools"))
    from examples import COMMANDS, study
    stored = os.path.join(root, "images", "examples.json")
    with open(stored, encoding="utf-8") as f:
        done = json.load(f)["commands"]
    rows = [(options, case, done[options]) for options, case in COMMANDS if options in done]
    fig, ax = style.figure("two", 1.75 + 0.50 * len(rows))
    fig.subplots_adjust(left=0.335, right=0.985, bottom=1.12 / (1.75 + 0.50 * len(rows)), top=1 - 0.62 / (1.75 + 0.50 * len(rows)))
    for y, (options, case, q) in enumerate(rows):
        if case:
            n, sem = study(case)
            ax.plot([n, n], [y - 0.36, y + 0.36], color=style.OKABE_ITO["vermilion"], lw=2.2, solid_capstyle="butt", zorder=2, label="the study" if y == 0 else None)
        ax.plot([q["estimate"]], [y], ls="none", marker="o", ms=4.6, mfc="white", mec=GRAY, zorder=3, label="estimate" if y == 0 else None)
        ax.errorbar([q["n"]], [y], xerr=[2 * q["error"]], color=style.OKABE_ITO["blue"], marker="o", ms=4.6, lw=1.2, ls="none", capsize=2.0, zorder=4, label="cloud, two standard errors" if y == 0 else None)
    ax.set(ylim=(len(rows) - 0.4, -0.6), xscale="log", xlabel="mean axial occupation ⟨n⟩ between 7 and 10 ms")
    ax.set_yticks([])
    for y, (options, _, _) in enumerate(rows):
        ax.text(-0.02, y, "simulate.py " + options, transform=ax.get_yaxis_transform(), ha="right", va="center", family="monospace", **SMALL)
    low, high = min(min(q["n"] - 2 * q["error"], q["estimate"]) for _, _, q in rows), max(max(q["n"] + 2 * q["error"], q["estimate"]) for _, _, q in rows)
    ax.set_xlim(0.8 * low, 1.25 * high)
    ticks = [v for v in (0.005, 0.01, 0.02, 0.05, 0.1, 0.2, 0.5) if 0.8 * low <= v <= 1.25 * high]
    ax.set_xticks(ticks, ["%g" % v for v in ticks])
    ax.minorticks_off()
    fig.legend(*ax.get_legend_handles_labels(), loc="upper left", bbox_to_anchor=(0.335, 1.0), ncol=3, columnspacing=1.2, handletextpad=0.5, **SMALL)
    save(fig, os.path.join(root, "images"), "examples", [stored, os.path.join(places.folder(root, "14_polarization"), "results", "equal.json"), os.path.join(places.folder(root, "14_polarization"), "results", "occupied.json"), os.path.join(places.folder(root, "14_polarization"), "results", "high_field.json")])

def minimal_figure(root):
    """what minimal.py computes with NumPy alone (tools/examples.py): (a) the stationary <n> against the detuning with the limit of EIT cooling, (b) the cooling at the optimum of chapter 1, with the model of the chapter"""
    stored = os.path.join(root, "images", "examples.json")
    with open(stored, encoding="utf-8") as f:
        q = json.load(f)["minimal"]
    fig, (ax, bx) = style.figure("two", 6.0, ncols=2)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.19, top=0.91, wspace=0.27)
    ax.plot(q["detuning_MHz"], q["limit"], color=style.INK, lw=style.FRAME_PT, ls=style.DASHED, label="limit (Γ/4Δ)²")
    ax.plot(q["detuning_MHz"], q["stationary"], ls="none", marker="o", ms=5, color=style.OKABE_ITO["blue"], label="minimal.py")
    ax.set(xscale="log", yscale="log", xlabel="detuning Δ/2π (MHz)", ylabel="stationary ⟨n⟩", xlim=(12, 310))
    ax.set_xticks([20, 50, 100, 200], ["20", "50", "100", "200"])
    ax.minorticks_off()
    ax.legend(loc="upper right", **SMALL)
    bx.plot([1e-3 * v for v in q["study_us"]], q["study"], color=style.INK, lw=style.DATA_PT, label="model of chapter 1")
    bx.plot([1e-3 * v for v in q["times_us"]], q["cooling"], ls="none", marker="o", ms=5, color=style.OKABE_ITO["blue"], label="minimal.py")
    bx.set(yscale="log", xlabel="time (ms)", ylabel="⟨n⟩", xlim=(-0.2, 10.2))
    bx.legend(loc="upper right", **SMALL)
    for axis, letter in ((ax, "a"), (bx, "b")):
        style.panel(axis, letter, y=1.02)
    save(fig, os.path.join(root, "images"), "minimal", [stored])

def experiment_figure(root):
    """the simulated runs of experiment.py (chapter 45, stage experiment): (a) <n> during the cooling, (b) the share of the atoms that each sweep leaves in F = 2 and (c) <n> from the counts against that of
    the atoms themselves"""
    path = os.path.join(places.folder(root, "45_lattice_light"), "results", "experiment.json")
    with open(path, encoding="utf-8") as f:
        q = json.load(f)
    looks = {20.0: ("blue", "o"), 15.0: ("bluish_green", "s"), 10.0: ("vermilion", "D")}
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, 6.3 * style.CM))
    style.setup()
    ax, bx, cx = fig.add_axes([0.070, 0.180, 0.265, 0.735]), fig.add_axes([0.405, 0.180, 0.235, 0.735]), fig.add_axes([0.725, 0.180, 0.265, 0.735])
    shared = [r for r in q["rows"] if r["partners"]]
    for k, r in enumerate(shared):
        color, marker = style.OKABE_ITO[looks[r["extinction_dB"]][0]], looks[r["extinction_dB"]][1]
        t, n = [0.0] + [1e-3 * v for v in r["times_us"]], [q["level"]] + r["n_t"]
        ax.errorbar(t, n, yerr=[0.0] + r["sem_t"], color=color, marker=marker, ms=3.4, lw=1.0, elinewidth=0.7, label="%.0f dB" % r["extinction_dB"])
        for side, shape in ((1, "^"), (0, "v")):
            bx.plot([k - 0.13], [100 * r["at_once"][side]], ls="none", marker=shape, ms=6, color=style.OKABE_ITO["blue" if side else "vermilion"])
            bx.plot([k + 0.13], [100 * r["waited"][side]], ls="none", marker=shape, ms=6, mfc="white", color=style.OKABE_ITO["blue" if side else "vermilion"])
        bx.plot([k - 0.3, k + 0.3], [100 * r["at_once"][2]] * 2, color=GRAY, lw=1.4)
    for words, y in (("blue sideband", 1.45 * 100 * max(r["waited"][1] for r in shared)), ("red sideband", 0.62 * 100 * min(r["at_once"][0] for r in shared)), ("no sweep", 0.70 * 100 * min(r["at_once"][2] for r in shared))):
        bx.text(0.5 * (len(shared) - 1), y, words, ha="center", va="center", **SMALL)
    ax.set(yscale="log", xlabel="cooling time (ms)", ylabel="mean axial occupation ⟨n⟩", xlim=(-0.3, 10.4), ylim=(0.02, 1.6))
    ax.set_yticks([0.02, 0.05, 0.1, 0.2, 0.5, 1.0], ["0.02", "0.05", "0.1", "0.2", "0.5", "1"])
    ax.legend(loc="upper right", **SMALL)
    bx.set(yscale="log", ylabel="atoms counted in F = 2 (%)", xlabel="extinction ratio (dB)", xlim=(-0.5, len(shared) - 0.5), ylim=(0.2, 90))
    bx.set_xticks(range(len(shared)), ["%.0f" % r["extinction_dB"] for r in shared])
    bx.set_yticks([0.3, 1, 3, 10, 30], ["0.3", "1", "3", "10", "30"])
    top = 1.25 * max(max(r["reading"] + r["reading_sem"], r["n"] + r["sem"]) for r in q["rows"])
    cx.plot([0, top], [0, top], color=style.INK, lw=0.8)
    for r in q["rows"]:
        color, marker = style.OKABE_ITO[looks[r["extinction_dB"]][0]], looks[r["extinction_dB"]][1]
        cx.errorbar([r["n"]], [r["reading"]], xerr=[r["sem"]], yerr=[r["reading_sem"]], color=color, marker=marker, ms=5, mfc=color if r["partners"] else "white", elinewidth=0.8, ls="none")
    cx.set(xlim=(0, top), ylim=(0, top), xlabel="⟨n⟩ of the atoms", ylabel="⟨n⟩ from the counts")
    for axis in (ax, bx):
        axis.minorticks_off()
    for axis, letter in ((ax, "a"), (bx, "b"), (cx, "c")):
        style.panel(axis, letter, x=0.0, y=1.02)
    save(fig, os.path.join(root, "images"), "experiment", [path])

# the questions of docs/OPEN_QUESTIONS.md by the place where they arise: the name of the place, its drawing, and for each question its number, its short name and what it needs first
QUESTIONS = (("the atoms in the core", lambda ax: _core(ax, True), ((1, "temperature\nand number", "a measurement"), (4, "light that the\natoms exchange", "a computation"), (9, "motion across\nthe core", "new light"))),
             ("the cooling light", lambda ax: _tones(ax, True), ((2, "returned light\nand its purity", "a measurement"), (5, "probe and control\nswapped", "a computation"), (7, "flat cooling\nbeams", "new light"))),
             ("the fiber and the lattice", _guided_mode, ((3, "second guided\nmode", "a measurement"), (10, "another atom,\nwavelength", "a computation"), (8, "another core,\nflat lattice", "new light"))),
             ("the cooled cloud", lambda ax: _pulse_stored(ax), ((6, "all parameters\nat once", "a computation"), (11, "release and\nshort kick", "new light"))))
NEEDS = {"a measurement": style.OKABE_ITO["orange"], "a computation": style.OKABE_ITO["sky_blue"], "new light": style.OKABE_ITO["bluish_green"]}

def questions_figure(root):
    """the open questions of docs/OPEN_QUESTIONS.md at the place where each one arises, colored by what it needs first"""
    H, WIDE, GAP, BOX = 7.45, 4.16, 0.34, 1.30
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, H * style.CM))
    style.setup()
    page = fig.add_axes([0, 0, 1, 1])
    page.set_gid("decoration")
    page.set_axis_off()
    page.set(xlim=(0, 17.8), ylim=(0, H))
    for k, (name, draw, questions) in enumerate(QUESTIONS):
        x0 = 0.08 + (WIDE + GAP) * k
        page.add_patch(FancyBboxPatch((x0, 0.70), WIDE, H - 0.78, boxstyle="round,pad=0.0,rounding_size=0.10", fc="#F6F9FB", ec=style.LIGHT, lw=0.8))
        side = 1.45
        ax = fig.add_axes([(x0 + 0.20) / 17.8, (H - 0.30 - side) / H, side / 17.8, side / H])
        ax.set_gid("decoration")
        ax.set_axis_off()
        ax.set(xlim=(-0.02, 1.02), ylim=(-0.02, 1.02), aspect="equal")
        draw(ax)
        page.text(x0 + 1.85, H - 0.30 - side / 2, "\n".join(textwrap.wrap(name, 14)), ha="left", va="center", linespacing=1.2, fontsize=style.TEXT_MIN_PT + 1.5)
        for i, (n, words, need) in enumerate(questions):
            y0 = H - 2.10 - (BOX + 0.22) * (i + 1) + 0.22
            page.add_patch(FancyBboxPatch((x0 + 0.18, y0), WIDE - 0.36, BOX, boxstyle="round,pad=0.0,rounding_size=0.08", fc="white", ec=NEEDS[need], lw=1.6))
            page.text(x0 + 0.62, y0 + BOX / 2, "%d" % n, ha="center", va="center", fontsize=style.TEXT_MIN_PT + 3, fontweight="bold")
            page.text(x0 + 1.12, y0 + BOX / 2, words, ha="left", va="center", linespacing=1.15, fontsize=style.TEXT_MIN_PT + 0.5)
        if k + 1 < len(QUESTIONS):
            page.add_patch(style.Arrow((x0 + WIDE + 0.02, H - 0.30 - side / 2), (x0 + WIDE + GAP - 0.02, H - 0.30 - side / 2), color=style.INK, lw=1.1))
    for x, (need, color) in zip((3.6, 7.9, 12.2), NEEDS.items()):
        page.add_patch(FancyBboxPatch((x, 0.16), 0.62, 0.30, boxstyle="round,pad=0.0,rounding_size=0.06", fc="white", ec=color, lw=1.6))
        page.text(x + 0.80, 0.31, "requires %s" % need.replace("new light", "new light or parts"), ha="left", va="center", **SMALL)
    save(fig, os.path.join(root, "images"), "questions", [])

def draw_all(root):
    """the figures of this module that the README and the pages of docs/ show"""
    for draw in (designs_figure, results_figure, conditions_figure, implementations_figure, fiber_figure, clouds_figure, limits_figure, first_figure, atom_number_figure, depth_figure, lattice_figure, cases_figure, atoms_figure, rates_figure, chapters_figure, schemes_figure, pairs_figure, lines_figure,
                 optics_figure, mode_figure, isotopes_figure, loading_figure, approximations_figure, steps_figure, workflow_figure, cost_figure, tests_figure, model_figure, cards_figure, examples_figure, experiment_figure, minimal_figure, questions_figure):
        draw(root)


METHODS = {"87 D2 clock, AOMs": "EIT", "87 D2 stretched, AOMs": "EIT", "85 D2 stretched, AOMs": "EIT", "87 D2 clock, EOM": "EIT", NOW_HIGH: "EIT", "87 D2 stretched, EOM": "EIT", "87 m = 0, near": "pulses", "87 end, near": "pulses", "85 end, near": "pulses",
           "87 m = 0, far": "pulses", "87 end, far": "pulses"}          # the configurations of both methods that chapter 24 computes in the same conditions
PURITY = {"ideal": None, "20 dB": 20.0, "10 dB": 10.0}


def _same_pulse(own, other, dB):
    """whether a row of chapter 41 has the settings of a row of chapter 24. Chapter 41 gives the Rabi frequency before the loss by the impurity of the Raman beams, and chapter 24 that of the pulse"""
    if "x" not in other or len(own["x"]) != len(other["x"]):
        return False
    x = np.array(other["x"], float)
    x[2] *= 1.0 if dB is None else 1 - 2 * 10 ** (-dB / 10)
    return bool(np.allclose(own["x"], x, rtol=1e-6, atol=1e-9))


def both_methods(root):
    """{configuration: {case: (<n>, its standard error)}} of EIT cooling and of the Raman pulses in the same conditions, each with all its settings optimized for the case (chapter 24), and under "sets" the median over the 32 apparatus with
    the two ends of 68 percent of them. The cases that chapters 14, 19, 32, 33, 36, 37 and 41 hold with more atoms come from there, so that every page gives one value for one case"""
    there = lambda chapter, file: os.path.join(root, "chapters", chapter, "results", file)
    load = lambda *path: json.load(open(there(*path), encoding="utf-8")) if os.path.exists(there(*path)) else {}
    pulses, fair, sets, out = load("24_tolerances", "pulses.json"), fair_rows(root), load("24_tolerances", "optimized.json").get("clouds", {}), {}
    if not pulses:
        return out
    more = {}                                                      # {(scheme of the pulses, extinction ratio, scatter): row} with more atoms
    for r in load("36_raman_cooling", "pairs.json").get("87", {}).get("end", []):
        if r["start"] == "default":
            more["87 end, far", r["extinction_dB"], r["scatter_mG"]] = r
    for r in load("41_sequences", "second_laser.json").get("rows", []):
        more["87 m = 0, far", r["extinction_dB"], 0.0] = r
    for isotope, file in (("87", "near.json"), ("85", "near_85.json")):
        for r in load("41_sequences", file).get("rows", []):
            if r["below_GHz"] == (3.417 if isotope == "87" else 1.518) and (r["scheme"] == "m = 0" or r["extinction_dB"] is None):          # chapter 24 adds the ellipses of the beams for |F, -F> in impure light
                more["%s %s, near" % (isotope, r["scheme"]), r["extinction_dB"], 0.0] = r
    shared = {("87 end, far", r["partners"]): r for r in load("37_best_scheme", "together.json").get("end", [])}
    for name, method in METHODS.items():
        rows = dict((fair if method == "EIT" else pulses["single"]).get(name, {}))
        if method == "pulses":
            for case, dB in PURITY.items():
                own, other = rows.get(case), more.get((name, dB, 0.0))
                if other and (not own or _same_pulse(own, other, dB) or own.get("estimate", 1.0) >= 0.98 * other.get("estimate", 0.0)):          # the row with more atoms, unless the search of chapter 24 found lower settings
                    rows[case] = other
            rows["10 mG"] = rows["ideal"] if "m = 0" in name else more.get((name, None, 10.0), rows.get("10 mG"))          # |1,0> does not feel this field
            for case, partners in (("1e4 atoms", 1.4), ("1e5 atoms", 14.0)):
                rows[case] = shared.get((name, partners), rows.get(case))
        out[name] = {k: (r["n_window"], r["sem_window"]) for k, r in rows.items() if r}
        n = [r["n_window"] for r in (sets if method == "EIT" else pulses["sets"]).get(name, {}).values()]
        if len(n) == 32:
            out[name]["sets"] = (float(np.median(n)), tuple(float(v) for v in np.quantile(n, (0.16, 0.84))))
    return out


def one_against_one(root):
    """one pair of EIT cooling against one transition of the pulses in the same 32 apparatus of chapter 24, for the light of the 780 nm laser through AOMs and 87Rb: in how many of them the pulses end lower, the median ratio, the medians of
    the better scheme of each method, and the atoms (percent of those at the start) that end trapped in the axial ground level, as medians"""
    there = lambda file: json.load(open(os.path.join(root, "chapters", "24_tolerances", "results", file), encoding="utf-8"))
    ours, theirs, sets = there("optimized.json").get("clouds", {}), there("pulses.json")["sets"], list(map(str, range(32)))
    n = lambda rows, name: np.array([rows[name][k]["n_window"] for k in sets])
    left = lambda rows, name: float(np.median([100 * (1 - rows[name][k]["lost_10ms"]) * rows[name][k]["P0"] for k in sets]))
    eit, end, zero = n(ours, "87 D2 stretched, AOMs"), n(theirs, "87 end, near"), n(theirs, "87 m = 0, near")
    return dict(wins=int((eit > end).sum()), wins_zero=int((eit > zero).sum()), ratio=float(np.median(eit / end)), best_pulses=float(np.median(np.minimum(end, zero))), best_eit=float(np.median(np.minimum(eit, n(ours, "87 D2 clock, AOMs")))),
                left_pulses=left(theirs, "87 end, near"), left_eit=left(ours, "87 D2 stretched, AOMs"))


def leads_in_sets(root):
    """{source of the light: how many times lower the better pulses end than the better pair of EIT cooling in each of the 32 apparatus of chapter 24}, for the sources whose clouds are all there"""
    there = lambda file: json.load(open(os.path.join(root, "chapters", "24_tolerances", "results", file), encoding="utf-8"))
    ours, theirs, out = there("optimized.json").get("clouds", {}), there("pulses.json")["sets"], {}
    low = lambda rows, names, k: min(rows[n][k]["n_window"] for n in names)
    for tag, eit, pulses in (("near", ("87 D2 clock, AOMs", "87 D2 stretched, AOMs"), ("87 m = 0, near", "87 end, near")), ("heavy", ("85 D2 stretched, AOMs",), ("85 end, near",)),
                             ("far", ("87 D2 clock, EOM", NOW_HIGH, "87 D2 stretched, EOM"), ("87 m = 0, far", "87 end, far"))):
        if all(len(ours.get(n, {})) == 32 for n in eit) and all(len(theirs.get(n, {})) == 32 for n in pulses):
            out[tag] = np.array([low(ours, eit, k) / low(theirs, pulses, k) for k in map(str, range(32))])
    return out
