"""The computations of chapter 5. Each stage writes files in results/, which plots.py and checks.py read:

    python run.py optimum       results/optimum*.json       the optimum with the Zeeman and Stark shifts for each start, and the curves at it
    python run.py map           results/map.json            <n> after 10 ms and stationary over the detuning and the probe ratio
    python run.py validation    results/validation*.json    convergence
    python run.py transfer      results/transfer.json       <n> after 10 ms from each start at the settings of the default optimum
    python run.py previous      results/previous.json       <n>(t) at the optimum of the previous chapter, in the model of this chapter
    python run.py resume        results/optimum*.json       continues a search that ended at its limit of iterations
    python run.py far           results/far.json            <n> at the optimum with the laboratory tones held, with and without the
                                                            couplings of the tones to the other ground hyperfine level
    python run.py populations   results/populations.json    the populations of the ground sublevels against time to 1 s and stationary,
                                                            at the default optimum
    python run.py               every stage but far, in the order that produced the stored results

The model is that of chapter 4 at the magnetic field of 3.229 G along the fiber axis, at which the clock frequency in the lattice is
stationary in the field, and in the 1064 nm lattice: the energies and the dipole matrix elements come from the full diagonalization of the
hyperfine, Zeeman and Stark terms (core/structure.py). The search for the default start begins at the optimum of chapter 4, with the
detuning referred to the shifted transition; the colder and hotter starts begin at the optimum of the default start. RUN_WORKERS sets
the number of processes (default 8; each holds less than 0.2 GB). All stages took about five and a half hours on two
processes of a ten-core computer that ran other computations.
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

PROBLEM = d1.CombProblem(d1.Model(d1.Structure(structure.clock_field(trap.depth_MHz()), trap.depth_MHz())))
PROBLEM.sidebands = True
PROBLEM.bounded = (5,)                            # the back-reflection may sit at its engineering bound R = 0.5
RESULTS = os.path.join(HERE, "results")
PREVIOUS = os.path.join(os.path.dirname(HERE), "04_eom_aom", "results")
STARTS = list(par.STARTS)


def first_point(start):
    """the coordinates where the search begins: the optimum of chapter 4, or for the colder and hotter starts that of the default start"""
    return np.array(O.load(RESULTS if start != "default" else PREVIOUS, "optimum.json")["refinement"]["x"])


STAGES = dict(optimum=lambda st: MF.run_optimum(PROBLEM, RESULTS, first_point(st), st, expand=8.0), map=lambda st: MF.run_map(PROBLEM, RESULTS),
              validation=lambda st: MF.run_validation(PROBLEM, RESULTS, st, extra=()))
STAGES["transfer"] = lambda st: MF.run_transfer(PROBLEM, RESULTS)
STAGES["previous"] = lambda st: MF.run_previous(PROBLEM, RESULTS, first_point("default"))
STAGES["resume"] = lambda st: MF.run_optimum(PROBLEM, RESULTS, None, st, resume=True, expand=8.0)
STAGES["far"] = lambda st: MF.run_far(PROBLEM, RESULTS)
STAGES["populations"] = lambda st: MF.run_populations(PROBLEM, RESULTS)
ONCE = {"populations", "far", "map", "transfer", "previous"}

if __name__ == "__main__":
    if sys.argv[1:] in (["-h"], ["--help"]):
        sys.exit(print(__doc__))
    for arg in sys.argv[1:] or ["optimum", "resume", "map", "validation", "transfer", "previous", "populations"]:
        stage, _, start = arg.partition(":")
        for st in [start] if start else (["default"] if stage in ONCE else STARTS):
            t0 = time.time()
            STAGES[stage](st)
            print("%s:%s done in %.0f s" % (stage, st, time.time() - t0), flush=True)
