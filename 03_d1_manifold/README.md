# 3. D1 manifold

<!-- begin nav -->
[← 2. Lattice-site motion](../02_lattice_motion/README.md) · [All chapters](../README.md#the-refinements-chapter-by-chapter) · [Index](../INDEX.md) · [4. Single-laser tone generation →](../04_eom_aom/README.md)
<!-- end nav -->

Chapters 1 and 2 treat a closed Λ system, while |2′,0⟩ decays to three further sublevels of 5S₁/₂, so that two thirds of its decays leave the clock pair. This chapter replaces the Λ system with the sixteen sublevels of the D1 line, without field and trap light, and adds two repumping tones, which return the atoms to the clock pair. The dark resonance through |2′,0⟩ stays coherent, and every other coupling enters through its light shift and scattering rate. Re-optimizing the four tones gains most through the repumpers, and the off-resonant scattering of the dark state, mostly by the <!--v:dominant-->control<!--/v-->, heats the motion (Table 3.1).

<!-- begin result -->
With the settings optimized for the initial temperature of 200/30 µK (radial/axial), the mean axial occupation ⟨n⟩ falls from 1.680 to 1.7 × 10⁻³ in 10 ms, and 99.9 percent of the atoms end in the axial ground level. The refinement of this chapter alone, at the settings of the optimum of chapter 2, raises ⟨n⟩ after 10 ms by a factor of 4.3, from 8.3 × 10⁻⁴ to 3.6 × 10⁻³, and re-optimizing the settings brings it to 1.7 × 10⁻³ (Table 3.1).
<!-- end result -->

<!-- begin summary -->
| | chapter 2 | chapter 3 |
|---|---|---|
| ⟨n⟩ after 10 ms, model of chapter 2 | 8.3 × 10⁻⁴ | — |
| ⟨n⟩ after 10 ms, model of chapter 3 | 3.6 × 10⁻³ | 1.7 × 10⁻³ |
| detuning of the control Δ/2π | 104.1 MHz | 80.8 MHz |
| two-photon detuning of the tones δ/2π | +25.8 kHz | +58.4 kHz |
| control: Ω_c/2π, power | 11.61 MHz, 0.28 µW | 10.19 MHz, 0.22 µW |
| probe: Ω_p/2π, power | 0.519 MHz, 1.68 nW | 0.537 MHz, 1.80 nW |
| F = 1 repumper: detuning from \|1,+1⟩ → \|1′,0⟩, Ω/2π, power | — | +0.00 MHz, 0.340 MHz, 0.72 nW |
| F = 2 repumper: detuning from \|2,−1⟩ → \|1′,0⟩, Ω/2π, power | — | +10.00 MHz, 0.708 MHz, 1.05 nW |
<!-- end summary -->

*Table 3.1. The optima of chapters 2 and 3 for the initial temperature of <!--v:T_radial-->200<!--/v-->/<!--v:T_axial-->30<!--/v--> µK (radial/axial), with every atom initially in |F = 1, m_F = −1⟩.*

<!-- begin contents -->
**Contents:** [Model and parameters](#model-and-parameters) · [Optimum, tolerances and initial temperatures](#optimum-tolerances-and-initial-temperatures) · [Fano profile](#fano-profile) · [Clock-state light shifts and scattering](#clock-state-light-shifts-and-scattering) · [The optimum against the initial temperature](#the-optimum-against-the-initial-temperature)
<!-- end contents -->

## Model and parameters

### Model

The control and the probe drive every transition their polarizations allow, to both excited hyperfine levels, and atoms that leave the clock pair must be returned to it. This chapter replaces the Λ system with the sixteen sublevels of the D1 line, still without the magnetic field and the lattice Stark shifts, and adds two repumping tones. The dark resonance through |2′,0⟩ stays coherent. The other couplings are eliminated into light shifts and optical pumping ([Appendix C](APPENDIX.md#c-adiabatic-elimination-of-off-resonant-couplings)), and the other interference paths are deferred to chapters 6 and 7. The axial motion is that of the lattice site of chapter 2, and every atom is initially in |1,−1⟩ with a thermal distribution over its bound levels. The four tones, the control, the probe, an F = 1 repumper and an F = 2 repumper, are set independently.

The control (σ⁻, along +z) and the probe (σ⁺, along −z) of chapters 1 and 2 drive every transition of the D1 line that their polarizations allow, each at its own detuning. The control, for instance, drives |2,+1⟩ → |1′,0⟩ 817 MHz further from resonance than |2,+1⟩ → |2′,0⟩, and drives the transitions from the F = 1 ground sublevels 5.9 to 6.8 GHz below resonance. The F = 1 repumper (σ⁻, along +z) and the F = 2 repumper (σ⁺, along −z) are referenced to |1,+1⟩ → |1′,0⟩ and |2,−1⟩ → |1′,0⟩. On the transitions to F′ = 1 neither repumper excites a clock state: a σ⁻ tone cannot drive |1,−1⟩ to m′ = −2 within F′ = 1, nor a σ⁺ tone |2,+1⟩ to m′ = +2. Both drive the clock states through F′ = 2, about 817 MHz further from resonance (Table 3.4).

The dark resonance of the clock pair through |2′,0⟩ is treated as in chapters 1 and 2, coherently and with the recoil of every photon. Every other coupling is eliminated adiabatically: it shifts the ground sublevel and empties it at a rate set by its Rabi frequency and detuning, and the excited sublevel then decays to every ground sublevel with its branching ratio and emission pattern (Appendix C). The density matrix is kept block diagonal, with one block for the Λ system and one for each of the other six ground sublevels, each carrying its full motional density matrix ([Appendix D](APPENDIX.md#d-block-diagonal-density-matrix)). This requires every pair of tones other than the probe–control pair to stay away from two-photon resonance, and the model refuses settings at which such a pair comes within 5 MHz of it. The probe and the control are themselves two-photon resonant also through |1′,0⟩ and on a second Λ system, |1,0⟩–|2′,+1⟩–|2,+2⟩. This chapter treats these paths incoherently by construction, and chapters 6 and 7 add them.

### Level scheme and transitions

![The D1 manifold with the four tones at the optimum](images/fig1_scheme.png)

*__Fig. 3.1. The D1 manifold with the four tones at the optimum.__ The optimum of [Table 3.4](#optimum). (a) The control and the probe drive the clock Λ system through |2′,0⟩ (vermilion), whose dark state is the superposition of the shaded clock states, and every other transition allowed by their polarizations. The repumpers lie near the transitions to F′ = 1. The open circles mark the two-photon resonances of the probe and the control: on the clock Λ system through |2′,0⟩ and on the second Λ system through |2′,+1⟩, which this chapter treats incoherently. The stars mark the single-photon resonances of the F = 1 repumper on |1,0⟩ → |1′,−1⟩ and |1,+1⟩ → |1′,0⟩. Each tone has its own color, the same in every chapter, and the breaks of the frequency axis are visual cuts labeled with the intervals they remove. The gray figures next to the sublevels are their populations after 10 ms at the optimum. An excited sublevel outside the coherent Λ system holds the population that the adiabatically eliminated couplings drive into it. Table 3.2 lists every transition with its dipole factor, Rabi frequency, detuning and saturation parameter s, the couplings to the other ground hyperfine level included. Each tone also drives the other ground hyperfine level, about 6.8 GHz from resonance: the arrows of these couplings end in the bands beyond the cuts above and below 5P₁/₂. (b to e) Each hyperfine level enlarged, with the energies relative to the level without field and trap light (dotted) on the scale at the right. Without field and trap light in this chapter, the sublevels lie on these levels, and the enlargement shows the virtual levels of the tones with the arrows that reach them, drawn with the slope they have in (a) and therefore steeper by the enlargement. The distances of the virtual levels from the sublevels are the detunings of Table 3.2, and a label at the edge of a panel names a virtual level that lies beyond the panel. <!--v:annotations-->Red marks what this chapter adds: (i) the 13 further sublevels and (ii) F′ = 1, where the probe and the control drive the clock states to |1′,0⟩, 817 MHz below |2′,0⟩: a second resonance, through which the dark state is no longer fully dark.<!--/v-->*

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
| w2 | control | \|1,−1⟩→\|2′,−2⟩ | 1/2 | 14.41 | −6753.9 | 2.3 × 10⁻⁶ |
| x1 | control | \|1,0⟩→\|1′,−1⟩ | 1/12 | 5.88 | −5937.2 | 4.9 × 10⁻⁷ |
| x2 | control | \|1,0⟩→\|2′,−1⟩ | 1/4 | 10.19 | −6753.9 | 1.1 × 10⁻⁶ |
| y1 | control | \|1,+1⟩→\|1′,0⟩ | 1/12 | 5.88 | −5937.2 | 4.9 × 10⁻⁷ |
| y2 | control | \|1,+1⟩→\|2′,0⟩ | 1/12 | 5.88 | −6753.9 | 3.8 × 10⁻⁷ |
| e1 | probe | \|1,−1⟩→\|1′,0⟩ | 1/12 | 0.54 | +897.5 | 1.8 × 10⁻⁷ |
| e2 | probe | \|1,−1⟩→\|2′,0⟩ | 1/12 | 0.54 | +80.9 | 2.2 × 10⁻⁵ |
| f1 | probe | \|1,0⟩→\|1′,+1⟩ | 1/12 | 0.54 | +897.5 | 1.8 × 10⁻⁷ |
| f2 | probe | \|1,0⟩→\|2′,+1⟩ | 1/4 | 0.93 | +80.9 | 6.6 × 10⁻⁵ |
| g2 | probe | \|1,+1⟩→\|2′,+2⟩ | 1/2 | 1.31 | +80.9 | 1.3 × 10⁻⁴ |
| o1 | probe | \|2,−2⟩→\|1′,−1⟩ | 1/2 | 1.31 | +7732.2 | 1.4 × 10⁻⁸ |
| o2 | probe | \|2,−2⟩→\|2′,−1⟩ | 1/6 | 0.76 | +6915.6 | 6.0 × 10⁻⁹ |
| p1 | probe | \|2,−1⟩→\|1′,0⟩ | 1/4 | 0.93 | +7732.2 | 7.2 × 10⁻⁹ |
| p2 | probe | \|2,−1⟩→\|2′,0⟩ | 1/4 | 0.93 | +6915.6 | 9.0 × 10⁻⁹ |
| q1 | probe | \|2,0⟩→\|1′,+1⟩ | 1/12 | 0.54 | +7732.2 | 2.4 × 10⁻⁹ |
| q2 | probe | \|2,0⟩→\|2′,+1⟩ | 1/4 | 0.93 | +6915.6 | 9.0 × 10⁻⁹ |
| r2 | probe | \|2,+1⟩→\|2′,+2⟩ | 1/6 | 0.76 | +6915.6 | 6.0 × 10⁻⁹ |
| h2 | F = 1 repumper | \|1,−1⟩→\|2′,−2⟩ | 1/2 | 0.83 | −816.7 | 5.2 × 10⁻⁷ |
| i1 | F = 1 repumper | \|1,0⟩→\|1′,−1⟩ | 1/12 | 0.34 | +0.0 | 7.0 × 10⁻³ |
| i2 | F = 1 repumper | \|1,0⟩→\|2′,−1⟩ | 1/4 | 0.59 | −816.7 | 2.6 × 10⁻⁷ |
| j1 | F = 1 repumper | \|1,+1⟩→\|1′,0⟩ | 1/12 | 0.34 | +0.0 | 7.0 × 10⁻³ |
| j2 | F = 1 repumper | \|1,+1⟩→\|2′,0⟩ | 1/12 | 0.34 | −816.7 | 8.7 × 10⁻⁸ |
| s2 | F = 1 repumper | \|2,−1⟩→\|2′,−2⟩ | 1/6 | 0.48 | +6018.0 | 3.2 × 10⁻⁹ |
| t1 | F = 1 repumper | \|2,0⟩→\|1′,−1⟩ | 1/12 | 0.34 | +6834.7 | 1.2 × 10⁻⁹ |
| t2 | F = 1 repumper | \|2,0⟩→\|2′,−1⟩ | 1/4 | 0.59 | +6018.0 | 4.8 × 10⁻⁹ |
| u1 | F = 1 repumper | \|2,+1⟩→\|1′,0⟩ | 1/4 | 0.59 | +6834.7 | 3.7 × 10⁻⁹ |
| u2 | F = 1 repumper | \|2,+1⟩→\|2′,0⟩ | 1/4 | 0.59 | +6018.0 | 4.8 × 10⁻⁹ |
| v1 | F = 1 repumper | \|2,+2⟩→\|1′,+1⟩ | 1/2 | 0.83 | +6834.7 | 7.4 × 10⁻⁹ |
| v2 | F = 1 repumper | \|2,+2⟩→\|2′,+1⟩ | 1/6 | 0.48 | +6018.0 | 3.2 × 10⁻⁹ |
| k1 | F = 2 repumper | \|2,−2⟩→\|1′,−1⟩ | 1/2 | 1.00 | +10.0 | 4.6 × 10⁻³ |
| k2 | F = 2 repumper | \|2,−2⟩→\|2′,−1⟩ | 1/6 | 0.58 | −806.7 | 2.6 × 10⁻⁷ |
| l1 | F = 2 repumper | \|2,−1⟩→\|1′,0⟩ | 1/4 | 0.71 | +10.0 | 2.3 × 10⁻³ |
| l2 | F = 2 repumper | \|2,−1⟩→\|2′,0⟩ | 1/4 | 0.71 | −806.7 | 3.9 × 10⁻⁷ |
| m1 | F = 2 repumper | \|2,0⟩→\|1′,+1⟩ | 1/12 | 0.41 | +10.0 | 7.7 × 10⁻⁴ |
| m2 | F = 2 repumper | \|2,0⟩→\|2′,+1⟩ | 1/4 | 0.71 | −806.7 | 3.9 × 10⁻⁷ |
| n2 | F = 2 repumper | \|2,+1⟩→\|2′,+2⟩ | 1/6 | 0.58 | −806.7 | 2.6 × 10⁻⁷ |
| z1 | F = 2 repumper | \|1,−1⟩→\|1′,0⟩ | 1/12 | 0.41 | −6824.7 | 1.8 × 10⁻⁹ |
| z2 | F = 2 repumper | \|1,−1⟩→\|2′,0⟩ | 1/12 | 0.41 | −7641.3 | 1.4 × 10⁻⁹ |
| aa1 | F = 2 repumper | \|1,0⟩→\|1′,+1⟩ | 1/12 | 0.41 | −6824.7 | 1.8 × 10⁻⁹ |
| aa2 | F = 2 repumper | \|1,0⟩→\|2′,+1⟩ | 1/4 | 0.71 | −7641.3 | 4.3 × 10⁻⁹ |
| ab2 | F = 2 repumper | \|1,+1⟩→\|2′,+2⟩ | 1/2 | 1.00 | −7641.3 | 8.6 × 10⁻⁹ |

The arrow names the letter of Fig. 3.1 and the excited hyperfine level F′ that it reaches. D is the detuning of the tone from the transition, which this chapter takes without field and trap light. The dipole factor is the line strength |⟨e|er_q|g⟩|² between the eigenstates for the polarization of the tone, in units of |⟨J = 1/2‖er‖J′ = 1/2⟩|², and s = 2Ω²/(Γ² + 4D²) is the saturation parameter. The tones: control (+z, σ⁻), probe (−z, σ⁺), F = 1 repumper (+z, σ⁻) and F = 2 repumper (−z, σ⁺). δ/2π = +58.45 kHz is the detuning of e2 minus that of c2. δ/2π = +58.45 kHz is the detuning of f2 minus that of d2. The visual cuts of Fig. 3.1 remove the D1 frequency, 377.107 463 380(11) THz (794.978 851 156(23) nm in vacuum), and the ground hyperfine splitting, 6.834 682 610 904 290(90) GHz, the literature values with their uncertainties in the last digits [D. A. Steck, *Rubidium 87 D Line Data*, revision 2.3.4 (2025), Tables 4 and 5, from G. P. Barwood et al., Appl. Phys. B **53**, 142 (1991) and S. Bize et al., Europhys. Lett. **45**, 558 (1999)].
<!-- end transitions -->

*Table 3.2. The transitions of Fig. 3.1, under the tone that drives each: the letter of its arrow and the excited hyperfine level it reaches, its dipole factor, Rabi frequency, detuning and saturation parameter, the couplings 6 to 9 GHz from resonance to the other ground hyperfine level included.*

### Parameters

<!-- begin parameters -->
| quantity | value | in this chapter |
|---|---|---|
| excited hyperfine interval | 816.66 MHz | the sixteen sublevels of the D1 line |
| repumping tones | F = 1 repumper σ⁻ along +z, F = 2 repumper σ⁺ along −z | return the atom to the clock pair, and their detunings and powers are settings |
| coherent Λ systems | the clock pair through \|2′,0⟩ | one block of the master equation, and every other coupling enters through its light shift and its scattering rate |
| paths through F′ = 1 | eliminated: the scattering of each ground sublevel through F′ = 1 added separately | no interference between the paths through F′ = 1 and F′ = 2 |
<!-- end parameters -->

*Table 3.3. The parameters that this chapter adds or changes. Every other parameter keeps its value from the previous chapters, beginning with [Table 1.2](../01_three_level/README.md#parameters).*

## Optimum, tolerances and initial temperatures

### Optimum

<!-- begin optimum -->
| setting | value |
|---|---|
| initial internal state | \|F = 1, m_F = −1⟩, every other sublevel empty |
| initial temperature, radial and axial, and initial ⟨n⟩ | 200 µK, 30 µK, 1.680 |
| detuning of the control Δ/2π | 80.8 MHz |
| two-photon detuning of the tones δ/2π, and between the light-shifted clock states δ_eff/2π | +58.4 kHz, +21.8 kHz |
| control: Ω_c/2π, power | 10.19 MHz, 0.22 µW |
| probe: Ω_p/2π, power | 0.537 MHz, 1.80 nW |
| probe ratio Ω_p/Ω_c | 0.0527 |
| Ω²/[4ω_z(Δ + ω_z)] with Ω² = Ω_c² + Ω_p², which is 1 where the light shift δ₊ of the narrow dressed state of the three-level atom equals ω_z | 1.06 |
| F = 1 repumper: detuning from \|1,+1⟩ → \|1′,0⟩, Ω/2π, power | +0.00 MHz, 0.340 MHz, 0.72 nW |
| F = 2 repumper: detuning from \|2,−1⟩ → \|1′,0⟩, Ω/2π, power | +10.00 MHz, 0.708 MHz, 1.05 nW |
| magnetic field along the fiber axis B | none |
| ⟨n⟩ after 10 ms | 1.7 × 10⁻³ |
| population outside the axial ground level after 10 ms, 1 − P₀ | 1.3 × 10⁻³ |
| stationary ⟨n⟩ | 1.6 × 10⁻³ |
<!-- end optimum -->

*Table 3.4. The optimum with the sixteen sublevels and four independent tones, for the initial temperature of 200/30 µK. The powers are those of guided LP01 beams with the stated Rabi frequencies on the axis.*

### Map

![Optimization maps](images/fig2_map.png)

*__Fig. 3.2. Optimization maps.__ ⟨n⟩ after 10 ms (a) and in the stationary state (b) on a grid of 7 × 7 detunings and probe ratios around the optimum (star), with ε, δ_eff and the repumpers held, so that the powers follow the detuning. White lines are contours.*

### Comparison with chapter 2, and tolerances

The optimum of chapter 2, completed by the repumpers at which the search of [Appendix E](APPENDIX.md#e-optimum-search) begins, gives ⟨n⟩ after 10 ms = <!--v:n10_previous_config-->3.6 × 10⁻³<!--/v--> in this model, against <!--v:n10_prev-->8.3 × 10⁻⁴<!--/v--> in the model of chapter 2 (Fig. 3.3a). Most of the factor of <!--v:gain-->2.1<!--/v--> that re-optimizing gains comes from the repumpers: the settings of chapter 2 with the optimum repumpers already give <!--v:prev_reps-->2.02 × 10⁻³<!--/v-->. The optimum moves from Δ/2π = <!--v:Delta_prev-->104.1<!--/v--> MHz and Ω_p/Ω_c = <!--v:ratio_prev-->0.0447<!--/v--> in chapter 2 to Δ/2π = <!--v:Delta-->80.8<!--/v--> MHz and Ω_p/Ω_c = <!--v:ratio-->0.0527<!--/v-->, with the F = 1 repumper <!--v:rep1-->+0.0<!--/v--> MHz from its reference transition at Ω/2π = <!--v:rep1_rabi-->0.340<!--/v--> MHz, and the F = 2 repumper <!--v:rep2-->+10.0<!--/v--> MHz from its reference transition at Ω/2π = <!--v:rep2_rabi-->0.708<!--/v--> MHz, and it brings ⟨n⟩ after 10 ms to <!--v:n10-->1.7 × 10⁻³<!--/v-->, <!--v:factor-->2.0<!--/v--> times the value of chapter 2. A common change of the powers of the control and the probe by <!--v:power_step-->1.6<!--/v--> percent raises ⟨n⟩ after 10 ms by <!--v:power_tol-->8.7<!--/v--> percent, against <!--v:power_tol_prev-->10.7<!--/v--> percent in chapter 2, and over ±<!--v:delta_span-->12<!--/v--> kHz around the optimum in δ_eff it rises by at most <!--v:delta_flat-->2<!--/v--> percent (Fig. 3.3b, c). Along the scan in the two-photon detuning the other coordinates of the search, ε among them, are held, so that the optical powers change with δ_eff. It is not a scan at fixed laboratory powers ([Known limitations](../docs/LIMITATIONS.md)).

![Cooling at the optimum and its tolerances](images/fig3_optimum.png)

*__Fig. 3.3. Cooling at the optimum and its tolerances.__ (a) ⟨n⟩ against time from 200/30 µK, at the optimum, and at the optimum of chapter 2 in its own model and in the model of this chapter. (b, c) ⟨n⟩ after 10 ms and in the stationary state against a common change of the powers of the control and the probe, and against the two-photon detuning between the light-shifted clock states, around the optimum.*

### Cooling dynamics from 100/15, 200/30 and 400/60 µK

![Cooling dynamics from each initial temperature](images/fig4_dynamics.png)

*__Fig. 3.4. Cooling dynamics from 100/15, 200/30 and 400/60 µK.__ (a) ⟨n⟩ against time from each initial temperature, at its own optimum. (b) The populations P_n of the axial levels from 200/30 µK at its optimum, at 0, 0.3, 1, 3 and 10 ms. The levels above the lowest few keep populations of order 10⁻⁷, the remainder of the thermal tail, and the small rise at the highest kept level results from truncating the motion at that level, whose weight the [validation](VALIDATION.md) bounds.*

### Discussion

The sixteen sublevels of the D1 line raise ⟨n⟩ after 10 ms by a factor of <!--v:factor-->2.0<!--/v--> for the initial temperature of 200/30 µK, through two effects. In the Λ system of chapter 2 at the same detuning, Rabi frequencies and two-photon detuning δ_eff, the stationary ⟨n⟩ is <!--v:lambda_nss-->9.7 × 10⁻⁴<!--/v-->, already <!--v:lambda_above-->3.1<!--/v--> times the limit (Γ/4Δ)² = <!--v:floor-->3.2 × 10⁻⁴<!--/v--> at this smaller detuning. The manifold adds the off-resonant couplings of the control and the probe to the other transitions, which scatter photons from the dark state ([Fig. 3.6](#clock-state-light-shifts-and-scattering)), mostly the control on |1,−1⟩ → |2′,−2⟩, <!--v:dominant_D-->6.75<!--/v--> GHz below that transition. Half of these events return the atom to |1,−1⟩ with the recoil of two photons. The other half leave it in |2,−2⟩ or |2,−1⟩, from which the repumpers return it after further photons. This heating raises the stationary ⟨n⟩ by a further factor of <!--v:scatter_factor-->1.60<!--/v-->, to <!--v:nss-->1.6 × 10⁻³<!--/v-->, and after 10 ms ⟨n⟩ is within <!--v:close-->7<!--/v--> percent of it.

The repumpers carry most of the re-optimization gain, while their detunings matter little where the search left them, the F = 1 repumper on its reference transition and the F = 2 repumper <!--v:rep2-->+10.0<!--/v--> MHz from its own. In the last iterations of the search, no change of either detuning by <!--v:rep_step-->1.25<!--/v--> MHz lowered ⟨n⟩ after 10 ms by more than 10⁻⁴ of itself. The two repumpers then lie <!--v:secular-->10<!--/v--> MHz from their common two-photon resonance, where the model admits no less than 5 MHz.

Two approximations of this chapter are tested at the optimum ([validation](VALIDATION.md#model-approximations)): every pair of tones treated incoherently stays at least <!--v:secular-->10<!--/v--> MHz from two-photon resonance, and the interference through |1′,0⟩, which chapter 7 adds, changes ⟨n⟩ after 10 ms by <!--v:f1_change-->+19<!--/v--> percent. The second Λ system is not tested here. Chapter 5 detunes it with the magnetic field, and chapter 6 adds its dark resonance.

## Fano profile

<!-- begin fano_text -->
![Fano profile of the dark state at the optimum](images/fig5_fano.png)

*__Fig. 3.5. The Fano profile of the dark state at the optimum, built from its resonances.__ The probe, at the offset ν from its frequency at the optimum, excites the atom through each dressed state with the amplitude A_j(ν) = r_j/(ν − λ_j) (Eq. 2 of [`core/spectrum.py`](../core/spectrum.py)). The amplitudes add to A(ν), and the excitation rate is S(ν) = −2 Im A(ν). (a) Modulus of the amplitude of each resonance and of their sum over the whole spectrum, in units of S₀/2, with S₀ = Ω_p²/Γ the peak rate of the probe transition alone (dotted). The shaded band is the range of (c) to (e). (b) Their phases, those of the response −A_j, which turn by π across each resonance. (c, d) The same around the carrier and the motional sidebands, on a modulus scale that shows the cancellation at the carrier. (e) The spectrum S(ν)/S₀ there, on a logarithmic scale, with its values at the carrier (ν = 0), at the red sideband (ν = +(E₁ − E₀)/ħ, which cools) and at the blue sideband (ν = −(E₁ − E₀)/ħ, which heats). The arrow marks the full width at half maximum of the narrow peak.*

The broad resonance (mostly |2′,0⟩) is the probe transition, shifted by the control. The narrow one (mostly |2,+1⟩) is the F = 2 sublevel of the Λ system, which the control mixes with the excited state. The probe drives all of them from the same state and back, so their amplitudes add before the rate is taken, as those of two resonances do in a Fano profile (a, b). Below the narrow resonance its amplitude and that of the broad one have nearly opposite phases (d). Where their moduli are equal they cancel (c): the atom is dark, and the probe does not excite the carrier. Above the narrow resonance its phase has turned by π, the amplitudes add, and the narrow peak appears. The best cancellation lies at ν/2π = −21.8 kHz, where the moduli are in the ratio 1.000 and the phases 1.000 π apart, and 2|A|/S₀ falls to 1.0 × 10⁻⁵.

The narrow peak lies −1.4 kHz from the red sideband at +299.2 kHz and is γ/2π = 22.7 kHz wide (full width at half maximum), 3.9 × 10⁻³ Γ. The red sideband is excited 3.5 × 10³ times as strongly as the blue one (e).
<!-- end fano_text -->

## Clock-state light shifts and scattering

The eliminated couplings shift the two clock states by different amounts, <!--v:shift_g1-->−7.8<!--/v--> kHz for |1,−1⟩ and <!--v:shift_g2-->+28.8<!--/v--> kHz for |2,+1⟩ at the optimum (Fig. 3.6a), which moves the two-photon resonance by <!--v:shift_ratio-->1.62<!--/v--> times the width of the narrow resonance, γ₊/2π = <!--v:width-->22.63<!--/v--> kHz. The settings are therefore expressed through the two-photon detuning between the light-shifted clock states, δ_eff/2π = <!--v:delta_eff-->+21.8<!--/v--> kHz, from which the offset ε of the narrow resonance from the red sideband is counted, δ₊ = ω_z + δ_eff + ε ([Appendix E](APPENDIX.md#e-optimum-search)). The probe itself is detuned from the control by δ/2π = <!--v:delta-->+58.4<!--/v--> kHz. The same couplings empty the clock states and thereby destroy the dark state (Fig. 3.6b).

<!-- begin processes_text -->
![Light shifts and scattering of the clock states](images/fig6_shifts.png)

*__Fig. 3.6. Light shifts and scattering of the clock states by each tone.__ At the optimum, through the couplings that the master equation eliminates. (a) The light shift of |1,−1⟩ (filled) and of |2,+1⟩ (hatched) by each tone and by the four together, and (b) the rate at which each tone excites them, on a logarithmic scale. Every tone also drives the clock state of the other ground hyperfine level, 6 to 9 GHz from resonance: these couplings shift |1,−1⟩ by −7.69 kHz, through the control and the F = 2 repumper, and |2,+1⟩ by +0.05 kHz, through the probe and the F = 1 repumper.*
<!-- end processes_text -->

The main cost of the manifold is this off-resonant scattering of the dark state: the <!--v:dominant-->control<!--/v--> scatters photons from |1,−1⟩ at <!--v:rate_dominant-->4.1 × 10¹<!--/v--> s⁻¹, out of <!--v:rate_g1-->5.4 × 10¹<!--/v--> s⁻¹ in total, and these photons heat the motion ([discussion](#discussion)). After 10 ms a fraction <!--v:outside-->2.3 × 10⁻³<!--/v--> of the atoms lies outside the clock pair, mostly in <!--v:outside_1-->|2,−2⟩<!--/v--> (<!--v:outside_1_pop-->1.3 × 10⁻³<!--/v-->) and <!--v:outside_2-->|2,−1⟩<!--/v--> (<!--v:outside_2_pop-->5.1 × 10⁻⁴<!--/v-->).

## The optimum against the initial temperature

<!-- begin starts_text -->
![The optimum against the initial temperature](images/fig7_starts.png)

*__Fig. 3.7. The optimum against the initial temperature.__ The optimum of each initial temperature, radial/axial, found by its own search. (a) The initial ⟨n⟩. (b) ⟨n⟩ after 10 ms and in the stationary state, and after 10 ms at the settings of the optimum for 200/30 µK (squares). (c) The fraction of atoms lost in 10 ms, with an upper bound where it lies below the resolution of the master equation. (d to i) The detuning Δ/2π of the control, its Rabi frequency Ω_c/2π, the probe ratio Ω_p/Ω_c, the width γ₊/2π of the narrow dressed state, the two-photon detuning δ_eff/2π between the light-shifted clock states and the Rabi frequencies Ω/2π of the F = 1 repumper (triangles) and of the F = 2 repumper (squares). The F = 1 and F = 2 repumpers lie +0.0 and +10.0 MHz from their reference transitions at every initial temperature.*
<!-- end starts_text -->

At its own optimum the narrow resonance is γ₊/2π = <!--v:width_colder-->18.57<!--/v--> kHz wide for the cloud at 100/15 µK and <!--v:width_hotter-->28.67<!--/v--> kHz for that at 400/60 µK, against <!--v:width-->22.63<!--/v--> kHz at 200/30 µK (Fig. 3.7g). After 10 ms the cloud at 100/15 µK reaches ⟨n⟩ = <!--v:n10_colder-->1.4 × 10⁻³<!--/v--> and that at 400/60 µK <!--v:n10_hotter-->2.3 × 10⁻³<!--/v--> (Fig. 3.7b). At the settings of the optimum for 200/30 µK the two clouds would reach <!--v:at_default_colder-->1.56 × 10⁻³<!--/v--> and <!--v:at_default_hotter-->1.30 × 10⁻²<!--/v-->, so re-optimizing for the initial temperature lowers ⟨n⟩ after 10 ms by a factor of <!--v:gain_colder-->1.09<!--/v--> at 100/15 µK and <!--v:gain_hotter-->5.8<!--/v--> at 400/60 µK. Compared with chapter 2, the cloud at 100/15 µK loses the most: its ⟨n⟩ after 10 ms rises by a factor of <!--v:factor_colder-->6.3<!--/v--> and lies within <!--v:close_colder-->1<!--/v--> percent of its stationary value, so the scattering out of the dark state, not the initial temperature, sets the result. The cloud at 400/60 µK loses a factor of <!--v:factor_hotter-->1.33<!--/v-->. ⟨n⟩ after 10 ms depends only weakly on the two-photon detuning, which the search therefore determines only to about ten kilohertz (Fig. 3.7h).

[Chapter 4](../04_eom_aom/README.md) derives the four tones from one laser, which ties their frequencies and powers together.

The derivations behind this chapter are in its [appendix](APPENDIX.md), and its numerical checks in its [validation](VALIDATION.md).
