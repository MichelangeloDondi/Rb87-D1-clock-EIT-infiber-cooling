"""The moving cloud under other conditions: <n> after 10 ms of the quantum trajectories at the optimum of each line, for other radii of the guided
mode, other powers of the lattice, other temperatures of the start and other starting sublevels.

    python tools/cloud_cases.py run           images/cloud_cases.json, one process for each case, on RUN_WORKERS processes (default 10)
    python tools/cloud_cases.py               the table of docs/LIMITATIONS.md, printed
    python tools/cloud_cases.py --self-test   the numbers of images/cloud_cases.json against those of the chapters

The coordinates of the optimum are held. The tones are then set again on the light shifts and the axial frequency of each case, as a calibration in
the laboratory would. The mode radius of config.py, 19 um, holds for the lattice at 1064 nm and for the cooling light. The measured one is known
within a few percent (config.GUIDED_RADIUS_MEASURED_UM), and the mode at 780 to 795 nm may differ from it. Each case runs in processes that set
the values of config.py before anything else is imported."""
import json
import os
import subprocess
import sys

os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import config                                                      # noqa: E402

CASE = json.loads(os.environ.get("CLOUD_CASE", "{}"))              # the case, inherited by its workers
config.MODE_RADIUS_UM = CASE.get("radius_um", config.MODE_RADIUS_UM)
config.TRAP_POWER_W = CASE.get("power_W", config.TRAP_POWER_W)
ZERO = 1.3726                                                      # the first zero of the LP01 mode over its 1/e2 radius
config.FIBER_CORE_DIAMETER_UM = min(config.FIBER_CORE_DIAMETER_UM, 2 * 0.995 * ZERO * config.MODE_RADIUS_UM)        # an atom beyond the zero is lost
import numpy as np                                                 # noqa: E402

OUT = os.path.join(ROOT, "images", "cloud_cases.json")
CASES = (dict(name="the cloud of chapter 10"),
         dict(name="mode radius 17 µm", radius_um=17.0), dict(name="mode radius 21 µm", radius_um=21.0),
         dict(name="lattice power × 0.8", power_W=0.4), dict(name="lattice power × 1.25", power_W=0.625),
         dict(name="start at 100/15 µK", start="colder"), dict(name="start at 400/60 µK", start="hotter"),
         dict(name="start spread evenly over the eight sublevels", state="even"), dict(name="start spread evenly over F = 2", state="F = 2"))
COUNT, CAMPAIGN = {"D1": 4400, "D2": 2200}, "cloud cases"
STATES = {"even": {(F, m): 1.0 for F in (1, 2) for m in range(-F, F + 1)}, "F = 2": {(2, m): 1.0 for m in range(-2, 3)}}


def optima():
    """{line: the coordinates of its cloud}: chapter 10 on the D1 line, chapter 11 on the D2 line"""
    with open(os.path.join(ROOT, "10_trajectories", "results", "optimum.json"), encoding="utf-8") as f:
        out = {"D1": json.load(f)["refinement"]["x"]}
    path = os.path.join(ROOT, "11_d2_line", "results", "cloud.json")
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            q = json.load(f)
            out["D2"] = q["points"][q["best"]["D2"]]["x"]
    return out


def case():
    """the clouds of one case, printed as one line of JSON"""
    from multiprocessing import Pool
    from core import ensemble as EN, trap
    hot = CASE.get("start") == "hotter"                             # a hotter start fills more axial levels. One batch of trajectories for each worker
    numerics = dict(D1=dict(EN.FAST, levels=32 if hot else EN.FAST["levels"], batch=COUNT["D1"] // 10),
                    D2=dict(EN.FAST_TENSOR, levels=22 if hot else EN.FAST_TENSOR["levels"], batch=COUNT["D2"] // 10))
    with Pool(int(os.environ.get("RUN_WORKERS", "10"))) as pool:
        points = [(line, np.array(x)) for line, x in optima().items()]
        res = [EN.evaluate(EN.problem(line), [x], COUNT[line], CAMPAIGN, pool, state=STATES.get(CASE.get("state"), (1, -1)), start=CASE.get("start", "default"),
                           numerics=numerics[line])[0] for line, x in points]
    print(json.dumps(dict(name=CASE["name"], radius_um=config.MODE_RADIUS_UM, power_W=config.TRAP_POWER_W, depth_uK=trap.depth_uK(),
                          axial_kHz=trap.axial_frequency_kHz(),
                          lines={line: {k: r[k] for k in ("n_10ms", "sem", "n_window", "sem_window", "lost_10ms", "P0")} for (line, _), r in zip(points, res)})))


def run():
    """the cases one after the other, each on every worker, read from the file where it holds them already"""
    rows = []
    if os.path.exists(OUT):
        with open(OUT, encoding="utf-8") as f:
            rows = json.load(f)["rows"]
    for c in CASES:
        if any(r["name"] == c["name"] and set(r["lines"]) == set(optima()) for r in rows):
            continue
        q = subprocess.run([sys.executable, os.path.abspath(__file__), "case"], capture_output=True, text=True, cwd=ROOT,
                           env=dict(os.environ, CLOUD_CASE=json.dumps(c)))
        if q.returncode:
            sys.exit(q.stderr[-2000:])
        rows = [r for r in rows if r["name"] != c["name"]] + [json.loads(q.stdout.strip().splitlines()[-1])]
        order = [k["name"] for k in CASES]
        rows.sort(key=lambda r: order.index(r["name"]))
        with open(OUT, "w", encoding="utf-8", newline="\n") as f:
            json.dump(dict(count=COUNT, rows=rows), f, indent=1)


def table():
    """the rows of the table of docs/LIMITATIONS.md"""
    with open(OUT, encoding="utf-8") as f:
        rows = json.load(f)["rows"]
    lines = list(rows[0]["lines"])
    pm = lambda q: "(%.2f ± %.2f) × 10⁻²" % (100 * q["n_10ms"], 100 * q["sem"])
    out = ["| Case | depth | ω_z/2π | %s |" % " | ".join("⟨n⟩, lost, %s line" % l for l in lines), "|---|---|---|" + "---|" * len(lines)]
    for r in rows:
        out.append("| %s | %.2f mK | %.0f kHz | %s |" % (r["name"], 1e-3 * r["depth_uK"], r["axial_kHz"],
                                                             " | ".join("%s, %.1f percent" % (pm(r["lines"][l]), 100 * r["lines"][l]["lost_10ms"]) for l in lines)))
    return "\n".join(out)


def self_test():
    from core.checks import report, finish
    if not os.path.exists(OUT):
        report("images/cloud_cases.json exists", False, "written by python tools/cloud_cases.py run")
        return finish()
    with open(OUT, encoding="utf-8") as f:
        rows = json.load(f)["rows"]
    report("every case is there", [r["name"] for r in rows] == [c["name"] for c in CASES])
    from core import trap
    report("the wall of a narrow mode lies just inside its first zero", abs(trap.core_radius_um() / (ZERO * config.MODE_RADIUS_UM) - 1) < 1e-3,
           "%.3f um" % trap.core_radius_um())
    q = rows[0]
    with open(os.path.join(ROOT, "10_trajectories", "results", "optimum.json"), encoding="utf-8") as f:
        n = json.load(f)["n_10ms"]
    a = q["lines"]["D1"]
    report("the first case agrees with chapter 10 on the D1 line within three standard errors", abs(a["n_10ms"] - n) < 3 * a["sem"], "%.4f +- %.4f against %.4f" % (
        a["n_10ms"], a["sem"], n))
    finish()


if __name__ == "__main__":
    if "--self-test" in sys.argv:
        self_test()
    elif "case" in sys.argv:
        case()
    elif "run" in sys.argv:
        run()
    else:
        print(table())
