# 12. Optical pumping with an additional laser

<!-- begin nav -->
[← 11. The D2 line](../11_d2_line/README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [13. Optical pumping by a second tone on the EOM →](../13_second_drive/README.md)
<!-- end nav -->

In the cloud of [chapter 10](../10_trajectories/README.md) some of the atoms decay into |1,0⟩ and |1,+1⟩ outside the clock pair. The second Λ system then cools the atoms in |1,0⟩. It does so only within a few tens of milligauss around <!--v:near_zero-->55<!--/v--> mG, where both dark resonances lie on the red sideband. Light that empties both sublevels and leaves |1,−1⟩ dark can take the place of the second Λ system. This chapter takes that light from an additional laser, on either line, and follows it in the moving cloud. Cooling on the D1 line with a pump at 780 nm is the long-term design of the study.

## Transition and dark state of the pump

The pump is σ⁻ light on F = 1 → F′ = 1. It drives |1,0⟩ → |1′,−1⟩ and |1,+1⟩ → |1′,0⟩. From |1,−1⟩ it has no transition to F′ = 1, since m′ = −2 does not exist there. It reaches F′ = 2 alone, far from resonance ([optics on the axis](../../docs/OPTICS.md#dark-state-pump-on-f--1--f--1)). The laser may drive either line, whichever line cools.

The two pumps differ in how dark |1,−1⟩ stays and in where they send the atoms. The D1 pump excites |1,−1⟩ <!--v:dark_d1-->1.3 × 10⁴<!--/v--> times less than |1,0⟩, and the D2 pump <!--v:dark_d2-->1.1 × 10³<!--/v--> times less. The smaller hyperfine interval of 5P₃/₂ and its tensor light shift cause this difference. An atom leaves |1,0⟩ and |1,+1⟩ after <!--v:photons_d1-->1.1<!--/v--> photons of the D1 pump on average, and <!--v:pumped_f2-->91<!--/v--> percent of the atoms are then in F = 2, from where the repumpers and the control return them. The D2 pump returns the atoms more directly. After <!--v:photons_d2-->2.3<!--/v--> photons it leaves <!--v:home_d2-->61<!--/v--> percent of them in |1,−1⟩ ([Appendix](APPENDIX.md)).

## One frequency across the core

The lattice shifts the pump transition, and its depth falls with the distance from the axis. The transition moves by up to <!--v:edge-->31<!--/v--> MHz on the D1 line, more than five natural linewidths. A pump of one frequency is therefore resonant only on a shell around the axis (Fig. 12.1). The atoms oscillate across the core at up to <!--v:radial-->3.3<!--/v--> kHz and cross that shell many times in 10 ms. A pump of one frequency therefore still reaches most of them.

![The shift of the pump transition and the excitation rate of the sublevel 1,0 against the distance from the axis](images/fig1_resonance.png)

*__Fig. 12.1. The pump across the core.__ (a) The shift of |1,0⟩ → |1′,−1⟩ relative to the axis. (b) The rate at which the pump excites |1,0⟩, at a power that gives 10⁴ s⁻¹ on resonance on the axis. The gray area is the distribution of the atoms at the start, in arbitrary units.*

## Detuning and power

Fig. 12.2 maps ⟨n⟩ against the power of the pump at two fields. The first is the optimum of the D1 line near zero field. The second is the clock field of <!--v:clock-->3.23<!--/v--> G, where the frequency of the clock transition does not change with the field to first order ([chapter 5](../05_stark_zeeman/README.md)). The cooling tones keep the settings of the optimum without a pump, referred to the transitions at each field.

![The mean axial occupation of the cloud against the power of the pump, near zero field and at the clock field](images/fig2_map.png)

*__Fig. 12.2. The cloud with the pump.__ ⟨n⟩ averaged between 7 and 10 ms against the rate at which the pump would excite |1,0⟩ on resonance on the axis. (a) The D1 line near zero field. (b) The D1 line at the clock field. (c) The D2 line at the clock field. The gray band is the cloud without the pump at the same field, with its standard error.*

At the clock field the cloud without a pump has a high ⟨n⟩. The second Λ system is far from two-photon resonance, and the probe heats the atoms in |1,0⟩ until they leave it. The pump takes them out before. On the D1 line a rate of about 10⁵ s⁻¹ suffices, and the line of the pump and its detuning have little effect. On the D2 line ⟨n⟩ is lowest near 3 × 10⁵ s⁻¹ with the pump on the same line and falls up to 10⁶ s⁻¹ with that on the D1 line. The pump on the D2 line gives the lower ⟨n⟩ at the lower rates, since it returns more of its atoms to |1,−1⟩ at once.

## The cloud with the pump

From the best point of each map, rounds of trajectories move the cooling tones and the power of the pump. Fig. 12.3 compares the final clouds.

![The mean axial occupation and the atoms lost of the final clouds on both lines](images/fig3_clouds.png)

*__Fig. 12.3. The final clouds.__ (a) ⟨n⟩ after 10 ms, with its standard error where it exceeds the marker. (b) The atoms lost. Every cloud starts at 200/30 µK, in |1,−1⟩ or spread evenly over the eight ground sublevels. The clouds without the pump at the clock field keep the settings of the cloud of the line without a pump, near zero field for the D1 line and at 30 G for the D2 line.*

<details>
<summary><b>The settings of the clouds (Table 12.1)</b></summary>

<!-- begin settings -->
| Setting | D1, no pump, near zero field | D1, pump, near zero field | D1, pump, clock field | D2, no pump, high field | D2, pump, clock field |
|---|---|---|---|---|---|
| magnetic field B | 55 mG | 55 mG | 3.23 G | 29.67 G | 3.23 G |
| detuning of the control Δ/2π | 38 MHz | 38 MHz | 38 MHz | 48 MHz | 52 MHz |
| probe ratio Ω_p/Ω_c | 0.113 | 0.113 | 0.113 | 0.107 | 0.086 |
| control Ω_c/2π | 7.7 MHz | 7.7 MHz | 7.7 MHz | 8.1 MHz | 8.3 MHz |
| two-photon detuning δ_eff/2π | +8 kHz | +8 kHz | +8 kHz | +30 kHz | +4 kHz |
| pump: line, detuning on the axis | none | D2, −4 MHz | D2, −4 MHz | none | D2, −4 MHz |
| pump: excitation rate of \|1,0⟩ on the axis, on resonance | none | 1.0 × 10⁴ s⁻¹ | 3.0 × 10⁵ s⁻¹ | none | 2.2 × 10⁵ s⁻¹ |
| pump: power | none | 22 pW | 0.5 nW | none | 0.3 nW |
<!-- end settings -->

*Table 12.1. The settings of the cloud without the pump and with it. The rate and the power of the pump are those on the axis.*

</details>

On the D1 line the pump changes ⟨n⟩ near zero field by <!--v:change_zero-->−7 ± 5<!--/v--> percent only. At the clock field it lowers ⟨n⟩ by a factor of <!--v:gain_d1-->6.1<!--/v-->, to <!--v:n1_d1-->(2.10 ± 0.09) × 10⁻²<!--/v-->, against a cloud without it at the settings of the field near zero. That is close to the <!--v:n0_d1-->(1.73 ± 0.08) × 10⁻²<!--/v--> without a pump near zero field, and <!--v:home1_d1-->97<!--/v--> percent of the atoms end in |1,−1⟩. On the D2 line the pump lowers ⟨n⟩ by a factor of <!--v:factor_d2-->2.2<!--/v-->, from <!--v:n0_d2-->(5.41 ± 0.31) × 10⁻²<!--/v--> at 30 G without it to <!--v:n1_d2-->(2.42 ± 0.11) × 10⁻²<!--/v--> at the clock field. The losses fall from <!--v:lost0_d2-->5.4<!--/v--> to <!--v:lost1_d2-->3.1<!--/v--> percent, and the atoms in |1,−1⟩ have a lower ⟨n⟩ as well (Fig. 12.4d). At these settings the D2 line stays <!--v:lines1-->1.2<!--/v--> times above the D1 line, against <!--v:lines0-->3.1<!--/v--> times without a pump. Settings optimized alike reverse this order ([chapter 14](../14_polarization/README.md#optimized-light-at-each-purity)).

![The population of each ground sublevel and its share of the mean occupation, without and with the pump](images/fig4_sublevels.png)

*__Fig. 12.4. The ground sublevels after 10 ms.__ (a, c) The population of each sublevel on the D1 and the D2 line. (b, d) Its share of ⟨n⟩, the population times the mean occupation of its atoms. The sublevels |2,−1⟩ and |2,0⟩, which hold almost no atoms, are left out.*

## The magnetic field

Without the pump the field must have the one value at which the second Λ system cools. With it the field along the fiber has little effect on the D1 line (Fig. 12.5). The [optics page](../../docs/OPTICS.md#axial-field) gives the same for one atom on the axis.

![The mean axial occupation of the cloud against the magnetic field, without and with the pump](images/fig5_field.png)

*__Fig. 12.5. The cloud against the field along the fiber.__ (a) The D1 line. (b) The D2 line. ⟨n⟩ is averaged between 7 and 10 ms. The circles refer the settings to the transitions at each field, without the pump (open) and with it (filled). The crosses hold every frequency while the field moves. On the D2 line the pump and the F = 2 repumper come close to a two-photon resonance above 15 G, which the model does not treat.*

On the D1 line the cloud without the pump, at the settings of the field near zero, heats up between 0.2 and 10 G by a factor of <!--v:rise0_lo_d1-->6.3<!--/v--> to <!--v:rise0_hi_d1-->18<!--/v-->. With the pump ⟨n⟩ stays within a factor of <!--v:rise1_d1-->1.2<!--/v--> from zero to 10 G. When every tone keeps its frequency, an error of 1 G changes it by at most <!--v:held1_d1-->+14 ± 8<!--/v--> percent.

On the D2 line this holds from about 0.5 G on. Below, the tensor light shift mixes the excited sublevels, and the tones excite |1,−1⟩ more ([chapter 11](../11_d2_line/README.md#the-moving-cloud)). The highest ⟨n⟩ with the pump is <!--v:peak1_d2-->0.15<!--/v--> at 0.2 G.

The pump therefore relaxes the tolerance of the field from some ten milligauss to a gauss. A stray field of <!--v:stray-->50<!--/v--> mG across it tilts the total field by <!--v:tilt_clock-->0.9<!--/v-->°, against <!--v:tilt_zero-->40<!--/v-->° near zero field. Coils that give the clock field and cancel the one across the fiber can then replace a shield ([tolerances](../13_second_drive/README.md#tolerance-to-the-field)).

## Residual heat in the pumped cloud

The pumped cloud does not cool below the optimum near zero field. On the D1 line its atoms in |1,−1⟩ carry <!--v:share1_d1-->76<!--/v--> percent of ⟨n⟩, against <!--v:share0_d1-->44<!--/v--> percent in the other cloud (Fig. 12.4b). Their occupation is <!--v:nclock1_d1-->1.6 × 10⁻²<!--/v-->, compared with <!--v:nclock0_d1-->8.9 × 10⁻³<!--/v-->.

The first reason is the path through |1,0⟩. The photons on the blue sideband add a quantum, so that the atoms that leave |1,−1⟩ have a higher ⟨n⟩ than those that stay. Near zero field the second Λ system cools them there, to <!--v:nleak0_d1-->3.7 × 10⁻²<!--/v--> quanta. The pump returns them with <!--v:nleak1_d1-->0.39<!--/v--> quanta on average, and |1,−1⟩ cools them again.

The second reason is the distance from the axis (Fig. 12.6). The narrow resonance meets the red sideband only <!--v:meets-->6.7<!--/v--> µm from the axis at the settings of chapter 10. At 15 µm it lies <!--v:below-->95<!--/v--> kHz below the sideband and is <!--v:width-->8<!--/v--> kHz wide. The atoms that cross this region are cooled less, with the pump as without it.

![The mean occupation of the atoms in 1,−1 against their distance from the axis, and the narrow resonance against the red sideband](images/fig6_radius.png)

*__Fig. 12.6. The cooling across the core.__ (a) ⟨n⟩ after 10 ms of the atoms in |1,−1⟩ against their distance from the axis at that time. The scatter between neighboring points is that of the trajectories. (b) The position of the narrow resonance relative to the red sideband of an atom at each distance, with its width, on the D1 line.*

The range of the pump across the core does not limit ⟨n⟩ (Fig. 12.3). A pump that is resonant at every distance from the axis stands for one with many frequencies. It gives <!--v:reach_d1-->(2.31 ± 0.08) × 10⁻²<!--/v--> on the D1 line, no lower than with one frequency. From an even start over the eight ground sublevels the pump also prepares |1,−1⟩ while the other tones cool.

## Omitted effects

Every tone is purely σ⁺ or σ⁻. A σ⁺ component of the pump drives |1,−1⟩ → |1′,0⟩ on resonance and heats the cooled atoms. For one atom on the axis the [optics page](../../docs/OPTICS.md#polarization-purity-at-10-db) gives the effect of an extinction ratio of 10 dB. [Chapter 14](../14_polarization/README.md) follows the cloud with impure light and chooses the power of the pump for it.

A pump that enters with the control returns through the acousto-optic modulator as σ⁺ light, shifted by f_A. On the cooling line it would then excite |1,−1⟩ at <!--v:returned_d1-->0.48<!--/v--> s⁻¹ on the D1 line and at <!--v:returned_d2-->82<!--/v--> s⁻¹ on the D2 line. The clouds of this chapter leave this light out, as for a laser that enters from the far end of the fiber and does not come back. [Chapter 13](../13_second_drive/README.md) keeps the returned lines of its pump.

The recoil of the pump photon is taken as that of the cooling light, whose wavelength differs by 2 percent on the other line. An atom scatters only a few pump photons.

## Hardware

The pump needs <!--v:pump_power_d1-->0.5 nW<!--/v--> in the fiber, with the σ⁻ polarization of the control. A beat with the cooling laser can lock its frequency, since a detuning error of a few megahertz only moves the resonant shell. On the line that the cooling does not use, the pump enters with the control, and a dichroic filter in front of the back-reflection removes it. On the cooling line it enters from the far end. Coils give the field of <!--v:clock-->3.23<!--/v--> G along the fiber.

The next chapter takes the same light from a second tone on the EOM, without another laser.
