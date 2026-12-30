"""The sequences of the experiment as tables of events for the outputs of a control system (chapter 41, tools/sequence.py).

A Sequence is a list of phases, each with its events. An event sets one output to a value at a time after the start of its phase, at once or along a ramp. Between two events an output keeps its value. The times of
a phase come from the chapter that computes it, or are assumed for a laboratory of this kind, and each phase says which. The same table gives the figures of the chapter, a file for a control system and the light
that the clouds of the model see."""
import csv
import json
from dataclasses import dataclass, field

import numpy as np

import config
from . import shelving as SH, trap

RESOLUTION_US = 0.1                     # of the times of the control system
COOLING_US = 1e4
# the outputs: (name, unit, what it drives). A switch has the unit "" and the values 0 and 1
OUTPUTS = (("trap and molasses light", "", "the beams of the trap above the tip"),
           ("upper lattice beam", "W", "its power, at its AOM"),
           ("lower lattice beam", "W", "its power, at its AOM"),
           ("lattice frequency difference", "MHz", "between the AOMs of the two lattice beams, which moves the lattice"),
           ("field along the fiber", "G", "the coils"),
           ("cooling light", "", "the AOM in front of the EOM"),
           ("first drive of the EOM", "", "the probe, the returned upper sideband"),
           ("second drive of the EOM", "", "the pump on F = 1"),
           ("AOM of the returned light", "", "the probe and the repumper on F = 2"),
           ("Raman beams", "", "the amplitude of both beams, over its peak"),
           ("Raman detuning", "kHz", "the difference of the two frequencies, below the carrier"),
           ("light on F = 2 → F′ = 3", "", "the shelving and the counts"),
           ("light on F = 1 → F′ = 2", "", "the transfer to F = 2 before the second count"),
           ("control of the memory", "", "light on F = 2 along the fiber, which writes and reads a pulse"),
           ("signal pulse", "", "weak light on F = 1 in the same direction"),
           ("pulses of the interferometer", "", "two photons at 780 nm from opposite ends"),
           ("photon counter", "", "its gate"))
NAMES = tuple(n for n, _, _ in OUTPUTS)
BEAMS = ("upper lattice beam", "lower lattice beam")
UNIT = {n: u for n, u, _ in OUTPUTS}


@dataclass(frozen=True)
class Event:
    t_us: float                         # after the start of the phase
    output: str
    value: float
    ramp_us: float = 0.0                # the time in which the output reaches the value
    shape: str = "linear"               # of the ramp, "half cosine" for one without corners, or "Blackman" for a pulse that returns to zero after ramp_us


@dataclass(frozen=True)
class Phase:
    name: str
    length_us: float
    source: str                         # the chapter that computes the phase, or "assumed"
    events: tuple = field(default_factory=tuple)


class Sequence:
    def __init__(self, name, phases, about=""):
        self.name, self.phases, self.about = name, tuple(phases), about
        self.starts = np.concatenate([[0.0], np.cumsum([p.length_us for p in self.phases])])

    @property
    def length_us(self):
        return float(self.starts[-1])

    def rows(self):
        """(time from the start of the run in us, phase, event) in the order of the times"""
        return sorted(((float(t0 + e.t_us), p.name, e) for t0, p in zip(self.starts, self.phases) for e in p.events), key=lambda r: (r[0], NAMES.index(r[2].output)))

    def curve(self, output):
        """the times (us) and the values of an output along the run, as the corners of a line. A shaped pulse gives its samples"""
        t, v = [0.0], [0.0]
        for time, _, e in self.rows():
            if e.output != output:
                continue
            if e.shape == "Blackman":
                u = np.linspace(0.0, 1.0, 25)
                t += (time + u * e.ramp_us).tolist()
                v += (e.value * (0.42 - 0.5 * np.cos(2 * np.pi * u) + 0.08 * np.cos(4 * np.pi * u))).tolist()
            elif e.shape == "half cosine":
                u = np.linspace(0.0, 1.0, 25)
                t += (time + u * e.ramp_us).tolist()
                v += (v[-1] + (e.value - v[-1]) * (0.5 - 0.5 * np.cos(np.pi * u))).tolist()
            else:
                t += [time, time + e.ramp_us]
                v += [v[-1], e.value]
        return np.array(t + [self.length_us]), np.array(v + [v[-1]])

    def faults(self):
        """what a control system could not play: an unknown output, a time off the grid of RESOLUTION_US, an event outside its phase, or two ramps of one output at once"""
        out, busy = [], {}
        for p in self.phases:
            for e in p.events:
                if e.output not in NAMES:
                    out.append("%s: no output %s" % (p.name, e.output))
                if e.t_us < 0 or e.t_us + e.ramp_us > p.length_us + 1e-6:
                    out.append("%s: %s leaves the phase" % (p.name, e.output))
                for v in (e.t_us, e.ramp_us):
                    if abs(v / RESOLUTION_US - round(v / RESOLUTION_US)) > 1e-6:
                        out.append("%s: %s at %g us is off the grid" % (p.name, e.output, v))
        for time, name, e in self.rows():
            if time < busy.get(e.output, -1.0) - 1e-6:
                out.append("%s: %s changes during its ramp" % (name, e.output))
            busy[e.output] = time + e.ramp_us
        return out

    def write(self, path):
        """the table as CSV or JSON, by the ending of the path"""
        rows = [dict(time_us=round(t, 4), phase=name, output=e.output, value=round(e.value, 6), unit=UNIT[e.output], ramp_us=round(e.ramp_us, 4), shape=e.shape if e.ramp_us else "step") for t, name, e in self.rows()]
        with open(path, "w", encoding="utf-8", newline="") as f:
            if path.endswith(".json"):
                json.dump(dict(name=self.name, about=self.about, length_us=self.length_us, phases=[dict(name=p.name, start_us=float(t), length_us=p.length_us, source=p.source) for t, p in zip(self.starts, self.phases)],
                               events=rows), f, indent=1, ensure_ascii=False)
            else:
                w = csv.DictWriter(f, list(rows[0]), lineterminator="\n")
                w.writeheader()
                w.writerows(rows)


def grid(t_us):
    return round(round(t_us / RESOLUTION_US) * RESOLUTION_US, 4)


# the phases of a run ------------------------------------------------------------------------------------------------------------------------------------
LOADING_US, MOLASSES_US = 1e6, 2e4      # assumed
SPEED, START_US, STOP_US, INSIDE_MM = 0.7, 1e4, 200.0, 6.0      # the fast motion of chapter 20: the speed of the lattice (um/us), its smooth start and stop, and the place in the fiber where it ends
PROBE_RAMP_US, CLEAN_US, COUNT_US = 20.0, 200.0, 50.0          # of chapter 30
FIELD_G, MEMORY_G = 4.39, 5.25          # of the design to build now (chapter 14), and of the memory in circular lattice light (chapter 39). checks.py of chapter 41 compares both with their chapters


def loading(field_G):
    return Phase("loading of the trap", LOADING_US, "assumed", (Event(0.0, "trap and molasses light", 1.0),))


def molasses():
    return Phase("molasses in the lattice", MOLASSES_US, "assumed", tuple(Event(0.0, n, config.TRAP_POWER_W) for n in BEAMS) + (Event(MOLASSES_US, "trap and molasses light", 0.0),))


def carrying(field_G, settle_us=5e3):
    """the lattice carries the atoms into the core as in chapter 20, and the coils switch at its start"""
    end = grid(1e3 * (config.LOADING_HEIGHT_MM + INSIDE_MM) / SPEED + 0.5 * (START_US + STOP_US))
    top, name = 2 * SPEED / (config.TRAP_WAVELENGTH_NM * 1e-3), "lattice frequency difference"          # MHz: the lattice moves at half the wavelength times the difference of the frequencies
    return Phase("transport", end, "chapter 20", (Event(0.0, name, top, START_US, "half cosine"), Event(grid(end - STOP_US), name, 0.0, STOP_US, "half cosine"), Event(0.0, "field along the fiber", field_G, 100.0)))


def cooling(length_us=COOLING_US):
    return Phase("cooling", length_us, "chapter 14", tuple(Event(0.0, n, 1.0) for n in ("cooling light", "first drive of the EOM", "second drive of the EOM", "AOM of the returned light")))


def cleaning():
    """the probe goes off along a ramp, and the control and the pump stay on for the clean-up of chapter 30"""
    end = PROBE_RAMP_US + CLEAN_US
    return Phase("clean-up", end, "chapter 30", (Event(0.0, "first drive of the EOM", 0.0, PROBE_RAMP_US),) + tuple(Event(end, n, 0.0) for n in ("cooling light", "second drive of the EOM", "AOM of the returned light")))


def pulses(kind="red", cycles=16, train=SH.Train()):
    """the train of chapter 35 on the red sidebands, on the carrier or far from every line"""
    out, t = [], 10.0
    for _ in range(cycles):
        for delta in train.deltas_kHz:
            out += [Event(grid(t - train.shelve_us), "Raman detuning", {"red": delta, "carrier": 0.0, "far": 1000.0}[kind]), Event(grid(t), "Raman beams", 1.0, train.duration_us, "Blackman"),
                    Event(grid(t + train.duration_us), "light on F = 2 → F′ = 3", 1.0), Event(grid(t + train.duration_us + train.shelve_us), "light on F = 2 → F′ = 3", 0.0)]
            t += train.duration_us + train.shelve_us
    return Phase("train of Raman pulses", grid(t + 10.0), "chapter 35", tuple(out))


def counting():
    """two counts with the lattice off: the atoms in F = 2, then all of them"""
    out = [Event(0.0, n, 0.0) for n in BEAMS]
    for t in (10.0, 90.0):
        out += [Event(t, "light on F = 2 → F′ = 3", 1.0), Event(t, "photon counter", 1.0), Event(t + COUNT_US, "light on F = 2 → F′ = 3", 0.0), Event(t + COUNT_US, "photon counter", 0.0)]
    out += [Event(68.0, "light on F = 1 → F′ = 2", 1.0), Event(82.0, "light on F = 1 → F′ = 2", 0.0)]
    return Phase("two counts", 150.0, "chapter 30", tuple(out))


def waiting(length_us):
    return Phase("wait", length_us, "chapter 40")


def storing(time_us=1e4, repeats=3, field_G=MEMORY_G):
    """light stored on the clock pair and called back after time_us, several times in one cloud: the control is on, goes off while the pulse is inside the cloud and comes back for the readout"""
    settle, out, t = 2000.0, [Event(0.0, "field along the fiber", field_G, 100.0)], 2000.0
    for _ in range(repeats):
        out += [Event(t, "control of the memory", 1.0), Event(t + 5.0, "signal pulse", 1.0, 1.0, "Blackman"), Event(t + 5.6, "control of the memory", 0.0, 0.2), Event(t + 5.6 + time_us, "control of the memory", 1.0, 0.2),
                Event(t + 5.6 + time_us, "photon counter", 1.0), Event(t + 10.6 + time_us, "photon counter", 0.0), Event(t + 15.6 + time_us, "control of the memory", 0.0)]
        t = grid(t + time_us + 20.0)
    return Phase("storage of light", grid(t + 100.0), "chapter 39", tuple(out))


LOWERING_US = 5000.0                    # of the lattice, for the release of chapter 40


def releasing(fall_us=2000.0, pulse_us=20.0):
    """the upper beam is lowered while the lattice falls with the atoms, the lower one stays as their guide, and three pulses split, turn and join the atoms"""
    fall = 1e-6 * 2 * trap.STANDARD_GRAVITY * 1e-6 * LOWERING_US / (config.TRAP_WAVELENGTH_NM * 1e-9)          # MHz: the lattice follows the free fall
    out = [Event(0.0, "upper lattice beam", 0.0, LOWERING_US), Event(0.0, "lattice frequency difference", fall, LOWERING_US)]
    for t, k in ((0.0, 0.5), (0.5 * fall_us, 1.0), (fall_us, 0.5)):
        out.append(Event(grid(LOWERING_US + 100.0 + t), "pulses of the interferometer", 1.0, 2 * k * pulse_us, "Blackman"))
    return Phase("release and interferometer", grid(LOWERING_US + fall_us + 300.0), "chapter 40", tuple(out))


def start(field_G=FIELD_G):
    """the phases that every run begins with, until the atoms are cold and in the sublevel of the probe"""
    return loading(field_G), molasses(), carrying(field_G), cooling(), cleaning()


def measurement(field_G=FIELD_G, kind="red", wait_us=0.0):
    """one run that cools the atoms and counts those above the axial ground level, after a wait in the lattice if there is one"""
    return Sequence("cooling and thermometry, %s" % kind, start(field_G) + ((waiting(wait_us),) if wait_us else ()) + (pulses(kind), counting()), "one run of the measurement of <n> with the train of chapter 35")


def memory(time_us=1e4, repeats=3):
    return Sequence("storage of light", start() + (storing(time_us, repeats),), "the memory of chapter 39 in circular lattice light")


def interferometer():
    return Sequence("release and interferometer", start() + (releasing(), counting()), "the release of chapter 40")


ALL = {"measurement_red": lambda: measurement(kind="red"), "measurement_carrier": lambda: measurement(kind="carrier"), "measurement_far": lambda: measurement(kind="far"), "heating": lambda: measurement(wait_us=1e5), "memory": memory,
       "interferometer": interferometer}
