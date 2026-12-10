# 6. Second dark resonance: optimum, tolerances and initial temperatures

<!-- begin nav -->
[← 5. Zeeman and Stark shifts](../../05_stark_zeeman/README.md) · [6. Second dark resonance](../README.md) · [All chapters](../../README.md#the-refinements-chapter-by-chapter) · [Index](../../INDEX.md) · [7. F′ = 1 interference →](../../07_f1_interference/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [Optimum](#optimum) · [Map](#map) · [Comparison with chapter 5, and tolerances](#comparison-with-chapter-5-and-tolerances) · [Initial temperature](#initial-temperature) · [The optimum at high field](#the-optimum-at-high-field)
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
| probe ratio Ω_p/Ω_c | 0.0707 |
| Ω²/[4ω_z(Δ + ω_z)] with Ω² = Ω_c² + Ω_p², which is 1 where the light shift δ₊ of the narrow dressed state of the three-level atom equals ω_z | 0.987 |
| magnetic field along the fiber axis B | +52 mG |
| AOM, passed twice by the backward beam: shift f_A, drive frequency \|f_A\|/2, diffraction order | −984 MHz, 492 MHz, −1 |
| back-reflection R, a setting of at most 0.5 | 0.50, at this bound |
| EOM: f_EOM, index β | 7819 MHz, 0.341 |
| forward power at the atoms | 0.129 µW |
| repumpers: detunings from \|1,+1⟩ → \|1′,0⟩ and \|2,−1⟩ → \|1′,0⟩ | +1850 MHz, −119 MHz |
| ⟨n⟩ after 10 ms | 5.0 × 10⁻³ |
| population outside the axial ground level after 10 ms, 1 − P₀ | 4.5 × 10⁻³ |
| stationary ⟨n⟩ | 4.2 × 10⁻³ |
<!-- end optimum -->

*Table 6.4. The optimum for the initial temperature of 200/30 µK, with both dark resonances and the field as a setting, and the settings of the apparatus that realize it.*

The optimum lies at B = <!--v:B-->+52 mG<!--/v-->, close to zero field. The backward beam is shifted by f_A = <!--v:aom-->−984<!--/v--> MHz and carries R = <!--v:R-->0.5<!--/v--> of the forward power. The electro-optic modulator (EOM) runs at f_EOM = <!--v:eom-->7819<!--/v--> MHz with the index β = <!--v:beta-->0.341<!--/v-->.

## Map

![Optimization maps](../images/fig2_map.png)

*__Fig. 6.2. Optimization maps.__ ⟨n⟩ after 10 ms (a) and in the stationary state (b) on a grid of <!--v:map_grid-->7 × 7<!--/v--> detunings and probe ratios around the optimum (star). The offset ε of the narrow resonance from the red sideband, δ_eff, f_A, R and B are held, so that the powers follow the detuning. White lines are contours.*

The optimum lies at Δ/2π = <!--v:Delta-->49.0<!--/v--> MHz and Ω_p/Ω_c = <!--v:ratio-->0.0707<!--/v-->, against Δ/2π = <!--v:Delta_prev-->23.7<!--/v--> MHz and Ω_p/Ω_c = <!--v:ratio_prev-->0.0948<!--/v--> in chapter 5.

## Comparison with chapter 5, and tolerances

The optimum of chapter 5 gives ⟨n⟩ after 10 ms = <!--v:n10_previous_config-->2.7 × 10⁻²<!--/v--> in this model (Fig. 6.3a), and re-optimizing gains a factor of <!--v:gain-->5.5<!--/v-->, to <!--v:n10-->5.0 × 10⁻³<!--/v-->, <!--v:factor-->0.20<!--/v--> times the value of chapter 5. The second dark resonance turns from a loss channel into a second cooling channel: at an axial field of about 50 mG both Λ systems have their narrow resonance on the red sideband. The price is the sensitivity to the magnetic field ([Magnetic field](FIELD.md)): along the axis the second resonance moves at 1.4 MHz/G, and at such a small field a transverse component of a few tens of milligauss tilts the quantization axis enough to open π transitions.

A common change of the powers of the control and the probe by <!--v:power_step-->1.6<!--/v--> percent raises ⟨n⟩ after 10 ms by <!--v:power_tol-->1.9<!--/v--> percent, against <!--v:power_tol_prev-->0.5<!--/v--> percent in chapter 5 (Fig. 6.3b). Over ±<!--v:delta_span-->12<!--/v--> kHz around the optimum in δ_eff, ⟨n⟩ after 10 ms rises by at most <!--v:delta_flat-->2<!--/v--> percent (Fig. 6.3c). Along this scan the other coordinates of the search, ε among them, are held, so that the optical powers change with δ_eff. It is not a scan at fixed laboratory powers ([Known limitations](../../docs/LIMITATIONS.md)).

![Cooling at the optimum and its tolerances](../images/fig3_optimum.png)

*__Fig. 6.3. Cooling at the optimum and its tolerances.__ (a) ⟨n⟩ against time from 200/30 µK, at the optimum, and at the optimum of chapter 5 in its own model and in the model of this chapter. (b, c) ⟨n⟩ after 10 ms and in the stationary state against a common change of the powers of the control and the probe, and against the two-photon detuning between the light-shifted clock states, around the optimum.*

## Initial temperature

<!-- begin starts_text -->
![The optimum against the initial temperature](../images/fig10_starts.png)

*__Fig. 6.10. The optimum against the initial temperature.__ The optimum of each initial temperature, radial/axial, found by its own search. (a) The initial ⟨n⟩. (b) ⟨n⟩ after 10 ms and in the stationary state, and after 10 ms at the settings of the optimum for 200/30 µK (squares). (c) The fraction of atoms lost in 10 ms, with an upper bound where it lies below the resolution of the master equation. (d to i) The detuning Δ/2π of the control, its Rabi frequency Ω_c/2π, the probe ratio Ω_p/Ω_c, the width γ₊/2π of the narrow dressed state, the two-photon detuning δ_eff/2π between the light-shifted clock states and the frequency shift f_A of the backward beam. The back-reflection R is 0.50, at its bound, at every initial temperature.*
<!-- end starts_text -->

At the settings of the optimum for 200/30 µK, the initial temperatures of 100/15 and 400/60 µK reach ⟨n⟩ after 10 ms = <!--v:at_default_colder-->4.52 × 10⁻³<!--/v--> and <!--v:at_default_hotter-->6.46 × 10⁻³<!--/v-->. Their own optima lower these (Fig. 6.10b) by factors of <!--v:gain_colder-->1.06<!--/v--> and <!--v:gain_hotter-->1.21<!--/v-->, to <!--v:n10_colder-->4.3 × 10⁻³<!--/v--> and <!--v:n10_hotter-->5.3 × 10⁻³<!--/v-->. At its own optimum the narrow resonance is γ₊/2π = <!--v:width_colder-->30.87<!--/v--> kHz wide for 100/15 µK and <!--v:width_hotter-->38.92<!--/v--> kHz for 400/60 µK, against <!--v:width-->34.50<!--/v--> kHz for 200/30 µK (Fig. 6.10g).

![Cooling from each initial temperature](../images/fig4_dynamics.png)

*__Fig. 6.4. Cooling from 100/15, 200/30 and 400/60 µK.__ (a) ⟨n⟩ against time from each initial temperature, at its own optimum. (b) The populations P_n of the axial levels from 200/30 µK at its optimum, at <!--v:dynamics_times-->0, 0.3, 1, 3 and 10<!--/v--> ms.*

## The optimum at high field

The search that begins at the optimum of chapter 5, at the clock field <!--v:B_clock-->3.229<!--/v--> G, moves away from zero field and converges at B = <!--v:B_other-->+30.0 G<!--/v-->, inside the searched range of ±<!--v:B_range-->50<!--/v--> G, with ⟨n⟩ after 10 ms = <!--v:n10_other-->7.8 × 10⁻³<!--/v-->, <!--v:other_factor-->1.57<!--/v--> times that of the optimum near zero field. It is a second configuration of the field, which cools by another mechanism (Fig. 6.8).

![The optimum at high field](../images/fig8_highfield.png)

*__Fig. 6.8. The optimum at high field.__ The level scheme at B = <!--v:B_other-->+30.0 G<!--/v-->, drawn as [Fig. 6.1](MODEL.md). Red marks the excited sublevels that the probe and the control reach from the sublevels into which the atoms leak from the clock pair: the Zeeman shifts bring these transitions within <!--v:leak_low-->13<!--/v--> to <!--v:leak_high-->29<!--/v--> MHz of the tones, against <!--v:Delta_other-->42.7<!--/v--> MHz for the transitions of the clock pair (b to e).*

Near zero field the Zeeman shifts are tens of kilohertz, every transition of the probe and the control lies at nearly the same detuning Δ, and the second Λ system, near two-photon resonance, cools the atoms that decay into \|1,0⟩ where they are ([Second dark resonance](FANO.md)). At 30 G the Zeeman shifts, about 21 MHz per unit of m in the ground state and 7 MHz in F′ = 2 (Fig. 6.8b to e), separate these transitions by tens of megahertz. The probe then lies <!--v:leak_p1-->−13.1<!--/v--> MHz from \|1,+1⟩ → \|2′,+2⟩ and <!--v:leak_p0-->+14.6<!--/v--> MHz from \|1,0⟩ → \|2′,+1⟩, and the control <!--v:leak_c1-->+14.8<!--/v--> MHz from \|2,−1⟩ → \|2′,−2⟩ and <!--v:leak_c0-->+28.8<!--/v--> MHz from \|2,0⟩ → \|2′,−1⟩, while both stay <!--v:Delta_other-->42.7<!--/v--> MHz from the transitions of the clock pair. Closer to resonance, the tones scatter from the sublevels outside the clock pair several times faster than near zero field and return the atoms that leak within a few to tens of microseconds, while the dark state keeps the detuning that sets its narrow resonance. The second Λ system, <!--v:second_other-->42<!--/v--> MHz from two-photon resonance, no longer cools. Chapter 0 explains why this gives a second optimum of the field, and why it lies near μ_B B = ħΔ ([Sect. 0.23](../../00_theory/details/TWO_FIELD_OPTIMA.md#023-the-optimum-at-high-field)).

The two configurations ask different things of the field. Near zero field the second Λ system moves against the clock pair by 1.4 kHz per milligauss, so that the field must be held to a few milligauss in every direction ([Magnetic field](FIELD.md)): with the tones held at their frequencies, a noise along the axis of <!--v:noisy_sigma-->30<!--/v--> mG rms, as in an unshielded laboratory, raises ⟨n⟩ after 10 ms at the optimum near zero field to <!--v:noisy_n-->1.1 × 10⁻²<!--/v-->, <!--v:noisy_compare-->above<!--/v--> that at high field, and the optimum near zero field cools better only below about <!--v:cross_axial-->17<!--/v--> mG rms. At 30 G the same noise is a relative change of 10⁻³, which moves every transition by tens of kilohertz against detunings of tens of megahertz. Which configuration to use is therefore a question of engineering: a field near zero held to milligauss, by a magnetic shield or by active compensation, or a field of 30 G along the fiber ([Design choices](../../DESIGN.md#two-field-configurations)).
