"""The checks of chapter 45, on the results that exist: the vector light shift against a closed form, the coupling at an antinode, the places of two sublevels from the full Hamiltonian, a sweep against the formula of Landau and
Zener, a second route to the share of the atoms, and the pages and figures.

    python checks.py
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, HERE)
import numpy as np                                            # noqa: E402
from scipy.optimize import minimize_scalar                    # noqa: E402
import config                                                 # noqa: E402
from core import chapter, lattice_raman as L, optimize as O, product_states as PS, structure as S, trap          # noqa: E402
from core.checks import finish, report                        # noqa: E402
import plots                                                  # noqa: E402
import run                                                    # noqa: E402

d = plots.load()
closed = abs(PS.twist())
report("the vector part over the scalar one is that of the two D lines with their fine structure within two percent", abs(L.kappa() / closed - 1) < 0.02, "%.5f against %.5f" % (L.kappa(), closed))
m, eta = np.abs(L.light(1.0, 10)["raman"]), 2 * L.lamb_dicke()
want = [1 + np.exp(-eta ** 2 / 2), eta * np.exp(-eta ** 2 / 2)]
report("at an antinode the two pairs give 1 + exp(-2 k^2 z0^2) on the carrier and 2 k z0 exp(-2 k^2 z0^2) on the first sideband within two percent", max(abs(m[0, i] / w - 1) for i, w in enumerate(want)) < 0.02,
       "%.4f and %.4f against %.4f and %.4f" % (m[0, 0], m[0, 1], *want))


def beaten(z, phase, beta=2.405, steps=256):
    """the part at the frequency of the modulator of the vector light shift of a lattice whose beam from below carries modulated light with the crossed polarization, from the fields themselves (z in units of 1/k)"""
    t = 2 * np.pi * np.arange(steps) / steps
    x, y = 2 * np.cos(z), np.exp(1j * (z + phase + beta * np.sin(t)))
    return 2 * np.mean(np.imag(np.conj(x) * y) * np.sin(t))


from scipy.special import jv                                  # noqa: E402
gaps = [abs(beaten(z, f) - 2 * jv(1, 2.405) * (np.cos(f) + np.cos(2 * z + f))) for z in (0.0, 0.3, 1.1) for f in (0.0, 0.6, np.pi / 2)]
report("the fields of a modulated lattice beam beat with the strength of Eq. (45.4) within 1e-9", max(gaps) < 1e-9, "%.0e" % max(gaps))


def place_nm(F, mF, angle):
    """the place of the lowest energy of a sublevel, from the whole Hamiltonian of 5S1/2 in the light of two beams whose polarizations stand at the angle"""
    def energy(z):
        phase, a = 4 * np.pi * z / config.TRAP_WAVELENGTH_NM, np.radians(angle)
        light = 0.5 * (1 + np.cos(a) * np.cos(phase))
        config.LATTICE_CIRCULAR = 0.5 * np.sin(a) * np.sin(phase) / light
        E, _, _ = S.eigenstates("5S1/2", 4.1, trap.depth_MHz() * light)
        return E[list(S.STATES).index((F, mF))]
    try:
        return minimize_scalar(energy, bounds=(-30.0, 30.0), method="bounded", options=dict(xatol=1e-5)).x
    finally:
        config.LATTICE_CIRCULAR = 0.0


apart = [abs(place_nm(1, -1, a) - place_nm(2, -2, a)) for a in (30.0, 45.0)]
report("the whole Hamiltonian places |1,-1> and |2,-2> as far apart as Eq. (45.3) within three percent", max(abs(x / L.displacement_nm(a) - 1) for x, a in zip(apart, (30.0, 45.0))) < 0.03,
       "%s nm against %s nm" % (np.round(apart, 3).tolist(), [round(L.displacement_nm(a), 3) for a in (30.0, 45.0)]))


def swept(rabi_kHz, us, first=300.0, last=-300.0):
    """the share that a sweep over the resonance of an atom of two levels at rest moves, from the steps of the pulse itself"""
    c, dt = np.array([1.0, 0.0], complex), run.RC.STEP_US / run.RC.PARTS
    for part in L.Sweep(first, rabi_kHz, us, last, edge=0.05).steps():
        for strong, off in part:
            g = np.hypot(strong, off) + 1e-15
            a, b = np.cos(0.5 * g * dt), -1j * np.sin(0.5 * g * dt) / g
            c = np.array([[a + b * off, b * strong], [b * strong, a - b * off]]) @ c
    return float(abs(c[1]) ** 2)


rabi, us = 6.0, 2000.0
zener = 1 - np.exp(-np.pi ** 2 * rabi ** 2 * 1e-3 * us / 600.0)
report("the sweep moves the share of Landau and Zener within two percent", abs(swept(rabi, us) / zener - 1) < 0.02, "%.4f against %.4f" % (swept(rabi, us), zener))
false = [run.sweep(("light", 10.0, 500.0, 0, run.FIRST, run.LAST, "default", "constant"), radii) for radii in (64, 128)]
report("twice the radii lower the counts of n = 0 to less than half, so that they belong to the model", false[1] < 0.5 * false[0], "%.1e and %.1e" % tuple(false))
if "route" in d:
    rows = d["route"]["rows"]
    report("an atom of two levels on classical orbits gives the shares of the program within five percent", max(abs(r["share"] / r["program"] - 1) for r in rows) < 0.05, ", ".join("%.3f and %.3f" % (r["share"], r["program"]) for r in rows))
if "turned" in d:
    known = {r["name"]: r for r in O.load(run.folder(14), "equal.json")["rows"] if r["extinction_dB"] is None}
    rows = [r for r in d["turned"]["rows"] if r["angle_deg"] == 0]
    report("with parallel polarizations the clouds repeat those of chapter 14 within three standard errors", all(abs(r["n_window"] - known[r["name"]]["n_window"]) < 3 * np.hypot(r["sem_window"], known[r["name"]]["sem_window"]) for r in rows),
           ", ".join("%.4f and %.4f" % (r["n_window"], known[r["name"]]["n_window"]) for r in rows))
if "errors" in d and "sweeps" in d:
    a = next(r["share"] for r in d["sweeps"]["rows"] if (r["power_mW"], r["length_us"], r["level"]) == (*run.BASE, 1))
    b = next(r["share"] for r in d["errors"]["rows"] if (r["off_kHz"], r["start"], r["shape"]) == (0.0, "default", "constant"))
    report("the two stages give one sweep the same share", abs(a - b) < 1e-9, "%.5f and %.5f" % (a, b))
if "limits" in d:
    rng, q = np.random.default_rng(45), d["limits"]
    i, P1 = run.ATOMS.tolist().index(1e5) if 1e5 in run.ATOMS.tolist() else 8, q["P1"]
    c, false = [next(r["share"] for r in d["sweeps"]["rows"] if (r["power_mW"], r["length_us"], r["level"]) == (*run.BASE, n)) for n in (1, 0)]
    b, N = run.LEFT + false, run.ATOMS[i]
    red, off, blue = (rng.binomial(int(s * N), p, 20000) / int(s * N) for s, p in zip(run.SHARES, (c * P1 + b, b, c * (1 - P1) + b)))
    counted = float(np.std((red - off) / blue)) / float(np.mean((red - off) / blue))
    said = np.sqrt(q["rows"]["lattice light, 10 mW"][i] ** 2 - q["moved"] ** 2 - (run.STEADY * b / (c * P1)) ** 2)
    report("the uncertainty of the counting agrees with simulated counts within four percent", abs(counted / said - 1) < 0.04, "%.4f against %.4f" % (counted, said))
chapter.refinement(HERE, plots.page_content())
finish()
