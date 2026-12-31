"""The computations of chapter 3. Each stage writes files in results/, which plots.py and checks.py read:

    python run.py optimum       results/optimum*.json       the optimum of the four tones for each start, and the curves at it
    python run.py map           results/map.json            <n> after 10 ms and stationary over the detuning and the probe ratio
    python run.py validation    results/validation*.json    convergence, and the interference through |1',0> that chapter 7 adds
    python run.py transfer      results/transfer.json       <n> after 10 ms from each start at the settings of the default optimum
    python run.py previous      results/previous.json       <n>(t) at the optimum of the previous chapter, in the model of this chapter
    python run.py far           results/far.json            <n> at the optimum with the laboratory tones held, with and without the
                                                            couplings of the tones to the other ground hyperfine level
    python run.py populations   results/populations.json    the populations of the ground sublevels against time to 1 s and stationary,
                                                            at the default optimum
    python run.py               all of them, in this order

The model is the D1 manifold of core/d1.py without field and trap light, with the coherent block of the clock Lambda system through |2',0>,
the axial motion of the lattice site, and the four tones set independently (core.d1.IndependentProblem). The search for the default start
begins at the optimum of chapter 2 with
both repumpers 10 MHz from their transitions to F' = 1, on opposite sides, at a Rabi frequency of 1 MHz; the colder and hotter starts begin
at the optimum of the default start. A stage can be restricted to one start, as in "python run.py optimum:hotter". RUN_WORKERS sets the number of processes
(default 8; each holds less than 0.2 GB); all stages take about four hours on six cores.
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
from core import d1, manifold as MF, optimize as O, parameters as par, threelevel as T          # noqa: E402

PROBLEM = d1.IndependentProblem(d1.Model(d1.Structure(0.0, 0.0)))
RESULTS = os.path.join(HERE, "results")
PREVIOUS = os.path.join(os.path.dirname(HERE), "02_lattice_motion", "results")
STARTS = list(par.STARTS)
REPUMPER_START = (-10.0, 0.0, 10.0, 0.0)          # detunings (MHz) and log10 Rabi frequencies (MHz) of the two repumpers, which sit
                                                  # 20 MHz from the two-photon resonance that both repumpers on F' = 1 would form


def first_point(start):
    """the coordinates where the search begins"""
    if start != "default":
        return np.array(O.load(RESULTS, "optimum.json")["refinement"]["x"])
    return np.array(O.load(PREVIOUS, "optimum.json")["refinement"]["x"] + list(REPUMPER_START))


def interference_f1(problem, s, start):
    """<n> after 10 ms at the same tones with |1',0> in the coherent block, against the chapter's model: the interference through |1',0>
    that chapter 7 adds"""
    tones, probe, control = s.tones(problem.model)
    wide = d1.Model(problem.model.S, dict(ground=d1.CLOCK_BLOCK["ground"], excited=((2, 0), (1, 0))))
    L = wide.build(tones, probe, control, problem.N)
    x = L.evolve(wide.start(L, par.STARTS[start][1]), [T.T_COOL_US], gamma=0.1 * T.T_COOL_US)[0]
    return dict(n_10ms_with_f1=MF.occupation(L, x), n_10ms=MF.after(problem, s, start=start)[0])


def comparison():
    """two comparisons that separate the effects of the D1 manifold at the default optimum: the three-level model of chapter 2 at the same
    detuning, Rabi frequencies and two-photon detuning delta_eff, and this chapter's model at the settings of the optimum of chapter 2 with
    the repumpers of this optimum"""
    o = O.load(RESULTS, "optimum.json")
    s = o["settings"]
    lam = T.LambdaProblem()
    st = T.Settings(s["Delta_MHz"], s["placement"], s["ratio"], s["delta_eff_kHz"])
    L = lam.build(st)
    x = L.evolve(lam.initial(L, "default"), [T.T_COOL_US], gamma=0.1 * T.T_COOL_US)[0]
    mixed = np.concatenate([O.load(PREVIOUS, "optimum.json")["refinement"]["x"], o["refinement"]["x"][4:]])
    O.save(RESULTS, "comparison.json", dict(lambda_n_10ms=MF.occupation(L, x), lambda_n_ss=MF.stationary(lam, st)[0],
                                            previous_lambda_with_repumpers=MF.after(PROBLEM, PROBLEM.settings(mixed))[0],
                                            previous_lambda_x=mixed.tolist()))


STAGES = dict(optimum=lambda st: MF.run_optimum(PROBLEM, RESULTS, first_point(st), st), map=lambda st: MF.run_map(PROBLEM, RESULTS),
              validation=lambda st: MF.run_validation(PROBLEM, RESULTS, st, extra=[("interference_f1", interference_f1)]))
STAGES["transfer"] = lambda st: MF.run_transfer(PROBLEM, RESULTS)
STAGES["previous"] = lambda st: MF.run_previous(PROBLEM, RESULTS, first_point("default"))
STAGES["comparison"] = lambda st: comparison()
STAGES["far"] = lambda st: MF.run_far(PROBLEM, RESULTS)
STAGES["populations"] = lambda st: MF.run_populations(PROBLEM, RESULTS)
ONCE = {"populations", "map", "transfer", "previous", "comparison", "far"}

if __name__ == "__main__":
    if sys.argv[1:] in (["-h"], ["--help"]):
        sys.exit(print(__doc__))
    for arg in sys.argv[1:] or list(STAGES):
        stage, _, start = arg.partition(":")
        for st in [start] if start else (["default"] if stage in ONCE else STARTS):
            t0 = time.time()
            STAGES[stage](st)
            print("%s:%s done in %.0f s" % (stage, st, time.time() - t0), flush=True)
