# 9. Radial motion: Fano profile

<!-- begin nav -->
[← 8. Frozen three-dimensional cloud](../../08_cloud/README.md) · [9. Radial motion](../README.md) · [All chapters](../../README.md#the-refinements-chapter-by-chapter) · [Index](../../INDEX.md) · [10. Quantum trajectories →](../../10_trajectories/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [Fano profile](#fano-profile)
<!-- end contents -->

## Fano profile

<!-- begin fano_text -->
![Fano profile of the dark state at the optimum](../images/fig5_fano.png)

*__Fig. 9.5. The Fano profile of the dark state at the optimum, built from its resonances.__ The probe, at the offset ν from its frequency at the optimum, excites the atom through each dressed state with the amplitude A_j(ν) = r_j/(ν − λ_j) (Eq. 2 of [`core/spectrum.py`](../../core/spectrum.py)). The amplitudes add to A(ν), and the excitation rate is S(ν) = −2 Im A(ν). (a) Modulus of the amplitude of each resonance and of their sum over the whole spectrum, in units of S₀/2, with S₀ = Ω_p²/Γ the peak rate of the probe transition alone (dotted). The shaded band is the range of (c) to (e). (b) Their phases, those of the response −A_j, which turn by π across each resonance. (c, d) The same around the carrier and the motional sidebands, on a modulus scale that shows the cancellation at the carrier. (e) The spectrum S(ν)/S₀ there, on a logarithmic scale, with its values at the carrier (ν = 0), at the red sideband (ν = +(E₁ − E₀)/ħ, which cools) and at the blue sideband (ν = −(E₁ − E₀)/ħ, which heats). The arrow marks the full width at half maximum of the narrow peak. In (e) the spectrum of the second Λ system is drawn in units of its own S₀.*

The broad resonances (mostly |1′,0⟩ and |2′,0⟩) are the probe transition, shifted by the control. The narrow one (mostly |2,+1⟩) is the F = 2 sublevel of the Λ system, which the control mixes with the excited state. The probe drives all of them from the same state and back, so their amplitudes add before the rate is taken, as those of two resonances do in a Fano profile (a, b). Below the narrow resonance its amplitude and that of the broad ones have nearly opposite phases (d). Where their moduli are equal they cancel (c): the atom is dark, and the probe does not excite the carrier. Above the narrow resonance its phase has turned by π, the amplitudes add, and the narrow peak appears. The best cancellation lies at ν/2π = +57.9 kHz, where the moduli are in the ratio 1.000 and the phases 1.000 π apart, and 2|A|/S₀ falls to 1.0 × 10⁻⁴.

The narrow peak lies +95.8 kHz from the red sideband at +299.2 kHz and is γ/2π = 57.6 kHz wide (full width at half maximum), 0.010 Γ. The red sideband is excited 33 times as strongly as the blue one (e). The narrow peak of the second Λ system, through |2′,+1⟩ and |1′,+1⟩, lies +67.3 kHz from the red sideband and is 38.8 kHz wide. It excites the red sideband 17 times as strongly as the blue one.
<!-- end fano_text -->

The Fano profile is that of an atom at rest on the fiber axis, while [Cooling along the orbits](ORBITS.md) gives the cooling of an atom at rest at every distance from the axis, and that of the moving atoms.
