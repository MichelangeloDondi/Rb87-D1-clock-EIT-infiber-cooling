"""The computations of chapter 14. Each stage writes files in results/, which plots.py and checks.py read:

    python run.py axis          results/axis.json      one atom on the axis with elliptical tones, whose two circular components are coherent, against an estimate
                                                       that adds the opposite component as a further incoherent tone
    python run.py beams         results/beams.json     the same atom when one beam alone is elliptical, the forward or the returned one
    python run.py further       results/further.json   the same atom on the D1 line without a pump against the field, with the returned beam pure or elliptical, with and
                                                       without the further Lambda system that its sigma- part forms with the control
    python run.py followed      results/followed.json  the estimate of the stage axis at 10 dB on the D1 line, with the frequencies and the powers of the elliptical light
    python run.py pump          results/pump.json      the moving clouds with a pump at the clock field (PUMPED), against the extinction ratio of the light and the
                                                       power of the pump
    python run.py field         results/field.json     the same clouds against the field along the fiber at the extinction ratio FIELD_DB
    python run.py plain         results/plain.json     the four clouds without a pump of chapter 11 against the extinction ratio
    python run.py search        results/search.json    rounds of a search of the settings at SEARCH_DB (core.ensemble.search_rounds) for the clouds SEARCHED
    python run.py final         results/final.json     the three designs with pure light and at SEARCH_DB, with the best power of the pump of the map and at the end of
                                                       the search
    python run.py equal         results/equal.json     every configuration of core.optima with all its settings searched for each extinction ratio, and its clouds at each phase of the ellipse
    python run.py families      results/equal.json     the settings of each ratio followed to every other one, with clouds where two families of settings lie close
    python run.py moved         results/equal.json     the same configurations searched with the dark resonance moved
    python run.py elsewhere     results/equal.json     the clouds of the pairs of the D1 line at the settings that chapter 34 finds for pure light
    python run.py gathered      results/equal.json     the configurations of the D2 line from the settings that chapters 24 and 33 find for the same conditions, also with several atoms in a site
    python run.py across        results/equal.json     every configuration from the settings that the stages before found for its other extinction ratios
    python run.py fresh         results/equal.json     the values of every row from further clouds, which took no part in the choice of its settings
                                results/occupied.json
    python run.py component     results/component.json the estimate of the clock pair of the D1 line at its settings of 20 dB with one beam impure or none
    python run.py occupied      results/occupied.json  the same in pure light with a few and with many atoms in each site, whose collisions heat them
    python run.py waves         results/waves.json     two of them with the motion of every atom in all three dimensions as a wave function, beside the classical orbits across the core
    python run.py errors        results/errors.json    the estimate of these configurations in pure light when the field errs and every tone stays

Every tone, the lines of the modulator included, has the same extinction ratio: the power of its circular component over that of the opposite one. The two components
are coherent (core.pumping.elliptical, core.d1.CoherentModel). The other settings are those of the clouds of chapters 11 and 13. The maps rank their points by the mean
<n> between 7 and 10 ms. Every point of a stage follows the same atoms with the same random numbers. A stage for one cloud alone is written pump:D1_tone. RUN_WORKERS
sets the number of processes (default 10).
"""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
from dataclasses import replace
from multiprocessing import Pool
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
from core import d1, ensemble as EN, free as F, keep, manifold as MF, optics as OP, optimize as O, parameters as par, pumping as PU    # noqa: E402

ROOT = os.path.dirname(HERE)
RESULTS = os.path.join(HERE, "results")
UNITS = os.path.join(HERE, "units")
CLOUDS11 = os.path.join(ROOT, "11_d2_line", "results")
CLOUDS12 = os.path.join(ROOT, "12_pump_laser", "results")
CLOUDS13 = os.path.join(ROOT, "13_second_drive", "results")
WORKERS = int(os.environ.get("RUN_WORKERS", "10"))
CAMPAIGN = "chapter 14"
LINES = ("D1", "D2")
RATIOS_DB = (None, 30.0, 25.0, 20.0, 15.0, 10.0)                         # None is the pure polarization
PUMPED = {"D2 tone": ("D2", "eom", ""), "D1 laser": ("D1", "laser", "D2"), "D1 tone": ("D1", "eom", "")}       # the line, and the kind and the line of the pump: the
                                                                                     # clouds of chapter 13 with the second tone, and that of chapter 12
DESIGNS = ("D2 tone", "D1", "D1 laser")                       # the three designs of the README: to build now, the model system, and for the long term
POWERS = {"D1 tone": (0.0, -0.25, -0.5, -0.75, -1.0), "D1 laser": (0.0, -0.25, -0.5, -0.75), "D2 tone": (0.0, -0.25, -0.5, -0.75)}     # steps of log10 of the Rabi
                                                                                     # frequency of the pump from those clouds. A step of 0.25 is a factor 3.2 in power
ANGLES = {"D1": ((0, 0), (0, 90)), "D1 high": ((0, 0),), "D1 tone": ((0, 0),), "D1 laser": ((0, 0),), "D2 low": ((0, 0), (90, 90), (0, 90), (90, 0)),
          "D2 high": ((0, 0), (90, 90)), "D2 tone": ((0, 0), (90, 90))}       # of the long axes of the ellipses of the forward and of the returned beam, in degrees from the
                                                          # polarization of the lattice (core.pumping.elliptical). <n> of a cloud is the mean over them. ALL_ANGLES are those
ALL_ANGLES = (0, 45, 90, 135)                             # of one atom on the axis, which shows where the angles matter
FIELDS_G, FIELD_DB = (1.0, 3.2289127095719046, 6.0, 10.0, 15.0, 20.0, 30.0), 20.0
MAP_COUNT, PLAIN_COUNT, FINAL_COUNT = {"D1": 1100, "D2": 1100}, {"D1": 2200, "D2": 1100}, {"D1": 6600, "D2": 4400}
NUMERICS = {"D1": dict(EN.FAST, levels=16, nodes=40, batch=1100), "D2": EN.FAST_TENSOR}       # both lines in the coherent model
PLAIN = (("D1", "D1"), ("D1 high", "D1"), ("D2 low", "D2"), ("D2 high", "D2"))             # the clouds of chapter 11 and their lines
SEARCH_DB = 20.0
SEARCHED = {"D2 tone": (0, 1, 2, 3, 4, 6, 7, 8), "D1": (0, 1, 2, 3, 6), "D1 laser": (0, 1, 2, 3, 6, 7, 8)}       # the settings of each design that move: Delta, the probe
                                                                                     # ratio, epsilon, delta_eff, on the D2 line f_A, which sets the F = 2 repumper, the
                                                                                     # field, and the detuning and the power of the pump
STEPS = (0.08, 0.1, 20.0, 15.0, 25.0, 0.0, 0.2, 5.0, 0.25)                             # of a round, those of chapter 12. The field steps by a fifth of itself
ROUNDS = 2


def short(s):
    return {k: v for k, v in s.items() if k != "joint"}


tag = lambda db: "pure" if db is None else "%gdB" % db


def tone(line):
    """the nine coordinates of the final cloud of chapter 13 with the second tone on the EOM"""
    return np.array(next(r["x"] for r in O.load(CLOUDS13, "final.json")["lines"][line]["rows"] if r["name"].startswith("second tone")), float)


def pumped(name):
    """the nine coordinates of a cloud of PUMPED"""
    if name.endswith("tone"):
        return tone(name[:2])
    return np.array(next(r["x"] for r in O.load(CLOUDS12, "final.json")["lines"][name[:2]]["rows"] if r["name"] == "pump, clock field" and r["start"] == "|1,-1>"), float)


def cloud(name):
    """the nine coordinates of a cloud of chapter 11, without the pump"""
    return PU.without(O.load(CLOUDS11, "cloud.json")["points"][name]["x"])


AXIS = (("no pump, near zero field", "D1", "D1"), ("no pump, high field", "D1", "D1 high"), ("second tone, clock field", "D1", None),
        ("no pump, near zero field", "D2", "D2 low"), ("no pump, high field", "D2", "D2 high"), ("second tone, clock field", "D2", None))
AXIS_DB = (None, 30.0, 20.0, 10.0)


def _axis(job):
    """<n> after 10 ms of one atom on the axis: (line, coordinates, extinction ratio, whether the two components are coherent, angles of the ellipses)"""
    line, x, db, coherent, angles = job
    p = PU.PumpProblem(line, "eom", extinction_dB=db if coherent else None, angles_deg=angles)
    if db is None:
        p.coherent, p._models = True, {}
    s = p.settings(np.array(x))
    model = p.model_at(s.B_G)
    tones = s.tones(model)[0]
    if db is not None and not coherent:
        tones = OP.with_extinction(tones, db)
    L = model.build(tones, 1, 0, 12, nodes=4, secular=False)
    rho = L.evolve_quick(model.start(L, par.STARTS["default"][1]), 1e4, order=8, tol=1e-7)
    return dict(n_10ms=MF.occupation(L, rho), home=float(MF.ground_populations(model, MF.internal_populations(L, rho))[(1, -1)]))


def axis():
    jobs, rows = [], []
    for name, line, key in AXIS:
        x = tone(line) if key is None else cloud(key)
        every = [(f, a) for f in ALL_ANGLES for a in ALL_ANGLES] if line == "D2" else [(0, a) for a in ALL_ANGLES]            # on the D1 line only the difference matters
        for db in AXIS_DB:
            for coherent in (True, False) if db is not None else (True,):
                for angles in every if coherent and db == SEARCH_DB else ANGLES[key or line + " tone"] if coherent and db is not None else ((0, 0),):
                    rows.append(dict(name=name, line=line, extinction_dB=db, coherent=coherent, angles_deg=angles, of_mean=angles in ANGLES[key or line + " tone"] or not coherent))
                    jobs.append((line, x.tolist(), db, coherent, angles))
    with Pool(WORKERS) as pool:
        out = keep.unit(UNITS, "axis", jobs, lambda: pool.map(_axis, jobs, chunksize=1))
    O.save(RESULTS, "axis.json", dict(rows=[dict(r, **q) for r, q in zip(rows, out)]))


BEAMS = {"both": (SEARCH_DB, SEARCH_DB), "forward": (SEARCH_DB, None), "returned": (None, SEARCH_DB)}


def beams():
    """<n> of one atom on the axis at SEARCH_DB in both beams or in one alone, at the angles of the clouds"""
    rows = [(name, line, key, which, a) for name, line, key in AXIS for which in BEAMS for a in ANGLES[key or line + " tone"]]
    jobs = [(line, (tone(line) if key is None else cloud(key)).tolist(), BEAMS[which], True, a) for name, line, key, which, a in rows]
    with Pool(WORKERS) as pool:
        out = keep.unit(UNITS, "beams", jobs, lambda: pool.map(_axis, jobs, chunksize=1))
    O.save(RESULTS, "beams.json", dict(rows=[dict(name=name, line=line, beam=which, angles_deg=a, **q) for (name, line, key, which, a), q in zip(rows, out)]))


FURTHER_G = tuple(sorted({0.0548, 3.2289127095719046, *(round(float(b), 4) for b in np.geomspace(0.01, 10, 19)), *(round(0.07 + 0.015 * k, 3) for k in range(31))}))     # finer where
                                                          # the narrow resonance of the further Lambda system crosses the carrier and the blue sideband of the probe
FURTHER_LEG = ((2, -1), (2, -2))                          # the leg of the control: with |1,-1> -> |2',-2>, which the sigma- part of the probe drives, a Lambda system


def _further(job):
    """<n> after 10 ms of one atom on the axis of the D1 line: (coordinates, whether the returned beam is elliptical, whether the control drives FURTHER_LEG)"""
    x, impure, leg = job
    d1.COUPLINGS_OFF = () if leg else (FURTHER_LEG,)
    try:
        return _axis(("D1", x, BEAMS["returned"] if impure else None, True, (0, 0)))
    finally:
        d1.COUPLINGS_OFF = ()


def further():
    """the atom of the D1 line without a pump at the settings of its cloud near zero field, with the field changed and the tones referred to the transitions there"""
    rows, jobs = [], []
    for B in FURTHER_G:
        x = cloud("D1")
        x[6] = B
        for impure in (False, True):
            for leg in (True, False):
                rows.append(dict(B_G=B, impure=impure, leg=leg))
                jobs.append((x.tolist(), impure, leg))
    with Pool(WORKERS) as pool:
        out = keep.unit(UNITS, "further", jobs, lambda: pool.map(_further, jobs, chunksize=1))
    O.save(RESULTS, "further.json", dict(rows=[dict(r, **q) for r, q in zip(rows, out)]))


def _followed(job):
    """the estimate of _axis whose tones follow the light shifts of their opposite components: (line, coordinates, extinction ratio)"""
    line, x, db = job
    p = PU.PumpProblem(line, "eom", extinction_dB=db)
    s = p.settings(np.array(x))
    model = p.model_at(s.B_G)
    tones = OP.with_extinction([replace(t, opposite=0.0) for t in s.tones(model)[0]], db)
    L = model.build(tones, 1, 0, 12, nodes=4, secular=False)
    return dict(n_10ms=MF.occupation(L, L.evolve_quick(model.start(L, par.STARTS["default"][1]), 1e4, order=8, tol=1e-7)))


def followed():
    rows = [dict(name=name, line=line, extinction_dB=min(AXIS_DB[1:])) for name, line, _ in AXIS if line == "D1" and "zero" not in name]
    keys = {(name, line): key for name, line, key in AXIS}
    jobs = [(r["line"], (tone(r["line"]) if keys[r["name"], r["line"]] is None else cloud(keys[r["name"], r["line"]])).tolist(), r["extinction_dB"]) for r in rows]
    with Pool(min(WORKERS, len(jobs))) as pool:
        out = keep.unit(UNITS, "followed", jobs, lambda: pool.map(_followed, jobs, chunksize=1))
    O.save(RESULTS, "followed.json", dict(rows=[dict(r, **q) for r, q in zip(rows, out)]))


def problem(line, db, kind="eom", pump_line="", angles=(0, 0)):
    """the cloud of a line with the pump of the kind, elliptical unless db is None, in the coherent model"""
    p = PU.PumpProblem(line, kind, pump_line, extinction_dB=db, angles_deg=angles)
    if db is None:
        p.coherent, p._models = True, {}
    return p


MEANS = ("n_10ms", "n_window", "lost_10ms", "P0", "photons")


def follow(name, rows, count, campaign, pool):
    """the summary of the cloud name at each row, with its extinction ratio and coordinates, as the mean over ANGLES, with <n> at each of them"""
    line, kind, pump_line = kind_of(name)
    each = [ANGLES[name] if r["extinction_dB"] is not None else ((0, 0),) for r in rows]
    points = [(problem(line, r["extinction_dB"], kind, pump_line, a), np.array(r["x"])) for r, angles in zip(rows, each) for a in angles]
    res, out = iter(EN.evaluate(None, points, count, campaign, pool, numerics=NUMERICS[line])), []
    for r, angles in zip(rows, each):
        s = [short(next(res)) for _ in angles]
        q = dict(s[0], **{k: float(np.mean([a[k] for a in s])) for k in MEANS}, **{k: float(np.mean([a[k] for a in s])) for k in ("sem", "sem_window")})          # the angles hold the same atoms: the mean of their errors is an upper limit
        out.append(dict(r, **q, by_angles=[dict(angles_deg=a, n_window=b["n_window"], sem_window=b["sem_window"]) for a, b in zip(angles, s)]))
    return out


def part(stage, name, rows, count, campaign, pool):
    """follow(), kept in UNITS with its rows, its angles and its number of trajectories"""
    return keep.unit(UNITS, "%s_%s" % (stage, name.replace(" ", "_")), [rows, ANGLES[name], count, campaign], lambda: follow(name, rows, count, campaign, pool))


def pump(names=tuple(PUMPED)):
    """the clouds of PUMPED at each of RATIOS_DB and POWERS"""
    out = {}
    with Pool(WORKERS) as pool:
        for name in names:
            line, x0, rows = PUMPED[name][0], pumped(name), []
            for db in RATIOS_DB:
                for step in POWERS[name]:
                    x = x0.copy()
                    x[8] += step
                    rows.append(dict(extinction_dB=db, power_step=step, x=x.tolist()))

            out[name] = part("pump", name, rows, MAP_COUNT[line], CAMPAIGN, pool)
    store("pump.json", MAP_COUNT, out)


def field(names=("D2 tone", "D1 laser")):
    """the clouds of PUMPED at FIELD_DB and with pure light at each of FIELDS_G, with the best power of the pump at FIELD_DB and the tones referred to the transitions
    at each field. The points that the model refuses are left out"""
    out = {}
    with Pool(WORKERS) as pool:
        for name in names:
            line, kind, pump_line = PUMPED[name]
            x0, rows = np.array(best_power(name, FIELD_DB)["x"]), []
            for db in (None, FIELD_DB):
                for B in FIELDS_G:
                    x, p = x0.copy(), problem(line, db, kind, pump_line)
                    x[6] = B
                    try:
                        s = p.settings(x)
                        p.model_at(B).build(s.tones(p.model_at(B))[0], 1, 0, 2, secular=p.secular)
                    except d1.SecularError:
                        continue
                    rows.append(dict(extinction_dB=db, B_G=B, x=x.tolist()))
            out[name] = part("field", name, rows, MAP_COUNT[line], CAMPAIGN, pool)
    store("field.json", MAP_COUNT, out)


def plain(names=tuple(k for k, _ in PLAIN)):
    """the clouds without a pump at each of RATIOS_DB"""
    out = {}
    with Pool(WORKERS) as pool:
        for name, line in PLAIN:
            if name not in names:
                continue

            rows = [dict(extinction_dB=db, x=cloud(name).tolist()) for db in RATIOS_DB]
            out[name] = part("plain", name, rows, PLAIN_COUNT[line], CAMPAIGN, pool)
    store("plain.json", PLAIN_COUNT, out)


def best_power(name, db):
    """the row of the map of a cloud of PUMPED with the lowest mean <n> over the window of core.ensemble at the extinction ratio db"""
    return min((r for r in O.load(RESULTS, "pump.json")["lines"][name] if r["extinction_dB"] == db), key=lambda r: r["n_window"])


def kind_of(name):
    """the line, and the kind and the line of the pump of a cloud of PUMPED or PLAIN"""
    return PUMPED[name] if name in PUMPED else (name[:2], "eom", "")


def start_of(name):
    """the settings from which the search of a cloud begins: with a pump the lowest point at SEARCH_DB of the maps of its power and of the field, without one those of
    chapter 11"""
    if name not in PUMPED:
        return cloud(name)
    fields_ = [r for r in O.load(RESULTS, "field.json")["lines"][name] if r["extinction_dB"] == SEARCH_DB]
    return np.array(min(fields_ + [best_power(name, SEARCH_DB)], key=lambda r: r["n_window"])["x"])


def search(names=tuple(SEARCHED)):
    """the search of each cloud of SEARCHED at SEARCH_DB, its value averaged over ANGLES"""
    out = {}
    with Pool(WORKERS) as pool:
        for name in names:
            line, kind, pump_line = kind_of(name)
            x = start_of(name)
            steps = np.array(STEPS) * np.array([1, 1, 1, 1, 1, 1, abs(x[6]), 1, 1])
            problems = [problem(line, SEARCH_DB, kind, pump_line, a) for a in ANGLES[name]]
            out[name] = EN.search_rounds(problems, x, steps, SEARCHED[name], MAP_COUNT[line], CAMPAIGN + " search", pool, NUMERICS[line], ROUNDS,
                                         lambda k, compute: keep.unit(UNITS, "search_%s_%d" % (name.replace(" ", "_"), k), [x.tolist(), steps.tolist(), ANGLES[name]], compute),
                                         problems[0].accepts)
    store("search.json", MAP_COUNT, out)


def final(names=DESIGNS):
    """FINAL_COUNT trajectories of each design with pure light and at SEARCH_DB, at the settings of the earlier chapters with the power of the pump of best_power(), and at
    SEARCH_DB with the settings of the search"""
    out = {}
    with Pool(WORKERS) as pool:
        for name in names:
            line = kind_of(name)[0]
            if name in PUMPED:
                rows = [dict(extinction_dB=None, power_step=0.0, x=pumped(name).tolist(), searched=False)]
                rows.append(dict({k: best_power(name, SEARCH_DB)[k] for k in ("extinction_dB", "power_step", "x")}, searched=False))
            else:
                rows = [dict(extinction_dB=db, x=cloud(name).tolist(), searched=False) for db in (None, SEARCH_DB)]
            if name in SEARCHED:
                rows.append(dict(extinction_dB=SEARCH_DB, x=O.load(RESULTS, "search.json")["lines"][name]["x"], searched=True))
            out[name] = part("final", name, rows, FINAL_COUNT[line], CAMPAIGN + " final", pool)
    store("final.json", FINAL_COUNT, out)
    rows = O.load(RESULTS, "final.json")["lines"]["D2 tone"]                                         # the design to build now at SEARCH_DB, for the README
    q = min((r for r in rows if r["extinction_dB"] == SEARCH_DB), key=lambda r: r["n_window"])
    O.save(RESULTS, "headline.json", dict(n_10ms=q["n_10ms"], sem=q["sem"], P0_10ms=q["P0"], start="default", what="D2 line, second tone, extinction ratio of 20 dB"))


def store(name, count, out):
    """writes the lines or clouds out of a stage into results/NAME, beside those that the stage did not compute"""
    before = O.load(RESULTS, name).get("lines", {}) if os.path.exists(os.path.join(RESULTS, name)) else {}
    O.save(RESULTS, name, dict(count=count, lines=dict(sorted({**before, **out}.items()))))


EQUAL_DB, EQUAL_CLOUDS = (None, 20.0, 15.0, 10.0), 6               # of the stage equal, with twice as many clouds in pure light, whose spread gives the error: a few hot atoms carry much of <n>


def _equal_cloud(job):
    from core import optima as OPT
    key, name, y, k, db, phase = job
    return OPT.cloud(UNITS, key, name, y, k, dB=db, phase=phase)


def _equal_jobs(keys, name, found, first=0, count=EQUAL_CLOUDS):
    said = lambda db: "pure" if db is None else "%g" % db
    return [("%s_%s_%d_%d" % (keys, said(db), phase, k), name, q["y"], k, db, phase) for db, q in found.items() for phase in ((0,) if db is None else (0, 1)) for k in range(first, first + count * (2 if db is None else 1))]


def _equal_clouds(pool, keys, name, found, first=0, count=EQUAL_CLOUDS):
    """the row of results/equal.json for the settings found at each ratio, from the clouds of both phases of the ellipse. keys names the stored parts, and every stage follows the same atoms with the same random numbers"""
    said, rows, jobs = lambda db: "pure" if db is None else "%g" % db, {}, _equal_jobs(keys, name, found, first, count)
    got = pool.map(_equal_cloud, jobs, chunksize=1)
    for db, q in found.items():
        c = [[g for g, j in zip(got, jobs) if j[4] == db and j[5] == phase] for phase in ((0,) if db is None else (0, 1))]
        n = [np.array([v["n_window"] for v in part]) for part in c]
        every = [v for part in c for v in part]
        rows[name, db] = dict(name=name, extinction_dB=db, y=q["y"], estimate=q["n"], n_window=float(np.mean([v.mean() for v in n])), phases=[float(v.mean()) for v in n],
                              sem_window=float(F.alike([([(0, 0, 1 / len(c))] * len(c), c)]) * np.mean(n) / np.sqrt(len(n[0]))), clouds=len(every),          # the two phases of one number hold the same atoms and are one sample
                              **{k: float(np.mean([v[k] for v in every])) for k in ("lost_10ms", "P0", "photons", "home")}, times_us=every[0]["times_us"], n_t=np.mean([v["n_t"] for v in every], axis=0).tolist())
        print("   %s, %s dB: %.4f +- %.4f, the phases %s, lost %.3f" % (name, said(db), rows[name, db]["n_window"], rows[name, db]["sem_window"], np.round(rows[name, db]["phases"], 4).tolist(), rows[name, db]["lost_10ms"]), flush=True)
    return rows


def _store_equal(rows):
    """the rows into results/equal.json, beside those that other processes store"""
    import fcntl
    from core import optima as OPT
    with open(os.path.join(UNITS, "equal.lock"), "w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        old = {(q["name"], q["extinction_dB"]): q for q in O.load(RESULTS, "equal.json")["rows"]} if os.path.exists(os.path.join(RESULTS, "equal.json")) else {}
        rows = {**old, **rows}
        O.save(RESULTS, "equal.json", dict(names={n: OPT.box(n)[0] for n in OPT.NAMES}, rows=[rows[k] for k in sorted(rows, key=lambda k: (OPT.NAMES.index(k[0]), EQUAL_DB.index(k[1])))]))


FAMILY, APART = 1.6, 3.0                                           # of the stage families: the estimate over the lowest one up to which a family gets clouds, and by how many steps of the search one of its settings has to differ
PATH_DB = (None, 30.0, 25.0, 20.0, 17.5, 15.0, 12.5, 10.0)         # the ratios through which a family is followed


def families(names=None):
    """every configuration again: its best settings in pure light followed to 10 dB, and those at 10 dB to pure light, through ratios so close that each descent starts near its end. Two families of settings can lie close in the
    estimate and apart in the clouds. Each family near the lowest estimate therefore gets the clouds of the stage equal, and the coldest one stays in results/equal.json"""
    from core import optima as OPT
    said = lambda db: "pure" if db is None else "%g" % db
    with Pool(WORKERS) as pool:
        for name in [n for n in OPT.NAMES if names is None or n in names]:
            tag, steps = name.replace(", ", "_").replace(" ", "_"), np.array(OPT.box(name)[3], float)
            rows = {q["extinction_dB"]: q for q in O.load(RESULTS, "equal.json")["rows"] if q["name"] == name}
            first, near = {db: (q["y"], q["estimate"]) for db, q in rows.items()}, {db: [q["y"]] for db, q in rows.items()}
            for way, path in (("down", PATH_DB), ("up", PATH_DB[::-1])):
                y = first[path[0]][0]
                for db in path[1:]:
                    q = keep.unit(UNITS, "family_%s_%s_%s" % (tag, way, said(db)), [y, db], lambda: OPT.search(name, [y], pool, db, best=1))
                    y = q["y"]
                    print("%s, %s, %s dB: %.4f from %.4f" % (name, way, said(db), q["n"], q["starts"][0]), np.round(y, 3).tolist(), flush=True)
                    if db not in first:
                        continue
                    far = min(float(np.max(np.abs(np.subtract(y, other)) / steps)) for other in near[db])
                    print("   %.1f steps from the settings of %.4f" % (far, first[db][1]), flush=True)
                    if far < APART or q["n"] > FAMILY * first[db][1]:
                        continue
                    near[db].append(y)
                    row = _equal_clouds(pool, "family_cloud_%s_%s" % (tag, way), name, {db: q})[name, db]
                    if row["n_window"] < rows[db]["n_window"]:
                        print("   colder than the %.4f of the family before" % rows[db]["n_window"], flush=True)
                        rows[db] = row
                        _store_equal({(name, db): row})


MOVED_KHZ = (-120.0, -60.0, 60.0)                                  # of the stage moved: the dark resonance from its place, with both detunings of the pair together


def moved(names=None):
    """every configuration once more from its settings with the dark resonance moved. Settings that keep the narrow resonance on the red sideband across the core lie apart in this direction (Eq. 34.2). Where the estimate falls by
    more than one percent the settings get the clouds of the stage equal, and the colder ones stay in results/equal.json"""
    from core import optima as OPT
    with Pool(WORKERS) as pool:
        for name in [n for n in OPT.NAMES if names is None or n in names]:
            tag, last = name.replace(", ", "_").replace(" ", "_"), []
            rows = {q["extinction_dB"]: q for q in O.load(RESULTS, "equal.json")["rows"] if q["name"] == name}
            for db, row in rows.items():
                starts = [row["y"][:2] + [row["y"][2] + d, row["y"][3] + d] + row["y"][4:] for d in MOVED_KHZ] + last
                q = keep.unit(UNITS, "moved_%s_%s" % (tag, db), [starts, db], lambda: OPT.search(name, starts, pool, db, best=4))
                print("%s, %s dB: %.5f before, %.5f from" % (name, db, row["estimate"], q["n"]), [None if v is None else round(v, 4) for v in q["starts"]], np.round(q["y"], 2).tolist(), flush=True)
                if q["n"] < 0.99 * row["estimate"]:
                    last = [q["y"]]
                    new = _equal_clouds(pool, "moved_cloud_" + tag, name, {db: q})[name, db]
                    print("   clouds %.4f +- %.4f, %.4f before" % (new["n_window"], new["sem_window"], row["n_window"]), flush=True)
                    if new["n_window"] < row["n_window"]:
                        _store_equal({(name, db): new})


def elsewhere():
    """the pairs of the D1 line with an AOM for each tone in pure light at the settings of chapter 34, which searches them again beside those with a further tone. The estimates of both searches lie within a few percent, so that
    the clouds of the stage equal decide"""
    found = O.load(os.path.join(os.path.dirname(HERE), "34_cooling_channels", "results"), "shifting.json")["87"]
    with Pool(WORKERS) as pool:
        for name, case in (("D1 clock, AOMs", "D1 F'2 one"), ("D1 stretched, AOMs", "D1 stretched one")):
            q = found[case]["alone, no further tone"]
            new = _equal_clouds(pool, "elsewhere_cloud_" + name.replace(", ", "_").replace(" ", "_"), name, {None: dict(y=q["x"], n=q["n"])})[name, None]
            old = next(r for r in O.load(RESULTS, "equal.json")["rows"] if (r["name"], r["extinction_dB"]) == (name, None))
            print("   clouds %.4f +- %.4f, %.4f +- %.4f before" % (new["n_window"], new["sem_window"], old["n_window"], old["sem_window"]), flush=True)
            if new["n_window"] < old["n_window"]:
                _store_equal({(name, None): new})


GATHERED = 0.95                                                    # of the stage gathered: the estimate over that of the row below which the clouds follow


def from_others(name):
    """{(extinction ratio, partners in a site): settings y} that chapter 24 finds for one condition of the apparatus at a time, and chapter 33 for the light of AOMs, for a configuration of the D2 line of 87Rb"""
    out, there = {}, lambda chapter, file: os.path.join(ROOT, chapter, "results", file)
    if os.path.exists(there("24_tolerances", "single.json")):
        q = O.load(os.path.dirname(there("24_tolerances", "single.json")), "single.json")["clouds"].get("87 " + name, {})
        for case, key in (("ideal", (None, 0.0)), ("20 dB", (20.0, 0.0)), ("10 dB", (10.0, 0.0)), ("1e4 atoms", (None, 1.4)), ("1e5 atoms", (None, 14.0))):
            if case in q:
                out.setdefault(key, []).append(q[case]["y"])
    file = there("33_aom_light", "alike_87_%s.json" % name.split(",")[0].replace(" ", "_").replace("clock", "clock_2"))
    if name.endswith("AOMs") and os.path.exists(file):
        for r in O.load(os.path.dirname(file), os.path.basename(file))["rows"]:
            if not r.get("scatter_mG"):
                out.setdefault((r["extinction_dB"], float(r["partners"])), []).append(r["x"][:9])
        out[15.0, 0.0] = out.get((20.0, 0.0), []) + out.get((10.0, 0.0), [])
    return out


def gathered(names=None):
    """the configurations of the D2 line once more from the settings of from_others for the same conditions. Where the estimate then falls by more than 5 percent, the clouds of
    the stages equal and occupied decide, on the same atoms as before. Chapter 37 holds the light of AOMs with several atoms in a site"""
    from core import optima as OPT
    with Pool(WORKERS) as pool:
        for name in [n for n in OPT.NAMES if n.startswith("D2") and (names is None or n in names)]:
            tag, steps, eom = name.replace(", ", "_").replace(" ", "_"), np.array(OPT.box(name)[3], float), name.endswith("EOM")
            equal_, shared = ({(q["extinction_dB"], 0.0) if "extinction_dB" in q else (None, q["partners"]): q for q in O.load(RESULTS, file)["rows"] if q["name"] == name} for file in ("equal.json", "occupied.json"))
            for (db, number), found in from_others(name).items():
                row = (shared if number else equal_).get((db, number))
                if row is None:
                    continue
                found = OPT.with_lines(name, found + [row["y"]])
                q = keep.unit(UNITS, "gathered_%s_%s_%g" % (tag, "pure" if db is None else "%g" % db, number), [[row["y"]] + found, db, number], lambda: OPT.search(name, [row["y"]] + found, pool, db, best=2, partners=number, apart=0.5))
                apart = float(np.max(np.abs(np.subtract(q["y"], OPT.whole(name, row["y"]))) / steps))
                print("%s, %s dB, %g partners: %.5f before, %.5f from" % (name, db, number, row["estimate"], q["n"]), [None if v is None else round(v, 4) for v in q["starts"]], "%.1f steps apart" % apart, flush=True)
                if q["n"] > GATHERED * row["estimate"]:
                    continue
                if number:
                    c = pool.map(_occupied_cloud, [("gathered_cloud_%s_%g_%d" % (tag, number, k), name, q["y"], k, number) for k in range(OCCUPIED_CLOUDS)], chunksize=1)
                    n = np.array([v["n_window"] for v in c])
                    new = dict(row, y=q["y"], estimate=q["n"], n_window=float(n.mean()), sem_window=float(n.std(ddof=1) / np.sqrt(len(n))), clouds=n.tolist(), **{k: float(np.mean([v[k] for v in c])) for k in ("lost_10ms", "P0", "photons", "home")},
                               times_us=c[0]["times_us"], n_t=np.mean([v["n_t"] for v in c], axis=0).tolist())
                else:
                    new = _equal_clouds(pool, "gathered_cloud_" + tag, name, {db: q})[name, db]
                print("   clouds %.4f +- %.4f, %.4f +- %.4f before" % (new["n_window"], new["sem_window"], row["n_window"], row["sem_window"]), flush=True)
                if new["n_window"] < row["n_window"] and number:
                    d = O.load(RESULTS, "occupied.json")
                    O.save(RESULTS, "occupied.json", dict(d, rows=[new if (r["name"], r["partners"]) == (name, number) else r for r in d["rows"]]))
                elif new["n_window"] < row["n_window"]:
                    _store_equal({(name, db): new})


def across(names=None):
    """every configuration once more from the settings that the stages before found for its other extinction ratios, since each of them stores one ratio alone. Where an estimate there lies more than one percent below that of the
    row, a descent follows. The row takes its settings if their clouds are colder as well, until no ratio gains"""
    from core import optima as OPT
    with Pool(WORKERS) as pool:
        for name in [n for n in OPT.NAMES if names is None or n in names]:
            tag, refused = name.replace(", ", "_").replace(" ", "_"), set()          # the ratios whose clouds were not colder at the new settings
            for turn in range(4):
                rows = {q["extinction_dB"]: q for q in O.load(RESULTS, "equal.json")["rows"] if q["name"] == name}
                better = {}
                for db, row in rows.items():
                    others = [q["y"] for d, q in rows.items() if d != db]
                    n = OPT.mean_estimates(name, others, pool, db)
                    if db not in refused and np.nanmin(n) < 0.99 * row["estimate"]:
                        better[db] = keep.unit(UNITS, "across_%s_%s" % (tag, db), [others, db], lambda: OPT.search(name, others, pool, db, best=2))
                        print("%s, %s dB: %.5f before, %.5f from" % (name, db, row["estimate"], better[db]["n"]), [None if v is None else round(v, 4) for v in better[db]["starts"]], np.round(better[db]["y"], 2).tolist(), flush=True)
                if not better:
                    break
                for key, new in _equal_clouds(pool, "across_cloud_%s_%d" % (tag, turn), name, better).items():
                    print("   clouds %.4f +- %.4f, %.4f before" % (new["n_window"], new["sem_window"], rows[key[1]]["n_window"]), flush=True)
                    if new["n_window"] < rows[key[1]]["n_window"]:
                        _store_equal({key: new})
                    else:
                        refused.add(key[1])


FRESH, FRESH_CLOUDS = 100, 12                                      # of the stage fresh: the number of its first cloud, and the clouds of each phase of the ellipse, twice as many in pure light


def fresh(names=None):
    """the values of every row of results/equal.json from further clouds with atoms of their own. The stages before keep the coldest of several settings by the clouds, and the lowest of several values with errors lies below its true
    one. The clouds of this stage take no part in the choice, and chosen keeps the value that did"""
    from core import optima as OPT
    names = [n for n in OPT.NAMES if names is None or n in names]
    rows = {(q["name"], q["extinction_dB"]): q for q in O.load(RESULTS, "equal.json")["rows"]}
    found = {name: {db: dict(y=q["y"], n=q["estimate"]) for (n, db), q in rows.items() if n == name} for name in names}
    keys = {name: "fresh_cloud_" + name.replace(", ", "_").replace(" ", "_") for name in names}
    k, parts = (int(v) for v in os.environ.get(keep.PART, "0/1").split("/"))
    with Pool(WORKERS) as pool:
        if parts > 1:                                              # a part of the clouds, stored in units/
            pool.map(_equal_cloud, [j for name in names for j in _equal_jobs(keys[name], name, found[name], FRESH, FRESH_CLOUDS)][k::parts], chunksize=1)
            return
        for name in names:
            for key, new in _equal_clouds(pool, keys[name], name, found[name], FRESH, FRESH_CLOUDS).items():
                _store_equal({key: dict(new, chosen=rows[key].get("chosen", [rows[key]["n_window"], rows[key]["sem_window"]]))})


def equal(names=None):
    """every configuration with the same freedom: the search at each ratio starts from the settings known for pure light, those of chapter 28 among them, and from those found at the other ratios, twice through all of them. Several
    processes may compute one configuration each"""
    from core import optima as OPT
    other = os.path.join(os.path.dirname(HERE), "28_lattice_map", "results")
    lattice = O.load(other, "optima.json")["rows"] if os.path.exists(os.path.join(other, "optima.json")) else {}
    names, said = [n for n in OPT.NAMES if names is None or n in names], lambda db: "pure" if db is None else "%g" % db
    with Pool(WORKERS) as pool:
        for name in names:
            found, tag = {}, name.replace(", ", "_").replace(" ", "_")
            known = OPT.KNOWN[name] + [q["y"] for q in [lattice.get(name + "|1064|0.5")] if q]
            for turn in range(2):
                for db in EQUAL_DB:
                    starts = [found[d]["y"] for d in (db,) if d in found] + [q["y"] for d, q in found.items() if d != db] + (known if not turn else [])
                    q = keep.unit(UNITS, "equal_%s_%s_%d" % (tag, said(db), turn), [starts, db], lambda: OPT.search(name, starts, pool, db, best=1))
                    if db not in found or q["n"] < found[db]["n"]:
                        found[db] = q
                    print("%s, %s dB, turn %d: %.4f from" % (name, said(db), turn, q["n"]), [None if v is None else round(v, 4) for v in q["starts"]], np.round(q["y"], 3).tolist(), flush=True)
            for db in EQUAL_DB if OPT.others(name) else ():        # the settings of other chapters for every condition, which lie apart from those of pure light
                starts = [found[db]["y"]] + OPT.others(name)
                q = keep.unit(UNITS, "equal_%s_%s_others" % (tag, said(db)), [starts, db], lambda: OPT.search(name, starts, pool, db, best=2))
                print("%s, %s dB, starts of other chapters: %.4f from" % (name, said(db), q["n"]), [None if v is None else round(v, 4) for v in q["starts"]], np.round(q["y"], 3).tolist(), flush=True)
                if q["n"] < found[db]["n"]:
                    found[db] = q
            for db in EQUAL_DB:                                    # once more from the best settings of every ratio, with descents from the two lowest starts, since two families of settings can lie close in the estimate
                starts = [found[db]["y"]] + [found[d]["y"] for d in EQUAL_DB if d != db]
                q = keep.unit(UNITS, "equal_%s_%s_last" % (tag, said(db)), [starts, db], lambda: OPT.search(name, starts, pool, db, best=2))
                print("%s, %s dB, last turn: %.4f from" % (name, said(db), q["n"]), [None if v is None else round(v, 4) for v in q["starts"]], np.round(q["y"], 3).tolist(), flush=True)
                if q["n"] < found[db]["n"]:
                    found[db] = q
            _store_equal(_equal_clouds(pool, "equal_cloud_" + tag, name, found))


DESIGN = "design to build now"                                      # of the stage occupied, with its constant settings, the last of core.optima.KNOWN
OCCUPIED_CLOUDS, OCCUPIED_HELD = 8, 4                              # of the stage occupied: the clouds at the settings found, and those with the light of one atom


def _occupied_cloud(job):
    from core import optima as OPT
    key, name, y, k, number = job
    return OPT.cloud(UNITS, key, name, y, k, partners=number)


def occupied(names=None):
    """every configuration in pure light with a few and with many atoms in each site (core.optima.PARTNERS), whose collisions heat them: the settings searched for each number from those of one atom, and the clouds there and
    with the light of one atom. Several processes may compute one configuration each"""
    import fcntl
    from core import optima as OPT
    asked, names, path = names, [n for n in OPT.NAMES if names is None or n in names], os.path.join(RESULTS, "occupied.json")
    alone = {q["name"]: q for q in O.load(RESULTS, "equal.json")["rows"] if q["extinction_dB"] is None} if names else {}
    order = [DESIGN] + list(OPT.NAMES)

    def store(rows):
        with open(os.path.join(UNITS, "occupied.lock"), "w") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            before = {(q["name"], q["partners"]): q for q in O.load(RESULTS, "occupied.json")["rows"]} if os.path.exists(path) else {}
            every = {**before, **rows}
            O.save(RESULTS, "occupied.json", dict(rows=[every[k] for k in sorted(every, key=lambda k: (order.index(k[0]), k[1]))]))
    with Pool(WORKERS) as pool:
        if asked is None or DESIGN in asked:
            y, rows = OPT.KNOWN["D2 clock, EOM"][-1], {}
            jobs = [("occupied_cloud_design_%g_%d" % (number, k), "D2 clock, EOM", y, k, number) for number in OPT.PARTNERS for k in range(OCCUPIED_CLOUDS)]
            got = pool.map(_occupied_cloud, jobs, chunksize=1)
            for number in OPT.PARTNERS:
                c = [g for g, j in zip(got, jobs) if j[4] == number]
                n = np.array([v["n_window"] for v in c])
                rows[DESIGN, number] = dict(name=DESIGN, partners=number, y=y, n_window=float(n.mean()), sem_window=float(n.std(ddof=1) / np.sqrt(len(n))), clouds=n.tolist(), **{k: float(np.mean([v[k] for v in c])) for k in ("lost_10ms", "P0", "photons", "home")})
                print("%s, %g partners: %.4f +- %.4f, in n = 0 %.3f, lost %.3f" % (DESIGN, number, *[rows[DESIGN, number][k] for k in ("n_window", "sem_window", "P0", "lost_10ms")]), flush=True)
            store(rows)
        for name in names:
            y, found, tag = alone[name]["y"], {}, name.replace(", ", "_").replace(" ", "_")
            for turn in range(2):
                for number in OPT.PARTNERS[1:]:
                    starts = [found[m]["y"] for m in sorted(found, key=lambda m: m != number)] + ([y] + OPT.KNOWN[name] if not turn else [])
                    q = keep.unit(UNITS, "occupied_%s_%g_%d" % (tag, number, turn), [starts, number], lambda: OPT.search(name, starts, pool, best=2, partners=number))
                    if number not in found or q["n"] < found[number]["n"]:
                        found[number] = q
                    print("%s, %g partners, turn %d: %.4f from" % (name, number, turn, q["n"]), [None if v is None else round(v, 4) for v in q["starts"]], np.round(q["y"], 3).tolist(), flush=True)
            jobs = [("occupied_cloud_%s_%g_%s%d" % (tag, number, "held_" * held, k), name, y if held else q["y"], k, number) for number, q in found.items() for held in (False, True) for k in range(OCCUPIED_HELD if held else OCCUPIED_CLOUDS)]
            got, rows = pool.map(_occupied_cloud, jobs, chunksize=1), {}
            for number, q in found.items():
                c, h = ([g for g, j in zip(got, jobs) if j[4] == number and ("held" in j[0]) == held] for held in (False, True))
                n, e = np.array([v["n_window"] for v in c]), np.array([v["n_window"] for v in h])
                rows[name, number] = dict(name=name, partners=number, y=q["y"], estimate=q["n"], n_window=float(n.mean()), sem_window=float(n.std(ddof=1) / np.sqrt(len(n))), clouds=n.tolist(), held=float(e.mean()),
                                          held_sem=float(e.std(ddof=1) / np.sqrt(len(e))), **{k: float(np.mean([v[k] for v in c])) for k in ("lost_10ms", "P0", "photons", "home")}, times_us=c[0]["times_us"],
                                          n_t=np.mean([v["n_t"] for v in c], axis=0).tolist())
                print("   %s, %g partners: %.4f +- %.4f, with the light of one atom %.4f +- %.4f, in n = 0 %.3f, lost %.3f" % (name, number, *[rows[name, number][k] for k in ("n_window", "sem_window", "held", "held_sem", "P0", "lost_10ms")]), flush=True)
            store(rows)


WAVES = [(n, None) for n in ("D2 clock, EOM", "D2 stretched, EOM", "D2 clock, AOMs", "D2 stretched, AOMs", "D1 clock, EOM", "D1 stretched, EOM", "D1 clock, AOMs", "D1 stretched, AOMs")] + [(n, 10.0) for n in ("D2 clock, EOM", "D2 stretched, EOM", "D2 clock, AOMs", "D2 stretched, AOMs")]          # of the stage waves: every configuration in pure light, and those of the D2 line at an extinction ratio of 10 dB
said_wave = lambda name, dB: name if dB is None else "%s, %g dB" % (name, dB)
FEWER = 150                                                        # the atoms of every configuration but the first two, whose clouds the study quotes most. The ratios of all of them are averaged


def waves(only=None):
    """the clouds of the configurations with the whole motion of every atom as a wave function, beside the classical orbits across the core that all the clouds of the study take. waves:D2_stretched,_EOM_10 takes one of them"""
    from core import waves_and_orbits as WO
    found = {(r["name"], r["extinction_dB"]): r["y"] for r in O.load(RESULTS, "equal.json")["rows"]}
    mine = [q for q in WAVES if only is None or only[0].replace("_", " ") in ("%s %g" % (q[0], q[1] or 0.0), q[0])]
    with Pool(WORKERS) as pool:
        out = WO.compare(pool, UNITS, {said_wave(*q): (q[0], found[q], q[1], WO.ATOMS if q in WAVES[:2] else FEWER) for q in mine})
    path = os.path.join(RESULTS, "waves.json")
    before = O.load(RESULTS, "waves.json") if os.path.exists(path) else {}
    before = before["configurations"] if before.get("times_us") == list(WO.TIMES_US) else {}
    O.save(RESULTS, "waves.json", dict(times_us=list(WO.TIMES_US), configurations={said_wave(*q): out.get(said_wave(*q), before.get(said_wave(*q))) for q in WAVES if said_wave(*q) in out or said_wave(*q) in before}))


def component(name="D1 clock, EOM", dB=20.0, free="D2 stretched, AOMs"):
    """whether the light of a configuration optimized at an extinction ratio uses its impurity: its estimate with both beams at this ratio, with the forward or the returned one alone, and with pure light. For the tones of
    free, which are independent of one another, the estimate at the settings of 15 and 10 dB, there and in pure light"""
    from core import level_rates as LR, optima as OPT
    found = {(q["name"], q["extinction_dB"]): q["y"] for q in O.load(RESULTS, "equal.json")["rows"]}
    y, rows = found[name, dB], {}
    for beams, ratio in (("both", dB), ("forward", (dB, None)), ("returned", (None, dB)), ("none", None)):
        rows[beams] = float(np.mean([LR.Estimate(*OPT.point(name, y, ratio, phase), "default", **OPT.FINE).mean() for phase in (0, 1)]))
        print("%s at its settings of %g dB, impure beams: %s, estimate %.4f" % (name, dB, beams, rows[beams]), flush=True)
    others = {}
    for ratio in (15.0, 10.0):
        others["%g" % ratio] = {kind: float(np.mean([LR.Estimate(*OPT.point(free, found[free, ratio], r, phase), "default", **OPT.FINE).mean() for phase in (0, 1)])) for kind, r in (("impure", ratio), ("pure", None))}
        print("%s at its settings of %g dB: estimate %.4f, in pure light %.4f" % (free, ratio, others["%g" % ratio]["impure"], others["%g" % ratio]["pure"]), flush=True)
    O.save(RESULTS, "component.json", dict(name=name, extinction_dB=dB, y=y, n=rows, free=dict(name=free, n=others)))


ERRORS_MG = (1.0, 2.0, 4.0, 7.0, 10.0, 15.0, 20.0, 30.0, 50.0, 80.0, 130.0, 200.0, 300.0, 500.0, 800.0, 1000.0)          # of the field, with both signs


def errors():
    """the estimate of every configuration at its settings for pure light in a field that errs, over that in the right field"""
    from core import optima as OPT
    rows, out = {(q["name"], q["extinction_dB"]): q for q in O.load(RESULTS, "equal.json")["rows"]}, {}
    with Pool(WORKERS) as pool:
        for name in OPT.NAMES:
            if (name, None) in rows:
                y = rows[name, None]["y"]
                n = pool.map(OPT.estimate, [(name, y, None, 0, e, "default") for e in (0.0,) + tuple(s * v for v in ERRORS_MG for s in (1, -1))], chunksize=1)
                worse = np.nanmax(np.where(np.isfinite(n[1:]), n[1:], 5.0).reshape(-1, 2), axis=1) / n[0]
                out[name] = dict(alone=n[0], rise=worse.tolist())
                print("%-20s %.4f, times" % (name, n[0]), dict(zip(ERRORS_MG, np.round(worse, 2).tolist())), flush=True)
    O.save(RESULTS, "errors.json", dict(errors_mG=ERRORS_MG, configurations=out))


STAGES = dict(equal=equal, families=families, moved=moved, elsewhere=elsewhere, gathered=gathered, across=across, fresh=fresh, component=component, occupied=occupied, waves=waves, errors=errors, axis=axis, beams=beams, further=further, followed=followed, pump=pump, field=field, plain=plain, search=search, final=final)

if __name__ == "__main__":
    os.makedirs(RESULTS, exist_ok=True)
    for name in sys.argv[1:] or list(STAGES):
        print(name, flush=True)
        if ":" in name:                                   # one line of a stage: pump:D1
            name, arg = name.split(":")
            STAGES[name]((arg.replace("_", " "),))
        else:
            STAGES[name]()
