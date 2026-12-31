"""The clouds of the D2 line that one laser cools, as a laboratory sets them (chapter 24): one laser, one electro-optic modulator (EOM) with two drives, one acousto-optic modulator (AOM) and a field.

The coordinates of the searches keep the narrow resonance and the dark state in place while one of them moves. A parameter of the laboratory moves both. Bench and BenchStretched take the
settings of a design, read the frequencies and the powers that the laser and the modulators have there, and move the parameters PARAMETERS away from them. Every tone then follows from the lines
of the EOM: the forward beam holds the lines nu_L + m f_1 + n f_2 with the amplitudes A J_m(beta_1) J_n(beta_2), and the returned beam the same lines, shifted by f_A, times R^(1/2)."""
from dataclasses import replace

import numpy as np
from scipy.special import jv

from . import clouds as CL, d1, optima, optics as OP, pumping as PU, stretched as ST

PARAMETERS = {"laser frequency": "MHz", "laser power": "%", "first drive, frequency": "kHz", "first drive, power": "%", "second drive, frequency": "MHz", "second drive, power": "%",
         "field along the fiber": "mG", "returned power": "%"}


def second_drive_MHz(name, x):
    """the frequency of the second drive of the EOM at the settings x of a clock pair of core.clouds, in the lattice of this process. Where the pump meets another tone at a two-photon resonance the settings 40 MHz
    beside give it, since the drive follows the setting x[7]"""
    for away in (0.0, 40.0):
        try:
            y = np.array(x, float)
            y[7] -= away
            p = CL.problem(name)
            s = p.settings(y)
            return float(s.modulators(p.model_at(s.B_G))["second_tone_MHz"]) + away
        except d1.SecularError:
            continue
    raise ValueError("no settings beside a two-photon resonance")


def lines(f_c, A, f1, b1, f2, b2, f_A, R, floor=OP.FLOOR):
    """every tone of the two beams: the control and the probe first, as core.optics.TwoTone.tones orders them"""
    control = d1.Tone("control", f_c, -1, 1, A * jv(0, b1) * jv(0, b2))
    probe = d1.Tone("probe", f_c + f_A + f1, 1, -1, A * np.sqrt(R) * jv(1, b1) * jv(0, b2))
    forward = OP.comb(f_c, f1, b1, f2, b2, A, -1, 1, "forward", skip={(0, 0)}, floor=floor, names={(1, 0): "F = 1 repumper", (0, 1): "dark-state pump"})
    back = OP.comb(f_c + f_A, f1, b1, f2, b2, A * np.sqrt(R), 1, -1, "backward", skip={(1, 0)}, floor=floor, names={(0, 0): "F = 2 repumper", (0, 1): "dark-state pump, returned"})
    return [control, probe] + forward + back


class Bench(PU.PumpProblem):
    """the clock pair on the D2 line with the second drive of the EOM, with its parameters moved by errors, a dict of PARAMETERS"""

    def __init__(self, errors=(), line="D2"):
        super().__init__(line, "eom")
        self.errors = {k: float(v) for k, v in dict(errors).items() if v}

    def settings(self, x):
        s = PU.PumpProblem._settings(self, np.asarray(x, float))
        if not self.errors:
            return s
        e = lambda name: self.errors.get(name, 0.0)
        model = self.model_at(s.B_G)
        tones, probe, control = s.tones(model)
        o = s.modulators(model)
        b1, b2 = o["beta"], o["second_beta"]
        A = tones[control].rabi0_MHz / (jv(0, b1) * jv(0, b2)) * np.sqrt(1 + 0.01 * e("laser power"))
        moved = lines(tones[control].f_MHz + e("laser frequency"), A, o["eom_MHz"] + 1e-3 * e("first drive, frequency"), b1 * np.sqrt(1 + 0.01 * e("first drive, power")),
                      o["second_tone_MHz"] + e("second drive, frequency"), b2 * np.sqrt(1 + 0.01 * e("second drive, power")), s.aom_MHz, s.R * (1 + 0.01 * e("returned power")), s.floor)
        return d1.FixedTones(s.Delta_MHz, s.placement, s.ratio, s.delta_eff_kHz, s.aom_MHz, s.R * (1 + 0.01 * e("returned power")), s.B_G + 1e-3 * e("field along the fiber"), tuple(moved))


class BenchStretched(ST.StretchedProblem):
    """the stretched pair on the D2 line with its parameters moved. Its weak line of the second drive leaves the other lines as they are"""

    def __init__(self, errors=(), line="D2", pump=((1, -1), (0, 0), -15.0, 0.4)):
        errors = {k: float(v) for k, v in dict(errors).items() if v}
        super().__init__("along", line, None, field_error_G=1e-3 * errors.get("field along the fiber", 0.0) * (-1), pump=pump)
        self.errors = errors

    def settings(self, x):
        s, e = super().settings(x), lambda name: self.errors.get(name, 0.0)
        first, second = ("probe", "F = 1 repumper"), ("dark-state pump", "dark-state pump, returned")

        def move(t):
            f = t.f_MHz + e("laser frequency") + (1e-3 * e("first drive, frequency") if t.name in first else 0.0) + (e("second drive, frequency") if t.name in second else 0.0)
            a = 1 + 0.01 * e("laser power")
            a *= 1 + 0.01 * (e("first drive, power") if t.name in first else e("second drive, power") if t.name in second else 0.0)
            a *= 1 + 0.01 * e("returned power") * (t.direction < 0)
            return replace(t, f_MHz=f, rabi0_MHz=np.sqrt(a) * t.rabi0_MHz)
        return replace(s, fixed=tuple(move(t) for t in s.fixed)) if self.errors else s


def bench(name, errors=()):
    """the problem of a cloud of core.clouds in the light of one EOM on the D2 line, with its parameters moved: that of chapter 14 for the names of core.clouds.OPTIMIZED, "D2 tone" of chapter 13 or "D2 stretched" of chapter 17"""
    if name not in CL.OPTIMIZED:
        return Bench(errors) if name == "D2 tone" else BenchStretched(errors)
    if CL.kind(name) == "stretched":
        y = CL.optimized(name)
        return BenchStretched(errors, pump=optima.WEAK["D2"] + (y[7], float(10 ** y[8])))
    p = Bench(errors)
    p.scheme, p.coherent = optima.scheme(name), True
    return p
