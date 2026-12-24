# 16. Returned light and lattice power

<!-- begin nav -->
[← 15. Raman thermometry](../15_raman_thermometry/README.md) · [All chapters](../../README.md#chapters) · [Index](../../docs/INDEX.md) · [17. A stretched pair in a tilted field →](../17_stretched_pair/README.md)
<!-- end nav -->

Two powers were held fixed in the chapters before. The fraction R = 0.5 of the forward light returns to the atoms, and each lattice beam carries P = 0.5 W in the fiber. Neither has been measured with atoms in the core. This chapter changes each of them over a factor of six to eight and searches the settings again at every value.

The design to build now needs its returned light. ⟨n⟩ rises from <!--v:n_d2_tone_R0.5-->0.028<!--/v--> at R = 0.5 to <!--v:n_d2_tone_R0.15-->0.053<!--/v--> at R = 0.15. Without a pump the D1 line changes less, from <!--v:n_d1_R0.5-->0.019<!--/v--> to <!--v:n_d1_R0.15-->0.022<!--/v-->. A deeper lattice keeps more atoms. It lowers ⟨n⟩ on the D1 line and raises it in the design to build now. That design cools further in a lattice that captures the atoms at 0.5 W per beam and then falls to 0.25 W.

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

![The mean axial occupation and the loss of three clouds against the returned fraction](images/fig2_light.png)

*__Fig. 16.2. The clouds against the returned light.__ (a) ⟨n⟩ between 7 and 10 ms and (b) the atoms lost. Filled markers have the settings searched again at each R. Open markers keep those of the design, with the index of the EOM adjusted to the same probe.*

With half of the returned light ⟨n⟩ of the design to build now rises by <!--v:rise_R25_held-->68 ± 6<!--/v--> percent at its settings and by <!--v:rise_R25-->41 ± 5<!--/v--> percent after a new search, to <!--v:n_d2_tone_R0.25-->0.039<!--/v-->. At R = 0.15 it reaches <!--v:n_d2_tone_R0.15-->0.053<!--/v-->, four times below the value measured with Raman sideband cooling in a fiber. Without a pump the D1 line stays at <!--v:n_d1_R0.25-->0.020<!--/v--> at R = 0.25 and rises to <!--v:n_d1_R0.15-->0.022<!--/v--> at R = 0.15.

![The cloud of the design at low returned light, with one repumper at a time at its power for the design](images/fig3_cause.png)

*__Fig. 16.3. What the weak returned light changes.__ ⟨n⟩ of the D2 design at R = <!--v:cause_R-->0.15<!--/v--> and at its settings. One of the two repumpers, or both, then have the power of R = 0.5.*

Two tones change when R falls. The EOM must put more light into the F = 1 repumper for the same probe, and the F = 2 repumper returns with less. Fig. 16.3 restores one at a time. ⟨n⟩ falls from <!--v:cause_all-->0.073<!--/v--> to <!--v:cause_1-->0.046<!--/v--> with the F = 1 repumper of the design and to <!--v:cause_2-->0.047<!--/v--> with its F = 2 repumper. With both it is <!--v:cause_both-->0.026<!--/v-->, that of the design. The two share the rise about equally.

## The power of the lattice

![The mean axial occupation and the loss of three clouds against the power of the lattice beams](images/fig4_lattice.png)

*__Fig. 16.4. The clouds against the power of each lattice beam.__ As Fig. 16.2.*

A deeper lattice keeps the atoms. The design to build now loses <!--v:lost_d2_tone_P0.25-->9.4<!--/v--> percent of them at 0.25 W per beam, <!--v:lost_d2_tone_P0.5-->2.9<!--/v--> percent at 0.5 W and <!--v:lost_d2_tone_P1-->0.5<!--/v--> percent at 1 W (Fig. 16.4b). Its ⟨n⟩ rises with the depth, from <!--v:n_d2_tone_P0.25-->0.020<!--/v--> at 0.25 W to <!--v:n_d2_tone_P0.5-->0.028<!--/v--> at 0.5 W and <!--v:n_d2_tone_P1-->0.043<!--/v--> at 1 W.

The tensor light shift of 5P<sub>3/2</sub> causes this rise. It grows with the depth and mixes excited sublevels whose m′ differ by two, which are close to each other at the clock field. At 1 W and at the clock field the whole shift gives <!--v:tensor_full-->0.065<!--/v-->, and its diagonal part alone <!--v:tensor_diagonal-->0.031<!--/v-->, as in the design. A stronger field separates the sublevels, and the search at 1 W ends at <!--v:whole_B-->6.2<!--/v--> G. At 2 W ⟨n⟩ is <!--v:n_d2_tone_P2-->0.20<!--/v--> with searched settings, and <!--v:held_d2_tone_P2-->0.44<!--/v--> with those of the design.

The excited level of the D1 line has no tensor light shift. Its cloud without a pump cools further in a deeper lattice, from <!--v:n_d1_P0.25-->0.029<!--/v--> at 0.25 W to <!--v:n_d1_P2-->0.014<!--/v--> at 2 W.

A lattice of 0.5 W per beam is therefore a compromise for the design to build now. It loses few atoms, and its ⟨n⟩ is above that of 0.25 W. The [last section](#a-lattice-lowered-after-the-capture) uses both powers in one run.

## The searched settings

With less returned light one setting of the D2 cloud moves far, the two-photon detuning δ_eff (Fig. 16.5d). It falls from <!--v:deff_d2_tone_0-->+4<!--/v--> kHz at R = 0.5 to <!--v:deff_d2_tone_R0.08-->−45<!--/v--> kHz at R = 0.08. The detuning Δ and the ratio of the Rabi frequencies stay within one step of the search. Without a pump the D1 line keeps its settings, so that a change of R asks for no new calibration there.

Up to 1 W a deeper lattice asks for a larger Δ (Fig. 16.5e). On the D2 line it grows from <!--v:Delta_d2_tone_P0.25-->44<!--/v--> MHz at 0.25 W to <!--v:Delta_d2_tone_P1-->76<!--/v--> MHz at 1 W. At 2 W this cloud has another optimum, with a smaller Δ and a weaker probe. On the D1 line Δ grows from <!--v:Delta_d1_P0.25-->31<!--/v--> MHz at 0.25 W to <!--v:Delta_d1_P2-->43<!--/v--> MHz at 2 W.

![The searched settings against the returned fraction and against the lattice power](images/fig5_settings.png)

*__Fig. 16.5. The settings of the three clouds.__ (a to d) Against R and (e to h) against P. Each row shows the detuning Δ of the control and the ratio of the two Rabi frequencies. It then shows the offset ε of the narrow resonance from the red sideband on the axis and the two-photon detuning δ_eff.*

## A lattice lowered after the capture

![The mean occupation and the share of the captured atoms against the power of the lattice during the cooling](images/fig6_lowered.png)

*__Fig. 16.6. The design to build now in a lattice lowered after the capture__ at 0.5 W per beam. The power falls within 3 ms before the cooling. (a) ⟨n⟩ of the atoms still trapped. (b) The atoms that stay after the ramp and those that end in the axial ground level, as shares of the captured atoms.*

A shallower lattice cools this cloud further and captures fewer atoms. An experiment can separate the two. It captures and carries the atoms at 0.5 W and then lowers both beams, each with the acousto-optic modulator that it already passes ([apparatus](../../docs/APPARATUS.md#optical-lattice-and-atom-loading)). During a ramp of 3 ms each atom keeps its axial level, and the cloud expands and cools across the core.

At 0.25 W ⟨n⟩ falls from <!--v:low_default_0.5-->0.026<!--/v--> to <!--v:low_default_0.25-->0.020<!--/v--> for atoms at 200/30 µK. From 100/15 µK, close to the temperatures after the transport ([chapter 20](../20_transport/README.md)), it falls from <!--v:low_colder_0.5-->0.028<!--/v--> to <!--v:low_colder_0.25-->0.020<!--/v-->. Of the captured atoms <!--v:stay_default_0.25-->69<!--/v--> and <!--v:stay_colder_0.25-->89<!--/v--> percent stay after the ramp (Fig. 16.6b). In the axial ground level end <!--v:ends_default_0.25-->65<!--/v--> and <!--v:ends_colder_0.25-->87<!--/v--> percent, against <!--v:ends_default_0.5-->95<!--/v--> and <!--v:ends_colder_0.5-->97<!--/v--> percent without the ramp. The lower occupation thus costs a part of the atoms and no further hardware.

The numerical checks are in the [validation](VALIDATION.md), and the searches in the [appendix](APPENDIX.md).
