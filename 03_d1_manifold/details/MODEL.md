# 3. D1 manifold: model and parameters

<!-- begin nav -->
[← 2. Lattice-site motion](../../02_lattice_motion/README.md) · [3. D1 manifold](../README.md) · [All chapters](../../README.md#the-refinements-chapter-by-chapter) · [Index](../../INDEX.md) · [4. Single-laser tone generation →](../../04_eom_aom/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [Model](#model) · [Level scheme and transitions](#level-scheme-and-transitions) · [Parameters](#parameters) · [Clock-state light shifts and scattering](#clock-state-light-shifts-and-scattering)
<!-- end contents -->

## Model

Chapters 1 and 2 treat a closed Λ system. In the real atom, |2′,0⟩ decays to three further sublevels of 5S₁/₂, so two thirds of its decays leave the clock pair. The control and the probe drive every transition their polarizations allow, to both excited hyperfine levels, and atoms that leave the clock pair must be returned to it. This chapter replaces the Λ system with the sixteen sublevels of the D1 line, still without the magnetic field and the lattice Stark shifts, and adds two repumping tones. The dark resonance through |2′,0⟩ stays coherent. The other couplings are eliminated into light shifts and optical pumping ([Appendix C](APPENDIX.md#c-adiabatic-elimination-of-off-resonant-couplings)), and the other interference paths are deferred to chapters 6 and 7. The axial motion is that of the lattice site of chapter 2, and every atom is initially in |1,−1⟩ with a thermal distribution over its bound levels. The four tones, the control, the probe, an F = 1 repumper and an F = 2 repumper, are set independently.

The control (σ⁻, along +z) and the probe (σ⁺, along −z) of chapters 1 and 2 drive every transition of the D1 line that their polarizations allow, each at its own detuning. The control, for instance, drives |2,+1⟩ → |1′,0⟩ 817 MHz further from resonance than |2,+1⟩ → |2′,0⟩, and drives the transitions from the F = 1 ground sublevels 5.9 to 6.8 GHz below resonance. The F = 1 repumper (σ⁻, along +z) and the F = 2 repumper (σ⁺, along −z) are referenced to |1,+1⟩ → |1′,0⟩ and |2,−1⟩ → |1′,0⟩. On the transitions to F′ = 1 neither repumper excites a clock state: a σ⁻ tone cannot drive |1,−1⟩ to m′ = −2 within F′ = 1, nor a σ⁺ tone |2,+1⟩ to m′ = +2. Both drive the clock states through F′ = 2, about 817 MHz further from resonance (Table 3.4).

The dark resonance of the clock pair through |2′,0⟩ is treated as in chapters 1 and 2, coherently and with the recoil of every photon. Every other coupling is eliminated adiabatically: it shifts the ground sublevel and empties it at a rate set by its Rabi frequency and detuning, and the excited sublevel then decays to every ground sublevel with its branching ratio and emission pattern (Appendix C). The density matrix is kept block diagonal, with one block for the Λ system and one for each of the other six ground sublevels, each carrying its full motional density matrix ([Appendix D](APPENDIX.md#d-block-diagonal-density-matrix)). This requires every pair of tones other than the probe–control pair to stay away from two-photon resonance, and the model refuses settings at which such a pair comes within 5 MHz of it. The probe and the control are themselves two-photon resonant also through |1′,0⟩ and on a second Λ system, |1,0⟩–|2′,+1⟩–|2,+2⟩. This chapter treats these paths incoherently by construction, and chapters 6 and 7 add them.

## Level scheme and transitions

![The D1 manifold with the four tones at the optimum](../images/fig1_scheme.png)

*__Fig. 3.1. The D1 manifold with the four tones at the optimum.__ The optimum of [Table 3.5](OPTIMUM.md#optimum). (a) The control and the probe drive the clock Λ system through |2′,0⟩ (vermilion), whose dark state is the superposition of the shaded clock states, and every other transition allowed by their polarizations. The repumpers lie near the transitions to F′ = 1. The open circles mark the two-photon resonances of the probe and the control: on the clock Λ system through |2′,0⟩ and on the second Λ system through |2′,+1⟩, which this chapter treats incoherently. The stars mark the single-photon resonances of the F = 1 repumper on |1,0⟩ → |1′,−1⟩ and |1,+1⟩ → |1′,0⟩. Each tone has its own color, the same in every chapter, and the breaks of the frequency axis are visual cuts labeled with the intervals they remove. The gray figures next to the sublevels are their populations after 10 ms at the optimum. An excited sublevel outside the coherent Λ system holds the population that the adiabatically eliminated couplings drive into it. Table 3.2 lists every transition with its dipole factor, Rabi frequency, detuning and saturation parameter s, those beyond the drawn range included. (b to e) Each hyperfine level enlarged, with the energies relative to the level without field and trap light (dotted) on the scale at the right. Without field and trap light in this chapter, the sublevels lie on these levels, and the enlargement shows the virtual levels of the tones with the arrows that reach them, drawn with the slope they have in (a) and therefore steeper by the enlargement. The distances of the virtual levels from the sublevels are the detunings of Table 3.2, and a label at the edge of a panel names a virtual level that lies beyond the panel. <!--v:annotations-->Red marks what this chapter adds: (i) the 13 further sublevels and (ii) F′ = 1, where the probe and the control drive the clock states to |1′,0⟩, 817 MHz below |2′,0⟩: a second resonance, through which the dark state is no longer fully dark.<!--/v-->*

<!-- begin transitions -->
| arrow | tone | transition | dipole | Ω/2π (MHz) | D/2π (MHz) | s |
|---|---|---|---|---|---|---|
| a2 | control | \|2,−1⟩→\|2′,−2⟩ | 1/6 | 8.32 | +80.8 | 5.3 × 10⁻³ |
| b1 | control | \|2,0⟩→\|1′,−1⟩ | 1/12 | 5.88 | +897.5 | 2.1 × 10⁻⁵ |
| b2 | control | \|2,0⟩→\|2′,−1⟩ | 1/4 | 10.19 | +80.8 | 7.9 × 10⁻³ |
| c1 | control | \|2,+1⟩→\|1′,0⟩ | 1/4 | 10.19 | +897.5 | 6.4 × 10⁻⁵ |
| c2 | control | \|2,+1⟩→\|2′,0⟩ | 1/4 | 10.19 | +80.8 | 7.9 × 10⁻³ |
| d1 | control | \|2,+2⟩→\|1′,+1⟩ | 1/2 | 14.41 | +897.5 | 1.3 × 10⁻⁴ |
| d2 | control | \|2,+2⟩→\|2′,+1⟩ | 1/6 | 8.32 | +80.8 | 5.3 × 10⁻³ |
| e1 | probe | \|1,−1⟩→\|1′,0⟩ | 1/12 | 0.54 | +897.5 | 1.8 × 10⁻⁷ |
| e2 | probe | \|1,−1⟩→\|2′,0⟩ | 1/12 | 0.54 | +80.9 | 2.2 × 10⁻⁵ |
| f1 | probe | \|1,0⟩→\|1′,+1⟩ | 1/12 | 0.54 | +897.5 | 1.8 × 10⁻⁷ |
| f2 | probe | \|1,0⟩→\|2′,+1⟩ | 1/4 | 0.93 | +80.9 | 6.6 × 10⁻⁵ |
| g2 | probe | \|1,+1⟩→\|2′,+2⟩ | 1/2 | 1.31 | +80.9 | 1.3 × 10⁻⁴ |
| h2 | F = 1 repumper | \|1,−1⟩→\|2′,−2⟩ | 1/2 | 0.83 | −816.7 | 5.2 × 10⁻⁷ |
| i1 | F = 1 repumper | \|1,0⟩→\|1′,−1⟩ | 1/12 | 0.34 | +0.0 | 7.0 × 10⁻³ |
| i2 | F = 1 repumper | \|1,0⟩→\|2′,−1⟩ | 1/4 | 0.59 | −816.7 | 2.6 × 10⁻⁷ |
| j1 | F = 1 repumper | \|1,+1⟩→\|1′,0⟩ | 1/12 | 0.34 | +0.0 | 7.0 × 10⁻³ |
| j2 | F = 1 repumper | \|1,+1⟩→\|2′,0⟩ | 1/12 | 0.34 | −816.7 | 8.7 × 10⁻⁸ |
| k1 | F = 2 repumper | \|2,−2⟩→\|1′,−1⟩ | 1/2 | 1.00 | +10.0 | 4.6 × 10⁻³ |
| k2 | F = 2 repumper | \|2,−2⟩→\|2′,−1⟩ | 1/6 | 0.58 | −806.7 | 2.6 × 10⁻⁷ |
| l1 | F = 2 repumper | \|2,−1⟩→\|1′,0⟩ | 1/4 | 0.71 | +10.0 | 2.3 × 10⁻³ |
| l2 | F = 2 repumper | \|2,−1⟩→\|2′,0⟩ | 1/4 | 0.71 | −806.7 | 3.9 × 10⁻⁷ |
| m1 | F = 2 repumper | \|2,0⟩→\|1′,+1⟩ | 1/12 | 0.41 | +10.0 | 7.7 × 10⁻⁴ |
| m2 | F = 2 repumper | \|2,0⟩→\|2′,+1⟩ | 1/4 | 0.71 | −806.7 | 3.9 × 10⁻⁷ |
| n2 | F = 2 repumper | \|2,+1⟩→\|2′,+2⟩ | 1/6 | 0.58 | −806.7 | 2.6 × 10⁻⁷ |

<details>
<summary>The 24 transitions beyond the drawn range</summary>

| arrow | tone | transition | dipole | Ω/2π (MHz) | D/2π (MHz) | s |
|---|---|---|---|---|---|---|
| — | control | \|1,−1⟩→\|2′,−2⟩ | 1/2 | 14.41 | −6753.9 | 2.3 × 10⁻⁶ |
| — | control | \|1,0⟩→\|1′,−1⟩ | 1/12 | 5.88 | −5937.2 | 4.9 × 10⁻⁷ |
| — | control | \|1,0⟩→\|2′,−1⟩ | 1/4 | 10.19 | −6753.9 | 1.1 × 10⁻⁶ |
| — | control | \|1,+1⟩→\|1′,0⟩ | 1/12 | 5.88 | −5937.2 | 4.9 × 10⁻⁷ |
| — | control | \|1,+1⟩→\|2′,0⟩ | 1/12 | 5.88 | −6753.9 | 3.8 × 10⁻⁷ |
| — | probe | \|2,−2⟩→\|1′,−1⟩ | 1/2 | 1.31 | +7732.2 | 1.4 × 10⁻⁸ |
| — | probe | \|2,−2⟩→\|2′,−1⟩ | 1/6 | 0.76 | +6915.6 | 6.0 × 10⁻⁹ |
| — | probe | \|2,−1⟩→\|1′,0⟩ | 1/4 | 0.93 | +7732.2 | 7.2 × 10⁻⁹ |
| — | probe | \|2,−1⟩→\|2′,0⟩ | 1/4 | 0.93 | +6915.6 | 9.0 × 10⁻⁹ |
| — | probe | \|2,0⟩→\|1′,+1⟩ | 1/12 | 0.54 | +7732.2 | 2.4 × 10⁻⁹ |
| — | probe | \|2,0⟩→\|2′,+1⟩ | 1/4 | 0.93 | +6915.6 | 9.0 × 10⁻⁹ |
| — | probe | \|2,+1⟩→\|2′,+2⟩ | 1/6 | 0.76 | +6915.6 | 6.0 × 10⁻⁹ |
| — | F = 1 repumper | \|2,−1⟩→\|2′,−2⟩ | 1/6 | 0.48 | +6018.0 | 3.2 × 10⁻⁹ |
| — | F = 1 repumper | \|2,0⟩→\|1′,−1⟩ | 1/12 | 0.34 | +6834.7 | 1.2 × 10⁻⁹ |
| — | F = 1 repumper | \|2,0⟩→\|2′,−1⟩ | 1/4 | 0.59 | +6018.0 | 4.8 × 10⁻⁹ |
| — | F = 1 repumper | \|2,+1⟩→\|1′,0⟩ | 1/4 | 0.59 | +6834.7 | 3.7 × 10⁻⁹ |
| — | F = 1 repumper | \|2,+1⟩→\|2′,0⟩ | 1/4 | 0.59 | +6018.0 | 4.8 × 10⁻⁹ |
| — | F = 1 repumper | \|2,+2⟩→\|1′,+1⟩ | 1/2 | 0.83 | +6834.7 | 7.4 × 10⁻⁹ |
| — | F = 1 repumper | \|2,+2⟩→\|2′,+1⟩ | 1/6 | 0.48 | +6018.0 | 3.2 × 10⁻⁹ |
| — | F = 2 repumper | \|1,−1⟩→\|1′,0⟩ | 1/12 | 0.41 | −6824.7 | 1.8 × 10⁻⁹ |
| — | F = 2 repumper | \|1,−1⟩→\|2′,0⟩ | 1/12 | 0.41 | −7641.3 | 1.4 × 10⁻⁹ |
| — | F = 2 repumper | \|1,0⟩→\|1′,+1⟩ | 1/12 | 0.41 | −6824.7 | 1.8 × 10⁻⁹ |
| — | F = 2 repumper | \|1,0⟩→\|2′,+1⟩ | 1/4 | 0.71 | −7641.3 | 4.3 × 10⁻⁹ |
| — | F = 2 repumper | \|1,+1⟩→\|2′,+2⟩ | 1/2 | 1.00 | −7641.3 | 8.6 × 10⁻⁹ |

</details>

The arrow names the letter of Fig. 3.1 and the excited hyperfine level F′ that it reaches. A dash (—) marks the 24 transitions beyond the drawn range. D is the detuning of the tone from the transition, which this chapter takes without field and trap light. The dipole factor is the line strength |⟨e|er_q|g⟩|² between the eigenstates for the polarization of the tone, in units of |⟨J = 1/2‖er‖J′ = 1/2⟩|², and s = 2Ω²/(Γ² + 4D²) is the saturation parameter. The tones: control (+z, σ⁻), probe (−z, σ⁺), F = 1 repumper (+z, σ⁻) and F = 2 repumper (−z, σ⁺). δ/2π = +58.45 kHz is the detuning of e2 minus that of c2. δ/2π = +58.45 kHz is the detuning of f2 minus that of d2. The visual cuts of Fig. 3.1 remove the D1 frequency, 377.107 463 380(11) THz (794.978 851 156(23) nm in vacuum), and the ground hyperfine splitting, 6.834 682 610 904 290(90) GHz, the literature values with their uncertainties in the last digits [D. A. Steck, *Rubidium 87 D Line Data*, revision 2.3.4 (2025), Tables 4 and 5, from G. P. Barwood et al., Appl. Phys. B **53**, 142 (1991) and S. Bize et al., Europhys. Lett. **45**, 558 (1999)].
<!-- end transitions -->

*Table 3.2. The transitions of Fig. 3.1, under the tone that drives each: the letter of its arrow and the excited hyperfine level it reaches, its dipole factor, Rabi frequency, detuning and saturation parameter, and below them the transitions beyond the drawn range.*

## Parameters

<!-- begin parameters -->
| quantity | value | in this chapter |
|---|---|---|
| excited hyperfine interval | 816.66 MHz | the sixteen sublevels of the D1 line |
| repumping tones | F = 1 repumper σ⁻ along +z, F = 2 repumper σ⁺ along −z | return the atom to the clock pair, and their detunings and powers are settings |
| coherent Λ systems | the clock pair through \|2′,0⟩ | one block of the master equation, and every other coupling enters through its light shift and its scattering rate |
| paths through F′ = 1 | eliminated: the scattering of each ground sublevel through F′ = 1 added separately | no interference between the paths through F′ = 1 and F′ = 2 |
<!-- end parameters -->

*Table 3.3. The parameters that this chapter adds or changes. Every other parameter keeps its value from the previous chapters, beginning with [Table 1.2](../../01_three_level/details/MODEL.md#parameters).*

## Clock-state light shifts and scattering

The eliminated couplings shift the two clock states by different amounts, <!--v:shift_g1-->−7.8<!--/v--> kHz for |1,−1⟩ and <!--v:shift_g2-->+28.8<!--/v--> kHz for |2,+1⟩ at the optimum, which moves the two-photon resonance by <!--v:shift_ratio-->1.62<!--/v--> times the width of the narrow resonance, γ₊/2π = <!--v:width-->22.63<!--/v--> kHz. The settings are therefore expressed through the two-photon detuning between the light-shifted clock states, δ_eff/2π = <!--v:delta_eff-->+21.8<!--/v--> kHz, from which the offset ε of the narrow resonance from the red sideband is counted, δ₊ = ω_z + δ_eff + ε ([Appendix E](APPENDIX.md#e-optimum-search)). The probe itself is detuned from the control by δ/2π = <!--v:delta-->+58.4<!--/v--> kHz. The same couplings empty the clock states and thereby destroy the dark state (Table 3.4).

<!-- begin processes -->
| tone | light shift of \\|1,−1⟩/2π (kHz) | light shift of \\|2,+1⟩/2π (kHz) | rate out of \\|1,−1⟩ (s⁻¹) | rate out of \\|2,+1⟩ (s⁻¹) |
|---|---|---|---|---|
| control | −7.68 | +28.90 | 4.1 × 10¹ | 1.2 × 10³ |
| probe | +0.08 | +0.02 | 3.2 | 1.1 × 10⁻¹ |
| F = 1 repumper | −0.21 | +0.03 | 9.4 | 1.5 × 10⁻¹ |
| F = 2 repumper | −0.01 | −0.10 | 5.8 × 10⁻² | 4.6 |
<!-- end processes -->

*Table 3.4. The light shift and the rate at which each tone empties each clock state, through the couplings eliminated from the coherent block, at the optimum.*

The main cost of the manifold is this off-resonant scattering of the dark state: the <!--v:dominant-->control<!--/v--> scatters photons from |1,−1⟩ at <!--v:rate_dominant-->4.1 × 10¹<!--/v--> s⁻¹, out of <!--v:rate_g1-->5.4 × 10¹<!--/v--> s⁻¹ in total, and these photons heat the motion ([discussion](OPTIMUM.md#discussion)). After 10 ms a fraction <!--v:outside-->2.3 × 10⁻³<!--/v--> of the atoms lies outside the clock pair, mostly in <!--v:outside_1-->|2,−2⟩<!--/v--> (<!--v:outside_1_pop-->1.3 × 10⁻³<!--/v-->) and <!--v:outside_2-->|2,−1⟩<!--/v--> (<!--v:outside_2_pop-->5.1 × 10⁻⁴<!--/v-->).
