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
    python run.py minima        results/minima.json    every configuration searched again far from its settings, from random ones and from other fields and pumps
    python run.py high_field    results/high_field.json the clock pair of the D2 line with one EOM against the field, with every other setting searched again at each field, and its clouds at 25 G
    python run.py transitions   results/transitions.json which transitions of the opposite components heat the clock pair at 10 dB, near 7 G and at 25 G: the estimate with single ones alone and without them, and the pump across the core
    python run.py waves         results/waves.json     two of them with the motion of every atom in all three dimensions as a wave function, beside the classical orbits across the core
    python run.py waves_more    results/waves_more.json the same for the further settings that this file holds, among them the clock pair with a quarter of the light returned
    python run.py errors        results/errors.json    the estimate of these configurations in pure light with an error of the field and every tone held
    python run.py headline      results/headline.json  the value of this chapter on the map of the chapters
    python run.py hot           results/hot.json       what the atoms that start in high axial levels add to <n>, in sites that keep 24 levels and in sites that keep 16 as those of the clouds
    python run.py hot_light     results/hot_light.json the lights that hardly cool these atoms, searched again with an estimate that holds them, and clouds with every axial level before and after
    python run.py hot_elsewhere results/hot_elsewhere.json clouds with every axial level for the stretched pairs of 85Rb in the light of AOMs (chapters 24 and 33) and for that of the D1 line in circular lattice light (chapter 39)

Every tone, the lines of the modulator included, has the same extinction ratio: the power of its circular component over that of the opposite one. The two components
are coherent (core.pumping.elliptical, core.d1.CoherentModel). The other settings are those of the clouds of chapters 11 and 13. The maps rank their points by the mean
<n> between 7 and 10 ms. Every point of a stage follows the same atoms with the same random numbers. A stage for one cloud alone is written pump:D1_tone. RUN_WORKERS
sets the number of processes (default 10).
"""
import json
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import subprocess
import sys
from dataclasses import replace
from multiprocessing import Pool
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
import config                                                      # noqa: E402

for _name, _value in json.loads(os.environ.get("RUN_CONFIG", "{}")).items():          # a process of the stage hot_elsewhere has another isotope or another lattice, set before core loads
    setattr(config, _name, _value)
from core import d1, ensemble as EN, free as F, keep, manifold as MF, optics as OP, optimize as O, parameters as par, places, pumping as PU    # noqa: E402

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


SCANNED, SCAN_G = "D2 clock, EOM", (0.5, 1.5, 3.23, 4.4, 6.0, 8.0, 10.0, 12.5, 15.0, 17.5, 20.0, 22.5, 25.0, 28.0, 32.0, 36.0, 42.0, 50.0)          # the configuration and the fields of the stage high_field
SCAN_TURNS, HELD_UM, HELD_LEVELS, HELD_UK, HELD_US = 5, (0.0, 6.0, 12.0), 6, 8.0, (3e3, 1e4)          # its turns between neighboring points, and of the test in a second program the distances from the axis, the axial levels, the start and the times
SCAN_DB, SCAN_R, SCAN_CLOUDS, SCAN_ERRORS_MG = (None, 20.0, 15.0, 10.0), (0.5, 0.25), 8, (30, 60, 100, 150, 200, 300, 400, 600, 800, 1000)          # its extinction ratios, returned fractions, clouds of each phase of the ellipse, and errors of the field
SCAN_TILTS_DEG = (2.0, 4.0, 6.0, 8.0, 10.0, 13.0, 16.0)          # its angles of the field from the fiber
GROUND, START_ATOMS = [(1, m) for m in (-1, 0, 1)] + [(2, m) for m in (-2, -1, 0, 1, 2)], 448          # the sublevels in which its atoms start one after the other, and their number for each


def _returned(job):
    """for (R, y, extinction ratio, phase, error of the field in mG, None) the estimate of SCANNED at the settings y when the fraction R of the forward light returns, and with (key, number) in the place of None a cloud"""
    from core import optima as OPT
    R, y, dB, phase, error, cloud = job
    OPT.R = float(np.log10(R))
    if cloud:
        return OPT.cloud(UNITS, "%s_%d_%d" % (cloud[0], phase, cloud[1]), SCANNED, y, cloud[1], dB=dB, phase=phase)
    return OPT.estimate((SCANNED, y, dB, phase, error, "default", 0.0))


OPPOSITE = {"control": ("control",), "probe": ("probe",), "pump": ("dark-state pump",), "repumpers": ("F = 1", "F = 2"), "all": ("",), "none": ("no tone",)}          # the tones whose opposite component stays


def _opposite(job):
    """the estimate of SCANNED at the settings y in light of dB when only the tones named keep their opposite component"""
    from core import level_rates as LR, optima as OPT
    y, dB, phase, names = job
    p, x = OPT.point(SCANNED, y, dB, phase)
    p.impure = names
    return float(LR.Estimate(p, x, "default", **OPT.FINE).mean())


def _transition(job):
    """the estimate of SCANNED at the settings y in light of 10 dB when the opposite components act on the pairs (tone, ground sublevel) on alone, or on every pair but these"""
    from core import level_rates as LR, optima as OPT
    y, phase, on, alone = job
    p, x = OPT.point(SCANNED, y, 10.0, phase)
    p.spared = {start: [g for g in GROUND if ((tone, g) in on) != alone] for tone, start in PARTS.items()}
    return float(LR.Estimate(p, x, "default", **OPT.FINE).mean())


def _directions(job):
    """the estimate of SCANNED at the settings y in light of dB for the angles (degrees) of the long axes of the ellipses of the forward and of the returned beam, without the opposite components on the pairs (tone, ground sublevel) off"""
    from core import level_rates as LR, optima as OPT
    y, dB, angles, off = job
    p, x = OPT.point(SCANNED, y, dB, 0)
    p.angles_deg, p.spared = angles, {PARTS[tone]: [g] for tone, g in off}
    return float(LR.Estimate(p, x, "default", **OPT.FINE).mean())


def _turned_cloud(job):
    """a cloud of SCANNED at the settings y in light of 10 dB for the angles (degrees) of the ellipses of the forward and of the returned beam"""
    from core import optima as OPT
    from core.lattices import Serial
    y, angles, k = job

    def compute():
        p, x = OPT.point(SCANNED, y, 10.0, 0)
        p.angles_deg = angles
        s = EN.evaluate(p, [x], TURNED_ATOMS, "turned %d" % k, Serial(), state=OPT.home(SCANNED), numerics=dict(EN.FAST_TENSOR, nodes=28, batch=10 * TURNED_ATOMS, levels=16))[0]
        return {key: float(s[key]) for key in ("n_window", "sem_window", "lost_10ms", "P0")}
    return keep.unit(UNITS, "turned_%g_%g_%d" % (*angles, k), [[float(v) for v in y], list(angles), TURNED_ATOMS, k], compute)


def _pump_across(y):
    """the pump of SCANNED at the settings y in light of 10 dB for an atom at each distance from the axis: its distance from |1,0> -> |1',-1>, the transition that it drives, and from |1,-1> -> |1',0>, that of its opposite component,
    in MHz, and the rates (1/ms) at which the two components excite |1,0> and |1,-1>. Then these rates as the mean over the orbits of the cloud"""
    from core import cloud, level_rates as LR, optima as OPT
    p, x = OPT.point(SCANNED, y, 10.0, 0)
    s = p.settings(x)
    t = next(t for t in s.tones(p.model)[0] if t.name.startswith(PARTS["pump"]))
    r, w, share = LR.orbits("default", OPT.FINE["count"])
    rows, drives = [], (("own", (1, 0), (1, -1), t.q, 1.0), ("opposite", d1.G1, (1, 0), -t.q, abs(t.opposite)))
    for u in r:
        site = cloud.Site(p, u)
        S, row = site.model(s).S, dict(r_um=float(u))
        for key, g, e, q, part in drives:
            Om = d1.TWO_PI * t.rabi0_MHz * part * np.sqrt(site.p) * np.abs(S.L[q][:, S.g[g]])
            D = d1.TWO_PI * (t.f_MHz - (S.Ee - S.Eg[S.g[g]]))
            row[key + "_MHz"], row[key + "_per_ms"] = float(t.f_MHz - S.transition_MHz(g, e)), float(1e3 * (S.gamma * Om ** 2 / (S.gamma ** 2 + 2 * Om ** 2 + 4 * D ** 2)).sum())
        rows.append(row)
    seen = w @ share
    return dict(rows=rows, mean={key: float(seen @ [q[key + "_per_ms"] for q in rows] / seen.sum()) for key in ("own", "opposite")})


def further_pair(y, r_um):
    """for SCANNED at the settings y in light of 10 dB and an atom at the distance r_um from the axis, in kHz: how far the probe lies below the narrow resonance of |1,0> -> |2,0>, with the light shifts by every tone, and how far the red
    sideband of the axial motion lies below it"""
    from core import cloud, optima as OPT, trap
    p, x = OPT.point(SCANNED, y, 10.0, 0)
    s = p.settings(x)
    tones, probe, control = s.tones(p.model)
    site = cloud.Site(p, r_um)
    model = site.model(s)
    S, here = model.S, [replace(t, rabi0_MHz=np.sqrt(site.p) * t.rabi0_MHz) for t in tones]
    shift = lambda g: sum(abs(Om) ** 2 * D / (S.gamma ** 2 + 2 * abs(Om) ** 2 + 4 * D ** 2) for _, h, _, Om, D in model.couplings(here) if h == g) / d1.TWO_PI          # MHz
    level = lambda g: S.Eg[S.g[g]] + shift(g)
    return 1e3 * (level((2, 0)) - level((1, 0)) - tones[probe].f_MHz + tones[control].f_MHz), trap.axial_frequency_kHz() * np.sqrt(site.p)


def _tilted(job):
    """the estimate of SCANNED at the settings y in light of dB when the field turns by deg from the fiber at the same strength and every tone stays (core.optima.frozen), in the model of core.stretched with the coherences of the clock pair"""
    from core import level_rates as LR, optima as OPT, stretched as ST
    y, dB, phase, deg = job
    tones, x = OPT.frozen(SCANNED, y, dB, phase), OPT.point(SCANNED, y, dB, phase)[1]
    tones = dict(tones, tilted=True, numbers=dict(tones["numbers"], tilt=float(np.deg2rad(deg))))
    return float(LR.Estimate(OPT.thawed(ST.StretchedProblem("clock", "D2"), tones), x, "default", **OPT.FINE).mean())


def _held(job):
    """<n> of an atom held at the distance r_um from the axis in light with the settings y of SCANNED, from core.d1 and from core.product_states"""
    from core import optima as OPT, product_states as PS
    y, dB, r_um = job
    p, x = OPT.point(SCANNED, y, dB, 0)
    p.every_path = True                                            # the paths through the excited sublevels as amplitudes
    return dict(field_G=y[5], extinction_dB=dB, **PS.beside(p, x, r_um, (1, -1), HELD_LEVELS, HELD_UK, HELD_US))


def high_field():
    """the clock pair of the D2 line in the light of one EOM against the field, with every other setting searched again at each field: chains of searches from the settings of results/equal.json and from those of core.optima.HIGH_FIELD,
    up and down in the field, each from the settings of the field before. Then the settings for HIGH_G at each purity with half and with a quarter of the light returned, their clouds, the settings of 15 dB with a quarter returned at
    the other purities, clouds in pure light that start in each ground sublevel, the estimate with an error of the field or a tilt of it from the fiber, and that at 10 dB when only one tone keeps its opposite component. Last, atoms held at
    HELD_UM from the axis in a second program"""
    from concurrent.futures import ThreadPoolExecutor
    from core import optima as OPT
    from core.search import descent
    _, lower, upper, steps = OPT.box(SCANNED)
    steps, near = np.array(steps, float), {r["extinction_dB"]: r["y"] for r in O.load(RESULTS, "equal.json")["rows"] if r["name"] == SCANNED}
    phases, said = lambda dB: (0,) if dB is None else (0, 1), lambda dB: "pure" if dB is None else "%g" % dB

    with Pool(WORKERS) as pool:
        def estimates(R, dB, points, error=0.0):
            return np.reshape(pool.map(_returned, [(R, [float(v) for v in y], dB, f, error, None) for y in points for f in phases(dB)], chunksize=1), (len(points), -1)).mean(axis=1)

        def searched(tag, R, dB, y, B):
            """the best settings in the field B, from the settings y"""
            low, high, y = np.array(lower, float), np.array(upper, float), np.array(y, float)
            low[5] = high[5] = y[5] = B

            def compute():
                x, value, _ = descent(lambda points: np.log(estimates(R, dB, points)), y, low, high, steps, rounds=14, tol=0.01)
                return dict(y=x.tolist(), n=float(np.exp(value)))
            return keep.unit(UNITS, "high_%s_R%g_%s_%g" % (tag, R, said(dB), B), [y.tolist(), R, dB, B], compute)

        def chain(job):
            tag, dB, y, fields = job
            rows = []
            for B in fields:
                q = searched(tag, 0.5, dB, y, B)
                y = q["y"]
                rows.append(dict(extinction_dB=dB, field_G=B, estimate=q["n"], y=y))
            return rows
        chains = [(tag, dB, y, fields) for dB in SCAN_DB for tag, y, fields in (("high_down", OPT.HIGH_FIELD, [B for B in SCAN_G if 10 <= B <= OPT.HIGH_G][::-1]), ("high_up", OPT.HIGH_FIELD, [B for B in SCAN_G if B > OPT.HIGH_G]),
                                                                                ("low_up", near[dB], [B for B in SCAN_G if 6 <= B < 20]), ("low_down", near[dB], [B for B in SCAN_G if B < 6][::-1]))]
        with ThreadPoolExecutor(len(chains)) as side:
            every = [r for rows in side.map(chain, chains) for r in rows]
        best = lambda dB, B: min((r for r in every if (r["extinction_dB"], r["field_G"]) == (dB, B)), key=lambda r: r["estimate"])
        for turn in range(SCAN_TURNS):                             # every point from the settings of the other purities at its field and of its own purity at the fields beside it, where these are lower
            starts = []
            for dB, B in [(dB, B) for dB in SCAN_DB for B in SCAN_G]:
                beside = [best(d, B)["y"] for d in SCAN_DB if d != dB] + [best(dB, b)["y"] for j, b in enumerate(SCAN_G) if abs(j - SCAN_G.index(B)) == 1]
                beside = [y[:5] + [B] + y[6:] for y in beside]
                n = estimates(0.5, dB, beside)
                if n.min() < 0.997 * best(dB, B)["estimate"]:
                    starts.append((dB, B, beside[int(n.argmin())]))
            if not starts:
                break
            with ThreadPoolExecutor(len(starts)) as side:
                again = list(side.map(lambda q: searched("beside%d" % turn, 0.5, q[0], q[2], q[1]), starts))
            every += [dict(extinction_dB=dB, field_G=B, estimate=q["n"], y=q["y"]) for (dB, B, _), q in zip(starts, again)]
        scan = [best(dB, B) for dB in SCAN_DB for B in SCAN_G]
        found = {(R, dB): searched("held", R, dB, OPT.HIGH_FIELD, OPT.HIGH_G) for R in SCAN_R for dB in SCAN_DB}
        one = found[0.25, 15.0]["y"]
        wanted = [("held", R, dB, q["y"], q["n"]) for (R, dB), q in found.items()] + [("one", 0.25, dB, one, float(estimates(0.25, dB, [one])[0])) for dB in (20.0, 10.0)]
        rows = []
        for tag, R, dB, y, n in wanted:
            key, count = "high_cloud_%s_R%g_%s" % (tag, R, said(dB)), SCAN_CLOUDS * (2 if dB is None else 1)          # a few hot atoms carry much of <n> in pure light
            c = [pool.map(_returned, [(R, y, dB, f, 0.0, (key, FRESH + k)) for k in range(count)], chunksize=1) for f in phases(dB)]
            rows.append(dict(_of_clouds(c, SCANNED, dB, y, n), tag=tag, R=R))
            print("%s, R = %g, %s dB: %.4f +- %.4f, estimate %.4f" % (tag, R, said(dB), rows[-1]["n_window"], rows[-1]["sem_window"], n), flush=True)
        starts = []
        for state in GROUND:
            r = OPT.sample(pool, WORKERS, SCANNED, found[0.5, None]["y"], count=START_ATOMS, state=state)
            starts.append(dict(state=state, **{k: float(r[k]) for k in ("n_window", "sem_window", "lost_10ms", "P0")}))
        rise = [dict(field_G=y[5], extinction_dB=dB, rise={"%d" % (s * e): float(estimates(0.5, dB, [y], float(s * e))[0] / estimates(0.5, dB, [y])[0]) for e in SCAN_ERRORS_MG for s in (1, -1)})
                for y, dB in ((near[None], None), (found[0.5, None]["y"], None), (found[0.5, 20.0]["y"], 20.0))]
        tilted = []
        for y, dB in [(near[dB], dB) for dB in (None, 20.0, 10.0)] + [(found[0.5, dB]["y"], dB) for dB in (None, 20.0, 10.0)]:
            n = np.reshape(pool.map(_tilted, [(y, dB, f, deg) for deg in (0.0,) + SCAN_TILTS_DEG for f in phases(dB)], chunksize=1), (1 + len(SCAN_TILTS_DEG), -1)).mean(axis=1)
            tilted.append(dict(field_G=y[5], extinction_dB=dB, estimate=float(n[0]), rise={"%g" % deg: float(v / n[0]) for deg, v in zip(SCAN_TILTS_DEG, n[1:])}))
        opposite = []
        for y in (near[10.0], found[0.5, 10.0]["y"]):
            n = np.reshape(pool.map(_opposite, [(y, 10.0, f, names) for names in OPPOSITE.values() for f in (0, 1)], chunksize=1), (-1, 2)).mean(axis=1)
            opposite.append(dict(field_G=y[5], extinction_dB=10.0, estimate=dict(zip(OPPOSITE, n.tolist()))))
        held = pool.map(_held, [(y, dB, r) for y, dB in ((found[0.5, None]["y"], None), (found[0.5, 10.0]["y"], 10.0), (near[10.0], 10.0)) for r in HELD_UM], chunksize=1)
    O.save(RESULTS, "high_field.json", dict(field_G=OPT.HIGH_G, scan=scan, rows=rows, starts=starts, errors=rise, tilted=tilted, opposite=opposite, held=held))


PARTS = {"control": "control", "probe": "probe", "pump": "dark-state pump", "F = 1 repumper": "F = 1", "F = 2 repumper": "F = 2"}          # the tones whose opposite component the stage transitions switches off on single ground sublevels, by the first letters of their names
BETWEEN_DEG, FORWARD_DEG = (0.0, 22.5, 45.0, 67.5, 90.0), (0.0, 45.0, 90.0, 135.0)          # its angles between the long axes of the ellipses of the two beams, and those of the ellipse of the forward beam from the polarization of the lattice
TURNED_DEG, TURNED_ATOMS, TURNED_CLOUDS = (0.0, 45.0, 90.0), 550, 2          # the angles between the ellipses of its clouds, the atoms of a cloud, and the clouds for each of two angles of the forward ellipse


def transitions():
    """the clock pair of the D2 line at 10 dB in the light found below 10 G (results/equal.json) and at HIGH_G (results/high_field.json): the estimate with every opposite component, with none, with that of one tone on one ground
    sublevel alone and with every other one, and the distances of the pump from its own transition and from that of its opposite component across the core. Then the estimate at 20, 15 and 10 dB against the angle between
    the two ellipses (BETWEEN_DEG), the mean over the angles of the forward one and both senses, at 10 dB below 10 G also without the two parts that couple |1,0> and |2,0>, and clouds in the light below 10 G at three of these angles"""
    from core import optima as OPT
    lights = [next(r for r in O.load(RESULTS, "equal.json")["rows"] if (r["name"], r["extinction_dB"]) == (SCANNED, 10.0))["y"],
              next(r for r in O.load(RESULTS, "high_field.json")["rows"] if (r["tag"], r["R"], r["extinction_dB"]) == ("held", 0.5, 10.0))["y"]]
    single, coupled = [((tone, g),) for tone in PARTS for g in GROUND], (("control", (2, 0)), ("probe", (1, 0)))
    sets = [()] + single + [coupled]                               # nothing, each pair of a tone and a sublevel, and the two that together couple |1,0> and |2,0>
    with Pool(WORKERS) as pool:
        rows = []
        for y in lights:
            n = np.reshape(pool.map(_transition, [(y, f, on, alone) for on in sets for alone in (True, False) for f in (0, 1)], chunksize=1), (len(sets), 2, 2)).mean(axis=2)
            none, every = n[0]
            rows.append(dict(field_G=y[5], none=none, every=every, across=_pump_across(y),
                             parts=[dict(on=[[tone, list(g)] for tone, g in on], alone=float(a - none), without=float(every - b)) for on, (a, b) in zip(sets[1:], n[1:])]))
            print("%.1f G: %.4f with every opposite component and %.4f with none. The largest parts, alone and as the decrease without them:" % (y[5], every, none))
            for q in sorted(rows[-1]["parts"], key=lambda q: -q["without"])[:5]:
                print("    %-45s %+.4f %+.4f" % (", ".join("%s on |%d,%+d>" % (tone, *g) for tone, g in q["on"]), q["alone"], q["without"]), flush=True)
        found = [(r["y"], r["extinction_dB"]) for r in O.load(RESULTS, "equal.json")["rows"] if r["name"] == SCANNED and r["extinction_dB"]]
        found += [(r["y"], r["extinction_dB"]) for r in O.load(RESULTS, "high_field.json")["rows"] if (r["tag"], r["R"]) == ("held", 0.5) and r["extinction_dB"]]
        cases = [(y, dB, off) for y, dB in found for off in (((), coupled) if y == lights[0] else ((),))]
        jobs = [(y, dB, (a, (a + sense * turn) % 180.0), off) for y, dB, off in cases for turn in BETWEEN_DEG for a in FORWARD_DEG for sense in (1, -1)]
        n = np.reshape(pool.map(_directions, jobs, chunksize=1), (len(cases), len(BETWEEN_DEG), -1))
        pairs = [(turn, a, k) for turn in TURNED_DEG for a in (0.0, 90.0) for k in range(TURNED_CLOUDS)]
        c = np.reshape([(r["n_window"], r["sem_window"]) for r in pool.map(_turned_cloud, [(lights[0], (a, (a + turn) % 180.0), k) for turn, a, k in pairs], chunksize=1)], (len(TURNED_DEG), -1, 2))
    turned = [dict(between_deg=turn, n_window=float(v[:, 0].mean()), sem_window=float(np.hypot.reduce(v[:, 1]) / len(v)), clouds=v[:, 0].tolist()) for turn, v in zip(TURNED_DEG, c)]
    for r in turned:
        print("clouds at 10 dB and %.1f G, ellipses at %g degrees: %.4f +- %.4f" % (lights[0][5], r["between_deg"], r["n_window"], r["sem_window"]), flush=True)
    directions = [dict(field_G=y[5], extinction_dB=dB, without_coupled=bool(off), between_deg=list(BETWEEN_DEG), estimate=v.mean(axis=1).tolist(), each=v.tolist()) for (y, dB, off), v in zip(cases, n)]
    for q in directions:
        print("%4.1f G, %g dB%s: %s for ellipses at %s degrees" % (q["field_G"], q["extinction_dB"], ", without the two parts" if q["without_coupled"] else "", " ".join("%.4f" % v for v in q["estimate"]), " ".join("%g" % v for v in BETWEEN_DEG)), flush=True)
    O.save(RESULTS, "transitions.json", dict(extinction_dB=10.0, rows=rows, directions=directions, turned=turned))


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


def _of_clouds(c, name, dB, y, estimate):
    """the row of the settings y from the clouds c of each phase of the ellipse. The two phases of one number hold the same atoms and are one sample"""
    n, every = [np.array([v["n_window"] for v in part]) for part in c], [v for part in c for v in part]
    return dict(name=name, extinction_dB=dB, y=y, estimate=estimate, n_window=float(np.mean([v.mean() for v in n])), phases=[float(v.mean()) for v in n],
                sem_window=float(F.alike([([(0, 0, 1 / len(c))] * len(c), c)]) * np.mean(n) / np.sqrt(len(n[0]))), clouds=len(every),
                **{k: float(np.mean([v[k] for v in every])) for k in ("lost_10ms", "P0", "photons", "home")}, times_us=every[0]["times_us"], n_t=np.mean([v["n_t"] for v in every], axis=0).tolist())


def _equal_clouds(pool, keys, name, found, first=0, count=EQUAL_CLOUDS):
    """the row of results/equal.json for the settings found at each ratio, from the clouds of both phases of the ellipse. keys names the stored parts, and every stage follows the same atoms with the same random numbers"""
    said, rows, jobs = lambda db: "pure" if db is None else "%g" % db, {}, _equal_jobs(keys, name, found, first, count)
    got = pool.map(_equal_cloud, jobs, chunksize=1)
    for db, q in found.items():
        rows[name, db] = _of_clouds([[g for g, j in zip(got, jobs) if j[4] == db and j[5] == phase] for phase in ((0,) if db is None else (0, 1))], name, db, q["y"], q["n"])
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
    names, path = [n for n in OPT.NAMES if names is None or n in names], os.path.join(RESULTS, "occupied.json")
    alone = {q["name"]: q for q in O.load(RESULTS, "equal.json")["rows"] if q["extinction_dB"] is None} if names else {}
    order = list(OPT.NAMES)

    def store(rows):
        with open(os.path.join(UNITS, "occupied.lock"), "w") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            before = {(q["name"], q["partners"]): q for q in O.load(RESULTS, "occupied.json")["rows"]} if os.path.exists(path) else {}
            every = {**before, **rows}
            O.save(RESULTS, "occupied.json", dict(rows=[every[k] for k in sorted(every, key=lambda k: (order.index(k[0]), k[1]))]))
    with Pool(WORKERS) as pool:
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


WAVES = [(n, dB) for dB in (None, 20.0, 10.0) for n in ("D2 clock, EOM", "D2 stretched, EOM", "D2 clock, AOMs", "D2 stretched, AOMs", "D1 clock, EOM", "D1 stretched, EOM")]          # of the stage waves: every configuration in pure light and at two extinction ratios
MINIMA = WAVES + [(name, dB) for dB in (None, 20.0, 10.0) for name in ("D1 clock, laser", "D1 clock, AOMs", "D1 stretched, AOMs")]          # of the stage minima
WAVES_HIGH = [("D2 clock, EOM, 25 G", dB) for dB in (None, 20.0, 10.0)] + [("D2 clock, EOM, 25 G, a quarter returned", dB) for dB in (20.0, 10.0)]          # and SCANNED at the settings of the stage high_field
said_wave = lambda name, dB: name if dB is None else "%s, %g dB" % (name, dB)
FEWER = 150                                                        # the atoms of every configuration but the first two, whose clouds the study quotes most. The ratios of all of them are averaged


def _returning(R):
    """a process whose light returns the fraction R"""
    from core import optima as OPT
    OPT.R = float(np.log10(R))


def waves(only=None):
    """the clouds of the configurations with the whole motion of every atom as a wave function, beside the classical orbits across the core that all the clouds of the study take. waves:D2_stretched,_EOM_10 takes one of them"""
    from core import waves_and_orbits as WO
    found = {(r["name"], r["extinction_dB"]): r["y"] for r in O.load(RESULTS, "equal.json")["rows"]}
    light = {0.5: WAVES_HIGH[0][0], 0.25: WAVES_HIGH[-1][0]}       # the name of SCANNED at 25 G for each returned fraction
    found.update({(light[r["R"]], r["extinction_dB"]): r["y"] for r in O.load(RESULTS, "high_field.json")["rows"] if r["tag"] == "held"})
    mine = [q for q in WAVES + WAVES_HIGH if only is None or only[0].replace("_", " ") in ("%s %g" % (q[0], q[1] or 0.0), q[0])]
    with Pool(WORKERS) as pool:
        out = WO.compare(pool, UNITS, {said_wave(*q): (q[0], found[q], q[1], WO.ATOMS if q in WAVES[:2] else FEWER) for q in mine if q in WAVES})
    for R, name in light.items():
        with Pool(WORKERS, initializer=_returning, initargs=(R,)) as pool:
            high = WO.compare(pool, os.path.join(UNITS, "25G_R%g" % R), {said_wave(*q): (SCANNED, found[q], q[1], FEWER) for q in mine if q in WAVES_HIGH and q[0] == name})
        out.update({k: dict(r, name=name) for k, r in high.items()})
    path = os.path.join(RESULTS, "waves.json")
    before = O.load(RESULTS, "waves.json") if os.path.exists(path) else {}
    before = before["configurations"] if before.get("times_us") == list(WO.TIMES_US) else {}
    O.save(RESULTS, "waves.json", dict(times_us=list(WO.TIMES_US), configurations={said_wave(*q): out.get(said_wave(*q), before.get(said_wave(*q))) for q in WAVES + WAVES_HIGH if said_wave(*q) in out or said_wave(*q) in before}))


def waves_more():
    """the same for the further settings that results/waves_more.json holds, among them the clock pair with a quarter of the light returned: every row again from its settings, its returned fraction and its isotope"""
    from core import waves_and_orbits as WO
    q = O.load(RESULTS, "waves_more.json")
    for R in sorted({r["R"] for r in q["configurations"].values()}):
        mine = {k: r for k, r in q["configurations"].items() if r["R"] == R and r["isotope"] == config.ISOTOPE}          # those of 85Rb take ISOTOPE = 85 in config.py
        with Pool(WORKERS, initializer=_returning, initargs=(R,)) as pool:
            for key, r in mine.items():                            # one by one, since the settings of a configuration name its parts
                new = WO.compare(pool, os.path.join(UNITS, "more_" + key.replace(", ", "_").replace(" ", "_")), {key: (r["name"], r["y"], r["extinction_dB"], r["atoms"])})[key]
                q["configurations"][key] = dict(new, name=r["name"], extinction_dB=r["extinction_dB"], R=R, isotope=r["isotope"])
    O.save(RESULTS, "waves_more.json", q)


def minima(only=None):
    """whether the settings of results/equal.json lie at the lowest minimum: every configuration of MINIMA searched again from random settings, and those of core.optima.OTHER_PUMPS also from other fields and pumps (core.optima.other_minima). The row holds the
    estimate at its settings and those at the ends of the searches. An end that lies lower is a further start of the stage across. minima:D2_stretched,_EOM_10 takes one of them"""
    from core import optima as OPT
    rows = {(r["name"], r["extinction_dB"]): r["y"] for r in O.load(RESULTS, "equal.json")["rows"]}
    path = os.path.join(RESULTS, "minima.json")
    out = {(r["name"], r["extinction_dB"]): r for r in O.load(RESULTS, "minima.json")["rows"]} if os.path.exists(path) else {}
    with Pool(WORKERS) as pool:
        for name, dB in [q for q in MINIMA if only is None or only[0].replace("_", " ") in ("%s %g" % (q[0], q[1] or 0.0), q[0])]:
            row = dict(name=name, extinction_dB=dB)
            for how in ("pumps", "random")[name not in OPT.OTHER_PUMPS:]:
                key = "minima_%s_%s_%s" % (name.replace(", ", "_").replace(" ", "_"), "pure" if dB is None else "%g" % dB, how)
                q = keep.unit(UNITS, key, [rows[name, dB], dB, how], lambda: OPT.other_minima(name, rows[name, dB], pool, dB, how))
                row.update({"estimate": q["known"], how: sorted(e["n"] for e in q["found"]), "looked_" + how: q["looked"]})
            out[name, dB] = row
            print("%s: %.5f, from other pumps %s, from random settings %s" % (said_wave(name, dB), row["estimate"], np.round(row.get("pumps", []), 5).tolist(), np.round(row["random"], 5).tolist()), flush=True)
            O.save(RESULTS, "minima.json", dict(rows=[out[q] for q in MINIMA if q in out]))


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
    """the estimate of every configuration at its settings for pure light with an error of the field, over that in the right field"""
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


HOT = [(n, dB) for dB in (None, 10.0) for n in ("D2 clock, EOM", "D2 stretched, EOM", "D2 clock, AOMs", "D2 stretched, AOMs")] + [("D1 clock, EOM", None), ("D1 stretched, EOM", None)]          # of the stage hot, with the group HOT_LOWER
HOT_MORE = [(WAVES_HIGH[0][0], dB) for dB in (None, 20.0, 10.0)] + [(n, None) for n in ("D1 clock, laser", "D1 clock, AOMs", "D1 stretched, AOMs", "D1 clock, toned", "D1 stretched, toned")]          # toned: with the tone that shifts the two sublevels (chapters 33 and 34)
HOT_PULSES = ("87 end, far", "87 m = 0, far", "87 end, near", "87 m = 0, near")          # the Raman pulses of chapters 36 and 41, with the names of core.overview.both_methods: on |1,-1> or on |1,0>, with a further laser or with the cooling laser through AOMs
HOT_KEPT, HOT_LOWER, HOT_PARTS = (16, 24), (8, 12), ((12, 16), (16, 24))          # the axial levels that a site keeps, a group of starting levels that no further level should change, and the groups that they do


def hot_rows():
    """{(name, extinction ratio)}: the row of the results with the settings of each configuration of the stage hot and its cloud"""
    there = lambda chapter, file: O.load(os.path.join(places.folder(os.path.dirname(ROOT), chapter), "results"), file)
    out = {(r["name"], r["extinction_dB"]): r for r in O.load(RESULTS, "equal.json")["rows"] if (r["name"], r["extinction_dB"]) in HOT + HOT_MORE}
    out.update({(HOT_MORE[0][0], r["extinction_dB"]): r for r in O.load(RESULTS, "high_field.json")["rows"] if r["tag"] == "held" and r["R"] == 0.5 and (HOT_MORE[0][0], r["extinction_dB"]) in HOT_MORE})
    plain = lambda rows: next(r for r in rows if r["extinction_dB"] is None and not r["partners"] and not r["scatter_mG"] and r.get("start", "default") == "default")
    for name, row in (("D1 clock, toned", plain(there("34_cooling_channels", "toned.json")["87"]["rows"])), ("D1 stretched, toned", plain(there("33_aom_light", "vapors.json")["87"]["D1 stretched"]["rows"]))):
        out[name, None] = dict(row, y=row["x"])
    pure = lambda rows, **more: next(r for r in rows if r["extinction_dB"] is None and all(r[k] == v for k, v in more.items()))
    near = there("41_sequences", "near.json")["rows"]
    for name, row in zip(HOT_PULSES, (pure(there("36_raman_cooling", "pairs.json")["87"]["end"], start="default", scatter_mG=0.0), pure(there("41_sequences", "second_laser.json")["rows"]), pure(near, scheme="end", below_GHz=3.417), pure(near, scheme="m = 0", below_GHz=3.417))):
        out[name, None] = dict(row, y=row["x"])
    return out


def _hot(job):
    from core import optima as OPT
    name, y, dB, kept, low, high, k = job
    key = "hot_%s_%s_%d_%d_%d" % (name.replace(", ", "_").replace(" ", "_"), "pure" if dB is None else "%g" % dB, kept, low, k)
    if name not in HOT_PULSES:
        return OPT.drawn(UNITS, key, SCANNED if name == HOT_MORE[0][0] else name, y, k, low, high, kept, dB, k % 2 if dB is not None else 0)

    def compute():
        from core import one_laser as ONE, raman_cooling as RC, raman_schemes as RS
        scheme, light = name[3:].split(", ")
        atoms, share = OPT.between("default", kept, low, high, 1100, k)
        if light == "near":
            pumps, pulse, photons, _, _ = ONE._near((scheme, y, None, 1, 3.417))
            beside = dict(scattered=photons)
        elif scheme == "end":
            pumps, pulse = RS.light(scheme, y, F.Condition("default")), RS.pulse(scheme, y, F.Condition("default"), 0.0)
            beside = RS.beams(pulse)
        else:
            pulse, beside = ONE._pulsed(y, None, ONE.far(0))
            pumps = ONE.pumping(y)
        core = RC.Core(RS.FIELD_G, pumps, (pulse,), *RS.SCHEMES[scheme]["pair"], levels=kept, **beside)
        s = RC.evaluate(core, [("pulse", 0), ("pump", y[3])], 1100, "", "default", seed=300 + k, cld=atoms)
        return dict(share=share, trapped=1 - s["lost_10ms"], n=s["n_window"], sem=s["sem_window"], radius_um=float(np.median(np.hypot(*atoms.pos.T))))
    return keep.unit(UNITS, key, [name, [float(q) for q in y], k, low, high, kept, 1100], compute)


def hot():
    """what the axial levels above those that the clouds keep add to <n>. Atoms that start in the levels 12 to 15 and 16 to 23 are drawn as groups of their own, in sites that keep 24 levels, and the first group also in sites that keep 16
    as those of the clouds. The levels 8 to 11 test that lower levels feel no difference"""
    found = hot_rows()
    cases = HOT + HOT_MORE + [(name, None) for name in HOT_PULSES]
    groups = lambda case, kept: [g for g in ((HOT_LOWER,) if case in HOT else ()) + HOT_PARTS if g[1] <= kept]
    jobs = [(name, found[name, dB]["y"], dB, kept, low, high, k) for name, dB in cases for kept in HOT_KEPT for low, high in groups((name, dB), kept) for k in range(2)]
    with Pool(WORKERS) as pool:
        got, rows = pool.map(_hot, jobs, chunksize=1), []
    from core import optima as OPT
    below = {kept: float(OPT.starts("default", kept)[2][:, :HOT_PARTS[0][0]].sum()) for kept in HOT_KEPT}          # the share of the atoms that start below the groups
    for name, dB in cases:
        row, parts = found[name, dB], []
        for kept in HOT_KEPT:
            for low, high in groups((name, dB), kept):
                c = [g for g, j in zip(got, jobs) if (j[0], j[2], j[3], j[4]) == (name, dB, kept, low)]
                adds, error = (np.array([g["share"] * g["trapped"] * g[key] / (1 - row["lost_10ms"]) for g in c]) for key in ("n", "sem"))          # its part of <n>
                parts.append(dict(kept=kept, low=low, high=high, share=c[0]["share"], trapped=float(np.mean([g["trapped"] for g in c])), n=float(np.mean([g["n"] for g in c])), radius_um=float(np.mean([g["radius_um"] for g in c])),
                                  adds=float(adds.mean()), sem=float(np.sqrt(np.sum(error ** 2)) / len(c))))
        change = lambda which: (float(sum(q["adds"] * (1 if q["kept"] == HOT_KEPT[1] else -1) for q in which)), float(np.sqrt(sum(q["sem"] ** 2 for q in which))))
        _, sem = change([q for q in parts if (q["low"], q["high"]) in HOT_PARTS])
        group = {(q["kept"], q["low"]): np.array([1.0, q["n"]]) * q["share"] * q["trapped"] for q in parts}          # the atoms of a group that stay trapped, and their quanta
        cold = (np.array([1.0, row["n_window"]]) * (1 - row["lost_10ms"]) - group[HOT_KEPT[0], HOT_PARTS[0][0]]) * below[HOT_KEPT[1]] / below[HOT_KEPT[0]]          # those that start below the groups, with their share in sites of 24 levels
        kept, quanta = cold + sum(group[HOT_KEPT[1], low] for low, _ in HOT_PARTS)
        adds = float(quanta / kept - row["n_window"])
        rows.append(dict(name=name, extinction_dB=dB, n_window=row["n_window"], sem_window=row["sem_window"], parts=parts, adds=adds, sem=sem, **(dict(zip(("lower", "lower_sem"), change([q for q in parts if (q["low"], q["high"]) == HOT_LOWER]))) if (name, dB) in HOT else {})))
        print("%-22s %-5s %.5f +- %.5f, the further levels add %.5f +- %.5f" % (name, dB, row["n_window"], row["sem_window"], adds, sem), flush=True)
    O.save(RESULTS, "hot.json", dict(atoms=2200, rows=rows))


def headline():
    """the clock pair with one EOM at an extinction ratio of 20 dB, with every setting optimized for it, for the map of the chapters"""
    q = next(r for r in O.load(RESULTS, "equal.json")["rows"] if (r["name"], r["extinction_dB"]) == ("D2 clock, EOM", 20.0))
    O.save(RESULTS, "headline.json", dict(n_window=q["n_window"], sem=q["sem_window"], P0_10ms=q["P0"], label="%s at 20 dB", start="default", what="D2 line, clock pair with one EOM, every setting optimized at an extinction ratio of 20 dB"))


HIGHER = dict(count=12, pairs=(1, 3, 8, 14, 20))                  # of the stage hot_light: the pairs of levels with which the estimate holds the atoms of the highest axial levels
HOT_LIGHT = [(name, dB) for name, ratios in (("D1 stretched, EOM", (None, 20.0, 10.0)), ("D1 clock, laser", (None, 20.0, 10.0)), (WAVES_HIGH[0][0], (None,))) for dB in ratios]          # the lights that hardly cool these atoms
HOT_GROUPS = ((0, 12, 4), (12, 16, 2), (16, 24, 2))                # core.optima.WHOLE


def _higher():
    from core import optima as OPT
    OPT.FINE = HIGHER


def _grouped(job):
    from core import optima as OPT
    key, name, y, k, low, high, dB = job
    return OPT.drawn(UNITS, "%s_%d_%d" % (key, low, k), name, y, 40 + k, low, high, HOT_KEPT[1], dB, k % 2 if dB is not None else 0)


def whole(pool, lights):
    """{key: (<n> from 7 to 10 ms of a cloud with every axial level, its standard error, the atoms lost)} for lights {key: (name, y, extinction ratio)}: the groups HOT_GROUPS with the weights of the thermal cloud"""
    from core import optima as OPT
    jobs = [(key, name, y, k, low, high, dB) for key, (name, y, dB) in lights.items() for low, high, many in HOT_GROUPS for k in range(many)]
    got = pool.map(_grouped, jobs, chunksize=1)
    return {key: OPT.of_groups([[g for g, j in zip(got, jobs) if (j[0], j[4]) == (key, low)] for low, _, _ in HOT_GROUPS]) for key in lights}


def hot_light():
    """the lights that hardly cool the atoms of the highest axial levels, searched again with an estimate that holds these atoms, from their own settings and from those of the other extinction ratios. Clouds with every level decide
    between the light before and the light found"""
    from core import optima as OPT
    before = {(r["name"], r["extinction_dB"]): r["y"] for r in O.load(RESULTS, "equal.json")["rows"]}
    before.update({(HOT_MORE[0][0], r["extinction_dB"]): r["y"] for r in O.load(RESULTS, "high_field.json")["rows"] if r["tag"] == "held" and r["R"] == 0.5})
    found, tag = {}, lambda name, dB: "%s_%s" % (name.replace(", ", "_").replace(" ", "_"), "pure" if dB is None else "%g" % dB)
    _higher()
    with Pool(WORKERS, initializer=_higher) as pool:
        for turn in range(2):
            for name, dB in HOT_LIGHT:
                own = SCANNED if name == HOT_MORE[0][0] else name
                starts = [found.get((name, dB), dict(y=before[name, dB]))["y"]] + [found.get((name, v), dict(y=before[name, v]))["y"] for v in (None, 20.0, 10.0) if v != dB] + ([] if turn or own == SCANNED else OPT.KNOWN[name])
                q = keep.unit(UNITS, "hot_light_%s_%d" % (tag(name, dB), turn), [starts, dB, sorted(HIGHER.items())], lambda: OPT.search(own, starts, pool, dB, best=2))
                if (name, dB) not in found or q["n"] < found[name, dB]["n"]:
                    found[name, dB] = dict(q, first=q["starts"][0] if (name, dB) not in found else found[name, dB]["first"])
                print("%s, %s dB, turn %d: %.4f from" % (name, dB, turn, q["n"]), [None if v is None else round(v, 4) for v in q["starts"]], np.round(q["y"], 3).tolist(), flush=True)
        known, own = {(r["name"], r["extinction_dB"]): r for r in O.load(RESULTS, "hot.json")["rows"]}, lambda c: SCANNED if c[0] == HOT_MORE[0][0] else c[0]
        got, rows = whole(pool, {**{"hot_after_" + tag(*c): (own(c), found[c]["y"], c[1]) for c in HOT_LIGHT}, **{"hot_before_" + tag(*c): (own(c), before[c], c[1]) for c in HOT_LIGHT if c not in known}}), []
    for c in HOT_LIGHT:
        a = (known[c]["n_window"] + known[c]["adds"], float(np.hypot(known[c]["sem_window"], known[c]["sem"]))) if c in known else got["hot_before_" + tag(*c)]
        b = got["hot_after_" + tag(*c)]
        rows.append(dict(name=c[0], extinction_dB=c[1], before=dict(n=a[0], sem=a[1], y=before[c], estimate=found[c]["first"]), after=dict(zip(("n", "sem", "lost"), b), y=found[c]["y"], estimate=found[c]["n"])))
        print("%-22s %-5s with every level %.4f +- %.4f in the light before, %.4f +- %.4f in the light found" % (*c, *a[:2], *b[:2]), flush=True)
    O.save(RESULTS, "hot_light.json", dict(atoms=1100 * sum(m for *_, m in HOT_GROUPS), kept=HOT_KEPT[1], rows=rows))


ELSEWHERE = (dict(ISOTOPE=85), dict(LATTICE_CIRCULAR=-1.0))         # what config.py holds in the processes of the stage hot_elsewhere


def hot_here():
    """the clouds with every axial level in the lattice and for the isotope of this process, as one line of JSON"""
    there = lambda chapter, file: O.load(os.path.join(ROOT, chapter, "results"), file)
    if config.ISOTOPE == 85:
        pure = next(r for r in there("33_aom_light", "vapors.json")["85"]["D1 stretched"]["rows"] if r["extinction_dB"] is None and not r["partners"] and not r.get("scatter_mG"))
        cases = {"85 D2 stretched": ("D2 stretched, AOMs", there("24_tolerances", "single.json")["clouds"]["85 D2 stretched, AOMs"]["ideal"]), "85 D1 stretched": ("D1 stretched, toned", dict(pure, y=pure["x"]))}
    else:
        circled = there("39_circular_lattice", "stretched.json")["circular"]["%g" % config.LATTICE_CIRCULAR]
        cases = {key: (name, next(r for r in circled[name]["rows"] if r["extinction_dB"] is None and not r["partners"])) for key, name in (("circular D1 stretched", "D1 stretched, EOM"), ("circular D1 stretched AOMs", "D1 stretched, AOMs"))}
    with Pool(WORKERS) as pool:
        got = whole(pool, {"hot_" + key.replace(" ", "_"): (name, r["y"], None) for key, (name, r) in cases.items()})
    print(json.dumps([dict(case=key, name=name, extinction_dB=None, y=r["y"], n_window=r["n_window"], sem_window=r["sem_window"], **dict(zip(("n", "sem", "lost"), got["hot_" + key.replace(" ", "_")]))) for key, (name, r) in cases.items()]))


def hot_elsewhere():
    rows = []
    for changed in ELSEWHERE:
        r = subprocess.run([sys.executable, os.path.abspath(__file__), "hot_here"], stdout=subprocess.PIPE, text=True, cwd=HERE, env=dict(os.environ, RUN_CONFIG=json.dumps(changed)))
        if r.returncode:
            raise RuntimeError("hot_here failed with %s" % changed)
        rows += json.loads(r.stdout.strip().splitlines()[-1])
    for r in rows:
        print("%-22s %.4f +- %.4f, with every level %.4f +- %.4f" % (r["case"], r["n_window"], r["sem_window"], r["n"], r["sem"]), flush=True)
    O.save(RESULTS, "hot_elsewhere.json", dict(atoms=1100 * sum(m for *_, m in HOT_GROUPS), kept=HOT_KEPT[1], rows=rows))


STAGES = dict(headline=headline, hot=hot, hot_light=hot_light, hot_elsewhere=hot_elsewhere, equal=equal, families=families, moved=moved, elsewhere=elsewhere, gathered=gathered, across=across, fresh=fresh, component=component, occupied=occupied, minima=minima, high_field=high_field, transitions=transitions, waves=waves, waves_more=waves_more, errors=errors, axis=axis, beams=beams, further=further, followed=followed, pump=pump, field=field, plain=plain, search=search, final=final)

if __name__ == "__main__":
    if sys.argv[1:] in (["-h"], ["--help"]):
        sys.exit(print(__doc__))
    os.makedirs(RESULTS, exist_ok=True)
    if sys.argv[1:] == ["hot_here"]:
        hot_here()
        sys.exit()
    for name in sys.argv[1:] or list(STAGES):
        print(name, flush=True)
        if ":" in name:                                   # one line of a stage: pump:D1
            name, arg = name.split(":")
            STAGES[name]((arg.replace("_", " "),))
        else:
            STAGES[name]()
