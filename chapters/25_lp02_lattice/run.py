"""The computations of chapter 25. Each stage writes a file in results/, which plots.py and checks.py read:

    python run.py light         results/light.json     the clouds of the clock pair on both lines with the cooling light in LP01 modes of several radii, over the lattice of the study
    python run.py lobe          results/lobe.json      the clouds in the lobe of a lattice in the LP02 mode, as deep on the axis as that of the study and at its power: atoms at rest across the
                                                         lobe with the settings of the study and with the best ones for them, then the moving cloud with its settings searched from there
    python run.py later         results/later.json     the clock pair in the light of one EOM with every setting free, in this lobe and in the lattice of the study
    python run.py held          results/held.json      the cloud of the design of chapter 13 in the lobe as deep as the lattice of the study, with its settings in the LP01 lattice
    python run.py shared        results/shared.json    the cloud of the design of chapter 13 in the lobe with several atoms in each site
    python run.py scan          results/scan.json      atoms at rest across the lobe against the offset of the light shift, for three two-photon detunings
    python run.py ring          results/ring.json      an atom at rest in the ring of this LP02 lattice, with the settings of the cloud in the lobe
    python run.py admixture     results/admixture.json the clouds in the shallower lobe with a part of the lattice left in the LP01 mode
    python run.py higher        results/higher.json    the cloud of the design of chapter 13 with a part of the lattice in the LP03 mode
    python run.py plate         results/plate.json     the same cloud in the lattice that a phase step alone launches, with every mode LP0m that it excites
    python run.py headline      results/headline.json  the cloud of the design of chapter 13 in this lattice, for the first page

The LP02 mode is FIELD^2 times as intense on the axis as the LP01 mode of the same power (core.modes), so that a lattice of the depth of the study needs less power by this factor. Every
lattice of another depth has processes of its own, whose config.py holds the power of the LP01 lattice as deep on the axis. A stage runs for one cloud as lobe:D2_tone. RUN_WORKERS sets
the number of processes (default 10). Every part is stored in units/ and read back by a run that was stopped."""
import json
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import subprocess
import sys
from functools import partial
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
import config                                                      # noqa: E402

STUDY_W = config.TRAP_POWER_W
config.TRAP_POWER_W = float(os.environ.get("LATTICE_POWER_W", STUDY_W))            # of the LP01 lattice as deep on the axis as that of this process
import numpy as np                                                 # noqa: E402
from scipy.integrate import trapezoid                              # noqa: E402
from scipy.optimize import brentq                                  # noqa: E402
from scipy.special import j0, j1, jn_zeros                         # noqa: E402
from core import cloud, clouds as CL, ensemble as EN, keep, manifold as MF, modes as M, optimize as O, parameters as par, trap          # noqa: E402
from core.collisions import Partners                               # noqa: E402

RESULTS, UNITS = os.path.join(HERE, "results"), os.path.join(HERE, "units")
WORKERS = int(os.environ.get("RUN_WORKERS", "10"))
CAMPAIGN = "chapter 25"
CLOUDS = ("D2 tone", "D1", "D2 stretched", "D1 stretched")
CLOCKS = ("D2 tone", "D1")                                         # of the stage light
WHOLE = ("D2 stretched",)                                          # clouds whose settings are searched in the model with every coherence: the atoms at rest at the field of the study, where
                                                                   # the block model holds, and then the moving cloud with every setting
RADII_UM = (17.0, 18.0, 19.0, 20.0, 21.0, 27.0)                    # of the mode of the cooling light. The last one is 2^1/2 times that of the lattice
BRIGHTER = M.FIELD ** 2                                            # the LP02 mode over the LP01 mode on the axis, at the same power
LATTICES = {"depth": STUDY_W, "power": STUDY_W * BRIGHTER}         # the lobe as deep as the lattice of the study, and with its power: the power of the LP01 lattice as deep on the axis
SHARES = (0.01, 0.03, 0.1)                                         # of the power of the lattice beams left in the LP01 mode
COUNT, SEARCH_COUNT, BATCHES, SEARCH_BATCHES, ROUNDS = 2200, 1100, 10, 5, 2
REST_NODES, REST_LEVELS, REST_ROUNDS = 6, 10, 9                    # of the atoms at rest: their distances from the axis, their axial levels and the rounds of their search


def lobe(share=0.0, phase=0.0):
    """the lobe of an LP02 lattice whose pure mode is as deep on the axis as the lattice of this process, with a share of its power left in the LP01 mode"""
    light = M.Two(1.0 - share, phase, 1 / BRIGHTER)
    return M.Part(light, 0.0, M.node_um(light))


def mode(radius_um):
    """the LP01 mode of this 1/e^2 radius, as intense on the axis as that of the study"""
    return M.Fundamental(trap.core_radius_um() * radius_um / trap.MODE_RADIUS_UM) if radius_um != trap.MODE_RADIUS_UM else 0.0


def follow(name, x, points, pool, part, count=COUNT):
    """the clouds of points, each (light of the lattice, light of the cooling beams), at the settings x in the model of the final clouds"""
    p, x = CL.problem(name), np.asarray(x, float)
    return keep.unit(UNITS, "%s_%s_%.4g" % (part, name.replace(" ", "_"), config.TRAP_POWER_W), [x.tolist(), [[repr(a), repr(b)] for a, b in points], count], lambda: [
        dict(CL.short(s, name), by_phase=s["by_phase"]) for s in M.evaluate([(p, x, a, b) for a, b in points], count, CAMPAIGN, pool, CL.numerics(name), BATCHES, CL.home(name))])


def say(name, label, s):
    print("%-13s %-30s <n> = %.4f +- %.4f, lost %.3f" % (name, label, s["n_window"], s["sem_window"], s["lost_10ms"]), flush=True)


def light(names=CLOCKS):
    out = {}
    with Pool(WORKERS) as pool:
        for name in names:
            res = follow(name, CL.design(name), [(0.0, mode(w)) for w in RADII_UM], pool, "light")
            out[name] = [dict(radius_um=w, **s) for w, s in zip(RADII_UM, res)]
            for w, s in zip(RADII_UM, res):
                say(name, "cooling light of %g um" % w, s)
    save("light.json", out)


# the lobe of the LP02 lattice ----------------------------------------------------------------------------------------------------------------------
def radii(T_uK=par.STARTS["default"][0]):
    """distances from the axis (um) that share the thermal atoms of the lobe, with their weights: Gauss-Legendre points of their cumulative distribution"""
    there = lobe()
    r = np.linspace(0.0, M.cut_radius_um(there), 4001)
    c = np.cumsum(r * np.exp(-trap.depth_uK() * (1 - there.profile(r)) / T_uK))
    x, w = np.polynomial.legendre.leggauss(REST_NODES)
    return np.interp(0.5 * (x + 1), c / c[-1], r), 0.5 * w


def _rest(job):
    """<n> after 10 ms of an atom at rest in the lobe, in the block model"""
    name, x, r = job
    p = CL.problem(name, True)
    with M.guided(lobe(), M.Two()):
        site = cloud.Site(p, r)
        try:
            L = site.build(p.settings(np.array(x, float)), min(REST_LEVELS, site.N), 4)
            return min(5.0, float(MF.occupation(L, L.evolve_quick(site._model.start(L, par.STARTS["default"][1], state=CL.home(name)), 1e4, order=8, tol=1e-6))))
        except ValueError:                                         # settings that the model refuses
            return 5.0


def rest(name, x, pool):
    """a search of the settings that cool the atoms at rest best, from x: every round moves to the best of the neighbors and of the joint step, or halves the steps"""
    (r, w), quick, searched = radii(), CL.problem(name, True), [i for i in CL.SEARCHED[name] if name not in WHOLE or i < 4]
    accepts, h = getattr(quick, "accepts", lambda y: True), np.array(CL.STEPS[CL.kind(name)], float)[:len(x)]
    least = h / 5
    h[2] *= 2
    many = lambda X: np.array(pool.map(_rest, [(name, list(y), float(q)) for y in X for q in r], chunksize=1)).reshape(len(X), -1)
    x = np.array(x, float)
    first = many([x])[0]
    best, path = float(first @ w), [float(first @ w)]
    for _ in range(REST_ROUNDS):
        near = [(i, quick.clip(x + s * h[i] * np.eye(len(x))[i])) for i in searched for s in (-1, 1)]
        near = [(i, y) for i, y in near if accepts(y)]
        value = many([y for _, y in near]) @ w
        step = np.zeros(len(x))
        for i in searched:
            mine = [(v, y[i] - x[i]) for (j, y), v in zip(near, value) if j == i and v < best]
            step[i] = min(mine)[1] if mine else 0.0
        points = [y for _, y in near]
        joint = [y for y in (quick.clip(x + a * step) for a in (1.0, 0.5)) if step.any() and accepts(y)]
        if joint:
            points, value = points + joint, np.concatenate([value, many(joint) @ w])
        k = int(np.argmin(value))
        if value[k] < 0.985 * best:
            x, best = points[k], float(value[k])
        else:
            h = h / 2
        path.append(best)
        if np.all(h[searched] < least[searched]):
            break
    return dict(x=x.tolist(), r_um=r.tolist(), weights=w.tolist(), n_before=first.tolist(), n=many([x])[0].tolist(), path=path)


def lobe_case():
    """one cloud in the lobe of the LP02 lattice of this process"""
    name = os.environ["LATTICE_CLOUD"]
    x0, quick, there = CL.design(name), CL.problem(name, name not in WHOLE), lobe()
    steps, tag = np.array(CL.STEPS[CL.kind(name)], float)[:len(x0)], "%s_%.4g" % (name.replace(" ", "_"), config.TRAP_POWER_W)
    with Pool(WORKERS) as pool:
        still = keep.unit(UNITS, "rest_" + tag, [x0.tolist(), repr(there)], lambda: rest(name, x0, pool))

        def evaluate(points, numerics):
            res = M.evaluate([(p, y, there, 0.0) for p, y in points], SEARCH_COUNT, CAMPAIGN + " search", pool, numerics, 1 if name in WHOLE else SEARCH_BATCHES, CL.home(name), keep=True)          # the sites of this model take a minute each
            return [(a, c) for a, _, c in res], res[0][1]
        q = EN.search_rounds([quick], still["x"], steps, CL.SEARCHED[name], SEARCH_COUNT, CAMPAIGN + " search", pool, dict(EN.FAST, levels=CL.numerics(name)["levels"]), ROUNDS,
                             lambda k, compute: keep.unit(UNITS, "search_%s_%d" % (tag, k), [still["x"], steps.tolist(), repr(there)], compute),
                             getattr(quick, "accepts", lambda y: True), state=CL.home(name), evaluate_with=evaluate)
        end = follow(name, q["x"], [(there, 0.0)], pool, "lobe")[0]
    print(json.dumps(dict(depth_uK=float(trap.depth_uK()), axial_kHz=float(trap.axial_frequency_kHz()), power_W=config.TRAP_POWER_W / BRIGHTER, rest=still, x=q["x"],
                          rounds=[q["rounds"][0]["points"][0]["n_window"]] + [r["points"][r["best"]]["n_window"] for r in q["rounds"]], cloud=end)))


def separate(stage, name, axis_W):
    """the output of a stage for one cloud in a process whose lattice is as deep on the axis as an LP01 lattice of axis_W"""
    r = subprocess.run([sys.executable, os.path.abspath(__file__), stage], stdout=subprocess.PIPE, text=True, cwd=HERE, env=dict(os.environ, LATTICE_POWER_W=repr(axis_W), LATTICE_CLOUD=name))
    if r.returncode:
        sys.exit("%s at %g W failed" % (name, axis_W))
    return json.loads(r.stdout.strip().splitlines()[-1])


def in_lobe(names=CLOUDS):
    out = {}
    for name in names:
        out[name] = {}
        for same, axis_W in LATTICES.items():
            if name in WHOLE and same == "power":                  # a deeper lattice mixes the excited sublevels of the D2 line more (chapter 16)
                continue
            q = out[name][same] = separate("lobe_case", name, axis_W)
            print("%-13s same %s, atoms at rest %.4f, then %.4f, rounds %s" % (name, same, q["rest"]["path"][0], q["rest"]["path"][-1], np.round(q["rounds"], 4).tolist()), flush=True)
            say(name, "LP02, %.3f W" % q["power_W"], q["cloud"])
            print("   ", np.round(CL.design(name), 3).tolist(), np.round(q["x"], 3).tolist(), flush=True)
    save("lobe.json", out)


FREE, LATER_ROUNDS = (0, 1, 2, 3, 4, 6, 7, 8), 4                  # of the stage later: every setting but the returned light, and the rounds of its search
MORE_MHZ = (-241.0, -267.0)                                        # the shifts of the AOM that its starts from the settings of the lobe take


def later(name="D2 tone"):
    """the clock pair in the light of one EOM with every setting of its light and its field free, in the lobe as deep as the lattice of the study and in that lattice itself, each searched in the whole model from the same kinds of start"""
    from core import optima as OP
    whole, there, out = "D2 clock, EOM", lobe(), {}
    p = OP.point(whole, OP.KNOWN[whole][0])[0]
    known = [OP.point(whole, y)[1] for y in OP.KNOWN[whole]]
    own = np.array(O.load(RESULTS, "lobe.json")["clouds"][name]["depth"]["x"], float)
    steps, accepts = np.array(CL.STEPS["clock"], float)[:len(own)], getattr(p, "accepts", lambda y: True)
    with Pool(WORKERS) as pool:
        for place, light in (("lobe", there), ("study", 0.0)):
            starts = known + ([np.concatenate([own[:4], [f], own[5:]]) for f in MORE_MHZ] if place == "lobe" else [])
            starts = [y for y in map(p.clip, starts) if accepts(y)]

            def evaluate(points, numerics):
                res = M.evaluate([(q, y, light, 0.0) for q, y in points], SEARCH_COUNT, CAMPAIGN + " later", pool, numerics, SEARCH_BATCHES, CL.home(name), keep=True)
                return [(a, c) for a, _, c in res], res[0][1]
            tried = keep.unit(UNITS, "later_starts_" + place, [[list(map(float, y)) for y in starts], repr(light), SEARCH_COUNT], lambda: [
                s["n_window"] for s in M.evaluate([(p, y, light, 0.0) for y in starts], SEARCH_COUNT, CAMPAIGN + " later", pool, CL.numerics(name), SEARCH_BATCHES, CL.home(name))])
            print(place, "starts", np.round(tried, 4).tolist(), flush=True)
            x0 = starts[int(np.argmin(tried))]
            q = EN.search_rounds([p], x0, steps, FREE, SEARCH_COUNT, CAMPAIGN + " later", pool, CL.numerics(name), LATER_ROUNDS,
                                 lambda k, compute: keep.unit(UNITS, "later_%s_%d" % (place, k), [list(map(float, x0)), steps.tolist(), repr(light)], compute), accepts, state=CL.home(name), evaluate_with=evaluate)
            end = keep.unit(UNITS, "later_cloud_" + place, [q["x"], repr(light), COUNT], lambda: CL.short(M.evaluate([(p, np.array(q["x"]), light, 0.0)], COUNT, CAMPAIGN, pool, CL.numerics(name), BATCHES, CL.home(name))[0], name))
            out[place] = dict(starts=tried, x=q["x"], rounds=[q["rounds"][0]["points"][0]["n_window"]] + [r["points"][r["best"]]["n_window"] for r in q["rounds"]], cloud=end)
            say(name, place, end)
            print("   ", np.round(q["x"], 3).tolist(), np.round(out[place]["rounds"], 4).tolist(), flush=True)
    O.save(RESULTS, "later.json", dict(count=COUNT, power_W=STUDY_W / BRIGHTER, **out))


def held(name="D2 tone"):
    with Pool(WORKERS) as pool:
        s = follow(name, CL.design(name), [(lobe(), 0.0)], pool, "held")[0]
    O.save(RESULTS, "held.json", dict(count=COUNT, cloud=name, **s))
    say(name, "settings of the LP01 lattice", s)


PARTNERS = (1.4, 5.0)                                              # the mean number of partners in a cloud of 10^4 atoms as long as the molasses, and more


def shared(name="D2 tone"):
    """the cloud in the lobe as deep as the lattice of the study, with partners that are thermal in the lobe (core.collisions)"""
    x, there, rows = O.load(RESULTS, "lobe.json")["clouds"][name]["depth"]["x"], lobe(), []
    with Pool(WORKERS) as pool:
        for number in PARTNERS:
            p = CL.problem(name)
            p.partners = partial(Partners, number)
            s = keep.unit(UNITS, "shared_%g" % number, [x, number, COUNT], lambda: CL.short(M.evaluate([(p, np.array(x), there, 0.0)], COUNT, CAMPAIGN, pool, CL.numerics(name), BATCHES, CL.home(name))[0], name))
            rows.append(dict(partners=number, **s))
            say(name, "%g partners" % number, s)
    O.save(RESULTS, "shared.json", dict(count=COUNT, cloud=name, rows=rows))


SCAN_KHZ, SCAN_DELTA_KHZ = (-60.0, -40.0, -20.0, 0.0, 20.0, 40.0), (4.0, 65.0, 127.0)


def scan(name="D2 tone"):
    """atoms at rest across the lobe as deep as the lattice of the study, with the settings of its cloud, against the offset epsilon at three two-photon detunings"""
    x = O.load(RESULTS, "lobe.json")["clouds"][name]["depth"]["x"]
    r, w = radii()
    with Pool(WORKERS) as pool:
        n = keep.unit(UNITS, "scan", [x, SCAN_KHZ, SCAN_DELTA_KHZ], lambda: np.array(pool.map(_rest, [(name, [*x[:2], e, d, *x[4:]], float(q)) for d in SCAN_DELTA_KHZ for e in SCAN_KHZ for q in r],
                                                                                         chunksize=1)).reshape(len(SCAN_DELTA_KHZ), len(SCAN_KHZ), -1).tolist())
    O.save(RESULTS, "scan.json", dict(cloud=name, epsilon_kHz=SCAN_KHZ, delta_eff_kHz=SCAN_DELTA_KHZ, r_um=r.tolist(), weights=w.tolist(), n=n))
    for d, row in zip(SCAN_DELTA_KHZ, np.array(n)):
        print("delta_eff %+.0f kHz: " % d + "  ".join("%+.0f: %.3f" % q for q in zip(SCAN_KHZ, row @ w)), flush=True)


def ring(name="D2 tone"):
    """<n> after 10 ms of an atom at rest where the ring of the LP02 lattice as deep as that of the study is brightest, in the block model"""
    x, light, p = O.load(RESULTS, "lobe.json")["clouds"][name]["depth"]["x"], M.Two(1.0, 0.0, 1 / BRIGHTER), CL.problem(name, True)
    r = np.linspace(M.node_um(light), trap.core_radius_um(), 4001)
    r_um = float(r[np.argmax(light.profile(r))])
    with M.guided(light, M.Two()):
        site = cloud.Site(p, r_um)
        L = site.build(p.settings(np.array(x, float)), min(12, site.N), 4)
        n = float(MF.occupation(L, L.evolve_quick(site._model.start(L, par.STARTS["default"][1], state=CL.home(name)), 1e4, order=8, tol=1e-6)))
    O.save(RESULTS, "ring.json", dict(cloud=name, r_um=r_um, depth=float(light.profile(r_um)), n=n))
    print("%s in the ring at %.1f um: <n> = %.2f" % (name, r_um, n), flush=True)


def mixed(name, x, lights, pool):
    """the cloud with a share of its atoms in each of these lattices"""
    parts = M.evaluate([(CL.problem(name), np.array(x), a, 0.0) for a in lights], COUNT // len(lights), CAMPAIGN, pool, CL.numerics(name), 1, CL.home(name))
    n = np.array([q["n_window"] for q in parts])
    return dict(n_window=float(n.mean()), sem_window=float(np.mean([q["sem_window"] for q in parts])), by_phase=n.tolist(), lost_10ms=float(np.mean([q["lost_10ms"] for q in parts])),
                depth=[float(a.profile(0.0)) for a in lights])


def admixture(names=CLOUDS):
    out = {}
    with Pool(WORKERS) as pool:
        for name in names:
            x, out[name] = O.load(RESULTS, "lobe.json")["clouds"][name]["depth"]["x"], []
            for share in SHARES:                                   # the atoms sit evenly at every phase of the two modes, which beat along the fiber
                lights = [lobe(share, phase) for phase, _ in M.phases(BATCHES)]
                q = keep.unit(UNITS, "mixed_%s_%g" % (name.replace(" ", "_"), share), [x, share, COUNT], lambda: mixed(name, x, lights, pool))
                out[name].append(dict(share=share, **q))
                say(name, "%g percent in LP01" % (100 * share), q)
    save("admixture.json", out)


# the light of a phase step alone ---------------------------------------------------------------------------------------------------------------------
WAIST_UM, MODES, PLATE_SETS = 20.2, 7, 20                          # the beam with the most light in LP02 behind the step, the modes LP0m that it excites, and the sets of their phases


def plate_shares(waist_um=WAIST_UM, modes=MODES):
    """the power of a centered Gaussian beam that enters each mode LP0m behind a phase step of half a wave at the radius that sends nothing into LP01, and that radius (um)"""
    a = trap.core_radius_um()
    r, u = np.linspace(0.0, a, 20001), jn_zeros(0, modes)
    inside = lambda f: float(trapezoid(f * r, r))
    g = np.exp(-(r / waist_um) ** 2)
    step = brentq(lambda q: inside(g * np.where(r < q, 1.0, -1.0) * j0(u[0] * r / a)), 0.1 * a, 0.95 * a, xtol=1e-6)
    f = g * np.where(r < step, 1.0, -1.0)
    return [inside(f * j0(q * r / a)) ** 2 / (0.25 * waist_um ** 2 * inside(j0(q * r / a) ** 2)) for q in u], step


def plate_light(phases):
    """the lobe of the lattice behind the step, whose LP02 part alone is as deep on the axis as the lattice of the study. phases are those of the modes against LP02 at one site"""
    share, u = np.array(plate_shares()[0]), jn_zeros(0, MODES)
    each = np.sqrt(np.maximum(share, 0.0) / share[1]) * np.abs(j1(u[1]) / j1(u))          # on the axis, over LP02
    light = M.Several(tuple(complex(q) for q in each * np.exp(1j * np.where(np.arange(MODES) == 1, 0.0, phases))))
    return M.Part(light, 0.0, M.node_um(light))


def plate(name="D2 tone"):
    """the cloud in the lattice that a phase step alone launches: the atoms sit at sites where the modes have random phases, since each beats with LP02 over another length"""
    x, rng = O.load(RESULTS, "lobe.json")["clouds"][name]["depth"]["x"], np.random.default_rng(25)
    lights = [plate_light(2 * np.pi * rng.random(MODES)) for _ in range(PLATE_SETS)]
    with Pool(WORKERS) as pool:
        q = keep.unit(UNITS, "plate_%s" % name.replace(" ", "_"), [x, WAIST_UM, MODES, PLATE_SETS, COUNT], lambda: mixed(name, x, lights, pool))
    share, step = plate_shares()
    O.save(RESULTS, "plate.json", dict(count=COUNT, cloud=name, waist_um=WAIST_UM, step_um=step, shares=share, **q))
    say(name, "phase step alone", q)
    print("shares (%):", np.round(100 * np.array(share), 2).tolist(), "depth on the axis %.2f to %.2f" % (min(q["depth"]), max(q["depth"])), flush=True)


HIGHER = (0.01, 0.03)                                              # of the power of the lattice beams in the LP03 mode


def higher(name="D2 tone"):
    """the cloud in the shallower lobe with a part of the lattice in the LP03 mode, whose field on the axis is stronger than that of LP02"""
    x, u, rows = O.load(RESULTS, "lobe.json")["clouds"][name]["depth"]["x"], jn_zeros(0, 3), []
    with Pool(WORKERS) as pool:
        for share in HIGHER:
            lights = []
            for phase, _ in M.phases(BATCHES):
                light = M.Several((0.0, complex(np.sqrt(1 - share)), complex(np.sqrt(share) * abs(j1(u[1]) / j1(u[2])) * np.exp(1j * phase))))
                lights.append(M.Part(light, 0.0, M.node_um(light)))
            q = keep.unit(UNITS, "higher_%s_%g" % (name.replace(" ", "_"), share), [x, share, COUNT], lambda: mixed(name, x, lights, pool))
            rows.append(dict(share=share, **q))
            say(name, "%g percent in LP03" % (100 * share), q)
    O.save(RESULTS, "higher.json", dict(count=COUNT, cloud=name, rows=rows))


def save(name, out):
    """writes the clouds out into results/NAME beside those that this run did not compute"""
    before = O.load(RESULTS, name)["clouds"] if os.path.exists(os.path.join(RESULTS, name)) else {}
    O.save(RESULTS, name, dict(count=COUNT, batches=BATCHES, clouds={**before, **out}))


def headline():
    q = O.load(RESULTS, "later.json")
    c = q["lobe"]["cloud"]
    O.save(RESULTS, "headline.json", dict(n_window=c["n_window"], sem=c["sem_window"], P0_10ms=c["P0"], label="%s in LP$_{02}$", start="default", what="D2 line, clock pair with one EOM, in the lobe of a lattice in the LP02 mode, every setting optimized",
                                          study=q["study"]["cloud"]["n_window"], power_W=q["power_W"]))


STAGES = dict(light=light, lobe=in_lobe, later=later, held=held, shared=shared, scan=scan, ring=ring, admixture=admixture, higher=higher, plate=plate, headline=headline)

if __name__ == "__main__":
    if sys.argv[1:] in (["-h"], ["--help"]):
        sys.exit(print(__doc__))
    if sys.argv[1:] == ["lobe_case"]:
        lobe_case()
    else:
        for name in sys.argv[1:] or list(STAGES):
            print(name, flush=True)
            if ":" in name:
                name, arg = name.split(":")
                STAGES[name]((arg.replace("_", " "),))
            else:
                STAGES[name]()
