# 8. Frozen three-dimensional cloud: optimum, tolerances and cooling dynamics

<!-- begin nav -->
[← 7. F′ = 1 interference](../../07_f1_interference/README.md) · [8. Frozen three-dimensional cloud](../README.md) · [All chapters](../../README.md#the-refinements-chapter-by-chapter) · [Index](../../INDEX.md) · [9. Radial motion →](../../09_radial_motion/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [Optimum](#optimum) · [Map](#map) · [Comparison with chapter 7, and tolerances](#comparison-with-chapter-7-and-tolerances) · [Cooling dynamics](#cooling-dynamics) · [Initial internal state](#initial-internal-state)
<!-- end contents -->

## Optimum

<!-- begin optimum -->
| setting | value |
|---|---|
| initial internal state | \|F = 1, m_F = −1⟩, every other sublevel empty |
| initial temperature, radial and axial, and initial ⟨n⟩ | 200 µK, 30 µK, 2.497 |
| detuning of the control Δ/2π | 32.4 MHz |
| two-photon detuning of the tones δ/2π, and between the light-shifted clock states δ_eff/2π | +9.6 kHz, +21.8 kHz |
| control: Ω_c/2π | 8.32 MHz |
| probe: Ω_p/2π | 2.092 MHz |
| probe ratio Ω_p/Ω_c | 0.252 |
| Ω²/[4ω_z(Δ + ω_z)] with Ω² = Ω_c² + Ω_p², which is 1 where the light shift δ₊ of the narrow dressed state of the three-level atom equals ω_z | 1.87 |
| magnetic field along the fiber axis B | +59 mG |
| acousto-optic modulator, passed twice by the backward beam: shift f_A, drive frequency \|f_A\|/2, diffraction order | −936 MHz, 468 MHz, −1 |
| back-reflection R, a setting of at most 0.5 | 0.50, at this bound |
| electro-optic modulator: f_EOM, index β | 7771 MHz, 1.053 |
| forward power at the atoms | 0.262 µW |
| repumpers: detunings from \|1,+1⟩ → \|1′,0⟩ and \|2,−1⟩ → \|1′,0⟩ | +1785 MHz, −87 MHz |
| ⟨n⟩ after 10 ms | 1.0 × 10⁻¹ |
| population outside the axial ground level after 10 ms, 1 − P₀ | 7.1 × 10⁻² |
| stationary ⟨n⟩ | 9.3 × 10⁻² |
<!-- end optimum -->

*Table 8.5. The optimum for the cloud from the default initial temperature, and the settings of the apparatus that realize it.*

## Map

![Optimization maps](../images/fig2_map.png)

*__Fig. 8.2. Optimization maps.__ ⟨n⟩ of the cloud after 10 ms (a) and in the stationary state (b) on a grid of <!--v:map_grid-->7 × 7<!--/v--> detunings and probe ratios around the optimum (star). The offset ε of the narrow resonance from the red sideband, δ_eff, f_A, R and B are held, so that the powers follow the detuning. White lines are contours.*

At small probe ratios the cooling does not reach its stationary value within 10 ms: the lowest stationary ⟨n⟩ of the map, <!--v:ss_low-->8.3 × 10⁻²<!--/v-->, lies at r = <!--v:ss_low_ratio-->0.1006<!--/v-->, a weaker probe than at the optimum after 10 ms, Ω_p/Ω_c = <!--v:ratio-->0.252<!--/v-->.

## Comparison with chapter 7, and tolerances

At the settings of the optimum of chapter 7, found for an atom on the axis, the model of this chapter gives ⟨n⟩ after 10 ms = <!--v:n10_previous_config-->1.1<!--/v--> for the cloud (Fig. 8.3a): the narrow resonance then falls below the red sideband everywhere off the axis ([Cooling across the core](SITES.md)). Re-optimizing for the cloud gains a factor of <!--v:gain-->10<!--/v--> and brings ⟨n⟩ after 10 ms to <!--v:n10-->1.0 × 10⁻¹<!--/v-->, <!--v:factor-->20<!--/v--> times the value of chapter 7 on the axis, <!--v:n10_prev-->5.2 × 10⁻³<!--/v-->. The search lowers the detuning of the control from <!--v:Delta_prev-->45.4<!--/v--> to <!--v:Delta-->32.4<!--/v--> MHz and raises the probe ratio from <!--v:ratio_prev-->0.0689<!--/v--> to <!--v:ratio-->0.252<!--/v-->, and the axial field lies at <!--v:B-->+59 mG<!--/v-->, against <!--v:B_prev-->+59 mG<!--/v--> in chapter 7.

A common change of the powers of the control and the probe by <!--v:power_step-->1.6<!--/v--> percent raises ⟨n⟩ after 10 ms by <!--v:power_tol-->0.1<!--/v--> percent, against <!--v:power_tol_prev-->2.2<!--/v--> percent in chapter 7 (Fig. 8.3b). Over ±<!--v:delta_span-->12<!--/v--> kHz around the optimum in δ_eff, ⟨n⟩ after 10 ms rises by at most <!--v:delta_flat-->18<!--/v--> percent (Fig. 8.3c). Along this scan the other coordinates of the search, ε among them, are held, so that the optical powers change with δ_eff. It is not a scan at fixed laboratory powers ([Known limitations](../../docs/LIMITATIONS.md)).

![Cooling at the optimum and its tolerances](../images/fig3_optimum.png)

*__Fig. 8.3. Cooling at the optimum and its tolerances.__ (a) ⟨n⟩ against time from the default initial temperature, at the optimum, and at the optimum of chapter 7 in its own model and in the model of this chapter. (b, c) ⟨n⟩ after 10 ms and in the stationary state against a common change of the powers of the control and the probe, and against the two-photon detuning between the light-shifted clock states, around the optimum.*

## Cooling dynamics

This chapter reports the default initial temperature, 200/30 µK (radial/axial).

<!-- begin starts -->
| | 200/30 µK |
|---|---|
| initial ⟨n⟩ | 2.497 |
| Δ/2π (MHz) | 32.4 |
| δ_eff/2π (kHz) | +21.8 |
| Ω_c/2π (MHz) | 8.32 |
| probe ratio Ω_p/Ω_c | 0.252 |
| narrow width γ₊/2π (kHz) | 95.92 |
| f_A, drive \|f_A\|/2 (MHz) | −936, 468 |
| back-reflection R | 0.50 |
| ⟨n⟩ after 10 ms | 1.0 × 10⁻¹ |
| stationary ⟨n⟩ | 9.3 × 10⁻² |
| fraction lost in 10 ms | 5.7 × 10⁻³ |
<!-- end starts -->

*Table 8.6. The optimum for the default initial temperature, radial/axial.*

![Cooling dynamics](../images/fig4_dynamics.png)

*__Fig. 8.4. Cooling dynamics.__ (a) ⟨n⟩ of the cloud against time from the default initial temperature at its optimum. (b) The populations P_n of the axial levels at <!--v:dynamics_times-->0, 0.3, 1, 3 and 10<!--/v--> ms.*

## Initial internal state

As in chapter 7, every atom starts in \|1,−1⟩, as after a complete optical pumping, which the model does not include. Started instead with equal populations over F = 1, over F = 2 or over all eight ground sublevels, without coherence, the cloud reaches nearly the same ⟨n⟩ after 10 ms (Table 8.7), while that of an atom on the axis rises more ([chapter 7, Initial internal state](../../07_f1_interference/details/OPTIMUM.md#initial-internal-state)).

<!-- begin start_states -->
| initial internal state | ⟨n⟩ after 10 ms | change | 1 − P₀ after 10 ms | clock pair after 10 ms |
|---|---|---|---|---|
| \|1,−1⟩, the start of every chapter | 1.0 × 10⁻¹ | — | 7.1 × 10⁻² | 0.84 |
| equal over the three sublevels of F = 1 | 1.0 × 10⁻¹ | −1 percent | 7.1 × 10⁻² | 0.84 |
| equal over the five sublevels of F = 2 | 1.0 × 10⁻¹ | −1 percent | 7.1 × 10⁻² | 0.84 |
| equal over all eight ground sublevels | 1.0 × 10⁻¹ | −1 percent | 7.1 × 10⁻² | 0.84 |

*Table 8.7. ⟨n⟩ after 10 ms at the default optimum from four internal states, each a mixture without coherence with the thermal distribution of the cloud of the default initial temperature (`python run.py start_states`, core.manifold.run_start_states).*
<!-- end start_states -->
