# 3. D1 manifold: optimum, tolerances and initial temperatures

<!-- begin nav -->
[← 2. Lattice-site motion](../../02_lattice_motion/README.md) · [3. D1 manifold](../README.md) · [All chapters](../../README.md#the-refinements-chapter-by-chapter) · [Index](../../INDEX.md) · [4. Single-laser tone generation →](../../04_eom_aom/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [Optimum](#optimum) · [Map](#map) · [Comparison with chapter 2, and tolerances](#comparison-with-chapter-2-and-tolerances) · [Initial temperature](#initial-temperature) · [Discussion](#discussion)
<!-- end contents -->

## Optimum

<!-- begin optimum -->
| setting | value |
|---|---|
| initial internal state | \|F = 1, m_F = −1⟩, every other sublevel empty |
| initial temperature, radial and axial, and initial ⟨n⟩ | 200 µK, 30 µK, 1.680 |
| detuning of the control Δ/2π | 80.8 MHz |
| two-photon detuning of the tones δ/2π, and between the light-shifted clock states δ_eff/2π | +58.4 kHz, +21.8 kHz |
| control: Ω_c/2π, power | 10.19 MHz, 0.22 µW |
| probe: Ω_p/2π, power | 0.537 MHz, 1.80 nW |
| probe ratio Ω_p/Ω_c | 0.0527 |
| Ω²/[4ω_z(Δ + ω_z)] with Ω² = Ω_c² + Ω_p², which is 1 where the light shift δ₊ of the narrow dressed state of the three-level atom equals ω_z | 1.06 |
| F = 1 repumper: detuning from \|1,+1⟩ → \|1′,0⟩, Ω/2π, power | +0.00 MHz, 0.340 MHz, 0.72 nW |
| F = 2 repumper: detuning from \|2,−1⟩ → \|1′,0⟩, Ω/2π, power | +10.00 MHz, 0.708 MHz, 1.05 nW |
| magnetic field along the fiber axis B | none |
| ⟨n⟩ after 10 ms | 1.7 × 10⁻³ |
| population outside the axial ground level after 10 ms, 1 − P₀ | 1.3 × 10⁻³ |
| stationary ⟨n⟩ | 1.6 × 10⁻³ |
<!-- end optimum -->

*Table 3.4. The optimum with the sixteen sublevels and four independent tones, for the initial temperature of 200/30 µK. The powers are those of guided LP01 beams with the stated Rabi frequencies on the axis.*

## Map

![Optimization maps](../images/fig2_map.png)

*__Fig. 3.2. Optimization maps.__ ⟨n⟩ after 10 ms (a) and in the stationary state (b) on a grid of 7 × 7 detunings and probe ratios around the optimum (star), with ε, δ_eff and the repumpers held, so that the powers follow the detuning. White lines are contours.*

## Comparison with chapter 2, and tolerances

The optimum of chapter 2, completed by the repumpers at which the search of [Appendix E](APPENDIX.md#e-optimum-search) begins, gives ⟨n⟩ after 10 ms = <!--v:n10_previous_config-->3.6 × 10⁻³<!--/v--> in this model, against <!--v:n10_prev-->8.3 × 10⁻⁴<!--/v--> in the model of chapter 2 (Fig. 3.3a). Most of the factor of <!--v:gain-->2.1<!--/v--> that re-optimizing gains comes from the repumpers: the settings of chapter 2 with the optimum repumpers already give <!--v:prev_reps-->2.02 × 10⁻³<!--/v-->. The optimum moves from Δ/2π = <!--v:Delta_prev-->104.1<!--/v--> MHz and Ω_p/Ω_c = <!--v:ratio_prev-->0.0447<!--/v--> in chapter 2 to Δ/2π = <!--v:Delta-->80.8<!--/v--> MHz and Ω_p/Ω_c = <!--v:ratio-->0.0527<!--/v-->, with the F = 1 repumper <!--v:rep1-->+0.0<!--/v--> MHz from its reference transition at Ω/2π = <!--v:rep1_rabi-->0.340<!--/v--> MHz, and the F = 2 repumper <!--v:rep2-->+10.0<!--/v--> MHz from its reference transition at Ω/2π = <!--v:rep2_rabi-->0.708<!--/v--> MHz, and it brings ⟨n⟩ after 10 ms to <!--v:n10-->1.7 × 10⁻³<!--/v-->, <!--v:factor-->2.0<!--/v--> times the value of chapter 2. A common change of the powers of the control and the probe by <!--v:power_step-->1.6<!--/v--> percent raises ⟨n⟩ after 10 ms by <!--v:power_tol-->8.7<!--/v--> percent, against <!--v:power_tol_prev-->10.7<!--/v--> percent in chapter 2, and over ±<!--v:delta_span-->12<!--/v--> kHz around the optimum in δ_eff it rises by at most <!--v:delta_flat-->2<!--/v--> percent (Fig. 3.3b, c). Along the scan in the two-photon detuning the other coordinates of the search, ε among them, are held, so that the optical powers change with δ_eff. It is not a scan at fixed laboratory powers ([Known limitations](../../docs/LIMITATIONS.md)).

![Cooling at the optimum and its tolerances](../images/fig3_optimum.png)

*__Fig. 3.3. Cooling at the optimum and its tolerances.__ (a) ⟨n⟩ against time from 200/30 µK, at the optimum, and at the optimum of chapter 2 in its own model and in the model of this chapter. (b, c) ⟨n⟩ after 10 ms and in the stationary state against a common change of the powers of the control and the probe, and against the two-photon detuning between the light-shifted clock states, around the optimum.*

## Initial temperature

<!-- begin starts_text -->
![The optimum against the initial temperature](../images/fig7_starts.png)

*__Fig. 3.7. The optimum against the initial temperature.__ The optimum of each initial temperature, radial/axial, found by its own search. (a) The initial ⟨n⟩. (b) ⟨n⟩ after 10 ms and in the stationary state, and after 10 ms at the settings of the optimum for 200/30 µK (squares). (c) The fraction of atoms lost in 10 ms, with an upper bound where it lies below the resolution of the master equation. (d to i) The detuning Δ/2π of the control, its Rabi frequency Ω_c/2π, the probe ratio Ω_p/Ω_c, the width γ₊/2π of the narrow dressed state, the two-photon detuning δ_eff/2π between the light-shifted clock states and the Rabi frequencies Ω/2π of the F = 1 repumper (triangles) and of the F = 2 repumper (squares). The F = 1 and F = 2 repumpers lie +0.0 and +10.0 MHz from their reference transitions at every initial temperature.*
<!-- end starts_text -->

At its own optimum the narrow resonance is γ₊/2π = <!--v:width_colder-->18.57<!--/v--> kHz wide for the cloud at 100/15 µK and <!--v:width_hotter-->28.67<!--/v--> kHz for that at 400/60 µK, against <!--v:width-->22.63<!--/v--> kHz at 200/30 µK (Fig. 3.7g). After 10 ms the cloud at 100/15 µK reaches ⟨n⟩ = <!--v:n10_colder-->1.4 × 10⁻³<!--/v--> and that at 400/60 µK <!--v:n10_hotter-->2.3 × 10⁻³<!--/v--> (Fig. 3.7b). At the settings of the optimum for 200/30 µK the two clouds would reach <!--v:at_default_colder-->1.56 × 10⁻³<!--/v--> and <!--v:at_default_hotter-->1.30 × 10⁻²<!--/v-->, so re-optimizing for the initial temperature lowers ⟨n⟩ after 10 ms by a factor of <!--v:gain_colder-->1.09<!--/v--> at 100/15 µK and <!--v:gain_hotter-->5.8<!--/v--> at 400/60 µK. Compared with chapter 2, the cloud at 100/15 µK loses the most: its ⟨n⟩ after 10 ms rises by a factor of <!--v:factor_colder-->6.3<!--/v--> and lies within <!--v:close_colder-->1<!--/v--> percent of its stationary value, so the scattering out of the dark state, not the initial temperature, sets the result. The cloud at 400/60 µK loses a factor of <!--v:factor_hotter-->1.33<!--/v-->. ⟨n⟩ after 10 ms depends only weakly on the two-photon detuning, which the search therefore determines only to about ten kilohertz (Fig. 3.7h).

![Cooling dynamics from each initial temperature](../images/fig4_dynamics.png)

*__Fig. 3.4. Cooling dynamics from 100/15, 200/30 and 400/60 µK.__ (a) ⟨n⟩ against time from each initial temperature, at its own optimum. (b) The populations P_n of the axial levels from 200/30 µK at its optimum, at 0, 0.3, 1, 3 and 10 ms. The levels above the lowest few keep populations of order 10⁻⁷, the remainder of the thermal tail, and the small rise at the highest kept level results from truncating the motion at that level, whose weight the [validation](VALIDATION.md) bounds.*

## Discussion

The sixteen sublevels of the D1 line raise ⟨n⟩ after 10 ms by a factor of <!--v:factor-->2.0<!--/v--> for the initial temperature of 200/30 µK, through two effects. In the Λ system of chapter 2 at the same detuning, Rabi frequencies and two-photon detuning δ_eff, the stationary ⟨n⟩ is <!--v:lambda_nss-->9.7 × 10⁻⁴<!--/v-->, already <!--v:lambda_above-->3.1<!--/v--> times the limit (Γ/4Δ)² = <!--v:floor-->3.2 × 10⁻⁴<!--/v--> at this smaller detuning. The manifold adds the off-resonant couplings of the control and the probe to the other transitions, which scatter photons from the dark state ([Fig. 3.6](MODEL.md#clock-state-light-shifts-and-scattering)), mostly the control on |1,−1⟩ → |2′,−2⟩, <!--v:dominant_D-->6.75<!--/v--> GHz below that transition. Half of these events return the atom to |1,−1⟩ with the recoil of two photons. The other half leave it in |2,−2⟩ or |2,−1⟩, from which the repumpers return it after further photons. This heating raises the stationary ⟨n⟩ by a further factor of <!--v:scatter_factor-->1.60<!--/v-->, to <!--v:nss-->1.6 × 10⁻³<!--/v-->, and after 10 ms ⟨n⟩ is within <!--v:close-->7<!--/v--> percent of it.

The repumpers carry most of the re-optimization gain, while their detunings matter little where the search left them, the F = 1 repumper on its reference transition and the F = 2 repumper <!--v:rep2-->+10.0<!--/v--> MHz from its own. In the last iterations of the search, no change of either detuning by <!--v:rep_step-->1.25<!--/v--> MHz lowered ⟨n⟩ after 10 ms by more than 10⁻⁴ of itself. The two repumpers then lie <!--v:secular-->10<!--/v--> MHz from their common two-photon resonance, where the model admits no less than 5 MHz.

Two approximations of this chapter are tested at the optimum ([validation](VALIDATION.md#model-approximations)): every pair of tones treated incoherently stays at least <!--v:secular-->10<!--/v--> MHz from two-photon resonance, and the interference through |1′,0⟩, which chapter 7 adds, changes ⟨n⟩ after 10 ms by <!--v:f1_change-->+19<!--/v--> percent. The second Λ system is not tested here. Chapter 5 detunes it with the magnetic field, and chapter 6 adds its dark resonance.
