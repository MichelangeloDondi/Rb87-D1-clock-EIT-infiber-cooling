# 8. Frozen three-dimensional cloud: Fano profile

<!-- begin nav -->
[← 7. F′ = 1 interference](../../07_f1_interference/README.md) · [8. Frozen three-dimensional cloud](../README.md) · [All chapters](../../README.md#the-refinements-chapter-by-chapter) · [Index](../../INDEX.md) · [9. Radial motion →](../../09_radial_motion/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [Fano profile](#fano-profile)
<!-- end contents -->

## Fano profile

<!-- begin fano_text -->
![Fano profile of the dark state at the optimum](../images/fig5_fano.png)

*__Fig. 8.5. The Fano profile of the dark state at the optimum, built from its resonances.__ The probe, at the offset ν from its frequency at the optimum, excites the atom through each dressed state with the amplitude A_j(ν) = r_j/(ν − λ_j) (Eq. 2 of [`core/spectrum.py`](../../core/spectrum.py)). The amplitudes add to A(ν), and the excitation rate is S(ν) = −2 Im A(ν). (a) Modulus of the amplitude of each resonance and of their sum over the whole spectrum, in units of S₀/2, with S₀ = Ω_p²/Γ the peak rate of the probe transition alone (dotted). The shaded band is the range of (c) to (e). (b) Their phases, those of the response −A_j, which turn by π across each resonance. (c, d) The same around the carrier and the motional sidebands, on a modulus scale that shows the cancellation at the carrier. (e) The spectrum S(ν)/S₀ there, on a logarithmic scale, with its values at the carrier (ν = 0), at the red sideband (ν = +(E₁ − E₀)/ħ, which cools) and at the blue sideband (ν = −(E₁ − E₀)/ħ, which heats). The arrow marks the full width at half maximum of the narrow peak. In (e) the spectrum of the second Λ system is drawn in units of its own S₀.*

The broad resonances (mostly |1′,0⟩ and |2′,0⟩) are the probe transition, shifted by the control. The narrow one (mostly |2,+1⟩) is the F = 2 sublevel of the Λ system, which the control mixes with the excited state. The probe drives all of them from the same state and back, so their amplitudes add before the rate is taken, as those of two resonances do in a Fano profile (a, b). Below the narrow resonance its amplitude and that of the broad ones have nearly opposite phases (d). Where their moduli are equal they cancel (c): the atom is dark, and the probe does not excite the carrier. Above the narrow resonance its phase has turned by π, the amplitudes add, and the narrow peak appears. The best cancellation lies at ν/2π = +56.7 kHz, where the moduli are in the ratio 1.000 and the phases 1.000 π apart, and 2|A|/S₀ falls to 1.0 × 10⁻⁴.

The narrow peak lies +225.0 kHz from the red sideband at +299.2 kHz and is γ/2π = 89.9 kHz wide (full width at half maximum), 0.016 Γ. The red sideband is excited 10 times as strongly as the blue one (e). The narrow peak of the second Λ system, through |2′,+1⟩ and |1′,+1⟩, lies +164.9 kHz from the red sideband and is 60.8 kHz wide. It excites the red sideband 3 times as strongly as the blue one.
<!-- end fano_text -->

The Fano profile is that of an atom on the fiber axis. Away from the axis the weaker cooling light moves the narrow resonance with respect to the local red sideband, and the optimum of the cloud sets it for the atoms there ([Cooling across the core](SITES.md)).
