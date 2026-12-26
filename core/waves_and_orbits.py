"""EIT cooling of the same atoms with their whole motion as a wave function and on classical orbits across the core (chapters 14 and 39).

The clouds of the study move their atoms across the core on classical orbits, with quantum states along the fiber (core.trajectories). core.eit_3d follows the whole motion of an atom as a wave function. Both start here from the
same places, velocities and axial levels, drawn at even steps of the weight of the thermal cloud. An atom in three dimensions takes minutes, so that parts of a few atoms are stored one by one."""
import numpy as np

from . import eit_3d as E3, ensemble as EN, keep, optima as OPT, quantum_3d as Q3, trajectories as TR

TIMES_US = (200.0, 500.0, 1e3, 2e3, 3e3, 5e3, 7e3, 1e4)
DRAWN, ATOMS, CHUNK, ORBITS = 600, 300, 3, 8                       # the atoms drawn, in random order, how many of them are followed, those of one stored part, and the classical orbits of each
_SITES = {}


def name_of(name, first):
    return "waves_%s_%d" % (name.replace(", ", "_").replace(" ", "_"), first)


def part(job):
    """<n> and the share of the axial ground level of CHUNK atoms, from the atom number first on, as wave functions and on ORBITS classical orbits each. The job is the folder of the stored parts, the name of a configuration of
    core.optima, its settings and first"""
    units, name, y, first = job

    def compute():
        if name not in _SITES:
            _SITES.clear()
            p, x = OPT.point(name, y)
            _SITES[name] = p, x, Q3.Site(E3.Light(p, x, OPT.home(name)))
        p, x, site = _SITES[name]
        cld = EN.cloud(4400, "waves", 16, "default")
        per = cld.weights[cld.atom] / cld.counts[cld.atom]
        atoms = np.searchsorted(np.cumsum(per) / per.sum(), (np.random.default_rng(14).permutation(DRAWN) + 0.5) / DRAWN)[first:first + CHUNK]
        whole = [E3.follow(site, cld.pos[i], cld.vel[i], int(cld.levels[i]), TIMES_US, (int(i), first + k)) for k, i in enumerate(atoms)]
        idx = np.repeat(atoms, ORBITS)
        orbit = TR.follow(TR.sites_for(p, x, 40, 16, 2.0), cld.pos[idx], cld.vel[idx], cld.levels[idx], TIMES_US, [(14, first, k) for k in range(len(idx))], sublevels=[OPT.home(name)] * len(idx))
        return dict(level=[int(cld.levels[i]) for i in atoms], waves=[q["n"] for q in whole], P0=[q["P0"] for q in whole], photons=[q["photons"] for q in whole], cut=[q["cut"] for q in whole],
                    orbits=orbit["n"].T.reshape(len(atoms), ORBITS, -1).tolist(), orbit_P0=np.reshape(orbit["P0"], (len(atoms), ORBITS)).tolist(), orbit_photons=orbit["photons_t"][-1].reshape(len(atoms), ORBITS).tolist())
    return keep.unit(units, name_of(name, first), [y, first, DRAWN, CHUNK, ORBITS, list(TIMES_US), E3.STEP_US, E3.NODES], compute)


def compare(pool, units, configurations, atoms=ATOMS):
    """{name: summary()} of the configurations {name: settings}"""
    jobs = [(units, name, y, first) for name, y in configurations.items() for first in range(0, atoms, CHUNK)]
    got, out = keep.parts(pool, part, jobs), {}
    for name, y in configurations.items():
        out[name] = row = summary([q for j, q in zip(jobs, got) if j[1] == name], y)
        print(name, "waves", np.round(row["waves"]["n"], 4).tolist(), "+-", np.round(row["waves"]["sem"], 4).tolist(), "orbits", np.round(row["orbits"]["n"], 4).tolist(), "in n = 0", row["P0"],
              "photons %.1f and %.1f" % (row["photons"], row["orbit_photons"]), flush=True)
    return out


def by_chance(mine, draws=4000):
    """for each of TIMES_US the share of random choices of one of the 1 + ORBITS histories of every atom whose mean differs from that of the others by at least as much as the wave functions do"""
    z = np.concatenate([np.array([r for q in mine for r in q["waves"]], float)[:, None], np.array([r for q in mine for r in q["orbits"]], float)], axis=1)          # atoms x histories x times
    rng, rows, out = np.random.default_rng(0), np.arange(len(z)), []
    for v in np.moveaxis(z, 2, 0):
        gap = lambda j: np.nanmean(v[rows, j]) - np.nanmean(np.where(np.arange(v.shape[1])[None] == j[:, None], np.nan, v))
        found = abs(gap(np.zeros(len(v), int)))
        out.append(float(np.mean([abs(gap(rng.integers(0, v.shape[1], len(v)))) >= found for _ in range(draws)])))
    return out


def summary(mine, y):
    """the means over the atoms of the parts mine of one configuration: <n> at TIMES_US and from 7 to 10 ms, for the wave functions and for the classical orbits, each with the error from the spread of the atoms"""
    n, orbits = (np.array([row for q in mine for row in q[k]], float) for k in ("waves", "orbits"))          # atoms x times, atoms x orbits x times, nan once lost
    P0, orbit_P0 = (np.array([row for q in mine for row in q[k]], float) for k in ("P0", "orbit_P0"))
    row = dict(y=y, atoms=len(n), photons=float(np.mean([v for q in mine for v in q["photons"]])), orbit_photons=float(np.mean([v for q in mine for v in q["orbit_photons"]])), cut=float(np.mean([v for q in mine for v in q["cut"]])))
    late = [k for k, t in enumerate(TIMES_US) if t >= 7e3]

    def mean(v):                                                   # over atoms x orbits x times, with the error from the atoms
        alive = np.isfinite(v)
        m = np.nansum(v, axis=(0, 1)) / alive.sum(axis=(0, 1))
        each = np.where(alive, np.nan_to_num(v) - m, 0.0).mean(axis=1)
        return m, each, alive.mean(axis=(0, 1))
    for key, v in (("waves", n[:, None, :]), ("orbits", orbits)):
        m, each, alive = mean(v)
        end, spread, left = mean(v[:, :, late].reshape(len(v), -1)[:, :, None])
        row[key] = dict(n=m.tolist(), sem=(each.std(axis=0, ddof=1) / np.sqrt(len(v)) / alive).tolist(), kept=alive.tolist(), n_window=float(end[0]), sem_window=float(spread[:, 0].std(ddof=1) / np.sqrt(len(v)) / left[0]))
    row["P0"] = dict(waves=float(np.nanmean(P0[:, -1])), orbits=float(np.nanmean(orbit_P0)), error=float(np.nanstd(P0[:, -1] - np.nanmean(orbit_P0, axis=1)) / np.sqrt(len(P0))))
    row["chance"] = by_chance(mine)
    return row
