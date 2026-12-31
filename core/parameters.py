"""The parameters of the apparatus and of the study, in one place, with the chapter in which each enters the model.

Every chapter page carries the table that parameters.table(chapter) returns, between the markers <!-- begin parameters --> and
<!-- end parameters -->; core/pages.py writes it and the checks of each chapter refuse a page whose table differs. The values are the
choices of config.py and the quantities computed from them and from core/constants.py, never typed, so a table cannot disagree with a
computation.
"""
from dataclasses import dataclass
import config
from . import constants as k, trap, structure, motion

# the choices of config.py, under the names the modules use
R_MAX, EOM_MAX_GHZ, STARTS, COOLING_TIME_MS = config.R_MAX, config.EOM_MAX_GHZ, config.STARTS, config.COOLING_TIME_MS
T_RADIAL_UK, T_AXIAL_UK = STARTS["default"]
CLOCK_FIELD_G = structure.clock_field(trap.depth_MHz(), vars(config)["LATTICE_CIRCULAR"])          # vars() leaves the polarization of the lattice light free for a process that sets it after this import (core.trap)


@dataclass(frozen=True)
class Parameter:
    quantity: str
    value: str
    enters: str          # how it enters the model
    since: int           # the first chapter in which it enters
    until: int = 99      # the last chapter in which it is used with this value


def _levels():
    """the axial levels kept at each distance from the axis by the radial motion (core.orbits, imported here late: it imports this module)"""
    from . import orbits
    return orbits.LEVELS


def _fmt(x, digits):
    return "%.*f" % (digits, x)


def _lattice_occupation(T_uK):
    """the mean level of the thermal distribution over the kept levels of the lattice site"""
    p = motion.thermal(motion.LATTICE, motion.LATTICE.bound, T_uK)
    return float(p @ range(len(p)))


PARAMETERS = [
    Parameter("trap wavelength", "%g nm" % config.TRAP_WAVELENGTH_NM, "the lattice depth, the axial frequency and the Lamb–Dicke parameter", 1),
    Parameter("trap beams", "two counter-propagating beams of %g mW each, with the same linear polarization" % (1e3 * trap.TRAP_POWER_W),
              "a standing wave with an antinode intensity of four times the peak intensity of one beam", 1, 15),
    Parameter("trap beams, stronger", "two counter-propagating beams of %g W each, with the same linear polarization" % config.TRAP_POWER_STRONG_W,
              "a deeper lattice, a higher axial frequency and a smaller Lamb–Dicke parameter", 16, 16),
    Parameter("trap mode", "LP01, 1/e² intensity radius %g µm" % trap.MODE_RADIUS_UM, "the intensity on the fiber axis", 1),
    Parameter("lattice depth U/h on the axis", "%s MHz (%s µK)" % (_fmt(trap.depth_MHz(), 2), _fmt(trap.depth_uK(), 1)), "derived", 1),
    Parameter("axial trap frequency ω_z/2π", "%s kHz" % _fmt(trap.axial_frequency_kHz(), 2), "derived from the curvature of the site at its bottom", 1),
    Parameter("Lamb–Dicke parameter η of one 795 nm photon", _fmt(trap.lamb_dicke(), 3), "derived", 1),
    Parameter("axial motion", "harmonic oscillator of frequency ω_z, the curvature of the site", "%d levels below the depth kept, and a recoil "
              "above them is loss" % trap.bound_levels(), 1, 1),
    Parameter("axial motion, lattice site", "bound states of the site U sin²(k_t z) of the standing wave",
              "%d levels kept, and a recoil above them is loss" % motion.LATTICE.bound, 2, 8),
    Parameter("axial motion, lattice site, truncated", "the lowest {levels} bound states of the site where the atom is, or all of them where "
              "the site holds fewer", "a recoil above them is loss", 9),
    Parameter("magnetic field", "none", "no Zeeman shifts. The polarizations are labeled about the fiber axis z. The field enters in chapter 5",
              1, 4),
    Parameter("cooling transition", "D1 line, %s nm, Γ/2π = %s MHz" % (_fmt(k.D1["wavelength_nm"], 2), _fmt(k.D1["gamma_MHz"], 2)),
              "the Λ system \\|1,−1⟩, \\|2,+1⟩, \\|2′,0⟩", 1),
    Parameter("control and probe", "control σ⁻ along +z on \\|2,+1⟩ → \\|2′,0⟩, probe σ⁺ along −z on \\|1,−1⟩ → \\|2′,0⟩",
              "the two fields of the Λ system, whose detunings and powers are the four settings", 1),
    Parameter("795 nm mode", "LP01 with the 1/e² intensity radius of the 1064 nm mode, %g µm, as an assumption" % trap.MODE_RADIUS_UM,
              "the Rabi frequency per unit power", 1, 12),
    Parameter("795 nm mode, revised", "LP01 of the fiber whose 1064 nm mode has a 1/e² intensity radius of %g µm" % trap.MODE_RADIUS_UM,
              "the Rabi frequency per unit power", 13),
    Parameter("start: internal state, radial/axial temperature", "all atoms in \\|1,−1⟩, every other sublevel empty. %s" % ", ".join(
        "%s %g/%g µK (⟨n⟩ = %s)" % (k, STARTS[k.lower()][0], STARTS[k.lower()][1], _fmt(trap.thermal_occupation(STARTS[k.lower()][1]), 3))
        for k in ("Default", "colder", "hotter")),
        "the internal state is that of a complete optical pumping, which the model assumes. The axial temperature sets the "
        "thermal distribution over the harmonic levels, and the radial temperature acts from chapter 8", 1, 1),
    Parameter("start: internal state, radial/axial temperature, in the lattice site", "all atoms in \\|1,−1⟩, every other sublevel empty. %s" % ", ".join(
        "%s %g/%g µK (⟨n⟩ = %s)" % (k, STARTS[k.lower()][0], STARTS[k.lower()][1], _fmt(_lattice_occupation(STARTS[k.lower()][1]), 3))
        for k in ("Default", "colder", "hotter")),
        "the internal state is that of a complete optical pumping, which the model assumes. The axial temperature sets the "
        "thermal distribution over the bound levels of the site, and the radial temperature acts from chapter 8", 2),
    Parameter("cooling time", "%g ms" % COOLING_TIME_MS, "the figure of merit ⟨n⟩ after this time", 1),
    Parameter("excited hyperfine interval", "%s MHz" % _fmt(k.EXCITED_HFS_MHZ, 2), "the sixteen sublevels of the D1 line", 3),
    Parameter("repumping tones", "F = 1 repumper σ⁻ along +z, F = 2 repumper σ⁺ along −z", "return the atom to the clock pair, and their "
              "detunings and powers are settings", 3),
    Parameter("coherent Λ systems", "the clock pair through \\|2′,0⟩", "one block of the master equation, and every other coupling enters "
              "through its light shift and its scattering rate", 3, 5),
    Parameter("coherent Λ systems, two", "the clock pair through \\|2′,0⟩, and \\|1,0⟩ with \\|2,+2⟩ through \\|2′,+1⟩",
              "two blocks of the master equation, each with its dark state", 6),
    Parameter("paths through F′ = 1", "eliminated: the scattering of each ground sublevel through F′ = 1 added separately",
              "no interference between the paths through F′ = 1 and F′ = 2", 3, 6),
    Parameter("paths through F′ = 1, coherent", "each Λ system also through \\|1′,0⟩ or \\|1′,+1⟩",
              "the master equation keeps both excited sublevels of each Λ system, and the two paths interfere", 7),
    Parameter("optical setup", "one laser, a fiber electro-optic modulator up to %g GHz, an acousto-optic modulator passed twice by the "
              "backward beam and a quarter-wave plate before the retro-reflecting mirror" % EOM_MAX_GHZ,
              "the frequencies, powers and polarizations of the four tones", 4),
    Parameter("settings of the setup", "modulation frequency f_EOM and index β, acousto-optic frequency shift f_A of either sign, back-reflection "
              "R ≤ %.1f" % R_MAX, "optimized with the detuning and the forward power", 4),
    Parameter("magnetic field", "%s G along the fiber axis, at which the clock frequency in the lattice is stationary in the field"
              % _fmt(CLOCK_FIELD_G, 3), "the Zeeman shifts, diagonalized with the hyperfine and Stark terms", 5, 5),
    Parameter("magnetic field, optimized", "along the fiber axis", "a setting of the search, which shifts the second dark resonance against the first", 6),
    Parameter("trap polarization", "linear, transverse to the axis", "no vector light shift, and the Stark shift is diagonalized with the "
              "hyperfine and Zeeman terms", 5),
    Parameter("position of the atoms", "on the fiber axis, at the bottom of a lattice site", "all atoms share the same dynamics", 1, 7),
    Parameter("position of the atoms, distributed", "Maxwell–Boltzmann in the radial and axial potential at the temperatures of the start",
              "the light shifts and Rabi frequencies vary across the cloud", 8),
    Parameter("radial motion", "classical orbits of the bound atoms, thermal at the radial temperature of the start, a hundred times slower "
              "than the axial motion", "each atom cools along its orbit as an atom at rest at its present radius would", 9, 9),
    Parameter("radial motion, followed", "classical orbits of the bound atoms, thermal at the radial temperature of the start, a hundred "
              "times slower than the axial motion", "the state of each atom evolves with the fields of the site where the atom is. The axial "
              "levels keep their index, and a level that the site no longer binds is loss", 10),
    Parameter("spontaneous emission", "quantum jumps, each with the axial recoil and the transverse recoil of the emitted photon",
              "trajectories of single atoms, and the radial heating by the transverse recoil", 10),
]


def table(chapter, first=1):
    """the markdown table of the parameters for the given chapter: in the first chapter of the model, every parameter it uses with its
    value and how it enters; in each later chapter, only the parameters that the chapter adds or changes"""
    rows = ["| quantity | value | in this chapter |", "|---|---|---|"]
    for p in PARAMETERS:
        if (p.since <= chapter <= p.until) if chapter == first else p.since == chapter:
            rows.append("| %s | %s | %s |" % (p.quantity, p.value.replace("{levels}", str(_levels())), p.enters))
    assert len(rows) > 2, "chapter %d adds no parameter" % chapter
    return "\n".join(rows)
