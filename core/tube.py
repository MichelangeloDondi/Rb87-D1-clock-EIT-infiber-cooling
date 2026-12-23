"""The fundamental mode of a hollow core against the wavelength, for chapter 25.

The core of an inhibited-coupling fiber is bounded by a thin glass wall. A tube of glass in vacuum, of the inner radius R and the wall t, stands for it here. Light that is guided in the
core meets the wall at grazing incidence, and the wall reflects it as a thin film. The field of the mode in the core is J0(u01 r / a) with the zero at

    a = R - (lambda / 2 pi) (n^2 + 1) / (2 (n^2 - 1)^1/2) cot(phi),        phi = 2 pi t (n^2 - 1)^1/2 / lambda,                                       (1)

the mean of the two polarizations of the film, with n the index of the glass. Near phi = 0, pi, 2 pi ... the wall is resonant and the core loses its light. zero_um() is Eq. (1), and
exact_um() the zero that follows from the eight boundary conditions of the HE11 mode of the tube."""
import numpy as np
from scipy.special import h1vp, hankel1, jv, jvp, yv, yvp

U01 = 2.404825557695773


def index(wavelength_um):
    """the refractive index of fused silica at 20 C (I. H. Malitson, J. Opt. Soc. Am. 55, 1205 (1965))"""
    x = wavelength_um ** 2
    return np.sqrt(1 + 0.6961663 * x / (x - 0.0684043 ** 2) + 0.4079426 * x / (x - 0.1162414 ** 2) + 0.8974794 * x / (x - 9.896161 ** 2))


def phase(wall_um, wavelength_um):
    """phi of Eq. (1)"""
    return 2 * np.pi * wall_um * np.sqrt(index(wavelength_um) ** 2 - 1) / wavelength_um


def zero_um(core_um, wall_um, wavelength_um):
    """Eq. (1), for the inner radius core_um"""
    n = index(wavelength_um)
    return core_um - wavelength_um / (2 * np.pi) * (n ** 2 + 1) / (2 * np.sqrt(n ** 2 - 1)) / np.tan(phase(wall_um, wavelength_um))


def _boundary(kappa, core_um, wall_um, wavelength_um):
    """the determinant of the boundary conditions of the fields with one period around the axis, for the transverse wave number kappa (1/um) in the core"""
    k, n = 2 * np.pi / wavelength_um, index(wavelength_um)
    beta = np.sqrt(k * k - kappa * kappa + 0j)
    q = np.sqrt(n * n * k * k - beta * beta)
    regions = (((jv, jvp),), kappa, 1.0), (((jv, jvp), (yv, yvp)), q, n * n), (((hankel1, h1vp),), kappa, 1.0)      # the core, the glass, and an outgoing wave
    A = np.zeros((8, 8), complex)
    for row, column, region, r, sign in ((0, 0, 0, core_um, 1), (0, 2, 1, core_um, -1), (4, 2, 1, core_um + wall_um, 1), (4, 6, 2, core_um + wall_um, -1)):
        functions, g, eps = regions[region]
        for f, slope in functions:
            v, d = f(1, g * r), slope(1, g * r)
            A[row, column] += sign * v                                                              # E_z, in cos(phi)
            A[row + 1, column + 1] += sign * v                                                      # H_z times the impedance of vacuum, in sin(phi)
            A[row + 2, column:column + 2] += sign * np.array([-beta / (g * g * r) * v, -k / g * d])                          # E_phi
            A[row + 3, column:column + 2] += sign * np.array([k * eps / g * d, beta / (g * g * r) * v])                      # H_phi
            column += 2
    A = A / np.abs(A).max(axis=0, keepdims=True)
    return np.linalg.det(A / np.abs(A).max(axis=1, keepdims=True))


def exact_um(core_um, wall_um, wavelength_um):
    """the zero u01 / Re(kappa) of the HE11 mode of the tube and its loss (dB/m), from a secant search that starts at Eq. (1)"""
    a = U01 / zero_um(core_um, wall_um, wavelength_um) + 0j
    b = a * (1 + 1e-4 - 1e-4j)
    fa, fb = (_boundary(x, core_um, wall_um, wavelength_um) for x in (a, b))
    for _ in range(60):
        a, fa, b = b, fb, b - fb * (b - a) / (fb - fa)
        if abs(b - a) < 1e-12 * abs(b):
            break
        fb = _boundary(b, core_um, wall_um, wavelength_um)
    beta = np.sqrt((2 * np.pi / wavelength_um) ** 2 - b ** 2)
    return float(U01 / b.real), float(2 * abs(beta.imag) * 1e6 * 10 / np.log(10))
