"""Physical constants and the atomic data of the study, each with its source. SI units unless the name states otherwise. Nothing here is a
choice of the study and nothing here is to be edited; the choices (the lattice, the clouds, the devices) are in config.py at the root of the
repository.

Sources:
    [CODATA]  E. Tiesinga et al., Rev. Mod. Phys. 93, 025010 (2021), the 2018 CODATA values.
    [Steck]   D. A. Steck, "Rubidium 87 D Line Data", revision 2.3.3.
    [Maric]   M. Maric, J. J. McFerran, and A. N. Luiten, Phys. Rev. A 77, 032502 (2008).
    [Chen]    Y.-J. Chen, L. F. Goncalves, and G. Raithel, Phys. Rev. A 92, 060501(R) (2015).
    [Arora]   B. Arora and B. K. Sahoo, Phys. Rev. A 86, 033416 (2012).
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
MASS = 86.909180520 * AMU       # atomic mass, kg
I_NUCLEAR = 1.5                 # nuclear spin
G_I = -0.0009951414             # nuclear g-factor (total, Steck's sign convention)

# the 5S1/2 and 5P1/2 levels: magnetic-dipole hyperfine constant A (MHz) and electronic g-factor g_J.
# A(5P1/2) = 408.330 MHz [Maric], so the excited hyperfine interval 2A is 816.66 MHz.
LEVELS = {
    "5S1/2": dict(A_MHz=3417.341305452145, g_J=2.00233113),
    "5P1/2": dict(A_MHz=408.330, g_J=0.666),
}
GROUND_HFS_MHZ = 2 * LEVELS["5S1/2"]["A_MHz"]          # 6834.68261 MHz
EXCITED_HFS_MHZ = 2 * LEVELS["5P1/2"]["A_MHz"]         # 816.66 MHz

# the D lines [Steck]: transition frequency of the hyperfine centers of gravity (Hz), vacuum wavelength (nm),
# natural linewidth over 2 pi (MHz), and reduced dipole matrix element <J||er||J'> (C m)
D1 = dict(f_Hz=377.107463380e12, wavelength_nm=794.978851156, gamma_MHz=5.7500, dipole_Cm=2.537e-29)
D2 = dict(f_Hz=384.230484468e12, wavelength_nm=780.241209686, gamma_MHz=6.0666, dipole_Cm=3.584e-29)

# the scalar polarizabilities at 1064 nm in atomic units. 5S1/2 from [Chen]; 5P1/2 from a sum over states with the reduced matrix
# elements of [Arora]. Both are scalar: J = 1/2 has no tensor part, and the vector part vanishes for linear polarization.
ALPHA_5S_1064 = 687.3
ALPHA_5P12_1064 = -1235.05

KHZ_PER_UK = KB * 1e-6 / H / 1e3        # one microkelvin over h, in kHz (20.8366 kHz)
