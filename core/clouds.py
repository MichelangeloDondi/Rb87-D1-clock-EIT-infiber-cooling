"""The clouds that several chapters compare, by name: the problem of each, its settings in the chapter that found them, and the sublevel in which its atoms start and end.

    D2 clock, EOM       the design to build now, the clock pair on the D2 line in the light of one EOM with every setting optimized (chapter 14)
    D2 stretched, EOM   the stretched pair in the light of the same parts, optimized alike (chapter 14)
    D2 tone        the design of chapter 13, the clock pair on the D2 line with a second tone on the EOM as this chapter found it
    D1             the clock pair on the D1 line without a pump (chapter 10)
    D1 laser       the same with a pump laser at 780 nm (chapter 12)
    D1 stretched   the stretched pair on the D1 line (chapter 17)
    D2 stretched   the stretched pair on the D2 line, with a weak line of the second drive of the EOM (chapter 17)
    D2 stretched, 50 G   the same pair in 50 G, with the settings of the second search, which serve impure light as well (chapter 17, own.json)"""
import os
from dataclasses import replace
from functools import partial

import numpy as np

from . import d1, ensemble as EN, optima as OP, optimize as O, pumping as PU, stretched as ST

CHAPTERS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "chapters")
WEAK_LINE = ((1, -1), (0, 0), -15.0, 0.4)                          # on |1,-1> -> |0',0>: its transition, its detuning on the axis and its reduced Rabi frequency (MHz)
STEPS = {"clock": (0.08, 0.1, 20.0, 15.0, 25.0, 0.0, 0.2, 5.0, 0.25), "stretched": (0.08, 0.1, 20.0, 15.0, 12.0, 0.0, 10.0, 3.0)}      # of a round of a search
OPTIMIZED = ("D2 clock, EOM", "D2 stretched, EOM")                  # the names that core.optima gives to the light of one EOM on the D2 line, with the settings of chapter 14
SEARCHED = {"D2 tone": (0, 1, 2, 3, 8), "D1": (0, 1, 2, 3, 6), "D1 laser": (0, 1, 2, 3, 8), "D1 stretched": (0, 1, 2, 3, 6, 7), "D2 stretched": (0, 1, 2, 3, 6, 7)}


def second():
    """the settings of the stretched pair of the D2 line in 50 G: the coordinates of core.stretched, and the detuning (MHz) and the reduced Rabi frequency (MHz) of the weak line"""
    y = next(r["y"] for r in O.load(os.path.join(CHAPTERS, "17_stretched_pair", "results"), "own.json")["pairs"]["D2 stretched"] if r["extinction_dB"] is None)
    first = O.load(os.path.join(CHAPTERS, "17_stretched_pair", "results"), "final.json")["pairs"]["D2 along"]["x"]
    return np.array(y[:4] + list(first[4:6]) + y[4:6], float), (y[6], 10 ** y[7])


def optimized(name):
    """the settings that chapter 14 finds in pure light for a name of OPTIMIZED, in the order of core.optima.box"""
    return next(r["y"] for r in O.load(os.path.join(CHAPTERS, "14_polarization", "results"), "equal.json")["rows"] if r["name"] == name and r["extinction_dB"] is None)


def line(name):
    return name[:2]


def kind(name):
    return "stretched" if "stretched" in name else "clock"


def home(name):
    return (1, 1) if kind(name) == "stretched" else (1, -1)


def problem(name, quick=False, every_path=None):
    """the problem of a cloud, on the D2 line with the whole tensor light shift unless quick selects the block model. The paths of a photon through the excited hyperfine levels interfere on the
    D2 line and add as rates on the D1 line and in the block model. every_path True or False sets this for any cloud (chapter 13). With True it holds every coherence"""
    p = _problem(name, quick)
    if every_path is not None and bool(every_path) != getattr(p, "every_path", False):
        if quick:
            raise ValueError("the block model holds no interference between the excited hyperfine levels")
        p.every_path = bool(every_path)
        p.coherent = p.coherent or p.every_path if hasattr(p, "coherent") else p.every_path
        for models in (getattr(p, "_models", None), getattr(p, "_tilted", None)):          # built before with the other choice
            if models:
                models.clear()
    return p


def _problem(name, quick):
    if name in OPTIMIZED:
        if quick:
            raise ValueError("the settings of chapter 14 hold for the whole tensor light shift")
        return OP.point(name, optimized(name))[0]
    tensor = "diagonal" if quick and line(name) == "D2" else None
    if kind(name) == "stretched":
        return ST.StretchedProblem("along", line(name), tensor, coherent=not quick, pump=WEAK_LINE[:2] + second()[1] if name.endswith("50 G") else WEAK_LINE if line(name) == "D2" else None)
    if name.endswith("tone"):
        return PU.PumpProblem(line(name), "eom", tensor=tensor)
    if name.endswith("laser"):
        return PU.PumpProblem(line(name), "laser", pump_line="D2" if line(name) == "D1" else "", tensor=tensor)
    return EN.problem(line(name), tensor)


def in_light(name, dB=None, angles=(0.0, 0.0), field_mG=0.0):
    """the problem of a cloud of the D2 line in light of the extinction ratio dB, with the ellipses of the two beams at these angles (degrees), and with the error field_mG of the field along its direction"""
    more = dict(extinction_dB=dB, field_error_G=1e-3 * field_mG)
    if kind(name) == "stretched":
        y = optimized(name) if name in OPTIMIZED else None
        pump = OP.WEAK["D2"] + (y[7], float(10 ** y[8])) if y else WEAK_LINE[:2] + second()[1] if name.endswith("50 G") else WEAK_LINE
        return ST.StretchedProblem("along", "D2", None, phase_deg=2 * angles[0], pump=pump, **more)
    p = PU.PumpProblem("D2", "eom", angles_deg=tuple(angles), **more)
    if name in OPTIMIZED:
        p.scheme, p.coherent = OP.scheme(name), True
    return p


def design(name):
    """the settings of the cloud in its chapter"""
    if name in OPTIMIZED:
        return OP.point(name, optimized(name))[1]
    read = lambda chapter, file="final.json": O.load(os.path.join(CHAPTERS, chapter, "results"), file)
    if name == "D1":
        return np.array(read("10_trajectories", "optimum.json")["refinement"]["x"], float)[:7]
    if name.endswith("50 G"):
        return second()[0]
    if kind(name) == "stretched":
        return np.array(read("17_stretched_pair")["pairs"]["along" if line(name) == "D1" else "D2 along"]["x"], float)
    if name.endswith("laser"):
        return np.array(next(r["x"] for r in read("12_pump_laser")["lines"]["D1"]["rows"] if r["name"] == "pump, clock field" and r["start"] == "|1,-1>"), float)
    return np.array(next(r["x"] for r in read("13_second_drive")["lines"][line(name)]["rows"] if r["name"].startswith("second tone")), float)


def _held(s, x):
    """the settings s at any coordinates"""
    return s


def altered(name, change, label, x=None, p=None):
    """the problem of a cloud whose tones change(tone) replaces, at the settings of its chapter or at x, or the problem p of this kind at x. The numbers of label enter the identity of the problem, by which core.trajectories
    keeps the sites"""
    p, x = p or problem(name), design(name) if x is None else np.array(x, float)
    s = p.settings(x)
    fixed = tuple(change(t) for t in s.tones(p.model_at(s.B_G))[0])
    s = replace(s, fixed=fixed) if kind(name) == "stretched" else d1.FixedTones(s.Delta_MHz, s.placement, s.ratio, s.delta_eff_kHz, s.aom_MHz, s.R, s.B_G, fixed)
    p.settings, p.altered = partial(_held, s), [float(q) for q in label]
    return p


def dimmed(name, power):
    """the problem of a cloud with the power of the probe alone multiplied by power"""
    return altered(name, lambda t: replace(t, rabi0_MHz=np.sqrt(power) * t.rabi0_MHz) if t.name == "probe" else t, [power])


def standing(name, share, phase):
    """the problem of a cloud with the share of the power of the control that runs back along the fiber at its own frequency, at the phase (rad) of this standing wave at the center of the
    site. The tones keep the frequencies and powers that they have without it"""
    a = np.sqrt(share) * np.exp(1j * phase)
    return altered(name, lambda t: replace(t, reflected=complex(a)) if t.name == "control" else t, [share, phase])


def numerics(name):
    """the parameters of the trajectories of its final clouds"""
    return dict(EN.FAST_TENSOR if line(name) == "D2" or kind(name) == "stretched" else EN.FAST)


def short(s, name):
    """the numbers of a final cloud, with the share and <n> of its atoms in the home sublevel"""
    own = s["ground"]["%d,%+d" % home(name)]
    return dict({k: s[k] for k in ("n_window", "sem_window", "n_10ms", "sem", "lost_10ms", "P0", "photons", "n_t", "sem_t", "times_us", "kept_t") if k in s}, share_home=own["pop"], n_home=own["n"])
