# 23. The atomic density

<!-- begin nav -->
[← 22. The trapping wavelength](../22_trapping_wavelength/README.md) · [All chapters](../../README.md#chapters) · [Index](../../docs/INDEX.md)
<!-- end nav -->

The chapters before follow one atom at a time. A cloud of 10⁴ atoms puts several of them in one site, where they collide. All of them also share the light of a probe of a few nanowatts. This chapter computes both effects for up to 10⁵ atoms.

The collisions raise ⟨n⟩ in proportion to the number of atoms. With 10⁴ atoms over the <!--v:length-->1.1<!--/v--> mm that the molasses gives, the design to build now reaches <!--v:n1e4_d2_tone-->0.051<!--/v--> in place of <!--v:n0_d2_tone-->0.037<!--/v-->. The stretched pair on the same line reaches <!--v:n1e4_d2_stretched-->0.017<!--/v--> in place of <!--v:n0_d2_stretched-->0.010<!--/v-->. The hot atoms absorb a part of the probe, which delays the last atoms by at most <!--v:delay_d2_stretched-->0.15<!--/v--> ms. A longer cloud reduces the collisions. They also open a way to cool the motion across the core.

## The number of atoms in a site

![The atoms in a site against the atoms in the core, the cross section of two atoms, and the time between their collisions](images/fig1_sites.png)

*__Fig. 23.1. Sites with several atoms.__ (a) The mean number of atoms in a site at the middle of a cloud of N atoms, for three rms lengths of the cloud. (b) The cross section of two atoms against their collision energy, relative to that at zero energy. The gray lines are the distributions of this energy in the collisions of two clouds. (c) The mean time between the collisions of one atom.*

The lattice keeps the atoms of the molasses where they are along the fiber ([chapter 20](../20_transport/README.md)). A cloud of N atoms with a Gaussian density of rms length σ_z has in a site at its middle

```math
N_\mathrm{s} = \frac{\lambda_\mathrm{t}}{2} \frac{N}{(2\pi)^{1/2} \sigma_z} \qquad (23.1)
```

atoms. With the <!--v:length-->1.1<!--/v--> mm of the molasses this is one atom for N = <!--v:one_per_site-->5,200<!--/v--> (Fig. 23.1a). An atom of this cloud has on average N_s/2^(1/2) partners in its site.

## The collisions between the atoms of a site

Two atoms of one site collide elastically. Their motion across the core is hot, k_B T_r ≫ ħω_z, so that they scatter as free atoms and send a part of this energy along the axis. An atom with N_p partners collides at the rate

```math
\Gamma_\mathrm{c} = N_\mathrm{p} \Gamma_1, \qquad \Gamma_1 = \frac{\langle\sigma g\rangle \bar\rho}{2 \pi^{1/2} z_0}, \qquad (23.2)
```

with g the relative velocity, σ the cross section, ρ̄ the mean density of a partner across the core and z₀ the zero-point amplitude of the axial motion. A shape resonance of the d wave near 0.3 mK raises the cross section fourfold [1], in the range of the energies of the clouds (Fig. 23.1b). [Appendix A](APPENDIX.md#a-the-cross-section) computes it from the van der Waals potential.

With one partner an atom collides every <!--v:pair_ms-->110<!--/v--> ms at 200 µK, and nearly as often at 100 µK (Fig. 23.1c). Each collision gives each of the two atoms <!--v:quanta_200-->2.1<!--/v--> axial quanta on average.

## The clouds with several atoms in a site

![The mean axial occupation of four clouds against the number of partners in a site, and the occupation that a collision leaves against the time after it](images/fig2_clouds.png)

*__Fig. 23.2. The cost of the collisions.__ (a) ⟨n⟩ between 7 and 10 ms at 200/30 µK against the number of partners in a site. The upper axis gives the atoms in a cloud of the length of the molasses whose atoms have as many partners on average. (b) The mean occupation Δn that one collision of an atom in n = 0 leaves after the time t.*

⟨n⟩ grows in proportion to the number of partners (Fig. 23.2a). The slope is

```math
\frac{d\langle n\rangle}{dN_\mathrm{p}} = \Gamma_1 \int_0^\infty \Delta n(t) dt, \qquad (23.3)
```

with Δn(t) the mean occupation that a collision leaves after the time t. The collisions are the same in every cloud, so that the time in which the light removes these quanta decides. The design to build now takes longest (Fig. 23.2b). Its ⟨n⟩ rises by <!--v:slope_d2_tone-->0.011<!--/v--> per partner, that of the clock pair on the D1 line by <!--v:slope_d1-->0.007<!--/v--> and that of the stretched pairs by <!--v:slope_d2_stretched-->0.005<!--/v-->.

Few atoms carry this occupation. With ten partners <!--v:P10_d2_tone-->94<!--/v--> percent of the trapped atoms of the design to build now are in n = 0, and <!--v:P10_d2_stretched-->98<!--/v--> percent of those of the stretched pair on this line.

## The probe along the cloud

![The photons that an atom scatters against time for four clouds, and the share of the probe behind clouds of ten thousand and of a hundred thousand atoms](images/fig3_probe.png)

*__Fig. 23.3. The probe in a dense cloud.__ (a) The photons that an atom scatters until the time t. (b) The power of the probe behind the atoms over that in front of them for the two clouds of the D2 line, from Eq. (23.4).*

The probe carries <!--v:P_d2_tone-->2.6<!--/v--> nW in the design to build now, <!--v:flux_d2_tone-->1.0 × 10⁷<!--/v--> photons in 1 ms. In the stretched pair on the D2 line it carries <!--v:P_d2_stretched-->0.4<!--/v--> nW. A hot atom there scatters <!--v:first_d2_stretched-->1.4<!--/v--> photons in the first 0.1 ms, so that 10⁴ hot atoms take up to <!--v:taken_d2_stretched-->9<!--/v--> percent of the probe.

A cold atom is in the dark state and scatters fewer photons. The cloud therefore becomes more transparent as it cools, first at the side where the probe enters. Behind x atoms the light has acted for the effective time τ at full power, with

```math
\int_\tau^t \frac{dt'}{G(t')} = \frac{x}{\Phi}, \qquad (23.4)
```

where Φ is the number of photons of the probe per unit time and G(t) the number that an atom scatters until t (Fig. 23.3a, [Appendix C](APPENDIX.md#c-the-probe-through-the-cloud)). The last atoms therefore wait for about NG/Φ. After 10 ms this delay is at most <!--v:delay_d2_tone-->0.06<!--/v--> ms for 10⁴ atoms with the design to build now and <!--v:delay_d2_stretched-->0.15<!--/v--> ms with the stretched pair. Even with 10⁵ atoms it stays below <!--v:delay_most-->2<!--/v--> ms, so that all the atoms are cold after 10 ms.

The scattered photons leave the core sideways. In a cloud of 10⁴ atoms another atom absorbs at most <!--v:second-->3<!--/v--> percent of them ([Appendix D](APPENDIX.md#d-the-scattered-photons)).

## Cooling of the motion across the core

![The radial temperature and the energy of the motion across the core against the time of cooling, with several atoms in each site](images/fig4_radial.png)

*__Fig. 23.4. The motion across the core under axial cooling.__ The stretched pair on the D2 line from 100 µK. (a) The radial temperature for four numbers of partners, from [Eq. (A6)](APPENDIX.md#e-the-radial-temperature). (b) The mean energy of the motion across the core with ten partners, from trajectories over 100 ms (circles) whose partners follow the curve of (a) (dashed). The atoms start below it, since the study keeps only the orbits inside its cut.*

A collision takes the axial energy that it gives from the motion across the core. As long as the light holds the atoms in the axial ground level, the radial temperature falls. With ten partners it halves in <!--v:half_10-->64<!--/v--> ms (Fig. 23.4a). With two partners the recoil of the scattered photons undoes more than half of this cooling. Trajectories over 100 ms confirm the energy that the atoms lose (Fig. 23.4b), and their ⟨n⟩ stays near <!--v:long_n-->0.04<!--/v--> meanwhile. Degenerate Raman sideband cooling along one direction has cooled a dense gas of cesium in all three directions in this way [2].

For a cloud that must be cold along the fiber within 10 ms, fewer atoms in each site are better. A longer cloud holds the same number of atoms with fewer partners (Fig. 23.1a). For a cloud that must be cold in every direction, ten atoms in a site and 0.1 s of cooling are an alternative.

The [validation](VALIDATION.md) lists what this chapter leaves out, above all the collisions that the cooling light itself causes.

## References

1. N. R. Thomas, N. Kjærgaard, P. S. Julienne, and A. C. Wilson, Phys. Rev. Lett. **93**, 173201 (2004).
2. V. Vuletić, C. Chin, A. J. Kerman, and S. Chu, Phys. Rev. Lett. **81**, 5768 (1998).
