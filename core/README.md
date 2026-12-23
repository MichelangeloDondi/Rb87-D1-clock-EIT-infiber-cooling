# Shared code

Every chapter imports its physics, its numerical methods, its figures and its checks from this folder. [Start here](../START_HERE.md#parameter-changes-and-regression-tests) shows how the files of a chapter use it.

![The files of a chapter in the order in which they are used, and the chapters that read the results of others](../images/workflow.png)

*__Fig. 1. The workflow.__ (a) The files of a chapter in the order in which they are used. (b) The chapters whose results each chapter reads.*

## Physics

- [`constants.py`](constants.py): physical constants and atomic data, each with its source.
- [`structure.py`](structure.py): the sublevels and dipole matrix elements of the D1 and D2 lines from the joint diagonalization of the hyperfine, Zeeman and Stark terms.
- [`trap.py`](trap.py): the guided mode, the lattice with its trap frequencies and the Rabi frequency of a guided beam.
- [`motion.py`](motion.py) and [`oscillator.py`](oscillator.py): the axial motion in a site and the exact recoil operator.
- [`dressed.py`](dressed.py) and [`spectrum.py`](spectrum.py): the closed forms of the theory and the Fano profile of an optimum.
- [`parameters.py`](parameters.py): the parameters of the apparatus and of the study, with the chapter in which each enters.

## Models

- [`threelevel.py`](threelevel.py): the three-level atom of chapters 1 and 2.
- [`raman.py`](raman.py): the Raman pulse that reads the axial motion, its spectrum and its background, for chapter 15.
- [`d1.py`](d1.py): the D1 manifold from chapter 3 on, with coherent Λ blocks and eliminated couplings, and the D2 line from chapter 11 on.
- [`optics.py`](optics.py): the four configurations of the light of [Optics on the fiber axis](../docs/OPTICS.md).
- [`cloud.py`](cloud.py), [`orbits.py`](orbits.py) and [`trajectories.py`](trajectories.py): the frozen cloud of chapter 8, the radial orbits of chapter 9 and the quantum trajectories of chapter 10.
- [`ensemble.py`](ensemble.py) and [`pumping.py`](pumping.py): the trajectories at many settings, and the pump of |1,0⟩ in the moving cloud.

## Numerical methods

- [`lindblad.py`](lindblad.py): a matrix-free solver of the master equation, for full or block-diagonal density matrices.
- [`optimize.py`](optimize.py), [`manifold.py`](manifold.py) and [`search.py`](search.py): the searches of chapter 1, of chapters 2 to 9 and of the chapters that follow.
- [`keep.py`](keep.py): slow tables kept between runs in the temporary folder of the computer.

## Figures, pages and checks

- [`figures.py`](figures.py) and [`overview.py`](overview.py): the figures of the chapters and of the first page, each with a record of the results it was drawn from.
- [`level_scheme.py`](level_scheme.py) and [`style.py`](style.py): the level schemes and the style, which refuse a figure that breaks one of their rules.
- [`pages.py`](pages.py), [`prose.py`](prose.py) and [`places.py`](places.py): the generated numbers of the pages, the limits of the prose and the folders of the chapters.
- [`chapter.py`](chapter.py) and [`checks.py`](checks.py): the checks that every chapter shares, one line PASS or FAIL per check.
- [`published.py`](published.py): a master equation written from scratch, which checks chapters 1 and 6 and reproduces two published results.
- `test_*.py`: the tests, which [`run_checks.py`](../run_checks.py) runs. [`slow_test_force.py`](slow_test_force.py) takes several minutes and is run by hand.
