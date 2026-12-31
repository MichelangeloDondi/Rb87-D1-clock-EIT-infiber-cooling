# 29. Magnetic noise and lattice polarization

<!-- begin nav -->
[← 28. Wavelength and power of the lattice](../28_lattice_map/README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [30. Raman thermometry in impure light →](../30_thermometry_claims/README.md)
<!-- end nav -->

On the D2 line the stretched pair reaches about half the ⟨n⟩ of the clock pair, with the light of each optimized alike ([chapter 14](../14_polarization/README.md#optimized-light-at-each-purity)). Its two ground sublevels move against each other in the field by <!--v:slope_d2_stretched-->1.38<!--/v--> MHz/G. Those of the clock pair keep their distance to first order. This chapter gives the stability and the accuracy that the field must have. The moving clouds cool in fields with a constant error, a scatter from run to run, an oscillation at 50 Hz and fluctuations. A circular part of the lattice light acts as a field as well. The first section gives the transitions of the two pairs.

## The transitions of the two pairs

![The rates at which the light takes each ground sublevel to each other one, for the clock pair and for the stretched pair](images/fig1_rates.png)

*__Fig. 29.1. The scattering between the ground sublevels__ of an atom on the axis, summed over all the tones at the settings of the clouds and without the dark state. White cells lie below 10 s⁻¹. The green frames mark the sublevel in which the atoms end. (a) The clock pair of the D2 design. (b) The stretched pair of the D2 line in a field along the fiber. (c) The same at its angle of the field. (d) The stretched pair of the D1 line.*

The probe of the stretched pair is σ⁺ about the fiber and takes |1,+1⟩ to m′ = +2. Of the levels that F = 1 reaches, only F′ = 2 has such a sublevel. In a field along the fiber |1,+1⟩ therefore scatters into three sublevels alone (Fig. 29.1b). The probe of the clock pair starts from |1,−1⟩ and reaches F′ = 0, 1 and 2, whose paths lead to every other sublevel (Fig. 29.1a). These additional paths cause a part of the difference between the two pairs. For an atom at rest <!--v:paths_um-->6<!--/v--> µm from the axis ⟨n⟩ of the clock pair falls from <!--v:paths_with-->0.025<!--/v--> to <!--v:paths_without-->0.017<!--/v--> without the paths through F′ = 0 and 1. The stretched pair reaches <!--v:paths_pair-->0.0090<!--/v--> there.

The atoms that |2′,+2⟩ sends to |2,+2⟩ have to return. On the D2 line pure σ⁺ light takes them to |3′,+3⟩, which sends them back. The tensor light shift of the lattice mixes this sublevel with m′ = +1, and the light empties |2,+2⟩ at <!--v:out_22_along-->11,000<!--/v--> s⁻¹. The tilt of the field gives the control a π part, which raises this rate to <!--v:out_22-->28,000<!--/v--> s⁻¹ (Fig. 29.1c).

An independent program confirms these rates and the cooling of both pairs. It holds the spins and the orbit of the electron as product states, with the field as a vector and without any selection rule ([validation of chapter 13](../13_second_drive/VALIDATION.md#d-the-interference-of-the-paths)).

## Constant error and scatter of the field

![The mean occupation of the clouds against an error of the field and against its scatter from run to run](images/fig2_slow.png)

*__Fig. 29.2. Slow errors of the field,__ along the fiber or along the tilted field of the stretched pairs, with every tone held. (a) The same error in every run, positive where the field is too strong. (b) The mean over runs whose field scatters with a normal distribution, from the curves of (a). The clock pair of the D1 line, near zero field, is that of [chapter 11](../11_d2_line/README.md).*

An error of the field shifts the two-photon resonance of the stretched pair by 1.4 kHz for each milligauss. ⟨n⟩ of its D2 cloud rises to <!--v:slow_m10_d2_stretched-->0.021<!--/v--> where the field is 10 mG too weak and to <!--v:slow_m20_d2_stretched-->0.056<!--/v--> at 20 mG (Fig. 29.2a). A field that is too strong has less effect, <!--v:slow_p20_d2_stretched-->0.018<!--/v--> at 20 mG. A field set 5 mG too strong is therefore the safest choice. The stretched pair of the D1 line tolerates ±20 mG, and the clock pair of the D2 line does not change within ±30 mG.

A field that scatters from run to run by 10 mG rms gives a mean ⟨n⟩ of <!--v:scatter_10_d2_stretched-->0.017<!--/v--> on the D2 line and <!--v:scatter_10_d1_stretched-->0.013<!--/v--> on the D1 line (Fig. 29.2b). At 20 mG these values are <!--v:scatter_20_d2_stretched-->0.058<!--/v--> and <!--v:scatter_20_d1_stretched-->0.020<!--/v-->. The D2 cloud then has a higher ⟨n⟩ than that of the clock pair. Most of its mean comes from the runs in which the field is too weak.

## Field drift during the cooling

![The mean occupation of the clouds against the amplitude of a field at 50 Hz, against the frequency of an oscillation and against the spectral density of a flat noise](images/fig3_noise.png)

*__Fig. 29.3. Noise during the cooling.__ (a) The stretched pairs in a field that oscillates at 50 Hz. The phase is random, or the 10 ms of cooling lie between two zero crossings, with the field stronger or weaker between them. (b) The same pairs with an amplitude of 10 mG at other frequencies, at a random phase. (c) The clouds in a noise of a flat spectral density.*

The field of the power line oscillates at 50 Hz, so that it goes through half a period while the atoms cool. The last milliseconds determine ⟨n⟩. An amplitude of 10 mG leaves the D2 cloud at <!--v:mains_random_10_d2_stretched-->0.012<!--/v--> at a random phase, and 30 mG raise it to <!--v:mains_random_30_d2_stretched-->0.033<!--/v--> (Fig. 29.3a). A trigger on the power line selects the half period. When the field swings to the stronger side, 30 mG raise ⟨n⟩ to <!--v:mains_strong_30_d2_stretched-->0.015<!--/v--> alone. The other half period gives <!--v:mains_weak_30_d2_stretched-->0.052<!--/v-->. The D1 cloud stays at or below <!--v:mains_random_30_d1_stretched-->0.020<!--/v--> in all these cases.

The frequency has little effect. An amplitude of 10 mG leaves ⟨n⟩ of the D2 cloud between <!--v:freq_low_d2_stretched-->0.010<!--/v--> and <!--v:freq_high_d2_stretched-->0.013<!--/v--> from 50 Hz to 200 kHz, and that of the D1 cloud between <!--v:freq_low_d1_stretched-->0.011<!--/v--> and <!--v:freq_high_d1_stretched-->0.013<!--/v--> (Fig. 29.3b).

A flat noise dephases the two sublevels at a rate that grows with the square of its spectral density ([appendix](APPENDIX.md#b-the-noise-in-the-trajectories)), and ⟨n⟩ grows about in the same way (Fig. 29.3c). On the D2 line it is <!--v:white_20_d2_stretched-->0.012<!--/v--> at 20 µG/Hz^1/2, <!--v:white_50_d2_stretched-->0.023<!--/v--> at 50 and <!--v:white_100_d2_stretched-->0.066<!--/v--> at 100 µG/Hz^1/2. The clock pair of this line keeps its ⟨n⟩ at all of them. That of the D1 line, near zero field, rises to <!--v:white_100_d1-->0.027<!--/v-->.

## Circular component of the lattice light

![The mean occupation of the clouds against the circular part of the lattice light](images/fig4_lattice.png)

*__Fig. 29.4. The polarization of the lattice.__ ⟨n⟩ against the Stokes parameter S₃/S₀ of the lattice light, with every tone held. For the dotted lines the field of the coils cancels the vector light shift at the mean depth of the atoms.*

Circular light shifts the sublevels as a field along the fiber does. On the axis one percent of circular light equals <!--v:circular_mG-->1.7<!--/v--> mG. At S₃/S₀ = 0.1 ⟨n⟩ of the stretched pair on the D2 line is <!--v:circular_10_d2_stretched-->0.022<!--/v--> for one sense of rotation and <!--v:circular_m10_d2_stretched-->0.012<!--/v--> for the other. This circular part belongs to an extinction ratio of 26 dB of an elliptical lattice beam. This light has no effect on the clock pair.

The field of the coils can cancel the mean of this shift. The rest follows the depth of the sites, which differs across the core, and has no effect. With the field set again ⟨n⟩ is <!--v:circular_20_set_d2_stretched-->0.011<!--/v--> even at S₃/S₀ = 0.2. A calibration of the field on the atoms therefore removes this shift, as long as the polarization of the lattice stays the same.

## The direction of the field

![The mean occupation of an atom at rest against the size and the direction of the field for the stretched pair on both lines](images/fig5_direction.png)

*__Fig. 29.5. The size and the direction of the field.__ ⟨n⟩ after 10 ms of one atom at rest on the axis, with the tones set on the pair at each field and the other settings held. A negative field points against the light. The model refuses the cells without a number, where two tones come near a further two-photon resonance.*

The angle determines ⟨n⟩ on the D1 line (Fig. 29.5b). With the field along the fiber the cooling fails at every field, since no light empties |2,+2⟩. The tilt gives the control a π part, which does ([chapter 17](../17_stretched_pair/README.md)). Between 4° and 14° ⟨n⟩ of the atom lies between <!--v:d1_low-->0.031<!--/v--> and <!--v:d1_high-->0.054<!--/v--> at every field against the light, so that the size of the field has little effect at these settings.

On the D2 line the field has to point against the light (Fig. 29.5a). At −30 G the atom cools at every angle up to 10°, to between <!--v:d2_30_low-->0.024<!--/v--> and <!--v:d2_30_high-->0.030<!--/v-->. A stronger field needs the tilt and then cools an atom on the axis further, to <!--v:d2_45-->0.013<!--/v--> at −45 G and 10°. With the field along the light ⟨n⟩ stays above <!--v:d2_forward-->0.035<!--/v-->.

The moving cloud of the D2 line tolerates less than an atom at rest. With the other settings held its ⟨n⟩ is <!--v:cloud_own_d2_stretched-->0.011<!--/v--> at its own field and <!--v:cloud_m45_d2_stretched-->0.057<!--/v--> at −45 G and 10°. At −60 G and 20° it is <!--v:cloud_m60_d2_stretched-->0.048<!--/v-->, and at −20 G and 4° <!--v:cloud_m20_d2_stretched-->0.15<!--/v-->. These are the settings of the cloud at −29 G. With every setting optimized at each field ⟨n⟩ is <!--v:searched_20-->0.015<!--/v--> at −20 G and <!--v:searched_50-->0.0090<!--/v--> at −50 G ([chapter 17](../17_stretched_pair/README.md)).

The cloud of the D1 line follows the map. It has ⟨n⟩ = <!--v:cloud_own_d1_stretched-->0.011<!--/v--> at its own −47 G, <!--v:cloud_m20_d1_stretched-->0.013<!--/v--> at −20 G and <!--v:cloud_m10_d1_stretched-->0.017<!--/v--> at −10 G. In a weaker field the same relative error of the current gives fewer milligauss.

## Required stability of the field

The two pairs have different requirements on the field. The clock pair needs its field of 3.23 G within a gauss, which any pair of coils gives. The stretched pair of the D2 line needs <!--v:field_d2_stretched-->29<!--/v--> G that repeat within some ten milligauss. From run to run a scatter of <!--v:equal_mG-->14<!--/v--> mG rms, <!--v:equal_part-->5 × 10⁻⁴<!--/v--> of the field, raises its mean ⟨n⟩ to the <!--v:n_clock-->0.027<!--/v--> of the design of [chapter 13](../13_second_drive/README.md).

![The error of the field at which the mean occupation rises by half, for four clouds and four kinds of error](images/fig6_tolerance.png)

*__Fig. 29.6. Tolerance of each cloud.__ The error of the field at which ⟨n⟩ between 7 and 10 ms rises by half. The field is too weak or too strong in every run, scatters from run to run, or oscillates at 50 Hz with a random phase. An arrow marks a lower limit, the largest error computed.*

The current of the coils and the ambient field share this error. The current has to repeat within a few parts in ten thousand, which a supply with a current loop reaches. The laboratory adds the field of the power line and that of other coils, which a trigger on the power line and a calibration in the same sequence keep small.

Changes during the cooling have a smaller effect. A ripple of 10 mG at one frequency, <!--v:part-->3 × 10⁻⁴<!--/v--> of the field, heats the cloud little. The 20 µG/Hz^1/2 of Fig. 29.3c are <!--v:white_part-->0.7<!--/v--> parts per million of the current per Hz^1/2. A ripple of 0.04 percent rms spread over 1 MHz gives 0.4 parts per million.

The polarization of the lattice light has to stay constant, and it need not be pure. A change of S₃/S₀ by 0.1 acts on the atoms as 11 mG. The fiber and the windows turn linear light into elliptical light, and their temperature changes it. Its polarization behind the fiber therefore has to be monitored.
