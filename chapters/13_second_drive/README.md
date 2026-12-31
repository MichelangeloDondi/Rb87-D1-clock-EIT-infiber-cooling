# 13. Optical pumping by a second tone on the EOM

<!-- begin nav -->
[← 12. Optical pumping with an additional laser](../12_pump_laser/README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [14. Polarization purity →](../14_polarization/README.md)
<!-- end nav -->

[Chapter 12](../12_pump_laser/README.md) empties |1,0⟩ and |1,+1⟩ with a pump from an additional laser. The cloud then cools at the clock field, where an error of the field has a much smaller effect than near zero field. The pump lies about 6 GHz above the control, within the range of the electro-optic modulator (EOM) that already makes the repumper and the probe. A second radio-frequency tone on that modulator therefore gives the same pump without a laser. It also generates further lines, and this chapter keeps them all in the moving cloud. The model has one further refinement on the D2 line, the [interference of the scattering paths](#interference-of-the-scattering-paths). On the D2 line one 780 nm laser then makes all the light. [Chapter 14](../14_polarization/README.md#optimized-light-at-each-purity) optimizes every setting of this light again, which gives the design to build now. Fig. 13.1 shows the five tones on the D2 line.

![The level scheme of the D2 line with the four tones and the pump from the second drive](images/fig1_scheme.png)

*__Fig. 13.1. One laser and a modulator with two drives on the D2 line.__ The settings are those of the final cloud at the clock field, in the block model of [chapter 11](../11_d2_line/README.md). The frequencies and indices of the modulator therefore differ slightly from those of Table 13.1. (a) The sublevels of 5S₁/₂ and 5P₃/₂ with the four tones of the cooling and the pump. (b to g) Each hyperfine level enlarged. The table gives the Rabi frequency and the detuning of every transition on the axis. The same tones on the D1 line are in [Fig. 1 of the optics page](../../docs/OPTICS.md#cooling-at-each-optimum).*

## The second drive and its lines

A modulator driven at f_EOM with index β and at f₂ with index β₂ turns the laser at ν_L into lines at

```math
\nu_{nm} = \nu_L + n f_\mathrm{EOM} + m f_2, \qquad A_{nm} = A J_n(\beta)J_m(\beta_2). \qquad (13.1)
```

The carrier (0, 0) is the control and the line (0, +1) is the pump. The frequency f₂ is therefore the difference between the frequencies of the pump and the control. The pump travels forward with σ⁻ polarization, as required. The acousto-optic modulator returns every line with σ⁺ polarization, shifted by f_A. Fig. 13.2 shows all the lines above one part in <!--v:floor-->10⁶<!--/v--> of the control.

![The lines of the modulator with two drives on both lines](images/fig2_lines.png)

*__Fig. 13.2. The lines of the modulator with its two drives.__ The power of each line over that of the control against its frequency from |2,+1⟩ → |2′,0⟩, (a) on the D1 line and (b) on the D2 line. Solid stems with a right-pointing marker travel forward and dashed ones with a left-pointing marker return through the acousto-optic modulator. The gray bands mark |2,+1⟩ → |2′,0⟩ at zero, |1,0⟩ → |1′,−1⟩ and |1,−1⟩ → |2′,0⟩.*

<details>
<summary><b>The two drives at the settings of the final clouds (Table 13.1)</b></summary>

<!-- begin drives -->
| | D1 line | D2 line |
|---|---|---|
| first drive f_EOM, index β | 7791 MHz, 0.530 | 7033 MHz, 0.367 |
| second drive f₂, index β₂ | 5978 MHz, 0.235 | 6616 MHz, 0.098 |
| AOM: drive frequency | 478 MHz | 99 MHz |
| power that the control loses to the second drive | 2.7 percent | 0.48 percent |
| lines kept in the model | 46 | 30 |
| strongest near Raman pair of the further lines over the clock pair | 8.4 × 10⁻⁴ | 4.4 × 10⁻⁴ |
<!-- end drives -->

*Table 13.1. The two drives of the modulator at the settings of the final clouds.*

</details>

The second drive is weak. It takes almost no power from the control, and the products of the two drives are weaker still. Two of the further lines can lie near a two-photon resonance. The model treats them as separate lines, and refuses settings where their Raman coupling is not negligible beside that of the probe and the control.

## Detuning and power of the second tone

The cloud of chapter 12 at the clock field gives the first settings, with the pump on the line that cools. Fig. 13.3 moves the detuning and the power of the pump around them, with the second drive as its source.

![The mean occupation of the cloud against the detuning and the power of the second tone](images/fig3_check.png)

*__Fig. 13.3. The second tone around the settings of the laser.__ ⟨n⟩ of the cloud, averaged between 7 and 10 ms. (a) Steps of the detuning of the pump. (b) Factors on its power. The points at zero and at one hold the settings of the pump laser. Each error bar is one standard error.*

## Comparison of the three options

The three options are a cloud without a pump at the optimum of its line, the pump laser on the cooling line and the second tone on the EOM, both at the clock field (Fig. 13.4). All clouds hold the same atoms with the same random numbers. The laser adds its lock and a combiner before the fiber, and the second tone a synthesizer and a microwave combiner.

![The mean occupation and the losses for the three options on both lines](images/fig4_options.png)

*__Fig. 13.4. The three options on both lines.__ (a) ⟨n⟩ after 10 ms with its standard error. (b) The atoms lost in the same time.*

With the second tone the cloud reaches ⟨n⟩ = <!--v:n_tone_d1-->(2.17 ± 0.09) × 10⁻²<!--/v--> on the D1 line and <!--v:n_tone_d2-->(2.69 ± 0.13) × 10⁻²<!--/v--> on the D2 line. The laser on the same line gives <!--v:n_laser_d1-->(2.16 ± 0.11) × 10⁻²<!--/v--> and <!--v:n_laser_d2-->(2.58 ± 0.14) × 10⁻²<!--/v-->. These settings are those of [chapter 12](../12_pump_laser/README.md). With every setting optimized alike the D2 line has the lower ⟨n⟩ ([chapter 14](../14_polarization/README.md#optimized-light-at-each-purity)). The further lines change ⟨n⟩ by <!--v:excess_d1-->+0 ± 6<!--/v--> percent on the D1 line and by <!--v:excess_d2-->+5 ± 8<!--/v--> percent on the D2 line. On this line the pump also returns through the acousto-optic modulator and then excites |1,−1⟩, which a laser from the far end avoids ([chapter 12](../12_pump_laser/README.md#omitted-effects)).

On the D1 line the cloud without a pump keeps the lowest ⟨n⟩ where the field stays within some ten milligauss. The second tone changes ⟨n⟩ by <!--v:change_tone_d1-->+25 ± 8<!--/v--> percent, and the field may then deviate by one gauss. On the D2 line it changes ⟨n⟩ by <!--v:change_tone_d2-->−50 ± 4<!--/v--> percent against the cloud without a pump at 30 G. It raises the share of the atoms trapped in n = 0 from <!--v:ground_off_d2-->90.8 percent<!--/v--> to <!--v:ground_tone_d2-->94.8 percent<!--/v-->. These are comparisons of whole configurations, each at its own field and settings. [Fig. 12.3](../12_pump_laser/README.md#the-cloud-with-the-pump) also has the clouds at the clock field with the pump off.

## Tolerance to the field

Fig. 13.5 moves the field while every tone keeps its frequency and its power.

![The mean occupation with the second tone against an error of the field along the fiber and against a field across it](images/fig5_tolerance.png)

*__Fig. 13.5. The second tone and an error of the field.__ ⟨n⟩ over its value at the clock field. (a) The moving cloud between 7 and 10 ms, from pairs of <!--v:field_runs_d1-->4,400<!--/v--> trajectories on the D1 line and <!--v:field_runs_d2-->2,200<!--/v--> on the D2 line. (b) One atom on the axis after 10 ms, with a field across the fiber.*

An error of up to 1 G along the fiber changes ⟨n⟩ by at most <!--v:field_d1-->+14 ± 13<!--/v--> percent on the D1 line and <!--v:field_d2-->−7 ± 4<!--/v--> percent on the D2 line. A field across the fiber tilts the quantization axis. At 100 mG ⟨n⟩ on the axis changes by <!--v:across_d1-->+12<!--/v--> and <!--v:across_d2-->+4<!--/v--> percent. The field of the laboratory across the fiber must therefore be canceled to about a tenth of a gauss. Near zero field the same rise comes at some ten milligauss. All these fields are static, as is a noise slower than the 10 ms of cooling. [Chapter 29](../29_field_noise/README.md) follows a noise that is faster.

## Interference of the scattering paths

One tone drives several excited hyperfine levels at once. The scattered photon does not show through which one the atom went, so that the paths interfere. The chapters on the D1 line and the block model of the D2 line add them as separate rates. The clouds of the D2 line add their amplitudes. A tone then takes the atom from |g⟩ to |g′⟩ at the rate

```math
R_{g\to g'} = \Gamma \sum_q \left|\sum_{e} \frac{\langle g'|d_q|e\rangle \Omega_{eg}}{2\Delta_e + i\Gamma}\right|^2. \qquad (13.2)
```

The inner sum runs over all the excited sublevels, with the Rabi frequency Ω_eg and the detuning Δ_e of each. The operator d_q belongs to the polarization q of the emitted photon, normalized so that every excited sublevel decays at the rate Γ ([appendix](APPENDIX.md#c-the-amplitudes-of-the-paths)).

The leak of the clock pair from |1,−1⟩ to |1,+1⟩ shows the effect. The probe drives it when the atom absorbs a σ⁺ photon and emits a σ⁻ photon. The light acts on the electron alone, and its angular momentum of 1/2 changes the projection by at most one. The three paths through F′ = 0, 1 and 2 therefore have the weights +4, −5 and +1, whose sum is zero. Only their different detunings leave a remainder. At the detuning of the design it is <!--v:leak_less-->13<!--/v--> times weaker than the sum of the three rates (Fig. 13.6a, b).

![The amplitudes of the paths of the leak, its rate against the detuning, the sublevels of one atom and the mean occupation of five clouds](images/fig6_paths.png)

*__Fig. 13.6. The interference of the paths through the excited hyperfine levels.__ (a) The amplitudes by which the probe of the D2 design takes |1,−1⟩ to |1,+1⟩ through each F′, relative to that through F′ = 2, and their sum. (b) The rate of this leak in a free atom against the detuning of the probe from F′ = 2, on both lines. The gray band marks the design. (c) The sublevels of one atom at rest on the axis after 10 ms, for the D2 design. (d) ⟨n⟩ of five moving clouds, with both sums on the same <!--v:pair_count-->4,400<!--/v--> atoms.*

In the cloud of the D2 design |1,−1⟩ holds <!--v:home_after-->96.6<!--/v--> percent of the atoms, compared with <!--v:home_before-->94.5<!--/v--> percent, and ⟨n⟩ changes by <!--v:paths_d2_tone-->−28 ± 3<!--/v--> percent (Fig. 13.6d). The settings stay the optimum among their neighbors ([validation](VALIDATION.md#d-the-interference-of-the-paths)). A shift of the acousto-optic modulator beyond these neighbors lowers ⟨n⟩ further ([chapter 38](../38_changing_light/README.md)). The stretched pair of [chapter 17](../17_stretched_pair/README.md) changes by <!--v:paths_d2_stretched-->+7 ± 10<!--/v--> percent, since its probe reaches one excited sublevel alone. On the D1 line the other hyperfine level lies 817 MHz away. The three clouds there change by <!--v:paths_d1-->−9 ± 5<!--/v-->, <!--v:paths_d1_laser-->+6 ± 6<!--/v--> and <!--v:paths_d1_stretched-->+0 ± 5<!--/v--> percent, and the chapters keep the sum of the rates.

## Hardware of the two pumps

The second tone needs a synthesizer near <!--v:f2_d1-->5978<!--/v--> MHz on the D1 line or <!--v:f2_d2-->6616<!--/v--> MHz on the D2 line, and a microwave combiner in front of the modulator already in place. The pump follows the laser frequency by itself, since both come from one laser. A pump laser leaves the frequency and the power of the pump free, and on the other line a filter removes its reflection. It needs a lock and a combiner before the fiber.

Both need coils that give <!--v:clock-->3.23<!--/v--> G along the fiber and cancel the stray field across it to about a tenth of a gauss. Both also need pure σ⁻ light, since a σ⁺ component drives |1,−1⟩ near resonance ([omitted effects](../12_pump_laser/README.md#omitted-effects)). A weaker pump relaxes this need. At a third of its power ⟨n⟩ rises by about <!--v:third_d1-->18<!--/v--> percent on both lines (Fig. 13.3b).
