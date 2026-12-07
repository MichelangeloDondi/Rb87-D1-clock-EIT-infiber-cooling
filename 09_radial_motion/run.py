"""The computations of chapter 9. Each stage writes files in results/, which plots.py and checks.py read:

    python run.py optimum       results/optimum*.json       the optimum of the cloud for each start, and the curves at it
    python run.py resume        results/optimum*.json       continues a search that ended at its limit of iterations
    python run.py map           results/map.json            <n> after 10 ms and stationary over the detuning and the probe ratio
    python run.py validation    results/validation*.json    convergence
    python run.py transfer      results/transfer.json       <n> after 10 ms from each start at the settings of the default optimum
    python run.py previous      results/previous.json       <n>(t) at the optimum of the previous chapter, in the model of this chapter
    python run.py orbits        results/orbits.json         <n> after 10 ms of each orbit, and of the frozen cloud of chapter 8, at the optima
    python run.py orbits:all    results/orbits.json         the orbits of every start whose optimum exists
    python run.py               all of them, in the order that produced the stored results

The model is that of chapter 8 with the radial motion of the atoms (core.cloud.OrbitProblem): the atoms of one radial energy fill the area
of the core that this energy reaches, and each sees the generator of chapter 8 averaged over that area, since the radial motion is a hundred
times slower than the axial one and much faster than the cooling. <n> is the mean over four radial energies, each orbit averaged over
three radii. The search for the default start begins at the optimum of chapter 8 with steps four times smaller. The search holds the acousto-optic shift and the back-reflection at their values there and stops at tolerances four times those
of chapters 3 to 7, which locate the optimum well within the changes this chapter makes. Without arguments, run.py computes the
default start; the colder and hotter starts run as `python run.py optimum:colder optimum:hotter`. RUN_WORKERS sets the number of processes (default 8; each
holds less than 0.5 GB).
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
from core import cloud, manifold as MF, optimize as O, parameters as par, trap          # noqa: E402

PROBLEM = cloud.OrbitProblem(trap.depth_MHz())
PROBLEM.sidebands = True
PROBLEM.bounded = (5,)                            # the back-reflection may sit at its engineering bound R = 0.5
PROBLEM.frozen = (4, 5)                           # the acousto-optic shift and the back-reflection stay at the optimum of chapter 8
PROBLEM.tolerances = [4 * t for t in PROBLEM.tolerances]   # the optimum to the precision that the comparison of methods needs
PROBLEM.upper[1], PROBLEM.lower[2], PROBLEM.upper[2] = 0.0, -500.0, 500.0   # the cloud asks for a stronger probe and a larger light
                                                                           # shift than an atom on the axis: r up to 1, epsilon +-500 kHz
PROBLEM.steps = list(PROBLEM.steps)
PROBLEM.steps[2] = 20.0                           # epsilon moves by hundreds of kHz from the axis optimum: steps of up to 40 kHz
RESULTS = os.path.join(HERE, "results")
PREVIOUS = os.path.join(os.path.dirname(HERE), "08_cloud", "results")
STARTS = list(par.STARTS)


def first_point(start):
    """the coordinates where the search begins: the optimum of chapter 8, or for the colder and hotter starts the optimum of the default
    start"""
    return np.array(O.load(RESULTS if start != "default" else PREVIOUS, "optimum.json")["refinement"]["x"])


STAGES = dict(optimum=lambda st: MF.run_optimum(PROBLEM, RESULTS, first_point(st), st, expand=8.0, small_steps=True),
              resume=lambda st: MF.run_optimum(PROBLEM, RESULTS, None, st, resume=True, expand=8.0),
              curves=lambda st: MF.run_curves(PROBLEM, RESULTS, st),
              map=lambda st: MF.run_map(PROBLEM, RESULTS), validation=lambda st: MF.run_validation(PROBLEM, RESULTS, st, extra=()),
              transfer=lambda st: MF.run_transfer(PROBLEM, RESULTS), previous=lambda st: MF.run_previous(PROBLEM, RESULTS, first_point("default")),
              orbits=lambda st: cloud.run_orbits(PROBLEM, RESULTS, starts=None if st == "all" else [st]))
ONCE = {"map", "transfer", "previous", "orbits"}
ORDER = ["optimum:default", "resume:default", "map", "validation:default", "previous", "orbits"]

if __name__ == "__main__":
    for arg in sys.argv[1:] or ORDER:
        stage, _, start = arg.partition(":")
        for st in [start] if start else (["default"] if stage in ONCE else STARTS):
            t0 = time.time()
            STAGES[stage](st)
            print("%s:%s done in %.0f s" % (stage, st, time.time() - t0), flush=True)
