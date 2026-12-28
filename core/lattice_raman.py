"""Raman pulses with the light of the lattice, and a microwave that takes their place (chapter 45).

One lattice beam and a second beam with the crossed linear polarization, a line of which stands near the ground splitting from the lattice, drive transitions between the two ground hyperfine levels. Far from the D lines only the
vector part of the light shift joins these levels. It acts as a magnetic field along the beams and beats at the difference of the two frequencies. For the light shifts U_1 and U_2 of the two beams the Rabi frequency is

    Omega_R = 2 kappa sqrt(U_1 U_2) <F' m|2 S_z|F m>,                                                                       (1)

with kappa the ratio of the vector to the scalar part for g_F m_F = 1. An atom of the lattice sits where both lattice beams are in phase. The second beam makes a pair with each of them, so that the coupling is
Omega_R [1 + exp(2 i k z)]: twice Omega_R on the carrier, and 2 k z_0 sqrt(n) Omega_R on the first sideband.

A microwave has no momentum to give. It changes the axial level when the sites of its two sublevels stand apart. With an angle a between the linear polarizations of the two lattice beams the light has a circular part between the
maxima of its intensity, and the site of |F, m> moves by

    dz = kappa g_F m_F tan(a) / 2 k,                                                                                       (2)

at every distance from the axis alike."""
from dataclasses import dataclass
from functools import lru_cache

import numpy as np
import scipy.linalg as sla

import config
from . import constants as C, ground_shift, motion as MO, polarizability, raman_cooling as RC, structure, trap

ELEMENTS = {(1, -1): np.sqrt(3) / 2, (1, 0): 1.0, (1, 1): np.sqrt(3) / 2}          # <2, m|2 S_z|1, m>
MICROWAVE_MOMENTS = 1.5                                            # the difference of g_F m_F between |1,-1> and |2,-2>


@lru_cache(maxsize=None)
def kappa(wavelength_nm=None):
    """the ratio of the vector to the scalar part of the light shift of 5S1/2 in circular light, for g_F m_F = 1. The vector part comes from the D lines (core.structure.circular_field_G, over their own scalar part), and the scalar
    part is that of every line (core.polarizability)"""
    wavelength_nm = float(wavelength_nm or config.TRAP_WAVELENGTH_NM)
    lines = abs(structure.circular_field_G(1.0, wavelength_nm)) * C.LEVELS["5S1/2"]["g_J"] * C.MU_B_MHZ_PER_G / 2
    return float(lines * ground_shift._lines(C.C / (wavelength_nm * 1e-9)) / polarizability.at(wavelength_nm).S)


def rabi_kHz(P_mW, sublevel=(1, -1), wavelength_nm=None):
    """the Rabi frequency on the axis between one lattice beam and the second beam, for its power in the resonant line"""
    single = trap.depth_MHz() / 4                                  # the light shift by one lattice beam, a quarter of the depth of the standing wave
    return float(2e3 * kappa(wavelength_nm) * ELEMENTS[sublevel] * single * np.sqrt(1e-3 * P_mW / config.TRAP_POWER_W))


def moved_kHz(circular):
    """how far the circular part of the lattice light moves the line |1,-1> -> |2,-1> of an atom on the axis"""
    return float(1e3 * kappa() * circular * trap.depth_MHz())


def lamb_dicke(p=1.0):
    """k z_0 of the lattice light at the distance from the axis where the depth is p times that on the axis"""
    return trap.lamb_dicke(config.TRAP_POWER_W) * C.D1["wavelength_nm"] / config.TRAP_WAVELENGTH_NM * max(p, 1e-6) ** -0.25


def displacement_nm(angle_deg, moments=MICROWAVE_MOMENTS):
    """how far apart the sites of two sublevels stand whose g_F m_F differ by moments"""
    return float(kappa() * moments * np.tan(np.radians(angle_deg)) * config.TRAP_WAVELENGTH_NM / (4 * np.pi))


_plain = RC._motion.__wrapped__


def _padded(M, n, levels):
    return np.pad(M, ((0, levels - n), (0, levels - n))).astype(complex)


def light(p, levels):
    """core.raman_cooling._motion with the coupling of the second beam, the sum over its pairs with both lattice beams"""
    d = dict(_plain(p, levels))
    m, n = MO.Lattice(config.TRAP_POWER_W * p), d["n"]
    d["raman"] = _padded(m.recoil(n, 2 * lamb_dicke(p)) + np.eye(n), n, levels)
    return d


def ellipse(ratio, index, turned_deg=0.0):
    """a lattice beam that passes a phase modulator of this index and then a wave plate, which makes an ellipse with this ratio of its axes. The part of its light along the long axis has the power of the other lattice beam, which is
    linear, and turned_deg is the angle between the polarization of that beam and the long axis: (the circular part of the lattice light at the atom, the amplitude of the crossed part of the modulated beam, the phase between its two
    parts in degrees, the depth of the interference of the two beams over that without modulation and angle)"""
    from scipy.special import jv
    t, left = np.radians(turned_deg), float(jv(0, index))
    along, cross = np.cos(t) - 1j * ratio * np.sin(t), np.sin(t) + 1j * ratio * np.cos(t)
    phase = np.angle(cross) - np.angle(along)
    return float(0.5 * (ratio + left * abs(cross) * np.sin(phase))), float(abs(cross)), float(np.degrees(phase)), float(left * abs(along))


def arm(p, levels, phase_deg=90.0, carrier=0.0, depth=1.0):
    """core.raman_cooling._motion with the coupling of a modulator that a whole lattice beam passes. phase_deg is the phase between the crossed part of its light and the part along the polarization of the other beam, 90 degrees for
    the ellipse(). Both first sidebands of the crossed part are resonant. Their pairs with the other beam add to 2 cos(2 k z + phase) in the units of light(), and the pairs of the modulated beam with itself cancel. carrier is what an
    amplitude modulation adds, in the same units. depth is that of the interference of the two beams, which the modulation lowers, so that the axial levels are those of a weaker lattice"""
    d = dict(_plain(p * depth, levels))
    m, n, f = MO.Lattice(config.TRAP_POWER_W * p * depth), d["n"], np.exp(1j * np.radians(phase_deg))
    M = m.recoil(n, 2 * lamb_dicke(p * depth))
    d["raman"] = _padded(f * M + np.conj(f) * M.conj().T + carrier * np.eye(n), n, levels)
    return d


def microwave(p, levels, angle_deg=45.0):
    """core.raman_cooling._motion with the coupling of a microwave between two sites that stand apart. The propagator multiplies by p, the profile of light, which a microwave does not have"""
    d = dict(_plain(p, levels))
    n = d["n"]
    up = np.diag(np.sqrt(np.arange(1, n + 12)), -1)
    shift = kappa() * MICROWAVE_MOMENTS * np.tan(np.radians(angle_deg)) / (4 * lamb_dicke(p))          # dz / 2 z_0
    d["raman"] = _padded(sla.expm(shift * (up - up.T))[:n, :n] / max(p, 1e-6), n, levels)
    return d


def use(motion, **settings):
    """the clouds of this process take their pulses from light() or from microwave()"""
    RC._motion = lru_cache(maxsize=512)(lambda p, levels: motion(p, levels, **settings))


@dataclass(frozen=True)
class Sweep(RC.Pulse):
    """a pulse whose strength is constant but for its edges, each a share edge of its length and half of a Blackman pulse. Its frequency goes from delta_kHz to end_kHz below the carrier"""
    edge: float = 0.1

    def steps(self):
        n = RC.PARTS * int(round(RC.clocked(self.duration_us) / RC.STEP_US))
        t = (np.arange(n) + 0.5) / n
        s = 0.5 * np.clip(np.minimum(t, 1 - t) / self.edge, 0, 1)
        w = 0.42 - 0.5 * np.cos(2 * np.pi * s) + 0.08 * np.cos(4 * np.pi * s)
        end = self.delta_kHz if self.end_kHz is None else self.end_kHz
        q = [(2e-3 * np.pi * self.rabi_kHz * u, 2e-3 * np.pi * (self.delta_kHz + (end - self.delta_kHz) * v)) for u, v in zip(w, t)]
        return [q[i:i + RC.PARTS] for i in range(0, n, RC.PARTS)]


def heated_by_beat(apart_MHz, P_mW, wrong_dB=10.0, time_us=1e4, levels=60, waves=45, phases=4, ends=24):
    """<n> of an atom on the axis that starts in the ground level, after time_us in the pattern that a second beam of P_mW forms with the lattice beam from above. The part of the second beam with the polarization of the lattice, wrong_dB
    below its power, makes the potential -U_m cos(2 k z - 2 pi apart t) with U_m = 2 sqrt(U_1 U_2), which moves at apart lambda / 2. In plane waves l -> l +- 1 it keeps the quasimomentum, taken as zero. The propagator of one period
    of the beat gives that of any number of them. The pattern is switched on at once, and the value is the mean over its phases at the start and over three axial periods at the end"""
    E_r, U0, l = C.H / (2 * C.MASS * (config.TRAP_WAVELENGTH_NM * 1e-9) ** 2) / 1e6, trap.depth_MHz(), 2.0 * np.arange(-waves, waves + 1)
    n, wrong = len(l), 10 ** (-wrong_dB / 10) / (1 + 10 ** (-wrong_dB / 10))
    up = np.eye(n, k=-1)
    E, V = np.linalg.eigh(np.diag(E_r * l ** 2 - U0 / 2) - U0 / 4 * (up + up.T))
    E, up = E[:levels], V[:, :levels].T @ up @ V[:, :levels]
    U_m, steps = 0.5 * U0 * np.sqrt(1e-3 * P_mW * wrong / config.TRAP_POWER_W), max(24, int(np.ceil(10 * (E[-1] - E[0]) / apart_MHz)))
    dt, out = 1 / apart_MHz / steps, []
    half = np.exp(-1j * np.pi * E * dt)[:, None]
    for f in 2 * np.pi * np.arange(phases) / phases:
        U = np.eye(levels, dtype=complex)
        for k in range(steps):
            a = np.exp(-1j * (2 * np.pi * (k + 0.5) / steps + f))
            w, W = np.linalg.eigh(-U_m / 2 * (up * a + up.T * np.conj(a)))
            U = half * ((W * np.exp(-2j * np.pi * w * dt)) @ (W.conj().T @ (half * U)))
        w, W = np.linalg.eig(U)
        first = np.linalg.solve(W, np.eye(levels)[:, 0])
        for late in 3 / (E[1] - E[0]) * np.arange(ends) / ends:     # at one instant alone the atom may stand where it began
            p = np.abs(W @ (w ** int(round((time_us + late) * apart_MHz)) * first)) ** 2
            out.append(p @ np.arange(levels) / p.sum())
    return float(np.mean(out))


def turned(angle_deg):
    """the clouds of this process stand in a lattice whose two beams have linear polarizations at the angle. The vector part of the light shift gives every ground sublevel a slope at the minimum of its site, kappa g_F m_F tan(angle)
    sin(2 k z) / 2 in units of the depth, which is added to the Hamiltonian of each site. The depth is the same at every angle"""
    from . import d1
    make = d1.CoherentModel.build

    def build(self, *args, **settings):
        plain = d1.LB.Lindblad

        def sloped(H, K, jumps, dims):
            n, N = dims
            m = self.motion
            Vk, phase = m.V[:, :N], m.eta_t * m.lam
            Z = Vk.T @ (m.W * np.where(np.abs(phase) <= np.pi / 2, 0.5 * np.sin(2 * phase), 0.0)[None, :]) @ m.W.T @ Vk
            slope = np.zeros(n)
            slope[:len(structure.STATES)] = [2 * np.pi * m.U_MHz * kappa() * np.tan(np.radians(angle_deg)) * (-0.5 if F == 1 else 0.5) * mF for F, mF in structure.STATES]
            return plain(H + np.kron(np.diag(slope), Z), K, jumps, dims)
        d1.LB.Lindblad = sloped
        try:
            return make(self, *args, **settings)
        finally:
            d1.LB.Lindblad = plain
    if angle_deg:
        d1.CoherentModel.build = build
