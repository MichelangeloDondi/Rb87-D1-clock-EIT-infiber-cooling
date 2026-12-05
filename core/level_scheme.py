"""The level schemes of the study: the sublevels of the D1 line and the optical tones that drive them, drawn by one function that refuses a
drawing breaking a rule. Each rule has a test in selftest().

 1. Full structure. Every level is an exact eigenstate of the hyperfine, Zeeman and trap Stark terms, taken from core.structure, the same
    diagonalization the computations use; only sublevels that exist are drawn.
 2. Light shifts. Each level is drawn twice: its light-free position as a thin gray line, its position in the trap light as a solid line.
    A dotted gray line marks each bare hyperfine level, without field and without trap light.
 3. One frequency scale, with a scale bar. A gap larger than max_gap_MHz (the ground hyperfine splitting) is cut, and the optical gap between
    5S1/2 and 5P1/2 is always cut and drawn large; each cut is marked and labeled with its true size.
 4. One arrow per transition: one tone, one ground sublevel, one excited sublevel. Every transition with a nonzero dipole between drawn
    sublevels whose virtual level lies within window_MHz of the excited levels is drawn; the others are returned for the caption.
 5. The tip of an arrow is at the center of its excited sublevel in x and at the tone's frequency in y, where a short dashed bar of the
    tone's color marks the virtual level; the arrow starts at the center of its ground sublevel.
 6. Every arrow carries a letter at its virtual level, in the color of its tone; arrows of one tone from one ground sublevel that end at
    one point share it. The table of the figure lists each arrow as the letter and the excited hyperfine level it addresses (a1, a2), with
    its tone, transition, Rabi frequency and detuning in MHz as X(+S+Z=Y): X from the shifted transition, S its Stark shift, Z its Zeeman
    shift, and Y = X + S + Z from the unshifted transition. Transitions beyond the drawn range are listed below the arrows. No two texts
    overlap.
 7. A single-photon resonance (|Delta| < Gamma) and a two-photon resonance of two tones (|delta| < TWO_PHOTON_MHZ) are marked.
 8. One color per sideband of the electro-optic modulator, kept before and after the acousto-optic modulator (core.style.TONES).
 9. Arrow width in points = k log10(|Omega| / Omega_ref), proportional to the logarithm of the Rabi frequency, with one k for the
    figure and Omega_ref / 2 pi = 10 kHz, so that tones whose Rabi frequencies differ by decades remain visible; the legend shows the widths
    of round values of Omega/2pi in one entry.
10. Light traveling forward (+z) is solid, backward (-z) is dashed.
11. The legend names each tone with its sideband, direction and polarization, and the table gives its Omega/2pi on each transition; the
    clock states are drawn thicker.
12. White margins: the figure is saved through core.style.save.
13. Filled circles on |1,-1> and |2,+1>, the clock states held in superposition, with their kets.
14. The excited sublevels of the interference, as declared by the caller, are drawn in red, and each is the vertex of a marked two-photon
    resonance.
15. All transitions are shown: a sigma+ probe on F = 1 draws 2 + 3 arrows (to F' = 1 and F' = 2), a sigma- control on F = 2 draws 3 + 4.

Frequencies are in MHz. A ground level's energy is measured from the light-free center of gravity of 5S1/2, an excited level's from that of
5P1/2, and a tone's frequency from the D1 line (the difference of the two centers of gravity), so a tone of frequency f drives g -> e at the
detuning Delta = f - (E_e - E_g).
"""
from dataclasses import dataclass, field
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import FancyArrowPatch
from . import structure, style, constants as k

GAMMA_MHZ = k.D1["gamma_MHz"]
TWO_PHOTON_MHZ = 0.5               # two tones are marked as two-photon resonant within this detuning
HF_GAP = 0.25                      # the drawn gap of a cut hyperfine splitting, as a share of the excited span
OPTICAL_GAP_MIN = 0.25             # the drawn optical gap is at least this share of the drawn height
W_MAX_PT = 2.0                     # width of the strongest arrow, points
OMEGA_REF_MHZ = 0.01               # the Rabi frequency Omega/2pi (MHz) at which the logarithmic arrow width would vanish
LEVEL_PT, CLOCK_PT, RED_PT, FREE_PT = 1.1, 2.6, 2.6, 0.6
HALF_WIDTH = 0.3                   # half the drawn length of a sublevel, in units of m
POL_NAME = {1: "σ⁺", 0: "π", -1: "σ⁻"}
RED = style.COLOR["interference sublevel"]
BARE_STYLE = (0, (1.0, 1.5))


class SchemeError(AssertionError):
    pass


def _refuse(rule, message):
    raise SchemeError("rule %d: %s" % (rule, message))


@dataclass(frozen=True)
class Level:
    block: str          # "ground" (5S1/2) or "excited" (5P1/2)
    F: int
    m: int
    E: float            # energy in the field and the trap light, MHz
    E_free: float       # energy in the field, without the trap light
    E_bare: float       # energy without field and trap light: the hyperfine level
    clock: bool = False
    interference: bool = False


@dataclass
class Tone:
    name: str                   # a name of core.style.TONES, which fixes the sideband and the direction
    freq: float                 # MHz, from the D1 line
    pol: dict                   # spherical components {q: c_q} of the polarization, q = +1, 0, -1
    rabi_reduced: float         # d E0 / h in MHz, d = <J||er||J'>: the Rabi frequency of a transition of unit dipole factor
    reference: tuple            # ((F, m), (F', m')): the transition whose Omega/2pi the legend quotes

    @property
    def sideband(self):
        return style.TONES[self.name][0]

    @property
    def direction(self):
        return style.TONES[self.name][1]

    @property
    def color(self):
        return style.tone_color(self.name)


@dataclass
class Arrow:
    tone: int
    g: Level
    e: Level
    rabi: float                 # |Omega| / 2 pi, MHz
    detuning: float             # Delta / 2 pi from the shifted transition, MHz
    start: tuple
    tip: tuple
    patch: object = None

    @property
    def stark(self):
        return (self.e.E - self.e.E_free) - (self.g.E - self.g.E_free)

    @property
    def zeeman(self):
        return (self.e.E_free - self.e.E_bare) - (self.g.E_free - self.g.E_bare)


@dataclass
class Drawing:
    ax: object
    levels: list
    tones: list
    B_G: float
    depth_MHz: float
    y: dict = field(default_factory=dict)
    lines: dict = field(default_factory=dict)        # level -> (solid line, gray line)
    bare: dict = field(default_factory=dict)         # (block, F) -> dotted line of the hyperfine level
    arrows: list = field(default_factory=list)
    bars: dict = field(default_factory=dict)         # (tone, excited level) -> dashed bar at the virtual level
    outside: list = field(default_factory=list)
    cuts: list = field(default_factory=list)         # dict(y0, y1, size, kind, text)
    scale: tuple = None                              # (Line2D, Text, MHz)
    markers: list = field(default_factory=list)      # (kind, artist, delta, arrow indices)
    dots: dict = field(default_factory=dict)         # clock level -> (Line2D marker, Text ket)
    kets: dict = field(default_factory=dict)         # interference level -> Text ket
    name_texts: list = field(default_factory=list)
    width_per_decade: float = 0.0
    excited_offset: float = 0.0
    tags: dict = field(default_factory=dict)         # arrow index -> tag number
    tag_texts: dict = field(default_factory=dict)    # tag number -> Text
    table: dict = None                               # the table panel: axes, rows of Texts, notes
    legend: object = None


def _ket(F, m, excited):
    return "|%d%s,%s⟩" % (F, "′" if excited else "", ("%+d" % m).replace("+0", "0").replace("-", "−"))


# the levels ------------------------------------------------------------------------------------------------------------------------------
def levels(B_G, depth_MHz, keep=None, interference=()):
    """the sublevels of 5S1/2 ('ground') and 5P1/2 ('excited') at the field B and the ground-state depth U, from core.structure. keep, if given,
    is a set of ('ground' | 'excited', F, m) to draw; interference lists the (F', m') of the excited sublevels of the interference"""
    out = []
    for block, name in (("ground", "5S1/2"), ("excited", "5P1/2")):
        E = structure.eigenstates(name, B_G, depth_MHz)[0]
        E0 = structure.eigenstates(name, B_G, 0.0)[0]
        Eb = structure.eigenstates(name, 0.0, 0.0)[0]
        for i, (F, m) in enumerate(structure.STATES):
            if keep is None or (block, F, m) in keep:
                out.append(Level(block, F, m, float(E[i]), float(E0[i]), float(Eb[i]),
                                 clock=block == "ground" and (F, m) in structure.CLOCK_PAIR,
                                 interference=block == "excited" and (F, m) in set(interference)))
    return out


def rabi(tone, g, e, A):
    """|Omega| / 2 pi (MHz) of the tone on g -> e from the dipoles of the eigenstates, A = structure.absorption(B, U)"""
    ig, ie = structure.STATES.index((g.F, g.m)), structure.STATES.index((e.F, e.m))
    return abs(tone.rabi_reduced * sum(c * A[q][ie, ig] for q, c in tone.pol.items()))


def transitions(lv, tones, B_G, depth_MHz, window_MHz):
    """every (tone, g, e) with a nonzero dipole, split into those whose virtual level lies within window_MHz of the excited levels and the rest"""
    A = structure.absorption(B_G, depth_MHz)
    ground = [l for l in lv if l.block == "ground"]
    excited = [l for l in lv if l.block == "excited"]
    lo, hi = min(l.E for l in excited) - window_MHz, max(l.E for l in excited) + window_MHz
    inside, outside = [], []
    for it, t in enumerate(tones):
        for g in ground:
            for e in excited:
                om = rabi(t, g, e, A)
                if om <= 1e-9 * max(abs(t.rabi_reduced), 1e-30):
                    continue
                a = Arrow(it, g, e, om, t.freq - (e.E - g.E), (0, 0), (0, 0))
                (inside if lo <= g.E + t.freq <= hi else outside).append(a)
    return inside, outside


# the drawing -----------------------------------------------------------------------------------------------------------------------------
def _layout(lv, virtual, max_gap_MHz):
    """the drawn height y of every level on one scale, the cuts, and the offset of the excited block"""
    ground = [l for l in lv if l.block == "ground"]
    excited = [l for l in lv if l.block == "excited"]
    e_lo = min([l.E for l in excited] + [l.E_bare for l in excited] + virtual)
    e_hi = max([l.E for l in excited] + virtual)
    span = max(e_hi - e_lo, 50.0)
    y, cuts = {}, []
    groups = sorted({l.F for l in ground}, key=lambda F: np.mean([l.E for l in ground if l.F == F]))
    top, prev_center, shift = None, None, None
    for F in groups:
        ls = [l for l in ground if l.F == F]
        center = float(np.mean([l.E for l in ls]))
        lo = min([l.E for l in ls] + [l.E_bare for l in ls])
        if shift is None:
            shift = -lo
        elif center - prev_center > max_gap_MHz:
            cuts.append(dict(y0=top, y1=top + HF_GAP * span, size=center - prev_center, kind="hyperfine"))
            shift = top + HF_GAP * span - lo
        for l in ls:
            y[l] = l.E + shift
        top, prev_center = max([y[l] for l in ls] + [y[l] - l.E + l.E_free for l in ls] + [y[l] - l.E + l.E_bare for l in ls]), center
    gap = max(0.55 * span, OPTICAL_GAP_MIN / (1 - OPTICAL_GAP_MIN) * (top + span) * 1.05)
    offset = top + gap - e_lo
    cuts.append(dict(y0=top, y1=top + gap, size=k.D1["f_Hz"] / 1e6, kind="optical"))
    for l in excited:
        y[l] = l.E + offset
    return y, offset, cuts


def _cut_text(c):
    if c["kind"] == "optical":
        return "cut: %.3f THz" % (c["size"] / 1e6)
    return "cut: %.2f MHz" % c["size"]


def _signed(x, digits=1):
    x = 0.0 if round(x, digits) == 0 else x                  # no signed zero
    return ("%+.*f" % (digits, x)).replace("-", "−")


def _decomposition(a):
    """X(+S+Z=Y): the detuning from the shifted transition, its Stark and Zeeman shifts, and the detuning from the unshifted transition"""
    return "%s(%s%s=%s)" % (_signed(a.detuning), _signed(a.stark), _signed(a.zeeman), _signed(a.detuning + a.stark + a.zeeman))


def _transition(a):
    return "%s→%s" % (_ket(a.g.F, a.g.m, False), _ket(a.e.F, a.e.m, True))


def _letters(n):
    """a, b, ..., z, aa, ab, ...: the n-th tag"""
    out = ""
    n += 1
    while n:
        n, r = divmod(n - 1, 26)
        out = chr(97 + r) + out
    return out


def _label(dr, i):
    """the label of arrow i in the table: its tag and the excited hyperfine level it addresses, as a1 or a2"""
    return "%s%d" % (dr.tags[i], dr.arrows[i].e.F)


def _row(dr, i):
    """the table row of arrow i: label, tone, transition, Omega/2pi (MHz), D/2pi (MHz) as X(+S+Z=Y)"""
    a = dr.arrows[i]
    return [_label(dr, i), dr.tones[a.tone].name, _transition(a), "%.2f" % a.rabi, _decomposition(a)]


def _row_outside(dr, j):
    """the table row of a transition driven beyond the drawn range, which has no arrow"""
    a = dr.outside[j]
    return ["", dr.tones[a.tone].name, _transition(a), "%.2f" % a.rabi, _decomposition(a)]


def _notes(dr):
    """the notes under the table: the two-photon detunings of the marked pairs, and the key of the detunings"""
    out = []
    for kind, mk, delta, idx in dr.markers:
        if kind == "two":
            out.append("δ/2π = %s kHz is the detuning of %s minus that of %s." % (_signed(delta * 1e3, 2), _label(dr, idx[0]),
                                                                                     _label(dr, idx[1])))
    out.append("Ω/2π and D/2π in MHz. The detuning D/2π of each tone is given as X(+S+Z=Y): the detuning X from the transition in the "
               "field and the trap light, the Stark shift S and the Zeeman shift Z of the transition, and the detuning Y from the transition "
               "without them. Each label gives the letter of the arrow and the excited hyperfine level F′ that it addresses.")
    return out


def draw(ax, lv, tones, B_G, depth_MHz, window_MHz=1500.0, max_gap_MHz=1500.0, scale_MHz=None, names=None):
    """draw the scheme of the levels lv (from levels()) and the tones on ax, and return the Drawing, already checked"""
    for t in tones:
        if t.name not in style.TONES:
            _refuse(8, "the tone %r is not a tone of the repository (core.style.TONES)" % t.name)
    if len({round(t.freq, 9) for t in tones}) < len(tones):
        _refuse(8, "two tones share one frequency")
    if len({(t.sideband, t.direction) for t in tones}) < len(tones):
        _refuse(8, "two tones share one sideband and one direction")
    dr = Drawing(ax, list(lv), list(tones), B_G, depth_MHz)
    _check_levels(dr)
    inside, dr.outside = transitions(lv, tones, B_G, depth_MHz, window_MHz)
    if not inside:
        _refuse(4, "no transition lies within the window")
    y, dr.excited_offset, cuts = _layout(lv, [a.g.E + tones[a.tone].freq for a in inside], max_gap_MHz)
    dr.y = y
    # rules 1, 2, 11, 14: each level twice, the hyperfine levels dotted, the clock states thicker, the interference sublevels red
    for blk, F in sorted({(l.block, l.F) for l in lv}):
        ls = [l for l in lv if l.block == blk and l.F == F]
        yb = y[ls[0]] - ls[0].E + ls[0].E_bare
        dr.bare[(blk, F)], = ax.plot([min(l.m for l in ls) - 0.45, max(l.m for l in ls) + 0.45], [yb, yb], color=style.LIGHT, lw=0.6,
                                     ls=BARE_STYLE, zorder=1)
    for l in lv:
        gray, = ax.plot([l.m - HALF_WIDTH, l.m + HALF_WIDTH], [l.E_free - l.E + y[l]] * 2, color=style.LIGHT, lw=FREE_PT,
                        solid_capstyle="butt", zorder=2)
        lw = RED_PT if l.interference else CLOCK_PT if l.clock else LEVEL_PT
        solid, = ax.plot([l.m - HALF_WIDTH, l.m + HALF_WIDTH], [y[l]] * 2, color=RED if l.interference else style.INK, lw=lw,
                         solid_capstyle="butt", zorder=3)
        dr.lines[l] = (solid, gray)
    # rules 4, 5, 8, 9, 10: the arrows and the virtual levels
    om_max = max(a.rabi for a in inside)
    if min(a.rabi for a in inside) <= OMEGA_REF_MHZ:
        _refuse(9, "an arrow's Rabi frequency is not above the reference of the logarithmic width")
    dr.width_per_decade = W_MAX_PT / np.log10(om_max / OMEGA_REF_MHZ)
    for a in inside:
        t = tones[a.tone]
        a.start = (float(a.g.m), y[a.g])
        a.tip = (float(a.e.m), a.g.E + t.freq + dr.excited_offset)
        a.patch = FancyArrowPatch(a.start, a.tip, arrowstyle="-|>", mutation_scale=7, lw=arrow_width(dr, a.rabi),
                                  linestyle="-" if t.direction > 0 else style.DASHED, color=t.color, shrinkA=0, shrinkB=0,
                                  zorder=5 - a.rabi / om_max)
        ax.add_patch(a.patch)
        if (a.tone, a.e) not in dr.bars:
            dr.bars[(a.tone, a.e)], = ax.plot([a.tip[0] - 0.22, a.tip[0] + 0.22], [a.tip[1]] * 2, color=t.color, lw=0.9,
                                              ls=(0, (2.0, 1.2)), zorder=4)
    dr.arrows = inside
    # rule 13: the clock states in superposition, each in the color of the tone that couples it to an interference sublevel
    for l in lv:
        if l.clock:
            towards = [a for a in inside if a.g == l and a.e.interference]
            color = tones[max(towards, key=lambda a: a.rabi).tone].color if towards else style.INK
            dot, = ax.plot([l.m], [y[l]], marker="o", ms=4.5, mfc=color, mec=color, ls="none", zorder=6)
            ket = ax.text(l.m, y[l], _ket(l.F, l.m, False), color=color, fontsize=style.TEXT_MIN_PT, ha="center", va="top", zorder=6)
            dr.dots[l] = (dot, ket)
        if l.interference:
            dr.kets[l] = ax.text(l.m, y[l], _ket(l.F, l.m, True), color=RED, fontsize=style.TEXT_MIN_PT, ha="center", va="top", zorder=6)
    # rule 3: the cuts and the scale bar
    ex = [y[l] for l in lv if l.block == "excited"]
    x_left = min(l.m for l in lv) - 0.75
    for c in cuts:
        mid, h = 0.5 * (c["y0"] + c["y1"]), c["y1"] - c["y0"]
        for dy in (-0.06, 0.06):
            ax.plot([x_left - 0.1, x_left + 0.1], [mid + (dy - 0.03) * h, mid + (dy + 0.03) * h], color=style.MUTED, lw=0.8)
        c["text"] = ax.text(x_left - 0.18, mid, _cut_text(c), fontsize=style.TEXT_MIN_PT, color=style.MUTED, ha="right", va="center")
    dr.cuts = cuts
    if scale_MHz is None:
        span = max(ex + [a.tip[1] for a in inside]) - min(ex + [a.tip[1] for a in inside])
        scale_MHz = float(min((v for v in (10, 20, 50, 100, 200, 500) if v >= 0.15 * max(span, 50)), default=500))
    bar, = ax.plot([x_left, x_left], [min(ex), min(ex) + scale_MHz], color=style.INK, lw=1.4, solid_capstyle="butt")
    bar_text = ax.text(x_left - 0.18, min(ex) + scale_MHz / 2, "%g MHz" % scale_MHz, fontsize=style.TEXT_MIN_PT, ha="right", va="center")
    dr.scale = (bar, bar_text, scale_MHz)
    # level names, in one column at the right
    x_name = max(l.m for l in lv) + HALF_WIDTH + 0.3
    for blk, F in sorted({(l.block, l.F) for l in lv}):
        ls = [l for l in lv if l.block == blk and l.F == F]
        default = ("5P₁/₂ F′ = %d" if blk == "excited" else "5S₁/₂ F = %d") % F
        dr.name_texts.append(ax.text(x_name, float(np.mean([y[l] for l in ls])), (names or {}).get((blk, F), default),
                                     fontsize=style.TEXT_MIN_PT + 0.5, va="center", ha="left"))
    # rule 7: the resonances
    _mark_resonances(dr)
    # axes
    ms = sorted({l.m for l in lv})
    ax.set_xticks(ms)
    ax.set_xticklabels([("%+d" % m).replace("+0", "0").replace("-", "−") for m in ms])
    ax.set_xlabel("magnetic quantum number m")
    ax.set_yticks([])
    for s in ("left", "right", "top"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_bounds(min(ms) - 0.5, max(ms) + 0.5)
    ys = list(y.values()) + [a.tip[1] for a in inside] + [l.E_free - l.E + y[l] for l in lv]
    lo, hi = min(ys), max(ys)
    ax.set_ylim(lo - 0.09 * (hi - lo), hi + 0.06 * (hi - lo))
    ax.set_xlim(x_left - 2.6, max(ms) + 4.4)
    # rule 6: the tags at the virtual levels
    _place_tags(dr)
    check(dr)
    return dr


def _mark_resonances(dr):
    ax = dr.ax
    for i, a in enumerate(dr.arrows):
        if abs(a.detuning) < GAMMA_MHZ:
            mk, = ax.plot([a.tip[0]], [a.tip[1]], marker="*", ms=7, mfc="white", mec=style.INK, mew=0.8, zorder=7, ls="none")
            dr.markers.append(("single", mk, None, [i]))
    # a pair of tones on a pair of ground sublevels is marked once, at its vertex: an interference sublevel if one is a vertex, otherwise
    # the excited sublevel closest to single-photon resonance
    best = {}
    for i, a in enumerate(dr.arrows):
        for j, b in enumerate(dr.arrows):
            if j <= i or a.tone == b.tone or a.g == b.g or a.e != b.e:
                continue
            if (b.g.F, b.g.m) < (a.g.F, a.g.m):              # delta is the detuning of the leg on F = 1 (or the lower m) less the other
                i_, j_ = j, i
            else:
                i_, j_ = i, j
            a_, b_ = dr.arrows[i_], dr.arrows[j_]
            delta = (a_.g.E + dr.tones[a_.tone].freq) - (b_.g.E + dr.tones[b_.tone].freq)
            if abs(delta) < TWO_PHOTON_MHZ:
                key = frozenset(((a.tone, a.g.F, a.g.m), (b.tone, b.g.F, b.g.m)))
                rank = (not a.e.interference, abs(a.detuning))
                if key not in best or rank < best[key][0]:
                    best[key] = (rank, i_, j_, delta)
    for _, i, j, delta in sorted(best.values()):
        a, b = dr.arrows[i], dr.arrows[j]
        mk, = ax.plot([a.tip[0]], [0.5 * (a.tip[1] + b.tip[1])], marker="o", ms=6, mfc="none", mec=style.INK, mew=0.9, zorder=7, ls="none")
        dr.markers.append(("two", mk, delta, [i, j]))


def _assign_tags(dr):
    """one tag for each virtual level of one tone from one ground sublevel, numbered by tone and ground sublevel"""
    key_to_tag = {}
    for i in sorted(range(len(dr.arrows)), key=lambda i: (dr.arrows[i].tone, dr.arrows[i].g.F, dr.arrows[i].g.m, dr.arrows[i].e.m)):
        a = dr.arrows[i]
        key = (a.tone, a.g, a.e.m)
        key_to_tag.setdefault(key, _letters(len(key_to_tag)))
        dr.tags[i] = key_to_tag[key]


def _place_tags(dr):
    """each tag next to the end of its virtual-level bar, at the first of several places where it overlaps no text, preferring places
    that no arrow crosses"""
    _assign_tags(dr)
    ax, fig = dr.ax, dr.ax.figure
    for i, a in enumerate(dr.arrows):
        tag = dr.tags[i]
        if tag not in dr.tag_texts:
            dr.tag_texts[tag] = ax.text(a.tip[0], a.tip[1], tag, color=dr.tones[a.tone].color, fontsize=style.TEXT_MIN_PT,
                                        fontweight="bold", ha="left", va="center", zorder=8,
                                        bbox=dict(facecolor="white", edgecolor="none", pad=0.4, alpha=0.85))
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    _place_kets(dr)
    fig.canvas.draw()
    to_data = ax.transData.inverted()
    placed = [t.get_window_extent(r) for t in dr.name_texts + [k_ for _, k_ in dr.dots.values()] + list(dr.kets.values())]
    placed += [m[1].get_window_extent(r) for m in dr.markers]                 # the markers of the resonances
    bars = {key: line.get_window_extent(r) for key, line in dr.bars.items()}   # the virtual levels, which a tag should not cover
    segments = [(ax.transData.transform(a.start), ax.transData.transform(a.tip), a.patch.get_linewidth()) for a in dr.arrows]
    tip_of = {tag: dr.arrows[i].tip for i, tag in dr.tags.items()}
    own_bars = {tag: {(dr.arrows[i].tone, dr.arrows[i].e) for i, g in dr.tags.items() if g == tag} for tag in dr.tag_texts}
    for tag in sorted(dr.tag_texts):
        txt = dr.tag_texts[tag]
        cx, cy = ax.transData.transform(tip_of[tag])
        bar = ax.transData.transform((tip_of[tag][0] + 0.22, tip_of[tag][1]))[0] - cx
        candidates = [(cx + bar + 2, cy, "left", "center"), (cx - bar - 2, cy, "right", "center"), (cx + bar + 2, cy + 4, "left", "bottom"),
                      (cx - bar - 2, cy + 4, "right", "bottom"), (cx + bar + 2, cy - 4, "left", "top"), (cx - bar - 2, cy - 4, "right", "top")]
        candidates += [(cx + bar + 2 + 9 * n, cy + dy, "left", "center") for n in range(1, 8) for dy in (0, 9, -9)]
        candidates += [(cx - bar - 2 - 9 * n, cy + dy, "right", "center") for n in range(1, 8) for dy in (0, 9, -9)]
        candidates += [(cx + sx * (bar + 2 + 9 * n), cy + dy, "left" if sx > 0 else "right", "center") for n in range(0, 8)
                       for dy in (18, -18) for sx in (1, -1)]
        best = None
        for x, y, ha, va in candidates:
            txt.set_ha(ha)
            txt.set_va(va)
            txt.set_position(tuple(to_data.transform((x, y))))
            b = txt.get_window_extent(r)
            if any(style._overlap(b.expanded(1.15, 1.15), o) > 0 for o in placed):
                continue
            cost = sum(1.0 for key, bb in bars.items() if key not in own_bars[tag] and style._overlap(b, bb) > 0)
            for p0, p1, lw in segments:
                pts = p0 + np.linspace(0, 1, 200)[:, None] * (p1 - p0)
                if np.any((pts[:, 0] > b.x0) & (pts[:, 0] < b.x1) & (pts[:, 1] > b.y0) & (pts[:, 1] < b.y1)):
                    cost += 0.2 + lw
            if best is None or cost < best[0] - 1e-9:
                best = (cost, x, y, ha, va)
            if cost == 0.0:
                break
        if best is None:
            _refuse(6, "no free place for the tag %s" % tag)
        _, x, y, ha, va = best
        txt.set_ha(ha)
        txt.set_va(va)
        txt.set_position(tuple(to_data.transform((x, y))))
        placed.append(txt.get_window_extent(r))


def table(fig, dr, rect, blocks=1):
    """the table of the arrows in the axes rect (figure fraction), in one or two blocks side by side, with its notes"""
    ax = fig.add_axes(rect)
    ax.set_gid("decoration")
    ax.axis("off")
    order = sorted(range(len(dr.arrows)), key=lambda i: (len(dr.tags[i]), dr.tags[i], dr.arrows[i].e.F))
    header = ["", "tone", "transition", "Ω/2π", "D/2π"]
    kw = dict(fontsize=style.TEXT_MIN_PT, transform=ax.transAxes, va="top")
    cells, heads, outside = {}, [], {}
    for b in range(blocks):
        heads.append([ax.text(0, 1, h, ha="left", fontweight="bold", **kw) for h in header])
    for i in order:
        color = dr.tones[dr.arrows[i].tone].color
        cells[i] = [ax.text(0, 1, c, ha="left", color=color if k_ < 2 else style.INK, fontweight="bold" if k_ == 0 else "normal", **kw)
                    for k_, c in enumerate(_row(dr, i))]
    rows_out = []
    if dr.outside:
        rows_out.append([ax.text(0, 1, "", **kw), ax.text(0, 1, "beyond the drawn range", ha="left", style="italic", **kw)] +
                        [ax.text(0, 1, "", **kw) for _ in range(3)])
        for j in range(len(dr.outside)):
            color = dr.tones[dr.outside[j].tone].color
            outside[j] = [ax.text(0, 1, c, ha="left", color=color if k_ < 2 else style.INK, **kw) for k_, c in enumerate(_row_outside(dr, j))]
            rows_out.append(outside[j])
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    box = ax.get_window_extent(r)
    every = [cells[i] for i in order] + [row for row in rows_out[1:]]
    widths = [max([heads[0][c].get_window_extent(r).width] + [row[c].get_window_extent(r).width for row in every]) for c in range(5)]
    height = heads[0][1].get_window_extent(r).height * 1.3
    gap = 6.0
    block_width = sum(widths) + gap * 4
    body = [cells[i] for i in order] + rows_out
    per_block = int(np.ceil(len(body) / blocks))
    for b in range(blocks):
        x0 = box.x0 + b * (block_width + 3 * gap)
        rows = [heads[b]] + body[b * per_block:(b + 1) * per_block]
        for k_, row in enumerate(rows):
            x = x0
            for c, t in enumerate(row):
                t.set_position(((x - box.x0) / box.width, 1 - k_ * height / box.height))
                x += widths[c] + gap
    y_notes = 1 - (per_block + 1) * height / box.height - 0.2 * height / box.height
    import textwrap
    width_chars = max(20, int((box.width if blocks == 1 else 2 * block_width) / (0.55 * style.TEXT_MIN_PT * fig.dpi / 72)))
    notes = [ax.text(0, y_notes, "\n".join(textwrap.wrap(n, width_chars)), ha="left", color=style.INK, **kw) for n in _notes(dr)]
    fig.canvas.draw()
    for k_ in range(1, len(notes)):
        prev = notes[k_ - 1].get_window_extent(r)
        notes[k_].set_position((0, (prev.y0 - 2 - box.y0) / box.height))
    dr.table = dict(ax=ax, heads=heads, cells=cells, outside=outside, notes=notes)
    return ax


def _place_kets(dr):
    """the kets of the clock states and of the interference sublevels, next to their lines: below, below right, below left, right or left,
    the first of these that no arrow crosses (or the one the thinnest arrows cross)"""
    ax = dr.ax
    r = ax.figure.canvas.get_renderer()
    to_data = ax.transData.inverted()
    segments = [(ax.transData.transform(a.start), ax.transData.transform(a.tip), a.patch.get_linewidth()) for a in dr.arrows]
    for l, txt in [(l, ket) for l, (_, ket) in dr.dots.items()] + list(dr.kets.items()):
        cx, cy = ax.transData.transform((l.m, dr.y[l]))
        half = ax.transData.transform((l.m + HALF_WIDTH, dr.y[l]))[0] - cx
        candidates = [(cx, cy - 4, "center", "top"), (cx + half + 2, cy - 3, "left", "top"), (cx - half - 2, cy - 3, "right", "top"),
                      (cx + half + 3, cy, "left", "center"), (cx - half - 3, cy, "right", "center")]
        best = None
        for k_, (x, y, ha, va) in enumerate(candidates):
            txt.set_ha(ha)
            txt.set_va(va)
            txt.set_position(tuple(to_data.transform((x, y))))
            b = txt.get_window_extent(r).expanded(1.1, 1.2)
            cost = 0.0
            for p0, p1, lw in segments:
                pts = p0 + np.linspace(0, 1, 200)[:, None] * (p1 - p0)
                if np.any((pts[:, 0] > b.x0) & (pts[:, 0] < b.x1) & (pts[:, 1] > b.y0) & (pts[:, 1] < b.y1)):
                    cost += 0.2 + lw
            if best is None or cost < best[0] - 1e-9:
                best = (cost, x, y, ha, va)
            if cost == 0.0:
                break
        _, x, y, ha, va = best
        txt.set_ha(ha)
        txt.set_va(va)
        txt.set_position(tuple(to_data.transform((x, y))))


# the checks ------------------------------------------------------------------------------------------------------------------------------
def _check_levels(dr):
    ref = {}
    for block, name in (("ground", "5S1/2"), ("excited", "5P1/2")):
        E = structure.eigenstates(name, dr.B_G, dr.depth_MHz)[0]
        E0 = structure.eigenstates(name, dr.B_G, 0.0)[0]
        Eb = structure.eigenstates(name, 0.0, 0.0)[0]
        for i, (F, m) in enumerate(structure.STATES):
            ref[(block, F, m)] = (E[i], E0[i], Eb[i])
    seen = set()
    for l in dr.levels:
        key = (l.block, l.F, l.m)
        if key not in ref:
            _refuse(1, "the sublevel %s F=%d m=%+d does not exist" % key)
        if key in seen:
            _refuse(1, "the sublevel %s F=%d m=%+d is drawn twice" % key)
        seen.add(key)
        if max(abs(l.E - ref[key][0]), abs(l.E_free - ref[key][1]), abs(l.E_bare - ref[key][2])) > 1e-9:
            _refuse(1, "the energy of %s F=%d m=%+d is not that of the diagonalization" % key)
        if l.clock != (l.block == "ground" and (l.F, l.m) in structure.CLOCK_PAIR):
            _refuse(11, "the clock flag of %s F=%d m=%+d is wrong" % key)
        if l.interference and l.block != "excited":
            _refuse(14, "a ground sublevel is flagged as an interference sublevel")


def check(dr, with_legend=False):
    """refuse a drawing that breaks a rule; with_legend also checks the legend (rule 11), which is drawn after the scheme"""
    _check_levels(dr)
    # rule 2
    for l in dr.levels:
        solid, gray = dr.lines[l]
        if abs(solid.get_ydata()[0] - dr.y[l]) > 1e-9 or abs(gray.get_ydata()[0] - (dr.y[l] + l.E_free - l.E)) > 1e-9:
            _refuse(2, "a level is not drawn at its light-free and its light-shifted position")
        if gray.get_color() != style.LIGHT or gray.get_linewidth() >= solid.get_linewidth():
            _refuse(2, "the light-free line is not thin and gray")
        dotted = dr.bare.get((l.block, l.F))
        if dotted is None or abs(dotted.get_ydata()[0] - (dr.y[l] + l.E_bare - l.E)) > 1e-9:
            _refuse(2, "a hyperfine level without field and trap light is not drawn where it lies")
    # rule 3: one scale within each block, the cuts, the scale bar
    for blk in ("ground", "excited"):
        for F in {l.F for l in dr.levels if l.block == blk}:
            off = [dr.lines[l][0].get_ydata()[0] - l.E for l in dr.levels if l.block == blk and l.F == F]
            if np.ptp(off) > 1e-9:
                _refuse(3, "the levels of one block are not on one frequency scale")
    off = {round(dr.lines[l][0].get_ydata()[0] - l.E, 6) for l in dr.levels if l.block == "excited"}
    if len(off) != 1 or abs(off.pop() - dr.excited_offset) > 1e-6:
        _refuse(3, "the excited block is cut")
    kinds = [c["kind"] for c in dr.cuts]
    if kinds.count("optical") != 1:
        _refuse(3, "the optical gap is not cut exactly once")
    for c in dr.cuts:
        if c.get("text") is None or _cut_text(c) != c["text"].get_text():
            _refuse(3, "a cut is not labeled with its true size")
    ys = [dr.y[l] for l in dr.levels] + [a.tip[1] for a in dr.arrows]
    opt = [c for c in dr.cuts if c["kind"] == "optical"][0]
    if (opt["y1"] - opt["y0"]) < OPTICAL_GAP_MIN * (max(ys) - min(ys)):
        _refuse(3, "the optical gap is drawn too small")
    centers = sorted(np.mean([l.E for l in dr.levels if l.block == "ground" and l.F == F]) for F in {l.F for l in dr.levels if l.block == "ground"})
    if kinds.count("hyperfine") < sum(1 for a, b in zip(centers, centers[1:]) if b - a > 1500.0):
        _refuse(3, "a gap larger than the window is not cut")
    bar, bar_text, mhz = dr.scale
    if abs(np.ptp(bar.get_ydata()) - mhz) > 1e-9 or bar_text.get_text() != "%g MHz" % mhz:
        _refuse(3, "the scale bar does not match its label")
    # rule 4: the set of arrows is the set of transitions with a nonzero dipole in the window, one arrow each
    inside, _ = transitions(dr.levels, dr.tones, dr.B_G, dr.depth_MHz, 1e12)
    keys = [(a.tone, a.g, a.e) for a in dr.arrows]
    if len(set(keys)) != len(keys):
        _refuse(4, "two arrows for one transition")
    expected = {(a.tone, a.g, a.e): a.rabi for a in inside}
    if set(keys) | {(a.tone, a.g, a.e) for a in dr.outside} != set(expected):
        _refuse(4, "an arrow is missing, or one is drawn without a dipole")
    for a in dr.arrows:
        if abs(a.rabi - expected[(a.tone, a.g, a.e)]) > 1e-9 * a.rabi:
            _refuse(4, "an arrow's Rabi frequency is not that of the eigenstate dipoles")
    # rule 5
    for a in dr.arrows:
        (x0, y0), (x1, y1) = a.patch._posA_posB
        if abs(x1 - a.e.m) > 1e-12 or abs(y1 - (a.g.E + dr.tones[a.tone].freq + dr.excited_offset)) > 1e-9:
            _refuse(5, "an arrow does not end at the center of its sublevel at the tone's frequency")
        if abs(x0 - a.g.m) > 1e-12 or abs(y0 - dr.y[a.g]) > 1e-9:
            _refuse(5, "an arrow does not start at the center of its ground sublevel")
        vb = dr.bars.get((a.tone, a.e))
        if vb is None or abs(np.mean(vb.get_xdata()) - a.e.m) > 1e-12 or abs(vb.get_ydata()[0] - y1) > 1e-9:
            _refuse(5, "the virtual level of an arrow is not marked at its tip")
    # rule 6: tags at the virtual levels, all texts apart
    if sorted(dr.tags) != list(range(len(dr.arrows))):
        _refuse(6, "an arrow has no tag")
    for i, a in enumerate(dr.arrows):
        t = dr.tag_texts.get(dr.tags[i])
        if t is None or t.get_text() != dr.tags[i] or matplotlib.colors.to_hex(t.get_color()) != dr.tones[a.tone].color.lower():
            _refuse(6, "an arrow's tag is missing or not in the color of its tone")
        b = dr.tags[i]
        if any(dr.tags[j] == b and (dr.arrows[j].tone, dr.arrows[j].g, dr.arrows[j].tip) != (a.tone, a.g, a.tip) for j in dr.tags):
            _refuse(6, "one tag names two virtual levels")
    for a in dr.arrows:
        bare = dr.tones[a.tone].freq - (a.e.E_bare - a.g.E_bare)
        if abs(a.detuning + a.stark + a.zeeman - bare) > 1e-9:
            _refuse(6, "the Stark and Zeeman shifts of an arrow do not add up to the unshifted detuning")
    fig = dr.ax.figure
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    texts = list(dr.tag_texts.values()) + dr.name_texts + [c["text"] for c in dr.cuts] + [dr.scale[1]] + \
        [ket for _, ket in dr.dots.values()] + list(dr.kets.values())
    boxes = [t.get_window_extent(r) for t in texts]
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            if style._overlap(boxes[i], boxes[j]) > 1.0:
                _refuse(6, "the texts %r and %r overlap" % (texts[i].get_text(), texts[j].get_text()))
    for tag, t in dr.tag_texts.items():
        tip = next(dr.arrows[i].tip for i, g in dr.tags.items() if g == tag)
        if np.hypot(*(dr.ax.transData.transform(tip) - np.array([t.get_window_extent(r).x0 + t.get_window_extent(r).x1,
                                                                    t.get_window_extent(r).y0 + t.get_window_extent(r).y1]) / 2)) > 90:
            _refuse(6, "the tag %s is far from its virtual level" % tag)
    # rule 7
    need_single = {i for i, a in enumerate(dr.arrows) if abs(a.detuning) < GAMMA_MHZ}
    if need_single != {m[3][0] for m in dr.markers if m[0] == "single"}:
        _refuse(7, "a single-photon resonance is not marked, or a marked one is not resonant")
    for kind, mk, delta, idx in dr.markers:
        if kind == "two":
            a, b = dr.arrows[idx[0]], dr.arrows[idx[1]]
            d = (a.g.E + dr.tones[a.tone].freq) - (b.g.E + dr.tones[b.tone].freq)
            if abs(d) >= TWO_PHOTON_MHZ or abs(d - delta) > 1e-12:
                _refuse(7, "a marked two-photon resonance is not resonant")
    two = [m for m in dr.markers if m[0] == "two"]
    pairs = {frozenset(((dr.arrows[m[3][0]].tone, dr.arrows[m[3][0]].g), (dr.arrows[m[3][1]].tone, dr.arrows[m[3][1]].g))) for m in two}
    vertices = {dr.arrows[m[3][0]].e for m in two}
    for i, a in enumerate(dr.arrows):
        for j, b in enumerate(dr.arrows):
            if j > i and a.tone != b.tone and a.g != b.g and a.e == b.e:
                d = (a.g.E + dr.tones[a.tone].freq) - (b.g.E + dr.tones[b.tone].freq)
                if abs(d) < TWO_PHOTON_MHZ and frozenset(((a.tone, a.g), (b.tone, b.g))) not in pairs:
                    _refuse(7, "a two-photon resonance is not marked")
    # rule 8
    for a in dr.arrows:
        t = dr.tones[a.tone]
        if style.TONES[t.name] != (t.sideband, t.direction):
            _refuse(8, "the tone %r does not have its sideband and direction" % t.name)
        if matplotlib.colors.to_hex(a.patch.get_edgecolor()) != t.color.lower() or \
                matplotlib.colors.to_hex(dr.bars[(a.tone, a.e)].get_color()) != t.color.lower():
            _refuse(8, "an arrow does not have the color of its sideband")
    # rules 9 and 10
    ratio = np.array([a.patch.get_linewidth() / np.log10(a.rabi / OMEGA_REF_MHZ) for a in dr.arrows])
    if np.ptp(ratio) > 1e-12 * ratio.max() or abs(ratio[0] - dr.width_per_decade) > 1e-12 * ratio[0]:
        _refuse(9, "an arrow width is not proportional to the logarithm of its Rabi frequency")
    for a in dr.arrows:
        if (a.patch.get_linestyle() in ("-", "solid")) != (dr.tones[a.tone].direction > 0):
            _refuse(10, "an arrow's line style does not match its direction")
    # rule 11: the clock states thicker
    plain = [dr.lines[o][0].get_linewidth() for o in dr.levels if not o.clock and not o.interference]
    for l in dr.levels:
        if l.clock and plain and not dr.lines[l][0].get_linewidth() > max(plain):
            _refuse(11, "a clock state is not drawn thicker")
    # rule 13: filled circles on the clock states
    for l in dr.levels:
        if l.clock:
            dot = dr.dots.get(l, (None, None))[0]
            if dot is None or dot.get_marker() != "o" or dot.get_markerfacecolor() in ("none", None) or \
                    abs(dot.get_xdata()[0] - l.m) > 1e-12 or abs(dot.get_ydata()[0] - dr.y[l]) > 1e-9:
                _refuse(13, "a clock state has no filled circle")
            if dr.dots[l][1].get_text() != _ket(l.F, l.m, False):
                _refuse(13, "a clock state's circle has no ket")
    # rule 14: the interference sublevels in red, each the vertex of a marked two-photon resonance
    for l in dr.levels:
        red = matplotlib.colors.to_hex(dr.lines[l][0].get_color()) == RED.lower()
        if red != l.interference:
            _refuse(14, "an excited sublevel is red without being declared an interference sublevel, or the reverse")
        if l.interference and l not in vertices:
            _refuse(14, "a red sublevel is not the vertex of a marked two-photon resonance")
        if l.interference and (l not in dr.kets or dr.kets[l].get_text() != _ket(l.F, l.m, True)):
            _refuse(14, "a red sublevel has no ket")
    if with_legend:
        if dr.legend is None:
            _refuse(11, "the scheme has no legend")
        texts = [t.get_text() for t in dr.legend.get_texts()]
        for t in dr.tones:
            if not any(_same(_legend_entry(dr, t), x) for x in texts):
                _refuse(11, "the legend does not name the tone %r with its direction, polarization and Omega" % t.name)
        if not any(_same(x, "Ω/2π = %s MHz" % ", ".join("%g" % v for v in width_key(dr))) for x in texts):
            _refuse(9, "the legend does not show sample widths")
        if dr.table is None or sorted(dr.table["cells"]) != list(range(len(dr.arrows))):
            _refuse(6, "the table does not list every arrow once")
        for i, cells in dr.table["cells"].items():
            if [c.get_text() for c in cells] != _row(dr, i):
                _refuse(6, "a row of the table does not state its arrow")
        if sorted(dr.table["outside"]) != list(range(len(dr.outside))) or \
                any([c.get_text() for c in cells] != _row_outside(dr, j) for j, cells in dr.table["outside"].items()):
            _refuse(4, "the table does not list every transition beyond the drawn range")
        notes = [" ".join(n.get_text().split()) for n in dr.table["notes"]]
        if notes != [" ".join(n.split()) for n in _notes(dr)]:
            _refuse(6, "the notes of the table do not state the two-photon detunings and the key of the detunings")
    return True


def _legend_entry(dr, t):
    """name, sideband, direction and polarization of a tone; its Rabi frequency on each transition is in the table. The sideband is named
    only when the tones come from the electro-optic modulator (dr.sidebands, true by default)"""
    pol = POL_NAME[next(iter(t.pol))] if len(t.pol) == 1 else "elliptical"
    side = [style.SIDEBAND[t.sideband].replace("-", "−")] if getattr(dr, "sidebands", True) else []
    return "%s: %s" % (t.name, ", ".join(side + ["+z" if t.direction > 0 else "−z", pol]))


def arrow_width(dr, rabi_MHz):
    """the width in points of an arrow of Rabi frequency Omega/2pi = rabi_MHz, rule 9"""
    return dr.width_per_decade * np.log10(rabi_MHz / OMEGA_REF_MHZ)


def width_key(dr):
    """the round values of Omega/2pi whose widths the legend shows: the smallest and the largest at or below the drawn range, and one between"""
    lo, hi = min(a.rabi for a in dr.arrows), max(a.rabi for a in dr.arrows)
    grid = (0.1, 0.2, 0.5, 1, 2, 5, 10, 20, 50)
    small = max([v for v in grid if v <= max(lo, 0.1)], default=0.1)
    large = max([v for v in grid if v <= hi], default=grid[0])
    middle = [v for v in grid if small < v < large]
    return sorted({small, large} | ({middle[len(middle) // 2]} if middle else set()))


def _wrap(text, width):
    import textwrap
    return "\n".join(textwrap.wrap(text, width, break_long_words=False)) if width else text


def _same(a, b):
    return " ".join(a.split()) == " ".join(b.split())


def legend(fig, dr, ncol=1, wrap=None):
    """the legend of the scheme, placed above everything the axes draws, with entries wrapped at wrap characters (default: what fits the
    printed width of the figure in ncol columns)"""
    if wrap is None:
        wrap = int(fig.get_figwidth() / style.CM / ncol * 6.3) - 1
    from matplotlib.legend_handler import HandlerTuple
    hs, labs = [], []
    for t in dr.tones:
        hs.append(Line2D([], [], color=t.color, lw=1.6, ls="-" if t.direction > 0 else style.DASHED))
        labs.append(_legend_entry(dr, t))
    values = width_key(dr)
    hs.append(tuple(Line2D([], [], color=style.INK, lw=arrow_width(dr, v)) for v in values))
    labs.append("Ω/2π = %s MHz" % ", ".join("%g" % v for v in values))
    if any(l.interference for l in dr.levels):
        hs.append(Line2D([], [], color=RED, lw=RED_PT))
        labs.append("interference sublevel")
    if dr.dots:
        hs.append(Line2D([], [], marker="o", ms=4.5, mfc=style.INK, mec=style.INK, ls="none"))
        labs.append("clock states")
    if any(m[0] == "single" for m in dr.markers):
        hs.append(Line2D([], [], marker="*", ms=7, mfc="white", mec=style.INK, ls="none"))
        labs.append("single-photon resonance")
    if any(m[0] == "two" for m in dr.markers):
        hs.append(Line2D([], [], marker="o", ms=6, mfc="none", mec=style.INK, ls="none"))
        labs.append("two-photon resonance")
    hs.append(Line2D([], [], color=style.INK, lw=0.9, ls=(0, (2.0, 1.2))))
    labs.append("virtual level")
    hs.append(Line2D([], [], color=style.LIGHT, lw=FREE_PT))
    labs.append("light-free level")
    hs.append(Line2D([], [], color=style.LIGHT, lw=0.6, ls=BARE_STYLE))
    labs.append("bare level")
    labs = [_wrap(t, wrap) for t in labs]
    fig.canvas.draw()
    box = dr.ax.get_tightbbox(fig.canvas.get_renderer()).transformed(fig.transFigure.inverted())
    dr.legend = fig.legend(hs, labs, loc="lower center", bbox_to_anchor=(0.5 * (box.x0 + box.x1), box.y1 + 0.01), ncol=ncol,
                           fontsize=style.TEXT_MIN_PT, frameon=False, handlelength=2.6, columnspacing=1.4,
                           handler_map={tuple: HandlerTuple(ndivide=None, pad=0.6)})
    return dr.legend


def save(fig, dr, stem):
    """check the scheme with its legend, then save it through core.style.save (white margins)"""
    check(dr, with_legend=True)
    style.save(fig, stem)


# the self-test: one test per rule --------------------------------------------------------------------------------------------------------
LAMBDA = {("ground", 1, -1), ("ground", 2, 1), ("excited", 2, 0)}


def comb(Delta_MHz, B_G, depth_MHz, aom_MHz, rabi_reduced=(20.0, 2.0, 3.6, 11.0)):
    """the four tones of one laser, one electro-optic modulator and one double-passed acousto-optic modulator in back-reflection: the
    carrier and the +1 sideband travel forward (sigma-); after the modulator's shift aom_MHz and the reflection both travel backward
    (sigma+). The control is the forward carrier, Delta_MHz above |2,+1> -> |2',0>; the probe is the backward +1 sideband, two-photon
    resonant with it; the F = 1 repumper is the forward +1 sideband and the F = 2 repumper the backward carrier"""
    E = {(l.block, l.F, l.m): l.E for l in levels(B_G, depth_MHz)}
    f_control = Delta_MHz + E[("excited", 2, 0)] - E[("ground", 2, 1)]
    f_probe = Delta_MHz + E[("excited", 2, 0)] - E[("ground", 1, -1)]
    f_eom = f_probe - aom_MHz - f_control
    rc, rp, r1, r2 = rabi_reduced
    return [Tone("control", f_control, {-1: 1.0}, rc, ((2, 1), (2, 0))), Tone("probe", f_probe, {1: 1.0}, rp, ((1, -1), (2, 0))),
            Tone("F = 1 repumper", f_control + f_eom, {-1: 1.0}, r1, ((1, 1), (2, 0))),
            Tone("F = 2 repumper", f_control + aom_MHz, {1: 1.0}, r2, ((2, -1), (1, 0)))]


def _example(tones=None, keep=None, interference=((2, 0),), bare=False):
    """the D1 clock pair at the clock field in a 500 mW lattice (or without field and trap light), with the four tones of comb() 200 MHz
    above |2',0>; with keep, only the control and the probe"""
    from . import trap
    U = 0.0 if bare else trap.depth_MHz()
    B = 0.0 if bare else structure.clock_field(U)
    lv = levels(B, U, keep, interference)
    if tones is None:
        tones = comb(200.0, B, U, aom_MHz=-800.0)             # an illustrative shift; the shift is a setting of chapter 3
        if keep is not None:
            tones = tones[:2]
    style.setup()
    fig = plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, 21.0 * style.CM))
    ax = fig.add_axes([0.08, 0.3, 0.9, 0.42])
    return fig, ax, lv, tones, B, U


def _expect_refusal(rule, fn):
    try:
        fn()
    except SchemeError as err:
        return str(err).startswith("rule %d:" % rule)
    return False


def selftest(verbose=True):
    """one test per rule: a correct drawing passes, and a drawing that breaks the rule is refused. Prints PASS or FAIL for each rule"""
    import copy
    import os
    import tempfile
    results = []

    def fresh(**kw):
        fig, ax, lv, tn, B, U = _example(**kw)
        dr = draw(ax, lv, tn, B, U)
        table(fig, dr, [0.03, 0.01, 0.94, 0.2], blocks=2)
        legend(fig, dr, ncol=2)
        return fig, dr

    # 1. full structure: a phantom sublevel, and an energy not from the diagonalization, are refused
    fig, ax, lv, tn, B, U = _example()
    ok = check(draw(ax, lv, tn, B, U))
    ok &= _expect_refusal(1, lambda: draw(ax, lv + [Level("excited", 1, 2, 0.0, 0.0, 0.0)], tn, B, U))
    bad = [Level(l.block, l.F, l.m, l.E + 0.5, l.E_free, l.E_bare) if (l.block, l.F, l.m) == ("ground", 2, 2) else l for l in lv]
    ok &= _expect_refusal(1, lambda: draw(ax, bad, tn, B, U))
    plt.close("all")
    results.append(("1 full structure, no phantom sublevel", ok))
    # 2. light shifts: the gray line moved onto the solid line, and the dotted hyperfine level moved, are refused
    fig, dr = fresh()
    l = dr.levels[0]
    dr.lines[l][1].set_ydata([dr.y[l]] * 2)
    ok = _expect_refusal(2, lambda: check(dr))
    fig, dr = fresh()
    line = dr.bare[("ground", 2)]
    line.set_ydata(line.get_ydata() + 3.0)
    ok &= _expect_refusal(2, lambda: check(dr))
    plt.close("all")
    results.append(("2 light-free, light-shifted and unshifted levels", ok))
    # 3. one scale: a level off the scale of its block, a missing optical cut, and a wrong cut label are refused
    fig, dr = fresh()
    l = next(l for l in dr.levels if l.block == "ground" and l.F == 2)
    dr.y[l] += 1.0
    for line in dr.lines[l]:
        line.set_ydata(line.get_ydata() + 1.0)
    ok = _expect_refusal(3, lambda: check(dr)) or _expect_refusal(2, lambda: check(dr))
    fig, dr = fresh()
    dr.cuts = [c for c in dr.cuts if c["kind"] != "optical"]
    ok &= _expect_refusal(3, lambda: check(dr))
    fig, dr = fresh()
    dr.cuts[0]["text"].set_text("cut: 6800 MHz")
    ok &= _expect_refusal(3, lambda: check(dr))
    plt.close("all")
    results.append(("3 one frequency scale, cuts labeled", ok))
    # 4. one arrow per transition: a duplicate, a missing arrow, and no arrow of zero dipole
    fig, dr = fresh()
    d2 = copy.copy(dr)
    d2.arrows = dr.arrows + [dr.arrows[0]]
    ok = _expect_refusal(4, lambda: check(d2))
    d3 = copy.copy(dr)
    d3.arrows = dr.arrows[1:]
    ok &= _expect_refusal(4, lambda: check(d3)) or _expect_refusal(6, lambda: check(d3))
    A = structure.absorption(dr.B_G, dr.depth_MHz)
    zero = [(id(t), g, e) for t in dr.tones for g in dr.levels if g.block == "ground" for e in dr.levels if e.block == "excited"
            if rabi(t, g, e, A) == 0.0]
    ok &= len(zero) > 0 and not any((id(dr.tones[a.tone]), a.g, a.e) in zero for a in dr.arrows)
    plt.close("all")
    results.append(("4 one arrow per transition with a nonzero dipole", ok))
    # 5. tips: a tip moved off the sublevel center or off the tone frequency, and a missing virtual level, are refused
    fig, dr = fresh()
    a = dr.arrows[0]
    a.patch.set_positions(a.start, (a.tip[0] + 0.1, a.tip[1]))
    ok = _expect_refusal(5, lambda: check(dr))
    fig, dr = fresh()
    a = dr.arrows[0]
    a.patch.set_positions(a.start, (a.tip[0], a.tip[1] + 2.0))
    ok &= _expect_refusal(5, lambda: check(dr))
    fig, dr = fresh()
    dr.bars.pop((dr.arrows[0].tone, dr.arrows[0].e))
    ok &= _expect_refusal(5, lambda: check(dr))
    plt.close("all")
    results.append(("5 tips at the sublevel center, at the tone frequency", ok))
    # 6. tags and table: the decomposition X(+S+Z=Y) is nontrivial and adds up; a wrong row, a missing tag and two overlapping tags are
    # refused; arrows of one tone from one sublevel to one point share a tag
    fig, dr = fresh()
    ok = all(abs(a.stark) > 1.0 and a.zeeman != 0.0 for a in dr.arrows)
    ok &= len(dr.tag_texts) < len(dr.arrows) and check(dr, with_legend=True)
    dr.table["cells"][0][4].set_text(dr.table["cells"][0][4].get_text() + "1")
    ok &= _expect_refusal(6, lambda: check(dr, with_legend=True))
    fig, dr = fresh()
    dr.tag_texts["a"].set_text("b")
    ok &= _expect_refusal(6, lambda: check(dr))
    fig, dr = fresh()
    dr.tag_texts["b"].set_position(dr.tag_texts["a"].get_position())
    dr.tag_texts["b"].set_ha(dr.tag_texts["a"].get_ha())
    dr.tag_texts["b"].set_va(dr.tag_texts["a"].get_va())
    ok &= _expect_refusal(6, lambda: check(dr))
    plt.close("all")
    results.append(("6 every arrow tagged, every detuning in the table as X(+S+Z=Y)", ok))
    # 7. resonances: the Lambda pair is two-photon resonant and marked; tones tuned onto the line are marked; removing a mark is refused
    fig, dr = fresh(keep=LAMBDA)
    ok = sum(m[0] == "two" for m in dr.markers) == 1
    dr.markers = [m for m in dr.markers if m[0] != "two"]
    ok &= _expect_refusal(7, lambda: check(dr)) or _expect_refusal(14, lambda: check(dr))
    _, _, lv, tn, B, U = _example(keep=LAMBDA)
    tn[0].freq -= 200.0
    tn[1].freq -= 200.0
    fig, dr = fresh(keep=LAMBDA, tones=tn)
    ok &= any(m[0] == "single" for m in dr.markers)
    dr.markers = [m for m in dr.markers if m[0] != "single"]
    ok &= _expect_refusal(7, lambda: check(dr))
    plt.close("all")
    results.append(("7 resonances marked", ok))
    # 8. colors: an unknown tone and two tones of one sideband and direction are refused; a sideband keeps its color through the retro
    # pass; a recolored arrow is refused
    _, ax, lv, tn, B, U = _example()
    tn2 = copy.deepcopy(tn)
    tn2[0].name = "pump"
    ok = _expect_refusal(8, lambda: draw(ax, lv, tn2, B, U))
    tn3 = copy.deepcopy(tn)
    tn3[1].name = "control"
    ok &= _expect_refusal(8, lambda: draw(ax, lv, tn3, B, U))
    ok &= style.tone_color("control") == style.tone_color("F = 2 repumper") and style.tone_color("probe") == style.tone_color("F = 1 repumper")
    ok &= style.tone_color("control") != style.tone_color("probe")
    fig, dr = fresh()
    dr.arrows[0].patch.set_color(style.OKABE_ITO["yellow"])
    ok &= _expect_refusal(8, lambda: check(dr))
    plt.close("all")
    results.append(("8 one color per sideband, kept through the retro pass", ok))
    # 9. widths: a changed width is refused, and the legend shows sample widths
    fig, dr = fresh()
    ok = check(dr, with_legend=True)
    a = dr.arrows[-1]
    a.patch.set_linewidth(a.patch.get_linewidth() + 0.2)
    ok &= _expect_refusal(9, lambda: check(dr))
    plt.close("all")
    results.append(("9 widths proportional to |Omega|", ok))
    # 10. direction: a backward tone drawn solid is refused
    fig, dr = fresh()
    a = next(a for a in dr.arrows if dr.tones[a.tone].direction < 0)
    a.patch.set_linestyle("-")
    results.append(("10 forward solid, backward dashed", _expect_refusal(10, lambda: check(dr))))
    plt.close("all")
    # 11. names: a legend missing a tone, and a clock state drawn thin, are refused
    fig, dr = fresh()
    ok = check(dr, with_legend=True)
    dr.legend.get_texts()[0].set_text("control")
    ok &= _expect_refusal(11, lambda: check(dr, with_legend=True))
    fig, dr = fresh()
    l = next(l for l in dr.levels if l.clock)
    dr.lines[l][0].set_linewidth(LEVEL_PT)
    ok &= _expect_refusal(11, lambda: check(dr))
    plt.close("all")
    results.append(("11 names in the legend, clock states thicker", ok))
    # 12. margins: the saved image has a white border
    fig, dr = fresh()
    with tempfile.TemporaryDirectory() as tmp:
        stem = os.path.join(tmp, "scheme")
        save(fig, dr, stem)
        img = plt.imread(stem + ".png")
        border = np.concatenate([img[:20].reshape(-1, img.shape[2]), img[-20:].reshape(-1, img.shape[2]),
                                 img[:, :20].reshape(-1, img.shape[2]), img[:, -20:].reshape(-1, img.shape[2])])
        ok = bool(np.all(border[:, :3] > 0.999)) and os.path.exists(stem + ".pdf")
    plt.close("all")
    results.append(("12 white margins", ok))
    # 13. the clock states carry filled circles and kets; a hollow circle is refused
    fig, dr = fresh()
    ok = len(dr.dots) == 2
    next(iter(dr.dots.values()))[0].set_markerfacecolor("none")
    ok &= _expect_refusal(13, lambda: check(dr))
    plt.close("all")
    results.append(("13 filled circles on |1,-1> and |2,+1>", ok))
    # 14. one red sublevel for one interference, two for two; a red sublevel that is no vertex, or a lost red, is refused
    fig, dr = fresh()
    ok = sum(l.interference for l in dr.levels) == 1
    fig, dr = fresh(interference=((2, 0), (2, 1)), bare=True)
    ok &= sum(matplotlib.colors.to_hex(dr.lines[l][0].get_color()) == RED.lower() for l in dr.levels) == 2
    fig, ax, lv, tn, B, U = _example(interference=((2, 0), (2, 1)))
    ok &= _expect_refusal(14, lambda: draw(ax, lv, tn, B, U))          # at the clock field |1,0>, |2,+2> is 4.5 MHz off Raman resonance
    fig, dr = fresh()
    l = next(l for l in dr.levels if l.interference)
    dr.lines[l][0].set_color(style.INK)
    ok &= _expect_refusal(14, lambda: check(dr))
    plt.close("all")
    results.append(("14 the interference sublevels in red", ok))
    # 15. all transitions: the sigma+ probe draws 2 + 3 arrows from F = 1, the sigma- control 3 + 4 from F = 2
    fig, dr = fresh()
    count = {}
    for a in dr.arrows:
        key = (dr.tones[a.tone].name, a.g.F, a.e.F)
        count[key] = count.get(key, 0) + 1
    ok = count == {("probe", 1, 1): 2, ("probe", 1, 2): 3, ("control", 2, 1): 3, ("control", 2, 2): 4,
                   ("F = 1 repumper", 1, 1): 2, ("F = 1 repumper", 1, 2): 3, ("F = 2 repumper", 2, 1): 3, ("F = 2 repumper", 2, 2): 4}
    plt.close("all")
    results.append(("15 all transitions of the four tones: 2 + 3 from F = 1, 3 + 4 from F = 2", ok))
    if verbose:
        for name, good in results:
            print("%s level scheme rule %s" % ("PASS" if good else "FAIL", name))
    return all(g for _, g in results)


if __name__ == "__main__":
    import sys
    sys.exit(0 if selftest() else 1)
