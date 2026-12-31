# Theory

<!-- begin nav -->
[All chapters](../chapters/README.md) · [Index](../docs/INDEX.md) · [Motivation and the two-level atom →](two_level_atom.md)
<!-- end nav -->

The theory derives cooling by electromagnetically induced transparency (EIT) of the axial motion of ⁸⁷Rb on the D1 line. It has eight steps for readers who know the two-level atom and are new to EIT. Each closed form is written once in [`core/dressed.py`](../core/dressed.py), derived in the [appendix](APPENDIX.md) and checked against an exact computation ([validation](VALIDATION.md)).

1. **[The two-level atom](two_level_atom.md).** Far from resonance, light shifts the ground state by Ω²/4D and broadens it only by ΓΩ²/4D².
2. **[The Λ system](dark_states.md).** The two excitation paths of the dark state cancel. The control dresses the other ground state into a narrow resonance δ₊ ≃ Ω²/4Δ above the dark state, of width γ₊ ≃ Γδ₊/Δ. The excitation by the probe has a Fano profile, zero at two-photon resonance and peaked at δ₊.
3. **[The motion](motion.md) and [the cooling](cooling_rates.md).** Counter-propagating beams couple the dark state to the motion. The cooling and heating rates are the spectrum at the motional sidebands, A∓ = (2η)²S(±ω_z). With δ₊ = ω_z the stationary ⟨n⟩ is (Γ/4Δ)².
4. **[The D1 line](d1_line.md).** The clock pair |1,−1⟩ and |2,+1⟩ moves alike in a field. Two thirds of the decays of |2′,0⟩ leave it. The lattice light shifts the line by <!--v:U_D1-->31.29<!--/v--> MHz.
5. **[The magnetic field](magnetic_field.md).** The tones drive a second Λ system, whose two-photon resonance moves by <!--v:dz_slope-->1.40<!--/v--> kHz/mG. Near <!--v:B7-->+59 mG<!--/v--> both narrow resonances lie on the red sideband. At <!--v:high_B-->+30.0 G<!--/v--> (μ_B B ≈ ħΔ) the tones empty the sublevels into which the atoms leak, with <!--v:high_factor-->1.58<!--/v--> times the ⟨n⟩ and a larger tolerance to errors of the field.
6. **[Four paths](four_paths.md).** Each Λ system reaches its excited state through F′ = 2 and F′ = 1 with opposite coupling ratios, which leaves no exact dark state. Closed forms explain the Fano figures of chapters 6 and 7.
7. **[The core and two probe tones](two_probe_tones.md).** Away from the axis the narrow resonance leaves the red sideband. One probe cools on a circle, which most orbits cross. A second tone on the acousto-optic modulator adds a circle and a new way to scatter.
8. **[The stretched pairs](stretched_pairs.md).** The sublevel |2′,+2⟩ has no partner in F′ = 1 and gives an exact dark state. In a field tilted from the fiber the light empties |2,+2⟩, which would collect the atoms.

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

*Table T.1. The closed forms at Δ/2π = <!--v:Delta-->250<!--/v--> MHz and Ω_p/Ω_c = <!--v:ratio-->0.015<!--/v-->, at the cooling condition. They are for an atom in the dark state |D⟩, Eq. (T.6). Here |D⟩ equals |g₁⟩ = |F = 1, m_F = −1⟩, except for a population (Ω_p/Ω)² in |g₂⟩.*

<!-- begin parts -->
**Parts:** [Motivation and the two-level atom](two_level_atom.md) · [Dark and dressed states of the Λ system](dark_states.md) · [The motion and its sidebands](motion.md) · [Cooling rates, limit and dynamics](cooling_rates.md) · [The D1 line of ⁸⁷Rb](d1_line.md) · [Magnetic-field optimization](magnetic_field.md) · [Four paths in two Λ systems](four_paths.md) · [Cooling across the core and two probe tones](two_probe_tones.md) · [The stretched pairs in a tilted field](stretched_pairs.md)
<!-- end parts -->
