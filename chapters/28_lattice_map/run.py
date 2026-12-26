"""The computations of chapter 28. Each stage writes a file in results/, which plots.py and checks.py read:

    python run.py optima        results/optima.json    the lowest estimate of every configuration of core.optima in each lattice of the curves, with its settings
    python run.py polish        results/optima.json    further searches at 1064 nm, from the best settings of all the lattices
    python run.py wander        results/optima.json    searches at 1064 nm from many settings drawn about the known ones
    python run.py chart         results/optima.json    the further lattices of the map of both pairs in the light of an EOM
    python run.py equal         results/equal.json     the clouds at these settings
    python run.py held          results/held.json      the clouds of the study in other lattices, while every tone keeps its frequency and its power
    python run.py design        results/held.json      the same for the design to build now, at its settings of chapter 13
    python run.py pulses        results/pulses.json    the Raman pulses of chapter 36 in the same lattices, searched and held
    python run.py causes        results/causes.json    the estimate with the tones held, when only the axial frequency or only the lines follow the depth
    python run.py photons       results/photons.json   the four clouds of core.clouds at 1064 nm and at 852 nm, with the photons of the lattice at their rate and many times more often
    python run.py numerics      results/numerics.json  the two designs of the D2 line with the radii and the time step of this chapter and with those of the others
    python run.py anchors       results/anchors.json   the settings of these four clouds searched with trajectories in the lattices of ANCHORS
    python run.py lattices      results/lattices.json  the clouds of these four in every lattice of a map, with the settings between those of the anchors and with those of the nearest one
    python run.py scalar        results/scalar.json    the clock pair of the D2 line with the light optimized again at each depth at 1064 nm, without the tensor part of the light shift of 5P3/2
    python run.py spread        results/spread.json    three schemes at two depths from clouds that fill the core as at the other depth, with the light optimized for them
    python run.py longer        results/longer.json    the clouds that still cool after 10 ms, for 50 ms
    python run.py carried       results/carried.json   the atoms that the transport of chapter 20 brings into the core in some of the lattices
    python run.py headline      results/headline.json  the cloud that the first page quotes

A cloud in a lattice is one job of core.lattices.farm, on one core. The atoms start at 200/30 uK, or at the temperatures that START_UK names, for which the files carry them in their names.
Every search and every cloud is stored in units/ and read back by a run that was stopped. A stage runs for one cloud as lattices:D2_tone. RUN_WORKERS sets the number of processes
(default 10)."""
import json
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
import config                                                      # noqa: E402
from core import lattices                                          # noqa: E402

STUDY_NM, STUDY_W, STUDY_UK = config.TRAP_WAVELENGTH_NM, config.TRAP_POWER_W, "200/30"
lattices.enter(config)
import numpy as np                                                 # noqa: E402
from core import cloud, clouds as CL, ensemble as EN, keep, optimize as O, polarizability as PZ, stretched as ST, trap          # noqa: E402

RESULTS, UNITS = os.path.join(HERE, "results"), os.path.join(HERE, "units")
WORKERS = int(os.environ.get("RUN_WORKERS", "10"))
CAMPAIGN = "chapter 28"
CLOUDS = ("D2 tone", "D1", "D2 stretched", "D1 stretched")
QUEUE = ("D2 stretched", "D1 stretched", "D1", "D2 tone")               # the order of the jobs, the longest searches first
START = os.environ.get(lattices.START, STUDY_UK)
TAG = "" if START == STUDY_UK else "_" + START.replace("/", "_")
WAVELENGTHS_NM = (810.0, 830.0, 852.0, 900.0, 976.0, 1064.0)
POWERS_W = (0.0625, 0.125, 0.25, 0.5, 1.0, 2.0)
DEPTHS_UK = (120.0, 2300.0)                                        # the map leaves out the lattices outside these depths
ANCHORS = tuple((nm, W) for nm, powers in ((1064.0, (0.125, 0.5, 2.0)), (900.0, (0.0625, 0.25, 1.0)), (830.0, (0.0625, 0.25))) for W in powers)
COUNT, SEARCH_COUNT, ROUNDS, WHOLE_ROUNDS = 1100, 600, 3, 2           # atoms of a cloud and of a search, and rounds of a search in the block model and with every coherence
GAIN, MOST_ROUNDS = 0.2, 5                                         # a search goes on, up to MOST_ROUNDS, while its last round lowers <n> by more than this part
ONE_ROUND = (("D2 tone", 1064.0, 2.0),)                            # the one search of a single round, which takes more than an hour on three cores and ends at <n> above 0.1. The maps from
                                                                   # the other starts take its settings as they are
WHOLE = {"clock": (0, 1, 2, 3, 6), "stretched": (0, 1, 2, 3)}        # the settings searched with every coherence
STUDY_KHZ, FULL_UK = 301.0, 800.0                                  # the axial frequency of the study, which scales the steps, and the depth above which the search of the clock pair on the
                                                                   # D2 line holds the whole tensor light shift. That of the stretched pair on this line always holds every coherence
SHALLOW_UK, DEEP_UK = 520.0, 2000.0                                # outside these depths the search of the stretched pair of the D2 line keeps the detuning of its start (scaled). Below the
                                                                   # first one it starts from the settings that chapter 17 found at 1064 nm and SHALLOW_W per beam
SHALLOW_W = 0.25
COARSE = dict(nodes=24, step_us=4.0)                               # the radii and the time step, half as fine as those of the other chapters. checks.py compares the two
FIELD_STEP_G = 1.0                                                 # of the clock pair on the D2 line, whose field the search moves in deep lattices


def depth_uK(nm, power_W):
    """the depth of a lattice on the axis, from that of the lattice of this process"""
    return trap.depth_uK() * power_W / config.TRAP_POWER_W * PZ.at(nm).S / PZ.at(config.TRAP_WAVELENGTH_NM).S


def shown():
    return [(nm, W) for nm in WAVELENGTHS_NM for W in POWERS_W if DEPTHS_UK[0] <= depth_uK(nm, W) <= DEPTHS_UK[1]]


# one cloud in the lattice of this process -----------------------------------------------------------------------------------------------------------
def numerics(name, count, **more):
    """the parameters of the trajectories, with the axial levels that hold all but one percent of the start"""
    kT = config.STARTS["default"][1] * 0.0208366 / (1e-3 * trap.axial_frequency_kHz())
    return dict(CL.numerics(name), levels=int(np.clip(np.ceil(4.6 * kT) + 1, 14, 24)), batch=4000, **more)


def tag(name):
    return "%s_%g_%g%s" % (name.replace(" ", "_"), config.TRAP_WAVELENGTH_NM, config.TRAP_POWER_W, TAG)


def search(name, x, rounds, count):
    """rounds of the search of the moving cloud from the settings x, with steps that follow the axial frequency"""
    x, grow = np.array(x, float), trap.axial_frequency_kHz() / STUDY_KHZ
    deep = trap.depth_uK() > FULL_UK
    whole = CL.line(name) == "D2" and (deep or CL.kind(name) == "stretched")
    p, steps, searched = CL.problem(name, not whole), np.array(CL.STEPS[CL.kind(name)], float)[:len(x)], CL.SEARCHED[name]
    steps[2:4] *= grow
    p.lower, p.upper = list(p.lower), list(p.upper)
    for i in (2, 3):
        p.lower[i], p.upper[i] = p.lower[i] * max(1.0, grow), p.upper[i] * max(1.0, grow)
    if whole:
        searched, rounds = WHOLE[CL.kind(name)], min(rounds, WHOLE_ROUNDS)
    if name == "D2 tone" and deep:
        steps[6] = FIELD_STEP_G
    x = allowed(p, p.clip(x))
    run = lambda limit: EN.search_rounds([p], x, steps, searched, count, CAMPAIGN + " search", lattices.Serial(), dict(numerics(name, count), **COARSE), limit,
                                         lambda k, compute: keep.unit(UNITS, "search_%s_%d" % (tag(name), k), [x.tolist(), steps.tolist(), count, bool(whole)], compute),
                                         getattr(p, "accepts", lambda y: True), state=CL.home(name))
    most = 1 if (name, config.TRAP_WAVELENGTH_NM, config.TRAP_POWER_W) in ONE_ROUND else MOST_ROUNDS
    rounds = min(rounds, most)
    r = run(rounds)
    while rounds <= len(r["rounds"]) < most and -r["rounds"][-1]["difference"] > GAIN * r["rounds"][-1]["points"][0]["n_window"]:
        rounds = len(r["rounds"]) + 1
        r = run(rounds)
    return r


def allowed(p, x):
    """the settings x with the shift f_A of the acousto-optic modulator moved, in steps of 10 MHz, until no two tones that the model holds incoherent come near a two-photon resonance"""
    accepts = getattr(p, "accepts", lambda y: True)
    for k in range(12):
        y = np.array(x, float)
        y[4] -= 10.0 * k
        if accepts(y):
            return y
    raise ValueError("no shift f_A keeps the tones apart at %s" % np.round(x, 3).tolist())


def unmixed(name):
    """the problem of a cloud of the D2 line whose excited sublevels keep the part of the tensor light shift that is diagonal in them, with the paths of a photon added as in the whole model"""
    p = ST.StretchedProblem("along", "D2", "diagonal", pump=CL.WEAK_LINE) if CL.kind(name) == "stretched" else CL.problem(name, True)
    p.coherent = p.every_path = True
    for models in (getattr(p, "_models", None), getattr(p, "_tilted", None)):          # built before without the interference
        if models:
            models.clear()
    return p


def follow(name, points, count, photons=1.0, times=None, window=None, part="cloud", fine=False, diagonal=False):
    """the clouds at the settings points, on the same atoms, in the model with every coherence, with the photons of the lattice at photons times their rate. With diagonal the light of the lattice
    shifts the excited sublevels of the D2 line and does not mix them"""
    p = unmixed(name) if diagonal else CL.problem(name)
    p.lattice_photons = float(photons)
    more = dict(window_us=window) if window else {}
    return keep.unit(UNITS, "%s_%s" % (part, tag(name)), [[list(map(float, x)) for x in points], count, photons, times, window], lambda: [CL.short(s, name) for s in EN.evaluate(
        p, [np.array(x, float) for x in points], count, CAMPAIGN, lattices.Serial(), state=CL.home(name), times=times, numerics=dict(numerics(name, count, **more), **({} if fine else COARSE)))])


def report(name, label, s):
    print("%7s uK %5g nm %6.4g W %5.0f uK  %-13s %-28s <n> = %.4f +- %.4f, lost %.3f" % (START, config.TRAP_WAVELENGTH_NM, config.TRAP_POWER_W, trap.depth_uK(), name, label, s["n_window"], s["sem_window"],
                                                                                         s["lost_10ms"]), flush=True)


CARRIED = ((1064.0, 0.5), (976.0, 0.25), (852.0, 0.25), (830.0, 0.25), (810.0, 0.125))          # the lattices of the stage carried
CARRIED_COUNT, SPEED, ACCELERATION = 1000, 1.0, 1e-4               # captured atoms, and the speed (m/s) and the acceleration (m/s per us) of the transport of chapter 20


def carry():
    """the atoms that the lattice of this process captures from the molasses and brings into the core (core.transport): their part of the molasses, their temperatures, and the part of them on the
    bound orbits that the clouds follow"""
    from core import transport as TP
    sigma, H, W = 1e3 * trap.molasses_sigma_mm(), 1e3 * config.LOADING_HEIGHT_MM, config.TRAP_POWER_W
    pos, vel, volume = TP.capture(CARRIED_COUNT, H, sigma, config.MOLASSES_TEMPERATURE_UK, W, 0, "lattice")
    p, v, ok, _ = TP.carry(pos, vel, H + 3 * sigma, SPEED, ACCELERATION, W)
    end = {k: np.asarray(e, float)[ok] for k, e in TP.energies(p, v, -(H + 3 * sigma), W).items() if k in ("kinetic", "axial", "followed")}
    return dict(captured=float(volume / ((2 * np.pi) ** 1.5 * sigma ** 3)), carried=float(ok.mean()), radial_uK=float(end["kinetic"].mean()), axial_uK=float(end["axial"].mean()), followed=float(end["followed"].mean()))


def case():
    """one job"""
    q = lattices.case()
    if q["kind"] == "carried":
        out = dict(wavelength_nm=config.TRAP_WAVELENGTH_NM, power_W=config.TRAP_POWER_W, depth_uK=float(trap.depth_uK()), **carry())
        print("%5g nm %6.4g W %5.0f uK  captured %.2e of the molasses, carried %.3f, at %.0f/%.0f uK, followed %.3f" % tuple(out[k] for k in (
            "wavelength_nm", "power_W", "depth_uK", "captured", "carried", "radial_uK", "axial_uK", "followed")), flush=True)
        print(json.dumps(out))
        return
    name = q["cloud"]
    out = dict(cloud=name, wavelength_nm=config.TRAP_WAVELENGTH_NM, power_W=config.TRAP_POWER_W, depth_uK=float(trap.depth_uK()), axial_kHz=float(trap.axial_frequency_kHz()),
               followed=cloud.left_out("default")["kept"], unbound=cloud.left_out("default")["unbound"])
    if q["kind"] == "search" and not q["rounds"]:
        out.update(x=q["x"], rounds=0)
    elif q["kind"] == "search":
        r = search(name, q["x"], q["rounds"], q["count"])
        first, last = r["rounds"][0]["points"][0], r["rounds"][-1]["points"][r["rounds"][-1]["best"]]
        out.update(x=r["x"], rounds=len(r["rounds"]), before=first["n_window"], after=min(last["n_window"], first["n_window"]), sem=last["sem_window"])
        print("%7s uK %5g nm %6.4g W %5.0f uK  %-13s searched, %d rounds: %.4f -> %.4f  %s" % (START, config.TRAP_WAVELENGTH_NM, config.TRAP_POWER_W, trap.depth_uK(), name, out["rounds"], out["before"], out["after"],
                                                                                               np.round(r["x"], 2).tolist()), flush=True)
    else:
        points = [allowed(CL.problem(name), x).tolist() for x in q["points"]]
        rows = follow(name, points, q["count"], q.get("photons", 1.0), q.get("times"), q.get("window"), q.get("part", "cloud"), q.get("fine", False), q.get("diagonal", False))
        low = int(np.argmin([s["n_window"] for s in rows]))
        report(name, "settings %d of %d" % (low + 1, len(rows)), rows[low])
        out.update(points=points, clouds=rows, low=low)
    print(json.dumps(out))


# every configuration with the same freedom ---------------------------------------------------------------------------------------------------------------
CONFIGURATIONS = ("D2 clock, EOM", "D2 stretched, EOM", "D2 clock, AOMs", "D2 stretched, AOMs", "D1 clock, EOM", "D1 stretched, EOM")
CURVE_W = (0.125, 0.18, 0.25, 0.35, 0.5, 0.7, 1.0, 1.4, 2.0)      # W per beam at 1064 nm
MAP_NM, MAP_UK = (810.0, 830.0, 852.0, 900.0, 976.0), (190.0, 380.0, 760.0, 1520.0)          # the further lattices of the two pairs in the light of the EOM
SAME_UK_NM = (810.0, 830.0, 852.0, 876.0, 900.0, 940.0, 976.0, 1020.0)          # at the depth of the study
HELD = (0.6, 0.7, 0.8, 0.9, 1.1, 1.2, 1.35, 1.5)                   # the depth over that of the study, with the tones held
PROCESSES = int(os.environ.get("RUN_PROCESSES", "8"))              # of one search
CLOUDS_EACH = lambda name, curve=True: (12 if "stretched" in name else 6) // (1 if curve else 2)          # the clouds of one point of a curve, and of one point of the map alone. A few hot atoms carry much of <n> of a stretched pair, so that
                                                                   # its coldest clouds of 1100 atoms scatter by a quarter


def power_for(nm, uK):
    """the power (W per beam) that gives a lattice at nm the depth uK"""
    return float("%.4g" % (STUDY_W * uK / depth_uK(nm, STUDY_W)))


def lattices_of(name, whole=True):
    """(wavelength, power) of every lattice of a configuration: the curves over the power and the wavelength, and for the two pairs in the light of the EOM the further points of the map"""
    out = [(STUDY_NM, W) for W in CURVE_W] + [(nm, power_for(nm, depth_uK(STUDY_NM, STUDY_W))) for nm in SAME_UK_NM]
    if whole and name in CONFIGURATIONS[:2]:
        out += [(nm, power_for(nm, uK)) for nm in MAP_NM for uK in MAP_UK]
    return out


def equal_case():
    """one job of the stages optima, equal and held: a search with PROCESSES processes, or one cloud"""
    from multiprocessing import Pool
    from core import level_rates as LR, optima as OP
    q = lattices.case()
    name, here = q["name"], "%s_%g_%g" % (q["name"].replace(", ", "_").replace(" ", "_"), config.TRAP_WAVELENGTH_NM, config.TRAP_POWER_W)
    out = dict(name=q.get("label", name), wavelength_nm=config.TRAP_WAVELENGTH_NM, power_W=config.TRAP_POWER_W, depth_uK=float(trap.depth_uK()), axial_kHz=float(trap.axial_frequency_kHz()), followed=float(cloud.left_out("default")["kept"]))
    if q["kind"] == "optimum":
        def compute():
            LR.orbits("default", OP.FINE["count"])                 # once, before the processes read it
            with Pool(PROCESSES) as pool:
                return OP.search(name, q["starts"], pool, best=q["best"], known=q["turn"] % 10 > 0, apart=q.get("apart", 0.0))
        out.update(keep.unit(UNITS, "optimum_%s_%d" % (here, q["turn"]), [q["starts"], q["best"]] + ([q["apart"]] if "apart" in q else []), compute))
        print("%-20s %5g nm %6.4g W %5.0f uK turn %d: %.4f from" % (name, config.TRAP_WAVELENGTH_NM, config.TRAP_POWER_W, trap.depth_uK(), q["turn"], out["n"]), [None if v is None else round(v, 4) for v in out["starts"][:8]],
              np.round(out["y"], 2).tolist(), flush=True)
    else:
        out.update(k=q["k"], held=q["tones"] is not None, **OP.cloud(UNITS, "%s_%s_%d" % (q["part"], here, q["k"]), name, q["y"], q["k"], tones=q["tones"], photons=1.0, numerics=COARSE))
    print(json.dumps(out))


def chart(names=CONFIGURATIONS[:2]):
    """the stage optima for the further lattices of the map"""
    optima(names, True)


def optima(names=CONFIGURATIONS, whole=False):
    """the lowest estimate of every configuration in each of its lattices: from the settings of the study moved to the lattice, then from those of the neighboring lattices, until no search gains"""
    from core import optima as OP
    file, found, study = os.path.join(RESULTS, "optima.json"), {}, depth_uK(STUDY_NM, STUDY_W)
    if os.path.exists(file):
        found = {tuple(k.split("|")): v for k, v in O.load(RESULTS, "optima.json")["rows"].items()}
    key = lambda name, nm, W: (name, "%g" % nm, "%g" % W)
    grow = lambda a, b: np.sqrt(depth_uK(*b) / depth_uK(*a)) * a[0] / b[0]          # of the axial frequency from the lattice a to b
    workers = max(1, WORKERS // PROCESSES)
    for turn in range(4):
        jobs = []
        for name in names:
            for at in lattices_of(name, whole):
                mine = found.get(key(name, *at))
                if turn == 0 and mine and whole:                   # a point of the curves
                    continue
                if turn == 0:
                    starts = [OP.moved(name, y, grow((STUDY_NM, STUDY_W), at)) for y in OP.KNOWN[name]]
                    if mine:
                        starts = [mine["y"]] + starts
                else:
                    others = sorted((b for b in lattices_of(name, whole) if b != at and key(name, *b) in found), key=lambda b: abs(np.log(depth_uK(*b) / depth_uK(*at))) + 4 * abs(np.log(b[0] / at[0])))[:4]
                    starts = [mine["y"]] + [OP.moved(name, found[key(name, *b)]["y"], grow(b, at)) for b in others]
                jobs.append((at[0], at[1], START, dict(kind="optimum", name=name, starts=starts, best=1, turn=turn + 10 * whole)))
        gained = 0
        for job, r in zip(jobs, lattices.farm(__file__, jobs, workers, "equal_case")):
            k = key(job[3]["name"], job[0], job[1])
            if k not in found or r["n"] < 0.99 * found[k]["n"]:
                gained += k in found
                found[k] = {q: r[q] for q in ("name", "wavelength_nm", "power_W", "depth_uK", "axial_kHz", "y", "n")}
        O.save(RESULTS, "optima.json", dict(names={n: OP.box(n)[0] for n in CONFIGURATIONS}, rows={"|".join(k): v for k, v in found.items()}))
        print("turn %d: %d of %d searches gained" % (turn, gained, len(jobs)), flush=True)
        if turn and not gained:
            break


DESCENTS = (5, 3, 2)                                               # of the stage polish: the descents of a search in each turn


def polish(names=CONFIGURATIONS):
    """a wider search at every depth at 1064 nm, since the searches of neighboring lattices can end in different families of settings: descents from the best of the settings of all the lattices of the configuration, moved to the
    lattice or as they are. A further turn follows for the configurations in which a search gained"""
    from core import optima as OP
    rows, again = O.load(RESULTS, "optima.json")["rows"], list(names)
    grow = lambda a, b: np.sqrt(depth_uK(*b) / depth_uK(*a)) * a[0] / b[0]
    for turn, best in enumerate(DESCENTS):
        jobs = []
        for name in again:
            mine = [q for q in rows.values() if q["name"] == name]
            for W in CURVE_W:
                at, here = (STUDY_NM, W), rows["%s|%g|%g" % (name, STUDY_NM, W)]
                others = [q for q in mine if q is not here]
                starts = [here["y"]] + [OP.moved(name, q["y"], grow((q["wavelength_nm"], q["power_W"]), at)) for q in others] + [q["y"] for q in others]
                jobs.append((*at, START, dict(kind="optimum", name=name, starts=starts, best=best, turn=100 + 10 * turn)))
        gained = {}
        for job, r in zip(jobs, lattices.farm(__file__, jobs, max(1, WORKERS // PROCESSES), "equal_case")):
            k = "%s|%g|%g" % (r["name"], r["wavelength_nm"], r["power_W"])
            if r["n"] < 0.99 * rows[k]["n"]:
                gained[r["name"]] = gained.get(r["name"], 0) + 1
                print("%s: %.4f in place of %.4f" % (k, r["n"], rows[k]["n"]), flush=True)
                rows[k] = {q: r[q] for q in ("name", "wavelength_nm", "power_W", "depth_uK", "axial_kHz", "y", "n")}
        O.save(RESULTS, "optima.json", dict(names={n: OP.box(n)[0] for n in CONFIGURATIONS}, rows=rows))
        print("polish %d: %d of %d searches gained" % (turn, sum(gained.values()), len(jobs)), gained, flush=True)
        again = [n for n in again if n in gained]
        if not again:
            break


DRAWN, WIDTHS, FAR = 60, (1.0, 3.0, 8.0), 4.0                     # of the stage wander: the settings drawn about each known one, their spread and the distance between the starts of its three descents, both in steps of the search


def drawn(name, about, seed):
    """DRAWN settings about each of the settings about"""
    from core import optima as OP
    rng, steps = np.random.default_rng(seed), np.array(OP.box(name)[3], float)
    return [(y + rng.normal(size=len(y)) * steps * rng.choice(WIDTHS)).tolist() for y in about for _ in range(DRAWN)]


def wander(names=CONFIGURATIONS):
    """a still wider search at every depth at 1064 nm. The model refuses a part of the settings, and those of a neighboring lattice can lie there after their move, so that no descent begins at them. This stage draws settings about
    those of the lattice and of its two neighbors, and descends from the best three that lie apart. A further turn follows beside the lattices in which a search gained"""
    from core import optima as OP
    rows = O.load(RESULTS, "optima.json")["rows"]
    key, grow = lambda name, W: "%s|%g|%g" % (name, STUDY_NM, W), lambda V, W: np.sqrt(W / V)
    again = [(name, W) for name in names for W in CURVE_W]
    for turn in range(3):
        jobs = []
        for name, W in again:
            i = CURVE_W.index(W)
            about = [np.array(OP.moved(name, rows[key(name, V)]["y"], grow(V, W)), float) for V in CURVE_W[max(i - 1, 0):i + 2]]
            starts = [rows[key(name, W)]["y"]] + [y.tolist() for y in about] + drawn(name, about, [turn, i])
            jobs.append((STUDY_NM, W, START, dict(kind="optimum", name=name, starts=starts, best=3, apart=FAR, turn=200 + 10 * turn)))
        gained = []
        for job, r in zip(jobs, lattices.farm(__file__, jobs, max(1, WORKERS // PROCESSES), "equal_case")):
            k = key(r["name"], r["power_W"])
            if r["n"] < 0.99 * rows[k]["n"]:
                gained.append((r["name"], r["power_W"]))
                print("%s: %.4f in place of %.4f" % (k, r["n"], rows[k]["n"]), flush=True)
                rows[k] = {q: r[q] for q in ("name", "wavelength_nm", "power_W", "depth_uK", "axial_kHz", "y", "n")}
        O.save(RESULTS, "optima.json", dict(names={n: OP.box(n)[0] for n in CONFIGURATIONS}, rows=rows))
        print("wander %d: %d of %d searches gained" % (turn, len(gained), len(jobs)), flush=True)
        again = [(name, W) for name in names for i, W in enumerate(CURVE_W) if any((name, V) in gained for V in CURVE_W[max(i - 1, 0):i + 2])]
        if not again:
            break


def equal(names=CONFIGURATIONS):
    """the moving clouds at the settings of the stage optima, with the photons of the lattice"""
    rows = [q for q in O.load(RESULTS, "optima.json")["rows"].values() if q["name"] in names]
    curve = lambda q: q["wavelength_nm"] == STUDY_NM or abs(q["depth_uK"] / depth_uK(STUDY_NM, STUDY_W) - 1) < 0.01
    jobs = [(q["wavelength_nm"], q["power_W"], START, dict(kind="cloud", part="equal", name=q["name"], y=q["y"], k=k, tones=None)) for q in rows for k in range(CLOUDS_EACH(q["name"], curve(q)))]
    gather("equal.json", jobs, lattices.farm(__file__, jobs, WORKERS, "equal_case"))


APART = (0.8, 1.25)                                                # of the stage causes: the depths over that of the study


def cause_case():
    """the estimate of one scheme with its tones held in the lattice of this process, whose lines may shift as in a lattice of another depth (core.lattices.lines_as)"""
    from core import optima as OP
    q = lattices.case()
    if q["name"] in PULSES:
        from dataclasses import replace
        from core import free as F, raman_cooling as RC, raman_schemes as RS
        scheme, c = PULSES[q["name"]], F.Condition("default")
        pumps = RS.light(scheme, q["x"], c)
        pumps = [replace(t, detuning_MHz=float(f - g)) for t, f, g in zip(pumps, q["MHz"], pumping_MHz(scheme, pumps))]
        pulse = RS.pulse(scheme, q["x"], c, 0.0)
        with RS.tilted(scheme) as field:
            e = RC.Estimate("default", RS.LEVELS["default"], field, home=RS.SCHEMES[scheme]["pair"][0], other=RS.SCHEMES[scheme]["pair"][1])
            n = float(np.mean(e(pumps, pulse, q["x"][3], (7e3, 8.5e3, 1e4), **RS.beams(pulse))[0]))
    else:
        n = OP.frozen_estimate((q["name"], q["y"], q["tones"]))
    print(json.dumps(dict(name=q["name"], case=q["case"], factor=q["factor"], n=n)))


def causes():
    """why a change of the depth heats: the estimate of every scheme with its tones held, in a weaker and in a deeper lattice, with both the axial frequency and the light shifts of the lines changed, and with either of them alone"""
    from core import free as F, optima as OP, raman_schemes as RS
    rows, jobs = O.load(RESULTS, "optima.json")["rows"], []
    pulsed = {r["name"]: r["x"] for r in O.load(RESULTS, "pulses.json")["rows"] if (r["held"], r["wavelength_nm"], r["power_W"]) == (False, STUDY_NM, STUDY_W)} if os.path.exists(os.path.join(RESULTS, "pulses.json")) else {}
    for name in CONFIGURATIONS + tuple(pulsed):
        if name in PULSES:
            pumps = RS.light(PULSES[name], pulsed[name], F.Condition("default"))
            light = dict(x=pulsed[name], MHz=[f + t.detuning_MHz for f, t in zip(pumping_MHz(PULSES[name], pumps), pumps)])
        else:
            y = rows["%s|%g|%g" % (name, STUDY_NM, STUDY_W)]["y"]
            light = dict(y=y, tones=OP.frozen(name, y))
        jobs.append((STUDY_NM, STUDY_W, START, dict(light, name=name, case="none", factor=1.0)))
        for f in APART:
            deeper = float("%.4g" % (STUDY_W * f))
            jobs += [(STUDY_NM, deeper, START, dict(light, name=name, case="both", factor=f)), (STUDY_NM, deeper, START, dict(light, name=name, case="frequency", factor=f, lines=1 / f)),
                     (STUDY_NM, STUDY_W, START, dict(light, name=name, case="lines", factor=f, lines=f))]
    got = lattices.farm(__file__, jobs, WORKERS, "cause_case")
    for name in dict.fromkeys(q["name"] for q in got):
        print(name, {"%s %g" % (q["case"], q["factor"]): round(q["n"], 5) for q in got if q["name"] == name}, flush=True)
    O.save(RESULTS, "causes.json", dict(rows=got))


def gather(file, jobs, got):
    """the mean of the clouds of each point, written to results/file beside the points of other configurations"""
    points, out = {}, []
    for job, r in zip(jobs, got):
        points.setdefault((r["name"], job[0], job[1]), []).append(r)
    for (name, nm, W), c in points.items():
        n, e = (np.array([v[k] for v in c]) for k in ("n_window", "sem_window"))
        out.append(dict({k: c[0][k] for k in ("name", "wavelength_nm", "power_W", "depth_uK", "axial_kHz", "followed", "held", "times_us")}, n_window=float(n.mean()), sem_window=float(max(np.sqrt(np.mean(e ** 2) / len(e)), n.std(ddof=1) / np.sqrt(len(n)) if len(n) > 2 else 0.0)),
                        **{k: float(np.mean([v[k] for v in c])) for k in ("n_10ms", "lost_10ms", "P0", "photons", "home")}, n_t=np.mean([v["n_t"] for v in c], axis=0).tolist()))
        print("%-20s %5g nm %6.4g W %5.0f uK %s %.4f +- %.4f, lost %.3f" % (name, nm, W, c[0]["depth_uK"], "held" if c[0]["held"] else "searched", out[-1]["n_window"], out[-1]["sem_window"], out[-1]["lost_10ms"]), flush=True)
    before = O.load(RESULTS, file)["rows"] if os.path.exists(os.path.join(RESULTS, file)) else []
    O.save(RESULTS, file, dict(rows=[q for q in before if q["name"] not in {p[0] for p in points}] + out))


def held(names=CONFIGURATIONS):
    """the clouds of the study in weaker and deeper lattices at 1064 nm and in lattices of other wavelengths at the same depth, while every tone keeps its frequency and its power"""
    from core import optima as OP
    rows, jobs = O.load(RESULTS, "optima.json")["rows"], []
    for name in names:
        y = rows["%s|%g|%g" % (name, STUDY_NM, STUDY_W)]["y"]
        tones = OP.frozen(name, y)
        for at in [(STUDY_NM, float("%.4g" % (STUDY_W * f))) for f in HELD] + [(nm, power_for(nm, depth_uK(STUDY_NM, STUDY_W))) for nm in SAME_UK_NM]:
            jobs += [(at[0], at[1], START, dict(kind="cloud", part="held", name=name, y=y, k=k, tones=tones)) for k in range(CLOUDS_EACH(name))]
    gather("held.json", jobs, lattices.farm(__file__, jobs, WORKERS, "equal_case"))


DESIGN = "the design to build now"


def design_jobs():
    """the clouds of the design to build now at its settings of chapter 13, with every tone held, at the depths of the stage held and at that of the study"""
    from core import optima as OP
    y = np.delete(CL.design("D2 tone"), 5).tolist()                # without the returned fraction
    tones = OP.frozen(CONFIGURATIONS[0], y)
    return [(STUDY_NM, float("%.4g" % (STUDY_W * f)), START, dict(kind="cloud", part="design", label=DESIGN, name=CONFIGURATIONS[0], y=y, k=k, tones=tones)) for f in sorted(HELD + (1.0,)) for k in range(CLOUDS_EACH(DESIGN))]


def design():
    jobs = design_jobs()
    gather("held.json", jobs, lattices.farm(__file__, jobs, WORKERS, "equal_case"))


# Raman pulses in the same lattices ---------------------------------------------------------------------------------------------------------------------
PULSES = {"pulses, |1,-1>": "end", "pulses, |1,0>": "m = 0"}      # the schemes of chapter 36 by the names of this chapter


def pumping_MHz(scheme, pumps):
    """the frequencies of the pumping tones: the mean resonance on the axis of this lattice from the free atom, and the detuning"""
    from core import d1, raman_cooling as RC, raman_schemes as RS
    with RS.tilted(scheme) as field:
        return [float(np.mean(t.resonances(d1.Structure(field, trap.depth_MHz(), np.radians(RC.TILT_DEG), t.line, RC.TENSOR[t.line])))) for t in pumps]


def raman_case():
    """one job of the stage pulses: a search of the settings in the lattice of this process with its clouds, or one cloud with the pulses and the pumping tones held as in the lattice of the study"""
    from dataclasses import replace
    from multiprocessing import Pool
    from core import free as F, optima as OP, raman_cooling as RC, raman_schemes as RS
    q = lattices.case()
    scheme, grow, c = PULSES[q["name"]], trap.axial_frequency_kHz() / STUDY_KHZ, F.Condition("default")
    RS.LEVELS["default"], RS.LOWER[0], RS.UPPER[0] = OP.levels(), RS.LOWER[0] * min(1.0, grow), RS.UPPER[0] * max(1.0, grow)          # the sidebands follow the axial frequency
    here = "%s_%g_%g" % (scheme.replace(" ", "").replace("=", ""), config.TRAP_WAVELENGTH_NM, config.TRAP_POWER_W)
    unit = lambda part, inputs, compute: keep.unit(UNITS, "raman_%s_%s_%s" % (here, q["part"], part), [config.TRAP_WAVELENGTH_NM, config.TRAP_POWER_W, RS.LEVELS["default"], inputs], compute)
    out = dict(name=q["name"], held=q["part"] == "held", wavelength_nm=config.TRAP_WAVELENGTH_NM, power_W=config.TRAP_POWER_W, depth_uK=float(trap.depth_uK()), axial_kHz=float(trap.axial_frequency_kHz()))
    if q["part"] == "held":
        def compute():
            pumps = RS.light(scheme, q["x"], c)
            pumps = [replace(t, detuning_MHz=float(f - g)) for t, f, g in zip(pumps, q["MHz"], pumping_MHz(scheme, pumps))]
            with RS.tilted(scheme) as field:
                pulse = RS.pulse(scheme, q["x"], c, 0.0)
                core = RC.Core(field, pumps, (pulse,), *RS.SCHEMES[scheme]["pair"], levels=RS.LEVELS["default"], **RS.beams(pulse))
            s = RC.evaluate(core, [("pulse", 0), ("pump", q["x"][3])], RS.COUNT, "%s %d" % (CAMPAIGN, q["k"]), "default", seed=5 + q["k"])
            return {k: s[k] for k in ("n_window", "lost_10ms", "P0", "photons", "home")}
        out.update(k=q["k"], **unit("cloud_%d" % q["k"], [q["x"], q["MHz"], RS.COUNT, RC.SAMPLED], compute))
    else:
        with Pool(PROCESSES) as pool:
            out.update(RS.searched(pool, unit, scheme, c, q["x"], True))
        print("%-16s %5g nm %6.4g W %5.0f uK %s: %.5f, the clouds %.5f +- %.5f" % (q["name"], config.TRAP_WAVELENGTH_NM, config.TRAP_POWER_W, trap.depth_uK(), q["part"], out["estimate"], out["n_window"], out["sem_window"]),
              np.round(out["x"], 2).tolist(), flush=True)
    print(json.dumps(out))


def pulses(names=tuple(PULSES)):
    """the Raman pulses of chapter 36 on both pairs: searched in every lattice of the curves, again from the settings of the neighboring lattices, and held as in the lattice of the study"""
    from core import free as F, raman_schemes as RS
    study, rows, jobs = O.load(os.path.join(os.path.dirname(HERE), "36_raman_cooling", "results"), "pairs.json")["87"], [], []
    grow = lambda a, b: np.sqrt(depth_uK(*b) / depth_uK(*a)) * a[0] / b[0]          # of the axial frequency from the lattice a to b
    places = [at for at in lattices_of("", False)]
    moved = lambda x, a, b: [x[0] * grow(a, b)] + list(x[1:])
    found = {(name, *at): dict(x=moved(study[PULSES[name]][0]["x"], (STUDY_NM, STUDY_W), at), n_window=np.inf) for name in names for at in places}
    for turn in range(2):
        jobs = []
        for name in names:
            for at in places:
                near = sorted((b for b in places if b != at), key=lambda b: abs(np.log(depth_uK(*b) / depth_uK(*at))) + 4 * abs(np.log(b[0] / at[0])))[:3] if turn else []
                best = min([at] + near, key=lambda b: found[(name, *b)]["n_window"])
                if turn and best == at:
                    continue
                jobs.append((at[0], at[1], START, dict(name=name, part="turn%d" % turn, x=moved(found[(name, *best)]["x"], best, at))))
        for job, r in zip(jobs, lattices.farm(__file__, jobs, max(1, WORKERS // PROCESSES), "raman_case")):
            k = (job[3]["name"], job[0], job[1])
            if r["n_window"] < found[k]["n_window"]:
                found[k] = r
        rows = [q for q in found.values() if "held" in q]
        O.save(RESULTS, "pulses.json", dict(names=RS.NAMES + ["detuning of the pumping light (MHz)"], rows=rows))
        print("pulses, turn %d: %d searches" % (turn, len(jobs)), flush=True)
    jobs = []
    for name in names:
        x = found[(name, STUDY_NM, STUDY_W)]["x"]
        pumps = RS.light(PULSES[name], x, F.Condition("default"))
        MHz = [f + t.detuning_MHz for f, t in zip(pumping_MHz(PULSES[name], pumps), pumps)]
        for at in [(STUDY_NM, float("%.4g" % (STUDY_W * f))) for f in HELD] + [(nm, power_for(nm, depth_uK(STUDY_NM, STUDY_W))) for nm in SAME_UK_NM]:
            jobs += [(at[0], at[1], START, dict(name=name, part="held", x=x, MHz=MHz, k=k)) for k in range(RS.CLOUDS[1])]
    points = {}
    for job, r in zip(jobs, lattices.farm(__file__, jobs, WORKERS, "raman_case")):
        points.setdefault((r["name"], job[0], job[1]), []).append(r)
    for c in points.values():
        n = np.array([v["n_window"] for v in c])
        rows.append(dict({k: c[0][k] for k in ("name", "held", "wavelength_nm", "power_W", "depth_uK", "axial_kHz")}, n_window=float(n.mean()), sem_window=float(n.std(ddof=1) / np.sqrt(len(n))),
                         **{k: float(np.mean([v[k] for v in c])) for k in ("lost_10ms", "P0", "photons", "home")}))
        print("%-16s %5g nm %6.4g W held: %.5f +- %.5f" % (rows[-1]["name"], rows[-1]["wavelength_nm"], rows[-1]["power_W"], rows[-1]["n_window"], rows[-1]["sem_window"]), flush=True)
    O.save(RESULTS, "pulses.json", dict(names=RS.NAMES + ["detuning of the pumping light (MHz)"], rows=rows))


# the stages ----------------------------------------------------------------------------------------------------------------------------------------
def save(file, out):
    """writes the clouds out into results/file beside those that this run did not compute"""
    file = file.replace(".json", TAG + ".json")
    before = O.load(RESULTS, file)["clouds"] if os.path.exists(os.path.join(RESULTS, file)) else {}
    O.save(RESULTS, file, dict(start=START, clouds={**before, **out}))


def queue(names):
    return sorted(names, key=QUEUE.index)


def scaled(name, nm, power_W):
    """the settings of a cloud in its chapter for another lattice, as a first guess: offsets that follow the axial frequency, and a detuning that follows its square root. With this rule alone the
    stretched pair of the D2 line starts at <n> = 0.1 to 0.8 in the two deepest lattices and ends in poor settings in the shallow ones. There it keeps its detuning, and in the shallow ones
    it starts from its settings in a weaker lattice"""
    pair, depth = name == "D2 stretched", depth_uK(nm, power_W)
    x, W = CL.design(name), STUDY_W
    if pair and depth < SHALLOW_UK:
        rows = O.load(os.path.join(os.path.dirname(HERE), "17_stretched_pair", "results"), "lattice.json")["pairs"]["D2 along"]
        x, W = next(q["x"] for q in rows if q["power_W"] == SHALLOW_W), SHALLOW_W
    grow, x = np.sqrt(depth / depth_uK(STUDY_NM, W)) * STUDY_NM / nm, np.array(x, float)
    if not pair or SHALLOW_UK < depth < DEEP_UK:
        x[0] += 0.5 * np.log10(grow)
    x[2:4] *= grow
    return x.tolist()


def anchors(names=CLOUDS):
    """from the settings of the cloud in its chapter, or for another start from those that the anchors have at 200/30 uK"""
    old = O.load(RESULTS, "anchors.json")["clouds"] if TAG else {}

    def first(name, nm, W):
        for q in old.get(name, []):
            if (q["wavelength_nm"], q["power_W"]) == (nm, W):
                return q["x"]
        return scaled(name, nm, W)
    rounds = lambda name, nm, W: ROUNDS if not TAG else 0 if (name, nm, W) in ONE_ROUND else 1
    jobs = [(nm, W, START, dict(kind="search", cloud=name, x=first(name, nm, W), rounds=rounds(name, nm, W), count=SEARCH_COUNT)) for name in queue(names) for nm, W in ANCHORS]
    out = lattices.farm(__file__, jobs, WORKERS)
    save("anchors.json", {name: [q for q in out if q["cloud"] == name] for name in names})


def between(rows, nm, W):
    """the settings at a lattice from those of the anchors: linear in the logarithm of the depth within each of their wavelengths, and then in the inverse of the wavelength"""
    u, columns = np.log(depth_uK(nm, W)), []
    for a in sorted({q["wavelength_nm"] for q in rows}):
        mine = sorted((q for q in rows if q["wavelength_nm"] == a), key=lambda q: q["depth_uK"])
        X, U = np.array([q["x"] for q in mine]), np.log([q["depth_uK"] for q in mine])
        columns.append([float(np.interp(u, U, X[:, i])) for i in range(X.shape[1])])
    k = np.array([1 / a for a in sorted({q["wavelength_nm"] for q in rows})])[::-1]
    return [float(np.interp(1 / nm, k, np.array(columns)[::-1, i])) for i in range(len(columns[0]))]


def known(name, nm, power_W):
    """the settings that chapters 16 and 17 searched at 1064 nm and this power, if they did"""
    read = lambda chapter, file: O.load(os.path.join(os.path.dirname(HERE), chapter, "results"), file)
    rows = read("17_stretched_pair", "lattice.json")["pairs"]["D2 along"] if name == "D2 stretched" else read("16_light_powers", "power.json")["clouds"].get(name, [])
    return [q["x"] for q in rows if nm == STUDY_NM and q["power_W"] == power_W and "searched" in q]


def lattice_map(names=CLOUDS):
    """every cloud in every lattice, with the settings between those of the anchors, with those of the nearest anchor and with those of an earlier search in the same lattice"""
    found = O.load(RESULTS, "anchors%s.json" % TAG)["clouds"]
    jobs, more = [], []
    for name in sorted(names, key=CL.line, reverse=True):          # the D2 line first
        rows = found[name]
        for nm, W in shown():
            near = min(rows, key=lambda q: abs(np.log(q["depth_uK"] / depth_uK(nm, W))) + 4 * abs(np.log(q["wavelength_nm"] / nm)))
            points = [near["x"]] if (near["wavelength_nm"], near["power_W"]) == (nm, W) else [between(rows, nm, W), near["x"]]
            jobs.append((nm, W, START, dict(kind="follow", cloud=name, points=points, count=COUNT)))
            more += [(nm, W, START, dict(kind="follow", cloud=name, points=[x], count=COUNT, part="known")) for x in known(name, nm, W)]
    out = lattices.farm(__file__, jobs + more, WORKERS)
    out, third = out[:len(jobs)], out[len(jobs):]
    for r in third:
        q = next(q for q in out if (q["cloud"], q["wavelength_nm"], q["power_W"]) == (r["cloud"], r["wavelength_nm"], r["power_W"]))
        q["points"], q["clouds"] = q["points"] + r["points"], q["clouds"] + r["clouds"]
        q["low"] = int(np.argmin([s["n_window"] for s in q["clouds"]]))
    save("lattices.json", {name: [q for q in out if q["cloud"] == name] for name in names})


RAISED = {(1064.0, 0.5): (0.0, 1.0), (852.0, 0.5): (0.0, 1.0, 100.0, 1000.0)}          # times the rate of the photons in each lattice


def photons(names=CLOUDS):
    """the clouds with the settings of their chapters, and at 852 nm with those of the search of chapter 22 where they are colder"""
    read = lambda file: O.load(os.path.join(os.path.dirname(HERE), "22_trapping_wavelength", "results"), file)["rows"]
    held = next(r["clouds"] for r in read("held.json") if (r["wavelength_nm"], r["power_W"]) == (852.0, 0.5))
    deeper = {name: q["x"] for r in read("deeper.json") for name, q in r["clouds"].items() if q["n_window"] < held[name]["n_window"]}
    settings = lambda name, nm: deeper.get(name) if nm != STUDY_NM and name in deeper else CL.design(name).tolist()
    jobs = [(nm, W, START, dict(kind="follow", cloud=name, points=[settings(name, nm)], count=COUNT, photons=raised, part="photons_%g" % raised))
            for name in queue(names) for (nm, W), rates in RAISED.items() for raised in rates]
    out = lattices.farm(__file__, jobs, WORKERS)
    for q, job in zip(out, jobs):
        q["photons"] = job[3]["photons"]
    save("photons.json", {name: [q for q in out if q["cloud"] == name] for name in names})


def steps_and_radii():
    jobs = [(STUDY_NM, STUDY_W, START, dict(kind="follow", cloud=name, points=[CL.design(name).tolist()], count=COUNT, fine=fine, part="fine" if fine else "coarse")) for name in ("D2 stretched", "D2 tone")
            for fine in (False, True)]
    O.save(RESULTS, "numerics.json", dict(clouds=[dict(q, fine=job[3]["fine"]) for q, job in zip(lattices.farm(__file__, jobs, WORKERS), jobs)]))


SCALAR_W = CURVE_W[2:]                                             # of the stage scalar: the powers at 1064 nm


def scalar(name=CONFIGURATIONS[0]):
    """the lowest estimate of the clock pair of the D2 line at each depth at 1064 nm, with every setting free, in a lattice that neither splits nor mixes the sublevels of 5P3/2: from the settings of the whole model at every depth,
    then from those that the first turn finds"""
    from core import optima as OP
    rows = O.load(RESULTS, "optima.json")["rows"]
    whole = {W: rows["%s|%g|%g" % (name, STUDY_NM, W)] for W in CURVE_W}
    found, grow = {W: dict(y=whole[W]["y"], n=np.inf) for W in SCALAR_W}, lambda a, b: np.sqrt(b / a)          # of the axial frequency from the power a to b
    for turn in range(3):
        known, jobs = whole if not turn else found, []
        for W in SCALAR_W:
            others = [V for V in known if V != W]
            starts = [found[W]["y"]] + [OP.moved(name, known[V]["y"], grow(V, W)) for V in others] + [known[V]["y"] for V in others]
            starts += drawn(name, [np.array(y, float) for y in starts[:1]], [turn, CURVE_W.index(W)])
            jobs.append((STUDY_NM, W, START, dict(kind="optimum", name=name, starts=[list(map(float, y)) for y in starts], best=3 if not turn else 2, apart=FAR, turn=60 + 10 * turn, scalar=True)))
        gained = 0
        for job, q in zip(jobs, lattices.farm(__file__, jobs, max(1, WORKERS // PROCESSES), "equal_case")):
            if q["n"] < 0.99 * found[job[1]]["n"]:
                gained, found[job[1]] = gained + 1, q
        print("scalar, turn %d: %d of %d gained" % (turn, gained, len(jobs)), {W: round(q["n"], 4) for W, q in found.items()}, flush=True)
        if not gained:
            break
    O.save(RESULTS, "scalar.json", dict(name=name, rows=[dict(power_W=W, depth_uK=depth_uK(STUDY_NM, W), y=q["y"], n=q["n"], n_whole=whole[W]["n"]) for W, q in found.items()]))


SPREAD = ((0.5, "50/30"), (2.0, "800/30"))                         # of the stage spread: the power at 1064 nm and the start, whose radial temperature over the depth is that of 200/30 uK at 2 W and at 0.5 W


def spread(names=("D1 clock, EOM", "D1 stretched, EOM", "D2 stretched, EOM")):
    """whether a deeper lattice cools further because its atoms stay closer to the axis: the lowest estimate, with every setting free, at 0.5 W and at 2 W for clouds that fill the core as those of 200/30 uK do at the other depth"""
    from core import optima as OP
    rows, jobs, grow = O.load(RESULTS, "optima.json")["rows"], [], lambda a, b: np.sqrt(b / a)
    for name in names:
        y = {W: rows["%s|%g|%g" % (name, STUDY_NM, W)]["y"] for W in CURVE_W}
        for W, start in SPREAD:
            others = [V for V in CURVE_W if V != W]
            starts = [y[W]] + [OP.moved(name, y[V], grow(V, W)) for V in others] + [y[V] for V in others]
            jobs.append((STUDY_NM, W, start, dict(kind="optimum", name=name, starts=[list(map(float, q)) for q in starts], best=3, turn=200 + int(10 * W))))
    out = []
    for job, q in zip(jobs, lattices.farm(__file__, jobs, max(1, WORKERS // PROCESSES), "equal_case")):
        same = {W: rows["%s|%g|%g" % (q["name"], STUDY_NM, W)]["n"] for W, _ in SPREAD}
        out.append(dict(name=q["name"], power_W=job[1], start=job[2], n=q["n"], y=q["y"], at_200_30=same))
        print("%-20s %g W from %s uK: %.4f, from 200/30 uK" % (q["name"], job[1], job[2], q["n"]), {W: round(v, 4) for W, v in same.items()}, flush=True)
    O.save(RESULTS, "spread.json", dict(rows=out))


LONG_US, LONG_WINDOW_US = [100.0, 300.0, 1e3, 2e3, 3e3, 5e3, 7e3, 1e4, 1.5e4, 2e4, 3e4, 4e4, 5e4], [4.5e4, 5e4]


def longer(names=CLOUDS, least=0.10):
    """50 ms of the clouds of the map whose <n> still falls by more than a tenth between 7 and 10 ms, beyond two standard errors"""
    rows, jobs = O.load(RESULTS, "lattices%s.json" % TAG)["clouds"], []
    for name in queue(names):
        for q in rows[name]:
            s = q["clouds"][q["low"]]
            i, j = s["times_us"].index(5e3), s["times_us"].index(1e4)
            fall, error = np.log(s["n_t"][i] / s["n_t"][j]), np.hypot(s["sem_t"][i] / s["n_t"][i], s["sem_t"][j] / s["n_t"][j])
            if (fall > max(least, 2 * error)) or (q["wavelength_nm"], q["power_W"]) == (STUDY_NM, STUDY_W):
                jobs.append((q["wavelength_nm"], q["power_W"], START, dict(kind="follow", cloud=name, points=[q["points"][q["low"]]], count=COUNT, times=LONG_US, window=LONG_WINDOW_US, part="longer")))
    print("%d clouds" % len(jobs), flush=True)
    out = lattices.farm(__file__, jobs, WORKERS)
    save("longer.json", {name: [q for q in out if q["cloud"] == name] for name in names})


def carried():
    O.save(RESULTS, "carried.json", dict(count=CARRIED_COUNT, lattices=lattices.farm(__file__, [(nm, W, None, dict(kind="carried")) for nm, W in CARRIED], WORKERS)))


def headline():
    """the cloud that the first page quotes: the clock pair in the light of an EOM, searched in the lattice where it cools best"""
    q = min((r for r in O.load(RESULTS, "equal.json")["rows"] if r["name"] == CONFIGURATIONS[0]), key=lambda r: r["n_window"])
    O.save(RESULTS, "headline.json", dict(n_10ms=q["n_10ms"], sem=q["sem_window"], P0_10ms=q["P0"], label="%s, best lattice", start="default", what="D2 line, clock pair, one laser with an EOM, in the lattice of the map where it cools best",
                                          **{k: q[k] for k in ("wavelength_nm", "power_W", "depth_uK", "n_window")}))


STAGES = dict(optima=optima, chart=chart, polish=polish, wander=wander, equal=equal, held=held, design=design, pulses=pulses, causes=causes, photons=photons, numerics=steps_and_radii, anchors=anchors, lattices=lattice_map, scalar=scalar, spread=spread, longer=longer, carried=carried, headline=headline)

if __name__ == "__main__":
    if sys.argv[1:] in (["case"], ["equal_case"], ["raman_case"], ["cause_case"]):
        dict(case=case, equal_case=equal_case, raman_case=raman_case, cause_case=cause_case)[sys.argv[1]]()
    else:
        for name in sys.argv[1:] or list(STAGES):
            print(name, START, flush=True)
            if ":" in name:
                name, arg = name.split(":")
                STAGES[name]((arg.replace("_", " "),))
            else:
                STAGES[name]()
