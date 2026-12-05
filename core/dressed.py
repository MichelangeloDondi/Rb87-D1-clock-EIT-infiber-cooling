"""The closed forms of EIT cooling in the dressed-state formalism, derived in chapter 0 (00_theory/README.md). Every chapter that quotes a
closed form calls this module, so that each formula is written once.

The Lambda system |g1>, |g2>, |e> is driven by the probe (Rabi frequency Omega_p, on g1 -> e) and the control (Omega_c, on g2 -> e). In the
frame rotating with both fields, with hbar = 1, the energies are Delta + delta for |g1>, Delta for |g2> and 0 for |e>, where Delta > 0 is the
blue detuning of the control and delta the two-photon detuning; |e> decays at Gamma. Angular frequencies are in any consistent unit; the
functions are vectorized over numpy arrays.

    mixing_angle         theta, with tan(2 theta) = Omega / Delta                                                         Eq. (0.6)
    narrow_shift         delta_+ = (sqrt(Delta^2 + Omega^2) - Delta) / 2, the narrow dressed state above the dark state   Eq. (0.7)
    dressed_widths       gamma_+ = Gamma sin^2(theta), gamma_- = Gamma cos^2(theta)                                     Eq. (0.8)
    resolvent            G(E) = [E + i Gamma / 2 - (Omega^2 / 4) / (E - Delta)]^-1, the excited-state propagator          Eq. (0.9)
    absorption           the excitation rate of an atom in |g1> by a weak probe, the Fano profile                         Eq. (0.10)
    rates                the cooling and heating rates A_-, A_+                                                             Eq. (0.15)
    cooling_condition    Omega^2 = 4 omega_z (Delta + omega_z), at which delta_+ = omega_z                                  Eq. (0.19)
    floor                (Gamma / 4 Delta)^2, the stationary <n> at the cooling condition                                   Eq. (0.20)
"""
import numpy as np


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
