# 5. Zeeman and Stark shifts: optimum, tolerances and initial temperatures

<!-- begin nav -->
[← 4. Single-laser tone generation](../../04_eom_aom/README.md) · [5. Zeeman and Stark shifts](../README.md) · [All chapters](../../README.md#the-refinements-chapter-by-chapter) · [Index](../../INDEX.md) · [6. Second dark resonance →](../../06_second_dark_state/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [Optimum](#optimum) · [Map](#map) · [Comparison with chapter 4, and tolerances](#comparison-with-chapter-4-and-tolerances) · [Initial temperature](#initial-temperature)
<!-- end contents -->

## Optimum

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

*Table 5.4. The optimum for the initial temperature of 200/30 µK, and the settings of the apparatus that realize it.*

The optimum stays at the largest back-reflection with a small modulation index, as in chapter 4: the backward beam is shifted by f_A = <!--v:aom-->−900<!--/v--> MHz and carries R = <!--v:R-->0.5<!--/v--> of the forward power, and the electro-optic modulator (EOM) runs at f_EOM = <!--v:eom-->7735<!--/v--> MHz with the index β = <!--v:beta-->0.451<!--/v-->.

## Map

![Optimization maps](../images/fig2_map.png)

*__Fig. 5.2. Optimization maps.__ ⟨n⟩ after 10 ms (a) and in the stationary state (b) on a grid of <!--v:map_grid-->7 × 7<!--/v--> detunings and probe ratios around the optimum (star). The offset ε of the narrow resonance from the red sideband, δ_eff, f_A and R are held, so that the powers follow the detuning. White lines are contours.*

The optimum lies at Δ/2π = <!--v:Delta-->23.7<!--/v--> MHz and Ω_p/Ω_c = <!--v:ratio-->0.0948<!--/v-->, against Δ/2π = <!--v:Delta_prev-->28.5<!--/v--> MHz and Ω_p/Ω_c = <!--v:ratio_prev-->0.117<!--/v--> in chapter 4.

## Comparison with chapter 4, and tolerances

The optimum of chapter 4, with its detuning referred to the shifted transition, already gives ⟨n⟩ after 10 ms = <!--v:n10_previous_config-->2.6 × 10⁻²<!--/v--> in this model, <!--v:self_change-->0.81<!--/v--> times its value in chapter 4 (Fig. 5.3a), and re-optimizing gains a further factor of <!--v:gain-->1.05<!--/v-->, to <!--v:n10-->2.5 × 10⁻²<!--/v-->, <!--v:factor-->0.78<!--/v--> times the value of chapter 4. The Zeeman and Stark shifts at the clock field thus lower ⟨n⟩ slightly and leave the optimum of chapter 4 nearly in place.

A common change of the powers of the control and the probe by <!--v:power_step-->1.6<!--/v--> percent raises ⟨n⟩ after 10 ms by <!--v:power_tol-->0.5<!--/v--> percent, against <!--v:power_tol_prev-->0.4<!--/v--> percent in chapter 4 (Fig. 5.3b). Over ±<!--v:delta_span-->12<!--/v--> kHz around the optimum in δ_eff, ⟨n⟩ after 10 ms rises by at most <!--v:delta_flat-->2<!--/v--> percent (Fig. 5.3c). Along this scan the other coordinates of the search, ε among them, are held, so that the optical powers change with δ_eff. It is not a scan at fixed laboratory powers ([Known limitations](../../docs/LIMITATIONS.md)).

![Cooling at the optimum and its tolerances](../images/fig3_optimum.png)

*__Fig. 5.3. Cooling at the optimum and its tolerances.__ (a) ⟨n⟩ against time from 200/30 µK, at the optimum, and at the optimum of chapter 4 in its own model and in the model of this chapter. (b, c) ⟨n⟩ after 10 ms and in the stationary state against a common change of the powers of the control and the probe, and against the two-photon detuning between the light-shifted clock states, around the optimum.*

## Initial temperature

<!-- begin starts_text -->
![The optimum against the initial temperature](../images/fig7_starts.png)

*__Fig. 5.7. The optimum against the initial temperature.__ The optimum of each initial temperature, radial/axial, found by its own search. (a) The initial ⟨n⟩. (b) ⟨n⟩ after 10 ms and in the stationary state, and after 10 ms at the settings of the optimum for 200/30 µK (squares). (c) The fraction of atoms lost in 10 ms, with an upper bound where it lies below the resolution of the master equation. (d to i) The detuning Δ/2π of the control, its Rabi frequency Ω_c/2π, the probe ratio Ω_p/Ω_c, the width γ₊/2π of the narrow dressed state, the two-photon detuning δ_eff/2π between the light-shifted clock states and the frequency shift f_A of the backward beam. The back-reflection R is 0.50, at its bound, at every initial temperature.*
<!-- end starts_text -->

At the settings of the optimum for 200/30 µK, the initial temperatures of 100/15 and 400/60 µK reach ⟨n⟩ after 10 ms = <!--v:at_default_colder-->2.46 × 10⁻²<!--/v--> and <!--v:at_default_hotter-->3.41 × 10⁻²<!--/v-->, and their own optima lower these (Fig. 5.7b) by factors of <!--v:gain_colder-->1.05<!--/v--> and <!--v:gain_hotter-->1.26<!--/v-->, to <!--v:n10_colder-->2.3 × 10⁻²<!--/v--> and <!--v:n10_hotter-->2.7 × 10⁻²<!--/v-->. At its own optimum the narrow resonance is γ₊/2π = <!--v:width_colder-->69.82<!--/v--> kHz wide for 100/15 µK and <!--v:width_hotter-->80.17<!--/v--> kHz for 400/60 µK, against <!--v:width-->74.54<!--/v--> kHz for 200/30 µK (Fig. 5.7g).

![Cooling from each initial temperature](../images/fig4_dynamics.png)

*__Fig. 5.4. Cooling from 100/15, 200/30 and 400/60 µK.__ (a) ⟨n⟩ against time from each initial temperature, at its own optimum. (b) The populations P_n of the axial levels from 200/30 µK at its optimum, at <!--v:dynamics_times-->0, 0.3, 1, 3 and 10<!--/v--> ms.*
