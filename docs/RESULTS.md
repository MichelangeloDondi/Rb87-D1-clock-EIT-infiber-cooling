# The results in full

[The first page](../README.md) gives the design to build now, the comparison of EIT cooling with Raman pulses and the measurement of the result. This page follows every EIT configuration through the conditions of the apparatus.

## The best configurations

Fig. 1 compares the best configurations of the study by the mean ⟨n⟩ between 7 and 10 ms of cooling. Every prediction starts from a thermal cloud at 200/30 µK (radial/axial). It assumes that half of the light returns, that all the light is in the LP₀₁ mode with pure circular polarization, and that each site holds one atom. The lasers and the lattice have no noise. [Limitations](LIMITATIONS.md#main-assumptions) gives a test of each assumption.

![The mean axial occupation of the best configurations of ⁸⁷Rb and of ⁸⁵Rb in pure light, at 20 dB and over the unmeasured apparatus, and what each configuration adds to the laboratory](../images/results.png)

*__Fig. 1. The best configurations.__ Each row names the ground sublevels |F,m_F⟩ that the light joins. Triangles stand for ⁸⁵Rb and stars for free tones from AOMs. (a) ⟨n⟩ of the moving cloud in pure light and at an extinction ratio of 20 dB. The bands hold 68 percent of the apparatus that the laboratory may have, with the median as a line. (b) The share of the atoms in the sublevel of the probe and the additions to a 780 nm laser, an EOM with one drive, an AOM in double pass and a pair of coils. The level counts these additions, with a field held to 1 G as none.*

- The clock pair |1,−1⟩, |2,+1⟩ on the D2 line with a second tone on the EOM is the design to build now (Fig. 2a). It reaches ⟨n⟩ = <!--v:best_tone-->0.027<!--/v-->, and <!--v:design_ground-->95 percent<!--/v--> of the atoms at the start end in the axial ground level. The returned light, light in the LP₀₂ mode and one sideband of the EOM limit it (chapters [16](../chapters/16_light_powers/README.md), [19](../chapters/19_guided_mode/README.md) and [32](../chapters/32_free_tones/README.md)).
- The stretched pair |1,+1⟩, |2,+1⟩ on the D2 line reaches <!--v:best_d2_pair-->0.011<!--/v-->. It needs a field of <!--v:st_field_D2-->29<!--/v--> G that repeats within 10 mG ([chapter 29](../chapters/29_field_noise/README.md)). Settings searched for impure light, in 50 G, keep it at <!--v:own_pair_20-->0.0081<!--/v--> at 20 dB and at <!--v:own_pair_10-->0.0096<!--/v--> at 10 dB ([chapter 17](../chapters/17_stretched_pair/README.md)).
- The clock pair on the D1 line without a pump is the model system (Fig. 2b). It reaches <!--v:best_d1-->0.018<!--/v--> near zero field and needs the purest light ([chapters 10](../chapters/10_trajectories/README.md) and [14](../chapters/14_polarization/README.md)).
- A pump laser at 780 nm takes this pair to 3.23 G, where the field may err by a gauss (Fig. 2c). It reaches <!--v:best_later-->0.023<!--/v-->. It needs a laser on each line ([chapter 12](../chapters/12_pump_laser/README.md)). This is the long-term design, since one probe cools <!--v:od_more-->6<!--/v--> times more atoms on the D1 line ([chapter 26](../chapters/26_optical_depth/README.md)).
- The stretched pair on the D1 line reaches <!--v:best_d1_pair-->0.011<!--/v-->. It needs a field of <!--v:best_field_d1-->47<!--/v--> G that repeats within 20 mG ([chapter 17](../chapters/17_stretched_pair/README.md)).
![The three designs and their tolerance to the magnetic field](../images/designs.png)

*__Fig. 2. Three designs.__ (a) The design to build now, with two drives on the EOM. (b) The model system, without a pump. (c) The long-term design, with a pump laser at 780 nm. (d) ⟨n⟩ of the moving cloud against the error of the field along the fiber.*

Three further cases complete the comparison.

- AOMs in place of the EOM free the frequency and the power of every tone ([chapter 33](../chapters/33_aom_light/README.md)). On the D2 line the clock pair then reaches <!--v:free_d2_clock-->0.012<!--/v--> and the stretched pair <!--v:free_d2_stretched-->0.0057<!--/v--> ([chapter 32](../chapters/32_free_tones/README.md)). On the D1 line the stretched pair reaches <!--v:free_d1_stretched-->0.0093<!--/v-->, and the clock pair with a second probe <!--v:free_d1_probes-->0.0074<!--/v--> ([chapter 34](../chapters/34_cooling_channels/README.md)).
- Light that changes during the cooling takes these two pairs of the D2 line to <!--v:program_clock-->0.0093<!--/v--> and <!--v:program_stretched-->0.0040<!--/v-->. Later settings of constant light lower the design to build now to <!--v:later_modulators-->0.018<!--/v-->, and to <!--v:own_clock_20-->0.025<!--/v--> at 20 dB ([chapters 17](../chapters/17_stretched_pair/README.md) and [38](../chapters/38_changing_light/README.md)).
- ⁸⁵Rb ends hotter. Its stretched pair |2,+2⟩, |3,+2⟩ reaches <!--v:best_85_d2-->0.022<!--/v--> on the D2 line and <!--v:best_85_d1-->0.016<!--/v--> on the D1 line ([chapter 31](../chapters/31_rubidium85/README.md)).

Over the unmeasured properties of the apparatus the median ⟨n⟩ of the design to build now is <!--v:ap_median_tone-->0.14<!--/v-->, with 68 percent of the cases between <!--v:ap_low_tone-->0.074<!--/v--> and <!--v:ap_high_tone-->0.23<!--/v--> ([chapter 24](../chapters/24_tolerances/README.md)). A better coupling lowers the median to <!--v:ap_coupled_tone-->0.053<!--/v-->. A lattice at 852 nm would lower ⟨n⟩ to <!--v:best_other-->0.017<!--/v--> ([below](#the-lattice-and-the-number-of-atoms)).

The atoms should reach the core at about <!--v:tr_r-->100<!--/v-->/<!--v:tr_z-->17<!--/v--> µK, with <!--v:tr_followed-->98<!--/v--> percent on bound orbits inside it ([chapter 20](../chapters/20_transport/README.md)). Of the cloud at 200/30 µK <!--v:c9_kept-->51.7<!--/v--> percent are on such orbits. The temperature in the core is not measured yet.

## Predicted clouds

Chapters 11 to 13 follow the moving cloud on both lines, without a pump and with each of two pumps, and chapter 17 takes a stretched pair (Fig. 3). On the D2 line near zero field <!--v:d2_zero-->42<!--/v--> percent of the atoms end in |1,0⟩. The second tone on the EOM returns them to the clock pair at 3.23 G, and ⟨n⟩ falls from <!--v:d2_cloud-->(4.7 ± 0.1) × 10⁻²<!--/v--> to <!--v:design_now-->(2.7 ± 0.1) × 10⁻²<!--/v-->. There an error of a gauss along the fiber changes it by at most <!--v:design_field-->7<!--/v--> percent, and a stray field across it may reach a tenth of a gauss ([tolerance](../chapters/13_second_drive/README.md#tolerance-to-the-field)).

![The mean axial occupation and the survival of ten predicted clouds](../images/clouds.png)

*__Fig. 3. The predicted clouds after 10 ms of cooling.__ (a) ⟨n⟩ of all the atoms still trapped, and of those that a Raman pulse addresses, in |1,−1⟩ or for the stretched pair in |1,+1⟩. The open markers give the value that the pulse reads. (b) The share of the atoms that end trapped in the axial ground level. Every cloud starts at 200/30 µK (radial/axial).*

A Raman pulse from one further laser near 781 nm can test these predictions inside the fiber ([chapter 15](../chapters/15_raman_thermometry/README.md)). It addresses the atoms in |1,−1⟩ and reads <!--v:th_clouds_now-->0.8<!--/v--> times the ⟨n⟩ of the D2 design. When the cooling light first cleans the sublevels, ⟨n⟩ is <!--v:rt_factor-->1.02 ± 0.05<!--/v--> times the reading in light of at least 20 dB ([chapter 30](../chapters/30_thermometry_claims/README.md)). The next measurements are the transport of the atoms into the core and their number and temperature there ([experimental steps](APPLICATIONS.md#experimental-steps)).

## Residual heating

One atom on the axis of the D1 line cools to ⟨n⟩ = <!--v:concept_n10-->5.2 × 10⁻³<!--/v--> in 10 ms, five times the EIT limit of a three-level atom ([chapter 7](../chapters/07_f1_interference/README.md)). Fig. 4 shows what raises ⟨n⟩ and what removes each source. Each remedy has a cost, from a synthesizer to a second laser ([limitations](LIMITATIONS.md#sources-of-residual-heating)).

![By how much each source of residual heat raises the mean axial occupation, and what removes it](../images/limits.png)

*__Fig. 4. What raises ⟨n⟩ and what removes it.__ The factor of each source on ⟨n⟩ after 10 ms, for one atom on the axis. The second bar compares the moving cloud with this atom, and the brown bar the D2 line with the D1 line near zero field. The factors do not multiply.*

## Comparison of four configurations

The energy of the clock pair hardly moves with the field. A stretched pair, |1,+1⟩ and |2,+1⟩, gives this up and cools further on both lines ([chapter 17](../chapters/17_stretched_pair/README.md)). Both beams are then σ⁺, and on the D2 line the field stands at <!--v:st_angle_D2-->11<!--/v-->° from the fiber. Between 7 and 10 ms the D2 cloud is <!--v:st_gain_D2-->2.4<!--/v--> times colder than that of the design in pure light and <!--v:st_gain20_D2-->1.4<!--/v--> times at an extinction ratio of 20 dB. Impure light gives this pair a second dark state, so that at these settings it is no longer colder below about <!--v:st_same_dB-->18<!--/v--> dB ([chapter 27](../chapters/27_dark_states/README.md)). With settings searched for 10 dB it reaches <!--v:own_pair_10-->0.0096<!--/v--> there, and the clock pair <!--v:own_clock_10-->0.063<!--/v-->.

Fig. 5 changes one condition of the apparatus at a time and holds every setting. The stretched pair hardly needs the returned light, but its field must repeat within about 10 mG from run to run. An oscillation of this size hardly warms it at any frequency from 50 Hz to 200 kHz ([chapter 29](../chapters/29_field_noise/README.md)). The clock pair with the second EOM tone is the opposite case. With half of the returned light its ⟨n⟩ rises by <!--v:lp_held_R25-->68<!--/v--> percent, and by <!--v:lp_rise_R25-->41<!--/v--> percent once the settings are searched again ([chapter 16](../chapters/16_light_powers/README.md)). The D1 line without a pump needs the purest light ([chapter 14](../chapters/14_polarization/README.md)). The initial temperature decides how many atoms stay trapped and hardly changes ⟨n⟩ of those that do ([chapter 18](../chapters/18_initial_temperature/README.md)).

![The mean axial occupation of four configurations against the error of the field, the purity of the light, the returned light, the power of the lattice, the initial temperature and the power in the second guided mode](../images/comparison.png)

*__Fig. 5. The clock pair and the stretched pair on both lines.__ ⟨n⟩ of the moving cloud with every setting held, (a) in a field that errs and (b) in light of a finite purity, dotted with one more weak line. Then (c) with less returned light for the same probe, (d) in a weaker or deeper lattice and (e) from other initial temperatures, radial/axial. In (f) a part of the power of every beam is in the LP₀₂ mode. Of two signs or phases the worse one is drawn.*

[Chapter 24](../chapters/24_tolerances/README.md) draws all these conditions together. The stretched pair then has a median of <!--v:ap_median_pair-->0.036<!--/v-->, with 68 percent of the cases between <!--v:ap_low_pair-->0.023<!--/v--> and <!--v:ap_high_pair-->0.064<!--/v-->. A better coupling gives it <!--v:ap_coupled_pair-->0.022<!--/v-->. It is the colder one in every apparatus of the study, which all have an extinction ratio of at least 18 dB and a field with an error of 5 mG rms. A further set has light of 10 to 35 dB and a field that scatters by 10 mG. With settings searched for this light the medians are <!--v:imp_s10-->0.048<!--/v--> for the stretched pair and <!--v:imp_clock-->0.17<!--/v--> for the clock pair. The clock pair needs no stable field and comes first.

## The lattice and the number of atoms

Fig. 6 follows both pairs of the D2 line in lattices of other wavelengths and powers, with the settings searched again and with the photons that the atoms scatter from the lattice ([chapter 28](../chapters/28_lattice_map/README.md)). These photons hardly change any cloud. In the lattice of the study the design to build now reaches ⟨n⟩ = <!--v:lm_study-->0.027<!--/v-->, and from 810 to 976 nm <!--v:lm_lo-->0.016<!--/v--> to <!--v:lm_hi-->0.017<!--/v-->. The deeper lattices keep more atoms of a cloud at 200/30 µK (Fig. 6c). The atoms carried into the core arrive colder, and nearly all of them are bound in every lattice. A lattice at 852 nm with 0.25 W per beam then gains by capturing <!--v:lm_more-->1.3<!--/v--> times as many atoms from the molasses. It needs another laser. The present one offers a smaller gain. When its power falls to 0.25 W per beam after the capture, ⟨n⟩ is <!--v:lw_n-->0.020<!--/v--> and <!--v:lw_stay-->69<!--/v--> percent of the atoms stay ([chapter 16](../chapters/16_light_powers/README.md#a-lattice-lowered-after-the-capture)).

![The mean axial occupation of both pairs on the D2 line over the wavelength and the power of the lattice, and the atoms that end in the axial ground level](../images/lattice.png)

*__Fig. 6. Lattices of other wavelengths and powers.__ ⟨n⟩ between 7 and 10 ms of (a) the clock pair with the second EOM tone and (b) the stretched pair, both on the D2 line. (c) The share of the atoms in the core, of a thermal cloud at 200/30 µK, that end trapped in the axial ground level of the clock pair. The dots are the lattices computed.*

The number of atoms matters as well. With 10⁴ atoms in a cloud of 1.1 mm rms length each atom shares its site with <!--v:dn_partners-->1.4<!--/v--> others on average. Their collisions raise ⟨n⟩ of the design to build now to <!--v:dn_tone-->0.041<!--/v--> ([chapter 23](../chapters/23_density/README.md)).

A cloud with an optical depth of 100, as a good memory needs, absorbs the probe along its length. After 20 ms its last atoms have ⟨n⟩ = <!--v:od_last-->0.031<!--/v-->, against <!--v:od_first-->0.027<!--/v--> for the first ones. On the D1 line one probe cools <!--v:od_more-->6<!--/v--> times more atoms ([chapter 26](../chapters/26_optical_depth/README.md)). A lattice in the LP₀₂ mode would hold the atoms closer to the axis and lower ⟨n⟩ to <!--v:lo_n-->0.022<!--/v--> with <!--v:lo_W-->0.21<!--/v--> W per beam, for one atom in each site and a beam shaped in amplitude and phase ([chapter 25](../chapters/25_lp02_lattice/README.md)).

One percent of the light in the LP₀₂ mode raises ⟨n⟩ of the design by <!--v:md_rise1-->42<!--/v--> percent. My photographs of the guided light need at least <!--v:md_low-->0.8<!--/v--> and <!--v:md_high-->1.3<!--/v--> percent, and a slightly larger beam at the entry of the fiber would avoid it ([chapter 19](../chapters/19_guided_mode/README.md)). [Limitations](LIMITATIONS.md#main-assumptions) gives a test of each assumption.
