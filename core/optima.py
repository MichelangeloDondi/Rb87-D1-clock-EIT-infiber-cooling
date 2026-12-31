"""The configurations that the study compares, each with every setting of its light and of its field free, in the lattice of this process.

A comparison holds only between configurations that were searched with the same freedom. point() gives the problem of core.ensemble for the settings y of a configuration, box() their bounds and steps, search() the lowest
estimate of core.level_rates from several starts, and cloud() the moving cloud at these settings. The returned fraction of the light of the EOM stays at its limit, or at the value that RETURNED_R names, and everything else
moves, the shift of the acousto-optic modulator included, whose drive stays in the range that RETURNED_AOM names. Both take the number of partners that an atom has in its site, whose collisions heat it.

    D2 clock, EOM         one laser, an EOM with two drives and an AOM in double pass, |1,-1> and |2,+1>
    D2 stretched, EOM     the same parts, |1,+1> and |2,+1> in a tilted field, with the weak line of the second drive
    D2 clock, AOMs        an AOM for each tone
    D2 stretched, AOMs
    D1 ...                the same on the D1 line, and "D1 clock, laser" with a pump laser on the D2 line in the place of the second drive

A laboratory holds the frequency and the power of its tones when the lattice changes. frozen() writes the tones of a configuration as numbers, and thawed() gives them back to the problem in another lattice."""
import os
from dataclasses import asdict, fields
from functools import lru_cache

import numpy as np

import config
from . import d1, ensemble as EN, free as F, keep, level_rates as LR, optimize as O, parameters as par, places, pumping as PU, stretched as ST, trap

NAMES = ("D2 clock, EOM", "D2 stretched, EOM", "D2 clock, AOMs", "D2 stretched, AOMs", "D1 clock, EOM", "D1 stretched, EOM", "D1 clock, laser", "D1 clock, AOMs", "D1 stretched, AOMs")
FREE = ("AOMs", "toned")                                            # the light whose tones are independent: "D1 clock, toned" and "D1 stretched, toned" have the tone that shifts the two sublevels as well (chapters 33 and 34)
HIGH_G, HIGH_FIELD = 25.0, [1.858, -1.027, -28.038, -21.491, -239.429, 25.0, -6.606, -0.237]          # a further minimum of "D2 clock, EOM", in a field of about 25 G (chapter 14, stage high_field). The searches from KNOWN stay below 10 G
MODE_PHASES = 3                                                     # of the two modes of every beam where a share of its light is in LP02: the pairs of phases over which the estimate averages (chapter 19)
FINE = dict(count=12, pairs=(1, 3, 8))                             # the radii and the pairs of levels of the estimate. Twice the radii change it by at most four percent
ANGLES, PHASES = ((0, 0), (90, 90)), (0.0, 180.0)                  # of the ellipse of impure light (degrees), whose mean is the value at an extinction ratio
WEAK = {"D2": ((1, -1), (0, 0)), "D1": ((1, -1), (1, 0))}          # the transition from which the detuning of the weak line of the second drive counts
PARTNERS, SHARED_LEVELS = (0.0, 1.4, 14.0), 24                     # of an atom in its site: one atom alone, and the mean number in clouds of 1e4 and of 1e5 atoms with the length of the molasses (chapter 23). A
                                                                   # collision gives several quanta, so that such clouds take more axial levels
RETURNED = "RETURNED_R"                                             # the variable of the environment that gives a process another returned fraction (chapter 16)
R = float(np.log10(float(os.environ.get(RETURNED, par.R_MAX))))
MODULATOR = "RETURNED_AOM"                                         # the variable that gives the drive of the AOM of the returned beam its range, in MHz: "85 135" for one of 110 MHz (chapter 24). The AOM is aligned for its drive,
                                                                   # so that R is the same over the range. Without it the drive is free
DRIVES_MHZ = tuple(float(v) for v in os.environ[MODULATOR].split()) if os.environ.get(MODULATOR) else ()
# starts: the settings of the chapters that searched a configuration last (17, 32, 38), in the lattice of the study
KNOWN = {"D2 clock, EOM": [[1.741, -1.088, 11.464, -14.563, -240.946, 3.082, -7.683, -0.128], [1.928, -1.138, -14.265, 87.288, -275.0, 4.219, -8.895, -0.073], [1.779, -1.066, 1.911, -10.386, -255.392, 2.782, -6.573, -0.264],
                           [1.936, -1.008, -9.749, 39.203, -262.720, 5.867, 17.213, 0.037], [1.876, -1.014, -11.447, 71.954, -261.028, 6.792, 18.636, -0.047],          # for light of 15 dB or less, with the pump above its transition
                           [2.007, -1.094, -20.727, 84.932, -265.295, 6.322, -14.645, 0.153],          # for a quarter or less of the light returned (chapter 16)
                           [1.719, -1.064, 24.612, 3.987, -198.247, 3.229, -4.0, -0.087]],
         "D2 stretched, EOM": [[1.556, -1.172, 37.814, -47.76, -400.0, -49.908, 9.345, 26.0, -0.4], [1.58, -1.07, 14.7, -6.1, -400.0, -50.0, 5.9, 26.0, -0.12], [1.629, -1.064, 20.065, 3.943, -400.0, -28.717, 10.539, -15.0, -0.398],
                               [1.729, -0.988, -1.635, 35.407, -267.135, -34.606, 0.481, -9.236, -0.394], [1.786, -1.025, -18.771, 58.858, -270.0, -36.243, 9.609, -7.434, -0.589]],          # the last two for little returned light (chapter 24)
         "D1 clock, EOM": [[1.575, -0.948, 81.5, 7.775, -956.234, 3.229, -5.0, 0.258], [1.70, -0.94, 60.0, 0.0, -962.0, 3.229, -5.0, 0.1]],
         "D1 stretched, EOM": [[1.732, -1.137, 31.10, -106.44, -400.0, -50.0, 11.52, -5.96, -0.498], [1.695, -0.919, 97.5, 4.143, -400.0, -47.0, 13.083, 0.0, -1.5]],
         "D1 clock, laser": [[1.837, -1.05, 5.75, -106.96, -1033.83, -24.31, -8.19, -0.05], [1.575, -0.948, 81.5, 7.775, -956.234, 3.229, -4.0, -0.024], [1.70, -0.94, 60.0, 0.0, -962.0, 3.229, -4.0, -0.1]],
         "D2 clock, AOMs": [[1.80, -1.09, 30.0, 13.0, 3.2, -5.2, -0.22, -43.0, 1.26], [1.80, -1.09, 30.0, 13.0, 23.0, -5.2, -0.22, -43.0, 1.26]],
         "D2 stretched, AOMs": [[1.70, -1.22, 43.0, 27.0, -30.6, -56.0, -0.64, -17.5, 0.52]],
         "D1 clock, AOMs": [[1.782, -0.86, 69.677, -15.339, 21.146, -4.793, 0.4, 14.326, 0.128]],
         "D1 stretched, AOMs": [[1.883, -0.904, 16.658, -39.655, 50.0, -8.283, 0.096, -8.198, -0.12]]}


def parts(name):
    """(line, pair, light) of a configuration"""
    head, light = name.split(", ")
    return tuple(head.split(" ")) + (light,)


def home(name):
    return (1, 1) if parts(name)[1] == "stretched" else (1, -1)


def others(name):
    """the settings y that chapters 17 and 32 found for the configuration in impure light, from other initial temperatures and in a field that scatters, as further starts of a search"""
    line, pair, light = parts(name)
    read = lambda chapter, file: O.load(os.path.join(places.folder(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), chapter), "results"), file)
    if light == "AOMs":
        return [r["x"] for r in read("32_free_tones", "clouds.json")["87"].get("%s %s" % (line, "clock 2" if pair == "clock" else "stretched"), [])]
    rows = read("17_stretched_pair", "own.json")["pairs"].get("%s %s" % (line, pair), []) if light == "EOM" else []
    return [r["y"] if pair == "clock" else r["y"][:4] + [-400.0] + r["y"][4:] for r in rows]


def scheme(name):
    """the independent tones: four of them, for the stretched pair of the D2 line the weak line that the light of an EOM has as well, and with "toned" the tone that shifts the two sublevels"""
    own = F.clock(2) if parts(name)[1] != "stretched" else F.emptied(F.stretched()) if name == "D2 stretched, AOMs" else F.stretched()
    return F.shifted(own) if parts(name)[2] == "toned" else own


NO_LINE = [0.0, -3.0]                                              # the detuning (MHz) and log10 of the Rabi frequency (MHz) of a weak line that does nothing
SOME_LINES = ([39.0, -0.4], [39.0, -0.65], [0.0, -1.0], [-15.0, -0.4])          # further ones, since a descent from a line without power finds no slope


def with_lines(name, points):
    """the settings of a configuration, and where it has a weak line each of them with every one of SOME_LINES"""
    return [list(y) for y in points] + ([list(y[:9]) + line for y in points for line in SOME_LINES] if name == "D2 stretched, AOMs" else [])


def whole(name, y):
    """the settings y of a configuration, with the weak line off where a search with four tones found them"""
    y = [float(v) for v in y]
    return y + NO_LINE if name == "D2 stretched, AOMs" and len(y) == 9 else y


def point(name, y, dB=None, phase=0, error_mG=0.0):
    """(problem, coordinates) of the configuration at the settings y, in light of an extinction ratio (dB, None for pure light) at one of two phases of its ellipse, with an error of the field"""
    line, pair, light = parts(name)
    y = whole(name, y)
    if light in FREE:
        return F.problem(scheme(name), line, dB, PHASES[phase] if dB is not None else 0.0, error_mG), np.array(y)
    more = dict(field_error_G=1e-3 * error_mG, extinction_dB=dB)
    if pair == "stretched":
        p = ST.StretchedProblem("along", line, phase_deg=PHASES[phase], pump=WEAK[line] + (y[7], float(10 ** y[8])), **more)
        return p, np.array(y[:5] + [R] + y[5:7])
    p = PU.PumpProblem(line, "eom", angles_deg=ANGLES[phase], **more) if light == "EOM" else PU.PumpProblem(line, "laser", pump_line="D2" if line == "D1" else "", angles_deg=ANGLES[phase], **more)
    p.scheme, p.coherent = scheme(name), True                      # every coherence on both lines
    return p, np.array(y[:5] + [R] + y[5:])


DRIVEN = ("F = 1 repumper", "dark-state pump", "weak line")          # the tones that the two drives of the EOM make for the atoms


def parameters(name, y, dB=None):
    """what a laboratory sets for the light of one EOM at the settings y: the carrier below the closed line F = 2 -> F' = 3 of the free atom (F' = 2 on the D1 line), the two drives of the EOM with their indices at the wavelength
    of the atoms, the drive of the AOM with the fraction that returns, and the field"""
    from .optics import beta_for
    p, x = point(name, y, dB)
    s, line = p.settings(x), parts(name)[0]
    tones = s.tones(p.model_at(s.B_G))[0]
    carrier = next(t for t in tones if t.name == "control")
    ahead = [t for t in tones if t.name in DRIVEN]                 # the upper first sidebands of the two drives in the forward beam
    top = {"D1": 2, "D2": 3}[line]
    closed = d1.Structure(1e-4, 0.0, 0.0, line, "full").frequency((2, 1), (top, 1), 0.0)
    drives = [(abs(t.f_MHz - carrier.f_MHz), beta_for(abs(t.rabi0_MHz / carrier.rabi0_MHz)), t.name) for t in ahead]
    return dict(carrier_MHz=float(carrier.f_MHz - closed), closed="F = 2 to F' = %d" % top, drives=drives, aom_MHz=-0.5 * float(y[4]), returned=10 ** R, field_G=float(s.B_G), tilt_deg=float(np.degrees(getattr(s, "tilt", 0.0))))


def modulators(name, y):
    """the two drives of the EOM and the AOM behind the settings y of a configuration in the light of one EOM: their frequencies (MHz), the shift of the returned light, the two indices and the returned power over the forward one"""
    p, x = point(name, y)
    s = p.settings(x)
    o = s.modulators(p.model_at(s.B_G))
    return dict(eom_MHz=float(o["eom_MHz"]), second_tone_MHz=float(o["second_tone_MHz"]), aom_MHz=float(s.aom_MHz), beta=float(o["beta"]), second_beta=float(o["second_beta"]), backward_power_ratio=float(s.R))


STUDY_KHZ = 301.3                                                  # the axial frequency in the lattice of the study, at 0.5 W


def box(name):
    """(names, lower, upper, steps) of the settings y"""
    line, pair, light = parts(name)
    wide = max(1.0, trap.axial_frequency_kHz() / STUDY_KHZ)         # the offsets follow the axial frequency, so that a deeper lattice takes wider ranges of them
    if light in FREE:
        p = F.problem(scheme(name), line)
        lower, upper = list(p.lower), list(p.upper)
        lower[2:4], upper[2:4], upper[8] = [-500.0 * wide, wide * lower[3]], [wide * v for v in upper[2:4]], 1.8
        if name == "D2 stretched, AOMs":
            lower[9:], upper[9:] = [-250.0, NO_LINE[1]], [250.0, 1.0]
        return list(p.names), lower, upper, list(p.steps)
    near = (-800.0, -60.0) if line == "D2" or pair == "stretched" else (-1500.0, -500.0)          # of the shift by the AOM in double pass
    if DRIVES_MHZ:
        near = (-2 * DRIVES_MHZ[1], -2 * DRIVES_MHZ[0])
    common = [("log10 Delta/2pi (MHz)", 1.0, 2.6 if line == "D2" else 3.0, 0.06), ("log10 of the ratio of the Rabi frequencies", -2.0, 0.0, 0.08), ("epsilon/2pi (kHz)", -500.0 * wide, 900.0 * wide, 20.0),
              ("delta_eff/2pi (kHz)", -300.0 * wide, 300.0 * wide, 6.0 if pair == "clock" else 12.0), ("f_A (MHz)", near[0], near[1], 15.0)]
    if pair == "stretched":
        rows = common + [("field (G)", -50.0, 50.0, 1.0), ("angle of the field (degrees)", 0.0, 30.0, 1.5), ("detuning of the weak line (MHz)", -200.0, 200.0, 5.0), ("log10 rabi0 of the weak line (MHz)", -2.5, 1.0, 0.15)]
    else:
        rows = common + [("B (G)", -50.0, 50.0, 0.2), ("detuning of the pump (MHz)", -60.0, 60.0, 5.0), ("log10 rabi0 of the pump (MHz)", -2.0, 0.7, 0.2)]
    return tuple(list(c) for c in zip(*rows))


def moved(name, y, grow):
    """the settings y as a first guess in a lattice with grow times the axial frequency: the offsets follow this frequency, and the detuning its square root"""
    _, lower, upper, _ = box(name)
    y = np.array(whole(name, y), float)
    y[0] += 0.5 * np.log10(grow)
    y[2:4] *= grow
    return np.clip(y, lower, upper).tolist()


@lru_cache(maxsize=None)
def struck(partners):
    """the collisions of a cold atom with its partners: their number in each us, and the shares of the axial levels after one (chapter 37)"""
    there = os.path.join(places.folder(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "37_best_scheme"), "results")
    return 1e-3 * partners * O.load(there, "collisions.json")["amplitude"][0], tuple(O.load(there, "removal.json")["collision"])


def _fast(p, x, start, count, pairs):
    """the fast estimate for a problem at its coordinates. The start "rest" stands for an atom at rest on the axis with the axial temperature of the study"""
    if start == "rest":
        return min(float(LR.Estimate(p, x, "default", pairs=pairs, rest_um=0.0).mean()), 5.0)
    return min(float(LR.Estimate(p, x, start, count=count, pairs=pairs).mean()), 5.0)


@np.errstate(invalid="ignore")                                     # light that cannot meet the cooling condition has no Rabi frequency: the square root and the estimate are nan
def estimate(job):
    """the fast estimate for the job (name, y, extinction ratio, phase, error of the field in mG, start, partners in the site, share of every beam in LP02), or nan where the model refuses the settings"""
    name, y, dB, phase, error_mG, start, partners, share = tuple(job) + (0.0,) * (8 - len(job))
    try:
        p, x = point(name, y, dB, phase)
        if hasattr(p, "accepts") and not p.accepts(x):             # judged in the right field, since an error of some milligauss moves the two-photon resonances of the other tones by far less than their distances
            return np.nan
        if error_mG:
            p, x = point(name, y, dB, phase, error_mG)
        if partners:
            p.struck = struck(partners)
        if share:
            from .modes import estimate as of_two_modes
            return min(of_two_modes(p, x, share, MODE_PHASES, start, FINE["pairs"]), 5.0)
        return _fast(p, x, start, **FINE)
    except (ValueError, np.linalg.LinAlgError):
        return np.nan


def mean_estimates(name, points, pool, dB=None, start="default", partners=0.0, share=0.0):
    """the estimates of several settings, each the mean over the phases of the ellipse"""
    phases = (0,) if dB is None else (0, 1)
    v = pool.map(estimate, [(name, [float(q) for q in y], dB, f, 0.0, start, partners, share) for y in points for f in phases], chunksize=1)
    return np.reshape(v, (len(points), len(phases))).mean(axis=1)


def search(name, starts, pool, dB=None, start="default", rounds=20, best=2, known=False, report=None, partners=0.0, apart=0.0, share=0.0):
    """the lowest estimate that core.search.descent finds from the best of the starts: dict(y, n, starts, evaluations). known says that the first start is the end of an earlier search, which stays when no
    other start lies below it. The starts from which it descends differ from each other by more than apart steps in one setting or more"""
    from .search import descent
    _, lower, upper, steps = box(name)
    starts = [np.clip(np.array(whole(name, s), float), lower, upper).tolist() for s in starts]
    v = mean_estimates(name, starts, pool, dB, start, partners, share)
    order, found, count = [int(i) for i in np.argsort(np.where(np.isfinite(v), v, np.inf)) if np.isfinite(v[i])], None, len(starts)
    if not order:
        raise ValueError("the model refuses every start of " + name)
    if known and order[0] == 0:
        return dict(y=starts[0], n=float(v[0]), starts=[None if not np.isfinite(q) else float(q) for q in v], evaluations=count)
    chosen = []
    for i in order:
        if len(chosen) < best and all(np.max(np.abs(np.subtract(starts[i], starts[j])) / steps) > apart for j in chosen):
            chosen.append(i)
    for i in chosen:
        y, value, record = descent(lambda points: np.log(mean_estimates(name, points, pool, dB, start, partners, share)), starts[i], lower, upper, steps, rounds=rounds, report=report)
        count += record["evaluations"]
        if found is None or value < found[1]:
            found = (y.tolist(), float(value))
    return dict(y=found[0], n=float(np.exp(found[1])), starts=[None if not np.isfinite(q) else float(q) for q in v], evaluations=count)


FIELDS_G = (-50.0, -42.0, -35.0, -28.0, -20.0, -10.0, 10.0, 25.0, 40.0, 50.0)
OTHER_PUMPS = {"D2 clock, EOM": {5: (2.2, 3.2, 4.2, 5.0, 5.9, 7.0, 9.0, 13.0), 6: (-50.0, -35.0, -25.0, -16.0, -9.0, -3.0, 3.0, 9.0, 18.0, 27.0, 40.0, 55.0), 7: (-0.4, -0.05, 0.3)},
               "D2 stretched, EOM": {5: FIELDS_G, 6: (0.0, 6.0, 11.0, 17.0), 7: (-120.0, -60.0, -30.0, -12.0, 0.0, 12.0, 26.0, 39.0, 60.0, 110.0), 8: (-0.65, -0.3)},
               "D2 clock, AOMs": {4: (2.2, 3.2, 5.0, 10.0, 16.0, 23.0, 30.0, 42.0), 5: (-60.0, -30.0, -14.0, -5.0, 3.0, 12.0, 25.0, 50.0), 6: (-0.3, 0.1), 7: (-90.0, -45.0, -15.0, 0.0, 15.0, 45.0, 90.0), 8: (0.6, 1.2)},
               "D2 stretched, AOMs": {4: FIELDS_G, 5: (-60.0, -30.0, -12.0, 0.0, 12.0, 30.0), 6: (-0.7, -0.2), 7: (-90.0, -45.0, -17.0, 0.0, 17.0, 45.0), 8: (0.5, 1.1)},
               "D1 clock, EOM": {4: (-1500.0, -1230.0, -960.0, -800.0, -640.0), 5: (3.4, 8.0, 15.0, 25.0, 35.0), 6: (-25.0, -8.0, 0.0, 8.0, 18.0, 35.0), 7: (0.05, 0.4)},
               "D1 stretched, EOM": {5: FIELDS_G, 6: (0.0, 6.0, 11.0, 17.0), 7: (-120.0, -60.0, -30.0, -12.0, -5.0, 0.0, 12.0, 26.0, 60.0, 110.0), 8: (-0.5, -0.05)}}
# of other_minima: for the settings of box(name) with these numbers, the values of a grid. They are the field and the light that empties the other sublevels, whose resonances part the minima


@np.errstate(invalid="ignore")
def _first_look(job):
    """a coarser estimate than estimate() for the job (name, y, extinction ratio, start, partners in the site), at one phase of the ellipse"""
    name, y, dB, start, partners = job
    try:
        p, x = point(name, y, dB, 0)
        if hasattr(p, "accepts") and not p.accepts(x):
            return np.nan
        if partners:
            p.struck = struck(partners)
        return _fast(p, x, start, count=8, pairs=(1, 4))
    except (ValueError, np.linalg.LinAlgError):
        return np.nan


def other_minima(name, y0, pool, dB=None, how="random", searches=None, start="default", partners=0.0):
    """further searches far from the settings y0 of an earlier one: dict(known, looked, found) with the estimate at y0, the number of settings tried first and the ends (y, n) of the searches. With how = "random" 1024 settings are
    tried, spread evenly over the whole box. With how = "pumps" the settings of OTHER_PUMPS take every value of their grid while the others stay. The best of them get the full estimate, and the searches, six or
    four, start from the lowest of these that lie apart"""
    from concurrent.futures import ThreadPoolExecutor
    from itertools import product
    from scipy.stats import qmc
    from .search import descent
    _, lower, upper, steps = box(name)
    lower, upper, steps = (np.array(v, float) for v in (lower, upper, steps))
    y0 = np.clip(np.array(whole(name, y0), float), lower, upper)
    searches, rounds = searches or {"random": 6, "pumps": 4}[how], {"random": 30, "pumps": 16}[how]
    logs = lambda points: np.log(mean_estimates(name, points, pool, dB, start, partners))
    if how == "random":
        points, apart, starts = list(qmc.scale(qmc.Sobol(len(y0), seed=5).random(1024), lower, np.where(upper > lower, upper, lower + 1e-9))), (lambda a, b: np.max(np.abs(a - b) / steps) > 6), []
    else:
        places = sorted(OTHER_PUMPS[name])
        apart, starts, points = lambda a, b: np.max(np.abs(a - b)[places] / steps[places]) > 3.5, [y0], []
        for values in product(*(OTHER_PUMPS[name][i] for i in places)):
            y = y0.copy()
            y[places] = values
            points.append(y)
    points = [np.clip(y, lower, upper) for y in points]
    v = np.array(pool.map(_first_look, [(name, y.tolist(), dB, start, partners) for y in points], chunksize=1))
    best = [points[i] for i in np.argsort(np.where(np.isfinite(v), v, 99.0))[:80]]
    w, first = logs(best), len(starts)
    for i in np.argsort(np.where(np.isfinite(w), w, 99.0)):
        if len(starts) < first + searches and all(apart(best[i], s) for s in starts):
            starts.append(best[i])
    with ThreadPoolExecutor(searches) as side_by_side:             # the searches share the processes of the pool
        found = list(side_by_side.map(lambda s: descent(logs, s, lower, upper, steps, rounds=rounds)[:2], starts[first:]))
    return dict(known=float(np.exp(logs([y0])[0])), looked=int(np.isfinite(v).sum()), found=[dict(y=y.tolist(), n=float(np.exp(f))) for y, f in found])


def levels(start="default"):
    """the axial levels of a cloud in the lattice of this process, which hold all but one percent of the start"""
    kT = config.STARTS[start][1] * 0.0208366 / (1e-3 * trap.axial_frequency_kHz())
    return int(np.clip(np.ceil(4.6 * kT) + 1, 16, 24))


def cloud(units, key, name, y, k, dB=None, phase=0, error_mG=0.0, count=1100, tones=None, label="equal freedom", start="default", photons=0.0, numerics=None, partners=0.0):
    """the moving cloud of count atoms, number k, at the settings y, or with the frozen tones of another lattice (thawed), kept in the folder units. photons scales the rate of the photons of the lattice, and numerics changes the
    radii and the time step of core.ensemble.FAST_TENSOR. partners is the mean number of atoms that share the site, with which the atom collides (core.collisions)"""
    from .collisions import Partners
    from .lattices import Serial
    kept = max(levels(start), SHARED_LEVELS) if partners else levels(start)

    def compute():
        p, x = point(name, y, dB, phase, error_mG)
        if error_mG:
            p.secular = False                                      # as in estimate()
        if tones is not None:
            thawed(p, tones)
        if photons:
            p.lattice_photons = float(photons)
        if partners:
            p.partners = Partners(partners, config.STARTS[start][0])
        s = EN.evaluate(p, [x], count, label + " %d" % k, Serial(), state=home(name), start=start, numerics=dict(EN.FAST_TENSOR, batch=10 * count, levels=kept, **(numerics or {})))[0]
        return dict({n: float(s[n]) for n in ("n_window", "sem_window", "n_10ms", "lost_10ms", "P0", "photons")}, home=float(s["ground"]["%d,%+d" % home(name)]["pop"]), n_t=[float(v) for v in s["n_t"]], times_us=[float(v) for v in s["times_us"]])
    return keep.unit(units, key, [name, [float(q) for q in y], dB, phase, error_mG, count, k, tones, start, photons, levels(start), config.TRAP_WAVELENGTH_NM, config.TRAP_POWER_W, config.MODE_RADIUS_UM] + ([numerics] if numerics else []) + ([partners, kept] if partners else []), compute)


@lru_cache(maxsize=None)
def starts(start, kept):
    """the positions and the velocities of the orbits of the thermal cloud, and the probability of each orbit (rows) with each axial level below kept at the start"""
    from . import orbits as OB, trajectories as TR
    rows = TR.atoms(start)[1]
    w, P = np.array([r[1] for r in rows]), OB.start_levels(start, kept).reshape(len(rows), kept)
    return np.array([r[2] for r in rows], float), np.array([r[3] for r in rows], float), (w / w.sum())[:, None] * P / P.sum(axis=1, keepdims=True)


def between(start, kept, low, high, count, k):
    """(count atoms, number k, of the thermal cloud that start in the axial levels from low to below high, where the sites keep the levels below kept, and the share of the cloud that starts there)"""
    from .lowering import Atoms
    pos, vel, P = starts(start, kept)
    q, wide = P[:, low:high], high - low
    i = np.random.default_rng((301, low, k)).choice(q.size, size=count, p=q.ravel() / q.sum())
    return Atoms(pos[i // wide], vel[i // wide], low + i % wide), float(q.sum())


WHOLE = ((0, 12, 4), (12, 16, 2), (16, 24, 2))                      # of a cloud with every axial level: the groups of starting levels, with the clouds of 1,100 atoms for each. The sites keep the last level


def of_groups(groups):
    """(<n> from 7 to 10 ms of a cloud with every axial level, its standard error, the atoms lost) from the clouds of drawn() for each group of WHOLE"""
    kept, quanta, error = 0.0, 0.0, 0.0
    for c in groups:
        a, n = c[0]["share"] * float(np.mean([g["trapped"] for g in c])), float(np.average([g["n"] for g in c], weights=[g["trapped"] for g in c]))
        kept, quanta, error = kept + a, quanta + a * n, error + (a * float(np.sqrt(np.sum([g["sem"] ** 2 for g in c]))) / len(c)) ** 2
    return quanta / kept, error ** 0.5 / kept, 1 - kept


def drawn(units, key, name, y, k, low, high, kept, dB=None, phase=0, count=1100, start="default", scheme=None):
    """the moving atoms of the cloud that start in the axial levels from low to below high, where the sites keep the levels below kept: their share of the cloud, the part of them that is trapped until 10 ms, their mean <n> from 7
    to 10 ms with its standard error, and their median distance from the axis at the start (between). scheme = (core.free.Scheme, line) gives independent tones that have no name here"""
    from .lattices import Serial

    def compute():
        atoms, share = between(start, kept, low, high, count, k)
        p, x = (F.problem(*scheme, dB, phase), np.array(y, float)) if scheme else point(name, y, dB, phase)
        _, r = EN.evaluate(p, [x], count, "by level %d %d" % (low, k), Serial(), state=p.scheme.probe if scheme or config.ISOTOPE == 85 else home(name), start=start, numerics=dict(EN.FAST_TENSOR, batch=10 * count, levels=kept), keep=True, atoms=atoms)[0]
        n = r["window"][np.isfinite(r["window"])]
        return dict(share=share, trapped=len(n) / count, n=float(n.mean()), sem=float(n.std(ddof=1) / np.sqrt(len(n))), radius_um=float(np.median(np.hypot(*atoms.pos.T))))
    return keep.unit(units, key, [name, [float(q) for q in y], dB, phase, k, low, high, kept, count, start, config.TRAP_POWER_W], compute)


def sample(pool, processes, name, y, dB=None, phase=0, error_mG=0.0, count=440, start="default", partners=0.0, nodes=28, state=None, share=0.0):
    """the moving cloud of count atoms at the settings y, dealt among the processes of a pool: the summary of core.ensemble.evaluate, with the 28 radii of chapter 24 in place of 40, since each process computes the light at
    every radius. The atoms start in the ground sublevel state, by default in that of the configuration. With a share of every beam in LP02 each process takes another pair of phases of the two modes, four of them at least"""
    from .collisions import Partners
    p, x = point(name, y, dB, phase, error_mG)
    if error_mG:
        p.secular = False                                          # as in estimate()
    if partners:
        p.partners = Partners(partners, config.STARTS[start][0])
    kept = max(levels(start), SHARED_LEVELS) if partners else levels(start)
    if share:
        from . import modes
        batches = max(processes, 4)
        return modes.evaluate([(p, x, share, share)], -(-count // batches) * batches, "equal freedom 0", pool, dict(EN.FAST_TENSOR, nodes=nodes, levels=kept), batches, state or home(name), start)[0]
    return EN.evaluate(p, [x], count, "equal freedom 0", pool, state=state or home(name), start=start, numerics=dict(EN.FAST_TENSOR, nodes=nodes, batch=-(-count // processes), levels=kept))[0]


def frozen(name, y, dB=None, phase=0):
    """the tones of the configuration in the lattice of this process, as numbers: their frequencies from the free atom, their powers and polarizations, and the further numbers of its settings, the field among them"""
    p, x = point(name, y, dB, phase)
    s = p.settings(x)
    tones = [{k: v for k, v in asdict(t).items() if k != "spared" or v} for t in s.tones(p.model_at(s.B_G))[0]]
    for t in tones:
        for k, v in t.items():
            if isinstance(v, complex):
                t[k] = ["complex", v.real, v.imag]
    numbers = {f.name: getattr(s, f.name) for f in fields(s) if isinstance(getattr(s, f.name), (int, float, np.floating))}
    return dict(tones=tones, tilted=hasattr(s, "tilt"), numbers={k: float(v) for k, v in numbers.items()})


def thawed(p, data):
    """gives the problem p the tones of frozen(), whatever the lattice of this process shifts"""
    back = lambda v: complex(v[1], v[2]) if isinstance(v, (list, tuple)) and len(v) == 3 and v[0] == "complex" else v
    fixed, n = tuple(d1.Tone(**{k: back(v) for k, v in t.items()}) for t in data["tones"]), data["numbers"]
    s = d1.FixedTones(*[n[k] for k in ("Delta_MHz", "placement", "ratio", "delta_eff_kHz", "aom_MHz", "R", "B_G")], fixed)
    if data["tilted"]:
        s = ST.TiltedTones(**{f.name: getattr(s, f.name) for f in fields(s)}, tilt=n["tilt"])
    p.settings = lambda x: s
    p.altered = [float(v) for t in fixed for v in (t.f_MHz, t.rabi0_MHz)]
    return p


def frozen_estimate(job):
    """the estimate for the job (name, y, frozen tones), with the tones held in the lattice of this process"""
    name, y, tones = job
    try:
        p, x = point(name, y)
        saved = p.settings
        try:
            return min(float(LR.Estimate(thawed(p, tones), x, **FINE).mean()), 5.0)
        finally:
            p.settings = saved
    except (ValueError, np.linalg.LinAlgError):
        return np.nan
