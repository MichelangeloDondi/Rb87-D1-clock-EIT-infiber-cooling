# EIT cooling of ⁸⁷Rb on the D1 clock transition in a hollow-core fiber

[![tests](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/actions/workflows/tests.yml/badge.svg)](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/actions/workflows/tests.yml) [![release](https://img.shields.io/github/v/release/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling)](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/releases) ![Python 3.12](https://img.shields.io/badge/python-3.12-blue) [![license: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

![EIT cooling of an atom in a fiber lattice](images/concept.png)

*__EIT cooling of an atom in a fiber lattice.__ (a) ⁸⁷Rb atoms in a 1064 nm optical lattice inside a hollow-core fiber, cooled on the D1 line by a control beam (+z, σ⁻) and a probe beam (−z, σ⁺), with the magnetic field B along the fiber; not to scale. (b) Excitation spectrum of the dark state at the optimum of chapter <!--v:concept_chapter-->7<!--/v-->: quantum interference suppresses absorption on the carrier and places a narrow peak on the red motional sideband, where each absorbed photon removes a motional quantum. (c) The mean axial occupation ⟨n⟩ against time at that optimum, for one atom on the fiber axis that starts in |1,−1⟩ with its axial levels thermal at <!--v:concept_T-->30<!--/v--> µK (⟨n⟩ = <!--v:concept_nstart-->1.68<!--/v-->), counting the atoms still trapped; the dashed line is the stationary ⟨n⟩, <!--v:concept_nss-->4.53 × 10⁻³<!--/v-->. The settings are those of the [optimum table of chapter <!--v:concept_chapter-->7<!--/v-->](07_f1_interference/README.md), held fixed during the 10 ms.*

## At a glance

* **Question.** Can a realizable optical configuration, one laser with an electro-optic and an acousto-optic modulator, cool the axial motion of ⁸⁷Rb held in a lattice inside a hollow-core fiber to its ground state through the D1 clock-state Λ system, and which laboratory settings control the outcome?
* **Apparatus constraint.** Inside the fiber the light can only travel along the axis, so the probe and the control counter-propagate along the fiber, the field lies along it and every tone is σ polarized ([`DESIGN.md`](DESIGN.md)).
* **Prediction.** For one atom on the axis, the full D1 model with all sixteen sublevels, the real tone generation, the Zeeman and Stark shifts and both coherent Λ systems cools from ⟨n⟩ = <!--v:concept_nstart-->1.68<!--/v--> to <!--v:concept_n10-->5.17 × 10⁻³<!--/v--> in 10 ms, with a fraction <!--v:concept_P0-->0.9953<!--/v--> of the atoms in the axial ground level ([chapter <!--v:concept_chapter-->7<!--/v-->](07_f1_interference/README.md)). Every number is generated from stored results and checked by [`run_checks.py`](run_checks.py).
* **The cloud.** Averaged over a thermal cloud at 200/30 µK, with the settings optimized for each model. Frozen at its radial positions ([chapter 8](08_cloud/README.md)), the cloud cools from ⟨n⟩ = <!--v:c8_nstart-->2.58<!--/v--> to <!--v:c8_n10-->1.29 × 10⁻¹<!--/v--> in 10 ms, with a fraction <!--v:c8_P0-->0.9116<!--/v--> of the atoms in the axial ground level; the average leaves out the <!--v:c8_beyond-->15.5<!--/v--> percent of the initial distribution beyond the cut of the cloud. With the radial motion ([chapter 9](09_radial_motion/README.md)), each bound atom moves on its orbit and cools at every instant as an atom at rest at its present position would, and the cloud cools from <!--v:c9_nstart-->2.22<!--/v--> to <!--v:c9_n10-->2.12 × 10⁻²<!--/v-->, with <!--v:c9_P0-->0.9837<!--/v--> in the axial ground level; this average leaves out the bound atoms whose orbits cross the cut, <!--v:c9_beyond-->11.4<!--/v--> percent of them, and the atoms above the depth of the trap, <!--v:c9_unbound-->34.4<!--/v--> percent of the thermal distribution. The two models select different parts of the initial phase space, so their difference is not a pure effect of the motion. Followed as quantum trajectories with the transverse recoil of the photons ([chapter 10](10_trajectories/README.md)), the cloud with the radial motion cools to <!--v:c10_n10-->(1.454 ± 0.029) × 10⁻²<!--/v--> in 10 ms at <!--v:c10_where-->its own optimum, which is that of chapter 9<!--/v-->, with <!--v:c10_P0-->0.9875<!--/v--> in the axial ground level; at the optimum of chapter 9 the quasi-static description <!--v:c10_qs-->overestimates ⟨n⟩ after 10 ms by 47 percent<!--/v-->, and the trajectories replace it.
* **Strongest assumption.** The size and centering of the guided mode, which set every Rabi frequency and the trap ([Apparatus](#apparatus)).
* **First measurement.** The axial trap frequency by motional sideband spectroscopy at two lattice powers and two launch settings, which tests the mode model before any cooling run ([From prediction to measurement](#from-prediction-to-measurement)).

This repository models electromagnetically induced transparency (EIT) cooling of the axial motion of ⁸⁷Rb atoms in a 1064 nm optical lattice inside a hollow-core fiber. The cooling uses the D1 line and the Λ system formed by the clock states |F = 1, m_F = −1⟩ and |F = 2, m_F = +1⟩ of 5S₁/₂ with |F′ = 2, m_F′ = 0⟩ of 5P₁/₂. The figure of merit is the mean axial occupation ⟨n⟩ after 10 ms of cooling from a thermal state. Atoms loaded into a hollow-core fiber couple strongly to the guided light [1], and a lattice inside the fiber holds them in the Lamb–Dicke regime [2]; ground-state cooling of their axial motion is the aim of this study.

New readers should begin with [`START_HERE.md`](START_HERE.md), and the reasons behind the apparatus and the model are collected in [`DESIGN.md`](DESIGN.md). Chapter 0 derives EIT cooling in the dressed-state picture. Every later chapter adds one refinement to the model, re-optimizes the settings, and reports how far the optimum moves. Each chapter page opens with its result and its optimal settings; every number on it is generated from the stored results and verified by the chapter's checks.

![⟨n⟩ after 10 ms through the chapters](images/headline.png)

*__What each refinement costs, and what optimizing again recovers.__ ⟨n⟩ after 10 ms from the default initial temperature at the optimum of each chapter (filled circles, joined across chapters), and at the optimum of the previous chapter evaluated in the model of the chapter (open squares). The arrow and its factor are the gain from optimizing the settings again; the step from one filled circle to the next open square is the cost of the refinement at fixed settings.*

## Apparatus

![The loading of the atoms into the fiber and the path of the cooling light](images/setup.png)

*(a) Loading geometry, to scale: the molasses (radius 1.5 mm) above the fiber tip, and the 1/e² radius w(z) of the lattice beams (shaded cone) along which the moving lattice carries the atoms into the hollow core. The fiber is drawn with its measured cladding diameter of 316 µm and the 49 µm diameter of the circle inscribed in its hollow core. (b) Path of the 795 nm light. The forward beam carries the carrier and the upper sideband of a fiber electro-optic modulator; after a double pass through an acousto-optic modulator and a quarter-wave plate, a fraction R of its power returns through the fiber. (c) The cross section of the fiber to scale: cladding, kagome region and hollow core, with the 1/e² diameter of the mode that the model assumes (dashed).*

The lattice is the standing wave of two counter-propagating 1064 nm beams of <!--v:power-->500<!--/v--> mW each, with a 532 nm period. Each beam passes an acousto-optic modulator driven near <!--v:aom-->110<!--/v--> MHz; a small difference Δf between the two drive frequencies moves the lattice at λΔf/2, which makes it an optical conveyor belt. In the loading sequence the model assumes, the atoms are cooled in a molasses to <!--v:T_mol-->4<!--/v--> µK, <!--v:height-->7<!--/v--> mm above the fiber tip, loaded into the lattice there, and carried by the moving lattice into the fiber. In the apparatus, trapping in the lattice is demonstrated; the transport into the hollow core is under test.

Outside the fiber the lattice beams are Gaussian beams with their waist at the fiber tip, w₀ = <!--v:w0-->19<!--/v--> µm, the 1/e² radius of the guided mode. With the Rayleigh length z_R = πw₀²/λ = <!--v:zR-->1.07<!--/v--> mm, the beam radius at the molasses is <!--v:w_load-->126<!--/v--> µm, <!--v:compression-->6.6<!--/v--> times w₀, and the trap depth there is <!--v:depth_load-->12<!--/v--> µK. On the way into the fiber the axial trap frequency, which scales as 1/w, grows by this factor, and the radial one, which scales as 1/w², by its square. Adiabatic compression conserves T/ω along each direction, so the atoms would arrive at about <!--v:T_ax-->27<!--/v--> µK axially and <!--v:T_rad-->177<!--/v--> µK radially. The default initial temperature of every chapter, 200/30 µK (radial/axial), is a model input chosen to describe this estimated cloud.

In the fiber, ω_z/2π = <!--v:omega_z-->301.2<!--/v--> kHz and ω_r/2π = <!--v:omega_r-->3.33<!--/v--> kHz. Along the axis the Lamb–Dicke parameter of a 795 nm photon is η = <!--v:eta-->0.110<!--/v-->, and a 30 µK cloud has ⟨n⟩ = <!--v:nbar_z-->1.7<!--/v-->. Radially, a 200 µK cloud occupies about <!--v:nbar_r-->1253<!--/v--> quanta of the much weaker confinement, far from the Lamb–Dicke regime. This study therefore cools the axial motion only; radial cooling with the LP11 and LP21 fiber modes is under study in our group.

**The guided mode is the strongest assumption.** Every chapter takes the lattice and the cooling light in the fundamental mode of the hollow core, with the 1/e² radius w₀ = <!--v:w0-->19<!--/v--> µm. The fiber has a kagome-lattice cladding with a negative-curvature core contour: the circle inscribed in the core is 49 µm in diameter, the kagome region 122 µm and the cladding 316 µm, and the core guides many modes. In a 50 cm test fiber outside vacuum, 1064 nm light coupled into a nearly Gaussian mode with a transmission of 96 to 97 percent left the fiber with an intensity that was nearly flat over a wide part of the core. In the fiber that holds the atoms, under operating conditions, the most efficient coupling of nearly Gaussian modes was usually reached for a guided mode smaller than the fundamental one and displaced by a few micrometers from the axis. The trap depth, the axial and radial frequencies and every Rabi frequency follow from w₀, and Part III shows how strongly the cooling depends on the local intensity; chapter 13 takes up the size of the guided mode.

### Imaging the fiber face to align the launch

A microscope built for this apparatus by the author images the end face of the fiber during the alignment. The wide view locates the microstructured region within the cladding; for the closer view, LED light coupled into the far end of the fiber at about 20° makes the negative-curvature contour of the core and the surrounding kagome cells visible on the camera.

<p><img src="images/apparatus/fiber_facet_wide.jpg" alt="Wide microscope view of the fiber face: the cladding and the central kagome structure" width="31%"> &nbsp; <img src="images/apparatus/fiber_facet_core.jpg" alt="Closer microscope view resolving the negative-curvature core boundary and the kagome cells" width="60%"></p>

*__The fiber face under the microscope.__ Left, the whole facet; right, the core under oblique illumination, whose fringes belong to this imaging arrangement. Mapping the guided intensity at 1064 nm and at 795 nm requires separate near-field measurements. The [image of the cross section](images/apparatus/fiber_cross_section.jpg), by M. Popenda (GLOphotonics), gives the radii of the cladding, 158 µm, and of the kagome region, 61 µm; the core diameter is (49 ± 1) µm. Microscope images: M. Dondi.*

To center the launch, the accessible segment of the fiber outside the vacuum chamber is touched, which perturbs the guided light; circles traced on the live camera image around the successive spots, and their envelope, estimate the center of the core and the position of the kagome walls. The spot of highest transmission could sit a few micrometers off that center. The axial trap frequency measured at two launch settings with equal delivered power would test how much the alignment changes the confinement ([From prediction to measurement](#from-prediction-to-measurement)).

<p><img src="images/apparatus/guided_mode_in_core.png" alt="Light guided in the hollow core, with the kagome cells lit around it, in the false colors of the camera" width="45%"> &nbsp; <img src="images/apparatus/guided_mode_closeup.jpg" alt="A closer image of the light guided in the core" width="45%"></p>

*__Light guided in the hollow core__, imaged at the end face of the fiber. Left, with the kagome region lit around the core; the camera renders the brightest part of the image in false colors. Right, a closer image of the guided light. A reflecting surface in the imaging path superimposed straight interference fringes on both images, which a two-dimensional Fourier notch filter suppressed ([`tools/fringe_filter.py`](tools/fringe_filter.py)); the [unfiltered images](images/apparatus/unfiltered/) and the fringe frequencies removed are stored beside them. Images: M. Dondi.*

### Aligning the fluorescence readout of the trap

<img src="images/apparatus/mot_chamber_viewport.jpg" alt="The vacuum chamber through a viewport during the alignment of the fluorescence collection" width="340">

*An auxiliary beam registers the collection lens and the photodiode with the region of the magneto-optical trap; this photograph through a viewport records the alignment step. Image: M. Dondi.*

The photodiode counts the atoms through their fluorescence. An atom number measured with the axial temperature separates cooling from the selective loss of hot atoms.

## Applications

Cold atoms in a hollow-core fiber interact with guided light over centimeters, in a mode a few tens of micrometers across, inside a structure that can be sealed and made compact. The platform has been used or proposed for slow light and all-optical switching at low light levels [1], a broadband optical memory in a vapor-filled hollow-core fiber at room temperature [3], Lamb–Dicke spectroscopy of atoms in a fiber lattice toward a fiber-based lattice clock [2], and atom interferometry for inertial sensing and gravimetry [5]; collective emission into the guided mode could also drive an active clock, whose principle has been shown with atoms in an optical cavity [4]. The guided mode also mediates superradiance and subradiance among atoms far apart along it, as observed with atoms near an optical nanofiber [6]. Cooling the axial motion to its ground state benefits each of these: it reduces motional dephasing in a memory, fixes the atoms at well-defined positions along the mode, reduces the motional effects on clock transitions, and gives an interferometer a narrow initial momentum spread. This work is part of the EU project CRYST³ [7], which aims at cold atoms hermetically sealed inside a microstructured optical fiber for compact quantum sensors.

## Chapters

Parts I to III are complete: Parts I and II for the three initial temperatures, Part III for the default one, 200/30 µK (the colder and hotter starts follow). Each part starts from the model at the end of the previous part; the options of Part IV can be combined. Chapters 11 onward are planned.

| chapter | folder | subject |
|---|---|---|
| | | **Part I. On-axis EIT cooling** |
| 0 | [`00_theory`](00_theory/README.md) | Dark and dressed states, excitation spectrum, cooling and heating rates and the cooling limit, each checked against exact diagonalization. |
| 1 | [`01_three_level`](01_three_level/README.md) | Three-level model: validity of the closed-form rates, and optimization of four independent settings. |
| 2 | [`02_lattice_motion`](02_lattice_motion/README.md) | Bound states of one lattice site instead of a harmonic oscillator: the red sideband drops by about one lattice recoil per quantum, so the narrow resonance no longer matches every level. |
| 3 | [`03_d1_manifold`](03_d1_manifold/README.md) | All sixteen D1 sublevels, driven by the control, the probe and two independent repumpers; no Zeeman or Stark shifts. |
| 4 | [`04_eom_aom`](04_eom_aom/README.md) | One laser, a fiber electro-optic modulator and a double-passed acousto-optic modulator generate all four tones; modulation frequency and index, acoustic shift and back-reflection (0 < R ≤ 0.5) become the settings. |
| 5 | [`05_stark_zeeman`](05_stark_zeeman/README.md) | Zeeman shifts at the 3.23 G field where the clock transition in the lattice is first-order field-insensitive, and lattice Stark shifts, diagonalized together with the hyperfine structure. |
| | | **Part II. Dark states and magnetic field**, starting from chapter 5 |
| 6 | [`06_second_dark_state`](06_second_dark_state/README.md) | Second dark resonance, through \|2′,+1⟩, with the magnetic field as a free setting of either sign, and the sensitivity to the axial and transverse field and to field noise. |
| 7 | [`07_f1_interference`](07_f1_interference/README.md) | Interference through the F′ = 1 sublevels \|1′,0⟩ and \|1′,+1⟩: no exact dark state, its effect on the cooling, and the field sensitivity. |
| | | **Part III. Three-dimensional cloud**, starting from Part II; default start |
| 8 | [`08_cloud`](08_cloud/README.md) | Atoms frozen at thermal positions across the transverse profiles of the lattice and of the 795 nm light, with the settings optimized for the whole cloud. |
| 9 | [`09_radial_motion`](09_radial_motion/README.md) | Classical radial orbits through these profiles, along which each atom cools at every instant as an atom at rest at its present radius would; the internal and axial dynamics stay quantum mechanical. |
| 10 | [`10_trajectories`](10_trajectories/README.md) | Quantum trajectories of single atoms along their orbits, in which each spontaneous photon is a quantum jump with its axial and transverse recoil: they test the description of chapter 9, add the radial heating and re-optimize the settings. |

**Part IV. Apparatus options**, each added to Part III and combinable

* 11. Elliptical polarization of the cooling light as a setting: one ellipticity shared by the two forward tones and one by the two backward tones, with the orientations of their ellipses, re-optimized; each tone then drives σ⁺ and σ⁻ transitions, which opens further Λ systems.
* 12. The initial internal state: atoms spread over the ground sublevels at the start and pumped into the clock pair by the repumping tones while they cool, in place of the complete optical pumping assumed so far.
* 13. Wavelength dependence of the guided-mode size at 795 nm.
* 14. Two radio-frequency tones of slightly different frequency and free relative amplitude on the acousto-optic modulator, to compensate the inhomogeneous intensity of the guided mode.
* 15. The other sidebands of the electro-optic modulator, the lower first order and both second orders, with the relative weight of each.
* 16. A 1 W lattice per beam instead of 500 mW: deeper trap, higher axial frequency, smaller Lamb–Dicke parameter.
* 17. A lattice in the LP02 fiber mode, for tighter confinement.
* 18. Photon scattering from the lattice light.
* 19. A shorter lattice wavelength, where multi-watt sources are available: a larger polarizability, at the cost of stronger scattering and larger differential light shifts.
* 20. A fiber Bragg grating that separates the probe from the control, which removes the back-reflection and the acoustic shift and frees the Rabi frequencies and detunings of the tones; the repumpers then come from further acousto-optic modulators or from a second radio-frequency tone on the electro-optic modulator.

**Part V. Imperfections**, starting from the best configuration of Part IV

* 21. Relative intensity noise of the cooling and lattice light: narrow-resonance jitter and parametric heating.
* 22. Polarization errors: drifts of the ellipticity of the cooling light away from its optimum, and an elliptical polarization of the lattice beams, whose vector light shift acts as a fictitious magnetic field.
* 23. Unequal lattice-beam powers: running-wave component and reduced lattice contrast.
* 24. All imperfections combined: expected performance and tolerances.

**Part VI. Comparison with other schemes**, in the same apparatus

* 25. The same scheme on the D2 line, and with ⁸⁵Rb and Cs.
* 26. EIT cooling on the stretched states, on D1 and D2, and the clock scheme with the roles of control and probe swapped, each re-optimized, with their magnetic-field-noise sensitivity.
* 27. Raman sideband cooling and degenerate Raman sideband cooling, with their magnetic-field-noise sensitivity.

**Part VII. Uses and context**

* 28. Delta-kick cooling after EIT cooling: the atoms released from the lattice expand along the fiber, and a brief harmonic potential then narrows their axial momentum spread, as atom interferometry in the fiber requires [5, 8].
* 29. Comparison with EIT cooling in free space, and with the laser cooling achieved experimentally inside hollow-core fibers [9].

## Optimum by chapter

<!-- begin headline -->
| chapter | ⟨n⟩ after 10 ms, optimum of the previous chapter | ⟨n⟩ after 10 ms, optimum | P₀ after 10 ms | Δ/2π (MHz) | r |
|---|---|---|---|---|---|
| [1. Three-level model](01_three_level/README.md) | — | 1.04 × 10⁻⁴ | 0.9999 | 244.1 | 0.0136 |
| [2. Lattice-site motion](02_lattice_motion/README.md) | 9.82 × 10⁻² | 8.25 × 10⁻⁴ | 0.9994 | 104.1 | 0.0447 |
| [3. D1 manifold](03_d1_manifold/README.md) | 3.56 × 10⁻³ | 1.67 × 10⁻³ | 0.9987 | 80.8 | 0.0527 |
| [4. Single-laser tone generation](04_eom_aom/README.md) | 1.55 × 10⁻¹ | 3.26 × 10⁻² | 0.9778 | 28.5 | 0.1167 |
| [5. Zeeman and Stark shifts](05_stark_zeeman/README.md) | 2.65 × 10⁻² | 2.53 × 10⁻² | 0.9823 | 23.7 | 0.0948 |
| [6. Second dark resonance](06_second_dark_state/README.md) | 2.72 × 10⁻² | 4.97 × 10⁻³ | 0.9955 | 49.0 | 0.0707 |
| [7. F′ = 1 interference](07_f1_interference/README.md) | 7.63 × 10⁻³ | 5.17 × 10⁻³ | 0.9953 | 45.4 | 0.0689 |
| [8. Frozen three-dimensional cloud](08_cloud/README.md) | 1.19 × 10⁰ | 1.29 × 10⁻¹ | 0.9116 | 34.1 | 0.2661 |
| [9. Radial motion](09_radial_motion/README.md) | 8.87 × 10⁻² | 2.12 × 10⁻² | 0.9837 | 38.9 | 0.0948 |
| [10. Quantum trajectories](10_trajectories/README.md) | (1.444 ± 0.045) × 10⁻² | (1.454 ± 0.029) × 10⁻² | 0.9875 | 38.9 | 0.0948 |
<!-- end headline -->

*⟨n⟩ after 10 ms from the default initial temperature, at the optimum of the previous chapter evaluated in the model of this chapter, and at this chapter's own optimum; the difference measures the weight of the refinement. P₀ is the axial ground-state population after 10 ms at the optimum. Up to chapter 7 the atom sits on the fiber axis; chapters 8 and 9 give means over the cloud of the default start, and chapter 10 the mean of its trajectories with their standard error.*

The settings themselves move with each refinement (figure below). Once the second dark resonance enters, in chapter 6, the optimal field leaves the clock field of chapter 5 for <!--v:track_B_low-->52<!--/v--> to <!--v:track_B_high-->59<!--/v--> mG along the axis, where the two-photon resonance of the second Λ system lies near that of the clock pair. The back-reflection reaches its upper bound, R = <!--v:R_max-->0.5<!--/v-->, in every chapter that optimizes it, chapters <!--v:track_R-->4 to 7<!--/v-->, so that the bound, not the cooling, sets it; the chapters of the cloud hold it there with the acoustic shift.

![The optimal settings from chapter to chapter](images/tracking.png)

*__The optimal settings from chapter to chapter__, for the default start: (a) the detuning of the control; (b) the Rabi frequencies of the control and the probe; (c) the two-photon detunings of the tones and between the light-shifted clock states; (d) the magnetic field along the fiber axis; (e) the frequency and (f) the index of the electro-optic modulator; (g) the forward power at the atoms; (h) the shift f_A of the acousto-optic modulator, which the backward beam passes twice in the order −1, with its drive frequency −f_A/2 on the right axis. Open markers are settings a chapter holds: the field of chapters 3 and 4, which have no Zeeman shifts, and of chapter 5, at the clock field; the acoustic shift of the chapters of the cloud, at its value of chapter 7. The back-reflection, at its bound in every chapter from 4 on, is not drawn.*

## Approximations and initial temperatures

The approximations weigh differently for the three initial temperatures, since a hotter cloud fills higher levels of the site and spreads further from the axis.

<!-- begin approximations -->
| approximation | where it holds | colder, 100/15 µK | default, 200/30 µK | hotter, 400/60 µK |
|---|---|---|---|---|
| harmonic axial motion, 37 levels below the depth | chapter 1; the 46 bound states of the site from chapter 2 | ⟨n⟩ = 0.617, in the site 0.632 | ⟨n⟩ = 1.615, in the site 1.680 | ⟨n⟩ = 3.670, in the site 3.969 |
| Lamb–Dicke expansion, (2η)²(2⟨n⟩ + 1) ≪ 1 | the closed forms of chapter 0; the master equation from chapter 1 does not expand | 0.11 | 0.21 | 0.43 |
| only the bound levels: the start restricted to them, an atom recoiled above them lost | every chapter | highest bound level populated at 9 × 10⁻¹⁶ of the lowest; lost in 10 ms: < 10⁻⁹ | highest bound level populated at 3 × 10⁻⁸ of the lowest; lost in 10 ms: 6.2 × 10⁻⁸ | highest bound level populated at 2 × 10⁻⁴ of the lowest; lost in 10 ms: 9.4 × 10⁻⁵ |
| atoms on the fiber axis, at the bottom of a site | chapters 1 to 7; distributed from chapter 8 | radial rms size 4.7 µm | radial rms size 6.6 µm | radial rms size 9.4 µm |
| radial motion not cooled | every chapter; radial cooling with the LP11 and LP21 modes is studied separately | about 626 radial quanta | about 1253 radial quanta | about 2506 radial quanta |

*Table. The approximations of the model and their weight for each start. The losses are those of the optimum of chapter 7.*
<!-- end approximations -->

*Chapter 1 keeps harmonic levels up to the trap depth, which the real site does not have; from chapter 2 the bound states of the site replace them. In every chapter the thermal state is restricted to the bound levels, an atom recoiled above them counts as lost, and ⟨n⟩ refers to the atoms still trapped.*

**Independent atoms.** Every chapter computes one atom at a time. The model assumes at most one atom per lattice site, so that the atoms do not collide, and it neglects their interaction through the light they scatter into the guided mode, which grows with the number of atoms per unit length. The results therefore hold for a dilute filling of the lattice.

**Initial state.** Every atom starts in the sublevel \|F = 1, m_F = −1⟩, with every other sublevel empty, as after a complete optical pumping, which the model does not include (chapter 12 adds it); its motion starts in the thermal distributions that the adiabatic loading of the molasses gives ([Apparatus](#apparatus)): a thermal occupation of the axial levels at the axial temperature and, from chapter 8, a thermal radial distribution at the radial temperature. Nothing thermalizes the atoms afterwards, since they do not collide, so the radial and axial distributions evolve independently. The three initial temperatures test how much the results depend on this starting point.

## From prediction to measurement

Each prediction of the study depends on settings and calibrations that an experiment controls. The table pairs each with the measurement that tests it and the decision that measurement informs; the values that only the apparatus can supply are marked as such.

| control or uncertainty | measurement | decision it informs |
|---|---|---|
| size and centering of the guided mode (the model assumes w₀ = 19 µm) | the axial trap frequency by motional sideband spectroscopy, at two lattice powers and at two launch settings including the one of best transmission; near-field images of both beams (to be measured) | whether the trap depth, ω_z and the Rabi frequencies of the model hold; a change of ω_z at equal delivered power discriminates between mode assumptions |
| two-photon detuning and optical powers at the atoms | the modulator frequencies and the in-fiber powers calibrated independently (to be measured); a scan of the two-photon detuning at fixed powers, with a motional observable before and after the cooling pulse | whether the measured width and optimum are those of the narrow resonance (the Fano figure of each chapter) or the effect of a power drift |
| axial field and field noise | the field calibrated on the clock pair or on the second Λ system by microwave or Raman spectroscopy; the field noise recorded over the 10 ms of cooling and between calibrations (to be measured) | the shielding the optimum near zero field needs (chapters 6 and 7, computed with the tones following the field, see [Known limitations](#known-limitations): ⟨n⟩ doubles for about 30 mG rms along the axis or 10 mG in every direction), or the choice of the optimum at high field |
| axial state and survival | axial thermometry by sideband asymmetry together with the number of surviving atoms | whether an apparent cooling is cooling, or the loss of hot atoms or optical pumping |
| radial extent of the cloud | the radial temperature after transport and the atom number in the fiber (to be measured) | which part of the cloud the prediction for an atom on the axis describes (chapters 8 to 10) |

## Known limitations

* **The guided mode.** Every chapter assumes the fundamental mode with w₀ = 19 µm, centered on the axis; the [Apparatus](#apparatus) section describes why this is the strongest assumption, and chapter 13 takes it up.
* **The scans in two-photon detuning.** The tolerance panels of the optimum figure of each chapter move the two-photon detuning with the other search coordinates held, so the optical powers change by a few percent along the scan. A scan at fixed laboratory powers predicts the corresponding measurement more directly.
* **The tones in a changed field.** The field scans and the noise averages of chapters 6 and 7 recompute the detunings from the shifted transitions at each field, as a recalibrated experiment would; noise faster than any recalibration leaves the tones fixed instead. Near the optimum, over tens of milligauss, the two conventions differ little; at fields of order a gauss they can differ substantially.
* **The frozen cloud.** Chapter 8 distributes the atoms over the core with the Boltzmann factor of the radial potential, which also counts atoms whose radial energy exceeds the depth of the trap and which the transport into the fiber would not keep; chapters 9 and 10 count only the bound atoms. The difference between chapters 8 and 9 is therefore not a pure effect of the radial motion.
* **Lost atoms.** An atom recoiled above the bound levels of its site is counted as lost. This bounds the survival within the model but does not predict an escape rate, which would require the continuum of the axial motion.

## Conventions

* **Initial temperatures.** Every chapter from chapter 1 on optimizes three clouds: the default at 200 µK radially and 30 µK axially, a colder one at 100/15 µK and a hotter one at 400/60 µK (radial/axial). Each starts in \|F = 1, m_F = −1⟩ in thermal equilibrium: a Boltzmann distribution over the bound axial levels and, from chapter 8, a Maxwell–Boltzmann distribution of positions in three dimensions.
* **Refinements.** Each chapter reports ⟨n⟩ at the optimum of the previous chapter in the refined model, and at its own optimum.
* **Trapped atoms.** ⟨n⟩ is the mean axial occupation of the atoms still bound in the site. A recoil above the bound levels removes the atom; the fraction lost in 10 ms is reported with every optimum.
* **Heating.** Up to chapter 20 only the photons of the cooling light heat the axial motion; technical heating from intensity noise enters in chapter 21.
* **Atom position.** Up to chapter 7 every atom sits on the fiber axis at the bottom of a lattice site; from chapter 8 the atoms are distributed in three dimensions.
* **Numbering.** Equations, figures and tables are numbered by chapter: Eq. (0.15) is equation 15 of chapter 0, Table V1.2 is table 2 of the validation of chapter 1.
* **Units.** The code uses angular frequencies in rad/µs and times in µs. Pages and figures quote frequencies as ω/2π, in MHz or kHz.
* **Frame and signs.** Hamiltonians are written in the frame rotating with the control and the probe. Detunings are positive above resonance (blue), and the two-photon detuning δ is the probe detuning minus the control detuning.
* **Direction and polarization.** The magnetic field, and with it the quantization axis, points along the fiber axis z. The beams propagate along z as nearly plane waves, so they drive only σ⁺ and σ⁻ transitions; a transverse field would add π components ([chapter 0, Sect. 0.2](00_theory/README.md#02-model)). The control propagates along +z with σ⁻ polarization, the probe along −z with σ⁺.
* **Atomic structure.** All sublevel energies and dipole matrix elements come from the full diagonalization of the hyperfine, Zeeman and Stark terms ([`core/structure.py`](core/structure.py)); a chapter that omits a term sets its field to zero instead of approximating it.
* **Level schemes.** Panel (a) shows the scheme, its legend and its table, and from chapter 4 on the settings of the modulators above the scheme; panels (b) to (e) enlarge each hyperfine level on a megahertz scale, read at the right, so that the Zeeman splitting, the lattice Stark shift and the detuning of every virtual level can be read directly, and repeat the arrows that reach the virtual levels with the slope they have in (a). Each tone has one color in every chapter: the control blue, the probe bluish green, the F = 1 repumper orange and the F = 2 repumper sky blue; solid arrows are forward, dashed arrows backward. Arrow width is proportional to the Rabi frequency; an arrow that drives both F′ = 1 and F′ = 2 has the quadrature sum of the two. Each arrow carries a letter at its virtual level and again under its ground sublevel, and the letters of coinciding virtual levels stand side by side; the table lists each arrow as the letter plus the excited hyperfine level (a2: arrow a on F′ = 2), with its dipole factor in units of |⟨J = 1/2‖er‖J′ = 1/2⟩|², its Rabi frequency, its detuning and its saturation parameter s. From chapter 3 on, the gray figures next to the sublevels are their populations after 10 ms at the optimum. Each break of the frequency axis is a visual cut labeled with the interval it removes. The ground sublevels and the arrows that form a dark state are shaded, and its excited sublevels are drawn, in the color of its Λ system: vermilion for the clock Λ system, purple for the second one from chapter 6 on.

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
| s | saturation parameter 2Ω²/(Γ² + 4D²) of a transition of Rabi frequency Ω and detuning D, in the tables of the level schemes |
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
| S(δ), S₀ | excitation rate of an atom in \|g₁⟩ by a weak probe, and its peak S₀ = Ω_p²/Γ without the control |
| ν | offset of the probe frequency from its value at the optimum, in the Fano profile of each chapter |
| A₋, A₊, W | cooling and heating rates of the closed forms, and the relaxation rate W = A₋ − A₊ |
| b₁, b₂ | branching ratios of the decay of \|e⟩ into \|g₁⟩ and \|g₂⟩ in the three-level model |
| N_p, N_c | photon numbers of the probe and control modes in the dressed-atom picture, chapter 0 |
| u, ϑ, 𝒩(u) | projection u = cos ϑ of the direction of an emitted photon on the fiber axis, and its distribution |
| ζ | direction of propagation of a tone along the fiber axis, ±1 |
| U | ground-state depth of the lattice at an antinode on the axis |
| r_⊥, a_c, w | distance from the fiber axis, radius of the LP01 profile J₀²(j₀₁r_⊥/a_c), and its 1/e² intensity radius |
| k_t, E_r | wave number of the lattice light, and the recoil energy (ħk_t)²/2m of one lattice photon |
| m | mass of ⁸⁷Rb |
| f_EOM, β | modulation frequency and modulation index of the electro-optic modulator |
| f_A | frequency shift of the backward beam by the acousto-optic modulator |
| R | power of the backward beam at the atoms relative to that of the forward beam |
| J_n | Bessel function of the first kind of order n |

## Optimization method

Each chapter from 1 to 9 minimizes ⟨n⟩ after 10 ms separately for each initial temperature it reports, using the master equation of its model; chapter 10 searches with quantum trajectories, whose ⟨n⟩ carries a statistical error, and moves only on a difference larger than its error (chapter 10, Sect. 10.4). One evaluation propagates the density matrix over 10 ms and takes from a few seconds to about a minute.

* **Chapter 1** maps ⟨n⟩ over the detuning and the probe ratio, with the placement optimized at each point, then refines the best map point in all four settings with the Nelder–Mead method ([`core/optimize.py`](core/optimize.py)).
* **From chapter 2 on**, a parallel compass search ([`core/manifold.py`](core/manifold.py)) works in coordinates defined in each chapter's appendix, such as log Δ, log r, the offset ε of the narrow resonance from the red sideband, and the two-photon detuning. Each iteration evaluates the 2n points x ± hᵢeᵢ in parallel, moves to the best one if it lowers log⟨n⟩ by more than 10⁻⁴, and otherwise halves all steps, until every step is below its tolerance. A step doubles while the search keeps moving along the same coordinate.
* **Starting points.** The default search starts at the optimum of the previous chapter, expressed in the new coordinates; this point is also the comparison each chapter reports. The colder and hotter searches start at the default optimum with steps four times smaller, and so does a chapter whose refinement is small.
* **Long valleys and second basins.** A search stops after 60 iterations; if it stopped while still moving, `run.py resume` continues it. Where ⟨n⟩ has a second basin, `run.py restart` searches again from a point in it and keeps the better optimum. Every stored optimum records its full path and the other optimum, if any.
* **Determinism.** The searches contain no random element, and the trajectories of chapter 10 use fixed seeds: the same code, settings and starting point give the same path on the same platform, and each chapter's checks recompute ⟨n⟩ at the stored optimum to a relative 10⁻⁶.

The 2n evaluations of an iteration are independent, so an iteration lasts as long as its slowest evaluation. Set `RUN_WORKERS` at or above 2n and above the number of cores: on a processor with performance and efficiency cores, the processes then share all cores and the fast ones complete more evaluations.

## Reproduction

The code requires Python 3.12 and the packages in [`requirements.txt`](requirements.txt).

```bash
python3.12 -m venv .venv
```

```bash
.venv/bin/pip install -r requirements.txt
```

```bash
.venv/bin/python run_checks.py
```

[`run_checks.py`](run_checks.py) runs the tests of the shared code in [`core/`](core/), the self-tests of the tools in [`tools/`](tools/) and the checks of every chapter, one line per check; `run_checks.py core` or `run_checks.py 01` restricts it to the shared code and the tools, or to one chapter. Since every chapter stores its results in `results/`, the checks of a chapter take minutes to tens of minutes, mostly for one recomputation of its optimum, instead of the hours of the full computation. To recompute a chapter:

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
| 6 | about seven hours, one of them for the field study | 14 | below 0.2 GB |
| 7 | about six hours, one of them for the field study | 14 | below 0.3 GB |
| 8 | about eight hours for the default start | 10 | below 0.3 GB |
| 9 | about two hours for the default start | 10 | below 0.3 GB |
| 10 | about three hours for the default start | 4 to 6 | below 0.8 GB |

`RUN_WORKERS` sets the number of processes (default 8). Each `run.py` lists its stages in its docstring and, without arguments, runs them in the order that produced the stored results; a single stage runs as `python run.py optimum:hotter`. The linear algebra must use one thread per process, which `run.py` enforces through `OPENBLAS_NUM_THREADS`, `OMP_NUM_THREADS` and `VECLIB_MAXIMUM_THREADS`.

The modeling choices, from the lattice power to the limits of the modulators, are in [`config.py`](config.py) and may be changed to explore another configuration; the chapters must then be recomputed. Physical constants and atomic data are in [`core/constants.py`](core/constants.py), each with its source, and are not meant to be edited.

## Repository layout

Each chapter folder contains

| file | content |
|---|---|
| `README.md` | result, parameters, model, figures and discussion |
| `APPENDIX.md` | derivations and model specification (none for chapter 0, which is itself a derivation) |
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
| [`core/pages.py`](core/pages.py) | generated tables and numbers of the chapter pages |
| [`core/chapter.py`](core/chapter.py) | checks shared by all chapters |
| [`core/level_scheme.py`](core/level_scheme.py) | level-scheme drawing, which refuses a scheme that breaks one of its rules |
| [`core/style.py`](core/style.py) | figure style, which refuses a figure that breaks one of its rules |
| [`tools/fringe_filter.py`](tools/fringe_filter.py) | removal of periodic interference fringes from a camera image by a two-dimensional Fourier notch filter, with a self-test |

## Extending the study

A new chapter reuses the shared code, so that its numbers, figures and pages cannot drift from those of the other chapters. The quickest start is a copy of the closest existing chapter.

1. **Physics in `core/`, never in the chapter folder.** A chapter's model is a *problem* class, such as `core.d1.CombProblem`: it maps the search coordinates to settings, and the settings to the tones the atom sees. New apparatus parameters go into `core/parameters.py`, with the chapter in which they first enter.
2. **`run.py`** is a list of stages calling [`core/manifold.py`](core/manifold.py): `run_optimum` for each initial temperature, then `run_map`, `run_validation`, `run_transfer` and `run_previous`, plus any stage specific to the chapter. Time one evaluation and measure its memory before starting a long run.
3. **`plots.py`** draws the standard figures with `core.figures.manifold_figures` and builds the page content with `core.pages.manifold_content`. On a page, each generated table and each generated number is enclosed in a pair of HTML comments that carry its name (see the source of any chapter page); neither is edited by hand.
4. **`checks.py`** calls `core.chapter.manifold` and adds the checks specific to the chapter. `run_checks.py` then refuses the chapter if a page or a figure no longer matches its results, or if the folder bypasses the shared code ([`core/test_chapters.py`](core/test_chapters.py)).

## Author

Michelangelo Dondi, PhD candidate in experimental cold-atom physics at the University of Bologna (EU project CRYST³), working on transporting and cooling cold ⁸⁷Rb atoms in hollow-core fibers.

This repository was developed with the assistance of Claude Code for coding, documentation and workflow support. The modeling and the scientific decisions are my own.

## Acknowledgments

I thank Francesco Minardi for PhD supervision, scientific discussions and feedback on early versions of this study.

## Citation

Cite the version used, through [`CITATION.cff`](CITATION.cff) or the [releases](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/releases); [`CHANGELOG.md`](CHANGELOG.md) lists what each version contains.

michelangelo.dondi@unibo.it · [ORCID 0009-0006-9050-2881](https://orcid.org/0009-0006-9050-2881)

## References

1. M. Bajcsy, S. Hofferberth, V. Balic, T. Peyronel, M. Hafezi, A. S. Zibrov, V. Vuletić, and M. D. Lukin, Phys. Rev. Lett. **102**, 203902 (2009).
2. S. Okaba, T. Takano, F. Benabid, T. Bradley, L. Vincetti, Z. Maizelis, V. Yampol'skii, F. Nori, and H. Katori, Nat. Commun. **5**, 4096 (2014).
3. M. R. Sprague, P. S. Michelberger, T. F. M. Champion, D. G. England, J. Nunn, X.-M. Jin, W. S. Kolthammer, A. Abdolvand, P. St. J. Russell, and I. A. Walmsley, Nat. Photonics **8**, 287 (2014).
4. J. G. Bohnet, Z. Chen, J. M. Weiner, D. Meiser, M. J. Holland, and J. K. Thompson, Nature **484**, 78 (2012).
5. M. Xin, W. S. Leong, Z. Chen, and S.-Y. Lan, Sci. Adv. **4**, e1701723 (2018).
6. P. Solano, P. Barberis-Blostein, F. K. Fatemi, L. A. Orozco, and S. L. Rolston, Nat. Commun. **8**, 1857 (2017).
7. CRYST³, EU project 964531, [cryst3.com](https://www.cryst3.com).
8. T. Kovachy, J. M. Hogan, A. Sugarbaker, S. M. Dickerson, C. A. Donnelly, C. Overstreet, and M. A. Kasevich, Phys. Rev. Lett. **114**, 143004 (2015).
9. Y. Wang, W. S. Leong, M. Xin, S. Chai, Z. Chen, S.-Y. Lan, T. Billotte, F. Amrani, B. Debord, and F. Benabid, Phys. Rev. Research **4**, L022058 (2022).

## License

MIT, see [`LICENSE`](LICENSE).
