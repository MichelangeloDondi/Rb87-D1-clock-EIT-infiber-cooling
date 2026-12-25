# A design for EIT cooling of ⁸⁷Rb to the axial ground state in a hollow-core fiber

[![tests](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/actions/workflows/tests.yml/badge.svg)](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/actions/workflows/tests.yml) [![release](https://img.shields.io/github/v/release/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling)](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/releases) ![Python 3.12](https://img.shields.io/badge/python-3.12-blue) [![license: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

I designed and built a 1064 nm optical conveyor belt to transport ⁸⁷Rb atoms into a hollow-core fiber. We have trapped atoms above the fiber tip and are testing transport into the core. I designed a scheme to cool these atoms inside the fiber by electromagnetically induced transparency (EIT). The model grows from a three-level atom to every sublevel of the D1 and D2 lines, in a cloud that moves through the core. It diagonalizes their hyperfine, Zeeman and lattice Stark terms together.

![EIT cooling of ⁸⁷Rb atoms in the fiber lattice](images/concept.png)

*__Fig. 1. EIT cooling of ⁸⁷Rb atoms in the fiber lattice.__ (a) The control (+z, σ⁻) and the probe (−z, σ⁺) run along the fiber and the magnetic field B. The atoms sit in the sites of the lattice, at different distances r from the axis. (b) The computed excitation of the probe for one atom on the axis. The transition n = 1 → 0 samples it at +<!--v:concept_sideband-->299<!--/v--> kHz and cools. Its reverse heats and is <!--v:concept_ratio-->834<!--/v--> times weaker ([chapter <!--v:concept_chapter-->7<!--/v-->](chapters/07_f1_interference/README.md#the-two-paths-of-each-λ-system)). (c) ⟨n⟩ of the moving cloud against time for the three designs of Fig. 3.*

The design to build now cools on the D2 line, the line of our 780 nm lasers. One laser, one electro-optic modulator (EOM) and one acousto-optic modulator (AOM) make all its cooling light. [Quantum trajectories](chapters/13_second_drive/README.md) of the moving cloud predict a mean axial occupation **⟨n⟩ ≈ <!--v:design_round-->0.03<!--/v--> after 10 ms**. Inside a hollow-core fiber the measured benchmark is 0.25, reached by Raman sideband cooling of ⁸⁵Rb ([experiment](docs/APPLICATIONS.md#comparison-with-measured-raman-sideband-cooling)).

EIT cooling has brought trapped ions and neutral atoms near the motional ground state, also in optical lattices ([Sect. T.1](theory/two_level_atom.md#t1-motivation)). This study proposes it for the axial motion inside the fiber, where the motion limits how well light is stored in the atoms and retrieved ([applications](docs/APPLICATIONS.md)). Our group is also studying radial cooling with the control beam in the LP11 and LP21 modes of the fiber.

## Results

Fig. 2 compares the best configurations of the study by the mean ⟨n⟩ between 7 and 10 ms of cooling. Every prediction starts from a thermal cloud at 200/30 µK (radial/axial). It assumes that half of the light returns, that all the light is in the LP₀₁ mode with pure circular polarization, and that each site holds one atom. The lasers and the lattice have no noise. [Limitations](docs/LIMITATIONS.md#main-assumptions) gives a test of each assumption.

![The mean axial occupation of the best configurations of ⁸⁷Rb and of ⁸⁵Rb in pure light, at 20 dB and over the unmeasured apparatus, and what each configuration adds to the laboratory](images/results.png)

*__Fig. 2. The best configurations.__ Each row names the ground sublevels |F,m_F⟩ that the light joins. Triangles stand for ⁸⁵Rb and stars for free tones from AOMs. (a) ⟨n⟩ of the moving cloud in pure light and at an extinction ratio of 20 dB. The bands hold 68 percent of the apparatus that the laboratory may have, with the median as a line. (b) The share of the atoms in the sublevel of the probe and the additions to a 780 nm laser, an EOM with one drive, an AOM in double pass and a pair of coils. The level counts these additions, with a field held to 1 G as none.*

- The clock pair |1,−1⟩, |2,+1⟩ on the D2 line with a second tone on the EOM is the design to build now (Fig. 3a). It reaches ⟨n⟩ = <!--v:best_tone-->0.027<!--/v-->, with <!--v:design_ground-->95 percent<!--/v--> of the atoms in the axial ground level. The returned light, light in the LP₀₂ mode and one sideband of the EOM limit it (chapters [16](chapters/16_light_powers/README.md), [19](chapters/19_guided_mode/README.md) and [32](chapters/32_free_tones/README.md)).
- The stretched pair |1,+1⟩, |2,+1⟩ on the D2 line reaches <!--v:best_d2_pair-->0.011<!--/v-->. It needs a field of <!--v:st_field_D2-->29<!--/v--> G that repeats within 10 mG and an extinction ratio above <!--v:st_same_dB-->18<!--/v--> dB ([chapters 17](chapters/17_stretched_pair/README.md) and [29](chapters/29_field_noise/README.md)).
- The clock pair on the D1 line without a pump is the model system (Fig. 3b). It reaches <!--v:best_d1-->0.018<!--/v--> near zero field and needs the purest light ([chapters 10](chapters/10_trajectories/README.md) and [14](chapters/14_polarization/README.md)).
- A pump laser at 780 nm takes this pair to 3.23 G, where the field may err by a gauss (Fig. 3c). It reaches <!--v:best_later-->0.023<!--/v-->. It needs a laser on each line ([chapter 12](chapters/12_pump_laser/README.md)). This is the long-term design, since one probe cools <!--v:od_more-->6<!--/v--> times more atoms on the D1 line ([chapter 26](chapters/26_optical_depth/README.md)).
- The stretched pair on the D1 line reaches <!--v:best_d1_pair-->0.011<!--/v--> and is the coldest at 20 dB with the EOM. It needs a field of <!--v:best_field_d1-->47<!--/v--> G that repeats within 20 mG ([chapter 17](chapters/17_stretched_pair/README.md)).
- AOMs in place of the EOM free the frequency and the power of every tone ([chapter 33](chapters/33_aom_light/README.md)). On the D2 line the clock pair then reaches <!--v:free_d2_clock-->0.012<!--/v--> and the stretched pair <!--v:free_d2_stretched-->0.0057<!--/v--> ([chapter 32](chapters/32_free_tones/README.md)). On the D1 line the stretched pair reaches <!--v:free_d1_stretched-->0.0093<!--/v-->, and the clock pair with a second probe <!--v:free_d1_probes-->0.0074<!--/v--> ([chapter 34](chapters/34_cooling_channels/README.md)). This light is the next step of the design.
- ⁸⁵Rb ends hotter. Its stretched pair |2,+2⟩, |3,+2⟩ reaches <!--v:best_85_d2-->0.022<!--/v--> on the D2 line and <!--v:best_85_d1-->0.016<!--/v--> on the D1 line ([chapter 31](chapters/31_rubidium85/README.md)).

![The three designs and their tolerance to the magnetic field](images/designs.png)

*__Fig. 3. Three designs.__ (a) The design to build now, with two drives on the EOM. (b) The model system, without a pump. (c) The long-term design, with a pump laser at 780 nm. (d) ⟨n⟩ of the moving cloud against the error of the field along the fiber.*

Over the unmeasured properties of the apparatus the median ⟨n⟩ of the design to build now is <!--v:ap_median_tone-->0.14<!--/v-->, with 68 percent of the cases between <!--v:ap_low_tone-->0.074<!--/v--> and <!--v:ap_high_tone-->0.23<!--/v--> ([chapter 24](chapters/24_tolerances/README.md)). A better coupling lowers the median to <!--v:ap_coupled_tone-->0.053<!--/v-->. A lattice at 852 nm would lower ⟨n⟩ to <!--v:best_other-->0.017<!--/v--> ([below](#the-lattice-and-the-number-of-atoms)).

The atoms should reach the core at about <!--v:tr_r-->100<!--/v-->/<!--v:tr_z-->17<!--/v--> µK, with <!--v:tr_followed-->98<!--/v--> percent on bound orbits inside it ([chapter 20](chapters/20_transport/README.md)). Of the cloud at 200/30 µK <!--v:c9_kept-->51.7<!--/v--> percent are on such orbits. The temperature in the core is not measured yet.

## Apparatus

The atoms are cooled in a magneto-optical trap and an optical molasses to about <!--v:T_mol-->4<!--/v--> µK, then trapped in the 1064 nm lattice above the fiber tip (Figs. 4 and 5). The light at 780 nm comes from the all-fiber laser system that I co-developed ([Marchesini et al. 2024](https://doi.org/10.1364/OPTCON.525738)). I operate this apparatus. I built the microscope that images the fiber face, with which I align the light into the fiber.

![The path of the cooling light and the loading of the atoms](images/setup.png)

*__Fig. 4. The path of the cooling light and the loading of the atoms.__ (a) The optics I designed for the D2 line. The width of each line follows the logarithm of its power, for 70 percent coupled at each entry into the hollow core and 85 percent diffracted at each pass of the AOM ([details](docs/MODULATORS.md#the-path-of-the-cooling-light)). (b) The molasses and the lattice beams above the fiber tip, to scale ([details](docs/APPARATUS.md#optical-lattice-and-atom-loading)). (c) The computed spectrum of the light at the atoms, over an assumed detector noise. (d) The fiber face.*

![⁸⁷Rb atoms trapped in the 1064 nm lattice above the fiber tip](images/apparatus/atoms_in_lattice_40ms.png)

*__Fig. 5. ⁸⁷Rb atoms trapped in the 1064 nm lattice above the fiber tip.__ The atoms form the bright column along the lattice beams 40 ms after their loading, with the background subtracted. One camera pixel spans about 11 µm at the atoms on both axes. The axis x runs from the peak of the profile across the column and z from the bottom edge of the frame ([drawing](tools/lattice_image.py)). Image courtesy of L. Razzai and F. Nasoni, University of Bologna.*

In a 50 cm test fiber outside vacuum I reached 96 to 97 percent transmission of the light coupled into it. The fiber in the vacuum chamber first transmitted more than 50 percent at 1064 nm, both couplings included, and about 20 percent six months later ([guided mode](docs/APPARATUS.md#the-guided-mode)).

<details>
<summary><b>The trap, the fiber face and the guided light (Figs. 6 to 11)</b></summary>

![The magneto-optical trap through a viewport of the vacuum chamber](images/apparatus/mot_chamber_viewport.jpg)

*__Fig. 6. The magneto-optical trap, through a viewport of the vacuum chamber.__ The thin straight line is a resonant 780 nm beam focused on the trap. It marked the axis on which the photodiode that monitors the trap and its collection lens were aligned.*

![The fiber face, under my microscope and a second camera](images/apparatus/fiber_face.png)

*__Fig. 7. The fiber face.__ (a) Guided 1064 nm light in the test fiber of Fig. 8 under my microscope. (b) The core under a second camera ([processing](docs/APPARATUS.md#independent-imaging-of-the-test-fiber)). (c) The core in LED light under my microscope ([dimensions](docs/APPARATUS.md#the-guided-mode)).*

The fiber in the vacuum chamber is about 1.5 m long. I designed and characterized the coupling at both of its ends and aligned it under a horizontal microscope of about 40× magnification, with the transmitted power read in real time. Its transmission includes the coupling at both ends, so that it does not locate the loss ([guided mode](docs/APPARATUS.md#the-guided-mode)). I photographed the light of the test fiber with the laser set to 6.5 W (Figs. 8 and 9) and to 10 W (Figs. 10 and 11). The power in the fiber was much lower, so that the camera did not saturate.

![The guided 1064 nm light, against a Gaussian and a rounded hexagonal mode, with the residuals of both fits](images/apparatus/profiles/6.5W__20_3d.png)

*__Fig. 8. The guided 1064 nm light at 96 to 97 percent transmission, against a Gaussian and a flat-topped hexagonal mode with rounded corners.__ The photograph (a to c), the two fits (d and e) and their residuals (f and g) ([details](docs/APPARATUS.md#transverse-intensity-profile)).*

![The profile of the guided light along six cuts, with the laser at 6.5 W](images/apparatus/profiles/6.5W__20.png)

*__Fig. 9. The guided light along six cuts, with the laser at 6.5 W.__ (a) The fitted hexagons and the cuts. (b to i) The residuals and the intensity along each cut.*

![The guided light with the laser at 10 W, in three dimensions](images/apparatus/profiles/10W__3_3d.png)

*__Fig. 10. The guided light with the laser at 10 W, against a Gaussian and a flat-topped hexagonal mode with rounded corners.__ As Fig. 8.*

![The profile of the guided light along six cuts, with the laser at 10 W](images/apparatus/profiles/10W__3.png)

*__Fig. 11. The guided light along six cuts, with the laser at 10 W.__ As Fig. 9.*

</details>

## Predicted clouds

Chapters 11 to 13 follow the moving cloud on both lines, without a pump and with each of two pumps, and chapter 17 takes a stretched pair (Fig. 12). On the D2 line near zero field <!--v:d2_zero-->42<!--/v--> percent of the atoms end in |1,0⟩. The second tone on the EOM returns them to the clock pair at 3.23 G, and ⟨n⟩ falls from <!--v:d2_cloud-->(4.7 ± 0.1) × 10⁻²<!--/v--> to <!--v:design_now-->(2.7 ± 0.1) × 10⁻²<!--/v-->. There an error of a gauss along the fiber changes it by at most <!--v:design_field-->7<!--/v--> percent, and a stray field across it may reach a tenth of a gauss ([tolerance](chapters/13_second_drive/README.md#tolerance-to-the-field)).

![The mean axial occupation and the survival of ten predicted clouds](images/clouds.png)

*__Fig. 12. The predicted clouds after 10 ms of cooling.__ (a) ⟨n⟩ of all the atoms still trapped, and of those that a Raman pulse addresses, in |1,−1⟩ or for the stretched pair in |1,+1⟩. The open markers give the value that the pulse reads. (b) The share of the atoms that end trapped in the axial ground level. Every cloud starts at 200/30 µK (radial/axial).*

A Raman pulse from one further laser near 781 nm can test these predictions inside the fiber ([chapter 15](chapters/15_raman_thermometry/README.md)). It addresses the atoms in |1,−1⟩ and reads <!--v:th_clouds_now-->0.8<!--/v--> times the ⟨n⟩ of the D2 design. When the cooling light first cleans the sublevels, ⟨n⟩ is <!--v:rt_factor-->1.02 ± 0.05<!--/v--> times the reading in light of at least 20 dB ([chapter 30](chapters/30_thermometry_claims/README.md)). The next measurements are the transport of the atoms into the core and their number and temperature there ([experimental steps](docs/APPLICATIONS.md#experimental-steps)).

## Residual heating

One atom on the axis of the D1 line cools to ⟨n⟩ = <!--v:concept_n10-->5.2 × 10⁻³<!--/v--> in 10 ms, five times the EIT limit of a three-level atom ([chapter 7](chapters/07_f1_interference/README.md)). Fig. 13 shows what raises ⟨n⟩ and what removes each source. Each remedy has a cost, from a synthesizer to a second laser ([limitations](docs/LIMITATIONS.md#sources-of-residual-heating)).

![By how much each source of residual heat raises the mean axial occupation, and what removes it](images/limits.png)

*__Fig. 13. What raises ⟨n⟩ and what removes it.__ The factor of each source on ⟨n⟩ after 10 ms, for one atom on the axis. The second bar compares the moving cloud with this atom, and the brown bar the D2 line with the D1 line near zero field. The factors do not multiply.*

## Comparison of four configurations

The energy of the clock pair hardly moves with the field. A stretched pair, |1,+1⟩ and |2,+1⟩, gives this up and cools further on both lines ([chapter 17](chapters/17_stretched_pair/README.md)). Both beams are then σ⁺, and on the D2 line the field stands at <!--v:st_angle_D2-->11<!--/v-->° from the fiber. Between 7 and 10 ms the D2 cloud is <!--v:st_gain_D2-->2.4<!--/v--> times colder than that of the design in pure light and <!--v:st_gain20_D2-->1.4<!--/v--> times at an extinction ratio of 20 dB. Below about <!--v:st_same_dB-->18<!--/v--> dB it is no longer colder, since impure light gives this pair a second dark state. One more weak line empties it and keeps the pair at least as cold as the design down to 10 dB ([chapter 27](chapters/27_dark_states/README.md)).

Fig. 14 changes one condition of the apparatus at a time and holds every setting. The stretched pair hardly needs the returned light, but its field must repeat within about 10 mG from run to run. An oscillation of this size hardly warms it at any frequency from 50 Hz to 200 kHz ([chapter 29](chapters/29_field_noise/README.md)). The clock pair with the second EOM tone is the opposite case. With half of the returned light its ⟨n⟩ rises by <!--v:lp_held_R25-->68<!--/v--> percent, and by <!--v:lp_rise_R25-->41<!--/v--> percent once the settings are searched again ([chapter 16](chapters/16_light_powers/README.md)). The D1 line without a pump needs the purest light ([chapter 14](chapters/14_polarization/README.md)). The initial temperature decides how many atoms stay trapped and hardly changes ⟨n⟩ of those that do ([chapter 18](chapters/18_initial_temperature/README.md)).

![The mean axial occupation of four configurations against the error of the field, the purity of the light, the returned light, the power of the lattice, the initial temperature and the power in the second guided mode](images/comparison.png)

*__Fig. 14. The clock pair and the stretched pair on both lines.__ ⟨n⟩ of the moving cloud with every setting held, (a) in a field that errs and (b) in light of a finite purity, dotted with one more weak line. Then (c) with less returned light for the same probe, (d) in a weaker or deeper lattice and (e) from other initial temperatures, radial/axial. In (f) a part of the power of every beam is in the LP₀₂ mode. Of two signs or phases the worse one is drawn.*

[Chapter 24](chapters/24_tolerances/README.md) draws all these conditions together. The stretched pair then has a median of <!--v:ap_median_pair-->0.036<!--/v-->, with 68 percent of the cases between <!--v:ap_low_pair-->0.023<!--/v--> and <!--v:ap_high_pair-->0.064<!--/v-->. A better coupling gives it <!--v:ap_coupled_pair-->0.022<!--/v-->. It is the colder one in every apparatus of the study, which all have an extinction ratio of at least 18 dB and a field with an error of 5 mG rms. The clock pair needs neither and comes first.

## The lattice and the number of atoms

Fig. 15 follows both pairs of the D2 line in lattices of other wavelengths and powers, with the settings searched again and with the photons that the atoms scatter from the lattice ([chapter 28](chapters/28_lattice_map/README.md)). These photons hardly change any cloud. In the lattice of the study the design to build now reaches ⟨n⟩ = <!--v:lm_study-->0.027<!--/v-->, and from 810 to 976 nm <!--v:lm_lo-->0.016<!--/v--> to <!--v:lm_hi-->0.017<!--/v-->. The deeper lattices keep more atoms of a cloud at 200/30 µK (Fig. 15c). The atoms carried into the core arrive colder, and nearly all of them are bound in every lattice. A lattice at 852 nm with 0.25 W per beam then gains by capturing <!--v:lm_more-->1.3<!--/v--> times as many atoms from the molasses. It needs another laser. The present one offers a smaller gain. When its power falls to 0.25 W per beam after the capture, ⟨n⟩ is <!--v:lw_n-->0.020<!--/v--> and <!--v:lw_stay-->69<!--/v--> percent of the atoms stay ([chapter 16](chapters/16_light_powers/README.md#a-lattice-lowered-after-the-capture)).

![The mean axial occupation of both pairs on the D2 line over the wavelength and the power of the lattice, and the atoms that end in the axial ground level](images/lattice.png)

*__Fig. 15. Lattices of other wavelengths and powers.__ ⟨n⟩ between 7 and 10 ms of (a) the clock pair with the second EOM tone and (b) the stretched pair, both on the D2 line. (c) The share of the atoms in the core, of a thermal cloud at 200/30 µK, that end trapped in the axial ground level of the clock pair. The dots are the lattices computed.*

The number of atoms matters as well. With 10⁴ atoms in a cloud of 1.1 mm rms length each atom shares its site with <!--v:dn_partners-->1.4<!--/v--> others on average. Their collisions raise ⟨n⟩ of the design to build now to <!--v:dn_tone-->0.041<!--/v--> ([chapter 23](chapters/23_density/README.md)).

A cloud with an optical depth of 100, as a good memory needs, absorbs the probe along its length. After 20 ms its last atoms have ⟨n⟩ = <!--v:od_last-->0.031<!--/v-->, against <!--v:od_first-->0.027<!--/v--> for the first ones. On the D1 line one probe cools <!--v:od_more-->6<!--/v--> times more atoms ([chapter 26](chapters/26_optical_depth/README.md)). A lattice in the LP₀₂ mode would hold the atoms closer to the axis and lower ⟨n⟩ to <!--v:lo_n-->0.022<!--/v--> with <!--v:lo_W-->0.21<!--/v--> W per beam, for one atom in each site and a beam shaped in amplitude and phase ([chapter 25](chapters/25_lp02_lattice/README.md)).

One percent of the light in the LP₀₂ mode raises ⟨n⟩ of the design by <!--v:md_rise1-->42<!--/v--> percent. My photographs of the guided light need at least <!--v:md_low-->0.8<!--/v--> and <!--v:md_high-->1.3<!--/v--> percent, and a slightly larger beam at the entry of the fiber would avoid it ([chapter 19](chapters/19_guided_mode/README.md)). [Limitations](docs/LIMITATIONS.md#main-assumptions) gives a test of each assumption.

## Chapters

The theory and <!--v:done_count-->thirty-five<!--/v--> chapters are done. Each chapter adds one effect to the model and optimizes the settings again (Fig. 16). [Optima of the chapters](docs/CHAPTERS.md) shows how the settings move, and [design choices](docs/DESIGN.md) gives the reasons behind each part of the scheme.

![The chapters, with a drawing of what each one adds and the mean axial occupation at its optimum](images/chapters.png)

*__Fig. 16. The chapters.__ What each one adds to the model, and ⟨n⟩ after 10 ms at its optimum from 200/30 µK. A card names any other condition, such as a start at 400/60 µK or one percent of the light in LP₀₂.*

<!-- begin chapters -->
**Part I. EIT cooling of one atom on the fiber axis.** From a three-level atom to the sixteen D1 sublevels in the light of one laser.

[Theory](theory/README.md) · [1. Three-level model](chapters/01_three_level/README.md) · [2. Lattice-site motion](chapters/02_lattice_motion/README.md) · [3. D1 manifold](chapters/03_d1_manifold/README.md) · [4. Single-laser tone generation](chapters/04_eom_aom/README.md) · [5. Zeeman and Stark shifts](chapters/05_stark_zeeman/README.md)

**Part II. Dark states and the magnetic field.** The field becomes a setting, and every path of the dark state counts.

[6. Second dark resonance](chapters/06_second_dark_state/README.md) · [7. F′ = 1 interference](chapters/07_f1_interference/README.md)

**Part III. A thermal cloud in the core.** The atoms spread across the core and move through it.

[8. Frozen three-dimensional cloud](chapters/08_cloud/README.md) · [9. Radial motion](chapters/09_radial_motion/README.md) · [10. Quantum trajectories](chapters/10_trajectories/README.md)

**Part IV. The D2 line and optical pumping.** The same light on the D2 line, a pump for |1,0⟩, then slightly elliptical light.

[11. The D2 line](chapters/11_d2_line/README.md) · [12. Optical pumping with an additional laser](chapters/12_pump_laser/README.md) · [13. Optical pumping by a second tone on the EOM](chapters/13_second_drive/README.md) · [14. Polarization purity](chapters/14_polarization/README.md)

**Part V. The cloud in the laboratory.** What a Raman pulse reads, and how the clouds depend on the light, the field and the loading of an apparatus.

[15. Raman thermometry](chapters/15_raman_thermometry/README.md) · [16. Returned light and lattice power](chapters/16_light_powers/README.md) · [17. A stretched pair in a tilted field](chapters/17_stretched_pair/README.md) · [18. Initial temperature and a second drive tone](chapters/18_initial_temperature/README.md) · [19. Light in two guided modes](chapters/19_guided_mode/README.md) · [20. Loading and transport](chapters/20_transport/README.md) · [21. The anti-trapped excited state](chapters/21_anti_trapping/README.md)

**Part VI. The lattice, the density and the tolerances.** Lattices of other wavelengths and powers, clouds of many atoms, and what an apparatus with errors reaches.

[22. The trapping wavelength](chapters/22_trapping_wavelength/README.md) · [23. The atomic density](chapters/23_density/README.md) · [24. Tolerances and tuning](chapters/24_tolerances/README.md) · [25. Lattice in the LP₀₂ mode](chapters/25_lp02_lattice/README.md) · [26. An optically thick cloud](chapters/26_optical_depth/README.md) · [27. Dark states and standing waves](chapters/27_dark_states/README.md) · [28. Wavelength and power of the lattice](chapters/28_lattice_map/README.md) · [29. Magnetic noise and lattice polarization](chapters/29_field_noise/README.md)

**Part VII. Raman light.** What a Raman pulse can state after cooling in impure light, and the sequence that one run needs.

[30. Raman thermometry in impure light](chapters/30_thermometry_claims/README.md)

**Part VIII. Another isotope.** The clouds of the study with ⁸⁵Rb in the same lattice.

[31. ⁸⁵Rb in the same lattice](chapters/31_rubidium85/README.md)

**Part IX. Light from acousto-optic modulators alone.** Every tone gets its own frequency and power, first in the model and then in the optics. More than one cooling channel follows.

[32. Light with free tones](chapters/32_free_tones/README.md) · [33. Light from acousto-optic modulators alone](chapters/33_aom_light/README.md) · [34. Two and three cooling channels](chapters/34_cooling_channels/README.md)

**Part X. Raman pulses, measurement and cooling.** A thermometry whose reading does not depend on the place of the atom.

[35. Raman thermometry by repeated pulses](chapters/35_repeated_pulses/README.md)
<!-- end chapters -->

The [planned chapters](docs/planned/README.md) add the effects that the model still omits and compare other cooling schemes.

## Reproduction and tests

Every chapter stores its results. [`run_checks.py`](run_checks.py) checks that the code still gives them and that every page and figure shows them, also on GitHub at every push. Independent code, written from scratch, returns two of the chapters and reproduces two published results ([chapter 1](chapters/01_three_level/VALIDATION.md#independent-code-and-published-results)). [Start here](START_HERE.md) explains how to read, run and extend the code.

<details>
<summary><b>Run the checks from a fresh clone (Python 3.12, macOS or Linux)</b></summary>

```bash
git clone https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling.git
cd Rb87-D1-clock-EIT-infiber-cooling
python3.12 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python run_checks.py 01      # the checks of chapter 1, about 10 s
.venv/bin/python run_checks.py         # every check, from 20 min to an hour
```

</details>

[Approximations](docs/APPROXIMATIONS.md) · [Modulators](docs/MODULATORS.md) · [Optics](docs/OPTICS.md) · [Limitations](docs/LIMITATIONS.md) · [Thermometry](docs/THERMOMETRY.md) · [Applications](docs/APPLICATIONS.md) · [Reproduction](docs/REPRODUCTION.md) · [Index](docs/INDEX.md)

## Related work

- [Rubidium 5S → 6S two-photon spectroscopy](https://github.com/MichelangeloDondi/Rb-5S-6S-analysis): I proposed, built and ran this experiment during a six-month visit to the unit of Professor Síle Nic Chormaic at OIST in 2025. Its analysis fits all the spectra jointly and plans with simulations how new measurements can improve and extend the results.
- [Twinfit](https://github.com/MichelangeloDondi/twinfit): I developed a Python package that automates joint fitting, residual diagnostics and tests of proposed physical corrections. It grew out of the difficulty of separating broadening mechanisms in rubidium spectra.

## Citation

- M. Dondi, *A design for EIT cooling of ⁸⁷Rb to the axial ground state in a hollow-core fiber*, version 1.18.0 (2026), https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling.

[`CITATION.cff`](CITATION.cff) gives the same reference, and [`CHANGELOG.md`](CHANGELOG.md) lists the contents of each [release](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/releases).

## Author

**Michelangelo Dondi.** Cooling, control and spectroscopy of atomic clouds through light-shift distributions. PhD candidate in AMO physics at the University of Bologna (project [CRYST³](https://www.cryst3.com)). Incoming research fellow at the University of Florence (project [TICTOCGRAV](https://cordis.europa.eu/project/id/772126)).

michelangelo.dondi@unibo.it · [ORCID 0009-0006-9050-2881](https://orcid.org/0009-0006-9050-2881) · [Teaching materials](https://github.com/MichelangeloDondi/Geometria_dal_piano_allo_spazio) · [Research profile](https://github.com/MichelangeloDondi)

In Bologna I co-developed the all-fiber 780 nm laser of a new rubidium apparatus and observed its first magneto-optical trap. I designed and built a 1064 nm optical conveyor belt to carry the atoms into a hollow-core fiber. This repository was developed with the assistance of Claude Code and ChatGPT for coding, documentation and workflow support. The model, the analysis and the scientific decisions are my own.

## Acknowledgments

I thank Francesco Minardi and Marco Prevedelli for the supervision of my PhD and for scientific discussions. The experiment is part of CRYST³, which has received funding from the European Union's Horizon 2020 research and innovation programme under grant agreement No 964531. I thank our CRYST³ partners in Bordeaux for the loan of a fiber electro-optic modulator.

## License

MIT ([`LICENSE`](LICENSE)).
