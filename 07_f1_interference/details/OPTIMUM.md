# 7. F′ = 1 interference: optimum, tolerances and initial temperatures

<!-- begin nav -->
[← 6. Second dark resonance](../../06_second_dark_state/README.md) · [7. F′ = 1 interference](../README.md) · [All chapters](../../README.md#the-refinements-chapter-by-chapter) · [Index](../../INDEX.md) · [8. Frozen three-dimensional cloud →](../../08_cloud/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [Optimum](#optimum) · [Map](#map) · [Comparison with chapter 6, and tolerances](#comparison-with-chapter-6-and-tolerances) · [Initial temperature](#initial-temperature) · [Search with the opposite sign of f_A](#search-with-the-opposite-sign-of-f_a)
<!-- end contents -->

## Optimum

<!-- begin optimum -->
| setting | value |
|---|---|
| initial internal state | \|F = 1, m_F = −1⟩, every other sublevel empty |
| initial temperature, radial and axial, and initial ⟨n⟩ | 200 µK, 30 µK, 1.680 |
| detuning of the control Δ/2π | 45.4 MHz |
| two-photon detuning of the tones δ/2π, and between the light-shifted clock states δ_eff/2π | +24.8 kHz, +25.8 kHz |
| control: Ω_c/2π | 7.51 MHz |
| probe: Ω_p/2π | 0.518 MHz |
| probe ratio Ω_p/Ω_c; Ω²/[4ω_z(Δ + ω_z)] with Ω² = Ω_c² + Ω_p², which is 1 where the light shift δ₊ of the narrow dressed state of the three-level atom equals ω_z | 0.0689; 1.0291 |
| magnetic field along the fiber axis B | +0.059 G |
| acousto-optic modulator, passed twice by the backward beam: shift f_A, drive frequency \|f_A\|/2, diffraction order | −975.0 MHz, 487.5 MHz, −1 |
| back-reflection R, a setting of at most 0.5 | 0.5000, at this bound |
| electro-optic modulator: f_EOM, index β | 7809.7 MHz, 0.3328 |
| forward power at the atoms | 0.125 µW |
| repumpers: detunings from \|1,+1⟩ → \|1′,0⟩ and \|2,−1⟩ → \|1′,0⟩ | +1837.0 MHz, −113.0 MHz |
| ⟨n⟩ after 10 ms | 5.17 × 10⁻³ |
| population of the axial ground level after 10 ms | 0.9953 |
| stationary ⟨n⟩ | 4.53 × 10⁻³ |
<!-- end optimum -->

*Table 7.5. The optimum for the default initial temperature, and the settings of the apparatus that realize it.*

## Map

![Optimization maps](../images/fig2_map.png)

*Figure 7.2. ⟨n⟩ after 10 ms (a) and in the stationary state (b) on a grid of <!--v:map_grid-->7 × 7<!--/v--> detunings and probe ratios around the optimum (star). The offset ε of the narrow resonance from the red sideband, δ_eff, f_A, R and B are held, so that the powers follow the detuning; white lines are contours.*

At small probe ratios the cooling does not reach its stationary value within 10 ms: the lowest stationary ⟨n⟩ of the map, <!--v:ss_low-->4.18 × 10⁻³<!--/v-->, lies at r = <!--v:ss_low_ratio-->0.0508<!--/v-->, a weaker probe than at the optimum after 10 ms, Ω_p/Ω_c = <!--v:ratio-->0.0689<!--/v-->.

## Comparison with chapter 6, and tolerances

With the frequencies and powers of the four tones, and the field, held at the optimum of chapter 6, the model of this chapter gives ⟨n⟩ after 10 ms = <!--v:n10_previous_config-->5.38 × 10⁻³<!--/v-->, against <!--v:n10_prev-->4.97 × 10⁻³<!--/v--> in the model of chapter 6 (Fig. 7.3a); the red sideband is then excited at <!--v:red_prev_here-->0.882<!--/v--> S₀, against <!--v:red-->0.893<!--/v--> S₀ at the optimum of this chapter, with S₀ = Ω_p²/Γ the peak rate of the probe transition alone. Re-optimizing lowers the detuning of the control from <!--v:Delta_prev-->49.0<!--/v--> to <!--v:Delta-->45.4<!--/v--> MHz and the probe ratio from <!--v:ratio_prev-->0.0707<!--/v--> to <!--v:ratio-->0.0689<!--/v-->, raises the field from <!--v:B_prev-->+0.052<!--/v--> to <!--v:B-->+0.059<!--/v--> G, and brings ⟨n⟩ after 10 ms to <!--v:n10-->5.17 × 10⁻³<!--/v-->, a factor of <!--v:gain-->1.04<!--/v--> below the value with the tones of chapter 6 and <!--v:factor-->1.04<!--/v--> times the value of chapter 6 in its own model. The two-photon detuning δ_eff between the light-shifted clock states leaves out the light shift of the paths through F′ = 1, which this chapter makes coherent, so that the same probe has a coordinate δ_eff <!--v:delta_shift-->17<!--/v--> kHz higher here than in chapter 6; the two-photon detuning δ of the tones does not depend on this, and the search raises it from <!--v:delta_prev-->+11.6<!--/v--> to <!--v:delta-->+24.8<!--/v--> kHz.

A common change of the powers of the control and the probe by <!--v:power_step-->1.6<!--/v--> percent raises ⟨n⟩ after 10 ms by <!--v:power_tol-->2.2<!--/v--> percent, against <!--v:power_tol_prev-->1.9<!--/v--> percent in chapter 6 (Fig. 7.3b). Over ±<!--v:delta_span-->12<!--/v--> kHz around the optimum in δ_eff, ⟨n⟩ after 10 ms rises by at most <!--v:delta_flat-->3<!--/v--> percent (Fig. 7.3c). Along this scan the other coordinates of the search, ε among them, are held, so that the optical powers change with δ_eff; it is not a scan at fixed laboratory powers ([Known limitations](../../README.md#known-limitations)).

![Cooling at the optimum and its tolerances](../images/fig3_optimum.png)

*Figure 7.3. (a) ⟨n⟩ against time from the default initial temperature, at the optimum, and at the optimum of chapter 6 in its own model and, with its tones and field held, in the model of this chapter. (b, c) ⟨n⟩ after 10 ms and in the stationary state against a common change of the powers of the control and the probe, and against the two-photon detuning between the light-shifted clock states, around the optimum.*

## Initial temperature

<!-- begin starts -->
| | 100/15 µK | 200/30 µK | 400/60 µK |
|---|---|---|---|
| initial ⟨n⟩ | 0.632 | 1.680 | 3.969 |
| Δ/2π (MHz) | 52.8 | 45.4 | 41.9 |
| δ_eff/2π (kHz) | +45.8 | +25.8 | +26.8 |
| Ω_c/2π (MHz) | 8.32 | 7.51 | 7.25 |
| probe ratio Ω_p/Ω_c | 0.0488 | 0.0689 | 0.0805 |
| narrow width γ₊/2π (kHz) | 35.15 | 38.69 | 42.29 |
| f_A, drive \|f_A\|/2 (MHz); R | −1012.5, 506.2; 0.5000 | −975.0, 487.5; 0.5000 | −956.2, 478.1; 0.5000 |
| ⟨n⟩ after 10 ms | 4.53 × 10⁻³ | 5.17 × 10⁻³ | 5.50 × 10⁻³ |
| stationary ⟨n⟩ | 4.16 × 10⁻³ | 4.53 × 10⁻³ | 4.92 × 10⁻³ |
| fraction lost in 10 ms | < 10⁻⁹ | 6.2 × 10⁻⁸ | 9.4 × 10⁻⁵ |
<!-- end starts -->

*Table 7.6. The optimum for each initial temperature, radial/axial.*

At the settings of the default optimum, the colder and the hotter initial temperatures reach ⟨n⟩ after 10 ms = <!--v:at_default_colder-->4.79 × 10⁻³<!--/v--> and <!--v:at_default_hotter-->6.29 × 10⁻³<!--/v-->; their own optima lower these by factors of <!--v:gain_colder-->1.06<!--/v--> and <!--v:gain_hotter-->1.14<!--/v-->. From the hotter initial temperature, which has more quanta to remove in 10 ms, the search chooses a stronger probe, which cools faster: from the colder to the hotter initial temperature the probe ratio rises from <!--v:ratio_colder-->0.0488<!--/v--> to <!--v:ratio_hotter-->0.0805<!--/v-->, and the width γ₊/2π of the narrow dressed state from <!--v:width_colder-->35.15<!--/v--> through <!--v:width-->38.69<!--/v--> to <!--v:width_hotter-->42.29<!--/v--> kHz.

![Cooling from the three initial temperatures](../images/fig4_dynamics.png)

*Figure 7.4. (a) ⟨n⟩ against time from the three initial temperatures, each at its own optimum. (b) The populations P_n of the axial levels from the default initial temperature at its optimum, at <!--v:dynamics_times-->0, 0.3, 1, 3 and 10<!--/v--> ms.*

## Search with the opposite sign of f_A

The search repeated from the mirrored setting, with the frequency shift of the acousto-optic modulator at f_A = <!--v:aom_other-->+975.0<!--/v--> MHz, driven at <!--v:drive_other-->487.5<!--/v--> MHz, ends at its limit of iterations with ⟨n⟩ after 10 ms = <!--v:n10_other-->2.78 × 10⁻²<!--/v-->, <!--v:other_factor-->5.4<!--/v--> times the optimum. With f_A > 0 the F = 2 repumper lies above F′ = 2, far from the transitions that empty the F = 2 sublevels outside the clock pair ([Design choices](../../DESIGN.md#sign-of-the-acousto-optic-frequency-shift)), so that f_A < 0 remains the better sign.
