# EIT cooling of ⁸⁷Rb on the D1 clock transition in a hollow-core fiber

This repository models electromagnetically induced transparency (EIT) cooling of the axial motion of ⁸⁷Rb atoms held in a 1064 nm optical lattice inside a hollow-core fiber. The cooling operates on the D1 line, on the Λ system formed by the clock states |F = 1, m_F = −1⟩ and |F = 2, m_F = +1⟩ of 5S₁/₂ and the state |F′ = 2, m_F′ = 0⟩ of 5P₁/₂. The figure of merit is the mean axial occupation ⟨n⟩ after 10 ms of cooling from a thermal state, together with its stationary value. Cold atoms loaded into a hollow-core fiber couple strongly to the light guided with them [1], and an optical lattice inside the fiber confines them in the Lamb–Dicke regime [2]; cooling their axial motion to the ground state of such a lattice is the subject of this study.

The study proceeds in chapters. Chapter 0 derives the theory of EIT cooling in the dressed-state formalism. Each subsequent chapter adds one refinement to the model, optimizes the settings again within the refined model, and reports how the optimal configuration and its ⟨n⟩ change. From chapter 1 on, every chapter page opens with its result and its optimum, followed by a table of the parameters that enter it; every number on a page is generated from the stored results and verified by the chapter's checks.

## Chapters

Chapters 0 to 3 are complete; the folders of the later chapters are added as each is completed.

| chapter | folder | subject |
|---|---|---|
| 0 | [`00_theory`](00_theory/README.md) | The theory of EIT cooling: the dark and dressed states, the excitation spectrum, the cooling and heating rates and the limit of cooling, each checked against an exact diagonalization. |
| 1 | [`01_three_level`](01_three_level/README.md) | The three-level model: the validity of the closed-form cooling rates, and the optimum of four independent settings. |
| 2 | [`02_lattice_motion`](02_lattice_motion/README.md) | The axial motion in one site of the lattice in place of the harmonic oscillator: the sideband frequencies decrease by about the recoil energy of a lattice photon per quantum, so that the narrow resonance no longer addresses every level. |
| 3 | [`03_d1_manifold`](03_d1_manifold/README.md) | The sixteen sublevels of the D1 line driven by the control, the probe and two repumping tones set independently, without Zeeman and Stark shifts, with the dark resonance through \|2′,0⟩. |
| 4 | `04_eom_aom` | One laser, a fiber electro-optic modulator and a double-passed acousto-optic modulator: the four tones tied together, with the modulation frequency and index, the acousto-optic shift and the back-reflection (0 < R ≤ 0.5) as settings. |
| 5 | `05_stark_zeeman` | The Zeeman shifts at the field of 3.23 G at which the clock transition in the lattice is insensitive to the field to first order, and the Stark shifts of the lattice, diagonalized together with the hyperfine structure. |
| 6 | `06_second_dark_state` | The second dark resonance, through \|2′,1⟩ on the same excited level F′ = 2, with the magnetic field as an additional setting, explored for both signs of the field. |
| 7 | `07_f1_dark_states` | The interference through the F′ = 1 sublevels \|1′,0⟩ and \|1′,1⟩, which adds to that through \|2′,0⟩ and \|2′,1⟩, and its effect on the decay out of the clock pair and on its repumping. |
| 8 | `08_frozen_cloud` | The atoms distributed in three dimensions at the radial and axial temperatures of each start, frozen at their positions across the transverse profiles of the lattice and of the 795 nm light, so that the settings are optimized for the whole cloud rather than for an atom on the axis. |
| 9 | `09_semiclassical_monte_carlo` | Radial motion through these profiles, with the internal and axial dynamics treated quantum mechanically. |
| 10 | `10_quantum_monte_carlo` | Quantum trajectories in which each spontaneous emission carries the quantum jump, the axial recoil and the radial recoil together. |
| 11 | `11_cooling_beam_mode` | Going beyond the assumption of the wavelenght independence of the waists in the guided mode of the hollow core fiber. |
| 12 | `12_two_tone_aom` | Two radio-frequency tones of slightly different frequency and free relative amplitude on the acousto-optic modulator, to mitigate the degradation of the cooling due to the non homogeneous optical intensity on the guided mode. |
| 13 | `13_second_eom_sideband` | The lower first-order and the second-order sidebands of the electro-optic modulator. |
| 14 | `14_trap_power` | A lattice of 1 W per beam instead of 500 mW: a deeper trap, a higher axial frequency and a smaller Lamb–Dicke parameter. |
| 15 | `15_lp02_trap` | A lattice in the LP02 mode of the fiber, to increase confinement and . |
| 16 | `16_trap_scattering` | The photons scattered from the lattice light. |
| 17 | `17_trap_wavelength` | A lattice wavelength between 820 and 900 nm, where multi-watt sources are available: the larger polarizability lowers the power needed for a given depth, at the cost of stronger scattering and larger differential light shifts. |
| 18 | `18_intensity_noise` | The relative intensity noise of the cooling light and of the lattice light, which moves the narrow resonance and heats the axial motion parametrically. |
| 19 | `19_polarization` | Elliptical polarization of the cooling beams and of the lattice beams. |
| 20 | `20_trap_imbalance` | Unequal powers of the two lattice beams, which add a running-wave component and reduce the lattice contrast. |
| 21 | `21_error_budget` | The imperfections of chapters 18 to 20 together: the expected performance of the apparatus and the tolerances on each of its settings. |
| 22 | `22_comparison` | The final configuration against other ground-state cooling schemes: Raman sideband cooling, degenerate Raman sideband cooling, EIT cooling on the stretched states, with their sensitivity to magnetic-field noise, and configurations on the D2 line. |

## The optimum through the chapters

<!-- begin headline -->
| chapter | ⟨n⟩ after 10 ms, optimum of the previous chapter | ⟨n⟩ after 10 ms, optimum | P₀ after 10 ms | Δ/2π (MHz) | r |
|---|---|---|---|---|---|
| [1. The three-level model](01_three_level/README.md) | — | 1.04 × 10⁻⁴ | 0.9999 | 244.1 | 0.0136 |
| [2. The lattice site](02_lattice_motion/README.md) | 9.82 × 10⁻² | 8.25 × 10⁻⁴ | 0.9994 | 104.1 | 0.0447 |
| [3. The D1 manifold](03_d1_manifold/README.md) | 3.56 × 10⁻³ | 1.67 × 10⁻³ | 0.9987 | 80.8 | 0.0527 |
| [4. One laser, an electro-optic and an acousto-optic modulator](04_eom_aom/README.md) | 1.55 × 10⁻¹ | 9.31 × 10⁻² | 0.9283 | 92.8 | 0.0564 |
| [5. Zeeman and Stark shifts](05_stark_zeeman/README.md) | 9.52 × 10⁻² | 9.36 × 10⁻² | 0.9283 | 95.0 | 0.0584 |
<!-- end headline -->

*For an atom on the fiber axis up to chapter 7, each chapter reports ⟨n⟩ after 10 ms from the default start at the optimum of the previous chapter, evaluated in its own model, and at its own optimum, which shows the significance of each refinement and the move of the best configuration. P₀ is the population of the axial ground level after 10 ms at the optimum. Chapter 1 starts its search from a map of the detuning and the probe ratio.*

## Conventions

* **Starting temperatures.** Every chapter, from chapter 1 on, optimizes the settings for three clouds: the default one at 200 µK radially and 30 µK axially, a colder one at 100/15 µK and a hotter one at 400/60 µK (radial/axial). Each starts in \|F = 1, m_F = −1⟩ with thermal distributions in the trap: a Boltzmann distribution over the bound axial levels, which sets the cooling dynamics in every chapter, and, from chapter 8 on, a Maxwell–Boltzmann distribution of the positions in three dimensions.
* **Refinements.** Each chapter adds one refinement to the model and optimizes the settings again. It reports ⟨n⟩ at the optimum of the previous chapter evaluated in the refined model, and at the new optimum, so that the significance of the refinement and the move of the best configuration are both explicit.
* **Trapped atoms.** ⟨n⟩ is the mean axial occupation of the atoms that remain bound in the site. A recoil above the bound levels removes the atom from the site, and the fraction removed in 10 ms is reported with every optimum.
* **Heating.** Up to chapter 17 the axial motion is heated only by the photons of the cooling light; the technical heating by intensity noise of the lattice and of the cooling light enters in chapter 18.
* **Position of the atoms.** Up to chapter 7, every atom sits on the fiber axis at the bottom of a lattice site, and all atoms share the same cooling dynamics. From chapter 8 the atoms are distributed in three dimensions, and the light shifts and Rabi frequencies vary across the cloud.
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
| D | detuning of a tone from any other transition, positive above resonance, from chapter 3 on |
| δ | two-photon detuning: the detuning of the probe minus that of the control |
| p | placement Ω²/[4ω_z(Δ + ω_z)]; p = 1 places the narrow resonance on the red sideband in the closed forms |
| ε | offset of the narrow resonance from the red sideband of the harmonic oscillator, δ₊ = ω_z + δ + ε |
| δ_eff | two-photon detuning between the light-shifted clock states, from chapter 3 on |
| ω_z | axial trap frequency |
| z₀ | harmonic length (ħ/2mω_z)^{1/2} of the axial motion |
| k, ω_R | wave number of a 795 nm photon, and its recoil frequency ħk²/2m |
| η | Lamb–Dicke parameter kz₀ of one 795 nm photon along the fiber axis |
| a, a† | annihilation and creation operators of the axial motion |
| ⟨n⟩ | mean axial occupation |
| N | number of axial levels retained |
| δ₊, γ₊ | light shift and width of the narrow dressed state |
| G_Ω(E) | propagator of the excited state dressed by a control of Rabi frequency Ω, chapter 0 |
| S(δ), S₀ | excitation rate of an atom in \|g₁⟩ by a weak probe, and its value S₀ = Ω_p²/Γ on resonance without the control |
| A₋, A₊, W | cooling and heating rates of the closed forms, and the relaxation rate W = A₋ − A₊ |
| b₁, b₂ | branching ratios of the decay of \|e⟩ into \|g₁⟩ and \|g₂⟩ in the three-level model |
| N_p, N_c | photon numbers of the probe and control modes in the dressed-atom picture, chapter 0 |
| u, ϑ, 𝒩(u) | projection u = cos ϑ of the direction of an emitted photon on the fiber axis, and its distribution |
| U | ground-state depth of the lattice at an antinode on the axis |
| r_⊥, a_c, w | distance from the fiber axis, radius of the LP01 profile J₀²(j₀₁r_⊥/a_c), and its 1/e² intensity radius |
| k_t, E_r | wave number of the lattice light, and the recoil energy (ħk_t)²/2m of one lattice photon |
| m | mass of ⁸⁷Rb |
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

The choices of the study, from the lattice power and the starting temperatures to the limits of the modulators, are in [`config.py`](config.py); each may be changed by hand to explore another configuration, after which the chapters are recomputed. Physical constants and atomic data are in [`core/constants.py`](core/constants.py), each with its source, and are not to be edited.

[`run_checks.py`](run_checks.py) runs the tests of the shared code in [`core/`](core/) and the checks of every chapter, printing one line per check; `run_checks.py core` or `run_checks.py 01` restricts it to the shared code or to one chapter. The results of every chapter are stored in its `results/` folder, so the checks run in a few minutes. To recompute a chapter:

```bash
cd 01_three_level && ../.venv/bin/python run.py && ../.venv/bin/python plots.py && ../.venv/bin/python checks.py
```

| chapter | computation | processes | memory per process |
|---|---|---|---|
| 0 | a few seconds | 1 | 0.1 GB |
| 1 | about 80 minutes | 8 | below 0.6 GB |
| 2 | about 25 minutes | 8 | below 0.2 GB |
| 3 | about four hours | 6 | below 0.2 GB |

The number of processes is set by the environment variable `RUN_WORKERS` (default 8). The linear algebra must run on one thread per process; `run.py` sets `OPENBLAS_NUM_THREADS`, `OMP_NUM_THREADS` and `VECLIB_MAXIMUM_THREADS` to 1.

## Layout

Each chapter folder contains

| file | content |
|---|---|
| `README.md` | the chapter: its result, its parameters, the model, the figures and the discussion |
| `APPENDIX.md` | the derivations and the specification of the model (chapter 0 has none, since it is itself a derivation) |
| `VALIDATION.md` | the convergence and the independent checks of every number |
| `run.py` | the computations, which write `results/*.json` |
| `plots.py` | the figures in `images/`, and the generated tables and numbers of the pages |
| `checks.py` | one line PASS or FAIL per check |

The shared code is

| module | content |
|---|---|
| [`config.py`](config.py) | the choices of the study: the lattice, the starting temperatures, the cooling time and the limits of the devices |
| [`core/constants.py`](core/constants.py) | physical constants and atomic data, with their sources; nothing in it is a choice |
| [`core/structure.py`](core/structure.py) | the sublevels of 5S₁/₂ and 5P₁/₂: hyperfine, Zeeman and Stark terms diagonalized together, and their dipole matrix elements |
| [`core/trap.py`](core/trap.py) | the LP01 mode, the lattice depth, the axial frequency, the Lamb–Dicke parameter, and the Rabi frequency of a guided beam |
| [`core/parameters.py`](core/parameters.py) | the parameters of the apparatus and of the study, with the chapter in which each enters the model |
| [`core/dressed.py`](core/dressed.py) | the closed forms of EIT cooling in the dressed-state formalism, derived in chapter 0 |
| [`core/oscillator.py`](core/oscillator.py) | the axial oscillator and the exact recoil operator |
| [`core/lindblad.py`](core/lindblad.py) | a matrix-free solver of the master equation: stationary state, slow eigenvalues and time evolution, for a full density matrix or for one that stays block diagonal |
| [`core/motion.py`](core/motion.py) | the axial motion: the harmonic oscillator of chapter 1, and the bound states of the lattice site from chapter 2 on |
| [`core/threelevel.py`](core/threelevel.py) | the three-level model of chapters 1 and 2 |
| [`core/d1.py`](core/d1.py) | the D1 manifold from chapter 3 on: the sixteen sublevels driven by a set of tones, with the coherent block of the clock Λ system and the other couplings eliminated, and the settings of the tones in each chapter |
| [`core/optimize.py`](core/optimize.py) | the map, the refinement of the optimum, the tolerance scans and the validation of chapter 1, for each start |
| [`core/manifold.py`](core/manifold.py) | the same for every chapter from chapter 2 on, with a parallel pattern search over the settings |
| [`core/figures.py`](core/figures.py) | the level scheme, the map and the optimum figure of every chapter, with a record of the results each figure was drawn from |
| [`core/pages.py`](core/pages.py) | the generated tables and numbers of the chapter pages |
| [`core/chapter.py`](core/chapter.py) | the checks that every chapter runs on its results, pages and figures |
| [`core/level_scheme.py`](core/level_scheme.py) | the drawing of level schemes, which refuses a drawing that breaks a rule |
| [`core/style.py`](core/style.py) | the figure style, which refuses a figure that breaks a rule |

## Adding a chapter

A new chapter reuses the shared code, so that its computations, figures and pages cannot diverge from those of the other chapters.

1. **Model.** Extend a model in `core/` with the new physics. From chapter 2 on, a chapter defines a problem, in [`core/threelevel.py`](core/threelevel.py) or [`core/d1.py`](core/d1.py): its settings, the coordinates in which they are searched, the axial motion, and the tones they produce; `core.d1.CombProblem` is the example. Add every new apparatus parameter to `core/parameters.py`, with the chapter in which it enters.
2. **Computation.** `run.py` defines the problem and calls `core.manifold.run_optimum` for each start, `run_map`, `run_validation`, `run_transfer` and `run_previous`, the last of which evaluates the optimum of the previous chapter in the new model, adding stages for what is specific to the chapter. Before a run longer than a few minutes, measure the memory of one process with a short pilot.
3. **Figures and pages.** `plots.py` draws the four figures through `core.figures.manifold_figures`, and defines `page_content()` on `core.pages.chapter_content`, or on `core.pages.manifold_content` for a model of the D1 manifold, which returns, for each page, the generated tables (between `<!-- begin NAME -->` and `<!-- end NAME -->`) and the quoted numbers, each enclosed in a pair of HTML comments that name it (see the source of any chapter page). The page of every chapter that optimizes the settings carries the blocks `parameters` and `optimum`.
4. **Checks.** `checks.py` adds the checks specific to the chapter and calls `core.chapter.manifold`, which verifies the results, refuses a page whose generated parts differ from the results, and refuses a figure drawn from results that have changed since. [`core/test_chapters.py`](core/test_chapters.py) refuses a chapter folder that departs from this layout or bypasses the shared code.

## Author

Michelangelo Dondi, PhD candidate in experimental cold-atom physics at the University of Bologna (EU project CRYST³), working on transporting and cooling cold ⁸⁷Rb atoms in hollow-core fibers.

This repository was developed with the assistance of Claude Code for coding, documentation and workflow support. The modeling and the scientific decisions are my own.

michelangelo.dondi@unibo.it · [ORCID 0009-0006-9050-2881](https://orcid.org/0009-0006-9050-2881)

## References

1. M. Bajcsy, S. Hofferberth, V. Balic, T. Peyronel, M. Hafezi, A. S. Zibrov, V. Vuletić, and M. D. Lukin, Phys. Rev. Lett. **102**, 203902 (2009).
2. S. Okaba, T. Takano, F. Benabid, T. Bradley, L. Vincetti, Z. Maizelis, V. Yampol'skii, F. Nori, and H. Katori, Nat. Commun. **5**, 4096 (2014).

## License

MIT, see [`LICENSE`](LICENSE).
