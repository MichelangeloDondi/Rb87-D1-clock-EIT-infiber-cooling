# Appendix 38. The programs and their search

<!-- begin nav -->
[← 37. Cooling schemes under equal conditions](../37_best_scheme/README.md) · [38. Time-dependent cooling light](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [39. Circularly polarized lattice →](../39_circular_lattice/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The light of each interval](#a-the-light-of-each-interval) · [B. The search](#b-the-search) · [C. The settings that have to change](#c-the-settings-that-have-to-change) · [D. Programs of a few parameters](#d-programs-of-a-few-parameters) · [E. The frequency of the AOM behind the fiber](#e-the-frequency-of-the-aom-behind-the-fiber) · [References](#references)
<!-- end contents -->

## A. The light of each interval

The program of Eq. (38.1) enters both models as constant light in each of eight intervals (`core/ramps.py`). They end after 0.2, 0.5, 0.9, 1.5, 2.3, 3.5, 5 and 10 ms. In the interval from t₁ to t₂ the settings stand at

```math
\mathbf{x}_{12} = \mathbf{x} + \mathbf{a} \frac{\tau}{t_2 - t_1}\left(e^{-t_1/\tau} - e^{-t_2/\tau}\right), \qquad (\text{A}38.1)
```

the mean of the program over the interval. The estimate of [chapter 32](../32_free_tones/APPENDIX.md#a-the-estimate) follows its two chains of axial levels through the intervals. The dark state changes with the ratio of the two Rabi frequencies. An atom in the dark state with the mixing angle θ₁ is in that with θ₂ with the probability cos²(θ₂ − θ₁). The rest goes to the chain of the atoms outside.

The clouds keep the amplitudes of each atom through the change, since the phases of the tones continue. They take the generators of the next interval at its first time step.

## B. The search

Each search begins from the best constant light and from a change **a** of zero. A round draws 24 settings of x, a and log τ from a normal distribution and moves its mean and its shape toward the better half [1]. The search from 400/60 and from 100/15 µK begins from the program found at 200/30 µK.

A second search with constant light has the same box about the same start and the same number of rounds. The gain of a program is taken against its result. For the stretched pair this search lowers the estimate from <!--v:known_stretched-->0.0040<!--/v--> to <!--v:again_stretched-->0.0039<!--/v-->, and for the clock pair from <!--v:known_clock-->0.010<!--/v--> to <!--v:again_clock-->0.0098<!--/v-->.

## C. The settings that have to change

*__Table 38.1. The estimate with one setting held__ at its last value during the program, over that of the whole program.*

<!-- begin frozen -->
| Setting held | stretched pair, 200/30 µK | stretched pair, 400/60 µK | clock pair, 200/30 µK | clock pair, 400/60 µK |
|---|---|---|---|---|
| detuning Δ of the pair | 1.2 | 1.9 | 1.0 | 1.1 |
| ratio of the two Rabi frequencies | 1.4 | 3.1 | 1.0 | 1.7 |
| offset ε of the narrow resonance | 1.0 | 1.0 | 1.0 | 1.2 |
| two-photon detuning | 1.4 | 2.9 | 1.0 | 1.1 |
| detuning of the pump on F = 1 | 1.0 | 1.0 | 1.0 | 1.0 |
| power of the pump on F = 1 | 1.0 | 1.0 | 1.0 | 1.6 |
| detuning of the repumper on F = 2 | 1.0 | 1.0 | 1.0 | 1.0 |
| power of the repumper on F = 2 | 1.0 | 1.0 | 3.4 | 44.4 |
<!-- end frozen -->

In the clock pair one setting carries the program, the power of the repumper on F = 2, which grows with the time. With its last value from the start ⟨n⟩ is <!--v:hold_repumper_clock-->3.4<!--/v--> times larger, and <!--v:hold_repumper_clock_hot-->44<!--/v--> times from 400/60 µK. The light of the end is too slow for the hot atoms of the first milliseconds (Fig. 38.2b).

In the stretched pair three settings share the gain. They are the detuning, the ratio of the two Rabi frequencies and the two-photon detuning. Each of them held at its last value raises ⟨n⟩ by <!--v:hold_stretched-->22 to 36<!--/v--> percent. The field gains nothing from a change in either pair.

## D. Programs of a few parameters

The settings of Eq. (38.1) keep the light in two-photon resonance while the light shifts change. A laboratory moves powers and frequencies. The programs of Fig. 38.4 therefore change the parameters of the laboratory, as

```math
P_t(t) = P_t \exp\left(p_t e^{-t/\tau}\right), \qquad f_t(t) = f_t + s_t e^{-t/\tau}, \qquad (\text{A}38.2)
```

with the power P_t and the frequency f_t of the tone t. A change of the laser moves the frequency of every tone. The frequency of the probe also follows on its own in every program, by the few tens of kilohertz that keep the resonance.

## E. The frequency of the AOM behind the fiber

The search with constant light also ran for the light of one EOM, from the settings of [chapter 13](../13_second_drive/README.md). It ends at ⟨n⟩ = <!--v:c_modulators_default-->0.018<!--/v--> in the moving cloud, against 0.028 at those settings. The light still comes from one laser, one EOM and one AOM. The first drive of the EOM has <!--v:mod_eom-->7075.5<!--/v--> MHz at a depth of <!--v:mod_beta-->0.349<!--/v--> rad, and the second one <!--v:mod_second-->6609.1<!--/v--> MHz at <!--v:mod_beta2-->0.091<!--/v--> rad. The AOM shifts the returned light by <!--v:mod_aom-->240.9<!--/v--> MHz in two passes, in place of 198.2 MHz.

The gain is that of the four tones that the scheme needs. With these alone the estimate falls from <!--v:mod_four_old-->0.017<!--/v--> to <!--v:mod_four-->0.012<!--/v-->, so that the idle lines of the EOM do not make the difference.

![The estimate of the mean axial occupation against the frequency of the modulator of the returned light, in pure light and at 10 dB](images/figA1_aom.png)

*__Fig. A38.1. The frequency of the AOM.__ ⟨n⟩ in the estimate against the frequency of the AOM in double pass, with every other setting optimized at each point. The dashed line at 99 MHz marks the design of chapter 13.*

The frequency of the AOM gives the gain (Fig. A38.1). At 100 MHz the search of every other setting ends at <!--v:aom_100_pure-->0.022<!--/v--> in pure light and at <!--v:aom_100_10-->0.096<!--/v--> at an extinction ratio of 10 dB. The lowest estimates are <!--v:aom_n_pure-->0.014<!--/v--> and <!--v:aom_n_10-->0.057<!--/v-->, both at <!--v:aom_best_pure-->138<!--/v--> MHz. In pure light the estimate stays within 30 percent of the minimum from <!--v:aom_from_pure-->125<!--/v--> to <!--v:aom_to_pure-->150<!--/v--> MHz, so that an AOM with a center near 130 MHz serves every purity. Between 100 and 125 MHz the model has no estimate. The pump and the repumper there come close to a two-photon resonance of their own, which the model leaves out.

The tolerances stay. An error of up to a gauss raises the estimate by at most <!--v:mod_err-->4<!--/v--> percent. With less returned light it is at least <!--v:mod_less-->32<!--/v--> percent lower than at the settings of chapter 13. The chapters that follow one effect at a time keep those settings and call them the design of chapter 13. A comparison of two configurations holds only when both are optimized alike. [Chapter 14](../14_polarization/README.md#every-configuration-optimized-alike) gives such values for every configuration and purity, and [chapter 28](../28_lattice_map/README.md#the-light-optimized-in-each-lattice) for other lattices.

## References

1. N. Hansen and A. Ostermeier, Evol. Comput. **9**, 159 (2001).
