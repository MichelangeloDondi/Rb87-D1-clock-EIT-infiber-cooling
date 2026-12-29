"""EIT cooling of the same atoms with their whole motion as a wave function and on classical orbits across the core (chapters 14 and 39).

The clouds of the study move their atoms across the core on classical orbits, with quantum states along the fiber (core.trajectories). core.eit_3d follows the whole motion of an atom as a wave function. Both start here from the
same places, velocities and axial levels, drawn at even steps of the weight of the thermal cloud. An atom in three dimensions takes about a minute, so that parts of a few atoms are stored one by one."""
import numpy as np

from . import eit_3d as E3, ensemble as EN, keep, optima as OPT, quantum_3d as Q3, trajectories as TR

TIMES_US = (200.0, 500.0, 1e3, 2e3, 3e3, 5e3) + tuple(7e3 + 250.0 * k for k in range(13))          # the window from 7 to 10 ms at thirteen times, since an atom forgets its level within some hundred microseconds
DRAWN, ATOMS, CHUNK, ORBITS = 600, 300, 3, 8                       # the atoms drawn, in random order, how many of them are followed, those of one stored part, and the classical orbits of each
TOGETHER = 150                                                     # the atoms whose orbits one stored part follows at once, since many orbits take hardly longer than one
_SITES = {}


def name_of(name, first, dB=None, kind="waves"):
    return "%s_%s%s_%d" % (kind, name.replace(", ", "_").replace(" ", "_"), "" if dB is None else "_%gdB" % dB, first)


def phase_of(first, dB):
    """in impure light one part of CHUNK atoms after the other takes one of the two phases of the ellipse"""
    return 0 if dB is None else (first // CHUNK) % 2


def drawn():
    """the cloud and the numbers of its DRAWN atoms, at even steps of the weight of the thermal cloud and in random order"""
    cld = EN.cloud(4400, "waves", 16, "default")
    per = cld.weights[cld.atom] / cld.counts[cld.atom]
    return cld, np.searchsorted(np.cumsum(per) / per.sum(), (np.random.default_rng(14).permutation(DRAWN) + 0.5) / DRAWN)


def part(job):
    """<n> and the share of the axial ground level of CHUNK atoms, from the atom number first on, as wave functions. The job is the folder of the stored parts, the name of a configuration of core.optima, its settings, first, and
    the extinction ratio of the light"""
    units, name, y, first, dB = tuple(job) + (None,) * (5 - len(job))
    phase = phase_of(first, dB)

    def compute():
        key = (name, tuple(y), dB, phase)
        if key not in _SITES:
            _SITES.clear()
            p, x = OPT.point(name, y, dB, phase)
            _SITES[key] = Q3.Site(E3.Light(p, x, OPT.home(name)))
        cld, atoms = drawn()
        atoms = atoms[first:first + CHUNK]
        whole = [E3.follow(_SITES[key], cld.pos[i], cld.vel[i], int(cld.levels[i]), TIMES_US, (int(i), first + k)) for k, i in enumerate(atoms)]
        return dict(level=[int(cld.levels[i]) for i in atoms], waves=[q["n"] for q in whole], P0=[q["P0"] for q in whole], photons=[q["photons"] for q in whole], cut=[q["cut"] for q in whole])
    return keep.unit(units, name_of(name, first, dB), [y, first, DRAWN, CHUNK, list(TIMES_US), E3.STEP_US, E3.HALVINGS, E3.NODES] + ([dB, phase] if dB is not None else []), compute)


def orbit_part(job):
    """the same atoms, TOGETHER of them from the atom number first on, on ORBITS classical orbits each. Those of one phase of the ellipse are followed at once"""
    units, name, y, first, dB = tuple(job) + (None,) * (5 - len(job))

    def compute():
        cld, atoms = drawn()
        numbers = np.arange(first, first + TOGETHER)
        out = {k: [None] * TOGETHER for k in ("orbits", "P0", "photons")}
        for phase in (0,) if dB is None else (0, 1):
            mine = [k for k in numbers if phase_of(k, dB) == phase]
            p, x = OPT.point(name, y, dB, phase)
            idx = np.repeat(atoms[mine], ORBITS)
            q = TR.follow(TR.sites_for(p, x, 40, 16, 2.0), cld.pos[idx], cld.vel[idx], cld.levels[idx], TIMES_US, [(14, int(k), m) for k in mine for m in range(ORBITS)], sublevels=[OPT.home(name)] * len(idx))
            for a, k in enumerate(mine):
                those = slice(a * ORBITS, (a + 1) * ORBITS)
                out["orbits"][k - first], out["P0"][k - first], out["photons"][k - first] = q["n"][:, those].T.tolist(), np.array(q["P0"])[those].tolist(), q["photons_t"][-1][those].tolist()
        return out
    return keep.unit(units, name_of(name, first, dB, "orbits"), [y, first, DRAWN, TOGETHER, ORBITS, list(TIMES_US)] + ([dB] if dB is not None else []), compute)


def compare(pool, units, configurations):
    """{key: summary()} of the configurations {key: (name in core.optima, settings, extinction ratio or None, number of atoms, ATOMS by default)}"""
    configurations = {key: (tuple(v) + (ATOMS,))[:4] for key, v in configurations.items()}
    every, wide = ([(units, name, y, first, dB) for name, y, dB, atoms in configurations.values() for first in range(0, atoms, step)] for step in (CHUNK, TOGETHER))
    orbits, waves, out = keep.parts(pool, orbit_part, wide), keep.parts(pool, part, every), {}
    for key, (name, y, dB, atoms) in configurations.items():
        mine = [q for j, q in zip(every, waves) if j[1] == name and j[4] == dB]
        beside = {k: [v for j, q in zip(wide, orbits) if j[1] == name and j[4] == dB for v in q[k]][:atoms] for k in ("orbits", "P0", "photons")}
        for a, q in enumerate(mine):                               # the orbits of the atoms of each part
            those = slice(a * CHUNK, (a + 1) * CHUNK)
            q.update(orbits=beside["orbits"][those], orbit_P0=beside["P0"][those], orbit_photons=beside["photons"][those])
        out[key] = row = summary(mine, y)
        row.update(name=name, extinction_dB=dB)
        print(key, "waves %.4f +- %.4f, orbits %.4f +- %.4f from 7 to 10 ms, ratio %.2f +- %.2f," % (*(row[k][v] for k in ("waves", "orbits") for v in ("n_window", "sem_window")), row["ratio"], row["ratio_error"]), "in n = 0", row["P0"],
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
    row["ratio"], row["ratio_error"] = ratio(n[:, late], orbits[:, :, late])
    return row


def ratio(waves, orbits):
    """<n> of the wave functions over that of the orbits of the same atoms in the window of late times, with its error. The error comes from the scatter of the orbits of each atom, which are the histories that its wave function could
    have had. The scatter among the wave functions themselves is too small where no hot atom is among them, and their <n> is then too low as well"""
    mean, single = float(np.nanmean(orbits)), np.nanmean(orbits, axis=2)          # atoms x orbits
    inside = float(np.nanmean(np.nanvar(single, axis=1, ddof=1)))
    return float(np.nanmean(waves)) / mean, float(np.sqrt(inside * (1 + 1 / single.shape[1]) / len(waves))) / mean


def together(rows):
    """<n> of the wave functions of the atoms of several configurations over that of their orbits, its error, and the error of the ratio of each configuration alone.

    A few hot atoms carry much of <n>. A configuration whose orbits hold none of them has a small error and a large ratio, so that weights from these errors would favor large ratios. Every atom therefore has the same weight here, and
    the variance of a history over its mean <n> is that of all the configurations"""
    atoms, waves, orbits, own = np.array([[q["atoms"], q["waves"]["n_window"], q["orbits"]["n_window"], q["ratio_error"]] for q in rows], float).T
    spread = np.sum((atoms * own * orbits) ** 2) / np.sum(atoms * orbits)
    return float(np.sum(atoms * waves) / np.sum(atoms * orbits)), float(np.sqrt(spread / np.sum(atoms * orbits))), np.sqrt(spread / (atoms * orbits))


def farthest(rows):
    """how far the ratio of the farthest configuration lies from that of all of them, in its own error"""
    mean, _, each = together(rows)
    return float(np.max(np.abs(np.array([q["ratio"] for q in rows]) - mean) / each))
