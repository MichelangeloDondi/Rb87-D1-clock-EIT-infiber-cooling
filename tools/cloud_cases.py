"""The weight of each assumption on the clouds that one laser cools on the D2 line: <n> between 7 and 10 ms of the quantum trajectories when one property of the apparatus, of the light or of the start changes and the settings
of the light are held. The clouds are the design to build now and the stretched pair of chapter 14, and beside them those of chapters 13 and 17, in which most chapters study one effect at a time.

    python tools/cloud_cases.py run           images/cloud_cases.json, one process for each cloud, RUN_WORKERS of them side by side (default 8, 5 to 25 minutes of one core for each). run:new computes the two clouds of
                                              chapter 14 alone. A run that was stopped goes on with the clouds that the file does not hold yet
    python tools/cloud_cases.py               the values, printed
    python tools/cloud_cases.py --self-test   the numbers of images/cloud_cases.json against those of the chapters

The coordinates of the settings are held. The tones are then set again on the light shifts and the axial frequency of each case, as a calibration in the laboratory would. In a lattice of another depth the second drive of the
modulator of the design to build now keeps its frequency, since its tone would meet the F = 2 repumper at a two-photon resonance if it followed the line. With another returned fraction R the probe ratio is held as well,
through the index of the electro-optic modulator. The mode radius of config.py, 19 um, holds for the lattice at 1064 nm and for the cooling light. The measured one is known within a few percent
(config.GUIDED_RADIUS_MEASURED_UM), and the mode at 780 nm may differ from it. Each case runs in a process that sets the values of config.py before anything else is imported."""
import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed

os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import config                                                      # noqa: E402

CASE = json.loads(os.environ.get("CLOUD_CASE", "{}"))              # the case and the cloud of this process
config.MODE_RADIUS_UM = CASE.get("radius_um", config.MODE_RADIUS_UM)
config.TRAP_POWER_W = CASE.get("power_W", config.TRAP_POWER_W)
ZERO = 1.3726                                                      # the first zero of the LP01 mode over its 1/e2 radius
config.FIBER_CORE_DIAMETER_UM = min(config.FIBER_CORE_DIAMETER_UM, 2 * 0.995 * ZERO * config.MODE_RADIUS_UM)        # an atom beyond the zero is lost
import numpy as np                                                 # noqa: E402
from core import bench as BE, clouds as CL, places                              # noqa: E402

OUT, WORKERS = os.path.join(ROOT, "images", "cloud_cases.json"), int(os.environ.get("RUN_WORKERS", "8"))
CASES = (dict(name="as designed"),
         dict(name="mode radius 17 µm", radius_um=17.0), dict(name="mode radius 21 µm", radius_um=21.0),
         dict(name="lattice power × 0.8", power_W=0.4), dict(name="lattice power × 1.25", power_W=0.625),
         dict(name="returned light R = 0.25", R=0.25), dict(name="returned light R = 0.1", R=0.1),
         dict(name="extinction ratio 20 dB", dB=20.0), dict(name="extinction ratio 10 dB", dB=10.0),
         dict(name="1 percent in LP02", share=0.01),
         dict(name="0.1 percent of the control reflected", reflected=0.001), dict(name="1 percent of the control reflected", reflected=0.01),
         dict(name="field off by 10 mG", field_mG=(-10.0, 10.0)),
         dict(name="start at 100/15 µK", start="colder"), dict(name="start at 400/60 µK", start="hotter"),
         dict(name="start spread evenly over the eight sublevels", state="even"), dict(name="start spread evenly over F = 2", state="F = 2"),
         dict(name="1.4 partners in a site", partners=1.4),
         dict(name="excited sublevels in their own potential", own=True))
CLOUDS = CL.OPTIMIZED + ("D2 tone", "D2 stretched")                # the design to build now and the stretched pair (chapter 14), and the clouds of chapters 13 and 17
COUNT = 1100                                                       # the atoms of a cloud, and four times as many in the cases below, where the change is small or a few hot atoms decide it
MANY = {CL.OPTIMIZED[0]: ("mode radius 17 µm", "mode radius 21 µm", "lattice power × 0.8", "lattice power × 1.25", "field off by 10 mG", "start at 100/15 µK", "start at 400/60 µK", "1 percent in LP02"),
        CL.OPTIMIZED[1]: ("mode radius 21 µm", "field off by 10 mG", "start at 400/60 µK", "1 percent in LP02")}
MOST = {(CL.OPTIMIZED[0], "1 percent in LP02"): 8}                 # and eight times as many where the hot atoms carry the largest part of <n>
PAIRS = 8                                                          # of the phases of the two guided modes in the lattice and in the cooling light (core.modes.phases)
CAMPAIGN, PHASES, ANGLES = "cloud cases", 4, (0.0, 90.0)           # the phases of a standing wave at the center of the site, and the angles of the ellipses of impure light, whose mean is the value at an extinction ratio
STATES = {"even": {(F, m): 1.0 for F in (1, 2) for m in range(-F, F + 1)}, "F = 2": {(2, m): 1.0 for m in range(-2, 3)}}


def atoms(c, name):
    """the atoms of a cloud in a case"""
    return COUNT * MOST.get((name, c["name"]), 4 if c["name"] in MANY.get(name, ()) else 1)


def settings(name):
    """the coordinates of a cloud, with the returned fraction of the case, and with the second drive held in a lattice of another depth"""
    x = np.array(CL.design(name), float)
    if "R" in CASE:
        x[5] = np.log10(CASE["R"])
    if "second_MHz" in CASE:
        x[7] += CASE["second_MHz"] - BE.second_drive_MHz(name, x)
    return x


class _Serial:
    """the map of a pool in this process"""

    def map(self, f, jobs, chunksize=1):
        return [f(j) for j in jobs]


def cloud(name):
    """the summary of a cloud in the case CASE"""
    from core import d1, ensemble as EN, modes as M
    from core.collisions import Partners
    pool, x, count = _Serial(), settings(name), CASE.get("atoms", COUNT)
    numerics = dict(CL.numerics(name), batch=COUNT)
    if CASE.get("start") == "hotter" or "partners" in CASE:         # a hotter start fills more axial levels, and a collision gives several quanta
        numerics["levels"] = 24
    more = dict(state=STATES.get(CASE.get("state"), CL.home(name)), start=CASE.get("start", "default"), numerics=numerics)
    if "share" in CASE:                                             # every beam with a share of its power in the LP02 mode, both cooling beams with the same profile (chapter 19)
        return M.evaluate([(CL.problem(name), x, CASE["share"], CASE["share"])], count, CAMPAIGN, pool, CL.numerics(name), PAIRS, CL.home(name))[0]
    if "reflected" in CASE:                                         # a part of the control runs back at its own frequency (chapter 27)
        p = [CL.standing(name, CASE["reflected"], 2 * np.pi * (k + 0.5) / PHASES) for k in range(PHASES)]
        return EN.evaluate(None, [(p, x)], count, CAMPAIGN, pool, state=CL.home(name), numerics=numerics)[0]
    if "dB" in CASE or "field_mG" in CASE:                          # the mean over two ellipses, or over both signs of the error
        each = [CL.in_light(name, CASE["dB"], (a, a)) for a in ANGLES] if "dB" in CASE else [CL.in_light(name, field_mG=e) for e in CASE["field_mG"]]
        for p in each if "field_mG" in CASE else ():
            p.secular = False                                       # an error of some milligauss moves the two-photon resonances of the other tones by far less than their distances
        s = [EN.evaluate(p, [x], count, CAMPAIGN, pool, **more)[0] for p in each]
        return dict({k: float(np.mean([q[k] for q in s])) for k in ("n_10ms", "n_window", "lost_10ms", "P0")}, **{k: float(np.hypot(*[q[k] for q in s]) / 2 ** 0.5) for k in ("sem", "sem_window")})          # the same atoms
    p = CL.problem(name)
    if "partners" in CASE:
        p.partners = Partners(CASE["partners"], config.STARTS["default"][0])
    if CASE.get("own"):                                             # the excited sublevels move in their own potential (chapter 21)
        p.coherent = d1.CoherentModel.excited_potential = True
    return EN.evaluate(p, [x], count, CAMPAIGN, pool, **more)[0]


def case():
    """the cloud that CASE names under "only", printed as one line of JSON"""
    from core import trap
    name, s = CASE["only"], cloud(CASE["only"])
    line = dict({k: float(s[k]) for k in ("n_10ms", "sem", "n_window", "sem_window", "lost_10ms", "P0")}, x=CL.design(name).tolist(), atoms=CASE.get("atoms", COUNT), **{k: CASE[k] for k in ("second_MHz",) if k in CASE}, **({"pairs": PAIRS} if "share" in CASE else {}))
    print(json.dumps(dict(name=CASE["name"], radius_um=config.MODE_RADIUS_UM, power_W=config.TRAP_POWER_W, depth_uK=trap.depth_uK(), axial_kHz=trap.axial_frequency_kHz(), lines={name: line})))


def stored():
    if not os.path.exists(OUT):
        return {}
    with open(OUT, encoding="utf-8") as f:
        return {r["name"]: r for r in json.load(f)["rows"]}


def held(c, name):
    """{"second_MHz": the frequency of the second drive} of the design to build now in a case with another lattice, computed with the lattice of the study"""
    return dict(second_MHz=round(BE.second_drive_MHz(name, CL.design(name)), 3)) if name == CL.OPTIMIZED[0] and ("radius_um" in c or "power_W" in c) else {}


def _process(c, name):
    c = dict(c, atoms=atoms(c, name), **held(c, name))
    q = subprocess.run([sys.executable, os.path.abspath(__file__), "case"], capture_output=True, text=True, cwd=ROOT, env=dict(os.environ, CLOUD_CASE=json.dumps(dict(c, only=name))))
    if q.returncode:
        raise RuntimeError("%s, %s: %s" % (c["name"], name, (q.stderr.strip().splitlines() or [""])[-1]))
    return json.loads(q.stdout.strip().splitlines()[-1])


def run(only=None):
    """every cloud in every case, in a process of its own. The clouds that the file holds already at the settings of the chapters are kept"""
    order, have = [c["name"] for c in CASES], stored()
    there = lambda c, k: (lambda v: v and v.get("x") == CL.design(k).tolist() and v.get("atoms") == atoms(c, k) and v.get("second_MHz") == held(c, k).get("second_MHz") and v.get("pairs") == (PAIRS if "share" in c else None))(have.get(c["name"], {}).get("lines", {}).get(k))
    jobs = sorted(((c, k) for k in (CL.OPTIMIZED if only == "new" else CLOUDS) for c in CASES if not there(c, k)), key=lambda j: (-atoms(*j), -CLOUDS.index(j[1])))          # the longest clouds first
    failed = []
    with ThreadPoolExecutor(WORKERS) as pool:
        for done in as_completed([pool.submit(_process, *job) for job in jobs]):
            try:
                new = done.result()
            except RuntimeError as e:                              # the other clouds go on and are kept
                failed.append(str(e))
                print("not computed:", str(e)[:400], flush=True)
                continue
            rows = stored()
            kept = {k: v for k, v in rows.get(new["name"], {}).get("lines", {}).items() if k in CLOUDS}
            rows[new["name"]] = dict(new, lines={k: v for k, v in sorted({**kept, **new["lines"]}.items(), key=lambda q: CLOUDS.index(q[0]))})
            with open(OUT + ".tmp", "w", encoding="utf-8", newline="\n") as f:
                json.dump(dict(rows=[rows[k] for k in order if k in rows]), f, indent=1)
            os.replace(OUT + ".tmp", OUT)
            print(new["name"], {k: "%.4f +- %.4f, lost %.3f" % (v["n_window"], v["sem_window"], v["lost_10ms"]) for k, v in new["lines"].items()}, flush=True)
    if failed:
        sys.exit("%d clouds failed" % len(failed))


def table():
    """<n> of every cloud in every case, its factor over the cloud as designed and the atoms lost"""
    rows = stored()
    for name in (c["name"] for c in CASES if c["name"] in rows):
        r, base = rows[name]["lines"], rows["as designed"]["lines"]
        print("%-46s" % name, "   ".join("%s %.4f(%.0f) x%.2f lost %.1f%%" % (k, r[k]["n_window"], 1e4 * r[k]["sem_window"], r[k]["n_window"] / base[k]["n_window"], 100 * r[k]["lost_10ms"]) for k in CLOUDS if k in r and k in base))


def self_test():
    from core import optimize as O, trap
    from core.checks import report, finish
    rows = stored()
    if not rows:
        report("images/cloud_cases.json exists", False, "written by python tools/cloud_cases.py run")
        return finish()
    report("every case is there", list(rows) == [c["name"] for c in CASES])
    report("every case holds the two clouds of chapter 14, and every cloud has the settings of its chapter", all(set(CL.OPTIMIZED) <= set(r["lines"]) and all(v["x"] == CL.design(k).tolist() for k, v in r["lines"].items()) for r in rows.values()))
    report("the wall of a narrow mode lies just inside its first zero", abs(trap.core_radius_um() / (ZERO * config.MODE_RADIUS_UM) - 1) < 1e-3, "%.3f um" % trap.core_radius_um())
    load = lambda chapter, name: O.load(os.path.join(places.folder(ROOT, chapter), "results"), name)
    own = {r["name"]: r for r in load("14_polarization", "equal.json")["rows"] if r["extinction_dB"] is None}
    there = dict({k: own[k] for k in CL.OPTIMIZED}, **{"D2 tone": next(r for r in load("13_second_drive", "final.json")["lines"]["D2"]["rows"] if r["name"].startswith("second tone")),
                                                       "D2 stretched": load("17_stretched_pair", "final.json")["pairs"]["D2 along"]["home"]})
    for name, b in there.items():
        if name not in rows["as designed"]["lines"]:
            continue
        a = rows["as designed"]["lines"][name]
        report("%s: the first case agrees with its chapter within three standard errors" % name, abs(a["n_window"] - b["n_window"]) < 3 * np.hypot(a["sem_window"], b["sem_window"]),
               "%.4f +- %.4f against %.4f +- %.4f" % (a["n_window"], a["sem_window"], b["n_window"], b["sem_window"]))
    finish()


if __name__ == "__main__":
    word = next((a for a in sys.argv[1:]), "")
    if word == "--self-test":
        self_test()
    elif word == "case":
        case()
    elif word.split(":")[0] == "run":
        run(word.split(":")[1] if ":" in word else None)
    else:
        table()
