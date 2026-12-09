# 7. F′ = 1 interference: Fano profile and the two Λ systems

<!-- begin nav -->
[← 6. Second dark resonance](../../06_second_dark_state/README.md) · [7. F′ = 1 interference](../README.md) · [All chapters](../../README.md#the-refinements-chapter-by-chapter) · [Index](../../INDEX.md) · [8. Frozen three-dimensional cloud →](../../08_cloud/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [Fano profile](#fano-profile) · [The two paths of each Λ system](#the-two-paths-of-each-λ-system)
<!-- end contents -->

## Fano profile

<!-- begin fano_text -->
![Fano profile of the dark state at the optimum](../images/fig5_fano.png)

*__Fig. 7.5. The Fano profile of the dark state at the optimum, built from its resonances.__ The probe, at the offset ν from its frequency at the optimum, excites the atom through each dressed state with the amplitude A_j(ν) = r_j/(ν − λ_j) (Eq. 2 of [`core/spectrum.py`](../../core/spectrum.py)). The amplitudes add to A(ν), and the excitation rate is S(ν) = −2 Im A(ν). (a) Modulus of the amplitude of each resonance and of their sum over the whole spectrum, in units of S₀/2, with S₀ = Ω_p²/Γ the peak rate of the probe transition alone (dotted). The shaded band is the range of (c) to (e). (b) Their phases, those of the response −A_j, which turn by π across each resonance. (c, d) The same around the carrier and the motional sidebands, on a modulus scale that shows the cancellation at the carrier. (e) The spectrum S(ν)/S₀ there, on a logarithmic scale, with its values at the carrier (ν = 0), at the red sideband (ν = +(E₁ − E₀)/ħ, which cools) and at the blue sideband (ν = −(E₁ − E₀)/ħ, which heats). The arrow marks the full width at half maximum of the narrow peak. In (e) the spectrum of the second Λ system is drawn in units of its own S₀.*

The broad resonances (mostly |1′,0⟩ and |2′,0⟩) are the probe transition, shifted by the control. The narrow one (mostly |2,+1⟩) is the F = 2 sublevel of the Λ system, which the control mixes with the excited state. The probe drives all of them from the same state and back, so their amplitudes add before the rate is taken, as those of two resonances do in a Fano profile (a, b). Below the narrow resonance its amplitude and that of the broad ones have nearly opposite phases (d). Where their moduli are equal they cancel (c): the atom is dark, and the probe does not excite the carrier. Above the narrow resonance its phase has turned by π, the amplitudes add, and the narrow peak appears. The best cancellation lies at ν/2π = +36.4 kHz, where the moduli are in the ratio 1.000 and the phases 1.000 π apart, and 2|A|/S₀ falls to 1.0 × 10⁻⁴.

The narrow peak lies −0.1 kHz from the red sideband at +299.2 kHz and is γ/2π = 38.5 kHz wide (full width at half maximum), 6.7 × 10⁻³ Γ. The red sideband is excited 834 times as strongly as the blue one (e). The narrow peak of the second Λ system, through |2′,+1⟩ and |1′,+1⟩, lies +0.6 kHz from the red sideband and is 25.9 kHz wide. It excites the red sideband 481 times as strongly as the blue one.
<!-- end fano_text -->

## The two paths of each Λ system

<!-- begin interference_text -->
![The two Λ systems](../images/fig6_interference.png)

*__Fig. 7.6. The two Λ systems of the probe and the control at the optimum, in the representation of Fano.__ The colors are those of the level scheme: the clock system (vermilion) and the second system, translated by one unit of m (purple), each reaching its excited state through F′ = 2 and through F′ = 1. (a, b) The modulus of the amplitude of the path of each system through each excited sublevel, A_k(ν) = b_k[(ν − H)⁻¹b]_k with the Hamiltonian H and the probe couplings b of Eq. (1) of [`core/spectrum.py`](../../core/spectrum.py), and of their sum A(ν), in units of S₀/2 of the probe transition of the clock system, around the carrier and the motional sidebands, and (c, d) their phases. (e) The spectrum S(ν) = −2 Im A(ν) of each system, and the sum of the two weighted by the populations of the systems after 10 ms at the optimum. (f) The weighted rates at the blue sideband, the carrier and the red sideband.*

The probe and the control drive two Λ systems at once, the clock system |1,−1⟩–|2′,0⟩–|2,+1⟩ and the second system |1,0⟩–|2′,+1⟩–|2,+2⟩, the same three sublevels translated by one unit of m, and each reaches its excited state through two paths, through F′ = 2 and through F′ = 1. The two paths of one system start and end in the same ground sublevels: their amplitudes add before the rate is taken, and they interfere (a to d). The ratio of the probe to the control coupling is +0.0689 and −0.0689 on the two paths of the clock system, and +0.1462 and −0.0487 on those of the second: of opposite signs, so that the superposition of the two ground sublevels that is dark on one path is bright on the other. Each path alone, without the decay of the F = 2 sublevel, has an exact dark state, where 2|A|/S₀ falls to zero within the precision of the search, below 10⁻⁹. With both paths, the sum falls at best to 9.9 × 10⁻⁵ for the clock system, at ν/2π = +36.4 kHz, and to 8.8 × 10⁻⁵ for the second, at +118.4 kHz.

Above the minimum of its sum each narrow amplitude turns by π and the narrow peak appears, shifted from that minimum by the control: by 261 kHz in the clock system, and by 181 kHz in the second, whose control leg has the dipole factor 1/6 against 1/4. The offset of the two minima makes up the difference, so that both narrow peaks lie on the red sideband, at ν/2π = +299.1 and +299.8 kHz against +299.2 kHz (e). The probe leg of the second system has the dipole factor 1/4 against 1/12, so that its peak is 2.67 S₀ high against 0.89 S₀, and each of its atoms is excited on the red sideband 3.0 times as fast.

The two systems never interfere with each other: they start from different ground sublevels, which the light along the axis does not connect, so that an atom is in one system or the other, and their rates add, weighted by the populations of the systems after 10 ms, 0.83 and 0.15. An atom passes from one system to the other only through an excitation and a spontaneous emission. The second system gives 36 percent of the weighted rate on the red sideband, which cools, and 49 percent of that on the blue sideband, which heats. At the carrier, 118 kHz from the minimum of its spectrum, it scatters 1.6 × 10⁻³ S₀ against 4.9 × 10⁻⁵ S₀ for the clock system, and gives 86 percent of the weighted rate (f).
<!-- end interference_text -->

**Compared with chapter 6.** In chapter 6, where the path through |1′,0⟩ is eliminated, the amplitude of the clock system without the decay of |2,+1⟩ falls to <!--v:depth_closed_prev-->zero within the precision of the search, below 10⁻⁹<!--/v-->. With the coherent path it falls at best to <!--v:depth_closed-->9.9 × 10⁻⁵<!--/v-->. The two coupling ratios of the clock system, <!--v:r2-->0.0689<!--/v--> through F′ = 2 and <!--v:r1-->−0.0689<!--/v--> through F′ = 1, are equal in modulus and opposite in sign ([Appendix B](APPENDIX.md)), so that no superposition of |1,−1⟩ and |2,+1⟩ is dark on both paths. The residual stays small because the path through F′ = 1 lies <!--v:hfs-->816.66<!--/v--> MHz further from resonance.
