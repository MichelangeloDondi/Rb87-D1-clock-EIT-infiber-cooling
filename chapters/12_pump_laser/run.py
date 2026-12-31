"""The computations of chapter 12. Each stage writes files in results/, which plots.py and checks.py read:

    python run.py map           results/map.json        <n> of the moving cloud against the detuning and the power of the pump laser, on either line, near
                                                        zero field on the D1 line and at the clock field on both lines
    python run.py search        results/search.json     the settings of the cooling and of the pump searched again from the best point of each map
    python run.py final         results/final.json      the cloud without the pump and with it at the ends of the searches, from |1,-1> and from an even
                                                        start over the eight ground sublevels
    python run.py field         results/field.json      the cloud against the magnetic field, without the pump and with it, and with every tone held while
                                                        the field moves
    python run.py reach         results/reach.json      the cloud with a pump that is resonant at every distance from the axis
    python run.py block         results/block.json      the cloud of the D2 line with the pump in the block model of chapter 11, against the whole tensor light shift
    python run.py numerics      results/numerics.json   the clouds with the pump at the clock field with finer numerical parameters
    python run.py direction     results/direction.json  the cloud of the D1 line with the pump on the way from the settings of the search to the optimum that one atom
                                                        on the axis has with the pump

The cloud is that of core.ensemble: the quantum trajectories of chapter 10 at the optimum of chapter 10 (D1 line) or of chapter 11 (D2 line, with the
whole tensor light shift). The maps and the searches rank their points by the mean <n> between 7 and 10 ms, which fluctuates less than <n> after 10 ms
(core.ensemble.WINDOW_US). The pump is that of core.pumping. Every point of a stage follows the same atoms with the same random numbers. A stage for one
line alone is written final:D1. RUN_WORKERS sets the number of processes (default 10, one for each core of the computer of the study).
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
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
from core import d1, ensemble as EN, optimize as O, parameters as par, pumping as PU, search as SE          # noqa: E402

ROOT = os.path.dirname(HERE)
RESULTS = os.path.join(HERE, "results")
UNITS = os.path.join(HERE, "units")
WORKERS = int(os.environ.get("RUN_WORKERS", "10"))
CAMPAIGN = "chapter 12"
LINES = ("D1", "D2")
NEAR_ZERO, HIGH, CLOCK = "near zero field", "high field", "clock field"
OPTIMUM = {"D1": NEAR_ZERO, "D2": HIGH}                   # where the cloud of the line cools best without a pump (chapter 11)
MAPS = {("D1", NEAR_ZERO): ((-18.0, -11.0, -4.0, 3.0), (3e3, 1e4, 3e4, 1e5, 3e5)),        # the detunings of the pump (MHz) from |1,0> -> |1',-1> on the
        ("D1", CLOCK): ((-11.0, -4.0), (1e4, 3e4, 1e5, 3e5, 1e6)),                        # axis, and the rates (1/s) at which it excites |1,0> there when
        ("D2", CLOCK): ((-4.0,), (3e4, 1e5, 3e5, 1e6))}                                    # resonant. Off the axis the transition lies lower
MAP_COUNT, SEARCH_COUNT, EVEN_COUNT = 2200, 4400, 8800
FINAL_COUNT = {"D1": 20000, "D2": 8800}                 # both give the mean <n> of the cloud to about 4 percent
SEARCHED = (0, 1, 2, 3, 8)                                # Delta, the probe ratio, epsilon, delta_eff and the power of the pump
STEPS = (0.08, 0.1, 20.0, 15.0, 25.0, None, None, 5.0, 0.25)             # of a round: the settings of SEARCHED move by these
ROUNDS, WITH_AOM = {NEAR_ZERO: 1, CLOCK: 3}, 2            # from the round WITH_AOM on the shift f_A of the acousto-optic modulator is searched as well


def base(line, place=None):
    """the nine coordinates of the cloud without the pump at its optimum: chapter 10 on the D1 line, the cloud of chapter 11 at high field on the D2 line. At the
    clock field the same settings with the field moved there"""
    if line == "D1":
        x = O.load(os.path.join(ROOT, "10_trajectories", "results"), "optimum.json")["refinement"]["x"]
    else:
        x = O.load(os.path.join(ROOT, "11_d2_line", "results"), "cloud.json")["points"]["D2 high"]["x"]
    x = PU.without(x)
    if place == CLOCK:
        x[6] = par.CLOCK_FIELD_G
    return x


def rabi_for(problem, x, rate):
    """log10 of the reduced Rabi frequency at which the pump excites |1,0> at the rate (1/s) when resonant on the axis"""
    y = np.array(x, float)
    y[7], y[8] = 0.0, -1.0
    return -1.0 + 0.5 * np.log10(rate / PU.emptying_rate(problem, y)[(1, 0)])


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


def store(name, count, key, out):
    """writes the entries out of a stage into results/NAME under key, beside those of the lines that the stage did not compute"""
    path = os.path.join(RESULTS, name)
    before = O.load(RESULTS, name).get(key, {}) if os.path.exists(path) else {}
    O.save(RESULTS, name, {"count": count, key: dict(sorted({**before, **out}.items()))})


def short(s):
    """a summary of core.ensemble without its joint record"""
    return {k: v for k, v in s.items() if k != "joint"}


def places(lines):
    return [q for q in MAPS if q[0] in lines]


tag = lambda line, place: "%s_%s" % (line, {CLOCK: "clock", NEAR_ZERO: "zero", HIGH: "high"}[place])


def cloud_map(lines=LINES):
    """the maps of the pump, for each line and place of MAPS and either line of the pump, with the cloud without the pump first"""
    out = {}
    with Pool(WORKERS) as pool:
        for line, place in places(lines):
            detunings, rates = MAPS[line, place]
            for pump in LINES:
                def compute():
                    p, x0 = PU.PumpProblem(line, "laser", pump), base(line, place)
                    rows = [dict(detuning_MHz=None, rate_per_s=0.0, x=x0.tolist())]
                    for D in detunings:
                        for rate in rates:
                            x = x0.copy()
                            x[7], x[8] = D, rabi_for(p, x0, rate)
                            rows.append(dict(detuning_MHz=D, rate_per_s=rate, x=x.tolist()))
                    for r, s in zip(rows, EN.evaluate(p, [np.array(r["x"]) for r in rows], MAP_COUNT, CAMPAIGN, pool)):
                        r.update(short(s))
                    return rows
                out["%s, %s, pump on %s" % (line, place, pump)] = unit("map_%s_%s" % (tag(line, place), pump), compute)
    store("map.json", MAP_COUNT, "maps", out)


def best_of_map(line, place):
    """the row of the maps with the lowest mean <n> over the window of core.ensemble, and the line of its pump"""
    maps = O.load(RESULTS, "map.json")["maps"]
    rows = [(r, pump) for pump in LINES for r in maps["%s, %s, pump on %s" % (line, place, pump)] if r["rate_per_s"] > 0]
    return min(rows, key=lambda q: q[0]["n_window"])


def accepted(p, x):
    """whether the model accepts the settings x. It refuses two tones that it treats as incoherent when they lie within core.d1.SECULAR_MIN_MHZ of a
    two-photon resonance, such as the F = 2 repumper and a pump on the same line"""
    try:
        s = p.settings(x)
        model = p.model_at(s.B_G)
        d1._refuse_near(model.raman_detunings(*s.tones(model)), p.secular)
        return True
    except d1.SecularError:
        return False


def share(center, lower, upper):
    """core.search.shares, and a whole step to the other side when the model refuses one neighbor (None) and the other one lies below the center"""
    if lower is not None and upper is not None:
        return SE.shares(center, lower, upper)
    return next((sign for v, sign in ((lower, -1.0), (upper, 1.0)) if v is not None and v < center), 0.0)


def search(lines=LINES):
    """rounds around the best point of each map: the two neighbors of each setting of SEARCHED and the joint step of core.search, all on the same atoms with
    the same random numbers. A round moves to its lowest point when that lies below the center by more than the standard error of the paired difference.
    The points that the model refuses (accepted) are left out"""
    out = {}
    with Pool(WORKERS) as pool:
        for line, place in places(lines):
            row, pump = best_of_map(line, place)
            p = PU.PumpProblem(line, "laser", pump)
            x, h, path = np.array(row["x"], float), np.array([v or 0.0 for v in STEPS]), []
            count = SEARCH_COUNT if place == NEAR_ZERO else MAP_COUNT
            for k in range(ROUNDS[place]):
                def compute():
                    searched = SEARCHED + ((4,) if k >= WITH_AOM else ())
                    every = [x] + [p.clip(x + s * h[i] * np.eye(9)[i]) for i in searched for s in (-1, 1)]
                    use = [j for j, y in enumerate(every) if accepted(p, y)]
                    points = [every[j] for j in use]
                    res = EN.evaluate(p, points, count, CAMPAIGN + " search", pool, keep=True)
                    v = {j: np.log(r["n_window"]) for j, (r, _) in zip(use, res)}
                    d = np.zeros(9)
                    for j, i in enumerate(searched):
                        d[i] = share(v[0], v.get(1 + 2 * j), v.get(2 + 2 * j))
                    joint = [y for y in (p.clip(x + a * d * h) for a in (1.0, 0.5)) if accepted(p, y)]
                    small = dict(EN.FAST_TENSOR, batch=450) if p.tensor == "full" else None         # few points: smaller batches keep every process busy
                    res += EN.evaluate(p, joint, count, CAMPAIGN + " search", pool, keep=True, numerics=small)
                    best = min(range(len(res)), key=lambda q: res[q][0]["n_window"])
                    levels = (EN.FAST_TENSOR if p.tensor == "full" else EN.FAST)["levels"]
                    gain, error = EN.paired(EN.cloud(count, CAMPAIGN + " search", levels), res[best][1], res[0][1], res[0][0]["times_us"], window=True)
                    return dict(steps=h.tolist(), share=d.tolist(), best=best, difference=gain, difference_sem=error,
                                points=[dict(x=y.tolist(), **short(r)) for y, (r, _) in zip(points + joint, res)])
                q = unit("search_%s_%d" % (tag(line, place), k), compute)
                path.append(q)
                if q["best"] == 0 or q["difference"] > -q["difference_sem"]:
                    break
                x = np.array(q["points"][q["best"]]["x"])
            out["%s, %s" % (line, place)] = dict(line=line, place=place, pump=pump, start=row, rounds=path, x=x.tolist())
    store("search.json", MAP_COUNT, "ends", out)


def clouds(line):
    """[(name, place, whether the pump is on, line of the pump, coordinates)] of the clouds of final(): without the pump at the optimum of the line, the same settings
    at the clock field, and with the pump at the end of each search"""
    ends = {q["place"]: q for q in O.load(RESULTS, "search.json")["ends"].values() if q["line"] == line}
    out = [("no pump, " + place, place, False, "", base(line, place)) for place in (OPTIMUM[line], CLOCK)]
    return out + [("pump, " + place, place, True, ends[place]["pump"], np.array(ends[place]["x"])) for place in (NEAR_ZERO, CLOCK) if place in ends]


def final(lines=LINES):
    """FINAL_COUNT trajectories of each of clouds() from |1,-1>, and EVEN_COUNT from an even start over the eight ground sublevels, but for the
    cloud without the pump at the clock field. The differences are those from the
    first cloud, without the pump at the optimum of the line, on the pairs of trajectories"""
    out = {}
    with Pool(WORKERS) as pool:
        for line in lines:
            rows, here = [], clouds(line)
            for state, label in (((1, -1), "|1,-1>"), (EN.EVEN, "even")):
                count, first = FINAL_COUNT[line] if state == (1, -1) else EVEN_COUNT, None
                for name, place, on, pump, x in here:
                    if label == "even" and name == "no pump, " + CLOCK:              # the settings that no one would choose, shown from |1,-1> alone
                        continue
                    p = PU.PumpProblem(line, "laser", pump)

                    def compute():
                        s, arrays = EN.evaluate(p, [x], count, CAMPAIGN + " final", pool, state=state, keep=True)[0]
                        return dict(summary=s, n_10ms=arrays["n"][EN.TR.at_10ms(np.array(s["times_us"]))].tolist())
                    q = unit("final_%s_%s_%s" % (tag(line, place), "pump" if on else "none", "pure" if label == "|1,-1>" else "even"), compute)
                    n = np.array(q["n_10ms"], float)
                    first = n if first is None else first
                    c = EN.cloud(count, CAMPAIGN + " final", (EN.FAST_TENSOR if p.tensor == "full" else EN.FAST)["levels"]).contrast(n, first)
                    rows.append(dict(name=name, start=label, place=place, pump=pump, x=x.tolist(), difference=c["difference"], difference_sem=c["difference_sem"],
                                     **q["summary"]))
            out[line] = dict(rows=rows, rates_on_axis_per_s={name: {"%d,%+d" % g: v for g, v in PU.emptying_rate(PU.PumpProblem(line, "laser", pump), x).items()}
                                                             for name, _, on, pump, x in here if on})
    store("final.json", FINAL_COUNT, "lines", out)
    headline([r for q in O.load(RESULTS, "final.json")["lines"].values() for r in q["rows"] if r["start"] == "|1,-1>" and r["name"] == "pump, " + CLOCK], "pump laser, clock field")


FIELDS_G = (0.0, 0.2, 0.5, 1.0, 10.0)                                   # of the scan of the field, beside the field near zero and the clock field
ERRORS_G = (-1.0, -0.3, -0.1, 0.1, 0.3, 1.0)                            # of the field at the clock field, with every tone held
FIELD_COUNT = {"D1": 2200, "D2": 1100}


def field(lines=LINES):
    """FIELD_COUNT trajectories of the cloud against the field along the fiber: without the pump and with it, with the other settings of the optimum without a pump
    and of the clock field held and referred to the transitions shifted at each field, and with the pump while the field differs from the clock field and
    every tone keeps its frequency. The points that the model refuses (accepted) are left out"""
    out = {}
    with Pool(WORKERS) as pool:
        for line in lines:
            here = {name: (pump, x) for name, _, _, pump, x in clouds(line)}
            off, (pump, on) = here["no pump, " + OPTIMUM[line]][1], here["pump, " + CLOCK]
            p = PU.PumpProblem(line, "laser", pump)

            def compute():
                rows = []
                for name, x0 in (("without the pump", off), ("with the pump", on)):
                    for B in sorted(FIELDS_G + (float(off[6]), par.CLOCK_FIELD_G)):
                        x = x0.copy()
                        x[6] = B
                        rows.append(dict(name=name, B_G=B, x=x.tolist()))
                points = [(p, np.array(r["x"])) for r in rows]
                for e in ERRORS_G:
                    rows.append(dict(name="tones held", B_G=float(on[6]) + e, error_G=e, x=on.tolist()))
                    points.append((PU.PumpProblem(line, "laser", pump, field_error_G=e), on))
                use = [i for i, (q, y) in enumerate(points) if accepted(q, y)]                    # on the D2 line the pump meets the F = 2 repumper near 30 G
                rows, points = [rows[i] for i in use], [points[i] for i in use]
                for r, s in zip(rows, EN.evaluate(None, points, FIELD_COUNT[line], CAMPAIGN + " field", pool)):
                    r.update(short(s))
                return rows
            out[line] = unit("field_%s" % line, compute)
    store("field.json", FIELD_COUNT, "lines", out)


def reach(lines=LINES):
    """FINAL_COUNT trajectories of the cloud with a pump that is resonant with |1,0> -> |1',-1> at every distance from the axis, with the settings and the rate on the
    axis of the cloud with the pump at the clock field, for the same atoms and random numbers. It is the limit of a pump with many frequencies"""
    out = {}
    with Pool(WORKERS) as pool:
        for line in lines:
            pump, x = next((pump, x) for name, _, _, pump, x in clouds(line) if name == "pump, " + CLOCK)
            x = x.copy()
            x[7] = 0.0
            p = PU.PumpProblem(line, "laser", pump, follows=True)
            out[line] = dict(pump=pump, x=x.tolist(), row=unit("reach_%s" % line, lambda: short(EN.evaluate(p, [x], FINAL_COUNT[line], CAMPAIGN + " final", pool)[0])))
    store("reach.json", FINAL_COUNT, "lines", out)


def block():
    """SEARCH_COUNT trajectories of the cloud of the D2 line with the pump at the clock field in the block model, which keeps the part of the tensor light shift
    that is diagonal in m_J: a second route to the cloud of final(), which holds the whole term"""
    pump, x = next((pump, x) for name, _, _, pump, x in clouds("D2") if name == "pump, " + CLOCK)
    p = PU.PumpProblem("D2", "laser", pump, tensor="diagonal")
    with Pool(WORKERS) as pool:
        row = unit("block_D2", lambda: short(EN.evaluate(p, [x], SEARCH_COUNT, CAMPAIGN + " block", pool, numerics=dict(EN.FAST, batch=440))[0]))
    O.save(RESULTS, "block.json", dict(count=SEARCH_COUNT, pump=pump, x=x.tolist(), row=row))


FINER = {"D1": dict(nodes=128, levels=32, step_us=1.0, batch=1000), "D2": dict(nodes=60, levels=20, step_us=1.0, batch=440)}      # those of chapters 10 and 11


def numerics(lines=LINES):
    """the clouds of final() with the pump at the clock field, on the same atoms with the same random numbers, with the finer numerical parameters FINER"""
    out = {}
    with Pool(WORKERS) as pool:
        for line in lines:
            pump, x = next((pump, x) for name, _, _, pump, x in clouds(line) if name == "pump, " + CLOCK)
            p = PU.PumpProblem(line, "laser", pump)
            out[line] = dict(parameters=FINER[line], x=x.tolist(), row=unit("finer_%s" % line, lambda: short(
                EN.evaluate(p, [x], FINAL_COUNT[line], CAMPAIGN + " final", pool, numerics=FINER[line])[0])))
    store("numerics.json", FINAL_COUNT, "lines", out)


WAY, WAY_COUNT = (-0.33, 0.0, 0.33, 0.67, 1.0), 4400


def direction():
    """WAY_COUNT trajectories of the cloud of the D1 line with the pump at the clock field at points of the straight line in the coordinates of the search from its end (0)
    to the optimum of one atom on the axis with the pump (docs/OPTICS.md), moved as the optimum without the pump moves from the axis (chapter 7) to the cloud
    (chapter 10) (1). The rounds of search() start from the settings without the pump, and one atom on the axis requires a larger detuning with the pump"""
    pump, x = next((pump, x) for name, _, _, pump, x in clouds("D1") if name == "pump, " + CLOCK)
    axis = np.array(O.load(os.path.join(os.path.dirname(ROOT), "tools", "optics_results", "present_pump"), "optimum.json")["x"], float)
    seven = np.array(O.load(os.path.join(ROOT, "07_f1_interference", "results"), "optimum.json")["refinement"]["x"], float)
    end = x.copy()
    end[:5] = axis[:5] + base("D1")[:5] - seven[:5]
    points = [x + w * (end - x) for w in WAY]
    with Pool(WORKERS) as pool:
        rows = unit("direction_D1", lambda: [dict(way=w, x=y.tolist(), **short(s)) for w, y, s in zip(WAY, points, EN.evaluate(
            PU.PumpProblem("D1", "laser", pump), points, WAY_COUNT, CAMPAIGN + " search", pool))])
    O.save(RESULTS, "direction.json", dict(count=WAY_COUNT, pump=pump, rows=rows))


def headline(rows, what):
    """the row of the chapter on the README: the lowest cloud"""
    q = min(rows, key=lambda r: r["n_10ms"])
    O.save(RESULTS, "headline.json", dict(n_10ms=q["n_10ms"], sem=q["sem"], P0_10ms=q["P0"], start="default", what=what))


STAGES = dict(map=cloud_map, search=search, final=final, field=field, reach=reach, block=block, numerics=numerics, direction=direction)

if __name__ == "__main__":
    if sys.argv[1:] in (["-h"], ["--help"]):
        sys.exit(print(__doc__))
    for name in sys.argv[1:] or list(STAGES):
        print(name, flush=True)
        if ":" in name:                                   # one line of a stage: map:D1
            name, arg = name.split(":")
            STAGES[name]((arg,))
        else:
            STAGES[name]()
