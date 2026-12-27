"""The computations of chapter 45: Raman pulses with the light of the lattice, and a microwave in their place. Each stage writes a file in results/, which plots.py and checks.py read:

    python run.py theory     results/theory.json    the ratio of the vector to the scalar light shift, the Rabi frequency against the power, the sidebands of the sites and their displacement against the angle of the polarizations
    python run.py sweeps     results/sweeps.json    the share of the atoms of n = 0, 1 and 2 that one sweep over the red sidebands moves to F = 2, against the power of the second beam in its resonant line
    python run.py errors     results/errors.json    the same for n = 1 and one power with an error of the frequency, for three initial temperatures, and with another shape of the pulse
    python run.py spectrum   results/spectrum.json  the share of the atoms of each axial level that a pulse of a fixed frequency moves
    python run.py cooling    results/cooling.json   <n> of moving clouds that sweeps on |1,0> -> |2,0> and linearly polarized pumping light cool, for several powers and purities
    python run.py heated     results/heated.json    what a lattice that heats the atoms adds to <n> of these clouds and to that of EIT cooling, from the estimates
    python run.py microwave  results/microwave.json the share of the atoms of n = 0, 1 and 2 that one sweep of a microwave moves in a lattice whose polarizations stand at 45 degrees
    python run.py turned     results/turned.json    EIT cooling in such lattices against the angle
    python run.py modulator  results/modulator.json the share of the atoms of n = 1 that one sweep moves with the modulator in the second beam, and with the modulator in a lattice beam against the phase between its polarizations
    python run.py limits     results/limits.json    the uncertainty of the share of the excited atoms against the number of atoms, beside that of the train of chapter 35
    python run.py route      results/route.json     the share of the atoms of n = 1 from an atom of two levels on classical orbits, for VALIDATION
    python run.py headline   results/headline.json  the lowest <n> of the cooling, for the first page

Every part is stored in units/ and read back by a run that was stopped. RUN_WORKERS sets the number of processes (default 8)."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
import numpy as np                                                 # noqa: E402
from core import ensemble as EN, keep, lattice_raman as L, motion as MO, optima as OPT, optimize as O, raman_cooling as RC, raman_schemes as RS, shelving as SH          # noqa: E402
import config                                                      # noqa: E402

RESULTS, UNITS, OTHERS = os.path.join(HERE, "results"), os.path.join(HERE, "units"), os.path.dirname(HERE)
WORKERS = int(os.environ.get("RUN_WORKERS", "8"))
FIELD_G, COUNTED, EDGE = 4.1, 880, 0.1                             # of the measurement, the trajectories of its clouds, and the edges of a sweep
FIRST, LAST = 345.0, 145.0                                         # kHz below the carrier: a sweep passes the sidebands of the atoms on nearly every orbit
POWERS, TIMES_US, BASE = (3.0, 6.0, 10.0, 20.0, 30.0, 50.0, 100.0), (2000.0, 1000.0), (10.0, 2000.0)          # mW in the resonant line, the lengths of a sweep, and the sweep of the design
ERRORS_KHZ, STARTS = (-60.0, -40.0, -20.0, 0.0, 20.0, 40.0, 60.0), ("colder", "default", "hotter")
RADII = {0: 256}                                                   # of the model across the core, 128 for the levels above. The steps of the strength from one radius to the next excite the carrier, which only the atoms of n = 0 show
PULSE = dict(power_mW=10.0, length_us=500.0)                       # of the spectrum
KHZ, LEVELS = np.concatenate([np.arange(-420.0, -30.0, 15.0), np.arange(-24.0, 25.0, 3.0), np.arange(45.0, 421.0, 15.0)]), 7
COOLING = ((200.0, 120.0), (100.0, 120.0), (50.0, 200.0), (20.0, 400.0))          # the power in the line and the length of each sweep of the cooling
COOL_US, PURITIES, CLOUDS, COOLED = (1e3, 2e3, 3e3, 5e3, 7e3, 1e4, 1.4e4, 1.7e4, 2e4), (None, 20.0, 10.0), 4, 220
RABI, MW_US = (10.0, 20.0, 33.0, 50.0, 66.0, 100.0), (2000.0, 1000.0)
ANGLES, TURNED, TURNED_CLOUDS = (0.0, 30.0, 45.0, 60.0), ("D2 clock, EOM", "D2 stretched, EOM"), 8


def folder(number):
    return os.path.join(OTHERS, next(f for f in sorted(os.listdir(OTHERS)) if f.startswith("%d_" % number)), "results")


def theory():
    p = np.linspace(0.2, 1.0, 17)
    sites = [np.abs(L.light(v, 8)["raman"]) for v in p]
    apart = [np.abs(L.microwave(v, 8)["raman"]) * v for v in p]          # the coupling itself, without the profile that the propagator multiplies by
    out = dict(kappa=L.kappa(), powers_mW=POWERS, rabi_kHz=[L.rabi_kHz(P) for P in POWERS], rabi_zero_kHz=[L.rabi_kHz(P, (1, 0)) for P in POWERS], twice_k_z0=2 * L.lamb_dicke(), profile=p.tolist(),
               light=dict(carrier=[float(m[0, 0]) for m in sites], sideband=[float(m[0, 1]) for m in sites]), microwave=dict(carrier=[float(m[0, 0]) for m in apart], sideband=[float(m[0, 1]) for m in apart]),
               angles=np.arange(0.0, 71.0, 2.5).tolist(), displacement_nm=[L.displacement_nm(a) for a in np.arange(0.0, 71.0, 2.5)])
    print("kappa %.5f, %.1f kHz for 100 mW, sideband %.4f of one pair, sites %.2f nm apart at 45 degrees" % (out["kappa"], out["rabi_kHz"][-1], out["light"]["sideband"][-1], L.displacement_nm(45.0)), flush=True)
    O.save(RESULTS, "theory.json", out)


# one sweep ------------------------------------------------------------------------------------------------------------------------------------------------------------
def sweep(job, radii):
    """the share of the atoms of an axial level that a pulse moves from |1,-1> to the other level, with the model at a number of radii across the core"""
    kind, strength, us, level, first, last, start, shape = job
    if kind.startswith("locked"):                                  # the phase between the two polarizations of the lattice beam follows the name
        L.use(L.locked, phase_deg=float(kind.split()[1]))
    else:
        L.use(L.microwave if kind == "microwave" else L.light)
    rabi, other = (strength, (2, -2)) if kind == "microwave" else (L.rabi_kHz(strength), (2, -1))
    pulse = L.Sweep(first, rabi, us, last, edge=EDGE) if shape == "constant" else RC.Pulse(first, rabi, us, last)
    cld = EN.cloud(COUNTED, "chapter 45", 16, start)
    core = RC.Core(FIELD_G, [RC.Pump(2, 3, -25.0, 1, -1, 12.0)], [pulse], home=(1, -1), other=other, levels=max(8, level + 5), nodes=radii)
    up = RC.follow(core, [("pulse", 0)], SH.Atoms(cld, level), [RC.clocked(us)], 45 + level)["upper"][0]
    w, ok = cld.weights[cld.atom] / cld.counts[cld.atom], np.isfinite(up)
    return float(np.where(ok, up, 0) @ w / (ok @ w))


def _counted(job):
    kind, strength, us, level, first, last, start, shape = job
    radii = RADII.get(level, 128)
    key = "%s_%g_%g_%d_%g_%s_%s_%s" % (kind.replace(" ", ""), strength, us, level, first, "fixed" if last is None else "%g" % last, start, shape)
    return keep.unit(UNITS, key, [COUNTED, EDGE, FIELD_G, radii], lambda: sweep(job, radii))


def many(jobs):
    with Pool(WORKERS) as pool:
        return pool.map(_counted, jobs, chunksize=1)


def sweeps():
    jobs = [("light", P, us, n, FIRST, LAST, "default", "constant") for us in TIMES_US for P in POWERS for n in (1, 0, 2)]
    rows = [dict(power_mW=j[1], length_us=j[2], level=j[3], share=v) for j, v in zip(jobs, many(jobs))]
    for r in rows:
        print("%5.0f mW, %4.0f us, n = %d: %.5f" % (r["power_mW"], r["length_us"], r["level"], r["share"]), flush=True)
    O.save(RESULTS, "sweeps.json", dict(edge=EDGE, first_kHz=FIRST, last_kHz=LAST, rows=rows))


def errors():
    P, us = BASE
    jobs = [("light", P, us, 1, FIRST + d, LAST + d, start, "constant") for start in STARTS for d in ERRORS_KHZ] + [("light", P, us, 1, FIRST, LAST, "default", "blackman")]
    rows = [dict(off_kHz=j[4] - FIRST, start=j[6], shape=j[7], share=v) for j, v in zip(jobs, many(jobs))]
    for r in rows:
        print("%+3.0f kHz, %s, %s: %.5f" % (r["off_kHz"], r["start"], r["shape"], r["share"]), flush=True)
    O.save(RESULTS, "errors.json", dict(power_mW=P, length_us=us, level=1, rows=rows))


def spectrum():
    jobs = [("light", PULSE["power_mW"], PULSE["length_us"], n, float(d), None, "default", "blackman") for n in range(LEVELS) for d in KHZ]
    v = np.reshape(many(jobs), (LEVELS, len(KHZ)))
    O.save(RESULTS, "spectrum.json", dict(PULSE, rabi_kHz=L.rabi_kHz(PULSE["power_mW"]), below_kHz=KHZ.tolist(), share=v.tolist()))
    print("n = 1:", np.round(v[1], 3).tolist(), flush=True)


# cooling ------------------------------------------------------------------------------------------------------------------------------------------------------------
def _cooled(job):
    P, us, dB, sign, number = job

    def compute():
        from core import one_laser as ONE
        L.use(L.light)
        x = next(r["x"] for r in O.load(folder(41), "second_laser.json")["rows"] if r["extinction_dB"] == dB)
        core = RC.Core(RS.FIELD_G, ONE.pumping(x, dB, sign), [L.Sweep(330.0, L.rabi_kHz(P, (1, 0)), us, 150.0, edge=0.25)], home=(1, 0), other=(2, 0), levels=16, nodes=64)
        r = RC.evaluate(core, [("pulse", 0), ("pump", x[3])], COOLED, "chapter 45, %d" % number, times_us=COOL_US, seed=number)
        return dict(n_t=np.asarray(r["n_t"], float).tolist(), kept=float(r["kept_t"][-1]), photons=float(r["photons"]))
    return keep.unit(UNITS, "cooled_%g_%g_%s_%+d_%d" % (P, us, "pure" if dB is None else "%g" % dB, sign, number), [COOLED, list(COOL_US)], compute)


def cooling():
    cases = [(P, us, dB) for P, us in COOLING for dB in PURITIES]
    jobs = [(*c, sign, k) for c in cases for k, sign in enumerate((1, 1, 1, 1) if c[2] is None else (1, -1, 1, -1))]
    with Pool(WORKERS) as pool:
        got = dict(zip(jobs, pool.map(_cooled, jobs, chunksize=1)))
    rows = []
    for c in cases:
        q = np.array([r["n_t"] for j, r in got.items() if j[:3] == c])
        a, b = COOL_US.index(5e3), COOL_US.index(2e4)
        rows.append(dict(power_mW=c[0], length_us=c[1], extinction_dB=c[2], n_t=q.mean(0).tolist(), sem_t=(q.std(0, ddof=1) / np.sqrt(len(q))).tolist(), time_ms=1e-3 * (COOL_US[b] - COOL_US[a]) / float(np.log(q.mean(0)[a] / q.mean(0)[b])),
                         kept=float(np.mean([r["kept"] for j, r in got.items() if j[:3] == c])), photons=float(np.mean([r["photons"] for j, r in got.items() if j[:3] == c]))))
        print("%g mW, %g us, %s dB: %s, time constant %.1f ms" % (*c, np.round(rows[-1]["n_t"], 4).tolist(), rows[-1]["time_ms"]), flush=True)
    O.save(RESULTS, "cooling.json", dict(times_us=COOL_US, rows=rows))


HEATING = 28.0                                                     # quanta per second on the axis: 0.4 mK/s in a conveyor belt for single atoms (Alt et al.)


def _heated(job):
    P, us, heating = job
    from core import one_laser as ONE
    if P is None:                                                  # EIT cooling of the clock pair on the D2 line with a tone from each AOM (chapter 34), from 7 to 10 ms
        from core import free as F
        from core.level_rates import Estimate
        e = Estimate(F.FreeProblem(F.clock(2), "D2"), O.load(folder(34), "clouds.json")["87"]["D2 F'2 one"]["x"])
        e.pushed = 1e-6 * heating
        return [float(e.mean())]
    L.use(L.light)
    x = next(r["x"] for r in O.load(folder(41), "second_laser.json")["rows"] if r["extinction_dB"] == 20.0)
    e = RC.Estimate("default", 16, RS.FIELD_G, home=(1, 0), other=(2, 0))
    return e(ONE.pumping(x, 20.0, 1), L.Sweep(330.0, L.rabi_kHz(P, (1, 0)), us, 150.0, edge=0.25), x[3], times_us=(1e4, 2e4, 4e4), pushed=1e-6 * heating)[0].tolist()


def heated():
    cases = [*COOLING, (None, None)]
    with Pool(WORKERS) as pool:
        v = pool.map(_heated, [(*c, h) for c in cases for h in (0.0, HEATING)], chunksize=1)
    rows = [dict(power_mW=c[0], length_us=c[1], still=v[2 * i], heated=v[2 * i + 1]) for i, c in enumerate(cases)]
    for r in rows:
        print("%s mW: %s and %s" % (r["power_mW"], np.round(r["still"], 4).tolist(), np.round(r["heated"], 4).tolist()), flush=True)
    O.save(RESULTS, "heated.json", dict(quanta_per_s=HEATING, times_us=(1e4, 2e4, 4e4), rows=rows))


# a microwave --------------------------------------------------------------------------------------------------------------------------------------------------------
def microwave():
    jobs = [("microwave", f, us, n, FIRST, LAST, "default", "constant") for us in MW_US for f in RABI for n in (1, 0, 2)]
    rows = [dict(rabi_kHz=j[1], length_us=j[2], level=j[3], share=v) for j, v in zip(jobs, many(jobs))]
    for r in rows:
        print("%4.0f kHz, %4.0f us, n = %d: %.5f" % (r["rabi_kHz"], r["length_us"], r["level"], r["share"]), flush=True)
    O.save(RESULTS, "microwave.json", dict(angle_deg=45.0, rows=rows))


def _turned(job):
    name, angle, number = job
    L.turned(angle)
    y = next(r["y"] for r in O.load(folder(14), "equal.json")["rows"] if r["name"] == name and r["extinction_dB"] is None)
    return OPT.cloud(UNITS, "turned_%s_%g_%d" % (name.replace(", ", "_").replace(" ", "_"), angle, number), name, y, number, None, 0, 0.0, 1100, None, "chapter 45", "default", 0.0, None, 0.0)


def turned():
    jobs = [(name, angle, k) for k in range(TURNED_CLOUDS) for name in TURNED for angle in ANGLES]
    with Pool(WORKERS, maxtasksperchild=1) as pool:
        got = dict(zip(jobs, pool.map(_turned, jobs, chunksize=1)))
    rows = []
    for name in TURNED:
        for angle in ANGLES:
            v = [got[name, angle, k]["n_window"] for k in range(TURNED_CLOUDS)]
            rows.append(dict(name=name, angle_deg=angle, n_window=float(np.mean(v)), sem_window=float(np.std(v, ddof=1) / np.sqrt(len(v)))))
            print("%s, %g degrees: %.4f +- %.4f" % (name, angle, rows[-1]["n_window"], rows[-1]["sem_window"]), flush=True)
    O.save(RESULTS, "turned.json", dict(rows=rows))


# the modulator --------------------------------------------------------------------------------------------------------------------------------------------------------
MODULATED_MW, INDICES, PHASES = 30.0, (1.841, 2.405), (0.0, 10.0, 20.0, 30.0, 45.0, 60.0, 75.0, 90.0)          # the modulated light in the core, the index of the strongest first sideband and that of an empty carrier


def modulator():
    from scipy.special import jv
    line = {b: float(MODULATED_MW * jv(1, b) ** 2) for b in INDICES}
    jobs = [("light", line[b], BASE[1], 1, FIRST, LAST, "default", "constant") for b in INDICES] + [("locked %g" % f, line[INDICES[1]], BASE[1], 1, FIRST, LAST, "default", "constant") for f in PHASES]
    v = many(jobs)
    out = dict(modulated_mW=MODULATED_MW, length_us=BASE[1], lines={"%g" % b: [float(jv(n, b) ** 2) for n in range(4)] for b in INDICES}, second={"%g" % b: s for b, s in zip(INDICES, v)}, phases=PHASES, locked=v[len(INDICES):])
    print("second beam %s, lattice beam %s" % (np.round(v[:len(INDICES)], 4).tolist(), np.round(out["locked"], 4).tolist()), flush=True)
    O.save(RESULTS, "modulator.json", out)


# what a number of atoms can state ---------------------------------------------------------------------------------------------------------------------------------
ATOMS, LEFT, STEADY, ORBITS = np.logspace(3, 7, 17), 5e-4, 0.05, 0.02          # the atoms that the clean-up leaves in F = 2, and the relative changes of this background and of the orbits
SHARES = (0.60, 0.35, 0.05)                                        # of the atoms in the runs on the red sidebands, far from every line and on the blue sidebands


def limits():
    """the relative uncertainty of P(n >= 1) of the design to build now. A sweep counts the share c of the atoms of n = 1. The same share follows from the blue sidebands, on which it moves the atoms of n = 0"""
    q = O.load(folder(43), "limits.json")
    near = next(r for r in q["rows"] if r["cloud"] == "design to build now")
    P1, one = near["P1"], {(r["power_mW"], r["length_us"], r["level"]): r["share"] for r in O.load(RESULTS, "sweeps.json")["rows"]}
    e = {r["off_kHz"]: r["share"] for r in O.load(RESULTS, "errors.json")["rows"] if (r["start"], r["shape"]) == ("default", "constant")}
    mw = {(r["rabi_kHz"], r["length_us"], r["level"]): r["share"] for r in O.load(RESULTS, "microwave.json")["rows"]}
    moved = float(np.hypot(e[20.0] / e[-20.0] - 1, ORBITS))        # what an offset of 20 kHz changes in the ratio of the two sidebands, and the orbits
    rows = {}
    for name, c, false in (("lattice light, 10 mW", one[(*BASE, 1)], one[(*BASE, 0)]), ("microwave, 33 kHz", mw[33.0, 1000.0, 1], mw[33.0, 1000.0, 0])):
        b, v = LEFT + false, []
        for N in ATOMS:
            s, blue = c * P1 + b, c * (1 - P1) + b
            counting = np.sqrt(s * (1 - s) / (SHARES[0] * N) + b * (1 - b) / (SHARES[1] * N)) / (c * P1)
            v.append(float(np.sqrt(counting ** 2 + (1 - blue) / (blue * SHARES[2] * N) + moved ** 2 + (STEADY * b / (c * P1)) ** 2)))
        rows[name] = v
    rows["train at 780 nm"] = near["train"]
    for name, v in rows.items():
        print("%-24s with 1e4, 1e5 and 1e6 atoms: %s" % (name, np.round([v[4], v[8], v[12]], 3).tolist()), flush=True)
    O.save(RESULTS, "limits.json", dict(atoms=ATOMS.tolist(), train_atoms=q["atoms"], P1=P1, moved=moved, rows=rows))


# a second route -----------------------------------------------------------------------------------------------------------------------------------------------------
def _routed(job):
    """the share of the atoms of n = 1 that a sweep moves to n = 0 of the other level: an atom of two levels on a classical orbit in the depth U J_0^2, with nothing of the program above but the starting points of its cloud"""
    from scipy.special import j0, j1
    from core import constants as C, trap
    P, us, dt = job
    cld = EN.cloud(COUNTED, "chapter 45", 16)
    pos, vel = (v if v.shape[0] == 2 else v.T for v in (np.array(cld.pos, float), np.array(cld.vel, float)))          # um and um/us
    w, k, per_uK = cld.weights[cld.atom] / cld.counts[cld.atom], trap.U01 / trap.core_radius_um(), 1e-6 * C.KB / C.MASS
    depth_uK, axial_kHz, side, wall = trap.depth_uK(), trap.axial_frequency_kHz(), 2 * L.lamb_dicke(), trap.core_radius_um()
    one, none, count = np.ones(pos.shape[1], complex), np.zeros(pos.shape[1], complex), int(us / dt)

    def pull(q):
        r = np.maximum(np.hypot(*q), 1e-9)
        return -2 * per_uK * depth_uK * k * j0(k * r) * j1(k * r) * q / r
    inside, a = np.ones(pos.shape[1], bool), pull(pos)
    for i in range(count):
        vel += 0.5 * dt * a
        pos += dt * vel
        a = pull(pos)
        vel += 0.5 * dt * a
        r = np.hypot(*pos)
        inside &= r < 0.94 * wall
        p, t = j0(k * np.minimum(r, wall)) ** 2, (i + 0.5) / count
        s = 0.5 * min(min(t, 1 - t) / EDGE, 1.0)
        strong = 2e-3 * np.pi * L.rabi_kHz(P) * side * p ** 0.75 * (0.42 - 0.5 * np.cos(2 * np.pi * s) + 0.08 * np.cos(4 * np.pi * s))
        off = 2e-3 * np.pi * (axial_kHz * np.sqrt(np.maximum(p, 1e-9)) - (FIRST + (LAST - FIRST) * t))
        g = np.sqrt(strong ** 2 + off ** 2) + 1e-15
        c, q = np.cos(0.5 * g * dt), -1j * np.sin(0.5 * g * dt) / g
        one, none = (c + q * off) * one + q * strong * none, q * strong * one + (c - q * off) * none
    return float(np.where(inside, np.abs(none) ** 2, 0) @ w / (inside @ w))


def route():
    known = {(r["power_mW"], r["length_us"], r["level"]): r["share"] for r in O.load(RESULTS, "sweeps.json")["rows"]}
    jobs = [(P, us, 0.05) for P, us in ((10.0, 2000.0), (20.0, 1000.0), (100.0, 1000.0))]
    with Pool(min(WORKERS, len(jobs))) as pool:
        rows = [dict(power_mW=j[0], length_us=j[1], share=v, program=known[j[0], j[1], 1]) for j, v in zip(jobs, pool.map(_routed, jobs))]
    q = O.load(RESULTS, "modulator.json")                          # with the modulator in a lattice beam at 90 degrees the sideband has twice its strength, as with four times the power
    P = 4 * MODULATED_MW * q["lines"]["%g" % INDICES[1]][1]
    rows.append(dict(power_mW=P, length_us=BASE[1], share=_routed((P, BASE[1], 0.05)), program=q["locked"][-1], locked=True))
    for r in rows:
        print("%g mW, %g us: %.3f against %.3f" % (r["power_mW"], r["length_us"], r["share"], r["program"]), flush=True)
    O.save(RESULTS, "route.json", dict(rows=rows))


def headline():
    q = O.load(RESULTS, "cooling.json")
    r, k = next(r for r in q["rows"] if (r["power_mW"], r["extinction_dB"]) == (100.0, 20.0)), q["times_us"].index(1e4)
    O.save(RESULTS, "headline.json", dict(n_10ms=r["n_t"][k], sem=r["sem_t"][k], start="default", label="%s, sweeps", what="sweeps with 100 mW of the lattice light in the resonant line at 20 dB, <n> after 10 ms"))


STAGES = dict(theory=theory, sweeps=sweeps, errors=errors, spectrum=spectrum, cooling=cooling, heated=heated, microwave=microwave, turned=turned, modulator=modulator, limits=limits, route=route, headline=headline)

if __name__ == "__main__":
    os.makedirs(RESULTS, exist_ok=True)
    os.makedirs(UNITS, exist_ok=True)
    for name in " ".join(sys.argv[1:]).split() or STAGES:
        print(name, flush=True)
        STAGES[name]()
