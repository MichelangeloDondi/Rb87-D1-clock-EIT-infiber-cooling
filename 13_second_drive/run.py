"""The computations of chapter 13. Each stage writes files in results/, which plots.py and checks.py read:

    python run.py check         results/check.json      <n> after 10 ms of the moving cloud with the second tone on the EOM at the settings of the
                                                        pump laser of chapter 12 at the clock field, and with its detuning and power moved
    python run.py final         results/final.json      the cloud without the pump, with the pump laser and with the second tone, on both lines, on
                                                        the atoms of the final clouds of chapter 12

The cloud is that of core.ensemble and the pump that of core.pumping: the second radio-frequency tone gives the pump as the forward line (0, +1)
of the electro-optic modulator, and every other line of the two tones above core.optics.FLOOR is kept. The pump then drives the line that
cools. RUN_WORKERS sets the number of processes (default 10).
"""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import json
import sys
from multiprocessing import Pool
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from core import ensemble as EN, optimize as O, pumping as PU          # noqa: E402

ROOT = os.path.dirname(HERE)
RESULTS = os.path.join(HERE, "results")
UNITS = os.path.join(HERE, "units")
CHAPTER12 = os.path.join(ROOT, "12_pump_laser", "results")
WORKERS = int(os.environ.get("RUN_WORKERS", "10"))
CAMPAIGN, CAMPAIGN12 = "chapter 13", "chapter 12 final"                 # the atoms of the check, and those of the final clouds of chapter 12
LINES = ("D1", "D2")
CHECK_COUNT, FINAL_COUNT = 2200, {"D1": 20000, "D2": 8800}      # the counts of the final clouds are those of chapter 12
MOVES = (("at the settings of the laser", 0.0, 0.0), ("detuning − 6 MHz", -6.0, 0.0), ("detuning + 6 MHz", 6.0, 0.0),
         ("power × 1/3", 0.0, -0.2386), ("power × 3", 0.0, 0.2386))


def unit(name, compute):
    """the value of a stage part, read from UNITS when it exists there, or computed and written there"""
    os.makedirs(UNITS, exist_ok=True)
    path = os.path.join(UNITS, name + ".json")
    if os.path.exists(path):
        with open(path, encoding="utf-8") as fh:
            return json.load(fh)
    value = compute()
    with open(path + ".tmp", "w", encoding="utf-8", newline="\n") as fh:
        json.dump(value, fh)
    os.replace(path + ".tmp", path)
    return value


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
            def compute():
                p, x = PU.PumpProblem(line, "eom"), laser_settings(line)
                points = [x + np.array([0.0] * 7 + [d, b]) for _, d, b in MOVES]
                return [dict(name=n, x=y.tolist(), **short(s)) for (n, _, _), y, s in zip(MOVES, points, EN.evaluate(p, points, CHECK_COUNT, CAMPAIGN, pool))]
            out[line] = unit("check_%s" % line, compute)
    O.save(RESULTS, "check.json", dict(count=CHECK_COUNT, lines=out))


def final(lines=LINES):
    """three clouds on each line, FINAL_COUNT trajectories each on the atoms and the random numbers of chapter 12: its cloud without the pump at the optimum of the line, the pump
    laser on the cooling line at the clock field, and the second tone there at the best point of the check"""
    out = {}
    before = O.load(CHAPTER12, "final.json")["lines"]
    with Pool(WORKERS) as pool:
        for line in lines:
            rows = {r["name"]: r for r in before[line]["rows"] if r["start"] == "|1,-1>"}
            off, laser12 = next(iter(rows.values())), rows["pump, clock field"]
            x = laser_settings(line)
            best = np.array(min(O.load(RESULTS, "check.json")["lines"][line], key=lambda r: r["n_window"])["x"], float)
            eom = PU.PumpProblem(line, "eom")
            new = {"second tone on the EOM": (eom, best)}
            if laser12["pump"] != line:
                new["pump laser"] = (PU.PumpProblem(line, "laser", line), x)

            def compute():
                return dict(zip(new, EN.evaluate(None, list(new.values()), FINAL_COUNT[line], CAMPAIGN12, pool)))
            r = unit("final_%s" % line, compute)
            done = [dict(off, name="without the pump")]
            for name in ("pump laser", "second tone on the EOM"):
                q = dict(r[name], x=new[name][1].tolist()) if name in new else dict(laser12)
                done.append(dict(q, name=name, difference=q["n_10ms"] - off["n_10ms"], difference_sem=float(np.hypot(q["sem"], off["sem"]))))
            out[line] = dict(rows=done, modulators=eom.settings(best).modulators(eom.model_at(best[6])))
    O.save(RESULTS, "final.json", dict(count=FINAL_COUNT, lines=out))
    q = min((r for f in out.values() for r in f["rows"] if r["name"] == "second tone on the EOM"), key=lambda r: r["n_10ms"])   # the row on the README
    O.save(RESULTS, "headline.json", dict(n_10ms=q["n_10ms"], sem=q["sem"], P0_10ms=q["P0"], start="default", what="second tone on the EOM, clock field"))


STAGES = dict(check=check, final=final)

if __name__ == "__main__":
    for name in sys.argv[1:] or list(STAGES):
        print(name, flush=True)
        if ":" in name:                                   # one line of a stage: check:D1
            name, arg = name.split(":")
            STAGES[name]((arg,))
        else:
            STAGES[name]()
