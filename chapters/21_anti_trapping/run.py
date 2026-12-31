"""The computations of chapter 21. Each stage writes a file in results/, which plots.py and checks.py read:

    python run.py rest          results/rest.json      atoms at rest at several distances from the axis, at the settings of four clouds, with the excited sublevels in the potential of
                                                        the ground state and in their own (core.d1.CoherentModel.excited_potential), from the master equation of the site
    python run.py scale         results/scale.json     the same atoms on the axis with an excited potential of zero to four times its size, and with more axial levels
    python run.py mean          results/mean.json      atoms of the D1 line at rest with the mean of the excited potential in each axial level alone, which shifts the detuning
    python run.py clouds        results/clouds.json    the four moving clouds with and without the excited potential, on the same atoms with the same random numbers
    python run.py headline      results/headline.json  the cloud of the design of chapter 13 with the excited potential, for the first page

The clouds are those of core.clouds, in the model with every coherence. Every case is stored in units/ and read back by a run that was stopped. RUN_WORKERS sets the number of
processes (default 8)."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
import numpy as np                                                 # noqa: E402
from core import cloud, clouds as CL, d1, ensemble as EN, keep, manifold as MF, motion as MO, optimize as O, parameters as par          # noqa: E402

RESULTS, UNITS = os.path.join(HERE, "results"), os.path.join(HERE, "units")
WORKERS = int(os.environ.get("RUN_WORKERS", "8"))
CLOUDS = ("D2 tone", "D1", "D2 stretched", "D1 stretched")
RADII_UM = (0.0, 4.0, 8.0, 11.0, 14.0, 16.5)                       # the distances of the atoms from the axis. The cut of core.cloud lies at 20 um
LEVELS, MORE = 14, 20                                              # axial levels of a site, and those of the test
SCALES = (0.0, 1.0, 2.0, 4.0)                                      # of the excited potential less that of the ground state


def _rest(job):
    """<n> after 10 ms of an atom at rest, its photons and the fraction lost, with the excited potential at scale times its size"""
    name, r_um, scale, levels = job
    p = CL.problem(name)
    p.coherent = True                                              # the clock pair of the D1 line as well: the excited sublevels then stay in the density matrix
    lift = d1.CoherentModel.excited_lift
    d1.CoherentModel.excited_potential, d1.CoherentModel.excited_lift = scale != 0.0, lambda self: scale * lift(self)
    try:
        site = cloud.Site(p, r_um)
        L = site.build(p.settings(CL.design(name)), min(levels, site.N), 4)
        rho = L.evolve_quick(site._model.start(L, par.STARTS["default"][1], state=CL.home(name)), 1e4, order=8, tol=1e-8)
        return dict(name=name, r_um=r_um, scale=scale, levels=levels, n_10ms=MF.occupation(L, rho), lost=1.0 - float(np.real(L.trace(rho))))
    finally:
        d1.CoherentModel.excited_potential, d1.CoherentModel.excited_lift = False, lift


def _store(job):
    return keep.unit(UNITS, "%s_%g_%g_%d" % (job[0].replace(" ", "_"), *job[1:]), [list(job), CL.design(job[0]).tolist()], lambda: _rest(job))


def rest():
    jobs = [(n, r, s, LEVELS) for n in CLOUDS for r in RADII_UM for s in (0.0, 1.0)]
    with Pool(WORKERS) as pool:
        rows = pool.map(_store, jobs, chunksize=1)
    O.save(RESULTS, "rest.json", dict(levels=LEVELS, rows=rows))
    for a, b in zip(rows[::2], rows[1::2]):
        print("%-13s %4.1f um  <n> = %.5f and %.5f, %+.1f percent" % (a["name"], a["r_um"], a["n_10ms"], b["n_10ms"], 100 * (b["n_10ms"] / a["n_10ms"] - 1)), flush=True)


def scale():
    jobs = [(n, 0.0, s, LEVELS) for n in CLOUDS for s in SCALES] + [(n, 0.0, s, MORE) for n in CLOUDS for s in (0.0, 1.0)]
    with Pool(WORKERS) as pool:
        rows = pool.map(_store, jobs, chunksize=1)
    O.save(RESULTS, "scale.json", dict(rows=rows))
    for q in rows:
        print("%-13s scale %g, %d levels  <n> = %.5f" % (q["name"], q["scale"], q["levels"], q["n_10ms"]), flush=True)


MEAN_UM = (0.0, 11.0, 14.0)


def _mean(r_um):
    whole = MO.Lattice.depth_operator
    MO.Lattice.depth_operator = lambda self, N: np.diag(np.diag(whole(self, N)))
    try:
        return _rest(("D1", r_um, 1.0, LEVELS))
    finally:
        MO.Lattice.depth_operator = whole


def mean():
    rest_ = {(q["name"], q["r_um"], q["scale"]): q["n_10ms"] for q in O.load(RESULTS, "rest.json")["rows"]}
    with Pool(WORKERS) as pool:
        rows = keep.unit(UNITS, "mean", [list(MEAN_UM), LEVELS], lambda: pool.map(_mean, MEAN_UM, chunksize=1))
    out = [dict(r_um=r, change=q["n_10ms"] / rest_["D1", r, 0.0] - 1, whole=rest_["D1", r, 1.0] / rest_["D1", r, 0.0] - 1) for r, q in zip(MEAN_UM, rows)]
    O.save(RESULTS, "mean.json", dict(rows=out))
    for q in out:
        print("%4.1f um  mean alone %+.1f percent, whole potential %+.1f percent" % (q["r_um"], 100 * q["change"], 100 * q["whole"]), flush=True)


COUNT = {"D1": 8800, "D2": 4400}                                    # atoms of a cloud


def _own():
    """in a worker: the excited sublevels move in their own potential"""
    d1.CoherentModel.excited_potential = True


def clouds(names=CLOUDS):
    out = {}
    for name in names:
        name = name.replace("_", " ")
        count, p, x = COUNT[CL.line(name)], CL.problem(name), CL.design(name)
        p.coherent = True

        def compute():
            numerics = dict(CL.numerics(name), batch=count // 20)
            run_ = lambda pool: EN.evaluate(p, [x], count, "chapter 21", pool, state=CL.home(name), numerics=numerics, keep=True)[0]
            with Pool(WORKERS) as pool:
                (a, plain) = run_(pool)
            with Pool(WORKERS, initializer=_own) as pool:
                (b, own) = run_(pool)
            change, sem = EN.paired(EN.cloud(count, "chapter 21", numerics["levels"]), own, plain, a["times_us"], window=True)
            return dict(plain=CL.short(a, name), own=CL.short(b, name), change=change, change_sem=sem, atoms=count)
        out[name] = keep.unit(UNITS, "cloud_%s" % name.replace(" ", "_"), [x.tolist(), count], compute)
        q = out[name]
        print(name, "%.4f and %.4f, change %+.1f +- %.1f percent" % (q["plain"]["n_window"], q["own"]["n_window"], 100 * q["change"] / q["plain"]["n_window"], 100 * q["change_sem"] / q["plain"]["n_window"]), flush=True)
    before = O.load(RESULTS, "clouds.json")["clouds"] if os.path.exists(os.path.join(RESULTS, "clouds.json")) else {}
    O.save(RESULTS, "clouds.json", dict(clouds={**before, **out}))


def headline():
    """what the potential of the excited sublevels changes in the design of chapter 13, for the map of the chapters"""
    q = O.load(RESULTS, "clouds.json")["clouds"]["D2 tone"]
    n = q["plain"]["n_window"]
    O.save(RESULTS, "headline.json", dict(n_window=q["own"]["n_window"], change_percent=100 * q["change"] / n, change_sem=100 * q["change_sem"] / n, label="%+.0f ± %.0f percent" % (100 * q["change"] / n, 100 * q["change_sem"] / n), start="default",
                                          what="the change of <n> by the excited sublevels in their own potential, D2 line, the design of chapter 13"))


STAGES = dict(rest=rest, scale=scale, mean=mean, clouds=clouds, headline=headline)

if __name__ == "__main__":
    if sys.argv[1:] in (["-h"], ["--help"]):
        sys.exit(print(__doc__))
    for name in sys.argv[1:] or list(STAGES):
        print(name, flush=True)
        STAGES[name]()
