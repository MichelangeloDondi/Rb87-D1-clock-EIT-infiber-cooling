#!/usr/bin/env python3
"""Sideband thermometry of the axial motion inside the fiber (docs/THERMOMETRY.md): the Raman spectrum that the trapped cloud of chapter 10
should show before and after the cooling, the ratio of its sidebands, and what limits the reading of <n> from it.

    python tools/thermometry.py              images/thermometry.json, and the figure images/thermometry.pdf and .png drawn from it
    python tools/thermometry.py --draw       the figure again from images/thermometry.json
    python tools/thermometry.py --detection  the atoms per point with a noisy count (detection) from images/thermometry.json, and the figure
    python tools/thermometry.py --clouds     images/thermometry_clouds.json, the readings of the final clouds of chapters 11 to 13, with atoms held and moving
    python tools/thermometry.py --self-test  the identities that the page rests on, without the model of the cloud

The transition. Two counter-propagating Raman beams along the fiber, of crossed linear polarizations across the fiber, drive
|1,-1> -> |2,-1> (Delta m = 0) at the detuning Delta_R below the D2 line, the line from F = 1 to the hyperfine centroid of 5P3/2
(RAMAN_DETUNING_GHZ, a wavelength near 781 nm: raman_wavelength_nm). The clock transition |1,-1> -> |2,+1> (Delta m = +2) is not used:
for a ground state of J = 1/2 the two-photon operator far from resonance is a scalar plus a vector in the electron spin, which cannot change
m_F by two, so that its coupling arises only through the hyperfine splitting of the excited states and falls as 1/Delta_R^2, as the
scattering does (raman_rates, and the self-test that removes the excited hyperfine splitting). The coupling of Delta m = 0 arises through
the fine-structure splitting and falls as 1/Delta_R. The wave vectors of the two beams differ by 2k of one photon of the Raman beams, so
that the axial Lamb-Dicke parameter of the transition is eta_R(r) = 2 eta (lambda_D1 / lambda_R) p(r)^-1/4 at the distance r from the axis,
with eta that of one 795 nm photon on the axis and p(r) the profile of the guided mode (core.trap, core.cloud), which the hollow-core fiber
guides alike at both wavelengths. Both beams are guided, so that the two-photon Rabi frequency is
Omega p(r). A pulse of envelope Omega w(t) / max(w), of area A = Omega int w dt / max(w), transfers an atom from the axial level n to the
level m with the probability, to second order in A (a weak pulse),

    P_nm(delta) = (A / 2)^2 p(r)^2 |<m| exp(i eta_R (a + a^dag)) |n>|^2 |F(delta - delta_nm)|^2,                                    (1)

with delta_nm = (E_m - E_n) / h the frequency of the transition between the bound levels of the local site (core.cloud._axial_levels) and
F the Fourier transform of w normalized to F(0) = 1, here a Blackman window of duration TAU_US, whose side lobes fall below 1e-5 of its
peak beyond 3 / TAU_US. The matrix element is that of the harmonic oscillator (coupling2). The spectrum is Eq. (1) summed over the atoms, in
units of (A / 2)^2, so that the carrier of an atom on the axis in the Lamb-Dicke limit has the peak 1.

The ratio. For a weak pulse the area of a sideband, its integral over delta, is independent of the pulse shape and, by Parseval's
theorem, of how the resonance of the atom moves during the pulse, as long as its coupling stays fixed: int |F|^2 d delta is the same for
every line. The ratio of the
area of the red sideband (m = n - 1) to that of the blue one (m = n + 1), R_sb, is, for one site with the populations p_n,

    R = sum_n p_n M_n,n-1 / sum_n p_n M_n,n+1,         M_nm = |<m| exp(i eta_R (a + a^dag)) |n>|^2 = M_mn,                         (2)

and for a thermal distribution p_n+1 = q p_n detailed balance gives R_sb = q = <n> / (<n> + 1) exactly, at every eta_R. For other
distributions R_sb = <n> / (<n> + 1) to order eta_R^2. Across the cloud the areas sum over the sites, each weighted by p(r)^2 eta_R(r)^2, so that
<n>_R = R_sb / (1 - R_sb) is a weighted mean of the local <n>; its bias against the mean over the atoms is computed for the cloud before the
cooling and after 10 ms.

The populations. Before the cooling the atoms are those of Eq. (2) of core.cloud for the default start: at the radius r with the weight
P(r) dr, and thermal at the axial temperature of the start in the bound levels of the site there. After 10 ms they are the orbits of chapter
10 (chapters/10_trajectories/results/trajectories.json), each with its weight and its mean occupation <n>_o after 10 ms, spread over the radii it
passes in proportion to the time it spends there (core.orbits.thermal_orbits), and with the thermal distribution of its <n>_o in the local
site. That distribution is an assumption: chapter 10 records the mean occupation of each orbit, and Eq. (2) holds at the order eta_R^2
whatever the distribution.

The scattering. raman_rates sums the amplitudes of the two-photon coupling and of the scattering into each sublevel of F = 2 over every
hyperfine sublevel of 5P1/2 and 5P3/2, with the dipole matrix elements of the Wigner-Eckart theorem in the convention of [Steck] and the
hyperfine constants of both levels. Each atom scattered into F = 2 adds a background b = (2 (s_1 s_2)^(1/2) / Omega_R) A to the transfer,
with s_1 and s_2 the rates of scattering into F = 2 by each beam per unit of its Omega^2. At a fixed Omega_1 Omega_2 the scattering s_1
Omega_1^2 + s_2 Omega_2^2 is least at Omega_1 / Omega_2 = (s_2 / s_1)^(1/2) (beam_ratio), where it equals 2 (s_1 s_2)^(1/2) Omega_1
Omega_2. The table of the page gives b, the powers of the two beams and their differential light shift at the detunings DETUNINGS_GHZ below
the D2 line, with
the pulse that transfers BLUE_TRANSFER at the highest point of the blue sideband after the cooling.

The pulse. Eq. (1) is the limit of a weak pulse. The pulse of the design is not weak: it transfers an atom in n = 0 on the axis with a
probability near 0.7. finite_pulse therefore propagates it at each site, over |1,-1> and |2,-1> and the lowest PULSE_LEVELS axial levels,
with the carrier and every sideband coupled by exp(i eta_R (a + a^dag)) and the Blackman envelope held over each of PULSE_STEPS steps. Each
atom stays at one radius during the pulse, which lasts a quarter of the shortest radial period. moving_pulse lets it move, and clouds() compares the
readings of the final clouds with both. The transfers, the area of the design and the
reach come from finite_pulse. The spectra of the figure, the bias of the areas and the tolerance on the field come from Eq. (1).

The reach. A sideband is sampled at the points SAMPLE_KHZ, each with N atoms in |1,-1> summed over the shots, and the background at
BACKGROUND_POINTS points far from every line. Its area is the sum of the transfers less the background, whose variance is that of the
binomial counts of all these points, with a known number of atoms at every shot: the atoms per point are lower bounds. The background holds
the scattering b and the fraction of the atoms that the removal of F = 2 leaves behind, RESIDUALS. reach_points() gives the uncertainty of
<n>_R = R_sb / (1 - R_sb) per atom of a point from the transfers of the propagated pulse at the points, for the cloud after 10 ms and for the
same cloud with every <n>_o scaled to the means TARGET_NBAR and REACH_NBAR, and the atoms per point that read <n> to the relative
uncertainty PRECISION. The transition moves with the axial field by mu_B B / h (g_F = +-1/2), and a shift of every line moves the points
against the sidebands: the tolerance on the field is the shift that changes <n>_R by BIAS_LIMIT. A count of the atoms of one shot of
ATOMS_PER_SHOT atoms with a noise of sigma atoms adds sigma^2 / ATOMS_PER_SHOT to the variance per atom of every point, the background
points included; detection() gives the atoms per point for the noises COUNT_NOISE.

The noise of the lattice. A fractional fluctuation epsilon(t) of the lattice depth, of one-sided spectral density S(f) per Hz, changes the
spring constant of a motion of frequency nu by the same fraction and drives n -> n +- 2, so that d<n>/dt = Gamma_p (<n> + 1/2) with Gamma_p
= pi^2 nu^2 S(2 nu) [Savard, O'Hara and Thomas, Phys. Rev. A 56, R1095 (1997)]. A displacement x0(t) of the sites, of one-sided density
S_x(f), drives n -> n +- 1, so that d<n>/dt = m omega^3 S_x(nu) / (4 hbar); the sites move by phi / 2k_L when the relative phase phi of the
two lattice beams changes. Against the cooling, which relaxes <n> to n_ss at the rate W, the stationary <n> rises by Gamma_p (<n> + 1/2) / W
and by m omega^3 S_x / (4 hbar W). parametric() gives, on the axis: the densities at 2 nu_z and of phi at nu_z that raise the stationary <n>
of chapter 7 by PARAMETRIC_RISE; the density at 2 nu_z that raises it by PARAMETRIC_PROBE, a calibrated heating that reads the cooling rate;
and the density at 2 nu_r that raises the radial energy, which the light does not cool, by PARAMETRIC_RISE in 10 ms. W is the decay rate of
<n> - n_ss over PARAMETRIC_FIT_MS. The decay is faster before (PARAMETRIC_EARLY_MS) and slower after (PARAMETRIC_LATE_MS): it has not
settled to one rate. The levels are therefore estimates, with one rate and one source of noise at a time.
"""
import argparse
import json
import os
import sys

os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np                                                                       # noqa: E402
from scipy.integrate import trapezoid                                                    # noqa: E402
from scipy.optimize import brentq                                                        # noqa: E402
from scipy.special import eval_genlaguerre, gammaln                                      # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from core import places, style                                                           # noqa: E402

IMAGES = os.path.join(ROOT, "images")
RESULTS = os.path.join(IMAGES, "thermometry.json")
TRAJECTORIES = os.path.join(places.folder(ROOT, "10_trajectories"), "results", "trajectories.json")
OPTIMUM = os.path.join(places.folder(ROOT, "10_trajectories"), "results", "optimum.json")
TAU_US = 50.0                          # the duration of the Blackman pulse
BLUE_TRANSFER = 0.2                    # the transfer of the propagated pulse at the highest point of the blue sideband after the cooling
PRECISION = 0.2                        # the relative uncertainty of <n> that the atoms per point are sized for: 0.05 +- 0.01
RAMAN_DETUNING_GHZ = 500.0             # the design detuning of the Raman beams below the line F = 1 -> 5P3/2 (its hyperfine centroid)
DETUNINGS_GHZ = (30.0, 100.0, 300.0, 500.0, 1000.0, 3000.0)   # the detunings below the D2 line of the table of the page
SIGMA_PLUS, SIGMA_MINUS = {1: 1.0}, {-1: 1.0}           # polarizations as their components on the spherical basis e_q about the field
X_POL = {1: -2 ** -0.5, -1: 2 ** -0.5}                  # x = (e_-1 - e_+1) / 2^(1/2) and y = i (e_-1 + e_+1) / 2^(1/2), both across
Y_POL = {1: 1j * 2 ** -0.5, -1: 1j * 2 ** -0.5}         # the fiber
TRANSITIONS = {"linear": ((1, -1), (2, -1), X_POL, Y_POL),         # (ground state, final state, polarization of beam 1, of beam 2), beam
               "sigma": ((1, -1), (2, -1), SIGMA_PLUS, SIGMA_PLUS),  # 1 the one that drives F = 1, 6.835 GHz above beam 2
               "clock": ((1, -1), (2, 1), SIGMA_PLUS, SIGMA_MINUS)}
DESIGN = "linear"                      # the transition and polarizations of the page: |1,-1> -> |2,-1> with crossed linear polarizations
RESIDUALS = (0.0, 1e-4, 1e-3)          # fractions of the atoms left in F = 2 after step 2, the requirement on the removal pulse
REACH_NBAR = np.geomspace(0.01, 0.3, 11)   # the mean occupations of the curves of Fig. 2b
BIAS_LIMIT = 0.05                      # the relative change of <n>_R that sets the tolerance on a shift of every line
SHIFT_SCAN_KHZ = np.arange(5.0, 30.1, 5.0)   # the shifts of every line, of either sign, that shift_tolerance scans
SPREAD_POWERS = (0.0, -1.0, 1.0)       # <n> at each radius as p(r)^k, at the mean of the cloud after 10 ms: the same mean spread evenly, toward
                                       # the edge of the cloud and toward the axis (spread_readings)
SAMPLE_KHZ = (80.0, 320.0, 30.0)       # the points of each sideband: from, to and step of |delta|, beyond the outer edge on the axis
BACKGROUND_POINTS = 2                  # points of the background, far from every line
ATOMS_PER_SHOT = 1000                  # the atoms in |1,-1> at each shot, for the noise of the count (detection)
COUNT_NOISE = (1.0, 2.0)               # the noise of the count of the atoms of one shot, in atoms (detection)
TARGET_NBAR = (0.05, 0.1)              # mean occupations of the reach table besides the prediction after 10 ms
TAIL_HOT = (0.5, 1.0, 2.0)              # the mean occupations of the hot part of the clouds with the ground population of chapter 10
D2_A_MHZ, D2_B_MHZ = 84.7185, 12.4965  # the hyperfine constants A and B of 5P3/2 [Steck, Table 5]
TABLE_MS = (0.1, 0.3, 1.0, 3.0, 10.0)  # the cooling times of the table of the page
AREA_SCAN = (4.0, 6.0, 8.5, 10.0, 12.0)  # pulse areas of the scan of the page, besides that of the design
PARAMETRIC_RISE = 0.1                  # the rise of the stationary <n> on the axis and of the radial energy in 10 ms due to lattice noise
PARAMETRIC_PROBE = 1.0                 # the rise of the stationary <n> on the axis that a calibrated noise of the depth produces
PARAMETRIC_FIT_MS = (5.0, 10.0)        # the times of the curve of chapter 7 over which the decay rate W of <n> - n_ss is fitted
PARAMETRIC_EARLY_MS = (1.0, 2.0)       # the times over which its earlier, faster decay rate is fitted for comparison
PARAMETRIC_LATE_MS = (7.0, 10.0)       # and its last rate, which shows that the decay has not settled to one rate by 10 ms
CHAPTER7 = os.path.join(places.folder(ROOT, "07_f1_interference"), "results", "optimum.json")
SPAN_KHZ, STEP_KHZ = 450.0, 0.25       # the half width and the step of the spectrum
EDGE_KHZ = 80.0                        # the red and blue sidebands are read beyond this distance from the carrier
PULSE_LEVELS = 10                      # the lowest axial levels of each site in the propagation of the pulse (finite_pulse)
PULSE_STEPS = 400                      # the time steps of that propagation over the pulse


# the identities ------------------------------------------------------------------------------------------------------------------------------
def coupling2(n, m, eta):
    """M_nm = |<m| exp(i eta (a + a^dag)) |n>|^2 of the harmonic oscillator, symmetric in n and m:
    exp(-eta^2) eta^(2 d) (n_< ! / n_> !) L_{n_<}^(d)(eta^2)^2 with d = |m - n|"""
    n, m = np.broadcast_arrays(np.asarray(n), np.asarray(m))
    lo, d = np.minimum(n, m), np.abs(m - n)
    x = np.asarray(eta, dtype=float) ** 2
    log = -x + d * np.log(x) + gammaln(lo + 1) - gammaln(lo + d + 1)
    return np.exp(log) * eval_genlaguerre(lo, d, x) ** 2


def blackman(tau_us, f_kHz):
    """|F(f)|^2 of the Blackman window of duration tau_us at the frequencies f_kHz, with F(0) = 1"""
    t = np.linspace(0.0, tau_us, 1601)
    w = 0.42 - 0.5 * np.cos(2 * np.pi * t / tau_us) + 0.08 * np.cos(4 * np.pi * t / tau_us)
    f = np.atleast_1d(np.asarray(f_kHz, dtype=float))
    F = trapezoid(w[None, :] * np.exp(2j * np.pi * 1e-3 * f[:, None] * t[None, :]), t, axis=1) / trapezoid(w, t)
    return np.abs(F) ** 2


def areas(pn, eta):
    """the areas of the red and blue sidebands of one site, in units of (A / 2)^2, for the populations pn of its bound levels: the blue
    sideband counts the transitions to bound levels only"""
    n = np.arange(len(pn))
    red = float(np.sum(pn[1:] * coupling2(n[1:], n[1:] - 1, eta)))
    blue = float(np.sum(pn[:-1] * coupling2(n[:-1], n[:-1] + 1, eta)))
    return red, blue


def displacement(levels, eta):
    """<m| exp(i eta (a + a^dag)) |n> of the harmonic oscillator for m, n below levels (rows m, columns n):
    (i eta)^d exp(-eta^2 / 2) (n_< ! / n_> !)^(1/2) L_{n_<}^(d)(eta^2) with d = |m - n|, whose squared modulus is coupling2"""
    n, m = np.meshgrid(np.arange(levels), np.arange(levels))
    lo, d = np.minimum(n, m), np.abs(m - n)
    x = float(eta) ** 2
    mag = np.exp(-x / 2 + d * np.log(eta) + 0.5 * (gammaln(lo + 1) - gammaln(lo + d + 1))) * eval_genlaguerre(lo, d, x)
    return (1j) ** d * mag


def finite_pulse(E, eta, p, pn, A, deltas_kHz, levels=PULSE_LEVELS, steps=PULSE_STEPS, tau_us=TAU_US):
    """the transfer to |2,-1> of one site at the two-photon detunings deltas_kHz, for the Blackman pulse whose area on the axis is A: the
    Schrodinger equation of |1,-1> and |2,-1> with the lowest levels of the site (E in kHz above its ground level), the carrier and every
    sideband coupled by (Omega(t) p / 2) exp(i eta (a + a^dag)), from the populations pn. The envelope is held at its value at the middle of
    each of the steps, over which the evolution is exact. For a weak pulse the result is Eq. (1) summed over the lines"""
    L = min(levels, len(E))
    D = displacement(L, eta)
    dt = tau_us / steps
    tm = (np.arange(steps) + 0.5) * dt
    w = 0.42 - 0.5 * np.cos(2 * np.pi * tm / tau_us) + 0.08 * np.cos(4 * np.pi * tm / tau_us)
    omega = A / (0.42 * tau_us)                                     # the peak two-photon Rabi frequency on the axis (rad/us)
    d = np.atleast_1d(np.asarray(deltas_kHz, dtype=float))
    Ek = 2 * np.pi * 1e-3 * np.asarray(E[:L], dtype=float)         # rad/us
    H0 = np.zeros((len(d), 2 * L, 2 * L), dtype=complex)
    idx = np.arange(L)
    H0[:, idx, idx] = Ek
    H0[:, L + idx, L + idx] = Ek[None, :] - 2 * np.pi * 1e-3 * d[:, None]
    V = np.zeros((2 * L, 2 * L), dtype=complex)
    V[L:, :L] = 0.5 * p * D
    V[:L, L:] = 0.5 * p * D.conj().T
    psi = np.zeros((len(d), 2 * L, L), dtype=complex)
    psi[:, idx, idx] = 1.0
    for wk in w:
        lam, Q = np.linalg.eigh(H0 + omega * wk * V)
        psi = Q @ (np.exp(-1j * lam * dt)[:, :, None] * (np.conj(np.swapaxes(Q, 1, 2)) @ psi))
    up = np.sum(np.abs(psi[:, L:, :]) ** 2, axis=1)                 # (delta, n): the transfer from each initial level
    return up @ np.asarray(pn[:L], dtype=float)


def moving_pulse(radii_um, A, deltas_kHz, levels=PULSE_LEVELS):
    """finite_pulse for one atom that is at the radii radii_um at the middle of the steps of the pulse: its levels, its Rabi frequency and its Lamb-Dicke parameter follow
    those of the sites there, interpolated between the radii of sites(). The transfer from each initial level (detunings x levels)"""
    radii, E_all, p_all, eta_all = sites()
    E_all = np.array([[E[min(k, len(E) - 1)] for k in range(levels)] for E in E_all])      # the outermost sites bind fewer levels
    D_all = np.array([displacement(levels, e) for e in eta_all])
    steps, dt, idx = len(radii_um), TAU_US / len(radii_um), np.arange(levels)
    tm = (np.arange(steps) + 0.5) * dt
    w = 0.42 - 0.5 * np.cos(2 * np.pi * tm / TAU_US) + 0.08 * np.cos(4 * np.pi * tm / TAU_US)
    d = np.asarray(deltas_kHz, dtype=float)
    psi = np.zeros((len(d), 2 * levels, levels), dtype=complex)
    psi[:, idx, idx] = 1.0
    at = np.interp(radii_um, radii, np.arange(len(radii)))
    for wk, x in zip(w, at):
        i = min(int(x), len(radii) - 2)
        mix = lambda q: (1 + i - x) * q[i] + (x - i) * q[i + 1]
        E, V = 2 * np.pi * 1e-3 * mix(E_all), 0.5 * A / (0.42 * TAU_US) * wk * mix(p_all) * mix(D_all)
        H = np.zeros((len(d), 2 * levels, 2 * levels), dtype=complex)
        H[:, idx, idx], H[:, levels + idx, levels + idx] = E, E[None, :] - 2 * np.pi * 1e-3 * d[:, None]
        H[:, levels:, :levels], H[:, :levels, levels:] = V, V.conj().T
        lam, Q = np.linalg.eigh(H)
        psi = Q @ (np.exp(-1j * lam * dt)[:, :, None] * (np.conj(np.swapaxes(Q, 1, 2)) @ psi))
    return np.sum(np.abs(psi[:, levels:, :]) ** 2, axis=1)


def finite_points(W, pops, A, deltas_kHz, levels=PULSE_LEVELS, steps=PULSE_STEPS):
    """the transfer per atom of the cloud (W, pops) at deltas_kHz for the pulse of area A on the axis, from finite_pulse at every radius"""
    _, levels_E, p, eta = sites()
    out = np.zeros(len(np.atleast_1d(deltas_kHz)))
    for i, E in enumerate(levels_E):
        if W[i] > 0:
            out += W[i] * finite_pulse(E, eta[i], p[i], pops[i], A, deltas_kHz, levels, steps)
    return out


def thermal(nbar, levels):
    """the thermal populations of mean occupation nbar over the first levels, renormalized there"""
    q = nbar / (1.0 + nbar)
    p = q ** np.arange(levels)
    return p / p.sum()


# the Raman transition --------------------------------------------------------------------------------------------------------------------
def _levels(hyperfine=1.0, fine=1.0, equal_widths=False):
    """the hyperfine sublevels of 5P1/2 and 5P3/2: (J', F', m', energy in GHz above the D1 centroid, Gamma / 2 pi in GHz). hyperfine scales
    every excited hyperfine splitting and fine the fine-structure splitting, both 1 for the atom; equal_widths gives 5P3/2 the width of
    5P1/2, which the two would share without the fine-structure splitting, since the width scales as the cube of the frequency"""
    from core import constants as K
    I = K.I_NUCLEAR
    out = []
    for J, A, B, offset, gamma in ((0.5, K.LEVELS["5P1/2"]["A_MHz"], 0.0, 0.0, K.D1["gamma_MHz"]),
                                   (1.5, D2_A_MHZ, D2_B_MHZ, (K.D2["f_Hz"] - K.D1["f_Hz"]) * 1e-9,
                                    K.D1["gamma_MHz"] if equal_widths else K.D2["gamma_MHz"])):
        for F in np.arange(abs(I - J), I + J + 0.5):
            k = F * (F + 1) - I * (I + 1) - J * (J + 1)
            E = A / 2 * k
            if J > 0.5:
                E += B * (1.5 * k * (k + 1) - 2 * I * (I + 1) * J * (J + 1)) / (4 * I * (2 * I - 1) * J * (2 * J - 1))
            for m in np.arange(-F, F + 0.5):
                out.append((J, int(F), int(m), fine * offset + hyperfine * E * 1e-3, gamma * 1e-3))
    return out


def _ground_GHz(F):
    """the energy of the ground level F above the 5S1/2 centroid (GHz)"""
    from core import constants as K
    return (-5 / 8 if F == 1 else 3 / 8) * K.GROUND_HFS_MHZ * 1e-3


def _dipole_value(F, m, J, Fp, mp, q):
    from sympy import Rational, sqrt
    from sympy.physics.wigner import clebsch_gordan, wigner_6j
    from core import constants as K
    if mp != m + q or abs(mp) > Fp:
        return 0.0
    half, Jp, I = Rational(1, 2), Rational(int(2 * J), 2), Rational(3, 2)
    v = (-1) ** int(Fp + half + 1 + I) * sqrt((2 * Fp + 1) * 2) * wigner_6j(half, Jp, 1, Fp, F, I) * clebsch_gordan(Fp, 1, F, mp, -q, m)
    return float(v) * (1.0 if J < 1 else K.D2["dipole_Cm"] / K.D1["dipole_Cm"])


_DIPOLES = {}


def dipole(F, m, J, Fp, mp, q):
    """the matrix element between |F m> of 5S1/2 and |F' m'> of 5P_J' (m' = m + q, absorption of polarization q) in units of the reduced
    element <J = 1/2||er||J' = 1/2> of D1, from the Wigner-Eckart theorem in the convention of [Steck, Eq. (36)]"""
    key = (F, m, J, Fp, mp, q)
    if key not in _DIPOLES:
        _DIPOLES[key] = _dipole_value(*key)
    return _DIPOLES[key]


def fine_structure_GHz():
    """the splitting of the D2 and D1 centroids (GHz)"""
    from core import constants as K
    return (K.D2["f_Hz"] - K.D1["f_Hz"]) * 1e-9


def below_d1(below_d2_GHz):
    """the detuning below the line F = 1 -> 5P1/2 of beam 1 that lies below_d2_GHz below the line F = 1 -> 5P3/2, the convention of
    raman_rates (negative above it)"""
    return below_d2_GHz - fine_structure_GHz()


def raman_wavelength_nm(below_d2_GHz=RAMAN_DETUNING_GHZ):
    """the vacuum wavelength of beam 1 below_d2_GHz below the line F = 1 -> 5P3/2 (nm)"""
    from core import constants as K
    return K.C / (K.D2["f_Hz"] - _ground_GHz(1) * 1e9 - below_d2_GHz * 1e9) * 1e9


def raman_rates(detuning_GHz, transition, hyperfine=1.0, fine=1.0, coherent=True, equal_widths=False):
    """for the transition of TRANSITIONS (ground g, final g', polarizations of beam 1 and beam 2), beam 1 detuned by detuning_GHz below the
    line from F = 1 to the D1 centroid and beam 2 by the ground splitting further: the two-photon Rabi frequency Omega_R = sum_e
    Omega_1 <e|d.e_1|g> Omega_2 <e|d.e_2|g'>^* / (2 Delta_e), the rates of scattering out of g into F = 2 by each beam, s_1 and s_2, and
    the light shifts of g and g' by each beam, all per unit of Omega_1 Omega_2 or of Omega^2 (Omega in GHz on a transition of unit matrix
    element). The components on e_+1 and e_-1 of a polarization share the factor (-1)^q between <e|d_q|g> and dipole(), which is common.
    The scattering into each |2,m> with each photon polarization q sums the amplitudes of every excited path before squaring
    (Kramers-Heisenberg), each decay amplitude (Gamma_e / sum_f,q |<f|d_q|e>|^2)^(1/2) <f|d_q|e>; coherent=False sums the probabilities"""
    g, gp, pol1, pol2 = TRANSITIONS[transition]
    split = _ground_GHz(2) - _ground_GHz(1)

    def amp(state, J, Fp, mp, pol):
        return sum(c * dipole(state[0], state[1], J, Fp, mp, q) for q, c in pol.items())
    out = dict(omega_R=0.0, s1=0.0, s2=0.0, shift_g=[0.0, 0.0], shift_gp=[0.0, 0.0])
    scattered = [{}, {}]                 # beam 1 and beam 2: the amplitude of scattering into |2,m> with a photon q, summed over the paths
    for J, Fp, mp, E, gamma in _levels(hyperfine, fine, equal_widths):
        D = -detuning_GHz - E                              # beam 1 from g -> e; beam 2 from g' -> e is the same, both in GHz
        out["omega_R"] += amp(g, J, Fp, mp, pol1) * np.conj(amp(gp, J, Fp, mp, pol2)) / (2 * D)
        branch = sum(dipole(F, m, J, Fp, mp, q) ** 2 for F in (1, 2) for m in range(-F, F + 1) for q in (-1, 0, 1))
        if branch == 0:
            continue
        for k, a in enumerate((amp(g, J, Fp, mp, pol1) / (2 * D), amp(g, J, Fp, mp, pol2) / (2 * (D - split)))):
            for m in range(-2, 3):
                for q in (-1, 0, 1):
                    c = dipole(2, m, J, Fp, mp, q)
                    if c:
                        w = np.sqrt(gamma / branch) * c * a                 # the excited amplitude times that of its decay to |2,m>
                        if coherent:
                            scattered[k][m, q] = scattered[k].get((m, q), 0.0) + w
                        else:
                            out["s%d" % (k + 1)] += abs(w) ** 2
        for k, (pol, Dg, Dgp) in enumerate(((pol1, D, D + split), (pol2, D - split, D))):
            out["shift_g"][k] += abs(amp(g, J, Fp, mp, pol)) ** 2 / (4 * Dg)
            out["shift_gp"][k] += abs(amp(gp, J, Fp, mp, pol)) ** 2 / (4 * Dgp)
    if coherent:
        for k in (0, 1):
            out["s%d" % (k + 1)] = float(sum(abs(v) ** 2 for v in scattered[k].values()))
    out["omega_R"] = abs(out["omega_R"])
    return out


def decay_rate(t_s, n, n_ss, window_s):
    """the rate W of the exponential decay of n - n_ss, fitted by least squares to its logarithm at the times within window_s"""
    t_s, n = np.asarray(t_s, float), np.asarray(n, float)
    keep = (t_s >= window_s[0]) & (t_s <= window_s[1])
    return float(-np.polyfit(t_s[keep], np.log(n[keep] - n_ss), 1)[0])


def parametric():
    """the noise of the lattice on the axis: the axial and radial frequencies; the decay rates of <n> - n_ss at the optimum of chapter 7,
    late (W) and early; the largest one-sided densities of the fractional noise of the depth (1/Hz and dB/Hz) at 2 nu_z and 2 nu_r that
    raise the stationary <n> and the radial energy after 10 ms by PARAMETRIC_RISE; the density at 2 nu_z that raises the stationary <n>
    by PARAMETRIC_PROBE; and the largest densities of the displacement of the sites (m^2/Hz), of the relative phase of the two lattice
    beams (rad^2/Hz) and of the frequency of the laser across 1 m of optical path (Hz^2/Hz) at nu_z for the rise PARAMETRIC_RISE"""
    import config
    from core import constants as K, trap
    with open(CHAPTER7, encoding="utf-8") as f:
        c7 = json.load(f)
    n_ss, t_s = float(c7["n_ss"]), np.array(c7["times_us"]) * 1e-6
    W = decay_rate(t_s, c7["n_t"], n_ss, [1e-3 * x for x in PARAMETRIC_FIT_MS])
    W_early = decay_rate(t_s, c7["n_t"], n_ss, [1e-3 * x for x in PARAMETRIC_EARLY_MS])
    W_late = decay_rate(t_s, c7["n_t"], n_ss, [1e-3 * x for x in PARAMETRIC_LATE_MS])
    nu_z, nu_r = 1e3 * trap.axial_frequency_kHz(), 1e3 * trap.radial_frequency_kHz()
    gamma = lambda x: W * x * n_ss / ((1 + x) * n_ss + 0.5)       # Gamma_p that raises the stationary <n> to (1 + x) n_ss
    gamma_z, gamma_probe = gamma(PARAMETRIC_RISE), gamma(PARAMETRIC_PROBE)
    gamma_r = np.log(1 + PARAMETRIC_RISE) / 10e-3
    S_z, S_probe, S_r = gamma_z / (np.pi * nu_z) ** 2, gamma_probe / (np.pi * nu_z) ** 2, gamma_r / (np.pi * nu_r) ** 2
    S_x = 4 * K.HBAR * PARAMETRIC_RISE * W * n_ss / (K.MASS * (2 * np.pi * nu_z) ** 3)
    S_phi = (2 * 2 * np.pi / (config.TRAP_WAVELENGTH_NM * 1e-9)) ** 2 * S_x
    S_nu = S_phi * (K.C / (2 * np.pi)) ** 2       # the frequency noise of the laser that gives S_phi across 1 m of optical path
    dB = lambda x: float(10 * np.log10(x))
    return dict(rise=PARAMETRIC_RISE, probe=PARAMETRIC_PROBE, n_ss=n_ss, W_per_s=W, W_early_per_s=W_early, W_late_per_s=W_late, nu_z_kHz=nu_z * 1e-3,
                nu_r_kHz=nu_r * 1e-3, gamma_z_per_s=gamma_z, gamma_probe_per_s=gamma_probe, gamma_r_per_s=float(gamma_r), S_z_per_Hz=S_z,
                S_probe_per_Hz=S_probe, S_r_per_Hz=float(S_r), S_z_dB=dB(S_z), S_probe_dB=dB(S_probe), S_r_dB=dB(S_r), S_x_m2_per_Hz=S_x,
                S_phi_rad2_per_Hz=S_phi, S_phi_dB=dB(S_phi), S_nu_1m_Hz2_per_Hz=S_nu, S_nu_1m_Hz_per_rtHz=float(S_nu ** 0.5))


def beam_ratio(s1, s2):
    """the ratio Omega_1 / Omega_2 of the single-beam Rabi frequencies that minimizes the scattering s1 Omega_1^2 + s2 Omega_2^2 at a
    fixed two-photon coupling, that is at a fixed product Omega_1 Omega_2: (s2 / s1)^(1/2)"""
    return (s2 / s1) ** 0.5


def raman_design(detuning_GHz, transition, A):
    """the pulse of area A at detuning_GHz on the transition: the background b per atom in |1,-1>, the powers of the two beams (uW) that
    give its peak Rabi frequency on the axis at the ratio that minimizes b, and their differential light shift of the transition there
    (kHz)"""
    from core import trap
    r = raman_rates(detuning_GHz, transition)
    ratio = beam_ratio(r["s1"], r["s2"])                                  # Omega_1 / Omega_2
    peak_GHz = A / (0.42 * TAU_US * 1e-6) / (2 * np.pi) * 1e-9          # Omega_R / 2 pi at the peak of the Blackman envelope
    O2 = np.sqrt(peak_GHz / r["omega_R"] / ratio)
    O1 = ratio * O2
    shift = sum(O ** 2 * (r["shift_gp"][k] - r["shift_g"][k]) for k, O in enumerate((O1, O2)))
    common = sum(O ** 2 * r["shift_g"][k] for k, O in enumerate((O1, O2)))
    return dict(detuning_GHz=detuning_GHz, common_shift_kHz=float(common * 1e6), background=float(2 * np.sqrt(r["s1"] * r["s2"]) / r["omega_R"] * A),
                powers_uW=[float(trap.power_W(1e3 * O, 1.0) * 1e6) for O in (O1, O2)], light_shift_kHz=float(shift * 1e6))


def self_test():
    ok = True

    def check(name, cond):
        nonlocal ok
        ok &= bool(cond)
        print("%s %s" % ("PASS" if cond else "FAIL", name))
    # the matrix elements: unitarity of the displacement over a long ladder, symmetry, and the Lamb-Dicke limit
    eta = 0.3
    check("the couplings out of a level sum to one", abs(coupling2(4, np.arange(200), eta).sum() - 1) < 1e-12)
    check("the couplings are symmetric in n and m", abs(coupling2(3, 5, eta) - coupling2(5, 3, eta)) < 1e-15)
    check("the first sideband is eta^2 (n + 1) in the Lamb-Dicke limit", abs(coupling2(2, 3, 1e-3) / (1e-6 * 3) - 1) < 1e-5)
    # Eq. (2): the ratio of a thermal distribution is q at any eta, and that of another distribution only to order eta^2
    for eta in (0.05, 0.22, 0.6):
        red, blue = areas(thermal(0.7, 400), eta)
        check("thermal ratio <n>/(<n> + 1) at eta = %g" % eta, abs(red / blue - 0.7 / 1.7) < 1e-10)
    p = np.zeros(400)
    p[[0, 2]] = 0.9, 0.1                                               # a mean occupation of 0.2 that is not thermal
    for eta, tol in ((0.01, 1e-3), (0.22, 0.1)):
        red, blue = areas(p, eta)
        check("non-thermal ratio within %g of <n>/(<n> + 1) at eta = %g" % (tol, eta), abs(red / blue / (0.2 / 1.2) - 1) < tol)
    # Parseval: the area of a line does not depend on its position or on the motion of the resonance during the pulse
    f = np.arange(-2000.0, 2000.0, 0.5)
    t = np.linspace(0.0, TAU_US, 1601)
    w = 0.42 - 0.5 * np.cos(2 * np.pi * t / TAU_US) + 0.08 * np.cos(4 * np.pi * t / TAU_US)
    chirp = 2 * np.pi * 1e-3 * 30.0 * np.sin(2 * np.pi * t / 80.0) * 80.0 / (2 * np.pi)          # a resonance moving by 30 kHz
    F = trapezoid(w[None, :] * np.exp(2j * np.pi * 1e-3 * f[:, None] * t[None, :] + 1j * chirp[None, :]), t, axis=1)
    moving = trapezoid(np.abs(F / trapezoid(w, t)) ** 2, f)
    still = trapezoid(blackman(TAU_US, f), f)
    check("the area of a line is unchanged by a moving resonance (Parseval)", abs(moving / still - 1) < 1e-3)
    check("the Blackman window keeps its side lobes below 1e-5 beyond 3 / tau", blackman(TAU_US, np.arange(3e3 / TAU_US, 1000.0, 0.5)).max() < 1e-5)
    # the Raman transition: the hyperfine levels of 5P3/2 against [Steck, Table 5 and Fig. 2], and the two selection rules of the page
    d2 = sorted({e[3] for e in _levels() if e[0] > 1})
    offset = _levels(hyperfine=0.0)[-1][3]
    check("the hyperfine levels of 5P3/2 are those of Steck within 0.05 MHz",
          np.allclose([1e3 * (x - offset) for x in d2], [-302.074, -229.852, -72.911, 193.741], atol=0.05))
    with_hf, without_hf = raman_rates(68.0, "clock")["omega_R"], raman_rates(68.0, "clock", hyperfine=0.0)["omega_R"]
    check("the clock transition has no coupling without the excited hyperfine splitting", without_hf < 1e-12 * with_hf)
    with_fs, without_fs = raman_rates(68.0, "linear")["omega_R"], raman_rates(68.0, "linear", fine=0.0)["omega_R"]
    check("the coupling of Delta m = 0 falls below 1e-2 of its value without the fine-structure splitting", without_fs < 1e-2 * with_fs)

    s_none = raman_rates(68.0, "linear", hyperfine=0.0, fine=0.0, equal_widths=True)
    s_inco = raman_rates(68.0, "linear", hyperfine=0.0, fine=0.0, coherent=False, equal_widths=True)
    check("without the excited splittings, and with one width, the coherent scattering into F = 2 falls below 1e-5 of the sum of "
          "probabilities (%.1e, from the measured ratio of the two reduced matrix elements)" % (s_none["s1"] / s_inco["s1"]),
          s_none["s1"] < 1e-5 * s_inco["s1"] and s_none["s2"] < 1e-5 * s_inco["s2"])
    near = raman_rates(1.0, "linear")["s1"] / raman_rates(1.0, "linear", coherent=False)["s1"]
    check("1 GHz below the line, where one excited level dominates, the two sums agree within 2 percent (ratio %.4f)" % near, abs(near - 1) < 0.02)

    def differential(D, name):
        r = raman_rates(D, name)
        return sum(r["shift_gp"][k] - r["shift_g"][k] for k in (0, 1)) / r["omega_R"]
    check("sigma+ beams shift the transition by a constant share of Omega_R (vector light shift)",
          abs(differential(1000.0, "sigma") / differential(100.0, "sigma") - 1) < 0.1)
    check("crossed linear beams shift it as 1/Delta_R (no vector light shift)",
          abs(differential(1000.0, "linear") / differential(100.0, "linear") - 0.1) < 0.02)
    # the beam ratio: at a fixed product of the Rabi frequencies, the scattering s1 O1^2 + s2 O2^2 is least at beam_ratio, also for unequal s
    rho = np.geomspace(0.1, 10.0, 20001)
    best = rho[np.argmin(1.0 * rho + 9.0 / rho)]                         # s1 = 1, s2 = 9, O1 = (C rho)^(1/2), O2 = (C / rho)^(1/2): O1 / O2 = rho
    check("the beam ratio that minimizes the scattering is (s2 / s1)^(1/2) for s2 = 9 s1 (%.4f against %.4f)" % (beam_ratio(1.0, 9.0), best),
          abs(beam_ratio(1.0, 9.0) / best - 1) < 1e-3)
    check("the fourth root fails it", abs(9.0 ** 0.25 / best - 1) > 0.1)
    # the propagated pulse: the displacement matrix, the weak limit, the area theorem, and the convergence in levels and steps
    Dm = displacement(120, 0.22)
    check("|<m|D|n>|^2 of displacement equals coupling2", np.allclose(np.abs(Dm[:6, :6]) ** 2, coupling2(*np.meshgrid(np.arange(6), np.arange(6)), 0.22)))
    check("the displacement is unitary on the lowest levels of a long ladder", np.allclose((Dm.conj().T @ Dm)[:8, :8], np.eye(8), atol=1e-12))
    E = 299.2 * np.arange(12) - 1.0 * np.arange(12) ** 2                 # an anharmonic site, kHz above its ground level
    pn = thermal(0.3, 12)
    dl = np.array([-299.2, -240.0, 0.0, 120.0, 297.2, 330.0])
    weak = sum(pn[n] * coupling2(n, m, 0.22) * blackman(TAU_US, dl - (E[m] - E[n])) for n in range(12) for m in range(12))
    small = finite_pulse(E, 0.22, 0.8, pn, 0.02, dl, levels=12) / ((0.02 / 2) ** 2 * 0.8 ** 2)
    check("a weak propagated pulse gives Eq. (1) within 2e-3 (largest deviation %.1e)" % np.max(np.abs(small / weak - 1)),
          np.max(np.abs(small / weak - 1)) < 2e-3)
    one = finite_pulse(np.zeros(1), 0.22, 0.8, np.ones(1), 7.3, [0.0], levels=1)[0]
    check("one level on resonance follows the area theorem, sin^2(A p exp(-eta^2/2) / 2)",
          abs(one - np.sin(7.3 * 0.8 * np.exp(-0.22 ** 2 / 2) / 2) ** 2) < 1e-9)
    ref = finite_pulse(E, 0.22, 1.0, pn, 7.3, dl, levels=12, steps=800)
    check("the pulse of area 7.3 changes by less than 1e-4 with 8 instead of 12 levels and 400 instead of 800 steps",
          np.max(np.abs(finite_pulse(E, 0.22, 1.0, pn, 7.3, dl, levels=8, steps=400) - ref)) < 1e-4)
    radii, levels_E, p_all, eta_all = sites()                       # of the model of the cloud
    held = finite_pulse(levels_E[4], eta_all[4], p_all[4], np.ones(PULSE_LEVELS), 7.3, dl)
    worst = np.max(np.abs(moving_pulse(np.full(PULSE_STEPS, radii[4]), 7.3, dl).sum(axis=1) - held))
    check("an atom of moving_pulse that does not move has the transfer of finite_pulse (largest difference %.1e)" % worst, worst < 1e-9)
    r = _radii((5.0, 0.0), (0.0, 0.05))
    check("the path of an atom through its pulse is that of its middle, forward and backward", abs(0.5 * (r[199] + r[200]) - 5.0) < 1e-3 and np.allclose(r, r[::-1], atol=1e-9))
    # the reach: the binomial counts of the points against the variance of reach(), on one thermal site of 1.5 x 10^3 atoms per point
    grid = np.arange(-400.0, 400.0, 0.25)
    nbar, eta, wz = 0.05, 0.22, 250.0
    red1, blue1 = areas(thermal(nbar, 60), eta)
    S = 0.5 * (red1 * blackman(TAU_US, grid + wz) + blue1 * blackman(TAU_US, grid - wz))
    s = dict(delta_kHz=grid, S=S)
    A, f0, N = 7.3, 2e-4, 1500
    r = reach(s, A, f0)
    pts = np.arange(SAMPLE_KHZ[0], SAMPLE_KHZ[1] + 1e-9, SAMPLE_KHZ[2])
    pr, pb = ((A / 2) ** 2 * np.interp(x, grid, S) + f0 for x in (-pts, pts))
    rng = np.random.default_rng(1)
    trials = 20000
    cr, cb = rng.binomial(N, pr, (trials, len(pts))) / N, rng.binomial(N, pb, (trials, len(pts))) / N
    c0 = rng.binomial(N, f0, (trials, BACKGROUND_POINTS)).mean(axis=1) / N
    R = (cr.sum(1) - len(pts) * c0) / (cb.sum(1) - len(pts) * c0)
    spread = np.std(R / (1 - R))
    check("the spread of <n>_R over binomial counts is that of reach() within 3 percent (%.4f against %.4f)"
          % (spread, r["sigma_unit"] / N ** 0.5), abs(spread / (r["sigma_unit"] / N ** 0.5) - 1) < 0.03)
    shot, sigma = 300, 1.0                                          # five shots of 300 atoms per point, a count noise of 1 atom per shot
    rn = reach(s, A, f0, count_var=sigma ** 2 / shot)
    noisy = lambda c: c + rng.normal(0.0, sigma * (N / shot) ** 0.5 / N, c.shape)
    c0n = noisy(rng.binomial(N, f0, (trials, BACKGROUND_POINTS)) / N).mean(axis=1)
    Rn = ((noisy(cr).sum(1) - len(pts) * c0n) / (noisy(cb).sum(1) - len(pts) * c0n))
    spread_n = np.std(Rn / (1 - Rn))
    check("with a count noise of 1 atom per shot of 300 atoms, the spread is that of reach() within 3 percent (%.4f against %.4f)"
          % (spread_n, rn["sigma_unit"] / N ** 0.5), abs(spread_n / (rn["sigma_unit"] / N ** 0.5) - 1) < 0.03)
    check("and that spread is larger than without the noise by more than 10 percent", spread_n > 1.1 * spread)
    # the parametric excitation: the rates n -> n +- 2 of the perturbation (epsilon / 2) m w^2 x^2,
    # (pi w^2 / 16) S_w(2 w) (n + 1 +- 1)(n +- 1) with S_w = S / 2 pi per unit of angular frequency [Savard 1997], summed over a thermal
    # distribution, against Gamma (<n> + 1/2)
    nu, S, nbar = 3.0e5, 1e-12, 0.7
    w, S_w = 2 * np.pi * nu, S / (2 * np.pi)
    n = np.arange(600)
    pn = thermal(nbar, 600)
    rate = float(np.sum(pn * 2 * np.pi * w ** 2 / 16 * S_w * ((n + 1) * (n + 2) - n * (n - 1))))
    check("the rates n -> n +- 2 give d<n>/dt = pi^2 nu^2 S(2 nu) (<n> + 1/2)",
          abs(rate / (np.pi ** 2 * nu ** 2 * S * (nbar + 0.5)) - 1) < 1e-9)
    check("the same with nu in rad/s instead of Hz fails", abs(rate / (np.pi ** 2 * w ** 2 * S * (nbar + 0.5)) - 1) > 0.5)
    # the shaking of the sites: a classical oscillator x'' = -w^2 (x - x0(t)) with white x0 of one-sided density S gains the energy
    # m w^4 S / 4 per unit time, that is m w^3 S / (4 hbar) quanta, over an ensemble of trajectories
    w, S, dt, steps, paths = 1.0, 1e-3, 0.01, 5000, 4000
    x, v = np.zeros(paths), np.zeros(paths)
    noise = np.random.default_rng(2)
    for _ in range(steps):
        v += -w ** 2 * (x - noise.normal(0.0, (S / (2 * dt)) ** 0.5, paths)) * dt
        x += v * dt
    gain = np.mean(v ** 2 + w ** 2 * x ** 2) / 2 / (steps * dt)
    check("white shaking of the sites heats a classical oscillator at m w^4 S_x / 4 within 6 percent (%.4g against %.4g)"
          % (gain, w ** 4 * S / 4), abs(gain / (w ** 4 * S / 4) - 1) < 0.06)
    check("the same with S_x per unit of angular frequency fails", abs(gain / (w ** 4 * S / (4 * 2 * np.pi)) - 1) > 0.5)
    ts = np.linspace(0.0, 10e-3, 201)
    curve = 4.5e-3 + 0.15 * np.exp(-270.0 * ts)
    check("decay_rate returns the rate of a single exponential",
          abs(decay_rate(ts, curve, 4.5e-3, (5e-3, 10e-3)) / 270.0 - 1) < 1e-9)
    check("decay_rate with n_ss 10 percent high does not",
          abs(decay_rate(ts, curve, 4.95e-3, (5e-3, 10e-3)) / 270.0 - 1) > 0.01)
    return 0 if ok else 1


# the cloud -----------------------------------------------------------------------------------------------------------------------------------
def sites():
    """the radii of the table of core.cloud, the bound levels of the local site at each (kHz above its ground level), the profile p(r) and
    the Lamb-Dicke parameter eta_R(r) of the Raman transition"""
    from core import cloud, trap
    radii, levels = cloud._axial_levels()
    p = np.array([float(trap.profile(r)) for r in radii])
    from core import constants as K
    eta = 2 * trap.lamb_dicke() * K.D1["wavelength_nm"] / raman_wavelength_nm() * p ** -0.25
    return radii, [np.asarray(E) for E, _ in levels], p, eta


def before(start="default"):
    """the weights of the radii and the populations of the bound levels at each, before the cooling: Eq. (2) of core.cloud, thermal at the
    axial temperature of the start"""
    from core import cloud, constants as K, parameters as par
    radii, levels, _, _ = sites()
    T_ax = par.STARTS[start][1]
    dr = np.gradient(radii)
    W = np.array([cloud.radial_density(r, start) for r in radii]) * dr
    pops = []
    for E in levels:
        b = np.exp(-E / (K.KHZ_PER_UK * T_ax))
        pops.append(b / b.sum())
    return W / W.sum(), pops


def start_weights(start):
    """the weight of each orbit in the cloud that chapter 10 follows (core.trajectories.atoms): the weight of the orbit in
    core.orbits.thermal_orbits times the axial weight A(r) of core.cloud at the starting radius of each of its phases, summed over the
    phases, so that the weights sum to one. The orbits that chapter 10 records carry the first factor alone"""
    from core import trajectories as TR
    paths, rows = TR.atoms(start)
    w = np.zeros(len(paths))
    for i, wi, _, _ in rows:
        w[i] += wi
    return paths, w


def after(target=None):
    """the weights of the radii and the populations of the bound levels at each, after 10 ms: each orbit of chapter 10, with its weight in
    the cloud that chapter 10 follows (start_weights), spread over its radii in proportion to the time it spends there, and at each radius
    the thermal distribution of the mean occupation of the orbits there, weighted alike. With target, every mean occupation is scaled so
    that the mean over the atoms is target"""
    radii, levels, _, _ = sites()
    with open(TRAJECTORIES, encoding="utf-8") as f:
        done = json.load(f)
    paths, weights = start_weights(done["start"])
    W = np.zeros(len(radii))
    mean = np.zeros(len(radii))                      # the weighted <n> at each radius
    for o in done["orbits"]:
        j = min(range(len(paths)), key=lambda q: abs(paths[q]["E_uK"] - o["E_uK"]) + abs(paths[q]["L"] - o["L"]))
        path = paths[j]
        assert abs(path["E_uK"] - o["E_uK"]) < 1e-6 * max(1.0, o["E_uK"]) and abs(path["L"] - o["L"]) < 1e-9 + 1e-6 * o["L"]
        assert abs(path["weight"] - o["weight"]) < 1e-12 + 1e-9 * o["weight"]      # the orbit that chapter 10 records
        idx = np.abs(np.asarray(path["r_um"])[:, None] - radii[None, :]).argmin(axis=1)
        share = np.bincount(idx, minlength=len(radii)) / len(idx)
        W += weights[j] * share
        mean += weights[j] * share * o["n_10ms"]
    keep = W > 0
    mean[keep] /= W[keep]
    if target is not None:
        mean *= target / float(np.sum(W * mean) / W.sum())
    pops = [thermal(mean[i], len(E)) for i, E in enumerate(levels)]
    return W / W.sum(), pops


def spectrum(W, pops, tau_us=TAU_US):
    """the spectrum of Eq. (1) per atom against delta (kHz), in units of (A / 2)^2: the carrier and the first and second sidebands of every
    bound level at every radius; and the areas of the red and blue sidebands, the mean occupation and the Raman reading <n>_R"""
    radii, levels, p, eta = sites()
    grid = np.arange(-SPAN_KHZ, SPAN_KHZ + STEP_KHZ / 2, STEP_KHZ)
    lines = np.zeros(len(grid))
    red = blue = nbar = 0.0
    for i, E in enumerate(levels):
        if W[i] <= 0:
            continue
        pn, n = pops[i], np.arange(len(E))
        r_i, b_i = areas(pn, eta[i])
        red, blue, nbar = red + W[i] * p[i] ** 2 * r_i, blue + W[i] * p[i] ** 2 * b_i, nbar + W[i] * float(np.sum(n * pn))
        for d in (-2, -1, 0, 1, 2):
            m = n + d
            ok = (m >= 0) & (m < len(E))
            pos = E[m[ok]] - E[n[ok]]
            s = W[i] * p[i] ** 2 * pn[ok] * coupling2(n[ok], m[ok], eta[i])
            k = np.rint((pos + SPAN_KHZ) / STEP_KHZ).astype(int)
            inside = (k >= 0) & (k < len(grid))
            np.add.at(lines, k[inside], s[inside])
    kernel = blackman(tau_us, np.arange(-SPAN_KHZ, SPAN_KHZ + STEP_KHZ / 2, STEP_KHZ))
    S = np.convolve(lines, kernel, mode="same")
    R = red / blue
    return dict(delta_kHz=grid, S=S, red=red, blue=blue, ratio=R, nbar=nbar, nbar_R=R / (1 - R))


def sample_points():
    """the detunings |delta| (kHz) at which each sideband is sampled"""
    return np.arange(SAMPLE_KHZ[0], SAMPLE_KHZ[1] + 1e-9, SAMPLE_KHZ[2])


def reach(s, A, background, shift_kHz=0.0, count_var=0.0):
    """reach_points for the spectrum s of spectrum() read with the pulse of area A in the weak limit, Eq. (1); shift_kHz moves every line
    against the points"""
    pts = sample_points()
    red = (A / 2) ** 2 * np.interp(-pts - shift_kHz, s["delta_kHz"], s["S"])
    blue = (A / 2) ** 2 * np.interp(pts - shift_kHz, s["delta_kHz"], s["S"])
    return reach_points(red, blue, background, count_var)


def reach_points(red, blue, background, count_var=0.0):
    """the uncertainty of <n>_R per atom of a point, for the transfers red and blue at the points of each sideband: the sums of the
    transfers less the mean of BACKGROUND_POINTS points of background, with the binomial variance of N atoms in |1,-1> at every point (the
    result times N^(-1/2)). background is the transfer of the background points, which every point carries too. count_var adds the
    variance of the count per atom of a point at every point, sigma^2 / ATOMS_PER_SHOT for a count noise of sigma atoms per shot"""
    red, blue = np.asarray(red, dtype=float), np.asarray(blue, dtype=float)
    K, f0 = len(red), background
    var0 = (f0 * (1 - f0) + count_var) / BACKGROUND_POINTS
    vr = np.sum((red + f0) * (1 - red - f0) + count_var) + K ** 2 * var0
    vb = np.sum((blue + f0) * (1 - blue - f0) + count_var) + K ** 2 * var0
    Ar, Ab = red.sum(), blue.sum()
    R = Ar / Ab
    sR = R * np.sqrt(vr / Ar ** 2 + vb / Ab ** 2 - 2 * K ** 2 * var0 / (Ar * Ab))
    return dict(points=2 * K + BACKGROUND_POINTS, red_mean=float(np.mean(red) + f0), ratio=float(R), nbar_R=float(R / (1 - R)), sigma_unit=float(sR / (1 - R) ** 2),
                red_peak=float(red.max()))


def detection(rows, background):
    """the atoms per point that read <n> to PRECISION at the residual RESIDUALS[1], for each cloud of rows (the reach table) and each
    noise of the count COUNT_NOISE, in atoms per shot of ATOMS_PER_SHOT atoms, from the transfers of the propagated pulse"""
    out = []
    for r in rows:
        f0 = background + RESIDUALS[1]
        per = []
        for sigma in (0.0,) + COUNT_NOISE:
            q = reach_points(r["red_points"], r["blue_points"], f0, sigma ** 2 / ATOMS_PER_SHOT)
            per.append(dict(sigma=sigma, atoms_per_point=float((q["sigma_unit"] / (PRECISION * q["nbar_R"])) ** 2)))
        out.append(dict(label=r["label"], atoms_per_shot=ATOMS_PER_SHOT, noise=per))
    return out


def shifted_reading(cloud, A, shifts_kHz):
    """<n>_R read at the points without background, with the propagated pulse of area A (finite_points), for the cloud (W, pops) with
    every line shifted by each of shifts_kHz"""
    pts = sample_points()
    d = np.concatenate([-pts, pts])[None, :] - np.atleast_1d(np.asarray(shifts_kHz, dtype=float))[:, None]
    f = finite_points(*cloud, A, d.ravel()).reshape(d.shape)
    red, blue = f[:, :len(pts)].sum(axis=1), f[:, len(pts):].sum(axis=1)
    return red / (blue - red)


def shift_tolerance(cloud, A):
    """the smallest shift of every line (kHz) that changes <n>_R read at the points with the propagated pulse by BIAS_LIMIT, toward lower
    and toward higher two-photon detuning: scanned at SHIFT_SCAN_KHZ and refined between the steps around the first crossing; inf beyond
    the scan. A shift toward lower detuning brings the red points nearer the carrier, which the pulse broadens"""
    ref = shifted_reading(cloud, A, [0.0])[0]
    scan = np.concatenate([-SHIFT_SCAN_KHZ, SHIFT_SCAN_KHZ])
    bias = np.abs(shifted_reading(cloud, A, scan) / ref - 1).reshape(2, -1)
    out = dict(reference=float(ref), scan_kHz=SHIFT_SCAN_KHZ.tolist(), bias_lower=bias[0].tolist(), bias_higher=bias[1].tolist())
    for k, (side, sign) in enumerate((("lower", -1.0), ("higher", 1.0))):
        over = np.nonzero(bias[k] > BIAS_LIMIT)[0]
        if not len(over):
            out[side] = float("inf")
            continue
        i = int(over[0])
        lo = float(SHIFT_SCAN_KHZ[i - 1]) if i else 0.0
        out[side] = float(brentq(lambda x: abs(shifted_reading(cloud, A, [sign * x])[0] / ref - 1) - BIAS_LIMIT, lo,
                                 float(SHIFT_SCAN_KHZ[i]), xtol=0.05))
    out["kHz"] = min(out["lower"], out["higher"])
    out["side"] = "lower" if out["lower"] <= out["higher"] else "higher"
    other = 1.0 if out["side"] == "lower" else -1.0
    out["bias_other"] = float(abs(shifted_reading(cloud, A, [other * out["kHz"]])[0] / ref - 1)) if np.isfinite(out["kHz"]) else 0.0
    return out


def spread_readings(A):
    """the sampled reading of clouds with the radial weights and the mean <n> of the cloud after 10 ms, but with <n> at each radius
    proportional to p(r)^k for k in SPREAD_POWERS: the reading weights each radius by its transfer, and so depends on how <n> is spread
    over the radii. edge_over_axis is the ratio of <n> at the outermost radius with atoms to that on the axis"""
    W, pops = after()
    _, levels, p, _ = sites()
    mean = lambda q: float(sum(W[i] * (np.arange(len(x)) @ x) for i, x in enumerate(q)))
    target = mean(pops)
    out = []
    for k in SPREAD_POWERS:
        m = p ** k * target / float(W @ p ** k)
        q = [thermal(m[i], len(E)) for i, E in enumerate(levels)]
        nR = float(shifted_reading((W, q), A, [0.0])[0])
        out.append(dict(power=k, edge_over_axis=float(m[W > 0][-1] / m[0]), nbar=mean(q), nbar_R=nR, bias=nR / mean(q) - 1))
    return out


def tail_readings(A, nbar, P0):
    """the sampled reading of clouds with the mean <n> = nbar and the population P0 of n = 0 of chapter 10, and the radial profile of <n>
    of the cloud after 10 ms. Each radius holds a cold thermal part and a hot thermal part of mean n_hot in TAIL_HOT, the hot share
    proportional to the local <n> and scaled so that the population of n = 0 over the atoms is P0. The first row is thermal at every
    radius. The thermal rebuild of after() puts 1 - P0 close to <n>, while chapter 10 holds a tail of atoms above n = 1"""
    W, pops = after()
    _, levels, _, _ = sites()
    m = np.array([np.arange(len(x)) @ x for x in pops])
    m *= nbar / float(W @ m)
    mean = lambda c: float(sum(W[i] * (np.arange(len(x)) @ x) for i, x in enumerate(c)))
    ground = lambda c: float(sum(W[i] * x[0] for i, x in enumerate(c)))

    def cloud(q, n_hot):
        out = []
        for mi, E in zip(m, levels):
            qi = q * mi / nbar                                   # the hot share at this radius, which keeps the cold mean positive
            out.append((1 - qi) * thermal((mi - qi * n_hot) / (1 - qi), len(E)) + qi * thermal(n_hot, len(E)))
        return out
    out = []
    for n_hot in (0.0,) + TAIL_HOT:
        q = 0.0 if n_hot == 0 else brentq(lambda q: ground(cloud(q, n_hot)) - P0, 1e-9, 0.999 * nbar / n_hot, xtol=1e-12)
        c = cloud(q, n_hot)
        nR = float(shifted_reading((W, c), A, [0.0])[0])
        out.append(dict(n_hot=n_hot, share=q, nbar=mean(c), P0=ground(c), nbar_R=nR, bias=nR / mean(c) - 1))
    return out


def run():
    """compute the two spectra, the readings and the budget, write images/thermometry.json and draw the figure"""
    from core import trap, cloud
    with open(OPTIMUM, encoding="utf-8") as f:
        opt = json.load(f)
    radii, levels, p, eta = sites()
    first = np.array([E[1] - E[0] for E in levels])
    second = np.array([E[2] - E[0] if len(E) > 2 else np.nan for E in levels])     # the transition n = 0 -> 2 of a modulated depth
    ok = np.isfinite(second)
    out = {"tau_us": TAU_US, "eta_R": float(eta[0]), "omega_z_kHz": float(trap.axial_frequency_kHz()),
           "omega_z_cut_kHz": float(np.interp(cloud.cut_radius_um(), radii, first)), "nu02_kHz": float(second[0]),
           "nu02_cut_kHz": float(np.interp(cloud.cut_radius_um(), radii[ok], second[ok])),
           "carrier_leak": float(blackman(TAU_US, [np.interp(cloud.cut_radius_um(), radii, first)])[0])}
    paths, w = start_weights("default")                            # the radial periods over the atoms of the cloud
    T = np.array([q["period_us"] for q in paths])
    order = np.argsort(T)
    cum = np.cumsum(w[order]) / w.sum()
    out["radial_period_us"] = [float(T[order][np.searchsorted(cum, x)]) for x in (0.1, 0.5, 0.9)]
    spectra = {}
    for name, (W, pops) in (("before", before()), ("after", after())):
        s = spectrum(W, pops)
        red_side, blue_side = s["delta_kHz"] < -EDGE_KHZ, s["delta_kHz"] > EDGE_KHZ
        keep = slice(0, None, 4)                                         # the spectrum on a 1 kHz grid, which the figure draws
        spectra[name] = dict(delta_kHz=s["delta_kHz"][keep].round(2).tolist(), S=[float("%.4g" % x) for x in s["S"][keep]])
        out[name] = dict(nbar=s["nbar"], ratio=s["ratio"], nbar_R=s["nbar_R"], bias=s["nbar_R"] / s["nbar"] - 1,
                         red_peak=float(s["S"][red_side].max()), blue_peak=float(s["S"][blue_side].max()),
                         carrier_peak=float(s["S"].max()))
    a = out["after"]
    with open(TRAJECTORIES, encoding="utf-8") as f:
        traj = json.load(f)
    a.update(nbar_chapter=float(traj["n_10ms"]), share_1m1=float(opt["internal_10ms"][0][0]))   # block 0, level 0 of the layout: |1,-1>
    A_weak = 2 * np.sqrt(BLUE_TRANSFER / a["blue_peak"])                # the area that transfers BLUE_TRANSFER at the blue peak by Eq. (1)
    cloud_after = after()
    pts = sample_points()
    A = brentq(lambda area: finite_points(*cloud_after, area, pts).max() - BLUE_TRANSFER, A_weak, 2 * A_weak, xtol=1e-3)
    P_r = (A / 2) ** 2 * a["red_peak"]
    design = dict(raman_design(below_d1(RAMAN_DETUNING_GHZ), DESIGN, A), detuning_GHz=RAMAN_DETUNING_GHZ)
    from core import constants as K
    out["budget"] = dict(blue_transfer=BLUE_TRANSFER, pulse_area=float(A), pulse_area_weak=float(A_weak), red_transfer=float(P_r), design=DESIGN,
                         mean_profile=float(np.sum(cloud_after[0] * p)),   # the scattering of the mean atom relative to one on the axis
                         first_spacing_kHz=float(first[0]), pulse_levels=PULSE_LEVELS,
                         raman_peak_kHz=float(A / (0.42 * TAU_US * 1e-6) / (2 * np.pi) * 1e-3), precision=PRECISION,
                         residuals=list(RESIDUALS), sample_kHz=list(SAMPLE_KHZ), background_points=BACKGROUND_POINTS, bias_limit=BIAS_LIMIT,
                         field_kHz_per_mG=float(K.MU_B_MHZ_PER_G), depth_kHz=float(1e3 * trap.depth_MHz()),
                         eta_microwave=float(out["eta_R"] / 2 * raman_wavelength_nm() * 1e-9 * K.GROUND_HFS_MHZ * 1e6 / K.C),
                         wavelength_nm=float(raman_wavelength_nm()), **design)
    out["detunings"] = [dict({name: raman_design(below_d1(D), name, A) for name in TRANSITIONS}, detuning_GHz=D) for D in DETUNINGS_GHZ]
    grid = np.geomspace(10.0, 3000.0, 31)
    out["detuning_curve"] = dict(detuning_GHz=grid.tolist(), **{name: [raman_design(below_d1(D), name, A)["background"] for D in grid]
                                                                for name in TRANSITIONS})

    deltas = np.concatenate([-pts, pts])
    atoms = lambda q: (q["sigma_unit"] / (PRECISION * q["nbar_R"])) ** 2

    def row(label, cloud, tolerance=False):
        """the reading of one cloud: in the weak limit from its spectrum, and with the pulse propagated (finite_points), which the page
        quotes. With tolerance, the shift of every line that biases the reading by BIAS_LIMIT (shift_tolerance)"""
        s = spectrum(*cloud)
        f = finite_points(*cloud, A, deltas)
        red, blue = f[:len(pts)], f[len(pts):]
        r = dict(label=label, nbar=s["nbar"], red_points=red.tolist(), blue_points=blue.tolist())
        if tolerance:
            r["shift"] = shift_tolerance(cloud, A)
        for eps in RESIDUALS:
            f0 = design["background"] + eps
            q = reach_points(red, blue, f0)
            weak = reach(s, A, f0)
            n = atoms(q)                                                # the background points count BACKGROUND_POINTS n f0 atoms
            r["eps_%g" % eps] = dict(q, atoms_per_point=n, atoms_per_point_weak=atoms(weak), nbar_R_weak=weak["nbar_R"],
                                     background_counts=BACKGROUND_POINTS * n * f0, background_zero=float((1 - f0) ** (BACKGROUND_POINTS * n)))
        return r
    out["reach"] = [row("prediction", cloud_after, True)] + [row("%g" % x, after(x), True) for x in TARGET_NBAR]
    out["detection"] = detection(out["reach"], design["background"])
    out["spread"] = spread_readings(A)
    out["tail"] = tail_readings(A, float(traj["n_10ms"]), float(opt["P0_10ms"]))
    out["reach_curve"] = [row("%g" % x, after(x)) for x in REACH_NBAR]
    scan = []
    for area in sorted(AREA_SCAN + (float(A),)):                    # the scattering grows with the area at a fixed detuning
        f = finite_points(*cloud_after, area, deltas)
        q = reach_points(f[:len(pts)], f[len(pts):], design["background"] * area / A + RESIDUALS[1])
        scan.append(dict(area=area, blue_peak=float(f[len(pts):].max()), red_peak=float(f[:len(pts)].max()), nbar_R=q["nbar_R"],
                         atoms_per_point=atoms(q), axis_01=float(np.sin(area * eta[0] * np.exp(-eta[0] ** 2 / 2) / 2) ** 2)))
    out["area_scan"] = scan
    pred = out["reach"][0]                                           # the transfers of the propagated pulse at the highest points
    out["budget"].update(red_transfer_weak=out["budget"]["red_transfer"], red_transfer=max(pred["red_points"]),
                         blue_transfer_pulse=max(pred["blue_points"]))
    t = np.array(opt["times_us"]) * 1e-3
    n_t, sem_t = np.array(opt["n_t"]), np.array(opt["sem_t"])
    out["spectra"] = spectra
    out["table"] = [dict(t_ms=x, nbar=float(np.interp(x, t, n_t)), sem=float(np.interp(x, t, sem_t))) for x in TABLE_MS]
    out["lost_10ms"], out["P0_10ms"] = opt["lost_10ms"], opt["P0_10ms"]
    out["parametric"] = parametric()
    with open(RESULTS, "w", encoding="utf-8", newline="\n") as f:
        json.dump(out, f, indent=1)
        f.write("\n")
    draw()
    return out


CLOUDS = os.path.join(IMAGES, "thermometry_clouds.json")      # the readings of the final clouds of chapters 11 to 13 (clouds)


def joint_cloud(joint, sublevel="1,-1"):
    """(W, pops) of the atoms of one ground sublevel from the joint record of core.ensemble, the population of every axial level in each ring of
    the distance from the axis: each ring stands at the radius of sites() nearest to its middle"""
    from core import ensemble
    radii, levels, _, _ = sites()
    W, pops = np.zeros(len(radii)), [thermal(0.0, len(E)) for E in levels]
    half = 0.5 * (ensemble.RADII_UM[1] - ensemble.RADII_UM[0])
    for r, ring in zip(ensemble.RADII_UM, np.asarray(joint[sublevel], float)):
        i = int(np.argmin(np.abs(radii - r - half)))
        kept = ring[:len(levels[i])]
        if kept.sum() > 0:
            W[i], pops[i] = ring.sum(), np.pad(kept / kept.sum(), (0, len(levels[i]) - len(kept)))
    return W / W.sum(), pops


def final_clouds():
    """[(line, name, summary of core.ensemble with its joint record)] of the final clouds of chapters 11, 12 and 13"""
    load = lambda chapter, name: json.load(open(os.path.join(places.folder(ROOT, chapter), "results", name), encoding="utf-8"))
    points = load("11_d2_line", "cloud.json")["points"]
    out = [(k[:2], {"D1": "no pump, near zero field", "D1 high": "no pump, high field", "D2 low": "no pump, near zero field",
                                               "D2 high": "no pump, high field"}[k], q["cloud"]) for k, q in points.items()]
    for chapter, names in (("12_pump_laser", {"pump, clock field": "pump laser, clock field"}), ("13_second_drive", {"second tone on the EOM": "second tone, clock field"})):
        for line, q in load(chapter, "final.json")["lines"].items():
            out += [(line, names[r["name"]], r) for r in q["rows"] if r["name"] in names and r.get("start", "|1,-1>") == "|1,-1>"]
    return out


MOVING_ATOMS = 120                     # the atoms of the comparison of moving and held ones (moving_readings)


def _radii(pos, vel, steps=PULSE_STEPS):
    """the distances from the axis at the middle of the steps of the pulse of an atom of the lattice ground level, at pos (um) and vel (um/us) at the middle of the pulse"""
    from core import orbits as OB
    dt, sides = TAU_US / steps, []
    for sign in (-1.0, 1.0):
        q, v, r = np.array([pos], float), sign * np.array([vel], float), []
        a = OB.acceleration(q, np.zeros(1))
        for _ in range(steps // 2):
            r.append(float(np.hypot(*(q + 0.5 * dt * v)[0])))
            v += 0.5 * dt * a
            q += dt * v
            a = OB.acceleration(q, np.zeros(1))
            v += 0.5 * dt * a
        sides.append(r)
    return np.array(sides[0][::-1] + sides[1])


def _both(job):
    """the transfers of one atom at the points of both sidebands, held at its distance at the middle of the pulse and moving: (that distance, held, moving)"""
    pos, vel, A = job
    r, pts = float(np.hypot(*pos)), sample_points()
    d = np.concatenate([-pts, pts])
    return r, moving_pulse(np.full(PULSE_STEPS, r), A, d), moving_pulse(_radii(pos, vel), A, d)


def moving_readings(final, A):
    """for each cloud of final_clouds() the reading of MOVING_ATOMS atoms that move across the fiber during the pulse over that of the same atoms held at their distance at its
    middle. The atoms are drawn from the start of the clouds, whose radial motion the light does not cool, and carry the axial levels of |1,-1> of their ring of the cloud"""
    from multiprocessing import Pool
    from core import ensemble as EN
    cld = EN.cloud(4400, "thermometry")
    per = cld.weights[cld.atom] / cld.counts[cld.atom]
    pick = np.random.default_rng(5).choice(len(cld), size=MOVING_ATOMS, replace=False, p=per / per.sum())
    with Pool(int(os.environ.get("RUN_WORKERS", "10"))) as pool:
        res = pool.map(_both, [(cld.pos[i], cld.vel[i], A) for i in pick], chunksize=1)
    ring = np.clip(np.digitize([q[0] for q in res], EN.RADII_UM) - 1, 0, len(EN.RADII_UM) - 1)
    K, out = len(sample_points()), []
    for _, _, q in final:
        joint = np.asarray(q["joint"]["1,-1"], float)[:, :PULSE_LEVELS]
        P = joint[ring] / np.bincount(ring, minlength=len(joint))[ring][:, None]          # the atoms of each ring share its population
        f = [np.einsum("adn,an->d", np.array([r[k] for r in res]), P) for k in (1, 2)]
        held, moving = (x[:K].sum() / (x[K:].sum() - x[:K].sum()) for x in f)
        out.append(float(moving / held))
    return out


DELAY_US, DELAY_ATOMS = 1000.0, 2200   # the time between the end of the cooling and the pulse, in which the field rises, and the atoms of the estimate


def delayed_readings(final, A):
    """for each cloud of final_clouds() its reading after DELAY_US in the dark over that at the end of the cooling. The atoms move across the core and keep their axial levels,
    those of |1,-1> in their ring at the end of the cooling"""
    from core import ensemble as EN, orbits as OB
    cld = EN.cloud(DELAY_ATOMS, "thermometry")
    w = cld.weights[cld.atom] / cld.counts[cld.atom]
    ring = lambda q: np.clip(np.digitize(np.hypot(*q.T), EN.RADII_UM) - 1, 0, len(EN.RADII_UM) - 1)
    q, v, dt, zero = np.array(cld.pos, float), np.array(cld.vel, float), 1.0, np.zeros(len(cld.pos))
    start, a = ring(q), OB.acceleration(q, zero)
    for _ in range(int(DELAY_US / dt)):
        v += 0.5 * dt * a
        q += dt * v
        a = OB.acceleration(q, zero)
        v += 0.5 * dt * a
    end, pts, out = ring(q), sample_points(), []
    for _, _, s in final:
        joint = np.asarray(s["joint"]["1,-1"], float)
        each = joint / np.maximum(np.bincount(start, weights=w, minlength=len(joint)), 1e-300)[:, None]        # the atoms of each ring share its population
        reads = []
        for at in (start, end):
            moved = np.zeros_like(joint)
            np.add.at(moved, at, w[:, None] * each[start])
            f = finite_points(*joint_cloud({"1,-1": moved}), A, np.concatenate([-pts, pts]))
            reads.append(reach_points(f[:len(pts)], f[len(pts):], 0.0)["nbar_R"])
        out.append(float(reads[1] / reads[0]))
    return out


def clouds():
    """the reading of the Raman pulse of the design on the atoms in |1,-1> of every final cloud, beside their <n> and that of all the atoms, how the motion of the atoms
    during the pulse and in the time before it changes it, and the atoms in |1,-1> per point that read it to PRECISION with an ideal count and the residual RESIDUALS[1]"""
    with open(RESULTS, encoding="utf-8") as f:
        b = json.load(f)["budget"]
    A, pts = b["pulse_area"], sample_points()
    rows, final = [], final_clouds()
    for (line, name, q), moving, delayed in zip(final, moving_readings(final, A), delayed_readings(final, A)):
        g = q["ground"]["1,-1"]
        f = finite_points(*joint_cloud(q["joint"]), A, np.concatenate([-pts, pts]))
        read = reach_points(f[:len(pts)], f[len(pts):], 0.0)
        count = reach_points(f[:len(pts)], f[len(pts):], b["background"] + RESIDUALS[1])
        rows.append(dict(line=line, name=name, nbar=q["n_10ms"], sem=q["sem"], share=g["pop"], nbar_1m1=g["n"], nbar_R=read["nbar_R"], moving_over_held=moving, delayed_over_now=delayed,
                         atoms_per_point=float((count["sigma_unit"] / (PRECISION * count["nbar_R"])) ** 2)))
    with open(CLOUDS, "w", encoding="utf-8", newline="\n") as f:
        json.dump(dict(pulse_area=A, moving_atoms=MOVING_ATOMS, delay_us=DELAY_US, rows=rows), f, indent=1)
        f.write("\n")
    return rows


def draw():
    """the figure of docs/THERMOMETRY.md, from images/thermometry.json and the curve <n>(t) of chapter 10: (a) the spectra before and
    after 10 ms, (b) the ratio of the areas against the cooling time"""
    from core import figures
    with open(RESULTS, encoding="utf-8") as f:
        out = json.load(f)
    with open(OPTIMUM, encoding="utf-8") as f:
        opt = json.load(f)
    spectra = {k: {q: np.array(v) for q, v in s.items()} for k, s in out["spectra"].items()}
    t, n_t, sem_t = np.array(opt["times_us"]) * 1e-3, np.array(opt["n_t"]), np.array(opt["sem_t"])
    style.setup()
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, 6.6 * style.CM))
    ax = fig.add_axes([0.075, 0.17, 0.5, 0.74])
    floor = 1e-6
    for name, ls, color, label in (("before", style.DASHED, style.MUTED, "before the cooling"),
                                   ("after", "-", style.COLOR["master equation"], "after 10 ms of cooling")):
        s = spectra[name]
        ax.plot(s["delta_kHz"], np.maximum(s["S"], floor), ls=ls, color=color, lw=style.DATA_PT, label=label)
    top = 3e-2                                                           # the marks of the axial frequency on the axis end below the labels
    for x, label in ((-out["omega_z_kHz"], "−ω$_z$"), (out["omega_z_kHz"], "ω$_z$")):
        ax.plot([x, x], [1e-5, top], color=style.LIGHT, lw=style.FRAME_PT, ls=(0, (1, 1.5)), zorder=0)
        ax.text(x, 1.3 * top, label, ha="center", va="bottom", fontsize=style.TEXT_MIN_PT)
    ax.set(yscale="log", xlim=(-SPAN_KHZ, SPAN_KHZ), ylim=(1e-5, 10.0), xlabel="two-photon detuning δ/2π (kHz)",
           ylabel="transfer per atom, units of (A/2)²")
    kw = dict(fontsize=style.TEXT_MIN_PT, ha="center", va="bottom")
    ax.text(-190, 0.06, "red\nsideband", **kw)
    ax.text(190, 0.06, "blue\nsideband", **kw)
    ax.text(0, 0.75, "carrier", **kw)
    ax.set_yticks([10.0 ** k for k in range(-5, 1)])
    ax.legend(loc="upper left", ncol=2, fontsize=style.TEXT_MIN_PT, bbox_to_anchor=(0.0, 1.0))
    style.panel(ax, "a")
    bx = fig.add_axes([0.69, 0.17, 0.29, 0.74])
    r = n_t / (1 + n_t)
    lo, hi = (n_t - sem_t) / (1 + n_t - sem_t), (n_t + sem_t) / (1 + n_t + sem_t)
    bx.fill_between(t, lo, hi, color=style.LIGHT, lw=0)
    bx.plot(t, r, color=style.COLOR["master equation"], lw=style.DATA_PT, label="⟨n⟩/(⟨n⟩ + 1), chapter 10")
    for k, (x, name) in enumerate(((0.0, "before"), (10.0, "after"))):           # one point per call: the check samples along a line
        bx.plot([x], [out[name]["ratio"]], ls="none", marker="o", mfc="white", mec=style.COLOR["master equation"], ms=4.5,
                label="ratio of the areas, Eq. (2)" if k == 0 else None)
    bx.set(yscale="log", xlim=(-0.3, 10.5), ylim=(8e-3, 1.0), xlabel="cooling time (ms)", ylabel="red area / blue area")
    bx.legend(loc="upper right", fontsize=style.TEXT_MIN_PT)
    style.panel(bx, "b", y=1.05)
    figures.save(fig, IMAGES, "thermometry", [OPTIMUM, TRAJECTORIES, RESULTS])
    draw_background(out)
    draw_reach(out)
    draw_clouds()
    draw_budget(out)
    draw_setup()


def draw_background(out):
    """the choice of the Raman transition and its detuning: (a) the background per atom against the detuning of the Raman beams for the three transitions and polarizations,
    (b) the light shift of the transition |1,-1> -> |2,-1> by the beams of the same pulse for the two polarizations, with the shift that biases the reading by BIAS_LIMIT"""
    from core import figures
    style.setup()
    fig, (ax, bx) = style.plt.subplots(1, 2, figsize=(style.WIDTH_CM["two"] * style.CM, 6.4 * style.CM))
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.18, top=0.92, wspace=0.26)
    c, b = out["detuning_curve"], out["budget"]
    looks = {"clock": ((0, (1, 1.5)), style.MUTED, "|1,−1⟩ → |2,+1⟩, σ⁺ and σ⁻"), "sigma": (style.DASHED, style.COLOR["master equation"], "|1,−1⟩ → |2,−1⟩, σ⁺ and σ⁺"),
             "linear": ("-", style.COLOR["master equation"], "|1,−1⟩ → |2,−1⟩, crossed linear")}
    point = dict(ls="none", marker="o", mfc="white", mec=style.COLOR["master equation"], ms=4.5, zorder=4)
    for name, (ls, color, label) in looks.items():
        n = next((k for k, x in enumerate(c[name]) if x > 1.0), len(c[name]) - 1) + 1          # the clock transition up to where a first-order background stops to hold
        ax.plot(c["detuning_GHz"][:n], c[name][:n], ls=ls, color=color, lw=style.DATA_PT, label=label)
    ax.plot([b["detuning_GHz"]], [b["background"]], **point)
    ax.axhline(b["red_transfer"], color=style.LIGHT, lw=style.FRAME_PT, zorder=0)
    ax.text(12.0, 1.25 * b["red_transfer"], "red peak after 10 ms", fontsize=style.TEXT_MIN_PT, ha="left", va="bottom")
    ax.set(xscale="log", yscale="log", xlim=(10.0, 3000.0), ylim=(1e-6, 1.0), xlabel="detuning Δ$_R$/2π below the D2 line (GHz)", ylabel="background per atom b")
    ax.legend(loc="lower left", fontsize=style.TEXT_MIN_PT, handlelength=1.8)
    D = [r["detuning_GHz"] for r in out["detunings"]]
    for name in ("sigma", "linear"):
        ls, color, label = looks[name]
        bx.plot(D, [abs(r[name]["light_shift_kHz"]) for r in out["detunings"]], ls=ls, color=color, lw=style.DATA_PT, label=label)
    bx.plot([b["detuning_GHz"]], [abs(b["light_shift_kHz"])], **point)
    tol = min(r["shift"]["kHz"] for r in out["reach"])
    bx.axhline(tol, color=style.LIGHT, lw=style.FRAME_PT, zorder=0)
    bx.text(2800.0, 1.12 * tol, "changes the reading by %.0f percent" % (100 * BIAS_LIMIT), fontsize=style.TEXT_MIN_PT, ha="right", va="bottom")
    bx.set(xscale="log", yscale="log", xlim=(30.0, 3000.0), ylim=(0.1, 3e3), xlabel="detuning Δ$_R$/2π below the D2 line (GHz)", ylabel="light shift of the transition (kHz)")
    bx.legend(loc="upper right", fontsize=style.TEXT_MIN_PT, handlelength=1.8)
    for q, letter in ((ax, "a"), (bx, "b")):
        style.panel(q, letter, x=-0.05, y=1.035)
    figures.save(fig, IMAGES, "thermometry_background", [RESULTS])


def draw_reach(out):
    """the reach of the measurement: the atoms per point that read <n> to PRECISION (a) against <n>, for the residuals RESIDUALS, (b) against the noise of the count of one
    shot, for the clouds of detection()"""
    from core import figures
    style.setup()
    fig, (ax, bx) = style.plt.subplots(1, 2, figsize=(style.WIDTH_CM["two"] * style.CM, 6.0 * style.CM), sharey=True)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.19, top=0.92, wspace=0.10)
    b, looks = out["budget"], ("-", style.DASHED, (0, (1, 1.5)))
    rows = out["reach_curve"]
    for eps, ls in zip(RESIDUALS, looks):
        label = "no atoms left in F = 2" if eps == 0 else "%s of the atoms left in F = 2" % ("10⁻⁴" if eps == 1e-4 else "10⁻³")
        ax.plot([r["nbar"] for r in rows], [r["eps_%g" % eps]["atoms_per_point"] for r in rows], ls=ls, color=style.COLOR["master equation"], lw=style.DATA_PT, label=label)
    for r in out["reach"][:2]:
        ax.plot([r["nbar"]], [r["eps_0.0001"]["atoms_per_point"]], ls="none", marker="o", mfc="white", mec=style.COLOR["master equation"], ms=4.5)
    ax.set(xscale="log", yscale="log", xlim=(0.01, 0.3), ylim=(3e2, 1e6), xlabel="⟨n⟩ of the cloud", ylabel="atoms per point")
    ax.legend(loc="upper right", fontsize=style.TEXT_MIN_PT, handlelength=1.8)
    sigma = np.linspace(0.0, 3.0, 61)
    names = {"prediction": "the cloud after 10 ms", "0.05": "a cloud at ⟨n⟩ = 0.05", "0.1": "a cloud at ⟨n⟩ = 0.1"}
    for r, ls in zip(out["reach"], looks):
        q = [reach_points(r["red_points"], r["blue_points"], b["background"] + RESIDUALS[1], x ** 2 / ATOMS_PER_SHOT) for x in sigma]
        bx.plot(sigma, [(k["sigma_unit"] / (PRECISION * k["nbar_R"])) ** 2 for k in q], ls=ls, color=style.COLOR["master equation"], lw=style.DATA_PT, label=names[r["label"]])
    bx.set(xlim=(0.0, 3.0), xlabel="noise of the count (atoms per shot)")
    bx.tick_params(labelleft=False)
    bx.legend(loc="upper left", fontsize=style.TEXT_MIN_PT, handlelength=1.8)
    for q, letter in ((ax, "a"), (bx, "b")):
        style.panel(q, letter, x=-0.05, y=1.035)
    figures.save(fig, IMAGES, "thermometry_reach", [RESULTS])


CLOUD_NAMES = {"no pump, near zero field": "no pump, low field", "no pump, high field": "no pump, high field", "pump laser, clock field": "pump laser",
               "second tone, clock field": "second EOM tone"}


def draw_clouds():
    """the reading of every final cloud of chapters 11 to 13 (images/thermometry_clouds.json): (a) <n> of all the atoms and of those in |1,-1>, and the reading, (b) the share of
    the atoms in |1,-1>, (c) the atoms per point that the reading needs"""
    from core import figures
    with open(CLOUDS, encoding="utf-8") as f:
        rows = json.load(f)["rows"]
    rows = [r for line in ("D2", "D1") for r in rows if r["line"] == line]
    style.setup()
    fig, axes = style.plt.subplots(1, 3, figsize=(style.WIDTH_CM["two"] * style.CM, 7.4 * style.CM), gridspec_kw=dict(width_ratios=[2.0, 1.0, 1.0]))
    fig.subplots_adjust(left=0.205, right=0.985, bottom=0.155, top=0.80, wspace=0.10)
    ax, bx, cx = axes
    y = [k + (0.5 if r["line"] == "D1" else 0.0) for k, r in enumerate(rows)]
    for k, (yi, r) in enumerate(zip(y, rows)):
        ax.plot([min(r["nbar"], r["nbar_1m1"], r["nbar_R"]), max(r["nbar"], r["nbar_1m1"], r["nbar_R"])], [yi, yi], color=style.LIGHT, lw=2.2, zorder=1)
        for key, marker, face, label in (("nbar", "o", style.INK, "all the atoms"), ("nbar_1m1", "s", "white", "the atoms in |1,−1⟩"), ("nbar_R", "D", style.COLOR["interference sublevel"], "read by the pulse")):
            ax.plot([r[key]], [yi], ls="none", marker=marker, mfc=face, mec=style.COLOR["interference sublevel"] if key == "nbar_R" else style.INK, ms=4.6, zorder=3, label=label if k == 0 else None)
        bx.barh([yi], [100 * r["share"]], height=0.55, fc=style.COLOR["control"], ec="none")
        inside = r["share"] > 0.3
        bx.text(100 * r["share"] + (-3 if inside else 3), yi, "%.0f" % (100 * r["share"]), ha="right" if inside else "left", va="center", fontsize=style.TEXT_MIN_PT, color="white" if inside else style.INK)
        cx.plot([300, r["atoms_per_point"]], [yi, yi], color=style.LIGHT, lw=2.2, zorder=1)
        cx.plot([r["atoms_per_point"]], [yi], ls="none", marker="o", mfc=style.INK, mec=style.INK, ms=4.2, zorder=3)
    figures.row_names(ax, y, ["%s, %s" % (r["line"], CLOUD_NAMES[r["name"]]) for r in rows])
    ax.set(xscale="log", xlim=(6e-3, 0.2), xlabel="⟨n⟩ after 10 ms")
    bx.set(xlim=(0, 100), xlabel="atoms in |1,−1⟩ (%)")
    cx.set(xscale="log", xlim=(300, 3e4), xlabel="atoms per point")
    for q, letter in zip(axes, "abc"):
        q.set(ylim=(max(y) + 0.6, -0.6), yticks=[])
        q.axhline(3.75, color=style.LIGHT, lw=style.FRAME_PT, zorder=0)
        style.panel(q, letter, y=1.02)
    fig.legend(*ax.get_legend_handles_labels(), loc="upper left", bbox_to_anchor=(0.195, 1.0), ncol=3, fontsize=style.TEXT_MIN_PT, handlelength=1.0, columnspacing=1.6)
    figures.save(fig, IMAGES, "thermometry_clouds", [CLOUDS])


def draw_budget(out):
    """the systematic effects in the reading of the cloud after 10 ms, as the relative change of <n>_R that each causes"""
    from core import figures
    with open(CLOUDS, encoding="utf-8") as f:
        q = json.load(f)
    moving, delayed = (max(abs(r[k] - 1) for r in q["rows"]) for k in ("moving_over_held", "delayed_over_now"))
    scan = [q["nbar_R"] for q in out["area_scan"]]
    tail = [abs(q["bias"]) for q in out["tail"]]
    field = min(r["shift"]["kHz"] for r in out["reach"]) / out["budget"]["field_kHz_per_mG"]
    rows = [("hot atoms off the axis", (min(tail[1:]), max(tail[1:]))), ("hotter sites off the axis", (tail[0], tail[0])), ("%.0f ms before the pulse" % (1e-3 * q["delay_us"]), (delayed, delayed)),
            ("axial field off by %.0f mG" % field, (BIAS_LIMIT, BIAS_LIMIT)),
            ("pulse area from %g to %g" % (AREA_SCAN[0], AREA_SCAN[-1]), ((max(scan) - min(scan)) / min(scan),) * 2), ("motion during the pulse", (moving, moving))]
    style.setup()
    fig, ax = style.figure("one", 5.4)
    fig.subplots_adjust(left=0.42, right=0.965, bottom=0.20, top=0.97)
    for y, (_, (lo, hi)) in enumerate(rows):
        color = style.COLOR["control"] if y < 2 else style.INK
        ax.plot([0.1, 100 * hi], [y, y], color=style.LIGHT, lw=0.8, ls=":", zorder=1)
        ax.plot([100 * lo, 100 * hi], [y, y], color=color, lw=1.4, zorder=2)
        ax.plot([100 * hi], [y], ls="none", marker="o" if y < 2 else "s", ms=5, mfc=color if y < 2 else "white", mec=color, zorder=3)
        ax.text(100 * hi * 1.3, y, "%.0f to %.0f" % (100 * lo, 100 * hi) if hi > 1.05 * lo else "%.1f" % (100 * hi), ha="left", va="center", fontsize=style.TEXT_MIN_PT, zorder=3)
    ax.axvline(100 * PRECISION, color=style.INK, lw=style.FRAME_PT, ls=style.DASHED, zorder=1)
    figures.row_names(ax, range(len(rows)), [r[0] for r in rows])
    ax.set(xscale="log", xlim=(0.1, 100.0), ylim=(len(rows) - 0.4, -0.6), xlabel="change of the reading (%)")
    ax.set_xticks([0.1, 1, 10, 100], ["0.1", "1", "10", "100"])
    figures.save(fig, IMAGES, "thermometry_budget", [RESULTS, CLOUDS])


def draw_setup():
    """the figure images/thermometry_setup.png of docs/THERMOMETRY.md: (a) the optics that the Raman pulse adds to those of the cooling, (b) the timing
    of one run. Neither is to scale"""
    from matplotlib.patches import Ellipse, FancyBboxPatch, Polygon, Rectangle
    from core import figures
    style.setup()
    fig = style.plt.figure(figsize=(style.WIDTH_CM["two"] * style.CM, 13.4 * style.CM))
    ax = fig.add_axes([0.0, 0.47, 1.0, 0.53])
    ax.set(xlim=(0, 17.8), ylim=(0, 7.1), xticks=[], yticks=[])
    ax.axis("off")
    raman, cooling, lattice, probe = "#882255", style.COLOR["control"], style.COLOR["lattice light"], style.COLOR["F = 2 repumper"]
    small = dict(fontsize=style.TEXT_MIN_PT, ha="center", va="center")

    def box(x, y, w, h, text):
        ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0,rounding_size=0.08", fc="white", ec=style.INK, lw=0.9, zorder=3))
        ax.text(x, y, text, zorder=4, **small)

    def path(points, color, ls="-", arrow=None):
        x, y = zip(*points)
        ax.plot(x, y, color=color, lw=1.3, ls=ls, zorder=2)
        if arrow is not None:
            (x0, y0), (x1, y1) = points[arrow], points[arrow + 1]
            xm, ym = 0.5 * (x0 + x1), 0.5 * (y0 + y1)
            n = float(np.hypot(x1 - x0, y1 - y0))
            u, v = (x1 - x0) / n * 0.16, (y1 - y0) / n * 0.16
            ax.add_patch(Polygon([(xm + u, ym + v), (xm - u - v, ym - v + u), (xm - u + v, ym - v - u)], fc=color, ec="none", zorder=3))
    Y = 2.6                                                              # the height of the fiber axis
    ax.add_patch(Rectangle((6.6, Y + 0.32), 4.6, 0.3, fc=style.LIGHT, ec="none"))
    ax.add_patch(Rectangle((6.6, Y - 0.62), 4.6, 0.3, fc=style.LIGHT, ec="none"))
    ax.text(8.9, Y - 0.95, "hollow-core fiber with the lattice", **small)
    for x, name in ((5.9, "L1"), (11.9, "L2")):
        ax.add_patch(Ellipse((x, Y), 0.22, 1.3, fc="#DCEBF5", ec=style.INK, lw=0.7, zorder=3))
        ax.text(x, Y + 0.9, name, **small)
    for x, side in ((4.7, -1), (13.1, 1)):                               # the dichroic mirrors of the lattice light
        ax.plot([x - 0.42, x + 0.42], [Y + 0.42 * side, Y - 0.42 * side], color=style.INK, lw=2.2, zorder=4)     # turns the lattice light into the fiber
        path([(x, 0.75), (x, Y - 0.07)], lattice, arrow=0)
        ax.text(x, 0.45, "1064 nm", **small)
    ax.text(4.7, Y + 0.82, "dichroic\nmirror", **small)
    ax.text(13.1, Y + 0.82, "dichroic\nmirror", **small)
    for x, name in ((2.75, "λ/2"), (3.45, "λ/4")):
        ax.add_patch(Rectangle((x - 0.08, Y - 0.55), 0.16, 1.1, fc="#DCEBF5", ec=style.INK, lw=0.7, zorder=3))
        ax.text(x, Y - 0.85, name, **small)
    path([(0.35, Y + 0.12), (13.9, Y + 0.12)], cooling, arrow=None)
    ax.text(0.95, Y + 0.45, "cooling light", **small)
    box(15.9, Y + 0.05, 1.9, 1.3, "AOM double\npass of the\ncooling light")
    path([(13.9, Y + 0.12), (14.95, Y + 0.12)], cooling)
    # the Raman light: one laser, beam 1 from the left behind the wave plates, beam 2 from the right
    top = 6.3
    box(8.9, top, 2.3, 0.75, "Raman laser\n%.2f nm" % raman_wavelength_nm())
    box(5.6, top, 1.7, 0.75, "AOM 1,\nswitch")
    box(11.75, top, 1.35, 0.75, "EOM\n6.8 GHz")
    box(13.45, top, 1.2, 0.75, "filter")
    box(15.2, top, 1.4, 0.75, "AOM 2,\nswitch")
    path([(7.75, top), (6.45, top)], raman, arrow=0)
    path([(4.75, top), (1.75, top), (1.75, Y - 0.12)], raman, arrow=1)
    path([(1.75, Y - 0.12), (8.7, Y - 0.12)], raman, arrow=None)
    path([(10.05, top), (11.05, top)], raman, arrow=0)
    path([(12.45, top), (12.85, top)], raman)
    path([(14.05, top), (14.5, top)], raman)
    path([(15.9, top), (16.75, top), (16.75, 4.3), (14.05, 4.3), (14.05, Y - 0.12)], raman, arrow=2)
    path([(14.05, Y - 0.12), (9.1, Y - 0.12)], raman, arrow=None)
    for x, side in ((1.75, -1), (14.05, 1)):                             # the beam splitters that add the Raman light
        ax.plot([x - 0.36, x + 0.36], [Y - 0.12 - 0.36 * side, Y - 0.12 + 0.36 * side], color=style.MUTED, lw=1.8, zorder=4)
    ax.text(1.75, Y - 0.85, "beam\nsplitter", **small)
    ax.text(14.25, Y - 0.95, "beam\nsplitter", **small)
    ax.text(3.2, 5.2, "beam 1, drives F = 1,\nlinear along an axis of the λ/4 plate", ha="left", va="center", fontsize=style.TEXT_MIN_PT)
    ax.text(13.75, 5.05, "beam 2, lower sideband,\ncrossed linear", ha="center", va="center", fontsize=style.TEXT_MIN_PT)
    path([(0.35, Y - 0.42), (0.35, 1.1), (2.0, 1.1)], probe)
    path([(0.35, Y - 0.12), (0.35, Y - 0.42)], probe)
    path([(1.75, Y - 0.12), (0.35, Y - 0.12)], probe, arrow=0)
    box(2.75, 1.1, 1.5, 0.75, "photodiode\nor camera")
    ax.text(0.35, 0.45, "detection light, from the right", ha="left", va="center", fontsize=style.TEXT_MIN_PT)
    style.panel(ax, "a", x=0.034, y=0.94)
    # (b) the timing
    bx = fig.add_axes([0.185, 0.075, 0.78, 0.35])
    rows = [("lattice, 1064 nm", lattice, [(0, 10)]), ("cooling tones", cooling, [(0.3, 3.0)]), ("optical pump", style.COLOR["dark-state pump"], [(0.3, 3.15)]),
            ("removal of F = 2", probe, [(3.5, 3.8)]), ("axial field", style.MUTED, None), ("Raman pulse", raman, None), ("detection of F = 2", probe, [(7.0, 7.7)]),
            ("detection of F = 1", probe, [(8.6, 9.3)])]
    n = len(rows)
    for k, (name, color, spans) in enumerate(rows):
        y = n - 1 - k
        bx.plot([0, 10], [y, y], color=style.LIGHT, lw=0.6, zorder=0)
        for a, b in spans or ():
            bx.add_patch(Rectangle((a, y), b - a, 0.62, fc=color, ec="none"))
        if name == "axial field":
            t = np.array([0, 4.0, 5.0, 8.0, 9.0, 10.0])
            bx.fill_between(t, y, y + np.array([0.08, 0.08, 0.62, 0.62, 0.62, 0.62]), color=color, lw=0)
        if name == "Raman pulse":
            t = np.linspace(5.6, 6.4, 81)
            u = (t - 5.6) / 0.8
            bx.fill_between(t, y, y + 0.62 * (0.42 - 0.5 * np.cos(2 * np.pi * u) + 0.08 * np.cos(4 * np.pi * u)), color=color, lw=0)
    note = dict(fontsize=style.TEXT_MIN_PT, va="center", ha="left")
    for y, x, text in ((n - 2, 3.3, "10 ms"), (n - 3, 3.4, "a little longer"), (n - 4, 4.0, "resonant, about 20 µs"), (n - 5, 5.2, "from the field of the cooling to a few gauss"),
                       (n - 6, 6.6, "%.0f µs, Blackman" % TAU_US)):
        bx.text(x, y + (0.31 if y != n - 5 else 0.9 - 0.59), text, color="white" if y == n - 5 else style.INK, **note)
    bx.text(7.35, n - 7 + 0.31, "", **note)
    bx.set(xlim=(0, 10), ylim=(-0.15, n - 0.2), xlabel="time within one run (not to scale)")
    for k, r in enumerate(rows):
        bx.text(-0.12, n - 1 - k + 0.31, r[0], fontsize=style.TEXT_MIN_PT, ha="right", va="center")
    bx.set(xticks=[], yticks=[])
    bx.spines["left"].set_visible(False)
    style.panel(bx, "b", x=-0.19, y=1.0)
    figures.save(fig, IMAGES, "thermometry_setup", [RESULTS])


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--draw", action="store_true")
    ap.add_argument("--detection", action="store_true")
    ap.add_argument("--clouds", action="store_true")
    args = ap.parse_args()
    if args.self_test:
        return self_test()
    if args.draw:
        draw()
        return 0
    if args.clouds:
        print(json.dumps(clouds(), indent=1))
        return 0
    if args.detection:
        with open(RESULTS, encoding="utf-8") as f:
            out = json.load(f)
        out["detection"] = detection(out["reach"], out["budget"]["background"])
        with open(RESULTS, "w", encoding="utf-8", newline="\n") as f:
            json.dump(out, f, indent=1)
            f.write("\n")
        print(json.dumps(out["detection"], indent=1))
        draw()                                                      # the figures record the digest of the results they are drawn from
        return 0
    out = run()
    print(json.dumps({k: v for k, v in out.items() if k not in ("table", "spectra")}, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
