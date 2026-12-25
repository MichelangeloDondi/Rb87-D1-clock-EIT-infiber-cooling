"""Raman thermometry by repeated pulses (chapter 35). A train of Raman pulses on the red sidebands takes the atoms above the axial ground level from |1,-1> to |2,-1>, and after each pulse
sigma+ light on F = 2 -> F' = 3 pumps them toward |2,+2>, out of reach of the next pulses. An atom in the axial ground level has no red sideband and stays. After enough cycles every excited atom is in F = 2, whatever its
Rabi frequency, its distance from the axis and its axial level, so that the count of F = 2 gives the share P(n >= 1) of the atoms.

The pulses act on the moving atoms of core.raman_cooling. response() gives the share of the atoms of a cloud in F = 2 after each cycle, for each axial level at the start."""
from dataclasses import dataclass

import numpy as np

from . import orbits as OB, raman as RA, raman_cooling as RC, structure


@dataclass(frozen=True)
class Train:
    """the pulses of one cycle, at the detunings deltas_kHz below the carrier, each with the peak Rabi frequency rabi_kHz on the axis, and the light that shelves the atoms after each pulse"""
    deltas_kHz: tuple = (280.0, 220.0, 160.0)
    rabi_kHz: float = 120.0
    duration_us: float = 36.0
    shelve_us: float = 2.0
    shelve_MHz: float = 6.0             # its Rabi frequency on the axis for a dipole factor of one
    shelve_from_axis_MHz: float = -25.0 # its detuning from the line on the axis, which the lattice moves by 35 MHz from the wall of the core to the axis

    @property
    def cycle_us(self):
        return len(self.deltas_kHz) * (self.duration_us + self.shelve_us)

    def scattered(self, cycles):
        """the atoms that the Raman beams of the design of chapter 15 scatter into F = 2 in this number of cycles: a share of each pulse that grows with its area"""
        area = 2e-3 * np.pi * self.rabi_kHz * 0.42 * self.duration_us
        return cycles * len(self.deltas_kHz) * area * scattering()


def scattering():
    """the share of the atoms that a Raman pulse scatters into F = 2 per unit of its area, at the detuning of the design of chapter 15"""
    row = RA.raman_design(RA.RAMAN_DETUNING_GHZ, RA.DESIGN, 1.0)
    return float(row["background"])


def advanced(pos, vel, time_us, step_us=0.5):
    """the positions and velocities of atoms after the time time_us on their orbits, without light"""
    pos, vel, s = np.array(pos, float), np.array(vel, float), np.zeros(len(pos))
    acc = OB.acceleration(pos, s)
    for _ in range(int(round(time_us / step_us))):
        vel += 0.5 * step_us * acc
        pos += step_us * vel
        acc = OB.acceleration(pos, s)
        vel += 0.5 * step_us * acc
    return pos, vel


class Placed:
    """atoms at the positions and velocities of several lists of them, one after the other"""

    def __init__(self, places):
        self.pos, self.vel = (np.concatenate([p[k] for p in places]) for k in (0, 1))

    def __len__(self):
        return len(self.pos)


class Atoms:
    """the atoms of a cloud of core.trajectories in one axial level"""

    def __init__(self, cld, level):
        self.pos, self.vel, self.levels = cld.pos, cld.vel, np.full(len(cld), level)

    def __len__(self):
        return len(self.levels)


def response(cld, cycles, train=Train(), levels=(0, 1, 2, 3), B_G=3.23, shift_kHz=0.0, power=1.0, kept=10, nodes=128, seed=0, photons=False, m=-1, echo=(0.0, 0.0), phase_kept=False):
    """the share of each trajectory of cld in F = 2 after each of cycles, for each axial level at the start (levels x cycles x trajectories). shift_kHz moves the transition toward higher
    frequency, and power multiplies the Rabi frequency. An atom crosses from one of nodes radii to the next at once. With few of them the steps of the Rabi frequency would excite the carrier. With photons, also the
    photons that each trajectory scatters. The pulses drive |1,m> to |2,m>. echo is the Raman light that a surface sends back (core.raman_cooling.Core).
    With phase_kept the synthesizer of the Raman beams keeps its phase while they are off, which turns the upper sublevel by the detuning of the next pulse times the time of the light between the two"""
    turn = -2e-3 * np.pi * train.shelve_us * phase_kept
    pulses = [RC.Pulse(d + shift_kHz, power * train.rabi_kHz, train.duration_us, phase=turn * (d + shift_kHz)) for d in train.deltas_kHz]
    core = RC.Core(B_G, [RC.Pump(2, 3, train.shelve_from_axis_MHz, 1, 1, train.shelve_MHz)], pulses, home=(1, m), other=(2, m), levels=kept, nodes=nodes, echo=echo)
    steps = [s for k in range(len(pulses)) for s in (("pulse", k), ("pump", train.shelve_us))]
    times = [train.cycle_us * c for c in cycles]
    got = [RC.follow(core, steps, Atoms(cld, n), times, seed + n) for n in levels]
    return (np.array([q["upper"] for q in got]), np.array([q["photons"] for q in got])) if photons else np.array([q["upper"] for q in got])


def cleaned(rates, photons_us, quanta, time_us):
    """what the light of the clean-up does in the time time_us: the matrix that moves the atoms between the ground sublevels (to, from) for the matrix rates of core.interference.rates (1/us), and the
    quanta that each atom gains from its photons, by the sublevel at the start"""
    from scipy.linalg import expm
    M = rates - np.diag(rates.sum(axis=0))
    grid = np.linspace(0.0, time_us, 41)
    flow = np.array([photons_us @ expm(M * u) for u in grid])
    return expm(M * time_us), quanta * np.trapz(flow, grid, axis=0)


STATES = {"%d,%+d" % s: i for i, s in enumerate(structure.STATES)}
