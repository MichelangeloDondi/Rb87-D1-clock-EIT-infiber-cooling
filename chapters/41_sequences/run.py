"""The computations of chapter 41. Each stage writes a file in results/, which plots.py and checks.py read:

    python run.py settling   results/settling.json  the estimate for both pairs of the D2 line with an error of the field that decays during the cooling, as after the switching of a coil
    python run.py tuning     results/tuning.json    laboratories that start with errors in every parameter of the light and find the settings by scans of two parameters, with the counting noise of a few runs per point
    python run.py found      results/found.json     moving clouds at the settings that the first laboratories find with three runs in each point
    python run.py tables     results/*.csv          the tables of the sequences for a control system
    python run.py one_laser  results/one_laser.json the Raman light of the cooling laser itself, moved below the line: its strength, photons and light shift, the reading of the cooled clouds with it, and the cooling by its pulses
    python run.py second_laser results/second_laser.json the pulses of a second laser far below the line: their strength and light shift against the polarization, their photons, and the cooling by them
    python run.py near       results/near.json      the cooling by pulses whose light comes from the cooling laser through AOMs, halfway between the two ground levels and closer to one of them
    python run.py trains     results/trains.json    the atoms that a train of pulses counts with this laser and with the light of the lattice
    python run.py pumped     results/pumped.json    the pumping light of the Raman cooling with the whole density matrix of an atom, against its power
    python run.py headline   results/headline.json  the runs of a whole tuning, for the first page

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
import config                                                      # noqa: E402
from core import bench as BE, clouds as CL, free as F, keep, level_rates as LR, optimize as O, ramps as R, sequence as S          # noqa: E402

RESULTS, UNITS = os.path.join(HERE, "results"), os.path.join(HERE, "units")
OTHERS = os.path.dirname(HERE)
WORKERS = int(os.environ.get("RUN_WORKERS", "8"))

# the field after the switching of the coils -------------------------------------------------------------------------------------------------------------
PAIRS = {"clock pair": (CL.OPTIMIZED[0], S.FIELD_G), "stretched pair": (CL.OPTIMIZED[1], 50.0)}          # the design to build now and the stretched pair in the light of the same modulators (chapter 14)
WAITS = (0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 10.0)       # in time constants of the field, between the switching and the start of the cooling
TAUS_MS = (0.3, 1.0, 3.0)


def _settled(job):
    name, error_mG, tau_ms = job
    return min(float(R.mean(CL.problem(name), CL.design(name), R.Ramp(None, tau_ms=tau_ms, field_mG=error_mG), **F.COARSE)), 5.0)


def settling():
    jobs = [(name, 1e3 * B * float(np.exp(-w)), tau) for name, B in PAIRS.values() for tau in TAUS_MS for w in WAITS]
    jobs += [(name, 0.0, 1.0) for name, _ in PAIRS.values()]
    with Pool(WORKERS) as pool:
        n = keep.unit(UNITS, "settling", [jobs, [CL.design(name).tolist() for name, _ in PAIRS.values()]], lambda: pool.map(_settled, jobs, chunksize=1))
    k, out = len(TAUS_MS) * len(WAITS), {}
    for i, (name, (_, B)) in enumerate(PAIRS.items()):
        v = np.reshape(n[i * k:(i + 1) * k], (len(TAUS_MS), len(WAITS)))
        out[name] = dict(field_G=B, steady=n[len(PAIRS) * k + i], n=v.tolist())
        print(name, "steady %.4f" % out[name]["steady"], np.round(v, 4).tolist(), flush=True)
    O.save(RESULTS, "settling.json", dict(waits=WAITS, taus_ms=TAUS_MS, pairs=out))


# a laboratory that finds the settings ---------------------------------------------------------------------------------------------------------------------
DESIGNS = CL.OPTIMIZED                                             # the design to build now and the stretched pair in the light of one EOM (chapter 14)
LABORATORIES, ATOMS, RUNS = 24, 1e4, (1, 3, 10)                    # laboratories with errors of their own, the atoms of a run (assumed) and the runs of a point
START = {"laser frequency": 2.0, "laser power": 10.0, "first drive, frequency": 15.0, "first drive, power": 20.0, "second drive, frequency": 4.0, "second drive, power": 40.0, "field along the fiber": 5.0}
                                                                   # rms errors at the start, in the units of core.bench
STEPS = (("laser power", 10.0), ("first drive, frequency", 12.0), ("laser power", 5.0), ("first drive, frequency", 6.0))          # the scans, as in chapter 24
COUNTED, BACKGROUND = 0.94, 0.006                                  # of chapter 35: the share of the excited atoms that the train counts, and the atoms counted without them


def value(design, errors):
    """<n> of a design with errors in its parameters, from the estimate"""
    p = BE.bench(design, errors)
    try:
        return min(float(LR.Estimate(p, CL.design(design), **F.COARSE).mean()), 3.0)
    except (ValueError, np.linalg.LinAlgError):
        return 3.0


def reading(n, atoms, rng):
    """<n> as a train on so many atoms reads it: the counts of the atoms above the ground level are binomial, over a known background"""
    share = COUNTED * n / (1 + n) + BACKGROUND
    P = (rng.binomial(int(atoms), share) / atoms - BACKGROUND) / COUNTED
    return max(P, 0.2 / atoms) / (1 - min(P, 0.9))


def lowest(values, n):
    """the value of a parameter with the lowest reading, as in chapter 24: the minimum of a parabola through ln <n>, or the lowest point if the parabola has none within the scan"""
    a, b, _ = np.polyfit(values, np.log(n), 2)
    low = -b / (2 * a) if a > 0 else np.inf
    return float(low) if min(values) <= low <= max(values) else float(values[int(np.argmin(n))])


def _laboratory(job):
    """<n> at the start and after each scan of one laboratory, for the job (design, number, runs of a point)"""
    design, k, runs = job

    def compute():
        rng = np.random.default_rng((41, k))
        now = {parameter: float(sd * rng.standard_normal()) for parameter, sd in START.items()}
        noise = np.random.default_rng((41, k, runs))
        out, errors = [value(design, now)], [dict(now)]
        for parameter, step in STEPS:
            grid = [now[parameter] + j * step for j in (-2, -1, 0, 1, 2)]
            true = [out[-1] if j == 2 else value(design, {**now, parameter: v}) for j, v in enumerate(grid)]
            now[parameter] = lowest(grid, [reading(n, runs * ATOMS, noise) for n in true])
            out.append(value(design, now))
            errors.append(dict(now))
        return dict(n=out, errors=errors)
    return keep.unit(UNITS, "laboratory_%s_%d_%d" % (design.replace(" ", "_"), k, runs), [design, k, runs, sorted(START.items()), STEPS, ATOMS, COUNTED, BACKGROUND], compute)


def tuning():
    jobs = [(d, k, r) for d in DESIGNS for r in RUNS for k in range(LABORATORIES)]
    with Pool(WORKERS) as pool:
        got = pool.map(_laboratory, jobs, chunksize=1)
        exact = pool.starmap(value, [(d, {}) for d in DESIGNS])
    out = {d: dict(exact=e, runs={str(r): [g["n"] for g, j in zip(got, jobs) if j[0] == d and j[2] == r] for r in RUNS}) for d, e in zip(DESIGNS, exact)}
    for d in DESIGNS:
        for r in RUNS:
            v = np.array(out[d]["runs"][str(r)])
            print(d, r, "runs per point: the medians after each scan", np.round(np.median(v, axis=0), 4).tolist(), "over the design %.4f" % out[d]["exact"], flush=True)
    O.save(RESULTS, "tuning.json", dict(start=START, steps=[list(s) for s in STEPS], atoms=ATOMS, points=5, designs=out))


FOUND = 4                                                          # laboratories of each pair whose settings a cloud tests
LOWEST = {CL.OPTIMIZED[1]: -2.0}                                   # the error of the second drive (MHz) below which the model refuses the light of the stretched pair, for a two-photon resonance of its weak line (chapter 24)


def _found(job):
    """a cloud of a design with the errors that a laboratory leaves in its parameters"""
    from core import ensemble as EN
    from core.lattices import Serial
    design, k = job
    errors = _laboratory((design, k, 3))

    def compute():
        s = EN.evaluate(BE.bench(design, errors["errors"][-1]), [CL.design(design)], 1100, "chapter 41", Serial(), state=CL.home(design), numerics=dict(CL.numerics(design), batch=1100))[0]
        return {key: float(s[key]) for key in ("n_window", "sem_window", "lost_10ms", "P0")}
    return dict(design=design, laboratory=k, start=errors["n"][0], estimate=errors["n"][-1], **keep.unit(UNITS, "found_%s_%d" % (design.replace(" ", "_"), k), [design, k, errors["errors"][-1], 1100], compute))


def found():
    accepted = {d: [k for k in range(LABORATORIES) if _laboratory((d, k, 3))["errors"][-1]["second drive, frequency"] > LOWEST.get(d, -np.inf)][:FOUND] for d in DESIGNS}
    with Pool(WORKERS) as pool:
        rows = pool.map(_found, [(d, k) for d in DESIGNS for k in accepted[d]], chunksize=1)
    for r in rows:
        print("%-20s laboratory %d: estimate %.4f at the start, %.4f at the end, cloud %.4f +- %.4f" % (r["design"], r["laboratory"], r["start"], r["estimate"], r["n_window"], r["sem_window"]), flush=True)
    O.save(RESULTS, "found.json", dict(runs=3, atoms=1100, rows=rows))


def tables():
    for name, make in S.ALL.items():
        make().write(os.path.join(RESULTS, name + ".csv"))
        print(name, flush=True)


# one laser for the cooling and for the Raman pulses -----------------------------------------------------------------------------------------------------------
BELOW_GHZ, STEP_GHZ, INDEX, RETURNED = (20.0, 24.0, 29.0, 34.0, 41.0, 50.0, 60.0, 75.0, 100.0, 130.0, 170.0, 230.0, 300.0, 390.0, 500.0), 34.0, 1.0, (0.5, 0.1)          # STEP_GHZ is how far the laser moves for the pulses
FOLLOW, READ_CLOUDS, PULSE_CLOUDS = 0.6, 4, 6                      # the part of the light shift that the drive follows during the pulse that reads, and the clouds of each case
PURITIES = (None, 20.0, 15.0, 10.0)
PULSED = (("end", None, 0.5), ("m = 0", None, 0.5), ("end", 10.0, 0.5), ("m = 0", 10.0, 0.5), ("end", None, 0.1), ("m = 0", None, 0.1))          # the pulses of chapter 36, the extinction ratio and the returned share


def _read(job):
    """<n> of a cloud of the clock pair cooled in the light of one EOM, that of its atoms in |1,-1>, and what the two sidebands read in the light of two lasers and of one"""
    from core import ensemble as EN, one_laser as ONE, optima as OPT, raman as RA
    from core.lattices import Serial
    dB, phase, k, y = job

    def compute():
        name = "D2 clock, EOM"
        p, x = OPT.point(name, y, dB, phase)
        s = EN.evaluate(p, [x], 1100, "equal freedom %d" % k, Serial(), state=OPT.home(name), numerics=dict(EN.FAST_TENSOR, batch=11000, levels=OPT.levels("default")))[0]
        W, populations = RA.joint_cloud(s["joint"], "1,-1")
        W, m = np.asarray(W, float) / np.sum(W), np.array(s["joint"]["1,-1"], float).sum(0)
        q = {R: ONE.light(STEP_GHZ, R, INDEX) for R in RETURNED}
        half = 0.5 * ONE.AREA                                      # a pulse of half the area reads with half the light
        reads = dict(two=ONE.reading(W, populations, 0.0, 0.0, half), **{"one %g" % R: ONE.reading(W, populations, q[R]["shift"], FOLLOW, half) for R in RETURNED}, still=ONE.reading(W, populations, q[0.5]["shift"], 0.0, half))
        return dict(n=float(s["n_window"]), addressed=float(m @ np.arange(len(m)) / m.sum()), **reads)
    return keep.unit(UNITS, "read_%s_%d_%d" % ("pure" if dB is None else "%g" % dB, phase, k), [list(map(float, y)), STEP_GHZ, INDEX, FOLLOW], compute)


def _one_estimate(job):
    from core import one_laser as ONE
    return ONE.estimate(job)


def _one_cloud(job):
    from core import one_laser as ONE
    key, name, x, dB, light, k = job
    return keep.unit(UNITS, key, [name, x, dB, light], lambda: (lambda r: {q: float(r[q]) for q in ("n_window", "lost_10ms", "photons", "home")})(ONE.cloud((name, x, dB, light, k))))


def one_laser():
    from core import one_laser as ONE, raman_schemes as RS
    from core.search import evolution
    lights = [dict(ONE.light(d, R, INDEX), lasers=1) for R in RETURNED for d in BELOW_GHZ] + [dict(ONE.response(*ONE.two(d, R)), below_GHz=d, R=R, lasers=2) for R in RETURNED for d in BELOW_GHZ]
    phases = [dict(theta=float(t), part=ONE.light(STEP_GHZ, 0.5, INDEX, t)["part"]) for t in np.linspace(0.0, 2 * np.pi, 49)]
    settings = {r["extinction_dB"]: r["y"] for r in O.load(os.path.join(OTHERS, "14_polarization", "results"), "equal.json")["rows"] if r["name"] == "D2 clock, EOM"}
    known = O.load(os.path.join(OTHERS, "36_raman_cooling", "results"), "pairs.json")["87"]
    with Pool(WORKERS) as pool:
        jobs = [(dB, phase, k, settings[dB]) for dB in PURITIES for phase in ((0,) if dB is None else (0, 1)) for k in range(READ_CLOUDS)]
        got = pool.map(_read, jobs, chunksize=1)
        reads = [dict(extinction_dB=dB, clouds=sum(j[0] == dB for j in jobs), **{q: float(np.mean([g[q] for g, j in zip(got, jobs) if j[0] == dB])) for q in got[0]}) for dB in PURITIES]
        for r in reads:
            print({k: (round(v, 4) if isinstance(v, float) else v) for k, v in r.items()}, flush=True)
        rows = []
        for name, dB, R in PULSED:
            light = ONE.light(STEP_GHZ, R, INDEX)
            lower, upper = (list(b) + [f] for b, f in zip(RS.bounds(name), (0.3, 1.2)))
            x0 = next(r["x"] for r in known[name] if (r["extinction_dB"], r["start"], r["scatter_mG"]) == (dB, "default", 0.0)) + [0.8]

            def compute():
                value = lambda X: np.log(np.array(pool.map(_one_estimate, [(name, list(map(float, x)), dB, light) for x in X], chunksize=1)))
                x, v, _ = evolution(value, np.clip(x0, lower, upper), lower, upper, population=16, rounds=20, width=0.05, patience=8, tol=0.01)
                return dict(x=[float(q) for q in x], estimate=float(np.exp(v)))
            tag = "%s_%s_%g" % (name.replace(" ", ""), "pure" if dB is None else "%g" % dB, R)
            q = keep.unit(UNITS, "one_" + tag, [x0, dB, light], compute)
            c = pool.map(_one_cloud, [("one_cloud_%s_%d" % (tag, k), name, q["x"], dB, light, k) for k in range(PULSE_CLOUDS)], chunksize=1)
            n = np.array([g["n_window"] for g in c])
            rows.append(dict(name=name, extinction_dB=dB, R=R, **q, n_window=float(n.mean()), sem_window=float(n.std(ddof=1) / np.sqrt(len(n))), **{k: float(np.mean([g[k] for g in c])) for k in ("lost_10ms", "photons", "home")}))
            print(name, dB, R, "%.5f +- %.5f, estimate %.5f" % (rows[-1]["n_window"], rows[-1]["sem_window"], q["estimate"]), np.round(q["x"], 2).tolist(), flush=True)
    O.save(RESULTS, "one_laser.json", dict(step_GHz=STEP_GHZ, index=INDEX, follow=FOLLOW, lights=lights, phases=phases, reads=reads, pulses=rows))


CIRCULAR = (0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0)          # the circular part of both beams of the pulses
BELOW_FAR = (20.0, 34.0, 50.0, 75.0, 110.0, 170.0, 250.0, 370.0, 500.0, 700.0, 1000.0)          # the distance of the laser of the pulses from its line (GHz)
START_PURITIES = (None, 20.0, 15.0, 10.0)
PULSED_FIRST = [236.0, 15.3, 215.0, 4.0, 1.17, 0.05, -8.4, -3.0, 0.75]          # the settings with which every search begins, from a first search at 20 dB
PULSED_STARTS = (PULSED_FIRST, [236.2, 15.4, 258.3, 3.77, 1.159, 0.15, -10.19, -3.44, 0.737])          # and from a first search at 10 dB
SEED_NUMBERS = {1: 8, 2: 4}                                         # clouds for each sense of the ellipse of the impure light, eight for every purity


def _far_estimate(job):
    from core import one_laser as ONE
    return ONE.estimate_pulsed(job)


def _far_cloud(job):
    from core import one_laser as ONE
    key, *rest = job
    return keep.unit(UNITS, key, [list(map(str, rest[1:3])), rest[0], *rest[3:]], lambda: {k: (float(v) if np.ndim(v) == 0 else np.asarray(v, float).tolist()) for k, v in ONE.cloud_pulsed(tuple(rest)).items()})


def second_laser():
    """the pulses of a second laser far below the line with an EOM in one of its two beams: their strength and light shift against the polarization, their photons against the detuning, and the cooling of |1,0> by them, whose pumping
    light is that of the cooling laser"""
    from core import one_laser as ONE
    from core.search import evolution
    bare = ONE.far(-1)
    turned = [dict(circular=c, alike=ONE.far(-1, circular=(c, c)), opposite=ONE.far(-1, circular=(c, -c))) for c in CIRCULAR]
    polar = dict(circular=CIRCULAR, shift_alike=[abs(q["alike"]["shift"]) * q["alike"]["rabi"] / bare["rabi"] for q in turned], shift_opposite=[abs(q["opposite"]["shift"]) * q["opposite"]["rabi"] / bare["rabi"] for q in turned],
                 strength_alike=[q["alike"]["rabi"] / bare["rabi"] for q in turned], strength_opposite=[q["opposite"]["rabi"] / bare["rabi"] for q in turned])
    distance = [dict(below_GHz=D, **{k: ONE.far(-1, below_GHz=D)[k] for k in ("photons", "other", "shift")}, power_uW=ONE.power_uW(60.0, ONE.far(-1, below_GHz=D))) for D in BELOW_FAR]
    light, rows, found = ONE.far(0), [], {}
    with Pool(WORKERS) as pool:
        for dB in START_PURITIES[1:] + START_PURITIES[:1]:
            tag, signs = "pure" if dB is None else "%g" % dB, (1,) if dB is None else (1, -1)

            def value(X):
                v = pool.map(_far_estimate, [(list(map(float, x)), dB, sign, light) for x in X for sign in signs], chunksize=1)
                return np.log(np.reshape(v, (len(X), len(signs))).mean(axis=1))

            def compute():
                first = [list(map(float, q)) for q in PULSED_STARTS] + [found[k]["x"] for k in found]
                start = np.array(first[int(np.nanargmin(value(first)))])
                x, v, _ = evolution(value, start, np.array(ONE.PULSED_LOWER), np.array(ONE.PULSED_UPPER), population=20, rounds=3, width=0.05, patience=2, tol=0.02)
                return dict(x=[float(q) for q in x], estimate=float(np.exp(v)))
            q = found[tag] = keep.unit(UNITS, "far_" + tag, [PULSED_STARTS, dB, light, sorted(found)], compute)
            print(tag, "estimate %.5f" % q["estimate"], np.round(q["x"], 2).tolist(), flush=True)
        for dB in START_PURITIES:                                  # the clouds of every purity at the settings of each search, and the lowest of them. The clouds round the times to steps of 2 us, which the estimate does not
            tag, signs, tried = "pure" if dB is None else "%g" % dB, (1,) if dB is None else (1, -1), []
            for of, q in found.items():
                count = SEED_NUMBERS[len(signs)]
                got = pool.map(_far_cloud, [("far_cloud_%s_%s_%d_%d" % (tag, of, sign, k), q["x"], dB, sign, light, k) for sign in signs for k in range(count)], chunksize=1)
                n = np.array([g["n_window"] for g in got])
                tried.append(dict(extinction_dB=dB, of=of, x=q["x"], n_window=float(n.mean()), sem_window=float(n.std(ddof=1) / np.sqrt(len(n))), **{k: float(np.mean([g[k] for g in got])) for k in ("lost_10ms", "photons", "home") if k in got[0]}))
            rows.append(min(tried, key=lambda r: r["n_window"]))
            print(tag, ", ".join("%.5f +- %.5f at those of %s" % (r["n_window"], r["sem_window"], r["of"]) for r in tried), flush=True)
    rows.sort(key=lambda r: -(r["extinction_dB"] or 99.0))
    O.save(RESULTS, "second_laser.json", dict(below_GHz=ONE.FAR_GHZ, index=ONE.FAR_INDEX, power_uW=ONE.power_uW(60.0, bare), shift=bare["shift"], polarization=polar, distance=distance, rows=rows))


NEAR_GHZ, NEAR_CLOUDS = (0.5 * 6.834, 1.5), 4                         # the distances of both beams from their lines, the first one halfway between the two ground levels, and the clouds for each sense of the ellipse


def _near_estimate(job):
    from core import one_laser as ONE
    return ONE.estimate_near(job)


def _near_cloud(job):
    from core import one_laser as ONE
    key, *rest = job
    return keep.unit(UNITS, key, [str(rest[0]), str(rest[2]), rest[1], *rest[3:]], lambda: {k: (float(v) if np.ndim(v) == 0 else np.asarray(v, float).tolist()) for k, v in ONE.cloud_near(tuple(rest)).items()})


def _of_chapter_24(name, below, dB):
    """the settings of a scheme in chapter 24 for the ideal apparatus or for one of these extinction ratios, or None. Here the impurity of the Raman beams lowers the Rabi frequency, and there it is the one of the pulse"""
    path = os.path.join(OTHERS, "24_tolerances", "results", "pulses.json")
    row = O.load(os.path.dirname(path), "pulses.json")["single"].get("87 %s, near" % name, {}).get("ideal" if dB is None else "%g dB" % dB) if os.path.exists(path) and below > 3.0 else None
    if row is None:
        return None
    x = list(row["x"])
    x[2] /= 1.0 if dB is None else 1 - 2 * 10 ** (-dB / 10)
    return x


def near():
    """both schemes of chapter 36 with light of the cooling laser, one frequency in each beam: the settings of the lowest estimate at each distance and purity, the photons and the power of the pulses, and their moving clouds"""
    from core import one_laser as ONE, raman_cooling as RC, structure
    from core.search import evolution
    rows = []
    with Pool(WORKERS) as pool:
        for below in NEAR_GHZ:
            for name, limits in ONE.NEAR.items():
                known = limits["start"]
                for dB in (None, 20.0, 10.0):
                    signs = (1,) if dB is None or name == "end" else (1, -1)
                    tag = "near_%s_%.4g_%s" % (name.replace(" = ", ""), below, "pure" if dB is None else "%g" % dB)

                    def value(X):
                        v = pool.map(_near_estimate, [(name, list(map(float, x)), dB, sign, below) for x in X for sign in signs], chunksize=1)
                        return np.log(np.reshape(v, (len(X), len(signs))).mean(axis=1))

                    def compute():
                        x, v, _ = evolution(value, np.clip(known, limits["lower"], limits["upper"]), limits["lower"], limits["upper"], population=12, rounds=14, width=0.08, patience=7, tol=0.01)
                        return dict(x=[float(q) for q in x], estimate=float(np.exp(v)))
                    q = keep.unit(UNITS, tag, [list(known), str(dB), below], compute)
                    other = _of_chapter_24(name, below, dB)            # the settings that chapter 24 found for the same pulses among its other conditions
                    if other is not None and float(np.exp(value([other])[0])) < 0.98 * q["estimate"]:
                        q = dict(x=other, estimate=float(np.exp(value([other])[0])))
                    known = q["x"] if dB is None else known
                    got = pool.map(_near_cloud, [("%s_cloud_%d_%d" % (tag, sign, k), name, q["x"], dB, sign, below, k) for sign in signs for k in range(NEAR_CLOUDS)], chunksize=1)
                    n = np.array([g["n_window"] for g in got])
                    _, _, photons, _, light = ONE._near((name, q["x"], dB, 1, below))
                    home = structure.STATES.index(ONE.RS.SCHEMES[name]["pair"][0])
                    rows.append(dict(scheme=name, below_GHz=below, extinction_dB=dB, x=q["x"], estimate=q["estimate"], n_window=float(n.mean()), sem_window=float(n.std(ddof=1) / np.sqrt(len(n))), pulse_photons=float(photons[home].sum()),
                                     power_uW=ONE.power_uW(q["x"][2], light), cloud_photons=float(np.mean([g["photons"] for g in got])), lost_10ms=float(np.mean([g["lost_10ms"] for g in got]))))
                    print(tag, "%.5f +- %.5f, estimate %.5f, photons in a pulse %.4f, power %.2f uW" % tuple(rows[-1][k] for k in ("n_window", "sem_window", "estimate", "pulse_photons", "power_uW")), flush=True)
    O.save(RESULTS, "near.json", dict(rows=rows))


EACH_LEVEL, LEVELS_COUNTED = 440, (0, 1, 2)                           # atoms of each axial level in the stage trains
LATTICE_LIGHT = dict(vector=0.02064, single_MHz=11.19 / 4, element=np.sqrt(3) / 2)          # at 1064 nm: the vector over the scalar polarizability of 5S (chapter 39), the light shift by one lattice beam on the axis, and <2,-1|sigma_z|1,-1>


def rabi_1064_kHz(P_mW):
    """the Rabi frequency between a lattice beam and a second beam of the crossed linear polarization at 1064 nm, for the power of the second beam in its resonant line"""
    q = LATTICE_LIGHT
    return float(1e3 * 2 * q["vector"] * q["element"] * q["single_MHz"] * np.sqrt(1e-3 * P_mW / config.TRAP_POWER_W))


def _train(job):
    """the share of the atoms of an axial level that a train counts after each number of cycles: the pulses of chapter 35 at 780 nm, or sweeps of 500 us with the lattice light"""
    from functools import lru_cache
    from core import constants as C, ensemble as EN, motion as MO, one_laser as ONE, raman_cooling as RC, shelving as SH, trap
    P_mW, level, cycles = job
    T, shift = SH.Train(), 0.0
    if P_mW:
        plain = RC._motion.__wrapped__

        def motion(p, levels):
            """the atom sits in an antinode of the lattice, so that the second beam beats with both lattice beams: 1 from the one that travels with it and exp(2ikz) from the other"""
            d = dict(plain(p, levels))
            m, n = MO.Lattice(config.TRAP_POWER_W * p), d["n"]
            eta = trap.lamb_dicke(config.TRAP_POWER_W) * C.D1["wavelength_nm"] / config.TRAP_WAVELENGTH_NM * p ** -0.25
            d["raman"] = np.pad(m.recoil(n, 2 * eta) + np.eye(n), ((0, levels - n), (0, levels - n)))
            return d
        RC._motion = lru_cache(maxsize=512)(motion)
        pulses = [RC.Pulse(345.0, rabi_1064_kHz(P_mW), 500.0, 145.0)]
    else:
        shift = ONE.far(-1)["shift"]
        pulses = [RC.Pulse(d, T.rabi_kHz, T.duration_us, d, shift=shift, follow=0.6) for d in T.deltas_kHz]
    cld = EN.cloud(EACH_LEVEL, "chapter 41", 16)
    core = RC.Core(4.4, [RC.Pump(2, 3, T.shelve_from_axis_MHz, -1, 1, T.shelve_MHz)], pulses, home=(1, -1), other=(2, -1), levels=10, nodes=96)
    steps = [s for k in range(len(pulses)) for s in (("pulse", k), ("pump", T.shelve_us))]
    cycle = sum(RC.clocked(p.duration_us) + RC.clocked(T.shelve_us) for p in pulses)
    up = RC.follow(core, steps, SH.Atoms(cld, level), [cycle * k for k in cycles], 7 + level)["upper"]
    per, ok = cld.weights[cld.atom] / cld.counts[cld.atom], np.isfinite(up)
    return dict(power_mW=P_mW, level=level, cycle_ms=1e-3 * cycle, cycles=cycles, counted=[float(np.where(ok[k], up[k], 0) @ per / (ok[k] @ per)) for k in range(len(cycles))])


def trains():
    """the atoms that a train of pulses counts, with the second laser and with the light of the lattice"""
    cycles = (1, 2, 4, 8, 16, 32)
    jobs = [(P, level, cycles[:5 if P else 6]) for P in (0.0, 25.0, 50.0, 100.0) for level in LEVELS_COUNTED]
    with Pool(WORKERS) as pool:
        rows = pool.map(_train, jobs, chunksize=1)
    for r in rows:
        print("%s, n = %d: %s after %s cycles of %.3f ms" % ("%g mW at 1064 nm" % r["power_mW"] if r["power_mW"] else "780 nm", r["level"], np.round(r["counted"], 4).tolist(), list(r["cycles"]), r["cycle_ms"]), flush=True)
    O.save(RESULTS, "trains.json", dict(rabi_kHz={"%g" % P: rabi_1064_kHz(P) for P in (25.0, 50.0, 100.0)}, rows=rows))


WHOLE = [(m, 0.0) for m in (5.0, 8.0, 11.0, 14.0, 18.0, 23.0, 30.0)] + [(14.0, d) for d in (-18.0, -12.0, -8.0, -4.0, 4.0)]          # of the stage pumped: the Rabi frequency of each circular part on F = 2 -> F' = 1 and the detuning (MHz)
WHOLE_CYCLES, WHOLE_US = 8, 4.0                                    # the cycles, and how long the pumping light is on in each of them


def _pumped(job):
    """an atom at rest on the axis in the pulses and the pumping light of the Raman cooling, with its whole density matrix and with the rates of the model"""
    from core import free as F, full_pulses as FP, one_laser as ONE
    rabi, detuning, start = job
    x = PULSED_FIRST[:3] + [WHOLE_US, float(np.log10(rabi))] + PULSED_FIRST[5:7] + [detuning] + PULSED_FIRST[8:]
    r = FP.compare(ONE.PULSED, x[:7], F.Condition(), 0.0, WHOLE_CYCLES, 3, start, ONE.pumping(x))
    return dict(rabi_MHz=rabi, detuning_MHz=detuning, start=start, **r)


def pumped():
    with Pool(WORKERS) as pool:
        rows = pool.map(_pumped, [(*w, n) for w in WHOLE for n in (1, 0)], chunksize=1)
    for r in rows:
        print("%.0f MHz, %.0f MHz from the line, from n = %d: %.5f in the whole and %.5f in the rates" % (r["rabi_MHz"], r["detuning_MHz"], r["start"], r["whole"][-1], r["chain"][-1]), flush=True)
    O.save(RESULTS, "pumped.json", dict(cycles=WHOLE_CYCLES, pump_us=WHOLE_US, rows=rows))


def headline():
    q = O.load(RESULTS, "tuning.json")
    runs = len(q["steps"]) * q["points"] * 3
    O.save(RESULTS, "headline.json", dict(n_10ms=float(np.median(np.array(q["designs"][DESIGNS[0]]["runs"]["3"])[:, -1])), start="default", label="%s, tuned", what="the design to build now after a tuning of %d runs from errors in every parameter, estimate" % runs, runs=runs))


STAGES = dict(settling=settling, tuning=tuning, found=found, tables=tables, one_laser=one_laser, second_laser=second_laser, near=near, trains=trains, pumped=pumped, headline=headline)

if __name__ == "__main__":
    if sys.argv[1:] in (["-h"], ["--help"]):
        sys.exit(print(__doc__))
    for name in sys.argv[1:] or list(STAGES):
        print(name, flush=True)
        STAGES[name]()
