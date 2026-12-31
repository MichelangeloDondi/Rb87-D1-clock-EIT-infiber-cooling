"""The computations of chapter 46: the clouds of the study with 133Cs in the same lattice and in the light of free tones. Each stage writes a file in results/, which plots.py and checks.py read:

    python run.py headline    results/headline.json    the coldest pair of cesium, for the overview of the chapters
    python run.py followed    results/followed.json    each pair once more at 10 dB from its settings at 20 dB, with its clouds
    python run.py minima      results/minima.json      each condition once more from the settings of all others, at both minima of the pump, with new clouds where they are lower
    python run.py lines       results/lines.json       the hyperfine intervals, the depth and the frequencies of the lattice, the light shifts of the excited sublevels and the clock field of cesium
    python run.py search      results/searches.json    the settings of each pair on each line, from two starts, with the stage of this name of chapter 32
    python run.py conditions  results/conditions.json  the settings searched again for colder and hotter clouds, impure light and a field that scatters
    python run.py again       results/conditions.json  second searches along the gradient
    python run.py clouds      results/clouds.json      the moving clouds at these settings
    python run.py collisions  results/collisions.json  the collisions of an atom with one partner in its site, and the axial levels after one
    python run.py further     results/further.json     the best pair of each kind on each line with 1.4 and 14 partners in the site, and those of the D1 line with the further tone of chapter 34 under every condition
    python run.py across      results/across.json      the narrow resonance of the clock pair and the rate of the cooling against the distance from the axis, for this atom. RUN_ATOM=87 adds those of 87Rb
    python run.py finer       results/finer.json       the clouds of the best pairs in pure light with more radii, more axial levels and half the time step, beside those of the stage search settings
    python run.py circles     results/circles.json     the stretched pairs of both lines in lattice light with a small circular part, whose vector light shift moves their sublevels apart, with every setting searched for each

The isotope is a value of config.py, set here before core is loaded. A stage runs for some cases as search:D2, whose names begin so. Every part is stored in units/ and read back by a run that was stopped."""
import importlib.util
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys

import json
import subprocess

ATOM = os.environ["RUN_ISOTOPE"] = os.environ.get("RUN_ATOM", "133")          # 87 for the pair of rubidium that the stage further compares
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.dirname(ROOT))
import config                                                      # noqa: E402

config.LATTICE_CIRCULAR = float(os.environ.get("RUN_CIRCULAR", "0"))          # of the stage circles, before core reads it
spec = importlib.util.spec_from_file_location("free_tones", os.path.join(ROOT, "32_free_tones", "run.py"))
T = importlib.util.module_from_spec(spec)
sys.modules["free_tones"] = T
spec.loader.exec_module(T)                                         # the searches and the clouds of chapter 32, for the atom of config.ISOTOPE
import numpy as np                                                 # noqa: E402
from core import constants as C, ensemble as EN, optimize as O, polarizability as P, structure as S, trap          # noqa: E402

RESULTS = T.RESULTS = os.path.join(HERE, "results")
UNITS = T.UNITS = os.path.join(HERE, "units")


def lines():
    """the hyperfine intervals, the clock field and the slopes of the ground sublevels, the Lambda systems of the clock scheme, and the lattice: its depth, its frequency, the bound levels, the light shift of both lines over the
    depth and the photons that it scatters"""
    U, E, P2, D2 = trap.depth_MHz(), S.eigenstates("5S1/2", 1e-6)[0], S.eigenstates("5P1/2", 1e-6)[0], S.eigenstates_d2(1e-6)[0]
    mean = [np.mean([e for e, (F, _) in zip(D2, S.STATES_D2) if F == f]) for f in range(4)]
    slopes = (S.eigenstates("5S1/2", 1e-3)[0] - S.eigenstates("5S1/2", -1e-3)[0]) / 2e-3
    i, j = (S.STATES.index(g) for g in S.CLOCK_PAIR)
    pair = lambda b: (lambda e: 1e6 * (e[j] - e[i]))(S.eigenstates("5S1/2", b)[0])          # Hz
    a = P.at()
    out = dict(ground_MHz=float(E[-1] - E[0]), d1_MHz=float(P2[-1] - P2[0]), d2_MHz=[float(b - c) for c, b in zip(mean, mean[1:])], clock_field_G=float(S.clock_field()), clock_curve_Hz_G2=float((pair(1.0) + pair(-1.0) - 2 * pair(0.0)) / 2),
               sublevels=len(S.STATES), slopes_MHz_G={"%d,%+d" % g: float(s) for g, s in zip(S.STATES, slopes)}, lambda_systems=[[list(g) for g in b["ground"]] for b in EN.problem("D1").blocks_spec],
               depth_MHz=U, depth_uK=trap.depth_uK(), axial_kHz=float(trap.axial_frequency_kHz()), recoil_kHz={"D1": trap.recoil_kHz(C.D1["wavelength_nm"]), "D2": trap.recoil_kHz(C.D2["wavelength_nm"])},
               gamma_MHz={"D1": C.D1["gamma_MHz"], "D2": C.D2["gamma_MHz"]}, wavelength_nm={"D1": C.D1["wavelength_nm"], "D2": C.D2["wavelength_nm"]}, alpha=dict(a._asdict()),
               shift_over_depth={"D1": 1 - a.P12 / a.S, "D2": 1 - a.P32 / a.S, "D2 tensor": a.P32_tensor / a.S}, photons=P.scattering(1064.0, U)[0])
    print(out, flush=True)
    O.save(RESULTS, "lines.json", out)


CIRCLES = {"right": (-0.02, -0.04, -0.06, -0.08, -0.11, -0.15), "other": (0.02, 0.04)}          # the circular part of the lattice light, outward from linear light in both senses


def circle_part(line):
    """the stretched pair of the line in the lattice light of this process, searched from the settings of the circular part before it (RUN_BEFORE, a file) and from the same with both detunings of the pair moved by 60 kHz"""
    from multiprocessing import Pool
    A = config.LATTICE_CIRCULAR
    x = json.load(open(os.environ["RUN_BEFORE"], encoding="utf-8"))["value"]["x"]
    with Pool(T.WORKERS) as pool:
        got = [T.found(pool, line, "stretched", x[:2] + [x[2] + d, x[3] + d] + x[4:], T.F.Condition(), "circle_%s_%g_%d" % (line, A, k), population=16, rounds=25, seed=k, width=0.06, patience=8, tol=5e-3) for k, d in enumerate((0.0, -60.0, 60.0))]
    best = min(got, key=lambda q: q["n"])
    json.dump(dict(value=best), open(os.path.join(UNITS, "circle_best_%s_%g.json" % (line, A)), "w", encoding="utf-8"))


def circles(only=None):
    """each line in turn: linear light is the search of the stage search"""
    out = O.load(RESULTS, "circles.json") if os.path.exists(os.path.join(RESULTS, "circles.json")) else {}
    for line in [v for v in ("D1", "D2") if only in (None, v)]:
        T.search(line + " stretched")                              # read back from units/
        q = O.load(RESULTS, "searches.json")["133"][line + " stretched"]
        first = os.path.join(UNITS, "circle_best_%s_0.json" % line)
        json.dump(dict(value=dict(x=q["x"], n=q["n"])), open(first, "w", encoding="utf-8"))
        rows = [dict(circular=0.0, x=q["x"], n=q["n"])]
        for parts in CIRCLES.values():
            before = first
            for A in parts:
                subprocess.run([sys.executable, "-u", os.path.abspath(__file__), "circle_part:" + line], cwd=HERE, env=dict(os.environ, RUN_CIRCULAR="%g" % A, RUN_BEFORE=before), check=True)
                before = os.path.join(UNITS, "circle_best_%s_%g.json" % (line, A))
                rows.append(dict(circular=A, **json.load(open(before, encoding="utf-8"))["value"]))
        out[line] = sorted(rows, key=lambda r: r["circular"])
        O.save(RESULTS, "circles.json", out)


PAIRS = ("D1 stretched", "D1 clock 2", "D2 stretched", "D2 clock 2")          # the best pair of each kind on each line (stage search)
PARTNERS, SHARED_LEVELS = (1.4, 14.0), 24                          # of an atom in clouds of 1e4 and of 1e5 atoms with the length of the molasses, and the axial levels of such clouds (chapter 23)
TONE = ([-600.0, 1.6], [-1500.0, 2.0], [-300.0, 1.3], [-600.0, -2.0])          # first guesses of the further tone of the D1 line, its detuning (MHz) and the logarithm of its Rabi frequency (chapter 34). The last one is off
WIDE, NARROW = dict(population=40, rounds=80, width=0.12, patience=16, tol=0.01), dict(population=28, rounds=50, width=0.08, patience=12, tol=0.01)


def collisions(count=4000, rounds=200):
    """the collisions of an atom of the cloud with one partner in a millisecond, whose zero-point amplitude follows the depth at its distance from the axis (chapter 37), and the shares of the axial levels
    after a collision of an atom in n = 0"""
    from core import collisions as CO, motion as MO, orbits as OB
    P, z = CO.Partners(1.0), MO.LATTICE.eta_t / (2 * np.pi / (config.TRAP_WAVELENGTH_NM * 1e-3))
    cld, rng = EN.cloud(count, "collisions", SHARED_LEVELS, "default"), np.random.default_rng(37)
    w, vel, r = cld.weights[cld.atom] / cld.counts[cld.atom], np.array(cld.vel), np.hypot(*np.array(cld.pos).T)
    w, z0, met = w / w.sum(), z * trap.profile(r) ** -0.25, 0.0
    for _ in range(rounds):
        speed, angle = np.sqrt(-2 * P.T_uK / OB.KIN * np.log(1 - rng.random(len(r)))), 2 * np.pi * rng.random(len(r))
        g = np.hypot(vel[:, 0] - speed * np.cos(angle), vel[:, 1] - speed * np.sin(angle))
        met += 1e3 * np.sum(w * CO.cross_section_um2(0.25 * OB.KIN * g ** 2) * g * P.density(r) / (2 * np.sqrt(np.pi) * z0)) / rounds
    after = CO.quanta()
    E = [20.0, 50.0, 100.0, 200.0, 400.0, 800.0]
    out = dict(per_ms=float(met), density_um3=float(np.sum(w * P.density(r) / (2 * np.sqrt(np.pi) * z0))), after=after.tolist(), mean_quanta=float(after @ np.arange(len(after))), energies_uK=E, cross_section_um2=CO.cross_section_um2(np.array(E)).tolist())
    print({k: v if not isinstance(v, list) else np.round(v[:8], 5).tolist() for k, v in out.items()}, flush=True)
    O.save(RESULTS, "collisions.json", out)


def struck(partners):
    """the collisions of a cold atom with its partners, for the estimate: their number in each us, and the shares of the axial levels after one"""
    if ATOM == "87":
        from core import optima
        return optima.struck(partners)
    q = O.load(RESULTS, "collisions.json")
    return 1e-3 * partners * q["per_ms"], tuple(q["after"])


def _further_cloud(job):
    from core.collisions import Partners
    from core.lattices import Serial
    key, scheme, line, c, part, x, number, k = job
    campaign = "free tones" + " %d" % k * (k > 0)

    def compute():
        if not number:
            return T.F.cloud((scheme, line, c, part, x, T.COUNT, campaign, EN.FAST_TENSOR))
        p = T.F.FreeProblem(scheme, line)
        p.partners = Partners(number)
        q = EN.evaluate(p, [x], T.COUNT, campaign, Serial(), state=scheme.probe, numerics=dict(EN.FAST_TENSOR, levels=SHARED_LEVELS, batch=10 * T.COUNT))[0]
        return dict({n: float(q[n]) for n in ("n_window", "n_10ms", "lost_10ms", "P0", "photons")}, home=float(q["ground"]["%d,%+d" % scheme.probe]["pop"]))
    return T.keep.unit(UNITS, key, [scheme.name, list(map(float, x)), repr(c), part, number, k, T.COUNT], compute)


def further(only=None):
    """each pair of PAIRS in turn. On the D1 line the settings with the further tone are searched in pure light from three guesses of the tone, and from there for every condition of the stage conditions. On both
    lines follow the numbers of partners. Every condition ends with a search along the gradient from the best settings known. Several processes may take one pair each. With RUN_ATOM=87 the stage takes the stretched pair
    of 87Rb on the D1 line, the one pair of rubidium that the earlier chapters follow in pure light alone"""
    import fcntl
    from multiprocessing import Pool
    F = T.F
    for case in [c for c in PAIRS if only in (None, c)]:
        line, name = case.split(" ", 1)
        scheme, tag = T.SCHEMES[name], case.replace(" ", "_") if ATOM == "133" else "%sRb_%s" % (ATOM, case.replace(" ", "_"))
        x0 = O.load(RESULTS, "searches.json")["133"][case]["x"] if ATOM == "133" else O.load(os.path.join(ROOT, "34_cooling_channels", "results"), "shifting.json")[ATOM][case + " one"]["alone, shifting tone"]["x"]
        if line == "D1":
            scheme = F.shifted(scheme)
        p, rows, known = F.FreeProblem(scheme, line), [], []
        lower, upper = list(p.lower), list(p.upper)
        if line == "D2":
            lower, upper = T.bounds(line, name)
        scattered = [c for c in T.CONDITIONS["stretched"] if c.scatter_mG]          # the frequency of the end pair of cesium moves with the field, unlike that of the clock pair of 87Rb
        cases = [(0.0, F.Condition())] * (line == "D1") + [(0.0, c) for c in T.CONDITIONS[name.split()[0]]] * (line == "D1") + [(n, F.Condition(struck=struck(n))) for n in PARTNERS]
        cases += [(0.0, c) for c in scattered] * (ATOM == "133" and name.startswith("clock"))
        with Pool(T.WORKERS) as pool:
            for number, c in cases:
                key = "further_%s_%s_%s_%g_%g" % (tag, c.start, c.extinction_dB, c.scatter_mG, number)
                starts = [list(x0) + t for t in TONE] if line == "D1" and ATOM == "133" and not known else [known[0] if known else list(x0)]

                def searched(k, x):
                    y, n, _ = F.search(scheme, line, np.clip(x, lower, upper), pool, c, lower, upper, seed=k, **(WIDE if len(starts) > 1 else NARROW))
                    return dict(F.settle(pool, scheme, line, c, [y.tolist(), np.clip(x, lower, upper).tolist()] + known), first=n)
                got = [T.keep.unit(UNITS, "%s_start_%d" % (key, k), [list(map(float, x)), repr(c), number, lower, upper, known], lambda: searched(k, x)) for k, x in enumerate(starts)]
                print(key, [round(g["n"], 5) for g in got], flush=True)
                q = min(got, key=lambda g: g["n"])
                known.append(q["x"])
                parts = c.parts()
                each = T.CLOUDS["best"] if len(parts) == 1 else T.CLOUDS[len(parts)]
                rows.append((number, c, parts, q, [[pool.apply_async(_further_cloud, (("%s_cloud_%d_%d" % (key, i, k), scheme, line, c, part, q["x"], number, k),)) for k in range(each)] for i, part in enumerate(parts)]))
                print("%s: estimate %.5f" % (key, q["n"]), np.round(q["x"], 2).tolist(), flush=True)
            done = []
            for number, c, parts, q, jobs in rows:
                got = [[g.get() for g in part] for part in jobs]
                if number:
                    n = np.array([g["n_window"] for g in got[0]])
                    m = dict({k: float(np.mean([g[k] for g in got[0]])) for k in ("lost_10ms", "P0", "photons", "home")}, n_window=float(n.mean()), sem_window=float(n.std(ddof=1) / np.sqrt(len(n))))
                else:
                    m = F.mean_cloud(parts, got)
                done.append(dict(start=c.start, extinction_dB=c.extinction_dB, scatter_mG=c.scatter_mG, partners=number, x=q["x"], estimate=q["n"], **m))
                print("%s, %s, %s dB, %g mG, %g partners: %.4f +- %.4f (estimate %.4f), lost %.3f" % (case, c.start, c.extinction_dB, c.scatter_mG, number, m["n_window"], m["sem_window"], q["n"], m["lost_10ms"]), flush=True)
        with open(os.path.join(UNITS, "further.lock"), "w") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            before = O.load(RESULTS, "further.json") if os.path.exists(os.path.join(RESULTS, "further.json")) else {}
            O.save(RESULTS, "further.json", {**before, tag.replace("_", " "): done})


def followed(only=None):
    """each pair of cesium once more at 10 dB, from its settings for 20 dB (core/free.py, follow), with the clouds of these settings where they lower the estimate"""
    from multiprocessing import Pool
    F, done = T.F, {}
    for case in [c for c in PAIRS if only in (None, c)]:
        line, name = case.split(" ", 1)
        scheme, rows = T.SCHEMES[name], O.load(RESULTS, "further.json")[case] if line == "D1" else O.load(RESULTS, "conditions.json")["133"][case]
        first, last = (next(r for r in rows if r["start"] == "default" and r["extinction_dB"] == dB and not r.get("partners")) for dB in (20.0, 10.0))
        if line == "D1":
            scheme = F.shifted(scheme)
            p = F.FreeProblem(scheme, line)
            lower, upper = p.lower, p.upper
        else:
            lower, upper = T.bounds(line, name)
        tag, c, before = case.replace(" ", "_"), F.Condition(extinction_dB=10.0), last.get("estimate", last.get("n"))
        with Pool(T.WORKERS) as pool:
            q = F.follow(pool, scheme, line, first["x"], lower, upper, lambda dB, inputs, compute: T.keep.unit(UNITS, "followed_%s_%g" % (tag, dB), inputs, compute))
            done[case] = dict(x=q["x"], estimate=q["n"], before=before)
            print("%s, 10 dB: %.5f before, %.5f followed" % (case, before, q["n"]), flush=True)
            if q["n"] < before:
                parts = c.parts()
                jobs = [[pool.apply_async(_further_cloud, (("followed_%s_cloud_%d_%d" % (tag, i, k), scheme, line, c, part, q["x"], 0.0, k),)) for k in range(T.CLOUDS[len(parts)])] for i, part in enumerate(parts)]
                done[case].update(F.mean_cloud(parts, [[g.get() for g in part] for part in jobs]))
                print("   clouds %.4f +- %.4f" % (done[case]["n_window"], done[case]["sem_window"]), flush=True)
    path = os.path.join(RESULTS, "followed.json")
    O.save(RESULTS, "followed.json", {**(O.load(RESULTS, "followed.json") if os.path.exists(path) else {}), **done})


MINIMA_MHZ, NEAR_BEST, WORTH = 25.0, 1.6, 0.97                    # the least distance of two minima of the estimate in the detuning of the pump, how far above the lowest value a second start may lie, and the share below which new settings replace those of a row


def conditions_of(case):
    """the rows of a pair of cesium, one for each condition and each number of partners, with their settings"""
    rows = O.load(RESULTS, "clouds.json")["133"][case] if case.startswith("D2") else []
    return [dict(r, partners=r.get("partners", 0.0)) for r in rows + O.load(RESULTS, "further.json")[case]]


def minima(only=None):
    """every condition of each pair against the settings of all its other conditions. The pump has two minima of the estimate, and no descent goes from one to the other. One search therefore starts from the best of all these settings and
    another one from the best whose pump stands at the other minimum. The clouds follow where the estimate falls by 3 percent. minima:PAIR takes one of PAIRS"""
    from multiprocessing import Pool
    from core.search import descent
    F, out = T.F, {}
    for case in [c for c in PAIRS if only in (None, c)]:
        line, name = case.split(" ", 1)
        scheme, rows, tag = T.SCHEMES[name], conditions_of(case), case.replace(" ", "_")
        if line == "D1":
            scheme = F.shifted(scheme)
        p, before = F.FreeProblem(scheme, line), O.load(RESULTS, "followed.json").get(case)
        lower, upper = (list(p.lower), list(p.upper)) if line == "D1" else T.bounds(line, name)
        every, better = [list(map(float, r["x"])) for r in rows] + ([before["x"]] if before else []), []
        with Pool(T.WORKERS) as pool:
            for i, r in enumerate(rows):
                c = F.Condition(r["start"], r["extinction_dB"], r["scatter_mG"], struck=struck(r["partners"]) if r["partners"] else None)

                def compute():
                    v = F.estimates(pool, scheme, line, c, every)
                    best = int(np.nanargmin(v))
                    far = [k for k, x in enumerate(every) if abs(x[5] - every[best][5]) > MINIMA_MHZ and v[k] < NEAR_BEST * v[best]]
                    ends = []
                    for k in [best] + ([min(far, key=lambda k: v[k])] if far else []):
                        x, value, record = descent(lambda X: np.log(F.estimates(pool, scheme, line, c, X)), np.clip(np.array(every[k], float), lower, upper), lower, upper, p.steps, rounds=25)
                        ends.append(dict(start=k, x=[float(q) for q in x], n=float(np.exp(value)), evaluations=record["evaluations"]))
                    return dict(own=float(v[i]), lowest=float(v[best]), ends=ends)
                key = "%s_%s_%s_%g_%g" % (tag, r["start"], r["extinction_dB"], r["scatter_mG"], r["partners"])
                q = T.keep.unit(UNITS, "minima_" + key, [every, repr(c), r["partners"], list(map(float, lower)), list(map(float, upper))], compute)
                end = min(q["ends"], key=lambda e: e["n"])
                print("%s: %.5f, the best of the others %.5f, after the searches %s" % (key, q["own"], q["lowest"], ["%.5f, pump %.0f MHz" % (e["n"], e["x"][5]) for e in q["ends"]]), flush=True)
                if end["n"] < WORTH * q["own"]:
                    parts = c.parts()
                    each = T.CLOUDS["best"] if len(parts) == 1 else T.CLOUDS[len(parts)]
                    better.append((r, c, parts, end, [[pool.apply_async(_further_cloud, (("minima_%s_cloud_%d_%d" % (key, a, k), scheme, line, c, part, end["x"], r["partners"], k),)) for k in range(each)] for a, part in enumerate(parts)]))
            done = []
            for r, c, parts, end, jobs in better:
                got = [[g.get() for g in part] for part in jobs]
                if r["partners"]:
                    n = np.array([g["n_window"] for g in got[0]])
                    m = dict({k: float(np.mean([g[k] for g in got[0]])) for k in ("lost_10ms", "P0", "photons", "home")}, n_window=float(n.mean()), sem_window=float(n.std(ddof=1) / np.sqrt(len(n))))
                else:
                    m = F.mean_cloud(parts, got)
                done.append(dict({k: r[k] for k in ("start", "extinction_dB", "scatter_mG", "partners")}, x=end["x"], estimate=end["n"], before=r["n_window"], **m))
                print("   %s, %s dB, %g mG, %g partners: clouds %.4f +- %.4f, %.4f before" % (r["start"], r["extinction_dB"], r["scatter_mG"], r["partners"], m["n_window"], m["sem_window"], r["n_window"]), flush=True)
        out[case] = done
        path = os.path.join(UNITS, "minima_rows_%s.json" % tag)
        json.dump(done, open(path, "w", encoding="utf-8"))
    kept = {c: json.load(open(os.path.join(UNITS, "minima_rows_%s.json" % c.replace(" ", "_")), encoding="utf-8")) for c in PAIRS if os.path.exists(os.path.join(UNITS, "minima_rows_%s.json" % c.replace(" ", "_")))}
    O.save(RESULTS, "minima.json", kept)


ACROSS_UM = np.arange(0.0, 16.1, 1.0)


def _across(job):
    line, x = job
    spec = importlib.util.spec_from_file_location("channels", os.path.join(ROOT, "34_cooling_channels", "run.py"))
    CH = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(CH)                                    # the narrow resonance from the spectrum of a weak probe, and the terms of Eq. (34.1)
    from core.level_rates import Estimate
    scheme = T.F.clock(2)
    e = Estimate(T.F.FreeProblem(scheme, line), x, count=48)
    used = e.share.sum(0) > 0
    return dict(CH.resonance(scheme, line, x, ACROSS_UM), sideband_kHz=CH.sideband(ACROSS_UM).tolist(), terms={k: v for k, v in CH._followed(line, scheme, x).items() if not isinstance(v, list)}, n=e.mean(), rates=dict(r_um=e.radii[used].tolist(), cooling=(1e3 * e.down[used, 0]).tolist()))


def across():
    """the clock pair of both lines with four tones, at the settings of this chapter for cesium and at those of chapter 32 for 87Rb"""
    from multiprocessing import Pool
    q = O.load(RESULTS, "searches.json")["133"] if ATOM == "133" else {k: v[0] for k, v in O.load(os.path.join(ROOT, "32_free_tones", "results"), "clouds.json")[ATOM].items()}
    lines = ("D1", "D2")
    with Pool(min(T.WORKERS, 2)) as pool:
        got = dict(zip(lines, pool.map(_across, [(line, q[line + " clock 2"]["x"]) for line in lines], chunksize=1)))
    for line, r in got.items():
        print(ATOM, line, "above the sideband (kHz):", np.round(r["resonance_kHz"], 0).tolist(), {k: round(v, 1) for k, v in r["terms"].items()}, flush=True)
    before = O.load(RESULTS, "across.json") if os.path.exists(os.path.join(RESULTS, "across.json")) else {}
    O.save(RESULTS, "across.json", {**before, "r_um": ACROSS_UM.tolist(), ATOM: got})


FINER, FINER_CLOUDS = dict(EN.FAST_TENSOR, nodes=64, levels=20, step_us=1.0), 4          # against 40 radii, 16 axial levels and steps of 2 us


def _finer(job):
    case, k, numerics = job
    line, name = case.split(" ", 1)
    c, x = T.F.Condition(), O.load(RESULTS, "searches.json")["133"][case]["x"]
    key = ("finer_%s_%d" % (T.tag(case), k)) if numerics else "cloud_%s_0" % T.tag(case, c) + "_%d" % k * (k > 0)          # those of the study are the clouds of the stage clouds
    return T._cloud((key, (T.SCHEMES[name], line, c, c.parts()[0], x, T.COUNT, "free tones" + " %d" % k * (k > 0), FINER if numerics else EN.FAST_TENSOR)))


def finer():
    from multiprocessing import Pool
    jobs = [(case, k, n) for k in range(FINER_CLOUDS) for case in PAIRS for n in (True, False)]
    with Pool(T.WORKERS) as pool:
        got = dict(zip(jobs, pool.map(_finer, jobs, chunksize=1)))
    rows = []
    for case in PAIRS:
        for n in (False, True):
            v = [got[case, k, n]["n_window"] for k in range(FINER_CLOUDS)]
            rows.append(dict(case=case, finer=n, clouds=v, n_window=float(np.mean(v)), sem_window=float(np.std(v, ddof=1) / np.sqrt(len(v)))))
            print("%s, %s: %.5f +- %.5f" % (case, "finer" if n else "as in the study", rows[-1]["n_window"], rows[-1]["sem_window"]), flush=True)
    O.save(RESULTS, "finer.json", dict(rows=rows, finer=FINER))


def headline():
    """the coldest pair of cesium, for the overview of the chapters"""
    from core import overview
    r = [r for r in overview.cesium_rows(os.path.dirname(ROOT), "D1 stretched") if (r["start"], r["extinction_dB"], r["scatter_mG"]) == ("default", None, 0.0) and not r["partners"]][-1]
    O.save(RESULTS, "headline.json", dict(n_window=r["n_window"], sem=r["sem_window"], start="default", label="%s", what="cesium, D1 line, stretched pair with a further tone, moving clouds, 7 to 10 ms"))


STAGES = dict(headline=headline, lines=lines, collisions=collisions, further=further, followed=followed, minima=minima, across=across, finer=finer, circles=circles, circle_part=circle_part, search=T.search, conditions=T.conditions, again=T.again, clouds=T.clouds)
INNER = ("circle_part",)                                           # called by the stage circles in processes of their own, and left out of the run of every stage

if __name__ == "__main__":
    if sys.argv[1:] in (["-h"], ["--help"]):
        sys.exit(print(__doc__))
    os.makedirs(UNITS, exist_ok=True)
    for name in sys.argv[1:] or [s for s in STAGES if s not in INNER]:
        print(name, flush=True)
        name, _, only = name.partition(":")
        STAGES[name](*([only.replace("_", " ")] if only else []))
