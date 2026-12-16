# Changelog

## 0.5.1

No result of chapters 0 to 10 changes.

| Change | Where |
|---|---|
| The section headings and the titles of the pages name their subjects | All pages |
| The README lists the sources of the residual heating at the optimum of chapter 7, with the lever and the cost of each | README |
| The apparatus page cites the optical conveyor belt and the transport of cold atoms into a hollow-core fiber. It cites the laser system at 780 nm and the mode of a hollow waveguide. It names the cameras of the photographs and states that no pixel of the photographs of the guided light is saturated | [Apparatus](docs/APPARATUS.md), [`tools/fiber_figures.py`](tools/fiber_figures.py) |
| The README cites the laser system at 780 nm and points to the validation pages. The planned chapter on two tones on the AOM cites EIT cooling with four-level schemes. Chapter 0 cites the source of its g-factors, and one author list of the planned comparisons is corrected. Chapter 0 and the planned comparisons cite the EIT cooling of a single neutral atom in a dipole trap | README, [chapter 0](00_theory/README.md), [planned chapters](planned/README.md) |
| The sources of the atomic data and the applications page cite the errata of two references | [Chapter 3](03_d1_manifold/APPENDIX.md), [Applications](docs/APPLICATIONS.md) |
| The README opens with the experiment and the prediction. It gives the design choices in a table with their physical basis, including the field tolerance at both optima | README |
| Chapter 0 states the conditions of the Autler–Townes doublet, of the expansion over the two poles and of the Fano profile of Fig. 0.5 | [Chapter 0](00_theory/README.md) |
| The fraction of atoms lost in 10 ms at the optimum of chapter 9 is computed as negative. Chapter 9 therefore sets no bound on the loss | [Limitations](docs/LIMITATIONS.md#cloud-selection-in-chapters-810), [chapter 9](09_radial_motion/README.md#cooling-dynamics) |
| The survival and the initial occupations bound how much the loss of hot atoms lowers ⟨n⟩. The ratio of the sidebands is stated with its conditions | [Measurements](docs/MEASUREMENT.md#selective-loss-and-the-axial-occupation), [chapter 10](10_trajectories/README.md) |
| The application page compares the prediction with measured Raman sideband cooling in a table | [Applications](docs/APPLICATIONS.md) |
| The design page adds EIT cooling of ⁸⁷Rb in optical tweezers on the D2 line and the polarizations it uses. It states the configurations that separate the probe and the control before the fiber, beside the back-reflection | [Design choices](DESIGN.md), README |
| The thermometry page states how its reading depends on the distribution over the internal states and on the Raman coupling across the core | [Sideband thermometry](docs/THERMOMETRY.md) |
| The planned chapter on two tones on the AOM compares their optimum with that of one tone in the same model. The planned chapter on optical pumping now comes before that on the decay channels. It pumps the atoms into the clock pair with a second radio-frequency tone on the EOM, first on the fiber axis and then in the cloud. The chapter on the other sidebands of the EOM adds the orders of that tone. The chapter on the Bragg grating now compares the configurations that separate the probe and the control before the fiber. Beside the grating they are the EOM at the first zero of J₀, a single-sideband modulator and an unbalanced Mach–Zehnder interferometer. The chapter also compares a filter cavity and a second laser injection locked to the +1 sideband. The chapter on elliptical polarization compares pure polarizations with an extinction ratio of 10 dB | Planned chapters |

## 0.5.0

No result of chapters 0 to 10 changes.

| Change | Where |
|---|---|
| A new page computes the Raman sideband spectrum of the cloud before and after the cooling, and the reading of ⟨n⟩ from its sidebands. It chooses the transition \|1,−1⟩ → \|2,−1⟩ with crossed linear beams from one 780 nm laser 500 GHz below the D2 line. It propagates the pulse, sums the scattering amplitudes and gives the atoms that a reading needs. It states the tolerances on the field and on the noise of the lattice | [Sideband thermometry](docs/THERMOMETRY.md) |
| The applications page sets the prediction beside the measured benchmark inside a hollow-core fiber. It gives the quantities that a lower ⟨n⟩ improves, the directions that the cooling serves and the path from this study to a node in the fiber | [Applications](docs/APPLICATIONS.md) |
| The design page compares the modulators and the microwave sources for each frequency of the scheme | [Design choices](DESIGN.md) |
| Figs. 2 and 14 resolve the optical spectra with their total power. The inset of Fig. 2b draws the depth of the lattice along the axis | README, [Modulators](docs/MODULATORS.md) |
| The README gives the result on its first screen. The pages state the bound R ≤ 0.5 of the back-reflection and the temperatures after the transport as estimates. They state that chapters 3 to 5 treat the second Λ system incoherently | README, chapters 4 and 9, [Known limitations](docs/LIMITATIONS.md) |
| The thermometry page sets the frequency of the modulator on the carrier at the readout field. It gives the atoms per point with a noisy count of the atoms. It counts the atoms read and the survival of the cooling in separate runs | [Sideband thermometry](docs/THERMOMETRY.md) |
| Fig. 3 draws the image of the atoms with one scale on both axes, about 11 µm per camera pixel. The README states the share of the cloud that the result counts, and folds the planned chapters below Fig. 10 | README, [`tools/lattice_image.py`](tools/lattice_image.py) |
| Chapter 0 separates the minimum of the amplitude from that of the excitation rate. Chapter 9 gives n_s near the cut of the cloud, where its table gave the edge of the radial grid. Chapter 10 states its differences as paired over the atoms trapped in both runs | Chapters 0, 9 and 10 |

## 0.4.0

No result changes. The pages are shortened and reorganized. The README opens with the status and the apparatus, and its other text moved to the pages that own each subject. START_HERE.md gives the measured run times of the checks and a guide for a new chapter. The generated text of the chapter pages gives its values in tables. docs/LIMITATIONS.md adds the effect of the anti-trapped excited state through the narrow dressed state.

## 0.3.2

The pages state that the electro-optic modulator also makes sidebands that the model omits, where they described the four tones of the scheme. The caption of the loading figure in START_HERE.md states that the transport into the fiber is under test. The checks that recompute the stored optimum are named. The measured radius of the guided light is compared with the second-moment radius of the model's mode (17.2 µm). The 1/e² radius of that mode is 19 µm. Wording corrections on the README, DESIGN.md and one planned chapter.

## 0.3.1

| Change | Where |
|---|---|
| Chapters 6 and 7 present two configurations of the field along the fiber. Searched within ±50 G, the search that begins at the clock field converges at +30 G. There the Zeeman shifts bring the probe and the control near the transitions out of the sublevels into which the atoms leak from the clock pair. | Chapters 6 and 7 |
| ⟨n⟩ after 10 ms at +30 G is 1.6 times that of the optimum near zero field. It rises by only 10 percent when the field there moves by 2 percent. A field of 1 G across the fiber changes it by less than 10 percent. | Chapters 6 and 7 |
| With the tones held, the optimum near zero field cools better below about 17 mG rms of field noise along the fiber. The choice between the two is one of engineering and is set out in the design choices. | Chapters 6 and 7, design choices |
| Chapter 0 is a full theory of EIT sideband cooling on the D1 line. It runs from the two-level atom to the two optima of the magnetic field and the four interfering paths of the two Λ systems. Its validation is in figures. | Chapter 0 |
| Chapter 0 explains the optimum at high field. A sweep of the field from 1 mG to 50 G at both optima of chapter 7 shows where the atoms that leave the clock pair go. It also shows how fast the probe returns them. The closed forms of these rates are given. | Chapter 0 |
| Every chapter shows as figures what its tables gave before. These are the optimum against the initial temperature, the light shifts and scattering of the clock states, the initial internal states and the numerical tests. Tables stay for the settings, the transitions and the parameters. | Every chapter |
| Every level scheme gives the Rabi frequency and the detuning of each transition drawn. | Every chapter |
| Chapter 7 adds the cost of the initial internal state. It adds the search with the acousto-optic frequency shift of the opposite sign carried to convergence. It also adds the fields across the fiber computed in the coherent model of a tilted field. | Chapter 7 |
| The pages give ⟨n⟩ at an optimum to two significant figures and the searched settings to the resolution of the searches. The population outside the axial ground level, 1 − P₀, and the probe ratio are given to the digits the searches resolve. | All pages |
| Chapter 10 states its numerical tests beside its statistical error. It separates the recoil and the work of the axial force in the radial energy. It tests its numerical parameters on a cloud of 120 012 trajectories of its own, each drawing its random numbers from one generator per purpose. The paired tests then bound the numerical error of the cloud at about 3 percent. | Chapter 10 |
| Chapters 6 and 7 refine the field and the two-photon detuning of their optima to 1 mG and 0.05 kHz. This lowers ⟨n⟩ by 0.5 and 0.2 percent. They give the averages over field noise at the optimum near 30 G, which stay within 1 percent of ⟨n⟩ up to 30 mG rms. | Chapters 6 and 7 |
| The README states what the study finds as design conclusions with their conditions. It lists the chapters in six parts, one table for each. Three parts are done, with the optimum of each chapter. Three parts are planned, and each of their chapters has a page with its question and its plan. Its figures are numbered, with titles. | README |
| The apparatus figures show the end face, the core and the guided light under my microscope. They show the profile of the guided light in a 50 cm test fiber at 96 to 97 percent transmission at 6.5 W. The profile is fitted with a Gaussian and with a flat-topped hexagon with logistic edges, closer to the second, in three dimensions and along six cuts. The same analysis at 10 W is beside it, where the flat top is narrower. | README |
| A filter removes the fringes of the imaging. It divides them out where they are measured and leaves the features of the scene. A photograph of the core of the test fiber from a second camera is added. | README, apparatus page |
| The optimum through the chapters, the apparatus and the guided mode, the approximations, the known limitations with their computed effects, the measurements that test the predictions, the applications and the reproduction have their own pages. | `docs/` |
| Chapter 8 presents its optimum at high field for the cloud across the core. The search that begins at the optimum at high field of chapter 7 converges at +35.9 G. There the probe and the control meet the transitions out of \|1,0⟩ and \|2,−1⟩ within a megahertz. ⟨n⟩ after 10 ms is 1.94 times that of the optimum near zero field. | Chapter 8 |
| The field sweep, the level scheme, the Fano profile and the light shifts at that optimum follow chapters 6 and 7. The design page states both results. | Chapter 8, design page |
| Every chapter is one page with its full text, its figures in the order of their numbers and its tables. Its appendix and its validation follow on two pages beside it. Its result is a paragraph under the introduction. The paragraph states what the refinement of the chapter changes by itself at the settings of the previous optimum and what re-optimizing then gives. | Every chapter |
| Chapters 6 and 7 analyze the optimum at high field, right after the field near zero, as fully as the optimum near zero field. They show why the field has two optima. They show the cooling and the populations of the sublevels into which the atoms leak against time at both. They give the level scheme at 30 G with the population of every sublevel. They give the tolerances to the powers, the two-photon detuning and the field. They give the Fano profile and the light shifts there. | Chapters 6 and 7 |
| The legends of the level schemes name the couplings of every tone to the other ground hyperfine level, 6 to 9 GHz from resonance, which the master equation includes. Chapters 3 and 7 compute what a model without them would miss. | Level schemes |
| The populations stand centered above their sublevels. The tables of transitions under the schemes are left to the schemes themselves. | Level schemes |
| The README opens with the aim of the study and the figure of the loading and of the optics. It gives the cooling reported so far inside a hollow-core fiber. It gives the alternatives for each element of the first scheme with their advantages and drawbacks. It gives an image of the atoms trapped in the lattice above the fiber tip. | README |
| Fig. 1 is the figure of EIT cooling of an atom in the fiber lattice. Fig. 2 draws the optics across its width. It shows the direction of every beam, the dichroic mirrors that bring in the 1064 nm lattice beams and the atoms in the sites of the lattice. It shows the beam deflected by the acousto-optic modulator by an angle θ onto a mirror perpendicular to it. It shows the lattice beams in red with an opacity proportional to their depth integrated along the line of sight, above the fiber tip and inside the core. It shows the molasses about 3 to 4 mm across and a zoom on the lattice at its true proportions. It shows the spectra of the two beams of the cooling light as an interferometer records them and the end face of the fiber at a larger scale. | README |
| The README opens with the applications of atoms in a hollow-core fiber, atom interferometry among them. | README |
| The README states that the first scheme cools the axial motion only. It names the radial and the improved axial schemes under study. It argues the robustness of EIT cooling to the initial temperature against Raman sideband cooling with the settings of chapter 7 at three temperatures. It describes the trade of atoms for a lower final occupation by lowering the depth, with the collision time of two atoms in one site (core/trap.py). | README |
| [The modulators](docs/MODULATORS.md) is a new page. It explains the electro-optic and the acousto-optic modulator from the start, with two figures. | [The modulators](docs/MODULATORS.md) |
| START_HERE opens with the three figures of the study and describes the chapter pages as they are. | START_HERE |
| The planned chapter on two or three tones on the acousto-optic modulator moves to the head of Part IV, the next to be computed. It has separations from a few kilohertz to a few megahertz and a check of each effect of the beats. The planned chapters it passes move one place down. | Planned chapters |
| The profiles of the guided light along six cuts and at 10 W are shown on the README. | README |
| The table under every level scheme lists the couplings of the tones to the other ground hyperfine level, with their Rabi frequencies and detunings. Its rows have no letter, since the scheme does not draw them. The names of its columns are centered and the Zeeman shifts are given to two decimals. | Level schemes |
| A paragraph under every scheme states what these couplings change and what a model without them would compute. It rests on chapters 3 to 7 computed with and without them. | Level schemes |
| The photographs of the fiber show the core of the test fiber under a second camera, noise-reduced and in false colors. They show the guided light in the camera's own colors beside the residuals of a Gaussian and of a hexagon with rounded corners. | README |

## 0.3.0

| Change | Where |
|---|---|
| Chapters 8, 9 and 10 cool one population of the thermal cloud. It is the radially bound atoms whose orbits stay inside the cut of the cloud, weighted by the axial levels that their sites bind. Each chapter optimizes the settings again. The atoms are frozen at thermal radial positions in chapter 8. They move on radial orbits under the force of their axial levels in chapter 9. They are followed as quantum trajectories with the transverse recoil of the photons in chapter 10. | Chapters 8 to 10 |
| As quantum trajectories, the cloud at 200/30 µK reaches ⟨n⟩ = (1.82 ± 0.03) × 10⁻² after 10 ms. This holds for the 51 percent of the thermal distribution in the core still trapped. The quasi-static description of the radial motion lies 61 percent above it. | Chapter 10 |
| A field tilted from the fiber axis is described by the full density matrix, in which the tones the model eliminates couple the Zeeman sublevels of each ground hyperfine level. The transverse-field and isotropic-noise results of chapters 6 and 7 are shown once computed in it. | Chapters 6 and 7 |
| The previous optimum of each chapter is evaluated at its laboratory tones. | Every chapter |
| Each chapter page gives its result, its settings and its figures. Red marks show what the chapter adds. It keeps its text and its tables in `details/`. The derivations and the validation are there too. | Every chapter |
| The atomic data are listed with their uncertainties and primary sources. | Atomic data |
| The results of chapters 8 to 10 of 0.2.2 are superseded. | Chapters 8 to 10 |

## 0.2.2

Followed as quantum trajectories along classical radial orbits, a thermal cloud at 200/30 µK reaches ⟨n⟩ = (1.45 ± 0.03) × 10⁻² after 10 ms. The quasi-static description of the radial motion overestimates it by 47 percent. The chapter 9 and 10 results of 0.2.0 and 0.2.1 depended on the arbitrary signs of the bound-state eigenvectors and are superseded.

## 0.2.1

The pages and the checks of 0.2.0, with no change of a stored optimum.

## 0.2.0

The thermal cloud across the fiber core for the default initial temperature, both frozen and with its radial motion.

## 0.1.0

One atom on the fiber axis, from the three-level model to the sixteen D1 sublevels. The sublevels come with the tones of one laser, the Zeeman and Stark shifts and the interference through F′ = 1. The result is ⟨n⟩ = 5.2 × 10⁻³ after 10 ms.
