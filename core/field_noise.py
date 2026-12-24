"""A magnetic field that changes during the cooling, as events of the quantum trajectories (chapter 29).

The tones keep the frequencies of the calibrated field B_0, while the field of one run is B_0 + b(t). Each ground sublevel then moves by s b(t), with s = dE/dB at B_0. In a step dt of the
trajectories its amplitude gets the phase

    -2 pi s int b dt,        b(t) = b_0 + b_1 cos(2 pi f t + phi) + b_w(t) + C B_c(U),                                                                                (1)

with an offset b_0 of the run, the field of the mains of the amplitude b_1 and a noise b_w of a flat spectral density. The last term is the field that the vector light shift of a lattice with
the Stokes parameter C = S_3 / S_0 equals along the fiber (core.structure.circular_field_G). It follows the depth U at the distance of the atom from the axis. The excited sublevels keep their
energies, since a field of milligauss moves them by much less than their width. A field across B_0 turns the axis by b / B_0 and is left out."""
import numpy as np

from . import structure


def slopes(B_G, U_MHz, step_G=1e-3):
    """dE/dB (MHz/G) of the ground sublevels in the order of core.structure.STATES"""
    return (structure.eigenstates("5S1/2", B_G + step_G, U_MHz)[0] - structure.eigenstates("5S1/2", B_G - step_G, U_MHz)[0]) / (2 * step_G)


class FieldNoise:
    """the field of a batch of trajectories, each of them in a run of its own. spread_G is the rms of b_0 and offset_G its mean, mains_G the amplitude b_1 at mains_Hz, with a random phase at the start
    of the cooling unless mains_phase (rad) is given, white the one-sided spectral density of b_w (G/Hz^1/2), and circular the Stokes parameter C of the lattice"""

    def __init__(self, seed, B_G, tilt=0.0, offset_G=0.0, spread_G=0.0, mains_G=0.0, mains_Hz=50.0, mains_phase=None, white=0.0, circular=0.0):
        self.rng = np.random.default_rng((30,) + tuple(int(q) for q in seed))
        self.B_G, self.tilt, self.offset, self.spread, self.mains, self.f, self.phase = B_G, tilt, offset_G, spread_G, mains_G, 1e-6 * mains_Hz, mains_phase
        self.white, self.circular, self.t, self.b0 = white, circular, 0.0, None

    def step(self, sites, psi, node, pos, vel, alive, dt, block):
        """one time step dt (us). No atom is lost"""
        M = len(psi)
        if self.b0 is None:
            self.b0 = self.offset + self.spread * self.rng.standard_normal(M)
            self.phi = 2 * np.pi * self.rng.random(M) if self.phase is None else np.full(M, float(self.phase))
            blocks, most = len(sites.n), max(sites.n)
            s = dict(zip(structure.STATES, slopes(self.B_G, sites.nodes[0]["motion"].U_MHz)))
            self.s = np.zeros((blocks, most))
            for (kind, g), (b, i) in sites.where.items():
                if kind == "ground":
                    self.s[b, i] = s[g]
            self.lattice = self.circular * np.cos(self.tilt) * np.array([structure.circular_field_G(nd["motion"].U_MHz) for nd in sites.nodes])
        w = 2 * np.pi * self.f
        area = self.b0 * dt + self.lattice[node] * dt                                                      # of b over the step, in G us
        if self.mains:
            area = area + self.mains * (np.sin(w * (self.t + dt) + self.phi) - np.sin(w * self.t + self.phi)) / w
        if self.white:
            area = area + self.white * np.sqrt(0.5e6 * dt) * self.rng.standard_normal(M)                   # the variance of the integral is S dt / 2, with S in G^2/Hz = 10^6 G^2 us
        self.t += dt
        n, N = self.s.shape[1], sites.N
        turn = np.exp(-2j * np.pi * self.s[block] * area[:, None])
        psi *= np.repeat(turn, N, axis=1)[:, :psi.shape[1]]
        return []
