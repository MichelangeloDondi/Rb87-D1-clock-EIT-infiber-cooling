"""The computations of chapter 16. Each stage writes files in results/, which plots.py and checks.py read:

    python run.py light         results/light.json     three clouds against the fraction R of the forward light that returns to the atoms, with the settings searched again
                                                        at each value, and with those of the design held
    python run.py power         results/power.json     the first and the last of them against the power of the two lattice beams
    python run.py whole         results/whole.json     the cloud of the design in a deeper lattice searched once more, with the whole tensor light shift and with the field free
    python run.py tensor        results/tensor.json    the same cloud before that search, with the whole tensor light shift and with its diagonal part alone
    python run.py lowered       results/lowered.json   the cloud of the design after a capture at 0.5 W per beam, with the power lowered before the cooling
    python run.py returned      results/returned.json  three configurations of core.optima with every setting free at each R, the shift of the acousto-optic modulator included, and with the settings of R = 0.5 held
    python run.py headline      results/headline.json  the cloud at the lowest R that the present fiber may give, for the first page
    python run.py cause         results/cause.json     the cloud of the design at a low R with one of the two repumpers, or both, at its power for R = 0.5

The clouds are those of the chapters before: the second tone on the EOM on both lines (chapter 13) and the D1 line without a pump (chapter 10). A search is that of
core.ensemble.search_rounds and starts from the settings that the value next to it, closer to the design, has reached. On the D2 line it uses the block model, whose
trajectories are three times faster, and the final clouds hold the whole tensor light shift. The power of the lattice is a parameter of config.py.
Each of its values therefore runs in processes that set it before anything else is imported. RUN_WORKERS sets the number of processes (default 10).
"""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import json
import subprocess
import sys
from dataclasses import dataclass, fields, replace
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.dirname(ROOT))
import config                                                      # noqa: E402

DESIGN_W = config.TRAP_POWER_W
config.TRAP_POWER_W = float(os.environ.get("LATTICE_POWER_W", DESIGN_W))          # the power of each lattice beam in this process and in its workers
import numpy as np                                                 # noqa: E402
from core import ensemble as EN, keep, optics as OP, optimize as O, pumping as PU, trap          # noqa: E402

RESULTS, UNITS = os.path.join(HERE, "results"), os.path.join(HERE, "units")
WORKERS = int(os.environ.get("RUN_WORKERS", "10"))
CAMPAIGN = "chapter 15"                                            # the name from which the random numbers of these clouds derive
CLOUDS = ("D2 tone", "D1 tone", "D1")                              # the design of chapter 13, the same light on the D1 line, and the D1 line without a pump
LIGHT_R = (0.35, 0.25, 0.15, 0.08)                                 # below the 0.5 of the design
POWER_W = ((1.0, 2.0), (0.25,))                                    # of each lattice beam, away from the 0.5 W of the design in both directions
SEARCH_COUNT, FINAL_COUNT = {"D1": 1100, "D2": 1100}, {"D1": 4400, "D2": 2200}
STEPS = (0.08, 0.1, 20.0, 15.0, 25.0, 0.0, 0.2, 5.0, 0.25)         # of a round, those of chapter 14: Delta, the probe ratio, epsilon, delta_eff, f_A, R, the field, and the
SEARCHED = {"D2 tone": (0, 1, 2, 3, 8), "D1 tone": (0, 1, 2, 3, 8), "D1": (0, 1, 2, 3)}          # detuning and the Rabi frequency of the pump. Those that move
ROUNDS = 3


def problem(name, tensor=None):
    """the problem of a cloud, on the D2 line with the whole tensor light shift unless tensor selects the block model"""
    return PU.PumpProblem(name[:2], "eom", tensor=tensor) if "tone" in name else EN.problem(name, tensor)


def design(name):
    """the settings of the cloud in its chapter"""
    if name == "D1":
        return np.array(O.load(os.path.join(ROOT, "10_trajectories", "results"), "optimum.json")["refinement"]["x"], float)[:7]
    rows = O.load(os.path.join(ROOT, "13_second_drive", "results"), "final.json")["lines"][name[:2]]["rows"]
    return np.array(next(r["x"] for r in rows if r["name"].startswith("second tone")), float)


def numerics(name, count):
    """the parameters of the trajectories of a final cloud, in batches that keep every process busy"""
    return dict(EN.FAST_TENSOR if name[:2] == "D2" else EN.FAST, batch=count // 10)


def short(s):
    """the numbers of a final cloud, with the share and the <n> of its atoms in |1,-1> and their axial levels in each ring of the core, which the Raman pulse of chapter 15
    reads"""
    home = s["ground"]["1,-1"]
    return dict({k: s[k] for k in ("n_window", "sem_window", "n_10ms", "sem", "lost_10ms", "P0", "photons")}, share_1m1=home["pop"], n_1m1=home["n"],
                joint_1m1=[[float("%.3g" % v) for v in ring] for ring in s["joint"]["1,-1"]])


def settle(name, label, x, pool):
    """the settings searched from x, and the final cloud there and at the settings of the design with the R of x, all at the lattice power of this process"""
    line, x = name[:2], np.array(x, float)
    p, quick = problem(name), problem(name, "diagonal")
    tag = "%s_%s" % (name.replace(" ", "_"), label)
    steps = np.array(STEPS)[:len(x)]
    q = EN.search_rounds([quick], x, steps, SEARCHED[name], SEARCH_COUNT[line], CAMPAIGN + " search", pool, dict(EN.FAST, batch=SEARCH_COUNT[line] // 2), ROUNDS,
                         lambda k, compute: keep.unit(UNITS, "search_%s_%d" % (tag, k), [x.tolist(), steps.tolist()], compute), getattr(quick, "accepts", lambda y: True))
    held = design(name)
    held[5] = x[5]
    points = [np.array(q["x"]), held]
    out = keep.unit(UNITS, "final_%s" % tag, [[y.tolist() for y in points], FINAL_COUNT[line]], lambda: [short(s) for s in EN.evaluate(
        p, points, FINAL_COUNT[line], CAMPAIGN + " final", pool, numerics=numerics(name, FINAL_COUNT[line]))])
    return dict(x=q["x"], rounds=len(q["rounds"]), searched=out[0], held=out[1], depth_uK=float(trap.depth_uK()), axial_kHz=float(trap.axial_frequency_kHz()))


def light(names=CLOUDS):
    out = {}
    with Pool(WORKERS) as pool:
        for name in names:
            x, rows = design(name), []
            for R in LIGHT_R:
                x[5] = np.log10(R)
                rows.append(dict(R=R, **settle(name, "R%g" % R, x, pool)))
                x = np.array(rows[-1]["x"])
                print(name, "R = %g" % R, "searched %.4f, held %.4f" % (rows[-1]["searched"]["n_window"], rows[-1]["held"]["n_window"]), flush=True)
            out[name] = rows
    save("light.json", out)


def save(name, out):
    """writes the clouds out into results/NAME beside those that this run did not compute"""
    path = os.path.join(RESULTS, name)
    before = O.load(RESULTS, name)["clouds"] if os.path.exists(path) else {}
    O.save(RESULTS, name, dict(search_count=SEARCH_COUNT, final_count=FINAL_COUNT, clouds={**before, **out}))


def power(names=("D2 tone", "D1")):
    out = {}
    for name in names:
        rows = []
        for way in POWER_W:
            x = design(name).tolist()
            for P in way:
                r = subprocess.run([sys.executable, os.path.abspath(__file__), "power_case"], capture_output=True, text=True, cwd=HERE,
                                   env=dict(os.environ, LATTICE_POWER_W="%g" % P, LATTICE_CASE=json.dumps([name, x])))
                if r.returncode:
                    sys.exit(r.stderr[-2000:])
                rows.append(dict(power_W=P, **json.loads(r.stdout.strip().splitlines()[-1])))
                x = rows[-1]["x"]
                print(name, "%g W" % P, "searched %.4f, held %.4f" % (rows[-1]["searched"]["n_window"], rows[-1]["held"]["n_window"]), flush=True)
        out[name] = sorted(rows, key=lambda q: q["power_W"])
    save("power.json", out)


def power_case():
    name, x = json.loads(os.environ["LATTICE_CASE"])
    with Pool(WORKERS) as pool:
        print(json.dumps(settle(name, "P%g" % config.TRAP_POWER_W, x, pool)))


@dataclass(frozen=True)
class Changed(OP.TwoTone):
    """the settings of the second tone on the EOM with the Rabi frequency of the tones named in factors, pairs (name, factor), multiplied. The probe follows the light shifts"""
    factors: tuple = ()

    def lines(self, *args):
        out, modulators = super().lines(*args)
        factor = dict(self.factors)
        return [replace(t, rabi0_MHz=factor.get(t.name, 1.0) * t.rabi0_MHz) for t in out], modulators


class ChangedProblem(PU.PumpProblem):
    def __init__(self, line, factors):
        super().__init__(line, "eom")
        self.factors = tuple(factors)

    def _settings(self, x):
        s = super()._settings(x)
        return Changed(**{f.name: getattr(s, f.name) for f in fields(s)}, factors=self.factors)


CAUSE_R = 0.15
CAUSES = (("every tone", ()), ("F = 1 repumper as at R = 0.5", ("F = 1 repumper",)), ("F = 2 repumper as at R = 0.5", ("F = 2 repumper",)),
          ("both as at R = 0.5", ("F = 1 repumper", "F = 2 repumper")))


def cause():
    x, ratio = design("D2 tone"), np.sqrt(CAUSE_R / 0.5)
    x[5] = np.log10(CAUSE_R)
    factor = {"F = 1 repumper": ratio, "F = 2 repumper": 1 / ratio}          # their amplitudes are Omega_p / R^(1/2) and Omega_c R^(1/2)
    points = [(ChangedProblem("D2", [(n, factor[n]) for n in names]), x) for _, names in CAUSES]
    with Pool(WORKERS) as pool:
        out = keep.unit(UNITS, "cause", [x.tolist(), CAUSES, FINAL_COUNT["D2"]], lambda: [short(s) for s in EN.evaluate(
            None, points, FINAL_COUNT["D2"], CAMPAIGN + " final", pool, numerics=numerics("D2", FINAL_COUNT["D2"]))])
    for (name, _), q in zip(CAUSES, out):
        print("%-32s <n> = %.4f +- %.4f, |1,-1> holds %.3f" % (name, q["n_window"], q["sem_window"], q["share_1m1"]), flush=True)
    O.save(RESULTS, "cause.json", dict(R=CAUSE_R, x=x.tolist(), rows=[dict(name=name, tones=names, **{k: v for k, v in q.items() if k != "joint_1m1"}) for (name, names), q in zip(CAUSES, out)]))


TENSOR_W = 1.0
WHOLE_COUNT, WHOLE_STEPS = 600, (0.08, 0.1, 20.0, 15.0, 25.0, 0.0, 3.0, 5.0, 0.25)          # one round in the whole model, with the field free in steps of 3 G


def whole():
    """one more round of the search at TENSOR_W per beam from the settings of the block model, with the whole tensor light shift of 5P3/2, and the final cloud where it ends"""
    x = next(r["x"] for r in O.load(RESULTS, "power.json")["clouds"]["D2 tone"] if r["power_W"] == TENSOR_W)
    r = subprocess.run([sys.executable, os.path.abspath(__file__), "whole_case"], capture_output=True, text=True, cwd=HERE, env=dict(os.environ, LATTICE_POWER_W="%g" % TENSOR_W, LATTICE_CASE=json.dumps(x)))
    if r.returncode:
        sys.exit(r.stderr[-2000:])
    out = json.loads(r.stdout.strip().splitlines()[-1])
    O.save(RESULTS, "whole.json", dict(power_W=TENSOR_W, start=x, search_count=WHOLE_COUNT, final_count=FINAL_COUNT["D2"], **out))
    print("%g W: <n> = %.4f +- %.4f, lost %.3f" % (TENSOR_W, out["cloud"]["n_window"], out["cloud"]["sem_window"], out["cloud"]["lost_10ms"]), np.round(out["x"], 3).tolist(), flush=True)


def whole_case():
    p, x = problem("D2 tone"), np.array(json.loads(os.environ["LATTICE_CASE"]), float)
    with Pool(WORKERS) as pool:
        q = EN.search_rounds([p], x, np.array(WHOLE_STEPS), (0, 1, 2, 3, 6, 8), WHOLE_COUNT, CAMPAIGN + " search", pool, dict(EN.FAST_TENSOR, batch=WHOLE_COUNT // 5), 1,
                             lambda k, compute: keep.unit(UNITS, "whole_%d" % k, [x.tolist(), WHOLE_STEPS], compute), p.accepts)
        cloud = keep.unit(UNITS, "whole_final", [q["x"], FINAL_COUNT["D2"]], lambda: short(EN.evaluate(
            p, [np.array(q["x"])], FINAL_COUNT["D2"], CAMPAIGN + " final", pool, numerics=numerics("D2 tone", FINAL_COUNT["D2"]))[0]))
    print(json.dumps(dict(x=q["x"], difference=q["rounds"][-1]["difference"], difference_sem=q["rounds"][-1]["difference_sem"], cloud=cloud)))


def tensor():
    """the cloud of the design at TENSOR_W per beam, at its searched settings, with the whole tensor light shift of 5P3/2 and with its diagonal part alone, on the same atoms"""
    x = next(r["x"] for r in O.load(RESULTS, "power.json")["clouds"]["D2 tone"] if r["power_W"] == TENSOR_W)
    r = subprocess.run([sys.executable, os.path.abspath(__file__), "tensor_case"], capture_output=True, text=True, cwd=HERE, env=dict(os.environ, LATTICE_POWER_W="%g" % TENSOR_W, LATTICE_CASE=json.dumps(x)))
    if r.returncode:
        sys.exit(r.stderr[-2000:])
    out = json.loads(r.stdout.strip().splitlines()[-1])
    O.save(RESULTS, "tensor.json", dict(power_W=TENSOR_W, x=x, **out))
    print("%g W: <n> = %.4f +- %.4f with the whole tensor light shift, %.4f +- %.4f with its diagonal part" % (
        TENSOR_W, out["full"]["n_window"], out["full"]["sem_window"], out["diagonal"]["n_window"], out["diagonal"]["sem_window"]), flush=True)


def tensor_case():
    x, num = json.loads(os.environ["LATTICE_CASE"]), dict(EN.FAST_TENSOR, batch=FINAL_COUNT["D2"] // 10)
    keys = ("n_window", "sem_window", "n_10ms", "sem", "lost_10ms", "P0", "photons")
    cases = dict(full=problem("D2 tone"), diagonal=problem("D2 tone", "diagonal"))
    q = cases["diagonal"]                                          # every coherence and the interference of the paths as in the whole model
    q.coherent = q.every_path = True
    q._models.clear()
    with Pool(WORKERS) as pool:
        print(json.dumps({kind: {k: s[k] for k in keys} for kind, p in cases.items() for s in EN.evaluate(
            p, [np.array(x)], FINAL_COUNT["D2"], CAMPAIGN + " final", pool, numerics=num)}))


LOWERED_W, LOWERED_STARTS, RAMP_US = (0.5, 0.35, 0.25, 0.18, 0.125), ("default", "colder"), 3000.0          # the power during the cooling of atoms captured at the power of the design
OTHER_RAMPS_US = (1000.0, 10000.0)                                 # ramps that test how the atoms that stay depend on the duration
CAPTURED = 6600                                                    # atoms at the start of the ramp, of which FINAL_COUNT of those that stay are followed


def lowered_settings(power_W):
    """the settings y of core.optima of the clock pair in the light of an EOM, with every one of them searched in the lattice of this power at 1064 nm (chapter 28)"""
    return O.load(os.path.join(ROOT, "28_lattice_map", "results"), "optima.json")["rows"]["D2 clock, EOM|1064|%g" % power_W]["y"]


def lowered():
    """the design of chapter 13 after a capture at DESIGN_W per beam, with the power lowered in RAMP_US before the cooling (core.lowering)"""
    rows = []
    for start in LOWERED_STARTS:
        cld = EN.cloud(CAPTURED, CAMPAIGN + " lowered", EN.FAST_TENSOR["levels"], start)
        path = os.path.join(UNITS, "captured_%s.npz" % start)
        os.makedirs(UNITS, exist_ok=True)
        np.savez(path, pos=cld.pos, vel=cld.vel, levels=cld.levels, weight=(cld.weights / cld.counts)[cld.atom])
        for P in LOWERED_W:
            x = lowered_settings(P)
            r = subprocess.run([sys.executable, os.path.abspath(__file__), "lowered_case"], capture_output=True, text=True, cwd=HERE, env=dict(os.environ, LATTICE_POWER_W="%g" % P, LATTICE_CASE=json.dumps([path, start, x])))
            if r.returncode:
                sys.exit(r.stderr[-2000:])
            rows.append(dict(start=start, power_W=P, **json.loads(r.stdout.strip().splitlines()[-1])))
            q = rows[-1]
            print("%s, %g W: %.3f of the atoms stay, <n> = %.4f +- %.4f, lost %.3f" % (start, P, q["stay"], q["cloud"]["n_window"], q["cloud"]["sem_window"], q["cloud"]["lost_10ms"]), flush=True)
    O.save(RESULTS, "lowered.json", dict(captured_W=DESIGN_W, ramp_us=RAMP_US, captured=CAPTURED, count=FINAL_COUNT["D2"], rows=rows))


def lowered_case():
    from core import lowering as LO, optima as OP
    path, start, x = json.loads(os.environ["LATTICE_CASE"])
    p, y = OP.point("D2 clock, EOM", x)
    q, count = np.load(path), FINAL_COUNT["D2"]
    pos, vel, stay = LO.lower(q["pos"], q["vel"], q["levels"], DESIGN_W, RAMP_US)
    w = np.where(stay, q["weight"], 0.0)
    pick = np.random.default_rng(16).choice(len(w), size=min(count, int(stay.sum())), replace=False, p=w / w.sum())
    T_radial, n_start = LO.temperatures(pos, vel, q["levels"], stay)
    share = lambda kept: float(np.where(kept, q["weight"], 0.0).sum() / q["weight"].sum())
    others = {"%g" % T: share(LO.lower(q["pos"], q["vel"], q["levels"], DESIGN_W, T)[2]) for T in OTHER_RAMPS_US}
    with Pool(WORKERS) as pool:
        s = keep.unit(UNITS, "lowered_%s_P%g" % (start, config.TRAP_POWER_W), [x, len(pick), RAMP_US], lambda: short(EN.evaluate(
            p, [y], len(pick), CAMPAIGN + " lowered", pool, numerics=numerics("D2 tone", len(pick)), atoms=LO.Atoms(pos[pick], vel[pick], q["levels"][pick]))[0]))
    print(json.dumps(dict(x=x, stay=share(stay), stay_after=others, radial_uK=T_radial, n_start=n_start, depth_uK=float(trap.depth_uK()), cloud={k: v for k, v in s.items() if k != "joint_1m1"})))


RETURNED_R, SEARCHED_ALIKE = (0.5, 0.35, 0.25, 0.15, 0.08), ("D2 clock, EOM", "D2 stretched, EOM", "D1 clock, EOM")          # the fractions and the configurations of the stage returned
RETURNED_CLOUDS, RETURNED_PROCESSES = 2, int(os.environ.get("RUN_PROCESSES", "8"))


def returned_case():
    """one job of the stage returned: a search with every setting free at one returned fraction, or one cloud"""
    from core import lattices, level_rates as LR, optima as OPT
    q = lattices.case()
    os.environ[OPT.RETURNED], OPT.R = "%g" % q["R"], float(np.log10(q["R"]))          # for the processes of the pool as well
    here = "%s_R%g" % (q["name"].replace(", ", "_").replace(" ", "_"), q["R"])
    out = dict(name=q["name"], R=q["R"], held=q.get("held", False))
    if "starts" in q:
        def compute():
            LR.orbits("default", OPT.FINE["count"])
            with Pool(RETURNED_PROCESSES) as pool:
                return OPT.search(q["name"], q["starts"], pool, best=q["best"])
        out.update(keep.unit(UNITS, "returned_%s_%d" % (here, q["turn"]), [q["starts"], q["best"]], compute))
        print("%-20s R = %g, turn %d: %.4f from" % (q["name"], q["R"], q["turn"], out["n"]), [None if v is None else round(v, 4) for v in out["starts"]], np.round(out["y"], 2).tolist(), flush=True)
    else:
        out.update(k=q["k"], **OPT.cloud(UNITS, "returned_%s_%s_%d" % ("held" if q["held"] else "cloud", here, q["k"]), q["name"], q["y"], q["k"]))
    print(json.dumps(out))


def returned():
    """the configurations with every setting of the light and of the field free at each returned fraction, and with the settings of R = 0.5 held"""
    from core import lattices, optima as OPT
    study, found = O.load(os.path.join(ROOT, "28_lattice_map", "results"), "optima.json")["rows"], {}
    lattice, workers = (config.TRAP_WAVELENGTH_NM, DESIGN_W, None), max(1, WORKERS // RETURNED_PROCESSES)
    for turn in range(3):
        jobs = []
        for name in SEARCHED_ALIKE:
            for i, r in enumerate(RETURNED_R):
                near = [found[name, RETURNED_R[k]]["y"] for k in (i - 1, i + 1) if 0 <= k < len(RETURNED_R) and (name, RETURNED_R[k]) in found]
                starts = [study["%s|1064|0.5" % name]["y"]] + OPT.KNOWN[name] if not turn else [found[name, r]["y"]] + near
                jobs.append((*lattice, dict(name=name, R=r, starts=starts, best=2 if not turn else 1, turn=turn)))
        for q in lattices.farm(__file__, jobs, workers, "returned_case"):
            if (q["name"], q["R"]) not in found or q["n"] < found[q["name"], q["R"]]["n"]:
                found[q["name"], q["R"]] = q
    jobs = [(*lattice, dict(name=name, R=r, y=found[name, 0.5 if held else r]["y"], k=k, held=held)) for name in SEARCHED_ALIKE for r in RETURNED_R for held in (False, True) for k in range(RETURNED_CLOUDS) if r != 0.5 or not held]
    points = {}
    for q in lattices.farm(__file__, jobs, WORKERS, "returned_case"):
        points.setdefault((q["name"], q["R"], q["held"]), []).append(q)
    rows = []
    for (name, r, held), c in points.items():
        n, e = (np.array([v[k] for v in c]) for k in ("n_window", "sem_window"))
        rows.append(dict(name=name, R=r, held=held, y=found[name, 0.5 if held else r]["y"], estimate=found[name, r]["n"] if not held else None, n_window=float(n.mean()), sem_window=float(np.sqrt(np.mean(e ** 2) / len(e))),
                         **{k: float(np.mean([v[k] for v in c])) for k in ("n_10ms", "lost_10ms", "P0", "photons", "home")}))
        print("%-20s R = %g %s: %.4f +- %.4f, lost %.3f" % (name, r, "held" if held else "searched", rows[-1]["n_window"], rows[-1]["sem_window"], rows[-1]["lost_10ms"]), flush=True)
    O.save(RESULTS, "returned.json", dict(names={n: OPT.box(n)[0] for n in SEARCHED_ALIKE}, rows=rows))


def headline():
    """the clock pair with the little light that the present fiber would return, with every setting optimized for it, for the map of the chapters"""
    q = next(r for r in O.load(RESULTS, "returned.json")["rows"] if (r["name"], r["R"], r["held"]) == ("D2 clock, EOM", CAUSE_R, False))
    O.save(RESULTS, "headline.json", dict(n_window=q["n_window"], sem=q["sem_window"], P0_10ms=q["P0"], label="%%s at R = %g" % CAUSE_R, start="default", what="D2 line, clock pair with one EOM, every setting optimized for R = %g" % CAUSE_R))


STAGES = dict(light=light, power=power, cause=cause, tensor=tensor, whole=whole, lowered=lowered, returned=returned, headline=headline)

if __name__ == "__main__":
    if sys.argv[1:] in (["-h"], ["--help"]):
        sys.exit(print(__doc__))
    if sys.argv[1:] in (["power_case"], ["tensor_case"], ["whole_case"], ["lowered_case"], ["returned_case"]):
        dict(power_case=power_case, tensor_case=tensor_case, whole_case=whole_case, lowered_case=lowered_case, returned_case=returned_case)[sys.argv[1]]()
    else:
        for name in sys.argv[1:] or list(STAGES):
            print(name, flush=True)
            if ":" in name:                                       # one cloud of a stage: light:D2_tone
                name, arg = name.split(":")
                STAGES[name]((arg.replace("_", " "),))
            else:
                STAGES[name]()
