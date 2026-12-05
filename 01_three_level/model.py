"""The three-level model of EIT cooling with a harmonic axial motion, and the closed forms of the cooling rates.

The internal states are |g1> = |F=1, m=-1>, |g2> = |F=2, m=+1> and |e> = |F'=2, m'=0> of the D1 line. The probe (Rabi frequency Omega_p,
sigma+, traveling -z) drives g1 -> e and the control (Omega_c, sigma-, traveling +z) drives g2 -> e. In the frame rotating with the two
fields, with energies in units of hbar,

    H = (Delta + delta) |g1><g1| + Delta |g2><g2| + omega_z a^dag a
        + (Omega_p / 2) (|e><g1| exp(-i eta x) + h.c.) + (Omega_c / 2) (|e><g2| exp(+i eta x) + h.c.),        x = a + a^dag,

where Delta is the detuning of the control from g2 -> e, delta the two-photon detuning (the probe's detuning minus the control's), omega_z the axial
trap frequency and eta the Lamb-Dicke parameter of one 795 nm photon. In this chapter the internal levels carry neither Zeeman nor Stark
shifts, which enter in chapter 4: the detunings are measured from the transitions without field and trap light, and the dipoles of the two
legs are those of core/structure.py at zero field. The trap light enters only through the axial motion. The excited state decays at Gamma into
g1 and g2 in the ratio of the squared dipoles of the two legs, 1/12 : 1/4, so b1 = 1/4 and b2 = 3/4, and each emitted photon kicks the atom by
exp(-i eta u x), with
u = cos(theta) distributed as the sigma dipole pattern 3 (1 + u^2) / 8. The motion is the same oscillator in all three states. It is kept to its
bound levels, those whose energy lies below the depth of the lattice, and a kick above them is counted as loss (core/lindblad.py).

Units: angular frequencies in rad/us, times in us.
"""
import os
import sys
from dataclasses import dataclass, asdict
import numpy as np
from scipy.special import roots_legendre

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core import constants as k, trap, structure, oscillator as osc, lindblad as LB    # noqa: E402

TWO_PI = 2 * np.pi
GAMMA = TWO_PI * k.D1["gamma_MHz"]                              # natural linewidth of 5P1/2
OMEGA_Z = TWO_PI * trap.axial_frequency_kHz() * 1e-3            # axial trap frequency on the axis, 500 mW per beam
ETA = trap.lamb_dicke()                                         # Lamb-Dicke parameter of one 795 nm photon along the axis
DEPTH_MHZ = trap.depth_MHz()
N_BOUND = trap.bound_levels()                                   # harmonic levels below the depth of the lattice
T_AXIAL_UK = 30.0
NBAR_START = trap.thermal_occupation(T_AXIAL_UK)
T_COOL_US = 1.0e4                                               # 10 ms
EMISSION_NODES = 8                                              # Gauss-Legendre nodes of the dipole pattern
FIELD_G, STARK_MHZ = 0.0, 0.0                                   # the internal levels: no field and no trap light in this chapter
_A = structure.absorption(FIELD_G, STARK_MHZ)
_E, _G1, _G2 = structure.STATES.index((2, 0)), structure.STATES.index((1, -1)), structure.STATES.index((2, 1))
DIPOLE_PROBE = abs(_A[1][_E, _G1])                              # <e| d_+1 |g1> / <J||er||J'>
DIPOLE_CONTROL = abs(_A[-1][_E, _G2])                           # <e| d_-1 |g2> / <J||er||J'>
B1 = DIPOLE_PROBE ** 2 / (DIPOLE_PROBE ** 2 + DIPOLE_CONTROL ** 2)
SHIFT_US = 1.0e3                                                # the Krylov shift: 1 ms, of the order of the slowest relaxation
N_STATIONARY = 20                                               # axial levels of the stationary state (converged by 12, VALIDATION.md)


@dataclass(frozen=True)
class Settings:
    """Delta/2pi in MHz; placement p = Omega^2 / (4 omega_z (Delta + omega_z)) with Omega^2 = Omega_c^2 + Omega_p^2, so p = 1 is the closed-form
    cooling condition; ratio r = Omega_p / Omega_c; delta/2pi in kHz"""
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
        """the power of the control and of the probe in the LP01 mode that gives these Rabi frequencies on the axis, uW"""
        return (trap.power_W(self.Omega_c / TWO_PI, DIPOLE_CONTROL) * 1e6, trap.power_W(self.Omega_p / TWO_PI, DIPOLE_PROBE) * 1e6)

    def as_dict(self):
        d = asdict(self)
        P_c, P_p = self.powers_uW()
        d.update(Omega_c_MHz=self.Omega_c / TWO_PI, Omega_p_MHz=self.Omega_p / TWO_PI, P_control_uW=P_c, P_probe_uW=P_p)
        return d


def emission_kernel(N, eta, nodes=EMISSION_NODES):
    """the recoil of one spontaneous photon as (weight, exp(-i eta u x)) over the sigma dipole pattern 3 (1 + u^2) / 8"""
    u, w = roots_legendre(nodes)
    w = w * 3 / 8 * (1 + u ** 2)
    return [(wi, osc.recoil(N, -eta * ui)) for ui, wi in zip(u, w)]


def build(s, N=N_BOUND, eta=ETA, nodes=EMISSION_NODES, b1=B1):
    """the generator of the master equation at the settings s"""
    I3, IN = np.eye(3), np.eye(N)
    P = lambda i, j: np.outer(I3[i], I3[j])
    H = np.kron(P(0, 0), (s.Delta + s.delta) * IN) + np.kron(P(1, 1), s.Delta * IN) + np.kron(I3, OMEGA_Z * osc.number(N))
    probe = np.kron(P(2, 0), s.Omega_p / 2 * osc.recoil(N, -eta))
    control = np.kron(P(2, 1), s.Omega_c / 2 * osc.recoil(N, eta))
    H = H + probe + probe.conj().T + control + control.conj().T
    K = GAMMA * np.kron(P(2, 2), IN)
    channels = [([np.sqrt(GAMMA * b1) * P(0, 2), np.sqrt(GAMMA * (1 - b1)) * P(1, 2)], emission_kernel(N, eta, nodes))]
    return LB.Lindblad(H, K, channels, (3, N))


def start(N=N_BOUND, nbar=NBAR_START, internal=(1.0, 0.0)):
    """the thermal axial state at 30 uK on the bound levels, with the internal populations (g1, g2)"""
    rho = np.zeros((3 * N, 3 * N), complex)
    p = osc.thermal(N, nbar)
    rho[:N, :N] = internal[0] * np.diag(p)
    rho[N:2 * N, N:2 * N] = internal[1] * np.diag(p)
    return rho


def occupation(rho, N):
    """<n> of the atoms still trapped: Tr(n rho) / Tr(rho)"""
    n = np.tile(np.arange(N), 3)
    return float(np.real(np.diag(rho) @ n / np.trace(rho)))


def motional_populations(rho, N):
    return np.real(np.diag(rho).reshape(3, N).sum(axis=0) / np.trace(rho))


def stationary(s, N=N_STATIONARY, eta=ETA, direct=True, **kw):
    """<n> in the (quasi-)stationary state and the loss rate (1/s): by a direct solve (default), or from the Krylov space at the shift 1 ms"""
    L = build(s, N, eta, **kw)
    rho = L.stationary_direct(start(N)) if direct else L.stationary(start(N), SHIFT_US)
    return occupation(rho, N), L.loss_rate * 1e6


def after(s, t_us=T_COOL_US, N=N_BOUND, eta=ETA, internal=(1.0, 0.0), m=LB.KRYLOV_DIM, **kw):
    """<n> after the time t, and the fraction of atoms lost"""
    L = build(s, N, eta, **kw)
    rho = L.evolve(start(N, internal=internal), [t_us], gamma=0.1 * t_us, m=m)[0]
    return occupation(rho, N), 1 - float(np.real(np.trace(rho)))


def relaxation_rates(s, N=N_STATIONARY, eta=ETA, count=3):
    """the slowest relaxation rates of the populations in the master equation (1/s): the real eigenvalues of L closest to zero after the
    stationary one (complex eigenvalues near +-i omega_z belong to coherences between motional levels). In the rate equation they are W, 2W, 3W"""
    lam = build(s, N, eta).slow_eigenvalues(12, sigma=closed_form(s, eta)["W"] * 1e-6)
    lam = lam[np.abs(lam.imag) < 0.25 * OMEGA_Z]
    lam = lam[np.argsort(np.abs(lam))]
    return [float(-x.real) * 1e6 for x in lam[1:1 + count]]


def relaxation_rate(s, N=N_STATIONARY, eta=ETA):
    return relaxation_rates(s, N, eta, 1)[0]


def closed_form(s, eta=ETA):
    """the cooling and heating rates A-, A+ (1/s) of an atom at rest in the dark state at two-photon resonance, in the Lamb-Dicke limit, to
    lowest order in the coupling of the motion (appendix A):
        A-/+ = V^2 Gamma / ((Delta +/- omega_z -/+ Omega^2 / (4 omega_z))^2 + Gamma^2 / 4),   V^2 = (2 eta)^2 Omega_p^2 Omega_c^2 / (4 Omega^2),
    the relaxation rate W = A- - A+ and the stationary occupation A+ / W"""
    V2 = (2 * eta) ** 2 * s.Omega_p ** 2 * s.Omega_c ** 2 / (4 * s.Omega ** 2)
    x = s.Omega ** 2 / (4 * OMEGA_Z)
    Am = V2 * GAMMA / ((s.Delta + OMEGA_Z - x) ** 2 + GAMMA ** 2 / 4) * 1e6
    Ap = V2 * GAMMA / ((s.Delta - OMEGA_Z + x) ** 2 + GAMMA ** 2 / 4) * 1e6
    return dict(A_minus=Am, A_plus=Ap, W=Am - Ap, n_ss=Ap / (Am - Ap))


def closed_form_occupation(s, t_us, nbar0=NBAR_START, eta=ETA):
    """the rate equation d<n>/dt = -W <n> + A+ with the closed-form rates, from nbar0"""
    c = closed_form(s, eta)
    return c["n_ss"] + (nbar0 - c["n_ss"]) * np.exp(-c["W"] * np.asarray(t_us) * 1e-6)


def narrow_resonance(s):
    """the light shift delta_+ = (sqrt(Delta^2 + Omega^2) - Delta) / 2 of the narrow dressed state above the dark state, and its width
    gamma_+ = Gamma (sin theta)^2 with tan(2 theta) = Omega / Delta, both over 2 pi in kHz"""
    shift = 0.5 * (np.sqrt(s.Delta ** 2 + s.Omega ** 2) - s.Delta)
    width = GAMMA * 0.5 * (1 - s.Delta / np.sqrt(s.Delta ** 2 + s.Omega ** 2))
    return shift / TWO_PI * 1e3, width / TWO_PI * 1e3
