"""The checks of chapter 0: every closed form against the eigenvalues of the non-Hermitian Hamiltonian, the exact identities of the cooling
condition, and the pages and figures (core/chapter.py). One line PASS or FAIL per check.

    python checks.py
"""
import os
import sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)
from core import chapter, optimize, dressed as D          # noqa: E402
from core.checks import report, finish                     # noqa: E402
import plots                                                # noqa: E402

rel = lambda a, b: abs(a / b - 1)
t = optimize.load(plots.RESULTS, "theory.json")
Delta, G = 2 * np.pi * t["Delta_MHz"], 2 * np.pi * t["Gamma_MHz"]
dr = t["dressed"]["check"]
bound = max((G / np.hypot(Delta, 2 * np.pi * c["Omega_MHz"])) ** 2 for c in dr)
worst = max(rel(c["shift_MHz"], D.narrow_shift(Delta, 2 * np.pi * c["Omega_MHz"]) / (2 * np.pi)) for c in dr)
report("light shift of the narrow state, Eq. (0.7), against diagonalization within the secular bound (Gamma / sqrt(Delta^2 + Omega^2))^2",
       worst < 2 * bound, "largest deviation %.1e, bound %.1e" % (worst, bound))
worst = max(max(rel(c["width_plus_MHz"], D.dressed_widths(Delta, 2 * np.pi * c["Omega_MHz"], G)[0] / (2 * np.pi)),
                rel(c["width_minus_MHz"], D.dressed_widths(Delta, 2 * np.pi * c["Omega_MHz"], G)[1] / (2 * np.pi))) for c in dr)
report("widths of the dressed states, Eq. (0.8), against diagonalization within the secular bound (Gamma / sqrt(Delta^2 + Omega^2))^2",
       worst < 2 * bound, "largest deviation %.1e, bound %.1e" % (worst, bound))
f = t["fano"]["check"]
worst = max(rel(c["eigen"], c["closed"]) for c in f if c["closed"] > 0)
report("excitation spectrum, Eq. (0.10), against diagonalization extrapolated to a vanishing probe, within 1e-3", worst < 1e-3,
       "largest deviation %.1e" % worst)
report("the excitation spectrum vanishes on the dark resonance", all(c["eigen"] < 1e-9 for c in f if c["closed"] == 0))
r = t["rates"]["check"]
worst = max(max(rel(c["A_minus"], c["A_minus_closed"]), rel(c["A_plus"], c["A_plus_closed"])) for c in r)
report("cooling and heating rates, Eq. (0.15), against diagonalization with the motion at eta/10 within 1e-3", worst < 1e-3,
       "largest deviation %.1e" % worst)
a = t["rates"]["at_condition"]
report("at the cooling condition the stationary <n> is (Gamma / 4 Delta)^2, Eq. (0.20)", rel(a["n_ss"], t["rates"]["floor"]) < 1e-10,
       "%.12e against %.12e" % (a["n_ss"], t["rates"]["floor"]))
report("at the cooling condition delta_+ = omega_z, Eq. (0.19)", rel(a["shift_kHz"], t["omega_z_kHz"]) < 1e-10)
report("at the cooling condition gamma_+ = Gamma omega_z / (Delta + 2 omega_z), Eq. (0.21)",
       rel(a["width_kHz"], 1e3 * t["Gamma_MHz"] * t["omega_z_kHz"] / (1e3 * t["Delta_MHz"] + 2 * t["omega_z_kHz"])) < 1e-10)
weak = [c for c in t["weak_probe"] if c["ratio"] <= 0.02]
worst = max(max(abs(c["minus"] - 1), abs(c["plus"] - 1)) for c in weak)
report("Eq. (0.16): the rates are (2 eta)^2 times the spectrum at the sidebands, within 1e-3 for r <= 0.02", worst < 1e-3,
       "largest deviation %.1e" % worst)
chapter.pages_and_figures(HERE, plots.page_content())
finish()
