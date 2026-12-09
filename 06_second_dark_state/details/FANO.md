# 6. Second dark resonance: Fano profile and the two Λ systems

<!-- begin nav -->
[← 5. Zeeman and Stark shifts](../../05_stark_zeeman/README.md) · [6. Second dark resonance](../README.md) · [All chapters](../../README.md#the-refinements-chapter-by-chapter) · [Index](../../INDEX.md) · [7. F′ = 1 interference →](../../07_f1_interference/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [Fano profile](#fano-profile) · [The two Λ systems](#the-two-λ-systems)
<!-- end contents -->

## Fano profile

<!-- begin fano_text -->
![Fano profile of the dark state at the optimum](../images/fig5_fano.png)

*__Fig. 6.5. The Fano profile of the dark state at the optimum, built from its resonances.__ The probe, at the offset ν from its frequency at the optimum, excites the atom through each dressed state with the amplitude A_j(ν) = r_j/(ν − λ_j) (Eq. 2 of [`core/spectrum.py`](../../core/spectrum.py)). The amplitudes add to A(ν), and the excitation rate is S(ν) = −2 Im A(ν). (a) Modulus of the amplitude of each resonance and of their sum over the whole spectrum, in units of S₀/2, with S₀ = Ω_p²/Γ the peak rate of the probe transition alone (dotted). The shaded band is the range of (c) to (e). (b) Their phases, those of the response −A_j, which turn by π across each resonance. (c, d) The same around the carrier and the motional sidebands, on a modulus scale that shows the cancellation at the carrier. (e) The spectrum S(ν)/S₀ there, on a logarithmic scale, with its values at the carrier (ν = 0), at the red sideband (ν = +(E₁ − E₀)/ħ, which cools) and at the blue sideband (ν = −(E₁ − E₀)/ħ, which heats). The arrow marks the full width at half maximum of the narrow peak. In (e) the solid purple line with square markers is the spectrum of the second Λ system, in units of its own S₀.*

The broad resonance (mostly |2′,0⟩) is the probe transition, shifted by the control. The narrow one (mostly |2,+1⟩) is the F = 2 sublevel of the Λ system, which the control mixes with the excited state. The probe drives all of them from the same state and back, so their amplitudes add before the rate is taken, as those of two resonances do in a Fano profile (a, b). Below the narrow resonance its amplitude and that of the broad one have nearly opposite phases (d). Where their moduli are equal they cancel (c): the atom is dark, and the probe does not excite the carrier. Above the narrow resonance its phase has turned by π, the amplitudes add, and the narrow peak appears. The best cancellation lies at ν/2π = +4.2 kHz, where the moduli are in the ratio 1.000 and the phases 1.000 π apart, and 2|A|/S₀ falls to 1.4 × 10⁻⁵.

The narrow peak lies +0.9 kHz from the red sideband at +299.2 kHz and is γ/2π = 34.3 kHz wide (full width at half maximum), 6.0 × 10⁻³ Γ. The red sideband is excited 1.1 × 10³ times as strongly as the blue one (e). The narrow peak of the second Λ system, through |2′,+1⟩, lies −2.4 kHz from the red sideband and is 23.1 kHz wide. It excites the red sideband 612 times as strongly as the blue one.
<!-- end fano_text -->

## The two Λ systems

<!-- begin interference_text -->
![The two Λ systems](../images/fig6_interference.png)

*__Fig. 6.6. The two Λ systems of the probe and the control at the optimum, in the representation of Fano.__ The colors are those of the level scheme: the clock system (vermilion) and the second system, translated by one unit of m (purple). (a, b) The modulus of the amplitude of the broad and the narrow resonance of each system (Eq. 2 of [`core/spectrum.py`](../../core/spectrum.py)) and of their sum A(ν), in units of S₀/2 of the probe transition of the clock system, around the carrier and the motional sidebands, and (c, d) their phases. (e) The spectrum S(ν) = −2 Im A(ν) of each system, and the sum of the two weighted by the populations of the systems after 10 ms at the optimum. (f) The weighted rates at the blue sideband, the carrier and the red sideband.*

The probe and the control drive two Λ systems at once, the clock system |1,−1⟩–|2′,0⟩–|2,+1⟩ and the second system |1,0⟩–|2′,+1⟩–|2,+2⟩, the same three sublevels translated by one unit of m. Each has a Fano profile of its own: below its narrow resonance the broad and the narrow amplitude have nearly opposite phases, and they cancel where their moduli are equal, at the two-photon resonance of the system, ν/2π = +4.2 kHz for the clock system and +99.3 kHz for the second (a to d). The two resonances lie 95 kHz apart: 73 kHz from the Zeeman shifts at the field of the optimum, B = +52 mG, and 22 kHz from the light shifts of the two pairs of ground sublevels by the other tones.

Above the minimum of its sum each narrow amplitude turns by π and the narrow peak appears, shifted from that minimum by the control: by 295 kHz in the clock system, and by 197 kHz in the second, whose control leg has the dipole factor 1/6 against 1/4. The offset of the two minima makes up the difference, so that both narrow peaks lie on the red sideband, at ν/2π = +300.1 and +296.8 kHz against +299.2 kHz (e). The probe leg of the second system has the dipole factor 1/4 against 1/12, so that its peak is 2.97 S₀ high against 1.00 S₀, and each of its atoms is excited on the red sideband 2.9 times as fast.

The two systems never interfere with each other: they start from different ground sublevels, which the light along the axis does not connect, so that an atom is in one system or the other, and their rates add, weighted by the populations of the systems after 10 ms, 0.82 and 0.17. An atom passes from one system to the other only through an excitation and a spontaneous emission. The second system gives 37 percent of the weighted rate on the red sideband, which cools, and 52 percent of that on the blue sideband, which heats. At the carrier, 99 kHz from the minimum of its spectrum, it scatters 1.2 × 10⁻³ S₀ against 1.4 × 10⁻⁵ S₀ for the clock system, and gives 94 percent of the weighted rate (f).
<!-- end interference_text -->
