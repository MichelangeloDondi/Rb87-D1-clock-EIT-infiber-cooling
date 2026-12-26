"""Estimates of the effects that the study leaves out because they are small, for docs/LIMITATIONS.md: tunneling between the sites, collisions of two
atoms in one site, absorption of the probe along the column of atoms, photons scattered from the lattice, the tensor light shift of the ground level
and the radial force of the cooling light. Beside them the field that would shift the ground sublevels as a circular share of the lattice light does.

    python tools/estimates.py               images/estimates.json
    python tools/estimates.py --self-test   the sum over the excited levels against the shift of the hyperfine interval of core.ground_shift, and the limits"""
import json
import os
import sys

os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import numpy as np                                                 # noqa: E402
from scipy.special import j1, jn_zeros                             # noqa: E402
import config                                                      # noqa: E402
from core import cloud, constants as k, d1, ensemble, places, trap       # noqa: E402

OUT = os.path.join(ROOT, "images", "estimates.json")
ATOMS, TIME_S = 10000, 0.01


def recoil_lattice_kHz():
    return trap.recoil_kHz(config.TRAP_WAVELENGTH_NM)


def tunneling_Hz(depth):
    """J/h of the lowest band of a sinusoidal lattice of the given depth in recoil energies, deep limit: (4/sqrt(pi)) s^(3/4) exp(-2 sqrt(s)) E_r"""
    return 4 / np.sqrt(np.pi) * depth ** 0.75 * np.exp(-2 * np.sqrt(depth)) * recoil_lattice_kHz() * 1e3


def absorption(line, detuning_MHz, atoms=ATOMS):
    """the fraction of the probe that the atoms in |1,-1> would absorb without the control: atoms x (3 lambda^2 / 2 pi) A^2 / area x the Lorentzian at the
    detuning, with A^2 the squared dipole factor of |1,-1> -> |2',0>, normalized so that the decays of each excited sublevel sum to one, and the area
    P / I(0) of the guided mode"""
    q = k.D1 if line == "D1" else k.D2
    S = d1.Structure(0.0, 0.0, 0.0, line)
    a = trap.core_radius_um() * 1e-6
    area = np.pi * a ** 2 * j1(jn_zeros(0, 1)[0]) ** 2
    cross = 3 * (q["wavelength_nm"] * 1e-9) ** 2 / (2 * np.pi) * S.a(1, (1, -1), (2, 0)) ** 2
    return atoms * cross / area / (1 + (2 * detuning_MHz / q["gamma_MHz"]) ** 2)


def lattice_photons(time_s=TIME_S):
    """the photons of the lattice that an atom at an antinode on the axis scatters in the time, from both D lines, and the quanta that they add:
    Gamma_sc = (U / hbar) sum(w Gamma (omega / omega_0)^3 / Delta^2) / sum(w / Delta), with w the squared dipoles and 1/Delta with the
    counter-rotating term. A photon adds E_r / (hbar omega_z) quanta when absorbed and 2/5 of it when emitted"""
    w = 2 * np.pi * k.C / (config.TRAP_WAVELENGTH_NM * 1e-9)
    up = down = 0.0
    for q in (k.D1, k.D2):
        w0, d2 = 2 * np.pi * q["f_Hz"], q["dipole_Cm"] ** 2
        g = 1 / (w0 - w) + 1 / (w0 + w)
        down += d2 * g
        up += d2 * 2 * np.pi * q["gamma_MHz"] * 1e6 * (w / w0) ** 3 * g ** 2
    rate = 2 * np.pi * trap.depth_MHz() * 1e6 * up / down
    return rate * time_s, rate * time_s * 1.4 * recoil_lattice_kHz() / trap.axial_frequency_kHz()


def ground_shifts_kHz(depth_MHz=None, circularity=0.0):
    """the light shift of every ground sublevel in lattice light polarized across the fiber, less that of the center of gravity, from every excited hyperfine
    level of both D lines at its own energy: {sublevel: kHz}. The tensor part comes from the hyperfine splittings of the excited levels alone. circularity is the
    difference of the shares of sigma+ and sigma- light, the Stokes parameter S3 / S0, which adds a vector part"""
    depth = trap.depth_MHz() if depth_MHz is None else depth_MHz
    w = k.C / (config.TRAP_WAVELENGTH_NM * 1e-9)
    total, center, names = 0.0, 0.0, None
    for line, q in (("D1", k.D1), ("D2", k.D2)):
        S = d1.Structure(1e-6, 0.0, 0.0, line)
        names = S.g
        f = q["f_Hz"] + 1e6 * (S.Ee[:, None] - S.Eg[None, :])
        up, down = (0.5 * (1 + s * circularity) * np.abs(S.A[s]) ** 2 for s in (1, -1))         # light along x is half sigma+ and half sigma-
        strength = up + down
        total = total + (strength / (f - w)).sum(axis=0)
        total = total + (0.5 * ((1 - circularity) * np.abs(S.A[1]) ** 2 + (1 + circularity) * np.abs(S.A[-1]) ** 2) / (f + w)).sum(axis=0)     # emission first: the
                                                                              # conjugate field, whose circular components are exchanged
        center += strength.sum(axis=0).mean() * (1 / (q["f_Hz"] - w) + 1 / (q["f_Hz"] + w))
    return {g: float(-1e3 * depth * (total[i] / center - 1)) for g, i in names.items()}


def vector_field_mG(circularity=0.01):
    """the field along the fiber that shifts |2,+2> against |2,-2> as the vector light shift of the lattice light of this circularity at an antinode on the axis"""
    g = ground_shifts_kHz(circularity=circularity)
    return 0.5 * abs(g[(2, 2)] - g[(2, -2)]) / k.MU_B_MHZ_PER_G


def light_force():
    """the largest ratio of the radial force of the cooling light on an atom in |1,-1> to that of the lattice at the optimum of chapter 10: the light
    shift of |1,-1> against the depth, since both follow the intensity profile"""
    x = json.load(open(os.path.join(places.folder(ROOT, "10_trajectories"), "results", "optimum.json"), encoding="utf-8"))["refinement"]["x"]
    p = ensemble.problem("D1")
    s = p.settings(np.array(x, float))
    M = p.model_at(s.B_G)
    return abs(d1.clock_shifts(M, *s.tones(M))[0]) / d1.TWO_PI / trap.depth_MHz()


def compute():
    s = trap.depth_MHz() * 1e3 / recoil_lattice_kHz()
    g = ground_shifts_kHz()
    mean = {F: np.mean([v for (f, m), v in g.items() if f == F]) for F in (1, 2)}
    photons, quanta = lattice_photons()
    return dict(depth_Er=s, tunneling_axis_Hz=tunneling_Hz(s), tunneling_cut_Hz=tunneling_Hz(s * cloud.PROFILE_MIN),
                collision_time_s=[trap.pair_collision_time_s(*T) for T in ((200.0, 30.0), (200.0, 0.0))],
                atoms=ATOMS, absorption={line: absorption(line, D) for line, D in (("D1", 37.6), ("D2", 21.9))},
                lattice_photons=photons, lattice_quanta=quanta, hyperfine_kHz=mean[2] - mean[1],
                tensor_Hz=1e3 * max(abs(v - mean[f]) for (f, m), v in g.items()), light_force=light_force(), vector_mG=vector_field_mG())


if __name__ == "__main__":
    q = compute()
    if "--self-test" in sys.argv:
        from core.checks import report, finish
        from core import ground_shift
        apart = -1e3 * trap.depth_MHz() * ground_shift.effects(config.TRAP_WAVELENGTH_NM)[1]          # the dipole elements held, as in the sum here
        report("the sum over the excited hyperfine levels gives the shift of the hyperfine interval of core.ground_shift with equal dipole elements within 5 percent",
               abs(q["hyperfine_kHz"] / apart - 1) < 0.05, "%.3f against %.3f kHz" % (q["hyperfine_kHz"], apart))
        report("an atom absorbs less at the detuning of the probe than on resonance", q["absorption"]["D1"] < 0.01 * absorption("D1", 0.0))
        report("the clock leg of the probe has the cross section (3 lambda^2 / 2 pi) / 12 on both lines", all(abs(
            absorption(line, 0.0, 1) * np.pi * (trap.core_radius_um() * 1e-6) ** 2 * j1(jn_zeros(0, 1)[0]) ** 2
            / (3 * (l["wavelength_nm"] * 1e-9) ** 2 / (2 * np.pi)) * 12 - 1) < 0.01 for line, l in (("D1", k.D1), ("D2", k.D2))))
        report("tunneling falls with the depth", q["tunneling_axis_Hz"] < q["tunneling_cut_Hz"] < 1e-9)
        w, f1, f2 = (k.C / (config.TRAP_WAVELENGTH_NM * 1e-9), k.D1["f_Hz"], k.D2["f_Hz"])        # the closed form with equal reduced dipoles of the two lines
        ratio = w * (1 / (f2 ** 2 - w ** 2) - 1 / (f1 ** 2 - w ** 2)) / (2 * f2 / (f2 ** 2 - w ** 2) + f1 / (f1 ** 2 - w ** 2))
        closed = 0.01 * abs(ratio) * 1e3 * trap.depth_MHz() / k.MU_B_MHZ_PER_G
        report("the vector light shift agrees with its closed form far from both lines", abs(q["vector_mG"] / closed - 1) < 0.05, "%.3f against %.3f mG" % (q["vector_mG"], closed))
        shifts, linear = ground_shifts_kHz(circularity=0.01), ground_shifts_kHz()
        worst = max(abs(shifts[g] - linear[g] - np.sign(shifts[(2, 2)] - linear[(2, 2)]) * q["vector_mG"] * k.MU_B_MHZ_PER_G * (0.5 if g[0] == 2 else -0.5) * g[1]) for g in shifts)
        report("it shifts every ground sublevel as a field along the fiber does, with g_F = +-1/2", worst < 0.01 * q["vector_mG"] * k.MU_B_MHZ_PER_G, "within %.1e kHz" % worst)
        finish()
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        json.dump(q, f, indent=1)
        f.write("\n")
    print(json.dumps(q, indent=1))
