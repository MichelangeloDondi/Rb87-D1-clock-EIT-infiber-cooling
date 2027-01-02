"""The computations of chapter 24. Each stage writes a file in results/, which plots.py and checks.py read:

    python run.py parameters         results/parameters.json     the design to build now and the stretched pair, both in the light of one EOM (chapter 14), with one parameter of the laboratory moved at a time (core.bench): the estimate over the
                                                       range of each parameter, and two clouds for each
    python run.py optimized     results/optimized.json the configurations of the D2 line over draws of the properties of the apparatus that are not measured, with every setting of the light and the field searched for each apparatus: both pairs of 87Rb
                                                       in the light of one laser and in that of AOMs alone, and 85Rb in the light of AOMs
    python run.py crossed       results/optimized.json the settings of every apparatus tested against those that the stage optimized found for the others, with two further searches from the best of them
    python run.py shielded      results/shielded.json  the stretched pairs in the same apparatus with a field that repeats from run to run, and crossed_shielded and crossed_single the same test for them and for the cases of the stage single
    python run.py single        results/single.json    the same configurations with one property of the apparatus changed at a time
    python run.py finer         results/single.json    further clouds for the cases that the first pages show from here, for their errors: three, or as many as AGAIN_CLOUDS says
    python run.py finer_optimized results/optimized.json the same for the stage optimized
    python run.py finer_shielded results/shielded.json and for the stage shielded
    python run.py drives        results/drives.json    both pairs in the light of one EOM against the drive of the AOM of the returned beam, with every other setting optimized for it
    python run.py now           results/now.json       the stretched pair with the AOM driven at 135 MHz, as for the clock pair, in more atoms, with the course of the cooling in time, and the clock pair with an error of the field
    python run.py pulses        results/pulses.json    the Raman pulses of chapters 36 and 41 in the same draws and with the same properties changed one at a time, each with every setting optimized
    python run.py crossed_pulses results/pulses.json   every case of the stage pulses against the settings of all others, with a further search where one of them is better
    python run.py finer_pulses  results/pulses.json    three further clouds for the cases that change one condition, or all of them, and with finer_pulses:sets for the 32 apparatus
    python run.py elsewhere_pulses results/elsewhere_pulses.json five configurations of the pulses in three cases, searched from settings anywhere in their range
    python run.py shared        results/shared.json    the configurations and the pulses in clouds of further sizes, whose atoms share their sites, and with every condition of the stage single changed at once for one atom in a
                                                       site and for 1e5 atoms
    python run.py first         results/first.json     the clock pair in the light of one EOM near 4 G for other returned fractions in impure light, with every setting searched for each, and under a changed condition in the settings
                                                       of the ideal ones
    python run.py unchanged     results/unchanged.json the light of the ideal conditions in the draws of the stage optimized: with every tone as the laboratory set it, and with the tones set again on the lines and on the axial frequency of
                                                       each apparatus
    python run.py law           results/law.json      Eq. (24.3): <n> against the properties of the apparatus, from the stages optimized and single, with the part of each property in the spread
    python run.py fields        results/fields.json    the share of the light in LP02 at which the clock pair with one EOM reaches the same <n> near 4 G and at 25 G, against the extinction ratio, from the fits of Eq. (24.3) in both fields
    python run.py fresh         results/fresh.json     both pairs in 16 apparatus that had no part in the choice of the form of Eq. (24.3) or in its fit, and a fit to them and all the other cases together
    python run.py phases        results/phases.json    the estimate of both pairs for every pair of phases between the two guided modes in the lattice and in the cooling light, and its mean over a cloud for every launch of the two
    python run.py launches      results/launches.json  the clock pair with one EOM in the same apparatus and light when the returned light has a phase of its own between the two guided modes: the average over all launches of the two cooling beams
    python run.py headline      results/headline.json  the median of these draws for the design to build now, for the first page

The clouds are in the model with every coherence. Every cloud is stored in units/ and read back by a run that was stopped. RUN_WORKERS sets the number of processes (default 10).
The lattice and the start are parameters of config.py, so that each apparatus has a process of its own, which sets them before core loads."""
import json
import os
import pickle
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from dataclasses import replace
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
import config                                                      # noqa: E402

DRAW = json.loads(os.environ.get("APPARATUS_DRAW", "null"))        # the apparatus of this process
if DRAW and "isotope" in DRAW:
    config.ISOTOPE = int(DRAW["isotope"])
if DRAW:
    config.TRAP_POWER_W, config.MODE_RADIUS_UM = DRAW["power_W"], DRAW["radius_um"]
    config.STARTS = dict(config.STARTS, default=(DRAW["T_uK"], 0.17 * DRAW["T_uK"]))
import numpy as np                                                 # noqa: E402
from scipy.interpolate import PchipInterpolator                    # noqa: E402
from scipy.stats import norm, qmc                                  # noqa: E402
from core import bench as BE, clouds as CL, d1, ensemble as EN, keep, level_rates as LR, modes as M, optimize as O, pumping as PU, stretched as ST          # noqa: E402
from core.collisions import Partners                               # noqa: E402

RESULTS, UNITS = os.path.join(HERE, "results"), os.path.join(HERE, "units")
WORKERS = int(os.environ.get("RUN_WORKERS", "10"))
CAMPAIGN = "chapter 24"
CLOUDS = CL.OPTIMIZED                                              # the design to build now and the stretched pair, with the settings of chapter 14
COUNT = 1100
# the errors of the parameters in the units of core.bench: the range of the estimate on either side, and the errors of the two clouds
MOVES = {"laser frequency": (8.0, (-4.0, 4.0)), "laser power": (24.0, (-12.0, 12.0)), "first drive, frequency": (30.0, (-15.0, 15.0)), "first drive, power": (45.0, (-30.0, 30.0)),
         "second drive, frequency": (9.0, (-6.0, 6.0)), "second drive, power": (75.0, (-50.0, 50.0))}
RETURNED = (24.0, (-10.0, -5.0, 5.0, 10.0))                                   # percent, of the power of the returned beam alone
FIELD_MG = {CLOUDS[0]: (1200.0, (-1000.0, 1000.0)), CLOUDS[1]: (24.0, (-12.0, 12.0))}
LOWEST = {(CLOUDS[1], "second drive, frequency"): -2.0}            # below it the probe and the weak line of the stretched pair come within 3 MHz of the two-photon resonance of |2,+2> and |2,-2>, which the model leaves out
POINTS, CURVE = 25, dict(count=24, pairs=(1, 3, 8))               # of each curve, with the design in the middle, and the radii and the pairs of levels of the estimate


class _Serial:
    """the map of a pool in this process"""

    def map(self, f, jobs, chunksize=1):
        return [f(j) for j in jobs]


def cloud(name, errors, part, count=COUNT):
    """a cloud with these errors of the parameters, in this process, with the mean n of each atom between 7 and 10 ms for the paired differences"""
    x = CL.design(name)

    def compute():
        s, r = EN.evaluate(BE.bench(name, errors), [x], count, CAMPAIGN, _Serial(), state=CL.home(name), numerics=dict(CL.numerics(name), batch=count), keep=True)[0]
        return dict(CL.short(s, name), window=[round(float(v), 6) if np.isfinite(v) else None for v in r["window"]])
    return keep.unit(UNITS, part, [x.tolist(), sorted(errors.items()), count], compute)


def _parameter(job):
    name, parameter, error, part = job
    q = cloud(name, {parameter: error} if parameter else {}, part)
    print(name, parameter, "%+g: %.4f +- %.4f" % (error, q["n_window"], q["sem_window"]), flush=True)
    return q


def _estimate(job):
    name, parameter, error = job
    try:
        return min(float(LR.Estimate(BE.bench(name, {parameter: error} if parameter else {}), CL.design(name), "default", **CURVE).mean()), 3.0)
    except (ValueError, np.linalg.LinAlgError):
        return 3.0


def set_again(name, change):
    """the estimate with the returned power changed by so many percent and the tones set again on the two resonances, which the coordinates of the design hold"""
    x = np.array(CL.design(name), float)
    x[5] += np.log10(1 + change / 100)
    return float(LR.Estimate(CL.problem(name), x, "default", **CURVE).mean())


def parameters(names=CLOUDS):
    names = [n.replace("_", " ") for n in names]
    ranges = {n: {k: (max(-wide, LOWEST.get((n, k), -wide)), wide, tuple(max(e, LOWEST.get((n, k), e)) for e in at)) for k, (wide, at) in {**MOVES, "field along the fiber": FIELD_MG[n], "returned power": RETURNED}.items()} for n in names}
    below = lambda low, high: int(round((POINTS - 1) * -low / (high - low)))
    grid = {n: {k: [float(e) for e in np.append(np.linspace(low, 0.0, below(low, high) + 1)[:-1], np.linspace(0.0, high, POINTS - below(low, high)))] for k, (low, high, _) in q.items()} for n, q in ranges.items()}
    fine = [(n, "", 0.0) for n in names] + [(n, k, e) for n in names for k in ranges[n] for e in grid[n][k]]
    jobs = [(n, "", 0.0, "parameter_%s_none" % n.replace(" ", "_")) for n in names] + [(n, k, e, "parameter_%s_%d_%g" % (n.replace(" ", "_"), i, e)) for n in names for i, (k, (_, _, at)) in enumerate(ranges[n].items()) for e in at]
    with Pool(WORKERS) as pool:
        near = dict(zip(fine, keep.unit(UNITS, "parameter_estimates", [fine, [CL.design(n).tolist() for n in names], sorted(CURVE.items())], lambda: pool.map(_estimate, fine, chunksize=1))))
        done = pool.map(_parameter, jobs, chunksize=1)
    out, window = {}, lambda q: dict(window=np.array([np.nan if v is None else v for v in q["window"]]))
    for name in names:
        cld = EN.cloud(COUNT, CAMPAIGN, CL.numerics(name)["levels"], "default")
        base = next(q for q, j in zip(done, jobs) if j[0] == name and not j[1])
        plain = lambda q: {k: v for k, v in q.items() if k != "window"}
        rows = {k: dict(errors=grid[name][k], estimate=[near[name, k, e] for e in grid[name][k]], clouds=[]) for k in ranges[name]}
        for q, (n, parameter, error, _) in zip(done, jobs):
            if n == name and parameter:
                change = EN.paired(cld, window(q), window(base), base["times_us"], window=True)
                rows[parameter]["clouds"].append(dict(plain(q), error=error, change=float(change[0]), change_sem=float(change[1])))
        rows["returned power"]["set_again"] = [set_again(name, e) for e in ranges[name]["returned power"][2]]
        out[name] = dict(base=plain(base), estimate=near[name, "", 0.0], parameters=rows)
    O.save(RESULTS, "parameters.json", dict(count=COUNT, clouds=out))


# the properties of the apparatus that are not measured: their ranges, uniform unless a mean and a standard deviation are named ------------------
OWN_DRAWS, SCATTER_OWN_MG = 32, 10.0                               # the apparatus, and the scatter of the field from run to run, alike for every pair
ATOMS, NUMERICS = 440, dict(nodes=28, levels=16, step_us=2.0)
SEARCHED, PAIRS = 4, 8                                             # pairs of phases of the two guided modes (core.modes.phases), in the estimate of the search and in the clouds, whose pairs the estimate at the end of the search takes as well
RANGES = dict(R=(0.08, 0.5), dB=(10.0, 35.0), share=(0.0, 0.03), partners=(0.0, 5.0))


def draws(count=OWN_DRAWS, seed=24):
    """the properties of each of count apparatus, from a scrambled Sobol sequence: the returned fraction R (uniform in its logarithm), the extinction ratio of both beams and the angles of their ellipses, the share of LP02 in every
    beam, the power of the lattice, the radius of the mode, the radial temperature of the start and the partners in a site. Every setting of the light is optimized for each, so that the last two properties, a constant error of the
    field and the power of the cooling light at the atoms, change nothing. They stay in the sequence, which fixes the others"""
    k = RANGES
    u = qmc.Sobol(11, seed=seed).random(2 ** int(np.ceil(np.log2(OWN_DRAWS))))[:count]
    z = norm.ppf(np.clip(u, 1e-6, 1 - 1e-6))
    return [dict(R=float(k["R"][0] * (k["R"][1] / k["R"][0]) ** q[0]), dB=float(k["dB"][0] + (k["dB"][1] - k["dB"][0]) * q[1]), angles=[float(180 * q[2]), float(180 * q[3])], share=float(k["share"][1] * q[4]),
                 power_W=float(0.5 * (1 + 0.08 * g[5])), radius_um=float(18.2 + 1.6 * q[6]), T_uK=float(100 + 100 * q[7]), field_mG=float(SCATTER_OWN_MG * g[8]), partners=float(k["partners"][1] * q[9]),
                 light=float(1 + 0.1 * g[10])) for q, g in zip(u, z)]


OWN = ("87 D2 clock, EOM", "87 D2 stretched, EOM", "87 D2 clock, AOMs", "87 D2 stretched, AOMs", "85 D2 stretched, AOMs", "87 D1 clock, EOM", "87 D1 stretched, EOM", "87 D1 clock, toned", "87 D1 stretched, toned", "85 D1 stretched, toned", "87 D2 clock, EOM, AOM for 110 MHz", "87 D2 stretched, EOM, AOM for 110 MHz", "87 D2 clock, EOM, 25 G")
# an isotope and a configuration of core.optima. The light of AOMs has no returned beam, so that R does not enter it. The third part of a name is the AOM of the returned beam, whose drive stays in its range, or the field, which stays at this value. Without it both are free
SCATTERED = ((-1.0, 0.5), (1.0, 0.5))                              # Gauss and Hermite, in units of the scatter
MORE_ATOMS = 0.7217 / 0.2783                                       # of 85Rb than of 87Rb from the same vapor
BELOW_NEXT = {"87": 200.0, "85": 95.0}                             # MHz, the largest detuning of the control, below the next excited hyperfine level (chapter 32)


GAIN = float(os.environ.get("SEARCH_GAIN", 5e-3))                  # a search ends when a round lowers the estimate by a smaller part than this. The apparatus with the AOM for 110 MHz took 0.02


def held(name):
    """what the third part of a name of OWN holds: the field in gauss, or the range of the drive (MHz) of the AOM of the returned beam. The AOM is aligned for its drive, so that the returned fraction is the same over the whole range"""
    from core.aom import CLASSES
    last = name.split(", ")[2:]
    return {} if not last else dict(held_G=float(last[0].split()[0])) if last[0].endswith(" G") else dict(aom_range_MHz=list(CLASSES[last[0].split()[2]]))


def own_problem(name, y, q, error_mG=0.0):
    """(problem, coordinates) of a configuration of core.optima at its settings y, in the apparatus q and with an error of the field"""
    from core import free as F, optima as OP
    line, pair, light = OP.parts(name)
    more, y = dict(field_error_G=1e-3 * error_mG, extinction_dB=q["dB"]), OP.whole(name, y)
    if light in OP.FREE:
        return F.FreeProblem(OP.scheme(name), line, phase_deg=2 * q["angles"][0], **more), np.array(y)
    R = float(np.log10(q["R"]))
    if pair == "stretched":
        return ST.StretchedProblem("along", line, phase_deg=2 * q["angles"][0], pump=OP.WEAK[line] + (y[7], float(10 ** y[8])), **more), np.array(y[:5] + [R] + y[5:7])
    p = PU.PumpProblem(line, "eom", angles_deg=tuple(q["angles"]), **more)
    p.scheme, p.coherent = OP.scheme(name), True
    return p, np.array(y[:5] + [R] + y[5:])


def optimized_case():
    """one configuration in one apparatus, in a process of its own: a descent of the estimate over every setting from the best of the settings that other chapters found, and the cloud at its end"""
    from core import collisions as CO, level_rates as LR, optima as OP
    from core.search import descent
    q, name = DRAW, DRAW["cloud"]
    q["starts"] = [OP.whole(name, y) for y in q["starts"]]
    d1.SECULAR_MIN_MHZ = 3.0
    _, lower, upper, steps = OP.box(name)
    lower, upper, steps = np.array(lower, float), np.array(upper, float), np.array(steps, float)
    if name.startswith("D2") and name.endswith("AOMs"):
        upper[0] = np.log10(BELOW_NEXT[q["isotope"]])
    if q.get("aom_MHz"):
        lower[4] = upper[4] = -2 * q["aom_MHz"]
    if q.get("aom_range_MHz"):
        lower[4], upper[4] = (-2 * f for f in reversed(q["aom_range_MHz"]))
    if q.get("held_G"):
        lower[5] = upper[5] = q["held_G"]
    scatter = q["scatter_mG"]
    nodes = SCATTERED if scatter and OP.parts(name)[1] == "stretched" else ((0.0, 1.0),)          # the clock pair does not feel this field
    turns = q.get("ellipses", [q["angles"]])                       # the angles of the ellipse of both beams, or two of them whose mean stands for any
    parts = [(dict(q, angles=turn), node * scatter, share / len(turns)) for turn in turns for node, share in nodes]
    hit = (1e-3 * q["partners"] * CO.met(atoms=M.sample(M.Two(), 4000, 24, (37,))[:2]), tuple(CO.quanta(q["T_uK"]))) if q["partners"] else None

    # with eight radii the search finds settings whose rates peak on them, and the cloud ends three times hotter. The clock pair at 25 G takes the pairs of phases of the clouds in the search as well: with 2.4 to 2.9 percent in LP02 the
    # mean over four pairs lies 9 to 16 percent below that over all phases there, and that over eight 1 to 6 percent
    def value(y, pairs=PAIRS if q.get("held_G") else SEARCHED, count=12, levels=(1, 3, 8)):
        try:
            p, x = own_problem(name, y, q)
            if hasattr(p, "accepts") and not p.accepts(x):
                return np.nan
            total = 0.0
            for one, error, share in parts:
                p, x = own_problem(name, y, one, error)
                p.struck, found = hit, []
                for a, b in M.phases(pairs) if q["share"] else ((0.0, 0.0),):
                    lattice, cooling = M.Two(q["share"], a), M.Two(q["share"], b)
                    with M.guided(lattice, cooling):
                        way, kept = M.paths(lattice, "default", count)
                        found.append((kept, LR.Estimate(p, x, "default", pairs=levels, paths=way).mean()))
                w, n = np.array(found).T
                total += share * float(w @ n / w.sum())
            return min(total, 5.0)
        except (ValueError, np.linalg.LinAlgError):
            return np.nan
    label, clouds = CAMPAIGN + (" again %d" % q["again"] if q.get("again") else ""), []
    if q.get("again"):                                             # further atoms at settings found before (stage finer)
        y = np.array(q["y"], float)
    else:
        v = [value(np.clip(y, lower, upper)) for y in q["starts"]]
        if not q["rounds"]:                                        # the estimate at given settings
            print(json.dumps(dict(values=[float(n) for n in v], finer=[] if q.get("quick") else [float(value(np.clip(y, lower, upper), PAIRS, 24)) for y in q["starts"]])))
            return
        order = [int(i) for i in np.argsort(np.where(np.isfinite(v), v, np.inf)) if np.isfinite(v[i])]
        best, ways = order[0], order[:1]
        if q.get("aom_range_MHz") and not q.get("known"):          # a second way down from a start apart from the first one, since this AOM moves every tone of the returned beam away from where the other chapters found them
            ways += [i for i in order if np.max(np.abs((np.array(q["starts"][i]) - q["starts"][best]) / steps)) > 2][:1]
        y, n, record = min((descent(lambda points: np.log([value(y) for y in points]), np.clip(q["starts"][i], lower, upper), lower, upper, steps, rounds=q["rounds"], tol=GAIN) for i in ways), key=lambda found: found[1])
        finer = value(y, PAIRS, 24)
        if q.get("cloudless"):                                     # the estimate alone, without the statistics of a cloud
            print(json.dumps(dict(y=y.tolist(), estimate=float(np.exp(n)), finer=finer, start=float(v[best]), adjusted=None if not np.isfinite(v[0]) else float(v[0]), evaluations=record["evaluations"])))
            return
    for one, error, share in parts:
        p, x = own_problem(name, y, one, error)
        p.secular = p.secular if not error else False
        p.partners = Partners(q["partners"], q["T_uK"]) if q["partners"] else None
        s = M.evaluate([(p, x, q["share"], q["share"])], ATOMS, label, _Serial(), dict(NUMERICS, levels=24 if q["partners"] else 16), PAIRS, OP.home(name) if q["isotope"] == "87" else p.scheme.probe, draw=q.get("again", 0))[0]
        clouds.append((share, s))
    mean, error = lambda k: float(sum(w * s[k] for w, s in clouds)), float(np.sqrt(sum((w * s["sem_window"]) ** 2 for w, s in clouds)))
    if q.get("again"):
        print(json.dumps(dict({k: mean(k) for k in ("n_window", "lost_10ms", "P0")}, sem_window=error)))
        return
    print(json.dumps(dict(y=y.tolist(), estimate=float(np.exp(n)), finer=finer, start=float(v[best]), adjusted=None if not np.isfinite(v[0]) else float(v[0]), evaluations=record["evaluations"], n_window=mean("n_window"),
                          sem_window=error, lost_10ms=mean("lost_10ms"), P0=mean("P0"))))


DESIGN_Y = [1.719, -1.064, 24.612, 3.987, -198.247, 3.229, -4.0, -0.087]          # the settings of chapter 13, with the AOM at 99 MHz


def own_starts(name, q):
    """the settings of other chapters from which the search of a configuration starts. The first ones are those for the extinction ratio nearest to that of the apparatus, whose tones follow its lines: light that is
    adjusted and not optimized"""
    there, isotope, case = lambda chapter, file: O.load(os.path.join(os.path.dirname(HERE), chapter, "results"), file), name[:2], name[3:]
    near = lambda rows: sorted(rows, key=lambda r: abs((r["extinction_dB"] or 40.0) - (q["dB"] or 40.0)))
    if isotope == "87":
        out = [r["y"] for r in near([r for r in there("14_polarization", "equal.json")["rows"] if r["name"] == case])] + [r["y"] for r in there("14_polarization", "occupied.json")["rows"] if r["name"] == case]
    else:
        out = []
    if case.endswith("toned"):                                     # with the tone that shifts the two sublevels: chapter 34 for the clock pair, chapter 33 for the stretched one
        rows = there("34_cooling_channels", "toned.json")["87"]["rows"] if "clock" in case else there("33_aom_light", "vapors.json")[isotope]["D1 stretched"]["rows"]
        return [r["x"] for r in near([r for r in rows if not r["partners"] and not r.get("scatter_mG")]) + [r for r in rows if r["partners"] or r.get("scatter_mG")]][:8]
    if case.endswith("AOMs"):
        pair, rows = case.split(",")[0].replace("clock", "clock 2"), []
        for file, found in (("alike_%s_%s.json" % (isotope, pair.replace(" ", "_")), lambda f: f["rows"]), ("alike.json", lambda f: f.get(isotope, {}).get(pair, {}).get("rows", []))):          # one pair alone, or all of them
            if not rows and os.path.exists(os.path.join(os.path.dirname(HERE), "33_aom_light", "results", file)):
                rows = found(there("33_aom_light", file))
        out += [r["x"][:9] for r in near([r for r in rows if not r["partners"]]) + [r for r in rows if r["partners"]]]
        from core.optima import with_lines
        return out[:6] + with_lines(case, out[:6])[6:] + out[6:]
    returned = [r for r in there("16_light_powers", "returned.json")["rows"] if r["name"] == case]
    return out + [r["y"] for r in sorted(returned, key=lambda r: abs(np.log(r["R"] / q["R"])))[:4]] + ([DESIGN_Y] if case == "D2 clock, EOM" else [])


def neighbors(name, k, q, key):
    """for a configuration whose AOM has a range: the settings followed to a drive in this range from the best one (stage drives), and those that the stage single finds with this AOM, from the nearest extinction ratio on"""
    rows = lambda file: O.load(RESULTS, file) if os.path.exists(os.path.join(RESULTS, file)) else {}
    if key == "shielded":                                          # the light of the same apparatus in the field that scatters
        path = os.path.join(UNITS, "optimized_%s_%s.json" % (tag_of(name), k))
        found = rows("optimized.json")["clouds"].get(name, {}).get(str(k)) or (json.load(open(path, encoding="utf-8"))["value"] if os.path.exists(path) else None)
        return [found["y"]] if found else []
    if key == "shared":                                            # the settings of the cases of the stage single
        return [r["y"] for r in rows("single.json")["clouds"][name].values()]
    if not held(name):
        return []
    if "held_G" in held(name):                                     # the settings of chapter 14 in this field, from the nearest returned fraction and extinction ratio on
        rows = O.load(os.path.join(os.path.dirname(HERE), "14_polarization", "results"), "high_field.json")["rows"]
        return [r["y"] for r in sorted(rows, key=lambda r: (abs(np.log(r["R"] / q["R"])), abs((r["extinction_dB"] or 40.0) - (q["dB"] or 40.0)))) if r["tag"] == "held"]
    low, high = held(name)["aom_range_MHz"]
    followed = sorted((r for r in rows("drives.json").get("rows", []) if r["pair"] == name.split()[2].rstrip(",") and low <= r["drive_MHz"] <= high), key=lambda r: r["estimate"])
    found = rows("single.json").get("clouds", {}).get(name, {})
    if key == "single":                                            # the settings of the other cases as well: with a quarter of the light returned a search from the first starts alone ended above that for 15 percent
        near = [found[c]["y"] for c in ([k] if k in found else []) + [c for c in found if c != k]]
    else:
        near = [r["y"] for r in sorted(found.values(), key=lambda r: abs((r["dB"] or 40.0) - (q["dB"] or 40.0)))[:4]]
    return [r["y"] for r in followed[:2]] + near


def taken_over(name, k, key):
    """the row of the same configuration with an AOM of any frequency in the same apparatus, where its drive lies in the range of the AOM: the best light of the wider box is the best one in this box as well"""
    path = os.path.join(RESULTS, key + ".json")
    if "aom_range_MHz" not in held(name) or not os.path.exists(path):
        return None
    low, high = held(name)["aom_range_MHz"]
    r = O.load(RESULTS, key + ".json")["clouds"].get(", ".join(name.split(", ")[:2]), {}).get(str(k))
    return r if r and low <= -0.5 * r["y"][4] <= high else None


def found_before(file, part, name, k):
    """the stored row of a configuration in the case k, as a list of one, or an empty list: the first start of its next search"""
    path = os.path.join(RESULTS, file)
    row = O.load(RESULTS, file).get(part, {}).get(name, {}).get(str(k)) if os.path.exists(path) else None
    return [row] if row else []


def _own(name, k, q, key):
    """one configuration (of OWN) in the apparatus q, in a process of its own and kept in units/"""
    if taken_over(name, k, key):
        return taken_over(name, k, key)
    case = ", ".join(name[3:].split(", ")[:2])
    q = dict(q, partners=q["partners"] * MORE_ATOMS) if name.startswith("85") else q
    first = [r["y"] for r in found_before(key + ".json", "clouds", name, k)]
    near = first + neighbors(name, k, q, key)
    q = dict(q, isotope=name[:2], cloud=case, starts=near + own_starts(name[:3] + case, q)[:3 if first or (key != "single" and len(near) > 2) else None], rounds=8, **({"known": True} if first or (key != "single" and len(near) > 2) else {}), **held(name), **({"weak_line": True} if case == "D2 stretched, AOMs" else {}))

    def compute():
        r = subprocess.run([sys.executable, os.path.abspath(__file__), "optimized_case"], stdout=subprocess.PIPE, text=True, cwd=HERE, env=dict(os.environ, APPARATUS_DRAW=json.dumps(q)))
        if r.returncode:
            raise RuntimeError("%s in the apparatus %s failed" % (name, k))
        return json.loads(r.stdout.strip().splitlines()[-1])
    r = keep.unit(UNITS, "%s_%s_%s" % (key, name.replace(" ", "_").replace(",", ""), k), [{n: v for n, v in q.items() if n != "starts"}, ATOMS, PAIRS], compute)          # the starts may grow with the results of other chapters
    print("%s, %s: %.4f, estimate %.4f, with the light adjusted alone %.4f" % (name, k, r["n_window"], r["estimate"], r["adjusted"] or np.nan), flush=True)
    return dict({n: v for n, v in q.items() if n not in ("starts", "rounds", "cloud", "isotope")}, **r)


def _owns(names, cases, key, file, **more):
    """the configurations in each of the cases {name: apparatus}, all side by side. FARM_PART = 0/3 computes every third one and writes no results"""
    names = [n for n in OWN if names is None or n.replace(" ", "_").replace(",", "") in (names if isinstance(names, str) else names[0]).split("+")]
    mine, parts = (int(v) for v in os.environ.get(keep.PART, "0/1").split("/"))
    jobs = [(n, k, q, key) for k, q in cases.items() for n in names]
    with ThreadPoolExecutor(int(os.environ.get("OWN_WORKERS", WORKERS))) as pool:
        got = list(pool.map(lambda job: _own(*job), jobs[mine::parts]))
    if parts > 1:
        return
    before = O.load(RESULTS, file)["clouds"] if os.path.exists(os.path.join(RESULTS, file)) else {}
    O.save(RESULTS, file, dict(atoms=ATOMS, clouds={**before, **{n: {str(k): r for (m, k, _, _), r in zip(jobs, got) if m == n} for n in names}}, **more))


def optimized(only=None):
    """the configurations of OWN over the first OWN_DRAWS apparatus, with light of 10 to 35 dB"""
    _owns(only, {k: dict(q, scatter_mG=SCATTER_OWN_MG) for k, q in enumerate(draws())}, "optimized", "optimized.json")


OTHER_MINIMUM = {"87 D2 stretched, EOM": (5, 8.0), "87 D2 stretched, AOMs": (5, 25.0)}          # the setting that tells the two minima of the stretched pair apart, and its least distance: the field (G) or the detuning of the pump (MHz)
SHIELDED = ("87 D2 stretched, EOM", "87 D2 stretched, AOMs", "85 D2 stretched, AOMs", "87 D1 stretched, EOM", "87 D1 stretched, toned", "85 D1 stretched, toned")          # the pairs that the scatter of the field moves
tag_of = lambda name: name.replace(" ", "_").replace(",", "")


def _apparatus(scatter_mG):
    return {k: dict(q, scatter_mG=scatter_mG) for k, q in enumerate(draws())}


def shielded(only=None):
    """the stretched pairs of OWN in the same apparatus with a field that repeats from run to run, as in a magnetic shield, with every setting searched again. The clock pairs keep their values, since they do not feel this field"""
    _owns(only or ("+".join(tag_of(n) for n in SHIELDED),), _apparatus(0.0), "shielded", "shielded.json")


OWN_STAYS = bool(int(os.environ.get("OWN_STAYS", "0")))            # of the stage crossed: no further descent from the own settings, which ended there before and gains at most 1 percent, and no cloud, which the stage finer follows


def _crossed(name, k, q, found, key):
    """the row of the apparatus k after a comparison of its settings with those of every other one: two searches start from the two best of them all that lie apart, the own ones included, since a search from settings of the same
    estimate may end lower. The stretched pair in the light of one EOM has minima in two fields, near 50 G and near 35 G, and that with independent tones at two detunings of its pump, near -55 MHz and near -10 MHz. No descent goes
    from one to the other, so that a further search starts from the best settings at the other minimum. The settings found here for one apparatus may give a lower <n> in another one: the row counts how often it was compared"""
    turn = int(found[k].get("crossed", 0)) + 1
    q = dict(q, partners=q["partners"] * MORE_ATOMS) if name.startswith("85") else q
    q = dict(q, isotope=name[:2], cloud=", ".join(name[3:].split(", ")[:2]), **held(name))
    from core import optima as OP
    every = [found[k]["y"]] + [r["y"] for j, r in found.items() if j != k] + ([OP.whole(q["cloud"], y) for y in OP.KNOWN.get(q["cloud"], [])] if name.startswith("87") else [])

    def case(starts, **more):
        r = subprocess.run([sys.executable, os.path.abspath(__file__), "optimized_case"], stdout=subprocess.PIPE, text=True, cwd=HERE, env=dict(os.environ, APPARATUS_DRAW=json.dumps(dict(q, starts=starts, **more))))
        if r.returncode:
            raise RuntimeError("%s in the apparatus %s failed" % (name, k))
        return json.loads(r.stdout.strip().splitlines()[-1])

    def compute():
        v = np.array(case(every, rounds=0, quick=True)["values"], float)
        best, whole, steps, ways = int(np.nanargmin(v)), [np.array(OP.whole(q["cloud"], y), float) for y in every], np.array(OP.box(q["cloud"])[3], float), []
        for i in np.argsort(np.where(np.isfinite(v), v, np.inf)):
            if len(ways) < 2 and np.isfinite(v[i]) and all(np.max(np.abs(whole[i] - whole[j]) / steps) > 2 for j in ways):
                ways.append(int(i))
        if name in OTHER_MINIMUM:
            place, far = OTHER_MINIMUM[name]
            there = [i for i, y in enumerate(every) if abs(y[place] - every[best][place]) > far and v[i] < 1.6 * v[best]]
            ways += [min(there, key=lambda i: v[i])] if there else []
        ends = [dict(start=float(v[0]), estimate=float(v[0]), y=every[0]) if i == 0 and OWN_STAYS else case([every[i]], rounds=16, known=True, cloudless=True) for i in dict.fromkeys(ways)]
        out, end = dict(own=float(v[0]), best=float(v[best]), ends=[[r["start"], r["estimate"], r["y"][5]] for r in ends]), min(ends, key=lambda r: r["estimate"], default=None)
        return dict(out, row=end if OWN_STAYS else case([end["y"]], rounds=1, known=True)) if end and end["estimate"] < 0.98 * v[0] else out
    r = keep.unit(UNITS, "%s_%s_%s%s" % (key, tag_of(name), k, "_%d" % turn if turn > 1 else ""), [q, every, ATOMS, PAIRS], compute)
    print("%s, %s: estimate %.4f, at the best settings of the others %.4f%s" % (name, k, r["own"], r["best"], ", and %.4f after a further search, with a cloud at %.4f in place of %.4f" % (r["row"]["estimate"], r["row"].get("n_window", np.nan), found[k]["n_window"]) if "row" in r else ""), flush=True)
    better = "row" in r and r["row"]["estimate"] < 0.98 * found[k]["estimate"]
    return dict({a: v for a, v in found[k].items() if a != "before" and (not better or a not in ("clouds", "first"))}, **(dict(r["row"], before=found[k]["n_window"]) if better else {}), crossed=turn)


def crossed(only=None, file="optimized.json", scatter_mG=SCATTER_OWN_MG):
    """the settings of every apparatus tested against those of the 31 others, for each configuration of the stage optimized, so that no optimum is a local one that another apparatus shows. crossed:NAME takes one of them. The stage
    runs until no apparatus gains"""
    d = O.load(RESULTS, file)
    names = [n for n in d["clouds"] if only is None or tag_of(n) in only[0].split("+")]
    mine, parts = (int(v) for v in os.environ.get(keep.PART, "0/1").split("/"))
    jobs = [(n, str(k), q, d["clouds"][n], "crossed" if file == "optimized.json" else "crossed_shielded") for k, q in _apparatus(scatter_mG).items() for n in names]
    with ThreadPoolExecutor(int(os.environ.get("OWN_WORKERS", WORKERS))) as pool:
        got = list(pool.map(lambda job: _crossed(*job), jobs[mine::parts]))
    if parts > 1:
        return
    d = O.load(RESULTS, file)
    for (n, k, _, _, _), r in zip(jobs, got):
        d["clouds"][n][k] = r
    O.save(RESULTS, file, d)


def crossed_shielded(only=None):
    """the same for the stage shielded"""
    crossed(only, "shielded.json", 0.0)


IDEAL = dict(R=0.5, dB=None, angles=[0.0, 0.0], share=0.0, power_W=0.5, radius_um=19.0, T_uK=200.0, field_mG=0.0, partners=0.0, light=1.0, scatter_mG=0.0)
SINGLE = {"ideal": {}, "20 dB": dict(dB=20.0), "10 dB": dict(dB=10.0), "R 0.25": dict(R=0.25), "R 0.15": dict(R=0.15), "LP02 1 percent": dict(share=0.01), "LP02 3 percent": dict(share=0.03), "1e4 atoms": dict(partners=1.4),
          "1e5 atoms": dict(partners=14.0), "10 mG": dict(scatter_mG=10.0), "100 uK": dict(T_uK=100.0), "all": dict(R=0.25, dB=15.0, share=0.01, partners=1.4, scatter_mG=10.0)}          # the numbers of atoms are those of 87Rb


def single(only=None):
    """the configurations of OWN in the apparatus of the study with one property changed at a time, and with several of them together"""
    _owns(only, {k: dict(IDEAL, **q, **({"ellipses": [[0.0, 0.0], [90.0, 90.0]]} if q.get("dB") else {})) for k, q in SINGLE.items()}, "single", "single.json", properties=SINGLE)


def crossed_single(only=None):
    """the cases of the stage single tested in the way of the stage crossed, against the settings of the other cases and those of every apparatus"""
    d, sets = O.load(RESULTS, "single.json"), O.load(RESULTS, "optimized.json")["clouds"]
    names = [n for n in d["clouds"] if n in sets and (only is None or tag_of(n) in only[0].split("+"))]
    mine, parts = (int(v) for v in os.environ.get(keep.PART, "0/1").split("/"))
    jobs = [(n, c, dict(IDEAL, **q, **({"ellipses": [[0.0, 0.0], [90.0, 90.0]]} if q.get("dB") else {})), {**d["clouds"][n], **{"set %s" % k: r for k, r in sets[n].items()}}, "crossed_single") for n in names for c, q in SINGLE.items()]
    with ThreadPoolExecutor(int(os.environ.get("OWN_WORKERS", WORKERS))) as pool:
        got = list(pool.map(lambda job: _crossed(*job), jobs[mine::parts]))
    if parts > 1:
        return
    for (n, c, _, _, _), r in zip(jobs, got):
        d["clouds"][n][c] = r
    O.save(RESULTS, "single.json", d)


AGAIN = int(os.environ.get("AGAIN_CLOUDS", "3"))                   # of the stage finer, the further clouds for each case


def shown_alone(name):
    """the cases of the stage single whose clouds a figure of the first pages takes from here. The others stand in chapters 14, 16, 19, 32, 33 and 37 with more atoms"""
    if name == "87 D2 clock, EOM, AOM for 110 MHz":                # the rows of the clock pair with an AOM of any frequency
        return ()
    if name == "87 D2 stretched, EOM, AOM for 110 MHz":            # the other cases have more atoms in the stage now
        return ("10 mG", "R 0.25", "LP02 1 percent", "1e4 atoms", "1e5 atoms", "all")
    if name == "87 D2 clock, EOM, 25 G":                           # no other chapter has this field in every condition
        return tuple(SINGLE)
    if name.startswith("85"):                                      # the figure of both isotopes in chapter 33 as well
        return ("ideal", "20 dB", "10 dB", "10 mG", "LP02 1 percent", "1e4 atoms", "1e5 atoms", "all")
    return ("LP02 1 percent", "all") + (("10 mG",) if name == "87 D2 stretched, EOM" else ())


def _again(name, k, q, row, i, key="again"):
    case = ", ".join(name[3:].split(", ")[:2])
    q = dict(q, partners=q["partners"] * MORE_ATOMS) if name.startswith("85") else q
    q = dict(q, isotope=name[:2], cloud=case, y=row["y"], again=i, starts=[], rounds=0, **held(name))

    def compute():
        r = subprocess.run([sys.executable, os.path.abspath(__file__), "optimized_case"], stdout=subprocess.PIPE, text=True, cwd=HERE, env=dict(os.environ, APPARATUS_DRAW=json.dumps(q)))
        if r.returncode:
            raise RuntimeError("%s in the apparatus %s failed" % (name, k))
        return json.loads(r.stdout.strip().splitlines()[-1])
    return keep.unit(UNITS, "%s_%s_%s_%d" % (key, name.replace(" ", "_").replace(",", ""), k, i), [{n: v for n, v in q.items() if n != "starts"}, ATOMS, PAIRS], compute)


def last_pass(rows):
    """the factor by which the last pass changes <n> over the apparatus, as the geometric mean and its error. Where the settings changed, before holds <n> of a cloud at the earlier ones"""
    x = np.log([r["n_window"] / r.get("before", r["n_window"]) for r in rows])
    return dict(factor=float(np.exp(x.mean())), sem=float(np.exp(x.mean()) * x.std(ddof=1) / np.sqrt(len(x))))


def finer(only=None, file="single.json", cases=None, key="again"):
    """AGAIN further clouds for the cases of shown_alone at the settings of the stage single, each of other atoms and photons: the mean of all of them, whose spread gives the error. A few hot atoms carry much of <n>, so that one cloud of 440 atoms has an
    error of up to 40 percent"""
    d = O.load(RESULTS, file)
    names = [n for n in d["clouds"] if only is None or n.replace(" ", "_").replace(",", "") in (only if isinstance(only, str) else only[0]).split("+")]
    cases = cases or {k: dict(IDEAL, **q, **({"ellipses": [[0.0, 0.0], [90.0, 90.0]]} if q.get("dB") else {})) for k, q in SINGLE.items()}
    jobs = [(n, k, cases[k], d["clouds"][n][k], i, key) for i in range(1, AGAIN + 1) for n in names for k in cases if k in d["clouds"][n] and (file != "single.json" or k in shown_alone(n))]
    mine, parts = (int(v) for v in os.environ.get(keep.PART, "0/1").split("/"))
    with ThreadPoolExecutor(int(os.environ.get("OWN_WORKERS", WORKERS))) as pool:
        got = list(pool.map(lambda job: _again(*job), jobs[mine::parts]))
    if parts > 1:                                                  # a part of the clouds, stored in units/
        return
    d = O.load(RESULTS, file)                                      # as it stands now, since another stage may have added its configurations meanwhile
    for n in names:
        for k, row in d["clouds"][n].items():
            first = row.get("first") or {v: row[v] for v in ("n_window", "lost_10ms", "P0")}
            every = ([first] if file == "single.json" else []) + [g for (m, c, *_), g in zip(jobs, got) if (m, c) == (n, k)]          # the cloud that took part in the choice between two optima lies too low on average, and stays out
            if not every or len(every) < 2 and "sem_window" not in every[0]:
                continue
            x = [g["n_window"] for g in every]
            row.update({v: float(np.mean([g[v] for g in every])) for v in ("n_window", "lost_10ms", "P0")}, sem_window=float(np.std(x, ddof=1) / np.sqrt(len(x))) if len(x) > 1 else every[0]["sem_window"], clouds=x, first=first)
            print("%s, %s: %.4f +- %.4f from" % (n, k, row["n_window"], row["sem_window"]), np.round(x, 4).tolist(), flush=True)
        if file == "optimized.json":
            d.setdefault("last_pass", {})[n] = last_pass(d["clouds"][n].values())
    O.save(RESULTS, file, d)


def finer_optimized(only=None):
    """the same for the apparatus of the stage optimized, as the mean of the three further clouds alone, which took no part in the choice of the settings"""
    finer(only, "optimized.json", {str(k): q for k, q in _apparatus(SCATTER_OWN_MG).items()}, "again_optimized")


def finer_shielded(only=None):
    """and for those of the stage shielded"""
    finer(only, "shielded.json", {str(k): q for k, q in _apparatus(0.0).items()}, "again_shielded")


FIELD_ERRORS_G = (-1.0, -0.3, 0.3, 1.0)
NOW_CASES, NOW_CLOUDS = {"ideal": None, "20 dB": 20.0, "10 dB": 10.0}, 4          # of the stage now: the extinction ratio of each case, and the clouds of 1100 atoms for each number
NOW_CLOCK, NOW_STRETCHED = "87 D2 clock, EOM, AOM for 110 MHz", "87 D2 stretched, EOM, AOM for 110 MHz"


def _design(name="D2 clock, EOM"):
    """the settings of chapter 14 for a configuration in pure light"""
    return next(r["y"] for r in O.load(os.path.join(os.path.dirname(HERE), "14_polarization", "results"), "equal.json")["rows"] if r["name"] == name and r["extinction_dB"] is None)


def _now_cloud(job):
    from core import optima as OP
    key, name, y, k, dB, phase, *error = job
    return OP.cloud(UNITS, key, name, y, k, dB=dB, phase=phase, error_mG=1e3 * error[0] if error else 0.0)


def now(only=None):
    """the stretched pair with the AOM driven where the clock pair needs it, at 135 MHz, at its settings of the stage single, in as many atoms as chapter 14 follows, with the course of the cooling in time, and the clock pair at
    the settings of chapter 14 with every tone held with an error of the field. now:rows takes the first part alone"""
    found, name = O.load(RESULTS, "single.json")["clouds"][NOW_STRETCHED], NOW_STRETCHED
    jobs, rows = [(c, ("now_stretched_%s_%d_%d" % (c.replace(" ", ""), phase, k), "D2 stretched, EOM", found[c]["y"], k, dB, phase)) for c, dB in NOW_CASES.items() for k in range(NOW_CLOUDS) for phase in ((0,) if dB is None else (0, 1))], []
    wrong = [("now_clock_field_%g_%d" % (e, k), "D2 clock, EOM", _design(), k, None, 0, e) for e in FIELD_ERRORS_G for k in range(NOW_CLOUDS)]
    mine, parts = (int(v) for v in os.environ.get(keep.PART, "0/1").split("/"))
    if parts > 1:                                                  # a part of the clouds, stored in units/
        for j in ([j for _, j in jobs] + wrong)[mine::parts]:
            _now_cloud(j)
        return
    with Pool(WORKERS) as pool:
        got = pool.map(_now_cloud, [j for _, j in jobs], chunksize=1)
        there = pool.map(_now_cloud, wrong, chunksize=1) if only is None else []
    for c, dB in NOW_CASES.items():
        r = found[c]
        mine = [(j[3], g) for (at, j), g in zip(jobs, got) if at == c]
        n = [float(np.mean([g["n_window"] for k, g in mine if k == i])) for i in range(NOW_CLOUDS)]          # the two phases of one number hold the same atoms and are one sample
        rows.append(dict(name=name, case=c, extinction_dB=dB, y=r["y"], estimate=r["estimate"], n_window=float(np.mean(n)), sem_window=float(np.std(n, ddof=1) / np.sqrt(len(n))), clouds=n,
                         **{q: float(np.mean([g[q] for _, g in mine])) for q in ("lost_10ms", "P0", "photons", "home")}, times_us=mine[0][1]["times_us"], n_t=np.mean([g["n_t"] for _, g in mine], axis=0).tolist()))
        print("%s, %s: %.4f +- %.4f, lost %.3f" % (name, c, rows[-1]["n_window"], rows[-1]["sem_window"], rows[-1]["lost_10ms"]), flush=True)
    path = os.path.join(RESULTS, "now.json")
    field = O.load(RESULTS, "now.json").get("field", []) if only is not None and os.path.exists(path) else []
    for e in FIELD_ERRORS_G if only is None else ():
        n = [g["n_window"] for j, g in zip(wrong, there) if j[-1] == e]
        field.append(dict(error_G=e, n_window=float(np.mean(n)), sem_window=float(np.std(n, ddof=1) / np.sqrt(len(n)))))
        print("clock pair, field %+g G: %.4f +- %.4f" % (e, field[-1]["n_window"], field[-1]["sem_window"]), flush=True)
    O.save(RESULTS, "now.json", dict(atoms=1100, rows=rows, field=field))


# the Raman pulses in the same apparatus -----------------------------------------------------------------------------------------------------------------------
PULSES = {"87 m = 0, far": ("m = 0", "far", 500.0), "87 end, far": ("end", "far", 500.0), "87 m = 0, near": ("m = 0", "near", 3.417), "87 end, near": ("end", "near", 3.417), "85 end, far": ("end", "far", 500.0), "85 end, near": ("end", "near", 1.518)}
# an isotope, a pair of sublevels of core.raman_schemes and the light of the pulses: a further laser far below the line, or the cooling laser through AOMs, with its distance from the line in GHz (core.raman_apparatus)
TURNS = [[45.0, 0.0], [135.0, 90.0]]                               # the angles of the two beams whose mean stands for any: together their circular parts have the mean square of random angles


def pulsed_case():
    """the pulses in one apparatus, in a process of its own: the settings of the lowest estimate, searched from the best of those that other chapters found, and the cloud at its end"""
    from core import raman_apparatus as RAP
    from core.search import evolution
    q = DRAW
    name, source, below = PULSES[q["cloud"]]
    lower, upper = RAP.limits(name, source)
    hit = RAP.struck(q)
    value = lambda x: RAP.estimate(name, source, below, x, q, hit)
    starts = [np.clip(x, lower, upper) for x in q["starts"]]
    if q.get("again"):                                             # further atoms at settings found before
        r = RAP.cloud(name, source, below, np.array(q["x"]), q, number=q["again"])
        print(json.dumps({k: r[k] for k in ("n_window", "sem_window", "lost_10ms", "P0")}))
        return
    v = [value(x) for x in starts]
    if q.get("own") and not q.get("further") and not np.nanmin(v) < (1 - PULSED_GAIN) * q["own"]:          # the settings of other apparatus are not better than its own (stage crossed_pulses)
        print("null")
        return
    x, n, record = evolution(lambda points: np.log([value(x) for x in points]), starts[int(np.nanargmin(v))], lower, upper, population=12, rounds=q["rounds"], width=0.05 if q.get("own") else 0.07, patience=5, tol=0.01)
    if q.get("own") and np.exp(n) > (1 - PULSED_GAIN) * q["own"]:
        print("null")
        return
    r = RAP.cloud(name, source, below, x, q)
    print(json.dumps(dict(x=[float(k) for k in x], estimate=float(np.exp(n)), finer=float(RAP.estimate(name, source, below, x, q, hit, nodes=20, pairs=RAP.PHASES)), start=float(np.nanmin(v)), evaluations=record["evaluations"],
                          power_uW=RAP.power_uW(name, source, below, x, q), **r)))


def pulsed_starts(name, q):
    """the settings of chapters 36 and 41 for the same pulses in an ideal apparatus, those for the nearest extinction ratio first"""
    there = lambda chapter, file: O.load(os.path.join(os.path.dirname(HERE), chapter, "results"), file)
    scheme, source, below = PULSES[name]
    near = lambda rows: [r["x"] for r in sorted(rows, key=lambda r: abs((r["extinction_dB"] or 40.0) - (q["dB"] or 40.0)))]
    if source == "near":
        rows = [r for r in there("41_sequences", "near.json" if name[:2] == "87" else "near_85.json")["rows"] if r["scheme"] == scheme and r["below_GHz"] == below]
        return near(rows)[:3]
    if scheme == "m = 0":
        return near(there("41_sequences", "second_laser.json")["rows"])[:2]
    rows = [r for r in there("36_raman_cooling", "pairs.json")[name[:2]]["end"] if r["start"] == "default" and r["scatter_mG"] <= 20.0]
    return [x + [1.0] for x in near(rows)[:2] + [r["x"] for r in rows if r["scatter_mG"] == 10.0]]


def _pulsed(name, k, q, key, rounds=14):
    """the pulses PULSES[name] in the apparatus q, in a process of its own and kept in units/"""
    q = dict(q, partners=q["partners"] * MORE_ATOMS) if name.startswith("85") else dict(q)
    if q.pop("ellipses", None):
        q["turns"] = TURNS
    others = [r["x"] for r in O.load(RESULTS, "pulses.json")["single"][name].values()] if key == "shared" else [r["x"] for r in found_before("pulses.json", "sets" if key == "pulses" else "single", name, k)]
    q = dict(q, isotope=name[:2], cloud=name, starts=others + pulsed_starts(name, q), rounds=rounds)

    def compute():
        r = subprocess.run([sys.executable, os.path.abspath(__file__), "pulsed_case"], stdout=subprocess.PIPE, text=True, cwd=HERE, env=dict(os.environ, APPARATUS_DRAW=json.dumps(q)))
        if r.returncode:
            raise RuntimeError("%s in the apparatus %s failed" % (name, k))
        return json.loads(r.stdout.strip().splitlines()[-1])
    r = keep.unit(UNITS, "%s_%s_%s" % (key, name.replace(" ", "_").replace(",", "").replace("=_", ""), k), [{n: v for n, v in q.items() if n != "starts"}], compute)
    print("%s, %s: %.4f +- %.4f, estimate %.4f, at the start %.4f" % (name, k, r["n_window"], r["sem_window"], r["estimate"], r["start"]), flush=True)
    return dict({n: v for n, v in q.items() if n not in ("starts", "rounds", "cloud", "isotope")}, **r)


def pulses(only=None):
    """the pulses of PULSES in the apparatus of the stage optimized, and in the ones of the stage single. FARM_PART = 0/3 computes every third job and writes no results"""
    names = [n for n in PULSES if only is None or n.replace(" ", "_").replace(",", "").replace("=_", "") in (only if isinstance(only, str) else only[0]).split("+")]
    sets = {str(k): dict(q, scatter_mG=SCATTER_OWN_MG) for k, q in enumerate(draws())}
    alone = {k: dict(IDEAL, **q, **({"ellipses": True} if q.get("dB") else {})) for k, q in SINGLE.items() if not k.startswith("R ")}          # both beams of the pulses have the power that they need
    jobs = [(n, k, q, "pulses_single") for k, q in reversed(list(alone.items())) for n in names] + [(n, k, q, "pulses") for k, q in sets.items() for n in names]
    mine, parts = (int(v) for v in os.environ.get(keep.PART, "0/1").split("/"))
    with ThreadPoolExecutor(int(os.environ.get("OWN_WORKERS", WORKERS))) as pool:
        got = list(pool.map(lambda job: _pulsed(*job), jobs[mine::parts]))
    if parts > 1:
        return
    before = O.load(RESULTS, "pulses.json") if os.path.exists(os.path.join(RESULTS, "pulses.json")) else dict(sets={}, single={})
    for (n, k, _, key), r in zip(jobs, got):
        before["sets" if key == "pulses" else "single"].setdefault(n, {})[k] = r
    O.save(RESULTS, "pulses.json", before)


PULSED_GAIN, PULSED_LIMIT = 0.02, 168                              # the smallest gain that counts, and the evaluations of a search that ended at its last round


def _pulsed_again(name, k, key, row, others):
    """a case of the stage pulses against the settings others of the same pulses in other apparatus, with a further search from the best of them where it lies below its own estimate. A search that ended at its last round goes on in
    any case. None where the estimate falls by less than PULSED_GAIN"""
    q = dict({n: v for n, v in row.items() if n in IDEAL or n in ("turns", "scatter_mG")}, isotope=name[:2], cloud=name, starts=[row["x"]] + others, own=row["estimate"], rounds=14, further=row["evaluations"] >= PULSED_LIMIT)

    def compute():
        r = subprocess.run([sys.executable, os.path.abspath(__file__), "pulsed_case"], stdout=subprocess.PIPE, text=True, cwd=HERE, env=dict(os.environ, APPARATUS_DRAW=json.dumps(q)))
        if r.returncode:
            raise RuntimeError("%s in the apparatus %s failed" % (name, k))
        return json.loads(r.stdout.strip().splitlines()[-1])
    r = keep.unit(UNITS, "crossed_%s_%s_%s" % (key, name.replace(" ", "_").replace(",", "").replace("=_", ""), k), [q], compute)
    if r is None or r["estimate"] >= (1 - PULSED_GAIN) * row["estimate"]:
        return None
    print("%s, %s: the estimate %.4f in place of %.4f, the cloud %.4f in place of %.4f" % (name, k, r["estimate"], row["estimate"], r["n_window"], row["n_window"]), flush=True)
    return dict(row, **r, crossed=row.get("crossed", 0) + 1)


def crossed_pulses(only=None):
    """every case of pulses.json against the settings of all other cases of the same pulses. FARM_PART = 0/3 computes every third one and writes no results"""
    d = O.load(RESULTS, "pulses.json")
    names = [n for n in PULSES if only is None or n.replace(" ", "_").replace(",", "").replace("=_", "") in (only if isinstance(only, str) else only[0]).split("+")]
    cases = {n: {(part, k): r for part in ("single", "sets") for k, r in d[part].get(n, {}).items()} for n in names}
    jobs = [(n, k, "pulses_single" if part == "single" else "pulses", r, [o["x"] for c, o in cases[n].items() if c != (part, k)]) for n in names for (part, k), r in cases[n].items()]
    mine, parts = (int(v) for v in os.environ.get(keep.PART, "0/1").split("/"))
    with ThreadPoolExecutor(int(os.environ.get("OWN_WORKERS", WORKERS))) as pool:
        got = list(pool.map(lambda job: _pulsed_again(*job), jobs[mine::parts]))
    if parts > 1:
        return
    for (n, k, key, _, _), r in zip(jobs, got):
        if r:
            d["single" if key == "pulses_single" else "sets"][n][k] = r
    print("%d of %d cases found lower settings" % (sum(r is not None for r in got), len(got)), flush=True)
    O.save(RESULTS, "pulses.json", d)


PULSED_AGAIN = 3                                                   # the further clouds of each case of the stage finer_pulses


def _pulsed_cloud(name, k, row, number):
    """a further cloud at the settings of a case, with atoms of its own"""
    q = dict({n: v for n, v in row.items() if n in IDEAL or n in ("turns", "scatter_mG")}, isotope=name[:2], cloud=name, starts=[], x=row["x"], again=number)

    def compute():
        r = subprocess.run([sys.executable, os.path.abspath(__file__), "pulsed_case"], stdout=subprocess.PIPE, text=True, cwd=HERE, env=dict(os.environ, APPARATUS_DRAW=json.dumps(q)))
        if r.returncode:
            raise RuntimeError("%s in the apparatus %s failed" % (name, k))
        return json.loads(r.stdout.strip().splitlines()[-1])
    return keep.unit(UNITS, "again_pulses_%s_%s_%d" % (name.replace(" ", "_").replace(",", "").replace("=_", ""), k, number), [q], compute)


def finer_pulses(only=None):
    """further clouds for every case of pulses.json that changes one condition, or all of them, and the mean over the clouds of each. finer_pulses:sets does it for the 32 apparatus, and finer_pulses:sets+87_end_near for one scheme.
    FARM_PART = 0/3 computes every third cloud and writes no results"""
    asked = [v for v in (only if isinstance(only, str) else (only or [""])[0]).split("+") if v]
    d, part = O.load(RESULTS, "pulses.json"), "sets" if "sets" in asked else "single"
    names = [n for n in d[part] if not [v for v in asked if v != "sets"] or n.replace(" ", "_").replace(",", "").replace("=_", "") in asked]
    jobs = [(n, k, d[part][n][k], i) for n in names for i in range(1, PULSED_AGAIN + 1) for k in d[part][n]]
    mine, parts = (int(v) for v in os.environ.get(keep.PART, "0/1").split("/"))
    with ThreadPoolExecutor(int(os.environ.get("OWN_WORKERS", WORKERS))) as pool:
        got = list(pool.map(lambda job: _pulsed_cloud(*job), jobs[mine::parts]))
    if parts > 1:
        return
    for n in names:
        for k, r in d[part][n].items():
            r.setdefault("first", [r["n_window"], r["sem_window"], r["lost_10ms"], r["P0"]])
            rows = [r["first"]] + [[g[v] for v in ("n_window", "sem_window", "lost_10ms", "P0")] for (m, c, _, _), g in zip(jobs, got) if (m, c) == (n, k)]
            n_, e, lost, P0 = np.array(rows).T
            r.update(n_window=float(n_.mean()), sem_window=float(max(np.sqrt(np.sum(e ** 2)) / len(e), n_.std(ddof=1) / np.sqrt(len(e)))), lost_10ms=float(lost.mean()), P0=float(P0.mean()), clouds=n_.tolist())
    O.save(RESULTS, "pulses.json", d)


ANYWHERE_CASES, ANYWHERE_LOOK, ANYWHERE_ENDS = ("ideal", "20 dB", "10 dB"), 512, 3          # of the stage elsewhere_pulses: its cases, the random settings of each and the searches from the best of them


def _anywhere(job):
    """the estimate of the pulses PULSES[name] in the case k at the settings x, nan where the model refuses them"""
    from core import raman_apparatus as RAP
    name, k, x = job
    q = dict(IDEAL, **SINGLE[k], **({"turns": TURNS} if SINGLE[k].get("dB") else {}))
    try:
        return float(RAP.estimate(*PULSES[name], np.array(x), q, RAP.struck(q)))
    except (ValueError, np.linalg.LinAlgError):
        return np.nan


def _from_anywhere(job):
    """a search from the settings start"""
    from core import raman_apparatus as RAP
    from core.search import evolution
    name, k, number, start = job
    lower, upper = RAP.limits(*PULSES[name][:2])
    x, n, record = evolution(lambda points: np.log([_anywhere((name, k, x)) for x in points]), np.array(start), lower, upper, population=12, rounds=16, width=0.1, patience=7, tol=0.01, seed=11 + number)
    return dict(n=float(np.exp(n)), x=[float(v) for v in x], evaluations=record["evaluations"])


def anywhere_part():
    """the stage elsewhere_pulses for the isotope of this process"""
    from core import raman_apparatus as RAP
    rows, jobs, stored = [], [], O.load(RESULTS, "pulses.json")["single"]
    with Pool(WORKERS) as pool:
        for name in [n for n in PULSES if n[:2] == DRAW["isotope"] and n != "85 end, far"]:
            lower, upper = RAP.limits(*PULSES[name][:2])
            points = qmc.scale(qmc.Sobol(len(lower), seed=5).random(ANYWHERE_LOOK), lower, upper)
            for k in ANYWHERE_CASES:
                known, *v = pool.map(_anywhere, [(name, k, x) for x in [stored[name][k]["x"]] + points.tolist()], chunksize=1)
                starts = []
                for i in np.argsort(np.where(np.isfinite(v), v, 99.0)):
                    if len(starts) < ANYWHERE_ENDS and all(np.max(np.abs(points[i] - s) / (upper - lower)) > 0.2 for s in starts):
                        starts.append(points[i])
                jobs += [(name, k, number, s.tolist()) for number, s in enumerate(starts)]
                rows.append(dict(name=name, case=k, known=known, looked=int(np.isfinite(v).sum())))
        ends = pool.map(_from_anywhere, jobs, chunksize=1)
    for r in rows:
        r["ends"] = [e for (name, k, _, _), e in zip(jobs, ends) if (name, k) == (r["name"], r["case"])]
    print(json.dumps(rows))


def elsewhere_pulses():
    """the pulses of PULSES searched from random settings, those of a Sobol sequence over their whole range, as a test of the settings of the stage pulses. An isotope belongs to a process"""
    rows = []
    for isotope in ("87", "85"):
        r = subprocess.run([sys.executable, os.path.abspath(__file__), "anywhere_part"], stdout=subprocess.PIPE, text=True, cwd=HERE, env=dict(os.environ, APPARATUS_DRAW=json.dumps(dict(isotope=isotope, power_W=0.5, radius_um=19.0, T_uK=200.0))))
        if r.returncode:
            raise RuntimeError("the searches of %sRb failed" % isotope)
        rows += json.loads(r.stdout.strip().splitlines()[-1])
    for r in rows:
        print("%-16s %-15s %.5f, from random settings %s" % (r["name"], r["case"], r["known"], sorted(round(e["n"], 5) for e in r["ends"])), flush=True)
    O.save(RESULTS, "elsewhere_pulses.json", dict(look=ANYWHERE_LOOK, rows=rows))


SHARED = {"3e3 atoms": dict(partners=0.42), "3e4 atoms": dict(partners=4.2), "all, one atom": dict(R=0.25, dB=15.0, share=0.01, scatter_mG=10.0), "all, 1e5 atoms": dict(R=0.25, dB=15.0, share=0.01, partners=14.0, scatter_mG=10.0)}
SHARED_NAMES = ("87 D2 clock, EOM", "87 D2 stretched, EOM", "87 D2 clock, AOMs", "87 D2 stretched, AOMs", "85 D2 stretched, AOMs")
ONE_EOM, SHARED_AGAIN = SHARED_NAMES[:2], 4                        # whose clouds take the light for one atom as well, and the clouds at each setting


def shared(only=None):
    """the configurations of EIT cooling and the pulses in clouds of 3e3 and 3e4 atoms, and with every condition changed at once. Each search starts from the settings of the cases that single.json and pulses.json hold, and SHARED_AGAIN
    clouds with atoms and photons of their own give the value. held has the pairs with one EOM in the light that is best for one atom in a site, for the numbers of atoms that chapter 14 (occupied.json) does not hold"""
    names = [n for n in SHARED_NAMES + tuple(PULSES) if n != "85 end, far" and (only is None or tag_of(n) in only[0].split("+"))]
    cases = {k: dict(IDEAL, **q, **({"ellipses": [[0.0, 0.0], [90.0, 90.0]]} if q.get("dB") else {})) for k, q in SHARED.items()}
    alone, many = O.load(RESULTS, "single.json")["clouds"], {k: dict(IDEAL, **q) for k, q in SHARED.items() if not k.startswith("all")}
    with ThreadPoolExecutor(int(os.environ.get("OWN_WORKERS", WORKERS))) as pool:
        jobs = [(n, k, cases[k], "shared") for k in cases for n in names]
        found = list(pool.map(lambda job: (_pulsed if job[0] in PULSES else _own)(*job), jobs))
        clouds = [(job, r, i) for job, r in zip(jobs, found) for i in range(1, SHARED_AGAIN + 1)] + [((n, k, many[k], "held"), alone[n]["ideal"], i) for n in ONE_EOM if n in names for k in many for i in range(1, SHARED_AGAIN + 1)]
        got = list(pool.map(lambda c: _pulsed_cloud(c[0][0], "shared_" + c[0][1], c[1], c[2]) if c[0][0] in PULSES else _again(*c[0][:3], c[1], c[2], c[0][3]), clouds))
    out = dict(clouds={}, held={})
    for (n, k, key), r in {(job[0], job[1], job[3]): r for job, r, _ in clouds}.items():
        x = [g["n_window"] for (job, _, _), g in zip(clouds, got) if (job[0], job[1], job[3]) == (n, k, key)]
        out["held" if key == "held" else "clouds"].setdefault(n, {})[k] = dict({v: r[v] for v in ("x", "y") if v in r}, n_window=float(np.mean(x)), sem_window=float(np.std(x, ddof=1) / np.sqrt(len(x))), clouds=x)
    O.save(RESULTS, "shared.json", dict(partners={k: q.get("partners", 0.0) for k, q in {**SINGLE, **SHARED}.items()}, **out))


DRIVES_MHZ = {("clock", 1): (134.0, 126.0, 118.0, 110.0, 100.0, 90.0, 80.0), ("clock", -1): (134.0, 142.0, 155.0, 170.0, 190.0, 210.0),
              ("stretched", 1): (206.0, 190.0, 175.0, 160.0, 147.0, 135.0, 122.0, 110.0, 97.0, 85.0), ("stretched", -1): (206.0, 220.0)}          # of the AOM of the returned beam, from the best one of each pair to both sides
BETWEEN_MHZ = {"stretched": (104.0, 116.0, 128.0, 141.0)}          # further drives, each from the settings of its two neighbors in DRIVES_MHZ, around the drive at which the forward copy of the probe is resonant with |1,+1> -> |3',+2>


def _at_drive(pair, f, starts, given, dB=20.0):
    """the search of a pair in the light of one EOM with its AOM driven at f MHz, from the settings starts and those of optima.KNOWN, among them the light of the stretched pair in a weaker field. given names the starts in units/"""
    from core import optima as OP
    name = "D2 %s, EOM" % pair
    q = dict(IDEAL, dB=dB, isotope="87", cloud=name, rounds=8, cloudless=True, known=True, ellipses=[[0.0, 0.0], [90.0, 90.0]], aom_MHz=f, starts=starts + OP.KNOWN[name])

    def compute():
        r = subprocess.run([sys.executable, os.path.abspath(__file__), "optimized_case"], stdout=subprocess.PIPE, text=True, cwd=HERE, env=dict(os.environ, APPARATUS_DRAW=json.dumps(q)))
        return json.loads(r.stdout.strip().splitlines()[-1])
    r = keep.unit(UNITS, "drive_%s_%g_%g" % (pair, dB, f), [{k: v for k, v in q.items() if k != "starts"}, given], compute)
    print("%s pair, AOM driven at %g MHz: estimate %.4f" % (pair, f, r["finer"]), flush=True)
    return dict(pair=pair, drive_MHz=f, y=r["y"], estimate=r["estimate"], finer=r["finer"])


def _followed(pair, way, dB=20.0):
    """the settings of a pair over the drive of its AOM, each from those of the drive before"""
    y, rows = next(r["y"] for r in O.load(os.path.join(os.path.dirname(HERE), "14_polarization", "results"), "equal.json")["rows"] if r["name"] == "D2 %s, EOM" % pair and r["extinction_dB"] == dB), []
    for f in DRIVES_MHZ[pair, way]:
        rows.append(_at_drive(pair, f, [y], y, dB))
        y = rows[-1]["y"]
    return rows


def _without(y, dB=20.0):
    """the estimate at the settings y of the stretched pair with and without the transition |1,+1> -> |3',+2>, which a field of 50 G opens"""
    from core import optima as OP
    n = []
    for off in ((), (((1, 1), (3, 2)),)):
        d1.COUPLINGS_OFF = off
        n.append(float(np.mean([OP.estimate(("D2 stretched, EOM", y, dB, phase, 0.0, "default")) for phase in (0, 1)])))
    d1.COUPLINGS_OFF = ()
    return n


def drives(only=None):
    """both pairs of the D2 line in light of 20 dB from one EOM against the drive of the AOM of the returned beam, with every other setting optimized for it and half of the light returned. drives:clock_1 follows one way alone, and
    drives:between the further drives between them, and both write no results"""
    names = [None if only is None else only[0].replace(" ", "_")]
    ways = [w for w in DRIVES_MHZ if names[0] in (None, "between", "%s_%d" % w)]
    with ThreadPoolExecutor(int(os.environ.get("OWN_WORKERS", WORKERS))) as pool:
        got = list(pool.map(lambda w: _followed(*w), ways))
        rows = {(r["pair"], r["drive_MHz"]): r for way in got for r in way}
        if names[0] in (None, "between"):
            mine, parts = (int(v) for v in os.environ.get(keep.PART, "0/1").split("/"))
            jobs = []
            for pair, more in BETWEEN_MHZ.items():
                there = sorted(f for q, f in rows if q == pair)
                jobs += [(pair, f, [rows[pair, max(g for g in there if g < f)]["y"], rows[pair, min(g for g in there if g > f)]["y"]]) for f in more]
            found = list(pool.map(lambda j: _at_drive(j[0], j[1], j[2], j[2]), jobs[mine::parts]))
            rows.update({(r["pair"], r["drive_MHz"]): r for r in found})
    if only is None:
        worst = max((r for (pair, f), r in rows.items() if pair == "stretched" and 100 < f < 135), key=lambda r: r["finer"])
        O.save(RESULTS, "drives.json", dict(dB=20.0, rows=[rows[k] for k in sorted(rows)], opened=dict(drive_MHz=worst["drive_MHz"], **dict(zip(("with", "without"), _without(worst["y"]))))))


FIRST_LIGHT = "D2 clock, EOM"                                      # of the stage first, with its returned fractions and extinction ratios, and the conditions under which its ideal settings stay
FIRST = ((0.25, 20.0), (0.25, 15.0), (0.25, 10.0), (0.25, 6.0), (0.1, 20.0), (0.1, 15.0), (0.1, 10.0))
KEPT = ((0.5, None), (0.5, 20.0), (0.5, 10.0), (0.25, None), (0.15, None))


def _returned(R):
    """a process whose light returns the fraction R"""
    from core import optima as OP
    OP.R = float(np.log10(R))


def _first_cloud(job):
    from core import optima as OP
    key, y, k, dB, phase = job
    return OP.cloud(UNITS, "%s_%d_%d" % (key, phase, k), FIRST_LIGHT, y, k, dB, phase)


def first():
    from core import optima as OP
    equal = {r["extinction_dB"]: r["y"] for r in O.load(os.path.join(os.path.dirname(HERE), "14_polarization", "results"), "equal.json")["rows"] if r["name"] == FIRST_LIGHT}
    said = lambda R, dB: "R = %g, %s" % (R, "pure light" if dB is None else "%g dB" % dB)

    def clouds(key, y, R, dB, each, pool):
        got = pool.map(_first_cloud, [(key, y, k, dB, phase) for phase in ((0,) if dB is None else (0, 1)) for k in range(each)], chunksize=1)
        n = np.array([g["n_window"] for g in got])
        return dict(R=R, extinction_dB=dB, n_window=float(n.mean()), sem_window=float(n.std(ddof=1) / np.sqrt(len(n))), clouds=len(n)), got
    rows, kept = [], []
    for R, dB in FIRST:
        _returned(R)
        starts = [r["y"] for r in rows] + [y for d, y in sorted(((d, y) for d, y in equal.items() if d), key=lambda q: abs(q[0] - dB))]
        with Pool(WORKERS, initializer=_returned, initargs=(R,)) as pool:
            q = keep.unit(UNITS, "first_search_%g_%g" % (R, dB), [R, dB, starts], lambda: OP.search(FIRST_LIGHT, starts, pool, dB=dB))
            r, got = clouds("first_%g_%g" % (R, dB), q["y"], R, dB, 8, pool)
        rows.append(dict(r, y=q["y"], estimate=q["n"], **{k: float(np.mean([g[k] for g in got])) for k in ("lost_10ms", "P0", "photons", "home")}, times_us=got[0]["times_us"], n_t=np.mean([g["n_t"] for g in got], axis=0).tolist()))
        print("%s: estimate %.4f, clouds %.4f +- %.4f" % (said(R, dB), q["n"], r["n_window"], r["sem_window"]), flush=True)
    for R, dB in KEPT:
        with Pool(WORKERS, initializer=_returned, initargs=(R,)) as pool:
            kept.append(clouds("first_kept_%g_%s" % (R, dB), equal[None], R, dB, 4 if dB is None else 2, pool)[0])
        print("%s, settings of the ideal conditions: %.4f +- %.4f" % (said(R, dB), kept[-1]["n_window"], kept[-1]["sem_window"]), flush=True)
    O.save(RESULTS, "first.json", dict(name=FIRST_LIGHT, rows=rows, kept=kept))


# the light of the ideal conditions in the apparatus of the stage optimized ---------------------------------------------------------------------
UNCHANGED, UNCHANGED_ATOMS = CLOUDS[0], 220                         # half the atoms of the optimized clouds, since these ones stay hot and take long


def laboratory_tones(q):
    """the tones of the design to build now as they are set in the lattice of the study, at the atoms of the apparatus q. Their frequencies stay, and their amplitudes follow the power and the mode of the light, the returned part
    and the polarization"""
    x, p = CL.design(UNCHANGED), CL.problem(UNCHANGED)
    s = p.settings(x)
    tones, a = PU.elliptical(s.tones(p.model_at(s.B_G))[0], q["dB"], q["angles"]), np.sqrt(q["light"]) * 19.0 / q["radius_um"]
    return [replace(t, rabi0_MHz=a * t.rabi0_MHz * (np.sqrt(q["R"] / 10 ** x[5]) if t.direction < 0 else 1.0)) for t in tones]


def unchanged_case():
    """the clouds of one apparatus in the light of the ideal conditions, in a process of its own: with the tones of laboratory_tones, and with the coordinates of the settings held, where the tones follow the lines and the axial
    frequency of this apparatus. The second drive of the EOM keeps its frequency in both"""
    q, out = DRAW, {}
    d1.SECULAR_MIN_MHZ = 1.0
    with open(q["tones"], "rb") as f:
        tones = tuple(pickle.load(f))
    for word in ("unchanged", "set again"):
        p, x = own_problem(UNCHANGED, CL.optimized(UNCHANGED), q, q["field_mG"])
        x[7] += q["second_MHz"] - BE.second_drive_MHz(UNCHANGED, x)
        if word == "unchanged":
            s = p.settings(x)
            fixed = d1.FixedTones(s.Delta_MHz, s.placement, s.ratio, s.delta_eff_kHz, s.aom_MHz, q["R"], s.B_G, tones)
            p.settings = lambda _, s=fixed: s
        p.case, p.partners = word, Partners(q["partners"], q["T_uK"])          # the word enters the identity of the problem, by which core.trajectories keeps the sites
        s = M.evaluate([(p, x, q["share"], q["share"])], UNCHANGED_ATOMS, CAMPAIGN, _Serial(), dict(NUMERICS, levels=24), PAIRS, CL.home(UNCHANGED))[0]
        out[word] = {k: float(s[k]) for k in ("n_window", "sem_window", "lost_10ms", "P0")}
    print(json.dumps(out))


def _unchanged(job):
    """the two clouds of an apparatus (k, its properties, the tones of laboratory_tones, the frequency of the second drive), computed in a process of its own"""
    k, q, tones, second = job

    def compute():
        path = os.path.join(UNITS, "tones_%d.pkl" % k)
        with open(path, "wb") as f:
            pickle.dump(tones, f)
        r = subprocess.run([sys.executable, os.path.abspath(__file__), "unchanged_case"], stdout=subprocess.PIPE, text=True, cwd=HERE, env=dict(os.environ, APPARATUS_DRAW=json.dumps(dict(q, tones=path, second_MHz=second))))
        if r.returncode:
            raise RuntimeError("the apparatus %d failed" % k)
        return json.loads(r.stdout.strip().splitlines()[-1])
    out = keep.unit(UNITS, "unchanged_%d" % k, [q, CL.design(UNCHANGED).tolist(), second, UNCHANGED_ATOMS, PAIRS], compute)
    print("apparatus %d: %.4f with the light unchanged, %.4f with the tones set again" % (k, *(out[w]["n_window"] for w in ("unchanged", "set again"))), flush=True)
    return dict(q, **{w.replace(" ", "_"): v for w, v in out.items()})


def unchanged():
    os.makedirs(UNITS, exist_ok=True)
    second = round(BE.second_drive_MHz(UNCHANGED, CL.design(UNCHANGED)), 3)
    with ThreadPoolExecutor(WORKERS) as pool:
        rows = list(pool.map(_unchanged, [(k, q, laboratory_tones(q), second) for k, q in enumerate(draws())]))
    O.save(RESULTS, "unchanged.json", dict(name=UNCHANGED, atoms=UNCHANGED_ATOMS, second_drive_MHz=second, rows=rows))


# <n> of an apparatus whose properties are known, Eq. (24.3) ------------------------------------------------------------------------------------
LAW = ("87 D2 clock, EOM", "87 D2 clock, EOM, 25 G", "87 D2 stretched, EOM", "87 D2 clock, AOMs", "87 D2 stretched, AOMs", "85 D2 stretched, AOMs")
HEATS = (("light in LP₀₂", lambda q: 100 * q["share"]), ("atoms in a site", lambda q: q["partners"]), ("impure light", lambda q: 0.0 if q["dB"] is None else 100 * 10 ** (-q["dB"] / 10)))          # percent, partners and percent
OTHERS = (("initial temperature", lambda q: q["T_uK"] / 100 - 1.5), ("radius of the mode", lambda q: (q["radius_um"] - 19.0) / 0.8), ("power of the lattice", lambda q: (q["power_W"] / 0.5 - 1) / 0.08))          # half of their ranges
SHUFFLED = 6                                                       # of the stage law, how often <n> is shuffled among the cases
BETTER = dict(R=(0.35, 0.5), dB=(25.0, 35.0), share=(0.0, 0.003))          # the ranges after work on the coupling of the light into the fiber


def heat_law(c, returned, heats):
    """<n> of Eq. (24.3) for c = (exponent, ideal value, part per percent of the light in LP02, part per partner, part of the wrong polarization), returned = ln(0.5 / R) and the columns HEATS of heats. In light optimized for its
    purity a weak impurity adds in proportion to its power and a strong one to its amplitude, as at the optimum of two terms that compete"""
    return np.exp(c[0] * returned) * (np.sqrt(c[1] ** 2 + c[4] ** 2 * heats[:, 2]) + c[2] * heats[:, 0] + c[3] * heats[:, 1])


def apart(name):
    """clouds of a configuration of LAW in optimized light, within the ranges of the formula, that take no part in its fit: from the stages first and shared and from chapter 14"""
    there = lambda file, chapter="14_polarization": O.load(os.path.join(os.path.dirname(HERE), chapter, "results"), file)["rows"]
    more = MORE_ATOMS if name.startswith("85") else 1.0
    shared_cases = O.load(RESULTS, "shared.json")["clouds"].get(name, {})
    out = [dict(IDEAL, **SHARED[k], n_window=r["n_window"], sem_window=r["sem_window"]) for k, r in shared_cases.items() if k in SHARED]
    out = [dict(r, partners=more * r["partners"]) for r in out]
    if name == "87 " + FIRST_LIGHT:
        out += [dict(IDEAL, R=r["R"], dB=r["extinction_dB"], n_window=r["n_window"], sem_window=r["sem_window"]) for r in there("first.json", "24_tolerances") if r["extinction_dB"] >= RANGES["dB"][0]]
    if name.endswith("25 G"):
        rows = [r for r in there("high_field.json") if r["tag"] == "held" and r["extinction_dB"] and (r["R"], r["extinction_dB"]) not in ((0.5, 20.0), (0.5, 10.0))]
    else:
        rows = [r for r in there("equal.json") if "87 " + r["name"] == name and r["extinction_dB"] == 15.0]
    return out + [dict(IDEAL, R=r.get("R", 0.5), dB=r["extinction_dB"], n_window=r["n_window"], sem_window=r["sem_window"]) for r in rows]


def in_range(name, rows):
    """the rows of the stage single {case: row} with at most the partners of the range of Eq. (24.3), which leaves out the cloud of 1e5 atoms: with 14 partners the collisions heat less for each partner"""
    most = RANGES["partners"][1] * (MORE_ATOMS if name.startswith("85") else 1.0)
    return {k: r for k, r in rows.items() if r["partners"] <= most}


def columns(rows, back=True):
    """ln(0.5 / R) and the sources of heat of Eq. (24.3) for rows that hold the properties of an apparatus. The light of AOMs has no returned beam"""
    return np.array([np.log(0.5 / r["R"]) if back else 0.0 for r in rows]), np.array([[f(r) for _, f in HEATS] for r in rows]).reshape(-1, len(HEATS))


OTHER_FORMS = {"the ideal value alone": lambda c, r, H: np.sqrt((c[1] * np.exp(c[0] * r)) ** 2 + c[4] ** 2 * H[:, 2]) + c[2] * H[:, 0] + c[3] * H[:, 1],
               "the ideal value and the impurity": lambda c, r, H: np.exp(c[0] * r) * np.sqrt(c[1] ** 2 + c[4] ** 2 * H[:, 2]) + c[2] * H[:, 0] + c[3] * H[:, 1],
               "all but the partners": lambda c, r, H: np.exp(c[0] * r) * (np.sqrt(c[1] ** 2 + c[4] ** 2 * H[:, 2]) + c[2] * H[:, 0]) + c[3] * H[:, 1]}          # what little returned light raises, in other formulas with five numbers


def law_fit(x, H, y, back=True, start=(0.2, 0.015, 0.004, 0.002, 0.01), form=heat_law):
    """the numbers of Eq. (24.3), or of another form, that fit y = ln <n> best"""
    from scipy.optimize import least_squares
    on = [back] + 4 * [True]
    return least_squares(lambda c: np.log(form(np.where(on, c, 0.0), x, H)) - y, start, x_scale=(0.2, 0.01, 0.005, 0.003, 0.005), bounds=((-1.0, 1e-4, 0.0, 0.0, 0.0), np.inf)).x * np.where(on, 1.0, 0.0)


def law(only=None):
    """the least-squares fit of ln <n> to Eq. (24.3) over the apparatus of the stage optimized and the cases of the stage single, each with the light optimized for it. The errors come from cases picked again at random, and each
    property has the factor of <n> between the ends of its range and its part in the variance of ln <n> over the ranges, the mean over the other properties taken in both"""
    sets, alone, out, rng = O.load(RESULTS, "optimized.json")["clouds"], O.load(RESULTS, "single.json")["clouds"], {}, np.random.default_rng(24)
    u = qmc.Sobol(4, seed=25).random(2 ** 12)

    def over(ranges, more):
        """ln(0.5 / R) and the sources of heat of evenly spread apparatus"""
        k = {**RANGES, **ranges}
        q = [dict(R=k["R"][0] * (k["R"][1] / k["R"][0]) ** a, share=k["share"][1] * b, partners=more * k["partners"][1] * p, dB=k["dB"][0] + (k["dB"][1] - k["dB"][0]) * d) for a, b, p, d in u]
        return np.array([np.log(0.5 / r["R"]) for r in q]), np.array([[f(r) for _, f in HEATS] for r in q])
    for name in LAW:
        rows, others = [dict(r, kind="apparatus") for r in sets[name].values()] + [dict(r, kind=k) for k, r in in_range(name, alone[name]).items()], [dict(r, kind="apart") for r in apart(name)]
        back = not name.endswith("AOMs")                           # the light of AOMs has no returned beam
        (x, H), y = columns(rows, back), np.log([r["n_window"] for r in rows])
        fit = lambda pick, start=(0.2, 0.015, 0.004, 0.002, 0.01), y=y: law_fit(x[pick], H[pick], y[pick], back, start)
        c = fit(np.arange(len(rows)))
        again = np.array([fit(rng.integers(0, len(rows), len(rows)), np.maximum(c, 2e-4)) for _ in range(200)])
        rest = np.log(heat_law(c, x, H)) - y
        alone_out = np.array([np.log(heat_law(fit(np.delete(np.arange(len(rows)), i), np.maximum(c, 2e-4)), x[i:i + 1], H[i:i + 1]))[0] - y[i] for i in range(len(rows))])

        def predicted(y):
            """the share of the variance of ln <n> that the formula predicts for each case from a fit to the others, against their mean"""
            most, every = np.maximum(fit(np.arange(len(y)), y=y), 2e-4), np.arange(len(y))
            off = [np.log(heat_law(fit(np.delete(every, i), most, y), x[i:i + 1], H[i:i + 1]))[0] - y[i] for i in every]
            return 1 - float(np.sum(np.square(off)) / np.sum([(np.delete(y, i).mean() - y[i]) ** 2 for i in every]))
        told, chance = predicted(y), [predicted(np.random.default_rng(100 + i).permutation(y)) for i in range(SHUFFLED)]          # the same with <n> shuffled among the cases, where nothing is left to predict
        k, away = np.array([r["kind"] == "apparatus" for r in rows]), np.log(heat_law(c, *columns(others, back))) - np.log([r["n_window"] for r in others])
        X = np.column_stack([np.ones(k.sum())] + [[f(r) for r in rows if r["kind"] == "apparatus"] for _, f in OTHERS])
        slope, noise = np.linalg.lstsq(X, -rest[k], rcond=None)[0], None
        noise = np.sqrt(np.diag(np.linalg.inv(X.T @ X)) * np.var(-rest[k] - X @ slope, ddof=4))
        R, S = over({}, MORE_ATOMS if name.startswith("85") else 1.0)

        def parts(c):
            """the factor of <n> between the ends of the range of each property, its share of the variance, the first-order Sobol index of Eq. (24.5), and the share that no property has alone, their interactions"""
            n, bins = np.log(heat_law(c, R, S)), 32
            total, factor, share = np.var(n) + np.var(rest), [], []
            for i in range(4):
                low, high = (heat_law(c, np.full(len(R), e) if i == 0 else R, np.column_stack([np.full(len(R), e) if i == j + 1 else S[:, j] for j in range(3)]))
                             for e in ((R.min(), R.max()) if i == 0 else (S[:, i - 1].min(), S[:, i - 1].max())))
                factor.append(float(np.exp(np.mean(np.log(high / low)))))
                share.append(float(np.var([np.mean(n[np.floor(u[:, i] * bins) == b]) for b in range(bins)]) / total))
            return factor, share, float(np.var(n) / total - sum(share))
        (factor, share, joint), many = parts(c), [parts(a) for a in again[:100]]
        better = {word: float(np.median(heat_law(c, *over(ranges, MORE_ATOMS if name.startswith("85") else 1.0)))) for word, ranges in (("all", {}), ("better", BETTER))}
        keys = ("returned light",) + tuple(k for k, _ in HEATS)
        rise = lambda c: float(np.hypot(c[1], c[4]) - c[1])        # what light of 20 dB adds
        out[name] = dict(exponent=c[0], ideal=c[1], heats=c[2:].tolist(), errors=again.std(axis=0).tolist(), at_20_dB=rise(c), at_20_dB_error=float(np.std([rise(a) for a in again])), apart=len(others),
                         rms_apart=float(np.sqrt(np.mean(away ** 2))), worst_apart=float(np.exp(np.abs(away).max())), rms_sets=float(np.sqrt(np.mean(rest[k] ** 2))), rms_single=float(np.sqrt(np.mean(rest[~k] ** 2))),
                         left_out=float(np.sqrt(np.mean(alone_out ** 2))), predicted=told, shuffled=chance, worst=float(np.exp(np.abs(rest).max())), median=better["all"], median_better=better["better"],
                         factor={q: dict(value=factor[i], low=float(np.quantile([m[0][i] for m in many], 0.16)), high=float(np.quantile([m[0][i] for m in many], 0.84))) for i, q in enumerate(keys) if i or back},
                         share={q: dict(value=share[i], sem=float(np.std([m[1][i] for m in many]))) for i, q in enumerate(keys) if i or back},
                         interactions=dict(value=joint, sem=float(np.std([m[2] for m in many]))), rest=float(np.var(rest) / (np.var(np.log(heat_law(c, R, S))) + np.var(rest))),
                         others={q: dict(value=float(slope[i + 1]), sem=float(noise[i + 1])) for i, (q, _) in enumerate(OTHERS)},
                         rows=[dict(kind=r["kind"], n=r["n_window"], sem=r["sem_window"], law=float(np.exp(a) * r["n_window"])) for r, a in zip(rows + others, np.append(rest, away))])
        print("%s: exponent %.2f, ideal %.4f, parts %s, errors %s, rms %.2f and %.2f, left out %.2f, worst %.2f, median %.4f, better %.4f, %d clouds apart: rms %.2f, worst %.2f" % (name, c[0], c[1], np.round(c[2:], 4).tolist(), np.round(again.std(axis=0), 4).tolist(),
              out[name]["rms_sets"], out[name]["rms_single"], out[name]["left_out"], out[name]["worst"], better["all"], better["better"], len(others), out[name]["rms_apart"], out[name]["worst_apart"]), flush=True)
        print("    of cases left out %.2f of the variance predicted, with shuffled values %.2f to %.2f" % (told, min(chance), max(chance)))
        print("    interactions %.3f(%.0f), outside the formula %.2f" % (joint, 1e3 * out[name]["interactions"]["sem"], out[name]["rest"]))
        print("    factors %s, shares %s, others %s" % ({k: round(v["value"], 2) for k, v in out[name]["factor"].items()}, {k: round(v["value"], 2) for k, v in out[name]["share"].items()},
              {k: "%.2f(%.0f)" % (v["value"], 100 * v["sem"]) for k, v in out[name]["others"].items()}), flush=True)
    O.save(RESULTS, "law.json", dict(clouds=out))


NEAR, HIGH = LAW[:2]                                               # of the stage fields: the clock pair in the light of one laser near 4 G and at 25 G
SAME = dict(returned=(0.5, 0.25, 0.1), dB=np.linspace(10.0, 35.0, 26), partners=1.0, again=200)          # the returned fractions, the extinction ratios and the mean number of partners of its lines, and how often the cases are picked again


def same_share(near, high, R, dB, partners, hot=(0.0, 0.0)):
    """Eq. (24.6): the share of the light in LP02, in percent, at which Eq. (24.3) gives the same <n> with the numbers near and high = (exponent, ideal value, part per percent in LP02, part per partner, part of the wrong polarization) and
    the parts hot of the hottest atoms. With less light there the configuration high reaches the lower <n>. Zero where it does so for no share"""
    rest = lambda c, h: np.sqrt(c[1] ** 2 + c[4] ** 2 * 100 * 10 ** (-np.asarray(dB, float) / 10)) + c[3] * partners + h
    F = (0.5 / R) ** (high[0] - near[0])
    slope = F * high[2] - near[2]
    return np.maximum(rest(near, hot[0]) - F * rest(high, hot[1]), 0.0) / slope if slope > 0 else np.full(np.shape(dB), np.inf)


def hottest_part(dB, rng=None):
    """what the hottest atoms, which the clouds leave out, add to <n> of the clock pair near 4 G and at 25 G in chapter 14: monotonic cubic curves in dB through its extinction ratios, with pure light at 35 dB. With rng each value is
    moved by its error"""
    rows, out = O.load(os.path.join(os.path.dirname(HERE), "14_polarization", "results"), "hot.json")["rows"], []
    for name in (NEAR, HIGH):
        q = sorted((35.0 if r["extinction_dB"] is None else r["extinction_dB"], r["adds"] + (rng.normal(0.0, r["sem"]) if rng else 0.0)) for r in rows if r["name"] == name[3:])
        out.append(PchipInterpolator(*zip(*q))(dB))
    return out


def fields():
    """the lower <n> of the clock pair near 4 G or at 25 G as a function of the purity, of the light in LP02 and of the returned light: the line between the two from the fits of Eq. (24.3) in both fields, and from a linear fit of
    ln [<n>(25 G) / <n>(4 G)] over the 32 apparatus alone. The errors come from apparatus and cases picked again at random, the same ones in both fields"""
    sets, alone, rng = O.load(RESULTS, "optimized.json")["clouds"], O.load(RESULTS, "single.json")["clouds"], np.random.default_rng(31)
    keys = sorted(sets[NEAR], key=int)
    cases = [k for k in in_range(NEAR, alone[NEAR]) if k in alone[HIGH]]
    rows = {n: [sets[n][k] for k in keys] + [alone[n][k] for k in cases] for n in (NEAR, HIGH)}
    data = {n: (*columns(r), np.log([q["n_window"] for q in r])) for n, r in rows.items()}
    fit = lambda n, pick, start=(0.2, 0.015, 0.004, 0.002, 0.01): law_fit(*(v[pick] for v in data[n]), start=start)
    c = [fit(n, np.arange(len(rows[n]))) for n in (NEAR, HIGH)]
    picks = [np.concatenate([rng.integers(0, len(keys), len(keys)), len(keys) + rng.integers(0, len(cases), len(cases))]) for _ in range(SAME["again"])]
    again = [[fit(n, pick, np.maximum(q, 2e-4)) for n, q in zip((NEAR, HIGH), c)] for pick in picks]
    ends = lambda v: dict(low=np.quantile(v, 0.16, axis=0).tolist(), high=np.quantile(v, 0.84, axis=0).tolist())
    hot, moved = hottest_part(SAME["dB"]), [hottest_part(SAME["dB"], rng) for _ in picks]
    line = lambda R, hot, moved: dict(share=same_share(*c, R, SAME["dB"], SAME["partners"], hot).tolist(), **ends([same_share(*q, R, SAME["dB"], SAME["partners"], h) for q, h in zip(again, moved)]))
    lines = {"%g" % R: line(R, hot, moved) for R in SAME["returned"]}
    without = line(0.25, (0.0, 0.0), [(0.0, 0.0)] * len(picks))      # for the clouds as they are, without the hottest atoms
    (x, H), known = columns(rows[NEAR][:len(keys)]), slice(len(keys))
    ratio = data[HIGH][2][known] - data[NEAR][2][known]
    X, at = np.column_stack([np.ones(len(keys)), x, H]), np.array([10.0, 15.0, 20.0])          # ln(0.5 / R), light in LP02, partners and impure light
    slopes = lambda pick: np.linalg.lstsq(X[pick], ratio[pick], rcond=None)[0]
    straight = lambda a: -(a[0] + a[1] * np.log(2) + a[3] * SAME["partners"] + a[4] * 100 * 10 ** (-at / 10)) / a[2]          # at R = 0.25
    told = np.log(heat_law(c[1], x, H) / heat_law(c[0], x, H))
    sem = np.sqrt([sum((q["sem_window"] / q["n_window"]) ** 2 for q in (sets[NEAR][k], sets[HIGH][k])) for k in keys])
    clear = np.abs(ratio) > 2 * sem                                # the apparatus in which the clouds of the two fields differ by more than two standard errors
    out = dict(partners=SAME["partners"], dB=SAME["dB"].tolist(), numbers={NEAR: c[0].tolist(), HIGH: c[1].tolist()}, hot={NEAR: hot[0].tolist(), HIGH: hot[1].tolist()}, lines=lines, without=without,
               direct=dict(R=0.25, dB=at.tolist(), share=straight(slopes(np.arange(len(keys)))).tolist(), **ends([straight(slopes(pick[known])) for pick in picks])),
               right=int(np.sum((told > 0) == (ratio > 0))), clear=int(clear.sum()), clear_right=int(np.sum(((told > 0) == (ratio > 0))[clear])), rms=float(np.sqrt(np.mean((told - ratio) ** 2))), noise=float(np.sqrt(np.mean(sem ** 2))),
               rows=[dict({w: sets[NEAR][k][w] for w in ("R", "dB", "share", "partners")}, ratio=float(np.exp(r)), sem=float(np.exp(r) * s), told=float(np.exp(v))) for k, r, s, v in zip(keys, ratio, sem, told)])
    for R, q in lines.items():
        print("R = %s: the same <n> in both fields with %s percent of the light in LP02 at 10, 15, 20 and 30 dB" % (R, ", ".join("%.1f (%.1f to %.1f)" % tuple(np.interp(v, SAME["dB"], q[w]) for w in ("share", "low", "high")) for v in (10, 15, 20, 30))))
    print("without the hottest atoms at R = 0.25: %s percent at 10, 15 and 20 dB" % ", ".join("%.1f (%.1f to %.1f)" % tuple(np.interp(v, SAME["dB"], without[w]) for w in ("share", "low", "high")) for v in (10, 15, 20)))
    print("from the ratio of the 32 apparatus alone at R = 0.25: %s percent at 10, 15 and 20 dB" % ", ".join("%.1f (%.1f to %.1f)" % q for q in zip(out["direct"]["share"], out["direct"]["low"], out["direct"]["high"])))
    print("the formula names the field with the lower <n> in %d of %d apparatus, and in %d of the %d whose clouds differ by more than two errors. Its ratio misses that of the clouds by %.2f rms, of which %.2f are their errors" % (out["right"], len(keys), out["clear_right"], out["clear"], out["rms"], out["noise"]))
    O.save(RESULTS, "fields.json", out)


FRESH_SEED, FRESH_SETS, FRESH_CLOUDS = 20261230, 16, 3            # of the stage fresh, whose seed is the day after the form of Eq. (24.3) was fixed
FRESH_PASSES = {"87 D2 clock, EOM": 1, "87 D2 stretched, EOM": 0}  # of the search from the two best settings that lie apart, as in the stage crossed: the clock pair is the one whose estimates still fall there


def _fresh(name, k, q, i, **more):
    """a configuration in the apparatus k of the stage fresh: its light, searched once from the settings of every apparatus of the stage optimized, with a cloud (i = 0), or a further cloud in the light y"""
    q = dict(q, isotope="87", cloud=name[3:], known=True, rounds=8)

    def compute():
        r = subprocess.run([sys.executable, os.path.abspath(__file__), "optimized_case"], stdout=subprocess.PIPE, text=True, cwd=HERE, env=dict(os.environ, APPARATUS_DRAW=json.dumps(dict(q, **more))))
        if r.returncode:
            raise RuntimeError("%s in the apparatus %s of the stage fresh failed" % (name, k))
        return json.loads(r.stdout.strip().splitlines()[-1])
    return keep.unit(UNITS, "fresh_%s_%s_%d" % (tag_of(name), k, i), [q, more.get("y"), ATOMS, PAIRS], compute)


def fresh(only=None):
    """apparatus that had no part in the choice of the form of Eq. (24.3) or in its fit, drawn from the same ranges with another seed. Their light is searched as in the stages optimized and crossed, and three clouds follow each of them"""
    cases = {str(k): dict(q, light=1.0, scatter_mG=SCATTER_OWN_MG) for k, q in enumerate(draws(FRESH_SETS, FRESH_SEED))}
    before = O.load(RESULTS, "fresh.json") if os.path.exists(os.path.join(RESULTS, "fresh.json")) else {}
    out, together = before.get("clouds", {}), before.get("together", {})
    for name in (n for n in FRESH_PASSES if only is None or tag_of(n) in only[0].split("+")):
        known, c = O.load(RESULTS, "optimized.json")["clouds"][name], O.load(RESULTS, "law.json")["clouds"][name]
        with ThreadPoolExecutor(WORKERS) as pool:
            once = list(pool.map(lambda k: _fresh(name, k, cases[k], 0, starts=[r["y"] for r in known.values()] + own_starts(name, dict(cases[k], isotope="87", cloud=name[3:]))[:3]), cases))
            rows = dict(zip(cases, once))
            for _ in range(FRESH_PASSES[name]):
                found = {**rows, **{"known %s" % k: r for k, r in known.items()}}
                rows = dict(zip(cases, pool.map(lambda k: _crossed(name, k, cases[k], found, "fresh_crossed"), cases)))
            jobs = [(k, i) for k in cases for i in range(1, FRESH_CLOUDS)]
            more = dict(zip(jobs, pool.map(lambda job: _fresh(name, job[0], cases[job[0]], job[1], starts=[], again=70 + job[1], y=rows[job[0]]["y"])["n_window"], jobs)))
        out[name] = []
        for (k, r), first in zip(rows.items(), once):
            q, n = cases[k], [r["n_window"]] + [more[k, i] for i in range(1, FRESH_CLOUDS)]
            formula = float(heat_law([c["exponent"], c["ideal"]] + c["heats"], np.array([np.log(0.5 / q["R"])]), np.array([[f(q) for _, f in HEATS]]))[0])
            out[name].append(dict({key: q[key] for key in ("R", "dB", "share", "partners", "power_W", "radius_um", "T_uK")}, y=r["y"], estimate=r["estimate"], estimate_once=first["estimate"], n_window=float(np.mean(n)),
                                  sem_window=float(np.std(n, ddof=1) / FRESH_CLOUDS ** 0.5), clouds=n, law=formula))
            print("%s, %s: %.4f +- %.4f, formula %.4f, estimate %.4f after %.4f" % (name, k, out[name][-1]["n_window"], out[name][-1]["sem_window"], formula, r["estimate"], first["estimate"]), flush=True)
        rows_of_all = list(known.values()) + out[name] + list(in_range(name, O.load(RESULTS, "single.json")["clouds"][name]).values())          # a fit to all of them, and each apparatus left out of it in turn
        (x, H), y, every = columns(rows_of_all), np.log([r["n_window"] for r in rows_of_all]), np.arange(len(rows_of_all))

        def left_out(form):
            """the distances (of the logarithms) of the apparatus from a fit to all the other cases"""
            most = np.maximum(law_fit(x, H, y, form=form), 2e-4)
            return [float(np.log(form(law_fit(*(v[every != i] for v in (x, H, y)), start=most, form=form), x[i:i + 1], H[i:i + 1]))[0] - y[i]) for i in range(OWN_DRAWS + FRESH_SETS)]
        left, others = left_out(heat_law), {k: float(np.sqrt(np.mean(np.square(left_out(f))))) for k, f in OTHER_FORMS.items()}
        together[name] = dict(numbers=law_fit(x, H, y).tolist(), left_out=float(np.sqrt(np.mean(np.square(left)))), predicted=1 - float(np.mean(np.square(left)) / np.var(y[:OWN_DRAWS + FRESH_SETS])), other_forms=others)
        print("%s: a fit to all cases has the numbers %s and misses an apparatus left out by %.3f rms, %.2f of the variance, other forms by %s" % (name, np.round(together[name]["numbers"], 4).tolist(), together[name]["left_out"], together[name]["predicted"], [round(v, 3) for v in others.values()]), flush=True)
        off = np.log([r["n_window"] / r["law"] for r in out[name]])
        print("%s: rms %.3f, mean factor %.3f, largest factor %.2f" % (name, np.sqrt(np.mean(off ** 2)), np.exp(off.mean()), np.exp(np.abs(off).max())), flush=True)
    O.save(RESULTS, "fresh.json", dict(atoms=ATOMS * FRESH_CLOUDS, passes=FRESH_PASSES, clouds=out, together=together))


PHASED, PHASE_COUNT, PHASED_SHARE, CLOUD_MM = ("87 D2 clock, EOM", "87 D2 stretched, EOM"), 4, 0.01, 1.1          # of the stage phases: the configurations, the phases of either color, the least share in LP02 and the rms length of the cloud (chapter 23)


BEATS_MM = tuple(M.beat_length_mm(v) for v in (config.TRAP_WAVELENGTH_NM, 780.24))          # of the lattice and of the cooling light


def phased_case():
    """the estimate of one configuration in one apparatus for every pair of PHASE_COUNT phases between the two modes in the lattice and in the cooling light, with the share of the thermal atoms that the lattice of each phase keeps"""
    from core import collisions as CO
    q, name = DRAW, DRAW["cloud"]
    d1.SECULAR_MIN_MHZ = 3.0
    hit = (1e-3 * q["partners"] * CO.met(atoms=M.sample(M.Two(), 4000, 24, (37,))[:2]), tuple(CO.quanta(q["T_uK"])))
    mid, nodes = (np.arange(PHASE_COUNT) + 0.5) * np.pi / PHASE_COUNT, SCATTERED if q["scatter_mG"] and "stretched" in name else ((0.0, 1.0),)
    kept, n = np.zeros((PHASE_COUNT, PHASE_COUNT)), np.zeros((PHASE_COUNT, PHASE_COUNT))
    for i, a in enumerate(mid):
        for j, b in enumerate(mid):
            lattice, cooling = M.Two(q["share"], float(a)), M.Two(q["share"], float(b))
            with M.guided(lattice, cooling):
                way, kept[i, j] = M.paths(lattice, "default", 12)
                for node, weight in nodes:
                    p, x = own_problem(name, q["y"], q, node * q["scatter_mG"])
                    p.struck = hit
                    n[i, j] += weight * LR.Estimate(p, x, "default", pairs=(1, 3, 8), paths=way).mean()
    print(json.dumps(dict(n=n.tolist(), kept=kept.tolist())))


def phase_series(v):
    """the cosine series in the two phases (lattice, cooling light) that takes the values v at the midpoints of their intervals, as a function of both"""
    k = np.arange(len(v))
    wave = np.cos(np.outer((k + 0.5) * np.pi / len(v), k))
    c = np.linalg.solve(wave, np.linalg.solve(wave, np.asarray(v, float)).T).T
    return lambda a, b: np.einsum("...k,kl,...l->...", np.cos(np.asarray(a)[..., None] * k), c, np.cos(np.asarray(b)[..., None] * k))


def along_the_cloud(n, kept):
    """the mean of <n> over a cloud of the rms length CLOUD_MM for launches of the lattice and of the cooling light with any two phases at its middle, over the mean for phases that do not depend on each other. The two colors beat with
    lengths of their own"""
    log, share = phase_series(np.log(n)), phase_series(kept)
    at = lambda a, b: (np.exp(log(a, b)), share(a, b))
    turn = 2 * np.pi * (np.arange(32) + 0.5) / 32
    v, w = at(*np.meshgrid(turn, turn))
    z = CLOUD_MM * np.sqrt(2) * np.linspace(-2.2, 2.2, 89)
    g = np.exp(-z ** 2 / (2 * CLOUD_MM ** 2))
    a0, b0 = np.meshgrid(turn, turn)
    n_, w_ = at(a0[..., None] + 2 * np.pi * z / BEATS_MM[0], b0[..., None] + 2 * np.pi * z / BEATS_MM[1])
    return ((g * w_ * n_).sum(axis=-1) / (g * w_).sum(axis=-1)).ravel() / float((v * w).sum() / w.sum())


def phases(only=None):
    """the two pairs with one EOM in every apparatus with at least PHASED_SHARE of the light in LP02, at the light of the stage optimized: <n> for every pair of phases of the two modes, and the spread of the means over a cloud between the
    launches of the two colors"""
    sets, out = O.load(RESULTS, "optimized.json")["clouds"], {}
    names = [n for n in PHASED if only is None or tag_of(n) in only[0].split("+")]
    jobs = [(n, str(k), dict(q, isotope="87", cloud=", ".join(n[3:].split(", ")[:2]), y=sets[n][str(k)]["y"])) for n in names for k, q in _apparatus(SCATTER_OWN_MG).items() if q["share"] >= PHASED_SHARE]

    def of(job):
        n, k, q = job

        def compute():
            r = subprocess.run([sys.executable, os.path.abspath(__file__), "phased_case"], stdout=subprocess.PIPE, text=True, cwd=HERE, env=dict(os.environ, APPARATUS_DRAW=json.dumps(q)))
            if r.returncode:
                raise RuntimeError("%s in the apparatus %s failed" % (n, k))
            return json.loads(r.stdout.strip().splitlines()[-1])
        return keep.unit(UNITS, "phases_%s_%s" % (tag_of(n), k), [q, PHASE_COUNT], compute)
    with ThreadPoolExecutor(int(os.environ.get("OWN_WORKERS", WORKERS))) as pool:
        got = list(pool.map(of, jobs))
    for (n, k, q), g in zip(jobs, got):
        v = along_the_cloud(np.array(g["n"]), np.array(g["kept"]))
        out.setdefault(n, []).append(dict(g, set=int(k), share=q["share"], low=float(np.quantile(v, 0.16)), high=float(np.quantile(v, 0.84)), least=float(v.min()), most=float(v.max())))
    for n, rows in out.items():
        print("%s, %d sets: 68 percent of the launches within %.2f to %.2f of the mean over all phases, all of them within %.2f to %.2f" % (n, len(rows), min(r["low"] for r in rows), max(r["high"] for r in rows), min(r["least"] for r in rows), max(r["most"] for r in rows)))
    O.save(RESULTS, "phases.json", dict(count=PHASE_COUNT, cloud_mm=CLOUD_MM, least_share=PHASED_SHARE, clouds=out))


LAUNCH_CLOUDS = 4                                                  # of the stage launches, the clouds of ATOMS atoms for each apparatus


def launched_case():
    """a cloud of one configuration in one apparatus when the returned light has a phase of its own between the two modes. The pairs of phases then stand for all launches of the two cooling beams"""
    from core import optima as OP
    q, name = DRAW, DRAW["cloud"]
    d1.SECULAR_MIN_MHZ = 3.0
    p, x = own_problem(name, np.array(q["y"], float), q)
    p.partners = Partners(q["partners"], q["T_uK"]) if q["partners"] else None
    s = M.evaluate([(p, x, q["share"], q["share"], q["share"])], ATOMS, "all launches %d" % q["again"], _Serial(), dict(NUMERICS, levels=24 if q["partners"] else 16), PAIRS, OP.home(name), draw=q["again"], order=q["order"])[0]
    print(json.dumps({k: float(s[k]) for k in ("n_window", "sem_window", "lost_10ms", "P0")}))


def launches(only=None):
    """the clock pair with one EOM in every apparatus at the light of the stage optimized, averaged over all launches of the two cooling beams. The stage optimized gives both beams the same profile, as for the best launch"""
    name = "87 D2 clock, EOM"
    rows, cases = O.load(RESULTS, "optimized.json")["clouds"][name], _apparatus(SCATTER_OWN_MG)
    jobs = [(str(k), dict(q, isotope="87", cloud=name[3:], y=rows[str(k)]["y"], again=i, order=100 * i + int(k))) for i in range(1, LAUNCH_CLOUDS + 1) for k, q in cases.items()]

    def of(job):
        k, q = job

        def compute():
            r = subprocess.run([sys.executable, os.path.abspath(__file__), "launched_case"], stdout=subprocess.PIPE, text=True, cwd=HERE, env=dict(os.environ, APPARATUS_DRAW=json.dumps(q)))
            if r.returncode:
                raise RuntimeError("the apparatus %s failed" % k)
            return json.loads(r.stdout.strip().splitlines()[-1])
        return keep.unit(UNITS, "launches_%s_%d" % (k, q["again"]), q, compute)
    with ThreadPoolExecutor(int(os.environ.get("OWN_WORKERS", WORKERS))) as pool:
        got = list(pool.map(of, jobs))
    clouds = {k: [g["n_window"] for (m, _), g in zip(jobs, got) if m == k] for k in map(str, cases)}
    n, same = np.array([np.mean(v) for v in clouds.values()]), np.array([rows[k]["n_window"] for k in clouds])
    print("all launches: median %.3f, 68 percent of the sets %.3f to %.3f. Equal profiles: %.3f, %.3f to %.3f" % (*np.quantile(n, (0.5, 0.16, 0.84)), *np.quantile(same, (0.5, 0.16, 0.84))))
    O.save(RESULTS, "launches.json", dict(atoms=ATOMS, clouds={name: {k: dict(n_window=float(np.mean(v)), each=v) for k, v in clouds.items()}}))


def headline():
    own = float(np.median([r["n_window"] for r in O.load(RESULTS, "optimized.json")["clouds"]["87 D2 clock, EOM"].values()]))
    O.save(RESULTS, "headline.json", dict(n_window=own, label="%s, median", start="default", what="D2 line, clock pair with one EOM, median over the apparatus with the light optimized for each of them"))


STAGES = dict(first=first, parameters=parameters, unchanged=unchanged, fields=fields, fresh=fresh, phases=phases, launches=launches, optimized=optimized, crossed=crossed, shielded=shielded, crossed_shielded=crossed_shielded, single=single, crossed_single=crossed_single, finer=finer, finer_optimized=finer_optimized, finer_shielded=finer_shielded, drives=drives, now=now, pulses=pulses, crossed_pulses=crossed_pulses, finer_pulses=finer_pulses, elsewhere_pulses=elsewhere_pulses, shared=shared, law=law, headline=headline)

if __name__ == "__main__":
    if sys.argv[1:] in (["-h"], ["--help"]):
        sys.exit(print(__doc__))
    if sys.argv[1:] in (["optimized_case"], ["pulsed_case"], ["anywhere_part"], ["unchanged_case"], ["phased_case"], ["launched_case"]):
        {"launched_case": launched_case, "phased_case": phased_case, "optimized_case": optimized_case, "pulsed_case": pulsed_case, "anywhere_part": anywhere_part, "unchanged_case": unchanged_case}[sys.argv[1]]()
        sys.exit()
    for name in sys.argv[1:] or list(STAGES):
        print(name, flush=True)
        if ":" in name:
            name, arg = name.split(":")
            STAGES[name]((arg,))
        else:
            STAGES[name]()
