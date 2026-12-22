# 13. Optical pumping by a second tone on the EOM

<!-- begin nav -->
[← 12. Optical pumping with an additional laser](../12_pump_laser/README.md) · [All chapters](../README.md#chapters) · [Index](../INDEX.md)
<!-- end nav -->

[Chapter 12](../12_pump_laser/README.md) empties |1,0⟩ and |1,+1⟩ with a pump from an additional laser. The cloud then cools at the clock field, which needs no shield. The pump lies about 6 GHz above the control, within the reach of the electro-optic modulator (EOM) that already makes the repumper and the probe. A second radio-frequency tone on that modulator therefore gives the same pump without a laser. It also generates further lines, and this chapter keeps them all in the moving cloud. What do the further lines cost, and which of the three options serves each line best? Fig. 13.1 shows the five tones on the D1 line.

![The level scheme of the D1 line with the four tones and the pump from the second drive](images/fig1_scheme.png)

*__Fig. 13.1. One laser and a modulator with two drives on the D1 line.__ The settings are those of the final cloud at the clock field. (a) The sublevels of 5S₁/₂ and 5P₁/₂ with the four tones of the cooling and the pump. (b to e) Each hyperfine level enlarged. The table gives the Rabi frequency and the detuning of every transition on the axis.*

## The second drive and its lines

A modulator driven at f_EOM with index β and at f₂ with index β₂ turns the laser at ν_L into lines at

```math
\nu_{nm} = \nu_L + n f_\mathrm{EOM} + m f_2, \qquad A_{nm} = A J_n(\beta)J_m(\beta_2). \qquad (13.1)
```

The carrier (0, 0) is the control and the line (0, +1) is the pump. The frequency f₂ is therefore the difference between the frequencies of the pump and the control. The pump travels forward with σ⁻ polarization, as required. The acousto-optic modulator returns every line with σ⁺ polarization, shifted by f_A. Fig. 13.2 shows all the lines above one part in <!--v:floor-->10⁶<!--/v--> of the control.

![The lines of the modulator with two drives on both lines](images/fig2_lines.png)

*__Fig. 13.2. The lines of the modulator with its two drives.__ The power of each line over that of the control against its frequency from |2,+1⟩ → |2′,0⟩, (a) on the D1 line and (b) on the D2 line. Solid stems with a right-pointing marker travel forward and dashed ones with a left-pointing marker return through the acousto-optic modulator. The gray bands mark |2,+1⟩ → |2′,0⟩ at zero, |1,0⟩ → |1′,−1⟩ and |1,−1⟩ → |2′,0⟩.*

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

The second drive is weak. It costs the control almost no power, and the products of the two drives are weaker still. Two of the further lines can lie near a two-photon resonance. The model treats them as separate lines, and refuses settings where their Raman coupling is not negligible beside that of the probe and the control.

## Around the settings of the laser

The cloud of chapter 12 at the clock field gives the first settings, with the pump on the line that cools. Fig. 13.3 moves the detuning and the power of the pump around them, with the second drive as its source.

![The mean occupation of the cloud against the detuning and the power of the second tone](images/fig3_check.png)

*__Fig. 13.3. The second tone around the settings of the laser.__ ⟨n⟩ of the cloud, averaged between 7 and 10 ms. (a) Steps of the detuning of the pump. (b) Factors on its power. The points at zero and at one hold the settings of the pump laser. Each error bar is one standard error.*

## Comparison of the three options

![The mean occupation and the losses for the three options on both lines](images/fig4_options.png)

*__Fig. 13.4. The three options on both lines.__ (a) ⟨n⟩ after 10 ms with its standard error. (b) The atoms lost in the same time.*

<!-- begin options -->
| Cloud after 10 ms | ⟨n⟩ | change from no pump | P₀ | lost | added hardware |
|---|---|---|---|---|---|
| D1 line, without the pump | (1.74 ± 0.08) × 10⁻² |  | 0.985 | 1.8 percent | none |
| D1 line, pump laser | (2.09 ± 0.10) × 10⁻² | +20 ± 7 percent | 0.984 | 2.7 percent | a laser, its lock and a combiner |
| D1 line, second tone on the EOM | (2.10 ± 0.09) × 10⁻² | +21 ± 7 percent | 0.983 | 3.0 percent | a synthesizer and a combiner on the EOM |
| D2 line, without the pump | (6.53 ± 0.23) × 10⁻² |  | 0.950 | 5.3 percent | none |
| D2 line, pump laser | (3.42 ± 0.11) × 10⁻² | −48 ± 4 percent | 0.970 | 3.1 percent | a laser, its lock and a combiner |
| D2 line, second tone on the EOM | (3.81 ± 0.12) × 10⁻² | −42 ± 4 percent | 0.967 | 3.4 percent | a synthesizer and a combiner on the EOM |
<!-- end options -->

*Table 13.2. The moving cloud after 10 ms without a pump at the optimum of each line, and at the clock field with the pump laser on the cooling line and with the second tone on the EOM. All clouds hold the same atoms with the same random numbers.*

With the second tone the cloud reaches ⟨n⟩ = <!--v:n_tone_d1-->(2.10 ± 0.09) × 10⁻²<!--/v--> on the D1 line and <!--v:n_tone_d2-->(3.81 ± 0.12) × 10⁻²<!--/v--> on the D2 line. The laser on the same line gives <!--v:n_laser_d1-->(2.09 ± 0.10) × 10⁻²<!--/v--> and <!--v:n_laser_d2-->(3.42 ± 0.11) × 10⁻²<!--/v-->. The further lines thus change ⟨n⟩ by <!--v:excess_d1-->+0<!--/v--> ± <!--v:excess_err_d1-->6<!--/v--> percent and <!--v:excess_d2-->+11<!--/v--> ± <!--v:excess_err_d2-->5<!--/v--> percent. On the D2 line the pump also returns through the acousto-optic modulator and then excites |1,−1⟩, which a laser from the far end avoids ([chapter 12](../12_pump_laser/README.md#omitted-effects)).

On the D1 line the cloud without a pump stays the coldest where the field holds to some ten milligauss. The second tone changes ⟨n⟩ by <!--v:change_tone_d1-->+21 ± 7<!--/v--> percent and frees the field. On the D2 line it changes ⟨n⟩ by <!--v:change_tone_d2-->−42 ± 4<!--/v--> percent against the best field without a pump.

## Hardware of the two pumps

- **Second tone.** A synthesizer near <!--v:f2_d1-->5978<!--/v--> MHz on the D1 line or <!--v:f2_d2-->6616<!--/v--> MHz on the D2 line, a microwave combiner and the modulator already in place. The pump follows the laser frequency by itself, since both come from one laser.
- **Laser.** Its frequency and power are free, and on the other line a filter removes its reflection. It needs a lock and a combiner before the fiber.
- **Field.** Coils that give a few gauss along the fiber take the place of a magnetic shield.
- **Common need.** Both pumps need pure σ⁻ light, since a σ⁺ component drives |1,−1⟩ near resonance ([omitted effects](../12_pump_laser/README.md#omitted-effects)). A weaker pump relaxes this need. At a third of its power ⟨n⟩ rises by about <!--v:third_d1-->15<!--/v--> percent on both lines (Fig. 13.3b).
