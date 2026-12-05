# EIT cooling of ⁸⁷Rb on the D1 clock transition in a hollow-core fiber

This repository models electromagnetically induced transparency (EIT) cooling of the axial motion of ⁸⁷Rb atoms held in a 1064 nm optical lattice inside a hollow-core fiber. The cooling operates on the D1 line, on the Λ system formed by the clock states |F = 1, m_F = −1⟩ and |F = 2, m_F = +1⟩ of 5S₁/₂ and the state |F′ = 2, m_F′ = 0⟩ of 5P₁/₂. The figure of merit is the mean axial occupation ⟨n⟩ after 10 ms of cooling from a thermal state, together with its stationary value. Cold atoms loaded into a hollow-core fiber couple strongly to the light guided with them [1], and an optical lattice inside the fiber confines them in the Lamb–Dicke regime [2]; cooling their axial motion to the ground state of such a lattice is the subject of this study.

The study proceeds in chapters. Chapter 0 derives the theory of EIT cooling in the dressed-state formalism. Each subsequent chapter adds one refinement to the model, optimizes the settings again within the refined model, and reports how the optimal configuration and its ⟨n⟩ change. From chapter 1 on, every chapter page opens with its result and its optimum, followed by a table of the parameters that enter it; every number on a page is generated from the stored results and verified by the chapter's checks.

![⟨n⟩ after 10 ms through the chapters](images/headline.png)

*⟨n⟩ after 10 ms from the default start at the optimum of each chapter (circles), and at the optimum of the previous chapter evaluated in the refined model of the chapter (squares): the length of each gray line is the cost of a refinement before the settings are optimized again.*

## The experiment behind the simulation

![The loading of the atoms into the fiber and the path of the cooling light](images/setup.png)

*(a) The atoms are cooled in an optical molasses above the fiber tip and carried into the hollow core by the moving lattice; the shaded region is the 1/e² radius w(z) of the lattice beams, and the planes of the lattice, 532 nm apart, are drawn not to scale. (b) The path of the 795 nm light: the forward beam carries the carrier and the upper sideband of a fiber electro-optic modulator through the fiber; after a double pass through an acousto-optic modulator and a quarter-wave plate, the fraction R of its power returns through the fiber.*

The lattice is the standing wave of two counter-propagating 1064 nm beams of <!--v:power-->500<!--/v--> mW each, with a period of 532 nm. Each beam passes an acousto-optic modulator driven near <!--v:aom-->110<!--/v--> MHz, and a small difference Δf between the two drive frequencies moves the standing wave at the velocity λΔf/2: an optical conveyor belt. The atoms are cooled in an optical molasses to <!--v:T_mol-->4<!--/v--> µK at <!--v:height-->7<!--/v--> mm above the fiber tip, loaded into the lattice there, and carried into the fiber. Outside the fiber the lattice beams are Gaussian beams whose waist, at the fiber tip, is the 1/e² radius of the guided mode, w₀ = <!--v:w0-->19<!--/v--> µm. With the Rayleigh length z_R = πw₀²/λ = <!--v:zR-->1.07<!--/v--> mm, their radius at the molasses is <!--v:w_load-->126<!--/v--> µm, <!--v:compression-->6.6<!--/v--> times w₀, and the depth there is <!--v:depth_load-->12<!--/v--> µK. As the atoms enter the fiber, the axial trap frequency, proportional to U^{1/2} and so to 1/w, grows by that factor, and the radial one, proportional to U^{1/2}/w and so to 1/w², by its square. An adiabatic compression keeps T/ω constant along each direction, so that the atoms reach about <!--v:T_ax-->27<!--/v--> µK axially and <!--v:T_rad-->177<!--/v--> µK radially: the default start of every chapter, 200/30 µK (radial/axial), describes this cloud.

In the fiber the axial trap frequency is ω_z/2π = <!--v:omega_z-->301.2<!--/v--> kHz and the radial one ω_r/2π = <!--v:omega_r-->3.33<!--/v--> kHz. Axially, the Lamb–Dicke parameter of a 795 nm photon is η = <!--v:eta-->0.110<!--/v-->, and a cloud at 30 µK occupies ⟨n⟩ = <!--v:nbar_z-->1.7<!--/v--> on average; radially, a cloud at 200 µK occupies about <!--v:nbar_r-->1253<!--/v--> quanta of the much weaker confinement, far outside the Lamb–Dicke regime. The study therefore cools the axial motion. Radial cooling with the LP11 and LP21 modes of the fiber is under study in our group.

## Chapters

The chapters of Part I refine the model step by step, on the fiber axis; they are complete. The later parts branch from it: the chapters of each part start from the model that precedes the part, and the options of Part IV can be combined with each other. Their folders are added as each chapter is completed.

**Part I. EIT cooling on the fiber axis**

| chapter | folder | subject |
|---|---|---|
| 0 | [`00_theory`](00_theory/README.md) | The theory of EIT cooling: the dark and dressed states, the excitation spectrum, the cooling and heating rates and the limit of cooling, each checked against an exact diagonalization. |
| 1 | [`01_three_level`](01_three_level/README.md) | The three-level model: the validity of the closed-form cooling rates, and the optimum of four independent settings. |
| 2 | [`02_lattice_motion`](02_lattice_motion/README.md) | The axial motion in one site of the lattice in place of the harmonic oscillator: the sideband frequencies decrease by about the recoil energy of a lattice photon per quantum, so that the narrow resonance no longer addresses every level. |
| 3 | [`03_d1_manifold`](03_d1_manifold/README.md) | The sixteen sublevels of the D1 line driven by the control, the probe and two repumping tones set independently, without Zeeman and Stark shifts, with the dark resonance through \|2′,0⟩. |
| 4 | [`04_eom_aom`](04_eom_aom/README.md) | One laser, a fiber electro-optic modulator and a double-passed acousto-optic modulator: the four tones tied together, with the modulation frequency and index, the acousto-optic shift and the back-reflection (0 < R ≤ 0.5) as settings. |
| 5 | [`05_stark_zeeman`](05_stark_zeeman/README.md) | The Zeeman shifts at the field of 3.23 G at which the clock transition in the lattice is insensitive to the field to first order, and the Stark shifts of the lattice, diagonalized together with the hyperfine structure. |

**Part II. Dark states and the magnetic field**, from the model of chapter 5

* 6. The second dark resonance, through |2′,1⟩ on the same excited level F′ = 2, with the magnetic field as a setting, explored for both signs of the field.
* 7. The interference through the F′ = 1 sublevels |1′,0⟩ and |1′,1⟩, and its effect on the decay out of the clock pair and on the repumping.

**Part III. The cloud in three dimensions**, from the model of Part II

* 8. The atoms distributed in three dimensions at the temperatures of each start, frozen at their positions across the transverse profiles of the lattice and of the 795 nm light, so that the settings are optimized for the whole cloud rather than for an atom on the axis.
* 9. The radial motion through these profiles, treated semiclassically, with the internal and axial dynamics treated quantum mechanically.
* 10. Quantum trajectories in which each spontaneous emission carries the quantum jump, the axial recoil and the radial recoil together.

**Part IV. Options of the apparatus**, each added to the model of Part III, and combinable

* 11. The guided mode of the 795 nm light, beyond the assumption that the waist of the guided mode does not depend on the wavelength.
* 12. Two radio-frequency tones of slightly different frequency and free relative amplitude on the acousto-optic modulator, to mitigate the degradation of the cooling by the inhomogeneous intensity of the guided mode.
* 13. The lower first-order and the second-order sidebands of the electro-optic modulator.
* 14. A lattice of 1 W per beam instead of 500 mW: a deeper trap, a higher axial frequency and a smaller Lamb–Dicke parameter.
* 15. A lattice in the LP02 mode of the fiber, to increase the confinement.
* 16. The photons scattered from the lattice light.
* 17. A lattice wavelength between 820 and 900 nm, where multi-watt sources are available: a larger polarizability, at the cost of stronger scattering and larger differential light shifts.

**Part V. Imperfections**, from the best configuration of Part IV

* 18. The relative intensity noise of the cooling light and of the lattice light, which moves the narrow resonance and heats the axial motion parametrically.
* 19. Elliptical polarization of the cooling beams and of the lattice beams.
* 20. Unequal powers of the two lattice beams, which add a running-wave component and reduce the lattice contrast.
* 21. The imperfections together: the expected performance of the apparatus and the tolerances on each of its settings.

**Part VI. Comparisons**, in the same apparatus

* 22. The same scheme on the D2 line, with ⁸⁵Rb and with Cs.
* 23. EIT cooling on the stretched states, on the D1 and on the D2 line, with the roles of the control and the probe swapped.
* 24. Raman sideband cooling and degenerate Raman sideband cooling, with their sensitivity to magnetic-field noise.

## The optimum through the chapters

<!-- begin headline -->
| chapter | ⟨n⟩ after 10 ms, optimum of the previous chapter | ⟨n⟩ after 10 ms, optimum | P₀ after 10 ms | Δ/2π (MHz) | r |
|---|---|---|---|---|---|
| [1. The three-level model](01_three_level/README.md) | — | 1.04 × 10⁻⁴ | 0.9999 | 244.1 | 0.0136 |
| [2. The lattice site](02_lattice_motion/README.md) | 9.82 × 10⁻² | 8.25 × 10⁻⁴ | 0.9994 | 104.1 | 0.0447 |
| [3. The D1 manifold](03_d1_manifold/README.md) | 3.56 × 10⁻³ | 1.67 × 10⁻³ | 0.9987 | 80.8 | 0.0527 |
| [4. One laser, an electro-optic and an acousto-optic modulator](04_eom_aom/README.md) | 1.55 × 10⁻¹ | 3.26 × 10⁻² | 0.9778 | 28.5 | 0.1167 |
| [5. Zeeman and Stark shifts](05_stark_zeeman/README.md) | 2.65 × 10⁻² | 2.53 × 10⁻² | 0.9823 | 23.7 | 0.0948 |
<!-- end headline -->

*For an atom on the fiber axis up to chapter 7, each chapter reports ⟨n⟩ after 10 ms from the default start at the optimum of the previous chapter, evaluated in its own model, and at its own optimum, which shows the significance of each refinement and the move of the best configuration. P₀ is the population of the axial ground level after 10 ms at the optimum. Chapter 1 starts its search from a map of the detuning and the probe ratio.*

## Approximations and the three starts

The approximations of each chapter matter differently for the three starts, since a hotter cloud occupies higher levels of the site and spreads further from the axis. The table states where each approximation holds and what it means for each start.

<!-- begin approximations -->
| approximation | where it holds | colder, 100/15 µK | default, 200/30 µK | hotter, 400/60 µK |
|---|---|---|---|---|
| harmonic axial motion, 37 levels below the depth | chapter 1; the 46 bound states of the site from chapter 2 | ⟨n⟩ = 0.617, in the site 0.632 | ⟨n⟩ = 1.615, in the site 1.680 | ⟨n⟩ = 3.670, in the site 3.969 |
| Lamb–Dicke expansion, (2η)²(2⟨n⟩ + 1) ≪ 1 | the closed forms of chapter 0; the master equation from chapter 1 does not expand | 0.11 | 0.21 | 0.43 |
| only the bound levels: the start restricted to them, an atom recoiled above them lost | every chapter | highest bound level populated at 9 × 10⁻¹⁶ of the lowest; lost in 10 ms: 1.3 × 10⁻⁷ | highest bound level populated at 3 × 10⁻⁸ of the lowest; lost in 10 ms: 9.1 × 10⁻⁶ | highest bound level populated at 2 × 10⁻⁴ of the lowest; lost in 10 ms: 6.5 × 10⁻⁴ |
| atoms on the fiber axis, at the bottom of a site | chapters 1 to 7; distributed from chapter 8 | radial rms size 4.7 µm | radial rms size 6.6 µm | radial rms size 9.4 µm |
| radial motion not cooled | every chapter; radial cooling with the LP11 and LP21 modes is studied separately | about 626 radial quanta | about 1253 radial quanta | about 2506 radial quanta |

*Table. The approximations of the model and their weight for each start. The losses are those of the optimum of chapter 5.*
<!-- end approximations -->

*The harmonic levels near the depth of the site do not exist in the site itself: chapter 1 keeps them, and chapter 2 replaces them by the bound states of the site, which are fewer near the top. In every chapter the thermal start is restricted to the bound levels, an atom recoiled above them is counted as lost, and ⟨n⟩ is that of the atoms still trapped.*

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
* **Level schemes.** Each scheme has two halves. The left half holds the scheme (a), its legend and its table. The color of an arrow identifies the band of the electro-optic modulator from which its tone originates (carrier blue, +1 sideband green), the same before and after the acousto-optic modulator; solid arrows belong to the forward beam and dashed arrows to the backward beam. The width of an arrow is proportional to the logarithm of its Rabi frequency, log₁₀[(Ω/2π)/(10 kHz)], so that tones whose Rabi frequencies differ by decades remain visible, and the arrows are half transparent; the legend gives the widths of round values. The ground sublevels of a dark state are shaded in vermilion, and the excited sublevels through which it forms are drawn in vermilion. Each arrow carries a letter, and its row in the table, under the row of its tone, is labeled by that letter and the excited hyperfine level F′ that it addresses (a2 for arrow a on F′ = 2). The right half enlarges each hyperfine level (b to e), with the energies relative to the level without field and trap light, so that the Zeeman splitting, the Stark shift of the lattice light and the virtual levels of the tones, whose distances from the sublevels are the detunings, can be read on a scale of megahertz.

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

## How the optimum is found

Every chapter minimizes ⟨n⟩ after 10 ms for each start separately, by the master equation of its model; each evaluation of ⟨n⟩ is one propagation of the density matrix over 10 ms and takes seconds to a minute.

* **Chapter 1** maps ⟨n⟩ over the detuning and the probe ratio, with the placement optimized at each point, and refines the best point of the map in all four settings by the Nelder–Mead method ([`core/optimize.py`](core/optimize.py)).
* **From chapter 2 on**, a parallel pattern search ([`core/manifold.py`](core/manifold.py)) works in coordinates that each chapter defines in its appendix, such as log Δ, log r, the offset ε of the narrow resonance from the red sideband and the two-photon detuning. At each iteration it evaluates the 2n points x ± hᵢeᵢ, one step up and one step down along each of the n coordinates, in parallel processes. It moves to the best of them if that lowers log⟨n⟩ by more than 10⁻⁴, and otherwise halves every step, until each step is below its tolerance.
* **The starting points.** The search for the default start begins at the optimum of the previous chapter, expressed in the coordinates of the new model; this point also gives the comparison that each chapter reports. The searches for the colder and hotter starts begin at the default optimum with steps four times smaller.
* **Long valleys and several basins.** A search stops after 60 iterations. Where it reaches that limit along a slowly falling valley, it is continued from its last point (`run.py resume`), with steps that double while a move repeats; where ⟨n⟩ has a second basin that the first search does not reach, the search is repeated from a point in that basin and the better optimum is kept (`run.py restart`, chapter 4). Each stored optimum records its whole path, and the other optimum where there is one.
* **Determinism.** No step is random: the same code, settings and starting point give the same path on the same platform, and the checks of every chapter recompute ⟨n⟩ at the stored optimum within a relative 10⁻⁶.

The evaluations of one iteration are independent, so that an iteration takes as long as its slowest evaluation. The number of processes, `RUN_WORKERS`, is best set at or above the number of evaluations per iteration, 2n, and above the number of cores: on a processor with fast and slow cores, the processes then share the cores, and the fast cores complete more of the evaluations.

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
| 4, 5 | about six hours each | 6 to 12 | below 0.2 GB |

The number of processes is set by the environment variable `RUN_WORKERS` (default 8; see above for its choice). Each `run.py` lists its stages in its docstring and runs them, without arguments, in the order that produced the stored results; a stage can be run alone, as in `python run.py optimum:hotter`. The linear algebra must run on one thread per process; `run.py` sets `OPENBLAS_NUM_THREADS`, `OMP_NUM_THREADS` and `VECLIB_MAXIMUM_THREADS` to 1.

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
