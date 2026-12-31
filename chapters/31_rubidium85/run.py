"""The computations of chapter 31. Each stage writes a file in results/, which plots.py and checks.py read:

    python run.py levels     results/levels.json    the intervals, the clock field and the Lambda systems of both isotopes, and the scattering rates of core.d1 against those of core.product_states
    python run.py clouds     results/clouds.json    the moving clouds of 85Rb, with the settings searched from there
    python run.py emptying   results/emptying.json  the rate at which every sublevel of the lower ground level leaves its state across the core, with and without the weak line of the stretched pairs
    python run.py errors     results/errors.json    these clouds in impure light and with an error of the field
    python run.py models     results/models.json    the two stretched pairs with finer numerics and in the block model, with the same atoms
    python run.py paths      results/paths.json     atoms at rest in the light of the stretched pair of the D2 line, with and without the path of the control through F' = 4
    python run.py headline   results/headline.json  the coldest cloud of the D2 line, for the first page

The isotope is a value of config.py, which this script sets before it loads core. The sublevels of 85Rb carry the labels F - 1 there, so that 1 and 2 name the lower and the upper ground level of both
isotopes (core/structure.py). RUN_ISOTOPE = 87 repeats the first stage for 87Rb, beside whose lines in the file those of 85Rb stand. A stage runs for one cloud as clouds:D2_stretched. Every part is
stored in units/ and read back by a run that was stopped. RUN_WORKERS sets the number of processes (default 10)."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import time
from dataclasses import replace
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
import numpy as np                                                 # noqa: E402
import config                                                      # noqa: E402
config.ISOTOPE = int(os.environ.get("RUN_ISOTOPE", "85"))
from core import cloud, d1, ensemble as EN, interference as IF, keep, manifold as MF, optimize as O, parameters as par, product_states as PS, stretched as ST, structure, trap          # noqa: E402

RESULTS, UNITS = os.path.join(HERE, "results"), os.path.join(HERE, "units")
WORKERS, ISOTOPE, K = int(os.environ.get("RUN_WORKERS", "10")), str(config.ISOTOPE), structure.SHIFT
# scheme and line of every cloud. The end pair is that of the sublevel that a sigma- pump on the lower ground level leaves dark
CLOUDS = {"D1 clock": ("clock", "D1"), "D1 end": ("end", "D1"), "D1 stretched": ("along", "D1"), "D2 stretched": ("along", "D2"), "D2 stretched, no line": ("along", "D2")}
PUMP = {"end": ((1, -K), (1, -1 - K)), "along": ((1, K), (1, 1 + K))}          # the transition of a pump that leaves |1,-1-K> dark, and of the weak line of the stretched pairs, which leaves |1,1+K> dark
FIELD_G, AOM_MHZ = 50.0, (-1000.0, -60.0)                          # the largest field, as in the other chapters, and the range of the shift of the acousto-optic modulator
HOME = {"clock": (1, -1), "end": (1, -1 - K), "along": (1, 1 + K)}


class Pumped(ST.StretchedProblem):
    """core.stretched with the detuning (MHz) and log10 of the reduced Rabi frequency (MHz) of a pump on the lower ground level as two more coordinates. With whole False it takes the block model"""

    def __init__(self, scheme, line, whole=True, **errors):
        super().__init__(scheme, line, None if whole or line == "D1" else "diagonal", coherent=whole, pump=PUMP[scheme] + (0.0, 1e-3), **errors)
        self.transition = PUMP[scheme]
        self.lower, self.upper = list(self.lower) + [-60.0, -3.0], list(self.upper) + [60.0, 0.7]
        bound(self, line)
        self.names, self.steps, self.tolerances = list(self.names) + ["detuning of the pump (MHz)", "log10 rabi0 of the pump (MHz)"], list(self.steps) + [6.0, 0.25], list(self.tolerances) + [0.5, 0.05]

    def settings(self, x):
        self.pump = self.transition + (float(x[8]), 10 ** float(x[9]))
        return super().settings(np.asarray(x, float)[:8])


def bound(p, line):
    p.lower, p.upper = list(p.lower), list(p.upper)
    p.lower[6], p.upper[6], p.lower[4], p.upper[4] = -FIELD_G, FIELD_G, *AOM_MHZ
    if K and line == "D2":
        p.upper[0] = np.log10(100.0)                               # the control stays below F' = 4, 120.64 MHz above F' = 3
    return p


def problem(name, whole=True, **errors):
    """the problem of a cloud: that of chapter 10 with all the Lambda systems for the clock pair, and core.stretched for the others"""
    scheme, line = CLOUDS[name] if name in CLOUDS else name
    if scheme == "clock" and not errors:
        return EN.problem(line)
    if scheme == "end" or (scheme == "along" and not name.endswith("no line")):
        return Pumped(scheme, line, whole, **errors)
    return bound(ST.StretchedProblem(scheme, line, None if whole or line == "D1" else "diagonal", coherent=whole, **errors), line)


# the levels --------------------------------------------------------------------------------------------------------------------------------------
def levels():
    """the intervals of the isotope of this process, its clock field, the slopes of its ground sublevels, and the rates of four settings in both programs"""
    E, D2 = structure.eigenstates("5S1/2", 1e-6)[0], structure.eigenstates_d2(1e-6)[0]
    mean = [np.mean([e for e, (F, _) in zip(D2, structure.STATES_D2) if F == f]) for f in range(4)]
    P = structure.eigenstates("5P1/2", 1e-6)[0]
    i, j = (structure.STATES.index(g) for g in structure.CLOCK_PAIR)
    pair = lambda b: (lambda e: 1e6 * (e[j] - e[i]))(structure.eigenstates("5S1/2", b)[0])           # Hz
    slopes = (structure.eigenstates("5S1/2", 1e-3)[0] - structure.eigenstates("5S1/2", -1e-3)[0]) / 2e-3
    out = dict(ground_MHz=float(E[-1] - E[0]), d1_MHz=float(P[-1] - P[0]), d2_MHz=[float(b - a) for a, b in zip(mean, mean[1:])], clock_field_G=float(structure.clock_field()),
               clock_slope_Hz_G=float((pair(1e-3) - pair(-1e-3)) / 2e-3), clock_curve_Hz_G2=float((pair(1.0) + pair(-1.0) - 2 * pair(0.0)) / 2), sublevels=len(structure.STATES), axial_kHz=float(trap.axial_frequency_kHz()),
               lambda_systems=[[list(g) for g in b["ground"]] for b in EN.problem("D1").blocks_spec], slopes_MHz_G={"%d,%+d" % g: float(s) for g, s in zip(structure.STATES, slopes)}, rates=[])
    for name, line, x in (("clock", "D1", (1.593, -1.067, 31.9, 22.1, -619.0, -0.301, 0.5, 0.0)), ("along", "D1", (1.658, -1.124, 10.0, 4.0, -400.0, -0.301, -40.0, 13.0)),
                          ("clock", "D2", (1.4, -1.0, 55.0, -30.0, -220.0, -0.301, 0.5, 0.0)), ("along", "D2", (1.5, -1.0, 20.0, 4.0, -400.0, -0.301, -28.0, 11.0))):
        p = ST.StretchedProblem(name, line)
        s = p.settings(np.array(x))
        model, axis = p.tilted(s.B_G, s.tilt), np.array([-np.sin(s.tilt), 0.0, np.cos(s.tilt)])
        tones = s.tones(model)[0]
        R, vg = PS.rates(line, s.B_G * axis, p.U_MHz, PS.tones(tones))
        order = [PS.names(vg, axis).index(g) for g in structure.STATES]
        a, b = 1e6 * IF.rates(model.S, tones), R[np.ix_(order, order)]
        out["rates"].append(dict(scheme=name, line=line, gap=float(np.abs(b[a > 10] / a[a > 10] - 1).max()), largest=float(a.max())))
    save("levels.json", out)
    print("%s: ground %.2f MHz, 5P1/2 %.2f MHz, 5P3/2 %s MHz, clock field %.4f G, %d Lambda systems, rates of the two programs within %.1e" % (
        ISOTOPE, out["ground_MHz"], out["d1_MHz"], ", ".join("%.2f" % v for v in out["d2_MHz"]), out["clock_field_G"], len(out["lambda_systems"]), max(r["gap"] for r in out["rates"])), flush=True)


def save(name, out):
    """writes the part of this isotope into results/NAME beside that of the other"""
    before = O.load(RESULTS, name) if os.path.exists(os.path.join(RESULTS, name)) else {}
    O.save(RESULTS, name, {**before, ISOTOPE: out})


# the moving clouds ---------------------------------------------------------------------------------------------------------------------------------
STRETCHED = (0.08, 0.1, 20.0, 15.0, 25.0, 0.0, 8.0, 3.0)
# cloud: start, steps, searched settings, atoms of the search and of the final cloud, numerics, rounds in the block model and in the whole one
CASES = {"D1 clock": ([1.593, -1.0, 81.5, 15.0, -619.0, -0.301, 0.016], (0.08, 0.1, 20.0, 15.0, 60.0, 0.0, 0.02), (0, 1, 2, 3, 6), 1100, 4400, EN.FAST, 0, 3),
         "D1 end": ([1.8, -1.2, 60.0, 20.0, -619.0, -0.301, -0.06, 0.0, 0.0, -0.5], (0.08, 0.1, 20.0, 15.0, 25.0, 0.0, 0.03, 0.0, 5.0, 0.25), (0, 1, 2, 3, 6, 9), 550, 2200, EN.FAST_TENSOR, 0, 3),
         "D1 stretched": ([1.65, -0.95, 60.0, 0.0, -400.0, -0.301, -50.0, 9.0, 35.0, -0.22], STRETCHED + (8.0, 0.2), (0, 1, 2, 3, 7, 8, 9), 550, 2200, EN.FAST_TENSOR, 4, 1),
         "D2 stretched, no line": ([1.5, -1.1, 20.0, -5.0, -400.0, -0.301, -50.0, 11.0], STRETCHED, (0, 1, 2, 3, 6, 7), 550, 2200, EN.FAST_TENSOR, 5, 1),
         "D2 stretched": ([1.38, -1.122, 67.845, -51.953, -400.0, -0.301, -50.0, 17.522, -20.0, -0.456], STRETCHED + (6.0, 0.2), (0, 2, 3, 7, 8, 9), 550, 2200, EN.FAST_TENSOR, 0, 2)}
UNIT = {"D1 clock": "clock_D1", "D1 end": "end_D1", "D1 stretched": "line_D1", "D2 stretched": "line_D2", "D2 stretched, no line": "along_D2"}
COARSE = dict(nodes=24, step_us=4.0)                               # of the rounds in the whole model: the radii and the time step of chapter 28, half as fine as those of the final clouds


def allowed(p, x):
    """the settings x with the shift f_A of the acousto-optic modulator moved, in steps of 10 MHz, until no two tones that the model holds incoherent come near a two-photon resonance"""
    for step in sorted(range(-60, 61, 10), key=abs):
        y = np.array(x, float)
        y[4] += step
        if getattr(p, "accepts", lambda q: True)(y):
            return y
    raise ValueError("no shift f_A keeps the tones apart at %s" % np.round(x, 3).tolist())


def clouds(names=tuple(CASES)):
    """rounds of the search of core.ensemble in the block model, which holds in a field of tens of gauss on the D1 line, then in the whole model, and a final cloud"""
    out = {}
    with Pool(WORKERS) as pool:
        for name in names:
            x, steps, searched, count, final, num, *rounds = CASES[name]
            x, home, tag, t = np.array(x, float), HOME[CLOUDS[name][0]], UNIT[name], time.time()
            for whole, limit in zip((False, True), rounds):
                if not limit:
                    continue
                p, kind = problem(name, whole), "whole" if whole else "block"
                x = allowed(p, x) if whole else x
                rough = whole and name != "D1 clock"               # every setting builds the sites of the whole model once
                fast = dict(num, **COARSE, batch=count) if rough else dict(num, batch=max(1, count // 2))

                def unit(k, compute, x=x, kind=kind, rough=rough):
                    r = keep.unit(UNITS, "search_%s_%s_%d" % (tag, kind, k), [x.tolist(), list(steps), count] + [COARSE] * rough, compute)
                    b = r["points"][r["best"]]
                    print("  %s, %s model, round %d: %.4f -> %.4f" % (name, kind, k, r["points"][0]["n_window"], b["n_window"]), np.round(b["x"], 3).tolist(), "%.0f s" % (time.time() - t), flush=True)
                    return r
                x = np.array(EN.search_rounds([p], x, steps, searched, count, "rb85 search", pool, fast, limit, unit,
                                              getattr(p, "accepts", lambda y: True), state=home)["x"])
            x = allowed(p, x)
            s = keep.unit(UNITS, "final_%s" % tag, [x.tolist(), final], lambda: EN.evaluate(p, [x], final, "rb85 final", pool, state=home, numerics=dict(num, batch=max(1, final // 10)))[0])
            out[name] = dict(x=x.tolist(), share_home=s["ground"]["%d,%+d" % home]["pop"], **{k: s[k] for k in ("n_window", "sem_window", "n_10ms", "sem", "lost_10ms", "P0", "photons", "times_us", "n_t", "sem_t", "ground")})
            print("%s: <n> = %.4f +- %.4f from 7 to 10 ms, %.4f +- %.4f after 10 ms, %.3f in the home sublevel, lost %.3f, %.0f photons" % (
                name, s["n_window"], s["sem_window"], s["n_10ms"], s["sem"], out[name]["share_home"], s["lost_10ms"], s["photons"]), np.round(x, 3).tolist(), flush=True)
    before = O.load(RESULTS, "clouds.json")["clouds"] if os.path.exists(os.path.join(RESULTS, "clouds.json")) else {}
    O.save(RESULTS, "clouds.json", dict(clouds={**before, **out}))


EMPTYING_UM = np.arange(0.0, 14.1, 2.0)


def _emptying(job):
    """{sublevel: decay rate (1/s)} of the sublevels of the lower ground level at the distance r from the axis in the axial ground level, from the eigenvalues of the effective Hamiltonian"""
    name, x, line, r = job
    p = problem(name)
    s = p.settings(np.array(x))
    if not line:                                                   # without the weak line and its returned copy
        s = replace(s, fixed=tuple(t for t in s.fixed if not t.name.startswith("dark-state pump")))
    L = cloud.Site(p, r).build(s, 1, None)
    lam, R = np.linalg.eig(L.Heff)
    share, out = np.abs(R) ** 2 / np.sum(np.abs(R) ** 2, axis=0), {}
    for k in range(len(lam)):
        i = int(np.argmax(share[:len(structure.STATES), k]))
        if share[i, k] > 0.5 and structure.STATES[i][0] == 1:
            out["%d,%+d" % structure.STATES[i]] = float(-2e6 * lam[k].imag)
    return out


def emptying(names=("D1 stretched", "D2 stretched")):
    found = O.load(RESULTS, "clouds.json")["clouds"]
    jobs = [(name, found[name]["x"], line, float(r)) for name in names for line in (False, True) for r in EMPTYING_UM]
    with Pool(WORKERS) as pool:
        v = pool.map(_emptying, jobs, chunksize=1)
    out = {name: {"with the line" if line else "without it": [q for q, j in zip(v, jobs) if (j[0], j[2]) == (name, line)] for line in (False, True)} for name in names}
    O.save(RESULTS, "emptying.json", dict(r_um=EMPTYING_UM.tolist(), clouds=out))
    for name, q in out.items():
        for way, rows in q.items():
            print(name, way, "at %.0f um:" % EMPTYING_UM[4], {g: round(a) for g, a in rows[4].items()}, flush=True)


ERRORS = [("extinction", 20.0, 0.0), ("extinction", 20.0, 180.0)] + [("field", s * v, 0.0) for v in (10.0, 20.0) for s in (-1, 1)]          # dB and phase (degrees), or mG
MORE = {"D1 end": [("field", s * v, 0.0) for v in (50.0, 100.0) for s in (-1, 1)]}          # of the cloud near zero field


def errors(names=("D2 stretched", "D1 stretched", "D1 end")):
    """the clouds at their settings in light whose two beams carry the opposite circular polarization, and with an error of the field"""
    found, out = O.load(RESULTS, "clouds.json")["clouds"], {}
    with Pool(WORKERS) as pool:
        for name in names:
            x, home, count, cases = np.array(found[name]["x"]), HOME[CLOUDS[name][0]], 1100, ERRORS + MORE.get(name, [])
            problems = [problem(name, extinction_dB=v, phase_deg=phase) if kind == "extinction" else problem(name, field_error_G=1e-3 * v) for kind, v, phase in cases]
            rows = [keep.unit(UNITS, "error_%s_%s_%g_%g" % (UNIT[name], *e), [x.tolist(), list(e), count], lambda: (lambda s: {k: s[k] for k in ("n_window", "sem_window", "lost_10ms", "photons")})(
                EN.evaluate(p, [x], count, "rb85 final", pool, state=home, numerics=dict(CASES[name][5], batch=count // 10))[0])) for e, p in zip(cases, problems)]
            out[name] = [dict(kind=k, value=v, phase_deg=phase, **r) for (k, v, phase), r in zip(cases, rows)]
            for r in out[name]:
                print(name, r["kind"], r["value"], r["phase_deg"], "%.4f +- %.4f" % (r["n_window"], r["sem_window"]), flush=True)
    before = O.load(RESULTS, "errors.json")["clouds"] if os.path.exists(os.path.join(RESULTS, "errors.json")) else {}
    O.save(RESULTS, "errors.json", dict(count=1100, clouds={**before, **out}))


FINER = dict(nodes=64, levels=20, step_us=1.0)


def models(names=("D1 stretched", "D2 stretched")):
    """the clouds at their settings with the numerics of the final clouds, with FINER ones, and with the probe and the control coherent on their pair alone (the block model)"""
    found, out, count = O.load(RESULTS, "clouds.json")["clouds"], {}, 1100
    with Pool(WORKERS) as pool:
        for name in names:
            x, home, base = np.array(found[name]["x"]), HOME[CLOUDS[name][0]], CASES[name][5]
            out[name] = []
            for kind, whole, num in (("as in the final cloud", True, base), ("finer", True, dict(base, **FINER)), ("block", False, base)):
                r = keep.unit(UNITS, "model_%s_%s" % (UNIT[name], kind.replace(" ", "_")), [x.tolist(), num, count], lambda: (lambda s: {k: s[k] for k in ("n_window", "sem_window", "lost_10ms")})(
                    EN.evaluate(problem(name, whole), [x], count, "rb85 final", pool, state=home, numerics=dict(num, batch=count // 10))[0]))
                out[name].append(dict(kind=kind, **r))
                print(name, kind, "%.4f +- %.4f" % (r["n_window"], r["sem_window"]), flush=True)
    O.save(RESULTS, "models.json", dict(count=count, finer=FINER, clouds=out))


FOURTH, PATHS_UM = (((2, 2), (3, 3)),), (0.0, 8.0)                  # the control from |3,+2> to |4',+3>, by the labels of the levels


def _still(job):
    """<n> after 10 ms of an atom at rest at the distance r from the axis, without the transitions off"""
    r, off, x = job
    p = problem("D2 stretched")
    d1.COUPLINGS_OFF = off
    try:
        site = cloud.Site(p, r)
        L = site.build(p.settings(np.array(x)), 8, 3)
        return float(MF.occupation(L, L.evolve_quick(site._model.start(L, par.STARTS["default"][1], state=HOME["along"]), 1e4, order=8, tol=1e-6)))
    finally:
        d1.COUPLINGS_OFF = ()


def paths():
    x = O.load(RESULTS, "clouds.json")["clouds"]["D2 stretched"]["x"]
    jobs = [(r, off, x) for r in PATHS_UM for off in ((), FOURTH)]
    with Pool(min(WORKERS, len(jobs))) as pool:
        n = keep.unit(UNITS, "paths", [PATHS_UM, x], lambda: pool.map(_still, jobs, chunksize=1))
    O.save(RESULTS, "paths.json", dict(rows=[dict(r_um=r, without=bool(off), n_10ms=v) for (r, off, _), v in zip(jobs, n)]))
    print([(r, bool(off), round(v, 4)) for (r, off, _), v in zip(jobs, n)], flush=True)


def headline():
    q = O.load(RESULTS, "clouds.json")["clouds"]["D2 stretched"]
    O.save(RESULTS, "headline.json", dict(n_window=q["n_window"], sem=q["sem_window"], P0_10ms=q["P0"], label="%s, ⁸⁵Rb", start="default", what="85Rb on the D2 line, stretched pair"))


STAGES = dict(levels=levels, clouds=clouds, emptying=emptying, errors=errors, models=models, paths=paths, headline=headline)

if __name__ == "__main__":
    if sys.argv[1:] in (["-h"], ["--help"]):
        sys.exit(print(__doc__))
    for name in sys.argv[1:] or list(STAGES):
        print(name, flush=True)
        if ":" in name:
            name, arg = name.split(":")
            STAGES[name]((arg.replace("_", " "),))
        else:
            STAGES[name]()
