# Results

[← README](../README.md) · [Testing the simulation](TESTING.md) · [The measurement](MEASUREMENT.md) · [Index](INDEX.md)

[The first page](../README.md) gives the design to build now and what limits it. This page follows every configuration through the conditions of the apparatus and compares EIT cooling with Raman pulses.

## Optimized configurations

Fig. 1 compares the configurations of the study by the mean ⟨n⟩ between 7 and 10 ms of cooling. Every row has all its settings optimized for each case within its own constraints ([chapter 14](../chapters/14_polarization/README.md#every-configuration-optimized-alike)). The light of one EOM has tones at fixed intervals, and a part of it returns through an AOM. Two EOMs with one beam each make independent tones, and so do AOMs alone ([chapter 33](../chapters/33_aom_light/README.md)). The Raman pulses that read ⟨n⟩ with the light of the lattice take one more EOM ([chapter 45](../chapters/45_lattice_light/README.md)).

Every prediction starts from a thermal cloud at 200/30 µK (radial/axial). It assumes that half of the light of an EOM returns and that all the light is in the LP₀₁ mode. Except in Fig. 1b each site holds one atom. The lasers and the lattice have no noise. [Limitations](LIMITATIONS.md#main-assumptions) gives a test of each assumption.

The clouds start at 200/30 µK and leave out the hottest <!--v:hot_share-->0.8<!--/v--> percent of the atoms. Most lights cool these atoms as well, and they add at most <!--v:hot_others-->0.002<!--/v--> to ⟨n⟩. Three lights hardly cool them. With these atoms the clock pair at 25 G ends at <!--v:hot_field_all-->0.018<!--/v--> in pure light, the stretched pair of the D1 line with one EOM at <!--v:hot_d1s_all-->0.015<!--/v--> and the long-term design at <!--v:hot_laser_all-->0.034<!--/v-->. In circular lattice light the stretched pair of the D1 line keeps its value ([chapter 14](../chapters/14_polarization/VALIDATION.md#f-the-axial-levels)). From 100/15 µK only <!--v:hot_cold-->0.01<!--/v--> percent of the atoms start as high.

![The mean axial occupation of the configurations with one EOM, with two and with AOMs alone, for one and for several atoms in a site, and what each configuration takes](../images/results.png)

*__Fig. 1. The configurations__ by the EOMs of their cooling light, each with its pair of ground sublevels |F,m_F⟩. (a) ⟨n⟩ of the moving cloud with one atom in a site, in pure light and at extinction ratios of 20 and 10 dB. The open symbols are clouds that start in every axial level. The bars hold 68 percent of 32 likely sets of conditions and their median, in a field that repeats (upper bar) or varies by 10 mG (lower bar). (b) The same in pure light with several atoms in a site. (c) What each configuration takes, with the EOM of the reading pulses counted. The field may err by the value given before ⟨n⟩ rises by half.*

- The design to build now is made for the clock pair |1,−1⟩, |2,+1⟩ on the D2 line, with a second tone on the EOM (Fig. 2a). It reaches ⟨n⟩ = <!--v:fair_ideal_cn-->0.016<!--/v-->, with <!--v:fair_held_cn-->96<!--/v--> percent of the atoms in the axial ground level. The returned light, the LP₀₂ mode and one sideband of the EOM limit it (chapters [16](../chapters/16_light_powers/README.md), [19](../chapters/19_guided_mode/README.md) and [32](../chapters/32_free_tones/README.md)). At 20 dB it ends at <!--v:fair_dB20_cn-->0.023<!--/v-->. The AOM works at <!--v:fair_drive_cn-->134<!--/v--> MHz ([chapter 24](../chapters/24_tolerances/README.md#the-aom-of-the-returned-beam)).
- One more pair of coils gives a field of 25 G, which helps in impure light. At 10 dB the same light sources then cool the clock pair to <!--v:fair_dB10_ch-->0.028<!--/v--> in place of <!--v:fair_dB10_cn-->0.053<!--/v--> ([chapter 14](../chapters/14_polarization/README.md#the-field-as-a-remedy)). The field may err by <!--v:high_bears-->0.3<!--/v--> G or tilt by <!--v:high_turned-->13<!--/v-->°.
- The stretched pair |1,+1⟩, |2,+1⟩ takes the same parts and a tilted field of <!--v:eq_field-->50<!--/v--> G that repeats within 10 mG ([chapter 29](../chapters/29_field_noise/README.md)). It reaches <!--v:fair_ideal_sn-->0.0068<!--/v-->, and <!--v:fair_dB10_sn-->0.0085<!--/v--> at 10 dB. Its AOM works at <!--v:fair_drive_sn-->206<!--/v--> MHz.
- An EOM for each beam or AOMs alone free every tone ([chapter 33](../chapters/33_aom_light/README.md)). On the D2 line the clock pair reaches <!--v:eq_d2_clock_aoms_pure-->0.011<!--/v--> and the stretched pair <!--v:eq_d2_stretched_aoms_pure-->0.0058<!--/v-->. At 10 dB they reach <!--v:eq_d2_clock_aoms_10-->0.023<!--/v--> and <!--v:eq_d2_stretched_aoms_10-->0.0086<!--/v-->. They take fields of 23 to 50 G.
- A laser at 795 nm with one EOM brings the clock pair to <!--v:eq_d1_clock_eom_pure-->0.020<!--/v--> and the stretched pair to <!--v:eq_d1_stretched_eom_pure-->0.0064<!--/v-->. Independent tones bring them to <!--v:free_d1_shifted-->0.0049<!--/v--> and <!--v:vapor_87_D1_stretched_one-->0.0044<!--/v-->. Without a pump the clock pair (Fig. 2b) reaches <!--v:best_d1-->0.018<!--/v--> ([chapter 10](../chapters/10_trajectories/README.md)).
- The long-term design takes its pump from the 780 nm laser. Fig. 2c shows it at the clock field. Optimized over all fields it reaches <!--v:eq_d1_clock_laser_pure-->0.016<!--/v--> in pure light and <!--v:eq_d1_clock_laser_20-->0.018<!--/v--> at 20 dB in a reversed field of 24 G ([chapter 14](../chapters/14_polarization/README.md#every-configuration-optimized-alike)).

![The three designs and their tolerance to the magnetic field](../images/designs.png)

*__Fig. 2. Three designs.__ (a) The design to build now, with two drives on the EOM. (b) The model system, without a pump. (c) The long-term design, with a pump laser at 780 nm. (d) ⟨n⟩ of the moving cloud against the error of the field along the fiber.*

Further cases follow.

- On the D1 line a second probe brings the clock pair to <!--v:free_d1_probes-->0.0074<!--/v--> ([chapter 34](../chapters/34_cooling_channels/README.md)), and a second control to <!--v:tripod-->0.0099<!--/v--> ([chapter 44](../chapters/44_tripods/README.md)).
- Without the further tone of the D1 line, which lets the narrow resonance follow the red sideband, the two pairs end at <!--v:eq_d1_clock_aoms_pure-->0.015<!--/v--> and <!--v:eq_d1_stretched_aoms_pure-->0.0086<!--/v--> ([chapter 34](../chapters/34_cooling_channels/README.md#light-shift-by-a-further-tone)).
- Circular lattice light gives the stretched pair the same shift. With one laser and an EOM it ends at <!--v:use_circle_d1-->0.0034<!--/v-->, and with independent tones at <!--v:use_circle_free-->0.0026<!--/v-->, the lowest value of EIT cooling in this study ([chapter 39](../chapters/39_circular_lattice/README.md#the-stretched-pair-in-circular-light)).
- Light that changes during the cooling takes the two pairs of the D2 line to <!--v:program_clock-->0.0093<!--/v--> and <!--v:program_stretched-->0.0040<!--/v--> with independent tones ([chapter 38](../chapters/38_changing_light/README.md)).
- The same vapor gives 2.6 times more ⁸⁵Rb, whose atoms heat each other less. AOMs alone make its light. In place of 10⁴ atoms of ⁸⁷Rb it gives a cloud whose stretched pair |2,+2⟩, |3,+2⟩ ends at <!--v:vapor_85_D1_stretched_36-->0.010<!--/v--> on the D1 line and at <!--v:vapor_85_D2_stretched_36-->0.022<!--/v--> on the D2 line. The stretched pair of ⁸⁷Rb has <!--v:vapor_87_D1_stretched_14-->0.010<!--/v--> and <!--v:oc_d2_stretched_aoms_1.4-->0.011<!--/v--> ([chapter 33](../chapters/33_aom_light/README.md#both-isotopes-from-the-same-vapor)).
- With independent tones at 895 and 852 nm the stretched pair of cesium ends at <!--v:cesium_d1s-->0.0029<!--/v--> and <!--v:cesium_d2s-->0.0042<!--/v--> ([chapter 46](../chapters/46_cesium/README.md)).

Over 32 likely sets of conditions, with light optimized for each, the clock pair with one EOM has a median ⟨n⟩ of <!--v:fair_median_cn-->0.063<!--/v--> near 4 G and <!--v:fair_median_ch-->0.063<!--/v--> at 25 G ([chapter 24](../chapters/24_tolerances/README.md#unmeasured-properties-of-the-apparatus)). The stronger field helps in impure light.

The atoms should reach the core at about <!--v:tr_r-->100<!--/v-->/<!--v:tr_z-->17<!--/v--> µK, with <!--v:tr_followed-->98<!--/v--> percent on bound orbits inside it ([chapter 20](../chapters/20_transport/README.md)).

## Predicted clouds

Chapters 11 to 13 follow the moving cloud on both lines, without a pump and with each of two pumps, and chapter 17 takes a stretched pair (Fig. 3). On the D2 line near zero field <!--v:d2_zero-->42<!--/v--> percent of the atoms end in |1,0⟩. The second tone on the EOM returns them to the clock pair at 3.23 G, and ⟨n⟩ falls from <!--v:d2_cloud-->(4.7 ± 0.1) × 10⁻²<!--/v--> to <!--v:design_now-->(2.7 ± 0.1) × 10⁻²<!--/v-->. There an error of a gauss along the fiber changes it by at most <!--v:design_field-->7<!--/v--> percent, and a stray field across it may reach a tenth of a gauss ([tolerance](../chapters/13_second_drive/README.md#tolerance-to-the-field)).

![The mean axial occupation and the survival of ten predicted clouds](../images/clouds.png)

*__Fig. 3. The predicted clouds after 10 ms of cooling.__ (a) ⟨n⟩ of all the atoms still trapped, and of those that a Raman pulse addresses, in |1,−1⟩ or for the stretched pair in |1,+1⟩. The open markers give the value that the pulse reads. (b) The share of the atoms that end trapped in the axial ground level. Every cloud starts at 200/30 µK (radial/axial).*

A Raman pulse from one further laser near 781 nm can test these predictions inside the fiber ([chapter 15](../chapters/15_raman_thermometry/README.md)). It addresses the atoms in |1,−1⟩ and reads <!--v:th_clouds_now-->0.8<!--/v--> times the ⟨n⟩ of the D2 design. When the cooling light first cleans the sublevels, ⟨n⟩ is <!--v:rt_factor-->1.02 ± 0.05<!--/v--> times the reading in light of at least 20 dB ([chapter 30](../chapters/30_thermometry_claims/README.md)). The next measurements are the transport of the atoms into the core and their number and temperature there ([experimental steps](APPLICATIONS.md#experimental-steps)).

## Sensitivity to single conditions

The energy of the clock pair hardly moves with the field. A stretched pair, |1,+1⟩ and |2,+1⟩, gives this up and cools further on both lines ([chapter 17](../chapters/17_stretched_pair/README.md)). Both beams are then σ⁺, and on the D2 line the field stands at <!--v:st_angle_D2-->11<!--/v-->° from the fiber. With one EOM on the D2 line its cloud is <!--v:eq_ratio_pure-->2.3<!--/v--> times colder than that of the clock pair in pure light and <!--v:eq_ratio_10-->6.2<!--/v--> times at 10 dB ([chapter 14](../chapters/14_polarization/README.md#every-configuration-optimized-alike)). Impure light gives this pair a second dark state, which the optimized light empties ([chapter 27](../chapters/27_dark_states/README.md)).

Fig. 4 changes one condition of the apparatus at a time and optimizes every setting for it. With a quarter of the light returned in place of a half the clock pair with one EOM goes from <!--v:fair_ideal_cn-->0.016<!--/v--> to <!--v:fair_R25_cn-->0.019<!--/v-->, and the stretched pair from <!--v:fair_ideal_sn-->0.0068<!--/v--> to <!--v:fair_R25_sn-->0.0077<!--/v--> ([chapter 16](../chapters/16_light_powers/README.md)). Independent tones need no returned beam. The stretched pair feels the field instead. A scatter of 10 mG from run to run takes it to <!--v:fair_g10_sn-->0.0083<!--/v--> with one EOM. An oscillation of this size hardly warms it at any frequency from 50 Hz to 200 kHz ([chapter 29](../chapters/29_field_noise/README.md)). The initial temperature decides how many atoms stay trapped and changes ⟨n⟩ of those that do by less than a factor of 2 ([chapter 18](../chapters/18_initial_temperature/README.md)).

![The mean axial occupation of the configurations on the D2 line with one condition of the apparatus changed at a time, with the light optimized for each condition](../images/conditions.png)

*__Fig. 4. One condition at a time.__ ⟨n⟩ of the moving cloud from 200/30 µK (radial/axial) on the D2 line with one condition of the apparatus changed at a time. Every setting of the light is optimized for each condition. The EOMs are those of the cooling light. The clouds of ⁸⁵Rb hold 2.6 times the atoms, as they come from the same vapor.*

[Chapter 24](../chapters/24_tolerances/README.md#unmeasured-properties-of-the-apparatus) draws all these conditions together, with light of 10 to 35 dB and a field that scatters by 10 mG. For the best launch and in light optimized for each set of conditions the medians are <!--v:fair_median_cn-->0.063<!--/v--> for the clock pair and <!--v:fair_median_sn-->0.029<!--/v--> for the stretched pair with one EOM, and <!--v:fair_median_ac-->0.037<!--/v--> and <!--v:fair_median_as-->0.025<!--/v--> with two EOMs. The clock pair needs no stable field and comes first. An iris in front of each launch lens brings 68 percent of its sets to between <!--v:launch_sets_from-->0.038<!--/v--> and <!--v:launch_sets_to-->0.067<!--/v-->, in place of <!--v:fair_from_cn-->0.041<!--/v--> and <!--v:fair_to_cn-->0.085<!--/v--> ([chapter 47](../chapters/47_launch/README.md#the-likely-sets-of-conditions)).

The returned light, its purity, the light in LP₀₂ and the number of atoms decide most of the spread. [An empirical formula](../chapters/24_tolerances/README.md#empirical-formula-for-a-measured-apparatus) gives ⟨n⟩ of optimized light from these four within about <!--v:law_near-->15<!--/v--> percent.

## The lattice and the number of atoms

![The mean axial occupation of the schemes against the depth and the wavelength of the lattice, with the light optimized in each lattice and with the light held, and the depths that each scheme tolerates with its light held](../images/depth.png)

*__Fig. 5. Robustness to the lattice.__ ⟨n⟩ from 200/30 µK (a) and (b) against the depth at 1064 nm and (c) against the wavelength at the depth of the study. The thick lines have every setting of the light optimized in each lattice, and the thin lines keep the tones of the study. (d) The depths within which ⟨n⟩ with the light held stays below 1.5 times its value at the depth of the study.*

With its light optimized a deeper lattice cools as well or better (Fig. 5a and b). From 0.25 to 2 W per beam ⟨n⟩ of the clock pair on the D2 line stays between <!--v:lat_range_lo_d2c-->0.015<!--/v--> and <!--v:lat_range_hi_d2c-->0.018<!--/v-->. The pulses on |1,−1⟩ are the exception and rise from <!--v:lat_at_0.125_end-->0.00034<!--/v--> at 0.125 W to <!--v:lat_at_2_end-->0.0011<!--/v--> at 2 W.

With its light held the design to build now tolerates a depth lower by <!--v:lat_tol_lo_d2c-->16<!--/v--> or higher by <!--v:lat_tol_hi_d2c-->41<!--/v--> percent (Fig. 5d). The sidebands of the thermometry give the depth within a few percent, after which the light can be set for it ([chapter 28](../chapters/28_lattice_map/README.md)).

A lattice shallower than expected raises ⟨n⟩ more than a deeper one. The clock pair of the D1 line with one EOM hardly depends on the depth, and the stretched pair of this line is the most sensitive scheme ([chapter 28](../chapters/28_lattice_map/README.md#the-light-held-while-the-depth-changes)).

Fig. 6 follows both pairs of the D2 line in lattices of other wavelengths and powers, with the light of one EOM optimized in each of them. At 1064 nm ⟨n⟩ of the clock pair lies between <!--v:lat_range_lo_d2c-->0.015<!--/v--> and <!--v:lat_range_hi_d2c-->0.018<!--/v--> from 0.25 to 2 W per beam, and that of the stretched pair between <!--v:lat_range_lo_d2s-->0.0051<!--/v--> and <!--v:lat_range_hi_d2s-->0.0075<!--/v-->. At the depth of the study both fall toward the D lines, to <!--v:lat_nm_852_d2c-->0.011<!--/v--> and <!--v:lat_nm_852_d2s-->0.0047<!--/v--> at 852 nm.

The deeper lattices keep more atoms of a cloud at 200/30 µK (Fig. 6c). The atoms carried into the core arrive colder, and nearly all of them are bound in every lattice. A lattice at 852 nm with 0.25 W per beam then gains by capturing <!--v:lm_more-->1.3<!--/v--> times as many atoms from the molasses. It needs another laser. A lattice lowered after the capture brings no gain once the light is optimized for it ([chapter 16](../chapters/16_light_powers/README.md#lower-lattice-power-after-the-capture)).

![The mean axial occupation of both pairs on the D2 line over the wavelength and the power of the lattice, and the atoms that end in the axial ground level](../images/lattice.png)

*__Fig. 6. Lattices of other wavelengths and powers.__ ⟨n⟩ between 7 and 10 ms of (a) the clock pair and (b) the stretched pair, both on the D2 line in the light of one EOM. (c) The share of the atoms in the core, of a thermal cloud at 200/30 µK, that end trapped in the axial ground level of the clock pair. The dots are the lattices computed.*

The number of atoms matters as well. With 10⁴ atoms in a cloud of 1.1 mm rms length each atom shares its site with <!--v:dn_partners-->1.4<!--/v--> others on average. In light optimized for this cloud the clock pair with one EOM ends at <!--v:oc_d2_clock_eom_1.4-->0.022<!--/v--> and the stretched pair at <!--v:oc_d2_stretched_eom_1.4-->0.014<!--/v--> ([chapter 23](../chapters/23_density/README.md)).

A cloud with an optical depth of 100, as a good memory needs, absorbs the probe along its length. After 20 ms its last atoms have ⟨n⟩ = <!--v:od_last-->0.029<!--/v-->, against <!--v:od_first-->0.027<!--/v--> for the first ones. In the light of one EOM the probe of the D1 line cools <!--v:od_more-->12<!--/v--> times more atoms ([chapter 26](../chapters/26_optical_depth/README.md)). A lattice in the LP₀₂ mode would hold the atoms closer to the axis. With the light optimized in both modes it takes ⟨n⟩ of the clock pair from <!--v:lo_study-->0.017<!--/v--> to <!--v:lo_n-->0.014<!--/v--> with <!--v:lo_W-->0.21<!--/v--> W per beam. This holds for one atom in each site and a beam shaped in amplitude and phase ([chapter 25](../chapters/25_lp02_lattice/README.md)).

## The polarization of the lattice

The lattice shifts the two sublevels of the clock pair by different amounts, which depend on the orbit of each atom. Circular lattice light at <!--v:use_zero-->5.25<!--/v--> G removes this shift, which limits [a memory for light](APPLICATIONS.md#optical-memory). In this light the clock pair reaches ⟨n⟩ = <!--v:circular_eom-->0.014<!--/v--> with the EOM, slightly less than in linear light. The gain grows with the depth. At <!--v:circular_deep_W-->2<!--/v--> W per beam the pair ends at <!--v:circular_deep-->0.0083<!--/v-->, against <!--v:circular_deep_lin-->0.015<!--/v--> in linear light ([chapter 39](../chapters/39_circular_lattice/README.md)).

## Tuning in the laboratory

![The mean axial occupation of simulated laboratories at the start and after each of four scans, for one, three and ten runs in each point](../chapters/41_sequences/images/fig3_tuning.png)

*__Fig. 7. From errors in every parameter to the design.__ ⟨n⟩ of 24 simulated laboratories for each pair, at the start and after each scan of five values, with the median and 68 percent of them. The dashed line is the design.*

A laboratory begins with settings that err. With rms errors of 2 MHz for the laser, 10 percent for its power and 15 kHz for the modulation frequency the median ⟨n⟩ is <!--v:seq_start_clock-->0.030<!--/v--> for the clock pair and <!--v:seq_start_stretched-->0.013<!--/v--> for the stretched pair. Two scans of five values bring them to <!--v:seq_tuned_clock-->0.016<!--/v--> and <!--v:seq_tuned_stretched-->0.0076<!--/v-->, close to the designs at <!--v:seq_design_clock-->0.014<!--/v--> and <!--v:seq_design_stretched-->0.0064<!--/v--> in the same estimate. These are ten runs of about a second ([chapter 41](../chapters/41_sequences/README.md#finding-the-settings)).

## Noise mitigation

![The amplitude of ten kinds of noise that each scheme tolerates, over that of the most sensitive scheme, with what a laboratory has without and with a remedy](../chapters/42_noise/images/fig1_budget.png)

*__Fig. 8. What each scheme tolerates.__ The amplitude of ten kinds of noise at which ⟨n⟩ rises by half, over that of the most sensitive scheme, which the row names. The gray arrows lead from a laboratory without the technique to one with it, both assumed.*

Four demands remain, and common equipment meets each of them with one technique ([chapter 42](../chapters/42_noise/README.md)). A lock to a line of rubidium keeps the laser within <!--v:tol_laser-->2.3<!--/v--> MHz. Two servos hold the ratio of the strong tones of the clock pair within <!--v:tol_ratio-->6<!--/v--> percent. A trigger on the mains and a calibration between the runs hold the field of the stretched pair within <!--v:tol_field-->9<!--/v--> mG. One laser for both lattice beams, over equal paths, keeps their relative phase below <!--v:tol_phase-->−125<!--/v--> dBc/Hz at 300 kHz.

The field of the mains may reach <!--v:tol_mains-->16<!--/v--> mG for the stretched pair without a trigger and <!--v:tol_trigger-->31<!--/v--> mG with one. An error of <!--v:tol_laser-->2.3<!--/v--> MHz in the frequency of the laser raises ⟨n⟩ of the clock pair by half.

## The guided mode

One percent of the light in the LP₀₂ mode raises ⟨n⟩ of the clock pair with one EOM from <!--v:fair_ideal_cn-->0.016<!--/v--> to <!--v:fair_lp1_cn-->0.020<!--/v-->, with the light optimized for it. My photographs of the guided light need at least <!--v:md_low-->0.8<!--/v--> and <!--v:md_high-->1.3<!--/v--> percent, and a slightly larger beam at the entry of the fiber would avoid it ([chapter 19](../chapters/19_guided_mode/README.md)). [The launch of the two beams](../chapters/19_guided_mode/README.md#the-launch-of-the-two-cooling-beams) puts the pair between <!--v:launch_sums_cn_low-->0.020<!--/v--> and <!--v:launch_sums_cn_high-->0.094<!--/v--> at this share. An iris in front of each launch lens brings it to <!--v:launch_iris_mean-->0.019<!--/v--> on average ([chapter 47](../chapters/47_launch/README.md)).

## EIT cooling and Raman pulses

![The lowest mean occupation of EIT cooling and of the Raman pulses in the same conditions of the apparatus, for three sources of light](../chapters/37_best_scheme/images/fig1_against.png)

*__Fig. 9. Both methods in the same conditions,__ with every setting optimized for each condition. A full symbol is the lowest ⟨n⟩ of a method. The open circles are the clock pair, in (c) at 25 G, which tolerates a field error of 0.3 G. (a) ⁸⁷Rb and (b) ⁸⁵Rb with light from the 780 nm laser through AOMs. (c) ⁸⁷Rb with one EOM for EIT cooling and a laser 500 GHz from the line for pulses. The first row holds pure light, one atom in a site and a steady field, and the next six change one condition. In the first shaded row light of 15 dB, 1 percent in LP₀₂, 10⁴ atoms and a scatter of 10 mG act together. The last row holds the medians and 68 percent of 32 sets of conditions.*

Raman pulses of about 20 µs cover the sidebands of nearly all the atoms in the core. Light 500 GHz from the line heats the atoms little, and one atom in a site then ends at <!--v:pulses_far_ideal-->0.00051<!--/v-->, against <!--v:eit_far_ideal-->0.0068<!--/v--> for EIT cooling with one EOM. Under all conditions together the methods end at <!--v:pulses_far_all-->0.014<!--/v--> and <!--v:eit_far_all-->0.023<!--/v--> (Fig. 9c).

With light of the 780 nm laser through AOMs they end closer to each other (Fig. 9a and b). In ⁸⁷Rb they reach <!--v:pulses_near_ideal-->0.0024<!--/v--> and <!--v:eit_near_ideal-->0.0058<!--/v--> in pure light, <!--v:pulses_near_10-->0.0083<!--/v--> and <!--v:eit_near_10-->0.0086<!--/v--> at 10 dB, and <!--v:pulses_near_all-->0.016<!--/v--> and <!--v:eit_near_all-->0.019<!--/v--> under all conditions together. Over these 32 sets the medians are <!--v:pulses_near_sets-->0.016<!--/v--> and <!--v:eit_near_sets-->0.025<!--/v-->, and the pulses on |1,−1⟩ end lower in <!--v:pulses_near_wins-->24<!--/v--> of them. The same vapor gives 2.6 times more ⁸⁵Rb. There the pulses lead down to 20 dB, and EIT cooling at 10 dB, with <!--v:eit_heavy_10-->0.033<!--/v--> against <!--v:pulses_heavy_10-->0.061<!--/v--> ([chapter 37](../chapters/37_best_scheme/README.md#the-same-conditions-for-both-methods)).

EIT cooling takes one laser and one EOM, and a second one for the pulses that read ⟨n⟩. To my knowledge it has not been shown in such a fiber yet. From 400/60 µK its stretched pair cools as fast as the pulses in the first 2 ms. Raman cooling takes a second laser or AOMs that bridge the ground splitting. Ten cycles of pulses after the EIT cooling of the clock pair lower its ⟨n⟩ from <!--v:then_before-->0.025<!--/v--> to <!--v:then_after-->0.0020<!--/v-->.

The model follows the spectra of the Raman cooling published for a hollow-core fiber. Further tests follow one atom with its whole density matrix and clouds with wave functions in three dimensions ([chapter 36](../chapters/36_raman_cooling/README.md#tests-of-the-model)).
