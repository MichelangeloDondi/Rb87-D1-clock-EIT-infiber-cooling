"""The figures that every chapter draws, by one function each, so that they cannot differ from chapter to chapter:

    scheme(model, settings, images)                 the level scheme of the three-level model at the optimum, with its table
    manifold_scheme(problem, settings, images)      the level scheme of the D1 manifold with its four tones at the optimum, the settings of
                                                    the modulators and the population of every sublevel after 10 ms
    map_figure(map_results, optimum, images)        <n> after 10 ms and stationary over the detuning and the probe ratio, as maps and,
                                                    with surfaces, as surfaces below them (map_surface)
    optimum_figure(optimum, images, previous)       <n>(t) at the optimum, against the previous chapter's optimum, and the tolerances
    dynamics_figure(optima, images)                 <n>(t) for the three starts, each at its own optimum, and the axial distribution

save() checks a figure (core/style.py), writes it as PDF and PNG, and records in images/manifest.json the SHA-256 digest of every results
file it was drawn from; check_manifest() refuses an image without a record or drawn from a results file that has changed since.
"""
import hashlib
import json
import os
import numpy as np
import matplotlib
import matplotlib.transforms
import matplotlib.ticker
from matplotlib.colors import LogNorm
from matplotlib.lines import Line2D
from matplotlib.ticker import FuncFormatter, LogLocator, MultipleLocator, NullFormatter
from . import curves, places, style, level_scheme as LS, threelevel as T

ME, CF = style.COLOR["master equation"], style.COLOR["closed form"]
PREVIOUS = style.MUTED
DOTTED = (0, (1, 1.5))
DASHDOT = (0, (5, 1.5, 1, 1.5))


def _digest(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def row_names(ax, y, names, x=-0.012, **kw):
    """the names of the rows of a bar or dot plot, left of its axis"""
    ax.set_yticks([])
    for yi, name in zip(y, names):
        ax.text(x, yi, name, transform=ax.get_yaxis_transform(), ha="right", va="center", **dict(dict(fontsize=style.TEXT_MIN_PT), **kw))


def save(fig, images, name, sources, scheme_drawing=None, margin_inch=0.25):
    """check and save the figure images/name.{pdf,png}, and record the digests of its sources (paths of results files)"""
    os.makedirs(images, exist_ok=True)
    if scheme_drawing is not None:
        LS.save(fig, scheme_drawing, os.path.join(images, name))
    else:
        style.save(fig, os.path.join(images, name), margin_inch)
    path = os.path.join(images, "manifest.json")
    manifest = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else {}
    manifest[name] = {os.path.relpath(src, images).replace(os.sep, "/"): _digest(src) for src in sources}
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(manifest, f, indent=1, sort_keys=True)


def agreement_figure(rows, images, sources, name, said=("this chapter", "earlier chapter"), xlabel="⟨n⟩ from 7 to 10 ms", log=False, xlim=None, ticks=None, line=None):
    """two values of the same quantities beside each other, with their standard errors: rows = [(name, (value, error), (value, error))], one row for each quantity. The closed symbols are the first of the two. A pair (value, None) is drawn
    without an error, and a pair (low, high, "range") as a bar. A second value of None leaves one series, without a legend. line marks the value of perfect agreement"""
    blue, vermillion = style.OKABE_ITO["blue"], style.OKABE_ITO["vermilion"]
    names, height = [r[0] for r in rows], 1.75 + 0.62 * len(rows)
    fig, ax = style.figure("one", height)
    longest = max(len(line) for n in names for line in n.split("\n"))
    fig.subplots_adjust(left=min(0.052 + 0.0131 * longest, 0.56), right=0.975, bottom=1.02 / height, top=1 - 0.50 / height)
    if line is not None:
        ax.axvline(line, color="0.6", lw=0.8, zorder=0)
    alone = all(r[2] is None for r in rows)
    for i, (_, first, second) in enumerate(rows):
        for q, shift, look in ((first, 0.0 if alone else -0.15, dict(color=blue, mfc=blue)), (second, 0.15, dict(color=vermillion, mfc="white"))):
            if q is None:
                continue
            if len(q) == 3:
                ax.plot(q[:2], [i + shift] * 2, color=look["color"], lw=3.0, solid_capstyle="butt")
            else:
                ax.errorbar([q[0]], [i + shift], xerr=[q[1]] if q[1] else None, ls="none", marker="o" if shift <= 0 else "s", ms=3.6, mew=0.9, elinewidth=0.9, capsize=1.6, **look)
    row_names(ax, range(len(rows)), names)
    ax.set(ylim=(len(rows) - 0.5, -0.5), xlabel=xlabel)
    if log:
        ax.set_xscale("log")
    if xlim:
        ax.set_xlim(*xlim)
    if ticks:
        ax.set_xticks(ticks, ["%g" % v for v in ticks])
        ax.xaxis.set_minor_formatter(NullFormatter())
    handles = [] if alone else [Line2D([], [], ls="none", marker=m, ms=3.6, mew=0.9, color=c, mfc=f, label=s) for m, c, f, s in (("o", blue, blue, said[0]), ("s", vermillion, "white", said[1]))]
    if handles:
        fig.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.5, 1.0), ncols=2, frameon=False, handletextpad=0.2, columnspacing=1.4, borderaxespad=0.1)
    save(fig, images, name, sources)
    style.plt.close(fig)


def check_manifest(images):
    """the problems of a folder of figures: an image without a record, or a record whose sources changed"""
    problems = []
    path = os.path.join(images, "manifest.json")
    manifest = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else {}
    for f in sorted(os.listdir(images)):
        if f.endswith(".png") and f[:-4] not in manifest:
            problems.append("%s has no record of its sources" % f)
    for name, sources in manifest.items():
        if not os.path.exists(os.path.join(images, name + ".png")):
            problems.append("%s is recorded but missing" % name)
        for rel, digest in sources.items():
            src = os.path.normpath(os.path.join(images, rel))
            if not os.path.exists(src) or _digest(src) != digest:
                problems.append("%s was drawn from %s, which has changed since" % (name, rel))
    return problems


# the level scheme ---------------------------------------------------------------------------------------------------------------------------
def scheme_tones(model, s):
    """the tones of the three-level model at the settings s, as core.level_scheme.Tone: the control and the probe"""
    lv = LS.levels(0.0, 0.0, keep=LS.LAMBDA)
    E = {(l.block, l.F, l.m): l.E for l in lv}
    f_control = s.Delta_MHz + E[("excited", 2, 0)] - E[("ground", 2, 1)]
    f_probe = s.Delta_MHz + 1e-3 * s.delta_kHz + E[("excited", 2, 0)] - E[("ground", 1, -1)]
    reduced_c, reduced_p = s.Omega_c / T.TWO_PI / T.DIPOLE_CONTROL, s.Omega_p / T.TWO_PI / T.DIPOLE_PROBE
    return [LS.Tone("control", f_control, {-1: 1.0}, reduced_c, ((2, 1), (2, 0))), LS.Tone("probe", f_probe, {1: 1.0}, reduced_p, ((1, -1), (2, 0)))]


def scheme(model, s, images, sources, name="fig1_scheme", annotations=None):
    """the three levels of the model at the settings s, without field and trap light, with the tones of the model, and the annotations of
    what the chapter adds (core.level_scheme.Annotation)"""
    lv = LS.levels(0.0, 0.0, keep=LS.LAMBDA, blocks=[LS.CLOCK])
    # the two tones are independent; the modulators enter in chapter 4
    fig, dr = LS.figure(lv, scheme_tones(model, s), 0.0, 0.0, sidebands=False, annotations=annotations)
    save(fig, images, name, sources, scheme_drawing=dr)
    return dr


def scheme_populations(problem, s, internal):
    """the population of every sublevel after 10 ms at the settings s, as {(block, F, m): population}: the ground sublevels and the excited
    sublevels of the coherent blocks from the internal populations of the optimum (core.manifold.internal_populations), to which every
    excited sublevel adds what the eliminated couplings hold in it, P_g Omega^2 / (Gamma^2 + 2 Omega^2 + 4 D^2) summed over the couplings
    of core.d1 (for a cloud, the mean internal populations, with the couplings on the axis of the fiber)"""
    model = problem.model
    out = {("excited",) + tuple(e): 0.0 for e in model.S.excited}
    for k, blk in enumerate(model.coherent):
        for r, g in enumerate(blk["ground"]):
            out[("ground",) + tuple(g)] = float(internal[k][r])
        for i, e in enumerate(blk["excited"]):
            out[("excited",) + tuple(e)] = float(internal[k][2 + i])
    for g, b, i in model.layout():
        out[("ground",) + tuple(g)] = float(internal[b][i])
    tones, probe, control = s.tones(model)
    for j, g, e, Om, D in model.couplings(tones):
        if not any(e in blk["excited"] and ((j == probe and g == blk["ground"][0]) or (j == control and g == blk["ground"][1]))
                   for blk in model.coherent):
            out[("excited",) + tuple(e)] += out[("ground",) + tuple(g)] * Om ** 2 / (model.S.gamma ** 2 + 2 * Om ** 2 + 4 * D ** 2)
    return out


def scheme_drawing(problem, s, internal=None, table_apart=False, annotations=None, zoom_marks=(), annotation_meaning=None):
    """(fig, dr): the D1 manifold at the field and lattice depth of the problem, with the four tones of the settings s; with the internal
    populations of the optimum (internal), the population of every sublevel after 10 ms, and, when the tones are bands of the modulators,
    their settings. With table_apart, the table of the transitions is drawn in a figure of its own, dr.table_figure, which a split page
    replaces with a generated table (core.pages.transitions_block), and the figure keeps under the scheme the Rabi frequency and the
    detuning of every drawn transition (core.level_scheme.compact_table). annotations are the Annotations of what the chapter adds
    (core.level_scheme, rule 21), and zoom_marks those of the zoom column"""
    from . import d1
    S = problem.model.S
    lv = LS.levels(S.B_G, S.U_MHz, blocks=problem.model.coherent)
    refs = {"control": (d1.G2, d1.E0), "probe": (d1.G1, d1.E0), "F = 1 repumper": d1.REP1_REFERENCE, "F = 2 repumper": d1.REP2_REFERENCE,
            "dark-state pump": ((1, 0), (1, -1)), "pump laser": ((1, 0), (1, -1))}
    # the four tones and the pump of chapters 12 and 13; the further lines of a second drive of the modulator are not drawn
    shown = [t for t in s.tones(problem.model)[0] if t.name in refs] if hasattr(s, "pump_rabi0") else s.tones(problem.model)[0]
    tones = [LS.Tone(t.name, t.f_MHz, {t.q: 1.0}, t.rabi0_MHz, refs[t.name]) for t in shown]
    # the tones are sidebands of the modulator only from chapter 4 on, and only then are there modulators to set
    sidebands = getattr(problem, "sidebands", False)
    settings = None
    if sidebands:
        mod = s.modulator(problem.model)
        settings = dict(eom_MHz=mod["f_eom_MHz"], beta=mod["beta"], aom_MHz=s.aom_MHz, R=s.R, split=table_apart)   # the wording of a split page
        if hasattr(s, "modulators"):
            two = s.modulators(problem.model)
            settings.update(eom_MHz=two["eom_MHz"], beta=two["beta"], second_MHz=two["second_tone_MHz"], second_beta=two["second_beta"])
        elif hasattr(s, "pump_detuning"):
            settings.update(pump_MHz=s.pump_detuning)
    populations = None if internal is None else scheme_populations(problem, s, internal)
    fig, dr = LS.figure(lv, tones, S.B_G, S.U_MHz, sidebands=sidebands, populations=populations, settings=settings,
                        pop_label="the population of each sublevel after 10 ms at the optimum", separate_table=table_apart,
                        annotations=annotations, zoom_marks=zoom_marks, annotation_meaning=annotation_meaning)
    # the scheme is the model: every transition drawn or listed has the Rabi frequency and the detuning of the model's own couplings
    model = {(j, g, e): (abs(Om) / d1.TWO_PI, D / d1.TWO_PI) for j, g, e, Om, D in problem.model.couplings(shown)}
    drawn = {(a.tone, (a.g.F, a.g.m), (a.e.F, a.e.m)): (a.rabi, a.detuning) for a in dr.arrows + dr.outside}
    if set(drawn) != set(model) or any(abs(drawn[k][0] - model[k][0]) > 1e-9 * model[k][0] or abs(drawn[k][1] - model[k][1]) > 1e-9
                                       for k in model):
        raise AssertionError("the level scheme does not show the couplings of the model at these settings")
    return fig, dr


def further_scheme(ax, problem, s, ratio=0.1):
    """on ax the clock pair and the further Lambda system |1,-1> - |2',-2> - |2,-1> that the opposite component of the probe, of amplitude ratio over the intended one, forms with
    the control at the settings s, every arrow of one width. Returns the letters of the arrows as {(tone, (F, m) of the ground sublevel, m' of the excited one): letter}"""
    from . import d1
    model = problem.model_at(s.B_G)
    tones = {t.name: t for t in s.tones(model)[0]}
    keep = {("ground", 1, -1), ("ground", 2, -1), ("ground", 2, 1), ("excited", 2, -2), ("excited", 2, 0)}
    with LS.line(getattr(problem, "line", "D1")):
        lv = LS.levels(model.S.B_G, model.S.U_MHz, keep=keep, blocks=[dict(ground=(d1.G1, d1.G2), excited=())])
        shown = [LS.Tone(n, t.f_MHz, {t.q: 1.0, -t.q: ratio if n == "probe" else 0.0}, t.rabi0_MHz, (g, d1.E0)) for n, t, g in (
            ("control", tones["control"], d1.G2), ("probe", tones["probe"], d1.G1))]
        dr = LS.draw(ax, lv, shown, model.S.B_G, model.S.U_MHz, one_width=True, hf_gap=0.6)
    ax.spines["bottom"].set_position(("outward", 9))
    return {(shown[a.tone].name, (a.g.F, a.g.m), a.e.m): dr.tags[i] for i, a in enumerate(dr.arrows)}


def opposite_scheme(ax, problem, s, ratio=0.1):
    """on ax the opposite circular components of the tones of the settings s, of amplitude ratio over the intended ones, from the two sublevels of the dark state of the clock
    pair alone, every arrow of one width (core.level_scheme, rule 9). Returns {tone: (its letter, the polarization q of the component, its direction)}"""
    from . import d1
    model = problem.model_at(s.B_G)
    tones = [t for t in s.tones(model)[0] if t.name in style.TONES]
    reference = {"control": (d1.G2, d1.E0), "probe": (d1.G1, d1.E0), "F = 1 repumper": d1.REP1_REFERENCE, "F = 2 repumper": d1.REP2_REFERENCE}
    with LS.line(getattr(problem, "line", "D1")):
        keep = {("ground",) + d1.G1, ("ground",) + d1.G2} | {("excited", F, m) for F, m in LS.current("states")}
        lv = LS.levels(model.S.B_G, model.S.U_MHz, keep=keep, blocks=[dict(ground=(d1.G1, d1.G2), excited=())])
        shown = [LS.Tone(t.name, t.f_MHz, {-t.q: 1.0}, ratio * t.rabi0_MHz, reference.get(t.name, ((1, 0), (1, -1)))) for t in tones]
        dr = LS.draw(ax, lv, shown, model.S.B_G, model.S.U_MHz, one_width=True)
    ax.spines["bottom"].set_position(("outward", 9))                       # below the names of the two sublevels
    return {tones[a.tone].name: (dr.tags[i], -tones[a.tone].q, tones[a.tone].direction) for i, a in enumerate(dr.arrows)}


def stretched_scheme(ax, problem, x, least=0.01, ground=((1, 1), (2, 1), (2, 2)), names=None):
    """on ax the stretched pair of core.stretched at the coordinates x: the sublevels ground, by default the three that |2',+2> feeds, the excited sublevels that light from them
    reaches, and the probe and the control with every component of their polarization about the field that carries more than the share least of their intensity, every arrow of
    one width. names replaces the names of hyperfine levels, {(block, F): text}"""
    from . import d1, stretched as ST, structure
    s, sc = problem.settings(x), problem.scheme
    S, turn = problem.tilted(s.B_G, s.tilt).S, d1.wigner_d1(s.tilt)
    keep = {("ground",) + tuple(g) for g in ground} | {("excited", F, m) for F, m in (structure.STATES if problem.line == "D1" else structure.STATES_D2) if m >= 0}
    shown, drawn = [], list(zip(s.fixed[:2], ((sc.ground[1], sc.excited), (sc.ground[0], sc.excited))))
    if problem.pump is not None:                                       # the weak line of a second drive of the EOM, on its own transition alone
        drawn.append((s.fixed[4], problem.pump[:2]))
        keep.add(("ground",) + tuple(problem.pump[0]))
    for t, (g, e) in drawn:
        light = (1.0, t.opposite)
        pol = {q: float(np.real(light[0] * turn[q + 1, 2] + light[1] * turn[q + 1, 0])) for q in (-1, 0, 1)}
        total = sum(v ** 2 for v in pol.values())
        shown.append(LS.Tone(t.name, t.f_MHz, {q: v for q, v in pol.items() if v ** 2 > (least if t.name != "dark-state pump" else 0.5) * total}, t.rabi0_MHz, (g, e)))
    with LS.line(problem.line):
        lv = LS.levels(S.B_G, S.U_MHz, keep=keep, blocks=[dict(ground=sc.ground, excited=(sc.excited,))])
        dr = LS.draw(ax, lv, shown, S.B_G, S.U_MHz, one_width=True, hf_gap=0.5, names=names)
    dr.panel_label.remove()
    for l, ket in dr.kets.items():
        ket.set_path_effects([LS.matplotlib.patheffects.withStroke(linewidth=2.2, foreground="white")])      # legible where an arrow passes behind it
        ket.set_zorder(9)
        if l.block == "excited":
            ket.set_x(ket.get_position()[0] + 0.09)                       # off the virtual levels of the sublevel on its left
    for i, a in enumerate(dr.arrows):                                      # the letters of the weak line stand beside its virtual levels, off the arrows that cross it
        if shown[a.tone].name == "dark-state pump":
            text, bar = dr.tag_texts[dr.tags[i]], LS.bar_of(dr, a)
            text.set(position=(a.e.m + 0.37, float(np.mean(bar.get_ydata()))), ha="center", va="center")
    ax.spines["bottom"].set_position(("outward", 9))                       # below the names of the sublevels
    return dr


def free_scheme(ax, problem, x, ground=None, excited=None, names=None):
    """on ax the tones of core.free at the coordinates x, each from the ground sublevels of its own level: the control and the probe on every transition and each pump on those of the excited level of its
    reference, every arrow of one width. ground and excited name the sublevels that are drawn, by default all. names replaces the names of hyperfine levels, {(block, F): text}"""
    from . import structure
    s, sc = problem.settings(x), problem.scheme
    S = problem.model.S
    excited = excited or (structure.STATES if problem.line == "D1" else structure.STATES_D2)
    keep = {("ground",) + tuple(g) for g in ground or structure.STATES} | {("excited",) + tuple(e) for e in excited}
    refs = {"control": (sc.control, sc.excited), "probe": (sc.probe, sc.excited), **{q.name: (q.ground, q.excited) for q in sc.pumps}, **{"further control %d" % (k + 1): (g, sc.excited) for k, (g, _) in enumerate(sc.more)},
            "second probe": (sc.probe, sc.second[0][1]) if sc.second else None}
    shown = [LS.Tone({"further control 1": "second control"}.get(t.name, t.name), t.f_MHz, {t.q: 1.0}, t.rabi0_MHz, refs[t.name]) for t in s.fixed]
    with LS.line(problem.line):
        lv = LS.levels(S.B_G, S.U_MHz, keep=keep, blocks=[dict(ground=(sc.probe, sc.control), excited=(sc.excited,))])
        dr = LS.draw(ax, lv, shown, S.B_G, S.U_MHz, one_width=True, hf_gap=0.5, names=names)
    dr.panel_label.remove()
    ax.spines["bottom"].set_position(("outward", 9))
    return dr


def center_scheme(ax, field_G, detuning_MHz, dark_MHz, empty_MHz):
    """on ax the pumping light of the Raman pulses on m = 0 on the D2 line, every arrow of one width: both circular polarizations on F = 1 -> F' = 0 at the detuning given, which leave |1,0> dark, sigma- light
    on F = 2 -> F' = 2 and sigma+ light on F = 2 -> F' = 1. dark_MHz and empty_MHz are the Rabi frequencies of the tones on F = 1 and on F = 2"""
    from . import d1, structure, trap
    keep = {("ground",) + g for g in structure.STATES} | {("excited",) + e for e in structure.STATES_D2 if e[0] < 3}
    S = d1.Structure(field_G, trap.depth_MHz(), 0.0, "D2", "diagonal")
    f = lambda F, Fe, q: np.mean([S.transition_MHz(g, e) for g in structure.STATES for e in S.excited if g[0] == F and e[0] == Fe and e[1] - g[1] in q])
    tones = [LS.Tone("dark-state pump", f(1, 0, (1, -1)) + detuning_MHz, {1: 1.0, -1: 1.0}, dark_MHz, ((1, 1), (0, 0))), LS.Tone("F = 2 repumper", f(2, 2, (-1,)), {-1: 1.0}, empty_MHz, ((2, 0), (2, -1))),
             LS.Tone("second probe", f(2, 1, (1,)), {1: 1.0}, 0.7 * empty_MHz, ((2, 0), (1, 1)))]          # the color of the last one stands for the second tone on F = 2
    with LS.line("D2"):
        lv = LS.levels(field_G, trap.depth_MHz(), keep=keep, blocks=[])
        dr = LS.draw(ax, lv, tones, field_G, trap.depth_MHz(), one_width=True, hf_gap=0.5)
    dr.panel_label.remove()
    ax.spines["bottom"].set_position(("outward", 9))
    return dr


def manifold_scheme(problem, s, images, sources, name="fig1_scheme", internal=None, table_apart=False, annotations=None, zoom_marks=(),
                    annotation_meaning=None):
    """the figure of scheme_drawing(), saved; with table_apart the scheme without its table, whose figure is not saved. annotation_meaning
    says what the red marks show when it is not what the chapter adds"""
    with LS.line(getattr(problem, "line", "D1")):
        fig, dr = scheme_drawing(problem, s, internal, table_apart, annotations, zoom_marks, annotation_meaning)
        save(fig, images, name, sources, scheme_drawing=dr)
    return dr


# the Fano profile ---------------------------------------------------------------------------------------------------------------------------
# the Fano figures draw each Lambda system in its color of the level schemes, vermilion for the clock system and reddish purple for the one
# translated by one unit of m; within a system the line style tells its components apart, and black is the sum of the two systems
SYSTEM_COLORS = LS.DARK_COLORS                                       # the colors of the Lambda systems in the level schemes
COMPONENT_LS = (style.DASHED, (0, (6.0, 1.5, 1.0, 1.5)))           # the broad resonances, or the paths through F' = 2 and F' = 1
NARROW_LS = (0, (1.0, 1.3))                                         # the narrow resonance
FANO_STYLES = [dict(color=SYSTEM_COLORS[0], ls=ls) for ls in COMPONENT_LS]   # the broad resonances, the nearest to the narrow one first
FANO_NARROW = dict(color=SYSTEM_COLORS[0], ls=NARROW_LS)                       # the narrow resonance
FANO_SUM = dict(color=SYSTEM_COLORS[0], ls="-")                                 # their sum, the Fano profile
SECOND = dict(color=SYSTEM_COLORS[1], ls="-")                                   # the spectrum of the second Lambda system
SUM_LW, PART_LW = 1.5, 1.0
SYSTEM_MARKS = (dict(marker="o", ms=3.0, markevery=(0.0, 0.08)), dict(marker="s", ms=3.0, markevery=(0.04, 0.08)))   # a second cue
SYSTEM_HATCH = (None, "////")                                      # beside the color, for the bars of the two systems


def _phase(A):
    """the phase of the response -A in units of pi, continuous along the frequency axis and within [0, 2) at its lower end, so that each
    resonance turns it from 0 to 1 as the frequency crosses it"""
    phi = np.unwrap(np.angle(-A))
    return (phi - 2 * np.pi * np.floor(phi[0] / (2 * np.pi) + 0.25)) / np.pi


def _resonances(f, nu):
    """the amplitude of each dressed state, Eq. (2) of core.spectrum, at the frequencies nu, with its line style and its name: the broad
    ones by their distance from the narrow one, which comes last"""
    lam, res, names = f.poles()
    order = sorted(range(len(lam) - 1), key=lambda j: abs(np.real(lam[j] - lam[-1]))) + [len(lam) - 1]
    styles = FANO_STYLES[:len(lam) - 1] + [FANO_NARROW]
    return [(res[j] / (nu - lam[j]), st, names[j]) for j, st in zip(order, styles)]


def fano_figure(f, images, sources, name, second=None):
    """the Fano profile of the dark state at the optimum (core.spectrum.Fano f), drawn as the sum of its resonances, one per dressed state:
    (a) the modulus and (b) the phase of the amplitude of each resonance and of their sum over the whole spectrum, with the probe transition
    alone; (c, d) the same around the carrier and the motional sidebands; (e) the excitation spectrum S = -2 Im A there, on a logarithmic
    scale, with the values at the carrier and the two sidebands, and, when there is one, that of the second coherent Lambda system"""
    from . import spectrum as SP
    lam, res, names = f.poles()
    S0, MHz, kHz = f.S0, SP.TWO_PI, SP.TWO_PI * 1e-3
    fig, axs = style.figure("two", 15.5, nrows=3, ncols=2)
    gs = axs[2, 0].get_gridspec()
    for ax in axs[2]:
        ax.remove()
    ax5 = fig.add_subplot(gs[2, :])
    (ax1, ax2), (ax3, ax4) = axs[0], axs[1]
    fig.subplots_adjust(left=0.08, right=0.98, bottom=0.06, top=0.86, wspace=0.25, hspace=0.55)
    # (a, b) the whole spectrum
    lo = min(np.real(lam)) - 6 * SP.GAMMA
    hi = max(np.real(lam).max(), f.sideband) + 6 * SP.GAMMA
    nu = np.concatenate([np.linspace(lo, hi, 4000), np.real(lam[-1]) + np.linspace(-5, 5, 801) * (-2 * np.imag(lam[-1]))])
    nu.sort()
    ref = np.real(f.H[0, 0])
    bare = 0.5 * SP.GAMMA / np.abs(nu - ref + 0.5j * SP.GAMMA)        # 2|A|/S_0 of the probe transition alone
    ax1.plot(nu / MHz, bare, color=style.LIGHT, lw=0.9, ls=(0, (1.0, 1.5)))
    total = 0
    for A, st, _ in _resonances(f, nu):
        total = total + A
        ax1.plot(nu / MHz, 2 * np.abs(A) / S0, lw=PART_LW, **st)
        ax2.plot(nu / MHz, _phase(A), lw=PART_LW, **st)
    ax1.plot(nu / MHz, 2 * np.abs(total) / S0, lw=SUM_LW, **FANO_SUM)
    ax2.plot(nu / MHz, _phase(total), lw=SUM_LW, **FANO_SUM)
    w = 2.3 * f.sideband
    for ax in (ax1, ax2):
        ax.axvspan(-w / MHz, w / MHz, color=style.LIGHT, alpha=0.35, lw=0, zorder=0)
        ax.set(xlim=(lo / MHz, hi / MHz), xlabel="probe offset ν/2π (MHz)")
    ax1.set(ylabel="modulus 2|A|/S₀", ylim=(0, 1.15))
    ax2.set(ylabel="phase (π)", ylim=(-0.15, 2.15), yticks=[0, 0.5, 1, 1.5, 2], yticklabels=["0", "0.5", "1", "1.5", "2"])
    ax1.set_title("modulus", fontsize=8)
    ax2.set_title("phase", fontsize=8)
    style.panel(ax1, "a", y=1.05)
    style.panel(ax2, "b", y=1.05)
    # (c, d) around the carrier and the sidebands: the scale of (c) shows the interference, the narrow peak is clipped
    nu = np.linspace(-w, w, 3001)
    terms = _resonances(f, nu)
    total = sum(A for A, _, _ in terms)
    tail = 2 * abs(sum(A[len(nu) // 2] for A, _, _ in terms[:-1])) / S0
    for A, st, _ in terms:
        ax3.plot(nu / kHz, 2 * np.abs(A) / S0, lw=PART_LW, **st)
        ax4.plot(nu / kHz, _phase(A), lw=PART_LW, **st)
    ax3.plot(nu / kHz, 2 * np.abs(total) / S0, lw=SUM_LW, **FANO_SUM)
    ax4.plot(nu / kHz, _phase(total), lw=SUM_LW, **FANO_SUM)
    top = 3.0 * tail
    nu_peak, S_peak = f.peak()
    ax3.text(0.03, 0.96, "narrow peak above the scale:\n2|A|/S₀ = %.2f" % (2 * np.max(np.abs(total)) / S0), transform=ax3.transAxes,
             fontsize=style.TEXT_MIN_PT, ha="left", va="top", bbox=dict(fc="white", ec="none", pad=0.4), zorder=6)
    ax3.set(ylabel="modulus 2|A|/S₀", ylim=(0, top))
    ax4.set(ylabel="phase (π)", ylim=(-0.15, 2.15), yticks=[0, 0.5, 1, 1.5, 2], yticklabels=["0", "0.5", "1", "1.5", "2"])
    # (e) the spectrum
    ax5.plot(nu / kHz, 0.25 * SP.GAMMA ** 2 / ((nu - ref) ** 2 + 0.25 * SP.GAMMA ** 2), color=style.LIGHT, lw=0.9, ls=(0, (1.0, 1.5)))
    S = f.spectrum(nu) / S0
    ax5.plot(nu / kHz, S, lw=SUM_LW, **FANO_SUM)
    if second is not None:
        ax5.plot(nu / kHz, second.spectrum(nu) / second.S0, lw=SUM_LW, **SECOND, **SYSTEM_MARKS[1])
    marks = ((0.0, "carrier"), (f.sideband, "red"), (-f.sideband, "blue"))
    where = {"carrier": ((-5, 0), "right", "center"), "red": ((-5, 1), "right", "bottom"), "blue": ((-5, -4), "right", "top")}
    for x, label in marks:
        y = float(f.spectrum([x])[0] / S0)
        ax5.plot([x / kHz], [y], ls="none", marker="o", ms=3.0, color=SYSTEM_COLORS[0], zorder=5)
        off, ha, va = where[label]
        ax5.annotate(_sci_mpl(y), xy=(x / kHz, y), xytext=off, textcoords="offset points", fontsize=style.TEXT_MIN_PT, ha=ha, va=va,
                     bbox=dict(fc="white", ec="none", pad=0.4), zorder=6)
        ax5.text(x / kHz, 1.02, label, transform=matplotlib.transforms.blended_transform_factory(ax5.transData, ax5.transAxes),
                 fontsize=style.TEXT_MIN_PT, ha="center", va="bottom")
    _, width, _ = f.narrow()
    ax5.add_patch(style.Arrow(((nu_peak - 0.5 * width) / kHz, 0.5 * S_peak / S0), ((nu_peak + 0.5 * width) / kHz, 0.5 * S_peak / S0),
                              head="both", color=SYSTEM_COLORS[0], lw=0.6))
    ax5.set(yscale="log", ylim=(max(1e-7, 0.3 * np.min(S)), 3.0), ylabel="spectrum S(ν)/S₀")
    for ax, letter in ((ax3, "c"), (ax4, "d"), (ax5, "e")):
        for x, _ in marks:
            ax.axvline(x / kHz, color=style.LIGHT, lw=0.6, zorder=0)
        ax.set(xlim=(-w / kHz, w / kHz), xlabel="probe offset ν/2π (kHz)")
        style.panel(ax, letter, y=1.05)                   # above a tick label at the top of the axis
    handles, labels = [], []
    for k, (_, st, nm) in enumerate(_resonances(f, np.array([0.0]))):
        handles.append(Line2D([], [], lw=PART_LW, **st))
        labels.append("resonance %d: %s dressed state, mostly %s" % (k + 1, "narrow" if k == len(lam) - 1 else "broad", nm))
    handles += [Line2D([], [], lw=SUM_LW, **FANO_SUM), Line2D([], [], color=style.LIGHT, lw=0.9, ls=(0, (1.0, 1.5)))]
    labels += ["sum of the resonances, the Fano profile, and in (e) its spectrum", "probe transition alone"]
    if second is not None:
        handles.append(Line2D([], [], lw=SUM_LW, marker="s", ms=3.0, **SECOND))
        labels.append("(e) spectrum of the second Λ system, in units of its own S₀")
    fig.legend(handles, labels, loc="upper center", ncol=2, bbox_to_anchor=(0.5, 1.0), handlelength=2.4, columnspacing=1.6)
    save(fig, images, name, sources)


def _components(f, nu, paths):
    """the components of the amplitude of the Lambda system f at nu, with their line styles and names: with paths, its paths through its
    excited sublevels (core.spectrum.Fano.paths); otherwise its dressed states (Eq. 2 of core.spectrum), the broad ones first"""
    if paths:
        P = f.paths(nu)
        return [(P[k], COMPONENT_LS[k], "path through %s" % f.names[k]) for k in range(len(P))]
    out = []
    for k, (A, st, nm) in enumerate(_resonances(f, nu)):
        narrow = k == len(f.b) - 1
        out.append((A, NARROW_LS if narrow else COMPONENT_LS[min(k, len(COMPONENT_LS) - 1)],
                    "%s resonance, mostly %s" % ("narrow" if narrow else "broad", nm)))
    return out


def interference_figure(f, second, weights, images, sources, name, paths=False):
    """the two Lambda systems of the probe and the control side by side, in the representation of Fano and in the colors of the level
    schemes: the clock system f and the second one, translated by one unit of m (core.spectrum.Fano). (a, b) The modulus and (c, d) the
    phase of the amplitude of each component of each system and of their sum, the components being its dressed states or, with paths, its
    paths through its excited sublevels of F' = 2 and F' = 1; (e) the spectra of the two systems and the sum of their rates weighted by the
    populations of the two systems after 10 ms (weights); (f) the weighted rates at the blue sideband, the carrier and the red sideband.
    Every amplitude and rate is in units of S_0 of the probe transition of f"""
    from . import spectrum as SP
    S0, kHz = f.S0, SP.TWO_PI * 1e-3
    w = 2.3 * f.sideband
    nu = np.linspace(-w, w, 3001)
    style.setup()
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, 16.5 * style.CM))
    gs = fig.add_gridspec(3, 6, height_ratios=[1.0, 0.8, 1.15], left=0.085, right=0.985, bottom=0.065, top=0.835, wspace=1.6, hspace=0.62)
    ax_mod = [fig.add_subplot(gs[0, 0:3]), fig.add_subplot(gs[0, 3:6])]
    ax_ph = [fig.add_subplot(gs[1, 0:3]), fig.add_subplot(gs[1, 3:6])]
    ax_s, ax_b = fig.add_subplot(gs[2, 0:4]), fig.add_subplot(gs[2, 4:6])
    systems = ((f, "clock Λ system"), (second, "second Λ system"))
    marks = ((-f.sideband, "blue"), (0.0, "carrier"), (f.sideband, "red"))
    for k, (g, title) in enumerate(systems):
        color = SYSTEM_COLORS[k]
        total = 0
        for A, ls, _ in _components(g, nu, paths):
            total = total + A
            ax_mod[k].plot(nu / kHz, 2 * np.abs(A) / S0, color=color, ls=ls, lw=PART_LW)
            ax_ph[k].plot(nu / kHz, _phase(A), color=color, ls=ls, lw=PART_LW)
        ax_mod[k].plot(nu / kHz, np.maximum(2 * np.abs(total) / S0, 1e-30), color=color, lw=SUM_LW)
        ax_ph[k].plot(nu / kHz, _phase(total), color=color, lw=SUM_LW)
        ax_mod[k].set_title("%s %s–%s–%s" % (title, g.ground[0], ", ".join(g.names[:-1]), g.ground[1]), fontsize=7.5, color=color)
        ax_mod[k].set(yscale="log", ylim=(1e-5, 5.0), ylabel="modulus 2|A|/S₀")
        ax_mod[k].yaxis.set_major_locator(LogLocator(numticks=7))
        ax_mod[k].yaxis.set_minor_formatter(NullFormatter())
        ax_ph[k].set(ylim=(-0.15, 2.15), yticks=[0, 0.5, 1, 1.5, 2], yticklabels=["0", "0.5", "1", "1.5", "2"],
                     ylabel="phase (π)")
    S = [g.spectrum(nu) / S0 for g, _ in systems]
    p = weights
    for k in range(2):
        ax_s.plot(nu / kHz, np.maximum(S[k], 1e-30), color=SYSTEM_COLORS[k], lw=SUM_LW, **SYSTEM_MARKS[k])
    ax_s.plot(nu / kHz, p[0] * S[0] + p[1] * S[1], color=ME, lw=1.2)
    ax_s.set(yscale="log", ylim=(1e-6, 10.0), ylabel="spectrum S(ν)/S₀")
    ax_s.yaxis.set_major_locator(LogLocator(numticks=8))
    ax_s.yaxis.set_minor_formatter(NullFormatter())
    for ax in ax_mod + ax_ph + [ax_s]:
        for x, _ in marks:
            ax.axvline(x / kHz, color=style.LIGHT, lw=0.6, zorder=0)
        ax.set(xlim=(-w / kHz, w / kHz), xlabel="probe offset ν/2π (kHz)")
    for x, label in marks:
        ax_s.text(x / kHz, 1.02, label, transform=matplotlib.transforms.blended_transform_factory(ax_s.transData, ax_s.transAxes),
                  fontsize=style.TEXT_MIN_PT, ha="center", va="bottom")
    # (f) the weighted rates at the three motional frequencies: what each system gives to the cooling and to the heating
    at = [x for x, _ in marks]
    vals = [[p[k] * float(g.spectrum([x])[0]) / S0 for x in at] for k, (g, _) in enumerate(systems)]
    rows = np.arange(3)[::-1]
    h = 0.26
    for k in range(2):
        ax_b.barh(rows + (1 - k) * h, vals[k], height=h, left=1e-7, color=SYSTEM_COLORS[k], hatch=SYSTEM_HATCH[k], edgecolor="white",
                  linewidth=0)
    ax_b.barh(rows - h, [vals[0][i] + vals[1][i] for i in range(3)], height=h, left=1e-7, color=ME)
    for k_, (label, y) in enumerate((("clock", rows[0] + h), ("second", rows[0]), ("sum", rows[0] - h))):   # the order in each group
        v = [vals[0][0], vals[1][0], vals[0][0] + vals[1][0]][k_]
        ax_b.text(v * 1.6, y, label, fontsize=style.TEXT_MIN_PT, va="center", ha="left")
    ax_b.set(xscale="log", xlim=(1e-6, 10.0), xlabel="weighted rate pS/S₀", yticks=rows, yticklabels=[lab for _, lab in marks],
             ylim=(-0.6, 2.6), ylabel="motional transition")
    ax_b.xaxis.set_major_locator(LogLocator(numticks=4))
    ax_b.xaxis.set_minor_formatter(NullFormatter())
    for ax, letter in zip(ax_mod + ax_ph + [ax_s, ax_b], "abcdef"):
        style.panel(ax, letter, y=1.05)
    kind = (("sum of the two paths", "path through F′ = 2", "path through F′ = 1") if paths else
            ("sum of the two resonances", "broad resonance, mostly the excited sublevel", "narrow resonance, mostly the F = 2 sublevel"))
    neutral = style.MUTED
    handles = [Line2D([], [], color=neutral, lw=SUM_LW), Line2D([], [], color=neutral, lw=PART_LW, ls=COMPONENT_LS[0]),
               Line2D([], [], color=neutral, lw=PART_LW, ls=COMPONENT_LS[1] if paths else NARROW_LS),
               Line2D([], [], color=SYSTEM_COLORS[0], lw=SUM_LW, marker="o", ms=3.0),
               Line2D([], [], color=SYSTEM_COLORS[1], lw=SUM_LW, marker="s", ms=3.0),
               Line2D([], [], color=ME, lw=1.2)]
    labels = list(kind) + ["clock Λ system, population %.2f after 10 ms" % p[0], "second Λ system, population %.2f after 10 ms" % p[1],
                           "(e, f) the two rates weighted by the populations and added"]
    fig.legend(handles, labels, loc="upper center", ncol=2, bbox_to_anchor=(0.5, 1.0), handlelength=2.6, columnspacing=1.6)
    save(fig, images, name, sources)


def _sci_mpl(x):
    """x as 1.2 × 10⁻³ for a figure label, or with three decimals from 0.01"""
    if x >= 0.01:
        return "%.3f" % x
    m, e = ("%.1e" % x).split("e")
    return "%s × 10$^{%d}$" % (m, int(e))


# the field ----------------------------------------------------------------------------------------------------------------------------------


def axial_scan(field):
    """the axial scans of core.manifold.run_field merged into one sorted array of (B, <n>), finite values only"""
    rows = {round(r["B_G"], 6): r["n_10ms"] for name in ("wide", "near", "fine", "finest") for r in field.get(name, [])}
    a = np.array(sorted(rows.items()))
    return a[np.isfinite(a[:, 1])]


def field_figure(field, clock_field_G, images, sources, name):
    """<n> after 10 ms at the settings of the optimum against the magnetic field (core.manifold.run_field): (a) along the axis, the scans
    merged, with the clock field of chapter 5 of either sign; (b) along the axis within +-30 mG of the optimum, in steps of 1 mG;
    (c) against a transverse field; (d) averaged over a quasi-static Gaussian field noise, against its rms. In (b) to (d), the same with
    the tones held at their frequencies at the optimum (core.manifold.run_field_fixed), when computed. The transverse field and the isotropic
    noise are drawn only when computed with the coherent model of a tilted field (core.pages.tilt_coherent); otherwise the figure is one
    row, (a), (b) and the averages over the noise along the axis as (c)"""
    from .pages import tilt_coherent
    tilt = tilt_coherent(field)
    if tilt:
        fig, axes = style.figure("two", 11.0, ncols=2, nrows=2)
        fig.subplots_adjust(left=0.09, right=0.98, bottom=0.09, top=0.86 if "fixed" in field else 0.88, wspace=0.28, hspace=0.42)
        (ax1, ax2), (ax3, ax4) = axes
    else:
        fig, axes = style.figure("two", 6.6, ncols=3, nrows=1)
        fig.subplots_adjust(left=0.07, right=0.98, bottom=0.18, top=0.76 if "fixed" in field else 0.80, wspace=0.42)
        (ax1, ax2, ax4), ax3 = axes, None
    B0 = field["B_opt_G"]
    a = axial_scan(field)
    n0 = float(np.interp(B0, a[:, 0], a[:, 1]))
    star = dict(ls="none", marker="*", ms=7, mfc="white", mec=ME, mew=0.8, zorder=5)
    ax1.plot(a[:, 0], a[:, 1], color=ME, lw=1.0)
    w = np.array([[r["B_G"], r["n_10ms"]] for r in field["wide"]])
    ax1.plot(w[:, 0], w[:, 1], ls="none", marker="o", ms=2.0, color=ME)
    ax1.plot([B0], [n0], **star)
    ax1.axvline(clock_field_G, color=style.LIGHT, lw=0.8, ls=(0, (1.0, 1.5)), zorder=0)   # stationary for this sign of the field only
    ax1.set(yscale="log", xlabel="axial field B (G)", ylabel="⟨n⟩ after 10 ms", xlim=(w[0, 0], w[-1, 0]))
    style.panel(ax1, "a")
    fixed = field.get("fixed")
    held = dict(color=ME, lw=0.9, ls=DASHDOT)
    f = np.array([[r["B_G"], r["n_10ms"]] for r in field["finest"]])
    f = f[np.isfinite(f[:, 1])]
    ax2.plot(1e3 * (f[:, 0] - B0), f[:, 1], color=ME, lw=1.0, marker="o", ms=1.2)
    if fixed:
        h = np.array([[r["B_G"], r["n_10ms"]] for r in fixed["finest"]])
        h = h[np.isfinite(h[:, 1])]
        ax2.plot(1e3 * (h[:, 0] - B0), h[:, 1], **held)
    ax2.plot([0.0], [n0], **star)
    ax2.set(yscale="log", xlabel=r"$B - B_\mathrm{opt}$ (mG)", ylabel="⟨n⟩ after 10 ms", xlim=(1e3 * (f[0, 0] - B0), 1e3 * (f[-1, 0] - B0)))
    style.panel(ax2, "b")
    if tilt:
        t = np.array([[r["B_t_mG"], r["n_10ms"]] for r in field["transverse"]])
        ax3.plot(t[1:, 0], t[1:, 1], color=ME, lw=1.0, marker="o", ms=2.0)
        if fixed:
            ax3.plot([r["B_t_mG"] for r in fixed["transverse"]][1:], [r["n_10ms"] for r in fixed["transverse"]][1:], **held)
        ax3.axhline(t[0, 1], color=style.LIGHT, lw=0.8, ls=(0, (1.0, 1.5)), zorder=0)
        ax3.set(xscale="log", yscale="log", xlabel=r"transverse field $B_\mathrm{t}$ (mG)", ylabel="⟨n⟩ after 10 ms", xlim=(t[1, 0], t[-1, 0]))
        style.panel(ax3, "c")
    kinds = (("axial", "o"), ("isotropic", "s")) if tilt else (("axial", "o"),)
    noise = "d" if tilt else "c"
    styles = {"optimum": "-", "other": style.DASHED}
    for point, d in field["noise"].items():
        sig = np.array([r["sigma_mG"] for r in d["averages"]])
        for kind, marker in kinds:
            ax4.plot(sig, [r[kind] for r in d["averages"]], color=ME if point == "optimum" else PREVIOUS, lw=1.0, ls=styles[point],
                     marker=marker, ms=2.5, mfc="white" if kind == "isotropic" else None)
    if fixed:
        sig = [r["sigma_mG"] for r in fixed["averages"]]
        for kind, marker in kinds:
            ax4.plot(sig, [r[kind] for r in fixed["averages"]], marker=marker, ms=2.5, mfc="white" if kind == "isotropic" else None, **held)
    ax4.axhline(n0, color=style.LIGHT, lw=0.8, ls=(0, (1.0, 1.5)), zorder=0)
    ax4.set(xscale="log", yscale="log", xlabel="rms of the field noise (mG)" if tilt else "rms of the axial noise (mG)",
            ylabel="mean ⟨n⟩ after 10 ms")
    for ax in (ax2, ax3, ax4) if tilt else (ax2, ax4):
        _clear_top_log(ax)
    style.panel(ax4, noise)
    handles = [Line2D([], [], color=ME, lw=1.0), Line2D([], [], **star), Line2D([], [], color=style.LIGHT, lw=0.8, ls=(0, (1.0, 1.5)))]
    labels = ["tones re-tuned at each field" if fixed else "⟨n⟩ at the optimum settings", "optimum",
              "(a) clock field, +%.3f G, and (c, d) unperturbed" % clock_field_G if tilt else "(a) clock field, +%.3f G, and (c) without noise" % clock_field_G]
    if tilt:
        handles += [Line2D([], [], color=ME, lw=1.0, marker="o", ms=2.5), Line2D([], [], color=ME, lw=1.0, marker="s", ms=2.5, mfc="white")]
        labels += ["(d) axial noise", "(d) isotropic noise"]
    if fixed:
        handles.insert(1, Line2D([], [], **held))
        labels.insert(1, "(%s) tones held as at the optimum" % ("b–d" if tilt else "b, c"))
    if "other" in field["noise"]:
        handles.append(Line2D([], [], color=PREVIOUS, lw=1.0, ls=style.DASHED))
        labels.append("(%s) the other optimum, B = %.2f G" % (noise, field["noise"]["other"]["B_G"]))
    fig.legend(handles, labels, loc="upper center", ncol=3, bbox_to_anchor=(0.5, 1.0), handlelength=2.0, columnspacing=1.0)
    save(fig, images, name, sources)


def _clear_top_log(ax, room=0.12):
    """raises the top of the logarithmic y range of ax until every labeled tick lies at least the fraction room of the range, in the logarithm,
    below it, so that the tick labels stay clear of the panel label above the top left corner"""
    fig = ax.figure
    for _ in range(6):
        fig.canvas.draw()
        lo, hi = np.log10(ax.get_ylim())
        labeled = [t.get_loc() for t in ax.yaxis.get_major_ticks() + ax.yaxis.get_minor_ticks()
                   if t.label1.get_visible() and t.label1.get_text() and lo <= np.log10(t.get_loc()) <= hi]
        if not labeled or hi - np.log10(max(labeled)) >= room * (hi - lo):
            return
        ax.set_ylim(top=10 ** (hi + room * (hi - lo)))


# the cloud ----------------------------------------------------------------------------------------------------------------------------------
def _clear_top(ax, room=0.1):
    """raises the top of the linear y range of ax until its highest tick lies at least the fraction room of the range below it, so that
    the tick label stays clear of the panel label above the top left corner"""
    for _ in range(4):
        lo, hi = ax.get_ylim()
        ticks = [t for t in ax.get_yticks() if lo <= t <= hi]
        if not ticks or hi - max(ticks) >= room * (hi - lo):
            return
        ax.set_ylim(lo, max(ticks) + room / (1 - room) * (max(ticks) - lo))


def sites_figure(sites, images, sources, name, mark=None):
    """the cloud of chapter 8 (core.cloud.run_sites): (a) <n> after 10 ms against the distance from the axis at the optimum, with the
    795 nm intensity of the axis at every radius, and at the optimum of the previous chapter when computed; (b) the offset epsilon(r) of the
    narrow resonance from the local red sideband in the closed form (core.cloud.local_resonance) for the same three, with the half-width of
    the narrow resonance at the optimum; (c) the radial distribution of each start, Eq. (1) of core.cloud. The cut of the cloud in
    every panel. With mark, the name of what the chapter adds (core.style.annotate): in (b), the radius r+ where the narrow resonance meets
    the red sideband and the cut of the cloud, outlined"""
    from . import parameters as par
    fig, (ax1, ax2, ax3) = style.figure("two", 7.0, ncols=3)
    fig.subplots_adjust(left=0.07, right=0.985, bottom=0.17, top=0.78, wspace=0.42)
    rows, uniform, prev = sites["sites"], sites["uniform"], sites.get("previous", {}).get("sites")
    r = np.array([q["r_um"] for q in rows])
    xlim = (0, sites["grid_um"][-1])
    cut = dict(color=style.LIGHT, lw=0.8, ls=(0, (1.0, 1.5)))
    previous = dict(color=PREVIOUS, lw=1.0, ls=(0, (6, 2)))
    ax1.plot(r, [q["n_10ms"] for q in rows], color=ME, lw=1.0, marker="o", ms=2.5)
    ax1.plot(r, [q["n_10ms"] for q in uniform], color=ME, lw=1.0, ls=DASHDOT)
    if prev:
        ax1.plot([q["r_um"] for q in prev], [q["n_10ms"] for q in prev], marker="o", ms=2.5, mfc="white", mec=PREVIOUS, mew=0.8, **previous)
    ax1.axvline(sites["r_cut_um"], **cut)
    ax1.set(yscale="log", xlabel="distance from the axis r (µm)", ylabel="⟨n⟩ after 10 ms", xlim=xlim)
    eps = np.array([q["epsilon_kHz"] for q in rows])
    half = 0.5 * np.array([q["gamma_plus_kHz"] for q in rows])
    ax2.fill_between(r, -half, half, color=CF, alpha=0.18, lw=0)
    ax2.axhline(0.0, color=style.LIGHT, lw=0.8)
    ax2.plot(r, eps, color=CF, lw=1.0, ls=style.LINESTYLE["closed form"])
    ax2.plot(r, [q["epsilon_kHz"] for q in uniform], color=CF, lw=1.0, ls=DASHDOT)
    if prev:
        ax2.plot([q["r_um"] for q in prev], [q["epsilon_kHz"] for q in prev], **previous)
    ax2.axvline(sites["r_cut_um"], **cut)
    values = np.concatenate([eps, half, -half, [q["epsilon_kHz"] for q in uniform]] + ([[q["epsilon_kHz"] for q in prev]] if prev else []))
    lo, hi = values.min(), values.max()
    ax2.set(xlabel="distance from the axis r (µm)", ylabel="ε(r)/2π (kHz)", xlim=xlim, ylim=(lo - 0.05 * (hi - lo), hi + 0.05 * (hi - lo)))
    _clear_top(ax2)
    g = np.array(sites["grid_um"])
    styles = {"colder": (0, (1.0, 1.5)), "default": "-", "hotter": style.DASHED}
    for start in sorted(sites["distributions"], key=lambda k: par.STARTS[k][0]):          # from the lowest initial temperature
        ax3.plot(g, sites["distributions"][start]["P"], color=ME, lw=1.0, ls=styles.get(start, "-"), label="%g/%g µK" % par.STARTS[start])
    ax3.axvline(sites["r_cut_um"], **cut)
    top = max(max(d["P"]) for d in sites["distributions"].values())
    ax3.set(xlabel="distance from the axis r (µm)", ylabel="P(r) (1/µm)", xlim=xlim, ylim=(0, 1.75 * top))  # space for the legend
    ax3.legend(loc="upper left", handlelength=1.8)                          # the starts, left of the cut
    for ax, letter in zip((ax1, ax2, ax3), "abc"):
        style.panel(ax, letter)
    # the legend fills its two columns in turn, so that each row pairs an entry with its counterpart
    left = [(Line2D([], [], color=ME, lw=1.0, marker="o", ms=2.5), "(a) optimum of this chapter"),
            (Line2D([], [], color=CF, lw=1.0, ls=style.LINESTYLE["closed form"]), "(b) optimum of this chapter, closed form")]
    right = [(Line2D([], [], color=ME, lw=1.0, ls=DASHDOT), "(a) the same with the 795 nm intensity of the axis at every radius"),
             (Line2D([], [], color=CF, lw=1.0, ls=DASHDOT), "(b) the same, closed form")]
    if prev:
        left.append((Line2D([], [], marker="o", ms=2.5, mfc="white", mec=PREVIOUS, mew=0.8, **previous), "(a, b) optimum of the previous chapter"))
        right.append((Line2D([], [], **cut), "cut of the cloud, where the depth falls to a tenth"))
    else:
        left.append((Line2D([], [], **cut), "cut of the cloud, where the depth falls to a tenth"))
    handler = {}
    if mark:
        key, entry, handler = style.legend_entry(wrap=70)
        right.append((key, entry))
        fig.subplots_adjust(top=0.66)                     # space for the fourth row of the legend
    while len(left) < len(right):                         # an empty entry, so that each row still pairs an entry with its counterpart
        left.append((Line2D([], [], lw=0), ""))
    handles, labels = zip(*(left + right))
    fig.legend(handles, labels, loc="upper center", ncol=2, bbox_to_anchor=(0.5, 1.0), handlelength=2.4, columnspacing=2.0, handler_map=handler)
    if mark:
        fig.canvas.draw()
        to, px = ax2.transData.transform, fig.dpi / 72
        k = int(np.argmin(np.abs(eps)))                   # the radius where the narrow resonance meets the red sideband
        cross = [i for i in range(len(eps) - 1) if eps[i] * eps[i + 1] <= 0]
        r_plus = (r[cross[0]] - eps[cross[0]] * (r[cross[0] + 1] - r[cross[0]]) / (eps[cross[0] + 1] - eps[cross[0]])) if cross else r[k]
        x, y = to((r_plus, 0.0))
        (_, y0), (_, y1) = to((sites["r_cut_um"], ax2.get_ylim()[0])), to((sites["r_cut_um"], ax2.get_ylim()[1]))
        xc = to((sites["r_cut_um"], 0.0))[0]
        style.annotate(ax2, [style.stadium(x - 9 * px, y - 7 * px, x + 9 * px, y + 7 * px),
                             style.stadium(xc - 4 * px, y0 + 4 * px, xc + 4 * px, y1 - 4 * px)], mark)
    save(fig, images, name, sources)


def orbits_figure(orbits, images, sources, name, start="default", mark=None):
    """the radial motion of chapter 9 (core.orbits.run_orbits) at the optimum of the start: (a) the stationary <n> and <n> after 10 ms of an
    atom at rest against its distance from the axis; (b) <n>(t) of the cloud, moving and at rest; (c) <n>(t) of one atom on the outermost of
    the example orbits, with the stationary <n> of the site where it is; (d) <n> after 10 ms of each orbit, moving and at rest. With mark,
    the name of what the chapter adds (core.style.annotate): in (c), one passage of the atom through the region of best cooling, outlined"""
    MOVING = style.OKABE_ITO["blue"]                       # the moving atoms, the model of this chapter, as for its optimum in Fig. 3
    d = orbits["starts"][start]
    fig, axs = style.figure("two", 11.0, nrows=2, ncols=2)
    fig.subplots_adjust(left=0.08, right=0.98, bottom=0.09, top=0.95, wspace=0.26, hspace=0.45)
    (ax1, ax2), (ax3, ax4) = axs
    r = np.array([q["r_um"] for q in d["local"]])
    ax1.plot(r, [q["n_s"] for q in d["local"]], color=ME, lw=1.0, marker="o", ms=2.5, label="stationary")
    ax1.plot(r, [q["n_10ms"] for q in d["local"]], color=ME, lw=1.0, ls=style.DASHED, label="after 10 ms")
    ax1.set(yscale="log", xlabel="distance from the axis r (µm)", ylabel="⟨n⟩ of an atom at rest", xlim=(0, orbits["cut_um"]))
    ax1.legend(loc="upper center")
    t = np.array(orbits["times_us"]) * 1e-3
    ax2.plot(t, d["n_t"], color=MOVING, lw=1.2, label="moving")
    ax2.plot(t, d["frozen_n_t"], color=ME, lw=1.0, ls=style.DASHED, label="at rest at the starting positions")
    ax2.set(xscale="log", yscale="log", xlabel="time (ms)", ylabel="⟨n⟩ of the cloud", xlim=(t[0], t[-1]))
    ax2.legend(loc="lower left")
    e = d["examples"][-1]
    te = np.array(e["times_us"]) * 1e-3
    ax3.plot(te, e["n_s"], color=ME, lw=0.7, label="stationary ⟨n⟩ of the site where the atom is")
    ax3.plot(te, e["n"], color=MOVING, lw=1.2, label="⟨n⟩ of the atom")
    ax3.set(yscale="log", xlabel="time (ms)", ylabel="⟨n⟩", xlim=(0, te[-1]))
    low, high = ax3.get_ylim()
    ax3.set_ylim(low, high * (30 if mark is None else 3000))   # room above the curves for the legend
    handles, labels = ax3.get_legend_handles_labels()
    handler = {}
    if mark:
        key, entry, handler = style.legend_entry(wrap=46)
        handles, labels = handles + [key], labels + [entry]
    ax3.legend(handles, labels, loc="upper right", handler_map=handler)
    rows = d["orbits"]
    rmax = [q["r_max_um"] for q in rows]
    ax4.plot(rmax, [q["n_10ms"] for q in rows], ls="none", marker="o", ms=3.0, color=MOVING, label="moving")
    ax4.plot(rmax, [q["frozen_10ms"] for q in rows], ls="none", marker="o", ms=3.0, mfc="white", mec=ME, mew=0.8,
             label="at rest at the starting positions")
    ax4.set(yscale="log", xlabel="largest distance of the orbit from the axis (µm)", ylabel="⟨n⟩ after 10 ms", xlim=(0, orbits["cut_um"]))
    ax4.legend(loc="upper left")
    for ax, letter in zip((ax1, ax2, ax3, ax4), "abcd"):
        style.panel(ax, letter, y=1.05)
    if mark:                       # the first deep passage of the atom through the region of best cooling, after the first tenth of the time
        fig.canvas.draw()
        ns = np.array(e["n_s"], float)
        late = te > 0.1 * te[-1]
        i0 = int(np.flatnonzero(late)[np.argmin(ns[late][:max(2, late.sum() // 3)])])
        cut = np.sqrt(ns[i0] * ns[late].max())
        lo_, hi_ = i0, i0
        while lo_ > 0 and ns[lo_ - 1] < cut:
            lo_ -= 1
        while hi_ < len(ns) - 1 and ns[hi_ + 1] < cut:
            hi_ += 1
        pts = ax3.transData.transform(np.column_stack([te[lo_:hi_ + 1], ns[lo_:hi_ + 1]]))
        pad = 4.0 * fig.dpi / 72
        style.annotate(ax3, [style.stadium(*(pts.min(0) - pad), *(pts.max(0) + pad))], mark)
    save(fig, images, name, sources)


# the quantum trajectories of chapter 10 ------------------------------------------------------------------------------------------------------
TRAJ = style.OKABE_ITO["blue"]                  # the trajectories with the radial recoil, the model of chapter 10
BARE = style.COLOR["reduced recoil"]            # the trajectories without the radial recoil


def _band(ax, t, m, e, color, lw=1.2, ls="-"):
    """a curve with its standard error as a band"""
    m, e = np.asarray(m, float), np.asarray(e, float)
    ax.fill_between(t, m - e, m + e, color=color, alpha=0.25, lw=0)
    ax.plot(t, m, color=color, lw=lw, ls=ls)


def trajectory_optimum_figure(opt, images, sources, previous=None, previous_here=None, name="fig4_optimum"):
    """the optimum of the trajectories (core.trajectories.run_optimum): (a) <n>(t) to 20 ms with its standard error and its mean over the
    late window, and the previous chapter's optimum in its own model (previous: (label, optimum dict)) and in the trajectories (previous_here:
    (label, dict of times_us, n_t, sem_t)); (b) the relative change of <n> after 10 ms at each neighbor of the last center of the search,
    with the standard error of the paired difference"""
    fig, axs = style.figure("two", 6.6, ncols=2)
    fig.subplots_adjust(left=0.08, right=0.98, bottom=0.17, top=0.9, wspace=0.28)
    ax = axs[0]
    t = np.array(opt["times_us"]) * 1e-3
    _band(ax, t, opt["n_t"], opt["sem_t"], TRAJ)
    handles, labels = [Line2D([], [], color=TRAJ, lw=1.2)], ["optimum"]
    if "n_late" in opt:
        w0, w1 = np.array(opt["late_us"]) * 1e-3
        ax.plot([w0, w1], [opt["n_late"]] * 2, color=style.INK, lw=0.9, ls=DOTTED)
        handles.append(Line2D([], [], color=style.INK, lw=0.9, ls=DOTTED))
        labels.append("its mean over %g to %g ms" % (w0, w1))
    if previous_here is not None:
        label, here = previous_here
        _band(ax, np.array(here["times_us"]) * 1e-3, here["n_t"], here["sem_t"], PREVIOUS, lw=1.0, ls=DASHDOT)
        handles.append(Line2D([], [], color=PREVIOUS, lw=1.0, ls=DASHDOT))
        labels.append(label)
    if previous is not None:
        label, prev = previous
        ax.plot(np.array(prev["times_us"]) * 1e-3, prev["n_t"], color=PREVIOUS, lw=1.0, ls=(0, (6, 2)))
        handles.append(Line2D([], [], color=PREVIOUS, lw=1.0, ls=(0, (6, 2))))
        labels.append(label)
    shown = [v for line in ax.get_lines() for v in np.asarray(line.get_ydata(), float).ravel() if np.isfinite(v) and v > 0]
    ax.set(yscale="log", xlim=(0, t[-1]), ylim=(0.5 * min(shown), 4.0 * max(shown)), xlabel="time (ms)", ylabel="⟨n⟩")
    ax.legend(handles, labels, loc="upper right")
    ax = axs[1]
    last = opt["search"]["iterations"][-1]
    coords = sorted({p["coordinate"] for p in last["points"]})
    symbol = {0: "Δ", 1: "Ω$_p$/Ω$_c$", 2: "ε", 3: "δ$_\\mathrm{eff}$", 6: "B"}
    for p in last["points"]:
        x = coords.index(p["coordinate"]) + 0.12 * p["sign"]
        mark = dict(marker="^", mfc=TRAJ) if p["sign"] > 0 else dict(marker="v", mfc="white")
        ax.errorbar([x], [100 * p["difference"] / last["n_10ms"]], yerr=[100 * p["difference_sem"] / last["n_10ms"]], color=TRAJ, ms=3.5,
                    mec=TRAJ, lw=0, elinewidth=0.8, capsize=2, **mark)
    ax.axhline(0.0, color=style.LIGHT, lw=0.8)
    ax.set(xticks=range(len(coords)), xticklabels=[symbol.get(i, str(i)) for i in coords], xlim=(-0.6, len(coords) - 0.4),
           xlabel="coordinate of the search", ylabel="change of ⟨n⟩ after 10 ms (%)")
    low, high = ax.get_ylim()
    ax.set_ylim(low, high + 0.45 * (high - low))         # room above the points for the legend
    ax.legend([Line2D([], [], color=TRAJ, marker="^", ms=3.5, lw=0), Line2D([], [], color=TRAJ, marker="v", ms=3.5, mfc="white", lw=0)],
              ["one step up", "one step down"], loc="upper right", ncol=2)
    for ax, letter in zip(axs, "ab"):
        style.panel(ax, letter, y=1.04)
    save(fig, images, name, sources)


def smooth_map(ax, D, R, grid, norm, error=None):
    """the map of <n> over the detuning and the probe ratio: a smooth surface through the values computed (core.curves.surface), its contours and dots where the values were computed. The contours lie at the powers of ten,
    and also at 2 and 5 times them in a map of less than two decades. A contour has its number at its middle if it is long enough"""
    x, y, z = curves.surface(D, R, grid, error)
    mesh = ax.pcolormesh(x, y, 10 ** z, norm=norm, cmap="cividis", shading="gouraud", rasterized=True)
    ax.set(xscale="log", yscale="log")
    steps = (1.0, 2.0, 5.0) if np.ptp(z) < 2.0 else (1.0,)
    levels = [np.log10(s * 10.0 ** k) for k in range(-6, 1) for s in steps if z.min() < np.log10(s * 10.0 ** k) < z.max()]
    if levels:
        cs = ax.contour(x, y, z, levels=levels, colors="white", linewidths=0.7, linestyles="solid")
        size = np.array([np.log(x[-1] / x[0]), np.log(y[-1] / y[0])])
        middle = []
        for segments in cs.allsegs:
            best = max(segments, key=lambda q: np.hypot(*(np.diff(np.log(q), axis=0) / size).T).sum(), default=None)
            if best is not None:
                along = np.concatenate([[0.0], np.cumsum(np.hypot(*(np.diff(np.log(best), axis=0) / size).T))])
                at = best[int(np.searchsorted(along, 0.5 * along[-1]))]
                place = np.log(at / np.array([x[0], y[0]])) / size
                if along[-1] > 0.35 and place.min() > 0.05 and place.max() < 0.95:
                    middle.append(tuple(at))
        say = lambda v: "%g" % float("%.1g" % 10 ** v) if v > -3.5 else "10$^{%d}$" % round(v)
        ax.clabel(cs, fmt={v: say(v) for v in cs.levels}, fontsize=style.TEXT_MIN_PT, inline=True, inline_spacing=2, manual=middle)
    ax.plot(*(v.ravel() for v in np.meshgrid(D, R)), ls="none", marker="o", ms=1.1, color="white", mew=0, alpha=0.7)
    return mesh


def trajectory_map_figure(m, opt, images, sources, name="fig3_map"):
    """the map of the trajectories (core.trajectories.run_map): (a) <n> after 10 ms over the detuning and the probe ratio around the optimum
    (star); (b) the same points against the quasi-static description of chapter 9 at the same settings, with their standard errors and the
    line of equal values"""
    D, R = np.array(m["detunings"]), np.array(m["ratios"])
    grid = np.full((len(R), len(D)), np.nan)
    for p in m["points"]:
        grid[R.tolist().index(p["ratio"]), D.tolist().index(p["Delta_MHz"])] = p["n_10ms"]
    fig, axs = style.figure("two", 7.0, ncols=2)
    fig.subplots_adjust(left=0.08, right=0.97, bottom=0.17, top=0.9, wspace=0.55)
    ax = axs[0]
    norm = LogNorm(vmin=10 ** np.floor(np.log10(np.nanmin(grid))), vmax=10 ** np.ceil(np.log10(np.nanmax(grid))))
    mesh = smooth_map(ax, D, R, grid, norm, float(np.median([p["sem"] / p["n_10ms"] for p in m["points"]])))
    s = opt["settings"]
    ax.plot([s["Delta_MHz"]], [s["ratio"]], marker="*", ms=9, mfc="white", mec=style.INK, mew=0.8, ls="none")
    ax.set(xscale="log", yscale="log", xlabel="detuning Δ/2π (MHz)", ylabel="probe ratio Ω$_p$/Ω$_c$")
    for axis in (ax.xaxis, ax.yaxis):
        axis.set_major_locator(LogLocator(base=10, subs=(1.0, 2.0, 5.0)))
        axis.set_major_formatter(FuncFormatter(lambda v, _: "%g" % v))
        axis.set_minor_formatter(NullFormatter())
    fig.colorbar(mesh, ax=ax, fraction=0.08, pad=0.03).set_label("⟨n⟩ after 10 ms")
    ax = axs[1]
    pairs = [p for p in m["points"] if np.isfinite(p["n_10ms_qs"])]
    x = np.array([p["n_10ms_qs"] for p in pairs])
    y = np.array([p["n_10ms"] for p in pairs])
    e = np.array([p["sem"] for p in pairs])
    ax.errorbar(x, y, yerr=e, ls="none", marker="o", ms=2.8, color=TRAJ, elinewidth=0.7, capsize=1.5)
    at = [k for k, p in enumerate(pairs) if np.isclose(p["Delta_MHz"], s["Delta_MHz"]) and np.isclose(p["ratio"], s["ratio"])]
    if at:
        ax.plot(x[at], y[at], marker="*", ms=9, mfc="white", mec=style.INK, mew=0.8, ls="none")
    lo, hi = 0.7 * min(x.min(), y.min()), 1.4 * max(x.max(), y.max())
    ax.plot([lo, hi], [lo, hi], color=style.LIGHT, lw=0.8, ls=style.DASHED)
    ax.set(xscale="log", yscale="log", xlim=(lo, hi), ylim=(lo, hi), xlabel="⟨n⟩ after 10 ms, quasi-static, chapter 9",
           ylabel="⟨n⟩ after 10 ms, trajectories")
    for ax, letter in zip(axs, "ab"):
        style.panel(ax, letter, y=1.04)
    save(fig, images, name, sources)


def quasistatic_figure(fixed, previous, qs, qs_orbits, images, sources, name="fig2_check"):
    """the tests of chapter 10: (a) <n>(t) of atoms at rest, the trajectories (fixed.json) against the master equation of chapter 8 at their
    radius; (b) <n>(t) of the cloud at the optimum of chapter 9: the quasi-static description of chapter 9 (qs, its optimum), and the
    trajectories without and with the radial recoil (previous.json); (c) <n> after 10 ms of each orbit, the same three"""
    fig, axs = style.figure("two", 6.6, ncols=3)
    fig.subplots_adjust(left=0.07, right=0.99, bottom=0.19, top=0.76, wspace=0.42)
    ax = axs[0]
    t = np.array(fixed["times_us"]) * 1e-3
    for a, ls in zip(fixed["atoms"], ("-", DASHDOT)):
        _band(ax, t, a["mean"], a["sem"], TRAJ, lw=1.0, ls=ls)
        ax.plot(t, a["master"], color=ME, lw=0.8, ls=DOTTED)
    ax.set(xscale="log", yscale="log", xlabel="time (ms)", ylabel="⟨n⟩ of an atom at rest", xlim=(t[0], t[-1]))
    ax = axs[1]
    tq = np.array(qs["times_us"]) * 1e-3
    keep = tq > 0
    ax.plot(tq[keep], np.array(qs["n_t"])[keep], color=PREVIOUS, lw=1.0, ls=(0, (6, 2)))
    tp = np.array(previous["times_us"]) * 1e-3
    for key, color in (("without_recoil", BARE), ("with_recoil", TRAJ)):
        _band(ax, tp, previous[key]["n_t"], previous[key]["sem_t"], color, lw=1.0)
    ax.set(xscale="log", yscale="log", xlabel="time (ms)", ylabel="⟨n⟩ of the cloud", xlim=(tp[0], tp[-1]))
    ax = axs[2]
    rmax = np.array([q["r_max_um"] for q in qs_orbits["orbits"]])
    ax.plot(rmax, [q["n_10ms"] for q in qs_orbits["orbits"]], ls="none", marker="o", ms=3.5, mfc="white", mec=PREVIOUS, mew=0.8)
    for key, color, dx in (("without_recoil", BARE, -0.12), ("with_recoil", TRAJ, 0.12)):
        rows = previous[key]["orbits"]
        ax.errorbar(rmax + dx, [q["n_10ms"] for q in rows], yerr=[q["sem"] for q in rows], ls="none", marker="o", ms=2.5, color=color,
                    elinewidth=0.7, capsize=1.5)
    ax.set(yscale="log", xlabel="largest radius of the orbit (µm)", ylabel="⟨n⟩ after 10 ms")
    for ax, letter in zip(axs, "abc"):
        style.panel(ax, letter, y=1.05)
    r = [a["r_um"] for a in fixed["atoms"]]
    handles = [Line2D([], [], color=TRAJ, lw=1.0), Line2D([], [], color=TRAJ, lw=1.0, ls=DASHDOT), Line2D([], [], color=ME, lw=0.8, ls=DOTTED),
               Line2D([], [], color=PREVIOUS, lw=1.0, ls=(0, (6, 2)), marker="o", ms=3.5, mfc="white", mec=PREVIOUS),
               Line2D([], [], color=BARE, lw=1.0, marker="o", ms=2.5), Line2D([], [], color=TRAJ, lw=1.0, marker="o", ms=2.5)]
    labels = ["trajectories at rest, r = %.1f µm" % r[0], "trajectories at rest, r = %.1f µm" % r[1], "master equation of chapter 8",
              "quasi-static, chapter 9", "trajectories without the radial recoil", "trajectories with the radial recoil"]
    fig.legend(handles, labels, loc="upper center", ncol=3, bbox_to_anchor=(0.5, 1.02), handlelength=2.6, columnspacing=1.2)
    save(fig, images, name, sources)


def rest_figure(fixed, images, sources, name):
    """the trajectories of atoms at rest against the master equation of chapter 8 at their radius (fixed.json), for the validation of
    chapter 10: (a) the mean of the trajectories over the master equation against time, with its standard error (band); (b) their difference
    in standard errors, with the band of two standard errors (dotted)"""
    fig, (a, b) = style.figure("two", 6.4, ncols=2)
    fig.subplots_adjust(left=0.08, right=0.98, bottom=0.2, top=0.8, wspace=0.3)
    t = np.array(fixed["times_us"]) * 1e-3
    handles, labels = [], []
    for atom, ls in zip(fixed["atoms"], ("-", DASHDOT)):
        mean, sem, master = (np.array(atom[k]) for k in ("mean", "sem", "master"))
        keep = (t > 0) & (sem > 0)
        _band(a, t[keep], (mean / master)[keep], (sem / master)[keep], TRAJ, lw=1.0, ls=ls)
        b.plot(t[keep], ((mean - master) / sem)[keep], color=TRAJ, lw=1.0, ls=ls, gid=curves.AS_COMPUTED)          # a random sequence
        handles.append(Line2D([], [], color=TRAJ, lw=1.0, ls=ls))
        labels.append("atom at rest at r = %.1f µm, p = %.3f" % (atom["r_um"], atom["p"]))
    a.axhline(1.0, color=style.LIGHT, lw=0.8, ls=DOTTED, zorder=0)
    for level in (-2.0, 0.0, 2.0):
        b.axhline(level, color=style.LIGHT, lw=0.8, ls=DOTTED if level else "-", zorder=0)
    a.set(xscale="log", xlabel="time (ms)", ylabel="trajectories / master equation")
    b.set(xscale="log", xlabel="time (ms)", ylabel="difference (standard errors)")
    lo, hi = b.get_ylim()
    b.set_ylim(min(lo, -3.0), max(hi, 3.0))
    for ax, letter in zip((a, b), "ab"):
        style.panel(ax, letter, y=1.05)
    fig.legend(handles, labels, loc="upper center", ncol=2, bbox_to_anchor=(0.5, 1.0), handlelength=2.6, columnspacing=1.5)
    save(fig, images, name, sources)


def trajectories_figure(tr, images, sources, name="fig6_trajectories", mark=None):
    """the trajectories at the optimum (core.trajectories.run_optimum): (a) <n>(t) of single trajectories of the most populated atom of the
    cloud and of the cloud; (b) the distribution of the number of spontaneous photons in 10 ms; (c) the mean radial energy gained since
    the start by the atoms still trapped, with its standard error, and the mean sum of the recoil energies of their photons. With mark, the
    name of what the chapter adds (core.style.annotate): in (a), the earliest quantum jump of a single trajectory, outlined"""
    fig, axs = style.figure("two", 6.4, ncols=3)
    fig.subplots_adjust(left=0.07, right=0.99, bottom=0.19, top=0.8, wspace=0.42)
    ax = axs[0]
    t = np.array(tr["times_us"]) * 1e-3
    for row in tr["samples"]:
        row = np.array(row, float)
        ax.plot(t, np.where(row > 0, row, np.nan), color=style.LIGHT, lw=0.6, gid=curves.AS_COMPUTED)          # with the jumps
    _band(ax, t, tr["n_t"], tr["sem_t"], TRAJ)
    ax.set(xscale="log", yscale="log", xlabel="time (ms)", ylabel="⟨n⟩", xlim=(t[0], t[-1]))
    ax = axs[1]
    h = np.array(tr["photon_histogram"])
    w = 5                                                         # bins of five photons
    hb = np.add.reduceat(h, np.arange(0, len(h), w))
    ax.bar(w * np.arange(len(hb)) + 0.5 * (w - 1), hb, width=w, color=TRAJ, alpha=0.8, lw=0)
    ax.set(xlabel="spontaneous photons in 10 ms", ylabel="fraction of the atoms per %d photons" % w, xlim=(-0.5, len(h) - 0.5))
    ax = axs[2]
    _band(ax, t, tr["radial_gain_uK"], tr["radial_gain_sem_uK"], TRAJ)
    ax.plot(t, tr["recoil_sum_uK"], color=style.INK, lw=0.9, ls=style.DASHED)
    ax.set(xlabel="time (ms)", ylabel="radial energy gained (µK)", xlim=(0, t[-1]))
    for ax, letter in zip(axs, "abc"):
        style.panel(ax, letter, y=1.05)
    handles = [Line2D([], [], color=style.LIGHT, lw=0.6), Line2D([], [], color=TRAJ, lw=1.2),
               Line2D([], [], color=style.INK, lw=0.9, ls=style.DASHED)]
    labels = ["single trajectories", "mean of the cloud, with its standard error", "sum of the recoil energies E$_R$(1 − u²)"]
    handler = {}
    if mark:
        key, entry, handler = style.legend_entry(wrap=44)
        handles, labels = handles + [key], labels + [entry]
        fig.subplots_adjust(top=0.7)                                   # space for the second row of the legend, in two columns
    fig.legend(handles, labels, loc="upper center", ncol=2 if mark else 3, bbox_to_anchor=(0.5, 1.0), columnspacing=1.2, handler_map=handler)
    if mark:                       # the earliest jump of a single trajectory by more than a factor of 100, from one sample to the next
        fig.canvas.draw()
        ax = axs[0]
        best = None
        for row in tr["samples"]:
            row = np.array(row, float)
            for j in range(len(row) - 1):
                if row[j] > 0 and row[j + 1] > 100 * row[j] and (best is None or t[j] < best[0]):
                    best = (t[j], (t[j], row[j]), (t[j + 1], row[j + 1]))
                    break
        if best is not None:
            to = ax.transData.transform
            style.annotate(ax, [style.stadium_along(to(best[1]), to(best[2]), 6.0 * fig.dpi / 72)], mark)
    save(fig, images, name, sources)


def trajectory_figures(problem, results, previous, images, annotations=None, mark=None):
    """the six figures of chapter 10: the scheme of the optimum, the tests of the quasi-static description, the map, the optimum against
    the previous chapter, the Fano profile and the trajectories at the optimum. previous is the results folder of chapter 9; annotations
    are those of the scheme (core.level_scheme.Annotation), and mark names the annotation of the trajectories (trajectories_figure)"""
    from . import optimize as O, spectrum as SP
    path = lambda name: os.path.join(results, name)
    opt = O.load(results, "optimum.json")
    s = problem.settings(np.array(opt["refinement"]["x"]))
    manifold_scheme(problem, s, images, [path("optimum.json")], internal=opt.get("internal_10ms"), annotations=annotations)
    trajectory_map_figure(O.load(results, "map.json"), opt, images, [path("map.json"), path("optimum.json")])
    qs = O.load(previous, "optimum.json")
    here = O.load(results, "previous.json")["with_recoil"]
    here = dict(here, times_us=O.load(results, "previous.json")["times_us"])
    trajectory_optimum_figure(opt, images, [path("optimum.json"), path("previous.json"), os.path.join(previous, "optimum.json")],
                              previous=("optimum of chapter 9", qs), previous_here=("optimum of chapter 9, trajectories", here))
    quasistatic_figure(O.load(results, "fixed.json"), O.load(results, "previous.json"), qs, O.load(previous, "orbits.json")["starts"]["default"],
                       images, [path("fixed.json"), path("previous.json"), os.path.join(previous, "optimum.json"),
                                os.path.join(previous, "orbits.json")])
    s = problem.settings(np.array(opt["refinement"]["x"]))
    fano_figure(SP.of(problem, s), images, [path("optimum.json")], "fig5_fano", second=SP.d1(problem, s, block=1))
    trajectories_figure(O.load(results, "trajectories.json"), images, [path("trajectories.json")], mark=mark)


# the map ------------------------------------------------------------------------------------------------------------------------------------
# the surfaces below the maps (map_surface): the height of their row, the pieces of each face, the box, the view and the light
SURFACE_CM = 7.0
SURFACE_PIECES = 6                    # each face drawn as 6 x 6 pieces of its bilinear patch
SURFACE_BOX = (1.0, 1.0, 0.75)        # the two axes of the map and the height of log10 <n>, in the proportions of the drawing
SURFACE_VIEW = (27.0, -128.0)         # the elevation and the azimuth of the view (degrees)
SURFACE_LIGHT = (55.0, -150.0)        # the elevation and the azimuth of the light (degrees)


def _bilinear(v, k):
    """the values v on the nodes of one axis, with the k - 1 points that divide each interval into k equal parts inserted"""
    u = np.linspace(0.0, 1.0, k + 1)[1:]
    return np.concatenate([[v[0]]] + [a + (b - a) * u for a, b in zip(v[:-1], v[1:])])


def _ticks125(lo, hi):
    """the values 1, 2 and 5 times a power of ten between lo and hi, the major ticks of the maps"""
    out = [m * 10.0 ** e for e in range(int(np.floor(np.log10(lo))), int(np.ceil(np.log10(hi))) + 1) for m in (1.0, 2.0, 5.0)]
    return [v for v in out if lo <= v <= hi]


def map_surface(ax, D, R, z, norm, star, letter, title):
    """the map z of <n> over the detuning D and the probe ratio R drawn on the 3D axes ax as a surface over the plane of their logarithms,
    of height log10 <n>: the computed points (dots), each face the bilinear patch through its four corners in the three logarithms, and
    star, the optimum (Delta, ratio, <n>), with a dashed line down to the floor. Each piece of a face takes the color that norm gives its
    mean <n>, multiplied by 1 + (L - L0)/2, where L is its Lambertian reflectance of SURFACE_LIGHT and L0 that of a level face, so that a
    level face keeps the color of the color bar"""
    cmap = matplotlib.colormaps["cividis"]
    lx, ly, lz = np.log10(D), np.log10(R), np.log10(z)
    zlo, zhi = np.log10(norm.vmin), np.log10(norm.vmax)
    X, Y = np.meshgrid(_bilinear(lx, SURFACE_PIECES), _bilinear(ly, SURFACE_PIECES))
    Z = np.array([_bilinear(c, SURFACE_PIECES) for c in np.array([_bilinear(r, SURFACE_PIECES) for r in lz]).T]).T
    # the normal of each piece in the proportions of the drawing, turned upward
    p = np.stack([(X - lx[0]) / (lx[-1] - lx[0]) * SURFACE_BOX[0], (Y - ly[0]) / (ly[-1] - ly[0]) * SURFACE_BOX[1],
                  (Z - zlo) / (zhi - zlo) * SURFACE_BOX[2]], -1)
    normal = np.cross(p[1:, 1:] - p[:-1, :-1], p[:-1, 1:] - p[1:, :-1])
    normal /= np.linalg.norm(normal, axis=-1, keepdims=True)
    normal *= np.where(normal[..., 2:] < 0, -1.0, 1.0)
    el, az = np.radians(SURFACE_LIGHT)
    light = np.array([np.cos(el) * np.cos(az), np.cos(el) * np.sin(az), np.sin(el)])
    shade = np.clip(0.5 * (np.clip(normal @ light, 0.0, 1.0) - light[2]), -1.0, 1.0)[..., None]
    mean = 0.25 * (Z[1:, 1:] + Z[:-1, :-1] + Z[1:, :-1] + Z[:-1, 1:])
    rgba = cmap(norm(10 ** mean))
    rgba[..., :3] = np.clip(rgba[..., :3] * (1.0 + shade), 0.0, 1.0)
    colors = np.zeros(Z.shape + (4,))
    colors[:-1, :-1] = rgba
    surf = ax.plot_surface(X, Y, Z, facecolors=colors, shade=False, rstride=1, cstride=1, linewidth=0, antialiased=False, zorder=1)
    surf.set_rasterized(True)
    gx, gy = np.meshgrid(lx, ly)
    ax.plot(gx.ravel(), gy.ravel(), lz.ravel() + 0.01, ls="none", marker="o", ms=1.6, mfc=style.INK, mec="none", zorder=3)
    sx, sy, sz = np.log10(star)
    ax.plot([sx], [sy], [sz + 0.03], marker="*", ms=9, mfc="white", mec=style.INK, mew=0.8, ls="none", zorder=4)
    ax.plot([sx, sx], [sy, sy], [zlo, sz], color=style.INK, lw=0.5, ls=style.DASHED, zorder=2)
    ax.set_xlim(lx[0], lx[-1])
    ax.set_ylim(ly[-1], ly[0])
    ax.set_zlim(zlo, zhi)
    for axis, lo, hi in ((ax.xaxis, D[0], D[-1]), (ax.yaxis, R[0], R[-1])):
        ticks = _ticks125(lo, hi)
        axis.set_ticks(np.log10(ticks), ["%g" % v for v in ticks])
    powers = np.arange(np.ceil(zlo), np.floor(zhi) + 1)
    ax.set_zticks(powers, ["$\\mathdefault{10^{%d}}$" % k for k in powers])
    ax.set_xlabel("detuning Δ/2π (MHz)", labelpad=-3)
    ax.set_ylabel("probe ratio Ω$_p$/Ω$_c$", labelpad=-3)
    ax.set_zlabel("⟨n⟩", labelpad=4)
    ax.tick_params(axis="both", pad=-2, labelsize=style.TICK_PT)
    ax.tick_params(axis="z", pad=2)
    ax.set_box_aspect(SURFACE_BOX, zoom=0.92)
    ax.view_init(elev=SURFACE_VIEW[0], azim=SURFACE_VIEW[1])
    ax.patch.set_alpha(0.0)
    for axis in (ax.xaxis, ax.yaxis, ax.zaxis):
        axis.set_pane_color((1.0, 1.0, 1.0, 0.0))
        axis.pane.set_edgecolor((1.0, 1.0, 1.0, 0.0))
        axis._axinfo["grid"].update(color="#E3E3E3", linewidth=0.4)
        axis.line.set_color(style.FRAME)
    ax.set_title(title, y=0.95, fontsize=8)
    t = ax.text2D(0.08, 0.95, "(%s)" % letter, transform=ax.transAxes, fontsize=style.LABEL_PT, fontweight="bold", va="bottom", ha="right")
    t.set_gid("panel")


def map_figure(m, opt, images, sources, name="fig3_map", surfaces=False):
    """<n> after 10 ms (a) and stationary (b) over the detuning and the probe ratio, around the optimum (star); a map of trajectories, which
    has no stationary value, is the single panel of <n> after 10 ms. With surfaces, the maps keep their size and place above a row of
    SURFACE_CM, where (c) and (d) draw them as surfaces (map_surface) in the color scale of (a) and (b)"""
    D, R = np.array(m["detunings"]), np.array(m["ratios"])
    keys = [key for key in ("n_10ms", "n_ss") if key in m["points"][0]]
    grid = {key: np.full((len(R), len(D)), np.nan) for key in keys}
    for p in m["points"]:
        i, j = R.tolist().index(p["ratio"]), D.tolist().index(p["Delta_MHz"])
        for key in grid:
            grid[key][i, j] = p[key]
    lo, hi = min(np.nanmin(g) for g in grid.values()), max(np.nanmax(g) for g in grid.values())
    norm = LogNorm(vmin=10 ** np.floor(np.log10(lo)), vmax=10 ** np.ceil(np.log10(hi)))
    single = len(keys) == 1
    lift = SURFACE_CM if surfaces else 0.0
    height = 7.0 + lift
    y = (lambda f: (lift + 7.0 * f) / height) if surfaces else (lambda f: f)   # a height without surfaces, as a fraction of this figure
    fig, axs = style.figure("one" if single else "two", height, ncols=len(keys))
    axs = np.atleast_1d(axs)
    fig.subplots_adjust(left=0.17 if single else 0.08, right=0.8 if single else 0.88, bottom=y(0.17), top=y(0.9), wspace=0.25)
    s = opt["settings"]
    for ax, key, letter in zip(axs, keys, "ab"):
        mesh = smooth_map(ax, D, R, grid[key], norm)
        ax.plot([s["Delta_MHz"]], [s["ratio"]], marker="*", ms=9, mfc="white", mec=style.INK, mew=0.8, ls="none")
        ax.set(xscale="log", yscale="log", xlabel="detuning Δ/2π (MHz)", ylabel="probe ratio Ω$_p$/Ω$_c$")
        for axis in (ax.xaxis, ax.yaxis):                 # plain numbers at 1, 2 and 5 times a power of ten, also within one decade
            axis.set_major_locator(LogLocator(base=10, subs=(1.0, 2.0, 5.0)))
            axis.set_major_formatter(FuncFormatter(lambda v, _: "%g" % v))
            axis.set_minor_formatter(NullFormatter())
        if not single:
            style.panel(ax, letter, y=1.04)               # above a tick label at the top of the axis
            ax.set_title("after 10 ms" if key == "n_10ms" else "stationary", fontsize=8)
    cax = fig.add_axes([0.83 if single else 0.9, y(0.17), 0.035 if single else 0.018, y(0.9) - y(0.17)], label="<colorbar>")
    fig.colorbar(mesh, cax=cax).set_label("⟨n⟩")
    if surfaces:
        for col, (key, letter) in enumerate(zip(keys, "cd")):
            ax = fig.add_axes([0.02 + 0.47 * col, 0.0, 0.5, lift / height], projection="3d", computed_zorder=False)
            map_surface(ax, D, R, grid[key], norm, (s["Delta_MHz"], s["ratio"], opt[key]), letter,
                        "after 10 ms" if key == "n_10ms" else "stationary")
    save(fig, images, name, sources)


# the optimum --------------------------------------------------------------------------------------------------------------------------------
def optimum_figure(opt, images, sources, previous=None, closed_form=False, name="fig4_optimum",
                   delta_label="two-photon detuning δ/2π (kHz)", previous_here=None, fixed_power=None, noise=0.0):
    """(a) <n>(t) at the optimum, at the best settings with delta = 0 and, if given, at the previous chapter's optimum in its own model
    (previous is (label, optimum dict)) and in the model of this chapter (previous_here is (label, dict of times_us and n_t)); with
    closed_form, the closed-form rate equation at the delta = 0 settings. (b, c) the tolerances; in (c), if given, the scan of the
    detuning with the powers of the tones held (fixed_power, the record of run_fixed_power in chapter 7). With a relative error noise
    of <n>, from the finite sample of orbits, a scan is the smooth curve with one minimum through its points"""
    OPT = style.OKABE_ITO["blue"]                          # this chapter's optimum, as in the headline figure; earlier optima in gray
    fig, axs = style.figure("two", 6.2, ncols=3)
    fig.subplots_adjust(left=0.08, right=0.99, bottom=0.2, top=0.8, wspace=0.42)
    t = np.array(opt["times_us"]) * 1e-3
    thin = 0.8
    handles, labels = [Line2D([], [], color=OPT, lw=1.2)], ["optimum"]
    ax = axs[0]
    ax.plot(t, opt["n_t"], color=OPT, lw=1.2)
    if "n_t_delta_zero" in opt:
        ax.plot(t, opt["n_t_delta_zero"], color=OPT, lw=thin, ls=style.DASHED)
        handles.append(Line2D([], [], color=OPT, lw=thin, ls=style.DASHED))
        labels.append("best at δ = 0")
    if previous is not None:
        label, prev = previous
        ax.plot(np.array(prev["times_us"]) * 1e-3, prev["n_t"], color=PREVIOUS, lw=1.0, ls=(0, (6, 2)))
        handles.append(Line2D([], [], color=PREVIOUS, lw=1.0, ls=(0, (6, 2))))
        labels.append(label)
    if previous_here is not None:
        label, here = previous_here
        ax.plot(np.array(here["times_us"]) * 1e-3, here["n_t"], color=PREVIOUS, lw=1.0, ls=DASHDOT)
        handles.append(Line2D([], [], color=PREVIOUS, lw=1.0, ls=DASHDOT))
        labels.append(label)
    if closed_form:
        c = opt["delta_zero"]["closed"]
        tc = np.linspace(0.0, t[-1], 400)                    # the closed form is analytic, so it is drawn on a fine grid
        ax.plot(tc, c["n_ss"] + (opt["nbar_start"] - c["n_ss"]) * np.exp(-c["W"] * tc * 1e-3), color=CF, lw=thin, ls=style.DASHED)
        handles.append(Line2D([], [], color=CF, lw=thin, ls=style.DASHED))
        labels.append("closed form, best at δ = 0")
    ax.axhline(opt["n_ss"], color=OPT, lw=thin, ls=DOTTED)
    handles.append(Line2D([], [], color=OPT, lw=thin, ls=DOTTED))
    labels.append("stationary")
    # the axis spans the curves, with the stationary level near the bottom
    shown = [v for line in ax.get_lines() for v in np.asarray(line.get_ydata(), float).ravel() if np.isfinite(v) and v > 0]
    lo, hi = min(shown + [opt["n_ss"]]), max(shown)
    ax.set(yscale="log", xlim=(0, 10), ylim=(0.5 * lo, 2.0 * hi), xlabel="time (ms)", ylabel="⟨n⟩")
    for ax, key, xlabel in ((axs[1], "scan_power", "change of both powers (%)"), (axs[2], "scan_delta", delta_label)):
        x = [q["value"] for q in opt[key]]
        y = [q["n_10ms"] for q in opt[key]] + [q["n_ss"] for q in opt[key]]
        scan = np.array([q["n_10ms"] for q in opt[key]])
        ax.plot(*(curves.fit(x, scan, noise * scan, "minimum")[:2] if noise else (x, scan)), color=OPT, lw=1.2)
        ax.plot(x, [q["n_ss"] for q in opt[key]], color=OPT, lw=thin, ls=DOTTED)
        if key == "scan_delta" and fixed_power is not None:
            held = fixed_power["points"]
            ax.plot([q["value"] for q in held], [q["n_10ms"] for q in held], color=OPT, lw=1.2, ls=style.DASHED)
            y += [q["n_10ms"] for q in held]
            handles.append(Line2D([], [], color=OPT, lw=1.2, ls=style.DASHED))
            labels.append("powers held")
        # a logarithmic axis for a variation of more than a decade, and a linear one, in units of 10^-k, for a flatter optimum
        if max(y) / min(y) > 10:
            ax.set(yscale="log", xlabel=xlabel, ylabel="⟨n⟩")
        else:
            e = int(np.floor(np.log10(max(y))))
            span = max(y) - min(y)
            ax.set(xlabel=xlabel, ylabel="⟨n⟩ (10$^{%d}$)" % e, ylim=(min(y) - 0.1 * span, max(y) + 0.3 * span))
            ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _, e=e: "%g" % round(v / 10 ** e, 3)))
    for ax, letter in zip(axs, "abc"):
        style.panel(ax, letter, y=1.1)
    fig.legend(handles, labels, loc="upper center", ncol=len(labels), bbox_to_anchor=(0.5, 1.0))
    save(fig, images, name, sources)


# the two optima of the field ---------------------------------------------------------------------------------------------------------
# the sublevels into which |2',0> decays out of the clock pair, in the colors of the theory (Fig. T.10): |1,0> in the color of the second
# Lambda system, whose ground sublevel it is, |1,+1> in that of the probe and |2,-1> in that of the control, which empty them
LEAK_STYLES = (("outside", "outside the clock pair", style.COLOR["diagonalization"]), ("1,0", "|1,0⟩", style.COLOR["second dark state"]),
               ("1,+1", "|1,+1⟩", style.COLOR["probe"]), ("2,-1", "|2,−1⟩", style.COLOR["control"]))
OPTIMUM_LS = {"low": "-", "high": style.DASHED}        # the optimum near zero field and the optimum at high field


def leak_populations(ground):
    """the populations outside the clock pair, of |1,0>, |1,+1> and |2,-1>, from those of the ground sublevels, rows in the order of
    core.structure.STATES (None for a point that failed)"""
    from . import structure
    g = np.array([[np.nan] * len(structure.STATES) if row is None else row for row in ground], float)
    k = {s: n for n, s in enumerate(structure.STATES)}
    return {"outside": 1.0 - g[:, k[(1, -1)]] - g[:, k[(2, 1)]], "1,0": g[:, k[(1, 0)]], "1,+1": g[:, k[(1, 1)]], "2,-1": g[:, k[(2, -1)]]}


def two_optima_figure(curves, sweep, images, sources, name):
    """the two optima of the field. curves maps "low" (near zero field) and "high" (at high field) to their optimum records with the ground
    populations against time added (ground_t, rows in the order of core.structure.STATES); sweep is the field sweep of
    core.manifold.run_field_sweep. (a) <n> after 10 ms against the field with the settings of either optimum held, and the two optima
    (stars); (b) the population outside the clock pair after 10 ms against the field, the same way; (c) <n> against time at each optimum,
    with its stationary value; (d) the populations of the sublevels into which the atoms leak, against time, at each optimum; (e, f) <n>
    after 10 ms, relative to its value at each optimum, against a common change of the powers of the control and the probe, and against the
    two-photon detuning between the light-shifted clock states"""
    OPT = style.COLOR["diagonalization"]                 # black, so that the blue of the control marks |2,-1> alone
    fig, axs = style.figure("two", 11.6, ncols=3, nrows=2)
    fig.subplots_adjust(left=0.08, right=0.99, bottom=0.09, top=0.88, wspace=0.5, hspace=0.55)
    thin = 0.8
    Bs = np.array(sweep["fields_G"])
    ax = axs[0, 0]
    for key in ("low", "high"):
        n = np.array([np.nan if v is None else v for v in sweep["curves"][key]])
        ax.plot(Bs, n, color=OPT, ls=OPTIMUM_LS[key], lw=1.2)
    for key in ("low", "high"):
        ax.plot([abs(curves[key]["settings"]["B_G"])], [curves[key]["n_10ms"]], marker="*", ms=8, color=OPT, ls="none", zorder=5)
    ax.set(xscale="log", yscale="log", xlim=(Bs[0], Bs[-1]), xlabel="field B (G)", ylabel="⟨n⟩ after 10 ms")
    if ax.get_ylim()[0] >= 0.05:                     # within one decade above 0.05, as for a cloud: the ticks in plain decimals
        ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: "%g" % v))
        ax.yaxis.set_minor_formatter(FuncFormatter(lambda v, _: "%g" % v))
    ax = axs[0, 1]
    for key in ("low", "high"):
        ax.plot(Bs, np.maximum(leak_populations(sweep["ground"][key])["outside"], 1e-5), color=OPT, ls=OPTIMUM_LS[key], lw=1.2)
    ax.set(xscale="log", yscale="log", xlim=(Bs[0], Bs[-1]), xlabel="field B (G)",
           ylabel="outside the clock pair\nafter 10 ms")
    ax = axs[0, 2]
    for key in ("low", "high"):
        o = curves[key]
        ax.plot(np.array(o["times_us"]) * 1e-3, o["n_t"], color=OPT, ls=OPTIMUM_LS[key], lw=1.2)
        ax.axhline(o["n_ss"], color=OPT, lw=thin, ls=DOTTED)
    ax.set(yscale="log", xlim=(0, 10), xlabel="time (ms)", ylabel="⟨n⟩")
    ax = axs[1, 0]
    for key in ("low", "high"):
        o = curves[key]
        pops = leak_populations(o["ground_t"])
        t = np.array(o["times_us"]) * 1e-3
        for leak, _, color in LEAK_STYLES[1:]:
            ax.plot(t, np.maximum(pops[leak], 1e-6), color=color, ls=OPTIMUM_LS[key], lw=1.0)
    ax.set(xscale="log", yscale="log", xlim=(1e-3, 10), ylim=(1e-5, 1.0), xlabel="time (ms)", ylabel="population")
    for ax, scan, xlabel in ((axs[1, 1], "scan_power", "change of both powers (%)"),
                             (axs[1, 2], "scan_delta", "change of δ$_{eff}$/2π (kHz)")):
        for key in ("low", "high"):
            o = curves[key]
            x = np.array([q["value"] for q in o[scan]])
            if scan == "scan_delta":
                x = x - o["settings"]["delta_eff_kHz"]
            ax.plot(x, np.array([q["n_10ms"] for q in o[scan]]) / o["n_10ms"], color=OPT, ls=OPTIMUM_LS[key], lw=1.2)
        ax.axhline(1.1, color=style.LIGHT, lw=thin, zorder=0)
        ax.set(xlabel=xlabel, ylabel="⟨n⟩ after 10 ms, relative")
    for ax, letter in zip(axs.ravel(), "abcdef"):
        style.panel(ax, letter, y=1.06)
    handles = ([Line2D([], [], color=OPT, ls=OPTIMUM_LS[k], lw=1.2) for k in ("low", "high")]
               + [Line2D([], [], color=OPT, lw=thin, ls=DOTTED), Line2D([], [], color=OPT, marker="*", ms=8, ls="none")]
               + [Line2D([], [], color=c, lw=1.0) for _, _, c in LEAK_STYLES[1:]])
    labels = (["settings of the optimum near zero field", "settings of the optimum at high field", "stationary", "optimum"]
              + [label for _, label, _ in LEAK_STYLES[1:]])
    fig.legend(handles, labels, loc="upper center", ncol=4, bbox_to_anchor=(0.5, 1.0))
    save(fig, images, name, sources)


def highfield_figures(problem, results, images, names):
    """the figures of the section on the optimum at high field (core.pages.highfield_block), under the image names of names: the level
    scheme there with the population of each sublevel after 10 ms and the transitions out of the leak sublevels marked (scheme), the two
    optima of the field (cooling, two_optima_figure), and the Fano profile of the clock system (fano) and the light shifts and scattering of
    the clock states (shifts) there"""
    from . import optimize as O, pages, spectrum as SP
    path = lambda name: os.path.join(results, name)
    low, high = pages.two_optima(problem, results)
    x = np.array(high["refinement"]["x"])
    s = problem.settings(x)
    here = [path("optimum_highfield.json")]
    manifold_scheme(problem, s, images, here, name=names["scheme"], internal=high.get("internal_10ms"), table_apart=True,
                    annotations=pages.high_annotations(), annotation_meaning=pages.HIGH_MEANING)
    two_optima_figure({"low": low, "high": high}, O.load(results, "field_sweep.json"), images,
                      [path("optimum.json"), path("optimum_highfield.json"), path("field_sweep.json")], names["cooling"])
    s = problem.settings(x)
    fano_figure(SP.of(problem, s), images, here, names["fano"])          # the second Lambda system lies tens of MHz from two-photon resonance
    processes_figure(pages.clock_processes(problem, high), images, here, names["shifts"])
    problem.settings(np.array(low["refinement"]["x"]))


# the dynamics ------------------------------------------------------------------------------------------------------------------------
START_STYLE = {"colder": (0, (1, 1.5)), "default": "-", "hotter": style.DASHED}


# one color per ground sublevel, the same in every figure. |1,0>, |1,+1> and |2,-1> keep the colors of LEAK_STYLES (Fig. T.10 of the theory),
# |1,-1> the vermilion of the clock Lambda system, and |2,+1>, |2,+2>, |2,0> and |2,-2> take sky blue, orange, black and olive
SUBLEVEL_COLORS = (((1, -1), "|1,−1⟩", style.OKABE_ITO["vermilion"]), ((2, 1), "|2,+1⟩", style.OKABE_ITO["sky_blue"]),
                   ((1, 0), "|1,0⟩", style.COLOR["second dark state"]), ((2, 2), "|2,+2⟩", style.OKABE_ITO["orange"]),
                   ((1, 1), "|1,+1⟩", style.COLOR["probe"]), ((2, -1), "|2,−1⟩", style.COLOR["control"]),
                   ((2, 0), "|2,0⟩", style.OKABE_ITO["black"]), ((2, -2), "|2,−2⟩", style.TOL_MUTED["olive"]))


def sublevel_styles(record):
    """(key, label, color, line style) of each ground sublevel, in the order of its stationary population in the record of
    core.manifold.run_populations, the largest first. Color names the sublevel and line style its level and the parity of m_F: F = 1
    solid, F = 2 dashed for odd m_F and dotted for even m_F"""
    states = [tuple(k) for k in record["states"]]
    order = sorted(SUBLEVEL_COLORS, key=lambda q: -record["ground_ss"][states.index(q[0])])
    line = lambda F, m: "-" if F == 1 else style.DASHED if m % 2 else style.DOTTED
    return [(key, label, color, line(*key)) for key, label, color in order]


STATES_ORDER = [(1, -1), (1, 0), (1, 1), (2, -2), (2, -1), (2, 0), (2, 1), (2, 2)]        # core.structure.STATES


KINK_LW = 0.5      # a drawn sample stays within half the width of its line from the chord of its two neighbors (drawn_kink)
POPULATIONS_HEIGHT_CM, POPULATIONS_RECT = 12.8, [0.08, 0.1, 0.6, 0.33]    # the figure of dynamics_figure with panel (c), and that panel


def drawn_kink(ax, t, p, lw):
    """the largest distance, in widths of a line of lw points, between a sample of the curve (t, p) as drawn on ax and the chord of its
    two neighbors, over the samples inside the axes. Straight segments join the samples, so where the samples do not resolve the curve
    they draw a corner that the curve does not have: a distance of half the line width is a corner that the eye sees"""
    (x0, x1), (y0, y1) = ax.get_xlim(), ax.get_ylim()
    t, p = np.asarray(t, float), np.asarray(p, float)
    k = (t >= x0) & (t <= x1) & (p >= y0) & (p <= y1)
    if k.sum() < 3:
        return 0.0
    xy = ax.transData.transform(np.column_stack([t[k], p[k]])) * 72.0 / ax.figure.dpi          # points on the page
    a, b, c = xy[:-2], xy[1:-1], xy[2:]
    u = c - a
    d = np.abs(u[:, 0] * (b - a)[:, 1] - u[:, 1] * (b - a)[:, 0]) / np.maximum(np.hypot(u[:, 0], u[:, 1]), 1e-12)
    return float(d.max()) / lw


def populations_panel(ax, record):
    """the populations of the eight ground sublevels against time from the start to the end of the record of
    core.manifold.run_populations, and their stationary values as dots beyond the right edge of the axes, in the colors and line styles of
    sublevel_styles"""
    t = np.array(record["times_us"]) * 1e-3
    g = np.array(record["ground_t"])
    states = [tuple(k) for k in record["states"]]
    assert states == STATES_ORDER, states
    edge = matplotlib.transforms.blended_transform_factory(ax.transAxes, ax.transData)
    for key, _, color, ls in sublevel_styles(record):
        j = states.index(key)
        ax.plot(t, np.maximum(g[:, j], 1e-6), color=color, ls=ls, lw=1.0)
        ax.plot([1.04], [max(record["ground_ss"][j], 1e-6)], marker="o", ms=3.0, color=color, ls="none", transform=edge, clip_on=False)
    ax.axvline(10.0, color=style.LIGHT, lw=0.8, zorder=0)
    ax.set(xscale="log", yscale="log", xlim=(1e-3, t[-1]), ylim=(1e-5, 1.5), xlabel="time (ms)", ylabel="population")
    for key, label, _, _ in sublevel_styles(record):            # the times resolve every curve, so that none is drawn with a corner
        kink = drawn_kink(ax, t, np.maximum(g[:, states.index(key)], 1e-6), 1.0)
        if kink > KINK_LW:
            raise style.FigureError("the curve of %s is drawn with a corner of %.2f line widths: its times do not resolve it" % (label, kink))


def dynamics_figure(optima, images, sources, name="fig5_dynamics", populations=None, levels=25):
    """(a) <n>(t) from each start, each at its own optimum (optima maps a start name to its optimum); (b) the axial distribution P_n at a
    few times, from the default start; with the record of core.manifold.run_populations, (c) the populations of the ground sublevels
    against time from the default start to the stationary state (populations_panel). levels is the highest axial level of (b), below the edge of the basis and in a cloud below the last levels of its outer sites"""
    from matplotlib import colormaps
    if populations is None:
        fig, axs = style.figure("two", 6.4, ncols=2)
        fig.subplots_adjust(left=0.08, right=0.98, bottom=0.2, top=0.8, wspace=0.3)
    else:                                               # the two panels of the upper 6.4 cm as above, and (c) below them
        fig, axs = style.figure("two", POPULATIONS_HEIGHT_CM, ncols=2)
        fig.subplots_adjust(left=0.08, right=0.98, bottom=0.6, top=0.9, wspace=0.3)
    ax = axs[0]
    handles, labels = [], []
    shade = lambda i, n: cmap(0.78 * i / max(n - 1, 1))                # the dark end of cividis, readable on white
    for start in ("colder", "default", "hotter"):
        if start not in optima:
            continue
        o = optima[start]
        ax.plot(np.array(o["times_us"]) * 1e-3, o["n_t"], color=ME, lw=1.2, ls=START_STYLE[start])
        handles.append(Line2D([], [], color=ME, lw=1.2, ls=START_STYLE[start]))
        labels.append("%g/%g µK" % (o["start"]["T_radial_uK"], o["start"]["T_axial_uK"]))
    ax.set(yscale="log", xlim=(0, 10), xlabel="time (ms)", ylabel="⟨n⟩")
    lo, hi = ax.get_ylim()
    if np.log10(hi / lo) < 2:                                     # within two decades, ticks at 1, 2 and 5 times a power of ten
        ax.yaxis.set_major_locator(LogLocator(base=10, subs=(1.0, 2.0, 5.0)))
        ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: "%g" % v))
        ax.yaxis.set_minor_formatter(NullFormatter())
    fig.legend(handles, labels, loc="upper left", ncol=len(labels), bbox_to_anchor=(0.04, 1.0), handlelength=1.8, columnspacing=0.9)
    ax = axs[1]
    o = optima["default"]
    cmap = colormaps["cividis"]
    times = o["dynamics_times_us"]
    handles, labels = [], []
    for i, (t, p) in enumerate(zip(times, o["populations"])):
        p = np.array(p)
        n = np.arange(len(p))
        keep = (p > 1e-9) & (n <= levels)
        ax.plot(n[keep], p[keep], color=shade(i, len(times)), lw=1.0, marker="o", ms=2.5)
        handles.append(Line2D([], [], color=shade(i, len(times)), lw=1.0, marker="o", ms=2.5))
        labels.append("%g ms" % (1e-3 * t))
    ax.set(yscale="log", ylim=(1e-9, 1.5), xlabel="axial level n", ylabel="population P$_n$")
    for ax, letter in zip(axs, "ab"):
        style.panel(ax, letter, y=1.06)
    fig.legend(handles, labels, loc="upper right", ncol=len(labels), bbox_to_anchor=(0.99, 1.0), handlelength=1.4, columnspacing=0.7)
    if populations is not None:
        ax = fig.add_axes(POPULATIONS_RECT)
        populations_panel(ax, populations)
        style.panel(ax, "c", y=1.06)
        styles = sublevel_styles(populations)             # the legend lists the sublevels from the largest stationary population down
        handles = [Line2D([], [], color=c, ls=ls, lw=1.0) for _, _, c, ls in styles]
        handles.append(Line2D([], [], color=style.MUTED, marker="o", ms=3.0, ls="none"))
        fig.legend(handles, [label for _, label, _, _ in styles] + ["stationary"], loc="center left", ncol=1,
                   bbox_to_anchor=(0.74, 0.265), handlelength=2.2, labelspacing=0.35)
    save(fig, images, name, sources)


# the figures of the README of the repository --------------------------------------------------------------------------------------------
def design_modulators():
    """what the modulators of the design to build now make (core.optima.modulators), with the settings of chapter 14, and its field"""
    from . import clouds, optima
    y = clouds.optimized(clouds.OPTIMIZED[0])
    return dict(optima.modulators(clouds.OPTIMIZED[0], y), field_G=y[5])


def optics_axes(ax2, root):
    """draws on ax2 the optics of the cooling light of the design to build now (chapter 14, the D2 line) and of the 1064 nm lattice, not to scale, the width of every line
    linear in the logarithm of its power there. Returns the frequencies f_EOM, f_2 and f_A (GHz), the back-reflection R and power(n, m), the power of the line n f_EOM + m f_2 over that of
    the laser"""
    from matplotlib.patches import Rectangle, FancyBboxPatch, Ellipse, Polygon
    from scipy.special import jv
    from . import optimize as O
    # (a) the optics, not to scale. One laser, an optical isolator and an electro-optic modulator in a row; the two mirrors M1 and M2 that steer
    # the beam into the fiber and set its position and its angle at the fiber end; a half-wave and a quarter-wave plate on the cooling light
    # alone, which make the forward beam sigma- at the atoms and leave the lattice light linear; the dichroic mirrors that send the 1064 nm
    # lattice beams into both ends of the fiber and pass the cooling light; the lenses L1 and L2 at the ends of the fiber; the hollow-core
    # fiber with the atoms in the lattice of period 532 nm, along the field B; and the double pass of the back-reflection in a cat's eye: the
    # acousto-optic modulator, a quarter-wave plate in the collimated beam, the lens L3 one focal length from the modulator, which focuses
    # the deflected order on the mirror M3 in its focal plane, and a block that stops the undiffracted light near that plane, where the two
    # orders are apart. A ray at the height +a returns at -a, so that the back-reflection retraces the incoming beam at any frequency of the
    # modulator. The forward tones are drawn solid, the backward ones dashed, each in its color, with arrowheads along them
    ax2.set_gid("decoration")
    ax2.set_axis_off()
    yc = 1.4
    ax2.set(xlim=(-0.05, 10.55), ylim=(0.12, yc + 3.22))
    ax2.set_aspect("equal")
    kw = dict(boxstyle="round,pad=0.03", lw=0.8, ec=style.INK)
    text = dict(fontsize=style.TEXT_MIN_PT, ha="center")
    lattice = style.COLOR["lattice light"]
    red = matplotlib.colors.to_rgb(lattice)
    head = dict(style.BEAM_HEAD, ms=4.2)
    plate = dict(fc="#DDEEF8", ec=style.FRAME, lw=0.6, zorder=3)
    xm, yr, xe = 0.62, yc + 2.05, 1.24            # the mirrors M1 and M2 above each other, the row of the laser, and the modulator's face
    mod = design_modulators()
    f1, f2, fa, Rb = 1e-3 * mod["eom_MHz"], 1e-3 * mod["second_tone_MHz"], 1e-3 * mod["aom_MHz"], mod["backward_power_ratio"]
    power = lambda n, m: float(jv(n, mod["beta"]) * jv(m, mod["second_beta"])) ** 2         # of the line n f_EOM + m f_2 over that of the laser
    TONES = (("control", "F = 2 repumper", (0, 0), 0.13), ("F = 1 repumper", "probe", (1, 0), 0.22), ("dark-state pump", "dark-state pump", (0, 1), 0.30))   # the tones of
    # each line of the modulator, forward and backward, and their height above and below the axis. The power of a tone falls by FIBER at each entry into the hollow core and by
    # AOM at each pass of the acousto-optic modulator, and no other loss is drawn: AOM^2 FIBER = 0.51 of the forward light returns to the atoms, the R = 0.5 of the model. Each
    # lattice beam falls by FIBER as well, on a scale of its own, on which this one loss shows
    FIBER, AOM = 0.70, 0.85
    WIDTH_PER_DECADE, NO_WIDTH, LATTICE_PER_DECADE, LATTICE_WIDTH, LATTICE_H = 0.6, 1e-4, 7.0, 2.2, 0.04           # points, and the height of the lattice beams
    width = lambda p: WIDTH_PER_DECADE * np.log10(p / NO_WIDTH)                                  # points
    lattice_width = lambda p: LATTICE_WIDTH + LATTICE_PER_DECADE * np.log10(p)
    boxes = (("EOM\n%.2f and\n%.2f GHz" % (f1, f2), xe, 2.12), ("optical\nisolator", 2.84, 3.5), ("laser\n780 nm", 3.96, 4.62))
    for label, x0, x1 in boxes:
        ax2.add_patch(FancyBboxPatch((x0, yr - 0.4), x1 - x0, 0.8, fc="white", **kw))
        ax2.text(0.5 * (x0 + x1), yr, label, va="center", **text)
    pad = 0.03                                                          # the round boxes extend pad beyond their corners
    for x0, x1 in ((2.12 + pad, 2.84 - pad), (3.5 + pad, 3.96 - pad)):     # the carrier alone, from the laser to the modulator
        ax2.plot([x0, x1], [yr - TONES[0][3]] * 2, color=style.COLOR["control"], lw=width(1.0), solid_capstyle="butt")
        ax2.plot([0.5 * (x0 + x1)], [yr - TONES[0][3]], marker="<", color=style.COLOR["control"], **dict(head, ms=5.0))
    for i, (_, tone, order, h) in enumerate(TONES):                        # the light that has come back, through the modulator to the isolator, which stops it
        ax2.plot([2.12 + pad, 2.84 - pad], [yr + h] * 2, color=style.COLOR[tone], lw=width(AOM ** 2 * FIBER ** 2 * power(*order)), ls=style.DASHED, solid_capstyle="butt", zorder=3)
        ax2.plot([2.32 + 0.16 * i], [yr + h], marker=">", color=style.COLOR[tone], **head)

    def mirror(c, s, back, half=0.46, n=9):
        """a mirror centered at c along the unit vector s, hatched on its back side, toward the unit vector back"""
        c, s, back = np.asarray(c), np.asarray(s), np.asarray(back)
        ax2.plot(*np.transpose([c - half * s, c + half * s]), color=style.INK, lw=2.0, solid_capstyle="butt", zorder=4)
        for f in np.linspace(-half + 0.03, half - 0.03, n):
            p0 = c + f * s + 0.03 * back
            ax2.plot(*np.transpose([p0, p0 + 0.1 * back + 0.06 * s]), color=style.INK, lw=0.5)

    # M1 turns the row down and M2 turns it along the fiber: a tone at the height yc + h on the axis runs down at x = xm - h and along the
    # row at the height yr - h, so that the forward tones (h > 0) lie below the middle of the row and the backward ones above it
    r2 = np.sqrt(0.5)
    mirror((xm, yr), (r2, r2), (-r2, r2))
    mirror((xm, yc), (r2, -r2), (-r2, -r2))
    ax2.text(xm - 0.36, yr + 0.05, "M1", ha="right", va="center", fontsize=style.TEXT_MIN_PT)
    ax2.text(xm + 0.42, yc - 0.42, "M2", ha="left", va="top", fontsize=style.TEXT_MIN_PT)
    xd1, xl1, xf0, xf1, xl2, xd2, xa0, xa1 = 2.72, 3.3, 3.62, 6.45, 6.77, 7.35, 7.92, 8.66
    for x, label in ((1.55, "λ/2"), (1.93, "λ/4")):        # the plates that set the polarization of the forward beam
        ax2.add_patch(Rectangle((x - 0.035, yc - 0.45), 0.07, 0.9, **plate))
        ax2.text(x, yc + 0.52, label, va="bottom", **text)
    lens = dict(width=0.17, height=1.3, fc="#DDEEF8", ec=style.FRAME, lw=0.6)
    for x, label in ((xl1, "L1"), (xl2, "L2")):
        ax2.add_patch(Ellipse((x, yc), **lens))
        ax2.text(x, yc + 0.7, label, va="bottom", **text)
    # the dichroic mirrors: plates at 45 degrees that reflect the 1064 nm lattice beams into the fiber and pass the cooling light. Each beam enters the fiber on one side with
    # the power 1, crosses it with FIBER, and leaves through the mirror of the other side beside the beam that enters there
    for x, sgn in ((xd1, 1), (xd2, -1)):
        u, n = np.array([1.0, sgn]) / np.sqrt(2), np.array([-sgn, 1.0]) / np.sqrt(2)
        c = np.array([x, yc])
        ax2.add_patch(Polygon([c + a * 0.52 * u + b * 0.06 * n for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], closed=True,
                              fc="#C8D8E8", ec=style.FRAME, lw=0.7, zorder=2))
        ax2.text(x, yc + 0.72, "dichroic\nmirror", va="bottom", **text)
        inner = xf0 if sgn > 0 else xf1
        ax2.plot([x + LATTICE_H, x + LATTICE_H, inner] if sgn > 0 else [x + LATTICE_H, x + LATTICE_H, inner], [yc - 1.2, yc + sgn * LATTICE_H, yc + sgn * LATTICE_H], color=lattice,
                 lw=lattice_width(1.0), zorder=4, solid_joinstyle="miter", solid_capstyle="butt")                                 # the beam that enters here
        ax2.plot([inner, x - LATTICE_H, x - LATTICE_H], [yc - sgn * LATTICE_H, yc - sgn * LATTICE_H, yc - 1.2], color=lattice, lw=lattice_width(FIBER), zorder=4,
                 solid_joinstyle="miter", solid_capstyle="butt")                                                                  # the one that entered at the other side
        ax2.plot([x + LATTICE_H], [yc - 0.78], marker="^", color=lattice, **dict(head, ms=5.0))
        ax2.plot([x - LATTICE_H], [yc - 1.0], marker="v", color=lattice, **dict(head, ms=3.8))
        ax2.plot([xf0, xf1], [yc + sgn * LATTICE_H] * 2, color=lattice, lw=lattice_width(FIBER), zorder=4, solid_capstyle="butt")
    ax2.text(xd1 - 0.13, yc - 1.1, "1064 nm", ha="right", va="center", fontsize=style.TEXT_MIN_PT)
    ax2.text(xd2 + 0.13, yc - 1.1, "1064 nm", ha="left", va="center", fontsize=style.TEXT_MIN_PT)
    ax2.add_patch(Rectangle((xf0, yc - 0.58), xf1 - xf0, 1.16, fc=style.LIGHT, ec="none"))      # the hollow-core fiber and its core
    ax2.add_patch(Rectangle((xf0, yc - 0.37), xf1 - xf0, 0.74, fc="white", ec="none"))
    sites = np.arange(xf0 + 0.08, xf1 - 0.04, 0.11)                      # the sites of the lattice, 532 nm apart, not to scale
    for x in sites:
        ax2.add_patch(Ellipse((x, yc), 0.05, 0.68, fc=red + (0.24,), ec="none", zorder=1))
    rng = np.random.default_rng(3)
    filled = rng.choice(len(sites), 14, replace=False)
    ax2.scatter(sites[filled], yc + 0.083 * rng.choice((-1, 1), filled.size), s=5, color="#1D2B4A", lw=0, zorder=5)       # the atoms, between the lines
    ax2.text(0.5 * (xf0 + xf1), yc - 0.68, "hollow-core fiber, lattice sites 532 nm apart", va="top", **text)
    ax2.add_patch(style.Arrow((3.85, yc - 1.1), (4.65, yc - 1.1), color=style.INK, lw=0.8))      # the field along the fiber
    ax2.text(4.75, yc - 1.1, "magnetic field %.1f G, along +z" % mod["field_G"], ha="left", va="center", fontsize=style.TEXT_MIN_PT)
    ax2.add_patch(Rectangle((xa0, yc - 0.45), xa1 - xa0, 0.9, fc="#E8E8E8", ec=style.INK, lw=0.8))   # the acousto-optic modulator, with its transducer below
    ax2.add_patch(Rectangle((xa0, yc - 0.55), xa1 - xa0, 0.1, fc=style.MUTED, ec="none"))
    ax2.text(0.5 * (xa0 + xa1), yc - 0.64, "AOM at %.0f MHz,\ntwo passes" % (-500.0 * fa), va="top", **text)
    # the cooling light from the modulator to the AOM, through M1 and M2, and back, with an arrowhead on each of its three legs, no two of them side by side
    for i, (forward, backward, order, h) in enumerate(TONES):
        p, near = power(*order), [(xe - pad, yr - h), (xm - h, yr - h), (xm - h, yc + h), (xf0, yc + h)]
        ax2.plot(*np.transpose(near), color=style.COLOR[forward], lw=width(p), solid_capstyle="butt", solid_joinstyle="miter", zorder=3)
        ax2.plot([xf0, xa0], [yc + h] * 2, color=style.COLOR[forward], lw=width(FIBER * p), solid_capstyle="butt", zorder=3)
        near = [(xf0, yc - h), (xm + h, yc - h), (xm + h, yr + h), (xe - pad, yr + h)]
        ax2.plot([xa0, xf1], [yc - h] * 2, color=style.COLOR[backward], lw=width(FIBER * AOM ** 2 * p), ls=style.DASHED, zorder=3)
        ax2.plot(*np.transpose([(xf1, yc - h)] + near), color=style.COLOR[backward], lw=width(FIBER ** 2 * AOM ** 2 * p), ls=style.DASHED, zorder=3)
        for x, y, marker, tone in ((1.0 + 0.07 * i, yr - h, "<", forward), (1.14 - 0.04 * i, yr + h, ">", backward), (xm - h, yc + 1.3 - 0.2 * i, "v", forward),
                                   (xm + h, yc + 0.8 + 0.2 * i, "^", backward), (4.3 + 0.35 * i, yc + h, ">", forward), (5.8 - 0.35 * i, yc - h, "<", backward)):
            ax2.plot([x], [y], marker=marker, color=style.COLOR[tone], **head)
    # the double pass in a cat's eye. The order -1 leaves the modulator deflected by theta (exaggerated), toward the transducer. The lens L3 stands one focal
    # length f from it and the mirror M3 one more, both perpendicular to the deflected beam, so that each ray returns along the mirror
    # image of its path. The quarter-wave plate stands in the collimated beam between the modulator and L3
    tilt = np.deg2rad(-13.0)
    du, dn = np.array([np.cos(tilt), np.sin(tilt)]), np.array([-np.sin(tilt), np.cos(tilt)])
    o, fl = np.array([xa1, yc]), 0.84
    L, F = o + fl * du, o + 2 * fl * du                                       # the centers of the lens and of the focus on the mirror
    ax2.add_patch(Ellipse(L, width=0.14, height=1.16, angle=np.rad2deg(tilt), fc="#DDEEF8", ec=style.FRAME, lw=0.6))
    ax2.text(*(L + 0.62 * dn), "L3", va="bottom", **text)
    # the undiffracted light goes straight on from the top of the bundle to the lens, which turns it to the focal plane beside M3's focus, where the block stops it
    top, spot = yc + 0.38, F - fl * np.tan(tilt) * dn - 0.2 * du
    zero = [(xa1, top), (L[0] + (top - L[1]) * dn[0], top), spot]
    ax2.plot(*np.transpose(zero), color=style.LIGHT, lw=width((1 - AOM) * FIBER), solid_capstyle="butt", zorder=2)
    B = spot + 0.03 * du                                                      # the first block
    ax2.add_patch(Polygon([B + a * 0.05 * du + b * 0.1 * dn for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], closed=True,
                          fc=style.INK, ec="none", zorder=4))
    ax2.text(*(B + 0.22 * dn + 0.05 * du), "block 1", va="bottom", **text)
    # on the way back the light that the second pass does not diffract goes straight on, up and off the fiber axis, to a second block on the side of the fiber
    end = np.array([xa0, top]) - 0.47 * du
    ax2.plot([xa0, end[0]], [top, end[1]], color=style.LIGHT, lw=width((1 - AOM) * AOM * FIBER), solid_capstyle="butt", zorder=2)
    ax2.add_patch(Polygon([end + a * 0.05 * du + b * 0.1 * dn for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], closed=True, fc=style.INK, ec="none", zorder=4))
    ax2.text(xa0 - 0.2, yc + 0.49, "block 2", ha="left", va="bottom", fontsize=style.TEXT_MIN_PT)
    Q = o + 0.5 * fl * du                                                     # the quarter-wave plate
    ax2.add_patch(Polygon([Q + a * 0.035 * du + b * 0.36 * dn for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], closed=True, **plate))
    ax2.text(Q[0], yc - 0.52, "λ/4", va="top", **text)
    m0, m1 = F - 0.34 * dn, F + 0.34 * dn
    ax2.plot([m0[0], m1[0]], [m0[1], m1[1]], color=style.INK, lw=2.0, solid_capstyle="butt", zorder=4)   # the mirror M3
    for f in np.linspace(-0.31, 0.31, 6):
        p0 = F + f * dn + 0.03 * du
        p1 = p0 + 0.1 * du + 0.07 * dn
        ax2.plot([p0[0], p1[0]], [p0[1], p1[1]], color=style.INK, lw=0.5)
    ax2.text(*(F - 0.4 * dn), "M3", va="top", **text)
    ax2.text(L[0] + 0.02, yc - 0.9, "cat's eye, M3 at\nthe focus of L3", va="top", **text)
    # between the modulator and the mirror, after one pass, the carrier and the sideband shifted by f_A/2: on the way to the mirror (solid)
    # at the heights +a, back from it (dashed) at -a, parallel to the deflected beam before the lens and through the focus after it. Each
    # line starts on the face of the modulator (x = xa1), which the deflected beam crosses at an angle
    ang = np.rad2deg(tilt)
    ONE_PASS = [style.COLOR["%s, one AOM pass" % band] for band in ("carrier", "sideband")] + [style.COLOR["dark-state pump"]]
    for i, (order, a, color) in enumerate((o_, h_, c_) for (_, _, o_, h_), c_ in zip(TONES, ONE_PASS)):
        for sgn, ls, rot, f in ((1, "-", ang - 90, 0.6 + 0.1 * i), (-1, style.DASHED, ang + 90, 0.32 - 0.08 * i)):     # heads before and after the plate
            start = o + sgn * a * (dn + np.tan(tilt) * du)
            path = [start, L + sgn * a * dn, F]
            ax2.plot(*np.transpose(path), color=color, lw=width(FIBER * AOM * power(*order)), ls=ls, solid_capstyle="butt", zorder=3)
            ph = start + f * fl * du
            ax2.plot([ph[0]], [ph[1]], marker=(3, 0, rot), color=color, **dict(head, ms=5.0))
    # the legend, beside the row of the laser: the direction and the names of the tones in their colors, then the other lines and the widths
    from matplotlib.offsetbox import AnnotationBbox, HPacker, TextArea
    x0, small = 5.05, dict(fontsize=style.TEXT_MIN_PT, ha="left", va="center")

    def words(x, y, pieces):
        """a line of text at (x, y) whose pieces (text, color) have their own colors"""
        box = HPacker(children=[TextArea(t, textprops=dict(color=c, fontsize=style.TEXT_MIN_PT)) for t, c in pieces], pad=0, sep=2.4, align="baseline")
        ax2.add_artist(AnnotationBbox(box, (x, y), frameon=False, box_alignment=(0.0, 0.5), pad=0))

    named = lambda names: [(label + ("," if i + 1 < len(names) else ""), style.COLOR[tone]) for i, (label, tone) in enumerate(names)]
    ax2.plot([x0, x0 + 0.6], [yc + 3.06] * 2, color=style.INK, lw=0.9)
    words(x0 + 0.75, yc + 3.06, [("forward, +z, σ⁻:", style.INK)] + named((("control", "control"), ("F = 1 repumper", "F = 1 repumper"), ("pump", "dark-state pump"))))
    ax2.plot([x0, x0 + 0.6], [yc + 2.8] * 2, color=style.INK, lw=0.9, ls=style.DASHED)
    words(x0 + 0.75, yc + 2.8, [(("backward, −z, σ⁺, shifted by %.0f MHz:" % (1e3 * fa)).replace("-", "−"), style.INK)] + named((("F = 2 repumper", "F = 2 repumper"), ("probe", "probe"))))
    ax2.text(x0 + 0.75, yc + 2.58, "and the returned pump. All end at the optical isolator", **small)
    for i, color in enumerate(ONE_PASS[:2]):
        ax2.plot([x0 + 0.32 * i, x0 + 0.32 * i + 0.28], [yc + 2.32] * 2, color=color, lw=1.4)
    ax2.text(x0 + 0.75, yc + 2.32, "carrier and sideband after one pass of the AOM", **small)
    ax2.plot([x0, x0 + 0.6], [yc + 2.06] * 2, color=style.LIGHT, lw=width((1 - AOM) * FIBER))
    ax2.text(x0 + 0.75, yc + 2.06, "light that each pass of the AOM leaves undiffracted, blocked", **small)
    ax2.text(x0, yc + 1.78, "line width linear in log(power)", **small)
    for i in range(4):                                                   # sample widths at 1 to 1e-3 of the power of the laser
        ax2.plot([x0 + 2.62 + 0.42 * i, x0 + 2.86 + 0.42 * i], [yc + 1.78] * 2, color=style.INK, lw=width(10.0 ** -i), solid_capstyle="butt")
        ax2.text(x0 + 2.74 + 0.42 * i, yc + 1.68, ("1", "10⁻¹", "10⁻²", "10⁻³")[i], fontsize=style.TEXT_MIN_PT, ha="center", va="top")
    for i, share in enumerate((1.0, FIBER)):                             # and of the lattice light, on its own scale
        ax2.plot([x0 + 4.6 + 0.42 * i, x0 + 4.84 + 0.42 * i], [yc + 1.78] * 2, color=lattice, lw=lattice_width(share), solid_capstyle="butt")
        ax2.text(x0 + 4.72 + 0.42 * i, yc + 1.68, "%g" % share, fontsize=style.TEXT_MIN_PT, ha="center", va="top", color=lattice)
    ax2.text(x0 + 2.62, yc + 1.4, "cooling light, laser = 1", **small)
    ax2.text(x0 + 4.6, yc + 1.4, "1064 nm", **dict(small, color=lattice))
    return f1, f2, fa, Rb, power


def setup_figure(root):
    """the apparatus behind the simulation, from config.py: (a) the optics of the cooling light of the design to build now (chapter 14, the D2 line), across the width
    of the figure, every line as wide as the logarithm of the power of its tone there; (b) the loading of the atoms from the molasses into the fiber by the moving lattice,
    the lattice beams drawn with an opacity proportional to their depth U(x, z) above the fiber tip; (c) the spectra of the forward and backward beams of that design at the
    atoms; (d) the end face of the fiber under my microscope, with its two diameters"""
    import config
    from matplotlib.patches import Rectangle, Circle
    from . import trap
    ld = trap.loading()
    U0 = trap.depth_uK()
    style.setup()
    H = 20.6                                     # the height of the figure (cm); k keeps the size of panels (b) to (d) in centimeters
    k, A_BOTTOM = 18.5 / H, 13.05 / H
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, H * style.CM))
    # (b) the loading: the molasses, a cloud of Gaussian density whose sphere of MOLASSES_DIAMETER_MM holds MOLASSES_FRACTION of its atoms
    # (core.trap.molasses_sigma_mm), and the lattice light as its depth integrated along the line of sight, as the eye sees a glowing
    # beam: above the tip the Gaussian beams of radius w(z), whose integral U0 (w0^2 / w) (pi / 2)^(1/2) exp(-2 x^2 / w^2) falls as 1 / w,
    # and inside the hollow core the guided LP01 mode U0 J0(j01 r / a)^2, integrated across the core. The opacity is proportional to it
    ax = fig.add_axes([0.06, 0.06 * k, 0.49, 0.63 * k])
    ax.set_anchor("N")
    XB = 3.0 * 0.49 / 0.29                     # the half width (mm) that keeps the unit length of the y axis, 0.29 x 17.8 cm per 6 mm
    mm = 1e-3                                                             # um to mm
    h, D = config.LOADING_HEIGHT_MM, config.MOLASSES_DIAMETER_MM
    sigma = trap.molasses_sigma_mm()
    red = matplotlib.colors.to_rgb(style.COLOR["lattice light"])
    gx = np.linspace(-5.2, 5.2, 801)
    gX, gZ = np.meshgrid(gx, h + gx)
    blob = np.zeros(gX.shape + (4,))
    blob[..., :3] = 0.8 * np.array(matplotlib.colors.to_rgb(style.COLOR["reduced recoil"]))
    blob[..., 3] = np.exp(-(gX ** 2 + (gZ - h) ** 2) / (2 * sigma ** 2))             # the column density of the cloud
    ax.imshow(blob, extent=(-5.2, 5.2, h - 5.2, h + 5.2), origin="lower", interpolation="bilinear", zorder=0.5)
    w0 = config.MODE_RADIUS_UM * mm
    a_c, outer = 0.5 * config.FIBER_CORE_DIAMETER_UM * mm, 0.5 * config.FIBER_CLADDING_DIAMETER_UM * mm     # the measured fiber
    a_m = trap.core_radius_um() * mm                                    # the radius of the J0 profile of the mode
    yy = np.linspace(-a_m, a_m, 2001)
    gx_ = np.linspace(-a_c, a_c, 201)
    from scipy.integrate import trapezoid
    column_core = np.array([trapezoid(trap.profile(np.hypot(x, yy) * 1e3), yy) for x in gx_])        # U / U0 integrated, mm
    bx, bz = np.linspace(-0.4, 0.4, 401), np.linspace(0.0, 10.8, 1081)
    BX, BZ = np.meshgrid(bx, bz)
    w = w0 * np.sqrt(1 + (BZ / ld["zR_mm"]) ** 2)
    column = w0 ** 2 / w * np.sqrt(np.pi / 2) * np.exp(-2 * BX ** 2 / w ** 2)                        # U / U0 integrated, mm
    top = max(column.max(), column_core.max())
    beam = np.zeros(BX.shape + (4,), np.float32)
    beam[..., :3] = red
    beam[..., 3] = column / top
    ax.imshow(beam, extent=(-0.4, 0.4, 0.0, 10.8), origin="lower", interpolation="bilinear", zorder=1)
    for x0 in (-outer, a_c):
        ax.add_patch(Rectangle((x0, -1.0), outer - a_c, 1.0, color=style.LIGHT, lw=0))
    guided = np.zeros((2, gx_.size, 4), np.float32)
    guided[..., :3] = red
    guided[..., 3] = (column_core / top)[None, :]
    ax.imshow(guided, extent=(-a_c, a_c, -1.0, 0.0), origin="lower", interpolation="bilinear", aspect="auto", zorder=1)
    ax.add_patch(style.Arrow((0.55, h - 0.5 * D - 0.2), (0.55, 3.4), color=style.INK, lw=0.8))
    ax.text(-4.9, h, "molasses,\nabout %g µK" % config.MOLASSES_TEMPERATURE_UK, fontsize=style.TEXT_MIN_PT, va="center")
    ax.text(0.3, h + 0.5 * D + 0.35, "lattice depth\nabout %s µK\nthere" % ("%.0f" % float("%.1g" % ld["depth_uK"])), fontsize=style.TEXT_MIN_PT,
            va="bottom")
    ax.text(0.7, 4.2, "moving\nlattice", fontsize=style.TEXT_MIN_PT, va="center")
    ax.text(0.35, -0.5, "fiber, lattice depth\nabout %s µK" % ("%.0f" % float("%.1g" % U0)), fontsize=style.TEXT_MIN_PT, va="center")
    ax.set(xlim=(-XB, XB), ylim=(-1.0, 10.8), xlabel="distance from the axis (mm)", ylabel="height above the fiber tip (mm)")
    ax.set_aspect("equal")                                     # one unit length on both axes, and the same tick step
    ax.xaxis.set_major_locator(MultipleLocator(2.0))
    ax.yaxis.set_major_locator(MultipleLocator(2.0))
    style.panel(ax, "b", y=1.01)
    # the zoom on the lattice near the fiber tip, which the scale of the panel cannot resolve: the depth in a plane through the axis
    # around z0. The two counter-propagating Gaussian beams of equal power share the mode of the fiber, so that their fields add to
    # 2 E (w0 / w) exp(-r^2 / w^2) cos(k_t z - psi(z) + k_t r^2 / 2 R(z)), with the Gouy phase psi and the radius of curvature R of the
    # wavefronts: the depth is sinusoidal along z, with the period lambda_t / 2, and its sheets follow the wavefronts, bent toward the tip
    # by r^2 / 2 R. Its opacity is the depth normalized. The heights are stretched against the widths, so that a few periods fill the zoom
    # at the size of the page, and the strip beside it draws the depth on the axis against z, the sinusoid itself
    z0, xr, stretch = 0.5, 24.0, 4.0                              # mm, the half width of the zoom in um, and the stretch of its heights
    zR_um = ld["zR_mm"] * 1e3
    wz = config.MODE_RADIUS_UM * np.sqrt(1 + (z0 / ld["zR_mm"]) ** 2)                 # um
    Rz = z0 * 1e3 * (1 + (zR_um / (z0 * 1e3)) ** 2)                                   # um
    kt = 2 * np.pi / (config.TRAP_WAVELENGTH_NM * 1e-3)                               # 1 / um
    d_um = config.TRAP_WAVELENGTH_NM / 2 * 1e-3                                       # the period, um
    zx0, zy0, zw, zh = -4.9, 1.2, 8.1, 1.3                                           # the zoom in the coordinates of the panel
    zr = 2 * xr * zh / zw / stretch                                                   # its height in um
    zax = ax.inset_axes([zx0, zy0, zw, zh], transform=ax.transData)
    zax.set_gid("decoration")
    ZX, ZZ = np.meshgrid(np.linspace(-xr, xr, 801), np.linspace(-0.5 * zr, 0.5 * zr, 801))
    phase = kt * ZZ - np.arctan(z0 * 1e3 / zR_um) + kt * ZX ** 2 / (2 * Rz)
    sheet = np.zeros(ZX.shape + (4,), np.float32)
    sheet[..., :3] = red
    sheet[..., 3] = np.exp(-2 * ZX ** 2 / wz ** 2) * np.cos(phase) ** 2
    zax.imshow(sheet, extent=(-xr, xr, -0.5 * zr, 0.5 * zr), origin="lower", interpolation="bilinear", aspect="auto")
    zax.set(xlim=(-xr, xr), ylim=(-0.5 * zr, 0.5 * zr), xticks=[], yticks=[])
    zax.patch.set(facecolor="white", alpha=1.0)                                      # the zoom hides the panel behind it
    for spine in zax.spines.values():
        spine.set(visible=True, color=style.FRAME, lw=0.6)
    xs = zx0 + zw + 0.3                                                               # the strip: the depth on the axis, 0 to 1
    sax = ax.inset_axes([xs, zy0, 4.95 - xs, zh], transform=ax.transData)
    sax.set_gid("decoration")
    zz = np.linspace(-0.5 * zr, 0.5 * zr, 801)
    sax.plot(np.cos(kt * zz - np.arctan(z0 * 1e3 / zR_um)) ** 2, zz, color=style.COLOR["lattice light"], lw=1.0)
    sax.set(xlim=(0, 1.08), ylim=(-0.5 * zr, 0.5 * zr), xticks=[0, 1], yticks=[])
    sax.tick_params(labelsize=style.TEXT_MIN_PT, length=2, pad=1)
    sax.patch.set(facecolor="white", alpha=1.0)
    for side, spine in sax.spines.items():
        spine.set(visible=side in ("left", "bottom"), color=style.FRAME, lw=0.6)
    ax.text(xs + 0.5 * (4.95 - xs), zy0 + zh + 0.08, "depth on\nthe axis", fontsize=style.TEXT_MIN_PT, ha="center", va="bottom")
    ax.add_patch(Circle((0.0, z0), 0.09, fill=False, ec=style.INK, lw=0.6, zorder=3))           # where the zoom looks
    for s in (-1, 1):
        ax.plot([0.07 * s, (zx0 + 0.5 * zw) + 0.5 * zw * s], [z0 + 0.06, zy0], color=style.INK, lw=0.4, zorder=3)
    bar = 10.0 * zw / (2 * xr)                                                        # a scale bar of 10 um across
    ax.plot([zx0 + 0.05, zx0 + 0.05 + bar], [zy0 + zh + 0.17, zy0 + zh + 0.17], color=style.INK, lw=1.0, solid_capstyle="butt")
    ax.text(zx0 + 0.15 + bar, zy0 + zh + 0.17, "10 µm", fontsize=style.TEXT_MIN_PT, va="center")
    ax.text(zx0 + 0.05, zy0 + zh + 0.4, "0.5 mm above the tip,\nheights stretched %g times" % stretch, fontsize=style.TEXT_MIN_PT, va="bottom")
    ax.text(0.3, zy0 + zh + 0.1, "period %g nm,\n1/e² radius %.0f µm" % (1e3 * d_um, wz), fontsize=style.TEXT_MIN_PT, va="bottom")
    cax = ax.inset_axes([3.5, 3.5, 0.22, 2.2], transform=ax.transData)                        # the scale of the opacity
    cax.set_label("<colorbar>")
    scale = np.zeros((256, 1, 4))
    scale[..., :3] = red
    scale[:, 0, 3] = np.linspace(0.0, 1.0, 256)
    cax.imshow(scale, extent=(0, 1, 0, 1), origin="lower", aspect="auto")
    cax.set_xticks([])
    cax.set_yticks([0, 0.5, 1])
    cax.set_yticklabels(["0", "0.5", "1"])
    cax.yaxis.tick_right()
    cax.yaxis.set_label_position("right")
    cax.set_ylabel("depth integrated\nalong the view", fontsize=style.TEXT_MIN_PT, labelpad=2)
    cax.tick_params(labelsize=style.TEXT_MIN_PT)
    for side in ("top", "right"):
        cax.spines[side].set_visible(True)
    ax2 = fig.add_axes([0.02, A_BOTTOM, 0.96, 0.995 - A_BOTTOM])
    f1, f2, fa, Rb, power = optics_axes(ax2, root)
    style.panel(ax2, "a", x=0.02, y=0.985)
    source = os.path.join(places.folder(root, "14_polarization"), "results", "equal.json")
    # the spectra of the two beams at the atoms: the lines n f_EOM + m f_2 of the two drives, of power J_n(beta)^2 J_m(beta_2)^2 forward and R times that backward, shifted by f_A,
    # in two windows of one axis, around the control and around the lines near the ground hyperfine splitting
    hw = 0.5 * 20e-3                                     # the half width (GHz) of the resolution, a scanning Fabry-Perot interferometer
    named_ = {(0, 0, 1): "control", (1, 0, 1): "F = 1 repumper", (0, 1, 1): "dark-state pump", (0, 0, -1): "F = 2 repumper", (1, 0, -1): "probe", (0, 1, -1): "dark-state pump"}
    lines = [((n, m, d), n * f1 + m * f2 + (0.0 if d > 0 else fa), (1.0 if d > 0 else Rb) * power(n, m)) for n in range(-3, 4) for m in range(-3, 4) for d in (1, -1)]
    # the record: the sum of the lines and an assumed detector noise floor of mean FLOOR, as a photodiode behind the interferometer would give over a few averaged scans. Its
    # samples scatter by 30 percent, one every 5 MHz, and are interpolated between
    FLOOR, windows = 1e-4, ((-1.05, 0.55), (6.15, 7.3))
    for w, (lo, hi) in enumerate(windows):
        ax4 = fig.add_axes([(0.665, 0.838)[w], 0.56 * k, (0.162, 0.127)[w], 0.12 * k])
        here = [q for q in lines if lo < q[1] < hi and q[2] > 1e-6]
        grid = np.unique(np.concatenate([np.linspace(lo, hi, 1601)] + [x + hw * np.linspace(-6, 6, 241) for _, x, _ in here]))
        grid = grid[(grid >= lo) & (grid <= hi)]
        for key, x, y in sorted(here, key=lambda q: q[2]):
            color, y_ = style.COLOR.get(named_.get(key), style.LIGHT), y / (1 + ((grid - x) / hw) ** 2)
            ax4.plot(grid, np.maximum(y_, 1e-7), color=color, lw=1.2, ls="-" if key[2] > 0 else style.DASHED)
            ax4.fill_between(grid, 1e-7, np.maximum(y_, 1e-7), color=color, alpha=0.15, lw=0)
        knots = np.linspace(lo, hi, 209)
        noise = np.interp(grid, knots, FLOOR * np.clip(1 + 0.3 * np.random.default_rng(5 + w).standard_normal(knots.size), 0.1, None))
        ax4.plot(grid, sum(y / (1 + ((grid - x) / hw) ** 2) for _, x, y in lines) + noise, color=style.INK, lw=0.4, zorder=4)
        for tone, label, x, y, ha in ((("control", "control", 0.06, 1.0, "left"), ("F = 2 repumper", "F = 2\nrepumper", fa - 0.06, 0.45, "right")) if w == 0 else
                                      (("F = 1 repumper", "F = 1\nrepumper", 7.29, 0.6, "right"), ("probe", "probe", f1 + fa, 0.045, "center"), ("dark-state pump", "pump", f2 + 0.5 * fa, 9e-3, "center"))):
            ax4.text(x, y, label, color=style.COLOR[tone], fontsize=style.TEXT_MIN_PT, ha=ha, va="center", linespacing=0.95)
        ax4.set_yscale("log")
        ax4.set(xlim=(lo, hi), ylim=(1e-5, 6.0), xticks=((-0.5, 0.0, 0.5), (6.5, 7.0))[w])
        ax4.yaxis.set_major_locator(LogLocator(base=10, numticks=6))
        ax4.yaxis.set_minor_formatter(NullFormatter())
        for x in ((1.0,), (0.0,))[w]:                                    # the cut of the axis
            ax4.plot([x - 0.03, x + 0.03], [-0.05, 0.05], transform=ax4.transAxes, color=style.FRAME, lw=style.FRAME_PT, clip_on=False)
        if w == 0:
            ax4.set_ylabel("relative power")
            ax4.set_xlabel("frequency from the control (GHz)", x=1.04)
            style.panel(ax4, "c", y=1.04)
        else:                                                            # the second window of the same axes
            ax4.set_gid("decoration")
            ax4.spines["left"].set_visible(False)
            ax4.tick_params(axis="y", which="both", left=False, labelleft=False)
    fig.text(0.62, 0.5 * k, "the light at the atoms, as an interferometer\nof 20 MHz resolution would show it over an\nassumed noise floor of 10⁻⁴. The further\nlines of the two drives are gray",
             fontsize=style.TEXT_MIN_PT, va="top", linespacing=1.3)
    # (d) the end face of the fiber under my microscope (images/apparatus/calibration.json gives its scale, from the 158 um radius of the
    # cladding, and the center of the core), with the two diameters that the manufacturer gives
    from PIL import Image
    apparatus = os.path.join(root, "images", "apparatus")
    with open(os.path.join(apparatus, "calibration.json"), encoding="utf-8") as f:
        cal = json.load(f)
    c = cal["fiber_facet_wide.jpg"]
    image = np.asarray(Image.open(os.path.join(apparatus, "fiber_facet_wide.jpg")).convert("RGB"))
    pix = c["cladding_radius_px"] / cal["cladding_radius_um"]                                       # pixels per micrometer
    cx, cy = c["core_center_px"]
    ax3 = fig.add_axes([0.62, 0.1 * k, 0.36, 0.3 * k])
    ax3.set_anchor("C")
    ax3.set_gid("decoration")
    ax3.axis("off")
    ax3.imshow(image, extent=(-cx / pix, (image.shape[1] - cx) / pix, -(image.shape[0] - cy) / pix, cy / pix), origin="upper")
    r = cal["cladding_radius_um"] * 1.08
    ax3.set(xlim=(-r, r), ylim=(-r, r))
    ax3.set_aspect("equal")
    ax3.plot([-r + 10, -r + 110], [r - 14, r - 14], color=style.INK, lw=1.8, solid_capstyle="butt")
    ax3.text(-r + 60, r - 22, "100 µm", color=style.INK, fontsize=style.TEXT_MIN_PT, ha="center", va="top")
    style.panel(ax3, "d", x=0.0, y=1.0)
    fig.text(0.62, 0.09 * k, "the end face of the fiber, with an outer\ndiameter of %g µm and a hollow core of %g µm" % (config.FIBER_CLADDING_DIAMETER_UM, config.FIBER_CORE_DIAMETER_UM),
             fontsize=style.TEXT_MIN_PT, va="top", linespacing=1.3)
    save(fig, os.path.join(root, "images"), "setup", [source])

def modulators_figures(root):
    """the figures of docs/MODULATORS.md, for a reader new to the modulators. Fig. 1, the electro-optic modulator: (a) the power J_n(beta)^2
    of the carrier and of the first and second sidebands against the modulation index, with the indices of the two drives of the design to build
    now; (b) the comb of its forward beam, with the tones in their colors and the further lines in gray; (c) the
    comb of a phase modulator seen on a two-photon transition, a photograph from another experiment of mine. Fig. 2, the acousto-optic
    modulator: (a) Bragg diffraction by the sound wave in one pass; (b) the double pass of the back-reflection; (c) the backward components
    of one, two and three radio-frequency tones on the modulator, Eq. (P1) of the planned chapter on these tones"""
    from scipy.special import jv
    from matplotlib.patches import Rectangle, Ellipse
    from PIL import Image
    style.setup()
    sources, mod = [os.path.join(places.folder(root, "14_polarization"), "results", "equal.json")], design_modulators()
    b1, b2, f1, f2 = mod["beta"], mod["second_beta"], 1e-3 * mod["eom_MHz"], 1e-3 * mod["second_tone_MHz"]
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, 6.4 * style.CM))
    ax = fig.add_axes([0.065, 0.17, 0.22, 0.72])
    b = np.linspace(0.0, 3.0, 601)
    for n, ls, label in ((0, "-", "n = 0"), (1, style.DASHED, "n = ±1"), (2, (0, (1.0, 1.5)), "n = ±2")):
        ax.plot(b, jv(n, b) ** 2, color=style.INK, lw=1.0, ls=ls, label=label)
    for bv, said, x in ((b2, "f$_2$", -0.02), (b1, "f$_{EOM}$", 0.04)):          # the indices of the two drives
        ax.axvline(bv, color=style.LIGHT, lw=0.8, zorder=0)
        ax.text(bv + x, 1.02, said, fontsize=style.TEXT_MIN_PT, va="bottom", ha="center" if said == "f$_2$" else "left",
                transform=matplotlib.transforms.blended_transform_factory(ax.transData, ax.transAxes))
    ax.set(xlim=(0, 3), ylim=(0, 1.0), xlabel="modulation index β", ylabel="power fraction J$_n$(β)$^2$")
    ax.legend(loc="upper right", fontsize=style.TEXT_MIN_PT, handlelength=2.0, bbox_to_anchor=(1.02, 1.0))
    style.panel(ax, "a", x=-0.12, y=1.07)
    ax2 = fig.add_axes([0.355, 0.17, 0.245, 0.72])
    tones = {(0, 0): ("control", "control"), (1, 0): ("F = 1 repumper", "F = 1\nrepumper"), (0, 1): ("dark-state pump", "pump")}
    hw = 0.5 * 20e-3                             # the half width (GHz) of the resolution of Fig. 2c of the README, a scanning interferometer
    u = np.linspace(-np.arctan(5.0 / hw), np.arctan(5.0 / hw), 8001)          # samples dense near each line, x = x0 + hw tan(u)
    lines = [((n, m), n * f1 + m * f2, float(jv(n, b1) * jv(m, b2)) ** 2) for n in range(-3, 4) for m in range(-3, 4)]
    for key, x0, y in sorted(lines, key=lambda q: q[2]):
        if y < 1e-6 or abs(x0) > 16:
            continue
        color = style.COLOR[tones[key][0]] if key in tones else style.LIGHT
        ax2.plot(x0 + hw * np.tan(u), np.maximum(y * np.cos(u) ** 2, 1e-9), color=color, lw=0.9)          # y / (1 + (dx / hw)^2)
        ax2.fill_between(x0 + hw * np.tan(u), 1e-9, np.maximum(y * np.cos(u) ** 2, 1e-9), color=color, alpha=0.15, lw=0)
    for key, x, y, ha in (((0, 0), 0.7, 1.1, "left"), ((1, 0), 7.7, 0.045, "left"), ((0, 1), 6.1, 3.2e-3, "right")):
        ax2.text(x, y, tones[key][1], color=style.COLOR[tones[key][0]], fontsize=style.TEXT_MIN_PT, va="center", ha=ha, linespacing=0.95)
    ax2.set_yscale("log")
    ax2.set(xlim=(-15.5, 15.5), ylim=(1e-5, 3.0), xlabel="frequency from the control (GHz)", ylabel="power over that of the laser")
    ax2.yaxis.set_major_locator(LogLocator(base=10, numticks=6))
    ax2.yaxis.set_minor_formatter(NullFormatter())
    ax2.set_xticks((-14, -7, 0, 7, 14))
    style.panel(ax2, "b", x=-0.12, y=1.07)
    ax3 = fig.add_axes([0.64, 0.1, 0.36, 0.8])
    ax3.set_gid("decoration")
    ax3.axis("off")
    photo = np.asarray(Image.open(os.path.join(root, "images", "apparatus", "eom_comb_two_photon.jpg")).convert("RGB"))
    ax3.imshow(photo)
    ax3.set_anchor("N")
    for x, y, k in ((284, 800, "−2"), (455, 330, "−1"), (827, 262, "0"), (1185, 330, "+1"), (1351, 792, "+2")):   # the teeth k
        ax3.text(x, y, k, color="white", fontsize=style.TEXT_MIN_PT + 1, ha="center", va="bottom", fontweight="bold")
    style.panel(ax3, "c", x=0.0, y=1.02)
    save(fig, os.path.join(root, "images"), "modulator_eom", sources)
    # Fig. 2, the acousto-optic modulator
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, 6.4 * style.CM))
    kw = dict(fontsize=style.TEXT_MIN_PT)
    ax = fig.add_axes([0.0, 0.05, 0.3, 0.85])
    ax.set_gid("decoration")
    ax.axis("off")
    ax.set(xlim=(0, 6), ylim=(0, 6))
    ax.set_aspect("equal")
    ax.add_patch(Rectangle((2.0, 1.2), 2.0, 3.4, fc="#E8E8E8", ec=style.INK, lw=0.8))        # the crystal and its transducer
    ax.add_patch(Rectangle((2.0, 0.9), 2.0, 0.3, fc=style.MUTED, ec="none"))
    for y in np.arange(1.45, 4.5, 0.32):                                                      # the wave fronts of the sound
        ax.plot([2.05, 3.95], [y, y], color=style.FRAME, lw=0.5)
    ax.add_patch(style.Arrow((1.7, 1.6), (1.7, 4.2), color=style.INK, lw=0.8))
    ax.text(1.55, 4.0, "sound,\nspeed v$_s$", va="center", ha="right", **kw)
    ax.text(3.0, 0.75, "transducer, radio frequency f", ha="center", va="top", **kw)
    tb = np.deg2rad(8.0)
    y0 = 2.9
    xin, xout = 0.2, 5.9
    ax.add_patch(style.Arrow((xin, y0 - (3.0 - xin) * np.tan(tb)), (3.0, y0), color=style.INK, lw=1.2, head=""))
    ax.add_patch(style.Arrow((3.0, y0), (xout, y0 + (xout - 3.0) * np.tan(tb)), color=style.LIGHT, lw=1.2))
    ax.add_patch(style.Arrow((3.0, y0), (xout, y0 - (xout - 3.0) * np.tan(tb)), color=style.INK, lw=1.2))
    ax.text(0.2, y0 - 0.55, "light, ν$_L$", va="top", **kw)
    ax.text(5.9, y0 + (xout - 3.0) * np.tan(tb) + 0.12, "order 0,\nν$_L$", ha="right", va="bottom", **kw)
    ax.text(5.9, y0 - (xout - 3.0) * np.tan(tb) - 0.12, "order −1,\nν$_L$ − f", ha="right", va="top", **kw)
    style.panel(ax, "a", x=0.02, y=0.98)
    ax2 = fig.add_axes([0.31, 0.05, 0.4, 0.85])
    ax2.set_gid("decoration")
    ax2.axis("off")
    ax2.set(xlim=(0, 8.0), ylim=(0, 6))
    ax2.set_aspect("equal")
    yc, xa = 2.6, 3.4                                                    # the horizontal path of the order -1, and the center of the AOM
    ax2.add_patch(Rectangle((xa - 0.5, yc - 1.0), 1.0, 2.0, fc="#E8E8E8", ec=style.INK, lw=0.8))
    ax2.add_patch(Rectangle((xa - 0.5, yc - 1.25), 1.0, 0.25, fc=style.MUTED, ec="none"))
    ax2.text(xa, yc - 1.4, "AOM at f", ha="center", va="top", **kw)
    a = np.deg2rad(20.0)                                                 # twice the Bragg angle, exaggerated
    x0 = 0.2
    y0 = yc + (xa - x0) * np.tan(a)                                       # the beam from the fiber, and back to it, with arrowheads
    ax2.plot([x0, xa], [y0 + 0.07, yc + 0.07], color=style.INK, lw=1.1)
    ax2.plot([xa, x0], [yc - 0.07, y0 - 0.07], color=style.INK, lw=1.1, ls=style.DASHED)
    xm_ = 0.5 * (x0 + xa)
    ax2.plot([xm_], [0.5 * (y0 + yc) + 0.07], marker=(3, 0, -90 - np.rad2deg(a)), color=style.INK, **style.BEAM_HEAD)
    ax2.plot([xm_ - 0.5], [0.5 * (y0 + yc) + 0.5 * np.tan(a) - 0.07], marker=(3, 0, 90 - np.rad2deg(a)), color=style.INK,
             **style.BEAM_HEAD)
    ax2.plot([xa, xa + 1.3], [yc, yc - 1.3 * np.tan(a)], color=style.LIGHT, lw=1.1)
    ax2.add_patch(Rectangle((xa + 1.3, yc - 1.3 * np.tan(a) - 0.25), 0.12, 0.5, fc=style.INK, ec="none"))
    ax2.text(xa + 1.36, yc - 1.3 * np.tan(a) - 0.35, "order 0,\nblocked", ha="center", va="top", **kw)
    ax2.plot([xa, xa - 1.15], [yc - 0.06] * 2, color=style.LIGHT, lw=1.1, zorder=1)            # the light that the second pass leaves undiffracted
    ax2.add_patch(Rectangle((xa - 1.27, yc - 0.31), 0.12, 0.5, fc=style.INK, ec="none"))
    ax2.text(xa - 1.37, yc - 0.06, "order 0,\nblocked", ha="right", va="center", **kw)
    xl, xm = 5.43, 7.45                       # the lens, halfway from the AOM to the mirror (a cat's eye), and the mirror
    ax2.plot([xa, xm - 0.05], [yc + 0.06, yc + 0.06], color=style.INK, lw=1.1)
    ax2.plot([xm - 0.05, xa], [yc - 0.06, yc - 0.06], color=style.INK, lw=1.1, ls=style.DASHED)
    ax2.plot([4.3], [yc + 0.06], marker=">", color=style.INK, **style.BEAM_HEAD)
    ax2.plot([6.45], [yc - 0.06], marker="<", color=style.INK, **style.BEAM_HEAD)
    ax2.add_patch(Ellipse((xl, yc), 0.18, 1.4, fc="#DDEEF8", ec=style.FRAME, lw=0.6))
    ax2.text(xl - 0.05, yc + 0.8, "lens", ha="left", va="bottom", **kw)
    ax2.add_patch(Rectangle((4.98, yc - 0.6), 0.1, 1.2, fc="#DDEEF8", ec=style.FRAME, lw=0.6))  # the plate, in the collimated beam
    ax2.text(5.1, yc + 0.7, "λ/4", ha="right", va="bottom", **kw)
    ax2.plot([xm, xm], [yc - 0.7, yc + 0.7], color=style.INK, lw=2.0, solid_capstyle="butt")
    for y in np.linspace(yc - 0.65, yc + 0.65, 6):
        ax2.plot([xm + 0.03, xm + 0.13], [y, y + 0.08], color=style.INK, lw=0.5)
    ax2.text(xm, yc - 0.85, "mirror", ha="center", va="top", **kw)
    ax2.text(4.0, yc + 0.15, "ν$_L$ − f", ha="center", va="bottom", **kw)
    ax2.text(x0, yc + (xa - x0) * np.tan(a) + 0.3, "from the fiber, ν$_L$ (solid)", va="bottom", **kw)
    ax2.text(x0, yc - 0.65, "back to the fiber,\nν$_L$ − 2f = ν$_L$ + f$_A$\n(dashed)", va="top", **kw)
    style.panel(ax2, "b", x=0.02, y=0.98)
    ax3 = fig.add_axes([0.775, 0.2, 0.205, 0.66])
    xi = 0.5
    cases = (("one tone", [1.0], -0.25, style.LIGHT), ("two tones", [1.0, xi], 0.0, style.COLOR["probe"]),
             ("three tones", [1.0, xi, xi], 0.25, style.COLOR["F = 2 repumper"]))
    for label, amps, dx, color in cases:
        comp = np.convolve(amps, amps)                       # the amplitude at each sum of two drive frequencies, Eq. (P1)
        powers = comp ** 2 / np.sum(comp ** 2)
        for k, p in enumerate(powers):
            ax3.plot([k + dx, k + dx], [0, p], color=color, lw=2.2, solid_capstyle="butt", label=label if k == 0 else None)
    ax3.set(xlim=(-0.6, 4.6), ylim=(0, 1.05), xlabel="extra shift k (Δf)", ylabel="power fraction")
    ax3.set_xticks(range(5))
    ax3.legend(loc="upper right", fontsize=style.TEXT_MIN_PT, handlelength=1.2)
    style.panel(ax3, "c", y=1.04)
    save(fig, os.path.join(root, "images"), "modulator_aom", [])


# the figure of the README of the repository ---------------------------------------------------------------------------------------------
def is_cloud(root, chapter):
    """whether the chapter describes a cloud of atoms across the core (core.cloud, core.orbits), and not one atom on the fiber axis"""
    with open(os.path.join(places.folder(root, chapter), "run.py"), encoding="utf-8") as f:
        text = f.read()
    return "PROBLEM = cloud." in text or "PROBLEM = orbits." in text


def latest_chapter(root, on_axis=False):
    """the folder of the highest chapter with a stored optimum; with on_axis, the highest chapter of an atom on the fiber axis"""
    return max(d for d in places.numbered(root) if os.path.exists(os.path.join(places.folder(root, d), "results", "optimum.json"))
               and (not on_axis or not is_cloud(root, d)))


def _sci_text(x):
    """x with two significant digits, as 0.89 or 1.1 × 10⁻³"""
    if x >= 0.01:
        return "%.2f" % x
    k = int(np.floor(np.log10(x)))
    return "%.1f × 10%s" % (x / 10 ** k, str(k).replace("-", "⁻").translate(str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")))


def axis_fano(root):
    """the excitation spectrum of the clock Lambda system (core.spectrum.of) at the default optimum of the latest chapter of one atom on the axis, whose lowest value docs/LIMITATIONS.md quotes"""
    import importlib.util
    from . import optimize as O, spectrum as SP
    chapter = latest_chapter(root, on_axis=True)
    spec = importlib.util.spec_from_file_location("chapter_run", os.path.join(places.folder(root, chapter), "run.py"))
    run = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(run)
    o = O.load(os.path.join(places.folder(root, chapter), "results"), "optimum.json")
    return SP.of(run.PROBLEM, run.PROBLEM.settings(np.array(o["refinement"]["x"])))


def design_light(root):
    """(results file, {extinction ratio: row}, Fano profile): the clouds in the light of the design to build now, optimized for each purity (chapter 14), and the excitation spectrum of its clock Lambda system in pure light for
    an atom on the axis, which Fig. 1b of the README draws and its caption quotes"""
    from . import optima, optimize as O, spectrum as SP
    path, name = os.path.join(places.folder(root, "14_polarization"), "results"), "D2 clock, EOM"
    rows = {r["extinction_dB"]: r for r in O.load(path, "equal.json")["rows"] if r["name"] == name}
    return os.path.join(path, "equal.json"), rows, SP.in_cloud(*optima.point(name, rows[None]["y"]), 0.0)


def concept_figure(root):
    """the opening figure of the README of the repository: (a) the geometry, not to scale; (b) the Fano profile of the clock Lambda system
    on a logarithmic scale, with its values at the carrier and the two sidebands and their ratio marked, for an atom on the axis in the
    light of the design to build now (design_light), and (c) <n> of the moving cloud against time in this light, for three purities"""
    from matplotlib.patches import Rectangle
    from . import spectrum as SP
    source, clouds, f = design_light(root)
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, 6.2 * style.CM))
    fig.set_gid(style.TEXT_OFF_DATA)                                         # no label on the curve or on a line that guides the eye
    style.setup()
    ax = fig.add_axes([0.0, 0.08, 0.355, 0.80])
    ax.set(xlim=(0, 10), ylim=(-3.55, 3.25))
    ax.axis("off")
    ax.set_gid("decoration")                                                 # a drawing, without data axes
    core_y, wall, ends, period = 1.25, 0.7, (0.4, 9.6), 0.44                 # the hollow core, the wall, the fiber and the sites, not to scale
    glass = matplotlib.colors.LinearSegmentedColormap.from_list("glass", ["#E9EEF3", "#B9C6D3"])
    for y0, flip in ((core_y, False), (-core_y - wall, True)):               # the fiber wall around the hollow core, shaded toward its outside
        g = np.linspace(0, 1, 64)[:, None] * np.ones((1, 8))
        ax.imshow(g[::-1] if flip else g, extent=(ends[0], ends[1], y0, y0 + wall), origin="lower", aspect="auto", cmap=glass,
                  interpolation="bicubic", zorder=1)
        ax.add_patch(Rectangle((ends[0], y0), ends[1] - ends[0], wall, facecolor="none", edgecolor=style.FRAME, lw=style.FRAME_PT, zorder=2))
    z, y = np.meshgrid(np.linspace(*ends, 1600), np.linspace(-core_y, core_y, 280))
    lattice = np.cos(np.pi * (z - ends[0] - period / 2) / period) ** 2 * np.exp(-2 * y ** 2 / 0.97 ** 2)   # the standing wave of the
    pale = matplotlib.colors.LinearSegmentedColormap.from_list("lattice", ["#FFFFFF", "#F2A3A4"])          # LP01 mode, 1/e^2 radius
    ax.imshow(lattice, extent=(ends[0], ends[1], -core_y, core_y), origin="lower", aspect="auto", cmap=pale, vmin=0, vmax=1,
              interpolation="bilinear", zorder=1)                                                          # 0.78 of the core radius
    ax.plot(ends, [0, 0], color=style.MUTED, lw=style.FRAME_PT, ls=(0, (6, 2, 1, 2)), zorder=2)                 # the fiber axis
    sites = ends[0] + period / 2 + period * np.arange(int((ends[1] - ends[0]) / period))
    rng = np.random.default_rng(11)                                          # atoms in the sites, none to four per site, held in place
    counts = (2, 3, 1, 0, 4, 2, 1, 3, 2, 4, 0, 2, 3, 1, 4, 2, 1, 3, 2, 3)[:len(sites)]
    zr, yr = sites[3], 0.74                                                  # an atom at the distance r from the axis, alone in its site
    atoms = [(zr, yr)]
    for zc, k in zip(sites, counts):
        ys = []
        while len(ys) < k:
            v = rng.normal(0.0, 0.40)
            if abs(v) < 0.92 and all(abs(v - u) > 0.2 for u in ys):
                ys.append(v)
        atoms += [(zc, v) for v in ys]
    za, ya = np.array(atoms).T
    shade = [("#1D2B4A", 1.0, 0.0), ("#41598A", 0.72, 0.18), ("#7F95C2", 0.42, 0.34), ("#FFFFFF", 0.16, 0.42)]   # a sphere lit from the
    size = 2.6                                                                                                       # upper left (points)
    for color, scale, shift in shade:
        offset = matplotlib.transforms.offset_copy(ax.transData, fig=fig, x=-shift * size, y=shift * size, units="points")
        ax.scatter(za, ya, s=(scale * size) ** 2, color=color, edgecolors="none", transform=offset, zorder=5)
    ax.add_patch(style.Arrow((zr, 0.0), (zr, yr), head="end", color=style.INK, lw=style.FRAME_PT, shrinkB=2.2, zorder=4))
    ax.text(zr - 0.1, 0.42 * yr, "r", fontsize=style.TEXT_MIN_PT + 1, style="italic", ha="right", va="center", zorder=6)
    ax.text(ends[0] + 0.2, core_y + wall / 2, "hollow-core fiber", fontsize=style.TEXT_MIN_PT, va="center", zorder=6)
    ax.add_patch(style.Arrow((0.6, 2.35), (9.4, 2.35), color=style.COLOR["control"], lw=1.2))
    ax.add_patch(style.Arrow((9.4, -2.35), (0.6, -2.35), color=style.COLOR["probe"], lw=1.2, linestyle=style.DASHED))
    ax.text(0.6, 2.58, "control (+z, σ⁻)", fontsize=style.TEXT_MIN_PT, color=style.COLOR["control"], va="bottom")
    ax.text(0.6, -2.58, "probe (−z, σ⁺)", fontsize=style.TEXT_MIN_PT, color=style.COLOR["probe"], va="top")
    ax.add_patch(style.Arrow((7.7, 2.8), (9.4, 2.8), color=style.INK, lw=1.0))
    ax.text(7.5, 2.8, "B", fontsize=style.TEXT_MIN_PT + 1, ha="right", va="center")
    ax.text(9.4, -2.58, "⁸⁷Rb atoms in the\n1064 nm lattice", fontsize=style.TEXT_MIN_PT, ha="right", va="top", linespacing=1.0)
    ax2 = fig.add_axes([0.43, 0.2, 0.29, 0.62])
    w = 2.2 * f.sideband
    nu = np.linspace(-w, w, 2001)
    kHz = SP.TWO_PI * 1e-3
    clock = style.COLOR["interference sublevel"]                            # the clock Lambda system, vermilion as in Figs. 7.5 and 7.6
    S = f.spectrum(nu) / f.S0
    bottom, top = 1e-4, 3.0
    ax2.fill_between(nu / kHz, bottom, S, color=clock, alpha=0.14, lw=0, zorder=1)
    ax2.plot(nu / kHz, S, color=clock, lw=style.DATA_PT, zorder=3)
    m = f.metrics()                                                          # S at the carrier and the two sidebands, over S_0
    red, blue = f.sideband / kHz, -f.sideband / kHz
    for x, label, value in ((blue, "blue\n(heats)", m["blue"]), (0.0, "carrier", m["carrier"]), (red, "red\n(cools)", m["red"])):
        ax2.plot([x] * 2, [value, top], color=style.LIGHT, lw=style.FRAME_PT, zorder=0)   # from the point up to the label
        ax2.text(x, 1.02, label, transform=matplotlib.transforms.blended_transform_factory(ax2.transData, ax2.transAxes),
                 fontsize=style.TEXT_MIN_PT, ha="center", va="bottom", linespacing=1.0)
        ax2.plot([x], [value], marker="o", ms=3.6, color=style.INK, mec="white", mew=0.6, ls="none", zorder=5)
    ax2.text(red - 24.0, 1.25 * m["red"], _sci_text(m["red"]), fontsize=style.TEXT_MIN_PT, ha="right", va="bottom")          # above the dotted line, since the narrow resonance peaks on the other side of the sideband
    ax2.text(blue - 30.0, m["blue"] * 3.6, _sci_text(m["blue"]), fontsize=style.TEXT_MIN_PT, ha="right", va="center")
    ax2.text(0.0, m["carrier"] * 0.32, _sci_text(m["carrier"]), fontsize=style.TEXT_MIN_PT, ha="center", va="center")
    xa = 0.25 * blue                        # the ratio of the two sidebands, drawn where the spectrum lies below both of them, with its
                                            # label between the arrow and the line of the blue sideband
    assert f.spectrum([xa * kHz])[0] / f.S0 < m["blue"]
    for x0, value in ((blue, m["blue"]), (red, m["red"])):
        ax2.plot([x0, xa], [value, value], color=style.MUTED, lw=style.FRAME_PT, ls=style.DOTTED, zorder=2)
    ax2.add_patch(style.Arrow((xa, m["blue"]), (xa, m["red"]), head="both", color=style.INK, lw=style.FRAME_PT, zorder=4))
    ax2.text(0.5 * (blue + xa), np.sqrt(m["blue"] * m["red"]), "×%.0f" % m["asymmetry"], fontsize=style.TEXT_MIN_PT + 0.5, ha="center",
             va="center")                   # midway between the line of the blue sideband and the arrow
    ax2.set(xlabel="probe offset ν/2π (kHz)", ylabel="S(ν)/S₀", xlim=(-w / kHz, w / kHz), yscale="log", ylim=(bottom, top))
    style.panel(ax2, "b", y=1.1)
    ax3 = fig.add_axes([0.80, 0.2, 0.18, 0.62])
    for k, (dB, name, look) in enumerate(((10.0, "10 dB", dict(ls=style.DOTTED, marker="^")), (20.0, "20 dB", dict(ls=style.DASHED, marker="o", mfc="white")), (None, "pure light", dict(ls="-", marker="s")))):
        t, n_t = np.array(clouds[dB]["times_us"]) * 1e-3, np.array(clouds[dB]["n_t"])
        ax3.plot(t, n_t, ms=3.0, lw=style.DATA_PT, color=style.COLOR["D2 line"], label=name, zorder=3 + k, **look)
    ax3.set(yscale="log", xlabel="time (ms)", ylabel="⟨n⟩", xlim=(0, 10.6), ylim=(1e-2, 12.0), xticks=[0, 5, 10])           # a linear time, on which the three curves part
    ax3.legend(loc="upper right", fontsize=style.TEXT_MIN_PT, handlelength=1.7, borderaxespad=0.1, labelspacing=0.25)
    style.panel(ax3, "c", y=1.1)
    top = 0.2 + 1.1 * 0.62                                                   # the panel labels of (b) and (c), in the coordinates of the figure
    style.panel(ax, "a", x=0.06, y=(top - 0.08) / 0.80)
    save(fig, os.path.join(root, "images"), "concept", [source])


def designs(root):
    """{design: (its results file, the row of its cloud)} for the three designs of the README: now, the D2 line with the second tone on the EOM (chapter 13); model, the D1 line
    without a pump near zero field (chapter 11 at the settings of chapter 10); later, the D1 line with a pump at 780 nm at the clock field (chapter 12)"""
    from . import optimize as O
    at = lambda chapter, name: (os.path.join(places.folder(root, chapter), "results", name), O.load(os.path.join(places.folder(root, chapter), "results"), name))
    p13, q13 = at("13_second_drive", "final.json")
    p11, q11 = at("11_d2_line", "cloud.json")
    p12, q12 = at("12_pump_laser", "final.json")
    return {"now": (p13, next(r for r in q13["lines"]["D2"]["rows"] if r["name"] == "second tone on the EOM")),
            "model": (p11, dict(q11["points"]["D1"]["cloud"], x=q11["points"]["D1"]["x"])),
            "later": (p12, next(r for r in q12["lines"]["D1"]["rows"] if r["name"] == "pump, clock field" and r["start"] == "|1,-1>"))}


def headline_figure(root):
    """the effect of each refinement of the model on <n> and what optimizing the settings again recovers: <n> after 10 ms from the default start at
    the optimum of each chapter (filled), and at the optimum of the previous chapter evaluated in the model of the chapter (open), with the
    factor gained by optimizing again; drawn from the optimum of every chapter into images/ of the repository"""
    import textwrap
    from . import optimize as O
    rows = []
    for chapter in places.numbered(root):
        path = os.path.join(places.folder(root, chapter), "results", "optimum.json")
        if os.path.exists(path):
            o = O.load(os.path.dirname(path), "optimum.json")
            r = o["refinement"]
            first = r.get("first_start", r["path"][0]) if "path" in r else None
            with open(os.path.join(places.folder(root, chapter), "README.md"), encoding="utf-8") as f:
                title = f.readline().lstrip("# ").strip().split(". ", 1)[1]
            cloud = is_cloud(root, chapter)
            prev = os.path.join(os.path.dirname(path), "previous.json")     # the previous optimum evaluated in this model, when stored
            before = O.load(os.path.dirname(path), "previous.json")["n_10ms"] if os.path.exists(prev) else np.exp(first[1]) if first else np.nan
            kept = first is not None and bool(np.allclose(r["x"], first[0]))   # a search that ends where it began keeps the settings
            rows.append((int(chapter[:2]), o["n_10ms"], before, path, title, cloud, kept))
    x, n, before = (np.array([r[i] for r in rows], float) for i in range(3))
    blue, light_blue = style.OKABE_ITO["blue"], "#9CC5E3"
    fig, ax = style.figure("two", 8.6)
    fig.subplots_adjust(left=0.08, right=0.99, bottom=0.3, top=0.86)
    ax.yaxis.grid(True, which="major", color=style.LIGHT, lw=0.4)
    ax.set_axisbelow(True)
    if any(r[5] for r in rows):                                   # the chapters of a cloud, which a reader must not compare with the axis
        x0 = min(r[0] for r in rows if r[5]) - 0.5
        ax.axvspan(x0, x[-1] + 0.5, color=style.LIGHT, alpha=0.18, lw=0, zorder=0)
        ax.text(x0 + 0.1, 0.03, "the cloud", fontsize=style.TEXT_MIN_PT, color=PREVIOUS, va="bottom",
                transform=matplotlib.transforms.blended_transform_factory(ax.transData, ax.transAxes))
    ax.plot(x, n, color=light_blue, lw=1.0, zorder=2, gid="as computed")          # the chapters are separate models, with nothing between them
    for xi, a, b, kept in zip(x, n, before, [r[6] for r in rows]):
        if np.isfinite(b) and b > 1.02 * a and not kept:
            ax.add_patch(style.Arrow((xi, b), (xi, a), color=PREVIOUS, lw=0.7, shrinkA=3, shrinkB=3, zorder=3))
            g = b / a
            ax.text(xi + 0.12, np.sqrt(a * b), "×%s" % ("%.0f" % g if g >= 10 else "%.1f" % g if g >= 1.1 else "%.2f" % g),
                    fontsize=style.TEXT_MIN_PT, color=PREVIOUS, va="center", ha="left")
        elif np.isfinite(b):
            # no gain to draw: the search kept the settings of the previous chapter (chapter 10, whose two values are independent runs of
            # the trajectories at the same settings), or moved them by less than the resolution of the figure
            ax.text(xi, a * 0.55, "settings\nkept" if kept else "×%.2f" % (b / a), fontsize=style.TEXT_MIN_PT, color=PREVIOUS, va="top",
                    ha="center", linespacing=1.1)
    ax.plot(x, before, ls="none", marker="s", ms=5.0, mfc="white", mec=PREVIOUS, mew=0.9, zorder=4)
    ax.plot(x, n, ls="none", marker="o", ms=5.5, color=blue, zorder=5)
    ax.set_xticks(x)
    ax.set_xticklabels(["%d\n%s" % (r[0], textwrap.fill(r[4], 12)) for r in rows], fontsize=style.TEXT_MIN_PT)
    ax.set(yscale="log", ylabel="⟨n⟩ after 10 ms", xlabel="chapter", xlim=(x[0] - 0.5, x[-1] + 0.5))
    fig.legend([Line2D([], [], ls="none", marker="o", ms=5.5, color=blue),
                Line2D([], [], ls="none", marker="s", ms=5.0, mfc="white", mec=PREVIOUS, mew=0.9),
                Line2D([], [], color=PREVIOUS, lw=0.7, marker=">", ms=3)],
               ["optimum of the chapter", "optimum of the previous chapter, evaluated in this model",
                "gain from optimizing the settings again"], loc="upper center", ncol=3, bbox_to_anchor=(0.5, 1.0), handlelength=1.6,
               columnspacing=1.4)
    sources = [r[3] for r in rows] + [os.path.join(os.path.dirname(r[3]), "previous.json") for r in rows
                                      if os.path.exists(os.path.join(os.path.dirname(r[3]), "previous.json"))]
    save(fig, os.path.join(root, "images"), "headline", sources)



TRACKING_VARIANTS = (("optimum.json", "o", "200/30 µK"), ("optimum_colder.json", "v", "100/15 µK"),
                     ("optimum_hotter.json", "^", "400/60 µK"), ("optimum_highfield.json", "D", "200/30 µK at high field"))


def tracking_rows(root, name="optimum.json"):
    """the optimum stored in the file name (the default start; optimum_colder.json, optimum_hotter.json or optimum_highfield.json for the
    other optima) in every chapter that has one, with the coordinates that the chapter holds at the values of the previous chapter
    (PROBLEM.frozen in its run.py) and whether the field is a setting of its search"""
    import re
    from . import optimize as O
    rows = []
    for chapter in places.numbered(root):
        path = os.path.join(places.folder(root, chapter), "results", name)
        if not os.path.exists(path):
            continue
        o = O.load(os.path.dirname(path), name)
        with open(os.path.join(places.folder(root, chapter), "run.py"), encoding="utf-8") as f:
            m = re.search(r"^PROBLEM\.frozen\s*=\s*\(([\d,\s]*)\)", f.read(), re.M)
        coords = o.get("coordinates") or []
        frozen = {coords[int(i)] for i in m.group(1).split(",") if i.strip()} if m else set()
        free = lambda name: name in coords and name not in frozen
        s = o["settings"]
        rows.append(dict(chapter=int(chapter[:2]), path=path, s=s, B=s.get("B_G", o.get("model", {}).get("B_G")),
                         B_free=free("B (G)"), aom_free=free("f_A (MHz)"), R_free=free("log10 R")))
    return rows


def tracking_figure(root):
    """how the optimal settings move from chapter to chapter: (a) the detuning of the control, (b) the Rabi frequencies, (c) the two-photon
    detunings of the tones and between the light-shifted clock states, (d) the magnetic field, (e, f) the frequency and the index of the
    electro-optic modulator, (g) the forward power at the atoms and (h) the shift of the acousto-optic modulator, with its drive frequency
    on the right axis. The optimum of the default start is drawn as circles joined by a line, those of the colder and the hotter starts as
    triangles beside it and the optimum at high field as diamonds (TRACKING_VARIANTS). A filled marker is a setting optimized in the
    chapter, an open one a setting the chapter holds: the field before it becomes a setting, and the coordinates a chapter keeps at the
    values of the previous one"""
    from matplotlib.patches import Patch
    rows = tracking_rows(root)
    variants = [(tracking_rows(root, name), marker) for name, marker, _ in TRACKING_VARIANTS[1:]]
    ch = np.array([r["chapter"] for r in rows])
    blue = style.OKABE_ITO["blue"]
    c_control, c_probe = style.tone_color("control"), style.tone_color("probe")
    fig, axes = style.figure("two", 11.0, nrows=2, ncols=4, sharex=True)
    fig.subplots_adjust(left=0.065, right=0.91, bottom=0.09, top=0.78, wspace=0.6, hspace=0.42)
    ax = axes.ravel()
    plain = matplotlib.ticker.FuncFormatter(lambda v, _: "%g" % v)
    OFFSET = {"v": -0.27, "^": 0.27, "D": 0.0}       # the colder and the hotter optima beside the default one, the optimum at high field on it
    VARIANT_LINE = {"v": style.DOTTED, "^": (0, (3.0, 1.2, 1.0, 1.2))}
    high = style.OKABE_ITO["vermilion"]               # the edge of the optimum at high field, and the line that joins its chapters

    def series(a, key, color, marker="o", held=None, label=None, scale=1.0):
        """the setting key (times scale) of the default optimum, joined by a line, with the other optima of TRACKING_VARIANTS beside it;
        held(row) tells whether the chapter holds the setting. Returns the legend handle and every value drawn, for the axis limits"""
        held = held or (lambda r: False)
        value = lambda r: scale * (r["B"] if key == "B" else r["s"].get(key, np.nan)) if not (key == "B" and r["B"] is None) else np.nan
        y = np.array([value(r) for r in rows], float)
        ok = np.isfinite(y)
        a.plot(ch[ok], y[ok], color=color, lw=0.8, alpha=0.45, zorder=2)
        for xi, yi, r in zip(ch[ok], y[ok], [r for r, k in zip(rows, ok) if k]):
            a.plot([xi], [yi], ls="none", marker=marker, ms=4.0, mec=color, mew=0.9, mfc="white" if held(r) else color, zorder=4)
        drawn = list(y[ok])
        for other, m in variants:
            xs, vs = [], []
            for r in other:
                v = value(r)
                if np.isfinite(v):
                    if m == "D":             # larger than the circle and under it, so that an equal value shows as a ring around it
                        a.plot([r["chapter"]], [v], ls="none", marker="D", ms=5.6, mec=high, mew=1.0, mfc="white" if held(r) else color,
                               zorder=3)
                    else:
                        a.plot([r["chapter"] + OFFSET[m]], [v], ls="none", marker=m, ms=3.2, mec=color, mew=0.8,
                               mfc="white" if held(r) else color, alpha=0.6, zorder=3)
                    xs.append(r["chapter"])
                    vs.append(v)
            if m == "D" and len(xs) > 1:
                a.plot(xs, vs, color=high, lw=0.7, ls=style.DASHED, alpha=0.7, zorder=2)
            elif len(xs) > 1:                # the colder and the hotter optima joined by their own lines, so that their trends read
                a.plot(np.array(xs) + OFFSET[m], vs, color=color, lw=0.6, ls=VARIANT_LINE[m], alpha=0.45, zorder=2)
            drawn += vs
        return Line2D([], [], color=color, lw=0.8, marker=marker, ms=4.0, mfc=color, mec=color, label=label), np.array(drawn)

    def log_axis(a, y, label):
        y = y[np.isfinite(y) & (y > 0)]
        lo, hi = np.log10(y.min()), np.log10(y.max())
        pad = max(0.15, 0.12 * (hi - lo))
        a.set(yscale="log", ylabel=label, ylim=(10 ** (lo - pad), 10 ** (hi + pad)))
        span = hi - lo + 2 * pad                     # ticks at 1, 2, 5 or at 1, 3 times the powers of ten, whichever the span allows
        mantissas = (1, 2, 5) if span <= 1.5 else (1, 3) if span <= 2.5 else (1,)
        ticks = [m * 10.0 ** e for e in range(int(np.floor(lo - pad)), int(np.ceil(hi + pad)) + 1) for m in mantissas]
        a.yaxis.set_major_locator(matplotlib.ticker.FixedLocator([v for v in ticks if 10 ** (lo - pad) <= v <= 10 ** (hi + pad)]))
        a.yaxis.set_major_formatter(plain)
        a.yaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())

    def linear_axis(a, y, label, zero=False):
        y = y[np.isfinite(y)]
        lo, hi = (min(y.min(), 0.0), max(y.max(), 0.0)) if zero else (y.min(), y.max())
        pad = 0.12 * (hi - lo) if hi > lo else 0.05 * max(abs(hi), 1e-9)
        a.set(ylabel=label, ylim=(lo - pad, hi + pad))

    _, y = series(ax[0], "Delta_MHz", blue)
    log_axis(ax[0], y, "Δ/2π (MHz)")
    hc, yc = series(ax[1], "Omega_c_MHz", c_control, label="control Ω$_c$")
    hp, yp = series(ax[1], "Omega_p_MHz", c_probe, marker="s", label="probe Ω$_p$")
    log_axis(ax[1], np.concatenate([yc, yp]), "Rabi frequency/2π (MHz)")
    ht, yt = series(ax[2], "delta_kHz", style.MUTED, marker="s", label="δ, tones")
    he, ye = series(ax[2], "delta_eff_kHz", blue, label=r"δ$_{\rm eff}$, clock states")
    ax[2].axhline(0, color=style.LIGHT, lw=0.6, zorder=1)
    linear_axis(ax[2], np.concatenate([yt, ye]), "two-photon detuning/2π (kHz)", zero=True)
    _, B = series(ax[3], "B", blue, held=lambda r: not r["B_free"])
    ax[3].set_yscale("symlog", linthresh=0.01, linscale=0.5)
    ax[3].set_ylim(-0.003, 2.5 * np.nanmax(B))
    ticks = [v for v in (0, 0.01, 0.1, 1, 10) if v <= 2.5 * np.nanmax(B)]
    ax[3].set_yticks(ticks)
    ax[3].set_yticklabels(["%g" % v for v in ticks])
    ax[3].set(ylabel="field along the axis B (G)")
    _, y = series(ax[4], "eom_MHz", blue, scale=1e-3)
    linear_axis(ax[4], y, r"$f_{\rm EOM}$ (GHz)")
    _, y = series(ax[5], "beta", blue)
    linear_axis(ax[5], y, "modulation index β", zero=True)
    _, y = series(ax[6], "P_forward_uW", blue)
    linear_axis(ax[6], y, "forward power (µW)", zero=True)
    _, y = series(ax[7], "aom_MHz", blue, held=lambda r: not r["aom_free"])
    linear_axis(ax[7], y, r"shift $f_{\rm A}$ (MHz)")
    sec = ax[7].secondary_yaxis("right", functions=(lambda y: -y / 2, lambda d: -2 * d))
    sec.set_ylabel(r"drive $-f_{\rm A}/2$ (MHz)")
    first_cloud = min((r["chapter"] for r in rows if is_cloud(root, os.path.basename(os.path.dirname(os.path.dirname(r["path"]))))),
                      default=None)
    for i, a in enumerate(ax):
        a.set_xlim(ch[0] - 0.5, ch[-1] + 0.5)
        a.set_xticks(ch)
        # every chapter has a tick, and the even ones a label, so that the labels of two-digit chapters do not run together
        a.set_xticklabels([str(c) if c % 2 == 0 else "" for c in ch])
        if first_cloud is not None:
            a.axvspan(first_cloud - 0.5, ch[-1] + 0.5, color=style.LIGHT, alpha=0.18, lw=0, zorder=0)
        if i >= 4:
            a.set_xlabel("chapter")
        style.panel(a, "abcdefgh"[i], y=1.08)
    starts = [Line2D([], [], ls="none", marker="o", ms=4.0, color=blue)] + \
        [Line2D([], [], ls=VARIANT_LINE[m], lw=0.6, marker=m, ms=3.4, color=blue, alpha=0.6) for _, m, _ in TRACKING_VARIANTS[1:3]] + \
        [Line2D([], [], ls=style.DASHED, lw=0.7, marker="D", ms=5.0, mfc=blue, mec=high, mew=1.0, color=high)]
    fig.legend(starts + [Line2D([], [], ls="none", marker="o", ms=4, mfc="white", mec=blue, mew=0.9),
                         Patch(color=style.LIGHT, alpha=0.18 * 2.5, lw=0), hc, hp, ht, he],
               ["optimum from %s" % label for _, _, label in TRACKING_VARIANTS] +
               ["held in the chapter", "the cloud", "(b) control Ω$_c$", "(b) probe Ω$_p$",
                "(c) δ of the tones", r"(c) δ$_{\rm eff}$ of the clock states"], loc="upper center", ncol=4,
               bbox_to_anchor=(0.5, 1.0), handlelength=1.4, columnspacing=1.6)
    save(fig, os.path.join(root, "images"), "tracking", [r["path"] for r in rows] + [r["path"] for other, _ in variants for r in other])


# the figures that take the place of tables on a split page (core.pages: processes_block, starts_block, start_states_block and
# convergence_blocks), which a chapter requests in its plots.py ------------------------------------------------------------------------------
HATCH = "////"                                  # the second bar of a pair, beside its fill, as in the bars of the two Lambda systems
STARTS = ("colder", "default", "hotter")
START_MARK = {"colder": "v", "default": "o", "hotter": "s"}         # with the line styles START_STYLE, so that color is never the only cue


def _two(x):
    """a positive number at two significant digits, without a power of ten between 10^-3 and 10^4: 0.43, 3.2, 28, 200"""
    return "%.*f" % (max(0, 1 - int(np.floor(np.log10(abs(x))))), x)


def _signed_text(x, digits):
    return ("%+.*f" % (digits, x)).replace("-", "−")


def _pair_bars(ax, x, values, color, width, log_floor=None, horizontal=False):
    """two bars side by side at each x, the first filled and the second hatched, in the given color (one per x); with log_floor, on a
    logarithmic axis whose bars rise from log_floor; horizontal bars with horizontal, the first above the second"""
    for k, offset in enumerate((-0.5 * width, 0.5 * width)):
        v = np.array([p[k] for p in values], float)
        base = log_floor if log_floor is not None else 0.0
        shown = v > 0 if log_floor is not None else np.ones(len(v), bool)
        at, colors = np.asarray(x, float)[shown], list(np.asarray(color, object)[shown])
        kw = dict(color=colors, hatch=HATCH if k else None, edgecolor="white", linewidth=0)
        if horizontal:
            ax.barh(at - offset, (v - base)[shown], height=width, left=base, **kw)
        else:
            ax.bar(at + offset, (v - base)[shown], width=width, bottom=base, **kw)


def processes_figure(rows, images, sources, name):
    """the light shift (a) and the rate of excitation (b) of each clock state by each tone and by all of them, through the couplings that the
    master equation eliminates (rows of core.pages.clock_processes): each tone in its color, |1,-1> filled and |2,+1> hatched, with the value
    of each bar"""
    from matplotlib.patches import Patch
    names = [r[0] for r in rows] + ["all four"]
    shifts = [(r[1], r[2]) for r in rows] + [(sum(r[1] for r in rows), sum(r[2] for r in rows))]
    rates = [(r[3], r[4]) for r in rows] + [(sum(r[3] for r in rows), sum(r[4] for r in rows))]
    colors = [style.tone_color(r[0]) for r in rows] + [style.MUTED]
    y = np.arange(len(names))[::-1].astype(float)
    y[-1] -= 0.25                                                   # the sum apart from the tones
    h = 0.38
    fig, (a, b) = style.figure("two", 7.6, ncols=2, sharey=True)
    fig.subplots_adjust(left=0.13, right=0.98, bottom=0.15, top=0.84, wspace=0.12)
    _pair_bars(a, y, shifts, colors, h, horizontal=True)
    a.axvline(0.0, color=style.FRAME, lw=style.FRAME_PT)
    span = max(abs(v) for p in shifts for v in p)
    gap = 0.03 * span
    for i, p in enumerate(shifts):
        for k, v in enumerate(p):
            zero = abs(v) < 0.005
            a.text(v + (gap if v >= 0 or zero else -gap), y[i] + (0.5 - k) * h, "0" if zero else _signed_text(v, 2),
                   fontsize=style.TEXT_MIN_PT, ha="left" if v >= 0 or zero else "right", va="center")
    lo, hi = min(v for p in shifts for v in p), max(v for p in shifts for v in p)
    a.set(xlim=(min(lo, 0.0) - 0.35 * span, max(hi, 0.0) + 0.35 * span), xlabel="light shift/2π (kHz)", ylabel="tone")   # space for the values
    floor = 10 ** np.floor(np.log10(min(v for p in rates for v in p if v > 0)) - 1)
    top = max(v for p in rates for v in p)
    _pair_bars(b, y, rates, colors, h, log_floor=floor, horizontal=True)
    for i, p in enumerate(rates):
        for k, v in enumerate(p):
            b.text(v * 1.3 if v > 0 else floor * 1.3, y[i] + (0.5 - k) * h, _two(v) if v > 0 else "0", fontsize=style.TEXT_MIN_PT,
                   ha="left", va="center")
    b.set(xscale="log", xlim=(floor, 30 * top), xlabel="rate of excitation (s⁻¹)")
    b.xaxis.set_major_locator(LogLocator(numticks=8))
    b.xaxis.set_minor_formatter(NullFormatter())
    a.set(yticks=y, yticklabels=names, ylim=(y[-1] - 0.6, y[0] + 0.6))
    for ax in (a, b):
        ax.tick_params(axis="y", length=0)
    b.tick_params(axis="y", labelleft=False)
    for ax, letter in ((a, "a"), (b, "b")):
        style.panel(ax, letter, y=1.03)
    fig.legend([Patch(facecolor=style.MUTED, lw=0), Patch(facecolor=style.MUTED, hatch=HATCH, edgecolor="white", lw=0)],
               ["|1,−1⟩", "|2,+1⟩"], loc="upper center", ncol=2, bbox_to_anchor=(0.5, 1.0), handlelength=1.6, columnspacing=2.0)
    save(fig, images, name, sources)


def _value_labels(ax, x, y, texts, upper_left=False):
    """the value of each point of a trend beside it, on a side that its line leaves free: above a point whose neighbors lie lower, below one
    whose neighbors lie higher, and on the upper side away from the rising neighbor otherwise; with upper_left, above and to the left of
    every point, for a rising trend with other curves below it"""
    for i, (u, v, t) in enumerate(zip(x, y, texts)):
        near = [y[j] for j in (i - 1, i + 1) if 0 <= j < len(y)]
        if upper_left:
            place = dict(xytext=(-4, 3), ha="right", va="bottom")
        elif all(w <= v for w in near):
            place = dict(xytext=(0, 5), ha="center", va="bottom")
        elif all(w >= v for w in near):
            place = dict(xytext=(0, -5), ha="center", va="top")
        else:
            rising = y[i + 1] > v                                   # the higher neighbor on the right
            place = dict(xytext=(-4, 3) if rising else (4, 3), ha="right" if rising else "left", va="bottom")
        ax.annotate(t, (u, v), textcoords="offset points", fontsize=style.TEXT_MIN_PT, **place)


def _trend_limits(ax, y, log=False, room=0.45):
    """a y range with room above and below the points for their value labels"""
    if log:
        lo, hi = np.log10(min(y)), np.log10(max(y))
        pad = room * max(hi - lo, 1.0)
        ax.set_ylim(10 ** (lo - pad), 10 ** (hi + pad))
        return
    lo, hi = min(y), max(y)
    pad = room * (hi - lo) if hi > lo else 0.1 * abs(hi)
    ax.set_ylim(lo - pad, hi + pad)


def temperature_label(o):
    """the initial temperature of an optimum as the figures and pages write it, radial/axial: 200/30 µK"""
    return "%g/%g µK" % (o["start"]["T_radial_uK"], o["start"]["T_axial_uK"])


def _ratio_text(v):
    """a ratio of Rabi frequencies, or another searched dimensionless setting, to three significant figures (core.pages.ratio3)"""
    return "%.*f" % (max(0, 2 - int(np.floor(np.log10(abs(v))))), v)


def starts_panels(settings):
    """the settings that panels (d) to (i) of starts_figure show for a chapter whose optima carry these settings: (keys, label of the axis,
    format of a value, the words of the caption). The first five are those of every chapter; the sixth is the frequency shift of the AOM
    where the modulators set the tones (chapters 4 on), the Rabi frequencies of the two repumpers where they are independent tones
    (chapter 3), and otherwise the light-shift ratio of the three-level atom (chapters 1 and 2)"""
    eff = "delta_eff_kHz" in settings
    panels = [(("Delta_MHz",), "Δ/2π (MHz)", lambda v: "%.1f" % v, "the detuning Δ/2π of the control"),
              (("Omega_c_MHz",), "Ω$_c$/2π (MHz)", lambda v: "%.2f" % v, "its Rabi frequency Ω_c/2π"),
              (("ratio",), "probe ratio Ω$_p$/Ω$_c$", _ratio_text, "the probe ratio Ω_p/Ω_c"),
              (("narrow_width_kHz",), "γ$_+$/2π (kHz)", lambda v: "%.2f" % v, "the width γ₊/2π of the narrow dressed state"),
              (("delta_eff_kHz",) if eff else ("delta_kHz",), "δ$_{eff}$/2π (kHz)" if eff else "δ/2π (kHz)", lambda v: _signed_text(v, 1),
               "the two-photon detuning δ_eff/2π between the light-shifted clock states" if eff else "the two-photon detuning δ/2π")]
    if "aom_MHz" in settings:
        panels.append((("aom_MHz",), "f$_A$ (MHz)", lambda v: _signed_text(v, 0), "the frequency shift f_A of the backward beam"))
    elif "rep1_rabi_MHz" in settings:
        panels.append((("rep1_rabi_MHz", "rep2_rabi_MHz"), "repumper Ω/2π (MHz)", lambda v: "%.3f" % v,
                       "the Rabi frequencies Ω/2π of the F = 1 repumper (triangles) and of the F = 2 repumper (squares)"))
    else:
        panels.append((("placement",), "Ω²/[4ω$_z$(Δ + ω$_z$)]", lambda v: "%.3f" % v,
                       "the light-shift ratio Ω²/[4ω_z(Δ + ω_z)], with Ω² = Ω_c² + Ω_p², which is 1 where the light shift δ₊ of the narrow "
                       "dressed state of the three-level atom equals ω_z"))
    return panels


REPUMPER_MARK = {"rep1_rabi_MHz": ("F = 1 repumper", "^"), "rep2_rabi_MHz": ("F = 2 repumper", "s")}   # with the color of each tone


def _scale(values):
    """the power of ten that brings the largest of the values between 1 and 10, for an axis in units of it"""
    return int(np.floor(np.log10(max(abs(v) for v in values))))


def starts_figure(optima, transfer, images, sources, name, high=None):
    """the optimum of each initial temperature (optima maps a start name to its optimum; transfer, <n> after 10 ms from each start at the
    settings of the optimum for the initial temperature of core.parameters.STARTS["default"], or None) against the initial temperature:
    (a) the initial <n>; (b) <n> after 10 ms and stationary, and after 10 ms at those settings; (c) the fraction lost in 10 ms; (d to i)
    the settings of starts_panels; each point of its own optimum with its value. high, the optimum at high field from the default start
    where the chapter has one, is drawn as a diamond at that start, outlined in vermilion as in the figure of the optimal settings through
    the chapters (tracking_figure)"""
    order = [k for k in STARTS if k in optima]
    x = np.arange(len(order))
    ticks = ["%g/%g" % (optima[k]["start"]["T_radial_uK"], optima[k]["start"]["T_axial_uK"]) for k in order]
    fig, axs = style.figure("two", 15.0, nrows=3, ncols=3)
    fig.subplots_adjust(left=0.08, right=0.99, bottom=0.08, top=0.9, wspace=0.42, hspace=0.32)
    s = lambda key: [optima[k]["settings"][key] for k in order]
    line = dict(color=ME, lw=1.0, marker="o", ms=3.5)
    a = axs[0, 0]
    n0 = [optima[k]["start"]["nbar"] for k in order]
    a.plot(x, n0, **line)
    _value_labels(a, x, n0, ["%.3f" % v for v in n0])
    a.set(ylabel="initial ⟨n⟩", ylim=(0.0, 1.3 * max(n0)))
    b = axs[0, 1]
    every = [optima[k][q] for k in order for q in ("n_10ms", "n_ss")] + ([transfer[k] for k in order] if transfer else [])
    log = max(every) / min(every) > 4                               # a logarithmic axis where the values span more than a factor of 4
    e = 0 if log else _scale([optima[k]["n_10ms"] for k in order] + ([transfer[k] for k in order] if transfer else []))
    n10 = [optima[k]["n_10ms"] / 10 ** e for k in order]
    nss = [optima[k]["n_ss"] / 10 ** e for k in order]
    b.plot(x, n10, **line)
    b.plot(x, nss, color=ME, lw=1.0, ls=style.DASHED, marker="D", ms=2.8)
    handles = [Line2D([], [], **line), Line2D([], [], color=ME, lw=1.0, ls=style.DASHED, marker="D", ms=2.8)]
    labels = ["(b) ⟨n⟩ after 10 ms", "(b) stationary ⟨n⟩"]
    shown = n10 + nss
    edge = style.OKABE_ITO["vermilion"]
    xh = x[order.index("default")] if high is not None and "default" in order else None
    hmark = lambda filled: dict(ls="none", marker="D", ms=4.6, mec=edge, mew=1.0, mfc=ME if filled else "white", zorder=1)
    if xh is not None:
        for key, filled in (("n_10ms", True), ("n_ss", False)):
            b.plot([xh], [high[key] / 10 ** e], **hmark(filled))
            shown = shown + [high[key] / 10 ** e]
        handles.append(Line2D([], [], **hmark(True)))
        labels.append("optimum at high field")
    if transfer:
        at = [transfer[k] / 10 ** e for k in order]
        shown += at
        b.plot(x, at, ls="none", marker="s", ms=4.5, mfc="none", mec=PREVIOUS, mew=0.8)
        handles.append(Line2D([], [], ls="none", marker="s", ms=4.5, mfc="none", mec=PREVIOUS, mew=0.8))
        labels.append("(b) after 10 ms at the settings of the optimum for %s" % temperature_label(optima["default"]))
    _trend_limits(b, shown, log=log, room=0.3)
    if log:
        b.set(yscale="log", ylabel="⟨n⟩")
        b.yaxis.set_minor_formatter(NullFormatter())
    else:
        b.set(ylabel="⟨n⟩ (10$^{%d}$)" % e)
    c = axs[0, 2]
    lost = [optima[k]["lost_10ms"] for k in order]
    floor = 1e-9                                                   # the resolution of the survival in the master equation
    resolved = [i for i, v in enumerate(lost) if v > floor]
    c.plot([x[i] for i in resolved], [lost[i] for i in resolved], **line)
    for i, v in enumerate(lost):
        if v <= floor:
            c.plot([x[i]], [floor], ls="none", marker="v", ms=4.0, color=ME)
    shown = [max(v, floor) for v in lost]
    if xh is not None:
        c.plot([xh], [max(high["lost_10ms"], floor)], **hmark(True))
        shown.append(max(high["lost_10ms"], floor))
    _value_labels(c, x, shown, ["< 10$^{-9}$" if v <= floor else _sci_mpl(v) for v in lost])
    _trend_limits(c, shown, log=True, room=0.3)
    c.set(yscale="log", ylabel="fraction lost in 10 ms")
    c.yaxis.set_major_locator(LogLocator(numticks=5))
    c.yaxis.set_minor_formatter(NullFormatter())
    for ax, (keys, label, fmt, _) in zip(list(axs[1]) + list(axs[2]), starts_panels(optima[order[0]]["settings"])):
        if len(keys) == 1:
            y = s(keys[0])
            ax.plot(x, y, **line)
            yh = []
            if xh is not None and keys[0] in high["settings"]:
                yh = [high["settings"][keys[0]]]
                ax.plot([xh], yh, **hmark(True))
            _trend_limits(ax, y + yh)
            _value_labels(ax, x, y, [fmt(v) for v in y])
        else:                     # the two repumpers, each in the color of its tone and with its own marker
            ys = [s(key) for key in keys]
            for key, y in zip(keys, ys):
                tone, marker = REPUMPER_MARK[key]
                kw = dict(color=style.tone_color(tone), lw=1.0, marker=marker, ms=3.5)
                ax.plot(x, y, **kw)
                _value_labels(ax, x, y, [fmt(v) for v in y])
                handles.append(Line2D([], [], **kw))
                labels.append("(i) %s" % tone)
            _trend_limits(ax, [v for y in ys for v in y], room=0.3)
        ax.set(ylabel=label)
    _value_labels(b, x, n10, [_sci_mpl(v) if log else _two(v) for v in n10], upper_left=not log)
    for ax in axs.flat:
        ax.set(xticks=x, xticklabels=ticks, xlim=(-0.45, len(order) - 0.55))
    for ax in axs[:-1].flat:
        ax.tick_params(labelbottom=False)
    for ax in axs[-1]:
        ax.set(xlabel="initial temperature (µK)")
    for ax, letter in zip(axs.flat, "abcdefghi"):
        style.panel(ax, letter, y=1.04)
    if xh is not None:                    # two rows: <n> after 10 ms and stationary, then the transfer and the optimum at high field
        fig.subplots_adjust(top=0.87)
        pairs = list(zip(handles, labels))
        handles, labels = zip(*[pairs[i] for i in (0, 3, 1, 2) if i < len(pairs)]) if len(pairs) == 4 else zip(*pairs)
        fig.legend(handles, labels, loc="upper center", ncol=2, bbox_to_anchor=(0.5, 1.0), handlelength=2.6, columnspacing=1.6)
        save(fig, images, name, sources)
        return
    if len(labels) > 3:                   # the entries of (b) in the first row, those of (i) in the second, read along the rows
        fig.subplots_adjust(top=0.87)
        blank = (Line2D([], [], lw=0), "")
        first, second = list(zip(handles, labels))[:3], list(zip(handles, labels))[3:]
        second += [blank] * (3 - len(second))
        handles, labels = zip(*[p for pair in zip(first, second) for p in pair])
    fig.legend(handles, labels, loc="upper center", ncol=min(len(labels), 3), bbox_to_anchor=(0.5, 1.0), handlelength=2.6, columnspacing=1.2)
    save(fig, images, name, sources)


START_STATE_STYLE = {"F = 1, equal": ((0, (1, 1.5)), "v"), "F = 2, equal": (style.DASHED, "s"), "all eight, equal": ("-", "o")}
START_STATE_LABEL = {"|1,-1>": "|1,−1⟩", "F = 1, equal": "F = 1", "F = 2, equal": "F = 2", "all eight, equal": "all eight"}


def start_states_figure(st, images, sources, name):
    """<n> at the default optimum from each internal state of core.manifold.START_STATES (start_states.json): (a) from each equal mixture
    relative to the start in |1,-1>, against time; (b) the change of <n> and of 1 - P0 after 10 ms against the start in |1,-1>, with its sign;
    (c) the population of the clock pair after 10 ms"""
    from matplotlib.patches import Patch
    rows = st["rows"]
    ref = next(r for r in rows if r["state"] == "|1,-1>")
    mixtures = [r for r in rows if r["state"] != "|1,-1>"]
    t = 1e-3 * np.array(st["times_us"])
    fig, axs = style.figure("two", 7.0, ncols=3, gridspec_kw=dict(width_ratios=[1.15, 1.1, 1.1]))
    fig.subplots_adjust(left=0.07, right=0.99, bottom=0.2, top=0.8, wspace=0.42)
    a, b, c = axs
    a.axhline(1.0, color=style.LIGHT, lw=0.8, ls=DOTTED, zorder=0)
    for r in mixtures:
        ls, marker = START_STATE_STYLE[r["state"]]
        a.plot(t, np.array(r["n_t"]) / np.array(ref["n_t"]), color=ME, lw=1.0, ls=ls, marker=marker, ms=3.0)
    a.set(xscale="log", xlabel="time (ms)", ylabel="⟨n⟩ relative to the start in |1,−1⟩")
    x = np.arange(len(mixtures))
    width = 0.42
    change = [(100 * (r["n_t"][-1] / ref["n_t"][-1] - 1), 100 * ((1 - r["P0_10ms"]) / (1 - ref["P0_10ms"]) - 1)) for r in mixtures]
    _pair_bars(b, x, change, [style.MUTED] * len(x), width)
    b.axhline(0.0, color=style.FRAME, lw=style.FRAME_PT)
    span = max(abs(v) for p in change for v in p)
    digits = 0 if span >= 5 else 1                                 # the changes to one decimal where they stay within a few percent
    for i, p in enumerate(change):
        for k, v in enumerate(p):
            b.text(x[i] + (k - 0.5) * width, v + (0.03 if v >= 0 else -0.03) * span, _signed_text(v, digits), fontsize=style.TEXT_MIN_PT,
                   ha="center", va="bottom" if v >= 0 else "top")
    lo, hi = min(0.0, min(v for p in change for v in p)), max(0.0, max(v for p in change for v in p))
    b.set(xticks=x, xticklabels=[START_STATE_LABEL[r["state"]] for r in mixtures], xlim=(-0.6, len(x) - 0.4),
          ylim=(lo - 0.3 * span if lo < 0 else 0.0, hi + 0.3 * span if hi > 0 else 0.1 * span), xlabel="equal mixture over",
          ylabel="change after 10 ms (%)")
    pairs = [r["clock_pair_10ms"] for r in rows]
    xc = np.arange(len(rows))
    c.bar(xc, pairs, width=0.55, color=style.MUTED, linewidth=0)
    for u, v in zip(xc, pairs):
        c.text(u, v + 0.02, "%.2f" % v, fontsize=style.TEXT_MIN_PT, ha="center", va="bottom")
    c.set(xticks=xc, xticklabels=[START_STATE_LABEL[r["state"]] for r in rows], xlim=(-0.6, len(rows) - 0.4), ylim=(0.0, 1.05),
          xlabel="initial internal state", ylabel="clock pair after 10 ms")
    for ax in (b, c):
        ax.tick_params(axis="x", length=0)
    for ax, letter in zip(axs, "abc"):
        style.panel(ax, letter, y=1.04)
    handles = [Line2D([], [], color=ME, lw=1.0, ls=START_STATE_STYLE[r["state"]][0], marker=START_STATE_STYLE[r["state"]][1], ms=3.0)
               for r in mixtures] + [Patch(facecolor=style.MUTED, lw=0), Patch(facecolor=style.MUTED, hatch=HATCH, edgecolor="white", lw=0)]
    labels = ["(a) equal over %s" % START_STATE_LABEL[r["state"]] for r in mixtures] + ["(b) ⟨n⟩", "(b) 1 − P$_0$"]
    fig.legend(handles, labels, loc="upper center", ncol=len(labels), bbox_to_anchor=(0.5, 1.0), handlelength=2.2, columnspacing=1.0)
    save(fig, images, name, sources)


def _n10(entry):
    """<n> after 10 ms of an entry of a validation: a number, or the dict of chapter 1, which also holds the stationary <n>"""
    return entry["n_10ms"] if isinstance(entry, dict) else entry


def truncation_figure(optima, validations, images, sources, name, stationary=False):
    """<n> after 10 ms at the optimum of each initial temperature against the number N of axial levels kept (a), and its relative change from
    its value at the N of the optimum (b); optima and validations map a start name to its optimum and its validation. With stationary (chapter
    1, whose validation holds the stationary <n> at every N), (b) also shows the relative change of the stationary <n> (open markers)"""
    fig, (a, b) = style.figure("one", 10.5, nrows=2, sharex=True)
    fig.subplots_adjust(left=0.2, right=0.97, bottom=0.11, top=0.83, hspace=0.25)
    handles, labels = [], []
    starts = [k for k in STARTS if k in validations]
    e = _scale([_n10(validations[k][key]) for k in starts for key in validations[k] if key.startswith("N=")])
    for k in starts:
        v, N0 = validations[k], optima[k]["N"]
        N = sorted(int(key[2:]) for key in v if key.startswith("N="))
        n = np.array([_n10(v["N=%d" % q]) for q in N])
        kw = dict(color=ME, lw=1.0, ls=START_STYLE[k], marker=START_MARK[k], ms=3.5)
        a.plot(N, n / 10 ** e, **kw)
        rest = [i for i, q in enumerate(N) if q != N0]
        b.plot([N[i] for i in rest], [abs(n[i] / _n10(v["N=%d" % N0]) - 1) for i in rest], **kw)
        if stationary:
            ss = [(N[i], abs(v["N=%d" % N[i]]["n_ss"] / v["N=%d" % N0]["n_ss"] - 1)) for i in rest]
            ss = [(q, r) for q, r in ss if r > 0]
            b.plot([q for q, _ in ss], [r for _, r in ss], ls="none", marker=START_MARK[k], ms=3.5, mfc="white", mec=ME, mew=0.8)
        handles.append(Line2D([], [], **kw))
        labels.append(temperature_label(optima[k]))
    if stationary:            # the two rows of the legend: the initial temperatures, then the two kinds of marker of (b)
        blank = Line2D([], [], lw=0)
        kinds = [(Line2D([], [], ls="none", marker="o", ms=3.5, color=ME), "(b) after 10 ms"),
                 (Line2D([], [], ls="none", marker="o", ms=3.5, mfc="white", mec=ME, mew=0.8), "(b) stationary"), (blank, "")]
        pairs = [p for k in range(3) for p in ((handles[k], labels[k]) if k < len(handles) else (blank, ""), kinds[k])]
        handles, labels = [h for h, _ in pairs], [t for _, t in pairs]
    a.set(ylabel="⟨n⟩ after 10 ms (10$^{%d}$)" % e)
    lo, hi = a.get_ylim()
    a.set_ylim(lo - 0.1 * (hi - lo), hi + 0.1 * (hi - lo))
    b.set(yscale="log", ylabel="relative change", xlabel="number of axial levels N")
    lo, hi = b.get_ylim()
    if np.log10(hi / lo) < 1:                     # within one decade, labeled ticks at 1, 2, 4, 6 and 8 times a power of ten
        b.yaxis.set_major_locator(LogLocator(subs=(1.0, 2.0, 4.0, 6.0, 8.0)))
        b.yaxis.set_major_formatter(FuncFormatter(lambda v, _: "%g" % v))
    else:
        b.yaxis.set_major_locator(LogLocator(numticks=6))
    b.yaxis.set_minor_formatter(NullFormatter())
    b.set_xticks(sorted({int(key[2:]) for v in validations.values() for key in v if key.startswith("N=")}))
    for ax, letter in ((a, "a"), (b, "b")):
        style.panel(ax, letter, y=1.04)
    ncol = min(len(labels), 3)                                       # at most three entries in a row of the one-column figure
    if len(labels) > ncol:
        fig.subplots_adjust(top=0.79)
    fig.legend(handles, labels, loc="upper center", ncol=ncol, bbox_to_anchor=(0.55, 1.0), handlelength=2.4, columnspacing=1.0)
    save(fig, images, name, sources)


START_ROW_SHIFT = {"colder": 0.1, "default": 0.0, "hotter": -0.1}    # the initial temperatures apart within each row of changes_figure


def manifold_routes(optima, validations, quadrature=None):
    """the independent numerical routes of a chapter on the D1 manifold (core.manifold.run_validation), as rows (text, {start: relative change})
    for changes_figure: the emission pattern on 16 in place of 8 nodes and a Krylov space of 36 in place of 24 vectors, against <n> after 10 ms
    at the N of the optimum, and the stationary state with 29 in place of 20 axial levels, against the stationary <n> of the optimum; with the
    radial quadrature of the cloud of chapter 8 (quadrature.json), its quadrature with twice the radii, for the start it was computed for"""
    rows = []
    for key, text in (("nodes", "emission pattern: 16 in place of 8 nodes"), ("krylov", "Krylov space: 36 in place of 24 vectors"),
                      ("stationary N=29", "stationary state: 29 in place of 20 levels")):
        ref = lambda k: optima[k]["n_ss"] if key == "stationary N=29" else _n10(validations[k]["N=%d" % optima[k]["N"]])
        rows.append((text, {k: abs(validations[k][key] / ref(k) - 1) for k in STARTS if k in validations}))
    if quadrature is not None:
        rows.append(("radial quadrature: %d in place of %d radii" % (quadrature["nodes"], quadrature["nodes_optimum"]),
                     {quadrature["start"]: abs(quadrature["change_10ms"])}))
    return rows


def changes_figure(rows, series, images, sources, name, xlabel="relative change"):
    """relative changes on a logarithmic scale, one row per change with its text above it, and one marker per series in each row: rows are
    (text, {series key: value}), series the (key, label of the legend, marker, filled, vertical shift within the row) of each series"""
    fig, ax = style.figure("one", 2.6 + 1.15 * len(rows))
    room = 1.6 / (2.6 + 1.15 * len(rows))                            # the legend and the axis, in figure fractions
    fig.subplots_adjust(left=0.05, right=0.97, bottom=0.55 * room + 0.02, top=1 - 0.5 * room)
    y = np.arange(len(rows))[::-1]
    values = [v for _, vals in rows for v in vals.values() if v > 0]
    handles, labels = [], []
    for key, label, marker, filled, shift in series:
        kw = dict(ls="none", marker=marker, ms=4.0, mfc=ME if filled else "white", mec=ME, mew=0.8)
        at = [(vals[key], yy + shift) for (_, vals), yy in zip(rows, y) if vals.get(key, 0) > 0]
        if not at:
            continue
        ax.plot([u for u, _ in at], [w for _, w in at], **kw)
        handles.append(Line2D([], [], **kw))
        labels.append(label)
    lo, hi = np.floor(np.log10(min(values))) - 1, np.ceil(np.log10(max(values))) + 1
    for yy, (text, _) in zip(y, rows):
        ax.axhline(yy, color=style.LIGHT, lw=0.5, zorder=0)
        ax.text(10 ** lo, yy + 0.2, " " + text, fontsize=style.TEXT_MIN_PT, ha="left", va="bottom")
    ax.set(xscale="log", xlim=(10 ** lo, 10 ** hi), ylim=(-0.4, len(rows) - 0.25), yticks=[], xlabel=xlabel)
    ax.spines["left"].set_visible(False)
    ax.xaxis.set_major_locator(LogLocator(numticks=8))
    ax.xaxis.set_minor_formatter(NullFormatter())
    fig.legend(handles, labels, loc="upper center", ncol=len(labels), bbox_to_anchor=(0.5, 1.0), handlelength=1.2, columnspacing=1.2)
    save(fig, images, name, sources)


def start_series(optima, starts):
    """the series of changes_figure for the initial temperatures: one marker for each, open except that of core.parameters.STARTS["default"]"""
    return [(k, temperature_label(optima[k]), START_MARK[k], k == "default", START_ROW_SHIFT[k]) for k in STARTS if k in starts]


def routes_figure(optima, validations, images, sources, name, rows=None):
    """the relative changes of the independent numerical routes at the optimum of each initial temperature (rows of changes_figure, by default
    manifold_routes), on a logarithmic scale; optima and validations map a start name to its optimum and its validation"""
    rows = rows if rows is not None else manifold_routes(optima, validations)
    changes_figure(rows, start_series(optima, {k for _, vals in rows for k in vals}), images, sources, name)


TWO_SERIES = (("n_10ms", "⟨n⟩ after 10 ms", "o", True, 0.08), ("n_ss", "stationary ⟨n⟩", "D", False, -0.08))   # <n> after 10 ms and stationary


def deviations_figure(rows, images, sources, name, significance=None, xlabel="difference from the reference (percent of ⟨n⟩)"):
    """signed differences with their standard errors, one row per change with its text above it: rows are (text, value, standard error) in
    percent; the bar of each point spans one standard error, and with significance the thin line spans that many"""
    fig, ax = style.figure("one", 2.6 + 1.15 * len(rows))
    room = 1.6 / (2.6 + 1.15 * len(rows))
    fig.subplots_adjust(left=0.05, right=0.97, bottom=0.55 * room + 0.02, top=1 - 0.3 * room)
    y = np.arange(len(rows))[::-1]
    reach = max(abs(v) + (significance or 1.0) * e for _, v, e in rows)
    for yy, (text, v, e) in zip(y, rows):
        ax.axhline(yy, color=style.LIGHT, lw=0.5, zorder=0)
        ax.plot([0.0, 0.0], [yy - 0.14, yy + 0.14], color=style.FRAME, lw=style.FRAME_PT, zorder=0)     # zero, below the text of the row
        if significance:
            ax.plot([v - significance * e, v + significance * e], [yy, yy], color=ME, lw=0.6, ls=DOTTED)
        ax.errorbar([v], [yy], xerr=[e], fmt="o", ms=4.0, color=ME, ecolor=ME, elinewidth=1.2, capsize=2.5)
        ax.text(-1.45 * reach, yy + 0.2, " " + text, fontsize=style.TEXT_MIN_PT, ha="left", va="bottom")
        ax.text(v, yy - 0.18, "%s ± %s" % (_signed_text(v, 1), "%.1f" % e), fontsize=style.TEXT_MIN_PT, ha="center", va="top")
    ax.set(xlim=(-1.45 * reach, 1.45 * reach), ylim=(-0.5, len(rows) - 0.25), yticks=[], xlabel=xlabel)
    ax.spines["left"].set_visible(False)
    save(fig, images, name, sources)


def table_figures(problem, results, images, spec):
    """the figures that take the place of tables, for a chapter on the D1 manifold that requests them in spec (core.pages.table_figure_blocks,
    which writes their captions): processes_figure, starts_figure, start_states_figure, truncation_figure and routes_figure, each from the
    results files that it draws"""
    from . import optimize as O, pages
    path = lambda name: os.path.join(results, name)
    o = O.load(results, "optimum.json")
    if "processes" in spec:
        processes_figure(pages.clock_processes(problem, o), images, [path("optimum.json")], spec["processes"][1])
    optima, validations = pages.optima_and_validations(results)
    if "starts" in spec and len(optima) > 1:
        transfer = O.load(results, "transfer.json") if os.path.exists(path("transfer.json")) else None
        high = O.load(results, "optimum_highfield.json") if os.path.exists(path("optimum_highfield.json")) else None
        starts_figure(optima, transfer, images, [path(O.filename("optimum", st)) for st in optima] +
                      ([path("transfer.json")] if transfer else []) + ([path("optimum_highfield.json")] if high else []), spec["starts"][1],
                      high=high)
    if "start_states" in spec and os.path.exists(path("start_states.json")):
        start_states_figure(O.load(results, "start_states.json"), images, [path("start_states.json")], spec["start_states"][1])
    if "truncation" in spec:
        quad = O.load(results, "quadrature.json") if os.path.exists(path("quadrature.json")) else None
        sources = [path(O.filename(kind, st)) for st in validations for kind in ("optimum", "validation")]
        truncation_figure(optima, validations, images, sources, spec["truncation"])
        routes_figure(optima, validations, images, sources + ([path("quadrature.json")] if quad else []), spec["routes"],
                      rows=manifold_routes(optima, validations, quad))


# the figures of a chapter on the D1 manifold ----------------------------------------------------------------------------------------------
def manifold_figures(problem, results, images, previous=None, scheme=True, table_apart=False, annotations=None, zoom_marks=(),
                     surfaces=False, levels=25, noise=0.0):
    """the five figures of every chapter after chapter 1 (core.manifold): the scheme of the optimum, the map, the optimum against the
    previous chapter (previous is (label, path of its optimum.json)), the dynamics from the three starts, and the Fano profile. A chapter whose first figure is
    its own passes scheme=False; a split page draws the scheme without its table (table_apart, manifold_scheme). annotations and zoom_marks
    are those of the scheme (core.level_scheme, rule 21), and surfaces adds the maps as surfaces (map_figure).
    levels is the highest level of the axial distribution (dynamics_figure), and noise the relative error of <n> in the scans of the optimum (optimum_figure)"""
    from . import optimize as O, parameters as par
    path = lambda name: os.path.join(results, name)
    opt = O.load(results, "optimum.json")
    if scheme:
        manifold_scheme(problem, problem.settings(np.array(opt["refinement"]["x"])), images, [path("optimum.json")],
                        internal=opt.get("internal_10ms"), table_apart=table_apart, annotations=annotations, zoom_marks=zoom_marks)
    map_figure(O.load(results, "map.json"), opt, images, [path("map.json"), path("optimum.json")], name="fig2_map", surfaces=surfaces)
    prev = None if previous is None else (previous[0], O.load(os.path.dirname(previous[1]), os.path.basename(previous[1])))
    here = None
    if previous is not None and os.path.exists(path("previous.json")):
        here = (previous[0] + ", this model", O.load(results, "previous.json"))
    held = O.load(results, "fixed_power.json") if os.path.exists(path("fixed_power.json")) else None
    optimum_figure(opt, images, [path("optimum.json")] + ([previous[1]] if previous else []) + ([path("previous.json")] if here else [])
                   + ([path("fixed_power.json")] if held else []),
                   previous=prev, name="fig3_optimum", previous_here=here, fixed_power=held, noise=noise,
                   delta_label="two-photon detuning δ$_{eff}$/2π (kHz)" if "delta_eff_kHz" in opt["settings"] else "two-photon detuning δ/2π (kHz)")
    optima = {s: O.load(results, O.filename("optimum", s)) for s in par.STARTS if os.path.exists(path(O.filename("optimum", s)))}
    pops = O.load(results, "populations.json") if os.path.exists(path("populations.json")) else None
    dynamics_figure(optima, images, [path(O.filename("optimum", s)) for s in optima] + ([path("populations.json")] if pops else []),
                    name="fig4_dynamics", populations=pops, levels=levels)
    from . import spectrum as SP
    s = problem.settings(np.array(opt["refinement"]["x"]))
    second = SP.d1(problem, s, block=1) if len(getattr(problem.model, "coherent", [])) > 1 else None
    fano_figure(SP.of(problem, s), images, [path("optimum.json")], "fig5_fano", second=second)
