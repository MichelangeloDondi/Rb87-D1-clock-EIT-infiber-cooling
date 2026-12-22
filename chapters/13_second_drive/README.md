# 13. Optical pumping by a second tone on the EOM

<!-- begin nav -->
[← 12. Optical pumping with an additional laser](../12_pump_laser/README.md) · [All chapters](../../README.md#chapters) · [Index](../../docs/INDEX.md)
<!-- end nav -->

[Chapter 12](../12_pump_laser/README.md) empties |1,0⟩ and |1,+1⟩ with a pump from an additional laser. The cloud then cools at the clock field, where an error of the field matters far less than near zero field. The pump lies about 6 GHz above the control, within the reach of the electro-optic modulator (EOM) that already makes the repumper and the probe. A second radio-frequency tone on that modulator therefore gives the same pump without a laser. It also generates further lines, and this chapter keeps them all in the moving cloud. On the D2 line this is the design to build now, since one 780 nm laser then makes all the light. What do the further lines cost, and which of the three options serves each line best? Fig. 13.1 shows the five tones on the D2 line.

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
| Cloud after 10 ms | ⟨n⟩ | change from no pump | lost | trapped in n = 0 | added hardware |
|---|---|---|---|---|---|
| D1 line, without the pump | (1.73 ± 0.08) × 10⁻² |  | 1.8 percent | 96.7 percent | none |
| D1 line, pump laser | (2.16 ± 0.11) × 10⁻² | +25 ± 7 percent | 2.8 percent | 95.6 percent | a laser, its lock and a combiner |
| D1 line, second tone on the EOM | (2.17 ± 0.09) × 10⁻² | +25 ± 8 percent | 3.0 percent | 95.4 percent | a synthesizer and a combiner on the EOM |
| D2 line, without the pump | (6.28 ± 0.22) × 10⁻² |  | 5.3 percent | 90.1 percent | none |
| D2 line, pump laser | (3.29 ± 0.10) × 10⁻² | −48 ± 2 percent | 3.2 percent | 94.0 percent | a laser, its lock and a combiner |
| D2 line, second tone on the EOM | (3.87 ± 0.13) × 10⁻² | −38 ± 3 percent | 3.4 percent | 93.4 percent | a synthesizer and a combiner on the EOM |
<!-- end options -->

*Table 13.2. The moving cloud after 10 ms without a pump at the optimum of each line, and at the clock field with the pump laser on the cooling line and with the second tone on the EOM. All clouds hold the same atoms with the same random numbers, and the changes have the errors of the pairs. The last column but one counts the atoms of the start that are still trapped and in the axial ground level.*

With the second tone the cloud reaches ⟨n⟩ = <!--v:n_tone_d1-->(2.17 ± 0.09) × 10⁻²<!--/v--> on the D1 line and <!--v:n_tone_d2-->(3.87 ± 0.13) × 10⁻²<!--/v--> on the D2 line. The laser on the same line gives <!--v:n_laser_d1-->(2.16 ± 0.11) × 10⁻²<!--/v--> and <!--v:n_laser_d2-->(3.29 ± 0.10) × 10⁻²<!--/v-->. The further lines thus change ⟨n⟩ by <!--v:excess_d1-->+0 ± 6<!--/v--> percent on the D1 line, where no difference is resolved, and by <!--v:excess_d2-->+17 ± 5<!--/v--> percent on the D2 line. There the pump also returns through the acousto-optic modulator and then excites |1,−1⟩, which a laser from the far end avoids ([chapter 12](../12_pump_laser/README.md#omitted-effects)).

On the D1 line the cloud without a pump stays the coldest where the field holds to some ten milligauss. The second tone changes ⟨n⟩ by <!--v:change_tone_d1-->+25 ± 8<!--/v--> percent and lets the field err by a gauss. On the D2 line it changes ⟨n⟩ by <!--v:change_tone_d2-->−38 ± 3<!--/v--> percent against the best field without a pump, and raises the share of the atoms trapped in n = 0 from <!--v:ground_off_d2-->90.1 percent<!--/v--> to <!--v:ground_tone_d2-->93.4 percent<!--/v-->. These are comparisons of whole configurations, each at its own field and settings. [Table 12.3](../12_pump_laser/README.md#the-cloud-with-the-pump) also has the clouds at the clock field with the pump off.

## Tolerance to the field

The field now errs while every tone keeps its frequency and its power (Table 13.3).

<!-- begin tolerance -->
| Error of the field | D1 line | D2 line |
|---|---|---|
| −1 G along the fiber, moving cloud | +7 ± 10 percent | +3 ± 4 percent |
| −0.3 G along the fiber, moving cloud | +7 ± 11 percent | +5 ± 4 percent |
| +0.3 G along the fiber, moving cloud | +14 ± 13 percent | +2 ± 4 percent |
| +1 G along the fiber, moving cloud | −4 ± 9 percent | +8 ± 4 percent |
| 50 mG across the fiber, one atom on the axis | +3 percent | +1 percent |
| 100 mG across the fiber, one atom on the axis | +12 percent | +3 percent |
| 200 mG across the fiber, one atom on the axis | +48 percent | +12 percent |
<!-- end tolerance -->

*Table 13.3. The change of ⟨n⟩ with the second tone at the clock field. Along the fiber it is that of the moving cloud between 7 and 10 ms, from pairs of <!--v:field_runs_d1-->4,400<!--/v--> trajectories on the D1 line and <!--v:field_runs_d2-->2,200<!--/v--> on the D2 line. Across the fiber it is that of one atom on the axis after 10 ms.*

An error of up to 1 G along the fiber changes ⟨n⟩ by at most <!--v:field_d1-->+14 ± 13<!--/v--> percent on the D1 line and <!--v:field_d2-->+8 ± 4<!--/v--> percent on the D2 line. A field across the fiber tilts the quantization axis. At 100 mG it costs <!--v:across_d1-->+12<!--/v--> and <!--v:across_d2-->+3<!--/v--> percent on the axis. The field of the laboratory across the fiber must therefore be canceled to about a tenth of a gauss. Near zero field the same costs come at some ten milligauss. All these fields are static, as is a noise slower than the 10 ms of cooling. A faster noise is not computed.

## Hardware of the two pumps

- **Second tone.** A synthesizer near <!--v:f2_d1-->5978<!--/v--> MHz on the D1 line or <!--v:f2_d2-->6616<!--/v--> MHz on the D2 line, a microwave combiner and the modulator already in place. The pump follows the laser frequency by itself, since both come from one laser.
- **Laser.** Its frequency and power are free, and on the other line a filter removes its reflection. It needs a lock and a combiner before the fiber.
- **Field.** Coils that give <!--v:clock-->3.23<!--/v--> G along the fiber, and cancel the stray field across it to about a tenth of a gauss ([tolerance](#tolerance-to-the-field)).
- **Common need.** Both pumps need pure σ⁻ light, since a σ⁺ component drives |1,−1⟩ near resonance ([omitted effects](../12_pump_laser/README.md#omitted-effects)). A weaker pump relaxes this need. At a third of its power ⟨n⟩ rises by about <!--v:third_d1-->15<!--/v--> percent on both lines (Fig. 13.3b).
