# 5. Zeeman and Stark shifts

<!-- begin nav -->
[← 4. Single-laser tone generation](../04_eom_aom/README.md) · [All chapters](../README.md#the-refinements-chapter-by-chapter) · [Index](../INDEX.md) · [6. Second dark resonance →](../06_second_dark_state/README.md)
<!-- end nav -->

Chapters 1 to 4 take the sublevels without magnetic field and lattice light. This chapter adds both, and diagonalizes the hyperfine, Zeeman and Stark terms together. A field of B = <!--v:B-->3.229<!--/v--> G along the fiber axis makes the frequency of the clock pair |1,−1⟩ ↔ |2,+1⟩ in the lattice stationary in B, and the lattice of depth U/h = <!--v:U-->11.19<!--/v--> MHz shifts the ground and excited sublevels by different amounts. The optimum of chapter 4 stays nearly in place: re-optimizing lowers the detuning Δ/2π of the control from <!--v:Delta_prev-->28.5<!--/v--> to <!--v:Delta-->23.7<!--/v--> MHz, and ⟨n⟩ after 10 ms by a further factor of <!--v:gain-->1.05<!--/v--> (Table 5.1).

<!-- begin result -->
With the settings optimized for the initial temperature of 200/30 µK (radial/axial), the mean axial occupation ⟨n⟩ falls from 1.680 to 2.5 × 10⁻² in 10 ms, and 98 percent of the atoms end in the axial ground level. The refinement of this chapter alone, at the settings of the optimum of chapter 4, lowers ⟨n⟩ after 10 ms by 19 percent, from 3.3 × 10⁻² to 2.6 × 10⁻², and re-optimizing the settings brings it to 2.5 × 10⁻² (Table 5.1).
<!-- end result -->

<!-- begin summary -->
| | chapter 4 | chapter 5 |
|---|---|---|
| ⟨n⟩ after 10 ms, model of chapter 4 | 3.3 × 10⁻² | — |
| ⟨n⟩ after 10 ms, model of chapter 5 | 2.6 × 10⁻² | 2.5 × 10⁻² |
| detuning of the control Δ/2π | 28.5 MHz | 23.7 MHz |
| two-photon detuning of the tones δ/2π | +15.7 kHz | +14.7 kHz |
| axial magnetic field B | none | +3.229 G, held at the clock field |
| EOM: frequency f_EOM, index β | 7760 MHz, 0.550 | 7735 MHz, 0.451 |
| frequency shift f_A of the AOM, its drive frequency \|f_A\|/2 | −925 MHz, 462 MHz | −900 MHz, 450 MHz |
| back-reflection R | 0.50 | 0.50 |
| forward power at the atoms | 0.088 µW | 0.070 µW |
<!-- end summary -->

*Table 5.1. The optima of chapters 4 and 5 for the initial temperature of <!--v:T_radial-->200<!--/v-->/<!--v:T_axial-->30<!--/v--> µK (radial/axial), with every atom initially in |F = 1, m_F = −1⟩.*

<!-- begin contents -->
**Contents:** [Model and parameters](#model-and-parameters) · [Optimum, tolerances and initial temperatures](#optimum-tolerances-and-initial-temperatures) · [Fano profile](#fano-profile) · [Clock-state light shifts and scattering](#clock-state-light-shifts-and-scattering) · [The optimum against the initial temperature](#the-optimum-against-the-initial-temperature)
<!-- end contents -->

## Model and parameters

### Shifted sublevels

A field of B = <!--v:B-->3.229<!--/v--> G along the fiber axis is the field at which the clock-pair frequency |1,−1⟩ ↔ |2,+1⟩ in the lattice is stationary in B, so field noise does not shift it to first order ([Appendix B](APPENDIX.md#b-clock-field)). The lattice of depth U/h = <!--v:U-->11.19<!--/v--> MHz shifts the ground and excited sublevels by different amounts, and the two ground hyperfine levels by slightly different amounts. The hyperfine, Zeeman and Stark terms are diagonalized together, and every energy and dipole matrix element of the chapter 4 model is taken from the diagonalization ([Appendix A](APPENDIX.md#a-hyperfine-zeeman-and-stark-terms)). The four tones remain those of one laser, with the settings of chapter 4.

The field splits the sublevels of each hyperfine level by about 0.7 MHz/G in the ground state and 0.23 MHz/G in F′ = 2. The lattice shifts the ground state down by U and the excited state up by |α(5P₁/₂)/α(5S₁/₂)|U (Appendix A). The detuning Δ is referred to the shifted transition |2,+1⟩ → |2′,0⟩, and Table 5.2 gives the detuning of every transition from its shifted frequency, and its notes the Stark and Zeeman shifts of the transitions. At the clock field the two clock states shift by the same amount to first order, and the lattice light shifts the two ground hyperfine levels nearly equally. The clock Λ system and its narrow resonance are therefore those of chapter 4 with the detuning referred to the shifted transition.

The second Λ system of chapter 3, |1,0⟩ → |2′,+1⟩ ← |2,+2⟩, is detuned from two-photon resonance by <!--v:second-->4.5<!--/v--> MHz, far outside the narrow resonance. The incoherent treatment of that system, imposed by construction in chapters 3 and 4, thus becomes a valid approximation.

### Level scheme and transitions

![The D1 manifold with the Zeeman and Stark shifts at the optimum](images/fig1_scheme.png)

*__Fig. 5.1. The D1 manifold with the Zeeman and Stark shifts at the optimum.__ The optimum of [Table 5.4](#optimum), with the sublevels shifted by the field and the lattice light. (a) The scheme, with the settings of the electro-optic modulator (EOM) and the acousto-optic modulator (AOM) above it. The gray figures next to the sublevels are their populations after 10 ms at the optimum. An excited sublevel outside the coherent Λ system holds the population that the adiabatically eliminated couplings drive into it. Each tone also drives the other ground hyperfine level, about 6.8 GHz from resonance: the arrows of these couplings end in the bands beyond the cuts above and below 5P₁/₂. (b to e) Each hyperfine level enlarged, with the energies relative to the level without field and trap light (dotted) on the scale at the right: the Zeeman splitting, the Stark shift of the lattice light (gray arrow), and the virtual levels of the tones with the arrows that reach them, drawn with the slope they have in (a) and therefore steeper by the enlargement. The distances of the virtual levels from the sublevels are the detunings of Table 5.2, and a label at the edge of a panel names a virtual level that lies beyond the panel. <!--v:annotations-->Red marks what this chapter adds: the Stark shift of F′ = 1 in panel (c) and the Zeeman splitting of its sublevels.<!--/v-->*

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
| w2 | control | \|1,−1⟩→\|2′,−2⟩ | 1/2 | 7.76 | −6809.5 | 6.5 × 10⁻⁷ |
| x1 | control | \|1,0⟩→\|1′,−1⟩ | 1/12 | 3.18 | −5997.3 | 1.4 × 10⁻⁷ |
| x2 | control | \|1,0⟩→\|2′,−1⟩ | 1/4 | 5.48 | −6812.5 | 3.2 × 10⁻⁷ |
| y1 | control | \|1,+1⟩→\|1′,0⟩ | 1/12 | 3.17 | −5998.8 | 1.4 × 10⁻⁷ |
| y2 | control | \|1,+1⟩→\|2′,0⟩ | 1/12 | 3.16 | −6815.5 | 1.1 × 10⁻⁷ |
| e1 | probe | \|1,−1⟩→\|1′,0⟩ | 1/12 | 0.52 | +840.4 | 1.9 × 10⁻⁷ |
| e2 | probe | \|1,−1⟩→\|2′,0⟩ | 1/12 | 0.52 | +23.7 | 2.4 × 10⁻⁴ |
| f1 | probe | \|1,0⟩→\|1′,+1⟩ | 1/12 | 0.52 | +838.9 | 1.9 × 10⁻⁷ |
| f2 | probe | \|1,0⟩→\|2′,+1⟩ | 1/4 | 0.90 | +20.7 | 9.3 × 10⁻⁴ |
| g2 | probe | \|1,+1⟩→\|2′,+2⟩ | 1/2 | 1.27 | +17.7 | 2.5 × 10⁻³ |
| o1 | probe | \|2,−2⟩→\|1′,−1⟩ | 1/2 | 1.27 | +7667.5 | 1.4 × 10⁻⁸ |
| o2 | probe | \|2,−2⟩→\|2′,−1⟩ | 1/6 | 0.74 | +6852.4 | 5.8 × 10⁻⁹ |
| p1 | probe | \|2,−1⟩→\|1′,0⟩ | 0.2489 | 0.90 | +7670.6 | 6.8 × 10⁻⁹ |
| p2 | probe | \|2,−1⟩→\|2′,0⟩ | 1/4 | 0.90 | +6853.9 | 8.6 × 10⁻⁹ |
| q1 | probe | \|2,0⟩→\|1′,+1⟩ | 1/12 | 0.52 | +7673.6 | 2.3 × 10⁻⁹ |
| q2 | probe | \|2,0⟩→\|2′,+1⟩ | 1/4 | 0.90 | +6855.4 | 8.6 × 10⁻⁹ |
| r2 | probe | \|2,+1⟩→\|2′,+2⟩ | 1/6 | 0.73 | +6856.9 | 5.7 × 10⁻⁹ |
| h2 | F = 1 repumper | \|1,−1⟩→\|2′,−2⟩ | 1/2 | 1.80 | +925.2 | 1.9 × 10⁻⁶ |
| i1 | F = 1 repumper | \|1,0⟩→\|1′,−1⟩ | 1/12 | 0.73 | +1737.4 | 8.9 × 10⁻⁸ |
| i2 | F = 1 repumper | \|1,0⟩→\|2′,−1⟩ | 1/4 | 1.27 | +922.2 | 9.5 × 10⁻⁷ |
| j1 | F = 1 repumper | \|1,+1⟩→\|1′,0⟩ | 1/12 | 0.73 | +1735.8 | 8.9 × 10⁻⁸ |
| j2 | F = 1 repumper | \|1,+1⟩→\|2′,0⟩ | 1/12 | 0.73 | +919.2 | 3.2 × 10⁻⁷ |
| s2 | F = 1 repumper | \|2,−1⟩→\|2′,−2⟩ | 1/6 | 1.04 | +7755.4 | 9.0 × 10⁻⁹ |
| t1 | F = 1 repumper | \|2,0⟩→\|1′,−1⟩ | 1/12 | 0.74 | +8572.0 | 3.7 × 10⁻⁹ |
| t2 | F = 1 repumper | \|2,0⟩→\|2′,−1⟩ | 1/4 | 1.27 | +7756.9 | 1.3 × 10⁻⁸ |
| u1 | F = 1 repumper | \|2,+1⟩→\|1′,0⟩ | 0.2511 | 1.27 | +8575.1 | 1.1 × 10⁻⁸ |
| u2 | F = 1 repumper | \|2,+1⟩→\|2′,0⟩ | 1/4 | 1.27 | +7758.4 | 1.3 × 10⁻⁸ |
| v1 | F = 1 repumper | \|2,+2⟩→\|1′,+1⟩ | 1/2 | 1.80 | +8578.1 | 2.2 × 10⁻⁸ |
| v2 | F = 1 repumper | \|2,+2⟩→\|2′,+1⟩ | 1/6 | 1.03 | +7759.9 | 8.9 × 10⁻⁹ |
| k1 | F = 2 repumper | \|2,−2⟩→\|1′,−1⟩ | 1/2 | 5.49 | −67.1 | 3.3 × 10⁻³ |
| k2 | F = 2 repumper | \|2,−2⟩→\|2′,−1⟩ | 1/6 | 3.18 | −882.3 | 6.5 × 10⁻⁶ |
| l1 | F = 2 repumper | \|2,−1⟩→\|1′,0⟩ | 0.2489 | 3.87 | −64.1 | 1.8 × 10⁻³ |
| l2 | F = 2 repumper | \|2,−1⟩→\|2′,0⟩ | 1/4 | 3.89 | −880.8 | 9.7 × 10⁻⁶ |
| m1 | F = 2 repumper | \|2,0⟩→\|1′,+1⟩ | 1/12 | 2.23 | −61.1 | 6.7 × 10⁻⁴ |
| m2 | F = 2 repumper | \|2,0⟩→\|2′,+1⟩ | 1/4 | 3.88 | −879.3 | 9.8 × 10⁻⁶ |
| n2 | F = 2 repumper | \|2,+1⟩→\|2′,+2⟩ | 1/6 | 3.17 | −877.8 | 6.5 × 10⁻⁶ |
| z1 | F = 2 repumper | \|1,−1⟩→\|1′,0⟩ | 1/12 | 2.24 | −6894.3 | 5.3 × 10⁻⁸ |
| z2 | F = 2 repumper | \|1,−1⟩→\|2′,0⟩ | 1/12 | 2.25 | −7710.9 | 4.3 × 10⁻⁸ |
| aa1 | F = 2 repumper | \|1,0⟩→\|1′,+1⟩ | 1/12 | 2.24 | −6895.8 | 5.3 × 10⁻⁸ |
| aa2 | F = 2 repumper | \|1,0⟩→\|2′,+1⟩ | 1/4 | 3.89 | −7714.0 | 1.3 × 10⁻⁷ |
| ab2 | F = 2 repumper | \|1,+1⟩→\|2′,+2⟩ | 1/2 | 5.49 | −7717.0 | 2.5 × 10⁻⁷ |

The arrow names the letter of Fig. 5.1 and the excited hyperfine level F′ that it reaches. D is the detuning of the tone from the transition in the field and the trap light, which shift it by +31.3 MHz (Stark) and by −5.3 to +5.3 MHz (Zeeman). The dipole factor is the line strength |⟨e|er_q|g⟩|² between the eigenstates for the polarization of the tone, in units of |⟨J = 1/2‖er‖J′ = 1/2⟩|², and s = 2Ω²/(Γ² + 4D²) is the saturation parameter. The tones: control (carrier, +z, σ⁻), probe (+1 sideband, −z, σ⁺), F = 1 repumper (+1 sideband, +z, σ⁻) and F = 2 repumper (carrier, −z, σ⁺). δ/2π = +14.65 kHz is the detuning of e2 minus that of c2. The visual cuts of Fig. 5.1 remove the D1 frequency, 377.107 463 380(11) THz (794.978 851 156(23) nm in vacuum), and the ground hyperfine splitting, 6.834 682 610 904 290(90) GHz, the literature values with their uncertainties in the last digits [D. A. Steck, *Rubidium 87 D Line Data*, revision 2.3.4 (2025), Tables 4 and 5, from G. P. Barwood et al., Appl. Phys. B **53**, 142 (1991) and S. Bize et al., Europhys. Lett. **45**, 558 (1999)].
<!-- end transitions -->

*Table 5.2. The transitions of Fig. 5.1, under the tone that drives each: the letter of its arrow and the excited hyperfine level it reaches, its dipole factor, Rabi frequency, detuning and saturation parameter, the couplings 6 to 9 GHz from resonance to the other ground hyperfine level included.*

### Parameters

<!-- begin parameters -->
| quantity | value | in this chapter |
|---|---|---|
| magnetic field | 3.229 G along the fiber axis, at which the clock frequency in the lattice is stationary in the field | the Zeeman shifts, diagonalized with the hyperfine and Stark terms |
| trap polarization | linear, transverse to the axis | no vector light shift, and the Stark shift is diagonalized with the hyperfine and Zeeman terms |
<!-- end parameters -->

*Table 5.3. The parameters that this chapter adds or changes. Every other parameter keeps its value from the previous chapters, beginning with [Table 1.2](../01_three_level/README.md#parameters).*

## Optimum, tolerances and initial temperatures

### Optimum

<!-- begin optimum -->
| setting | value |
|---|---|
| initial internal state | \|F = 1, m_F = −1⟩, every other sublevel empty |
| initial temperature, radial and axial, and initial ⟨n⟩ | 200 µK, 30 µK, 1.680 |
| detuning of the control Δ/2π | 23.7 MHz |
| two-photon detuning of the tones δ/2π, and between the light-shifted clock states δ_eff/2π | +14.7 kHz, +6.8 kHz |
| control: Ω_c/2π | 5.48 MHz |
| probe: Ω_p/2π | 0.520 MHz |
| probe ratio Ω_p/Ω_c | 0.0948 |
| Ω²/[4ω_z(Δ + ω_z)] with Ω² = Ω_c² + Ω_p², which is 1 where the light shift δ₊ of the narrow dressed state of the three-level atom equals ω_z | 1.05 |
| magnetic field along the fiber axis B | +3.229 G, held at the clock field |
| AOM, passed twice by the backward beam: shift f_A, drive frequency \|f_A\|/2, diffraction order | −900 MHz, 450 MHz, −1 |
| back-reflection R, a setting of at most 0.5 | 0.50, at this bound |
| EOM: f_EOM, index β | 7735 MHz, 0.451 |
| forward power at the atoms | 0.070 µW |
| repumpers: detunings from \|1,+1⟩ → \|1′,0⟩ and \|2,−1⟩ → \|1′,0⟩ | +1736 MHz, −64 MHz |
| ⟨n⟩ after 10 ms | 2.5 × 10⁻² |
| population outside the axial ground level after 10 ms, 1 − P₀ | 1.8 × 10⁻² |
| stationary ⟨n⟩ | 2.4 × 10⁻² |
<!-- end optimum -->

*Table 5.4. The optimum for the initial temperature of 200/30 µK, and the settings of the apparatus that realize it.*

The optimum stays at the largest back-reflection with a small modulation index, as in chapter 4: the backward beam is shifted by f_A = <!--v:aom-->−900<!--/v--> MHz and carries R = <!--v:R-->0.5<!--/v--> of the forward power, and the electro-optic modulator (EOM) runs at f_EOM = <!--v:eom-->7735<!--/v--> MHz with the index β = <!--v:beta-->0.451<!--/v-->.

### Map

![Optimization maps](images/fig2_map.png)

*__Fig. 5.2. Optimization maps.__ ⟨n⟩ after 10 ms (a) and in the stationary state (b) on a grid of <!--v:map_grid-->7 × 7<!--/v--> detunings and probe ratios around the optimum (star). The offset ε of the narrow resonance from the red sideband, δ_eff, f_A and R are held, so that the powers follow the detuning. White lines are contours.*

The optimum lies at Δ/2π = <!--v:Delta-->23.7<!--/v--> MHz and Ω_p/Ω_c = <!--v:ratio-->0.0948<!--/v-->, against Δ/2π = <!--v:Delta_prev-->28.5<!--/v--> MHz and Ω_p/Ω_c = <!--v:ratio_prev-->0.117<!--/v--> in chapter 4.

### Comparison with chapter 4, and tolerances

The optimum of chapter 4, with its detuning referred to the shifted transition, already gives ⟨n⟩ after 10 ms = <!--v:n10_previous_config-->2.6 × 10⁻²<!--/v--> in this model, <!--v:self_change-->0.81<!--/v--> times its value in chapter 4 (Fig. 5.3a), and re-optimizing gains a further factor of <!--v:gain-->1.05<!--/v-->, to <!--v:n10-->2.5 × 10⁻²<!--/v-->, <!--v:factor-->0.78<!--/v--> times the value of chapter 4. The Zeeman and Stark shifts at the clock field thus lower ⟨n⟩ slightly and leave the optimum of chapter 4 nearly in place.

A common change of the powers of the control and the probe by <!--v:power_step-->1.6<!--/v--> percent raises ⟨n⟩ after 10 ms by <!--v:power_tol-->0.5<!--/v--> percent, against <!--v:power_tol_prev-->0.4<!--/v--> percent in chapter 4 (Fig. 5.3b). Over ±<!--v:delta_span-->12<!--/v--> kHz around the optimum in δ_eff, ⟨n⟩ after 10 ms rises by at most <!--v:delta_flat-->2<!--/v--> percent (Fig. 5.3c). Along this scan the other coordinates of the search, ε among them, are held, so that the optical powers change with δ_eff. It is not a scan at fixed laboratory powers ([Known limitations](../docs/LIMITATIONS.md)).

![Cooling at the optimum and its tolerances](images/fig3_optimum.png)

*__Fig. 5.3. Cooling at the optimum and its tolerances.__ (a) ⟨n⟩ against time from 200/30 µK, at the optimum, and at the optimum of chapter 4 in its own model and in the model of this chapter. (b, c) ⟨n⟩ after 10 ms and in the stationary state against a common change of the powers of the control and the probe, and against the two-photon detuning between the light-shifted clock states, around the optimum.*

### Cooling from 100/15, 200/30 and 400/60 µK

![Cooling from each initial temperature](images/fig4_dynamics.png)

*__Fig. 5.4. Cooling from 100/15, 200/30 and 400/60 µK.__ (a) ⟨n⟩ against time from each initial temperature, at its own optimum. (b) The populations P_n of the axial levels from 200/30 µK at its optimum, at <!--v:dynamics_times-->0, 0.3, 1, 3 and 10<!--/v--> ms.*

## Fano profile

<!-- begin fano_text -->
![Fano profile of the dark state at the optimum](images/fig5_fano.png)

*__Fig. 5.5. The Fano profile of the dark state at the optimum, built from its resonances.__ The probe, at the offset ν from its frequency at the optimum, excites the atom through each dressed state with the amplitude A_j(ν) = r_j/(ν − λ_j) (Eq. 2 of [`core/spectrum.py`](../core/spectrum.py)). The amplitudes add to A(ν), and the excitation rate is S(ν) = −2 Im A(ν). (a) Modulus of the amplitude of each resonance and of their sum over the whole spectrum, in units of S₀/2, with S₀ = Ω_p²/Γ the peak rate of the probe transition alone (dotted). The shaded band is the range of (c) to (e). (b) Their phases, those of the response −A_j, which turn by π across each resonance. (c, d) The same around the carrier and the motional sidebands, on a modulus scale that shows the cancellation at the carrier. (e) The spectrum S(ν)/S₀ there, on a logarithmic scale, with its values at the carrier (ν = 0), at the red sideband (ν = +(E₁ − E₀)/ħ, which cools) and at the blue sideband (ν = −(E₁ − E₀)/ħ, which heats). The arrow marks the full width at half maximum of the narrow peak.*

The broad resonance (mostly |2′,0⟩) is the probe transition, shifted by the control. The narrow one (mostly |2,+1⟩) is the F = 2 sublevel of the Λ system, which the control mixes with the excited state. The probe drives all of them from the same state and back, so their amplitudes add before the rate is taken, as those of two resonances do in a Fano profile (a, b). Below the narrow resonance its amplitude and that of the broad one have nearly opposite phases (d). Where their moduli are equal they cancel (c): the atom is dark, and the probe does not excite the carrier. Above the narrow resonance its phase has turned by π, the amplitudes add, and the narrow peak appears. The best cancellation lies at ν/2π = −6.8 kHz, where the moduli are in the ratio 1.000 and the phases 1.000 π apart, and 2|A|/S₀ falls to 1.5 × 10⁻⁵.

The narrow peak lies +6.7 kHz from the red sideband at +299.2 kHz and is γ/2π = 73.0 kHz wide (full width at half maximum), 0.013 Γ. The red sideband is excited 282 times as strongly as the blue one (e).
<!-- end fano_text -->

## Clock-state light shifts and scattering

<!-- begin processes_text -->
![Light shifts and scattering of the clock states](images/fig6_shifts.png)

*__Fig. 5.6. Light shifts and scattering of the clock states by each tone.__ At the optimum, through the couplings that the master equation eliminates. (a) The light shift of |1,−1⟩ (filled) and of |2,+1⟩ (hatched) by each tone and by the four together, and (b) the rate at which each tone excites them, on a logarithmic scale. Every tone also drives the clock state of the other ground hyperfine level, 6 to 9 GHz from resonance: these couplings shift |1,−1⟩ by −2.56 kHz, through the control and the F = 2 repumper, and |2,+1⟩ by +0.12 kHz, through the probe and the F = 1 repumper.*
<!-- end processes_text -->

Together the tones shift |1,−1⟩ by <!--v:shift_g1-->−1.6<!--/v--> kHz and |2,+1⟩ by <!--v:shift_g2-->+6.3<!--/v--> kHz (Fig. 5.6a). The shifts of the other sublevels move the off-resonant couplings of the tones: through them the tones empty |1,−1⟩, the main component of the dark state (Fig. 5.6b), at <!--v:rate_g1-->5.1 × 10¹<!--/v--> s⁻¹, against <!--v:rate4-->8.1 × 10¹<!--/v--> s⁻¹ at the optimum of chapter 4, the largest share through the <!--v:dominant-->F = 1 repumper<!--/v--> (<!--v:rate_dominant-->3.4 × 10¹<!--/v--> s⁻¹). After 10 ms a fraction <!--v:outside-->0.02<!--/v--> of the atoms lies outside the clock pair, mostly in <!--v:outside_1-->|1,0⟩<!--/v--> (<!--v:outside_1_pop-->0.01<!--/v-->) and <!--v:outside_2-->|1,+1⟩<!--/v--> (<!--v:outside_2_pop-->5.4 × 10⁻³<!--/v-->).

## The optimum against the initial temperature

<!-- begin starts_text -->
![The optimum against the initial temperature](images/fig7_starts.png)

*__Fig. 5.7. The optimum against the initial temperature.__ The optimum of each initial temperature, radial/axial, found by its own search. (a) The initial ⟨n⟩. (b) ⟨n⟩ after 10 ms and in the stationary state, and after 10 ms at the settings of the optimum for 200/30 µK (squares). (c) The fraction of atoms lost in 10 ms, with an upper bound where it lies below the resolution of the master equation. (d to i) The detuning Δ/2π of the control, its Rabi frequency Ω_c/2π, the probe ratio Ω_p/Ω_c, the width γ₊/2π of the narrow dressed state, the two-photon detuning δ_eff/2π between the light-shifted clock states and the frequency shift f_A of the backward beam. The back-reflection R is 0.50, at its bound, at every initial temperature.*
<!-- end starts_text -->

At the settings of the optimum for 200/30 µK, the initial temperatures of 100/15 and 400/60 µK reach ⟨n⟩ after 10 ms = <!--v:at_default_colder-->2.46 × 10⁻²<!--/v--> and <!--v:at_default_hotter-->3.41 × 10⁻²<!--/v-->, and their own optima lower these (Fig. 5.7b) by factors of <!--v:gain_colder-->1.05<!--/v--> and <!--v:gain_hotter-->1.26<!--/v-->, to <!--v:n10_colder-->2.3 × 10⁻²<!--/v--> and <!--v:n10_hotter-->2.7 × 10⁻²<!--/v-->. At its own optimum the narrow resonance is γ₊/2π = <!--v:width_colder-->69.82<!--/v--> kHz wide for 100/15 µK and <!--v:width_hotter-->80.17<!--/v--> kHz for 400/60 µK, against <!--v:width-->74.54<!--/v--> kHz for 200/30 µK (Fig. 5.7g).

[Chapter 6](../06_second_dark_state/README.md) treats the second Λ system of the probe and the control coherently, with the magnetic field as a further setting of either sign.

The derivations behind this chapter are in its [appendix](APPENDIX.md), and its numerical checks in its [validation](VALIDATION.md).
