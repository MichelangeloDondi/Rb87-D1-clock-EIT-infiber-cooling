"""The computations of chapter 9. Each stage writes files in results/, which plots.py and checks.py read:

    python run.py optimum       results/optimum*.json       the optimum of the cloud for each start, and the curves at it
    python run.py refine        results/optimum.json        the search of the stored optimum again, from the coordinates x0 where it began
                                                            (the optimum of chapter 8 when no optimum is stored), and the curves at it
    python run.py resume        results/optimum*.json       continues a search that ended at its limit of iterations
    python run.py map           results/map.json            <n> after 10 ms and stationary over the detuning and the probe ratio
    python run.py validation    results/validation*.json    convergence
    python run.py transfer      results/transfer.json       <n> after 10 ms from each start at the settings of the default optimum
    python run.py previous      results/previous.json       <n>(t) at the optimum of the previous chapter, in the model of this chapter
    python run.py orbits        results/orbits.json         <n> of each orbit, moving and at rest, and the local quantities, at the optima
    python run.py orbits:all    results/orbits.json         the orbits of every start whose optimum exists
    python run.py refresh       results/optimum.json        the stored optimum computed again with the present code, without a search:
                                                            its curves and scans, and <n> at the stencil of the last steps of the search
    python run.py evaluate      results/evaluation.json     <n> of the cloud at the settings of the optimum of chapter 8, without a search,
                                                            with the same settings and atoms as the evaluation of chapter 10
    python run.py cut           results/cut.json            <n> after 10 ms at the default optimum with the cut of the population moved to
                                                            the wall of the core, and with the cut of the chapter, each in a fresh process
    python run.py               the stored search again (refine) and the stages after it, in the order that produced the stored results

The model is that of chapter 8 with the radial motion of the atoms (core.orbits.OrbitProblem): every bound atom moves on its thermal orbit
across the core and cools at each instant as an atom at rest at its present radius would, from the relaxation of the master equation of
chapter 8 at nineteen radii between the axis and the wall of the core. One evaluation is nineteen relaxations of chapter 8, so that the search for the
default start begins at the optimum of chapter 8 with steps four times smaller. Every setting is free, the acousto-optic shift included,
and the back-reflection may sit at its bound R = 0.5; the search stops at tolerances four times those of chapters 3 to 7, which locate the
optimum well within the changes this chapter makes. Without arguments, run.py computes the default start; the colder and hotter starts run as
`python run.py optimum:colder optimum:hotter`. RUN_WORKERS sets the number of processes (default 8; each holds about 1 GB).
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
from core import cloud, manifold as MF, optimize as O, orbits, parameters as par, trap   # noqa: E402

PROBLEM = orbits.OrbitProblem(trap.depth_MHz())
PROBLEM.sidebands = True
PROBLEM.bounded = (5,)                            # the back-reflection may sit at its engineering bound R = 0.5
PROBLEM.frozen = ()                               # every setting free, as in chapter 8
PROBLEM.tolerances = [4 * t for t in PROBLEM.tolerances]   # the optimum to the precision that the comparison of methods needs
PROBLEM.upper[1], PROBLEM.lower[2], PROBLEM.upper[2] = 0.0, -500.0, 500.0   # the cloud requires a stronger probe and a larger light
                                                                           # shift than an atom on the axis: r up to 1, epsilon +-500 kHz
PROBLEM.steps = list(PROBLEM.steps)
PROBLEM.steps[2] = 20.0                           # epsilon moves by hundreds of kHz from the axis optimum: steps of up to 40 kHz
RESULTS = os.path.join(HERE, "results")
PREVIOUS = os.path.join(os.path.dirname(HERE), "08_cloud", "results")
STARTS = list(par.STARTS)
PROBLEM.radial_workers = O.WORKERS               # the nineteen radii of a single evaluation in parallel (core.orbits.OrbitProblem.tables)


def stored_start(start):
    """the coordinates x0 where the search of the stored optimum of the start began, or first_point without a stored optimum"""
    path = os.path.join(RESULTS, O.filename("optimum", start))
    return np.array(O.load(RESULTS, O.filename("optimum", start))["x0"]) if os.path.exists(path) else first_point(start)


def first_point(start):
    """the coordinates where the search begins: the optimum of chapter 8, or for the colder and hotter starts the optimum of the default
    start"""
    return np.array(O.load(RESULTS if start != "default" else PREVIOUS, "optimum.json")["refinement"]["x"])


STAGES = dict(optimum=lambda st: MF.run_optimum(PROBLEM, RESULTS, first_point(st), st, expand=8.0, small_steps=True),
              refine=lambda st: MF.run_optimum(PROBLEM, RESULTS, stored_start(st), st, expand=8.0, small_steps=True),
              resume=lambda st: MF.run_optimum(PROBLEM, RESULTS, None, st, resume=True, expand=8.0),
              curves=lambda st: MF.run_curves(PROBLEM, RESULTS, st), refresh=lambda st: MF.run_refresh(PROBLEM, RESULTS, st),
              map=lambda st: MF.run_map(PROBLEM, RESULTS), validation=lambda st: MF.run_validation(PROBLEM, RESULTS, st, extra=()),
              transfer=lambda st: MF.run_transfer(PROBLEM, RESULTS), previous=lambda st: MF.run_previous(PROBLEM, RESULTS, first_point("default")),
              orbits=lambda st: orbits.run_orbits(PROBLEM, RESULTS, starts=None if st == "all" else [st]),
              evaluate=lambda st: orbits.run_evaluate(PROBLEM, RESULTS, PREVIOUS, 8, st, files=(__file__,)),
              cut=lambda st: orbits.run_cut(__file__, RESULTS, (cloud.PROFILE_MIN, orbits.CUT_AT_WALL), st))
ONCE = {"map", "transfer", "previous", "orbits", "evaluate", "cut"}
ORDER = ["refine:default", "resume:default", "map", "validation:default", "previous", "orbits", "cut"]

if __name__ == "__main__":
    if sys.argv[1:] in (["-h"], ["--help"]):
        sys.exit(print(__doc__))
    for arg in sys.argv[1:] or ORDER:
        stage, _, start = arg.partition(":")
        for st in [start] if start else (["default"] if stage in ONCE else STARTS):
            t0 = time.time()
            STAGES[stage](st)
            print("%s:%s done in %.0f s" % (stage, st, time.time() - t0), flush=True)
