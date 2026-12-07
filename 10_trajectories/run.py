"""The computations of chapter 10. One stage writes results/trajectories.json, which plots.py and checks.py read:

    python run.py [START ...]   quantum trajectories of each orbit of the starts named (default: every start whose optimum chapter 9
                                has) at the optima of chapter 9, with the master equation

The model is that of chapter 9 (core.cloud.OrbitProblem), unraveled into trajectories of single atoms (core.trajectories): each spontaneous
photon is a quantum jump that carries the axial recoil of the master equation and a transverse recoil that heats the radial motion. The
settings are the optima of chapter 9: the unraveling reproduces the master equation, so that the optimum moves only by the radial heating,
which the chapter shows to be smaller than the statistical error of the trajectories. RUN_WORKERS sets the number of processes (default 8).
"""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from core import cloud, trajectories, trap          # noqa: E402

PROBLEM = cloud.OrbitProblem(trap.depth_MHz())
PROBLEM.sidebands = True
RESULTS = os.path.join(HERE, "results")
PREVIOUS = os.path.join(os.path.dirname(HERE), "09_radial_motion", "results")

if __name__ == "__main__":
    t0 = time.time()
    trajectories.run_trajectories(PROBLEM, PREVIOUS, RESULTS, starts=sys.argv[1:] or None)
    print("trajectories done in %.0f s" % (time.time() - t0), flush=True)
