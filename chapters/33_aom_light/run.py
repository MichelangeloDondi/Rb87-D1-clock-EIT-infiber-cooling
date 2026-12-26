"""The computations of chapter 33. Each stage writes a file in results/, which plots.py and checks.py read:

    python run.py lines      results/lines.json      the hyperfine lines of the isotope on both lines, from the center of the line of 85Rb
    python run.py vapor      results/vapor.json      the saturated absorption of a cell with natural rubidium near all these lines, and the height of every line and crossover
    python run.py tones      results/tones.json      for every pair of chapter 32 the frequency and the power of each tone under each condition
    python run.py layouts    results/layouts.json    every layout of modulators that reaches these tones, for each reference line of the laser
    python run.py plan       results/plan.json       the layout with the fewest modulators, with its drives, their noise and the powers in the fiber
    python run.py leftover   results/leftover.json   for the pairs of the D2 line the estimate of <n> when an electro-optic modulator makes the light on the lower ground level and leaves light of the laser
                                                     itself in this arm, against the drive of the modulator
    python run.py mirrored   results/mirrored.json   for the same pairs the estimate when a surface sends a part of one tone back along the fiber at its own frequency
    python run.py leak       results/leak.json       for the same pairs the estimate when light of the laser itself, at its reference line, reaches the fiber
    python run.py clouds     results/clouds.json     clouds with and without this light, which test the estimate
    python run.py guarded    results/guarded.json    the layout whose laser stands where this light hardly matters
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
from core import aom, free as F, keep, optimize as O, trap         # noqa: E402

RESULTS, UNITS, TONES = os.path.join(HERE, "results"), os.path.join(HERE, "units"), os.path.join(os.path.dirname(HERE), "32_free_tones", "results")
WORKERS = int(os.environ.get("RUN_WORKERS", "10"))
SCHEMES = {"clock 2": F.clock(2), "clock 1": F.clock(1), "stretched": F.stretched()}
LEVEL = {"control": 2, "F = 2 repumper": 2, "probe": 1, "dark-state pump": 1}          # the ground level of the line of each tone, by its label


def save(name, out):
    """writes the part of this isotope into results/NAME beside that of the other"""
    before = O.load(RESULTS, name) if os.path.exists(os.path.join(RESULTS, name)) else {}
    O.save(RESULTS, name, {**before, ISOTOPE: out})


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
    """the frequencies, from the center of the line of 85Rb, and the powers of the tones of every pair of chapter 32 for the conditions with the same pair: the three starts, 20 and 10 dB and a field that scatters"""
    out = {}
    for case, rows in O.load(TONES, "conditions.json")[ISOTOPE].items():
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
        for case, rows in O.load(TONES, "conditions.json")[ISOTOPE].items():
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
        for case, rows in O.load(TONES, "conditions.json")[ISOTOPE].items():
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
        for case, rows in O.load(TONES, "conditions.json")[ISOTOPE].items():
            line, name = case.split(" ", 1)
            if line != "D2":
                continue
            x = rows[0]["x"]
            jobs = [(name, x, None, None)] + [(name, x, splitting + f, dB) for dB in LEFT_dB for f in OFFSETS_MHZ]
            n = keep.unit(UNITS, "leftover_%s_%s" % (ISOTOPE, name.replace(" ", "")), [x, OFFSETS_MHZ, LEFT_dB], lambda: pool.map(_leftover, jobs, chunksize=1))
            out[case] = dict(alone=n[0], n={"%g" % dB: n[1 + k * len(OFFSETS_MHZ):1 + (k + 1) * len(OFFSETS_MHZ)] for k, dB in enumerate(LEFT_dB)})
            print(ISOTOPE, case, "%.5f alone," % n[0], {dB: (round(min(v), 5), round(max(v), 5)) for dB, v in out[case]["n"].items()}, flush=True)
    save("leftover.json", dict(offsets_MHz=OFFSETS_MHZ, splitting_MHz=splitting, cases=out))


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
        for case, rows in O.load(TONES, "conditions.json")[ISOTOPE].items():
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


def headline():
    q = O.load(TONES, "headline.json")
    O.save(RESULTS, "headline.json", dict(q, label="%s, from AOMs", what="D2 line, clock pair, with the tones of acousto-optic modulators alone"))


STAGES = dict(lines=lines, vapor=spectrum, tones=tones, layouts=layouts, plan=plan, leftover=leftover, mirrored=mirrored, leak=leak, clouds=clouds, guarded=guarded, headline=headline)

if __name__ == "__main__":
    if len(sys.argv) == 1:                                         # both isotopes, each in a process of its own
        for isotope in ("85", "87"):
            subprocess.run([sys.executable, os.path.abspath(__file__), *STAGES], env=dict(os.environ, RUN_ISOTOPE=isotope), check=True)
    for name in sys.argv[1:]:
        STAGES[name]()
