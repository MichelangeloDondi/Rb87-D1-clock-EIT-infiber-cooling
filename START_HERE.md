# Start here

This guide shows how to read the study, run it and change it. It assumes familiarity with atomic physics and Python.

## Reading order

<img src="images/chapters.png" alt="The chapters, with a drawing of what each one adds and the mean axial occupation at its optimum" width="760">

*__README, Fig. 18. The chapters.__ What each one adds to the model, and ⟨n⟩ after 10 ms at its optimum from 200/30 µK.*

1. The [README](README.md) gives the designs, the apparatus and the results.
2. The [theory](theory/README.md) derives EIT sideband cooling step by step, from the two-level atom to the D1 line of ⁸⁷Rb. It is written as a course.
3. [Chapter 1](chapters/01_three_level/README.md) solves the same physics numerically. [Chapters 3](chapters/03_d1_manifold/README.md) and [4](chapters/04_eom_aom/README.md) bring in the real atom and the real optics.
4. [Design choices](docs/DESIGN.md) and [the modulators](docs/MODULATORS.md) explain why the apparatus is set up as it is.
5. The other chapters each add one effect. Chapters [2](chapters/02_lattice_motion/README.md) and [5](chapters/05_stark_zeeman/README.md) to [7](chapters/07_f1_interference/README.md) treat one atom on the axis, and chapters [8](chapters/08_cloud/README.md) to [10](chapters/10_trajectories/README.md) the cloud in the core.
6. Chapters [11](chapters/11_d2_line/README.md), [12](chapters/12_pump_laser/README.md) and [13](chapters/13_second_drive/README.md) compare the D1 and the D2 line and give the design to build now. [Chapter 14](chapters/14_polarization/README.md) asks how pure its light must be.
7. Chapters [15](chapters/15_raman_thermometry/README.md) and [35](chapters/35_repeated_pulses/README.md) measure the result with Raman pulses. Chapters [16](chapters/16_light_powers/README.md) to [30](chapters/30_thermometry_claims/README.md) change one condition of the apparatus each, and [chapter 31](chapters/31_rubidium85/README.md) the isotope.
8. Chapters [32](chapters/32_free_tones/README.md) to [34](chapters/34_cooling_channels/README.md) give every tone its own frequency and power. [Chapter 36](chapters/36_raman_cooling/README.md) cools with Raman pulses, and [chapter 37](chapters/37_best_scheme/README.md) compares both methods. [Chapter 38](chapters/38_changing_light/README.md) lets the light change during the cooling, and [chapter 39](chapters/39_circular_lattice/README.md) gives the lattice circular light.
9. [Chapter 40](chapters/40_uses/README.md) computes what the cooled cloud is worth for six uses. [Applications](docs/APPLICATIONS.md) and [implementations](docs/IMPLEMENTATIONS.md) set it beside published work.
10. [Chapter 41](chapters/41_sequences/README.md) puts every part into the order of a run, from the trap to the last count. Its tables can go to a control system. [Chapter 42](chapters/42_noise/README.md) gives the noise that each scheme bears and the techniques that reduce it. [Chapter 43](chapters/43_claims/README.md) leads from the counts to the claims.
11. The pages of [`docs/`](docs/README.md) hold the apparatus, the limitations and the thermometry. The [planned chapters](docs/planned/README.md) state the open questions.

## Chapter structure

Each chapter is one page, its `README.md`. It opens with the result. The level scheme of its optimum and the model follow, then the optimum with its tolerances, the Fano profile and the results of the chapter itself. Beside it, `APPENDIX.md` holds the derivations and `VALIDATION.md` shows how each number was checked.

<img src="chapters/07_f1_interference/images/fig1_scheme.png" alt="The level scheme of chapter 7 at its optimum" width="760">

*__Fig. 7.1. A level scheme, from chapter 7.__ Each tone is an arrow of its color, the same in every chapter, with a width proportional to its Rabi frequency. It is solid when the tone travels forward and dashed when it travels backward. The dark state of each Λ system is shaded in its color. The populations after 10 ms stand above the sublevels. The panels at the right enlarge each hyperfine level on a megahertz scale. The table gives the Rabi frequency and the detuning of every transition, those that are not drawn included.*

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
.venv/bin/python run_checks.py
```

Every chapter stores its results, so that its checks take from 1 s to about half an hour, and the whole suite from about 20 min to an hour. They recompute ⟨n⟩ at the stored optima and refuse a page or a figure that no longer shows the stored numbers. On Windows the interpreter is `.venv\Scripts\python`. The docstrings write a bare `python` for the same interpreter. [Reproduction](docs/REPRODUCTION.md) gives the time and the memory of a full recomputation of each chapter, about 108 hours in all.

## Parameter changes and regression tests

![The files of a chapter in the order in which they are used, and the chapters that read the results of others](images/workflow.png)

*__Fig. 1. The workflow.__ (a) The files of a chapter in the order in which they are used. (b) A dot stands where the run of a chapter reads the stored results of another one. An open circle marks a later chapter.*

A change goes where it belongs, never into the results or into generated text. The modeling choices are in [`config.py`](config.py), the physics and the methods in [`core/`](core/README.md) and the stages of a chapter in its `run.py`. After a change:

1. Run the unit tests concerned, for example `.venv/bin/python core/test_d1.py`.
2. Recompute the affected chapters in the order of their numbers, each with `run.py` and then `plots.py`. A change to a chapter leaves those out of date that read it, directly or through others (Fig. 1b). The theory reads chapters 6 and 7.
3. Run `run_checks.py`.

`run.py` without arguments overwrites the stored results of its chapter, which takes from 25 minutes to two days. Run [one stage at a time](docs/REPRODUCTION.md#running-one-stage) instead, after timing one evaluation and checking the memory. Git restores the tracked files of a chapter:

```bash
git checkout -- chapters/07_f1_interference/
```

A few settings are outside `config.py`. The bounds of the search coordinates are `PROBLEM.lower`, `PROBLEM.upper` and `PROBLEM.B_RANGE_G`, changed in a chapter's `run.py` as in [chapter 7](chapters/07_f1_interference/run.py). Chapters 8 to 10 hold some coordinates with `PROBLEM.frozen`. The cut of the cloud is `PROFILE_MIN` in [`core/cloud.py`](core/cloud.py). The smallest two-photon detuning between tones treated incoherently is `SECULAR_MIN_MHZ` in [`core/d1.py`](core/d1.py), 5 MHz.

To try one change, set `TRAP_POWER_W` in `config.py` to 0.6 W in place of 0.5 W and run the checks of chapter 1, which take about 10 s:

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

## Conventions

**Initial state.** Every atom starts in |F = 1, m_F = −1⟩, as after a complete optical pumping. Its axial levels follow a Boltzmann distribution over the bound levels. The default initial temperature is 200/30 µK (radial/axial). Chapters 1 to 7 also optimize for 100/15 and 400/60 µK.

**Trapped atoms.** ⟨n⟩ is the mean axial occupation after 10 ms of the atoms still bound in their site. A recoil above the bound levels removes an atom. Up to chapter 7 every atom sits on the fiber axis, where ω_z/2π ≈ <!--v:start_wz-->301<!--/v--> kHz. From chapter 8 the atoms fill the core.

**Comparison of chapters.** Each chapter reports ⟨n⟩ at the optimum of the previous chapter in the refined model, and at its own optimum.

**Heating.** The photons of the cooling light heat the motion. The model has no technical heating, and [the noise of the lattice](chapters/15_raman_thermometry/APPENDIX.md#a-lattice-noise-and-parametric-heating) gives the levels below which this holds.

**Atomic structure.** Every sublevel energy and dipole matrix element comes from the full diagonalization of the hyperfine, Zeeman and Stark terms ([`core/structure.py`](core/structure.py)). A chapter that omits a term sets its field to zero.

**Frame and signs.** Hamiltonians are written in the frame rotating with the control and the probe. Detunings are positive above resonance (blue). The field B_z is the signed component along the fiber axis z, and sublevels and polarizations are labeled about +z. The control is σ⁻ along +z and the probe σ⁺ along −z ([DESIGN.md](docs/DESIGN.md#laboratory-frame-and-notation)).

**Units and numbers.** The code uses rad/µs and µs. Pages and figures quote frequencies as ω/2π. Equations, figures and tables are numbered by chapter, with T for the theory and V for a validation.

<details>
<summary><b>Notation: the symbols that more than one chapter uses</b></summary>

| symbol | meaning |
|---|---|
| \|g₁⟩, \|g₂⟩, \|e⟩ | the clock states \|F = 1, m_F = −1⟩ and \|F = 2, m_F = +1⟩, and the excited state \|F′ = 2, m_F′ = 0⟩ |
| Γ | natural linewidth of 5P₁/₂, Γ/2π = <!--v:gamma_d1-->5.75<!--/v--> MHz |
| Ω_c, Ω_p, Ω | Rabi frequencies of the control (on \|g₂⟩ → \|e⟩) and of the probe (on \|g₁⟩ → \|e⟩), and Ω² = Ω_c² + Ω_p² |
| Ω_p/Ω_c | probe ratio |
| Δ | detuning of the control from \|g₂⟩ → \|e⟩, positive above resonance |
| D | detuning of a tone from a transition, positive above resonance: of the two-level atom in the theory, and from chapter 3 on of any transition outside the Λ system |
| s | saturation parameter 2Ω²/(Γ² + 4D²) of a transition of Rabi frequency Ω and detuning D, in the tables of the level schemes |
| δ | two-photon detuning: the detuning of the probe minus that of the control |
| Ω²/[4ω_z(Δ + ω_z)] | light-shift ratio, equal to 1 where the light shift δ₊ of the narrow dressed state equals ω_z. A ratio of 1 places the narrow resonance on the red sideband in the closed forms |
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
| G_Ω(E) | propagator of the excited state dressed by a control of Rabi frequency Ω, theory |
| S(δ), S₀ | excitation rate of an atom in \|g₁⟩ by a weak probe, and its peak S₀ = Ω_p²/Γ without the control |
| ν | offset of the probe frequency from its value at the optimum, in the Fano profile of each chapter |
| A₋, A₊, W | cooling and heating rates of the closed forms, and the relaxation rate W = A₋ − A₊ |
| b₁, b₂ | branching ratios of the decay of \|e⟩ into \|g₁⟩ and \|g₂⟩ in the three-level model |
| N_p, N_c | photon numbers of the probe and control modes in the dressed-atom picture, theory |
| u, ϑ, 𝒩(u) | projection u = cos ϑ of the direction of an emitted photon on the fiber axis, and its distribution |
| ζ | direction of propagation of a tone along the fiber axis, ±1 |
| U | ground-state depth of the lattice at an antinode on the axis |
| r, p(r) | distance from the fiber axis, and the LP01 intensity profile p(r) = J₀²(j₀₁r/a_c) relative to the axis, with a_c the radius at which it vanishes |
| a_c, w | radius of the LP01 profile, and its 1/e² intensity radius |
| k_t, E_r | wave number of the lattice light, and the recoil energy (ħk_t)²/2m of one lattice photon |
| m | mass of ⁸⁷Rb |
| f_EOM, β | modulation frequency and modulation index of the electro-optic modulator |
| f_A | frequency shift of the backward beam by the acousto-optic modulator |
| R | power of the backward beam at the atoms relative to that of the forward beam |
| J_n | Bessel function of the first kind of order n |

</details>

## Optimization method

Chapters 1 to 9 minimize ⟨n⟩ after 10 ms with the master equation of their model. Chapter 1 maps ⟨n⟩ over the detuning and the probe ratio and refines the best point with the Nelder–Mead method ([`core/optimize.py`](core/optimize.py)). From chapter 2 on a parallel compass search evaluates the 2d points x ± hᵢeᵢ around the current one in d coordinates ([`core/manifold.py`](core/manifold.py)),

```math
x \to x \pm h_i e_i \quad \text{with the lowest } \langle n\rangle, \qquad h \to h/2 \quad \text{if none lowers } \log\langle n\rangle \text{ by } 10^{-4}. \qquad (1)
```

It ends when every step is below its tolerance. The coordinates are the logarithms of Δ and of the probe ratio, ε, δ_eff and the settings that a chapter adds. Each search starts at the optimum of the previous chapter, which is also the comparison that the chapter reports. Where ⟨n⟩ has a second minimum, `run.py restart` searches from a point in it and keeps the better optimum.

Chapter 10 searches with quantum trajectories and moves only when a neighbor lowers ⟨n⟩ by more than 2.5 standard errors of the difference. Chapters 11 to 13 search the axis with a compass round whose parabolas give a joint step ([`core/search.py`](core/search.py)). In the moving cloud they rank the settings by ⟨n⟩ averaged between 7 and 10 ms. A repeated run agrees with the stored one within its standard errors, since rounding moves the times of some jumps ([Appendix 10D](chapters/10_trajectories/APPENDIX.md#d-statistics)).

## Repository layout

- [`chapters/`](chapters/README.md) holds one folder per chapter, with its three pages, its three scripts and the folders `results/` and `images/`.
- [`theory/`](theory/README.md) holds the derivations, one page per part.
- [`core/`](core/README.md) holds the shared physics, the numerical methods, the figures and the tests.
- [`tools/`](tools/README.md) holds the studies beside the chapters and the figures of the photographs.
- [`docs/`](docs/README.md) holds the pages on the apparatus, the design, the limits and the applications.

## Extension of the study

A new chapter starts from a copy of the closest existing one. Chapters 2 to 7 treat one atom on the axis, chapter 10 a cloud, and chapters 12 to 14 compare configurations in the moving cloud.

1. The physics goes into `core/`. A model is a *problem* class such as `core.d1.CombProblem`, `core.orbits.OrbitProblem` or `core.pumping.PumpProblem`. It maps the search coordinates to settings, and the settings to the tones that the atom sees. A new apparatus value goes into `config.py`, and its entry into `core/parameters.py`.
2. `run.py` lists the stages, those of [`core/manifold.py`](core/manifold.py) for one atom and those of [`core/trajectories.py`](core/trajectories.py) for a cloud.
3. `plots.py` draws the figures through [`core/figures.py`](core/figures.py) and writes the generated numbers through [`core/pages.py`](core/pages.py).
4. `checks.py` calls the checks of [`core/chapter.py`](core/chapter.py) and adds its own.

[`core/style.py`](core/style.py) and [`core/level_scheme.py`](core/level_scheme.py) hold the rules of the figures and [`core/prose.py`](core/prose.py) those of the prose. [`core/test_chapters.py`](core/test_chapters.py) checks the structure of every chapter folder. The chapters and the planned chapters are registered in the `PARTS` list of `core/pages.py`. After `git add` of a new folder, its `plots.py` rewrites the navigation, the README and the index.
