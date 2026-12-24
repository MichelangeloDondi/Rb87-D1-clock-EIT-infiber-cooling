"""The computations of chapter 28. Each stage writes a file in results/, which plots.py and checks.py read:

    python run.py photons       results/photons.json   the four clouds of core.clouds at 1064 nm and at 852 nm, with the photons of the lattice at their rate and many times more often
    python run.py numerics      results/numerics.json  the two designs of the D2 line with the radii and the time step of this chapter and with those of the others
    python run.py anchors       results/anchors.json   the settings of the four clouds searched in the lattices of ANCHORS
    python run.py lattices      results/lattices.json  the clouds in every lattice of the map, with the settings between those of the anchors and with those of the nearest one
    python run.py shifts        results/shifts.json    the two clouds of the D2 line at 1064 nm without the mixing of its excited sublevels by the lattice light, and with the light shifts of 900 nm
    python run.py longer        results/longer.json    the clouds that still cool after 10 ms, for 50 ms
    python run.py carried       results/carried.json   the atoms that the transport of chapter 20 brings into the core in some of the lattices
    python run.py headline      results/headline.json  the clouds that the first page quotes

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


SHIFTED_W, SHIFTED_NM = (0.5, 1.0, 2.0), 900.0                      # of the stage shifts: the powers at 1064 nm, and the wavelength whose light shifts these lattices take


def shifts():
    """the two clouds of the D2 line in lattices at 1064 nm, with the settings of their chapters and the offsets scaled by the axial frequency, which favor none of the cases: in the whole model,
    without the part of the tensor light shift that mixes the excited sublevels, and with the light shifts that the excited levels have at SHIFTED_NM, relative to the depth"""
    cases, jobs = (("whole", {}), ("unmixed", dict(diagonal=True)), ("shifts", dict(shifts_nm=SHIFTED_NM))), []
    for name in ("D2 stretched", "D2 tone"):
        for W in SHIFTED_W:
            x = CL.design(name)
            x[2:4] *= np.sqrt(W / STUDY_W)
            jobs += [(STUDY_NM, W, START, dict(kind="follow", cloud=name, points=[x.tolist()], count=COUNT, part=what, **case)) for what, case in cases]
    O.save(RESULTS, "shifts.json", dict(shifts_nm=SHIFTED_NM, clouds=[dict(q, what=job[3]["part"]) for q, job in zip(lattices.farm(__file__, jobs, WORKERS), jobs)]))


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
    """the clouds that other pages quote: of each cloud the lattice of the study and the coldest one, from the atoms at 200/30 uK"""
    rows, out = O.load(RESULTS, "lattices.json")["clouds"], {}
    take = lambda q: dict(wavelength_nm=q["wavelength_nm"], power_W=q["power_W"], depth_uK=q["depth_uK"], n_window=q["clouds"][q["low"]]["n_window"])
    for name, mine in rows.items():
        out[name] = dict(study=take(next(q for q in mine if (q["wavelength_nm"], q["power_W"]) == (STUDY_NM, STUDY_W))), best=take(min(mine, key=lambda q: q["clouds"][q["low"]]["n_window"])))
    q = min(rows["D2 tone"], key=lambda q: q["clouds"][q["low"]]["n_window"])
    c = q["clouds"][q["low"]]
    O.save(RESULTS, "headline.json", dict(n_10ms=c["n_10ms"], sem=c["sem"], P0_10ms=c["P0"], label="%s, best lattice", start="default", what="D2 line, second tone on the EOM, in the lattice of the map where it cools best", clouds=out))


STAGES = dict(photons=photons, numerics=steps_and_radii, anchors=anchors, lattices=lattice_map, shifts=shifts, longer=longer, carried=carried, headline=headline)

if __name__ == "__main__":
    if sys.argv[1:] == ["case"]:
        case()
    else:
        for name in sys.argv[1:] or list(STAGES):
            print(name, START, flush=True)
            if ":" in name:
                name, arg = name.split(":")
                STAGES[name]((arg.replace("_", " "),))
            else:
                STAGES[name]()
