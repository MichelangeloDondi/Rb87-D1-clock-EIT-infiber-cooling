# Reproduction

[← README](../README.md) · [Start here](../START_HERE.md) · [Index](INDEX.md)

The code requires Python 3.12 and the packages in [`requirements.txt`](../requirements.txt). The commands are those of macOS and Linux. On Windows the interpreter of the environment is `.venv\Scripts\python`. The checks also run in a copy downloaded as a ZIP file.

```bash
git clone --depth 1 https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling.git
```

The option `--depth 1` takes the last commit alone, which suffices to run and check the study. The whole history adds about 300 MB of earlier figures and results.

```bash
cd Rb87-D1-clock-EIT-infiber-cooling
```

```bash
python3.12 -m venv .venv
```

```bash
.venv/bin/pip install -r requirements.txt
```

```bash
.venv/bin/python run_checks.py
```

The commands that run the code call the interpreter of the virtual environment, `.venv/bin/python`. The docstrings of `run.py` and `config.py` write a bare `python`. It means the same interpreter once `source .venv/bin/activate` has run in the shell. The environment may also lie outside the clone, since `run_checks.py` runs every file with its own interpreter and each script finds the repository from its own path.

[`run_checks.py`](../run_checks.py) runs the tests of the shared code in [`core/`](../core), the self-tests of the tools in [`tools/`](../tools) and the checks of the theory and of every chapter. It prints one line per check. `run_checks.py core` restricts it to the shared code and the tools. `run_checks.py theory` or `run_checks.py 01` restricts it to the theory or to one chapter. Every chapter stores its results in `results/`. Its checks therefore take from 1 s (the theory) to about half an hour (chapter 9) on the continuous integration of the repository. The whole suite takes from about 20 min to an hour. The checks of chapters 1 to 9 recompute ⟨n⟩ at the stored optimum. One slow test takes several minutes: the convergence of the radial force of chapters 9 and 10 in its numerical parameters. `run_checks.py` skips it, and it runs with:

```bash
.venv/bin/python core/slow_test_force.py
```

## Recomputing a chapter

The theory is the one to try first. Its computation, figures and checks take one to two minutes:

```bash
cd theory && ../.venv/bin/python run.py && ../.venv/bin/python plots.py && ../.venv/bin/python checks.py
```

![The computing time of chapters 1 to 15 and the memory of their processes](../images/computing_time.png)

*__Fig. 1. The time and memory to recompute chapters 1 to 15.__ (a) The computing time on a ten-core computer. (b) The memory of the run, as the number of processes times the largest memory of each. Chapters 8 to 10 are computed for the default initial temperature. The last two rows are tools, which take the word `run`.*

The first optimization to try is chapter 2, which takes about 25 minutes on eight processes. The times assume the number of processes of Fig. 1b. Those of chapters 4 and 5 were measured on a ten-core computer that ran other computations at the same time. Each search of chapters 2 to 10 starts from the stored optimum of the chapter before ([Start here](../START_HERE.md#parameter-changes-and-regression-tests)). Recomputing these chapters therefore takes about 105 hours, one after the other. Chapter 11 is much faster than the others, since its searches use the [quick evolution](../chapters/11_d2_line/APPENDIX.md#c-the-evolution-in-few-solves) and few evaluations.

Most of chapters 16 to 31 take between ten minutes and nine hours each on ten processes. Chapter 28 and chapters 32 to 38 take between one and ten hours each on a node with 56 processors ([On a cluster](#on-a-cluster)). [Start here](../START_HERE.md#parameter-changes-and-regression-tests) shows which chapter reads the results of which.

`RUN_WORKERS` sets the number of processes. Its default is 8 up to chapter 10, in [`core/optimize.py`](../core/optimize.py), and 10 from chapter 11 on. The compass search evaluates 2d points in each iteration, for d coordinates ([Start here](../START_HERE.md#optimization-method)). First check that the number of processes times the memory per process stays well below the free memory. Then set `RUN_WORKERS` at or above 2d and above the number of cores. On a processor with performance and efficiency cores the processes then share all cores, and the fast ones complete more evaluations. The linear algebra must use one thread per process. `run.py` and `plots.py` enforce this through `OPENBLAS_NUM_THREADS`, `OMP_NUM_THREADS` and `VECLIB_MAXIMUM_THREADS`. One thread also keeps a redrawn figure identical to the byte.

Time one evaluation and measure its memory before a long run. In chapters 3 to 9 this command evaluates ⟨n⟩ after 10 ms at the stored optimum and prints it beside the stored value. `/usr/bin/time -l` gives the time and the largest resident memory on macOS, and `/usr/bin/time -v` on Linux:

```bash
cd chapters/03_d1_manifold && /usr/bin/time -l ../../.venv/bin/python -c "import run, numpy as np; from core import manifold as MF, optimize as O; o = O.load(run.RESULTS, 'optimum.json'); x = np.array(o['refinement']['x']); print(MF.after(run.PROBLEM, run.PROBLEM.settings(x), start='default')[0], o['n_10ms'])"
```

In chapter 9 one evaluation computes its nineteen radii on `RUN_WORKERS` processes, and `RUN_WORKERS=1` times it as one process of the search.

## Running one stage

Without arguments, `run.py` reruns the stages of its chapter in the order that produced the stored results. It overwrites the tracked files in `results/`. In chapters 1 to 10 this takes from about 25 minutes to about two days. An interrupted run leaves some of these files new and the others old. Each `run.py` lists its stages and the files they write in its docstring, which `python run.py --help` prints. Run one stage at a time:

```bash
cd chapters/02_lattice_motion && ../../.venv/bin/python run.py optimum:default
```

The part after the colon restricts a stage to one initial temperature: default, colder or hotter. Chapter 10 takes the name of a stage alone, and the theory has no stages. Git restores the tracked files of a chapter folder:

```bash
git checkout -- chapters/02_lattice_motion/
```

## On a cluster

The searches and the clouds of chapters 14 and 28 and of chapters 32 to 38 suit a cluster. Each search and each cloud is stored in `units/` when it ends, so that the next task continues from the stored parts. An array of short tasks also starts sooner than one long job. This job file for SLURM gives each task one line of a list:

```bash
#!/bin/bash
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=24
#SBATCH --mem-per-cpu=2G
#SBATCH --time=02:00:00
#SBATCH --output=%x_%A_%a.out
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MPLBACKEND=Agg PYTHONDONTWRITEBYTECODE=1
export RUN_WORKERS=$SLURM_CPUS_PER_TASK RUN_ISOTOPE=${ISOTOPE:-87}
cd "$SLURM_SUBMIT_DIR/chapters/$1" || exit 1
"$SLURM_SUBMIT_DIR/.venv/bin/python" -u run.py "$(sed -n "$((SLURM_ARRAY_TASK_ID + 1))p" "$SLURM_SUBMIT_DIR/$2")"
```

It starts from the root of the clone with the folder of a chapter and a list that holds a stage in each line:

```bash
printf "%s\n" equal:D2_clock,_EOM equal:D2_stretched,_EOM > stages.txt
sbatch --job-name=clouds --array=0-1 job.slurm 14_polarization stages.txt
```

The stages of chapter 28 divide their work in another way. A process with `FARM_PART=0/9` in its environment computes the first of nine parts, and the one that finds every part stored writes the result. On 56 processors the clouds of chapter 32 take about 20 minutes, a search for one of its pairs 45 minutes and the pulses of chapter 36 under nine conditions 45 minutes. The longest stage is `light` of chapter 37 with several hours.

## Figures, pages and settings

The figures and the generated numbers of the README and of the pages in `docs/` come from the stored results through [`core/figures.py`](../core/figures.py) and [`core/pages.py`](../core/pages.py). Every chapter's `plots.py` calls `core.pages.sync_all` after drawing its own figures. It rewrites the generated parts of the README and `START_HERE.md`, of `DESIGN.md` and `INDEX.md` and of the pages in `docs/`. It also redraws the figures of the repository in `images/`. A `plots.py` run takes under a minute. The figures of the fiber photographs come from [`tools/fiber_figures.py`](../tools/fiber_figures.py), and the fringe filter of the photographs is [`tools/fringe_filter.py`](../tools/fringe_filter.py). The searches and figures of [the optics on the fiber axis](OPTICS.md#reproduction) come from [`tools/optics.py`](../tools/optics.py). That page gives the time of each search.

The modeling choices are in [`config.py`](../config.py). They range from the lattice power to the limits of the modulators. They may be changed to explore another configuration. The chapters must then be recomputed. A few settings are outside `config.py`, and [Start here](../START_HERE.md#parameter-changes-and-regression-tests) lists them. Physical constants and atomic data are in [`core/constants.py`](../core/constants.py), each with its source. They are not meant to be edited. [Appendix 3F](../chapters/03_d1_manifold/APPENDIX.md#f-atomic-data) lists the atomic data with their uncertainties and primary sources, most of them through Steck's compilation [1].

## References

1. D. A. Steck, *Rubidium 87 D Line Data*, revision 2.3.4 (2025), [steck.us/alkalidata](https://steck.us/alkalidata).
