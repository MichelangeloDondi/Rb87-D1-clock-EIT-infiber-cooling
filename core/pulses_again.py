"""A second program for the Raman pulses of chapters 36 and 37, written from the constants of 87Rb without the other modules of core/. core/test_pulses_again.py compares both.

The state of an atom is the row of the populations of the eight ground sublevels, each with the axial levels n = 0 to 15. A pulse of Blackman shape moves the populations between the two sublevels of its
pair, from the propagator of the two ladders of axial levels at the distance r. The pumping light then acts as a chain of photons: a tone takes a sublevel to another one at the rate that follows from the
amplitudes through all excited sublevels, and each photon gives the recoil of its absorption and of its emission. The atoms move on orbits from the Boltzmann law across the core, and each cycle finds an
atom at a distance r in proportion to the time that its orbit spends there. The tensor light shift of the excited sublevels by the lattice is left out."""
from functools import lru_cache

import numpy as np
from scipy.linalg import expm
from scipy.special import j0
from sympy import Rational
from sympy.physics.wigner import clebsch_gordan, wigner_6j

TWO_PI, H_OVER_KB_uK = 2 * np.pi, 47.9924                           # h/k_B in uK per MHz
GAMMA_MHz, SHIFT_MHz = 6.0666, 29.4                                 # the D2 line: its width, and how far the lattice moves its lines on the axis
EXCITED_MHz, GROUND_MHz = {0: -302.07, 1: -229.85, 2: -72.91, 3: 193.74}, {1: -4271.68, 2: 2563.01}          # the hyperfine levels of 5P3/2 and of 5S1/2
ZEEMAN = {"ground": {1: -0.7, 2: 0.7}, "excited": 0.933}            # MHz/G for each unit of m
GROUND = [(F, m) for F in (1, 2) for m in range(-F, F + 1)]
EXCITED = [(F, m) for F in range(4) for m in range(-F, F + 1)]
NU_MHz, RECOIL_MHz, ETA = 0.301, 0.00203, 0.112                     # the axial frequency on the axis, the recoil of the lattice light (h/2ML^2) and the Lamb-Dicke parameter of one photon at 780 nm
DEPTH_uK, MODE_ZERO_um, CUT_um, LEVELS = 537.0, 26.1, 19.96, 16     # of the lattice, the radius where the guided mode vanishes, the largest turning point of the orbits, the axial levels
RADII = np.linspace(0.0, 22.0, 23)
LADDER = np.arange(LEVELS)


def profile(r):
    """the share of the light of the axis at the distance r"""
    return j0(2.404826 * r / MODE_ZERO_um) ** 2


@lru_cache(maxsize=None)
def amplitudes():
    """{q: matrix (excited, ground)} of the dipole amplitudes in units of the cycling transition, from the Wigner symbols"""
    I, J, K, out = Rational(3, 2), Rational(1, 2), Rational(3, 2), {q: np.zeros((len(EXCITED), len(GROUND))) for q in (-1, 0, 1)}
    for a, (F2, m2) in enumerate(EXCITED):
        for b, (F, m) in enumerate(GROUND):
            q = m2 - m
            if abs(q) <= 1:
                out[q][a, b] = np.sqrt(2) * float((-1) ** (F2 + J + 1 + I)) * float((2 * F2 + 1) * (2 * J + 1)) ** 0.5 * float(wigner_6j(J, K, 1, F2, F, I)) * float(clebsch_gordan(F2, 1, F, m2, -q, m))
    return out


def recoil(eta):
    """the matrix of exp(i eta (a + a^+)) on the axial levels"""
    a = np.diag(np.sqrt(np.arange(1, LEVELS + 14)), 1)
    return expm(1j * eta * (a + a.T))[:LEVELS, :LEVELS]


@lru_cache(maxsize=None)
def orbits(radial_uK, count=1500):
    """the share of the time that each of count orbits spends at each of RADII"""
    rng, per_uK = np.random.default_rng(5), 1.380649e-23 * 1e-6 / (86.909 * 1.66054e-27)          # (m/s)^2 per uK
    pos, vel = [], []
    while len(pos) < count:
        x = rng.uniform(-CUT_um, CUT_um, 2)
        r = np.hypot(*x)
        if r < CUT_um and rng.random() < np.exp(-DEPTH_uK * (1 - profile(r)) / radial_uK):
            v = rng.normal(0, np.sqrt(radial_uK * per_uK), 2)
            energy, spin = DEPTH_uK * (1 - profile(r)) + 0.5 * (v @ v) / per_uK, x[0] * v[1] - x[1] * v[0]
            if energy < min(DEPTH_uK, DEPTH_uK * (1 - profile(CUT_um)) + 0.5 * (spin / CUT_um) ** 2 / per_uK):          # the orbit turns inside the cut
                pos.append(x)
                vel.append(v)
    pos, vel, share, h = np.array(pos), np.array(vel), np.zeros((count, len(RADII))), 1e-3

    def push(x):
        r = np.hypot(x[:, 0], x[:, 1]) + 1e-9
        return (DEPTH_uK * per_uK * (profile(r + h) - profile(r - h)) / (2 * h))[:, None] * x / r[:, None]
    for _ in range(4000):
        vel += 0.05 * push(pos)
        pos += 0.1 * vel
        vel += 0.05 * push(pos)
        share[np.arange(count), np.minimum(np.rint(np.hypot(*pos.T) / RADII[1]).astype(int), len(RADII) - 1)] += 1
    return share / share.sum(axis=1, keepdims=True)


def pulse(p, delta_MHz, rabi_MHz, duration_us, step_us=0.25):
    """the transfers (before, after) of a pulse between the two ladders of axial levels at the share p of the light"""
    E, kick = TWO_PI * (NU_MHz * np.sqrt(p) * LADDER - 0.5 * RECOIL_MHz * (LADDER ** 2 + LADDER)), recoil(2 * ETA * p ** -0.25)
    steps, U = int(round(duration_us / step_us)), np.eye(2 * LEVELS, dtype=complex)
    for i in range(steps):
        s = (i + 0.5) / steps
        H = np.zeros((2 * LEVELS, 2 * LEVELS), complex)
        H[:LEVELS, :LEVELS], H[LEVELS:, LEVELS:] = np.diag(E), np.diag(E + TWO_PI * delta_MHz)
        H[LEVELS:, :LEVELS] = 0.5 * TWO_PI * rabi_MHz * p * (0.42 - 0.5 * np.cos(TWO_PI * s) + 0.08 * np.cos(2 * TWO_PI * s)) * kick
        H[:LEVELS, LEVELS:] = H[LEVELS:, :LEVELS].conj().T
        e, V = np.linalg.eigh(H)
        U = (V * np.exp(-1j * e * step_us)) @ V.conj().T @ U
    return np.abs(U.T) ** 2


def pumping(p, tones, B_G):
    """the generator (from, to) of the chain of photons at the share p of the light. A tone is (F, F', q, direction, Rabi frequency in MHz, detuning in MHz from the line on the axis)"""
    A, count = amplitudes(), len(GROUND) * LEVELS
    u, w = np.polynomial.legendre.leggauss(8)
    kick = {s: sum(k * np.abs(recoil(ETA * p ** -0.25 * (s - c))) ** 2 for c, k in zip(u, w * 3 / 8 * (1 + u ** 2))).T for s in (1, -1)}
    level = lambda state, zeeman, base: base[state[0]] + zeeman * state[1] * B_G
    L = np.zeros((count, count))
    for F, F2, q, direction, rabi, detuning in tones:
        light = EXCITED_MHz[F2] - GROUND_MHz[F] + detuning
        for g, low in enumerate(GROUND):
            a = np.zeros(len(EXCITED), complex)
            for k, high in enumerate(EXCITED):
                if A[q][k, g]:
                    D = TWO_PI * (light - level(high, ZEEMAN["excited"], EXCITED_MHz) + level(low, ZEEMAN["ground"][low[0]], GROUND_MHz) + SHIFT_MHz * (1 - p))
                    omega = TWO_PI * rabi * np.sqrt(p) * A[q][k, g]
                    a[k] = 0.5 * omega / (D + 0.5j * np.sqrt((TWO_PI * GAMMA_MHz) ** 2 + 2 * omega ** 2))
            for q2 in (-1, 0, 1):
                for f, rate in enumerate(TWO_PI * GAMMA_MHz * np.abs(A[q2].T @ a) ** 2):
                    if rate > 1e-12:
                        L[g * LEVELS:(g + 1) * LEVELS, f * LEVELS:(f + 1) * LEVELS] += rate * kick[direction]
                        L[g * LEVELS:(g + 1) * LEVELS, g * LEVELS:(g + 1) * LEVELS] -= rate * np.eye(LEVELS)
    return L


def mean_n(pair, delta_kHz, rabi_kHz, duration_us, pump_us, tones, start_uK=(200.0, 30.0), B_G=3.23, times_ms=(7.0, 8.5, 10.0)):
    """<n> of the cloud from 7 to 10 ms after repeated cycles of one pulse and one pumping time"""
    home, other = (GROUND.index(s) for s in pair)
    both, cycles = np.concatenate([home * LEVELS + LADDER, other * LEVELS + LADDER]), []
    for r in RADII:
        p, M = profile(r), np.eye(len(GROUND) * LEVELS)
        M[np.ix_(both, both)] = pulse(p, 1e-3 * delta_kHz, 1e-3 * rabi_kHz, duration_us)
        cycles.append(M @ expm(pumping(p, tones, B_G) * pump_us))
    cycles, out = np.array(cycles), []
    for share in orbits(start_uK[0]):
        outer = RADII[np.nonzero(share)[0][-1]]                      # the atom starts at its outer turning point
        level = np.exp(-NU_MHz * np.sqrt(profile(outer)) * H_OVER_KB_uK * LADDER / start_uK[1])
        v, M, done = np.zeros(len(GROUND) * LEVELS), np.tensordot(share, cycles, 1), 0
        v[home * LEVELS:(home + 1) * LEVELS] = level / level.sum()
        for t in times_ms:
            n = int(round(1e3 * t / (duration_us + pump_us)))
            v, done = v @ np.linalg.matrix_power(M, n - done), n
            out.append(v @ np.tile(LADDER, len(GROUND)) / v.sum())
    return float(np.mean(out))
