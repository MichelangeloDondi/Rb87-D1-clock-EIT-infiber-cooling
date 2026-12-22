# 7. F′ = 1 interference

<!-- begin nav -->
[← 6. Second dark resonance](../06_second_dark_state/README.md) · [All chapters](../../README.md#chapters) · [Index](../../docs/INDEX.md) · [8. Frozen three-dimensional cloud →](../08_cloud/README.md)
<!-- end nav -->

Chapters 3 to 6 eliminate the couplings to F′ = 1 adiabatically. This chapter adds the paths through |1′,0⟩ and |1′,+1⟩ coherently to those through |2′,0⟩ and |2′,+1⟩, in both Λ systems. The two paths of each system interfere, and neither system keeps an exact dark state. The paths through F′ = 1 lie <!--v:hfs-->816.66<!--/v--> MHz further from resonance than those through F′ = 2. Re-optimizing lowers the detuning Δ/2π of the control from <!--v:Delta_prev-->49.0<!--/v--> to <!--v:Delta-->45.4<!--/v--> MHz and raises the axial field from <!--v:B_prev-->+52 mG<!--/v--> to <!--v:B-->+59 mG<!--/v--> (Table 7.1). The smaller detuning lowers the weight Δ/(Δ + ω′_hfs) of the paths through F′ = 1 ([Sect. T.26](../../theory/four_paths.md#t26-no-exact-dark-state)).

<!-- begin result -->
With the settings optimized for the initial temperature of 200/30 µK (radial/axial), the mean axial occupation ⟨n⟩ falls from 1.680 to 5.2 × 10⁻³ in 10 ms. After 10 ms 99.5 percent of the atoms are in the axial ground level. At the laser frequencies and the field of the optimum of chapter 6, the refinement of this chapter alone raises ⟨n⟩ after 10 ms by 8.4 percent. ⟨n⟩ after 10 ms goes from 5.0 × 10⁻³ to 5.4 × 10⁻³, and re-optimizing the settings brings it to 5.2 × 10⁻³ (Table 7.1).
<!-- end result -->

<!-- begin contents -->
**Contents:** [Model and parameters](#model-and-parameters) · [Optimum, tolerances and initial temperatures](#optimum-tolerances-and-initial-temperatures) · [Fano profile and the two Λ systems](#fano-profile-and-the-two-λ-systems) · [Magnetic field](#magnetic-field) · [High-field optimum](#high-field-optimum) · [Clock-state light shifts and scattering](#clock-state-light-shifts-and-scattering) · [Temperature dependence of the optimum](#temperature-dependence-of-the-optimum) · [Initial internal state](#initial-internal-state) · [Search with the opposite sign of f_A](#search-with-the-opposite-sign-of-f_a)
<!-- end contents -->

## Model and parameters

### Level scheme and transitions

![The D1 manifold with the paths through F′ = 1 at the optimum](images/fig1_scheme.png)

*__Fig. 7.1. The D1 manifold with the paths through F′ = 1 at the optimum.__ The optimum of [Table 7.1](#optimum-tolerances-and-initial-temperatures). Both Λ systems of the probe and the control are coherent through both excited hyperfine levels. The clock pair runs through |2′,0⟩ and |1′,0⟩ (vermilion), and the second pair through |2′,+1⟩ and |1′,+1⟩ (purple). Each system has the dark state of its two shaded ground sublevels. The settings of the electro-optic modulator (EOM) and the acousto-optic modulator (AOM) stand above the scheme. The scheme is drawn as [Fig. 3.1](../03_d1_manifold/README.md#level-scheme-and-transitions). <!--v:annotations-->Red marks what this chapter adds: the paths through |1′,0⟩ and |1′,+1⟩, now coherent.<!--/v-->*

<!-- begin far_note -->
The rows without a letter in the table are 24 couplings of the tones to the other ground hyperfine level, 5.9 to 8.7 GHz from resonance. [Clock-state light shifts and scattering](#clock-state-light-shifts-and-scattering) gives what they cost at the optimum.
<!-- end far_note -->

### F′ = 1 excitation paths

The clock pair |1,−1⟩–|2,+1⟩ is driven through |2′,0⟩ and |1′,0⟩, and the second pair |1,0⟩–|2,+2⟩ through |2′,+1⟩ and |1′,+1⟩. The master equation of this chapter keeps both excited sublevels of each Λ system, with their coherences with its ground sublevels ([Appendix A](APPENDIX.md)). The amplitudes of the two paths therefore add before the rate is taken.

At the optimum the control is detuned to the blue by Δ/2π = <!--v:Delta-->45.4<!--/v--> MHz from |2,+1⟩ → |2′,0⟩ and by <!--v:f1_detuning-->862<!--/v--> MHz from |2,+1⟩ → |1′,0⟩. The two-photon couplings through the two sublevels have opposite signs, so that the path through |1′,0⟩ lowers the two-photon coupling of the clock pair by <!--v:coupling_cut-->5.3<!--/v--> percent. The dark state of the path through |2′,0⟩ (Eq. (A2)) is not dark on |1′,0⟩. There its two amplitudes add, and it scatters through |1′,0⟩ at twice the rate of the incoherent treatment ([Appendix B](APPENDIX.md)). At the field of the optimum the two-photon resonance of the second Λ system lies <!--v:second-->82<!--/v--> kHz from that of the clock pair.

### Parameters

This chapter adds or changes the parameters below. Every other one keeps its value from the previous chapters, beginning with [Table 1.1](../01_three_level/README.md#parameters).

<!-- begin parameters -->
- Paths through F′ = 1: each Λ system also through |1′,0⟩ or |1′,+1⟩. The master equation keeps both excited sublevels of each Λ system, and the two paths interfere.
<!-- end parameters -->

## Optimum, tolerances and initial temperatures

### Optimum

<details>
<summary><b>The settings of the optimum (Table 7.1)</b></summary>

<!-- begin optimum -->
| setting | value |
|---|---|
| initial internal state | \|F = 1, m_F = −1⟩, every other sublevel empty |
| initial temperature, radial and axial, and initial ⟨n⟩ | 200 µK, 30 µK, 1.680 |
| detuning of the control Δ/2π | 45.4 MHz |
| two-photon detuning of the tones δ/2π, and between the light-shifted clock states δ_eff/2π | +24.8 kHz, +25.8 kHz |
| control: Ω_c/2π | 7.51 MHz |
| probe: Ω_p/2π | 0.518 MHz |
| probe ratio Ω_p/Ω_c | 0.0689 |
| Ω²/[4ω_z(Δ + ω_z)] with Ω² = Ω_c² + Ω_p², which is 1 where the light shift δ₊ of the narrow dressed state of the three-level atom equals ω_z | 1.03 |
| magnetic field along the fiber axis B | +59 mG |
| AOM, passed twice by the backward beam: shift f_A, drive frequency \|f_A\|/2, diffraction order | −975 MHz, 487 MHz, −1 |
| back-reflection R, a setting of at most 0.5 | 0.50, at this bound |
| EOM: f_EOM, index β | 7810 MHz, 0.333 |
| forward power at the atoms | 0.125 µW |
| repumpers: detunings from \|1,+1⟩ → \|1′,0⟩ and \|2,−1⟩ → \|1′,0⟩ | +1837 MHz, −113 MHz |
| ⟨n⟩ after 10 ms | 5.2 × 10⁻³ |
| population outside the axial ground level after 10 ms, 1 − P₀ | 4.7 × 10⁻³ |
| stationary ⟨n⟩ | 4.5 × 10⁻³ |
<!-- end optimum -->

*Table 7.1. The optimum for the initial temperature of 200/30 µK, and the settings of the apparatus that realize it.*

</details>

### Map

![Optimization maps](images/fig2_map.png)

*__Fig. 7.2. Optimization maps.__ ⟨n⟩ after 10 ms (a) and in the stationary state (b) on a grid of <!--v:map_grid-->7 × 7<!--/v--> detunings and probe ratios around the optimum (star). The offset ε of the narrow resonance from the red sideband is held. So are δ_eff, f_A, R and B. The powers therefore follow the detuning. White lines are contours.*

At small probe ratios the cooling does not reach its stationary value within 10 ms. The lowest stationary ⟨n⟩ of the map is <!--v:ss_low-->4.2 × 10⁻³<!--/v--> and lies at Ω_p/Ω_c = <!--v:ss_low_ratio-->0.0508<!--/v-->. This probe is weaker than at the optimum after 10 ms, where Ω_p/Ω_c = <!--v:ratio-->0.0689<!--/v-->.

### Parameter tolerances and comparison with chapter 6

The frequencies and powers of the four tones and the field are held at the optimum of chapter 6. The model of this chapter then gives ⟨n⟩ after 10 ms = <!--v:n10_previous_config-->5.4 × 10⁻³<!--/v-->, against <!--v:n10_prev-->5.0 × 10⁻³<!--/v--> in the model of chapter 6 (Fig. 7.3a). The red sideband is then excited at <!--v:red_prev_here-->0.882<!--/v--> S₀, against <!--v:red-->0.893<!--/v--> S₀ at the optimum of this chapter. Here S₀ = Ω_p²/Γ is the peak rate of the probe transition alone. Re-optimizing lowers the detuning of the control from <!--v:Delta_prev-->49.0<!--/v--> to <!--v:Delta-->45.4<!--/v--> MHz and the probe ratio from <!--v:ratio_prev-->0.0707<!--/v--> to <!--v:ratio-->0.0689<!--/v-->. It raises the field from <!--v:B_prev-->+52 mG<!--/v--> to <!--v:B-->+59 mG<!--/v-->, and it brings ⟨n⟩ after 10 ms to <!--v:n10-->5.2 × 10⁻³<!--/v-->. This value lies a factor of <!--v:gain-->1.04<!--/v--> below that with the tones of chapter 6. It is <!--v:factor-->1.04<!--/v--> times the value of chapter 6 in its own model. The two-photon detuning δ_eff between the light-shifted clock states leaves out the light shift of the paths through F′ = 1, which this chapter makes coherent. The same probe therefore has a coordinate δ_eff <!--v:delta_shift-->17<!--/v--> kHz higher here than in chapter 6. The two-photon detuning δ of the tones does not depend on this, and the search raises it from <!--v:delta_prev-->+11.6<!--/v--> to <!--v:delta-->+24.8<!--/v--> kHz.

![Cooling at the optimum and its tolerances](images/fig3_optimum.png)

*__Fig. 7.3. Cooling at the optimum and its tolerances.__ (a) ⟨n⟩ against time from 200/30 µK at the optimum and at the optimum of chapter 6. The latter is shown in its own model, and in the model of this chapter with its tones and field held. (b, c) ⟨n⟩ after 10 ms and in the stationary state around the optimum. In (b) the abscissa is a common change of the powers of the control and the probe. In (c) it is the two-photon detuning between the light-shifted clock states, with the other coordinates (solid) or the powers of the four tones (dashed) held.*

A common change of the powers of the control and the probe by <!--v:power_step-->1.6<!--/v--> percent raises ⟨n⟩ after 10 ms by <!--v:power_tol-->2.2<!--/v--> percent (Fig. 7.3b). In chapter 6 the rise is <!--v:power_tol_prev-->1.9<!--/v--> percent. Over ±<!--v:delta_span-->12<!--/v--> kHz around the optimum in δ_eff, ⟨n⟩ after 10 ms rises by at most <!--v:delta_flat-->3<!--/v--> percent (Fig. 7.3c). Along this scan the other coordinates of the search are held, ε among them. The optical powers therefore change with δ_eff. With the powers of the four tones held instead, ε moves opposite to δ_eff (dashed). ⟨n⟩ after 10 ms then rises by <!--v:delta_held_low-->19<!--/v--> percent at −<!--v:delta_held_span-->12<!--/v--> kHz and by <!--v:delta_held_high-->14<!--/v--> percent at +<!--v:delta_held_span-->12<!--/v--> kHz. This second scan is the one that a measurement at fixed laboratory powers repeats.

### Cooling from each initial temperature

![Cooling from each initial temperature](images/fig4_dynamics.png)

*__Fig. 7.4. Cooling from 100/15, 200/30 and 400/60 µK.__ (a) ⟨n⟩ against time from each initial temperature, at its own optimum. (b) The populations P_n of the axial levels from 200/30 µK at its optimum, at <!--v:dynamics_times-->0, 0.3, 1, 3 and 10<!--/v--> ms. (c) The populations of the ground sublevels from 200/30 µK to 1 s (gray line at 10 ms) and in the stationary state (dots). The sublevels of F = 1 are solid. Those of F = 2 are dashed for odd m_F and dotted for even m_F.*

Fig. 7.4(c) follows the populations of the ground sublevels to 1 s. In the first tens of microseconds the populations oscillate while the dark state forms. Their frequency is that of the narrow dressed state, which the cooling condition places at δ₊ = ω_z ([Sect. T.11](../../theory/cooling_rates.md#t11-cooling-condition-and-cooling-limit)). From <!--v:settle-->16<!--/v--> ms on the fraction outside the clock pair stays within 10 percent of its stationary value of <!--v:outside_ss-->0.13<!--/v-->. There <!--v:outside_1-->|1,0⟩<!--/v--> holds <!--v:outside_1_ss-->0.12<!--/v-->. This fraction balances the leaks out of the clock pair against the return of these atoms, and a longer cooling does not remove it. [Chapter 13](../13_second_drive/README.md) empties |1,0⟩ with a second tone on the EOM.

## Fano profile and the two Λ systems

### Fano profile

<!-- begin fano_text -->
![Fano profile of the dark state at the optimum](images/fig5_fano.png)

*__Fig. 7.5. The Fano profile of the dark state at the optimum, built from its resonances.__ The panels are those of [Fig. 1.6](../01_three_level/README.md#fano-profile). Panels a to d give the modulus and the phase of each amplitude and of their sum. Panel e gives the excitation spectrum in units of the peak rate S₀ of the probe transition alone. In (e) the spectrum of the second Λ system is drawn in units of its own S₀.*

The broad resonances (mostly |1′,0⟩ and |2′,0⟩) are the probe transition, shifted by the control. The narrow one (mostly |2,+1⟩) is the F = 2 sublevel that the control mixes with the excited state. Below the narrow resonance the amplitudes cancel and the atom is dark (c). Above it they add and the narrow peak appears. The best cancellation lies at ν/2π = +36.4 kHz. There the two amplitudes have equal moduli and opposite phases within 0.1 percent, and 2|A|/S₀ falls to 1.0 × 10⁻⁴. The rate S = −2 Im A is lowest at ν/2π = +5.1 kHz instead, where it is 4.8 × 10⁻⁵ S₀.

The narrow peak lies 0.1 kHz below the red sideband at +299.2 kHz (e). It is γ/2π = 38.5 kHz wide at half maximum, 6.7 × 10⁻³ Γ, and excites the red sideband 834 times more strongly than the blue one. The second Λ system is driven through |2′,+1⟩ and |1′,+1⟩. Its narrow peak lies 0.6 kHz above the red sideband, is 25.9 kHz wide and excites the red sideband 481 times more strongly than the blue one.
<!-- end fano_text -->

### The two paths of each Λ system

<!-- begin interference_text -->
![The two Λ systems](images/fig6_interference.png)

*__Fig. 7.6. The two Λ systems of the probe and the control at the optimum, in the representation of Fano.__ The clock system (vermilion) and the second system, translated by one unit of m (purple). (a, b) The modulus of the amplitude of the path of each system through each excited sublevel and of their sum A(ν) (Eq. (1) of [`core/spectrum.py`](../../core/spectrum.py)), in units of S₀/2 of the probe transition of the clock system. (c, d) Their phases. (e) The spectrum S(ν) = −2 Im A(ν) of each system, and the sum of the two weighted by the populations of the systems after 10 ms at the optimum. (f) The weighted rates pS/S₀ at the blue sideband, the carrier and the red sideband, with the population p of each system.*

The probe and the control drive two Λ systems, the clock system |1,−1⟩–|2′,0⟩–|2,+1⟩ and the second system |1,0⟩–|2′,+1⟩–|2,+2⟩. Each reaches its excited state through F′ = 2 and through F′ = 1, and the amplitudes of the two paths add before the rate is taken (a to d). The ratio of the probe to the control coupling has opposite signs on the two paths, +0.0689 and −0.0689 for the clock system. No superposition of the two ground sublevels is therefore dark on both. Without the decay of the F = 2 sublevel through the other tones, 2|A|/S₀ falls to zero within the precision of the search (below 10⁻⁹) for each path alone. With both paths it falls at best to 9.9 × 10⁻⁵ for the clock system and to 8.8 × 10⁻⁵ for the second one.

The narrow peaks lie at +299.1 kHz and at +299.8 kHz, within 0.6 kHz of the red sideband at +299.2 kHz (e). The probe leg of the second system has the dipole factor 1/4, against 1/12 for the clock system, so that each of its atoms is excited on the red sideband 3.0 times as fast.

The two systems do not interfere, since their ground sublevels differ in m_F by an odd number ([Sect. T.20](../../theory/magnetic_field.md#t20-the-second-λ-system)). An atom is in one system or in the other. The rates add with the populations of the systems after 10 ms as weights, 0.83 and 0.15 (f). The second system gives 36 percent of the weighted rate on the red sideband, which cools. On the blue sideband, which heats, it gives 49 percent.
<!-- end interference_text -->

The residual stays small because the path through F′ = 1 lies <!--v:hfs-->816.66<!--/v--> MHz further from resonance ([Appendix B](APPENDIX.md)).

## Magnetic field

### Magnetic-field robustness

<!-- begin field_text -->
![Cooling against the magnetic field](images/fig7_field.png)

*__Fig. 7.7. Cooling against the magnetic field.__ ⟨n⟩ after 10 ms from 200/30 µK at the settings of the optimum. (a) Along the fiber axis over ±4 G in steps of 0.25 G (dots), with the scans around the optimum merged. The dotted line marks the clock field of chapter 5, +3.229 G. The star marks the optimum. (b) Along the axis within ±30 mG of the optimum, in steps of 1 mG. (c) Against a transverse field. (d) Averaged over a quasi-static Gaussian field noise along the axis (filled) or isotropic (open), against its rms in each Cartesian component. The dotted lines are ⟨n⟩ without the transverse field and without noise. The dashed line is the average at the other optimum of the search, B = +30.0 G.*

Every scan re-tunes the four tones at each field, as an experiment recalibrated at each field would. The dash-dotted curves hold them at their frequencies. The field moves the two-photon resonance of the second Λ system against that of the clock pair by 1.40 MHz/G, and the narrow peak of the second Λ system is γ/2π = 25.9 kHz wide. The cooling therefore changes on the field scale

```math
\frac{\gamma/2\pi}{1.40\ \mathrm{MHz/G}} \approx 18\ \mathrm{mG}.
```

⟨n⟩ reaches 1.1 times its value at offsets of −10 mG and +10 mG from the optimum, and twice its value at −40 mG and +27 mG (b). ⟨n⟩ after 10 ms for 1 G ≤ |B| ≤ 4 G is 18 to 32 times its value at the optimum field (Fig. 7.7a).

A transverse field tilts the quantization axis. Each beam then also drives π transitions and those of the opposite σ out of the dark state (c). A transverse field of 10 mG raises ⟨n⟩ after 10 ms by 4.4 percent, and one of 50 mG by a factor of 7.0.

The averages of panel (d) hold for noise slower than the 10 ms of cooling. An unshielded laboratory typically shows 1 to 10 mG at the line frequency, and a magnetic shield with active stabilization 0.1 mG or less. Up to 3 mG rms the averages lie within 2 percent of ⟨n⟩ at the exact field. The average rises 1.11 times for a noise of 10 mG rms along the axis and 1.23 times for an isotropic one (d). The average rises 2.3 times for a noise of 30 mG rms along the axis and 6.9 times for an isotropic one.

With the tones held, ⟨n⟩ after 10 ms differs by at most 0.5 percent within ±30 mG of the optimum, and by up to 347 percent in a transverse field of 200 mG. The averages over the noise change by at most 1.2 percent. With the field reversed to B = −0.059 G as well, ⟨n⟩ after 10 ms is 5.6 times that at the optimum. The two-photon resonance of the second Λ system then lies on the other side of that of the clock pair ([Design choices](../../docs/DESIGN.md#sign-of-the-field)).
<!-- end field_text -->

<!--v:doubling_text-->With the tones held at their frequencies, ⟨n⟩ after 10 ms doubles under a quasi-static field noise of 13.6 mG rms in each Cartesian component or 24.9 mG rms along the axis. In [chapter 6](../06_second_dark_state/README.md) the values are 13.4 and 25.2 mG. These tolerances are model estimates ([Known limitations](../../docs/LIMITATIONS.md#effects-omitted-from-the-cooling-models)).<!--/v-->

## High-field optimum

<!-- begin highfield -->
![Low-field and high-field operating points](images/fig8_two_optima.png)

*__Fig. 7.8. The two optima of the field.__ (a, b) ⟨n⟩ and the population outside the clock pair after 10 ms against the axial field, with every other setting of the optimum near zero field (solid) or at high field (dashed) held. The stars mark the two optima. (c) ⟨n⟩ against time at each optimum, and its stationary value (dotted). (d) The populations of the leak sublevels |1,0⟩, |1,+1⟩ and |2,−1⟩ against time. (e, f) ⟨n⟩ after 10 ms relative to its value at each optimum, against a common change of the powers of the control and the probe and against δ_eff. The gray line marks a rise by 10 percent.*

The two optima differ in what happens to the atoms that leave the clock pair. Two times in three |2′,0⟩ decays out of this pair, into |1,0⟩, |1,+1⟩ or |2,−1⟩ ([Sect. T.18](../../theory/d1_line.md#t18-leaks-out-of-the-clock-pair-and-repumpers)). At +59 mG the narrow resonance of the second Λ system lies near that of the clock system ([Fano profile and the two Λ systems](#fano-profile-and-the-two-λ-systems)). The atoms in |1,0⟩ are cooled where they are.

At +30.0 G the Zeeman energy matches the detuning of the probe and the control,

```math
\mu_B B/h = 42.0\ \mathrm{MHz}, \qquad \Delta/2\pi = 42.7\ \mathrm{MHz}.
```

The tones then lie 13 to 29 MHz from the transitions out of the leak sublevels and 42.7 MHz from those of the clock pair. The cooling light itself thus returns the leaked atoms. The minimum lies near μ_B B = ħΔ, where the probe stands midway between the transitions out of |1,0⟩ and |1,+1⟩ and empties both quickly ([Sect. T.23](../../theory/magnetic_field.md#t23-the-optimum-at-high-field)). At 1 G neither mechanism acts, and ⟨n⟩ is 30 to 31 times its value at the two optima (Fig. 7.8a, b).

Near zero field |1,0⟩ holds up to 30 percent of the atoms after 1.2 ms and still 15 percent after 10 ms (Fig. 7.8d). At high field it holds up to 16 percent after 0.13 ms and 0.38 percent after 10 ms, and |1,+1⟩ and |2,−1⟩ stay below 6.2 percent and 0.32 percent. After 1 ms ⟨n⟩ is 2.6 × 10⁻¹ at high field and 1.4 × 10⁻¹ near zero field (Fig. 7.8c). The search that begins at the optimum at high field of chapter 6, within ±50 G converges at B = +30.0 G, with ⟨n⟩ after 10 ms = 8.2 × 10⁻³ (Table 7.2). This value is 1.58 times that of the optimum near zero field, and 99.4 percent of the atoms are in the axial ground level. The control is detuned by Δ/2π = 42.7 MHz, against 45.4 MHz near zero field.

<details>
<summary><b>The two optima in numbers (Table 7.2)</b></summary>

| | near zero field | at high field |
|---|---|---|
| field B | +59 mG | +30.0 G |
| ⟨n⟩ after 10 ms | 5.2 × 10⁻³ | 8.2 × 10⁻³ |
| ⟨n⟩ in the stationary state | 4.5 × 10⁻³ | 7.7 × 10⁻³ |
| atoms in the axial ground level after 10 ms | 99.5 percent | 99.4 percent |
| atoms outside the clock pair after 10 ms | 17 percent | 0.89 percent |
| detuning of the control Δ/2π | 45.4 MHz | 42.7 MHz |
| probe ratio Ω_p/Ω_c | 0.0689 | 0.0695 |
| control and probe: Ω_c/2π, Ω_p/2π | 7.51 MHz, 0.518 MHz | 7.43 MHz, 0.517 MHz |
| two-photon detuning of the tones δ/2π | +24.8 kHz | +38.6 kHz |
| EOM: frequency f_EOM, index β | 7810 MHz, 0.333 | 7731 MHz, 0.323 |
| frequency shift f_A of the AOM, its drive frequency \|f_A\|/2 | −975 MHz, 487 MHz | −896 MHz, 448 MHz |
| back-reflection R | 0.50 | 0.50 |
| forward power at the atoms | 0.125 µW | 0.125 µW |
| common change of the powers that raises ⟨n⟩ after 10 ms by 10 percent | −3.4/+3.3 percent | ±3.6 percent |
| change of δ_eff that raises ⟨n⟩ after 10 ms by 10 percent | beyond ±12 kHz | beyond ±12 kHz |

*Table 7.2. The optimum near zero field and the optimum at high field for the initial temperature of 200/30 µK (radial/axial), with every atom initially in |F = 1, m_F = −1⟩.*

</details>

![The level scheme at the optimum at high field](images/fig9_highfield.png)

*__Fig. 7.9. The level scheme at the optimum at high field.__ At B = +30.0 G, drawn as Fig. 7.1 with the population of each sublevel after 10 ms. Red marks the transitions out of the sublevels into which the atoms leak. The Zeeman shifts bring these transitions within 13 to 29 MHz of the tones, against 42.7 MHz for the transitions of the clock pair.*

At +30.0 G the Zeeman shifts are 21 MHz per unit of m in the ground state (μ_B B/2h) and 7 MHz in F′ = 2 (μ_B B/6h, Fig. 7.9). The probe lies −13.1 MHz from |1,+1⟩ → |2′,+2⟩ and +14.7 MHz from |1,0⟩ → |2′,+1⟩. The control lies +14.8 MHz from |2,−1⟩ → |2′,−2⟩ and +28.8 MHz from |2,0⟩ → |2′,−1⟩. The second Λ system lies 42 MHz from its two-photon resonance and no longer cools.

With the tones held at their frequencies, the axial field at high field may move by −0.61/+0.55 G before ⟨n⟩ after 10 ms rises by 10 percent. Near zero field and with the tones held as well, ⟨n⟩ rises by 10 percent when the field moves by −10/+9 mG. [Magnetic field](#magnetic-field) gives the offsets with tones that follow the field. A field of 1 G across the axis lowers ⟨n⟩ after 10 ms at high field by 9.0 percent. The search varies the field along the axis alone, so this optimum may still improve across it.

The sign of the field matters here as well. With the field reversed to B = −30.0 G and every other setting referred to the shifted transitions, the Zeeman shifts move the tones away from the leak transitions. ⟨n⟩ after 10 ms is then 9.0 × 10⁻¹.

⟨n⟩ after 10 ms at high field is averaged over a quasi-static field noise of up to 30 mG rms along the axis or isotropic. This average changes by less than 0.1 percent ([Magnetic field](#magnetic-field)).

At high field the dark state of the clock pair keeps its Fano profile (Fig. 7.10). Its narrow peak lies 0.3 kHz below the red sideband. The second Λ system lies 42 MHz from its two-photon resonance. It has no narrow peak near the motional sidebands of the clock pair, and the figure leaves it out. Fig. 7.11 gives the light shifts and the scattering of the clock states by each tone there.

![Fano profile of the dark state at the optimum at high field](images/fig10_highfield_fano.png)

*__Fig. 7.10. The Fano profile of the dark state at the optimum at high field, built from its resonances.__ The panels are those of Fig. 7.5.*

The profile has the structure of that of Fig. 7.5. The best cancellation lies at ν/2π = +21.7 kHz. There the two amplitudes have equal moduli and opposite phases within 0.1 percent, and 2|A|/S₀ falls to 1.0 × 10⁻⁴. The rate S = −2 Im A is lowest at ν/2π = −8.3 kHz instead, where it is 4.8 × 10⁻⁵ S₀.

The narrow peak lies 0.3 kHz below the red sideband at +299.2 kHz (e). It is γ/2π = 42.6 kHz wide at half maximum, 7.4 × 10⁻³ Γ, and excites the red sideband 810 times more strongly than the blue one.

![Light shifts and scattering of the clock states](images/fig11_highfield_shifts.png)

*__Fig. 7.11. Light shifts and scattering of the clock states by each tone.__ At the optimum at high field, through the couplings that the master equation eliminates. (a) The light shift of |1,−1⟩ (filled) and of |2,+1⟩ (hatched) by each tone and by the four together. (b) The rate at which each tone excites them, on a logarithmic scale. Every tone also drives the clock state of the other ground hyperfine level, 6.0 to 8.7 GHz from resonance. Through the control and the F = 2 repumper these couplings shift |1,−1⟩ by −4.83 kHz. Through the probe and the F = 1 repumper they shift |2,+1⟩ by +0.11 kHz. A 0 marks a tone whose couplings to a clock state all lie in its coherent block, which the master equation keeps.*
<!-- end highfield -->

## Clock-state light shifts and scattering

<!-- begin processes_text -->
![Light shifts and scattering of the clock states](images/fig12_shifts.png)

*__Fig. 7.12. Light shifts and scattering of the clock states by each tone.__ At the optimum, through the couplings that the master equation eliminates. (a) The light shift of |1,−1⟩ (filled) and of |2,+1⟩ (hatched) by each tone and by the four together. (b) The rate at which each tone excites them, on a logarithmic scale. A 0 marks a tone whose couplings to a clock state all lie in its coherent block, which the master equation keeps.*
<!-- end processes_text -->

<!-- begin far -->
Each tone also drives the sublevels of the other ground hyperfine level, 5.9 to 8.7 GHz from resonance: 24 of the 48 couplings of the tones (Fig. 7.12). The dark state lies mostly in |1,−1⟩, and there these weak couplings act in two ways. They shift it: through them the control and the F = 2 repumper lower |1,−1⟩ by 4.8 kHz, against a narrow resonance 39 kHz wide. The probe must be placed with this shift. And they excite it: with them, the eliminated couplings excite |1,−1⟩ at 53 s⁻¹ instead of 28 s⁻¹. Every photon scattered heats the axial motion and may leave the atom outside the clock pair. With the laboratory tones of the optimum held, a model that neglected them would give ⟨n⟩ after 10 ms = 5.00 × 10⁻³ instead of 5.17 × 10⁻³. This value is 3.3 percent lower, and the stationary ⟨n⟩ is 7.5 percent lower (`python run.py far`). The model keeps every coupling of every tone.
<!-- end far -->

Together the tones shift |1,−1⟩ by <!--v:shift_g1-->−4.0<!--/v--> kHz and |2,+1⟩ by <!--v:shift_g2-->−4.9<!--/v--> kHz (Fig. 7.12a). Through the same couplings the tones empty |1,−1⟩ at <!--v:rate_g1-->53<!--/v--> s⁻¹. This is the main component of the dark state. The <!--v:dominant-->F = 1 repumper<!--/v--> gives the largest share of <!--v:rate_dominant-->28<!--/v--> s⁻¹ (Fig. 7.12b). It repumps nothing at the optimum ([Design choices](../../docs/DESIGN.md#sign-of-the-acousto-optic-frequency-shift)). After 10 ms a fraction <!--v:outside-->0.17<!--/v--> of the atoms is outside the clock pair, mostly in <!--v:outside_1-->|1,0⟩<!--/v--> (<!--v:outside_1_pop-->0.15<!--/v-->) and <!--v:outside_2-->|1,+1⟩<!--/v--> (<!--v:outside_2_pop-->0.01<!--/v-->).

## Temperature dependence of the optimum

At the settings of the optimum for 200/30 µK, the initial temperatures of 100/15 and 400/60 µK reach ⟨n⟩ after 10 ms = <!--v:at_default_colder-->4.79 × 10⁻³<!--/v--> and <!--v:at_default_hotter-->6.29 × 10⁻³<!--/v-->. Their own optima lower these by factors of <!--v:gain_colder-->1.06<!--/v--> and <!--v:gain_hotter-->1.14<!--/v--> (Fig. 7.13b).

The start at 400/60 µK has more quanta to remove in 10 ms. The search therefore chooses a stronger probe, which cools faster. From 100/15 to 400/60 µK the probe ratio rises from <!--v:ratio_colder-->0.0488<!--/v--> to <!--v:ratio_hotter-->0.0805<!--/v-->. The width γ₊/2π of the narrow dressed state rises from <!--v:width_colder-->35.15<!--/v--> through <!--v:width-->38.69<!--/v--> to <!--v:width_hotter-->42.29<!--/v--> kHz (Fig. 7.13f, g).

<!-- begin starts_text -->
![Temperature dependence of the optimum](images/fig13_starts.png)

*__Fig. 7.13. The optimum against the initial temperature.__ The optimum of each initial temperature (radial/axial), found by its own search. (a) The initial ⟨n⟩. (b) ⟨n⟩ after 10 ms and in the stationary state, and after 10 ms at the settings of the optimum for 200/30 µK (squares). (c) The fraction of atoms lost in 10 ms, with an upper bound where it lies below the resolution of the master equation. (d) The detuning Δ/2π of the control. (e) Its Rabi frequency Ω_c/2π. (f) The probe ratio Ω_p/Ω_c. (g) The width γ₊/2π of the narrow dressed state. (h) The two-photon detuning δ_eff/2π between the light-shifted clock states. (i) The frequency shift f_A of the backward beam. The back-reflection R is at its bound of 0.50 at every initial temperature. Diamonds outlined in vermilion give the optimum at high field from 200/30 µK. In (b) the open diamond is its stationary ⟨n⟩.*
<!-- end starts_text -->

## Initial internal state

Every chapter starts each atom in \|1,−1⟩, one state of the clock pair. This is the state reached by a complete optical pumping, which the model does not include. The tones themselves pump an atom from the other sublevels. The control empties \|2,−1⟩, \|2,0⟩ and \|2,+2⟩. The probe empties \|1,+1⟩ and the F = 2 repumper empties \|2,−2⟩. The sublevel \|1,0⟩ is cooled by the second Λ system where it is ([Design choices](../../docs/DESIGN.md#sign-of-the-acousto-optic-frequency-shift)). Started from mixtures over several sublevels, the atom at the optimum for 200/30 µK reaches a ⟨n⟩ after 10 ms <!--v:start_low-->+8<!--/v--> to <!--v:start_high-->+10<!--/v--> percent higher (Fig. 7.14b). The pumping slows the first millisecond of the cooling (a), and the clock pair holds a few percent fewer atoms after 10 ms (c).

<!-- begin start_states_text -->
![Four initial internal states](images/fig14_start_states.png)

*__Fig. 7.14. Four initial internal states.__ At the optimum for 200/30 µK, the atoms start from |1,−1⟩ or from equal mixtures without coherence. The mixtures are over the three sublevels of F = 1, the five of F = 2 and all eight ground sublevels. In each case the atoms have the thermal axial distribution of 200/30 µK (`python run.py start_states`, core.manifold.run_start_states). (a) ⟨n⟩ from each mixture relative to ⟨n⟩ from |1,−1⟩, against time. (b) The change of ⟨n⟩ (filled) and of the population 1 − P₀ outside the axial ground level (hatched) after 10 ms, against the start in |1,−1⟩. (c) The population of the clock pair after 10 ms.*
<!-- end start_states_text -->

## Search with the opposite sign of f_A

The search is repeated from the mirrored setting, with the frequency shift of the acousto-optic modulator (AOM) at f_A > 0. It converges after <!--v:other_iterations-->165<!--/v--> iterations at f_A = <!--v:aom_other-->+980<!--/v--> MHz, driven at <!--v:drive_other-->490<!--/v--> MHz. There ⟨n⟩ after 10 ms = <!--v:n10_other-->2.1 × 10⁻²<!--/v-->, which is <!--v:other_factor-->4.1<!--/v--> times the optimum. Two of its settings end on the bounds of their searched ranges: ε at <!--v:eps_other-->−50<!--/v--> kHz and δ_eff at <!--v:deff_other-->+300<!--/v--> kHz. The latter lies <!--v:deff_gap-->1.2<!--/v--> kHz below the axial trap frequency ω_z/2π = <!--v:omega_z-->301.24<!--/v--> kHz. There the two tones approach the resonance of Raman sideband cooling, a scheme this study does not search. With f_A > 0 the F = 2 repumper lies above F′ = 2, far from every F = 2 transition. Only this repumper can empty \|2,−2⟩, which is therefore emptied slowly ([Design choices](../../docs/DESIGN.md#sign-of-the-acousto-optic-frequency-shift)). Within the searched ranges, f_A < 0 remains the better sign.

[Chapter 8](../08_cloud/README.md) spreads the atoms across the fiber core, where the lattice and the cooling beams are weaker.

The derivations behind this chapter are in its [appendix](APPENDIX.md), and its numerical checks in its [validation](VALIDATION.md).
