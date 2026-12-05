# EIT cooling of ⁸⁷Rb on the D1 clock transition in a hollow-core fiber

This repository models electromagnetically induced transparency (EIT) cooling of the axial motion of ⁸⁷Rb atoms held in a 1064 nm optical lattice inside a hollow-core fiber. The cooling operates on the D1 line, on the Λ system formed by the clock states |F = 1, m_F = −1⟩ and |F = 2, m_F = +1⟩ of 5S₁/₂ and the state |F′ = 2, m_F′ = 0⟩ of 5P₁/₂. The figure of merit is the mean axial occupation ⟨n⟩ after 10 ms of cooling from a thermal state, together with its stationary value.

The study proceeds in chapters. Chapter 0 derives the theory of EIT cooling in the dressed-state formalism. Each subsequent chapter adds one refinement to the model, optimizes the settings again within the refined model, and reports how the optimal configuration and its ⟨n⟩ change. Every chapter page opens with its result and a table of the parameters that enter it, and every number on a page is generated from the stored results and verified by the chapter's checks.

## Chapters

| chapter | folder | subject |
|---|---|---|
| 0 | [`00_theory`](00_theory/README.md) | The theory of EIT cooling: the dark and dressed states, the excitation spectrum, the cooling and heating rates and the limit of cooling, each checked against an exact diagonalization. |
| 1 | [`01_three_level`](01_three_level/README.md) | The three-level model: the validity of the closed-form cooling rates, and the optimum of four independent settings. |
| 2 | `02_d1_manifold` | The sixteen sublevels of the D1 line driven by the control, the probe and two repumping tones set independently, without Zeeman and Stark shifts, with the dark resonance through \|2′,0⟩. |
| 3 | `03_eom_aom` | One laser, a fiber electro-optic modulator and a double-passed acousto-optic modulator: the four tones tied together, with the modulation frequency and index, the acousto-optic shift and the back-reflection as settings. |
| 4 | `04_stark_zeeman` | The Zeeman shifts at the field of 3.23 G at which the clock transition in the lattice is insensitive to the field to first order, and the Stark shifts of the lattice, diagonalized together with the hyperfine structure. |
| 5 | `05_second_dark_state` | The second dark resonance, through \|2′,1⟩, with the magnetic field as a fifth setting. |
| 6 | `06_f1_dark_states` | The dark resonances through \|1′,0⟩ and \|1′,1⟩ of the F′ = 1 level, and their effect on the decay out of the clock pair and on its repumping. |
| 7 | `07_frozen_cloud` | A cloud at 200 µK radially and 30 µK axially, with the atoms at fixed radii across the transverse profiles of the lattice and of the 795 nm light. |
| 8 | `08_semiclassical_monte_carlo` | Radial motion through these profiles, with the internal and axial dynamics treated quantum mechanically. |
| 9 | `09_quantum_monte_carlo` | Quantum trajectories in which each spontaneous emission carries the quantum jump, the axial recoil and the radial recoil together. |
| 10 | `10_cooling_beam_mode` | The guided mode of the 795 nm light in a fiber whose 1064 nm mode has a radius of 19 µm, in place of the assumption of equal radii. |
| 11 | `11_two_tone_aom` | A second radio-frequency tone on the acousto-optic modulator, to compensate the radial variation of the light shift. |
| 12 | `12_second_eom_sideband` | The lower first-order sideband of the electro-optic modulator. |
| 13 | `13_lp02_trap` | A lattice in the LP02 mode of the fiber. |
| 14 | `14_trap_scattering` | The photons scattered from the lattice light. |
| 15 | `15_trap_wavelength` | A lattice wavelength between 820 and 900 nm, where multi-watt sources are available: the larger polarizability lowers the power needed for a given depth, at the cost of stronger scattering and larger differential light shifts. |

## Conventions

* **Numbering.** Equations, figures and tables are numbered by chapter: Eq. (0.15) is the fifteenth equation of chapter 0, and Table V1.2 the second table of the validation of chapter 1.
* **Units.** The code uses angular frequencies in rad/µs and times in µs. Pages and figures quote every angular frequency as ω/2π, in MHz or kHz.
* **Frame and signs.** Hamiltonians are written in the frame rotating at the optical frequencies of the control and the probe. The detuning Δ is positive above resonance (blue detuning), and the two-photon detuning δ is the detuning of the probe minus that of the control.
* **Direction and polarization.** The fiber axis is z, and the quantization axis is the fiber axis. The control propagates along +z with σ⁻ polarization, the probe along −z with σ⁺ polarization.
* **Structure.** Every sublevel energy and every dipole matrix element comes from the full diagonalization of the hyperfine, Zeeman and Stark terms ([`core/structure.py`](core/structure.py)); chapters that omit a term set its field to zero rather than use an approximate formula.
* **Level schemes.** The color of an arrow identifies the sideband of the electro-optic modulator from which its tone originates (carrier blue, +1 sideband green); solid arrows belong to the forward beam and dashed arrows to the backward beam; the excited sublevels at which the two excitation paths interfere are red. Each arrow carries a letter, and its row in the table beneath the scheme is labeled by that letter and the excited hyperfine level F′ that it addresses (a2 for arrow a on F′ = 2).

## Notation

Each symbol keeps one meaning in every chapter.

| symbol | meaning |
|---|---|
| \|g₁⟩, \|g₂⟩, \|e⟩ | the clock states \|F = 1, m_F = −1⟩ and \|F = 2, m_F = +1⟩, and the excited state \|F′ = 2, m_F′ = 0⟩ |
| Γ | natural linewidth of 5P₁/₂, Γ/2π = 5.75 MHz |
| Ω_c, Ω_p, Ω | Rabi frequencies of the control (on \|g₂⟩ → \|e⟩) and of the probe (on \|g₁⟩ → \|e⟩), and Ω² = Ω_c² + Ω_p² |
| r | probe ratio Ω_p/Ω_c |
| Δ | detuning of the control from \|g₂⟩ → \|e⟩, positive above resonance |
| δ | two-photon detuning: the detuning of the probe minus that of the control |
| p | placement Ω²/[4ω_z(Δ + ω_z)]; p = 1 places the narrow resonance on the red sideband in the closed forms |
| ω_z | axial trap frequency |
| η | Lamb–Dicke parameter of one 795 nm photon along the fiber axis |
| a, a† | annihilation and creation operators of the axial motion |
| ⟨n⟩ | mean axial occupation |
| N | number of axial levels retained |
| δ₊, γ₊ | light shift and width of the narrow dressed state |
| A₋, A₊, W | cooling and heating rates of the closed forms, and the relaxation rate W = A₋ − A₊ |
| b₁, b₂ | branching ratios of the decay of \|e⟩ into \|g₁⟩ and \|g₂⟩ in the three-level model |
| U | ground-state depth of the lattice at an antinode on the axis |
| f_EOM, β | modulation frequency and modulation index of the electro-optic modulator |
| f_A | frequency shift of the backward beam by the acousto-optic modulator |
| R | power of the backward beam at the atoms relative to that of the forward beam |
| J_n | Bessel function of the first kind of order n |

## Reproduction

The code requires Python 3.12 and the packages listed in [`requirements.txt`](requirements.txt).

```bash
python3.12 -m venv .venv
```

```bash
.venv/bin/pip install -r requirements.txt
```

```bash
.venv/bin/python run_checks.py
```

[`run_checks.py`](run_checks.py) runs the tests of the shared code in [`core/`](core/) and the checks of every chapter, printing one line per check; `run_checks.py core` or `run_checks.py 01` restricts it to the shared code or to one chapter. The results of every chapter are stored in its `results/` folder, so the checks run in a few minutes. To recompute a chapter:

```bash
cd 01_three_level && ../.venv/bin/python run.py && ../.venv/bin/python plots.py && ../.venv/bin/python checks.py
```

| chapter | computation | processes | memory per process |
|---|---|---|---|
| 0 | under a second | 1 | 0.1 GB |
| 1 | about 40 minutes | 8 | below 0.6 GB |

The number of processes is set by the environment variable `RUN_WORKERS` (default 8). The linear algebra must run on one thread per process; `run.py` sets `OPENBLAS_NUM_THREADS`, `OMP_NUM_THREADS` and `VECLIB_MAXIMUM_THREADS` to 1.

## Layout

Each chapter folder contains

| file | content |
|---|---|
| `README.md` | the chapter: its result, its parameters, the model, the figures and the discussion |
| `APPENDIX.md` | the derivations |
| `VALIDATION.md` | the convergence and the independent checks of every number |
| `run.py` | the computations, which write `results/*.json` |
| `plots.py` | the figures in `images/`, and the generated tables and numbers of the pages |
| `checks.py` | one line PASS or FAIL per check |

The shared code is

| module | content |
|---|---|
| [`core/constants.py`](core/constants.py) | physical constants and atomic data, with their sources |
| [`core/structure.py`](core/structure.py) | the sublevels of 5S₁/₂ and 5P₁/₂: hyperfine, Zeeman and Stark terms diagonalized together, and their dipole matrix elements |
| [`core/trap.py`](core/trap.py) | the LP01 mode, the lattice depth, the axial frequency, the Lamb–Dicke parameter, and the Rabi frequency of a guided beam |
| [`core/parameters.py`](core/parameters.py) | the parameters of the apparatus and of the study, with the chapter in which each enters the model |
| [`core/dressed.py`](core/dressed.py) | the closed forms of EIT cooling in the dressed-state formalism, derived in chapter 0 |
| [`core/oscillator.py`](core/oscillator.py) | the axial oscillator and the exact recoil operator |
| [`core/lindblad.py`](core/lindblad.py) | a matrix-free solver of the master equation: stationary state, slow eigenvalues and time evolution |
| [`core/threelevel.py`](core/threelevel.py) | the three-level model of chapter 1 |
| [`core/optimize.py`](core/optimize.py) | the map, the refinement of the optimum, the tolerance scans and the validation, the same for every chapter |
| [`core/figures.py`](core/figures.py) | the level scheme, the map and the optimum figure of every chapter, with a record of the results each figure was drawn from |
| [`core/pages.py`](core/pages.py) | the generated tables and numbers of the chapter pages |
| [`core/chapter.py`](core/chapter.py) | the checks that every chapter runs on its results, pages and figures |
| [`core/level_scheme.py`](core/level_scheme.py) | the drawing of level schemes, which refuses a drawing that breaks a rule |
| [`core/style.py`](core/style.py) | the figure style, which refuses a figure that breaks a rule |

## Adding a chapter

A new chapter reuses the shared code, so that its computations, figures and pages cannot diverge from those of the other chapters.

1. **Model.** Extend a model in `core/` with the new physics. A model provides `build(settings, N)` (the generator of the master equation, a `core.lindblad.Lindblad`), `after(settings)`, `stationary(settings)` and `describe(settings)`; `core.threelevel.Model` is the example. Add every new apparatus parameter to `core/parameters.py`, with the chapter in which it enters.
2. **Computation.** `run.py` defines the model and calls `core.optimize.run_map`, `run_optimum` and `run_validation`, adding stages for what is specific to the chapter. Before a run longer than a few minutes, measure the memory of one process with a short pilot.
3. **Figures and pages.** `plots.py` draws the scheme, the map and the optimum through `core.figures`, and defines `page_content()`, which returns, for each page, the generated tables (between `<!-- begin NAME -->` and `<!-- end NAME -->`) and the quoted numbers (`<!--v:NAME-->…<!--/v-->`). The page of every chapter that optimizes the settings carries the blocks `parameters` and `optimum`.
4. **Checks.** `checks.py` adds the checks specific to the chapter and calls `core.chapter.standard`, which verifies the results, refuses a page whose generated parts differ from the results, and refuses a figure drawn from results that have changed since. [`core/test_chapters.py`](core/test_chapters.py) refuses a chapter folder that departs from this layout or bypasses the shared code.

## Author

Michelangelo Dondi, PhD candidate in experimental cold-atom physics at the University of Bologna (EU project CRYST³), working on transporting and cooling cold ⁸⁷Rb atoms in hollow-core fibers.

This repository was developed with the assistance of Claude Code for coding, documentation and workflow support. The modeling and the scientific decisions are my own.

michelangelo.dondi@unibo.it · [ORCID 0009-0006-9050-2881](https://orcid.org/0009-0006-9050-2881)

## License

MIT, see [`LICENSE`](LICENSE).
