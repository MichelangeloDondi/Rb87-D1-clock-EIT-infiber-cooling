# EIT cooling of ⁸⁷Rb on the D1 clock transition in a hollow-core fiber

[![tests](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/actions/workflows/tests.yml/badge.svg)](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/actions/workflows/tests.yml) [![release](https://img.shields.io/github/v/release/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling)](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/releases) ![Python 3.12](https://img.shields.io/badge/python-3.12-blue) [![license: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

This study designs electromagnetically induced transparency (EIT) cooling of the axial motion of ⁸⁷Rb atoms held in a 1064 nm optical lattice inside a hollow-core fiber, for the apparatus in which the author traps the atoms. It uses the D1 line and the Λ system of the clock states |F = 1, m_F = −1⟩ and |F = 2, m_F = +1⟩, with every tone made by one laser, a fiber electro-optic modulator and an acousto-optic modulator. The model is refined one physical effect at a time, from a three-level atom to quantum trajectories of a thermal cloud, and each chapter optimizes the laboratory settings again, so that the cost of every effect and the settings that recover it can be read chapter by chapter. The figure of merit is the mean axial occupation ⟨n⟩ after 10 ms of cooling. Atoms held inside a hollow-core fiber couple collectively to the guided light over centimeters without an optical cavity, and cooling their axial motion to the ground state fixes them along the mode, as a light–matter interface, a quantum memory or a lattice clock in the fiber requires ([Applications](docs/APPLICATIONS.md)).

![EIT cooling of an atom in a fiber lattice](images/concept.png)

*__Fig. 1. EIT cooling of an atom in the fiber lattice.__ (a) The control (+z, σ⁻), the probe (−z, σ⁺) and the field B in the fiber lattice. (b) The excitation spectrum at the optimum of chapter <!--v:concept_chapter-->7<!--/v-->: a dark carrier, and a narrow peak on the red sideband. (c) The mean axial occupation ⟨n⟩ there, from the default initial temperature, 200 µK radially and 30 µK axially. The dashed line is its stationary value.*

## What the study finds

* **Ground-state cooling with one laser and two modulators.** For one atom on the fiber axis, the full D1 model, with the tones of one laser, the Zeeman and Stark shifts and both coherent Λ systems, cools from ⟨n⟩ = <!--v:concept_nstart-->1.68<!--/v--> to <!--v:concept_n10-->5.2 × 10⁻³<!--/v--> in 10 ms, with <!--v:concept_clock-->83<!--/v--> percent of the atoms in the clock pair ([chapter <!--v:concept_chapter-->7<!--/v-->](07_f1_interference/README.md)).
* **The light across the core sets the result for a cloud.** Off the axis the lattice is shallower and the cooling light weaker, so that the narrow resonance leaves the red sideband. Frozen across the core, a cloud at 200 µK radially and 30 µK axially reaches ⟨n⟩ = <!--v:c8_prev-->1.1<!--/v--> at the settings of one atom on the axis, and <!--v:c8_n10-->1.0 × 10⁻¹<!--/v--> at its own optimum ([chapter 8](08_cloud/README.md)). Atoms moving on their radial orbits sample the light along them and reach <!--v:c10_n10-->(1.817 ± 0.033) × 10⁻²<!--/v-->, followed as quantum trajectories ([chapter 10](10_trajectories/README.md)), with <!--v:c10_clock-->86<!--/v--> percent in the clock pair. That is <!--v:cloud_factor-->3.5<!--/v--> times the value for one atom on the axis, and the error is statistical: the numerical tests of chapter 10 resolve changes of about <!--v:c10_num-->7<!--/v--> percent. The cloud counts the <!--v:c9_kept-->51.7<!--/v--> percent of the thermal distribution that stays bound inside the core, and <!--v:c10_trapped-->97.9<!--/v--> percent of these atoms are still trapped after 10 ms ([which atoms](docs/LIMITATIONS.md#the-cloud-of-chapters-8-to-10)). Shaping the guided light is therefore the next step of the design (Part V of Table 1).
* **The magnetic field is a choice of engineering** ([Design choices](DESIGN.md#two-field-configurations)). Near zero field, at <!--v:track_B_low-->52<!--/v--> to <!--v:track_B_high-->59<!--/v--> mG along the fiber, a second Λ system cools as well and ⟨n⟩ is lowest, but <!--v:noise_clause-->a quasi-static field noise of 14 mG rms along each axis, at fixed laser frequencies, doubles ⟨n⟩<!--/v-->. At <!--v:hf_B-->+30.0 G<!--/v-->, the Zeeman shifts let the cooling tones empty the sublevels into which the atoms leak. There ⟨n⟩ = <!--v:hf_n10-->8.2 × 10⁻³<!--/v-->, <!--v:hf_factor-->1.58<!--/v--> times higher, and it rises by 10 percent only when the field moves by <!--v:hf_axial10-->0.6<!--/v--> G. With the tones held, the high field is the better choice above about <!--v:hf_cross-->17<!--/v--> mG rms of field noise along the fiber.
* **The guided mode is the strongest assumption.** The trap depth, the axial frequency and every Rabi frequency follow from the mode, which the model takes as the fundamental mode of the core with a 19 µm radius. At 96 to 97 percent transmission the guided 1064 nm light is closer to a flat-topped hexagonal profile than to a Gaussian (Fig. 5). The first measurement, the axial trap frequency, tests the assumed mode ([From prediction to measurement](docs/MEASUREMENT.md)).

**Status.** Atoms are trapped in the lattice, and their transport into the core is under test.

## The refinements, chapter by chapter

The chapters are grouped in parts (Table 1). Each part starts from the model at the end of the part before it, except Parts V and VI, which branch independently from Part IV. Each chapter adds one physical effect or one change of the apparatus and optimizes the settings again. Parts I to III are done: up to chapter 7 for the three initial temperatures, 100/15, 200/30 and 400/60 µK (radial/axial), and from chapter 8 for the default one, 200/30 µK. The chapters after chapter 10 are planned, in the order of the table.

<!-- begin chapters -->
| chapter | what it adds | ⟨n⟩ after 10 ms | 1 − P₀ | status |
|---|---|---|---|---|
| | **Part I. EIT cooling of one atom on the fiber axis.** From the closed forms of a three-level atom to the sixteen D1 sublevels, driven by the tones of one laser, in the field and the lattice light. | | | |
| [0](00_theory/README.md) | **EIT cooling theory.** EIT sideband cooling derived step by step: the two-level atom, the dark and dressed states and the Fano profile, the motional sidebands and the cooling limit, the D1 sublevels of ⁸⁷Rb, the two optima of the magnetic field and the paths through both excited hyperfine levels, each closed form checked against an exact computation. |  |  | done |
| [1](01_three_level/README.md) | **Three-level model.** A master equation for the three-level atom and its harmonic axial motion tests the closed forms and finds the detuning, the Rabi frequencies and the two-photon detuning that minimize ⟨n⟩ after 10 ms. | 1.0 × 10⁻⁴ | 7.7 × 10⁻⁵ | done, three initial temperatures |
| [2](02_lattice_motion/README.md) | **Lattice-site motion.** The bound states of the lattice site replace the harmonic oscillator. The red-sideband frequency falls by about one lattice recoil per quantum, so that the narrow resonance can match only part of the levels. | 8.3 × 10⁻⁴ | 5.6 × 10⁻⁴ | done, three initial temperatures |
| [3](03_d1_manifold/README.md) | **D1 manifold.** All sixteen D1 sublevels, with the control, the probe and two repumping tones set independently. The atoms leak out of the clock pair, and the repumpers bring them back. | 1.7 × 10⁻³ | 1.3 × 10⁻³ | done, three initial temperatures |
| [4](04_eom_aom/README.md) | **Single-laser tone generation.** One laser makes every tone: a fiber electro-optic modulator adds a sideband, and a double-passed acousto-optic modulator shifts the back-reflected light. The modulation, the shift and the back-reflection become the settings. | 3.3 × 10⁻² | 2.2 × 10⁻² | done, three initial temperatures |
| [5](05_stark_zeeman/README.md) | **Zeeman and Stark shifts.** The Zeeman shifts at the 3.23 G clock field and the Stark shifts of the lattice light, diagonalized together with the hyperfine structure, move every transition that the tones drive. | 2.5 × 10⁻² | 1.8 × 10⁻² | done, three initial temperatures |
| | **Part II. Dark states and the magnetic field.** From chapter 5, the magnetic field becomes a setting and the D1 structure is kept coherent. | | | |
| [6](06_second_dark_state/README.md) | **Second dark resonance.** A second Λ system, \|1,0⟩ and \|2,+2⟩ through \|2′,+1⟩, cools as well once the field is free. The optimum leaves the clock field for a field near 50 mG, and a second configuration appears at 30 G. | 5.0 × 10⁻³ | 4.5 × 10⁻³ | done, three initial temperatures |
| [7](07_f1_interference/README.md) | **F′ = 1 interference.** The paths through \|1′,0⟩ and \|1′,+1⟩ interfere with those through F′ = 2, so that neither Λ system keeps an exact dark state. The chapter measures the cost and the sensitivity to the field and its noise. | 5.2 × 10⁻³ | 4.7 × 10⁻³ | done, three initial temperatures |
| | **Part III. A thermal cloud in the core.** From Part II, the atoms spread across the core, where the lattice is shallower and the cooling light weaker, from the default initial temperature. | | | |
| [8](08_cloud/README.md) | **Frozen three-dimensional cloud.** The atoms frozen at thermal positions across the core, with the settings optimized for the whole cloud. | 1.0 × 10⁻¹ | 7.1 × 10⁻² | done, default initial temperature |
| [9](09_radial_motion/README.md) | **Radial motion.** The atoms move on classical radial orbits and cool at every instant as an atom at rest at their present radius would. | 2.9 × 10⁻² | 2.1 × 10⁻² | done, default initial temperature |
| [10](10_trajectories/README.md) | **Quantum trajectories.** Each atom followed as a quantum trajectory along its orbit, every spontaneous photon a quantum jump with its axial and transverse recoil. The trajectories test chapter 9 and add the radial heating. | (1.817 ± 0.033) × 10⁻² | 1.5 × 10⁻² | done, default initial temperature |
| | **Part IV. The model completed.** From chapter 10, the reference design: the physics that every later number depends on. | | | |
| 11 | **Anti-trapped excited state.** The excited sublevels move in their own potential, which the 1064 nm light makes repulsive, in place of the potential of the ground state. | | | planned |
| 12 | **Interference of the decay channels.** The decays of \|2′⟩ and \|1′⟩ into the same ground sublevel interfere, where every chapter so far adds them as independent channels. | | | planned |
| 13 | **Optical pumping with the cooling.** The atoms start spread over the ground sublevels and are pumped into \|1,−1⟩ while they cool, by tones optimized together with the cooling. | | | planned |
| 14 | **The other sidebands of the modulator.** The lower first order and the second orders of the electro-optic modulator, which the model omits, as coherent tones. | | | planned |
| 15 | **Photon scattering from the lattice.** The heating and the dephasing of the clock pair by the 1064 nm photons that the atoms scatter. | | | planned |
| | **Part V. Shaping the guided light.** In the cloud ⟨n⟩ after 10 ms is 3.5 times that of one atom on the axis, because the light varies across the core. Each variant of the apparatus starts from Part IV. | | | |
| 16 | **The measured guided mode.** The intensity profile measured in the photographs of the guided 1064 nm light, and its size at 795 nm, in place of the assumed mode of 19 µm radius. | | | planned |
| 17 | **Flat profile of one cooling beam.** The forward or the backward 795 nm beam flat across the core, so that the light shift of the narrow resonance varies less across the cloud. | | | planned |
| 18 | **Flat profiles of both cooling beams.** Both 795 nm beams flat across the core. | | | planned |
| 19 | **Flat lattice.** The 1064 nm lattice flat as well, a box potential across the core, at 500 mW per beam. | | | planned |
| 20 | **Two tones on the acousto-optic modulator.** Two radio-frequency tones of slightly different frequency and free relative amplitude, which address the atoms at different radii. | | | planned |
| 21 | **Fiber with a 10 µm mode.** A fiber whose fundamental 1064 nm mode has a 10 µm radius, at 500 mW per lattice beam. | | | planned |
| 22 | **Lattice of 1 W per beam.** A deeper trap, a higher axial frequency and a smaller Lamb–Dicke parameter. | | | planned |
| 23 | **Lattice in the LP02 mode.** A lattice in the second radial mode of the fiber, for a tighter radial confinement. | | | planned |
| 24 | **Shorter lattice wavelength.** A lattice between 820 and 900 nm, where multi-watt sources exist: a larger polarizability, at the cost of more scattering and larger differential light shifts. | | | planned |
| | **Part VI. Other cooling schemes in the same apparatus.** Each scheme starts from Part IV and is optimized with its own settings, independently of Part V. | | | |
| 25 | **Transverse stretched Λ system.** A field across the fiber, the control π on \|2,+2⟩ → \|2′,+2⟩ and the probe from \|1,+1⟩, with tones from acousto-optic modulators only, without back-reflection. | | | planned |
| 26 | **Stretched states and swapped roles.** EIT cooling on the stretched states along the fiber, on D1 and D2, and the clock scheme with the roles of the control and the probe swapped. | | | planned |
| 27 | **Elliptical polarization.** One ellipticity for the forward and one for the backward tones, as settings. Each tone then drives σ⁺ and σ⁻ transitions, which opens further Λ systems. | | | planned |
| 28 | **Probe and control separated by a fiber Bragg grating.** Without the back-reflection and the frequency shift, the Rabi frequencies and the detunings of the tones become free. | | | planned |
| 29 | **Raman and degenerate Raman sideband cooling.** With one or two lasers and the Zeeman splitting tuned to the axial frequency, with their sensitivity to field noise. | | | planned |
| 30 | **The D2 line, ⁸⁵Rb and Cs.** The same scheme on the D2 line and in the other alkali atoms of the same apparatus. | | | planned |
| | **Part VII. Imperfections and tolerances.** From the best configuration of Parts V and VI. | | | |
| 31 | **Intensity noise.** The intensity noise of the cooling and lattice light, which moves the narrow resonance and heats the axial motion parametrically. | | | planned |
| 32 | **Polarization errors.** Drifts of the polarization of the cooling light, and an elliptical lattice whose vector light shift acts as a fictitious magnetic field. | | | planned |
| 33 | **Unequal lattice beams.** A running-wave component and a reduced lattice contrast. | | | planned |
| 34 | **Field noise during the cooling.** Noise at the line frequency, which changes the field within one cooling, in a master equation with a field that varies in time. | | | planned |
| 35 | **All imperfections combined.** The expected performance of the apparatus and the tolerance on each of its settings. | | | planned |
| | **Part VIII. Beyond axial cooling.** The steps before and after the cooling, and its place among other methods. | | | |
| 36 | **Radial cooling with LP11 and LP21.** The cooling of the radial motion with the higher-order modes of the fiber. | | | planned |
| 37 | **Loading and transport.** The loading of the lattice from the molasses and the transport by the moving lattice into the core, which set the initial temperatures that every chapter assumes. | | | planned |
| 38 | **Delta-kick cooling.** After the cooling, the atoms released along the fiber, and a brief harmonic potential that narrows their axial momentum spread, as atom interferometry in the fiber requires. | | | planned |
| 39 | **Comparisons.** EIT cooling in free space, and the laser cooling achieved experimentally inside hollow-core fibers. | | | planned |
<!-- end chapters -->

*Table 1. The chapters, done and planned, in parts. ⟨n⟩ after 10 ms from the default initial temperature at the optimum of each chapter, and 1 − P₀, the population outside the axial ground level there, both to two significant figures. Up to chapter 7 one atom sits on the fiber axis. Chapters 8 to 10 give means over the cloud, chapter 10 with its standard error and at the settings of chapter 9, which its search kept.*

![⟨n⟩ after 10 ms through the chapters](images/headline.png)

*__Fig. 2. What each refinement costs, and what optimizing again recovers.__ ⟨n⟩ after 10 ms from the default initial temperature at the optimum of each chapter (filled circles) and at the optimum of the previous chapter in the model of the chapter (open squares). The arrow and its factor give the gain from optimizing again, and the step from a filled circle to the next open square the cost of the refinement at fixed settings.*

The settings of each optimum and the cloud in three descriptions: [The optimum through the chapters](docs/CHAPTERS.md). New readers begin with [`START_HERE.md`](START_HERE.md).

## Apparatus

The atoms are cooled in a magneto-optical trap and a molasses, loaded into the 1064 nm lattice above the fiber tip and carried by the moving lattice into the hollow core. The author operates this apparatus and built the microscope that images the end face of the fiber for the alignment of the launch.

![The loading of the atoms into the fiber and the path of the cooling light](images/setup.png)

*__Fig. 3. The loading of the atoms into the fiber and the path of the cooling light.__ (a) The molasses (radius 1.5 mm) above the fiber tip and the lattice beams (shaded cone, 1/e² radius w(z)) along which the moving lattice carries the atoms into the core, to scale. (b) The 795 nm light. The forward beam carries the carrier and the upper sideband of a fiber electro-optic modulator. After a double pass through an acousto-optic modulator and a quarter-wave plate, a fraction R of its power returns. (c) The cross section of the fiber, photographed by its manufacturer (M. Popenda, GLOphotonics), with the circle inscribed in the core (dotted) and the 1/e² diameter of the mode that the model assumes (dashed), drawn to scale.*

![The fiber face and the guided light under the author's microscope](images/apparatus/fiber_face.png)

*__Fig. 4. The fiber face under the author's microscope.__ (a) 1064 nm light guided in the hollow core, with the kagome region lit around it, the brightest part in the false colors of the camera. (b) The whole end face, with the cladding and the kagome region. (c) The core, lit by LED light coupled into the far end of the fiber at about 20°, which shows the negative-curvature contour of the core and the kagome cells, with fringes of this imaging arrangement. The author built the microscope to align the launch of the light into the core. The circle inscribed in the core is (49 ± 1) µm in diameter. Images: M. Dondi.*

![The profile of the guided light against a Gaussian and a hexagonal frustum](images/apparatus/profiles/6.5W__4.png)

*__Fig. 5. The profile of the guided 1064 nm light at 96 to 97 percent transmission, against a Gaussian and a flat-topped hexagonal mode.__ The photograph <!--v:mode_photo-->`6.5W__4`<!--/v-->, freed of its interference fringes ([before and after](docs/APPARATUS.md#the-images-of-the-guided-light)), fitted with a two-dimensional Gaussian and with a hexagonal frustum: a flat top on a regular hexagon that falls linearly to zero on a larger, concentric one, with free center, height, sides and orientation. (a) The photograph with the two fitted hexagons, of inscribed radii <!--v:mode_top-->11<!--/v--> and <!--v:mode_base-->22<!--/v--> µm, and six cuts through their center: V1 to V3 through opposite vertices, S1 to S3 through the midpoints of opposite sides. (b, c) The residuals of the two fits in percent of the peak. (d to i) The intensity along each cut with both fits, and under each the residuals of both. The frustum leaves an rms residual of <!--v:mode_rms_f-->7.5<!--/v--> percent of the peak, the Gaussian <!--v:mode_rms_g-->10.5<!--/v--> percent. The half-widths at 1/e² of the maximum along the vertex and the side cuts are in the ratio <!--v:mode_hratio-->1.04<!--/v-->, between 1 for a circle and 2/√3 = 1.155 for a hexagon. Image: M. Dondi.*

<img src="images/apparatus/mot_chamber_viewport.jpg" alt="The magneto-optical trap in the vacuum chamber, seen through a viewport" width="340">

*__Fig. 6. The magneto-optical trap, through a viewport of the vacuum chamber.__ The photograph shows the ⁸⁷Rb fluorescence in the chamber and the magneto-optical trap (MOT), light scattered on the viewports, and the back-reflection mirror, which is the large bright spot above the MOT. The author operates this MOT, from which the atoms are loaded into the lattice. Image: M. Dondi.*

The lattice, the loading and the guided mode that the model assumes, the strongest assumption of the study, are described in [The apparatus and the guided mode](docs/APPARATUS.md).

## The model, its limits and its reproduction

* **The model:** [Approximations and initial temperatures](docs/APPROXIMATIONS.md), and the [Design choices](DESIGN.md) behind the settings.
* **Limitations:** [Known limitations](docs/LIMITATIONS.md), with the effect of each where it has been computed.
* **Measurements:** [From prediction to measurement](docs/MEASUREMENT.md), the measurement that tests each prediction.
* **Applications:** [Cold atoms in a hollow-core fiber](docs/APPLICATIONS.md), and what axial ground-state cooling gives them.
* **Reproduction:** `.venv/bin/python run_checks.py` runs every check, and [Reproduction](docs/REPRODUCTION.md) gives the commands, run times and memory of each chapter.
* **Index:** [`INDEX.md`](INDEX.md) lists every page, figure and table.

## Author

Michelangelo Dondi, PhD candidate in experimental cold-atom physics at the University of Bologna (EU project CRYST³), working on transporting and cooling cold ⁸⁷Rb atoms in hollow-core fibers.

This repository was developed with the assistance of Claude Code for coding, documentation and workflow support. The modeling and the scientific decisions are my own.

## Acknowledgments

I thank Francesco Minardi for PhD supervision and scientific discussions.

## Citation

Cite the version used, through [`CITATION.cff`](CITATION.cff) or the [releases](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/releases). [`CHANGELOG.md`](CHANGELOG.md) lists what each version contains.

michelangelo.dondi@unibo.it · [ORCID 0009-0006-9050-2881](https://orcid.org/0009-0006-9050-2881)

## License

MIT, see [`LICENSE`](LICENSE).
