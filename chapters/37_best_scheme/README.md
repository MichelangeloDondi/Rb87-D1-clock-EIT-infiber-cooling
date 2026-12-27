# 37. The best scheme for each condition

<!-- begin nav -->
[← 36. Raman sideband cooling of the same cloud](../36_raman_cooling/README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [38. Light that changes during the cooling →](../38_changing_light/README.md)
<!-- end nav -->

This chapter compares EIT cooling and Raman pulses on equal terms. Both have free tones, the same moving clouds, the same impurity of the polarization and the same scatter of the field. Three initial temperatures, three extinction ratios and five scatters of the field give <!--v:conditions-->45<!--/v--> conditions.

The pulses on |1,−1⟩ have settings optimized for each condition. The pulses on |1,0⟩ and the clock pair of EIT cooling hardly feel the scatter, so that nine optimizations serve all their conditions ([appendix](APPENDIX.md#a-the-conditions)). The stretched pair is computed up to a scatter of 20 mG.

One atom in each site ends lowest with Raman pulses under every condition, from <!--v:pulses_low-->0.00043<!--/v--> to <!--v:pulses_high-->0.0038<!--/v-->. EIT cooling ends between <!--v:eit_low-->0.0039<!--/v--> and <!--v:eit_high-->0.031<!--/v-->. In a cloud of 10⁴ atoms collisions decide. With light optimized for this cloud the two methods end at <!--v:shared_end-->0.0052<!--/v--> and <!--v:shared_stretched-->0.011<!--/v-->.

## From one atom to the laboratory

![The mean occupation of both methods for one atom in a site, in laboratories with errors, in a cloud of ten thousand atoms and in published experiments](images/fig1_answers.png)

*__Fig. 37.1. The two methods__ from 200/30 µK. The first four rows hold one atom in each site and exact light, the medians of laboratories with errors with 68 percent of them, and clouds of 10⁴ and of 10⁵ atoms with light optimized for them. The last two hold the model with the light of two published experiments, read as they are read, and the values measured in one group [1–5].*

The lead of the pulses is a factor of <!--v:alone_ratio-->10<!--/v--> for one atom in exact light. In laboratories with errors of every kind and light of 18 to 35 dB it falls to <!--v:errors_ratio-->3.8<!--/v-->, in a cloud of 10⁴ atoms to <!--v:shared_ratio-->2.2<!--/v--> and in one of 10⁵ to <!--v:many_ratio-->1.2<!--/v--> (Fig. 37.1). The two methods then differ by less than the unknown properties of the apparatus move each of them ([chapter 24](../24_tolerances/README.md)).

Experiments do not separate the methods yet. One group measured 0.25 with Raman pulses in a hollow-core fiber [1]. In free-space lattices it reached 0.22 and 0.06(4) with Raman pulses [2, 3], and 0.07(4) and 0.17(4) with EIT cooling [4, 5]. All these values lie far above the limit of one atom.

The model gives values of the same size for the light of two of these experiments, when it is read as they are. With the pulses of ref. [1] the areas of the sidebands read <!--v:tried_fiber_low-->0.18<!--/v--> to <!--v:tried_fiber_high-->0.46<!--/v-->, depending on the detuning ([chapter 36](../36_raman_cooling/README.md#tests-of-the-model)). With the light of ref. [5] the atoms above the ground level give <!--v:tried_six-->0.23<!--/v--> ± <!--v:tried_six_sem-->0.03<!--/v--> after the same 2 ms ([validation](VALIDATION.md#e-published-eit-cooling)). For ref. [4] the model stays above the measured value. It ends at <!--v:try_plane-->0.48 ± 0.04<!--/v--> over all sites and at <!--v:try_plane_cold-->0.26<!--/v--> for their colder half, against the 0.07(4) of the colder part of the cloud.

Both experiments cool a part of their atoms worse than the others. The long pulses of ref. [1] miss the atoms away from the axis. The light of ref. [5] changes from site to site, since every tone returns at its own frequency. A tenth of the sites end below <!--v:try_six_low-->0.064<!--/v--> and a tenth above <!--v:try_six_high-->0.60<!--/v-->. The schemes of this chapter avoid both, with short pulses and with tones that run one way.

## The methods in a field that scatters

![The mean occupation of the Raman pulses, of degenerate Raman pulses and of EIT cooling against the scatter of the field, in pure light and at two extinction ratios](images/fig2_methods.png)

*__Fig. 37.2. The methods in a field that scatters__ from run to run, in (a) pure light and at an extinction ratio of (b) 20 dB and (c) 10 dB. Every point has its light optimized for its condition, from 200/30 µK. The shading spans the three initial temperatures. The EIT schemes have free tones, and the open diamonds are the stretched pair with one laser and an EOM. A line without further markers belongs to a scheme that the scatter leaves as it is.*

The pulses on |1,−1⟩ are the best scheme in pure light and in a field that repeats within 20 mG (Fig. 37.2a). At 20 dB the pulses on |1,0⟩ reach the same values within a factor of 1.5. In light of 10 dB or in a field that scatters by 50 mG they are the best scheme, since neither disturbs them. Under every condition they end between <!--v:zero_low-->0.0019<!--/v--> and <!--v:zero_high-->0.0038<!--/v-->. The initial temperature changes every scheme much less than the purity of the light and the scatter of the field.

Among the EIT schemes the stretched pair is the lowest in a field that repeats within 10 mG, at every extinction ratio. In impure light it ends lower with one laser and an EOM than with free tones, at <!--v:own_pair_20-->0.0069<!--/v--> for 20 dB and <!--v:own_pair_10-->0.0089<!--/v--> for 10 dB. The four free tones lack the weak line of the EOM that empties |1,0⟩ at 50 G ([chapter 17](../17_stretched_pair/README.md)). As a fifth tone it brings them level, to <!--v:lined_20-->0.0073<!--/v--> and <!--v:lined_10-->0.0093<!--/v--> ([chapter 14](../14_polarization/README.md#every-configuration-optimized-alike)). With a scatter of 30 mG the clock pair is the better one. For 50 mG and more this chapter computes the clock pair alone.

Degenerate Raman pulses end between the two methods in pure light, at <!--v:n_degenerate_pure-->0.0086<!--/v-->. A scatter of 50 mG raises this value to <!--v:n_degenerate_mG50-->0.011<!--/v-->, and light of 10 dB to <!--v:n_degenerate_10-->0.057<!--/v-->, above every other scheme. They need the pulses and the pumping light of the first method and a field tilted by 5°, and they save the 6.8 GHz between the two Raman beams alone.

## Every scheme

![The mean occupation of every scheme of both isotopes under three conditions, and what each adds to the laboratory](images/fig3_schemes.png)

*__Fig. 37.3. The schemes__ from 200/30 µK. (a) ⟨n⟩ in pure light and a steady field, at 20 dB and with a field that scatters by 20 mG from run to run. (b) What each scheme adds to the laser at 780 nm with its modulators, and the field that it tolerates.*

With one atom in a site ⁸⁵Rb ends hotter than ⁸⁷Rb with both methods. Its pulses on |2,−2⟩ → |3,−2⟩ reach <!--v:n_heavy_pure-->0.0034<!--/v-->. On the D1 line two probes give EIT cooling a second channel, and the cloud ends at <!--v:n_probes_pure-->0.0074<!--/v--> ([chapter 34](../34_cooling_channels/README.md)). A tone that shifts the two sublevels brings the clock pair of this line to <!--v:n_toned-->0.0049<!--/v--> ([chapter 34](../34_cooling_channels/README.md#a-tone-that-shifts-the-two-sublevels)). Circular lattice light brings the stretched pair to <!--v:n_circled-->0.0034<!--/v--> with one laser and to <!--v:n_circled_free-->0.0026<!--/v--> with free tones, the lowest value of EIT cooling ([chapter 39](../39_circular_lattice/README.md#the-stretched-pair-in-circular-light)). The stretched pair of this line has <!--v:n_d1stretched_20-->0.0091<!--/v--> at 20 dB and <!--v:n_d1stretched_10-->0.015<!--/v--> at 10 dB. With the light of the EOM in place of free tones the stretched pair of the D2 line reaches <!--v:own_pair_pure-->0.0073<!--/v--> in pure light and <!--v:own_pair_10-->0.0089<!--/v--> at 10 dB ([chapter 14](../14_polarization/README.md#every-configuration-optimized-alike)).

The pulses take light far from the D2 line, here from a second laser 500 GHz away, and a generator that times and shapes every one of them (Fig. 37.3b). The thermometry of [chapter 35](../35_repeated_pulses/README.md) takes both as well. EIT cooling takes one laser and constant light. The two methods combine. After 10 ms of EIT cooling in the light of the design to build now ten cycles of pulses, 0.2 ms, lower ⟨n⟩ from <!--v:after0_eom_10-->0.025<!--/v--> to <!--v:after02_eom_10-->0.0020<!--/v--> ([Appendix B](APPENDIX.md#b-pulses-after-eit-cooling)).

## The speed

![The mean occupation against the time for four schemes from three initial temperatures](images/fig4_time.png)

*__Fig. 37.4. ⟨n⟩ against the cooling time__ in pure light and a steady field, from (a) 100/15 µK, (b) 200/30 µK and (c) 400/60 µK.*

The initial temperature sets a delay and hardly changes the value at the end. From 400/60 µK the pulses on |1,−1⟩ fall below 0.1 after <!--v:ms_end_hotter-->1.9<!--/v--> ms, against <!--v:ms_end_default-->1.3<!--/v--> ms from 200/30 µK. One cycle of a pulse and of the pumping light takes 20 µs. Within 12 µm of the axis it removes one quantum with a probability of 0.25 to 0.95. The 480 cycles in 10 ms are several times more than a hot atom needs.

A hot cloud delays both methods alike. From 400/60 µK the stretched pair falls below 0.1 after <!--v:ms_stretched_hotter-->2.0<!--/v--> ms, and the clock pair after <!--v:ms_clock_hotter-->2.3<!--/v--> ms, close to the <!--v:ms_zero_hotter-->2.5<!--/v--> ms of the pulses on |1,0⟩ (Fig. 37.4c). The pulses on |1,−1⟩ stand at <!--v:at1_end_hotter-->0.56<!--/v--> after 1 ms and at <!--v:at2_end_hotter-->0.074<!--/v--> after 2 ms, against <!--v:at1_stretched_hotter-->0.58<!--/v--> and <!--v:at2_stretched_hotter-->0.098<!--/v--> of the stretched pair. No light was optimized for these early times. At the end the pulses are ahead from every initial temperature.

Longer cooling gains little. In the light of one laser the clock pair ends at <!--v:long_clock_pure-->0.015<!--/v--> between 17 and 20 ms, against <!--v:held_clock_pure-->0.016<!--/v--> between 7 and 10 ms, and at <!--v:long_clock_10-->0.060<!--/v--> against <!--v:held_clock_10-->0.062<!--/v--> in light of 10 dB. The stretched pair ends at <!--v:long_stretched_pure-->0.0071<!--/v--> and <!--v:long_stretched_10-->0.0077<!--/v-->, against <!--v:held_stretched_pure-->0.0073<!--/v--> and <!--v:held_stretched_10-->0.0089<!--/v-->. The atoms lost by the clock pair in pure light rise from <!--v:lost_10ms-->2.2<!--/v--> to <!--v:lost_20ms-->3.1<!--/v--> percent. Settings optimized for 20 ms lower the estimate of the clock pair by another <!--v:long_gain-->3<!--/v--> percent.

A hot cloud loses atoms. Of the thermal atoms in the core 28 percent start on bound orbits inside it at 400/60 µK, against 52 percent at 200/30 µK. Of these the cooling loses 5 percent and 1 percent. The clouds of this chapter hold the atoms that stay. Atoms above the depth of a site, which their angular momentum can keep in the core for some milliseconds, are not in them.

## Errors of every kind

![The mean occupation of the schemes in laboratories with errors of every kind at once](images/fig5_errors.png)

*__Fig. 37.5. Laboratories with errors.__ Each point is a laboratory whose light, field, lattice and start are drawn at random ([Appendix D](APPENDIX.md#d-the-laboratories)). The settings are those optimized for 20 dB and stay the same. The bars hold 68 percent of the laboratories, with the median as a line. The black marks give ⟨n⟩ without errors. The values are those of the estimates.*

The first set of laboratories has errors of 5 percent in every power and of 10 mG in the field, light of 18 to 35 dB and the noise of the lattice and of the Raman beams. Its medians are <!--v:all_end_1-->0.0021<!--/v--> for the pulses on |1,−1⟩ and <!--v:all_zero_1-->0.0036<!--/v--> for those on |1,0⟩ (Fig. 37.5a). On the D2 line the stretched pair has <!--v:all_stretched_1-->0.0081<!--/v--> and the clock pair <!--v:all_clock_1-->0.016<!--/v-->. On the D1 line the clock pair with the shifting tone has <!--v:all_toned_1-->0.0069<!--/v--> and the stretched pair in circular lattice light <!--v:all_circled_1-->0.0047<!--/v-->, the lowest ones of EIT cooling.

With errors twice as large those of the pulses are <!--v:all_end_2-->0.0026<!--/v--> and <!--v:all_zero_2-->0.0040<!--/v-->, those of the two pairs of the D2 line <!--v:all_stretched_2-->0.012<!--/v--> and <!--v:all_clock_2-->0.027<!--/v-->. The two lights of the D1 line have <!--v:all_toned_2-->0.016<!--/v--> and <!--v:all_circled_2-->0.011<!--/v-->. The tail of EIT cooling grows most. The pulses on |1,−1⟩ stay below <!--v:all_end_2_high-->0.0067<!--/v--> in 84 percent of them, and the clock pair of the D2 line below <!--v:all_clock_2_high-->0.12<!--/v-->. The tail is longest in circular lattice light, with <!--v:all_circled_2_high-->0.28<!--/v--> (Fig. 37.5b). The spectrum of a pulse is about 100 kHz wide. The dark state tolerates an error of a few kilohertz in the two-photon detuning ([chapter 32](../32_free_tones/README.md#the-power-of-each-tone)), which the light shifts of the control and of the repumper exceed.

## The noise of the lattice

The clouds of both methods hold no noise of the lattice. A fluctuation of its depth near twice the axial frequency, 600 kHz, heats the atoms ([appendix of chapter 15](../15_raman_thermometry/APPENDIX.md#a-lattice-noise-and-parametric-heating)). With a noise of −115 dB/Hz ⟨n⟩ of the four schemes rises by at most <!--v:depth_few-->0.00032<!--/v-->. At −105 dB/Hz the pulses on |1,−1⟩ rise by <!--v:depth_end-->0.0011<!--/v--> and the clock pair by <!--v:depth_clock-->0.0033<!--/v-->.

The relative phase of the two lattice beams shakes the atoms along the fiber. Its noise near the axial frequency, 300 kHz, is the more critical one ([Appendix C](APPENDIX.md#c-the-noise-of-the-lattice)). At −130 dBc/Hz ⟨n⟩ rises by at most <!--v:phase_few-->0.00041<!--/v-->. At −120 dBc/Hz the pulses rise by <!--v:phase_end-->0.0011<!--/v--> and the clock pair by <!--v:phase_clock-->0.0041<!--/v-->. The order of the schemes stays the same.

## Several atoms in a site

![The mean occupation of the four schemes against the number of partners of an atom in its site](images/fig6_shared.png)

*__Fig. 37.6. Several atoms in a site.__ ⟨n⟩ against the mean number of other atoms in the site of an atom, its partners, from 200/30 µK in pure light. The thick lines have the light optimized for each number of partners, and the thin lines keep the light of one atom. All follow Eq. (37.1). The upper axis gives the atoms of a cloud with the length of the molasses, and the dotted lines mark 10⁴ and 10⁵ of them.*

The cooling itself does not degrade with several atoms in a site. Collisions add heat to it. The light cools the motion along the fiber alone, and the motion across the core stays at 200 µK, which is <!--v:radial_quanta-->14<!--/v--> axial quanta. A collision turns a part of this energy into axial quanta ([chapter 23](../23_density/README.md)).

An atom of these clouds collides with one partner <!--v:collisions_s-->7.1<!--/v--> times per second. Of these collisions <!--v:collision_cold-->45<!--/v--> percent leave it in n = 0, and <!--v:collision_hard-->14<!--/v--> percent give it five quanta or more. The mean is <!--v:collision_mean-->2<!--/v--> quanta, and the hard collisions hold <!--v:hard_quanta-->60<!--/v--> percent of them. The light takes the quanta away one at a time. From an atom in n = 5 the pulses remove <!--v:fifth_end-->9<!--/v--> in a millisecond and EIT cooling <!--v:fifth_stretched-->7<!--/v-->.

The mean occupation of an atom with N partners in its site follows

```math
\langle n\rangle = n_1 + b N^{c}, \qquad (37.1)
```

with n₁ the value of one atom. With the light of one atom every partner adds the same heat and c = 1. Here b is <!--v:per_partner_end-->0.0065<!--/v--> for the pulses, <!--v:per_partner_stretched-->0.0061<!--/v--> for the stretched pair and <!--v:per_partner_clock-->0.0085<!--/v--> for the clock pair ([validation](VALIDATION.md#c-the-collisions)). Light optimized for N partners cools faster and ends higher without them, so that ⟨n⟩ follows the lower envelope of such lines and c is below 1.

With one partner <!--v:cold_one-->99.8<!--/v--> percent of the atoms are still in n = 0.

An atom in a cloud of 10⁴ atoms with the length of the molasses has <!--v:partners-->1.4<!--/v--> partners on average ([chapter 23](../23_density/README.md#the-number-of-atoms-in-a-site)). The settings of one atom are too slow for this cloud. A search that holds the collisions brings the pulses from <!--v:kept_end-->0.0093<!--/v--> to <!--v:shared_end-->0.0052<!--/v--> and the stretched pair from <!--v:kept_stretched-->0.014<!--/v--> to <!--v:shared_stretched-->0.011<!--/v--> (thick lines in Fig. 37.6). The pumping light of the pulses is then <!--v:pump_more-->5<!--/v--> times stronger, and the probe of the stretched pair <!--v:probe_more-->3.5<!--/v--> times.

In a cloud of 10⁵ atoms an atom has 14 partners. With the light optimized for them the pulses on |1,−1⟩ and |1,0⟩ end at <!--v:many_end-->0.026<!--/v--> and <!--v:many_zero-->0.035<!--/v-->, and the stretched pair and the clock pair at <!--v:many_stretched-->0.032<!--/v--> and <!--v:many_clock-->0.054<!--/v-->. With such light each further partner adds <!--v:each_end-->0.0017<!--/v--> to ⟨n⟩ with the pulses on |1,−1⟩ and <!--v:each_stretched-->0.0017<!--/v--> with the stretched pair, since both cool equally fast. The clock pair cools more slowly, and each partner adds <!--v:each_clock-->0.0029<!--/v-->. Of the atoms at the start <!--v:yield_end-->88<!--/v--> percent end trapped in the axial ground level with these pulses and <!--v:yield_stretched-->86<!--/v--> percent with the stretched pair.

The same vapor gives 2.6 times more ⁸⁵Rb, whose atoms heat each other less ([chapter 33](../33_aom_light/README.md#both-isotopes-from-the-same-vapor)). In place of 10⁴ and of 10⁵ atoms of ⁸⁷Rb it gives clouds in which the pulses on ⁸⁵Rb end at <!--v:vapor_small-->0.0062<!--/v--> and <!--v:vapor_large-->0.019<!--/v-->, with light optimized for each. In the denser cloud ⁸⁵Rb is thus the colder isotope for the pulses as well.

Light can also excite two atoms of a site together, after which they can leave it ([chapter 23](../23_density/VALIDATION.md#what-the-model-leaves-out)). These clouds leave this loss out. In the lattice of ref. [5] EIT cooling kept the sites with several atoms for 10 ms.

The [appendix](APPENDIX.md) gives the conditions, the pulses after EIT cooling and the model of the noise. The [validation](VALIDATION.md) holds a second program for the pulses and the published experiments.

## References

1. W. S. Leong, M. Xin, Z. Chen, S. Chai, Y. Wang, and S.-Y. Lan, Nat. Commun. **11**, 5295 (2020).
2. M. Xin, W. S. Leong, Z. Chen, Y. Wang, and S.-Y. Lan, Phys. Rev. Lett. **127**, 183602 (2021).
3. W. S. Leong, M. Xin, Z. Chen, Y. Wang, and S.-Y. Lan, Phys. Rev. Lett. **131**, 193601 (2023).
4. C. Huang, S. Chai, and S.-Y. Lan, Phys. Rev. A **103**, 013305 (2021).
5. M. Xin, W. S. Leong, Z. Chen, Y. Wang, and S.-Y. Lan, Nat. Phys. **21**, 63 (2025).
