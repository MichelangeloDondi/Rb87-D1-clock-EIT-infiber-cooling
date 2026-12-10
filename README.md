# EIT cooling of ⁸⁷Rb on the D1 clock transition in a hollow-core fiber

[![tests](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/actions/workflows/tests.yml/badge.svg)](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/actions/workflows/tests.yml) [![release](https://img.shields.io/github/v/release/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling)](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/releases) ![Python 3.12](https://img.shields.io/badge/python-3.12-blue) [![license: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

This study designs in-fiber cooling schemes for ⁸⁷Rb atoms that are precooled in three dimensions and then held in a 1064 nm optical lattice inside a hollow-core photonic crystal fiber (HC-PCF). Its present aim is to find the optimal configuration of each scheme and to weigh their trade-offs. Once the apparatus is complete, the same simulations will become a digital twin of the experiment.

The first scheme is cooling of the axial motion by electromagnetically induced transparency (EIT) on the D1 line, in the Λ system of the clock states |F = 1, m_F = −1⟩ and |F = 2, m_F = +1⟩. To keep the apparatus simple, every D1 tone comes from one laser, a fiber electro-optic modulator (EOM) and an acousto-optic modulator (AOM). The tones are then phase coherent by construction, and the scheme needs neither a second laser locked to the first nor a fiber Bragg grating that separates the probe from the control. The model is refined one physical effect at a time, from a three-level atom to quantum trajectories of a thermal cloud, and each chapter optimizes the laboratory settings again. The figure of merit is the mean axial occupation ⟨n⟩ after 10 ms of cooling. The planned chapters complete the model, engineer the guided light and the trap, the Bragg grating among the options, and compare the clock scheme with stretched-state and Raman sideband cooling, the D2 line, ⁸⁵Rb and Cs, before delta-kick cooling narrows the axial momentum of the atoms ([the chapters](#the-refinements-chapter-by-chapter)).

Atoms in a hollow-core fiber couple collectively to the guided light over millimeters without an optical cavity, and cooling their axial motion to the ground state fixes them along the mode, as a light-matter interface, a quantum memory or a node of a quantum network in the fiber requires ([Applications](docs/APPLICATIONS.md)).

![EIT cooling of an atom in a fiber lattice](images/concept.png)

*__Fig. 1. EIT cooling of an atom in the fiber lattice.__ (a) The control (+z, σ⁻), the probe (−z, σ⁺) and the field B in the fiber lattice. (b) The excitation spectrum at the optimum of chapter <!--v:concept_chapter-->7<!--/v-->: a dark carrier, and a narrow peak on the red sideband. (c) The mean axial occupation ⟨n⟩ there, from the initial temperature of 200 µK radially and 30 µK axially. The dashed line is its stationary value.*

**Status.** Every cooling number here is computed, and no atoms have yet been cooled in the fiber. The atoms are loaded into the lattice above the fiber tip and trapped there (Fig. 2), and their transport into the core is under test.

![⁸⁷Rb atoms trapped in the 1064 nm lattice above the fiber tip](images/apparatus/atoms_in_lattice_40ms.png)

*__Fig. 2. ⁸⁷Rb atoms trapped in the 1064 nm lattice above the fiber tip.__ The atoms 40 ms after their loading into the lattice, with the background subtracted: they form the bright column along the lattice beams. The axes count the pixels of the camera, each drawn about four times taller than wide, and the color scale gives the signal in the units of the camera. Image: the group of F. Minardi, University of Bologna.*

## What the study finds

* **Predicted ground-state cooling with one laser, an EOM and an AOM.** For one atom on the fiber axis, the full D1 model, with the tones of one laser, the Zeeman and Stark shifts and both coherent Λ systems, cools from ⟨n⟩ = <!--v:concept_nstart-->1.68<!--/v--> to <!--v:concept_n10-->5.2 × 10⁻³<!--/v--> in 10 ms, with <!--v:concept_clock-->83<!--/v--> percent of the atoms in the clock pair ([chapter <!--v:concept_chapter-->7<!--/v-->](07_f1_interference/README.md)).
* **The light across the core sets the result for a cloud.** Off the axis the lattice is shallower and the cooling light weaker, so that the narrow resonance leaves the red sideband. Frozen across the core, a cloud at 200 µK radially and 30 µK axially reaches ⟨n⟩ = <!--v:c8_prev-->1.1<!--/v--> at the settings of one atom on the axis, and <!--v:c8_n10-->1.0 × 10⁻¹<!--/v--> at its own optimum ([chapter 8](08_cloud/README.md)). Atoms moving on their radial orbits sample the light along them and reach ⟨n⟩ = <!--v:c10_n10-->1.8 × 10⁻²<!--/v-->, followed as quantum trajectories ([chapter 10](10_trajectories/README.md)), with a statistical error of <!--v:c10_sem-->2<!--/v--> percent and a numerical accuracy of about <!--v:c10_num-->3<!--/v--> percent, and with <!--v:c10_clock-->86<!--/v--> percent of the atoms in the clock pair. That is <!--v:cloud_factor-->3.5<!--/v--> times the value for one atom on the axis. The cloud counts the <!--v:c9_kept-->51.7<!--/v--> percent of the thermal distribution that stays bound inside the core, and <!--v:c10_trapped-->97.9<!--/v--> percent of these atoms are still trapped after 10 ms ([which atoms](docs/LIMITATIONS.md#the-cloud-of-chapters-8-to-10)). Engineering the guided light is therefore the next step of the design (Part V).
* **The magnetic field is a choice of engineering** ([Design choices](DESIGN.md#two-field-configurations)). Near zero field, at <!--v:track_B_low-->52<!--/v--> to <!--v:track_B_high-->59<!--/v--> mG along the fiber, a second Λ system cools as well and ⟨n⟩ is lowest, but <!--v:noise_clause-->a quasi-static field noise of 14 mG rms along each axis, at fixed laser frequencies, doubles ⟨n⟩<!--/v-->. At <!--v:hf_B-->+30.0 G<!--/v-->, where μ_B B ≈ ħΔ, the Zeeman shifts bring the weak probe within about Δ/3 of the transitions out of the F = 1 sublevels into which the atoms leak, so that the cooling light itself returns them to the clock pair about ten times faster than at 1 G ([why](00_theory/README.md#023-the-optimum-at-high-field), [the analysis](07_f1_interference/README.md#the-optimum-at-high-field)). There ⟨n⟩ = <!--v:hf_n10-->8.2 × 10⁻³<!--/v-->, <!--v:hf_factor-->1.58<!--/v--> times higher, and it rises by 10 percent only when the field moves by <!--v:hf_axial10-->0.6<!--/v--> G. With the tones held, the high field is the better choice when the quasi-static field noise exceeds about <!--v:hf_cross-->12 mG rms along each axis<!--/v-->.
* **The guided mode is the strongest assumption.** The trap depth, the axial frequency and every Rabi frequency follow from the mode, which the model takes as the fundamental mode of the core, of 1/e² radius 19 µm. In a 50 cm test fiber outside vacuum, at 96 to 97 percent transmission, the guided 1064 nm light is closer to a flat-topped hexagonal profile than to a Gaussian (Fig. 6). The first measurement, the axial trap frequency, tests the assumed mode ([From prediction to measurement](docs/MEASUREMENT.md)).

## The refinements, chapter by chapter

The chapters are grouped in six parts. <!--v:done_count-->Eleven<!--/v--> chapters, 0 to 10, are done, and the <!--v:planned_count-->twenty-two<!--/v--> of Parts IV to VI are planned, each with a page that states its question and its plan. Each part starts from the model at the end of the part before it, except Parts V and VI, which branch independently from Part IV. Each chapter adds one physical effect or one change of the apparatus and optimizes the settings again. The tables give ⟨n⟩ after 10 ms from the initial temperature of 200/30 µK (radial/axial), at the optimum of each chapter, and 1 − P₀, the population outside the axial ground level there, both to two significant figures. Up to chapter 7 one atom sits on the fiber axis, and chapters 1 to 7 are also optimized from 100/15 and 400/60 µK. Chapters 8 to 10 give means over the cloud, chapter 10 at the settings of chapter 9, which its search kept.

<!-- begin chapters -->
### Part I. EIT cooling of one atom on the fiber axis

*From the closed forms of a three-level atom to the sixteen D1 sublevels, driven by the tones of one laser, in the field and the lattice light.*

| | chapter | ⟨n⟩ after 10 ms | 1 − P₀ | initial temperatures |
|--:|:--|--:|--:|:--|
| 0 | [EIT cooling theory](00_theory/README.md) |  |  |  |
| 1 | [Three-level model](01_three_level/README.md) | 1.0 × 10⁻⁴ | 7.7 × 10⁻⁵ | 100/15, 200/30, 400/60 µK |
| 2 | [Lattice-site motion](02_lattice_motion/README.md) | 8.3 × 10⁻⁴ | 5.6 × 10⁻⁴ | 100/15, 200/30, 400/60 µK |
| 3 | [D1 manifold](03_d1_manifold/README.md) | 1.7 × 10⁻³ | 1.3 × 10⁻³ | 100/15, 200/30, 400/60 µK |
| 4 | [Single-laser tone generation](04_eom_aom/README.md) | 3.3 × 10⁻² | 2.2 × 10⁻² | 100/15, 200/30, 400/60 µK |
| 5 | [Zeeman and Stark shifts](05_stark_zeeman/README.md) | 2.5 × 10⁻² | 1.8 × 10⁻² | 100/15, 200/30, 400/60 µK |

### Part II. Dark states and the magnetic field

*From chapter 5, the magnetic field becomes a setting, and the second Λ system and the paths through F′ = 1 are kept coherent.*

| | chapter | ⟨n⟩ after 10 ms | 1 − P₀ | initial temperatures |
|--:|:--|--:|--:|:--|
| 6 | [Second dark resonance](06_second_dark_state/README.md) | 5.0 × 10⁻³ | 4.5 × 10⁻³ | 100/15, 200/30, 400/60 µK |
| 7 | [F′ = 1 interference](07_f1_interference/README.md) | 5.2 × 10⁻³ | 4.7 × 10⁻³ | 100/15, 200/30, 400/60 µK |

### Part III. A thermal cloud in the core

*From Part II, the atoms spread across the core, where the lattice is shallower and the cooling light weaker.*

| | chapter | ⟨n⟩ after 10 ms | 1 − P₀ | initial temperatures |
|--:|:--|--:|--:|:--|
| 8 | [Frozen three-dimensional cloud](08_cloud/README.md) | 1.0 × 10⁻¹ | 7.1 × 10⁻² | 200/30 µK |
| 9 | [Radial motion](09_radial_motion/README.md) | 2.9 × 10⁻² | 2.1 × 10⁻² | 200/30 µK |
| 10 | [Quantum trajectories](10_trajectories/README.md) | 1.8 × 10⁻² | 1.5 × 10⁻² | 200/30 µK |

### Part IV. The model completed

*From chapter 10, the reference design: the physics that every later number depends on.*

| | chapter |
|--:|:--|
| 11 | [Anti-trapped excited state](planned/11_anti_trapped_excited_state.md) |
| 12 | [Interference of the decay channels](planned/12_decay_interference.md) |
| 13 | [Optical pumping with the cooling](planned/13_optical_pumping.md) |
| 14 | [The other sidebands of the EOM](planned/14_modulator_sidebands.md) |
| 15 | [Photon scattering from the lattice](planned/15_lattice_scattering.md) |

### Part V. Engineering the light and the trap

*In the cloud ⟨n⟩ after 10 ms is 3.5 times that of one atom on the axis, because the light varies across the core. Each variant changes one element of the apparatus against a stated base in Part IV: first the profile, the tones and the polarization of the cooling light, then the trap.*

| | chapter |
|--:|:--|
| 16 | [The measured guided mode](planned/16_measured_mode.md) |
| 17 | [Flat profile of one cooling beam](planned/17_flat_one_beam.md) |
| 18 | [Flat profiles of both cooling beams](planned/18_flat_both_beams.md) |
| 19 | [Flat lattice](planned/19_flat_lattice.md) |
| 20 | [Two tones on the AOM](planned/20_two_aom_tones.md) |
| 21 | [Elliptical polarization](planned/21_elliptical_polarization.md) |
| 22 | [Probe and control separated by a fiber Bragg grating](planned/22_bragg_grating.md) |
| 23 | [Fiber with a 10 µm mode](planned/23_fiber_10um.md) |
| 24 | [Lattice of 1 W per beam](planned/24_lattice_1w.md) |
| 25 | [Lattice in the LP02 mode](planned/25_lattice_lp02.md) |
| 26 | [Shorter lattice wavelength](planned/26_shorter_lattice_wavelength.md) |

### Part VI. Other cooling schemes, and the step after the cooling

*Each scheme is optimized with its own settings in the same apparatus, from Part IV, and compared with the clock scheme. Delta-kick cooling then narrows the axial momentum of the atoms released along the fiber.*

| | chapter |
|--:|:--|
| 27 | [Transverse stretched Λ system](planned/27_transverse_stretched.md) |
| 28 | [Stretched states and swapped roles](planned/28_stretched_swapped.md) |
| 29 | [Raman and degenerate Raman sideband cooling](planned/29_raman_sideband.md) |
| 30 | [The D2 line, ⁸⁵Rb and Cs](planned/30_d2_rb85_cs.md) |
| 31 | [Delta-kick cooling](planned/31_delta_kick.md) |
| 32 | [Comparison with free space and with other fiber experiments](planned/32_comparisons.md) |
<!-- end chapters -->

Radial cooling with the LP11 and LP21 modes of the fiber is studied in the author's research group, and is not part of this study.

![⟨n⟩ after 10 ms through the chapters](images/headline.png)

*__Fig. 3. What each refinement costs, and what optimizing again recovers.__ ⟨n⟩ after 10 ms from 200/30 µK at the optimum of each chapter (filled circles) and at the optimum of the previous chapter in the model of the chapter (open squares). The arrow and its factor give the gain from optimizing again, and the step from a filled circle to the next open square the cost of the refinement at fixed settings.*

The settings at every optimum, and the three descriptions of the cloud in chapters 8 to 10 compared: [The optimum through the chapters](docs/CHAPTERS.md). New readers begin with [`START_HERE.md`](START_HERE.md).

## Apparatus

The atoms are cooled in a magneto-optical trap and a molasses, then loaded into the 1064 nm lattice above the fiber tip and trapped there. The moving lattice is to carry them into the hollow core, a transport that is under test. The author operates this apparatus and built the microscope that images the end face of the fiber for the alignment of the launch.

![The loading of the atoms and the path of the cooling light](images/setup.png)

*__Fig. 4. The loading of the atoms and the path of the cooling light.__ (a) The molasses (radius 1.5 mm, temperature assumed) above the fiber tip and the lattice beams (shaded cone, 1/e² radius w(z)) along which the moving lattice is to carry the atoms into the core, to scale. (b) The 795 nm light. The forward beam carries the carrier and the upper sideband of a fiber electro-optic modulator. After a double pass through an acousto-optic modulator and a quarter-wave plate, a fraction R of its power returns. (c) The end face of the fiber under the author's microscope, as in Fig. 5b, with the dimensions of the fiber and the 1/e² diameter of the mode that the model assumes. Image: M. Dondi.*

![The fiber face and the guided light under the author's microscope](images/apparatus/fiber_face.png)

*__Fig. 5. The fiber face under the author's microscope.__ (a) 1064 nm light guided in the hollow core of the 50 cm test fiber of Fig. 6, with the kagome region lit around it, the brightest part in the false colors of the camera. (b) The whole end face, with the cladding and the kagome region. (c) The core, lit by LED light coupled into the far end of the fiber at about 20°, which shows the negative-curvature contour of the core and the kagome cells, with fringes of this imaging arrangement. The author built the microscope to align the launch of the light into the core. The circle inscribed in the core is (49 ± 1) µm in diameter. Images: M. Dondi.*

The beam of the 1064 nm fiber laser (IPG Photonics) changes its waist and divergence with the pump current, and so with the output power. The author used this dependence as a fine-tuning knob of the mode matching into the fiber. In a 50 cm test fiber outside vacuum the transmission reached 96 to 97 percent at 6.5 W, and was slightly lower at 10 W, where the flat top of the guided light is narrower, of inscribed radius <!--v:mode10_r90-->8.4<!--/v--> µm at 90 percent of its height against <!--v:mode_r90-->10.0<!--/v--> µm ([both profiles](docs/APPARATUS.md#the-profile-of-the-guided-light)).

![The guided 1064 nm light in three dimensions, with a Gaussian and a flat-topped hexagonal fit](images/apparatus/profiles/6.5W__20_3d.png)

*__Fig. 6. The guided 1064 nm light at 96 to 97 percent transmission, against a Gaussian and a flat-topped hexagonal mode.__ (a) <!--v:mode_photo-->a photograph at 6.5 W<!--/v--> in the 50 cm test fiber, freed of its interference fringes, as a surface in the colors of its intensity. (b) Its lines of constant intensity at 0.1, 0.5 and 0.9 of the peak, beside those of the fits by (c) a two-dimensional Gaussian and (d) a flat-topped regular hexagon whose edge falls as a logistic function, of size r₀ = <!--v:mode_r0-->15.5<!--/v--> µm and edge width s = <!--v:mode_s-->2.5<!--/v--> µm. The hexagon leaves an rms residual of <!--v:mode_rms_f-->7.4<!--/v--> percent of the peak and the Gaussian <!--v:mode_rms_g-->9.5<!--/v--> percent ([the fits along six cuts](docs/APPARATUS.md#the-profile-of-the-guided-light)). Image: M. Dondi.*

<img src="images/apparatus/mot_chamber_viewport.jpg" alt="The magneto-optical trap in the vacuum chamber, seen through a viewport" width="340">

*__Fig. 7. The magneto-optical trap, through a viewport of the vacuum chamber.__ The photograph shows the ⁸⁷Rb fluorescence in the chamber and the magneto-optical trap (MOT), light scattered on the viewports, and the back-reflection mirror, which is the large bright spot above the MOT. The author operates this MOT, from which the atoms are loaded into the lattice. Image: M. Dondi.*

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

The author thanks Francesco Minardi for PhD supervision and scientific discussions.

## Citation

Cite the version used, through [`CITATION.cff`](CITATION.cff) or the [releases](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/releases). [`CHANGELOG.md`](CHANGELOG.md) lists what each version contains.

michelangelo.dondi@unibo.it · [ORCID 0009-0006-9050-2881](https://orcid.org/0009-0006-9050-2881)

## Related work

Two other public works by the same author:

- [Rb-5S-6S-analysis](https://github.com/MichelangeloDondi/Rb-5S-6S-analysis): two-photon spectroscopy of the rubidium 5S→6S line at 993 nm, with the line built atom by atom and a digital twin of the experiment.
- [twinfit](https://github.com/MichelangeloDondi/twinfit): a Python package that compares a joint fit's residuals with those of its digital twin to locate what the model is missing, with a study of a Rydberg probe atom.

## License

MIT, see [`LICENSE`](LICENSE).
