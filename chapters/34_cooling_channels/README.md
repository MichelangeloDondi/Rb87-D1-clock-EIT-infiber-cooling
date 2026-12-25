# 34. Two and three cooling channels

<!-- begin nav -->
[← 33. Light from acousto-optic modulators alone](../33_aom_light/README.md) · [All chapters](../../README.md#chapters) · [Index](../../docs/INDEX.md) · [35. Raman thermometry by repeated pulses →](../35_repeated_pulses/README.md)
<!-- end nav -->

The light of the earlier chapters cools through one Λ system. Its control shifts the excited dressed state by the axial frequency at one distance from the axis, and the cooling is slower at the others. A second Λ system with another light shift could cool the atoms that the first one leaves. This chapter gives the free tones of [chapter 32](../32_free_tones/README.md) a second and a third cooling channel.

On the D1 line a second probe lowers ⟨n⟩ of the clock pair from <!--v:n_clock_d1-->0.014<!--/v--> to <!--v:n_both_d1-->0.0074<!--/v-->. The stretched pair alone reaches <!--v:n_stretched_d1-->0.0093<!--/v--> there. On the D2 line the stretched pair alone stays the best, and the search turns every further tone off. A second control helps only through F′ = 1 of the D1 line, and a third one adds nothing.

## Which channels exist

![The light of two channels, the clock pair and the stretched pair with one control and two probes](images/fig1_scheme.png)

*__Fig. 34.1. Two channels with one control,__ on the D1 line at the settings of the clouds. The probe joins |1,−1⟩ to |2,+1⟩ through |2′,0⟩, the clock pair. The second probe has the other circular polarization and joins |1,−1⟩ to |2,−1⟩ through |2′,−2⟩, a stretched pair. The circles mark both two-photon resonances.*

The atoms collect in |1,−1⟩. Light along the fiber has σ⁺ and σ⁻ polarization alone, so that it joins this sublevel to three others. Two of them, |2,+1⟩ and |1,+1⟩, share |F′,0⟩ with it. The third, |2,−1⟩, has two paths. One path uses a second control through |F′,0⟩. The other needs only a second probe, since the σ⁻ control already drives |2,−1⟩ → |2′,−2⟩ (Fig. 34.1).

Three channels are therefore the most that one dark sublevel allows. The third one, through |1,+1⟩, exists for F′ = 1 alone. Near F′ = 2 its σ⁻ light would excite |1,−1⟩ itself.

The dark state has to be dark for every probe at once. With one second probe it holds a share of |2,−1⟩ beside that of |2,+1⟩, and both ratios can be chosen. The light shifts of the two channels are tied by the strengths of the control on its two transitions, 6 to 4. The channel of the stretched pair thus has two thirds of the light shift of the clock pair.

## Two and three channels

![The mean axial occupation of the moving clouds with one, two and three channels on both lines](images/fig2_channels.png)

*__Fig. 34.2. The moving clouds with one, two and three channels,__ from 200/30 µK in pure light. The settings of each case are searched on their own. The bars are the estimate of the search.*

Near F′ = 2 of the D1 line one more probe nearly halves ⟨n⟩ of the clock pair (Fig. 34.2). A second control in its place gains nothing, since the search turns it off. Near F′ = 1 the second control on |2,−1⟩ lowers ⟨n⟩ from <!--v:n_one1_d1-->0.026<!--/v--> to <!--v:n_upper1_d1-->0.015<!--/v-->, and the one on |1,+1⟩ to <!--v:n_lower1_d1-->0.023<!--/v-->. Both together reach <!--v:n_three1_d1-->0.017<!--/v-->, still above the pairs through F′ = 2.

On the D2 line no further tone helps. With a second probe the search keeps the stretched pair and turns the probe of the clock pair down to <!--v:off_both_d2-->1<!--/v--> percent of the amplitude of the control. The cloud then ends at <!--v:n_both_d2-->0.0074<!--/v-->, against <!--v:n_stretched_d2-->0.0057<!--/v--> with the stretched pair |1,+1⟩, |2,+1⟩ alone.

## The rate across the core

![The cooling rate against the distance from the axis for each channel alone and for both](images/fig3_across.png)

*__Fig. 34.3. The rate of cooling across the core__ on (a) the D1 line and (b) the D2 line, for an atom in the dark state with n = 1. The dash-dotted line in (b) has the light of the clock pair and an atom without F′ = 3. The gray area shows where the atoms spend their time.*

On the D1 line one channel cools at one distance from the axis, <!--v:r_one-->7.8<!--/v--> µm (Fig. 34.3a). The rate on the axis is <!--v:axis_less-->23<!--/v--> times lower. With two channels the light cools at <!--v:r_near-->3.5<!--/v--> µm and at <!--v:r_far-->10.4<!--/v--> µm, on both sides of the distance of one channel. Each maximum is lower than that of one channel, and the two together act on more of the orbits. The atoms at the edge and those near the axis then both cool.

On the D2 line one channel already cools from the axis to <!--v:r_d2-->14<!--/v--> µm (Fig. 34.3b). The narrow resonance stays within <!--v:res_most_d2-->17<!--/v--> kHz of the red sideband there. On the D1 line it moves from <!--v:res_axis_d1-->73<!--/v--> kHz above the sideband on the axis to <!--v:res_edge_d1-->86<!--/v--> kHz below it at 14 µm.

The next hyperfine level makes this difference. The control lies between F′ = 2 and F′ = 3, which shift |2,+1⟩ in opposite directions. The frequency of the probe makes up for the shift by F′ = 3 on the axis. Farther out this shift falls while the frequency stays, and the resonance follows the sideband. In an atom without F′ = 3 the same light cools near <!--v:r_less-->3.5<!--/v--> µm alone, and the estimate of ⟨n⟩ rises from <!--v:n_with-->0.0095<!--/v--> to <!--v:n_less-->0.13<!--/v-->.

## Field and purity

![The mean occupation with one and with two channels against an error of the field, and in a field that scatters and in impure light](images/fig4_conditions.png)

*__Fig. 34.4. The price of the second channel__ on the D1 line. (a) The estimate against a steady error of the field at fixed settings. (b) The moving clouds with settings searched for each condition.*

The second channel uses |2,−1⟩, which moves with the field against |1,−1⟩ by 1.4 kHz/mG. The two channels therefore need a steady field, as the stretched pair does (Fig. 34.4a). At fixed settings an error of 10 mG raises the estimate from <!--v:field_both_0-->0.0050<!--/v--> to <!--v:field_both_10-->0.010<!--/v--> at most, and one of 20 mG to <!--v:field_both_20-->0.038<!--/v-->. The stretched pair with a second probe is less sensitive and stays at <!--v:field_swapped_20-->0.0089<!--/v--> with 20 mG. The clock pair alone keeps its value within 100 mG.

With settings searched for a field that scatters by 20 mG the two clouds with two channels end at <!--v:n_both_d1_mG20-->0.011<!--/v--> and <!--v:n_mirror_d1_mG20-->0.0095<!--/v-->, below the clock pair at <!--v:n_clock_d1-->0.014<!--/v--> (Fig. 34.4b). At 20 dB they end at <!--v:n_both_d1_20dB-->0.0082<!--/v--> and <!--v:n_mirror_d1_20dB-->0.0090<!--/v-->. Two channels are the best EIT cooling of the D1 line under each of these conditions.

The [appendix](APPENDIX.md) gives the frame of the further tones and the settings, and the [validation](VALIDATION.md) the tests.
