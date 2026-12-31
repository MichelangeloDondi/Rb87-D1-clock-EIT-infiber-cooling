# 35. Raman thermometry by repeated pulses

<!-- begin nav -->
[← 34. Two and three cooling channels](../34_cooling_channels/README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [36. Raman sideband cooling of the same cloud →](../36_raman_cooling/README.md)
<!-- end nav -->

The Raman pulse of [chapter 15](../15_raman_thermometry/README.md) transfers the atoms near the axis more completely than the others, and these have a lower ⟨n⟩. Its reading has to be multiplied by a factor from the model of the cooling ([chapter 30](../30_thermometry_claims/README.md)). This chapter repeats the pulses until nearly every atom above the axial ground level has changed its hyperfine level. The count of these atoms then depends neither on the distance from the axis nor on the axial level.

The ratio of the sidebands also gives an ⟨n⟩ that is too low when the levels are not in thermal equilibrium [1]. In a trapped ion delayed Raman pulses remove one quantum from any level and give the population of the ground level [2]. In optical tweezers the atoms left in excited levels are detected apart from the others [3]. The train does the same for atoms that move across the light of the pulses.

The train counts <!--v:up_low-->93<!--/v--> to <!--v:up_high-->95<!--/v--> percent of the atoms in the levels n = 1 to 3 and <!--v:stay-->0.06<!--/v--> percent of those in n = 0. A count of all the atoms has the same upper limit, so that it divides out. The train gives the share P(n ≥ 1) of the atoms above the ground level within <!--v:relative_train_p1_clock-->3<!--/v--> percent, without a model of the cooling. With 10⁵ atoms it gives ⟨n⟩ of the design of [chapter 13](../13_second_drive/README.md) within <!--v:error_train_n_clock_100000-->6<!--/v--> percent, where the ratio of the sidebands reaches <!--v:error_spectrum_n_clock_100000-->15<!--/v--> percent.

## The train

![The outputs of the control system during one run with the train, and one cycle of it](images/fig1_sequence.png)

*__Fig. 35.1. The train of Raman pulses.__ (a) The outputs after the cooling, whose first 9.6 ms are cut. (b) One cycle. The three pulses have the detunings of the labels from the carrier, and σ⁺ light on F = 2 → F′ = 3 follows each of them.*

One cycle holds three Raman pulses on the red sidebands, <!--v:pulse_us-->36<!--/v--> µs each, at 280, 220 and 160 kHz below the carrier (Fig. 35.1b). The local axial frequency falls from 301 kHz on the axis to 93 kHz at the edge, and every atom crosses these detunings on its orbit. A pulse takes an atom from |1,−1⟩, n to |2,−1⟩, n − 1. An atom in n = 0 has no red sideband and stays.

After each pulse σ⁺ light on F = 2 → F′ = 3 acts for <!--v:shelve_us-->2<!--/v--> µs. It pumps the transferred atom toward |2,+2⟩, out of reach of the next pulse. Until the count such an atom scatters <!--v:photons-->60<!--/v--> photons, which heat it by <!--v:heat-->20<!--/v--> µK in a trap of <!--v:depth-->540<!--/v--> µK. After sixteen cycles, <!--v:train_ms-->1.8<!--/v--> ms, the first count gives the atoms in F = 2. The second one follows light on F = 1 → F′ = 2 and gives all of them (Fig. 35.1a).

![The atoms of each axial level that the train counts, against the number of cycles and against the distance from the axis](images/fig2_train.png)

*__Fig. 35.2. Share of the atoms counted by the train.__ (a) The share of the atoms that started in each axial level against the number of cycles, with the atoms that the Raman beams scatter into F = 2. The vertical line marks the train of the measurement. (b) The same after sixteen cycles against the distance from the axis at the start. The dashed line is a single pulse, relative to its value on the axis.*

The first cycle takes <!--v:first-->41<!--/v--> percent of the atoms in n = 1, and the following cycles the others (Fig. 35.2a). A single pulse counts an atom at 15 µm only a quarter as often as one on the axis, since its Rabi frequency follows the mode. The train counts both alike (Fig. 35.2b). It also tolerates errors of the pulses. With 20 percent more or less Raman light, or with a carrier that is wrong by 14 kHz, the count of n = 1 changes by at most <!--v:wrong-->1<!--/v--> percent.

Two effects limit the train. The lattice light mixes the sublevels of 5P₃/₂. A photon can therefore take a shelved atom back to |2,−1⟩, and the next pulse returns it to |1,−1⟩. Without this mixing the train would count <!--v:unmixed-->99<!--/v--> percent. The Raman beams also scatter <!--v:scattered-->3.6<!--/v--> atoms in a thousand into F = 2.

## The three kinds of runs

The measurement needs three kinds of runs with the same train. In the first the pulses are on the red sidebands, in the second far from every line, and in the third on the carrier. The second gives the background, which holds the scattering and the atoms left in F = 2. The third counts the atoms of every level. It has the same limit from the mixing, <!--v:carrier-->94<!--/v--> percent, which divides out. With the counts S per atom

```math
P(n \geq 1) = \frac{S_\mathrm{red} - S_\mathrm{far}}{S_\mathrm{carrier} - S_\mathrm{far}}. \qquad (35.1)
```

The mean occupation is a sum of such shares,

```math
\langle n \rangle = \sum_{k \geq 1} P(n \geq k) = m P(n \geq 1). \qquad (35.2)
```

After the cooling most of the excited atoms are in n = 1, so that the factor m lies near one. For a thermal distribution it is 1 + ⟨n⟩. The hot atoms at the edge raise it.

## Apparatus with unknown properties

![The true value over the reading of the sideband ratio and of the repeated pulses, for every simulated apparatus](images/fig3_apparatus.png)

*__Fig. 35.3. The two measurements in 64 apparatus__ whose properties are drawn at random. Each symbol is one apparatus. (a) ⟨n⟩ over the reading of the sideband ratio. (b) ⟨n⟩ and (c) P(n ≥ 1) over the count of the train. The bands hold 68 percent of the apparatus of each design.*

A laboratory does not know every property of its light and its atoms. The test takes 32 apparatus for each design of the D2 line. The purity and the power of their light, their lattice, their field and their initial temperature are drawn at random ([Appendix A](APPENDIX.md#a-the-apparatus)). For each one the moving cloud is cooled and both measurements are computed.

The train gives an ⟨n⟩ that is slightly too low, since it counts an atom in n = 2 once (Fig. 35.3b). One factor corrects this, <!--v:factor_train_n_clock-->1.10<!--/v--> ± <!--v:spread_train_n_clock-->0.05<!--/v--> for the clock pair and <!--v:factor_train_n_stretched-->1.10<!--/v--> ± <!--v:spread_train_n_stretched-->0.13<!--/v--> for the stretched pair. The factor of the sideband ratio spreads more, <!--v:factor_spectrum_n_clock-->1.05<!--/v--> ± <!--v:spread_spectrum_n_clock-->0.08<!--/v--> and <!--v:factor_spectrum_n_stretched-->1.10<!--/v--> ± <!--v:spread_spectrum_n_stretched-->0.18<!--/v-->.

The share P(n ≥ 1) itself needs less from the model (Fig. 35.3c). Its factor lies at <!--v:factor_train_p1_clock-->0.94<!--/v--> ± <!--v:spread_train_p1_clock-->0.03<!--/v--> for the clock pair.

## Uncertainty of a measurement

![The uncertainty of the mean occupation and the share of the measurements that hold the true value, against the number of atoms](images/fig4_trials.png)

*__Fig. 35.4. Simulated measurements.__ (a) The uncertainty of ⟨n⟩ against the atoms of the whole measurement. It joins the counting noise and the spread of the factor over the other apparatus. (b) The share of the measurements whose uncertainty holds the true ⟨n⟩. The line marks 68 percent.*

With 3 × 10³ atoms the train gives ⟨n⟩ of the clock pair within <!--v:error_train_n_clock_3000-->14<!--/v--> percent, and the ratio of the sidebands within <!--v:error_spectrum_n_clock_3000-->73<!--/v--> percent (Fig. 35.4a). The train counts nearly every excited atom, whereas a point of the spectrum counts a few percent of them.

From 10⁵ atoms on the spread of the factor sets the uncertainty of the train. For the stretched pair it stays at <!--v:error_train_n_stretched_1000000-->12<!--/v--> percent, since a few hot atoms hold much of its ⟨n⟩. The uncertainties are of the right size. Between <!--v:inside_low-->64<!--/v--> and <!--v:inside_high-->74<!--/v--> percent of the simulated measurements with the train hold the true value (Fig. 35.4b).

## The Raman beams and the returned light

![The pairs of Raman fields of one returned beam, the coupling against the distance from the mirror, and the transfers with light that a surface sends back](images/fig5_returned.png)

*__Fig. 35.5. Returned Raman light.__ (a) The pairs of fields of one beam that holds both Raman frequencies and returns through the AOM, against their two-photon detuning from the wanted pair. (b) The Rabi frequency of the sidebands when an electro-optic modulator without a filter makes the second frequency, for atoms at different distances from the mirror. (c) The transfer of a pulse 7 µm from the axis when a surface sends back a share of both beams. Each bar spans the phases of this light.*

In the design of chapter 13 the cooling light returns through an AOM behind the fiber. The Raman beams share this path ([chapter 15](../15_raman_thermometry/README.md#optics-and-timing)). They enter from both ends, and the AOM is off during the pulses. Beam 1 then goes straight on to the place where a block stops the undiffracted light, and no light returns.

One beam from one end is enough as well. It holds both frequencies and returns through the AOM, shifted by <!--v:aom-->198<!--/v--> MHz. Only a pair of opposite directions gives the recoil that a sideband needs. The shift separates the two such pairs from each other and from those of one direction, which drive the carrier alone (Fig. 35.5a). Without the AOM all of them would act at once.

An electro-optic modulator makes the second frequency on both sides of the first. At the drive f, the index β and the distance d from the mirror the pairs of its neighboring lines add up to the Rabi frequency

```math
\Omega_R \propto R^{1/2} J_1\left(2 \beta \left|\sin\frac{2 \pi f d}{c}\right|\right), \qquad (35.3)
```

which vanishes at every <!--v:period_mm-->22<!--/v--> mm (Fig. 35.5b). It stays above 90 percent over <!--v:strong_mm-->12<!--/v--> mm of each period, so that the distance of the mirror has to be set. The two arms of [chapter 33](../33_aom_light/README.md) hold one line each and avoid this. They differ by the ground splitting and need a second laser at 781.25 nm. A peak Rabi frequency of <!--v:rabi-->120<!--/v--> kHz takes <!--v:power1-->230<!--/v--> and <!--v:power2-->240<!--/v--> µW in the fiber.

A window that reflects a part of the Raman light has little effect. The reflected part of one beam runs with the other beam, and this pair drives the carrier alone. At 1 percent the carrier changes by up to <!--v:echo_carrier-->35<!--/v--> percent and the sidebands by at most <!--v:echo_sideband-->9<!--/v--> percent, the red and the blue one alike (Fig. 35.5c). The ratio of the sidebands keeps its value, and the count of the train changes by at most <!--v:echo_train-->1.0<!--/v--> percent even at 5 percent. The pulses should therefore be calibrated on a sideband. The cooling light is far more sensitive to such reflections ([chapter 27](../27_dark_states/README.md#standing-wave-of-the-control)).

The [appendix](APPENDIX.md) gives the draws and the analysis, and the [validation](VALIDATION.md) the numerical tests.

## References

1. A. J. Rasmusson, M. D'Onofrio, Y. Xie, J. Cui, and P. Richerme, Phys. Rev. A **104**, 043108 (2021).
2. F. Gebert, Y. Wan, F. Wolf, J. C. Heip, and P. O. Schmidt, New J. Phys. **18**, 013037 (2016).
3. A. L. Shaw, P. Scholl, R. Finkelstein, R. B.-S. Tsai, J. Choi, and M. Endres, Science **388**, 845 (2025).
