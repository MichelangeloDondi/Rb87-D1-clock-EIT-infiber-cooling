"""The computations of chapter 33. Each stage writes a file in results/, which plots.py and checks.py read:

    python run.py lines      results/lines.json      the hyperfine lines of the isotope on both lines, from the center of the line of 85Rb
    python run.py vapor      results/vapor.json      the saturated absorption of a cell with natural rubidium near all these lines, and the height of every line and crossover
    python run.py tones      results/tones.json      for every pair of chapter 32 the frequency and the power of each tone under each condition
    python run.py layouts    results/layouts.json    every layout of modulators that reaches these tones, for each reference line of the laser
    python run.py plan       results/plan.json       the layout with the fewest modulators, with its drives, their noise and the powers in the fiber
    python run.py leftover   results/leftover.json   for the pairs of the D2 line the estimate of <n> when an electro-optic modulator makes the light on the lower ground level and leaves light of the laser
                                                     itself in this arm, against the drive of the modulator
    python run.py two_modulators results/two_modulators.json the estimate for the pairs of the D2 line when two electro-optic modulators make the tones, one for each beam, with all their further lines
    python run.py mirrored   results/mirrored.json   for the same pairs the estimate when a surface sends a part of one tone back along the fiber at its own frequency
    python run.py leak       results/leak.json       for the same pairs the estimate when light of the laser itself, at its reference line, reaches the fiber
    python run.py clouds     results/clouds.json     clouds with and without this light, which test the estimate
    python run.py guarded    results/guarded.json    the layout whose laser stands where this light hardly matters
    python run.py collisions results/collisions.json the collisions of an atom with one partner in its site for both isotopes, and the axial levels after one
    python run.py alike      results/alike.json      every pair of both isotopes on both lines with four free tones and the shifting tone of chapter 34, each searched from the same kinds of starts: in pure
                                                     light, at 20 and 10 dB, and with the partners that the same vapor gives each isotope
    python run.py scattered  the same pairs in a field that scatters by 10 mG from run to run, searched from the settings of alike and added to its rows
    python run.py followed   the same pairs at 10 dB from their settings at 20 dB, through ratios between the two
    python run.py lined      the stretched pair of 85Rb on the D2 line in impure light with a weak line as its fifth tone
    python run.py fields     results/fields.json     the estimate of the same pairs when the field errs and every tone stays
    python run.py vapors     results/vapors.json     the moving clouds of the best pairs of alike.json
    python run.py several    results/several.json    the stretched pair of 85Rb on the D2 line with its four tones alone, at four purities and in four scatters of the field, each with settings and moving clouds of its own
    python run.py weak       results/weak.json       the pairs of the D2 line with the same four tones in fields up to 5 G, at the same purities: the estimate of every pair, and the moving clouds of the best one of each isotope
    python run.py headline   results/headline.json   the cloud of chapter 32 that these tones cool, for the first page

The isotope is a value of config.py, set here before core is loaded: RUN_ISOTOPE = 85 or 87 (default). Without a stage every stage runs for both isotopes. The stages leftover, mirrored and leak take ten minutes on ten
processes (RUN_WORKERS), and layouts takes two minutes on one."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import subprocess
import sys
from dataclasses import replace
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
import config                                                      # noqa: E402
ISOTOPE = os.environ.get("RUN_ISOTOPE", "87")
config.ISOTOPE = int(ISOTOPE)
import numpy as np                                                 # noqa: E402
from scipy.optimize import brentq                                  # noqa: E402
from core import aom, free as F, keep, optimize as O, trap         # noqa: E402

RESULTS, UNITS, TONES = os.path.join(HERE, "results"), os.path.join(HERE, "units"), os.path.join(os.path.dirname(HERE), "32_free_tones", "results")
WORKERS = int(os.environ.get("RUN_WORKERS", "10"))
SCHEMES = {"clock 2": F.clock(2), "clock 1": F.clock(1), "stretched": F.stretched()}
LEVEL = {"control": 2, "F = 2 repumper": 2, "probe": 1, "dark-state pump": 1}          # the ground level of the line of each tone, by its label


PAIRS = ("D2 stretched", "D2 clock 2", "D2 clock 1", "D1 stretched", "D1 clock 2", "D1 clock 1")


def save(name, out):
    """writes the part of this isotope into results/NAME beside that of the other"""
    before = O.load(RESULTS, name) if os.path.exists(os.path.join(RESULTS, name)) else {}
    O.save(RESULTS, name, {**before, ISOTOPE: out})


def rows_of():
    """{pair: rows with its settings of the four tones for one atom in a site, that of pure light first}: those of the stage alike, or of chapter 32 where alike has not run"""
    out = {case: rows for case, rows in O.load(TONES, "conditions.json")[ISOTOPE].items()}
    for case in PAIRS:
        path = "alike_%s_%s.json" % (ISOTOPE, case.replace(" ", "_"))
        found = O.load(RESULTS, path)["rows"] if os.path.exists(os.path.join(RESULTS, path)) else (O.load(RESULTS, "alike.json").get(ISOTOPE, {}).get(case, {}).get("rows", []) if os.path.exists(os.path.join(RESULTS, "alike.json")) else [])
        if found:
            out[case] = [dict(start="default", extinction_dB=r["extinction_dB"], scatter_mG=r.get("scatter_mG", 0.0), x=r["x"][:9]) for r in found if not r["partners"]]
    return out


FRAME_MHZ = {"85": {"D1": 0.0, "D2": 0.0}, "87": {"D1": 77.583, "D2": 78.095}}          # the center of the line of the isotope from that of 85Rb (D. A. Steck)


def lines():
    save("lines.json", {line: dict(center_THz=aom.center_THz(line), lines=[dict(F=F, excited=list(e), MHz=f + FRAME_MHZ[ISOTOPE][line]) for (F, e), f in sorted(aom.lines(line).items(), key=lambda q: q[1])]) for line in ("D1", "D2")})
    print(ISOTOPE, {line: len(aom.lines(line)) for line in ("D1", "D2")}, flush=True)


GRID_MHZ, SATURATION = {"D2": (-3110.0, 4910.0), "D1": (-3900.0, 5600.0)}, 1.0          # the range of the spectra from the center of the line of 85Rb, and the intensity of the pump over the saturation intensity


PUMPS, CLOSED = tuple(float("%.3g" % 10 ** (-1 + k / 6)) for k in range(13)), {"85": (3, (4,)), "87": (2, (3,))}          # the intensities of the pump of the test, over the saturation intensity, and the closed line of each isotope


def heights_(line, saturation, crossed):
    """how high each line and crossover of the vapor stands above its surroundings, over the largest absorption without the pump, in the order of core.vapor.features"""
    from core import vapor
    at = np.array([q[3] for q in vapor.features(line)])
    x, y = vapor.absorption((at[:, None] + np.array([-14.0, 0.0, 14.0])).ravel(), line, saturation, crossed=crossed)
    s = np.reshape(x - y, (-1, 3))
    return s[:, 1] - 0.5 * (s[:, 0] + s[:, 2])


def pumps():
    """[(intensity of the pump, crossed polarizations, height of the closed line of 85Rb and of 87Rb, that of the strongest signal)] on the D2 line"""
    from core import vapor
    found = [(q[0], (q[1], q[2])) for q in vapor.features("D2")]
    out = []
    for saturation in PUMPS:
        for crossed in (True, False):
            h = heights_("D2", saturation, crossed)
            out.append(dict(saturation=saturation, crossed=crossed, strongest=float(h.max()), **{iso: float(h[found.index((iso, q))]) for iso, q in CLOSED.items()}))
    return out


def spectrum():
    """the absorption of the cell on both lines, finer near the hyperfine lines, for crossed polarizations of the pump and the probe, the height of each line and crossover for crossed and for parallel polarizations, and that
    of the closed lines with other pumps"""
    from core import vapor
    out = {}
    for line, (a, b) in GRID_MHZ.items():
        found = vapor.features(line)
        at = np.array([q[3] for q in found])
        grid = np.unique(np.round(np.concatenate([np.arange(a, b, 10.0)] + [f + np.arange(-150.0, 151.0, 3.0) for f in at] + [f + np.arange(-14.0, 14.5, 1.0) for f in at]), 1))
        bare, pumped = vapor.absorption(grid, line, SATURATION, crossed=True)
        heights = {name: (lambda h: h / h.max())(heights_(line, SATURATION, crossed)) for name, crossed in (("height", True), ("parallel", False))}          # relative to the highest one
        out[line] = dict(MHz=grid.tolist(), bare=np.round(bare, 5).tolist(), pumped=np.round(pumped, 5).tolist(),
                         features=[dict(isotope=q[0], F=q[1], excited=list(q[2]), MHz=q[3], **{k: float(v[n]) for k, v in heights.items()}) for n, q in enumerate(found)])
        print(line, {"%sRb F=%d->%s" % (q["isotope"], q["F"], "+".join(map(str, q["excited"]))): round(q["height"], 2) for q in out[line]["features"] if q["height"] > 0.2}, flush=True)
    O.save(RESULTS, "vapor.json", dict(saturation=SATURATION, lines=out, pumps=pumps()))


SIDE = {"control": "lower", "F = 2 repumper": "lower", "probe": "upper", "dark-state pump": "upper"}          # the arm of each tone: the lines of the upper ground level have the lower frequencies


def tones():
    """the frequencies, from the center of the line of 85Rb, and the powers of the four tones of every pair (rows_of) in pure light, at 20 and 10 dB and in a field that scatters"""
    out = {}
    for case, rows in rows_of().items():
        line, name = case.split(" ", 1)
        out[case] = []
        for r in rows:
            fixed = F.FreeProblem(SCHEMES[name], line).settings(r["x"]).fixed
            out[case].append(dict(start=r["start"], extinction_dB=r["extinction_dB"], scatter_mG=r["scatter_mG"], tones={t.name: dict(MHz=t.f_MHz + FRAME_MHZ[ISOTOPE][line], q=t.q, end=t.direction, power_nW=1e9 * aom.power_W(line, t.rabi0_MHz)) for t in fixed},
                                  ratio=10 ** r["x"][1], bright_kHz=trap.axial_frequency_kHz() + r["x"][2]))
    save("tones.json", out)
    print(ISOTOPE, {k: len(v) for k, v in out.items()}, flush=True)


REACHED = lambda q: q["power_nW"] > 0.005                          # a tone weaker than this may stay at the drive of the other conditions
LEAST = 0.2                                                        # the height of a reference over that of the highest line of the cell


def reached(rows, name):
    """the frequencies that the modulator of a tone has to reach for one pair"""
    return [r["tones"][name]["MHz"] for r in rows if REACHED(r["tones"][name]) and (r["extinction_dB"] or 99.0) >= 20.0]


def layouts():
    """the layouts for each pair alone, and for the pairs of the isotope on one line together, whose tones share their modulators"""
    q, out = O.load(RESULTS, "tones.json")[ISOTOPE], {}
    heights = {line: {"%s %d %s" % (v["isotope"], v["F"], "+".join(map(str, v["excited"]))): v["height"] for v in s["features"]} for line, s in O.load(RESULTS, "vapor.json")["lines"].items()}
    for line in ("D2", "D1"):
        cases = [c for c in q if c.startswith(line) and (c != line + " clock 1")]
        for group in [(c,) for c in cases] + ([tuple(cases)] if len(cases) > 1 else []):
            wanted = {name: (SIDE[name], [reached(q[c], name) for c in group]) for name in SIDE}
            found = aom.layouts(wanted, line, heights[line], LEAST, classes=aom.CLASSES if line == "D2" else aom.FAR_CLASSES)
            best = {}
            for v in found:                                         # the best layout of each reference, with and without a modulator in front of the cell
                best.setdefault((v["isotope"], v["F"], tuple(v["excited"]), v["cell_passes"] > 0), v)
            out[" and ".join(group)] = dict(cases=list(group), found=len(found), best=list(best.values()))
            print("%sRb %s: %d layouts" % (ISOTOPE, " and ".join(group), len(found)), flush=True)
            for v in list(best.values())[:4]:
                print("   %sRb F = %d -> %s (%.2f)%s, arms %s, %d modulators, %s" % (v["isotope"], v["F"], "+".join(map(str, v["excited"])), v["strength"], ", cell %+.0f MHz" % v["cell_MHz"] if v["cell_passes"] else "",
                      {s: "%+d x %s" % (v[s]["sign"] * v[s]["passes"], np.round(v[s]["drives"]).tolist()) for s in ("lower", "upper")}, v["modulators"], v["ways"]), flush=True)
    save("layouts.json", out)


def plan():
    """for every pair the layout with the fewest modulators, that of both pairs together where one serves them"""
    q, found, out = O.load(RESULTS, "tones.json")[ISOTOPE], O.load(RESULTS, "layouts.json")[ISOTOPE], {}
    for v in sorted(found.values(), key=lambda v: len(v["cases"])):          # the layout for several pairs last, which replaces those of single pairs when it takes no more modulators
        if not v["best"]:
            continue
        best = v["best"][0]
        for k, case in enumerate(v["cases"]):
            if case in out and out[case]["modulators"] < best["modulators"]:
                continue
            row = q[case][0]
            out[case] = aom.built(best, k, {n: t["MHz"] for n, t in row["tones"].items()}, SIDE)
            for n, t in row["tones"].items():
                out[case]["tones"][n].update({key: t[key] for key in ("q", "end", "power_nW")})
            out[case].update(noise_dB=aom.noise_dB(out[case]), ratio=row["ratio"], bright_kHz=row["bright_kHz"], shared=len(v["cases"]) > 1)
    save("plan.json", out)
    for case, p in out.items():
        print("%sRb %s: laser at %.1f MHz, lock on" % (ISOTOPE, case, p["laser"]), p["lock"], {s: (g["sign"] * g["passes"], round(g["drive"], 1)) for s, g in p["gigahertz"].items()},
              {n: "%+d x %.1f" % (r["order"] * r["passes"], r["drive"]) for n, r in p["tones"].items()}, "noise %.1f dB" % p["noise_dB"], flush=True)


LEAKED = tuple(float("%.4g" % 10 ** (-6 + 0.5 * k)) for k in range(9))          # the power of the light of the laser in the fiber over that of the control
SHARE, AROUND_MHZ = 1e-3, {"85": (-300, 201), "87": (-560, 201)}     # the share for the scan of the frequency of the laser, and its range from the closed line, in steps of 4 MHz


class Leaking(F.FreeProblem):
    """the problem of a pair with light of the laser itself in the fiber"""

    def settings(self, x):
        s = super().settings(x)
        control = next(t for t in s.fixed if t.name == "control")
        return replace(s, fixed=s.fixed + (replace(control, name="laser", f_MHz=self.laser_MHz, q=self.turn, direction=self.end, rabi0_MHz=control.rabi0_MHz * np.sqrt(self.share)),))


def _leak(job):
    from core.level_rates import Estimate
    name, x, laser, share, turn, end = job
    p = Leaking(SCHEMES[name], "D2") if share else F.FreeProblem(SCHEMES[name], "D2")
    p.laser_MHz, p.share, p.turn, p.end = laser, share, turn, end
    try:
        return min(float(Estimate(p, x).mean()), 5.0)
    except (ValueError, np.linalg.LinAlgError):
        return float("nan")


def leak():
    """the worst of both polarizations and directions of the leaking light: at the line of the plan against its power, and at a fixed power against the frequency of the laser from the closed line"""
    plans, out, ways = O.load(RESULTS, "plan.json")[ISOTOPE], {}, [(turn, end) for turn in (1, -1) for end in (1, -1)]
    closed = max((f for (g, e), f in aom.lines("D2").items() if g == 2 + F.K and len(e) == 1))          # from the center of the line of the isotope
    scan = [int(f) for f in range(*AROUND_MHZ[ISOTOPE], 4)]
    with Pool(WORKERS) as pool:
        for case, rows in rows_of().items():
            line, name = case.split(" ", 1)
            if line != "D2" or case not in plans:
                continue
            x, laser = rows[0]["x"], plans[case]["laser"] - FRAME_MHZ[ISOTOPE]["D2"]
            jobs = [(name, x, laser, 0.0, 0, 0)] + [(name, x, laser, s, *w) for s in LEAKED for w in ways] + [(name, x, closed + f, SHARE, *w) for f in scan for w in ways]
            n = keep.unit(UNITS, "leak_%s_%s" % (ISOTOPE, name.replace(" ", "")), [x, laser, LEAKED, SHARE, scan], lambda: pool.map(_leak, jobs, chunksize=1))
            k = 1 + len(ways) * len(LEAKED)
            out[case] = dict(alone=n[0], laser_MHz=laser - closed, worst=np.nanmax(np.reshape(n[1:k], (-1, 4)), axis=1).tolist(), scan=np.nanmax(np.reshape(n[k:], (-1, 4)), axis=1).tolist())
            print(ISOTOPE, case, "%.5f alone, with the laser" % n[0], np.round(out[case]["worst"], 5).tolist(), flush=True)
    save("leak.json", dict(shares=LEAKED, share=SHARE, MHz=scan, cases=out))


CLOUDS, COUNT = 4, 1100                                            # the clouds of the test and their atoms


def _cloud(job):
    from core import ensemble as EN
    from core.lattices import Serial
    name, x, laser, share, turn, end, k = job

    def compute():
        p = Leaking(SCHEMES[name], "D2") if share else F.FreeProblem(SCHEMES[name], "D2")
        p.laser_MHz, p.share, p.turn, p.end = laser, share, turn, end
        s = EN.evaluate(p, [x], COUNT, "light of the laser %d" % k, Serial(), state=SCHEMES[name].probe, numerics=dict(EN.FAST_TENSOR, batch=10 * COUNT))[0]
        return {n: float(s[n]) for n in ("n_window", "sem_window", "n_10ms", "lost_10ms", "photons")}
    return keep.unit(UNITS, "cloud_%s_%s_%d_%d" % (ISOTOPE, name.replace(" ", ""), share > 0, k), [*job, COUNT], compute)


def clouds():
    """the clouds of each pair of the D2 line with the four tones alone and with light of the laser at SHARE of the control beside them, on the same atoms, in the polarization and the direction that raise the estimate most"""
    plans, out, jobs = O.load(RESULTS, "plan.json")[ISOTOPE], {}, []
    with Pool(WORKERS) as pool:
        for case, rows in rows_of().items():
            line, name = case.split(" ", 1)
            if line != "D2" or case not in plans:
                continue
            x, laser = rows[0]["x"], plans[case]["laser"] - FRAME_MHZ[ISOTOPE]["D2"]
            ways = [(turn, end) for turn in (1, -1) for end in (1, -1)]
            n = pool.map(_leak, [(name, x, laser, 0.0, 0, 0)] + [(name, x, laser, SHARE, *w) for w in ways], chunksize=1)
            turn, end = ways[int(np.argmax(n[1:]))]
            out[case] = dict(turn=turn, end=end, estimate=[n[0], max(n[1:])])
            jobs += [(case, share, (name, x, laser, share, turn, end, k)) for k in range(CLOUDS) for share in (0.0, SHARE)]
        got = pool.map(_cloud, [j for _, _, j in jobs], chunksize=1)
    for case, q in out.items():
        q.update({key: [g for g, (c, s, _) in zip(got, jobs) if c == case and s == share] for key, share in (("alone", 0.0), ("beside", SHARE))})
        a, b = [np.array([g["n_window"] for g in q[key]]) for key in ("alone", "beside")]
        q.update(rise=float(b.mean() / a.mean() - 1), rise_error=float(np.std(b - a, ddof=1) / np.sqrt(len(a)) / a.mean()))
        print("%sRb %s: %.5f alone and %.5f with the light of the laser, a rise by %.3f +- %.3f, %.3f in the estimate" % (ISOTOPE, case, a.mean(), b.mean(), q["rise"], q["rise_error"], q["estimate"][1] / q["estimate"][0] - 1), flush=True)
    save("clouds.json", out)


HARMLESS = 1.02                                                    # the estimate with the light of the laser at SHARE of the control over that without it


def guarded():
    """for each pair of the isotope on the D2 line the layout with the fewest modulators whose laser stands where its own light in the fiber hardly matters (the scan of the stage leak)"""
    q, scan, out = O.load(RESULTS, "tones.json")[ISOTOPE], O.load(RESULTS, "leak.json")[ISOTOPE], {}
    closed = next(v["MHz"] for v in O.load(RESULTS, "lines.json")[ISOTOPE]["D2"]["lines"] if v["F"] == 2 + F.K and v["excited"] == [3 + F.K])
    heights = {"%s %d %s" % (v["isotope"], v["F"], "+".join(map(str, v["excited"]))): v["height"] for v in O.load(RESULTS, "vapor.json")["lines"]["D2"]["features"]}
    for case, c in scan["cases"].items():
        rise = lambda L: np.interp(L - closed, scan["MHz"], np.array(c["scan"]) / c["alone"], left=np.inf, right=np.inf)
        found = aom.layouts({name: (SIDE[name], [reached(q[case], name)]) for name in SIDE}, "D2", heights, LEAST, allowed=lambda L: rise(L) < HARMLESS)
        if found:
            p = aom.built(found[0], 0, {n: t["MHz"] for n, t in q[case][0]["tones"].items()}, SIDE)
            out[case] = dict(p, below_MHz=closed - p["laser"], rise=float(rise(p["laser"])) - 1)
            print(ISOTOPE, case, "laser %.0f MHz below the closed transition, %d modulators," % (closed - p["laser"], p["modulators"]), p["lock"], "cell %+.0f MHz" % p["cell_MHz"],
                  {n: "%+d x %.1f" % (r["order"] * r["passes"], r["drive"]) for n, r in p["tones"].items()}, {s: (g["sign"] * g["passes"], g["drive"]) for s, g in p["gigahertz"].items()}, flush=True)
    save("guarded.json", out)


OFFSETS_MHZ, LEFT_dB = tuple(sorted({*range(-300, 301, 10), *range(-290, -198, 2), *range(-10, 71, 2)})), (0.0, 10.0)      # the drive of the electro-optic modulator over the ground splitting, and the light of the laser left in its arm below the sideband


class Leftover(F.FreeProblem):
    """the problem of a pair whose tones on the lower ground level come from the first sideband of an electro-optic modulator. Each of them carries the light of the laser itself, which lies the drive of the
    modulator below it and thus near the lines of the upper ground level. The other sidebands lie gigahertz from every line"""

    def settings(self, x):
        s = super().settings(x)
        return replace(s, fixed=s.fixed + tuple(replace(t, name="laser beside the " + t.name, f_MHz=t.f_MHz - self.drive_MHz, rabi0_MHz=t.rabi0_MHz * 10 ** (-self.left_dB / 20)) for t in s.fixed if LEVEL[t.name] == 1))


def _leftover(job):
    from core.level_rates import Estimate
    name, x, drive, left = job
    p = Leftover(SCHEMES[name], "D2") if left is not None else F.FreeProblem(SCHEMES[name], "D2")
    p.drive_MHz, p.left_dB = drive, left
    return Estimate(p, x).mean()


def leftover():
    q, out = aom.lines("D2"), {}
    splitting = q[1 + F.K, (1 + F.K,)] - q[2 + F.K, (1 + F.K,)]
    with Pool(WORKERS) as pool:
        for case, rows in rows_of().items():
            line, name = case.split(" ", 1)
            if line != "D2":
                continue
            x = rows[0]["x"]
            jobs = [(name, x, None, None)] + [(name, x, splitting + f, dB) for dB in LEFT_dB for f in OFFSETS_MHZ]
            n = keep.unit(UNITS, "leftover_%s_%s" % (ISOTOPE, name.replace(" ", "")), [x, OFFSETS_MHZ, LEFT_dB], lambda: pool.map(_leftover, jobs, chunksize=1))
            out[case] = dict(alone=n[0], n={"%g" % dB: n[1 + k * len(OFFSETS_MHZ):1 + (k + 1) * len(OFFSETS_MHZ)] for k, dB in enumerate(LEFT_dB)})
            print(ISOTOPE, case, "%.5f alone," % n[0], {dB: (round(min(v), 5), round(max(v), 5)) for dB, v in out[case]["n"].items()}, flush=True)
    save("leftover.json", dict(offsets_MHz=OFFSETS_MHZ, splitting_MHz=splitting, cases=out))


class TwoModulators(F.FreeProblem):
    """the problem of a pair whose tones come from two electro-optic modulators, one for each beam, with every further line of both. In each beam the tone on the upper ground level is the carrier and that on the lower one the
    first sideband. A beam without a tone of its own polarization on the upper level leaves its carrier PARKED_MHZ below the lines, by the drive of its modulator, with the index PARKED_INDEX"""
    ORDERS, PARKED_MHZ, PARKED_INDEX = (-2, -1, 2), 1500.0, 1.0

    def settings(self, x):
        from scipy.special import jv
        s = super().settings(x)
        self.comb, more = [], []
        beams = {(t.direction, t.q) for t in s.fixed if t.name in LEVEL}
        for direction, q in sorted(beams):
            mine = {LEVEL[t.name]: t for t in s.fixed if t.name in LEVEL and (t.direction, t.q) == (direction, q)}
            if 1 not in mine:                                      # light of the laser with an AOM alone
                continue
            top = mine[1]
            if 2 in mine:
                carrier = mine[2]
                index = brentq(lambda b: jv(1, b) / jv(0, b) - abs(top.rabi0_MHz / carrier.rabi0_MHz), 1e-9, 2.4)
            else:
                index = self.PARKED_INDEX
                carrier = replace(top, name="parked carrier", f_MHz=top.f_MHz - self.splitting_MHz - self.PARKED_MHZ, rabi0_MHz=top.rabi0_MHz * jv(0, index) / jv(1, index))
                more.append(carrier)
            drive = top.f_MHz - carrier.f_MHz
            more += [replace(carrier, name="line %+d of the %s" % (n, carrier.name), f_MHz=carrier.f_MHz + n * drive, rabi0_MHz=abs(carrier.rabi0_MHz * jv(n, index) / jv(0, index))) for n in self.ORDERS]
            self.comb.append(dict(direction=direction, drive_MHz=float(drive), index=float(index), carrier=carrier.name, carrier_MHz=float(carrier.f_MHz), sideband=top.name))
        return replace(s, fixed=s.fixed + tuple(more))


def two_modulators():
    """<n> of the pairs of the D2 line at their settings of chapter 14 when two electro-optic modulators make the tones, one for each beam, over the estimate of the tones alone, with the drives and the indices of both, and in pure
    light every line at the atoms with its frequency and its Rabi frequency"""
    from core import optima as OP
    from core.level_rates import Estimate
    if ISOTOPE != "87":                                            # AOMs alone reach the tones of 85Rb with less
        return
    q, rows = aom.lines("D2"), O.load(os.path.join(os.path.dirname(HERE), "14_polarization", "results"), "equal.json")["rows"]
    splitting, out = q[1 + F.K, (1 + F.K,)] - q[2 + F.K, (1 + F.K,)], []
    for name in ("D2 clock, AOMs", "D2 stretched, AOMs"):
        for r in (r for r in rows if r["name"] == name and r["extinction_dB"] in (None, 20.0, 10.0)):
            n, dB = {False: [], True: []}, r["extinction_dB"]
            for phase in (0.0,) if dB is None else (0.0, 180.0):
                for whole in n:
                    p = (TwoModulators if whole else F.FreeProblem)(OP.scheme(name), "D2", extinction_dB=dB, phase_deg=phase)
                    p.splitting_MHz = float(splitting)
                    n[whole].append(Estimate(p, np.array(OP.whole(name, r["y"]))).mean())
            out.append(dict(name=name, extinction_dB=dB, alone=float(np.mean(n[False])), modulators=float(np.mean(n[True])), comb=p.comb))
            if dB is None:
                s = p.settings(np.array(OP.whole(name, r["y"])))
                out[-1]["lines"] = [dict(name=t.name, direction=t.direction, q=t.q, f_MHz=float(t.f_MHz), rabi0_MHz=float(abs(t.rabi0_MHz))) for t in s.fixed]
            print(name, dB, "%.5f from the tones alone, %.5f with two modulators," % (out[-1]["alone"], out[-1]["modulators"]), [(c["sideband"], round(c["drive_MHz"], 1), round(c["index"], 3), round(c["carrier_MHz"], 1)) for c in p.comb], flush=True)
    save("two_modulators.json", out)


SENT_BACK, PHASES = tuple(float("%.4g" % 10 ** (-4 + 0.25 * k)) for k in range(9)), 6                 # the share of the power of a tone that runs back, and the phases of its standing wave at the center of a site, evenly over a turn


class Mirrored(F.FreeProblem):
    """the problem of a pair with a part of the light of the tone named that runs back at its own frequency"""

    def settings(self, x):
        s = super().settings(x)
        return replace(s, fixed=tuple(replace(t, reflected=self.amplitude) if t.name == self.tone else t for t in s.fixed))


def _mirrored(job):
    from core.level_rates import Estimate
    name, x, tone, share, k = job
    p = Mirrored(SCHEMES[name], "D2")
    p.tone, p.amplitude = tone, complex(np.sqrt(share) * np.exp(2j * np.pi * (k + 0.5) / PHASES))
    return Estimate(p, x).mean()


def mirrored():
    out = {}
    with Pool(WORKERS) as pool:
        for case, rows in rows_of().items():
            line, name = case.split(" ", 1)
            if line != "D2":
                continue
            x, tones = rows[0]["x"], ("control", "F = 2 repumper", "probe", "dark-state pump")
            jobs = [(name, x, "none", 0.0, 0)] + [(name, x, t, s, k) for t in tones for s in SENT_BACK for k in range(PHASES)]
            n = keep.unit(UNITS, "mirrored_%s_%s" % (ISOTOPE, name.replace(" ", "")), [x, SENT_BACK, PHASES], lambda: pool.map(_mirrored, jobs, chunksize=1))
            each = np.reshape(n[1:], (len(tones), len(SENT_BACK), PHASES))
            out[case] = dict(alone=n[0], n={t: each[i].mean(axis=1).tolist() for i, t in enumerate(tones)}, worst={t: each[i].max(axis=1).tolist() for i, t in enumerate(tones)})
            print(ISOTOPE, case, "%.5f alone," % n[0], {t: np.round(v, 5).tolist() for t, v in out[case]["n"].items()}, flush=True)
    save("mirrored.json", dict(shares=SENT_BACK, phases=PHASES, cases=out))


# both isotopes from the same vapor ---------------------------------------------------------------------------------------------------------------------------
ABUNDANCE = {"87": 0.2783, "85": 0.7217}                           # of natural rubidium
MORE = ABUNDANCE["85"] / ABUNDANCE["87"]                                   # atoms of 85Rb for each atom of 87Rb from the same vapor
PARTNERS = {"87": (1.4, 14.0), "85": (1.4, 14.0, round(1.4 * MORE, 2), round(14.0 * MORE, 1))}          # of an atom in its site: with 1e4 and 1e5 atoms, and for 85Rb also in the clouds that the vapor of these numbers of 87Rb gives
SHARED_LEVELS = 24                                                 # the axial levels of clouds with partners (chapter 23)
FIELD_G, BELOW_NEXT = 50.0, {"87": {1: 120.0, 2: 200.0}, "85": {1: 50.0, 2: 95.0}}          # the largest field, and the largest detuning (MHz) of the control on the D2 line, where the next excited hyperfine level lies above (chapter 32)
OFF, TONES_FAR = [-1500.0, -2.0], ([-600.0, 1.6], [-1500.0, 2.0], [-300.0, 1.3], [-600.0, -2.0])          # the shifting tone without power, and first guesses of its detuning (MHz) and of the logarithm of its Rabi frequency
DRAWN, DEEP = 192, 5                                               # the random starts of a search, and the starts from which it descends


class Workers:
    """a pool of processes that raises an error when one of them is killed, where multiprocessing.Pool would wait for it without end"""

    def __init__(self, count):
        from concurrent.futures import ProcessPoolExecutor
        self.executor, self._processes = ProcessPoolExecutor(count), count

    def map(self, function, jobs, chunksize=1):
        return list(self.executor.map(function, jobs, chunksize=chunksize))

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.executor.shutdown(cancel_futures=True)


def struck(partners):
    """the collisions of a cold atom with its partners, for the estimate: their number in each us, and the shares of the axial levels after one"""
    q = O.load(RESULTS, "collisions.json")[ISOTOPE]
    return (1e-3 * partners * q["per_ms"], tuple(q["after"])) if partners else None


def collisions():
    """the collisions of an atom of the cloud with one partner in a millisecond, and the shares of the axial levels after one of an atom in n = 0"""
    from core import collisions as CO
    after, E = CO.quanta(), [20.0, 50.0, 100.0, 200.0, 300.0, 400.0, 600.0, 800.0]
    out = dict(per_ms=CO.met(), density_um3=CO.met(rounds=0), after=after.tolist(), mean_quanta=float(after @ np.arange(len(after))), energies_uK=E, cross_section_um2=CO.cross_section_um2(np.array(E)).tolist())
    print(ISOTOPE, {k: v if not isinstance(v, list) else np.round(v[:8], 5).tolist() for k, v in out.items()}, flush=True)
    save("collisions.json", out)


def cases_of():
    """the conditions of a pair, each with the partners of an atom"""
    return [(0.0, F.Condition()), (0.0, F.Condition(extinction_dB=20.0)), (0.0, F.Condition(extinction_dB=10.0))] + [(n, F.Condition(struck=struck(n))) for n in PARTNERS[ISOTOPE]]


def box(case):
    """(scheme, line, lower, upper) of the search of a pair"""
    line, name = case.split(" ", 1)
    scheme = F.shifted(SCHEMES[name])
    p = F.FreeProblem(scheme, line)
    lower, upper = np.array(p.lower, float), np.array(p.upper, float)
    if line == "D2":
        upper[0] = np.log10(BELOW_NEXT[ISOTOPE][SCHEMES[name].excited[0]])
    lower[4], upper[4] = -FIELD_G, FIELD_G
    return scheme, line, lower, upper


def known_settings(case):
    """the settings that earlier chapters found for this pair of either isotope, with the shifting tone off or at one of its first guesses"""
    base, there = [], lambda chapter, file: O.load(os.path.join(os.path.dirname(HERE), chapter, "results"), file)
    for q in there("32_free_tones", "clouds.json").values():
        base += [r["x"] for r in q.get(case, [])]
    for q in there("32_free_tones", "searches.json").values():
        base += [q[case]["x"]] if case in q else []
    out = [list(x) + OFF for x in base] + [list(x) + t for x in base[:4] for t in TONES_FAR]
    label = {"clock 2": "F'2", "stretched": "stretched"}.get(case.split(" ", 1)[1])
    for q in there("34_cooling_channels", "shifting.json").values():
        out += [r["x"] for r in q.get("%s %s one" % (case.split(" ")[0], label), {}).values() if len(r["x"]) == 11]
    return out + MORE_STARTS.get(case, [])


MORE_STARTS = {"D2 stretched": [[1.38, -1.12, 68.0, -52.0, b, -20.0, -0.86, d, 0.0] + OFF for b in (-50.0, 50.0) for d in (-60.0, 0.0, 60.0)], "D1 stretched": [[1.73, -1.05, -131.5, -144.6, 50.0, -10.5, 0.035, -9.9, 0.026] + OFF]}


def drawn(lower, upper, seed):
    """random starts over the part of the box in which the narrow resonance can meet the sideband"""
    from scipy.stats import qmc
    a, b = lower.copy(), upper.copy()
    a[0], b[0], a[1], b[1], a[2], b[2], a[3], b[3] = 1.3, min(2.2, upper[0]), -1.5, -0.6, -150.0, 250.0, -160.0, 100.0
    a[5:9], b[5:9] = [-80.0, -1.0, -120.0, -0.6], [80.0, 1.0, 120.0, 1.3]
    a[9:], b[9:] = [-3000.0, -2.0], [-200.0, 2.2]
    return (a + qmc.LatinHypercube(len(a), seed=seed).random(DRAWN) * (b - a)).tolist()


def alike(only=None):
    """each pair of PAIRS in turn: a search in pure light that descends from the best of the settings of the earlier chapters and of random ones, then one for every other condition from all the settings found so
    far, and again until no setting of another condition lowers one of them"""
    from core.search import descent, evolution
    for case in [c for c in PAIRS if only in (None, c)]:
        scheme, line, lower, upper = box(case)
        steps, tag = np.array(F.FreeProblem(scheme, line).steps, float), "%s_%s" % (ISOTOPE, case.replace(" ", "_"))
        with Workers(WORKERS) as pool:
            f = lambda c: (lambda X: np.log(F.estimates(pool, scheme, line, c, [np.asarray(x, float).tolist() for x in X])))

            def down(key, c, x, wide):
                """a covariance search from x and a descent after it"""
                def compute():
                    y, _, _ = evolution(f(c), x, lower, upper, population=wide[0], rounds=wide[1], width=wide[2], seed=len(key), patience=wide[3], tol=5e-3)
                    v = np.exp(f(c)([y, x]))
                    z, value, record = descent(f(c), [y, x][int(np.nanargmin(v))], lower, upper, steps, rounds=20)
                    return dict(x=z.tolist(), n=float(np.exp(value)), first=v.tolist())
                return keep.unit(UNITS, "alike_%s_%s" % (tag, key), [np.asarray(x, float).tolist(), lower.tolist(), upper.tolist(), repr(c), list(c.struck or ()), wide], compute)
            conditions, best = cases_of(), []
            X = [np.clip(x, lower, upper).tolist() for x in known_settings(case) + drawn(lower, upper, 33)]
            v = keep.unit(UNITS, "alike_%s_starts" % tag, [X], lambda: [None if not np.isfinite(q) else float(q) for q in np.exp(f(conditions[0][1])(X))])
            order, chosen = sorted((q, k) for k, q in enumerate(v) if q is not None), []
            for q, k in order:
                if len(chosen) < DEEP and all(np.max(np.abs(np.subtract(X[k], X[j])) / steps) > 4 for j in chosen):
                    chosen.append(k)
            found = [down("pure_%d" % i, conditions[0][1], X[k], (32, 60, 0.05, 15)) for i, k in enumerate(chosen)]
            print(ISOTOPE, case, "pure light from", [round(v[k], 4) for k in chosen], "to", [round(q["n"], 5) for q in found], flush=True)
            best.append(min(found, key=lambda q: q["n"]))
            for number, c in conditions[1:]:
                key = "%s_%g" % ("pure" if c.extinction_dB is None else "%gdB" % c.extinction_dB, number)
                mine = np.exp(f(c)([q["x"] for q in found + best]))
                best.append(down(key, c, (found + best)[int(np.nanargmin(mine))]["x"], (24, 30, 0.04, 10)))
                print(ISOTOPE, case, key, "%.5f" % best[-1]["n"], np.round(best[-1]["x"], 2).tolist(), flush=True)
            for turn in range(3):                                      # the settings of one condition as the start of another
                moved = False
                for k, (number, c) in enumerate(conditions):
                    mine = np.exp(f(c)([q["x"] for q in best]))
                    j = int(np.nanargmin(mine))
                    if j != k and mine[j] < 0.97 * best[k]["n"]:
                        q = down("turn%d_%d" % (turn, k), c, best[j]["x"], (24, 20, 0.03, 8))
                        if q["n"] < best[k]["n"]:
                            best[k], moved = q, True
                            print(ISOTOPE, case, "condition %d falls to %.5f from the settings of condition %d" % (k, q["n"], j), flush=True)
                if not moved:
                    break
        bound = lambda x: [n for n, a, lo, hi, s in zip(F.FreeProblem(scheme, line).names, x, lower, upper, steps) if min(a - lo, hi - a) < 0.05 * s]
        rows = [dict(extinction_dB=c.extinction_dB, partners=number, x=q["x"], n=q["n"], at_bound=bound(q["x"])) for (number, c), q in zip(conditions, best)]
        for r in rows:
            print(ISOTOPE, case, r["extinction_dB"], r["partners"], "%.5f" % r["n"], "at a bound: " + ", ".join(r["at_bound"]) if r["at_bound"] else "", flush=True)
        O.save(RESULTS, "alike_%s.json" % tag, dict(rows=rows, starts=[round(q["n"], 6) for q in found]))


SCATTER_MG = 10.0


def scattered(only=None):
    """each pair in a field that scatters from run to run by SCATTER_MG, the same for both isotopes: a search from all the settings of the pair, whose row joins the others of alike"""
    from core.search import descent
    for case in [c for c in PAIRS if only in (None, c)]:
        file, (scheme, line, lower, upper) = "alike_%s_%s.json" % (ISOTOPE, case.replace(" ", "_")), box(case)
        d, c, steps = O.load(RESULTS, file), F.Condition(scatter_mG=SCATTER_MG), np.array(F.FreeProblem(scheme, line).steps, float)
        X = [r["x"] for r in d["rows"] if not r.get("scatter_mG") and not r.get("line")]
        with Workers(WORKERS) as pool:
            f = lambda points: np.log(F.estimates(pool, scheme, line, c, [np.asarray(x, float).tolist() for x in points]))

            def compute():
                v = np.exp(f(X))
                found = [descent(f, X[k], lower, upper, steps, rounds=20) for k in np.argsort(v)[:2]]
                x, value, _ = min(found, key=lambda q: q[1])
                return dict(x=x.tolist(), n=float(np.exp(value)), first=v.tolist())
            q = keep.unit(UNITS, "alike_%s_%s_%gmG" % (ISOTOPE, case.replace(" ", "_"), SCATTER_MG), [X, repr(c)], compute)
        print(ISOTOPE, case, "%g mG: %.5f" % (SCATTER_MG, q["n"]), np.round(q["x"], 2).tolist(), flush=True)
        d["rows"] = [r for r in d["rows"] if not r.get("scatter_mG")] + [dict(extinction_dB=None, partners=0.0, scatter_mG=SCATTER_MG, x=q["x"], n=q["n"], at_bound=[])]
        O.save(RESULTS, file, d)


def followed(only=None):
    """each pair once more at 10 dB, from its settings for 20 dB (core/free.py, follow). The lower one of the two stays in the row of alike"""
    for case in [c for c in PAIRS if only in (None, c)]:
        file, (scheme, line, lower, upper) = "alike_%s_%s.json" % (ISOTOPE, case.replace(" ", "_")), box(case)
        d = O.load(RESULTS, file)
        first, last = (next(r for r in d["rows"] if r["extinction_dB"] == dB) for dB in (20.0, 10.0))
        with Workers(WORKERS) as pool:
            q = F.follow(pool, scheme, line, first["x"], lower, upper, lambda dB, inputs, compute: keep.unit(UNITS, "followed_%s_%s_%g" % (ISOTOPE, case.replace(" ", "_"), dB), inputs, compute))
        print(ISOTOPE, case, "10 dB: %.5f before, %.5f followed" % (last["n"], q["n"]), flush=True)
        if q["n"] < last["n"]:
            last.update(x=q["x"], n=q["n"], at_bound=[])
            O.save(RESULTS, file, d)


def lined(case="D2 stretched"):
    """the stretched pair of 85Rb on the D2 line in impure light with the weak line of core.free.emptied in place of the shifting tone, which ends without power on this line: the light that chapter 14 gives the same pair of
    87Rb. A row of alike takes the new settings where the estimate falls"""
    from core.optima import SOME_LINES
    from core.search import descent
    file, (_, line, lower, upper), scheme = "alike_%s_%s.json" % (ISOTOPE, case.replace(" ", "_")), box(case), F.emptied(SCHEMES[case.split(" ", 1)[1]])
    d, steps = O.load(RESULTS, file), np.array(F.FreeProblem(scheme, line).steps, float)
    lower[9:], upper[9:] = [-250.0, -3.0], [250.0, 1.0]
    X = [r["x"][:9] + some for r in d["rows"] if not r["partners"] and not r.get("scatter_mG") for some in SOME_LINES + ([-100.0, 0.0], [100.0, -0.3], [0.0, -3.0])]
    with Workers(WORKERS) as pool:
        for r in d["rows"]:
            if not r["extinction_dB"]:
                continue
            c = F.Condition(extinction_dB=r["extinction_dB"])
            f = lambda points: np.log(F.estimates(pool, scheme, line, c, [np.asarray(x, float).tolist() for x in points]))

            def compute():
                v = np.exp(f(X))
                found = [descent(f, X[k], lower, upper, steps, rounds=20) for k in np.argsort(v)[:3]]
                x, value, _ = min(found, key=lambda q: q[1])
                return dict(x=x.tolist(), n=float(np.exp(value)), first=v.tolist())
            q = keep.unit(UNITS, "lined_%s_%s_%g" % (ISOTOPE, case.replace(" ", "_"), r["extinction_dB"]), [X, repr(c)], compute)
            print(ISOTOPE, case, "%g dB: %.5f before, %.5f with a weak line" % (r["extinction_dB"], r["n"], q["n"]), np.round(q["x"], 2).tolist(), flush=True)
            if q["n"] < r["n"]:
                r.update(x=q["x"], n=q["n"], line=True, at_bound=[])
    O.save(RESULTS, file, d)


ERRORS_MG = (2.0, 3.0, 4.0, 5.0, 7.0, 10.0, 15.0, 20.0, 50.0, 100.0, 200.0, 500.0)


def _erring(job):
    from core.level_rates import Estimate
    case, x, error = job
    line, name = case.split(" ", 1)
    try:
        return min(float(Estimate(F.FreeProblem(F.shifted(SCHEMES[name]), line, field_error_G=1e-3 * error), np.array(x)).mean()), 5.0)
    except (ValueError, np.linalg.LinAlgError):
        return 5.0


def fields():
    """the estimate of the pairs of alike at their settings for pure light and a steady field when the field errs and every tone stays, over that in the right field, for the worse sign"""
    out = O.load(RESULTS, "fields.json") if os.path.exists(os.path.join(RESULTS, "fields.json")) else {}
    with Pool(WORKERS) as pool:
        for case in PAIRS:
            path = "alike_%s_%s.json" % (ISOTOPE, case.replace(" ", "_"))
            if not os.path.exists(os.path.join(RESULTS, path)):
                continue
            x = O.load(RESULTS, path)["rows"][0]["x"]
            n = pool.map(_erring, [(case, x, 0.0)] + [(case, x, s * e) for e in ERRORS_MG for s in (1, -1)], chunksize=1)
            rise = np.max(np.reshape(n[1:], (-1, 2)), axis=1) / n[0]
            out.setdefault(ISOTOPE, {})[case] = dict(errors_mG=ERRORS_MG, rise=rise.tolist())
            print(ISOTOPE, case, dict(zip(ERRORS_MG, np.round(rise, 2).tolist())), flush=True)
    O.save(RESULTS, "fields.json", out)


VAPOR_CLOUDS, VAPOR_COUNT = dict(D1=12, D2=6), 440                                # the clouds for each condition, and the atoms of each


def _vapor(job, stage="vapor"):
    from core import ensemble as EN
    from core.collisions import Partners
    from core.lattices import Serial
    case, r, phase, error, k = job
    line, name = case.split(" ", 1)
    scheme = F.emptied(SCHEMES[name]) if r.get("line") else F.shifted(SCHEMES[name])

    def compute():
        p = F.FreeProblem(scheme, line, extinction_dB=r["extinction_dB"], phase_deg=phase, field_error_G=1e-3 * error)
        if r["partners"]:
            p.partners = Partners(r["partners"])
        q = EN.evaluate(p, [r["x"]], VAPOR_COUNT, "same vapor %d" % k, Serial(), state=scheme.probe, numerics=dict(EN.FAST_TENSOR, nodes=28, levels=SHARED_LEVELS if r["partners"] else 16, batch=10 * VAPOR_COUNT))[0]
        return dict({n: float(q[n]) for n in ("n_window", "sem_window", "n_10ms", "lost_10ms", "P0", "photons")}, home=float(q["ground"]["%d,%+d" % scheme.probe]["pop"]), **{n: np.asarray(q[n], float).tolist() for n in ("times_us", "n_t")})
    key = "%s_%s_%s_%s_%g_%g_%d" % (stage, ISOTOPE, case.replace(" ", "_"), r["extinction_dB"], r["partners"], phase, k) + ("_%.1fmG" % error if error else "")
    return keep.unit(UNITS, key, [scheme.name, r["x"], r["extinction_dB"], r["partners"], phase, k] + [error] * bool(error), compute)


def vapors(only=None):
    """the moving clouds at every row of alike.json of the pairs named, D2_stretched+D1_clock_1"""
    names = [n.replace("_", " ") for n in only.replace(" ", "_").split("+")] if only else list(PAIRS)
    found = {c: O.load(RESULTS, "alike_%s_%s.json" % (ISOTOPE, c.replace(" ", "_")))["rows"] for c in names}
    errors = lambda r: [s * r["scatter_mG"] for s in (-1.0, 1.0)] if r.get("scatter_mG") else [0.0]          # the two nodes of Gauss and Hermite for a normal distribution
    jobs = [(c, r, phase, error, k) for c in names for r in found[c] for k in range(VAPOR_CLOUDS[c[:2]]) for phase in ((0.0,) if r["extinction_dB"] is None else (0.0, 180.0)) for error in errors(r)
            if (r["extinction_dB"] is None and not r.get("scatter_mG")) or k < VAPOR_CLOUDS[c[:2]] // 2]
    with Workers(WORKERS) as pool:
        got = pool.map(_vapor, jobs)
    for c in names:
        rows = []
        for r in found[c]:
            mine = [(j[4], q) for j, q in zip(jobs, got) if j[0] == c and j[1] is r]
            each = [np.mean([q["n_window"] for k2, q in mine if k2 == k]) for k in sorted({k for k, _ in mine})]          # the two phases of the ellipse, or the two errors of the field, hold the same atoms
            rows.append(dict(r, n_window=float(np.mean(each)), sem_window=float(np.std(each, ddof=1) / np.sqrt(len(each))), clouds=len(each), **{n: float(np.mean([q[n] for _, q in mine])) for n in ("lost_10ms", "P0", "photons", "home")}))
            print(ISOTOPE, c, r["extinction_dB"], r["partners"], "%.4f +- %.4f (estimate %.4f), lost %.3f" % (rows[-1]["n_window"], rows[-1]["sem_window"], r["n"], rows[-1]["lost_10ms"]), flush=True)
        O.save(RESULTS, "vapors_%s_%s.json" % (ISOTOPE, c.replace(" ", "_")), dict(rows=rows))


def joined():
    """the files of the pairs in one for each stage"""
    for stage in ("alike", "vapors"):
        out = {iso: {c: O.load(RESULTS, "%s_%s_%s.json" % (stage, iso, c.replace(" ", "_"))) for c in PAIRS if os.path.exists(os.path.join(RESULTS, "%s_%s_%s.json" % (stage, iso, c.replace(" ", "_"))))} for iso in ("87", "85")}
        O.save(RESULTS, stage + ".json", out)


SEVERAL, SEVERAL_DB, SEVERAL_MG = "D2 stretched", (None, 20.0, 15.0, 10.0), (0.0, 10.0, 20.0, 50.0)          # the pair of the stage several, its extinction ratios and the scatters of the field (mG rms)
THREE = ((-np.sqrt(3.0), 1 / 6), (0.0, 2 / 3), (np.sqrt(3.0), 1 / 6))          # the nodes of Gauss and Hermite and their weights for the searches in a field that scatters
SEVERAL_CLOUDS = {0.0: 6, 10.0: 3, 20.0: 2, 50.0: 2}               # the clouds of each part of a condition, with the same atoms in every part


def _parts(c, most=10.0):
    """(phase of the impurity in degrees, error of the field in mG, weight) of the parts of a condition, with three nodes for a scatter up to most and the five of core.free above it"""
    phases = (0.0,) if c.extinction_dB is None else (0.0, 180.0)
    return [(phase, k * c.scatter_mG, w / len(phases)) for phase in phases for k, w in ((0.0, 1.0),) * (not c.scatter_mG) or (THREE if c.scatter_mG <= most else F.NODES)]


def _several_cloud(job):
    return _vapor(job, "several_cloud")


def several(only=None):
    """a pair with its four tones alone under every condition of SEVERAL_DB and SEVERAL_MG. The descents go through the ratios in the steady field first and then in each scatter, each from the best of all the settings known, and
    again where those of another condition are lower by 2 percent. They take three nodes of the field, and the clouds five in the two larger scatters. several:searches stops before the clouds, and several:0+10 takes the scatters named alone"""
    from core.search import descent
    line, name = SEVERAL.split(" ", 1)
    scheme, problem, tag = SCHEMES[name], F.FreeProblem(SCHEMES[name], line), "%s_%s" % (ISOTOPE, SEVERAL.replace(" ", "_"))
    lower, upper, steps = (np.array(v, float)[:len(problem.names)] for v in (*box(SEVERAL)[2:], problem.steps))
    known = [r["x"][:len(steps)] for r in O.load(RESULTS, "alike_%s.json" % tag)["rows"] if not r["partners"] and not r.get("line")]
    asked = [float(v) for v in only.replace("searches", "").strip(":+").split("+") if v] if only else []
    asked = asked or list(SEVERAL_MG)
    conditions = [F.Condition(extinction_dB=dB, scatter_mG=mG) for mG in SEVERAL_MG if mG in asked for dB in SEVERAL_DB]
    label = lambda c: "%s_%g" % ("pure" if c.extinction_dB is None else "%g" % c.extinction_dB, c.scatter_mG)
    with Workers(WORKERS) as pool:
        def f(c):
            parts = _parts(c, np.inf)

            def values(points):
                v = pool.map(F.estimate, [(scheme, line, c, q, np.asarray(x, float).tolist()) for x in points for q in parts], chunksize=1)
                return np.log(np.reshape(v, (len(points), len(parts))) @ np.array([w for *_, w in parts]))
            return values

        def down(key, c, starts):
            def compute():
                v = np.exp(f(c)(starts))
                x, value, _ = descent(f(c), starts[int(np.nanargmin(v))], lower, upper, steps, rounds=15)
                return dict(x=x.tolist(), n=float(np.exp(value)), first=float(np.nanmin(v)))
            q = keep.unit(UNITS, "several_%s_%s" % (tag, key), [starts, repr(c)], compute)
            print(ISOTOPE, SEVERAL, key, "%.5f from %.5f" % (q["n"], q["first"]), np.round(q["x"], 2).tolist(), flush=True)
            return q
        best = []
        for c in conditions:
            best.append(down(label(c), c, known + [q["x"] for q in best]))

        def turned():
            """the settings of one condition as the start of another"""
            for turn in range(2):
                moved = False
                for k, c in enumerate(conditions):
                    v = np.exp(f(c)([q["x"] for q in best]))
                    j = int(np.nanargmin(v))
                    if j != k and v[j] < 0.98 * best[k]["n"]:
                        q = down("%s_turn%d" % (label(c), turn), c, [best[j]["x"]])
                        if q["n"] < best[k]["n"]:
                            best[k], moved = q, True
                if not moved:
                    break
            return best
        best = keep.unit(UNITS, "several_%s_best_%s" % (tag, "_".join("%g" % v for v in asked)), [[q["x"] for q in best]], turned)
        rows = [dict(extinction_dB=c.extinction_dB, scatter_mG=c.scatter_mG, partners=0.0, x=q["x"], n=q["n"]) for c, q in zip(conditions, best)]
        if only and only.startswith("searches"):
            return
        jobs = [(i, part, k) for i, c in enumerate(conditions) for k in range(SEVERAL_CLOUDS[c.scatter_mG]) for part in range(len(_parts(c)))]
        mine, parts = (int(v) for v in os.environ.get(keep.PART, "0/1").split("/"))
        got = pool.map(_several_cloud, [(SEVERAL, dict(rows[i], x=rows[i]["x"] + OFF), *_parts(conditions[i])[part][:2], k) for i, part, k in jobs][mine::parts])
    if parts > 1:
        return
    found = dict(zip(jobs, got))
    for i, c in enumerate(conditions):
        q = F.mean_cloud(_parts(c), [[found[i, part, k] for k in range(SEVERAL_CLOUDS[c.scatter_mG])] for part in range(len(_parts(c)))])
        rows[i].update({k: q[k] for k in ("n_window", "sem_window", "lost_10ms", "P0", "photons", "home", "times_us", "n_t")})
        print(ISOTOPE, SEVERAL, label(c), "%.4f +- %.4f (estimate %.4f), lost %.3f" % (q["n_window"], q["sem_window"], rows[i]["n"], q["lost_10ms"]), flush=True)
    O.save(RESULTS, "several.json", dict(isotope=ISOTOPE, pair=SEVERAL, rows=rows))


WEAK_G, WEAK_PAIRS, WEAK_CLOUDS = 5.0, ("D2 stretched", "D2 clock 2", "D2 clock 1"), 6          # the largest field of the stage weak, its pairs, and the clouds for each phase of the impurity


def weak(only=None, pair=None):
    """each pair of WEAK_PAIRS with its four tones alone in a field of at most WEAK_G. Every known setting is tried in several such fields, the descents go from the best ones, and the settings of one ratio are tried at the others.
    weak:D2_stretched searches one pair, and weak:clouds follows the moving clouds of the pair with the lowest estimate in pure light, or of the one named after it"""
    from core.search import descent
    file = lambda case: "weak_%s_%s.json" % (ISOTOPE, case.replace(" ", "_"))
    conditions = [F.Condition(extinction_dB=dB) for dB in SEVERAL_DB]
    if only == "clouds":
        rows = {c: O.load(RESULTS, file(c))["rows"] for c in WEAK_PAIRS if os.path.exists(os.path.join(RESULTS, file(c)))}
        case = pair or min(rows, key=lambda c: rows[c][0]["n"])
        jobs = [(case, dict(r, x=r["x"] + OFF), phase, 0.0, k) for r in rows[case] for phase in ((0.0,) if r["extinction_dB"] is None else (0.0, 180.0)) for k in range(WEAK_CLOUDS)]
        mine, parts = (int(v) for v in os.environ.get(keep.PART, "0/1").split("/"))
        with Workers(WORKERS) as pool:
            got = pool.map(_weak_cloud, jobs[mine::parts])
        if parts > 1:
            return
        for r, c in zip(rows[case], conditions):
            mine = [q for j, q in zip(jobs, got) if j[1]["extinction_dB"] == r["extinction_dB"]]
            q = F.mean_cloud(_parts(c), [mine[i:i + WEAK_CLOUDS] for i in range(0, len(mine), WEAK_CLOUDS)])
            r.update({k: q[k] for k in ("n_window", "sem_window", "lost_10ms", "P0", "photons", "home", "times_us", "n_t")})
            print(ISOTOPE, case, r["extinction_dB"], "%.4f +- %.4f (estimate %.4f)" % (q["n_window"], q["sem_window"], r["n"]), flush=True)
        out = O.load(RESULTS, "weak.json") if os.path.exists(os.path.join(RESULTS, "weak.json")) else {}
        out.setdefault(ISOTOPE, dict(largest_G=WEAK_G, pairs={}))["pairs"].update({c: r for c, r in rows.items() if c == case or "n_window" not in out[ISOTOPE]["pairs"].get(c, [{}])[0]})
        O.save(RESULTS, "weak.json", out)
        return
    for case in [c for c in WEAK_PAIRS if only in (None, c)]:
        line, name = case.split(" ", 1)
        scheme, problem, tag = SCHEMES[name], F.FreeProblem(SCHEMES[name], line), "%s_%s" % (ISOTOPE, case.replace(" ", "_"))
        lower, upper, steps = (np.array(v, float)[:len(problem.names)] for v in (*box(case)[2:], problem.steps))
        lower[4], upper[4] = -WEAK_G, WEAK_G
        base = [list(x[:len(steps)]) for x in known_settings(case)]
        if os.path.exists(os.path.join(RESULTS, "alike_%s.json" % tag)):
            base += [r["x"][:len(steps)] for r in O.load(RESULTS, "alike_%s.json" % tag)["rows"] if not r.get("line")]
        X = [np.clip(x[:4] + [b] + x[5:], lower, upper).tolist() for x in base for b in (x[4], -5.0, -3.2, -1.5, -0.5, 0.5, 1.5, 3.2, 5.0)]
        X = [x for i, x in enumerate(X) if x not in X[:i]]
        with Workers(WORKERS) as pool:
            f = lambda c: (lambda points: np.log(F.estimates(pool, scheme, line, c, [np.asarray(x, float).tolist() for x in points])))

            def down(key, c, x):
                def compute():
                    y, value, _ = descent(f(c), x, lower, upper, steps, rounds=15)
                    return dict(x=y.tolist(), n=float(np.exp(value)))
                q = keep.unit(UNITS, "weak_%s_%s" % (tag, key), [list(x), repr(c), WEAK_G], compute)
                print(ISOTOPE, case, key, "%.5f" % q["n"], np.round(q["x"], 2).tolist(), flush=True)
                return q
            v = keep.unit(UNITS, "weak_%s_starts" % tag, [X], lambda: [None if not np.isfinite(q) else float(q) for q in np.exp(f(conditions[0])(X))])
            chosen = []
            for q, k in sorted((q, k) for k, q in enumerate(v) if q is not None):
                if len(chosen) < DEEP and all(np.max(np.abs(np.subtract(X[k], X[j])) / steps) > 4 for j in chosen):
                    chosen.append(k)
            print(ISOTOPE, case, len(X), "starts, the best", [round(v[k], 4) for k in chosen], flush=True)
            found = [down("pure_%d" % i, conditions[0], X[k]) for i, k in enumerate(chosen)]
            best = [min(found, key=lambda q: q["n"])]
            for c in conditions[1:]:
                n = np.exp(f(c)([q["x"] for q in found + best]))
                best.append(down("%gdB" % c.extinction_dB, c, (found + best)[int(np.nanargmin(n))]["x"]))
            for turn in range(2):
                moved = False
                for k, c in enumerate(conditions):
                    n = np.exp(f(c)([q["x"] for q in best]))
                    j = int(np.nanargmin(n))
                    if j != k and n[j] < 0.98 * best[k]["n"]:
                        q = down("%s_turn%d" % (c.extinction_dB, turn), c, best[j]["x"])
                        if q["n"] < best[k]["n"]:
                            best[k], moved = q, True
                if not moved:
                    break
        O.save(RESULTS, file(case), dict(rows=[dict(extinction_dB=c.extinction_dB, partners=0.0, x=q["x"], n=q["n"]) for c, q in zip(conditions, best)]))


def _weak_cloud(job):
    return _vapor(job, "weak_cloud")


def headline():
    q = O.load(TONES, "headline.json")
    O.save(RESULTS, "headline.json", dict(q, label="%s, from AOMs", what="D2 line, clock pair, with the tones of acousto-optic modulators alone, <n> from 7 to 10 ms"))


STAGES = dict(lines=lines, vapor=spectrum, tones=tones, layouts=layouts, plan=plan, leftover=leftover, two_modulators=two_modulators, mirrored=mirrored, leak=leak, clouds=clouds, guarded=guarded, collisions=collisions, alike=alike, followed=followed, scattered=scattered, lined=lined, fields=fields, vapors=vapors, joined=joined, several=several, weak=weak, headline=headline)

if __name__ == "__main__":
    if len(sys.argv) == 1:                                         # both isotopes, each in a process of its own
        for isotope in ("85", "87"):
            subprocess.run([sys.executable, os.path.abspath(__file__), *STAGES], env=dict(os.environ, RUN_ISOTOPE=isotope), check=True)
    for name in sys.argv[1:]:                                      # alike:D2_stretched computes one pair, vapors:D2_stretched+D1_clock_1 two of them
        name, *only = name.split(":")
        STAGES[name](*[v.replace("_", " ") for v in only])
