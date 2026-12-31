"""The computations of chapter 42. Each stage writes a file in results/, which plots.py and checks.py read:

    python run.py mains      results/mains.json     the stretched pair in a field that oscillates at 50 Hz: at every phase, with the best phase of a trigger, with the light set to the mean field of this phase and with
                                                    most of the oscillation cancelled by a coil
    python run.py beat       results/beat.json      both pairs with a relative phase of the probe and the control that diffuses, as between beams without a common path or from two lasers
    python run.py common     results/common.json    the phase noise that a laser of a given linewidth leaves between two beams, against the difference of their paths
    python run.py tolerances    results/tolerances.json   for each kind of noise the amplitude at which <n> of each scheme rises by half, from this chapter and from the chapters before
    python run.py headline   results/headline.json  the stretched pair in the field of the mains with a trigger, for the figure of the chapters

Every part is stored in units/ and read back by a run that was stopped. RUN_WORKERS sets the number of processes (default 8)."""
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
from core import clouds as CL, constants as C, free as F, keep, level_rates as LR, optimize as O, ramps as R, trap          # noqa: E402

RESULTS, UNITS = os.path.join(HERE, "results"), os.path.join(HERE, "units")
OTHERS = os.path.dirname(HERE)
WORKERS = int(os.environ.get("RUN_WORKERS", "8"))


def folder(number):
    return os.path.join(OTHERS, next(f for f in sorted(os.listdir(OTHERS)) if f.startswith("%d_" % number)), "results")


def free_light(kind):
    """the scheme and the settings of a pair of the D2 line in free tones (chapter 32)"""
    scheme, case = {"clock": (F.clock(2), "D2 clock 2"), "stretched": (F.stretched(), "D2 stretched")}[kind]
    return scheme, O.load(folder(32), "clouds.json")["87"][case][0]["x"]


# the mains ------------------------------------------------------------------------------------------------------------------------------------------------
AMPLITUDES_mG, PHASES_DEG, REST = (3.0, 10.0, 20.0, 30.0, 50.0, 100.0), tuple(float(v) for v in np.arange(0.0, 360.0, 22.5)), 0.1          # of the 50 Hz, its phases at the start of the cooling, and what a coil that cancels it leaves
OFFSETS_mG = (-1.0, -0.8, -0.6, -0.4, -0.2, 0.2, 0.4, 0.6, 0.8, 1.0)                                         # the fields, in amplitudes, to which the light is set for the best phase


MAINS_EDGES_MS = tuple(float(t) for t in np.concatenate([[0.0, 0.2, 0.5, 0.9], np.arange(1.5, 10.01, 0.5)]))          # the intervals in which the field of the mains is constant


def _mains(job):
    """<n> of the stretched pair with an amplitude (mG) and a phase (degrees) of the mains, and with the light set to a field offset (mG) above that of the settings"""
    scheme, x = free_light("stretched")
    A, phase, offset = job
    ramp = R.Ramp(None, field_mG=lambda t: A * np.sin(0.1 * np.pi * t + np.deg2rad(phase)) - offset, edges_ms=MAINS_EDGES_MS)
    return min(float(R.mean(F.problem(scheme, "D2"), np.array(x), ramp, **F.COARSE)), 5.0)


def mains():
    with Pool(WORKERS) as pool:
        jobs = [(A * f, p, 0.0) for f in (1.0, REST) for A in AMPLITUDES_mG for p in PHASES_DEG] + [(0.0, 0, 0.0)]
        v = keep.unit(UNITS, "mains", [jobs, free_light("stretched")[1], MAINS_EDGES_MS], lambda: pool.map(_mains, jobs, chunksize=1))
        n = np.reshape(v[:-1], (2, len(AMPLITUDES_mG), len(PHASES_DEG)))
        best = [PHASES_DEG[int(np.argmin(row))] for row in n[0]]
        more = [(A, p, f * A) for A, p in zip(AMPLITUDES_mG, best) for f in OFFSETS_mG]
        w = np.reshape(keep.unit(UNITS, "mains_set", [more, MAINS_EDGES_MS], lambda: pool.map(_mains, more, chunksize=1)), (len(AMPLITUDES_mG), -1))
    out = dict(amplitudes_mG=AMPLITUDES_mG, phases_deg=PHASES_DEG, steady=v[-1], n=n[0].tolist(), cancelled=n[1].tolist(), rest=REST, best_deg=best, offsets=OFFSETS_mG, set=w.tolist())
    for i, A in enumerate(AMPLITUDES_mG):
        print("%g mG: mean over the phases %.4f, worst %.4f, best %.4f at %d degrees, with the light set to it %.4f, cancelled to a tenth %.4f" % (A, n[0, i].mean(), n[0, i].max(), n[0, i].min(), best[i], min(w[i].min(), n[0, i].min()), n[1, i].mean()), flush=True)
    O.save(RESULTS, "mains.json", out)


# the relative phase of the beams --------------------------------------------------------------------------------------------------------------------------
BEATS_kHz = (0.0, 0.1, 0.3, 1.0, 2.0, 3.0, 5.0, 7.0, 10.0, 20.0)


def _beat(job):
    kind, width = job
    scheme, x = free_light(kind)
    p = F.FreeProblem(scheme, "D2")
    p.beat_kHz = width
    return min(float(LR.Estimate(p, np.array(x), **F.COARSE).mean()), 5.0)


def beat():
    jobs = [(k, w) for k in ("clock", "stretched") for w in BEATS_kHz]
    with Pool(WORKERS) as pool:
        n = np.reshape(keep.unit(UNITS, "beat", [jobs], lambda: pool.map(_beat, jobs, chunksize=1)), (2, -1))
    O.save(RESULTS, "beat.json", dict(widths_kHz=BEATS_kHz, clock=n[0].tolist(), stretched=n[1].tolist()))
    print(dict(clock=np.round(n[0], 5).tolist(), stretched=np.round(n[1], 5).tolist()), flush=True)


# what a common laser leaves -------------------------------------------------------------------------------------------------------------------------------
WIDTHS_kHz, PATHS_M = (1.0, 10.0, 100.0), (0.01, 0.03, 0.1, 0.3, 1.0, 3.0, 10.0)


def common():
    """the noise of the difference of the phases of two beams from one laser of the Lorentzian linewidth w, whose paths differ by d: S(f) = (w / pi f^2) 4 sin^2(pi f d / c) in rad^2/Hz (one-sided), and L = S / 2 in dBc/Hz"""
    out = {}
    for name, f in (("lattice", 1e3 * trap.axial_frequency_kHz()), ("bright state", 0.33e6)):
        out[name] = dict(f_Hz=f, L={"%g" % w: [float(10 * np.log10(0.5 * 1e3 * w / (np.pi * f ** 2) * 4 * np.sin(np.pi * f * d / C.C) ** 2)) for d in PATHS_M] for w in WIDTHS_kHz})
        print(name, {w: np.round(v, 1).tolist() for w, v in out[name]["L"].items()}, flush=True)
    O.save(RESULTS, "common.json", dict(widths_kHz=WIDTHS_kHz, paths_m=PATHS_M, **out))


# what each scheme tolerates --------------------------------------------------------------------------------------------------------------------------------------
FOUR, RISE = ("D2 clock 2", "D2 stretched", "end", "m = 0"), 1.5          # the schemes of chapter 37, and the rise of <n> that sets a tolerance


def reaches(size, n, base):
    """the smallest size of an error at which n passes RISE times base, between the points in the logarithm of n, or None when it stays below"""
    size, n = np.array(size, float), np.array(n, float) / base
    order = np.argsort(size)
    size, n = size[order], n[order]
    k = np.nonzero(n > RISE)[0]
    if not len(k):
        return None
    i = k[0]
    if i == 0:
        return float(size[0])
    return float(np.interp(np.log(RISE), np.log([max(n[i - 1], 1.0), n[i]]), [size[i - 1], size[i]]))


def tolerances():
    servo, noise = O.load(folder(38), "servo.json"), O.load(folder(37), "noise.json")
    out = {}
    for name, parameter, unit in (("field", "field", 1.0), ("laser frequency", "laser", 1.0), ("two-photon frequency", "split", 1.0), ("power of every tone", "all", 100.0), ("control alone", "first", 100.0), ("repumper on F = 2 alone", "fourth", 100.0),
                             ("power of the lattice", "lattice", 100.0)):
        q = servo["parameters"][parameter]
        out[name] = {}
        for s in FOUR:
            both = [reaches([0.0] + [abs(x) for x in q["offset"] if x * sign > 0], [servo["exact"][s]] + [n for x, n in zip(q["offset"], q["n"][s]) if x * sign > 0], servo["exact"][s]) for sign in (1, -1)]
            found = [v for v in both if v is not None]
            out[name][s] = dict(at=unit * min(found) if found else None, largest=unit * max(abs(x) for x in q["offset"]))
    for name, kind in (("depth of the lattice, 600 kHz", "depth"), ("phase of the lattice, 300 kHz", "phase")):
        out[name] = {}
        for s in FOUR:
            q = noise[kind][s]
            dB, n = [v for v in q["noise_dB"] if v is not None], q["n"][1:]
            power = reaches([10 ** (v / 10) for v in dB], n, q["n"][0])
            out[name][s] = dict(at=float(10 * np.log10(power)) if power else None, largest=max(dB))
    b = O.load(RESULTS, "beat.json")
    out["beat of probe and control"] = {s: dict(at=reaches(b["widths_kHz"], b[k], b[k][0]), largest=max(b["widths_kHz"])) for s, k in (("D2 clock 2", "clock"), ("D2 stretched", "stretched"))}
    m = O.load(RESULTS, "mains.json")
    out["field at 50 Hz"] = {"D2 stretched": dict(at=reaches([0.0] + list(m["amplitudes_mG"]), [m["steady"]] + np.mean(m["n"], axis=1).tolist(), m["steady"]), largest=max(m["amplitudes_mG"]))}
    for name, q in out.items():
        print("%-32s" % name, {s: None if v["at"] is None else round(v["at"], 2) for s, v in q.items()}, flush=True)
    best = reaches([0.0] + list(m["amplitudes_mG"]), [m["steady"]] + np.min(m["n"], axis=1).tolist(), m["steady"])          # with a trigger at the best phase of the mains
    print("field at 50 Hz with a trigger: %.1f mG" % best, flush=True)
    O.save(RESULTS, "tolerances.json", dict(rise=RISE, rows=out, trigger_mG=best))


def headline():
    """the error of the laser frequency at which <n> of any scheme rises by half, for the map of the chapters"""
    least = min(q["at"] for q in O.load(RESULTS, "tolerances.json")["rows"]["laser frequency"].values() if q["at"] is not None)
    O.save(RESULTS, "headline.json", dict(n_window=least, label="laser within\n%.1f MHz" % least, start="default", what="the error of the laser frequency (MHz) at which <n> of the most sensitive scheme rises by half"))


STAGES = dict(mains=mains, beat=beat, common=common, tolerances=tolerances, headline=headline)

if __name__ == "__main__":
    if sys.argv[1:] in (["-h"], ["--help"]):
        sys.exit(print(__doc__))
    for name in sys.argv[1:] or list(STAGES):
        print(name, flush=True)
        STAGES[name]()
