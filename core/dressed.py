"""The closed forms of EIT cooling that chapter 0 derives (00_theory/README.md). Every chapter that quotes a closed form calls this module, so
that each formula is written once.

The Lambda system |g1>, |g2>, |e> is driven by the probe (Rabi frequency Omega_p, on g1 -> e) and the control (Omega_c, on g2 -> e). In the
frame rotating with both fields, with hbar = 1, the energies are Delta + delta for |g1>, Delta for |g2> and 0 for |e>, where Delta > 0 is the
blue detuning of the control and delta the two-photon detuning; |e> decays at Gamma. A two-level atom driven with the Rabi frequency Omega at
the detuning D has the same frame, |g> at D and |e> at 0. Angular frequencies are in any consistent unit, fields in G and energies of the
Breit-Rabi formula in MHz; the functions are vectorized over numpy arrays.

The two-level atom
    two_level_energies   (D +/- sqrt(D^2 + Omega^2)) / 2, the dressed states of a two-level atom                          Eq. (0.2)
    light_shift          the shift of the dressed state that continues |g>, tending to Omega^2 / 4D                         Eq. (0.2)
    saturation           s = 2 Omega^2 / (Gamma^2 + 4 D^2)                                                                  Eq. (0.3)
    scattering_rate      (Gamma / 2) s / (1 + s), the photon scattering rate in the stationary state                         Eq. (0.3)
The Lambda system
    mixing_angle         theta, with tan(2 theta) = Omega / Delta                                                           Eq. (0.9)
    narrow_shift         delta_+ = (sqrt(Delta^2 + Omega^2) - Delta) / 2, the narrow dressed state above the dark state     Eq. (0.10)
    dressed_widths       gamma_+ = Gamma sin^2(theta), gamma_- = Gamma cos^2(theta)                                       Eq. (0.11)
    resolvent            G(E) = [E + i Gamma / 2 - (Omega^2 / 4) / (E - Delta)]^-1, the excited-state propagator            Eq. (0.12)
    absorption           the excitation rate of an atom in |g1> by a weak probe, the Fano profile                           Eq. (0.13)
    poles                the eigenvalues lambda_+/- of the dressed states and the residues r_+/- of G                       Eq. (0.14)
    fano_form            S_0 (delta / delta_+)^2 / [1 + 4 (delta - delta_+)^2 / gamma_+^2], near the narrow resonance          Eq. (0.16)
The motion
    rates                the cooling and heating rates A_-, A_+                                                               Eq. (0.22)
    cooling_condition    Omega^2 = 4 omega_z (Delta + omega_z), at which delta_+ = omega_z                                    Eq. (0.26)
    floor                (Gamma / 4 Delta)^2, the stationary <n> at the cooling condition                                     Eq. (0.27)
The D1 line and its two excited hyperfine levels
    breit_rabi           the energy of the sublevel |F, m_F> of a level with J = 1/2 in a field B                            Eq. (0.31)
    clock_field_estimate the field at which the frequency of the clock pair is stationary, to lowest order in B             Eq. (0.34)
    two_paths            the Lambda system reached through two excited states, with its probe amplitude A = a (nu - nu_0) /
                         (nu - sigma): the zero nu_0, the narrow resonance sigma, the zeros of the two paths, and the height and
                         the depth of the profile                                                                            Eqs. (0.42) to (0.46)
"""
import numpy as np
from . import constants as k


# the two-level atom -------------------------------------------------------------------------------------------------------------------------
def two_level_energies(D, Omega):
    """the energies of the two dressed states of a two-level atom driven with the Rabi frequency Omega at the detuning D, in the frame
    rotating with the drive, in which |e> lies at 0 and |g> at D: (D + sqrt(D^2 + Omega^2)) / 2 and (D - sqrt(D^2 + Omega^2)) / 2"""
    root = np.sqrt(D ** 2 + Omega ** 2)
    return 0.5 * (D + root), 0.5 * (D - root)


def light_shift(D, Omega):
    """the shift of the dressed state that continues |g> from its energy D without the drive, sign(D) (sqrt(D^2 + Omega^2) - |D|) / 2, which
    tends to Omega^2 / 4D for |D| >> Omega: up for a blue detuning, down for a red one"""
    return np.sign(D) * 0.5 * (np.sqrt(D ** 2 + Omega ** 2) - np.abs(D))


def saturation(D, Omega, Gamma):
    """the saturation parameter s = 2 Omega^2 / (Gamma^2 + 4 D^2) of a transition of Rabi frequency Omega and detuning D"""
    return 2 * Omega ** 2 / (Gamma ** 2 + 4 * D ** 2)


def scattering_rate(D, Omega, Gamma):
    """the rate Gamma rho_ee = (Gamma / 2) s / (1 + s) at which a two-level atom scatters photons in the stationary state of its optical Bloch
    equations, which tends to Gamma (Omega / 2)^2 / (D^2 + Gamma^2 / 4) for s << 1 and to Gamma Omega^2 / 4 D^2 far from resonance"""
    s = saturation(D, Omega, Gamma)
    return 0.5 * Gamma * s / (1 + s)


# the Lambda system --------------------------------------------------------------------------------------------------------------------------
def mixing_angle(Delta, Omega):
    return 0.5 * np.arctan2(Omega, Delta)


def narrow_shift(Delta, Omega):
    return 0.5 * (np.sqrt(Delta ** 2 + Omega ** 2) - Delta)


def dressed_energies(Delta, Omega):
    """the energies of the dark state, the narrow and the broad dressed state, relative to the dark state, at delta = 0"""
    dp = narrow_shift(Delta, Omega)
    return 0.0 * dp, dp, -(Delta + dp)


def dressed_widths(Delta, Omega, Gamma):
    """the decay rates of the narrow and the broad dressed state, to lowest order in Gamma / sqrt(Delta^2 + Omega^2)"""
    s2 = 0.5 * (1 - Delta / np.sqrt(Delta ** 2 + Omega ** 2))
    return Gamma * s2, Gamma * (1 - s2)


def resolvent(E, Delta, Omega, Gamma):
    """G(E) = [E + i Gamma / 2 - (Omega^2 / 4) / (E - Delta)]^-1, written without the division by E - Delta, which vanishes at the dark
    resonance"""
    return (E - Delta) / ((E + 0.5j * Gamma) * (E - Delta) - 0.25 * Omega ** 2)


def absorption(delta, Delta, Omega_c, Omega_p, Gamma):
    """the rate at which a weak probe excites an atom in |g1>, to lowest order in Omega_p: Gamma (Omega_p / 2)^2 |G(Delta + delta)|^2 with
    the control alone in G, which vanishes at delta = 0 and peaks at delta = delta_+ (narrow) and near delta = -Delta (broad)"""
    return Gamma * 0.25 * Omega_p ** 2 * np.abs(resolvent(Delta + delta, Delta, Omega_c, Gamma)) ** 2


def poles(Delta, Omega, Gamma):
    """the exact decomposition G(E) = r_+ / (E - lambda_+) + r_- / (E - lambda_-) of the propagator: lambda_+/- are the eigenvalues of the
    non-Hermitian Hamiltonian of |g2> and |e>, [[Delta, Omega / 2], [Omega / 2, -i Gamma / 2]], the narrow one (near Delta) first, and
    r_+/- = (lambda_+/- - Delta) / (lambda_+/- - lambda_-/+) their residues, which sum to 1. Returns ((lambda_+, r_+), (lambda_-, r_-))"""
    mean, half = 0.5 * (Delta - 0.5j * Gamma), np.sqrt(0.25 * (Delta + 0.5j * Gamma) ** 2 + 0.25 * Omega ** 2)
    lp, lm = mean + half, mean - half
    return (lp, (lp - Delta) / (lp - lm)), (lm, (lm - Delta) / (lm - lp))


def fano_form(delta, Delta, Omega_c, Omega_p, Gamma):
    """the excitation spectrum near the narrow resonance, |delta| << Delta: the Lorentzian of the narrow dressed state, of height
    S_0 = Omega_p^2 / Gamma and full width gamma_+ at delta_+, times the interference factor (delta / delta_+)^2 that vanishes at the dark
    resonance, S_0 (delta / delta_+)^2 / [1 + 4 (delta - delta_+)^2 / gamma_+^2]"""
    dp = narrow_shift(Delta, Omega_c)
    gp, _ = dressed_widths(Delta, Omega_c, Gamma)
    return Omega_p ** 2 / Gamma * (delta / dp) ** 2 / (1 + 4 * (delta - dp) ** 2 / gp ** 2)


# the motion ---------------------------------------------------------------------------------------------------------------------------------
def rates(Delta, Omega_c, Omega_p, omega_z, Gamma, eta_eff):
    """the cooling and heating rates A_-, A_+ of an atom in the dark state at delta = 0, to second order in the effective Lamb-Dicke parameter
    eta_eff (2 eta for counter-propagating fields): A_-/+ = Gamma V^2 |G(Delta +/- omega_z)|^2, V^2 = eta_eff^2 Omega_p^2 Omega_c^2 / 4 Omega^2.
    Returns (A_-, A_+, W = A_- - A_+, stationary <n> = A_+ / W)"""
    Om2 = Omega_c ** 2 + Omega_p ** 2
    V2 = eta_eff ** 2 * Omega_p ** 2 * Omega_c ** 2 / (4 * Om2)
    Om = np.sqrt(Om2)
    Am = Gamma * V2 * np.abs(resolvent(Delta + omega_z, Delta, Om, Gamma)) ** 2
    Ap = Gamma * V2 * np.abs(resolvent(Delta - omega_z, Delta, Om, Gamma)) ** 2
    return Am, Ap, Am - Ap, Ap / (Am - Ap)


def cooling_condition(Delta, omega_z):
    """Omega^2 at which the narrow dressed state lies on the red sideband, delta_+ = omega_z"""
    return 4 * omega_z * (Delta + omega_z)


def floor(Delta, Gamma):
    return (Gamma / (4 * Delta)) ** 2


# the D1 line --------------------------------------------------------------------------------------------------------------------------------
def breit_rabi(F, m, B_G, A_MHz, g_J, g_I, mu_B=k.MU_B_MHZ_PER_G, I=k.I_NUCLEAR):
    """the energy (MHz) of the sublevel |F, m_F = m> of a level with J = 1/2 and nuclear spin I in the field B along the quantization axis,
    from the hyperfine center of gravity, in the convention H = A I.J + mu_B B (g_J J_z + g_I I_z) of core/structure.py [Breit and Rabi]:
    -dE / 2(2I + 1) + g_I mu_B m B +/- (dE / 2) (1 + 4 m x / (2I + 1) + x^2)^(1/2), with dE = A (2I + 1) / 2 the hyperfine splitting,
    x = (g_J - g_I) mu_B B / dE, and the sign + for F = I + 1/2. For the stretched state m = -(I + 1/2) the root is 1 - x, which the
    principal root gives for x < 1"""
    dE = A_MHz * (2 * I + 1) / 2
    x = (g_J - g_I) * mu_B * B_G / dE
    sign = 1.0 if F == I + 0.5 else -1.0
    return -dE / (2 * (2 * I + 1)) + g_I * mu_B * m * B_G + sign * 0.5 * dE * np.sqrt(1 + 4 * m * x / (2 * I + 1) + x ** 2)


def clock_field_estimate(A_MHz, g_J, g_I, mu_B=k.MU_B_MHZ_PER_G):
    """the field (G) at which the frequency of the pair |1, -1> - |2, +1> of a level with J = 1/2 and I = 3/2 is stationary, from the expansion
    of the Breit-Rabi formula to second order in B: the linear nuclear term 2 g_I mu_B B is cancelled by the quadratic term
    (3/8) (g_J - g_I)^2 mu_B^2 B^2 / dE, at B_0 = -(8/3) g_I dE / ((g_J - g_I)^2 mu_B), with dE = 2A"""
    dE = 2 * A_MHz
    return -8.0 / 3.0 * g_I * dE / ((g_J - g_I) ** 2 * mu_B)


def two_paths(nu, Delta, hfs, Omega_c, Omega_p, kappa_c, kappa_p, Gamma):
    """the probe amplitude of a Lambda system whose ground states reach two excited states, at the probe detunings Delta (from the first,
    F' = 2) and Delta + hfs (from the second, F' = 1), with the couplings Omega_c, Omega_p to the first and kappa_c Omega_c, kappa_p Omega_p
    to the second, the two excited states eliminated (|nu| << Delta), Eqs. (0.42) to (0.44): A(nu) = chi_p + chi_R^2 / (nu - chi_c)
    = chi_p (nu - nu_0) / (nu - chi_c), where nu is the two-photon detuning of the probe, chi_p = (Omega_p / 2)^2 (Pi_2 + kappa_p^2 Pi_1) the
    complex light shift of |g1> by the probe, chi_c = (Omega_c / 2)^2 (Pi_2 + kappa_c^2 Pi_1) the complex light shift of |g2> by the control,
    whose real part places the narrow resonance and whose imaginary part is -gamma_+ / 2, chi_R = (Omega_c Omega_p / 4) (Pi_2 + kappa_c kappa_p
    Pi_1) the two-photon coupling, and Pi_2 = 1 / (Delta + i Gamma / 2), Pi_1 = 1 / (Delta + hfs + i Gamma / 2) the propagators of the two
    excited states. Returns a dict: the amplitude A at nu, its zero nu0 = chi_c - chi_R^2 / chi_p, sigma = chi_c, the zeros of the amplitudes
    of the two paths (where the ground superposition is dark on that path, from the equation of |g2>), and the height of the narrow peak over
    S_0 = Omega_p^2 / Gamma, 4 |chi_R|^2 / (gamma_+ S_0), Eq. (0.45). With kappa_c = kappa_p the two paths share a dark state and nu0 = 0"""
    P2, P1 = 1 / (Delta + 0.5j * Gamma), 1 / (Delta + hfs + 0.5j * Gamma)
    h, b = 0.5 * Omega_c, 0.5 * Omega_p
    chi_p = b ** 2 * (P2 + kappa_p ** 2 * P1)
    chi_c = h ** 2 * (P2 + kappa_c ** 2 * P1)
    chi_R = h * b * (P2 + kappa_c * kappa_p * P1)
    nu0 = chi_c - chi_R ** 2 / chi_p
    nu = np.asarray(nu, float)
    S0 = Omega_p ** 2 / Gamma
    zero_first = h ** 2 * kappa_c * (kappa_c - kappa_p) * P1          # the path through the first excited state vanishes here
    zero_second = h ** 2 * (1 - kappa_c / kappa_p) * P2               # the path through the second
    return dict(A=chi_p * (nu - nu0) / (nu - chi_c), nu0=nu0, sigma=chi_c, zero_first=zero_first, zero_second=zero_second,
                height=4 * abs(chi_R) ** 2 / (-2 * chi_c.imag) / S0, chi_p=chi_p, chi_R=chi_R)
