"""The computations of chapter 10. Each stage writes files in results/, which plots.py and checks.py read:

    python run.py fixed         results/fixed.json          atoms at rest on the axis and off it, against the master equation of chapter 8
    python run.py fixed_master  results/fixed.json          its master-equation columns computed again, the trajectories kept
    python run.py previous      results/previous.json       the cloud at the optimum of chapter 9, without and with the radial recoil
    python run.py optimum       results/optimum.json        the search for the optimum of the trajectories, and the trajectories there
                                results/trajectories.json
    python run.py validation    results/validation.json     the numerical parameters of the trajectories, at the optimum, on a cloud of its
                                                            own with one random generator per purpose, paired, in batches saved as they
                                                            end (about 4.4 h on six processes) in results/validation_parts, in a folder
                                                            named by the fingerprint of the inputs, which a later run with the same inputs
                                                            resumes and a run with other inputs leaves in place
    python run.py map           results/map.json            <n> after 10 ms over the detuning and the probe ratio, on the grid of chapter 9
    python run.py evaluate      results/evaluation.json     the cloud at the settings of the optimum of chapter 8, without a search, with the
                                                            settings and atoms of the evaluation of chapter 9, in the force of each
                                                            trajectory's axial state and, as a control, in the shared force of chapter 9
    python run.py               all of them but evaluate, in this order

The model is that of chapter 9 (core.orbits.OrbitProblem) with each atom followed explicitly as a quantum trajectory on its radial orbit
(core.trajectories): each spontaneous photon is a quantum jump that carries the axial recoil of the master equation and a transverse recoil
that heats the radial motion. The search begins at the optimum of chapter 9 and holds the acousto-optic shift and the back-reflection at
their values there, within the bounds of chapter 9. Its steps are the spacings of the map of chapter 9 in the detuning and the probe ratio, 20 kHz
in epsilon and delta_eff, and 0.02 G in the field, which moves the two-photon resonance of the second Lambda system against that of the clock
pair by 28 kHz, about half the width of the narrow resonance. RUN_WORKERS sets the number of processes (default 8; each holds up to 1.1 GB).
In the force of its axial state, a trajectory takes about 0.2 s of an efficiency core of an Apple M4 for each 10 ms of the motion, in
batches of 1000, and about 0.3 s at background priority with the other cores busy.

Each stage draws its random numbers from a stream of its own, named in the seeds of its trajectories and of the starting levels of its
cloud (core.trajectories.Cloud, seeds), so that no two stages share random numbers; the runs compared within a stage draw the same ones.
A mean over the cloud is a ratio estimator over the atoms still trapped, and its standard error includes the fluctuation of their number
(core.trajectories.stratified). A comparison of two runs is the difference of their two means, with its standard error from the pairs;
the mean difference over the trajectories trapped in both is reported beside it (core.trajectories.contrast). The search records its
progress in a file named by the fingerprint of its inputs and resumes from it.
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
from core import orbits, trajectories as TR, trap          # noqa: E402

PROBLEM = orbits.OrbitProblem(trap.depth_MHz())
PROBLEM.sidebands = True
PROBLEM.bounded = (5,)                            # as in chapter 9: the back-reflection may sit at its engineering bound R = 0.5
PROBLEM.frozen = (4, 5)                           # the acousto-optic shift and the back-reflection stay at the optimum of chapter 9
PROBLEM.upper[1], PROBLEM.lower[2], PROBLEM.upper[2] = 0.0, -500.0, 500.0
PROBLEM.steps = [np.log10(2.0 / 0.5) / 6, np.log10(2.5 / 0.4) / 6, 20.0, 20.0, 50.0, 0.3, 0.02]   # log10 Delta and log10 r: the grid of the map of chapter 9;
                                                                                     # epsilon, delta_eff (kHz); f_A, log10 R (held); B (G)
RESULTS = os.path.join(HERE, "results")
PREVIOUS = os.path.join(os.path.dirname(HERE), "09_radial_motion", "results")
CHAPTER8 = os.path.join(os.path.dirname(HERE), "08_cloud", "results")

STAGES = dict(fixed=lambda: TR.run_fixed(PROBLEM, PREVIOUS, RESULTS), fixed_master=lambda: TR.run_fixed_master(PROBLEM, RESULTS),
              previous=lambda: TR.run_previous(PROBLEM, PREVIOUS, RESULTS),
              optimum=lambda: TR.run_optimum(PROBLEM, PREVIOUS, RESULTS), validation=lambda: TR.run_validation(PROBLEM, RESULTS),
              map=lambda: TR.run_map(PROBLEM, RESULTS, PREVIOUS), evaluate=lambda: TR.run_evaluate(PROBLEM, RESULTS, CHAPTER8, 8, files=(__file__,)))
ORDER = ["fixed", "previous", "optimum", "validation", "map"]

if __name__ == "__main__":
    os.makedirs(RESULTS, exist_ok=True)
    for stage in sys.argv[1:] or ORDER:
        t0 = time.time()
        STAGES[stage]()
        print("%s done in %.0f s" % (stage, time.time() - t0), flush=True)
