"""The moving cloud from a start at 400/60 µK beside that at 200/30 µK: <n> after 10 ms, the atoms lost and those in the axial ground level, for the clouds without a pump
and with the second tone on the EOM on both lines, at the settings found for 200/30 µK and at those searched again from the hotter start.

    python tools/hotter_start.py run          images/hotter_start.json, on RUN_WORKERS processes (default 10). Each part that has ended is kept in images/units/
    python tools/hotter_start.py              the clouds, printed. core.overview.start_figure draws them for docs/LIMITATIONS.md
    python tools/hotter_start.py --self-test  the numbers of images/hotter_start.json against those of the chapters

The searches are the rounds of core.ensemble.search_rounds from the settings of the clouds. A hotter start fills more axial levels, so that the final clouds hold more of
them than the searches."""
import json
import os
import sys

os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np                                                 # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
OUT, UNITS = os.path.join(ROOT, "images", "hotter_start.json"), os.path.join(ROOT, "images", "units")
CLOUDS = ("D1", "D1, second tone", "D2", "D2, second tone")
SEARCHED = {False: (0, 1, 2, 3, 6), True: (0, 1, 2, 3, 6, 7, 8)}     # without and with the pump: Delta, the probe ratio, epsilon, delta_eff, the field, and the pump
STEPS = (0.08, 0.1, 20.0, 15.0, 0.0, 0.0, 0.15, 5.0, 0.25)          # of a round, those of chapter 12. The field steps by a part of itself
MAP_COUNT, COUNT, ROUNDS, CAMPAIGN = 1100, {"D1": 8800, "D2": 4400}, 2, "hotter start"
LEVELS = {"D1": 32, "D2": 22}                                       # of the final clouds, against 20 and 16 in the searches


def problems():
    """{cloud: (its problem, its coordinates)}: without a pump the cloud of chapter 10 on the D1 line and the best one of chapter 11 on the D2 line, and those of chapter 13"""
    from core import ensemble as EN, places, pumping as PU
    load = lambda chapter, *path: json.load(open(os.path.join(places.folder(ROOT, chapter), *path), encoding="utf-8"))
    q, tone = load("11_d2_line", "results", "cloud.json"), load("13_second_drive", "results", "final.json")["lines"]
    x = {"D1": load("10_trajectories", "results", "optimum.json")["refinement"]["x"], "D2": q["points"][q["best"]["D2"]]["x"]}
    x.update({"%s, second tone" % line: next(r["x"] for r in tone[line]["rows"] if r["name"].startswith("second tone")) for line in ("D1", "D2")})
    return {name: (EN.problem(name) if len(name) == 2 else PU.PumpProblem(name[:2], "eom"), np.array(x[name], float)) for name in CLOUDS}


def run():
    from multiprocessing import Pool
    from core import cloud as CL, ensemble as EN, keep
    out, kept = {}, {start: CL.left_out(start)["kept"] for start in ("default", "hotter")}         # the share of the thermal distribution that the clouds follow
    with Pool(int(os.environ.get("RUN_WORKERS", "10"))) as pool:
        for name, (p, x0) in problems().items():
            line, tag, fast = name[:2], name.replace(", ", "_").replace(" ", "_"), EN.FAST_TENSOR if name[:2] == "D2" else EN.FAST
            steps = np.array(STEPS[:len(x0)]) * np.where(np.arange(len(x0)) == 6, abs(x0[6]), 1.0)
            search = EN.search_rounds([p], x0, steps, SEARCHED[len(x0) > 7], MAP_COUNT, CAMPAIGN, pool, fast, ROUNDS,
                                      lambda k, compute: keep.unit(UNITS, "hotter_%s_%d" % (tag, k), [x0.tolist(), steps.tolist(), MAP_COUNT], compute),
                                      getattr(p, "accepts", lambda y: True), start="hotter")
            numerics = dict(fast, levels=LEVELS[line], batch=max(1, COUNT[line] // 10))
            rows = []
            for start, what, x in (("default", "held", x0), ("hotter", "held", x0), ("hotter", "searched", np.array(search["x"]))):
                s = keep.unit(UNITS, "hotter_%s_%s_%s" % (tag, start, what), [x.tolist(), COUNT[line], numerics],
                              lambda: EN.evaluate(p, [x], COUNT[line], CAMPAIGN + " final", pool, numerics=numerics, start=start)[0])
                rows.append(dict(start=start, settings=what, x=x.tolist(), **{k: s[k] for k in ("n_10ms", "sem", "n_window", "sem_window", "lost_10ms", "P0", "photons", "trajectories")}))
            out[name] = dict(rows=rows, rounds=[{k: q[k] for k in ("best", "difference", "difference_sem")} for q in search["rounds"]])
            with open(OUT, "w", encoding="utf-8", newline="\n") as f:
                json.dump(dict(count=COUNT, levels=LEVELS, kept=kept, clouds=out), f, indent=1)
            print(name, " ".join("%.4f" % r["n_10ms"] for r in rows), flush=True)


def self_test():
    from core import places
    from core.checks import report, finish
    if not os.path.exists(OUT):
        report("images/hotter_start.json exists", False, "written by python tools/hotter_start.py run")
        return finish()
    with open(OUT, encoding="utf-8") as f:
        clouds = json.load(f)["clouds"]
    report("the four clouds are there, each from both starts and searched again", list(clouds) == list(CLOUDS) and all(len(q["rows"]) == 3 for q in clouds.values()))
    load = lambda chapter, *path: json.load(open(os.path.join(places.folder(ROOT, chapter), *path), encoding="utf-8"))
    points, tone = load("11_d2_line", "results", "cloud.json"), load("13_second_drive", "results", "final.json")["lines"]
    for name, q in clouds.items():
        b = points["points"]["D1" if name == "D1" else points["best"]["D2"]]["cloud"] if len(name) == 2 else next(r for r in tone[name[:2]]["rows"] if r["name"].startswith("second tone"))
        a, held, new = q["rows"]
        report("%s: the cloud from 200/30 µK is that of its chapter within three standard errors" % name, abs(a["n_10ms"] - b["n_10ms"]) < 3 * np.hypot(a["sem"], b["sem"]),
               "%.4f +- %.4f against %.4f +- %.4f" % (a["n_10ms"], a["sem"], b["n_10ms"], b["sem"]))
        report("%s: the settings searched from 400/60 µK are no worse there than those of 200/30 µK" % name,
               new["n_window"] - held["n_window"] < 2 * np.hypot(new["sem_window"], held["sem_window"]), "%.4f against %.4f" % (new["n_window"], held["n_window"]))
        report("%s: a hotter start loses more atoms" % name, held["lost_10ms"] > a["lost_10ms"], "%.3f against %.3f" % (held["lost_10ms"], a["lost_10ms"]))
    finish()


if __name__ == "__main__":
    if "--self-test" in sys.argv:
        self_test()
    elif "run" in sys.argv:
        run()
    else:
        with open(OUT, encoding="utf-8") as f:
            for name, q in json.load(f)["clouds"].items():
                print(name, *("%s, %s: %.4f ± %.4f, lost %.1f percent" % (r["start"], r["settings"], r["n_10ms"], r["sem"], 100 * r["lost_10ms"]) for r in q["rows"]), sep="\n    ")
