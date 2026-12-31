"""The computations of chapter 19. Each stage writes a file in results/, which plots.py and checks.py read:

    python run.py shares        results/shares.json     four clouds against the share of the power in the LP02 mode, in the lattice beams, in the cooling light and in both
    python run.py optimized     results/optimized.json  the configurations of chapter 14, and two of chapters 33 and 34, with one percent in the LP02 mode of every beam, at their settings and with every setting searched for
                                                        this light
    python run.py launch        results/launch.json     two configurations of chapter 14 for the launch of the beams at the two ends of the fiber: several shares of LP02 against the sum of the phases of the two cooling beams, and Gaussian
                                                        beams with all their modes in fibers of five lengths, in the light for one mode
    python run.py launches      results/launches.json   the configurations of the stage optimized at the least favorable launch of the two cooling beams, with every setting searched for it, and the light shift by the returned repumper
    python run.py lengths       results/lengths.json    the estimate for these Gaussian beams in fibers of about 0.1, 1 and 1.5 m
    python run.py tones         results/tones.json      the estimate at the least favorable launch when the returned profile acts on every returned tone, on one of them or on none
    python run.py headline      results/headline.json   the cloud of the design to build now with this light, for the first page

A stage runs for one cloud as shares:D2_tone. The clouds are those of core.clouds, and the light that of core.modes. Every part is stored in units/ and read back by a run that
was stopped. RUN_WORKERS sets the number of processes (default 10)."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
from concurrent.futures import ThreadPoolExecutor
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
import numpy as np                                                 # noqa: E402
from scipy.special import erfinv                                   # noqa: E402
from core import clouds as CL, ensemble as EN, keep, modes as M, optima as OPT, optimize as O          # noqa: E402
from core.search import descent                                    # noqa: E402

RESULTS, UNITS = os.path.join(HERE, "results"), os.path.join(HERE, "units")
WORKERS = int(os.environ.get("RUN_WORKERS", "10"))
CAMPAIGN = "chapter 19"
CLOUDS = ("D2 tone", "D1", "D2 stretched", "D1 stretched")
SHARES = (0.003, 0.01, 0.03)                                       # of the power in the LP02 mode
WHERE = {"lattice": lambda s: (s, 0.0), "cooling light": lambda s: (0.0, s), "both": lambda s: (s, s)}
LAUNCHED, IN_LP02 = ("D2 clock, EOM", "D2 stretched, EOM"), {"D2 clock, EOM": (0.01, 0.002, 0.03), "D2 stretched, EOM": (0.01, 0.03)}          # of the stage launch: the configurations, and the shares of every beam in LP02
SEARCH_SHARE = 0.01                                                # of every beam in the stage optimized
COUNT, MANY, BATCHES = 2200, 6600, 10                              # atoms of a point, those of a cloud of the stage optimized, and the pairs of phases of the two modes that share them
SUM_ATOMS = {"D2 clock, EOM": 8800}                                # atoms for one sum of the phases in the stage launch, where a few hot atoms carry much of <n>. The other configuration has COUNT


def short(s, name):
    return dict(CL.short(s, name), kept=s["kept"], by_phase=s["by_phase"])


def follow(name, points, count, pool, tag):
    """the clouds of points, each (coordinates, light of the lattice, light of the cooling beams), in the model of the final clouds"""
    p = CL.problem(name)
    return keep.unit(UNITS, "%s_%s" % (tag, name.replace(" ", "_")), [[np.asarray(x).tolist(), repr(a), repr(b)] for x, a, b in points] + [count, BATCHES], lambda: [short(s, name) for s in M.evaluate(
        [(p, x, a, b) for x, a, b in points], count, CAMPAIGN, pool, CL.numerics(name), BATCHES, CL.home(name))])


def shares(names=CLOUDS):
    out = {}
    with Pool(WORKERS) as pool:
        for name in names:
            name, x = name.replace("_", " "), CL.design(name.replace("_", " "))
            rows, base = {}, follow(name, [(x, 0.0, 0.0)], COUNT, pool, "pure")[0]
            print(name, "pure %.4f +- %.4f" % (base["n_window"], base["sem_window"]), flush=True)
            for where, light in WHERE.items():
                res = follow(name, [(x,) + light(s) for s in SHARES], COUNT, pool, where.replace(" ", "_"))
                rows[where] = [dict(share=s, **q) for s, q in zip(SHARES, res)]
                print(name, where, ["%g: %.4f +- %.4f, lost %.3f" % (r["share"], r["n_window"], r["sem_window"], r["lost_10ms"]) for r in rows[where]], flush=True)
            out[name] = dict(x=x.tolist(), pure=base, **rows)
    save("shares.json", out)


OPTIMIZED = OPT.NAMES + ("D1 clock, toned", "D1 stretched, toned")          # of chapter 14, the light of one laser, with a pump laser and of independent tones on both lines, and that with the tone that shifts the two sublevels


def one_mode():
    """{configuration: its settings for one mode in pure light}, from chapter 14, and from chapters 34 and 33 for the light with the shifting tone"""
    there = lambda chapter, name: O.load(os.path.join(os.path.dirname(HERE), chapter, "results"), name)
    plain = lambda rows: next(r["x"] for r in rows if r.get("extinction_dB") is None and not r.get("partners"))
    return dict({q["name"]: q["y"] for q in there("14_polarization", "equal.json")["rows"] if q["extinction_dB"] is None},
                **{"D1 clock, toned": plain(there("34_cooling_channels", "toned.json")["87"]["rows"]), "D1 stretched, toned": plain(there("33_aom_light", "vapors.json")["87"]["D1 stretched"]["rows"])})


def _brief(s, home):
    own = s["ground"]["%d,%+d" % home]
    return dict({k: s[k] for k in ("n_window", "sem_window", "n_10ms", "sem", "lost_10ms", "P0", "photons", "n_t", "sem_t", "times_us", "by_phase")}, share_home=own["pop"], n_home=own["n"])


def _estimate(job):
    name, y, share = job
    try:
        p, x = OPT.point(name, y)
        if hasattr(p, "accepts") and not p.accepts(x):
            return np.nan
        return min(M.estimate(p, x, share), 5.0)
    except (ValueError, np.linalg.LinAlgError):
        return np.nan


def optimized(names=OPTIMIZED):
    """the configurations of OPTIMIZED with SEARCH_SHARE of every beam in the LP02 mode: at their settings for one mode, and with every setting searched for this light along the estimate of core.modes"""
    found = one_mode()
    out, s = {}, SEARCH_SHARE
    with Pool(WORKERS) as pool:
        for name in (n.replace("_", " ") for n in names):
            _, lower, upper, steps = OPT.box(name)
            first, key = OPT.whole(name, found[name]), name.replace(", ", "_").replace(" ", "_")
            value = lambda points, share=s: np.array(pool.map(_estimate, [(name, [float(v) for v in y], share) for y in points], chunksize=1))
            y, n, record = keep.unit(UNITS, "optimized_" + key, [first, s], lambda: (lambda r: [r[0].tolist(), float(np.exp(r[1])), r[2]["evaluations"]])(
                descent(lambda points: np.log(value(points)), np.array(first), lower, upper, steps, rounds=20)))
            held, one = value([first])[0], value([first], 0.0)[0]
            p = OPT.point(name, first)[0]
            clouds = keep.unit(UNITS, "optimized_clouds_" + key, [first, y, s, MANY, BATCHES], lambda: [_brief(q, OPT.home(name)) for q in M.evaluate(
                [(p, OPT.point(name, z)[1], share, share) for z, share in ((first, 0.0), (first, s), (y, s))], MANY, CAMPAIGN, pool, EN.FAST_TENSOR, BATCHES, OPT.home(name))])
            out[name] = dict(y=first, y_two=y, estimates=dict(one=float(one), held=float(held), searched=n), clouds=dict(zip(("one", "held", "searched"), clouds)))
            print("%-20s estimate %.4f in one mode, %.4f with %g percent in LP02 and %.4f searched again. Clouds" % (name, one, held, 100 * s, n), ["%.4f +- %.4f" % (q["n_window"], q["sem_window"]) for q in clouds],
                  np.round(y, 2).tolist(), flush=True)
            before = O.load(RESULTS, "optimized.json")["clouds"] if os.path.exists(os.path.join(RESULTS, "optimized.json")) else {}
            O.save(RESULTS, "optimized.json", dict(share=s, clouds={**before, **out}))


def save(name, out):
    """writes the clouds out into results/NAME beside those that this run did not compute"""
    before = O.load(RESULTS, name)["clouds"] if os.path.exists(os.path.join(RESULTS, name)) else {}
    O.save(RESULTS, name, dict(count=COUNT, batches=BATCHES, clouds={**before, **out}))


def headline():
    """the clock pair with one percent of every beam in LP02, from the best to the worst launch of the two cooling beams, for the map of the chapters"""
    n = [r["n_window"] for r in O.load(RESULTS, "launch.json")["clouds"]["D2 clock, EOM"]["sums"] if r["share"] == 0.01]
    O.save(RESULTS, "headline.json", dict(n_window=min(n), highest=max(n), label="%%s to %.3f" % max(n), start="default", what="D2 line, clock pair with one EOM, one percent of every beam in the LP02 mode, over the launches of the two cooling beams"))


SUMS = (0.0, 0.5, 1.0, 1.5)                                        # of the stage launch: the sum of the phases of the two cooling beams over pi
GAUSSIAN_UM, MODES, LENGTHS_MM = 18.4, 8, (100.0, 100.9, 101.7, 102.6, 103.4)          # the radius of the beams at the ends of the fiber, the modes LP0m that they excite, and the lengths of the fiber, each a set of phases
PLACES, BELOW_MM, RMS_MM = 16, 6.0, 1.1                            # the places of the atoms along the cloud, the distance of the cloud from the upper end, and its rms length (chapter 23)


class Place:
    """the light of centered Gaussian beams in a fiber of the length length_mm at the place number k of count: "lattice", the "forward" cooling beam from the lower end or the "returned" one from the upper end"""

    def __init__(self, what, length_mm, count=PLACES):
        self.what, self.length_mm, self.count = what, length_mm, count

    def __repr__(self):
        return "%s in %g mm" % (self.what, self.length_mm)

    def __call__(self, k):
        at = RMS_MM * np.sqrt(2) * float(erfinv(2 * (k + 0.5) / self.count - 1))
        up, down = self.length_mm - BELOW_MM - at, BELOW_MM + at
        beam = lambda nm, way: M.inside(GAUSSIAN_UM, MODES, nm, way)
        return M.Crossed(beam(1064.0, up), beam(1064.0, down)) if self.what == "lattice" else beam(780.24, up if self.what == "forward" else down)


def launch(names=LAUNCHED):
    """The launch of the beams at the two ends of the fiber. The two cooling beams run in opposite directions, so that the phases between LP01 and LP02 have the same sum at every atom, and the launch sets it. A centered Gaussian
    beam excites further modes as well, and their sums follow from the length of the fiber. The light is that for one mode"""
    found = {q["name"]: q["y"] for q in O.load(os.path.join(os.path.dirname(HERE), "14_polarization", "results"), "equal.json")["rows"] if q["extinction_dB"] is None}
    names = [n.replace("_", " ") for n in names]
    with Pool(WORKERS) as pool:
        for name in names:
            (p, x), key = OPT.point(name, found[name]), name.replace(", ", "_").replace(" ", "_")

            def cloud(what, x, lights, count, batches):            # one cloud, which stays on the disk
                q = keep.unit(UNITS, "launch_%s_%s" % (key, what), [np.asarray(x).tolist(), what, count, batches], lambda: _brief(M.evaluate([(p, x, *lights)], count, CAMPAIGN, pool, EN.FAST_TENSOR, batches, OPT.home(name))[0], OPT.home(name)))
                print("%-18s %-14s %.4f +- %.4f" % (name, what, q["n_window"], q["sem_window"]), flush=True)
                return q

            def one_sum(share, s):                                 # the lights of the batches for one sum of the phases
                turns = M.launched_phases(BATCHES, s * np.pi)
                return tuple((lambda k, i=i: M.Two(share, turns[k][i])) for i in range(3))
            inside, cases = (lambda length: tuple(Place(w, length) for w in ("lattice", "forward", "returned"))), [(share, s) for share in IN_LP02[name] for s in SUMS]
            jobs = [("sum_%g" % s + ("" if share == 0.01 else "_%g" % share), x, one_sum(share, s), SUM_ATOMS.get(name, COUNT), BATCHES) for share, s in cases]
            jobs += [("length_%g" % length, x, inside(length), COUNT // PLACES * PLACES, PLACES) for length in LENGTHS_MM]
            with ThreadPoolExecutor(4) as several:                 # four clouds at a time fill the pool
                got = list(several.map(lambda job: cloud(*job), jobs))
            sums = [dict(sum_over_pi=s, share=share, **q) for (share, s), q in zip(cases, got)]
            beams = [dict(length_mm=length, held=q) for length, q in zip(LENGTHS_MM, got[len(cases):])]
            _stored(name, dict(sums=sums, beams=beams))


def _stored(name, found):
    before = O.load(RESULTS, "launch.json")["clouds"] if os.path.exists(os.path.join(RESULTS, "launch.json")) else {}
    O.save(RESULTS, "launch.json", dict(radius_um=GAUSSIAN_UM, shares=M.shares_of_gaussian(GAUSSIAN_UM, MODES).tolist(), clouds={**before, name: found}))


LONG_MM = tuple(base + more for base in (100.0, 1000.0, 1500.0) for more in (0.0, 0.9, 1.7, 2.6, 3.4))          # of the stage lengths. The fiber in the vacuum chamber is 1 to 1.5 m long


def _at_length(job):
    """the estimate at one place of a fiber of this length, for Gaussian beams from both ends"""
    name, y, length, k = job
    p, x = OPT.point(name, y)
    return M.estimate_in(p, x, [tuple(Place(what, length)(k) for what in ("lattice", "forward", "returned"))])


def lengths(name="D2 clock, EOM"):
    """the estimate for the Gaussian beams of the stage launch in fibers of about 0.1, 1 and 1.5 m, without losses. The length enters through the phases of the modes alone"""
    y = next(q["y"] for q in O.load(os.path.join(os.path.dirname(HERE), "14_polarization", "results"), "equal.json")["rows"] if q["name"] == name and q["extinction_dB"] is None)
    with Pool(WORKERS) as pool:
        n = np.reshape(pool.map(_at_length, [(name, y, length, k) for length in LONG_MM for k in range(PLACES)], chunksize=2), (len(LONG_MM), PLACES)).mean(1)
    O.save(RESULTS, "lengths.json", dict(name=name, places=PLACES, rows=[dict(length_mm=length, estimate=float(v)) for length, v in zip(LONG_MM, n)]))
    print({length: round(float(v), 4) for length, v in zip(LONG_MM, n)}, flush=True)


TRIED = 8                                                          # places along a beat length for an estimate
RETURNED = {"all": None, "F = 2 repumper": ("F = 2 repumper",), "probe": ("probe",), "none": ()}          # the returned tones that have the profile of the returned beam, in the test of what the launch acts on


def _of_tone(job):
    """the estimate in the light of one pair of phases, with the returned profile on some of the returned tones"""
    name, y, who, phases = job
    p, x = OPT.point(name, y)
    lattice, forward, back = (M.Two(0.01, v) for v in phases)
    return M.estimate_in(p, x, [(lattice, forward, back if RETURNED[who] is None else M.Only(back, RETURNED[who]))])


def tones(name="D2 clock, EOM"):
    """which of the returned tones brings the effect of the launch: the estimate at the least favorable sum of the phases, one percent in LP02, when all the returned tones have the profile of their beam, one of them or none"""
    y = next(q["y"] for q in O.load(os.path.join(os.path.dirname(HERE), "14_polarization", "results"), "equal.json")["rows"] if q["name"] == name and q["extinction_dB"] is None)
    jobs = [(name, y, who, phases) for who in RETURNED for phases in M.launched_phases(TRIED, np.pi)]
    with Pool(WORKERS) as pool:
        n = np.reshape(pool.map(_of_tone, jobs, chunksize=1), (len(RETURNED), TRIED)).mean(1)
    O.save(RESULTS, "tones.json", dict(name=name, share=0.01, sum_over_pi=1.0, places=TRIED, estimate={who: float(v) for who, v in zip(RETURNED, n)}))
    print({who: round(float(v), 4) for who, v in zip(RETURNED, n)}, flush=True)


WORST, LAUNCHED_SUMS, LAUNCHED_ATOMS = 1.0, (0.0, 0.5, 1.0), 4400          # of the stage launches: the least favorable sum of the phases of the two cooling beams over pi, the sums of its estimates, and the atoms of a cloud


def _launched(job):
    """the estimate at the settings y for one sum of the phases of the two cooling beams, over TRIED places along a beat length"""
    name, y, total = job
    try:
        p, x = OPT.point(name, y)
        if hasattr(p, "accepts") and not p.accepts(x):
            return np.nan
        return min(M.estimate_in(p, x, [tuple(M.Two(SEARCH_SHARE, v) for v in phases) for phases in M.launched_phases(TRIED, total * np.pi)]), 5.0)
    except (ValueError, np.linalg.LinAlgError):
        return np.nan


def returned_shift_kHz(name, y):
    """the light shift (kHz) of |2,+1> on the axis by the returned F = 2 repumper"""
    p, x = OPT.point(name, y)
    q = p.settings(x)
    model = p.model_at(q.B_G)
    tones_ = q.tones(model)[0]
    return float(1e3 / (2 * np.pi) * sum(abs(rabi) ** 2 * D / (model.S.gamma ** 2 + 2 * abs(rabi) ** 2 + 4 * D ** 2) for j, sublevel, _, rabi, D in model.couplings(tones_) if tones_[j].name == "F = 2 repumper" and sublevel == (2, 1)))


def launches(names=OPTIMIZED):
    """the configurations of the stage optimized for other launches of the two cooling beams with SEARCH_SHARE of every beam in LP02: the estimate for LAUNCHED_SUMS in the light searched for equal profiles, the light searched for the sum
    WORST from this light, from that for one mode and from both with 1.6 times the ratio of the two Rabi frequencies, and the cloud at this sum"""
    known, out = O.load(RESULTS, "optimized.json")["clouds"], {}
    turns = M.launched_phases(BATCHES, WORST * np.pi)
    lights = tuple((lambda k, i=i: M.Two(SEARCH_SHARE, turns[k][i])) for i in range(3))
    with Pool(WORKERS) as pool:
        for name in (n.replace("_", " ") for n in names):
            _, lower, upper, steps = OPT.box(name)
            lower, upper, key, q = np.array(lower, float), np.array(upper, float), name.replace(", ", "_").replace(" ", "_"), known[name]
            value = lambda points, total=WORST: np.array(pool.map(_launched, [(name, [float(v) for v in y], total) for y in points], chunksize=1))
            starts = [np.clip([y[0], y[1] + more, *y[2:]], lower, upper).tolist() for y in (q["y_two"], q["y"]) for more in (0.0, 0.2)]

            def search():
                n = value(starts)
                ends = [descent(lambda points: np.log(value(points)), np.array(starts[i]), lower, upper, steps, rounds=20) for i in np.argsort(np.where(np.isfinite(n), n, np.inf))[:2]]
                y, n, record = min(ends, key=lambda e: e[1])
                return [y.tolist(), float(np.exp(n)), sum(e[2]["evaluations"] for e in ends)]
            y, n, _ = keep.unit(UNITS, "launches_" + key, [starts, SEARCH_SHARE, WORST, TRIED], search)
            held = keep.unit(UNITS, "launches_held_" + key, [q["y_two"], SEARCH_SHARE, LAUNCHED_SUMS, TRIED], lambda: [float(value([q["y_two"]], total)[0]) for total in LAUNCHED_SUMS])
            p, x = OPT.point(name, y)
            cloud = keep.unit(UNITS, "launches_cloud_" + key, [y, SEARCH_SHARE, WORST, LAUNCHED_ATOMS, BATCHES], lambda: _brief(M.evaluate([(p, x, *lights)], LAUNCHED_ATOMS, CAMPAIGN, pool, EN.FAST_TENSOR, BATCHES, OPT.home(name))[0], OPT.home(name)))
            out[name] = dict(y=y, estimate=n, held=held, cloud=cloud, returned_kHz=returned_shift_kHz(name, q["y_two"]))
            print("%-20s estimate %s for the sums %s of the phases over pi, %.4f searched at the last one. Cloud %.4f +- %.4f. The returned repumper shifts |2,+1> by %.0f kHz" % (
                name, ["%.4f" % v for v in held], LAUNCHED_SUMS, n, cloud["n_window"], cloud["sem_window"], out[name]["returned_kHz"]), np.round(y, 2).tolist(), flush=True)
            before = O.load(RESULTS, "launches.json")["clouds"] if os.path.exists(os.path.join(RESULTS, "launches.json")) else {}
            O.save(RESULTS, "launches.json", dict(share=SEARCH_SHARE, sum_over_pi=WORST, sums=LAUNCHED_SUMS, atoms=LAUNCHED_ATOMS, clouds={**before, **out}))


STAGES = dict(shares=shares, optimized=optimized, launch=launch, launches=launches, lengths=lengths, tones=tones, headline=headline)

if __name__ == "__main__":
    if sys.argv[1:] in (["-h"], ["--help"]):
        sys.exit(print(__doc__))
    for name in sys.argv[1:] or list(STAGES):
        print(name, flush=True)
        if ":" in name:
            name, arg = name.split(":")
            STAGES[name]((arg,))
        else:
            STAGES[name]()
