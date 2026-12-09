# 6. Second dark resonance: model and parameters

<!-- begin nav -->
[← 5. Zeeman and Stark shifts](../../05_stark_zeeman/README.md) · [6. Second dark resonance](../README.md) · [All chapters](../../README.md#the-refinements-chapter-by-chapter) · [Index](../../INDEX.md) · [7. F′ = 1 interference →](../../07_f1_interference/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [Two dark resonances](#two-dark-resonances) · [Level scheme and transitions](#level-scheme-and-transitions) · [Parameters](#parameters) · [Clock-state light shifts and scattering](#clock-state-light-shifts-and-scattering)
<!-- end contents -->

## Two dark resonances

The probe and the control drive a second Λ system, |1,0⟩ → |2′,+1⟩ ← |2,+2⟩, besides the clock Λ system |1,−1⟩ → |2′,0⟩ ← |2,+1⟩. Chapters 3 to 5 treat it incoherently. At the clock field of chapter 5 its two-photon resonance lies 4.5 MHz from that of the clock pair, so that an atom that decays into |1,0⟩ or |2,+2⟩ scatters photons, and is heated, until the repumpers return it. This chapter treats the second Λ system as a second coherent block and makes the axial magnetic field a free setting of either sign ([Appendix A and B](APPENDIX.md)). The field moves the second two-photon resonance against the first by 1.4 MHz/G, so that a field of a few tens of milligauss can bring the narrow resonance of the second Λ system onto the red sideband as well, and the atoms in either pair are cooled.

The probe, σ⁺ along −z, and the control, σ⁻ along +z, connect the ground sublevels |1,m⟩ and |2,m+2⟩ through |2′,m+1⟩, and the pair exists for m = −1, the clock pair, and m = 0. The two blocks share no coherence: their ground sublevels differ in m_F by an odd number, which σ⁺ and σ⁻ light along the axis cannot connect (Appendix A). In a field B the two-photon resonance of the second pair is shifted from that of the clock pair by (g₂ − g₁)μ_B B ≈ 1.4 MHz/G × B, through the linear Zeeman shifts of |1,0⟩, |2,+2⟩, |1,−1⟩ and |2,+1⟩, with smaller corrections from the quadratic Zeeman shift and from the light shifts of the tones (Appendix B). At the optimum, B = <!--v:B-->+52 mG<!--/v-->, the two-photon resonance of the second Λ system lies <!--v:second-->73<!--/v--> kHz from that of the clock pair. The control and the probe drive the second Λ system with other Clebsch–Gordan coefficients, so its light shift differs, and at this field its narrow resonance also lies on the red sideband ([Fano profile](FANO.md)). The atoms that decay into |1,0⟩ or |2,+2⟩ are then cooled, and not heated.

## Level scheme and transitions

![The D1 manifold with both dark resonances at the optimum](../images/fig1_scheme.png)

*__Fig. 6.1. The D1 manifold with both dark resonances at the optimum.__ The optimum of [Table 6.5](OPTIMUM.md#optimum). (a) Both Λ systems of the probe and the control are coherent: the clock Λ system through |2′,0⟩ (vermilion) and the second one through |2′,+1⟩ (purple), each with the dark state of its two shaded ground sublevels. The settings of the modulators stand above the scheme. The gray figures next to the sublevels are their populations after 10 ms at the optimum. An excited sublevel outside the coherent Λ systems holds the population that the adiabatically eliminated couplings drive into it. (b to e) Each hyperfine level enlarged, with the energies relative to the level without field and trap light (dotted) on the scale at the right: the Zeeman splitting, the Stark shift of the lattice light (gray arrow), and the virtual levels of the tones with the arrows that reach them, drawn with the slope they have in (a) and therefore steeper by the enlargement. The distances of the virtual levels from the sublevels are the detunings of Table 6.2, and a label at the edge of a panel names a virtual level that lies beyond the panel. <!--v:annotations-->Red marks what this chapter adds: the second Λ system, |1,0⟩–|2′,+1⟩–|2,+2⟩, now coherent, and its dark resonance.<!--/v-->*

<!-- begin transitions -->
| arrow | tone | transition | dipole | Ω/2π (MHz) | D/2π (MHz) | s |
|---|---|---|---|---|---|---|
| a2 | control | \|2,−1⟩→\|2′,−2⟩ | 1/6 | 6.24 | +48.9 | 8.1 × 10⁻³ |
| b1 | control | \|2,0⟩→\|1′,−1⟩ | 1/12 | 4.41 | +865.6 | 1.3 × 10⁻⁵ |
| b2 | control | \|2,0⟩→\|2′,−1⟩ | 1/4 | 7.64 | +49.0 | 1.2 × 10⁻² |
| c1 | control | \|2,+1⟩→\|1′,0⟩ | 1/4 | 7.64 | +865.6 | 3.9 × 10⁻⁵ |
| c2 | control | \|2,+1⟩→\|2′,0⟩ | 1/4 | 7.64 | +49.0 | 1.2 × 10⁻² |
| d1 | control | \|2,+2⟩→\|1′,+1⟩ | 1/2 | 10.80 | +865.7 | 7.8 × 10⁻⁵ |
| d2 | control | \|2,+2⟩→\|2′,+1⟩ | 1/6 | 6.24 | +49.0 | 8.1 × 10⁻³ |
| e1 | probe | \|1,−1⟩→\|1′,0⟩ | 1/12 | 0.54 | +865.6 | 1.9 × 10⁻⁷ |
| e2 | probe | \|1,−1⟩→\|2′,0⟩ | 1/12 | 0.54 | +49.0 | 6.1 × 10⁻⁵ |
| f1 | probe | \|1,0⟩→\|1′,+1⟩ | 1/12 | 0.54 | +865.6 | 1.9 × 10⁻⁷ |
| f2 | probe | \|1,0⟩→\|2′,+1⟩ | 1/4 | 0.94 | +48.9 | 1.8 × 10⁻⁴ |
| g2 | probe | \|1,+1⟩→\|2′,+2⟩ | 1/2 | 1.32 | +48.9 | 3.6 × 10⁻⁴ |
| h2 | F = 1 repumper | \|1,−1⟩→\|2′,−2⟩ | 1/2 | 1.87 | +1033.4 | 1.6 × 10⁻⁶ |
| i1 | F = 1 repumper | \|1,0⟩→\|1′,−1⟩ | 1/12 | 0.76 | +1850.0 | 8.5 × 10⁻⁸ |
| i2 | F = 1 repumper | \|1,0⟩→\|2′,−1⟩ | 1/4 | 1.32 | +1033.3 | 8.2 × 10⁻⁷ |
| j1 | F = 1 repumper | \|1,+1⟩→\|1′,0⟩ | 1/12 | 0.76 | +1849.9 | 8.5 × 10⁻⁸ |
| j2 | F = 1 repumper | \|1,+1⟩→\|2′,0⟩ | 1/12 | 0.76 | +1033.3 | 2.7 × 10⁻⁷ |
| k1 | F = 2 repumper | \|2,−2⟩→\|1′,−1⟩ | 1/2 | 7.64 | −118.8 | 2.1 × 10⁻³ |
| k2 | F = 2 repumper | \|2,−2⟩→\|2′,−1⟩ | 1/6 | 4.41 | −935.5 | 1.1 × 10⁻⁵ |
| l1 | F = 2 repumper | \|2,−1⟩→\|1′,0⟩ | 1/4 | 5.40 | −118.8 | 1.0 × 10⁻³ |
| l2 | F = 2 repumper | \|2,−1⟩→\|2′,0⟩ | 1/4 | 5.40 | −935.5 | 1.7 × 10⁻⁵ |
| m1 | F = 2 repumper | \|2,0⟩→\|1′,+1⟩ | 1/12 | 3.12 | −118.7 | 3.4 × 10⁻⁴ |
| m2 | F = 2 repumper | \|2,0⟩→\|2′,+1⟩ | 1/4 | 5.40 | −935.4 | 1.7 × 10⁻⁵ |
| n2 | F = 2 repumper | \|2,+1⟩→\|2′,+2⟩ | 1/6 | 4.41 | −935.4 | 1.1 × 10⁻⁵ |

<details>
<summary>The 24 transitions beyond the drawn range</summary>

| arrow | tone | transition | dipole | Ω/2π (MHz) | D/2π (MHz) | s |
|---|---|---|---|---|---|---|
| — | control | \|1,−1⟩→\|2′,−2⟩ | 1/2 | 10.80 | −6785.7 | 1.3 × 10⁻⁶ |
| — | control | \|1,0⟩→\|1′,−1⟩ | 1/12 | 4.41 | −5969.1 | 2.7 × 10⁻⁷ |
| — | control | \|1,0⟩→\|2′,−1⟩ | 1/4 | 7.64 | −6785.7 | 6.3 × 10⁻⁷ |
| — | control | \|1,+1⟩→\|1′,0⟩ | 1/12 | 4.41 | −5969.1 | 2.7 × 10⁻⁷ |
| — | control | \|1,+1⟩→\|2′,0⟩ | 1/12 | 4.41 | −6785.8 | 2.1 × 10⁻⁷ |
| — | probe | \|2,−2⟩→\|1′,−1⟩ | 1/2 | 1.32 | +7700.2 | 1.5 × 10⁻⁸ |
| — | probe | \|2,−2⟩→\|2′,−1⟩ | 1/6 | 0.76 | +6883.6 | 6.2 × 10⁻⁹ |
| — | probe | \|2,−1⟩→\|1′,0⟩ | 1/4 | 0.94 | +7700.3 | 7.4 × 10⁻⁹ |
| — | probe | \|2,−1⟩→\|2′,0⟩ | 1/4 | 0.94 | +6883.6 | 9.2 × 10⁻⁹ |
| — | probe | \|2,0⟩→\|1′,+1⟩ | 1/12 | 0.54 | +7700.3 | 2.5 × 10⁻⁹ |
| — | probe | \|2,0⟩→\|2′,+1⟩ | 1/4 | 0.94 | +6883.6 | 9.2 × 10⁻⁹ |
| — | probe | \|2,+1⟩→\|2′,+2⟩ | 1/6 | 0.76 | +6883.6 | 6.2 × 10⁻⁹ |
| — | F = 1 repumper | \|2,−1⟩→\|2′,−2⟩ | 1/6 | 1.08 | +7868.0 | 9.4 × 10⁻⁹ |
| — | F = 1 repumper | \|2,0⟩→\|1′,−1⟩ | 1/12 | 0.76 | +8684.6 | 3.9 × 10⁻⁹ |
| — | F = 1 repumper | \|2,0⟩→\|2′,−1⟩ | 1/4 | 1.32 | +7868.0 | 1.4 × 10⁻⁸ |
| — | F = 1 repumper | \|2,+1⟩→\|1′,0⟩ | 1/4 | 1.32 | +8684.7 | 1.2 × 10⁻⁸ |
| — | F = 1 repumper | \|2,+1⟩→\|2′,0⟩ | 1/4 | 1.32 | +7868.0 | 1.4 × 10⁻⁸ |
| — | F = 1 repumper | \|2,+2⟩→\|1′,+1⟩ | 1/2 | 1.87 | +8684.7 | 2.3 × 10⁻⁸ |
| — | F = 1 repumper | \|2,+2⟩→\|2′,+1⟩ | 1/6 | 1.08 | +7868.1 | 9.4 × 10⁻⁹ |
| — | F = 2 repumper | \|1,−1⟩→\|1′,0⟩ | 1/12 | 3.12 | −6953.4 | 1.0 × 10⁻⁷ |
| — | F = 2 repumper | \|1,−1⟩→\|2′,0⟩ | 1/12 | 3.12 | −7770.1 | 8.1 × 10⁻⁸ |
| — | F = 2 repumper | \|1,0⟩→\|1′,+1⟩ | 1/12 | 3.12 | −6953.4 | 1.0 × 10⁻⁷ |
| — | F = 2 repumper | \|1,0⟩→\|2′,+1⟩ | 1/4 | 5.40 | −7770.1 | 2.4 × 10⁻⁷ |
| — | F = 2 repumper | \|1,+1⟩→\|2′,+2⟩ | 1/2 | 7.64 | −7770.2 | 4.8 × 10⁻⁷ |

</details>

The arrow names the letter of Fig. 6.1 and the excited hyperfine level F′ that it reaches. A dash (—) marks the 24 transitions beyond the drawn range. D is the detuning of the tone from the transition in the field and the trap light, which shift it by +31.3 MHz (Stark) and by −0.1 to +0.1 MHz (Zeeman). The dipole factor is the line strength |⟨e|er_q|g⟩|² between the eigenstates for the polarization of the tone, in units of |⟨J = 1/2‖er‖J′ = 1/2⟩|², and s = 2Ω²/(Γ² + 4D²) is the saturation parameter. The tones: control (carrier, +z, σ⁻), probe (+1 sideband, −z, σ⁺), F = 1 repumper (+1 sideband, +z, σ⁻) and F = 2 repumper (carrier, −z, σ⁺). δ/2π = +11.58 kHz is the detuning of e2 minus that of c2. δ/2π = −61.79 kHz is the detuning of f2 minus that of d2. The dark state of |1,0⟩ and |2,+2⟩ through |2′,+1⟩ lies δ/2π = −0.06 MHz from two-photon resonance: the detuning of the probe on |1,0⟩→|2′,+1⟩ minus that of the control on |2,+2⟩→|2′,+1⟩. The visual cuts of Fig. 6.1 remove the D1 frequency, 377.107 463 380(11) THz (794.978 851 156(23) nm in vacuum), and the ground hyperfine splitting, 6.834 682 610 904 290(90) GHz, the literature values with their uncertainties in the last digits [D. A. Steck, *Rubidium 87 D Line Data*, revision 2.3.4 (2025), Tables 4 and 5, from G. P. Barwood et al., Appl. Phys. B **53**, 142 (1991) and S. Bize et al., Europhys. Lett. **45**, 558 (1999)].
<!-- end transitions -->

*Table 6.2. The transitions of Fig. 6.1, under the tone that drives each: the letter of its arrow and the excited hyperfine level it reaches, its dipole factor, Rabi frequency, detuning and saturation parameter, and below them the transitions beyond the drawn range.*

## Parameters

<!-- begin parameters -->
| quantity | value | in this chapter |
|---|---|---|
| coherent Λ systems, two | the clock pair through \|2′,0⟩, and \|1,0⟩ with \|2,+2⟩ through \|2′,+1⟩ | two blocks of the master equation, each with its dark state |
| magnetic field, optimized | along the fiber axis | a setting of the search, which shifts the second dark resonance against the first |
<!-- end parameters -->

*Table 6.3. The parameters that this chapter adds or changes. Every other parameter keeps its value from the previous chapters, beginning with [Table 1.2](../../01_three_level/details/MODEL.md#parameters).*

## Clock-state light shifts and scattering

<!-- begin processes -->
| tone | light shift of \\|1,−1⟩/2π (kHz) | light shift of \\|2,+1⟩/2π (kHz) | rate out of \\|1,−1⟩ (s⁻¹) | rate out of \\|2,+1⟩ (s⁻¹) |
|---|---|---|---|---|
| control | −4.30 | +16.85 | 2.3 × 10¹ | 7.0 × 10² |
| probe | +0.08 | +0.02 | 3.5 | 1.1 × 10⁻¹ |
| F = 1 repumper | +0.85 | +0.11 | 3.0 × 10¹ | 4.6 × 10⁻¹ |
| F = 2 repumper | −0.66 | −5.20 | 3.3 | 2.0 × 10² |
<!-- end processes -->

*Table 6.4. The light shift of each clock state by each tone, and the rate at which the tone excites it, through the couplings that the master equation eliminates, at the optimum.*

The tones shift |1,−1⟩ by <!--v:shift_g1-->−4.0<!--/v--> kHz and |2,+1⟩ by <!--v:shift_g2-->+11.8<!--/v--> kHz. Through the same couplings the tones empty |1,−1⟩, the main component of the dark state, at <!--v:rate_g1-->5.9 × 10¹<!--/v--> s⁻¹, the largest share through the <!--v:dominant-->F = 1 repumper<!--/v--> (<!--v:rate_dominant-->3.0 × 10¹<!--/v--> s⁻¹). After 10 ms a fraction <!--v:outside-->0.18<!--/v--> of the atoms is outside the clock pair, mostly in <!--v:outside_1-->|1,0⟩<!--/v--> (<!--v:outside_1_pop-->0.16<!--/v-->) and <!--v:outside_2-->|1,+1⟩<!--/v--> (<!--v:outside_2_pop-->0.01<!--/v-->).
