"""The computations of chapter 36. Each stage writes a file in results/, which plots.py and checks.py read:

    python run.py search        results/search.json     the settings of Raman sideband cooling, searched for each scheme from 200/30 uK, first with the estimate of core.raman_cooling and then in the
                                                        whole model
    python run.py final         results/final.json      the moving clouds at these settings from the three initial temperatures
    python run.py errors        results/errors.json     two of them from 200/30 uK in impure pumping light, with an error of the field, at other powers of the Raman beams and with pulses updated less often
    python run.py pairs         results/pairs.json      pulses on |1,-1> and on |1,0> of 87Rb and on |2,-2> of 85Rb, searched for each start, extinction ratio and scatter of the field (core.raman_schemes)
    python run.py tolerance     results/tolerance.json  the estimate of both pairs of 87Rb with a component of the field across the fiber and with pulses of another area, at the settings of pairs
    python run.py whole         results/whole.json      an atom at rest with its whole density matrix, the excited sublevels included, against the chain of the model, cycle by cycle
    python run.py across        results/across.json     atoms at rest at each distance from the axis: the rate at which the pulses take them from n = 1 to n = 0 and <n> after 10 ms, for the pulses on both pairs,
                                                        for longer pulses, and the same for EIT cooling with free tones
    python run.py motion        results/motion.json     the pulses on atoms whose whole motion is a wave function (core.quantum_3d), against the same atoms on classical orbits across the core
    python run.py published     results/published.json  the model with the lattice, the start and the cycle of the published cooling in a hollow-core fiber, and with short pulses in the same lattice
    python run.py remaining     results/remaining.json the atoms that the published pulses leave above the axial ground level, against the mean sideband along their orbits
    python run.py headline      results/headline.json   the cloud from 200/30 uK with pulses of one frequency and pumping light on the D2 line, for the first page

The schemes differ in the pulses, of one frequency near the first red sideband or swept over the sidebands of all the sites, and in the line of the pumping light. In a further scheme both kinds of light
stay on. The model is that of core.raman_cooling. The search runs for one scheme as "search:swept;default". Every part is stored in units/ and read back by a run that was stopped.
RUN_WORKERS sets the number of processes (default 10). RUN_ISOTOPE = 85 runs the stage pairs for 85Rb."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
from dataclasses import replace
from functools import partial
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
import numpy as np                                                 # noqa: E402
import config                                                      # noqa: E402
ISOTOPE = os.environ.get("RUN_ISOTOPE", "87")
config.ISOTOPE = int(ISOTOPE)
if sys.argv[1:2] in (["published"], ["remaining"]):                # the lattice of the published experiment is a parameter of config.py, so that these stages have a process of their own: 85Rb at 821 nm in a mode
    config.ISOTOPE, config.TRAP_WAVELENGTH_NM, config.TRAP_POWER_W, config.MODE_RADIUS_UM = 85, 821.0, 0.105, 22.0          # of 22 um. The power gives an axial frequency of 367 kHz, where the sidebands of its
    # spectrum end. The paper states 400 kHz and, with the Lamb-Dicke parameter 0.20, 372 kHz
    config.STARTS = dict(config.STARTS, default=(100.0, 50.0))      # with the mean axial occupation of 3.3 that it measures before the cooling, for the atoms on bound orbits
from core import constants as C, ensemble as EN, free as F, keep, optimize as O, parameters as par, raman_cooling as RC, raman_schemes as RS, trap          # noqa: E402

RESULTS, UNITS = os.path.join(HERE, "results"), os.path.join(HERE, "units")
WORKERS = int(os.environ.get("RUN_WORKERS", "10"))
CAMPAIGN = "chapter 31"                                              # the label of its random numbers
STARTS = ("colder", "default", "hotter")
SCHEMES = ("one frequency", "swept", "one frequency, D1 pump", "swept, D1 pump", "continuous")
TIMES_US, LEVELS = (300.0, 600.0, 1e3, 2e3, 3e3, 5e3, 7e3, 8e3, 9e3, 1e4), {"colder": 14, "default": 16, "hotter": 24}
SEARCH_COUNT, FINAL_COUNT, ROUNDS, WHOLE_ROUNDS, STILL_ROUNDS = 550, 2200, 16, 2, 6          # the last for the light that stays on, which the estimate does not hold for
# the settings of a scheme: name, start, step of the search, lower and upper bound
COMMON = [("Rabi frequency on the axis (kHz)", 110.0, 20.0, 10.0, 300.0), ("pump time (us)", 7.0, 2.0, 2.0, 30.0), ("pump on F = 2, Rabi frequency (MHz)", 14.0, 3.0, 1.0, 60.0),
          ("pump on F = 1, Rabi frequency (MHz)", 2.0, 0.6, 0.1, 30.0)]
SETTINGS = {"one frequency": [("detuning (kHz)", 240.0, 20.0, 60.0, 420.0), ("pulse (us)", 26.0, 6.0, 8.0, 200.0)] + COMMON,
            "swept": [("first detuning (kHz)", 320.0, 25.0, 60.0, 600.0), ("last detuning (kHz)", 120.0, 25.0, 40.0, 420.0), ("pulse (us)", 140.0, 30.0, 20.0, 600.0)] + COMMON}
SETTINGS["continuous"] = [("detuning (kHz)", 240.0, 20.0, 60.0, 420.0), ("Rabi frequency on the axis (kHz)", 60.0, 15.0, 5.0, 300.0), ("pump on F = 2, Rabi frequency (MHz)", 2.0, 0.6, 0.2, 30.0),
                          ("pump on F = 1, Rabi frequency (MHz)", 1.0, 0.3, 0.1, 30.0)]
for name in ("one frequency", "swept"):
    SETTINGS[name + ", D1 pump"] = SETTINGS[name]


def impure(tones, extinction_dB):
    """the tones with the opposite circular polarization that an extinction ratio leaves in each of them, added without interference"""
    a = 10 ** (-extinction_dB / 20)
    return tuple(tones) + tuple(RC.Pump(t.F, t.excited, t.detuning_MHz, -t.q, t.direction, a * t.rabi_MHz, t.line) for t in tones)


def pumps(on_2_MHz, on_1_MHz, line="D2"):
    """the pumping light: sigma- on F = 1 -> F' = 1, which leaves |1,-1> dark, sigma- on F = 2 -> F' = 2, and sigma+ on F = 2 -> F' = 1, which empties the sublevels that sigma- light leaves. The first
    two travel with one Raman beam and the last with the other, as the light of the cooling does. The tone on F = 1 has its own power, since it alone excites |1,-1>, through |2',-2>. This sublevel lies
    157 MHz from F' = 1 on the D2 line and 817 MHz on the D1 line"""
    return RC.Pump(1, 1, 0.0, -1, 1, on_1_MHz, line), RC.Pump(2, 2, 0.0, -1, 1, on_2_MHz, line), RC.Pump(2, 1, 0.0, 1, -1, 0.7 * on_2_MHz, line)


def sequence(scheme, x):
    """(pumps, pulses, cycle) of the scheme at the settings x"""
    if scheme.startswith("continuous"):
        delta, rabi, on_2, on_1 = x
        return pumps(on_2, on_1), (RC.Pulse(delta, rabi, RC.STEP_US, shape="square"),), [("both", 0)]
    *pulse, rabi, wait, on_2, on_1 = x
    light = pumps(on_2, on_1, "D1" if scheme.endswith("D1 pump") else "D2")
    if scheme.startswith("swept"):
        first, last, tau = pulse
        return light, (RC.Pulse(first, rabi, tau, last),), [("pulse", 0), ("pump", wait)]
    delta, tau = pulse
    return light, (RC.Pulse(delta, rabi, tau),), [("pulse", 0), ("pump", wait)]


def _one(job):
    """one cloud: (scheme, settings, start, atoms, seed)"""
    scheme, x, start, count, seed = job
    light, pulses, cycle = sequence(scheme, x)
    core = RC.Core(par.CLOCK_FIELD_G, light, pulses, levels=LEVELS[start])
    return RC.evaluate(core, cycle, count, CAMPAIGN, start, TIMES_US, seed)


_QUICK = {}


def _quick(job):
    """the estimate of core.raman_cooling at the settings of a job (scheme, settings, start): the mean of ln <n> at 7, 8.5 and 10 ms"""
    scheme, x, start = job
    light, pulses, cycle = sequence(scheme, x)
    if start not in _QUICK:
        _QUICK[start] = RC.Estimate(start, LEVELS[start], par.CLOCK_FIELD_G)
    n, kept = _QUICK[start](light, pulses[0], cycle[1][1], (7e3, 8.5e3, 1e4))
    return float(np.mean(n))


def _whole(job):
    """<n> from 7 to 10 ms of SEARCH_COUNT atoms, half of them with the light on all the time, in the whole model at the settings of a job (scheme, settings, start), with the same atoms and random
    numbers for every job"""
    return _one(job + (SEARCH_COUNT // 2 if job[0].startswith("continuous") else SEARCH_COUNT, 0))["n_window"]


def descend(pool, evaluate, scheme, start, x, h, rounds):
    """rounds of steps in every setting and of a joint step to the lowest points of the parabolas through them. The steps halve when no point lies lower by 2 percent"""
    lo, hi = (np.array([row[i] for row in SETTINGS[scheme]], float) for i in (3, 4))
    y, step, path = np.array(x, float), np.array(h, float), []
    for _ in range(rounds):
        points = [y] + [np.clip(y + s * step * e, lo, hi) for e in np.eye(len(y)) for s in (-1, 1)]
        v = pool.map(evaluate, [(scheme, p.tolist(), start) for p in points], chunksize=1)
        d = np.zeros(len(y))
        for i in range(len(y)):
            a, b, c = np.log([v[1 + 2 * i], v[0], v[2 + 2 * i]])
            bend = a + c - 2 * b
            d[i] = np.clip(0.5 * (a - c) / bend, -1.5, 1.5) if bend > 0 else (1.5 if c < a else -1.5)
        more = [np.clip(y + f * d * step, lo, hi) for f in (1.0, 0.5)]
        points, v = points + more, v + pool.map(evaluate, [(scheme, p.tolist(), start) for p in more], chunksize=1)
        best = int(np.argmin(v))
        path.append(dict(x=points[best].tolist(), n=v[best], start=v[0], steps=step.tolist()))
        if best == 0 or v[best] > 0.98 * v[0]:
            step = 0.5 * step
            if np.all(step < 0.2 * np.array(h)):
                break
        y = points[best]
    return path


def search(which=None):
    """a search with the estimate, from the settings of SETTINGS, and WHOLE_ROUNDS rounds of the whole model from where it ends, for pairs (scheme, start)"""
    pairs, out = [which] if which else [(s, "default") for s in SCHEMES], {}
    with Pool(WORKERS) as pool:
        for scheme, start in pairs:
            tag = "%s_%s" % (scheme.replace(", ", "_").replace(" ", "_"), start)
            x, h = ([row[i] for row in SETTINGS[scheme]] for i in (1, 2))
            still = scheme.startswith("continuous")                  # the estimate holds for separate pulses alone
            quick = [] if still else keep.unit(UNITS, "quick_" + tag, [x, h, ROUNDS], lambda: descend(pool, _quick, scheme, start, x, h, ROUNDS))
            y, rounds = (x, STILL_ROUNDS) if still else (quick[-1]["x"], WHOLE_ROUNDS)
            whole = keep.unit(UNITS, "whole_" + tag, [y, h, rounds, SEARCH_COUNT], lambda: descend(pool, _whole, scheme, start, y, h, rounds))
            print(scheme, start, "%d rounds of the estimate. The whole model from %.4f to %.4f" % (len(quick), whole[0]["start"], whole[-1]["n"]), np.round(whole[-1]["x"], 1).tolist(), flush=True)
            out["%s; %s" % (scheme, start)] = dict(x=whole[-1]["x"], n=whole[-1]["n"], estimate=quick, whole=whole)
    save("search.json", dict(count=SEARCH_COUNT), out)


def final():
    """the clouds of every scheme from the three starts, with the settings found from 200/30 uK"""
    found, out, parts = O.load(RESULTS, "search.json")["clouds"], {}, 8
    with Pool(WORKERS) as pool:
        for scheme, start in [(s, t) for t in STARTS for s in SCHEMES if "%s; default" % s in found]:
            key, q = "%s; %s" % (scheme, start), found["%s; default" % scheme]
            rows = keep.unit(UNITS, "final_%s" % key.replace("; ", "_").replace(", ", "_").replace(" ", "_"), [q["x"], FINAL_COUNT, RC.SAMPLED], lambda: pool.map(_one, [(scheme, q["x"], start, FINAL_COUNT // parts, 1 + k) for k in range(parts)], chunksize=1))
            n = np.array([r["n_t"] for r in rows])
            out[key] = dict(x=q["x"], times_us=rows[0]["times_us"], n_t=n.mean(0).tolist(), sem_t=(n.std(0, ddof=1) / np.sqrt(parts)).tolist(), kept_t=np.mean([r["kept_t"] for r in rows], axis=0).tolist(),
                            n_window=float(np.mean([r["n_window"] for r in rows])), sem_window=float(np.std([r["n_window"] for r in rows], ddof=1) / np.sqrt(parts)),
                            lost_10ms=float(np.mean([r["lost_10ms"] for r in rows])), **{k: float(np.mean([r[k] for r in rows])) for k in ("home", "P0", "photons")})
            print(key, "%.4f +- %.4f, lost %.3f, photons %.0f" % (out[key]["n_window"], out[key]["sem_window"], out[key]["lost_10ms"], out[key]["photons"]), flush=True)
    save("final.json", dict(count=FINAL_COUNT), out)


ERRORS = {"extinction ratio (dB)": (25.0, 20.0, 15.0, 10.0), "field (mG)": (-50.0, -20.0, -10.0, 10.0, 20.0, 50.0), "Rabi frequency (percent)": (-20.0, -10.0, 10.0, 20.0),
          "extinction ratio of the tone on F = 1 (dB)": (20.0,), "extinction ratio of the tones on F = 2 (dB)": (20.0,), "update time of the pulse (us)": (1.0, 2.0)}
ERROR_SCHEMES, ERROR_COUNT = ("one frequency", "swept"), 1100
PAIR_KHZ_PER_MG = 1.40                                             # by which the frequency of |1,-1> -> |2,-1> falls with the field


def _error(job):
    """one cloud with an error: (scheme, settings, kind of error, its value, atoms, seed)"""
    scheme, x, kind, value, count, seed = job
    light, (pulse,), cycle = sequence(scheme, x)
    if kind == "extinction ratio (dB)":
        light = impure(light, value)
    elif kind.startswith("extinction"):                            # of one part of the pumping light, to find the tone that heats
        part, rest = (light[:1], light[1:]) if "on F = 1" in kind else (light[1:], light[:1])
        light = impure(part, value) + tuple(rest)
    elif kind.startswith("field"):                                 # the pulse keeps its frequency while the line falls, so that it lies nearer to the carrier
        moved = lambda f: None if f is None else f - PAIR_KHZ_PER_MG * value
        pulse = replace(pulse, delta_kHz=moved(pulse.delta_kHz), end_kHz=moved(pulse.end_kHz))
    elif kind.startswith("Rabi"):
        pulse = replace(pulse, rabi_kHz=pulse.rabi_kHz * (1 + 0.01 * value))
    parts = RC.PARTS
    if kind.startswith("update"):                                  # a generator that holds the amplitude and the frequency of the pulse this long
        RC.PARTS = int(round(RC.STEP_US / value))
    core = RC.Core(par.CLOCK_FIELD_G, light, (pulse,), levels=LEVELS["default"])
    RC.PARTS = parts
    return RC.evaluate(core, cycle, count, CAMPAIGN, "default", TIMES_US, seed)


def errors():
    found, out, parts = O.load(RESULTS, "search.json")["clouds"], {}, 4
    with Pool(WORKERS) as pool:
        for scheme in ERROR_SCHEMES:
            x = found["%s; default" % scheme]["x"]
            cases = [("none", 0.0)] + [(kind, v) for kind, values in ERRORS.items() for v in values]
            jobs = [(scheme, x, kind, v, ERROR_COUNT // parts, 11 + k) for kind, v in cases for k in range(parts)]
            rows = keep.unit(UNITS, "errors_%s" % scheme.replace(", ", "_").replace(" ", "_"), [x, [list(c) for c in cases], ERROR_COUNT, RC.SAMPLED], lambda: pool.map(_error, jobs, chunksize=1))
            out[scheme] = []
            for i, (kind, v) in enumerate(cases):
                n = np.array([r["n_window"] for r in rows[parts * i:parts * (i + 1)]])
                out[scheme].append(dict(kind=kind, value=v, n_window=float(n.mean()), sem_window=float(n.std(ddof=1) / np.sqrt(parts))))
                print(scheme, kind, v, "%.4f +- %.4f" % (out[scheme][-1]["n_window"], out[scheme][-1]["sem_window"]), flush=True)
    save("errors.json", dict(count=ERROR_COUNT), out)


def save(name, head, out):
    before = O.load(RESULTS, name)["clouds"] if os.path.exists(os.path.join(RESULTS, name)) else {}
    O.save(RESULTS, name, dict(head, clouds={**before, **out}))


def pairs(names=None):
    """one condition changes at a time. The other conditions start from the settings of pure light and a steady field"""
    unit = lambda name, inputs, compute: keep.unit(UNITS, "%s_%s" % (ISOTOPE, name), inputs, compute)
    with Pool(WORKERS) as pool:
        for name, s in RS.SCHEMES.items():
            if names is not None and name not in names:
                continue
            rows = [RS.searched(pool, unit, name, RS.CONDITIONS[0], s["start"], True)]
            for c in RS.CONDITIONS[1:]:
                rows.append(RS.searched(pool, unit, name, c, rows[0]["x"], False))
                r = rows[-1]
                print("%sRb %s, %s, %s dB, %g mG: %.5f +- %.5f (estimate %.5f), lost %.3f" % (ISOTOPE, name, c.start, c.extinction_dB, c.scatter_mG, r["n_window"], r["sem_window"], r["estimate"], r["lost_10ms"]), flush=True)
            before = O.load(RESULTS, "pairs.json") if os.path.exists(os.path.join(RESULTS, "pairs.json")) else {}
            O.save(RESULTS, "pairs.json", {**before, ISOTOPE: {**before.get(ISOTOPE, {}), name: rows}})


ACROSS_mG, AREAS = (0.0, 10.0, 30.0, 100.0, 300.0), (0.7, 0.8, 0.9, 1.0, 1.1, 1.2, 1.3)


def _estimate(name, x, pulse):
    """the estimate of <n> of a scheme in a steady field and pure light, with the pulse given"""
    c = RS.CONDITIONS[0]
    e = RC.Estimate(c.start, RS.LEVELS[c.start], RS.FIELD_G, home=RS.SCHEMES[name]["pair"][0], other=RS.SCHEMES[name]["pair"][1])
    return float(np.mean(e(RS.light(name, x, c), pulse, x[3], (7e3, 8.5e3, 1e4), **RS.beams(pulse))[0]))


ALONG_mG = (0.0, 3.0, 6.0, 10.0, 15.0, 20.0, 27.0, 35.0, 50.0, 70.0, 100.0, 150.0, 200.0, 300.0, 500.0, 1000.0)          # an error of the field along the fiber


def along(name, x):
    """the estimate for an error of the field along the fiber, of the worse sign"""
    return [max(_estimate(name, x, RS.pulse(name, x, RS.CONDITIONS[0], sign * e)) for sign in ((1, -1) if e else (1,))) for e in ALONG_mG]


def tolerance():
    """a component of the field across the fiber turns the axis of the atoms, and the light along the fiber then has parts of the other polarizations about it. A pulse of too large an area turns the atoms of
    high axial levels by more than half a period. turned holds the share of the atoms of each axial level on the axis that the pulse of each area takes to the other sublevel"""
    c, out = RS.CONDITIONS[0], dict(mG=ACROSS_mG, areas=AREAS, across={}, area={}, turned={}, errors_mG=ALONG_mG, along={})
    for name in ("end", "m = 0"):
        x = O.load(RESULTS, "pairs.json")["87"][name][0]["x"]
        p = RS.pulse(name, x, c, 0.0)
        out["across"][name], pulses = [], [replace(p, rabi_kHz=p.rabi_kHz * f) for f in AREAS]
        for mG in ACROSS_mG:
            RC.TILT_DEG = float(np.degrees(np.arctan(1e-3 * mG / RS.FIELD_G)))
            out["across"][name].append(_estimate(name, x, p))
        RC.TILT_DEG = 0.0
        out["area"][name], out["along"][name] = [_estimate(name, x, q) for q in pulses], along(name, x)
        core, N = RC.Core(RS.FIELD_G, RS.light(name, x, c), pulses, *RS.SCHEMES[name]["pair"], levels=RS.LEVELS[c.start], nodes=RC.QUICK_NODES), RS.LEVELS[c.start]
        rows = [np.linalg.multi_dot([step[0] for step in q]) for q in core.pulses]                # the propagator of each pulse on the axis, for the row of amplitudes
        out["turned"][name] = [np.sum(np.abs(U[:N, N:]) ** 2, axis=1).tolist() for U in rows]
        print(name, "field across the fiber", np.round(out["across"][name], 5).tolist(), "area", np.round(out["area"][name], 5).tolist(), flush=True)
    O.save(RESULTS, "tolerance.json", out)


# the whole density matrix -------------------------------------------------------------------------------------------------------------------------
PLACES_um, CYCLES, FEW = (0.0, 7.0, 11.0), 12, 4                    # the distances from the axis, the cycles and the axial levels


def _by_matrix(job):
    """a pulse sequence with the whole density matrix of an atom held at a distance from the axis, beside the chain of the study"""
    from core import full_pulses as FP
    name, x, dB, r, start, light = job
    pumps = None
    if light:                                                      # both circular polarizations on F = 2 -> F' = 1 with one frequency 18 MHz below the line, for 3.3 us
        pumps = [replace(t, excited=1, of=(1, -1), rabi_MHz=21.0, detuning_MHz=-18.0) if t.F == 2 else t for t in RS.light(name, x, RS.CONDITIONS[0])]
        x = [*x[:3], 3.3, *x[4:]]
    return FP.compare(name, x, F.Condition(extinction_dB=dB), r, CYCLES, FEW, start, pumps)


def whole():
    x = {n: O.load(RESULTS, "pairs.json")["87"][n][0]["x"] for n in ("end", "m = 0")}
    jobs = [(n, x[n], None, r, start, False) for n in x for r in PLACES_um for start in (1, 0)] + [(n, x[n], 20.0, 0.0, start, False) for n in x for start in (1, 0)] + [("m = 0", x["m = 0"], None, 0.0, 1, True)]
    with Pool(min(WORKERS, len(jobs))) as pool:
        got = [pool.apply_async(keep.unit, (UNITS, "whole_%s_%s_%g_%d_%s" % (j[0].replace(" ", "").replace("=", ""), j[2], j[3], j[4], "one" if j[5] else "0"), [list(map(str, j)), CYCLES, FEW], partial(_by_matrix, j))) for j in jobs]
        got = [g.get() for g in got]
    rows = [dict(name=j[0], extinction_dB=j[2], start=j[4], one_frequency=j[5], **g) for j, g in zip(jobs, got)]
    for r in rows:
        print("%s, %s dB, %.1f um, from n = %d%s: <n> %s whole, %s chain" % (r["name"], r["extinction_dB"], r["r_um"], r["start"], ", one frequency on F = 2" * r["one_frequency"], np.round(r["whole"][::3] + r["whole"][-1:], 5).tolist(), np.round(r["chain"][::3] + r["chain"][-1:], 5).tolist()), flush=True)
    O.save(RESULTS, "whole.json", dict(rows=rows, cycles=CYCLES, levels=FEW))


# the motion in three dimensions -------------------------------------------------------------------------------------------------------------------
ATOMS, CHUNK, REPEATS, MOTION_NODES = int(os.environ.get("RUN_ATOMS", "448")), 4, 8, 80          # the atoms followed as wave functions, those of one part, the classical runs of each atom, and the nodes of the light
COUNT_OF_CLOUD = 550                                               # a quarter of the trajectories of the cloud that the atoms are drawn from
MOTION_US = (50.0, 100.0, 200.0, 300.0, 500.0, 700.0, 1e3, 1.5e3, 2e3)


def _motion_core(name, nodes=MOTION_NODES):
    """(core, cycle, field) of a scheme at its settings from 200/30 uK in pure light. The schemes "pulses of 120 us" and alike are that on |1,-1> with a longer and weaker pulse"""
    rows, which = O.load(RESULTS, "pairs.json").get("87", {}), "end" if name.startswith("pulses of") else name
    x, c = rows[which][0]["x"] if which in rows else RS.SCHEMES[which]["start"], RS.CONDITIONS[0]
    pulse = RS.pulse(which, x, c, 0.0)
    if name.startswith("pulses of"):                              # the same area, whose narrow spectrum meets the sidebands of fewer distances from the axis
        us = float(name.split()[2])
        pulse = replace(pulse, duration_us=us, rabi_kHz=pulse.rabi_kHz * pulse.duration_us / us, delta_kHz=LONG_kHz)
    with RS.tilted(which) as field:
        return RC.Core(field, RS.light(which, x, c), (pulse,), *RS.SCHEMES[which]["pair"], levels=RS.LEVELS["default"], nodes=nodes), [("pulse", 0), ("pump", x[3])]


LONG_kHz = 265.0                                                   # its detuning, that of the sideband 7.5 um from the axis, where most atoms are
_MOTION = {}


def _drawn(cld, count):
    """count atoms of the cloud drawn in proportion to their weights, at even steps of the cumulative weight, so that each stands for the same share of the thermal atoms and every orbit has its part"""
    per = cld.weights[cld.atom] / cld.counts[cld.atom]
    return np.searchsorted(np.cumsum(per) / per.sum(), (np.random.default_rng(36).permutation(count) + 0.5) / count)


def _motion(job):
    """<n> of the atoms first to first + CHUNK of those drawn from the cloud at MOTION_US, as wave functions and on classical orbits"""
    from core import quantum_3d as Q3
    name, first, count = job
    if name not in _MOTION:
        _MOTION.clear()
        core, cycle = _motion_core(name)
        _MOTION[name] = core, cycle, Q3.Site(core)
    core, cycle, site = _MOTION[name]
    cld = EN.cloud(4 * COUNT_OF_CLOUD, CAMPAIGN, core.N, "default")
    atoms = _drawn(cld, count)[first:first + CHUNK]
    whole = [Q3.follow(site, cycle, cld.pos[i], cld.vel[i], int(cld.levels[i]), MOTION_US, (int(i), first + k)) for k, i in enumerate(atoms)]
    orbit = RC.follow(core, cycle, cld, MOTION_US, 1000 + first, idx=np.repeat(atoms, REPEATS))
    return dict(whole=[q["n"] for q in whole], photons=[q["photons"] for q in whole], cut=[q["cut"] for q in whole], orbits=orbit["n"].reshape(len(MOTION_US), -1, REPEATS).transpose(1, 2, 0).tolist())


REST_um = np.arange(0.0, 17.1, 1.0).tolist()                       # the distances of atoms at rest in EIT cooling


def _eit_at_rest(job):
    """(rate from n = 1 to n = 0 (1/ms), <n> after 10 ms) of an atom at rest in the light of free tones"""
    from core.level_rates import Estimate
    pair, x, r = job
    e = Estimate(F.FreeProblem(F.stretched() if pair == "stretched" else F.clock(2), "D2"), x, rest_um=r)
    return float(1e3 * e.cooling[0, 0]), e.mean()


def _at_rest(name):
    """the same for the pulses of a scheme at every node: the rate from ten cycles that start in n = 1, and <n> after 10 ms from the axial temperature of 30 uK"""
    core, cycle = _motion_core(name, 40)
    e = RC.Estimate("default", core.N, RS.FIELD_G)
    T, N, h, period = e.cycle(core, cycle[1][1]), core.N, core.home * core.N, len(core.pulses[0]) * RC.STEP_US + RC.clocked(cycle[1][1])
    out, ladder = dict(r_um=core.radii.tolist(), rate=[], n=[], period_us=period), np.tile(np.arange(N), RC.NG)
    for j, q in enumerate(core.sites):
        one = np.zeros(RC.NG * N)
        one[h + 1] = 1.0
        ground = (one @ np.linalg.matrix_power(T[j], 10)).reshape(RC.NG, N)[:, 0].sum()
        out["rate"].append(float(-1e3 * np.log(max(1 - ground, 1e-12)) / (10 * period)))
        warm = np.zeros(RC.NG * N)
        warm[h:h + N] = np.where(np.arange(N) < q["n"], np.exp(-q["E"] / (2 * np.pi) * 1e3 / (C.KHZ_PER_UK * config.STARTS["default"][1])), 0.0)
        v = (warm / warm.sum()) @ np.linalg.matrix_power(T[j], int(1e4 / period))
        out["n"].append(float(v @ ladder / v.sum()))
    return out


def across():
    tones = O.load(os.path.join(os.path.dirname(HERE), "32_free_tones", "results"), "conditions.json")["87"]
    jobs = [(pair, tones["D2 " + pair][0]["x"], r) for pair in ("clock 2", "stretched") for r in REST_um]
    schemes = ("end", "m = 0", "pulses of 40 us", "pulses of 120 us")
    with Pool(WORKERS) as pool:
        pulses, light = pool.map_async(_at_rest, schemes, chunksize=1), pool.map_async(_eit_at_rest, jobs, chunksize=1)
        out, light = dict(zip(schemes, pulses.get())), light.get()
    for k, pair in enumerate(("clock 2", "stretched")):
        rate, n = zip(*light[k * len(REST_um):(k + 1) * len(REST_um)])
        out["EIT, " + pair] = dict(r_um=REST_um, rate=rate, n=n)
    radii = np.array(out["end"]["r_um"])
    w, share = RC.visits("default", radii)
    O.save(RESULTS, "across.json", dict(schemes=out, visited=(w @ share).tolist(), sideband_kHz=[float(trap.axial_frequency_kHz() * np.sqrt(trap.profile(r))) for r in radii]))
    for name, q in out.items():
        print(name, "rate (1/ms)", [round(float(np.interp(r, q["r_um"], q["rate"])), 2) for r in (0, 4, 8, 10, 12, 14)], "<n>", [round(float(np.interp(r, q["r_um"], q["n"])), 5) for r in (0, 4, 8, 10, 12, 14)], flush=True)


def motion(*names):
    from core import quantum_3d as Q3
    out = O.load(RESULTS, "motion.json")["schemes"] if os.path.exists(os.path.join(RESULTS, "motion.json")) else {}
    with Pool(WORKERS) as pool:
        for name in names or ("end", "m = 0", "pulses of 120 us"):
            core, cycle = _motion_core(name)
            tag, jobs = name.replace(" ", "").replace("=", ""), [(name, first, ATOMS) for first in range(0, ATOMS, CHUNK)]
            got = [pool.apply_async(keep.unit, (UNITS, "drawn_%s_%d_%d" % (tag, ATOMS, j[1]), [repr(core.pulses[0][0][0][0, 0]), repr(cycle), MOTION_US, Q3.VERSION], partial(_motion, j))) for j in jobs]
            got = [g.get() for g in got]
            whole, orbits = (np.array([row for g in got for row in g[k]], float) for k in ("whole", "orbits"))          # atoms (x runs) x times, nan once lost
            row = dict(photons=float(np.mean([v for g in got for v in g["photons"]])), cut=float(np.max([v for g in got for v in g["cut"]])))
            for key, n in (("whole", whole[:, None, :]), ("orbits", orbits)):
                alive, runs = np.isfinite(n), n.shape[1]
                kept = alive.mean(axis=(0, 1))
                mean = np.nansum(n, axis=(0, 1)) / alive.sum(axis=(0, 1))
                each = np.sum(np.where(alive, np.nan_to_num(n) - mean, 0.0), axis=1) / runs
                row[key] = dict(n=mean.tolist(), sem=(np.sqrt(np.sum(each ** 2, axis=0)) / len(n) / kept).tolist(), kept=kept.tolist())
            out[name] = row
            print(name, "whole", np.round(row["whole"]["n"], 4).tolist(), "+-", np.round(row["whole"]["sem"], 4).tolist(), "orbits", np.round(row["orbits"]["n"], 4).tolist(), "photons %.1f, cut %.1e" % (row["photons"], row["cut"]), flush=True)
            O.save(RESULTS, "motion.json", dict(times_us=MOTION_US, atoms=ATOMS, schemes=out))


# the published cooling ----------------------------------------------------------------------------------------------------------------------------
LONG, SHORT = dict(duration_us=250.0, pump_us=25.0, shape="square", cycles=(10, 20, 30, 45, 60, 90, 120)), dict(duration_us=20.0, pump_us=25.0, shape="blackman", cycles=(60, 120, 180, 280, 370, 550, 730))
# the peak Rabi frequency and the detuning below the carrier (kHz), which the paper gives as the axial frequency, and whether the first Raman beam also meets the lattice beam that runs with it. The second Raman beam
# is a beam of the lattice, and the other one has its frequency and polarization. This pair gives no recoil and doubles the carrier
PULSES = [(LONG, rabi, delta, both) for both in (False, True) for delta in (367.0, 345.0, 320.0, 295.0) for rabi in (30.0, 45.0, 65.0, 95.0)] + [(SHORT, 150.0, 300.0, False)]


# the spectra of the paper: the detuning of the Raman pair from the carrier (kHz), the durations of the pulse at which the upper level is read and the Rabi frequencies tried, since the paper gives neither
SPECTRUM_kHz, PROBES_US, PROBE_RABI, SEEDS = tuple(range(-920, 921, 20)), (25.0, 50.0, 100.0, 150.0, 250.0), (20.0, 30.0, 45.0, 65.0), 2


def _after(q, cycles):
    """the time (us) at which a number of cycles of the pulses q ends"""
    return cycles * (RC.clocked(q["duration_us"]) + RC.clocked(q["pump_us"]))


def _published_core(q, rabi, delta, both):
    """the pulses and the pumping light of the paper. The field lies along the fiber. pi light on F = 2 -> F' = 2 of the D1 line enters from the side of the fiber and leaves |2, 0> dark, and linearly polarized
    light along the fiber on F = 3 -> F' = 3 empties the upper level"""
    RC.ETA_RATIO = C.D1["wavelength_nm"] / config.TRAP_WAVELENGTH_NM          # the Raman beams have the wavelength of the lattice
    pumps = (RC.Pump(1, 1, 0.0, 0, 0, 1.5, "D1"), RC.Pump(2, 2, 0.0, 1, 1, 3.0, "D1", (1, -1)), RC.Pump(2, 2, 0.0, -1, 1, 3.0, "D1", (1, -1)))
    return RC.Core(2.0, pumps, (RC.Pulse(delta, rabi, q["duration_us"], None, q["shape"]),), home=(1, 0), other=(2, 0), levels=26, echo=(1.0, 0.0) if both else (0.0, 0.0))


def _published(job):
    """<n> of the cloud after a number of cycles"""
    q, rabi, delta, both, seed = job
    core = _published_core(q, rabi, delta, both)
    return RC.evaluate(core, [("pulse", 0), ("pump", q["pump_us"])], 110, "published %d" % seed, "default", [_after(q, c) for c in q["cycles"]], seed)


def _spectrum(job):
    """the share of the atoms of one cloud in the upper hyperfine level (detunings x durations) after a Raman pulse of the Rabi frequency given, from the start or, with a detuning of the cooling, after its cycles"""
    rabi, both, cooling, seed = job
    core, cld, state = _published_core(LONG, rabi, cooling or 0.0, both), EN.cloud(110, "published %d" % seed, 26, "default"), None
    if cooling is not None:
        state = RC.follow(core, [("pulse", 0), ("pump", LONG["pump_us"])], cld, [_after(LONG, LONG["cycles"][-1])], seed)["state"]
    per, out = cld.weights[cld.atom] / cld.counts[cld.atom], []
    for f in SPECTRUM_kHz:
        core.pulses = [core.propagators(RC.Pulse(-f, rabi, PROBES_US[-1], None, "square"))]
        u = RC.follow(core, [("pulse", 0)], cld, PROBES_US, seed, state=state)["upper"]
        out.append([float(np.nansum(per * v) / per[np.isfinite(v)].sum()) for v in u])
    return out


def agreement(share, measured):
    """(chi^2 per point, scale, offset) of the measured optical depths against the share of the atoms in the upper level, with errors of 5 percent and 0.012"""
    y = np.array(measured)
    e = np.hypot(0.012, 0.05 * y)
    M = np.vstack([share, np.ones(len(y))]).T / e[:, None]
    c = np.linalg.lstsq(M, y / e, rcond=None)[0]
    return float(np.sum((M @ c - y / e) ** 2) / len(y)), float(c[0]), float(c[1])


def published():
    seeds, rows = 2, []                                           # the clouds of each, with 1536 trajectories
    jobs = [(*q, s) for q in PULSES for s in range(seeds)]
    points = O.load(RESULTS, "measured.json")                      # the points of Fig. 2b of the paper, read from the figure
    at = lambda name: np.interp(np.array(SPECTRUM_kHz) * 1e-3, points["MHz"], points[name])
    with Pool(WORKERS) as pool:
        run = lambda name, f, jobs: [g.get() for g in [pool.apply_async(keep.unit, (UNITS, "%s_%d" % (name, i), list(j) + [RC.SAMPLED], partial(f, j))) for i, j in enumerate(jobs)]]
        got = run("published", _published, jobs)
        first = [(rabi, both, None, s) for both in (False, True) for rabi in PROBE_RABI for s in range(SEEDS)]
        before = np.mean(np.reshape(run("spectrum", _spectrum, first), (2, len(PROBE_RABI), SEEDS, len(SPECTRUM_kHz), len(PROBES_US))), axis=2)
        tries = sorted((agreement(before[b, i, :, k], at("without")) + (b, i, k) for b in range(2) for i in range(len(PROBE_RABI)) for k in range(len(PROBES_US))), key=lambda v: v[0])
        best = {b: next(v for v in tries if v[3] == b) for b in range(2)}
        _, _, _, b, i, k = tries[0]
        cooled = [(PROBE_RABI[i], bool(b), delta, s) for delta in (367.0, 345.0, 320.0, 295.0) for s in range(SEEDS)]
        after = np.mean(np.reshape(run("cooled", _spectrum, cooled), (4, SEEDS, len(SPECTRUM_kHz), len(PROBES_US))), axis=1)[:, :, k]
    spectra = dict(kHz=SPECTRUM_kHz, rabi_kHz=PROBE_RABI[i], us=PROBES_US[k], both=bool(b), before=before[b, i, :, k].tolist(), fit=tries[0][:3], other=[best[1 - b][0], PROBE_RABI[best[1 - b][4]], PROBES_US[best[1 - b][5]]],
                   after=[dict(delta_kHz=q[2], share=a.tolist(), fit=agreement(a, at("with_rsc"))) for q, a in zip(cooled[::SEEDS], after)])
    print("spectrum before the cooling:", [(round(v[0], 1), "both" if v[3] else "one", PROBE_RABI[v[4]], PROBES_US[v[5]]) for v in tries[:6]], "after it:", [(a["delta_kHz"], round(a["fit"][0], 1)) for a in spectra["after"]], flush=True)
    for k, (q, rabi, delta, both) in enumerate(PULSES):
        c = got[k * seeds:(k + 1) * seeds]
        n = np.array([v["n_t"] for v in c])
        rows.append(dict(rabi_kHz=rabi, delta_kHz=delta, both=both, ms=[1e-3 * _after(q, n_) for n_ in q["cycles"]], n=n.mean(axis=0).tolist(), sem=(n.std(axis=0, ddof=1) / np.sqrt(seeds)).tolist(), P0=float(np.mean([v["P0"] for v in c])),
                         lost=float(np.mean([v["lost_10ms"] for v in c])), **q))
        print("%g us, %g kHz, %g kHz below the carrier%s:" % (q["duration_us"], rabi, delta, ", both pairs" * both), np.round(rows[-1]["n"], 3).tolist(), "P0 %.2f" % rows[-1]["P0"], flush=True)
    cld = EN.cloud(4400, "published", 26)
    O.save(RESULTS, "published.json", dict(rows=rows, spectra=spectra, axial_kHz=trap.axial_frequency_kHz(), start=float(cld.weights[cld.atom] / cld.counts[cld.atom] @ cld.levels / np.sum(cld.weights[cld.atom] / cld.counts[cld.atom]))))


def orbit_sidebands(cld, steps=4000, step_us=0.5):
    """(kHz) the axial frequency of the local site, averaged over 2 ms of the orbit of each trajectory in the lattice alone"""
    from core import orbits as OB
    pos, vel, out = np.array(cld.pos, float), np.array(cld.vel, float), np.zeros(len(cld.pos))
    acc = OB.acceleration(pos, 0.0)
    for _ in range(steps):
        vel += 0.5 * step_us * acc
        pos += step_us * vel
        acc = OB.acceleration(pos, 0.0)
        vel += 0.5 * step_us * acc
        out += trap.axial_frequency_kHz() * np.sqrt(trap.profile(np.hypot(pos[:, 0], pos[:, 1]))) / steps
    return out


def _remaining(delta):
    """<n> of each trajectory of one cloud after the published cycles at the Rabi frequency of the fitted spectrum, None once it is lost"""
    r = RC.follow(_published_core(LONG, 45.0, delta, False), [("pulse", 0), ("pump", LONG["pump_us"])], EN.cloud(110, "published 0", 26, "default"), [_after(LONG, LONG["cycles"][-1])], 0)
    return [float(v) if np.isfinite(v) else None for v in r["n"][-1]]


def remaining():
    deltas, cld = (367.0, 320.0), EN.cloud(110, "published 0", 26, "default")
    with Pool(min(WORKERS, len(deltas))) as pool:
        n = [g.get() for g in [pool.apply_async(keep.unit, (UNITS, "remaining_%g" % d, [d, RC.SAMPLED], partial(_remaining, d))) for d in deltas]]
    O.save(RESULTS, "remaining.json", dict(delta_kHz=deltas, n=n, sideband_kHz=orbit_sidebands(cld).round(2).tolist(), weight=(cld.weights[cld.atom] / cld.counts[cld.atom]).tolist()))


def headline():
    """the cloud from 200/30 uK with pulses of one frequency and pumping light on the D2 line, for the map of the chapters"""
    q = O.load(RESULTS, "final.json")["clouds"]["one frequency; default"]
    O.save(RESULTS, "headline.json", dict(n_window=q["n_window"], sem=q["sem_window"], P0_10ms=q["P0"], label="%s, pulses", start="default", what="Raman sideband cooling, pulses of one frequency, pumping light on the D2 line"))


STAGES = dict(search=search, final=final, errors=errors, pairs=pairs, tolerance=tolerance, whole=whole, across=across, motion=motion, published=published, remaining=remaining, headline=headline)

if __name__ == "__main__":
    if sys.argv[1:] in (["-h"], ["--help"]):
        sys.exit(print(__doc__))
    for name in sys.argv[1:] or list(STAGES):
        print(name, flush=True)
        if ":" in name:
            name, arg = name.split(":")
            args = tuple(arg.replace("_", " ").split(";"))
            STAGES[name](*args) if name == "motion" else STAGES[name](args)
        else:
            STAGES[name]()
