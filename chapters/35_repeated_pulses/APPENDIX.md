# Appendix 35. The apparatus and the analysis

<!-- begin nav -->
[← 34. Two and three cooling channels](../34_cooling_channels/README.md) · [35. Raman thermometry by repeated pulses](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [36. Raman sideband cooling of the same cloud →](../36_raman_cooling/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The apparatus](#a-the-apparatus) · [B. The analysis](#b-the-analysis) · [C. The choice of the train](#c-the-choice-of-the-train) · [D. One measurement](#d-one-measurement)
<!-- end contents -->

## A. The apparatus

Each apparatus has the properties of Table 35.1, drawn from a scrambled Sobol sequence. The tones keep the light shifts and the detunings of the design, since a laboratory sets them again to the lines that it finds. The clouds hold about 1,500 atoms.

*__Table 35.1. The properties of an apparatus.__ A uniform property is given by its range and a normal one by its mean and its standard deviation.*

| Property | Distribution |
|---|---|
| returned power over the forward one, R | uniform from 0.2 to 0.5 |
| extinction ratio of every beam | uniform from 18 to 35 dB, with any orientation of the ellipse |
| power of each lattice beam | 0.50 W ± 8 percent |
| radius of the guided mode | uniform from 18.2 to 19.8 µm |
| radial temperature of the start | uniform from 120 to 280 µK, the axial one 0.15 times as high |
| error of the field during the cooling | 0 ± 50 mG for the clock pair, 0 ± 5 mG for the stretched pair |
| power of the cooling light, clock pair | 1 ± 0.1 times the one of the design |
| Rabi frequency of the Raman beams | 1 ± 0.1 times 120 kHz |
| error of the Raman transition | 0 ± 7 kHz, which 5 mG give |

The atoms then undergo the collection of [chapter 30](../30_thermometry_claims/README.md#the-sequence-of-one-run). The trains act on the moving atoms. The atoms in n = 0 pass once, and the 250 atoms that hold most of the excited population pass six times, each time from another point of their orbits. The single pulse of the sideband ratio acts on atoms at the distances that the cloud has after the cooling.

## B. The analysis

Both readings are corrected by one number, the median of the true value over the reading. The number for each apparatus comes from the other 31 of its design, so that no measurement uses its own cloud. The uncertainty joins two parts in quadrature. The first is the counting noise, for binomial counts. The second is half of the interval that holds 68 percent of the ratios.

The sideband ratio takes twenty points of the spectrum, and each has a twentieth of the atoms. The train takes 60 percent of the atoms on the red sidebands, 35 percent far from every line and 5 percent on the carrier.

## C. The choice of the train

Three detunings 60 kHz apart cover the red sideband from 93 to 301 kHz, since an atom at the edge comes closer to the axis on its orbit. The pulses have the shape of the Blackman window, whose spectrum falls fast enough to leave the carrier alone. At rest an atom in n = 0 has a probability below 10⁻⁵ to leave in one pulse.

The light of the shelving lies <!--v:shelve_from-->25<!--/v--> MHz below the line on the axis. The lattice moves this line by 35 MHz between the axis and the wall of the core, and light on resonance on the axis would miss the outer atoms.

## D. One measurement

The control system of [chapter 30](../30_thermometry_claims/README.md#the-sequence-of-one-run) gives the train with the outputs of Table 35.2. The three kinds of runs differ in the frequency word alone, so that everything else drifts alike in all of them.

*__Table 35.2. The outputs during the train.__*

| Output | Values | Update |
|---|---|---|
| amplitude of both Raman beams | Blackman shape of <!--v:pulse_us-->36<!--/v--> µs with a peak Rabi frequency of <!--v:rabi-->120<!--/v--> kHz | every 1 µs |
| frequency of one Raman beam, below the carrier | 280, 220 and 160 kHz (red), 0 (carrier) or 1 MHz (far) | within the shelving |
| σ⁺ light on F = 2 → F′ = 3 | on for <!--v:shelve_us-->2<!--/v--> µs after each pulse and for 50 µs in each count | 0.1 µs |
| σ⁺ light on F = 1 → F′ = 2 | on between the two counts | 1 µs |
| gate of the photon counter | open in the two counts | 1 µs |

The measurement takes these steps.

1. A microwave or Raman spectrum of |1,−1⟩ → |2,−1⟩ gives the carrier. The field then stays as it is.
2. Rabi oscillations on the carrier give the powers for the peak Rabi frequency.
3. A train on the carrier with 1 to 20 cycles tests the shelving. Its count has to reach <!--v:carrier-->94<!--/v--> percent and to stay there.
4. A train on the red sidebands with 12 to 20 cycles tests the readout of cooled atoms. Its count has to stay within the counting noise, also with 20 percent more or less Raman light.
5. Runs of the three kinds alternate, in the numbers of Appendix B. Equation (35.1) gives P(n ≥ 1).
6. The same runs without the cooling give P(n ≥ 1) of the start, and the numbers of atoms with and without the cooling give its loss.
