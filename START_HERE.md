# Start here

[← README](README.md) · [Testing the simulation](docs/TESTING.md) · [Chapters](chapters/README.md) · [Open questions](docs/OPEN_QUESTIONS.md)

This guide leads from a fresh clone to a chapter of your own. It assumes familiarity with atomic physics and with Python.

## Running the checks

```bash
git clone --depth 1 https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling.git
```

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
.venv/bin/python simulate.py
```

The last command cools a cloud of 440 atoms in about a minute and prints ⟨n⟩ beside the value of the study. [Testing the simulation](docs/TESTING.md) goes through its options. The checks of one chapter take from a second to half an hour, those of chapter 1 about 10 s, and the whole suite from 20 minutes to an hour:

```bash
.venv/bin/python run_checks.py 01
```

On Windows the interpreter is `.venv\Scripts\python`. The docstrings write a bare `python` for the same interpreter.

## Reading order

<img src="images/chapters.png" alt="The chapters by theme, with a drawing of what each one adds and the mean axial occupation at its optimum" width="760">

*__Fig. 1. The chapters by theme.__ What each one adds to the model, and ⟨n⟩ at the end of the cooling at its optimum from 200/30 µK.*

1. The [README](README.md) gives the apparatus, the design and its limits.
2. The [theory](theory/README.md) derives EIT sideband cooling step by step, from the two-level atom to the D1 line of ⁸⁷Rb. It is written as a course.
3. The argument of the study runs through ten chapters, which [the map of the chapters](chapters/README.md) names. [Chapter 1](chapters/01_three_level/README.md) solves the theory numerically, [chapter 7](chapters/07_f1_interference/README.md) completes one atom, and [chapter 10](chapters/10_trajectories/README.md) lets a cloud move through the core.
4. [The model](docs/MODEL.md) states every equation of the simulation on one page, with the function that computes it.
5. [Design choices](docs/DESIGN.md) and [the modulators](docs/MODULATORS.md) explain the choice of the apparatus, and [the measurement](docs/MEASUREMENT.md) the methods that determine ⟨n⟩. [The first experiment](docs/FIRST_EXPERIMENT.md) combines them into a plan.
6. [Limitations](docs/LIMITATIONS.md) weighs every assumption, and [the open questions](docs/OPEN_QUESTIONS.md) give the next steps.

[Conventions and notation](docs/NOTATION.md) lists every symbol.

## Chapter structure

Each chapter is one page, its `README.md`. It opens with the result. The level scheme of its optimum and the model follow, then the optimum with its tolerances and the results of the chapter itself. Beside it, `APPENDIX.md` holds the derivations and `VALIDATION.md` shows how each number was checked. A chapter stores its numbers in `results/` and its figures in `images/`, as PNG for the pages and as PDF for print.

## Parameter changes and regression tests

![The files of a chapter in the order in which they are used, and the chapters that read the results of others](images/workflow.png)

*__Fig. 2. Files and results of a chapter.__ (a) The files of a chapter in the order in which they are used. (b) A dot stands where the run of a chapter reads the stored results of another one. An open circle marks a later chapter.*

A change goes where it belongs, never into the results or into generated text. The modeling choices are in [`config.py`](config.py), the physics and the methods in [`core/`](core/README.md) and the stages of a chapter in its `run.py`. After a change:

1. Run the unit tests concerned, for example `.venv/bin/python core/test_d1.py`.
2. Recompute the affected chapters in the order of their numbers, each with `run.py` and then `plots.py`. A change to a chapter leaves those out of date that read it, directly or through others (Fig. 2b). Where an open circle marks a later chapter, run the earlier one once more after it. The theory reads chapters 6 and 7.
3. Run `run_checks.py`.

`run.py` without arguments overwrites the stored results of its chapter, which takes from 25 minutes to two days. `run.py --help` prints its stages. Run [one stage at a time](docs/REPRODUCTION.md#running-one-stage) instead, after timing one evaluation and checking the memory. Git restores the tracked files of a chapter:

```bash
git checkout -- chapters/07_f1_interference/
```

A few settings are outside `config.py`. The bounds of the search coordinates are `PROBLEM.lower`, `PROBLEM.upper` and `PROBLEM.B_RANGE_G`, changed in a chapter's `run.py` as in [chapter 7](chapters/07_f1_interference/run.py). Chapters 8 to 10 hold some coordinates with `PROBLEM.frozen`. The cut of the cloud is `PROFILE_MIN` in [`core/cloud.py`](core/cloud.py). The smallest two-photon detuning between tones treated incoherently is `SECULAR_MIN_MHZ` in [`core/d1.py`](core/d1.py), 5 MHz.

## Changing one parameter

To try one change, set `TRAP_POWER_W` in `config.py` from 0.5 W to 0.6 W and run the checks of chapter 1, which take about 10 s:

```bash
.venv/bin/python run_checks.py 01
```

Two checks fail, those of the numbers of its pages and of the recomputed optimum. The second gives the recomputed ⟨n⟩ after 10 ms and the stationary ⟨n⟩ against the stored ones:

```text
FAIL the optimum recomputes to the stored values: 1.121149e-04 and 9.931220e-05 against 1.042975e-04 and 8.416679e-05
```

The stored optimum was computed in a lattice of 0.5 W per beam. Set the value back by hand or with git:

```bash
git checkout -- config.py
```

The same change through the program of the first section leaves every file as it is, and `--optimize` finds the light for the new lattice:

```bash
.venv/bin/python simulate.py --power 0.6 --optimize
```

## Optimization method

Chapters 1 to 9 minimize ⟨n⟩ after 10 ms with the master equation of their model. Chapter 1 maps ⟨n⟩ over the detuning and the probe ratio and refines the best point with the Nelder–Mead method ([`core/optimize.py`](core/optimize.py)). From chapter 2 on a parallel compass search evaluates the 2d points x ± hᵢeᵢ around the current one in d coordinates ([`core/manifold.py`](core/manifold.py)),

```math
x \to x \pm h_i e_i \quad \text{with the lowest } \langle n\rangle, \qquad h \to h/2 \quad \text{if none lowers } \log\langle n\rangle \text{ by } 10^{-4}. \qquad (1)
```

It ends when every step is below its tolerance. The coordinates are the logarithms of Δ and of the probe ratio, ε, δ_eff and the settings that a chapter adds. Each search starts at the optimum of the previous chapter, which is also the comparison that the chapter reports. Where ⟨n⟩ has a second minimum, `run.py restart` searches from a point in it and keeps the better optimum.

Chapter 10 searches with quantum trajectories and moves only when a neighbor lowers ⟨n⟩ by more than 2.5 standard errors of the difference. Chapters 11 to 13 search the axis with a compass round whose parabolas give a joint step ([`core/search.py`](core/search.py)). In the moving cloud they rank the settings by ⟨n⟩ averaged between 7 and 10 ms. A repeated run agrees with the stored one within its standard errors, since rounding moves the times of some jumps ([Appendix 10D](chapters/10_trajectories/APPENDIX.md#d-statistics)).

## Repository layout

![The five steps of the model, from the light to the mean axial occupation of the cloud, each with its equation and its files](images/model.png)

*__Fig. 3. The model and its files__ in [`core/`](core/README.md), from the light to the mean over a cloud.*

- [`chapters/`](chapters/README.md) holds one folder per chapter, with its three pages, its three scripts and the folders `results/` and `images/`.
- [`theory/`](theory/README.md) holds the derivations, one page per part.
- [`config.py`](config.py) holds the settings. [`simulate.py`](simulate.py), [`experiment.py`](experiment.py), [`minimal.py`](minimal.py) and [`sources.py`](sources.py) are the programs of [the testing page](docs/TESTING.md).
- [`core/`](core/README.md) holds the shared physics, the numerical methods, the figures and the tests.
- [`tools/`](tools/README.md) holds the studies beside the chapters and the figures of the photographs.
- [`docs/`](docs/README.md) holds the pages on the results and their limits, on the apparatus and on the applications.
- [`latex/`](latex/README.md) holds the same text as LaTeX, with the figures as PDF.

## Extension of the study

A new chapter starts from a copy of the closest existing one. Chapters 2 to 7 treat one atom on the axis and chapter 10 a cloud. The later chapters compare configurations in the moving cloud, and [chapter 44](chapters/44_tripods/README.md) is a short example.

1. The physics goes into `core/`. A model is a *problem* class such as `core.d1.CombProblem`, `core.orbits.OrbitProblem` or `core.pumping.PumpProblem`. It maps the search coordinates to settings, and the settings to the tones at the atom. A new apparatus value goes into `config.py`, and its entry into `core/parameters.py`.
2. `run.py` lists the stages, those of [`core/manifold.py`](core/manifold.py) for one atom and those of [`core/trajectories.py`](core/trajectories.py) for a cloud.
3. `plots.py` draws the figures through [`core/figures.py`](core/figures.py) and writes the generated numbers through [`core/pages.py`](core/pages.py).
4. `checks.py` calls the checks of [`core/chapter.py`](core/chapter.py) and adds its own.

[`core/style.py`](core/style.py) and [`core/level_scheme.py`](core/level_scheme.py) hold the rules of the figures and [`core/prose.py`](core/prose.py) those of the prose. [`core/test_chapters.py`](core/test_chapters.py) checks the structure of every chapter folder. A new chapter joins its theme in the list `THEMES` of [`core/pages.py`](core/pages.py), and its drawing and short title join `ICONS` and `TITLES` of [`core/overview.py`](core/overview.py). After `git add` of the new folder, its `plots.py` rewrites the navigation, the map and the index. `python sources.py --build` then adds its numbers to the list of the sources.
