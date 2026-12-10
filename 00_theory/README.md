# 0. EIT cooling theory

<!-- begin nav -->
[All chapters](../README.md#the-refinements-chapter-by-chapter) · [Index](../INDEX.md) · [1. Three-level model →](../01_three_level/README.md)
<!-- end nav -->

<!-- begin bar -->
**Details:** [Motivation and the two-level atom](details/MODEL.md) · [The Λ system, its dark and dressed states](details/DRESSED_STATES.md) · [The motion and its sidebands](details/MOTION.md) · [Cooling rates, limit and dynamics](details/RATES.md) · [The D1 line of ⁸⁷Rb](details/SUBLEVELS.md) · [The magnetic field and its two optima](details/TWO_FIELD_OPTIMA.md) · [Four paths in two Λ systems](details/TWO_PATHS.md) · [Appendix](details/APPENDIX.md) · [Validation](details/VALIDATION.md)
<!-- end bar -->

This chapter derives cooling by electromagnetically induced transparency (EIT) of the axial motion of ⁸⁷Rb on the D1 line, in six steps, for a reader who knows the two-level atom and has not met EIT. Each closed form is written once, in [`core/dressed.py`](../core/dressed.py), derived in the [appendix](details/APPENDIX.md) and checked against an exact computation ([validation](details/VALIDATION.md)).

1. **[The two-level atom](details/MODEL.md).** Far from resonance, light shifts the ground state by Ω²/4D and broadens it only by ΓΩ²/4D².
2. **[The Λ system](details/DRESSED_STATES.md).** The two excitation paths of the dark state cancel. The control dresses the other ground state into a narrow resonance δ₊ ≃ Ω²/4Δ above the dark state, of width γ₊ ≃ Γδ₊/Δ: the probe sees a Fano profile, zero at two-photon resonance and peaked at δ₊.
3. **[The motion](details/MOTION.md) and [the cooling](details/RATES.md).** Counter-propagating beams couple the dark state to the motion. The cooling and heating rates are the spectrum at the motional sidebands, A∓ = (2η)²S(±ω_z), and with δ₊ = ω_z the stationary ⟨n⟩ is (Γ/4Δ)².
4. **[The D1 line](details/SUBLEVELS.md).** The clock pair |1,−1⟩, |2,+1⟩ moves alike in a field, two thirds of the decays of |2′,0⟩ leave it, and the lattice light shifts the line by <!--v:U_D1-->31.29<!--/v--> MHz.
5. **[The magnetic field](details/TWO_FIELD_OPTIMA.md).** The tones drive a second Λ system, whose two-photon resonance moves by <!--v:dz_slope-->1.40<!--/v--> kHz/mG. Near <!--v:B7-->+59 mG<!--/v--> both narrow resonances lie on the red sideband. At <!--v:high_B-->+30.0 G<!--/v-->, μ_B B ≈ ħΔ, the tones empty the sublevels into which the atoms leak, with <!--v:high_factor-->1.58<!--/v--> times the ⟨n⟩ and a robust field. The choice is one of engineering.
6. **[Four paths](details/TWO_PATHS.md).** Each Λ system reaches its excited state through F′ = 2 and F′ = 1 with opposite coupling ratios, which leaves no exact dark state. Closed forms explain the Fano figures of chapters 6 and 7.

<!-- begin illustration -->
| quantity | value |
|---|---|
| natural linewidth Γ/2π | 5.75 MHz |
| axial trap frequency ω_z/2π | 301.24 kHz |
| Lamb–Dicke parameter η, and 2η for the counter-propagating fields | 0.110, 0.220 |
| detuning Δ/2π | 250 MHz |
| probe ratio Ω_p/Ω_c | 0.015 |
| control and probe at the cooling condition, Ω_c/2π and Ω_p/2π | 17.36 MHz, 0.260 MHz |
| narrow dressed state: δ₊/2π, γ₊/2π | 301.24 kHz, 6.91 kHz |
| cooling and heating rates A₋, A₊ | 3.58 × 10³ s⁻¹, 1.18 × 10⁻¹ s⁻¹ |
| stationary ⟨n⟩ = (Γ/4Δ)² | 3.3 × 10⁻⁵ |
<!-- end illustration -->

*Table 0.1. The closed forms at Δ/2π = <!--v:Delta-->250<!--/v--> MHz and Ω_p/Ω_c = <!--v:ratio-->0.015<!--/v-->, at the cooling condition, for an atom in the dark state |D⟩, Eq. (0.6), here |g₁⟩ = |F = 1, m_F = −1⟩ but for a population (Ω_p/Ω)² in |g₂⟩.*

![The driven two-level atom](images/fig1_two_level.png)

*__Fig. 0.1. The driven two-level atom.__ Its dressed states (a), and its light shift and scattering rate against the detuning (b).*

![The two excitation paths](images/fig2_interference.png)

*__Fig. 0.2. The two excitation paths and their interference.__ They cancel in the dark state (a), which counter-propagating fields make depend on the position (b).*

![Dressed states](images/fig3_dressed_states.png)

*__Fig. 0.3. Energies and widths of the dressed states.__ From the light shift to the Autler–Townes doublet (a), and at the detuning of Table 0.1 (b).*

![Autler–Townes doublet and narrow resonance](images/fig4_autler_townes.png)

*__Fig. 0.4. From the Autler–Townes doublet to the narrow resonance.__ The probe spectrum on resonance (a) and far from it (b).*

![Fano profile](images/fig5_fano.png)

*__Fig. 0.5. The Fano profile, built from its two resonances.__ Moduli (a) and phases (b) of the two amplitudes, and the spectrum with its sidebands (c).*

![Motional coupling](images/fig6_motion.png)

*__Fig. 0.6. The coupling of the dark state to the motion.__ The sidebands of the dark state (a), and the cooling with counter- and co-propagating fields (b).*

![Cooling and heating rates](images/fig7_rates.png)

*__Fig. 0.7. Cooling and heating rates.__ The rates (a) and the stationary ⟨n⟩ (b) against the light shift, and the trade-off against the detuning (c).*

![Cooling dynamics](images/fig8_dynamics.png)

*__Fig. 0.8. Cooling dynamics from the three initial temperatures.__ ⟨n⟩ against time (a), and the thermal populations P_n while they cool (b).*

![Sublevels in a field](images/fig9_zeeman.png)

*__Fig. 0.9. The sublevels of the D1 line in a magnetic field.__ The Zeeman shifts (a, b), the clock field (c), and the field sensitivity of the two pairs (d).*

![Magnetic field](images/fig10_field.png)

*__Fig. 0.10. The magnetic field and its two optima.__ Its two frequency scales (a), the narrow resonances near zero field (b), and the leak transitions at high field (c).*

![Four paths](images/fig11_paths_scheme.png)

*__Fig. 0.11. The four paths of the probe and the control.__ The couplings of the clock (a) and the second (b) Λ system, with their signs.*

![Two paths per system](images/fig12_paths.png)

*__Fig. 0.12. The two paths of each Λ system.__ Moduli (a, b) and phases (c, d) of the paths and their sum, and the spectra (e).*

[Chapter 1](../01_three_level/README.md) solves the master equation without expanding the recoil in η and optimizes the settings for ⟨n⟩ after 10 ms.
