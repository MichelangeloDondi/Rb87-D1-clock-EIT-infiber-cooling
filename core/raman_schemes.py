"""The Raman pulses that chapters 36 and 37 compare with EIT cooling, for the pairs of sublevels |1,-1>, |2,-1> and |1,0>, |2,0> of 87Rb and |2,-2>, |3,-2> of 85Rb: their light, their settings searched
for a condition of the apparatus with the estimate of core.raman_cooling, and the moving clouds there.

The first scheme pumps with sigma- light on the lower ground level, which leaves |F, -F> dark. The second pumps with both circular polarizations on F = 1 -> F' = 0 of the D2 line, which leaves |1, 0> dark,
since F' = 0 has m' = 0 alone. On F = 2 its two polarizations drive two excited levels, F' = 1 and F' = 2. With one frequency they would make superpositions of the sublevels of F = 2 that are dark, and the
atoms would stay there (core.full_pulses). Its sublevels move little with the field, and it uses both polarizations, so that impure light hardly changes it. All of its light runs along the fiber."""
from contextlib import contextmanager
from functools import lru_cache

import numpy as np

from . import constants as C, free as F, raman as RA, raman_cooling as RC, structure, trap

K = structure.SHIFT
FIELD_G, LEVELS, CAMPAIGN = 3.23, {"colder": 14, "default": 16, "hotter": 24}, "best scheme"
COUNT, CLOUDS = 1100, {1: 8, 2: 4, 5: 2, 10: 2}  # the trajectories of a cloud, and the clouds with atoms of their own for each part: a steady field has one part, a scatter five, and two senses of an ellipse double them. Below 0.001 <n> rests on few hot atoms,
                                    # and the spread of the clouds gives its error
P = RC.Pump
# scheme: the two sublevels of the pulse, the kHz by which its line moves with each mG, the detunings among its settings, the start of the search and the pumping tones from the settings after the pulse:
# log10 of the Rabi frequencies on the upper and on the lower ground level, and detunings
SCHEMES = {"end": dict(pair=((1, -1 - K), (2, -1 - K)), slope=1.40 if K == 0 else 1.87, detunings=1, start=[231.0, 18.0, 215.0, 2.2, 1.45, 0.25, -10.0 - 10.0 * K],
                       light=lambda up, low, d: [P(1, 1, d[0], -1, 1, low), P(2, 2, 0.0, -1, 1, up), P(2, 1, 0.0, 1, -1, 0.7 * up)])}
if K == 0:
    SCHEMES["m = 0"] = dict(pair=((1, 0), (2, 0)), slope=0.0037, detunings=1, start=[235.0, 16.0, 220.0, 3.3, 1.30, 0.03, -9.0],
                            light=lambda up, low, d: [P(1, 0, d[0], 1, -1, low, of=(1, -1)), P(1, 0, d[0], -1, 1, low, of=(1, -1)), P(2, 2, 0.0, -1, 1, up), P(2, 1, 0.0, 1, -1, 0.7 * up)])
NAMES = ["detuning of the pulse (kHz)", "length of the pulse (us)", "peak Rabi frequency (kHz)", "pumping time (us)", "log10 Rabi frequency on the upper ground level (MHz)", "log10 Rabi frequency on the lower ground level (MHz)"]
LOWER, UPPER = [60.0, 6.0, 10.0, 2.0, 0.0, -1.3], [420.0, 60.0, 400.0, 30.0, 1.8, 1.6]
CONDITIONS = [F.Condition(s) for s in ("default", "colder", "hotter")] + [F.Condition(extinction_dB=v) for v in (20.0, 10.0)] + [F.Condition(scatter_mG=v) for v in (10.0, 20.0, 50.0, 100.0)]
SHARED_LEVELS = 24                                                 # the axial levels with several atoms in a site, since a collision gives several quanta (chapter 23)
_ESTIMATES = {}


@contextmanager
def tilted(name):
    """the field of the scheme stands at its angle to the fiber within this block"""
    kept, RC.TILT_DEG = RC.TILT_DEG, SCHEMES[name].get("tilt_deg", 0.0)
    try:
        yield SCHEMES[name].get("field_G", FIELD_G)
    finally:
        RC.TILT_DEG = kept


def one_frequency(tilt_deg=5.0, rabi_kHz=210.0, us=17.0, along=True, phases=16, levels=10):
    """the share of the atoms in n = 1 on the axis that a pulse between |1,-1> and |1,0> takes to n = 0, for two Raman beams of one frequency along the fiber with crossed linear polarizations, in a field that stands at tilt_deg to
    the fiber and makes the red sideband resonant. The vector light shift of such beams stands still, V sin(2 k z - phi) F_z, with a phase phi that changes from site to site. Its part across the field couples the two sublevels, and its
    part along the field shifts them against each other (along). The mean over phases values of phi"""
    a, tilt, nu = np.diag(np.sqrt(np.arange(1.0, levels)), 1), np.radians(tilt_deg), trap.axial_frequency_kHz()
    z, v = np.linalg.eigh(a + a.T)
    eta = 2 * trap.lamb_dicke() * RC.ETA_RATIO                     # 2 k z_0
    Fz, Fx = np.diag([-1.0, 0.0, 1.0]), np.array([[0, 1, 0], [1, 0, 1], [0, 1, 0]]) / np.sqrt(2)
    F = np.sin(tilt) * Fx + (np.cos(tilt) * Fz if along else 0.0)
    still = np.kron(Fz, np.eye(levels)) * nu + np.kron(np.eye(3), np.diag(nu * np.arange(levels)))          # the Zeeman splitting equals the axial frequency
    n = int(round(4 * us))
    t, moved = (np.arange(n) + 0.5) / n, []
    for phi in 2 * np.pi * (np.arange(phases) + 0.5) / phases:
        pattern, psi = np.kron(F, (v * np.sin(eta * z - phi)) @ v.T), np.zeros(3 * levels, complex)
        psi[1] = 1.0
        for w in 0.42 - 0.5 * np.cos(2 * np.pi * t) + 0.08 * np.cos(4 * np.pi * t):
            E, U = np.linalg.eigh(still + w * np.sqrt(2) * rabi_kHz / np.sin(tilt) * pattern)
            psi = U @ (np.exp(-2e-3j * np.pi * E * us / n) * (U.T @ psi))
        moved.append(abs(psi[levels]) ** 2)
    return float(np.mean(moved))


def with_impurity(pumps, dB):
    """every pumping tone with the opposite circular component of the same beam, at the same frequency. Light from the side has both circular components in equal parts"""
    if dB is None:
        return tuple(pumps)
    a = 10 ** (-dB / 20)
    return tuple(pumps) + tuple(P(t.F, t.excited, t.detuning_MHz, q, t.direction if t.q else 1, a * t.rabi_MHz * (1.0 if t.q else np.sqrt(0.5)), t.line, t.of or (t.q,)) for t in pumps for q in ((-t.q,) if t.q else (1, -1)))


def light(name, x, condition):
    """the pumping light of the scheme at the settings x"""
    return with_impurity(SCHEMES[name]["light"](10 ** x[4], 10 ** x[5], x[6:]), condition.extinction_dB)


def circular(dB):
    """the circular part S_3 / S_0 of an elliptical beam of the extinction ratio dB whose two linear components stand a quarter of a period apart"""
    a = 0.0 if dB is None else 10 ** (-dB / 20)
    return 2 * a / (1 + a * a)


def pulse(name, x, condition, error):
    """the pulse at the settings x. error is that of the field in mG, or the pair of it and of the sense of the ellipse. The two Raman beams have crossed linear polarizations, and their impurity lowers the Rabi frequency by twice its share
    of the power. A circular part of the beams shifts the two sublevels |F, -F> of a pulse against each other by this part of the Rabi frequency (core.raman_apparatus). Two beams whose components have any phase have the rms sum
    circular(dB), which the senses 1 and -1 stand for. The frequency of the beams follows the shift on the axis"""
    error_mG, sense = error if np.ndim(error) else (error, 0.0)
    loss = 0.0 if condition.extinction_dB is None else 2 * 10 ** (-condition.extinction_dB / 10)
    return RC.Pulse(x[0] - SCHEMES[name]["slope"] * error_mG, x[2] * (1 - loss), x[1], shift=sense * circular(condition.extinction_dB) if name == "end" else 0.0, follow=1.0)


@lru_cache(maxsize=1)
def _per_area():
    """the photons that an atom on the axis scatters from the Raman beams for each unit of the area of a pulse, and those that change its hyperfine level (the design of chapter 15)"""
    q = RA.raman_design(RA.RAMAN_DETUNING_GHZ, RA.DESIGN, 1.0)
    return 2 * np.pi * C.D2["gamma_MHz"] * abs(q["common_shift_kHz"]) / (1e6 * q["detuning_GHz"]) * 0.42 * RA.TAU_US, q["background"]


def beams(q, phase_noise_dB=None):
    """what the Raman beams do beside the pulse q (core.raman_cooling.Core): their photons, and for a phase noise in dBc/Hz near the detuning of the pulse the transfers on the carrier and the sidebands
    together, the noise times a quarter of the integral of the squared Rabi frequency"""
    us = RC.clocked(q.duration_us)
    area = 2e-3 * np.pi * q.rabi_kHz * 0.42 * us
    flips = 0.0 if phase_noise_dB is None else 10 ** (phase_noise_dB / 10) * 0.25 * 0.3046e-6 * us * (2e3 * np.pi * q.rabi_kHz) ** 2
    return dict(photons=tuple(v * area for v in _per_area()), flips=flips)


def bounds(name):
    n = SCHEMES[name]["detunings"]
    return LOWER + [-60.0] * n, UPPER + [40.0] * n


def estimate(job):
    """<n> of core.raman_cooling.Estimate for the job (name, condition, error of the field in mG, settings), at most five quanta, and nan for settings that the model refuses"""
    name, condition, error, x = job
    levels = max(LEVELS[condition.start], SHARED_LEVELS) if condition.struck else LEVELS[condition.start]
    key = (name, condition.start, levels)
    with tilted(name) as field:
        if key not in _ESTIMATES:
            _ESTIMATES[key] = RC.Estimate(condition.start, levels, field, home=SCHEMES[name]["pair"][0], other=SCHEMES[name]["pair"][1])
        try:
            q = pulse(name, x, condition, error)
            n, _ = _ESTIMATES[key](light(name, x, condition), q, x[3], (7e3, 8.5e3, 1e4), struck=condition.struck, **beams(q))
            return min(float(np.mean(n)), 5.0)
        except (ValueError, np.linalg.LinAlgError):
            return np.nan


def cloud(job):
    """a moving cloud for the job (name, condition, error of the field in mG, settings, number), whose number gives it atoms and random numbers of its own"""
    name, condition, error, x, number = job
    with tilted(name) as field:
        q = pulse(name, x, condition, error)
        core = RC.Core(field, light(name, x, condition), (q,), *SCHEMES[name]["pair"], levels=LEVELS[condition.start], **beams(q))
    return RC.evaluate(core, [("pulse", 0), ("pump", x[3])], COUNT, "%s %d" % (CAMPAIGN, number), condition.start, seed=5 + number)


def field_parts(condition, name="m = 0"):
    """the errors of the field and their weights. The impurity of the pumping light has no phase here, since this light keeps no coherence between the ground sublevels. That of the Raman beams makes two parts of each error for the sublevels
    |F, -F>, one for each sense of the ellipse"""
    parts = [(k, w) for _, k, w in F.Condition(condition.start, None, condition.scatter_mG).parts()]
    return parts if name != "end" or condition.extinction_dB is None else [((k, sense), 0.5 * w) for k, w in parts for sense in (1.0, -1.0)]


def searched(pool, unit, name, condition, x0, fresh):
    """the row of a scheme for a condition: its settings searched from x0, in more rounds when fresh, and the moving cloud there. unit(part, inputs, compute) keeps the parts"""
    from .search import evolution
    (lower, upper), parts = bounds(name), field_parts(condition, name)
    more = ["ellipses"] if np.ndim(parts[0][0]) else []
    key = "%s_%s_%s_%g" % (name.replace(" ", "").replace("=", ""), condition.start, condition.extinction_dB, condition.scatter_mG)

    def values(X):
        v = pool.map(estimate, [(name, condition, e, list(map(float, x))) for x in X for e, _ in parts], chunksize=1)
        return np.log(np.reshape(v, (len(X), len(parts))) @ np.array([w for _, w in parts]))

    def compute():
        x, v, record = evolution(values, np.clip(x0, lower, upper), lower, upper, population=16, rounds=30 if fresh else 20, width=0.08 if fresh else 0.05, patience=12, tol=0.01)
        return dict(x=x.tolist(), n=float(np.exp(v)), evaluations=record["evaluations"])
    q = unit("pulse_" + key, [list(map(float, x0)), repr(condition), fresh] + more, compute)
    each = CLOUDS[len(parts)]
    got = unit("clouds_" + key, [q["x"], repr(condition), COUNT, each, RC.SAMPLED] + more, lambda: pool.map(cloud, [(name, condition, e, q["x"], i * each + k) for i, (e, _) in enumerate(parts) for k in range(each)], chunksize=1))
    w = np.array([v for _, v in parts])
    of = lambda k: np.reshape([g[k] for g in got], (len(parts), each, -1))                    # parts x clouds x times
    mean = {k: float(w @ of(k).mean(axis=1)[:, 0]) for k in ("n_window", "lost_10ms", "P0", "photons", "home")}
    return dict(start=condition.start, extinction_dB=condition.extinction_dB, scatter_mG=condition.scatter_mG, x=q["x"], estimate=q["n"],
                sem_window=float(np.sqrt(w ** 2 @ of("n_window")[:, :, 0].var(axis=1, ddof=1) / each)), times_us=got[0]["times_us"], n_t=(w @ of("n_t").mean(axis=1)).tolist(), **mean)
