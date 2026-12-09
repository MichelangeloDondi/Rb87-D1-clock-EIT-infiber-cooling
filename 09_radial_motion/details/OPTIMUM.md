# 9. Radial motion: optimum, tolerances and cooling dynamics

<!-- begin nav -->
[← 8. Frozen three-dimensional cloud](../../08_cloud/README.md) · [9. Radial motion](../README.md) · [All chapters](../../README.md#the-refinements-chapter-by-chapter) · [Index](../../INDEX.md) · [10. Quantum trajectories →](../../10_trajectories/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [Optimum](#optimum) · [Map](#map) · [Comparison with chapter 8, and tolerances](#comparison-with-chapter-8-and-tolerances) · [Cooling dynamics](#cooling-dynamics)
<!-- end contents -->

## Optimum

<!-- begin optimum -->
| setting | value |
|---|---|
| initial internal state | \|F = 1, m_F = −1⟩, every other sublevel empty |
| initial temperature, radial and axial, and initial ⟨n⟩ | 200 µK, 30 µK, 2.498 |
| detuning of the control Δ/2π | 37.6 MHz |
| two-photon detuning of the tones δ/2π, and between the light-shifted clock states δ_eff/2π | +5.5 kHz, +7.8 kHz |
| control: Ω_c/2π | 7.65 MHz |
| probe: Ω_p/2π | 0.862 MHz |
| probe ratio Ω_p/Ω_c | 0.113 |
| Ω²/[4ω_z(Δ + ω_z)] with Ω² = Ω_c² + Ω_p², which is 1 where the light shift δ₊ of the narrow dressed state of the three-level atom equals ω_z | 1.30 |
| magnetic field along the fiber axis B | +55 mG |
| acousto-optic modulator, passed twice by the backward beam: shift f_A, drive frequency \|f_A\|/2, diffraction order | −956 MHz, 478 MHz, −1 |
| back-reflection R, a setting of at most 0.5 | 0.50, at this bound |
| electro-optic modulator: f_EOM, index β | 7791 MHz, 0.532 |
| forward power at the atoms | 0.141 µW |
| repumpers: detunings from \|1,+1⟩ → \|1′,0⟩ and \|2,−1⟩ → \|1′,0⟩ | +1810 MHz, −102 MHz |
| ⟨n⟩ after 10 ms | 2.9 × 10⁻² |
| population outside the axial ground level after 10 ms, 1 − P₀ | 2.1 × 10⁻² |
| stationary ⟨n⟩ | 2.8 × 10⁻² |
<!-- end optimum -->

*Table 9.5. The optimum for the moving cloud from the default initial temperature, and the settings of the apparatus that realize it.*

## Map

![Optimization maps](../images/fig2_map.png)

*__Fig. 9.2. Optimization maps.__ ⟨n⟩ of the moving cloud after 10 ms (a) and in the stationary state (b) on a grid of <!--v:map_grid-->7 × 7<!--/v--> detunings and probe ratios around the optimum (star). The offset ε of the narrow resonance from the red sideband, δ_eff, f_A, R and B are held, so that the powers follow the detuning. White lines are contours.*

At small probe ratios the cooling does not reach its stationary value within 10 ms: the lowest stationary ⟨n⟩ of the map, <!--v:ss_low-->2.5 × 10⁻²<!--/v-->, lies at r = <!--v:ss_low_ratio-->0.0612<!--/v-->, a weaker probe than at the optimum after 10 ms, Ω_p/Ω_c = <!--v:ratio-->0.113<!--/v-->.

## Comparison with chapter 8, and tolerances

At the settings of the optimum of chapter 8, the model of this chapter gives ⟨n⟩ after 10 ms = <!--v:n10_previous_config-->7.0 × 10⁻²<!--/v--> for the moving cloud (Fig. 9.3a). The optimum lies at Δ/2π = <!--v:Delta-->37.6<!--/v--> MHz and Ω_p/Ω_c = <!--v:ratio-->0.113<!--/v-->, against <!--v:Delta_prev-->32.4<!--/v--> MHz and <!--v:ratio_prev-->0.252<!--/v--> at the optimum of chapter 8, and at the axial field B = <!--v:B-->+55 mG<!--/v-->, against <!--v:B_prev-->+59 mG<!--/v-->. There ⟨n⟩ after 10 ms is <!--v:factor-->0.28<!--/v--> times the value of the frozen cloud of chapter 8.

A common change of the powers of the control and the probe by <!--v:power_step-->1.6<!--/v--> percent raises ⟨n⟩ after 10 ms by <!--v:power_tol-->0.3<!--/v--> percent, against <!--v:power_tol_prev-->0.1<!--/v--> percent in chapter 8 (Fig. 9.3b). Over ±<!--v:delta_span-->12<!--/v--> kHz around the optimum in δ_eff, ⟨n⟩ after 10 ms rises by at most <!--v:delta_flat-->9<!--/v--> percent (Fig. 9.3c). Along this scan the other coordinates of the search, ε among them, are held, so that the optical powers change with δ_eff. It is not a scan at fixed laboratory powers ([Known limitations](../../docs/LIMITATIONS.md)).

![Cooling at the optimum and its tolerances](../images/fig3_optimum.png)

*__Fig. 9.3. Cooling at the optimum and its tolerances.__ (a) ⟨n⟩ against time from the default initial temperature, at the optimum, and at the optimum of chapter 8 in its own model and in the model of this chapter. (b, c) ⟨n⟩ after 10 ms and in the stationary state against a common change of the powers of the control and the probe, and against the two-photon detuning between the light-shifted clock states, around the optimum.*

## Cooling dynamics

This chapter reports the default initial temperature, 200/30 µK (radial/axial).

<!-- begin starts -->
| | 200/30 µK |
|---|---|
| initial ⟨n⟩ | 2.498 |
| Δ/2π (MHz) | 37.6 |
| δ_eff/2π (kHz) | +7.8 |
| Ω_c/2π (MHz) | 7.65 |
| probe ratio Ω_p/Ω_c | 0.113 |
| narrow width γ₊/2π (kHz) | 58.53 |
| f_A, drive \|f_A\|/2 (MHz) | −956, 478 |
| back-reflection R | 0.50 |
| ⟨n⟩ after 10 ms | 2.9 × 10⁻² |
| stationary ⟨n⟩ | 2.8 × 10⁻² |
| fraction lost in 10 ms | < 10⁻⁴ |
<!-- end starts -->

*Table 9.6. The optimum for the default initial temperature, radial/axial.*

![Cooling dynamics](../images/fig4_dynamics.png)

*__Fig. 9.4. Cooling dynamics.__ (a) ⟨n⟩ of the moving cloud against time from the default initial temperature at its optimum. (b) The populations P_n of the axial levels at <!--v:dynamics_times-->0, 0.3, 1, 3 and 10<!--/v--> ms.*
