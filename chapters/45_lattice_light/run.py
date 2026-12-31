"""The computations of chapter 45: Raman pulses with the light of the lattice, and a microwave in their place. Each stage writes a file in results/, which plots.py and checks.py read:

    python run.py theory     results/theory.json    the ratio of the vector to the scalar light shift, the Rabi frequency against the power, the sidebands of the sites and their displacement against the angle of the polarizations
    python run.py sweeps     results/sweeps.json    the share of the atoms of n = 0, 1 and 2 that one sweep over the red sidebands moves to F = 2, against the power of the second beam in its resonant line
    python run.py errors     results/errors.json    the same for n = 1 and one power with an error of the frequency, for three initial temperatures, and with another shape of the pulse
    python run.py elliptical results/elliptical.json the same for n = 1 and one power in elliptical lattice light, whose circular part shifts the two sublevels against each other
    python run.py felt       results/felt.json      the estimate of ⟨n⟩ of both pairs of the D2 line with the light of one EOM held while the lattice light gets a circular part
    python run.py alone      results/alone.json     the same on |1,-1> -> |1,0> in a field across the fiber, for which AOMs alone make the second beam, and what the pump that counts the atoms does in impure light
    python run.py spectrum   results/spectrum.json  the share of the atoms of each axial level that a pulse of a fixed frequency moves
    python run.py cooling    results/cooling.json   <n> of moving clouds that sweeps on |1,0> -> |2,0> and linearly polarized pumping light cool, for several powers and purities
    python run.py heated     results/heated.json    what a lattice that heats the atoms adds to <n> of these clouds and to that of EIT cooling, from the estimates
    python run.py microwave  results/microwave.json the share of the atoms of n = 0, 1 and 2 that one sweep of a microwave moves in a lattice whose polarizations stand at 45 degrees
    python run.py turned     results/turned.json    EIT cooling in such lattices against the angle
    python run.py modulator  results/modulator.json the share of the atoms of n = 1 that one sweep moves with the modulator in the second beam, for two modulation indices, and the lines of the modulated beam
    python run.py arm        results/arm.json      the same with the modulator in a lattice beam, whose light is elliptical, against the ellipse and against the index, and with a carrier that an imperfect modulation leaves
    python run.py searched   results/searched.json the estimate of ⟨n⟩ of both pairs of the D2 line in this elliptical light, with the light of one EOM held and with every setting searched again
    python run.py quarter    results/quarter.json  the light of the clock pair in this elliptical light with a quarter of it returned, for the program experiment.py
    python run.py experiment results/experiment.json the whole experiment (experiment.py) with 18432 atoms in each case, for three extinction ratios and with and without partners
    python run.py factor     results/factor.json   the factor that corrects the <n> of the counts, from results/calibration.json, which holds the axial levels of 24 cooled clouds, each in an apparatus of its own, at every distance from the
                                                  axis, and the share of the atoms of a level that a sweep moves there
    python run.py moving     results/moving.json    <n> of an atom in the ground level after 10 ms in the pattern that the second beam forms with the lattice beam from above, against the difference of their frequencies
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
from core import ensemble as EN, experiment as X, keep, lattice_raman as L, motion as MO, optima as OPT, optimize as O, raman_cooling as RC, raman_schemes as RS, shelving as SH          # noqa: E402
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
    kind, strength, us, level, first, last, start, shape = job[:8]
    L.use(L.microwave if kind == "microwave" else L.light)
    rabi, other = (strength, (2, -2)) if kind == "microwave" else (L.rabi_kHz(strength) / np.sqrt(6), (1, 0)) if kind == "zeeman" else (L.rabi_kHz(strength), (2, -1))
    moved = dict(steady_kHz=-moved_kHz(float(kind.split()[1])), follow=CENTER) if kind.startswith("circular") else {}
    pulse = L.Sweep(first, rabi, us, last, edge=EDGE, **moved) if shape == "constant" else RC.Pulse(first, rabi, us, last)
    cld = EN.cloud(COUNTED, "chapter 45", 16, start)
    core = RC.Core(FIELD_G, [RC.Pump(2, 3, -25.0, 1, -1, 12.0)], [pulse], home=(1, -1), other=other, levels=max(8, level + 5), nodes=radii)
    r = RC.follow(core, [("pulse", 0)], SH.Atoms(cld, level), [RC.clocked(us)], 45 + level, state=waited(cld, level, *job[8:]))
    up = 1 - r["home"] if kind == "zeeman" else r["upper"][0]     # |1,0> is a sublevel of F = 1 as well
    w, ok = cld.weights[cld.atom] / cld.counts[cld.atom], np.isfinite(up)
    return float(np.where(ok, up, 0) @ w / (ok @ w))


def shared():
    """(k, parts) of FARM_PART = k/parts: a process that computes every parts-th job of a stage alone, stores it in units/ and writes no results"""
    return tuple(int(v) for v in os.environ.get(keep.PART, "0/1").split("/"))


LATER_US = 74.0                                                    # the orbits of a cloud are fixed, and a further sample of them starts the sweep this much later


def waited(cld, level, later=0):
    """the state of the atoms of a cloud on their orbits after later times LATER_US without a pulse, and None at the start"""
    if not later:
        return None
    still = RC.Core(FIELD_G, [RC.Pump(2, 3, -25.0, 1, -1, 12.0)], [RC.Pulse(FIRST, 0.0, LATER_US * later)], home=(1, -1), other=(2, -1), levels=max(8, level + 5), nodes=96)
    return RC.follow(still, [("pulse", 0)], SH.Atoms(cld, level), [RC.clocked(LATER_US * later)], 45)["state"]


def _counted(job):
    kind, strength, us, level, first, last, start, shape, later = (*job, 0)[:9]
    radii = RADII.get(level, 128)
    key = "%s_%g_%g_%d_%g_%s_%s_%s" % (kind.replace(" ", ""), strength, us, level, first, "fixed" if last is None else "%g" % last, start, shape) + ("_%d" % later if later else "")
    return keep.unit(UNITS, key, [COUNTED, EDGE, FIELD_G, radii] + ([LATER_US] if later else []), lambda: sweep(job, radii))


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


SAMPLES = 4                                                        # of the orbits of the cloud, for the elliptical light and for the modulator in a lattice beam
CIRCULAR, CENTER, WIDER_KHZ = (0.0, 0.1, 0.2, 0.34, 0.45, 0.57, 0.8), 0.57, 60.0          # the circular parts of the lattice light on both sides of zero, the profile of the mode for which the sweep stands on the carrier, and
                                                                   # how much farther from the carrier a wider sweep begins, at the same rate


def elliptical():
    """the circular part C of the lattice light moves the line of an atom by kappa C U p(r). The sweep on the red side of n = 1 -> 0 is, with the other sign of C, that on the blue side of n = 0 -> 1"""
    P, us = BASE
    parts = sorted({s * c for c in CIRCULAR for s in (-1, 1)})
    longer = us * (1 + WIDER_KHZ / (FIRST - LAST))
    jobs = [("circular %g" % c, P, t, 1, FIRST + more, LAST, "default", "constant", k) for t, more in ((us, 0.0), (longer, WIDER_KHZ)) for k in range(SAMPLES) for c in parts]
    part, count = shared()
    if count > 1:
        return many(jobs[part::count])
    v = np.reshape(many(jobs), (2, SAMPLES, len(parts)))
    for i, c in enumerate(parts):
        print("circular part %+.2f, line moved by %+.0f kHz on the axis: %.4f of n = 1, with the wider sweep %.4f" % (c, moved_kHz(c), *v[:, :, i].mean(1)), flush=True)
    strong = [0.0, 0.34, 0.57, 0.8]                                # the atoms of n = 0 that the wider sweep moves on their carrier, which the circular part brings nearer to its end
    false = many([("circular %g" % c, P, longer, 0, FIRST + WIDER_KHZ, LAST, "default", "constant") for c in strong])
    print("n = 0, wider sweep:", dict(zip(strong, np.round(false, 6))), flush=True)
    O.save(RESULTS, "elliptical.json", dict(false_circular=strong, false=false, power_mW=P, length_us=us, circular=parts, axis_kHz=[moved_kHz(c) for c in parts], samples=v[0].tolist(), share=v[0].mean(0).tolist(), wider_kHz=WIDER_KHZ, wider_us=longer, wider_samples=v[1].tolist(), wider=v[1].mean(0).tolist()))


def _felt(job):
    name, c = job
    config.LATTICE_CIRCULAR = c                                    # in a process of its own, since the sites of a lattice are kept
    from core import level_rates as LR
    r = next(r for r in O.load(folder(14), "equal.json")["rows"] if r["name"] == name and r["extinction_dB"] is None)
    try:
        return float(LR.Estimate(*OPT.point(name, r["y"]), count=16).mean())
    except ValueError:                                             # two tones of the held light meet a two-photon resonance of other sublevels, which the model refuses
        return None


def felt():
    jobs = [(name, c) for name in TURNED for c in (0.0, -0.1, -0.2, 0.1, 0.2)]
    with Pool(WORKERS, maxtasksperchild=1) as pool:
        v = pool.map(_felt, jobs, chunksize=1)
    print(dict(zip(jobs, v)), flush=True)
    O.save(RESULTS, "felt.json", dict(rows=[dict(name=n, circular=c, n=x) for (n, c), x in zip(jobs, v)]))


moved_kHz = L.moved_kHz


def across_fiber(circular, B_G=3.0):
    """the ground level 5S1/2 with its hyperfine structure in a field across the fiber, with the circular part of the lattice light along it: the elements of 2S along the fiber from |1,-1> to |2,-2> and |1,0> of the field, and how
    far the circular part moves |1,-1> -> |2,-2>, from the whole Hamiltonian and from Eq. (A45.8)"""
    from core import constants as C
    m = np.array([1.5, 0.5, -0.5, -1.5])
    up = np.diag(np.sqrt(1.5 * 2.5 - m[1:] * (m[1:] + 1)), 1)
    I = [np.kron(v, np.eye(2)) for v in (0.5 * (up + up.T), -0.5j * (up - up.T), np.diag(m))]
    S = [np.kron(np.eye(4), 0.5 * np.array(v)) for v in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]
    F = [a + b for a, b in zip(I, S)]
    hfs, muB = C.LEVELS["5S1/2"]["A_MHz"], C.MU_B_MHZ_PER_G

    def levels(c):                                                 # the field along x, the fiber along z. The circular part shifts |2,2> of the fiber by kappa c U
        H = hfs * sum(a @ b for a, b in zip(I, S)) + 2.0 * muB * B_G * S[0] + 1e-3 * moved_kHz(c) * 2 * S[2]
        E, V = np.linalg.eigh(H)
        where = lambda f, k: int(np.argmin([abs(np.vdot(V[:, i], F[0] @ V[:, i]).real - k) + abs(np.vdot(V[:, i], sum(a @ a for a in F) @ V[:, i]).real - f * (f + 1)) for i in range(8)]))
        return E, V, where
    E, V, where = levels(0.0)
    a, b, z = where(1, -1), where(2, -2), where(1, 0)
    element = lambda i: float(abs(np.vdot(V[:, i], 2 * S[2] @ V[:, a])))
    moved, _, _ = levels(circular)
    B_C = 1e-3 * moved_kHz(circular) / muB
    return dict(to_22=element(b), to_10=element(z), whole_kHz=float(1e3 * abs((moved[b] - moved[a]) - (E[b] - E[a]))), formula_kHz=float(1e3 * 1.5 * muB * B_C ** 2 / (2 * B_G)))


ALONE_MW, PHOTONS = (60.0, 120.0, 240.0), 5.0                      # of the second beam from an AOM, all of it in the resonant line, and the length of the pump in photons of an atom in |1,0>


def alone():
    """in a field across the fiber the light of the lattice and of the second beam joins |1,-1> to |1,0>, with the strength of <1,0|g_F F_x|1,-1> = 1 / (2 sqrt 2) in place of <2,-1|2 S_z|1,-1> = sqrt(3) / 2 and thus of
    1 / sqrt(6). The sigma- light near F = 1 -> F' = 1 of the D2 line then takes the atoms of |1,0> to F = 2, with the lattice off. Its wrong component acts on |1,-1>"""
    P, us = BASE
    v = many([("zeeman", W, us, 1, FIRST, LAST, "default", "constant") for W in ALONE_MW])
    pump = [dict(extinction_dB=dB, moved=pumped(0, dB), kept=pumped(-1, dB)) for dB in (None, 30.0, 25.0, 20.0, 15.0, 10.0)]
    for W, s in zip(ALONE_MW, v):
        print("%.0f mW: %.4f of n = 1" % (W, s), flush=True)
    for r in pump:
        print("pump of %s dB: %.4f of |1,0> and %.4f of |1,-1> in F = 2" % (r["extinction_dB"], r["moved"], r["kept"]), flush=True)
    O.save(RESULTS, "alone.json", dict(length_us=us, powers_mW=ALONE_MW, share=v, photons=PHOTONS, pump=pump))


def pumped(m, dB, step=0.005):
    """the share of the atoms of |1, m> that the pump brings to F = 2 while an atom of |1,0> would scatter PHOTONS photons, from the rates of its two circular components on all transitions of the D2 line from F = 1"""
    from core import constants as C, d1, structure
    S = d1.Structure(FIELD_G, 0.0, 0.0, "D2", "full")
    states, excited, wrong = structure.STATES, S.excited, 0.0 if dB is None else 10 ** (-dB / 10) / (1 + 10 ** (-dB / 10))
    top = {e: S.frequency((1, 0), e, 0.0) for e in excited}        # of the free atom in the field of the cooling, as the lattice is off
    light = top[1, -1]
    ends = {e: np.array([sum(abs(S.A[q][excited.index(e), i]) ** 2 for q in (-1, 0, 1)) for i in range(len(states))]) for e in excited}
    rate = {}
    for k in (-1, 0, 1):
        for q, share in ((-1, 1 - wrong), (1, wrong)):
            for F in (0, 1, 2):
                if (F, k + q) in excited:
                    off = light - S.frequency((1, k), (F, k + q), 0.0)
                    rate[k, (F, k + q)] = share * abs(S.L[q][excited.index((F, k + q)), states.index((1, k))]) ** 2 / (1 + (2 * off / C.D2["gamma_MHz"]) ** 2)
    unit = rate[0, (1, -1)] / (1 - wrong)
    here, up = {k: float(k == m) for k in (-1, 0, 1)}, 0.0
    for _ in range(int(PHOTONS / step)):
        flows = [(k, e, here[k] * r / unit * step) for (k, e), r in rate.items()]
        for k, e, f in flows:
            w = ends[e] / ends[e].sum()
            here[k] -= f
            for j in here:
                here[j] += f * w[states.index((1, j))]
            up += f * sum(x for x, g in zip(w, states) if g[0] == 2)
    return float(up)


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
MODULATED_MW, INDICES = 30.0, (1.841, 2.405)                       # the modulated light in the core, the index of the strongest first sideband and that of an empty carrier


def modulator():
    from scipy.special import jv
    line = {b: float(MODULATED_MW * jv(1, b) ** 2) for b in INDICES}
    v = many([("light", line[b], BASE[1], 1, FIRST, LAST, "default", "constant") for b in INDICES])
    out = dict(modulated_mW=MODULATED_MW, length_us=BASE[1], lines={"%g" % b: [float(jv(n, b) ** 2) for n in range(4)] for b in INDICES}, second={"%g" % b: s for b, s in zip(INDICES, v)})
    print("second beam %s" % np.round(v, 4).tolist(), flush=True)
    O.save(RESULTS, "modulator.json", out)


ARM = dict(ratio=0.34, index=0.42, first=405.0, last=145.0, length_us=2600.0)          # the modulator in a lattice beam: the ratio of the axes of its ellipse, the index, and the sweep below the middle of the two sidebands (kHz)
ELLIPSES, ARM_INDICES, CROSSED_DEG = (0.0, 0.1, 0.2, 0.34, 0.5), (0.15, 0.25, 0.42, 0.6, 0.84, 1.1), 20.0          # CROSSED_DEG: between two linear polarizations
IMPERFECT_KHZ, TURNED_DEG = 5.0, (5.0, 10.0, 20.0)                 # the carrier of an amplitude modulation of 10 percent, and the angle between the long axis of the ellipse and the polarization of the other beam


def arm_power_mW(ratio, index, turned=0.0):
    """the power of the crossed part of one first sideband of the modulated lattice beam"""
    from scipy.special import jv
    return float(1e3 * config.TRAP_POWER_W * (L.ellipse(ratio, index, turned)[1] * jv(1, index)) ** 2)


def _arm(job):
    """the share of the atoms of a level that the sweep on one side of the middle moves. The sweep on the blue side of n = 0 -> 1 is the mirror image of that on the red side of n = 1 -> 0 in light of the other sense"""
    ratio, index, turned, side, level, carrier, later = job

    def compute():
        C, _, phase, depth = L.ellipse(ratio, index, turned)
        power = arm_power_mW(ratio, index, turned)
        rabi = L.rabi_kHz(max(power, 1e-9))
        L.use(L.arm, phase_deg=phase, carrier=carrier / rabi, depth=depth)
        same = dict(steady_kHz=-moved_kHz(side * C), follow=CENTER)
        settings = dict(home=(1, -1), other=(2, -1), levels=max(8, level + 5), nodes=RADII.get(level, 96))
        pumps, cld = [RC.Pump(2, 3, -25.0, 1, -1, 12.0)], EN.cloud(COUNTED, "chapter 45", 16)
        core = RC.Core(FIELD_G, pumps, [L.Sweep(ARM["first"], rabi, ARM["length_us"], ARM["last"], edge=EDGE, **same)], **settings)
        up = RC.follow(core, [("pulse", 0)], SH.Atoms(cld, level), [RC.clocked(ARM["length_us"])], 45 + level, state=waited(cld, level, later))["upper"][0]
        w, ok = cld.weights[cld.atom] / cld.counts[cld.atom], np.isfinite(up)
        return float(np.where(ok, up, 0) @ w / (ok @ w))
    return keep.unit(UNITS, "ratio_%g_%g_%g_%+d_%d_%g_%d" % (ratio, index, turned, side, level, carrier, later), [COUNTED, EDGE, FIELD_G, sorted(ARM.items()), LATER_US, RADII.get(level, 96)], compute)


def arm():
    a, b = ARM["ratio"], ARM["index"]
    sides = (1, -1)
    jobs = [(x, b, 0.0, s, 1, 0.0, 0) for x in ELLIPSES for s in sides] + [(a, i, 0.0, s, 1, 0.0, 0) for i in ARM_INDICES for s in sides] + [(a, i, 0.0, 1, 2, 0.0, 0) for i in ARM_INDICES] + [(a, b, 0.0, s, 1, 0.0, k) for k in range(SAMPLES) for s in sides]
    jobs += [(a, b, t, s, 1, 0.0, 0) for t in TURNED_DEG for s in sides] + [(a, b, 0.0, s, 1, IMPERFECT_KHZ, 0) for s in sides] + [(0.0, b, CROSSED_DEG, 1, 1, 0.0, 0)]          # the last one: linear beams at an angle, which drive the carrier alone
    jobs += [(a, b, t, 1, 0, 0.0, 0) for t in (0.0, *TURNED_DEG)] + [(a, b, 0.0, 1, 0, IMPERFECT_KHZ, 0)]
    jobs = list(dict.fromkeys(jobs))
    k, parts = shared()
    with Pool(WORKERS) as pool:
        got = dict(zip(jobs[k::parts], pool.map(_arm, jobs[k::parts], chunksize=1)))
    if parts > 1:
        return
    names = ("ratio", "index", "turned", "side", "level", "carrier_kHz", "later")
    rows = [dict(zip(names, j), share=v) for j, v in got.items()]
    for r in rows:
        print("ellipse %.2f, index %.2f, turned %4.1f, side %+d, n = %d, carrier %g kHz, sample %d: %.6f" % (*(r[k] for k in names), r["share"]), flush=True)
    kHz = lambda ratio, index, turned=0.0: (lambda e, P: dict(carrier=float(2 * abs(np.cos(np.radians(e[2]))) * L.rabi_kHz(P)), sideband=float(2 * abs(np.sin(np.radians(e[2]))) * 2 * L.lamb_dicke(e[3]) * L.rabi_kHz(P))))(L.ellipse(ratio, index, turned), max(arm_power_mW(ratio, index, turned), 1e-12))
    O.save(RESULTS, "arm.json", dict(ARM, circular=L.ellipse(a, b)[0], depth=L.ellipse(a, b)[3], line_mW=arm_power_mW(a, b), strengths=dict(ellipse=kHz(a, b), linear=kHz(0.0, b, CROSSED_DEG), turned={"%g" % t: kHz(a, b, t) for t in TURNED_DEG}), rows=rows))


class One:                                                         # a pool of the process that calls it
    def map(self, f, jobs, chunksize=1):
        return [f(j) for j in jobs]


def _searched(job):
    name, c, dB = job
    config.LATTICE_CIRCULAR = c                                    # in a process of its own, since the sites of a lattice are kept

    def compute():
        rows = [r for r in O.load(folder(14), "equal.json")["rows"] if r["name"] == name and r["extinction_dB"] in (None, dB)]
        held = OPT.mean_estimates(name, [next(r["y"] for r in rows if r["extinction_dB"] == dB)], One(), dB)[0]
        q = OPT.search(name, [r["y"] for r in rows] + OPT.KNOWN[name], One(), dB, rounds=14, best=1)
        return dict(held=float(held) if np.isfinite(held) else None, n=q["n"], y=q["y"])
    return keep.unit(UNITS, "searched_%s_%g_%s" % (name.replace(", ", "_").replace(" ", "_"), c, "pure" if dB is None else "%g" % dB), [name, c, dB], compute)


def searched():
    c = round(L.ellipse(ARM["ratio"], 0.0)[0], 2)                      # with the drive of the modulator off
    jobs = [(name, s * c, dB) for name in TURNED for dB in (None, 20.0, 10.0) for s in (1, 0, -1)]
    k, parts = shared()
    with Pool(WORKERS, maxtasksperchild=1) as pool:
        v = pool.map(_searched, jobs[k::parts], chunksize=1)
    if parts > 1:
        return
    for j, r in zip(jobs, v):
        print("%s, circular part %+.2f, %s dB: held %s, searched %.5f" % (*j, r["held"], r["n"]), flush=True)
    O.save(RESULTS, "searched.json", dict(circular=c, rows=[dict(name=n, circular=x, extinction_dB=dB, **r) for (n, x, dB), r in zip(jobs, v)]))


# one run of the whole experiment -------------------------------------------------------------------------------------------------------------------------------------
RUNS, TOGETHER, CASES = 192, 6, ((20.0, 1.4), (15.0, 1.4), (10.0, 1.4), (20.0, 0.0), (10.0, 0.0))          # (the extinction ratio, the partners of an atom)


def _quarter(dB):
    X.prepare()                                                    # in a process of its own, as in _searched

    def compute():
        starts = [r["y"] for r in O.load(folder(16), "returned.json")["rows"] if (r["name"], r["R"]) == (X.SCHEME, X.RETURNED)]
        starts += [r["y"] for r in O.load(RESULTS, "searched.json")["rows"] if (r["name"], r["circular"]) == (X.SCHEME, X.CIRCULAR)]
        q = OPT.search(X.SCHEME, starts, One(), dB, rounds=20, best=2)
        return dict(n=q["n"], y=q["y"])
    return keep.unit(UNITS, "quarter_%g" % dB, [X.SCHEME, X.CIRCULAR, X.RETURNED, dB], compute)


def quarter():
    values = sorted({c[0] for c in CASES}, reverse=True)
    with Pool(min(WORKERS, len(values)), maxtasksperchild=1) as pool:
        rows = [dict(name=X.SCHEME, circular=X.CIRCULAR, returned=X.RETURNED, extinction_dB=dB, **r) for dB, r in zip(values, pool.map(_quarter, values, chunksize=1))]
    print({r["extinction_dB"]: round(r["n"], 5) for r in rows}, flush=True)
    O.save(RESULTS, "quarter.json", dict(rows=rows))


def _loaded(run):
    X.prepare()
    return keep.unit(UNITS, "experiment_loaded_%d" % run, [X.LOADED, X.GROUP, X.SPEED, X.REFLECTED], lambda: X.loaded([run])[0])


def _run(job):
    (dB, partners), run = job
    X.prepare()
    return keep.unit(UNITS, "experiment_%g_%g_%d" % (dB, partners, run), [dB, partners, X.settings(dB), X.GROUP, X.DRAWN], lambda: X.cooled(dB, run, _loaded(run), partners))


def groups():
    """the runs whose field lies on one step of the grid, in groups of at most TOGETHER that share the propagators of a sweep: (step, number of the group, runs)"""
    steps = {}
    for r in range(RUNS):
        steps.setdefault(X.field_step(r, 10.0), []).append(r)
    return [(k, i // TOGETHER, runs[i:i + TOGETHER]) for k, runs in sorted(steps.items()) for i in range(0, len(runs), TOGETHER)]


def _swept(job):
    (step, number, runs), side = job
    X.prepare()

    def compute():
        core = X.sweep(step, side)
        return [[[X.counted(core, r, _run((c, r)), wait) for wait in (0.0, X.WAIT_MS)] for r in runs] for c in CASES]
    return keep.unit(UNITS, "experiment_sweep_%+d_%d_%+d" % (step, number, side), [CASES, runs, [X.settings(c[0]) for c in CASES], X.RATIO, X.INDEX], compute)


def experiment():
    """docs/TESTING.md: the program experiment.py with RUNS runs for each of the cases. FARM_PART shares the groups of runs among several computers"""
    k, parts = shared()
    mine = groups()[k::parts]
    chosen = [r for _, _, runs in mine for r in runs]
    jobs = [(c, r) for c in CASES for turn in (0, 1) for r in chosen if r % 2 == turn]          # the runs in the same light in a row, which a process keeps
    with Pool(WORKERS, maxtasksperchild=2) as pool:
        atoms = pool.map(_loaded, chosen, chunksize=1)
        runs = dict(zip(jobs, pool.map(_run, jobs, chunksize=6)))
        both = [(g, side) for g in mine for side in (1, -1)]
        swept = pool.map(_swept, both, chunksize=1)
    if parts > 1:
        return
    rows, order = [], [r for _, _, members in mine for r in members]
    for i, c in enumerate(CASES):
        pairs = [[[swept[2 * g + a][i][j][wait] for a in (0, 1)] for wait in (0, 1)] for g, (_, _, members) in enumerate(mine) for j in range(len(members))]
        q = X.summary([runs[c, r] for r in order], [r % 2 for r in order], [p[0] for p in pairs], [p[1] for p in pairs])
        rows.append(dict(extinction_dB=c[0], partners=c[1], **q))
        print("%g dB, %g partners: <n> = %.4f +- %.4f, from the counts %.4f +- %.4f, ratio %.2f +- %.2f, excited over ground %.4f" % (*c, q["n"], q["sem"], q["reading"], q["reading_sem"], q["over"], q["over_sem"], q["odds"]), flush=True)
    mean = lambda key: float(np.mean([a[key] for a in atoms]))
    levels, up = [], []                                            # of the atoms in |1,-1> at the sweep over the red sideband, and what it moves of each level
    for g, (_, _, members) in enumerate(mine):
        for i, c in enumerate(CASES):
            for j, r in enumerate(members):
                for w, wait in enumerate((0.0, X.WAIT_MS)):
                    s, n = X.at_the_sweep(r, runs[c, r], wait)
                    moved = np.array(swept[2 * g][i][j][w]["up"])
                    ok = (s == X.STATES.index((1, -1))) & (moved >= 0)
                    levels.append(n[ok])
                    up.append(moved[ok])
    levels, up = np.concatenate(levels), np.concatenate(up)
    by_level = [float(up[levels == n].mean()) for n in range(5)]
    print("moved by the red sweep of n = 0 to 4:", np.round(by_level, 4).tolist(), flush=True)
    O.save(RESULTS, "experiment.json", dict(moved=by_level, rows=rows, level=float(np.mean(np.concatenate([a["level"] for a in atoms]))), **{key: mean(key) for key in ("captured", "carried", "time_ms", "across_uK", "along_uK")}))


def collided(n, partners, heating=28.0):
    """what the collisions between the end of the cooling and the counts do to a reading, for a thermal cloud with the mean n: the slope of the readings against the wait (quanta per s), and the <n> at the end of the cooling from their
    straight line, over that without collisions. The program experiment.py leaves these collisions out. An atom that has collided gets a thermal distribution with the mean quanta of a collision (chapter 23)"""
    from scipy.linalg import expm
    from core.collisions import Partners
    from core import trap, constants as C
    k = np.arange(60)
    moved = O.load(RESULTS, "experiment.json")["moved"]            # the share that the red sweep moves of each level
    red = np.interp(k, np.arange(len(moved)), moved)
    blue = np.append(red[1:], red[-1])
    Q = np.diag(-(2.0 * k + 1)) + np.diag(k[1:].astype(float), -1) + np.diag(k[1:].astype(float), 1)
    Q[-1, -1] = -float(len(k) - 1)
    thermal = lambda m: (m / (1 + m)) ** k / (1 + m)
    one = Partners(1, config.STARTS["default"][0])
    z0 = 1e-3 * trap.gravity()["x0_nm"]                            # the zero-point amplitude (um)
    rate, quanta = 1e6 * one.rate(z0), one.rate(z0, heat=True) * C.KHZ_PER_UK / trap.axial_frequency_kHz()
    hot, first, out = thermal(quanta), 1e-6 * (X.COLLECT_US + 0.5 * X.SWEEP_US), []
    for N in (0.0, partners):
        y = []
        for t in (first, first + 1e-3 * X.WAIT_MS):
            hit = 1 - np.exp(-rate * N * t)
            P = (1 - hit) * expm(heating * t * Q) @ thermal(n) + hit * expm(0.5 * heating * t * Q) @ hot
            y.append(P @ red / (P @ blue - P @ red))
        slope = (y[1] - y[0]) / (1e-3 * X.WAIT_MS)
        out.append((slope, y[0] - slope * first))
    return dict(partners=partners, n=n, slope_per_s=[float(s) for s, _ in out], ratio=float(out[1][1] / out[0][1]))


def factor():
    """<n> over its value from the counts for the 24 clouds of results/calibration.json, and a straight line against the impurity of the light, 10^(-dB/10). The counts are those of a sweep over each sideband at once and after a wait, less those
    without a sweep. None of these clouds belongs to the stage experiment, so that its runs test the factor"""
    from scipy.linalg import expm
    q, k = O.load(RESULTS, "calibration.json"), np.arange(30)
    Q = np.diag(-(2.0 * k + 1)) + np.diag(k[1:].astype(float), -1) + np.diag(k[1:].astype(float), 1)          # heating by one quantum per unit of time
    Q[-1, -1] = -float(len(k) - 1)

    def smooth(side, level):
        """the share that a sweep moves against the distance from the axis: a polynomial of the fourth order through the clouds of the table"""
        s = q["sweeps"]["%s %d" % (side, level)]
        r, w, c = np.array(s["radii_um"]), np.array(s["weight"], float), np.array(s["counted"], float)
        mean = np.nansum(np.where(np.isfinite(c), c * w, 0), 0) / np.maximum(np.sum(np.where(np.isfinite(c), w, 0), 0), 1e-30)
        w = w.sum(0)
        ok = (w > 1e-3 * w.max()) & np.isfinite(mean)
        ok[0] = False
        fit = np.poly1d(np.polyfit(r[ok], mean[ok], 4, w=np.sqrt(w[ok])))
        return lambda x: np.clip(fit(np.minimum(x, r[ok].max())), 0.02, 0.98)
    moved, waits, parts, out = {key: smooth(*key) for key in (("red", 1), ("red", 2), ("blue", 1), ("blue", 2))}, (0.0, X.WAIT_MS), np.array([0.75, 0.25]), []
    times = np.array(waits) + 1e-3 * (X.COLLECT_US + 0.5 * X.SWEEP_US)
    for row in q["rows"]:
        P, y = np.array(row["table"]), []
        P = np.pad(P, ((0, 0), (0, len(k) - P.shape[1])))
        r = (np.arange(len(P)) + 0.5) * q["step_um"]
        red = np.column_stack([np.full(len(r), q["false"]), moved["red", 1](r)] + [moved["red", 2](r)] * (len(k) - 2))
        blue = np.column_stack([moved["blue", 1](r)] + [moved["blue", 2](r)] * (len(k) - 1))
        for t in times:
            here, none = P @ expm(1e-3 * row["heat_per_s"] * t * Q).T, row["in_2"] + X.CROSSED
            a, b = float(np.sum(here * red)) + none, float(np.sum(here * blue)) + none
            y.append((a - none) / (b - a))
        slope = (y[1] - y[0]) / (times[1] - times[0])
        out.append(dict(extinction_dB=row["extinction_dB"], n=row["n"], reading=float(y[0] - slope * times[0])))
    b, a = np.polyfit([10 ** (-0.1 * r["extinction_dB"]) for r in out], [r["n"] / r["reading"] for r in out], 1)
    O.save(RESULTS, "factor.json", dict(rows=out, line=[float(a), float(b)], factors={"%g" % dB: float(a + b * 10 ** (-0.1 * dB)) for dB in (20.0, 15.0, 10.0)}, spread=float(np.std([r["n"] / r["reading"] / (a + b * 10 ** (-0.1 * r["extinction_dB"])) for r in out], ddof=2)),
                                       waited=collided(0.035, 1.4)))
    print(O.load(RESULTS, "factor.json")["waited"], flush=True)
    print("the factor is %.3f + %.2f times the impurity: " % (a, b) + ", ".join("%.3f at %g dB" % (a + b * 10 ** (-0.1 * dB), dB) for dB in (20.0, 15.0, 10.0)), flush=True)


APART_MHZ = np.unique(np.concatenate([np.geomspace(0.2, 1.2, 110), np.geomspace(1.2, 7000.0, 26), [110.0]]))          # the differences of the two frequencies


def _moving(D):
    return L.heated_by_beat(D, MODULATED_MW)


def driven(D, P_mW=MODULATED_MW, wrong_dB=10.0):
    """<n> of Eq. (A45.10): an oscillator that the force of the moving pattern begins to drive at once"""
    from core import constants as C, trap
    wrong, w, z0 = 10 ** (-wrong_dB / 10) / (1 + 10 ** (-wrong_dB / 10)), 2e3 * np.pi * trap.axial_frequency_kHz(), L.lamb_dicke() * config.TRAP_WAVELENGTH_NM * 1e-9 / (2 * np.pi)
    U = 1e6 * C.H * trap.depth_MHz() / 4
    F = 4 * (2 * np.pi / (config.TRAP_WAVELENGTH_NM * 1e-9)) * U * np.sqrt(1e-3 * P_mW * wrong / config.TRAP_POWER_W)
    return float((F / (2 * C.MASS * 2e6 * np.pi * D * w * z0)) ** 2)


def moving():
    with Pool(WORKERS) as pool:
        n = pool.map(_moving, APART_MHZ.tolist(), chunksize=1)
    O.save(RESULTS, "moving.json", dict(apart_MHz=APART_MHZ.tolist(), n=n, power_mW=MODULATED_MW, wrong_dB=10.0, time_us=1e4, from_above=float(L.heated_by_beat(2.1, 120.0))))
    print("110 MHz: %.1e, largest %.2f at %.3f MHz, 120 mW at 2.1 MHz: %.1e" % (n[int(np.argmin(abs(APART_MHZ - 110.0)))], max(n), APART_MHZ[int(np.argmax(n))], L.heated_by_beat(2.1, 120.0)), flush=True)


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
    P, us, dt, first, last, shift, part = (*job, FIRST, LAST, 0.0, 1.0) if len(job) == 3 else job          # shift: of the line of an atom on the axis by elliptical lattice light (kHz). part: the depth of the interference that the modulation leaves
    cld = EN.cloud(COUNTED, "chapter 45", 16)
    pos, vel = (v if v.shape[0] == 2 else v.T for v in (np.array(cld.pos, float), np.array(cld.vel, float)))          # um and um/us
    w, k, per_uK = cld.weights[cld.atom] / cld.counts[cld.atom], trap.U01 / trap.core_radius_um(), 1e-6 * C.KB / C.MASS
    depth_uK, axial_kHz, side, wall = trap.depth_uK(), trap.axial_frequency_kHz() * np.sqrt(part), 2 * L.lamb_dicke(part), trap.core_radius_um()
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
        off = 2e-3 * np.pi * (axial_kHz * np.sqrt(np.maximum(p, 1e-9)) + shift * (p - CENTER) - (first + (last - first) * t))
        g = np.sqrt(strong ** 2 + off ** 2) + 1e-15
        c, q = np.cos(0.5 * g * dt), -1j * np.sin(0.5 * g * dt) / g
        one, none = (c + q * off) * one + q * strong * none, q * strong * one + (c - q * off) * none
    return float(np.where(inside, np.abs(none) ** 2, 0) @ w / (inside @ w))


def route():
    known = {(r["power_mW"], r["length_us"], r["level"]): r["share"] for r in O.load(RESULTS, "sweeps.json")["rows"]}
    jobs = [(P, us, 0.05) for P, us in ((10.0, 2000.0), (20.0, 1000.0), (100.0, 1000.0))]
    with Pool(min(WORKERS, len(jobs))) as pool:
        rows = [dict(power_mW=j[0], length_us=j[1], share=v, program=known[j[0], j[1], 1]) for j, v in zip(jobs, pool.map(_routed, jobs))]
        q = O.load(RESULTS, "arm.json")                            # the modulator in a lattice beam, whose sideband has the strength of a second beam with four times the power of the crossed part of a line
        P, C = 4 * arm_power_mW(ARM["ratio"], ARM["index"]), q["circular"]
        both = pool.map(_routed, [(P, ARM["length_us"], 0.05, ARM["first"], ARM["last"], s * moved_kHz(C), q["depth"]) for s in (1, -1)])
    for s, v in zip((1, -1), both):
        same = next(r["share"] for r in q["rows"] if (r["ratio"], r["index"], r["turned"], r["side"], r["level"], r["carrier_kHz"], r["later"]) == (ARM["ratio"], ARM["index"], 0.0, s, 1, 0.0, 0))          # from the same starting points
        rows.append(dict(power_mW=P, length_us=ARM["length_us"], share=v, program=same, arm="red" if s > 0 else "blue"))
    for r in rows:
        print("%g mW, %g us: %.3f against %.3f" % (r["power_mW"], r["length_us"], r["share"], r["program"]), flush=True)
    O.save(RESULTS, "route.json", dict(rows=rows))


def headline():
    """the relative uncertainty of the share of the excited atoms from the sweeps with 1e5 atoms, for the map of the chapters"""
    q = O.load(RESULTS, "limits.json")
    k = int(np.argmin(np.abs(np.array(q["atoms"]) - 1e5)))
    O.save(RESULTS, "headline.json", dict(n_window=q["rows"]["lattice light, 10 mW"][k], start="default", label="error %s", what="the relative uncertainty of the share of the excited atoms from sweeps with the lattice light, with 1e5 atoms"))


STAGES = dict(theory=theory, sweeps=sweeps, errors=errors, elliptical=elliptical, felt=felt, alone=alone, spectrum=spectrum, cooling=cooling, heated=heated, factor=factor, microwave=microwave, turned=turned, modulator=modulator, arm=arm, searched=searched, quarter=quarter, experiment=experiment, moving=moving, limits=limits, route=route, headline=headline)

if __name__ == "__main__":
    if sys.argv[1:] in (["-h"], ["--help"]):
        sys.exit(print(__doc__))
    os.makedirs(RESULTS, exist_ok=True)
    os.makedirs(UNITS, exist_ok=True)
    for name in " ".join(sys.argv[1:]).split() or STAGES:
        print(name, flush=True)
        STAGES[name]()
