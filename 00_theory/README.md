# 0. EIT cooling theory

<!-- begin nav -->
[All chapters](../README.md#the-refinements-chapter-by-chapter) · [Index](../INDEX.md) · [1. Three-level model →](../01_three_level/README.md)
<!-- end nav -->

<!-- begin bar -->
**Details:** [Model](details/MODEL.md) · [Dark and dressed states](details/DRESSED_STATES.md) · [Motional coupling](details/MOTION.md) · [Cooling rates, limit and dynamics](details/RATES.md) · [Validation](details/VALIDATION.md)
<!-- end bar -->

This chapter derives cooling by electromagnetically induced transparency (EIT) for a Λ system, two ground states and one excited state, in a harmonic trap ([model](details/MODEL.md)). The derivation rests on the dressed states: the dark state, which does not absorb light, and the narrow and broad dressed states, which shape the excitation spectrum. Each closed form is implemented once, in [`core/dressed.py`](../core/dressed.py), and checked against an exact numerical computation ([validation](details/VALIDATION.md)). The theory establishes the following results.

- The narrow dressed state lies δ₊ ≃ Ω²/4Δ above the dark state and is narrower than Γ by the ratio δ₊/Δ, Eqs. (0.7) and (0.8) ([derivation](details/DRESSED_STATES.md#03-dark-and-dressed-states)).
- The excitation spectrum of a weak probe vanishes at two-photon resonance, where the amplitudes of the two dressed states cancel, Eq. (0.11), and peaks on the narrow state, a Fano profile ([derivation](details/DRESSED_STATES.md#04-excitation-spectrum)).
- Only counter-propagating fields cool, since the dark state couples to the motion through the momentum ħ(k_p − k_c) of the two-photon transition, with the effective Lamb–Dicke parameter 2η, Eq. (0.13) ([derivation](details/MOTION.md#05-motional-coupling-and-why-the-fields-counter-propagate)).
- The cooling and heating rates are the excitation spectrum sampled at the red and blue sidebands, A∓ = (2η)²S(±ω_z), Eq. (0.16) ([derivation](details/RATES.md#06-cooling-and-heating-rates)).
- With the narrow state on the red sideband, Ω² = 4ω_z(Δ + ω_z), Eq. (0.19), the stationary ⟨n⟩ is (Γ/4Δ)², Eq. (0.20), and the width of the narrow state bounds the cooling rate, Eq. (0.22), so that a finite cooling time has a finite optimal detuning ([derivation](details/RATES.md#07-cooling-condition-and-cooling-limit)).
- A thermal distribution stays thermal while it cools ([derivation](details/RATES.md#09-cooling-dynamics)), within approximations that the later chapters remove one by one ([validity](details/RATES.md#010-validity-and-outlook)).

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

*Table 0.1. The closed forms of this chapter at Δ/2π = <!--v:Delta-->250<!--/v--> MHz and Ω_p/Ω_c = <!--v:ratio-->0.015<!--/v-->, at the cooling condition, for an atom in the dark state |D⟩, Eq. (0.3), which at this probe ratio is |g₁⟩ = |F = 1, m_F = −1⟩ but for a population r²/(1 + r²) in |g₂⟩.*

![Excitation spectrum of the probe](images/fig1_excitation_spectrum.png)

*__Fig. 0.1. Excitation spectrum of the probe.__ The excitation rate of an atom in |g₁⟩ by a weak probe against the two-photon detuning δ, in units of S₀ = Ω_p²/Γ, at the settings of Table 0.1: the broad and the narrow resonance (a), and the motional sidebands (b). The spectrum vanishes on the carrier, and the narrow resonance lies on the red sideband.*

![Light shift and widths of the dressed states](images/fig2_dressed_states.png)

*__Fig. 0.2. Light shift and widths of the dressed states.__ The light shift δ₊ of the narrow state (a) and the widths of the two dressed states (b) against the Rabi frequency, at Δ/2π = <!--v:Delta-->250<!--/v--> MHz. The narrow state is narrower than Γ by the ratio δ₊/Δ.*

![Cooling and heating rates](images/fig3_rates.png)

*__Fig. 0.3. Cooling and heating rates.__ The two rates (a) and the stationary ⟨n⟩ (b) against Ω²/[4ω_z(Δ + ω_z)], and the stationary ⟨n⟩ and the ratio γ₊/ω_z at the cooling condition against the detuning (c). A larger detuning lowers the stationary ⟨n⟩ as Δ⁻² but narrows the resonance as Δ⁻¹.*

![Cooling dynamics from the three initial temperatures](images/fig4_dynamics.png)

*__Fig. 0.4. Cooling dynamics from the three initial temperatures.__ ⟨n⟩ against time from the three initial temperatures (a), and the populations P_n of the axial levels from the default one (b), from the rate equation at the settings of Table 0.1. The distribution stays thermal while it cools.*

[Chapter 1](../01_three_level/README.md) solves the master equation of this model without expanding the recoil in η and optimizes the settings for ⟨n⟩ after 10 ms.
