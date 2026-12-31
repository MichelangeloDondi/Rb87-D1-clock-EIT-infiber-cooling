"""The computations of chapter 30. Each stage writes a file in results/, which plots.py and checks.py read:

    python run.py sequence      results/sequence.json   the outputs of the control system during one run, with their times
    python run.py clouds        results/clouds.json     the two designs of the D2 line after cooling in impure light, with the populations of every sublevel and
                                                        axial level across the core
    python run.py readings      results/readings.json   what a Raman pulse of the design of chapter 15 reads of the atoms of each sublevel of F = 1, against their <n> and that of all the atoms
    python run.py removal       results/removal.json    resonant light on the atoms left in F = 2: how many leave their sites, and how much of the light of the count they still absorb
    python run.py trials        results/trials.json     simulated measurements: spectra with counting noise, and the <n> of the cloud that an analysis infers from them
    python run.py causes        results/causes.json     why the pulse reads less than <n> after the clean-up: with a weaker pulse, with the same axial levels at every distance from the axis, and with both
    python run.py headline      results/headline.json   <n> of all the atoms over the reading after the clean-up, in light of at least 20 dB, for the map of the chapters

A stage runs for one cloud as clouds:D2_tone. Every cloud is stored in units/ and read back by a run that was stopped. RUN_WORKERS sets the number of processes (default 10)."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.dirname(ROOT))
import numpy as np                                                 # noqa: E402
from scipy.linalg import expm                                      # noqa: E402
import config                                                      # noqa: E402
from core import clouds as CL, constants as C, ensemble as EN, interference as IF, keep, optimize as O, parameters as par, pumping as PU, raman as RA, stretched as ST, structure, trap          # noqa: E402

RESULTS, UNITS = os.path.join(HERE, "results"), os.path.join(HERE, "units")
WORKERS = int(os.environ.get("RUN_WORKERS", "10"))
CAMPAIGN = "chapter 30"
CLOUDS = ("D2 tone", "D2 stretched")
PURITIES_DB = (None, 25.0, 20.0, 15.0, 10.0)
FURTHER = ((1, 0), (1, 1), -10.0, 0.8)                             # the further weak line of chapter 27, which empties the second dark state of the stretched pair in impure light
FURTHER_BELOW_DB = 20.0
COUNT = 2200
RECOIL_KHZ = 0.7 * trap.recoil_kHz(C.D2["wavelength_nm"])          # (1 + 2/5) / 2 of the recoil energy of a photon of the D2 line


# the steps of one run and the outputs of the control system, in us from the end of the cooling -----------------------------------------------------
COOLING_US, END_US = 10000, 550
STEPS = {"probe ramp": (0, 20), "clean-up": (20, 220), "removal": (230, 330), "Raman pulse": (350, 400), "first count": (410, 460), "pumping to F = 2": (463, 473), "second count": (476, 526)}


def sequence():
    """every output with its segments (start, end, shape): "on", "ramp" falls to zero, "bell" is the Blackman pulse, "low" and "moved" are the two frequencies of a synthesizer"""
    s, start = STEPS, -COOLING_US
    until = lambda t: [(start, t, "on")]
    pulses = lambda *names: [s[n] + ("on",) for n in names]
    outputs = [("lattice beams", until(s["first count"][0] - 3)), ("coils, field along the fiber", until(END_US)), ("laser AOM: control", until(s["clean-up"][1])),
               ("EOM drive 1: probe", until(0) + [s["probe ramp"] + ("ramp",)]), ("EOM drive 2: pump", until(s["clean-up"][1])), ("AOM of the returned beam", until(s["clean-up"][1])),
               ("light on F = 2 → F′ = 3", pulses("removal", "first count", "second count")), ("Raman beams", [s["Raman pulse"] + ("bell",)]),
               ("Raman synthesizer", [(start, s["removal"][1] + 5, "low"), (s["removal"][1] + 5, END_US, "moved")]), ("light on F = 1 → F′ = 2", pulses("pumping to F = 2")),
               ("gate of the detector", pulses("first count", "second count"))]
    O.save(RESULTS, "sequence.json", dict(cooling_us=COOLING_US, end_us=END_US, steps=STEPS, outputs=[dict(output=n, segments=q) for n, q in outputs]))


def cases(name):
    """[(extinction ratio in dB, angle or phase of the second polarization, problem, settings)] of a cloud: the two orientations of chapters 14 and 27 in impure light"""
    out, x = [], CL.design(name)
    for dB in PURITIES_DB:
        for angle in (0.0,) if dB is None else (0.0, 90.0) if CL.kind(name) == "clock" else (0.0, 180.0):
            y = x.copy()
            if name == "D2 stretched":
                pump = (CL.WEAK_LINE, FURTHER) if dB is not None and dB < FURTHER_BELOW_DB else CL.WEAK_LINE
                p = ST.StretchedProblem("along", "D2", extinction_dB=dB, phase_deg=angle, pump=pump)
            else:
                p = PU.PumpProblem("D2", "eom", extinction_dB=dB, angles_deg=(angle, angle))
                if dB is not None:                                 # the power of the pump that cools best at this extinction ratio, from chapter 14
                    rows = [r for r in O.load(os.path.join(ROOT, "14_polarization", "results"), "pump.json")["lines"][name] if r["extinction_dB"] == dB]
                    y = np.array(min(rows, key=lambda r: r["n_window"])["x"], float)
            out.append((dB, angle, p, y))
    return out


def clouds(names=CLOUDS):
    out = {}
    with Pool(WORKERS) as pool:
        for name in names:
            name, rows = name.replace("_", " "), []
            for dB, angle, p, x in cases(name):
                def compute():
                    num = dict(CL.numerics(name), batch=COUNT // 4)
                    s = EN.evaluate(p, [x], COUNT, CAMPAIGN, pool, state=CL.home(name), numerics=num)[0]
                    return dict({k: s[k] for k in ("n_window", "sem_window", "n_10ms", "sem", "lost_10ms", "P0", "photons")}, ground=s["ground"],
                                joint={g: [[float("%.3g" % v) for v in ring] for ring in q] for g, q in s["joint"].items()})
                tag = "%s_%s_%g" % (name.replace(" ", "_"), "pure" if dB is None else "%g" % dB, angle)
                s = keep.unit(UNITS, tag, [np.asarray(x).tolist(), dB, angle, COUNT], compute)
                rows.append(dict(extinction_dB=dB, angle_deg=angle, x=np.asarray(x).tolist(), cloud=s))
                print(name, dB, angle, "<n> = %.4f +- %.4f, home %.3f" % (s["n_window"], s["sem_window"], s["ground"]["%d,%+d" % CL.home(name)]["pop"]), flush=True)
            out[name] = rows
    before = O.load(RESULTS, "clouds.json")["clouds"] if os.path.exists(os.path.join(RESULTS, "clouds.json")) else {}
    O.save(RESULTS, "clouds.json", dict(count=COUNT, clouds={**before, **out}))


# what the pulse reads ----------------------------------------------------------------------------------------------------------------------------
READ = {"1,-1": 1.0, "1,+0": 2 / np.sqrt(3), "1,+1": 1.0}          # the Raman Rabi frequency of |1,m> -> |2,m> in crossed linear light, |<2,m|sigma_z|1,m>|, over that of m = -1
CLEAN_US = (0.0, 20.0, 50.0, 100.0, 200.0, 500.0)                  # of the light after the cooling with the probe off
CLEANED_US = float(STEPS["clean-up"][1] - STEPS["clean-up"][0])    # of the sequence
OFF = ("probe", "F = 1 repumper")                                  # the tones of the first drive of the EOM, which the clean-up leaves out with the further lines of that drive


def points(joint, sublevel, A, steps=RA.PULSE_STEPS):
    """(red, blue) transfers per atom of the sublevel at the detunings of the design of chapter 15, for the atoms of a joint record. A longer pulse area belongs to |1,0>"""
    pts = RA.sample_points()
    f = RA.finite_points(*RA.joint_cloud(joint, sublevel), A * READ[sublevel], np.concatenate([-pts, pts]), steps=steps)
    return f[:len(pts)], f[len(pts):]


def reading(parts):
    """<n>_R of the sum of the transfers parts, [(weight, red, blue)]"""
    red, blue = (sum(w * np.sum(q[k]) for w, *q in parts) for k in (0, 1))
    return float(red / (blue - red))


def occupation(joint, sublevel):
    """<n> and the share of the atoms of a sublevel in a joint record"""
    J = np.array(joint[sublevel])
    return float((J.sum(axis=0) @ np.arange(J.shape[1])) / J.sum()), float(J.sum() / sum(np.sum(q) for q in joint.values()))


def cleaned(name, dB, angle, p, x):
    """the sublevels after the light of the clean-up: with the probe and the first drive of the EOM off, from every sublevel at the start (columns), and the photons that each atom scatters"""
    s = p.settings(np.asarray(x, float))
    model = p.tilted(s.B_G, s.tilt) if CL.kind(name) == "stretched" else p.model_at(s.B_G)
    first = lambda n: n in OFF or (n.startswith(("forward", "backward")) and "(+0" not in n)
    R = IF.rates(model.S, [t for t in s.tones(model)[0] if not first(t.name)])
    M = R - np.diag(R.sum(axis=0))
    out = []
    for t in CLEAN_US:
        grid = np.linspace(0.0, t, 41)
        flow = np.array([R.sum(axis=0) @ expm(M * u) for u in grid])
        out.append(dict(time_us=t, moved=expm(M * t).tolist(), photons=(np.trapz(flow, grid, axis=0) if t else np.zeros(8)).tolist()))
    return out


def _read(job):
    """what the pulse of area A reads of one cloud, the cloud number k of cases(name), and its sublevels after the clean-up"""
    name, k, row, A, quanta = job
    (dB, angle, p, x), joint, home = cases(name)[k], row["cloud"]["joint"], "%d,%+d" % CL.home(name)
    every = {g: occupation(joint, g) for g in joint}
    read = {g: points(joint, g, A) for g in READ if every[g][1] > 1e-4}
    clean = cleaned(name, dB, angle, p, x)
    q = next(c for c in clean if c["time_us"] == CLEANED_US)
    i = {"%d,%+d" % s: n for n, s in enumerate(structure.STATES)}
    # after the clean-up the atoms of every sublevel that end in the home sublevel, each with its axial levels and the quanta of its photons
    weight = {g: every[g][1] * q["moved"][i[home]][i[g]] for g in joint}
    hot = {g: every[g][0] + quanta * q["photons"][i[g]] for g in joint}
    total = sum(weight.values())
    in_2 = sum(every[g][1] * sum(q["moved"][n][i[g]] for n, s in enumerate(structure.STATES) if s[0] == 2) for g in joint)
    return dict(extinction_dB=dB, angle_deg=angle, clean_F2=float(in_2), n=row["cloud"]["n_10ms"], sem=row["cloud"]["sem"], n_home=every[home][0], share_home=every[home][1],
                read_home=reading([(1.0,) + read[home]]), read={g: reading([(1.0,) + v]) for g, v in read.items()}, share={g: v[1] for g, v in every.items()}, occupation={g: v[0] for g, v in every.items()},
                clean=clean, clean_share=float(total), clean_n=float(sum(weight[g] * hot[g] for g in joint) / total))


def readings():
    A, clouds_ = O.load(os.path.join(ROOT, "15_raman_thermometry", "results"), "design.json")["budget"]["pulse_area"], O.load(RESULTS, "clouds.json")["clouds"]
    quanta = float(2 * RECOIL_KHZ / trap.axial_frequency_kHz())      # of one scattered photon, absorbed along the fiber and emitted, on the axis: about (1 + 2/5) E_r / (h nu_z)
    jobs = [(name, k, row, A, quanta) for name, rows in clouds_.items() for k, row in enumerate(rows)]
    with Pool(WORKERS) as pool:
        done = pool.map(_read, jobs, chunksize=1)
    out = {name: [q for j, q in zip(jobs, done) if j[0] == name] for name in clouds_}
    for name, rows in out.items():
        for q in rows:
            print(name, q["extinction_dB"], q["angle_deg"], "<n> %.4f, home %.4f (%.3f of the atoms), reads %.4f. After the clean-up %.3f of the atoms with <n> = %.4f" % (
                q["n"], q["n_home"], q["share_home"], q["read_home"], q["clean_share"], q["clean_n"]), flush=True)
    O.save(RESULTS, "readings.json", dict(pulse_area=A, quanta_per_photon=quanta, clouds=out))


# the removal of the atoms in F = 2 ----------------------------------------------------------------------------------------------------------------
REMOVAL_US, REMOVED, MOTION_US = float(STEPS["removal"][1] - STEPS["removal"][0]), 1500, 0.002          # the pulse, the atoms of a case and the time step
SATURATION, REMOVAL_MHz = (1.0, 3.0, 10.0, 30.0, 100.0), (0.0, 10.0, 20.0, 30.0)          # intensity on the axis over that of saturation, and detuning from the line of the free atom
REMOVAL = (30.0, 20.0)                                                     # of the sequence


def stretched_shift_MHz():
    """the light shift of |3',+3> on the axis, at the clock field"""
    B, k = par.CLOCK_FIELD_G, structure.STATES_D2.index((3, 3))
    return float(structure.eigenstates_d2(B, trap.depth_MHz())[0][k] - structure.eigenstates_d2(B)[0][k])


def _removed(job):
    """(share of the atoms that leave their sites, share of the light of the count that they still absorb, photons, velocity) in light along the fiber on |2,+2> -> |3',+3>, as a two-level atom. The atom
    moves along the fiber as a classical particle, down the potential of the ground state or of |3',+3>, and takes the recoil of every photon"""
    s0, detuning, seed, p, shift = job
    rng, p = np.random.default_rng((30, seed)), np.asarray(p)
    depth, up = trap.depth_MHz() * p, shift * p
    k, kt = 2 * np.pi / (1e-3 * C.D2["wavelength_nm"]), 2 * np.pi / (1e-3 * config.TRAP_WAVELENGTH_NM)          # rad/um
    push, recoil, G = 1e6 * C.H / C.MASS, C.H / (C.MASS * 1e-9 * C.D2["wavelength_nm"]), 2 * np.pi * C.D2["gamma_MHz"]
    thermal = np.sqrt(C.KB * 5e-6 / C.MASS)                          # of the axial ground level, h nu_z / 2 k_B is about 7 uK
    v, z = thermal * rng.standard_normal(len(p)), thermal * rng.standard_normal(len(p)) / (kt * np.sqrt(2 * push * depth))
    excited, photons = np.zeros(len(p), bool), np.zeros(len(p))
    decay = 1 - np.exp(-G * MOTION_US)
    for _ in range(int(round(REMOVAL_US / MOTION_US))):
        c, s = np.cos(kt * z), np.sin(kt * z)
        v += np.where(excited, 2 * up, -2 * depth) * kt * c * s * push * MOTION_US
        z += v * MOTION_US
        D = 2 * np.pi * (detuning - (depth + up) * np.cos(kt * z) ** 2) - k * v
        flip = rng.random(len(p)) < 1 - np.exp(-0.5 * G * s0 * p / (1 + 4 * D ** 2 / G ** 2) * MOTION_US)
        emit = excited & ~flip & (rng.random(len(p)) < decay)
        v += recoil * (flip & ~excited) - recoil * (flip & excited) + np.where(emit, recoil * (2 * rng.random(len(p)) - 1), 0.0)
        photons += emit
        excited = (excited ^ flip) & ~emit
    free = 0.5 * v ** 2 / push - depth * np.cos(kt * z) ** 2 > 0
    seen = np.where(free, 1 / (1 + 4 * (k * v) ** 2 / G ** 2), 1.0)      # of the light of the count, on the line of an atom at rest with the lattice switched off
    return float(free.mean()), float(seen.mean()), float(photons.mean()), float(np.median(v[free])) if free.any() else 0.0


def removal():
    rings = np.sum([np.sum(q, axis=1) for q in O.load(RESULTS, "clouds.json")["clouds"]["D2 tone"][0]["cloud"]["joint"].values()], axis=0)
    r = np.random.default_rng(30).choice(EN.RADII_UM[:len(rings)] + 0.5 * (EN.RADII_UM[1] - EN.RADII_UM[0]), size=REMOVED, p=rings / rings.sum())
    p, shift = trap.profile(r).tolist(), stretched_shift_MHz()
    jobs = [(s, d, i, p, shift) for i, (s, d) in enumerate((s, d) for s in SATURATION for d in REMOVAL_MHz)]
    with Pool(WORKERS) as pool:
        rows = [dict(saturation=j[0], detuning_MHz=j[1], free=q[0], seen=q[1], photons=q[2], velocity_m_s=q[3]) for j, q in zip(jobs, pool.map(_removed, jobs, chunksize=1))]
    for q in rows:
        print("%5.0f times saturation, %+3.0f MHz: %.3f leave their sites, the count sees %.3f, %.0f photons, %.1f m/s" % tuple(q.values()), flush=True)
    # the photons of an atom in |1,-1> on the axis, 6.8 GHz from every transition: 5/6 of the strength of |2,+2> -> |3',+3>
    G = 2 * np.pi * C.D2["gamma_MHz"]
    for q in rows:
        q["home_photons"] = float(0.5 * G * q["saturation"] * 5 / 6 / (1 + 4 * (2 * np.pi * C.GROUND_HFS_MHZ / G) ** 2) * REMOVAL_US)
    O.save(RESULTS, "removal.json", dict(duration_us=REMOVAL_US, atoms=REMOVED, shift_MHz=shift + float(trap.depth_MHz()), rows=rows))


# simulated measurements --------------------------------------------------------------------------------------------------------------------------
ATOMS_PER_POINT, TRIALS = (3e3, 1e4, 3e4, 1e5), 400                 # atoms of each point of the spectrum, all its runs together


def transfers(row, joint, A, share, steps=RA.PULSE_STEPS):
    """(red, blue) transfers per atom in the home sublevel after the clean-up: those of the atoms of every sublevel that ended there, whose photons raise a part of them by one level"""
    home = row["home"]
    out, total = [np.zeros(len(RA.sample_points())), np.zeros(len(RA.sample_points()))], 0.0
    for g, w in share.items():
        if w < 1e-5:
            continue
        J, up = np.array(joint[g]), row["rise"][g]
        moved = (1 - up) * J
        moved[:, 1:] += up * J[:, :-1]
        q = points({home: moved.tolist()}, home, A, steps)
        out = [a + w * b for a, b in zip(out, q)]
        total += w
    return out[0] / total, out[1] / total


def _trial(job):
    """TRIALS spectra of one cloud after the clean-up, with binomial counts at every point and at the background points, and <n>_R from each"""
    name, k, row, joint, A, quanta, beams, seen = job
    home, i, rng = "%d,%+d" % CL.home(name), {"%d,%+d" % s: n for n, s in enumerate(structure.STATES)}, np.random.default_rng((30, CLOUDS.index(name), k))
    q = next(c for c in row["clean"] if c["time_us"] == CLEANED_US)
    share = {g: row["share"][g] * q["moved"][i[home]][i[g]] for g in joint}
    red, blue = transfers(dict(home=home, rise={g: quanta * q["photons"][i[g]] for g in joint}), joint, A, share)
    exact, noisy, b = float(red.sum() / (blue.sum() - red.sum())), {}, beams + seen * row["clean_F2"]          # b: the count far from every line, per atom
    for N in ATOMS_PER_POINT:
        f = lambda p: rng.binomial(int(N), np.clip(p + b, 0, 1), size=(TRIALS, len(p))) / N
        back = f(np.zeros(RA.BACKGROUND_POINTS)).mean(axis=1) * len(red)
        a, c = f(red).sum(axis=1) - back, f(blue).sum(axis=1) - back
        n = a / (c - a)
        noisy["%g" % N] = dict(mean=float(np.mean(n)), sd=float(np.std(n)))
    return dict(extinction_dB=row["extinction_dB"], angle_deg=row["angle_deg"], share=float(sum(share.values())), n=row["n"], reads=exact, background=b, noisy=noisy)


def trials():
    """simulated measurements of every cloud"""
    r, clouds_ = O.load(RESULTS, "readings.json"), O.load(RESULTS, "clouds.json")["clouds"]
    beams = O.load(os.path.join(ROOT, "15_raman_thermometry", "results"), "design.json")["budget"]["background"]
    seen = next(q["seen"] for q in O.load(RESULTS, "removal.json")["rows"] if (q["saturation"], q["detuning_MHz"]) == REMOVAL)
    jobs = [(name, k, row, clouds_[name][k]["cloud"]["joint"], r["pulse_area"], r["quanta_per_photon"], beams, seen) for name, rows in r["clouds"].items() for k, row in enumerate(rows)]
    with Pool(WORKERS) as pool:
        done = pool.map(_trial, jobs, chunksize=1)
    out = {name: [q for j, q in zip(jobs, done) if j[0] == name] for name in r["clouds"]}
    for name, rows in out.items():
        for q in rows:
            print(name, q["extinction_dB"], q["angle_deg"], "after the clean-up the pulse reads %.4f of %.3f of the atoms, all of them have <n> = %.4f. With 10^4 atoms per point +- %.4f" % (
                q["reads"], q["share"], q["n"], q["noisy"]["10000"]["sd"]), flush=True)
    O.save(RESULTS, "trials.json", dict(atoms_per_point=ATOMS_PER_POINT, trials=TRIALS, clouds=out))


WEAK, COARSE_STEPS = 0.25, 100                                      # of the stage causes: the area of the weaker pulse over that of the design, and the steps of the propagation


def _cause(job):
    """the reading over <n> of the atoms in the home sublevel after the clean-up, as it is and with one or both of its causes removed"""
    name, k, area, even = job
    r, c = O.load(RESULTS, "readings.json"), O.load(RESULTS, "clouds.json")["clouds"]
    row, joint, home, i = r["clouds"][name][k], c[name][k]["cloud"]["joint"], "%d,%+d" % CL.home(name), {"%d,%+d" % s: n for n, s in enumerate(structure.STATES)}
    q = next(p for p in row["clean"] if p["time_us"] == CLEANED_US)
    share = {g: row["share"][g] * q["moved"][i[home]][i[g]] for g in joint}
    rise = {g: r["quanta_per_photon"] * q["photons"][i[g]] for g in joint}
    if even:                                                       # the axial levels of all the atoms of a sublevel, in every ring of the core
        joint = {g: (np.outer(np.sum(J, axis=1), np.sum(J, axis=0)) / max(np.sum(J), 1e-30)).tolist() for g, J in joint.items()}
    red, blue = transfers(dict(home=home, rise=rise), joint, area * r["pulse_area"], share, COARSE_STEPS)
    after = sum(share[g] * (row["occupation"][g] + rise[g]) for g in joint) / sum(share.values())
    return float(red.sum() / (blue.sum() - red.sum()) / after)


def causes():
    rows = O.load(RESULTS, "readings.json")["clouds"]
    cases_ = [(name, k) for name in CLOUDS for k, r in enumerate(rows[name]) if r["extinction_dB"] in (None, 20.0)]
    ways = {"as read": (1.0, False), "weak": (WEAK, False), "even": (1.0, True), "both": (WEAK, True)}
    with Pool(WORKERS) as pool:
        v = pool.map(_cause, [q + w for q in cases_ for w in ways.values()], chunksize=1)
    out = [dict(cloud=name, extinction_dB=rows[name][k]["extinction_dB"], angle_deg=rows[name][k]["angle_deg"], **dict(zip(ways, v[4 * i:4 * i + 4]))) for i, (name, k) in enumerate(cases_)]
    for q in out:
        print(q["cloud"], q["extinction_dB"], q["angle_deg"], "the pulse reads %.3f of <n>, a weak one %.3f, with even levels %.3f, both %.3f" % tuple(q[w] for w in ways), flush=True)
    O.save(RESULTS, "causes.json", dict(weak=WEAK, steps=COARSE_STEPS, clouds=out))


def headline():
    """<n> of all the atoms over the reading after the clean-up, in light of at least 20 dB, for the map of the chapters"""
    q = [r["n"] / r["reads"] for r in O.load(RESULTS, "trials.json")["clouds"]["D2 tone"] if r["extinction_dB"] is None or r["extinction_dB"] >= 20]
    mean, half = float(np.mean(q)), float(0.5 * (max(q) - min(q)))
    O.save(RESULTS, "headline.json", dict(n_window=mean, sem=half, label="⟨n⟩ is %.2f ± %.2f\ntimes the reading" % (mean, half), start="default", what="<n> of all the atoms over the reading after the clean-up, in light of at least 20 dB"))


STAGES = dict(sequence=sequence, clouds=clouds, readings=readings, removal=removal, trials=trials, causes=causes, headline=headline)

if __name__ == "__main__":
    if sys.argv[1:] in (["-h"], ["--help"]):
        sys.exit(print(__doc__))
    for name in sys.argv[1:] or list(STAGES):
        print(name, flush=True)
        if ":" in name:
            name, arg = name.split(":")
            STAGES[name]((arg,))
        else:
            STAGES[name]()
