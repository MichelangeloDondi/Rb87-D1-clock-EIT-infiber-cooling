"""The level schemes of the study: the sublevels of the D1 line and the optical tones that drive them, drawn by one function that refuses a
drawing breaking a rule. Each rule has a test in selftest().

 1. Full structure. Every level is an exact eigenstate of the hyperfine, Zeeman and trap Stark terms, taken from core.structure, the same
    diagonalization the computations use; only sublevels that exist are drawn.
 2. Light shifts. Each level is drawn twice: its light-free position as a thin gray line, its position in the trap light as a solid line.
    A dotted gray line marks each bare hyperfine level, without field and without trap light.
 3. One frequency scale, with a scale bar. A gap larger than max_gap_MHz (the ground hyperfine splitting) is cut, and the optical gap between
    5S1/2 and 5P1/2 is always cut and drawn large. Each cut is marked as a visual cut and labeled with the full literature value of the
    interval it removes [Steck], from core.constants: the D1 frequency with its vacuum wavelength, or the ground hyperfine splitting. The
    scale bar and the cut labels stand on the right, in the column of the level names, and the cut marks between it and the sublevels.
 4. One arrow per path: one tone from one ground sublevel to the excited sublevels of one m, so that the transitions of a tone to F' = 1
    and to F' = 2, which share the path, are drawn once. Every transition with a nonzero dipole between drawn sublevels whose virtual level
    lies within window_MHz of the excited levels is drawn; the others are listed in the table.
 5. The tip of an arrow is at the center of its excited sublevel in x and at the tone's frequency in y, where a short dashed bar of the
    tone's color marks the virtual level; the arrow starts at the center of its ground sublevel.
 6. Every arrow carries a letter in the color of its tone at its virtual level, and again under its ground sublevel. The letters of
    virtual levels that coincide stand side by side in one row, ordered by the m of their ground sublevels, so that each stands on the side
    its arrow comes from; a row stands above its virtual level unless a sublevel, a text or an arrow is there, and otherwise below or beside
    it, off its arrows. Under a ground sublevel the letters stand in one row, ordered by the m of the excited sublevels their arrows reach.
    The table of the figure lists each arrow under its tone as the letter and the excited hyperfine level it addresses (a1, a2), with its
    transition, dipole factor (rule 20), Rabi frequency, detuning in MHz as X(+S+Z=Y) and saturation parameter: X from the shifted
    transition, S its Stark shift, Z its Zeeman shift, and Y = X + S + Z from the unshifted transition. Transitions beyond the drawn range
    are listed below the arrows. No two texts overlap.
 7. A single-photon resonance (|Delta| < Gamma) and a two-photon resonance of two tones (|delta| < TWO_PHOTON_MHZ) are marked.
 8. One color per tone (core.style.COLOR), the same in every figure: four colors of the Okabe-Ito palette, distinct from each other and
    from the colors of the dark states. Each tone is a band of the electro-optic modulator traveling in one direction (core.style.TONES).
 9. Arrow width proportional to the Rabi frequency of its path, the quadrature sum of those of its transitions, W_MAX_PT for the
    strongest; the arrows are half transparent, and the legend shows the widths of round values of Omega/2pi in one entry.
10. Light traveling forward (+z) is solid, backward (-z) is dashed, with dashes and gaps of DASH_PT whatever the width of the arrow.
11. The legend names each tone with its sideband, direction and polarization, and states the conventions: one color per tone, the line
    style of the direction, and the width of the Rabi frequency; the table gives Omega/2pi on each transition.
12. White margins: the figure is saved through core.style.save.
13. The dark states: the two ground sublevels of each coherent Lambda system, as declared by the caller, and the arrows of its probe and
    its control are shaded in vermilion, all sublevels are drawn with one width, and the kets of the shaded sublevels are in vermilion.
14. The excited sublevels of each coherent Lambda system are drawn in vermilion with their kets, above their lines where nothing else is;
    the first system's vertex is a marked two-photon resonance, and the two-photon detuning of every further system is stated in the notes.
15. All transitions are shown: a sigma+ probe on F = 1 draws 2 + 3 arrows (to F' = 1 and F' = 2), a sigma- control on F = 2 draws 3 + 4.
16. A column at the right zooms on each hyperfine level, with its energies relative to the level without field and trap light (dotted):
    5P1/2 over ZOOM_SHARES[0] of the height, on one scale for its hyperfine levels, and each ground hyperfine level over ZOOM_SHARES[1].
    Each panel draws the light-free and the light-shifted sublevels and states the Stark shift and the Zeeman shift per unit of m; the
    5P1/2 panels draw the virtual levels within ZOOM_WINDOW_MHZ with their tags, placed as in the scheme, and name at their edge the
    tags of the virtual levels beyond it. The column starts where the scheme and its labels end, and its energy scales stand on the right.
17. The panels of 5P1/2 draw the arrows of their virtual levels with the widths, colors, line styles and shading of the scheme: each a
    straight line through its tip with the slope it has in the scheme, in MHz of the drawn vertical scale per unit of m, cut to the window
    of the panel, so that it appears steeper by the enlargement. The arrow of a virtual level beyond the panel shows the part that crosses it.
18. Populations, when given: next to every sublevel, its population (after 10 ms at the optimum, in the chapters), in small gray
    figures placed off the arrows and the lines, overlapping no text.
19. Settings, when given: above the scheme, the settings of the modulators: the frequency f_EOM and the index beta of the electro-optic
    modulator, the shift f_A of the double-passed acousto-optic modulator and its drive frequency |f_A|/2, and the back-reflection R.
20. The table gives the dipole factor of each transition, |<e|er_q|g>|^2 between the eigenstates for the polarization of the tone, in units
    of |<J=1/2||er||J'=1/2>|^2 (the squared Clebsch-Gordan coefficient times the hyperfine factor of [Steck] without field), as a fraction
    of denominator 12 or a divisor of it where one lies within 1e-3; its Rabi frequency is that of the tone times the square root of the
    factor. It also gives the saturation parameter s = 2 Omega^2 / (Gamma^2 + 4 D^2) at the detuning D from the shifted transition [Foot];
    the notes explain both columns.

[Steck] D. A. Steck, "Rubidium 87 D Line Data", revision 2.3.3. [Foot] C. J. Foot, Atomic Physics (Oxford University Press, 2005).

Frequencies are in MHz. A ground level's energy is measured from the light-free center of gravity of 5S1/2, an excited level's from that of
5P1/2, and a tone's frequency from the D1 line (the difference of the two centers of gravity), so a tone of frequency f drives g -> e at the
detuning Delta = f - (E_e - E_g).
"""
from dataclasses import dataclass, field
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.textpath
import matplotlib.ticker
import matplotlib.transforms
from matplotlib.lines import Line2D
from matplotlib.patches import FancyArrowPatch
from . import structure, style, constants as k

GAMMA_MHZ = k.D1["gamma_MHz"]
TWO_PHOTON_MHZ = 0.5               # two tones are marked as two-photon resonant within this detuning
HF_GAP = 0.25                      # the drawn gap of a cut hyperfine splitting, as a share of the excited span
OPTICAL_GAP_MIN = 0.25             # the drawn optical gap is at least this share of the drawn height
W_MAX_PT = 2.08                    # width of the strongest arrow, points
ARROW_ALPHA = 0.5                  # the opacity of the arrows
TAG_PT, TAG_GAP_PT = 9.0, 3.0      # the size of the tags, and their distance from the virtual level or the ground sublevel, points
TAG_ROW_GAP_PT = 2.5               # the space between two tags in one row, points
DASH_PT = (3.0, 2.0)               # the dash and the gap of a backward arrow, points, whatever its width
HALO_PT, HALO_ALPHA = 6.0, 0.3     # the shading of the ground sublevels of a dark state: its width in points and its opacity
ZOOM_SHARES = (0.70, 0.10)         # the shares of the height of the zoom column for 5P1/2 and for each ground hyperfine level
ZOOM_WINDOW_MHZ = 300.0            # the zoom of 5P1/2 draws the virtual levels within this distance of the sublevels
ZOOM_GAP_CM = 0.3                  # the space between the scheme with its labels and the zoom column, cm
POP_COLOR = style.MUTED            # the color of the populations next to the sublevels
LEVEL_PT, FREE_PT = 1.1, 0.6
HALF_WIDTH = 0.3                   # half the drawn length of a sublevel, in units of m
POL_NAME = {1: "σ⁺", 0: "π", -1: "σ⁻"}
RED = style.COLOR["interference sublevel"]
DARK_COLORS = (RED, style.COLOR["second dark state"])   # the color of each coherent Lambda system, in the order of the model's blocks


def dark_color(k):
    """the color of the coherent Lambda system k"""
    return DARK_COLORS[min(k, len(DARK_COLORS) - 1)]
BARE_STYLE = (0, (1.0, 1.5))


class SchemeError(AssertionError):
    pass


def _phantom(dr, m, y_tip):
    """whether a virtual level at the height y_tip, at the m of its excited sublevel, lies nearest to an excited hyperfine level that has no
    sublevel of that m, where a bar would read as a sublevel that does not exist (rule 1)"""
    exc = {}
    for l in dr.levels:
        if l.block == "excited":
            exc.setdefault(l.F, []).append(l)
    F = min(exc, key=lambda F_: abs(y_tip - float(np.mean([dr.y[l] for l in exc[F_]]))))
    return m not in {l.m for l in exc[F]}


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
    dark: int = -1      # the index of the coherent Lambda system the sublevel belongs to, or -1

    @property
    def interference(self):
        """an excited sublevel of a coherent Lambda system"""
        return self.block == "excited" and self.dark >= 0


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
    dipole: float = 0.0         # the dipole factor |<e|er_q|g>|^2 for the polarization of the tone, in units of |<J||er||J'>|^2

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
    phantoms: set = field(default_factory=set)       # (tone, excited level) whose virtual level has no bar: no sublevel of its m there
    outside: list = field(default_factory=list)
    cuts: list = field(default_factory=list)         # dict(y0, y1, size, kind, text)
    scale: tuple = None                              # (Line2D, Text, MHz)
    markers: list = field(default_factory=list)      # (kind, artist, delta, arrow indices)
    halos: dict = field(default_factory=dict)        # ground level of a dark state -> Line2D shading
    kets: dict = field(default_factory=dict)         # level of a coherent Lambda system -> Text ket
    populations: dict = None                         # (block, F, m) -> population, when given
    pop_label: str = "the population of each sublevel"   # what the populations are, as the legend states it
    pop_texts: dict = field(default_factory=dict)    # level -> Text of its population
    settings: dict = None                            # the settings of the modulators, when given: eom_MHz, beta, aom_MHz, R
    header: object = None                            # the Text of the settings above the scheme
    name_texts: list = field(default_factory=list)
    width_per_mhz: float = 0.0                       # the width of an arrow per MHz of its Rabi frequency, points
    path_rabi: dict = field(default_factory=dict)    # path -> the quadrature sum of the Rabi frequencies of its transitions, MHz
    path_halos: dict = field(default_factory=dict)   # path of a coherent Lambda system -> Line2D shading
    ground_tags: dict = field(default_factory=dict)  # ground sublevel -> the Texts of the tags of its arrows
    excited_offset: float = 0.0
    tags: dict = field(default_factory=dict)         # arrow index -> tag number
    tag_texts: dict = field(default_factory=dict)    # tag number -> Text
    panel_label: object = None
    table: dict = None                               # the table panel: axes, rows of Texts, notes
    zoom: dict = None                                # the zoom column: panels, lines, bars, texts
    sidebands: bool = True                           # the tones are bands of the electro-optic modulator
    blocks: list = field(default_factory=list)       # the coherent Lambda systems, as for levels()
    legend: object = None


def _ket(F, m, excited):
    return "|%d%s,%s⟩" % (F, "′" if excited else "", ("%+d" % m).replace("+0", "0").replace("-", "−"))


# the levels ------------------------------------------------------------------------------------------------------------------------------
def levels(B_G, depth_MHz, keep=None, blocks=()):
    """the sublevels of 5S1/2 ('ground') and 5P1/2 ('excited') at the field B and the ground-state depth U, from core.structure. keep, if given,
    is a set of ('ground' | 'excited', F, m) to draw; blocks lists the coherent Lambda systems, each a dict of its two ground sublevels
    'ground' (probe, control) and its excited sublevels 'excited', as (F, m), the clock system first"""
    def dark(block, F, m):
        return next((k for k, b in enumerate(blocks) if (F, m) in b[block]), -1)
    out = []
    for block, name in (("ground", "5S1/2"), ("excited", "5P1/2")):
        E = structure.eigenstates(name, B_G, depth_MHz)[0]
        E0 = structure.eigenstates(name, B_G, 0.0)[0]
        Eb = structure.eigenstates(name, 0.0, 0.0)[0]
        for i, (F, m) in enumerate(structure.STATES):
            if keep is None or (block, F, m) in keep:
                out.append(Level(block, F, m, float(E[i]), float(E0[i]), float(Eb[i]),
                                 clock=block == "ground" and (F, m) in structure.CLOCK_PAIR, dark=dark(block, F, m)))
    return out


def _amplitude(tone, g, e, A):
    """sum_q c_q <e|er_q|g> / <J||er||J'> for the polarization of the tone, from the eigenstates, A = structure.absorption(B, U)"""
    ig, ie = structure.STATES.index((g.F, g.m)), structure.STATES.index((e.F, e.m))
    return sum(c * A[q][ie, ig] for q, c in tone.pol.items())


def rabi(tone, g, e, A):
    """|Omega| / 2 pi (MHz) of the tone on g -> e from the dipoles of the eigenstates, A = structure.absorption(B, U)"""
    return abs(tone.rabi_reduced * _amplitude(tone, g, e, A))


def dipole(tone, g, e, A):
    """the dipole factor of the tone on g -> e: the line strength |<e|er_q|g>|^2 of the transition between the eigenstates for the
    polarization of the tone, in units of |<J=1/2||er||J'=1/2>|^2; without field it is the squared Clebsch-Gordan coefficient times the
    hyperfine factor of Steck's tables, and Omega = rabi_reduced * dipole^1/2"""
    return float(abs(_amplitude(tone, g, e, A)) ** 2)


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
                a = Arrow(it, g, e, om, t.freq - (e.E - g.E), (0, 0), (0, 0), dipole=dipole(t, g, e, A))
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
    """the label of a cut: a visual cut, and the full literature value of the interval it removes [Steck]: the D1 frequency and its vacuum
    wavelength, or the ground hyperfine splitting"""
    if c["kind"] == "optical":
        return "visual cut\n%.9f THz\n(%.9f nm)" % (k.D1["f_Hz"] / 1e12, k.D1["wavelength_nm"])
    return "visual cut\n%.12f GHz" % (k.GROUND_HFS_MHZ / 1e3)


def _signed(x, digits=1):
    x = 0.0 if round(x, digits) == 0 else x                  # no signed zero
    return ("%+.*f" % (digits, x)).replace("-", "−")


def _decomposition(a):
    """X(+S+Z=Y): the detuning from the shifted transition, its Stark and Zeeman shifts, and the detuning from the unshifted transition"""
    return "%s(%s%s=%s)" % (_signed(a.detuning), _signed(a.stark), _signed(a.zeeman), _signed(a.detuning + a.stark + a.zeeman))


def _transition_of(g, e):
    return "%s→%s" % (_ket(g.F, g.m, False), _ket(e.F, e.m, True))


def _transition(a):
    return _transition_of(a.g, a.e)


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


SUPERSCRIPT = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")
TABLE_HEADER = ["", "transition", "dipole", "Ω/2π", "D/2π", "s"]


def _sci(x):
    """a positive number below 0.1 as 5.2×10⁻³, with two significant figures"""
    e = int(np.floor(np.log10(x)))
    m = x / 10 ** e
    if round(m, 1) >= 10:
        m, e = m / 10, e + 1
    return "%.1f×10%s" % (m, str(e).translate(SUPERSCRIPT))


def _short(x):
    """a positive number in two significant figures: with two decimals from 0.1 on, otherwise as 5.2×10⁻³"""
    return "0" if x <= 0 else "%.2f" % x if x >= 0.0995 else _sci(x)


def _population_text(x):
    """a population, as the pages state one: two decimals from 0.01 on, otherwise as 5.5×10⁻⁶"""
    return "0" if x < 1e-12 else "%.2f" % x if x >= 0.00995 else _sci(x)


def _dipole_text(x):
    """a dipole factor: the simplest fraction p/q within 1e-3 of it, as 1/12, with q a divisor of 12, the denominators of the D1 line
    without field [Steck], so that no other value reads as a fraction; or else four decimals"""
    for q in (1, 2, 3, 4, 6, 12):
        p_ = int(round(x * q))
        if p_ > 0 and abs(p_ / q - x) < 1e-3:
            return "%d/%d" % (p_, q) if q > 1 else "%d" % p_
    return "%.4f" % x if x >= 1e-3 else _sci(x)


def _saturation(a):
    """the saturation parameter s = 2 Omega^2 / (Gamma^2 + 4 D^2) of a transition at its detuning D from the shifted transition [Foot]"""
    return 2 * a.rabi ** 2 / (GAMMA_MHZ ** 2 + 4 * a.detuning ** 2)


def _row(dr, i):
    """the table row of arrow i, under the row of its tone: label, transition, dipole factor, Omega/2pi (MHz), D/2pi (MHz) as X(+S+Z=Y),
    and the saturation parameter"""
    a = dr.arrows[i]
    return [_label(dr, i), _transition(a), _dipole_text(a.dipole), "%.2f" % a.rabi, _decomposition(a), _short(_saturation(a))]


def _row_outside(dr, j):
    """the table row of a transition driven beyond the drawn range, which has no arrow, under the row of its tone"""
    a = dr.outside[j]
    return ["", _transition(a), _dipole_text(a.dipole), "%.2f" % a.rabi, _decomposition(a), _short(_saturation(a))]


def _settings_text(st):
    """the settings of the modulators as the scheme states them above its drawing (rule 19)"""
    return ("electro-optic modulator: f$_{EOM}$ = %.1f MHz, index β = %.4f; acousto-optic shift f$_A$ = %s MHz in a double pass, at the drive "
            "frequency |f$_A$|/2 = %.1f MHz; back-reflection R = %.4f" % (st["eom_MHz"], st["beta"], _signed(st["aom_MHz"]),
                                                                        0.5 * abs(st["aom_MHz"]), st["R"]))


def _further_deltas(dr):
    """(index, ground sublevels, vertex, delta MHz) for each coherent Lambda system after the first: the two-photon detuning of the probe on
    its F = 1 sublevel and the control on its F = 2 sublevel, through its excited sublevel of F' = 2 (or its only one)"""
    names = [t.name for t in dr.tones]
    if "probe" not in names or "control" not in names:
        return []
    fp, fc = dr.tones[names.index("probe")].freq, dr.tones[names.index("control")].freq
    out = []
    for k_ in sorted({l.dark for l in dr.levels if l.dark > 0}):
        g = sorted((l for l in dr.levels if l.dark == k_ and l.block == "ground"), key=lambda l: l.F)
        e = max((l for l in dr.levels if l.dark == k_ and l.block == "excited"), key=lambda l: l.F)
        out.append((k_, g, e, (g[0].E + fp) - (g[1].E + fc)))
    return out


def _notes(dr):
    """the notes under the table: the two-photon detunings of the marked pairs, and the key of the detunings"""
    out = []
    for kind, mk, delta, idx in dr.markers:
        if kind == "two":
            out.append("δ/2π = %s kHz is the detuning of %s minus that of %s." % (_signed(delta * 1e3, 2), _label(dr, idx[0]),
                                                                                     _label(dr, idx[1])))
    for k_, g, e, delta in _further_deltas(dr):
        out.append("The dark state of %s and %s through %s lies δ/2π = %s MHz from two-photon resonance: the detuning of the probe on %s "
                   "minus that of the control on %s." % (_ket(g[0].F, g[0].m, False), _ket(g[1].F, g[1].m, False), _ket(e.F, e.m, True),
                                                         _signed(delta, 2), _transition_of(g[0], e), _transition_of(g[1], e)))
    out.append("Ω/2π and D/2π in MHz. The detuning D/2π of each tone is given as X(+S+Z=Y): the detuning X from the transition in the "
               "field and the trap light, the Stark shift S and the Zeeman shift Z of the transition, and the detuning Y from the transition "
               "without them. Each label gives the letter of the arrow and the excited hyperfine level F′ that it addresses.")
    out.append("Dipole: the line strength |⟨e|er_q|g⟩|² of the transition between the eigenstates, for the polarization of the tone, in "
               "units of |⟨J = 1/2‖er‖J′ = 1/2⟩|²; without field, the squared Clebsch–Gordan coefficient times the hyperfine factor of "
               "Steck's tables. It is written as a fraction of denominator 12 or of a divisor of 12 where one lies within 10⁻³ of it, and "
               "otherwise as a decimal number. The Rabi frequency of a tone on a transition is proportional to its square root. "
               "s = 2Ω²/(Γ² + 4X²): the saturation parameter of the transition at its detuning X (C. J. Foot, Atomic Physics, 2005).")
    return out


def draw(ax, lv, tones, B_G, depth_MHz, window_MHz=1500.0, max_gap_MHz=1500.0, scale_MHz=None, names=None, populations=None,
         settings=None, pop_label="the population of each sublevel"):
    """draw the scheme of the levels lv (from levels()) and the tones on ax, and return the Drawing, already checked. populations maps
    (block, F, m) to the population written next to each sublevel (rule 18), settings holds the settings of the modulators stated above
    the scheme (rule 19), and pop_label says in the legend what the populations are"""
    for t in tones:
        if t.name not in style.TONES:
            _refuse(8, "the tone %r is not a tone of the repository (core.style.TONES)" % t.name)
    if len({round(t.freq, 9) for t in tones}) < len(tones):
        _refuse(8, "two tones share one frequency")
    if len({(t.sideband, t.direction) for t in tones}) < len(tones):
        _refuse(8, "two tones share one sideband and one direction")
    _check_colors(tones)
    dr = Drawing(ax, list(lv), list(tones), B_G, depth_MHz)
    dr.populations, dr.settings, dr.pop_label = populations, settings, pop_label
    _check_levels(dr)
    inside, dr.outside = transitions(lv, tones, B_G, depth_MHz, window_MHz)
    if not inside:
        _refuse(4, "no transition lies within the window")
    y, dr.excited_offset, cuts = _layout(lv, [a.g.E + tones[a.tone].freq for a in inside], max_gap_MHz)
    dr.y = y
    # rules 1, 2, 13, 14: each level twice, the hyperfine levels dotted, the dark states shaded, the excited sublevels of the Lambda systems
    # in vermilion
    for blk, F in sorted({(l.block, l.F) for l in lv}):
        ls = [l for l in lv if l.block == blk and l.F == F]
        yb = y[ls[0]] - ls[0].E + ls[0].E_bare
        dr.bare[(blk, F)], = ax.plot([min(l.m for l in ls) - 0.45, max(l.m for l in ls) + 0.45], [yb, yb], color=style.LIGHT, lw=0.6,
                                     ls=BARE_STYLE, zorder=1)
    for l in lv:
        gray, = ax.plot([l.m - HALF_WIDTH, l.m + HALF_WIDTH], [l.E_free - l.E + y[l]] * 2, color=style.LIGHT, lw=FREE_PT,
                        solid_capstyle="butt", zorder=2)
        solid, = ax.plot([l.m - HALF_WIDTH, l.m + HALF_WIDTH], [y[l]] * 2, color=dark_color(l.dark) if l.interference else style.INK, lw=LEVEL_PT,
                         solid_capstyle="butt", zorder=3)
        dr.lines[l] = (solid, gray)
        if l.dark >= 0 and l.block == "ground":
            dr.halos[l], = ax.plot([l.m - HALF_WIDTH, l.m + HALF_WIDTH], [y[l]] * 2, color=dark_color(l.dark), lw=HALO_PT, alpha=HALO_ALPHA,
                                   solid_capstyle="round", zorder=1.5)
        if l.dark >= 0:
            dr.kets[l] = ax.text(l.m, y[l], _ket(l.F, l.m, l.block == "excited"), color=dark_color(l.dark), fontsize=style.TEXT_MIN_PT, ha="center",
                                 va="top", zorder=6)
    # rules 4, 5, 8, 9, 10, 13: one arrow per path, a tone from a ground sublevel to the virtual level above the excited sublevels of one m,
    # shared by its transitions to F' = 1 and F' = 2; its width is proportional to the quadrature sum of their Rabi frequencies
    paths = {}
    for a in inside:
        t = tones[a.tone]
        a.start = (float(a.g.m), y[a.g])
        a.tip = (float(a.e.m), a.g.E + t.freq + dr.excited_offset)
        paths.setdefault(_path(a), []).append(a)
    dr.path_rabi = {key: float(np.sqrt(sum(a.rabi ** 2 for a in v))) for key, v in paths.items()}
    om_max = max(dr.path_rabi.values())
    dr.width_per_mhz = W_MAX_PT / om_max
    for key, v in paths.items():
        t = tones[key[0]]
        lw = arrow_width(dr, dr.path_rabi[key])
        patch = FancyArrowPatch(v[0].start, v[0].tip, arrowstyle="-|>", mutation_scale=6, lw=lw, linestyle="-" if t.direction > 0 else
                                dashes(lw), color=t.color, alpha=ARROW_ALPHA, shrinkA=0, shrinkB=0, zorder=5 - dr.path_rabi[key] / om_max)
        ax.add_patch(patch)
        for a in v:
            a.patch = patch
        if any(_coherent(a, tones) for a in v):
            dr.path_halos[key], = ax.plot([v[0].start[0], v[0].tip[0]], [v[0].start[1], v[0].tip[1]], color=dark_color(v[0].g.dark), lw=HALO_PT,
                                          alpha=HALO_ALPHA, solid_capstyle="round", zorder=1.6)
        for a in v:
            if (a.tone, a.e) in dr.bars or (a.tone, a.e) in dr.phantoms:
                continue
            if _phantom(dr, a.e.m, a.tip[1]):                   # rule 1: no bar where it would read as a sublevel that does not exist
                dr.phantoms.add((a.tone, a.e))
                continue
            dr.bars[(a.tone, a.e)], = ax.plot([a.tip[0] - 0.22, a.tip[0] + 0.22], [a.tip[1]] * 2, color=t.color, lw=0.9,
                                              ls=(0, (2.0, 1.2)), zorder=4)
    dr.arrows = inside
    # rule 3: the cuts and the scale bar, in the column of the level names at the right, and the cut marks between it and the sublevels
    ex = [y[l] for l in lv if l.block == "excited"]
    x_name = max(l.m for l in lv) + HALF_WIDTH + 0.3
    for c in cuts:
        mid, h = 0.5 * (c["y0"] + c["y1"]), c["y1"] - c["y0"]
        for dy in (-0.06, 0.06):
            ax.plot([x_name - 0.25, x_name - 0.05], [mid + (dy - 0.03) * h, mid + (dy + 0.03) * h], color=style.MUTED, lw=0.8)
        c["text"] = ax.text(x_name, mid, _cut_text(c), fontsize=style.TEXT_MIN_PT, color=style.MUTED, ha="left", va="center")
    dr.cuts = cuts
    top = max(ex + [a.tip[1] for a in inside])
    if scale_MHz is None:
        span = top - min(ex)
        scale_MHz = float(min((v for v in (10, 20, 50, 100, 200, 500) if v >= 0.15 * max(span, 50)), default=500))
    # the bar in the widest interval of the excited block free of level names
    names_y = sorted({float(np.mean([y[l] for l in lv if l.block == "excited" and l.F == F])) for F in {l.F for l in lv if l.block == "excited"}})
    edges = [min(ex) - 0.5 * scale_MHz] + names_y + [top]
    lo, hi = max(zip(edges, edges[1:]), key=lambda p: p[1] - p[0])
    y0 = 0.5 * (lo + hi) - 0.5 * scale_MHz
    bar, = ax.plot([x_name + 0.1, x_name + 0.1], [y0, y0 + scale_MHz], color=style.INK, lw=1.4, solid_capstyle="butt")
    bar_text = ax.text(x_name + 0.3, y0 + scale_MHz / 2, "%g MHz" % scale_MHz, fontsize=style.TEXT_MIN_PT, ha="left", va="center")
    dr.scale = (bar, bar_text, scale_MHz)
    # level names, in one column at the right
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
    ax.set_xlim(min(ms) - 0.7, max(ms) + 1.8)
    if settings is None:
        dr.panel_label = ax.text(min(ms) - 0.7, hi + 0.06 * (hi - lo), "(a)", fontsize=style.TEXT_MIN_PT + 1, fontweight="bold", ha="left",
                                 va="top", gid="panel")
    else:
        _place_header(dr, min(ms) - 0.7)                     # rule 19: the settings above the scheme, on the line of the panel label
    # rule 6: the tags at the virtual levels and under the ground sublevels, then the kets and the populations
    _place_tags(dr)
    if populations is not None:
        _place_populations(dr)
    check(dr)
    return dr


def _check_colors(tones):
    """rule 8: one color per tone, from the Okabe-Ito palette, none of them that of a dark state"""
    colors = [t.color.lower() for t in tones]
    if len(set(colors)) < len(colors):
        _refuse(8, "two tones share one color")
    if any(c in [d.lower() for d in DARK_COLORS] for c in colors) or any(c not in [v.lower() for v in style.OKABE_ITO.values()]
                                                                        for c in colors):
        _refuse(8, "a tone has the color of a dark state, or one outside the palette")


def _place_header(dr, x):
    """rule 19: the settings of the modulators above the scheme, wrapped to its width, with the panel label (a) on their first line"""
    import textwrap
    ax, fig = dr.ax, dr.ax.figure
    tr = matplotlib.transforms.blended_transform_factory(ax.transData, ax.transAxes)
    dr.panel_label = ax.text(x, 1.0, "(a)", transform=tr, fontsize=style.TEXT_MIN_PT + 1, fontweight="bold", ha="left", va="top", gid="panel")
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    lab, box = dr.panel_label.get_window_extent(r), ax.get_window_extent(r)
    to_axes = ax.transAxes.inverted()
    x0, y0 = to_axes.transform((lab.x1 + 4 * fig.dpi / 72, box.y1 + 3 * fig.dpi / 72))
    text, width = _settings_text(dr.settings), 140
    dr.header = ax.text(x0, y0, text, transform=ax.transAxes, fontsize=style.TEXT_MIN_PT, ha="left", va="bottom")
    while width > 30:
        dr.header.set_text("\n".join(textwrap.wrap(text, width, break_long_words=False, break_on_hyphens=False)))
        if dr.header.get_window_extent(r).x1 <= box.x1:
            break
        width -= 4
    top = dr.header.get_window_extent(r).y1
    dr.panel_label.set_position((x, to_axes.transform((0, top))[1]))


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


def _px(ax):
    """pixels per point of the figure of ax"""
    return ax.figure.dpi / 72


def _row_height(ax):
    """the height of a row of tags, pixels"""
    return 1.2 * TAG_PT * _px(ax)


def _first(dr):
    """{tag: the first arrow carrying it}"""
    out = {}
    for i, a in enumerate(dr.arrows):
        out.setdefault(dr.tags[i], a)
    return out


def _tag_rows(dr):
    """the tags of the virtual levels in rows: at one m, the virtual levels closer to the next than a row of tags share a row (rule 6),
    whose tags are ordered by the m of their ground sublevels, so that each stands on the side its arrow comes from"""
    first = _first(dr)
    h = _row_height(dr.ax)
    by_x = {}
    for tag, a in first.items():
        by_x.setdefault(a.tip[0], []).append(tag)
    rows = []
    for x, tags in sorted(by_x.items()):
        tags.sort(key=lambda t: first[t].tip[1])
        row = [tags[0]]
        for t in tags[1:]:
            if dr.ax.transData.transform(first[t].tip)[1] - dr.ax.transData.transform(first[row[-1]].tip)[1] < h:
                row.append(t)
            else:
                rows.append(row)
                row = [t]
        rows.append(row)
    return [sorted(row, key=lambda t: (first[t].g.m, first[t].tone, t)) for row in rows]


def _ground_order(dr, l):
    """the tags of the arrows that leave the ground sublevel l, in the order of the m of the excited sublevels they reach (rule 6)"""
    first = _first(dr)
    return sorted({dr.tags[i] for i, a in enumerate(dr.arrows) if a.g == l}, key=lambda t: (first[t].e.m, len(t), t))


def _set_row(texts, x, y, ha, va, ax, r):
    """the texts side by side in one row, anchored at the display point (x, y) by ha and va; returns the box of the row"""
    gap = TAG_ROW_GAP_PT * _px(ax)
    widths = [t.get_window_extent(r).width for t in texts]
    x0 = x - {"left": 0.0, "center": 0.5, "right": 1.0}[ha] * (sum(widths) + gap * (len(texts) - 1))
    to_data = ax.transData.inverted()
    for t, w in zip(texts, widths):
        t.set_ha("left")
        t.set_va(va)
        t.set_position(tuple(to_data.transform((x0, y))))
        x0 += w + gap
    return matplotlib.transforms.Bbox.union([t.get_window_extent(r) for t in texts])


def _sampled(ax, p0, p1, width_pt):
    """a segment from p0 to p1 (data) sampled in display coordinates, with its half width in pixels"""
    t = np.linspace(0.0, 1.0, 400)[:, None]
    a, b = ax.transData.transform(p0), ax.transData.transform(p1)
    return a + t * (b - a), 0.5 * width_pt * _px(ax) + 0.5


def _arrow_points(dr):
    """the arrows of the scheme, with the shading of the dark states, sampled in display coordinates"""
    out, seen = [], set()
    for a in dr.arrows:
        if _path(a) not in seen:
            seen.add(_path(a))
            out.append(_sampled(dr.ax, a.start, a.tip, HALO_PT if _path(a) in dr.path_halos else a.patch.get_linewidth()))
    return out


def _crossing(box, segments):
    """the cost of the arrows that cross a box: 0.2 plus the half width in pixels of each"""
    cost = 0.0
    for pts, half in segments:
        if np.any((pts[:, 0] > box.x0 - half) & (pts[:, 0] < box.x1 + half) & (pts[:, 1] > box.y0 - half) & (pts[:, 1] < box.y1 + half)):
            cost += 0.2 + half
    return cost


def _line_box(ax, line):
    """the display box of a straight line, with its width"""
    xy = ax.transData.transform(np.column_stack(line.get_data()))
    hw = 0.5 * line.get_linewidth() * _px(ax) + 0.5
    return matplotlib.transforms.Bbox([[xy[:, 0].min() - hw, xy[:, 1].min() - hw], [xy[:, 0].max() + hw, xy[:, 1].max() + hw]])


def _obstacles(dr, skip=()):
    """[(box, cost)]: the lines of the sublevels, which a text must not cover, and the virtual levels other than those of the tags skip"""
    out = [(_line_box(dr.ax, line), 5.0) for l in dr.levels for line in dr.lines[l]]
    first = _first(dr)
    for tag, a in first.items():
        if tag not in skip and (a.tone, a.e) in dr.bars:
            out.append((_line_box(dr.ax, dr.bars[(a.tone, a.e)]), 2.0))
    return out


def _texts_placed(dr, r, kets=True):
    """the boxes of the texts of the scheme placed so far: those of fixed place, the tags under the ground sublevels, the kets (unless
    kets is false, before they are placed) and the populations"""
    texts = dr.name_texts + [c["text"] for c in dr.cuts] + [dr.scale[1], dr.panel_label] + ([dr.header] if dr.header else []) + \
        [t for row in dr.ground_tags.values() for t in row] + (list(dr.kets.values()) if kets else []) + list(dr.pop_texts.values())
    return [t.get_window_extent(r) for t in texts]


def _best(place, candidates, placed, segments, obstacles):
    """the first of the candidates that overlaps no placed text and crosses no arrow and no line, or else the free one of least cost.
    place(candidate) puts the text there and returns its box; returns the box of the choice, or None when every candidate overlaps a text"""
    best = None
    for c in candidates:
        b = place(c)
        if any(style._overlap(b.padded(1.0), o) > 0 for o in placed):
            continue
        cost = _crossing(b, segments) + sum(w for o, w in obstacles if style._overlap(b, o) > 0)
        if best is None or cost < best[0] - 1e-9:
            best = (cost, c)
        if cost == 0.0:
            break
    return None if best is None else place(best[1])


def _row_candidates(x, y, g, h):
    """the anchors of a row of tags for a virtual level at the display point (x, y): above it, then below or beside it, then further
    away, g from the level and in steps of the row height h"""
    out = [(x, y + g, "center", "bottom"), (x + g, y - g, "left", "top"), (x - g, y - g, "right", "top"), (x, y - g, "center", "top"),
           (x + g, y + g, "left", "bottom"), (x - g, y + g, "right", "bottom")]
    for k_ in (1, 2, 3):
        out += [(x, y + g + k_ * h, "center", "bottom"), (x + g, y - g - k_ * h, "left", "top"), (x - g, y - g - k_ * h, "right", "top")]
    return out


def _place_tags(dr):
    """the tags of the arrows that leave each ground sublevel in a row under it, in the colors of their tones; then the tags of the virtual
    levels, in rows (_tag_rows), each above its virtual level when nothing is there, and otherwise below or beside it, off the arrows"""
    _assign_tags(dr)
    ax, fig = dr.ax, dr.ax.figure
    first = _first(dr)
    for tag, a in first.items():
        dr.tag_texts[tag] = ax.text(a.tip[0], a.tip[1], tag, color=dr.tones[a.tone].color, fontsize=TAG_PT, fontweight="bold", zorder=8)
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    g = TAG_GAP_PT * _px(ax)
    for l in [l for l in dr.levels if l.block == "ground"]:
        mine = _ground_order(dr, l)
        if mine:
            row = [ax.text(0, 0, t, color=dr.tones[first[t].tone].color, fontsize=TAG_PT, fontweight="bold", zorder=8) for t in mine]
            cx, cy = ax.transData.transform((l.m, dr.y[l]))
            _set_row(row, cx, cy - g, "center", "top", ax, r)
            dr.ground_tags[l] = row
    placed, segments = _texts_placed(dr, r, kets=False), _arrow_points(dr)
    for row in sorted(_tag_rows(dr), key=lambda row: first[row[0]].tip[1]):
        texts = [dr.tag_texts[t] for t in row]
        x, y = ax.transData.transform(first[row[0]].tip)
        box = _best(lambda c: _set_row(texts, *c, ax, r), _row_candidates(x, y, g, _row_height(ax)), placed, segments,
                    _obstacles(dr, skip=row))
        if box is None:
            _refuse(6, "no free place for the tags %s" % ", ".join(row))
        placed.append(box)
    fig.canvas.draw()
    _place_kets(dr)


def table(fig, dr, rect):
    """the table of the arrows in the axes rect (figure fraction), grouped under the rows of their tones, with its notes; refused if it is
    wider than rect"""
    import textwrap
    ax = fig.add_axes(rect)
    ax.set_gid("decoration")
    ax.axis("off")
    ncol = len(TABLE_HEADER)
    kw = dict(fontsize=style.TEXT_MIN_PT, transform=ax.transAxes, va="top")
    cells, groups, outside, body = {}, [], {}, []
    heads = [ax.text(0, 1, h, ha="left", fontweight="bold", **kw) for h in TABLE_HEADER]

    def group(it, beyond=False):
        t = dr.tones[it]
        g = ax.text(0, 1, _legend_entry(dr, t), ha="left", color=t.color, fontweight="bold", **kw)
        groups.append((it, beyond, g))
        body.append([g])
    for it in range(len(dr.tones)):
        mine = sorted((i for i in range(len(dr.arrows)) if dr.arrows[i].tone == it), key=lambda i: (len(dr.tags[i]), dr.tags[i],
                                                                                                    dr.arrows[i].e.F))
        if mine:
            group(it)
        for i in mine:
            cells[i] = [ax.text(0, 1, c, ha="left", color=dr.tones[it].color if k_ == 0 else style.INK,
                                fontweight="bold" if k_ == 0 else "normal", **kw) for k_, c in enumerate(_row(dr, i))]
            body.append(cells[i])
    if dr.outside:
        body.append([ax.text(0, 1, "beyond the drawn range", ha="left", style="italic", **kw)])
        for it in range(len(dr.tones)):
            mine = [j for j in range(len(dr.outside)) if dr.outside[j].tone == it]
            if mine:
                group(it, beyond=True)
            for j in mine:
                outside[j] = [ax.text(0, 1, c, ha="left", color=style.INK, **kw) for c in _row_outside(dr, j)]
                body.append(outside[j])
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    box = ax.get_window_extent(r)
    rows = [row for row in body if len(row) == ncol] + [heads]
    widths = [max(row[c].get_window_extent(r).width for row in rows) for c in range(ncol)]
    height = heads[1].get_window_extent(r).height * 1.3
    gap = 6.0
    if sum(widths) + (ncol - 1) * gap > box.width:
        _refuse(6, "the table is wider than its place")
    for k_, row in enumerate([heads] + body):
        x = box.x0 + (12.0 if len(row) == 1 else 0.0)
        for c, t in enumerate(row):
            t.set_position(((x - box.x0) / box.width, 1 - k_ * height / box.height))
            x += widths[c] + gap
    y_notes = 1 - (len(body) + 1) * height / box.height - 0.2 * height / box.height
    notes = []
    for n in _notes(dr):                    # each note wrapped at the most characters that fit the width
        width_chars = max(20, int(box.width / (0.45 * style.TEXT_MIN_PT * fig.dpi / 72)))
        t = ax.text(0, y_notes, "\n".join(textwrap.wrap(n, width_chars, break_on_hyphens=False)), ha="left", color=style.INK, **kw)
        while t.get_window_extent(r).x1 > box.x1 and width_chars > 20:
            width_chars -= 2
            t.set_text("\n".join(textwrap.wrap(n, width_chars, break_on_hyphens=False)))
        notes.append(t)
    fig.canvas.draw()
    for k_ in range(1, len(notes)):
        prev = notes[k_ - 1].get_window_extent(r)
        notes[k_].set_position((0, (prev.y0 - 2 - box.y0) / box.height))
    fig.canvas.draw()
    for n in notes:
        if n.get_window_extent(r).x1 > box.x1 + 1:
            _refuse(6, "a note of the table is wider than its place")
    dr.table = dict(ax=ax, heads=heads, cells=cells, outside=outside, notes=notes, groups=groups, body=body)
    return ax


def _place_kets(dr):
    """the kets of the sublevels of the coherent Lambda systems next to their lines: an excited one above its line, and a ground one under
    the row of its tags, where nothing is; otherwise beside or on the other side of the line (rule 14)"""
    ax = dr.ax
    r = ax.figure.canvas.get_renderer()
    to_data = ax.transData.inverted()
    segments, obstacles = _arrow_points(dr), _obstacles(dr)
    kets, dr.kets = dr.kets, {}
    placed = _texts_placed(dr, r) + [t.get_window_extent(r) for t in dr.tag_texts.values()]
    for l, txt in kets.items():
        cx, cy = ax.transData.transform((l.m, dr.y[l]))
        half = ax.transData.transform((l.m + HALF_WIDTH, dr.y[l]))[0] - cx
        below = min([t.get_window_extent(r).y0 for t in dr.ground_tags.get(l, [])] + [cy - 4]) - 1
        if l.block == "excited":
            candidates = [(cx, cy + 4, "center", "bottom"), (cx + half + 2, cy + 3, "left", "bottom"), (cx - half - 2, cy + 3, "right", "bottom"),
                          (cx, cy - 6, "center", "top"), (cx + half + 2, cy - 3, "left", "top"), (cx - half - 2, cy - 3, "right", "top"),
                          (cx + half + 3, cy, "left", "center"), (cx - half - 3, cy, "right", "center"), (cx, cy - 13, "center", "top")]
        else:
            candidates = [(cx, below, "center", "top"), (cx + half + 2, cy - 3, "left", "top"), (cx - half - 2, cy - 3, "right", "top"),
                          (cx + half + 3, cy, "left", "center"), (cx - half - 3, cy, "right", "center"), (cx, cy + 4, "center", "bottom"),
                          (cx, cy - 13, "center", "top"), (cx + half + 2, cy + 3, "left", "bottom"), (cx - half - 2, cy + 3, "right", "bottom")]

        def place(c, txt=txt):
            x, y, ha, va = c
            txt.set_ha(ha)
            txt.set_va(va)
            txt.set_position(tuple(to_data.transform((x, y))))
            return txt.get_window_extent(r)
        box = _best(place, candidates, placed, segments, obstacles)
        if box is None:
            _refuse(6, "no free place for the ket %s" % txt.get_text())
        dr.kets[l] = txt
        placed.append(box)


def _place_populations(dr):
    """rule 18: the population of every sublevel in small gray figures next to its line, beside the arrows that leave or reach its center,
    off the arrows, the lines and the texts"""
    ax = dr.ax
    r = ax.figure.canvas.get_renderer()
    to_data = ax.transData.inverted()
    segments, obstacles = _arrow_points(dr), _obstacles(dr)
    placed = _texts_placed(dr, r) + [t.get_window_extent(r) for t in dr.tag_texts.values()]
    off = 0.5 * HALO_PT * _px(ax) + 2.0                 # from the center of the line, beside the arrows and their shading
    for l in sorted(dr.levels, key=lambda l: (l.block != "ground", l.F, l.m)):
        key = (l.block, l.F, l.m)
        if key not in dr.populations:
            _refuse(18, "the population of %s is not given" % _ket(l.F, l.m, l.block == "excited"))
        txt = ax.text(0, 0, _population_text(dr.populations[key]), fontsize=style.TEXT_MIN_PT, color=POP_COLOR, zorder=6)
        boxes = [_line_box(ax, line) for line in dr.lines[l]]
        cx = ax.transData.transform((l.m, dr.y[l]))[0]
        half = ax.transData.transform((l.m + HALF_WIDTH, dr.y[l]))[0] - cx
        # clear of the sublevel, of its light-free line and of the dotted hyperfine level when that runs next to them
        dotted = _line_box(ax, dr.bare[(l.block, l.F)])
        if abs(0.5 * (dotted.y0 + dotted.y1) - 0.5 * (boxes[0].y0 + boxes[0].y1)) < 10.0:
            boxes.append(dotted)
        up, down, cy = max(b.y1 for b in boxes) + 0.5, min(b.y0 for b in boxes) - 0.5, 0.5 * (boxes[0].y0 + boxes[0].y1)
        if l.block == "ground":
            candidates = [(cx + off, up, "left", "bottom"), (cx - off, up, "right", "bottom")]
            if l in dr.ground_tags:
                tb = matplotlib.transforms.Bbox.union([t.get_window_extent(r) for t in dr.ground_tags[l]])
                candidates += [(tb.x1 + 3, down, "left", "top"), (tb.x0 - 3, down, "right", "top"), (cx, tb.y0 - 1, "center", "top")]
        else:
            candidates = [(cx + off, down, "left", "top"), (cx + off, up, "left", "bottom"), (cx - off, down, "right", "top"),
                          (cx - off, up, "right", "bottom")]
        candidates += [(cx + half + 2, cy, "left", "center"), (cx - half - 2, cy, "right", "center"), (cx + off, down - 9, "left", "top"),
                       (cx - off, down - 9, "right", "top")]

        def place(c, txt=txt):
            x, y, ha, va = c
            txt.set_ha(ha)
            txt.set_va(va)
            txt.set_position(tuple(to_data.transform((x, y))))
            return txt.get_window_extent(r)
        box = _best(place, candidates, placed, segments, obstacles)
        if box is None:
            _refuse(18, "no free place for the population of %s" % _ket(l.F, l.m, l.block == "excited"))
        dr.pop_texts[l] = txt
        placed.append(box)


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
        if (a.tone, a.e) in dr.phantoms and vb is None and _phantom(dr, a.e.m, y1):
            continue                                          # rule 1: the virtual level would read as a sublevel that does not exist
        if vb is None or abs(np.mean(vb.get_xdata()) - a.e.m) > 1e-12 or abs(vb.get_ydata()[0] - y1) > 1e-9:
            _refuse(5, "the virtual level of an arrow is not marked at its tip")
        if _phantom(dr, a.e.m, y1):
            _refuse(1, "a virtual level is marked where the excited hyperfine level nearest to it has no sublevel of its m")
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
    fig = dr.ax.figure
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    for l in [l for l in dr.levels if l.block == "ground"]:
        row = dr.ground_tags.get(l, [])
        if [t.get_text() for t in row] != _ground_order(dr, l) or \
                any(t.get_window_extent(r).y1 > dr.ax.transData.transform((l.m, dr.y[l]))[1] for t in row):
            _refuse(6, "the tags of the arrows of a ground sublevel are not written under it")
        if row and not _in_row([t.get_window_extent(r) for t in row]):
            _refuse(6, "the tags under a ground sublevel are not side by side in one row, in the order of the excited sublevels they reach")
    first = _first(dr)
    for row in _tag_rows(dr):
        boxes = [dr.tag_texts[t].get_window_extent(r) for t in row]
        if not _in_row(boxes):
            _refuse(6, "the tags of coinciding virtual levels are not side by side in one row, in the order of their ground sublevels")
        box = matplotlib.transforms.Bbox.union(boxes)
        x, y = dr.ax.transData.transform(first[row[0]].tip)
        if np.hypot(max(box.x0 - x, x - box.x1, 0.0), max(box.y0 - y, y - box.y1, 0.0)) > 80.0:
            _refuse(6, "the tags %s are far from their virtual level" % ", ".join(row))
    for a in dr.arrows:
        bare = dr.tones[a.tone].freq - (a.e.E_bare - a.g.E_bare)
        if abs(a.detuning + a.stark + a.zeeman - bare) > 1e-9:
            _refuse(6, "the Stark and Zeeman shifts of an arrow do not add up to the unshifted detuning")
    # rules 18 and 19, before the overlaps of rule 6: the populations, when given, in small gray figures next to every sublevel
    if dr.populations is None and dr.pop_texts:
        _refuse(18, "populations are written that were not given")
    for l in (dr.levels if dr.populations is not None else []):
        txt, key = dr.pop_texts.get(l), (l.block, l.F, l.m)
        if txt is None or key not in dr.populations or txt.get_text() != _population_text(dr.populations[key]) or \
                matplotlib.colors.to_hex(txt.get_color()) != matplotlib.colors.to_hex(POP_COLOR) or txt.get_fontsize() > style.TEXT_MIN_PT + 1e-9:
            _refuse(18, "the population of %s is not written next to it in small gray figures" % _ket(l.F, l.m, l.block == "excited"))
        b = txt.get_window_extent(r)
        x, y = dr.ax.transData.transform((l.m, dr.y[l]))
        if np.hypot(max(b.x0 - x, x - b.x1, 0.0), max(b.y0 - y, y - b.y1, 0.0)) > 45.0:
            _refuse(18, "the population of %s is far from its sublevel" % _ket(l.F, l.m, l.block == "excited"))
    # rule 19: the settings of the modulators, when given, above the scheme
    if (dr.settings is None) != (dr.header is None):
        _refuse(19, "the settings of the modulators are not stated above the scheme, or are stated without being given")
    if dr.settings is not None and (not _same(dr.header.get_text(), _settings_text(dr.settings)) or
                                    dr.header.get_window_extent(r).y0 < dr.ax.get_window_extent(r).y1):
        _refuse(19, "the text above the scheme is not the settings of the modulators")
    # rule 6: no two texts overlap
    texts = list(dr.tag_texts.values()) + dr.name_texts + [c["text"] for c in dr.cuts] + [dr.scale[1]] + \
        list(dr.kets.values()) + [dr.panel_label] + [t for row in dr.ground_tags.values() for t in row] + list(dr.pop_texts.values()) + \
        ([dr.header] if dr.header is not None else [])
    boxes = [t.get_window_extent(r) for t in texts]
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            if style._overlap(boxes[i], boxes[j]) > 1.0:
                _refuse(6, "the texts %r and %r overlap" % (texts[i].get_text(), texts[j].get_text()))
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
    _check_colors(dr.tones)
    for a in dr.arrows:
        t = dr.tones[a.tone]
        if style.TONES[t.name] != (t.sideband, t.direction):
            _refuse(8, "the tone %r does not have its sideband and direction" % t.name)
        if matplotlib.colors.to_hex(a.patch.get_edgecolor()) != t.color.lower() or ((a.tone, a.e) in dr.bars and
                matplotlib.colors.to_hex(dr.bars[(a.tone, a.e)].get_color()) != t.color.lower()):
            _refuse(8, "an arrow does not have the color of its tone")
    # rules 9 and 10
    shared = {}
    for a in dr.arrows:
        shared.setdefault(_path(a), set()).add(id(a.patch))
    if any(len(v) != 1 for v in shared.values()) or len({next(iter(v)) for v in shared.values()}) != len(shared):
        _refuse(4, "the transitions of one path are not drawn as one arrow, or two paths share one")
    for a in dr.arrows:
        om = np.sqrt(sum(b.rabi ** 2 for b in dr.arrows if _path(b) == _path(a)))
        if abs(a.patch.get_linewidth() - dr.width_per_mhz * om) > 1e-9 * a.patch.get_linewidth() or \
                abs(max(dr.path_rabi.values()) * dr.width_per_mhz - W_MAX_PT) > 1e-9:
            _refuse(9, "an arrow width is not proportional to the Rabi frequency of its path")
    for a in dr.arrows:
        ls = a.patch.get_linestyle()
        if (ls in ("-", "solid")) != (dr.tones[a.tone].direction > 0):
            _refuse(10, "an arrow's line style does not match its direction")
        if ls not in ("-", "solid") and (not isinstance(ls, tuple) or
                                         np.max(np.abs(np.array(ls[1]) * a.patch.get_linewidth() - np.array(DASH_PT))) > 1e-9):
            _refuse(10, "the dashes of a backward arrow do not have their length in points")
    # rule 13: the ground sublevels of each coherent Lambda system shaded, every sublevel drawn with one width, the kets in vermilion
    for l in dr.levels:
        if abs(dr.lines[l][0].get_linewidth() - LEVEL_PT) > 1e-9:
            _refuse(13, "a sublevel is not drawn with the common width")
        if l.dark >= 0 and l.block == "ground":
            halo = dr.halos.get(l)
            if halo is None or matplotlib.colors.to_hex(halo.get_color()) != dark_color(l.dark).lower() or abs(halo.get_ydata()[0] - dr.y[l]) > 1e-9 \
                    or not 0 < (halo.get_alpha() or 1.0) < 1:
                _refuse(13, "a ground sublevel of a dark state is not shaded")
        elif l in dr.halos:
            _refuse(13, "a sublevel outside the dark states is shaded")
        if l.dark >= 0 and (l not in dr.kets or dr.kets[l].get_text() != _ket(l.F, l.m, l.block == "excited") or
                            matplotlib.colors.to_hex(dr.kets[l].get_color()) != dark_color(l.dark).lower()):
            _refuse(13, "a sublevel of a dark state has no ket in the color of its Lambda system")
    coherent = {_path(a) for a in dr.arrows if _coherent(a, dr.tones)}
    if set(dr.path_halos) != coherent or any(matplotlib.colors.to_hex(h.get_color()) not in [c.lower() for c in DARK_COLORS] or
                                             abs(h.get_ydata()[-1] - next(a.tip[1] for a in dr.arrows if _path(a) == key)) > 1e-9
                                             for key, h in dr.path_halos.items()):
        _refuse(13, "the arrows of the Lambda systems are not shaded, or another arrow is")
    for k_ in {l.dark for l in dr.levels if l.dark >= 0}:
        if sorted(l.F for l in dr.levels if l.dark == k_ and l.block == "ground") != [1, 2]:
            _refuse(13, "a dark state does not have one ground sublevel in each hyperfine level")
    # rule 14: the excited sublevels of the Lambda systems in vermilion; the first system's vertex a marked two-photon resonance, the
    # two-photon detunings of the others in the notes
    for l in dr.levels:
        red = matplotlib.colors.to_hex(dr.lines[l][0].get_color()) == dark_color(l.dark).lower() and l.dark >= 0
        if red != l.interference:
            _refuse(14, "an excited sublevel is in the color of a Lambda system without belonging to it, or the reverse")
        if l.interference and l.dark == 0 and l.F == max(o.F for o in dr.levels if o.interference and o.dark == 0) and l not in vertices:
            _refuse(14, "the vertex of the first Lambda system is not a marked two-photon resonance")
    # rule 20: the dipole factor of every transition is that of the eigenstates, and its Rabi frequency the tone's times its square root
    A = structure.absorption(dr.B_G, dr.depth_MHz)
    for a in dr.arrows + dr.outside:
        t = dr.tones[a.tone]
        d = dipole(t, a.g, a.e, A)
        if abs(a.dipole - d) > 1e-9 * d or abs(a.rabi - abs(t.rabi_reduced) * np.sqrt(a.dipole)) > 1e-9 * a.rabi:
            _refuse(20, "the dipole factor of %s is not that of the eigenstates, or its Rabi frequency not that of the tone times its square "
                    "root" % _transition(a))
    if with_legend:
        if dr.legend is None:
            _refuse(11, "the scheme has no legend")
        texts = [t.get_text() for t in dr.legend.get_texts()]
        for t in dr.tones:
            if not any(_same(_legend_entry(dr, t), x) for x in texts):
                _refuse(11, "the legend does not name the tone %r with its direction, polarization and Omega" % t.name)
        if not any(_same(x, _width_label(dr)) for x in texts):
            _refuse(9, "the legend does not show sample widths")
        for label in _conventions(dr):
            if not any(_same(x, label) for x in texts):
                _refuse(11, "the legend does not state the convention %r" % label)
        dark = _dark_labels(dr)
        if any(not any(_same(x, d) for x in texts) for d in dark):
            _refuse(13, "the legend does not name a dark state")
        if dr.table is None or sorted(dr.table["cells"]) != list(range(len(dr.arrows))):
            _refuse(6, "the table does not list every arrow once")
        if [h.get_text() for h in dr.table["heads"]] != TABLE_HEADER:
            _refuse(20, "the table does not have the columns of the dipole factor and the saturation parameter")
        for a, cells in [(dr.arrows[i], c) for i, c in dr.table["cells"].items()] + [(dr.outside[j], c) for j, c in dr.table["outside"].items()]:
            if cells[2].get_text() != _dipole_text(a.dipole) or cells[5].get_text() != _short(_saturation(a)):
                _refuse(20, "the table does not give the dipole factor or the saturation parameter of %s" % _transition(a))
        if dr.populations is not None and not any(_same(x, _pop_entry(dr)) for x in texts):
            _refuse(18, "the legend does not say what the gray figures are")
        for i, cells in dr.table["cells"].items():
            if [c.get_text() for c in cells] != _row(dr, i):
                _refuse(6, "a row of the table does not state its arrow")
        if sorted(dr.table["outside"]) != list(range(len(dr.outside))) or \
                any([c.get_text() for c in cells] != _row_outside(dr, j) for j, cells in dr.table["outside"].items()):
            _refuse(4, "the table does not list every transition beyond the drawn range")
        notes = [" ".join(n.get_text().split()) for n in dr.table["notes"]]
        if notes != [" ".join(n.split()) for n in _notes(dr)]:
            _refuse(6, "the notes of the table do not state the two-photon detunings and the key of the detunings")
        # each row stands under the row of its tone, among the arrows or beyond the drawn range
        owner = {id(g): (it, beyond) for it, beyond, g in dr.table["groups"]}
        rows = {id(c[0]): ("arrow", i) for i, c in dr.table["cells"].items()}
        rows.update({id(c[0]): ("beyond", j) for j, c in dr.table["outside"].items()})
        current = None
        for row in dr.table["body"]:
            if id(row[0]) in owner:
                current = owner[id(row[0])]
                it, beyond = current
                if row[0].get_text() != _legend_entry(dr, dr.tones[it]):
                    _refuse(6, "a row of a tone does not name the tone")
            elif id(row[0]) in rows:
                kind, i = rows[id(row[0])]
                a = dr.arrows[i] if kind == "arrow" else dr.outside[i]
                if current != (a.tone, kind == "beyond"):
                    _refuse(6, "a row of the table does not stand under its tone")
            else:
                current = None
        if dr.zoom is None:
            _refuse(16, "the scheme has no zoom column")
        check_zoom(dr)
    return True


# the zoom column, rule 16 -----------------------------------------------------------------------------------------------------------------
def _virtual(dr):
    """{tag: (tone index, x, energy)}: each virtual level of the scheme, at the m of its excited sublevel, with its energy on the scale of
    the excited levels (MHz)"""
    out = {}
    for i, a in enumerate(dr.arrows):
        out.setdefault(dr.tags[i], (a.tone, float(a.e.m), a.g.E + dr.tones[a.tone].freq))
    return out


def _zoom_plan(dr):
    """the panels of the zoom column, top to bottom: (block, F, levels, low, high, {tag: energy relative to the hyperfine level} inside,
    {tag: +1 above or -1 below} beyond). Each virtual level belongs to the excited hyperfine level nearest to it"""
    hf = sorted({(l.block, l.F) for l in dr.levels}, key=lambda k_: (k_[0] != "excited", -np.mean([l.E for l in dr.levels
                                                                                               if (l.block, l.F) == k_])))
    virtual = _virtual(dr)
    centers = {k_: float(np.mean([l.E for l in dr.levels if (l.block, l.F) == k_])) for k_ in hf if k_[0] == "excited"}
    plan = []
    for blk, F in hf:
        ls = [l for l in dr.levels if (l.block, l.F) == (blk, F)]
        bare = ls[0].E_bare
        vals = [0.0] + [l.E - bare for l in ls] + [l.E_free - bare for l in ls]
        inside, beyond = {}, {}
        if blk == "excited":
            lo, hi = min(vals), max(vals)
            for tag, (it, x, E) in virtual.items():
                if min(centers, key=lambda k_: abs(E - centers[k_])) != (blk, F):
                    continue
                if lo - ZOOM_WINDOW_MHZ <= E - bare <= hi + ZOOM_WINDOW_MHZ:
                    inside[tag] = E - bare
                else:
                    beyond[tag] = 1 if E - bare > hi else -1
        vals += list(inside.values())
        lo, hi = min(vals), max(vals)
        pad = max(0.1 * (hi - lo), 1.0)
        if hi - lo + 2 * pad < 15.0 and blk == "excited":
            pad = 0.5 * (15.0 - (hi - lo))
        # room for the tags above and below the virtual levels, and for the names of those beyond the panel
        up = pad + (0.12 * (hi - lo) if inside else 0.0) + (0.12 * (hi - lo) if any(v > 0 for v in beyond.values()) else 0.0)
        down = pad + (0.12 * (hi - lo) if inside else 0.0) + (0.12 * (hi - lo) if any(v < 0 for v in beyond.values()) else 0.0)
        plan.append((blk, F, ls, lo - down, hi + up, inside, beyond))
    return plan


def _shifts(ls):
    """the mean Stark shift (MHz) of the sublevels ls, and their Zeeman shift per unit of m from a linear fit"""
    stark = float(np.mean([l.E - l.E_free for l in ls]))
    ms = np.array([l.m for l in ls], float)
    z = np.array([l.E_free - l.E_bare for l in ls])
    zeeman = float(np.polyfit(ms, z, 1)[0]) if len(ls) > 1 else (float(z[0] / ms[0]) if ms[0] else 0.0)
    return stark, zeeman


def _zoom_title(blk, F, ls):
    name = ("5P₁/₂ F′ = %d" if blk == "excited" else "5S₁/₂ F = %d") % F
    stark, zeeman = _shifts(ls)
    if abs(stark) < 5e-3 and abs(zeeman) < 5e-3:
        return "%s\nwithout field and trap light" % name
    # a Zeeman shift below 1 MHz per m in kHz, so that two decimals still resolve it
    z = ("%s MHz" % _signed(zeeman, 2)) if abs(zeeman) >= 1.0 else ("%s kHz" % _signed(1e3 * zeeman, 2))
    return "%s\nStark %s MHz\nZeeman %s per m" % (name, _signed(stark, 2), z)


def _clip(p0, p1, xlim, ylim):
    """the part (q0, q1) of the segment p0 -> p1 inside the rectangle xlim x ylim, or None; an end inside is returned as it is"""
    (x0, y0), (x1, y1) = p0, p1
    dx, dy = x1 - x0, y1 - y0
    u0, u1 = 0.0, 1.0
    for p_, q in ((-dx, x0 - xlim[0]), (dx, xlim[1] - x0), (-dy, y0 - ylim[0]), (dy, ylim[1] - y0)):
        if p_ == 0:
            if q < 0:
                return None
        elif p_ < 0:
            u0 = max(u0, q / p_)
        else:
            u1 = min(u1, q / p_)
    if u0 >= u1:
        return None
    q0 = tuple(p0) if u0 == 0.0 else (x0 + u0 * dx, y0 + u0 * dy)
    q1 = tuple(p1) if u1 == 1.0 else (x0 + u1 * dx, y0 + u1 * dy)
    return q0, q1


def _zoom_arrow_tags(inside, beyond):
    """the tags whose arrows a panel of 5P1/2 draws (rule 17): its virtual levels, and those beyond its upper edge, whose arrows cross it"""
    return sorted(inside) + sorted(t for t, side in beyond.items() if side > 0)


def _zoom_segment(dr, tag, bare, xlim, ylim):
    """rule 17: the arrow of the virtual level tag in a panel of 5P1/2 whose energies are relative to bare (MHz): the straight line
    through its tip with the slope of the arrow in the scheme, in MHz of the drawn scale per unit of m, from the m of its ground sublevel,
    cut to the window xlim x ylim. Returns (start, end, head), head when the tip lies inside, or None"""
    a = _first(dr)[tag]
    E = a.g.E + dr.tones[a.tone].freq - bare
    tip = (a.tip[0], E)
    seg = _clip((a.start[0], E - (a.tip[1] - a.start[1])), tip, xlim, ylim)
    return None if seg is None else (seg[0], seg[1], seg[1] == tip)


def _zoom_rows(dr, panel):
    """the tags of the virtual levels of a zoom panel in rows, as in the scheme (_tag_rows)"""
    ax, first, virtual = panel["ax"], _first(dr), _virtual(dr)
    by_x = {}
    for t in panel["tags"]:
        by_x.setdefault(virtual[t][1], []).append(t)
    y = lambda x, t: ax.transData.transform((x, panel["bars"][t].get_ydata()[0]))[1]
    rows = []
    for x, tags in sorted(by_x.items()):
        tags.sort(key=lambda t: y(x, t))
        row = [tags[0]]
        for t in tags[1:]:
            if y(x, t) - y(x, row[-1]) < _row_height(ax):
                row.append(t)
            else:
                rows.append(row)
                row = [t]
        rows.append(row)
    return [sorted(row, key=lambda t: (first[t].g.m, first[t].tone, t)) for row in rows]


def _in_row(boxes):
    """the boxes stand side by side in one row, in their order"""
    return all(abs(b.y0 - boxes[0].y0) < 0.5 for b in boxes) and all(b1.x0 >= b0.x1 - 0.5 for b0, b1 in zip(boxes, boxes[1:]))


def zoom(fig, dr, rect, first_label="b"):
    """the zoom column in rect (figure fraction): one panel per hyperfine level, rule 16, labeled from first_label on, with its energy scale
    on the right, and in the panels of 5P1/2 the arrows of their virtual levels, rule 17"""
    plan = _zoom_plan(dr)
    x0, y0, w, h = rect
    gap_sub, gap_5p, gap_g = 0.035 * h, 0.05 * h, 0.035 * h
    ex = [p for p in plan if p[0] == "excited"]
    gr = [p for p in plan if p[0] == "ground"]
    per_mhz = (ZOOM_SHARES[0] * h - gap_sub * (len(ex) - 1)) / sum(p[4] - p[3] for p in ex)
    heights = [per_mhz * (p[4] - p[3]) for p in ex] + [ZOOM_SHARES[1] * h] * len(gr)
    gaps = [gap_sub] * (len(ex) - 1) + [gap_5p] + [gap_g] * (len(gr) - 1)
    ms = sorted({l.m for l in dr.levels})
    xlim = (min(ms) - 0.65, max(ms) + 0.6)
    panels, top = [], y0 + h
    r = fig.canvas.get_renderer()
    virtual, first = _virtual(dr), _first(dr)
    for k_, ((blk, F, ls, lo, hi, inside, beyond), hk) in enumerate(zip(plan, heights)):
        ax = fig.add_axes([x0, top - hk, w, hk])
        top -= hk + (gaps[k_] if k_ < len(gaps) else 0.0)
        bare = ls[0].E_bare
        panel = dict(ax=ax, block=blk, F=F, levels=ls, lines={}, halos={}, bars={}, tags={}, edges={}, arrows={}, arrow_halos={}, low=lo,
                     high=hi)
        ax.set_xlim(*xlim)
        ax.set_ylim(lo, hi)
        ax.plot([min(ms) - 0.55, max(ms) + 0.55], [0.0, 0.0], color=style.LIGHT, lw=0.6, ls=BARE_STYLE, zorder=1)
        for l in ls:
            gray, = ax.plot([l.m - HALF_WIDTH, l.m + HALF_WIDTH], [l.E_free - bare] * 2, color=style.LIGHT, lw=FREE_PT,
                            solid_capstyle="butt", zorder=2)
            solid, = ax.plot([l.m - HALF_WIDTH, l.m + HALF_WIDTH], [l.E - bare] * 2, color=dark_color(l.dark) if l.interference else style.INK,
                             lw=LEVEL_PT, solid_capstyle="butt", zorder=3)
            panel["lines"][l] = (solid, gray)
            if l.dark >= 0 and blk == "ground":
                panel["halos"][l], = ax.plot([l.m - HALF_WIDTH, l.m + HALF_WIDTH], [l.E - bare] * 2, color=dark_color(l.dark), lw=HALO_PT,
                                             alpha=HALO_ALPHA, solid_capstyle="round", zorder=1.5)
        stark, _ = _shifts(ls)
        if abs(stark) > 0.03 * (hi - lo):                     # the Stark shift as an arrow from the light-free to the shifted mean
            ax.annotate("", xy=(min(ms) - 0.5, float(np.mean([l.E - bare for l in ls]))),
                        xytext=(min(ms) - 0.5, float(np.mean([l.E_free - bare for l in ls]))),
                        arrowprops=dict(arrowstyle="-|>", color=style.MUTED, lw=0.7, mutation_scale=6, shrinkA=0, shrinkB=0))
        for tag, E in inside.items():
            it, x, _ = virtual[tag]
            panel["bars"][tag], = ax.plot([x - 0.22, x + 0.22], [E, E], color=dr.tones[it].color, lw=0.9, ls=(0, (2.0, 1.2)), zorder=4)
        if blk == "excited":                                   # rule 17: the arrows that reach the panel, as in the scheme
            for tag in _zoom_arrow_tags(inside, beyond):
                seg = _zoom_segment(dr, tag, bare, xlim, (lo, hi))
                if seg is None:
                    continue
                q0, q1, head = seg
                a, t = first[tag], dr.tones[first[tag].tone]
                lw = a.patch.get_linewidth()
                patch = FancyArrowPatch(q0, q1, arrowstyle="-|>" if head else "-", mutation_scale=6, lw=lw, linestyle=a.patch.get_linestyle(),
                                        color=t.color, alpha=ARROW_ALPHA, shrinkA=0, shrinkB=0, zorder=a.patch.get_zorder())
                ax.add_patch(patch)
                panel["arrows"][tag] = patch
                if _path(a) in dr.path_halos:
                    panel["arrow_halos"][tag], = ax.plot([q0[0], q1[0]], [q0[1], q1[1]], color=dark_color(a.g.dark), lw=HALO_PT, alpha=HALO_ALPHA,
                                                         solid_capstyle="butt", zorder=1.6)
        for tag in inside:
            it = virtual[tag][0]
            panel["tags"][tag] = ax.text(0, 0, tag, color=dr.tones[it].color, fontsize=TAG_PT, fontweight="bold", zorder=8)
        for tag, side in beyond.items():
            it = virtual[tag][0]
            panel["edges"][tag] = ax.text(0, 0, ("↑" if side > 0 else "↓") + tag, color=dr.tones[it].color, fontsize=style.TEXT_MIN_PT,
                                          fontweight="bold", ha="left", va="top" if side > 0 else "bottom", zorder=8)
        title = ax.text(0.0, 1.0, _zoom_title(blk, F, ls), transform=matplotlib.transforms.offset_copy(ax.transAxes, fig=fig, x=16,
                                                                                                    units="points"),
                        fontsize=style.TEXT_MIN_PT, ha="left", va="bottom")
        label = ax.text(0.0, 1.0, "(%s)" % chr(ord(first_label) + k_), transform=ax.transAxes, fontsize=style.TEXT_MIN_PT + 1,
                        fontweight="bold", ha="left", va="bottom", gid="panel")
        panel.update(title=title, label=label)
        ax.set_xticks(ms)
        last = k_ == len(plan) - 1
        ax.set_xticklabels([("%+d" % m).replace("+0", "0").replace("-", "−") for m in ms] if last else [])
        if last:
            ax.set_xlabel("quantum number m")
        # the energy scale on the right, its unit above it, so that the column takes no width on the side of the scheme
        ax.yaxis.tick_right()
        ax.yaxis.set_label_position("right")
        ax.set_ylabel("MHz", rotation=0, ha="left", va="bottom")
        # above the top of the scale, clear of a tick label at its upper end
        ax.yaxis.set_label_coords(1.0, 1.0, transform=matplotlib.transforms.offset_copy(ax.transAxes, fig=fig, y=5, units="points"))
        ax.yaxis.set_major_locator(matplotlib.ticker.MaxNLocator(nbins=4 if blk == "ground" else 8, steps=[1, 2, 2.5, 5, 10]))
        for sp in ("left", "top"):
            ax.spines[sp].set_visible(False)
        ax.spines["right"].set_visible(True)
        panels.append(panel)
    fig.canvas.draw()
    # the tags: in rows, above their virtual levels when nothing is there and otherwise below or beside them, as in the scheme
    for panel in panels:
        ax = panel["ax"]
        g = TAG_GAP_PT * _px(ax)
        segments = [_sampled(ax, p_._posA_posB[0], p_._posA_posB[1], HALO_PT if t in panel["arrow_halos"] else p_.get_linewidth())
                    for t, p_ in panel["arrows"].items()]
        lines = [(_line_box(ax, line), 5.0) for l in panel["levels"] for line in panel["lines"][l]]
        placed = [panel["title"].get_window_extent(r), panel["label"].get_window_extent(r), ax.yaxis.label.get_window_extent(r)] + \
            [t.label2.get_window_extent(r) for t in ax.yaxis._update_ticks() if t.label2.get_visible() and t.label2.get_text()]
        for row in sorted(_zoom_rows(dr, panel), key=lambda row: panel["bars"][row[0]].get_ydata()[0]):
            texts = [panel["tags"][t] for t in row]
            x, y = ax.transData.transform((virtual[row[0]][1], panel["bars"][row[0]].get_ydata()[0]))
            obstacles = lines + [(_line_box(ax, b), 2.0) for t, b in panel["bars"].items() if t not in row]
            box = _best(lambda c: _set_row(texts, *c, ax, r), _row_candidates(x, y, g, _row_height(ax)), placed, segments, obstacles)
            if box is None:
                _refuse(16, "no free place in the zoom for the tags %s" % ", ".join(row))
            placed.append(box)
        to_data = ax.transData.inverted()
        for side in (1, -1):
            px = None
            for t in sorted((t for t in panel["edges"] if (panel["edges"][t].get_text()[0] == "↑") == (side > 0)),
                            key=lambda t: (virtual[t][1], t)):
                txt = panel["edges"][t]
                x, y = ax.transData.transform((virtual[t][1] - 0.2, panel["high"] if side > 0 else panel["low"]))
                if px is not None and x < px + 2:
                    x = px + 2
                txt.set_position(tuple(to_data.transform((x, y - 2 * side))))
                px = txt.get_window_extent(r).x1
    dr.zoom = dict(panels=panels, plan=plan, per_mhz=per_mhz, rect=rect)
    return panels


def check_zoom(dr):
    """rule 16: the zoom column draws every hyperfine level at the energies of the diagonalization, 5P1/2 on one scale over its share of the
    height and each ground level over its own, every virtual level inside a panel or named at its edge, the tags of coinciding virtual
    levels in one row, and nothing overlapping; rule 17: the panels of 5P1/2 draw the arrows of their virtual levels as in the scheme"""
    z = dr.zoom
    plan = _zoom_plan(dr)
    if [(p[0], p[1]) for p in plan] != [(p["block"], p["F"]) for p in z["panels"]]:
        _refuse(16, "the zoom does not have one panel per hyperfine level")
    fig = dr.ax.figure
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    h = z["rect"][3]
    rates = []
    seen = {}
    virtual, first = _virtual(dr), _first(dr)
    for panel, (blk, F, ls, lo, hi, inside, beyond) in zip(z["panels"], plan):
        ax = panel["ax"]
        bare = ls[0].E_bare
        for l in ls:
            solid, gray = panel["lines"].get(l, (None, None))
            if solid is None or abs(solid.get_ydata()[0] - (l.E - bare)) > 1e-9 or abs(gray.get_ydata()[0] - (l.E_free - bare)) > 1e-9 \
                    or abs(np.mean(solid.get_xdata()) - l.m) > 1e-12:
                _refuse(16, "a sublevel of the zoom is not at its energy relative to its hyperfine level")
            if (l.dark >= 0 and blk == "ground") != (l in panel["halos"]):
                _refuse(16, "the zoom does not shade the dark states as the scheme does")
            if (l.dark >= 0 and matplotlib.colors.to_hex(solid.get_color()) == dark_color(l.dark).lower()) != l.interference:
                _refuse(16, "the zoom does not color the Lambda systems as the scheme does")
        if panel["title"].get_text() != _zoom_title(blk, F, ls):
            _refuse(16, "a panel of the zoom does not state its Stark and Zeeman shifts")
        if ax.yaxis.get_ticks_position() != "right" or ax.yaxis.get_label_position() != "right" or ax.get_ylabel() != "MHz":
            _refuse(16, "the energy scale of a panel of the zoom is not on its right, in MHz")
        height = ax.get_position().height
        if blk == "excited":
            rates.append(height / (hi - lo))
        elif abs(height - ZOOM_SHARES[1] * h) > 1e-9:
            _refuse(16, "a ground hyperfine level does not have its share of the zoom")
        for tag, E in inside.items():
            bar, txt = panel["bars"].get(tag), panel["tags"].get(tag)
            it, x, _ = virtual[tag]
            if bar is None or abs(bar.get_ydata()[0] - E) > 1e-9 or abs(np.mean(bar.get_xdata()) - x) > 1e-12 or \
                    matplotlib.colors.to_hex(bar.get_color()) != dr.tones[it].color.lower():
                _refuse(16, "a virtual level of the zoom is not at the tone's frequency, at its sublevel, in its color")
            if txt is None or txt.get_text() != tag:
                _refuse(16, "a virtual level of the zoom has no tag")
            seen[tag] = seen.get(tag, 0) + 1
        for tag, side in beyond.items():
            txt = panel["edges"].get(tag)
            if txt is None or txt.get_text() != ("↑" if side > 0 else "↓") + tag:
                _refuse(16, "a virtual level beyond the zoom is not named at its edge")
            seen[tag] = seen.get(tag, 0) + 1
        for row in _zoom_rows(dr, panel):
            if not _in_row([panel["tags"][t].get_window_extent(r) for t in row]):
                _refuse(16, "the tags of coinciding virtual levels of the zoom are not side by side in one row")
        # rule 17
        want = {}
        if blk == "excited":
            for tag in _zoom_arrow_tags(inside, beyond):
                seg = _zoom_segment(dr, tag, bare, ax.get_xlim(), (lo, hi))
                if seg is not None:
                    want[tag] = seg
        if set(panel["arrows"]) != set(want):
            _refuse(17, "a panel of the zoom does not draw the arrows that reach it, or draws another")
        for tag, (q0, q1, head) in want.items():
            p_, ref = panel["arrows"][tag], first[tag].patch
            if np.max(np.abs(np.array(p_._posA_posB, float) - np.array([q0, q1], float))) > 1e-9 or \
                    (type(p_.get_arrowstyle()).__name__ != "Curve") != head:
                _refuse(17, "a zoom arrow is not the line of its arrow in the scheme through its tip, cut to the panel")
            if matplotlib.colors.to_hex(p_.get_edgecolor()) != matplotlib.colors.to_hex(ref.get_edgecolor()) or \
                    abs(p_.get_linewidth() - ref.get_linewidth()) > 1e-12 or p_.get_linestyle() != ref.get_linestyle() or \
                    p_.get_alpha() != ref.get_alpha():
                _refuse(17, "a zoom arrow does not have the width, color, line style and opacity of its arrow in the scheme")
            if (_path(first[tag]) in dr.path_halos) != (tag in panel["arrow_halos"]):
                _refuse(17, "a zoom arrow of a dark state is not shaded, or another one is")
    if rates and np.ptp(rates) > 1e-6 * max(rates):
        _refuse(16, "the panels of 5P1/2 are not on one scale")
    if rates and abs(sum(p["ax"].get_position().height for p in z["panels"] if p["block"] == "excited") - (ZOOM_SHARES[0] * h - 0.035 * h *
                                                                                                         (len(rates) - 1))) > 1e-9:
        _refuse(16, "5P1/2 does not have its share of the zoom")
    if seen != {tag: 1 for tag in virtual}:
        _refuse(16, "a virtual level is missing from the zoom, or appears twice")
    texts = [t for p in z["panels"] for t in list(p["tags"].values()) + list(p["edges"].values()) + [p["title"], p["label"],
                                                                                                    p["ax"].yaxis.label] +
             [k_.label2 for k_ in p["ax"].yaxis._update_ticks() if k_.label2.get_visible() and k_.label2.get_text()]]
    boxes = [t.get_window_extent(r) for t in texts]
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            if style._overlap(boxes[i], boxes[j]) > 1.0:
                _refuse(16, "the texts %r and %r of the zoom overlap" % (texts[i].get_text(), texts[j].get_text()))
    left = [dr.ax.get_tightbbox(r)] + ([dr.legend.get_window_extent(r)] if dr.legend else []) + \
        ([dr.table["ax"].get_tightbbox(r)] if dr.table else [])
    for p in z["panels"]:
        b = p["ax"].get_tightbbox(r)
        if any(style._overlap(b, o) > 0 for o in left):
            _refuse(16, "the zoom overlaps the scheme, its legend or its table")


def _legend_entry(dr, t):
    """name, sideband, direction and polarization of a tone; its Rabi frequency on each transition is in the table. The sideband is named
    only when the tones come from the electro-optic modulator (dr.sidebands, true by default)"""
    pol = POL_NAME[next(iter(t.pol))] if len(t.pol) == 1 else "elliptical"
    side = [style.SIDEBAND[t.sideband].replace("-", "−")] if getattr(dr, "sidebands", True) else []
    return "%s: %s" % (t.name, ", ".join(side + ["+z" if t.direction > 0 else "−z", pol]))


def dashes(lw):
    """the dash pattern of a backward arrow of width lw (points), whose dashes and gaps are DASH_PT however wide the arrow: matplotlib
    scales a dash pattern by the width of the line"""
    return (0, (DASH_PT[0] / lw, DASH_PT[1] / lw))


def arrow_width(dr, rabi_MHz):
    """the width in points of an arrow of Rabi frequency Omega/2pi = rabi_MHz, rule 9"""
    return dr.width_per_mhz * rabi_MHz


def _path(a):
    """the path of a transition: its tone, its ground sublevel and the m of its excited sublevel, which its arrow shares with the
    transition of the same tone to the other excited hyperfine level"""
    return (a.tone, a.g, a.e.m)


def _coherent(a, tones):
    """a transition of a coherent Lambda system: the probe on its F = 1 sublevel or the control on its F = 2 sublevel, to one of its
    excited sublevels"""
    name = tones[a.tone].name
    return a.g.dark >= 0 and a.g.dark == a.e.dark and ((a.g.F, name) in ((1, "probe"), (2, "control")))


def width_key(dr):
    """the round values of Omega/2pi whose widths the legend shows: the smallest and the largest at or below the drawn range, and one between"""
    lo, hi = min(dr.path_rabi.values()), max(dr.path_rabi.values())
    grid = (0.1, 0.2, 0.5, 1, 2, 5, 10, 20, 50)
    small = max([v for v in grid if v <= max(lo, 0.1)], default=0.1)
    large = max([v for v in grid if v <= hi], default=grid[0])
    middle = [v for v in grid if small < v < large]
    return sorted({small, large} | ({middle[len(middle) // 2]} if middle else set()))


def _wrap(text, width):
    import textwrap
    return "\n".join(textwrap.wrap(text, width, break_long_words=False, break_on_hyphens=False)) if width else text


def _same(a, b):
    return " ".join(a.split()) == " ".join(b.split())


def _width_label(dr):
    return ("width ∝ Ω/2π, shown for %s MHz; an arrow to F′ = 1 and F′ = 2 has the quadrature sum of their Ω"
            % ", ".join("%g" % v for v in width_key(dr)))


def _conventions(dr):
    """the legend entries that state the conventions of the arrows: one color per tone, and the line style of each direction"""
    return ["color: one per tone, the same in every figure of the study",
            "solid: forward, along +z; dashed: backward, along −z" + (", after the acousto-optic modulator and the mirror" if dr.sidebands
                                                                       else "")]


def _pop_entry(dr):
    """the legend entry of the populations written next to the sublevels (rule 18)"""
    return "gray figures: %s" % dr.pop_label


def _dark_labels(dr):
    """one legend entry per coherent Lambda system: its two ground sublevels, shaded, and its excited sublevels, in its color"""
    out = []
    for k_ in sorted({l.dark for l in dr.levels if l.dark >= 0}):
        g = sorted((l for l in dr.levels if l.dark == k_ and l.block == "ground"), key=lambda l: l.F)
        e = sorted((l for l in dr.levels if l.dark == k_ and l.block == "excited"), key=lambda l: -l.F)
        out.append("dark state of %s and %s through %s (%s): its ground sublevels and its two arrows shaded"
                   % (_ket(g[0].F, g[0].m, False), _ket(g[1].F, g[1].m, False), " and ".join(_ket(x.F, x.m, True) for x in e),
                      "vermilion" if k_ == 0 else "purple"))
    return out


def legend(fig, dr, x=0.01, wrap=None):
    """the legend of the scheme in one column, placed above everything the axes draws from the figure fraction x, with entries wrapped at
    wrap characters (default: what fits half the printed width of the figure)"""
    if wrap is None:
        wrap = int(0.5 * fig.get_figwidth() / style.CM * 6.3) - 8
    from matplotlib.legend_handler import HandlerTuple
    hs, labs = [], []
    for t in dr.tones:
        hs.append(Line2D([], [], color=t.color, lw=1.2, ls="-" if t.direction > 0 else (0, DASH_PT), alpha=ARROW_ALPHA + 0.2))
        labs.append(_legend_entry(dr, t))
    conv = _conventions(dr)
    hs.append(tuple(Line2D([], [], color=t.color, lw=1.2) for t in dr.tones))
    labs.append(conv.pop(0))
    hs.append((Line2D([], [], color=style.INK, lw=1.0), Line2D([], [], color=style.INK, lw=1.0, ls=(0, DASH_PT))))
    labs.append(conv.pop(0))
    hs.append(tuple(Line2D([], [], color=style.INK, lw=max(arrow_width(dr, v), 0.05), alpha=ARROW_ALPHA) for v in width_key(dr)))
    labs.append(_width_label(dr))
    for k_, label in enumerate(_dark_labels(dr)):
        c = dark_color(k_)
        hs.append((Line2D([], [], color=c, lw=HALO_PT, alpha=HALO_ALPHA, solid_capstyle="round"), Line2D([], [], color=c, lw=LEVEL_PT)))
        labs.append(label)
    if any(m[0] == "single" for m in dr.markers):
        hs.append(Line2D([], [], marker="*", ms=7, mfc="white", mec=style.INK, ls="none"))
        labs.append("single-photon resonance")
    if any(m[0] == "two" for m in dr.markers):
        hs.append(Line2D([], [], marker="o", ms=6, mfc="none", mec=style.INK, ls="none"))
        labs.append("two-photon resonance")
    hs.append(Line2D([], [], color=style.INK, lw=0.9, ls=(0, (2.0, 1.2))))
    labs.append("virtual level: the energy of the ground sublevel plus that of the photon")
    hs.append(Line2D([], [], color=style.LIGHT, lw=FREE_PT))
    labs.append("light-free level, in the field without the trap light")
    hs.append(Line2D([], [], color=style.LIGHT, lw=0.6, ls=BARE_STYLE))
    labs.append("hyperfine level without field and trap light")
    if dr.populations is not None:
        # a sample of the gray figures at their own size: the glyphs of the marker are scaled to its size and filled without an outline
        w = matplotlib.textpath.TextPath((0, 0), "0.12", size=style.TEXT_MIN_PT).get_extents().width
        hs.append(Line2D([], [], color=POP_COLOR, marker="$0.12$", ms=w, mew=0.0, ls="none"))
        labs.append(_pop_entry(dr))
    labs = [_wrap(t, wrap) for t in labs]
    fig.canvas.draw()
    box = dr.ax.get_tightbbox(fig.canvas.get_renderer()).transformed(fig.transFigure.inverted())
    dr.legend = fig.legend(hs, labs, loc="lower left", bbox_to_anchor=(x, box.y1 + 0.005), ncol=1, fontsize=style.TEXT_MIN_PT,
                           frameon=False, handlelength=3.2, handler_map={tuple: HandlerTuple(ndivide=None, pad=0.4)})
    return dr.legend


def figure(lv, tones, B_G, depth_MHz, sidebands=True, names=None, populations=None, settings=None,
           pop_label="the population of each sublevel"):
    """the whole figure of a scheme, the same for every chapter: on the left the legend, the scheme with the settings of the modulators
    above it (rule 19) and the table; on the right the zoom column, from where the scheme and its labels end to the printed width.
    populations and pop_label are those of draw(). Returns (fig, dr); save it with save()"""
    inside, outside = transitions(lv, tones, B_G, depth_MHz, 1500.0)
    rows = 1 + len(inside) + len(tones) + (1 + len(outside) + len(tones) if outside else 0) + 14
    row_cm = 1.3 * style.TEXT_MIN_PT / 72 * 2.54
    table_cm, scheme_cm, legend_cm, bottom_cm = rows * row_cm, 13.0, 9.5, 0.4
    header_cm = 1.5 if settings is not None else 0.0
    H = bottom_cm + table_cm + 1.4 + scheme_cm + header_cm + legend_cm
    style.setup()
    fig = plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, H * style.CM))
    ax = fig.add_axes([0.0, (bottom_cm + table_cm + 1.4) / H, 0.67, scheme_cm / H])
    dr = draw(ax, lv, tones, B_G, depth_MHz, names=names, populations=populations, settings=settings, pop_label=pop_label)
    dr.sidebands = sidebands
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    inv = fig.transFigure.inverted()
    # the zoom column starts ZOOM_GAP_CM after the scheme and its labels, and the table ends before it
    x_zoom = inv.transform((ax.get_tightbbox(r).x1 + ZOOM_GAP_CM * style.CM * fig.dpi, 0))[0]
    table(fig, dr, [0.0, bottom_cm / H, x_zoom - 0.02, table_cm / H])
    legend(fig, dr, x=0.0)
    fig.canvas.draw()
    top = inv.transform((0, dr.legend.get_window_extent(r).y1))[1]
    low = inv.transform((0, min(n.get_window_extent(r).y0 for n in dr.table["notes"])))[1]

    def column(w):
        """the zoom column of width w (figure fraction); returns where its energy scales end"""
        for p_ in (dr.zoom or {}).get("panels", []):
            fig.delaxes(p_["ax"])
        zoom(fig, dr, [x_zoom, low + 0.015, w, top - low - 0.03])
        fig.canvas.draw()
        return inv.transform((max(p_["ax"].get_tightbbox(r).x1 for p_ in dr.zoom["panels"]), 0))[0]
    # as wide as the printed width allows: its energy scales end 0.02 cm inside it
    w = 1.0 - x_zoom - 0.05
    w += (1.0 - 0.02 / style.WIDTH_CM["two"]) - column(w)
    column(w)
    return fig, dr


def save(fig, dr, stem):
    """check the scheme with its legend, then save it through core.style.save (white margins)"""
    check(dr, with_legend=True)
    style.save(fig, stem)


# the self-test: one test per rule --------------------------------------------------------------------------------------------------------
LAMBDA = {("ground", 1, -1), ("ground", 2, 1), ("excited", 2, 0)}
CLOCK = dict(ground=((1, -1), (2, 1)), excited=((2, 0),))   # the clock Lambda system, as a block of levels()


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


SECOND = dict(ground=((1, 0), (2, 2)), excited=((2, 1),))         # the second Lambda system of the probe and the control


def _example(tones=None, keep=None, blocks=(CLOCK,), bare=False):
    """the D1 clock pair at the clock field in a 500 mW lattice (or without field and trap light), with the four tones of comb() 200 MHz
    above |2',0>; with keep, only the control and the probe"""
    from . import trap
    U = 0.0 if bare else trap.depth_MHz()
    B = 0.0 if bare else structure.clock_field(U)
    lv = levels(B, U, keep, blocks)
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
        _, _, lv, tn, B, U = _example(**kw)
        plt.close("all")
        return figure(lv, tn, B, U)

    # 1. full structure: a phantom sublevel, and an energy not from the diagonalization, are refused
    fig, ax, lv, tn, B, U = _example()
    ok = check(draw(ax, lv, tn, B, U))
    ok &= _expect_refusal(1, lambda: draw(ax, lv + [Level("excited", 1, 2, 0.0, 0.0, 0.0)], tn, B, U))
    bad = [Level(l.block, l.F, l.m, l.E + 0.5, l.E_free, l.E_bare) if (l.block, l.F, l.m) == ("ground", 2, 2) else l for l in lv]
    ok &= _expect_refusal(1, lambda: draw(ax, bad, tn, B, U))
    plt.close("all")
    fig, dr = fresh()                       # the example has a virtual level nearest to F' = 1 at m = +2: its bar is refused, and it needs one
    ok &= bool(dr.phantoms)
    key = next(iter(dr.phantoms))
    a = next(a for a in dr.arrows if (a.tone, a.e) == key)
    dr.phantoms.discard(key)
    ok &= _expect_refusal(5, lambda: check(dr))
    dr.bars[key], = dr.ax.plot([a.tip[0] - 0.22, a.tip[0] + 0.22], [a.tip[1]] * 2, color=dr.tones[a.tone].color, lw=0.9)
    ok &= _expect_refusal(1, lambda: check(dr))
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
    ok &= sorted(c["kind"] for c in dr.cuts) == ["hyperfine", "optical"]
    ok &= _cut_text(dict(kind="optical")) == "visual cut\n377.107463380 THz\n(794.978851156 nm)" and \
        _cut_text(dict(kind="hyperfine")) == "visual cut\n6.834682610904 GHz"
    dr.cuts[0]["text"].set_text("cut: 6800 MHz")
    ok &= _expect_refusal(3, lambda: check(dr))
    plt.close("all")
    results.append(("3 one frequency scale, cuts labeled as visual cuts with the literature values", ok))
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
    fig, dr = fresh()
    a = next(a for a in dr.arrows if sum(_path(b) == _path(a) for b in dr.arrows) == 2)
    a.patch = copy.copy(a.patch)                       # the transitions of one path drawn as two arrows
    ok &= _expect_refusal(4, lambda: check(dr))
    plt.close("all")
    results.append(("4 one arrow per path, shared by the transitions to F' = 1 and F' = 2", ok))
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
    dr.table["cells"][0][3].set_text(dr.table["cells"][0][3].get_text() + "1")
    ok &= _expect_refusal(6, lambda: check(dr, with_legend=True))
    fig, dr = fresh()
    dr.tag_texts["a"].set_text("b")
    ok &= _expect_refusal(6, lambda: check(dr))
    fig, dr = fresh()
    next(iter(dr.ground_tags.values()))[0].set_text("z")
    ok &= _expect_refusal(6, lambda: check(dr))
    fig, dr = fresh()
    dr.tag_texts["b"].set_position(dr.tag_texts["a"].get_position())
    dr.tag_texts["b"].set_ha(dr.tag_texts["a"].get_ha())
    dr.tag_texts["b"].set_va(dr.tag_texts["a"].get_va())
    ok &= _expect_refusal(6, lambda: check(dr))
    # the tags of coinciding virtual levels in one row: a tag lifted out of its row, and a row under a ground sublevel in another order,
    # are refused
    fig, dr = fresh()
    row = next((row for row in _tag_rows(dr) if len(row) > 1), None)
    ok &= row is not None
    if row is not None:
        t = dr.tag_texts[row[-1]]
        x, y = dr.ax.transData.transform(t.get_position())
        t.set_position(tuple(dr.ax.transData.inverted().transform((x, y + 4.0))))
        ok &= _expect_refusal(6, lambda: check(dr))
    fig, dr = fresh()
    row = next(row for row in dr.ground_tags.values() if len(row) > 1)
    p0, p1 = row[0].get_position(), row[1].get_position()
    row[0].set_position(p1)
    row[1].set_position(p0)
    ok &= _expect_refusal(6, lambda: check(dr))
    plt.close("all")
    results.append(("6 every arrow tagged, coinciding tags in rows, every detuning in the table as X(+S+Z=Y)", ok))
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
    colors = [style.tone_color(n).lower() for n in style.TONES]
    ok &= len(set(colors)) == len(style.TONES) == 4 and not set(colors) & {c.lower() for c in DARK_COLORS} and \
        all(c in [v.lower() for v in style.OKABE_ITO.values()] for c in colors)
    saved = dict(style.COLOR)
    try:                                                # two tones of one color, and a tone in the color of a dark state, are refused
        style.COLOR["probe"] = style.COLOR["control"]
        ok &= _expect_refusal(8, lambda: draw(ax, lv, tn, B, U))
        style.COLOR["probe"] = RED
        ok &= _expect_refusal(8, lambda: draw(ax, lv, tn, B, U))
    finally:
        style.COLOR.clear()
        style.COLOR.update(saved)
    fig, dr = fresh()
    dr.arrows[0].patch.set_color(style.OKABE_ITO["yellow"])
    ok &= _expect_refusal(8, lambda: check(dr))
    plt.close("all")
    results.append(("8 one color per tone, four colors of the palette apart from those of the dark states", ok))
    # 9. widths: a changed width is refused, and the legend shows sample widths
    fig, dr = fresh()
    ok = check(dr, with_legend=True)
    a = dr.arrows[-1]
    a.patch.set_linewidth(a.patch.get_linewidth() + 0.2)
    ok &= _expect_refusal(9, lambda: check(dr))
    plt.close("all")
    results.append(("9 widths proportional to the Rabi frequency of the path", ok))
    # 10. direction: a backward tone drawn solid, and dashes that scale with the width, are refused
    fig, dr = fresh()
    a = next(a for a in dr.arrows if dr.tones[a.tone].direction < 0 and abs(a.patch.get_linewidth() - 1.0) > 0.05)
    a.patch.set_linestyle("-")
    ok = _expect_refusal(10, lambda: check(dr))
    fig, dr = fresh()
    a = next(a for a in dr.arrows if dr.tones[a.tone].direction < 0 and abs(a.patch.get_linewidth() - 1.0) > 0.05)
    a.patch.set_linestyle((0, DASH_PT))
    ok &= _expect_refusal(10, lambda: check(dr))
    results.append(("10 forward solid, backward dashed with dashes of fixed length", ok))
    plt.close("all")
    # 11. names and conventions: a legend missing a tone, or the convention of the colors or of the directions, is refused
    fig, dr = fresh()
    ok = check(dr, with_legend=True)
    dr.legend.get_texts()[0].set_text("control")
    ok &= _expect_refusal(11, lambda: check(dr, with_legend=True))
    for k_ in range(2):
        fig, dr = fresh()
        t = next(t for t in dr.legend.get_texts() if _same(t.get_text(), _conventions(dr)[k_]))
        t.set_text("solid and dashed")
        ok &= _expect_refusal(11, lambda: check(dr, with_legend=True))
    plt.close("all")
    results.append(("11 names and conventions in the legend", ok))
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
    # 13. the dark state: the two clock states shaded, every sublevel of one width; a lost shading, a thicker sublevel and a ket out of
    # vermilion are refused
    fig, dr = fresh()
    ok = len(dr.halos) == 2 and check(dr, with_legend=True)
    dr.halos.pop(next(iter(dr.halos)))
    ok &= _expect_refusal(13, lambda: check(dr))
    fig, dr = fresh()
    dr.lines[next(l for l in dr.levels if l.clock)][0].set_linewidth(2.6)
    ok &= _expect_refusal(13, lambda: check(dr))
    fig, dr = fresh()
    dr.kets[next(l for l in dr.levels if l.clock)].set_color(style.INK)
    ok &= _expect_refusal(13, lambda: check(dr))
    fig, dr = fresh()
    ok &= len(dr.path_halos) == 2
    dr.path_halos.pop(next(iter(dr.path_halos)))
    ok &= _expect_refusal(13, lambda: check(dr))
    plt.close("all")
    results.append(("13 the dark state shaded, one width for every sublevel", ok))
    # 14. one vermilion sublevel for one Lambda system, two for two; at the clock field the second system is 4.5 MHz from two-photon
    # resonance and the notes state it; a lost vermilion is refused
    fig, dr = fresh()
    ok = sum(l.interference for l in dr.levels) == 1
    fig, dr = fresh(blocks=(CLOCK, SECOND))
    ok &= sum(matplotlib.colors.to_hex(dr.lines[l][0].get_color()) in [c.lower() for c in DARK_COLORS] for l in dr.levels) == 2 \
        and len(dr.halos) == 4 and len({matplotlib.colors.to_hex(h.get_color()) for h in dr.halos.values()}) == 2
    delta = _further_deltas(dr)
    ok &= len(delta) == 1 and 4.0 < abs(delta[0][3]) < 5.0 and check(dr, with_legend=True)
    l = next(l for l in dr.levels if l.interference)
    dr.lines[l][0].set_color(style.INK)
    ok &= _expect_refusal(14, lambda: check(dr))
    plt.close("all")
    results.append(("14 the excited sublevels of the Lambda systems in vermilion", ok))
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
    # 16. the zoom: a sublevel moved, a virtual level removed, and a ground level given another share are refused
    fig, dr = fresh()
    ok = check(dr, with_legend=True)
    panel = dr.zoom["panels"][0]
    line = next(iter(panel["lines"].values()))[0]
    line.set_ydata(line.get_ydata() + 0.3)
    ok &= _expect_refusal(16, lambda: check(dr, with_legend=True))
    fig, dr = fresh()
    panel = next(p for p in dr.zoom["panels"] if p["bars"])
    panel["bars"].pop(next(iter(panel["bars"])))
    ok &= _expect_refusal(16, lambda: check(dr, with_legend=True))
    fig, dr = fresh()
    ax = dr.zoom["panels"][-1]["ax"]
    x0, y0, w, h = ax.get_position().bounds
    ax.set_position([x0, y0, w, 0.5 * h])
    ok &= _expect_refusal(16, lambda: check(dr, with_legend=True))
    fig, dr = fresh()
    dr.zoom["panels"][0]["ax"].yaxis.tick_left()
    ok &= _expect_refusal(16, lambda: check(dr, with_legend=True))
    plt.close("all")
    results.append(("16 the zoom of each hyperfine level, its energy scale on the right", ok))
    # 17. the arrows in the zoom: each the line of its arrow in the scheme through its tip, with the slope it has there, cut to the panel;
    # a removed, a moved and a widened zoom arrow are refused
    fig, dr = fresh()
    first = _first(dr)
    drawn = [(tag, q) for p_ in dr.zoom["panels"] for tag, q in p_["arrows"].items()]
    ok = len(drawn) > 0 and check(dr, with_legend=True)
    ok &= any(type(q.get_arrowstyle()).__name__ != "Curve" for _, q in drawn)          # some arrows end in their panel, with a head
    for tag, q in drawn:
        (x0, y0), (x1, y1) = q._posA_posB
        a = first[tag]
        if abs(a.tip[0] - a.start[0]) > 0:                                             # the slope of the scheme, in MHz per unit of m
            slope = (a.tip[1] - a.start[1]) / (a.tip[0] - a.start[0])
            ok &= abs((y1 - y0) / (x1 - x0) - slope) < 1e-6 * abs(slope)
        else:
            ok &= abs(x1 - x0) < 1e-12
    panel = next(p_ for p_ in dr.zoom["panels"] if p_["arrows"])
    panel["arrows"].pop(next(iter(panel["arrows"])))
    ok &= _expect_refusal(17, lambda: check(dr, with_legend=True))
    fig, dr = fresh()
    q = next(q for p_ in dr.zoom["panels"] for q in p_["arrows"].values())
    (x0, y0), (x1, y1) = q._posA_posB
    q.set_positions((x0 + 0.05, y0), (x1 + 0.05, y1))
    ok &= _expect_refusal(17, lambda: check(dr, with_legend=True))
    fig, dr = fresh()
    q = next(q for p_ in dr.zoom["panels"] for q in p_["arrows"].values())
    q.set_linewidth(q.get_linewidth() + 0.3)
    ok &= _expect_refusal(17, lambda: check(dr, with_legend=True))
    plt.close("all")
    results.append(("17 the arrows of the virtual levels in the zoom, as in the scheme", ok))
    # 18. populations: written next to every sublevel when given, and named in the legend; a changed figure, a figure moved away from its
    # sublevel and a missing population are refused
    _, _, lv, tn, B, U = _example()
    plt.close("all")
    pops = {(l.block, l.F, l.m): (0.31 if l.clock else 2.5e-3 * (1 + k_) if l.block == "ground" else 4.2e-6) for k_, l in enumerate(lv)}
    fig, dr = figure(lv, tn, B, U, populations=pops, pop_label="the population of each sublevel")
    ok = len(dr.pop_texts) == len(dr.levels) and check(dr, with_legend=True)
    ok &= any(_same(t.get_text(), _pop_entry(dr)) for t in dr.legend.get_texts())
    next(iter(dr.pop_texts.values())).set_text("0.99")
    ok &= _expect_refusal(18, lambda: check(dr, with_legend=True))
    fig, dr = figure(lv, tn, B, U, populations=pops)
    t = next(iter(dr.pop_texts.values()))
    cut = next(c for c in dr.cuts if c["kind"] == "optical")
    t.set_ha("left")
    t.set_va("center")
    t.set_position((min(l.m for l in dr.levels) - 0.6, 0.5 * (cut["y0"] + cut["y1"])))
    ok &= _expect_refusal(18, lambda: check(dr))
    fewer = dict(pops)
    fewer.pop(next(iter(fewer)))
    ok &= _expect_refusal(18, lambda: figure(lv, tn, B, U, populations=fewer))
    plt.close("all")
    results.append(("18 the population of every sublevel next to it", ok))
    # 19. settings: stated above the scheme when given; a changed value and a missing statement are refused
    st = dict(eom_MHz=7809.68, beta=0.5562, aom_MHz=-974.984, R=0.5)
    fig, dr = figure(lv, tn, B, U, settings=st)
    ok = dr.header is not None and check(dr, with_legend=True) and "f$_{EOM}$ = 7809.7 MHz" in dr.header.get_text() and \
        "|f$_A$|/2 = 487.5 MHz" in dr.header.get_text()
    dr.header.set_text(dr.header.get_text().replace("0.5562", "0.5563"))
    ok &= _expect_refusal(19, lambda: check(dr, with_legend=True))
    fig, dr = figure(lv, tn, B, U, settings=st)
    t = dr.header
    t.set_position((t.get_position()[0], t.get_position()[1] - 0.02))
    ok &= _expect_refusal(19, lambda: check(dr))
    fig, dr = figure(lv, tn, B, U, settings=st)
    dr.header = None
    ok &= _expect_refusal(19, lambda: check(dr))
    plt.close("all")
    results.append(("19 the settings of the modulators above the scheme", ok))
    # 20. the dipole factor and the saturation parameter: without field and trap light the control on |2,+1> has 1/4 to |1',0> and to
    # |2',0>, and the probe on |1,-1> has 1/12 to both, as in Steck's tables; a changed dipole factor, a changed saturation parameter and a
    # table without their columns are refused
    fig, dr = fresh(bare=True)
    d = {(dr.tones[a.tone].name, (a.g.F, a.g.m), (a.e.F, a.e.m)): a.dipole for a in dr.arrows + dr.outside}
    ok = all(abs(d[(name, g, e)] - v) < 1e-9 for name, g, e, v in (("control", (2, 1), (1, 0), 1 / 4), ("control", (2, 1), (2, 0), 1 / 4),
                                                                      ("probe", (1, -1), (1, 0), 1 / 12), ("probe", (1, -1), (2, 0), 1 / 12)))
    ok &= _dipole_text(1 / 12) == "1/12" and _dipole_text(0.2499996) == "1/4" and _dipole_text(0.1234) == "0.1234"
    ok &= check(dr, with_legend=True)
    dr.arrows[0].dipole *= 1.01
    ok &= _expect_refusal(20, lambda: check(dr))
    fig, dr = fresh()
    dr.table["cells"][0][5].set_text("9.99")
    ok &= _expect_refusal(20, lambda: check(dr, with_legend=True))
    fig, dr = fresh()
    dr.table["heads"][2].set_text("strength")
    ok &= _expect_refusal(20, lambda: check(dr, with_legend=True))
    plt.close("all")
    results.append(("20 the dipole factor and the saturation parameter of every transition", ok))
    if verbose:
        for name, good in results:
            print("%s level scheme rule %s" % ("PASS" if good else "FAIL", name))
    return all(g for _, g in results)


if __name__ == "__main__":
    import sys
    sys.exit(0 if selftest() else 1)
