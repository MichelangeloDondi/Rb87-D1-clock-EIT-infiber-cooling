"""Tests of the trajectories of core.ensemble and core.trajectories on the D2 line: atoms at rest at one distance from the axis against the master
equation of their site, in the block model and in the coherent model with the full tensor light shift, whose jumps carry several sublevels at once.
The joint record of the sublevels and the axial levels, the start in a mixture of sublevels, the pump of core.pumping on either line, and the search of the moving cloud on a known valley."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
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
        S = (TR.SlavedSites if p.tensor == "full" or getattr(p, "coherent", False) else TR.Sites)(p, s, 2, N, 2.0)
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
                           TR.seeds("default", c, 1, "slaved"), joint=True) for kind in (TR.CoherentSites, TR.SlavedSites))
gap = np.abs(whole["n"] - slaved["n"])
report("the moving cloud: slaving the excited amplitudes keeps <n> of each trajectory after 40 us within 1e-3, and nearly every photon after 400 us",
       np.nanmedian(gap[0]) < 1e-3 and np.mean(whole["photons"] == slaved["photons"]) > 0.75,
       "median %.1e, %.2f of %d trajectories with equal photon numbers" % (np.nanmedian(gap[0]), np.mean(whole["photons"] == slaved["photons"]), len(c)))
kinds, shapes = [], []                                          # with a step too short for the excited amplitudes to follow, sites_for keeps every eigenvector
for step_us in (2.0, 0.2):
    q = EN._job((p, X_D2, dict(nodes=4, levels=8, step_us=step_us), cld.pos[c[:6]], cld.vel[c[:6]], cld.levels[c[:6]], np.array([4.0]), TR.seeds("default", c[:6], 1, "slaved"), None))
    kinds.append(type(next(iter(TR._SITES.values()))).__name__)
    shapes.append(q["joint"].shape[1:])
report("where the excited amplitudes cannot follow within a step a batch keeps every eigenvector, and its record holds the same eight ground sublevels", kinds == ["SlavedSites", "CoherentSites"]
       and shapes == [(8, 8)] * 2, "%s and %s" % tuple(kinds))
# the joint record: the state of each trajectory resolved in sublevel and axial level at once
kept = np.isfinite(whole["n"][-1])
report("the joint record holds the populations of the sublevels and those of the axial levels, and all of the state",
       np.abs(whole["joint"].sum(axis=2) - whole["internal"][:, 0])[kept].max() < 1e-12 and np.abs(whole["joint"].sum(axis=1) - whole["axial"])[kept].max() < 1e-12
       and np.abs(whole["joint"].sum(axis=(1, 2)) - kept).max() < 1e-12, "%d atoms" % kept.sum())
same = kept & np.isfinite(slaved["n"][-1]) & (whole["photons"] == slaved["photons"])
gap = np.abs(whole["joint"][same, :8] - slaved["joint"][same]).max(axis=(1, 2))      # a few trajectories have drawn another jump by 400 us
share = [r["joint"][same, :8].sum(axis=(1, 2)).mean() for r in (whole, slaved)]
report("the ground amplitudes behind the slaved states have the joint populations of the whole state after 400 us", np.quantile(gap, 0.9) < 1e-2 and abs(share[0] - share[1]) < 1e-4,
       "within %.1e in 90 percent of %d trajectories, %.6f and %.6f of the atoms in the ground level" % (np.quantile(gap, 0.9), same.sum(), *share))
product = whole["internal"][:, 0, :, None] * np.nan_to_num(whole["axial"])[:, None, :]
report("it is not the product of its margins", np.abs(product - whole["joint"])[kept].max() > 1e-3, "largest difference %.1e" % np.abs(product - whole["joint"])[kept].max())


def recorded(psi, block, lost=()):
    """the conditional <n> of the first two ground sublevels of core.ensemble.summary for trajectories in the states psi (sublevels x levels) of the blocks block"""
    m, joint = len(psi), np.abs(np.array(psi, complex)) ** 2
    here = np.array([i not in lost for i in range(m)])
    joint[~here] = 0.0
    n = np.where(here, joint.sum(axis=1) @ np.arange(joint.shape[2]), np.nan)
    one = type("Cloud", (), dict(atom=np.zeros(m, int), weights=np.ones(1), counts=np.array([m]), __len__=lambda self: m))()
    res = dict(n=n[None], window=n, P0=joint.sum(axis=1)[:, 0], R=np.ones(m), joint=joint, block=np.array(block), names=[(1, -1), (2, 1), (1, 0), None],
               lost_us=np.where(here, np.inf, 1.0), cause=np.where(here, 0, 1), photons=np.zeros(m), cpu=0.0)
    return EN.summary(one, res, np.array([1e4]))["ground"]


h = np.sqrt(0.5)
pair = recorded([[[h, 0], [0, h]]] * 4, [0] * 4)                    # (|1,-1; 0> + |2,+1; 1>) / 2^(1/2)
apart = recorded([[[0.5, 0.5], [0.5, 0.5]]] * 4, [0] * 4)
report("a superposition of |1,-1> at n = 0 and |2,+1> at n = 1 has the conditional means 0 and 1, and a product state equal ones",
       abs(pair["1,-1"]["n"]) < 1e-12 and abs(pair["2,+1"]["n"] - 1) < 1e-12 and abs(apart["1,-1"]["n"] - 0.5) < 1e-12 and abs(apart["2,+1"]["n"] - 0.5) < 1e-12,
       "%.3f, %.3f and %.3f, %.3f" % (pair["1,-1"]["n"], pair["2,+1"]["n"], apart["1,-1"]["n"], apart["2,+1"]["n"]))
mixed = recorded([[[0, 1], [0, 0]], [[1, 0], [0, 0]], [[1, 0], [0, 0]]], [0, 1, 0], lost=(2,))     # one atom in each block, and a lost one
report("the record keeps the blocks apart and leaves out a lost atom", mixed["1,-1"] == dict(pop=0.5, n=1.0) and mixed["1,+0"] == dict(pop=0.5, n=0.0) and mixed["2,+1"]["pop"] == 0,
       str({k: v["pop"] for k, v in mixed.items()}))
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
for line, x in (("D1", PU.without(X_D1)), ("D2", X_D2_PUMP)):       # elliptical tones, near zero field without a pump and at the clock field with it
    p = PU.PumpProblem(line, "laser", line, extinction_dB=15.0)
    (n, e, pops), (n0, pops0) = at_rest(p, x)
    report("elliptical tones at 15 dB on the %s line: the trajectories follow the master equation" % line,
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


# the search of the moving cloud, on a valley in place of the trajectories: two problems whose bottoms lie on either side of the common one, noise shared by all points
class Valley:
    def __init__(self, shift):
        self.shift = shift

    def clip(self, y):
        return np.clip(y, -2.0, 2.0)


BOTTOM, NUMERICS = np.array([0.7, -0.4, 0.0]), dict(levels=6, batch=100)
cld = EN.cloud(50, "test", NUMERICS["levels"])
noise = np.random.default_rng(1).normal(size=len(cld))
asked = []


def valley(p, points, count, campaign, pool, numerics=None, keep=False, start="default", state=(1, -1)):
    out = []
    for q, y in points:
        asked.append(np.array(y))
        n = 0.03 * np.exp((y[0] - BOTTOM[0] - q.shift) ** 2 + 2 * (y[1] - BOTTOM[1]) ** 2)
        s = dict(n_window=n, sem_window=0.05 * n, n_10ms=n, lost_10ms=0.0, P0=1 - n, times_us=[1e4])
        out.append((s, dict(window=n * (1 + 0.3 * noise))))
    return out


evaluate, EN.evaluate = EN.evaluate, valley
try:
    found = EN.search_rounds([Valley(-0.1), Valley(0.1)], [-0.6, 0.6, 1.0], [0.3, 0.3, 0.0], (0, 1), 50, "test", None, NUMERICS, limit=8, accepts=lambda y: y[0] < 0.75)
finally:
    EN.evaluate = evaluate
centers = [r["points"][0]["n_window"] for r in found["rounds"]]
report("the search of the moving cloud descends to the bottom of a valley, on the mean over its problems", np.abs(np.array(found["x"])[:2] - BOTTOM[:2]).max() < 0.1 and found["x"][2] == 1.0
       and all(b < a for a, b in zip(centers, centers[1:])), "%s after %d rounds" % (np.round(found["x"], 3).tolist(), len(centers)))
report("and never asks for a point that the model refuses", max(y[0] for y in asked) < 0.75, "largest coordinate %.3f" % max(y[0] for y in asked))
finish()
