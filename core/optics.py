"""Optics of the cooling light beyond the four tones of the chapters, for one atom on the fiber axis in the model of chapter 7
(docs/OPTICS.md). Four configurations, each searched over chapter 7's coordinates from chapter 7's optimum:

  present       the optics of chapter 7: one laser, one EOM in the forward beam and the back-reflection through the AOM (R <= 0.5). Every
                line of the EOM above FLOOR of its scale is kept, the four tones of the chapters among them
  present_pump  the present optics with a second radio-frequency tone on the same EOM. Its forward line of orders (0, +1) is the
                dark-state pump: sigma- light on |1,0> -> |1',-1>. No laser is added. The pump's Rabi frequency is an eighth coordinate
  split         the light split before the fiber: the control is the laser shifted by an AOM of SHIFT_MHZ on the forward branch, the probe
                the order +1 of an EOM at the first zero of J0 on the backward branch, and the F = 2 repumper a second laser
                (sigma+, backward). The two branches enter the fiber from its two ends, so that R reaches R_SPLIT_MAX
  split_pump    the split optics with the dark-state pump as one ideal tone, whose Rabi frequency is an eighth coordinate

The dark-state pump. A sigma- tone on F = 1 -> F' = 1 drives |1,0> -> |1',-1> and |1,+1> -> |1',0>. It leaves |1,-1> dark, since F' = 1
has no sublevel m' = -2. The same tone drives |1,-1> -> |2',-2> through F' = 2, 816.66 MHz further, and the model keeps that coupling.
The pump's frequency follows |1,0> -> |1',-1> in the field and the trap light (PUMPED), with the detuning pump_detuning.

An EOM driven by two tones of frequencies f1 and f2 and indices b1 and b2 multiplies the field by exp(i b1 sin 2 pi f1 t + i b2 sin(2 pi f2 t
+ phi)). It carries every line f_L + m f1 + n f2 with the amplitude J_m(b1) J_n(b2) (comb), forward and, shifted by the AOM, backward. The
relative phase phi changes no line's power. Every line other than the probe and the control is treated as an incoherent tone, as the
repumpers of the chapters. A pair of tones near a two-photon resonance is accepted when its Raman coupling is at most RAMAN_MAX of that of
the probe and the control, and refused otherwise (raman_pairs, OpticsProblem.build).

The coordinates are chapter 7's seven (core.d1.FieldProblem): log10 Delta, log10 r, epsilon, delta_eff, f_A, log10 R and B, with B within
+-B_RANGE_G. f_A is the frequency of the F = 2 repumper relative to the control and R its power relative to the control's, as in the present
optics. The two configurations with the pump add log10 of the pump's Rabi frequency rabi0 (MHz), within 1e-3 and 3 MHz. Rabi frequencies
are those of a transition of unit dipole factor (rabi0), as for every tone of core.d1.

Further functions give the tones of the optima under an error of the settings (split_variant, two_tone_variant, with_pump,
with_extinction), the rate at which each tone empties a ground sublevel (pump_rates), and the pairs near a two-photon resonance
(raman_pairs)."""
import json
import os
from dataclasses import dataclass, fields

import numpy as np
from scipy.optimize import brentq
from scipy.special import jv, jn_zeros

from . import d1, places, trap, manifold as MF, threelevel as T

Tone, G1, G2, E0, TWO_PI = d1.Tone, d1.G1, d1.G2, d1.E0, d1.TWO_PI
CONFIGS = ("present", "present_pump", "split", "split_pump")
PUMPED_CONFIGS = ("present_pump", "split_pump")
SPLIT_CONFIGS = ("split", "split_pump")
TWO_TONE_CONFIGS = ("present", "present_pump")
CONTROL_OF = {"present_pump": "present", "split_pump": "split"}     # the matched control of each configuration with the pump: the same
                                                                     # optics without the pump, searched from the same start

B0 = float(jn_zeros(0, 1)[0])            # the first zero of J0, 2.4048
ORDERS = 3                              # the orders |n| <= 3 of the EOM of the split optics are kept (J4(B0)^2 = 0.004)
FLOOR = 1e-3                            # a line of the two-tone EOM below this fraction of its comb's scale amplitude is left out (power 1e-6)
ORDER_CAP = 40                          # the largest order a comb may need; order_limit refuses beyond it
R_SPLIT_MAX = 10.0                      # the largest power of the F = 2 repumper relative to the control in the split optics
RAMAN_MAX = 0.01                        # the largest Raman coupling of a near-resonant pair treated incoherently, relative to the main one
SHIFT_MHZ = 80.0                        # the shift of the AOM of the control branch in the split optics
B_RANGE_G = 50.0
PUMPED = ((1, 0), (1, -1))              # the transition from which the detuning of the dark-state pump is counted, |1,0> -> |1',-1>
PUMP_START = 0.3                        # MHz: rabi0 of the dark-state pump at the start of a search
PUMP_BOUNDS = (-3.0, float(np.log10(3.0)))     # log10 rabi0 of the pump (MHz)
PUMP_STEP, PUMP_TOLERANCE = 0.25, 0.02  # the step and the tolerance of the eighth coordinate in the searches
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHAPTER7_OPTIMUM = os.path.join(places.folder(ROOT, "07_f1_interference"), "results", "optimum.json")


def beta_for(ratio):
    """the modulation index whose first order over carrier, J1/J0, is the given amplitude ratio (0 < beta < B0)"""
    return brentq(lambda b: jv(1, b) / jv(0, b) - ratio, 1e-12, B0 - 1e-9)


def order_limit(b, floor=FLOOR):
    """the order L of a tone of index b beyond which every |J_m(b)| is below floor: J_m(b) falls with m for m > b, so L is the last m at or
    below the first m > b with J_m(b) < floor"""
    m = int(np.floor(b)) + 1
    while abs(jv(m, b)) >= floor:
        m += 1
        if m > ORDER_CAP:
            raise ValueError("a tone of index %.3f needs orders beyond %d" % (b, ORDER_CAP))
    return m - 1


def comb(fL, f1, b1, f2, b2, A, q, direction, label, skip=(), names=None, floor=FLOOR):
    """the lines (m, n) of an EOM driven by two tones about fL, as tones: fL + m f1 + n f2 with rabi0 A |J_m(b1) J_n(b2)|, every line above
    floor times A, those of skip left out (the control or the probe, first in the list of tones); names gives some lines their roles"""
    names = names or {}
    L1, L2 = order_limit(b1, floor), order_limit(b2, floor)
    out = []
    for m in range(-L1, L1 + 1):
        for n in range(-L2, L2 + 1):
            r = A * abs(jv(m, b1) * jv(n, b2))
            if (m, n) not in skip and r > floor * A:
                out.append(Tone(names.get((m, n), "%s (%+d,%+d)" % (label, m, n)), fL + m * f1 + n * f2, q, direction, r))
    return out


def _probe_and_control(s, model, delta_kHz):
    """the frequencies and the rabi0 of the control and the probe: the control at Delta from |2,+1> -> |2',0>, the probe placed so that the
    light-shifted clock states are detuned by delta_eff (iterated three times with the shifts of every tone, as in core.d1.Comb)"""
    S = model.S
    a = S.a                                                    # the dipole factor of g -> e, on either line
    f_c = S.frequency(G2, E0, s.Delta_MHz)
    f_p = S.frequency(G1, E0, s.Delta_MHz + 1e-3 * delta_kHz)
    return f_c, f_p, s.Omega_c / TWO_PI / a(-1, G2, E0), s.Omega_p / TWO_PI / a(1, G1, E0)


def _placed(s, model):
    """the two-photon detuning (kHz) of the bare transitions at which the light-shifted clock states are detuned by delta_eff"""
    delta_kHz = s.delta_eff_kHz
    for _ in range(3):
        s1, s2 = d1.clock_shifts(model, s.tones(model, delta_kHz)[0], 1, 0)
        delta_kHz = s.delta_eff_kHz - (s1 - s2) / TWO_PI * 1e3
    return delta_kHz


@dataclass(frozen=True)
class Split(d1.FieldComb):
    """chapter 7's settings (core.d1.FieldComb) with the split optics: the control the laser shifted by shift (MHz), the probe the order +1
    of an EOM at the first zero of J0 on the backward branch, with its orders |n| <= ORDERS, and the F = 2 repumper a second laser"""
    config: str = "split"
    shift: float = SHIFT_MHZ

    def tones(self, model, delta_kHz=None):
        """(tones, probe index, control index): the control (forward, sigma-) first, the probe (backward, sigma+) second, then every other
        tone of the optics"""
        if delta_kHz is None:
            delta_kHz = _placed(self, model)
        f_c, f_p, rc, rp = _probe_and_control(self, model, delta_kHz)
        return [Tone("control", f_c, -1, 1, rc), Tone("probe", f_p, 1, -1, rp)] + self.others(f_c, f_p, rc, rp), 1, 0

    def others(self, f_c, f_p, rc, rp):
        """the F = 2 repumper of the second laser and the orders of the backward EOM other than the probe; its carrier vanishes at B0"""
        fL = f_c - self.shift                      # the laser, which the AOM shifts up by shift into the control
        fE = f_p - fL                              # the backward EOM, whose order +1 is the probe
        keep = lambda r: r > 1e-9 * max(rc, rp)
        out = [Tone("independent F = 2 repumper", f_c + self.aom_MHz, 1, -1, rc * np.sqrt(self.R))]
        out += [Tone("backward %+d" % n, fL + n * fE, 1, -1, rp / jv(1, B0) * abs(jv(n, B0))) for n in range(-ORDERS, ORDERS + 1)
                if n not in (0, 1)]
        return [t for t in out if keep(t.rabi0_MHz)]

    def modulators(self, model):
        """the EOM, the AOM, the second laser and the pump, for the description"""
        tones, probe, control = self.tones(model)
        f_c, f_p = tones[control].f_MHz, tones[probe].f_MHz
        out = dict(config=self.config, backward_eom_MHz=f_p - f_c + self.shift, backward_beta=B0, forward_aom_MHz=self.shift,
                   repumper_MHz=self.aom_MHz, repumper_power_ratio=self.R)
        pump = [t for t in tones if t.name == "dark-state pump"]
        if pump:
            out.update(pump_MHz=pump[0].f_MHz, pump_rabi0_MHz=pump[0].rabi0_MHz)
        return out


@dataclass(frozen=True)
class Pumped(Split):
    """the split optics with the dark-state pump: rabi0 pump_rabi0 (MHz), detuned by pump_detuning (MHz) from |1,0> -> |1',-1>"""
    pump_rabi0: float = 0.0
    pump_detuning: float = 0.0

    def tones(self, model, delta_kHz=None):
        tones, probe, control = Split.tones(self, model, delta_kHz)
        if self.pump_rabi0 > 0:
            tones = tones + [Tone("dark-state pump", pump_frequency(model, self), -1, 1, self.pump_rabi0)]
        return tones, probe, control


@dataclass(frozen=True)
class TwoTone(Pumped):
    """the present optics, every line of its EOM above floor, with a second tone on the EOM whose forward line (0, +1) is the dark-state pump
    (pump_rabi0 in MHz, 0 for the present optics without it)"""
    floor: float = FLOOR

    def tones(self, model, delta_kHz=None):
        """(tones, probe index, control index), as Split.tones, with the lines of the two-tone EOM"""
        if delta_kHz is None:
            delta_kHz = _placed(self, model)
        f_c, f_p, rc, rp = _probe_and_control(self, model, delta_kHz)
        lines = self.lines(f_c, f_p, rc, rp, pump_frequency(model, self))[0]
        return [Tone("control", f_c, -1, 1, rc), Tone("probe", f_p, 1, -1, rp)] + lines, 1, 0

    def lines(self, f_c, f_p, rc, rp, f_pump):
        """(every line beyond the probe and the control, the modulators): tone 1 at f1 = f_p - f_c - f_A with its index b1 set by the probe
        over the F = 2 repumper, as in the present optics, and tone 2 at f2 = f_pump - f_c with b2 set by the pump over the control"""
        R, fA = self.R, self.aom_MHz
        f1, b1 = f_p - f_c - fA, beta_for(rp / (rc * np.sqrt(R)))
        f2 = f_pump - f_c
        b2 = beta_for(self.pump_rabi0 / rc) if self.pump_rabi0 > 0 else 0.0
        A = rc / (jv(0, b1) * jv(0, b2))
        out = comb(f_c, f1, b1, f2, b2, A, -1, 1, "forward", skip={(0, 0)}, floor=self.floor,
                   names={(1, 0): "F = 1 repumper", (0, 1): "dark-state pump"})
        out += comb(f_c + fA, f1, b1, f2, b2, A * np.sqrt(R), 1, -1, "backward", skip={(1, 0)}, floor=self.floor,
                    names={(0, 0): "F = 2 repumper", (0, 1): "dark-state pump, returned"})
        return out, dict(f1=f1, b1=b1, f2=f2, b2=b2, aom=fA, R=R, carrier_depletion=float(jv(0, b2) ** 2),
                         orders=[order_limit(b1, self.floor), order_limit(b2, self.floor)])

    def modulators(self, model):
        """the EOM's two tones (MHz) and indices, the AOM, the pump line and the carrier's depletion by the second tone"""
        tones, probe, control = self.tones(model)
        f_c, f_p = tones[control].f_MHz, tones[probe].f_MHz
        f_pump = pump_frequency(model, self)
        o = self.lines(f_c, f_p, tones[control].rabi0_MHz, tones[probe].rabi0_MHz, f_pump)[1]
        return dict(config=self.config, eom_MHz=o["f1"], beta=o["b1"], second_tone_MHz=o["f2"], second_beta=o["b2"], aom_MHz=self.aom_MHz,
                    backward_power_ratio=self.R, pump_MHz=f_pump, pump_rabi0_MHz=self.pump_rabi0, carrier_depletion=o["carrier_depletion"],
                    orders=o["orders"], lines=len(tones), floor=self.floor)


def pump_frequency(model, s):
    """the frequency of the dark-state pump: |1,0> -> |1',-1> in the field and the trap light of the model, plus pump_detuning"""
    return model.S.transition_MHz(*PUMPED) + s.pump_detuning


class OpticsProblem(d1.FieldProblem):
    """chapter 7's problem (the field along the axis, the clock and second Lambda systems with the paths through F' = 1) with the tones of a
    configuration (CONFIGS), B within +-B_range_G. The present optics keep R <= 0.5, the split optics R <= R_SPLIT_MAX. The configurations
    with the pump add the eighth coordinate log10 rabi0 of the pump (MHz) within PUMP_BOUNDS. Every tone but the probe and the control is
    incoherent: a pair of them within core.d1.SECULAR_MIN_MHZ of a two-photon resonance is accepted when its Raman coupling (raman_pairs)
    is at most RAMAN_MAX of that of the probe and the control, and refused (core.d1.SecularError) otherwise"""

    def __init__(self, config, B_range_G=B_RANGE_G, shift=SHIFT_MHZ, detuning=0.0, floor=FLOOR):
        if config not in CONFIGS:
            raise ValueError("unknown configuration %s" % config)
        self.config, self.shift, self.pump_detuning, self.floor = config, shift, detuning, floor
        super().__init__(trap.depth_MHz(), blocks=(d1.CLOCK_F1_BLOCK, d1.SECOND_F1_BLOCK))
        self.B_RANGE_G = B_range_G
        self.lower[6], self.upper[6] = -B_range_G, B_range_G
        if config in SPLIT_CONFIGS:
            self.upper[5] = np.log10(R_SPLIT_MAX)
        self.frozen = ()
        self.steps, self.tolerances = list(d1.FieldProblem.steps), list(d1.FieldProblem.tolerances)
        if config in PUMPED_CONFIGS:
            self.steps, self.tolerances = self.steps + [PUMP_STEP], self.tolerances + [PUMP_TOLERANCE]
            self.lower, self.upper = list(self.lower) + [PUMP_BOUNDS[0]], list(self.upper) + [PUMP_BOUNDS[1]]
            self.names = list(d1.FieldProblem.names) + ["log10 rabi0 of the pump (MHz)"]

    def settings(self, x):
        x = np.asarray(x, float)
        D, dk = 10 ** x[0], x[3]
        self.model = self.model_at(x[6], getattr(self, "transverse_G", 0.0))
        base = dict(Delta_MHz=D, placement=T.placement_for(D, dk, x[2]), ratio=10 ** x[1], delta_eff_kHz=dk, aom_MHz=x[4], R=10 ** x[5],
                    B_G=float(x[6]), config=self.config, shift=self.shift)
        rabi = 10 ** float(x[7]) if self.config in PUMPED_CONFIGS else 0.0
        if self.config in TWO_TONE_CONFIGS:
            return TwoTone(**base, pump_rabi0=rabi, pump_detuning=self.pump_detuning, floor=self.floor)
        if self.config == "split_pump":
            return Pumped(**base, pump_rabi0=rabi, pump_detuning=self.pump_detuning)
        return Split(**base)

    def zero_pump(self, x):
        """the settings at the coordinates x with the pump exactly zero: the bounds of the eighth coordinate exclude zero"""
        s = self.settings(x)
        return type(s)(**{f.name: getattr(s, f.name) for f in fields(s) if f.name != "pump_rabi0"}, pump_rabi0=0.0)

    def build(self, s, N=None, nodes=None):
        self.model = self.model_at(s.B_G, getattr(self, "transverse_G", 0.0))
        tones, probe, control = s.tones(self.model)
        near = raman_pairs(self.model, tones, probe, control, smallest=False)["near"]
        if near and near[0]["raman_ratio"] > RAMAN_MAX:
            r = near[0]
            raise d1.SecularError("%s and %s on %s, %s: %.4f MHz from two-photon resonance, Raman coupling %.3g of the probe and control's"
                                  % (r["tones"][0], r["tones"][1], r["ground"][0], r["ground"][1], r["detuning_MHz"], r["raman_ratio"]))
        return self.model.build(tones, probe, control, N, nodes=nodes, secular=False)

    def describe(self, s):
        self.model = self.model_at(s.B_G, getattr(self, "transverse_G", 0.0))
        tones, probe, control = s.tones(self.model)
        s1, s2 = d1.clock_shifts(self.model, tones, probe, control)
        d = dict(config=self.config, Delta_MHz=s.Delta_MHz, placement=s.placement, ratio=s.ratio, delta_eff_kHz=s.delta_eff_kHz,
                 aom_MHz=s.aom_MHz, R=s.R, B_G=s.B_G, Omega_c_MHz=s.Omega_c / TWO_PI, Omega_p_MHz=s.Omega_p / TWO_PI,
                 shift_g1_kHz=s1 / TWO_PI * 1e3, shift_g2_kHz=s2 / TWO_PI * 1e3, optics=s.modulators(self.model))
        d["tones"] = [dict(name=t.name, f_MHz=t.f_MHz, q=t.q, direction=t.direction, rabi0_MHz=t.rabi0_MHz) for t in tones]
        return d


def chapter7_optimum():
    """the coordinates of chapter 7's optimum (the start of every search), with its <n> after 10 ms"""
    with open(CHAPTER7_OPTIMUM, encoding="utf-8") as f:
        o = json.load(f)
    return list(map(float, o["refinement"]["x"])), float(o["n_10ms"])


def start_of(config):
    """the start of a search: chapter 7's optimum, with the pump at PUMP_START for the configurations with the pump"""
    x7 = chapter7_optimum()[0]
    return x7 + ([float(np.log10(PUMP_START))] if config in PUMPED_CONFIGS else [])


def raman_pairs(model, tones, probe, control, limit_MHz=d1.SECULAR_MIN_MHZ, smallest=True):
    """the pairs of couplings that the model treats incoherently (core.d1.Model.raman_detunings) within limit_MHz of a two-photon resonance,
    merged over their common excited sublevels: (tone, tone, g, g', two-photon detuning in MHz, Raman coupling relative to that of the probe
    and the control on the clock pair). The coupling of a pair is sum_e Omega_a Omega_b / (D_a + D_b), the paths through F' = 1 and F' = 2
    added with their signs; the smallest detuning of all incoherent pairs is returned beside the list, unless smallest is False, which looks at the near pairs alone"""
    by = {}
    for j, g, e, Om, D in model.couplings(tones):
        by.setdefault((j, g), {})[e] = (Om, D)
    coupling = lambda a, b: sum(by[a][e][0] * by[b][e][0] / (by[a][e][1] + by[b][e][1]) for e in set(by[a]) & set(by[b]))
    main = abs(coupling((probe, G1), (control, G2)))
    index = {t.name: j for j, t in enumerate(tones)}
    pairs = model.raman_detunings(tones, probe, control) if smallest or limit_MHz > d1.SECULAR_MIN_MHZ else model.near(tones, probe, control)
    least = min((abs(p[-1]) for p in pairs), default=float("inf"))
    near = {}
    for nj, nk, g, g2, e, det in pairs:
        if abs(det) < limit_MHz:
            near[(nj, nk, g, g2)] = det
    out = []
    for (nj, nk, g, g2), det in near.items():
        ratio = abs(coupling((index[nj], g), (index[nk], g2))) / main
        out.append(dict(tones=[nj, nk], ground=[list(g), list(g2)], detuning_MHz=det, raman_ratio=ratio))
    return dict(main_kHz=main / TWO_PI * 1e3, smallest_MHz=least, near=sorted(out, key=lambda r: -r["raman_ratio"]))


def pump_rates(model, tones, probe, control, sublevels):
    """for each given ground sublevel and each tone: the rate (1/s) at which the tone empties the sublevel, Gamma Omega^2 / (Gamma^2 +
    2 Omega^2 + 4 D^2) summed over its excited sublevels, and the light shift (kHz) it gives it, through the couplings that the model
    eliminates (all but the probe and the control in a coherent block), by tone name"""
    held = lambda j, g, e: any(e in blk["excited"] and ((j == probe and g == blk["ground"][0]) or (j == control and g == blk["ground"][1]))
                               for blk in model.coherent)
    rates, shifts = {tuple(g): {} for g in sublevels}, {tuple(g): {} for g in sublevels}
    G = d1.GAMMA
    for j, g, e, Om, D in model.couplings(tones):
        if g in rates and not held(j, g, e):
            den = G ** 2 + 2 * Om ** 2 + 4 * D ** 2
            name = tones[j].name
            rates[g][name] = rates[g].get(name, 0.0) + 1e6 * G * Om ** 2 / den
            shifts[g][name] = shifts[g].get(name, 0.0) + 1e3 * Om ** 2 * D / den / TWO_PI
    return rates, shifts


def pump_rates_by_level(model, tones, probe, control, sublevel, tone):
    """the rate (1/s) at which one tone empties one ground sublevel through each excited hyperfine level F', {F': rate}: for the pump on
    |1,-1>, the leakage through F' = 2 alone, since |1,-1> has no sigma- partner in F' = 1"""
    out = {}
    G = d1.GAMMA
    j = [t.name for t in tones].index(tone)
    for jj, g, e, Om, D in model.couplings(tones):
        if jj == j and tuple(g) == tuple(sublevel):
            out[e[0]] = out.get(e[0], 0.0) + 1e6 * G * Om ** 2 / (G ** 2 + 2 * Om ** 2 + 4 * D ** 2)
    return out


def evaluate(problem, x, populations=True):
    """<n> after 10 ms from the default initial temperature at the coordinates x, the fraction lost, the ground populations and the
    near-resonant pairs; a refusal of the model (core.d1.SecularError) is returned with its message instead of <n>"""
    s = problem.settings(np.asarray(x, float))
    tones, probe, control = s.tones(problem.model)
    out = dict(config=problem.config, x=list(map(float, x)), pairs=raman_pairs(problem.model, tones, probe, control))
    try:
        L = problem.build(s, problem.N)
    except d1.SecularError as err:
        out["refused"] = str(err)
        return out
    xx = L.evolve(problem.initial(L, "default"), [MF.TIME_US], gamma=0.1 * MF.TIME_US)[0]
    out["n_10ms"] = MF.occupation(L, xx)
    out["lost_10ms"] = 1 - float(np.real(L.trace(xx)))
    if populations:
        g = MF.ground_populations(problem.model, MF.internal_populations(L, xx))
        out["ground"] = {"%d,%+d" % k: round(float(v), 5) for k, v in g.items() if v > 1e-4}
    return out


def by_sublevel(problem, L, x):
    """the population of each ground sublevel, normalized to the atoms still trapped, and the <n> of the atoms in it"""
    pops = np.real(L.populations(x))
    total = pops.sum()
    names, i = {}, 0
    for k, blk in enumerate(problem.model.coherent):
        for r, g in enumerate(blk["ground"]):
            names[(k, r)] = g
    for g, b, r in problem.model.layout():
        if b >= len(problem.model.coherent):
            names[(b, r)] = g
    out, n = {}, np.arange(L.N)
    for b, nb in enumerate(MF._blocks(L)):
        block = pops[i:i + nb * L.N].reshape(nb, L.N)
        i += nb * L.N
        for r in range(nb):
            if (b, r) in names:
                p = block[r].sum()
                out["%d,%+d" % names[(b, r)]] = dict(pop=float(p / total), n=float(block[r] @ n / p) if p > 0 else None)
    return out


# the tones of an optimum under an error of its settings --------------------------------------------------------------------------------------
def split_variant(s, tones, E=0.0, orders=None):
    """the split optics with the radio-frequency power of the backward EOM off by the fraction E and its orders |n| <= orders (ORDERS by
    default), the laser power held, so that every line of the EOM is rp / J1(B0) |J_n(B0 (1 + E)^1/2)|. Off the zero of J0 its carrier comes
    back. At E = 0 and ORDERS these are the tones of Split exactly"""
    K = ORDERS if orders is None else orders
    control, probe = tones[0], tones[1]
    f_c, f_p, rc, rp = control.f_MHz, probe.f_MHz, control.rabi0_MHz, probe.rabi0_MHz
    fL = f_c - s.shift
    fE = f_p - fL
    b, A = B0 * np.sqrt(1.0 + E), rp / jv(1, B0)
    keep = lambda r: r > 1e-9 * max(rc, rp)
    lines = [Tone("backward %+d" % n, fL + n * fE, 1, -1, A * abs(jv(n, b))) for n in range(-K, K + 1)
             if n != 1 and (E != 0.0 or n != 0) and keep(A * abs(jv(n, b)))]
    rest = [t for t in tones[2:] if not t.name.startswith("backward ")]
    return [control, Tone("probe", f_p, 1, -1, A * abs(jv(1, b)))] + rest[:1] + lines + rest[1:], 1, 0


def two_tone_variant(s, tones, f_pump, E1=0.0, E2=0.0, floor=None):
    """the present optics with the frequencies of the control and the probe held, the pump line at f_pump and the radio-frequency powers of
    the EOM's two tones off by the fractions E1 (the tone that makes the probe) and E2 (the pump's), the laser power held: A = rc / (J0(b1)
    J0(b2)) at the optimum, every line A |J_m(b1') J_n(b2')| with b' = b (1 + E)^1/2. At E1 = E2 = 0 and the optimum's f_pump these are the
    tones of TwoTone exactly"""
    floor = s.floor if floor is None else floor
    f_c, f_p, rc, rp = tones[0].f_MHz, tones[1].f_MHz, tones[0].rabi0_MHz, tones[1].rabi0_MHz
    R, fA = s.R, s.aom_MHz
    f1, b1 = f_p - f_c - fA, beta_for(rp / (rc * np.sqrt(R)))
    b2 = beta_for(s.pump_rabi0 / rc) if s.pump_rabi0 > 0 else 0.0
    A = rc / (jv(0, b1) * jv(0, b2))
    b1e, b2e, f2 = b1 * np.sqrt(1.0 + E1), b2 * np.sqrt(1.0 + E2), f_pump - f_c
    if E1 == 0.0 and E2 == 0.0:
        control, probe = tones[0], tones[1]
    else:
        control = Tone("control", f_c, -1, 1, A * abs(jv(0, b1e) * jv(0, b2e)))
        probe = Tone("probe", f_p, 1, -1, A * np.sqrt(R) * abs(jv(1, b1e) * jv(0, b2e)))
    lines = comb(f_c, f1, b1e, f2, b2e, A, -1, 1, "forward", skip={(0, 0)}, floor=floor,
                 names={(1, 0): "F = 1 repumper", (0, 1): "dark-state pump"})
    lines += comb(f_c + fA, f1, b1e, f2, b2e, A * np.sqrt(R), 1, -1, "backward", skip={(1, 0)}, floor=floor,
                  names={(0, 0): "F = 2 repumper", (0, 1): "dark-state pump, returned"})
    return [control, probe] + lines, 1, 0


def with_pump(tones, f=None, scale=1.0):
    """the tones of the split optics with the frequency of the dark-state pump set to f (held when None) and its Rabi frequency scaled"""
    return [Tone(t.name, t.f_MHz if f is None else f, t.q, t.direction, t.rabi0_MHz * scale) if t.name == "dark-state pump" else t
            for t in tones]


def with_extinction(tones, db):
    """every tone with its opposite circular polarization added db below it in power, as an incoherent tone"""
    eps = 10 ** (-db / 10)
    return tones + [Tone(t.name + " impurity", t.f_MHz, -t.q, t.direction, t.rabi0_MHz * np.sqrt(eps)) for t in tones]


def same_tones(a, b, f_tol=1e-9, r_tol=1e-12):
    """None when the two lists of tones are equal line by line, else the first difference"""
    if len(a) != len(b):
        return "%d tones against %d" % (len(a), len(b))
    for t, u in zip(sorted(a, key=lambda t: (t.f_MHz, t.direction)), sorted(b, key=lambda t: (t.f_MHz, t.direction))):
        if abs(t.f_MHz - u.f_MHz) > f_tol or t.q != u.q or t.direction != u.direction or abs(t.rabi0_MHz - u.rabi0_MHz) > r_tol * max(
                abs(t.rabi0_MHz), abs(u.rabi0_MHz)):
            return "%s %.9f %+d %+d %.12g against %s %.9f %+d %+d %.12g" % (t.name, t.f_MHz, t.q, t.direction, t.rabi0_MHz, u.name, u.f_MHz,
                                                                         u.q, u.direction, u.rabi0_MHz)
    return None
