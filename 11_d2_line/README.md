# 11. The D2 line

<!-- begin nav -->
[← 10. Quantum trajectories](../10_trajectories/README.md) · [All chapters](../README.md#chapters) · [Index](../INDEX.md)
<!-- end nav -->

The chapters before this one cool on the D1 line at 795 nm. This chapter moves the same four tones to the D2 line at 780 nm, the line of most magneto-optical traps of ⁸⁷Rb. Which line cools better, at which magnetic field, and which is easier to build? One atom sits on the fiber axis in the model of [chapter 7](../07_f1_interference/README.md). One laser, one electro-optic modulator (EOM) and one acousto-optic modulator (AOM) still make every tone. Only the settings are searched again.

## The excited level of the D2 line

The level 5P₃/₂ has four hyperfine levels, F′ = 0 to 3, against two on the D1 line (Table 11.1). They lie close together. F′ = 1 is <!--v:gap12-->157<!--/v--> MHz below F′ = 2, against <!--v:gap12_d1-->817<!--/v--> MHz on the D1 line, and F′ = 3 is <!--v:gap23-->267<!--/v--> MHz above it. A tone meant for one of them therefore drives the others too. The transition |2,−2⟩ → |3′,−3⟩ also returns every atom to its start, so that light near it scatters without end.

<!-- begin lines -->
| | D1 | D2 |
|---|---|---|
| excited level, vacuum wavelength | 5P₁/₂, 794.98 nm | 5P₃/₂, 780.24 nm |
| excited hyperfine levels | F′ = 1, 2 | F′ = 0, 1, 2, 3 |
| from F′ = 1 to the other levels | 816.66 MHz to F′ = 2 | −72.22 MHz to F′ = 0, 156.94 MHz to F′ = 2, 423.59 MHz to F′ = 3 |
| natural linewidth Γ/2π | 5.75 MHz | 6.07 MHz |
| clock legs through \|2′,0⟩ | 1/12, 1/4 | 1/12, 1/4 |
| second Raman path through \|1′,0⟩, κ_p and κ_c | +1, −1 | +√5, −1/√5 |
| sublevels reached by one tone only | none | \|0′,0⟩ by the probe, \|3′,0⟩ and \|3′,−3⟩ by the control |
| light shift of the excited level at the antinode | +20.10 MHz | +18.25 MHz scalar, ±8.96 MHz tensor |
<!-- end lines -->

*Table 11.1. The two lines of ⁸⁷Rb for the clock pair and the four tones. Line strengths are in units of the squared reduced dipole matrix element of the D1 line [1].*

The lattice adds a second difference. A level with J = 3/2 has a tensor polarizability, here α₂ = <!--v:alpha2-->+550.6<!--/v--> a.u. beside the scalar α₀ = <!--v:alpha0-->−1121.1<!--/v--> a.u. at 1064 nm. For light polarized across the fiber this term couples m_J to m_J ± 2 and splits 5P₃/₂ by ±<!--v:tensor_split-->8.96<!--/v--> MHz at an antinode on the axis. The chapter uses two models of it.

| Model | Tensor light shift | Internal states | Use |
|---|---|---|---|
| Block model, that of chapter 7 | its part diagonal in m_J | the two Λ systems coherent, every other coupling eliminated | the searches at each field, Table 11.3 and Fig. 11.3 |
| Coherent model | the whole term | all 24 sublevels in one density matrix | the values of the D2 line in Fig. 11.2 and Table 11.2 |

The [appendix](APPENDIX.md) derives both. Fig. 11.1 shows the four tones on the sublevels of the D2 line.

![The level scheme of the D2 line with the four tones](images/fig1_scheme.png)

*__Fig. 11.1. The four tones on the D2 line at its optimum near zero field, in the block model.__ (a) The sublevels of 5S₁/₂ and 5P₃/₂ with the tones of Table 11.2. (b to g) Each hyperfine level enlarged, with its light shift and its Zeeman shift. The table under the scheme gives the Rabi frequency and the detuning of every transition.*

## The magnetic field

The field along the fiber sets the detunings of the two Λ systems from their two-photon resonances and mixes the excited sublevels. Fig. 11.2 shows ⟨n⟩ after 10 ms against the field. The other six settings are searched again at each of its <!--v:fields-->44<!--/v--> values, so that each point is the best cooling found at that field. With the full tensor light shift the Raman resonance moves, and the two-photon detuning is searched once more.

![The mean axial occupation against the magnetic field on both lines](images/fig2_field.png)

*__Fig. 11.2. The cooling against the magnetic field on the two lines, with the other settings searched again at each field.__ (a) ⟨n⟩ after 10 ms on the D1 line and on the D2 line, the latter in the block model and with the full tensor light shift. The field axis is linear between −1 and +1 G and logarithmic beyond. (b) The populations of |1,−1⟩ and |1,0⟩ after 10 ms at the same settings.*

Both lines cool best near zero field and at high field.

- **Near zero field,** at about 60 mG, ⟨n⟩ is <!--v:d1_low-->5.2 × 10⁻³<!--/v--> on the D1 line and <!--v:d2_low-->2.0 × 10⁻²<!--/v--> on the D2 line. The minimum is narrow. At <!--v:peak_B-->0.5<!--/v--> G ⟨n⟩ is <!--v:d1_peak-->10<!--/v--> times higher on the D1 line and <!--v:d2_peak-->6<!--/v--> times higher on the D2 line.
- **At high field** the minima are broad. The D1 line reaches <!--v:d1_high-->7.6 × 10⁻³<!--/v--> at <!--v:d1_high_B-->43<!--/v--> G, a little below the <!--v:d1_ch7-->8.2 × 10⁻³<!--/v--> that chapter 7 found at <!--v:d1_ch7_B-->30<!--/v--> G. The D2 line has two minima, <!--v:d2_high-->1.7 × 10⁻²<!--/v--> at <!--v:d2_high_B-->25<!--/v--> G and <!--v:d2_top-->1.5 × 10⁻²<!--/v--> at <!--v:d2_top_B-->45<!--/v--> G.

A negative field is worse on both lines, by a factor of at least <!--v:neg_d1-->3.4<!--/v--> on the D1 line and <!--v:neg_d2-->3.6<!--/v--> on the D2 line. The high field also empties |1,0⟩ (Fig. 11.2b). There <!--v:pop_high_d2-->92 to 96<!--/v--> percent of the atoms on the D2 line are in |1,−1⟩ after 10 ms, against <!--v:pop_low_d2-->48<!--/v--> percent near zero field.

## The optima of the two lines

<!-- begin optima -->
| | D1, near zero field | D1, high field | D2, near zero field | D2, high field | D2, second high field |
|---|---|---|---|---|---|
| magnetic field B | 60 mG | 43.0 G | 64 mG | 24.8 G | 44.9 G |
| detuning of the control Δ/2π | 45 MHz | 59 MHz | 34 MHz | 54 MHz | 37 MHz |
| probe ratio Ω_p/Ω_c | 0.068 | 0.070 | 0.034 | 0.045 | 0.089 |
| control Ω_c/2π | 7.6 MHz | 8.7 MHz | 6.6 MHz | 8.8 MHz | 6.8 MHz |
| two-photon detuning δ_eff/2π | +32 kHz | +50 kHz | +23 kHz | +101 kHz | +65 kHz |
| EOM: frequency, index β | 7810 MHz, 0.33 | 7567 MHz, 0.32 | 7053 MHz, 0.20 | 7034 MHz, 0.19 | 7036 MHz, 0.40 |
| AOM: drive frequency | 488 MHz | 366 MHz | 109 MHz | 99 MHz | 100 MHz |
| back-reflection R | 0.50 | 0.50 | 0.31 | 0.20 | 0.09 |
| **⟨n⟩ after 10 ms** | **5.2 × 10⁻³** | **7.6 × 10⁻³** | **2.0 × 10⁻²** | **1.7 × 10⁻²** | **1.5 × 10⁻²** |
| 1 − P₀ | 4.6 × 10⁻³ | 5.1 × 10⁻³ | 1.8 × 10⁻² | 1.4 × 10⁻² | 1.4 × 10⁻² |
| atoms in \|1,−1⟩, and their ⟨n⟩ | 82 percent, 1.6 × 10⁻³ | 99 percent, 2.7 × 10⁻³ | 48 percent, 1.5 × 10⁻² | 96 percent, 1.1 × 10⁻² | 92 percent, 9.2 × 10⁻³ |
| atoms in \|1,0⟩, and their ⟨n⟩ | 16 percent, 6.0 × 10⁻³ | 0.48 percent, 4.9 × 10⁻¹ | 43 percent, 9.0 × 10⁻³ | 2.6 percent, 1.3 × 10⁻¹ | 0.6 percent, 9.5 × 10⁻² |
<!-- end optima -->

*Table 11.2. The lowest points of Fig. 11.2 on each line with every setting free, the field included. The values of ⟨n⟩, of 1 − P₀ and of the population are those after 10 ms from 200/30 µK with every atom in |1,−1⟩. Those of the D2 line hold the full tensor light shift. The drive frequency of the AOM is |f_A|/2, in a double pass.*

The D1 line cools better at both fields. Near zero field ⟨n⟩ is <!--v:ratio_low-->3.9<!--/v--> times lower than on the D2 line, and at high field <!--v:ratio_high-->2.0<!--/v--> times. The D2 line is easier to build. Its F = 2 repumper sits below the control by the smaller hyperfine interval of 5P₃/₂, so that the AOM runs at <!--v:aom_d2-->99 to 109<!--/v--> MHz instead of <!--v:aom_d1-->488<!--/v--> MHz. The D2 line also needs less light back from the double pass. Its three optima have R = <!--v:R_d2_low-->0.31<!--/v-->, <!--v:R_d2_high-->0.20<!--/v--> and <!--v:R_d2_top-->0.09<!--/v-->, against the bound of 0.5 that the D1 line reaches.

Why does the D2 line cool less? In |1,−1⟩ itself its atoms stay at ⟨n⟩ = <!--v:n1m1_d2-->1.5 × 10⁻²<!--/v--> near zero field, against <!--v:n1m1_d1-->1.6 × 10⁻³<!--/v--> on the D1 line. The control and the probe reach |1′,0⟩, |0′,0⟩ and |3′,0⟩ from the same detuning as |2′,0⟩, and no superposition of the clock states is dark on all of these paths ([Sect. T.26](../theory/four_paths.md#t26-no-exact-dark-state)).

## Single levels and the tensor light shift

Table 11.3 leaves out one feature of the D2 line at a time. With the tones held, ⟨n⟩ changes by the light shifts and the scattering of that feature together. With the tones set again, the light shifts are followed and the change is that of the scattering and of the lost paths.

<!-- begin couplings -->
| D2 line | near zero field, tones held | tones set again | high field, tones held | tones set again |
|---|---|---|---|---|
| every coupling | 1.8 × 10⁻² | 1.8 × 10⁻² | 1.6 × 10⁻² | 1.6 × 10⁻² |
| F′ = 0 left out | 1.7 × 10⁻² | 1.7 × 10⁻² | 1.6 × 10⁻² | 1.6 × 10⁻² |
| F′ = 1 left out | 3.5 × 10⁻² | 3.4 × 10⁻² | 2.1 × 10⁻¹ | 2.1 × 10⁻¹ |
| F′ = 3 left out | 9.9 × 10⁻² | 1.8 × 10⁻² | 1.1 | 2.3 × 10⁻² |
| \|2,−2⟩ → \|3′,−3⟩ left out | 1.8 × 10⁻² | 1.8 × 10⁻² | 1.6 × 10⁻² | 1.6 × 10⁻² |
| tensor light shift left out | 1.8 × 10⁻² | 1.8 × 10⁻² | 1.9 × 10⁻² | 2.1 × 10⁻² |
| whole tensor light shift | 2.1 × 10⁻² | 2.5 × 10⁻² | 1.6 × 10⁻² | 1.6 × 10⁻² |
<!-- end couplings -->

*Table 11.3. ⟨n⟩ after 10 ms at the two optima of the D2 line with one feature left out, in the block model. The last row adds the whole tensor term in the coherent model.*

The two neighbors of F′ = 2 act in different ways.

- **F′ = 3 shifts the levels.** A model without it sets the lasers wrong. At the tones of the whole model ⟨n⟩ then rises <!--v:f3_held-->5.4 to 67<!--/v--> times. With the tones set again it is only <!--v:f3_set-->1.0 to 1.5<!--/v--> times higher.
- **F′ = 1 repumps.** The F = 2 repumper returns the atoms through this level. Without it ⟨n⟩ rises <!--v:f1_off-->1.9 to 13<!--/v--> times, whether the tones are held or set again.

F′ = 0 raises ⟨n⟩ by at most <!--v:f0_off-->6<!--/v--> percent. The cycling transition changes it by at most <!--v:cycling-->2<!--/v--> percent, since the F = 2 repumper empties |2,−2⟩.

## The frequencies of the two modulators

The probe leaves the control by ν_p − ν_c = f_EOM + f_A, where f_A = −2f_AOM is the shift of the double pass at the drive frequency f_AOM. A step of the EOM that the AOM follows with half its size therefore leaves the Raman detuning unchanged (Fig. 11.3).

![The mean axial occupation against steps of the two modulator frequencies](images/fig3_rf.png)

*__Fig. 11.3. ⟨n⟩ after 10 ms against steps of the EOM frequency and of the AOM shift f_A, near zero field, relative to its value without steps.__ (a) The D1 line. (b) The D2 line. The black dashed line marks f_EOM + f_A constant. The white lines are the contours 1.1 (solid) and 2 (dashed). Every other setting is held.*

Along that line a step of 40 kHz changes ⟨n⟩ by at most <!--v:rf_along-->0.01<!--/v--> percent on either line. A step of <!--v:rf_step-->10<!--/v--> kHz of one modulator alone raises it by <!--v:rf_across_d1-->10<!--/v--> percent on the D1 line and by <!--v:rf_across_d2-->5<!--/v--> percent on the D2 line. One synthesizer that drives both modulators through a fixed ratio thus removes its own slow drift from the Raman detuning. The search for the resonance can scan f_EOM alone and leave the AOM at its best diffraction efficiency.

## Which line

- The D1 line cools one atom on the axis <!--v:ratio_high-->2.0<!--/v--> to <!--v:ratio_low-->3.9<!--/v--> times better than the D2 line.
- Both lines work near 60 mG and between about 25 and 45 G. The high field empties |1,0⟩ without a pump.
- The D2 line needs an AOM near 100 MHz and a weaker reflection. Its light can come from the 780 nm laser system of the magneto-optical trap.

These values hold for one atom on the axis. The moving cloud adds the light and the lattice of the whole core.

## References

1. D. A. Steck, *Rubidium 87 D Line Data*, revision 2.3.4 (2025), available online at https://steck.us/alkalidata.
