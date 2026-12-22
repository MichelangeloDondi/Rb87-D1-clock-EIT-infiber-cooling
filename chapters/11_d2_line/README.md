# 11. The D2 line

<!-- begin nav -->
[← 10. Quantum trajectories](../10_trajectories/README.md) · [All chapters](../../README.md#chapters) · [Index](../../docs/INDEX.md) · [12. Optical pumping with an additional laser →](../12_pump_laser/README.md)
<!-- end nav -->

The chapters before this one cool on the D1 line at 795 nm, the simpler model system. This chapter moves the same four tones to the D2 line at 780 nm, where the lasers of the apparatus already work. Which line cools better, at which magnetic field, and which is easier to build? One atom sits on the fiber axis in the model of [chapter 7](../07_f1_interference/README.md). One laser, one electro-optic modulator (EOM) and one acousto-optic modulator (AOM) still make every tone. Only the settings are searched again.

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

*Table 11.1. The two lines of ⁸⁷Rb for the clock pair and the four tones. Line strengths are in units of the squared reduced dipole matrix element of the D1 line [1]. κ_p and κ_c are the couplings of the probe and of the control through |1′,0⟩ relative to those through |2′,0⟩ ([Sect. T.25](../../theory/four_paths.md#t25-two-excited-hyperfine-levels-four-paths)).*

The lattice adds a second difference. A level with J = 3/2 has a tensor polarizability, here α₂ = <!--v:alpha2-->+550.6<!--/v--> a.u. beside the scalar α₀ = <!--v:alpha0-->−1121.1<!--/v--> a.u. at 1064 nm. For light polarized across the fiber this term couples m_J to m_J ± 2 and splits 5P₃/₂ by ±<!--v:tensor_split-->8.96<!--/v--> MHz at an antinode on the axis. The chapter uses two models of it.

| Model | Tensor light shift | Internal states | Use |
|---|---|---|---|
| Block model, that of chapter 7 | its part diagonal in m_J | the two Λ systems coherent, every other coupling eliminated | the searches at each field, Table 11.4 and Fig. 11.3 |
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

A negative field is worse on both lines, by a factor of at least <!--v:neg_d1-->3.4<!--/v--> on the D1 line and <!--v:neg_d2-->3.6<!--/v--> on the D2 line. The high field also empties |1,0⟩ (Fig. 11.2b, [below](#emptying-of-10-at-high-field)). There <!--v:pop_high_d2-->92 to 96<!--/v--> percent of the atoms on the D2 line are in |1,−1⟩ after 10 ms, against <!--v:pop_low_d2-->48<!--/v--> percent near zero field.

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

The D1 line cools better at both fields. Near zero field ⟨n⟩ is <!--v:ratio_low-->3.9<!--/v--> times lower than on the D2 line, and at high field <!--v:ratio_high-->2.0<!--/v--> times. The D2 line is easier to build. Its F = 2 repumper sits below the control by the smaller hyperfine interval of 5P₃/₂, so that the AOM runs at <!--v:aom_d2-->99 to 109<!--/v--> MHz instead of <!--v:aom_d1-->488<!--/v--> MHz. One atom on the axis also needs less light back from the double pass there. Its three optima have R = <!--v:R_d2_low-->0.31<!--/v-->, <!--v:R_d2_high-->0.20<!--/v--> and <!--v:R_d2_top-->0.09<!--/v-->, against the bound of 0.5 that the D1 line reaches. In the moving cloud the D2 line reaches this bound as well ([below](#the-moving-cloud)).

Why does the D2 line cool less? In |1,−1⟩ itself its atoms stay at ⟨n⟩ = <!--v:n1m1_d2-->1.5 × 10⁻²<!--/v--> near zero field, against <!--v:n1m1_d1-->1.6 × 10⁻³<!--/v--> on the D1 line. The control and the probe reach |1′,0⟩, |0′,0⟩ and |3′,0⟩ from the same detuning as |2′,0⟩, and no superposition of the clock states is dark on all of these paths ([Sect. T.26](../../theory/four_paths.md#t26-no-exact-dark-state)).

## Emptying of |1,0⟩ at high field

At high field |1,0⟩ is nearly empty on both lines (Table 11.2). Table 11.3 gives the two effects that empty it.

- **The probe.** Near zero field the second Λ system is close to two-photon resonance. Its dark state of |1,0⟩ and |2,+2⟩ then protects the atoms in |1,0⟩. At high field the Zeeman shift detunes it by tens of megahertz, and the probe scatters from |1,0⟩ freely.
- **The F = 1 repumper on the D2 line.** In a free atom without a field no light takes F = 1 to F′ = 3. The tensor light shift opens these transitions a little. The field opens |1,0⟩ → |3′,−1⟩ further, since it mixes F′ = 3 with F′ = 2. Its line strength at the two optima is <!--v:open_high-->9<!--/v--> and <!--v:open_top-->27<!--/v--> times the one near zero field. At both optima the search placed the F = 1 repumper within <!--v:rep_near-->0.5<!--/v--> MHz of this transition. This tone does little near zero field and here pumps |1,0⟩ at up to <!--v:rep_rate-->5.2 × 10⁴<!--/v--> s⁻¹.

<!-- begin emptying -->
| | D1, near zero field | D1, high field | D2, near zero field | D2, high field | D2, second high field |
|---|---|---|---|---|---|
| magnetic field B | 60 mG | 43.0 G | 64 mG | 24.8 G | 44.9 G |
| two-photon detuning of the second Λ system | −53 kHz | −60 MHz | −39 kHz | −35 MHz | −63 MHz |
| probe on \|1,0⟩ → F′ = 2 alone (s⁻¹) | 3.5 × 10³ | 2.7 × 10⁴ | 1.8 × 10³ | 8.5 × 10³ | 7.0 × 10³ |
| line strength of \|1,0⟩ → F′ = 3 in σ⁻ light | no such level | no such level | 1.8 × 10⁻⁴ | 1.6 × 10⁻³ | 4.7 × 10⁻³ |
| F = 1 repumper, detuning from its strongest line |  |  | −13.9 MHz | +0.3 MHz | +0.5 MHz |
| rate of the F = 1 repumper on F′ = 3 (s⁻¹) |  |  | 2.0 × 10¹ | 5.3 × 10³ | 5.2 × 10⁴ |
| atoms in \|1,0⟩ after 10 ms | 16 percent | 0.48 percent | 43 percent | 2.6 percent | 0.6 percent |
<!-- end emptying -->

*Table 11.3. The light on |1,0⟩ at the optima of Table 11.2, on the D2 line with the whole tensor light shift. The two-photon detuning is that of the probe and the control on |1,0⟩ and |2,+2⟩. The rate of the probe is that of a single tone, without the dark state. The line strengths are in units of the squared reduced dipole matrix element of the D1 line.*

## Single levels and the tensor light shift

Table 11.4 leaves out one feature of the D2 line at a time. With the tones held, ⟨n⟩ changes by the light shifts and the scattering of that feature together. With the tones set again, the light shifts are followed and the change is that of the scattering and of the lost paths.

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

*Table 11.4. ⟨n⟩ after 10 ms at the two optima of the D2 line with one feature left out, in the block model. The last row adds the whole tensor term in the coherent model.*

The two neighbors of F′ = 2 act in different ways.

- **F′ = 3 shifts the levels.** A model without it sets the lasers wrong. At the tones of the whole model ⟨n⟩ then rises <!--v:f3_held-->5.4 to 67<!--/v--> times. With the tones set again it is only <!--v:f3_set-->1.0 to 1.5<!--/v--> times higher.
- **F′ = 1 repumps.** The F = 2 repumper returns the atoms through this level. Without it ⟨n⟩ rises <!--v:f1_off-->1.9 to 13<!--/v--> times, whether the tones are held or set again.

F′ = 0 raises ⟨n⟩ by at most <!--v:f0_off-->6<!--/v--> percent. The cycling transition changes it by at most <!--v:cycling-->2<!--/v--> percent, since the F = 2 repumper empties |2,−2⟩.

## The frequencies of the two modulators

The probe leaves the control by ν_p − ν_c = f_EOM + f_A, where f_A = −2f_AOM is the shift of the double pass at the drive frequency f_AOM. A step of the EOM that the AOM follows with half its size therefore leaves the Raman detuning unchanged (Fig. 11.3).

![The mean axial occupation against steps of the two modulator frequencies](images/fig3_rf.png)

*__Fig. 11.3. ⟨n⟩ after 10 ms against steps of the EOM frequency and of the AOM shift f_A, near zero field, relative to its value without steps.__ (a) The D1 line. (b) The D2 line. The black dashed line marks f_EOM + f_A constant. The white lines are the contours 1.1 (solid) and 2 (dashed). Every other setting is held.*

Along that line a step of 40 kHz changes ⟨n⟩ by at most <!--v:rf_along-->0.01<!--/v--> percent on either line. A step of <!--v:rf_step-->10<!--/v--> kHz of one modulator alone raises it by <!--v:rf_across_d1-->10<!--/v--> percent on the D1 line and by <!--v:rf_across_d2-->5<!--/v--> percent on the D2 line. One synthesizer that drives both modulators through a fixed ratio thus removes its own slow drift from the Raman detuning. The search for the resonance can scan f_EOM alone and leave the AOM at its best diffraction efficiency.

## The moving cloud

The atoms of the fiber are spread over the core and move through it. Their lattice and their light change along each orbit, as in [chapter 10](../10_trajectories/README.md). The search therefore runs again in the cloud. It starts from every minimum of Table 11.2 in the fast model of [chapter 9](../09_radial_motion/README.md), and the best candidates are followed with quantum trajectories. On the D2 line these hold the whole tensor light shift ([validation](VALIDATION.md#d-the-cloud)). Table 11.5 compares the two lines in both regions of the field. On the D1 line near zero field the settings are those of chapter 10.

<!-- begin cloud -->
| | D1 line, near zero field | D1 line, high field | D2 line, near zero field | D2 line, high field |
|---|---|---|---|---|
| magnetic field B | 55 mG | 47.5 G | 144 mG | 29.7 G |
| detuning of the control Δ/2π | 38 MHz | 57 MHz | 25 MHz | 48 MHz |
| probe ratio Ω_p/Ω_c | 0.113 | 0.128 | 0.069 | 0.126 |
| AOM: drive frequency | 478 MHz | 363 MHz | 113 MHz | 99 MHz |
| back-reflection R | 0.50 | 0.50 | 0.50 | 0.50 |
| **⟨n⟩ after 10 ms** | **(1.68 ± 0.07) × 10⁻²** | **(3.06 ± 0.13) × 10⁻²** | **(7.45 ± 0.13) × 10⁻²** | **(6.27 ± 0.14) × 10⁻²** |
| P₀ | 0.985 | 0.979 | 0.939 | 0.951 |
| atoms lost: at the wall, spilled, by recoil | 2.0 percent: 0.6, 1.3, 0.1 | 5.9 percent: 2.9, 2.5, 0.5 | 4.7 percent: 3.3, 1.3, 0.2 | 5.2 percent: 3.5, 1.5, 0.3 |
| photons per atom | 23 | 45 | 79 | 83 |
| atoms in \|1,−1⟩, and their ⟨n⟩ | 85 percent, 9.4 × 10⁻³ | 97 percent, 2.0 × 10⁻² | 11 percent, 1.3 × 10⁻¹ | 91 percent, 4.5 × 10⁻² |
| atoms in \|1,0⟩, and their ⟨n⟩ | 11 percent, 3.4 × 10⁻² | 0.58 percent, 5.3 × 10⁻¹ | 74 percent, 4.3 × 10⁻² | 2.4 percent, 2.8 × 10⁻¹ |
<!-- end cloud -->

*Table 11.5. The moving cloud after 10 ms on both lines, from 200/30 µK with every atom in |1,−1⟩. ⟨n⟩ is the mean over the atoms still trapped, with its standard error from 20,000 trajectories. The clouds of the D2 line hold the whole tensor light shift.*

![The mean occupation and the lost atoms against the cooling time on both lines](images/fig4_cloud.png)

*__Fig. 11.4. The moving cloud on both lines.__ (a) ⟨n⟩ of the atoms still trapped against the cooling time, with its standard error. (b) The atoms lost since the light was switched on.*

In the cloud the D2 line reaches ⟨n⟩ = <!--v:cloud_d2-->(6.27 ± 0.14) × 10⁻²<!--/v--> <!--v:cloud_field-->at high field<!--/v-->, <!--v:cloud_ratio-->3.7<!--/v--> times the <!--v:cloud_d1-->(1.68 ± 0.07) × 10⁻²<!--/v--> of the D1 line. Its atoms scatter <!--v:cloud_photons_d2-->83<!--/v--> photons in 10 ms against <!--v:cloud_photons_d1-->23<!--/v-->, and the recoil drives more of them to the wall. The losses are <!--v:cloud_lost_d2-->5.2<!--/v--> percent against <!--v:cloud_lost_d1-->2.0<!--/v--> percent.

The two regions of the field differ on the two lines. On the D1 line the high field raises ⟨n⟩ by a factor of <!--v:cloud_d1_factor-->1.8<!--/v--> and the losses to <!--v:cloud_lost_d1_high-->5.9<!--/v--> percent. On the D2 line it is the other way around. ⟨n⟩ is <!--v:cloud_d2_low-->(7.45 ± 0.13) × 10⁻²<!--/v--> near zero field and <!--v:cloud_d2_high-->(6.27 ± 0.14) × 10⁻²<!--/v--> at high field.

The tensor light shift explains it. Near zero field it mixes excited sublevels whose m differ by two, so that the probe links |1,−1⟩ and |1,+1⟩. At <!--v:low_B-->64<!--/v--> mG these two lie less than 0.1 MHz apart, within the width of the narrow resonance. The dark state of |1,−1⟩ is then no longer dark. |1,0⟩ has no partner at m ± 2 in F = 1, and the atoms collect there. At the optimum that the block model finds near zero field, the whole tensor term raises ⟨n⟩ from <!--v:cloud_block_n-->(5.41 ± 0.25) × 10⁻²<!--/v--> to <!--v:cloud_full_n-->(9.45 ± 0.39) × 10⁻²<!--/v-->. The atoms in |1,−1⟩ fall from <!--v:cloud_block_home-->62<!--/v--> to <!--v:cloud_full_home-->20<!--/v--> percent, and those in |1,0⟩ rise to <!--v:cloud_full_zero-->67<!--/v--> percent. At tens of gauss the Zeeman shift separates the two sublevels.

### Tolerance to the field

The clouds of Table 11.5 hold the field at one value. Table 11.6 moves it along the fiber by a small error while every tone keeps its frequency and its power.

<!-- begin cloud_field -->
| Error of the field | −40 mG | −20 mG | −10 mG | +10 mG | +20 mG | +40 mG |
|---|---|---|---|---|---|---|
| D1 line, near zero field | +39 ± 7 percent | +12 ± 5 percent | 0 ± 5 percent | +4 ± 5 percent | +11 ± 5 percent | +235 ± 18 percent |
| D2 line, near zero field | +29 ± 5 percent | +5 ± 5 percent | −1 ± 4 percent | 0 ± 4 percent | +9 ± 4 percent | +31 ± 4 percent |

| Error of the field | −1 G | −0.3 G | +0.3 G | +1 G |
|---|---|---|---|---|
| D1 line, high field | +108 ± 12 percent | +3 ± 7 percent | −3 ± 7 percent | +44 ± 8 percent |
| D2 line, high field | +26 ± 6 percent | +5 ± 5 percent | 0 ± 5 percent | +15 ± 5 percent |
<!-- end cloud_field -->

*Table 11.6. The change of ⟨n⟩ of the four clouds, averaged between 7 and 10 ms, when the field errs and every tone is held. The errors are those of the pairs of trajectories, <!--v:field_count_d1-->4,400<!--/v--> on the D1 line and <!--v:field_count_d2-->2,200<!--/v--> on the D2 line.*

Near zero field an error of 20 mG changes ⟨n⟩ by at most <!--v:held_d1_20-->12<!--/v--> percent on the D1 line and <!--v:held_d2_20-->9<!--/v--> percent on the D2 line. An error of 40 mG raises it by up to <!--v:held_d1_40-->235<!--/v--> and <!--v:held_d2_40-->31<!--/v--> percent. At high field an error of 0.3 G changes ⟨n⟩ by no more than the statistical error. An error of 1 G, two to three percent of the field, raises it by up to <!--v:held_d1_high_1G-->108<!--/v--> percent on the D1 line and <!--v:held_d2_high_1G-->26<!--/v--> percent on the D2 line.

These errors point along the fiber. [Chapter 7](../07_f1_interference/README.md#magnetic-field-robustness) computes a field across the fiber for one atom on the axis.

## Choice of the line

- The D1 line cools better: <!--v:ratio_high-->2.0<!--/v--> to <!--v:ratio_low-->3.9<!--/v--> times for one atom on the axis, and <!--v:cloud_ratio-->3.7<!--/v--> times in the moving cloud.
- On the D1 line the cloud cools best near zero field, where the field must hold to about 20 mG. On the D2 line it cools best at tens of gauss, where |1,0⟩ stays nearly empty without a pump.
- The D2 line is easier to build. Its AOM runs near 100 MHz, and its light can come from the 780 nm laser system of the magneto-optical trap.

[Chapter 12](../12_pump_laser/README.md) empties |1,0⟩ with a further laser, which frees the choice of the field. [Chapter 13](../13_second_drive/README.md) empties it with a second tone on the EOM. On the D2 line that is the design to build now, since one 780 nm laser makes all its light.

## References

1. D. A. Steck, *Rubidium 87 D Line Data*, revision 2.3.4 (2025), available online at https://steck.us/alkalidata.
