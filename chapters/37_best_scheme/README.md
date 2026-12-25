# 37. The best scheme for each condition

<!-- begin nav -->
[← 36. Raman sideband cooling of the same cloud](../36_raman_cooling/README.md) · [All chapters](../../README.md#chapters) · [Index](../../docs/INDEX.md) · [38. Light that changes during the cooling →](../38_changing_light/README.md)
<!-- end nav -->

This chapter compares EIT cooling and Raman pulses on equal terms. Both have free tones, the same moving clouds, the same impurity of the polarization and the same scatter of the field. The settings of four schemes are searched for each of <!--v:conditions-->45<!--/v--> conditions, which join three initial temperatures, three extinction ratios and five scatters of the field.

One atom in each site ends lowest with Raman pulses under every condition, from <!--v:pulses_low-->0.00044<!--/v--> to <!--v:pulses_high-->0.0039<!--/v-->. EIT cooling ends between <!--v:eit_low-->0.0039<!--/v--> and <!--v:eit_high-->0.031<!--/v-->. In a cloud of 10⁴ atoms collisions decide. With light searched for this cloud the two methods end at <!--v:shared_end-->0.0046<!--/v--> and <!--v:shared_stretched-->0.011<!--/v-->.

## From one atom to the laboratory

![The mean occupation of both methods for one atom in a site, in laboratories with errors, in a cloud of ten thousand atoms and in published experiments](images/fig1_answers.png)

*__Fig. 37.1. The two methods__ from 200/30 µK. The first three rows hold one atom in each site and exact light, the medians of laboratories with errors with 68 percent of them, and the partners of a cloud of 10⁴ atoms. The last two hold the model with the light of two published experiments, read as they are read, and the values measured in one group [1–5].*

The lead of the pulses is a factor of <!--v:alone_ratio-->11<!--/v--> for one atom in exact light. With errors of 5 percent in every power and of 10 mG in the field it falls to <!--v:errors_ratio-->3.8<!--/v-->, and with 1.4 partners in the site to <!--v:shared_ratio-->2.4<!--/v--> (Fig. 37.1). The two methods then differ by less than the unknown properties of the apparatus move each of them ([chapter 24](../24_tolerances/README.md)).

Experiments do not separate the methods yet. One group measured 0.25 with Raman pulses in a hollow-core fiber [1]. In free-space lattices it reached 0.22 and 0.06(4) with Raman pulses [2, 3], and 0.07(4) and 0.17(4) with EIT cooling [4, 5]. All these values lie far above the limit of one atom.

The model gives values of the same size for the light of two of these experiments, when it is read as they are. With the pulses of ref. [1] the areas of the sidebands read <!--v:tried_fiber_low-->0.12<!--/v--> to <!--v:tried_fiber_high-->0.39<!--/v-->, depending on the detuning ([chapter 36](../36_raman_cooling/README.md#tests-of-the-model)). With the light of ref. [5] the atoms above the ground level give <!--v:tried_six-->0.23<!--/v--> ± <!--v:tried_six_sem-->0.03<!--/v--> after the same 2 ms ([validation](VALIDATION.md#e-published-eit-cooling)). For ref. [4] the model stays above the measured value. It ends at <!--v:try_plane-->0.48 ± 0.04<!--/v--> over all sites and at <!--v:try_plane_cold-->0.26<!--/v--> for their colder half, against the 0.07(4) of the colder part of the cloud.

Both experiments cool a part of their atoms worse than the others. The long pulses of ref. [1] miss the atoms away from the axis. The light of ref. [5] changes from site to site, since every tone returns at its own frequency. A tenth of the sites end below <!--v:try_six_low-->0.064<!--/v--> and a tenth above <!--v:try_six_high-->0.60<!--/v-->. The schemes of this chapter avoid both, with short pulses and with tones that run one way.

## The lowest ⟨n⟩ under each condition

![The lowest mean occupation of Raman pulses and of EIT cooling for every initial temperature, extinction ratio and scatter of the field](images/fig2_regions.png)

*__Fig. 37.2. The best scheme__ among (a to c) the Raman pulses and (d to f) the EIT schemes of the D2 line, from three initial temperatures. Each field gives the lowest ⟨n⟩ from 7 to 10 ms, in units of 10⁻³, and the scheme that reaches it. Two symbols stand where the second scheme lies within a factor of 1.5 or within twice the error. Every scheme has settings of its own under every condition.*

The pulses on |1,−1⟩ are the best scheme in pure light and in a field that repeats within 20 mG (Fig. 37.2a to c). At 20 dB the pulses on |1,0⟩ reach the same values within a factor of 1.5. In light of 10 dB or in a field that scatters by 50 mG they are the best scheme, since neither disturbs them. Under every condition they end between <!--v:zero_low-->0.0019<!--/v--> and <!--v:zero_high-->0.0039<!--/v-->. The initial temperature moves this border little.

Among the EIT schemes the stretched pair is the lowest in a field that repeats within 10 mG, at every extinction ratio (Fig. 37.2d to f). In light of 10 dB it takes a field close to 50 G. With a scatter of 20 mG the clock pair is the better one at 20 dB, and in pure light and at 10 dB the two end within 30 percent of each other. With 50 mG or more the clock pair is the only choice.

## Every scheme

![The mean occupation of every scheme of both isotopes under three conditions, and what each adds to the laboratory](images/fig3_schemes.png)

*__Fig. 37.3. The schemes__ from 200/30 µK. (a) ⟨n⟩ in pure light and a steady field, at 20 dB and with a field that scatters by 20 mG from run to run. (b) What each scheme adds to the laser at 780 nm with its modulators, and the field that it bears.*

With both methods ⁸⁵Rb ends hotter than ⁸⁷Rb. Its pulses on |2,−2⟩ → |3,−2⟩ reach <!--v:n_heavy_pure-->0.0036<!--/v-->. Degenerate Raman cooling ends at <!--v:n_degenerate_pure-->0.0081<!--/v--> and does not reach the pulses between the two hyperfine levels. On the D1 line two probes give EIT cooling a second channel, and the cloud ends at <!--v:n_probes_pure-->0.0074<!--/v--> ([chapter 34](../34_cooling_channels/README.md)). The stretched pair of this line has <!--v:n_d1stretched_20-->0.010<!--/v--> at 20 dB and <!--v:n_d1stretched_10-->0.022<!--/v--> at 10 dB. With the light of the EOM in place of free tones the stretched pair of the D2 line reaches <!--v:own_pair_pure-->0.0090<!--/v--> in pure light and <!--v:own_pair_10-->0.0096<!--/v--> at 10 dB ([chapter 17](../17_stretched_pair/README.md)).

The Raman pulses take a second laser, 500 GHz from the D2 line, and a generator that times every pulse (Fig. 37.3b). The thermometry of [chapter 35](../35_repeated_pulses/README.md) takes both as well. EIT cooling takes one laser and constant light. The two methods combine. After 10 ms of EIT cooling in the light of the design to build now ten cycles of pulses, 0.2 ms, lower ⟨n⟩ from <!--v:after0_eom_10-->0.025<!--/v--> to <!--v:after02_eom_10-->0.0020<!--/v--> ([Appendix B](APPENDIX.md#b-pulses-after-eit-cooling)).

## The speed

![The mean occupation against the time for four schemes from three initial temperatures](images/fig4_time.png)

*__Fig. 37.4. ⟨n⟩ against the cooling time__ in pure light and a steady field, from (a) 100/15 µK, (b) 200/30 µK and (c) 400/60 µK.*

The initial temperature sets a delay and hardly changes the value at the end. From 400/60 µK the pulses on |1,−1⟩ fall below 0.1 after <!--v:ms_end_hotter-->1.9<!--/v--> ms, against <!--v:ms_end_default-->1.4<!--/v--> ms from 200/30 µK. One cycle of a pulse and of the pumping light takes 20 µs. Within 12 µm of the axis it removes one quantum with a probability of 0.25 to 0.95. The 480 cycles in 10 ms are several times more than a hot atom needs.

A hot cloud favors EIT cooling at first. From 400/60 µK the stretched pair falls below 0.1 after <!--v:ms_stretched_hotter-->2.0<!--/v--> ms, and the clock pair after <!--v:ms_clock_hotter-->2.3<!--/v--> ms, close to the <!--v:ms_zero_hotter-->2.5<!--/v--> ms of the pulses on |1,0⟩ (Fig. 37.4c). The pulses on |1,−1⟩ overtake the stretched pair before 3 ms. At the end the pulses are ahead from every initial temperature.

A hot cloud costs atoms. Of the thermal atoms in the core 28 percent start on bound orbits inside it at 400/60 µK, against 52 percent at 200/30 µK. Of these the cooling loses 5 percent and 1 percent. The clouds of this chapter hold the atoms that stay. Atoms above the depth of a site, which their angular momentum can keep in the core for some milliseconds, are not in them.

## Errors of every kind

![The mean occupation of the four schemes in laboratories with errors of every kind at once](images/fig5_errors.png)

*__Fig. 37.5. Laboratories with errors.__ Each point is a laboratory whose light, field, lattice and start are drawn at random ([Appendix D](APPENDIX.md#d-the-laboratories)). The settings are those searched for 20 dB and stay the same. The bars hold 68 percent of the laboratories, with the median as a line. The black marks give ⟨n⟩ without errors. The values are those of the estimates.*

A laboratory has all its errors at once. With errors of 5 percent in every power and of 10 mG in the field the medians are <!--v:all_end_1-->0.0021<!--/v--> for the pulses on |1,−1⟩ and <!--v:all_zero_1-->0.0036<!--/v--> for those on |1,0⟩ (Fig. 37.5a). The stretched pair has <!--v:all_stretched_1-->0.0081<!--/v--> and the clock pair <!--v:all_clock_1-->0.016<!--/v-->.

EIT cooling is the more delicate method here. With errors twice as large the pulses on |1,−1⟩ stay below <!--v:all_end_2_high-->0.0067<!--/v--> in 84 percent of the laboratories, and the clock pair below <!--v:all_clock_2_high-->0.12<!--/v--> (Fig. 37.5b). The spectrum of a pulse is about 100 kHz wide. The dark state bears an error of a few kilohertz in the two-photon detuning ([chapter 32](../32_free_tones/README.md#the-power-of-each-tone)), which the light shifts of the control and of the repumper exceed.

## The noise of the lattice

The clouds of both methods hold no noise of the lattice. A fluctuation of its depth near twice the axial frequency, 600 kHz, heats the atoms ([appendix of chapter 15](../15_raman_thermometry/APPENDIX.md#a-lattice-noise-and-parametric-heating)). With a noise of −115 dB/Hz ⟨n⟩ of the four schemes rises by at most <!--v:depth_few-->0.00032<!--/v-->. At −105 dB/Hz the pulses on |1,−1⟩ rise by <!--v:depth_end-->0.0011<!--/v--> and the clock pair by <!--v:depth_clock-->0.0033<!--/v-->.

The relative phase of the two lattice beams shakes the atoms along the fiber. Its noise near the axial frequency, 300 kHz, is the more critical one ([Appendix C](APPENDIX.md#c-the-noise-of-the-lattice)). At −130 dBc/Hz ⟨n⟩ rises by at most <!--v:phase_few-->0.00041<!--/v-->. At −120 dBc/Hz the pulses rise by <!--v:phase_end-->0.0011<!--/v--> and the clock pair by <!--v:phase_clock-->0.0041<!--/v-->. The order of the schemes stays the same.

## Several atoms in a site

The cooling itself does not degrade with several atoms in a site. Collisions add heat to it. The light cools the motion along the fiber alone, and the motion across the core stays at 200 µK, which is <!--v:radial_quanta-->14<!--/v--> axial quanta. A collision turns a part of this energy into axial quanta ([chapter 23](../23_density/README.md)).

![The mean occupation of the four schemes against the number of partners of an atom in its site](images/fig6_shared.png)

*__Fig. 37.6. Several atoms in a site.__ ⟨n⟩ against the number of partners that an atom has in its site, from 200/30 µK in pure light. The filled symbols keep the settings of one atom, with straight lines through them. The open symbols have settings searched for their number of partners. The upper axis gives the atoms of a cloud with the length of the molasses, and the dotted line marks 10⁴ of them.*

An atom of these clouds collides with one partner <!--v:collisions_s-->7.1<!--/v--> times per second. Of these collisions <!--v:collision_cold-->45<!--/v--> percent leave it in n = 0, and <!--v:collision_hard-->14<!--/v--> percent give it five quanta or more. The mean is <!--v:collision_mean-->2<!--/v--> quanta, and the hard collisions hold <!--v:hard_quanta-->60<!--/v--> percent of them. The light takes the quanta away one at a time. From an atom in n = 5 the pulses remove <!--v:fifth_end-->9<!--/v--> in a millisecond and EIT cooling <!--v:fifth_stretched-->7<!--/v-->.

A collision therefore costs <!--v:cost_end-->0.8<!--/v--> quanta times milliseconds with the pulses and <!--v:cost_stretched-->0.9<!--/v--> with the stretched pair. With one collision in <!--v:between_ms-->140<!--/v--> ms this gives <!--v:sum_end-->0.0059<!--/v--> and <!--v:sum_stretched-->0.0066<!--/v--> per partner. The clouds rise by <!--v:per_partner_end-->0.0061<!--/v--> and <!--v:per_partner_stretched-->0.0059<!--/v-->, and the clock pair by <!--v:per_partner_clock-->0.0084<!--/v--> ([validation](VALIDATION.md#c-the-collisions)).

The rise looks large beside the 0.0005 of one atom. With one partner <!--v:cold_one-->99.8<!--/v--> percent of the atoms are still in n = 0.

An atom in a cloud of 10⁴ atoms with the length of the molasses has <!--v:partners-->1.4<!--/v--> partners on average. The settings of one atom are too slow for this cloud. A search that holds the collisions brings the pulses from <!--v:kept_end-->0.0087<!--/v--> to <!--v:shared_end-->0.0046<!--/v--> and the stretched pair from <!--v:kept_stretched-->0.013<!--/v--> to <!--v:shared_stretched-->0.011<!--/v--> (open symbols in Fig. 37.6). The pumping light of the pulses is then <!--v:pump_more-->5<!--/v--> times stronger, and the probe of the stretched pair <!--v:probe_more-->2.8<!--/v--> times. One atom in a site would end higher in this light, at <!--v:there_end-->0.0014<!--/v--> and <!--v:there_stretched-->0.0048<!--/v--> in the estimates.

The lower limit of the pulses thus needs few atoms in each site, from a smaller or a longer cloud.

Light can also excite two atoms of a site together, after which they can leave it ([chapter 23](../23_density/VALIDATION.md#what-the-model-leaves-out)). These clouds leave this loss out. In the lattice of ref. [5] EIT cooling kept the sites with several atoms for 10 ms.

The [appendix](APPENDIX.md) gives the conditions, the pulses after EIT cooling and the model of the noise. The [validation](VALIDATION.md) holds a second program for the pulses and the published experiments.

## References

1. W. S. Leong, M. Xin, Z. Chen, S. Chai, Y. Wang, and S.-Y. Lan, Nat. Commun. **11**, 5295 (2020).
2. M. Xin, W. S. Leong, Z. Chen, Y. Wang, and S.-Y. Lan, Phys. Rev. Lett. **127**, 183602 (2021).
3. W. S. Leong, M. Xin, Z. Chen, Y. Wang, and S.-Y. Lan, Phys. Rev. Lett. **131**, 193601 (2023).
4. C. Huang, S. Chai, and S.-Y. Lan, Phys. Rev. A **103**, 013305 (2021).
5. M. Xin, W. S. Leong, Z. Chen, Y. Wang, and S.-Y. Lan, Nat. Phys. **21**, 63 (2025).
