"""The computations of chapter 47. Each stage writes a file in results/, which plots.py and checks.py read:

    python run.py optics        results/optics.json      the modes that a beam excites, against the size of an iris in front of the launch lens, against the displacements of the focus, of the beam and of the iris, and against the
                                                         number of modes kept. Within two minutes on one core
    python run.py centered      results/centered.json    the clock pair of the D2 line with one EOM in beams centered on the core: clouds with an iris for every beam and with Gaussian beams in fibers of five lengths, and the
                                                         estimate against the size of the iris. Three hours on eight cores
    python run.py displaced     results/displaced.json   the same pair with the launch of the cooling light beside the axis: the estimate against the displacement for two images of the returned light, clouds on the
                                                         axis and for two displacements, and one cloud in cooling beams of equal profiles. Two hours on eight cores
    python run.py sets          results/sets.json        the same pair in the 32 likely sets of conditions of chapter 24 with an iris of fixed size for every beam and with all the light in LP01, the light searched again for each.
                                                         Four hours on eight cores
    python run.py headline      results/headline.json    the mean of the clouds with an iris for every beam, for the map of the chapters

The light is that for one mode (chapter 14), in pure light with half of it returned. The returned beam is the image of the end of the fiber near the atoms, as the double pass through the acousto-optic modulator makes it. Every
part is stored in units/ and read back by a run that was stopped. RUN_WORKERS sets the number of processes (default 8). A process of the clouds of displaced takes 1.1 GB of memory."""
import contextlib
import importlib.util
import io
import json
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from multiprocessing import get_context

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, ROOT)


def tolerances():
    """the program of chapter 24. In a process with an apparatus in APPARATUS_DRAW it sets the lattice and the start of this apparatus, before core loads"""
    spec = importlib.util.spec_from_file_location("tolerances_run", os.path.join(ROOT, "chapters", "24_tolerances", "run.py"))
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


TOLERANCES = tolerances() if "APPARATUS_DRAW" in os.environ else None
import numpy as np                                                 # noqa: E402
from scipy.integrate import trapezoid                              # noqa: E402
from scipy.special import erfinv, j0, jn_zeros                     # noqa: E402
from core import ensemble as EN, keep, launch as L, modes as M, optima as OPT, optimize as O, places          # noqa: E402

RESULTS, UNITS = os.path.join(HERE, "results"), os.path.join(HERE, "units")
WORKERS = int(os.environ.get("RUN_WORKERS", "8"))
CAMPAIGN, NAME = "chapter 19", "D2 clock, EOM"                     # the atoms and the random numbers are those of the clouds of chapter 19
FOCAL_MM = 150.0                                                   # of the launch lens
EDGE, RADIUS = 3.83, 5.745                                         # the iris and the 1/e^2 radius of the cooling beam in front of the lens, in units of f / (k a) (core.launch)
LATTICE_EDGE, LATTICE_RADIUS = 4.39, 3.512                         # the same for the lattice beams at 1064 nm
GAUSSIAN_UM = 18.4                                                 # the radius of a Gaussian beam at the end of the fiber that excites no LP02 (chapter 19)
LENGTHS_MM = (1500.0, 1501.7, 1503.4, 1505.1, 1506.8)              # of the fiber. They turn the phases of LP02 and of LP11, with beat lengths of 2.8 and 7.7 mm, by even steps
PLACES, BELOW_MM, RMS_MM = 16, 6.0, 1.1                            # the places of the atoms along the cloud, its distance from the upper end of the fiber, and its rms length
EACH, EACH_BESIDE = 137, 274                                       # atoms at each place, for beams on the axis and beside it
SIZES = (0.92, 0.95, 0.97, 1.0, 1.03, 1.05, 1.08)                  # the radius of the iris over its best value, the beam held
SHIFTS_UM, FOLLOWED_UM = (0.0, 0.5, 1.0, 2.0, 3.0), (0.0, 1.0, 2.0)          # displacements of the focus, and those of the clouds
IMAGES = ("same side", "opposite side")                            # where the returned light of a point of the fiber end arrives: a cat's eye returns it to the point, a flat mirror behind one lens to the opposite one
EQUAL, DEEPER_MM = "equal profiles", 7.74                          # two tests: both cooling beams with the profile of the forward one, and the cloud one beat length of LP11 below the end, where a cat's eye gives both beams the same center


SET_ATOMS, SET_PLACES, SPREAD_MM = 896, (16, 4), 23.2             # of the stage sets: the atoms of a cloud, the places along it with the irises and with LP01 alone, and the range of the lengths of the fiber beyond 1.5 m


def settings():
    y = next(q["y"] for q in O.load(os.path.join(places.folder(ROOT, "14_polarization"), "results"), "equal.json")["rows"] if q["name"] == NAME and q["extinction_dB"] is None)
    return y, OPT.point(NAME, y)


def height(k):
    """the distance of the place k from the center of the cloud, mm"""
    return RMS_MM * np.sqrt(2) * float(erfinv(2 * (k + 0.5) / PLACES - 1))


def centered_beam(kind, wavelength_nm, size=1.0, modes=L.MODES):
    """the fields on the axis of the modes LP0m of a centered beam: "iris" with an iris of size times the best radius, the beam held, or "Gaussian" without one"""
    if kind == "Gaussian":
        return tuple(M.of_gaussian(GAUSSIAN_UM, modes))
    if wavelength_nm > 1000:
        return M.of_iris(LATTICE_EDGE, LATTICE_RADIUS / LATTICE_EDGE, modes, 0.0, wavelength_nm)
    return M.of_iris(size * EDGE, RADIUS / (size * EDGE), modes)


class Centered:
    """the light of centered beams at a place of the cloud: "lattice", the "forward" cooling beam from the lower end, or the "returned" one. without names modes LP0m that the cooling beams are given without"""

    def __init__(self, what, length_mm, kind, size=1.0, modes=L.MODES, below_mm=BELOW_MM, without=()):
        self.what, self.length_mm, self.kind, self.size, self.modes, self.below_mm, self.without = what, length_mm, kind, size, modes, below_mm, without

    def __repr__(self):
        return "%s in %g mm, %s, size %g, %d modes, %g mm below the end" % (self.what, self.length_mm, self.kind, self.size, self.modes, self.below_mm) + "".join(", without LP0%d" % m for m in self.without)

    def __call__(self, k):
        up, down = self.length_mm - self.below_mm - height(k), self.below_mm + height(k)
        beam = lambda nm, way: M.further(M.Several(tuple(0.0 if m + 1 in self.without and nm < 1000 else c for m, c in enumerate(centered_beam(self.kind, nm, self.size, self.modes)))), nm, way)
        if self.what == "lattice":
            return M.Crossed(beam(1064.0, up), beam(1064.0, down))
        return beam(780.24, up if self.what == "forward" else self.length_mm + down)


def centered_lights(length_mm, kind, size=1.0, modes=L.MODES, without=()):
    return tuple(Centered(what, length_mm, kind, size, modes, without=without) for what in ("lattice", "forward", "returned"))


def displaced_lights(length_mm, shift_um, image, k, below_mm=BELOW_MM):
    """(lattice, forward cooling light, returned cooling light) at the place k for a focus shift_um from the axis. The lattice stays centered"""
    up, down, c = length_mm - below_mm - height(k), below_mm + height(k), L.launched(EDGE, RADIUS, shift_um)
    forward = L.Light(c, up)
    return Centered("lattice", length_mm, "iris", below_mm=below_mm)(k), forward, forward if image == EQUAL else L.Light(c, length_mm + down, inverted=image == IMAGES[1])


def brief(s):
    return {k: s[k] for k in ("n_window", "sem_window", "n_10ms", "sem", "P0", "lost_10ms")}


def _estimate_centered(job):
    y, length, kind, size, modes, k, without = job
    p, x = settings()[1]
    return M.estimate_in(p, x, [tuple(light(k) for light in centered_lights(length, kind, size, modes, without))])


def _estimate_displaced(job):
    y, length, shift, image, k, *deeper = job
    p, x = settings()[1]
    return keep.unit(UNITS, "estimate_%g_%g_%s_%d%s" % (length, shift, image.split()[0], k, "_%g" % deeper[0] if deeper else ""), list(job), lambda: L.estimate(p, x, *displaced_lights(length, shift, image, k, *deeper))[0])


def _cloud_displaced(job):
    y, length, shift, image, k = job
    p, x = settings()[1]

    def follow():
        kept, res = L.batch(p, x, *displaced_lights(length, shift, image, k), EACH_BESIDE, k, CAMPAIGN)
        return dict(kept=kept, window=[float(v) if np.isfinite(v) else None for v in res["window"]])
    return keep.unit(UNITS, "cloud_%g_%g_%s_%d" % (length, shift, image.split()[0], k), [y, length, shift, image, k, EACH_BESIDE, L.RINGS, L.SECTORS], follow)


def mean_of(parts):
    """core.launch.mean of stored places"""
    return L.mean([(q["kept"], dict(window=np.array([np.nan if v is None else v for v in q["window"]]))) for q in parts])


def into_core(shifts_um):
    """the share of the light behind the iris that falls into the core, for a focus at these distances from the axis. All of it is guided"""
    q, r = np.linspace(0, EDGE, 2001), np.linspace(0, 12, 24001)       # r in units of the radius of the core
    lens = np.exp(-(q / RADIUS) ** 2)
    field = np.concatenate([trapezoid(j0(np.outer(v, q)) * lens * q, q, axis=1) for v in np.array_split(r, 60)])
    out = []
    for d in np.asarray(shifts_um) / M.trap.core_radius_um():
        inside = np.where(r < 1, 1.0, 0.0) if d == 0 else np.arccos(np.clip((r * r + d * d - 1) / np.maximum(2 * r * d, 1e-12), -1, 1)) / np.pi          # the part of a circle about the focus that lies in the core
        out.append(float(trapezoid(field ** 2 * r * inside, r) / trapezoid(lens ** 2 * q, q)))
    return out


def cut_by(radii):
    """what an aperture behind the fiber, of this radius over the 1/e^2 radius of the light of LP01 there, puts into other modes once the light returns: the shares of LP02 and of all modes but LP01"""
    q, u = np.linspace(1e-6, 60.0, 600001), jn_zeros(0, 40)
    far = np.sqrt(2) * u[:, None] * j0(q) / (u[:, None] ** 2 - q ** 2)          # Eq. (2) of core.launch for l = 0
    edge = radii * np.interp(-np.exp(-2.0), -(far[0] / far[0, 0]) ** 2 * (q < 5), q)
    p = trapezoid(np.where(q < edge, far[0] * far * q, 0.0), q, axis=1) ** 2
    return dict(LP02=float(p[1] / p.sum()), outside=float(1 - p[0] / p.sum()))


def far_width(amplitudes):
    """the rms angle of the light behind the fiber, mrad"""
    u, w = np.array([jn_zeros(l, amplitudes.shape[1]) for l in range(len(amplitudes))]), np.abs(amplitudes) ** 2
    return float(1e3 * np.sqrt((w * u ** 2).sum() / w.sum()) * 0.78024 / (2 * np.pi * M.trap.core_radius_um()))


def optics():
    q = L.per_mm(FOCAL_MM)
    turned = lambda t, **more: L.launched(EDGE, RADIUS, 0.0, 1e-3 * t * FOCAL_MM * q, 1e-3 * t * FOCAL_MM * q, panels=120, angles=512, **more)          # by t mrad: beam and iris move together
    across = np.arange(0.0, 31.0)
    guided = lambda c: float(abs(c[0, 0]) ** 2)
    row = lambda c: dict(LP01=guided(c), outside=float(1 - L.shares(c)[0, 0]), **{"LP%d%d" % (l, m + 1): float(L.shares(c)[l, m]) for l, m in ((1, 0), (0, 1), (2, 0))})
    many = dict(orders=3, modes=160, panels=120)
    sizes = np.linspace(0.85, 1.15, 31)
    out = dict(per_mm=q, iris_mm=EDGE / q, beam_mm=RADIUS / q, lattice_iris_mm=LATTICE_EDGE / L.per_mm(FOCAL_MM, 1064.0), lattice_beam_mm=LATTICE_RADIUS / L.per_mm(FOCAL_MM, 1064.0),
               kept=[dict(modes=n, iris=float(1 - L.shares(L.launched(EDGE, RADIUS, orders=1, modes=n, panels=120))[0, 0]), gaussian=float(1 - L.shares(L.launched(None, 2 * M.trap.core_radius_um() / GAUSSIAN_UM, orders=1, modes=n, panels=120))[0, 0]),
                          lattice=float(1 - L.shares(L.launched(LATTICE_EDGE, LATTICE_RADIUS, orders=1, modes=n, panels=120))[0, 0])) for n in (4, 8, 16, 24, 40, 80, 160)],
               sizes=[dict(size=float(s), **row(L.launched(s * EDGE, RADIUS, **many))) for s in sizes],
               aperture=[dict(radii=w, **cut_by(w)) for w in (1.5, 2.0, 2.5, 3.0)],
               mode=[dict(error=e, **row(L.launched((1 + e) * EDGE, (1 + e) * RADIUS, **many))) for e in (-0.06, -0.03, 0.03, 0.06)],
               gaussian=row(L.launched(None, 2 * M.trap.core_radius_um() / GAUSSIAN_UM, **many)), lattice=row(L.launched(LATTICE_EDGE, LATTICE_RADIUS, **many)),
               focus=[dict(um=float(d), **row(L.launched(EDGE, RADIUS, float(d), orders=8, modes=24))) for d in np.linspace(0, 3, 13)],
               tilt=[dict(mrad=float(t), **row(turned(t, orders=6, modes=24))) for t in np.linspace(0, 2, 9)],
               scan=[dict(um=float(d), core=v) for d, v in zip(across, into_core(across))], width=[dict(mrad=t, rms=far_width(turned(t, orders=16, modes=24))) for t in (0.0, 5.0, 10.0, 15.0)],
               iris=[dict(mm=float(v), **row(L.launched(EDGE, RADIUS, 0.0, 0.0, v * q, orders=6, modes=24, panels=120, angles=512))) for v in np.linspace(0, 0.3, 7)])
    O.save(RESULTS, "optics.json", out)
    best = min(out["sizes"], key=lambda r: r["outside"])
    print("iris %.3f mm, beam %.3f mm, least light outside LP01 %.4f percent at %.2f times this iris" % (out["iris_mm"], out["beam_mm"], 100 * best["outside"], best["size"]), flush=True)


def centered():
    y, (p, x) = settings()
    out = {}
    with get_context("spawn").Pool(WORKERS) as pool:
        def table(name, kind, sizes, modes, without=()):
            jobs = [(y, length, kind, s, modes, k, without) for s in sizes for length in LENGTHS_MM for k in range(PLACES)]
            v = keep.unit(UNITS, name, [y, LENGTHS_MM, kind, sizes, modes, PLACES] + ([without] if without else []), lambda: np.reshape(pool.map(_estimate_centered, jobs, chunksize=2), (len(sizes), len(LENGTHS_MM), PLACES)).mean(2).tolist())
            print("%-11s %s" % (name, np.round(v, 4).tolist()), flush=True)
            return v
        out.update(sizes=SIZES, more_modes=table("more_modes", "iris", (1.0,), 24)[0], more_sizes=table("more_sizes", "iris", (0.97, 1.03), 24), without_02=table("without_02", "iris", (0.97, 1.03), L.MODES, (2,)), gaussian_estimates=table("gaussian", "Gaussian", (1.0,), L.MODES)[0], estimates=table("sizes", "iris", SIZES, L.MODES))
        for kind in ("iris", "Gaussian"):
            out[kind] = []
            for length in LENGTHS_MM:
                s = keep.unit(UNITS, "centered_%s_%g" % (kind, length), [y, length, kind, EACH, PLACES], lambda: brief(M.evaluate([(p, x, *centered_lights(length, kind))], EACH * PLACES, CAMPAIGN, pool, EN.FAST_TENSOR, PLACES, (1, -1))[0]))
                out[kind].append(dict(length_mm=length, **s))
                print("%-9s %.1f mm: %.4f +- %.4f" % (kind, length, s["n_window"], s["sem_window"]), flush=True)
    O.save(RESULTS, "centered.json", dict(name=NAME, lengths_mm=LENGTHS_MM, atoms=EACH * PLACES, **out))


def displaced():
    y, _ = settings()
    jobs = [(y, length, d, image, k) for d in SHIFTS_UM for image in (IMAGES if d else IMAGES[:1]) for length in LENGTHS_MM for k in range(PLACES)]
    test = FOLLOWED_UM[-1]
    jobs += [(y, length, test, EQUAL, k) for length in LENGTHS_MM for k in range(PLACES)] + [(y, length, test, IMAGES[0], k, DEEPER_MM) for length in LENGTHS_MM for k in range(PLACES)]
    follow = [(y, length, d, IMAGES[0], k) for d in FOLLOWED_UM for length in LENGTHS_MM for k in range(PLACES)] + [(y, LENGTHS_MM[-1], test, EQUAL, k) for k in range(PLACES)]
    with get_context("spawn").Pool(WORKERS) as pool:
        n = dict(zip([j[1:] for j in jobs], pool.map(_estimate_displaced, jobs, chunksize=1)))
        print("estimates", flush=True)
    with get_context("spawn").Pool(max(1, WORKERS // 2)) as pool:          # these processes hold the sites at every place of the core
        parts = dict(zip([j[1:] for j in follow], pool.map(_cloud_displaced, follow, chunksize=1)))
    over = lambda d, image, *deeper: [float(np.mean([n[(length, d, image, k, *deeper)] for k in range(PLACES)])) for length in LENGTHS_MM]
    rows = [dict(um=d, image=image, estimates=over(d, image)) for d in SHIFTS_UM for image in (IMAGES if d else IMAGES[:1])]
    tests = dict(um=test, equal=over(test, EQUAL), deeper_mm=DEEPER_MM, deeper=over(test, IMAGES[0], DEEPER_MM))
    clouds = []
    for d in FOLLOWED_UM:
        for length in LENGTHS_MM:
            v, sem, lost, _ = mean_of([parts[length, d, IMAGES[0], k] for k in range(PLACES)])
            clouds.append(dict(um=d, image=IMAGES[0], length_mm=length, n_window=v, sem_window=sem, lost_10ms=lost))
            print("%.1f um, %.1f mm: %.4f +- %.4f" % (d, length, v, sem), flush=True)
    v, sem, lost, _ = mean_of([parts[LENGTHS_MM[-1], test, EQUAL, k] for k in range(PLACES)])
    tests["equal_cloud"] = dict(length_mm=LENGTHS_MM[-1], n_window=v, sem_window=sem, lost_10ms=lost)
    print("%.1f um, %.1f mm, equal profiles: %.4f +- %.4f" % (test, LENGTHS_MM[-1], v, sem), flush=True)
    O.save(RESULTS, "displaced.json", dict(name=NAME, lengths_mm=LENGTHS_MM, places=PLACES, atoms=EACH_BESIDE * PLACES, rows=rows, tests=tests, clouds=clouds))


class Kept(Centered):
    """the light of centered beams whose irises have the best size for the mode of config.py, in a core grown times as wide"""

    def __init__(self, what, length_mm, grown):
        super().__init__(what, length_mm, "iris")
        self.grown = grown

    def __repr__(self):
        return "fixed iris, core %.4f, " % self.grown + super().__repr__()

    def __call__(self, k):
        up, down = self.length_mm - self.below_mm - height(k), self.below_mm + height(k)
        edge = lambda nm: (LATTICE_EDGE * self.grown, LATTICE_RADIUS / LATTICE_EDGE, self.modes, 0.0, nm) if nm > 1000 else (EDGE * self.grown, RADIUS / EDGE, self.modes)
        beam = lambda nm, way: M.further(M.Several(tuple(M.of_iris(*edge(nm)))), nm, way)
        if self.what == "lattice":
            return M.Crossed(beam(1064.0, up), beam(1064.0, down))
        return beam(780.24, up if self.what == "forward" else self.length_mm + down)


def one_set():
    """in a process of its own: the light searched for one apparatus with all the light in LP01, the cloud behind the irises and the one in LP01 alone, as one line of JSON"""
    from core.collisions import Partners
    q, said = TOLERANCES.DRAW, io.StringIO()
    with contextlib.redirect_stdout(said):
        TOLERANCES.optimized_case()
    found = json.loads(said.getvalue().strip().splitlines()[-1])
    p, x = TOLERANCES.own_problem(NAME, found["y"], q, 0.0)
    p.partners = Partners(q["partners"], q["T_uK"]) if q["partners"] else None
    grown = q["radius_um"] / 19.0
    shares = M.shares_of(M.of_iris(EDGE * grown, RADIUS / EDGE, 24))
    out = dict(y=found["y"], estimate=found["estimate"], start=found["start"], outside=float(1 - shares[0] / shares.sum()))
    for tag, light, places_along in (("iris", [Kept(what, q["length_mm"], grown) for what in ("lattice", "forward", "returned")], SET_PLACES[0]), ("alone", (0.0, 0.0), SET_PLACES[1])):
        s = M.evaluate([(p, x, *light)], SET_ATOMS, "iris sets", TOLERANCES._Serial(), dict(TOLERANCES.NUMERICS, levels=24), places_along, (1, -1))[0]
        out[tag] = {k: s[k] for k in ("n_window", "sem_window", "lost_10ms", "P0")}
    print(json.dumps(out))


def sets():
    t = tolerances()
    name = "87 " + NAME
    drawn, known = t.draws(), O.load(t.RESULTS, "optimized.json")["clouds"][name]          # drawn once, before the threads start: the Sobol sequence of scipy is not made for several threads

    def of(k):
        q = dict(drawn[k], share=0.0, scatter_mG=t.SCATTER_OWN_MG, isotope="87", cloud=NAME, rounds=8, cloudless=True, length_mm=1500.0 + SPREAD_MM * ((0.5 + 0.6180339887 * k) % 1.0))

        def compute():
            r = subprocess.run([sys.executable, os.path.abspath(__file__), "one_set"], stdout=subprocess.PIPE, text=True, cwd=HERE, env=dict(os.environ, APPARATUS_DRAW=json.dumps(dict(q, starts=[known[str(k)]["y"]] + t.own_starts(name, q)[:4]))))
            if r.returncode:
                raise RuntimeError("the set %d failed" % k)
            return json.loads(r.stdout.strip().splitlines()[-1])
        s = keep.unit(UNITS, "set_%02d" % k, [q, SET_ATOMS, SET_PLACES, EDGE, RADIUS, LATTICE_EDGE, LATTICE_RADIUS, BELOW_MM, RMS_MM], compute)
        print("set %2d: %.4f +- %.4f behind the irises, %.4f +- %.4f in LP01 alone, %.4f with %.1f percent in LP02" % (k, s["iris"]["n_window"], s["iris"]["sem_window"], s["alone"]["n_window"], s["alone"]["sem_window"], known[str(k)]["n_window"],
              100 * known[str(k)]["share"]), flush=True)
        return dict(set=k, length_mm=q["length_mm"], radius_um=q["radius_um"], **s, before=dict({n: known[str(k)][n] for n in ("n_window", "sem_window")}, share=known[str(k)]["share"]))
    with ThreadPoolExecutor(WORKERS) as pool:
        rows = list(pool.map(of, range(len(drawn))))
    O.save(RESULTS, "sets.json", dict(name=NAME, atoms=SET_ATOMS, rows=rows))


def headline():
    """the clock pair behind the irises with the focus on the axis, over the five lengths, for the map of the chapters"""
    rows = [r for r in O.load(RESULTS, "displaced.json")["clouds"] if r["um"] == 0]
    O.save(RESULTS, "headline.json", dict(n_window=float(np.mean([r["n_window"] for r in rows])), sem=float(np.sqrt(np.sum([r["sem_window"] ** 2 for r in rows])) / len(rows)), start="default", label="%s, irises",
                                          what="D2 line, clock pair with one EOM, an iris in front of the launch lens of every beam, mean over five lengths of the fiber, moving clouds, 7 to 10 ms"))


STAGES = dict(optics=optics, centered=centered, displaced=displaced, sets=sets, headline=headline)

if __name__ == "__main__":
    if sys.argv[1:] in (["-h"], ["--help"]):
        sys.exit(print(__doc__))
    if sys.argv[1:] == ["one_set"]:
        one_set()
        sys.exit()
    for name in sys.argv[1:] or list(STAGES):
        print(name, flush=True)
        STAGES[name]()
