"""Run the first experiment on a computer: the same atoms are carried into the fiber, cooled, collected in one sublevel and counted. The program takes three to four minutes on a laptop.

    python experiment.py                                   960 atoms in ten runs, with light of an extinction ratio of 20 dB
    python experiment.py --purity 10                       the same in light of 10 dB
    python experiment.py --partners 0                      with one atom in each site, so that no atoms collide
    python experiment.py --heating 0 --field-spread 0      in a lattice without phase noise and in the same field in every run
    python experiment.py --atoms 3840                      four times the atoms, for half the error

The clock pair is cooled on the D2 line with the light of one laser, one EOM and one AOM, a quarter of which returns. A modulator in one lattice beam then moves atoms from |1,-1> to F = 2 on the red or on the blue sideband, and the
program counts them. It prints <n> of the atoms after each step and the <n> that the analysis reads from the counts, without and with the correction of the model. core/experiment.py holds the steps."""
import argparse
import json
import os

from core.inputs import between

for variable in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ.setdefault(variable, "1")                           # one thread of linear algebra for each process

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter, allow_abbrev=False)
parser.add_argument("--purity", type=float, metavar="DB", choices=(20.0, 15.0, 10.0), default=20.0, help="the extinction ratio of every cooling beam: 20, 15 or 10 dB (default %(default)g)")
parser.add_argument("--partners", type=between(0, 100), metavar="N", default=1.4, help="the mean number of other atoms in the site of an atom (default %(default)s, for 10^4 atoms)")
parser.add_argument("--heating", type=between(0, 1000, "quanta/s"), metavar="RATE", default=28.0, help="the quanta per second that the noise of the lattice phase adds (default %(default)g)")
parser.add_argument("--field-spread", type=between(0, 1000, "mG"), metavar="MG", default=10.0, help="the rms of the field from one run to the next in mG (default %(default)g)")
parser.add_argument("--atoms", type=between(96, 10 ** 6, kind=int), metavar="N", default=960, help="the number of atoms, in runs of 96 (default %(default)s)")
parser.add_argument("--processes", type=between(1, 256, kind=int), metavar="N", default=min(8, os.cpu_count() or 1), help="the processes that share the runs (default %(default)s)")


def _loaded(runs):
    from core import experiment as X
    X.prepare()
    return X.loaded(runs)


def _cooled(jobs):
    from core import experiment as X
    X.prepare()
    return [X.cooled(*job) for job in jobs]


def _counted(job):
    """the runs whose field lies on one step of the grid, after the sweep over one sideband: at once and after the wait"""
    from core import experiment as X
    X.prepare()
    step, side, runs, heating = job
    core = X.sweep(step, side)
    return [[X.counted(core, run, state, wait, heating) for wait in (0.0, X.WAIT_MS)] for run, state in runs]


def outputs(given):
    """the numbers that the program prints, for the parsed arguments"""
    from multiprocessing import Pool
    import numpy as np
    from core import experiment as X
    runs = list(range(max(1, round(given.atoms / X.GROUP))))
    share = -(-len(runs) // given.processes)                       # of the runs, for each process
    with Pool(given.processes) as pool:
        atoms = sum(pool.map(_loaded, [runs[k:k + share] for k in range(0, len(runs), share)], chunksize=1), [])
        mean = lambda key: float(np.mean([a[key] for a in atoms]))
        level = float(np.mean(np.concatenate([a["level"] for a in atoms])))
        print("transport  %.2g percent of the molasses is captured, and %.0f percent of these atoms arrive in %.0f ms\n           at %.0f uK across and %.0f uK along the fiber, <n> = %.1f" %
              (100 * mean("captured"), 100 * mean("carried"), mean("time_ms"), mean("across_uK"), mean("along_uK"), level), flush=True)
        alike = [runs[turn::2][k:k + share] for turn in (0, 1) for k in range(0, len(runs[turn::2]), share)]          # the runs of even and of odd number see the light with two ellipses, and a process keeps the light of its last run
        done = pool.map(_cooled, [[(given.purity, run, atoms[run], given.partners, given.heating, given.field_spread) for run in part] for part in alike], chunksize=1)
        states = [state for _, state in sorted(zip(sum(alike, []), sum(done, [])), key=lambda q: q[0])]
        n, ok = (np.concatenate([q[k] for q in states]) for k in ("n", "trapped"))
        print("cooling    <n> = %.2g +- %.1g after 10 ms, from %d atoms\n           %.0f percent of them are then collected in |1,-1>" %
              (n[ok].mean(), n[ok].std() / np.sqrt(ok.sum()), len(n), 100 * np.mean([q["home"] for q in states])), flush=True)
        steps = {}
        for run, state in zip(runs, states):
            steps.setdefault(X.field_step(run, given.field_spread), []).append((run, state))
        jobs = [(step, side, group, given.heating) for step, group in steps.items() for side in (1, -1)]
        swept = pool.map(_counted, jobs, chunksize=1)
    pairs = [list(zip(red[k], blue[k])) for red, blue in zip(swept[::2], swept[1::2]) for k in range(len(red))]          # for each run (red, blue) at once and after the wait
    order = [(run % 2, state) for group in steps.values() for run, state in group]
    r = X.summary([state for _, state in order], [turn for turn, _ in order], [p[0] for p in pairs], [p[1] for p in pairs])
    print("counts     percent in F = 2 after a sweep   red    blue    none")
    for text, key in (("at once", "at_once"), ("after a wait of %.0f ms" % X.WAIT_MS, "waited")):
        print("           %-29s %5.2f  %5.1f   %5.2f" % (text, *(100 * v for v in r[key])))
    print("analysis   <n> = %.2g +- %.1g at the end of the cooling, from these counts" % (r["reading"], r["reading_sem"]))
    with open(os.path.join(os.path.dirname(X.SETTINGS), "factor.json"), encoding="utf-8") as f:
        line = json.load(f)["line"]                                # of the reading against the impurity of the light, from other clouds (chapter 45, stage factor)
    r["factor"] = line[0] + line[1] * 10 ** (-0.1 * given.purity)
    print("corrected  <n> = %.2g +- %.1g with the factor %.2f of the model for this light" % (r["factor"] * r["reading"], r["factor"] * r["reading_sem"], r["factor"]))
    return r


if __name__ == "__main__":
    outputs(parser.parse_args())
