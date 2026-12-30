"""The checks of chapter 15: the identities on which the reading of the sidebands rests, the selection rules and the background of the two Raman transitions, the propagation of
the pulse, the variance of the reading, the heating by the noise of the lattice, the stored clouds against those of chapters 11 to 13, and the pages and figures. The first
part needs no result of the study.

    python checks.py
"""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import numpy as np
from scipy.integrate import trapezoid

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, HERE)
from core import chapter                                                     # noqa: E402
from core.checks import report, finish                                      # noqa: E402
from core.raman import (BACKGROUND_POINTS, PULSE_LEVELS, PULSE_STEPS, SAMPLE_KHZ, TAU_US, _levels, areas, beam_ratio, blackman, coupling2, decay_rate, displacement,
                        finite_pulse, moving_pulse, raman_rates, sites, thermal)          # noqa: E402
import plots                                                                # noqa: E402
import run                                                                  # noqa: E402
from core.raman import absorption_count, reach, sample_points               # noqa: E402

# the matrix elements: unitarity of the displacement over a long ladder, symmetry, and the Lamb-Dicke limit
eta = 0.3
report("the couplings out of a level sum to one", abs(coupling2(4, np.arange(200), eta).sum() - 1) < 1e-12)
report("the couplings are symmetric in n and m", abs(coupling2(3, 5, eta) - coupling2(5, 3, eta)) < 1e-15)
report("the first sideband is eta^2 (n + 1) in the Lamb-Dicke limit", abs(coupling2(2, 3, 1e-3) / (1e-6 * 3) - 1) < 1e-5)
# Eq. (2): the ratio of a thermal distribution is q at any eta, and that of another distribution only to order eta^2
for eta in (0.05, 0.22, 0.6):
    red, blue = areas(thermal(0.7, 400), eta)
    report("thermal ratio <n>/(<n> + 1) at eta = %g" % eta, abs(red / blue - 0.7 / 1.7) < 1e-10)
p = np.zeros(400)
p[[0, 2]] = 0.9, 0.1                                               # a mean occupation of 0.2 that is not thermal
for eta, tol in ((0.01, 1e-3), (0.22, 0.1)):
    red, blue = areas(p, eta)
    report("non-thermal ratio within %g of <n>/(<n> + 1) at eta = %g" % (tol, eta), abs(red / blue / (0.2 / 1.2) - 1) < tol)
# Parseval: the area of a line does not depend on its position or on the motion of the resonance during the pulse
f = np.arange(-2000.0, 2000.0, 0.5)
t = np.linspace(0.0, TAU_US, 1601)
w = 0.42 - 0.5 * np.cos(2 * np.pi * t / TAU_US) + 0.08 * np.cos(4 * np.pi * t / TAU_US)
chirp = 2 * np.pi * 1e-3 * 30.0 * np.sin(2 * np.pi * t / 80.0) * 80.0 / (2 * np.pi)          # a resonance moving by 30 kHz
F = trapezoid(w[None, :] * np.exp(2j * np.pi * 1e-3 * f[:, None] * t[None, :] + 1j * chirp[None, :]), t, axis=1)
moving = trapezoid(np.abs(F / trapezoid(w, t)) ** 2, f)
still = trapezoid(blackman(TAU_US, f), f)
report("the area of a line is unchanged by a moving resonance (Parseval)", abs(moving / still - 1) < 1e-3)
report("the Blackman window keeps its side lobes below 1e-5 beyond 3 / tau", blackman(TAU_US, np.arange(3e3 / TAU_US, 1000.0, 0.5)).max() < 1e-5)
# the Raman transition: the hyperfine levels of 5P3/2 against [Steck, Table 5 and Fig. 2], and the two selection rules of the page
d2 = sorted({e[3] for e in _levels() if e[0] > 1})
offset = _levels(hyperfine=0.0)[-1][3]
report("the hyperfine levels of 5P3/2 are those of Steck within 0.05 MHz",
      np.allclose([1e3 * (x - offset) for x in d2], [-302.074, -229.852, -72.911, 193.741], atol=0.05))
with_hf, without_hf = raman_rates(68.0, "clock")["omega_R"], raman_rates(68.0, "clock", hyperfine=0.0)["omega_R"]
report("the clock transition has no coupling without the excited hyperfine splitting", without_hf < 1e-12 * with_hf)
with_fs, without_fs = raman_rates(68.0, "linear")["omega_R"], raman_rates(68.0, "linear", fine=0.0)["omega_R"]
report("the coupling of Delta m = 0 falls below 1e-2 of its value without the fine-structure splitting", without_fs < 1e-2 * with_fs)

s_none = raman_rates(68.0, "linear", hyperfine=0.0, fine=0.0, equal_widths=True)
s_inco = raman_rates(68.0, "linear", hyperfine=0.0, fine=0.0, coherent=False, equal_widths=True)
report("without the excited splittings, and with one width, the coherent scattering into F = 2 falls below 1e-5 of the sum of "
      "probabilities (%.1e, from the measured ratio of the two reduced matrix elements)" % (s_none["s1"] / s_inco["s1"]),
      s_none["s1"] < 1e-5 * s_inco["s1"] and s_none["s2"] < 1e-5 * s_inco["s2"])
near = raman_rates(1.0, "linear")["s1"] / raman_rates(1.0, "linear", coherent=False)["s1"]
report("1 GHz below the line, where one excited level dominates, the two sums agree within 2 percent (ratio %.4f)" % near, abs(near - 1) < 0.02)

def differential(D, name):
    r = raman_rates(D, name)
    return sum(r["shift_gp"][k] - r["shift_g"][k] for k in (0, 1)) / r["omega_R"]
report("sigma+ beams shift the transition by a constant share of Omega_R (vector light shift)",
      abs(differential(1000.0, "sigma") / differential(100.0, "sigma") - 1) < 0.1)
report("crossed linear beams shift it as 1/Delta_R (no vector light shift)",
      abs(differential(1000.0, "linear") / differential(100.0, "linear") - 0.1) < 0.02)
# the beam ratio: at a fixed product of the Rabi frequencies, the scattering s1 O1^2 + s2 O2^2 is least at beam_ratio, also for unequal s
rho = np.geomspace(0.1, 10.0, 20001)
best = rho[np.argmin(1.0 * rho + 9.0 / rho)]                         # s1 = 1, s2 = 9, O1 = (C rho)^(1/2), O2 = (C / rho)^(1/2): O1 / O2 = rho
report("the beam ratio that minimizes the scattering is (s2 / s1)^(1/2) for s2 = 9 s1 (%.4f against %.4f)" % (beam_ratio(1.0, 9.0), best),
      abs(beam_ratio(1.0, 9.0) / best - 1) < 1e-3)
report("the fourth root fails it", abs(9.0 ** 0.25 / best - 1) > 0.1)
# the propagated pulse: the displacement matrix, the weak limit, the area theorem, and the convergence in levels and steps
Dm = displacement(120, 0.22)
report("|<m|D|n>|^2 of displacement equals coupling2", np.allclose(np.abs(Dm[:6, :6]) ** 2, coupling2(*np.meshgrid(np.arange(6), np.arange(6)), 0.22)))
report("the displacement is unitary on the lowest levels of a long ladder", np.allclose((Dm.conj().T @ Dm)[:8, :8], np.eye(8), atol=1e-12))
q, q4 = absorption_count(), absorption_count(photons=2000)      # against the cross section of the clock leg of the probe, one twelfth of that of the closed transition
from tools import estimates                                                  # noqa: E402
report("one atom absorbs twelve times more on the closed transition than on the clock leg of the probe", abs(12 * estimates.absorption("D2", 0.0, 1) / q["share"] - 1) < 0.01,
       "%.4f" % (12 * estimates.absorption("D2", 0.0, 1) / q["share"]))
report("four times the photons halve the noise of the count and quadruple the recoil energy", abs(q["noise"] / q4["noise"] - 2) < 1e-9 and abs(q4["heat"] / q["heat"] - 4) < 1e-9)
E = 299.2 * np.arange(12) - 1.0 * np.arange(12) ** 2                 # an anharmonic site, kHz above its ground level
pn = thermal(0.3, 12)
dl = np.array([-299.2, -240.0, 0.0, 120.0, 297.2, 330.0])
weak = sum(pn[n] * coupling2(n, m, 0.22) * blackman(TAU_US, dl - (E[m] - E[n])) for n in range(12) for m in range(12))
small = finite_pulse(E, 0.22, 0.8, pn, 0.02, dl, levels=12) / ((0.02 / 2) ** 2 * 0.8 ** 2)
report("a weak propagated pulse gives Eq. (1) within 2e-3 (largest deviation %.1e)" % np.max(np.abs(small / weak - 1)),
      np.max(np.abs(small / weak - 1)) < 2e-3)
one = finite_pulse(np.zeros(1), 0.22, 0.8, np.ones(1), 7.3, [0.0], levels=1)[0]
report("one level on resonance follows the area theorem, sin^2(A p exp(-eta^2/2) / 2)",
      abs(one - np.sin(7.3 * 0.8 * np.exp(-0.22 ** 2 / 2) / 2) ** 2) < 1e-9)
ref = finite_pulse(E, 0.22, 1.0, pn, 7.3, dl, levels=12, steps=800)
report("the pulse of area 7.3 changes by less than 1e-4 with 8 instead of 12 levels and 400 instead of 800 steps",
      np.max(np.abs(finite_pulse(E, 0.22, 1.0, pn, 7.3, dl, levels=8, steps=400) - ref)) < 1e-4)
radii, levels_E, p_all, eta_all = sites()                       # of the model of the cloud
held = finite_pulse(levels_E[4], eta_all[4], p_all[4], np.ones(PULSE_LEVELS), 7.3, dl)
worst = np.max(np.abs(moving_pulse(np.full(PULSE_STEPS, radii[4]), 7.3, dl).sum(axis=1) - held))
report("an atom of moving_pulse that does not move has the transfer of finite_pulse (largest difference %.1e)" % worst, worst < 1e-9)
r = run._radii((5.0, 0.0), (0.0, 0.05))
report("the path of an atom through its pulse is that of its middle, forward and backward", abs(0.5 * (r[199] + r[200]) - 5.0) < 1e-3 and np.allclose(r, r[::-1], atol=1e-9))
# the reach: the binomial counts of the points against the variance of reach(), on one thermal site of 1.5 x 10^3 atoms per point
grid = np.arange(-400.0, 400.0, 0.25)
nbar, eta, wz = 0.05, 0.22, 250.0
red1, blue1 = areas(thermal(nbar, 60), eta)
S = 0.5 * (red1 * blackman(TAU_US, grid + wz) + blue1 * blackman(TAU_US, grid - wz))
s = dict(delta_kHz=grid, S=S)
A, f0, N = 7.3, 2e-4, 1500
r = reach(s, A, f0)
pts = np.arange(SAMPLE_KHZ[0], SAMPLE_KHZ[1] + 1e-9, SAMPLE_KHZ[2])
pr, pb = ((A / 2) ** 2 * np.interp(x, grid, S) + f0 for x in (-pts, pts))
rng = np.random.default_rng(1)
trials = 20000
cr, cb = rng.binomial(N, pr, (trials, len(pts))) / N, rng.binomial(N, pb, (trials, len(pts))) / N
c0 = rng.binomial(N, f0, (trials, BACKGROUND_POINTS)).mean(axis=1) / N
R = (cr.sum(1) - len(pts) * c0) / (cb.sum(1) - len(pts) * c0)
spread = np.std(R / (1 - R))
report("the spread of <n>_R over binomial counts is that of reach() within 3 percent (%.4f against %.4f)"
      % (spread, r["sigma_unit"] / N ** 0.5), abs(spread / (r["sigma_unit"] / N ** 0.5) - 1) < 0.03)
shot, sigma = 300, 1.0                                          # five shots of 300 atoms per point, a count noise of 1 atom per shot
rn = reach(s, A, f0, count_var=sigma ** 2 / shot)
noisy = lambda c: c + rng.normal(0.0, sigma * (N / shot) ** 0.5 / N, c.shape)
c0n = noisy(rng.binomial(N, f0, (trials, BACKGROUND_POINTS)) / N).mean(axis=1)
Rn = ((noisy(cr).sum(1) - len(pts) * c0n) / (noisy(cb).sum(1) - len(pts) * c0n))
spread_n = np.std(Rn / (1 - Rn))
report("with a count noise of 1 atom per shot of 300 atoms, the spread is that of reach() within 3 percent (%.4f against %.4f)"
      % (spread_n, rn["sigma_unit"] / N ** 0.5), abs(spread_n / (rn["sigma_unit"] / N ** 0.5) - 1) < 0.03)
report("and that spread is larger than without the noise by more than 10 percent", spread_n > 1.1 * spread)
# the parametric excitation: the rates n -> n +- 2 of the perturbation (epsilon / 2) m w^2 x^2,
# (pi w^2 / 16) S_w(2 w) (n + 1 +- 1)(n +- 1) with S_w = S / 2 pi per unit of angular frequency [Savard 1997], summed over a thermal
# distribution, against Gamma (<n> + 1/2)
nu, S, nbar = 3.0e5, 1e-12, 0.7
w, S_w = 2 * np.pi * nu, S / (2 * np.pi)
n = np.arange(600)
pn = thermal(nbar, 600)
rate = float(np.sum(pn * 2 * np.pi * w ** 2 / 16 * S_w * ((n + 1) * (n + 2) - n * (n - 1))))
report("the rates n -> n +- 2 give d<n>/dt = pi^2 nu^2 S(2 nu) (<n> + 1/2)",
      abs(rate / (np.pi ** 2 * nu ** 2 * S * (nbar + 0.5)) - 1) < 1e-9)
report("the same with nu in rad/s instead of Hz fails", abs(rate / (np.pi ** 2 * w ** 2 * S * (nbar + 0.5)) - 1) > 0.5)
# the shaking of the sites: a classical oscillator x'' = -w^2 (x - x0(t)) with white x0 of one-sided density S gains the energy
# m w^4 S / 4 per unit time, that is m w^3 S / (4 hbar) quanta, over an ensemble of trajectories
w, S, dt, steps, paths = 1.0, 1e-3, 0.01, 5000, 4000
x, v = np.zeros(paths), np.zeros(paths)
noise = np.random.default_rng(2)
for _ in range(steps):
    v += -w ** 2 * (x - noise.normal(0.0, (S / (2 * dt)) ** 0.5, paths)) * dt
    x += v * dt
gain = np.mean(v ** 2 + w ** 2 * x ** 2) / 2 / (steps * dt)
report("white shaking of the sites heats a classical oscillator at m w^4 S_x / 4 within 6 percent (%.4g against %.4g)"
      % (gain, w ** 4 * S / 4), abs(gain / (w ** 4 * S / 4) - 1) < 0.06)
report("the same with S_x per unit of angular frequency fails", abs(gain / (w ** 4 * S / (4 * 2 * np.pi)) - 1) > 0.5)
ts = np.linspace(0.0, 10e-3, 201)
curve = 4.5e-3 + 0.15 * np.exp(-270.0 * ts)
report("decay_rate returns the rate of a single exponential",
      abs(decay_rate(ts, curve, 4.5e-3, (5e-3, 10e-3)) / 270.0 - 1) < 1e-9)
report("decay_rate with n_ss 10 percent high does not",
      abs(decay_rate(ts, curve, 4.95e-3, (5e-3, 10e-3)) / 270.0 - 1) > 0.01)

# the stored results
d = plots.load("design", "clouds", "spectra")
final = {(line, name): q for line, name, q in run.final_clouds()}
report("the stored readings are those of the final clouds of chapters 11 to 13", all(final[r["line"], r["name"]]["n_10ms"] == r["nbar"] for r in d["clouds"]["rows"]) and len(d["clouds"]["rows"]) == len(final))
report("the pulse reads less than <n> of all the atoms in every final cloud", all(r["nbar_R"] < r["nbar"] for r in d["clouds"]["rows"]), ", ".join("%.2f" % (r["nbar_R"] / r["nbar"]) for r in d["clouds"]["rows"]))
x, t = np.array(d["spectra"]["delta_kHz"]), d["spectra"]["transfer"]
for key, line, name in (("D2, second tone, clock field", "D2", "second tone, clock field"), ("D1, no pump, near zero field", "D1", "no pump, near zero field")):
    pts = sample_points()
    red, blue = (np.interp(side * pts, x, t[key]).sum() for side in (-1, 1))
    r = next(r for r in d["clouds"]["rows"] if (r["line"], r["name"]) == (line, name))
    report("%s: the spectrum of Fig. 15.2 at the sample points gives the reading of Fig. 15.3 within 5 percent" % key, abs(red / (blue - red) / r["nbar_R"] - 1) < 0.05, "%.4f against %.4f" % (red / (blue - red), r["nbar_R"]))
chapter.refinement(HERE, plots.page_content())
finish()
