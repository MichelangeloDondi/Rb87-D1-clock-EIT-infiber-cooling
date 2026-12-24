"""The atoms of a cloud while the power of both lattice beams falls from that of the capture to that of the cooling (chapter 16).

The power falls linearly in time. Each atom moves across the core as a classical particle in the force of core.orbits, scaled with the power, and keeps its axial level, since the depth changes slowly
against the axial oscillation. The atoms that end on orbits inside the cut of the shallower lattice stay, as in the clouds of the study. The process holds the power of the cooling
(config.TRAP_POWER_W)."""
import numpy as np

import config
from . import orbits as OB, trap

STEP_US = 0.5


class Atoms:
    """the arrays that core.ensemble.evaluate needs of a cloud, for trajectories of equal weight: positions (um), velocities (um/us) and axial levels"""

    def __init__(self, pos, vel, levels):
        self.pos, self.vel, self.levels = np.asarray(pos, float), np.asarray(vel, float), np.asarray(levels, int)
        self.atom, self.weights, self.counts = np.zeros(len(self.levels), int), np.array([1.0]), np.array([len(self.levels)])

    def __len__(self):
        return len(self.levels)


def inside(pos, vel):
    """whether the orbit of each atom stays inside the cut of the lattice of this process, from its energy and its angular momentum"""
    V, _, _, cut, _ = OB.potential()
    r = np.hypot(*pos.T)
    ell = pos[:, 0] * vel[:, 1] - pos[:, 1] * vel[:, 0]
    energy = 0.5 * OB.KIN * np.sum(vel ** 2, axis=1) + V(np.minimum(r, cut))          # uK
    return (r < cut) & (energy < V(cut) + 0.5 * OB.KIN * (ell / cut) ** 2)


def lower(pos, vel, levels, from_W, duration_us=3000.0):
    """the positions and velocities after the power of each beam has fallen from from_W to that of this process in duration_us, and whether each atom stays"""
    pos, vel = np.array(pos, float), np.array(vel, float)
    ratio, nu, U = from_W / config.TRAP_POWER_W, 1e-3 * trap.axial_frequency_kHz(), trap.depth_MHz()
    alive = np.ones(len(pos), bool)

    def force(t):
        f = ratio + (1.0 - ratio) * min(t / duration_us, 1.0)          # the power over that of this process
        p = np.maximum(trap.profile(np.hypot(*pos.T)), 1e-6)
        axial = np.minimum((levels + 0.5) * nu / (2 * U * np.sqrt(f * p)), 0.5)          # the mean of sin^2(k z) in the level n of a site of this depth
        return f * OB.acceleration(pos, axial)
    a = force(0.0)
    steps = int(round(duration_us / STEP_US)) if ratio != 1.0 else 0
    for k in range(steps):
        vel += 0.5 * STEP_US * a
        pos += STEP_US * vel
        alive &= np.hypot(*pos.T) < trap.core_radius_um()
        pos[~alive] = 0.0
        a = force((k + 1) * STEP_US)
        vel += 0.5 * STEP_US * a
    return pos, vel, alive & inside(pos, vel)


def temperatures(pos, vel, levels, keep):
    """(radial temperature in uK from the kinetic energy, mean axial level) of the atoms kept"""
    return float(0.5 * OB.KIN * np.mean(np.sum(vel[keep] ** 2, axis=1))), float(np.mean(levels[keep]))
