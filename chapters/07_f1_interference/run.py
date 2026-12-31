"""The computations of chapter 7. Each stage writes files in results/, which plots.py and checks.py read:

    python run.py optimum       results/optimum*.json       the optimum for each start, and the curves at it
    python run.py resume        results/optimum*.json       continues a search that ended at its limit of iterations
    python run.py restart       results/optimum.json        the default start searched again with the acousto-optic shift of opposite sign
    python run.py continue      results/optimum.json        continues a recorded search from another start until it converges
    python run.py highfield     results/optimum.json        the default start searched again from the optimum at high field of chapter 6
    python run.py tolerance     results/highfield.json      at the optimum at high field: <n> with the tones held against the axial field
                                                            and a field across the axis, and with the field reversed
    python run.py sweep         results/field_sweep.json    <n> after 10 ms against the axial field, 1 mG to 50 G, at the two optima
    python run.py map           results/map.json            <n> after 10 ms and stationary over the detuning and the probe ratio
    python run.py validation    results/validation*.json    convergence
    python run.py transfer      results/transfer.json       <n> after 10 ms from each start at the settings of the default optimum
    python run.py previous      results/previous.json       <n>(t) with the laboratory tones of the optimum of chapter 6, in the model of
                                                            this chapter
    python run.py field         results/field.json          <n> after 10 ms against the magnetic field, and averaged over field noise
    python run.py near          results/field.json          adds the axial field about zero in finer steps
    python run.py fixed         results/field.json          the same with the four tones held at their frequencies at the optimum
    python run.py refine        results/refined_field.json  the field and delta_eff of the optimum refined to 1 mG and 0.05 kHz
    python run.py highcurves    results/optimum_highfield.json  the curves and scans of the optimum at high field, as for the optimum near
                                                            zero field, and the internal populations against time at both
    python run.py sidebands     results/sidebands.json      <n> after 10 ms at the default optimum with the sidebands of the electro-optic
                                                            modulator that the model omits (orders -2, -1 and +2) added as tones
    python run.py start_states  results/start_states.json  <n>(t) at the default optimum from four internal states: |1,-1> and
                                                            equal mixtures over F = 1, F = 2 and all eight ground sublevels
    python run.py far           results/far.json            <n> at the optimum with the laboratory tones held, with and without the
                                                            couplings of the tones to the other ground hyperfine level
    python run.py fixed_power   results/fixed_power.json    <n> against the effective two-photon detuning with the powers of the four
                                                            tones held
    python run.py populations   results/populations.json    the populations of the ground sublevels against time to 1 s and stationary,
                                                            at the default optimum
    python run.py               all of them, in the order that produced the stored results

The model is that of chapter 6 with the excited sublevels |1',0> and |1',+1> added to the two coherent blocks (core.d1.CLOCK_F1_BLOCK and
SECOND_F1_BLOCK), so that the probe and the control drive each Lambda system through F' = 1 as well as F' = 2, with the magnetic field a
setting as in chapter 6. The paths through F' = 1 are 840 MHz from resonance and move the optimum little, so that the search for the default
start begins at the optimum of chapter 6 with steps four times smaller, as those for the colder and hotter starts do from the default
optimum; each search doubles the step of a coordinate along which it moves twice in a row. The default search is repeated from its optimum
with the acousto-optic shift f_A of the opposite sign, and from the optimum at high field of chapter 6, within +-50 G; the better optimum is
kept with the others recorded. RUN_WORKERS sets the number of processes (default
8; each holds less than 0.5 GB); fourteen, the number of evaluations of one iteration, use all the cores of a ten-core processor.
"""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import time
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
from core import d1, manifold as MF, optimize as O, parameters as par, trap          # noqa: E402

PROBLEM = d1.FieldProblem(trap.depth_MHz(), blocks=(d1.CLOCK_F1_BLOCK, d1.SECOND_F1_BLOCK))
PROBLEM.sidebands = True
PROBLEM.bounded = (5,)                            # the back-reflection may sit at its engineering bound R = 0.5
PROBLEM.B_RANGE_G = 50.0                          # the field ranges over +-50 G, as in chapter 6, for the search from its optimum at high field
PROBLEM.lower[6], PROBLEM.upper[6] = -PROBLEM.B_RANGE_G, PROBLEM.B_RANGE_G
RESULTS = os.path.join(HERE, "results")
PREVIOUS = os.path.join(os.path.dirname(HERE), "06_second_dark_state", "results")
STARTS = list(par.STARTS)


def first_point(start):
    """the coordinates where the search begins: the optimum of chapter 6, or for the colder and hotter starts the optimum of the default
    start"""
    if start != "default":
        return np.array(O.load(RESULTS, "optimum.json")["refinement"]["x"])
    return np.array(O.load(PREVIOUS, "optimum.json")["refinement"]["x"])


def chapter6():
    """the problem of chapter 6, with its blocks, sidebands and bounds, in whose model the tones of its optimum are placed. The paths through
    F' = 1 that this chapter makes coherent leave the light shifts by which the settings place the probe (core.d1.clock_shifts), so that the
    coordinates of that optimum place the probe of this chapter elsewhere; the previous stage therefore holds the tones themselves"""
    p = d1.FieldProblem(trap.depth_MHz())
    p.sidebands = True
    p.bounded = (5,)
    return p


def run_sidebands():
    """<n> after 10 ms at the default optimum without and with the sidebands of the electro-optic modulator that the model omits, added as
    tones (core.d1.all_sidebands), the largest Raman coupling of their two-photon resonant pairs relative to that of the probe and the
    control, and the share of the power of each beam in the orders the model omits, 1 - J0(beta)^2 - J1(beta)^2: written to sidebands.json"""
    from scipy.special import jv
    x = np.array(O.load(RESULTS, "optimum.json")["refinement"]["x"])
    s = PROBLEM.settings(x)
    mod = s.modulator(PROBLEM.model)
    r = d1.all_sidebands(PROBLEM, s, "default")
    O.save(RESULTS, "sidebands.json", dict(
        x=x.tolist(), beta=float(mod["beta"]), f_eom_MHz=float(mod["f_eom_MHz"]), orders=[-2, -1, 2],
        omitted_power_share=float(1 - jv(0, mod["beta"]) ** 2 - jv(1, mod["beta"]) ** 2), n_10ms=float(r["n_10ms"]),
        n_10ms_all=float(r["n_10ms_all"]), change=float(r["n_10ms_all"] / r["n_10ms"] - 1), raman_ratio=float(r["raman_ratio"])))


def run_fixed_power(workers=None):
    """<n> after 10 ms and stationary against the effective two-photon detuning with the powers of the four tones held. delta_eff changes by
    d and epsilon by -d, which leaves the Rabi frequency of every tone unchanged (checked to 1e-12) and moves the frequencies of the
    tones; the scan of the optimum (core.manifold.run_optimum) holds epsilon instead, so that its powers change with delta_eff. Written to
    fixed_power.json with the settings of each point"""
    from concurrent.futures import ProcessPoolExecutor
    x = np.array(O.load(RESULTS, "optimum.json")["refinement"]["x"])
    s = PROBLEM.settings(x)
    nominal = PROBLEM.describe(s)
    rabi = [k for k in nominal if k.startswith("rabi0_")]
    points = []
    for d in np.linspace(-12.0, 12.0, 21):
        y = PROBLEM.with_delta(x, d)
        y[2] -= d
        here = PROBLEM.describe(PROBLEM.settings(y))
        if max(abs(here[k] / nominal[k] - 1) for k in rabi) > 1e-12:
            raise ValueError("a Rabi frequency changes at %+.1f kHz" % d)
        points.append((float(d), y, here))
    with ProcessPoolExecutor(workers or os.cpu_count()) as pool:
        scans = list(pool.map(MF._scan_point, [(PROBLEM, y, "default") for _, y, _ in points], chunksize=1))
    O.save(RESULTS, "fixed_power.json", dict(
        x=x.tolist(), n_10ms=float(O.load(RESULTS, "optimum.json")["n_10ms"]),
        points=[dict(offset_kHz=d, value=float(s.delta_eff_kHz + d), x=y.tolist(), settings=here, **q)
                for (d, y, here), q in zip(points, scans)]))


def high_field():
    """the optimum at high field of chapter 6, the best of its searches recorded beside its optimum with a field above 10 G, where the search
    that begins at chapter 6's optimum at high field starts"""
    o = O.load(PREVIOUS, "optimum.json")
    return np.array(min((q for q in o["refinement"]["other_searches"] if abs(q["x"][6]) > 10.0), key=lambda q: q["n_10ms"])["x"])


def mirrored():
    """the default optimum with the acousto-optic shift of the opposite sign, where the search with f_A > 0 begins"""
    x = np.array(O.load(RESULTS, "optimum.json")["refinement"]["x"])
    x[4] = -x[4]
    return x


STAGES = dict(optimum=lambda st: MF.run_optimum(PROBLEM, RESULTS, first_point(st), st, expand=8.0, small_steps=True),
              restart=lambda st: MF.run_optimum(PROBLEM, RESULTS, None, "default", expand=8.0, restart_from=mirrored()),
              resume=lambda st: MF.run_optimum(PROBLEM, RESULTS, None, st, resume=True, expand=8.0),
              continue_=lambda st: MF.run_continue(PROBLEM, RESULTS, st),
              highfield=lambda st: MF.run_optimum(PROBLEM, RESULTS, None, "default", expand=8.0, restart_from=high_field()),
              map=lambda st: MF.run_map(PROBLEM, RESULTS), validation=lambda st: MF.run_validation(PROBLEM, RESULTS, st, extra=()),
              transfer=lambda st: MF.run_transfer(PROBLEM, RESULTS),
              previous=lambda st: MF.run_previous(PROBLEM, RESULTS, first_point("default"), previous=chapter6()),
              field=lambda st: MF.run_field(PROBLEM, RESULTS), fixed=lambda st: MF.run_field_fixed(PROBLEM, RESULTS),
              sidebands=lambda st: run_sidebands())
STAGES["continue"] = STAGES.pop("continue_")
STAGES["start_states"] = lambda st: MF.run_start_states(PROBLEM, RESULTS)
STAGES["tolerance"] = lambda st: MF.run_highfield_tolerance(PROBLEM, RESULTS)
STAGES["sweep"] = lambda st: MF.run_field_sweep(PROBLEM, RESULTS)
STAGES["near"] = lambda st: MF.run_field_near(PROBLEM, RESULTS)
STAGES["refine"] = lambda st: MF.run_refine_field(PROBLEM, RESULTS)
STAGES["highcurves"] = lambda st: MF.run_highfield_curves(PROBLEM, RESULTS)
STAGES["far"] = lambda st: MF.run_far(PROBLEM, RESULTS)
STAGES["fixed_power"] = lambda st: run_fixed_power()
STAGES["populations"] = lambda st: MF.run_populations(PROBLEM, RESULTS)
ONCE = {"populations", "far", "refine", "highcurves", "start_states", "tolerance", "sweep", "restart", "continue", "highfield", "map", "transfer", "previous", "field", "fixed", "sidebands", "fixed_power"}
ORDER = ["optimum:default", "resume:default", "optimum:colder", "optimum:hotter", "resume", "map", "validation", "transfer", "previous",
         "restart", "highfield", "continue", "field", "near", "fixed", "sidebands", "start_states", "tolerance", "sweep", "refine", "highcurves", "far", "fixed_power", "populations"]

if __name__ == "__main__":
    if sys.argv[1:] in (["-h"], ["--help"]):
        sys.exit(print(__doc__))
    for arg in sys.argv[1:] or ORDER:
        stage, _, start = arg.partition(":")
        for st in [start] if start else (["default"] if stage in ONCE else STARTS):
            t0 = time.time()
            STAGES[stage](st)
            print("%s:%s done in %.0f s" % (stage, st, time.time() - t0), flush=True)
