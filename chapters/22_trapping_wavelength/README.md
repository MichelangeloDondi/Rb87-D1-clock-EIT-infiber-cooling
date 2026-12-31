# 22. The trapping wavelength

<!-- begin nav -->
[← 21. The anti-trapped excited state](../21_anti_trapping/README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [23. The atomic density →](../23_density/README.md)
<!-- end nav -->

The earlier chapters take a lattice at 1064 nm. Light closer to the D lines holds the atoms with less power and shifts the two lines less at the same depth. This chapter computes the polarizabilities from 805 to 1080 nm and follows four clouds in lattices from 820 to 1064 nm.

At <!--v:best-->852<!--/v--> nm the depth of the design needs <!--v:power_best-->0.17<!--/v--> W per beam, compared with 0.5 W at 1064 nm. With the light of one EOM optimized in each lattice the clock pair of the D2 line then cools to ⟨n⟩ = <!--v:lat_nm_852_d2c-->0.011<!--/v-->, against <!--v:lat_at_0.5_d2c-->0.015<!--/v--> at 1064 nm ([chapter 28](../28_lattice_map/README.md)). With <!--v:lat_deep_W-->0.47<!--/v--> W per beam the lattice is <!--v:lat_deep_times-->2.8<!--/v--> times deeper. The clock pair then reaches <!--v:lat_deep_clock-->0.0091<!--/v-->, with <!--v:lat_deep_share_clock-->96<!--/v--> percent of the thermal atoms in the axial ground level. The stretched pair reaches <!--v:lat_deep_stretched-->0.0040<!--/v--> if the polarization of the lattice light is steady enough. The laser at 1064 nm is sufficient for a first experiment. A shorter wavelength needs another laser, other dichroic mirrors and a fiber that guides it with low loss.

## The polarizabilities

![The polarizabilities of the ground and of the excited levels against the wavelength of the lattice, the shift of the two lines relative to the depth, and the power for the depth of the design](images/fig1_polarizabilities.png)

*__Fig. 22.1. The levels in a lattice of another wavelength.__ (a) The polarizabilities in linearly polarized light. (b) The light shift of each line at an antinode over the depth of the lattice, with the tensor part on the D2 line. (c) The power of each beam that gives the depth of the design.*

The light shift of a level follows its polarizability α. The lattice lowers the ground level by its depth U and shifts a line by

```math
\frac{\delta\nu}{U/h} = 1 - \frac{\alpha(5\mathrm{P})}{\alpha(5\mathrm{S})}. \qquad (22.1)
```

A sum over the levels that 5S and 5P reach gives these polarizabilities ([Appendix A](APPENDIX.md#a-the-polarizabilities)). At 1064 nm the light also lies above the transitions from 5P to 4D and 6S, which repel the excited levels. Toward the D lines these terms shrink, while that of the D lines grows in both levels.

The polarizability of the ground level grows more than those of the excited ones. At 852 nm its polarizability is <!--v:grow-->3.0<!--/v--> times that at 1064 nm. Relative to the depth the D1 line then shifts by <!--v:d1_best-->1.6<!--/v--> and the D2 line by <!--v:d2_best-->1.5<!--/v-->, compared with <!--v:d1_study-->2.8<!--/v--> and <!--v:d2_study-->2.6<!--/v--> at 1064 nm (Fig. 22.1b). The tensor light shift of the D2 line falls from <!--v:tensor_study-->0.80<!--/v--> to <!--v:tensor_best-->0.36<!--/v-->.

## The clouds at other wavelengths

![The mean axial occupation of four clouds against the wavelength of the lattice, at the same depth and at the same power](images/fig2_clouds.png)

*__Fig. 22.2. Four clouds in lattices of other wavelengths.__ ⟨n⟩ between 7 and 10 ms (a) at the depth of the design (<!--v:depth-->537<!--/v--> µK) and (b) at its power (0.5 W per beam). The settings are those of 1064 nm, relative to the lines and to the axial frequency of each lattice.*

At the same depth the axial frequency grows as the inverse of the wavelength, from <!--v:wz-->301<!--/v--> to <!--v:wz_best-->376<!--/v--> kHz at 852 nm. The clouds of the D1 line then reach a lower ⟨n⟩, and that of its clock pair falls by <!--v:change_d1-->28<!--/v--> percent (Fig. 22.2a). Those of the D2 line have a higher ⟨n⟩ with these settings. At the same power the lattice also grows deeper (Fig. 22.2b). At 976 nm ⟨n⟩ of all the clouds is then the same as at 1064 nm or lower.

The change has two parts. With the wave number of 852 nm and the light shifts of 1064 nm ⟨n⟩ of all four clouds stays the same or falls, and the design of [chapter 13](../13_second_drive/README.md) reaches <!--v:wave_d2_tone-->0.025<!--/v-->. The light shifts of 852 nm alone leave the clouds of the D1 line as they are and raise this ⟨n⟩ to <!--v:shifts_d2_tone-->0.038<!--/v-->. The settings of the D2 line are therefore made for the light shifts at 1064 nm.

## Settings optimized again

![The mean axial occupation of the four clouds at 852 nm before and after a new search, and that of atoms at rest against their distance from the axis](images/fig3_searched.png)

*__Fig. 22.3. The lattice at 852 nm with new settings.__ (a) ⟨n⟩ between 7 and 10 ms of the four clouds. (b) ⟨n⟩ after 10 ms of an atom at rest with the design of chapter 13, with the symbols of (a).*

A search at the depth of the design recovers the clouds of the D2 line (Fig. 22.3a), and the design of chapter 13 reaches <!--v:searched_d2_tone-->0.017<!--/v-->. At 1064 nm the same search would lower it from <!--v:n_1064_d2_tone-->0.027<!--/v--> to <!--v:lat_at_0.5_d2c-->0.015<!--/v-->, so that the wavelength itself has a small effect. The search lowers the offset ε of the narrow resonance from the red sideband on the axis. For the design of chapter 13 ε falls from <!--v:eps_study_d2_tone-->25<!--/v--> to <!--v:eps_d2_tone-->4<!--/v--> kHz.

Atoms at rest show the cause (Fig. 22.3b). At 1064 nm the settings are a compromise. The large offset keeps the atoms cold up to <!--v:outer-->14<!--/v--> µm and leaves ⟨n⟩ = <!--v:axis_study-->0.07<!--/v--> on the axis. At 852 nm the line shifts less across the core, and a small offset serves nearly the whole region. ⟨n⟩ on the axis is then <!--v:axis_best-->0.024<!--/v-->.

With 0.5 W per beam the deeper lattice lowers ⟨n⟩ of three of the clouds. The clock pair of the D1 line reaches <!--v:deeper_d1-->0.0098<!--/v-->, and the stretched pair <!--v:deeper_d1_stretched-->0.0060<!--/v--> on the D1 line and <!--v:deeper_d2_stretched-->0.0080<!--/v--> on the D2 line. The design of chapter 13 stays at <!--v:deeper_d2_tone-->0.031<!--/v-->, since the tensor light shift of the D2 line also grows with the depth ([chapter 16](../16_light_powers/README.md#the-power-of-the-lattice)).

## Scattering and unequal beams

![The photons that an atom scatters from the lattice against its wavelength, and the depth of a lattice of two unequal beams](images/fig4_light.png)

*__Fig. 22.4. Two limits of the lattice light.__ (a) The photons that an atom at an antinode scatters in 10 ms. The dotted line counts those that can change its hyperfine level. (b) The wells of a lattice of two beams against the ratio of their powers, at the same total power.*

A lattice closer to the lines scatters more. At the same depth an atom scatters <!--v:photons_best-->0.12<!--/v--> photons in 10 ms at 852 nm, against <!--v:photons_study-->0.02<!--/v--> at 1064 nm (Fig. 22.4a). Almost all of them leave its internal state as it is. Each adds about 0.003 axial quanta, so that the scattering does not limit the cooling ([chapter 28](../28_lattice_map/README.md#the-photons-of-the-lattice)). It limits the time for which the atoms can be stored.

The polarization of the lattice must also be steadier. A circular part of its light acts on the ground sublevels as a magnetic field along the fiber ([limitations](../../docs/LIMITATIONS.md#polarization-purity)). For a Stokes parameter S₃/S₀ of 0.01 this field is <!--v:vector_study-->1.7<!--/v--> mG in the lattice of the design and <!--v:vector_best-->6.6<!--/v--> mG at 852 nm with the same depth. At 852 nm and 0.5 W per beam it is <!--v:vector_deep-->20<!--/v--> mG. The coils can cancel its mean over the atoms, and what remains has no effect at 1064 nm ([chapter 29](../29_field_noise/README.md#circular-component-of-the-lattice-light)). A change of the polarization stays. The stretched pair tolerates about 10 mG ([chapter 17](../17_stretched_pair/README.md#tolerances)), which at 0.5 W is a change of S₃/S₀ by <!--v:stokes_deep-->0.005<!--/v-->.

The two beams of the lattice need not have the same power. A ratio of two at the same total power lowers the wells by <!--v:unequal-->6<!--/v--> percent and the axial frequency by <!--v:unequal_wz-->3<!--/v--> percent ([Appendix C](APPENDIX.md#c-two-unequal-beams)). The light shift of the line at the antinode falls by the same fraction as the axial frequency, so that the settings of the cooling light change little.

The [validation](VALIDATION.md) compares the polarizabilities with published wavelengths of equal light shifts.
