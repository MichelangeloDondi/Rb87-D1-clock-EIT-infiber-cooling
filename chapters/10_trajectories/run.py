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
    python run.py loss          results/loss.json           the atoms lost at the optimum with every bound level of each site kept, and without
                                                            the cooling light, with the numerical parameters of core.ensemble
    python run.py               all of them but evaluate and loss, in this order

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
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
from core import d1, ensemble as EN, motion, optimize as O, orbits, trajectories as TR, trap          # noqa: E402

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

class Dark(orbits.OrbitProblem):
    """the problem of the chapter with every tone off: the atoms move in the lattice alone"""

    def settings(self, x):
        s = super().settings(x)
        tones = tuple(d1.Tone(t.name, t.f_MHz, t.q, t.direction, 0.0) for t in s.tones(self.model)[0])
        return d1.FixedTones(s.Delta_MHz, s.placement, s.ratio, s.delta_eff_kHz, s.aom_MHz, s.R, s.B_G, tones)


LOSS_COUNT = 10000
LOSS_BASIS = 480                                  # harmonic-oscillator states of the basis of a site, against 240: with them every bound level converges


def _larger_basis(states):
    motion.NB = states


def run_loss():
    """the cloud at the optimum in three runs on the same atoms: as in the chapter, where the highest one or two bound levels of a site are left out
    since they do not converge in the basis of the site, with a basis in which they do, and without the cooling light"""
    from multiprocessing import Pool
    x = np.array(O.load(RESULTS, "optimum.json")["refinement"]["x"], float)
    workers = int(os.environ.get("RUN_WORKERS", "10"))
    times = np.array([100.0, 1000.0, 5000.0, 10000.0])
    keep = lambda s: {k: s[k] for k in ("n_10ms", "sem", "lost_10ms", "lost_by_10ms", "P0", "photons", "trajectories", "kept_t")}
    out = dict(x=x.tolist(), times_us=times.tolist())
    with Pool(workers) as pool:
        base, a = EN.evaluate(PROBLEM, [x], LOSS_COUNT, "loss", pool, times=times, keep=True)[0]
        dark = Dark(trap.depth_MHz())
        out["dark"] = keep(EN.evaluate(dark, [x], LOSS_COUNT // 4, "loss", pool, times=times)[0])
    with Pool(workers, initializer=_larger_basis, initargs=(LOSS_BASIS,)) as pool:
        every, b = EN.evaluate(PROBLEM, [x], LOSS_COUNT, "loss", pool, times=times, keep=True)[0]
    d, e = EN.paired(EN.cloud(LOSS_COUNT, "loss"), b, a, times)
    out.update(reference=keep(base), every_level=dict(keep(every), difference=d, difference_sem=e))
    O.save(RESULTS, "loss.json", out)


STAGES = dict(loss=run_loss, fixed=lambda: TR.run_fixed(PROBLEM, PREVIOUS, RESULTS), fixed_master=lambda: TR.run_fixed_master(PROBLEM, RESULTS),
              previous=lambda: TR.run_previous(PROBLEM, PREVIOUS, RESULTS),
              optimum=lambda: TR.run_optimum(PROBLEM, PREVIOUS, RESULTS), validation=lambda: TR.run_validation(PROBLEM, RESULTS),
              map=lambda: TR.run_map(PROBLEM, RESULTS, PREVIOUS), evaluate=lambda: TR.run_evaluate(PROBLEM, RESULTS, CHAPTER8, 8, files=(__file__,)))
ORDER = ["fixed", "previous", "optimum", "validation", "map"]

if __name__ == "__main__":
    if sys.argv[1:] in (["-h"], ["--help"]):
        sys.exit(print(__doc__))
    os.makedirs(RESULTS, exist_ok=True)
    for stage in sys.argv[1:] or ORDER:
        t0 = time.time()
        STAGES[stage]()
        print("%s done in %.0f s" % (stage, time.time() - t0), flush=True)
