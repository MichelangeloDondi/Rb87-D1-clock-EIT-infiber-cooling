# Appendix 37. The conditions of the comparison

<!-- begin nav -->
[← 36. Raman sideband cooling of the same cloud](../36_raman_cooling/README.md) · [37. Cooling schemes under equal conditions](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [38. Time-dependent cooling light →](../38_changing_light/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The conditions](#a-the-conditions) · [B. Pulses after EIT cooling](#b-pulses-after-eit-cooling) · [C. The noise of the lattice](#c-the-noise-of-the-lattice) · [D. The laboratories](#d-the-laboratories)
<!-- end contents -->

## A. The conditions

Every scheme starts from the same thermal cloud on bound orbits, at 100/15, 200/30 or 400/60 µK, in the lattice of the study. ⟨n⟩ is the mean over the trapped atoms from 7 to 10 ms. For the pulses it is the mean over the cycles that end in this time, and the losses are those at the end of the first cycle that ends at or after 10 ms.

- An extinction ratio X gives every beam the opposite circular polarization with the share 10^(−X/10) of its power. For the EIT schemes ⟨n⟩ is the mean over two phases of the ellipse, since both components of a tone are coherent. The pumping light of the pulses keeps no such coherence.
- The two Raman beams are ellipses in impure light and lose twice this share of their Rabi frequency. Their circular parts shift |1,−1⟩ against |2,−1⟩, and the frequency of the beams follows this shift on the axis. ⟨n⟩ is the mean over the two senses of the ellipse, with the rms circular part of two beams whose ellipses have any phase.
- A scatter of the field from run to run is a Gaussian distribution of errors, and ⟨n⟩ is the mean over its five nodes. The tones keep their frequencies and powers in every run.
- The settings of a scheme are optimized for the mean over these parts. The estimates of chapters [32](../32_free_tones/APPENDIX.md#a-the-estimate) and [36](../36_raman_cooling/APPENDIX.md#c-the-search) lead the searches, and moving clouds give the values. For EIT cooling a second search starts from the lowest of the settings of all conditions ([chapter 32](../32_free_tones/APPENDIX.md#b-the-search)).
- With several atoms in a site the estimates hold the collisions of an atom in n = 0, with the rate and the axial levels of the [validation](VALIDATION.md#c-the-collisions). The clouds hold all collisions.

The pulses on |1,0⟩ and the clock pair of EIT cooling move by less than 0.4 kHz with 100 mG, except for the clock pair at 23 G, which moves by 1.7 kHz. Their clouds are computed in a steady field and stand for every scatter. A test follows them with a scatter of 100 mG at these settings, in pure light and at 10 dB. The largest change of ⟨n⟩ is <!--v:steady_zero-->+4 ± 4<!--/v--> percent for the pulses on |1,0⟩ and <!--v:steady_clock-->+2 ± 1<!--/v--> percent for the clock pair.

## B. Pulses after EIT cooling

![The mean occupation when Raman pulses follow EIT cooling of 3 and of 10 ms](images/figa1_after.png)

*__Fig. A37.1. Raman pulses on |1,−1⟩ after EIT cooling__ with (a) the light of the design of [chapter 13](../13_second_drive/README.md) and (b) free tones, from 200/30 µK.*

The cloud at the end of the EIT cooling gives the population of each axial level for every trajectory. The pulses act on the same atoms from the levels n = 0 to 5, each in a simulation of its own. ⟨n⟩ after the pulses is the sum over these levels with their populations. The atoms outside the dark state are counted with their axial level.

After 10 ms in the light of the design of chapter 13 0.2 ms of pulses lower ⟨n⟩ from <!--v:after0_eom_10-->0.025<!--/v--> to <!--v:after02_eom_10-->0.0020<!--/v--> (Fig. A37.1a). After 3 ms they need 1 ms to reach <!--v:after1_eom_3-->0.0024<!--/v-->. With free tones the pulses start from a lower ⟨n⟩ and end at the same value.

## C. The noise of the lattice

The noise of the depth adds the first term of Eq. (A1) of [chapter 15](../15_raman_thermometry/APPENDIX.md#a-lattice-noise-and-parametric-heating) to both estimates. It moves an atom by two axial levels with the rates

```math
R_{n \to n+2} = \frac{\Gamma}{8} (n+1)(n+2), \qquad R_{n \to n-2} = \frac{\Gamma}{8} n(n-1), \qquad \Gamma = \pi^2 \nu^2 S(2\nu), \qquad (\text{A}37.1)
```

so that ⟨n⟩ grows by Γ(⟨n⟩ + 1/2).

The relative phase φ of the two lattice beams shakes the lattice by φ/2k_t along the fiber. With the phase noise L in rad²/Hz at the axial frequency an atom moves by one level with the rates

```math
R_{n \to n+1} = \Gamma_\varphi (n+1), \qquad R_{n \to n-1} = \Gamma_\varphi n, \qquad \Gamma_\varphi = \frac{\omega_z^3 L}{16 \omega_\mathrm{r}}, \qquad (\text{A}37.2)
```

with ω_r the recoil frequency of a lattice photon. ⟨n⟩ then grows by Γ_φ. At −130 dBc/Hz this is 3 quanta per second. Off the axis Γ falls with p(r) and Γ_φ with its power 3/2. The values of the page are those of the clouds plus the rise of the estimate.

## D. The laboratories

Each of the <!--v:laboratories-->64<!--/v--> laboratories has the errors of Table 37.1, drawn from a scrambled Sobol sequence. In Fig. 37.5b the first four are twice as large. The power of the shifting tone of [chapter 34](../34_cooling_channels/README.md#light-shift-by-a-further-tone) has an error of its own. The circular lattice light of [chapter 39](../39_circular_lattice/README.md) keeps its polarization.

*__Table 37.1. The errors of a laboratory.__ A normal error is given by its standard deviation.*

| Property | Error |
|---|---|
| each power of the light, one by one | normal, 5 percent |
| power of the lattice | normal, 5 percent |
| field | normal, 10 mG |
| radius of the guided mode | uniform from 18.2 to 19.8 µm |
| radial temperature of the start | uniform from 120 to 280 µK, the axial one 0.15 times as high |
| extinction ratio of every beam | uniform from 18 to 35 dB, with any phase of the ellipse |
| noise of the lattice depth near 600 kHz | uniform from −120 to −105 dB/Hz |
| phase noise between the lattice beams near 300 kHz | uniform from −145 to −125 dBc/Hz |
| resonant photons of the Raman laser in 10 ms | 0.05 to 1 for each atom, uniform in the logarithm |
| phase noise of the Raman beams, 200 to 600 kHz | uniform from −110 to −90 dBc/Hz |

The phase noise L transfers an atom on the carrier and on the sidebands, with the recoil of both beams. In one pulse of the Rabi frequency Ω(t) this happens with the probability

```math
P = \frac{L}{4} \int \Omega(t)^2 \mathrm{d}t, \qquad (\text{A}37.3)
```

with L in rad²/Hz, the same from 200 to 600 kHz from the detuning of the pulse. The photons of the Raman beams are in every cloud and in every estimate of this chapter.
