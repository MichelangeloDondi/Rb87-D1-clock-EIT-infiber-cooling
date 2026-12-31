"""The computations of chapter 26. Each stage writes a file in results/, which plots.py and checks.py read:

    python run.py photons        results/photons.json    <n> and the photons that one atom takes from the light on F = 1 and on F = 2 against time, for six clouds with the probe at its
                                                         power, at a quarter and at twice of it

    python run.py transitions   results/transitions.json  the photons that a cold atom at rest takes from the probe, with and without the transitions that its dark state does not protect
    python run.py headline      results/headline.json  the mean of a cloud of the design of chapter 13 with the optical depth 100, for the first page

The clouds are those of core.clouds in the model of the final clouds. The marches through many atoms are computed in plots.py from this file. RUN_WORKERS sets the number of
processes (default 10). Every part is stored in units/."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
import numpy as np                                                 # noqa: E402
from core import clouds as CL, d1, ensemble as EN, keep, optimize as O, orbits as OB, trajectories as TR          # noqa: E402

RESULTS, UNITS = os.path.join(HERE, "results"), os.path.join(HERE, "units")
WORKERS = int(os.environ.get("RUN_WORKERS", "10"))
CAMPAIGN = "chapter 26"
CLOUDS = ("D2 tone", "D1 tone", "D1 laser", "D1", "D2 stretched", "D1 stretched")
COUNT = 1100
TIMES_MS = np.array([0.02, 0.05, 0.1, 0.2, 0.3, 0.5, 0.7, 1.0, 1.5, 2.0, 3.0, 5.0, 7.0, 10.0, 15.0])          # of the probe at its power
POWERS = {1.0: 1.0, 0.25: 4.0, 2.0: 0.5}                           # of the probe over that of the design, and the factor of the times
LATE_MS = (7.0, 15.0)                                              # the mean <n> of every trajectory between these times, at the power 1, gives <n> of the cold atoms


def _part(job):
    name, power, numerics, pos, vel, levels, seeds = job
    sites = TR.sites_for(CL.dimmed(name, power), CL.design(name), numerics["nodes"], numerics["levels"], numerics["step_us"])
    r = TR.follow(sites, pos, vel, levels, 1e3 * POWERS[power] * TIMES_MS, seeds, sublevels=[CL.home(name)] * len(pos), lower=True, window_us=tuple(1e3 * POWERS[power] * np.array(LATE_MS)))
    kept = np.isfinite(r["n"])
    return r["n"], np.where(kept, r["photons_t"], np.nan), np.where(kept, r["lower_t"], np.nan), r["window"][None, :]


def photons(names=CLOUDS):
    out = {}
    with Pool(WORKERS) as pool:
        for name in names:
            numerics, rows = CL.numerics(name), []
            for power, factor in POWERS.items():
                def compute():
                    cld = EN.cloud(COUNT, CAMPAIGN, numerics["levels"], "default")
                    res = pool.map(_part, [(name, power, numerics, cld.pos[c], cld.vel[c], cld.levels[c], TR.seeds("default", c, 1, CAMPAIGN)) for c in np.array_split(np.arange(len(cld)), WORKERS)], chunksize=1)
                    n, photons, lower, late = (np.concatenate([q[i] for q in res], axis=1) for i in range(4))
                    mean = lambda q: [v.tolist() for v in TR.stratified(q, cld.atom, cld.weights, cld.counts)[:2]]          # every atom of the cloud with its weight
                    (n_late,), (n_late_sem,) = mean(late)
                    return dict(power=power, times_ms=(factor * TIMES_MS).tolist(), trapped=float(TR.stratified(n, cld.atom, cld.weights, cld.counts)[2][-1]), n_late=n_late, n_late_sem=n_late_sem,
                                trajectories=len(cld), **{k: v for key, q in (("n", n), ("photons", photons), ("lower", lower)) for k, v in zip((key, key + "_sem"), mean(q))})
                rows.append(keep.unit(UNITS, "photons_%s_%g" % (name.replace(" ", "_"), power), [CL.design(name).tolist(), COUNT, TIMES_MS.tolist(), power, list(LATE_MS), "weighted"], compute))
                q = rows[-1]
                print("%-13s probe %4g: <n> %.4f +- %.4f from %g ms to %g ms, %.3f still trapped, %.1f photons, %.1f of them from the light on F = 1" % (
                    name, power, q["n_late"], q["n_late_sem"], factor * LATE_MS[0], factor * LATE_MS[1], q["trapped"], q["photons"][-1], q["lower"][-1]), flush=True)
            out[name] = rows
    before = O.load(RESULTS, "photons.json")["clouds"] if os.path.exists(os.path.join(RESULTS, "photons.json")) else {}
    O.save(RESULTS, "photons.json", dict(count=COUNT, clouds={**before, **out}))


REST_UM, REST_ATOMS, REST_PARTS, REST_US = 8.0, 60, 6, (4000.0, 10000.0)               # atoms at rest, at a typical distance from the axis, and the times between which they are cold
BARE = {"D2 tone": (((1, -1), (0, 0)), ((1, -1), (1, 0))), "D1": (((1, -1), (1, 0)),)}  # the transitions of |1,-1> with the probe to F' = 0 and F' = 1


def _cold(job):
    """the photons that atoms at rest take from the light on F = 1 between the times REST_US, and their number"""
    name, without, power, part = job
    d1.COUPLINGS_OFF = BARE[name] if without else ()
    p = CL.dimmed(name, power)
    wall, cut = TR.wall_radius_um, OB.cut_radius_um                # the sites of the axis and of these atoms alone
    TR.wall_radius_um = OB.cut_radius_um = lambda: REST_UM
    try:
        sites = (TR.SlavedSites if p.tensor == "full" else TR.Sites)(p, p.settings(None), 2, 10, 1.0)
    finally:
        TR.wall_radius_um, OB.cut_radius_um, d1.COUPLINGS_OFF = wall, cut, ()
    sites.r_wall = wall()
    r = TR.follow(sites, np.tile((REST_UM, 0.0), (REST_ATOMS, 1)), np.zeros((REST_ATOMS, 2)), np.zeros(REST_ATOMS, int), np.array(REST_US), [(26, part, i) for i in range(REST_ATOMS)],
                  moving=False, recoil=False, sublevels=[CL.home(name)] * REST_ATOMS, lower=True)
    kept = np.isfinite(r["n"][-1])
    return float((r["lower_t"][1] - r["lower_t"][0])[kept].sum()), int(kept.sum())


def transitions(names=tuple(BARE)):
    """the rate of these photons at two powers of the probe, whose difference is that of the photons from the probe"""
    jobs = [(name, without, power, part) for name in names for without in (False, True) for power in (1.0, 0.25) for part in range(REST_PARTS)]
    with Pool(WORKERS) as pool:
        out = keep.unit(UNITS, "transitions", [REST_UM, REST_ATOMS, REST_PARTS, list(REST_US), [CL.design(n).tolist() for n in names]], lambda: pool.map(_cold, jobs, chunksize=1))
    ms = 1e-3 * (REST_US[1] - REST_US[0])
    rate = lambda *key: (lambda q: sum(a for a, _ in q) / sum(k for _, k in q) / ms)([o for o, j in zip(out, jobs) if j[:3] == key])
    rows = {name: {"every transition" if not w else "without them": (rate(name, w, 1.0) - rate(name, w, 0.25)) / 0.75 for w in (False, True)} for name in names}
    O.save(RESULTS, "transitions.json", dict(r_um=REST_UM, atoms=REST_ATOMS * REST_PARTS, probe_photons_per_ms=rows))
    print(rows, flush=True)


def headline():
    import plots
    d, name = plots.load("photons"), "D2 tone"
    warm = plots.march(d, name, plots.DEPTH / plots.depth_per_atom(name))[2][-1]
    n = float(warm.mean())
    q = plots.at_power(d, name, 1.0)
    O.save(RESULTS, "headline.json", dict(n_window=float(warm[-1]), sem=n * q["n_late_sem"] / q["n_late"], mean=n, label="%s, depth 100", start="default",
                                          what="D2 line, the design of chapter 13, the last atoms of a cloud of the optical depth 100 after 20 ms",
                                          first=float(warm[0]), last=float(warm[-1]), more_d1=plots.crossing(d, "D1 tone")[0] / plots.crossing(d, name)[0]))


STAGES = dict(photons=photons, transitions=transitions, headline=headline)

if __name__ == "__main__":
    if sys.argv[1:] in (["-h"], ["--help"]):
        sys.exit(print(__doc__))
    for name in sys.argv[1:] or list(STAGES):
        print(name, flush=True)
        if ":" in name:
            name, arg = name.split(":")
            STAGES[name]((arg.replace("_", " "),))
        else:
            STAGES[name]()
