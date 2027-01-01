# 11. The D2 line

<!-- begin nav -->
[← 10. Quantum trajectories](../10_trajectories/README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [12. Optical pumping with an additional laser →](../12_pump_laser/README.md)
<!-- end nav -->

The earlier chapters cool on the D1 line at 795 nm, the simpler model system. This chapter moves the same four tones to the D2 line at 780 nm, for which the apparatus has the lasers. It compares the two lines against the magnetic field, for one atom and for the moving cloud. One atom is on the fiber axis in the model of [chapter 7](../07_f1_interference/README.md). One laser, one electro-optic modulator (EOM) and one acousto-optic modulator (AOM) still make every tone. Only the settings are optimized again.

## The excited level of the D2 line

The level 5P₃/₂ has four hyperfine levels, F′ = 0 to 3, against two on the D1 line. They lie close together. F′ = 1 is <!--v:gap12-->157<!--/v--> MHz below F′ = 2, against <!--v:gap12_d1-->817<!--/v--> MHz on the D1 line, and F′ = 3 is <!--v:gap23-->267<!--/v--> MHz above it. A tone meant for one of them therefore drives the others too. The transition |2,−2⟩ → |3′,−3⟩ also returns every atom to its start, so that light near it scatters without end.

![The excited sublevels of the D1 and the D2 line on one frequency scale](../../images/lines.png)

*The excited levels of the D1 line (a) and of the D2 line (b), from [Design choices](../../docs/DESIGN.md#transition). Each sublevel is drawn without the light of the lattice (gray) and at an antinode on the axis (thick).*

The clock legs through |2′,0⟩ have the same line strengths on both lines, 1/12 and 1/4. The legs through |1′,0⟩ differ. Relative to those through |2′,0⟩ the probe and the control couple with κ_p = +1 and κ_c = −1 on the D1 line, and with +√5 and −1/√5 on the D2 line ([Sect. T.25](../../theory/four_paths.md#t25-two-excited-hyperfine-levels-four-paths)). On the D2 line the probe alone also reaches |0′,0⟩, and the control alone reaches |3′,0⟩ and |3′,−3⟩.

The lattice adds a second difference. A level with J = 3/2 has a tensor polarizability, here α₂ = <!--v:alpha2-->+550.6<!--/v--> a.u. beside the scalar α₀ = <!--v:alpha0-->−1121.1<!--/v--> a.u. at 1064 nm. For light polarized across the fiber this term couples m_J to m_J ± 2 and splits 5P₃/₂ by ±<!--v:tensor_split-->8.96<!--/v--> MHz at an antinode on the axis.

The chapter uses two models of it, derived in the [appendix](APPENDIX.md). The block model is that of chapter 7. It keeps the part of the tensor light shift diagonal in m_J and the coherence of the two Λ systems, and it serves the searches. The coherent model keeps the whole term and all 24 sublevels in one density matrix. The paths of a photon through the four hyperfine levels then interfere ([chapter 13](../13_second_drive/README.md#interference-of-the-scattering-paths)). It gives the values of the D2 line in Fig. 11.2. Fig. 11.1 shows the four tones on the sublevels of the D2 line.

![The level scheme of the D2 line with the four tones](images/fig1_scheme.png)

*__Fig. 11.1. The four tones on the D2 line at its optimum near zero field, in the block model.__ (a) The sublevels of 5S₁/₂ and 5P₃/₂ with the tones of its optimum. (b to g) Each hyperfine level enlarged, with its light shift and its Zeeman shift. The table under the scheme gives the Rabi frequency and the detuning of every transition.*

## The magnetic field

The field along the fiber sets the detunings of the two Λ systems from their two-photon resonances and mixes the excited sublevels. Fig. 11.2 shows ⟨n⟩ after 10 ms against the field. The other six settings are optimized again at each of its <!--v:fields-->62<!--/v--> values, so that each point is the best cooling at that field. With the full tensor light shift the Raman resonance moves, and the two-photon detuning is searched once more.

![The mean axial occupation against the magnetic field on both lines](images/fig2_field.png)

*__Fig. 11.2. The cooling against the magnetic field on the two lines, with the other settings optimized again at each field.__ (a) ⟨n⟩ after 10 ms on the D1 line and on the D2 line, the latter in the block model and with the full tensor light shift. The field axis is linear between −1 and +1 G and logarithmic beyond. (b) The populations of |1,−1⟩ and |1,0⟩ after 10 ms at the same settings.*

Both lines have their lowest ⟨n⟩ near zero field and at high field. At about 60 mG, ⟨n⟩ is <!--v:d1_low-->5.2 × 10⁻³<!--/v--> on the D1 line and <!--v:d2_low-->1.6 × 10⁻²<!--/v--> on the D2 line. The minimum is narrow. At <!--v:peak_B-->0.5<!--/v--> G ⟨n⟩ is <!--v:d1_peak-->10<!--/v--> times higher on the D1 line and <!--v:d2_peak_block-->5.7<!--/v--> times higher on the D2 line in the block model, with six settings optimized on both.

At high field the minima are broader. The D1 line reaches <!--v:d1_high-->7.6 × 10⁻³<!--/v--> at <!--v:d1_high_B-->43<!--/v--> G, below the <!--v:d1_ch7-->8.2 × 10⁻³<!--/v--> of chapter 7 at <!--v:d1_ch7_B-->30<!--/v--> G. The D2 line has two minima, <!--v:d2_high-->1.6 × 10⁻²<!--/v--> at <!--v:d2_high_B-->23<!--/v--> G and <!--v:d2_top-->1.6 × 10⁻²<!--/v--> at <!--v:d2_top_B-->45<!--/v--> G. A negative field raises ⟨n⟩ on both lines, by a factor of at least <!--v:neg_d1-->3.4<!--/v--> on the D1 line and <!--v:neg_d2-->3.6<!--/v--> on the D2 line.

The high field empties |1,0⟩ (Fig. 11.2b). On the D2 line <!--v:pop_high_d2-->91 to 96<!--/v--> percent of the atoms are then in |1,−1⟩, against <!--v:pop_low_d2-->48<!--/v--> percent near zero field.

## The optima of the two lines

The D1 line gives the lower ⟨n⟩ at both fields. Near zero field ⟨n⟩ is <!--v:ratio_low-->3.1<!--/v--> times lower than on the D2 line, and at high field <!--v:ratio_high-->2.1<!--/v--> times. The F = 2 repumper of the D2 line lies below the control by the smaller hyperfine interval of 5P₃/₂, so that the AOM runs at <!--v:aom_d2-->100 to 111<!--/v--> MHz, compared with <!--v:aom_d1-->488<!--/v--> MHz. At high field one atom on the axis also needs less returned light, R = <!--v:R_d2_high-->0.24<!--/v--> and <!--v:R_d2_top-->0.07<!--/v-->. Near zero field R reaches its bound of <!--v:R_d2_low-->0.50<!--/v-->. In the moving cloud both lines reach the bound of 0.5.

The neighbors of F′ = 2 limit the cooling on the D2 line. In |1,−1⟩ itself its atoms stay at ⟨n⟩ = <!--v:n1m1_d2-->1.4 × 10⁻²<!--/v--> near zero field, against <!--v:n1m1_d1-->1.6 × 10⁻³<!--/v--> on the D1 line. The control and the probe reach |1′,0⟩, |0′,0⟩ and |3′,0⟩ from the same detuning as |2′,0⟩, and no superposition of the clock states is dark on all of these paths ([Sect. T.26](../../theory/four_paths.md#t26-no-exact-dark-state)).

<details>
<summary><b>The settings of the optima on the axis and in the cloud (Table 11.1)</b></summary>

<!-- begin optima -->
| Setting | D1, axis | D1, axis | D2, axis | D2, axis | D2, axis | D1, cloud | D1, cloud | D2, cloud | D2, cloud |
|---|---|---|---|---|---|---|---|---|---|
| magnetic field B | 60 mG | 43.0 G | 60 mG | 23.5 G | 45.3 G | 55 mG | 47.5 G | 57 mG | 29.7 G |
| detuning of the control Δ/2π (MHz) | 45 | 59 | 35 | 55 | 37 | 38 | 57 | 33 | 48 |
| probe ratio Ω_p/Ω_c | 0.068 | 0.070 | 0.041 | 0.048 | 0.111 | 0.113 | 0.128 | 0.092 | 0.107 |
| control Ω_c/2π (MHz) | 7.6 | 8.7 | 6.3 | 8.1 | 6.4 | 7.7 | 9.4 | 6.5 | 8.1 |
| two-photon detuning δ_eff/2π (kHz) | +32 | +50 | −3 | +36 | +31 | +8 | +28 | −34 | +30 |
| EOM frequency (MHz) | 7810 | 7567 | 7056 | 7034 | 7035 | 7791 | 7561 | 7054 | 7033 |
| EOM index β | 0.33 | 0.32 | 0.19 | 0.19 | 0.53 | 0.53 | 0.56 | 0.45 | 0.26 |
| AOM drive frequency (MHz) | 488 | 366 | 111 | 100 | 100 | 478 | 363 | 109 | 99 |
| back-reflection R | 0.50 | 0.50 | 0.50 | 0.24 | 0.07 | 0.50 | 0.50 | 0.50 | 0.50 |
<!-- end optima -->

*Table 11.1. The settings of the lowest points of Fig. 11.2 with every setting free, and those of the [moving clouds](#the-moving-cloud). The drive frequency of the AOM is |f_A|/2, in a double pass. On the D2 line the settings hold for the full tensor light shift, and Fig. 11.1 shows those of the block model near zero field.*

</details>

## Emptying of |1,0⟩ at high field

At high field |1,0⟩ is nearly empty on both lines, and two effects empty it. The first is the probe. Near zero field the second Λ system is close to two-photon resonance, and its dark state of |1,0⟩ and |2,+2⟩ protects the atoms in |1,0⟩. At high field the Zeeman shift detunes it by tens of megahertz, and the probe scatters from |1,0⟩ freely.

The second effect is a line that a free atom without a field does not have (Fig. 11.3a). No light takes F = 1 to F′ = 3 there, because the total angular momentum may change by one at most. In a field F is no longer a good quantum number. The field mixes the hyperfine levels of the same m, so that the state named |3′,−1⟩ contains a part of |2′,−1⟩, to which σ⁻ light couples |1,0⟩. No selection rule is broken. The mixing grows as the field over the hyperfine interval of <!--v:gap23-->267<!--/v--> MHz, and the line strength as its square. The tensor light shift of the lattice mixes the levels as well and opens the line a little near zero field.

![The line strength of the transition from 1,0 to F′ = 3 against the field, and the rates that empty 1,0 at the optima](images/fig3_emptying.png)

*__Fig. 11.3. Excitation of |1,0⟩ by the tones.__ (a) The line strength of |1,0⟩ → F′ = 3 in σ⁻ light on the D2 line, at an antinode of the lattice and without its light. It is in units of the squared reduced dipole matrix element of the D1 line. The stars mark the optima. (b) The rates at which the probe alone and the F = 1 repumper excite |1,0⟩ at each optimum, with the atoms that stay there. The probe is taken without the dark state.*

At the two optima at high field the line strength is <!--v:open_high-->8<!--/v--> and <!--v:open_top-->27<!--/v--> times the one near zero field. At both the search placed the F = 1 repumper within <!--v:rep_near-->0.6<!--/v--> MHz of this transition. This tone does little near zero field and here pumps |1,0⟩ at up to <!--v:rep_rate-->8.6 × 10⁴<!--/v--> s⁻¹ (Fig. 11.3b).

## Single levels and the tensor light shift

Fig. 11.4 leaves out one feature of the D2 line at a time. With the tones held, ⟨n⟩ changes by the light shifts and the scattering of that feature together. With the tones set again, the light shifts are followed and the change is that of the scattering and of the lost paths.

![The mean axial occupation on the D2 line with one feature left out](images/fig4_couplings.png)

*__Fig. 11.4. The weight of each feature of the D2 line.__ ⟨n⟩ after 10 ms at the two optima when one feature is left out, over its value in the block model, with the tones held and set again. The last row adds the whole tensor term in the coherent model.*

The two neighbors of F′ = 2 act in different ways. F′ = 3 shifts the levels, and a model without it sets the lasers wrong. At the tones of the block model ⟨n⟩ then rises <!--v:f3_held-->5.4 to 67<!--/v--> times, and with the tones set again only <!--v:f3_set-->1.0 to 1.5<!--/v--> times. F′ = 1 repumps, since the F = 2 repumper returns the atoms through this level. Without it ⟨n⟩ rises <!--v:f1_off-->1.9 to 13<!--/v--> times, whether the tones are held or set again.

F′ = 0 raises ⟨n⟩ by at most <!--v:f0_off-->6<!--/v--> percent. The cycling transition changes it by at most <!--v:cycling-->2<!--/v--> percent, since the F = 2 repumper empties |2,−2⟩.

## The frequencies of the two modulators

The probe leaves the control by ν_p − ν_c = f_EOM + f_A, where f_A = −2f_AOM is the shift of the double pass at the drive frequency f_AOM. A step of the EOM that the AOM follows with half its size therefore leaves the Raman detuning unchanged (Fig. 11.5).

![The mean axial occupation against steps of the two modulator frequencies](images/fig5_rf.png)

*__Fig. 11.5. ⟨n⟩ after 10 ms against steps of the EOM frequency and of the AOM shift f_A, near zero field, relative to its value without steps.__ (a) The D1 line. (b) The D2 line. The black dashed line marks f_EOM + f_A constant. The white lines are the contours 1.1 (solid) and 2 (dashed). Every other setting is held.*

Along that line a step of 40 kHz changes ⟨n⟩ by at most <!--v:rf_along-->0.01<!--/v--> percent on either line. A step of <!--v:rf_step-->10<!--/v--> kHz of one modulator alone raises it by <!--v:rf_across_d1-->10<!--/v--> percent on the D1 line and by <!--v:rf_across_d2-->5<!--/v--> percent on the D2 line. With one reference clock for both synthesizers the Raman detuning drifts only by the relative drift of this clock times f_EOM + f_A ≈ 6.83 GHz. The search for the resonance can scan f_EOM alone and leave the AOM at its best diffraction efficiency.

## The moving cloud

The atoms of the fiber are spread over the core and move through it. Their lattice and their light change along each orbit, as in [chapter 10](../10_trajectories/README.md). The search therefore runs again in the cloud. It starts from every minimum of Fig. 11.2 in the fast model of [chapter 9](../09_radial_motion/README.md), and the best candidates are followed with quantum trajectories. On the D2 line these hold the whole tensor light shift ([validation](VALIDATION.md#d-the-cloud)). On the D1 line near zero field the settings are those of chapter 10. Fig. 11.6 compares the two lines in both regions of the field.

![The mean occupation and the lost atoms against the cooling time on both lines](images/fig6_cloud.png)

*__Fig. 11.6. The moving cloud on both lines.__ (a) ⟨n⟩ of the atoms still trapped against the cooling time, with its standard error from 20,000 trajectories. (b) The atoms lost since the light was switched on. Every atom starts in |1,−1⟩ at 200/30 µK.*

In the cloud the D2 line reaches ⟨n⟩ = <!--v:cloud_d2-->(4.70 ± 0.11) × 10⁻²<!--/v--> <!--v:cloud_field-->near zero field<!--/v-->, <!--v:cloud_ratio-->2.8<!--/v--> times the <!--v:cloud_d1-->(1.68 ± 0.07) × 10⁻²<!--/v--> of the D1 line. Its atoms scatter <!--v:cloud_photons_d2-->62<!--/v--> photons in 10 ms against <!--v:cloud_photons_d1-->23<!--/v-->, and the recoil drives more of them to the wall. The losses are <!--v:cloud_lost_d2-->3.3<!--/v--> percent against <!--v:cloud_lost_d1-->2.0<!--/v--> percent, most of them at the wall of the core.

The two regions of the field differ on the two lines. On the D1 line the high field raises ⟨n⟩ by a factor of <!--v:cloud_d1_factor-->1.8<!--/v--> and the losses to <!--v:cloud_lost_d1_high-->5.9<!--/v--> percent. On the D2 line the two regions differ less. ⟨n⟩ is <!--v:cloud_d2_low-->(4.70 ± 0.11) × 10⁻²<!--/v--> near zero field and <!--v:cloud_d2_high-->(5.54 ± 0.16) × 10⁻²<!--/v--> at high field. Fig. 11.7 shows where the atoms are.

![The atoms of the four clouds in each sublevel and the part of the mean occupation that they carry](images/fig7_sublevels.png)

*__Fig. 11.7. The sublevels of the four clouds after 10 ms.__ (a) The atoms in |1,−1⟩, in |1,0⟩ and in the other sublevels. (b) The part of ⟨n⟩ that each group carries, its population times its own ⟨n⟩.*

Near zero field <!--v:low_zero-->42<!--/v--> percent of the atoms of the D2 line end in |1,0⟩, against <!--v:low_zero_d1-->11<!--/v--> percent on the D1 line. An atom on the axis leaves |1,−1⟩ within 0.2 ms with a probability of <!--v:empt_d2-->24<!--/v--> percent, against <!--v:empt_d1-->3<!--/v--> percent on the D1 line. The probabilities for |1,0⟩ lie closer, at <!--v:empt_d2_zero-->18<!--/v--> and <!--v:empt_d1_zero-->17<!--/v--> percent.

The levels near F′ = 2 cause the difference, above all F′ = 3. With F′ = 2 alone and the same tones the probability for |1,−1⟩ on the D2 line falls to <!--v:empt_alone-->9<!--/v--> percent, and without F′ = 3 to <!--v:empt_f3-->7<!--/v--> percent. The mixing of the excited sublevels by the tensor light shift has a smaller effect. Without it the probability is <!--v:empt_mixing-->17<!--/v--> percent.

The mixing also moves the best settings, since the control then shifts |2,+1⟩ through three excited eigenstates, compared with one in the block model. At the optimum of the block model near zero field, the whole tensor term raises ⟨n⟩ from <!--v:cloud_block_n-->(5.64 ± 0.25) × 10⁻²<!--/v--> to <!--v:cloud_full_n-->(8.92 ± 0.35) × 10⁻²<!--/v-->. This cloud is therefore searched with the whole term from the start ([validation](VALIDATION.md#d-the-cloud)).

### Tolerance to the field

Fig. 11.8 moves the field along the fiber by a small error while every tone keeps its frequency and its power.

![The mean occupation of the four clouds against the error of the field](images/fig8_tolerance.png)

*__Fig. 11.8. The clouds and an error of the field.__ ⟨n⟩ between 7 and 10 ms over its value without an error, with every tone held. (a) Near zero field. (b) At high field. The bars are the standard errors of the pairs of trajectories, <!--v:field_count_d1-->4,400<!--/v--> on the D1 line and <!--v:field_count_d2-->2,200<!--/v--> on the D2 line.*

Near zero field an error of 20 mG changes ⟨n⟩ by at most <!--v:held_d1_20-->12<!--/v--> percent on the D1 line and <!--v:held_d2_20-->26<!--/v--> percent on the D2 line. An error of 40 mG raises it by up to <!--v:held_d1_40-->235<!--/v--> and <!--v:held_d2_40-->187<!--/v--> percent. At high field an error of 0.3 G changes ⟨n⟩ by no more than the statistical error. An error of 1 G, two to three percent of the field, raises it by up to <!--v:held_d1_high_1G-->108<!--/v--> percent on the D1 line and <!--v:held_d2_high_1G-->35<!--/v--> percent on the D2 line.

These errors point along the fiber. [Chapter 7](../07_f1_interference/README.md#tolerance-to-the-magnetic-field) computes a field across the fiber for one atom on the axis.

## Choice of the line

The D1 line gives the lower ⟨n⟩, by a factor of <!--v:ratio_high-->2.1<!--/v--> to <!--v:ratio_low-->3.1<!--/v--> for one atom on the axis and <!--v:cloud_ratio-->2.8<!--/v--> in the moving cloud (Figs. 11.2 and 11.6). Its cloud has the lowest ⟨n⟩ near zero field, where the field must hold within about 20 mG. On the D2 line the cloud cools nearly as well at tens of gauss as near zero field. There |1,0⟩ stays nearly empty without a pump, and the field may deviate by some tenths of a gauss. The light of the D2 line is easier to make. Its AOM runs near 100 MHz, and its light can come from the 780 nm laser system of the magneto-optical trap.

[Chapter 12](../12_pump_laser/README.md) empties |1,0⟩ with a further laser, which frees the choice of the field. [Chapter 13](../13_second_drive/README.md) empties it with a second tone on the EOM. On the D2 line one 780 nm laser then makes all the light, as in the design to build now ([chapter 14](../14_polarization/README.md#optimized-light-at-each-purity)).

## References

1. D. A. Steck, *Rubidium 87 D Line Data*, revision 2.3.4 (2025), available online at https://steck.us/alkalidata.
