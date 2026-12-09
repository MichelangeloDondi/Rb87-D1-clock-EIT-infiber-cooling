# 1. Three-level model: Fano profile

<!-- begin nav -->
[← 0. EIT cooling theory](../../00_theory/README.md) · [1. Three-level model](../README.md) · [All chapters](../../README.md#the-refinements-chapter-by-chapter) · [Index](../../INDEX.md) · [2. Lattice-site motion →](../../02_lattice_motion/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [Fano profile](#fano-profile)
<!-- end contents -->

## Fano profile

<!-- begin fano_text -->
![Fano profile of the dark state at the optimum](../images/fig6_fano.png)

*__Fig. 1.6. The Fano profile of the dark state at the optimum, built from its resonances.__ The probe, at the offset ν from its frequency at the optimum, excites the atom through each dressed state with the amplitude A_j(ν) = r_j/(ν − λ_j) (Eq. 2 of [`core/spectrum.py`](../../core/spectrum.py)). The amplitudes add to A(ν), and the excitation rate is S(ν) = −2 Im A(ν). (a) Modulus of the amplitude of each resonance and of their sum over the whole spectrum, in units of S₀/2, with S₀ = Ω_p²/Γ the peak rate of the probe transition alone (dotted). The shaded band is the range of (c) to (e). (b) Their phases, those of the response −A_j, which turn by π across each resonance. (c, d) The same around the carrier and the motional sidebands, on a modulus scale that shows the cancellation at the carrier. (e) The spectrum S(ν)/S₀ there, on a logarithmic scale, with its values at the carrier (ν = 0), at the red sideband (ν = +(E₁ − E₀)/ħ, which cools) and at the blue sideband (ν = −(E₁ − E₀)/ħ, which heats). The arrow marks the full width at half maximum of the narrow peak.*

The broad resonance (mostly |2′,0⟩) is the probe transition, shifted by the control. The narrow one (mostly |2,+1⟩) is the F = 2 sublevel of the Λ system, which the control mixes with the excited state. The probe drives all of them from the same state and back, so their amplitudes add before the rate is taken, as those of two resonances do in a Fano profile (a, b). Below the narrow resonance its amplitude and that of the broad one have nearly opposite phases (d). Where their moduli are equal they cancel (c): the atom is dark, and the probe does not excite the carrier. Above the narrow resonance its phase has turned by π, the amplitudes add, and the narrow peak appears. The best cancellation lies at ν/2π = −30.8 kHz, where the moduli are in the ratio 1.000 and the phases 1.000 π apart, and 2|A|/S₀ falls to zero within the precision of the search, below 10⁻⁹.

The narrow peak lies +0.0 kHz from the red sideband at +301.2 kHz and is γ/2π = 7.8 kHz wide (full width at half maximum), 1.4 × 10⁻³ Γ. The red sideband is excited 3.6 × 10⁴ times as strongly as the blue one (e).
<!-- end fano_text -->
