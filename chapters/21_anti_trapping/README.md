# 21. The anti-trapped excited state

<!-- begin nav -->
[← 20. Loading and transport](../20_transport/README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [22. The trapping wavelength →](../22_trapping_wavelength/README.md)
<!-- end nav -->

The lattice attracts the ground level of the atom and repels the excited one. The chapters before give the excited sublevels their light shift at the antinode and move them in the potential of the ground state. This chapter gives each excited sublevel its own potential and compares four clouds with and without it.

The change is small. In the design of [chapter 13](../13_second_drive/README.md) it is <!--v:cloud_d2_tone-->+3 ± 3<!--/v--> percent of ⟨n⟩, and in no other cloud does it exceed twice the statistical error of this comparison. The other chapters therefore stand without it.

## The potential of the excited level

![The light shifts of the ground and of the excited level along a site and across the core](images/fig1_potentials.png)

*__Fig. 21.1. The light shifts in the lattice.__ (a) Along the axis over one site and (b) across the core at an antinode, for the ground level and for the sublevel |2′,0⟩ of both lines at 3.23 G.*

At an antinode on the axis the lattice lowers the ground level by <!--v:U_ground-->11.2<!--/v--> MHz. It raises |2′,0⟩ by <!--v:U_d1-->20.1<!--/v--> MHz on the D1 line and by <!--v:U_d2-->18.1<!--/v--> MHz on the D2 line. The excited sublevels move with the Hamiltonian

```math
H_e = \frac{p^2}{2m} + \hat H_\mathrm{St}\left[1 - S(z)\right], \qquad S(z) = \sin^2(k_\mathrm{t} z), \qquad (21.1)
```

where the operator Ĥ_St holds the light shifts of the excited level at the antinode. On the D2 line it is a matrix, since the tensor light shift mixes sublevels. The other chapters put the potential U S(z) of the ground state in place of −Ĥ_St S(z).

An excited atom at the antinode thus sits on top of its potential. It stays excited for only <!--v:natural-->28<!--/v--> ns, during which it hardly moves. What remains is the shift of the transition with the position in the site, <!--v:shift_0-->0.21<!--/v--> MHz in the axial ground level of the D1 line ([appendix](APPENDIX.md)).

## The change of the mean occupation

![The change of the mean axial occupation when the excited sublevels move in their own potential, for atoms at rest against their distance from the axis and for the moving clouds](images/fig2_change.png)

*__Fig. 21.2. The change that the excited potential makes.__ The change of ⟨n⟩ after 10 ms at the settings of four clouds. (a) For atoms at rest, from the master equation of their site. (b) For the moving clouds between 7 and 10 ms, on the same atoms with the same random numbers.*

Near the axis the excited potential lowers ⟨n⟩ of an atom at rest, and between 8 and 11 µm it raises it (Fig. 21.2a). At 14 µm it raises ⟨n⟩ on the D1 line and lowers it on the D2 line. Much of this is a shift of the detuning. An atom spread over its site sees the transition at a lower frequency on average than at the antinode, so that the light lies further from it and shifts the levels less. This lowers the narrow resonance. Near the axis the resonance lies above the red sideband and comes closer to it, and further out it moves away.

A test on the D1 line supports this. The mean of the excited potential in each axial level acts as such a shift. This mean alone changes ⟨n⟩ by <!--v:mean_0-->−5.0<!--/v--> percent on the axis, against <!--v:whole_0-->−2.5<!--/v--> percent with the whole potential. At 14 µm the two are <!--v:mean_14-->+13.2<!--/v--> and <!--v:whole_14-->+15.5<!--/v--> percent.

A moving atom passes all these distances, and the two signs partly compensate each other. The excited potential changes ⟨n⟩ of the design of chapter 13 by <!--v:cloud_d2_tone-->+3 ± 3<!--/v--> percent and that of the D1 line without a pump by <!--v:cloud_d1-->+14 ± 7<!--/v--> percent (Fig. 21.2b). For the stretched pair the changes are <!--v:cloud_d2_stretched-->−5 ± 13<!--/v--> percent on the D2 line and <!--v:cloud_d1_stretched-->+3 ± 4<!--/v--> percent on the D1 line.

The [validation](VALIDATION.md) gives the numerical checks.
