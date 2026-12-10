"""The level schemes of the study: the sublevels of the D1 line and the optical tones that drive them, drawn by one function that refuses a
drawing breaking a rule. Each rule has a test in selftest().

 1. Full structure. Every level is an exact eigenstate of the hyperfine, Zeeman and trap Stark terms, taken from core.structure, the same
    diagonalization the computations use; only sublevels that exist are drawn.
 2. Light shifts. Each level is drawn twice: its light-free position as a thin gray line, its position in the trap light as a solid line.
    A dotted gray line marks each bare hyperfine level, without field and without trap light.
 3. One frequency scale, with a scale bar. A gap larger than max_gap_MHz (the ground hyperfine splitting) is cut, and the optical gap between
    5S1/2 and 5P1/2 is always cut and drawn large. A tone near resonance from one ground hyperfine level also drives the other, about the
    ground hyperfine splitting from resonance, and the virtual levels of these far transitions stand in two bands beyond two further cuts:
    the band about 6.8 GHz above 5P1/2 above the excited manifold, over its highest level and its highest virtual level, and the band
    about 6.8 GHz below 5P1/2 under its lowest level, over the optical cut, each FAR_GAP times the span of the excited manifold from it
    (_layout); figure() makes the scheme taller for them, by at most SCHEME_GROWTH_MAX (_growth), and the cut of the ground hyperfine
    levels widens with them, so that the sublevels keep their room. Within a band the virtual levels keep their positions relative to
    one another on the one scale: their energies less, or plus, exactly the ground hyperfine splitting, offset together. Each cut is
    marked, and labeled "visual cut:" with the full literature value of the interval it removes [Steck], from core.constants: the D1
    frequency with its vacuum wavelength, or the ground hyperfine splitting, for the cut of the ground hyperfine levels and for the cuts of
    the two bands. The scale bar and the cut labels stand on the right, in the column of the level names, and the cut marks between it and
    the sublevels; a cut label that would cover a level name moves along its cut, off it (_clear_cut_labels).
 4. One arrow per path: one tone from one ground sublevel to the excited sublevels of one m, so that the transitions of a tone to F' = 1
    and to F' = 2, which share the path, are drawn once. Every transition with a nonzero dipole between drawn sublevels is drawn, the far
    transitions of rule 3 included, one arrow per path as for the others (transitions). A caller that bounds the drawn range by window_MHz
    leaves out the transitions whose virtual level lies beyond it from the excited levels, directly and once the ground hyperfine
    splitting is removed, and the table lists them; by default the range is not bounded and nothing is left out.
 5. The tip of an arrow is at the center of its excited sublevel in x and at the tone's frequency in y, where a short dashed bar of the
    tone's color marks the virtual level; the arrow starts at the center of its ground sublevel. Every arrow has its bar, also one whose
    virtual level lies nearest to an excited hyperfine level without a sublevel of its m (the bar is a virtual level, not a sublevel).
    The bars of tones that share a virtual level, as the probe and the control do on two-photon resonance, coincide; their colors then
    alternate along the bar, one dash in N for each of the N tones, starting at the left with the tone whose arrow comes from the left,
    so that no color hides another (_share). The head of an arrow is a slender filled triangle, solid whatever the line style
    (core.style.Arrow). The arrow of a far transition ends in its band, beyond its cut, never within the excited manifold, where it
    would read as a detuning near resonance.
 6. Every arrow carries a letter in the color of its tone at its virtual level, and again under its ground sublevel. The letters of virtual
    levels that coincide stand side by side in one row, ordered by the m of their ground sublevels, so that each stands on the side its
    arrow comes from; a row stands above its virtual level unless a sublevel, a text or an arrow is there, and otherwise below or beside it,
    off its arrows. The rows of virtual levels at one height, within a row of each other, stand on one line. Under a ground sublevel the
    letters stand in one row, ordered by the m of the excited sublevels their arrows reach. The legend says what the letters are. The table
    of the figure lists each arrow under its tone as the letter and the excited hyperfine level it addresses (a1, a2), with its transition,
    dipole factor (rule 20), Rabi frequency, detuning in MHz as X(+S+Z=Y) and saturation parameter: X from the shifted transition, S its
    Stark shift, Z its Zeeman shift, and Y = X + S + Z from the unshifted transition, the full detuning of about 6.8 GHz for a far
    transition. The arrows near resonance take the first letters, then those of the band above 5P1/2 and those of the band below it
    (_assign_tags). Transitions beyond a bounded drawn range (rule 4) are listed below the arrows. No two texts overlap.
 7. A single-photon resonance (|Delta| < Gamma) and a two-photon resonance of two tones (|delta| < TWO_PHOTON_MHZ) are marked.
 8. One color per tone (core.style.COLOR), the same in every figure: the four colors of core.style.TONE_PALETTE, blue and bluish green
    of the Okabe-Ito palette for the control and the probe, olive and indigo of P. Tol's muted scheme for the repumpers, distinct from each
    other, from the blue of the control and from the colors of the dark states. Each tone is a band of the electro-optic modulator
    traveling in one direction (core.style.TONES).
 9. Arrow width proportional to the Rabi frequency of its path, the quadrature sum of those of its transitions, W_MAX_PT for the
    strongest; the arrows are half transparent, and the legend shows the widths of round values of Omega/2pi in one entry.
10. Light traveling forward (+z) is solid, backward (-z) is dashed, with dashes and gaps of DASH_PT whatever the width of the arrow.
11. The legend names each tone with its sideband, direction and polarization, and states the conventions: one color per tone, the line
    style of the direction, and the width of the Rabi frequency. It also says what the letters of the arrows are (rule 6), what the
    arrows that end beyond a cut are (rule 3, _virtual_entry), and what the zoom column draws (rule 16), and, for the bands of the
    modulators, defines the EOM and the AOM, which the settings name (rule 19). Its texts and those of the tables are KEY_PT, read at the
    width of a page. The table gives Omega/2pi on each transition. When it stands in a figure of its own, the figure keeps the Rabi
    frequency and the detuning D/2pi of every drawn transition, the far ones included, under the rows of their tones, in two blocks under
    the scheme and the zoom column across the printed width, with the two-photon detunings and the key of the detunings under them
    (compact_table), where the transitions beyond a bounded drawn range, if any, are counted there and listed in the table apart.
12. White margins: the figure is saved through core.style.save.
13. The dark states: the two ground sublevels of each coherent Lambda system, as declared by the caller, and the arrows of its probe and
    its control are shaded in vermilion, all sublevels are drawn with one width, and the kets of the shaded sublevels are in vermilion.
14. The excited sublevels of each coherent Lambda system are drawn in vermilion with their kets, above their lines where nothing else is;
    the first system's vertex is a marked two-photon resonance, and the two-photon detuning of every further system is stated in the notes.
15. All transitions are shown: a sigma+ probe draws 2 + 3 arrows from F = 1 (to F' = 1 and F' = 2) and 3 + 4 from F = 2, which end beyond
    the cut above 5P1/2, and a sigma- control draws 3 + 4 from F = 2 and 2 + 3 from F = 1, which end beyond the cut below 5P1/2.
16. A column at the right zooms on each hyperfine level, with its energies relative to the level without field and trap light (dotted):
    5P1/2 over ZOOM_SHARES[0] of the height, on one scale for its hyperfine levels, and each ground hyperfine level over ZOOM_SHARES[1].
    Each panel draws the light-free and the light-shifted sublevels and states the Stark shift and the Zeeman shift per unit of m; the 5P1/2
    panels draw the virtual levels within ZOOM_WINDOW_MHZ, coinciding ones in alternating colors (rule 5), and name at their edge the tags
    of the virtual levels beyond it (as ↑h), those of the bands beyond the cuts of the scheme (rule 3) in lines of their own at the very
    edge, the others inside them (_place_edges). A panel draws its Stark shift as a gray arrow where the shift exceeds 3 percent of its span
    (_stark_drawn), and the legend explains both. Each tag of a virtual level stands just above the tip of its arrow, centered on it, and
    within ZOOM_TAG_REACH_PT of it; the tags of coinciding virtual levels stand side by side in one row, as in the scheme, and a tag without
    room under a higher virtual level of its sublevel, within ZOOM_JOIN_PT above its own, joins the row of that level, within
    ZOOM_TAG_REACH_PT of its tip (_place_zoom_tags). The column starts where the scheme and its labels end, and its energy scales stand on
    the right; only the lowest panel draws the axis of m, the others no frame below them.
17. The panels of 5P1/2 draw the arrows of their virtual levels, and the panels of the ground levels the arrows that leave their
    sublevels, with the widths, colors, line styles and shading of the scheme: each a straight line through its tip, or from the center of
    its ground sublevel, at the angle it has on the page of the scheme, cut to the window of the panel, the arrows of the far transitions
    included. The arrow of a virtual level beyond a panel of 5P1/2 shows the part that crosses it on the true scale of the panel, if any;
    that of a far transition, whose tip lies about 6.8 GHz away, crosses a panel only when it is nearly upright.
18. Populations, when given: next to every sublevel, its population (after 10 ms at the optimum, in the chapters), in small gray
    figures close to the center of the sublevel and within the span of its line, off the arrows, and covering no text, no line, no bar
    of a virtual level and no marker of a resonance; those of one hyperfine level stand in one row, above or below its sublevels. The highest row, that of the excited
    hyperfine level of highest energy (_top_level), stands above its sublevels with each figure centered on its sublevel, raised where
    something is in the way and never moved sideways.
19. Settings, when given: above the scheme, the settings of the modulators: the frequency f_EOM and the index beta of the EOM, the shift
    f_A of the double-passed AOM and its drive frequency |f_A|/2, and the back-reflection R. The settings name the modulators EOM and AOM
    only, and the legend defines each once: the electro-optic modulator (EOM), whose bands the tones are, and the acousto-optic modulator
    (AOM), which the backward beam passes twice.
20. The table gives the dipole factor of each transition, |<e|er_q|g>|^2 between the eigenstates for the polarization of the tone, in units
    of |<J=1/2||er||J'=1/2>|^2 (the squared Clebsch-Gordan coefficient times the hyperfine factor of [Steck] without field), as a fraction
    of denominator 12 or a divisor of it where one lies within 1e-3; its Rabi frequency is that of the tone times the square root of the
    factor. It also gives the saturation parameter s = 2 Omega^2 / (Gamma^2 + 4 D^2) at the detuning D from the shifted transition [Foot];
    the notes explain both columns.
21. Annotations, when given (Annotation): what the chapter adds to the model of the previous chapter, in core.style.ANNOTATION, a red that
    nothing else takes. Each group of sublevels, the sublevels at which the transitions of a tone to an excited hyperfine level end, and
    each set of coinciding tips of the arrows of a tone, has one dashed outline (core.style.outline), which encloses its sublevels or tips
    and no other sublevel; two annotations that name the same group share its outline. Each annotation has one block arrow
    (core.style.block_arrow), the block arrow of a slide, flat red with a thin black edge and a soft drop shadow, its head on a straight
    shaft of one width (on a gentle arc only where no straight arrow fits), short and very wide within core.style.BLOCK_LENGTH_PT and
    BLOCK_WIDTH_PT, that points at one of its outlines from free space and carries the label of the annotation beside its tail. No outline,
    block arrow or label covers a text or the legend, none comes near another annotation, and the legend has one entry that says what they
    mean. The outlines are drawn before the tags, the kets and the populations, which keep off them, and the tags of a ground hyperfine
    level with an outline stand under it. Each group that also appears in a panel of the zoom column, its sublevels in the panel of their
    hyperfine level or its tips at virtual levels that the panel draws, has its outline there too (_zoom_keys), drawn before the tags of the
    panel, which keep off it; in each panel, each annotation with an outline there has a block arrow with its label in the free space of the
    panel, pointing at one of its outlines there, where one fits with nothing plotted under it (core.style.annotate), and none otherwise.

[Steck] D. A. Steck, "Rubidium 87 D Line Data", revision 2.3.4 (2025). [Foot] C. J. Foot, Atomic Physics (Oxford University Press, 2005).

Frequencies are in MHz. A ground level's energy is measured from the light-free center of gravity of 5S1/2, an excited level's from that of
5P1/2, and a tone's frequency from the D1 line (the difference of the two centers of gravity), so a tone of frequency f drives g -> e at the
detuning Delta = f - (E_e - E_g).
"""
from dataclasses import dataclass, field
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.patheffects
import matplotlib.pyplot as plt
import matplotlib.textpath
import matplotlib.ticker
import matplotlib.transforms
from matplotlib.lines import Line2D
from matplotlib.path import Path
from . import structure, style, constants as k

GAMMA_MHZ = k.D1["gamma_MHz"]
TWO_PHOTON_MHZ = 0.5               # two tones are marked as two-photon resonant within this detuning
HF_GAP = 0.25                      # the drawn gap of the cut of the ground hyperfine levels, as a share of the span of the excited manifold
                                   # with the bands of far virtual levels and their cuts (rule 3, _layout)
FAR_GAP = 0.6                      # the drawn gap of the cut of each band of far virtual levels, as a share of the span of the excited
                                   # manifold: room for the letters on both sides of the cut and clear space between them (rule 3)
HFS_MHZ = k.GROUND_HFS_MHZ         # the ground hyperfine splitting, which separates a far virtual level from its band (rule 3)
OPTICAL_GAP_MIN = 0.25             # the drawn optical gap is at least this share of the drawn height
W_MAX_PT = 2.08                    # width of the strongest arrow, points
ARROW_ALPHA = 0.5                  # the opacity of the arrows
VIRTUAL_PT, VIRTUAL_DASH = 0.9, (2.0, 1.2)   # the width of the bar of a virtual level, points, and its dash and gap in units of its width
VIRTUAL_HALF = 0.22                # half the length of the bar of a virtual level, in units of m
KNOCKOUT_PT = 0.4                  # the white edge on each side of a dash of a virtual level, which keeps it legible on a sublevel, points
MARK_PT = 0.8                      # the width of the outline of the markers of the resonances, points
TAG_PT, TAG_GAP_PT = 9.0, 3.0      # the size of the tags, and their distance from the virtual level or the ground sublevel, points
TAG_ROW_GAP_PT = 2.5               # the space between two tags in one row, points
DASH_PT = (3.0, 2.0)               # the dash and the gap of a backward arrow, points, whatever its width
HALO_PT, HALO_ALPHA = 6.0, 0.3     # the shading of the ground sublevels of a dark state: its width in points and its opacity
ZOOM_SHARES = (0.70, 0.10)         # the shares of the height of the zoom column for 5P1/2 and for each ground hyperfine level
ZOOM_WINDOW_MHZ = 300.0            # the zoom of 5P1/2 draws the virtual levels within this distance of the sublevels
ZOOM_GAP_CM = 0.3                  # the space between the scheme with its labels and the zoom column, cm
ZOOM_STARK_X = 0.70                # the arrow of the Stark shift in a panel of the zoom stands this far left of the lowest m, clear of the
                                   # outline of a sublevel there (rule 21)
ZOOM_TAG_REACH_PT = 8.0            # rule 16: every tag of a panel of 5P1/2 stands within this distance of the tip of its arrow, points,
                                   # or of the tip of the highest arrow of its row
ZOOM_JOIN_PT = 2 * TAG_GAP_PT + 1.2 * TAG_PT   # rule 16: the tag of a virtual level joins the row of a higher one of its sublevel only
                                   # within this distance, points, below which it has no room between the two
ZOOM_TAG_STEP_PT = 0.5             # rule 16: the step in which a tag of the zoom is raised off what it would cover, points
KEY_PT = style.TICK_PT             # the size of the texts of the legend and of the tables, which a reader reads at the width of a page: that
                                   # of the numbers of the axes, above the smallest of the drawing
SCHEME_APART_CM = 18.0             # the height of the scheme when its table is a figure of its own (figure(separate_table=True)), cm
SCHEME_GROWTH_MAX = 1.4            # rule 3: the most by which figure() makes the scheme taller for the bands of far virtual levels (_growth)
POP_COLOR = style.MUTED            # the color of the populations next to the sublevels
POP_REACH_PX = 45.0                # the populations stand within this distance of the center of their sublevel, pixels
POP_REACH_TOP_PX = 66.0            # and those of the highest row, centered above their sublevels, within this distance, so that the row can
                                   # rise over an outline or a virtual level that stands on a sublevel
LEVEL_PT, FREE_PT = 1.1, 0.6
HALF_WIDTH = 0.3                   # half the drawn length of a sublevel, in units of m
POL_NAME = {1: "σ⁺", 0: "π", -1: "σ⁻"}
OUTLINE_PAD_PT, OUTLINE_PAD_MIN_PT = 3.5, 2.2   # rule 21: from the lines an outline encloses to the outline, points, and the least it may
                                                # shrink to on a side where a text is near
TIP_GAP_PT = (2.5, 5.0, 8.0)       # rule 21: the distances from the point of a block arrow to the outline it points at, points, tried in turn
TAG_UNDER_PT = 1.5                 # rule 21: the gap from the outline of a ground hyperfine level to the tags under its sublevels, points
CLEAR_PT = 5.0                     # rule 21: a block arrow and its label go where the fewest arrows, lines and texts come this near, points
ZOOM_ROUND_PT = 4.0                # rule 21: the radius of the corners of an outline in the zoom column, points
RED = style.COLOR["interference sublevel"]
DARK_COLORS = (RED, style.COLOR["second dark state"])   # the color of each coherent Lambda system, in the order of the model's blocks


def dark_color(k):
    """the color of the coherent Lambda system k"""
    return DARK_COLORS[min(k, len(DARK_COLORS) - 1)]
BARE_STYLE = (0, (1.0, 1.5))


class SchemeError(AssertionError):
    pass


def _beside_absent(dr, a):
    """whether the virtual level of the arrow a lies nearest to an excited hyperfine level that has no sublevel of the m of its tip, as that
    of the F = 2 repumper from |2,+1> to |2',+2> lies nearest to F' = 1 (rule 5: its bar is drawn all the same); never for a far virtual
    level, which lies in a band beyond a cut (rule 3)"""
    if a.band:
        return False
    exc = {}
    for l in dr.levels:
        if l.block == "excited":
            exc.setdefault(l.F, []).append(l)
    F = min(exc, key=lambda F_: abs(a.tip[1] - float(np.mean([dr.y[l] for l in exc[F_]]))))
    return a.e.m not in {l.m for l in exc[F]}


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
    band: int = 0               # rule 3: 0 for a transition near resonance, +1 for a far one whose virtual level lies about the ground
                                # hyperfine splitting above 5P1/2, -1 for one that lies about as far below it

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
    shared: list = field(default_factory=list)       # the groups of coinciding bars of several tones, in alternating colors (_share)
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
    annotation_meaning: str = None                   # rule 21: what the red marks mean, when not what the chapter adds (core.style)
    header: object = None                            # the Text of the settings above the scheme
    name_texts: list = field(default_factory=list)
    width_per_mhz: float = 0.0                       # the width of an arrow per MHz of its Rabi frequency, points
    path_rabi: dict = field(default_factory=dict)    # path -> the quadrature sum of the Rabi frequencies of its transitions, MHz
    path_halos: dict = field(default_factory=dict)   # path of a coherent Lambda system -> Line2D shading
    ground_tags: dict = field(default_factory=dict)  # ground sublevel -> the Texts of the tags of its arrows
    excited_offset: float = 0.0
    band_offset: dict = field(default_factory=dict)  # rule 3: band (0, +1, -1) -> the drawn height of a virtual level less its energy on the
                                                     # scale of its band (_band_energy); that of band 0 is excited_offset
    window: float = None                             # rule 4: the bound of the drawn range, MHz, or None, by default, for none
    tags: dict = field(default_factory=dict)         # arrow index -> tag number
    tag_texts: dict = field(default_factory=dict)    # tag number -> Text
    panel_label: object = None
    table: dict = None                               # the table panel: axes, rows of Texts, notes
    table_figure: object = None                      # the figure of the table when it stands apart from the scheme (figure())
    compact: dict = None                             # rule 11: the table of the drawn transitions in the figure of the scheme, when the
                                                     # table stands apart (compact_table)
    zoom: dict = None                                # the zoom column: panels, lines, bars, texts
    sidebands: bool = True                           # the tones are bands of the electro-optic modulator
    blocks: list = field(default_factory=list)       # the coherent Lambda systems, as for levels()
    legend: object = None
    annotations: list = field(default_factory=list)  # rule 21: the Annotations of what the chapter adds, as given
    groups: list = field(default_factory=list)       # rule 21: for each annotation, the keys of the groups it outlines (_groups)
    outlines: dict = field(default_factory=dict)     # rule 21: group key -> dict(levels, tips, patch): one outline per group
    marks: list = field(default_factory=list)        # rule 21: for each annotation, dict(patch, name, key): its block arrow and its name
    zoom_marks: tuple = ()                           # rule 21: (block, F, "stark" or "zeeman", label) for the panels of the zoom column
    zoom_drawn: list = field(default_factory=list)   # rule 21: for each of zoom_marks, (outlines, block arrow, name) as drawn
    zoom_arrows: list = field(default_factory=list)  # rule 21: the block arrows of the annotations in the panels of the zoom column, each
                                                     # dict(panel, annotation, patch, name): its panel and annotation by index


@dataclass(frozen=True)
class Annotation:
    """what a chapter adds to the model of the previous chapter, in the terms of the scheme (rule 21), named by label, the short text beside
    the tail of its block arrow. sublevels lists groups (block, F, ms): the sublevels of m in ms of one hyperfine level, outlined together.
    arrows lists paths (tone, (F, m) of the ground sublevel or None for any near resonance, F' of an excited hyperfine level): the
    transitions of the tone
    from that sublevel to F', outlined where they end, at the sublevels of F' they reach, one outline for each run of consecutive m. tips
    lists paths in the same form, outlined at the tips of their arrows, the virtual levels, one outline for the tips that coincide"""
    label: str
    sublevels: tuple = ()
    arrows: tuple = ()
    tips: tuple = ()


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


def _band(E, lo, hi):
    """rule 3: the band of a virtual level of energy E (MHz) against the excited levels from lo to hi: 0 where it lies nearest to them
    directly, +1 where it lies nearest once the ground hyperfine splitting is removed, -1 where it lies nearest once it is added; with the
    distance from them in that band"""
    out = (0, np.inf)
    for band in (0, 1, -1):
        x = E - band * HFS_MHZ
        d = max(lo - x, x - hi, 0.0)
        if d < out[1] - 1e-9:
            out = (band, d)
    return out


def transitions(lv, tones, B_G, depth_MHz, window_MHz=None):
    """every (tone, g, e) with a nonzero dipole, as an Arrow with its band (rule 3), split into those drawn and those beyond the drawn range:
    a transition is drawn unless window_MHz is given and its virtual level lies farther than that from the excited levels in its band. With
    window_MHz None, the default, every transition is drawn"""
    A = structure.absorption(B_G, depth_MHz)
    ground = [l for l in lv if l.block == "ground"]
    excited = [l for l in lv if l.block == "excited"]
    lo, hi = min(l.E for l in excited), max(l.E for l in excited)
    inside, outside = [], []
    for it, t in enumerate(tones):
        for g in ground:
            for e in excited:
                om = rabi(t, g, e, A)
                if om <= 1e-9 * max(abs(t.rabi_reduced), 1e-30):
                    continue
                band, d = _band(g.E + t.freq, lo, hi)
                a = Arrow(it, g, e, om, t.freq - (e.E - g.E), (0, 0), (0, 0), dipole=dipole(t, g, e, A), band=band)
                (inside if window_MHz is None or d <= window_MHz else outside).append(a)
    return inside, outside


def _band_energy(a, tones):
    """rule 3: the energy of the virtual level of the arrow a on the scale of its band: its energy less band times the ground hyperfine
    splitting, which places a far virtual level next to the excited levels, MHz"""
    return a.g.E + tones[a.tone].freq - a.band * HFS_MHZ


def _tip_height(dr, a):
    """the drawn height of the tip of the arrow a: its virtual level on the scale of its band, offset with the band (rule 3)"""
    return _band_energy(a, dr.tones) + dr.band_offset[a.band]


# the drawing -----------------------------------------------------------------------------------------------------------------------------
def _layout(lv, virtual, max_gap_MHz, bands=None):
    """the drawn height y of every level on one scale, the cuts, and the offsets of the excited block and of the bands of far virtual levels
    (rule 3), as {band: offset}. virtual lists the energies of the virtual levels near resonance, and bands maps +1 and -1 to those of the
    far ones on the scale of their band (_band_energy). From the bottom: the ground levels, the optical cut, the band below 5P1/2 and its
    cut, the excited manifold with its virtual levels, the cut of the band above 5P1/2 and that band"""
    bands = {b: list(v) for b, v in (bands or {}).items() if v}
    ground = [l for l in lv if l.block == "ground"]
    excited = [l for l in lv if l.block == "excited"]
    e_lo = min([l.E for l in excited] + [l.E_free for l in excited] + [l.E_bare for l in excited] + virtual)
    e_hi = max([l.E for l in excited] + [l.E_free for l in excited] + [l.E_bare for l in excited] + virtual)
    span = max(e_hi - e_lo, 50.0)
    far_gap = FAR_GAP * span
    height = {b: max(v) - min(v) for b, v in bands.items()}            # the span of each band
    extra = sum(height[b] + far_gap for b in bands)                     # what the bands and their cuts add to the drawn height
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
            cuts.append(dict(y0=top, y1=top + HF_GAP * (span + extra), size=center - prev_center, kind="hyperfine"))
            shift = top + HF_GAP * (span + extra) - lo
        for l in ls:
            y[l] = l.E + shift
        top, prev_center = max([y[l] for l in ls] + [y[l] - l.E + l.E_free for l in ls] + [y[l] - l.E + l.E_bare for l in ls]), center
    gap = max(0.55 * span, OPTICAL_GAP_MIN / (1 - OPTICAL_GAP_MIN) * (top + span + extra) * 1.05)
    cuts.append(dict(y0=top, y1=top + gap, size=k.D1["f_Hz"] / 1e6, kind="optical"))
    offsets, base = {}, top + gap
    if -1 in bands:                     # the band below 5P1/2, from the optical cut up, and its cut
        offsets[-1] = base - min(bands[-1])
        base += height[-1]
        cuts.append(dict(y0=base, y1=base + far_gap, size=HFS_MHZ, kind="far below"))
        base += far_gap
    offsets[0] = base - e_lo
    if 1 in bands:                      # the cut of the band above 5P1/2, and the band
        cuts.append(dict(y0=e_hi + offsets[0], y1=e_hi + offsets[0] + far_gap, size=HFS_MHZ, kind="far above"))
        offsets[1] = e_hi + offsets[0] + far_gap - min(bands[1])
    for l in excited:
        y[l] = l.E + offsets[0]
    return y, offsets, cuts


def _cut_text(c):
    """the label of a cut: "visual cut:" and every digit of the literature value of the interval it removes [Steck, Tables 4 and 5]: the
    D1 frequency and its vacuum wavelength, or the ground hyperfine splitting (core.constants D1_F_TEXT, D1_WAVELENGTH_TEXT and
    GROUND_HFS_TEXT without their grouping and uncertainty, which the table of transitions states beside the figure)"""
    if c["kind"] == "optical":
        return "visual cut:\n%s\n(%s)" % (_plain(k.D1_F_TEXT), _plain(k.D1_WAVELENGTH_TEXT))
    return "visual cut:\n%s" % _plain(k.GROUND_HFS_TEXT)


def _plain(text):
    """a literature value as 377.107463380 THz: its digits without grouping and without the uncertainty in parentheses, and its unit"""
    return "%s %s" % (text.split("(")[0].replace(" ", ""), text.split(")")[-1].strip())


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
    """the settings of the modulators as the scheme states them above its drawing (rule 19), to the digits the searches resolve and the
    pages give (core.pages): the modulator frequencies in MHz, β to 0.001 and R to 0.01. The modulators are named EOM and AOM, which the
    legend defines (_conventions). With st["split"], the scheme of a split page (core.figures.scheme_drawing with table_apart), each quantity
    is joined to its value by no-break spaces, so that the wrapping of the text never separates them"""
    pair = (lambda s: s.replace(" ", "\u00a0")) if st.get("split") else (lambda s: s)
    return ("EOM: %s, index %s. AOM: frequency shift %s in a double pass, at the drive frequency %s. Back-reflection %s"
            % (pair("f$_{EOM}$ = %.0f MHz" % st["eom_MHz"]), pair("β = %.3f" % st["beta"]), pair("f$_A$ = %s MHz" % _signed(st["aom_MHz"], 0)),
               pair("|f$_A$|/2 = %.0f MHz" % (0.5 * abs(st["aom_MHz"]))), pair("R = %.2f" % st["R"])))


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
               "units of |⟨J = 1/2‖er‖J′ = 1/2⟩|². Without field, it is the squared Clebsch–Gordan coefficient times the hyperfine factor of "
               "Steck's tables. It is written as a fraction of denominator 12 or of a divisor of 12 where one lies within 10⁻³ of it, and "
               "otherwise as a decimal number. The Rabi frequency of a tone on a transition is proportional to its square root. "
               "s = 2Ω²/(Γ² + 4X²): the saturation parameter of the transition at its detuning X (C. J. Foot, Atomic Physics, 2005).")
    return out


def draw(ax, lv, tones, B_G, depth_MHz, window_MHz=None, max_gap_MHz=1500.0, scale_MHz=None, names=None, populations=None,
         settings=None, pop_label="the population of each sublevel", annotations=(), annotation_meaning=None):
    """draw the scheme of the levels lv (from levels()) and the tones on ax, and return the Drawing, already checked. populations maps
    (block, F, m) to the population written next to each sublevel (rule 18), settings holds the settings of the modulators stated above
    the scheme (rule 19), pop_label says in the legend what the populations are, and annotations lists the Annotations of what the chapter
    adds (rule 21)"""
    for t in tones:
        if t.name not in style.TONES:
            _refuse(8, "the tone %r is not a tone of the repository (core.style.TONES)" % t.name)
    if len({round(t.freq, 9) for t in tones}) < len(tones):
        _refuse(8, "two tones share one frequency")
    if len({(t.sideband, t.direction) for t in tones}) < len(tones):
        _refuse(8, "two tones share one sideband and one direction")
    _check_colors(tones)
    dr = Drawing(ax, list(lv), list(tones), B_G, depth_MHz)
    dr.populations, dr.settings, dr.pop_label, dr.annotations = populations, settings, pop_label, list(annotations or ())
    dr.annotation_meaning = annotation_meaning
    _check_levels(dr)
    dr.window = window_MHz
    inside, dr.outside = transitions(lv, tones, B_G, depth_MHz, window_MHz)
    if not inside:
        _refuse(4, "no transition lies within the window")
    # rule 3: the virtual levels near resonance on the scale of the excited levels, the far ones in their bands
    y, dr.band_offset, cuts = _layout(lv, [_band_energy(a, tones) for a in inside if a.band == 0], max_gap_MHz,
                                      {b: [_band_energy(a, tones) for a in inside if a.band == b] for b in (1, -1)})
    dr.excited_offset = dr.band_offset[0]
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
        a.start = (float(a.g.m), y[a.g])
        a.tip = (float(a.e.m), _tip_height(dr, a))          # rule 3: a far virtual level in its band, beyond its cut
        paths.setdefault(_path(a), []).append(a)
    dr.path_rabi = {key: float(np.sqrt(sum(a.rabi ** 2 for a in v))) for key, v in paths.items()}
    om_max = max(dr.path_rabi.values())
    dr.width_per_mhz = W_MAX_PT / om_max
    for key, v in paths.items():
        t = tones[key[0]]
        lw = arrow_width(dr, dr.path_rabi[key])
        patch = style.Arrow(v[0].start, v[0].tip, lw=lw, linestyle="-" if t.direction > 0 else dashes(lw), color=t.color, alpha=ARROW_ALPHA,
                            zorder=5 - dr.path_rabi[key] / om_max)
        ax.add_patch(patch)
        for a in v:
            a.patch = patch
        if any(_coherent(a, tones) for a in v):
            dr.path_halos[key], = ax.plot([v[0].start[0], v[0].tip[0]], [v[0].start[1], v[0].tip[1]], color=dark_color(v[0].g.dark), lw=HALO_PT,
                                          alpha=HALO_ALPHA, solid_capstyle="round", zorder=1.6)
        for a in v:                     # rule 5: the virtual level of every arrow, whatever excited hyperfine level lies nearest to it
            if _bar_key(a) not in dr.bars:
                dr.bars[_bar_key(a)] = _bar(ax, a.tip[0], a.tip[1], t.color)
    dr.arrows = inside
    # rule 3: the cuts and the scale bar, in the column of the level names at the right, and the cut marks between it and the sublevels
    ex = [y[l] for l in lv if l.block == "excited"]
    x_name = max(l.m for l in lv) + HALF_WIDTH + 0.3
    for c in cuts:
        mid, h = 0.5 * (c["y0"] + c["y1"]), c["y1"] - c["y0"]
        for dy in (-0.06, 0.06):
            ax.plot([x_name - 0.25, x_name - 0.05], [mid + (dy - 0.03) * h, mid + (dy + 0.03) * h], color=style.MUTED, lw=style.FRAME_PT,
                    solid_capstyle="butt")
        c["text"] = ax.text(x_name, mid, _cut_text(c), fontsize=style.TEXT_MIN_PT, color=style.MUTED, ha="left", va="center")
    dr.cuts = cuts
    top = max(ex + [a.tip[1] for a in inside if a.band == 0])          # the excited manifold with its virtual levels, the bands apart
    if scale_MHz is None:
        span = top - min(ex)
        scale_MHz = float(min((v for v in (10, 20, 50, 100, 200, 500) if v >= 0.15 * max(span, 50)), default=500))
    # the bar in the widest interval of the excited block free of level names
    names_y = sorted({float(np.mean([y[l] for l in lv if l.block == "excited" and l.F == F])) for F in {l.F for l in lv if l.block == "excited"}})
    edges = [min(ex) - (0.0 if -1 in dr.band_offset else 0.5 * scale_MHz)] + names_y + [top]     # clear of the cut of a band below
    lo, hi = max(zip(edges, edges[1:]), key=lambda p: p[1] - p[0])
    y0 = 0.5 * (lo + hi) - 0.5 * scale_MHz
    bar, = ax.plot([x_name + 0.1, x_name + 0.1], [y0, y0 + scale_MHz], color=style.INK, lw=LEVEL_PT, solid_capstyle="butt")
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
    # rule 3: on the final scale of the page, a cut label moved off the level names next to it, along its cut
    _clear_cut_labels(dr)
    # rule 5: on the final scale of the page, the bars of virtual levels that coincide take their colors in turn, the left tone first
    first_arrow = {}
    for a in inside:
        first_arrow.setdefault(_bar_key(a), a)
    dr.shared = _share(ax, [(bar, (first_arrow[key].g.m, key[0]), key) for key, bar in dr.bars.items()])
    if settings is None:
        dr.panel_label = ax.text(min(ms) - 0.7, hi + 0.06 * (hi - lo), "(a)", fontsize=style.LABEL_PT, fontweight="bold", ha="left",
                                 va="top", gid="panel")
    else:
        _place_header(dr, min(ms) - 0.7)                     # rule 19: the settings above the scheme, on the line of the panel label
    # rule 21: the outlines of the annotations, before the texts that keep off them
    if dr.annotations:
        dr.groups = [_groups(dr, n) for n in dr.annotations]
        _place_outlines(dr)
    # rule 18: the highest row of populations, centered above its sublevels, before the tags, which keep off it; rule 6: the tags at the
    # virtual levels and under the ground sublevels, then the kets and the other populations
    if populations is not None:
        _place_populations(dr, top=True)
    _place_tags(dr)
    if populations is not None:
        _place_populations(dr, top=False)
    # rule 21: the block arrows of the annotations and their labels, in the space left free
    if dr.annotations:
        _place_marks(dr)
    check(dr)
    return dr


def _clear_cut_labels(dr):
    """rule 3: a cut label that would cover the name of a level, or the text of the scale bar, as that of a band of far virtual levels can
    where the excited manifold is drawn small, moved vertically off it by the overlap and 2 pixels, away from its center"""
    ax, fig = dr.ax, dr.ax.figure
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    others = dr.name_texts + [dr.scale[1]]
    for c in dr.cuts:
        t = c["text"]
        for _ in range(4):
            box = t.get_window_extent(r)
            hit = next((o.get_window_extent(r) for o in others if style._overlap(box, o.get_window_extent(r)) > 0), None)
            if hit is None:
                break
            x, y = ax.transData.transform(t.get_position())
            y += (hit.y0 - box.y1 - 2.0) if 0.5 * (hit.y0 + hit.y1) > 0.5 * (box.y0 + box.y1) else (hit.y1 - box.y0 + 2.0)
            t.set_position(tuple(ax.transData.inverted().transform((x, y))))


def _check_colors(tones):
    """rule 8: one color per tone, from core.style.TONE_PALETTE, none of them that of a dark state"""
    colors = [t.color.lower() for t in tones]
    if len(set(colors)) < len(colors):
        _refuse(8, "two tones share one color")
    if any(c in [d.lower() for d in DARK_COLORS] for c in colors) or any(c not in [v.lower() for v in style.TONE_PALETTE] for c in colors):
        _refuse(8, "a tone has the color of a dark state, or one outside the palette")


def _place_header(dr, x):
    """rule 19: the settings of the modulators above the scheme, wrapped to its width, with the panel label (a) on their first line"""
    import textwrap
    ax, fig = dr.ax, dr.ax.figure
    tr = matplotlib.transforms.blended_transform_factory(ax.transData, ax.transAxes)
    dr.panel_label = ax.text(x, 1.0, "(a)", transform=tr, fontsize=style.LABEL_PT, fontweight="bold", ha="left", va="top", gid="panel")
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
            mk, = ax.plot([a.tip[0]], [a.tip[1]], marker="*", ms=7, mfc="white", mec=style.INK, mew=MARK_PT, zorder=7, ls="none")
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
        mk, = ax.plot([a.tip[0]], [0.5 * (a.tip[1] + b.tip[1])], marker="o", ms=6, mfc="none", mec=style.INK, mew=MARK_PT, zorder=7,
                      ls="none")
        dr.markers.append(("two", mk, delta, [i, j]))


def _assign_tags(dr):
    """one tag for each virtual level of one tone from one ground sublevel, numbered by tone and ground sublevel: first the virtual levels
    near resonance, then those of the band above 5P1/2 and those of the band below it (rule 6), so that the letters of the arrows near
    resonance do not depend on the far ones"""
    key_to_tag = {}
    order = {0: 0, 1: 1, -1: 2}
    for i in sorted(range(len(dr.arrows)), key=lambda i: (order[dr.arrows[i].band], dr.arrows[i].tone, dr.arrows[i].g.F, dr.arrows[i].g.m,
                                                          dr.arrows[i].e.m)):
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
    """[(box, cost)]: the lines of the sublevels, which a text must not cover, their shading in a dark state, the dotted hyperfine levels,
    and the virtual levels other than those of the tags skip"""
    out = [(_line_box(dr.ax, line), 5.0) for l in dr.levels for line in dr.lines[l]]
    out += [(_line_box(dr.ax, line), 3.0) for line in list(dr.bare.values()) + list(dr.halos.values())]
    first = _first(dr)
    for tag, a in first.items():
        if tag not in skip and _bar_key(a) in dr.bars:
            out.append((_line_box(dr.ax, dr.bars[_bar_key(a)]), 2.0))
    return out


def _texts_placed(dr, r, kets=True):
    """the boxes of the texts of the scheme placed so far: those of fixed place, the tags under the ground sublevels, the kets (unless
    kets is false, before they are placed) and the populations; and the bands along the outlines of the annotations (rule 21), which no
    text may cover"""
    texts = dr.name_texts + [c["text"] for c in dr.cuts] + [dr.scale[1], dr.panel_label] + ([dr.header] if dr.header else []) + \
        [t for row in dr.ground_tags.values() for t in row] + (list(dr.kets.values()) if kets else []) + list(dr.pop_texts.values())
    return [t.get_window_extent(r) for t in texts] + _outline_bands(dr)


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


def _lines(rows, y_of, h):
    """the rows grouped in lines: rows whose virtual levels lie within the row height h of each other, from the lowest up"""
    out = []
    for row in sorted(rows, key=y_of):
        if out and y_of(row) - y_of(out[-1][0]) < h:
            out[-1].append(row)
        else:
            out.append([row])
    return out


def _place_line(ax, r, line, texts_of, anchor_of, g, h, placed, segments, obstacles):
    """the rows of one line on one common line: above the highest of their virtual levels, or below the lowest, by g and further rows of
    height h; each row centered on its virtual level. The first common offset at which no row overlaps a text and none crosses an arrow or a
    line, or else the free one of least cost; returns the boxes of the rows, or None when every offset overlaps a text"""
    xs = [anchor_of(row)[0] for row in line]
    top, bottom = max(anchor_of(row)[1] for row in line), min(anchor_of(row)[1] for row in line)
    offsets = [(top + g, "bottom"), (bottom - g, "top")] + [(top + g + k_ * h, "bottom") for k_ in (1, 2, 3)] + \
        [(bottom - g - k_ * h, "top") for k_ in (1, 2)]
    best = None
    for y, va in offsets:
        boxes, cost = [], 0.0
        for row, x in zip(line, xs):
            b = _set_row(texts_of(row), x, y, "center", va, ax, r)
            if any(style._overlap(b.padded(1.0), o) > 0 for o in placed + boxes):
                break
            boxes.append(b)
            cost += _crossing(b, segments) + sum(w for o, w in obstacles if style._overlap(b, o) > 0)
        else:
            if best is None or cost < best[0] - 1e-9:
                best = (cost, y, va)
            if cost == 0.0:
                break
    if best is None:
        return None
    return [_set_row(texts_of(row), x, best[1], "center", best[2], ax, r) for row, x in zip(line, xs)]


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
            _set_row(row, cx, min([cy - g] + [y - TAG_UNDER_PT * _px(ax) for y in _outline_floors(dr, l)]), "center", "top", ax, r)
            dr.ground_tags[l] = row
    placed, segments = _texts_placed(dr, r, kets=False), _arrow_points(dr)
    anchor = lambda row: ax.transData.transform(first[row[0]].tip)
    for line in _lines(_tag_rows(dr), lambda row: anchor(row)[1], _row_height(ax)):
        boxes = _place_line(ax, r, line, lambda row: [dr.tag_texts[t] for t in row], anchor, g, _row_height(ax), placed, segments,
                            _obstacles(dr, skip=[t for row in line for t in row]))
        if boxes is None:
            _refuse(6, "no free line for the tags %s" % "; ".join(", ".join(row) for row in line))
        placed += boxes
    fig.canvas.draw()
    _place_kets(dr)


def transition_rows(dr):
    """the rows of the table of a drawn scheme as data, in the order of table(): for each tone, its arrows, then for each tone the transitions
    beyond the drawn range. Each row is (tone, label or None beyond the range, transition, dipole factor as written, Omega/2pi MHz,
    D/2pi MHz from the shifted transition, Stark shift MHz, Zeeman shift MHz, saturation parameter)"""
    row = lambda a, label: (dr.tones[a.tone], label, _transition(a), _dipole_text(a.dipole), a.rabi, a.detuning, a.stark, a.zeeman,
                            _saturation(a))
    out = []
    for it in range(len(dr.tones)):
        mine = sorted((i for i in range(len(dr.arrows)) if dr.arrows[i].tone == it), key=lambda i: (len(dr.tags[i]), dr.tags[i],
                                                                                                    dr.arrows[i].e.F))
        out += [row(dr.arrows[i], _label(dr, i)) for i in mine]
    for it in range(len(dr.tones)):
        out += [row(a, None) for a in dr.outside if a.tone == it]
    return out


def pair_notes(dr):
    """the notes of the table that state the two-photon detunings of the marked pairs and of the further Lambda systems"""
    return _notes(dr)[:-2]


def tone_entry(dr, t):
    """the name, sideband, direction and polarization of a tone, as the legend states them"""
    return _legend_entry(dr, t)


def table(fig, dr, rect):
    """the table of the arrows in the axes rect (figure fraction), grouped under the rows of their tones, with its notes; refused if it is
    wider than rect"""
    import textwrap
    ax = fig.add_axes(rect)
    ax.set_gid("decoration")
    ax.axis("off")
    ncol = len(TABLE_HEADER)
    kw = dict(fontsize=KEY_PT, transform=ax.transAxes, va="top")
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
        width_chars = max(20, int(box.width / (0.45 * KEY_PT * fig.dpi / 72)))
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


COMPACT_HEADER = ["", "transition", "Ω/2π (MHz)", "D/2π (MHz)"]
COMPACT_GAP_CM = 1.0               # rule 11: the space between the two blocks of the table of the drawn transitions, cm


def _compact_row(dr, i):
    """the row of arrow i in the table of the drawn transitions (compact_table): label, transition, Omega/2pi (MHz) and D/2pi (MHz) as
    X(+S+Z=Y)"""
    a = dr.arrows[i]
    return [_label(dr, i), _transition(a), "%.2f" % a.rabi, _decomposition(a)]


def _compact_notes(dr):
    """the notes under the table of the drawn transitions: the two-photon detunings of the marked pairs and of the further Lambda systems,
    the key of the detunings and of the labels, and the number of the transitions beyond the drawn range"""
    key = ("The detuning D/2π of each tone is given as X(+S+Z=Y): the detuning X from the transition in the field and the trap light, the "
           "Stark shift S and the Zeeman shift Z of the transition, and the detuning Y from the transition without them. Each label gives "
           "the letter of the arrow and the excited hyperfine level F′ that it addresses.")
    if dr.outside:
        key += " The tones also drive %d transitions beyond the drawn range." % len(dr.outside)
    return pair_notes(dr) + [key]


def _compact_rows(dr):
    """{tone index: the indices of its arrows, in the order of their labels}"""
    return {it: sorted((i for i in range(len(dr.arrows)) if dr.arrows[i].tone == it), key=lambda i: (len(dr.tags[i]), dr.tags[i],
                                                                                                      dr.arrows[i].e.F))
            for it in range(len(dr.tones))}


def compact_table(fig, dr, rect):
    """rule 11: the Rabi frequency and the detuning of every drawn transition, in the figure of the scheme when its full table stands in a
    figure of its own (figure(separate_table=True)): in rect (figure fraction), under the rows of their tones, which name each tone with
    its sideband, direction and polarization in its color, the tones in two blocks side by side of nearly equal length, or in one where
    two do not fit, and the notes under them (_compact_notes). Refused if it is wider than rect"""
    import textwrap
    ax = fig.add_axes(rect)
    ax.set_gid("decoration")
    ax.axis("off")
    kw = dict(fontsize=KEY_PT, transform=ax.transAxes, va="top")
    mine = _compact_rows(dr)
    order = [it for it in range(len(dr.tones)) if mine[it]]
    sizes = [1 + len(mine[it]) for it in order]
    split = min(range(1, len(order)), key=lambda k_: max(sum(sizes[:k_]), sum(sizes[k_:])), default=len(order))
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    box = ax.get_window_extent(r)
    gap, indent, block_gap = 6.0, 12.0, COMPACT_GAP_CM * style.CM * fig.dpi
    for blocks in ([order[:split], order[split:]], [order]):
        blocks = [b for b in blocks if b]
        for t in list(ax.texts):
            t.remove()
        heads, cells, groups, body = [], {}, [], []
        for tones in blocks:
            heads.append([ax.text(0, 1, h, ha="right" if c == 2 else "left", fontweight="bold", **kw) for c, h in enumerate(COMPACT_HEADER)])
            rows = []
            for it in tones:
                g = ax.text(0, 1, _legend_entry(dr, dr.tones[it]), ha="left", color=dr.tones[it].color, fontweight="bold", **kw)
                groups.append((it, g))
                rows.append([g])
                for i in mine[it]:
                    cells[i] = [ax.text(0, 1, c, ha="right" if k_ == 2 else "left", color=dr.tones[it].color if k_ == 0 else style.INK,
                                        fontweight="bold" if k_ == 0 else "normal", **kw) for k_, c in enumerate(_compact_row(dr, i))]
                    rows.append(cells[i])
            body.append(rows)
        fig.canvas.draw()
        widths, spans = [], []                  # the widths of the columns of each block, and the width of the block with its tones
        for hd, rows in zip(heads, body):
            full = [row for row in rows if len(row) == len(COMPACT_HEADER)] + [hd]
            w = [max(row[c].get_window_extent(r).width for row in full) for c in range(len(COMPACT_HEADER))]
            widths.append(w)
            spans.append(max(sum(w) + (len(w) - 1) * gap, indent + max(row[0].get_window_extent(r).width for row in rows if len(row) == 1)))
        if sum(spans) + block_gap * (len(spans) - 1) <= box.width:
            break
    else:
        _refuse(11, "the table of the drawn transitions is wider than its place")
    height = heads[0][1].get_window_extent(r).height * 1.3
    x0 = box.x0
    for hd, rows, w, span in zip(heads, body, widths, spans):
        for k_, row in enumerate([hd] + rows):
            x = x0 + (indent if len(row) == 1 else 0.0)
            for c, t in enumerate(row):
                t.set_position(((x + (w[c] if t.get_ha() == "right" else 0.0) - box.x0) / box.width, 1 - k_ * height / box.height))
                x += w[c] + gap
        x0 += span + block_gap
    y_notes = 1 - (max(len(rows) for rows in body) + 1) * height / box.height - 0.2 * height / box.height
    notes = []
    for n in _compact_notes(dr):                # each note wrapped at the most characters that fit the width
        width_chars = max(20, int(box.width / (0.45 * KEY_PT * fig.dpi / 72)))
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
    if any(t.get_window_extent(r).x1 > box.x1 + 1 for t in ax.texts):
        _refuse(11, "the table of the drawn transitions is wider than its place")
    # the axes shortened to the table, from its top to the end of its notes, so that the saved figure ends there, the texts keeping their
    # places on the page
    at = [(t, ax.transAxes.transform(t.get_position())) for t in ax.texts]
    low = min(t.get_window_extent(r).y0 for t in ax.texts) - 2.0
    inv = fig.transFigure.inverted()
    (_, y0), (_, y1) = inv.transform([(0, low), (0, box.y1)])
    ax.set_position([rect[0], y0, rect[2], y1 - y0])
    for t, xy in at:
        t.set_position(tuple(ax.transAxes.inverted().transform(xy)))
    fig.canvas.draw()
    dr.compact = dict(ax=ax, heads=heads, cells=cells, groups=groups, body=body, notes=notes)
    return ax


def _check_compact(dr):
    """rule 11: the figure of the scheme gives the Rabi frequency and the detuning of every drawn transition, in its table (table(), under
    the scheme) or, when that table stands apart, in the table of the drawn transitions (compact_table): every arrow once, its row stating
    its label, transition, Omega/2pi and D/2pi, under the row of its tone, the columns named, and the notes"""
    fig = dr.ax.figure
    if dr.table is not None and dr.table["ax"].figure is fig:
        return
    c = getattr(dr, "compact", None)
    if c is None or c["ax"].figure is not fig or not c["ax"].get_visible():
        _refuse(11, "the figure does not give the Rabi frequency and the detuning of every drawn transition")
    if sorted(c["cells"]) != list(range(len(dr.arrows))):
        _refuse(11, "the table of the drawn transitions does not list every arrow once")
    for i, cells in c["cells"].items():
        if [t.get_text() for t in cells] != _compact_row(dr, i) or not all(t.get_visible() for t in cells):
            _refuse(11, "a row of the table of the drawn transitions does not state the Rabi frequency and the detuning of its arrow")
    if any([h.get_text() for h in hd] != COMPACT_HEADER for hd in c["heads"]):
        _refuse(11, "the table of the drawn transitions does not name its columns")
    owner = {id(g): it for it, g in c["groups"]}
    for rows in c["body"]:
        current = None
        for row in rows:
            if id(row[0]) in owner:
                current = owner[id(row[0])]
                if row[0].get_text() != _legend_entry(dr, dr.tones[current]):
                    _refuse(11, "a row of a tone in the table of the drawn transitions does not name the tone")
            elif current is None or not any(cells is row for i, cells in c["cells"].items() if dr.arrows[i].tone == current):
                _refuse(11, "a row of the table of the drawn transitions does not stand under its tone")
    if [" ".join(n.get_text().split()) for n in c["notes"]] != [" ".join(n.split()) for n in _compact_notes(dr)]:
        _refuse(11, "the notes of the table of the drawn transitions do not state the two-photon detunings and the key of the detunings")


def _place_kets(dr):
    """the kets of the sublevels of the coherent Lambda systems next to their lines: an excited one above its line, and a ground one under
    the row of its tags, where nothing is; otherwise beside or on the other side of the line (rule 14). The ket of a sublevel of the
    highest row of populations leaves the place above the center of its line to the population (rule 18) and takes it only last"""
    ax = dr.ax
    r = ax.figure.canvas.get_renderer()
    to_data = ax.transData.inverted()
    segments, obstacles = _arrow_points(dr), _obstacles(dr)
    kets, dr.kets = dr.kets, {}
    placed = _texts_placed(dr, r) + [t.get_window_extent(r) for t in dr.tag_texts.values()]
    for l, txt in kets.items():
        cx, cy = ax.transData.transform((l.m, dr.y[l]))
        half = ax.transData.transform((l.m + HALF_WIDTH, dr.y[l]))[0] - cx
        below = min([t.get_window_extent(r).y0 for t in dr.ground_tags.get(l, [])] + [cy - 4]) - 2
        if l.block == "excited":
            candidates = [(cx, cy + 4, "center", "bottom"), (cx + half + 2, cy + 3, "left", "bottom"), (cx - half - 2, cy + 3, "right", "bottom"),
                          (cx, cy - 6, "center", "top"), (cx + half + 2, cy - 3, "left", "top"), (cx - half - 2, cy - 3, "right", "top"),
                          (cx + half + 3, cy, "left", "center"), (cx - half - 3, cy, "right", "center"), (cx, cy - 13, "center", "top")]
            if dr.populations is not None and (l.block, l.F) == _top_level(dr):   # the place above the center is that of the population
                candidates = candidates[3:] + candidates[1:3] + candidates[:1]       # of the sublevel (rule 18)
        else:
            candidates = [(cx, below, "center", "top"), (cx + half + 2, cy - 3, "left", "top"), (cx - half - 2, cy - 3, "right", "top"),
                          (cx + half + 3, cy, "left", "center"), (cx - half - 3, cy, "right", "center"), (cx, cy + 4, "center", "bottom"),
                          (cx, cy - 13, "center", "top"), (cx + half + 2, cy + 3, "left", "bottom"), (cx - half - 2, cy + 3, "right", "bottom")]
        if dr.outlines and l.block == "excited":     # rule 21: beside the line, clear of the outlines of the annotations next to it
            lift = [k_ * _px(ax) for k_ in (2.0, 3.5, 5.0)]
            candidates += [(cx + s * (half + 2), cy + 3 + dy, "left" if s > 0 else "right", "bottom") for dy in lift for s in (1, -1)]
            candidates += [(cx + s * (half + 2), cy - 3 - dy, "left" if s > 0 else "right", "top") for dy in lift for s in (1, -1)]
            for key, o in dr.outlines.items():        # just outside the outline that encloses the sublevel, above or below it
                if l in _group_levels(dr, key):
                    q = _poly(o["patch"])
                    band = (0.5 * style.outline_width() + style.ANNOTATION_GAP_PT) * _px(ax) + 2.0
                    for y, va in ((q[:, 1].max() + band, "bottom"), (q[:, 1].min() - band, "top")):
                        candidates += [(cx, y, "center", va), (cx + half, y, "left", va), (cx - half, y, "right", va)]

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


def _hard_boxes(dr):
    """the display boxes that no population may cover: the lines of the sublevels, light-shifted and light-free, their shading in a dark
    state, the dotted hyperfine levels, the bars of the virtual levels and the markers of the resonances"""
    ax = dr.ax
    return [_line_box(ax, line) for l in dr.levels for line in dr.lines[l]] + [_line_box(ax, line) for line in dr.bare.values()] + \
        [_line_box(ax, bar) for bar in dr.bars.values()] + [_line_box(ax, halo) for halo in dr.halos.values()] + \
        [_marker_box(ax, m[1]) for m in dr.markers]


def _reach(box, x, y):
    """the distance in pixels from the display point (x, y) to the box"""
    return np.hypot(max(box.x0 - x, x - box.x1, 0.0), max(box.y0 - y, y - box.y1, 0.0))


def _at_line(dr, l, box):
    """whether the box stands at the line of the sublevel l: a third of its width, or half the line, within the span of the line"""
    x0 = dr.ax.transData.transform((l.m - HALF_WIDTH, dr.y[l]))[0]
    x1 = dr.ax.transData.transform((l.m + HALF_WIDTH, dr.y[l]))[0]
    return min(box.x1, x1) - max(box.x0, x0) >= min(box.width / 3.0, 0.5 * (x1 - x0)) - 1e-9


def _top_level(dr):
    """(block, F) of the excited hyperfine level of highest energy, whose populations form the highest row (rule 18)"""
    exc = {l.F for l in dr.levels if l.block == "excited"}
    return ("excited", max(exc, key=lambda F: np.mean([dr.y[l] for l in dr.levels if (l.block, l.F) == ("excited", F)])))


def _place_populations(dr, top=False):
    """rule 18: the population of every sublevel in small gray figures, the highest row (top) or every other one, those of one hyperfine level
    in one row: for a ground level above its lines, or else under the tags of its arrows, and for an excited level below its lines, or else
    above them, or else further out in steps of half a figure; each figure beside the arrows that leave or reach the center of its sublevel,
    within POP_REACH_PX of that center and at its line (_at_line), off the lines, the dotted hyperfine levels, the bars of the virtual
    levels and the texts, and half a figure from the other figures of its row. The highest row (_top_level) stands above its lines, each
    figure centered on its sublevel, raised in steps of an eighth of a figure until it is free, within POP_REACH_TOP_PX of the center, the
    first free one whatever arrows cross it; it is placed before the tags and the kets, which keep off it. Of the other rows, the first that
    crosses no arrow, or else the one of least cost"""
    ax = dr.ax
    r = ax.figure.canvas.get_renderer()
    to_data = ax.transData.inverted()
    segments, hard = _arrow_points(dr), _hard_boxes(dr)
    placed = _texts_placed(dr, r, kets=not top) + [t.get_window_extent(r) for t in dr.tag_texts.values()]
    off = 0.5 * HALO_PT * _px(ax) + 2.0                 # from the center of the line, beside the arrows and their shading
    groups = {}
    for l in sorted(dr.levels, key=lambda l: (l.block != "ground", l.F, l.m)):
        key = (l.block, l.F, l.m)
        if key not in dr.populations:
            _refuse(18, "the population of %s is not given" % _ket(l.F, l.m, l.block == "excited"))
        groups.setdefault((l.block, l.F), []).append(l)

    def place(txt, x, y, ha, va):
        txt.set_ha(ha)
        txt.set_va(va)
        txt.set_position(tuple(to_data.transform((x, y))))
        return txt.get_window_extent(r)
    for (blk, F), ls in groups.items():
        if ((blk, F) == _top_level(dr)) != top:
            continue
        # a white outline around the glyphs keeps a figure legible where an arrow passes under it, when no row is free of arrows
        texts = {l: ax.text(0, 0, _population_text(dr.populations[(l.block, l.F, l.m)]), fontsize=style.TEXT_MIN_PT, color=POP_COLOR,
                            zorder=6, path_effects=[matplotlib.patheffects.withStroke(linewidth=2.5, foreground="white")]) for l in ls}
        boxes = []
        for l in ls:
            boxes += [_line_box(ax, line) for line in dr.lines[l]] + ([_line_box(ax, dr.halos[l])] if l in dr.halos else [])
        # clear of the sublevels, of their light-free lines and shadings, and of the dotted hyperfine level when that runs next to them
        dotted = _line_box(ax, dr.bare[(blk, F)])
        if abs(0.5 * (dotted.y0 + dotted.y1) - 0.5 * (boxes[0].y0 + boxes[0].y1)) < 10.0:
            boxes.append(dotted)
        up, down = max(b.y1 for b in boxes) + 0.5, min(b.y0 for b in boxes) - 0.5
        tags = [t.get_window_extent(r) for l in ls for t in dr.ground_tags.get(l, [])]
        under = min(b.y0 for b in tags) - 2.0 if tags else down
        step = 0.5 * place(texts[ls[0]], 0.0, 0.0, "left", "bottom").height
        # a row next to the lines puts each figure beside the arrows that leave or reach the center of its sublevel; a row under the tags
        # of the arrows, or one further out, centers it under its sublevel
        top = (blk, F) == _top_level(dr)
        if top:                     # the highest row: centered on the sublevels, above them, raised and never moved sideways
            rows = [(up + k_ * step / 4.0, "bottom", False) for k_ in range(0, 64)]
        elif blk == "ground":
            rows = [(up, "bottom", True), (under, "top", not tags)]
            rows += [row for k_ in range(1, 7) for row in ((up + k_ * step, "bottom", False), (under - k_ * step, "top", False))]
        else:
            rows = [(down, "top", True), (up, "bottom", True)]
            rows += [row for k_ in range(1, 7) for row in ((down - k_ * step, "top", False), (up + k_ * step, "bottom", False))]
        best = None
        for y, va, beside in rows:
            chosen, cost = [], 0.0
            for l in ls:
                cx, cy = ax.transData.transform((l.m, dr.y[l]))
                half = ax.transData.transform((l.m + HALF_WIDTH, dr.y[l]))[0] - cx
                pick = None
                xs = ((cx, "center"),) if top else \
                    ((cx + off, "left"), (cx - off, "right"), (cx + half + 2, "left"), (cx - half - 2, "right"), (cx, "center")) if beside \
                    else ((cx, "center"), (cx + off, "left"), (cx - off, "right"), (cx + half + 2, "left"), (cx - half - 2, "right"))
                for x, ha in xs:
                    b = place(texts[l], x, y, ha, va)
                    if _reach(b, cx, cy) > (POP_REACH_TOP_PX if top else POP_REACH_PX) - 1.0 or not _at_line(dr, l, b) or \
                            any(style._overlap(b, o) > 0 for o in hard) or \
                            any(style._overlap(b.padded(1.0), o) > 0 for o in placed) or \
                            any(style._overlap(b.padded(step), c[1]) > 0 for c in chosen):          # the figures of a row stay apart
                        continue
                    c_ = _crossing(b, segments)
                    if pick is None or c_ < pick[0] - 1e-9:
                        pick = (c_, x, ha, b)
                    if c_ == 0.0:
                        break
                if pick is None:
                    break
                chosen.append(((l, pick[1], pick[2]), pick[3]))
                cost += pick[0]
            else:
                if best is None or cost < best[0] - 1e-9:
                    best = (cost, y, va, [c[0] for c in chosen])
                if cost == 0.0 or top:      # the highest row: the first that is free, the nearest to its sublevels, over the arrows
                    break
        if best is None:
            _refuse(18, "no free row for the populations of %s" % ("5S₁/₂ F = %d" % F if blk == "ground" else "5P₁/₂ F′ = %d" % F))
        _, y, va, picks = best
        for l, x, ha in picks:
            placed.append(place(texts[l], x, y, ha, va))
            dr.pop_texts[l] = texts[l]


# the annotations, rule 21 -------------------------------------------------------------------------------------------------------------------
def _named_arrows(dr, n, paths):
    """the drawn transitions of the paths (tone, (F, m) or None, F') of the annotation n, None standing for every ground sublevel from which
    the tone is near resonance, not for those of its far transitions (rule 3), which a path names by their sublevel; refused for a path that
    the scheme does not draw"""
    out = []
    for name, g, Fe in paths:
        these = [a for a in dr.arrows if dr.tones[a.tone].name == name and ((g is None and a.band == 0) or (g is not None and (a.g.F, a.g.m) ==
                                                                                                          tuple(g))) and a.e.F == Fe]
        if not these:
            _refuse(21, "the annotation %r names arrows that the scheme does not draw" % n.label)
        out += these
    return out


def _groups(dr, n):
    """the keys of the groups that the annotation n outlines: ("sublevels", block, F, ms) for each group of sublevels and for each run of
    consecutive m among the sublevels at which the transitions of its arrows end, and ("tips", paths) for each set of coinciding tips of the
    arrows of its tips; refused without a label, or for sublevels or arrows that the scheme does not draw"""
    if not isinstance(n.label, str) or not n.label.strip():
        _refuse(21, "an annotation has no label")
    keys = []
    for block, F, ms in n.sublevels:
        have = {l.m for l in dr.levels if (l.block, l.F) == (block, F)}
        if not ms or not set(ms) <= have:
            _refuse(21, "the annotation %r names a sublevel that the scheme does not draw" % n.label)
        keys.append(("sublevels", block, F, tuple(sorted(set(ms)))))
    ends = {}
    for a in _named_arrows(dr, n, n.arrows):              # where the transitions end: their excited sublevels, in runs of consecutive m
        ends.setdefault(a.e.F, set()).add(a.e.m)
    for F, ms in sorted(ends.items()):
        run = []
        for m in sorted(ms):
            if run and m != run[-1] + 1:
                keys.append(("sublevels", "excited", F, tuple(run)))
                run = []
            run.append(m)
        keys.append(("sublevels", "excited", F, tuple(run)))
    mine = {_path(a): a for a in _named_arrows(dr, n, n.tips)}
    if mine:
        tips = sorted(mine, key=lambda p: tuple(dr.ax.transData.transform(mine[p].tip)))
        group = [tips[0]]
        for p in tips[1:]:                       # the tips that coincide on the page, within a point, share one outline
            if np.hypot(*(dr.ax.transData.transform(mine[p].tip) - dr.ax.transData.transform(mine[group[-1]].tip))) < _px(dr.ax):
                group.append(p)
            else:
                keys.append(("tips", tuple(group)))
                group = [p]
        keys.append(("tips", tuple(group)))
    if not keys:
        _refuse(21, "the annotation %r outlines nothing" % n.label)
    return keys


def _group_levels(dr, key):
    """the sublevels of a group of sublevels"""
    return [l for l in dr.levels if key[0] == "sublevels" and (l.block, l.F) == key[1:3] and l.m in key[3]]


def _group_tips(dr, key):
    """the first arrow of each path of a group of tips"""
    first = {}
    for a in dr.arrows:
        first.setdefault(_path(a), a)
    return [first[p] for p in key[1]] if key[0] == "tips" else []


def _group_name(key):
    if key[0] == "sublevels":
        return ", ".join(_ket(key[2], m, key[1] == "excited") for m in key[3])
    return "the tips of %d arrows" % len(key[1])


def _poly(patch):
    """the vertices of a patch in display coordinates"""
    return patch.get_transform().transform(patch.get_xy())


def _marker_box(ax, mk):
    """the display box of the marker of a resonance, its outline included"""
    x, y = ax.transData.transform(np.column_stack(mk.get_data()))[0]
    h = 0.5 * (mk.get_markersize() + mk.get_markeredgewidth()) * _px(ax)
    return matplotlib.transforms.Bbox([[x - h, y - h], [x + h, y + h]])


def _core_box(dr, key):
    """the display box of what the outline of the group key encloses: the lines of its sublevels, light-free and light-shifted, with their
    shading, or the bars of the virtual levels of its tips; widened to every bar of a virtual level and every marker of a resonance that the
    outline would otherwise cut"""
    ax = dr.ax
    if key[0] == "sublevels":
        ls = _group_levels(dr, key)
        boxes = [_line_box(ax, line) for l in ls for line in dr.lines[l]] + [_line_box(ax, dr.halos[l]) for l in ls if l in dr.halos]
    else:
        boxes = [_line_box(ax, dr.bars[_bar_key(a)]) for a in _group_tips(dr, key)]
    box = matplotlib.transforms.Bbox.union(boxes)
    extra = [_line_box(ax, b) for b in dr.bars.values()] + [_marker_box(ax, m[1]) for m in dr.markers]
    pad = OUTLINE_PAD_PT * _px(ax)
    for _ in range(4):
        box = matplotlib.transforms.Bbox.union([box] + [b for b in extra if style._overlap(b, box.padded(pad)) > 0])
    return box


def _outline_bands(dr):
    """the display boxes along the outlines of the annotations that a text placed after them keeps off (_bands)"""
    return _bands(dr.ax, [o["patch"] for o in dr.outlines.values()])


def _bands(ax, patches):
    """the display boxes along the outlines patches that a text placed after them keeps off: the two straight sides and the two round ends
    of each, as wide as its line and ANNOTATION_GAP_PT on either side"""
    out = []
    w = (0.5 * style.outline_width() + style.ANNOTATION_GAP_PT) * _px(ax)
    for o in patches:
        (x0, y0), (x1, y1) = _poly(o).min(0), _poly(o).max(0)
        rr = 0.5 * min(x1 - x0, y1 - y0)
        out += [matplotlib.transforms.Bbox(b) for b in ([[x0 + rr, y1 - w], [x1 - rr, y1 + w]], [[x0 + rr, y0 - w], [x1 - rr, y0 + w]],
                                                        [[x0 - w, y0 - w], [x0 + rr, y1 + w]], [[x1 - rr, y0 - w], [x1 + w, y1 + w]])]
    return out


def _outline_floors(dr, l):
    """the display heights of the lower edges of the outlines around sublevels of the ground hyperfine level of l, under which its tags
    stand"""
    w = 0.5 * style.outline_width() * _px(dr.ax)
    return [_poly(o["patch"])[:, 1].min() - w for key, o in dr.outlines.items() if key[0] == "sublevels" and key[1:3] == (l.block, l.F)
            and l.block == "ground"]


def _outline_hits(dr, key, poly, texts):
    """what the outline poly of the group key would touch: the display boxes of the texts (with the bands of the outlines already drawn), the
    lines of the sublevels outside its group, and the outlines already drawn, inside or near it"""
    ax = dr.ax
    px = _px(ax)
    w = (0.5 * style.outline_width() + style.ANNOTATION_GAP_PT) * px
    path = Path(poly)
    mine = set(_group_levels(dr, key))
    hits = [b for b in texts if path.intersects_bbox(b.padded(w), filled=False)]
    hits += [b for l in dr.levels if l not in mine for b in [_line_box(ax, line) for line in dr.lines[l]] +
             ([_line_box(ax, dr.halos[l])] if l in dr.halos else []) if path.intersects_bbox(b.padded(w), filled=True)]
    for o in dr.outlines.values():
        q = _poly(o["patch"])
        if Path(q).contains_point(poly[0]) or path.contains_point(q[0]):
            hits.append(matplotlib.transforms.Bbox([q.min(0), q.max(0)]))
    return hits


def _place_outlines(dr):
    """rule 21: one dashed outline for each group of the annotations, a stadium OUTLINE_PAD_PT around what it encloses (_core_box). On a
    side where it would touch a text, a sublevel outside its group or another outline, it narrows in steps of a quarter point, down to
    OUTLINE_PAD_MIN_PT; refused if that is not enough"""
    ax, fig = dr.ax, dr.ax.figure
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    px = _px(ax)
    for key in dict.fromkeys(k for keys in dr.groups for k in keys):          # each group once, in the order of the annotations
        core = _core_box(dr, key)
        texts = _texts_placed(dr, r, kets=False)
        pads = np.full(4, OUTLINE_PAD_PT * px)                               # left, bottom, right, top
        while True:
            poly = style.stadium(core.x0 - pads[0], core.y0 - pads[1], core.x1 + pads[2], core.y1 + pads[3])
            hits = _outline_hits(dr, key, poly, texts)
            if not hits:
                break
            for b in hits:                                                   # narrow the side that faces what it touches
                beyond = np.array([core.x0 - b.x1, core.y0 - b.y1, b.x0 - core.x1, b.y0 - core.y1])
                if beyond.max() < -0.5 * min(b.width, b.height):
                    _refuse(21, "the outline of %s cannot keep off what lies on its sublevels" % _group_name(key))
                pads[int(np.argmax(beyond))] -= 0.25 * px
            if pads.min() < OUTLINE_PAD_MIN_PT * px - 1e-9:
                _refuse(21, "no room for the outline of %s" % _group_name(key))
        dr.outlines[key] = dict(patch=style.outline(ax, poly))


def _scheme_texts(dr):
    """every text of the scheme: the tags, the names and the cuts, the scale, the kets, the panel label and the settings, the populations,
    and the labels of the block arrows"""
    return list(dr.tag_texts.values()) + dr.name_texts + [c["text"] for c in dr.cuts] + [dr.scale[1]] + list(dr.kets.values()) + \
        [dr.panel_label] + [t for row in dr.ground_tags.values() for t in row] + list(dr.pop_texts.values()) + \
        ([dr.header] if dr.header is not None else []) + [m["name"] for m in dr.marks]


def _label_lines(label):
    """the label in one to four lines (core.style.label_lines)"""
    return style.label_lines(label)


def _arrow_lines(dr):
    """the arrows of the scheme as straight lines in display coordinates, (start, tip, half width in pixels), one per path, their shading
    included"""
    out, seen = [], set()
    for a in dr.arrows:
        if _path(a) not in seen:
            seen.add(_path(a))
            half = 0.5 * (HALO_PT if _path(a) in dr.path_halos else a.patch.get_linewidth()) * _px(dr.ax) + 0.5
            out.append((dr.ax.transData.transform(a.start), dr.ax.transData.transform(a.tip), half))
    return out


def _polygon_line_distance(poly, a, b):
    """the least distance from the closed polygon poly to the segment a-b, zero where they meet or the segment is inside (display)"""
    seg = np.array([a, b], float)
    if Path(poly).intersects_path(Path(seg), filled=True):
        return 0.0
    return min(style._segment_distance(seg, poly), style._segment_distance(poly, seg))


def _approaches(poly):
    """the places on a stadium (display) at which a block arrow may point, each (point, direction): its two ends, the four corners of its
    round ends, and points along its straight sides, from straight above and below and at 30 degrees from the vertical"""
    (x0, y0), (x1, y1) = poly.min(0), poly.max(0)
    rr, cy, c = 0.5 * min(x1 - x0, y1 - y0), 0.5 * (y0 + y1), np.sqrt(0.5)
    out = [((x0, cy), (1.0, 0.0)), ((x1, cy), (-1.0, 0.0))]
    for cx, sx in ((x0 + rr, -1), (x1 - rr, 1)):
        for sy in (1, -1):
            out.append(((cx + sx * rr * c, cy + sy * rr * c), (-sx * c, -sy * c)))
    for f in (0.5, 0.3, 0.7, 0.12, 0.88):
        x = x0 + rr + f * max(x1 - x0 - 2 * rr, 0.0)
        for y, sy in ((y1, 1), (y0, -1)):
            out += [((x, y), (0.0, -sy)), ((x, y), (0.5, -0.866 * sy)), ((x, y), (-0.5, -0.866 * sy))]
    return out


def _place_marks(dr):
    """rule 21: for each annotation, a block arrow that points at one of its outlines from free space, with its label beside its tail. The
    places tried run over its outlines, those it owns alone first, their approaches (_approaches), the distances TIP_GAP_PT, the shaft of
    the arrow straight or, only where that crosses fewer arrows, lines and markers than every straight arrow, on a gentle arc to its right
    or to its left (core.style.BENDS and block_polygon), and the label behind the tail or beside it, in one to four
    lines (_label_lines). Of the places at which the arrow and its label stay inside the
    axes and cover no text, no outline and no other block arrow, the one taken crosses the fewest arrows, lines and markers, then is
    straight, then has the fewest of them and of the texts within CLEAR_PT, and is the first of those in this order"""
    ax, fig = dr.ax, dr.ax.figure
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    px = _px(ax)
    inv = ax.transData.inverted()
    frame = ax.get_window_extent(r).padded(-px)
    w, gap, near = 0.5 * style.outline_width() * px, style.ANNOTATION_GAP_PT * px, CLEAR_PT * px
    rim, blur = 0.5 * style.BLOCK_EDGE_PT * px, style.SHADOW_BLUR_PT * px
    segments, lines = _arrow_points(dr), _arrow_lines(dr)
    obstacles = _obstacles(dr) + [(_marker_box(ax, m[1]), 3.0) for m in dr.markers]
    owners = {}
    for keys in dr.groups:
        for key in set(keys):
            owners[key] = owners.get(key, 0) + 1
    probe = ax.text(0, 0, "", fontsize=style.ANNOTATION_PT, fontweight="bold", multialignment="center")
    sizes = {}

    def crowding(path, poly, box, margin, outlines):
        """what the arrow (path, poly) and its label (box) cross, or come within margin of: arrows, lines, markers, texts and outlines"""
        out = _crossing(box.padded(margin), segments) + sum(c for o, c in obstacles if style._overlap(box.padded(margin), o) > 0)
        out += sum(0.2 + half for a, b, half in lines if _polygon_line_distance(poly, a, b) < half + margin)
        out += sum(c for o, c in obstacles if path.intersects_bbox(o.padded(margin), filled=True))
        if margin > 0:              # a text near the label or the arrow weighs more than a line: it would read as part of the label
            out += sum(3.0 for b in texts if style._overlap(box.padded(margin), b) > 0 or path.intersects_bbox(b.padded(margin), filled=True))
            out += sum(1.0 for q in outlines if Path(q).intersects_bbox(box.padded(margin + w), filled=False))
        return out
    for k_, n in enumerate(dr.annotations):
        texts = [t.get_window_extent(r) for t in _scheme_texts(dr)]
        outlines = [_poly(o["patch"]) for o in dr.outlines.values()]
        arrows = [_poly(m["patch"]) for m in dr.marks]
        best = None
        order = 0
        for bends in style.BENDS:           # a straight arrow, and one on a gentle arc only where it crosses less than any straight one
            if best is not None and best[0][0] == 0:
                break
            for key in sorted(dict.fromkeys(dr.groups[k_]), key=lambda key: owners[key] > 1):
                target = _poly(dr.outlines[key]["patch"])
                others = [q for q in outlines if not np.array_equal(q, target)]
                for (P, d), tip_gap, bend, beside, label in ((a, g_, s_, b, t) for a in _approaches(target) for g_ in TIP_GAP_PT
                                                             for s_ in bends for b in (0, 1, -1) for t in _label_lines(n.label)):
                    order += 1
                    d = np.array(d) / np.hypot(*d)
                    tip = np.array(P) - (w + tip_gap * px) * d
                    poly = style.block_polygon(tip, d, px, bend=bend)
                    path, shade = Path(poly), Path(style.shadow_polygon(poly, px))
                    if not style.reach_inside(poly, px, frame) or \
                            any(path.intersects_bbox(b.padded(gap + rim), filled=True) or
                                shade.intersects_bbox(b.padded(gap + blur), filled=True) for b in texts):
                        continue
                    edge = style._dense(poly, px)
                    if any(style.bounds_near(poly, q, w + rim + gap) and (style._segment_distance(edge, q) < w + rim + gap or
                                                                     Path(q).contains_point(tip)) for q in outlines) or \
                            any(style.bounds_near(poly, q, 0.0) and path.intersects_path(Path(q), filled=True) for q in arrows):
                        continue
                    x, y, ha, va = style.name_place(poly, px, beside)
                    box = style.label_box(probe, r, inv, sizes, label, x, y, ha, va)
                    if not (frame.x0 <= box.x0 and box.x1 <= frame.x1 and frame.y0 <= box.y0 and box.y1 <= frame.y1) or \
                            any(style._overlap(box.padded(1.0), b) > 0 for b in texts) or path.intersects_bbox(box.padded(gap + rim), filled=True) or \
                            shade.intersects_bbox(box.padded(gap + blur), filled=True) or \
                            any(Path(q).intersects_bbox(box.padded(w + gap), filled=False) or Path(q).contains_point(box.p0) for q in outlines) or \
                            any(Path(q).intersects_bbox(box.padded(gap), filled=True) for q in arrows):
                        continue
                    cost = crowding(path, poly, box, 0.0, others)
                    if best is not None and cost > best[0][0]:
                        continue
                    score = (cost, int(bend != 0), crowding(path, poly, box, near, others), order)
                    if best is None or score < best[0]:
                        best = (score, key, tip, d, beside, label, bend)
                    if score[:3] == (0.0, 0, 0.0):          # nothing is crossed and nothing is near: no later place does better
                        break
                if best is not None and best[0][:3] == (0.0, 0, 0.0):
                    break
        if best is None:
            _refuse(21, "no free place for the block arrow of %r" % n.label)
        _, key, tip, d, beside, label, bend = best
        patch, name = style.block_arrow(ax, tip, d, label, beside, bend=bend)
        dr.marks.append(dict(patch=patch, name=name, key=key))
    probe.remove()


def _zoom_target(dr, panel, kind):
    """the closed polygon (display) around what a zoom mark names in its panel: the arrow of the Stark shift, from the light-free to the
    shifted mean of the sublevels, or the sublevels themselves, whose ladder is the Zeeman splitting"""
    ax = panel["ax"]
    px = _px(ax)
    ls = panel["levels"]
    bare = ls[0].E_bare
    if kind == "stark":
        x = min(l.m for l in dr.levels) - ZOOM_STARK_X
        (x0, y0), (x1, y1) = ax.transData.transform([(x, float(np.mean([l.E_free - bare for l in ls]))), (x, float(np.mean([l.E - bare for l in ls])))])
        return style.stadium(x0 - 5 * px, min(y0, y1) - 4 * px, x1 + 5 * px, max(y0, y1) + 4 * px)
    boxes = [_line_box(ax, panel["lines"][l][0]) for l in ls]
    b = matplotlib.transforms.Bbox.union(boxes)
    return style.stadium(b.x0 - 3 * px, b.y0 - 4 * px, b.x1 + 3 * px, b.y1 + 4 * px, radius=4 * px)


def _zoom_keys(dr, panel):
    """rule 21: the groups of the annotations that also appear in the panel of the zoom column, {key: (sublevels, tags)}: a group of
    sublevels of the hyperfine level of the panel, with its sublevels, and a group of tips whose virtual levels the panel draws, with their
    tags"""
    out = {}
    tag_of = {_path(a): t for t, a in _first(dr).items()}
    for key in dict.fromkeys(k_ for keys in dr.groups for k_ in keys):
        if key[0] == "sublevels" and key[1:3] == (panel["block"], panel["F"]):
            out[key] = ([l for l in panel["levels"] if l.m in key[3]], [])
        elif key[0] == "tips" and all(tag_of[p_] in panel["bars"] for p_ in key[1]):
            out[key] = ([], [tag_of[p_] for p_ in key[1]])
    return out


def _zoom_core(panel, ls, tags):
    """what the outline of a group encloses in a panel of the zoom, as (display box, obstacles): the light-shifted lines of its sublevels
    ls with the height of their shading, or the bars of its virtual levels tags, widened to every bar of a virtual level that the outline would otherwise
    cut and to the light-free line of a sublevel of the group that it would touch; the obstacles are [(display box, margin in pixels)] that
    the outline keeps off: the lines of the other sublevels, light-free and light-shifted, by the half width of the outline and
    ANNOTATION_GAP_PT, their shading by the half width of its red dashes, the light-free lines of the group that lie beyond it, and the arrow of the
    Stark shift"""
    ax = panel["ax"]
    px = _px(ax)
    w = (0.5 * style.outline_width() + style.ANNOTATION_GAP_PT) * px
    lines = [_line_box(ax, panel["lines"][l][0]) for l in ls]
    halos = [(_line_box(ax, panel["lines"][l][0]), _line_box(ax, panel["halos"][l])) for l in ls if l in panel["halos"]]
    # the shading of a sublevel of a dark state with its height, and its round ends where there is room for them (_zoom_outlines)
    core = matplotlib.transforms.Bbox.union(lines + [matplotlib.transforms.Bbox([[a.x0, h.y0], [a.x1, h.y1]]) for a, h in halos] +
                                            [_line_box(ax, panel["bars"][t]) for t in tags])
    bars, gray = [_line_box(ax, b) for b in panel["bars"].values()], [_line_box(ax, panel["lines"][l][1]) for l in ls]
    for _ in range(4):
        core = matplotlib.transforms.Bbox.union([core] + [b for b in bars if style._overlap(b, core.padded(OUTLINE_PAD_PT * px)) > 0] +
                                                [b for b in gray if style._overlap(b, core.padded(OUTLINE_PAD_PT * px + w)) > 0])
    obstacles = [(_line_box(ax, line), w) for l in panel["levels"] if l not in ls for line in panel["lines"][l]]
    obstacles += [(_line_box(ax, panel["halos"][l]), 0.5 * style.OUTLINE_PT * px) for l in panel["halos"] if l not in ls]
    obstacles += [(b, w) for b in gray if style._overlap(b, core) <= 0]
    if panel.get("stark") is not None:              # the arrow of the Stark shift, with its head
        (x0, y0), (x1, y1) = ax.transData.transform(np.array(panel["stark"]._posA_posB, float))
        half = panel["stark"].head_size()[1] * px
        obstacles.append((matplotlib.transforms.Bbox([[min(x0, x1) - half, min(y0, y1)], [max(x0, x1) + half, max(y0, y1)]]), w))
    return core, obstacles


def _zoom_hits(panel, poly, obstacles, texts, drawn):
    """what the outline poly in a panel of the zoom would touch: the obstacles of its group (_zoom_core), the display boxes of the texts,
    the frame of the energy scale and the axis of m, which it keeps twice ANNOTATION_GAP_PT off, and the outlines already drawn, inside or
    near it"""
    ax = panel["ax"]
    w = (0.5 * style.outline_width() + style.ANNOTATION_GAP_PT) * _px(ax)
    path = Path(poly)
    hits = [b for b in texts if path.intersects_bbox(b.padded(w), filled=False)]
    hits += [b for b, m in obstacles if path.intersects_bbox(b.padded(m), filled=True)]
    frame = ax.get_window_extent()
    spines = [matplotlib.transforms.Bbox([[frame.x1 - 0.5, frame.y0], [frame.x1 + 0.5, frame.y1]])]
    if ax.spines["bottom"].get_visible():                     # the axis of m, under the lowest panel
        spines.append(matplotlib.transforms.Bbox([[frame.x0, frame.y0 - 0.5], [frame.x1, frame.y0 + 0.5]]))
    hits += [b for b in spines if path.intersects_bbox(b.padded(w + style.ANNOTATION_GAP_PT * _px(ax)), filled=True)]
    for o in drawn:
        q = _poly(o)
        if Path(q).contains_point(poly[0]) or path.contains_point(q[0]) or style._segment_distance(style._dense(q, _px(ax)), poly) < 2 * w:
            hits.append(matplotlib.transforms.Bbox([q.min(0), q.max(0)]))
    return hits


def _zoom_outlines(dr, panel, texts):
    """rule 21: the outline in the panel of the zoom of each group of the annotations that appears there (_zoom_keys), {key: outline}: a
    rectangle OUTLINE_PAD_PT around what it encloses (_zoom_core), rounded at its corners by ZOOM_ROUND_PT. On a side where it would touch a text, an obstacle, the frame of the energy
    scale or another outline, it narrows in steps of a quarter point, down to OUTLINE_PAD_MIN_PT; refused if that is not enough"""
    ax = panel["ax"]
    px = _px(ax)
    out = {}
    for key, (ls, tags) in _zoom_keys(dr, panel).items():
        core, obstacles = _zoom_core(panel, ls, tags)
        pads = np.full(4, OUTLINE_PAD_PT * px)                               # left, bottom, right, top
        while True:                     # a rectangle rounded at its corners, which holds the corners of a staircase of Zeeman sublevels
            poly = style.stadium(core.x0 - pads[0], core.y0 - pads[1], core.x1 + pads[2], core.y1 + pads[3], radius=ZOOM_ROUND_PT * px)
            hits = _zoom_hits(panel, poly, obstacles, texts, list(out.values()))
            if not hits:
                break
            for b in hits:                                                   # narrow the side that faces what it touches
                beyond = np.array([core.x0 - b.x1, core.y0 - b.y1, b.x0 - core.x1, b.y0 - core.y1])
                if beyond.max() < -0.5 * min(b.width, b.height):
                    _refuse(21, "the outline of %s in the zoom cannot keep off what lies on its sublevels" % _group_name(key))
                pads[int(np.argmax(beyond))] -= 0.25 * px
            if pads.min() < OUTLINE_PAD_MIN_PT * px - 1e-9:
                _refuse(21, "no room for the outline of %s in the zoom" % _group_name(key))
        out[key] = style.outline(ax, poly)
    return out


def _place_zoom_marks(dr):
    """rule 21: each zoom mark outlined in the panel of its hyperfine level, with its block arrow in the free space of that panel
    (core.style.annotate); then, in each panel, a block arrow for each annotation with an outline there, pointing at one of its outlines in
    the panel, where one fits"""
    dr.zoom_drawn, drawn, dr.zoom_arrows = [], [], []
    for block, F, kind, label in dr.zoom_marks:          # every outline first, then the block arrows, which keep off all of them
        panel = next((p for p in dr.zoom["panels"] if (p["block"], p["F"]) == (block, F)), None)
        if panel is None or kind not in ("stark", "zeeman"):
            _refuse(21, "the zoom mark %r names no panel or no shift of the zoom column" % label)
        drawn.append((panel, style.outline(panel["ax"], _zoom_target(dr, panel, kind)), label))
    for panel, o, label in drawn:
        try:
            dr.zoom_drawn.append(style.annotate(panel["ax"], [], label, drawn=[o]))
        except style.FigureError as err:
            _refuse(21, str(err))
    for i, panel in enumerate(dr.zoom["panels"]):
        for k_, (n, keys) in enumerate(zip(dr.annotations, dr.groups)):
            mine = [panel["outlines"][key] for key in dict.fromkeys(keys) if key in panel.get("outlines", {})]
            if not mine:
                continue
            try:
                _, arrow, name = style.annotate(panel["ax"], [], n.label, drawn=mine, free=True)
            except style.FigureError:
                continue                        # no free place in this panel: its outlines stand alone, named by the arrow of (a)
            dr.zoom_arrows.append(dict(panel=i, annotation=k_, patch=arrow, name=name))


def _check_zoom_annotations(dr, r):
    """rule 21: each group of the annotations that also appears in a panel of the zoom column (_zoom_keys) has its outline in that panel,
    which encloses its sublevels, light-free and light-shifted, or its virtual levels, and no other sublevel, and the panel outlines nothing
    else; each block arrow of the zoom column carries the label of its annotation and points at one of its outlines in its panel; and no
    annotation covers a text of the figure or comes near another (core.style.annotation_problems)"""
    for panel in dr.zoom["panels"]:
        ax = panel["ax"]
        drawn, want = panel.get("outlines", {}), _zoom_keys(dr, panel)
        name = panel["label"].get_text()
        for key, (ls, tags) in want.items():
            o = drawn.get(key)
            if o is None or o not in ax.patches or not o.get_visible() or o.get_gid() != style.GID_OUTLINE:
                _refuse(21, "the zoom panel %s does not outline %s, which the scheme outlines" % (name, _group_name(key)))
            path = Path(_poly(o))
            for l in panel["levels"]:
                boxes = [_line_box(ax, line) for line in panel["lines"][l]]
                corners = [np.array([b.p0, b.p1, (b.x0, b.y1), (b.x1, b.y0)]) for b in boxes]
                if l in ls and (not path.contains_points(corners[0]).all() or
                                not (path.contains_points(corners[1]).all() or not path.intersects_bbox(boxes[1], filled=False))):
                    _refuse(21, "the outline of %s in the zoom panel %s does not enclose %s" % (_group_name(key), name,
                                                                                               _ket(l.F, l.m, l.block == "excited")))
                if l not in ls and any(path.intersects_bbox(b, filled=True) for b in boxes):
                    _refuse(21, "the outline of %s in the zoom panel %s encloses %s, which its annotation does not name"
                            % (_group_name(key), name, _ket(l.F, l.m, l.block == "excited")))
            for t in tags:
                bar = panel["bars"][t]
                if not path.contains_point(ax.transData.transform((np.mean(bar.get_xdata()), bar.get_ydata()[0]))):
                    _refuse(21, "the outline of %s in the zoom panel %s does not enclose its virtual levels" % (_group_name(key), name))
        if set(drawn) - set(want):
            _refuse(21, "the zoom panel %s outlines what the scheme does not" % name)
    px = _px(dr.ax)
    w = 0.5 * style.outline_width() * px
    for m in dr.zoom_arrows:
        panel, n = dr.zoom["panels"][m["panel"]], dr.annotations[m["annotation"]]
        p_, t = m["patch"], m["name"]
        if p_.axes is not panel["ax"] or getattr(p_, "annotation_name", None) is not t or not _same(t.get_text(), n.label) or \
                not t.get_visible():
            _refuse(21, "a block arrow of the zoom column does not carry the label of its annotation %r" % n.label)
        v = _poly(p_)
        ray = v[0][None] + np.linspace(0.0, w + (max(TIP_GAP_PT) + 1.0) * px, 60)[:, None] * style.block_heading(v)[None]
        mine = [panel["outlines"][key] for key in dict.fromkeys(dr.groups[m["annotation"]]) if key in panel.get("outlines", {})]
        if not any(Path(_poly(o)).contains_points(ray).any() for o in mine):
            _refuse(21, "the block arrow of %r in the zoom panel %s does not point at one of its outlines" % (n.label,
                                                                                                         panel["label"].get_text()))
    fig = dr.ax.figure
    boxes = [dr.legend.get_window_extent(r)] if dr.legend is not None else []
    problems = style.annotation_problems(fig, r, style._texts(fig), boxes) + style.annotation_color_problems(fig)
    if problems:
        _refuse(21, problems[0])


def _check_zoom_marks(dr, r):
    """rule 21: every zoom mark is drawn, its outline around the arrow of the Stark shift or the sublevels of its panel, and its block
    arrow carries its label"""
    if len(dr.zoom_drawn) != len(dr.zoom_marks):
        _refuse(21, "a mark of the zoom column is not drawn")
    for (block, F, kind, label), (outlines, arrow, name) in zip(dr.zoom_marks, dr.zoom_drawn):
        panel = next(p for p in dr.zoom["panels"] if (p["block"], p["F"]) == (block, F))
        target = _zoom_target(dr, panel, kind)
        if not outlines or outlines[0].axes is not panel["ax"] or _poly(outlines[0]).shape != target.shape or \
                not np.allclose(_poly(outlines[0]), target, atol=0.5):
            _refuse(21, "the outline of the zoom mark %r is not around its shift" % label)
        if not _same(name.get_text(), label) or getattr(arrow, "annotation_name", None) is not name:
            _refuse(21, "the block arrow of the zoom mark %r does not carry its label" % label)
    fig = dr.ax.figure                                   # and, as for every annotation, the breaches core.style finds, over every text
    boxes = [dr.legend.get_window_extent(r)] if dr.legend is not None else []
    problems = style.annotation_problems(fig, r, style._texts(fig), boxes) + style.annotation_color_problems(fig)
    if problems:
        _refuse(21, problems[0])


def _annotation_entry(dr):
    """the legend entry of the annotations, the same in every figure (core.style.ANNOTATION_ENTRY), unless the drawing marks something else
    than what the chapter adds and says so (dr.annotation_meaning), as a figure of a mechanism does"""
    meaning = getattr(dr, "annotation_meaning", None)
    return style.ANNOTATION_ENTRY if not meaning else "dashed red outline and red block arrow: %s, named beside the arrow" % meaning


def _check_annotations(dr, r, with_legend):
    """rule 21: every annotation has a label and one block arrow that carries it; no annotation covers a text or the legend or comes near
    another, every block arrow is short and wide, and nothing else takes their red (core.style.annotation_problems); each group has its
    outline, which encloses its sublevels or its tips and no other sublevel; and each block arrow points at one of the outlines of its
    annotation"""
    ax = dr.ax
    px = _px(ax)
    if len(dr.groups) != len(dr.annotations) or len(dr.marks) != len(dr.annotations):
        _refuse(21, "an annotation is not drawn, or a block arrow stands for no annotation")
    for n, mark in zip(dr.annotations, dr.marks):
        p, name = mark["patch"], mark["name"]
        if not isinstance(n.label, str) or not n.label.strip():
            _refuse(21, "an annotation has no label")
        if p not in ax.patches or name not in ax.texts or getattr(p, "annotation_name", None) is not name or \
                not _same(name.get_text(), n.label) or not name.get_visible():
            _refuse(21, "the block arrow of %r does not carry its label" % n.label)
    texts = _scheme_texts(dr) + (list(dr.legend.get_texts()) if with_legend and dr.legend is not None else [])
    boxes = [dr.legend.get_window_extent(r)] if with_legend and dr.legend is not None else []
    problems = style.annotation_problems(ax.figure, r, texts, boxes) + style.annotation_color_problems(ax.figure)
    if problems:
        _refuse(21, problems[0])
    w = 0.5 * style.outline_width() * px
    for n, keys, mark in zip(dr.annotations, dr.groups, dr.marks):
        for key in keys:
            o = dr.outlines.get(key)
            if o is None or o["patch"] not in ax.patches or not o["patch"].get_visible():
                _refuse(21, "the outline of %s is not drawn" % _group_name(key))
            path = Path(_poly(o["patch"]))
            mine = set(_group_levels(dr, key))
            for l in dr.levels:
                boxes = [_line_box(ax, line) for line in dr.lines[l]]
                corners = np.array([c for b in boxes for c in (b.p0, b.p1, (b.x0, b.y1), (b.x1, b.y0))])
                if l in mine and not path.contains_points(corners).all():
                    _refuse(21, "the outline of %s does not enclose %s" % (_group_name(key), _ket(l.F, l.m, l.block == "excited")))
                if l not in mine and any(path.intersects_bbox(b, filled=True) for b in boxes):
                    _refuse(21, "the outline of %s encloses %s, which its annotation does not name" % (_group_name(key),
                                                                                                    _ket(l.F, l.m, l.block == "excited")))
            for a in _group_tips(dr, key):
                if not path.contains_point(ax.transData.transform(a.tip)):
                    _refuse(21, "the outline of %s does not enclose its tips" % _group_name(key))
        v = _poly(mark["patch"])
        tip, d = v[0], style.block_heading(v)
        ray = tip[None] + np.linspace(0.0, w + (max(TIP_GAP_PT) + 1.0) * px, 60)[:, None] * d[None]
        if not any(Path(_poly(dr.outlines[key]["patch"])).contains_points(ray).any() for key in keys):
            _refuse(21, "the block arrow of %r does not point at one of its outlines" % n.label)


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


def _check_bands(dr):
    """rules 3 and 5: the far virtual levels in their two bands beyond their cuts, never within the excited manifold. The excited block keeps
    its offset; each band has one offset, its cut, labeled with the ground hyperfine splitting, between it and the excited manifold, with
    the levels and the virtual levels near resonance on the other side; the band below stands over the optical cut; and the tip of every far
    arrow lies within its band, beyond its cut"""
    ex = [dr.y[l] + E - l.E for l in dr.levels if l.block == "excited" for E in (l.E, l.E_free, l.E_bare)]
    near = ex + [a.tip[1] for a in dr.arrows if a.band == 0]
    if abs(dr.band_offset.get(0, np.nan) - dr.excited_offset) > 1e-9:
        _refuse(3, "the virtual levels near resonance are not on the scale of the excited block")
    opt = next((c for c in dr.cuts if c["kind"] == "optical"), None)
    for band, kind in ((1, "far above"), (-1, "far below")):
        mine = [a for a in dr.arrows if a.band == band]
        cuts = [c for c in dr.cuts if c["kind"] == kind]
        if not mine:
            if cuts or band in dr.band_offset:
                _refuse(3, "a cut of a band of far virtual levels is drawn without the band")
            continue
        if len(cuts) != 1 or band not in dr.band_offset:
            _refuse(3, "the band of the far virtual levels %s 5P1/2 does not have its one cut" % ("above" if band > 0 else "below"))
        c = cuts[0]
        tips = [a.tip[1] for a in mine]
        if band > 0 and (c["y0"] < max(near) - 1e-9 or min(tips) < c["y1"] - 1e-9):
            _refuse(3, "a far arrow ends within the excited manifold, short of the cut of its band above 5P1/2")
        if band < 0 and (c["y1"] > min(ex) + 1e-9 or max(tips) > c["y0"] + 1e-9 or opt is None or min(tips) < opt["y1"] - 1e-9):
            _refuse(3, "a far arrow ends within the excited manifold, or not between the optical cut and the cut of its band below 5P1/2")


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
    _check_bands(dr)
    # rule 4: the set of arrows is the set of transitions with a nonzero dipole, the far ones included, one arrow each; only a bounded
    # drawn range leaves transitions out, to the table
    every, _ = transitions(dr.levels, dr.tones, dr.B_G, dr.depth_MHz)
    drawn, beyond = transitions(dr.levels, dr.tones, dr.B_G, dr.depth_MHz, dr.window)
    keys = [(a.tone, a.g, a.e) for a in dr.arrows]
    if len(set(keys)) != len(keys):
        _refuse(4, "two arrows for one transition")
    expected = {(a.tone, a.g, a.e): a for a in every}
    if set(keys) | {(a.tone, a.g, a.e) for a in dr.outside} != set(expected):
        _refuse(4, "an arrow is missing, or one is drawn without a dipole")
    if set(keys) != {(a.tone, a.g, a.e) for a in drawn} or (dr.window is None and dr.outside):
        _refuse(4, "a transition is left out of the drawing, the far ones included, although the drawn range does not exclude it")
    for a in dr.arrows:
        if abs(a.rabi - expected[(a.tone, a.g, a.e)].rabi) > 1e-9 * a.rabi:
            _refuse(4, "an arrow's Rabi frequency is not that of the eigenstate dipoles")
        if a.band != expected[(a.tone, a.g, a.e)].band:
            _refuse(3, "the arrow %s is not drawn in the band of its virtual level" % _transition(a))
    # rule 5
    for a in dr.arrows:
        (x0, y0), (x1, y1) = a.patch._posA_posB
        if abs(x1 - a.e.m) > 1e-12 or a.band not in dr.band_offset or abs(y1 - _tip_height(dr, a)) > 1e-9:
            _refuse(5, "an arrow does not end at the center of its sublevel at the tone's frequency")
        if abs(x0 - a.g.m) > 1e-12 or abs(y0 - dr.y[a.g]) > 1e-9:
            _refuse(5, "an arrow does not start at the center of its ground sublevel")
        vb = dr.bars.get(_bar_key(a))
        if vb is None or abs(np.mean(vb.get_xdata()) - a.e.m) > 1e-12 or abs(vb.get_ydata()[0] - y1) > 1e-9 or \
                vb not in dr.ax.get_lines() or not vb.get_visible():
            _refuse(5, "the virtual level of the arrow %s is not marked at its tip" % _transition(a))
    if _hidden_bars(dr.ax, list(dr.bars.values())):
        _refuse(5, "a virtual level is hidden under the bar of another color")
    # rule 6: tags at the virtual levels, all texts apart
    if sorted(dr.tags) != list(range(len(dr.arrows))):
        _refuse(6, "an arrow has no tag")
    order = {0: 0, 1: 1, -1: 2}                     # the arrows near resonance take the first letters, then the bands above and below
    rank = sorted((order[a.band], _tag_index(dr.tags[i])) for i, a in enumerate(dr.arrows))
    if [r_[1] for r_ in rank] != sorted(r_[1] for r_ in rank):
        _refuse(6, "the arrows near resonance do not take the first letters, before those of the band above and of the band below 5P1/2")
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
    anchor = lambda row: dr.ax.transData.transform(first[row[0]].tip)
    for line in _lines(_tag_rows(dr), lambda row: anchor(row)[1], _row_height(dr.ax)):
        if np.ptp([dr.tag_texts[row[0]].get_window_extent(r).y0 for row in line]) > 0.5:
            _refuse(6, "the tags of the virtual levels at one height do not stand on one line")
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
        if _reach(b, *dr.ax.transData.transform((l.m, dr.y[l]))) > (POP_REACH_TOP_PX if (l.block, l.F) == _top_level(dr) else POP_REACH_PX):
            _refuse(18, "the population of %s is far from its sublevel" % _ket(l.F, l.m, l.block == "excited"))
        if not _at_line(dr, l, b):
            _refuse(18, "the population of %s does not stand at its line" % _ket(l.F, l.m, l.block == "excited"))
        if any(style._overlap(b, o) > 0.5 for o in _hard_boxes(dr)):
            _refuse(18, "the population of %s covers a line, the bar of a virtual level or the marker of a resonance" %
                    _ket(l.F, l.m, l.block == "excited"))
        cx, cy = dr.ax.transData.transform((l.m, dr.y[l]))
        if (l.block, l.F) == _top_level(dr) and (abs(0.5 * (b.x0 + b.x1) - cx) > 0.5 or b.y0 < cy):
            _refuse(18, "the population of %s, in the highest row, is not centered above its sublevel" % _ket(l.F, l.m, True))
    for blk, F in {(l.block, l.F) for l in dr.levels} if dr.populations is not None else ():
        ys = [dr.pop_texts[l].get_window_extent(r) for l in dr.levels if (l.block, l.F) == (blk, F)]
        if np.ptp([0.5 * (b.y0 + b.y1) for b in ys]) > 0.5:
            _refuse(18, "the populations of one hyperfine level do not stand in one row")
    # rule 19: the settings of the modulators, when given, above the scheme
    if (dr.settings is None) != (dr.header is None):
        _refuse(19, "the settings of the modulators are not stated above the scheme, or are stated without being given")
    if dr.settings is not None and (not _same(dr.header.get_text(), _settings_text(dr.settings)) or
                                    dr.header.get_window_extent(r).y0 < dr.ax.get_window_extent(r).y1):
        _refuse(19, "the text above the scheme is not the settings of the modulators")
    # rule 6: no two texts overlap, the labels of the block arrows of rule 21 among them
    texts = _scheme_texts(dr)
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
        if matplotlib.colors.to_hex(a.patch.get_edgecolor()) != t.color.lower() or \
                matplotlib.colors.to_hex(dr.bars[_bar_key(a)].get_color()) != t.color.lower():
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
        if not any(_same(x, _tag_entry(dr)) for x in texts):
            _refuse(6, "the legend does not say what the letters of the arrows are")
        for _, label in _zoom_entries(dr):
            if not any(_same(x, label) for x in texts):
                _refuse(16, "the legend does not say what the zoom column draws: %r" % label)
        if dr.settings is not None:         # the modulators named EOM and AOM above the scheme, each defined once in the legend
            words = " ".join(dr.header.get_text().split())
            defined = " ".join(" ".join(x.split()) for x in texts)
            if "modulator" in words or "EOM:" not in words or "AOM:" not in words or \
                    defined.count("electro-optic modulator (EOM)") != 1 or defined.count("acousto-optic modulator (AOM)") != 1:
                _refuse(19, "the settings do not name the modulators EOM and AOM, or the legend does not define each once")
        _check_compact(dr)
        if not any(_same(x, _virtual_entry(dr)) for x in texts):
            _refuse(5, "the legend does not say what the virtual levels are, and how a shared one is drawn")
        if bool(dr.annotations or dr.zoom_marks) != any(_same(x, _annotation_entry(dr)) for x in texts):
            _refuse(21, "the legend does not say what the annotations mean, or says it for a scheme without them")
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
    # rule 21: the annotations, when given, and nothing in their red when there are none
    if dr.annotations or dr.marks or dr.outlines:
        _check_annotations(dr, r, with_legend)
    if dr.zoom_marks:
        _check_zoom_marks(dr, r)
    if dr.zoom is not None:
        _check_zoom_annotations(dr, r)
    if not dr.zoom_marks and not (dr.annotations or dr.marks or dr.outlines) and (style.annotation_parts(fig) != ([], [], []) or
                                                             style.annotation_color_problems(fig)):
        _refuse(21, "the scheme draws an annotation, or takes the annotation red, without annotations")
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
    virtual, far = _virtual(dr), _far_tags(dr)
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
        pad = max((0.1 if blk == "excited" else 0.2) * (hi - lo), 1.0)   # a ground panel, short, keeps room for an outline (rule 21)
        if hi - lo + 2 * pad < 15.0 and blk == "excited":
            pad = 0.5 * (15.0 - (hi - lo))
        # room for the tags above and below the virtual levels, and for the names of those beyond the panel: a line for the virtual levels
        # near resonance and one for the far ones, which stand apart (_place_edges)
        lines = lambda side: len({t in far for t, v in beyond.items() if v == side})
        up = pad + (0.12 * (hi - lo) if inside else 0.0) + 0.12 * (hi - lo) * lines(1)
        down = pad + (0.12 * (hi - lo) if inside else 0.0) + 0.12 * (hi - lo) * lines(-1)
        plan.append((blk, F, ls, lo - down, hi + up, inside, beyond))
    return plan


def _shifts(ls):
    """the mean Stark shift (MHz) of the sublevels ls, and their Zeeman shift per unit of m from a linear fit"""
    stark = float(np.mean([l.E - l.E_free for l in ls]))
    ms = np.array([l.m for l in ls], float)
    z = np.array([l.E_free - l.E_bare for l in ls])
    zeeman = float(np.polyfit(ms, z, 1)[0]) if len(ls) > 1 else (float(z[0] / ms[0]) if ms[0] else 0.0)
    return stark, zeeman


def _stark_drawn(ls, lo, hi):
    """whether the panel of the zoom of the sublevels ls, from lo to hi (MHz), draws the arrow of their Stark shift: where the shift is more
    than 3 percent of its span"""
    return abs(_shifts(ls)[0]) > 0.03 * (hi - lo)


def _panel_letters(letters):
    """the letters of panels as the legend names them: (b), (b) and (c), (b), (c) and (e), or (b) to (e) for a run of four or more"""
    names = ["(%s)" % c for c in letters]
    if len(letters) >= 4 and all(ord(b) - ord(a) == 1 for a, b in zip(letters, letters[1:])):
        return "%s to %s" % (names[0], names[-1])
    return names[0] if len(names) == 1 else "%s and %s" % (", ".join(names[:-1]), names[-1])


def _zoom_legend(dr):
    """what the legend says of the zoom column, from its plan (_zoom_plan), before the column is drawn: the letters of the panels that
    draw the arrow of a Stark shift, and (letter, tag, +1 above or -1 below) for each virtual level named at the edge of a panel, those of
    the far transitions included (_far_tags)"""
    stark, edges = [], []
    for k_, (blk, F, ls, lo, hi, inside, beyond) in enumerate(_zoom_plan(dr)):
        letter = chr(ord("b") + k_)
        if _stark_drawn(ls, lo, hi):
            stark.append(letter)
        edges += [(letter, t, beyond[t]) for t in sorted(beyond)]
    return stark, edges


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


def _page_direction(dr, a):
    """the run and the rise of the arrow a on the page of the scheme, pixels"""
    p0, p1 = dr.ax.transData.transform(a.start), dr.ax.transData.transform(a.tip)
    return float(p1[0] - p0[0]), float(p1[1] - p0[1])


def _data_direction(ax, d):
    """the direction d of the page (pixels) in the data units of the axes ax: units of m and MHz"""
    o = ax.transData.transform((0.0, 0.0))
    return d[0] / (ax.transData.transform((1.0, 0.0))[0] - o[0]), d[1] / (ax.transData.transform((0.0, 1.0))[1] - o[1])


def _zoom_segment(dr, tag, bare, ax, xlim, ylim):
    """rule 17: the arrow of the virtual level tag in a panel ax of 5P1/2 whose energies are relative to bare (MHz): the straight line
    through its tip at the angle the arrow has on the page of the scheme, cut to the window xlim x ylim. Returns (start, end, head), head
    when the tip lies inside, or None"""
    a = _first(dr)[tag]
    tip = (a.tip[0], a.g.E + dr.tones[a.tone].freq - bare)
    ux, uy = _data_direction(ax, _page_direction(dr, a))
    back = (tip[1] - ylim[0] + (ylim[1] - ylim[0])) / uy             # far enough back to start below the panel: every arrow rises
    seg = _clip((tip[0] - back * ux, tip[1] - back * uy), tip, xlim, ylim)
    return None if seg is None else (seg[0], seg[1], seg[1] == tip)


def _ground_paths(dr, ls):
    """{tag: arrow}: one arrow per path that leaves a sublevel of ls"""
    return {t: a for t, a in _first(dr).items() if a.g in ls}


def _ground_segment(dr, a, bare, ax, xlim, ylim):
    """rule 17: the arrow a in the panel ax of its ground hyperfine level, whose energies are relative to bare (MHz): from the center of its
    sublevel at the angle the arrow has on the page of the scheme, cut to the window xlim x ylim. Returns (start, end), or None"""
    start = (float(a.g.m), a.g.E - bare)
    ux, uy = _data_direction(ax, _page_direction(dr, a))
    ahead = 2.0 * (ylim[1] - ylim[0]) / uy
    return _clip(start, (start[0] + ahead * ux, start[1] + ahead * uy), xlim, ylim)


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


def _zoom_tip(dr, panel, tag):
    """the display point of the tip of the arrow of the virtual level tag in a panel of 5P1/2: its excited sublevel's m, the tone's
    frequency"""
    return panel["ax"].transData.transform((_virtual(dr)[tag][1], panel["bars"][tag].get_ydata()[0]))


def _zoom_anchor(dr, panel, row):
    """the display point above which a row of tags of a panel of 5P1/2 stands: the tip of the highest of its arrows, all at one m"""
    return max((_zoom_tip(dr, panel, t) for t in row), key=lambda p_: p_[1])


def _zoom_reach(dr, panel, tag, r, row=None):
    """the distance in points from the tip of the arrow of the virtual level tag to its tag in a panel of 5P1/2, or, given the row of the
    tag, from the tip of the highest arrow of the row (_zoom_anchor)"""
    p_ = _zoom_tip(dr, panel, tag) if row is None else _zoom_anchor(dr, panel, row)
    return float(_reach(panel["tags"][tag].get_window_extent(r), *p_)) / _px(panel["ax"])


def _zoom_join(panel):
    """the distance in pixels within which the tip of a higher arrow of its sublevel takes the tag of an arrow into its row: below
    ZOOM_JOIN_PT the tag has no room between the two virtual levels"""
    return ZOOM_JOIN_PT * _px(panel["ax"])


def _check_zoom_reach(dr, panel, r):
    """rule 16: every tag of a panel of 5P1/2 stands within ZOOM_TAG_REACH_PT of the tip of its arrow or, in the row of a higher virtual
    level of its sublevel no more than ZOOM_JOIN_PT above its own, of the tip of the highest arrow of that row"""
    for row in panel.get("rows") or [[t] for t in panel["tags"]]:
        top = _zoom_anchor(dr, panel, row)[1]
        for tag in row:
            rise = (top - _zoom_tip(dr, panel, tag)[1]) / _px(panel["ax"])
            if rise > ZOOM_JOIN_PT + 1e-6:
                _refuse(16, "the tag %s of the zoom panel %s stands in the row of a virtual level %.1f pt above its own, farther than %g pt"
                        % (tag, panel["label"].get_text(), rise, ZOOM_JOIN_PT))
            d = min(_zoom_reach(dr, panel, tag, r), _zoom_reach(dr, panel, tag, r, row))
            if d > ZOOM_TAG_REACH_PT + 1e-6:
                _refuse(16, "the tag %s of the zoom panel %s stands %.1f pt from the tip of its arrow, farther than %g pt" % (
                    tag, panel["label"].get_text(), d, ZOOM_TAG_REACH_PT))


def _place_zoom_tags(dr, panel, r, placed, segments, lines):
    """rule 16: the tags of the virtual levels of a panel of 5P1/2, each row of them (_zoom_rows) centered on its arrows just above the tip
    of the highest of them (_zoom_anchor), the highest rows first. A row stands TAG_GAP_PT above that tip, raised in steps of
    ZOOM_TAG_STEP_PT until it overlaps no text and crosses no arrow, line of a sublevel or virtual level other than its own, within
    ZOOM_TAG_REACH_PT of the tip. Where no such place is in reach, it joins the row of a higher virtual level of its sublevel within
    ZOOM_JOIN_PT above it, as the tags of one sublevel stand in the scheme, if the joined row then stands free within reach of its highest
    tip; otherwise it stands at the free place of least cost within reach above its tips or, where none is free, below them. placed are the
    boxes of the texts it keeps off, segments {tag: sampled arrow} the arrows of the panel and lines [(box, cost)] the lines of its
    sublevels. Returns the rows as placed, or None when a row has no free place within reach"""
    ax = panel["ax"]
    px = _px(ax)
    g, step = TAG_GAP_PT * px, ZOOM_TAG_STEP_PT * px
    first = _first(dr)
    tip = lambda t: _zoom_tip(dr, panel, t)
    order = lambda t: (first[t].g.m, first[t].tone, t)

    def cost(row, b, below):
        """what the row in the box b crosses: the arrows (its own too below its tips), the lines and the other virtual levels"""
        segs = [q for t, q in segments.items() if below or t not in row]
        return _crossing(b, segs) + sum(w for o, w in lines + [(_line_box(ax, panel["bars"][t]), 2.0) for t in panel["bars"] if t not in row]
                                        if style._overlap(b, o) > 0)

    def search(row, taken, below=False):
        """(cost, y, va) of the first free place of no cost, from TAG_GAP_PT above the tip of the row (below its lowest tip) away from
        it, or else of the free place of least cost, within reach; or None"""
        x, top = _zoom_anchor(dr, panel, row)
        best = None
        for k_ in range(10 ** 4):
            y, va = (min(tip(t)[1] for t in row) - g - k_ * step, "top") if below else (top + g + k_ * step, "bottom")
            b = _set_row([panel["tags"][t] for t in row], x, y, "center", va, ax, r)
            if max(min(_zoom_reach(dr, panel, t, r), _zoom_reach(dr, panel, t, r, row)) for t in row) > ZOOM_TAG_REACH_PT:
                break
            if any(style._overlap(b.padded(1.0), o) > 0 for o in taken):
                continue
            c = cost(row, b, below)
            if best is None or c < best[0] - 1e-9:
                best = (c, y, va)
            if c == 0.0:
                break
        return best

    def put(row, at):
        return _set_row([panel["tags"][t] for t in row], tip(row[0])[0], at[1], "center", at[2], ax, r)

    done = []                                                    # [(row, (cost, y, va), box)]
    for row in sorted(_zoom_rows(dr, panel), key=lambda row: (-_zoom_anchor(dr, panel, row)[1], tip(row[0])[0])):
        taken = placed + [d[2] for d in done]
        at = search(row, taken)
        if at is None or at[0] > 0.0:
            # the row of a higher virtual level of its sublevel, as the tags of one sublevel stand in the scheme
            x, y = _zoom_anchor(dr, panel, row)
            above = [d for d in done if abs(tip(d[0][0])[0] - x) < 0.5 and y < min(tip(t)[1] for t in d[0]) and
                     _zoom_anchor(dr, panel, d[0])[1] - min(tip(t)[1] for t in row) <= _zoom_join(panel)]
            if above:
                d = min(above, key=lambda d: min(tip(t)[1] for t in d[0]))
                joined = sorted(d[0] + row, key=order)
                at_j = search(joined, placed + [e[2] for e in done if e is not d])
                if at_j is not None and at_j[0] == 0.0:
                    done.remove(d)
                    done.append((joined, at_j, put(joined, at_j)))
                    continue
                put(d[0], d[1])                                  # the row above stays where it was
            if at is None:
                at = search(row, taken, below=True)
        if at is None:
            return None
        done.append((row, at, put(row, at)))
    return [d[0] for d in done]


def _place_edges(dr, panel, r):
    """rule 16: the names of the virtual levels beyond a panel of 5P1/2 at its edge, each in the color of its tone, at the m of its virtual
    level or just after the name before it: those of the far transitions in lines of their own at the very edge, a new line where the
    panel ends, and those near resonance in the line inside them"""
    ax = panel["ax"]
    to_data = ax.transData.inverted()
    virtual, far = _virtual(dr), _far_tags(dr)
    right = ax.get_window_extent(r).x1 - 1.0
    step = 1.25 * style.TEXT_MIN_PT * _px(ax)
    gap = TAG_ROW_GAP_PT * _px(ax)                  # between two names on one line, as between two tags in one row
    for side in (1, -1):
        level = 0
        for group in (True, False):
            names = sorted((t for t in panel["edges"] if (panel["edges"][t].get_text()[0] == "↑") == (side > 0) and (t in far) == group),
                           key=lambda t: (virtual[t][1], _tag_index(t)))
            if not names:
                continue
            px = None
            for t in names:
                txt = panel["edges"][t]
                x, y = ax.transData.transform((virtual[t][1] - 0.2, panel["high"] if side > 0 else panel["low"]))
                if px is not None and x < px + gap:
                    x = px + gap
                txt.set_position(tuple(to_data.transform((x, y - side * (2 + level * step)))))
                if px is not None and txt.get_window_extent(r).x1 > right:      # a new line, from the m of its virtual level
                    level += 1
                    x = ax.transData.transform((virtual[t][1] - 0.2, 0.0))[0]
                    txt.set_position(tuple(to_data.transform((x, y - side * (2 + level * step)))))
                px = txt.get_window_extent(r).x1
            level += 1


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
    xlim = (min(ms) - ZOOM_STARK_X - 0.16, max(ms) + 0.8)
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
        ax.plot([min(ms) - ZOOM_STARK_X - 0.05, max(ms) + 0.65], [0.0, 0.0], color=style.LIGHT, lw=0.6, ls=BARE_STYLE, zorder=1)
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
        panel["stark"] = None
        if _stark_drawn(ls, lo, hi):                          # the Stark shift as an arrow from the light-free to the shifted mean
            panel["stark"] = style.Arrow((min(ms) - ZOOM_STARK_X, float(np.mean([l.E_free - bare for l in ls]))),
                                         (min(ms) - ZOOM_STARK_X, float(np.mean([l.E - bare for l in ls]))), color=style.MUTED,
                                         lw=style.FRAME_PT)
            ax.add_patch(panel["stark"])
        for tag, E in inside.items():
            it, x, _ = virtual[tag]
            panel["bars"][tag] = _bar(ax, x, E, dr.tones[it].color)
        # rule 5: coinciding virtual levels in alternating colors, as in the scheme
        panel["shared"] = _share(ax, [(panel["bars"][tag], (first[tag].g.m, first[tag].tone), tag) for tag in inside])
        # rule 17: the arrows that reach the panel of an excited level, and those that leave the sublevels of a ground level, as in the
        # scheme
        if blk == "excited":
            segs = {tag: _zoom_segment(dr, tag, bare, ax, xlim, (lo, hi)) for tag in _zoom_arrow_tags(inside, beyond)}
        else:
            segs = {tag: _ground_segment(dr, a, bare, ax, xlim, (lo, hi)) for tag, a in _ground_paths(dr, ls).items()}
            segs = {tag: None if q is None else (q[0], q[1], False) for tag, q in segs.items()}
        for tag, seg in segs.items():
            if seg is None:
                continue
            q0, q1, head = seg
            a, t = first[tag], dr.tones[first[tag].tone]
            patch = style.Arrow(q0, q1, head="end" if head else "", lw=a.patch.get_linewidth(), linestyle=a.patch.get_linestyle(),
                                color=t.color, alpha=ARROW_ALPHA, zorder=a.patch.get_zorder())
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
        label = ax.text(0.0, 1.0, "(%s)" % chr(ord(first_label) + k_), transform=ax.transAxes, fontsize=style.LABEL_PT,
                        fontweight="bold", ha="left", va="bottom", gid="panel")
        panel.update(title=title, label=label)
        ax.set_xticks(ms)
        last = k_ == len(plan) - 1
        ax.set_xticklabels([("%+d" % m).replace("+0", "0").replace("-", "−") for m in ms] if last else [])
        if last:
            ax.set_xlabel("quantum number m")
        else:                                                  # the axis of m only under the lowest panel, which carries its scale
            ax.spines["bottom"].set_visible(False)
            ax.tick_params(axis="x", which="both", bottom=False, labelbottom=False)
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
    # the names of the virtual levels beyond each panel at its edge, then the tags just above the tips of their arrows, clear of those names
    for panel in panels:
        ax = panel["ax"]
        _place_edges(dr, panel, r)
        segments = [_sampled(ax, p_._posA_posB[0], p_._posA_posB[1], HALO_PT if t in panel["arrow_halos"] else p_.get_linewidth())
                    for t, p_ in panel["arrows"].items()]
        lines = [(_line_box(ax, line), 5.0) for l in panel["levels"] for line in panel["lines"][l]]
        placed = [panel["title"].get_window_extent(r), panel["label"].get_window_extent(r), ax.yaxis.label.get_window_extent(r)] + \
            [t.label2.get_window_extent(r) for t in ax.yaxis._update_ticks() if t.label2.get_visible() and t.label2.get_text()] + \
            [txt.get_window_extent(r) for txt in panel["edges"].values()]
        # rule 21: the outlines of the groups of the annotations that appear in this panel, before its tags, which keep off them
        panel["outlines"] = _zoom_outlines(dr, panel, placed)
        placed += _bands(ax, list(panel["outlines"].values()))
        # the tags just above the tips of their arrows (_place_zoom_tags)
        rows = _place_zoom_tags(dr, panel, r, placed, dict(zip(panel["arrows"], segments)), lines)
        if rows is None:
            _refuse(16, "no free place within %g pt of the tips of their arrows for the tags %s of the zoom" % (
                ZOOM_TAG_REACH_PT, ", ".join(sorted(panel["tags"]))))
        panel["rows"] = rows
    dr.zoom = dict(panels=panels, plan=plan, per_mhz=per_mhz, rect=rect)
    return panels


def check_zoom(dr):
    """rule 16: the zoom column draws every hyperfine level at the energies of the diagonalization, 5P1/2 on one scale over its share of the
    height and each ground level over its own, every virtual level inside a panel or named at its edge, the tags of coinciding virtual
    levels in one row, and nothing overlapping; rule 17: the panels draw the arrows of their virtual levels, or of their ground
    sublevels, as in the scheme"""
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
            if bar not in ax.get_lines() or not bar.get_visible():
                _refuse(16, "the virtual level %s of the zoom is not drawn" % tag)
            seen[tag] = seen.get(tag, 0) + 1
        if _hidden_bars(ax, [panel["bars"][tag] for tag in inside]):
            _refuse(16, "a virtual level of the zoom is hidden under the bar of another color")
        for tag, side in beyond.items():
            txt = panel["edges"].get(tag)
            if txt is None or txt.get_text() != ("↑" if side > 0 else "↓") + tag:
                _refuse(16, "a virtual level beyond the zoom is not named at its edge")
            seen[tag] = seen.get(tag, 0) + 1
        far = _far_tags(dr)
        for side in (1, -1):                        # the names of the far virtual levels in lines of their own, at the very edge
            mine = [t for t, sd in beyond.items() if sd == side and t in panel["edges"]]
            fb = [panel["edges"][t].get_window_extent(r) for t in mine if t in far]
            nb = [panel["edges"][t].get_window_extent(r) for t in mine if t not in far]
            if fb and nb and (min(b.y0 for b in fb) < max(b.y1 for b in nb) - 0.5 if side > 0 else
                              max(b.y1 for b in fb) > min(b.y0 for b in nb) + 0.5):
                _refuse(16, "the names of the far virtual levels do not stand in lines of their own at the edge of the panel")
        # the tags of coinciding virtual levels side by side in one row, which may also hold the tags of the row above at the same m
        rows = panel.get("rows") or []
        if sorted(t for row in rows for t in row) != sorted(panel["tags"]) or \
                any(not any(set(row) <= set(q) for q in rows) for row in _zoom_rows(dr, panel)) or \
                any(len({virtual[t][1] for t in row}) > 1 or row != sorted(row, key=lambda t: (first[t].g.m, first[t].tone, t)) or
                    not _in_row([panel["tags"][t].get_window_extent(r) for t in row]) for row in rows):
            _refuse(16, "the tags of coinciding virtual levels of the zoom are not side by side in one row")
        _check_zoom_reach(dr, panel, r)
        # rule 17
        want = {}
        if blk == "excited":
            for tag in _zoom_arrow_tags(inside, beyond):
                seg = _zoom_segment(dr, tag, bare, ax, ax.get_xlim(), (lo, hi))
                if seg is not None:
                    want[tag] = seg
        else:
            for tag, a in _ground_paths(dr, ls).items():
                seg = _ground_segment(dr, a, bare, ax, ax.get_xlim(), (lo, hi))
                if seg is not None:
                    want[tag] = (seg[0], seg[1], False)
        if set(panel["arrows"]) != set(want):
            _refuse(17, "a panel of the zoom does not draw the arrows that reach it, or draws another")
        for tag, (q0, q1, head) in want.items():
            p_, ref = panel["arrows"][tag], first[tag].patch
            if np.max(np.abs(np.array(p_._posA_posB, float) - np.array([q0, q1], float))) > 1e-9 or \
                    (getattr(p_, "head", "") == "end") != head:
                _refuse(17, "a zoom arrow is not the line of its arrow in the scheme, at its angle on the page, cut to the panel")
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
        ([dr.table["ax"].get_tightbbox(r)] if dr.table and dr.table["ax"].figure is dr.ax.figure else []) + \
        ([dr.compact["ax"].get_tightbbox(r)] if dr.compact else [])      # a table of its own figure cannot overlap the zoom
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


def _bar(ax, x, y, color):
    """the dashed bar of a virtual level at the height y over the sublevel of m = x, in the color of its tone (rule 5), drawn from left to
    right, each dash edged in white (KNOCKOUT_PT) so that it reads where it crosses a sublevel or a shading, as on a resonance"""
    edge = [matplotlib.patheffects.Stroke(linewidth=VIRTUAL_PT + 2 * KNOCKOUT_PT, foreground="white"), matplotlib.patheffects.Normal()]
    bar, = ax.plot([x - VIRTUAL_HALF, x + VIRTUAL_HALF], [y, y], color=color, lw=VIRTUAL_PT, ls=(0, VIRTUAL_DASH), dash_capstyle="butt",
                   path_effects=edge, zorder=4)
    return bar


def _share(ax, bars):
    """rule 5: the bars of virtual levels that coincide on the page, at one m and closer in height than their width, take their colors in
    turn. bars lists (bar, order, key): the N colors of a group are ordered by the order of their bars (the m of the ground sublevel of the
    arrow, so that the left end of the bar has the color of the tag on the left), and the k-th draws one dash in N, its first one k dashes
    and gaps from the left end, so that every color shows. Returns the groups of several colors, as lists of their keys"""
    px = _px(ax)
    items = [(round(float(np.mean(b.get_xdata())), 9), float(ax.transData.transform((np.mean(b.get_xdata()), b.get_ydata()[0]))[1]), o, k_, b)
             for b, o, k_ in bars]
    groups = []
    for x in sorted({i[0] for i in items}):
        column = sorted((i for i in items if i[0] == x), key=lambda i: i[1])
        group = [column[0]]
        for i in column[1:]:
            if i[1] - group[-1][1] < VIRTUAL_PT * px:            # the bars overlap on the page
                group.append(i)
            else:
                groups.append(group)
                group = [i]
        groups.append(group)
    d, gap = VIRTUAL_DASH
    out = []
    for group in groups:
        colors = []
        for i in sorted(group, key=lambda i: i[2]):
            c = matplotlib.colors.to_hex(i[4].get_color())
            if c not in colors:
                colors.append(c)
        if len(colors) < 2:
            continue
        period = len(colors) * (d + gap)
        for i in group:
            k_ = colors.index(matplotlib.colors.to_hex(i[4].get_color()))
            i[4].set_linestyle(((period - k_ * (d + gap)) % period, (d, period - d)))
        out.append([i[3] for i in group])
    return out


def _dash_spans(ax, bar):
    """the spans (x0, x1) in display coordinates where the dashes of a horizontal bar (Line2D drawn from left to right) are drawn"""
    (xa, _), (xb, _) = ax.transData.transform(np.column_stack(bar.get_data())[[0, -1]])
    offset, seq = bar._dash_pattern                       # points, scaled by the width of the line as matplotlib draws it
    if not seq:
        return [(xa, xb)]
    px = _px(ax)
    seq, offset = [s * px for s in seq], offset * px
    period = sum(seq)
    starts = np.cumsum([0.0] + list(seq[:-1]))[::2]
    out = []
    for n in range(int(np.floor(offset / period)) - 1, int(np.ceil((xb - xa + offset) / period)) + 1):
        for s0, on in zip(starts, seq[::2]):
            a, b = max(n * period + s0 - offset, 0.0), min(n * period + s0 + on - offset, xb - xa)
            if b > a:
                out.append((xa + a, xa + b))
    return out


def _hidden_bars(ax, bars):
    """the bars of virtual levels (Line2D on ax) of which more than half the drawn area lies under the dashes of bars of another color drawn
    over them: a virtual level hidden under another (rule 5)"""
    px = _px(ax)
    order = {id(c): i for i, c in enumerate(ax.get_children())}
    drawn = []
    for b in sorted(bars, key=lambda b: (b.get_zorder(), order.get(id(b), 0))):
        y = float(ax.transData.transform((np.mean(b.get_xdata()), b.get_ydata()[0]))[1])
        drawn.append((b, y, 0.5 * b.get_linewidth() * px, _dash_spans(ax, b), matplotlib.colors.to_hex(b.get_color())))
    hidden = []
    for k_, (b, y, hw, spans, color) in enumerate(drawn):
        over = [q for q in drawn[k_ + 1:] if q[4] != color and abs(q[1] - y) < q[2] + hw]
        if not over or not spans:
            continue
        xs = np.concatenate([np.linspace(x0, x1, max(2, int(4 * (x1 - x0)))) for x0, x1 in spans])
        ys = y + hw * np.linspace(-0.8, 0.8, 5)
        covered = np.zeros((len(xs), len(ys)), bool)
        for _, yq, hq, sq, _ in over:
            on = np.zeros(len(xs), bool)
            for x0, x1 in sq:
                on |= (xs >= x0) & (xs <= x1)
            covered |= on[:, None] & (np.abs(ys - yq) <= hq)[None, :]
        if covered.mean() > 0.5:
            hidden.append(b)
    return hidden


def arrow_width(dr, rabi_MHz):
    """the width in points of an arrow of Rabi frequency Omega/2pi = rabi_MHz, rule 9"""
    return dr.width_per_mhz * rabi_MHz


def _bar_key(a):
    """the key of the bar of the virtual level of the transition a in Drawing.bars: its tone, its ground sublevel and its excited sublevel,
    so that a tone that reaches one excited sublevel from both ground hyperfine levels, near resonance and far from it, has both bars"""
    return (a.tone, a.g, a.e)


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
    return ("width ∝ Ω/2π, shown for %s MHz. An arrow to F′ = 1 and F′ = 2 has the quadrature sum of their Ω"
            % ", ".join("%g" % v for v in width_key(dr)))


def _conventions(dr):
    """the legend entries that state the conventions of the arrows: one color per tone, and the line style of each direction. When the
    tones are bands of the modulators (dr.sidebands), they define the EOM and the AOM, which the settings above the scheme name"""
    return ["color: one per tone, the same in every figure of the study" + (". Carrier and +1 sideband: the bands of the "
                                                                             "electro-optic modulator (EOM)" if dr.sidebands else ""),
            "solid: forward, along +z. Dashed: backward, along −z" + (", after the acousto-optic modulator (AOM) and the mirror"
                                                                       if dr.sidebands else "")]


def _virtual_entry(dr):
    """the legend entry of the virtual levels, which says how a virtual level shared by several tones is drawn when the scheme has one, and,
    when it has far transitions, what the arrows that end beyond a cut are (rule 3)"""
    return "virtual level: the energy of the ground sublevel plus that of the photon" + \
        (". Where tones share one, their colors alternate along it" if dr.shared else "") + \
        (". Arrows ending beyond a cut above or below 5P₁/₂: a tone on the other ground hyperfine level, %.1f GHz from resonance"
         % (HFS_MHZ / 1e3) if any(a.band for a in dr.arrows) else "")


def _tag_entry(dr):
    """the legend entry of the tags, the letters of the arrows (rule 6)"""
    return "a, b, …: the letter of each arrow, in the color of its tone, at its virtual level and under its ground sublevel"


def _zoom_entries(dr):
    """the legend entries of what only the zoom column draws (rule 16): the arrow of the Stark shift of a hyperfine level, and the names of
    the virtual levels beyond a panel at its edge, with the panels where they stand, as [(kind, label)]"""
    stark, edges = _zoom_legend(dr)
    far = _far_tags(dr)
    out = []
    if stark:
        out.append(("stark", "gray arrow in %s: the mean Stark shift of the sublevels of the panel" % _panel_letters(stark)))
    for side, word in ((1, "above"), (-1, "below")):
        mine = [(c, t) for c, t, sd in edges if sd == side and t not in far]
        if mine:
            names = ", ".join(("↑" if side > 0 else "↓") + t for _, t in mine)
            out.append(("edge", "%s in %s: these virtual levels lie %s the panel" % (names, _panel_letters(sorted({c for c, _ in mine})),
                                                                                      word)))
    # the far virtual levels, named at the edges of the panels in runs of consecutive letters, in one entry for both bands (rule 16)
    groups = []
    for side in (1, -1):
        for c in sorted({c for c, t, sd in edges if sd == side and t in far}):
            groups.append("%s in (%s)" % (_runs([t for c_, t, sd in edges if sd == side and c_ == c and t in far], "↑" if side > 0 else "↓"), c))
    if groups:
        sides = {sd for c, t, sd in edges if t in far}
        word = "above or below" if len(sides) == 2 else "above" if 1 in sides else "below"
        out.append(("edge", "%s: these virtual levels lie %.1f GHz %s the panel, beyond the cuts of (a)" % (", ".join(groups),
                                                                                                         HFS_MHZ / 1e3, word)))
    return out


def _far_tags(dr):
    """the tags of the virtual levels of the far transitions, in the bands beyond the cuts of the scheme (rule 3)"""
    return {t for t, a in _first(dr).items() if a.band}


def _tag_index(t):
    """the position of the tag t in the sequence a, b, ..., z, aa, ab, ... (_letters)"""
    n = 0
    for c in t:
        n = 26 * n + ord(c) - 96
    return n - 1


def _runs(tags, arrow):
    """the tags as the legend names them, each after the arrow of its side: a run of three or more consecutive letters as ↑o to ↑v, the
    others one by one"""
    tags = sorted(tags, key=_tag_index)
    out, run = [], []
    for t in tags + [None]:
        if t is not None and run and _tag_index(t) == _tag_index(run[-1]) + 1:
            run.append(t)
            continue
        if len(run) >= 3:
            out.append("%s%s to %s%s" % (arrow, run[0], arrow, run[-1]))
        else:
            out += [arrow + r for r in run]
        run = [t] if t is not None else []
    return ", ".join(out)


class _StarkKey:
    """the sample of the arrow of a Stark shift in the legend: a thin gray arrow, upward, drawn by _stark_handler()"""


def _stark_handler():
    """the legend handler of _StarkKey: the arrow of a Stark shift as the zoom column draws it, upright in the middle of the handle"""
    from matplotlib.legend_handler import HandlerBase

    class Handler(HandlerBase):
        def create_artists(self, legend, orig_handle, xdescent, ydescent, width, height, fontsize, trans):
            x = -xdescent + 0.5 * width
            a = style.Arrow((x, -ydescent - 0.9 * height), (x, -ydescent + 1.9 * height), color=style.MUTED, lw=style.FRAME_PT)
            a.set_transform(trans)
            return [a]
    return Handler()


def _text_sample(text, color, size, bold=False):
    """a legend handle that shows text, in its color, at the size in points (a marker of mathtext, whose larger side is its size)"""
    from matplotlib.font_manager import FontProperties
    path = matplotlib.textpath.TextPath((0, 0), text, size=size, prop=FontProperties(weight="bold" if bold else "normal"))
    e = path.get_extents()
    marker = "$%s$" % (("\\mathbf{%s}" % text) if bold else text)
    return Line2D([], [], color=color, marker=marker, ms=max(e.width, e.height), mew=0.0, ls="none")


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
        wrap = int(0.5 * fig.get_figwidth() / style.CM * 6.3 * style.TEXT_MIN_PT / KEY_PT) - 8
    from matplotlib.legend_handler import HandlerTuple
    hs, labs = [], []
    if dr.annotations or dr.zoom_marks:      # rule 21: first, what the chapter adds and how it is marked
        hs.append(style.AnnotationKey())
        labs.append(_annotation_entry(dr))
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
    hs.append(_text_sample("a", dr.tones[0].color, TAG_PT, bold=True))
    labs.append(_tag_entry(dr))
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
    hs.append(Line2D([], [], color=style.INK, lw=VIRTUAL_PT, ls=(0, VIRTUAL_DASH), dash_capstyle="butt"))
    labs.append(_virtual_entry(dr))
    hs.append(Line2D([], [], color=style.LIGHT, lw=FREE_PT))
    labs.append("light-free level, in the field without the trap light")
    hs.append(Line2D([], [], color=style.LIGHT, lw=0.6, ls=BARE_STYLE))
    labs.append("hyperfine level without field and trap light")
    first = _first(dr)
    for kind, label in _zoom_entries(dr):
        if kind == "stark":
            hs.append(_StarkKey())
        else:
            tag = label.split(",")[0].split(" ")[0][1:]
            hs.append(_text_sample(label[0] + tag, dr.tones[first[tag].tone].color, KEY_PT, bold=True))
        labs.append(label)
    if dr.populations is not None:
        # a sample of the gray figures at their own size: the glyphs of the marker are scaled to its size and filled without an outline
        w = matplotlib.textpath.TextPath((0, 0), "0.12", size=style.TEXT_MIN_PT).get_extents().width
        hs.append(Line2D([], [], color=POP_COLOR, marker="$0.12$", ms=w, mew=0.0, ls="none"))
        labs.append(_pop_entry(dr))
    labs = [_wrap(t, wrap) for t in labs]
    fig.canvas.draw()
    box = dr.ax.get_tightbbox(fig.canvas.get_renderer()).transformed(fig.transFigure.inverted())
    dr.legend = fig.legend(hs, labs, loc="lower left", bbox_to_anchor=(x, box.y1 + 0.005), ncol=1, fontsize=KEY_PT,
                           frameon=False, handlelength=3.2, handler_map={tuple: HandlerTuple(ndivide=None, pad=0.4),
                                                                         style.AnnotationKey: style.annotation_key_handler(),
                                                                         _StarkKey: _stark_handler()})
    return dr.legend


def _growth(lv, tones, B_G, depth_MHz):
    """rule 3: the factor by which figure() makes the scheme taller when it draws the bands of far virtual levels: the square root of the
    ratio of the drawn height in MHz with the bands and their cuts to that without them (_layout), at most SCHEME_GROWTH_MAX, so that the
    excited manifold keeps most of the height it has without them and the figure stays within a page"""
    inside, _ = transitions(lv, tones, B_G, depth_MHz)
    near = [_band_energy(a, tones) for a in inside if a.band == 0]
    if not near:
        return 1.0
    bands = {b: [_band_energy(a, tones) for a in inside if a.band == b] for b in (1, -1)}

    def height(bands):
        y, offsets, _ = _layout(lv, near, 1500.0, bands)
        tips = [E + offsets[0] for E in near] + [E + offsets[b] for b, v in bands.items() if v for E in v]
        return max(list(y.values()) + tips) - min(y.values())
    return float(min(SCHEME_GROWTH_MAX, np.sqrt(height(bands) / height({}))))


def figure(lv, tones, B_G, depth_MHz, sidebands=True, names=None, populations=None, settings=None,
           pop_label="the population of each sublevel", separate_table=False, annotations=(), zoom_marks=(), annotation_meaning=None):
    """the whole figure of a scheme, the same for every chapter: on the left the legend, the scheme with the settings of the modulators
    above it (rule 19) and the table; on the right the zoom column, from where the scheme and its labels end to the printed width.
    populations, pop_label and annotations are those of draw(); core.figures passes those of a chapter through (annotations=). With
    separate_table, the table and its notes form a figure of their own at the printed width, dr.table_figure, the zoom column runs beside
    the legend and the scheme only, and the table of the drawn transitions, with their Rabi frequencies and detunings, stands under both
    across the printed width (compact_table, rule 11). zoom_marks lists (block, F, "stark" or "zeeman", label): the Stark shift or the Zeeman splitting
    of a hyperfine level annotated in its panel of the zoom column (rule 21). Returns (fig, dr); save it with save()"""
    annotations = annotations or ()
    inside, outside = transitions(lv, tones, B_G, depth_MHz)              # the range of draw(), not bounded: every transition is drawn
    rows = 1 + len(inside) + len(tones) + (1 + len(outside) + len(tones) if outside else 0) + 14
    row_cm = 1.3 * KEY_PT / 72 * 2.54
    table_cm, scheme_cm, legend_cm, bottom_cm = rows * row_cm, 13.0, 11.0, 0.4
    compact_cm = ((len(inside) + len(tones)) // 2 + len(tones) + 12) * row_cm   # the table of the drawn transitions, in two blocks, with
                                                                                # its notes, and room to spare, which the saved figure cuts
    header_cm = 1.5 if settings is not None else 0.0
    below_cm = compact_cm if separate_table else table_cm               # under the scheme, the table or the table of the drawn transitions
    if separate_table:              # the zoom column then spans the legend and the scheme alone, and its gaps, a share of its height,
        scheme_cm = SCHEME_APART_CM     # must still hold the title of each panel
    scheme_cm *= _growth(lv, tones, B_G, depth_MHz)                     # rule 3: taller where the bands of far virtual levels take room
    H = bottom_cm + below_cm + 1.4 + scheme_cm + header_cm + legend_cm
    style.setup()
    fig = plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, H * style.CM))
    ax = fig.add_axes([0.0, (bottom_cm + below_cm + 1.4) / H, 0.67, scheme_cm / H])
    dr = draw(ax, lv, tones, B_G, depth_MHz, names=names, populations=populations, settings=settings, pop_label=pop_label,
              annotations=annotations, annotation_meaning=annotation_meaning)
    dr.sidebands = sidebands
    dr.zoom_marks = tuple(zoom_marks)
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    inv = fig.transFigure.inverted()
    # the zoom column starts ZOOM_GAP_CM after the scheme and its labels, and the table ends before it
    x_zoom = inv.transform((ax.get_tightbbox(r).x1 + ZOOM_GAP_CM * style.CM * fig.dpi, 0))[0]
    if separate_table:
        Ht = 2 * bottom_cm + table_cm
        dr.table_figure = plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, Ht * style.CM))
        table(dr.table_figure, dr, [0.0, bottom_cm / Ht, 1.0, table_cm / Ht])
    else:
        table(fig, dr, [0.0, bottom_cm / H, x_zoom - 0.02, table_cm / H])
    legend(fig, dr, x=0.0)
    fig.canvas.draw()
    top = inv.transform((0, dr.legend.get_window_extent(r).y1))[1]
    low = inv.transform((0, ax.get_tightbbox(r).y0 if separate_table else min(n.get_window_extent(r).y0 for n in dr.table["notes"])))[1]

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
    if dr.zoom_marks or dr.annotations:     # rule 21: the block arrows of the zoom column, once it is final
        _place_zoom_marks(dr)
    if separate_table:                      # rule 11: the Rabi frequencies and the detunings of the drawn transitions, under the scheme
        fig.canvas.draw()                   # and the zoom column, across the printed width
        under = min([ax.get_tightbbox(r).y0] + [p_["ax"].get_tightbbox(r).y0 for p_ in dr.zoom["panels"]]) - 0.35 * style.CM * fig.dpi
        y1 = inv.transform((0, under))[1]
        compact_table(fig, dr, [0.0, bottom_cm / H, 1.0, y1 - bottom_cm / H])
    return fig, dr


def save(fig, dr, stem):
    """check the scheme with its legend, then save it through core.style.save (white margins)"""
    check(dr, with_legend=True)
    style.save(fig, stem)


# the self-test: one test per rule --------------------------------------------------------------------------------------------------------
LAMBDA = {("ground", 1, -1), ("ground", 2, 1), ("excited", 2, 0)}
CLOCK = dict(ground=((1, -1), (2, 1)), excited=((2, 0),))   # the clock Lambda system, as a block of levels()
# the thirteen sublevels that the D1 manifold adds to the clock Lambda system, as the groups of an Annotation (rule 21): one per hyperfine
# level and side of the Lambda system, which stays outside them
ADDED_SUBLEVELS = (("excited", 2, (-2, -1)), ("excited", 2, (1, 2)), ("excited", 1, (-1, 0, 1)), ("ground", 2, (-2, -1, 0)),
                   ("ground", 2, (2,)), ("ground", 1, (0, 1)))
# the transitions of the probe and the control from the clock states to F' = 1, which end on |1',0>: with those to |2',0>, a second
# resonance of the two tones, through which the dark state is no longer fully dark
SECOND_RESONANCE = (("probe", (1, -1), 1), ("control", (2, 1), 1))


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


def _test_every_virtual_level(fresh):
    """rule 5, a test of selftest(): every arrow marks its virtual level. In the example the F = 2 repumper drives |2,+1> -> |2',+2>, whose
    virtual level lies nearest to F' = 1, which has no sublevel of m = +2: its bar is drawn all the same, in the scheme and in the zoom, the
    drawing passes, and a scheme or a zoom without that bar is refused. fresh() draws the example"""
    fig, dr = fresh()
    far = [a for a in dr.arrows if _beside_absent(dr, a)]
    if not far or not all(_bar_key(a) in dr.bars and dr.bars[_bar_key(a)] in dr.ax.get_lines() for a in far):
        return False
    tags = {dr.tags[i] for i, a in enumerate(dr.arrows) if _beside_absent(dr, a)}
    panels = [p for p in dr.zoom["panels"] if tags & set(p["bars"])]
    ok = bool(panels) and check(dr, with_legend=True)
    dr.bars[_bar_key(far[0])].remove()                              # the bar of the arrow taken off the scheme
    ok &= _expect_refusal(5, lambda: check(dr))
    fig, dr = fresh()
    panel = next(p for p in dr.zoom["panels"] if tags & set(p["bars"]))
    panel["bars"][sorted(tags & set(panel["bars"]))[0]].remove()    # and off the zoom
    ok &= _expect_refusal(16, lambda: check(dr, with_legend=True))
    return ok


def _test_shared_virtual_level(fresh):
    """rule 5, a test of selftest(): on two-photon resonance the probe and the control share the virtual level at the vertex |2',0> of the
    clock Lambda system. Their two bars coincide; each shows, in the scheme and in the zoom, and the drawing passes; the two bars drawn with
    the same dashes, the upper hiding the lower, are refused, in the scheme and in the zoom. fresh() draws the example"""
    fig, dr = fresh()
    two = [m_ for m_ in dr.markers if m_[0] == "two"]
    if not two:
        return False
    pair = [dr.arrows[i] for i in two[0][3]]
    bars = [dr.bars.get(_bar_key(a)) for a in pair]
    if any(b is None for b in bars) or len({matplotlib.colors.to_hex(b.get_color()) for b in bars}) != 2:
        return False
    tags = {dr.tags[i] for i in two[0][3]}
    panel = next((p for p in dr.zoom["panels"] if tags <= set(p["bars"])), None)
    ok = panel is not None and not _hidden_bars(dr.ax, list(dr.bars.values())) and \
        all(not _hidden_bars(p["ax"], list(p["bars"].values())) for p in dr.zoom["panels"]) and check(dr, with_legend=True)
    for b in bars:                                                  # the two bars as two plain dashed bars: the lower one is hidden
        b.set_linestyle((0, VIRTUAL_DASH))
    ok &= len(_hidden_bars(dr.ax, bars)) == 1 and _expect_refusal(5, lambda: check(dr), "hidden")
    fig, dr = fresh()
    panel = next(p for p in dr.zoom["panels"] if tags <= set(p["bars"]))
    for t in tags:
        panel["bars"][t].set_linestyle((0, VIRTUAL_DASH))
    ok &= _expect_refusal(16, lambda: check(dr, with_legend=True), "hidden")
    return ok


def _test_annotations():
    """rule 21, the tests of selftest(): annotations on the example with populations pass, the second one sharing
    the outline of F' = 1 with the first; the transitions of the probe and the control from the clock states to F' = 1 are outlined where
    they end, at |1',0>, and the tips of arrows at their virtual levels; and each breach is refused, next to the same drawing passing: an annotation without a label; a block arrow or an outline moved over a tag, a population, a
    level name, a ket, a cut label, the scale, the panel label or the legend, or over another annotation; a block arrow longer or narrower
    than the bounds; a legend without the entry, and an entry without annotations; an outline that encloses a sublevel its annotation does not
    name, or misses one it names; a block arrow that points away; and another artist in the annotation red. Returns [(name, ok)]"""
    out = []
    _, _, lv, tn, B, U = _example()
    plt.close("all")
    pops = {(l.block, l.F, l.m): (0.31 if l.clock else 2.5e-3 * (1 + k_) if l.block == "ground" else 4.2e-6) for k_, l in enumerate(lv)}
    marks = (Annotation("13 added sublevels", sublevels=ADDED_SUBLEVELS),
             Annotation("F′\u00a0=\u00a01: a second resonance", sublevels=(("excited", 1, (-1, 0, 1)),)))
    fig, dr = figure(lv, tn, B, U, populations=pops, annotations=marks)
    ok = dr.annotations == list(marks) and len(dr.outlines) == 6 and len(dr.marks) == 2
    ok &= dr.groups[1] == [("sublevels", "excited", 1, (-1, 0, 1))] and dr.groups[1][0] in dr.groups[0]
    ok &= check(dr, with_legend=True) and style.check(fig)
    ok &= all(_same(m["name"].get_text(), n.label) for m, n in zip(dr.marks, marks))
    inside = {_ket(l.F, l.m, l.block == "excited") for key in dr.outlines for l in _group_levels(dr, key)}
    ok &= len(inside) == 13 and not inside & {"|1,−1⟩", "|2,+1⟩", "|2′,0⟩"}
    out.append(("21 annotations: thirteen added sublevels, and F' = 1 named apart in the outline the two share, pass", ok))
    r = fig.canvas.get_renderer()
    inv = dr.ax.transData.inverted()
    refused = lambda words="": _expect_refusal(21, lambda: check(dr, with_legend=True), words)

    def moved(patch, to):
        """the annotation translated, with its border or its shadow, light and edge, so that the point of a block arrow or the center of an
        outline lands on the display point to; returns what puts it back"""
        v = _poly(patch)
        shift = np.asarray(to, float) - (v[0] if patch.get_gid() == style.GID_ARROW else 0.5 * (v.min(0) + v.max(0)))
        return place(patch, v + shift)

    def place(patch, poly):
        """the annotation patch drawn along poly (display); returns what puts it back"""
        if patch.get_gid() == style.GID_ARROW:
            old = _poly(patch)
            style.move_block(patch, poly)
            return lambda: style.move_block(patch, old)
        saved = [(a, a.get_xy().copy()) for a in [patch] + patch.annotation_parts]
        for a in [patch] + patch.annotation_parts:
            a.set_xy(inv.transform(poly))
        return lambda: [a.set_xy(xy) for a, xy in saved]
    # the zoom column: each group outlined again in the panel of its hyperfine level, the block arrows where they fit, and the drawing
    # passes; the drawing as it stood before this rule, with no outline and no block arrow in the zoom column, is refused, and so are a
    # zoom panel without one of its outlines, an outline of the zoom moved off its sublevels, and a block arrow of the zoom with another name
    panels = {(p_["block"], p_["F"]): p_ for p_ in dr.zoom["panels"]}
    ok = sum(len(p_["outlines"]) for p_ in dr.zoom["panels"]) == 6 and all(set(p_["outlines"]) == set(_zoom_keys(dr, p_))
                                                                          for p_ in dr.zoom["panels"])
    ok &= set(panels[("excited", 1)]["outlines"]) == {("sublevels", "excited", 1, (-1, 0, 1))} and len(panels[("ground", 2)]["outlines"]) == 2
    ok &= len(dr.zoom_arrows) > 0 and check(dr, with_legend=True)
    zoom_parts = [a for p_ in dr.zoom["panels"] for o in p_["outlines"].values() for a in [o] + o.annotation_parts] + \
        [a for m in dr.zoom_arrows for a in [m["patch"], m["name"]] + m["patch"].annotation_parts]
    arrows = dr.zoom_arrows
    for a in zoom_parts:                                          # the drawing before this rule
        a.set_visible(False)
    dr.zoom_arrows = []
    ok &= refused("does not outline")
    for a in zoom_parts:
        a.set_visible(True)
    dr.zoom_arrows = arrows
    ok &= check(dr, with_legend=True)
    o = next(iter(panels[("excited", 2)]["outlines"].values()))
    for a in [o] + o.annotation_parts:                            # one panel without one of its outlines
        a.set_visible(False)
    ok &= refused("does not outline")
    for a in [o] + o.annotation_parts:
        a.set_visible(True)
    ok &= check(dr, with_legend=True)
    o = panels[("ground", 1)]["outlines"][("sublevels", "ground", 1, (0, 1))]
    saved = [(a, a.get_xy().copy()) for a in [o] + o.annotation_parts]
    moved_xy = o.axes.transData.inverted().transform(_poly(o) + np.array([0.0, 12.0 * _px(dr.ax)]))
    for a in [o] + o.annotation_parts:                            # an outline of the zoom moved off its sublevels
        a.set_xy(moved_xy)
    ok &= refused("does not enclose")
    for a, xy in saved:
        a.set_xy(xy)
    ok &= check(dr, with_legend=True)
    t = dr.zoom_arrows[0]["name"]
    text = t.get_text()
    t.set_text("another name")
    ok &= refused("does not carry")
    t.set_text(text)
    ok &= check(dr, with_legend=True)
    out.append(("21 each group outlined again in its panel of the zoom column, with a block arrow where one fits; the zoom column without its "
                "outlines, as drawn before, a panel without one of them, an outline off its sublevels and a block arrow with another name "
                "are refused", ok))
    # a missing label, at the drawing and in the drawn scheme
    ok = _expect_refusal(21, lambda: figure(lv, tn, B, U, annotations=(Annotation(" ", sublevels=ADDED_SUBLEVELS),)), "no label")
    name = dr.marks[0]["name"]
    text = name.get_text()                                         # as broken into lines
    name.set_text("")
    ok &= refused()
    name.set_text(text)
    ok &= check(dr, with_legend=True)
    out.append(("21 an annotation without a label is refused, with it passes", ok))
    # over every kind of text, and over another annotation
    center = lambda b: (0.5 * (b.x0 + b.x1), 0.5 * (b.y0 + b.y1))
    targets = [("tag", next(iter(dr.tag_texts.values()))), ("population", next(iter(dr.pop_texts.values()))), ("level name", dr.name_texts[0]),
               ("ket", next(iter(dr.kets.values()))), ("cut label", dr.cuts[0]["text"]), ("scale", dr.scale[1]), ("panel label", dr.panel_label)]
    places = [(kind, center(t.get_window_extent(r))) for kind, t in targets] + [("legend", center(dr.legend.get_window_extent(r)))]
    other = _poly(dr.outlines[dr.marks[1]["key"]]["patch"])
    places.append(("another annotation", center(matplotlib.transforms.Bbox([other.min(0), other.max(0)]))))
    ok = True
    for kind, to in places:
        for patch in (dr.marks[0]["patch"], dr.outlines[dr.marks[0]["key"]]["patch"]):
            back = moved(patch, to)                        # refused, with the breach among those found, whatever else it also breaks:
            found = style.annotation_problems(fig, r, _scheme_texts(dr), [dr.legend.get_window_extent(r)])
            word = "overlap" if kind == "another annotation" else "covers"   # a block arrow on the legend or the panel label also
            ok &= (refused() or _expect_refusal(16, lambda: check(dr, with_legend=True), "zoom overlaps")) and \
                any(word in f_ for f_ in found)            # reaches out of the axes, and a wide outline on a label at the right edge
            back()                                         # of the scheme reaches into the zoom column
    ok &= check(dr, with_legend=True)
    out.append(("21 a block arrow or an outline over a tag, a population, a level name, a ket, a cut label, the scale, the panel label, "
                "the legend or another annotation is refused, in its place passes", ok))
    # the bounds of a block arrow: longer and narrower ones are refused, the default lies inside them and is much wider than any arrow
    p = dr.marks[0]["patch"]
    v = _poly(p)
    tip, d = v[0], style.block_heading(v)
    s_ = style.BLOCK_PT
    ok = style.BLOCK_LENGTH_PT[0] < s_["length"] < style.BLOCK_LENGTH_PT[1] and style.BLOCK_WIDTH_PT[0] < s_["width"] < style.BLOCK_WIDTH_PT[1]
    ok &= style.BLOCK_WIDTH_PT[0] >= 7 * W_MAX_PT and abs(style.block_size(p)[0] - s_["length"]) < 1e-6
    for size in (dict(length=style.BLOCK_LENGTH_PT[1] + 6.0), dict(width=style.BLOCK_WIDTH_PT[0] - 4.0, body=6.0),
                 dict(length=style.BLOCK_LENGTH_PT[0] - 4.0, head=9.0), dict(width=style.BLOCK_WIDTH_PT[1] + 4.0)):
        back = place(p, style.block_polygon(tip, d, _px(dr.ax), size))
        ok &= refused("pt long")
        back()
    ok &= check(dr, with_legend=True)
    # the look: an outline without its black border under the red dashes, and a block arrow without its black edge, are refused
    border = dr.outlines[dr.marks[0]["key"]]["patch"].annotation_parts[0]
    border.set_linewidth(style.OUTLINE_PT)
    ok &= refused("black border")
    border.set_linewidth(style.outline_width())
    edge = p.annotation_parts[-1]
    edge.set_edgecolor(style.ANNOTATION)
    ok &= refused("black edge")
    edge.set_edgecolor(style.INK)
    ok &= check(dr, with_legend=True)
    out.append(("21 a block arrow longer, shorter, narrower or wider than the bounds, an outline without its black border and a block arrow "
                "without its black edge are refused; the default passes", ok))
    out.append(("21 the block arrow of a slide: flat red with a thin black edge and a soft drop shadow beneath it, its head on a straight "
                "shaft of one width, in the scheme, in the zoom column and in the legend. A highlight over it, a translucent body, a tapered "
                "or a strongly curved shaft, a thick edge, and a shadow missing or above the arrow are refused", _test_arrow_look(dr, place)))
    # the legend entry: missing with annotations, or present without them
    t = next(t for t in dr.legend.get_texts() if _same(t.get_text(), _annotation_entry(dr)))
    text = t.get_text()
    t.set_text("red: what is new")
    ok = refused("legend")
    t.set_text(text)
    ok &= check(dr, with_legend=True)
    fig2, plain = figure(lv, tn, B, U)
    ok &= not plain.annotations and check(plain, with_legend=True)
    next(t for t in plain.legend.get_texts() if _same(t.get_text(), "hyperfine level without field and trap light")).set_text(
        _annotation_entry(plain))
    ok &= _expect_refusal(21, lambda: check(plain, with_legend=True), "legend")
    out.append(("21 a scheme with annotations and no legend entry for them is refused, and an entry without them; with it passes", ok))
    # an outline encloses its sublevels and no other: that of |2,+2> stretched over |2,+1>, or one shrunk off its own sublevels, is refused;
    # so is an annotation whose sublevels enclose others
    o = dr.outlines[("sublevels", "ground", 2, (2,))]["patch"]
    v = _poly(o)
    left = v[:, 0] < v[:, 0].mean()
    stretched = v.copy()
    stretched[left, 0] += dr.ax.transData.transform((0.6, 0.0))[0] - v[:, 0].min()
    back = place(o, stretched)
    ok = refused("does not name")
    back()
    back = place(o, np.column_stack([v[:, 0].mean() + 0.5 * (v[:, 0] - v[:, 0].mean()), v[:, 1]]))
    ok &= refused("does not enclose")
    back()
    ok &= check(dr, with_legend=True)
    outer = (Annotation("the outer sublevels", sublevels=(("excited", 2, (-2, 2)),)),)
    ok &= _expect_refusal(21, lambda: figure(lv, tn, B, U, annotations=outer), "keep off")
    out.append(("21 an outline that encloses a sublevel its annotation does not name, or misses one it names, is refused", ok))
    # a block arrow that points away from its outlines, and another artist in the annotation red, are refused
    p = dr.marks[0]["patch"]
    lo = dr.ax.get_ylim()[0] + 0.04 * np.ptp(dr.ax.get_ylim())     # in the empty space under the lowest level, pointing at the edge
    for x in np.linspace(min(l.m for l in dr.levels) - 0.45, max(l.m for l in dr.levels), 13):
        back = place(p, style.block_polygon(dr.ax.transData.transform((x, lo)), (-1.0, 0.0), _px(dr.ax)))
        if not style.annotation_problems(fig, r, _scheme_texts(dr), [dr.legend.get_window_extent(r)]):
            break                                       # the first place there where it covers nothing
        back()
    ok = refused("point")
    back()
    line, = dr.ax.plot([0.0, 0.2], [dr.y[dr.levels[0]]] * 2, color=style.ANNOTATION, lw=0.5)
    ok &= refused("red")
    line.remove()
    ok &= check(dr, with_legend=True)
    line, = plain.ax.plot([0.0, 0.2], [plain.y[plain.levels[0]]] * 2, color=style.ANNOTATION, lw=0.5)
    ok &= _expect_refusal(21, lambda: check(plain), "red")
    out.append(("21 a block arrow that points away, and an artist other than an annotation in the annotation red, are refused", ok))
    # the transitions of the probe and the control from the clock states to F' = 1, outlined where they end, at |1',0>; the tips of the
    # same arrows to F' = 2, at their coinciding virtual levels in one outline that encloses no sublevel; arrows not drawn are refused
    fig3, ends = figure(lv, tn, B, U, annotations=(Annotation("probe and control", arrows=SECOND_RESONANCE),))
    ok = list(ends.outlines) == [("sublevels", "excited", 1, (0,))] and check(ends, with_legend=True)
    fig3, tips = figure(lv, tn, B, U, annotations=(Annotation("probe and control", tips=(("probe", (1, -1), 2), ("control", (2, 1), 2))),))
    ok &= len(tips.outlines) == 1 and next(iter(tips.outlines))[0] == "tips" and len(next(iter(tips.outlines))[1]) == 2
    ok &= check(tips, with_legend=True)
    ok &= _expect_refusal(21, lambda: figure(lv, tn, B, U, annotations=(Annotation("none", arrows=(("probe", (2, 2), 1),)),)), "does not draw")
    out.append(("21 transitions are outlined where they end, and the tips of arrows at their virtual levels; arrows the scheme does not "
                "draw are refused", ok))
    plt.close("all")
    return out


def _test_arrow_look(dr, place):
    """rule 21, the test of selftest() of the look of the block arrows (core.style.block_look_problems), on the scheme dr with annotations:
    each block arrow of the scheme and of the zoom column, and the sample of the legend, is straight, its shaft of one width, flat red
    with a thin black edge and a soft drop shadow beneath it, and the drawing passes. Each breach is refused, next to the same drawing
    passing. place(patch, poly) moves a block arrow onto the display polygon poly and returns what puts it back"""
    from matplotlib.collections import PolyCollection
    refused = lambda words: _expect_refusal(21, lambda: check(dr, with_legend=True), words)
    arrows = [m["patch"] for m in dr.marks] + [m["patch"] for m in dr.zoom_arrows]
    turn = lambda v: abs(np.diff(np.unwrap([np.arctan2(*(d[::-1])) for d in np.diff(0.5 * sum(style._sides(v)), axis=0)]))).sum()
    ok = len(arrows) > len(dr.marks) and all(not style.block_look_problems(a) and turn(_poly(a)) < 1e-6 for a in arrows)
    ok &= check(dr, with_legend=True)
    sample = next(iter(dr.legend.findobj(lambda c: c.get_gid() == style.GID_KEY and type(c).__name__ == "Polygon" and c.get_fill() and
                                         matplotlib.colors.to_hex(c.get_facecolor()) == style.ANNOTATION.lower())))
    key = dr.legend.findobj(lambda c: c.get_gid() == style.GID_KEY)
    ok &= not style.block_shape_problems(sample.get_xy()) and turn(sample.get_xy()) < 1e-6 and \
        not any(getattr(c.get_clip_path(), "_patch", None) is sample for c in key if hasattr(c, "get_clip_path"))
    p = dr.marks[0]["patch"]
    shadow, edge = p.annotation_parts
    v = _poly(p)
    inv = dr.ax.transData.inverted()
    # a highlight: a white band over the arrow, clipped to it, as a part of the annotation or as any artist
    for gid in (style.GID_PART, None):
        band = PolyCollection([inv.transform(v[:len(v) // 2])], facecolors=[(1.0, 1.0, 1.0, 0.4)], zorder=p.get_zorder() + 0.01, gid=gid)
        dr.ax.add_collection(band)
        band.set_clip_path(p)
        ok &= refused("highlight")
        band.remove()
    ok &= check(dr, with_legend=True)
    p.set_alpha(0.6)                                             # a translucent body
    ok &= refused("flat")
    p.set_alpha(None)
    k = (len(v) - 4) // 2                                         # a shaft that tapers to half its width at the tail
    tapered = v.copy()
    for j, f in enumerate(1.0 - 0.5 * np.arange(k) / (k - 1)):
        a, b = 2 + j, len(v) - 3 - j
        mid = 0.5 * (v[a] + v[b])
        tapered[a], tapered[b] = mid + f * (v[a] - mid), mid + f * (v[b] - mid)
    back = place(p, tapered)
    ok &= refused("tapers")
    back()
    tip, d = v[0], style.block_heading(v)
    ok &= not style.block_shape_problems(style.block_polygon(tip, d, _px(dr.ax), bend=1))   # the gentle arc of BLOCK_BEND is a shape
    saved = style.BLOCK_BEND                                      # a shaft that turns by twice that
    try:
        style.BLOCK_BEND = 2 * saved
        style._block_shape.cache_clear()
        bent = style.block_polygon(tip, d, _px(dr.ax), bend=1)
    finally:
        style.BLOCK_BEND = saved
        style._block_shape.cache_clear()
    back = place(p, bent)
    ok &= refused("bends")
    back()
    edge.set_linewidth(3.0 * style.BLOCK_EDGE_PT)                 # a thick edge
    ok &= refused("thin black edge")
    edge.set_linewidth(style.BLOCK_EDGE_PT)
    shadow.set_visible(False)                                     # no shadow, and a shadow above the arrow
    ok &= refused("shadow")
    shadow.set_visible(True)
    z = shadow.get_zorder()
    shadow.set_zorder(p.get_zorder() + 0.1)
    ok &= refused("shadow")
    shadow.set_zorder(z)
    ok &= check(dr, with_legend=True)
    return ok


def _test_zoom_marks():
    """rule 21, the tests of selftest() for the marks of the zoom column (figure(zoom_marks=...)): the Stark shift and the Zeeman splitting
    of F' = 1 marked in its panel pass, each outline around its arrow or its sublevels; and each breach is refused, next to the same drawing
    passing: a mark that names no panel or no shift, a mark not drawn, an outline moved off its shift, a block arrow that carries another
    name, a block arrow moved out of its panel onto its title or over a tag inside it, and a legend without the entry. Returns [(name, ok)]"""
    out = []
    _, _, lv, tn, B, U = _example()
    plt.close("all")
    marks = (("excited", 1, "stark", "Stark shift"), ("excited", 1, "zeeman", "Zeeman splitting"))
    fig, dr = figure(lv, tn, B, U, zoom_marks=marks)
    ok = len(dr.zoom_drawn) == 2 and check(dr, with_legend=True) and style.check(fig)
    panel = next(p_ for p_ in dr.zoom["panels"] if (p_["block"], p_["F"]) == ("excited", 1))
    ok &= all(o[0].axes is panel["ax"] for o, _, _ in dr.zoom_drawn)
    out.append(("21 the Stark shift and the Zeeman splitting marked in the panel of F' = 1 pass, each outline around what it names", ok))
    refused = lambda words: _expect_refusal(21, lambda: check(dr, with_legend=True), words)
    ok = _expect_refusal(21, lambda: figure(lv, tn, B, U, zoom_marks=(("excited", 3, "stark", "a shift"),)), "names no panel")
    ok &= _expect_refusal(21, lambda: figure(lv, tn, B, U, zoom_marks=(("excited", 1, "tilt", "a shift"),)), "names no panel")
    kept = dr.zoom_drawn.pop()
    ok &= refused("not drawn")
    dr.zoom_drawn.append(kept)
    ok &= check(dr, with_legend=True)
    outline, arrow, name = dr.zoom_drawn[0]
    saved = [(a, a.get_xy().copy()) for a in [outline[0]] + outline[0].annotation_parts]
    for a, xy in saved:
        a.set_xy(xy + np.array([0.0, 4.0]))                                        # 4 MHz off the arrow of the Stark shift
    ok &= refused("not around its shift")
    for a, xy in saved:
        a.set_xy(xy)
    ok &= check(dr, with_legend=True)
    text = name.get_text()
    name.set_text("Zeeman\nsplitting")
    ok &= refused("does not carry its label")
    name.set_text(text)
    ok &= check(dr, with_legend=True)
    r = fig.canvas.get_renderer()
    old = _poly(arrow)
    for text, words in ((panel["title"], "out of its axes"), (next(iter(panel["tags"].values())), "covers")):
        box = text.get_window_extent(r)                   # the title above the panel, and a tag inside it
        style.move_block(arrow, old - old[0] + np.array([0.5 * (box.x0 + box.x1), 0.5 * (box.y0 + box.y1)]))
        found = style.annotation_problems(fig, r, style._texts(fig), [dr.legend.get_window_extent(r)])
        ok &= _expect_refusal(21, lambda: check(dr, with_legend=True)) and any(words in f_ for f_ in found)
        style.move_block(arrow, old)
        ok &= check(dr, with_legend=True)
    t = next(t for t in dr.legend.get_texts() if _same(t.get_text(), _annotation_entry(dr)))
    text = t.get_text()                                                           # as wrapped in the legend
    t.set_text("red: what is new")
    ok &= refused("legend")
    t.set_text(text)
    ok &= check(dr, with_legend=True)
    out.append(("21 a mark of the zoom column that names no panel or no shift, is not drawn, has its outline off its shift, carries another "
                "name, reaches out of its panel or covers a tag, or has no legend entry, is refused; in its place it passes", ok))
    plt.close("all")
    return out


def _test_zoom_reach(fresh):
    """rule 16, the test of selftest() for the tags of the zoom: every tag of a panel of 5P1/2 stands above the tip of the highest arrow
    of its row, TAG_GAP_PT above it where nothing is in the way and always within ZOOM_TAG_REACH_PT. A tag raised to half a point beyond the
    reach is refused, and one raised to half a point within it passes. With the tones 60 MHz above |2',0>, the virtual level of the probe
    at m' = +1 lies under that of the control there, closer than ZOOM_JOIN_PT, and its tag joins the row of the control's, whose arrow it
    would otherwise cover; taken out of that row, back above its own tip, it is refused, and so is the row with ZOOM_JOIN_PT half a point
    under the rise from the probe's tip to the control's, while half a point over it passes. Returns whether all hold"""
    global ZOOM_JOIN_PT
    fig, dr = fresh()
    r = fig.canvas.get_renderer()
    panels = [p for p in dr.zoom["panels"] if p["tags"]]
    near = {t: _zoom_reach(dr, p, t, r, row) for p in panels for row in p["rows"] for t in row}
    ok = len(near) == sum(len(p["tags"]) for p in panels) > 0 and max(near.values()) <= ZOOM_TAG_REACH_PT and check(dr, with_legend=True)
    ok &= sum(abs(d - TAG_GAP_PT) < 0.05 for d in near.values()) > len(near) // 2         # most stand at the gap of the scheme's tags
    ok &= all(_zoom_tip(dr, p, t)[1] < p["tags"][t].get_window_extent(r).y0 for p in panels for t in p["tags"])   # all above their tips
    panel = panels[0]
    ax, px = panel["ax"], _px(panel["ax"])
    tag = next(row[0] for row in panel["rows"] if len(row) == 1)
    txt = panel["tags"][tag]
    x, y = ax.transData.transform(txt.get_position())
    d0 = near[tag]
    for extra, refused in ((ZOOM_TAG_REACH_PT - d0 + 0.5, True), (ZOOM_TAG_REACH_PT - d0 - 0.5, False)):
        txt.set_position(tuple(ax.transData.inverted().transform((x, y + extra * px))))
        ok &= _expect_refusal(16, lambda: _check_zoom_reach(dr, panel, r), "farther than") == refused
    txt.set_position(tuple(ax.transData.inverted().transform((x, y + (ZOOM_TAG_REACH_PT - d0 + 0.5) * px))))
    ok &= _expect_refusal(16, lambda: check(dr, with_legend=True), "farther than")
    txt.set_position(tuple(ax.transData.inverted().transform((x, y))))
    ok &= check(dr, with_legend=True)
    # the probe's tag beside the control's at m' = +1, above the higher tip
    _, _, lv, tn, B, U = _example()
    fig, dr = fresh(tones=comb(60.0, B, U, aom_MHz=-800.0))
    r = fig.canvas.get_renderer()
    first = _first(dr)
    panel = dr.zoom["panels"][0]
    ax, px = panel["ax"], _px(panel["ax"])
    joined = [row for row in panel["rows"] if row not in _zoom_rows(dr, panel)]
    ok &= len(joined) == 1 and check(dr, with_legend=True)
    if len(joined) == 1:
        ok &= [dr.tones[first[t].tone].name for t in joined[0]] == ["probe", "control"] and {first[t].e.m for t in joined[0]} == {1}
        low = min(joined[0], key=lambda t: _zoom_tip(dr, panel, t)[1])
        rise = (_zoom_anchor(dr, panel, joined[0])[1] - _zoom_tip(dr, panel, low)[1]) / px
        ok &= TAG_GAP_PT + TAG_PT < rise < ZOOM_JOIN_PT                  # too close for the probe's tag between the two
        saved = ZOOM_JOIN_PT
        try:
            for limit, refused in ((rise - 0.5, True), (rise + 0.5, False)):
                ZOOM_JOIN_PT = limit
                ok &= _expect_refusal(16, lambda: _check_zoom_reach(dr, panel, r), "in the row of a virtual level") == refused
        finally:
            ZOOM_JOIN_PT = saved
        txt = panel["tags"][low]
        keep = txt.get_position()
        tx, ty = _zoom_tip(dr, panel, low)
        txt.set_ha("center")
        txt.set_position(tuple(ax.transData.inverted().transform((tx, ty + TAG_GAP_PT * px))))
        ok &= _expect_refusal(16, lambda: check(dr, with_legend=True), "side by side")
        txt.set_ha("left")
        txt.set_position(keep)
        ok &= check(dr, with_legend=True)
    return ok


def _test_compact(fresh):
    """rule 11, the test of selftest() of the table of the drawn transitions (compact_table): with the table apart, the figure lists every
    arrow once with its Rabi frequency and its detuning, under its tone, in two blocks, and passes. A changed Rabi frequency, a missing row,
    a row moved under another tone, changed notes and a figure without the table are refused. Returns whether all hold"""
    _, _, lv, tn, B, U = _example()
    plt.close("all")
    fig, dr = figure(lv, tn, B, U, separate_table=True)
    c = dr.compact
    ok = c is not None and c["ax"].figure is fig and len(c["heads"]) == 2 and sorted(c["cells"]) == list(range(len(dr.arrows)))
    ok &= all([t.get_text() for t in cells] == _compact_row(dr, i) for i, cells in c["cells"].items())
    ok &= check(dr, with_legend=True) and style.check(fig)
    r = fig.canvas.get_renderer()
    ok &= c["ax"].get_tightbbox(r).y1 < min([dr.ax.get_tightbbox(r).y0] + [p_["ax"].get_tightbbox(r).y0 for p_ in dr.zoom["panels"]])
    refused = lambda words: _expect_refusal(11, lambda: check(dr, with_legend=True), words)
    cell = c["cells"][0][2]
    text = cell.get_text()
    cell.set_text("%.2f" % (float(text) + 0.01))                  # a Rabi frequency changed in the last digit
    ok &= refused("Rabi frequency")
    cell.set_text(text)
    row = c["cells"].pop(0)
    ok &= refused("every arrow once")
    c["cells"][0] = row
    rows = c["body"][0]                                           # the first arrow moved under the second tone of its block
    g = next(k_ for k_, q in enumerate(rows[1:], 1) if len(q) == 1)
    rows[1], rows[g] = rows[g], rows[1]
    ok &= refused("under its tone")
    rows[1], rows[g] = rows[g], rows[1]
    note = c["notes"][-1]
    text = note.get_text()
    note.set_text(text.replace("X(+S+Z=Y)", "X"))
    ok &= refused("notes")
    note.set_text(text)
    ok &= check(dr, with_legend=True)
    c["ax"].set_visible(False)
    ok &= refused("does not give")
    c["ax"].set_visible(True)
    ok &= check(dr, with_legend=True)
    plt.close("all")
    return ok


def _test_far(fresh):
    """rules 3, 4, 5, 6, 11 and 16, the tests of selftest() for the far transitions, those of a tone on the other ground hyperfine level,
    about 6.8 GHz from resonance. The example draws them all, in the band above 5P1/2 (the probe and the F = 1 repumper on F = 2) and in the
    band below (the control and the F = 2 repumper on F = 1), each band beyond its cut, labeled with the ground hyperfine splitting, its
    virtual levels at their energies less or plus exactly that splitting on the one scale, their letters after those near resonance, their
    rows in the table with the full detuning, the legend saying what they are, and their names at the edges of the zoom in lines of their
    own; and it passes. Each breach is refused next to it: a far arrow left out, or listed apart as the earlier drawing did; a band drawn into
    the excited manifold, where its arrows would read as near resonance, or without its cut; a letter of a far arrow taken before one near
    resonance; a legend without the clause; a name of a far virtual level among those near resonance at the edge of the zoom. A bounded drawn
    range still lists what lies beyond it in the table. Returns [(name, ok)]"""
    import copy
    out = []
    fig, dr = fresh()
    far = [a for a in dr.arrows if a.band]
    ex = [dr.y[l] for l in dr.levels if l.block == "excited"]
    near_top = max(ex + [a.tip[1] for a in dr.arrows if a.band == 0])
    opt = next(c for c in dr.cuts if c["kind"] == "optical")
    ok = len(far) == 24 and not dr.outside and {a.band for a in far} == {1, -1} and check(dr, with_legend=True)
    ok &= all(a.tip[1] > near_top for a in far if a.band > 0) and all(opt["y1"] <= a.tip[1] < min(ex) for a in far if a.band < 0)
    for band in (1, -1):                                 # one offset per band: the virtual levels keep their positions relative to one another
        off = [a.tip[1] - (a.g.E + dr.tones[a.tone].freq - band * HFS_MHZ) for a in far if a.band == band]
        ok &= np.ptp(off) < 1e-9 and abs(off[0] - dr.band_offset[band]) < 1e-9
    ok &= all(abs(a.detuning) > 0.7 * HFS_MHZ for a in far) and all(abs(a.detuning) < 0.35 * HFS_MHZ for a in dr.arrows if not a.band)
    rows = {i: _row(dr, i) for i, a in enumerate(dr.arrows) if a.band}
    ok &= all(abs(float(r_[4].split("(")[0].replace("−", "-"))) > 0.7 * HFS_MHZ for r_ in rows.values())
    ok &= all(i in dr.table["cells"] for i in rows)
    out.append(("3 the far transitions drawn in two bands beyond their cuts, labeled with the ground hyperfine splitting, each on the one "
                "scale, with their full detunings in the table", ok))
    # rule 4: a far arrow left out, or the far transitions listed apart as transitions beyond the drawn range, are refused
    d2 = copy.copy(dr)
    d2.arrows = [a for a in dr.arrows if not a.band]
    d2.cuts = [c for c in dr.cuts if not c["kind"].startswith("far")]
    d2.band_offset = {0: dr.excited_offset}
    d2.tags = {i: dr.tags[dr.arrows.index(a)] for i, a in enumerate(d2.arrows)}
    ok = _expect_refusal(4, lambda: check(d2), "missing")
    d2.outside = far
    ok &= _expect_refusal(4, lambda: check(d2), "left out of the drawing")
    d3 = copy.copy(dr)                                   # one far arrow left out of a drawing that keeps the rest
    d3.arrows = [a for a in dr.arrows if a is not far[0]]
    d3.tags = {i: dr.tags[dr.arrows.index(a)] for i, a in enumerate(d3.arrows)}
    ok &= _expect_refusal(4, lambda: check(d3), "missing")
    # a bounded drawn range: what lies beyond it, near resonance or far, is listed apart, and the drawing passes
    _, ax, lv, tn, B, U = _example()
    narrow = draw(ax, lv, tn, B, U, window_MHz=400.0)
    ok &= len(narrow.outside) > 0 and not any(abs(_band_energy(a, tn) - np.clip(_band_energy(a, tn), min(l.E for l in lv if l.block ==
                                                                                                                "excited"),
                                                                                 max(l.E for l in lv if l.block == "excited"))) > 400.0
                                                     for a in narrow.arrows) and check(narrow)
    plt.close("all")
    out.append(("4 every transition drawn, the far ones included; a far arrow left out, or listed apart, is refused; a bounded range lists "
                "the rest in the table", ok))
    # rules 3 and 5: the band above drawn into the excited manifold, its arrows, bars and tags moved with it so that each ends where its
    # offset says, is refused; so is a band without its cut, and a far arrow moved to its true energy on the scale of the excited block
    fig, dr = fresh()
    shift = dr.excited_offset - dr.band_offset[1]
    dr.band_offset[1] = dr.excited_offset
    for a in dr.arrows:
        if a.band > 0:
            a.tip = (a.tip[0], a.tip[1] + shift)
            a.patch.set_positions(a.start, a.tip)
    for key, bar in dr.bars.items():
        if any(_bar_key(a) == key and a.band > 0 for a in dr.arrows):
            bar.set_ydata(bar.get_ydata() + shift)
    ok = _expect_refusal(3, lambda: check(dr), "within the excited manifold")
    fig, dr = fresh()
    dr.cuts = [c for c in dr.cuts if c["kind"] != "far below"]
    ok &= _expect_refusal(3, lambda: check(dr), "one cut")
    fig, dr = fresh()
    a = next(a for a in dr.arrows if a.band > 0)
    a.patch.set_positions(a.start, (a.tip[0], a.g.E + dr.tones[a.tone].freq - HFS_MHZ + dr.excited_offset))
    ok &= _expect_refusal(5, lambda: check(dr), "does not end")
    plt.close("all")
    out.append(("3 a band of far virtual levels drawn into the excited manifold, or without its cut, and a far arrow ended within the "
                "manifold, are refused", ok))
    # rule 6: the letters near resonance first; a letter of a far arrow swapped with one near resonance, with its texts, is refused
    fig, dr = fresh()
    first = _first(dr)
    ok = max(_tag_index(t) for t, a in first.items() if not a.band) < min(_tag_index(t) for t, a in first.items() if a.band)
    tn_, tf = next(t for t, a in first.items() if not a.band), next(t for t, a in first.items() if a.band)
    swap = {tn_: tf, tf: tn_}
    dr.tags = {i: swap.get(t, t) for i, t in dr.tags.items()}
    dr.tag_texts[tn_], dr.tag_texts[tf] = dr.tag_texts[tf], dr.tag_texts[tn_]
    for t in (tn_, tf):
        dr.tag_texts[t].set_text(t)
    for row in dr.ground_tags.values():
        for txt in row:
            txt.set_text(swap.get(txt.get_text(), txt.get_text()))
    ok &= _expect_refusal(6, lambda: check(dr), "first letters")
    plt.close("all")
    out.append(("6 the letters of the arrows near resonance first, then those of the bands above and below", ok))
    # rules 5 and 11: the legend says what the arrows beyond a cut are; without the clause it is refused
    fig, dr = fresh()
    entry = _virtual_entry(dr)
    ok = "beyond a cut" in entry and "6.8 GHz" in entry
    t = next(t for t in dr.legend.get_texts() if _same(t.get_text(), entry))
    t.set_text(entry.split(". Arrows ending")[0])
    ok &= _expect_refusal(5, lambda: check(dr, with_legend=True), "virtual levels")
    plt.close("all")
    out.append(("11 the legend says what the arrows ending beyond a cut are", ok))
    # rule 16: the far virtual levels named at the edges of the zoom, in lines of their own at the very edge; a far name moved into the line
    # of the names near resonance is refused
    fig, dr = fresh()
    far_tags = _far_tags(dr)
    edges = {t for p_ in dr.zoom["panels"] for t in p_["edges"]}
    ok = far_tags <= edges and check(dr, with_legend=True)
    panel = next(p_ for p_ in dr.zoom["panels"] if set(p_["edges"]) & far_tags and set(p_["edges"]) - far_tags)
    tf = next(t for t in panel["edges"] if t in far_tags)
    tn_ = next(t for t in panel["edges"] if t not in far_tags)
    panel["edges"][tf].set_position((panel["edges"][tf].get_position()[0], panel["edges"][tn_].get_position()[1]))
    ok &= _expect_refusal(16, lambda: check(dr, with_legend=True), "lines of their own")
    plt.close("all")
    out.append(("16 the far virtual levels named at the edges of the zoom, in lines of their own at the very edge", ok))
    return out


def _expect_refusal(rule, fn, words=""):
    """whether fn is refused under the rule, with a message that contains words"""
    try:
        fn()
    except SchemeError as err:
        return str(err).startswith("rule %d:" % rule) and words in str(err)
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
    ok &= sorted(c["kind"] for c in dr.cuts) == ["far above", "far below", "hyperfine", "optical"]
    ok &= all(_cut_text(c) == "visual cut:\n6.834682610904290 GHz" for c in dr.cuts if c["kind"].startswith("far"))
    ok &= _cut_text(dict(kind="optical")) == "visual cut:\n377.107463380 THz\n(794.978851156 nm)" and \
        _cut_text(dict(kind="hyperfine")) == "visual cut:\n6.834682610904290 GHz"
    digits = lambda t: float(t.split("(")[0].replace(" ", ""))          # the value of a literature text without its uncertainty
    ok &= abs(digits(k.D1_F_TEXT) - k.D1["f_Hz"] / 1e12) < 1e-12 and abs(digits(k.D1_WAVELENGTH_TEXT) - k.D1["wavelength_nm"]) < 1e-12 \
        and abs(digits(k.GROUND_HFS_TEXT) - k.GROUND_HFS_MHZ / 1e3) < 1e-14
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
    dr.bars.pop(_bar_key(dr.arrows[0]))
    ok &= _expect_refusal(5, lambda: check(dr))
    plt.close("all")
    results.append(("5 tips at the sublevel center, at the tone frequency", ok))
    results.append(("5 every arrow marks its virtual level, also one nearest to an excited hyperfine level without its m",
                    _test_every_virtual_level(fresh)))
    plt.close("all")
    results.append(("5 coinciding virtual levels in alternating colors, none hidden under another", _test_shared_virtual_level(fresh)))
    plt.close("all")
    results += _test_far(fresh)
    plt.close("all")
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
        all(c in [v.lower() for v in style.TONE_PALETTE] for c in colors)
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
    results.append(("8 one color per tone, the four colors of the tone palette apart from those of the dark states", ok))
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
    results.append(("11 with its table apart, the figure keeps the Rabi frequency and the detuning of every drawn transition, under its "
                    "tone, in two blocks under the scheme and the zoom column. A changed value, a missing row, a row under another tone "
                    "and a figure without them are refused", _test_compact(fresh)))
    # 6 and 16: the legend says what the letters of the arrows are, and what the zoom column draws: the arrows of the Stark shifts and
    # the names of the virtual levels beyond a panel, near resonance and far (rule 3). A legend without one of them is refused
    fig, dr = fresh()
    entries = _zoom_entries(dr)
    ok = [k_ for k_, _ in entries] == ["stark", "edge", "edge"] and check(dr, with_legend=True)     # near resonance, and far
    for rule, label in [(6, _tag_entry(dr))] + [(16, lab) for _, lab in entries]:
        t = next(t for t in dr.legend.get_texts() if _same(t.get_text(), label))
        text = t.get_text()
        t.set_text("a mark of the figure")
        ok &= _expect_refusal(rule, lambda: check(dr, with_legend=True), "legend")
        t.set_text(text)
    ok &= check(dr, with_legend=True)
    fig, bare = fresh(bare=True)                       # without field and trap light the zoom column draws no arrow of a Stark shift
    ok &= not any(k_ == "stark" for k_, _ in _zoom_entries(bare)) and check(bare, with_legend=True)
    plt.close("all")
    results.append(("6 and 16 the legend says what the letters of the arrows are, and what the zoom column draws: the arrow of a Stark "
                    "shift and the names of the virtual levels beyond a panel", ok))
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
    # 15. all transitions: the sigma+ probe draws 2 + 3 arrows from F = 1 and 3 + 4 from F = 2 beyond the cut above 5P1/2, the sigma-
    # control 3 + 4 from F = 2 and 2 + 3 from F = 1 beyond the cut below, and so the repumpers of the same polarizations
    fig, dr = fresh()
    count = {}
    for a in dr.arrows:
        key = (dr.tones[a.tone].name, a.g.F, a.e.F, a.band)
        count[key] = count.get(key, 0) + 1
    ok = count == {("probe", 1, 1, 0): 2, ("probe", 1, 2, 0): 3, ("probe", 2, 1, 1): 3, ("probe", 2, 2, 1): 4,
                   ("control", 2, 1, 0): 3, ("control", 2, 2, 0): 4, ("control", 1, 1, -1): 2, ("control", 1, 2, -1): 3,
                   ("F = 1 repumper", 1, 1, 0): 2, ("F = 1 repumper", 1, 2, 0): 3, ("F = 1 repumper", 2, 1, 1): 3, ("F = 1 repumper", 2, 2, 1): 4,
                   ("F = 2 repumper", 2, 1, 0): 3, ("F = 2 repumper", 2, 2, 0): 4, ("F = 2 repumper", 1, 1, -1): 2, ("F = 2 repumper", 1, 2, -1): 3}
    plt.close("all")
    results.append(("15 all transitions of the four tones: 2 + 3 from F = 1 and 3 + 4 from F = 2 near resonance, and the far ones from the "
                    "other ground hyperfine level beyond their cuts", ok))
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
    # with the table in a figure of its own, the scheme keeps its zoom column and the table still lists every arrow
    fig, dr = figure(lv, tn, B, U, separate_table=True)
    ok &= dr.table["ax"].figure is dr.table_figure is not fig and check(dr, with_legend=True)
    plt.close("all")
    results.append(("16 the zoom of each hyperfine level, its energy scale on the right, with the table beside or apart", ok))
    results.append(("16 the tags of the zoom just above the tips of their arrows, a tag that has no room joining the row of the arrow above "
                    "it; one farther than %g pt, or joined to a tip more than %.1f pt above its own, is refused" % (ZOOM_TAG_REACH_PT,
                                                                                                         ZOOM_JOIN_PT), _test_zoom_reach(fresh)))
    plt.close("all")
    # 17. the arrows in the zoom: each the line of its arrow in the scheme through its tip, with the slope it has there, cut to the panel;
    # a removed, a moved and a widened zoom arrow are refused
    fig, dr = fresh()
    first = _first(dr)
    drawn = [(tag, q) for p_ in dr.zoom["panels"] for tag, q in p_["arrows"].items()]
    ok = len(drawn) > 0 and check(dr, with_legend=True)
    ok &= any(getattr(q, "head", "") == "end" for _, q in drawn)                       # some arrows end in their panel, with a head
    ok &= any(p_["block"] == "ground" and p_["arrows"] for p_ in dr.zoom["panels"])    # the ground panels draw their arrows too
    for p_ in dr.zoom["panels"]:
        for tag, q in p_["arrows"].items():                                            # each at the angle of its arrow on the page
            a = first[tag]
            (x0, y0), (x1, y1) = p_["ax"].transData.transform(np.array(q._posA_posB, float))
            dx, dy = _page_direction(dr, a)
            ok &= abs(np.arctan2(y1 - y0, x1 - x0) - np.arctan2(dy, dx)) < 1e-6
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
    # a figure on the line of its own sublevel, and one on the bar of a virtual level next to its sublevel, are refused as covering them
    fig, dr = figure(lv, tn, B, U, populations=pops)
    l, t = next(iter(dr.pop_texts.items()))
    t.set_ha("center")
    t.set_va("center")
    t.set_position((l.m, dr.y[l]))
    ok &= _expect_refusal(18, lambda: check(dr), "covers")
    fig, dr = figure(lv, tn, B, U, populations=pops)
    r = fig.canvas.get_renderer()
    near = []
    for (it, _, e), bar in dr.bars.items():
        bx, by = 0.5 * (bar.get_xdata()[0] + bar.get_xdata()[1]), bar.get_ydata()[0]
        near.append((np.hypot(*(dr.ax.transData.transform((bx, by)) - dr.ax.transData.transform((e.m, dr.y[e])))), e, bx, by))
    _, e, bx, by = min(near, key=lambda q: q[0])
    t = dr.pop_texts[e]
    t.set_ha("center")
    t.set_va("center")
    t.set_position((bx, by))
    ok &= _reach(t.get_window_extent(r), *dr.ax.transData.transform((e.m, dr.y[e]))) < POP_REACH_PX
    ok &= _expect_refusal(18, lambda: check(dr), "covers")
    fig, dr = figure(lv, tn, B, U, populations=pops)
    l, t = next((l, t) for l, t in dr.pop_texts.items() if l.block == "ground" and l.m < max(q.m for q in dr.levels if q.block == "ground"
                                                                                                and q.F == l.F))
    t.set_ha("left")
    t.set_position((l.m + HALF_WIDTH + 0.05, t.get_position()[1]))
    ok &= _expect_refusal(18, lambda: check(dr), "at its line")
    plt.close("all")
    results.append(("18 the population of every sublevel next to it", ok))
    # the highest row, above the sublevels of F' = 2: each figure centered on its sublevel; one moved sideways, by a few points or to the side
    # of the arrows where the figures of the other rows stand (as they stood in this row before), is refused
    fig, dr = figure(lv, tn, B, U, populations=pops)
    r = fig.canvas.get_renderer()
    top = [l for l in dr.levels if (l.block, l.F) == _top_level(dr)]
    centers = [(dr.pop_texts[l].get_window_extent(r), dr.ax.transData.transform((l.m, dr.y[l]))) for l in top]
    ok = _top_level(dr) == ("excited", 2) and len(top) == 5 and check(dr, with_legend=True)
    ok &= all(abs(0.5 * (b.x0 + b.x1) - c[0]) < 0.5 and b.y0 > c[1] for b, c in centers)
    l = top[0]
    t = dr.pop_texts[l]
    x, y = dr.ax.transData.transform(t.get_position())
    for dx, ha in ((3.0 * _px(dr.ax), "center"), (0.5 * HALO_PT * _px(dr.ax) + 2.0, "left")):
        t.set_ha(ha)
        t.set_position(tuple(dr.ax.transData.inverted().transform((x + dx if ha == "center" else
                                                                       dr.ax.transData.transform((l.m, 0))[0] + dx, y))))
        ok &= _expect_refusal(18, lambda: check(dr), "not centered")
    t.set_ha("center")
    t.set_position(tuple(dr.ax.transData.inverted().transform((x, y))))
    ok &= check(dr, with_legend=True)
    plt.close("all")
    results.append(("18 the highest row of populations centered above the sublevels of F' = 2; a figure moved sideways is refused", ok))
    # 19. settings: stated above the scheme when given; a changed value and a missing statement are refused
    st = dict(eom_MHz=7809.68, beta=0.5562, aom_MHz=-974.984, R=0.5)
    fig, dr = figure(lv, tn, B, U, settings=st)
    words = " ".join(dr.header.get_text().split()) if dr.header is not None else ""     # the no-break spaces read as spaces
    ok = dr.header is not None and check(dr, with_legend=True) and all(w in words for w in (
        "f$_{EOM}$ = 7810 MHz", "β = 0.556", "f$_A$ = −975 MHz", "|f$_A$|/2 = 487 MHz", "R = 0.50"))    # to the digits of the pages
    dr.header.set_text(dr.header.get_text().replace("0.556", "0.557"))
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
    # the modulators named EOM and AOM above the scheme, defined once each in the legend. A second definition is refused
    fig, dr = figure(lv, tn, B, U, settings=st)
    words = " ".join(dr.header.get_text().split())
    ok = words.startswith("EOM: ") and "AOM: " in words and "modulator" not in words and check(dr, with_legend=True)
    t = next(t for t in dr.legend.get_texts() if _same(t.get_text(), "hyperfine level without field and trap light"))
    t.set_text("hyperfine level without field and trap light, as the electro-optic modulator (EOM) leaves it")
    ok &= _expect_refusal(19, lambda: check(dr, with_legend=True), "EOM")
    t.set_text("hyperfine level without field and trap light")
    ok &= check(dr, with_legend=True)
    fig, dr = figure(lv, tn, B, U, sidebands=False)        # without the modulators, neither is named
    ok &= not any("modulator" in x.get_text() for x in dr.legend.get_texts()) and check(dr, with_legend=True)
    plt.close("all")
    results.append(("19 the modulators named EOM and AOM above the scheme, each defined once in the legend", ok))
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
    # 21. the annotations of what a chapter adds
    results += _test_annotations()
    results += _test_zoom_marks()
    if verbose:
        for name, good in results:
            print("%s level scheme rule %s" % ("PASS" if good else "FAIL", name))
    return all(g for _, g in results)


if __name__ == "__main__":
    import sys
    sys.exit(0 if selftest() else 1)
