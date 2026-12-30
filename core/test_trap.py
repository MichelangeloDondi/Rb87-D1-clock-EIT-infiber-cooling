"""Tests of core/trap.py: the LP01 mode, the power it carries, the axial frequency from the curvature of the lattice, the Lamb-Dicke
parameter, the bound levels, the Rabi frequency against the power, and gravity along a vertical fiber."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config  # noqa: E402
from core import aom, trap as T, constants as k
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
I = T.peak_intensity(aom.power_W("D2", k.D2["gamma_MHz"] / np.sqrt(2)))
report("a tone that saturates the cycling transition of the D2 line has its saturation intensity [Steck, Table 7] on the axis", abs(I / 16.6933 - 1) < 0.01, "%.2f W/m2 against 16.69" % I)

report("thermal occupation at 30 uK", abs(T.thermal_occupation(30.0) - 1 / np.expm1(T.axial_frequency_kHz() / (k.KHZ_PER_UK * 30))) < 1e-12,
       "nbar = %.4f" % T.thermal_occupation(30.0))

# gravity along a vertical fiber: the minimum of the site at z = 0 and the barrier toward the site below, found as the zeros of the derivative
# of -U cos^2(k z) + m g z, against the closed forms of trap.gravity, which hold to first order in m g / (U k) = 3e-5
G = T.gravity()
F = k.MASS * T.STANDARD_GRAVITY
V = lambda z: -U * np.cos(kt * z) ** 2 + F * z
dV = lambda z: U * kt * np.sin(2 * kt * z) + F
zmin = brentq(dV, -0.1 / kt, 0.1 / kt, xtol=1e-24)
zmax = brentq(dV, -(np.pi / 2 + 0.1) / kt, -(np.pi / 2 - 0.1) / kt, xtol=1e-24)
lowering = 1 - (V(zmax) - V(zmin)) / U
report("gravity moves the minimum of a site down by g / omega_z^2", abs(-zmin * 1e12 / G["sag_pm"] - 1) < 1e-6,
       "%.4f pm against %.4f pm" % (-zmin * 1e12, G["sag_pm"]))
report("gravity lowers the barrier toward the site below by m g d / 2", abs(lowering / G["barrier"] - 1) < 1e-4,
       "%.6e against %.6e of the depth" % (lowering, G["barrier"]))
report("the zero-point amplitude of the gravity coupling is that of the Lamb-Dicke parameter",
       abs(G["x0_nm"] * 1e-9 * 2 * np.pi / (k.D1["wavelength_nm"] * 1e-9) / eta - 1) < 1e-12, "x0 = %.3f nm" % G["x0_nm"])

# the collisions of two atoms in one site: the density of one atom at the place of the other against a numerical integral of the product of
# two Gaussian distributions, the mean relative speed against the Maxwell distribution of the relative velocity (reduced mass m / 2), and
# the axial width against its two limits, the ground state and the classical k_B T / m omega_z^2
sr, sz = 6.6e-6, 28e-9
dens = np.prod([quad(lambda x, s=s: (np.exp(-x ** 2 / (2 * s ** 2)) / (np.sqrt(2 * np.pi) * s)) ** 2, -10 * s, 10 * s, epsrel=1e-12)[0]
                for s in (sr, sr, sz)])
report("the pair density of two Gaussian distributions is 1 / (8 pi^(3/2) s_r^2 s_z)", abs(dens * 8 * np.pi ** 1.5 * sr ** 2 * sz - 1) < 1e-9,
       "%.4e m^-3" % dens)
T0, mu = 200e-6, k.MASS / 2
f = lambda v: 4 * np.pi * v ** 2 * (mu / (2 * np.pi * k.KB * T0)) ** 1.5 * np.exp(-mu * v ** 2 / (2 * k.KB * T0))
vmean = quad(lambda v: v * f(v), 0, 5.0, epsrel=1e-12)[0]
report("the mean relative speed is (16 k_B T / pi m)^(1/2)", abs(vmean / np.sqrt(16 * k.KB * T0 / (np.pi * k.MASS)) - 1) < 1e-9,
       "%.4f m/s at 200 uK" % vmean)
t_ground, t_hot = T.pair_collision_time_s(200.0, 0.0), T.pair_collision_time_s(200.0, 1e4)
wz = 2 * np.pi * T.axial_frequency_kHz() * 1e3
sz_ground = np.sqrt(k.HBAR / (2 * k.MASS * wz))
sz_hot = np.sqrt(k.KB * 1e-2 / (k.MASS * wz ** 2))
report("the collision time follows the axial width in both limits", abs(t_hot / t_ground / (sz_hot / sz_ground) - 1) < 1e-3,
       "%.3f s in the ground state, %.3f s in the site at 200/30 uK" % (t_ground, T.pair_collision_time_s(200.0, 30.0)))


# the molasses: the circle of its stated diameter holds its stated fraction of the atoms in the image, by a numerical integral of the
# density integrated along the line of sight, a two-dimensional Gaussian
s = T.molasses_sigma_mm()
inside = quad(lambda r: 2 * np.pi * r * np.exp(-r ** 2 / (2 * s ** 2)) / (2 * np.pi * s ** 2), 0, 0.5 * config.MOLASSES_DIAMETER_MM,
              epsrel=1e-12)[0]
report("the circle of the stated diameter holds the stated fraction of the molasses in its image", abs(inside - config.MOLASSES_FRACTION) < 1e-9,
       "sigma = %.4f mm, %.6f of the atoms within %g mm" % (s, inside, config.MOLASSES_DIAMETER_MM))

from core import cloud  # noqa: E402
a, wall = T.core_radius_um(), cloud.wall_radius_um()
report("the zero of the guided mode lies beyond the wall of the core, where the mode is still %.2g of its intensity on the axis"
       % float(T.profile(wall)), a > wall and float(T.profile(wall)) > 0, "zero at %.3f um, wall at %.2f um" % (a, wall))

finish()
