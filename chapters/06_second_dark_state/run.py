"""The computations of chapter 6. Each stage writes files in results/, which plots.py and checks.py read:

    python run.py optimum       results/optimum*.json       the optimum for each start, with the field as a setting, and the curves at it
    python run.py restart       results/optimum.json        the default start searched again from the opposite sign of the field
    python run.py resume        results/optimum*.json       continues a search that ended at its limit of iterations
    python run.py continue      results/optimum.json        continues the recorded search from the other start until it converges
    python run.py map           results/map.json            <n> after 10 ms and stationary over the detuning and the probe ratio
    python run.py validation    results/validation*.json    convergence
    python run.py transfer      results/transfer.json       <n> after 10 ms from each start at the settings of the default optimum
    python run.py previous      results/previous.json       <n>(t) at the optimum of the previous chapter, in the model of this chapter
    python run.py field         results/field.json          <n> after 10 ms against the magnetic field, and averaged over field noise
    python run.py near          results/field.json          adds the axial field about zero in finer steps
    python run.py fixed         results/field.json          the same with the four tones held at their frequencies at the optimum
    python run.py refine        results/refined_field.json  the field and delta_eff of the optimum refined to 1 mG and 0.05 kHz
    python run.py highcurves    results/optimum_highfield.json  the curves and scans of the optimum at high field, as for the optimum near
                                                            zero field, and the internal populations against time at both
    python run.py sweep         results/field_sweep.json    <n> after 10 ms against the axial field, 1 mG to 50 G, at the two optima
    python run.py tolerance     results/highfield.json      at the optimum at high field: <n> with the tones held against the axial field
                                                            and a field across the axis, and with the field reversed
    python run.py far           results/far.json            <n> at the optimum with the laboratory tones held, with and without the
                                                            couplings of the tones to the other ground hyperfine level
    python run.py populations   results/populations.json    the populations of the ground sublevels against time to 1 s and stationary,
                                                            at the default optimum
    python run.py               all of them, in the order that produced the stored results

The model is that of chapter 5 with the second Lambda system of the probe and the control, |1,0> - |2',+1> - |2,+2>, treated coherently as a
second block (core.d1.SECOND_BLOCK), and with the magnetic field as a seventh setting (core.d1.FieldProblem). The two signs of the field are
not equivalent: the search for the default start begins at the optimum of chapter 5, at the clock field +3.229 G, and is repeated from the
same settings at -3.229 G, each within +-50 G; the better optimum is kept and the other recorded, continued until it converges. The
colder and hotter starts begin at the default optimum. Each search doubles the step of a coordinate along which it moves twice in a row. RUN_WORKERS sets the number of processes (default 8; each holds
less than 0.3 GB); fourteen, the number of evaluations of one iteration, use all the cores of a ten-core processor.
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
from core import d1, manifold as MF, optimize as O, parameters as par, structure, trap          # noqa: E402

PROBLEM = d1.FieldProblem(trap.depth_MHz())
PROBLEM.B_RANGE_G = 50.0                          # the field ranges over +-50 G, so that the search from the clock field ends inside it
PROBLEM.lower[6], PROBLEM.upper[6] = -PROBLEM.B_RANGE_G, PROBLEM.B_RANGE_G
PROBLEM.sidebands = True
PROBLEM.bounded = (5,)                            # the back-reflection may sit at its engineering bound R = 0.5
RESULTS = os.path.join(HERE, "results")
PREVIOUS = os.path.join(os.path.dirname(HERE), "05_stark_zeeman", "results")
STARTS = list(par.STARTS)
CLOCK_FIELD_G = structure.clock_field(trap.depth_MHz())


def first_point(start, sign=1):
    """the coordinates where the search begins: the optimum of chapter 5 at the clock field of the given sign, or for the colder and hotter
    starts the optimum of the default start"""
    if start != "default":
        return np.array(O.load(RESULTS, "optimum.json")["refinement"]["x"])
    return np.array(O.load(PREVIOUS, "optimum.json")["refinement"]["x"] + [sign * CLOCK_FIELD_G])


STAGES = dict(optimum=lambda st: MF.run_optimum(PROBLEM, RESULTS, first_point(st), st, expand=8.0),
              restart=lambda st: MF.run_optimum(PROBLEM, RESULTS, None, "default", expand=8.0, restart_from=first_point("default", -1)),
              resume=lambda st: MF.run_optimum(PROBLEM, RESULTS, None, st, resume=True, expand=8.0),
              continue_=lambda st: MF.run_continue(PROBLEM, RESULTS, st),
              map=lambda st: MF.run_map(PROBLEM, RESULTS), validation=lambda st: MF.run_validation(PROBLEM, RESULTS, st, extra=()),
              transfer=lambda st: MF.run_transfer(PROBLEM, RESULTS), previous=lambda st: MF.run_previous(PROBLEM, RESULTS, first_point("default")),
              field=lambda st: MF.run_field(PROBLEM, RESULTS), fixed=lambda st: MF.run_field_fixed(PROBLEM, RESULTS))
STAGES["continue"] = STAGES.pop("continue_")
STAGES["near"] = lambda st: MF.run_field_near(PROBLEM, RESULTS)
STAGES["refine"] = lambda st: MF.run_refine_field(PROBLEM, RESULTS)
STAGES["highcurves"] = lambda st: MF.run_highfield_curves(PROBLEM, RESULTS)
STAGES["sweep"] = lambda st: MF.run_field_sweep(PROBLEM, RESULTS)
STAGES["tolerance"] = lambda st: MF.run_highfield_tolerance(PROBLEM, RESULTS)
STAGES["far"] = lambda st: MF.run_far(PROBLEM, RESULTS)
STAGES["populations"] = lambda st: MF.run_populations(PROBLEM, RESULTS)
ONCE = {"populations", "far", "refine", "highcurves", "sweep", "tolerance", "restart", "continue", "map", "transfer", "previous", "field", "fixed"}
ORDER = ["optimum:default", "restart", "resume:default", "continue", "optimum:colder", "optimum:hotter", "resume", "map", "validation",
         "transfer", "previous", "field", "near", "fixed", "refine", "highcurves", "sweep", "tolerance", "populations"]

if __name__ == "__main__":
    if sys.argv[1:] in (["-h"], ["--help"]):
        sys.exit(print(__doc__))
    for arg in sys.argv[1:] or ORDER:
        stage, _, start = arg.partition(":")
        for st in [start] if start else (["default"] if stage in ONCE else STARTS):
            t0 = time.time()
            STAGES[stage](st)
            print("%s:%s done in %.0f s" % (stage, st, time.time() - t0), flush=True)
