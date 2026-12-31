# 23. The atomic density

<!-- begin nav -->
[← 22. The trapping wavelength](../22_trapping_wavelength/README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [24. Tolerances and tuning →](../24_tolerances/README.md)
<!-- end nav -->

The earlier chapters follow one atom at a time. A cloud of 10⁴ atoms puts several of them in one site, where they collide. All of them also share the light of a probe of a few nanowatts. This chapter computes both effects for up to 10⁵ atoms.

The collisions raise ⟨n⟩ in proportion to the number of atoms. The atoms captured from the molasses form a cloud of <!--v:length-->1.1<!--/v--> mm rms length. With 10⁴ of them an atom has <!--v:partners_1e4-->1.4<!--/v--> partners in its site on average. With its settings for one atom in a site the design of [chapter 13](../13_second_drive/README.md) then reaches <!--v:n1e4_d2_tone-->0.041<!--/v--> and the stretched pair on the same line <!--v:n1e4_d2_stretched-->0.017<!--/v-->, compared with <!--v:n0_d2_tone-->0.027<!--/v--> and <!--v:n0_d2_stretched-->0.010<!--/v--> without collisions. The hot atoms absorb a part of the probe, which delays the last atoms by at most <!--v:delay_d2_stretched-->0.16<!--/v--> ms. A longer cloud has fewer collisions at the same optical depth. Light with a stronger probe removes a part of this rise ([the last section](#light-for-several-atoms-in-a-site)).

## The number of atoms in a site

![The atoms in a site against the atoms in the core, the cross section of two atoms, and the time between their collisions](images/fig1_sites.png)

*__Fig. 23.1. Sites with several atoms.__ (a) The mean number of atoms in a site at the middle of a cloud of N atoms, for three rms lengths of the cloud. (b) The cross section of two atoms against their collision energy, relative to that at zero energy. The gray lines are the distributions of this energy in the collisions of two clouds. (c) The mean time between the collisions of one atom.*

The lattice keeps the atoms of the molasses where they are along the fiber ([chapter 20](../20_transport/README.md)). A cloud of N atoms with a Gaussian density of rms length σ_z has in a site at its middle

```math
N_\mathrm{s} = \frac{\lambda_\mathrm{t}}{2} \frac{N}{(2\pi)^{1/2} \sigma_z} \qquad (23.1)
```

atoms. The atoms captured from the molasses have σ_z = <!--v:length-->1.1<!--/v--> mm, which gives one atom per site for N = <!--v:one_per_site-->5,200<!--/v--> (Fig. 23.1a). An atom of this cloud has on average $`N_\mathrm{s}/2^{1/2}`$ partners in its site. The shape of the cloud has as large an effect as its length. Spread evenly over <!--v:length-->1.1<!--/v--> mm, 10⁴ atoms would have <!--v:uniform-->4.8<!--/v--> partners each. The results below are therefore given for the number of partners.

Three clouds of this length serve as benchmarks in the study. Of 10³ atoms <!--v:alone_1e3-->87<!--/v--> percent have a site for themselves, which the chapters with one atom in a site describe. Of 10⁴ atoms <!--v:alone_1e4-->30<!--/v--> percent are alone, and an atom has <!--v:partners_1e4-->1.4<!--/v--> partners on average. In a cloud of 10⁵ atoms it has <!--v:partners_1e5-->14<!--/v-->.

## The collisions between the atoms of a site

Two atoms of one site collide elastically. Their motion across the core is hot, k_B T_r ≫ ħω_z, so that they scatter as free atoms and send a part of this energy along the axis. An atom with N_p partners collides at the rate

```math
\Gamma_\mathrm{c} = N_\mathrm{p} \Gamma_1, \qquad \Gamma_1 = \frac{\langle\sigma g\rangle \bar\rho}{2 \pi^{1/2} z_0}, \qquad (23.2)
```

with g the relative velocity, σ the cross section, ρ̄ the mean density of a partner across the core and z₀ the zero-point amplitude of the axial motion. A shape resonance of the d wave near 0.3 mK raises the cross section fourfold [1], in the range of the energies of the clouds (Fig. 23.1b). [Appendix A](APPENDIX.md#a-the-cross-section) computes it from the van der Waals potential.

With one partner an atom collides every <!--v:pair_ms-->110<!--/v--> ms at 200 µK, and nearly as often at 100 µK (Fig. 23.1c). Each collision gives each of the two atoms <!--v:quanta_200-->2.1<!--/v--> axial quanta on average.

## The clouds with several atoms in a site

![The mean axial occupation of four clouds against the number of partners in a site, and the occupation that a collision leaves against the time after it](images/fig2_clouds.png)

*__Fig. 23.2. The effect of the collisions.__ (a) ⟨n⟩ between 7 and 10 ms at 200/30 µK against the number of partners in a site. The upper axis gives the atoms in a cloud of the length of the molasses whose atoms have as many partners on average. (b) The mean occupation Δn that one collision of an atom in n = 0 leaves after the time t.*

⟨n⟩ grows in proportion to the number of partners (Fig. 23.2a). The slope is

```math
\frac{d\langle n\rangle}{dN_\mathrm{p}} = \Gamma_1 \int_0^\infty \Delta n(t) dt, \qquad (23.3)
```

with Δn(t) the mean occupation that a collision leaves after the time t. The collisions are the same in every cloud, so that ⟨n⟩ depends on the time in which the light removes these quanta. The design of chapter 13 takes longest (Fig. 23.2b). Its ⟨n⟩ rises by <!--v:slope_d2_tone-->0.011<!--/v--> per partner, that of the clock pair on the D1 line by <!--v:slope_d1-->0.007<!--/v--> and that of the stretched pairs by <!--v:slope_d2_stretched-->0.005<!--/v-->.

Few atoms carry this occupation. With ten partners <!--v:P10_d2_tone-->95<!--/v--> percent of the trapped atoms of the design of chapter 13 are in n = 0, and <!--v:P10_d2_stretched-->98<!--/v--> percent of those of the stretched pair on this line.

## The probe along the cloud

![The photons that an atom scatters against time for four clouds, and the share of the probe behind clouds of ten thousand and of a hundred thousand atoms](images/fig3_probe.png)

*__Fig. 23.3. The probe in a dense cloud.__ (a) The photons that an atom scatters until the time t. (b) The power of the probe behind the atoms over that in front of them for the two clouds of the D2 line, from Eq. (23.4).*

The probe carries <!--v:P_d2_tone-->2.6<!--/v--> nW in the design of chapter 13, <!--v:flux_d2_tone-->1.0 × 10⁷<!--/v--> photons in 1 ms. In the stretched pair on the D2 line it carries <!--v:P_d2_stretched-->0.4<!--/v--> nW. A hot atom there scatters <!--v:first_d2_stretched-->1.6<!--/v--> photons in the first 0.1 ms, so that 10⁴ hot atoms take up to <!--v:taken_d2_stretched-->10<!--/v--> percent of the probe.

A cold atom is in the dark state and scatters fewer photons. The cloud therefore becomes more transparent as it cools, first at the side where the probe enters. Behind x atoms the light has acted for the effective time τ at full power, with

```math
\int_\tau^t \frac{dt'}{G(t')} = \frac{x}{\Phi}, \qquad (23.4)
```

where Φ is the number of photons of the probe per unit time and G(t) the number that an atom scatters until t (Fig. 23.3a, [Appendix C](APPENDIX.md#c-the-probe-through-the-cloud)). The last atoms therefore wait for about NG/Φ. After 10 ms this delay is at most <!--v:delay_d2_tone-->0.05<!--/v--> ms for 10⁴ atoms with the design of chapter 13 and <!--v:delay_d2_stretched-->0.16<!--/v--> ms with the stretched pair. Even with 10⁵ atoms it stays below <!--v:delay_most-->2<!--/v--> ms, so that all the atoms are cold after 10 ms.

The scattered photons leave the core sideways. In a cloud of 10⁴ atoms another atom absorbs at most <!--v:second-->3<!--/v--> percent of them ([Appendix D](APPENDIX.md#d-the-scattered-photons)).

## The optical depth of the cold cloud

![The largest efficiency of a memory and the mean axial occupation of two clouds of three lengths, against the resonant optical depth](images/fig4_depth.png)

*__Fig. 23.4. Optical depth and axial occupation of the cloud.__ (a) The largest efficiency with which atoms can store a pulse of light and return it, against their resonant optical depth [3]. (b) ⟨n⟩ of the two clouds of the D2 line against the same depth, for three rms lengths. Each line ends at 20 partners in a site.*

A cloud that is to store light must be optically thick as well as cold ([applications](../../docs/APPLICATIONS.md#optical-memory)). For guided light on the transition of the probe N atoms have the resonant optical depth

```math
D = N \frac{3\lambda^2}{2\pi} a^2 \frac{\langle J_0^2(j_{01} r/a_\mathrm{c}) \rangle}{\pi a_\mathrm{c}^2 J_1^2(j_{01})}, \qquad (23.5)
```

with a² the squared dipole factor of the transition, a_c the radius at which the mode vanishes and the mean over the atoms. 10⁴ atoms give <!--v:depth_d2_tone-->0.4<!--/v--> in the clock pair and <!--v:depth_d2_stretched-->1.7<!--/v--> in the stretched pair.

The depth alone limits the efficiency with which atoms can store a pulse of light and return it [3]. It is at most <!--v:eff_10-->49<!--/v--> percent at D = 10, <!--v:eff_100-->91<!--/v--> percent at 100 and <!--v:eff_1000-->99<!--/v--> percent at 1000 (Fig. 23.4a). An efficient memory therefore needs a depth of 100 or more.

The stretched pair reaches this depth with <!--v:atoms100_d2_stretched-->5.9 × 10⁵<!--/v--> atoms. In a cloud of 10 mm rms length they have <!--v:partners100_d2_stretched-->8.8<!--/v--> partners each and ⟨n⟩ = <!--v:n100_d2_stretched-->0.053<!--/v--> (Fig. 23.4b). The probe transition of the clock pair is weaker. It would take <!--v:atoms100_d2_tone-->2.8 × 10⁶<!--/v--> atoms with <!--v:partners100_d2_tone-->42<!--/v--> partners each, more than this chapter follows.

The memory can use another transition than the cooling. On |1,−1⟩ → |1′,0⟩ of the D2 line the atoms of the clock pair have <!--v:stronger-->4.4<!--/v--> times this depth. There <!--v:atoms100_strong-->6.3 × 10⁵<!--/v--> atoms with <!--v:partners100_strong-->9<!--/v--> partners are enough. The length of the cloud thus determines whether it can have a low ⟨n⟩ and a large optical depth at once.

## Cooling of the motion across the core

![The radial temperature and the energy of the motion across the core against the time of cooling, with several atoms in each site](images/fig5_radial.png)

*__Fig. 23.5. The motion across the core under axial cooling.__ The stretched pair on the D2 line from 100 µK. (a) The radial temperature for four numbers of partners, from [Eq. (A6)](APPENDIX.md#e-the-radial-temperature). (b) The mean energy of the motion across the core with ten partners, from trajectories over 100 ms (circles) whose partners follow the curve of (a) (dashed). The atoms start below it, since the study keeps only the orbits inside its cut.*

A collision takes the axial energy that it gives from the motion across the core. As long as the light holds the atoms in the axial ground level, the radial temperature falls. With ten partners it halves in <!--v:half_10-->64<!--/v--> ms (Fig. 23.5a). With two partners the recoil of the scattered photons undoes more than half of this cooling. Trajectories over 100 ms confirm the energy that the atoms lose (Fig. 23.5b), and their ⟨n⟩ stays near <!--v:long_n-->0.04<!--/v--> meanwhile. Degenerate Raman sideband cooling along one direction has cooled a dense gas of cesium in all three directions in this way [2].

This radial cooling needs a dark state that holds for two close atoms as well. Without it the probe would excite each atom about <!--v:events_dark-->5<!--/v--> times together with a partner in the 0.1 s of Fig. 23.5b, and such a pair can leave the trap. The other tones, from which no dark state protects, do so for <!--v:events_rest-->10<!--/v--> percent of the atoms of this pair. In the clock pair of this line they would excite each atom about <!--v:events_tone-->3<!--/v--> times ([validation](VALIDATION.md#omitted-effects)).

For a low ⟨n⟩ within 10 ms, fewer atoms in each site are better. A longer cloud holds the same number of atoms with fewer partners (Fig. 23.1a).

## Light for several atoms in a site

![The mean axial occupation of EIT cooling and of the Raman pulses against the atoms in the cloud, with the light optimized for each number and with the light for one atom in a site](images/fig6_light.png)

*__Fig. 23.6. Light optimized for the number of atoms.__ ⟨n⟩ from 200/30 µK in pure light, with every setting searched for each cloud ([chapter 24](../24_tolerances/README.md)). The upper axis gives the partners of an atom in its site. The dashed lines keep the light that is best for one atom in a site. (a) EIT cooling of ⁸⁷Rb with one EOM. (b) EIT cooling and Raman pulses of ⁸⁷Rb and (c) of ⁸⁵Rb with light of the 780 nm laser through AOMs. The same vapor gives 2.6 times more ⁸⁵Rb.*

The light that is best for one atom in a site is too slow for several. A search that holds the collisions finds light that cools faster (Fig. 23.6a). The clock pair with one EOM then reaches <!--v:light_clock_1e4-->0.022<!--/v--> in a cloud of 10⁴ atoms and <!--v:light_clock_1e5-->0.060<!--/v--> in one of 10⁵. With the light for one atom it would reach <!--v:light_held_clock_1e4-->0.037<!--/v--> and <!--v:light_held_clock_1e5-->0.15<!--/v-->. The detuning and the control change little. The probe takes <!--v:light_probe_1e4-->2.1<!--/v--> and <!--v:light_probe_1e5-->4.9<!--/v--> times the power, and the mean rate from n = 1 to n = 0 rises from <!--v:light_rate_one-->5<!--/v--> to <!--v:light_rate_1e4-->10<!--/v--> and <!--v:light_rate_1e5-->19<!--/v--> per millisecond.

The collisions reduce the difference between EIT cooling and the pulses. With light of the 780 nm laser ⟨n⟩ of the pulses in ⁸⁷Rb is lower by a factor of <!--v:light_lead_87_one-->2.4<!--/v--> for one atom in a site, <!--v:light_lead_87_1e4-->1.7<!--/v--> for 10⁴ atoms and <!--v:light_lead_87_1e5-->1.2<!--/v--> for 10⁵ (Fig. 23.6b). In ⁸⁵Rb the factor stays close to that of one atom in a site, <!--v:light_lead_85_one-->1.6<!--/v--> there and <!--v:light_lead_85_1e5-->1.7<!--/v--> at 10⁵, since its atoms heat each other less ([chapter 33](../33_aom_light/README.md#both-isotopes-from-the-same-vapor)).

## References

1. N. R. Thomas, N. Kjærgaard, P. S. Julienne, and A. C. Wilson, Phys. Rev. Lett. **93**, 173201 (2004).
2. V. Vuletić, C. Chin, A. J. Kerman, and S. Chu, Phys. Rev. Lett. **81**, 5768 (1998).
3. A. V. Gorshkov, A. André, M. Fleischhauer, A. S. Sørensen, and M. D. Lukin, Phys. Rev. Lett. **98**, 123601 (2007).
