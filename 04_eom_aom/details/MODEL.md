# 4. Single-laser tone generation: model and parameters

<!-- begin nav -->
[← 3. D1 manifold](../../03_d1_manifold/README.md) · [4. Single-laser tone generation](../README.md) · [All chapters](../../README.md#the-refinements-chapter-by-chapter) · [Index](../../INDEX.md) · [5. Zeeman and Stark shifts →](../../05_stark_zeeman/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [Modulator sidebands as tones](#modulator-sidebands-as-tones) · [The second Λ system](#the-second-λ-system) · [Level scheme and transitions](#level-scheme-and-transitions) · [Parameters](#parameters) · [Clock-state light shifts and scattering](#clock-state-light-shifts-and-scattering)
<!-- end contents -->

## Modulator sidebands as tones

In the apparatus, a single laser supplies the four tones of chapter 3. A fiber electro-optic modulator adds a sideband at the frequency f_EOM to the forward beam. The beam then returns through the fiber after a double pass through an acousto-optic modulator, which shifts its frequency by f_A, and a reflection that returns the fraction R of its power to the atoms. The carrier and the upper sideband of the forward beam are the control and the F = 1 repumper, and those of the backward beam are the F = 2 repumper and the probe ([Appendix A and B](APPENDIX.md)). This ties the four tones together: the eight independent settings of chapter 3 reduce to six, namely the detuning, the two powers and the two-photon detuning of the Λ system, the acousto-optic frequency shift f_A, and the back-reflection R, which the setup limits to 0 < R ≤ 0.5. The modulation frequency and index follow from these settings ([Appendix C](APPENDIX.md#c-apparatus-settings)).

Given the probe and the control, the acousto-optic frequency shift fixes both repumpers: the F = 2 repumper lies at the control frequency plus f_A, and the F = 1 repumper at the probe frequency minus f_A. Their powers follow from R: the F = 2 repumper carries R times the control power, and the F = 1 repumper carries the probe power divided by R. The two repumpers cannot both lie on their transitions to F′ = 1 (Appendix C). The optimum puts the F = 2 repumper <!--v:rep2-->−79.8<!--/v--> MHz from |2,−1⟩ → |1′,0⟩, and the F = 1 repumper then lies <!--v:rep1-->+1770.2<!--/v--> MHz from |1,+1⟩ → |1′,0⟩, about 1 GHz above the transitions from F = 1 to F′ = 2. The weak repumpers of chapter 3, each on its transition, are therefore out of reach, and atoms that leave the clock pair return to it more slowly.

The back-reflection trades the power of the F = 1 repumper, which falls as 1/R, against that of the F = 2 repumper, which grows as R. The optimum takes R at its bound, where the F = 1 repumper is weakest, Ω₀/2π = <!--v:rabi_rep1-->3.4<!--/v--> MHz. The forward power at the atoms is <!--v:forward-->0.088<!--/v--> µW. At the modulation index of the optimum the lower first-order sideband carries <!--v:lower-->7.0<!--/v--> percent of the forward power, as much as the upper one, and each second-order sideband <!--v:second-->0.14<!--/v--> percent. This chapter omits them. Adding them as further tones changes ⟨n⟩ after 10 ms by <!--v:sidebands_change-->+0.02<!--/v--> percent ([validation](VALIDATION.md#model-approximations)).

## The second Λ system

The probe and the control also drive a second Λ system, |1,0⟩–|2′,+1⟩–|2,+2⟩, the clock system translated by one unit of m. This chapter, like chapter 5, treats it incoherently, through the rates and light shifts of its transitions. Without a field it is two-photon resonant together with the clock pair, so that its own dark state holds atoms that this treatment returns to the clock pair. Chapter 5 moves to the clock field, which shifts that resonance 4.5 MHz away, and chapter 6 treats the second system coherently.

## Level scheme and transitions

![The D1 manifold with the four tones of one laser at the optimum](../images/fig1_scheme.png)

*__Fig. 4.1. The D1 manifold with the four tones of one laser at the optimum.__ The optimum of [Table 4.5](OPTIMUM.md#optimum). (a) Each tone has its own color, the same in every chapter, and the line style distinguishes the forward beam (solid) from the backward beam (dashed). The breaks of the frequency axis are visual cuts labeled with the intervals they remove. The settings of the modulators stand above the scheme. The gray figures next to the sublevels are their populations after 10 ms at the optimum. An excited sublevel outside the coherent Λ system holds the population that the adiabatically eliminated couplings drive into it. (b to e) Each hyperfine level enlarged, with the energies relative to the level without field and trap light (dotted) on the scale at the right. Without field and trap light in this chapter, the sublevels lie on these levels, and the enlargement shows the virtual levels of the tones with the arrows that reach them, drawn with the slope they have in (a) and therefore steeper by the enlargement. The distances of the virtual levels from the sublevels are the detunings of Table 4.2, and a label at the edge of a panel names a virtual level that lies beyond the panel. <!--v:annotations-->Red marks what this chapter adds: the F = 1 repumper, now tied to the probe by the two modulators of one laser.<!--/v-->*

<!-- begin transitions -->
| arrow | tone | transition | dipole | Ω/2π (MHz) | D/2π (MHz) | s |
|---|---|---|---|---|---|---|
| a2 | control | \|2,−1⟩→\|2′,−2⟩ | 1/6 | 4.92 | +28.5 | 1.5 × 10⁻² |
| b1 | control | \|2,0⟩→\|1′,−1⟩ | 1/12 | 3.48 | +845.2 | 8.5 × 10⁻⁶ |
| b2 | control | \|2,0⟩→\|2′,−1⟩ | 1/4 | 6.02 | +28.5 | 2.2 × 10⁻² |
| c1 | control | \|2,+1⟩→\|1′,0⟩ | 1/4 | 6.02 | +845.2 | 2.5 × 10⁻⁵ |
| c2 | control | \|2,+1⟩→\|2′,0⟩ | 1/4 | 6.02 | +28.5 | 2.2 × 10⁻² |
| d1 | control | \|2,+2⟩→\|1′,+1⟩ | 1/2 | 8.51 | +845.2 | 5.1 × 10⁻⁵ |
| d2 | control | \|2,+2⟩→\|2′,+1⟩ | 1/6 | 4.92 | +28.5 | 1.5 × 10⁻² |
| e1 | probe | \|1,−1⟩→\|1′,0⟩ | 1/12 | 0.70 | +845.2 | 3.5 × 10⁻⁷ |
| e2 | probe | \|1,−1⟩→\|2′,0⟩ | 1/12 | 0.70 | +28.5 | 3.0 × 10⁻⁴ |
| f1 | probe | \|1,0⟩→\|1′,+1⟩ | 1/12 | 0.70 | +845.2 | 3.5 × 10⁻⁷ |
| f2 | probe | \|1,0⟩→\|2′,+1⟩ | 1/4 | 1.22 | +28.5 | 9.0 × 10⁻⁴ |
| g2 | probe | \|1,+1⟩→\|2′,+2⟩ | 1/2 | 1.72 | +28.5 | 1.8 × 10⁻³ |
| h2 | F = 1 repumper | \|1,−1⟩→\|2′,−2⟩ | 1/2 | 2.43 | +953.5 | 3.3 × 10⁻⁶ |
| i1 | F = 1 repumper | \|1,0⟩→\|1′,−1⟩ | 1/12 | 0.99 | +1770.2 | 1.6 × 10⁻⁷ |
| i2 | F = 1 repumper | \|1,0⟩→\|2′,−1⟩ | 1/4 | 1.72 | +953.5 | 1.6 × 10⁻⁶ |
| j1 | F = 1 repumper | \|1,+1⟩→\|1′,0⟩ | 1/12 | 0.99 | +1770.2 | 1.6 × 10⁻⁷ |
| j2 | F = 1 repumper | \|1,+1⟩→\|2′,0⟩ | 1/12 | 0.99 | +953.5 | 5.4 × 10⁻⁷ |
| k1 | F = 2 repumper | \|2,−2⟩→\|1′,−1⟩ | 1/2 | 6.02 | −79.8 | 2.8 × 10⁻³ |
| k2 | F = 2 repumper | \|2,−2⟩→\|2′,−1⟩ | 1/6 | 3.48 | −896.5 | 7.5 × 10⁻⁶ |
| l1 | F = 2 repumper | \|2,−1⟩→\|1′,0⟩ | 1/4 | 4.26 | −79.8 | 1.4 × 10⁻³ |
| l2 | F = 2 repumper | \|2,−1⟩→\|2′,0⟩ | 1/4 | 4.26 | −896.5 | 1.1 × 10⁻⁵ |
| m1 | F = 2 repumper | \|2,0⟩→\|1′,+1⟩ | 1/12 | 2.46 | −79.8 | 4.7 × 10⁻⁴ |
| m2 | F = 2 repumper | \|2,0⟩→\|2′,+1⟩ | 1/4 | 4.26 | −896.5 | 1.1 × 10⁻⁵ |
| n2 | F = 2 repumper | \|2,+1⟩→\|2′,+2⟩ | 1/6 | 3.48 | −896.5 | 7.5 × 10⁻⁶ |

<details>
<summary>The 24 transitions beyond the drawn range</summary>

| arrow | tone | transition | dipole | Ω/2π (MHz) | D/2π (MHz) | s |
|---|---|---|---|---|---|---|
| — | control | \|1,−1⟩→\|2′,−2⟩ | 1/2 | 8.51 | −6806.2 | 7.8 × 10⁻⁷ |
| — | control | \|1,0⟩→\|1′,−1⟩ | 1/12 | 3.48 | −5989.5 | 1.7 × 10⁻⁷ |
| — | control | \|1,0⟩→\|2′,−1⟩ | 1/4 | 6.02 | −6806.2 | 3.9 × 10⁻⁷ |
| — | control | \|1,+1⟩→\|1′,0⟩ | 1/12 | 3.48 | −5989.5 | 1.7 × 10⁻⁷ |
| — | control | \|1,+1⟩→\|2′,0⟩ | 1/12 | 3.48 | −6806.2 | 1.3 × 10⁻⁷ |
| — | probe | \|2,−2⟩→\|1′,−1⟩ | 1/2 | 1.72 | +7679.9 | 2.5 × 10⁻⁸ |
| — | probe | \|2,−2⟩→\|2′,−1⟩ | 1/6 | 0.99 | +6863.2 | 1.0 × 10⁻⁸ |
| — | probe | \|2,−1⟩→\|1′,0⟩ | 1/4 | 1.22 | +7679.9 | 1.3 × 10⁻⁸ |
| — | probe | \|2,−1⟩→\|2′,0⟩ | 1/4 | 1.22 | +6863.2 | 1.6 × 10⁻⁸ |
| — | probe | \|2,0⟩→\|1′,+1⟩ | 1/12 | 0.70 | +7679.9 | 4.2 × 10⁻⁹ |
| — | probe | \|2,0⟩→\|2′,+1⟩ | 1/4 | 1.22 | +6863.2 | 1.6 × 10⁻⁸ |
| — | probe | \|2,+1⟩→\|2′,+2⟩ | 1/6 | 0.99 | +6863.2 | 1.0 × 10⁻⁸ |
| — | F = 1 repumper | \|2,−1⟩→\|2′,−2⟩ | 1/6 | 1.40 | +7788.2 | 1.6 × 10⁻⁸ |
| — | F = 1 repumper | \|2,0⟩→\|1′,−1⟩ | 1/12 | 0.99 | +8604.9 | 6.7 × 10⁻⁹ |
| — | F = 1 repumper | \|2,0⟩→\|2′,−1⟩ | 1/4 | 1.72 | +7788.2 | 2.4 × 10⁻⁸ |
| — | F = 1 repumper | \|2,+1⟩→\|1′,0⟩ | 1/4 | 1.72 | +8604.9 | 2.0 × 10⁻⁸ |
| — | F = 1 repumper | \|2,+1⟩→\|2′,0⟩ | 1/4 | 1.72 | +7788.2 | 2.4 × 10⁻⁸ |
| — | F = 1 repumper | \|2,+2⟩→\|1′,+1⟩ | 1/2 | 2.43 | +8604.9 | 4.0 × 10⁻⁸ |
| — | F = 1 repumper | \|2,+2⟩→\|2′,+1⟩ | 1/6 | 1.40 | +7788.2 | 1.6 × 10⁻⁸ |
| — | F = 2 repumper | \|1,−1⟩→\|1′,0⟩ | 1/12 | 2.46 | −6914.5 | 6.3 × 10⁻⁸ |
| — | F = 2 repumper | \|1,−1⟩→\|2′,0⟩ | 1/12 | 2.46 | −7731.2 | 5.1 × 10⁻⁸ |
| — | F = 2 repumper | \|1,0⟩→\|1′,+1⟩ | 1/12 | 2.46 | −6914.5 | 6.3 × 10⁻⁸ |
| — | F = 2 repumper | \|1,0⟩→\|2′,+1⟩ | 1/4 | 4.26 | −7731.2 | 1.5 × 10⁻⁷ |
| — | F = 2 repumper | \|1,+1⟩→\|2′,+2⟩ | 1/2 | 6.02 | −7731.2 | 3.0 × 10⁻⁷ |

</details>

The arrow names the letter of Fig. 4.1 and the excited hyperfine level F′ that it reaches. A dash (—) marks the 24 transitions beyond the drawn range. D is the detuning of the tone from the transition, which this chapter takes without field and trap light. The dipole factor is the line strength |⟨e|er_q|g⟩|² between the eigenstates for the polarization of the tone, in units of |⟨J = 1/2‖er‖J′ = 1/2⟩|², and s = 2Ω²/(Γ² + 4D²) is the saturation parameter. The tones: control (carrier, +z, σ⁻), probe (+1 sideband, −z, σ⁺), F = 1 repumper (+1 sideband, +z, σ⁻) and F = 2 repumper (carrier, −z, σ⁺). δ/2π = +15.72 kHz is the detuning of e2 minus that of c2. δ/2π = +15.72 kHz is the detuning of f2 minus that of d2. The visual cuts of Fig. 4.1 remove the D1 frequency, 377.107 463 380(11) THz (794.978 851 156(23) nm in vacuum), and the ground hyperfine splitting, 6.834 682 610 904 290(90) GHz, the literature values with their uncertainties in the last digits [D. A. Steck, *Rubidium 87 D Line Data*, revision 2.3.4 (2025), Tables 4 and 5, from G. P. Barwood et al., Appl. Phys. B **53**, 142 (1991) and S. Bize et al., Europhys. Lett. **45**, 558 (1999)].
<!-- end transitions -->

*Table 4.2. The transitions of Fig. 4.1, under the tone that drives each: the letter of its arrow and the excited hyperfine level it reaches, its dipole factor, Rabi frequency, detuning and saturation parameter, and below them the transitions beyond the drawn range.*

## Parameters

<!-- begin parameters -->
| quantity | value | in this chapter |
|---|---|---|
| optical setup | one laser, a fiber electro-optic modulator up to 10 GHz, an acousto-optic modulator passed twice by the backward beam, and a quarter-wave plate before the retro-reflecting mirror | the frequencies, powers and polarizations of the four tones |
| settings of the setup | modulation frequency f_EOM and index β, acousto-optic frequency shift f_A of either sign, back-reflection R ≤ 0.5 | optimized with the detuning and the forward power |
<!-- end parameters -->

*Table 4.3. The parameters that this chapter adds or changes. Every other parameter keeps its value from the previous chapters, beginning with [Table 1.2](../../01_three_level/details/MODEL.md#parameters).*

## Clock-state light shifts and scattering

<!-- begin processes -->
| tone | light shift of \\|1,−1⟩/2π (kHz) | light shift of \\|2,+1⟩/2π (kHz) | rate out of \\|1,−1⟩ (s⁻¹) | rate out of \\|2,+1⟩ (s⁻¹) |
|---|---|---|---|---|
| control | −2.66 | +10.72 | 1.4 × 10¹ | 4.6 × 10² |
| probe | +0.15 | +0.04 | 6.2 | 1.9 × 10⁻¹ |
| F = 1 repumper | +1.55 | +0.18 | 5.9 × 10¹ | 8.0 × 10⁻¹ |
| F = 2 repumper | −0.41 | −3.37 | 2.1 | 1.4 × 10² |
<!-- end processes -->

*Table 4.4. The light shift of each clock state by each tone, and the rate at which the tone excites it, through the couplings that the master equation eliminates, at the optimum.*

The tones shift |1,−1⟩ by <!--v:shift_g1-->−1.4<!--/v--> kHz and |2,+1⟩ by <!--v:shift_g2-->+7.6<!--/v--> kHz. Through the same couplings the tones empty |1,−1⟩, the main component of the dark state, at <!--v:rate_g1-->8.1 × 10¹<!--/v--> s⁻¹, <!--v:out_ratio-->1.51<!--/v--> times the rate of chapter 3, the largest share through the <!--v:dominant-->F = 1 repumper<!--/v--> (<!--v:rate_dominant-->5.9 × 10¹<!--/v--> s⁻¹), on |1,−1⟩ → |2′,−2⟩. After 10 ms a fraction <!--v:outside-->0.04<!--/v--> of the atoms is outside the clock pair, mostly in <!--v:outside_1-->|1,0⟩<!--/v--> (<!--v:outside_1_pop-->0.02<!--/v-->) and <!--v:outside_2-->|1,+1⟩<!--/v--> (<!--v:outside_2_pop-->9.8 × 10⁻³<!--/v-->).
