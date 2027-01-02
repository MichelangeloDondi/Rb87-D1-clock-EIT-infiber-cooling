# Results

[← README](../README.md) · [Testing the simulation](TESTING.md) · [The measurement](MEASUREMENT.md) · [Index](INDEX.md)

[The first page](../README.md) gives the design to build now and its limits. This page gives every configuration, the effect of each condition of the apparatus and the comparison of EIT cooling with Raman pulses.

## Optimized configurations

![The mean axial occupation of the configurations with one EOM, with two and with AOMs alone, for one and for several atoms in a site, and what each configuration takes](../images/results.png)

*__Fig. 1. The configurations__ by the EOMs of their cooling light, each with its pair of ground sublevels |F,m_F⟩. (a) ⟨n⟩ of the moving cloud with one atom in a site, in pure light and at extinction ratios of 20 and 10 dB. The open symbols are clouds that start in every axial level, in the light optimized for them. The bars hold 68 percent of 32 sets of conditions from assumed ranges and their median, in a field that repeats (upper bar) or varies by 10 mG (lower bar). (b) The same in pure light for clouds of 10⁴ and 10⁵ atoms, with 1.4 and 14 other atoms in a site. The dashed line is the 0.25 measured after Raman sideband cooling of ⁸⁵Rb in a hollow-core fiber ([Leong et al. 2020](https://doi.org/10.1038/s41467-020-19030-2)). (c) Devices and field of each configuration, the EOM of the measurement included. An error of the field as large as the value under "held to" raises ⟨n⟩ by half.*

Each row of Fig. 1 has all its settings optimized for each case ([chapter 14](../chapters/14_polarization/README.md#optimized-light-at-each-purity)). The clouds start at 200/30 µK (radial/axial), in light of the LP₀₁ mode without noise, and half of the light of an EOM returns. [Limitations](LIMITATIONS.md#main-assumptions) gives a test of each assumption.

The clouds hold the atoms that the trap binds, <!--v:kept_share-->52<!--/v--> percent of a thermal cloud in the core at 200/30 µK ([limitations](LIMITATIONS.md#cloud-selection-in-chapters-8-to-10)). They also leave out the <!--v:hot_share-->0.8<!--/v--> percent that start in the highest axial levels, which add at most <!--v:hot_others-->0.002<!--/v--> to ⟨n⟩ in most kinds of light. With all the atoms the clock pair at 25 G reaches <!--v:hot_field_all-->0.018<!--/v-->. In light optimized for all of them the stretched pair of the D1 line with one EOM reaches <!--v:hot_d1s_light-->0.010<!--/v--> and the long-term design <!--v:hot_laser_light-->0.021<!--/v--> ([chapter 14](../chapters/14_polarization/VALIDATION.md#f-the-axial-levels)).

![The three designs and their tolerance to the magnetic field](../images/designs.png)

*__Fig. 2. Three designs.__ (a) The design to build now, with two drives on the EOM. (b) The model system, without a pump. (c) The long-term design, with a pump laser at 780 nm, at the clock field of 3.23 G. (d) ⟨n⟩ of the moving cloud against the error of the field along the fiber.*

- The design to build now takes the clock pair |1,−1⟩, |2,+1⟩ on the D2 line, with two drives on the EOM and the AOM at <!--v:fair_drive_cn-->134<!--/v--> MHz (Fig. 2a). It reaches ⟨n⟩ = <!--v:fair_ideal_cn-->0.016<!--/v-->, and <!--v:fair_held_cn-->96<!--/v--> percent of the simulated atoms end trapped in the axial ground level. At 20 dB it reaches <!--v:fair_dB20_cn-->0.023<!--/v-->.
- One more pair of coils gives 25 G. At 10 dB the clock pair then reaches <!--v:fair_dB10_ch-->0.028<!--/v-->, compared with <!--v:fair_dB10_cn-->0.053<!--/v--> ([chapter 14](../chapters/14_polarization/README.md#impure-light-in-a-stronger-field)). The field may deviate by <!--v:high_bears-->0.3<!--/v--> G or tilt by <!--v:high_turned-->13<!--/v-->°.
- The stretched pair |1,+1⟩, |2,+1⟩ takes the same parts and a tilted field of <!--v:eq_field-->50<!--/v--> G held within about 8 mG ([chapter 29](../chapters/29_field_noise/README.md)). It reaches <!--v:fair_ideal_sn-->0.0068<!--/v-->, and <!--v:fair_dB10_sn-->0.0085<!--/v--> at 10 dB.
- With an EOM for each beam or with AOMs alone every tone is independent ([chapter 33](../chapters/33_aom_light/README.md)). The clock pair reaches <!--v:eq_d2_clock_aoms_pure-->0.011<!--/v--> and the stretched pair <!--v:eq_d2_stretched_aoms_pure-->0.0058<!--/v-->, in fields of 23 and 31 G.
- A laser at 795 nm with one EOM brings the two pairs to <!--v:eq_d1_clock_eom_pure-->0.020<!--/v--> and <!--v:eq_d1_stretched_eom_pure-->0.0064<!--/v-->, and independent tones bring them to <!--v:free_d1_shifted-->0.0049<!--/v--> and <!--v:vapor_87_D1_stretched_one-->0.0044<!--/v--> ([chapter 34](../chapters/34_cooling_channels/README.md#light-shift-by-a-further-tone)).
- The long-term design takes its pump from the 780 nm laser. At the clock field of Fig. 2c it reaches <!--v:design_later-->(2.1 ± 0.1) × 10⁻²<!--/v-->. Light optimized over all fields takes a reversed field of 24 G and reaches <!--v:eq_d1_clock_laser_pure-->0.016<!--/v-->, and <!--v:eq_d1_clock_laser_20-->0.018<!--/v--> at 20 dB.

Circular lattice light brings the stretched pair of the D1 line to <!--v:use_circle_d1-->0.0034<!--/v--> with one EOM and to <!--v:use_circle_free-->0.0026<!--/v--> with independent tones, the lowest value of EIT cooling in this study ([chapter 39](../chapters/39_circular_lattice/README.md#the-stretched-pair-in-circular-light)).

The same vapor gives 2.6 times more ⁸⁵Rb, and AOMs alone make its light. For a vapor that gives 10⁴ atoms of ⁸⁷Rb the stretched pair |2,+2⟩, |3,+2⟩ of ⁸⁵Rb reaches <!--v:vapor_85_D2_stretched_36-->0.022<!--/v--> on the D2 line, compared with <!--v:oc_d2_stretched_aoms_1.4-->0.011<!--/v--> for ⁸⁷Rb ([chapter 33](../chapters/33_aom_light/README.md#both-isotopes-from-the-same-vapor)). With independent tones the stretched pair of cesium reaches <!--v:cesium_d1s-->0.0029<!--/v--> at 895 nm and <!--v:cesium_d2s-->0.0042<!--/v--> at 852 nm ([chapter 46](../chapters/46_cesium/README.md)).

## Sensitivity to single conditions

![The mean axial occupation of the configurations on the D2 line with one condition of the apparatus changed at a time, with the light optimized for each condition](../images/conditions.png)

*__Fig. 3. One condition at a time.__ ⟨n⟩ of the moving cloud from 200/30 µK (radial/axial) on the D2 line. One condition of the apparatus changes in each row, and five change together in the last one. Every setting of the light is optimized for each row. The EOMs are those of the cooling light. The clouds of ⁸⁵Rb hold 2.6 times the atoms, as they come from the same vapor.*

When the returned light falls from a half to a quarter of the forward light, ⟨n⟩ of the clock pair with one EOM rises from <!--v:fair_ideal_cn-->0.016<!--/v--> to <!--v:fair_R25_cn-->0.019<!--/v-->, and that of the stretched pair from <!--v:fair_ideal_sn-->0.0068<!--/v--> to <!--v:fair_R25_sn-->0.0077<!--/v--> ([chapter 16](../chapters/16_light_powers/README.md)). A scatter of the field of 10 mG from run to run raises ⟨n⟩ of the stretched pair to <!--v:fair_g10_sn-->0.0083<!--/v--> ([chapter 29](../chapters/29_field_noise/README.md)). The clock pair tolerates an error of the field of 1 G. The initial temperature determines how many atoms stay trapped and changes their ⟨n⟩ by less than a factor of 2 ([chapter 18](../chapters/18_initial_temperature/README.md)). After the transport the atoms should have about <!--v:tr_r-->100<!--/v-->/<!--v:tr_z-->17<!--/v--> µK, with <!--v:tr_followed-->98<!--/v--> percent on bound orbits inside the core ([chapter 20](../chapters/20_transport/README.md)).

[Chapter 24](../chapters/24_tolerances/README.md#unmeasured-properties-of-the-apparatus) combines all these conditions in 32 sets from assumed ranges, with light of 10 to 35 dB. For the best launch and in light optimized for each set the medians are <!--v:fair_median_cn-->0.062<!--/v--> for the clock pair and <!--v:fair_median_sn-->0.025<!--/v--> for the stretched pair with one EOM, and <!--v:fair_median_ac-->0.035<!--/v--> and <!--v:fair_median_as-->0.023<!--/v--> with two EOMs. At 25 G the clock pair has <!--v:fair_median_ch-->0.070<!--/v-->. Averaged over all launches its median near 4 G is <!--v:fair_launch_median-->0.11<!--/v-->, and 68 percent of the sets lie between <!--v:fair_launch_from-->0.069<!--/v--> and <!--v:fair_launch_to-->0.15<!--/v-->. With an iris in front of each launch lens they lie between <!--v:launch_sets_from-->0.038<!--/v--> and <!--v:launch_sets_to-->0.067<!--/v--> ([chapter 47](../chapters/47_launch/README.md#statistics-over-the-likely-conditions)).

The returned light, its purity, the light in LP₀₂ and the number of atoms cause most of the spread. [An empirical formula](../chapters/24_tolerances/README.md#empirical-formula-for-a-measured-apparatus) gives ⟨n⟩ of the clock pair in optimized light from these four within about <!--v:law_near-->15<!--/v--> percent.

## The lattice and the number of atoms

![The mean axial occupation of the schemes against the depth and the wavelength of the lattice, with the light optimized in each lattice and with the light held, and the depths that each scheme tolerates with its light held](../images/depth.png)

*__Fig. 4. Dependence on the lattice.__ ⟨n⟩ from 200/30 µK (a) and (b) against the depth at 1064 nm and (c) against the wavelength at the depth of the study. The thick lines have every setting of the light optimized in each lattice, and the thin lines keep the tones of the study. (d) The depths within which ⟨n⟩ with the light held stays below 1.5 times its value at the depth of the study.*

With its light optimized a deeper lattice gives the same ⟨n⟩ of EIT cooling or a lower one (Fig. 4a and b). With its light held the design to build now tolerates a depth lower by <!--v:lat_tol_lo_d2c-->16<!--/v--> or higher by <!--v:lat_tol_hi_d2c-->41<!--/v--> percent (Fig. 4d). The sidebands of the thermometry give the depth within a few percent, after which the light can be set for it ([chapter 28](../chapters/28_lattice_map/README.md)).

![The mean axial occupation of both pairs on the D2 line over the wavelength and the power of the lattice, and the atoms that end in the axial ground level](../images/lattice.png)

*__Fig. 5. Lattices of other wavelengths and powers.__ ⟨n⟩ between 7 and 10 ms of (a) the clock pair and (b) the stretched pair, both on the D2 line in the light of one EOM. (c) The share of the atoms in the core, of a thermal cloud at 200/30 µK, that end trapped in the axial ground level of the clock pair. The dots are the lattices computed.*

At 1064 nm ⟨n⟩ of the clock pair lies between <!--v:lat_range_lo_d2c-->0.015<!--/v--> and <!--v:lat_range_hi_d2c-->0.018<!--/v--> from 0.25 to 2 W per beam, and that of the stretched pair between <!--v:lat_range_lo_d2s-->0.0051<!--/v--> and <!--v:lat_range_hi_d2s-->0.0075<!--/v--> (Fig. 5). At the depth of the study both fall toward the D lines, to <!--v:lat_nm_852_d2c-->0.011<!--/v--> and <!--v:lat_nm_852_d2s-->0.0047<!--/v--> at 852 nm. This wavelength requires another laser.

With 10⁴ atoms in a cloud of 1.1 mm rms length each atom shares its site with <!--v:dn_partners-->1.4<!--/v--> others on average. In light optimized for this cloud the clock pair with one EOM reaches <!--v:oc_d2_clock_eom_1.4-->0.022<!--/v--> and the stretched pair <!--v:oc_d2_stretched_eom_1.4-->0.014<!--/v--> ([chapter 23](../chapters/23_density/README.md)). A cloud with an optical depth of 100, as an efficient memory needs, absorbs the probe along its length. After 20 ms its last atoms have ⟨n⟩ = <!--v:od_last-->0.029<!--/v-->, compared with <!--v:od_first-->0.027<!--/v--> for the first ones ([chapter 26](../chapters/26_optical_depth/README.md)).

## The polarization of the lattice

![The mean axial occupation of the clock pair of the D2 line in linear and in circular lattice light, at two fields and against the power of the lattice](../chapters/39_circular_lattice/images/fig4_cooling.png)

*__Fig. 6. The clock pair of the D2 line in linear and in circular lattice light.__ Simulated ⟨n⟩ of the moving clouds from 200/30 µK in pure cooling light, with the settings optimized for each point. (a) In the lattice of the study, at two fields. (b) With the EOM, against the power of the lattice ([chapter 39](../chapters/39_circular_lattice/README.md)).*

The lattice shifts the two sublevels of the clock pair by different amounts, which depend on the orbit of each atom. Circular lattice light at <!--v:use_zero-->5.25<!--/v--> G removes this shift, which limits [a memory for light](APPLICATIONS.md#optical-memory). In this light the clock pair reaches ⟨n⟩ = <!--v:circular_eom-->0.014<!--/v--> with the EOM. At <!--v:circular_deep_W-->2<!--/v--> W per beam it reaches <!--v:circular_deep-->0.0083<!--/v-->, compared with <!--v:circular_deep_lin-->0.015<!--/v--> in linear light ([chapter 39](../chapters/39_circular_lattice/README.md)).

## Tuning in the laboratory

![The mean axial occupation of simulated laboratories at the start and after each of four scans, for one, three and ten runs in each point](../chapters/41_sequences/images/fig3_tuning.png)

*__Fig. 7. Tuning of simulated laboratories.__ ⟨n⟩ of 24 simulated laboratories for each pair, at the start and after each scan of five values, with the median and 68 percent of them. The dashed line is the design.*

A laboratory begins with settings that deviate from the optimal ones. With rms errors of 2 MHz for the laser, 10 percent for its power and 15 kHz for the modulation frequency the median ⟨n⟩ is <!--v:seq_start_clock-->0.030<!--/v--> for the clock pair and <!--v:seq_start_stretched-->0.013<!--/v--> for the stretched pair. Two scans of five values bring them to <!--v:seq_tuned_clock-->0.016<!--/v--> and <!--v:seq_tuned_stretched-->0.0076<!--/v-->, close to the designs at <!--v:seq_design_clock-->0.014<!--/v--> and <!--v:seq_design_stretched-->0.0064<!--/v--> in the same estimate. These are ten runs of about a second ([chapter 41](../chapters/41_sequences/README.md#tuning-procedure)).

## Noise mitigation

![The amplitude of ten kinds of noise that each scheme tolerates, over that of the most sensitive scheme, with the noise of a laboratory without and with a technique against it](../chapters/42_noise/images/fig1_tolerances.png)

*__Fig. 8. Tolerance of each scheme.__ The amplitude of ten kinds of noise at which ⟨n⟩ rises by half, over that of the most sensitive scheme, whose tolerance is given in the label of the row. Open symbols with an arrow tolerate more than the largest amplitude computed. The gray arrows lead from a laboratory without the technique to one with it, both assumed.*

Four requirements remain, and common equipment meets each of them with one technique ([chapter 42](../chapters/42_noise/README.md)). A lock to a line of rubidium keeps the laser within <!--v:tol_laser-->2.3<!--/v--> MHz. Two servos hold the ratio of the strong tones of the clock pair within <!--v:tol_ratio-->6<!--/v--> percent. A trigger on the power line and a calibration between the runs hold the field of the stretched pair within <!--v:tol_field-->9<!--/v--> mG. One laser for both lattice beams, over equal paths, keeps their relative phase below <!--v:tol_phase-->−125<!--/v--> dBc/Hz at 300 kHz.

## The guided mode

![The mean axial occupation of both pairs against the sum of the phases of the two cooling beams for three shares of the second mode, and against the length of the fiber for Gaussian beams](../chapters/19_guided_mode/images/fig5_launch.png)

*__Fig. 9. The launch of the two cooling beams.__ Simulated ⟨n⟩ of the two pairs of the D2 line with one EOM, in the settings for one mode. (a) With three shares of every beam in LP₀₂, the smallest one for the clock pair alone, against the sum of the phases of the two beams. (b) For centered Gaussian beams of 18.4 µm against the length of the fiber ([chapter 19](../chapters/19_guided_mode/README.md#the-launch-of-the-two-cooling-beams)).*

One percent of the light in the LP₀₂ mode raises ⟨n⟩ of the clock pair with one EOM from <!--v:fair_ideal_cn-->0.016<!--/v--> to <!--v:fair_lp1_cn-->0.025<!--/v--> for equal profiles of the two cooling beams. My photographs of the guided light need at least <!--v:md_low-->0.8<!--/v--> and <!--v:md_high-->1.3<!--/v--> percent, and a slightly larger beam at the entry of the fiber would avoid it ([chapter 19](../chapters/19_guided_mode/README.md)). In the light for one mode [the launch of the two beams](../chapters/19_guided_mode/README.md#the-launch-of-the-two-cooling-beams) gives the pair an ⟨n⟩ between <!--v:launch_sums_cn_low-->0.023<!--/v--> and <!--v:launch_sums_cn_high-->0.088<!--/v--> at this share. An iris in front of each launch lens lowers it to <!--v:launch_iris_mean-->0.019<!--/v--> on average ([chapter 47](../chapters/47_launch/README.md)).

## EIT cooling and Raman pulses

![The lowest mean occupation of EIT cooling and of the Raman pulses in the same conditions of the apparatus, for three sources of light](../chapters/37_best_scheme/images/fig1_against.png)

*__Fig. 10. Both methods in the same conditions,__ with every setting optimized for each condition. A full symbol is the lowest ⟨n⟩ of a method. The open squares are the clock pair, in (c) at 25 G, which tolerates a field error of 0.3 G. (a) ⁸⁷Rb and (b) ⁸⁵Rb with light from the 780 nm laser through AOMs. (c) ⁸⁷Rb with one EOM for EIT cooling and a laser 500 GHz from the line for pulses. The first row holds pure light, one atom in a site and a steady field, and the next six change one condition. In the first shaded row light of 15 dB, 1 percent in LP₀₂, 10⁴ atoms and a scatter of 10 mG act together. In (c) a quarter of the light returns as well. The last row holds the medians and 68 percent of 32 sets of conditions.*

The values of EIT cooling in this section belong to the stretched pair, which reaches the lowest ⟨n⟩. The design to build now has a median of <!--v:fair_median_cn-->0.062<!--/v--> over the 32 sets of conditions.

Raman pulses of about 20 µs cover the sidebands of nearly all the atoms in the core. With light 500 GHz from the line one atom in a site reaches <!--v:pulses_far_ideal-->0.00051<!--/v-->, compared with <!--v:eit_far_ideal-->0.0068<!--/v--> for EIT cooling with one EOM. Under all conditions together the two methods reach <!--v:pulses_far_all-->0.018<!--/v--> and <!--v:eit_far_all-->0.020<!--/v--> (Fig. 10c).

With light of the 780 nm laser through AOMs the pulses reach <!--v:pulses_near_ideal-->0.0024<!--/v--> in pure light and EIT cooling <!--v:eit_near_ideal-->0.0058<!--/v--> (Fig. 10a). At 10 dB the values are <!--v:pulses_near_10-->0.0083<!--/v--> and <!--v:eit_near_10-->0.0086<!--/v-->, and under all conditions together <!--v:pulses_near_all-->0.020<!--/v--> and <!--v:eit_near_all-->0.017<!--/v-->. Over 32 sets the medians are <!--v:pulses_near_sets-->0.018<!--/v--> and <!--v:eit_near_sets-->0.023<!--/v-->, and the pulses on |1,−1⟩ reach the lower ⟨n⟩ in <!--v:pulses_near_wins-->23<!--/v--> of them. In ⁸⁵Rb EIT cooling reaches the lower ⟨n⟩ at 10 dB, <!--v:eit_heavy_10-->0.033<!--/v--> compared with <!--v:pulses_heavy_10-->0.061<!--/v--> ([chapter 37](../chapters/37_best_scheme/README.md#the-same-conditions-for-both-methods)).

EIT cooling takes one laser and one EOM, and a second one for the pulses that measure ⟨n⟩. Raman cooling takes a second laser or AOMs that bridge the ground splitting. Ten cycles of pulses after EIT cooling in the light of chapter 13 lower ⟨n⟩ of the clock pair from <!--v:then_before-->0.025<!--/v--> to <!--v:then_after-->0.0020<!--/v-->. For the Raman sideband cooling of ⁸⁵Rb in a hollow-core fiber the model gives ⟨n⟩ between 0.18 and 0.46, where Leong et al. (2020) measured 0.25 ([chapter 36](../chapters/36_raman_cooling/README.md#tests-of-the-model)).
