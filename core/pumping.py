"""The dark-state pump in the moving cloud: sigma- light on F = 1 -> F' = 1, which empties |1,0> and |1,+1> and leaves |1,-1> dark
(core.optics), beside the four tones of chapter 10. PumpProblem adds it to the problem of core.ensemble in one of two ways:

  laser   an additional laser with its own frequency and power, on the cooling line or on the other line of the doublet (pump_line). Its light
          travels forward with the control. The fraction pump_return of its power comes back through the acousto-optic modulator as sigma+
          light shifted by f_A
  eom     a second radio-frequency tone on the electro-optic modulator (core.optics.TwoTone): the pump is the forward line (0, +1), and every
          line of the modulator above core.optics.FLOOR is kept, forward and returned

With extinction_dB every tone is elliptical: its opposite circular component lies that many decibels below it in power (elliptical). The two components of one
tone link ground sublevels two apart in m_F, so that the problem then takes the coherent model (core.d1.CoherentModel) on either line.

The coordinates are the seven of the cloud, the detuning of the pump (MHz) from |1,0> -> |1',-1> on the axis in the field and the lattice
light, and log10 of its reduced Rabi frequency (MHz). Across the core the lattice moves that transition by about 30 MHz, so that a pump is
resonant only at some distances from the axis."""
from dataclasses import dataclass, fields, replace

import numpy as np

from . import d1, ensemble as EN, optics as OP, orbits as OB

KINDS = ("laser", "eom")
DETUNING_RANGE_MHZ = 60.0
RABI_BOUNDS = (-3.0, 0.7)              # log10 of the reduced Rabi frequency of the pump (MHz)
NONE = -9.0                            # the ninth coordinate of a cloud without the pump


def elliptical(tones, db, angles_deg=(0.0, 0.0)):
    """the tones with their opposite circular component db below them in power, coherent with them (core.d1.Tone.opposite). db may be a pair, for the forward and for the
    returned beam, with None for a pure one. angles_deg are the angles of the long axes of the two ellipses from the polarization of the lattice light, which orients the
    tensor light shift of 5P3/2. On the D1 line, which has no such axis, only their difference matters"""
    out = []
    for t in tones:
        beam = 0 if t.direction > 0 else 1
        ratio, angle = db[beam] if isinstance(db, (tuple, list)) else db, angles_deg[beam] % 180.0
        phase = {0.0: 1.0, 90.0: -1.0}.get(angle, np.exp(2j * t.q * np.deg2rad(angle)))
        out.append(t if ratio is None else replace(t, opposite=10 ** (-ratio / 20) * phase))
    return out


@dataclass(frozen=True)
class PumpedComb(d1.FieldComb):
    """the settings of chapter 10 with an additional laser as the pump"""
    pump_detuning: float = 0.0
    pump_rabi0: float = 0.0
    pump_line: str = ""
    pump_return: float = 0.0
    pump_follows: bool = False

    def local(self, tones, S, amplitude):
        """the tones at a site of the cloud, with the structure S of the line that cools there and the amplitude of the light relative to the axis. A pump
        that follows the atoms keeps its detuning and its power at every distance from the axis"""
        out = [replace(t, rabi0_MHz=amplitude * t.rabi0_MHz) for t in tones]
        if self.pump_follows:
            for i, t in enumerate(tones):
                if t.name == "pump laser":
                    there = S if t.line in ("", S.line) else d1._other(S.B_G, S.U_MHz, t.line)
                    out[i] = replace(t, f_MHz=there.transition_MHz(*OP.PUMPED) + self.pump_detuning)
        return out

    def tones(self, model, delta_kHz=None):
        tones, probe, control = super().tones(model, delta_kHz)
        if self.pump_rabi0 > 0:
            line = "" if self.pump_line in ("", model.S.line) else self.pump_line
            S = model.S if not line else d1._other(model.S.B_G, model.S.U_MHz, line)
            f = S.transition_MHz(*OP.PUMPED) + self.pump_detuning
            tones = tones + [d1.Tone("pump laser", f, -1, 1, self.pump_rabi0, line)]
            if self.pump_return > 0:
                tones.append(d1.Tone("pump laser, returned", f + self.aom_MHz, 1, -1, self.pump_rabi0 * np.sqrt(self.pump_return), line))
        return tones, probe, control


class PumpProblem(OB.OrbitProblem):
    """the problem of core.ensemble with the pump: kind "laser" or "eom", and for the laser its line, the returned fraction, and whether its frequency
    and power follow the atoms across the core, the ideal limit of a pump with many frequencies. With field_error_G every tone keeps the frequency that
    it has at the field of the coordinates, while the field differs from it by the error. With extinction_dB every tone is elliptical (elliptical)"""

    def __init__(self, line="D1", kind="laser", pump_line="", pump_return=0.0, follows=False, tensor=None, field_error_G=0.0, extinction_dB=None, angles_deg=(0.0, 0.0)):
        if kind not in KINDS:
            raise ValueError("the pump is a 'laser' or an 'eom' tone, not %r" % (kind,))
        base = EN.problem(line, tensor)
        self.__dict__.update(base.__dict__)
        self.kind, self.pump_line, self.pump_return, self.follows, self.field_error_G = kind, pump_line, pump_return, follows, field_error_G
        self.secular = kind != "eom"                                  # the lines of two tones make near Raman pairs, which settings() weighs
        self.extinction_dB, self.angles_deg = extinction_dB, tuple(angles_deg)
        self.impure = None                                            # the first letters of the names of the tones whose opposite component stays, for the weight of each of them
        self.spared = {}                                              # {first letters of the name of a tone: the ground sublevels on which its opposite component does not act}
        if extinction_dB is not None:
            self.coherent, self._models = True, {}
        self.steps, self.tolerances = list(base.steps) + [6.0, 0.25], list(base.tolerances) + [0.5, 0.05]
        self.lower = list(base.lower) + [-DETUNING_RANGE_MHZ, NONE]
        self.upper = list(base.upper) + [DETUNING_RANGE_MHZ, RABI_BOUNDS[1]]
        self.names = list(base.names) + ["detuning of the pump (MHz)", "log10 rabi0 of the pump (MHz)"]

    def settings(self, x):
        s = self._settings(np.asarray(x, float))
        if not self.field_error_G and self.extinction_dB is None:
            return s
        tones = tuple(s.tones(self.model_at(s.B_G))[0] if self.extinction_dB is None else self._elliptical(s))
        return d1.FixedTones(s.Delta_MHz, s.placement, s.ratio, s.delta_eff_kHz, s.aom_MHz, s.R, s.B_G + self.field_error_G, tones)

    def _elliptical(self, s):
        """the tones of the settings s, elliptical, and set as a calibration in the laboratory sets them: the probe at the two-photon detuning delta_eff from the clock states,
        whose light shifts hold both components of every tone, and all the powers scaled so that the control keeps its Rabi frequency on |2,+1> -> |2',0>"""
        model, delta_kHz = self.model_at(s.B_G), s.delta_eff_kHz
        i, k = model.S.ge[d1.E0], model.S.g[d1.G2]
        for _ in range(4):                                            # the shifts depend weakly on the detuning of the probe itself
            tones, probe, control = s.tones(model, delta_kHz)
            tones = [t if self.impure is None or t.name.startswith(self.impure) else replace(t, opposite=0.0) for t in elliptical(tones, self.extinction_dB, self.angles_deg)]
            for start, sublevels in self.spared.items():
                tones = [replace(t, spared=tuple(sublevels)) if t.name.startswith(start) else t for t in tones]
            c = tones[control]
            scale = 1.0 if d1.G2 in c.spared else abs(model.S.L[c.q][i, k] / (model.S.L[c.q][i, k] + c.opposite * model.S.L[-c.q][i, k]))
            tones = [replace(t, rabi0_MHz=scale * t.rabi0_MHz) for t in tones]
            s1, s2 = d1.clock_shifts(model, tones, probe, control)
            delta_kHz = s.delta_eff_kHz - (s1 - s2) / d1.TWO_PI * 1e3
        return tones

    def accepts(self, x):
        """whether the model accepts the settings x. It refuses two tones that it treats as incoherent when they lie within core.d1.SECULAR_MIN_MHZ of a two-photon
        resonance, such as the F = 2 repumper and a pump on the same line"""
        try:
            s = self.settings(x)
            model = self.model_at(s.B_G)
            d1._refuse_near(model.near(*s.tones(model)), self.secular)
            return True
        except d1.SecularError:
            return False

    def _settings(self, x):
        s = d1.FieldProblem.settings(self, x[:7])
        rabi = 10 ** float(x[8]) if x[8] >= RABI_BOUNDS[0] else 0.0
        base = {f.name: getattr(s, f.name) for f in fields(s)}
        if self.kind == "eom":
            s = OP.TwoTone(**base, config="present_pump" if rabi > 0 else "present", pump_rabi0=rabi, pump_detuning=float(x[7]))
            near = OP.raman_pairs(self.model, *s.tones(self.model), smallest=False)["near"]
            if near and near[0]["raman_ratio"] > OP.RAMAN_MAX:
                raise d1.SecularError("%s and %s near two-photon resonance with a Raman coupling %.3g of that of the probe and the control"
                                      % (near[0]["tones"][0], near[0]["tones"][1], near[0]["raman_ratio"]))
            return s
        return PumpedComb(**base, pump_detuning=float(x[7]), pump_rabi0=rabi, pump_line=self.pump_line, pump_return=self.pump_return,
                          pump_follows=self.follows)


def without(x):
    """the coordinates x of a cloud, seven or nine, with the pump off"""
    return np.append(np.asarray(x, float)[:7], [0.0, NONE])


def emptying_rate(problem, x, U_MHz=None):
    """the rates (1/s) at which the pump excites |1,-1>, |1,0> and |1,+1> at the settings x, for an atom at rest where the lattice has the depth
    U_MHz (by default on the axis)"""
    s = problem.settings(x)
    model = problem.model_at(s.B_G)
    tones = [t for t in s.tones(model)[0] if t.name in ("pump laser", "dark-state pump")]
    if not tones:
        return dict.fromkeys(((1, -1), (1, 0), (1, 1)), 0.0)
    t = tones[0]
    p = 1.0 if U_MHz is None else U_MHz / problem.U_MHz
    S = d1.Structure(s.B_G, problem.U_MHz * p, 0.0, t.line or problem.line, "full" if (t.line or problem.line) == "D2" else "diagonal")
    G, out = S.gamma, {}
    for g in ((1, -1), (1, 0), (1, 1)):
        Om = d1.TWO_PI * t.rabi0_MHz * np.sqrt(p) * S.L[t.q][:, S.g[g]]
        D = d1.TWO_PI * (t.f_MHz - (S.Ee - S.Eg[S.g[g]]))
        out[g] = float((G * Om ** 2 / (G ** 2 + 2 * Om ** 2 + 4 * D ** 2)).sum() * 1e6)
    return out


def pump_cycle(line, B_G, U_MHz):
    """what the pump does to an atom of |1,0> or |1,+1> on a line, at weak drive and on resonance with |1,0> -> |1',-1>: rates, the excitation
    of |1,-1>, |1,0> and |1,+1> relative to |1,0>, and for the two pumped sublevels the mean number of pump photons until the atom leaves
    them (photons) and the probability of each sublevel in which it then sits (ends)"""
    S = d1.Structure(B_G, U_MHz, 0.0, line, "full" if line == "D2" else "diagonal")
    names = list(d1.structure.STATES)
    decay = sum(np.abs(S.A[q]) ** 2 for q in (-1, 0, 1))
    decay = decay / decay.sum(axis=1, keepdims=True)                 # from each excited sublevel to each ground one
    f = S.transition_MHz(*OP.PUMPED)
    w = np.abs(S.A[-1]) ** 2 / ((S.gamma / d1.TWO_PI) ** 2 + 4 * (f - (S.Ee[:, None] - S.Eg[None, :])) ** 2)   # excited by ground
    pumped = [names.index(g) for g in ((1, 0), (1, 1))]
    rest = [i for i in range(len(names)) if i not in pumped]
    each = w.sum(axis=0, keepdims=True)
    step = (w / np.where(each > 0, each, 1.0)).T @ decay            # from one ground sublevel to the next, by one pump photon
    visits = np.linalg.inv(np.eye(2) - step[np.ix_(pumped, pumped)])
    ends = visits @ step[np.ix_(pumped, rest)]
    total = w.sum(axis=0) / w[:, pumped[0]].sum()
    return dict(rates={g: float(total[names.index(g)]) for g in ((1, -1), (1, 0), (1, 1))}, photons=[float(v) for v in visits.sum(axis=1)],
                ends=[{names[i]: float(v) for i, v in zip(rest, row)} for row in ends])
