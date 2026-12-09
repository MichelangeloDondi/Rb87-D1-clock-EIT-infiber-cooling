# 5. Zeeman and Stark shifts: model and parameters

<!-- begin nav -->
[← 4. Single-laser tone generation](../../04_eom_aom/README.md) · [5. Zeeman and Stark shifts](../README.md) · [All chapters](../../README.md#the-refinements-chapter-by-chapter) · [Index](../../INDEX.md) · [6. Second dark resonance →](../../06_second_dark_state/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [Shifted sublevels](#shifted-sublevels) · [Level scheme and transitions](#level-scheme-and-transitions) · [Parameters](#parameters) · [Clock-state light shifts and scattering](#clock-state-light-shifts-and-scattering)
<!-- end contents -->

## Shifted sublevels

Chapters 1 to 4 take the sublevels without magnetic field and without lattice light. This chapter adds both. A field of B = <!--v:B-->3.229<!--/v--> G along the fiber axis is the field at which the clock-pair frequency |1,−1⟩ ↔ |2,+1⟩ in the lattice is stationary in B, so field noise does not shift it to first order ([Appendix B](APPENDIX.md#b-clock-field)). The lattice of depth U/h = <!--v:U-->11.19<!--/v--> MHz shifts the ground and excited sublevels by different amounts, and the two ground hyperfine levels by slightly different amounts. The hyperfine, Zeeman and Stark terms are diagonalized together, and every energy and dipole matrix element of the chapter 4 model is taken from the diagonalization ([Appendix A](APPENDIX.md#a-hyperfine-zeeman-and-stark-terms)). The four tones remain those of one laser, with the settings of chapter 4.

The field splits the sublevels of each hyperfine level by about 0.7 MHz/G in the ground state and 0.23 MHz/G in F′ = 2. The lattice shifts the ground state down by U and the excited state up by |α(5P₁/₂)/α(5S₁/₂)|U (Appendix A). The detuning Δ is referred to the shifted transition |2,+1⟩ → |2′,0⟩, and Table 5.2 gives the detuning of every transition from its shifted frequency, and its notes the Stark and Zeeman shifts of the transitions. At the clock field the two clock states shift by the same amount to first order, and the lattice light shifts the two ground hyperfine levels nearly equally. The clock Λ system and its narrow resonance are therefore those of chapter 4 with the detuning referred to the shifted transition.

The second Λ system of chapter 3, |1,0⟩ → |2′,+1⟩ ← |2,+2⟩, is detuned from two-photon resonance by <!--v:second-->4.5<!--/v--> MHz, far outside the narrow resonance. The incoherent treatment of that system, imposed by construction in chapters 3 and 4, thus becomes a valid approximation.

## Level scheme and transitions

![The D1 manifold with the Zeeman and Stark shifts at the optimum](../images/fig1_scheme.png)

*__Fig. 5.1. The D1 manifold with the Zeeman and Stark shifts at the optimum.__ The optimum of [Table 5.5](OPTIMUM.md#optimum), with the sublevels shifted by the field and the lattice light. (a) The scheme, with the settings of the modulators above it. The gray figures next to the sublevels are their populations after 10 ms at the optimum. An excited sublevel outside the coherent Λ system holds the population that the adiabatically eliminated couplings drive into it. (b to e) Each hyperfine level enlarged, with the energies relative to the level without field and trap light (dotted) on the scale at the right: the Zeeman splitting, the Stark shift of the lattice light (gray arrow), and the virtual levels of the tones with the arrows that reach them, drawn with the slope they have in (a) and therefore steeper by the enlargement. The distances of the virtual levels from the sublevels are the detunings of Table 5.2, and a label at the edge of a panel names a virtual level that lies beyond the panel. <!--v:annotations-->Red marks what this chapter adds: the Stark shift of F′ = 1 in panel (c) and the Zeeman splitting of its sublevels.<!--/v-->*

<!-- begin transitions -->
| arrow | tone | transition | dipole | Ω/2π (MHz) | D/2π (MHz) | s |
|---|---|---|---|---|---|---|
| a2 | control | \|2,−1⟩→\|2′,−2⟩ | 1/6 | 4.49 | +20.7 | 2.3 × 10⁻² |
| b1 | control | \|2,0⟩→\|1′,−1⟩ | 1/12 | 3.18 | +837.4 | 7.2 × 10⁻⁶ |
| b2 | control | \|2,0⟩→\|2′,−1⟩ | 1/4 | 5.49 | +22.2 | 3.0 × 10⁻² |
| c1 | control | \|2,+1⟩→\|1′,0⟩ | 0.2511 | 5.50 | +840.4 | 2.1 × 10⁻⁵ |
| c2 | control | \|2,+1⟩→\|2′,0⟩ | 1/4 | 5.48 | +23.7 | 2.6 × 10⁻² |
| d1 | control | \|2,+2⟩→\|1′,+1⟩ | 1/2 | 7.77 | +843.4 | 4.2 × 10⁻⁵ |
| d2 | control | \|2,+2⟩→\|2′,+1⟩ | 1/6 | 4.47 | +25.2 | 1.6 × 10⁻² |
| e1 | probe | \|1,−1⟩→\|1′,0⟩ | 1/12 | 0.52 | +840.4 | 1.9 × 10⁻⁷ |
| e2 | probe | \|1,−1⟩→\|2′,0⟩ | 1/12 | 0.52 | +23.7 | 2.4 × 10⁻⁴ |
| f1 | probe | \|1,0⟩→\|1′,+1⟩ | 1/12 | 0.52 | +838.9 | 1.9 × 10⁻⁷ |
| f2 | probe | \|1,0⟩→\|2′,+1⟩ | 1/4 | 0.90 | +20.7 | 9.3 × 10⁻⁴ |
| g2 | probe | \|1,+1⟩→\|2′,+2⟩ | 1/2 | 1.27 | +17.7 | 2.5 × 10⁻³ |
| h2 | F = 1 repumper | \|1,−1⟩→\|2′,−2⟩ | 1/2 | 1.80 | +925.2 | 1.9 × 10⁻⁶ |
| i1 | F = 1 repumper | \|1,0⟩→\|1′,−1⟩ | 1/12 | 0.73 | +1737.4 | 8.9 × 10⁻⁸ |
| i2 | F = 1 repumper | \|1,0⟩→\|2′,−1⟩ | 1/4 | 1.27 | +922.2 | 9.5 × 10⁻⁷ |
| j1 | F = 1 repumper | \|1,+1⟩→\|1′,0⟩ | 1/12 | 0.73 | +1735.8 | 8.9 × 10⁻⁸ |
| j2 | F = 1 repumper | \|1,+1⟩→\|2′,0⟩ | 1/12 | 0.73 | +919.2 | 3.2 × 10⁻⁷ |
| k1 | F = 2 repumper | \|2,−2⟩→\|1′,−1⟩ | 1/2 | 5.49 | −67.1 | 3.3 × 10⁻³ |
| k2 | F = 2 repumper | \|2,−2⟩→\|2′,−1⟩ | 1/6 | 3.18 | −882.3 | 6.5 × 10⁻⁶ |
| l1 | F = 2 repumper | \|2,−1⟩→\|1′,0⟩ | 0.2489 | 3.87 | −64.1 | 1.8 × 10⁻³ |
| l2 | F = 2 repumper | \|2,−1⟩→\|2′,0⟩ | 1/4 | 3.89 | −880.8 | 9.7 × 10⁻⁶ |
| m1 | F = 2 repumper | \|2,0⟩→\|1′,+1⟩ | 1/12 | 2.23 | −61.1 | 6.7 × 10⁻⁴ |
| m2 | F = 2 repumper | \|2,0⟩→\|2′,+1⟩ | 1/4 | 3.88 | −879.3 | 9.8 × 10⁻⁶ |
| n2 | F = 2 repumper | \|2,+1⟩→\|2′,+2⟩ | 1/6 | 3.17 | −877.8 | 6.5 × 10⁻⁶ |

<details>
<summary>The 24 transitions beyond the drawn range</summary>

| arrow | tone | transition | dipole | Ω/2π (MHz) | D/2π (MHz) | s |
|---|---|---|---|---|---|---|
| — | control | \|1,−1⟩→\|2′,−2⟩ | 1/2 | 7.76 | −6809.5 | 6.5 × 10⁻⁷ |
| — | control | \|1,0⟩→\|1′,−1⟩ | 1/12 | 3.18 | −5997.3 | 1.4 × 10⁻⁷ |
| — | control | \|1,0⟩→\|2′,−1⟩ | 1/4 | 5.48 | −6812.5 | 3.2 × 10⁻⁷ |
| — | control | \|1,+1⟩→\|1′,0⟩ | 1/12 | 3.17 | −5998.8 | 1.4 × 10⁻⁷ |
| — | control | \|1,+1⟩→\|2′,0⟩ | 1/12 | 3.16 | −6815.5 | 1.1 × 10⁻⁷ |
| — | probe | \|2,−2⟩→\|1′,−1⟩ | 1/2 | 1.27 | +7667.5 | 1.4 × 10⁻⁸ |
| — | probe | \|2,−2⟩→\|2′,−1⟩ | 1/6 | 0.74 | +6852.4 | 5.8 × 10⁻⁹ |
| — | probe | \|2,−1⟩→\|1′,0⟩ | 0.2489 | 0.90 | +7670.6 | 6.8 × 10⁻⁹ |
| — | probe | \|2,−1⟩→\|2′,0⟩ | 1/4 | 0.90 | +6853.9 | 8.6 × 10⁻⁹ |
| — | probe | \|2,0⟩→\|1′,+1⟩ | 1/12 | 0.52 | +7673.6 | 2.3 × 10⁻⁹ |
| — | probe | \|2,0⟩→\|2′,+1⟩ | 1/4 | 0.90 | +6855.4 | 8.6 × 10⁻⁹ |
| — | probe | \|2,+1⟩→\|2′,+2⟩ | 1/6 | 0.73 | +6856.9 | 5.7 × 10⁻⁹ |
| — | F = 1 repumper | \|2,−1⟩→\|2′,−2⟩ | 1/6 | 1.04 | +7755.4 | 9.0 × 10⁻⁹ |
| — | F = 1 repumper | \|2,0⟩→\|1′,−1⟩ | 1/12 | 0.74 | +8572.0 | 3.7 × 10⁻⁹ |
| — | F = 1 repumper | \|2,0⟩→\|2′,−1⟩ | 1/4 | 1.27 | +7756.9 | 1.3 × 10⁻⁸ |
| — | F = 1 repumper | \|2,+1⟩→\|1′,0⟩ | 0.2511 | 1.27 | +8575.1 | 1.1 × 10⁻⁸ |
| — | F = 1 repumper | \|2,+1⟩→\|2′,0⟩ | 1/4 | 1.27 | +7758.4 | 1.3 × 10⁻⁸ |
| — | F = 1 repumper | \|2,+2⟩→\|1′,+1⟩ | 1/2 | 1.80 | +8578.1 | 2.2 × 10⁻⁸ |
| — | F = 1 repumper | \|2,+2⟩→\|2′,+1⟩ | 1/6 | 1.03 | +7759.9 | 8.9 × 10⁻⁹ |
| — | F = 2 repumper | \|1,−1⟩→\|1′,0⟩ | 1/12 | 2.24 | −6894.3 | 5.3 × 10⁻⁸ |
| — | F = 2 repumper | \|1,−1⟩→\|2′,0⟩ | 1/12 | 2.25 | −7710.9 | 4.3 × 10⁻⁸ |
| — | F = 2 repumper | \|1,0⟩→\|1′,+1⟩ | 1/12 | 2.24 | −6895.8 | 5.3 × 10⁻⁸ |
| — | F = 2 repumper | \|1,0⟩→\|2′,+1⟩ | 1/4 | 3.89 | −7714.0 | 1.3 × 10⁻⁷ |
| — | F = 2 repumper | \|1,+1⟩→\|2′,+2⟩ | 1/2 | 5.49 | −7717.0 | 2.5 × 10⁻⁷ |

</details>

The arrow names the letter of Fig. 5.1 and the excited hyperfine level F′ that it reaches. A dash (—) marks the 24 transitions beyond the drawn range. D is the detuning of the tone from the transition in the field and the trap light, which shift it by +31.3 MHz (Stark) and by −5.3 to +5.3 MHz (Zeeman). The dipole factor is the line strength |⟨e|er_q|g⟩|² between the eigenstates for the polarization of the tone, in units of |⟨J = 1/2‖er‖J′ = 1/2⟩|², and s = 2Ω²/(Γ² + 4D²) is the saturation parameter. The tones: control (carrier, +z, σ⁻), probe (+1 sideband, −z, σ⁺), F = 1 repumper (+1 sideband, +z, σ⁻) and F = 2 repumper (carrier, −z, σ⁺). δ/2π = +14.65 kHz is the detuning of e2 minus that of c2. The visual cuts of Fig. 5.1 remove the D1 frequency, 377.107 463 380(11) THz (794.978 851 156(23) nm in vacuum), and the ground hyperfine splitting, 6.834 682 610 904 290(90) GHz, the literature values with their uncertainties in the last digits [D. A. Steck, *Rubidium 87 D Line Data*, revision 2.3.4 (2025), Tables 4 and 5, from G. P. Barwood et al., Appl. Phys. B **53**, 142 (1991) and S. Bize et al., Europhys. Lett. **45**, 558 (1999)].
<!-- end transitions -->

*Table 5.2. The transitions of Fig. 5.1, under the tone that drives each: the letter of its arrow and the excited hyperfine level it reaches, its dipole factor, Rabi frequency, detuning and saturation parameter, and below them the transitions beyond the drawn range.*

## Parameters

<!-- begin parameters -->
| quantity | value | in this chapter |
|---|---|---|
| magnetic field | 3.229 G along the fiber axis, at which the clock frequency in the lattice is stationary in the field | the Zeeman shifts, diagonalized with the hyperfine and Stark terms |
| trap polarization | linear, transverse to the axis | no vector light shift, and the Stark shift is diagonalized with the hyperfine and Zeeman terms |
<!-- end parameters -->

*Table 5.3. The parameters that this chapter adds or changes. Every other parameter keeps its value from the previous chapters, beginning with [Table 1.2](../../01_three_level/details/MODEL.md#parameters).*

## Clock-state light shifts and scattering

<!-- begin processes -->
| tone | light shift of \\|1,−1⟩/2π (kHz) | light shift of \\|2,+1⟩/2π (kHz) | rate out of \\|1,−1⟩ (s⁻¹) | rate out of \\|2,+1⟩ (s⁻¹) |
|---|---|---|---|---|
| control | −2.21 | +9.01 | 1.2 × 10¹ | 3.9 × 10² |
| probe | +0.08 | +0.02 | 3.4 | 1.0 × 10⁻¹ |
| F = 1 repumper | +0.87 | +0.10 | 3.4 × 10¹ | 4.4 × 10⁻¹ |
| F = 2 repumper | −0.35 | −2.86 | 1.7 | 1.2 × 10² |
<!-- end processes -->

*Table 5.4. The light shift of each clock state by each tone, and the rate at which the tone excites it, through the couplings that the master equation eliminates, at the optimum.*

The tones shift |1,−1⟩ by <!--v:shift_g1-->−1.6<!--/v--> kHz and |2,+1⟩ by <!--v:shift_g2-->+6.3<!--/v--> kHz. The shifts of the other sublevels move the off-resonant couplings of the tones: through them the tones empty |1,−1⟩, the main component of the dark state, at <!--v:rate_g1-->5.1 × 10¹<!--/v--> s⁻¹, against <!--v:rate4-->8.1 × 10¹<!--/v--> s⁻¹ at the optimum of chapter 4, the largest share through the <!--v:dominant-->F = 1 repumper<!--/v--> (<!--v:rate_dominant-->3.4 × 10¹<!--/v--> s⁻¹). After 10 ms a fraction <!--v:outside-->0.02<!--/v--> of the atoms lies outside the clock pair, mostly in <!--v:outside_1-->|1,0⟩<!--/v--> (<!--v:outside_1_pop-->0.01<!--/v-->) and <!--v:outside_2-->|1,+1⟩<!--/v--> (<!--v:outside_2_pop-->5.4 × 10⁻³<!--/v-->).
