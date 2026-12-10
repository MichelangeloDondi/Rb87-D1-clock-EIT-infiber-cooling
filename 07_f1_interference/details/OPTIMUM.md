# 7. F′ = 1 interference: optimum, tolerances and initial temperatures

<!-- begin nav -->
[← 6. Second dark resonance](../../06_second_dark_state/README.md) · [7. F′ = 1 interference](../README.md) · [All chapters](../../README.md#the-refinements-chapter-by-chapter) · [Index](../../INDEX.md) · [8. Frozen three-dimensional cloud →](../../08_cloud/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [Optimum](#optimum) · [Map](#map) · [Comparison with chapter 6, and tolerances](#comparison-with-chapter-6-and-tolerances) · [Initial temperature](#initial-temperature) · [Initial internal state](#initial-internal-state) · [Search with the opposite sign of f_A](#search-with-the-opposite-sign-of-f_a) · [The optimum at high field](#the-optimum-at-high-field)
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

*Table 7.4. The optimum for the initial temperature of 200/30 µK, and the settings of the apparatus that realize it.*

## Map

![Optimization maps](../images/fig2_map.png)

*__Fig. 7.2. Optimization maps.__ ⟨n⟩ after 10 ms (a) and in the stationary state (b) on a grid of <!--v:map_grid-->7 × 7<!--/v--> detunings and probe ratios around the optimum (star). The offset ε of the narrow resonance from the red sideband, δ_eff, f_A, R and B are held, so that the powers follow the detuning. White lines are contours.*

At small probe ratios the cooling does not reach its stationary value within 10 ms: the lowest stationary ⟨n⟩ of the map, <!--v:ss_low-->4.2 × 10⁻³<!--/v-->, lies at r = <!--v:ss_low_ratio-->0.0508<!--/v-->, a weaker probe than at the optimum after 10 ms, Ω_p/Ω_c = <!--v:ratio-->0.0689<!--/v-->.

## Comparison with chapter 6, and tolerances

With the frequencies and powers of the four tones, and the field, held at the optimum of chapter 6, the model of this chapter gives ⟨n⟩ after 10 ms = <!--v:n10_previous_config-->5.4 × 10⁻³<!--/v-->, against <!--v:n10_prev-->5.0 × 10⁻³<!--/v--> in the model of chapter 6 (Fig. 7.3a). The red sideband is then excited at <!--v:red_prev_here-->0.882<!--/v--> S₀, against <!--v:red-->0.893<!--/v--> S₀ at the optimum of this chapter, with S₀ = Ω_p²/Γ the peak rate of the probe transition alone. Re-optimizing lowers the detuning of the control from <!--v:Delta_prev-->49.0<!--/v--> to <!--v:Delta-->45.4<!--/v--> MHz and the probe ratio from <!--v:ratio_prev-->0.0707<!--/v--> to <!--v:ratio-->0.0689<!--/v-->, raises the field from <!--v:B_prev-->+52 mG<!--/v--> to <!--v:B-->+59 mG<!--/v-->, and brings ⟨n⟩ after 10 ms to <!--v:n10-->5.2 × 10⁻³<!--/v-->, a factor of <!--v:gain-->1.04<!--/v--> below the value with the tones of chapter 6 and <!--v:factor-->1.04<!--/v--> times the value of chapter 6 in its own model. The two-photon detuning δ_eff between the light-shifted clock states leaves out the light shift of the paths through F′ = 1, which this chapter makes coherent, so that the same probe has a coordinate δ_eff <!--v:delta_shift-->17<!--/v--> kHz higher here than in chapter 6. The two-photon detuning δ of the tones does not depend on this, and the search raises it from <!--v:delta_prev-->+11.6<!--/v--> to <!--v:delta-->+24.8<!--/v--> kHz.

A common change of the powers of the control and the probe by <!--v:power_step-->1.6<!--/v--> percent raises ⟨n⟩ after 10 ms by <!--v:power_tol-->2.2<!--/v--> percent, against <!--v:power_tol_prev-->1.9<!--/v--> percent in chapter 6 (Fig. 7.3b). Over ±<!--v:delta_span-->12<!--/v--> kHz around the optimum in δ_eff, ⟨n⟩ after 10 ms rises by at most <!--v:delta_flat-->3<!--/v--> percent (Fig. 7.3c). Along this scan the other coordinates of the search, ε among them, are held, so that the optical powers change with δ_eff. It is not a scan at fixed laboratory powers ([Known limitations](../../docs/LIMITATIONS.md)).

![Cooling at the optimum and its tolerances](../images/fig3_optimum.png)

*__Fig. 7.3. Cooling at the optimum and its tolerances.__ (a) ⟨n⟩ against time from 200/30 µK, at the optimum, and at the optimum of chapter 6 in its own model and, with its tones and field held, in the model of this chapter. (b, c) ⟨n⟩ after 10 ms and in the stationary state against a common change of the powers of the control and the probe, and against the two-photon detuning between the light-shifted clock states, around the optimum.*

## Initial temperature

![Cooling from each initial temperature](../images/fig4_dynamics.png)

*__Fig. 7.4. Cooling from 100/15, 200/30 and 400/60 µK.__ (a) ⟨n⟩ against time from each initial temperature, at its own optimum. (b) The populations P_n of the axial levels from 200/30 µK at its optimum, at <!--v:dynamics_times-->0, 0.3, 1, 3 and 10<!--/v--> ms.*

At the settings of the optimum for 200/30 µK, the initial temperatures of 100/15 and 400/60 µK reach ⟨n⟩ after 10 ms = <!--v:at_default_colder-->4.79 × 10⁻³<!--/v--> and <!--v:at_default_hotter-->6.29 × 10⁻³<!--/v-->. Their own optima lower these by factors of <!--v:gain_colder-->1.06<!--/v--> and <!--v:gain_hotter-->1.14<!--/v--> (Fig. 7.9b).

From 400/60 µK, which has more quanta to remove in 10 ms, the search chooses a stronger probe, which cools faster: from 100/15 to 400/60 µK the probe ratio rises from <!--v:ratio_colder-->0.0488<!--/v--> to <!--v:ratio_hotter-->0.0805<!--/v-->, and the width γ₊/2π of the narrow dressed state from <!--v:width_colder-->35.15<!--/v--> through <!--v:width-->38.69<!--/v--> to <!--v:width_hotter-->42.29<!--/v--> kHz (Fig. 7.9f, g).

<!-- begin starts_text -->
![The optimum against the initial temperature](../images/fig9_starts.png)

*__Fig. 7.9. The optimum against the initial temperature.__ The optimum of each initial temperature, radial/axial, found by its own search. (a) The initial ⟨n⟩. (b) ⟨n⟩ after 10 ms and in the stationary state, and after 10 ms at the settings of the optimum for 200/30 µK (squares). (c) The fraction of atoms lost in 10 ms, with an upper bound where it lies below the resolution of the master equation. (d to i) The detuning Δ/2π of the control, its Rabi frequency Ω_c/2π, the probe ratio Ω_p/Ω_c, the width γ₊/2π of the narrow dressed state, the two-photon detuning δ_eff/2π between the light-shifted clock states and the frequency shift f_A of the backward beam. The back-reflection R is 0.50, at its bound, at every initial temperature.*
<!-- end starts_text -->

## Initial internal state

Every chapter starts each atom in \|1,−1⟩, one state of the clock pair, as after a complete optical pumping, which the model does not include. The tones themselves pump an atom from the other sublevels: the control empties \|2,−1⟩, \|2,0⟩ and \|2,+2⟩, the probe \|1,+1⟩, and the F = 2 repumper \|2,−2⟩, while \|1,0⟩ is cooled by the second Λ system where it is ([Design choices](../../DESIGN.md#sign-of-the-acousto-optic-frequency-shift)). Started from mixtures over several sublevels, at the optimum for 200/30 µK the atom reaches a ⟨n⟩ after 10 ms <!--v:start_low-->+8<!--/v--> to <!--v:start_high-->+10<!--/v--> percent higher (Fig. 7.10b): the pumping slows the first millisecond of the cooling (a), and the clock pair holds a few percent fewer atoms after 10 ms (c).

<!-- begin start_states_text -->
![Four initial internal states](../images/fig10_start_states.png)

*__Fig. 7.10. Four initial internal states.__ At the optimum for 200/30 µK, from |1,−1⟩ and from equal mixtures without coherence over the three sublevels of F = 1, the five of F = 2 and all eight ground sublevels, each with the thermal axial distribution of 200/30 µK (`python run.py start_states`, core.manifold.run_start_states). (a) ⟨n⟩ from each mixture relative to ⟨n⟩ from |1,−1⟩, against time. (b) The change of ⟨n⟩ (filled) and of the population 1 − P₀ outside the axial ground level (hatched) after 10 ms, against the start in |1,−1⟩. (c) The population of the clock pair after 10 ms.*
<!-- end start_states_text -->

## Search with the opposite sign of f_A

The search repeated from the mirrored setting, with the frequency shift of the acousto-optic modulator (AOM) at f_A > 0, converges after <!--v:other_iterations-->165<!--/v--> iterations at f_A = <!--v:aom_other-->+980<!--/v--> MHz, driven at <!--v:drive_other-->490<!--/v--> MHz, with ⟨n⟩ after 10 ms = <!--v:n10_other-->2.1 × 10⁻²<!--/v-->, <!--v:other_factor-->4.1<!--/v--> times the optimum. Two of its settings end on the bounds of their searched ranges: ε at <!--v:eps_other-->−50<!--/v--> kHz, and δ_eff at <!--v:deff_other-->+300<!--/v--> kHz, <!--v:deff_gap-->1.2<!--/v--> kHz below the axial trap frequency ω_z/2π = <!--v:omega_z-->301.24<!--/v--> kHz, where the two tones approach the resonance of Raman sideband cooling, a scheme this study does not search. With f_A > 0 the F = 2 repumper lies above F′ = 2, far from every F = 2 transition, so that \|2,−2⟩, which only it can empty, is emptied slowly ([Design choices](../../DESIGN.md#sign-of-the-acousto-optic-frequency-shift)), and f_A < 0 remains the better sign within the searched ranges.

## The optimum at high field

The search repeated from the optimum at high field of chapter 6, within ±<!--v:B_range-->50<!--/v--> G, converges after <!--v:hf_iterations-->26<!--/v--> iterations at B = <!--v:hf_B-->+30.0 G<!--/v-->, with ⟨n⟩ after 10 ms = <!--v:hf_n10-->8.2 × 10⁻³<!--/v-->, <!--v:hf_factor-->1.58<!--/v--> times the optimum near zero field. The paths through F′ = 1 keep the second configuration of the field and its mechanism, in which the Zeeman shifts bring the probe and the control near the transitions out of the sublevels that leak from the clock pair ([chapter 6, The optimum at high field](../../06_second_dark_state/details/OPTIMUM.md#the-optimum-at-high-field) and [Design choices](../../DESIGN.md#two-field-configurations)).
