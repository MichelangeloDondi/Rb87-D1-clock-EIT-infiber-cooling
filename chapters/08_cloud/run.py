"""The computations of chapter 8. Each stage writes files in results/, which plots.py and checks.py read:

    python run.py optimum       results/optimum*.json       the optimum of the cloud for each start, and the curves at it
    python run.py resume        results/optimum*.json       continues a search that ended at its limit of iterations
    python run.py map           results/map.json            <n> after 10 ms and stationary over the detuning and the probe ratio
    python run.py validation    results/validation*.json    convergence
    python run.py transfer      results/transfer.json       <n> after 10 ms from each start at the settings of the default optimum
    python run.py previous      results/previous.json       <n>(t) at the optimum of the previous chapter, in the model of this chapter
    python run.py sites         results/sites.json          <n> after 10 ms against the distance from the axis, at the default optimum
                                                            and at the optimum of chapter 7, with the narrow resonance at each radius
    python run.py quadrature    results/quadrature.json     <n> at the default optimum with twelve radii in place of six
    python run.py start_states  results/start_states.json  <n>(t) at the default optimum from four internal states: |1,-1> and
                                                            equal mixtures over F = 1, F = 2 and all eight ground sublevels
    python run.py highfield     results/optimum.json        the default start searched again from the optimum at high field of
                                                            chapter 7, recorded beside the optimum, the better of the two kept
    python run.py continue      results/optimum.json        continues a search recorded beside the optimum that ended at its limit
                                                            of iterations, until it converges
    python run.py highcurves    results/optimum_highfield.json  the curves, populations and scans at the optimum at high field
    python run.py sweep         results/field_sweep.json    <n> after 10 ms against the axial field at the two optima
    python run.py sweep_low sweep_high                      the same in two waves, each saved when it ends
    python run.py populations   results/populations.json    the populations of the ground sublevels against time to 1 s and stationary,
                                                            at the default optimum
    python run.py               all of them, in the order that produced the stored results

The model is that of chapter 7 for a cloud of atoms frozen at thermal radial positions across the core (core.cloud.CloudProblem): <n> is
the mean over six radii, each atom seeing the lattice and the 795 nm light at the local intensity of the LP01 mode. Each evaluation of the
cloud is six evaluations of chapter 7, so that the search for the default start begins at the optimum of chapter 7 with steps four times
smaller. Every setting is free, the acousto-optic shift included, and the back-reflection may sit at its bound R = 0.5; the search stops at
tolerances four times those of chapters 3 to 7, which locate the optimum well within the changes this chapter makes. Without arguments, run.py computes the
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
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
from core import cloud, manifold as MF, optimize as O, parameters as par, trap          # noqa: E402

PROBLEM = cloud.CloudProblem(trap.depth_MHz())
PROBLEM.sidebands = True
PROBLEM.bounded = (5,)                            # the back-reflection may sit at its engineering bound R = 0.5
PROBLEM.frozen = ()                               # every setting free: the cloud moves the best acousto-optic shift away from chapter 7
PROBLEM.tolerances = [4 * t for t in PROBLEM.tolerances]   # the optimum to the precision that the comparison of methods needs
PROBLEM.upper[1], PROBLEM.lower[2], PROBLEM.upper[2] = 0.0, -500.0, 500.0   # the cloud requires a stronger probe and a larger light
                                                                           # shift than an atom on the axis: r up to 1, epsilon +-500 kHz
PROBLEM.steps = list(PROBLEM.steps)
PROBLEM.steps[2] = 20.0                           # epsilon moves by hundreds of kHz from the axis optimum: steps of up to 40 kHz
PROBLEM.B_RANGE_G = 50.0                          # the field ranges over +-50 G, as in chapters 6 and 7, for the search from their optimum
PROBLEM.lower[6], PROBLEM.upper[6] = -PROBLEM.B_RANGE_G, PROBLEM.B_RANGE_G   # at high field
RESULTS = os.path.join(HERE, "results")
PREVIOUS = os.path.join(os.path.dirname(HERE), "07_f1_interference", "results")
STARTS = list(par.STARTS)


def first_point(start):
    """the coordinates where the search begins: the optimum of chapter 7, or for the colder and hotter starts the optimum of the default
    start"""
    return np.array(O.load(RESULTS if start != "default" else PREVIOUS, "optimum.json")["refinement"]["x"])


def high_field():
    """the optimum at high field of chapter 7, the best of its searches recorded beside its optimum with a field above 10 G, where the search
    for the cloud at high field begins"""
    o = O.load(PREVIOUS, "optimum.json")
    return np.array(min((q for q in o["refinement"]["other_searches"] if abs(q["x"][6]) > 10.0), key=lambda q: q["n_10ms"])["x"])


STAGES = dict(optimum=lambda st: MF.run_optimum(PROBLEM, RESULTS, first_point(st), st, expand=8.0, small_steps=True),
              resume=lambda st: MF.run_optimum(PROBLEM, RESULTS, None, st, resume=True, expand=8.0),
              curves=lambda st: MF.run_curves(PROBLEM, RESULTS, st),
              map=lambda st: MF.run_map(PROBLEM, RESULTS), validation=lambda st: MF.run_validation(PROBLEM, RESULTS, st, extra=()),
              transfer=lambda st: MF.run_transfer(PROBLEM, RESULTS), previous=lambda st: MF.run_previous(PROBLEM, RESULTS, first_point("default")),
              sites=lambda st: cloud.run_sites(PROBLEM, RESULTS, previous=first_point("default")),
              quadrature=lambda st: cloud.run_quadrature(PROBLEM, RESULTS))
STAGES["start_states"] = lambda st: MF.run_start_states(PROBLEM, RESULTS)
STAGES["highfield"] = lambda st: MF.run_optimum(PROBLEM, RESULTS, None, "default", expand=8.0, restart_from=high_field())
STAGES["continue"] = lambda st: MF.run_continue(PROBLEM, RESULTS, st)
STAGES["highcurves"] = lambda st: MF.run_highfield_curves(PROBLEM, RESULTS)
STAGES["sweep"] = lambda st: MF.run_field_sweep(PROBLEM, RESULTS)
STAGES["sweep_low"] = lambda st: MF.run_field_sweep(PROBLEM, RESULTS, only=("low",))      # the sweep in two waves
STAGES["sweep_high"] = lambda st: MF.run_field_sweep(PROBLEM, RESULTS, only=("high",))
STAGES["populations"] = lambda st: MF.run_populations(PROBLEM, RESULTS)
ONCE = {"populations", "sweep", "sweep_low", "sweep_high", "highcurves", "continue", "highfield", "start_states", "map", "transfer", "previous", "sites", "quadrature"}
ORDER = ["optimum:default", "resume:default", "map", "validation:default", "previous", "sites", "quadrature", "start_states",
         "highfield", "continue", "populations"]

if __name__ == "__main__":
    if sys.argv[1:] in (["-h"], ["--help"]):
        sys.exit(print(__doc__))
    for arg in sys.argv[1:] or ORDER:
        stage, _, start = arg.partition(":")
        for st in [start] if start else (["default"] if stage in ONCE else STARTS):
            t0 = time.time()
            STAGES[stage](st)
            print("%s:%s done in %.0f s" % (stage, st, time.time() - t0), flush=True)
