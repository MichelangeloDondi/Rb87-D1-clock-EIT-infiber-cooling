"""The computations of chapter 23. Each stage writes a file in results/, which plots.py and checks.py read:

    python run.py clouds        results/clouds.json    four clouds whose atoms share their sites with 0 to 20 others and collide with them (core.collisions), on the same atoms with the
                                                         same random numbers, from the start of the study
    python run.py response      results/response.json  the same clouds from the axial ground level, with one round of collisions at the start: how long the light takes to remove what a
                                                         collision gives
    python run.py probe         results/probe.json     the photons that an atom of the same clouds scatters against time, at the power of the probe and at half of it
    python run.py long          results/long.json      the stretched pair on the D2 line with 10 partners over 100 ms, while the collisions cool the motion across the core and the
                                                         partners follow the radial temperature of Eq. (A4)
    python run.py headline      results/headline.json  <n> of the four clouds with 10^4 atoms and what a partner adds, for the first page and the pages of docs/

The clouds are those of core.clouds, in the model with every coherence and with 24 axial levels, since a collision gives several quanta. Every cloud is stored in units/ and read back by
a run that was stopped. RUN_WORKERS sets the number of processes (default 10)."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
from dataclasses import replace
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
import numpy as np                                                 # noqa: E402
from core import clouds as CL, d1, ensemble as EN, keep, optimize as O, orbits as OB, trajectories as TR          # noqa: E402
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
    """n of a batch of atoms at RESPONSE_MS, and the number of its collisions"""
    name, x, numerics, pos, vel, seeds, number = job
    sites = TR.sites_for(CL.problem(name), x, numerics["nodes"], numerics["levels"], numerics["step_us"])
    sites.collisions = Collisions(Once(number, 200.0), seeds[0])
    r = TR.follow(sites, pos, vel, np.zeros(len(pos), int), 1e3 * RESPONSE_MS, seeds, sublevels=[CL.home(name)] * len(pos))
    return r["n"], sites.collisions.count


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
                per_atom = sum(q[1] for q in res[:12]) / len(cld)
                d = (hit - free) / per_atom
                return dict(times_ms=RESPONSE_MS.tolist(), n=np.nanmean(d, axis=1).tolist(), sem=(np.nanstd(d, axis=1) / np.sqrt(np.isfinite(d).sum(axis=1))).tolist(), per_atom=per_atom, count=len(cld))
            out[name] = keep.unit(UNITS, "response_%s" % name.replace(" ", "_"), [x.tolist(), RESPONSE_PARTNERS, RESPONSE_COUNT, RESPONSE_MS.tolist(), LEVELS], compute)
            print(name, "%.2f collisions per atom " % out[name]["per_atom"], "  ".join("%g ms: %.2f" % (t, n) for t, n in zip(out[name]["times_ms"], out[name]["n"])), flush=True)
    before = O.load(RESULTS, "response.json")["clouds"] if os.path.exists(os.path.join(RESULTS, "response.json")) else {}
    O.save(RESULTS, "response.json", dict(count=RESPONSE_COUNT, clouds={**before, **out}))


PROBE_MS, PROBE_COUNT = np.array([0.02, 0.05, 0.1, 0.2, 0.3, 0.5, 0.7, 1.0, 1.5, 2.0, 3.0, 5.0, 7.0, 10.0]), 1650


def dimmed(name, power):
    """the problem of a cloud with the power of the probe alone multiplied by power"""
    p, x = CL.problem(name), CL.design(name)
    s = p.settings(x)
    fixed = tuple(replace(t, rabi0_MHz=np.sqrt(power) * t.rabi0_MHz) if t.name == "probe" else t for t in s.tones(p.model_at(s.B_G))[0])
    s = replace(s, fixed=fixed) if CL.kind(name) == "stretched" else d1.FixedTones(s.Delta_MHz, s.placement, s.ratio, s.delta_eff_kHz, s.aom_MHz, s.R, s.B_G, fixed)
    p.settings, p.probe_power = lambda _: s, power             # the second one enters the identity of the problem, by which core.trajectories keeps the sites
    return p


def _probe(job):
    name, power, numerics, pos, vel, levels, seeds = job
    sites = TR.sites_for(dimmed(name, power), CL.design(name), numerics["nodes"], numerics["levels"], numerics["step_us"])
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
                n, photons = (np.concatenate([q[i] for q in res], axis=1) for i in (0, 1))
                kept = np.isfinite(n).sum(axis=1)
                return dict(power=power, n=np.nanmean(n, axis=1).tolist(), n_sem=(np.nanstd(n, axis=1) / np.sqrt(kept)).tolist(), photons=np.nanmean(photons, axis=1).tolist(),
                            photons_sem=(np.nanstd(photons, axis=1) / np.sqrt(kept)).tolist())
            out[name] = [keep.unit(UNITS, "probe_%s_%g" % (name.replace(" ", "_"), power), [CL.design(name).tolist(), PROBE_COUNT, PROBE_MS.tolist(), power], lambda: compute(power)) for power in (1.0, 0.5)]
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
        parts = [np.arange(a, min(a + count // 20, count)) for a in range(0, count, count // 20)]
        jobs = [(CL.problem(name), x, numerics, cld.pos[c], cld.vel[c], cld.levels[c], TR.seeds("colder", c, 1, CAMPAIGN + " long"), partners) for c in parts]
        with Pool(WORKERS) as pool:
            out = pool.map(_long, jobs, chunksize=1)
        n, E, photons = (np.concatenate([q[k] for q in out], axis=1) for k in (0, 1, 3))
        start = np.concatenate([q[2] for q in out])
        alive = np.isfinite(n)
        mean = lambda a: (np.nanmean(a, axis=1), np.nanstd(a, axis=1) / np.sqrt(alive.sum(axis=1)))
        (n_, n_sem), (E_, E_sem) = mean(n), mean(E)
        return dict(partners=LONG_PARTNERS, T_uK=LONG_UK, times_ms=LONG_MS.tolist(), n_t=n_.tolist(), sem_t=n_sem.tolist(), E_t=E_.tolist(), E_sem=E_sem.tolist(), E_start=float(start.mean()),
                    photons=np.nanmean(photons, axis=1).tolist(), kept=alive.mean(axis=1).tolist(), curve_ms=t.tolist(), curve_uK=T.tolist(), count=count)
    q = keep.unit(UNITS, "long", [x.tolist(), LONG_PARTNERS, LONG_UK, count, LEVELS, T.tolist()], compute)
    O.save(RESULTS, "long.json", q)
    print("long", ["%g ms: %.3f, %.0f uK" % (a, b, c) for a, b, c in zip(q["times_ms"], q["n_t"], q["E_t"])], flush=True)


def headline():
    import plots
    q, each = O.load(RESULTS, "clouds.json")["clouds"], plots.partners_of(1e4, plots.LENGTHS_MM[0])
    slopes = {n: float(plots.slope(rows)) for n, rows in q.items()}
    n = {name: rows[0]["n_window"] + each * slopes[name] for name, rows in q.items()}
    O.save(RESULTS, "headline.json", dict(n_10ms=n["D2 tone"], sem=q["D2 tone"][0]["sem_window"], label="%s, 10⁴ atoms", start="default", what="D2 line, second tone on the EOM, in a cloud of 10^4 atoms",
                                          atoms=1e4, partners=each, clouds=n, slopes=slopes))


STAGES = dict(clouds=clouds, response=response, probe=probe, long=long, headline=headline)

if __name__ == "__main__":
    for name in sys.argv[1:] or list(STAGES):
        print(name, flush=True)
        if ":" in name:
            name, arg = name.split(":")
            STAGES[name]((arg,))
        else:
            STAGES[name]()
