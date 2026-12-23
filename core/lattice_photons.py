"""The photons that the atoms scatter from the lattice, as random events of the quantum trajectories (chapter 28).

The two lattice beams form the field cos(k_t z), linearly polarized along x, across the fiber. An atom in 5S1/2 turns one of their photons into one of the polarization e' and the wave
vector k' with the amplitude of core.polarizability, Eq. (2),

    [a_s (e'* . x) + i a_v (e'* . (x cross sigma))] cos(k_t z) exp(-i k' . r),                                                                                (1)

with sigma the Pauli matrices of the electron. The first part radiates as a dipole along x and keeps the internal state, with the coherence between the sublevels. The second one is the
sum of two dipoles, one across the fiber that acts on the atom as sigma_z and one along the fiber that acts as sigma_y. They take the sublevel i to f at the shares |<f|sigma_z|i>|^2 and
|<f|sigma_y|i>|^2, here with the fiber as the axis of quantization.

An atom at the depth U of its site scatters at the rate gamma(U) <cos^2(k_t z)>, with gamma that of an antinode (core.polarizability.scattering). A photon emitted at the cosine u to the
fiber turns its axial state psi into

    cos(k_t z) exp(-i u k_t z) psi = [exp(i (1 - u) k_t z) + exp(-i (1 + u) k_t z)] psi / 2,                                                                  (2)

with u from 3 (1 + u^2) / 8 for a dipole across the fiber and from 3 (1 - u^2) / 4 for one along it. The photon also gives the transverse velocity h / (m lambda_t) (1 - u^2)^1/2. An atom
at the center of its site gains no energy from the photon that it absorbs, whose field has its maximum there."""
import numpy as np

import config
from . import constants as C, polarizability as PZ, structure

NODES = 8                                                          # directions of the emitted photon


def spin_shares():
    """|<f|sigma_z|i>|^2 and |<f|sigma_y|i>|^2 between the ground sublevels (rows f, columns i, in the order of core.structure.STATES)"""
    v = structure.eigenstates("5S1/2", 0.0)[1]
    n = len(structure.PRODUCT) // 2                                # the product states come with m_J = 1/2 first
    one = np.eye(n)
    z, y = np.kron(np.diag([1.0, -1.0]), one), np.kron(np.array([[0.0, -1j], [1j, 0.0]]), one)
    return np.abs(v.T @ z @ v) ** 2, np.abs(v.T @ y @ v) ** 2


class LatticePhotons:
    """the photons that the atoms of one batch of trajectories scatter from the lattice, at scale times the true rate. The random numbers come from one generator for the batch"""

    def __init__(self, seed, scale=1.0):
        self.scale, self.rng = float(scale), np.random.default_rng((28,) + tuple(int(q) for q in seed))
        self.count, self.changed = 0, 0                            # photons, and those that changed the sublevel
        self.u, w = np.polynomial.legendre.leggauss(NODES)
        across, along = w * 3 / 8 * (1 + self.u ** 2), w * 3 / 4 * (1 - self.u ** 2)
        self.across, self.along = np.cumsum(across / across.sum()), np.cumsum(along / along.sum())
        self.speed = C.H / (C.MASS * config.TRAP_WAVELENGTH_NM * 1e-9)          # um/us
        self.shares = [np.cumsum(q / q.sum(axis=0), axis=0) for q in spin_shares()]
        self.rate, self._kicks = None, {}

    def kick(self, node, j, a):
        """Eq. (2) between the levels kept at the node j for the direction a"""
        if (j, a) not in self._kicks:
            m, N, u = node["motion"], node["N"], self.u[a]
            self._kicks[j, a] = 0.5 * (m.recoil(N, (1 - u) * m.eta_t) + m.recoil(N, -(1 + u) * m.eta_t)).T
        return self._kicks[j, a]

    def step(self, sites, psi, node, pos, vel, alive, dt, block):
        """one time step dt (us): the atoms that scatter get a new state in psi and block and a new transverse velocity in vel. Returns those that leave the levels kept"""
        if self.rate is None:                                      # 1/us at the antinode of each node, and the share of the spin
            both = [PZ.scattering(config.TRAP_WAVELENGTH_NM, nd["motion"].U_MHz) for nd in sites.nodes]
            self.rate, self.spin = 1e-6 * self.scale * np.array([q[0] for q in both]), both[0][1] / both[0][0]
            self.home = {tuple(place): k for k, place in ((structure.STATES.index(g), p) for (kind, g), p in sites.where.items() if kind == "ground")}
            self.place = [sites.where[("ground", g)] for g in structure.STATES]
        lost, N = [], sites.N
        for k in np.nonzero(alive & (self.rng.random(len(psi)) < self.rate[node] * dt))[0]:
            draw, spin, part, direction, source, target, turn = self.rng.random(7)
            j, state = int(node[k]), psi[k].reshape(-1, N)
            nd, Nj = sites.nodes[j], sites.nodes[j]["N"]
            spin, part = spin < self.spin, int(part < 0.5)         # part 1: the dipole along the fiber, sigma_y
            a = min(int(np.searchsorted(self.along if spin and part else self.across, direction)), NODES - 1)
            old, before = state[:, :Nj], float(np.sum(np.abs(state) ** 2))
            new = old @ self.kick(nd, j, a)
            after = float(np.sum(np.abs(new) ** 2))
            if draw * before > after:                              # no photon there, or a recoil above the levels kept
                if draw < 1 - float(np.sum((old.conj() @ nd["S"][:Nj, :Nj]) * old).real) / before:
                    lost.append(k)
                continue
            out = np.zeros_like(state)
            if spin:
                rows = [i for b, i in self.home if b == block[k]]
                weight = np.cumsum(np.sum(np.abs(old[rows]) ** 2, axis=1))
                i = rows[int(np.searchsorted(weight / weight[-1], source))]
                f = min(int(np.searchsorted(self.shares[part][:, self.home[int(block[k]), i]], target)), len(self.place) - 1)
                b, row = self.place[f]
                out[row, :Nj] = new[i]
                self.changed += (b, row) != (block[k], i)
                block[k] = b
            else:
                out[:, :Nj] = new
            psi[k] = (out * np.sqrt(before / np.sum(np.abs(out) ** 2))).ravel()
            v = self.speed * np.sqrt(1 - self.u[a] ** 2)
            vel[k] += v * np.array([np.cos(2 * np.pi * turn), np.sin(2 * np.pi * turn)])
            self.count += 1
        return lost
