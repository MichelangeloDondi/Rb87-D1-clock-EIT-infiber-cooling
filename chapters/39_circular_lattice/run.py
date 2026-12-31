"""The computations of chapter 39. Each stage writes a file in results/, which plots.py and checks.py read:

    python run.py shifts     results/shifts.json     the light shift of the transition between the two sublevels of a pair against the field, the polarization and the wavelength of the lattice, with the
                                                     published cancellation at 806 nm
    python run.py storage    results/storage.json    the share of a stored light pulse that the final cloud returns against the time, for each pair and polarization, with errors of the field and of the
                                                     polarization, for colder atoms, for light from both sides and in a field with a gradient
    python run.py echo       results/echo.json       the same memory in linear light with two echo pulses that exchange the sublevels, exact and with errors
    python run.py published  results/published.json  the same model with the lattices of two published experiments on 85Rb in a hollow-core fiber: the contrast of a microwave interferometer and the light that a
                                                     memory returns, without the cancellation of the light shift
    python run.py search     results/searches.json   the settings of the clock pair of the D2 line with free tones and with the EOM, in linear and in circular lattice light, at the clock field and at the field
                                                     without a light shift
    python run.py clouds     results/clouds.json     the moving clouds at these settings
    python run.py causes     results/causes.json     the estimate of the clock pair in circular light without the vector parts of the light shift, with the settings searched again. This light differs from linear
                                                     light only by the coupling of sublevels of 5P3/2 two units of m apart
    python run.py deep       results/deep.json       the light of the EOM in circular lattice light of other powers, with settings searched for each, and its clouds
    python run.py stretched  results/stretched.json  the stretched pairs of both lines against the circular part of the lattice light, with every setting searched, and their clouds in linear and in circular light
    python run.py sense      results/sense.json      the clouds of the stretched pair of the D1 line with one laser for a circular part of 0.4 in both senses
    python run.py waves      results/waves.json      the same pair in circular light with the whole motion of every atom as a wave function
    python run.py fields     results/fields.json     the stretched pair of the D1 line with one laser in circular light, with every setting searched at weaker fields
    python run.py second     results/second.json     an atom of the stretched pair of the D1 line held at a distance from the axis, in linear and in circular light, in two programs
    python run.py two_modes  results/two_modes.json  the same pair with a share of every beam in the second guided mode, in linear and in circular light, and with one percent in the lattice or in the cooling light alone,
                                                     with a cloud in circular light for one percent in this mode
    python run.py shield     results/shield.json     the fields that the cooling and the memory require, beside those measured without and with a magnetic shield
    python run.py headline   results/headline.json   the cloud that the first page quotes

The polarization of the lattice is a value of config.py that core reads when it loads. The stages search and clouds therefore start a process for each polarization, with RUN_CIRCULAR in its environment. Every
part is stored in units/ and read back by a run that was stopped. RUN_WORKERS sets the number of processes (default 8), and
RUN_PURITIES=pure limits the searches and the clouds to some extinction ratios."""
import json
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import subprocess
import sys
import time
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
import config                                                      # noqa: E402

config.LATTICE_CIRCULAR = float(os.environ.get("RUN_CIRCULAR", "0"))
# the experiments on 85Rb: the wavelength (nm) and the depth (uK) of the lattice, the radius of the mode (um) and the radial temperature (uK) [M. Xin et al., Phys. Rev. Lett. 122, 163901 (2019); W. S. Leong et
# al., Phys. Rev. Research 2, 033320 (2020)]. The second paper states neither the depth nor the temperature in the lattice, which are taken from the first one, with the temperature varied
EXPERIMENTS = {"interferometer": dict(wavelength_nm=875.0, depth_uK=537.0, radius_um=22.0, T_uK=90.0, measured_ms=3.0, error_ms=0.1),
               "interferometer, 77 uK": dict(wavelength_nm=875.0, depth_uK=537.0, radius_um=22.0, T_uK=77.0, measured_ms=3.0, error_ms=0.1),
               "memory": dict(wavelength_nm=821.0, depth_uK=537.0, radius_um=22.0, T_uK=90.0, measured_ms=0.823, error_ms=0.010),
               "memory, 70 uK": dict(wavelength_nm=821.0, depth_uK=537.0, radius_um=22.0, T_uK=70.0, measured_ms=0.823, error_ms=0.010)}
config.TRAP_POWER_W = float(os.environ.get("RUN_LATTICE_W", config.TRAP_POWER_W))
EXPERIMENT = os.environ.get("RUN_EXPERIMENT")
if EXPERIMENT:                                                     # in the process that _published starts
    _e = EXPERIMENTS[EXPERIMENT]
    config.ISOTOPE, config.TRAP_WAVELENGTH_NM, config.MODE_RADIUS_UM, config.FIBER_CORE_DIAMETER_UM = 85, _e["wavelength_nm"], _e["radius_um"], 1.8 * _e["radius_um"]
    config.STARTS = dict(config.STARTS, default=(_e["T_uK"], 0.3 * _e["T_uK"]))
    config.TRAP_POWER_W = float(os.environ.get("RUN_POWER", "0.3"))
import numpy as np                                                 # noqa: E402
from scipy.optimize import brentq                                  # noqa: E402
from core import constants as k, keep, narrow, optima as OPT, optimize as O, parameters as par, polarizability as PO, storage as ST, trap          # noqa: E402

RESULTS, UNITS = os.path.join(HERE, "results"), os.path.join(HERE, "units")
WORKERS = int(os.environ.get("RUN_WORKERS", "8"))
CLOCK_G = 3.229                                                    # the field of the study, at which the clock pair does not feel a change of the field to first order
PAIRS = {"clock": ((1, -1), (2, 1)), "m = 0": ((1, 0), (2, 0)), "stretched": ((1, 1), (2, 1)), "other clock": ((1, 1), (2, -1))}
FIELD_OF = {"clock": CLOCK_G, "m = 0": 0.2, "stretched": -50.0, "other clock": CLOCK_G}
FREE_SPACE = dict(wavelength_nm=1063.8, depth_uK=64.0, fields_G={"m = 0": (4.20, 0.01), "clock": (5.37, 0.01), "other clock": (5.93, 0.02)},          # Y. O. Dudin et al., Phys. Rev. A 81, 041805 (2010)
                  fall_ms={"m = 0": 320.0, "clock": 430.0, "other clock": 100.0})
PUBLISHED = dict(wavelength_nm=806.0, circular=0.99, reduction_percent=95.0, error_percent=2.0, zero_G=3.43, zero_error_G=0.03)          # R. Chicireanu et al., Phys. Rev. Lett. 106, 063002 (2011)


MODEL = "%.4e" % (ST.structure.hyperfine_polarizability(2, 1064.0) - ST.structure.hyperfine_polarizability(1, 1064.0))          # the stored parts of the memory belong to this light shift


def still_field(circular=1.0, wavelength_nm=None, depth=1.0):
    """the field (G) at which the light shift of the clock pair vanishes on the axis"""
    f = lambda b: ST.pair_shift(PAIRS["clock"], b, depth * trap.depth_MHz(), circular, wavelength_nm)
    return float(brentq(f, 3.0, 30.0)) if f(3.0) * f(30.0) < 0 else None


def shifts():
    U, B = trap.depth_MHz(), np.round(np.arange(2.0, 7.01, 0.1), 3)
    recoil = lambda nm: k.H / (2 * k.MASS * (nm * 1e-9) ** 2) * 1e-6          # MHz
    at_field = {"%g" % A: [ST.pair_shift(PAIRS["clock"], b, U, A) for b in B] for A in (0.0, 0.9, 1.0, -1.0)}
    others = {name: {"%g" % A: ST.pair_shift(PAIRS[name], FIELD_OF[name], U, A) for A in (0.0, 1.0, -1.0)} for name in PAIRS}
    nm = [798, 800, 802, 804, 806, 808, 810, 812, 815, 818, 821, 825, 830, 840, 852, 870, 890, 920, 950, 980, 1020, 1064]
    scan = [dict(wavelength_nm=w, zero_G=still_field(1.0, w, 30 * recoil(w) / U),
                 ratio=ST.pair_shift(PAIRS["clock"], CLOCK_G, 30 * recoil(w), 1.0, w) / ST.pair_shift(PAIRS["m = 0"], 0.2, 30 * recoil(w), 0.0, w)) for w in nm]
    p = PUBLISHED["wavelength_nm"]
    test = dict(PUBLISHED, model_ratio=ST.pair_shift(PAIRS["clock"], CLOCK_G, 30 * recoil(p), 0.99, p) / ST.pair_shift(PAIRS["m = 0"], 0.2, 30 * recoil(p), 0.0, p), model_zero_G=still_field(0.99, p, 30 * recoil(p) / U))
    # the field that the vector shift stands for, and the field without a shift on the axis: from the two D lines alone, as in the model, from the sums over states and from these with measured elements
    own, stands = ST.structure.circular_field_G(U), lambda a: -2 * U * a[1] / a[0] / (k.MU_B_MHZ_PER_G * k.LEVELS["5S1/2"]["g_J"])
    vector = {name: dict(field_G=G, zero_G=still_field(G / own)) for name, G in (("lines", own), ("sums", stands(PO.ground(config.TRAP_WAVELENGTH_NM))), ("measured", stands(PO.ground(config.TRAP_WAVELENGTH_NM, **PO.MEASURED))))}
    print({name: "%.4f G, zero at %.3f G" % (q["field_G"], q["zero_G"]) for name, q in vector.items()}, flush=True)
    deep = FREE_SPACE["depth_uK"] * k.KHZ_PER_UK * 1e-3                # MHz
    free = dict(FREE_SPACE, model_G={name: float(brentq(lambda b: ST.pair_shift(PAIRS[name], b, deep, 1.0, FREE_SPACE["wavelength_nm"]), 3.0, 9.0)) for name in FREE_SPACE["fields_G"]})
    print("without a shift at 1063.8 nm", {name: "%.3f G against %.2f" % (G, FREE_SPACE["fields_G"][name][0]) for name, G in free["model_G"].items()}, flush=True)
    O.save(RESULTS, "shifts.json", dict(free_space=free, vector=vector, depth_MHz=U, fields_G=B.tolist(), clock_kHz=at_field, others_kHz=others, zero_G=still_field(), zero_09_G=still_field(0.9), scan=scan, published=test))
    print("zero at %.3f G, at 806 nm the ratio is %.3f and the zero at %.3f G" % (still_field(), test["model_ratio"], test["model_zero_G"]), flush=True)


# the storage of light -----------------------------------------------------------------------------------------------------------------------------------------
ATOMS, SEEDS, LONG_US, LONGER_US = 2000, (39, 40, 41, 42), 100000.0, 200000.0          # independent sets of atoms. The longer time holds the longest storage
ERRORS_G = (-0.5, -0.3, -0.2, -0.15, -0.1, -0.07, -0.05, -0.04, -0.03, -0.02, -0.01, 0.01, 0.02, 0.035, 0.05, 0.07, 0.1, 0.15, 0.2, 0.3, 0.5)          # from the field without a light shift on the axis
LOWER_G = -0.022                                                  # the field of the longest storage, from the field without a light shift on the axis
SPREADS_MG = (0.03, 0.1, 0.2, 0.3, 0.5, 1.0, 2.0, 3.0, 10.0, 30.0)          # of the field along the cloud, rms
KEPT = 0.9                                                         # the share returned that ends the useful time of a memory


def _orbits(args):
    T_uK, long_us, levels = args[:3]
    seed, lost = (list(args[3:]) + [SEEDS[0], 0.0][len(args) - 3:])
    o = ST.Orbits("default", ATOMS, long_us, levels=levels, T_uK=T_uK, seed=seed)
    return o.without(lost) if lost else o


def _amplitudes(job):
    """{name: its amplitude at the kept times and around LONG_US} of the cases of one set of atoms, with the mean profile of these atoms"""
    o = _orbits(job[0])
    t = o.times_us
    kept, late = _kept(t), np.nonzero(np.abs(t - LONG_US) <= 500.0)[0]
    pack = lambda a: [a.real.tolist(), a.imag.tolist()]
    out = {}
    for name, pair, B, A, more in job[1]:
        a = o.amplitude(PAIRS[pair], B, A, **more)
        out[name] = dict(kept=pack(a[kept]), late=pack(a[late]))
    return dict(mean=float(np.sqrt(o.at_once)), times_us=t[kept].tolist(), cases=out)


def _kept(t):
    return np.unique(np.concatenate([[0], np.round(np.geomspace(1, len(t) - 1, 90)).astype(int)]))


def _together(parts, times_us, smooth):
    """the light returned by all the sets of atoms together, and its times with 1/e and with the share KEPT. parts: [(mean profile, amplitudes)] of each set"""
    whole = lambda which, some: np.abs(np.mean([np.array(a[which][0]) + 1j * np.array(a[which][1]) for _, a in some], axis=0)) ** 2 / np.mean([m for m, _ in some]) ** 2
    R = whole("kept", parts)
    fall = ST.smooth_fall(times_us, R, ST.NOISE / np.sqrt(len(parts))) if smooth else (np.array(times_us), R)          # beams from both ends lose a part of the light within microseconds, with no noise to smooth
    late = whole("late", parts)
    each = [ST.falls_to(*(ST.smooth_fall(times_us, q) if smooth else (np.array(times_us), q)), KEPT) for q in (whole("kept", [s]) for s in parts)]
    return dict(times_us=times_us, returned=R.tolist(), fall_us=ST.falls_to(*fall), useful_us=ST.falls_to(*fall, KEPT), useful_each_us=each, after_100ms=float(late.mean()) if len(late) else float("nan"))


ECHO_MS = (0.2, 0.3, 0.5, 0.7, 1.0, 1.5, 2.0, 3.0, 5.0, 7.0, 10.0, 15.0, 20.0, 30.0, 40.0, 50.0, 70.0, 99.0)


def echo():
    """the memory in linear light with two echo pulses, at a quarter and at three quarters of the storage time, which leave every atom in the sublevel where it began"""
    o = _orbits((200.0, LONG_US, 0))
    out = dict(times_ms=ECHO_MS, pulses=2)
    for name, wrong in (("exact", 0.0), ("99 percent", 0.01), ("95 percent", 0.05)):
        out[name] = o.echoed(PAIRS["clock"], CLOCK_G, 1e3 * np.array(ECHO_MS), 2, 0.0, wrong).tolist()
        print(name, np.round(out[name], 3).tolist(), flush=True)
    O.save(RESULTS, "echo.json", out)


def storage():
    B0 = still_field()
    cases = [("linear", "clock", CLOCK_G, 0.0, {}), ("circular, clock field", "clock", CLOCK_G, 1.0, {}), ("circular, still field", "clock", B0, 1.0, {}), ("m = 0, linear", "m = 0", 0.2, 0.0, {}),
             ("other sense", "clock", CLOCK_G, -1.0, {})]
    cases += [("field %+g" % e, "clock", B0 + e, 1.0, {}) for e in ERRORS_G]
    cases += [("part %g" % A, "clock", B0, A, {}) for A in (0.9, 0.95, 0.98, 0.99)] + [("part %g, own field" % A, "clock", still_field(A), A, {}) for A in (0.8, 0.9, 0.95)]
    # a field that differs along the cloud spreads the transition by the slope of the pair: 1.4 kHz/mG for the stretched pair, 0.86 kHz/G^2 times the distance from the clock field for the clock pair, and in the lattice a
    # part of the light shift
    on_axis = lambda pair, B, A: float(abs(np.polynomial.polynomial.polyval(1.0, ST.slope_curve(PAIRS[pair], B, A))))
    slope = {"clock": on_axis("clock", B0, 1.0), "stretched": on_axis("stretched", -50.0, 0.0), "clock, free": abs(ST.field_slope(PAIRS["clock"], B0))}
    cases += [("gradient %g mG" % g, "clock", B0, 1.0, dict(spread_mG=g)) for g in SPREADS_MG]
    cases += [("lower field, gradient %g mG" % g, "clock", B0 + LOWER_G, 1.0, dict(spread_mG=g)) for g in (0.0,) + SPREADS_MG]
    cases += [("stretched, gradient %g mG" % g, "stretched", -50.0, 0.0, dict(spread_mG=g)) for g in (0.0, 0.1, 1.0)]
    cases += [("from both sides", "clock", B0, 1.0, dict(opposite_nm=780.241))]
    sets = [((200.0, LONGER_US, 0), cases), ((200.0, 20000.0, None), [("from both sides, as loaded", "clock", CLOCK_G, 0.0, dict(opposite_nm=780.241)), ("as loaded, linear", "clock", CLOCK_G, 0.0, {})]),
            ((200.0, LONG_US, None), [("as loaded, circular", "clock", B0, 1.0, {})])]
    sets += [((c, LONG_US, 0), [("at %g uK" % c, "clock", CLOCK_G, 0.0, {})]) for c in (100.0, 40.0, 10.0)]
    # the atoms after the cooling of the stage clouds: the photons give them two thirds of a recoil energy each across the core, half of it kinetic, and the atoms lost had the widest orbits
    cooled = next(r for r in O.load(RESULTS, "clouds.json")["rows"] if r["light"] == "EOM" and r["circular"] == 1.0 and r["field"] == "still" and r["extinction_dB"] is None)
    warmer = 200.0 + cooled["photons"] * (k.H / 780.241e-9) ** 2 / (2 * k.MASS) / k.KB * 1e6 / 3
    sets += [((round(warmer, 2), LONGER_US, 0, None, round(cooled["lost_10ms"], 4)), [("after the cooling", "clock", B0, 1.0, {}), ("after the cooling, lower field", "clock", B0 + LOWER_G, 1.0, {})])]
    jobs = [((q[0][:3] + (seed,) + q[0][4:]), q[1]) for q in sets for seed in SEEDS]
    keys = ["storage_%d" % n for n in range(len(jobs))]
    todo = [(UNITS, key, [list(map(str, j[0])), [list(map(str, c)) for c in j[1]], ATOMS, ST.STEP_US, ST.STORE_US, MODEL], j) for key, j in zip(keys, jobs)]
    with Pool(min(WORKERS, 3)) as pool:                           # 1 to 2 GB for each process
        got = pool.starmap(_kept_amplitudes, todo, chunksize=1)
    out = {}
    for n, (about, own) in enumerate(sets):
        parts = got[n * len(SEEDS):(n + 1) * len(SEEDS)]
        for name, pair, B, A, more in own:
            out[name] = dict(pair=pair, B_G=B, circular=A, T_uK=about[0], levels="start" if about[2] is None else about[2], more=more,
                             **_together([(p["mean"], p["cases"][name]) for p in parts], parts[0]["times_us"], "opposite_nm" not in more))
    # the light shift against the depth at both fields, and the depth of each orbit in the mean over its time
    o, p = _orbits((200.0, 20000.0, 0)), np.linspace(0, 1, 51)
    share, edges = np.histogram(o.seen.mean(axis=0), bins=25, range=(0, 1), density=True)
    # the depth of the largest shift that gives the phases of the orbits the least spread, from the regression of the mean square of the depth on its mean, with the weight of each atom at the reading
    long_ = _orbits((200.0, LONG_US, 0))
    w, mean, square = long_.profile[-1] / long_.profile[-1].sum(), long_.seen.mean(axis=0), (long_.seen ** 2).mean(axis=0)
    regressed = float(0.5 * (w * (mean - w @ mean) * (square - w @ square)).sum() / (w * (mean - w @ mean) ** 2).sum())
    c = ST.shift_curve(PAIRS["clock"], B0, 1.0)
    late_flat = float((np.abs((long_.profile[-100:] * np.exp(1j * long_._collected(np.array([c[0], c[1] + c[2], 0.0, 0.0, 0.0]))[-100:])) @ long_.weights) ** 2 / long_.at_once).mean())          # without the second order in the depth
    shift = lambda e, x: 1e3 * np.polynomial.polynomial.polyval(x, ST.shift_curve(PAIRS["clock"], B0 + e, 1.0))
    fields, fine = (("still", 0.0), ("lower", LOWER_G)), np.linspace(0, 1, 1001)
    depths = dict(depth=p.tolist(), shift_Hz={name: shift(e, p).tolist() for name, e in fields}, edges=edges.tolist(), share=share.tolist(), mean=float(o.seen.mean()), regressed=regressed, late_flat=late_flat, least={name: float(fine[int(np.argmin(shift(e, fine)))]) for name, e in fields})
    O.save(RESULTS, "storage.json", dict(atoms=ATOMS * len(SEEDS), zero_G=B0, lower_G=LOWER_G, half_Hz=1e3 * ST.pair_shift(PAIRS["clock"], B0, 0.5 * trap.depth_MHz(), 1.0), slope_kHz_per_G=slope, kept=KEPT, warmer_uK=warmer, photons=cooled["photons"],
                                         depths=depths, cases=out))
    for name, q in out.items():
        say = lambda v: "%.2f" % (1e-3 * v) if v == v else "more than %g" % (1e-3 * q["times_us"][-1])
        print("%-32s 1/e after %s ms, 90 percent up to %s ms, in each set %s, after 100 ms %.3f" % (name, say(q["fall_us"]), say(q["useful_us"]), " ".join(say(v) for v in q["useful_each_us"]), q["after_100ms"]), flush=True)


def _kept_amplitudes(units, key, about, job):
    return keep.unit(units, key, about, lambda: _amplitudes(job))


def experiment():
    """in the process of one experiment: the contrast |<exp(i phi)>| of the superposition of both sublevels m = 0, and the light returned, against the time"""
    o = ST.Orbits("default", 3000, 12000.0)
    pair = ((2, 0), (3, 0)) if (3, 0) in ST.structure.STATES else ((1, 0), (2, 0))
    C, R = np.abs(np.exp(1j * o.phases(pair, 2.0)) @ o.weights), o.returned(pair, 2.0)
    print(json.dumps(dict(depth_uK=trap.depth_uK(), shift_Hz=1e3 * ST.pair_shift(pair, 2.0, trap.depth_MHz()), times_us=o.times_us[::20].tolist(), contrast=C[::20].tolist(), returned=R[::20].tolist())))


def published():
    """both papers fit A [1 + (T / T_c)^2]^(-3/2), here as well"""
    from scipy.optimize import curve_fit
    out, f = {}, lambda x, A, Tc: A * (1 + (x / Tc) ** 2) ** -1.5
    for name, e in EXPERIMENTS.items():
        def go(power):
            r = subprocess.run([sys.executable, os.path.abspath(__file__), "experiment"], stdout=subprocess.PIPE, text=True, cwd=HERE, env=dict(os.environ, RUN_EXPERIMENT=name, RUN_POWER="%.9g" % power), check=True)
            return json.loads(r.stdout.strip().splitlines()[-1])
        power = 0.3 * e["depth_uK"] / keep.unit(UNITS, "published_depth_%g_%g" % (e["wavelength_nm"], e["T_uK"]), [name, e], lambda: go(0.3))["depth_uK"]          # the depth is proportional to the power
        q = keep.unit(UNITS, "published_%s" % name.replace(" ", "_").replace(",", ""), [name, e, power, MODEL], lambda: go(power))
        y, t = np.array(q["contrast" if name.startswith("interferometer") else "returned"]), 1e-3 * np.array(q["times_us"])
        m = t <= (8.0 if name.startswith("interferometer") else 3.0)
        A, Tc = curve_fit(f, t[m], y[m], p0=(1.0, 2.0))[0]
        out[name] = dict(e, power_W=power, model_ms=float(abs(Tc)), amplitude=float(A), **q)
        print("%s: %.2f ms against %.3f +- %.3f ms measured, depth %.0f uK" % (name, abs(Tc), e["measured_ms"], e["error_ms"], q["depth_uK"]), flush=True)
    O.save(RESULTS, "published.json", out)


# the cooling in circular lattice light --------------------------------------------------------------------------------------------------------------------------
LIGHTS, NAMES = ("free", "EOM"), {"free": "D2 clock, AOMs", "EOM": "D2 clock, EOM"}          # an AOM for each tone, or one laser with the EOM
PURITIES = tuple(None if q == "pure" else float(q) for q in os.environ.get("RUN_PURITIES", "pure,20,10").split(","))          # the extinction ratios of a run of the stages search and clouds
CIRCULAR = (0.0, 1.0, -1.0)
CLOUDS, COUNT, FAMILIES = 4, 1100, 4


WITHOUT = os.environ.get("RUN_WITHOUT", "")                         # the part of the light shift that the stage causes switches off in its process
if WITHOUT == "vector parts":                                      # of both levels. Circular light then differs from linear light only by the coupling of sublevels of 5P3/2 two units of m apart, which it lacks
    ST.structure.polarizability.vector = lambda level, wavelength_nm=None, whole=ST.structure.polarizability.vector: 0.0 if level == "5p3/2" else whole(level, wavelength_nm)
    ST.ground_shift.VECTOR = False


def _here(light, dB=None):
    """the settings that chapter 14 finds for this light in linear lattice light, pure and at the extinction ratio dB, and those of the searches before"""
    rows = O.load(os.path.join(os.path.dirname(HERE), "14_polarization", "results"), "equal.json")["rows"]
    return [r["y"] for r in rows if r["name"] == NAMES[light] and r["extinction_dB"] in (None, dB)] + OPT.KNOWN[NAMES[light]]


def _search_one(light, dB, field, pool, more=()):
    """the settings with the lowest estimate in the field given, every other setting searched as in chapter 14 (core.optima): from its settings for linear lattice light and from the settings more, along the best start of
    each of FAMILIES families, which lie apart in the shift by the AOM or in the offset from the two-photon resonance"""
    from core.search import descent
    name = NAMES.get(light, light)
    names, low, high, steps = OPT.box(name)
    low, high, steps, b = np.array(low, float), np.array(high, float), np.array(steps, float), next(i for i, n in enumerate(names) if n.startswith(("B (", "field (")))
    low[b], high[b] = field - 1e-9, field + 1e-9
    free = [i for i in range(len(low)) if high[i] - low[i] > 1e-6]
    starts = [np.clip(np.array(OPT.whole(name, y), float), low, high) for y in (_here(light, dB) if light in NAMES else []) + list(more)]
    v = OPT.mean_estimates(name, starts, pool, dB)
    far, chosen = (lambda a, c: abs(a[4] - c[4]) > 10.0) if name.endswith("EOM") else (lambda a, c: abs(a[2] - c[2]) > 15.0), []
    for j in np.argsort(v):
        if np.isfinite(v[j]) and len(chosen) < FAMILIES and all(far(starts[j], starts[i]) for i in chosen):
            chosen.append(int(j))

    def whole(Y):
        out = [starts[chosen[0]].copy() for _ in Y]
        for z, y in zip(out, Y):
            z[free] = y
        return out
    ends = [descent(lambda Y: np.log(OPT.mean_estimates(name, whole(Y), pool, dB)), starts[j][free], low[free], high[free], steps[free], rounds=20) for j in chosen]
    y, best, _ = min(ends, key=lambda q: q[1])
    return dict(x=whole([y])[0].tolist(), n=float(np.exp(best)), starts=v.tolist(), families=[float(np.exp(q[1])) for q in ends], evaluations=sum(q[2]["evaluations"] for q in ends))


def search_part():
    """the searches of this process, with the polarization of its environment"""
    A, B0 = config.LATTICE_CIRCULAR, still_field()
    with Pool(WORKERS) as pool:
        for light in LIGHTS:
            found = {}
            for dB in PURITIES if A == 1 else (None,):             # impure cooling light in linear lattice light is the subject of chapter 14
                for field in (CLOCK_G, B0):
                    more = [q["x"] for q in found.values()]
                    t = time.time()
                    q = keep.unit(UNITS, "search_%s_%g_%s_%.2f" % (light, A, dB, field), [light, A, dB, field, more, _here(light, dB)], lambda: _search_one(light, dB, field, pool, more))
                    found[dB, field] = q
                    print("%s, S3/S0 = %+g, %s dB, %.2f G: %.5f, starts" % (light, A, dB, field, q["n"]), np.round(q["starts"], 4).tolist(), np.round(q["x"], 3).tolist(), "%.0f s" % (time.time() - t), flush=True)


def _cloud(args):
    key, light, dB, phase, y, j = args
    return OPT.cloud(UNITS, key, NAMES[light], y, j, dB, phase, count=COUNT, label="chapter 39")


def cloud_part():
    A = config.LATTICE_CIRCULAR
    jobs = [("cloud_%s_%g_%s_%s_%d_%d" % (r["light"], A, r["extinction_dB"], r["field"], phase, j), r["light"], r["extinction_dB"], phase, r["x"], j) for r in O.load(RESULTS, "searches.json")["rows"] if r["circular"] == A
            for phase in ((0,) if r["extinction_dB"] is None else (0, 1)) for j in range(CLOUDS if r["extinction_dB"] is None else CLOUDS // 2)]
    with Pool(WORKERS) as pool:
        pool.map(_cloud, jobs, chunksize=1)


def _parts(name):
    """this stage in a process for each polarization"""
    for A in CIRCULAR:
        r = subprocess.run([sys.executable, "-u", os.path.abspath(__file__), name], cwd=HERE, env=dict(os.environ, RUN_CIRCULAR="%g" % A))
        if r.returncode:
            raise RuntimeError("the stage %s failed at S3/S0 = %g" % (name, A))


def search():
    _parts("search_part")
    B0, rows = still_field(), []
    for A in CIRCULAR:
        for light in LIGHTS:
            for dB in PURITIES if A == 1 else (None,):
                for field, B in (("clock", CLOCK_G), ("still", B0)):
                    path = os.path.join(UNITS, "search_%s_%g_%s_%.2f.json" % (light, A, dB, B))
                    if os.path.exists(path):
                        with open(path, encoding="utf-8") as f:
                            rows.append(dict(light=light, circular=A, extinction_dB=dB, field=field, B_G=B, **json.load(f)["value"]))
    O.save(RESULTS, "searches.json", dict(rows=rows))


def clouds():
    _parts("cloud_part")
    rows = []
    for r in O.load(RESULTS, "searches.json")["rows"]:
        got = []
        for phase in ((0,) if r["extinction_dB"] is None else (0, 1)):
            for j in range(CLOUDS if r["extinction_dB"] is None else CLOUDS // 2):
                p = os.path.join(UNITS, "cloud_%s_%g_%s_%s_%d_%d.json" % (r["light"], r["circular"], r["extinction_dB"], r["field"], phase, j))
                if os.path.exists(p):
                    with open(p, encoding="utf-8") as f:
                        got.append(json.load(f)["value"])
        if got:
            n = np.array([q["n_window"] for q in got])
            rows.append(dict({key: r[key] for key in ("light", "circular", "extinction_dB", "field", "B_G", "n")}, n_window=float(n.mean()), sem_window=float(n.std(ddof=1) / np.sqrt(len(n))), clouds=len(got),
                             **{key: float(np.mean([q[key] for q in got])) for key in ("n_10ms", "lost_10ms", "P0", "photons", "home")}, n_t=np.mean([q["n_t"] for q in got], axis=0).tolist(), times_us=got[0]["times_us"]))
            print("%s, S3/S0 = %+g, %s dB, %.2f G: %.5f +- %.5f (estimate %.5f), lost %.3f, in |1,-1> %.3f" % (r["light"], r["circular"], r["extinction_dB"], r["B_G"], n.mean(), rows[-1]["sem_window"], r["n"], rows[-1]["lost_10ms"], rows[-1]["home"]), flush=True)
    O.save(RESULTS, "clouds.json", dict(rows=rows))


CAUSES = ((1.0, "vector parts"),)


def causes_part():
    A = config.LATTICE_CIRCULAR
    with Pool(WORKERS) as pool:
        for light in LIGHTS:
            near = [r["x"] for r in O.load(RESULTS, "searches.json")["rows"] if r["light"] == light and r["extinction_dB"] is None and r["field"] == "clock"]
            q = keep.unit(UNITS, "cause_%s_%g_%s" % (light, A, WITHOUT.replace(" ", "_").replace("/", "")), [light, A, WITHOUT, near], lambda: _search_one(light, None, CLOCK_G, pool, near))
            print("%s, S3/S0 = %+g, without the %s: %.5f" % (light, A, WITHOUT, q["n"]), flush=True)


def causes():
    rows = []
    for A, without in CAUSES:
        r = subprocess.run([sys.executable, "-u", os.path.abspath(__file__), "causes_part"], cwd=HERE, env=dict(os.environ, RUN_CIRCULAR="%g" % A, RUN_WITHOUT=without))
        if r.returncode:
            raise RuntimeError("the stage causes failed without the " + without)
        for light in LIGHTS:
            with open(os.path.join(UNITS, "cause_%s_%g_%s.json" % (light, A, without.replace(" ", "_").replace("/", ""))), encoding="utf-8") as f:
                rows.append(dict(light=light, circular=A, without=without, **json.load(f)["value"]))
    O.save(RESULTS, "causes.json", dict(rows=rows))


DEEP_W = (0.125, 0.25, 0.35, 0.7, 1.0, 1.4, 2.0)                    # of each lattice beam, beside the 0.5 W of the study


def _deep(W):
    """(name, settings and estimate) of the better of the two turns of the search in a lattice of the power W"""
    there = [(name, os.path.join(UNITS, name + "_%g.json" % W)) for name in ("deep", "deep_again")]
    return min(((name, json.load(open(f, encoding="utf-8"))["value"]) for name, f in there if os.path.exists(f)), key=lambda q: q[1]["n"])


def deep_part():
    """the light of the EOM in the lattice of this process, circular and in the field without a light shift, from the settings of chapter 28 in linear light of this power and from those of the study. With RUN_FROM the search
    begins at the settings found in a lattice of that power"""
    W, V = config.TRAP_POWER_W, os.environ.get("RUN_FROM")
    first = next(r["x"] for r in O.load(RESULTS, "searches.json")["rows"] if (r["light"], r["circular"], r["extinction_dB"], r["field"]) == ("EOM", 1, None, "still"))
    near = O.load(os.path.join(os.path.dirname(HERE), "28_lattice_map", "results"), "optima.json")["rows"][NAMES["EOM"] + "|1064|%g" % W]["y"]
    with Pool(WORKERS) as pool:
        if V:
            more = [OPT.moved(NAMES["EOM"], _deep(float(V))[1]["x"], np.sqrt(W / float(V)))]
        else:
            more = [near, first, OPT.moved(NAMES["EOM"], first, trap.axial_frequency_kHz() / OPT.STUDY_KHZ)]
        q = keep.unit(UNITS, ("deep_again_%g" if V else "deep_%g") % W, [W, more], lambda: _search_one("EOM", None, still_field(), pool, more))
        print("%g W: %.5f from" % (W, q["n"]), np.round(q["starts"], 4).tolist(), np.round(q["x"], 3).tolist(), flush=True)
        name, q = _deep(W)
        pool.map(_cloud, [("%s_cloud_%g_%d" % (name, W, j), "EOM", None, 0, q["x"], j) for j in range(CLOUDS)], chunksize=1)


def deep():
    """a process for each power. With FARM_PART the machines share the powers, and the last of them writes the file. Each lattice is then searched again from the settings of the next deeper one, from the deepest on, and the lower of the two estimates counts"""
    mine, count = (int(v) for v in os.environ.get("FARM_PART", "0/1").split("/"))

    def part(W, **more):
        r = subprocess.run([sys.executable, "-u", os.path.abspath(__file__), "deep_part"], cwd=HERE, env=dict(os.environ, RUN_CIRCULAR="1", RUN_LATTICE_W="%g" % W, **more))
        if r.returncode:
            raise RuntimeError("the stage deep failed at %g W" % W)
    for W in DEEP_W[mine::count]:
        part(W)
    rows, there = [], lambda name: os.path.join(UNITS, name + ".json")
    if not all(os.path.exists(there("deep_%g" % W)) for W in DEEP_W):
        print("the other powers belong to other parts and are not stored yet", flush=True)
        return
    for V, W in zip(DEEP_W[::-1], DEEP_W[-2::-1]):
        part(W, RUN_FROM="%g" % V)
    for W in DEEP_W:
        name, q = _deep(W)
        got = [json.load(open(there("%s_cloud_%g_%d" % (name, W, j)), encoding="utf-8"))["value"] for j in range(CLOUDS)]
        n = np.array([c["n_window"] for c in got])
        rows.append(dict(circular=1.0, power_W=W, x=q["x"], n=q["n"], n_window=float(n.mean()), sem_window=float(n.std(ddof=1) / np.sqrt(len(n))), **{k_: float(np.mean([c[k_] for c in got])) for k_ in ("lost_10ms", "P0", "photons", "home")}))
        print("%g W: %.4f +- %.4f (estimate %.4f), lost %.3f" % (W, n.mean(), rows[-1]["sem_window"], q["n"], rows[-1]["lost_10ms"]), flush=True)
    O.save(RESULTS, "deep.json", dict(rows=rows))


STRETCHED = ("D1 stretched, EOM", "D1 stretched, AOMs", "D2 stretched, EOM", "D2 stretched, AOMs")
CIRCLES = (-1.0, -0.8, -0.6, -0.4, -0.2, 0.0, 0.2, 0.4)            # the circular part of the lattice light for the stretched pairs
OUTWARD = ((0.0, -0.2, -0.4, -0.6, -0.8, -1.0, 0.2, 0.4), (-0.8, -0.6, -0.4, -0.2, 0.0, 0.2, 0.4, -1.0))          # the order of the two turns of their searches, each from its neighbors
CROWDS = (1.4, 14.0)                                               # partners in a site
ERRORS_MG = (0.0, 1.0, 2.0, 3.0, 5.0, 7.0, 10.0, 15.0, 20.0, 30.0)  # of the field, with both signs
MANY = lambda name: 3 * CLOUDS if name.startswith("D1") else CLOUDS          # the clouds of one atom in a site in pure light, more of them for the pairs whose light shift the lattice supplies
tag = lambda name: name.replace(", ", "_").replace(" ", "_")


def _circle(name, A, turn):
    path = os.path.join(UNITS, "circle_%s_%g_%d.json" % (tag(name), A, turn))
    return json.load(open(path, encoding="utf-8"))["value"] if os.path.exists(path) else None


def _best(name, A):
    return min((q for q in (_circle(name, A, turn) for turn in (0, 1)) if q), key=lambda q: q["n"], default=None)


def _settings(name, A):
    """the best settings of a stretched pair in the lattice light with the circular part A, for the stages after stretched: those of the searches in units/, or those of results/stretched.json in a copy of the repository without units/"""
    q = _best(name, A) or O.load(RESULTS, "stretched.json")["circular"]["%g" % A][name]["rows"][0]
    return dict(y=q["y"], n=q["n"])


def circle_part():
    """the stretched pairs in lattice light with the circular part of this process, with every setting searched: from the settings of chapter 14, from those of the neighbors in the circular part, and from both with the dark
    resonance moved"""
    A, turn = config.LATTICE_CIRCULAR, int(os.environ["RUN_TURN"])
    i, home = CIRCLES.index(A), {r["name"]: r["y"] for r in O.load(os.path.join(os.path.dirname(HERE), "14_polarization", "results"), "equal.json")["rows"] if r["extinction_dB"] is None}
    with Pool(WORKERS) as pool:
        for name in STRETCHED:
            near, slow = [q["y"] for q in (_best(name, a) for a in CIRCLES[max(i - 1, 0):i + 2]) if q], name == "D2 stretched, EOM"
            if slow and turn:                                      # its tilted field takes ten times longer
                continue
            starts = near + [home[name]] + ([] if slow else [y[:2] + [y[2] + d, y[3] + d] + y[4:] for y in near + [home[name]] for d in (-60.0, 60.0)])
            q = keep.unit(UNITS, "circle_%s_%g_%d" % (tag(name), A, turn), [starts], lambda: OPT.search(name, starts, pool, best=1 if slow else 3))
            print("%s, S3/S0 = %+g, turn %d: %.5f" % (name, A, turn, q["n"]), np.round(q["y"], 2).tolist(), flush=True)


def _inside(name, y):
    """the settings y, or the nearest ones with a smaller detuning that the clouds accept. The model refuses two tones within 5 MHz of a two-photon resonance between ground sublevels, and a search may end at this border"""
    from core import d1, ensemble as EN, trajectories as TR
    for k_ in range(20):
        z = [y[0] - 0.002 * k_] + list(y[1:])
        p, x = OPT.point(name, z)
        try:
            TR.sites_for(p, np.asarray(x, float), EN.FAST_TENSOR["nodes"], OPT.levels("default"), EN.FAST_TENSOR["step_us"])
            return z
        except d1.SecularError:
            pass
    raise ValueError("no settings near %s that the model accepts" % name)


def circle_end():
    """the terms of the narrow resonance at the best settings in the lattice light of this process, and its moving clouds: in pure and in impure light, and for atoms with partners, each with its settings searched"""
    A, out = config.LATTICE_CIRCULAR, {}
    with Pool(WORKERS) as pool:
        for name in STRETCHED:
            best = _best(name, A)
            rows = [dict(y=best["y"], n=best["n"], extinction_dB=None, partners=0.0)]
            if A == -1.0 and name.startswith("D1"):
                rows += [dict(extinction_dB=dB, partners=0.0) for dB in (20.0, 10.0)] + [dict(extinction_dB=None, partners=k_) for k_ in (CROWDS if name.endswith("EOM") else CROWDS[:1])]
            for r in rows:
                key = "circle_%s_%g_%s_%g" % (tag(name), A, r["extinction_dB"], r["partners"])
                if "y" not in r:
                    r.update({k_: v for k_, v in keep.unit(UNITS, key + "_search", [best["y"], r["extinction_dB"], r["partners"]], lambda: OPT.search(
                        name, [best["y"]] + [best["y"][:2] + [best["y"][2] + d, best["y"][3] + d] + best["y"][4:] for d in (-60.0, 60.0)], pool, r["extinction_dB"], best=2, partners=r["partners"])).items() if k_ in ("y", "n")})
                if A in (0.0, -1.0):
                    if r["extinction_dB"] is None and not r["partners"]:
                        r["y"] = _inside(name, r["y"])
                    phases = (0,) if r["extinction_dB"] is None else (0, 1)
                    got = pool.starmap(OPT.cloud, [(UNITS, "%s_cloud_%d_%d" % (key, f, j), name, r["y"], j, r["extinction_dB"], f, 0.0, COUNT, None, "chapter 39", "default", 0.0, None, r["partners"])
                                                   for f in phases for j in range(CLOUDS // 2 if len(phases) == 2 else CLOUDS if r["partners"] else MANY(name))], chunksize=1)
                    n = np.array([c["n_window"] for c in got])
                    r.update(n_window=float(n.mean()), sem_window=float(n.std(ddof=1) / np.sqrt(len(n))), **{k_: float(np.mean([c[k_] for c in got])) for k_ in ("lost_10ms", "P0", "photons", "home")})
                    print("%s, S3/S0 = %+g, %s dB, %g partners: %.4f +- %.4f (estimate %.4f), lost %.3f" % (name, A, r["extinction_dB"], r["partners"], n.mean(), r["sem_window"], r["n"], r["lost_10ms"]), flush=True)
            errors = np.reshape(pool.map(OPT.estimate, [(name, best["y"], None, 0, sign * e, "default", 0.0) for e in ERRORS_MG for sign in (1, -1)], chunksize=1), (-1, 2)) if A in (0.0, -1.0) else np.zeros((0, 2))
            out[name] = dict(rows=rows, terms=narrow.terms(name, best["y"]), errors_mG=list(ERRORS_MG)[:len(errors)], errors=errors.max(axis=1).tolist())
    keep.unit(UNITS, "circle_end_%g" % A, [out], lambda: out)


def stretched():
    """the stretched pairs of both lines against the circular part of the lattice light, in a process for each part"""
    run_ = lambda stage, A, **more: subprocess.run([sys.executable, "-u", os.path.abspath(__file__), stage], cwd=HERE, env=dict(os.environ, RUN_CIRCULAR="%g" % A, **more), check=True)
    for turn, order in enumerate(OUTWARD):
        for A in order:
            run_("circle_part", A, RUN_TURN=str(turn))
    for A in CIRCLES:
        run_("circle_end", A)
    O.save(RESULTS, "stretched.json", dict(edge=narrow.edge(), circular={"%g" % A: json.load(open(os.path.join(UNITS, "circle_end_%g.json" % A), encoding="utf-8"))["value"] for A in CIRCLES}))


SENSES = (-0.4, 0.4)                                               # both senses of the same circular part


def sense_part():
    """the moving clouds of the stretched pair of the D1 line with one laser in the lattice light of this process, in the light searched for it"""
    A, out = config.LATTICE_CIRCULAR, {}
    with Pool(WORKERS) as pool:
        for name in ("D1 stretched, EOM",):
            q = _settings(name, A)
            got = pool.starmap(OPT.cloud, [(UNITS, "circle_%s_%g_None_0_cloud_0_%d" % (tag(name), A, j), name, q["y"], j, None, 0, 0.0, COUNT, None, "chapter 39", "default", 0.0, None, 0.0) for j in range(MANY(name))], chunksize=1)
            n = np.array([c["n_window"] for c in got])
            out[name] = dict(y=q["y"], n=q["n"], n_window=float(n.mean()), sem_window=float(n.std(ddof=1) / np.sqrt(len(n))), **{k_: float(np.mean([c[k_] for c in got])) for k_ in ("lost_10ms", "P0", "photons", "home")})
            print("%s, S3/S0 = %+g: %.4f +- %.4f (estimate %.4f), lost %.3f" % (name, A, n.mean(), out[name]["sem_window"], q["n"], out[name]["lost_10ms"]), flush=True)
    keep.unit(UNITS, "sense_%g" % A, [out], lambda: out)


def sense():
    for A in SENSES:
        subprocess.run([sys.executable, "-u", os.path.abspath(__file__), "sense_part"], cwd=HERE, env=dict(os.environ, RUN_CIRCULAR="%g" % A), check=True)
    O.save(RESULTS, "sense.json", {"%g" % A: json.load(open(os.path.join(UNITS, "sense_%g.json" % A), encoding="utf-8"))["value"] for A in SENSES})


def waves_part():
    """the stretched pair of the D1 line with one laser in the lattice light of this process, with the whole motion of every atom as a wave function and on classical orbits"""
    from core import waves_and_orbits as WO
    name = "D1 stretched, EOM"
    with Pool(WORKERS) as pool:
        out = WO.compare(pool, os.path.join(UNITS, "waves_%g" % config.LATTICE_CIRCULAR), {name: (name, _settings(name, config.LATTICE_CIRCULAR)["y"], None)})
    O.save(RESULTS, "waves.json", dict(circular=config.LATTICE_CIRCULAR, times_us=list(WO.TIMES_US), configurations=out))


def waves():
    subprocess.run([sys.executable, "-u", os.path.abspath(__file__), "waves_part"], cwd=HERE, env=dict(os.environ, RUN_CIRCULAR="-1"), check=True)


FIELDS_G = (50.0, 40.0, 30.0, 20.0, 15.0, 10.0, 5.0)               # of the stage fields, against the fiber as in the settings of chapter 14


def fields_part():
    """the stretched pair of the D1 line with one laser in circular lattice light, with the field held and every other setting searched from the field before"""
    name, rows = "D1 stretched, EOM", []
    with Pool(WORKERS) as pool:
        y = first = _settings(name, config.LATTICE_CIRCULAR)["y"]
        for G in FIELDS_G:
            more = [y, first] + [y[:2] + [y[2] + d, y[3] + d] + y[4:] for d in (-60.0, 60.0)]
            q = keep.unit(UNITS, "field_%g" % G, [more], lambda: _search_one(name, None, -G, pool, more))
            y = q["x"]
            rows.append(dict(B_G=G, y=y, n=q["n"]))
            print("%g G: %.5f" % (G, q["n"]), np.round(y, 2).tolist(), flush=True)
    O.save(RESULTS, "fields.json", dict(rows=rows))


def fields():
    subprocess.run([sys.executable, "-u", os.path.abspath(__file__), "fields_part"], cwd=HERE, env=dict(os.environ, RUN_CIRCULAR="-1"), check=True)


HELD, HELD_UM = "D1 stretched, AOMs", (0.0, 2.0, 4.0, 6.0, 8.0, 10.0, 12.0)        # of the stage second: the configuration, whose field lies along the fiber, and the distances from the axis


def _held(r_um):
    """<n> after 10 ms of an atom of the pair held at a distance from the axis, from the model and from core.product_states, whose vector light shift comes from the two D lines alone. The probe follows the pair on the axis"""
    from dataclasses import replace
    from core import cloud, manifold as MF, product_states as PS
    p, x = OPT.point(HELD, _settings(HELD, config.LATTICE_CIRCULAR)["y"])
    p.every_path = True
    s, site, N, along = p.settings(x), cloud.Site(p, r_um), 6, np.array([0.0, 0.0, 1.0])
    M = p.model_at(s.B_G)
    tones, probe, control = s.tones(M)
    here = [replace(t, rabi0_MHz=np.sqrt(site.p) * t.rabi0_MHz) for t in tones]
    L = site.model(s).build(here, probe, control, N, eta=site.eta, nodes=4, secular=False)
    one = float(MF.occupation(L, L.evolve_quick(site.model(s).start(L, 8.0, state=(1, 1)), 1e4, order=12, tol=1e-9)))
    w, v = PS.ground(s.B_G * along, p.U_MHz)
    e, light = dict(zip(PS.names(v, along), w)), [list(t) for t in PS.tones(here)]
    apart = (e[2, 1] - e[1, 1]) - (M.S.frequency((1, 1), (2, 2), 0.0) - M.S.frequency((2, 1), (2, 2), 0.0))
    light[probe][0] += apart
    G, levels, vg, n = PS.generator("D1", s.B_G * along, p.U_MHz * site.p, [tuple(t) for t in light], probe, control, N)
    return dict(r_um=r_um, model=one, second=float(PS.cool(G, levels, n, PS.names(vg, along), (1, 1), 8.0, 1e4)["n"]), apart_kHz=float(1e3 * apart))


LP02_SHARES = (0.0, 0.003, 0.01)                                   # of the power of every beam in the second guided mode (chapter 19)
LP02_ATOMS, LP02_LATTICE = 4400, -1.0                                # of the cloud in this light, over ten pairs of phases of the two modes, and the circular part of its lattice light


def _in_two_modes(job):
    """the estimate for the settings y with the share in LP02 of the lattice and of the cooling light"""
    from core import modes as M
    name, y, lattice, cooling = job
    return M.estimate_in(*OPT.point(name, y), [(M.Two(lattice, a), M.Two(cooling, b), None) for a, b in M.phases(5)])


def modes_part():
    """the estimate of the stretched pairs of the D1 line with a share of every beam in the LP02 mode, at the settings of one mode, and with the largest share in the lattice alone and in the cooling light alone. The depth of the
    lattice, its vector shift and the light shift of the cooling light then change along the fiber. In circular light a cloud of the pair with one laser follows for the largest share in this mode. That without this light is in stretched.json"""
    from core import ensemble as EN, modes as M
    A = config.LATTICE_CIRCULAR
    with Pool(WORKERS) as pool:
        names = STRETCHED[:2]
        jobs = [(name, _settings(name, A)["y"], *each) for name in names for each in [(s, s) for s in LP02_SHARES] + [(LP02_SHARES[-1], 0.0), (0.0, LP02_SHARES[-1])]]
        n = keep.unit(UNITS, "modes_%g" % A, [jobs], lambda: pool.map(_in_two_modes, jobs, chunksize=1))
        print("S3/S0 = %+g:" % A, {(j[0], *j[2:]): round(v, 5) for j, v in zip(jobs, n)}, flush=True)
        if A != LP02_LATTICE:
            return
        y, share = _settings(names[0], A)["y"], LP02_SHARES[-1]
        cloud = keep.unit(UNITS, "modes_cloud", [names[0], y, share, LP02_ATOMS], lambda: (lambda s: {k_: float(s[k_]) for k_ in ("n_window", "sem_window", "lost_10ms")})(
            M.evaluate([(*OPT.point(names[0], y), share, share)], LP02_ATOMS, "chapter 39, two modes", pool, EN.FAST_TENSOR, 10, OPT.home(names[0]))[0]))
        print("S3/S0 = %+g, the cloud of %s with %g percent: %.4f +- %.4f, lost %.3f" % (A, names[0], 100 * share, *cloud.values()), flush=True)


def two_modes():
    for A in (0.0, -1.0):
        subprocess.run([sys.executable, "-u", os.path.abspath(__file__), "modes_part"], cwd=HERE, env=dict(os.environ, RUN_CIRCULAR="%g" % A), check=True)
    of = lambda part: json.load(open(os.path.join(UNITS, part + ".json"), encoding="utf-8"))["value"]
    read, count = {"%g" % A: np.reshape(of("modes_%g" % A), (2, -1)) for A in (0.0, -1.0)}, len(LP02_SHARES)
    O.save(RESULTS, "two_modes.json", dict(shares=LP02_SHARES, names=STRETCHED[:2], n={A: v[:, :count].tolist() for A, v in read.items()}, lattice_alone={A: v[:, count].tolist() for A, v in read.items()}, cooling_alone={A: v[:, count + 1].tolist() for A, v in read.items()},
                                            cloud=dict(circular=LP02_LATTICE, share=LP02_SHARES[-1], atoms=LP02_ATOMS, **of("modes_cloud"))))


def second_part():
    with Pool(min(WORKERS, len(HELD_UM))) as pool:
        rows = keep.unit(UNITS, "second_%g" % config.LATTICE_CIRCULAR, [_settings(HELD, config.LATTICE_CIRCULAR)["y"], HELD_UM], lambda: pool.map(_held, HELD_UM, chunksize=1))
    for r in rows:
        print("S3/S0 = %+g, held at %g um: model %.5f, second program %.5f" % (config.LATTICE_CIRCULAR, r["r_um"], r["model"], r["second"]), flush=True)


def second():
    for A in (0.0, -1.0):
        subprocess.run([sys.executable, "-u", os.path.abspath(__file__), "second_part"], cwd=HERE, env=dict(os.environ, RUN_CIRCULAR="%g" % A), check=True)
    O.save(RESULTS, "second.json", {"%g" % A: json.load(open(os.path.join(UNITS, "second_%g.json" % A), encoding="utf-8"))["value"] for A in (0.0, -1.0)})


# the magnetic field without and with a shield -----------------------------------------------------------------------------------------------------------------------
# measured fields: their change in time (mG rms, and the jumps in one laboratory) and their gradient (mG/cm). J. Li et al., arXiv:2209.08479 (2023): 0.15 below 5 Hz and 0.51 from 10 to 100 Hz, with jumps of about 10,
# and within 0.5 with feedback; A. Smith et al., J. Phys. B 44, 205002 (2011): 0.05 on each axis with the periodic part cancelled; A. Farolfi et al., Rev. Sci. Instrum. 90, 115114 (2019): 0.0026 in a shield;
# M. Xin et al., Phys. Rev. Lett. 122, 163901 (2019): 11 mG over 5 mm in a hollow-core fiber; B. I. Robertson et al., Phys. Rev. A 96, 053622 (2017): 15 +- 2 mG/cm; E. Wodey et al., Rev. Sci. Instrum. 91, 035117
# (2020): below 2.5 nT/m in a shield
TIME_MG = {"found": (0.5, 10.0), "held": (0.05, 0.5), "shield": (0.0026, 0.05)}
GRADIENT = {"found": (15.0, 22.0), "shield": 2.5e-4}
CLOUD_MM, LENGTHS_MM = 1.1, (1.1, 3.0, 10.0)                       # the rms length of the atoms captured from the molasses (chapter 23), and those of the clouds whose memory Fig. 39.6b compares


def _free_space_gradient():
    """the gradients (mG/cm) that the lifetimes of the light in the lattice of Y. O. Dudin et al. stand for: 1 / tau = 1 / T + 2 pi mu' B' l, with the loss of the atoms in T = 1 s and l = 0.84 mm, for each of the three
    transitions with its slope mu' at its field"""
    f = FREE_SPACE
    slope = {name: 1e3 * abs(ST.field_slope(PAIRS[name], G)) for name, (G, _) in f["fields_G"].items()}          # Hz/G
    return [1e3 * (1e3 / f["fall_ms"][name] - 1.0) / (2 * np.pi * slope[name]) / 0.084 for name in slope]


def _kept_time(cases, spread_mG, field="lower field, "):
    """the time (ms) up to which 90 percent of a pulse come back against the rms spread of the field along the cloud, on the smooth curve through the computed ones"""
    from core import curves
    q = sorted((float(n[len(field + "gradient "):].split()[0]), 1e-3 * r["useful_us"]) for n, r in cases.items() if n.startswith(field + "gradient "))
    x, y = np.array([p for p in q if p[0]]).T
    cx, cy = curves.fit(x, y, np.full(len(y), 0.02) * y, "falling", True, True)[:2]
    s = np.maximum(spread_mG, 1e-9)
    return np.where(s > cx[-1], cy[-1] * cx[-1] / s, np.exp(np.interp(np.log(s), np.log(cx), np.log(cy))))          # a large spread leaves a time as its inverse


def _helmholtz_mG(radius_cm, rms_cm, B_G):
    """the rms spread (mG) of the field B_G of a pair of Helmholtz coils of this radius along a normal cloud at its center"""
    z = np.linspace(-6, 6, 4001) * rms_cm
    b = sum((radius_cm ** 2 + (z + side * radius_cm / 2) ** 2) ** -1.5 for side in (1, -1))
    w = np.exp(-0.5 * (z / rms_cm) ** 2)
    b, w = b / b[len(b) // 2] - 1, w / w.sum()
    return 1e3 * B_G * float(np.sqrt(w @ (b - w @ b) ** 2))


def _field_errors():
    """{scheme: (errors of the field in mG, <n> of the moving clouds there)} for the worse sign: the cloud in the right field times the rise of the estimate (chapters 14 and 36)"""
    there = lambda chapter, f: O.load(os.path.join(os.path.dirname(HERE), chapter, "results"), f)
    rise, own, out = there("14_polarization", "errors.json"), there("14_polarization", "equal.json")["rows"], {}
    for name in ("D2 clock, EOM", "D2 stretched, EOM"):
        n = next(r["n_window"] for r in own if r["name"] == name and r["extinction_dB"] is None)
        out[name] = (np.array(rise["errors_mG"]), n * np.array(rise["configurations"][name]["rise"]))
    pulses, clouds = there("36_raman_cooling", "tolerance.json"), there("37_best_scheme", "map.json")
    for name in ("end", "m = 0"):
        n = next(r["n_window"] for r in clouds[name] if (r["start"], r["extinction_dB"], r["scatter_mG"]) == ("default", None, 0.0))
        out[name] = (np.array(pulses["errors_mG"][1:]), n * np.array(pulses["along"][name][1:]) / pulses["along"][name][0])
    return out


def shield():
    """what the cooling and the memory ask of the field, beside the fields measured in laboratories"""
    cases, B0 = O.load(RESULTS, "storage.json")["cases"], O.load(RESULTS, "shifts.json")["zero_G"]
    g, free, schemes = np.geomspace(0.02, 60, 200), _free_space_gradient(), {}
    for name, (e, n) in _field_errors().items():
        top = np.maximum.accumulate(n)
        schemes[name] = dict(errors_mG=e.tolist(), n=n.tolist(), twice_mG=float(np.exp(np.interp(np.log(2 * n[0]), np.log(top), np.log(e)))) if top[-1] > 2 * n[0] else float(e[-1]))
    at = lambda gradient, L: float(_kept_time(cases, 0.1 * L * gradient))
    out = dict(time_mG=TIME_MG, gradient={**GRADIENT, "free space": free}, schemes=schemes, gradients=g.tolist(), times_ms={"%g" % L: _kept_time(cases, 0.1 * L * g).tolist() for L in LENGTHS_MM}, fiber_ms=at(GRADIENT["found"][1], CLOUD_MM), free_space_ms=at(np.mean(free), CLOUD_MM),
               long_ms=at(1.0, 10.0), coils_mG={"%g" % R: _helmholtz_mG(R, 1.0, B0) for R in (10.0, 20.0)})
    print("gradients in free space", np.round(free, 2).tolist(), "mG/cm, time in the fiber %.0f ms, at the mean of these %.0f ms, in 10 mm at 1 mG/cm %.0f ms" % (out["fiber_ms"], out["free_space_ms"], out["long_ms"]), "errors that double <n>", {n: round(q["twice_mG"]) for n, q in schemes.items()},
          "coils", out["coils_mG"], flush=True)
    O.save(RESULTS, "shield.json", out)


def headline():
    q = next(r for r in O.load(RESULTS, "clouds.json")["rows"] if r["light"] == "EOM" and r["circular"] == 1 and r["extinction_dB"] is None and r["field"] == "clock")
    O.save(RESULTS, "headline.json", dict(n_10ms=q["n_window"], sem=q["sem_window"], P0_10ms=q["P0"], start="default", what="D2 line, second tone on the EOM, circular lattice light"))


STAGES = dict(shifts=shifts, storage=storage, echo=echo, published=published, search=search, clouds=clouds, causes=causes, deep=deep, stretched=stretched, sense=sense, waves=waves, fields=fields, second=second, two_modes=two_modes, shield=shield, headline=headline)
PARTS = dict(modes_part=modes_part, fields_part=fields_part, second_part=second_part, circle_part=circle_part, circle_end=circle_end, sense_part=sense_part, waves_part=waves_part, causes_part=causes_part, deep_part=deep_part, search_part=search_part, cloud_part=cloud_part, experiment=experiment)

if __name__ == "__main__":
    if sys.argv[1:] in (["-h"], ["--help"]):
        sys.exit(print(__doc__))
    os.makedirs(UNITS, exist_ok=True)
    for name in " ".join(sys.argv[1:]).split() or list(STAGES):
        (PARTS.get(name) or STAGES[name])()
