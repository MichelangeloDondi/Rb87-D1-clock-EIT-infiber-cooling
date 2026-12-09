# 6. Second dark resonance: optimum, tolerances and initial temperatures

<!-- begin nav -->
[← 5. Zeeman and Stark shifts](../../05_stark_zeeman/README.md) · [6. Second dark resonance](../README.md) · [All chapters](../../README.md#the-refinements-chapter-by-chapter) · [Index](../../INDEX.md) · [7. F′ = 1 interference →](../../07_f1_interference/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [Optimum](#optimum) · [Map](#map) · [Comparison with chapter 5, and tolerances](#comparison-with-chapter-5-and-tolerances) · [Initial temperature](#initial-temperature) · [Search from the clock field](#search-from-the-clock-field)
<!-- end contents -->

## Optimum

<!-- begin optimum -->
| setting | value |
|---|---|
| initial internal state | \|F = 1, m_F = −1⟩, every other sublevel empty |
| initial temperature, radial and axial, and initial ⟨n⟩ | 200 µK, 30 µK, 1.680 |
| detuning of the control Δ/2π | 49.0 MHz |
| two-photon detuning of the tones δ/2π, and between the light-shifted clock states δ_eff/2π | +11.6 kHz, −4.2 kHz |
| control: Ω_c/2π | 7.64 MHz |
| probe: Ω_p/2π | 0.540 MHz |
| probe ratio Ω_p/Ω_c; Ω²/[4ω_z(Δ + ω_z)] with Ω² = Ω_c² + Ω_p², which is 1 where the light shift δ₊ of the narrow dressed state of the three-level atom equals ω_z | 0.0707; 0.9874 |
| magnetic field along the fiber axis B | +0.052 G |
| acousto-optic modulator, passed twice by the backward beam: shift f_A, drive frequency \|f_A\|/2, diffraction order | −984.4 MHz, 492.2 MHz, −1 |
| back-reflection R, a setting of at most 0.5 | 0.5000, at this bound |
| electro-optic modulator: f_EOM, index β | 7819.1 MHz, 0.3413 |
| forward power at the atoms | 0.129 µW |
| repumpers: detunings from \|1,+1⟩ → \|1′,0⟩ and \|2,−1⟩ → \|1′,0⟩ | +1849.9 MHz, −118.8 MHz |
| ⟨n⟩ after 10 ms | 4.97 × 10⁻³ |
| population of the axial ground level after 10 ms | 0.9955 |
| stationary ⟨n⟩ | 4.22 × 10⁻³ |
<!-- end optimum -->

*Table 6.5. The optimum for the default initial temperature, with both dark resonances and the field as a setting, and the settings of the apparatus that realize it.*

The optimum lies at B = <!--v:B-->+0.052<!--/v--> G, close to zero field. The backward beam is shifted by f_A = <!--v:aom-->−984.4<!--/v--> MHz and carries R = <!--v:R-->0.5<!--/v--> of the forward power; the electro-optic modulator runs at f_EOM = <!--v:eom-->7819.1<!--/v--> MHz with the index β = <!--v:beta-->0.341<!--/v-->.

## Map

![Optimization maps](../images/fig2_map.png)

*Figure 6.2. ⟨n⟩ after 10 ms (a) and in the stationary state (b) on a grid of <!--v:map_grid-->7 × 7<!--/v--> detunings and probe ratios around the optimum (star). The offset ε of the narrow resonance from the red sideband, δ_eff, f_A, R and B are held, so that the powers follow the detuning; white lines are contours.*

The optimum lies at Δ/2π = <!--v:Delta-->49.0<!--/v--> MHz and Ω_p/Ω_c = <!--v:ratio-->0.0707<!--/v-->, against Δ/2π = <!--v:Delta_prev-->23.7<!--/v--> MHz and Ω_p/Ω_c = <!--v:ratio_prev-->0.0948<!--/v--> in chapter 5.

## Comparison with chapter 5, and tolerances

The optimum of chapter 5 gives ⟨n⟩ after 10 ms = <!--v:n10_previous_config-->2.72 × 10⁻²<!--/v--> in this model (Fig. 6.3a), and re-optimizing gains a factor of <!--v:gain-->5.5<!--/v-->, to <!--v:n10-->4.97 × 10⁻³<!--/v-->, <!--v:factor-->0.20<!--/v--> times the value of chapter 5. The second dark resonance turns from a loss channel into a second cooling channel: at an axial field of about 50 mG both Λ systems have their narrow resonance on the red sideband. The price is the sensitivity to the magnetic field ([Magnetic field](FIELD.md)): along the axis the second resonance moves at 1.4 MHz/G, and at such a small field a transverse component of a few tens of milligauss tilts the quantization axis enough to open π transitions.

A common change of the powers of the control and the probe by <!--v:power_step-->1.6<!--/v--> percent raises ⟨n⟩ after 10 ms by <!--v:power_tol-->1.9<!--/v--> percent, against <!--v:power_tol_prev-->0.5<!--/v--> percent in chapter 5 (Fig. 6.3b). Over ±<!--v:delta_span-->12<!--/v--> kHz around the optimum in δ_eff, ⟨n⟩ after 10 ms rises by at most <!--v:delta_flat-->2<!--/v--> percent (Fig. 6.3c). Along this scan the other coordinates of the search, ε among them, are held, so that the optical powers change with δ_eff; it is not a scan at fixed laboratory powers ([Known limitations](../../README.md#known-limitations)).

![Cooling at the optimum and its tolerances](../images/fig3_optimum.png)

*Figure 6.3. (a) ⟨n⟩ against time from the default initial temperature, at the optimum, and at the optimum of chapter 5 in its own model and in the model of this chapter. (b, c) ⟨n⟩ after 10 ms and in the stationary state against a common change of the powers of the control and the probe, and against the two-photon detuning between the light-shifted clock states, around the optimum.*

## Initial temperature

<!-- begin starts -->
| | 100/15 µK | 200/30 µK | 400/60 µK |
|---|---|---|---|
| initial ⟨n⟩ | 0.632 | 1.680 | 3.969 |
| Δ/2π (MHz) | 56.6 | 49.0 | 43.2 |
| δ_eff/2π (kHz) | +5.8 | −4.2 | −6.2 |
| Ω_c/2π (MHz) | 8.35 | 7.64 | 7.15 |
| probe ratio Ω_p/Ω_c | 0.0509 | 0.0707 | 0.0840 |
| narrow width γ₊/2π (kHz) | 30.87 | 34.50 | 38.92 |
| f_A, drive \|f_A\|/2 (MHz); R | −1021.9, 510.9; 0.5000 | −984.4, 492.2; 0.5000 | −956.2, 478.1; 0.5000 |
| ⟨n⟩ after 10 ms | 4.28 × 10⁻³ | 4.97 × 10⁻³ | 5.33 × 10⁻³ |
| stationary ⟨n⟩ | 3.89 × 10⁻³ | 4.22 × 10⁻³ | 4.69 × 10⁻³ |
| fraction lost in 10 ms | < 10⁻⁹ | 6.0 × 10⁻⁸ | 9.0 × 10⁻⁵ |
<!-- end starts -->

*Table 6.6. The optimum for each initial temperature, radial/axial.*

At the settings of the default optimum, the colder and the hotter initial temperatures reach ⟨n⟩ after 10 ms = <!--v:at_default_colder-->4.52 × 10⁻³<!--/v--> and <!--v:at_default_hotter-->6.46 × 10⁻³<!--/v-->; their own optima lower these by factors of <!--v:gain_colder-->1.06<!--/v--> and <!--v:gain_hotter-->1.21<!--/v-->, to <!--v:n10_colder-->4.28 × 10⁻³<!--/v--> and <!--v:n10_hotter-->5.33 × 10⁻³<!--/v-->. At its own optimum the narrow resonance is γ₊/2π = <!--v:width_colder-->30.87<!--/v--> kHz wide for the colder initial temperature and <!--v:width_hotter-->38.92<!--/v--> kHz for the hotter one, against <!--v:width-->34.50<!--/v--> kHz for the default one.

![Cooling from the three initial temperatures](../images/fig4_dynamics.png)

*Figure 6.4. (a) ⟨n⟩ against time from the three initial temperatures, each at its own optimum. (b) The populations P_n of the axial levels from the default initial temperature at its optimum, at <!--v:dynamics_times-->0, 0.3, 1, 3 and 10<!--/v--> ms.*

## Search from the clock field

The search that begins at the optimum of chapter 5, at the clock field <!--v:B_clock-->3.229<!--/v--> G, moves away from zero field, to B = <!--v:B_other-->+10.000<!--/v--> G<!--v:other_note-->, the bound of the searched range,<!--/v-->, where the two-photon resonance of the second Λ system lies <!--v:second_other-->14<!--/v--> MHz from that of the clock pair; the optimum is that of the search from the opposite field. The search from the clock field ends at ⟨n⟩ after 10 ms = <!--v:n10_other-->1.47 × 10⁻²<!--/v-->, a value that does not change with field noise up to tens of milligauss ([Magnetic field](FIELD.md)). With magnetic shielding, which keeps the noise at a few milligauss or below, the optimum near zero field is <!--v:other_factor-->3.0<!--/v--> times better. Averaged over a noise along the axis of <!--v:noisy_sigma-->30<!--/v--> mG rms, as in an unshielded laboratory, it reaches ⟨n⟩ after 10 ms = <!--v:noisy_n-->1.12 × 10⁻²<!--/v-->, <!--v:noisy_compare-->still below<!--/v--> that at high field.
