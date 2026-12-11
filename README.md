# Ground-state cooling of atoms in a hollow-core fiber

[![tests](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/actions/workflows/tests.yml/badge.svg)](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/actions/workflows/tests.yml) [![release](https://img.shields.io/github/v/release/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling)](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/releases) ![Python 3.12](https://img.shields.io/badge/python-3.12-blue) [![license: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

Cold atoms inside a hollow-core photonic crystal fiber (HCPCF) share one guided mode with the light over millimeters, without any cavity. The fiber thus becomes a compact platform for light-matter interfaces, quantum memories and the nodes of quantum networks. It also hosts atom interferometers, in which the guided light splits and recombines the atomic wave packets [[Xin 2018](#references)]. All of these applications gain when the motion of the atoms along the fiber is in its ground state. Interferometry gains further when delta-kick cooling then narrows the momentum of the released atoms ([Applications](docs/APPLICATIONS.md), [the planned chapter](planned/31_delta_kick.md)). Here I design the schemes that bring the atoms to this ground state, starting from atoms precooled in three dimensions and held in an optical lattice inside the fiber. For each scheme I look for the best settings and weigh what it gains against what it costs. Once the apparatus is complete, the same simulations will become a digital twin of the experiment.

![EIT cooling of an atom in a fiber lattice](images/concept.png)

*__Fig. 1. EIT cooling of an atom in the fiber lattice.__ (a) The control (+z, σ⁻), the probe (−z, σ⁺) and the field B in the fiber lattice. (b) The excitation spectrum at the optimum of chapter <!--v:concept_chapter-->7<!--/v-->: a dark carrier, and a narrow peak on the red sideband. (c) The mean axial occupation ⟨n⟩ there, from the initial temperature of 200 µK radially and 30 µK axially. The dashed line is its stationary value.*

To our knowledge, only the group of S.-Y. Lan, in Singapore and now in Taipei, has reported cooling measured inside a hollow-core fiber: Raman sideband cooling of the axial motion of ⁸⁵Rb in an 821 nm lattice, from ⟨n⟩ = 3.3 to 0.25 in 120 cycles of pulses [[Leong 2020](#references)], and gray molasses with delta-kick cooling of the radial motion to 1.1 µK, which improved the sensitivity of their fiber atom interferometer by three orders of magnitude [[Wang 2022](#references)]. This study designs for the fiber a scheme that has not been used there, continuous cooling by electromagnetically induced transparency (EIT), with which the same group formed a quantum gas in a free-space lattice after 10 ms of cooling [[Xin 2025](#references)].

The scheme studied first is EIT sideband cooling of ⁸⁷Rb in a 1064 nm lattice, on the D1 line, in the Λ system of the clock states |F = 1, m_F = −1⟩ and |F = 2, m_F = +1⟩, with the magnetic field along the fiber (Fig. 1). Its probe and control travel along the fiber in opposite directions, so that the momentum they exchange with an atom lies along the axis, and the scheme cools the axial motion only. In our group we also study radial cooling with the LP11 and LP21 modes of the fiber, which in its simplest schemes still does not cool all three directions together, and two ways to improve the axial cooling of a cloud: a lattice in the LP02 mode, whose narrower central lobe holds the atoms where the cooling light varies little ([the planned chapter](planned/25_lattice_lp02.md)), and the flat-topped profiles of the guided light that we observed at 96 to 97 percent transmission (Fig. 6), which make the lattice and the cooling light nearly uniform across the core ([the planned chapters](planned/README.md)). Each element of the first scheme was chosen among alternatives, which the [Design choices](DESIGN.md) compare in detail:

* **Cooling scheme.** EIT cooling is continuous: one setting cools every occupied level at once, at a rate that grows with n. At the optimum of chapter 7, found at 200/30 µK, an atom on the axis that starts from ⟨n⟩ = <!--v:transfer_nc-->0.63<!--/v--> or <!--v:transfer_nh-->3.97<!--/v--> still reaches <!--v:transfer_c-->4.8 × 10⁻³<!--/v--> or <!--v:transfer_h-->6.3 × 10⁻³<!--/v--> after 10 ms. Pulsed Raman sideband cooling must instead adapt its pulses as the cloud cools, and degenerate Raman sideband cooling is resonant only where the Zeeman splitting equals the axial frequency, which falls with n in the anharmonic site. EIT cooling should therefore be the more robust to the axial temperature of the cloud. Across the core, which a radially warmer cloud explores farther, its resonance follows the red sideband only in part, and the comparison with Raman sideband cooling is left to [the planned chapter](planned/29_raman_sideband.md), which computes both its forms in the same apparatus. Two or three radio-frequency tones on the AOM give probes at several two-photon detunings, each resonant at another radius, and would widen the region that cools nearly as the axis does, for EIT and for Raman sideband cooling alike. Their beat modulates the backward beam in time without forming a standing wave, and its other effects are computed in [the next chapter](planned/11_two_aom_tones.md). Raman sideband cooling, in turn, detunes its beams by gigahertz from resonance, and it has already cooled atoms in a fiber.
* **Transition.** The excited level of D2 has four hyperfine levels, 72 to 267 MHz apart, its transition F = 2 → F′ = 3 scatters from every atom in F = 2, and the lattice light splits its sublevels through a tensor light shift. That of D1 has two, 817 MHz apart, and none of these effects, at the cost of half the line strength of D2 and of a second path through F′ = 1, which leaves no exact dark state ([chapter 7](07_f1_interference/README.md)).
* **Isotope.** ⁸⁵Rb is the more abundant isotope and the one cooled in a fiber so far. The ground hyperfine splitting of ⁸⁷Rb, 6.8 GHz against 3.0 GHz, keeps every tone more than twice as far from the other hyperfine level, whose couplings already give half of the scattering of the dark state, and its 8 ground sublevels against 12 leave fewer ways to leak. ⁸⁵Rb would make the light simpler instead. Its 3.0 GHz splitting is within reach of a combination of acousto-optic modulators. The powers of the tones would no longer be tied together by the index of one electro-optic modulator, and the light would carry none of its unused orders. The backward tones could be launched into the far end of the fiber, with no back-reflection and no limit from its efficiency. The two directions would differ in frequency by construction, with no 795 nm standing wave to avoid. The apparatus traps ⁸⁷Rb, for its larger splitting and its clock states, and keeps the electro-optic modulator ([Design choices](DESIGN.md#isotope)).
* **Lattice wavelength.** A shorter wavelength still red-detuned from the D1 transition would give a deeper site per unit power and a higher axial frequency. This would provide a smaller Lamb–Dicke parameter, at the cost of more scattering and larger differential light shifts. 1064 nm lies far to the red of both D lines, where the lattice light scatters little and shifts the two clock states nearly alike. 1064 nm is a wavelength with relatively cheap, narrow-linewidth multi-watt laser sources, which the fiber guides with little loss ([the planned chapter](planned/26_shorter_lattice_wavelength.md)).
* **Ground states.** A stretched pair, through |F′ = 2, m_F′ = +2⟩, has a single excited state and an exact dark state, but its two-photon resonance moves by 1.40 or 2.10 kHz/mG in a field. That of the clock pair moves by 2.8 Hz/mG near zero field, five hundred times less, and the clock pair is the qubit that a memory in the fiber would use, so that the atoms are cooled in the states in which they will be used.

![The path of the cooling light and the loading of the atoms](images/setup.png)

*__Fig. 2. The path of the cooling light and the loading of the atoms.__ (a) The optics, not to scale. The isolator protects the laser from the light returning through the fiber, and the dichroic mirrors send the two 1064 nm lattice beams into both ends of the fiber, where they form the lattice of period 532 nm that holds the atoms, and pass the 795 nm light. The arrowheads give the direction of each beam. The forward beam carries the carrier and the upper sideband of a fiber electro-optic modulator, the control and the F = 1 repumper. After a double pass through an acousto-optic modulator and a quarter-wave plate, a fraction R of its power returns, shifted by f_A: its carrier is the F = 2 repumper and its upper sideband the probe ([how the modulators work](docs/MODULATORS.md)). The modulator deflects the beam by the angle θ, and the quarter-wave plate and the mirror stand perpendicular to the deflected beam, so that the light returns along itself. Between the modulator and the mirror the light has passed the modulator once, so that its carrier and its sideband, each shifted by f_A/2, have the same two frequencies on the way to the mirror and back, drawn in two colors of their own. (b) The molasses above the fiber tip, about 3 to 4 mm across and at a measured temperature of about 4 µK, and the lattice beams along which the moving lattice is to carry the atoms into the core, to scale, with the same unit length on both axes. The opacity of the red light is proportional to the depth of the lattice integrated along the line of sight, which above the tip falls as the inverse of the radius of the beams. On the axis the depth falls from about <!--v:depth_tip-->500<!--/v--> µK inside the fiber and at its tip to about <!--v:depth_load-->10<!--/v--> µK at the molasses. The lattice itself, of period 532 nm, is too fine for this scale, and the zoom shows its depth 0.5 mm above the tip in a plane through the axis, with both directions at the same scale: sheets of light 532 nm apart with a 1/e² radius of 21 µm, which hold the atoms. The two beams have equal power and share the mode of the fiber, so that they form a standing wave whose depth is sinusoidal along the axis and whose sheets follow the wavefronts of the beams, bent toward the tip by r²/2R, 0.08 µm at the 1/e² radius for the radius of curvature R = 2.8 mm at that height. (c) The spectra of the two beams at the optimum of chapter 7, as a scanning Fabry-Perot interferometer with a resolution of 20 MHz would record them: each order appears with the Lorentzian profile of the instrument, whose wings fall as the inverse square of the distance from the line, while the model treats each order as a single frequency. The orders of the modulator that the model omits are in gray. (d) The end face of the fiber under my microscope, with its dimensions and the 1/e² diameter of the mode that the model assumes. It agrees well with an image of the cross section that the manufacturer of the fiber sent us.*

The last two choices set the field and the optics of Fig. 2a:

* **Magnetic field direction.** With the field along the fiber, the guided light, transverse to the fiber, can be purely σ⁺ or σ⁻ about the field, with no π light to open transitions out of the dark state. A field across the fiber offers a π leg and suits a stretched pair, but every Λ system then moves with the field by 0.70 to 2.10 kHz/mG, several share the excited sublevels, and the transverse coils must be homogeneous over the fiber ([Design choices](DESIGN.md#a-field-across-the-fiber)).
* **Frequency generation.** The scheme needs the counter-propagating probe and control and repumpers for the sublevels into which the atoms leak. Here one laser makes them all. The forward beam carries the carrier and the +1 sideband of a fiber electro-optic modulator (EOM), the control and the F = 1 repumper. After a double pass through an acousto-optic modulator (AOM) and a quarter-wave plate, part of it returns along the fiber, shifted by the AOM: its carrier is the F = 2 repumper and its sideband the probe (Fig. 2a). Two frequencies in two directions make the four tones of the scheme, phase coherent by construction. No second laser is locked to the first, and no fiber Bragg grating has to separate the probe from the control or be stabilized. The modulator also makes its lower first-order and its second-order sidebands, tones that the model omits ([Design choices](DESIGN.md#sidebands-of-the-electro-optic-modulator)). The light returns with the opposite circular polarization and at other frequencies, so that it forms no standing wave with the forward beam: with the same polarization and no shift, each tone would form one of period 398 nm, incommensurate with the 532 nm period of the lattice. At the optimum the F = 1 repumper lies far from its transitions and repumps nothing, but as the upper sideband of the forward beam it cannot be removed, and it scatters from the dark state more than any other tone (chapter 7). The cost of the scheme is that the two modulators and the back-reflection tie the powers and frequencies of the tones together ([how the modulators work](docs/MODULATORS.md), [chapter 4](04_eom_aom/README.md), [Design choices](DESIGN.md#back-reflection-and-the-acousto-optic-frequency-shift)).

The depth of the lattice can also trade atoms for a lower final occupation. Lowered before the cooling, it releases the atoms of highest radial energy, which sample the light far from the axis, where the cooling is weakest, and raised again adiabatically, it confines the atoms that stay. This filters the atoms by energy, as an evaporation would, but without rethermalization: the atoms are treated as independent, since even two atoms in one lattice site would collide elastically on average only once every 0.1 to 0.3 s, more than ten times the 10 ms of the cooling, and the light-assisted collisions that the cooling light could drive between them are not modeled ([Design choices](DESIGN.md#atom-number-and-final-occupation)).

The model is refined one physical effect at a time, from a three-level atom to quantum trajectories of a thermal cloud, and each chapter optimizes the laboratory settings again for the mean axial occupation ⟨n⟩ after 10 ms of cooling. The planned chapters complete the model, engineer the guided light and the trap, and compare the other schemes ([the chapters](#the-refinements-chapter-by-chapter)).

**Status.** Every cooling number here is computed, and no atoms have yet been cooled in the fiber. The atoms are loaded into the lattice above the fiber tip and trapped there (Fig. 3), and their transport into the core is under test.

![⁸⁷Rb atoms trapped in the 1064 nm lattice above the fiber tip](images/apparatus/atoms_in_lattice_40ms.png)

*__Fig. 3. ⁸⁷Rb atoms trapped in the 1064 nm lattice above the fiber tip.__ The atoms 40 ms after their loading into the lattice, with the background subtracted: they form the bright column along the lattice beams. The axes count the pixels of the camera, each drawn about four times taller than wide, and the color scale gives the signal in the units of the camera. Image courtesy of L. Razzai and F. Nasoni, University of Bologna.*

## What the study finds

* **Predicted ground-state cooling with one laser, an EOM and an AOM.** For one atom on the fiber axis, the full D1 model, with the tones of one laser, the Zeeman and Stark shifts and both coherent Λ systems, cools from ⟨n⟩ = <!--v:concept_nstart-->1.68<!--/v--> to <!--v:concept_n10-->5.2 × 10⁻³<!--/v--> in 10 ms, with <!--v:concept_clock-->83<!--/v--> percent of the atoms in the clock pair ([chapter <!--v:concept_chapter-->7<!--/v-->](07_f1_interference/README.md)).
* **The light across the core sets the result for a cloud.** Off the axis the lattice is shallower and the cooling light weaker, so that the narrow resonance leaves the red sideband. Frozen across the core, a cloud at 200 µK radially and 30 µK axially reaches ⟨n⟩ = <!--v:c8_prev-->1.1<!--/v--> at the settings of one atom on the axis, and <!--v:c8_n10-->1.0 × 10⁻¹<!--/v--> at its own optimum ([chapter 8](08_cloud/README.md)). Atoms moving on their radial orbits sample the light along them and reach ⟨n⟩ = <!--v:c10_n10-->1.8 × 10⁻²<!--/v-->, followed as quantum trajectories ([chapter 10](10_trajectories/README.md)), with a statistical error of <!--v:c10_sem-->2<!--/v--> percent and a numerical accuracy of about <!--v:c10_num-->3<!--/v--> percent, and with <!--v:c10_clock-->86<!--/v--> percent of the atoms in the clock pair. That is <!--v:cloud_factor-->3.5<!--/v--> times the value for one atom on the axis. The cloud counts the <!--v:c9_kept-->51.7<!--/v--> percent of the thermal distribution that stays bound inside the core, and <!--v:c10_trapped-->97.9<!--/v--> percent of these atoms are still trapped after 10 ms ([which atoms](docs/LIMITATIONS.md#the-cloud-of-chapters-8-to-10)). Engineering the guided light is therefore the next step of the design (Part V).
* **The magnetic field along the fiber has two optima, and the choice between them is one of engineering** ([the analysis](07_f1_interference/README.md#the-optimum-at-high-field), [Design choices](DESIGN.md#two-field-configurations)). Two thirds of the photons that the clock pair scatters leave the atom outside it, uncooled. Near zero field, at <!--v:track_B_low-->52<!--/v--> to <!--v:track_B_high-->59<!--/v--> mG, a second Λ system cools these atoms where they land and ⟨n⟩ is lowest, but <!--v:noise_clause-->a quasi-static field noise of 14 mG rms along each axis, at fixed laser frequencies, doubles ⟨n⟩<!--/v-->. At <!--v:hf_B-->+30.0 G<!--/v-->, where the Zeeman energy μ_B B equals the detuning ħΔ of the probe and the control, the Zeeman shifts bring the tones near the transitions out of the sublevels into which the atoms leak, and the cooling light itself returns them to the clock pair ([why](00_theory/README.md#023-the-optimum-at-high-field)). There ⟨n⟩ = <!--v:hf_n10-->8.2 × 10⁻³<!--/v-->, <!--v:hf_factor-->1.58<!--/v--> times higher, but it rises by 10 percent only when the field moves by <!--v:hf_axial10-->0.6<!--/v--> G. With the tones held, the high field is the better choice when the quasi-static field noise exceeds about <!--v:hf_cross-->12 mG rms along each axis<!--/v-->.
* **The guided mode is the strongest assumption.** The trap depth, the axial frequency and every Rabi frequency follow from the mode, which the model takes as the fundamental mode of the core, of 1/e² radius 19 µm. In a 50 cm test fiber outside vacuum, at 96 to 97 percent transmission, the guided 1064 nm light is closer to a flat-topped hexagonal profile with rounded corners than to a Gaussian (Fig. 6). The first measurement, the axial trap frequency, tests the assumed mode ([From prediction to measurement](docs/MEASUREMENT.md)).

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

### Part IV. Two tones on the AOM, and the model completed

*From chapter 10, the reference design: first two or three radio-frequency tones on the acousto-optic modulator, which may recover part of what the cloud loses against one atom on the axis, then the physics that every later number depends on.*

| | chapter |
|--:|:--|
| 11 | [Two tones on the AOM](planned/11_two_aom_tones.md) |
| 12 | [Anti-trapped excited state](planned/12_anti_trapped_excited_state.md) |
| 13 | [Interference of the decay channels](planned/13_decay_interference.md) |
| 14 | [Optical pumping with the cooling](planned/14_optical_pumping.md) |
| 15 | [The other sidebands of the EOM](planned/15_modulator_sidebands.md) |
| 16 | [Photon scattering from the lattice](planned/16_lattice_scattering.md) |

### Part V. Engineering the light and the trap

*In the cloud ⟨n⟩ after 10 ms is 3.5 times that of one atom on the axis, because the light varies across the core. Each variant changes one element of the apparatus against a stated base in Part IV: first the profile and the polarization of the cooling light, then the trap.*

| | chapter |
|--:|:--|
| 17 | [The measured guided mode](planned/17_measured_mode.md) |
| 18 | [Flat profile of one cooling beam](planned/18_flat_one_beam.md) |
| 19 | [Flat profiles of both cooling beams](planned/19_flat_both_beams.md) |
| 20 | [Flat lattice](planned/20_flat_lattice.md) |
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

![⟨n⟩ after 10 ms through the chapters](images/headline.png)

*__Fig. 4. What each refinement costs, and what optimizing again recovers.__ ⟨n⟩ after 10 ms from 200/30 µK at the optimum of each chapter (filled circles) and at the optimum of the previous chapter in the model of the chapter (open squares). The arrow and its factor give the gain from optimizing again, and the step from a filled circle to the next open square the cost of the refinement at fixed settings. In chapter 10 the search keeps the settings of chapter 9, so that its two values are independent runs of the quantum trajectories at the same settings, within their statistical errors.*

The settings at every optimum, and the three descriptions of the cloud in chapters 8 to 10 compared: [The optimum through the chapters](docs/CHAPTERS.md). New readers begin with [`START_HERE.md`](START_HERE.md).

## Apparatus

The atoms are cooled in a magneto-optical trap and a molasses, then loaded into the 1064 nm lattice above the fiber tip and trapped there (Figs. 2b and 3). The moving lattice is to carry them into the hollow core, a transport that is under test. I operate this apparatus, and I built the microscope that images the end face of the fiber for the alignment of the launch (Fig. 2d).

![The fiber face, under my microscope and a second camera](images/apparatus/fiber_face.png)

*__Fig. 5. The fiber face.__ (a) 1064 nm light guided in the hollow core of the 50 cm test fiber of Fig. 6, with the kagome region lit around it, the brightest part in the false colors of the camera, under my microscope. (b) The core of the same fiber, which I photographed with a second camera, with the guided 1064 nm light in the core and the kagome cells lit by LED light coupled into the far end of the fiber at about 20°. I removed the camera's interference fringes within the core, the only place where they stand out of the noise, reduced the noise with an edge-preserving filter that keeps the rings drawn by the dust specks, divided out the uneven LED illumination, and show the intensity in false colors through a tone curve that lifts the dark kagome cells ([the processing](docs/APPARATUS.md#the-core-of-the-test-fiber-under-a-second-camera)). (c) The core under my microscope, lit by the same LED light, which shows the negative-curvature contour of the core and the kagome cells. I built the microscope to align the launch of the light into the core. The scales of (b) and (c) come from the circle inscribed in the core, (49 ± 1) µm in diameter. On these images the kagome region measures 126 to 128 µm across, and the guided light has a second-moment radius of 18.7 µm over 31 frames. The mode of the model has a second-moment radius of 17.2 µm and a 1/e² radius of 19 µm, so the measured light is about 9 percent wider, with a profile flatter than a Gaussian.*

The beam of the 1064 nm fiber laser (IPG Photonics) changes its waist and divergence with the pump current, and so with the output power. I used this dependence as a fine-tuning knob of the mode matching into the fiber. In a 50 cm test fiber outside vacuum the transmission reached 96 to 97 percent at 6.5 W, and was slightly lower at 10 W, where the flat top of the guided light is narrower, of inscribed radius <!--v:mode10_r90-->8.7<!--/v--> µm at 90 percent of its height against <!--v:mode_r90-->10.3<!--/v--> µm (Figs. 6 to 9, [both profiles](docs/APPARATUS.md#the-profile-of-the-guided-light)).

![The guided 1064 nm light, against a Gaussian and a rounded hexagonal mode, with the residuals of both fits](images/apparatus/profiles/6.5W__20_3d.png)

*__Fig. 6. The guided 1064 nm light at 96 to 97 percent transmission, against a Gaussian and a flat-topped hexagonal mode with rounded corners.__ (a) <!--v:mode_photo-->a photograph at 6.5 W<!--/v--> in the 50 cm test fiber, freed of its interference fringes, in the false colors in which the camera saved it, in units of its peak, centered on the center of the hexagonal fit over the largest square within the frame. (b) Its lines of constant intensity at 0.1, 0.5 and 0.9 of the peak, beside those of the two fits. (c) The photograph as a surface in the colors of (a). (d) The fit by a two-dimensional Gaussian and (e) by a flat-topped regular hexagon with rounded corners whose edge falls as a logistic function, of size r₀ = <!--v:mode_r0-->15.9<!--/v--> µm, edge width s = <!--v:mode_s-->2.5<!--/v--> µm and corner radius ρ = (11.7 ± 3.1) µm at half its height. (f, g) The photograph minus each fit, on one height and color scale. The rounded hexagon leaves an rms residual of <!--v:mode_rms_f-->7.1<!--/v--> percent of the peak, 7.4 percent with sharp corners, and the Gaussian <!--v:mode_rms_g-->9.5<!--/v--> percent ([the fits along six cuts](docs/APPARATUS.md#the-profile-of-the-guided-light)).*

![The profile of the guided light at 6.5 W along six cuts](images/apparatus/profiles/6.5W__20.png)

*__Fig. 7. The guided light at 6.5 W along six cuts.__ (a) The photograph of Fig. 6 with the rounded hexagons of the fit at 90 and 10 percent of its height and the six cuts. (b, c) The residuals of the Gaussian and of the hexagonal fit, in percent of the peak. (d to i) The intensity along each cut with the sections of both fits, and under each the residuals of both.*

![The guided light at 10 W in three dimensions](images/apparatus/profiles/10W__3_3d.png)

*__Fig. 8. The guided light at 10 W, against a Gaussian and a flat-topped hexagonal mode with rounded corners.__ As Fig. 6, for <!--v:mode10_photo-->a photograph at 10 W<!--/v--> in the same fiber.*

![The profile of the guided light at 10 W along six cuts](images/apparatus/profiles/10W__3.png)

*__Fig. 9. The guided light at 10 W along six cuts.__ As Fig. 7.*

<img src="images/apparatus/mot_chamber_viewport.jpg" alt="The magneto-optical trap in the vacuum chamber, seen through a viewport" width="340">

*__Fig. 10. The magneto-optical trap, through a viewport of the vacuum chamber.__ The photograph shows the ⁸⁷Rb fluorescence in the chamber and the magneto-optical trap (MOT), light scattered on the viewports, and the back-reflection mirror, which is the large bright spot above the MOT. I operate this MOT, from which the atoms are loaded into the lattice.*

The lattice, the loading and the guided mode that the model assumes, the strongest assumption of the study, are described in [The apparatus and the guided mode](docs/APPARATUS.md).

## The model, its limits and its reproduction

* **The model:** [Approximations and initial temperatures](docs/APPROXIMATIONS.md), and the [Design choices](DESIGN.md) behind the settings.
* **The modulators:** [How one laser gives four tones](docs/MODULATORS.md), the electro-optic and the acousto-optic modulator explained from the start.
* **Limitations:** [Known limitations](docs/LIMITATIONS.md), with the effect of each where it has been computed.
* **Measurements:** [From prediction to measurement](docs/MEASUREMENT.md), the measurement that tests each prediction.
* **Applications:** [Cold atoms in a hollow-core fiber](docs/APPLICATIONS.md), and what axial ground-state cooling gives them.
* **Reproduction:** `.venv/bin/python run_checks.py` runs every check, and [Reproduction](docs/REPRODUCTION.md) gives the commands, run times and memory of each chapter.
* **Index:** [`INDEX.md`](INDEX.md) lists the pages, figures, tables and sections of every chapter.

## About me

I am Michelangelo Dondi, a PhD candidate in experimental cold-atom physics at the University of Bologna (EU project CRYST³), working on the transport and the cooling of cold ⁸⁷Rb atoms in hollow-core fibers.

This repository was developed with the assistance of Claude Code for coding, documentation and workflow support. The modeling and the scientific decisions are my own.

## Acknowledgments

I thank Francesco Minardi for the supervision of my PhD and for scientific discussions, and L. Razzai and F. Nasoni for the image of Fig. 3.

## References

- [Leong 2020] W. S. Leong, M. Xin, Z. Chen, S. Chai, Y. Wang, and S.-Y. Lan, Nat. Commun. **11**, 5295 (2020).
- [Wang 2022] Y. Wang, S. Chai, T. Billotte, Z. Chen, M. Xin, W. S. Leong, F. Amrani, B. Debord, F. Benabid, and S.-Y. Lan, Phys. Rev. Research **4**, L022058 (2022).
- [Xin 2018] M. Xin, W. S. Leong, Z. Chen, and S.-Y. Lan, Sci. Adv. **4**, e1701723 (2018).
- [Xin 2025] M. Xin, W. S. Leong, Z. Chen, Y. Wang, and S.-Y. Lan, Nat. Phys. **21**, 63 (2025).

## Citation

Cite the version used, through [`CITATION.cff`](CITATION.cff) or the [releases](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/releases). [`CHANGELOG.md`](CHANGELOG.md) lists what each version contains.

michelangelo.dondi@unibo.it · [ORCID 0009-0006-9050-2881](https://orcid.org/0009-0006-9050-2881)

## Related work

My two other public projects:

- [Rb-5S-6S-analysis](https://github.com/MichelangeloDondi/Rb-5S-6S-analysis): two-photon spectroscopy of the rubidium 5S→6S line at 993 nm in a hot vapor cell, an experiment that I proposed, built, ran and analyzed at OIST in 2025. The line is built from the paths of the atoms through the focused beam, with the light shift that each atom sees along its path, and a digital twin of the bench tests every estimator on synthetic traces of known truth before it is applied to the recorded traces. A sum over states gives the differential polarizability of the pair at 993 nm and its magic wavelengths.
- [twinfit](https://github.com/MichelangeloDondi/twinfit): a data-driven Python package, on PyPI, that analyzes the structure of the residuals of a fit with statistical tools and uses it to refine the model with physically motivated terms. It reads the residuals against those of a digital twin, drawn from the fitted model with the noise of the measurement, to find where the model lacks a term, with what shape and along which setting of the design. Its example is a simulated study of a Rydberg pair on its full fine and Zeeman structure.

## License

MIT, see [`LICENSE`](LICENSE). The image of Fig. 3 is reproduced by courtesy of L. Razzai and F. Nasoni and is not covered by this license.
