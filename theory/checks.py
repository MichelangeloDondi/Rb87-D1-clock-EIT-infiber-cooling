"""The checks of the theory: every closed form against a computation without its approximations (the stationary state of the master
equation, the eigenvalues of the non-Hermitian Hamiltonian, the diagonalization of core/structure.py, the spectrum of core/spectrum.py), the
exact identities of the cooling condition, and the pages and figures (core/chapter.py). One line PASS or FAIL per check.

    python checks.py
"""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)
from core import beat, chapter, optimize, dressed as D, constants as K               # noqa: E402
from core.checks import report, finish                     # noqa: E402
import plots                                                # noqa: E402

rel = lambda a, b: abs(a / b - 1)
t = optimize.load(plots.RESULTS, "theory.json")
Delta, G = 2 * np.pi * t["Delta_MHz"], 2 * np.pi * t["Gamma_MHz"]

# the two-level atom, Sect. T.2
c = t["two_level"]["check"]
worst = max(rel(q["rate_bloch"], q["rate_closed"]) for q in c)
report("scattering rate of the two-level atom, Eq. (T.3), against the stationary state of its master equation, within 1e-8", worst < 1e-8,
       "largest deviation %.1e" % worst)
far = [q for q in c if abs(q["D_MHz"]) >= 10 * t["Gamma_MHz"]]
worst = max(rel(q["shift_eigen"], q["shift_closed"]) for q in far)
report("light shift of the two-level atom, Eq. (T.2), against the non-Hermitian eigenvalue within (Gamma / D)^2 for |D| >= 10 Gamma",
       all(rel(q["shift_eigen"], q["shift_closed"]) < (t["Gamma_MHz"] / q["D_MHz"]) ** 2 for q in far), "largest deviation %.1e" % worst)
weak = [q for q in far if abs(q["D_MHz"]) >= 100 * t["Gamma_MHz"]]
worst = max(rel(q["width_eigen"], D.scattering_rate(2 * np.pi * q["D_MHz"], 2 * np.pi * q["Omega_MHz"], G) / (2 * np.pi)) for q in weak)
report("far from resonance the width of the light-shifted ground state is the scattering rate, Eq. (A3), within 1e-3", worst < 1e-3,
       "largest deviation %.1e" % worst)
a = t["two_level"]["at_Delta"]
report("the ground state of Table T.1 dressed by the control alone lies omega_z above its bare energy within 1e-3",
       rel(a["shift_kHz"], t["omega_z_kHz"]) < 1e-3, "%.3f kHz against %.3f kHz" % (a["shift_kHz"], t["omega_z_kHz"]))

# the dark state, Sect. T.4
d = t["interference"]
report("the sum of the two paths vanishes at the relative phase pi and is twice either path at 0, Eq. (T.5)",
       np.min(d["total"]) < 1e-9 and abs(d["total"][0] - 2) < 1e-12 and abs(d["phi"][int(np.argmin(d["total"]))] - np.pi) < 1e-2)

# the dressed states and the spectrum, Sects. T.5 and T.6
dr = t["dressed"]["check"]
bound = max((G / np.hypot(Delta, 2 * np.pi * q["Omega_MHz"])) ** 2 for q in dr)
worst = max(rel(q["shift_MHz"], D.narrow_shift(Delta, 2 * np.pi * q["Omega_MHz"]) / (2 * np.pi)) for q in dr)
report("light shift of the narrow state, Eq. (T.10), against diagonalization within the secular bound (Gamma / sqrt(Delta^2 + Omega^2))^2",
       worst < 2 * bound, "largest deviation %.1e, bound %.1e" % (worst, bound))
worst = max(max(rel(q["width_plus_MHz"], D.dressed_widths(Delta, 2 * np.pi * q["Omega_MHz"], G)[0] / (2 * np.pi)),
                rel(q["width_minus_MHz"], D.dressed_widths(Delta, 2 * np.pi * q["Omega_MHz"], G)[1] / (2 * np.pi))) for q in dr)
report("widths of the dressed states, Eq. (T.11), against diagonalization within the secular bound (Gamma / sqrt(Delta^2 + Omega^2))^2",
       worst < 2 * bound, "largest deviation %.1e, bound %.1e" % (worst, bound))
f = t["fano"]["check"]
worst = max(rel(q["eigen"], q["closed"]) for q in f if q["closed"] > 0)
report("excitation spectrum, Eq. (T.13), against diagonalization extrapolated to a vanishing probe, within 1e-3", worst < 1e-3,
       "largest deviation %.1e" % worst)
report("the excitation spectrum vanishes on the dark resonance", all(q["eigen"] < 1e-9 for q in f if q["closed"] == 0))
fz = t["fano"]
narrow = np.array(fz["narrow_re"]) + 1j * np.array(fz["narrow_im"])
broad = np.array(fz["broad_re"]) + 1j * np.array(fz["broad_im"])
report("the two dressed-state amplitudes of Eq. (T.14), stored as 2A/S_0, add up to the spectrum of Eq. (T.13), S/S_0 = -Im(2A/S_0)",
       np.max(np.abs(-np.imag(narrow + broad) - np.array(fz["zoom"]))) < 1e-9 * max(fz["zoom"]))
at0 = fz["at_zero"]
report("at delta = 0 the two amplitudes are equal and opposite, Eq. (T.15)",
       abs(at0["narrow"][0] + at0["broad"][0]) < 1e-12 * abs(at0["narrow"][0]) and abs(at0["narrow"][1] + at0["broad"][1]) < 1e-12 * abs(at0["narrow"][0]))
between = [q for q in f if q["closed"] > 0 and abs(q["delta_MHz"]) <= 1e-3 * t["omega_z_kHz"] + 1e-9]
worst = max(rel(q["form"], q["closed"]) for q in between)
report("the form of Fano, Eq. (T.16), against Eq. (T.13) between the two sidebands within Gamma / Delta, the order of its approximation",
       worst < t["Gamma_MHz"] / t["Delta_MHz"], "largest deviation %.1e" % worst)

# the motion and the rates, Sects. T.8 to T.11
s = t["sidebands"]
report("the dark state has no carrier coupling at any order in eta, Eq. (T.19)", max(s["carrier"]) < 1e-24)
n = np.array(s["n"])
low = n[(n >= 1) & (n <= 3)]
worst = max(rel(s["red"][k], s["red_ld"][k]) for k in low)
report("the first red sideband of the dark state is (2 eta)^2 n to order (2 eta)^2 (2n + 1) for n <= 3, Eq. (T.20)",
       all(rel(s["red"][k], s["red_ld"][k]) < (2 * t["eta"]) ** 2 * (2 * k + 1) for k in low), "largest deviation %.1e" % worst)
dirs = t["directions"]
report("the master equation cools with counter-propagating fields and not with co-propagating ones (Sect. T.8)",
       dirs["counter"]["n_10ms"] < 1e-3 * dirs["nbar"] and rel(dirs["co"]["n_10ms"], dirs["nbar"]) < 1e-2,
       "%.2e and %.3f from %.3f" % (dirs["counter"]["n_10ms"], dirs["co"]["n_10ms"], dirs["nbar"]))
r = t["rates"]["check"]
worst = max(max(rel(q["A_minus"], q["A_minus_closed"]), rel(q["A_plus"], q["A_plus_closed"])) for q in r)
report("cooling and heating rates, Eq. (T.22), against diagonalization with the motion at eta/10 within 1e-3", worst < 1e-3,
       "largest deviation %.1e" % worst)
a = t["rates"]["at_condition"]
report("at the cooling condition the stationary <n> is (Gamma / 4 Delta)^2, Eq. (T.27)", rel(a["n_ss"], t["rates"]["floor"]) < 1e-10,
       "%.12e against %.12e" % (a["n_ss"], t["rates"]["floor"]))
report("at the cooling condition delta_+ = omega_z, Eq. (T.26)", rel(a["shift_kHz"], t["omega_z_kHz"]) < 1e-10)
report("at the cooling condition gamma_+ = Gamma omega_z / (Delta + 2 omega_z), Eq. (T.28)",
       rel(a["width_kHz"], 1e3 * t["Gamma_MHz"] * t["omega_z_kHz"] / (1e3 * t["Delta_MHz"] + 2 * t["omega_z_kHz"])) < 1e-10)
weak = [q for q in t["weak_probe"] if q["ratio"] <= plots.WEAK_RMAX]
worst = max(max(abs(q["minus"] - 1), abs(q["plus"] - 1)) for q in weak)
report("Eq. (T.23): the rates are (2 eta)^2 times the spectrum at the sidebands, within %g for r <= %g" % (plots.WEAK_TOL, plots.WEAK_RMAX),
       worst < plots.WEAK_TOL, "largest deviation %.1e" % worst)

# the D1 line, Sects. T.15 to T.19
z = t["zeeman"]
worst = max(max(z[lv]["breit_rabi_dev_Hz"]) for lv in ("5S1/2", "5P1/2"))
report("the formula of Breit and Rabi, Eq. (T.31), against the diagonalization of core/structure.py within 1e-3 Hz up to 40 G", worst < 1e-3,
       "largest deviation %.1e Hz" % worst)
report("the clock field of Eq. (T.34) against the diagonalization without the lattice light within 1e-4 G",
       abs(z["clock_field_estimate_G"] - z["clock_field_free_G"]) < 1e-4, "%.6f G against %.6f G" % (z["clock_field_estimate_G"], z["clock_field_free_G"]))
dev = np.max(np.abs(np.array(z["clock_expansion_kHz"]) - np.array(z["clock_kHz"])))
report("the clock pair to second order, Eq. (T.33), against the diagonalization within 0.1 kHz up to 8 G", dev < 0.1, "%.2e kHz" % dev)
report("the Lande factors of Eq. (T.32): +-1/2 in 5S1/2 and +-1/6 in 5P1/2 within 1 percent",
       all(abs(abs(x) - 0.5) < 5e-3 for x in z["g_F"]["5S1/2"]) and all(abs(abs(x) - 1 / 6) < 1.7e-3 for x in z["g_F"]["5P1/2"]),
       "%s, %s" % (z["g_F"]["5S1/2"], z["g_F"]["5P1/2"]))
fl = t["field"]
br = fl["branching"]
report("|2',0> decays to the clock pair with the branching ratio 1/3 and leaves it with 2/3 (Sect. T.18)",
       abs(br["1,-1"] + br["2,1"] - 1 / 3) < 1e-12 and abs(sum(br.values()) - 1) < 1e-12)

# the magnetic field, Sects. T.20 to T.24
report("the second pair moves against the clock pair by (g_J - g_I) mu_B / 2h at zero field, Eq. (T.36), within 1e-3",
       rel(fl["slope_kHz_per_G"], fl["linear_kHz_per_G"]) < 1e-3, "%.4f against %.4f kHz/G" % (fl["slope_kHz_per_G"], fl["linear_kHz_per_G"]))
report("the light shift of the second system is 2/3 of that of the clock pair within 1 percent, Eq. (T.37)",
       rel(fl["narrow2_kHz"], 2 / 3 * fl["narrow_kHz"]) < 1e-2, "%.2f against %.2f kHz" % (fl["narrow2_kHz"], fl["narrow_kHz"]))
report("at the field of Eq. (T.38) the narrow resonance of the second system lies on the red sideband: its spectrum there is within 1 percent of S_0",
       fl["S2_red"] > 0.99, "%.4f" % fl["S2_red"])
B = np.array(fl["B_G"])
worst = max(np.max(np.abs(np.array(fl["leaks_first"][key]) - np.array(fl["leaks"][key]))[B <= 30.5]) for key in fl["leaks"])
report("the detunings from the leak transitions to first order in B, Eq. (T.39), against the diagonalization within 0.5 MHz up to 30 G", worst < 0.5,
       "largest deviation %.2f MHz" % worst)
ch = plots.chapter_results()
report("mu_B B = hbar Delta, Eq. (T.40), at the detuning of the optimum at high field of chapter 7, within 5 percent of its field",
       rel(ch["hf_Delta_MHz"] / K.MU_B_MHZ_PER_G, ch["hf_B"]) < 0.05, "%.2f G against %.2f G" % (ch["hf_Delta_MHz"] / K.MU_B_MHZ_PER_G, ch["hf_B"]))

# the four paths, Sects. T.25 to T.27
p = t["paths"]
dp = fl["dipoles"]
report("the couplings through F' = 1 have kappa_c kappa_p = -1 in both Lambda systems (Sect. T.25)",
       all(abs(p["kappa"][name][0] * p["kappa"][name][1] + 1) < 1e-12 for name in ("clock", "second")), "%s" % p["kappa"])
for name in ("clock", "second"):
    q = p[name]
    report("%s system of Fig. T.12: the narrow peak lies on the red sideband" % name, rel(q["narrow_kHz"], p["omega_z_kHz"]) < 1e-6)
    report("%s system of Fig. T.12: the minimum of |A| against Eq. (T.44) within 1e-3, its depth against Eq. (T.46) within 1e-2" % name,
           rel(q["minimum_kHz"], q["closed"]["nu0_kHz"]) < 1e-3 and rel(q["depth"], q["closed"]["depth"]) < 1e-2,
           "%.3f against %.3f kHz, %.4e against %.4e" % (q["minimum_kHz"], q["closed"]["nu0_kHz"], q["depth"], q["closed"]["depth"]))
    report("%s system of Fig. T.12: the height of the narrow peak against Eq. (T.45) within 1e-2, the path zeros within 1 percent of the closed forms"
           % name, rel(q["peak"], q["closed"]["height"]) < 1e-2 and rel(q["zero2_kHz"], q["closed"]["zero2_kHz"]) < 1e-2
           and (name == "second" or rel(q["zero1_kHz"], q["closed"]["zero1_kHz"]) < 1e-2))
    A = np.array(q["path2_re"]) + 1j * np.array(q["path2_im"]) + np.array(q["path1_re"]) + 1j * np.array(q["path1_im"])
    Acl = np.array(q["closed_re"]) + 1j * np.array(q["closed_im"])
    nu = np.array(p["nu_kHz"])
    near = (np.abs(nu) <= 2 * p["omega_z_kHz"]) & (np.abs(nu - q["narrow_kHz"]) > 5 * q["width_kHz"])     # away from the narrow peak, whose
    worst = np.max(np.abs(A[near] - Acl[near])) / np.max(np.abs(A[near]))                                # position Eq. (T.43) gives to 1e-3
    report("%s system of Fig. T.12: the amplitude of Eq. (T.42) against core.spectrum within 2 percent, five widths from the narrow peak" % name,
           worst < 2e-2, "largest deviation %.1e" % worst)
sc = p["scan"]
worst = max(rel(q["minimum_kHz"], q["closed_minimum_kHz"]) for q in sc)
report("over the detuning from 10 MHz to 2 GHz the minimum of |A| agrees with Eq. (T.44) within 1e-3", worst < 1e-3, "largest deviation %.1e" % worst)
worst = max(rel(q["depth"], q["closed_depth"]) for q in sc)
report("over the detuning the depth of the minimum agrees with Eq. (T.46) within 1e-2", worst < 1e-2, "largest deviation %.1e" % worst)
worst = max(rel(q["peak"], q["closed_height"]) for q in sc)
report("over the detuning the height of the narrow peak agrees with Eq. (T.45) within 1e-2", worst < 1e-2, "largest deviation %.1e" % worst)

# the core and two probe tones, Sects. T.29 to T.33
q = optimize.load(plots.RESULTS, "probe_tones.json")
phi = 2 * np.pi * np.arange(64) / 64
for xi in (0.2, 0.7, 1.0):
    field = (1 + xi * np.exp(1j * phi)) ** 2
    weak = np.array(beat.lines(xi, efficiency=1e-8)[0]) * (1 + xi) ** 4
    report("the saturated double pass of Eq. (T.51) at xi = %g tends to the powers of Eq. (T.50) for weak diffraction" % xi, np.allclose(weak, [1, 4 * xi ** 2, xi ** 4], rtol=1e-5, atol=1e-6))
    lines = np.abs(np.fft.fft(field) / 64)[:3] ** 2
    report("the returned field of two drive tones at xi = %g has the powers 1 : 4 xi^2 : xi^4 of Eq. (T.50)" % xi,
           np.allclose(lines, [1, 4 * xi ** 2, xi ** 4]))
for line, e in q["lines"].items():
    r, wz, eps = (np.array(e[k]) for k in ("r_um", "omega_z_kHz", "epsilon_kHz"))
    p_ = np.array(e["light"])                                              # Eq. (T.47) with the Rabi frequency and the detuning on the axis, against the local model
    Dl, Om = np.array(e["Delta_MHz"]), e["Omega_MHz"]
    shift = 1e3 * D.narrow_shift(e["Delta_MHz"][0] + e["stark_MHz"] * (1 - p_), Om * np.sqrt(p_))
    worst = np.max(np.abs(shift - np.array(e["delta_plus_kHz"])))
    report("%s line: the light shift of Eq. (T.47) at the local intensity and detuning against the diagonalization within 2 kHz" % line, worst < 2.0, "%.2f kHz" % worst)
    worst = np.max(np.abs(wz / (wz[0] * np.sqrt(p_)) - 1)[r < 15])
    report("%s line: the axial frequency follows the square root of the depth within 2 percent up to 15 um" % line, worst < 2e-2, "%.1e" % worst)
    for start, s in e["starts"].items():
        report("%s line, %s start: with xi = 0 the estimate is that of one tone" % (line, start), s["best"][0]["xi"] == 0 and rel(s["best"][0]["n"], s["one"]) < 1e-12)

# the stretched pairs, Sects. T.34 to T.37
q = optimize.load(plots.RESULTS, "stretched.json")
report("|2',+2> decays into its three ground sublevels with the shares 1/2, 1/6 and 1/3 of Eq. (T.53) within one percent", np.allclose(
    [q["dipoles"][k] for k in ("1,+1 +1", "2,+1 +1", "2,+2 +0")], [1 / 2, 1 / 6, 1 / 3], rtol=1e-2) and abs(sum(q["dipoles"].values()) - 1) < 1e-9)
t = np.deg2rad(np.array(q["grid_deg"]))
report("the light of a circular beam about a tilted field has the shares of Eq. (T.54)", np.allclose(
    q["shares"]["circular"], np.transpose([(1 + np.cos(t)) ** 2 / 4, (1 - np.cos(t)) ** 2 / 4, np.sin(t) ** 2 / 2]), atol=1e-12))
for r in q["rows"]:
    report("theta = %g deg: <n> of Eq. (T.57) against the master equation of the closed set of sublevels within 30 percent" % r["angle_deg"],
           rel(r["n"], r["closed_set"]["n_10ms"]) < 0.30, "%.2e against %.2e" % (r["n"], r["closed_set"]["n_10ms"]))
mu = 1.3996                                                       # mu_B / h, MHz/G
D = 10 ** q["x"][0]
report("the detunings of the two tones from the transitions that empty |2,+2> and |1,0> follow Eq. (T.59) within 2 MHz up to 60 G", max(
    max(abs(a - (D + mu * B / 2)), abs(b - (D + 2 * mu * B / 3))) for B, a, b in zip(*[q["strong_curve"][k] for k in ("B_G", "detuning_22_MHz", "detuning_10_MHz")])) < 2.0, "%.2f MHz" % max(
    max(abs(a - (D + mu * B / 2)), abs(b - (D + 2 * mu * B / 3))) for B, a, b in zip(*[q["strong_curve"][k] for k in ("B_G", "detuning_22_MHz", "detuning_10_MHz")])))
strong = {r["B_G"]: r for r in q["strong"]}
report("a field against the axis of the light gives the lower <n> at every strength", all(strong[-B]["exact"]["n_10ms"] < strong[B]["exact"]["n_10ms"] for B in (5.0, 10.0, 20.0, 30.0, 40.0, 50.0)))
report("the pairs move with the field at first order as Eq. (T.58) says, within one percent of 1.40 and 2.10 kHz/mG", rel(q["slope_kHz_per_mG"]["1,+1 2,+1"], 1.3996) < 1e-2
       and rel(q["slope_kHz_per_mG"]["1,+1 2,+2"], 2.0994) < 1e-2)

chapter.pages_and_figures(HERE, plots.page_content())
finish()
