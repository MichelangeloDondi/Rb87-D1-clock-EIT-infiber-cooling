"""The computations of chapter 20. The stage cases writes results/cases.json, which plots.py and checks.py read:

    python run.py cases         the atoms captured from the molasses and carried into the fiber (core.transport), when one condition at a time leaves the design: the speed of the
                                lattice, its acceleration, the power of its beams, the height and the temperature of the molasses
    python run.py stray         results/stray.json      four motions of the lattice against the power that a stray reflection of one beam returns
    python run.py paths         results/paths.json      the paths of a few atoms from the molasses into the core, for the first figure
    python run.py clouds        results/clouds.json     the clouds of core.clouds that start from the atoms carried in the design, in place of a thermal distribution
    python run.py headline      results/headline.json   the cloud of the design of chapter 13 from these atoms, for the first page

Every case is stored in units/ and read back by a run that was stopped. RUN_WORKERS sets the number of processes (default 10)."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
import numpy as np                                                 # noqa: E402
import config                                                      # noqa: E402
from core import clouds as CL, ensemble as EN, keep, modes as M, optimize as O, trajectories as TR, transport as TP, trap        # noqa: E402

RESULTS, UNITS = os.path.join(HERE, "results"), os.path.join(HERE, "units")
WORKERS = int(os.environ.get("RUN_WORKERS", "10"))
COUNT, PARTS = 2000, 4                                             # captured atoms of a case, and the processes that share them
SIGMA_UM = 1e3 * trap.molasses_sigma_mm()                          # the rms width of the molasses
DESIGN = dict(speed=1.0, acceleration=100.0, power=config.TRAP_POWER_W, height=config.LOADING_HEIGHT_MM, temperature=config.MOLASSES_TEMPERATURE_UK, loading="lattice")
                                                                   # m/s, m/s^2, W, mm, uK, and how far the molasses cools the atoms in the lattice (core.transport.capture)
SCANS = dict(speed=(0.05, 0.1, 0.3), acceleration=(30.0, 300.0, 1000.0, 1e4), power=(0.25, 1.0, 2.0), height=(4.0, 5.0, 9.0), temperature=(2.0, 8.0, 16.0))
BOTH = ("power", "height", "temperature")                          # the scans that run for the two loadings


def _part(job):
    """a part of the atoms of a case: the loading height (um) of each, whether it is carried, and its radial and axial energies in the fiber (uK), with the volume of the molasses
    that holds as many atoms as the lattice captures"""
    q, k = job
    H, P = 1e3 * q["height"], q["power"]
    pos, vel, volume = TP.capture(COUNT // PARTS, H, SIGMA_UM, q["temperature"], P, k, q["loading"])
    start = TP.energies(pos, vel, 0.0, P)
    L = H + 3 * SIGMA_UM
    p, v, ok, more = TP.carry(pos, vel, TP.ramp(L, q["speed"], 1e-6 * q["acceleration"]), P)
    end = TP.energies(p, v, -L, P)
    return dict(height_um=pos[:, 2].tolist(), carried=ok.tolist(), radial=end["radial"].tolist(), axial=end["axial"].tolist(), followed=end["followed"].tolist(), volume=volume,
                start_radial=start["kinetic"].tolist(), start_axial=start["axial"].tolist(), kinetic=end["kinetic"].tolist(), **more)


def cases():
    jobs = [dict(DESIGN)] + [dict(DESIGN, **{k: v}) for k, values in SCANS.items() for v in values] + [dict(DESIGN, loading=how) for how in ("sites", "late")]
    jobs += [dict(DESIGN, loading="sites", **{k: v}) for k in BOTH for v in SCANS[k]]
    with Pool(WORKERS) as pool:
        waiting = [(q, [pool.apply_async(_store, ("%s_v%g_a%g_P%g_h%g_T%g_%d" % (q["loading"], q["speed"], q["acceleration"], q["power"], q["height"], q["temperature"], k), (q, k))) for k in range(PARTS)]) for q in jobs]
        rows = []
        for q, parts in waiting:
            parts = [w.get() for w in parts]
            join = lambda key: np.concatenate([np.asarray(p[key]) for p in parts])
            ok, z = join("carried"), join("height_um")
            volume = float(np.mean([p["volume"] for p in parts]))
            mean = lambda key, rows_=ok: float(join(key)[rows_].mean())
            rows.append(dict(q, captured=volume / ((2 * np.pi) ** 1.5 * SIGMA_UM ** 3), carried=float(ok.mean()), T_radial_uK=mean("kinetic"), T_axial_uK=mean("axial"), followed=mean("followed"),
                             start_radial_uK=mean("start_radial", slice(None)), start_axial_uK=mean("start_axial", slice(None)), time_ms=1e-3 * parts[0]["time_us"], atoms=int(len(ok))))
            if q == DESIGN:
                rows[-1].update(each=dict(height_um=np.round(z[ok], 0).tolist(), kinetic=np.round(join("kinetic")[ok], 1).tolist(), axial=np.round(join("axial")[ok], 1).tolist(),
                                          radial=np.round(join("radial")[ok], 1).tolist()))
            print({k: v for k, v in q.items() if v != DESIGN[k]} or "design", "captured %.2e, carried %.2f, T_r %.0f uK, T_z %.0f uK, followed %.2f, %.0f ms" % tuple(
                rows[-1][k] for k in ("captured", "carried", "T_radial_uK", "T_axial_uK", "followed", "time_ms")), flush=True)
    O.save(RESULTS, "cases.json", dict(design=DESIGN, sigma_um=SIGMA_UM, rows=rows))


def _store(name, job):
    return keep.unit(UNITS, name, [job, COUNT, PARTS, SIGMA_UM], lambda: _part(job))


INSIDE_MM, SHAKEN = 6.0, 1000                                      # the place in the fiber where the stage stray stops the middle of the cloud, and the atoms of each of its cases
MOTIONS = dict(slow=dict(speed=0.053, acceleration=53.0), design=dict(speed=1.0, acceleration=100.0), smooth=dict(length_us=23671.4), fast=dict(speed=0.7, start_us=1e4, stop_us=200.0))
                                                                   # m/s, m/s^2 and us. The smooth motion takes as long as the fast one
REFLECTED, ALPHA = (0.0, 1e-5, 3e-5, 1e-4, 3e-4, 1e-3), 1.0        # the power of the reflection of one beam over that of the beam, and its phase
LOADED_W = 2.0                                                     # of each beam at the molasses in the case whose power falls to that of the design on the way to the tip


def motion(name):
    """the displacement of the lattice and its end for one of MOTIONS"""
    q, L = MOTIONS[name], 1e3 * (DESIGN["height"] + INSIDE_MM)
    if "length_us" in q:
        return TP.smooth(L, q["length_us"])
    return TP.glide(L, q["speed"], q["start_us"], q["stop_us"]) if "start_us" in q else TP.ramp(L, q["speed"], 1e-6 * q["acceleration"])


def _shaken(job):
    """a part of the atoms that a motion carries while one beam is reflected: which of them arrive, and the axial level and the kinetic energy across the fiber (uK) of each"""
    name, reflected, lowered, k = job
    H, P = 1e3 * DESIGN["height"], DESIGN["power"]
    power = (lambda s: float(np.interp(H + s, [0.0, H], [P, LOADED_W]))) if lowered else (lambda _: P)
    pos, vel, volume = TP.capture(SHAKEN // PARTS, H, SIGMA_UM, DESIGN["temperature"], power(0.0), 100 + k, DESIGN["loading"])
    s, end = motion(name)
    p, v, ok, more = TP.carry(pos, vel, (s, end), power, 200.0, (np.sqrt(reflected), ALPHA) if reflected else None)
    e, D, level = TP.energies(p, v, s(end), P), TP.depth(np.hypot(p[:, 0], p[:, 1]), p[:, 2], P)[0], np.full(len(ok), -1)
    level[ok] = TP.quanta(e["axial"][ok], D[ok])
    return dict(carried=ok.tolist(), level=level.tolist(), kinetic=np.round(e["kinetic"], 2).tolist(), volume=volume, **more)


def stray():
    """the atoms carried and their mean axial level against the power that a stray reflection of one lattice beam returns, for each of MOTIONS"""
    jobs = [(name, R, False) for name in MOTIONS for R in REFLECTED] + [("fast", R, True) for R in (0.0, 1e-4)]
    with Pool(WORKERS) as pool:
        unit = lambda q, k: ("stray_%s_%g_%d_%d" % (q[0], q[1], q[2], k), [*q, k, MOTIONS[q[0]], DESIGN, INSIDE_MM, SHAKEN, ALPHA, LOADED_W])
        waiting = [[pool.apply_async(_kept, (*unit(q, k), (*q, k))) for k in range(PARTS)] for q in jobs]
        rows = []
        for (name, R, lowered), parts in zip(jobs, waiting):
            parts = [w.get() for w in parts]
            ok, level, kinetic = (np.concatenate([np.asarray(p[key]) for p in parts]) for key in ("carried", "level", "kinetic"))
            rows.append(dict(motion=name, reflected=R, lowered=lowered, captured=float(np.mean([p["volume"] for p in parts])) / ((2 * np.pi) ** 1.5 * SIGMA_UM ** 3), carried=float(ok.mean()), n=float(level[ok].mean()),
                             sem=float(level[ok].std() / np.sqrt(ok.sum())), ground=float((level[ok] == 0).mean()), T_radial_uK=float(kinetic[ok].mean()), time_ms=1e-3 * motion(name)[1]))
            print(rows[-1], flush=True)
    O.save(RESULTS, "stray.json", dict(motions=MOTIONS, inside_mm=INSIDE_MM, atoms=SHAKEN, rows=rows))


def _kept(name, key, job):
    return keep.unit(UNITS, name, key, lambda: _shaken(job))


PATHS = 40                                                         # atoms whose paths are stored


def paths():
    """the height and the distance from the axis of PATHS atoms of the design during the transport, and which of them end in the core"""
    def compute():
        pos, vel, _ = TP.capture(PATHS, 1e3 * DESIGN["height"], SIGMA_UM, DESIGN["temperature"], DESIGN["power"], 99, DESIGN["loading"])
        seen = []
        ok = TP.carry(pos, vel, TP.ramp(1e3 * DESIGN["height"] + 3 * SIGMA_UM, DESIGN["speed"], 1e-6 * DESIGN["acceleration"]), DESIGN["power"], watch=lambda t, p: seen.append((t, p.copy())), every=150)[2]
        return dict(time_us=[round(t, 1) for t, _ in seen], height_um=np.round([p[:, 2] for _, p in seen], 1).T.tolist(), radius_um=np.round([np.hypot(p[:, 0], p[:, 1]) for _, p in seen], 2).T.tolist(),
                    carried=ok.tolist())
    O.save(RESULTS, "paths.json", keep.unit(UNITS, "paths", [DESIGN, PATHS], compute))


CLOUDS, ATOMS, BATCH = ("D2 tone", "D1", "D2 stretched", "D1 stretched"), 2200, 220


def _arrive(k):
    """the atoms of the design that a part of the transport carries into the core: their positions and velocities in the plane of the core, and the axial level of each, the integer
    part of its classical action over hbar. The boundaries between the levels lie halfway between their energies"""
    L = 1e3 * DESIGN["height"] + 3 * SIGMA_UM
    pos, vel, _ = TP.capture(450, 1e3 * DESIGN["height"], SIGMA_UM, DESIGN["temperature"], DESIGN["power"], 1000 + k, DESIGN["loading"])
    p, v, ok, _ = TP.carry(pos, vel, TP.ramp(L, DESIGN["speed"], 1e-6 * DESIGN["acceleration"]), DESIGN["power"])
    p, v = p[ok], v[ok]
    axial = TP.energies(p, v, -L, DESIGN["power"])["axial"]
    E = M.levels_at(trap.profile(np.hypot(p[:, 0], p[:, 1])), EN.FAST["levels"])
    level = (0.5 * (E[:, :-1] + E[:, 1:]) < axial[:, None]).sum(axis=1)
    return p[:, :2].tolist(), v[:, :2].tolist(), level.tolist()


class Carried:
    """the atoms carried into the core as one stratum, for core.ensemble.summary"""

    def __init__(self, count):
        self.weights, self.counts, self.atom = np.ones(1), np.array([count]), np.zeros(count, int)

    def __len__(self):
        return len(self.atom)


def clouds(names=CLOUDS):
    out = {}
    with Pool(WORKERS) as pool:
        parts = keep.unit(UNITS, "arrive", [DESIGN, ATOMS], lambda: pool.map(_arrive, range(8), chunksize=1))
        pos, vel, level = (np.concatenate([np.array(p[i]) for p in parts])[:ATOMS] for i in range(3))
        times = np.array([100.0, 300.0, 1e3, 2e3, 3e3, 5e3, 7e3, 1e4])
        for name in names:
            name = name.replace("_", " ")

            def compute():
                p, x, numerics = CL.problem(name), CL.design(name), dict(CL.numerics(name), levels=EN.FAST["levels"])
                rows = [np.arange(a, min(a + BATCH, len(level))) for a in range(0, len(level), BATCH)]
                states = EN.sublevels(CL.home(name), len(level), "chapter 20")
                res = pool.map(EN._job, [(p, x, numerics, pos[c], vel[c], level[c], times, TR.seeds("default", c, 1, "chapter 20"), [states[k] for k in c]) for c in rows], chunksize=1)
                full = {key: np.concatenate([q[key] for q in res], axis=-1 if key == "n" else 0) for key in res[0] if key not in ("names", "cpu")}
                full["names"], full["cpu"] = res[0]["names"], sum(q["cpu"] for q in res)
                return CL.short(dict(EN.summary(Carried(len(level)), full, times), times_us=times.tolist()), name)
            out[name] = keep.unit(UNITS, "cloud_%s" % name.replace(" ", "_"), [DESIGN, ATOMS, CL.design(name).tolist()], compute)
            print(name, "%.4f +- %.4f, lost %.3f, P0 %.3f" % tuple(out[name][k] for k in ("n_window", "sem_window", "lost_10ms", "P0")), flush=True)
    before = O.load(RESULTS, "clouds.json")["clouds"] if os.path.exists(os.path.join(RESULTS, "clouds.json")) else {}
    O.save(RESULTS, "clouds.json", dict(atoms=int(len(level)), n_start=float(level.mean()), clouds={**before, **out}))


def headline():
    q, start = O.load(RESULTS, "clouds.json")["clouds"]["D2 tone"], O.load(RESULTS, "cases.json")["rows"][0]
    O.save(RESULTS, "headline.json", dict(n_window=q["n_window"], sem=q["sem_window"], P0_10ms=q["P0"], label="%%s from %.0f/%.0f" % (start["T_radial_uK"], start["T_axial_uK"]), start="default", what="D2 line, the design of chapter 13, from the atoms carried into the core"))


STAGES = dict(cases=cases, stray=stray, paths=paths, clouds=clouds, headline=headline)

if __name__ == "__main__":
    if sys.argv[1:] in (["-h"], ["--help"]):
        sys.exit(print(__doc__))
    for name in sys.argv[1:] or list(STAGES):
        print(name, flush=True)
        STAGES[name]()
