# 4. Single-laser tone generation: optimum, tolerances and initial temperatures

<!-- begin nav -->
[← 3. D1 manifold](../../03_d1_manifold/README.md) · [4. Single-laser tone generation](../README.md) · [All chapters](../../README.md#the-refinements-chapter-by-chapter) · [Index](../../INDEX.md) · [5. Zeeman and Stark shifts →](../../05_stark_zeeman/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [Optimum](#optimum) · [Map](#map) · [Comparison with chapter 3, and tolerances](#comparison-with-chapter-3-and-tolerances) · [Initial temperature](#initial-temperature) · [Two basins of the search](#two-basins-of-the-search)
<!-- end contents -->

## Optimum

<!-- begin optimum -->
| setting | value |
|---|---|
| initial internal state | \|F = 1, m_F = −1⟩, every other sublevel empty |
| initial temperature, radial and axial, and initial ⟨n⟩ | 200 µK, 30 µK, 1.680 |
| detuning of the control Δ/2π | 28.5 MHz |
| two-photon detuning of the tones δ/2π, and between the light-shifted clock states δ_eff/2π | +15.7 kHz, +6.8 kHz |
| control: Ω_c/2π | 6.02 MHz |
| probe: Ω_p/2π | 0.702 MHz |
| probe ratio Ω_p/Ω_c | 0.117 |
| Ω²/[4ω_z(Δ + ω_z)] with Ω² = Ω_c² + Ω_p², which is 1 where the light shift δ₊ of the narrow dressed state of the three-level atom equals ω_z | 1.06 |
| magnetic field along the fiber axis B | none |
| acousto-optic modulator, passed twice by the backward beam: shift f_A, drive frequency \|f_A\|/2, diffraction order | −925 MHz, 462 MHz, −1 |
| back-reflection R, a setting of at most 0.5 | 0.50, at this bound |
| electro-optic modulator: f_EOM, index β | 7760 MHz, 0.550 |
| forward power at the atoms | 0.088 µW |
| repumpers: detunings from \|1,+1⟩ → \|1′,0⟩ and \|2,−1⟩ → \|1′,0⟩ | +1770 MHz, −80 MHz |
| ⟨n⟩ after 10 ms | 3.3 × 10⁻² |
| population outside the axial ground level after 10 ms, 1 − P₀ | 2.2 × 10⁻² |
| stationary ⟨n⟩ | 3.1 × 10⁻² |
<!-- end optimum -->

*Table 4.5. The optimum for the default initial temperature, and the settings of the apparatus that realize it.*

The optimum takes the largest back-reflection, R = <!--v:R-->0.5<!--/v-->, and a small modulation index, β = <!--v:beta-->0.550<!--/v-->. There the F = 1 repumper, which the modulators tie to the probe, is as weak as they allow, and <!--v:inside-->0.96<!--/v--> of the atoms remain in the clock pair after 10 ms. The backward beam is shifted by f_A = <!--v:aom-->−925<!--/v--> MHz, and the electro-optic modulator runs at f_EOM = <!--v:eom-->7760<!--/v--> MHz.

## Map

![Optimization maps](../images/fig2_map.png)

*__Fig. 4.2. Optimization maps.__ ⟨n⟩ after 10 ms (a) and in the stationary state (b) on a grid of <!--v:map_grid-->7 × 7<!--/v--> detunings and probe ratios around the optimum (star). The offset ε of the narrow resonance from the red sideband, δ_eff, f_A and R are held, so that the powers follow the detuning. White lines are contours.*

The optimum lies at Δ/2π = <!--v:Delta-->28.5<!--/v--> MHz and Ω_p/Ω_c = <!--v:ratio-->0.117<!--/v-->, against Δ/2π = <!--v:Delta_prev-->80.8<!--/v--> MHz and Ω_p/Ω_c = <!--v:ratio_prev-->0.0527<!--/v--> in chapter 3.

## Comparison with chapter 3, and tolerances

The optimum of chapter 3, realized with one laser, gives ⟨n⟩ after 10 ms = <!--v:n10_previous_config-->1.5 × 10⁻¹<!--/v--> in the model of this chapter, against <!--v:n10_prev-->1.7 × 10⁻³<!--/v--> in the model of chapter 3 (Fig. 4.3a): there the frequency shift f_A puts the F = 2 repumper where chapter 3 has it, and R gives it the Rabi frequency of chapter 3 within R ≤ 0.5 ([Appendix D](APPENDIX.md#d-optimum-search)). Re-optimizing lowers ⟨n⟩ after 10 ms by a factor of <!--v:gain-->4.8<!--/v-->, to <!--v:n10-->3.3 × 10⁻²<!--/v-->, <!--v:factor-->20<!--/v--> times the value of chapter 3.

A common change of the powers of the control and the probe by <!--v:power_step-->1.6<!--/v--> percent raises ⟨n⟩ after 10 ms by <!--v:power_tol-->0.4<!--/v--> percent, against <!--v:power_tol_prev-->8.7<!--/v--> percent in chapter 3 (Fig. 4.3b). Over ±<!--v:delta_span-->12<!--/v--> kHz around the optimum in δ_eff, ⟨n⟩ after 10 ms rises by at most <!--v:delta_flat-->2<!--/v--> percent (Fig. 4.3c). Along this scan the other coordinates of the search, ε among them, are held, so that the optical powers change with δ_eff. It is not a scan at fixed laboratory powers ([Known limitations](../../docs/LIMITATIONS.md)).

![Cooling at the optimum and its tolerances](../images/fig3_optimum.png)

*__Fig. 4.3. Cooling at the optimum and its tolerances.__ (a) ⟨n⟩ against time from the default initial temperature, at the optimum, and at the optimum of chapter 3 in its own model and, realized with one laser, in the model of this chapter. (b, c) ⟨n⟩ after 10 ms and in the stationary state against a common change of the powers of the control and the probe, and against the two-photon detuning between the light-shifted clock states, around the optimum.*

## Initial temperature

<!-- begin starts -->
| | 100/15 µK | 200/30 µK | 400/60 µK |
|---|---|---|---|
| initial ⟨n⟩ | 0.632 | 1.680 | 3.969 |
| Δ/2π (MHz) | 32.0 | 28.5 | 26.0 |
| δ_eff/2π (kHz) | +5.8 | +6.8 | +6.8 |
| Ω_c/2π (MHz) | 6.34 | 6.02 | 5.74 |
| probe ratio Ω_p/Ω_c | 0.0878 | 0.117 | 0.142 |
| narrow width γ₊/2π (kHz) | 55.28 | 62.85 | 68.87 |
| f_A, drive \|f_A\|/2 (MHz) | −950, 475 | −925, 462 | −908, 454 |
| back-reflection R | 0.50 | 0.50 | 0.50 |
| ⟨n⟩ after 10 ms | 3.0 × 10⁻² | 3.3 × 10⁻² | 3.6 × 10⁻² |
| stationary ⟨n⟩ | 2.9 × 10⁻² | 3.1 × 10⁻² | 3.4 × 10⁻² |
| fraction lost in 10 ms | 8.8 × 10⁻⁸ | 8.5 × 10⁻⁶ | 6.3 × 10⁻⁴ |
<!-- end starts -->

*Table 4.6. The optimum for each initial temperature, radial/axial.*

At the settings of the default optimum, the colder and the hotter initial temperatures reach ⟨n⟩ after 10 ms = <!--v:at_default_colder-->3.15 × 10⁻²<!--/v--> and <!--v:at_default_hotter-->4.50 × 10⁻²<!--/v-->, and their own optima lower these by factors of <!--v:gain_colder-->1.06<!--/v--> and <!--v:gain_hotter-->1.27<!--/v-->, to <!--v:n10_colder-->3.0 × 10⁻²<!--/v--> and <!--v:n10_hotter-->3.6 × 10⁻²<!--/v-->. At its own optimum the narrow resonance is γ₊/2π = <!--v:width_colder-->55.28<!--/v--> kHz wide for the colder initial temperature and <!--v:width_hotter-->68.87<!--/v--> kHz for the hotter one, against <!--v:width-->62.85<!--/v--> kHz for the default one.

![Cooling from the three initial temperatures](../images/fig4_dynamics.png)

*__Fig. 4.4. Cooling from the three initial temperatures.__ (a) ⟨n⟩ against time from the three initial temperatures, each at its own optimum. (b) The populations P_n of the axial levels from the default initial temperature at its optimum, at <!--v:dynamics_times-->0, 0.3, 1, 3 and 10<!--/v--> ms.*

## Two basins of the search

⟨n⟩ after 10 ms has two basins in the settings of the modulators ([Appendix D](APPENDIX.md#d-optimum-search)). With a small back-reflection, the probe takes its power from the upper sideband of a strong forward beam at a large modulation index, and the F = 1 repumper is strong. The best optimum of this basin, which the searches begun at the optimum of chapter 3 reach, gives <!--v:other_basin-->9.19 × 10⁻²<!--/v--> after 10 ms. At the largest back-reflection the F = 1 repumper is weak and the modulation index small, and the optimum moves to a small detuning, Δ/2π = <!--v:Delta-->28.5<!--/v--> MHz, where the narrow resonance is <!--v:width-->62.85<!--/v--> kHz wide. Its stationary ⟨n⟩, <!--v:nss-->3.1 × 10⁻²<!--/v-->, lies <!--v:above_floor-->12<!--/v--> times above the limit (Γ/4Δ)² = <!--v:floor-->2.5 × 10⁻³<!--/v--> of the narrow resonance, because the scattering from the dark state and the slower repumping heat the motion.
