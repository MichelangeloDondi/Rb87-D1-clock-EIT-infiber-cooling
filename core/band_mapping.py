"""The axial levels read from the velocities of the atoms after the lattice is lowered (chapter 43).

In the frame of the falling lattice an atom has the Hamiltonian p^2 / 2m - U(t) cos^2(k_L z). A state of quasimomentum q couples the plane waves q + 2 l, in units of the recoil hbar k_L of a lattice photon:

    H = (q + 2 l)^2 - U / 2 on the diagonal, and - U / 4 between neighbors, in units of the recoil energy E_r = (hbar k_L)^2 / 2m.                                                      (1)

In the deep lattice the level n is the band n, whose states of all quasimomenta are filled alike. A slow lowering takes the band n to the Brillouin zone n + 1, the velocities between n and n + 1 recoils on both
sides. At the edges of the zones the gaps close last, so that a finite ramp mixes the neighbors there.

A Raman pulse of two photons from opposite ends shifts the resonance of an atom by twice its velocity over the wavelength. Its transfer follows from the two states of the atom in the light:

    i dc/dt = [ delta(t) / 2, Omega(t) / 2 ; Omega(t) / 2, - delta(t) / 2 ] c.                                                                                                            (2)"""
from functools import lru_cache

import numpy as np

import config
from . import constants as C, trap

WAVES = 14                                                         # plane waves on each side of q
RECOIL_kHz = C.H / (2 * C.MASS * (config.TRAP_WAVELENGTH_NM * 1e-9) ** 2) / 1e3          # E_r / h
RECOIL_M_S = C.H / (C.MASS * config.TRAP_WAVELENGTH_NM * 1e-9)     # the velocity of one recoil


def hamiltonian(q, U):
    """Eq. (1) without its constant, for the depth U in recoil energies"""
    n = 2 * WAVES + 1
    return np.diag((q + 2.0 * np.arange(-WAVES, WAVES + 1)) ** 2) - U / 4 * (np.eye(n, k=1) + np.eye(n, k=-1))


def exponential(u, k=9.0):
    """a ramp that falls from one to zero as exp(-k u)"""
    return (np.exp(-k * u) - np.exp(-k)) / (1 - np.exp(-k))


@lru_cache(maxsize=None)
def lowered(level, share=1.0, time_us=5000.0, k=9.0, quasimomenta=80, step_us=1.0):
    """the velocities (in recoils) and the weights of the atoms that began in the level, after an exponential ramp of the depth from share times that on the axis to zero within time_us"""
    U0, dt = share * trap.depth_MHz() * 1e3 / RECOIL_kHz, step_us * 2e-3 * np.pi * RECOIL_kHz
    steps, l = int(round(time_us / step_us)), 2.0 * np.arange(-WAVES, WAVES + 1)
    q = (np.arange(quasimomenta) + 0.5) / quasimomenta * 2 - 1
    H0 = np.stack([hamiltonian(x, 0.0) for x in q])
    V = hamiltonian(0.0, 1.0) - np.diag(l ** 2)
    psi = np.linalg.eigh(H0 + U0 * V)[1][:, :, level].astype(complex)
    for i in range(steps):
        w, v = np.linalg.eigh(H0 + U0 * exponential((i + 0.5) / steps, k) * V)
        psi = np.einsum("qij,qj->qi", v, np.exp(-1j * w * dt) * np.einsum("qji,qj->qi", v, psi))
    return (q[:, None] + l[None, :]).ravel(), (np.abs(psi) ** 2 / quasimomenta).ravel()


SHALLOW, CORE_STEP_US = 200.0, 0.5                                 # recoil energies: the lattice from which the motion in it is followed, deeper ones being adiabatic, and the time step


def falling(count, time_us, T_uK=None, k=9.0, seed=43, guide="raised"):
    """(times x atoms) the depth that each atom sees over that on the axis of the full lattice, in the middle of every step of CORE_STEP_US, and the distance (um) from the axis at the end. The product of the powers P_1 and P_2 of
    the two beams falls so that the depth follows the ramp s = (P_1 P_2)^(1/2) / P. An atom at the distance r then has the energy

        - U p(r) (P_1 + P_2 + 2 c (P_1 P_2)^(1/2)) / 4 P,                                                                                                                                   (3)

    with c the mean of cos(2 k_L z), and it moves across the core as a classical particle. With the guide raised P_1 grows to 4 P while P_2 falls, and the bottom of the potential stays. With the guide constant P_1 = P and three quarters
    of the potential go. The atoms start from the thermal population of the core"""
    from . import orbits as OB, storage
    pos, vel, _ = storage.thermal_atoms("default", count, seed, T_uK)
    U0, steps = trap.depth_MHz() * 1e3 / RECOIL_kHz, int(round(time_us / CORE_STEP_US))
    seen = np.zeros((steps, count))

    def force(i):
        s = exponential(min(i / steps, 1.0), k)
        c = np.maximum(1 - 1 / np.sqrt(np.maximum(s * U0 * trap.profile(np.hypot(*pos.T)), 1e-9)), 0.0)
        powers = 4 - 2 * s if guide == "raised" else 1 + s ** 2     # P_1 + P_2 over P
        return (0.25 * (powers + 2 * s * c))[:, None] * OB.acceleration(pos)
    a = force(0)
    for i in range(steps):
        vel += 0.5 * CORE_STEP_US * a
        pos += 0.5 * CORE_STEP_US * vel
        seen[i] = exponential((i + 0.5) / steps, k) * trap.profile(np.hypot(*pos.T))
        pos += 0.5 * CORE_STEP_US * vel
        a = force(i + 1)
        vel += 0.5 * CORE_STEP_US * a
    return seen, np.hypot(*pos.T)


def along(seen, levels=4, quasimomenta=8, offset=0.5):
    """(the velocities in recoils, the weights levels x velocities) of the atoms of the first levels after the depths seen, those of one atom in falling(). The kinetic energy and the lattice act in turn. The quasimomenta fill the
    zone evenly from the offset, a share of their distance"""
    U = np.asarray(seen, float) * trap.depth_MHz() * 1e3 / RECOIL_kHz
    first = int(np.argmax(U < SHALLOW))
    l, dt = 2.0 * np.arange(-WAVES, WAVES + 1), CORE_STEP_US * 2e-3 * np.pi * RECOIL_kHz
    q = (np.arange(quasimomenta) + offset) / quasimomenta * 2 - 1
    psi = np.stack([np.linalg.eigh(hamiltonian(x, U[first]))[1][:, :levels] for x in q]).astype(complex)          # q x waves x levels
    lam, W = np.linalg.eigh(np.eye(len(l), k=1) + np.eye(len(l), k=-1))
    W = W.astype(complex)
    whole = np.exp(-1j * (q[:, None] + l[None]) ** 2 * dt)[:, :, None]
    psi = np.exp(-0.5j * (q[:, None] + l[None]) ** 2 * dt)[:, :, None] * psi
    for u in U[first:]:
        psi = whole * (W @ (np.exp(0.25j * u * dt * lam)[None, :, None] * (W.T @ psi)))
    return (q[:, None] + l[None]).ravel(), np.moveaxis(np.abs(psi) ** 2 / quasimomenta, 2, 0).reshape(levels, -1)


def displaced(levels, share, step_rad, quasimomenta=8, reach=16):
    """the probabilities (from each of the levels, to the first reach levels) after a sudden step of the phase of one lattice beam, which moves the sites by step_rad / 2 k_t. The states are those of the bands
    at share times the depth on the axis"""
    U0, l = share * trap.depth_MHz() * 1e3 / RECOIL_kHz, 2.0 * np.arange(-WAVES, WAVES + 1)
    P = np.zeros((levels, reach))
    for q in (np.arange(quasimomenta) + 0.5) / quasimomenta * 2 - 1:
        v = np.linalg.eigh(hamiltonian(q, U0))[1]
        P += np.abs(v[:, :levels].T @ (np.exp(-0.5j * step_rad * (q + l))[:, None] * v[:, :reach])) ** 2 / quasimomenta
    return P


def beyond(level, cut, **ramp):
    """the share of the atoms of a level that end faster than cut recoils"""
    v, w = lowered(level, **ramp)
    return float(w[np.abs(v) > cut].sum())


def doppler_kHz(v, wavelength_nm=780.241):
    """the shift of a two-photon transition from opposite ends for a velocity of v recoils of a lattice photon"""
    return 2 * v * RECOIL_M_S / (wavelength_nm * 1e-9) / 1e3


def transferred(delta_kHz, rabi_kHz, time_us, sweep_kHz=0.0, step_us=1.0, power=1.0):
    """the share of the atoms that a pulse with a Blackman envelope of the peak Rabi frequency rabi_kHz moves, Eq. (2), for atoms delta_kHz from its center. With sweep_kHz its frequency sweeps over this range, and
    the envelope is flat with ends that rise as a squared sine over a tenth of the time. power scales the light at the atom"""
    delta = np.asarray(delta_kHz, float)
    steps = int(round(time_us / step_us))
    u = (np.arange(steps) + 0.5) / steps
    if sweep_kHz:
        shape = np.minimum(1.0, np.sin(0.5 * np.pi * np.minimum(u, 1 - u) / 0.1 * (np.minimum(u, 1 - u) < 0.1) + 0.5 * np.pi * (np.minimum(u, 1 - u) >= 0.1)) ** 2)
    else:
        shape = 0.42 - 0.5 * np.cos(2 * np.pi * u) + 0.08 * np.cos(4 * np.pi * u)
    c = np.zeros((2,) + delta.shape, complex)
    c[0] = 1.0
    for x, s in zip(u, shape):
        d, o = 2e-3 * np.pi * (delta - sweep_kHz * (x - 0.5)), 2e-3 * np.pi * rabi_kHz * power * s
        w = np.sqrt(d ** 2 + o ** 2)
        cos, sin = np.cos(0.5 * w * step_us), -1j * np.sin(0.5 * w * step_us) / np.maximum(w, 1e-12)
        c = np.stack([(cos + sin * d) * c[0] + sin * o * c[1], sin * o * c[0] + (cos - sin * d) * c[1]])
    return np.abs(c[1]) ** 2
