"""The photons scattered from the lattice (core.lattice_photons) against their closed forms: the shares of the spin, the number of photons, and the axial and the radial energy that they give
to atoms at rest in the dark.

    python core/test_lattice_photons.py"""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
from dataclasses import replace

import numpy as np
from scipy.linalg import expm

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config                                                      # noqa: E402
from core import clouds as CL, orbits as OB, polarizability as PZ, structure, trajectories as TR, trap          # noqa: E402
from core.checks import finish, report                             # noqa: E402
from core.lattice_photons import LatticePhotons, spin_shares       # noqa: E402

z, y = spin_shares()
report("each dipole of the spin leads somewhere", max(abs(z.sum(axis=0) - 1).max(), abs(y.sum(axis=0) - 1).max()) < 1e-12)
m = np.array([g[1] for g in structure.STATES])
report("sigma_z keeps m, and sigma_y changes it by one", z[m[:, None] != m[None, :]].max() < 1e-12 and y[abs(m[:, None] - m[None, :]) != 1].max() < 1e-12)
i, f = structure.STATES.index((1, -1)), structure.STATES.index((2, -1))
report("sigma_z takes |1,-1> to |2,-1> at the share 3/4", abs(z[f, i] - 0.75) < 1e-12, "%.4f" % z[f, i])

dark = CL.altered("D1", lambda t: replace(t, rabi0_MHz=1e-9 * t.rabi0_MHz), [0.0])
sites = TR.sites_for(dark, CL.design("D1"), 8, 12, 1.0)
M, T_us = 4000, 1000.0
rate, change = PZ.scattering(config.TRAP_WAVELENGTH_NM, trap.depth_MHz())
S00 = float(sites.nodes[0]["S"][0, 0])


def follow(photons):
    sites.lattice_photons = photons
    try:
        return TR.follow(sites, np.zeros((M, 2)), np.zeros((M, 2)), np.zeros(M, int), np.array([T_us]), [(1, k) for k in range(M)])
    finally:
        sites.lattice_photons = None


photons = LatticePhotons((1, 2), 1.0 / (1e-6 * rate * T_us))       # one photon per atom at the antinode
r = follow(photons)
expected = M * (1 - S00)
report("the atoms scatter at the rate of the antinode times <cos^2>, within three standard errors", abs(photons.count - expected) < 3 * np.sqrt(expected), "%d and %.0f" % (photons.count, expected))
eta2 = sites.nodes[0]["motion"].eta_t ** 2
gain = float(np.nanmean(r["n"][0])) * M / photons.count
report("a photon adds 2/5 of the square of the Lamb-Dicke parameter to the axial occupation, within 15 percent", abs(gain / (0.4 * eta2) - 1) < 0.15, "%.2e and %.2e" % (gain, 0.4 * eta2))
speed2 = photons.speed ** 2 * 0.6                                   # <1 - u^2> = 3/5
vel = float(np.nanmean(r["E"][0])) * M / photons.count
report("and 3/5 of the recoil energy to the radial motion, within 5 percent", abs(vel / (0.5 * OB.KIN * speed2) - 1) < 0.05, "%.4f and %.4f uK" % (vel, 0.5 * OB.KIN * speed2))

photons = LatticePhotons((1, 3), 0.25 / (1e-6 * rate * T_us))       # a quarter of a photon per atom, each through the spin
photons.rate, base = None, PZ.scattering
PZ.scattering = lambda nm, U: (base(nm, U)[0],) * 2
try:
    r = follow(photons)
finally:
    PZ.scattering = base
b, k = sites.where[("ground", (2, -1))]
share, once = float(r["internal"][:, b, k].sum() / M), 0.5 * (z + y)            # Poisson numbers of photons, 1/4 on average, each a step of a Markov chain
expected = expm(0.25 * (1 - S00) * (once - np.eye(len(once))))[f, i]
report("through the spin the atoms leave |1,-1> for |2,-1> as a chain of random steps, within three standard errors", abs(share - expected) < 3 * np.sqrt(expected / M), "%.4f and %.4f" % (share, expected))
finish()
