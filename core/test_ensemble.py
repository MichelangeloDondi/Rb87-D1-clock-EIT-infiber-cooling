"""Tests of the trajectories of core.ensemble and core.trajectories on the D2 line: atoms at rest at one distance from the axis against the master
equation of their site, in the block model and in the coherent model with the full tensor light shift, whose jumps carry several sublevels at once.
The start in a mixture of sublevels, and the pump of core.pumping on either line."""
import os
import sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core import cloud, d1, ensemble as EN, manifold as MF, motion as MO, parameters as par, pumping as PU, trajectories as TR
from core.checks import report, finish

X_D2 = np.array([1.4825, -1.38675, -12.059, 85.775, -218.734, -0.45103, 0.0587])
X_D2_PUMP = np.array([1.7194, -1.0642, 24.612, 3.987, -198.247, -0.30103, par.CLOCK_FIELD_G, -4.0, -0.0875])
X_D1 = np.array([1.575, -0.948125, 81.5, 7.775, -956.234, -0.30103, 0.0548])
R_UM, N, M, TIMES_US = 6.0, 10, 400, [100.0, 400.0]


def at_rest(p, x, state=(1, -1)):
    """(<n>, its standard error, the populations of the ground sublevels) of M atoms at rest at R_UM and the same from the master equation"""
    s = p.settings(x)
    site = cloud.Site(p, R_UM)
    L = site.build(s, N, 8)
    rho = L.evolve_quick(site._model.start(L, par.STARTS["default"][1], state=state), TIMES_US[-1], order=8, tol=1e-8)
    master = MF.occupation(L, rho), MF.ground_populations(site._model, MF.internal_populations(L, rho))
    wall, cut = TR.wall_radius_um, TR.OB.cut_radius_um                    # the sites of the axis and of the atom alone
    TR.wall_radius_um, TR.OB.cut_radius_um = (lambda: R_UM + 1e-6), (lambda: R_UM)
    try:
        S = (TR.SlavedSites if p.tensor == "full" else TR.Sites)(p, s, 2, N, 2.0)
    finally:
        TR.wall_radius_um, TR.OB.cut_radius_um = wall, cut
    S.r_wall = wall()
    P = MO.thermal(site.motion, N, par.STARTS["default"][1])
    levels = np.repeat(np.arange(N), np.maximum(1, np.rint(M * P / P.sum()).astype(int)))       # the thermal start without its sampling noise
    k = len(levels)
    r = TR.follow(S, np.tile((R_UM, 0.0), (k, 1)), np.zeros((k, 2)), levels, np.array(TIMES_US), [(1, i) for i in range(k)], moving=False,
                  recoil=False, sublevels=EN.sublevels(state, k, "test"))
    n = r["n"][-1]
    pops = {g: float(r["internal"].reshape(k, -1)[:, b * max(S.n) + i].mean()) for (kind, g), (b, i) in S.where.items() if kind == "ground"}
    return (float(np.nanmean(n)), float(np.nanstd(n) / np.sqrt(k)), pops), master


for name, p, x in (("the D2 line, block model", EN.problem("D2", "diagonal"), X_D2), ("the D2 line, full tensor light shift", EN.problem("D2", "full"), X_D2)):
    (n, e, pops), (n0, pops0) = at_rest(p, x)
    report("%s: %d trajectories at rest at %g um follow the master equation" % (name, M, R_UM), abs(n - n0) < 3.5 * e,
           "<n> %.3f +- %.3f against %.3f after %g us" % (n, e, n0, TIMES_US[-1]))
    worst = max(abs(pops[g] - pops0[g]) for g in pops)
    report("%s: and so do the populations of the ground sublevels" % name, worst < 4 * np.sqrt(0.25 / M), "largest difference %.3f" % worst)
p = EN.problem("D2", "full")                                    # the slaved excited amplitudes against the whole state, on the same random numbers
cld = EN.cloud(100, "slaved", 8)
c = np.arange(0, len(cld), 6)
whole, slaved = (TR.follow(kind(p, p.settings(np.asarray(X_D2, float)), 12, 8, 2.0), cld.pos[c], cld.vel[c], cld.levels[c], np.array([40.0, 400.0]),
                           TR.seeds("default", c, 1, "slaved")) for kind in (TR.CoherentSites, TR.SlavedSites))
gap = np.abs(whole["n"] - slaved["n"])
report("the moving cloud: slaving the excited amplitudes keeps <n> of each trajectory after 40 us within 1e-3, and nearly every photon after 400 us",
       np.nanmedian(gap[0]) < 1e-3 and np.mean(whole["photons"] == slaved["photons"]) > 0.75,
       "median %.1e, %.2f of %d trajectories with equal photon numbers" % (np.nanmedian(gap[0]), np.mean(whole["photons"] == slaved["photons"]), len(c)))
for pump in ("D1", "D2"):
    p = PU.PumpProblem("D1", "laser", pump)
    x = PU.without(X_D1)
    x[7], x[8] = -8.0, -1.0
    (n, e, pops), (n0, pops0) = at_rest(p, x, EN.EVEN)
    report("a pump on the %s line, from an even start: the trajectories follow the master equation" % pump,
           max(abs(pops[g] - pops0[g]) for g in pops) < 4 * np.sqrt(0.25 / M), "|1,-1> %.3f against %.3f" % (pops[(1, -1)], pops0[(1, -1)]))
    rate = PU.emptying_rate(p, x)
    report("the pump on the %s line excites |1,0> far more than |1,-1>" % pump, rate[(1, 0)] > 100 * rate[(1, -1)],
           "%.0f and %.2f per second" % (rate[(1, 0)], rate[(1, -1)]))
p = PU.PumpProblem("D2", "laser", "D2")                           # the pump on the cooling line, with the whole tensor light shift, at the clock field
(n, e, pops), (n0, pops0) = at_rest(p, X_D2_PUMP, EN.EVEN)
report("cooling and pump on the D2 line with the full tensor light shift, from an even start: the trajectories follow the master equation",
       max(abs(pops[g] - pops0[g]) for g in pops) < 4 * np.sqrt(0.25 / M) and abs(n - n0) < 3.5 * e,
       "<n> %.3f +- %.3f against %.3f, |1,-1> %.3f against %.3f" % (n, e, n0, pops[(1, -1)], pops0[(1, -1)]))
q = PU.pump_cycle("D1", 0.0, 0.0)
report("the D1 pump without field and lattice: 12/11 photons empty |1,0>, and one atom in 11 then sits in |1,-1>", abs(q["photons"][0] - 12 / 11) < 1e-3
       and abs(q["ends"][0][(1, -1)] - 1 / 11) < 1e-3, "%.4f photons, %.4f" % (q["photons"][0], q["ends"][0][(1, -1)]))
x = PU.without(X_D1)
x[7], x[8] = -8.0, -1.0
pumps = []
for kind, name in (("laser", "pump laser"), ("eom", "dark-state pump")):
    p = PU.PumpProblem("D1", kind)
    s = p.settings(x)
    pumps.append(next(t for t in s.tones(p.model_at(s.B_G))[0] if t.name == name))
report("the second tone of the EOM and the laser give the same pump", abs(pumps[0].f_MHz - pumps[1].f_MHz) < 1e-6
       and abs(pumps[0].rabi0_MHz / pumps[1].rabi0_MHz - 1) < 1e-9 and pumps[0].q == pumps[1].q == -1 and pumps[0].direction == pumps[1].direction == 1,
       "%.4f and %.4f MHz, reduced Rabi frequencies %.4f and %.4f MHz" % (pumps[0].f_MHz, pumps[1].f_MHz, pumps[0].rabi0_MHz, pumps[1].rabi0_MHz))
for pump in ("D1", "D2"):                                         # the pump in the coherent model of the D2 line, which holds it as the block model does
    out = []
    for tensor in ("diagonal", "full"):
        p = PU.PumpProblem("D2", "laser", pump, tensor=tensor)
        s = p.settings(np.append(np.asarray(X_D2, float)[:6], [3.23, -4.0, 0.0]))
        M = p.model_at(s.B_G)
        with_pump, probe, control = s.tones(M)
        rate = lambda tones: (M.build(tones, probe, control, 4), M.rates_out[(1, 0)])[1]
        out.append(rate(with_pump) - rate(with_pump[:4]))
    # the tensor light shift mixes the sublevels that a pump on the D2 line drives, which changes its rate
    report("cooling on the D2 line, pump on the %s line: the coherent model empties |1,0> at the rate of the block model" % pump,
           abs(out[1] / out[0] - 1) < (0.01 if pump == "D1" else 0.3),
           "%.3g and %.3g per us" % (out[1], out[0]))
rates = {}
for follows in (False, True):                                   # the rate out of |1,0> on the axis and where the lattice has a fifth of its depth
    p = PU.PumpProblem("D1", "laser", follows=follows)
    s = p.settings(np.append(x[:7], [0.0, -0.5]))
    tones = s.tones(p.model_at(s.B_G))[0]
    for depth in (1.0, 0.2):
        S = d1.Structure(s.B_G, p.U_MHz * depth, 0.0, "D1", "diagonal")
        t = next(t for t in s.local(tones, S, np.sqrt(depth)) if t.name == "pump laser")
        Om, D = t.rabi0_MHz * S.a(-1, (1, 0), (1, -1)), t.f_MHz - S.transition_MHz((1, 0), (1, -1))
        rates[follows, depth] = Om ** 2 / ((S.gamma / d1.TWO_PI) ** 2 + 2 * Om ** 2 + 4 * D ** 2)
report("a pump that follows the atoms keeps its rate across the core, and one of one frequency does not",
       abs(rates[True, 0.2] / rates[True, 1.0] - 1) < 1e-3 and rates[False, 0.2] < 0.01 * rates[False, 1.0], "%.3g, %.3g" % (rates[True, 0.2] / rates[True, 1.0], rates[False, 0.2] / rates[False, 1.0]))
for line, x7 in (("D1", X_D1), ("D2", X_D2)):
    four = {}
    for kind in ("laser", "eom"):
        p = PU.PumpProblem(line, kind)
        s = p.settings(PU.without(x7))
        four[kind] = {t.name: t for t in s.tones(p.model_at(s.B_G))[0]}
    names = ("control", "probe", "F = 1 repumper", "F = 2 repumper")
    worst = max(max(abs(four["laser"][n].rabi0_MHz / four["eom"][n].rabi0_MHz - 1), 1e-3 * abs(four["laser"][n].f_MHz - four["eom"][n].f_MHz)) for n in names)
    report("the %s line: the comb of the modulator holds the four tones of the cloud" % line, worst < 1e-3, "largest relative difference %.1e" % worst)
s = EN.sublevels(EN.EVEN, 8000, "test")
share = np.array([s.count(g) for g in d1.structure.STATES]) / len(s)
report("an even start draws the eight sublevels evenly", np.abs(share - 1 / 8).max() < 0.02, "largest departure %.3f" % np.abs(share - 1 / 8).max())
finish()
