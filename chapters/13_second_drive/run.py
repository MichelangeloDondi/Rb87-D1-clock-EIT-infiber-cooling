"""The computations of chapter 13. Each stage writes files in results/, which plots.py and checks.py read:

    python run.py check         results/check.json      <n> after 10 ms of the moving cloud with the second tone on the EOM at the settings of the
                                                        pump laser of chapter 12 at the clock field, and with its detuning and power moved
    python run.py final         results/final.json      the cloud without the pump, with the pump laser and with the second tone, on both lines, on
                                                        the atoms of the final clouds of chapter 12
    python run.py field         results/field.json      the cloud with the second tone while the field along the fiber differs from its value and every tone
                                                        is held
    python run.py tilt          results/tilt.json       one atom on the axis at the same settings with a field across the fiber, every tone held
    python run.py map           results/map.json        the cloud of the D2 line with the second tone at 108 settings of the control and the probe, far beyond the steps of
                                                        the search of chapter 12
    python run.py paths         results/paths.json      the paths of a photon through the excited hyperfine levels: their weights, the leak that the probe drives out of the clock
                                                        pair, and one atom at rest, compared with core.product_states
    python run.py interference  results/interference.json    five clouds with the paths added as rates and as amplitudes, the same atoms at the same settings
    python run.py around        results/around.json     a round of a search around the settings of the design with the amplitudes added

The cloud is that of core.ensemble and the pump that of core.pumping: the second radio-frequency tone gives the pump as the forward line (0, +1)
of the electro-optic modulator, and every other line of the two tones above core.optics.FLOOR is kept. The pump then drives the line that
cools. RUN_WORKERS sets the number of processes (default 10).
"""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
from multiprocessing import Pool
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
from core import clouds as CL, ensemble as EN, interference as IF, keep, manifold as MF, optimize as O, parameters as par, pumping as PU          # noqa: E402

ROOT = os.path.dirname(HERE)
RESULTS = os.path.join(HERE, "results")
UNITS = os.path.join(HERE, "units")
CHAPTER12 = os.path.join(ROOT, "12_pump_laser", "results")
WORKERS = int(os.environ.get("RUN_WORKERS", "10"))
CAMPAIGN, CAMPAIGN12 = "chapter 13", "chapter 12 final"                 # the atoms of the check, and those of the final clouds of chapter 12
LINES = ("D1", "D2")
CHECK_COUNT, FINAL_COUNT = 2200, {"D1": 20000, "D2": 4400}      # the counts of the final clouds, on the atoms of chapter 12
MOVES = (("at the settings of the laser", 0.0, 0.0), ("detuning − 6 MHz", -6.0, 0.0), ("detuning + 6 MHz", 6.0, 0.0),
         ("power × 1/3", 0.0, -0.2386), ("power × 3", 0.0, 0.2386))
ERRORS_G, FIELD_COUNT = (-1.0, -0.3, 0.3, 1.0), {"D1": 4400, "D2": 2200}         # of the field along the fiber at the clock field
ACROSS_G, AXIS_LEVELS = (0.0, 0.05, 0.1, 0.2), 12                                # the fields across the fiber, and the axial levels of the atom on the axis
MAP_COUNT, CAMPAIGN_MAP = 600, "d2 design map"                                   # settings_map(): the probe ratios, the two-photon detunings, and for each detuning of the control
MAP_RATIO, MAP_DELTA_KHZ = (0.06, 0.086, 0.12), (-40.0, 0.0, 40.0)               # the offsets of the narrow resonance. The best offset falls as the detuning grows
MAP_EPSILON_KHZ = {35.0: (0.0, 25.0, 60.0, 100.0), 52.0: (0.0, 25.0, 60.0, 100.0), 80.0: (-75.0, -50.0, -25.0, 0.0)}


def short(s):
    return {k: v for k, v in s.items() if k != "joint"}


def laser_settings(line):
    """the nine coordinates of chapter 12 at the clock field for a pump on the cooling line: the end of its search, with the detuning and the power of the pump at the
    best point of its map for that line when the pump of the search drives the other one"""
    q = O.load(CHAPTER12, "search.json")["ends"]["%s, clock field" % line]
    x = np.array(q["x"], float)
    if q["pump"] == line:
        return x
    rows = O.load(CHAPTER12, "map.json")["maps"]["%s, clock field, pump on %s" % (line, line)]
    x[7:] = min((r for r in rows if r["rate_per_s"] > 0), key=lambda r: r["n_window"])["x"][7:]
    return x


def check(lines=LINES):
    """the second tone around the settings of the laser (MOVES), on the given lines"""
    out = {}
    with Pool(WORKERS) as pool:
        for line in lines:
            p, x = PU.PumpProblem(line, "eom"), laser_settings(line)
            points = [x + np.array([0.0] * 7 + [d, b]) for _, d, b in MOVES]
            out[line] = keep.unit(UNITS, "check_%s" % line, [[y.tolist() for y in points], CHECK_COUNT], lambda: [
                dict(name=n, x=y.tolist(), **short(s)) for (n, _, _), y, s in zip(MOVES, points, EN.evaluate(p, points, CHECK_COUNT, CAMPAIGN, pool))])
    O.save(RESULTS, "check.json", dict(count=CHECK_COUNT, lines=out))


def best(line):
    """the nine coordinates of the second tone at the lowest point of check()"""
    return np.array(min(O.load(RESULTS, "check.json")["lines"][line], key=lambda r: r["n_window"])["x"], float)


def numerics(line):
    return EN.FAST_TENSOR if EN.TENSOR[line] == "full" else EN.FAST


def over(cld, b, a, mean_a, ratio):
    """the standard error of the ratio of the mean of b to that of a over the same trajectories, from the pairs, to first order"""
    return cld.contrast(b, ratio * a)["difference_sem"] / mean_a


def final(lines=LINES):
    """three clouds on each line, FINAL_COUNT trajectories each on the atoms and the random numbers of chapter 12: its cloud without the pump at the optimum of the line, the pump
    laser on the cooling line at the clock field, and the second tone there at the best point of the check. The ratios to the first cloud, and that of the second tone to the
    laser, hold the errors of the pairs of trajectories"""
    out = {}
    before = O.load(CHAPTER12, "final.json")["lines"]
    with Pool(WORKERS) as pool:
        for line in lines:
            off = np.array(next(r for r in before[line]["rows"] if r["start"] == "|1,-1>")["x"], float)
            laser, eom = PU.PumpProblem(line, "laser", line), PU.PumpProblem(line, "eom")
            clouds = (("without the pump", laser, off), ("pump laser", laser, laser_settings(line)), ("second tone on the EOM", eom, best(line)))

            def compute():
                res = EN.evaluate(None, [(p, x) for _, p, x in clouds], FINAL_COUNT[line], CAMPAIGN12, pool, keep=True)
                cld, k = EN.cloud(FINAL_COUNT[line], CAMPAIGN12, numerics(line)["levels"]), EN.TR.at_10ms(np.array(res[0][0]["times_us"]))
                n, rows = [a["n"][k] for _, a in res], []
                for (name, _, x), (s, _), m in zip(clouds, res, n):
                    c, q = cld.contrast(m, n[0]), s["n_10ms"] / res[0][0]["n_10ms"]
                    rows.append(dict(s, name=name, x=x.tolist(), difference=c["difference"], difference_sem=c["difference_sem"],
                                     ratio=q, ratio_sem=over(cld, m, n[0], res[0][0]["n_10ms"], q)))
                q = rows[2]["n_10ms"] / rows[1]["n_10ms"]
                rows[2].update(over_laser=q, over_laser_sem=over(cld, n[2], n[1], rows[1]["n_10ms"], q))
                return rows
            rows = keep.unit(UNITS, "final_%s" % line, [[x.tolist() for _, _, x in clouds], FINAL_COUNT[line]], compute)
            x = clouds[2][2]
            out[line] = dict(rows=rows, modulators=eom.settings(x).modulators(eom.model_at(x[6])))
    O.save(RESULTS, "final.json", dict(count=FINAL_COUNT, lines=out))
    headline(out)


def headline(lines):
    """the row of the README: the design of this chapter, on the D2 line with the second tone"""
    q = next(r for r in lines["D2"]["rows"] if r["name"] == "second tone on the EOM")
    O.save(RESULTS, "headline.json", dict(n_10ms=q["n_10ms"], sem=q["sem"], P0_10ms=q["P0"], start="default", what="D2 line, second tone on the EOM, clock field"))


def field(lines=LINES):
    """the cloud with the second tone while the field along the fiber differs from its value by each of ERRORS_G and every tone keeps its frequency and power: FIELD_COUNT
    trajectories each, on the same atoms with the same random numbers, and the paired change of the mean <n> between 7 and 10 ms"""
    out = {}
    with Pool(WORKERS) as pool:
        for line in lines:
            x, errors = best(line), (0.0,) + ERRORS_G

            def compute():
                res = EN.evaluate(None, [(PU.PumpProblem(line, "eom", field_error_G=e), x) for e in errors], FIELD_COUNT[line], CAMPAIGN + " field", pool, keep=True)
                cld, rows = EN.cloud(FIELD_COUNT[line], CAMPAIGN + " field", numerics(line)["levels"]), []
                for e, (s, arrays) in zip(errors, res):
                    d, sem = EN.paired(cld, arrays, res[0][1], np.array(s["times_us"]), window=True)
                    rows.append(dict(error_G=e, difference=d, difference_sem=sem, **short(s)))
                return rows
            out[line] = keep.unit(UNITS, "field_%s" % line, [x.tolist(), errors, FIELD_COUNT[line]], compute)
    O.save(RESULTS, "field.json", dict(count=FIELD_COUNT, lines=out))


def _tilt(job):
    """<n> after 10 ms of one atom on the axis with the field across_G across the fiber, in the coherent model, while every tone keeps the frequency it has without it"""
    line, x, across_G = job
    p = PU.PumpProblem(line, "eom")
    p.coherent, p._models = True, {}
    s = p.settings(np.array(x))
    tones = s.tones(p.model_at(s.B_G))[0]
    model = p.model_at(s.B_G, across_G)
    L = model.build(tones, 1, 0, AXIS_LEVELS, nodes=4, secular=False)
    return MF.occupation(L, L.evolve_quick(model.start(L, par.STARTS["default"][1]), 1e4, order=8, tol=1e-7))


def tilt(lines=LINES):
    """_tilt at each of ACROSS_G"""
    jobs = [(line, best(line).tolist(), B) for line in lines for B in ACROSS_G]
    with Pool(min(WORKERS, len(jobs))) as pool:
        n = keep.unit(UNITS, "tilt", [jobs, AXIS_LEVELS], lambda: pool.map(_tilt, jobs, chunksize=1))
    O.save(RESULTS, "tilt.json", dict(levels=AXIS_LEVELS, rows=[dict(line=line, across_G=B, n_10ms=v) for (line, _, B), v in zip(jobs, n)]))


# the paths of a photon through the excited hyperfine levels (core.interference) -----------------------------------------------------------------
CLOUDS, PAIR_COUNT, PAIR_CAMPAIGN = ("D2 tone", "D2 stretched", "D1", "D1 laser", "D1 stretched"), 4400, "chapter 29 pair"          # of the stage interference, with the name
                                                                                                   # from which its random numbers derive
SCAN_MHZ = np.geomspace(10.0, 1000.0, 161)                                                         # of the detuning of the probe from F' = 2, for the leak |1,-1> -> |1,+1>
AT_REST, AROUND_COUNT = ("D2 tone", "D2 stretched", "D1 stretched"), 1100


def _rest(name):
    return IF.at_rest(lambda: CL.problem(name), CL.design(name), CL.home(name))


def paths():
    with Pool(min(WORKERS, len(AT_REST))) as pool:
        rest = keep.unit(UNITS, "rest", [CL.design(n).tolist() for n in AT_REST], lambda: pool.map(_rest, AT_REST, chunksize=1))
    O.save(RESULTS, "paths.json", dict(leak={line: IF.leak(line, SCAN_MHZ) for line in LINES}, rest_uK=IF.REST_UK, rest=dict(zip(AT_REST, rest))))


def interference(names=CLOUDS):
    """each cloud of core.clouds with the paths added as rates and as amplitudes (core.interference.pair)"""
    out = {}
    with Pool(WORKERS) as pool:
        for name in names:
            name = name.replace("_", " ")
            q = out[name] = keep.unit(UNITS, "interference_%s" % name.replace(" ", "_"), [CL.design(name).tolist(), PAIR_COUNT], lambda: IF.pair(name, PAIR_COUNT, PAIR_CAMPAIGN, pool))
            print(name, "%.4f as rates, %.4f as amplitudes, difference %+.4f +- %.4f" % (q["rates"]["n_window"], q["amplitudes"]["n_window"], q["difference"], q["difference_sem"]), flush=True)
    before = O.load(RESULTS, "interference.json")["clouds"] if os.path.exists(os.path.join(RESULTS, "interference.json")) else {}
    O.save(RESULTS, "interference.json", dict(count=PAIR_COUNT, clouds={**before, **out}))


def around(name="D2 tone"):
    """one round of a search around the settings of the design with the amplitudes added: the two neighbors of each setting and the joint step, on the same atoms"""
    p, x, steps = CL.problem(name), CL.design(name), np.array(CL.STEPS[CL.kind(name)], float)
    with Pool(WORKERS) as pool:
        q = EN.search_rounds([p], x, steps, CL.SEARCHED[name], AROUND_COUNT, "chapter 29 search", pool, dict(CL.numerics(name), batch=AROUND_COUNT // 2), 1, lambda k, compute: keep.unit(
            UNITS, "around", [x.tolist(), steps.tolist(), AROUND_COUNT], compute), p.accepts, state=CL.home(name))
    O.save(RESULTS, "around.json", dict(count=AROUND_COUNT, searched=list(CL.SEARCHED[name]), x=x.tolist(), round=q["rounds"][0]))


def settings_map():
    """the cloud of the D2 line with the second tone at every combination of the detunings and offsets of MAP_EPSILON_KHZ, MAP_RATIO and MAP_DELTA_KHZ, and at the settings of the final cloud, all
    from the same MAP_COUNT atoms. The repumper of F = 2 keeps its distance from F' = 1, and the pump its power and its detuning"""
    p, x0, rows = PU.PumpProblem("D2", "eom"), best("D2"), []
    with Pool(WORKERS) as pool:
        for D in (None, *MAP_EPSILON_KHZ):
            here = [dict()] if D is None else [dict(Delta_MHz=D, ratio=r, epsilon_kHz=e, delta_kHz=k) for r in MAP_RATIO for e in MAP_EPSILON_KHZ[D] for k in MAP_DELTA_KHZ]
            points = [x0 if D is None else np.concatenate([[np.log10(D), np.log10(q["ratio"]), q["epsilon_kHz"], q["delta_kHz"], x0[4] + 10 ** x0[0] - D], x0[5:]]) for q in here]
            out = keep.unit(UNITS, "map_%s" % ("design" if D is None else "%.0f" % D), [[y.tolist() for y in points], MAP_COUNT], lambda: [
                {k: s[k] for k in ("n_window", "sem_window", "n_10ms", "lost_10ms", "photons", "P0")} for s in EN.evaluate(p, points, MAP_COUNT, CAMPAIGN_MAP, pool)])
            rows += [dict(q, x=y.tolist(), **s) for q, y, s in zip(here, points, out)]
    O.save(RESULTS, "map.json", dict(count=MAP_COUNT, design=rows[0], rows=rows[1:]))


STAGES = dict(check=check, final=final, field=field, tilt=tilt, map=settings_map, paths=paths, interference=interference, around=around)

if __name__ == "__main__":
    if sys.argv[1:] in (["-h"], ["--help"]):
        sys.exit(print(__doc__))
    for name in sys.argv[1:] or list(STAGES):
        print(name, flush=True)
        if ":" in name:                                   # one line of a stage: check:D1
            name, arg = name.split(":")
            STAGES[name]((arg,))
        else:
            STAGES[name]()
