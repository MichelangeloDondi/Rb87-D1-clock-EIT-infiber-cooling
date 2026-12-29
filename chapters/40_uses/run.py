"""The computations of chapter 40. Each stage writes a file in results/, which plots.py and checks.py read:

    python run.py release    results/release.json    the axial velocities of the atoms after the lattice is switched off or lowered slowly, for the cloud as loaded and after the cooling, the share that a pulse of
                                                     two photons from both sides transfers against its duration, and the atoms that stay while one of the two beams is turned down
    python run.py sensing    results/sensing.json    the atoms that a rate of heating needs to be seen, the noise of the lattice that this rate stands for, and the smallest rate against the number of atoms with their collisions
    python run.py merit      results/merit.json      the figures of merit against the mean axial occupation of a thermal cloud: the share that a pulse transfers and the smallest rate of heating,
                                                     and the largest efficiency of a memory against the number of atoms
    python run.py headline   results/headline.json   the number that the first page quotes

Every stage takes about a minute or less."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
import numpy as np                                                 # noqa: E402
from scipy.special import eval_hermite, gammaln                    # noqa: E402
import config                                                      # noqa: E402
from core import cloud, constants as k, motion as MO, optimize as O, orbits as OB, parameters as par, storage as ST, trap          # noqa: E402

RESULTS, OTHERS = os.path.join(HERE, "results"), os.path.dirname(HERE)
ATOMS = 4000
V_LATTICE = k.H / (k.MASS * config.TRAP_WAVELENGTH_NM * 1e-9)      # the recoil velocity of a photon of the lattice (m/s)
G = 9.80665
PURITY_DB = 20.0                                                   # the extinction ratio of the light that cooled the atoms
PULSE_US, WAIT_MS, COUNTED = 20.0, 100.0, 1e4                      # of the stage merit: the pulse of the interferometer, the wait before the second reading, and the atoms of one run


def cooled_levels(extinction_dB=PURITY_DB):
    """the populations of the axial levels of the design to build now after 10 ms at the given extinction ratio of the light (chapter 14): that of the ground level and a geometric tail with the mean <n> of the cloud"""
    q = next(r for r in O.load(os.path.join(OTHERS, "14_polarization", "results"), "equal.json")["rows"] if r["name"] == "D2 clock, EOM" and r["extinction_dB"] == extinction_dB)
    out, n = 1 - q["P0"], q["n_window"]
    r = max(1 - out / n, 0.0)                                      # sum_{j >= 1} j out (1 - r) r^(j - 1) = out / (1 - r)
    P = np.array([1 - out] + [out * (1 - r) * r ** (j - 1) for j in range(1, 12)])
    return P / P.sum()


def velocities(P_of_atom, r_um, v):
    """the density (s/m) of the axial velocity v (m/s) after a sudden switch-off, the mean over the atoms at the distances r_um with the populations P_of_atom (atoms x levels) of their harmonic sites"""
    w = 2 * np.pi * 1e3 * trap.axial_frequency_kHz() * np.sqrt(np.asarray(trap.profile(r_um)))
    v0 = np.sqrt(k.HBAR * w / k.MASS)                              # the scale of the oscillator: |phi_n(v)|^2 = H_n(v / v0)^2 exp(-(v / v0)^2) / (2^n n! pi^(1/2) v0)
    out = np.zeros_like(v)
    for n in range(P_of_atom.shape[1]):
        weight = P_of_atom[:, n]
        if weight.max() < 1e-6:
            continue
        x = v[None, :] / v0[:, None]
        log = -x ** 2 - (n * np.log(2) + gammaln(n + 1) + 0.5 * np.log(np.pi))
        out += ((weight / v0)[:, None] * eval_hermite(n, x) ** 2 * np.exp(log)).mean(axis=0)
    return out


def zones(P, v):
    """the density of the axial velocity after the lattice is lowered slowly: the level n fills the Brillouin zone n + 1, between n and n + 1 recoils of a photon of the lattice on both sides"""
    j = np.floor(np.abs(v) / V_LATTICE).astype(int)
    return np.where(j < len(P), np.append(P, 0.0)[np.minimum(j, len(P))], 0.0) / (2 * V_LATTICE)


def transferred(density, v, tau_us, wavelength_nm=780.241):
    """the share of the atoms that a pi pulse of the duration tau transfers, for two photons from both sides on resonance with the atoms at rest"""
    delta, omega = 4 * np.pi / (wavelength_nm * 1e-9) * v, np.pi / (tau_us * 1e-6)
    q = np.sqrt(omega ** 2 + delta ** 2)
    return float(np.sum(density * omega ** 2 / q ** 2 * np.sin(0.5 * q * tau_us * 1e-6) ** 2) * (v[1] - v[0]))


def lowered(final, ramp_ms, hold_ms=5.0, count=2000):
    """the share of the atoms that stay in the guide while the depth across the core falls smoothly to final times its value within ramp_ms, and the ratio of the radial temperatures"""
    pos, vel, _ = ST.thermal_atoms("default", count)
    wall, dt, lost = cloud.wall_radius_um(), 1.0, np.zeros(count, bool)
    s = lambda t: final if t >= ramp_ms * 1e3 else (1 - (1 - np.sqrt(final)) * (3 * (t / (1e3 * ramp_ms)) ** 2 - 2 * (t / (1e3 * ramp_ms)) ** 3)) ** 2
    acc, before = OB.acceleration(pos), 0.5 * (vel ** 2).sum(axis=1).mean()
    for i in range(int((ramp_ms + hold_ms) * 1e3)):
        vel += 0.5 * dt * acc
        pos += dt * vel
        acc = s(i + 1.0) * OB.acceleration(pos)
        vel += 0.5 * dt * acc
        lost |= np.hypot(pos[:, 0], pos[:, 1]) > wall
    return float(1 - lost.mean()), float(0.5 * (vel[~lost] ** 2).sum(axis=1).mean() / before)


def release():
    pos, _, rng = ST.thermal_atoms("default", 600)
    r = np.hypot(pos[:, 0], pos[:, 1])
    levels = 14
    loaded = np.zeros((len(r), levels))
    for i, x in enumerate(r):
        site = MO.Lattice(config.TRAP_POWER_W * float(trap.profile(x)))
        p = MO.thermal(site, min(levels, site.bound), par.STARTS["default"][1])
        loaded[i, :len(p)] = p
    P = cooled_levels()
    cold = np.tile(np.pad(P, (0, levels - len(P))), (len(r), 1))
    v = np.linspace(-0.4, 0.4, 32001)
    thermal = lambda T_uK: np.exp(-0.5 * k.MASS * v ** 2 / (k.KB * T_uK * 1e-6)) / np.sqrt(2 * np.pi * k.KB * T_uK * 1e-6 / k.MASS)
    cases = {"as loaded, sudden": velocities(loaded, r, v), "as loaded, lowered": zones(loaded.mean(axis=0), v), "cooled, sudden": velocities(cold, r, v), "cooled, lowered": zones(P, v), "1.1 uK": thermal(1.1)}
    taus, out, dv = np.geomspace(1.0, 1000.0, 61), {}, v[1] - v[0]
    for name, f in cases.items():
        rms = float(np.sqrt(np.sum(f * v ** 2) * dv / (np.sum(f) * dv)))
        at = np.arange(0, len(v), 20)
        out[name] = dict(norm=float(np.sum(f) * dv), rms_mm_s=1e3 * rms, T_uK=1e6 * k.MASS * rms ** 2 / k.KB, transferred=[transferred(f, v, t) for t in taus], v_mm_s=(1e3 * v[at]).tolist(), density=f[at].tolist())
        print("%-20s rms %.2f mm/s, %.3f uK, a pulse of 20 us transfers %.3f" % (name, out[name]["rms_mm_s"], out[name]["T_uK"], np.interp(20.0, taus, out[name]["transferred"])), flush=True)
    # both beams of the pulse have the profile p of the mode, so that the Rabi frequency of an atom follows p at its place: the best share over the power, for atoms at rest along the fiber
    p = np.asarray(trap.profile(r))
    across = float(max(np.mean(np.sin(0.5 * np.pi * p / q) ** 2) for q in np.linspace(0.3, 1.2, 181)))
    print("a pulse in the mode moves at most %.3f of the atoms on their orbits" % across, flush=True)
    guide = []
    for final, ramp in ((0.25, 1.0), (0.25, 5.0), (0.25, 10.0), (0.5, 5.0), (0.1, 5.0), (0.1, 10.0)):
        kept, ratio = lowered(final, ramp)
        guide.append(dict(final=final, ramp_ms=ramp, kept=kept, radial=ratio))
        print("depth across the core to %.2f within %g ms: %.3f stay, radial temperature x %.2f" % (final, ramp, kept, ratio), flush=True)
    O.save(RESULTS, "release.json", dict(recoil_mm_s=1e3 * V_LATTICE, levels=P.tolist(), loaded=loaded.mean(axis=0).tolist(), taus_us=taus.tolist(), cases=out, guide=guide, across=across, chirp_kHz_per_ms=2 * G / (config.TRAP_WAVELENGTH_NM * 1e-9) * 1e-6))


def sensing():
    """a rate of heating changes the share of the atoms above the ground level. A count of N atoms has the error (P (1 - P) / N)^(1/2) of the share P. For a thermal distribution with the mean n, P = n / (1 + n)"""
    P = cooled_levels()
    n_cold = float(P @ np.arange(len(P)))
    n_warm = float(trap.thermal_occupation(par.STARTS["default"][1]))
    share = lambda n: n / (1 + n)
    atoms = lambda n, dn: share(n) * (1 - share(n)) / (dn / (1 + n) ** 2) ** 2          # for one standard deviation
    grid = np.geomspace(1e-3, 4.0, 61)
    wait_ms, counts = 100.0, 1e4                                   # the wait between the cooling and the reading, and the atoms read in one run
    runs = [1.0, 10.0, 100.0, 1000.0]
    dn = lambda n, N: np.sqrt(share(n) * (1 - share(n)) / N) * (1 + n) ** 2
    nu = 1e3 * trap.axial_frequency_kHz()
    rows = []
    for m in runs:
        rate = {name: float(np.sqrt(2) * dn(n, m * counts) / (1e-3 * wait_ms)) for name, n in (("cooled", n_cold), ("as loaded", n_warm))}          # with a second reading without the wait
        S = rate["cooled"] / (np.pi ** 2 * nu ** 2 * (n_cold + 0.5))          # Eq. (3) of docs/APPLICATIONS.md, per Hz
        w = 2 * np.pi * nu
        Sx = rate["cooled"] * 2 * k.HBAR / (np.pi * k.MASS * w ** 3) * 2 * np.pi          # m^2/Hz, for a lattice that shakes along the fiber
        rows.append(dict(runs=m, rate_per_s=rate, intensity_dB=float(10 * np.log10(S)), shake_m=float(np.sqrt(Sx))))
        print("%g runs: %.4f quanta per s after the cooling, %.3f as loaded, intensity noise %.0f dB/Hz at %.0f kHz, shaking %.2g m/Hz^1/2" % (m, rate["cooled"], rate["as loaded"], rows[-1]["intensity_dB"], 2e-3 * nu, rows[-1]["shake_m"]), flush=True)
    O.save(RESULTS, "sensing.json", dict(n_cooled=n_cold, n_loaded=n_warm, grid=grid.tolist(), atoms=[float(atoms(n, 0.01)) for n in grid], ratio=float(atoms(n_warm, 0.01) / atoms(n_cold, 0.01)), wait_ms=wait_ms, counts=counts, rows=rows,
                                         axial_kHz=1e-3 * nu, shared=shared(n_cold, n_warm, wait_ms)))


def shared(n_cold, n_warm, longest_ms):
    """the smallest rate of heating that one run resolves against the number N of its atoms. Every partner in a site heats an atom at the rate per_partner (chapter 23), which adds to the occupation after the wait t and to the
    counting error, Eq. (40.1). The wait is the best one up to longest_ms. alone holds the same for one atom in each site"""
    m, N, t = density_plots(), np.geomspace(1e2, 1e5, 61), 1e-3 * np.geomspace(1.0, longest_ms, 400)
    per_partner, square = float(m.pair_rate(200.0) * m.quanta(200.0)), lambda n: n * (1 + n) ** 2
    rate = lambda n0, atoms, partners: np.sqrt((square(n0) + square(n0 + per_partner * partners * t)) / atoms) / t
    partners = np.array([m.partners_of(a, m.LENGTHS_MM[0]) for a in N])
    best = [rate(n_cold, a, p) for a, p in zip(N, partners)]
    out = dict(length_mm=m.LENGTHS_MM[0], per_partner_per_s=per_partner, atoms=N.tolist(), partners=partners.tolist(), rate_per_s=[float(b.min()) for b in best], wait_ms=[float(1e3 * t[np.argmin(b)]) for b in best],
               alone=[float(rate(n_cold, a, 0.0).min()) for a in N], loaded=[float(rate(n_warm, a, p).min()) for a, p in zip(N, partners)])
    i = int(np.argmin(out["rate_per_s"]))
    print("each partner heats by %.1f quanta per s. The best cloud of %.1f mm holds %.0f atoms and resolves %.2f quanta per s, 10^4 atoms %.2f" % (per_partner, out["length_mm"], N[i], out["rate_per_s"][i], np.interp(np.log(1e4), np.log(N), out["rate_per_s"])), flush=True)
    return out


def density_plots():
    """plots.py of chapter 23, which holds the optical depth of an atom and the efficiency of a memory"""
    import importlib.util
    spec = importlib.util.spec_from_file_location("density_plots", os.path.join(OTHERS, "23_density", "plots.py"))
    m = importlib.util.module_from_spec(spec)
    sys.path.insert(0, os.path.join(OTHERS, "23_density"))
    spec.loader.exec_module(m)
    return m


def merit():
    """every value for a thermal distribution over the axial levels with the mean n, whose atoms are at the distances from the axis of the cloud, after the lattice is lowered slowly or switched off"""
    pos, _, _ = ST.thermal_atoms("default", 200)
    r, v = np.hypot(pos[:, 0], pos[:, 1]), np.linspace(-0.6, 0.6, 24001)
    out = dict(n=np.geomspace(0.003, 3.0, 41).tolist(), pulse_us=PULSE_US, wait_ms=WAIT_MS, counts=COUNTED, rate_per_s=[], **{how: dict(transferred=[]) for how in ("lowered", "sudden")})
    for n in out["n"]:
        P = (n / (1 + n)) ** np.arange(60) / (1 + n)
        out["rate_per_s"].append(float((1 + n) * np.sqrt(2 * n / COUNTED) / (1e-3 * WAIT_MS)))          # Eq. (40.1)
        for how, f in (("lowered", zones(P, v)), ("sudden", velocities(np.tile(P[:20], (len(r), 1)), r, v))):
            out[how]["transferred"].append(transferred(f, v, PULSE_US))
    m, atoms = density_plots(), np.geomspace(1e3, 1e7, 81)
    out["memory"] = dict(atoms=atoms.tolist(), efficiency={name: [m.storage(m.depth_per_atom(cloud) * a) for a in atoms] for name, cloud in (("clock pair", "D2 tone"), ("stretched pair", "D2 stretched"))})
    O.save(RESULTS, "merit.json", out)
    at = lambda q, n: float(np.interp(np.log(n), np.log(out["n"]), q))
    for n in (0.01, 0.03, 0.1, 0.25, 2.4):
        print("<n> = %.2f: a pulse transfers %.2f, %.3f quanta per s" % (n, at(out["lowered"]["transferred"], n), at(out["rate_per_s"], n)), flush=True)


def headline():
    q = O.load(RESULTS, "release.json")["cases"]["cooled, lowered"]
    O.save(RESULTS, "headline.json", dict(n_10ms=q["T_uK"], label="%s µK axial", start="default", what="the axial temperature after the lattice is lowered slowly, design to build now"))


STAGES = dict(release=release, sensing=sensing, merit=merit, headline=headline)

if __name__ == "__main__":
    os.makedirs(RESULTS, exist_ok=True)
    for name in sys.argv[1:] or list(STAGES):
        STAGES[name]()
