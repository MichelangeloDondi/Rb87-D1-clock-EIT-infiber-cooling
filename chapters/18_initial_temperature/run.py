"""The computations of chapter 18. Each stage writes a file in results/, which plots.py and checks.py read:

    python run.py starts        results/starts.json    five clouds from the three initial temperatures of config.py, at the settings of the design and at settings searched for
                                                        each temperature
    python run.py tones         results/tones.json     the same clouds with a second drive tone on the AOM (core.beat): a coarse map of its amplitude and of its separation, a search
                                                        from the best point with the power of the probe free, the same search with one tone, and the final clouds with one and with two
                                                        tones on the same atoms

    python run.py headline      results/headline.json  the cloud of the hottest start, for the first page

A stage runs for one cloud as starts:D2_tone. The clouds are the design with the second tone on the EOM on the D2 line (chapter 13), the D1 line without a pump (chapter 10) and
with the pump laser at 780 nm (chapter 12), and the stretched pair on both lines (chapter 17). Every part is stored in units/ and read back by a run that was stopped. RUN_WORKERS
sets the number of processes (default 10)."""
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
from core import beat, ensemble as EN, keep, optimize as O, pumping as PU, stretched as ST          # noqa: E402

RESULTS, UNITS = os.path.join(HERE, "results"), os.path.join(HERE, "units")
WORKERS = int(os.environ.get("RUN_WORKERS", "10"))
CAMPAIGN = "chapter 18"
CLOUDS = ("D2 tone", "D1", "D1 laser", "D1 stretched", "D2 stretched")
STARTS = ("colder", "default", "hotter")                           # 100/15, 200/30 and 400/60 uK (radial/axial)
LINE_D2 = ((1, -1), (0, 0), -15.0, 0.4)                            # the weak line of the second drive of the EOM in the stretched cloud of the D2 line (run.PUMP of chapter 17)
SEARCH_COUNT, FINAL_COUNT, ROUNDS = 1100, {"D1": 4400, "D2": 2200}, 2
STEPS = {"clock": (0.08, 0.1, 20.0, 15.0, 25.0, 0.0, 0.2, 5.0, 0.25), "stretched": (0.08, 0.1, 20.0, 15.0, 12.0, 0.0, 10.0, 3.0)}      # of a round, those of chapters 14 and 17
SEARCHED = {"D2 tone": (0, 1, 2, 3, 8), "D1": (0, 1, 2, 3, 6), "D1 laser": (0, 1, 2, 3, 8), "D1 stretched": (0, 1, 2, 3, 6, 7), "D2 stretched": (0, 1, 2, 3, 6, 7)}
XI_STEP, XI_MAP, PERIODS = 0.08, (0.12, 0.25), (4, 6, 8)           # the second drive tone: its step in a search, and the map of its amplitude and of the beat in time steps of
SIDES = (1, -1)                                                    # 2 us, 125, 83 and 62 kHz, with the further lines below the first or above it
TONES_FINAL = {("D1", "hotter"): 17600, ("D2 stretched", "default"): 8800}                            # atoms of the final pair of a cloud that a second tone may help
TONES_COUNT = 600                                                  # atoms of a point of this map and of its search, one job each: most of the time goes into the propagators


line_of = lambda name: name[:2]
home = lambda name: (1, 1) if "stretched" in name else (1, -1)


def problem(name, quick=False):
    """the problem of a cloud, on the D2 line with the whole tensor light shift unless quick asks for the block model"""
    line = line_of(name)
    tensor = "diagonal" if quick and line == "D2" else None
    if "stretched" in name:
        return ST.StretchedProblem("along", line, tensor, coherent=not quick, pump=LINE_D2 if line == "D2" else None)
    if name.endswith("tone"):
        return PU.PumpProblem(line, "eom", tensor=tensor)
    return PU.PumpProblem(line, "laser", pump_line="D2" if line == "D1" else "", tensor=tensor) if name.endswith("laser") else EN.problem(line, tensor)


def design(name):
    """the settings of the cloud in its chapter"""
    read = lambda chapter, file="final.json": O.load(os.path.join(ROOT, chapter, "results"), file)
    if name == "D1":
        return np.array(read("10_trajectories", "optimum.json")["refinement"]["x"], float)[:7]
    if "stretched" in name:
        return np.array(read("17_stretched_pair")["pairs"]["along" if line_of(name) == "D1" else "D2 along"]["x"], float)
    if name.endswith("laser"):
        return np.array(next(r["x"] for r in read("12_pump_laser")["lines"]["D1"]["rows"] if r["name"] == "pump, clock field" and r["start"] == "|1,-1>"), float)
    return np.array(next(r["x"] for r in read("13_second_drive")["lines"][line_of(name)]["rows"] if r["name"].startswith("second tone")), float)


def short(s, name):
    """the numbers of a final cloud, with the share and <n> of its atoms in the home sublevel"""
    own = s["ground"]["%d,%+d" % home(name)]
    return dict({k: s[k] for k in ("n_window", "sem_window", "n_10ms", "sem", "lost_10ms", "P0", "photons", "n_t", "sem_t", "times_us")}, share_home=own["pop"], n_home=own["n"])


def numerics(name, count):
    """the parameters of the final clouds. Twenty axial levels hold all but one percent of the hottest start"""
    return dict(EN.FAST_TENSOR if line_of(name) == "D2" or "stretched" in name else EN.FAST, levels=EN.FAST["levels"], batch=count // 20)


def rounds(p, name, x, steps, searched, label, start, pool, limit=ROUNDS, count=SEARCH_COUNT, batch=SEARCH_COUNT // 2):
    """core.ensemble.search_rounds with its parts in units/"""
    steps = np.array(steps, float)[:len(x)]
    return EN.search_rounds([p], x, steps, searched, count, CAMPAIGN + " search", pool, dict(EN.FAST, batch=batch), limit,
                            lambda k, compute: keep.unit(UNITS, "%s_%s_%s_%d" % (label, name.replace(" ", "_"), start, k), [np.asarray(x).tolist(), steps.tolist()], compute),
                            getattr(p, "accepts", lambda y: True), start=start, state=home(name))


def starts(names=CLOUDS):
    out = {}
    with Pool(WORKERS) as pool:
        for name in names:
            name, rows = name.replace("_", " "), []
            x, kind, count = design(name), "stretched" if "stretched" in name else "clock", FINAL_COUNT[line_of(name)]
            for start in STARTS:
                q = None if start == "default" else rounds(problem(name, True), name, x, STEPS[kind], SEARCHED[name], "search", start, pool)
                points = [x] if q is None else [x, np.array(q["x"])]
                res = keep.unit(UNITS, "final_%s_%s" % (name.replace(" ", "_"), start), [[y.tolist() for y in points], count], lambda: [short(s, name) for s in EN.evaluate(
                    problem(name), points, count, CAMPAIGN + " final", pool, state=home(name), numerics=numerics(name, count), start=start)])
                low = min(range(len(points)), key=lambda i: res[i]["n_window"])            # a search that gains less than the error of the final clouds is not followed
                rows.append(dict(start=start, x=points[low].tolist(), moved=low > 0, rounds=0 if q is None else len(q["rounds"]), held=res[0], searched=res[-1], best=res[low]))
                print(name, start, "held %.4f, searched %.4f, lost %.3f" % (res[0]["n_window"], res[-1]["n_window"], res[-1]["lost_10ms"]), flush=True)
            out[name] = rows
    save("starts.json", out)


def tones(names=CLOUDS):
    """in the block model for every cloud, one tone and two on the same atoms"""
    found, out = O.load(RESULTS, "starts.json")["clouds"], {}
    with Pool(WORKERS) as pool:
        for name in names:
            name, rows = name.replace("_", " "), []
            kind, count = "stretched" if "stretched" in name else "clock", FINAL_COUNT[line_of(name)]
            for start in ("default", "hotter"):
                count = TONES_FINAL.get((name, start), FINAL_COUNT[line_of(name)])
                x, p = np.array(next(r["x"] for r in found[name] if r["start"] == start)), problem(name, True)
                grid = [(n, side, xi) for n in PERIODS for side in SIDES for xi in XI_MAP]
                value = keep.unit(UNITS, "map_%s_%s" % (name.replace(" ", "_"), start), [x.tolist(), grid, TONES_COUNT], lambda: [dict(n_window=s["n_window"], sem_window=s["sem_window"]) for s in EN.evaluate(
                    None, [(p, x)] + [(beat.TwoDrives(p, n, side), np.append(x, xi)) for n, side, xi in grid], TONES_COUNT, CAMPAIGN + " search", pool, state=home(name),
                    numerics=dict(EN.FAST, batch=TONES_COUNT), start=start)])
                n, side, xi = grid[int(np.argmin([v["n_window"] for v in value[1:]]))]
                two = beat.TwoDrives(p, n, side)
                q = rounds(two, name, np.append(x, xi), list(STEPS[kind][:len(x)]) + [XI_STEP], SEARCHED[name] + (len(x),), "tones", start, pool, 1, TONES_COUNT, TONES_COUNT)
                alone = rounds(p, name, x, STEPS[kind], SEARCHED[name], "one", start, pool, 1, TONES_COUNT, TONES_COUNT)      # the same search with one tone, for a fair comparison
                pair = keep.unit(UNITS, "tones_final_%s_%s" % (name.replace(" ", "_"), start), [alone["x"], q["x"], n, side, count],
                                 lambda: _pair(p, np.array(alone["x"]), two, q["x"], count, name, start, pool))
                rows.append(dict(start=start, map=[dict(period=a, side=b, xi=c, separation_kHz=beat.separation_kHz(a, 2.0), **v) for (a, b, c), v in zip(grid, value[1:])], one_in_map=value[0],
                                 period=n, side=side, separation_kHz=beat.separation_kHz(n, 2.0), x=q["x"], xi=q["x"][-1], x_one=alone["x"], **pair))
                print(name, start, "one %.4f, two %.4f at xi = %.2f and %+.0f kHz, difference %+.4f +- %.4f" % (
                    pair["one"]["n_window"], pair["two"]["n_window"], q["x"][-1], -side * beat.separation_kHz(n, 2.0), pair["difference"], pair["difference_sem"]), flush=True)
            out[name] = rows
    save("tones.json", out)


def _pair(p, x, two, y, count, name, start, pool):
    """the final clouds with one tone and with two on the same atoms with the same random numbers, and the paired difference"""
    cld = EN.cloud(count, CAMPAIGN + " final", EN.FAST["levels"], start)
    res = EN.evaluate(None, [(p, x), (two, np.array(y))], count, CAMPAIGN + " final", pool, state=home(name), numerics=dict(EN.FAST, batch=min(count // 5, 2200)), start=start, keep=True)
    d, sem = EN.paired(cld, res[1][1], res[0][1], res[0][0]["times_us"], window=True)
    return dict(one=short(res[0][0], name), two=short(res[1][0], name), difference=d, difference_sem=sem)


def save(name, out):
    """writes the clouds out into results/NAME beside those that this run did not compute"""
    before = O.load(RESULTS, name)["clouds"] if os.path.exists(os.path.join(RESULTS, name)) else {}
    O.save(RESULTS, name, dict(search_count=SEARCH_COUNT if name == "starts.json" else TONES_COUNT, final_count=FINAL_COUNT, clouds={**before, **out}))


def headline():
    """the cloud that the figure of the chapters on the first page quotes: the stretched pair on the D2 line from the hottest start"""
    q = next(r["best"] for r in O.load(RESULTS, "starts.json")["clouds"]["D2 stretched"] if r["start"] == "hotter")
    O.save(RESULTS, "headline.json", dict(n_10ms=q["n_10ms"], sem=q["sem"], P0_10ms=q["P0"], label="%s from 400/60", start="hotter", what="D2 line, stretched pair, from 400/60 uK"))


STAGES = dict(starts=starts, tones=tones, headline=headline)

if __name__ == "__main__":
    for name in sys.argv[1:] or list(STAGES):
        print(name, flush=True)
        if ":" in name:
            name, arg = name.split(":")
            STAGES[name]((arg,))
        else:
            STAGES[name]()
