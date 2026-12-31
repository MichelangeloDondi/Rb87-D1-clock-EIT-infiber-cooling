"""Tests of core/optics.py, the optics of docs/OPTICS.md, without any evolution: the modulation index and the orders of the EOM, the comb of
two drives against the Bessel products, the present optics against chapter 7's four tones, the split optics against its definition, the
selection rule that keeps |1,-1> dark to the pump through F' = 1, and the detection of near-resonant Raman pairs. Each check is run
on a passing and on a failing input."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import numpy as np
from scipy.special import jv
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core import optics as OP, d1, trap  # noqa: E402
from core.checks import report, finish  # noqa: E402

# the modulation index and the orders
for r in (1e-3, 0.1, 0.5, 2.0):
    b = OP.beta_for(r)
    report("beta_for(%g) gives J1/J0 = %g" % (r, r), abs(jv(1, b) / jv(0, b) / r - 1) < 1e-10, "beta %.6f" % b)
for b in (0.03, 0.3, 1.5, OP.B0):
    L = OP.order_limit(b)
    report("order_limit(%.3f) = %d: |J_L| at or above the floor, every higher order below it" % (b, L),
           abs(jv(L, b)) >= OP.FLOOR and all(abs(jv(m, b)) < OP.FLOOR for m in range(L + 1, L + 30)))

# the comb of two drives: each line fL + m f1 + n f2 with A |J_m(b1) J_n(b2)|, and one drive when b2 = 0
lines = OP.comb(0.0, 1000.0, 0.4, 37.0, 0.2, 2.0, -1, 1, "x")
worst = max(abs(t.rabi0_MHz - 2.0 * abs(jv(round(t.f_MHz / 1000.0), 0.4) * jv(round((t.f_MHz - 1000.0 * round(t.f_MHz / 1000.0)) / 37.0), 0.2)))
            for t in lines)
report("the comb of two drives is the product of the Bessel amplitudes of each line", worst < 1e-12, "largest difference %.1e" % worst)
one = OP.comb(0.0, 1000.0, 0.4, 37.0, 0.0, 2.0, -1, 1, "x")
report("with the second drive at zero the comb is that of one drive", all(abs(t.f_MHz / 1000.0 - round(t.f_MHz / 1000.0)) < 1e-12 for t in one)
       and len(one) == 2 * OP.order_limit(0.4) + 1)

# the present optics are chapter 7's: at chapter 7's optimum the four named tones carry its Rabi frequencies, and the frequencies differ only
# through the light shifts of the further lines in the placement of the probe (below 1 kHz)
x7, _ = OP.chapter7_optimum()
P = OP.OpticsProblem("present")
tones = P.settings(np.array(x7)).tones(P.model)[0]
F = d1.FieldProblem(trap.depth_MHz(), blocks=(d1.CLOCK_F1_BLOCK, d1.SECOND_F1_BLOCK))
seven = {t.name: t for t in F.settings(np.array(x7)).tones(F.model)[0]}
named = {t.name: t for t in tones if t.name in seven}
report("the present optics carry chapter 7's four tones, the same Rabi frequency to 1e-12 and frequency to 1 kHz",
       set(named) == set(seven) and all(abs(named[k].rabi0_MHz / seven[k].rabi0_MHz - 1) < 1e-12 and abs(named[k].f_MHz - seven[k].f_MHz) < 1e-3
                                        and (named[k].q, named[k].direction) == (seven[k].q, seven[k].direction) for k in seven))
s = P.settings(np.array(x7))
m = s.modulators(P.model)
report("the present optics' EOM has the index of the probe over the F = 2 repumper and no second drive at zero pump",
       abs(jv(1, m["beta"]) / jv(0, m["beta"]) - named["probe"].rabi0_MHz / named["F = 2 repumper"].rabi0_MHz) < 1e-12 and m["second_beta"] == 0)

# the pump: at zero Rabi frequency the configuration with the pump is its control; otherwise one sigma- line at |1,0> -> |1',-1>
for config in OP.PUMPED_CONFIGS:
    Q = OP.OpticsProblem(config)
    x = np.array(OP.start_of(config))
    t0 = Q.zero_pump(x).tones(Q.model)[0]
    tc = OP.OpticsProblem(OP.CONTROL_OF[config]).settings(x[:7]).tones(Q.model)[0]
    report("%s at zero pump has the tones of %s" % (config, OP.CONTROL_OF[config]), OP.same_tones(t0, tc) is None, str(OP.same_tones(t0, tc)))
    tp = Q.settings(x).tones(Q.model)[0]
    pump = [t for t in tp if t.name == "dark-state pump"]
    report("%s: one dark-state pump, sigma- forward, on |1,0> -> |1',-1>, at rabi0 %.2f MHz" % (config, OP.PUMP_START),
           len(pump) == 1 and pump[0].q == -1 and pump[0].direction == 1 and abs(pump[0].rabi0_MHz / OP.PUMP_START - 1) < 1e-12
           and abs(pump[0].f_MHz - Q.model.S.transition_MHz(*OP.PUMPED)) < 1e-9)
    # the selection rule: the pump reaches |1,-1> through F' = 2 alone, and a sigma+ pump would empty it through F' = 1 (failing case)
    lv = OP.pump_rates_by_level(Q.model, tp, 1, 0, (1, -1), "dark-state pump")
    wrong = [d1.Tone(t.name, t.f_MHz, +1, t.direction, t.rabi0_MHz) if t.name == "dark-state pump" else t for t in tp]
    lw = OP.pump_rates_by_level(Q.model, wrong, 1, 0, (1, -1), "dark-state pump")
    report("%s: sigma- leaves |1,-1> dark through F' = 1, and a sigma+ pump would not (failing case)" % config,
           set(lv) == {2} and lw.get(1, 0.0) > 100 * lv[2], "%s against %s" % (lv, lw))

# the split optics: the probe is the order +1 of an EOM at the first zero of J0, whose carrier is absent, and the F = 2 repumper is the second
# laser at f_A from the control with the power ratio R
Q = OP.OpticsProblem("split")
s = Q.settings(np.array(x7))
t = {u.name: u for u in s.tones(Q.model)[0]}
rp = t["probe"].rabi0_MHz
report("the split optics: no carrier, the orders +-2 and -1 at J_n(B0)/J1(B0) of the probe, the repumper at f_A with sqrt(R) of the control",
       "backward +0" not in t and abs(jv(0, OP.B0)) < 1e-12
       and all(abs(t["backward %+d" % n].rabi0_MHz / rp - abs(jv(n, OP.B0) / jv(1, OP.B0))) < 1e-12 for n in (-2, -1, 2))
       and abs(t["independent F = 2 repumper"].f_MHz - t["control"].f_MHz - s.aom_MHz) < 1e-9
       and abs(t["independent F = 2 repumper"].rabi0_MHz / t["control"].rabi0_MHz - np.sqrt(s.R)) < 1e-12)
report("the split optics reach R = %g and the present optics stay at R = 0.5" % OP.R_SPLIT_MAX,
       abs(10 ** Q.upper[5] - OP.R_SPLIT_MAX) < 1e-9 and abs(10 ** P.upper[5] - 0.5) < 1e-9)

# a near-resonant Raman pair is found and evaluated: a copy of the probe 10 kHz from it, on the control's sublevel, is a pair as strong as the
# probe and the control, and the build refuses it (failing case)
tones = list(s.tones(Q.model)[0])
pairs = OP.raman_pairs(Q.model, tones, 1, 0)
report("the split optics at chapter 7's settings have no pair within %g MHz of a two-photon resonance" % d1.SECULAR_MIN_MHZ, not pairs["near"])
copy = tones + [d1.Tone("copy", tones[1].f_MHz + 0.01, tones[1].q, tones[1].direction, tones[1].rabi0_MHz)]
near = OP.raman_pairs(Q.model, copy, 1, 0)["near"]
wide = [sorted((p[0], p[1], p[2], p[3], round(p[5], 9)) for p in found) for found in (Q.model.near(copy, 1, 0, 3000.0), [q for q in Q.model.raman_detunings(copy, 1, 0) if abs(q[5]) < 3000.0])]
report("the near pairs found directly are those of the whole list within the same limit (%d pairs)" % len(wide[0]), len(wide[0]) > 1 and wide[0] == wide[1])


class Planted(OP.Split):
    """the split optics with a copy of the probe 10 kHz above it"""
    def tones(self, model, delta_kHz=None):
        tt, p, c = OP.Split.tones(self, model, delta_kHz)
        return tt + [d1.Tone("copy", tt[1].f_MHz + 0.01, tt[1].q, tt[1].direction, tt[1].rabi0_MHz)], p, c


refused = False
try:
    Q.build(Planted(**{f: getattr(s, f) for f in s.__dataclass_fields__}), 2)
except d1.SecularError:
    refused = True
report("failing case: a copy of the probe 10 kHz away is found as a strong pair and the build refuses it",
       near and near[0]["raman_ratio"] > OP.RAMAN_MAX and refused, "%s" % near[:1])
finish()
