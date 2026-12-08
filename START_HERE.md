# Start here

This page is for someone who takes over the project: what to read first, how to run it, and how to change it without breaking it. It assumes a background in atomic physics and Python, and no knowledge of this repository.

## Reading order

1. **[`README.md`](README.md)**: the opening figure, the question and the prediction at a glance, the apparatus, the results of every chapter in one table, the measurements that would test the predictions, and the known limitations.
2. **[Chapter 0](00_theory/README.md)**: EIT cooling derived for a three-level atom: dark and dressed states, the Fano profile, the cooling and heating rates, and why the beams counter-propagate and the field lies along the fiber.
3. **[Chapter 1](01_three_level/README.md)**: the same physics solved numerically with the master equation. Every later chapter uses this pipeline.
4. **Chapters [3](03_d1_manifold/README.md) and [4](04_eom_aom/README.md)**: the real atom (all sixteen D1 sublevels) and the real optics (one laser, an electro-optic and an acousto-optic modulator).
5. **[`DESIGN.md`](DESIGN.md)**: why the apparatus and the model are set up as they are, and which alternatives are left for later chapters.

Each chapter has three pages (chapter 0 has no appendix): `README.md` (result, model, figures), `APPENDIX.md` (derivations and model details) and `VALIDATION.md` (how each number was checked).

## Reading a chapter page

A chapter page opens with its result and the table of its optimal settings. From chapter 3 to chapter 9, the same five figures follow, drawn by the same code; chapters 1 and 2 share the last four and open with figures of their own.

1. **Level scheme** of the optimum: the sublevels with their shifts, each tone as an arrow whose width is proportional to its Rabi frequency, and the dark state shaded. The legend states the conventions.
2. **Map**: ⟨n⟩ after 10 ms and in the stationary state against the detuning Δ and the probe ratio r around the optimum.
3. **Optimum**: ⟨n⟩ against time at the optimum and at the optimum of the previous chapter, and the tolerance to the beam powers and to the two-photon detuning.
4. **Initial temperature**: the cooling from each initial temperature computed (three up to chapter 7, the default one in chapters 8 to 10 for now), and the populations of the axial levels.
5. **Fano profile**: the resonances of the dark state, the modulus and phase of their amplitudes and of their sum, and the spectrum at the carrier and the two motional sidebands.

Chapters 6 and 7 add a sixth figure: the cooling against the magnetic field, along the axis and across it, and averaged over field noise; chapter 9 adds the radial motion at the optimum. Chapter 10 follows single atoms as quantum trajectories and has figures of its own: the level scheme, the test of the description of chapter 9, the map, the optimum, the Fano profile and single trajectories at the optimum.

## Running it

```bash
python3.12 -m venv .venv
```

```bash
.venv/bin/pip install -r requirements.txt
```

```bash
.venv/bin/python run_checks.py
```

The checks of a chapter take minutes to tens of minutes, mostly for one recomputation of its optimum, because every chapter stores its results. A full recomputation of a chapter takes from minutes (chapters 0 to 2) to several hours (chapters 3 and later); the table in the [README](README.md#reproduction) lists the times. Before a long run, time one evaluation and check the memory per process.

## Where things live

* **Physical constants and atomic data**, each with its source: [`core/constants.py`](core/constants.py). Not to be edited.
* **Modeling choices** (lattice power, temperatures, device limits): [`config.py`](config.py). Edit freely, then recompute.
* **Atomic structure**: [`core/structure.py`](core/structure.py) diagonalizes the hyperfine, Zeeman and Stark terms together; the Clebsch–Gordan coefficients follow from the Wigner–Eckart theorem in the |m_J, m_I⟩ basis, and [`core/test_structure.py`](core/test_structure.py) checks them against the Breit–Rabi formula and Steck's tables.
* **Models**: [`core/threelevel.py`](core/threelevel.py) (chapters 1 and 2) and [`core/d1.py`](core/d1.py) (chapter 3 on). A chapter's model is a *problem* class that turns search coordinates into settings and settings into tones.
* **Solver**: [`core/lindblad.py`](core/lindblad.py), a matrix-free master-equation solver with Krylov time evolution.
* **Search**: [`core/manifold.py`](core/manifold.py), the parallel compass search and the standard stages of every chapter.
* **Figures and pages**: [`core/figures.py`](core/figures.py), [`core/level_scheme.py`](core/level_scheme.py) and [`core/pages.py`](core/pages.py). Every number on a chapter page is generated from its results; do not edit generated text by hand.

## Changing something safely

1. Make the change in `core/` or in a chapter's `run.py`, never by editing results or generated text.
2. Run the affected unit tests, for example `.venv/bin/python core/test_d1.py`.
3. Recompute the affected chapters (`run.py`, then `plots.py`).
4. Run `run_checks.py`. It refuses a page whose numbers differ from the results, a figure drawn from older results, and a chapter folder that bypasses the shared code.

## Getting oriented in the physics

* The atom: ⁸⁷Rb on the D1 line, cooled on the Λ system |1,−1⟩ – |2′,0⟩ – |2,+1⟩, whose two-photon resonance is insensitive to the magnetic field at 3.23 G.
* The trap: one site of a 1064 nm lattice inside a hollow-core fiber, ω_z/2π ≈ 301 kHz along the axis.
* The figure of merit: the mean axial occupation ⟨n⟩ after 10 ms, from three initial temperatures.
* The method: each chapter adds one piece of physics, re-optimizes the settings, and reports how much the result moved.
