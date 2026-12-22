# Changelog

## 1.0.0

The study of one apparatus on both lines, from the three-level atom to the moving cloud and its thermometry. No result of the chapters changes.

| Change | Where |
|---|---|
| The first page presents three designs. The one to build now cools on the D2 line with a second tone on the EOM. The D1 line is the model system. The long-term design cools on the D1 line, with 780 nm light for the pump and the thermometry | [README](README.md), [design choices](docs/DESIGN.md#transition) |
| Independent code returns the stationary states of chapters 1 and 6. It also reproduces the simulation with which EIT cooling was proposed and the cooling time of the first experiment | [Validation of chapter 1](chapters/01_three_level/VALIDATION.md#independent-code-and-published-results), [chapter 6](chapters/06_second_dark_state/VALIDATION.md#independent-code) |
| The clouds of chapters 11 and 13 are followed while the field errs and every tone is held. The second tone also meets a field across the fiber | [Chapter 11](chapters/11_d2_line/README.md#tolerance-to-the-field), [chapter 13](chapters/13_second_drive/README.md#tolerance-to-the-field) |
| The records of the final clouds resolve each ground sublevel and each axial level in the state of every trajectory. The readings of the thermometry and the ⟨n⟩ of each sublevel follow from them | [Sideband thermometry](docs/THERMOMETRY.md#thermometry-of-the-final-clouds) |
| The table of the transitions from \|1,0⟩ to F′ = 3 holds the whole tensor light shift | [Chapter 11](chapters/11_d2_line/README.md#emptying-of-10-at-high-field) |
| Fields up to 65 G are computed on the axis and in the clouds | [Validation of chapter 11](chapters/11_d2_line/VALIDATION.md#e-fields-beyond-50-g) |
| The main table counts the atoms that end trapped in the axial ground level. A circular share of the lattice light has an estimate as a field | [README](README.md#eight-configurations-of-one-apparatus), [limitations](docs/LIMITATIONS.md#main-assumptions) |
| The cloud with the pump is followed toward the settings that one atom on the axis asks for | [Validation of chapter 12](chapters/12_pump_laser/VALIDATION.md#c-the-search-with-the-pump) |
| The clouds with the second tone meet other mode radii, lattice powers and starts. All the final clouds meet a smaller back-reflection | [Limitations](docs/LIMITATIONS.md#the-mode-radius-the-lattice-and-the-start) |

## 0.9.2

The assumptions of the study are tested in the moving cloud. No result of the chapters changes.

| Change | Where |
|---|---|
| Chapter 10 tests its losses with every bound level of the lattice and without the cooling light | [Validation](chapters/10_trajectories/VALIDATION.md#losses-and-the-highest-levels) |
| The settings that each model finds are followed in the quantum trajectories, with the computing time of each search | [Chapters](docs/CHAPTERS.md#worth-of-each-model) |
| The mode radius, the lattice power, the temperatures and the internal state of the start change one at a time on both lines | [Limitations](docs/LIMITATIONS.md#the-mode-radius-the-lattice-and-the-start) |
| Six small effects have an estimate each, from tunneling to the tensor light shift of the ground level | [Limitations](docs/LIMITATIONS.md#small-omitted-effects) |

## 0.9.1

The Raman thermometry reads the final clouds of both lines. No result of the chapters changes.

| Change | Where |
|---|---|
| The thermometry page gives what the pulse of the design reads for each final cloud, and the optics and the timing of the measurement | [Sideband thermometry](docs/THERMOMETRY.md) |

## 0.9.0

Chapter 13 takes the pump from a second tone on the EOM. No result of the earlier chapters changes.

| Change | Where |
|---|---|
| Chapter 13 keeps every line of a modulator with two drives in the moving cloud. It compares no pump, a laser and the second tone on both lines | [Chapter 13](chapters/13_second_drive/README.md) |
| The README compares eight configurations of one apparatus in the moving cloud | [README](README.md#eight-configurations-of-one-apparatus) |

## 0.8.0

Chapter 12 empties |1,0⟩ with an additional laser in the moving cloud. No result of the earlier chapters changes.

| Change | Where |
|---|---|
| Chapter 12 follows a σ⁻ pump on F = 1 → F′ = 1 in the moving cloud on both lines, from a laser on either line. With it the cloud of the D1 line cools at every field from 0 to 10 G, and the D2 line reaches half of the ⟨n⟩ that it has without a pump | [Chapter 12](chapters/12_pump_laser/README.md) |
| The pump enters the trajectories as an additional laser, as a second tone on the EOM or as an ideal pump that follows the atoms | [`core/pumping.py`](core/pumping.py), [`core/cloud.py`](core/cloud.py) |

## 0.7.1

Chapter 11 compares the two lines in the moving cloud. No result of the earlier chapters changes.

| Change | Where |
|---|---|
| The settings are searched again for the moving cloud on both lines, near zero field and at high field. Quantum trajectories give ⟨n⟩ and the losses of the four clouds | [The moving cloud](chapters/11_d2_line/README.md#the-moving-cloud) |
| The trajectories of the D2 line hold the whole tensor light shift. Their excited amplitudes follow the ground ones, so that a step costs a tenth of the time | [Appendix 11](chapters/11_d2_line/APPENDIX.md#d-trajectories-with-the-whole-tensor-light-shift), [`core/trajectories.py`](core/trajectories.py) |
| The coherent model holds the tones on the other line of the doublet, which it left out | [`core/d1.py`](core/d1.py) |
| A table names the light that empties \|1,0⟩ at each optimum. At high field the F = 1 repumper of the D2 line meets a transition that only the field opens | [Emptying of \|1,0⟩](chapters/11_d2_line/README.md#emptying-of-10-at-high-field) |

## 0.7.0

A new chapter moves the cooling to the D2 line, for one atom on the fiber axis. No result of the earlier chapters changes.

| Change | Where |
|---|---|
| Chapter 11 compares the D2 line with the D1 line at every magnetic field between −50 and +50 G, with the other settings searched again at each field. It holds the full tensor light shift of 5P₃/₂. The chapter gives the optima of both lines with their modulators, the cost of leaving out single levels and the compensation of steps of the two modulator frequencies | [Chapter 11](chapters/11_d2_line/README.md) |
| The model, the level schemes and the cloud take the line as a setting. The excited level 5P₃/₂ is diagonalized with its hyperfine, Zeeman, scalar and tensor light shifts | [`core/d1.py`](core/d1.py), [`core/structure.py`](core/structure.py), [`core/level_scheme.py`](core/level_scheme.py), [`core/cloud.py`](core/cloud.py) |
| A rational approximation of the exponential gives ⟨n⟩ after 10 ms on the axis in a fraction of a second. A search with joint steps needs tens of evaluations. Both serve the searches, and the evolution of chapter 7 confirms their results | [`core/lindblad.py`](core/lindblad.py), [`core/search.py`](core/search.py), [`core/test_quick.py`](core/test_quick.py) |
| A value that is not finite can no longer win a search, and a fraction lost that is not finite is refused | [`core/manifold.py`](core/manifold.py), [`core/trajectories.py`](core/trajectories.py), [`core/orbits.py`](core/orbits.py) |
| Ensembles of trajectories take the line, the light and the internal state of the start as settings, and pairs of trajectories give the error of a difference | [`core/ensemble.py`](core/ensemble.py) |
| The checks run side by side on every core | [`run_checks.py`](run_checks.py) |
| Part IV holds the D2 line and the optical pumping of \|1,0⟩. Two tones on the AOM and the anti-trapped excited state move to a last part | [README](README.md#chapters), [planned chapters](docs/planned/README.md) |

## 0.6.1

Chapter 0 becomes the theory, with its own folder and numbering. It is divided into an overview and seven pages, and no result changes.

| Change | Where |
|---|---|
| The theory has one page per part, with an overview of its six steps. Every link to its sections leads to their new page | [Theory](theory/README.md), [Start here](START_HERE.md) |
| The navigation, the index and the structure test read the part pages of a chapter | [`core/pages.py`](core/pages.py), [`core/test_chapters.py`](core/test_chapters.py), [`theory/plots.py`](theory/plots.py) |
| Chapter 0 becomes the theory, in the folder `theory/` and without a number. Its sections, equations, figures and tables carry the letter T in place of the number. The README lists it before chapter 1, and `run_checks.py theory` runs its checks | [Theory](theory/README.md), [Chapters](README.md#chapters), [`core/pages.py`](core/pages.py), [`run_checks.py`](run_checks.py) |

## 0.6.0

A new page computes the optics of the cooling light for one atom on the fiber axis. No result of the chapters changes.

| Change | Where |
|---|---|
| A new page locates the residual heating of the present optics by ground sublevel. It searches four configurations of the light in the model of chapter 7. They are the present optics and a split of the laser before the fiber. Each is searched with and without a σ⁻ pump on F = 1 → F′ = 1 that leaves \|1,−1⟩ dark. It gives their tolerances, their cooling against the axial field and an estimate at an extinction ratio of 10 dB | [Optics on the fiber axis](docs/OPTICS.md) |
| The thermometry rebuilds the cloud after the cooling with the weights of the cloud that chapter 10 follows, the axial weight of each starting radius included. ⟨n⟩_R after 10 ms reads 1.63 × 10⁻², 7 percent below chapter 10, and 5.5 × 10³ atoms in \|1,−1⟩ per point give it to ±20 percent. The page states that on the axis these atoms are colder than the others | [Sideband thermometry](docs/THERMOMETRY.md), [README](README.md), [`tools/thermometry.py`](tools/thermometry.py) |
| The optics table gives the frequencies of the modulators to 1 kHz and the two-photon detuning δ_eff, the precision that the two-photon resonance needs | [Optics](docs/OPTICS.md#four-configurations-of-the-light), [`core/pages.py`](core/pages.py) |
| Fig. 20 reaches 80 G, in color. Without the pump the tones placed anew show a second minimum near 30 G, where the Zeeman energy of the excited level reaches the detuning. Fig. 20 and its text say that the pump follows its transition while the other tones are held. Fig. 18 marks its two pump transitions as within their natural width. The page states that the searches kept the field of chapter 7, that the near Raman pairs stay below the limit together and that the restart of the pumped present optics reports its move as a failure | [Optics](docs/OPTICS.md), [`tools/optics.py`](tools/optics.py) |
| The collection of the optics results refuses an evaluation made at other coordinates or for another search | [`tools/optics.py`](tools/optics.py) |
| The configurations, their searches and their figures are new shared code with tests | [`core/optics.py`](core/optics.py), [`tools/optics.py`](tools/optics.py), [Start here](START_HERE.md) |
| The level schemes draw a dark-state pump in sky blue | [`core/level_scheme.py`](core/level_scheme.py), [`core/style.py`](core/style.py) |
| The design page, the planned chapters on the pump and on separated tones, and the reproduction page link the new page | [Design choices](docs/DESIGN.md), [optical pumping](chapters/13_second_drive/README.md), [separated probe and control](docs/planned/24_separated_probe_control.md), [Reproduction](docs/REPRODUCTION.md) |
| The reproduction page and the scripts of chapters 4 and 5 give the measured times of their runs | [Reproduction](docs/REPRODUCTION.md), [`04_eom_aom/run.py`](chapters/04_eom_aom/run.py), [`05_stark_zeeman/run.py`](chapters/05_stark_zeeman/run.py) |
| Fig. 2a and the start page present the 795 nm optics of the cooling light as a design | [README](README.md#apparatus), [Start here](START_HERE.md), [The modulators](docs/MODULATORS.md#the-path-of-the-cooling-light) |
| Fig. 2a draws the two mirrors M1 and M2 that steer the beam into the fiber and the wave plates that make the forward beam σ⁻. It also draws the field along the fiber and the double pass in a cat's eye. Its quarter-wave plate stands in the collimated beam, and a block stops the undiffracted light. The figure is taller, and the table of the path names each element | [README](README.md#apparatus), [The modulators](docs/MODULATORS.md#the-path-of-the-cooling-light), [`core/figures.py`](core/figures.py) |
| Fig. 2c draws the summed spectrum as a black line over an assumed detector noise floor, labeled as a simulated record. Fig. 15b draws the quarter-wave plate of the cat's eye in the collimated beam | [README](README.md#apparatus), [The modulators](docs/MODULATORS.md#the-acousto-optic-modulator), [`core/figures.py`](core/figures.py) |
| New title: "A design for EIT cooling of ⁸⁷Rb to the axial ground state in a hollow-core fiber" | [README](README.md), [CITATION.cff](CITATION.cff) |
| The radial cooling that our group studies with the control beam in the LP11 and LP21 modes is named on the README, the apparatus page and the experimental steps. Its challenge is the low radial trap frequency | [README](README.md), [Apparatus](docs/APPARATUS.md#the-guided-mode), [Applications](docs/APPLICATIONS.md#experimental-steps) |
| The apparatus page gives the length of the fiber in the vacuum chamber and the difficulty of coupling into its hollow core. Its transmission at 1064 nm was above 50 percent at first and about 20 percent six months later. The design page states which losses enter R | [README](README.md#apparatus), [Apparatus](docs/APPARATUS.md#the-guided-mode), [Design choices](docs/DESIGN.md#a-vertical-fiber) |
| A planned chapter adds double EIT in a tripod and a quadrupod, with a third tone on \|1,+1⟩ and a fourth on \|2,−1⟩. The planned chapters from 31 on move up by one | [Double EIT](docs/planned/31_double_eit.md), [`core/pages.py`](core/pages.py) |
| The planned chapter on double EIT computes each scheme with the back-reflection optics and with the split optics. Only the split optics can send the fourth leg forward | [Double EIT](docs/planned/31_double_eit.md) |
| The planned chapter on the D2 line, ⁸⁵Rb and Cs becomes three chapters, one on each. The planned chapters on delta-kick cooling and on the comparisons move up by two | [The D2 line](chapters/11_d2_line/README.md), [⁸⁵Rb](docs/planned/33_rb85.md), [Cesium](docs/planned/34_cs.md), [`core/pages.py`](core/pages.py) |
| The comparisons state that a beam perpendicular to the field carries π light, and that EIT cooling of a trapped ion was set up to cool all three directions | [comparisons](docs/planned/36_comparisons.md) |
| The optics page cites the factor by which impure polarizations raised the EIT cooling limit of a trapped ion. The thermometry page adds microwave sideband spectroscopy in a state-dependent lattice | [Optics](docs/OPTICS.md#polarization-purity-at-10-db), [Sideband thermometry](docs/THERMOMETRY.md#alternative-measurements-of-axial-motion) |
| The README reads the sideband ratio from the sums over the sampled points, which give ⟨n⟩_R. It states that the atoms of a point are summed over repeated shots | [README](README.md), [Sideband thermometry](docs/THERMOMETRY.md) |
| Fig. 3 shows a square of the camera frame centered on the column of atoms, and its caption states the origin of its axes | [README](README.md#apparatus), [`tools/lattice_image.py`](tools/lattice_image.py), [Limitations](docs/LIMITATIONS.md#cloud-selection-in-chapters-8-to-10) |
| The acknowledgments thank the two supervisors of the PhD and name a first study of EIT cooling. The image of Fig. 3 is credited in its caption | [README](README.md#acknowledgments) |
| Fig. 1a draws the standing wave of the lattice in the core, the fiber wall and the fiber axis. ⁸⁷Rb atoms fill many sites, up to four in one, and one is marked at its distance r from the axis. Fig. 1c marks ⟨n⟩ after 10 ms, and its caption states that it is the full model at the optimum of Fig. 1b | [README](README.md), [Start here](START_HERE.md), [`core/figures.py`](core/figures.py) |
| Chapter 8 defines the distance r of an atom from the fiber axis. It freezes the radial motion, so that each atom keeps its r for the whole cooling | [chapter 8](chapters/08_cloud/README.md) |
| The pages state that R = 0.5 is an assumed bound and that the transmission of the test fiber is that of the coupled light. A flat-topped profile may hold higher modes. With impure polarization the pump raises ⟨n⟩ above its value without it, and the column of atoms stays optically thin | [README](README.md), [Design choices](docs/DESIGN.md), [Approximations](docs/APPROXIMATIONS.md) |
| The design page and the approximations let a site hold several atoms. With four in one site each atom collides once every 0.04 to 0.08 s, still rarely during the 10 ms of the cooling | [Design choices](docs/DESIGN.md#atom-number-and-final-occupation), [Approximations](docs/APPROXIMATIONS.md) |
| Fig. 1b draws the excitation spectrum of the clock Λ system on a logarithmic scale. It marks its values at the carrier and the two sidebands and their ratio. Its caption states the model and the lowest value with its cause. No text of the figure lies on a curve, which the figure check enforces | [README](README.md), [`core/figures.py`](core/figures.py), [`core/spectrum.py`](core/spectrum.py), [`core/style.py`](core/style.py) |
| The photographs of the guided light state the power set on the laser, 6.5 or 10 W. The power in the fiber was much lower, so that the camera did not saturate | [README](README.md#apparatus), [Apparatus](docs/APPARATUS.md#transverse-intensity-profile) |
| The author line, the entry on Twinfit and the Author section are rewritten | [README](README.md#author) |
| The main assumptions on the README add the back-reflection R = 0.5, with ⟨n⟩ on the axis of the split optics, which need none. Fig. 1c names one atom on the axis | [README](README.md#main-assumptions) |
| Chapters 6 and 7 take the field scale of the cooling from the width of the second Λ system, as chapter 0 does. The Fano profile at high field in chapters 6 to 8 refers to the panels of that at the optimum | [Chapter 6](chapters/06_second_dark_state/README.md), [Chapter 7](chapters/07_f1_interference/README.md#magnetic-field), [Chapter 8](chapters/08_cloud/README.md), [`core/pages.py`](core/pages.py) |
| The residual heating and the main assumptions on the README give the gains on the axis of the dark-state pump, of the split optics and of a polarization impurity of 10 dB. The README names the next measurements and the temperature of the molasses. Fig. 2 marks its drawn and computed panels | [README](README.md#residual-heating), [Optics](docs/OPTICS.md#residual-heating-by-ground-sublevel) |
| Sect. 0.1 gives each neutral-atom result of EIT cooling with the quantity its source reports. The comparisons cite the proposal for neutral atoms, dark-state sideband cooling in a lattice, the cooling of ⁸⁸Sr inside a fiber and EIT cooling near a nanofiber. Chapter 6 cites double-EIT cooling and chapter 10 the Monte Carlo wave-function method | [Sect. 0.1](theory/two_level_atom.md#t1-motivation), [comparisons](docs/planned/36_comparisons.md), [Design choices](docs/DESIGN.md#cooling-scheme), [chapter 6](chapters/06_second_dark_state/README.md), [chapter 10](chapters/10_trajectories/APPENDIX.md#references), [Sideband thermometry](docs/THERMOMETRY.md) |

## 0.5.4

No result changes. The first lines of the README state what the sideband ratio reads and what the count of the atoms adds.

| Change | Where |
|---|---|
| The first lines of the README give the occupation that the ratio of the sideband areas reads, below the mean since the areas favor the colder atoms near the axis. The atoms per point are stated for an ideal count, with the factor that a count noise of one atom per shot adds. A sentence points to the noise and the heating that would raise ⟨n⟩ | [README](README.md), [Sideband thermometry](docs/THERMOMETRY.md) |
| The standard error of the prediction is named as that of ⟨n⟩ | [README](README.md#predicted-axial-occupation-and-survival) |
| The sideband that the EOM adds above the control is named as the F = 1 repumper, which repumps nothing at the optimum | [README](README.md#residual-heating), [Design choices](docs/DESIGN.md#sign-of-the-acousto-optic-frequency-shift) |
| The comparison of chapter 1 with the closed forms is stated at a tenth of the real Lamb–Dicke parameter, as on its validation page | [README](README.md#reproduction-and-tests), [Validation of chapter 1](chapters/01_three_level/VALIDATION.md#closed-forms-versus-master-equation) |
| The times of the checks on the continuous integration are those of the current runs: from 1 s to about half an hour for a chapter, and from about 20 min to an hour for the whole suite | [Start here](START_HERE.md), [Reproduction](docs/REPRODUCTION.md) |
| The apparatus page states that the zoom of Fig. 2b stretches the heights 4 times, as the figure does | [Apparatus](docs/APPARATUS.md#optical-lattice-and-atom-loading) |

## 0.5.3

No result changes. The checks of a new chapter run at more points, on Windows too. The far couplings and the sideband ratio are stated exactly, and two planned chapters map the cooling against the back-reflection and the lattice power.

| Change | Where |
|---|---|
| A test checks that the number of a chapter folder, the first line of its three pages and `CHAPTER` in its `plots.py` agree | [Start here](START_HERE.md#extension-of-the-study) |
| The README's range of done chapters, the next part and the list of planned chapters are generated from `PARTS`. A planned chapter promoted to a folder leaves the list by itself | [README](README.md#chapters), [Planned chapters](docs/planned/README.md) |
| The axial trap frequency, the clock field and the natural linewidth quoted on the start page and the applications page are generated from the model. A change of `config.py` fails their check | [Start here](START_HERE.md), [Applications](docs/APPLICATIONS.md) |
| `plots.py` sets one BLAS thread before numpy loads, so a redrawn figure is identical to the byte | every `plots.py` |
| `run_checks.py` prints the end of the traceback of a file that stops on an error, and ends with the number of files that failed among those it ran | [Start here](START_HERE.md#parameter-changes-and-regression-tests) |
| `requirements.txt` pins the packages that the five imported ones require, as pip resolves them on macOS and on the Linux of the continuous integration. The continuous integration uses `actions/checkout` and `actions/setup-python` v7 | [Reproduction](docs/REPRODUCTION.md) |
| Reproduction names the slow test of the radial force, a shallow clone, an environment outside the clone and a command that times one evaluation and measures its memory. The validation pages of chapters 9 and 10 name the slow test | [Reproduction](docs/REPRODUCTION.md), [Validation of chapter 9](chapters/09_radial_motion/VALIDATION.md#reproduction), [Validation of chapter 10](chapters/10_trajectories/VALIDATION.md#reproduction) |
| The apparatus page states that the fits of the guided mode run again from the stored crops, and that cutting the crops needs files the repository does not store | [Apparatus](docs/APPARATUS.md#transverse-intensity-profile) |
| Start here states that the stage `evaluate` of chapters 9 and 10 writes a file the repository does not store, and that `PAGES` names the parts of a page | [Start here](START_HERE.md) |
| The couplings of the tones to the other ground hyperfine level are given with the range of their detunings at each optimum, rounded outward to 0.1 GHz. The range is 5.9 to 7.8 GHz in chapter 3, 5.9 to 8.6 GHz in chapter 5 and 5.9 to 8.7 GHz in chapters 4 and 6 to 10. At high field it is 6.0 to 8.7 GHz. The text gave 6 to 9 GHz in every chapter. The legends of the level schemes gave about 6.8 GHz, the ground splitting. Each now gives the range of its own table | the level schemes and the text of chapters 3 to 10, for example [Chapter 3](chapters/03_d1_manifold/README.md#level-scheme-and-transitions) |
| Fig. 1.1 is redrawn with the current table format, which gives the Zeeman shift of each transition to two decimals | [Chapter 1](chapters/01_three_level/README.md) |
| The ratio of the red to the blue sideband is R_sb, since R is the back-reflection | [Sideband thermometry](docs/THERMOMETRY.md) |
| The section of the start page on adding a chapter is titled "Extension of the study". Fig. 7 folds with Figs. 8 and 9 | [Start here](START_HERE.md#extension-of-the-study), [README](README.md#apparatus) |
| The title of the README and of the citation is "EIT cooling of ⁸⁷Rb to the axial ground state in a hollow-core fiber". The README was titled "Ground-state cooling of atoms in a hollow-core fiber", and the citation added "EIT cooling of ⁸⁷Rb on the D1 line" | [README](README.md), [CITATION.cff](CITATION.cff) |
| The first lines of the README state what Raman sideband spectroscopy reads after the cooling and how many atoms it needs. The atoms that the calculation follows move to the section of the prediction | [README](README.md#predicted-axial-occupation-and-survival) |
| The apparatus page lists the instruments with which the fiber in the vacuum chamber was aligned, a horizontal microscope of about 40× magnification and a powermeter behind a dichroic mirror. It states that the pump current of the fiber laser served to fine-tune the transmission of the test fiber | [Apparatus](docs/APPARATUS.md#the-guided-mode) |
| A planned chapter maps the cooling against the back-reflection R below its bound and without it. It takes the number 18, and the planned chapters after it move up by one. The planned chapter on a lattice of 1 W per beam becomes Lattice power, a scan of the power per beam from 250 mW to 2 W | [Back-reflection](docs/planned/18_back_reflection.md), [Lattice power](docs/planned/26_lattice_power.md) |
| The appendix of chapter 10 states that the seeds of its trajectories are fixed in the code. A repeated run agrees with the stored results within their standard errors, since rounding moves the times of some jumps | [Appendix of chapter 10](chapters/10_trajectories/APPENDIX.md#d-statistics), [Start here](START_HERE.md#optimization-method) |
| The checks run on Windows and in a copy downloaded as a ZIP archive. Every text file is read and written in UTF-8 with the line ends of the repository, and the pages are listed from the folder where git is absent. The continuous integration runs on Linux and on Windows | [Reproduction](docs/REPRODUCTION.md), [.gitattributes](.gitattributes), [core/test_docs.py](core/test_docs.py) |
| The related work describes each repository by what it does and by my part in it. The table of the design choices folds | [README](README.md#related-work) |

## 0.5.2

The results of chapters 9 and 10 change, and with them the thermometry page. Chapters 3 to 8 add the populations of the ground sublevels against time. A planned chapter varies the initial temperature of the cloud. Each number that changes is given with its old and its new value.

| Change | Where |
|---|---|
| Chapter 9 marches the relaxation curve of each atom at rest in spans, each with a Krylov space of its own. The fraction lost is the integral of the flux out of the kept levels. At the optimum ⟨n⟩ after 10 ms changes from 2.92 × 10⁻² to 2.93 × 10⁻². The fraction lost in 10 ms changes from −2.0 × 10⁻⁵ to 2.9 × 10⁻⁴ | [Chapter 9](chapters/09_radial_motion/README.md#cooling-dynamics), [Appendix A](chapters/09_radial_motion/APPENDIX.md#a-the-quasi-static-equation), [Limitations](docs/LIMITATIONS.md#cloud-selection-in-chapters-8-to-10) |
| In each span of chapter 9 six fewer Krylov vectors change the populations by at most 1.0 × 10⁻⁵ of the trace. The single Krylov space of a curve changed them by up to 4.3 × 10⁻³ from 50 µs on | [Validation of chapter 9](chapters/09_radial_motion/VALIDATION.md) |
| The rise of ⟨n⟩ after 10 ms in chapter 9 for a common change of both powers by 1.6 percent changes from 0.3 to 0.4 percent. Its largest rise over ±12 kHz in δ_eff changes from 9 to 8 percent | [Chapter 9](chapters/09_radial_motion/README.md#parameter-tolerances-and-comparison-with-chapter-8) |
| The map of chapter 9 is computed with the same curves. ⟨n⟩ after 10 ms changes by up to 9 percent at the two smallest probe ratios and by at most 1.4 percent at the others. The stationary ⟨n⟩ changes by at most 0.1 percent. Fig. 9.2 adds both maps as surfaces | [Chapter 9](chapters/09_radial_motion/README.md#map) |
| Chapter 10 runs again on the new code. Its search keeps the settings of chapter 9, as before. At these settings ⟨n⟩ after 10 ms changes from (1.817 ± 0.033) × 10⁻² to (1.751 ± 0.036) × 10⁻². The change is 1.4 times the two standard errors added in quadrature. The atoms at rest, the map and the numerical tests run again on the same code. The first table below gives each number of chapter 10 that changes | [Chapter 10](chapters/10_trajectories/README.md), [Validation of chapter 10](chapters/10_trajectories/VALIDATION.md) |
| Recomputing chapter 9 takes about two days on eight processes instead of about seven hours. An evaluation with the relaxation in spans costs about nine times as much CPU as before. Chapter 10 takes about nine hours instead of about eight, and every chapter about 104 hours instead of 62. Each process of chapter 9 holds about 1 GB instead of below 0.5 GB, and each of chapter 10 up to 1.1 GB instead of 0.8 GB | [Reproduction](docs/REPRODUCTION.md#recomputing-a-chapter) |
| The map of chapter 10 runs again on the new code. Its quasi-static column is the new map of chapter 9, point by point. The first table gives the numbers that change | [Chapter 10](chapters/10_trajectories/README.md#optimum-map-and-cooling-beyond-10-ms) |
| In chapter 10 a mean over the cloud is a ratio of two stratified means. Its standard error now includes the fluctuation of the number of atoms still trapped. | [Appendix of chapter 10](chapters/10_trajectories/APPENDIX.md) |
| A comparison of two runs of chapter 10 gives the difference of their two means and the mean difference over the trajectories trapped in both. The page no longer divides the difference from chapter 9 among causes | [Chapter 10](chapters/10_trajectories/README.md#validation-of-the-quasi-static-approximation), [Validation of chapter 10](chapters/10_trajectories/VALIDATION.md) |
| The table of the losses in the comparison with chapter 9 adds the atoms lost on the wall and by a recoil above the bound levels. It adds the quasi-static description of chapter 9, which loses atoms only by such a recoil | [Chapter 10](chapters/10_trajectories/README.md#validation-of-the-quasi-static-approximation) |
| An atom that crosses the wall in the second half of a step is lost at its end. Each campaign draws the random numbers of its trajectories and the starting levels of its cloud from streams of its own | [Appendix of chapter 10](chapters/10_trajectories/APPENDIX.md) |
| The README gives the standard error of the prediction and the largest change that the numerical tests find, 2 and 1.7 percent. The errors of the tests are 1.2 to 2.1 percent. The README gave 2 percent (statistical) and about 3 percent (numerical) before. The known limitations give the atoms that reach the wall of the core by 10 ms, 0.66 percent of the cloud and 0.010 percent without the transverse recoil | [README](README.md#predicted-axial-occupation-and-survival), [Limitations](docs/LIMITATIONS.md#cloud-selection-in-chapters-8-to-10) |
| The thermometry page is computed again from the cloud of chapter 10, and with it the atoms per point that the applications page quotes. The second table below gives each of its numbers that changes | [Sideband thermometry](docs/THERMOMETRY.md), [Applications](docs/APPLICATIONS.md) |
| Fig. 7.3c adds the scan of the two-photon detuning at fixed laboratory powers. Along it ⟨n⟩ after 10 ms rises by 19 percent at −12 kHz and by 14 percent at +12 kHz | [Chapter 7](chapters/07_f1_interference/README.md#parameter-tolerances-and-comparison-with-chapter-6), [Limitations](docs/LIMITATIONS.md#effects-omitted-from-the-cooling-models) |
| With both beams polarized across a transverse field, the clock pair and its mirror stay two-photon resonant and are driven together through \|F′,0⟩. The design page said before that every Λ system then moves with the field, against the last row of its own table | [Design choices](docs/DESIGN.md#transverse-magnetic-field) |
| Every search of chapters 4 to 9 ends at the bound R = 0.5 of the back-reflection, which the design page now states. The optima place the radio frequency of the AOM between 450 and 492 MHz | [Design choices](docs/DESIGN.md#back-reflection-and-the-acousto-optic-frequency-shift) |
| The design page gives the power in the orders of the modulator that the model omits. They carry 24 percent of each beam at the optimum of chapter 8 and 7 percent at that of chapters 9 and 10 | [Design choices](docs/DESIGN.md#sidebands-of-the-electro-optic-modulator) |
| The known limitations add the emission pattern in a field across the fiber and the axial state of a moving atom. Chapter 7 states that its tolerances to field noise are model estimates. Across the fiber its model keeps the emission pattern of an axial field and computes 20 axial levels, scaled to 46 | [Limitations](docs/LIMITATIONS.md#effects-omitted-from-the-cooling-models), [Chapter 7](chapters/07_f1_interference/README.md#magnetic-field-robustness) |
| The apparatus page also gives the loading estimate with the guided J₀² mode inside the fiber, 26 µK axially and 153 µK radially. The count of the free parameters of the fit of the guided mode changes from six to seven, since its center has two coordinates | [Apparatus](docs/APPARATUS.md#optical-lattice-and-atom-loading) |
| The introduction to the variants of the apparatus quotes chapter 8 at fixed settings. An atom at rest 10.9 µm off the axis reaches ⟨n⟩ = 0.026 after 10 ms, and 0.17 with the light of the axis there | [Chapters](README.md#chapters), [Planned chapter on the flat profile of one beam](docs/planned/20_flat_one_beam.md) |
| START_HERE.md gives the five steps that promote a planned chapter to a chapter folder. A part of `PARTS` that mixes chapter folders and planned chapters is now refused by name. It used to stop the page generator with an unrelated error | [Start here](START_HERE.md#extension-of-the-study) |
| The figure of the optimal settings through the chapters moves from the chapters page to the README as Fig. 11. It adds the optima from 100/15 and 400/60 µK and those at high field | [README](README.md#optimal-settings-through-the-chapters) |
| The README and the design page state why the optimum at high field gives a higher ⟨n⟩ with fewer atoms outside the clock pair. There the second Λ system no longer cools these atoms, and each of their returns costs scattered photons | [README](README.md#residual-heating), [Design choices](docs/DESIGN.md#two-field-configurations) |
| Fig. 4 spans the width of the page, and its caption gives the purpose of the focused beam that crosses the trap | [README](README.md#apparatus) |
| Chapters 3 to 8 follow the populations of the eight ground sublevels at the default optimum to 1 s and into the stationary state, in Fig. N.4(c). Near zero field the atoms in \|1,0⟩ settle within tens of milliseconds to a stationary population, which a longer cooling does not remove. The README gives the stationary fractions beside those after 10 ms. Each chapter has the stage `run.py populations` and checks its record against the optimum. The populations are computed 24 times per decade and every 0.25 µs from 2.5 to 50 µs. In that interval they oscillate while the dark state forms, at the light shift of the narrow dressed state, near the trap frequency. Chapters 3 to 7 state and check this | [Residual heating](README.md#residual-heating), [chapter 7](chapters/07_f1_interference/README.md#clock-state-light-shifts-and-scattering) |
| The planned chapter on optical pumping compares five ways to treat the atoms that leave the clock pair for \|1,0⟩, each with its hardware and what limits it. It asks whether the pump also widens the tolerance to field noise | [Optical pumping](chapters/13_second_drive/README.md) |
| The model refuses a cloud in a field across the fiber and a lattice wavelength other than 1064 nm. The axial levels kept at a site lie below its depth above the bottom of the potential. No stored level changes | [core/cloud.py](core/cloud.py), [core/trap.py](core/trap.py), [core/motion.py](core/motion.py) |
| The README and the known limitations state the two main assumptions about the light inside the fiber, its polarizations and its mode profiles. Each comes with what depends on it and how it is tested, the contrast of the lattice included | [README](README.md#main-assumptions), [Limitations](docs/LIMITATIONS.md#main-assumptions) |
| The initial temperature of 200/30 µK is called a default of the model, since the temperature after the transport is not measured. The known limitations called it before the temperature estimated for an adiabatic compression | [Limitations](docs/LIMITATIONS.md#initial-state-preparation), [Apparatus](docs/APPARATUS.md#optical-lattice-and-atom-loading) |
| A planned chapter varies the initial temperature of the cloud. It opens Part V, and the planned chapters after it move up by one in number. The page of the probe and the control separated before the fiber is renamed after its title | [Initial temperature](docs/planned/17_initial_temperature.md), [Planned chapters](docs/planned/README.md) |
| Figs. 6.13 and 7.13 add the optimum at high field beside the optimum of each initial temperature. Fig. 11 joins the optima from 100/15 and 400/60 µK by lines of their own | [Chapter 7](chapters/07_f1_interference/README.md#temperature-dependence-of-the-optimum), [README](README.md#optimal-settings-through-the-chapters) |
| The populations of the ground sublevels keep one color each. F = 1 is solid, and F = 2 dashed for odd m_F and dotted for even m_F. A drawn curve with a corner is refused | [core/figures.py](core/figures.py) |
| Fig. 2a names the sites of the lattice 532 nm apart, beside its two 1064 nm beams. The README folds Figs. 8 and 9 and introduces its author in one section | [README](README.md#apparatus) |
| The README gives the commands that install the code from a fresh clone and run every check, beside the validation pages. Its citation gives the reference of the release, which a test compares with CITATION.cff and the CHANGELOG. The checks refuse a page that shows a generated value held as a question mark | [README](README.md#reproduction-and-tests), [core/test_readme.py](core/test_readme.py), [core/test_docs.py](core/test_docs.py) |
| The first lines of the README name the mean axial occupation, the assumed initial temperature and the atoms that the calculation follows. They state that the model reaches all sixteen D1 sublevels. The table of the residual heating defines its weighted rates and states that the back-reflection has not been measured | [README](README.md) |
| The failure line of the exercise in START_HERE.md gives the recomputed values against the stored ones | [Start here](START_HERE.md#parameter-changes-and-regression-tests), [core/chapter.py](core/chapter.py) |
| With σ light and an axial field the two Λ systems share no coherence, which chapters 0, 6 and 7 now state as a condition. Chapter 7 states that no superposition of the clock states is dark on both paths. It said before that the dark state of one path is bright on the other | [Chapter 7](chapters/07_f1_interference/README.md#the-two-paths-of-each-λ-system), [Theory](theory/magnetic_field.md#t20-the-second-λ-system) |
| Nearly every photon that the probe and the control scatter from the clock pair is emitted from \|2′,0⟩. The pages said every photon. A leaked atom is no longer cooled by the clock Λ system, and near zero field the second Λ system cools it. The transitions within 13 to 29 MHz of the tones at high field include that out of \|2,0⟩ | [Chapter 7](chapters/07_f1_interference/README.md#high-field-optimum), [Theory](theory/README.md) |
| Chapter 7 states first that its field scans re-tune the tones at each field. It says why the detuning falls and what the F = 1 repumper does at the optimum. The page now states that the search varies only the axial field, although a transverse field lowers ⟨n⟩ at high field | [Chapter 7](chapters/07_f1_interference/README.md#magnetic-field) |
| The summary table of each chapter heads its columns with the optimum of each chapter. Where chapter 10 keeps the settings of chapter 9 it gives them in one column. The Fano profiles no longer state that the probe leaves the carrier unexcited, since at every optimum the cancellation lies off the carrier | [Chapter 7](chapters/07_f1_interference/README.md#fano-profile), [Chapter 10](chapters/10_trajectories/README.md#optimum) |
| Chapter 10 defines its survival over the atoms of the cloud, as its losses are. It gives the loss on the wall of the core in the paired runs, 1.0 × 10⁻⁴ without the radial recoil and 6.1 × 10⁻³ with it. It names the trajectories of each comparison with chapter 9 | [Chapter 10](chapters/10_trajectories/README.md#quantum-jumps-recoil-and-survival) |
| The Fano profiles give the lowest excitation rate S = −2 Im A of the total amplitude A separately from the best cancellation of the amplitudes, where the two differ. In chapter 6 the carrier lies 97 kHz from the lowest rate of the second Λ system, and in chapter 7 it lies 103 kHz from it. The pages gave 99 and 118 kHz from its best cancellation. Panel (f) of each figure states its weights | [Chapter 6](chapters/06_second_dark_state/README.md#the-two-λ-systems), [Chapter 7](chapters/07_f1_interference/README.md#the-two-paths-of-each-λ-system) |
| Chapters 8 and 9 give the fraction in the axial ground level for the atoms of the cloud. In chapter 9 the internal state returns to the dark state at the rate b₁γ₊ of Eq. (0.29), not at γ₊. The atom of Fig. 9.6c falls in steps and stays above the stationary ⟨n⟩ of its sites, which the page said it followed. At high field chapters 6 to 8 place the narrow resonance of the second Λ system near that of the clock system. They said on the red sideband, which chapter 8 does not reach on the axis | [Chapter 8](chapters/08_cloud/README.md#high-field-optimum), [Chapter 9](chapters/09_radial_motion/README.md#cooling-along-the-orbits) |
| START_HERE.md separates the determinism of chapters 1 to 9 from chapter 10, whose repeated runs differ within their standard errors. It gives the acceptance rule of the search of chapter 10, the time of one evaluation and the doubling of the steps. It names the file of a new apparatus value. The README says that chapter 5 alone holds the clock field | [Start here](START_HERE.md#optimization-method), [README](README.md#optimal-settings-through-the-chapters) |

The first table gives the numbers of chapter 10 that change, in the order of its pages.

| Number | 0.5.1 | 0.5.2 |
|---|---|---|
| ⟨n⟩ after 10 ms at the optimum | (1.817 ± 0.033) × 10⁻² | (1.751 ± 0.036) × 10⁻² |
| atoms in the axial ground level after 10 ms | 98 percent | 99 percent |
| ⟨n⟩ after 20 ms | (1.605 ± 0.029) × 10⁻² | (1.584 ± 0.028) × 10⁻² |
| mean of ⟨n⟩ over 15 to 20 ms | (1.613 ± 0.013) × 10⁻² | (1.638 ± 0.013) × 10⁻² |
| ⟨n⟩ after 10 ms of the trajectories over the quasi-static value, at the 49 points of the map | 0.45 to 0.79 | 0.42 to 0.77 |
| the same at the optimum | 0.58 | 0.54 |
| that mean less ⟨n⟩ after 10 ms, over the trajectories trapped to 20 ms | −9.2 ± 1.8 percent | −3.9 ± 1.9 percent |
| the same, between the means over the atoms trapped at each time | not given | −6.4 ± 2.1 percent |
| ⟨n⟩ after 10 ms of chapter 9 above that of the trajectories at the optimum | 61 ± 3 percent | 68 ± 3 percent |
| trajectories for a standard error of two percent of ⟨n⟩ | about 8 × 10⁴ | about 1 × 10⁵ |
| resolution of the search | about 14 percent | about 16 percent |
| rise of ⟨n⟩ after 10 ms at the neighbors of the optimum | 0.1 to 3.0 standard errors of the difference of the two means | 1.9 to 4.1 standard errors over the trajectories trapped in both runs |
| ⟨n⟩ after 10 ms of 10000 trajectories of an atom at rest on the axis, and its distance from the master equation | (3.97 ± 0.12) × 10⁻², 0.5 standard errors | (3.78 ± 0.11) × 10⁻², 1.2 standard errors |
| the same at r = 11.9 µm | (6.90 ± 0.22) × 10⁻², 0.1 standard errors | (6.93 ± 0.31) × 10⁻², 0.2 standard errors |
| largest distance of either atom from the master equation along the whole curve | 2.3 standard errors | 1.9 standard errors |
| fraction lost in 10 ms by an atom at rest on the axis, master equation | 6.8 × 10⁻⁷ | 8.3 × 10⁻⁷ |
| ⟨n⟩ after 10 ms of 40008 trajectories with the radial recoil, at the optimum of chapter 9 | (1.755 ± 0.055) × 10⁻² | (1.710 ± 0.049) × 10⁻² |
| ⟨n⟩ after 10 ms of chapter 9 above these trajectories | 67 ± 5 percent | 72 ± 5 percent |
| the same trajectories without the radial recoil | (1.687 ± 0.047) × 10⁻² | (1.736 ± 0.054) × 10⁻² |
| ⟨n⟩ of chapter 9 above these, after 10 ms and after 1 ms | 73 ± 5 percent, less than 1 percent | 69 ± 5 percent, 9 percent |
| change of ⟨n⟩ by the radial recoil over the trajectories trapped in both runs, after 10 ms and over 15 to 20 ms | (+8.2 ± 6.7) × 10⁻⁴, (+1.0 ± 2.7) × 10⁻⁴ | (−1.1 ± 7.0) × 10⁻⁴, (−4.7 ± 2.6) × 10⁻⁴ |
| distance of the change after 10 ms from zero | 1.2 standard errors | 0.2 standard errors |
| the same changes between the means over the atoms still trapped in each run | not given | (−2.6 ± 6.9) × 10⁻⁴, (−5.5 ± 2.6) × 10⁻⁴ |
| ⟨n⟩ after 10 ms without the radial recoil in the radial force of chapter 9 | (1.876 ± 0.054) × 10⁻² | (1.827 ± 0.051) × 10⁻² |
| fraction lost by 10 ms on entering a site that binds fewer levels, without the radial recoil, in the force of each atom's state and in that of chapter 9 | 1.1 × 10⁻², 2.7 × 10⁻³ | 1.0 × 10⁻², 2.5 × 10⁻³ |
| change of the mean radial energy of the atoms still trapped in 10 ms | (−2.842 ± 0.095) µK, −1.4 percent of 200 µK | (−2.628 ± 0.096) µK, −1.3 percent of 200 µK |
| fall of that energy within the first 0.1 ms, and work of the axial term of the force in 10 ms | 2.35 µK, −5.33 µK | 2.37 µK, −5.38 µK |
| fraction of the cloud lost by 10 ms on the wall of the core, and by a recoil above the bound levels of its site | 6.4 × 10⁻³, 2.3 × 10⁻⁴ | 6.6 × 10⁻³, 2.0 × 10⁻⁴ |
| ⟨n⟩ after 10 ms of the reference of the numerical tests | (1.724 ± 0.029) × 10⁻² | (1.761 ± 0.030) × 10⁻² |
| distance of the reference from the optimum | 2.1 standard errors | 0.2 standard errors |
| largest change of ⟨n⟩ after 10 ms in the numerical tests | 0.2 standard errors | 1.7 percent, 1.4 standard errors |
| paired standard errors of the numerical tests | 1.4 to 2.0 percent of ⟨n⟩ | 1.2 to 2.1 percent of ⟨n⟩ |
| correlation between the means of the two runs of each numerical test | 0.23 to 0.64 | 0.24 to 0.74 |
| mean radial energy gained in 10 ms less the recoil energies and the work of the axial term | (−0.200 ± 0.091) µK, 2.2 standard errors from zero | (0.057 ± 0.092) µK, 0.6 standard errors from zero |
| ⟨n⟩ of the cloud over that of one atom on the axis, in the README and the applications | 3.5 | 3.4 |
| probability that 100 independent atoms all start in the axial ground level, from the P₀ of chapter 10 | 0.21 | 0.22 |

The second table gives the numbers of the thermometry page that change, in the order of the page.

| Number | 0.5.1 | 0.5.2 |
|---|---|---|
| area of the red sideband over that of the blue one after 10 ms | 1.6 percent | 1.5 percent |
| R = ⟨n⟩/(⟨n⟩ + 1) after 3 ms and after 10 ms | 6.5 × 10⁻², 1.8 × 10⁻² | 6.4 × 10⁻², 1.7 × 10⁻² |
| ⟨n⟩_R read after 10 ms by the pulse of the design | 1.65 × 10⁻² | 1.57 × 10⁻² |
| mean of the rebuilt cloud and ⟨n⟩ of chapter 10 after 10 ms | 1.76 × 10⁻², 1.82 × 10⁻² | 1.69 × 10⁻², 1.75 × 10⁻² |
| ⟨n⟩_R below these two means | 6 and 9 percent | 7 and 10 percent |
| ⟨n⟩_R below the mean for the radial profile of the rebuilt cloud, thermal and with a hot part | 6 percent, 14 to 17 percent | 7 percent, 15 to 18 percent |
| transfer at the highest red point after 10 ms | 3.2 × 10⁻³ | 3.0 × 10⁻³ |
| background of the clock transition at 500 GHz over the red peak | 146 times | 156 times |
| power of each of its two beams at 500 GHz | 1209 and 551 mW | 1210 and 552 mW |
| background of crossed linear beams over the red peak at 30, 100, 300, 500, 1000 and 3000 GHz | 29, 10, 3.6, 2.2, 1.2 and 0.60 percent | 31, 11, 3.8, 2.4, 1.3 and 0.64 percent |
| power of one of these beams at 30, 300 and 3000 GHz | 6.03, 73.0 and 431 µW | 6.04, 73.1 and 432 µW |
| ⟨n⟩ of the prediction after 10 ms in the table of the reach | 0.018 | 0.017 |
| atoms per point for the prediction after 10 ms without atoms left in F = 2 and with residuals of 10⁻⁴ and 10⁻³ | 4.1 × 10³, 5.7 × 10³, 2.0 × 10⁴ | 4.4 × 10³, 6.2 × 10³, 2.2 × 10⁴ |
| ⟨n⟩_R read for a cloud at ⟨n⟩ = 0.05 | 0.047 | 0.046 |
| factor by which a residual of 10⁻³ multiplies the atoms per point after 10 ms | 3.5 | 3.6 |
| atoms that the two background points count for the cloud at ⟨n⟩ = 0.05 | 0.52 | 0.53 |
| atoms per point after 10 ms with a count noise of none, 1 and 2 atoms per shot | 5.7 × 10³, 2.2 × 10⁴, 7.0 × 10⁴ | 6.2 × 10³, 2.4 × 10⁴, 7.7 × 10⁴ |
| the same for a cloud at ⟨n⟩ = 0.05 with a count noise of 2 atoms per shot | 9.9 × 10³ | 1.0 × 10⁴ |
| factor by which a count noise of 1 atom per shot multiplies the atoms per point after 10 ms | 3.8 | 3.9 |
| atoms per point that a residual of 10⁻⁴ adds after 10 ms | 39 percent | 40 percent |
| change of ⟨n⟩_R between the pulse areas 4 and 12 | 1.3 percent | 1.6 percent |

## 0.5.1

No result of chapters 0 to 10 changes.

| Change | Where |
|---|---|
| The section headings and the titles of the pages name their subjects | All pages |
| The README lists the sources of the residual heating at the optimum of chapter 7, with the lever and the cost of each | README |
| The apparatus page cites the optical conveyor belt and the transport of cold atoms into a hollow-core fiber. It cites the laser system at 780 nm and the mode of a hollow waveguide. It names the cameras of the photographs and states that no pixel of the photographs of the guided light is saturated | [Apparatus](docs/APPARATUS.md), [`tools/fiber_figures.py`](tools/fiber_figures.py) |
| The README cites the laser system at 780 nm and points to the validation pages. The planned chapter on two tones on the AOM cites EIT cooling with four-level schemes. Chapter 0 cites the source of its g-factors, and one author list of the planned comparisons is corrected. Chapter 0 and the planned comparisons cite the EIT cooling of a single neutral atom in a dipole trap | README, [chapter 0](theory/README.md), [planned chapters](docs/planned/README.md) |
| The sources of the atomic data and the applications page cite the errata of two references | [Chapter 3](chapters/03_d1_manifold/APPENDIX.md), [Applications](docs/APPLICATIONS.md) |
| The README opens with the experiment and the prediction. It gives the design choices in a table with their physical basis, including the field tolerance at both optima | README |
| Chapter 0 states the conditions of the Autler–Townes doublet, of the expansion over the two poles and of the Fano profile of Fig. 0.5 | [Chapter 0](theory/README.md) |
| The fraction of atoms lost in 10 ms at the optimum of chapter 9 is computed as negative. Chapter 9 therefore sets no bound on the loss | [Limitations](docs/LIMITATIONS.md#cloud-selection-in-chapters-8-to-10), [chapter 9](chapters/09_radial_motion/README.md#cooling-dynamics) |
| The survival and the initial occupations bound how much the loss of hot atoms lowers ⟨n⟩. The ratio of the sidebands is stated with its conditions | [Measurements](docs/MEASUREMENT.md#selective-loss-and-the-axial-occupation), [chapter 10](chapters/10_trajectories/README.md) |
| The application page compares the prediction with measured Raman sideband cooling in a table | [Applications](docs/APPLICATIONS.md) |
| The design page adds EIT cooling of ⁸⁷Rb in optical tweezers on the D2 line and the polarizations it uses. It states the configurations that separate the probe and the control before the fiber, beside the back-reflection | [Design choices](docs/DESIGN.md), README |
| The thermometry page states how its reading depends on the distribution over the internal states and on the Raman coupling across the core | [Sideband thermometry](docs/THERMOMETRY.md) |
| The planned chapter on two tones on the AOM compares their optimum with that of one tone in the same model. The planned chapter on optical pumping now comes before that on the decay channels. It pumps the atoms into the clock pair with a second radio-frequency tone on the EOM, first on the fiber axis and then in the cloud. The chapter on the other sidebands of the EOM adds the orders of that tone. The chapter on the Bragg grating now compares the configurations that separate the probe and the control before the fiber. Beside the grating they are the EOM at the first zero of J₀, a single-sideband modulator and an unbalanced Mach–Zehnder interferometer. The chapter also compares a filter cavity and a second laser injection locked to the +1 sideband. The chapter on elliptical polarization compares pure polarizations with an extinction ratio of 10 dB | Planned chapters |

## 0.5.0

No result of chapters 0 to 10 changes.

| Change | Where |
|---|---|
| A new page computes the Raman sideband spectrum of the cloud before and after the cooling, and the reading of ⟨n⟩ from its sidebands. It chooses the transition \|1,−1⟩ → \|2,−1⟩ with crossed linear beams from one 780 nm laser 500 GHz below the D2 line. It propagates the pulse, sums the scattering amplitudes and gives the atoms that a reading needs. It states the tolerances on the field and on the noise of the lattice | [Sideband thermometry](docs/THERMOMETRY.md) |
| The applications page sets the prediction beside the measured benchmark inside a hollow-core fiber. It gives the quantities that a lower ⟨n⟩ improves, the directions that the cooling serves and the path from this study to a node in the fiber | [Applications](docs/APPLICATIONS.md) |
| The design page compares the modulators and the microwave sources for each frequency of the scheme | [Design choices](docs/DESIGN.md) |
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
| These results replace those of chapters 8 to 10 of 0.2.2. | Chapters 8 to 10 |

## 0.2.2

Followed as quantum trajectories along classical radial orbits, a thermal cloud at 200/30 µK reaches ⟨n⟩ = (1.45 ± 0.03) × 10⁻² after 10 ms. The quasi-static description of the radial motion overestimates it by 47 percent. The chapter 9 and 10 results of 0.2.0 and 0.2.1 depended on the arbitrary signs of the bound-state eigenvectors. The results above replace them.

## 0.2.1

The pages and the checks of 0.2.0, with no change of a stored optimum.

## 0.2.0

The thermal cloud across the fiber core for the default initial temperature, both frozen and with its radial motion.

## 0.1.0

One atom on the fiber axis, from the three-level model to the sixteen D1 sublevels. The sublevels come with the tones of one laser, the Zeeman and Stark shifts and the interference through F′ = 1. The result is ⟨n⟩ = 5.2 × 10⁻³ after 10 ms.
