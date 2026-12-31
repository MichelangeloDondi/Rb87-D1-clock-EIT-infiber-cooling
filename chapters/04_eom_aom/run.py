"""The computations of chapter 4. Each stage writes files in results/, which plots.py and checks.py read:

    python run.py optimum       results/optimum*.json       the optimum of the four tones of one laser for each start, and the curves at it
    python run.py map           results/map.json            <n> after 10 ms and stationary over the detuning and the probe ratio
    python run.py validation    results/validation*.json    convergence, and the sidebands of the modulator that the comb omits
    python run.py transfer      results/transfer.json       <n> after 10 ms from each start at the settings of the default optimum
    python run.py previous      results/previous.json       <n>(t) at the optimum of the previous chapter, in the model of this chapter
    python run.py resume        results/optimum*.json       continues a search that ended at its limit of iterations
    python run.py restart       results/optimum*.json       searches again from a second starting point and keeps the better optimum
    python run.py far           results/far.json            <n> at the optimum with the laboratory tones held, with and without the
                                                            couplings of the tones to the other ground hyperfine level
    python run.py populations   results/populations.json    the populations of the ground sublevels against time to 1 s and stationary,
                                                            at the default optimum
    python run.py               every stage but far, in the order that produced the stored results

The model is the D1 manifold of chapter 3 driven by the four tones of one laser, a fiber electro-optic modulator and a double-passed
acousto-optic modulator (core.d1.CombProblem). The search for the default start begins at the optimum of chapter 3: the acousto-optic shift
places the F = 2 repumper where chapter 3 placed it, and the back-reflection gives it the Rabi frequency chapter 3 found, within 0 < R <= 0.5.
The colder and hotter starts begin at the optimum of the default start. RUN_WORKERS sets the number of processes (default 8; each holds less
than 0.2 GB). All stages took about 19 hours on two processes of a ten-core computer that ran other computations.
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
from core import d1, manifold as MF, optimize as O, parameters as par          # noqa: E402

PROBLEM = d1.CombProblem(d1.Model(d1.Structure(0.0, 0.0)))
PROBLEM.sidebands = True
PROBLEM.bounded = (5,)                            # the back-reflection may sit at its engineering bound R = 0.5
RESULTS = os.path.join(HERE, "results")
PREVIOUS = os.path.join(os.path.dirname(HERE), "03_d1_manifold", "results")
STARTS = list(par.STARTS)


def first_point(start):
    """the coordinates where the search begins"""
    if start != "default":
        return np.array(O.load(RESULTS, "optimum.json")["refinement"]["x"])
    prev = O.load(PREVIOUS, "optimum.json")
    x = np.array(prev["refinement"]["x"])
    tones = {t["name"]: t for t in prev["settings"]["tones"]}
    aom = tones["F = 2 repumper"]["f_MHz"] - tones["control"]["f_MHz"]
    R = np.clip((tones["F = 2 repumper"]["rabi0_MHz"] / tones["control"]["rabi0_MHz"]) ** 2, 1e-4, par.R_MAX)
    return PROBLEM.clip(np.array([x[0], x[1], x[2], x[3], aom, np.log10(R)]))


STAGES = dict(optimum=lambda st: MF.run_optimum(PROBLEM, RESULTS, first_point(st), st, expand=1.0), map=lambda st: MF.run_map(PROBLEM, RESULTS),
              validation=lambda st: MF.run_validation(PROBLEM, RESULTS, st, extra=[("all_sidebands", d1.all_sidebands)]))
STAGES["transfer"] = lambda st: MF.run_transfer(PROBLEM, RESULTS)
STAGES["previous"] = lambda st: MF.run_previous(PROBLEM, RESULTS, first_point("default"))
STAGES["resume"] = lambda st: MF.run_optimum(PROBLEM, RESULTS, None, st, resume=True, expand=8.0)
# <n> after 10 ms has a second basin, at the largest back-reflection and a small modulation index, which the searches begun at the optimum of
# chapter 3 do not reach; the search of the colder start reached it after 180 iterations, at these coordinates (log10 Delta/2pi in MHz,
# log10 r, epsilon and delta_eff in kHz, f_A in MHz, log10 R). The default start is searched again from them, and the colder and hotter
# starts from the default optimum that results; each keeps the better of its two optima
SECOND_START = [1.510, -1.053, 6.566, 4.775, -953.109, float(np.log10(par.R_MAX))]
STAGES["restart"] = lambda st: MF.run_optimum(PROBLEM, RESULTS, None, st, expand=8.0, restart_from=SECOND_START if st == "default" else
                                              O.load(RESULTS, "optimum.json")["refinement"]["x"])
STAGES["far"] = lambda st: MF.run_far(PROBLEM, RESULTS)
STAGES["populations"] = lambda st: MF.run_populations(PROBLEM, RESULTS)
ONCE = {"populations", "far", "map", "transfer", "previous"}

if __name__ == "__main__":
    if sys.argv[1:] in (["-h"], ["--help"]):
        sys.exit(print(__doc__))
    for arg in sys.argv[1:] or ["optimum", "resume", "resume", "restart", "resume", "map", "validation", "transfer", "previous", "populations"]:
        stage, _, start = arg.partition(":")
        for st in [start] if start else (["default"] if stage in ONCE else STARTS):
            t0 = time.time()
            STAGES[stage](st)
            print("%s:%s done in %.0f s" % (stage, st, time.time() - t0), flush=True)
