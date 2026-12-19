"""The three-level model of EIT cooling with a harmonic axial motion, the model of chapter 1. Its closed forms are those of core/dressed.py
(the theory).

The internal states are |g1> = |F=1, m=-1>, |g2> = |F=2, m=+1> and |e> = |F'=2, m'=0> of the D1 line, without Zeeman and Stark shifts. The probe
(Rabi frequency Omega_p, sigma+, traveling along -z) drives g1 -> e and the control (Omega_c, sigma-, along +z) drives g2 -> e. In the frame
rotating with the two fields, with energies in units of hbar,

    H = (Delta + delta) |g1><g1| + Delta |g2><g2| + omega_z a^dag a
        + (Omega_p / 2) (|e><g1| exp(-i eta x) + h.c.) + (Omega_c / 2) (|e><g2| exp(+i eta x) + h.c.),        x = a + a^dag,

where Delta is the detuning of the control from g2 -> e, delta the two-photon detuning (the detuning of the probe minus that of the control),
omega_z the axial trap frequency and eta the Lamb-Dicke parameter of one 795 nm photon along the axis. The excited state decays at Gamma into
g1 and g2 in the ratio of the squared dipoles of the two legs, 1/12 : 1/4, so b1 = 1/4 and b2 = 3/4; each emitted photon kicks the atom by
exp(-i eta u x), u = cos(theta) distributed as the sigma dipole pattern 3 (1 + u^2) / 8. The motion is the same oscillator in all three
states, kept to its levels below the lattice depth, and a kick above them is counted as loss (core/lindblad.py).

Units: angular frequencies in rad/us, times in us.
"""
from dataclasses import dataclass, asdict
import numpy as np
from scipy.optimize import brentq
from scipy.special import roots_legendre
from . import constants as k, trap, structure, oscillator as osc, lindblad as LB, parameters as par, dressed, motion as MO

TWO_PI = 2 * np.pi
GAMMA = TWO_PI * k.D1["gamma_MHz"]                              # natural linewidth of 5P1/2
OMEGA_Z = TWO_PI * trap.axial_frequency_kHz() * 1e-3            # axial trap frequency on the axis
ETA = trap.lamb_dicke()                                         # Lamb-Dicke parameter of one 795 nm photon along the axis
DEPTH_MHZ = trap.depth_MHz()
N_BOUND = trap.bound_levels()                                   # harmonic levels below the depth of the lattice
NBAR_START = trap.thermal_occupation(par.T_AXIAL_UK)
T_COOL_US = 1e3 * par.COOLING_TIME_MS
EMISSION_NODES = 8                                              # Gauss-Legendre nodes of the dipole pattern
N_STATIONARY = 20                                               # axial levels of the stationary state (converged by 12)
SHIFT_US = 1.0e3                                                # the Krylov shift: 1 ms, of the order of the slowest relaxation
_A = structure.absorption(0.0, 0.0)
_E, _G1, _G2 = structure.STATES.index((2, 0)), structure.STATES.index((1, -1)), structure.STATES.index((2, 1))
DIPOLE_PROBE = abs(_A[1][_E, _G1])                              # <e| d_+1 |g1> / <J||er||J'> = 1/sqrt(12)
DIPOLE_CONTROL = abs(_A[-1][_E, _G2])                           # <e| d_-1 |g2> / <J||er||J'> = 1/2
B1 = DIPOLE_PROBE ** 2 / (DIPOLE_PROBE ** 2 + DIPOLE_CONTROL ** 2)


@dataclass(frozen=True)
class Settings:
    """Delta/2pi in MHz; placement p = Omega^2 / (4 omega_z (Delta + omega_z)) with Omega^2 = Omega_c^2 + Omega_p^2, so p = 1 is the closed-form
    cooling condition; ratio r = Omega_p / Omega_c; delta/2pi in kHz. The four are free and set the detunings and the two powers"""
    Delta_MHz: float
    placement: float = 1.0
    ratio: float = 0.02
    delta_kHz: float = 0.0

    @property
    def Delta(self):
        return TWO_PI * self.Delta_MHz

    @property
    def delta(self):
        return TWO_PI * self.delta_kHz * 1e-3

    @property
    def Omega(self):
        return np.sqrt(4 * OMEGA_Z * (self.Delta + OMEGA_Z) * self.placement)

    @property
    def Omega_c(self):
        return self.Omega / np.sqrt(1 + self.ratio ** 2)

    @property
    def Omega_p(self):
        return self.ratio * self.Omega_c

    def powers_uW(self):
        """the powers of the control and of the probe in the LP01 mode that give these Rabi frequencies on the axis, uW"""
        return (trap.power_W(self.Omega_c / TWO_PI, DIPOLE_CONTROL) * 1e6, trap.power_W(self.Omega_p / TWO_PI, DIPOLE_PROBE) * 1e6)

    @property
    def delta_eff_kHz(self):
        """the two-photon detuning between the clock states, the same as delta in a model without light shifts of the clock states"""
        return self.delta_kHz

    def as_dict(self):
        d = asdict(self)
        P_c, P_p = self.powers_uW()
        d.update(Omega_c_MHz=self.Omega_c / TWO_PI, Omega_p_MHz=self.Omega_p / TWO_PI, P_control_uW=P_c, P_probe_uW=P_p)
        return d


def placement_for(Delta_MHz, delta_kHz, epsilon_kHz):
    """the placement at which the narrow resonance lies epsilon above the red sideband of the carrier, delta_+ = omega_z + delta + epsilon,
    from delta_+ = (sqrt(Delta^2 + Omega^2) - Delta) / 2, that is Omega^2 = 4 delta_+ (delta_+ + Delta)"""
    D = TWO_PI * Delta_MHz
    dp = OMEGA_Z + TWO_PI * (delta_kHz + epsilon_kHz) * 1e-3
    return 4 * dp * (dp + D) / (4 * OMEGA_Z * (OMEGA_Z + D))


def epsilon_for(Delta_MHz, delta_kHz, p):
    """the inverse of placement_for"""
    D = TWO_PI * Delta_MHz
    Om2 = 4 * OMEGA_Z * (OMEGA_Z + D) * p
    return (0.5 * (np.sqrt(D ** 2 + Om2) - D) - OMEGA_Z) / TWO_PI * 1e3 - delta_kHz


def narrow_resonance(s):
    """the light shift delta_+ of the narrow dressed state above the dark state and its width gamma_+, Eqs. (T.10) and (T.11), both over 2 pi
    in kHz"""
    return (dressed.narrow_shift(s.Delta, s.Omega) / TWO_PI * 1e3, dressed.dressed_widths(s.Delta, s.Omega, GAMMA)[0] / TWO_PI * 1e3)


def closed_form(s, eta=ETA):
    """the cooling and heating rates A_-, A_+ (1/s) of Eq. (T.22), with the effective Lamb-Dicke parameter 2 eta of the counter-propagating
    fields, the relaxation rate W = A_- - A_+ and the stationary occupation A_+ / W"""
    Am, Ap, W, n = dressed.rates(s.Delta, s.Omega_c, s.Omega_p, OMEGA_Z, GAMMA, 2 * eta)
    return dict(A_minus=Am * 1e6, A_plus=Ap * 1e6, W=W * 1e6, n_ss=n)


def emission_kernel(N, eta, nodes=EMISSION_NODES, motion=MO.HARMONIC):
    """the recoil of one spontaneous photon as (weight, exp(-i eta u x)) over the sigma dipole pattern 3 (1 + u^2) / 8, in the eigenbasis
    of the axial motion"""
    u, w = roots_legendre(nodes)
    w = w * 3 / 8 * (1 + u ** 2)
    return [(wi, motion.recoil(N, -eta * ui)) for ui, wi in zip(u, w)]


def start(N=N_BOUND, nbar=NBAR_START, internal=(1.0, 0.0)):
    """the thermal axial state on the kept levels, with the internal populations (g1, g2)"""
    rho = np.zeros((3 * N, 3 * N), complex)
    p = osc.thermal(N, nbar)
    rho[:N, :N] = internal[0] * np.diag(p)
    rho[N:2 * N, N:2 * N] = internal[1] * np.diag(p)
    return rho


def occupation(rho, N):
    """<n> of the atoms still trapped: Tr(n rho) / Tr(rho)"""
    return float(np.real(np.diag(rho) @ np.tile(np.arange(N), 3) / np.trace(rho)))


def motional_populations(rho, N):
    return np.real(np.diag(rho).reshape(3, N).sum(axis=0) / np.trace(rho))


class Model:
    """the three-level model at the settings of a core.threelevel.Settings, with the axial motion of core.motion (the harmonic oscillator by
    default, as in chapter 1)"""

    def __init__(self, motion=MO.HARMONIC):
        self.motion = motion

    def build(self, s, N=N_BOUND, eta=ETA, nodes=EMISSION_NODES, probe_direction=-1):
        """the generator of the master equation at the settings s, with N axial levels; the probe travels along -z, against the control,
        unless probe_direction is +1"""
        I3, IN = np.eye(3), np.eye(N)
        P = lambda i, j: np.outer(I3[i], I3[j])
        H = (np.kron(P(0, 0), (s.Delta + s.delta) * IN) + np.kron(P(1, 1), s.Delta * IN)
             + np.kron(I3, np.diag(self.motion.energies(N)))).astype(complex)
        probe = np.kron(P(2, 0), s.Omega_p / 2 * self.motion.recoil(N, probe_direction * eta))
        control = np.kron(P(2, 1), s.Omega_c / 2 * self.motion.recoil(N, eta))
        H = H + probe + probe.conj().T + control + control.conj().T
        K = GAMMA * np.kron(P(2, 2), IN)
        channels = [([np.sqrt(GAMMA * B1) * P(0, 2), np.sqrt(GAMMA * (1 - B1)) * P(1, 2)], emission_kernel(N, eta, nodes, self.motion))]
        return LB.Lindblad(H, K, channels, (3, N))

    def stationary(self, s, N=N_STATIONARY, eta=ETA, direct=True, **kw):
        """<n> in the (quasi-)stationary state and the loss rate (1/s): by a direct solve (default), or from the Krylov space at the shift 1 ms"""
        L = self.build(s, N, eta, **kw)
        rho = L.stationary_direct(start(N)) if direct else L.stationary(start(N), SHIFT_US)
        return occupation(rho, N), L.loss_rate * 1e6

    def after(self, s, t_us=T_COOL_US, N=N_BOUND, eta=ETA, internal=(1.0, 0.0), m=LB.KRYLOV_DIM, nbar=NBAR_START, **kw):
        """<n> after the time t from a thermal start of mean occupation nbar, and the fraction of atoms lost"""
        L = self.build(s, N, eta, **kw)
        rho = L.evolve(start(N, nbar, internal), [t_us], gamma=0.1 * t_us, m=m)[0]
        return occupation(rho, N), 1 - float(np.real(np.trace(rho)))

    def curve(self, s, times_us, N=N_BOUND, nbar=NBAR_START):
        """<n>(t) at the given times, one Krylov space per decade"""
        L = self.build(s, N)
        return [occupation(st, N) for st in L.evolve_many(start(N, nbar), times_us, per_decade=1, m=40, tol=1e-5)]

    def populations(self, s, times_us, N=N_BOUND, nbar=NBAR_START):
        """the populations P_n of the axial levels at the given times (t = 0 included), normalized to the atoms still trapped"""
        L = self.build(s, N)
        later = [t for t in times_us if t > 0]
        out = [motional_populations(st, N) for st in L.evolve_many(start(N, nbar), later, per_decade=1, m=40, tol=1e-5)]
        return [motional_populations(start(N, nbar), N).tolist()] * (len(times_us) - len(later)) + [p.tolist() for p in out]

    def relaxation_rates(self, s, N=N_STATIONARY, eta=ETA, count=3):
        """the slowest relaxation rates of the populations (1/s): the real eigenvalues of L closest to zero after the stationary one (complex
        eigenvalues near +-i omega_z belong to coherences between motional levels). In the rate equation they are W, 2W, 3W"""
        lam = self.build(s, N, eta).slow_eigenvalues(12, sigma=closed_form(s, eta)["W"] * 1e-6)
        lam = lam[np.abs(lam.imag) < 0.25 * OMEGA_Z]
        lam = lam[np.argsort(np.abs(lam))]
        return [float(-x.real) * 1e6 for x in lam[1:1 + count]]

    def describe(self, s):
        """the settings, the Rabi frequencies and powers, and the narrow resonance"""
        d = s.as_dict()
        d["epsilon_kHz"] = epsilon_for(s.Delta_MHz, s.delta_kHz, s.placement)
        d["narrow_shift_kHz"], d["narrow_width_kHz"] = narrow_resonance(s)
        return d


def radial_tolerance(s):
    """the distance from the axis (um) beyond which the narrow resonance lies further from the red sideband than half its width. Off the axis
    the Rabi frequencies scale with the square root of the 795 nm intensity and omega_z with that of the lattice intensity; both beams have
    the LP01 profile p(r), so that the resonance lies at delta_+(r) - delta - omega_z sqrt(p(r)) from the red sideband, with the width
    gamma_+(r)"""
    def excess(r):
        p = float(trap.profile(r))
        Omega = s.Omega * np.sqrt(p)
        offset = dressed.narrow_shift(s.Delta, Omega) - s.delta - OMEGA_Z * np.sqrt(p)
        return abs(offset) - 0.5 * dressed.dressed_widths(s.Delta, Omega, GAMMA)[0]
    return brentq(excess, 0.0, 0.5 * trap.core_radius_um())


class LambdaProblem:
    """the three-level model with the axial motion of the lattice site (chapter 2), searched in the coordinates log10 Delta, log10 r,
    epsilon (kHz) and delta (kHz), for core.manifold; epsilon is the offset of the narrow resonance from the red sideband of the harmonic
    oscillator, delta_+ = omega_z + delta + epsilon"""
    names = ["log10 Delta/2pi (MHz)", "log10 r", "epsilon/2pi (kHz)", "delta/2pi (kHz)"]
    steps = [0.04, 0.06, 2.0, 4.0]
    tolerances = [0.002, 0.003, 0.1, 0.2]
    lower = [np.log10(20.0), -3.0, -100.0, -300.0]
    upper = [np.log10(3000.0), -0.3, 100.0, 300.0]

    def __init__(self, motion=MO.LATTICE):
        self.motion = motion
        self.model = Model(motion)
        self.N = motion.bound

    def clip(self, x):
        return np.clip(x, self.lower, self.upper)

    def settings(self, x):
        D, dk = 10 ** x[0], x[3]
        return Settings(D, placement_for(D, dk, x[2]), 10 ** x[1], dk)

    def with_power(self, x, percent):
        s = self.settings(x)
        y = np.array(x, float)
        y[2] = epsilon_for(s.Delta_MHz, s.delta_kHz, s.placement * (1 + percent / 100))
        return y

    def with_delta(self, x, change_kHz):
        y = np.array(x, float)
        y[3] += change_kHz
        return y

    def build(self, s, N=None, nodes=None):
        return self.model.build(s, N or self.N, nodes=nodes or EMISSION_NODES)

    def initial(self, L, start):
        """the thermal distribution over the kept levels at the axial temperature of the start, in |g1>"""
        rho = np.zeros((3 * L.N, 3 * L.N), complex)
        rho[:L.N, :L.N] = np.diag(MO.thermal(self.motion, L.N, par.STARTS[start][1]))
        return rho

    def describe_model(self):
        return dict(model="three-level", motion=self.motion.name, N=self.N)

    def describe(self, s):
        return self.model.describe(s)
