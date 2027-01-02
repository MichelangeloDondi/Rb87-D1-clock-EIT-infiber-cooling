"""EIT cooling of an atom at rest in a site of a free-space lattice, for the comparison of the model with published experiments (chapter 37).

The experiments cool 85Rb on the D1 line near zero field, with a control on F = 3 and a probe on F = 2 near F' = 3. Their beams come from several directions and return at their own frequency, so that the
polarization of the light and its strength change from site to site. The atom moves along one axis z in a harmonic site. Every sublevel of both ground levels and of both excited levels takes part, with every
coherence. Each beam b of the control or of the probe has a wave vector k_b, a polarization e_b and a phase, and the light couples the ground sublevel g to the excited one e with

    <e| H / hbar |g> = (Omega / 2) sum_b w_b exp(i phi_b) exp(i k_b.z z) sum_q (e_q^* . e_b) A_q[e, g],                                                                  (1)

where w_b^2 is the share of the beam in the power of the control or of the probe. The two frequencies act on one ground level each, so that the generator is constant. The photons are quantum jumps
in a random direction."""
import numpy as np
import scipy.linalg as sla
from scipy.optimize import least_squares

from . import constants as C, d1, structure

TWO_PI = 2 * np.pi
FINEST_US, DOUBLINGS, DIRECTIONS = 0.02, 12, 4
SPHERICAL = {1: -np.array([1, 1j, 0]) / np.sqrt(2), 0: np.array([0, 0, 1], complex), -1: np.array([1, -1j, 0]) / np.sqrt(2)}          # e_q about z


def circular(k, helicity):
    """the polarization of a beam along the unit vector k with the helicity +1 or -1"""
    k = np.asarray(k, float)
    a = np.cross(k, [0.0, 0.0, 1.0] if abs(k[2]) < 0.9 else [1.0, 0.0, 0.0])
    a /= np.linalg.norm(a)
    return (a + 1j * helicity * np.cross(k, a)) / np.sqrt(2)


class Site:
    """the atom in the light of the beams {"control": [(k, e, share, phase)], "probe": [...]}, with k unit vectors, at the detuning delta_MHz of both from F' = 3 and the two-photon detuning two_kHz of the
    probe, for the axial frequency nu_kHz and N levels. rabi_MHz = (control, probe), for a dipole factor of one"""

    def __init__(self, beams, rabi_MHz, delta_MHz, nu_kHz, two_kHz=0.0, N=16, B_G=1e-4):
        S = d1.Structure(B_G, 0.0, 0.0, "D1", "diagonal")
        self.states, ng, ne = structure.STATES, len(structure.STATES), len(S.Ee)
        self.ng, self.ne, self.N = ng, ne, N
        level = np.array([F for F, _ in self.states])                # 1 for F = 2 and 2 for F = 3
        top = np.mean([S.Ee[i] for i, (F, _) in enumerate(S.excited) if F == 2])
        low = [np.mean(S.Eg[level == F]) for F in (1, 2)]
        frame = np.where(level == 1, S.Eg - low[0] + delta_MHz + 1e-3 * two_kHz, S.Eg - low[1] + delta_MHz)
        eta = np.sqrt(C.HBAR * (TWO_PI / (1e-9 * C.D1["wavelength_nm"])) ** 2 / (2 * C.MASS) / (TWO_PI * 1e3 * nu_kHz))
        big = np.diag(np.sqrt(np.arange(1, 3 * N)), 1)               # the recoil in a larger space, cut to N levels
        place, v = np.linalg.eigh(big + big.T)
        recoil = lambda u: ((v * np.exp(1j * eta * u * place)) @ v.T)[:N, :N]
        H = np.kron(np.diag(TWO_PI * np.concatenate([frame, S.Ee - top])), np.eye(N)).astype(complex) + np.kron(np.eye(ng + ne), np.diag(TWO_PI * 1e-3 * nu_kHz * np.arange(N)))
        for name, F, rabi in (("control", 2, rabi_MHz[0]), ("probe", 1, rabi_MHz[1])):
            for k, e, share, phase in beams[name]:
                W = sum(np.vdot(SPHERICAL[q], e) * S.A[q] for q in (-1, 0, 1)) * (level == F)[None, :]
                term = np.zeros_like(H)
                term[ng * N:, :ng * N] = np.kron(0.5 * TWO_PI * rabi * np.sqrt(share) * np.exp(1j * phase) * W, recoil(k[2]))
                H += term + term.conj().T
        decay = 0.5 * S.gamma * np.kron(np.diag([0.0] * ng + [1.0] * ne), np.eye(N))
        U = sla.expm((-1j * H - decay) * FINEST_US)
        self.moves = [U]
        for _ in range(DOUBLINGS):
            self.moves.append(self.moves[-1] @ self.moves[-1])
        u, w = np.polynomial.legendre.leggauss(DIRECTIONS)
        self.jumps = [(np.sqrt(b) * S.A[q].conj().T, recoil(-c)) for q in (-1, 0, 1) for c, b in zip(u, w * (3 / 8 * (1 + u ** 2) if q else 3 / 4 * (1 - u ** 2)))]

    def follow(self, start_n, times_us, rng):
        """<n> of one trajectory at times_us from a thermal axial state with the mean start_n and a random sublevel of F = 2, and its photons"""
        ng, ne, N = self.ng, self.ne, self.N
        p = (start_n / (1 + start_n)) ** np.arange(N)
        psi = np.zeros((ng + ne) * N, complex)
        psi[rng.integers(sum(F == 1 for F, _ in self.states)) * N + rng.choice(N, p=p / p.sum())] = 1.0
        ladder, t, k, out, photons, threshold = np.tile(np.arange(N), ng + ne), 0, 0, [], 0, rng.random()
        ticks = [int(round(s / FINEST_US)) for s in times_us]          # the time in units of FINEST_US
        size = lambda x: float(np.real(np.vdot(x, x)))
        while k < len(ticks):
            step = min(DOUBLINGS, int(np.log2(max(ticks[k] - t, 1))))
            while step >= 0:                                         # the longest step without a photon
                new = self.moves[step] @ psi
                if size(new) > threshold:
                    break
                step -= 1
            if step >= 0:
                psi, t = new, t + 2 ** step
            else:                                                    # the photon falls into the next finest step
                psi, t = self.moves[0] @ psi, t + 1
                x = psi[ng * N:].reshape(ne, N)
                parts = [A @ x @ M.T for A, M in self.jumps]
                w = np.array([size(q.ravel()) for q in parts])
                psi = np.zeros_like(psi)
                psi[:ng * N] = parts[rng.choice(len(w), p=w / w.sum())].ravel()
                psi /= np.sqrt(size(psi))
                photons, threshold = photons + 1, rng.random()
            if t >= ticks[k]:
                q = np.abs(psi) ** 2
                out.append(float(q @ ladder / q.sum()))
                k += 1
        return out, photons

    def start(self, start_n, rng):
        """a wave function with a level of a thermal axial state of the mean start_n and a random sublevel of F = 2"""
        p = (start_n / (1 + start_n)) ** np.arange(self.N)
        psi = np.zeros((self.ng + self.ne) * self.N, complex)
        psi[rng.integers(sum(F == 1 for F, _ in self.states)) * self.N + rng.choice(self.N, p=p / p.sum())] = 1.0
        return psi

    def carry(self, psi, us, rng, threshold):
        """the wave function psi after us microseconds in this light and the threshold of its next photon, for light that changes in steps (follow keeps the light)"""
        ng, ne, N, t, end = self.ng, self.ne, self.N, 0, int(round(us / FINEST_US))
        size = lambda x: float(np.real(np.vdot(x, x)))
        while t < end:
            step = min(DOUBLINGS, int(np.log2(end - t)))
            while step >= 0:                                         # the longest step without a photon
                new = self.moves[step] @ psi
                if size(new) > threshold:
                    break
                step -= 1
            if step >= 0:
                psi, t = new, t + 2 ** step
            else:                                                    # the photon falls into the next finest step
                psi, t = self.moves[0] @ psi, t + 1
                x = psi[ng * N:].reshape(ne, N)
                parts = [A @ x @ M.T for A, M in self.jumps]
                w = np.array([size(q.ravel()) for q in parts])
                psi = np.zeros_like(psi)
                psi[:ng * N] = parts[rng.choice(len(w), p=w / w.sum())].ravel()
                psi, threshold = psi / np.sqrt(size(psi)), rng.random()
        return psi, threshold

    def levels(self, psi):
        """the populations of the axial levels"""
        w = np.sum(np.abs(psi.reshape(-1, self.N)) ** 2, axis=0)
        return w / w.sum()


def released(P, blur=0.0):
    """what two Gaussians of one center find in the velocities of atoms with the populations P of the axial levels when the lattice is ramped down slowly. An atom of the level n then has a quasimomentum between n and
    n + 1 times the edge of the first Brillouin zone, each value with the same probability. blur is an rms width over this edge that the size of the cloud adds, whose square the two widths leave out. Returns the share of the
    narrower Gaussian, the two rms widths over the edge, and <n> of the thermal distribution whose rms width is the narrower one: for it the mean square is (1 + 6 n + 6 n^2) / 3"""
    q = np.linspace(-1.5 * len(P) - 5 * blur, 1.5 * len(P) + 5 * blur, 6001)
    f = np.where(np.abs(q) < len(P), np.append(P, 0.0)[np.minimum(np.abs(q).astype(int), len(P))] / 2, 0.0)
    if blur:
        k = np.arange(-int(5 * blur / (q[1] - q[0])), int(5 * blur / (q[1] - q[0])) + 1) * (q[1] - q[0])
        g = np.exp(-0.5 * (k / blur) ** 2)
        f = np.convolve(f, g / g.sum(), "same")
    gauss = lambda s: np.exp(-0.5 * (q / s) ** 2) / (np.sqrt(2 * np.pi) * s)
    wide = lambda s: float(np.hypot(s, blur))
    fits = [least_squares(lambda x: 100 * (x[0] * gauss(x[1]) + (1 - x[0]) * gauss(x[2]) - f), [a, wide(s), wide(w)], bounds=([0, 0.2, 0.3], [1, 3, 15])) for a in (0.5, 0.8) for s in (0.6, 1.0) for w in (1.5, 3.0)]
    share, narrow, other = min(fits, key=lambda r: r.cost).x
    if narrow > other:
        share, narrow, other = 1 - share, other, narrow
    narrow, other = (float(np.sqrt(max(s ** 2 - blur ** 2, 0.0))) for s in (narrow, other))
    return dict(share=float(share), narrow=narrow, wide=other, n=float((-3 + np.sqrt(9 + 6 * max(3 * narrow ** 2 - 1, 0.0))) / 6))
