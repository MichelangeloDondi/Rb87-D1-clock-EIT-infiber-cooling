"""The Raman pulses in an apparatus of chapter 24: impure light, a share of every beam in the LP02 mode, several atoms in a site and a field that scatters from run to run, all of them together.

An apparatus is the dictionary of chapter 24. dB is the extinction ratio of every beam, angles the two angles of the ellipses of the beams, share the part of the power in the LP02 mode, partners the number of other atoms
in a site, T_uK the temperature across the core and scatter_mG the standard deviation of the field. The lattice of config.py has its power and its radius.

The two Raman beams have crossed linear polarizations. With the extinction ratio 1 / a^2 the first one is

    e = (e_x + a exp(2 i theta) e_y) / (1 + a^2)^1/2,                                                                                             (1)

and the second one the same with e_x and e_y exchanged. theta = 0 turns the polarization, and theta = 45 deg gives an ellipse with the circular part 2 a / (1 + a^2). Circular parts shift |1,-1> and |2,-1>
against each other. The frequency of the beams follows the part follow of the whole light shift on the axis.

The light comes from a further laser far below the line (far, core.one_laser.far) or from the cooling laser through AOMs (near). The settings are those of core.raman_schemes, after them follow, and for near the logarithm of
the power of the second beam over that of the first."""
from dataclasses import replace

import numpy as np
from scipy.special import jv

from . import collisions as CO, modes as M, one_laser as ONE, raman as RA, raman_cooling as RC, raman_schemes as RS, structure, trajectories as TR

NODES, PAIRS, SHARED_LEVELS = 12, 4, 24                            # of the search: the distances from the axis and the pairs of phases of the two modes, and the axial levels with several atoms in a site
EACH, PHASES = 138, 8                                              # the atoms of a cloud for each pair of phases, and the pairs
SIDES = ((-1.0, 0.5), (1.0, 0.5))                                  # the errors of a field that scatters, in units of its standard deviation, with their weights (Gauss and Hermite)


def limits(name, source):
    """(lower, upper) limits of the settings"""
    q, n = ONE.NEAR[name], ONE.NEAR[name]["settings"]
    more = 2 if source == "near" else 1
    return np.array(q["lower"][:n + more]), np.array(q["upper"][:n + more])


def polarization(first, dB, angle_deg):
    """Eq. (1) for the first beam or for the second one"""
    a = 0.0 if dB is None else 10 ** (-dB / 20)
    main, other = (ONE.X, ONE.Y) if first else (ONE.Y, ONE.X)
    return {q: (main[q] + a * np.exp(2j * np.radians(angle_deg)) * other[q]) / np.sqrt(1 + a * a) for q in (1, -1)}


def raman_light(name, source, below_GHz, R, dB, angles):
    """the strength, the light shift and the photons of the two beams (core.one_laser.response) with the polarizations of an apparatus"""
    m, (a, b) = RS.SCHEMES[name]["pair"][0][1], (polarization(first, dB, angle) for first, angle in ((True, angles[0]), (False, angles[1])))
    nu, split = RA.fine_structure_GHz() - RA._ground_GHz(1) - below_GHz, ONE.SPLITTING_GHZ
    second = (nu - split, np.sqrt(R), b)
    if source == "near":
        first = (nu, 1.0, a)
        q = ONE.response([first], [second], [(first, second)], m=m)
        return dict(q, scattered=ONE.scattered([first, second]) / q["rabi"] * ONE.AREA)
    lines = [(nu + (n - 1) * split, jv(n, ONE.FAR_INDEX), a) for n in range(-4, 5)]
    return ONE.response(lines, [second], [(lines[5], second)], m=m)


def pumping(name, x, dB, angle_deg):
    """the pumping light at the settings x. That of |1,0> has a linear polarization in the first beam, whose two circular components Eq. (1) gives"""
    if name != ONE.PULSED:
        return RS.light(name, x, RS.F.Condition(extinction_dB=dB))
    part = {q: np.sqrt(2) * abs(v) for q, v in polarization(True, dB, angle_deg).items()}
    return tuple(replace(t, rabi_MHz=t.rabi_MHz * part[t.q]) for t in ONE.pumping(x, None))


def setup(name, source, below_GHz, x, q, error_mG):
    """(pumping light, pulse, what the Raman beams do beside the pulse) at the settings x in the apparatus q, with the error error_mG of the field"""
    n = ONE.NEAR[name]["settings"]
    light = raman_light(name, source, below_GHz, 10 ** x[n + 1] if source == "near" else 1.0, q["dB"], q["angles"])
    pulse = replace(RS.pulse(name, x[:n], RS.F.Condition(), error_mG), shift=light["shift"], follow=x[n])
    part = 2e-3 * np.pi * x[2] * 0.42 * RC.clocked(x[1]) / ONE.AREA
    beside = dict(scattered=part * light["scattered"]) if source == "near" else dict(photons=(part * light["photons"], part * light["other"]))
    return pumping(name, x[:n], q["dB"], q["angles"][0]), pulse, beside


def parts(name, q):
    """[(apparatus, error of the field in mG, weight)] of the mean over the ellipses of the apparatus and over the field that scatters"""
    turns = q.get("turns", [q["angles"]])
    sides = SIDES if q["scatter_mG"] and name == "end" else ((0.0, 1.0),)          # |1,0> and |2,0> do not feel this field
    return [(dict(q, angles=turn), side * q["scatter_mG"], w / len(turns)) for turn in turns for side, w in sides]


def struck(q):
    """the collisions of an atom in each us and the axial levels after one"""
    return (1e-3 * q["partners"] * CO.met(atoms=M.sample(M.Two(), 4000, 24, (37,))[:2]), tuple(CO.quanta(q["T_uK"]))) if q["partners"] else None


def estimate(name, source, below_GHz, x, q, hit=None, nodes=NODES, pairs=PAIRS):
    """<n> of core.raman_cooling.Estimate in the apparatus q, at most five quanta, and nan for settings that the model refuses. hit is struck(q)"""
    pair, levels, total = RS.SCHEMES[name]["pair"], SHARED_LEVELS if hit else RS.LEVELS["default"], 0.0
    try:
        for one, error, share in parts(name, q):
            pumps, pulse, beside = setup(name, source, below_GHz, x, one, error)
            found = []
            for a, b in M.phases(pairs) if q["share"] else ((0.0, 0.0),):
                lattice, cooling = M.Two(q["share"], a), M.Two(q["share"], b)
                with M.guided(lattice, cooling):
                    (radii, weights, visits), kept = M.paths(lattice, "default", nodes)
                    e = RC.Estimate("default", levels, RS.FIELD_G, nodes, *pair)
                    beyond = int(np.floor(TR.wall_radius_um() / radii[1] + 1e-9)) + 1 - nodes          # the nodes of the core between the edge of the lattice and the wall, where no atom of the cloud goes
                    e.orbits = weights, np.pad(visits, ((0, 0), (0, beyond)))
                    found.append((kept, np.mean(e(pumps, pulse, x[3], (7e3, 8.5e3, 1e4), struck=hit, light=cooling.profile, **beside)[0])))
            w, n = np.array(found).T
            total += share * float(w @ n / w.sum())
        return min(total, 5.0)
    except (ValueError, np.linalg.LinAlgError):
        return np.nan


class _Atoms:
    """atoms of core.modes.sample as core.raman_cooling follows them"""

    def __init__(self, pos, vel, levels):
        self.pos, self.vel, self.levels = pos, vel, levels

    def __len__(self):
        return len(self.pos)


def cloud(name, source, below_GHz, x, q, number=0, each=EACH, pairs=PHASES, times_us=(1e3, 2e3, 3e3, 5e3, 7e3, 8e3, 9e3, 1e4)):
    """the moving cloud at the settings x in the apparatus q, with atoms of its own for each number: <n> and its standard error in the window of core.ensemble, the share lost and that in the axial ground level"""
    pair, levels, rows = RS.SCHEMES[name]["pair"], SHARED_LEVELS if q["partners"] else RS.LEVELS["default"], []
    for i, (one, error, share) in enumerate(parts(name, q)):
        pumps, pulse, beside = setup(name, source, below_GHz, x, one, error)
        got, kept = [], []
        for k, (a, b) in enumerate(M.phases(pairs)):
            lattice, cooling = M.Two(q["share"], a if q["share"] else 0.0), M.Two(q["share"], b if q["share"] else 0.0)
            with M.guided(lattice, cooling):
                pos, vel, level, part = M.sample(lattice, each, levels, (number, i, k), "default")
                core = RC.Core(RS.FIELD_G, pumps, (pulse,), *pair, levels=levels, light=cooling.profile, **beside)
                every, ends, late = RC.readings(core, [("pulse", 0), ("pump", x[3])], times_us)
                partners = CO.Partners(q["partners"], q["T_uK"]) if q["partners"] else None
                r = RC.follow(core, [("pulse", 0), ("pump", x[3])], _Atoms(pos, vel, level), every, 1000 * number + 10 * i + k, partners=partners)
            got.append((np.mean(r["n"][np.searchsorted(every, late)], axis=0), r["ground"], r["n"][np.searchsorted(every, ends)]))
            kept.append(part)
        cld = M.GuidedCloud(kept, each)
        window, ground, n_t = (np.concatenate([g[j] for g in got], axis=-1) for j in range(3))
        mean, sem, stay = TR.stratified(window[None, :], cld.atom, cld.weights, cld.counts)
        w = cld.weights[cld.atom] / cld.counts[cld.atom]
        rows.append((share, mean[0], sem[0], 1 - stay[0], float(np.nansum(w * ground) / np.sum(w[np.isfinite(ground)])), TR.stratified(n_t, cld.atom, cld.weights, cld.counts)[0]))
    w = np.array([r[0] for r in rows])
    of = lambda j: float(w @ np.array([r[j] for r in rows]))
    return dict(n_window=of(1), sem_window=float(np.sqrt(np.sum((w * np.array([r[2] for r in rows])) ** 2))), lost_10ms=of(3), P0=of(4), times_us=list(times_us), n_t=(w @ np.array([r[5] for r in rows])).tolist())


def power_uW(name, source, below_GHz, x, q):
    """the power of the first beam in the core at the peak of the pulse"""
    n = ONE.NEAR[name]["settings"]
    return ONE.power_uW(x[2], raman_light(name, source, below_GHz, 10 ** x[n + 1] if source == "near" else 1.0, q["dB"], q["angles"]))


HOME = {name: structure.STATES.index(q["pair"][0]) for name, q in RS.SCHEMES.items()}
