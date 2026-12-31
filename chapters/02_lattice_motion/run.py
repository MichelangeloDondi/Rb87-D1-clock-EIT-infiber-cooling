"""The computations of chapter 2. Each stage writes files in results/, which plots.py and checks.py read:

    python run.py optimum       results/optimum*.json       the optimum for each start, and the curves at it
    python run.py map           results/map.json            <n> after 10 ms and stationary over the detuning and the probe ratio
    python run.py validation    results/validation*.json    convergence in the axial levels and independent routes
    python run.py transfer      results/transfer.json       <n> after 10 ms from each start at the settings of the default optimum
    python run.py previous      results/previous.json       <n>(t) at the optimum of the previous chapter, in the model of this chapter
    python run.py sidebands     results/sidebands.json      the red-sideband frequency and cooling rate of each axial level
    python run.py               all six, in this order

The model is the three-level model of chapter 1 with the axial motion of the lattice site in place of the harmonic oscillator
(core.threelevel.LambdaProblem, core/motion.py). The search for the default start begins at the optimum of chapter 1; the colder and hotter
starts begin at the optimum of the default start. A stage can be restricted to one start, as in "python run.py optimum:hotter". RUN_WORKERS
sets the number of processes (default 8; each holds less than 0.2 GB); all stages take about 25 minutes on eight cores.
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
from core import threelevel as T, manifold as MF, optimize as O, parameters as par, dressed as D, motion as MO          # noqa: E402

PROBLEM = T.LambdaProblem(MO.LATTICE)
RESULTS = os.path.join(HERE, "results")
PREVIOUS = os.path.join(os.path.dirname(HERE), "01_three_level", "results")
STARTS = list(par.STARTS)


def first_point(start):
    """the coordinates where the search begins: the optimum of chapter 1, or for the colder and hotter starts that of the default start"""
    if start != "default":
        return np.array(O.load(RESULTS, "optimum.json")["refinement"]["x"])
    r = O.load(PREVIOUS, "optimum.json")["refinement"]
    return np.array([np.log10(r["Delta_MHz"]), np.log10(r["ratio"]), r["epsilon_kHz"], r["delta_kHz"]])


def sidebands():
    """the red-sideband frequency (E_n - E_(n-1))/h of each axial level, in the harmonic oscillator and in the lattice site, and the cooling
    rate per quantum that the narrow resonance gives it, Gamma V^2 |G(Delta + delta + omega_n)|^2 (Eq. T.22 of the theory, with the sideband
    of level n in place of omega_z), at the optimum of chapter 1 and at that of this chapter"""
    N = PROBLEM.N
    harmonic = np.diff(MO.HARMONIC.energies(N + 1)) / T.TWO_PI * 1e3
    lattice = np.diff(MO.LATTICE.energies(N + 1)) / T.TWO_PI * 1e3
    out = dict(n=list(range(1, N + 1)), harmonic_kHz=harmonic.tolist(), lattice_kHz=lattice.tolist())
    for key, s in (("chapter1", O.settings_of(O.load(PREVIOUS, "optimum.json")["refinement"])),
                   ("chapter2", PROBLEM.settings(np.array(O.load(RESULTS, "optimum.json")["refinement"]["x"])))):
        V2 = (2 * T.ETA) ** 2 * s.Omega_p ** 2 * s.Omega_c ** 2 / (4 * s.Omega ** 2)
        # the dark state lies at Delta + delta in the frame of the theory when delta is nonzero; the sideband of level n adds omega_n
        rate = lambda w_kHz: 1e6 * T.GAMMA * V2 * np.abs(D.resolvent(s.Delta + s.delta + T.TWO_PI * w_kHz * 1e-3, s.Delta, s.Omega, T.GAMMA)) ** 2
        out[key] = dict(harmonic=rate(harmonic).tolist(), lattice=rate(lattice).tolist(),
                        narrow_kHz=float(D.narrow_shift(s.Delta, s.Omega) / T.TWO_PI * 1e3 - s.delta_kHz),
                        width_kHz=float(D.dressed_widths(s.Delta, s.Omega, T.GAMMA)[0] / T.TWO_PI * 1e3))
    O.save(RESULTS, "sidebands.json", out)


STAGES = dict(optimum=lambda st: MF.run_optimum(PROBLEM, RESULTS, first_point(st), st), map=lambda st: MF.run_map(PROBLEM, RESULTS),
              validation=lambda st: MF.run_validation(PROBLEM, RESULTS, st), transfer=lambda st: MF.run_transfer(PROBLEM, RESULTS),
              sidebands=lambda st: sidebands(), previous=lambda st: MF.run_previous(PROBLEM, RESULTS, first_point("default")))
ONCE = {"map", "transfer", "sidebands", "previous"}

if __name__ == "__main__":
    if sys.argv[1:] in (["-h"], ["--help"]):
        sys.exit(print(__doc__))
    for arg in sys.argv[1:] or ["optimum:default", "map", "optimum:colder", "optimum:hotter", "validation", "transfer", "sidebands", "previous"]:
        stage, _, start = arg.partition(":")
        for st in [start] if start else (["default"] if stage in ONCE else STARTS):
            t0 = time.time()
            STAGES[stage](st)
            print("%s:%s done in %.0f s" % (stage, st, time.time() - t0), flush=True)
