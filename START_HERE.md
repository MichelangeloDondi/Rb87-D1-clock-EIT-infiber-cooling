# Start here

This page is for someone who takes over the project. It says what to read first, how to run the code and how to change it without breaking it. It assumes a background in atomic physics and Python, and no knowledge of this repository.

## The study in three figures

<img src="images/concept.png" alt="EIT cooling of one atom in a site of the fiber lattice" width="760">

*__README, Fig. 1. EIT cooling of an atom in the fiber lattice.__ The control and the probe counter-propagate along the fiber (a). Their dark state leaves the carrier dark and puts a narrow resonance on the red sideband of the axial motion (b), so that ⟨n⟩ falls in a few milliseconds (c). [Chapter 0](00_theory/README.md) derives all of it.*

<img src="images/setup.png" alt="The optics of the cooling light, the loading of the atoms into the fiber and the end face of the fiber" width="760">

*__README, Fig. 2. The path of the cooling light and the loading of the atoms.__ One 795 nm laser, a fiber electro-optic modulator and a double pass through an acousto-optic modulator give the four tones of the cooling (a and c). They are [explained from the start](docs/MODULATORS.md). The atoms are cooled in a molasses above the tip of a vertical hollow-core fiber. In the design a moving 1064 nm lattice carries them into the fiber (b), which guides the light and the atoms in its hollow core (d). The transport into the fiber is under test.*

<img src="images/headline.png" alt="The mean axial occupation after 10 ms through the chapters" width="760">

*__README, Fig. 10. What each refinement costs, and what optimizing again recovers.__ Each chapter adds one physical effect. It first evaluates the optimum of the chapter before it in the refined model, then searches its own optimum. The gap between the two is the cost of the effect, and the search shows how much of it the settings recover.*

## Reading order

| | page | what it holds |
|--:|:--|:--|
| 1 | [`README.md`](README.md) | the status, the apparatus and the results, then the chapters in six parts, done and planned |
| 2 | [Chapter 0](00_theory/README.md) | EIT sideband cooling derived step by step, as a course on the subject. It starts from the two-level atom, the dark and dressed states and the Fano profile. It then treats the motional sidebands, the rates and the cooling limit. It ends with the D1 sublevels of ⁸⁷Rb, the two optima of the magnetic field and the four interfering paths through both excited hyperfine levels. |
| 3 | [Chapter 1](01_three_level/README.md) | the same physics solved numerically with the master equation, the pipeline that every later chapter uses |
| 4 | Chapters [3](03_d1_manifold/README.md) and [4](04_eom_aom/README.md) | the real atom (all sixteen D1 sublevels) and the real optics (one laser, an electro-optic and an acousto-optic modulator) |
| 5 | [`DESIGN.md`](DESIGN.md) and [the modulators](docs/MODULATORS.md) | why the apparatus and the model are set up as they are, which alternatives are left for later chapters, and how one laser gives the four tones |
| 6 | the other chapters, each adding one effect | [2](02_lattice_motion/README.md) the lattice site, [5](05_stark_zeeman/README.md) the Zeeman and Stark shifts, [6](06_second_dark_state/README.md) the second dark resonance, [7](07_f1_interference/README.md) the paths through F′ = 1, [8](08_cloud/README.md) the thermal cloud frozen across the core, [9](09_radial_motion/README.md) its radial orbits and [10](10_trajectories/README.md) the quantum trajectories along them |
| 7 | [the next chapter](planned/11_two_aom_tones.md) and [`planned/`](planned/README.md) | two tones on the AOM, and the other planned chapters, each with a page that states its question and its plan |
| 8 | the pages of [`docs/`](docs) | the optimum through the chapters, the apparatus and the guided mode, the approximations, the known limitations, the measurements that would test the predictions, the applications and the reproduction |

Each chapter is one page, its `README.md`. It opens with the result and the table of its optimal settings. One section per topic follows, each with its figures and text. The next section lists the topics. Beside the page stand two others. `APPENDIX.md` holds the derivations and the model details, and `VALIDATION.md` shows how each number was checked. Chapter 0 is the theory and has no optimum. Its sections build the subject one step at a time, from the two-level atom to the D1 line of ⁸⁷Rb. Its appendix holds the longer derivations.

## Reading a chapter page

A chapter page opens with what the chapter adds to the model, its result and the table of its optimal settings. Sections with their figures follow in the same order in chapters 3 to 7, drawn by the same code. Chapters 8 to 10 keep this order where their subject allows. They add sections of their own for the cloud, the radial motion and the trajectories.

| | section | content |
|--:|:--|:--|
| 1 | **Model and parameters** | what the chapter adds, the level scheme of the optimum (Fig. N.1) and the parameters of the model |
| 2 | **Optimum, tolerances and initial temperatures** | the search, and the maps of ⟨n⟩ against the detuning Δ and the probe ratio Ω_p/Ω_c (Fig. N.2). The cooling at the optimum and at the optimum of the chapter before, with the tolerance to each setting (Fig. N.3). The cooling from each initial temperature (Fig. N.4). |
| 3 | **Fano profile** | the resonances of the dark state, the modulus and phase of their amplitudes and of their sum, and the spectrum at the carrier and at the two motional sidebands (Fig. N.5) |
| 4 | **The chapter's own results** | the magnetic field and the optimum at high field in chapters 6 and 7, the cooling at each distance from the axis in chapter 8, the radial motion in chapter 9 and single quantum trajectories in chapter 10 |
| 5 | **Light shifts and scattering** and **the optimum against the initial temperature** | the light shifts and the scattering of the clock states by each tone, and the optimum for each initial temperature |

<img src="07_f1_interference/images/fig1_scheme.png" alt="The level scheme of chapter 7 at its optimum" width="760">

*__Fig. 7.1. A level scheme, from chapter 7.__ Each tone is an arrow of its color, of width proportional to its Rabi frequency. The arrow is solid when the tone travels forward and dashed when it travels backward. The populations after 10 ms stand above the sublevels, and the panels at the right enlarge each hyperfine level on a megahertz scale. The table under the scheme gives the Rabi frequency and the detuning of every transition drawn, and of the couplings that are not drawn. The legend states the conventions, which the list of conventions below repeats.*

The appendix of each chapter (`APPENDIX.md`) holds its derivations and the specification of its model. Its validation (`VALIDATION.md`) shows how each number was checked: the convergence in every numerical parameter and the independent checks.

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

Every chapter stores its results, so its checks take 1 to 127 s on the continuous integration of the repository. The whole suite takes about 11 to 25 min. The checks of chapters 1 to 9 recompute ⟨n⟩ at the stored optimum. A full recomputation of every result takes much longer. One chapter takes from a few seconds (chapter 0) to about sixteen hours (chapter 8), and the table in [Reproduction](docs/REPRODUCTION.md) lists the time of each. Before a long run, time one evaluation and check the memory per process.

## Changing something safely

1. Make the change in `core/` or in a chapter's `run.py`, never by editing results or generated text.
2. Run the affected unit tests, for example `.venv/bin/python core/test_d1.py`.
3. Recompute the affected chapters (`run.py`, then `plots.py`).
4. Run `run_checks.py`. It refuses a page whose numbers differ from the results and a figure drawn from older results. It also refuses a chapter folder that bypasses the shared code.

## Getting oriented in the physics

| topic | in this study |
|:--|:--|
| the atom | ⁸⁷Rb on the D1 line, cooled on the Λ system \|1,−1⟩–\|2′,0⟩–\|2,+1⟩ of the clock pair of trapped-atom clocks, whose two-photon resonance is insensitive to the magnetic field to first order at 3.23 G |
| the trap | one site of a 1064 nm lattice inside a hollow-core fiber, ω_z/2π ≈ 301 kHz along the axis |
| the figure of merit | the mean axial occupation ⟨n⟩ after 10 ms from the default initial temperature, and up to chapter 7 also from a colder and a hotter one |
| the method | each chapter adds one piece of physics, re-optimizes the settings, and reports how much the result moved |

## Conventions

**Initial temperatures.** The atoms start from a thermal state defined by a radial and an axial temperature. Chapters 1 to 7 optimize the settings for three initial temperatures. The default one is 200 µK radially and 30 µK axially, a colder one 100/15 µK and a hotter one 400/60 µK (radial/axial). Chapters 8, 9 and 10 optimize the settings for the default one. Each atom starts in \|F = 1, m_F = −1⟩, as after a complete optical pumping. Its axial levels follow a Boltzmann distribution over the bound levels at the axial temperature. From chapter 8 its position follows a Maxwell–Boltzmann distribution at the radial temperature, of which the cloud keeps the bound atoms whose orbits stay inside its cut ([Known limitations](docs/LIMITATIONS.md)).

| convention | statement |
|:--|:--|
| **Refinements** | each chapter reports ⟨n⟩ at the optimum of the previous chapter in the refined model, and at its own optimum |
| **Trapped atoms** | ⟨n⟩ is the mean axial occupation of the atoms still bound in the site. A recoil above the bound levels removes the atom, and the fraction lost in 10 ms is reported with every optimum |
| **Heating** | the photons of the cooling light heat the axial motion. The model has no technical heating, such as that from intensity noise. [The noise of the lattice](docs/THERMOMETRY.md#noise-and-modulation-of-the-lattice) gives the levels below which this holds |
| **Atom position** | up to chapter 7 every atom sits on the fiber axis at the bottom of a lattice site, whereas from chapter 8 the atoms are distributed in three dimensions |
| **Numbering** | equations, figures and tables are numbered by chapter: Eq. (0.22) is equation 22 of chapter 0, Fig. V1.2 is figure 2 of the validation of chapter 1 |
| **Units** | the code uses angular frequencies in rad/µs and times in µs. Pages and figures quote frequencies as ω/2π, in MHz or kHz |
| **Frame and signs** | Hamiltonians are written in the frame rotating with the control and the probe. Detunings are positive above resonance (blue), and the two-photon detuning δ is the probe detuning minus the control detuning |
| **Atomic structure** | all sublevel energies and dipole matrix elements come from the full diagonalization of the hyperfine, Zeeman and Stark terms ([`core/structure.py`](core/structure.py)). A chapter that omits a term sets its field to zero instead of approximating it |

**Direction and polarization.** The magnetic field is the signed component B_z along the fiber axis z, and sublevels and polarizations are labeled about +z ([DESIGN.md](DESIGN.md#laboratory-frame-and-notation)). The beams propagate along z as nearly plane waves, so they drive only σ⁺ and σ⁻ transitions. A transverse field adds π components ([chapter 0, Sect. 0.17](00_theory/README.md#017-light-along-the-fiber-and-its-selection-rules), [a field across the fiber](DESIGN.md#a-field-across-the-fiber)). The control propagates along +z with σ⁻ polarization, the probe along −z with σ⁺. Reversing B_z is equivalent to exchanging the two polarizations ([DESIGN.md](DESIGN.md#sign-of-the-field)).

**Level schemes.** Every level scheme follows these conventions.

| element | convention |
|:--|:--|
| panel (a) | the scheme and its legend, and from chapter 4 on the settings of the modulators above the scheme |
| panels (b) to (e) | each hyperfine level enlarged on a megahertz scale, read at the right, so that the Zeeman splitting, the lattice Stark shift and the detuning of every virtual level can be read directly. They repeat the arrows that reach the virtual levels with the slope they have in (a) |
| colors | each tone has one color in every chapter: the control blue, the probe bluish green, the F = 1 repumper indigo and the F = 2 repumper olive |
| arrows | solid arrows are forward, dashed arrows backward. Arrow width is proportional to the Rabi frequency, and an arrow that drives both F′ = 1 and F′ = 2 has the quadrature sum of the two |
| letters | each arrow carries a letter at its virtual level and again under its ground sublevel, and the letters of coinciding virtual levels stand side by side, the shared level dashed in the colors of its tones in turn |
| table | the table under the scheme, part of the figure, lists each arrow as its letter and excited hyperfine level (a2: arrow a on F′ = 2). It gives the Rabi frequency and the detuning of each arrow. The detuning is split into that from the transition in the field and the trap light and the shifts of the transition. |
| populations | from chapter 3 on, the populations of the sublevels after 10 ms at the optimum stand centered above each sublevel |
| far couplings | the couplings of each tone to the other ground hyperfine level, 6 to 9 GHz from resonance, are in the model and named in the legend, not drawn |
| breaks | each break of the frequency axis is a visual cut labeled with the interval it removes |
| dark states | the ground sublevels and the arrows that form a dark state are shaded in the color of its Λ system, and its excited sublevels are drawn in it. The color is vermilion for the clock Λ system and purple for the second one from chapter 6 on. |

## Notation

Each symbol keeps one meaning in every chapter. The table lists the symbols that more than one chapter uses. The symbols of the theory alone are defined in chapter 0 where they first appear. Among them are the Breit–Rabi variables, the coupling ratios of the four paths and the Fano asymmetry.

| symbol | meaning |
|---|---|
| \|g₁⟩, \|g₂⟩, \|e⟩ | the clock states \|F = 1, m_F = −1⟩ and \|F = 2, m_F = +1⟩, and the excited state \|F′ = 2, m_F′ = 0⟩ |
| Γ | natural linewidth of 5P₁/₂, Γ/2π = 5.75 MHz |
| Ω_c, Ω_p, Ω | Rabi frequencies of the control (on \|g₂⟩ → \|e⟩) and of the probe (on \|g₁⟩ → \|e⟩), and Ω² = Ω_c² + Ω_p² |
| Ω_p/Ω_c | probe ratio |
| Δ | detuning of the control from \|g₂⟩ → \|e⟩, positive above resonance |
| D | detuning of a tone from a transition: of the two-level atom in chapter 0, of any transition other than those of the Λ system from chapter 3 on, positive above resonance |
| s | saturation parameter 2Ω²/(Γ² + 4D²) of a transition of Rabi frequency Ω and detuning D, in the tables of the level schemes |
| δ | two-photon detuning: the detuning of the probe minus that of the control |
| Ω²/[4ω_z(Δ + ω_z)] | light-shift ratio: the light shift of the narrow dressed state over ω_z. A ratio of 1 places the narrow resonance on the red sideband in the closed forms |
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
| S(δ), S₀ | excitation rate of an atom in \|g₁⟩ by a weak probe, and its peak S₀ = Ω_p²/Γ without the control |
| ν | offset of the probe frequency from its value at the optimum, in the Fano profile of each chapter |
| A₋, A₊, W | cooling and heating rates of the closed forms, and the relaxation rate W = A₋ − A₊ |
| b₁, b₂ | branching ratios of the decay of \|e⟩ into \|g₁⟩ and \|g₂⟩ in the three-level model |
| N_p, N_c | photon numbers of the probe and control modes in the dressed-atom picture, chapter 0 |
| u, ϑ, 𝒩(u) | projection u = cos ϑ of the direction of an emitted photon on the fiber axis, and its distribution |
| ζ | direction of propagation of a tone along the fiber axis, ±1 |
| U | ground-state depth of the lattice at an antinode on the axis |
| r, p(r) | distance from the fiber axis, and the LP01 intensity profile p(r) = J₀²(j₀₁r/a_c) relative to the axis |
| a_c, w | radius of the LP01 profile, and its 1/e² intensity radius |
| k_t, E_r | wave number of the lattice light, and the recoil energy (ħk_t)²/2m of one lattice photon |
| m | mass of ⁸⁷Rb |
| f_EOM, β | modulation frequency and modulation index of the electro-optic modulator |
| f_A | frequency shift of the backward beam by the acousto-optic modulator |
| R | power of the backward beam at the atoms relative to that of the forward beam |
| J_n | Bessel function of the first kind of order n |

## Optimization method

Each chapter from 1 to 9 minimizes ⟨n⟩ after 10 ms separately for each initial temperature it reports, using the master equation of its model. Chapter 10 searches with quantum trajectories, whose ⟨n⟩ carries a statistical error. Its search moves only on a difference larger than this error (Sect. 10.4 of chapter 10). One evaluation propagates the density matrix over 10 ms and takes from a few seconds to about a minute.

| | method |
|:--|:--|
| **chapter 1** | a map of ⟨n⟩ over the detuning and the probe ratio, with the light shift of the narrow dressed state optimized at each point. The best map point is then refined in all four settings with the Nelder–Mead method ([`core/optimize.py`](core/optimize.py)) |
| **from chapter 2 on** | a parallel compass search ([`core/manifold.py`](core/manifold.py)) in d coordinates defined in each chapter's appendix, such as log Δ, the logarithm of the probe ratio, the offset ε of the narrow resonance from the red sideband, and the two-photon detuning. Each iteration evaluates the 2d points x ± hᵢeᵢ in parallel, moves to the best one if it lowers log⟨n⟩ by more than 10⁻⁴, and otherwise halves all steps, until every step is below its tolerance. A step doubles while the search keeps moving along the same coordinate |
| **starting points** | the default search starts at the optimum of the previous chapter, expressed in the new coordinates. This point is also the comparison each chapter reports. The colder and hotter searches start at the default optimum with steps four times smaller, and so does a chapter whose refinement is small. The stored search of chapter 9 began instead at an earlier optimum of its own, recorded with its results, which `run.py refine` repeats ([Appendix 9C](09_radial_motion/APPENDIX.md#c-search)) |
| **long valleys and second basins** | a search stops after 60 iterations. If it stopped while still moving, `run.py resume` continues it. Where ⟨n⟩ has a second basin, `run.py restart` searches again from a point in it and keeps the better optimum. Every stored optimum records its full path and the other optimum, if any |
| **determinism** | the searches contain no random element, and the trajectories of chapter 10 use fixed seeds: the same code, settings and starting point give the same path on the same platform. The checks of chapters 1 to 9 recompute ⟨n⟩ at the stored optimum to a relative 10⁻⁶. Those of chapter 10 compare its trajectories with the master equation within three standard errors |

The 2d evaluations of an iteration are independent, so an iteration lasts as long as its slowest evaluation ([the number of processes](docs/REPRODUCTION.md)).

## Repository layout

| file | content |
|---|---|
| `README.md` | the result and the settings, then one section per topic with its figures: model, level scheme and parameters, the optimum and its search, the excitation spectrum at the optimum, and the chapter's own results |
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
| [`core/structure.py`](core/structure.py) | 5S₁/₂ and 5P₁/₂ sublevels from the joint diagonalization of the hyperfine, Zeeman and Stark terms, and their dipole matrix elements |
| [`core/trap.py`](core/trap.py) | LP01 mode, lattice depth, axial frequency, Lamb–Dicke parameter, Rabi frequency of a guided beam |
| [`core/parameters.py`](core/parameters.py) | apparatus and study parameters, with the chapter in which each enters |
| [`core/dressed.py`](core/dressed.py) | closed-form EIT cooling results in the dressed-state picture (chapter 0) |
| [`core/spectrum.py`](core/spectrum.py) | Fano profile of the dark state at an optimum, decomposed into dressed-state contributions |
| [`core/oscillator.py`](core/oscillator.py) | axial oscillator and exact recoil operator |
| [`core/lindblad.py`](core/lindblad.py) | matrix-free master-equation solver: stationary state, slow eigenvalues and time evolution, for full or block-diagonal density matrices |
| [`core/motion.py`](core/motion.py) | axial motion: harmonic oscillator (chapter 1) and lattice-site bound states (chapter 2 on) |
| [`core/threelevel.py`](core/threelevel.py) | three-level model of chapters 1 and 2 |
| [`core/d1.py`](core/d1.py) | D1-manifold model from chapter 3 on: sixteen sublevels driven by a set of tones, coherent Λ blocks, eliminated off-resonant couplings, and the settings of each chapter |
| [`core/optimize.py`](core/optimize.py) | map, refinement, tolerance scans and validation of chapter 1 |
| [`core/manifold.py`](core/manifold.py) | the same from chapter 2 on, with the parallel compass search |
| [`core/cloud.py`](core/cloud.py) | the frozen cloud of chapter 8: the sites across the core, their thermal weights and the model of each |
| [`core/orbits.py`](core/orbits.py) | the radial orbits of chapter 9 and the quasi-static description of an atom moving along one |
| [`core/trajectories.py`](core/trajectories.py) | the quantum trajectories of chapter 10 along the orbits, with the transverse recoil |
| [`core/figures.py`](core/figures.py) | standard figures of every chapter, each with a record of the results it was drawn from |
| [`core/pages.py`](core/pages.py) | generated tables and numbers of the chapter pages, of the README and of the pages in `docs/` |
| [`core/chapter.py`](core/chapter.py) | checks shared by all chapters |
| [`core/checks.py`](core/checks.py) | the reporting of every test and check: one line PASS or FAIL per check, and an exit code of 1 if any failed |
| [`core/level_scheme.py`](core/level_scheme.py) | level-scheme drawing, which refuses a scheme that breaks one of its rules |
| [`core/style.py`](core/style.py) | figure style, which refuses a figure that breaks one of its rules |
| [`tools/fringe_filter.py`](tools/fringe_filter.py) | removal of periodic interference fringes from a camera image by a two-dimensional Fourier notch filter, applied to the image divided by its envelope at the points of the fringe lattice of the camera, with a self-test |
| [`tools/fiber_figures.py`](tools/fiber_figures.py) | the figures of the fiber photographs: the fiber face and the guided light under the microscope. The profiles of the guided light against a Gaussian mode and a flat-topped hexagon with logistic edges, with a three-dimensional view of the profile and both fits. |

## Extending the study

A new chapter reuses the shared code. Its numbers, figures and pages then cannot drift from those of the other chapters. The quickest start is a copy of the closest existing chapter. For one atom on the axis it is one of chapters 2 to 7, and for a cloud in the core it is chapter 10.

1. **Physics in `core/`, never in the chapter folder.** A chapter's model is a *problem* class. It maps the search coordinates to settings, and the settings to the tones the atom sees. New apparatus parameters go into `core/parameters.py`, with the chapter in which they first enter.
2. **`run.py`** is a list of stages, plus any stage specific to the chapter. Time one evaluation and measure its memory before starting a long run.
3. **`plots.py`** draws the standard figures and builds the page content. On a page, each generated table and each generated number is enclosed in a pair of HTML comments that carry its name (see the source of any chapter page). Neither is edited by hand.
4. **`checks.py`** calls the checks of [`core/chapter.py`](core/chapter.py) and adds the checks specific to the chapter.

The two templates call these functions of the shared code.

| | one atom on the axis (chapters 2 to 7) | a cloud in the core (chapter 10) |
|:--|:--|:--|
| the model | a problem class such as `core.d1.CombProblem` | `core.orbits.OrbitProblem` |
| `run.py` | the stages of [`core/manifold.py`](core/manifold.py): `run_optimum` for each initial temperature, then `run_map`, `run_validation`, `run_transfer` and `run_previous` | the stages of [`core/trajectories.py`](core/trajectories.py): `run_optimum`, `run_map`, `run_validation`, `run_previous`, `run_fixed` and `run_evaluate` |
| `plots.py` | `core.figures.manifold_figures` and `core.pages.manifold_content` | `core.figures.trajectory_figures` and `core.pages.trajectories_content` |
| `checks.py` | `core.chapter.manifold` | `core.chapter.trajectories` |

**Tests and checks.** Every test and check prints one line per check that starts with PASS or FAIL, through `report` and `finish` of [`core/checks.py`](core/checks.py). It exits with 1 if any check failed. `run_checks.py` runs every `core/test_*.py`, the self-tests of `tools/` and the `checks.py` of every chapter folder. It counts as failed a file that prints no such line. It refuses a chapter if a page or a figure no longer matches its results, or if the folder bypasses the shared code. [`core/test_chapters.py`](core/test_chapters.py) checks the structure of every chapter folder.

| part | rule |
|:--|:--|
| files | the six files of the layout |
| figures | saved through `core/figures.py`, which also draws the level scheme, under the rules of [`core/style.py`](core/style.py) and [`core/level_scheme.py`](core/level_scheme.py) |
| pages | synchronized through `core/pages.py`, with the generated parameter and optimum tables. `README.md` shows every figure of `images/` in the order of their numbers, and `VALIDATION.md` the figures of the validation. Every relative link of the pages leads to a file |
| checks | `checks.py` calls `core/chapter.py` |

**Registering the chapter.** The `PARTS` list of [`core/pages.py`](core/pages.py) orders the chapters on the README. A done chapter is listed by its folder name, and a planned one by its title and the name of its page in `planned/`. A part lists either folders only or planned chapters only. The planned chapters are numbered after the last chapter folder. A new folder `NN_name` therefore counts as a chapter at once and renumbers them. Promote a planned chapter in one change: list its folder in `PARTS` in place of its title and page, and delete its page in `planned/`. The `plots.py` of any chapter (for instance `00_theory/plots.py`) rewrites the generated parts of the README and of `DESIGN.md`. It also rewrites `INDEX.md` and the pages of `docs/`.
