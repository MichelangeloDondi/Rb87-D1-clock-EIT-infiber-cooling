# 18. Initial temperature and a second drive tone

<!-- begin nav -->
[← 17. Stretched pair in a tilted field](../17_stretched_pair/README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [19. Light in two guided modes →](../19_guided_mode/README.md)
<!-- end nav -->

The temperature of the cloud after its transport into the core has not been measured. The earlier chapters start the atoms at 200 µK across the fiber and 30 µK along it. This chapter follows five clouds from half and from twice these temperatures, first at the settings of 200/30 µK and then at settings optimized again.

A hotter cloud reaches further from the axis, where the light of the lattice is weaker. One narrow resonance cools fully at one distance from the axis alone ([Sect. T.29](../../theory/two_probe_tones.md)). A second tone on the drive of the acousto-optic modulator (AOM) returns further probe lines for the other distances. The second half of the chapter tests this tone for every cloud around the settings of one tone, where it does not lower ⟨n⟩.

## The initial temperature

![The mean axial occupation of five clouds and the atoms that end in the axial ground level against the initial temperature](images/fig1_starts.png)

*__Fig. 18.1. Five clouds from three initial temperatures.__ (a) ⟨n⟩ between 7 and 10 ms and (b) the atoms of the core that end trapped in the axial ground level. The settings are those of 200/30 µK or those optimized again at the temperature, whichever give the lower ⟨n⟩. The atoms above the depth of the trap count as lost in (b).*

From the three initial temperatures the atoms that stay trapped reach values of ⟨n⟩ within a factor of 1.6 of each other. The stretched pair on the D2 line reaches <!--v:n_d2_stretched_colder-->0.0098<!--/v--> from 100/15 µK, <!--v:n_d2_stretched_default-->0.012<!--/v--> from 200/30 µK and <!--v:n_d2_stretched_hotter-->0.013<!--/v--> from 400/60 µK. The design of [chapter 13](../13_second_drive/README.md) keeps ⟨n⟩ between <!--v:n_d2_tone_colder-->0.023<!--/v--> and <!--v:n_d2_tone_hotter-->0.028<!--/v-->. A new search at each temperature changes ⟨n⟩ by at most a third.

The initial temperature has its largest effect on the number of atoms. From 400/60 µK <!--v:lost_d2_tone_hotter-->8.7<!--/v--> percent of the atoms of this design leave the trap in 10 ms, against <!--v:lost_d2_tone_colder-->0.5<!--/v--> percent from 100/15 µK. Many more start above the depth of the trap. Of all the atoms in the core <!--v:ground_d2_stretched_hotter-->28<!--/v--> percent then end in the axial ground level of the stretched pair, and <!--v:ground_d2_stretched_colder-->85<!--/v--> percent from 100/15 µK.

## Second drive tone on the AOM

![The mean axial occupation with two drive tones over that with one against their separation](images/fig2_map.png)

*__Fig. 18.2. A second drive tone on the AOM.__ ⟨n⟩ with two drive tones over that with one, for the same atoms at the same settings. The separation is that of the further lines from the first, and negative values put them below it. ξ is the amplitude of the second tone over that of the first.*

The first line keeps the probe at its settings, so that the second tone adds light. On the design of chapter 13 every second tone raises ⟨n⟩, by more at the larger amplitude ξ (Fig. 18.2a). On the D1 line the further lines raise it most when they lie above the first (Fig. 18.2b to d). Lines 60 to 80 kHz below the first change ⟨n⟩ little.

No superposition of the two sublevels is dark for two lines at once ([Sect. T.32](../../theory/two_probe_tones.md#t32-the-atom-under-three-probe-lines)). The further lines therefore excite the atoms that the first one keeps in its dark state.

![The clouds with one and with two drive tones at settings optimized again](images/fig3_tones.png)

*__Fig. 18.3. The clouds with one and with two drive tones.__ (a) ⟨n⟩ between 7 and 10 ms from two initial temperatures, with the settings optimized in the same way for one tone and for two. (b) The change that the second tone makes on the same atoms. The clouds of the D2 line hold the diagonal part of the tensor light shift and add the scattering paths as rates. Their ⟨n⟩ therefore differs from Fig. 18.1.*

The settings are then optimized again for one tone and for two, with the power of the probe free (Fig. 18.3). The second tone lowers ⟨n⟩ of no cloud by more than its error. In the map the second tone has its best effect on the D1 line without a pump from 400/60 µK. There one tone with a stronger probe reaches <!--v:one_d1_hotter-->0.020<!--/v-->, and two tones reach <!--v:two_d1_hotter-->0.023<!--/v-->. The design of chapter 13 changes by <!--v:gain_d2_tone_default-->+26 ± 4<!--/v--> percent from 200/30 µK.

The radial motion takes most atoms through the distance at which one line cools, many times within the 10 ms ([Sect. T.30](../../theory/two_probe_tones.md#t30-an-atom-that-crosses-the-core)). The motion thus has the effect intended for a second line. One drive tone is therefore enough for the designs of this study.

The [appendix](APPENDIX.md) holds the settings, and the [validation](VALIDATION.md) the numerical checks.
