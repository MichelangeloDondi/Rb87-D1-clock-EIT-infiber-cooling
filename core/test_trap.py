"""Tests of core/trap.py: the LP01 mode, the power it carries, the axial frequency from the curvature of the lattice, the Lamb-Dicke
parameter, the bound levels, and the Rabi frequency against the power."""
import os
import sys
import numpy as np
from scipy.integrate import quad
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config  # noqa: E402
from core import trap as T, constants as k
from core.checks import report, finish

w = T.MODE_RADIUS_UM
report("LP01 intensity falls to exp(-2) at the mode radius", abs(T.profile(w) - np.exp(-2)) < 1e-12, "%.3e" % T.profile(w))

a = T.core_radius_um() * 1e-6
P = 2 * np.pi * quad(lambda r: r * T.profile(r * 1e6), 0, a, epsabs=0, epsrel=1e-12)[0] * T.peak_intensity(1.0)
report("the mode carries the power it is given", abs(P - 1.0) < 1e-9, "1 W gives %.12f W" % P)

U = T.depth_MHz() * 1e6 * k.H
kt = 2 * np.pi / (config.TRAP_WAVELENGTH_NM * 1e-9)
h = 1e-11
curv = (-U * np.cos(kt * h) ** 2 + 2 * U - U * np.cos(kt * h) ** 2 - 2 * U * 0) / h ** 2       # second derivative of -U cos^2(kz) at z = 0
nu = np.sqrt(curv / k.MASS) / (2 * np.pi) / 1e3
report("axial frequency from the curvature of -U cos^2(k z)", abs(nu / T.axial_frequency_kHz() - 1) < 1e-6,
       "%.4f kHz against %.4f kHz" % (nu, T.axial_frequency_kHz()))

eta = T.lamb_dicke()
z0 = np.sqrt(k.HBAR / (2 * k.MASS * 2 * np.pi * T.axial_frequency_kHz() * 1e3))
report("Lamb-Dicke parameter k z0", abs(eta - 2 * np.pi / (k.D1["wavelength_nm"] * 1e-9) * z0) < 1e-12, "eta = %.5f" % eta)

n = T.bound_levels()
x = T.depth_MHz() * 1e3 / T.axial_frequency_kHz()
report("bound levels: (n + 1/2) omega_z below the depth", n - 0.5 < x and n + 0.5 >= x, "%d levels, depth / omega_z = %.2f" % (n, x))

om = T.rabi_MHz(1e-6, 0.5)
report("power and Rabi frequency are inverse", abs(T.power_W(om, 0.5) - 1e-6) < 1e-18, "1 uW gives %.4f MHz on a factor 0.5" % om)

report("thermal occupation at 30 uK", abs(T.thermal_occupation(30.0) - 1 / np.expm1(T.axial_frequency_kHz() / (k.KHZ_PER_UK * 30))) < 1e-12,
       "nbar = %.4f" % T.thermal_occupation(30.0))
finish()
