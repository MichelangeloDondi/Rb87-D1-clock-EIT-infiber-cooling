"""The computations of chapter 22. Each stage writes a file in results/, which plots.py and checks.py read:

    python run.py held          results/held.json      four clouds in lattices from 820 to 1064 nm of the same depth, and in some of them at the power of the design, at the settings of
                                                         1064 nm
    python run.py cause         results/cause.json     the clouds at 852 nm with the polarizabilities of 1064 nm, and with its wave number
    python run.py searched      results/searched.json  the clouds at 852 nm with the settings searched again, at the depth of the design
    python run.py deeper        results/deeper.json    the same at the power of the design, from the settings of the stage searched
    python run.py rest          results/rest.json      atoms at rest at several distances from the axis, with the design of chapter 13 at 1064 nm and at 852 nm, before and after the
                                                         search, from the master equation of the site
    python run.py headline      results/headline.json  the cloud of the design of chapter 13 in this lattice, for the first page

The wavelength and the power of the lattice are parameters of config.py. Every lattice has a process of its own, which sets them before core loads. The clouds are those of
core.clouds, in the model of the final clouds. Every cloud is stored in units/ and read back by a run that was stopped. RUN_WORKERS sets the number of processes (default 10)."""
import json
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import subprocess
import sys
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
import config                                                      # noqa: E402

STUDY_NM, STUDY_W = config.TRAP_WAVELENGTH_NM, config.TRAP_POWER_W
config.TRAP_WAVELENGTH_NM = float(os.environ.get("LATTICE_NM", STUDY_NM))           # the lattice of this process and of its workers
config.TRAP_POWER_W = float(os.environ.get("LATTICE_POWER_W", STUDY_W))
import numpy as np                                                 # noqa: E402
from core import polarizability as PZ                              # noqa: E402

SHIFTS_NM = os.environ.get("LATTICE_SHIFTS_NM")                     # the wavelength whose light shifts of 5P relative to the depth this lattice takes (stage cause)
if SHIFTS_NM:
    _there, _here = PZ.at(float(SHIFTS_NM)), PZ.at()
    _mixed = PZ.Alpha(*[a * _here.S / _there.S for a in _there])
    PZ.at = lambda wavelength_nm=None: _mixed
from core import cloud, clouds as CL, ensemble as EN, keep, manifold as MF, optimize as O, parameters as par, trap          # noqa: E402

RESULTS, UNITS = os.path.join(HERE, "results"), os.path.join(HERE, "units")
WORKERS = int(os.environ.get("RUN_WORKERS", "10"))
CAMPAIGN = "chapter 22"
CLOUDS = ("D2 tone", "D1", "D2 stretched", "D1 stretched")
SAME_DEPTH_NM = (1064.0, 976.0, 900.0, 852.0, 820.0)               # at the power that gives the depth of 1064 nm
SAME_POWER_NM = (976.0, 852.0)                                     # at the power of the design
BEST_NM = 852.0                                                    # of the stages cause and searched
COUNT, SEARCH_COUNT = 2200, 1100
ROUNDS = int(os.environ.get("LATTICE_ROUNDS", 2))                  # of a search. The stage deeper, which starts close to its end, takes one


def power_for_depth(nm):
    """the power (W) of each lattice beam that gives the depth of the design at the wavelength nm"""
    return STUDY_W * PZ.at(STUDY_NM).S / PZ.at(nm).S


def tag():
    return "%g_%.4g" % (config.TRAP_WAVELENGTH_NM, config.TRAP_POWER_W) + ("_shifts%s" % SHIFTS_NM if SHIFTS_NM else "")


def lattice(nm, power_W, stage, names=CLOUDS, shifts_nm=None):
    """the output of a stage in a process of its own, with the lattice at this wavelength and power, and with the light shifts of 5P relative to the depth of another wavelength"""
    env = dict(os.environ, LATTICE_NM=repr(nm), LATTICE_POWER_W=repr(power_W), LATTICE_CLOUDS=json.dumps(list(names)))
    if shifts_nm:
        env["LATTICE_SHIFTS_NM"] = repr(shifts_nm)
    r = subprocess.run([sys.executable, os.path.abspath(__file__), stage], stdout=subprocess.PIPE, text=True, cwd=HERE, env=env)
    if r.returncode:
        sys.exit("the lattice at %g nm failed" % nm)
    out = json.loads(r.stdout.strip().splitlines()[-1])
    print("%g nm, %.3f W, %.0f uK, %.0f kHz  " % (nm, power_W, out["depth_uK"], out["axial_kHz"]) + "  ".join("%s %.4f +- %.4f" % (n, q["n_window"], q["sem_window"]) for n, q in out["clouds"].items()), flush=True)
    return dict(wavelength_nm=nm, power_W=power_W, **out)


def follow(pool, name, x, part):
    x = np.asarray(x, float)
    return keep.unit(UNITS, "%s_%s_%s" % (part, name.replace(" ", "_"), tag()), [x.tolist(), COUNT], lambda: CL.short(EN.evaluate(
        CL.problem(name), [x], COUNT, CAMPAIGN, pool, state=CL.home(name), numerics=dict(CL.numerics(name), batch=COUNT // 20))[0], name))


def held_case():
    with Pool(WORKERS) as pool:
        out = {n: follow(pool, n, CL.design(n), "held") for n in json.loads(os.environ["LATTICE_CLOUDS"])}
    print(json.dumps(dict(depth_uK=float(trap.depth_uK()), axial_kHz=float(trap.axial_frequency_kHz()), clouds=out)))


def held():
    rows = [dict(same="depth", **lattice(nm, power_for_depth(nm), "held_case")) for nm in SAME_DEPTH_NM]
    rows += [dict(same="power", **lattice(nm, STUDY_W, "held_case")) for nm in SAME_POWER_NM]
    O.save(RESULTS, "held.json", dict(count=COUNT, rows=rows))


def cause():
    rows = [dict(changed="the wave number alone", **lattice(BEST_NM, power_for_depth(BEST_NM), "held_case", shifts_nm=STUDY_NM)),
            dict(changed="the light shifts alone", **lattice(STUDY_NM, STUDY_W, "held_case", shifts_nm=BEST_NM))]
    O.save(RESULTS, "cause.json", dict(count=COUNT, wavelength_nm=BEST_NM, rows=rows))


START = {name: np.array(x, float) for name, x in json.loads(os.environ.get("LATTICE_START", "{}")).items()}          # the settings from which a search starts, those of the design by default


def searched_case():
    out = {}
    with Pool(WORKERS) as pool:
        for name in json.loads(os.environ["LATTICE_CLOUDS"]):
            x, quick = START.get(name, CL.design(name)), CL.problem(name, True)
            steps = np.array(CL.STEPS[CL.kind(name)], float)[:len(x)]
            q = EN.search_rounds([quick], x, steps, CL.SEARCHED[name], SEARCH_COUNT, CAMPAIGN + " search", pool, dict(EN.FAST, batch=SEARCH_COUNT // 5), ROUNDS,
                                 lambda k, compute: keep.unit(UNITS, "search_%s_%s_%d" % (name.replace(" ", "_"), tag(), k), [x.tolist(), steps.tolist()], compute),
                                 getattr(quick, "accepts", lambda y: True), state=CL.home(name))
            block = next(p for r in reversed(q["rounds"]) for p in r["points"] if np.allclose(p["x"], q["x"]))          # the same settings in the block model of the search
            out[name] = dict(x=q["x"], rounds=len(q["rounds"]), block={k: block[k] for k in ("n_window", "sem_window")}, **follow(pool, name, q["x"], "searched"))
    print(json.dumps(dict(depth_uK=float(trap.depth_uK()), axial_kHz=float(trap.axial_frequency_kHz()), clouds=out)))


def searched():
    rows = [lattice(BEST_NM, power_for_depth(BEST_NM), "searched_case", (name,)) for name in CLOUDS]
    O.save(RESULTS, "searched.json", dict(count=COUNT, search_count=SEARCH_COUNT, rows=rows))


def deeper(names=CLOUDS):
    x = {name: q["x"] for r in O.load(RESULTS, "searched.json")["rows"] for name, q in r["clouds"].items()}
    os.environ.update(LATTICE_START=json.dumps(x), LATTICE_ROUNDS="1")
    rows = [lattice(BEST_NM, STUDY_W, "searched_case", (name,)) for name in names]
    O.save(RESULTS, "deeper.json", dict(count=COUNT, search_count=SEARCH_COUNT, rows=rows))


RADII_UM, REST_LEVELS = (0.0, 3.0, 6.0, 9.0, 11.0, 12.5, 14.0, 15.5, 17.0), 14


def _rest(job):
    """<n> after 10 ms of an atom at rest"""
    name, x, r_um = job
    p = CL.problem(name)
    site = cloud.Site(p, r_um)
    L = site.build(p.settings(np.array(x, float)), min(REST_LEVELS, site.N), 4)
    return MF.occupation(L, L.evolve_quick(site._model.start(L, par.STARTS["default"][1], state=CL.home(name)), 1e4, order=8, tol=1e-8))


def rest_case():
    name = json.loads(os.environ["LATTICE_CLOUDS"])[0]
    x = START.get(name, CL.design(name)).tolist()
    with Pool(min(WORKERS, len(RADII_UM))) as pool:
        n = keep.unit(UNITS, "rest_%s_%s_%.0f" % (name.replace(" ", "_"), tag(), x[2]), [x, list(RADII_UM), REST_LEVELS], lambda: pool.map(_rest, [(name, x, r) for r in RADII_UM], chunksize=1))
    print(json.dumps(dict(x=x, r_um=list(RADII_UM), n=n)))


def rest(name="D2 tone"):
    best = next(r["clouds"][name]["x"] for r in O.load(RESULTS, "searched.json")["rows"] if name in r["clouds"])
    rows = []
    for nm, x, label in ((STUDY_NM, None, "1064 nm"), (BEST_NM, None, "852 nm, settings of 1064 nm"), (BEST_NM, best, "852 nm, searched again")):
        os.environ["LATTICE_START"] = json.dumps({name: x} if x else {})
        r = subprocess.run([sys.executable, os.path.abspath(__file__), "rest_case"], stdout=subprocess.PIPE, text=True, cwd=HERE,
                           env=dict(os.environ, LATTICE_NM=repr(nm), LATTICE_POWER_W=repr(power_for_depth(nm)), LATTICE_CLOUDS=json.dumps([name])))
        if r.returncode:
            sys.exit("the atoms at rest at %g nm failed" % nm)
        rows.append(dict(label=label, wavelength_nm=nm, **json.loads(r.stdout.strip().splitlines()[-1])))
        print(label, ["%.1f: %.3f" % (a, b) for a, b in zip(rows[-1]["r_um"], rows[-1]["n"])], flush=True)
    O.save(RESULTS, "rest.json", dict(cloud=name, levels=REST_LEVELS, rows=rows))


def headline():
    """the clock pair in the light of one EOM at the wavelength BEST_NM and the depth of the study, with every setting optimized there (chapter 28), for the map of the chapters"""
    rows = [r for r in O.load(os.path.join(os.path.dirname(HERE), "28_lattice_map", "results"), "equal.json")["rows"] if (r["name"], r["wavelength_nm"]) == ("D2 clock, EOM", BEST_NM)]
    q = min(rows, key=lambda r: abs(r["depth_uK"] - trap.depth_uK()))
    O.save(RESULTS, "headline.json", dict(n_window=q["n_window"], sem=q["sem_window"], P0_10ms=q["P0"], label="%%s at %.0f nm" % BEST_NM, start="default", what="D2 line, clock pair with one EOM, in a lattice at %.0f nm with the depth of the study, every setting optimized" % BEST_NM))


STAGES = dict(held=held, cause=cause, searched=searched, deeper=deeper, rest=rest, headline=headline)

if __name__ == "__main__":
    if sys.argv[1:] in (["-h"], ["--help"]):
        sys.exit(print(__doc__))
    if sys.argv[1:] in (["held_case"], ["searched_case"], ["rest_case"]):
        dict(held_case=held_case, searched_case=searched_case, rest_case=rest_case)[sys.argv[1]]()
    else:
        for name in sys.argv[1:] or list(STAGES):
            print(name, flush=True)
            STAGES[name]()
