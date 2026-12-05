"""The parameters of the apparatus and of the study, in one place, with the chapter in which each enters the model.

Every chapter page carries the table that parameters.table(chapter) returns, between the markers <!-- begin parameters --> and
<!-- end parameters -->; core/pages.py writes it and the checks of each chapter refuse a page whose table differs. The numerical values are
computed from core/constants.py and core/trap.py, never typed, so a table cannot disagree with a computation.
"""
from dataclasses import dataclass
from . import constants as k, trap, structure

# the settings of the apparatus that are not physical constants
R_MAX = 0.5                             # largest power of the backward beam at the atoms over that of the forward beam
EOM_MAX_GHZ = 10.0                      # largest modulation frequency of the fiber electro-optic modulator
T_RADIAL_UK, T_AXIAL_UK = 200.0, 30.0   # temperatures of the cloud at the start of cooling
COOLING_TIME_MS = 10.0
CLOCK_FIELD_G = structure.clock_field(trap.depth_MHz())


@dataclass(frozen=True)
class Parameter:
    quantity: str
    value: str
    enters: str          # how it enters the model
    since: int           # the first chapter in which it enters
    until: int = 99      # the last chapter in which it is used with this value


def _fmt(x, digits):
    return "%.*f" % (digits, x)


PARAMETERS = [
    Parameter("trap wavelength", "1064 nm", "the lattice depth, the axial frequency and the Lamb–Dicke parameter", 1),
    Parameter("trap beams", "two counter-propagating beams of %g mW each, with the same linear polarization" % (1e3 * trap.TRAP_POWER_W),
              "a standing wave with an antinode intensity of four times the peak intensity of one beam", 1),
    Parameter("trap mode", "LP01, 1/e² intensity radius %g µm" % trap.MODE_RADIUS_UM, "the intensity on the fiber axis", 1),
    Parameter("lattice depth U/h on the axis", "%s MHz (%s µK)" % (_fmt(trap.depth_MHz(), 2), _fmt(trap.depth_uK(), 1)), "derived", 1),
    Parameter("axial trap frequency ω_z/2π", "%s kHz" % _fmt(trap.axial_frequency_kHz(), 2), "derived; the motion is harmonic", 1),
    Parameter("Lamb–Dicke parameter η of one 795 nm photon", _fmt(trap.lamb_dicke(), 3), "derived", 1),
    Parameter("axial levels below the depth", "%d" % trap.bound_levels(), "the axial levels kept; a recoil above them is loss", 1),
    Parameter("cooling transition", "D1 line, %s nm, Γ/2π = %s MHz" % (_fmt(k.D1["wavelength_nm"], 2), _fmt(k.D1["gamma_MHz"], 2)),
              "the Λ system \\|1,−1⟩, \\|2,+1⟩, \\|2′,0⟩", 1),
    Parameter("control and probe", "control σ⁻ along +z on \\|2,+1⟩ → \\|2′,0⟩; probe σ⁺ along −z on \\|1,−1⟩ → \\|2′,0⟩",
              "the two fields of the Λ system; their detunings and powers are the four settings", 1),
    Parameter("795 nm mode", "LP01 with the 1/e² intensity radius of the 1064 nm mode, %g µm, as an assumption" % trap.MODE_RADIUS_UM,
              "the Rabi frequency per unit power", 1, 9),
    Parameter("795 nm mode, revised", "LP01 of the fiber whose 1064 nm mode has a 1/e² intensity radius of %g µm" % trap.MODE_RADIUS_UM,
              "the Rabi frequency per unit power", 10),
    Parameter("start", "thermal axial state at %g µK (⟨n⟩ = %s) in \\|1,−1⟩" % (T_AXIAL_UK, _fmt(trap.thermal_occupation(T_AXIAL_UK), 3)),
              "the initial state", 1),
    Parameter("cooling time", "%g ms" % COOLING_TIME_MS, "the figure of merit ⟨n⟩ after this time", 1),
    Parameter("excited hyperfine interval", "%s MHz" % _fmt(k.EXCITED_HFS_MHZ, 2), "the sixteen sublevels of the D1 line", 2),
    Parameter("repumping tones", "F = 1 repumper σ⁻ along +z; F = 2 repumper σ⁺ along −z", "return the atom to the clock pair; their "
              "detunings and powers are settings", 2),
    Parameter("optical setup", "one laser; a fiber electro-optic modulator, up to %g GHz; an acousto-optic modulator passed twice by the "
              "backward beam; a quarter-wave plate before the retro-reflecting mirror" % EOM_MAX_GHZ,
              "the frequencies, powers and polarizations of the four tones", 3),
    Parameter("settings of the setup", "modulation frequency f_EOM and index β, acousto-optic shift f_A of either sign, back-reflection "
              "R ≤ %.1f" % R_MAX, "optimized with the detuning and the forward power", 3),
    Parameter("magnetic field", "%s G along the fiber axis, at which the clock frequency in the lattice is stationary in the field"
              % _fmt(CLOCK_FIELD_G, 3), "the Zeeman shifts, diagonalized with the hyperfine and Stark terms", 4, 4),
    Parameter("magnetic field, optimized", "along the fiber axis", "a fifth setting, which places the second dark resonance", 5),
    Parameter("trap polarization", "linear, transverse to the axis", "no vector light shift; the Stark shift is diagonalized with the "
              "hyperfine and Zeeman terms", 4),
    Parameter("radial temperature", "%g µK" % T_RADIAL_UK, "the radial positions of the atoms", 7),
]


def table(chapter):
    """the markdown table of the parameters for the given chapter: each with its value and how it enters, or the chapter it enters in"""
    rows = ["| quantity | value | in this chapter |", "|---|---|---|"]
    for p in PARAMETERS:
        if p.since <= chapter <= p.until:
            role = p.enters
        elif chapter < p.since:
            role = "enters in chapter %d" % p.since
        else:
            continue
        rows.append("| %s | %s | %s |" % (p.quantity, p.value, role))
    return "\n".join(rows)
