# 14. Polarization purity

<!-- begin nav -->
[← 13. Optical pumping by a second tone on the EOM](../13_second_drive/README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [15. Raman thermometry →](../15_raman_thermometry/README.md)
<!-- end nav -->

The earlier chapters take every tone as purely σ⁺ or σ⁻ about the field. Real light in the fiber also has a small opposite component. It opens the dark state and the pump then excites the atoms in the dark state. This chapter gives every tone the same extinction ratio, the power of its circular component over that of the opposite one. It then follows the moving clouds of chapters 11 to 13 again, with the power of the pump chosen for each ratio. The last section searches every setting at each ratio, for both pairs of sublevels and for each kind of light.

In the light of [chapter 13](../13_second_drive/README.md) ⟨n⟩ of the clock pair rises from <!--v:pol_n_d2_tone_pure-->0.026<!--/v--> with pure light to <!--v:pol_n_d2_tone_20-->0.041<!--/v--> at 20 dB and <!--v:pol_n_d2_tone_10-->0.14<!--/v--> at 10 dB. With every setting optimized the three values are <!--v:alike_d2_clock_eom_pure-->0.016<!--/v-->, <!--v:alike_d2_clock_eom_20-->0.023<!--/v--> and <!--v:alike_d2_clock_eom_10-->0.053<!--/v-->. This optimized light is the design to build now. The clock pair therefore needs about 20 dB at the atoms. The stretched pair of the same line reaches <!--v:alike_d2_stretched_eom_10-->0.0085<!--/v--> at 10 dB.

The clouds leave out the <!--v:hot_share-->0.8<!--/v--> percent of the atoms that start above the axial level 15. Most lights cool them as well, and they add at most <!--v:hot_others-->0.002<!--/v--> to ⟨n⟩. Three lights that were searched without these atoms cool them little. The clock pair of the D2 line at 25 G reaches <!--v:hot_field_all-->0.018<!--/v--> with them, and a new search gives no lower ⟨n⟩. On the D1 line a new search lowers ⟨n⟩ of the stretched pair with one EOM from <!--v:hot_d1s_all-->0.015<!--/v--> to <!--v:hot_d1s_light-->0.010<!--/v-->, and that of the clock pair with the pump laser from <!--v:hot_laser_all-->0.034<!--/v--> to <!--v:hot_laser_light-->0.021<!--/v-->. In circular lattice light the stretched pair of this line keeps its value ([validation](VALIDATION.md#f-the-axial-levels)).

## The exposure of the dark state

![The opposite components of the five tones on the D2 line, and the rate at which they excite the dark state in every cloud](images/fig1_paths.png)

*__Fig. 14.1. The exposure of the dark state.__ (a) The opposite components of the five tones of the D2 design, drawn from the two sublevels of the dark state (shaded). The arrows end at the frequencies of the tones, and all have the same width. The couplings to the other ground hyperfine level are not drawn. (b) The rate at which these components excite the dark state in each cloud of chapters 11 to 13, at an extinction ratio of 20 dB. It is the mean over atoms at rest, spread as the cloud at its start, and scales with the power of the opposite components.*

The dark state is mostly |1,−1⟩, with a small share of |2,+1⟩. For pure light the two paths of the probe and the control out of it cancel. The opposite components open further paths, which do not cancel (Fig. 14.1a).

The σ⁻ part of the probe drives |1,−1⟩ → |2′,−2⟩. This transition is several times stronger than |1,−1⟩ → |2′,0⟩, but it is detuned by tens of megahertz.

The σ⁺ part of the pump drives |1,−1⟩ → |1′,0⟩. On the axis this transition lies <!--v:gap_d2-->+9<!--/v--> MHz from |1,0⟩ → |1′,−1⟩, the transition of the pump, on the D2 line and <!--v:gap_d1-->−3<!--/v--> MHz on the D1 line. The lattice shifts both by tens of megahertz across the core, so that the atoms meet the resonance at some distance from the axis. The pump therefore raises the exposure about <!--v:more-->4 to 6<!--/v--> times (Fig. 14.1b).

On the D2 line at high field the σ⁻ part of the F = 2 repumper drives |2,+1⟩ → |1′,0⟩. This transition is resonant a few micrometers from the axis, so that this cloud is the most sensitive one.

The opposite components also create coherences between further sublevels, which the model keeps ([Appendix 14](APPENDIX.md)). Each cloud is a mean over the angles of the ellipses.

## The power of the pump

![The mean axial occupation of the pumped clouds against the extinction ratio, for several powers of the pump](images/fig2_pump.png)

*__Fig. 14.2. The pumped clouds at the clock field against the purity of the light.__ ⟨n⟩ averaged between 7 and 10 ms. Each curve holds one power of the pump, as a fraction of that of chapters 12 and 13. The points at the right end hold pure light.*

Too little pump leaves atoms in |1,0⟩ and |1,+1⟩, and too much heats those in |1,−1⟩. On the D2 line the full power stays best down to 20 dB (Fig. 14.2a). At 15 and 10 dB a third of it is better, and ⟨n⟩ is <!--v:pol_n_d2_tone_10-->0.14<!--/v--> at 10 dB, compared with <!--v:pol_full_d2_tone_10-->0.23<!--/v-->.

On the D1 line the pump from the 780 nm laser is best at a third of its power from 30 to 20 dB and at a tenth below (Fig. 14.2b). At 20 dB this lowers ⟨n⟩ from <!--v:pol_full_d1_laser_20-->0.053<!--/v--> to <!--v:pol_n_d1_laser_20-->0.038<!--/v-->. A laboratory can thus choose the power of the pump for the purity that it reaches.

## Configurations at equal purity

![The mean axial occupation of every configuration against the extinction ratio](images/fig3_configurations.png)

*__Fig. 14.3. The configurations of chapters 11 to 13 against the purity of the light.__ Open markers are the clouds without a pump, filled ones those with a pump at the best power of Fig. 14.2. The other settings are those of pure light.*

On the D2 line the second tone gives the lowest ⟨n⟩ at every ratio (Fig. 14.3a). Its ⟨n⟩ is lower than that of the better cloud without a pump by a factor of <!--v:gain_pure-->2.0<!--/v--> in pure light, <!--v:gain_20-->1.4<!--/v--> at 20 dB and <!--v:gain_10-->2.0<!--/v--> at 10 dB. Its ⟨n⟩ exceeds that of pure light by 25 percent at <!--v:needed_d2_tone-->24<!--/v--> dB.

On the D1 line the cloud without a pump near zero field has the lowest ⟨n⟩ only with pure light. Its ⟨n⟩ is 25 percent higher already at <!--v:needed_d1-->34<!--/v--> dB, for a reason that the next section gives. With the 780 nm pump the same rise comes at <!--v:needed_d1_laser-->25<!--/v--> dB. From 30 to 15 dB the cloud with the 780 nm pump has the lowest ⟨n⟩ of this line, or the same ⟨n⟩ as the lowest one. At 20 dB it reaches <!--v:pol_n_d1_laser_20-->0.038<!--/v-->, against <!--v:pol_n_d1_20-->0.060<!--/v--> near zero field.

## A further Λ system near zero field

![The further Λ system of the impure probe, and its effect on the cooling against the magnetic field](images/fig4_further.png)

*__Fig. 14.4. The further Λ system.__ (a) The control and both components of the probe on the D1 line, at the settings of the cloud near zero field. The σ⁻ part of the probe (arrow c) and the control (arrow a) meet on |2′,−2⟩. The clock pair is shaded, and circles mark the two-photon resonances. All arrows have the same width. (b) By how much an extinction ratio of 20 dB in the returned beam raises ⟨n⟩ of one atom on the axis. Filled circles hold the whole model. Open squares leave out the leg of the control on |2′,−2⟩.*

The returned beam alone causes the rise near zero field. At 20 dB it raises ⟨n⟩ of one atom on the axis from <!--v:beam_none-->0.039<!--/v--> to <!--v:beam_returned-->0.077<!--/v-->, and the forward beam alone only to <!--v:beam_forward-->0.040<!--/v-->. The σ⁻ part of the probe drives |1,−1⟩ → |2′,−2⟩, on which the control acts from |2,−1⟩. These two legs form a further Λ system (Fig. 14.4a).

This system has a narrow resonance of its own, which the Zeeman shift moves by 1.40 kHz/mG against the probe. At <!--v:further_carrier-->130<!--/v--> mG it meets the carrier of the probe and empties |1,−1⟩. At <!--v:further_blue-->340<!--/v--> mG it meets the blue sideband and heats the atoms (Fig. 14.4b). These two fields lie one axial frequency ω_z apart. At the <!--v:further_design-->55<!--/v--> mG of the design the wing of the first resonance already raises ⟨n⟩ by a factor of <!--v:further_at_design-->2.0<!--/v-->.

At the clock field both resonances are far away, and the factor of <!--v:further_clock-->1.3<!--/v--> is that of the detuned transition alone. This is why the designs with a pump, which cool at 3.23 G, tolerate less pure light.

## Impure light in a stronger field

![The lowest estimate of the mean axial occupation of the clock pair against the magnetic field for four purities of the light, its clouds at 25 G against the extinction ratio, the transitions of the pump across the core at two fields, and the estimate against the angle between the polarization ellipses of the two beams](images/fig5_field.png)

*__Fig. 14.5. The clock pair of the D2 line against the field,__ in the light of one EOM. (a) The lowest estimate of ⟨n⟩ in pure light and at three extinction ratios, with every other setting searched again at each field. (b) The clouds at 25 G with half and with a quarter of the light returned, and those at the settings of Fig. 14.6. (c) The transition that the pump drives (green) and that of its opposite component (vermilion) from the frequency of the pump, in the light for 10 dB. The gray band is the natural width. (d) The estimate (lines) and clouds at 10 dB near 7 G (circles) against the angle between the polarization ellipses of the two beams, in the light optimized for ellipses in the same direction.*

In impure light the estimate falls beyond 12 G and is lowest between <!--v:scan_from-->25<!--/v--> and <!--v:scan_to-->28<!--/v--> G.

At 25 G the clouds reach <!--v:high_pure-->0.013<!--/v--> in pure light, <!--v:high_20-->0.015<!--/v--> at 20 dB and <!--v:high_10-->0.028<!--/v--> at 10 dB (Fig. 14.5b). In pure light the atoms of the highest axial levels cancel this decrease. With them the pair reaches <!--v:hot_field_all-->0.018<!--/v-->, and near 4 G <!--v:hot_clock_two-->0.017<!--/v-->. The same laser, EOM and AOM make this light, with the AOM at <!--v:high_aom-->116 to 125<!--/v--> MHz and the pump <!--v:high_pump-->7<!--/v--> MHz below its transition. With a quarter of the light returned one set of settings reaches <!--v:one_20-->0.019<!--/v-->, <!--v:quarter_15-->0.021<!--/v--> and <!--v:one_10-->0.033<!--/v--> at 20, 15 and 10 dB.

Near <!--v:opp_field_near-->7<!--/v--> G the opposite component of the pump causes most of the additional heating. It drives |1,−1⟩ → |1′,0⟩ and excites the sublevel of the dark state. At 10 dB the opposite components raise the estimate from <!--v:opp_none_near-->0.024<!--/v--> to <!--v:opp_all_near-->0.048<!--/v-->, and without this one transition it is <!--v:opp_without_near-->0.032<!--/v-->. The transition lies <!--v:opp_apart_near-->11<!--/v--> MHz from |1,0⟩ → |1′,−1⟩, which the pump has to drive. At 25 G the two are <!--v:opp_apart_high-->33<!--/v--> MHz apart (Fig. 14.5c). The pump then empties |1,0⟩ <!--v:opp_empties-->5<!--/v--> times faster and excites |1,−1⟩ <!--v:opp_excites-->16<!--/v--> times less.

The direction of the two ellipses matters at 10 dB (Fig. 14.5d). The control and the probe with one opposite component each couple |1,0⟩ and |2,0⟩. The rate of this coupling follows the angle between the two ellipses ([Appendix F](APPENDIX.md#f-the-direction-of-the-ellipses)),

```math
|\Omega_2|^2 \propto \varepsilon \sin^2(\alpha_p - \alpha_c).
```

Here ε is the share of the opposite component, and α_c and α_p are the angles of the long axes of the ellipses of the forward and of the returned beam. Near <!--v:opp_field_near-->7<!--/v--> G the probe lies close to the red sideband of |1,0⟩ → |2,0⟩, so that the light also cools the atoms that left the dark state for |1,0⟩. The clouds reach <!--v:turned_0-->0.056 ± 0.002<!--/v--> with ellipses in the same direction and <!--v:turned_90-->0.041 ± 0.001<!--/v--> with crossed ones. At 15 dB crossed ellipses lower the estimate by <!--v:crossed_15-->7<!--/v--> percent, and at 20 dB or at 25 G the direction changes it by at most <!--v:crossed_other-->1<!--/v--> percent. The values of this chapter hold for ellipses in the same direction, which is the least favorable case for this pair.

At 25 G the transition of the clock pair shifts by <!--v:high_slope-->19<!--/v--> kHz/G, and the estimate rises by half when the field deviates by <!--v:bears_high_20-->0.3<!--/v--> G, or one percent. A field turned by <!--v:turned_high_pure-->13<!--/v-->° from the fiber raises it as much, and near 4 G one turned by <!--v:turned_near_pure-->6<!--/v-->°. The design to build now stays near 4 G, where the field may deviate by one gauss. Light in LP₀₂ heats the atoms more at 25 G, and [Appendix 24E](../24_tolerances/APPENDIX.md#e-the-field-for-a-measured-apparatus) gives the field with the lower ⟨n⟩ for a measured apparatus.

## Optimized light at each purity

A laboratory sets its light for the purity that it has. Fig. 14.6 therefore searches every setting at each ratio in the same way ([Appendix E](APPENDIX.md#e-the-common-search)). The values come from clouds that were not used in this search. The field of the design stays below 10 G. On the D2 line the optimal drive of the AOM is 134 MHz for the clock pair and 206 MHz for the stretched pair ([chapter 24](../24_tolerances/README.md#the-aom-of-the-returned-beam)). The light of AOMs also holds the weak σ⁺ line that empties |1,0⟩ ([chapter 17](../17_stretched_pair/README.md)).

![The mean axial occupation of the clock pair and of the stretched pair on both lines and with each light against the extinction ratio, with every setting optimized at each ratio](images/fig6_alike.png)

*__Fig. 14.6. Light optimized for each purity.__ ⟨n⟩ between 7 and 10 ms from 200/30 µK of (a) the clock pair and (b) the stretched pair, on the D2 line (brown) and on the D1 line (black). The light is that of an EOM with two drives, of an AOM for each tone, or of an EOM with one drive and a pump laser at 780 nm.*

The stretched pair of the D2 line is the least sensitive to impure light (Fig. 14.6b). With an EOM it reaches <!--v:alike_d2_stretched_eom_pure-->0.0068<!--/v--> with pure light and <!--v:alike_d2_stretched_eom_10-->0.0085<!--/v--> at 10 dB. The ⟨n⟩ of the clock pair of the same line rises from <!--v:alike_d2_clock_eom_pure-->0.016<!--/v--> to <!--v:alike_d2_clock_eom_10-->0.053<!--/v--> (Fig. 14.6a). At 15 and 10 dB its pump lies <!--v:pump_above-->17 to 19<!--/v--> MHz above |1,0⟩ → |1′,−1⟩, and in purer light below it ([validation](VALIDATION.md#e-searches-from-other-settings)). An AOM for each tone lowers ⟨n⟩ of the clock pair at every ratio, to <!--v:alike_d2_clock_aoms_10-->0.023<!--/v--> at 10 dB.

On the D1 line the clock pair is less sensitive to impure light than on the D2 line, and the stretched pair is more sensitive. With an EOM their ⟨n⟩ rises from <!--v:alike_d1_clock_eom_pure-->0.020<!--/v--> and <!--v:alike_d1_stretched_eom_pure-->0.0064<!--/v--> in pure light to <!--v:alike_d1_clock_eom_10-->0.032<!--/v--> and <!--v:alike_d1_stretched_eom_10-->0.016<!--/v--> at 10 dB. With a pump laser the clock pair reaches <!--v:alike_d1_clock_laser_pure-->0.016<!--/v--> and <!--v:alike_d1_clock_laser_10-->0.031<!--/v-->, in a reversed field of 24 to 26 G. With every atom of the start the stretched pair reaches <!--v:hot_d1s_light-->0.010<!--/v--> and <!--v:hot_d1s_10_light-->0.022<!--/v-->, and the clock pair with the pump laser <!--v:hot_laser_light-->0.021<!--/v--> and <!--v:hot_laser_10_light-->0.046<!--/v--> ([validation](VALIDATION.md#f-the-axial-levels)). With an AOM for each tone one more tone, which shifts the two sublevels, lowers both pairs of this line ([chapter 34](../34_cooling_channels/README.md#light-shift-by-a-further-tone)).

In the light of the EOM the clock pair of the D1 line reaches a lower ⟨n⟩ at 20 dB than in pure light, <!--v:alike_d1_clock_eom_20-->0.019<!--/v--> in a field of 35 G with the AOM at 750 MHz. Its light uses the impurity. The estimate is <!--v:component_both-->0.013<!--/v--> with both beams at 20 dB and <!--v:component_returned-->0.22<!--/v--> with a pure forward beam.

In AOM light the stretched pair reaches <!--v:alike_d2_stretched_aoms_20-->0.0075<!--/v--> at 20 dB and <!--v:alike_d2_stretched_aoms_10-->0.0086<!--/v--> at 10 dB, where its weak line uses the impurity as well. At these settings the estimate is <!--v:component_free_10_pure-->0.022<!--/v--> in pure light and <!--v:component_free_10_impure-->0.0072<!--/v--> at 10 dB.

The values are means over two opposite phases of the two circular components, which the experiment does not control. One phase alone lies within <!--v:alike_phase_most-->17<!--/v--> percent of them.

The [appendix](APPENDIX.md) holds the derivations and the [validation](VALIDATION.md) the numerical checks.
