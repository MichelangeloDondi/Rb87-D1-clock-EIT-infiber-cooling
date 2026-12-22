# Start here

This guide covers the cooling model, the numerical workflow and the checks required after a parameter change. It assumes familiarity with atomic physics and Python.

## Optical configuration and cooling dynamics

<img src="images/concept.png" alt="EIT cooling of one atom in a site of the fiber lattice" width="760">

*__README, Fig. 1. EIT cooling of ⁸⁷Rb atoms in the fiber lattice.__ The control and the probe counter-propagate along the fiber (a). Their dark state leaves the carrier dark and puts a narrow resonance on the red sideband of the axial motion (b), so that ⟨n⟩ falls in a few milliseconds (c). The [theory](theory/README.md) derives the excitation spectrum and cooling rates.*

<img src="images/setup.png" alt="The optics of the cooling light, the loading of the atoms into the fiber and the end face of the fiber" width="760">

*__README, Fig. 3. The path of the cooling light and the loading of the atoms.__ One laser makes all the tones of the cooling, at 780 nm for the D2 line or at 795 nm for the D1 line. A fiber electro-optic modulator and a double pass through an acousto-optic modulator shift its frequencies (a and c). The frequency shifts are [derived](docs/MODULATORS.md). The atoms are cooled in a molasses above the tip of a vertical hollow-core fiber. In the design a moving 1064 nm lattice carries them into the fiber (b), which guides the light and the atoms in its hollow core (d). The transport into the fiber is under test.*

<img src="images/headline.png" alt="The mean axial occupation after 10 ms through the chapters" width="760">

*__[Optima of the chapters](docs/CHAPTERS.md), Fig. 1. Axial occupation before and after reoptimization.__ Each pair compares the previous settings with the new optimum in the same model. Their separation measures the change in occupation due to reoptimization.*

## Chapter dependencies

| | page | what it holds |
|--:|:--|:--|
| 1 | [`README.md`](README.md) | the status, the three designs, the apparatus and the results, then the chapters in eight parts, done and planned |
| 2 | [Theory](theory/README.md) | EIT sideband cooling derived step by step, as a course on the subject. It starts from the two-level atom, the dark and dressed states and the Fano profile. It then treats the motional sidebands, the rates and the cooling limit. It ends with the D1 sublevels of ⁸⁷Rb, the two optima of the magnetic field and the four interfering paths through both excited hyperfine levels. |
| 3 | [Chapter 1](chapters/01_three_level/README.md) | the same physics solved numerically with the master equation, the pipeline that every later chapter uses |
| 4 | Chapters [3](chapters/03_d1_manifold/README.md) and [4](chapters/04_eom_aom/README.md) | the real atom (all sixteen D1 sublevels) and the real optics (one laser, an electro-optic and an acousto-optic modulator) |
| 5 | [`DESIGN.md`](docs/DESIGN.md) and [the modulators](docs/MODULATORS.md) | why the apparatus and the model are set up as they are, which alternatives the planned chapters compute, and how one laser gives the four tones |
| 6 | the other chapters, each adding one effect | for one atom on the axis, [2](chapters/02_lattice_motion/README.md) the lattice site, [5](chapters/05_stark_zeeman/README.md) the Zeeman and Stark shifts, [6](chapters/06_second_dark_state/README.md) the second dark resonance and [7](chapters/07_f1_interference/README.md) the paths through F′ = 1. For a cloud in the core, [8](chapters/08_cloud/README.md) the thermal cloud frozen across the core, [9](chapters/09_radial_motion/README.md) its radial orbits and [10](chapters/10_trajectories/README.md) the quantum trajectories along them |
| 7 | Chapters [11](chapters/11_d2_line/README.md), [12](chapters/12_pump_laser/README.md) and [13](chapters/13_second_drive/README.md) | the design to build now, on the D2 line with a second tone on the EOM (11 and 13). The long-term design, on the D1 line with a pump at 780 nm (12). Each is compared with the D1 line in the moving cloud |
| 8 | [the next chapter](docs/planned/14_decay_interference.md) and [`docs/planned/`](docs/planned/README.md) | the interference of the decay channels, and the other planned chapters, each with a page that states its question and its plan |
| 9 | the pages of [`docs/`](docs) | the optima of the chapters, the apparatus and the guided mode, the approximations, the limitations, the measurements that test the model, the applications and the reproduction |

Each chapter is one page, its `README.md`. It opens with the result and the table of its optimal settings. One section per topic follows, each with its figures and text. The next section lists the topics. Beside the page stand two others. `APPENDIX.md` holds the derivations and the model details, and `VALIDATION.md` shows how each number was checked. The theory has no number and no optimum. Its `README.md` gives an overview, and each of its seven parts has a page of its own. They build the subject one step at a time, from the two-level atom to the D1 line of ⁸⁷Rb. Its appendix holds the longer derivations.

## Chapter structure

A chapter page opens with what the chapter adds to the model, its result and the table of its optimal settings. Sections with their figures follow in the same order in chapters 3 to 7, drawn by the same code. Chapters 8 to 10 keep this order where their subject allows. They add sections of their own for the cloud, the radial motion and the trajectories. Chapters 11 to 13 compare the two lines and the ways to pump, and each follows its own question.

| | section | content |
|--:|:--|:--|
| 1 | **Model and parameters** | what the chapter adds, the level scheme of the optimum (Fig. N.1) and the parameters of the model |
| 2 | **Optimum, tolerances and initial temperatures** | the search, and the maps of ⟨n⟩ against the detuning Δ and the probe ratio Ω_p/Ω_c (Fig. N.2). The cooling at the optimum and at the optimum of the chapter before, with the tolerance to each setting (Fig. N.3). The cooling from each initial temperature (Fig. N.4). |
| 3 | **Fano profile** | the resonances of the dark state, the modulus and phase of each amplitude and of their sum, and the spectrum at the carrier and at both motional sidebands (Fig. N.5) |
| 4 | **The chapter's own results** | the magnetic field and the optimum at high field in chapters 6 and 7. The cooling at each distance from the axis in chapter 8, the radial motion in chapter 9 and single quantum trajectories in chapter 10 |
| 5 | **Light shifts and scattering** and **the optimum against the initial temperature** | the light shifts and the scattering of the clock states by each tone, and the optimum for each initial temperature |

<img src="chapters/07_f1_interference/images/fig1_scheme.png" alt="The level scheme of chapter 7 at its optimum" width="760">

*__Fig. 7.1. A level scheme, from chapter 7.__ Each tone is an arrow of its color, of width proportional to its Rabi frequency. The arrow is solid when the tone travels forward and dashed when it travels backward. The populations after 10 ms stand above the sublevels, and the panels at the right enlarge each hyperfine level on a megahertz scale. The table under the scheme gives the Rabi frequency and the detuning of every transition drawn, and of the couplings that are not drawn. The legend states the conventions, which the list of conventions below repeats.*

The appendix of each chapter (`APPENDIX.md`) holds its derivations and the specification of its model. Its validation (`VALIDATION.md`) shows how each number was checked: the convergence in every numerical parameter and the independent checks.

## Numerical reproduction

The commands are those of macOS and Linux. The checks also run on Windows and in a copy downloaded as a ZIP archive.

```bash
git clone https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling.git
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

The commands that run the code call the interpreter of the virtual environment, `.venv/bin/python`. On Windows `py -3.12 -m venv .venv` creates it, and its interpreter is `.venv\Scripts\python`. The docstrings of `run.py` and `config.py` write a bare `python`. It means the same interpreter once `source .venv/bin/activate` has run in the shell.

Every chapter stores its results, so its checks take from 1 s (the theory) to about half an hour (chapter 9) on the continuous integration of the repository. The whole suite takes from about 20 min to an hour. The checks of chapters 1 to 9 recompute ⟨n⟩ at the stored optimum. A full recomputation of every result takes about 108 hours, since the chapters run one after the other. One chapter takes from under a minute (the theory) to about two days (chapter 9), and the table in [Reproduction](docs/REPRODUCTION.md) lists the time of each. Before a long run, time one evaluation and check the memory. A run holds the number of processes times the memory per process.

**`run.py` without arguments overwrites the stored results.** It reruns the stages of its chapter in the order that produced them. In chapters 1 to 10 this takes from about 25 minutes to about two days. An interrupted run leaves some files of `results/` new and the others old. Run one stage at a time instead, as [Reproduction](docs/REPRODUCTION.md#running-one-stage) explains. Git restores the tracked files of a chapter folder, here those of chapter 7:

```bash
git checkout -- 07_f1_interference/
```

## Parameter changes and regression tests

1. Make the change where it belongs, never in the results or in generated text. The modeling settings are in [`config.py`](config.py), and its docstring says what to recompute after a change. A change of the code goes into `core/` or into a chapter's `run.py`.
2. Run the affected unit tests, for example `.venv/bin/python core/test_d1.py`.
3. Recompute the affected chapters in the order of their numbers, each with `run.py` and then `plots.py`.
4. Run `run_checks.py`. It refuses a page whose numbers differ from the results and a figure drawn from older results. It also refuses a chapter folder that bypasses the shared code.

A few settings of the model are outside `config.py`.

| setting | where | what it sets |
|:--|:--|:--|
| `PROBLEM.lower`, `PROBLEM.upper` and `PROBLEM.B_RANGE_G` | the problem classes in `core/`, changed in a chapter's `run.py` as in [`07_f1_interference/run.py`](chapters/07_f1_interference/run.py) | the bounds of the search coordinates. The field ranges over ±50 G in chapters 6 to 8 and over the default ±10 G of [`core/d1.py`](core/d1.py) in chapters 9 and 10 |
| `PROBLEM.frozen` and `PROBLEM.steps` | the `run.py` of chapters 8 to 10, for example [`10_trajectories/run.py`](chapters/10_trajectories/run.py) | the coordinates held at the optimum of the chapter before, and the first step of each coordinate. Chapter 10 holds the acousto-optic frequency shift and the back-reflection |
| `PROFILE_MIN` | [`core/cloud.py`](core/cloud.py) | the cut of the cloud of chapters 8 to 10, where the local depth of the lattice falls to 0.1 of its value on the axis |
| `SECULAR_MIN_MHZ` | [`core/d1.py`](core/d1.py) | the smallest two-photon detuning between tones treated incoherently, 5 MHz. Settings with a closer pair are outside the model, and the search rejects them |

**The chapters depend on each other.** Each chapter reads stored results of other chapters.

| reader | what it reads | where |
|:--|:--|:--|
| the search of chapters 2 to 10 | the stored optimum of the chapter before, which is its starting point and its comparison | `PREVIOUS` in each `run.py` |
| the figures and pages of chapters 2 to 10 | the same optimum | each `plots.py` |
| the figures of the theory | the optima of chapters 6 and 7 | `CH6` and `CH7` in [`theory/plots.py`](theory/plots.py) |
| the stage `evaluate` of chapter 10 | the optimum of chapter 8 | `CHAPTER8` in [`10_trajectories/run.py`](chapters/10_trajectories/run.py) |
| the clouds of chapter 11 | the optimum of chapter 10, for the D1 line near zero field | `candidates` in [`11_d2_line/run.py`](chapters/11_d2_line/run.py) |
| chapter 12 | the optimum of chapter 10 and the cloud of the D2 line of chapter 11 | `base` in [`12_pump_laser/run.py`](chapters/12_pump_laser/run.py) |
| chapter 13 | the map, the search and the final clouds of chapter 12 | `laser_settings` in [`13_second_drive/run.py`](chapters/13_second_drive/run.py) |
| the README, `DESIGN.md` and the pages in `docs/` | the results of chapters 7 to 10 in their text, and the optimum of every chapter in the README's table and figures | [`core/pages.py`](core/pages.py) |

The stage `evaluate` of chapters 9 and 10 writes `results/evaluation.json`. The repository does not store this file, so the stage runs before its result can be read.

A change to one of chapters 1 to 9 therefore leaves every later chapter out of date. The figure checks of the next chapter fail, because its figures record the optimum they were drawn from. Redrawing them clears this failure. The results of that chapter still belong to the old optimum. Only chapter 10 compares its stored results with the current optimum of the chapter before ([`core/chapter.py`](core/chapter.py)). After a change to chapter k, recompute chapters k to 13 in order. Redraw the theory with its `plots.py` when chapter 6 or 7 has changed.

**Try one change.** Set `TRAP_POWER_W` in `config.py` to 0.6 W instead of 0.5 W. Then run the checks of chapter 1, which take about 10 s:

```bash
.venv/bin/python run_checks.py 01
```

Two checks of the chapter fail, those of the generated numbers of its pages and of the recomputed optimum. The second gives the recomputed ⟨n⟩ after 10 ms and the stationary ⟨n⟩ against the stored ones:

```text
FAIL the optimum recomputes to the stored values: 1.121149e-04 and 9.931220e-05 against 1.042975e-04 and 8.416679e-05
```

The command ends with `1 of 1 files failed`, since it counts the files that failed and not the checks. A file that stops on an error prints the end of its traceback.

The stored optimum was computed in a lattice of 0.5 W per beam, so every chapter would have to be recomputed in order. Set it back to 0.5 W by hand, or with git:

```bash
git checkout -- config.py
```

## Physical model

| topic | in this study |
|:--|:--|
| the atom | ⁸⁷Rb on the D1 line, and on the D2 line in chapters 11 to 13, cooled on the Λ system \|1,−1⟩–\|2′,0⟩–\|2,+1⟩ of the clock pair used in trapped-atom clocks. The two-photon resonance of this pair is insensitive to the magnetic field to first order at <!--v:clock_field2-->3.23<!--/v--> G |
| the trap | one site of a 1064 nm lattice inside a hollow-core fiber, ω_z/2π ≈ <!--v:start_wz-->301<!--/v--> kHz along the axis |
| the figure of merit | the mean axial occupation ⟨n⟩ after 10 ms from the default initial temperature, and up to chapter 7 also from a colder and a hotter one |
| the method | each chapter adds one piece of physics, re-optimizes the settings, and reports how much the result moved |

## Conventions

**Initial temperatures.** The atoms start from a thermal state defined by a radial and an axial temperature. Chapters 1 to 7 optimize the settings for three initial temperatures. The default one is 200 µK radially and 30 µK axially, a colder one 100/15 µK and a hotter one 400/60 µK (radial/axial). Chapters 8, 9 and 10 optimize the settings for the default one. The [planned chapter on the initial temperature](docs/planned/17_initial_temperature.md) optimizes them over a grid of radial and axial temperatures. Each atom starts in \|F = 1, m_F = −1⟩, as after a complete optical pumping. Its axial levels follow a Boltzmann distribution over the bound levels at the axial temperature. From chapter 8 the atoms are thermal in the radial potential at the radial temperature. The cloud keeps the bound atoms whose orbits stay inside its cut ([cloud selection](docs/LIMITATIONS.md#cloud-selection-in-chapters-8-to-10)).

| convention | statement |
|:--|:--|
| **Refinements** | each chapter reports ⟨n⟩ at the optimum of the previous chapter in the refined model, and at its own optimum |
| **Trapped atoms** | ⟨n⟩ is the mean axial occupation of the atoms still bound in the site. A recoil above the bound levels removes the atom, and the fraction lost in 10 ms is reported with every optimum |
| **Heating** | the photons of the cooling light heat the axial motion. The model has no technical heating, such as that from intensity noise. [The noise of the lattice](docs/THERMOMETRY.md#lattice-noise-and-parametric-heating) gives the levels below which this holds |
| **Atom position** | up to chapter 7 every atom sits on the fiber axis at the bottom of a lattice site, whereas from chapter 8 the atoms are distributed in three dimensions |
| **Numbering** | equations, figures and tables are numbered by chapter, with T for the theory. Eq. (T.22) is equation 22 of the theory, and Fig. V1.2 is figure 2 of the validation of chapter 1 |
| **Units** | the code uses angular frequencies in rad/µs and times in µs. Pages and figures quote frequencies as ω/2π, in MHz or kHz |
| **Frame and signs** | Hamiltonians are written in the frame rotating with the control and the probe. Detunings are positive above resonance (blue), and the two-photon detuning δ is the probe detuning minus the control detuning |
| **Atomic structure** | all sublevel energies and dipole matrix elements come from the full diagonalization of the hyperfine, Zeeman and Stark terms ([`core/structure.py`](core/structure.py)). A chapter that omits a term sets its field to zero instead of approximating it |

**Direction and polarization.** The magnetic field is the signed component B_z along the fiber axis z, and sublevels and polarizations are labeled about +z ([DESIGN.md](docs/DESIGN.md#laboratory-frame-and-notation)). The beams propagate along z as nearly plane waves, so they drive only σ⁺ and σ⁻ transitions. A transverse field adds π components ([Sect. T.17 of the theory](theory/d1_line.md#t17-light-along-the-fiber-and-its-selection-rules), [a field across the fiber](docs/DESIGN.md#transverse-magnetic-field)). The control propagates along +z with σ⁻ polarization, the probe along −z with σ⁺. Reversing B_z is equivalent to exchanging the two polarizations ([DESIGN.md](docs/DESIGN.md#sign-of-the-field)).

**Level schemes.** Every level scheme follows these conventions.

| element | convention |
|:--|:--|
| panel (a) | the scheme and its legend, and from chapter 4 on the settings of the modulators above the scheme |
| panels (b) to (e) | each hyperfine level enlarged on a megahertz scale, read at the right. They show the Zeeman splitting, the lattice Stark shift and the detuning of every virtual level directly. They repeat the arrows that reach the virtual levels with the slope they have in (a) |
| colors | each tone has one color in every chapter: the control blue, the probe bluish green, the F = 1 repumper indigo, the F = 2 repumper olive and the pump of chapters 12 and 13 light blue |
| arrows | solid arrows are forward, dashed arrows backward. Arrow width is proportional to the Rabi frequency, and an arrow that drives both F′ = 1 and F′ = 2 has the quadrature sum of the two |
| letters | each arrow carries a letter at its virtual level and again under its ground sublevel. The letters of coinciding virtual levels stand side by side, the shared level dashed in the colors of its tones in turn |
| table | the table under the scheme, part of the figure, lists each arrow as its letter and excited hyperfine level (a2: arrow a on F′ = 2). It gives the Rabi frequency and the detuning of each arrow. The detuning has two parts. One is the detuning from the transition shifted by the field and the trap light. The other is that shift. |
| populations | from chapter 3 on, the populations of the sublevels after 10 ms at the optimum stand centered above each sublevel |
| far couplings | the couplings of each tone to the other ground hyperfine level lie several GHz from resonance. Each chapter gives their range at its optimum. The model includes them and the legend names them with that range |
| breaks | each break of the frequency axis is a visual cut labeled with the interval it removes |
| dark states | the ground sublevels and the arrows that form a dark state are shaded in the color of its Λ system, and its excited sublevels are drawn in it. The color is vermilion for the clock Λ system and purple for the second one from chapter 6 on. |

## Notation

Each symbol keeps one meaning in every chapter. The table lists the symbols that more than one chapter uses. The symbols of the theory alone are defined where they first appear in it. Among them are the Breit–Rabi variables, the coupling ratios of the four paths and the Fano asymmetry.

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

## Optimization method

Each chapter from 1 to 9 minimizes ⟨n⟩ after 10 ms separately for each initial temperature it reports, using the master equation of its model. Chapter 10 searches with quantum trajectories, whose ⟨n⟩ carries a statistical error. Its search moves only when a neighbor lowers ⟨n⟩ by more than 2.5 standard errors of the difference ([Search around the optimum of chapter 9](chapters/10_trajectories/README.md#search-around-the-optimum-of-chapter-9)). In chapters 1 to 9 one evaluation propagates the density matrix over 10 ms. It takes from seconds in chapter 2 to several minutes in chapters 7 to 9 ([Reproduction](docs/REPRODUCTION.md#recomputing-a-chapter)).

| | method |
|:--|:--|
| **chapter 1** | a map of ⟨n⟩ over the detuning and the probe ratio, with the light shift of the narrow dressed state optimized at each point. The best map point is then refined in all four settings with the Nelder–Mead method ([`core/optimize.py`](core/optimize.py)) |
| **from chapter 2 on** | a parallel compass search ([`core/manifold.py`](core/manifold.py)) in d coordinates defined in each chapter's appendix. Among them are log Δ, the logarithm of the probe ratio, the offset ε of the narrow resonance from the red sideband and the two-photon detuning. Each iteration evaluates the 2d points x ± hᵢeᵢ in parallel. It moves to the best one if it lowers log⟨n⟩ by more than 10⁻⁴, and otherwise halves all steps. The search ends when every step is below its tolerance. From chapter 5 on, a step doubles when a move repeats the previous one along the same coordinate and in the same direction. It grows up to eight times its first value |
| **chapters 11 to 13** | on the axis a compass round whose parabolas give a joint step ([`core/search.py`](core/search.py)), at each field. In the moving cloud rounds of trajectories, which rank the settings by ⟨n⟩ averaged between 7 and 10 ms |
| **starting points** | the default search starts at the optimum of the previous chapter, expressed in the new coordinates. This point is also the comparison each chapter reports. The colder and hotter searches start at the default optimum with steps four times smaller, and so does a chapter whose refinement is small. The stored search of chapter 9 began instead at an earlier optimum of its own, recorded with its results, which `run.py refine` repeats ([Appendix 9C](chapters/09_radial_motion/APPENDIX.md#c-search)) |
| **long valleys and second basins** | a search stops after 60 iterations. If it stopped while still moving, `run.py resume` continues it. Where ⟨n⟩ has a second basin, `run.py restart` searches again from a point in it and keeps the better optimum. Every stored optimum records its full path and the other optimum, if any |
| **determinism** | the searches of chapters 1 to 9 contain no random element: the same code, settings and starting point give the same path on the same platform. The trajectories of chapter 10 draw their random numbers from fixed seeds. A repeated run agrees with the stored one within its standard errors, since rounding moves the times of some jumps ([Appendix 10D](chapters/10_trajectories/APPENDIX.md#d-statistics)). The checks of chapters 1 to 9 recompute ⟨n⟩ at the stored optimum to a relative 10⁻⁶. Those of chapter 10 compare its trajectories with the master equation within three standard errors |

The 2d evaluations of an iteration are independent. With at least 2d processes an iteration lasts as long as its slowest evaluation ([the number of processes](docs/REPRODUCTION.md)).

## Repository layout

| file | content |
|---|---|
| `README.md` | the result and the settings. Then one section per topic with its figures: model, level scheme and parameters, the optimum and its search, the excitation spectrum at the optimum and the chapter's own results |
| `APPENDIX.md` | derivations and model specification |
| `VALIDATION.md` | convergence tests and independent checks of every number |
| `run.py` | computations, written to `results/*.json` |
| `plots.py` | figures in `images/`, and the generated tables and numbers of the pages |
| `checks.py` | one PASS or FAIL line per check |

The shared code:

| module | content |
|---|---|
| [`config.py`](config.py) | modeling choices: lattice, initial temperatures, cooling time, device limits |
| [`core/constants.py`](core/constants.py) | physical constants and atomic data, with sources |
| [`core/structure.py`](core/structure.py) | 5S₁/₂, 5P₁/₂ and 5P₃/₂ sublevels from the joint diagonalization of the hyperfine, Zeeman and Stark terms, and their dipole matrix elements |
| [`core/trap.py`](core/trap.py) | LP01 mode, lattice depth, axial frequency, Lamb–Dicke parameter, Rabi frequency of a guided beam |
| [`core/parameters.py`](core/parameters.py) | apparatus and study parameters, with the chapter in which each enters |
| [`core/dressed.py`](core/dressed.py) | closed-form EIT cooling results in the dressed-state picture (theory) |
| [`core/spectrum.py`](core/spectrum.py) | Fano profile of the dark state at an optimum, decomposed into dressed-state contributions |
| [`core/oscillator.py`](core/oscillator.py) | axial oscillator and exact recoil operator |
| [`core/lindblad.py`](core/lindblad.py) | matrix-free master-equation solver: stationary state, slow eigenvalues and time evolution, for full or block-diagonal density matrices |
| [`core/motion.py`](core/motion.py) | axial motion: harmonic oscillator (chapter 1) and lattice-site bound states (chapter 2 on) |
| [`core/threelevel.py`](core/threelevel.py) | three-level model of chapters 1 and 2 |
| [`core/d1.py`](core/d1.py) | D1-manifold model from chapter 3 on: sixteen sublevels driven by a set of tones, coherent Λ blocks, eliminated off-resonant couplings, and the settings of each chapter. From chapter 11 on it also holds the D2 line, and all 24 sublevels in one density matrix |
| [`core/optimize.py`](core/optimize.py) | map, refinement, tolerance scans and validation of chapter 1 |
| [`core/manifold.py`](core/manifold.py) | the same from chapter 2 on, with the parallel compass search |
| [`core/optics.py`](core/optics.py) | the four configurations of the cooling light on the fiber axis of [`docs/OPTICS.md`](docs/OPTICS.md), with and without the dark-state pump, in the model of chapter 7 |
| [`core/cloud.py`](core/cloud.py) | the frozen cloud of chapter 8: the sites across the core, their thermal weights and the model of each |
| [`core/orbits.py`](core/orbits.py) | the radial orbits of chapter 9 and the quasi-static description of an atom moving along one |
| [`core/trajectories.py`](core/trajectories.py) | the quantum trajectories of chapter 10 along the orbits, with the transverse recoil, and those of the D2 line with the whole tensor light shift |
| [`core/search.py`](core/search.py) | the search of chapter 11, a compass round whose parabolas also give a joint step, which needs tens of evaluations |
| [`core/ensemble.py`](core/ensemble.py) | the trajectories of chapter 10 at many settings, with fewer levels and radii, for the chapters that follow it |
| [`core/pumping.py`](core/pumping.py) | the pump of \|1,0⟩ in the moving cloud, from an additional laser or from a second tone on the EOM |
| [`core/published.py`](core/published.py) | a master equation written from scratch, which uses none of the other modules. It checks chapters 1 and 6 and reproduces two published results |
| [`core/keep.py`](core/keep.py) | slow tables kept between runs in the temporary folder of the computer |
| [`core/figures.py`](core/figures.py) | standard figures of every chapter, each with a record of the results it was drawn from |
| [`core/pages.py`](core/pages.py) | generated tables and numbers of the chapter pages, of the README and of the pages in `docs/` |
| [`core/chapter.py`](core/chapter.py) | checks shared by all chapters |
| [`core/checks.py`](core/checks.py) | the reporting of every test and check: one line PASS or FAIL per check, and an exit code of 1 if any failed |
| [`core/level_scheme.py`](core/level_scheme.py) | level-scheme drawing, which refuses a scheme that breaks one of its rules |
| [`core/style.py`](core/style.py) | figure style, which refuses a figure that breaks one of its rules |
| [`core/prose.py`](core/prose.py) | the limits of the prose of every page: the words and commas of a sentence, and the words between two figures, tables, displayed equations or code blocks. [`core/test_prose.py`](core/test_prose.py) applies them |
| [`core/slow_test_force.py`](core/slow_test_force.py) | the convergence of the radial force of chapters 9 and 10 in its numerical parameters. It takes several minutes, so `run_checks.py` skips it and it is run by hand |
| [`tools/fringe_filter.py`](tools/fringe_filter.py) | removal of periodic interference fringes from a camera image by a two-dimensional Fourier notch filter, with a self-test. The filter acts on the image divided by its envelope, at the points of the fringe lattice of the camera |
| [`tools/fiber_figures.py`](tools/fiber_figures.py) | the figures of the fiber photographs: the fiber face and the guided light under the microscope. It fits the profiles of the guided light with a Gaussian mode and a flat-topped hexagon with logistic edges. It draws the profile and both fits in three dimensions and has a self-test. |
| [`tools/lattice_image.py`](tools/lattice_image.py) | Fig. 4 of the README, the atoms in the lattice above the fiber tip. It reads the camera frame through the color bar of the supplied figure. It redraws a square of the frame centered on the column with one scale on both axes and has a self-test |
| [`tools/camera_palette.txt`](tools/camera_palette.txt) | the false colors in which the camera saved the photographs of the guided light, one RGB triple per count from 0 to 255, read by `tools/fiber_figures.py` |
| [`tools/thermometry.py`](tools/thermometry.py) | the sideband thermometry of [`docs/THERMOMETRY.md`](docs/THERMOMETRY.md): the Raman spectrum of the cloud of chapter 10 before and after the cooling, and the ratio of its sidebands, with a self-test |
| [`tools/optics.py`](tools/optics.py) | the searches, evaluations and figures of [`docs/OPTICS.md`](docs/OPTICS.md): the optima of the four configurations of the light, their heat per ground sublevel, their tolerances and their field windows, with a self-test |
| [`tools/worth.py`](tools/worth.py) | the settings of chapters 4 to 10 followed in the quantum trajectories, with the computing time of each search ([the worth of each model](docs/CHAPTERS.md#worth-of-each-model)) |
| [`tools/cloud_cases.py`](tools/cloud_cases.py) | the moving cloud for other mode radii, lattice powers, back-reflections and starts, without a pump and with the second tone ([limitations](docs/LIMITATIONS.md#the-mode-radius-the-lattice-and-the-start)) |
| [`tools/estimates.py`](tools/estimates.py) | the size of six effects that no chapter includes, and the field that a circular share of the lattice light mimics ([limitations](docs/LIMITATIONS.md#small-omitted-effects)) |

The slow test of the radial force runs with:

```bash
.venv/bin/python core/slow_test_force.py
```

## Extension of the study

A new chapter reuses the shared code. Its numbers, figures and pages then cannot drift from those of the other chapters. The quickest start is a copy of the closest existing chapter. For one atom on the axis it is one of chapters 2 to 7, and for a cloud in the core it is chapter 10.

1. **Physics in `core/`, never in the chapter folder.** A chapter's model is a *problem* class. It maps the search coordinates to settings, and the settings to the tones the atom sees. A new apparatus value goes into `config.py`, and its entry into `core/parameters.py` with the chapter in which it first enters.
2. **`run.py`** is a list of stages, plus any stage specific to the chapter. Time one evaluation and measure its memory before starting a long run ([the command](docs/REPRODUCTION.md#recomputing-a-chapter)).
3. **`plots.py`** draws the standard figures and builds the page content. On a page, each generated table and each generated number is enclosed in a pair of HTML comments that carry its name (see the source of any chapter page). Neither is edited by hand.
4. **`checks.py`** calls the checks of [`core/chapter.py`](core/chapter.py) and adds the checks specific to the chapter.

The three templates call these functions of the shared code.

| | one atom on the axis (chapters 2 to 7) | a cloud in the core (chapter 10) | a comparison in the moving cloud (chapters 12 and 13) |
|:--|:--|:--|:--|
| the model | a problem class such as `core.d1.CombProblem` | `core.orbits.OrbitProblem` | `core.pumping.PumpProblem`, or `core.ensemble.problem` without a pump |
| `run.py` | the stages of [`core/manifold.py`](core/manifold.py): `run_optimum` for each initial temperature, then `run_map`, `run_validation`, `run_transfer` and `run_previous` | the stages of [`core/trajectories.py`](core/trajectories.py): `run_optimum`, `run_map`, `run_validation`, `run_previous`, `run_fixed` and `run_evaluate` | stages of its own that call `core.ensemble.evaluate`, with every part saved in `units/` when it ends |
| `plots.py` | `core.figures.manifold_figures` and `core.pages.manifold_content` | `core.figures.trajectory_figures` and `core.pages.trajectories_content` | figures and tables of its own, passed to `core.pages.sync_all` |
| `checks.py` | `core.chapter.manifold` | `core.chapter.trajectories` | `core.chapter.refinement` |

**The parts of a page.** `PAGES` in each `plots.py` names the parts of its content as the pages `details/X.md` of a split layout. No folder `details/` exists. [`core.pages.fold`](core/pages.py) places every part in `README.md`, `APPENDIX.md` or `VALIDATION.md` and rewrites its links. The theory names its pages directly, since each of its parts stands on a page of its own (`PART_PAGES` in [`core/pages.py`](core/pages.py)).

**Tests and checks.** Every test and check prints one line per check that starts with PASS or FAIL, through `report` and `finish` of [`core/checks.py`](core/checks.py). It exits with 1 if any check failed. `run_checks.py` runs every `core/test_*.py`, the self-tests of `tools/` and the `checks.py` of the theory and of every chapter folder. It counts as failed a file that prints no such line. It refuses a chapter if a page or a figure no longer matches its results, or if the folder bypasses the shared code. [`core/test_chapters.py`](core/test_chapters.py) checks the structure of the theory and of every chapter folder.

| part | rule |
|:--|:--|
| files | the six files of the layout |
| figures | saved through `core/figures.py`, which also draws the level scheme, under the rules of [`core/style.py`](core/style.py) and [`core/level_scheme.py`](core/level_scheme.py) |
| pages | synchronized through `core/pages.py`, with the generated parameter and optimum tables. `README.md` shows every figure of `images/` in the order of their numbers, and `VALIDATION.md` the figures of the validation. Every relative link of the pages leads to a file |
| checks | `checks.py` calls `core/chapter.py` |
| number | the number of the folder `chapters/NN_name` on the first line of its three pages and in `CHAPTER` of its `plots.py`. The pages of the theory carry the word Theory in its place |

**Registering the chapter.** The `PARTS` list of [`core/pages.py`](core/pages.py) orders the chapters on the README. A done chapter is listed by its folder name, and a planned one by its title and the name of its page without number or extension, such as `two_aom_tones`. A part lists either folders only or planned chapters only, and `core/pages.py` refuses a part that mixes them. The planned chapters are numbered after the last folder that `PARTS` lists. A planned chapter is promoted in five steps.

1. List its folder in a part of its own just before its planned part, with the same title. Remove its entry from the planned part.
2. Delete its page in `docs/planned/`. The list of `docs/planned/README.md` follows `PARTS`. Point every link to that page at the new folder. `grep -rn NN_name.md` finds them.
3. Set the chapter number in the first line of its three pages and in `CHAPTER` of its `plots.py`. `PREVIOUS` in its `run.py` names the chapter it starts from.
4. Stage the folder with `git add`, since the page checks list the pages through `git ls-files`.
5. Run its `plots.py` and the `plots.py` of the chapter before, whose navigation gains a link to it. The `plots.py` of any chapter rewrites the generated parts of the README and of `DESIGN.md`. It also rewrites `INDEX.md`, this page and the pages of `docs/` and redraws the figures of `images/`. A run takes under a minute.
