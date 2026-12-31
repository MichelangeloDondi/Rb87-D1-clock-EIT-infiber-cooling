# 16. Returned light and lattice power

<!-- begin nav -->
[← 15. Raman thermometry](../15_raman_thermometry/README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [17. Stretched pair in a tilted field →](../17_stretched_pair/README.md)
<!-- end nav -->

The earlier chapters hold two powers fixed. The fraction R = 0.5 of the forward light returns to the atoms, and each lattice beam carries P = 0.5 W in the fiber. Neither has been measured with atoms in the core. This chapter changes R by a factor of six and P by a factor of sixteen.

The clock pair of the D2 line needs its returned light. At the settings of [chapter 13](../13_second_drive/README.md), with the tones set again on the two resonances, ⟨n⟩ rises from <!--v:n_d2_tone_R0.5-->0.028<!--/v--> at R = 0.5 to <!--v:held_d2_tone_R0.15-->0.075<!--/v--> at R = 0.15. Light optimized for R = 0.15 holds this pair at <!--v:again_d2_clock_0.15-->0.025<!--/v-->. The stretched pair of this line depends little on the returned light and stays at <!--v:again_d2_stretched_0.15-->0.0083<!--/v--> there. The power of the lattice has little effect once the light is set for it, and a lattice lowered after the capture does not lower ⟨n⟩.

## The two powers in the apparatus

![The returned fraction of the light against its coupling into the fiber, and the depth of the lattice against the power of its beams](images/fig1_powers.png)

*__Fig. 16.1. The two powers in the laboratory.__ (a) The fraction R against the coupling of the returned light into the fiber, for three efficiencies of the AOM. The filled square is the design. The open one takes the present transmission of the fiber in the vacuum chamber as the coupling. (b) The depth of the lattice on the axis, with the axial frequency at the four powers of this chapter. The filled circle is the design.*

The returned light crosses the AOM twice and enters the fiber once more. With the efficiency D of one pass, the coupling κ into the core and the transmission T_f of the fiber between the atoms and the AOM

```math
R = \kappa D^2 T_\mathrm{f}^2. \qquad (16.1)
```

The design takes κ = 0.70, D = 0.85 and T_f = 1, which gives R = 0.51 (Fig. 16.1a). The fiber in the vacuum chamber transmitted about 20 percent of the 1064 nm light at the last measurement, both couplings included ([guided mode](../../docs/APPARATUS.md#the-guided-mode)). If all of this loss sat at one coupling, R would be <!--v:R_now-->0.14<!--/v-->. Loss along the fiber enters twice and lowers R further.

The depth of the lattice grows as $`P`$ and the axial frequency as $`P^{1/2}`$ (Fig. 16.1b). A deeper lattice also narrows the motion, so that the Lamb–Dicke parameter falls as $`P^{-1/4}`$. The initial temperatures stay at 200/30 µK.

## The returned light

![The mean axial occupation and the loss of four clouds against the returned fraction](images/fig2_light.png)

*__Fig. 16.2. The clouds against the returned light__ of an EOM. (a) ⟨n⟩ between 7 and 10 ms and (b) the atoms lost. The solid lines have every setting optimized at each R. The dashed lines keep the settings of R = 0.5, with the tones set again on the two resonances and the EOM on the same probe. The dotted line is the design of chapter 13 with its settings held in the same way.*

With half of the returned light ⟨n⟩ of the design of chapter 13 rises by <!--v:rise_R25_held-->68 ± 6<!--/v--> percent at its settings. Its two repumpers both depend on the returned beam, as the cause below shows.

With every setting optimized at each R the clock pair still depends on the returned light (Fig. 16.2a). ⟨n⟩ rises from <!--v:again_d2_clock_0.5-->0.015<!--/v--> at R = 0.5 to <!--v:again_d2_clock_0.25-->0.019<!--/v--> at R = 0.25 and <!--v:again_d2_clock_0.08-->0.038<!--/v--> at R = 0.08. With the settings of R = 0.5 held as in the figure it would reach <!--v:kept_d2_clock_0.25-->0.039<!--/v--> and <!--v:kept_d2_clock_0.08-->0.14<!--/v-->. With the frequencies of the tones left as they are, 10 percent less returned power already raises it by a factor of <!--v:returned_held-->1.8<!--/v--> ([chapter 24](../24_tolerances/README.md#tuning-parameters-of-the-light)).

The change has little effect on the stretched pair of the same line. It has <!--v:again_d2_stretched_0.5-->0.0067<!--/v--> at R = 0.5 and <!--v:again_d2_stretched_0.08-->0.0082<!--/v--> at R = 0.08. That of the clock pair of the D1 line rises from <!--v:again_d1_clock_0.5-->0.021<!--/v--> to <!--v:again_d1_clock_0.08-->0.031<!--/v-->. A fiber that returns little light therefore favors the stretched pair. It can also take an AOM for each tone, which needs no returned light ([chapter 32](../32_free_tones/README.md)).

![The cloud of the design at low returned light, with one repumper at a time at its power for the design](images/fig3_cause.png)

*__Fig. 16.3. Effect of weak returned light.__ ⟨n⟩ of the D2 design at R = <!--v:cause_R-->0.15<!--/v--> and at its settings. One of the two repumpers, or both, then have the power of R = 0.5.*

Two tones change when R falls. The EOM must put more light into the F = 1 repumper for the same probe, and the F = 2 repumper returns with less. Fig. 16.3 restores one at a time. ⟨n⟩ falls from <!--v:cause_all-->0.073<!--/v--> to <!--v:cause_1-->0.046<!--/v--> with the F = 1 repumper of the design and to <!--v:cause_2-->0.047<!--/v--> with its F = 2 repumper. With both it is <!--v:cause_both-->0.026<!--/v-->, that of the design. The two share the rise about equally.

## The power of the lattice

![The mean axial occupation and the loss of three clouds against the power of the lattice beams](images/fig4_lattice.png)

*__Fig. 16.4. The clouds against the power of each lattice beam,__ in the light of an EOM at R = 0.5. (a) ⟨n⟩ between 7 and 10 ms and (b) the atoms lost. Every setting is optimized at each power ([chapter 28](../28_lattice_map/README.md)).*

A deeper lattice keeps the atoms. The clock pair of the D2 line loses <!--v:gone_d2_clock_0.25-->9.5<!--/v--> percent of them at 0.25 W per beam, <!--v:gone_d2_clock_0.5-->2.3<!--/v--> percent at 0.5 W and <!--v:gone_d2_clock_1-->0.2<!--/v--> percent at 1 W (Fig. 16.4b). With the light and the field optimized at each power ⟨n⟩ of this pair stays between <!--v:power_d2_clock_0.25-->0.018<!--/v--> and <!--v:power_d2_clock_2-->0.015<!--/v--> from 0.25 to 2 W (Fig. 16.4a). In the deepest lattices the best field is about 11 G. It undoes the mixing of the excited sublevels by the tensor light shift ([chapter 28](../28_lattice_map/README.md#the-tensor-light-shift)). ⟨n⟩ of the other two clouds is lowest in the deepest lattice.

The light has to be set for the depth. At 1 W per beam the design of chapter 13 reaches <!--v:held_d2_tone_P1-->0.085<!--/v--> with its settings. The tensor light shift of 5P<sub>3/2</sub> causes most of this rise. It grows with the depth and mixes excited sublevels whose m′ differ by two, which are close to each other at the clock field. At 1 W and at the clock field the whole shift gives <!--v:tensor_full-->0.065<!--/v-->, and its diagonal part alone <!--v:tensor_diagonal-->0.031<!--/v-->, as in the design at 0.5 W. Light optimized at 1 W lowers ⟨n⟩ of the clock pair to <!--v:power_d2_clock_1-->0.015<!--/v-->.

A lattice of 0.5 W per beam therefore serves the D2 line. It loses few atoms, and more power lowers ⟨n⟩ of the clock pair no further.

## Lower lattice power after the capture

![The mean occupation and the share of the captured atoms against the power of the lattice during the cooling](images/fig5_lowered.png)

*__Fig. 16.5. The clock pair of the D2 line in a lattice lowered after the capture__ at 0.5 W per beam. The power falls within 3 ms before the cooling, whose light is optimized for each power. (a) ⟨n⟩ of the atoms still trapped. (b) The atoms that stay after the ramp and those that end in the axial ground level, as shares of the captured atoms.*

An experiment can capture the atoms in one lattice and cool them in another. It captures and carries the atoms at 0.5 W and then lowers both beams, each with the acousto-optic modulator that it already passes ([apparatus](../../docs/APPARATUS.md#optical-lattice-and-atom-loading)). During a ramp of 3 ms each atom keeps its axial level, and the cloud expands and cools across the core.

This does not lower ⟨n⟩ (Fig. 16.5a). At 0.25 W ⟨n⟩ is <!--v:low_default_0.25-->0.016<!--/v--> for atoms at 200/30 µK, against <!--v:low_default_0.5-->0.015<!--/v--> at 0.5 W. From 100/15 µK, close to the temperatures after the transport ([chapter 20](../20_transport/README.md)), it is <!--v:low_colder_0.25-->0.016<!--/v--> against <!--v:low_colder_0.5-->0.014<!--/v-->. Of the captured atoms <!--v:stay_default_0.25-->69<!--/v--> and <!--v:stay_colder_0.25-->89<!--/v--> percent stay after the ramp to 0.25 W (Fig. 16.5b). In the axial ground level remain <!--v:ends_default_0.25-->65<!--/v--> and <!--v:ends_colder_0.25-->86<!--/v--> percent, against <!--v:ends_default_0.5-->97<!--/v--> and <!--v:ends_colder_0.5-->98<!--/v--> percent without the ramp. The lattice of the capture is therefore also that of the cooling.

The numerical checks are in the [validation](VALIDATION.md), and the searches in the [appendix](APPENDIX.md).
