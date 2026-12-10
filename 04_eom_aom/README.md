# 4. Single-laser tone generation

<!-- begin nav -->
[← 3. D1 manifold](../03_d1_manifold/README.md) · [All chapters](../README.md#the-refinements-chapter-by-chapter) · [Index](../INDEX.md) · [5. Zeeman and Stark shifts →](../05_stark_zeeman/README.md)
<!-- end nav -->

One laser supplies the four tones of chapter 3: a fiber electro-optic modulator (EOM) adds a sideband at the frequency f_EOM to the forward beam, which returns through an acousto-optic modulator (AOM) passed twice, shifted in frequency by f_A, with the fraction R of its power. The probe and the control then fix the two repumpers, and the eight settings of chapter 3 reduce to six. Re-optimizing moves the detuning Δ/2π of the control from <!--v:Delta_prev-->80.8<!--/v--> to <!--v:Delta-->28.5<!--/v--> MHz and takes R at its bound. With these settings, ⟨n⟩ after 10 ms is <!--v:factor-->20<!--/v--> times that of chapter 3 (Table 4.1).

<!-- begin result -->
With the settings optimized for the initial temperature of 200/30 µK (radial/axial), the mean axial occupation ⟨n⟩ falls from 1.680 to 3.3 × 10⁻² in 10 ms, and 98 percent of the atoms end in the axial ground level. The refinement of this chapter alone, at the settings of the optimum of chapter 3, raises ⟨n⟩ after 10 ms by a factor of 93, from 1.7 × 10⁻³ to 1.5 × 10⁻¹, and re-optimizing the settings brings it to 3.3 × 10⁻² (Table 4.1).
<!-- end result -->

<!-- begin summary -->
| | chapter 3 | chapter 4 |
|---|---|---|
| ⟨n⟩ after 10 ms, model of chapter 3 | 1.7 × 10⁻³ | — |
| ⟨n⟩ after 10 ms, model of chapter 4 | 1.5 × 10⁻¹ | 3.3 × 10⁻² |
| detuning of the control Δ/2π | 80.8 MHz | 28.5 MHz |
| two-photon detuning of the tones δ/2π | +58.4 kHz | +15.7 kHz |
| EOM: frequency f_EOM, index β | — | 7760 MHz, 0.550 |
| frequency shift f_A of the AOM, its drive frequency \|f_A\|/2 | — | −925 MHz, 462 MHz |
| back-reflection R | — | 0.50 |
| forward power at the atoms | — | 0.088 µW |
| repumpers: detunings from \|1,+1⟩ → \|1′,0⟩ and \|2,−1⟩ → \|1′,0⟩ | +0.0 MHz, +10.0 MHz | +1770.2 MHz, −79.8 MHz |
<!-- end summary -->

*Table 4.1. The optima of chapters 3 and 4 for the initial temperature of <!--v:T_radial-->200<!--/v-->/<!--v:T_axial-->30<!--/v--> µK (radial/axial), with every atom initially in |F = 1, m_F = −1⟩.*

<!-- begin contents -->
**Contents:** [Model and parameters](#model-and-parameters) · [Optimum, tolerances and initial temperatures](#optimum-tolerances-and-initial-temperatures) · [Fano profile](#fano-profile) · [Clock-state light shifts and scattering](#clock-state-light-shifts-and-scattering) · [The optimum against the initial temperature](#the-optimum-against-the-initial-temperature)
<!-- end contents -->

## Model and parameters

### Modulator sidebands as tones

In the apparatus, a single laser supplies the four tones of chapter 3. A fiber electro-optic modulator (EOM) adds a sideband at the frequency f_EOM to the forward beam. The beam then returns through the fiber after a double pass through an acousto-optic modulator (AOM), which shifts its frequency by f_A, and a reflection that returns the fraction R of its power to the atoms. The carrier and the upper sideband of the forward beam are the control and the F = 1 repumper, and those of the backward beam are the F = 2 repumper and the probe ([Appendix A and B](APPENDIX.md)). This ties the four tones together: the eight independent settings of chapter 3 reduce to six, namely the detuning, the two powers and the two-photon detuning of the Λ system, the acousto-optic frequency shift f_A, and the back-reflection R, which the setup limits to 0 < R ≤ 0.5. The modulation frequency and index follow from these settings ([Appendix C](APPENDIX.md#c-apparatus-settings)).

Given the probe and the control, the acousto-optic frequency shift fixes both repumpers: the F = 2 repumper lies at the control frequency plus f_A, and the F = 1 repumper at the probe frequency minus f_A. Their powers follow from R: the F = 2 repumper carries R times the control power, and the F = 1 repumper carries the probe power divided by R. The two repumpers cannot both lie on their transitions to F′ = 1 (Appendix C). The optimum puts the F = 2 repumper <!--v:rep2-->−79.8<!--/v--> MHz from |2,−1⟩ → |1′,0⟩, and the F = 1 repumper then lies <!--v:rep1-->+1770.2<!--/v--> MHz from |1,+1⟩ → |1′,0⟩, about 1 GHz above the transitions from F = 1 to F′ = 2. The weak repumpers of chapter 3, each on its transition, are therefore out of reach, and atoms that leave the clock pair return to it more slowly.

The back-reflection trades the power of the F = 1 repumper, which falls as 1/R, against that of the F = 2 repumper, which grows as R. The optimum takes R at its bound, where the F = 1 repumper is weakest, Ω₀/2π = <!--v:rabi_rep1-->3.4<!--/v--> MHz. The forward power at the atoms is <!--v:forward-->0.088<!--/v--> µW. At the modulation index of the optimum the lower first-order sideband carries <!--v:lower-->7.0<!--/v--> percent of the forward power, as much as the upper one, and each second-order sideband <!--v:second-->0.14<!--/v--> percent. This chapter omits them. Adding them as further tones changes ⟨n⟩ after 10 ms by <!--v:sidebands_change-->+0.02<!--/v--> percent ([validation](VALIDATION.md#model-approximations)).

### The second Λ system

The probe and the control also drive a second Λ system, |1,0⟩–|2′,+1⟩–|2,+2⟩, the clock system translated by one unit of m. This chapter, like chapter 5, treats it incoherently, through the rates and light shifts of its transitions. Without a field it is two-photon resonant together with the clock pair, so that its own dark state holds atoms that this treatment returns to the clock pair. Chapter 5 moves to the clock field, which shifts that resonance 4.5 MHz away, and chapter 6 treats the second system coherently.

### Level scheme and transitions

![The D1 manifold with the four tones of one laser at the optimum](images/fig1_scheme.png)

*__Fig. 4.1. The D1 manifold with the four tones of one laser at the optimum.__ The optimum of [Table 4.4](#optimum). (a) Each tone has its own color, the same in every chapter, and the line style distinguishes the forward beam (solid) from the backward beam (dashed). The breaks of the frequency axis are visual cuts labeled with the intervals they remove. The settings of the EOM and the AOM stand above the scheme. The gray figures next to the sublevels are their populations after 10 ms at the optimum. An excited sublevel outside the coherent Λ system holds the population that the adiabatically eliminated couplings drive into it. Each tone also drives the other ground hyperfine level, about 6.8 GHz from resonance: the arrows of these couplings end in the bands beyond the cuts above and below 5P₁/₂. (b to e) Each hyperfine level enlarged, with the energies relative to the level without field and trap light (dotted) on the scale at the right. Without field and trap light in this chapter, the sublevels lie on these levels, and the enlargement shows the virtual levels of the tones with the arrows that reach them, drawn with the slope they have in (a) and therefore steeper by the enlargement. The distances of the virtual levels from the sublevels are the detunings of Table 4.2, and a label at the edge of a panel names a virtual level that lies beyond the panel. <!--v:annotations-->Red marks what this chapter adds: the F = 1 repumper, now tied to the probe by the EOM and the AOM of one laser.<!--/v-->*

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
| w2 | control | \|1,−1⟩→\|2′,−2⟩ | 1/2 | 8.51 | −6806.2 | 7.8 × 10⁻⁷ |
| x1 | control | \|1,0⟩→\|1′,−1⟩ | 1/12 | 3.48 | −5989.5 | 1.7 × 10⁻⁷ |
| x2 | control | \|1,0⟩→\|2′,−1⟩ | 1/4 | 6.02 | −6806.2 | 3.9 × 10⁻⁷ |
| y1 | control | \|1,+1⟩→\|1′,0⟩ | 1/12 | 3.48 | −5989.5 | 1.7 × 10⁻⁷ |
| y2 | control | \|1,+1⟩→\|2′,0⟩ | 1/12 | 3.48 | −6806.2 | 1.3 × 10⁻⁷ |
| e1 | probe | \|1,−1⟩→\|1′,0⟩ | 1/12 | 0.70 | +845.2 | 3.5 × 10⁻⁷ |
| e2 | probe | \|1,−1⟩→\|2′,0⟩ | 1/12 | 0.70 | +28.5 | 3.0 × 10⁻⁴ |
| f1 | probe | \|1,0⟩→\|1′,+1⟩ | 1/12 | 0.70 | +845.2 | 3.5 × 10⁻⁷ |
| f2 | probe | \|1,0⟩→\|2′,+1⟩ | 1/4 | 1.22 | +28.5 | 9.0 × 10⁻⁴ |
| g2 | probe | \|1,+1⟩→\|2′,+2⟩ | 1/2 | 1.72 | +28.5 | 1.8 × 10⁻³ |
| o1 | probe | \|2,−2⟩→\|1′,−1⟩ | 1/2 | 1.72 | +7679.9 | 2.5 × 10⁻⁸ |
| o2 | probe | \|2,−2⟩→\|2′,−1⟩ | 1/6 | 0.99 | +6863.2 | 1.0 × 10⁻⁸ |
| p1 | probe | \|2,−1⟩→\|1′,0⟩ | 1/4 | 1.22 | +7679.9 | 1.3 × 10⁻⁸ |
| p2 | probe | \|2,−1⟩→\|2′,0⟩ | 1/4 | 1.22 | +6863.2 | 1.6 × 10⁻⁸ |
| q1 | probe | \|2,0⟩→\|1′,+1⟩ | 1/12 | 0.70 | +7679.9 | 4.2 × 10⁻⁹ |
| q2 | probe | \|2,0⟩→\|2′,+1⟩ | 1/4 | 1.22 | +6863.2 | 1.6 × 10⁻⁸ |
| r2 | probe | \|2,+1⟩→\|2′,+2⟩ | 1/6 | 0.99 | +6863.2 | 1.0 × 10⁻⁸ |
| h2 | F = 1 repumper | \|1,−1⟩→\|2′,−2⟩ | 1/2 | 2.43 | +953.5 | 3.3 × 10⁻⁶ |
| i1 | F = 1 repumper | \|1,0⟩→\|1′,−1⟩ | 1/12 | 0.99 | +1770.2 | 1.6 × 10⁻⁷ |
| i2 | F = 1 repumper | \|1,0⟩→\|2′,−1⟩ | 1/4 | 1.72 | +953.5 | 1.6 × 10⁻⁶ |
| j1 | F = 1 repumper | \|1,+1⟩→\|1′,0⟩ | 1/12 | 0.99 | +1770.2 | 1.6 × 10⁻⁷ |
| j2 | F = 1 repumper | \|1,+1⟩→\|2′,0⟩ | 1/12 | 0.99 | +953.5 | 5.4 × 10⁻⁷ |
| s2 | F = 1 repumper | \|2,−1⟩→\|2′,−2⟩ | 1/6 | 1.40 | +7788.2 | 1.6 × 10⁻⁸ |
| t1 | F = 1 repumper | \|2,0⟩→\|1′,−1⟩ | 1/12 | 0.99 | +8604.9 | 6.7 × 10⁻⁹ |
| t2 | F = 1 repumper | \|2,0⟩→\|2′,−1⟩ | 1/4 | 1.72 | +7788.2 | 2.4 × 10⁻⁸ |
| u1 | F = 1 repumper | \|2,+1⟩→\|1′,0⟩ | 1/4 | 1.72 | +8604.9 | 2.0 × 10⁻⁸ |
| u2 | F = 1 repumper | \|2,+1⟩→\|2′,0⟩ | 1/4 | 1.72 | +7788.2 | 2.4 × 10⁻⁸ |
| v1 | F = 1 repumper | \|2,+2⟩→\|1′,+1⟩ | 1/2 | 2.43 | +8604.9 | 4.0 × 10⁻⁸ |
| v2 | F = 1 repumper | \|2,+2⟩→\|2′,+1⟩ | 1/6 | 1.40 | +7788.2 | 1.6 × 10⁻⁸ |
| k1 | F = 2 repumper | \|2,−2⟩→\|1′,−1⟩ | 1/2 | 6.02 | −79.8 | 2.8 × 10⁻³ |
| k2 | F = 2 repumper | \|2,−2⟩→\|2′,−1⟩ | 1/6 | 3.48 | −896.5 | 7.5 × 10⁻⁶ |
| l1 | F = 2 repumper | \|2,−1⟩→\|1′,0⟩ | 1/4 | 4.26 | −79.8 | 1.4 × 10⁻³ |
| l2 | F = 2 repumper | \|2,−1⟩→\|2′,0⟩ | 1/4 | 4.26 | −896.5 | 1.1 × 10⁻⁵ |
| m1 | F = 2 repumper | \|2,0⟩→\|1′,+1⟩ | 1/12 | 2.46 | −79.8 | 4.7 × 10⁻⁴ |
| m2 | F = 2 repumper | \|2,0⟩→\|2′,+1⟩ | 1/4 | 4.26 | −896.5 | 1.1 × 10⁻⁵ |
| n2 | F = 2 repumper | \|2,+1⟩→\|2′,+2⟩ | 1/6 | 3.48 | −896.5 | 7.5 × 10⁻⁶ |
| z1 | F = 2 repumper | \|1,−1⟩→\|1′,0⟩ | 1/12 | 2.46 | −6914.5 | 6.3 × 10⁻⁸ |
| z2 | F = 2 repumper | \|1,−1⟩→\|2′,0⟩ | 1/12 | 2.46 | −7731.2 | 5.1 × 10⁻⁸ |
| aa1 | F = 2 repumper | \|1,0⟩→\|1′,+1⟩ | 1/12 | 2.46 | −6914.5 | 6.3 × 10⁻⁸ |
| aa2 | F = 2 repumper | \|1,0⟩→\|2′,+1⟩ | 1/4 | 4.26 | −7731.2 | 1.5 × 10⁻⁷ |
| ab2 | F = 2 repumper | \|1,+1⟩→\|2′,+2⟩ | 1/2 | 6.02 | −7731.2 | 3.0 × 10⁻⁷ |

The arrow names the letter of Fig. 4.1 and the excited hyperfine level F′ that it reaches. D is the detuning of the tone from the transition, which this chapter takes without field and trap light. The dipole factor is the line strength |⟨e|er_q|g⟩|² between the eigenstates for the polarization of the tone, in units of |⟨J = 1/2‖er‖J′ = 1/2⟩|², and s = 2Ω²/(Γ² + 4D²) is the saturation parameter. The tones: control (carrier, +z, σ⁻), probe (+1 sideband, −z, σ⁺), F = 1 repumper (+1 sideband, +z, σ⁻) and F = 2 repumper (carrier, −z, σ⁺). δ/2π = +15.72 kHz is the detuning of e2 minus that of c2. δ/2π = +15.72 kHz is the detuning of f2 minus that of d2. The visual cuts of Fig. 4.1 remove the D1 frequency, 377.107 463 380(11) THz (794.978 851 156(23) nm in vacuum), and the ground hyperfine splitting, 6.834 682 610 904 290(90) GHz, the literature values with their uncertainties in the last digits [D. A. Steck, *Rubidium 87 D Line Data*, revision 2.3.4 (2025), Tables 4 and 5, from G. P. Barwood et al., Appl. Phys. B **53**, 142 (1991) and S. Bize et al., Europhys. Lett. **45**, 558 (1999)].
<!-- end transitions -->

*Table 4.2. The transitions of Fig. 4.1, under the tone that drives each: the letter of its arrow and the excited hyperfine level it reaches, its dipole factor, Rabi frequency, detuning and saturation parameter, the couplings 6 to 9 GHz from resonance to the other ground hyperfine level included.*

### Parameters

<!-- begin parameters -->
| quantity | value | in this chapter |
|---|---|---|
| optical setup | one laser, a fiber electro-optic modulator up to 10 GHz, an acousto-optic modulator passed twice by the backward beam, and a quarter-wave plate before the retro-reflecting mirror | the frequencies, powers and polarizations of the four tones |
| settings of the setup | modulation frequency f_EOM and index β, acousto-optic frequency shift f_A of either sign, back-reflection R ≤ 0.5 | optimized with the detuning and the forward power |
<!-- end parameters -->

*Table 4.3. The parameters that this chapter adds or changes. Every other parameter keeps its value from the previous chapters, beginning with [Table 1.2](../01_three_level/README.md#parameters).*

## Optimum, tolerances and initial temperatures

### Optimum

<!-- begin optimum -->
| setting | value |
|---|---|
| initial internal state | \|F = 1, m_F = −1⟩, every other sublevel empty |
| initial temperature, radial and axial, and initial ⟨n⟩ | 200 µK, 30 µK, 1.680 |
| detuning of the control Δ/2π | 28.5 MHz |
| two-photon detuning of the tones δ/2π, and between the light-shifted clock states δ_eff/2π | +15.7 kHz, +6.8 kHz |
| control: Ω_c/2π | 6.02 MHz |
| probe: Ω_p/2π | 0.702 MHz |
| probe ratio Ω_p/Ω_c | 0.117 |
| Ω²/[4ω_z(Δ + ω_z)] with Ω² = Ω_c² + Ω_p², which is 1 where the light shift δ₊ of the narrow dressed state of the three-level atom equals ω_z | 1.06 |
| magnetic field along the fiber axis B | none |
| AOM, passed twice by the backward beam: shift f_A, drive frequency \|f_A\|/2, diffraction order | −925 MHz, 462 MHz, −1 |
| back-reflection R, a setting of at most 0.5 | 0.50, at this bound |
| EOM: f_EOM, index β | 7760 MHz, 0.550 |
| forward power at the atoms | 0.088 µW |
| repumpers: detunings from \|1,+1⟩ → \|1′,0⟩ and \|2,−1⟩ → \|1′,0⟩ | +1770 MHz, −80 MHz |
| ⟨n⟩ after 10 ms | 3.3 × 10⁻² |
| population outside the axial ground level after 10 ms, 1 − P₀ | 2.2 × 10⁻² |
| stationary ⟨n⟩ | 3.1 × 10⁻² |
<!-- end optimum -->

*Table 4.4. The optimum for the initial temperature of 200/30 µK, and the settings of the apparatus that realize it.*

The optimum takes the largest back-reflection, R = <!--v:R-->0.5<!--/v-->, and a small modulation index, β = <!--v:beta-->0.550<!--/v-->. There the F = 1 repumper, which the electro-optic modulator (EOM) and the acousto-optic modulator (AOM) tie to the probe, is as weak as they allow, and <!--v:inside-->0.96<!--/v--> of the atoms remain in the clock pair after 10 ms. The backward beam is shifted by f_A = <!--v:aom-->−925<!--/v--> MHz, and the EOM runs at f_EOM = <!--v:eom-->7760<!--/v--> MHz.

### Map

![Optimization maps](images/fig2_map.png)

*__Fig. 4.2. Optimization maps.__ ⟨n⟩ after 10 ms (a) and in the stationary state (b) on a grid of <!--v:map_grid-->7 × 7<!--/v--> detunings and probe ratios around the optimum (star). The offset ε of the narrow resonance from the red sideband, δ_eff, f_A and R are held, so that the powers follow the detuning. White lines are contours.*

The optimum lies at Δ/2π = <!--v:Delta-->28.5<!--/v--> MHz and Ω_p/Ω_c = <!--v:ratio-->0.117<!--/v-->, against Δ/2π = <!--v:Delta_prev-->80.8<!--/v--> MHz and Ω_p/Ω_c = <!--v:ratio_prev-->0.0527<!--/v--> in chapter 3.

### Comparison with chapter 3, and tolerances

The optimum of chapter 3, realized with one laser, gives ⟨n⟩ after 10 ms = <!--v:n10_previous_config-->1.5 × 10⁻¹<!--/v--> in the model of this chapter, against <!--v:n10_prev-->1.7 × 10⁻³<!--/v--> in the model of chapter 3 (Fig. 4.3a): there the frequency shift f_A puts the F = 2 repumper where chapter 3 has it, and R gives it the Rabi frequency of chapter 3 within R ≤ 0.5 ([Appendix D](APPENDIX.md#d-optimum-search)). Re-optimizing lowers ⟨n⟩ after 10 ms by a factor of <!--v:gain-->4.8<!--/v-->, to <!--v:n10-->3.3 × 10⁻²<!--/v-->, <!--v:factor-->20<!--/v--> times the value of chapter 3.

A common change of the powers of the control and the probe by <!--v:power_step-->1.6<!--/v--> percent raises ⟨n⟩ after 10 ms by <!--v:power_tol-->0.4<!--/v--> percent, against <!--v:power_tol_prev-->8.7<!--/v--> percent in chapter 3 (Fig. 4.3b). Over ±<!--v:delta_span-->12<!--/v--> kHz around the optimum in δ_eff, ⟨n⟩ after 10 ms rises by at most <!--v:delta_flat-->2<!--/v--> percent (Fig. 4.3c). Along this scan the other coordinates of the search, ε among them, are held, so that the optical powers change with δ_eff. It is not a scan at fixed laboratory powers ([Known limitations](../docs/LIMITATIONS.md)).

![Cooling at the optimum and its tolerances](images/fig3_optimum.png)

*__Fig. 4.3. Cooling at the optimum and its tolerances.__ (a) ⟨n⟩ against time from 200/30 µK, at the optimum, and at the optimum of chapter 3 in its own model and, realized with one laser, in the model of this chapter. (b, c) ⟨n⟩ after 10 ms and in the stationary state against a common change of the powers of the control and the probe, and against the two-photon detuning between the light-shifted clock states, around the optimum.*

### Cooling from 100/15, 200/30 and 400/60 µK

![Cooling from each initial temperature](images/fig4_dynamics.png)

*__Fig. 4.4. Cooling from 100/15, 200/30 and 400/60 µK.__ (a) ⟨n⟩ against time from each initial temperature, at its own optimum. (b) The populations P_n of the axial levels from 200/30 µK at its optimum, at <!--v:dynamics_times-->0, 0.3, 1, 3 and 10<!--/v--> ms.*

### Two basins of the search

⟨n⟩ after 10 ms has two basins in the settings of the EOM and the AOM ([Appendix D](APPENDIX.md#d-optimum-search)). With a small back-reflection, the probe takes its power from the upper sideband of a strong forward beam at a large modulation index, and the F = 1 repumper is strong. The best optimum of this basin, which the searches begun at the optimum of chapter 3 reach, gives <!--v:other_basin-->9.19 × 10⁻²<!--/v--> after 10 ms. At the largest back-reflection the F = 1 repumper is weak and the modulation index small, and the optimum moves to a small detuning, Δ/2π = <!--v:Delta-->28.5<!--/v--> MHz, where the narrow resonance is <!--v:width-->62.85<!--/v--> kHz wide. Its stationary ⟨n⟩, <!--v:nss-->3.1 × 10⁻²<!--/v-->, lies <!--v:above_floor-->12<!--/v--> times above the limit (Γ/4Δ)² = <!--v:floor-->2.5 × 10⁻³<!--/v--> of the narrow resonance, because the scattering from the dark state and the slower repumping heat the motion.

## Fano profile

<!-- begin fano_text -->
![Fano profile of the dark state at the optimum](images/fig5_fano.png)

*__Fig. 4.5. The Fano profile of the dark state at the optimum, built from its resonances.__ The probe, at the offset ν from its frequency at the optimum, excites the atom through each dressed state with the amplitude A_j(ν) = r_j/(ν − λ_j) (Eq. 2 of [`core/spectrum.py`](../core/spectrum.py)). The amplitudes add to A(ν), and the excitation rate is S(ν) = −2 Im A(ν). (a) Modulus of the amplitude of each resonance and of their sum over the whole spectrum, in units of S₀/2, with S₀ = Ω_p²/Γ the peak rate of the probe transition alone (dotted). The shaded band is the range of (c) to (e). (b) Their phases, those of the response −A_j, which turn by π across each resonance. (c, d) The same around the carrier and the motional sidebands, on a modulus scale that shows the cancellation at the carrier. (e) The spectrum S(ν)/S₀ there, on a logarithmic scale, with its values at the carrier (ν = 0), at the red sideband (ν = +(E₁ − E₀)/ħ, which cools) and at the blue sideband (ν = −(E₁ − E₀)/ħ, which heats). The arrow marks the full width at half maximum of the narrow peak.*

The broad resonance (mostly |2′,0⟩) is the probe transition, shifted by the control. The narrow one (mostly |2,+1⟩) is the F = 2 sublevel of the Λ system, which the control mixes with the excited state. The probe drives all of them from the same state and back, so their amplitudes add before the rate is taken, as those of two resonances do in a Fano profile (a, b). Below the narrow resonance its amplitude and that of the broad one have nearly opposite phases (d). Where their moduli are equal they cancel (c): the atom is dark, and the probe does not excite the carrier. Above the narrow resonance its phase has turned by π, the amplitudes add, and the narrow peak appears. The best cancellation lies at ν/2π = −6.8 kHz, where the moduli are in the ratio 1.000 and the phases 1.000 π apart, and 2|A|/S₀ falls to 1.5 × 10⁻⁵.

The narrow peak lies +8.2 kHz from the red sideband at +299.2 kHz and is γ/2π = 61.5 kHz wide (full width at half maximum), 0.011 Γ. The red sideband is excited 394 times as strongly as the blue one (e).
<!-- end fano_text -->

## Clock-state light shifts and scattering

<!-- begin processes_text -->
![Light shifts and scattering of the clock states](images/fig6_shifts.png)

*__Fig. 4.6. Light shifts and scattering of the clock states by each tone.__ At the optimum, through the couplings that the master equation eliminates. (a) The light shift of |1,−1⟩ (filled) and of |2,+1⟩ (hatched) by each tone and by the four together, and (b) the rate at which each tone excites them, on a logarithmic scale. Every tone also drives the clock state of the other ground hyperfine level, 6 to 9 GHz from resonance: these couplings shift |1,−1⟩ by −3.08 kHz, through the control and the F = 2 repumper, and |2,+1⟩ by +0.22 kHz, through the probe and the F = 1 repumper.*
<!-- end processes_text -->

Together the tones shift |1,−1⟩ by <!--v:shift_g1-->−1.4<!--/v--> kHz and |2,+1⟩ by <!--v:shift_g2-->+7.6<!--/v--> kHz (Fig. 4.6a). Through the same couplings the tones empty |1,−1⟩, the main component of the dark state, at <!--v:rate_g1-->8.1 × 10¹<!--/v--> s⁻¹, <!--v:out_ratio-->1.51<!--/v--> times the rate of chapter 3, the largest share through the <!--v:dominant-->F = 1 repumper<!--/v--> (<!--v:rate_dominant-->5.9 × 10¹<!--/v--> s⁻¹), on |1,−1⟩ → |2′,−2⟩ (Fig. 4.6b). After 10 ms a fraction <!--v:outside-->0.04<!--/v--> of the atoms is outside the clock pair, mostly in <!--v:outside_1-->|1,0⟩<!--/v--> (<!--v:outside_1_pop-->0.02<!--/v-->) and <!--v:outside_2-->|1,+1⟩<!--/v--> (<!--v:outside_2_pop-->9.8 × 10⁻³<!--/v-->).

## The optimum against the initial temperature

<!-- begin starts_text -->
![The optimum against the initial temperature](images/fig7_starts.png)

*__Fig. 4.7. The optimum against the initial temperature.__ The optimum of each initial temperature, radial/axial, found by its own search. (a) The initial ⟨n⟩. (b) ⟨n⟩ after 10 ms and in the stationary state, and after 10 ms at the settings of the optimum for 200/30 µK (squares). (c) The fraction of atoms lost in 10 ms, with an upper bound where it lies below the resolution of the master equation. (d to i) The detuning Δ/2π of the control, its Rabi frequency Ω_c/2π, the probe ratio Ω_p/Ω_c, the width γ₊/2π of the narrow dressed state, the two-photon detuning δ_eff/2π between the light-shifted clock states and the frequency shift f_A of the backward beam. The back-reflection R is 0.50, at its bound, at every initial temperature.*
<!-- end starts_text -->

At the settings of the optimum for 200/30 µK, the initial temperatures of 100/15 and 400/60 µK reach ⟨n⟩ after 10 ms = <!--v:at_default_colder-->3.15 × 10⁻²<!--/v--> and <!--v:at_default_hotter-->4.50 × 10⁻²<!--/v-->, and their own optima lower these (Fig. 4.7b) by factors of <!--v:gain_colder-->1.06<!--/v--> and <!--v:gain_hotter-->1.27<!--/v-->, to <!--v:n10_colder-->3.0 × 10⁻²<!--/v--> and <!--v:n10_hotter-->3.6 × 10⁻²<!--/v-->. At its own optimum the narrow resonance is γ₊/2π = <!--v:width_colder-->55.28<!--/v--> kHz wide for 100/15 µK and <!--v:width_hotter-->68.87<!--/v--> kHz for 400/60 µK, against <!--v:width-->62.85<!--/v--> kHz for 200/30 µK (Fig. 4.7g).

[Chapter 5](../05_stark_zeeman/README.md) adds the Zeeman and Stark shifts of the sublevels, at the field where the frequency of the clock transition is stationary.

The derivations behind this chapter are in its [appendix](APPENDIX.md), and its numerical checks in its [validation](VALIDATION.md).
