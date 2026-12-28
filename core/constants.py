"""Physical constants and the atomic data of the study, each with its source. SI units unless the name states otherwise. Nothing here is a
choice of the study and nothing here is to be edited; the choices (the lattice, the clouds, the devices) are in config.py at the root of the
repository.

Sources:
    [CODATA]   E. Tiesinga et al., Rev. Mod. Phys. 93, 025010 (2021), the 2018 CODATA values.
    [Steck]    D. A. Steck, "Rubidium 87 D Line Data", revision 2.3.4 (8 August 2025), https://steck.us/alkalidata; the table of each
               value is named beside it, and the primary measurement where the compilation takes one value from one source.
    [Barwood]  G. P. Barwood, P. Gill, and W. R. C. Rowley, Appl. Phys. B 53, 142 (1991): the D1 frequency.
    [Bize]     S. Bize, Y. Sortais, M. S. Santos, C. Mandache, A. Clairon, and C. Salomon, Europhys. Lett. 45, 558 (1999): the ground
               hyperfine splitting.
    [Maric]    M. Maric, J. J. McFerran, and A. N. Luiten, Phys. Rev. A 77, 032502 (2008): A(5P1/2).
    [Banerjee] A. Banerjee, D. Das, and V. Natarajan, Europhys. Lett. 65, 172 (2004): A(5P1/2).
    [Chen]     Y.-J. Chen, L. F. Goncalves, and G. Raithel, Phys. Rev. A 92, 060501(R) (2015).
    [Arora]    B. Arora and B. K. Sahoo, Phys. Rev. A 86, 033416 (2012); 99, 049901(E) (2019).
"""
import math

# fundamental constants [CODATA]
H = 6.62607015e-34              # Planck constant, J s (exact)
HBAR = H / (2 * math.pi)
KB = 1.380649e-23               # Boltzmann constant, J/K (exact)
C = 299792458.0                 # speed of light, m/s (exact)
EPS0 = 8.8541878128e-12         # vacuum permittivity, F/m
AMU = 1.66053906660e-27         # atomic mass unit, kg
A0 = 5.29177210903e-11          # Bohr radius, m
AU_POLARIZABILITY = 1.64877727436e-41   # atomic unit of polarizability, C^2 m^2 / J
MU_B_MHZ_PER_G = 1.39962449361  # Bohr magneton over h, MHz/G

# 87Rb [Steck]
MASS = 86.909180520 * AMU       # atomic mass, kg: 86.909 180 520(15) u [Steck, Table 2]
I_NUCLEAR = 1.5                 # nuclear spin
G_I = -0.0009951414             # nuclear g-factor (total, Steck's sign convention): -0.000 995 141 4(10) [Steck, Table 6]

# the 5S1/2 and 5P1/2 levels: magnetic-dipole hyperfine constant A (MHz) and electronic g-factor g_J.
# A(5S1/2) = 3.417 341 305 452 145(45) GHz [Steck, Table 5; Bize]. g_J(5S1/2) = 2.002 331 070(26) and g_J(5P1/2) = 0.666 [Steck, Table 6].
# A(5P1/2) = 408.330(56) MHz [Maric], in agreement with 408.326(15) MHz [Barwood]; Banerjee et al. measured 406.147(15) MHz [Banerjee],
# and Steck's Table 5 gives 407.25(63) MHz from these measurements. At the optimum of chapter 7 the choice moves <n> after 10 ms by at
# most 0.2 percent with the tones placed on the resonances of the model, and by up to 8.6 percent with the laboratory tones held.
# 5P3/2, the excited level of the D2 line: A = 84.7185(20) MHz and the electric-quadrupole constant B = 12.4965(37) MHz [Steck, Table 5],
# g_J = 1.33410(20) [Steck, Table 6, revision 2.3.4]; the magnetic-octupole constant C, of order 0.1 kHz, is left out.
LEVELS = {
    "5S1/2": dict(A_MHz=3417.341305452145, g_J=2.002331070),
    "5P1/2": dict(A_MHz=408.330, g_J=0.666),
    "5P3/2": dict(A_MHz=84.7185, B_MHz=12.4965, g_J=1.33410),
}
GROUND_HFS_MHZ = 2 * LEVELS["5S1/2"]["A_MHz"]          # 6834.68261 MHz: 6.834 682 610 904 290(90) GHz [Steck, Table 5; Bize]
EXCITED_HFS_MHZ = 2 * LEVELS["5P1/2"]["A_MHz"]         # 816.66 MHz

# the D lines [Steck]: transition frequency of the hyperfine centers of gravity (Hz), vacuum wavelength (nm),
# natural linewidth over 2 pi (MHz), and reduced dipole matrix element <J||er||J'> (C m). D1: 377.107 463 380(11) THz [Steck, Table 4;
# Barwood], 794.978 851 156(23) nm, 5.7500(56) MHz [Steck, Table 4], and 2.5377(12) x 10^-29 C m [Steck, Table 7], used as 2.537.
D1 = dict(f_Hz=377.107463380e12, wavelength_nm=794.978851156, gamma_MHz=5.7500, dipole_Cm=2.537e-29)
# the literature values of the intervals that the level schemes cut, as the source writes them: digits grouped by three and the
# uncertainty in the last digits [Steck, Tables 4 and 5]; core.level_scheme checks that they equal D1 and GROUND_HFS_MHZ
D1_F_TEXT = "377.107 463 380(11) THz"
D1_WAVELENGTH_TEXT = "794.978 851 156(23) nm"
GROUND_HFS_TEXT = "6.834 682 610 904 290(90) GHz"
D2_F_TEXT = "384.230 484 468 5(62) THz"                # the D2 line in the same form [Steck, Table 3]
D2_WAVELENGTH_TEXT = "780.241 209 686(13) nm"
D2 = dict(f_Hz=384.2304844685e12, wavelength_nm=780.241209686, gamma_MHz=6.0666, dipole_Cm=3.584e-29)

# the scalar polarizabilities at 1064 nm in atomic units. 5S1/2 from [Chen]; 5P1/2 from a sum over states with the reduced matrix
# elements of [Arora]. The model keeps only these scalar parts: for J = 1/2 the electronic tensor part vanishes, the tensor part that the
# hyperfine interaction admits for F >= 1 is neglected, and the vector part vanishes for linear polarization (core/structure.py).
# The erratum of [Arora] corrects only the vector part for circular polarization, so its scalar values stand.
ALPHA_5S_1064 = 687.3
ALPHA_5P12_1064 = -1235.05
# the scalar and tensor polarizabilities of 5P3/2 at 1064 nm in atomic units, from the same sum over states with the reduced matrix elements,
# core and tail of [Arora] and the level energies of NIST: alpha_0 = -1121.1(2.6) and alpha_2 = +550.6(1.2), the uncertainties from 2000
# draws of the uncertainties of [Arora]. The same sum gives the static values 868.0 and -165.9 of [Arora], Table V, and alpha(5P1/2) above.
# The light shift of a sublevel of 5P3/2 is -(U / alpha_5S) [alpha_0 + alpha_2 (3 J_e^2 - J(J + 1)) / (J(2J - 1))], with J_e the
# component of J along the linear polarization of the lattice (core/structure.py)
ALPHA0_5P32_1064 = -1121.1
ALPHA2_5P32_1064 = 550.6

import config as _config
if _config.ISOTOPE == 85:
    # 85Rb [Steck85]: D. A. Steck, "Rubidium 85 D Line Data", revision 2.3.4 (2025), https://steck.us/alkalidata
    MASS = 84.911789738 * AMU
    I_NUCLEAR = 2.5
    G_I = -0.00029364000
    LEVELS = {
        "5S1/2": dict(A_MHz=1011.9108130, g_J=2.00233113),
        "5P1/2": dict(A_MHz=120.527, g_J=0.666),
        "5P3/2": dict(A_MHz=25.0020, B_MHz=25.790, g_J=1.3362),
    }
    GROUND_HFS_MHZ = 3 * LEVELS["5S1/2"]["A_MHz"]
    EXCITED_HFS_MHZ = 3 * LEVELS["5P1/2"]["A_MHz"]
    D1 = dict(D1, f_Hz=377.107385690e12, wavelength_nm=794.979014933)
    D2 = dict(D2, f_Hz=384.230406373e12, wavelength_nm=780.241368271)
    D1_F_TEXT, D1_WAVELENGTH_TEXT = "377.107 385 690(46) THz", "794.979 014 933(96) nm"
    D2_F_TEXT, D2_WAVELENGTH_TEXT = "384.230 406 373(14) THz", "780.241 368 271(27) nm"
    GROUND_HFS_TEXT = "3.035 732 439 0(60) GHz"

if _config.ISOTOPE == 133:
    # 133Cs [SteckCs]: D. A. Steck, "Cesium D Line Data", revision 2.3.4 (8 August 2025), https://steck.us/alkalidata, Tables 2 to 7. The names of the levels stay those of rubidium: 5S1/2 stands for 6S1/2 and
    # 5P for 6P. The lifetimes are those of its revision, and the octupole constant of 6P3/2, 0.56 kHz, is left out
    MASS = 132.905451931 * AMU
    I_NUCLEAR = 3.5
    G_I = -0.00039885395
    LEVELS = {
        "5S1/2": dict(A_MHz=2298.1579425, g_J=2.002540261),
        "5P1/2": dict(A_MHz=291.9201, g_J=0.665900),
        "5P3/2": dict(A_MHz=50.28827, B_MHz=-0.4934, g_J=1.33408749),
    }
    GROUND_HFS_MHZ = 4 * LEVELS["5S1/2"]["A_MHz"]
    EXCITED_HFS_MHZ = 4 * LEVELS["5P1/2"]["A_MHz"]
    D1 = dict(f_Hz=335.116048807e12, wavelength_nm=894.59295986, gamma_MHz=4.575, dipole_Cm=2.7020e-29)
    D2 = dict(f_Hz=351.72571850e12, wavelength_nm=852.34727582, gamma_MHz=5.234, dipole_Cm=3.8014e-29)
    D1_F_TEXT, D1_WAVELENGTH_TEXT = "335.116 048 807(41) THz", "894.592 959 86(10) nm"
    D2_F_TEXT, D2_WAVELENGTH_TEXT = "351.725 718 50(11) THz", "852.347 275 82(27) nm"
    GROUND_HFS_TEXT = "9.192 631 770 GHz"
    # at 1064 nm, from the sums over states of core.polarizability with the levels of core.cesium_levels
    ALPHA_5S_1064, ALPHA_5P12_1064, ALPHA0_5P32_1064, ALPHA2_5P32_1064 = 1164.1, -413.5, -42.6, 527.6

KHZ_PER_UK = KB * 1e-6 / H / 1e3        # one microkelvin over h, in kHz (20.8366 kHz)

# the atomic data of the study as the pages list them (core.pages.atomic_data_block, Appendix 3): quantity, value as the source writes it
# and as the model uses it, and source; the values are those above, and core/test_docs.py checks the table against them
ATOMIC_DATA = [
    ("mass of ⁸⁷Rb", "86.909 180 520(15) u", "[Steck], Table 2"),
    ("nuclear spin I", "3/2", "[Steck], Table 2"),
    ("nuclear g-factor g_I", "−0.000 995 141 4(10)", "[Steck], Table 6"),
    ("D1 line, 5S₁/₂ → 5P₁/₂: frequency of the hyperfine centers of gravity", D1_F_TEXT, "[Steck], Table 4, and [Barwood]"),
    ("D1 line: vacuum wavelength", D1_WAVELENGTH_TEXT, "[Steck], Table 4"),
    ("natural linewidth Γ/2π of 5P₁/₂", "5.7500(56) MHz", "[Steck], Table 4"),
    ("reduced dipole matrix element ⟨J = 1/2‖er‖J′ = 1/2⟩", "2.5377(12) × 10⁻²⁹ C m, used as 2.537 × 10⁻²⁹ C m", "[Steck], Table 7"),
    ("ground hyperfine splitting, 2A(5S₁/₂)", GROUND_HFS_TEXT, "[Steck], Table 5, and [Bize]"),
    ("hyperfine constant A(5P₁/₂)", "408.330(56) MHz, against 407.25(63) MHz in [Steck], Table 5, and 406.147(15) MHz in [Banerjee]", "[Maric]"),
    ("electronic g-factors g_J(5S₁/₂) and g_J(5P₁/₂)", "2.002 331 070(26) and 0.666", "[Steck], Table 6"),
    ("D2 line, for the light shifts of the lattice: frequency, Γ/2π, reduced dipole", D2_F_TEXT + ", 6.0666 MHz, 3.584 × 10⁻²⁹ C m",
     "[Steck]"),
    ("scalar polarizability α(5S₁/₂) at 1064 nm", "687.3 a.u.", "[Chen]"),
    ("scalar polarizability α(5P₁/₂) at 1064 nm", "−1235 a.u., a sum over states with the reduced matrix elements of [Arora]", "[Arora]"),
]
# the references of ATOMIC_DATA, as the pages cite them
ATOMIC_SOURCES = {
    "Steck": "D. A. Steck, *Rubidium 87 D Line Data*, revision 2.3.4 (2025), available online at https://steck.us/alkalidata",
    "Barwood": "G. P. Barwood, P. Gill, and W. R. C. Rowley, Appl. Phys. B **53**, 142 (1991)",
    "Bize": "S. Bize, Y. Sortais, M. S. Santos, C. Mandache, A. Clairon, and C. Salomon, Europhys. Lett. **45**, 558 (1999)",
    "Maric": "M. Maric, J. J. McFerran, and A. N. Luiten, Phys. Rev. A **77**, 032502 (2008)",
    "Banerjee": "A. Banerjee, D. Das, and V. Natarajan, Europhys. Lett. **65**, 172 (2004)",
    "Chen": "Y.-J. Chen, L. F. Gonçalves, and G. Raithel, Phys. Rev. A **92**, 060501(R) (2015)",
    "Arora": "B. Arora and B. K. Sahoo, Phys. Rev. A **86**, 033416 (2012); **99**, 049901(E) (2019)",
}
