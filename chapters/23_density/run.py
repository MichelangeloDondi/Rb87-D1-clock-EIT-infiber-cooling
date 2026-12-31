"""The computations of chapter 23. Each stage writes a file in results/, which plots.py and checks.py read:

    python run.py clouds        results/clouds.json    four clouds whose atoms share their sites with 0 to 20 others and collide with them (core.collisions), on the same atoms with the
                                                         same random numbers, from the start of the study
    python run.py response      results/response.json  the same clouds from the axial ground level, with one round of collisions at the start: how long the light takes to remove what a
                                                         collision gives
    python run.py probe         results/probe.json     the photons that an atom of the same clouds scatters against time, at the power of the probe and at half of it
    python run.py long          results/long.json      the stretched pair on the D2 line with 10 partners over 100 ms, while the collisions cool the motion across the core and the
                                                         partners follow the radial temperature of Eq. (A4)
    python run.py few           results/few.json       the clock pair with one EOM on the D2 line, in the light for one atom, with 1.4 and with 14 partners, in clouds with random numbers of their own
    python run.py headline      results/headline.json  <n> of the four clouds with 10^4 atoms and what a partner adds, for the first page and the pages of docs/

The clouds are those of core.clouds, in the model with every coherence and with 24 axial levels, since a collision gives several quanta. Every cloud is stored in units/ and read back by
a run that was stopped. RUN_WORKERS sets the number of processes (default 10)."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
import numpy as np                                                 # noqa: E402
from core import clouds as CL, ensemble as EN, keep, optimize as O, orbits as OB, trajectories as TR          # noqa: E402
from core.collisions import Collisions, CoolingPartners, Partners          # noqa: E402

RESULTS, UNITS = os.path.join(HERE, "results"), os.path.join(HERE, "units")
WORKERS = int(os.environ.get("RUN_WORKERS", "10"))
CAMPAIGN = "chapter 23"
CLOUDS = ("D2 tone", "D2 stretched", "D1 stretched", "D1")
PARTNERS = (0, 2, 5, 10, 20)
COUNT, LEVELS = 2200, 24


def problem(name, number, T_uK=200.0):
    p = CL.problem(name)
    p.partners = Partners(number, T_uK) if number else None
    return p


def follow(pool, name, numbers, T_uK=200.0, start="default", part="clouds"):
    x = CL.design(name)
    numerics = dict(CL.numerics(name), levels=LEVELS, batch=COUNT // 10)

    def compute():
        res = EN.evaluate(None, [(problem(name, n, T_uK), x) for n in numbers], COUNT, CAMPAIGN, pool, state=CL.home(name), numerics=numerics, keep=True, start=start)
        cld, base = EN.cloud(COUNT, CAMPAIGN, LEVELS, start), res[0][1]
        return [dict(partners=n, change=EN.paired(cld, r, base, s["times_us"], window=True), **CL.short(s, name)) for n, (s, r) in zip(numbers, res)]
    return keep.unit(UNITS, "%s_%s_%g" % (part, name.replace(" ", "_"), T_uK), [x.tolist(), list(numbers), COUNT, LEVELS, start], compute)


def clouds(names=CLOUDS):
    out = {}
    with Pool(WORKERS) as pool:
        for name in names:
            name = name.replace("_", " ")
            out[name] = follow(pool, name, PARTNERS)
            print(name, "  ".join("%d: %.4f +- %.4f" % (r["partners"], r["n_window"], r["sem_window"]) for r in out[name]), flush=True)
    before = O.load(RESULTS, "clouds.json")["clouds"] if os.path.exists(os.path.join(RESULTS, "clouds.json")) else {}
    O.save(RESULTS, "clouds.json", dict(count=COUNT, T_uK=200.0, clouds={**before, **out}))


class Once:
    """partners with whom the atoms collide in the first time step alone"""

    def __init__(self, number, T_uK):
        self.on, self.off = Partners(number, T_uK), Partners(0, T_uK)

    def at(self, t_us):
        return self.on if t_us == 0 else self.off


RESPONSE_MS, RESPONSE_PARTNERS, RESPONSE_COUNT = np.array([0.02, 0.05, 0.1, 0.2, 0.3, 0.5, 0.7, 1.0, 1.5, 2.0, 3.0, 4.0]), 5000, 3300


def _response(job):
    """n of a batch of atoms at RESPONSE_MS, and the number of collisions of each"""
    name, x, numerics, pos, vel, seeds, number = job
    sites = TR.sites_for(CL.problem(name), x, numerics["nodes"], numerics["levels"], numerics["step_us"])
    sites.collisions = Collisions(Once(number, 200.0), seeds[0])
    r = TR.follow(sites, pos, vel, np.zeros(len(pos), int), 1e3 * RESPONSE_MS, seeds, sublevels=[CL.home(name)] * len(pos))
    return r["n"], sites.collisions.each


def response(names=CLOUDS):
    """<n> per collision against the time after it: the difference of the same trajectories with and without the collisions, over the collisions per atom"""
    out, campaign = {}, CAMPAIGN + " response"
    with Pool(WORKERS) as pool:
        for name in names:
            name = name.replace("_", " ")
            x, numerics = CL.design(name), dict(CL.numerics(name), levels=LEVELS)

            def compute():
                cld = EN.cloud(RESPONSE_COUNT, campaign, LEVELS, "default")
                parts = np.array_split(np.arange(len(cld)), 12)
                jobs = [(name, x, numerics, cld.pos[c], cld.vel[c], TR.seeds("default", c, 1, campaign), n) for n in (RESPONSE_PARTNERS, 0) for c in parts]
                res = pool.map(_response, jobs, chunksize=1)
                hit, free = (np.concatenate([q[0] for q in res[a:a + 12]], axis=1) for a in (0, 12))
                per_atom = float(cld.mean(np.concatenate([q[1] for q in res[:12]]).astype(float))[0])
                n, sem, _ = TR.stratified((hit - free) / per_atom, cld.atom, cld.weights, cld.counts)
                return dict(times_ms=RESPONSE_MS.tolist(), n=n.tolist(), sem=sem.tolist(), per_atom=per_atom, count=len(cld))
            out[name] = keep.unit(UNITS, "response_%s" % name.replace(" ", "_"), [x.tolist(), RESPONSE_PARTNERS, RESPONSE_COUNT, RESPONSE_MS.tolist(), LEVELS, "weighted"], compute)
            print(name, "%.2f collisions per atom " % out[name]["per_atom"], "  ".join("%g ms: %.2f" % (t, n) for t, n in zip(out[name]["times_ms"], out[name]["n"])), flush=True)
    before = O.load(RESULTS, "response.json")["clouds"] if os.path.exists(os.path.join(RESULTS, "response.json")) else {}
    O.save(RESULTS, "response.json", dict(count=RESPONSE_COUNT, clouds={**before, **out}))


PROBE_MS, PROBE_COUNT = np.array([0.02, 0.05, 0.1, 0.2, 0.3, 0.5, 0.7, 1.0, 1.5, 2.0, 3.0, 5.0, 7.0, 10.0]), 1650


def _probe(job):
    name, power, numerics, pos, vel, levels, seeds = job
    sites = TR.sites_for(CL.dimmed(name, power), CL.design(name), numerics["nodes"], numerics["levels"], numerics["step_us"])
    r = TR.follow(sites, pos, vel, levels, 1e3 * PROBE_MS, seeds, sublevels=[CL.home(name)] * len(pos))
    return r["n"], np.where(np.isfinite(r["n"]), r["photons_t"], np.nan)


def probe(names=CLOUDS):
    out, campaign = {}, CAMPAIGN + " probe"
    with Pool(WORKERS) as pool:
        for name in names:
            name = name.replace("_", " ")
            numerics = CL.numerics(name)

            def compute(power):
                cld = EN.cloud(PROBE_COUNT, campaign, numerics["levels"], "default")
                res = pool.map(_probe, [(name, power, numerics, cld.pos[c], cld.vel[c], cld.levels[c], TR.seeds("default", c, 1, campaign)) for c in np.array_split(np.arange(len(cld)), 12)], chunksize=1)
                (n, n_sem), (photons, photons_sem) = (TR.stratified(np.concatenate([q[i] for q in res], axis=1), cld.atom, cld.weights, cld.counts)[:2] for i in (0, 1))
                return dict(power=power, n=n.tolist(), n_sem=n_sem.tolist(), photons=photons.tolist(), photons_sem=photons_sem.tolist())
            out[name] = [keep.unit(UNITS, "probe_%s_%g" % (name.replace(" ", "_"), power), [CL.design(name).tolist(), PROBE_COUNT, PROBE_MS.tolist(), power, "weighted"], lambda: compute(power)) for power in (1.0, 0.5)]
            print(name, "  ".join("%g ms: %.1f" % (t, q) for t, q in zip(PROBE_MS, out[name][0]["photons"])), flush=True)
    before = O.load(RESULTS, "probe.json")["clouds"] if os.path.exists(os.path.join(RESULTS, "probe.json")) else {}
    O.save(RESULTS, "probe.json", dict(count=PROBE_COUNT, times_ms=PROBE_MS.tolist(), clouds={**before, **out}))


LONG_PARTNERS, LONG_UK, LONG_MS = 10, 100.0, np.array([0.1, 0.3, 1.0, 2.0, 3.0, 5.0, 7.0, 10.0, 15.0, 20.0, 30.0, 40.0, 50.0, 60.0, 70.0, 80.0, 90.0, 100.0])


def _long(job):
    """a batch of atoms over 100 ms: <n>, the energy of the motion across the core (uK) and the photons emitted of each at LONG_MS, nan for an atom lost"""
    p, x, numerics, pos, vel, levels, seeds, partners = job
    sites = TR.sites_for(p, x, numerics["nodes"], numerics["levels"], numerics["step_us"])
    sites.collisions = Collisions(partners, seeds[0])
    r = TR.follow(sites, pos, vel, levels, 1e3 * LONG_MS, seeds, sublevels=[CL.home("D2 stretched")] * len(pos))
    start = OB._POTENTIAL[0](np.hypot(*pos.T)) + 0.5 * OB.KIN * np.sum(vel ** 2, axis=1)
    return r["n"], start + r["E"], start, np.where(np.isfinite(r["n"]), r["photons_t"], np.nan)


def long():
    import plots
    name, x = "D2 stretched", CL.design("D2 stretched")
    numerics, count = dict(CL.numerics(name), levels=LEVELS), COUNT // 2
    t, T = plots.radial(plots.load("clouds", "probe"), LONG_PARTNERS, LONG_UK, end_ms=LONG_MS[-1])
    partners = CoolingPartners(LONG_PARTNERS, 1e3 * t, T)

    def compute():
        cld = EN.cloud(count, CAMPAIGN + " long", LEVELS, "colder")
        parts = np.array_split(np.arange(len(cld)), 24)
        jobs = [(CL.problem(name), x, numerics, cld.pos[c], cld.vel[c], cld.levels[c], TR.seeds("colder", c, 1, CAMPAIGN + " long"), partners) for c in parts]
        with Pool(WORKERS) as pool:
            out = pool.map(_long, jobs, chunksize=1)
        n, E, photons = (np.concatenate([q[k] for q in out], axis=1) for k in (0, 1, 3))
        start = np.concatenate([q[2] for q in out])
        mean = lambda a: TR.stratified(np.where(np.isfinite(n), a, np.nan), cld.atom, cld.weights, cld.counts)
        (n_, n_sem, alive), (E_, E_sem, _) = mean(n), mean(E)
        return dict(partners=LONG_PARTNERS, T_uK=LONG_UK, times_ms=LONG_MS.tolist(), n_t=n_.tolist(), sem_t=n_sem.tolist(), E_t=E_.tolist(), E_sem=E_sem.tolist(), E_start=float(cld.mean(start)[0]),
                    photons=mean(photons)[0].tolist(), kept=alive.tolist(), curve_ms=t.tolist(), curve_uK=T.tolist(), count=count)
    q = keep.unit(UNITS, "long", [x.tolist(), LONG_PARTNERS, LONG_UK, count, LEVELS, T.tolist(), "weighted"], compute)
    O.save(RESULTS, "long.json", q)
    print("long", ["%g ms: %.3f, %.0f uK" % (a, b, c) for a, b, c in zip(q["times_ms"], q["n_t"], q["E_t"])], flush=True)


FEW, FEW_CLOUDS, FEW_FIRST = "D2 clock, EOM", {1.4: 16, 14.0: 8}, 200          # the configuration, the clouds of 1,100 atoms for each number of partners, and the first of their numbers, which no other stage of the study uses


def _few(job):
    from core import optima as OPT
    partners, y, k = job
    return OPT.cloud(UNITS, "few_%g_%d" % (partners, k), FEW, y, k, partners=partners)


def few():
    """whether <n> rises in proportion to the partners: clouds with few and with many of them in the light that is best for one atom (chapter 14)"""
    y = next(r["y"] for r in O.load(os.path.join(os.path.dirname(HERE), "14_polarization", "results"), "equal.json")["rows"] if r["name"] == FEW and r["extinction_dB"] is None)
    jobs = [(partners, y, FEW_FIRST + k) for partners, clouds in FEW_CLOUDS.items() for k in range(clouds)]
    with Pool(WORKERS) as pool:
        got = pool.map(_few, jobs, chunksize=1)
    rows = []
    for partners in FEW_CLOUDS:
        n = np.array([g["n_window"] for g, j in zip(got, jobs) if j[0] == partners])
        rows.append(dict(partners=partners, clouds=n.tolist(), n_window=float(n.mean()), sem_window=float(n.std(ddof=1) / np.sqrt(len(n)))))
        print("%s, %g partners, %d clouds: %.4f +- %.4f" % (FEW, partners, len(n), rows[-1]["n_window"], rows[-1]["sem_window"]), flush=True)
    O.save(RESULTS, "few.json", dict(name=FEW, atoms=1100, rows=rows))


def headline():
    import plots
    q, each = O.load(RESULTS, "clouds.json")["clouds"], plots.partners_of(1e4, plots.LENGTHS_MM[0])
    slopes = {n: float(plots.slope(rows)) for n, rows in q.items()}
    n = {name: rows[0]["n_window"] + each * slopes[name] for name, rows in q.items()}
    best = O.load(os.path.join(os.path.dirname(HERE), "24_tolerances", "results"), "single.json")["clouds"]["87 D2 clock, EOM"]["1e4 atoms"]          # with the light optimized for this cloud (the last section)
    O.save(RESULTS, "headline.json", dict(n_window=best["n_window"], sem=best["sem_window"], label="%s, 10⁴ atoms", start="default", what="D2 line, clock pair with one EOM, in a cloud of 10^4 atoms, every setting optimized for it",
                                          atoms=1e4, partners=each, clouds=n, slopes=slopes))


STAGES = dict(clouds=clouds, response=response, probe=probe, long=long, few=few, headline=headline)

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
