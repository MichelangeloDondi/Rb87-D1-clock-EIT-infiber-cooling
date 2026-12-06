"""The computations of chapter 7. Each stage writes files in results/, which plots.py and checks.py read:

    python run.py optimum       results/optimum*.json       the optimum for each start, and the curves at it
    python run.py resume        results/optimum*.json       continues a search that ended at its limit of iterations
    python run.py restart       results/optimum.json        the default start searched again with the acousto-optic shift of opposite sign
    python run.py map           results/map.json            <n> after 10 ms and stationary over the detuning and the probe ratio
    python run.py validation    results/validation*.json    convergence
    python run.py transfer      results/transfer.json       <n> after 10 ms from each start at the settings of the default optimum
    python run.py previous      results/previous.json       <n>(t) at the optimum of the previous chapter, in the model of this chapter
    python run.py field         results/field.json          <n> after 10 ms against the magnetic field, and averaged over field noise
    python run.py               all of them, in the order that produced the stored results

The model is that of chapter 6 with the excited sublevels |1',0> and |1',+1> added to the two coherent blocks (core.d1.CLOCK_F1_BLOCK and
SECOND_F1_BLOCK), so that the probe and the control drive each Lambda system through F' = 1 as well as F' = 2, with the magnetic field a
setting as in chapter 6. The paths through F' = 1 are 840 MHz from resonance and move the optimum little, so that the search for the default
start begins at the optimum of chapter 6 with steps four times smaller, as those for the colder and hotter starts do from the default
optimum; each search doubles the step of a coordinate along which it moves twice in a row. The default search is repeated from its optimum
with the acousto-optic shift f_A of the opposite sign, and the better optimum is kept with the other recorded. RUN_WORKERS sets the number of processes (default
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
sys.path.insert(0, os.path.dirname(HERE))
from core import d1, manifold as MF, optimize as O, parameters as par, trap          # noqa: E402

PROBLEM = d1.FieldProblem(trap.depth_MHz(), blocks=(d1.CLOCK_F1_BLOCK, d1.SECOND_F1_BLOCK))
PROBLEM.sidebands = True
PROBLEM.bounded = (5,)                            # the back-reflection may sit at its engineering bound R = 0.5
RESULTS = os.path.join(HERE, "results")
PREVIOUS = os.path.join(os.path.dirname(HERE), "06_second_dark_state", "results")
STARTS = list(par.STARTS)


def first_point(start):
    """the coordinates where the search begins: the optimum of chapter 6, or for the colder and hotter starts the optimum of the default
    start"""
    if start != "default":
        return np.array(O.load(RESULTS, "optimum.json")["refinement"]["x"])
    return np.array(O.load(PREVIOUS, "optimum.json")["refinement"]["x"])


def mirrored():
    """the default optimum with the acousto-optic shift of the opposite sign, where the search with f_A > 0 begins"""
    x = np.array(O.load(RESULTS, "optimum.json")["refinement"]["x"])
    x[4] = -x[4]
    return x


STAGES = dict(optimum=lambda st: MF.run_optimum(PROBLEM, RESULTS, first_point(st), st, expand=8.0, small_steps=True),
              restart=lambda st: MF.run_optimum(PROBLEM, RESULTS, None, "default", expand=8.0, restart_from=mirrored()),
              resume=lambda st: MF.run_optimum(PROBLEM, RESULTS, None, st, resume=True, expand=8.0),
              map=lambda st: MF.run_map(PROBLEM, RESULTS), validation=lambda st: MF.run_validation(PROBLEM, RESULTS, st, extra=()),
              transfer=lambda st: MF.run_transfer(PROBLEM, RESULTS), previous=lambda st: MF.run_previous(PROBLEM, RESULTS, first_point("default")),
              field=lambda st: MF.run_field(PROBLEM, RESULTS))
ONCE = {"restart", "map", "transfer", "previous", "field"}
ORDER = ["optimum:default", "resume:default", "optimum:colder", "optimum:hotter", "resume", "map", "validation", "transfer", "previous",
         "restart", "field"]

if __name__ == "__main__":
    for arg in sys.argv[1:] or ORDER:
        stage, _, start = arg.partition(":")
        for st in [start] if start else (["default"] if stage in ONCE else STARTS):
            t0 = time.time()
            STAGES[stage](st)
            print("%s:%s done in %.0f s" % (stage, st, time.time() - t0), flush=True)
