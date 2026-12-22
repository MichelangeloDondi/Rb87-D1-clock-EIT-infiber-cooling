# 5. Zeeman and Stark shifts

<!-- begin nav -->
[← 4. Single-laser tone generation](../04_eom_aom/README.md) · [All chapters](../../README.md#chapters) · [Index](../../docs/INDEX.md) · [6. Second dark resonance →](../06_second_dark_state/README.md)
<!-- end nav -->

Chapters 1 to 4 take the sublevels without magnetic field and lattice light. This chapter adds both. It diagonalizes the hyperfine, Zeeman and Stark terms together. A field of B = <!--v:B-->3.229<!--/v--> G along the fiber axis makes the frequency of the clock pair |1,−1⟩ ↔ |2,+1⟩ in the lattice stationary in B. The lattice of depth U/h = <!--v:U-->11.19<!--/v--> MHz shifts the ground and excited sublevels by different amounts. The optimum of chapter 4 stays nearly in place. Re-optimizing lowers the detuning Δ/2π of the control from <!--v:Delta_prev-->28.5<!--/v--> to <!--v:Delta-->23.7<!--/v--> MHz. It lowers ⟨n⟩ after 10 ms by a further factor of <!--v:gain-->1.05<!--/v--> (Table 5.1).

<!-- begin result -->
With the settings optimized for the initial temperature of 200/30 µK (radial/axial), the mean axial occupation ⟨n⟩ falls from 1.680 to 2.5 × 10⁻² in 10 ms. After 10 ms 98 percent of the atoms are in the axial ground level. At the settings of the optimum of chapter 4, the refinement of this chapter alone lowers ⟨n⟩ after 10 ms by 19 percent. ⟨n⟩ after 10 ms goes from 3.3 × 10⁻² to 2.6 × 10⁻², and re-optimizing the settings brings it to 2.5 × 10⁻² (Table 5.1).
<!-- end result -->

<!-- begin contents -->
**Contents:** [Model and parameters](#model-and-parameters) · [Optimum, tolerances and initial temperatures](#optimum-tolerances-and-initial-temperatures) · [Fano profile](#fano-profile) · [Clock-state light shifts and scattering](#clock-state-light-shifts-and-scattering) · [Temperature dependence of the optimum](#temperature-dependence-of-the-optimum)
<!-- end contents -->

## Model and parameters

### Level scheme and transitions

![The D1 manifold with the Zeeman and Stark shifts at the optimum](images/fig1_scheme.png)

*__Fig. 5.1. The D1 manifold with the Zeeman and Stark shifts at the optimum.__ The optimum of [Table 5.1](#optimum), with the sublevels shifted by the field and the lattice light. The settings of the electro-optic modulator (EOM) and the acousto-optic modulator (AOM) stand above the scheme. The scheme is drawn as [Fig. 3.1](../03_d1_manifold/README.md#level-scheme-and-transitions). The gray arrow of each enlarged level is the Stark shift of the lattice light. <!--v:annotations-->Red marks what this chapter adds: the Stark shift of F′ = 1 in panel (c) and the Zeeman splitting of its sublevels.<!--/v-->*

<!-- begin far_note -->
The rows without a letter in the table are 24 couplings of the tones to the other ground hyperfine level, 5.9 to 8.6 GHz from resonance. [Clock-state light shifts and scattering](#clock-state-light-shifts-and-scattering) gives what they cost at the optimum.
<!-- end far_note -->

### Shifted sublevels

At the field B = <!--v:B-->3.229<!--/v--> G the frequency of the clock pair in the lattice is stationary, so that field noise does not shift it to first order ([Appendix B](APPENDIX.md#b-clock-field)). The lattice shifts the ground state down and the excited state up. Every energy and dipole matrix element of the model of chapter 4 is taken from the common diagonalization of the hyperfine, Zeeman and Stark terms ([Appendix A](APPENDIX.md#a-hyperfine-zeeman-and-stark-terms)). The four tones remain those of one laser, with the settings of chapter 4.

The detuning Δ is referred to the shifted transition |2,+1⟩ → |2′,0⟩. At the clock field the two clock states shift by the same amount to first order, and the lattice light shifts them nearly equally. The clock Λ system and its narrow resonance are therefore those of chapter 4 at the same Δ. The second Λ system |1,0⟩ → |2′,+1⟩ ← |2,+2⟩ is detuned from two-photon resonance by <!--v:second-->4.5<!--/v--> MHz, far outside the narrow resonance. Its incoherent treatment, imposed in chapters 3 and 4, thus becomes a valid approximation.

### Parameters

This chapter adds or changes the parameters below. Every other one keeps its value from the previous chapters, beginning with [Table 1.1](../01_three_level/README.md#parameters).

<!-- begin parameters -->
- Magnetic field: 3.229 G along the fiber axis, at which the clock frequency in the lattice is stationary in the field. The Zeeman shifts, diagonalized with the hyperfine and Stark terms.
- Trap polarization: linear, transverse to the axis. No vector light shift, and the Stark shift is diagonalized with the hyperfine and Zeeman terms.
<!-- end parameters -->

## Optimum, tolerances and initial temperatures

### Optimum

<details>
<summary><b>The settings of the optimum (Table 5.1)</b></summary>

<!-- begin optimum -->
| setting | value |
|---|---|
| initial internal state | \|F = 1, m_F = −1⟩, every other sublevel empty |
| initial temperature, radial and axial, and initial ⟨n⟩ | 200 µK, 30 µK, 1.680 |
| detuning of the control Δ/2π | 23.7 MHz |
| two-photon detuning of the tones δ/2π, and between the light-shifted clock states δ_eff/2π | +14.7 kHz, +6.8 kHz |
| control: Ω_c/2π | 5.48 MHz |
| probe: Ω_p/2π | 0.520 MHz |
| probe ratio Ω_p/Ω_c | 0.0948 |
| Ω²/[4ω_z(Δ + ω_z)] with Ω² = Ω_c² + Ω_p², which is 1 where the light shift δ₊ of the narrow dressed state of the three-level atom equals ω_z | 1.05 |
| magnetic field along the fiber axis B | +3.229 G, held at the clock field |
| AOM, passed twice by the backward beam: shift f_A, drive frequency \|f_A\|/2, diffraction order | −900 MHz, 450 MHz, −1 |
| back-reflection R, a setting of at most 0.5 | 0.50, at this bound |
| EOM: f_EOM, index β | 7735 MHz, 0.451 |
| forward power at the atoms | 0.070 µW |
| repumpers: detunings from \|1,+1⟩ → \|1′,0⟩ and \|2,−1⟩ → \|1′,0⟩ | +1736 MHz, −64 MHz |
| ⟨n⟩ after 10 ms | 2.5 × 10⁻² |
| population outside the axial ground level after 10 ms, 1 − P₀ | 1.8 × 10⁻² |
| stationary ⟨n⟩ | 2.4 × 10⁻² |
<!-- end optimum -->

*Table 5.1. The optimum for the initial temperature of 200/30 µK, and the settings of the apparatus that realize it.*

</details>

The optimum stays at the largest back-reflection with a small modulation index, as in chapter 4. The backward beam is shifted by f_A = <!--v:aom-->−900<!--/v--> MHz and carries R = <!--v:R-->0.5<!--/v--> of the forward power. The electro-optic modulator (EOM) runs at f_EOM = <!--v:eom-->7735<!--/v--> MHz with the index β = <!--v:beta-->0.451<!--/v-->.

### Map

![Optimization maps](images/fig2_map.png)

*__Fig. 5.2. Optimization maps.__ ⟨n⟩ after 10 ms (a) and in the stationary state (b) on a grid of <!--v:map_grid-->7 × 7<!--/v--> detunings and probe ratios around the optimum (star). The offset ε of the narrow resonance from the red sideband is held. So are δ_eff, f_A and R. The powers then follow the detuning. White lines are contours.*

The optimum lies at Δ/2π = <!--v:Delta-->23.7<!--/v--> MHz and Ω_p/Ω_c = <!--v:ratio-->0.0948<!--/v-->, against Δ/2π = <!--v:Delta_prev-->28.5<!--/v--> MHz and Ω_p/Ω_c = <!--v:ratio_prev-->0.117<!--/v--> in chapter 4.

### Parameter tolerances and comparison with chapter 4

With its detuning referred to the shifted transition, the optimum of chapter 4 already gives ⟨n⟩ after 10 ms = <!--v:n10_previous_config-->2.6 × 10⁻²<!--/v--> in this model (Fig. 5.3a). This is <!--v:self_change-->0.81<!--/v--> times its value in chapter 4. Re-optimizing gains a further factor of <!--v:gain-->1.05<!--/v-->, to <!--v:n10-->2.5 × 10⁻²<!--/v-->. The result is <!--v:factor-->0.78<!--/v--> times the value of chapter 4. The Zeeman and Stark shifts at the clock field thus lower ⟨n⟩ slightly and leave the optimum of chapter 4 nearly in place.

A common change of the powers of the control and the probe by <!--v:power_step-->1.6<!--/v--> percent raises ⟨n⟩ after 10 ms by <!--v:power_tol-->0.5<!--/v--> percent (Fig. 5.3b). In chapter 4 the rise is <!--v:power_tol_prev-->0.4<!--/v--> percent. Over ±<!--v:delta_span-->12<!--/v--> kHz around the optimum in δ_eff, ⟨n⟩ after 10 ms rises by at most <!--v:delta_flat-->2<!--/v--> percent (Fig. 5.3c). Along this scan the other coordinates of the search are held, ε among them. The optical powers therefore change with δ_eff. It is not a scan at fixed laboratory powers ([Limitations](../../docs/LIMITATIONS.md)).

![Cooling at the optimum and its tolerances](images/fig3_optimum.png)

*__Fig. 5.3. Cooling at the optimum and its tolerances.__ (a) ⟨n⟩ against time from 200/30 µK at the optimum, and at the optimum of chapter 4 in its own model and in the model of this chapter. (b, c) ⟨n⟩ after 10 ms and in the stationary state around the optimum. (b) Against a common change of the powers of the control and the probe. (c) Against the two-photon detuning between the light-shifted clock states.*

### Cooling from 100/15, 200/30 and 400/60 µK

![Cooling from each initial temperature](images/fig4_dynamics.png)

*__Fig. 5.4. Cooling from 100/15, 200/30 and 400/60 µK.__ (a) ⟨n⟩ against time from each initial temperature, at its own optimum. (b) The populations P_n of the axial levels from 200/30 µK at its optimum, at <!--v:dynamics_times-->0, 0.3, 1, 3 and 10<!--/v--> ms. (c) The populations of the ground sublevels from 200/30 µK to 1 s (gray line at 10 ms) and in the stationary state (dots). The sublevels of F = 1 are solid. Those of F = 2 are dashed for odd m_F and dotted for even m_F.*

Fig. 5.4(c) follows the populations of the ground sublevels to 1 s. In the first tens of microseconds the populations oscillate while the dark state forms. Their frequency is that of the narrow dressed state, which the cooling condition places at δ₊ = ω_z ([Sect. T.11](../../theory/cooling_rates.md#t11-cooling-condition-and-cooling-limit)). From <!--v:settle-->5.1<!--/v--> ms on the fraction outside the clock pair stays within 10 percent of its stationary value of <!--v:outside_ss-->0.02<!--/v-->. There <!--v:outside_1-->|1,0⟩<!--/v--> holds <!--v:outside_1_ss-->0.01<!--/v-->. This fraction balances the leaks out of the clock pair against the return of these atoms, and a longer cooling does not remove it.

## Fano profile

<!-- begin fano_text -->
![Fano profile of the dark state at the optimum](images/fig5_fano.png)

*__Fig. 5.5. The Fano profile of the dark state at the optimum, built from its resonances.__ The panels are those of [Fig. 1.6](../01_three_level/README.md#fano-profile). Panels a to d give the modulus and the phase of each amplitude and of their sum. Panel e gives the excitation spectrum in units of the peak rate S₀ of the probe transition alone.*

The broad resonance (mostly |2′,0⟩) is the probe transition, shifted by the control. The narrow one (mostly |2,+1⟩) is the F = 2 sublevel that the control mixes with the excited state. Below the narrow resonance the amplitudes cancel and the atom is dark (c). Above it they add and the narrow peak appears. The best cancellation lies at ν/2π = −6.8 kHz. There the two amplitudes have equal moduli and opposite phases within 0.1 percent, and 2|A|/S₀ falls to 1.5 × 10⁻⁵.

The narrow peak lies 6.7 kHz above the red sideband at +299.2 kHz (e). It is γ/2π = 73.0 kHz wide at half maximum, 0.013 Γ, and excites the red sideband 282 times more strongly than the blue one.
<!-- end fano_text -->

## Clock-state light shifts and scattering

<!-- begin processes_text -->
![Light shifts and scattering of the clock states](images/fig6_shifts.png)

*__Fig. 5.6. Light shifts and scattering of the clock states by each tone.__ At the optimum, through the couplings that the master equation eliminates. (a) The light shift of |1,−1⟩ (filled) and of |2,+1⟩ (hatched) by each tone and by the four together. (b) The rate at which each tone excites them, on a logarithmic scale. Every tone also drives the clock state of the other ground hyperfine level, 5.9 to 8.6 GHz from resonance. Through the control and the F = 2 repumper these couplings shift |1,−1⟩ by −2.56 kHz. Through the probe and the F = 1 repumper they shift |2,+1⟩ by +0.12 kHz.*
<!-- end processes_text -->

<!-- begin far -->
Each tone also drives the sublevels of the other ground hyperfine level, 5.9 to 8.6 GHz from resonance: 24 of the 48 couplings of the tones (Fig. 5.6). The dark state lies mostly in |1,−1⟩, and there these weak couplings act in two ways. They shift it: through them the control and the F = 2 repumper lower |1,−1⟩ by 2.6 kHz, against a narrow resonance 75 kHz wide. The probe must be placed with this shift. And they excite it: with them, the eliminated couplings excite |1,−1⟩ at 51 s⁻¹ instead of 37 s⁻¹. Every photon scattered heats the axial motion and may leave the atom outside the clock pair. With the laboratory tones of the optimum held, a model that neglected them would give ⟨n⟩ after 10 ms = 2.50 × 10⁻² instead of 2.53 × 10⁻². This value is 1.1 percent lower, and the stationary ⟨n⟩ is 1.2 percent lower (`python run.py far`). The model keeps every coupling of every tone.
<!-- end far -->

Together the tones shift |1,−1⟩ by <!--v:shift_g1-->−1.6<!--/v--> kHz and |2,+1⟩ by <!--v:shift_g2-->+6.3<!--/v--> kHz (Fig. 5.6a). The shifts of the other sublevels move the off-resonant couplings of the tones. Through them the tones empty |1,−1⟩ at <!--v:rate_g1-->51<!--/v--> s⁻¹ (Fig. 5.6b), against <!--v:rate4-->8.1 × 10¹<!--/v--> s⁻¹ at the optimum of chapter 4. This sublevel is the main component of the dark state. The largest share comes through the <!--v:dominant-->F = 1 repumper<!--/v--> (<!--v:rate_dominant-->34<!--/v--> s⁻¹). After 10 ms a fraction <!--v:outside-->0.02<!--/v--> of the atoms lies outside the clock pair, mostly in <!--v:outside_1-->|1,0⟩<!--/v--> (<!--v:outside_1_pop-->0.01<!--/v-->) and <!--v:outside_2-->|1,+1⟩<!--/v--> (<!--v:outside_2_pop-->5.4 × 10⁻³<!--/v-->).

## Temperature dependence of the optimum

<!-- begin starts_text -->
![Temperature dependence of the optimum](images/fig7_starts.png)

*__Fig. 5.7. The optimum against the initial temperature.__ The optimum of each initial temperature (radial/axial), found by its own search. (a) The initial ⟨n⟩. (b) ⟨n⟩ after 10 ms and in the stationary state, and after 10 ms at the settings of the optimum for 200/30 µK (squares). (c) The fraction of atoms lost in 10 ms, with an upper bound where it lies below the resolution of the master equation. (d) The detuning Δ/2π of the control. (e) Its Rabi frequency Ω_c/2π. (f) The probe ratio Ω_p/Ω_c. (g) The width γ₊/2π of the narrow dressed state. (h) The two-photon detuning δ_eff/2π between the light-shifted clock states. (i) The frequency shift f_A of the backward beam. The back-reflection R is at its bound of 0.50 at every initial temperature.*
<!-- end starts_text -->

At the settings of the optimum for 200/30 µK, the initial temperatures of 100/15 and 400/60 µK reach ⟨n⟩ after 10 ms = <!--v:at_default_colder-->2.46 × 10⁻²<!--/v--> and <!--v:at_default_hotter-->3.41 × 10⁻²<!--/v-->. Their own optima lower these (Fig. 5.7b) by factors of <!--v:gain_colder-->1.05<!--/v--> and <!--v:gain_hotter-->1.26<!--/v-->, to <!--v:n10_colder-->2.3 × 10⁻²<!--/v--> and <!--v:n10_hotter-->2.7 × 10⁻²<!--/v-->. At its own optimum the narrow resonance is γ₊/2π = <!--v:width_colder-->69.82<!--/v--> kHz wide for 100/15 µK and <!--v:width_hotter-->80.17<!--/v--> kHz for 400/60 µK, against <!--v:width-->74.54<!--/v--> kHz for 200/30 µK (Fig. 5.7g).

[Chapter 6](../06_second_dark_state/README.md) treats the second Λ system of the probe and the control coherently, with the magnetic field as a further setting of either sign.

The derivations behind this chapter are in its [appendix](APPENDIX.md), and its numerical checks in its [validation](VALIDATION.md).
