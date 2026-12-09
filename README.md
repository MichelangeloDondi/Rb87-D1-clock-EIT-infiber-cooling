# EIT cooling of ⁸⁷Rb on the D1 clock transition in a hollow-core fiber

[![tests](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/actions/workflows/tests.yml/badge.svg)](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/actions/workflows/tests.yml) [![release](https://img.shields.io/github/v/release/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling)](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/releases) ![Python 3.12](https://img.shields.io/badge/python-3.12-blue) [![license: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

This study designs electromagnetically induced transparency (EIT) cooling of ⁸⁷Rb atoms in a 1064 nm lattice inside a hollow-core fiber, on the D1 line between the clock states |F = 1, m_F = −1⟩ and |F = 2, m_F = +1⟩. One laser and two modulators make every tone, and each chapter refines the model, from a three-level atom to the full D1 structure of a thermal cloud, and optimizes the settings again.

![EIT cooling of an atom in a fiber lattice](images/concept.png)

*(a) The control (+z, σ⁻), the probe (−z, σ⁺) and the field B in the fiber lattice. (b) The excitation spectrum at the optimum of chapter <!--v:concept_chapter-->7<!--/v-->: a dark carrier, and a narrow peak on the red sideband. (c) The mean axial occupation ⟨n⟩ there, from the default initial temperature, 200 µK radially and 30 µK axially; dashed, its stationary value.*

The model predicts:

* **One atom on the fiber axis** ([chapter <!--v:concept_chapter-->7<!--/v-->](07_f1_interference/README.md)): ⟨n⟩ falls from <!--v:concept_nstart-->1.68<!--/v--> to <!--v:concept_n10-->5.2 × 10⁻³<!--/v--> in 10 ms, with <!--v:concept_clock-->83<!--/v--> percent of the atoms in the clock pair.
* **Two field configurations** along the fiber, a choice of engineering ([Design choices](DESIGN.md#two-field-configurations)). Near zero field, at <!--v:track_B_low-->52<!--/v--> to <!--v:track_B_high-->59<!--/v--> mG, not at the 3.23 G clock field, a second Λ system cools as well and ⟨n⟩ is lowest, but <!--v:noise_clause-->a quasi-static field noise of 14 mG rms along each axis, at fixed laser frequencies, doubles ⟨n⟩<!--/v-->. At <!--v:hf_B-->+30.0 G<!--/v-->, the Zeeman shifts let the cooling tones empty the sublevels into which the atoms leak, and ⟨n⟩ = <!--v:hf_n10-->8.2 × 10⁻³<!--/v-->, <!--v:hf_factor-->1.58<!--/v--> times higher, rises by 10 percent only when the field moves by <!--v:hf_axial10-->0.6<!--/v--> G; with the tones held, it is the better choice above about <!--v:hf_cross-->17<!--/v--> mG rms of field noise along the fiber.
* **A thermal cloud** at 200 µK radially and 30 µK axially, as quantum trajectories on radial orbits ([chapter 10](10_trajectories/README.md)): ⟨n⟩ = <!--v:c10_n10-->(1.817 ± 0.033) × 10⁻²<!--/v--> for the atoms trapped after 10 ms, with <!--v:c10_clock-->86<!--/v--> percent in the clock pair; the error is statistical, and the numerical tests resolve changes of about <!--v:c10_num-->7<!--/v--> percent. The model keeps <!--v:c9_kept-->51.7<!--/v--> percent of the thermal distribution in the core, leaving out from the start the atoms above the depth of the trap and the bound atoms whose orbits reach the shallow edge of the core, and <!--v:c10_trapped-->97.9<!--/v--> percent of the atoms it keeps are still trapped after 10 ms.

**Status.** Atoms are trapped in the lattice; their transport into the core is under test. The first measurement, the axial trap frequency, tests the size of the guided mode, the strongest assumption.

| chapter | refinement |
|---|---|
| [0](00_theory/README.md) | closed-form theory |
| [1](01_three_level/README.md) | three-level model |
| [2](02_lattice_motion/README.md) | lattice-site motion |
| [3](03_d1_manifold/README.md) | sixteen D1 sublevels |
| [4](04_eom_aom/README.md) | one laser, two modulators |
| [5](05_stark_zeeman/README.md) | Zeeman and Stark shifts |
| [6](06_second_dark_state/README.md) | second dark resonance |
| [7](07_f1_interference/README.md) | F′ = 1 interference |
| [8](08_cloud/README.md) | frozen thermal cloud |
| [9](09_radial_motion/README.md) | radial orbits |
| [10](10_trajectories/README.md) | quantum trajectories |

Next: optical pumping into |F = 1, m_F = −1⟩, optimized together with the cooling; elliptical polarization; the interference of the decay channels; the anti-trapped excited state; and the size of the guided mode at 795 nm. New readers begin with [`START_HERE.md`](START_HERE.md).

## The refinements, chapter by chapter

![⟨n⟩ after 10 ms through the chapters](images/headline.png)

*__What each refinement costs, and what optimizing again recovers.__ ⟨n⟩ after 10 ms from the default initial temperature at the optimum of each chapter (filled circles, joined across chapters), and at the optimum of the previous chapter evaluated in the model of the chapter (open squares). The arrow and its factor are the gain from optimizing the settings again; the step from one filled circle to the next open square is the cost of the refinement at fixed settings.*

<!-- begin headline -->
| chapter | ⟨n⟩ after 10 ms, optimum of the previous chapter | ⟨n⟩ after 10 ms, optimum | P₀ after 10 ms | Δ/2π (MHz) | Ω_p/Ω_c |
|---|---|---|---|---|---|
| [1. Three-level model](01_three_level/README.md) | — | 1.0 × 10⁻⁴ | 0.9999 | 244.1 | 0.0136 |
| [2. Lattice-site motion](02_lattice_motion/README.md) | 9.8 × 10⁻² | 8.3 × 10⁻⁴ | 0.9994 | 104.1 | 0.0447 |
| [3. D1 manifold](03_d1_manifold/README.md) | 3.6 × 10⁻³ | 1.7 × 10⁻³ | 0.9987 | 80.8 | 0.0527 |
| [4. Single-laser tone generation](04_eom_aom/README.md) | 1.5 × 10⁻¹ | 3.3 × 10⁻² | 0.9778 | 28.5 | 0.1167 |
| [5. Zeeman and Stark shifts](05_stark_zeeman/README.md) | 2.6 × 10⁻² | 2.5 × 10⁻² | 0.9823 | 23.7 | 0.0948 |
| [6. Second dark resonance](06_second_dark_state/README.md) | 2.7 × 10⁻² | 5.0 × 10⁻³ | 0.9955 | 49.0 | 0.0707 |
| [7. F′ = 1 interference](07_f1_interference/README.md) | 5.4 × 10⁻³ | 5.2 × 10⁻³ | 0.9953 | 45.4 | 0.0689 |
| [8. Frozen three-dimensional cloud](08_cloud/README.md) | 1.1 | 1.0 × 10⁻¹ | 0.9285 | 32.4 | 0.2516 |
| [9. Radial motion](09_radial_motion/README.md) | 7.0 × 10⁻² | 2.9 × 10⁻² | 0.9787 | 37.6 | 0.1127 |
| [10. Quantum trajectories](10_trajectories/README.md) | (1.817 ± 0.033) × 10⁻² | (1.817 ± 0.033) × 10⁻² | 0.9846 | 37.6 | 0.1127 |
<!-- end headline -->

*⟨n⟩ after 10 ms from the default initial temperature, at the optimum of the previous chapter evaluated in the model of this chapter, and at this chapter's own optimum; the difference measures the weight of the refinement. P₀ is the axial ground-state population after 10 ms at the optimum, Δ the detuning of the control from its transition, positive above resonance, and Ω_p/Ω_c the ratio of the Rabi frequencies of the probe and the control. Up to chapter 7 the atom sits on the fiber axis; chapters 8 and 9 give means over the cloud from the default initial temperature, and chapter 10 the mean of its trajectories with their standard error; its search kept the settings of chapter 9, so that both columns give the trajectories there.*

The settings themselves move with each refinement (figure below). Once the second dark resonance enters, in chapter 6, the optimal field leaves the clock field of chapter 5 for <!--v:track_B_low-->52<!--/v--> to <!--v:track_B_high-->59<!--/v--> mG along the axis, which shifts the two-photon resonance of the second Λ system so that its narrow resonance, like that of the clock pair, lies on the red sideband. The back-reflection reaches its upper bound, R = <!--v:R_max-->0.5<!--/v-->, in every chapter that optimizes it, chapters <!--v:track_R-->4 to 9<!--/v-->, so that the bound, not the cooling, sets it; the chapters of the cloud hold it there with the acousto-optic frequency shift.

![The optimal settings from chapter to chapter](images/tracking.png)

*__The optimal settings from chapter to chapter__, for the default initial temperature: (a) the detuning of the control; (b) the Rabi frequencies of the control and the probe; (c) the two-photon detunings of the tones and between the light-shifted clock states; (d) the magnetic field along the fiber axis; (e) the frequency and (f) the index of the electro-optic modulator; (g) the forward power at the atoms; (h) the shift f_A of the acousto-optic modulator, which the backward beam passes twice in the order −1, with its drive frequency −f_A/2 on the right axis. Open markers are settings a chapter holds: the field of chapters 3 and 4, which have no Zeeman shifts, and of chapter 5, at the clock field; the acousto-optic frequency shift of chapter 10, at its value of chapter 9. The back-reflection, at its bound in every chapter from 4 on, is not drawn.*

### The cloud in three descriptions

Each description has its own optimum, and the three cool the same atoms: the radially bound atoms whose orbits stay inside the cut of the cloud, where the local depth falls to a tenth of its value on the axis. From the default initial temperature they are <!--v:c9_kept-->51.7<!--/v--> percent of the thermal distribution in the core; the atoms above the depth of the trap, <!--v:c9_unbound-->42.5<!--/v--> percent, and the bound atoms whose orbits reach beyond the cut count as lost ([Appendix 8B](08_cloud/details/APPENDIX.md#b-thermal-distribution-and-quadrature)). Frozen at thermal radial positions ([chapter 8](08_cloud/README.md)), the atoms cool as atoms at rest would, although each crosses the core tens of times in 10 ms. With the radial motion ([chapter 9](09_radial_motion/README.md)), each atom moves on its orbit under the radial force of its axial levels and cools at every instant as an atom at rest at its present position would: the cloud cools from ⟨n⟩ = <!--v:c9_nstart-->2.50<!--/v--> to <!--v:c9_n10-->2.9 × 10⁻²<!--/v--> in 10 ms, with <!--v:c9_P0-->98 percent<!--/v--> in the axial ground level. Followed as quantum trajectories with the transverse recoil of the photons ([chapter 10](10_trajectories/README.md)), the cloud cools to <!--v:c10_n10-->(1.817 ± 0.033) × 10⁻²<!--/v--> at <!--v:c10_where-->the optimum of chapter 9, which its own search, resolving changes of about 14 percent, did not move<!--/v-->, with <!--v:c10_P0-->98 percent<!--/v--> in the axial ground level; there, ⟨n⟩ after 10 ms of chapter 9 lies <!--v:c10_qs-->61 percent above<!--/v--> that of the trajectories, which differ from chapter 9 in the state each atom carries, in the force and in the loss of atoms that enter shallower sites ([the comparison](10_trajectories/details/CHECK.md)), and the trajectories replace it.

## Apparatus

![The loading of the atoms into the fiber and the path of the cooling light](images/setup.png)

*(a) Loading geometry, to scale: the molasses (radius 1.5 mm) above the fiber tip, and the 1/e² radius w(z) of the lattice beams (shaded cone) along which the moving lattice carries the atoms into the hollow core. The fiber is drawn with its measured cladding diameter of 316 µm and the 49 µm diameter of the circle inscribed in its hollow core. (b) Path of the 795 nm light. The forward beam carries the carrier and the upper sideband of a fiber electro-optic modulator; after a double pass through an acousto-optic modulator and a quarter-wave plate, a fraction R of its power returns through the fiber. (c) The cross section of the fiber to scale: cladding, kagome region and hollow core, with the 1/e² diameter of the mode that the model assumes (dashed).*

The lattice is the standing wave of two counter-propagating 1064 nm beams of <!--v:power-->500<!--/v--> mW each, with a 532 nm period. Each beam passes an acousto-optic modulator driven near <!--v:aom-->110<!--/v--> MHz; a small difference Δf between the two drive frequencies moves the lattice at λΔf/2, which makes it an optical conveyor belt. In the loading sequence the model assumes, the atoms are cooled in a molasses to <!--v:T_mol-->4<!--/v--> µK, <!--v:height-->7<!--/v--> mm above the fiber tip, loaded into the lattice there, and carried by the moving lattice into the fiber. In the apparatus, trapping in the lattice is demonstrated; the transport into the hollow core is under test.

Outside the fiber the lattice beams are Gaussian beams with their waist at the fiber tip, w₀ = <!--v:w0-->19<!--/v--> µm, the 1/e² radius of the guided mode. With the Rayleigh length z_R = πw₀²/λ = <!--v:zR-->1.07<!--/v--> mm, the beam radius at the molasses is <!--v:w_load-->126<!--/v--> µm, <!--v:compression-->6.6<!--/v--> times w₀, and the trap depth there is <!--v:depth_load-->12<!--/v--> µK. On the way into the fiber the axial trap frequency, which scales as 1/w, grows by this factor, and the radial one, which scales as 1/w², by its square. Adiabatic compression conserves T/ω along each direction, so the atoms would arrive at about <!--v:T_ax-->27<!--/v--> µK axially and <!--v:T_rad-->177<!--/v--> µK radially. The default initial temperature of every chapter, 200/30 µK (radial/axial), is a model input chosen to describe this estimated cloud.

In the fiber, ω_z/2π = <!--v:omega_z-->301.2<!--/v--> kHz and ω_r/2π = <!--v:omega_r-->3.33<!--/v--> kHz. Along the axis the Lamb–Dicke parameter of a 795 nm photon is η = <!--v:eta-->0.110<!--/v-->, and a 30 µK cloud has ⟨n⟩ = <!--v:nbar_z-->1.7<!--/v-->. Radially, a 200 µK cloud occupies about <!--v:nbar_r-->1252<!--/v--> quanta of the much weaker confinement, far from the Lamb–Dicke regime. This study therefore cools the axial motion only; radial cooling with the LP11 and LP21 fiber modes is under study in our group.

**The guided mode is the strongest assumption.** Every chapter takes the lattice and the cooling light in the fundamental mode of the hollow core, with the 1/e² radius w = <!--v:w0-->19<!--/v--> µm and the intensity profile J₀²(j₀₁r/a_c) of the fundamental mode of a circular hollow core of radius a_c. The radius w sets a_c = <!--v:a_c-->26.1<!--/v--> µm, beyond the <!--v:r_in-->24.5<!--/v--> µm radius of the circle inscribed in the core, where the model places the wall on which atoms are lost; a profile that vanishes on the inscribed circle would have w = <!--v:w_in-->17.8<!--/v--> µm and a lattice <!--v:deeper-->13<!--/v--> percent deeper at the same power. The fiber is an inhibited-coupling hollow-core photonic crystal fiber with a kagome-lattice cladding and a negative-curvature (hypocycloid) core contour [1]: the circle inscribed in the core is 49 µm in diameter, the kagome region 122 µm and the cladding 316 µm, and the core guides many modes. In a 50 cm test fiber outside vacuum, 1064 nm light coupled into a nearly Gaussian mode with a transmission of 96 to 97 percent left the fiber with an intensity that was nearly flat over a wide part of the core. In the fiber that holds the atoms, under operating conditions, the most efficient coupling of nearly Gaussian modes was usually reached for a guided mode smaller than the fundamental one and displaced by a few micrometers from the axis. The trap depth, the axial and radial frequencies and every Rabi frequency follow from w, and chapters 8 to 10 show how strongly the cooling depends on the local intensity; the axial trap frequency tests the assumption ([From prediction to measurement](#from-prediction-to-measurement)).

### Imaging the fiber face to align the launch

A microscope built for this apparatus by the author images the end face of the fiber during the alignment. The wide view locates the microstructured region within the cladding; for the closer view, LED light coupled into the far end of the fiber at about 20° makes the negative-curvature contour of the core and the surrounding kagome cells visible on the camera.

<p><img src="images/apparatus/fiber_facet_wide.jpg" alt="Wide microscope view of the fiber face: the cladding and the central kagome structure" width="31%"> &nbsp; <img src="images/apparatus/fiber_facet_core.jpg" alt="Closer microscope view resolving the negative-curvature core boundary and the kagome cells" width="60%"></p>

*__The fiber face under the microscope.__ Left, the whole facet; right, the core under oblique illumination, whose fringes belong to this imaging arrangement. The images of guided light below are taken at 1064 nm; the profile at 795 nm has not been measured. The [image of the cross section](images/apparatus/fiber_cross_section.jpg), by M. Popenda (GLOphotonics), gives the radii of the cladding, 158 µm, and of the kagome region, 61 µm; the core diameter is (49 ± 1) µm. Microscope images: M. Dondi.*

<p><img src="images/apparatus/guided_mode_in_core.png" alt="1064 nm light guided in the hollow core, with the kagome cells lit around it, in the false colors of the camera" width="45%"> &nbsp; <img src="images/apparatus/guided_mode_closeup.jpg" alt="A closer image of the 1064 nm light guided in the core" width="45%"></p>

*__1064 nm light guided in the hollow core__, imaged at the end face of the fiber. Left, with the kagome region lit around the core; the camera renders the brightest part of the image in false colors. Right, a closer image of the guided light. A reflecting surface in the imaging path superimposed straight interference fringes on both images, which a two-dimensional Fourier notch filter suppressed ([`tools/fringe_filter.py`](tools/fringe_filter.py)); the [unfiltered images](images/apparatus/unfiltered/) and the fringe frequencies removed are stored beside them. Images: M. Dondi.*

### Aligning the fluorescence readout of the trap

<img src="images/apparatus/mot_chamber_viewport.jpg" alt="The vacuum chamber through a viewport during the alignment of the fluorescence collection" width="340">

*An auxiliary beam registers the collection lens and the photodiode with the region of the magneto-optical trap; this photograph through a viewport records the alignment step. Image: M. Dondi.*

The photodiode counts the atoms through their fluorescence. An atom number measured with the axial temperature separates cooling from the selective loss of hot atoms.

## Approximations and initial temperatures

The approximations weigh differently for the three initial temperatures, since a hotter cloud fills higher levels of the site and spreads further from the axis.

<!-- begin approximations -->
| approximation | where it holds | colder, 100/15 µK | default, 200/30 µK | hotter, 400/60 µK |
|---|---|---|---|---|
| harmonic axial motion, 37 levels below the depth | chapter 1; the 46 bound states of the site from chapter 2 | ⟨n⟩ = 0.617, in the site 0.632 | ⟨n⟩ = 1.615, in the site 1.680 | ⟨n⟩ = 3.670, in the site 3.969 |
| Lamb–Dicke expansion, (2η)²(2⟨n⟩ + 1) ≪ 1, at the thermal ⟨n⟩ of the lattice site | the closed forms of chapter 0; the master equation from chapter 1 does not expand | 0.11 | 0.21 | 0.43 |
| only the bound levels: the start restricted to them, an atom recoiled above them lost | every chapter | highest bound level populated at 9 × 10⁻¹⁶ of the lowest; lost in 10 ms: < 10⁻⁹ | highest bound level populated at 3 × 10⁻⁸ of the lowest; lost in 10 ms: 6.2 × 10⁻⁸ | highest bound level populated at 2 × 10⁻⁴ of the lowest; lost in 10 ms: 9.4 × 10⁻⁵ |
| atoms on the fiber axis, at the bottom of a site | chapters 1 to 7; distributed from chapter 8 | radial rms size 4.7 µm | radial rms size 6.6 µm | radial rms size 9.4 µm |
| radial motion not cooled | every chapter; radial cooling with the LP11 and LP21 modes is studied separately | about 626 radial quanta | about 1252 radial quanta | about 2505 radial quanta |

*Table. The approximations of the model and their weight for each initial temperature. The losses are those of the optimum of chapter 7.*
<!-- end approximations -->

*Chapter 1 keeps harmonic levels up to the trap depth, which the real site does not have; from chapter 2 the bound states of the site replace them. In every chapter the thermal state is restricted to the bound levels, an atom recoiled above them counts as lost, and ⟨n⟩ refers to the atoms still trapped.*

**Independent atoms.** Every chapter computes one atom at a time. The model assumes at most one atom per lattice site, so that the atoms do not collide, and it neglects their interaction through the light they scatter into the guided mode, which grows with the number of atoms per unit length. The results therefore hold for a dilute filling of the lattice.

**Initial state.** Every atom starts in the sublevel \|F = 1, m_F = −1⟩, with every other sublevel empty, as after a complete optical pumping, which the model does not include; its motion starts in the thermal distributions that the adiabatic loading of the molasses gives ([Apparatus](#apparatus)): a thermal occupation of the axial levels at the axial temperature and, from chapter 8, a thermal radial distribution at the radial temperature. Nothing thermalizes the atoms afterwards, since they do not collide; the radial and axial motions are coupled only through the local depth of the site, which sets the axial levels at each radius and adds their energy to the radial potential ([chapter 9](09_radial_motion/README.md)). The three initial temperatures test how much the results depend on this starting point.

## From prediction to measurement

Each prediction of the study depends on settings and calibrations that an experiment controls. The table pairs each with the measurement that tests it and the decision that measurement informs; the values that only the apparatus can supply are marked as such.

| control or uncertainty | measurement | decision it informs |
|---|---|---|
| size and centering of the guided mode (the model assumes w = 19 µm) | the axial trap frequency by motional sideband spectroscopy, at two lattice powers and at two launch settings including the one of best transmission; near-field images of both beams (to be measured) | whether the trap depth, ω_z and the Rabi frequencies of the model hold; a change of ω_z at equal delivered power discriminates between mode assumptions |
| two-photon detuning and optical powers at the atoms | the modulator frequencies and the in-fiber powers calibrated independently (to be measured); a scan of the two-photon detuning at fixed powers, with a motional observable before and after the cooling pulse | whether the measured width and optimum are those of the narrow resonance (the Fano figure of each chapter) or the effect of a power drift |
| axial field and field noise | the field calibrated on the clock pair or on the second Λ system by microwave or Raman spectroscopy; the field noise recorded over the 10 ms of cooling and between calibrations (to be measured) | the shielding the optimum near zero field needs (chapters 6 and 7: at fixed laser frequencies, ⟨n⟩ doubles for a quasi-static noise of <!--v:noise_axial-->25<!--/v--> mG rms along the axis, see [Known limitations](#known-limitations)), or the choice of the optimum at high field |
| axial state and survival | axial thermometry by sideband asymmetry together with the number of surviving atoms | whether an apparent cooling is cooling, or the loss of hot atoms or optical pumping |
| radial extent of the cloud | the radial temperature after transport and the atom number in the fiber (to be measured) | which part of the cloud the prediction for an atom on the axis describes (chapters 8 to 10) |

## Known limitations

Every chapter states its model on its own pages. What all of them assume, and what none of them yet includes, is gathered here, with its effect where it has been computed.

**The start.**

* **The internal state.** Every atom starts in \|1,−1⟩, one state of the clock pair, as after a complete optical pumping, which the model does not include. The cooling tones pump an atom from the other sublevels themselves: started instead with equal populations over F = 1, over F = 2 or over all eight ground sublevels, without coherence, ⟨n⟩ after 10 ms changes by <!--v:start_F1-->+10<!--/v-->, <!--v:start_F2-->+8<!--/v--> and <!--v:start_all-->+9<!--/v--> percent for an atom on the fiber axis at the optimum of chapter 7 ([chapter 7, Initial internal state](07_f1_interference/details/OPTIMUM.md#initial-internal-state)), and by <!--v:start_cloud-->−1<!--/v--> percent at the optimum of chapter 8, in which each atom of the cloud stays at its radius ([chapter 8, Initial internal state](08_cloud/details/OPTIMUM.md#initial-internal-state)).
* **The temperatures.** The atoms start in thermal distributions at 200 µK radially and 30 µK axially, the temperatures that the adiabatic compression of the molasses into the fiber gives ([Apparatus](#apparatus)); the transport into the fiber is taken to be slow enough for the compression to be adiabatic. Chapters 1 to 7 also start from 100/15 µK and 400/60 µK.

**The cloud of chapters 8 to 10.**

* **Which atoms.** Of the thermal distribution in the core, the atoms above the depth of the trap, <!--v:c9_unbound-->42.5<!--/v--> percent, are never trapped. Of the bound atoms, the model follows those whose radial orbits stay inside the radius where the local depth falls to a tenth of its value on the axis: <!--v:c9_kept-->51.7<!--/v--> percent of the thermal distribution. The bound atoms whose orbits reach beyond it, into the shallow edge of the core where the cooling is weakest, are left out, so that ⟨n⟩ describes the atoms of the inner core; an experiment would also detect those of the edge. Moved to the wall of the core, the cut keeps <!--v:c9_cut_kept-->57.4<!--/v--> instead of <!--v:c9_cut_kept0-->51.7<!--/v--> percent, and ⟨n⟩ after 10 ms of chapter 9 <!--v:c9_cut_effect-->rises by 10 percent<!--/v--> ([chapter 9, Validation](09_radial_motion/details/VALIDATION.md#the-model)).
* **The wall and the losses.** Chapter 10 follows each of these atoms wherever its orbit goes and loses it in three ways only: on the wall of the core, which an atom reaches only after the transverse recoil of its photons has raised its radial energy; by a recoil above the bound axial levels of its site; and on entering a site that binds fewer axial levels than the atom occupies, the population of the levels no longer bound being the probability of the loss. After 10 ms <!--v:c10_lost-->2.1<!--/v--> percent of the atoms are lost, most of them early, the hottest of the start. ⟨n⟩ is the mean over the atoms still trapped, and a lost atom is only counted: the model does not follow an escape.
* **Three descriptions.** Chapter 8 freezes each atom at its radius, chapter 9 moves it but lets its ⟨n⟩ relax as that of an atom at rest at its present radius, and chapter 10 follows its whole state ([The cloud in three descriptions](#the-cloud-in-three-descriptions)).

**What no chapter includes.**

* **The excited state and its decay.** The lattice repels the excited state, whose polarizability at 1064 nm is negative; the model includes its light shift but lets the excited atom move in the potential of the ground state. Each excited sublevel decays on its own, without the interference between the decays of \|2′⟩ and \|1′⟩ into the same ground sublevel ([chapter 7, Appendix A](07_f1_interference/details/APPENDIX.md)).
* **Technical heating.** The model has no technical heating. Fluctuations of the lattice intensity at twice the axial frequency heat the axial motion at the rate π²ν²S(2ν) times its energy, with ν = ω_z/2π and S the one-sided spectrum of the relative intensity noise [2]: at −115 dB/Hz near 600 kHz this adds about 1.5 quanta per second near the axial ground level, which the cooling must remove. A beat between the fundamental and higher-order guided modes of the lattice would change the depth from site to site along the fiber.
* **The polarizations.** Each beam is taken as purely σ⁺ or σ⁻ about the field. A share of the opposite polarization in the probe would drive \|1,−1⟩ → \|2′,−2⟩ out of the dark state, as a field across the fiber does.
* **The back-reflection.** Every optimum from chapter 4 on sits at the largest back-reflection allowed, R = <!--v:R_max-->0.5<!--/v-->, which rests on the efficiencies of the double pass and of the coupling back into the fiber ([Design choices](DESIGN.md#back-reflection-and-the-acousto-optic-frequency-shift)).
* **The guided mode.** Every chapter assumes the fundamental mode with w = 19 µm, centered on the axis; the axial trap frequency tests this assumption ([From prediction to measurement](#from-prediction-to-measurement)).
* **Field noise.** The averages over the field noise of chapters 6 and 7 hold the field constant during each 10 ms of cooling, which describes drifts and noise slower than the cooling; noise at the line frequency changes within one cooling and needs a field that varies in the master equation. Whether the tones follow the field or keep their laboratory frequencies changes ⟨n⟩ within ±30 mG of the optimum, and its averages over a noise of up to 10 mG rms, by at most <!--v:held_max-->1.0<!--/v--> percent.
* **The searches.** Each search stops when no step lowers log⟨n⟩ by more than 10⁻⁴. Its tolerances place an optimum to a few tenths of a percent in ⟨n⟩ and its field to about 10 mG, less than the approximations above, so that the pages give ⟨n⟩ at an optimum to two significant figures. Each chapter begins its search at the optimum of the previous one; chapters 6 and 7 also search from other starts, which find the [second field configuration](DESIGN.md#two-field-configurations).
* **The scans in two-photon detuning.** The tolerance panels of the optimum figure of each chapter move the two-photon detuning with the other search coordinates held, so the optical powers change by a few percent along the scan. A scan at fixed laboratory powers predicts the corresponding measurement more directly.

## Applications

Cold atoms in a hollow-core fiber interact with guided light over centimeters, in a mode a few tens of micrometers across, inside a structure that can be sealed and made compact. The platform has been used or proposed for slow light and all-optical switching at low light levels [3], a broadband optical memory in a vapor-filled hollow-core fiber at room temperature [4], Lamb–Dicke spectroscopy of atoms in a fiber lattice toward a fiber-based lattice clock [5], and atom interferometry for inertial sensing and gravimetry [6], which laser cooling inside the fiber has extended [7]; collective emission into the guided mode could also drive an active clock, whose principle has been shown with atoms in an optical cavity [8]. The guided mode also mediates superradiance and subradiance among atoms far apart along it, as observed with atoms near an optical nanofiber [9]. Cooling the axial motion to its ground state benefits each of these: it reduces motional dephasing in a memory, fixes the atoms at well-defined positions along the mode, reduces the motional effects on clock transitions, and gives an interferometer a narrow initial momentum spread, which delta-kick cooling can narrow further [10]. This work is part of the EU project CRYST³ [11], which aims at cold atoms hermetically sealed inside a microstructured optical fiber for compact quantum sensors.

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

[`run_checks.py`](run_checks.py) runs the tests of the shared code in [`core/`](core/), the self-tests of the tools in [`tools/`](tools/) and the checks of every chapter, one line per check; `run_checks.py core` or `run_checks.py 01` restricts it to the shared code and the tools, or to one chapter. Since every chapter stores its results in `results/`, the checks of a chapter take minutes to tens of minutes, mostly for one recomputation of ⟨n⟩ at its stored optimum, instead of the hours of the full computation. To recompute a chapter:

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
| 6 | about seven hours, one of them for the field study | 14 | below 0.3 GB |
| 7 | about six hours, one of them for the field study | 14 | below 0.5 GB |
| 8 | about sixteen hours for the default initial temperature | 1 to 6 | below 0.5 GB |
| 9 | about seven hours for the default initial temperature | 4 to 8 | below 0.5 GB |
| 10 | about eight hours for the default initial temperature | 8 | below 0.8 GB |

`RUN_WORKERS` sets the number of processes (default 8). Each `run.py` lists its stages in its docstring and, without arguments, runs them in the order that produced the stored results; a single stage runs as `python run.py optimum:hotter`. The linear algebra must use one thread per process, which `run.py` enforces through `OPENBLAS_NUM_THREADS`, `OMP_NUM_THREADS` and `VECLIB_MAXIMUM_THREADS`. The figures and the generated numbers of this page come from the stored results through [`core/figures.py`](core/figures.py) (`concept_figure`, `headline_figure`, `tracking_figure`, `setup_figure`) and [`core/pages.py`](core/pages.py), which every chapter's `plots.py` runs after drawing its own figures.

The modeling choices, from the lattice power to the limits of the modulators, are in [`config.py`](config.py) and may be changed to explore another configuration; the chapters must then be recomputed. Physical constants and atomic data are in [`core/constants.py`](core/constants.py), each with its source, and are not meant to be edited; [Appendix 3F](03_d1_manifold/details/APPENDIX.md#f-atomic-data) lists the atomic data with their uncertainties and primary sources, most of them through Steck's compilation [12].

## Author

Michelangelo Dondi, PhD candidate in experimental cold-atom physics at the University of Bologna (EU project CRYST³), working on transporting and cooling cold ⁸⁷Rb atoms in hollow-core fibers.

This repository was developed with the assistance of Claude Code for coding, documentation and workflow support. The modeling and the scientific decisions are my own.

## Acknowledgments

I thank Francesco Minardi for PhD supervision and scientific discussions.

## Citation

Cite the version used, through [`CITATION.cff`](CITATION.cff) or the [releases](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/releases); [`CHANGELOG.md`](CHANGELOG.md) lists what each version contains.

michelangelo.dondi@unibo.it · [ORCID 0009-0006-9050-2881](https://orcid.org/0009-0006-9050-2881)

## References

1. B. Debord, M. Alharbi, T. Bradley, C. Fourcade-Dutin, Y. Y. Wang, L. Vincetti, F. Gérôme, and F. Benabid, Opt. Express **21**, 28597 (2013).
2. T. A. Savard, K. M. O'Hara, and J. E. Thomas, Phys. Rev. A **56**, R1095 (1997).
3. M. Bajcsy, S. Hofferberth, V. Balic, T. Peyronel, M. Hafezi, A. S. Zibrov, V. Vuletić, and M. D. Lukin, Phys. Rev. Lett. **102**, 203902 (2009).
4. M. R. Sprague, P. S. Michelberger, T. F. M. Champion, D. G. England, J. Nunn, X.-M. Jin, W. S. Kolthammer, A. Abdolvand, P. St. J. Russell, and I. A. Walmsley, Nat. Photonics **8**, 287 (2014).
5. S. Okaba, T. Takano, F. Benabid, T. Bradley, L. Vincetti, Z. Maizelis, V. Yampol'skii, F. Nori, and H. Katori, Nat. Commun. **5**, 4096 (2014).
6. M. Xin, W. S. Leong, Z. Chen, and S.-Y. Lan, Sci. Adv. **4**, e1701723 (2018).
7. Y. Wang, W. S. Leong, M. Xin, S. Chai, Z. Chen, S.-Y. Lan, T. Billotte, F. Amrani, B. Debord, and F. Benabid, Phys. Rev. Research **4**, L022058 (2022).
8. J. G. Bohnet, Z. Chen, J. M. Weiner, D. Meiser, M. J. Holland, and J. K. Thompson, Nature **484**, 78 (2012).
9. P. Solano, P. Barberis-Blostein, F. K. Fatemi, L. A. Orozco, and S. L. Rolston, Nat. Commun. **8**, 1857 (2017).
10. T. Kovachy, J. M. Hogan, A. Sugarbaker, S. M. Dickerson, C. A. Donnelly, C. Overstreet, and M. A. Kasevich, Phys. Rev. Lett. **114**, 143004 (2015).
11. CRYST³, EU project 964531, [cryst3.com](https://www.cryst3.com).
12. D. A. Steck, *Rubidium 87 D Line Data*, revision 2.3.4 (2025), [steck.us/alkalidata](https://steck.us/alkalidata).

## License

MIT, see [`LICENSE`](LICENSE).
