# 17. Stretched pair in a tilted field

<!-- begin nav -->
[← 16. Returned light and lattice power](../16_light_powers/README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [18. Initial temperature and a second drive tone →](../18_initial_temperature/README.md)
<!-- end nav -->

The clock pair of the earlier chapters reaches its excited states through F′ = 2 and F′ = 1 and has no exact dark state. This chapter takes the pair |1,+1⟩ and |2,+1⟩, which meet on |2′,+2⟩. Light takes F = 1 to no other sublevel with m′ = 2, so that the main component of the dark state is not excited. The frequency of the pair moves linearly with the field, and the sublevel |2,+2⟩ collects the atoms.

A field tilted from the fiber empties this sublevel with the cooling light itself. On the D1 line the moving cloud then reaches ⟨n⟩ = <!--v:n_along-->(1.2 ± 0.1) × 10⁻²<!--/v-->, and on the D2 line <!--v:n_D2_along-->(1.3 ± 0.1) × 10⁻²<!--/v-->. Between 7 and 10 ms ⟨n⟩ of the D2 cloud is <!--v:alike_D2-->1.5<!--/v--> times lower than that of the clock pair of this line with settings optimized alike. In 50 G the factor is <!--v:eq_ratio_pure-->2.3<!--/v--> ([chapter 14](../14_polarization/README.md#optimized-light-at-each-purity)). Both pairs take the same laser and modulators. After 3 ms both clouds have about a third of the ⟨n⟩ of the clock pair.

## The pair on both lines

![The stretched pair as a level scheme on the D1 and on the D2 line](images/fig1_scheme.png)

*__Fig. 17.1. The stretched pair, (a) on the D1 line and (b) on the D2 line.__ The control is blue and the probe green and dashed, at the settings of the clouds. Each part above one percent of the power of its beam is drawn. The light blue arrows in (b) are the weak line of the second drive. The shaded arrows form the Λ system, and the circle marks its two-photon resonance. The stars mark parts within a linewidth of their transition. The gray lines are the sublevels without the light of the lattice.*

On the D1 line the dark state is exact, since σ⁺ light takes both sublevels of the pair to |2′,+2⟩ alone. On the D2 line the control also takes |2,+1⟩ to |3′,+2⟩ (Fig. 17.1b). Only a small part of the dark state is in |2,+1⟩, the fraction (Ω_p/Ω_c)², so that this path has little effect. [Theory](../../theory/stretched_pairs.md) derives the dark state, the light in a tilted field and the rates at which the light empties the other sublevels.

## The field and the light

![The fiber with the two circular beams, the field against the axis and the two pairs of coils](images/fig2_geometry.png)

*__Fig. 17.2. The field and the light around the fiber.__ Both beams are σ⁺ about the axis z. The field points against z at a small angle, from a pair of coils around the axis and a weaker one across it. The coils are not to scale.*

Both beams have the same circular polarization about z, so that the quarter-wave plate before the mirror of the AOM is taken out. In the tilted field each beam has a π part, <!--v:pi_share-->2.6<!--/v--> percent of its power at <!--v:angle-->13<!--/v-->°. The π part of the control drives |2,+2⟩ → |2′,+2⟩ and empties the sublevel in which σ⁺ light alone would collect the atoms.

On the D1 line the coils along the fiber give <!--v:field_axial-->46<!--/v--> G and those across it <!--v:field_across-->11<!--/v--> G. The two repumpers are not needed here. The shift f_A only has to keep them away from every transition, and the clouds take f_A = −400 MHz, from an AOM near 200 MHz.

On the D2 line no cooling tone comes near a transition of |1,−1⟩, and an atom that falls there keeps its quanta for milliseconds. A second drive of the EOM can add a weak line on |1,−1⟩ → |0′,0⟩ (arrow l in Fig. 17.1b), with <!--v:line_power-->6 × 10⁻⁴<!--/v--> of the power of the control. It takes the <!--v:trapped_share-->0.8<!--/v--> percent of the atoms that are there out of |1,−1⟩ and lowers ⟨n⟩ from <!--v:n_no_line-->0.015 ± 0.001<!--/v--> to <!--v:n_with_line-->0.013 ± 0.001<!--/v-->. The clouds of the D2 line below hold this line. In pure light the scheme works without it, but impure light sends many more atoms to |1,−1⟩ ([tolerances](#tolerances)).

## The angle of the field

![The mean axial occupation on the axis against the angle between the field and the fiber, and the populations of the ground sublevels](images/fig3_angle.png)

*__Fig. 17.3. One atom on the axis against the angle between the field and the fiber.__ ⟨n⟩ after 10 ms for (a) both pairs on the D1 line and (b) the second pair on the D2 line, with the other settings optimized at each angle. (c) The populations of the ground sublevels on the D1 line at these settings, for the pair of circles up to 30° and for that of squares above.*

On the D1 line a field near the fiber gives the lowest ⟨n⟩, between 7° and 14° (Fig. 17.3a). At a smaller angle the atoms wait longer in |2,+2⟩. At a larger one the π part of the probe excites |1,+1⟩ out of the dark state.

A field across the fiber needs another pair. The control then drives |2,+2⟩ → |2′,+2⟩ with π light, and light without a σ⁻ part about the field keeps the atoms at positive m ([Sect. T.35](../../theory/stretched_pairs.md#t35-light-along-the-fiber-in-a-tilted-field)). On the D1 line ⟨n⟩ rises from <!--v:across_30-->3.8 × 10⁻³<!--/v--> at 30° to <!--v:across_80-->4.8 × 10⁻²<!--/v--> at 80°, and linear light at 90° gives <!--v:across_90-->2.3 × 10⁻²<!--/v-->. Near the normal the σ⁺ part of each beam is only slightly stronger than its σ⁻ part, and the atoms spread over more sublevels (Fig. 17.3c).

The D2 line also cools in a field across the fiber (Fig. 17.3b). The control is then linear along the field and the probe linear across it, and ⟨n⟩ is <!--v:across_90_D2-->8.6 × 10⁻³<!--/v--> at 90°. The σ⁻ part of the probe drives |1,+1⟩ → |F′,0⟩ out of the dark state. On the D2 line the Zeeman shift of |2′,+2⟩ is four times that on the D1 line and takes this transition away from the probe. Without the transition the D1 line would reach <!--v:across_90_off-->6.9 × 10⁻³<!--/v--> as well.

## The strength of the field

![The mean axial occupation against the field, for one atom on the axis and for the moving cloud](images/fig4_field.png)

*__Fig. 17.4. The stretched pair against the field.__ (a) ⟨n⟩ of one atom on the axis of the D1 line at 10°, with the settings optimized at each field. The dotted line is the clock pair of chapter 7. (b) ⟨n⟩ of the moving clouds of both lines. Filled markers have the settings optimized at each negative field. The open ones keep those of the D2 cloud at −<!--v:field_D2-->29<!--/v--> G. (c) The D2 cloud in light of 10 dB, with settings optimized at each field, and the clock pair in the same light.*

A field against the axis gives a lower ⟨n⟩ than one along it. At −50 G ⟨n⟩ on the axis is <!--v:axis_50-->1.8 × 10⁻³<!--/v--> and at +50 G <!--v:axis_p50-->8.7 × 10⁻³<!--/v-->, where the clock pair reaches <!--v:clock_axis-->5.2 × 10⁻³<!--/v--> (Fig. 17.4a). The field brings the control close to |2,+2⟩ → |2′,+2⟩ and the probe close to |1,0⟩ → |2′,+1⟩, while the pair keeps its detuning ([Sect. T.38](../../theory/stretched_pairs.md#t38-the-strength-and-the-sign-of-the-field)). The cooling light then pumps back the atoms that leave the pair.

On the D1 line a few gauss are enough for the cloud to cool as the clock pair without a pump, to <!--v:cloud_3-->0.019<!--/v--> at −3 G. ⟨n⟩ falls to <!--v:n_along_window-->0.011<!--/v--> at −<!--v:field-->47<!--/v--> G (Fig. 17.4b).

On the D2 line the settings must follow the field. With the settings optimized again ⟨n⟩ is <!--v:weaker_20-->0.015<!--/v--> at −20 G and <!--v:weaker_10-->0.025<!--/v--> at −10 G. At the settings of −<!--v:field_D2-->29<!--/v--> G it would be <!--v:cloud_D2_20-->0.045<!--/v--> and <!--v:cloud_D2_10-->0.097<!--/v--> there. The detuning moves most, from <!--v:Delta_D2-->43<!--/v--> MHz at −<!--v:field_D2-->29<!--/v--> G to <!--v:Delta_D2_20-->34<!--/v--> MHz at −20 G. A field of 20 G is therefore enough to stay below the clock pair, which reaches <!--v:own_clock_pure-->0.018<!--/v--> with settings optimized alike. At −50 G ⟨n⟩ falls to <!--v:own_f_50-->0.0068<!--/v-->.

In light of 10 dB the field has a larger effect (Fig. 17.4c). There ⟨n⟩ is <!--v:own_f10_50-->0.0086<!--/v--> at −50 G, <!--v:own_f10_40-->0.015<!--/v--> at −40 G and <!--v:own_f10_30-->0.019<!--/v--> at −30 G. At −20 G it is <!--v:own_f10_20-->0.052<!--/v-->. The clock pair in the same light has <!--v:own_clock_10-->0.063<!--/v-->. A field of 30 G thus keeps ⟨n⟩ of the stretched pair lower by a factor of <!--v:own_f10_gain-->3<!--/v-->.

## The moving cloud

![The mean axial occupation of the clouds against time on both lines](images/fig5_clouds.png)

*__Fig. 17.5. The clouds of the stretched pairs beside those of the clock pair.__ ⟨n⟩ of all the atoms still trapped, on (a) the D1 line and (b) the D2 line. The clouds of the clock pair are those of [chapter 13](../13_second_drive/README.md).*

The stretched pair cools the cloud faster and to a lower ⟨n⟩. Within 3 ms ⟨n⟩ falls to <!--v:n_3ms-->0.021<!--/v--> on the D1 line and to <!--v:n_D2_3ms-->0.023<!--/v--> on the D2 line, when the clock pair is still at <!--v:n_3ms_clock-->0.071<!--/v-->. Between 7 and 10 ms ⟨n⟩ of the D1 cloud is lower than that of the clock pair without a pump by a factor of <!--v:gain_plain-->1.7<!--/v-->. The D2 cloud, in a field of <!--v:field_D2-->29<!--/v--> G at <!--v:angle_D2-->11<!--/v-->° from the fiber, has a <!--v:gain_D2-->2.4<!--/v--> times lower ⟨n⟩ than the design of [chapter 13](../13_second_drive/README.md). Once the settings of the clock pair are optimized as widely ([tolerances](#tolerances)) this factor is <!--v:alike_D2-->1.5<!--/v-->.

After 10 ms <!--v:home_share-->97<!--/v--> percent of the trapped atoms are in |1,+1⟩, and <!--v:p0_along-->99<!--/v--> percent in the axial ground level. The cooling loses <!--v:lost_along-->1.0<!--/v--> percent of the atoms and takes <!--v:photons_along-->14<!--/v--> photons per atom. A start spread evenly over the eight ground sublevels reaches <!--v:n_even-->0.011<!--/v-->.

The second pair drives the control on |2,+2⟩. On the D1 line it cools the cloud best in a field <!--v:across_angle-->32<!--/v-->° from the axis, to <!--v:n_across-->0.017<!--/v-->. With the field at 60° or more from the axis it stays at <!--v:n_normal-->0.045<!--/v-->. On the D2 line it reaches <!--v:n_across_D2-->0.036<!--/v--> in linear light and a field of <!--v:field_across_D2-->36<!--/v--> G at <!--v:angle_across_D2-->83<!--/v-->°. A field across the fiber thus leaves this line with a higher ⟨n⟩ than the field near the fiber and than the clock pair with the second EOM tone.

A Raman pulse on |1,+1⟩ → |2,+1⟩ measures these atoms as the pulse of [chapter 15](../15_raman_thermometry/README.md) measures |1,−1⟩. On the D1 line it would give <!--v:raman_along-->0.9<!--/v--> times the ⟨n⟩ of all the atoms, and on the D2 line <!--v:raman_D2-->0.7<!--/v--> times.

## Tolerances

![The mean axial occupation of the cloud against the error of the field, the error of its angle, the purity of the light and the returned light](images/fig6_errors.png)

*__Fig. 17.6. The tolerances of the clouds.__ ⟨n⟩ between 7 and 10 ms with every tone held. The error of the field is one of magnitude in (a) and of angle in (b). The light has a finite extinction ratio in (c), at the worse of two phases of the ellipse. The triangles are the D2 cloud without its weak line. It returns with less power in (d), while the index of the EOM keeps the probe.*

The two-photon resonance of the pair moves by <!--v:slope-->1.40<!--/v--> kHz/mG. On the D1 line ⟨n⟩ is at most <!--v:D1_20mG-->0.017<!--/v--> for errors up to 20 mG (Fig. 17.6a). On the D2 line it stays below 0.02 from 20 mG too strong to 10 mG too weak and is <!--v:D2_p20-->0.052<!--/v--> at 20 mG too weak. The field must therefore stay within about 10 mG over the atoms, <!--v:uniform-->3 × 10⁻⁴<!--/v--> of its <!--v:field_D2-->29<!--/v--> G. A Helmholtz pair of 10 cm radius gives this field with <!--v:coil_turns-->320<!--/v--> ampere-turns in each coil. It is uniform to 1.2 × 10⁻⁴ within 1 cm of its center, so that the stability of the current in the coils limits the field. The clock pair with the second EOM tone tolerates an error of a gauss. The angle of the field may deviate by <!--v:err_deg-->4<!--/v-->° on both lines.

The molasses needs a field near zero, so that the coils switch on while the lattice carries the atoms into the fiber. With the time constant τ of the coils and of the eddy currents around them the field settles to 10 mG after

```math
t = \tau \ln\frac{29\ \mathrm{G}}{10\ \mathrm{mG}} \approx 8\tau. \qquad (17.1)
```

A ripple of this size has little effect from 50 Hz to 200 kHz ([chapter 29](../29_field_noise/README.md)).

Elliptical lattice light acts as a further field along the axis, <!--v:vector_mG-->1.7<!--/v--> mG for a Stokes parameter S₃/S₀ of 0.01 ([limitations](../../docs/LIMITATIONS.md#polarization-purity)). It follows the intensity across the core, so that a new setting of the coils removes its mean alone. The rest has no effect up to S₃/S₀ = 0.2 ([chapter 29](../29_field_noise/README.md#circular-component-of-the-lattice-light)).

With the settings of pure light ⟨n⟩ at 20 dB is at most <!--v:n_20dB-->0.019<!--/v--> on the D1 line and <!--v:n_20dB_D2-->0.029<!--/v--> on the D2 line, against <!--v:clock_20dB_D2-->0.041<!--/v--> for the design of chapter 13 ([chapter 14](../14_polarization/README.md)). At 10 dB the cooling fails on both lines (Fig. 17.6c). The σ⁻ component takes both sublevels of the pair to m′ = 0, a path that the dark state does not cancel ([Appendix C](APPENDIX.md#c-the-purity-of-the-light-on-the-axis)).

Impure light also makes the weak line of the D2 line necessary. Without it <!--v:collected_20-->8 to 17<!--/v--> percent of the atoms collect in |1,−1⟩ at 20 dB, and ⟨n⟩ is <!--v:bare_20-->0.033 to 0.13<!--/v-->. With the line ⟨n⟩ is <!--v:line_15-->0.036 to 0.11<!--/v--> at 15 dB. A second dark state causes most of this rise ([chapter 27](../27_dark_states/README.md#the-second-dark-state-of-the-stretched-pair)).

Settings optimized for impure light change this on the D2 line (stars in Fig. 17.6c). The stretched pair then reaches <!--v:own_pair_20-->0.0081<!--/v--> at 20 dB, <!--v:own_pair_15-->0.0082<!--/v--> at 15 dB and <!--v:own_pair_10-->0.0096<!--/v--> at 10 dB, compared with <!--v:own_pair_pure-->0.0090<!--/v--> in pure light. The clock pair, optimized in the same way, has <!--v:own_clock_20-->0.025<!--/v-->, <!--v:own_clock_15-->0.036<!--/v--> and <!--v:own_clock_10-->0.063<!--/v-->. The longer search of [chapter 14](../14_polarization/README.md#optimized-light-at-each-purity) gives <!--v:eq_d2_stretched_eom_10-->0.0085<!--/v--> and <!--v:eq_d2_clock_eom_10-->0.053<!--/v--> at 10 dB. The field of the stretched pair is <!--v:own_field-->50<!--/v--> G, the largest of the search, at <!--v:own_angle-->9<!--/v-->° from the fiber. There the control empties |2,+2⟩ and the weak line empties |1,0⟩, both on resonance ([Appendix E](APPENDIX.md#e-impure-light-with-settings-of-its-own)). An error of 10 mG raises its ⟨n⟩ at 10 dB to at most <!--v:own_error-->0.019<!--/v-->. Errors of 10 percent in the power of the light leave it at or below <!--v:own_moved-->0.011<!--/v-->.

The returned light has little effect on the D2 line. There ⟨n⟩ is <!--v:D2_R008-->0.011<!--/v--> at R = 0.08, as at R = 0.5 (Fig. 17.6d), since neither repumper is needed. On the D1 line it rises to <!--v:D1_R008-->0.017<!--/v-->. The clock pair with the second EOM tone rises to <!--v:clock_R008-->0.12<!--/v--> there at its settings for R = 0.5, and to <!--v:clock_R008_searched-->0.038<!--/v--> with every setting optimized ([chapter 16](../16_light_powers/README.md#the-returned-light)).

The [appendix](APPENDIX.md) holds the settings, weaker fields and other lattices. The [validation](VALIDATION.md) compares the models.
