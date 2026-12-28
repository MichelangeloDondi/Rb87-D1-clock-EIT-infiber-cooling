"""The Raman pulse that reads the axial motion inside the fiber (chapter 15): the spectrum of a cloud, the ratio of its sidebands, the transition and
its background, and what limits the reading of <n>.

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
atom stays at one radius during the pulse, which lasts a quarter of the shortest radial period. moving_pulse lets it move, and chapter 15 compares the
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
points included; detection() gives the atoms per point for the noises COUNT_NOISE. The atoms are counted by the light that they absorb on the
closed transition |2,+2> -> |3',+3>, along the fiber: one atom on the axis takes the share kappa = (3 lambda^2 / 2 pi) / (P / I(0)) of a weak
resonant probe, and when it scatters COUNT_PHOTONS photons of which the share COUNT_EFFICIENCY would be detected, the shot noise of the light
gives a count noise of 1 / sqrt(kappa x photons x efficiency) atoms (absorption_count()).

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
import json
import os
import numpy as np
from scipy.integrate import trapezoid
from scipy.optimize import brentq
from scipy.special import eval_genlaguerre, gammaln
from . import places

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TRAJECTORIES = os.path.join(places.folder(ROOT, "10_trajectories"), "results", "trajectories.json")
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
COUNT_PHOTONS, COUNT_EFFICIENCY = 500, 0.5   # the photons that each atom scatters while it is counted and the share of the light that is detected (absorption_count)
TARGET_NBAR = (0.05, 0.1)              # mean occupations of the reach table besides the prediction after 10 ms
TAIL_HOT = (0.5, 1.0, 2.0)              # the mean occupations of the hot part of the clouds with the ground population of chapter 10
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
    from . import constants as K
    I = K.I_NUCLEAR
    out = []
    for J, A, B, offset, gamma in ((0.5, K.LEVELS["5P1/2"]["A_MHz"], 0.0, 0.0, K.D1["gamma_MHz"]),
                                   (1.5, K.LEVELS["5P3/2"]["A_MHz"], K.LEVELS["5P3/2"]["B_MHz"], (K.D2["f_Hz"] - K.D1["f_Hz"]) * 1e-9,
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
    """the energy of the lower (F = 1) or upper (F = 2) ground level above the 5S1/2 centroid (GHz). As in core.structure, F is the label of the level, and F = 2 and F = 3 of 85Rb have the labels 1 and 2"""
    from . import constants as K
    I = K.I_NUCLEAR
    return (-(I + 1) if F == 1 else I) / (2 * I + 1) * K.GROUND_HFS_MHZ * 1e-3


def _dipole_value(F, m, J, Fp, mp, q):
    from sympy import Rational, sqrt
    from sympy.physics.wigner import clebsch_gordan, wigner_6j
    from . import constants as K
    if mp != m + q or abs(mp) > Fp:
        return 0.0
    half, Jp, I = Rational(1, 2), Rational(int(2 * J), 2), Rational(int(2 * K.I_NUCLEAR), 2)
    F = F + int(I - Rational(3, 2))                                # the level that the label F names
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
    from . import constants as K
    return (K.D2["f_Hz"] - K.D1["f_Hz"]) * 1e-9


def below_d1(below_d2_GHz):
    """the detuning below the line F = 1 -> 5P1/2 of beam 1 that lies below_d2_GHz below the line F = 1 -> 5P3/2, the convention of
    raman_rates (negative above it)"""
    return below_d2_GHz - fine_structure_GHz()


def raman_wavelength_nm(below_d2_GHz=RAMAN_DETUNING_GHZ):
    """the vacuum wavelength of beam 1 below_d2_GHz below the line F = 1 -> 5P3/2 (nm)"""
    from . import constants as K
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
    from . import constants as K, trap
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
    from . import trap
    r = raman_rates(detuning_GHz, transition)
    ratio = beam_ratio(r["s1"], r["s2"])                                  # Omega_1 / Omega_2
    peak_GHz = A / (0.42 * TAU_US * 1e-6) / (2 * np.pi) * 1e-9          # Omega_R / 2 pi at the peak of the Blackman envelope
    O2 = np.sqrt(peak_GHz / r["omega_R"] / ratio)
    O1 = ratio * O2
    shift = sum(O ** 2 * (r["shift_gp"][k] - r["shift_g"][k]) for k, O in enumerate((O1, O2)))
    common = sum(O ** 2 * r["shift_g"][k] for k, O in enumerate((O1, O2)))
    return dict(detuning_GHz=detuning_GHz, common_shift_kHz=float(common * 1e6), background=float(2 * np.sqrt(r["s1"] * r["s2"]) / r["omega_R"] * A),
                powers_uW=[float(trap.power_W(1e3 * O, 1.0) * 1e6) for O in (O1, O2)], light_shift_kHz=float(shift * 1e6))


# the cloud -----------------------------------------------------------------------------------------------------------------------------------
def sites():
    """the radii of the table of core.cloud, the bound levels of the local site at each (kHz above its ground level), the profile p(r) and
    the Lamb-Dicke parameter eta_R(r) of the Raman transition"""
    from . import cloud, trap
    radii, levels = cloud._axial_levels()
    p = np.array([float(trap.profile(r)) for r in radii])
    from . import constants as K
    eta = 2 * trap.lamb_dicke() * K.D1["wavelength_nm"] / raman_wavelength_nm() * p ** -0.25
    return radii, [np.asarray(E) for E, _ in levels], p, eta


def before(start="default"):
    """the weights of the radii and the populations of the bound levels at each, before the cooling: Eq. (2) of core.cloud, thermal at the
    axial temperature of the start"""
    from . import cloud, constants as K, parameters as par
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
    from . import trajectories as TR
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


def absorption_count(photons=COUNT_PHOTONS, efficiency=COUNT_EFFICIENCY):
    """the count of the atoms by the light that they absorb on |2,+2> -> |3',+3>: the share that one atom on the axis takes of a weak resonant probe,
    the noise of the count in atoms and the recoil energy that the photons add, 2 E_r for each, over the depth of the trap"""
    from scipy.special import j1, jn_zeros
    from . import constants as k, trap
    area = np.pi * (trap.core_radius_um() * 1e-6) ** 2 * j1(jn_zeros(0, 1)[0]) ** 2                # P / I(0) of the guided mode
    share = 3 * (k.D2["wavelength_nm"] * 1e-9) ** 2 / (2 * np.pi) / area
    return dict(share=float(share), noise=float((share * photons * efficiency) ** -0.5),
                heat=float(2 * photons * trap.recoil_kHz(k.D2["wavelength_nm"]) / (1e3 * trap.depth_MHz())))


def shots(row, background, noise, atoms_per_shot):
    """the shots per point that read <n> of a cloud of the reach table to PRECISION, for a noise of the count in atoms and a number of atoms per shot"""
    q = reach_points(row["red_points"], row["blue_points"], background + RESIDUALS[1], noise ** 2 / atoms_per_shot)
    return float((q["sigma_unit"] / (PRECISION * q["nbar_R"])) ** 2 / atoms_per_shot)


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


def joint_cloud(joint, sublevel="1,-1", smooth=False):
    """(W, pops) of the atoms of one ground sublevel from the joint record of core.ensemble, the population of every axial level in each ring of
    the distance from the axis: each ring stands at the radius of sites() nearest to its middle. With smooth the density and the populations pass
    smoothly from ring to ring, as a drawn spectrum needs: a few radii alone leave ripples on the flanks of its sidebands"""
    from . import ensemble
    radii, levels, _, _ = sites()
    if smooth:
        from scipy.interpolate import PchipInterpolator
        from . import cloud
        rings, step, cut = np.asarray(joint[sublevel], float), ensemble.RADII_UM[1] - ensemble.RADII_UM[0], cloud.cut_radius_um()
        full = rings.sum(axis=1) > 0
        middle, share = ensemble.RADII_UM[:len(rings)][full] + 0.5 * step, rings[full] / rings[full].sum(axis=1, keepdims=True)
        inside = radii < cut
        W = np.where(inside, PchipInterpolator(np.concatenate([[0.0], middle, [max(cut, middle[-1] + 0.1)]]), np.concatenate([[0.0], rings[full].sum(axis=1), [0.0]]))(np.minimum(radii, cut)), 0.0) * np.gradient(radii)
        pops = []
        for r, E in zip(radii, levels):
            p = np.array([np.interp(r, middle, share[:, n]) if n < share.shape[1] else 0.0 for n in range(len(E))])
            pops.append(p / p.sum())
        return W / W.sum(), pops
    W, pops = np.zeros(len(radii)), [thermal(0.0, len(E)) for E in levels]
    half = 0.5 * (ensemble.RADII_UM[1] - ensemble.RADII_UM[0])
    for r, ring in zip(ensemble.RADII_UM, np.asarray(joint[sublevel], float)):
        i = int(np.argmin(np.abs(radii - r - half)))
        kept = ring[:len(levels[i])]
        if kept.sum() > 0:
            W[i], pops[i] = ring.sum(), np.pad(kept / kept.sum(), (0, len(levels[i]) - len(kept)))
    return W / W.sum(), pops
