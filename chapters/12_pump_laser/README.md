# 12. Optical pumping with an additional laser

<!-- begin nav -->
[← 11. The D2 line](../11_d2_line/README.md) · [All chapters](../../README.md#chapters) · [Index](../../docs/INDEX.md) · [13. Optical pumping by a second tone on the EOM →](../13_second_drive/README.md)
<!-- end nav -->

In the cloud of [chapter 10](../10_trajectories/README.md) some of the atoms decay into |1,0⟩ and |1,+1⟩ instead of |1,−1⟩. The second Λ system then cools the atoms in |1,0⟩ where they are. It does so only within a few tens of milligauss around <!--v:near_zero-->55<!--/v--> mG, where both dark resonances lie on the red sideband. Light that empties both sublevels and leaves |1,−1⟩ dark can take the place of the second Λ system. This chapter takes that light from an additional laser, on either line, and follows it in the moving cloud. Cooling on the D1 line with a pump at 780 nm is the long-term design of the study. How much does the pump lower ⟨n⟩, and at which magnetic fields does the cooling then work?

## A pump that leaves |1,−1⟩ dark

The pump is σ⁻ light on F = 1 → F′ = 1. It drives |1,0⟩ → |1′,−1⟩ and |1,+1⟩ → |1′,0⟩. From |1,−1⟩ it has no transition to F′ = 1, since m′ = −2 does not exist there. It reaches F′ = 2 alone, far from resonance ([optics on the axis](../../docs/OPTICS.md#dark-state-pump-on-f--1--f--1)). The laser may drive either line, whichever line cools. Table 12.1 compares the two pumps.

<!-- begin pumps -->
| Pump on | D1 line | D2 line |
|---|---|---|
| wavelength | 795.0 nm | 780.2 nm |
| excitation of \|1,−1⟩ over that of \|1,0⟩ | 7.4 × 10⁻⁵ | 9.4 × 10⁻⁴ |
| excitation of \|1,+1⟩ over that of \|1,0⟩ | 1.00 | 0.15 |
| pump photons until an atom leaves \|1,0⟩ and \|1,+1⟩ | 1.1 | 2.3 |
| probability that it then sits in \|1,−1⟩ | 0.09 | 0.61 |
| probability that it sits in F = 2 | 0.91 | 0.39 |
<!-- end pumps -->

*Table 12.1. The pump on each line, for an atom on the axis at the field of the D1 optimum, on resonance with |1,0⟩ → |1′,−1⟩. The D2 line holds the full tensor light shift.*

The D1 pump excites |1,−1⟩ <!--v:dark_d1-->1.3 × 10⁴<!--/v--> times less than |1,0⟩, and the D2 pump <!--v:dark_d2-->1.1 × 10³<!--/v--> times less. The smaller hyperfine interval of 5P₃/₂ and its tensor light shift make the difference. The D2 pump in turn brings the atoms home more directly. With <!--v:photons_d2-->2.3<!--/v--> photons it leaves <!--v:home_d2-->61<!--/v--> percent of them in |1,−1⟩. The D1 pump sends nine atoms in ten to F = 2, from where the repumpers and the control return them.

## One frequency across the core

The lattice shifts the pump transition, and its depth falls with the distance from the axis. The transition moves by up to <!--v:edge-->31<!--/v--> MHz on the D1 line, more than five natural linewidths. A pump of one frequency is therefore resonant only on a shell around the axis (Fig. 12.1). The atoms oscillate across the core at up to <!--v:radial-->3.3<!--/v--> kHz and cross that shell many times in 10 ms. A pump of one frequency therefore still reaches most of them.

![The shift of the pump transition and the excitation rate of the sublevel 1,0 against the distance from the axis](images/fig1_resonance.png)

*__Fig. 12.1. The pump across the core.__ (a) The shift of |1,0⟩ → |1′,−1⟩ relative to the axis. (b) The rate at which the pump excites |1,0⟩, at a power that gives 10⁴ s⁻¹ on resonance on the axis. The gray area is the distribution of the atoms at the start, in arbitrary units.*

## Detuning and power

Fig. 12.2 maps ⟨n⟩ against the power of the pump at two fields. The first is the optimum of the D1 line near zero field. The second is the clock field of <!--v:clock-->3.23<!--/v--> G, where the frequency of the clock transition does not change with the field to first order ([chapter 5](../05_stark_zeeman/README.md)). The cooling tones keep the settings of the optimum without a pump, referred to the transitions at each field.

![The mean axial occupation of the cloud against the power of the pump, near zero field and at the clock field](images/fig2_map.png)

*__Fig. 12.2. The cloud with the pump.__ ⟨n⟩ averaged between 7 and 10 ms against the rate at which the pump would excite |1,0⟩ on resonance on the axis. (a) The D1 line near zero field. (b) The D1 line at the clock field. (c) The D2 line at the clock field. The gray band is the cloud without the pump at the same field, with its standard error.*

At the clock field the cloud without a pump is hot. The second Λ system is far from two-photon resonance, and the probe heats the atoms in |1,0⟩ until they leave it. The pump takes them out before. On the D1 line a rate of about 10⁵ s⁻¹ suffices, and the line of the pump and its detuning matter little. On the D2 line ⟨n⟩ falls up to the highest rate of the map, 10⁶ s⁻¹. The pump on the D2 line is the better one there, since it returns more of its atoms to |1,−1⟩ at once (Table 12.1).

## The cloud with the pump

From the best point of each map, rounds of trajectories move the cooling tones and the power of the pump. Table 12.2 gives the settings and Table 12.3 the clouds.

<!-- begin settings -->
| Setting | D1, no pump, near zero field | D1, pump, near zero field | D1, pump, clock field | D2, no pump, high field | D2, pump, clock field |
|---|---|---|---|---|---|
| magnetic field B | 55 mG | 55 mG | 3.23 G | 29.67 G | 3.23 G |
| detuning of the control Δ/2π | 38 MHz | 38 MHz | 38 MHz | 48 MHz | 52 MHz |
| probe ratio Ω_p/Ω_c | 0.113 | 0.113 | 0.113 | 0.126 | 0.086 |
| control Ω_c/2π | 7.7 MHz | 7.7 MHz | 7.7 MHz | 8.1 MHz | 8.3 MHz |
| two-photon detuning δ_eff/2π | +8 kHz | +8 kHz | +8 kHz | +30 kHz | +4 kHz |
| pump: line, detuning on the axis | none | D2, −4 MHz | D2, −4 MHz | none | D2, −4 MHz |
| pump: excitation rate of \|1,0⟩ on the axis, on resonance | none | 1.0 × 10⁴ s⁻¹ | 3.0 × 10⁵ s⁻¹ | none | 2.2 × 10⁵ s⁻¹ |
| pump: power | none | 22 pW | 0.5 nW | none | 0.3 nW |
<!-- end settings -->

*Table 12.2. The settings of the cloud without the pump and with it. The rate and the power of the pump are those on the axis.*

<!-- begin result -->
| Cloud after 10 ms | ⟨n⟩ | change (percent) | P₀ | lost | photons per atom |
|---|---|---|---|---|---|
| D1 line, no pump, near zero field | (1.73 ± 0.08) × 10⁻² |  | 0.985 | 1.8 percent | 23 |
| D1 line, no pump, clock field | 0.129 ± 0.005 | +643 ± 27 | 0.946 | 5.0 percent | 37 |
| D1 line, pump, near zero field | (1.61 ± 0.08) × 10⁻² | −7 ± 5 | 0.986 | 1.9 percent | 21 |
| D1 line, pump, clock field | (2.10 ± 0.09) × 10⁻² | +21 ± 7 | 0.983 | 2.5 percent | 26 |
| D2 line, no pump, high field | (6.40 ± 0.22) × 10⁻² |  | 0.951 | 5.3 percent | 83 |
| D2 line, no pump, clock field | 0.545 ± 0.012 | +752 ± 19 | 0.752 | 10.4 percent | 137 |
| D2 line, pump, clock field | (3.42 ± 0.11) × 10⁻² | −47 ± 4 | 0.970 | 3.1 percent | 55 |
<!-- end result -->

*Table 12.3. The cloud after 10 ms, from |1,−1⟩ and 200/30 µK. The clouds without the pump at the clock field keep the settings of the optimum of the line. The changes are those from the first cloud of each line, with standard errors from pairs of trajectories with the same random numbers.*

On the D1 line the pump changes ⟨n⟩ near zero field by <!--v:change_zero-->−7 ± 5<!--/v--> percent only. At the clock field it lowers ⟨n⟩ by a factor of <!--v:gain_d1-->6.1<!--/v-->, to <!--v:n1_d1-->(2.10 ± 0.09) × 10⁻²<!--/v-->. That is close to the <!--v:n0_d1-->(1.73 ± 0.08) × 10⁻²<!--/v--> without a pump near zero field, and <!--v:home1_d1-->97<!--/v--> percent of the atoms end in |1,−1⟩. On the D2 line the pump lowers ⟨n⟩ by a factor of <!--v:factor_d2-->1.9<!--/v-->, from <!--v:n0_d2-->(6.40 ± 0.22) × 10⁻²<!--/v--> at high field without it to <!--v:n1_d2-->(3.42 ± 0.11) × 10⁻²<!--/v--> at the clock field. The losses fall from <!--v:lost0_d2-->5.3<!--/v--> to <!--v:lost1_d2-->3.1<!--/v--> percent, and the atoms in |1,−1⟩ are colder as well (Fig. 12.3d). The D2 line then stays <!--v:lines1-->1.6<!--/v--> times above the D1 line, against <!--v:lines0-->3.7<!--/v--> times without a pump.

![The population of each ground sublevel and its share of the mean occupation, without and with the pump](images/fig3_sublevels.png)

*__Fig. 12.3. The ground sublevels after 10 ms.__ (a, c) The population of each sublevel on the D1 and the D2 line. (b, d) Its share of ⟨n⟩, the population times the mean occupation of its atoms. The sublevels |2,−1⟩ and |2,0⟩, which hold almost no atoms, are left out.*

## The magnetic field

Without the pump the field must sit at the one value where the second Λ system cools. With it the field along the fiber hardly matters on the D1 line (Fig. 12.4). The [optics page](../../docs/OPTICS.md#axial-field) finds the same for one atom on the axis.

![The mean axial occupation of the cloud against the magnetic field, without and with the pump](images/fig4_field.png)

*__Fig. 12.4. The cloud against the field along the fiber.__ (a) The D1 line. (b) The D2 line. ⟨n⟩ is averaged between 7 and 10 ms. The circles hold the settings of the optimum of the line without the pump (open) and those of the clock field with it (filled), referred to the transitions at each field. The crosses hold every laser and modulator frequency at the clock field while the field moves. On the D2 line the pump and the F = 2 repumper come close to a two-photon resonance above 15 G, which the model does not treat, and the pumped cloud is shown up to 10 G.*

| Cloud of the D1 line | Field | Change of ⟨n⟩ |
|---|---|---|
| without the pump, tones set again at each field | 0.2 to 10 G | <!--v:rise0_lo_d1-->6.3<!--/v--> to <!--v:rise0_hi_d1-->18<!--/v--> times higher |
| without the pump | zero field, <!--v:near_zero-->55<!--/v--> mG from the optimum | <!--v:zero_d1-->1.9<!--/v--> times higher |
| with the pump, tones set again at each field | 0 to 10 G | at most <!--v:rise1_d1-->1.2<!--/v--> times higher |
| with the pump, every tone held | 0.3 G from the clock field | <!--v:held03_d1-->+15 ± 10<!--/v--> percent at most |
| with the pump, every tone held | 1 G from the clock field | <!--v:held1_d1-->+14 ± 8<!--/v--> percent at most |

*Table 12.4. The cloud of the D1 line against the field. The changes without the pump are those from the optimum near zero field, and those with it from the clock field. With every tone held they are the largest of the two signs, with the errors of the two clouds in quadrature.*

On the D2 line this holds from about 0.5 G on. Below, the tensor light shift links |1,−1⟩ with |1,+1⟩, and |1,−1⟩ is no longer dark ([chapter 11](../11_d2_line/README.md#the-moving-cloud)). The highest ⟨n⟩ with the pump is <!--v:peak1_d2-->0.14<!--/v--> at 0.2 G.

The pump therefore relaxes the demand on the field. Near zero field the cloud needs some ten milligauss along the fiber ([chapter 11](../11_d2_line/README.md#tolerance-to-the-field)). Here it tolerates a gauss. A stray field of <!--v:stray-->50<!--/v--> mG across the fiber tilts the total field by <!--v:tilt_clock-->0.9<!--/v-->°, against <!--v:tilt_zero-->40<!--/v-->° near zero field, where it raises ⟨n⟩ on the axis by a factor of 7 ([chapter 7](../07_f1_interference/README.md#magnetic-field-robustness)). Coils that give the clock field and cancel the one across the fiber can then replace a shield ([tolerances](../13_second_drive/README.md#tolerance-to-the-field)).

## Residual heat in the pumped cloud

Why does the pumped cloud not cool below the optimum near zero field? On the D1 line its atoms in |1,−1⟩ carry <!--v:share1_d1-->76<!--/v--> percent of ⟨n⟩, against <!--v:share0_d1-->44<!--/v--> percent in the other cloud (Fig. 12.3b). They sit at <!--v:nclock1_d1-->1.6 × 10⁻²<!--/v--> quanta, against <!--v:nclock0_d1-->8.9 × 10⁻³<!--/v-->.

- **The way through |1,0⟩.** An atom leaves |1,−1⟩ when it scatters a photon. The photons on the blue sideband add a quantum, so that the atoms that leave are hotter than those that stay. Near zero field the second Λ system cools them in |1,0⟩, to <!--v:nleak0_d1-->3.7 × 10⁻²<!--/v--> quanta. The pump returns them as they come, at <!--v:nleak1_d1-->0.39<!--/v--> quanta, and |1,−1⟩ cools them again.
- **The distance from the axis.** The narrow resonance meets the red sideband only <!--v:meets-->6.7<!--/v--> µm from the axis at the settings of chapter 10. At 15 µm it lies <!--v:below-->95<!--/v--> kHz below the sideband and is <!--v:width-->8<!--/v--> kHz wide. The atoms that cross this region are cooled less, with the pump as without it.

Table 12.5 tests two more points. A pump that is resonant at every distance from the axis is the limit of a pump with many frequencies. It gives <!--v:reach_d1-->(2.31 ± 0.08) × 10⁻²<!--/v--> on the D1 line, no better than one frequency. From an even start over the eight ground sublevels the pump also prepares |1,−1⟩ while the other tones cool.

<!-- begin reach -->
| Start, pump | D1 line | D2 line |
|---|---|---|
| \|1,−1⟩, no pump, optimum of the line | (1.73 ± 0.08) × 10⁻² | (6.40 ± 0.22) × 10⁻² |
| \|1,−1⟩, pump of one frequency at the clock field | (2.10 ± 0.09) × 10⁻² | (3.42 ± 0.11) × 10⁻² |
| \|1,−1⟩, pump resonant at every distance | (2.31 ± 0.08) × 10⁻² | (3.31 ± 0.10) × 10⁻² |
| even, no pump, optimum of the line | (1.90 ± 0.13) × 10⁻² | (6.08 ± 0.22) × 10⁻² |
| even, pump of one frequency at the clock field | (2.27 ± 0.14) × 10⁻² | (3.45 ± 0.11) × 10⁻² |
<!-- end reach -->

*Table 12.5. ⟨n⟩ after 10 ms for the pump of one frequency, for a pump that follows the atoms across the core, and from an even start over the eight ground sublevels.*

## Omitted effects

- **Impure polarization.** Every tone is purely σ⁺ or σ⁻. A σ⁺ component of the pump drives |1,−1⟩ → |1′,0⟩ on resonance and heats the atoms that were cold. For one atom on the axis the [optics page](../../docs/OPTICS.md#polarization-purity-at-10-db) gives the cost of an extinction ratio of 10 dB. A [planned chapter](../../docs/planned/23_elliptical_polarization.md) computes impure polarizations.
- **The returned pump.** A pump that enters with the control returns through the acousto-optic modulator as σ⁺ light, shifted by f_A. On the cooling line it would then excite |1,−1⟩ at <!--v:returned_d1-->0.48<!--/v--> s⁻¹ on the D1 line and at <!--v:returned_d2-->82<!--/v--> s⁻¹ on the D2 line. The clouds of this chapter leave this light out, as for a laser that enters from the far end of the fiber and does not come back. [Chapter 13](../13_second_drive/README.md) keeps the returned lines of its pump.
- **The recoil of the pump photon.** It is taken as that of the cooling light, whose wavelength differs by 2 percent on the other line. An atom scatters only a few pump photons.

## Hardware

| Element | Requirement |
|---|---|
| Laser | <!--v:pump_power_d1-->0.5 nW<!--/v--> in the fiber. A beat with the cooling laser locks its frequency, since a detuning error of a few megahertz only moves the resonant shell |
| Direction | On the line that the cooling does not use, the pump enters with the control, and a dichroic filter in front of the back-reflection removes it. On the cooling line it enters from the far end |
| Polarization | σ⁻ about the field, as that of the control |
| Field | Coils that give <!--v:clock-->3.23<!--/v--> G along the fiber |

*Table 12.6. The hardware that the pump laser adds to that of the four tones.*

The next chapter takes the same light from a second tone on the EOM, without another laser.
