# 7. F′ = 1 interference

<!-- begin nav -->
[← 6. Second dark resonance](../06_second_dark_state/README.md) · [All chapters](../README.md#the-refinements-chapter-by-chapter) · [Index](../INDEX.md) · [8. Frozen three-dimensional cloud →](../08_cloud/README.md)
<!-- end nav -->

Chapters 3 to 6 eliminate the couplings to F′ = 1 adiabatically. This chapter adds the paths through |1′,0⟩ and |1′,+1⟩ coherently to those through |2′,0⟩ and |2′,+1⟩, in both Λ systems: the two paths of each system interfere, and neither system keeps an exact dark state. The paths through F′ = 1 lie <!--v:hfs-->816.66<!--/v--> MHz further from resonance than those through F′ = 2, and re-optimizing lowers the detuning Δ/2π of the control from <!--v:Delta_prev-->49.0<!--/v--> to <!--v:Delta-->45.4<!--/v--> MHz and raises the axial field from <!--v:B_prev-->+52 mG<!--/v--> to <!--v:B-->+59 mG<!--/v--> (Table 7.1).

<!-- begin result -->
With the settings optimized for the initial temperature of 200/30 µK (radial/axial), the mean axial occupation ⟨n⟩ falls from 1.680 to 5.2 × 10⁻³ in 10 ms, and 99.5 percent of the atoms end in the axial ground level. The refinement of this chapter alone, at the laser frequencies and the field of the optimum of chapter 6, raises ⟨n⟩ after 10 ms by 8.4 percent, from 5.0 × 10⁻³ to 5.4 × 10⁻³, and re-optimizing the settings brings it to 5.2 × 10⁻³ (Table 7.1).
<!-- end result -->

<!-- begin summary -->
| | chapter 6 | chapter 7 |
|---|---|---|
| ⟨n⟩ after 10 ms, model of chapter 6 | 5.0 × 10⁻³ | — |
| ⟨n⟩ after 10 ms, model of chapter 7 | 5.4 × 10⁻³ | 5.2 × 10⁻³ |
| detuning of the control Δ/2π | 49.0 MHz | 45.4 MHz |
| two-photon detuning of the tones δ/2π | +11.6 kHz | +24.8 kHz |
| axial magnetic field B | +52 mG | +59 mG |
| EOM: frequency f_EOM, index β | 7819 MHz, 0.341 | 7810 MHz, 0.333 |
| frequency shift f_A of the AOM, its drive frequency \|f_A\|/2 | −984 MHz, 492 MHz | −975 MHz, 487 MHz |
| back-reflection R | 0.50 | 0.50 |
| forward power at the atoms | 0.129 µW | 0.125 µW |
<!-- end summary -->

*Table 7.1. The optima of chapters 6 and 7 for the initial temperature of <!--v:T_radial-->200<!--/v-->/<!--v:T_axial-->30<!--/v--> µK (radial/axial), with every atom initially in |F = 1, m_F = −1⟩.*

<!-- begin contents -->
**Contents:** [Model and parameters](#model-and-parameters) · [Optimum, tolerances and initial temperatures](#optimum-tolerances-and-initial-temperatures) · [Fano profile and the two Λ systems](#fano-profile-and-the-two-λ-systems) · [Magnetic field](#magnetic-field) · [Clock-state light shifts and scattering](#clock-state-light-shifts-and-scattering) · [The optimum against the initial temperature](#the-optimum-against-the-initial-temperature) · [Initial internal state](#initial-internal-state) · [Search with the opposite sign of f_A](#search-with-the-opposite-sign-of-f_a) · [The optimum at high field](#the-optimum-at-high-field)
<!-- end contents -->

## Model and parameters

### F′ = 1 excitation paths

The probe and the control drive each Λ system of chapter 6 through both excited hyperfine levels: the clock pair |1,−1⟩, |2,+1⟩ through |2′,0⟩ and |1′,0⟩, and the second pair |1,0⟩, |2,+2⟩ through |2′,+1⟩ and |1′,+1⟩. Chapters 3 to 6 eliminate the couplings to F′ = 1 adiabatically, so that they enter only as a light shift and a scattering rate of each ground sublevel. This chapter keeps both excited sublevels of each Λ system, and their coherences with its ground sublevels, in the master equation ([Appendix A](APPENDIX.md)), so that the amplitudes of the two paths add before the rate is taken.

At the optimum the control is detuned to the blue by Δ/2π = <!--v:Delta-->45.4<!--/v--> MHz from |2,+1⟩ → |2′,0⟩ and by <!--v:f1_detuning-->862<!--/v--> MHz from |2,+1⟩ → |1′,0⟩. The two-photon couplings through |2′,0⟩ and |1′,0⟩ have opposite signs, so that the path through |1′,0⟩ lowers the two-photon coupling of the clock pair by the ratio of the two detunings, <!--v:coupling_cut-->5.3<!--/v--> percent. The dark state of the path through |2′,0⟩, Eq. (A2), is not dark on |1′,0⟩: there its two amplitudes add, and it scatters through |1′,0⟩ at twice the rate of the incoherent treatment ([Appendix B](APPENDIX.md)). At the field of the optimum the two-photon resonance of the second Λ system lies <!--v:second-->82<!--/v--> kHz from that of the clock pair.

### Level scheme and transitions

![The D1 manifold with the paths through F′ = 1 at the optimum](images/fig1_scheme.png)

*__Fig. 7.1. The D1 manifold with the paths through F′ = 1 at the optimum.__ The optimum of [Table 7.4](#optimum-tolerances-and-initial-temperatures). (a) Both Λ systems of the probe and the control are coherent through both excited hyperfine levels: the clock pair through |2′,0⟩ and |1′,0⟩ (vermilion), and the second pair through |2′,+1⟩ and |1′,+1⟩ (purple), each with the dark state of its two shaded ground sublevels. The settings of the electro-optic modulator (EOM) and the acousto-optic modulator (AOM) stand above the scheme. The gray figures next to the sublevels are their populations after 10 ms at the optimum. An excited sublevel outside the coherent Λ systems holds the population that the adiabatically eliminated couplings drive into it. Each tone also drives the other ground hyperfine level, about 6.8 GHz from resonance: the arrows of these couplings end in the bands beyond the cuts above and below 5P₁/₂. (b to e) Each hyperfine level enlarged, with the energies relative to the level without field and trap light (dotted) on the scale at the right: the Zeeman splitting, the Stark shift of the lattice light (gray arrow), and the virtual levels of the tones with the arrows that reach them, drawn with the slope they have in (a) and therefore steeper by the enlargement. The distances of the virtual levels from the sublevels are the detunings of Table 7.2, and a label at the edge of a panel names a virtual level that lies beyond the panel. <!--v:annotations-->Red marks what this chapter adds: the paths through |1′,0⟩ and |1′,+1⟩, now coherent.<!--/v-->*

<!-- begin transitions -->
| arrow | tone | transition | dipole | Ω/2π (MHz) | D/2π (MHz) | s |
|---|---|---|---|---|---|---|
| a2 | control | \|2,−1⟩→\|2′,−2⟩ | 1/6 | 6.14 | +45.4 | 9.1 × 10⁻³ |
| b1 | control | \|2,0⟩→\|1′,−1⟩ | 1/12 | 4.34 | +862.1 | 1.3 × 10⁻⁵ |
| b2 | control | \|2,0⟩→\|2′,−1⟩ | 1/4 | 7.51 | +45.4 | 1.4 × 10⁻² |
| c1 | control | \|2,+1⟩→\|1′,0⟩ | 1/4 | 7.51 | +862.1 | 3.8 × 10⁻⁵ |
| c2 | control | \|2,+1⟩→\|2′,0⟩ | 1/4 | 7.51 | +45.4 | 1.4 × 10⁻² |
| d1 | control | \|2,+2⟩→\|1′,+1⟩ | 1/2 | 10.63 | +862.2 | 7.6 × 10⁻⁵ |
| d2 | control | \|2,+2⟩→\|2′,+1⟩ | 1/6 | 6.14 | +45.5 | 9.1 × 10⁻³ |
| w2 | control | \|1,−1⟩→\|2′,−2⟩ | 1/2 | 10.63 | −6789.2 | 1.2 × 10⁻⁶ |
| x1 | control | \|1,0⟩→\|1′,−1⟩ | 1/12 | 4.34 | −5972.6 | 2.6 × 10⁻⁷ |
| x2 | control | \|1,0⟩→\|2′,−1⟩ | 1/4 | 7.51 | −6789.3 | 6.1 × 10⁻⁷ |
| y1 | control | \|1,+1⟩→\|1′,0⟩ | 1/12 | 4.34 | −5972.7 | 2.6 × 10⁻⁷ |
| y2 | control | \|1,+1⟩→\|2′,0⟩ | 1/12 | 4.34 | −6789.3 | 2.0 × 10⁻⁷ |
| e1 | probe | \|1,−1⟩→\|1′,0⟩ | 1/12 | 0.52 | +862.1 | 1.8 × 10⁻⁷ |
| e2 | probe | \|1,−1⟩→\|2′,0⟩ | 1/12 | 0.52 | +45.5 | 6.5 × 10⁻⁵ |
| f1 | probe | \|1,0⟩→\|1′,+1⟩ | 1/12 | 0.52 | +862.1 | 1.8 × 10⁻⁷ |
| f2 | probe | \|1,0⟩→\|2′,+1⟩ | 1/4 | 0.90 | +45.4 | 1.9 × 10⁻⁴ |
| g2 | probe | \|1,+1⟩→\|2′,+2⟩ | 1/2 | 1.27 | +45.4 | 3.9 × 10⁻⁴ |
| o1 | probe | \|2,−2⟩→\|1′,−1⟩ | 1/2 | 1.27 | +7696.7 | 1.4 × 10⁻⁸ |
| o2 | probe | \|2,−2⟩→\|2′,−1⟩ | 1/6 | 0.73 | +6880.0 | 5.7 × 10⁻⁹ |
| p1 | probe | \|2,−1⟩→\|1′,0⟩ | 1/4 | 0.90 | +7696.7 | 6.8 × 10⁻⁹ |
| p2 | probe | \|2,−1⟩→\|2′,0⟩ | 1/4 | 0.90 | +6880.1 | 8.5 × 10⁻⁹ |
| q1 | probe | \|2,0⟩→\|1′,+1⟩ | 1/12 | 0.52 | +7696.8 | 2.3 × 10⁻⁹ |
| q2 | probe | \|2,0⟩→\|2′,+1⟩ | 1/4 | 0.90 | +6880.1 | 8.5 × 10⁻⁹ |
| r2 | probe | \|2,+1⟩→\|2′,+2⟩ | 1/6 | 0.73 | +6880.1 | 5.7 × 10⁻⁹ |
| h2 | F = 1 repumper | \|1,−1⟩→\|2′,−2⟩ | 1/2 | 1.79 | +1020.5 | 1.5 × 10⁻⁶ |
| i1 | F = 1 repumper | \|1,0⟩→\|1′,−1⟩ | 1/12 | 0.73 | +1837.1 | 7.9 × 10⁻⁸ |
| i2 | F = 1 repumper | \|1,0⟩→\|2′,−1⟩ | 1/4 | 1.27 | +1020.4 | 7.7 × 10⁻⁷ |
| j1 | F = 1 repumper | \|1,+1⟩→\|1′,0⟩ | 1/12 | 0.73 | +1837.0 | 7.9 × 10⁻⁸ |
| j2 | F = 1 repumper | \|1,+1⟩→\|2′,0⟩ | 1/12 | 0.73 | +1020.4 | 2.6 × 10⁻⁷ |
| s2 | F = 1 repumper | \|2,−1⟩→\|2′,−2⟩ | 1/6 | 1.04 | +7855.1 | 8.7 × 10⁻⁹ |
| t1 | F = 1 repumper | \|2,0⟩→\|1′,−1⟩ | 1/12 | 0.73 | +8671.7 | 3.6 × 10⁻⁹ |
| t2 | F = 1 repumper | \|2,0⟩→\|2′,−1⟩ | 1/4 | 1.27 | +7855.1 | 1.3 × 10⁻⁸ |
| u1 | F = 1 repumper | \|2,+1⟩→\|1′,0⟩ | 1/4 | 1.27 | +8671.8 | 1.1 × 10⁻⁸ |
| u2 | F = 1 repumper | \|2,+1⟩→\|2′,0⟩ | 1/4 | 1.27 | +7855.1 | 1.3 × 10⁻⁸ |
| v1 | F = 1 repumper | \|2,+2⟩→\|1′,+1⟩ | 1/2 | 1.79 | +8671.9 | 2.1 × 10⁻⁸ |
| v2 | F = 1 repumper | \|2,+2⟩→\|2′,+1⟩ | 1/6 | 1.04 | +7855.2 | 8.7 × 10⁻⁹ |
| k1 | F = 2 repumper | \|2,−2⟩→\|1′,−1⟩ | 1/2 | 7.51 | −113.0 | 2.2 × 10⁻³ |
| k2 | F = 2 repumper | \|2,−2⟩→\|2′,−1⟩ | 1/6 | 4.34 | −929.6 | 1.1 × 10⁻⁵ |
| l1 | F = 2 repumper | \|2,−1⟩→\|1′,0⟩ | 1/4 | 5.31 | −113.0 | 1.1 × 10⁻³ |
| l2 | F = 2 repumper | \|2,−1⟩→\|2′,0⟩ | 1/4 | 5.31 | −929.6 | 1.6 × 10⁻⁵ |
| m1 | F = 2 repumper | \|2,0⟩→\|1′,+1⟩ | 1/12 | 3.07 | −112.9 | 3.7 × 10⁻⁴ |
| m2 | F = 2 repumper | \|2,0⟩→\|2′,+1⟩ | 1/4 | 5.31 | −929.6 | 1.6 × 10⁻⁵ |
| n2 | F = 2 repumper | \|2,+1⟩→\|2′,+2⟩ | 1/6 | 4.34 | −929.6 | 1.1 × 10⁻⁵ |
| z1 | F = 2 repumper | \|1,−1⟩→\|1′,0⟩ | 1/12 | 3.07 | −6947.6 | 9.7 × 10⁻⁸ |
| z2 | F = 2 repumper | \|1,−1⟩→\|2′,0⟩ | 1/12 | 3.07 | −7764.2 | 7.8 × 10⁻⁸ |
| aa1 | F = 2 repumper | \|1,0⟩→\|1′,+1⟩ | 1/12 | 3.07 | −6947.6 | 9.7 × 10⁻⁸ |
| aa2 | F = 2 repumper | \|1,0⟩→\|2′,+1⟩ | 1/4 | 5.31 | −7764.3 | 2.3 × 10⁻⁷ |
| ab2 | F = 2 repumper | \|1,+1⟩→\|2′,+2⟩ | 1/2 | 7.51 | −7764.3 | 4.7 × 10⁻⁷ |

The arrow names the letter of Fig. 7.1 and the excited hyperfine level F′ that it reaches. D is the detuning of the tone from the transition in the field and the trap light, which shift it by +31.3 MHz (Stark) and by −0.1 to +0.1 MHz (Zeeman). The dipole factor is the line strength |⟨e|er_q|g⟩|² between the eigenstates for the polarization of the tone, in units of |⟨J = 1/2‖er‖J′ = 1/2⟩|², and s = 2Ω²/(Γ² + 4D²) is the saturation parameter. The tones: control (carrier, +z, σ⁻), probe (+1 sideband, −z, σ⁺), F = 1 repumper (+1 sideband, +z, σ⁻) and F = 2 repumper (carrier, −z, σ⁺). δ/2π = +24.84 kHz is the detuning of e2 minus that of c2. δ/2π = −57.43 kHz is the detuning of f2 minus that of d2. The dark state of |1,0⟩ and |2,+2⟩ through |2′,+1⟩ lies δ/2π = −0.06 MHz from two-photon resonance: the detuning of the probe on |1,0⟩→|2′,+1⟩ minus that of the control on |2,+2⟩→|2′,+1⟩. The visual cuts of Fig. 7.1 remove the D1 frequency, 377.107 463 380(11) THz (794.978 851 156(23) nm in vacuum), and the ground hyperfine splitting, 6.834 682 610 904 290(90) GHz, the literature values with their uncertainties in the last digits [D. A. Steck, *Rubidium 87 D Line Data*, revision 2.3.4 (2025), Tables 4 and 5, from G. P. Barwood et al., Appl. Phys. B **53**, 142 (1991) and S. Bize et al., Europhys. Lett. **45**, 558 (1999)].
<!-- end transitions -->

*Table 7.2. The transitions of Fig. 7.1, under the tone that drives each: the letter of its arrow and the excited hyperfine level it reaches, its dipole factor, Rabi frequency, detuning and saturation parameter, the couplings 6 to 9 GHz from resonance to the other ground hyperfine level included.*

### Parameters

<!-- begin parameters -->
| quantity | value | in this chapter |
|---|---|---|
| paths through F′ = 1, coherent | each Λ system also through \|1′,0⟩ or \|1′,+1⟩ | the master equation keeps both excited sublevels of each Λ system, and the two paths interfere |
<!-- end parameters -->

*Table 7.3. The parameters that this chapter adds or changes. Every other parameter keeps its value from the previous chapters, beginning with [Table 1.2](../01_three_level/README.md#parameters).*

## Optimum, tolerances and initial temperatures

### Optimum

<!-- begin optimum -->
| setting | value |
|---|---|
| initial internal state | \|F = 1, m_F = −1⟩, every other sublevel empty |
| initial temperature, radial and axial, and initial ⟨n⟩ | 200 µK, 30 µK, 1.680 |
| detuning of the control Δ/2π | 45.4 MHz |
| two-photon detuning of the tones δ/2π, and between the light-shifted clock states δ_eff/2π | +24.8 kHz, +25.8 kHz |
| control: Ω_c/2π | 7.51 MHz |
| probe: Ω_p/2π | 0.518 MHz |
| probe ratio Ω_p/Ω_c | 0.0689 |
| Ω²/[4ω_z(Δ + ω_z)] with Ω² = Ω_c² + Ω_p², which is 1 where the light shift δ₊ of the narrow dressed state of the three-level atom equals ω_z | 1.03 |
| magnetic field along the fiber axis B | +59 mG |
| AOM, passed twice by the backward beam: shift f_A, drive frequency \|f_A\|/2, diffraction order | −975 MHz, 487 MHz, −1 |
| back-reflection R, a setting of at most 0.5 | 0.50, at this bound |
| EOM: f_EOM, index β | 7810 MHz, 0.333 |
| forward power at the atoms | 0.125 µW |
| repumpers: detunings from \|1,+1⟩ → \|1′,0⟩ and \|2,−1⟩ → \|1′,0⟩ | +1837 MHz, −113 MHz |
| ⟨n⟩ after 10 ms | 5.2 × 10⁻³ |
| population outside the axial ground level after 10 ms, 1 − P₀ | 4.7 × 10⁻³ |
| stationary ⟨n⟩ | 4.5 × 10⁻³ |
<!-- end optimum -->

*Table 7.4. The optimum for the initial temperature of 200/30 µK, and the settings of the apparatus that realize it.*

### Map

![Optimization maps](images/fig2_map.png)

*__Fig. 7.2. Optimization maps.__ ⟨n⟩ after 10 ms (a) and in the stationary state (b) on a grid of <!--v:map_grid-->7 × 7<!--/v--> detunings and probe ratios around the optimum (star). The offset ε of the narrow resonance from the red sideband, δ_eff, f_A, R and B are held, so that the powers follow the detuning. White lines are contours.*

At small probe ratios the cooling does not reach its stationary value within 10 ms: the lowest stationary ⟨n⟩ of the map, <!--v:ss_low-->4.2 × 10⁻³<!--/v-->, lies at r = <!--v:ss_low_ratio-->0.0508<!--/v-->, a weaker probe than at the optimum after 10 ms, Ω_p/Ω_c = <!--v:ratio-->0.0689<!--/v-->.

### Comparison with chapter 6, and tolerances

With the frequencies and powers of the four tones, and the field, held at the optimum of chapter 6, the model of this chapter gives ⟨n⟩ after 10 ms = <!--v:n10_previous_config-->5.4 × 10⁻³<!--/v-->, against <!--v:n10_prev-->5.0 × 10⁻³<!--/v--> in the model of chapter 6 (Fig. 7.3a). The red sideband is then excited at <!--v:red_prev_here-->0.882<!--/v--> S₀, against <!--v:red-->0.893<!--/v--> S₀ at the optimum of this chapter, with S₀ = Ω_p²/Γ the peak rate of the probe transition alone. Re-optimizing lowers the detuning of the control from <!--v:Delta_prev-->49.0<!--/v--> to <!--v:Delta-->45.4<!--/v--> MHz and the probe ratio from <!--v:ratio_prev-->0.0707<!--/v--> to <!--v:ratio-->0.0689<!--/v-->, raises the field from <!--v:B_prev-->+52 mG<!--/v--> to <!--v:B-->+59 mG<!--/v-->, and brings ⟨n⟩ after 10 ms to <!--v:n10-->5.2 × 10⁻³<!--/v-->, a factor of <!--v:gain-->1.04<!--/v--> below the value with the tones of chapter 6 and <!--v:factor-->1.04<!--/v--> times the value of chapter 6 in its own model. The two-photon detuning δ_eff between the light-shifted clock states leaves out the light shift of the paths through F′ = 1, which this chapter makes coherent, so that the same probe has a coordinate δ_eff <!--v:delta_shift-->17<!--/v--> kHz higher here than in chapter 6. The two-photon detuning δ of the tones does not depend on this, and the search raises it from <!--v:delta_prev-->+11.6<!--/v--> to <!--v:delta-->+24.8<!--/v--> kHz.

A common change of the powers of the control and the probe by <!--v:power_step-->1.6<!--/v--> percent raises ⟨n⟩ after 10 ms by <!--v:power_tol-->2.2<!--/v--> percent, against <!--v:power_tol_prev-->1.9<!--/v--> percent in chapter 6 (Fig. 7.3b). Over ±<!--v:delta_span-->12<!--/v--> kHz around the optimum in δ_eff, ⟨n⟩ after 10 ms rises by at most <!--v:delta_flat-->3<!--/v--> percent (Fig. 7.3c). Along this scan the other coordinates of the search, ε among them, are held, so that the optical powers change with δ_eff. It is not a scan at fixed laboratory powers ([Known limitations](../docs/LIMITATIONS.md)).

![Cooling at the optimum and its tolerances](images/fig3_optimum.png)

*__Fig. 7.3. Cooling at the optimum and its tolerances.__ (a) ⟨n⟩ against time from 200/30 µK, at the optimum, and at the optimum of chapter 6 in its own model and, with its tones and field held, in the model of this chapter. (b, c) ⟨n⟩ after 10 ms and in the stationary state against a common change of the powers of the control and the probe, and against the two-photon detuning between the light-shifted clock states, around the optimum.*

### Cooling from each initial temperature

![Cooling from each initial temperature](images/fig4_dynamics.png)

*__Fig. 7.4. Cooling from 100/15, 200/30 and 400/60 µK.__ (a) ⟨n⟩ against time from each initial temperature, at its own optimum. (b) The populations P_n of the axial levels from 200/30 µK at its optimum, at <!--v:dynamics_times-->0, 0.3, 1, 3 and 10<!--/v--> ms.*

## Fano profile and the two Λ systems

### Fano profile

<!-- begin fano_text -->
![Fano profile of the dark state at the optimum](images/fig5_fano.png)

*__Fig. 7.5. The Fano profile of the dark state at the optimum, built from its resonances.__ The probe, at the offset ν from its frequency at the optimum, excites the atom through each dressed state with the amplitude A_j(ν) = r_j/(ν − λ_j) (Eq. 2 of [`core/spectrum.py`](../core/spectrum.py)). The amplitudes add to A(ν), and the excitation rate is S(ν) = −2 Im A(ν). (a) Modulus of the amplitude of each resonance and of their sum over the whole spectrum, in units of S₀/2, with S₀ = Ω_p²/Γ the peak rate of the probe transition alone (dotted). The shaded band is the range of (c) to (e). (b) Their phases, those of the response −A_j, which turn by π across each resonance. (c, d) The same around the carrier and the motional sidebands, on a modulus scale that shows the cancellation at the carrier. (e) The spectrum S(ν)/S₀ there, on a logarithmic scale, with its values at the carrier (ν = 0), at the red sideband (ν = +(E₁ − E₀)/ħ, which cools) and at the blue sideband (ν = −(E₁ − E₀)/ħ, which heats). The arrow marks the full width at half maximum of the narrow peak. In (e) the spectrum of the second Λ system is drawn in units of its own S₀.*

The broad resonances (mostly |1′,0⟩ and |2′,0⟩) are the probe transition, shifted by the control. The narrow one (mostly |2,+1⟩) is the F = 2 sublevel of the Λ system, which the control mixes with the excited state. The probe drives all of them from the same state and back, so their amplitudes add before the rate is taken, as those of two resonances do in a Fano profile (a, b). Below the narrow resonance its amplitude and that of the broad ones have nearly opposite phases (d). Where their moduli are equal they cancel (c): the atom is dark, and the probe does not excite the carrier. Above the narrow resonance its phase has turned by π, the amplitudes add, and the narrow peak appears. The best cancellation lies at ν/2π = +36.4 kHz, where the moduli are in the ratio 1.000 and the phases 1.000 π apart, and 2|A|/S₀ falls to 1.0 × 10⁻⁴.

The narrow peak lies −0.1 kHz from the red sideband at +299.2 kHz and is γ/2π = 38.5 kHz wide (full width at half maximum), 6.7 × 10⁻³ Γ. The red sideband is excited 834 times as strongly as the blue one (e). The narrow peak of the second Λ system, through |2′,+1⟩ and |1′,+1⟩, lies +0.6 kHz from the red sideband and is 25.9 kHz wide. It excites the red sideband 481 times as strongly as the blue one.
<!-- end fano_text -->

### The two paths of each Λ system

<!-- begin interference_text -->
![The two Λ systems](images/fig6_interference.png)

*__Fig. 7.6. The two Λ systems of the probe and the control at the optimum, in the representation of Fano.__ The colors are those of the level scheme: the clock system (vermilion) and the second system, translated by one unit of m (purple), each reaching its excited state through F′ = 2 and through F′ = 1. (a, b) The modulus of the amplitude of the path of each system through each excited sublevel, A_k(ν) = b_k[(ν − H)⁻¹b]_k with the Hamiltonian H and the probe couplings b of Eq. (1) of [`core/spectrum.py`](../core/spectrum.py), and of their sum A(ν), in units of S₀/2 of the probe transition of the clock system, around the carrier and the motional sidebands, and (c, d) their phases. (e) The spectrum S(ν) = −2 Im A(ν) of each system, and the sum of the two weighted by the populations of the systems after 10 ms at the optimum. (f) The weighted rates at the blue sideband, the carrier and the red sideband.*

The probe and the control drive two Λ systems at once, the clock system |1,−1⟩–|2′,0⟩–|2,+1⟩ and the second system |1,0⟩–|2′,+1⟩–|2,+2⟩, the same three sublevels translated by one unit of m, and each reaches its excited state through two paths, through F′ = 2 and through F′ = 1. The two paths of one system start and end in the same ground sublevels: their amplitudes add before the rate is taken, and they interfere (a to d). The ratio of the probe to the control coupling is +0.0689 and −0.0689 on the two paths of the clock system, and +0.1462 and −0.0487 on those of the second: of opposite signs, so that the superposition of the two ground sublevels that is dark on one path is bright on the other. Each path alone, without the decay of the F = 2 sublevel, has an exact dark state, where 2|A|/S₀ falls to zero within the precision of the search, below 10⁻⁹. With both paths, the sum falls at best to 9.9 × 10⁻⁵ for the clock system, at ν/2π = +36.4 kHz, and to 8.8 × 10⁻⁵ for the second, at +118.4 kHz.

Above the minimum of its sum each narrow amplitude turns by π and the narrow peak appears, shifted from that minimum by the control: by 261 kHz in the clock system, and by 181 kHz in the second, whose control leg has the dipole factor 1/6 against 1/4. The offset of the two minima makes up the difference, so that both narrow peaks lie on the red sideband, at ν/2π = +299.1 and +299.8 kHz against +299.2 kHz (e). The probe leg of the second system has the dipole factor 1/4 against 1/12, so that its peak is 2.67 S₀ high against 0.89 S₀, and each of its atoms is excited on the red sideband 3.0 times as fast.

The two systems never interfere with each other: they start from different ground sublevels, which the light along the axis does not connect, so that an atom is in one system or the other, and their rates add, weighted by the populations of the systems after 10 ms, 0.83 and 0.15. An atom passes from one system to the other only through an excitation and a spontaneous emission. The second system gives 36 percent of the weighted rate on the red sideband, which cools, and 49 percent of that on the blue sideband, which heats. At the carrier, 118 kHz from the minimum of its spectrum, it scatters 1.6 × 10⁻³ S₀ against 4.9 × 10⁻⁵ S₀ for the clock system, and gives 86 percent of the weighted rate (f).
<!-- end interference_text -->

**Compared with chapter 6.** In chapter 6, where the path through |1′,0⟩ is eliminated, the amplitude of the clock system without the decay of |2,+1⟩ falls to <!--v:depth_closed_prev-->zero within the precision of the search, below 10⁻⁹<!--/v-->. With the coherent path it falls at best to <!--v:depth_closed-->9.9 × 10⁻⁵<!--/v-->. The two coupling ratios of the clock system, <!--v:r2-->0.0689<!--/v--> through F′ = 2 and <!--v:r1-->−0.0689<!--/v--> through F′ = 1, are equal in modulus and opposite in sign ([Appendix B](APPENDIX.md)), so that no superposition of |1,−1⟩ and |2,+1⟩ is dark on both paths. The residual stays small because the path through F′ = 1 lies <!--v:hfs-->816.66<!--/v--> MHz further from resonance.

## Magnetic field

### Magnetic-field robustness

<!-- begin field_text -->
![Cooling against the magnetic field](images/fig7_field.png)

*__Fig. 7.7. Cooling against the magnetic field.__ ⟨n⟩ after 10 ms from 200/30 µK at the settings of the optimum. (a) Along the fiber axis, over ±4 G in steps of 0.25 G (dots), with the scans around the optimum merged. The dotted line marks the clock field of chapter 5, +3.229 G, where the clock transition is stationary in the field (it is not at the opposite sign), and the star the optimum. (b) Along the axis within ±30 mG of the optimum, in steps of 1 mG. (c) Against a transverse field at the axial field of the optimum. The dotted line is ⟨n⟩ without it. (d) Averaged over a quasi-static Gaussian field noise, along the axis (filled) or isotropic with the same rms in each Cartesian component (open), against the rms. The dotted line is ⟨n⟩ without noise. The dashed line is the same average at the other optimum of the search, B = +30.0 G.*

Along the axis, the field moves the two-photon resonance of the second Λ system against that of the clock pair by 1.40 MHz/G, while the narrow peak of the excitation spectrum is γ/2π = 38.5 kHz wide at half maximum, so that the cooling changes on a field scale of about 27 mG. The scans around the optimum resolve it in steps of 1 mG within ±30 mG and of 10 mG within ±250 mG. At the settings of the optimum, ⟨n⟩ after 10 ms for 1 G ≤ |B| ≤ 4 G is 18 to 32 times its value at the optimum field (Fig. 7.7a). Around the optimum, B = +0.059 G, it reaches 1.1 times its value at −10 mG and +10 mG, and reaches 2 times its value at −40 mG and +27 mG (b). A transverse field B_t tilts the quantization axis by arctan(B_t/|B|), so that each beam, σ along the fiber, acquires a π component and a component of the opposite σ along the field, which open transitions out of the dark state. In panel (c), a transverse field of 10 mG raises ⟨n⟩ after 10 ms by 4.4 percent, and one of 50 mG by a factor of 7.0.

Field noise slower than the 10 ms of cooling is quasi-static for each atom, and the averages of panel (d) treat all noise in this way. Drifts over seconds to hours, from the temperature and the currents of the laboratory, are of this kind, and a calibration of the field on the atoms, for instance by maximizing the cooling itself, removes them between runs. Noise at the line frequency, 50 or 60 Hz, changes the field within one cooling, so that for it the quasi-static average is an approximation. For scale, an unshielded laboratory typically shows field noise of order 1 to 10 mG at the line frequency, and a magnetic shield with active stabilization brings it to the order of 0.1 mG or below. The rms values of the averages, 0.1, 0.3, 1, 3, 10, 30 mG, span this range. Up to 3 mG rms the averages lie within 2 percent of ⟨n⟩ at the exact field. At 10 and 30 mG rms they are 1.11 and 2.3 times that value along the axis, and 1.23 and 6.9 times it for an isotropic noise (d). At the other optimum of the search, B = +30.0 G, the averages stay within 1 percent of their value at the smallest rms up to 30 mG rms (dashed).

These scans and averages re-tune the four tones at each field, so that the control and the probe keep their detunings from the shifted clock transitions and the two-photon detuning δ_eff between the light-shifted clock states, as an experiment recalibrated at each field would. Noise faster than any recalibration leaves the tones at their laboratory frequencies instead. With the tones held at their frequencies, powers and polarizations at the optimum (dash-dotted in b to d), ⟨n⟩ after 10 ms differs from its re-tuned value by at most 0.5 percent within ±30 mG and 347 percent against a transverse field of up to 200 mG, and the averages over a noise of up to 10 mG rms by at most 0.9 percent, so that the averages of panel (d) hold for both protocols up to there. At larger rms, where ⟨n⟩ has grown several times, they differ by up to 1.2 percent. With the tones held and the field reversed, B = −0.059 G, ⟨n⟩ after 10 ms is 2.92 × 10⁻², 5.6 times its value at the optimum: the two-photon resonance of the second Λ system then lies on the other side of that of the clock pair ([Design choices](../DESIGN.md#sign-of-the-field)).
<!-- end field_text -->

<!--v:doubling_text-->With the tones held at their frequencies at the optimum, ⟨n⟩ after 10 ms doubles under a quasi-static field noise of 13.6 mG rms in each Cartesian component or 24.9 mG rms along the axis, against 13.4 and 25.2 mG in [chapter 6](../06_second_dark_state/README.md): the paths through F′ = 1 change the tolerance to field noise by less than 2 percent.<!--/v-->

## Clock-state light shifts and scattering

<!-- begin processes_text -->
![Light shifts and scattering of the clock states](images/fig8_shifts.png)

*__Fig. 7.8. Light shifts and scattering of the clock states by each tone.__ At the optimum, through the couplings that the master equation eliminates. (a) The light shift of |1,−1⟩ (filled) and of |2,+1⟩ (hatched) by each tone and by the four together, and (b) the rate at which each tone excites them, on a logarithmic scale. A 0 marks a tone whose couplings to a clock state all lie in its coherent block, which the master equation keeps.*
<!-- end processes_text -->

Together the tones shift |1,−1⟩ by <!--v:shift_g1-->−4.0<!--/v--> kHz and |2,+1⟩ by <!--v:shift_g2-->−4.9<!--/v--> kHz (Fig. 7.8a). Through the same couplings the tones empty |1,−1⟩, the main component of the dark state, at <!--v:rate_g1-->5.3 × 10¹<!--/v--> s⁻¹, the largest share through the <!--v:dominant-->F = 1 repumper<!--/v-->, <!--v:rate_dominant-->2.8 × 10¹<!--/v--> s⁻¹ (Fig. 7.8b). After 10 ms a fraction <!--v:outside-->0.17<!--/v--> of the atoms is outside the clock pair, mostly in <!--v:outside_1-->|1,0⟩<!--/v--> (<!--v:outside_1_pop-->0.15<!--/v-->) and <!--v:outside_2-->|1,+1⟩<!--/v--> (<!--v:outside_2_pop-->0.01<!--/v-->).

## The optimum against the initial temperature

At the settings of the optimum for 200/30 µK, the initial temperatures of 100/15 and 400/60 µK reach ⟨n⟩ after 10 ms = <!--v:at_default_colder-->4.79 × 10⁻³<!--/v--> and <!--v:at_default_hotter-->6.29 × 10⁻³<!--/v-->. Their own optima lower these by factors of <!--v:gain_colder-->1.06<!--/v--> and <!--v:gain_hotter-->1.14<!--/v--> (Fig. 7.9b).

From 400/60 µK, which has more quanta to remove in 10 ms, the search chooses a stronger probe, which cools faster: from 100/15 to 400/60 µK the probe ratio rises from <!--v:ratio_colder-->0.0488<!--/v--> to <!--v:ratio_hotter-->0.0805<!--/v-->, and the width γ₊/2π of the narrow dressed state from <!--v:width_colder-->35.15<!--/v--> through <!--v:width-->38.69<!--/v--> to <!--v:width_hotter-->42.29<!--/v--> kHz (Fig. 7.9f, g).

<!-- begin starts_text -->
![The optimum against the initial temperature](images/fig9_starts.png)

*__Fig. 7.9. The optimum against the initial temperature.__ The optimum of each initial temperature, radial/axial, found by its own search. (a) The initial ⟨n⟩. (b) ⟨n⟩ after 10 ms and in the stationary state, and after 10 ms at the settings of the optimum for 200/30 µK (squares). (c) The fraction of atoms lost in 10 ms, with an upper bound where it lies below the resolution of the master equation. (d to i) The detuning Δ/2π of the control, its Rabi frequency Ω_c/2π, the probe ratio Ω_p/Ω_c, the width γ₊/2π of the narrow dressed state, the two-photon detuning δ_eff/2π between the light-shifted clock states and the frequency shift f_A of the backward beam. The back-reflection R is 0.50, at its bound, at every initial temperature.*
<!-- end starts_text -->

## Initial internal state

Every chapter starts each atom in \|1,−1⟩, one state of the clock pair, as after a complete optical pumping, which the model does not include. The tones themselves pump an atom from the other sublevels: the control empties \|2,−1⟩, \|2,0⟩ and \|2,+2⟩, the probe \|1,+1⟩, and the F = 2 repumper \|2,−2⟩, while \|1,0⟩ is cooled by the second Λ system where it is ([Design choices](../DESIGN.md#sign-of-the-acousto-optic-frequency-shift)). Started from mixtures over several sublevels, at the optimum for 200/30 µK the atom reaches a ⟨n⟩ after 10 ms <!--v:start_low-->+8<!--/v--> to <!--v:start_high-->+10<!--/v--> percent higher (Fig. 7.10b): the pumping slows the first millisecond of the cooling (a), and the clock pair holds a few percent fewer atoms after 10 ms (c).

<!-- begin start_states_text -->
![Four initial internal states](images/fig10_start_states.png)

*__Fig. 7.10. Four initial internal states.__ At the optimum for 200/30 µK, from |1,−1⟩ and from equal mixtures without coherence over the three sublevels of F = 1, the five of F = 2 and all eight ground sublevels, each with the thermal axial distribution of 200/30 µK (`python run.py start_states`, core.manifold.run_start_states). (a) ⟨n⟩ from each mixture relative to ⟨n⟩ from |1,−1⟩, against time. (b) The change of ⟨n⟩ (filled) and of the population 1 − P₀ outside the axial ground level (hatched) after 10 ms, against the start in |1,−1⟩. (c) The population of the clock pair after 10 ms.*
<!-- end start_states_text -->

## Search with the opposite sign of f_A

The search repeated from the mirrored setting, with the frequency shift of the acousto-optic modulator (AOM) at f_A > 0, converges after <!--v:other_iterations-->165<!--/v--> iterations at f_A = <!--v:aom_other-->+980<!--/v--> MHz, driven at <!--v:drive_other-->490<!--/v--> MHz, with ⟨n⟩ after 10 ms = <!--v:n10_other-->2.1 × 10⁻²<!--/v-->, <!--v:other_factor-->4.1<!--/v--> times the optimum. Two of its settings end on the bounds of their searched ranges: ε at <!--v:eps_other-->−50<!--/v--> kHz, and δ_eff at <!--v:deff_other-->+300<!--/v--> kHz, <!--v:deff_gap-->1.2<!--/v--> kHz below the axial trap frequency ω_z/2π = <!--v:omega_z-->301.24<!--/v--> kHz, where the two tones approach the resonance of Raman sideband cooling, a scheme this study does not search. With f_A > 0 the F = 2 repumper lies above F′ = 2, far from every F = 2 transition, so that \|2,−2⟩, which only it can empty, is emptied slowly ([Design choices](../DESIGN.md#sign-of-the-acousto-optic-frequency-shift)), and f_A < 0 remains the better sign within the searched ranges.

## The optimum at high field

<!-- begin highfield -->
Every photon that the clock pair scatters leaves the atom in |2′,0⟩, which decays out of the clock pair two times in three, into |1,0⟩, |1,+1⟩ or |2,−1⟩ ([Sect. 0.18](../00_theory/README.md#018-leaks-out-of-the-clock-pair-and-repumpers)). An atom in one of these sublevels is not cooled, and the photons that return it to the clock pair heat it. The magnetic field decides how fast it returns, and ⟨n⟩ after 10 ms has two minima against the field (Fig. 7.12a). Near +59 mG the second Λ system, whose ground sublevel is |1,0⟩, cools the atoms that land there where they are ([Fano profile and the two Λ systems](#fano-profile-and-the-two-λ-systems)). Near +30.0 G the Zeeman shifts bring the probe and the control close to the transitions out of the leak sublevels, and the cooling light itself returns the atoms to the clock pair. Between the two, at 1 G, neither happens: with the settings of the optimum near zero field and of the optimum at high field, ⟨n⟩ after 10 ms is 30 and 31 times its value at the optimum, and 8.7 percent and 12 percent of the atoms are outside the clock pair after 10 ms (Fig. 7.12a, b).

The search that begins at the optimum at high field of chapter 6, within ±50 G, converges at B = +30.0 G, with ⟨n⟩ after 10 ms = 8.2 × 10⁻³, 1.58 times that of the optimum near zero field, and 99.4 percent of the atoms in the axial ground level (Table 7.5). Apart from the field, its settings differ little from those of the optimum near zero field: the control is detuned by Δ/2π = 42.7 MHz, against 45.4 MHz, and the Zeeman energy μ_B B/h = 42.0 MHz is close to it, the condition μ_B B = ħΔ that [Sect. 0.23](../00_theory/README.md#023-the-optimum-at-high-field) derives.

| | near zero field | at high field |
|---|---|---|
| field B | +59 mG | +30.0 G |
| ⟨n⟩ after 10 ms | 5.2 × 10⁻³ | 8.2 × 10⁻³ |
| ⟨n⟩ in the stationary state | 4.5 × 10⁻³ | 7.7 × 10⁻³ |
| atoms in the axial ground level after 10 ms | 99.5 percent | 99.4 percent |
| atoms outside the clock pair after 10 ms | 17 percent | 0.89 percent |
| detuning of the control Δ/2π | 45.4 MHz | 42.7 MHz |
| probe ratio Ω_p/Ω_c | 0.0689 | 0.0695 |
| control and probe: Ω_c/2π, Ω_p/2π | 7.51 MHz, 0.518 MHz | 7.43 MHz, 0.517 MHz |
| two-photon detuning of the tones δ/2π | +24.8 kHz | +38.6 kHz |
| EOM: frequency f_EOM, index β | 7810 MHz, 0.333 | 7731 MHz, 0.323 |
| frequency shift f_A of the AOM, its drive frequency \|f_A\|/2 | −975 MHz, 487 MHz | −896 MHz, 448 MHz |
| back-reflection R | 0.50 | 0.50 |
| forward power at the atoms | 0.125 µW | 0.125 µW |
| common change of the powers that raises ⟨n⟩ after 10 ms by 10 percent | −3.4/+3.3 percent | ±3.6 percent |
| change of δ_eff that raises ⟨n⟩ after 10 ms by 10 percent | beyond ±12 kHz | beyond ±12 kHz |

*Table 7.5. The optimum near zero field and the optimum at high field, for the initial temperature of 200/30 µK (radial/axial), with every atom initially in |F = 1, m_F = −1⟩.*

![The level scheme at the optimum at high field](images/fig11_highfield.png)

*__Fig. 7.11. The level scheme at the optimum at high field.__ At B = +30.0 G, drawn as Fig. 7.1, with the population of each sublevel after 10 ms. Red marks the transitions out of the sublevels into which the atoms leak, which the Zeeman shifts bring within 13 to 29 MHz of the tones, against 42.7 MHz for the transitions of the clock pair.*

| arrow | tone | transition | dipole | Ω/2π (MHz) | D/2π (MHz) | s |
|---|---|---|---|---|---|---|
| a2 | control | \|2,−1⟩→\|2′,−2⟩ | 0.1698 | 6.22 | +14.8 | 8.4 × 10⁻² |
| b1 | control | \|2,0⟩→\|1′,−1⟩ | 0.0888 | 4.50 | +831.8 | 1.5 × 10⁻⁵ |
| b2 | control | \|2,0⟩→\|2′,−1⟩ | 0.2486 | 7.52 | +28.8 | 3.4 × 10⁻² |
| c1 | control | \|2,+1⟩→\|1′,0⟩ | 0.2601 | 7.69 | +859.8 | 4.0 × 10⁻⁵ |
| c2 | control | \|2,+1⟩→\|2′,0⟩ | 0.2429 | 7.43 | +42.7 | 1.5 × 10⁻² |
| d1 | control | \|2,+2⟩→\|1′,+1⟩ | 0.5084 | 10.76 | +887.6 | 7.3 × 10⁻⁵ |
| d2 | control | \|2,+2⟩→\|2′,+1⟩ | 0.1583 | 6.00 | +56.6 | 5.6 × 10⁻³ |
| w2 | control | \|1,−1⟩→\|2′,−2⟩ | 0.4969 | 10.63 | −6778.2 | 1.2 × 10⁻⁶ |
| x1 | control | \|1,0⟩→\|1′,−1⟩ | 0.0867 | 4.44 | −6003.4 | 2.7 × 10⁻⁷ |
| x2 | control | \|1,0⟩→\|2′,−1⟩ | 0.2426 | 7.43 | −6806.4 | 6.0 × 10⁻⁷ |
| y1 | control | \|1,+1⟩→\|1′,0⟩ | 0.0846 | 4.39 | −6017.3 | 2.7 × 10⁻⁷ |
| y2 | control | \|1,+1⟩→\|2′,0⟩ | 0.0790 | 4.24 | −6834.5 | 1.9 × 10⁻⁷ |
| e1 | probe | \|1,−1⟩→\|1′,0⟩ | 0.0820 | 0.50 | +859.8 | 1.7 × 10⁻⁷ |
| e2 | probe | \|1,−1⟩→\|2′,0⟩ | 0.0878 | 0.52 | +42.7 | 7.3 × 10⁻⁵ |
| f1 | probe | \|1,0⟩→\|1′,+1⟩ | 0.0801 | 0.49 | +845.7 | 1.7 × 10⁻⁷ |
| f2 | probe | \|1,0⟩→\|2′,+1⟩ | 0.2573 | 0.88 | +14.7 | 1.8 × 10⁻³ |
| g2 | probe | \|1,+1⟩→\|2′,+2⟩ | 0.5030 | 1.24 | −13.1 | 4.2 × 10⁻³ |
| o1 | probe | \|2,−2⟩→\|1′,−1⟩ | 0.4912 | 1.22 | +7624.6 | 1.3 × 10⁻⁸ |
| o2 | probe | \|2,−2⟩→\|2′,−1⟩ | 0.1755 | 0.73 | +6821.5 | 5.7 × 10⁻⁹ |
| p1 | probe | \|2,−1⟩→\|1′,0⟩ | 0.2399 | 0.85 | +7652.9 | 6.2 × 10⁻⁹ |
| p2 | probe | \|2,−1⟩→\|2′,0⟩ | 0.2570 | 0.88 | +6835.7 | 8.4 × 10⁻⁹ |
| q1 | probe | \|2,0⟩→\|1′,+1⟩ | 0.0782 | 0.49 | +7680.9 | 2.0 × 10⁻⁹ |
| q2 | probe | \|2,0⟩→\|2′,+1⟩ | 0.2510 | 0.87 | +6849.9 | 8.1 × 10⁻⁹ |
| r2 | probe | \|2,+1⟩→\|2′,+2⟩ | 0.1636 | 0.71 | +6864.0 | 5.3 × 10⁻⁹ |
| h2 | F = 1 repumper | \|1,−1⟩→\|2′,−2⟩ | 0.4969 | 1.74 | +952.9 | 1.7 × 10⁻⁶ |
| i1 | F = 1 repumper | \|1,0⟩→\|1′,−1⟩ | 0.0867 | 0.73 | +1727.7 | 8.8 × 10⁻⁸ |
| i2 | F = 1 repumper | \|1,0⟩→\|2′,−1⟩ | 0.2426 | 1.21 | +924.7 | 8.6 × 10⁻⁷ |
| j1 | F = 1 repumper | \|1,+1⟩→\|1′,0⟩ | 0.0846 | 0.72 | +1713.8 | 8.8 × 10⁻⁸ |
| j2 | F = 1 repumper | \|1,+1⟩→\|2′,0⟩ | 0.0790 | 0.69 | +896.6 | 3.0 × 10⁻⁷ |
| s2 | F = 1 repumper | \|2,−1⟩→\|2′,−2⟩ | 0.1698 | 1.02 | +7745.9 | 8.6 × 10⁻⁹ |
| t1 | F = 1 repumper | \|2,0⟩→\|1′,−1⟩ | 0.0888 | 0.74 | +8562.9 | 3.7 × 10⁻⁹ |
| t2 | F = 1 repumper | \|2,0⟩→\|2′,−1⟩ | 0.2486 | 1.23 | +7759.9 | 1.3 × 10⁻⁸ |
| u1 | F = 1 repumper | \|2,+1⟩→\|1′,0⟩ | 0.2601 | 1.26 | +8590.9 | 1.1 × 10⁻⁸ |
| u2 | F = 1 repumper | \|2,+1⟩→\|2′,0⟩ | 0.2429 | 1.22 | +7773.8 | 1.2 × 10⁻⁸ |
| v1 | F = 1 repumper | \|2,+2⟩→\|1′,+1⟩ | 0.5084 | 1.76 | +8618.7 | 2.1 × 10⁻⁸ |
| v2 | F = 1 repumper | \|2,+2⟩→\|2′,+1⟩ | 0.1583 | 0.98 | +7787.7 | 7.9 × 10⁻⁹ |
| k1 | F = 2 repumper | \|2,−2⟩→\|1′,−1⟩ | 0.4912 | 7.48 | −106.5 | 2.5 × 10⁻³ |
| k2 | F = 2 repumper | \|2,−2⟩→\|2′,−1⟩ | 0.1755 | 4.47 | −909.6 | 1.2 × 10⁻⁵ |
| l1 | F = 2 repumper | \|2,−1⟩→\|1′,0⟩ | 0.2399 | 5.23 | −78.3 | 2.2 × 10⁻³ |
| l2 | F = 2 repumper | \|2,−1⟩→\|2′,0⟩ | 0.2570 | 5.41 | −895.4 | 1.8 × 10⁻⁵ |
| m1 | F = 2 repumper | \|2,0⟩→\|1′,+1⟩ | 0.0782 | 2.98 | −50.2 | 1.8 × 10⁻³ |
| m2 | F = 2 repumper | \|2,0⟩→\|2′,+1⟩ | 0.2510 | 5.34 | −881.2 | 1.8 × 10⁻⁵ |
| n2 | F = 2 repumper | \|2,+1⟩→\|2′,+2⟩ | 0.1636 | 4.31 | −867.1 | 1.2 × 10⁻⁵ |
| z1 | F = 2 repumper | \|1,−1⟩→\|1′,0⟩ | 0.0820 | 3.05 | −6871.3 | 9.9 × 10⁻⁸ |
| z2 | F = 2 repumper | \|1,−1⟩→\|2′,0⟩ | 0.0878 | 3.16 | −7688.4 | 8.5 × 10⁻⁸ |
| aa1 | F = 2 repumper | \|1,0⟩→\|1′,+1⟩ | 0.0801 | 3.02 | −6885.4 | 9.6 × 10⁻⁸ |
| aa2 | F = 2 repumper | \|1,0⟩→\|2′,+1⟩ | 0.2573 | 5.41 | −7716.4 | 2.5 × 10⁻⁷ |
| ab2 | F = 2 repumper | \|1,+1⟩→\|2′,+2⟩ | 0.5030 | 7.57 | −7744.2 | 4.8 × 10⁻⁷ |

The arrow names the letter of Fig. 7.11 and the excited hyperfine level F′ that it reaches. D is the detuning of the tone from the transition in the field and the trap light, which shift it by +31.3 MHz (Stark) and by −49.2 to +48.8 MHz (Zeeman). The dipole factor is the line strength |⟨e|er_q|g⟩|² between the eigenstates for the polarization of the tone, in units of |⟨J = 1/2‖er‖J′ = 1/2⟩|², and s = 2Ω²/(Γ² + 4D²) is the saturation parameter. The tones: control (carrier, +z, σ⁻), probe (+1 sideband, −z, σ⁺), F = 1 repumper (+1 sideband, +z, σ⁻) and F = 2 repumper (carrier, −z, σ⁺). δ/2π = +38.56 kHz is the detuning of e2 minus that of c2. The dark state of |1,0⟩ and |2,+2⟩ through |2′,+1⟩ lies δ/2π = −41.89 MHz from two-photon resonance: the detuning of the probe on |1,0⟩→|2′,+1⟩ minus that of the control on |2,+2⟩→|2′,+1⟩. The visual cuts of Fig. 7.11 remove the D1 frequency, 377.107 463 380(11) THz (794.978 851 156(23) nm in vacuum), and the ground hyperfine splitting, 6.834 682 610 904 290(90) GHz, the literature values with their uncertainties in the last digits [D. A. Steck, *Rubidium 87 D Line Data*, revision 2.3.4 (2025), Tables 4 and 5, from G. P. Barwood et al., Appl. Phys. B **53**, 142 (1991) and S. Bize et al., Europhys. Lett. **45**, 558 (1999)].

*Table 7.6. The transitions of Fig. 7.11 at the optimum at high field, as Table 7.2 gives them near zero field.*

Near zero field the Zeeman shifts are tens of kilohertz, and every transition of the probe and the control lies at nearly the same detuning Δ. At +30.0 G they are 21 MHz per unit of m in the ground state, μ_B B/2h, and 7 MHz in F′ = 2, μ_B B/6h (Fig. 7.11), and they separate the transitions by tens of megahertz. The probe then lies −13.1 MHz from |1,+1⟩ → |2′,+2⟩ and +14.7 MHz from |1,0⟩ → |2′,+1⟩, and the control +14.8 MHz from |2,−1⟩ → |2′,−2⟩ and +28.8 MHz from |2,0⟩ → |2′,−1⟩, while both stay 42.7 MHz from the transitions of the clock pair. Closer to resonance, the tones scatter the atoms out of the leak sublevels several times faster than near zero field, while the dark state of the clock pair keeps the detuning that sets its narrow resonance. The second Λ system, 42 MHz from its two-photon resonance, no longer cools.

![The two optima of the field](images/fig12_two_optima.png)

*__Fig. 7.12. The two optima of the field.__ (a) ⟨n⟩ after 10 ms against the axial field, with every other setting of the optimum near zero field (solid) or of the optimum at high field (dashed) held, referred to the transitions shifted at each field, and the two optima (stars). (b) The population outside the clock pair after 10 ms, the same way. (c) ⟨n⟩ against time at each optimum, and its stationary value (dotted). (d) The populations of |1,0⟩, |1,+1⟩ and |2,−1⟩, into which |2′,0⟩ decays out of the clock pair, against time at each optimum. (e, f) ⟨n⟩ after 10 ms, relative to its value at each optimum, against a common change of the powers of the control and the probe, and against the two-photon detuning δ_eff between the light-shifted clock states, every other setting held. The gray line marks a rise by 10 percent.*

The populations of Fig. 7.12d show the two mechanisms. Near zero field |1,0⟩ fills to 30 percent of the atoms at 1.2 ms and keeps 15 percent after 10 ms, where the second Λ system cools them. At high field it holds at most 16 percent, at 0.13 ms, and 0.38 percent after 10 ms, and |1,+1⟩ and |2,−1⟩ stay below 6.2 percent and 0.32 percent: the tones return the atoms that leak to the clock pair instead of cooling them where they land. After 1 ms ⟨n⟩ is 2.6 × 10⁻¹ at high field and 1.4 × 10⁻¹ near zero field (Fig. 7.12c). A common change of the powers by ±3.6 percent, or of δ_eff by more than 12 kHz, raises ⟨n⟩ after 10 ms by 10 percent at high field, against −3.4/+3.3 percent and more than 12 kHz near zero field (Fig. 7.12e, f).

With the tones held at their frequencies, the axial field at high field may move by −0.61/+0.55 G before ⟨n⟩ after 10 ms rises by 10 percent, whereas near zero field it rises by 10 percent when the field moves by −10/+9 mG ([Magnetic field](#magnetic-field)). A field of 1 G across the axis lowers ⟨n⟩ after 10 ms at high field by 9.0 percent.

The sign of the field matters here as well. Reversed, at B = −30.0 G, with every other setting referred to the shifted transitions, the Zeeman shifts move the tones away from the leak transitions, and ⟨n⟩ after 10 ms is 9.0 × 10⁻¹.

Averaged over a quasi-static field noise of up to 30 mG rms, along the axis or in every direction, ⟨n⟩ after 10 ms at high field changes by less than 0.1 percent ([Magnetic field](#magnetic-field)).

At high field the dark state of the clock pair keeps its Fano profile, with its narrow peak 0.3 kHz below the red sideband (Fig. 7.13). The second Λ system, 42 MHz from its two-photon resonance, has no narrow peak near the motional sidebands of the clock pair, and the figure leaves it out. Fig. 7.14 gives the light shifts and the scattering of the clock states by each tone there.

![Fano profile of the dark state at the optimum at high field](images/fig13_highfield_fano.png)

*__Fig. 7.13. The Fano profile of the dark state at the optimum at high field, built from its resonances.__ The probe, at the offset ν from its frequency at the optimum, excites the atom through each dressed state with the amplitude A_j(ν) = r_j/(ν − λ_j) (Eq. 2 of [`core/spectrum.py`](../core/spectrum.py)). The amplitudes add to A(ν), and the excitation rate is S(ν) = −2 Im A(ν). (a) Modulus of the amplitude of each resonance and of their sum over the whole spectrum, in units of S₀/2, with S₀ = Ω_p²/Γ the peak rate of the probe transition alone (dotted). The shaded band is the range of (c) to (e). (b) Their phases, those of the response −A_j, which turn by π across each resonance. (c, d) The same around the carrier and the motional sidebands, on a modulus scale that shows the cancellation at the carrier. (e) The spectrum S(ν)/S₀ there, on a logarithmic scale, with its values at the carrier (ν = 0), at the red sideband (ν = +(E₁ − E₀)/ħ, which cools) and at the blue sideband (ν = −(E₁ − E₀)/ħ, which heats). The arrow marks the full width at half maximum of the narrow peak.*

The broad resonances (mostly |1′,0⟩ and |2′,0⟩) are the probe transition, shifted by the control. The narrow one (mostly |2,+1⟩) is the F = 2 sublevel of the Λ system, which the control mixes with the excited state. The probe drives all of them from the same state and back, so their amplitudes add before the rate is taken, as those of two resonances do in a Fano profile (a, b). Below the narrow resonance its amplitude and that of the broad ones have nearly opposite phases (d). Where their moduli are equal they cancel (c): the atom is dark, and the probe does not excite the carrier. Above the narrow resonance its phase has turned by π, the amplitudes add, and the narrow peak appears. The best cancellation lies at ν/2π = +21.7 kHz, where the moduli are in the ratio 1.000 and the phases 1.000 π apart, and 2|A|/S₀ falls to 1.0 × 10⁻⁴.

The narrow peak lies −0.3 kHz from the red sideband at +299.2 kHz and is γ/2π = 42.6 kHz wide (full width at half maximum), 7.4 × 10⁻³ Γ. The red sideband is excited 810 times as strongly as the blue one (e).

![Light shifts and scattering of the clock states](images/fig14_highfield_shifts.png)

*__Fig. 7.14. Light shifts and scattering of the clock states by each tone.__ At the optimum at high field, through the couplings that the master equation eliminates. (a) The light shift of |1,−1⟩ (filled) and of |2,+1⟩ (hatched) by each tone and by the four together, and (b) the rate at which each tone excites them, on a logarithmic scale. Every tone also drives the clock state of the other ground hyperfine level, 6 to 9 GHz from resonance: these couplings shift |1,−1⟩ by −4.83 kHz, through the control and the F = 2 repumper, and |2,+1⟩ by +0.11 kHz, through the probe and the F = 1 repumper. A 0 marks a tone whose couplings to a clock state all lie in its coherent block, which the master equation keeps.*
<!-- end highfield -->

[Chapter 8](../08_cloud/README.md) spreads the atoms across the fiber core, where the lattice and the cooling beams are weaker.

The derivations behind this chapter are in its [appendix](APPENDIX.md), and its numerical checks in its [validation](VALIDATION.md).
