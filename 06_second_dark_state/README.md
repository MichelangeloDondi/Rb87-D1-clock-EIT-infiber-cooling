# 6. Second dark resonance

<!-- begin nav -->
[← 5. Zeeman and Stark shifts](../05_stark_zeeman/README.md) · [All chapters](../README.md#chapters) · [Index](../INDEX.md) · [7. F′ = 1 interference →](../07_f1_interference/README.md)
<!-- end nav -->

The probe and the control drive a second Λ system |1,0⟩ → |2′,+1⟩ ← |2,+2⟩. Chapters 3 to 5 treat it incoherently. This chapter treats it coherently and makes the axial field a setting of either sign. The field moves the second two-photon resonance against that of the clock pair. Near zero field (B = <!--v:B-->+52 mG<!--/v-->) the narrow resonances of both Λ systems lie on the red sideband and both pairs cool. Double-EIT cooling uses two dark resonances of one tripod system, and the second cancels the heating on the blue sideband [1, 2]. Here the two resonances belong to two Λ systems, and each cools the atoms in its own ground states. Re-optimizing lowers ⟨n⟩ after 10 ms by a factor of <!--v:gain-->5.5<!--/v--> (Table 6.1).

<!-- begin result -->
With the settings optimized for the initial temperature of 200/30 µK (radial/axial), the mean axial occupation ⟨n⟩ falls from 1.680 to 5.0 × 10⁻³ in 10 ms. After 10 ms 99.6 percent of the atoms are in the axial ground level. At the settings of the optimum of chapter 5, the refinement of this chapter alone raises ⟨n⟩ after 10 ms by 7.4 percent. ⟨n⟩ after 10 ms goes from 2.5 × 10⁻² to 2.7 × 10⁻², and re-optimizing the settings brings it to 5.0 × 10⁻³ (Table 6.1).
<!-- end result -->

<!-- begin summary -->
| | optimum of chapter 5 | optimum of chapter 6 |
|---|---|---|
| ⟨n⟩ after 10 ms, model of chapter 5 | 2.5 × 10⁻² | — |
| ⟨n⟩ after 10 ms, model of chapter 6 | 2.7 × 10⁻² | 5.0 × 10⁻³ |
| detuning of the control Δ/2π | 23.7 MHz | 49.0 MHz |
| two-photon detuning of the tones δ/2π | +14.7 kHz | +11.6 kHz |
| axial magnetic field B | +3.229 G, held at the clock field | +52 mG |
| EOM: frequency f_EOM, index β | 7735 MHz, 0.451 | 7819 MHz, 0.341 |
| frequency shift f_A of the AOM, its drive frequency \|f_A\|/2 | −900 MHz, 450 MHz | −984 MHz, 492 MHz |
| back-reflection R | 0.50 | 0.50 |
| forward power at the atoms | 0.070 µW | 0.129 µW |
<!-- end summary -->

*Table 6.1. The optima of chapters 5 and 6 for the initial temperature of <!--v:T_radial-->200<!--/v-->/<!--v:T_axial-->30<!--/v--> µK (radial/axial), with every atom initially in |F = 1, m_F = −1⟩.*

<!-- begin contents -->
**Contents:** [Model and parameters](#model-and-parameters) · [Optimum, tolerances and initial temperatures](#optimum-tolerances-and-initial-temperatures) · [Fano profile and the two Λ systems](#fano-profile-and-the-two-λ-systems) · [Magnetic field](#magnetic-field) · [High-field optimum](#high-field-optimum) · [Clock-state light shifts and scattering](#clock-state-light-shifts-and-scattering) · [Temperature dependence of the optimum](#temperature-dependence-of-the-optimum)
<!-- end contents -->

## Model and parameters

### Two dark resonances

The probe and the control drive a second Λ system |1,0⟩ → |2′,+1⟩ ← |2,+2⟩ besides the clock Λ system |1,−1⟩ → |2′,0⟩ ← |2,+1⟩. Chapters 3 to 5 treat it incoherently. At the clock field of chapter 5 its two-photon resonance lies 4.5 MHz from that of the clock pair. An atom that decays into |1,0⟩ or |2,+2⟩ then scatters photons and is heated until the repumpers return it. This chapter treats the second Λ system as a second coherent block and makes the axial magnetic field a free setting of either sign ([Appendix A and B](APPENDIX.md)). The field moves the second two-photon resonance against the first by 1.4 MHz/G. A field of a few tens of milligauss can therefore bring the narrow resonance of the second Λ system onto the red sideband as well. The atoms in either pair are then cooled.

The probe is σ⁺ along −z and the control is σ⁻ along +z. They connect the ground sublevels |1,m⟩ and |2,m+2⟩ through |2′,m+1⟩. The pair exists for m = −1 (the clock pair) and for m = 0. The two blocks share no coherence. Their ground sublevels differ in m_F by an odd number, which σ⁺ and σ⁻ light along the axis cannot connect (Appendix A). In a field B the two-photon resonance of the second pair is shifted from that of the clock pair by

```math
(g_2 - g_1) \mu_B B / h \approx 1.4\ \mathrm{MHz/G} \times B.
```

Here g₁ = −1/2 and g₂ = +1/2 are the Landé factors g_F of F = 1 and F = 2, and μ_B is the Bohr magneton. This shift comes from the linear Zeeman shifts of the second pair (|1,0⟩ and |2,+2⟩) and of the clock pair (|1,−1⟩ and |2,+1⟩). Smaller corrections come from the quadratic Zeeman shift and from the light shifts of the tones (Appendix B). At the optimum B = <!--v:B-->+52 mG<!--/v-->. The two-photon resonance of the second Λ system then lies <!--v:second-->73<!--/v--> kHz from that of the clock pair. The control and the probe drive the second Λ system with other Clebsch–Gordan coefficients, so its light shift differs. At this field its narrow resonance also lies on the red sideband ([Fano profile](#fano-profile-and-the-two-λ-systems)). The atoms that decay into |1,0⟩ or |2,+2⟩ are then cooled and not heated.

### Level scheme and transitions

![The D1 manifold with both dark resonances at the optimum](images/fig1_scheme.png)

*__Fig. 6.1. The D1 manifold with both dark resonances at the optimum.__ The optimum of [Table 6.3](#optimum). (a) Both Λ systems of the probe and the control are coherent. The clock Λ system runs through |2′,0⟩ (vermilion) and the second one through |2′,+1⟩ (purple). Each has the dark state of its two shaded ground sublevels. The settings of the electro-optic modulator (EOM) and the acousto-optic modulator (AOM) stand above the scheme. The gray figures centered above the sublevels are their populations after 10 ms at the optimum. An excited sublevel outside the coherent Λ systems holds the population that the adiabatically eliminated couplings drive into it. Each tone also drives the other ground hyperfine level, several GHz from resonance. The model includes these couplings. The legend names them and the scheme does not draw them. (b to e) Each hyperfine level is enlarged. The energies are relative to the level without field and trap light (dotted) on the scale at the right. The panels show the Zeeman splitting and the Stark shift of the lattice light (gray arrow). They also show the virtual levels of the tones with the arrows that reach them. The arrows are drawn with the slope they have in (a) and are therefore steeper by the enlargement. The distances of the virtual levels from the sublevels are the detunings of the table under (a). A label at the edge of a panel names a virtual level that lies beyond the panel. <!--v:annotations-->Red marks what this chapter adds: the coherent second Λ system |1,0⟩–|2′,+1⟩–|2,+2⟩ and its dark resonance.<!--/v-->*

<!-- begin transitions -->
The visual cuts of Fig. 6.1 remove the D1 frequency and the ground hyperfine splitting. Their literature values carry their uncertainties in the last digits.

| interval | value | measured by |
|---|---|---|
| D1 frequency | 377.107 463 380(11) THz | Barwood et al. [2] |
| D1 wavelength in vacuum | 794.978 851 156(23) nm | from the frequency |
| ground hyperfine splitting | 6.834 682 610 904 290(90) GHz | Bize et al. [3] |

Tables 4 and 5 of Steck [1] give both values from these measurements.

1. D. A. Steck, *Rubidium 87 D Line Data*, revision 2.3.4 (2025).
2. G. P. Barwood et al., Appl. Phys. B **53**, 142 (1991).
3. S. Bize et al., Europhys. Lett. **45**, 558 (1999).
<!-- end transitions -->

<!-- begin far_note -->
The rows without a letter in the table under the scheme are the couplings of the tones to the other ground hyperfine level, 5.9 to 8.7 GHz from resonance. These are 24 of the 48 couplings that the model includes. The scheme does not draw them, since they lie far beyond its range. They shift the clock states and excite the dark state. [Clock-state light shifts and scattering](#clock-state-light-shifts-and-scattering) gives what they cost at the optimum.
<!-- end far_note -->

### Parameters

<!-- begin parameters -->
| quantity | value | in this chapter |
|---|---|---|
| coherent Λ systems, two | the clock pair through \|2′,0⟩, and \|1,0⟩ with \|2,+2⟩ through \|2′,+1⟩ | two blocks of the master equation, each with its dark state |
| magnetic field, optimized | along the fiber axis | a setting of the search, which shifts the second dark resonance against the first |
<!-- end parameters -->

*Table 6.2. The parameters that this chapter adds or changes. Every other parameter keeps its value from the previous chapters, beginning with [Table 1.2](../01_three_level/README.md#parameters).*

## Optimum, tolerances and initial temperatures

### Optimum

<!-- begin optimum -->
| setting | value |
|---|---|
| initial internal state | \|F = 1, m_F = −1⟩, every other sublevel empty |
| initial temperature, radial and axial, and initial ⟨n⟩ | 200 µK, 30 µK, 1.680 |
| detuning of the control Δ/2π | 49.0 MHz |
| two-photon detuning of the tones δ/2π, and between the light-shifted clock states δ_eff/2π | +11.6 kHz, −4.2 kHz |
| control: Ω_c/2π | 7.64 MHz |
| probe: Ω_p/2π | 0.540 MHz |
| probe ratio Ω_p/Ω_c | 0.0707 |
| Ω²/[4ω_z(Δ + ω_z)] with Ω² = Ω_c² + Ω_p², which is 1 where the light shift δ₊ of the narrow dressed state of the three-level atom equals ω_z | 0.987 |
| magnetic field along the fiber axis B | +52 mG |
| AOM, passed twice by the backward beam: shift f_A, drive frequency \|f_A\|/2, diffraction order | −984 MHz, 492 MHz, −1 |
| back-reflection R, a setting of at most 0.5 | 0.50, at this bound |
| EOM: f_EOM, index β | 7819 MHz, 0.341 |
| forward power at the atoms | 0.129 µW |
| repumpers: detunings from \|1,+1⟩ → \|1′,0⟩ and \|2,−1⟩ → \|1′,0⟩ | +1850 MHz, −119 MHz |
| ⟨n⟩ after 10 ms | 5.0 × 10⁻³ |
| population outside the axial ground level after 10 ms, 1 − P₀ | 4.5 × 10⁻³ |
| stationary ⟨n⟩ | 4.2 × 10⁻³ |
<!-- end optimum -->

*Table 6.3. The optimum for the initial temperature of 200/30 µK, with both dark resonances and the field as a setting. The table also gives the settings of the apparatus that realize it.*

The optimum lies at B = <!--v:B-->+52 mG<!--/v-->, close to zero field. The backward beam is shifted by f_A = <!--v:aom-->−984<!--/v--> MHz and carries R = <!--v:R-->0.5<!--/v--> of the forward power. The electro-optic modulator (EOM) runs at f_EOM = <!--v:eom-->7819<!--/v--> MHz with the index β = <!--v:beta-->0.341<!--/v-->.

### Map

![Optimization maps](images/fig2_map.png)

*__Fig. 6.2. Optimization maps.__ ⟨n⟩ after 10 ms (a) and in the stationary state (b) on a grid of <!--v:map_grid-->7 × 7<!--/v--> detunings and probe ratios around the optimum (star). The offset ε of the narrow resonance from the red sideband is held, as are δ_eff and f_A. R and B are held too. The powers therefore follow the detuning. White lines are contours.*

The optimum lies at Δ/2π = <!--v:Delta-->49.0<!--/v--> MHz and Ω_p/Ω_c = <!--v:ratio-->0.0707<!--/v-->, against Δ/2π = <!--v:Delta_prev-->23.7<!--/v--> MHz and Ω_p/Ω_c = <!--v:ratio_prev-->0.0948<!--/v--> in chapter 5.

### Parameter tolerances and comparison with chapter 5

The optimum of chapter 5 gives ⟨n⟩ after 10 ms = <!--v:n10_previous_config-->2.7 × 10⁻²<!--/v--> in this model (Fig. 6.3a). Re-optimizing gains a factor of <!--v:gain-->5.5<!--/v--> and brings ⟨n⟩ to <!--v:n10-->5.0 × 10⁻³<!--/v-->. This value is <!--v:factor-->0.20<!--/v--> times that of chapter 5. The second dark resonance turns from a loss channel into a second cooling channel. At an axial field of about 50 mG both Λ systems have their narrow resonance on the red sideband. The price is the sensitivity to the magnetic field ([Magnetic field](#magnetic-field)). Along the axis the second resonance moves at 1.4 MHz/G. At such a small field a transverse component of a few tens of milligauss tilts the quantization axis enough to open π transitions.

A common change of the powers of the control and the probe by <!--v:power_step-->1.6<!--/v--> percent raises ⟨n⟩ after 10 ms by <!--v:power_tol-->1.9<!--/v--> percent (Fig. 6.3b). In chapter 5 the rise is <!--v:power_tol_prev-->0.5<!--/v--> percent. Over ±<!--v:delta_span-->12<!--/v--> kHz around the optimum in δ_eff, ⟨n⟩ after 10 ms rises by at most <!--v:delta_flat-->2<!--/v--> percent (Fig. 6.3c). Along this scan the other coordinates of the search are held, ε among them. The optical powers therefore change with δ_eff. This scan is not one at fixed laboratory powers ([Limitations](../docs/LIMITATIONS.md)).

![Cooling at the optimum and its tolerances](images/fig3_optimum.png)

*__Fig. 6.3. Cooling at the optimum and its tolerances.__ (a) ⟨n⟩ against time from 200/30 µK at the optimum and at the optimum of chapter 5, in its own model and in the model of this chapter. (b, c) ⟨n⟩ after 10 ms and in the stationary state around the optimum. In (b) the abscissa is a common change of the powers of the control and the probe. In (c) it is the two-photon detuning between the light-shifted clock states.*

### Cooling from 100/15, 200/30 and 400/60 µK

![Cooling from each initial temperature](images/fig4_dynamics.png)

*__Fig. 6.4. Cooling from 100/15, 200/30 and 400/60 µK.__ (a) ⟨n⟩ against time from each initial temperature, at its own optimum. (b) The populations P_n of the axial levels from 200/30 µK at its optimum, at <!--v:dynamics_times-->0, 0.3, 1, 3 and 10<!--/v--> ms. (c) The populations of the ground sublevels from 200/30 µK to 1 s (gray line at 10 ms) and in the stationary state (dots). The sublevels of F = 1 are solid. Those of F = 2 are dashed for odd m_F and dotted for even m_F.*

Fig. 6.4(c) follows the populations of the ground sublevels to 1 s. In the first tens of microseconds the populations oscillate while the dark state forms. Their frequency is that of the narrow dressed state, which the cooling condition places at δ₊ = ω_z ([Sect. 0.11](../00_theory/README.md#011-cooling-condition-and-cooling-limit)). From <!--v:settle-->20<!--/v--> ms on the fraction outside the clock pair stays within 10 percent of its stationary value of <!--v:outside_ss-->0.13<!--/v-->. There <!--v:outside_1-->|1,0⟩<!--/v--> holds <!--v:outside_1_ss-->0.12<!--/v-->. This fraction balances the leaks out of the clock pair against the return of these atoms, and a longer cooling does not remove it.

## Fano profile and the two Λ systems

### Fano profile

<!-- begin fano_text -->
![Fano profile of the dark state at the optimum](images/fig5_fano.png)

*__Fig. 6.5. The Fano profile of the dark state at the optimum, built from its resonances.__ The probe is offset by ν from its frequency at the optimum. Through each dressed state it excites the atom with the amplitude A_j(ν) = r_j/(ν − λ_j) (Eq. 2 of [`core/spectrum.py`](../core/spectrum.py)). The amplitudes add to A(ν), and the excitation rate is S(ν) = −2 Im A(ν). (a) Modulus of the amplitude of each resonance and of their sum over the whole spectrum, in units of S₀/2. Here S₀ = Ω_p²/Γ is the peak rate of the probe transition alone (dotted). The shaded band is the range of (c) to (e). (b) Their phases, those of the response −A_j. The phases turn by π across each resonance. (c, d) The same around the carrier and the motional sidebands. Their modulus scale shows the cancellation near the carrier. (e) The spectrum S(ν)/S₀ there on a logarithmic scale, with its values at the carrier (ν = 0) and at the two motional sidebands. The red sideband at ν = +(E₁ − E₀)/ħ cools, and the blue sideband at ν = −(E₁ − E₀)/ħ heats. The arrow marks the full width at half maximum of the narrow peak. In (e) the solid purple line with square markers is the spectrum of the second Λ system, in units of its own S₀.*

The broad resonance (mostly |2′,0⟩) is the probe transition, shifted by the control. The narrow one (mostly |2,+1⟩) is the F = 2 sublevel of the Λ system, which the control mixes with the excited state. The probe drives all of them from the same ground state and back. Their amplitudes therefore add before the rate is taken, and the resonances form a Fano profile (a, b). Below the narrow resonance its amplitude and that of the broad one have nearly opposite phases (d). Where their moduli are equal they cancel (c), and the atom is dark. Above the narrow resonance its phase has turned by π. There the amplitudes add and the narrow peak appears. The best cancellation lies at ν/2π = +4.2 kHz. There the moduli are in the ratio 1.000 and the phases 1.000 π apart, and 2|A|/S₀ falls to 1.4 × 10⁻⁵.

The second Λ system is driven through |2′,+1⟩. The table gives the narrow peak of each Λ system and its offset from the red sideband at +299.2 kHz (e).

| | clock Λ system | second Λ system |
|---|---|---|
| offset from the red sideband | +0.9 kHz | −2.4 kHz |
| width γ/2π (full width at half maximum) | 34.3 kHz, 6.0 × 10⁻³ Γ | 23.1 kHz |
| excitation of the red sideband relative to the blue one | 1.1 × 10³ | 612 |
<!-- end fano_text -->

### The two Λ systems

<!-- begin interference_text -->
![The two Λ systems](images/fig6_interference.png)

*__Fig. 6.6. The two Λ systems of the probe and the control at the optimum, in the representation of Fano.__ The colors are those of the level scheme: the clock system (vermilion) and the second system, translated by one unit of m (purple). (a, b) The modulus of the amplitude of the broad and the narrow resonance of each system (Eq. 2 of [`core/spectrum.py`](../core/spectrum.py)) and of their sum A(ν). The moduli are in units of S₀/2 of the probe transition of the clock system, around the carrier and the motional sidebands. (c, d) Their phases. (e) The spectrum S(ν) = −2 Im A(ν) of each system, and the sum of the two weighted by the populations of the systems after 10 ms at the optimum. (f) The weighted rates pS/S₀ at the blue sideband, the carrier and the red sideband. Here p is the population of each system.*

The probe and the control drive two Λ systems at once. These systems are the clock system |1,−1⟩–|2′,0⟩–|2,+1⟩ and the second system |1,0⟩–|2′,+1⟩–|2,+2⟩, the same three sublevels translated by one unit of m. Each has a Fano profile of its own. Below its narrow resonance the broad and the narrow amplitude have nearly opposite phases. They cancel where their moduli are equal, at the two-photon resonance of the system. This resonance lies at ν/2π = +4.2 kHz for the clock system and +99.3 kHz for the second (a to d). The two resonances lie 95 kHz apart. The Zeeman shifts at the field of the optimum (B = +52 mG) give 73 kHz of this. The light shifts of the two pairs of ground sublevels by the other tones give the remaining 22 kHz.

Above the minimum of its sum each narrow amplitude turns by π and the narrow peak appears. The table compares the narrow peaks of the two systems (e).

| | clock system | second system |
|---|---|---|
| dipole factor of the control leg | 1/4 | 1/6 |
| shift of the narrow peak from the minimum by the control | 295 kHz | 197 kHz |
| narrow peak ν/2π | +300.1 kHz | +296.8 kHz |
| dipole factor of the probe leg | 1/12 | 1/4 |
| height of the narrow peak | 1.00 S₀ | 2.97 S₀ |

The control leg of the second system has the smaller dipole factor, and the control shifts its peak less. The offset of the two minima makes up the difference. Both narrow peaks therefore lie on the red sideband at +299.2 kHz. The probe leg of the second system has the larger dipole factor. Its peak is therefore higher, and each of its atoms is excited on the red sideband 2.9 times as fast.

With σ light and the field along the axis the two systems do not interfere. Their ground sublevels differ in m_F by an odd number, and a pair of σ couplings changes m_F by 0 or ±2 ([Sect. 0.20](../00_theory/README.md#020-the-second-λ-system)). An atom is thus in one system or the other, and their rates add. The weights are the populations of the systems after 10 ms, 0.82 and 0.17. An atom passes from one system to the other only through an excitation and a spontaneous emission. The second system gives 37 percent of the weighted rate on the red sideband, which cools. It gives 52 percent of the weighted rate on the blue sideband, which heats. The carrier lies 97 kHz from the lowest rate of the second system. At the carrier this system scatters 1.2 × 10⁻³ S₀ against 1.4 × 10⁻⁵ S₀ for the clock system and gives 94 percent of the weighted rate (f).
<!-- end interference_text -->

## Magnetic field

### Magnetic-field robustness

<!-- begin field_text -->
![Cooling against the magnetic field](images/fig7_field.png)

*__Fig. 6.7. Cooling against the magnetic field.__ ⟨n⟩ after 10 ms from 200/30 µK at the settings of the optimum. (a) Along the fiber axis over ±4 G in steps of 0.25 G (dots), with the scans around the optimum merged. The dotted line marks the clock field of chapter 5, +3.229 G. There the clock transition is stationary in the field (it is not at the opposite sign). The star marks the optimum. (b) Along the axis within ±30 mG of the optimum, in steps of 1 mG. (c) Against a transverse field at the axial field of the optimum. The dotted line is ⟨n⟩ without it. (d) Averaged over a quasi-static Gaussian field noise against its rms. The noise is along the axis (filled) or isotropic with the same rms in each Cartesian component (open). The dotted line is ⟨n⟩ without noise. The dashed line is the same average at the other optimum of the search, B = +30.0 G.*

Every scan and average of this section re-tunes the four tones at each field, as an experiment recalibrated at each field would. The dash-dotted curves hold the tones at their frequencies instead. Along the axis the field moves the two-photon resonance of the second Λ system against that of the clock pair by 1.40 MHz/G. The narrow peak of the excitation spectrum is γ/2π = 34.3 kHz wide at half maximum. The cooling therefore changes on a field scale of about 24 mG. The scans around the optimum resolve it in steps of 1 mG within ±30 mG and of 10 mG within ±250 mG. At the settings of the optimum, ⟨n⟩ after 10 ms for 1 G ≤ |B| ≤ 4 G is 21 to 35 times its value at the optimum field (Fig. 6.7a). Around the optimum at B = +0.052 G, the table gives the offsets of the field at which ⟨n⟩ reaches a multiple of its value (b).

| ⟨n⟩ after 10 ms | offset below the optimum | offset above the optimum |
|---|---|---|
| 1.1 times its value | −9 mG | +12 mG |
| 2 times its value | −40 mG | +29 mG |

A transverse field B_t tilts the quantization axis by arctan(B_t/|B|). Each beam is σ with respect to the fiber. With respect to the field it also has a π component and a component of the opposite σ. These components open transitions out of the dark state. In panel (c) a transverse field of 10 mG raises ⟨n⟩ after 10 ms by 3.9 percent, and one of 50 mG by a factor of 7.0.

Field noise slower than the 10 ms of cooling is quasi-static for each atom, and the averages of panel (d) treat all noise in this way. Drifts over seconds to hours from the temperature and the currents of the laboratory are of this kind. A calibration of the field on the atoms removes them between runs, for instance by maximizing the cooling itself. Noise at the line frequency of 50 or 60 Hz changes the field within one cooling. For it the quasi-static average is an approximation. For scale, an unshielded laboratory typically shows field noise of order 1 to 10 mG at the line frequency. A magnetic shield with active stabilization brings it to the order of 0.1 mG or below. The averages span this range with the rms values 0.1, 0.3, 1, 3, 10, 30 mG. Up to 3 mG rms the averages lie within 2 percent of ⟨n⟩ at the exact field. At larger rms the table gives them as multiples of that value (d).

| rms of the noise | along the axis | isotropic |
|---|---|---|
| 10 mG | 1.11 | 1.23 |
| 30 mG | 2.2 | 7.2 |

At the other optimum of the search at B = +30.0 G, the averages stay within 0.1 percent of their value at the smallest rms up to 30 mG rms (dashed).

The re-tuned control and probe keep their detunings from the shifted clock transitions. They also keep the two-photon detuning δ_eff between the light-shifted clock states. Noise faster than any recalibration leaves the tones at their laboratory frequencies instead. The tones may thus be held at their frequencies, powers and polarizations at the optimum (dash-dotted in b to d). ⟨n⟩ after 10 ms then differs from its re-tuned value by at most the amounts of the table.

| with the tones held | largest difference of ⟨n⟩ after 10 ms |
|---|---|
| axial field within ±30 mG | 0.5 percent |
| transverse field of up to 200 mG | 360 percent |
| averages over a noise of up to 10 mG rms | 1.0 percent |
| averages over a larger noise | 1.1 percent |

Up to 10 mG rms the averages of panel (d) hold for both protocols. With the tones held and the field reversed to B = −0.052 G, ⟨n⟩ after 10 ms is 3.00 × 10⁻². This value is 6.0 times that at the optimum. The two-photon resonance of the second Λ system then lies on the other side of that of the clock pair ([Design choices](../DESIGN.md#sign-of-the-field)).
<!-- end field_text -->

## High-field optimum

<!-- begin highfield -->
The magnetic field has two optima, and the second one cools by another mechanism (Fig. 6.8a). The difference lies in what happens to the atoms that leave the clock pair:

* **Where the atoms leak.** The probe and the control excite the clock pair almost only to |2′,0⟩. Two times in three this state decays out of the clock pair into |1,0⟩, |1,+1⟩ or |2,−1⟩ ([Sect. 0.18](../00_theory/README.md#018-leaks-out-of-the-clock-pair-and-repumpers)). There the clock Λ system no longer cools the atom, and the photons that return it to the clock pair heat it.
* **Near zero field at +52 mG,** |1,0⟩ is a ground sublevel of the second Λ system. The field places the narrow resonance of this system near that of the clock system ([Fano profile and the two Λ systems](#fano-profile-and-the-two-λ-systems)). The atoms that land there are cooled where they are.
* **At +30.0 G,** the Zeeman energy μ_B B/h = 42.0 MHz matches the detuning Δ/2π = 42.7 MHz of the probe and the control. The Zeeman shifts then bring the tones within 13 to 29 MHz of the transitions out of these three sublevels and |2,0⟩. Both tones stay 42.7 MHz from the transitions of the clock pair. The cooling light itself thus returns the leaked atoms to the clock pair.
* **At the intermediate field of 1 G,** neither happens. The table gives the cooling there with the settings of each optimum (Fig. 6.8a, b).

| at 1 G, with the settings of | the optimum near zero field | the optimum at high field |
|---|---|---|
| ⟨n⟩ after 10 ms, as a multiple of its value at the optimum | 34 | 34 |
| atoms outside the clock pair after 10 ms | 9.0 percent | 12 percent |

The minimum lies near μ_B B = ħΔ, where the probe stands midway between the transitions out of |1,0⟩ and |1,+1⟩ and empties both quickly ([Sect. 0.23](../00_theory/README.md#023-the-optimum-at-high-field)).

![Low-field and high-field operating points](images/fig8_two_optima.png)

*__Fig. 6.8. The two optima of the field.__ (a) ⟨n⟩ after 10 ms against the axial field, and the two optima (stars). Every other setting of the optimum near zero field (solid) or of the optimum at high field (dashed) is held, referred to the transitions shifted at each field. (b) The population outside the clock pair after 10 ms, the same way. (c) ⟨n⟩ against time at each optimum, and its stationary value (dotted). (d) The populations of |1,0⟩, |1,+1⟩ and |2,−1⟩ against time at each optimum. These are the sublevels into which |2′,0⟩ decays out of the clock pair. (e, f) ⟨n⟩ after 10 ms relative to its value at each optimum with every other setting held. It is drawn against a common change of the powers of the control and the probe and against the two-photon detuning δ_eff between the light-shifted clock states. The gray line marks a rise by 10 percent.*

The populations of Fig. 6.8d show the two mechanisms. The table gives the population of |1,0⟩ at each optimum.

| population of \|1,0⟩ | near zero field | at high field |
|---|---|---|
| largest | 30 percent at 1.3 ms | 17 percent at 0.1 ms |
| after 10 ms | 16 percent | 0.35 percent |

Near zero field the second Λ system cools the atoms in |1,0⟩. At high field the sublevels |1,+1⟩ and |2,−1⟩ stay below 6.4 percent and 0.35 percent. The tones return the atoms that leak to the clock pair instead of cooling them where they land. After 1 ms ⟨n⟩ is 2.6 × 10⁻¹ at high field and 1.5 × 10⁻¹ near zero field (Fig. 6.8c). Table 6.4 gives the changes of the powers and of δ_eff that raise ⟨n⟩ after 10 ms by 10 percent within the scanned ranges (Fig. 6.8e, f).

The optimum at high field comes from the search that begins at the optimum of chapter 5, at the clock field 3.229 G. This search converges at B = +30.0 G, with ⟨n⟩ after 10 ms = 7.8 × 10⁻³ (Table 6.4). This value is 1.57 times that of the optimum near zero field, and 99.5 percent of the atoms are in the axial ground level. Apart from the field, the settings of this optimum differ little from those of the optimum near zero field. The control is detuned by Δ/2π = 42.7 MHz, against 49.0 MHz.

| | near zero field | at high field |
|---|---|---|
| field B | +52 mG | +30.0 G |
| ⟨n⟩ after 10 ms | 5.0 × 10⁻³ | 7.8 × 10⁻³ |
| ⟨n⟩ in the stationary state | 4.2 × 10⁻³ | 7.3 × 10⁻³ |
| atoms in the axial ground level after 10 ms | 99.6 percent | 99.5 percent |
| atoms outside the clock pair after 10 ms | 18 percent | 0.83 percent |
| detuning of the control Δ/2π | 49.0 MHz | 42.7 MHz |
| probe ratio Ω_p/Ω_c | 0.0707 | 0.0707 |
| control and probe: Ω_c/2π, Ω_p/2π | 7.64 MHz, 0.540 MHz | 7.26 MHz, 0.513 MHz |
| two-photon detuning of the tones δ/2π | +11.6 kHz | +22.9 kHz |
| EOM: frequency f_EOM, index β | 7819 MHz, 0.341 | 7730 MHz, 0.328 |
| frequency shift f_A of the AOM, its drive frequency \|f_A\|/2 | −984 MHz, 492 MHz | −895 MHz, 447 MHz |
| back-reflection R | 0.50 | 0.50 |
| forward power at the atoms | 0.129 µW | 0.119 µW |
| common change of the powers that raises ⟨n⟩ after 10 ms by 10 percent | −3.6/+3.8 percent | −3.9/+4.0 percent |
| change of δ_eff that raises ⟨n⟩ after 10 ms by 10 percent | beyond ±12 kHz | beyond ±12 kHz |

*Table 6.4. The optimum near zero field and the optimum at high field for the initial temperature of 200/30 µK (radial/axial), with every atom initially in |F = 1, m_F = −1⟩.*

![The level scheme at the optimum at high field](images/fig9_highfield.png)

*__Fig. 6.9. The level scheme at the optimum at high field.__ At B = +30.0 G, drawn as Fig. 6.1 with the population of each sublevel after 10 ms. Red marks the transitions out of the sublevels into which the atoms leak. The Zeeman shifts bring these transitions within 13 to 29 MHz of the tones, against 42.7 MHz for the transitions of the clock pair.*

Near zero field the Zeeman shifts are tens of kilohertz, and every transition of the probe and the control lies at nearly the same detuning Δ. At +30.0 G they are 21 MHz per unit of m in the ground state (μ_B B/2h) and 7 MHz in F′ = 2 (μ_B B/6h, Fig. 6.9). They separate the transitions by tens of megahertz. The table gives the detunings of the tones from the transitions out of the leak sublevels.

| tone | transition | detuning |
|---|---|---|
| probe | \|1,+1⟩ → \|2′,+2⟩ | −13.1 MHz |
| probe | \|1,0⟩ → \|2′,+1⟩ | +14.6 MHz |
| control | \|2,−1⟩ → \|2′,−2⟩ | +14.8 MHz |
| control | \|2,0⟩ → \|2′,−1⟩ | +28.8 MHz |

Both tones stay 42.7 MHz from the transitions of the clock pair. Closer to resonance, the tones scatter the atoms out of the leak sublevels several times faster than near zero field. The dark state of the clock pair keeps the detuning that sets its narrow resonance. The second Λ system lies 42 MHz from its two-photon resonance and no longer cools.

With the tones held at their frequencies, the axial field at high field may move by −0.59/+0.55 G before ⟨n⟩ after 10 ms rises by 10 percent. Near zero field and with the tones held as well, ⟨n⟩ rises by 10 percent when the field moves by −10/+9 mG. The table of [Magnetic field](#magnetic-field) gives the offsets with tones that follow the field. A field of 1 G across the axis lowers ⟨n⟩ after 10 ms at high field by 8.7 percent. The search varies the field along the axis alone, so this optimum may still improve across it.

The sign of the field matters here as well. With the field reversed to B = −30.0 G and every other setting referred to the shifted transitions, the Zeeman shifts move the tones away from the leak transitions. ⟨n⟩ after 10 ms is then 9.2 × 10⁻¹.

⟨n⟩ after 10 ms at high field is averaged over a quasi-static field noise of up to 30 mG rms along the axis or isotropic. This average changes by less than 0.1 percent ([Magnetic field](#magnetic-field)).

At high field the dark state of the clock pair keeps its Fano profile (Fig. 6.10). Its narrow peak lies 0.5 kHz below the red sideband. The second Λ system lies 42 MHz from its two-photon resonance. It has no narrow peak near the motional sidebands of the clock pair, and the figure leaves it out. Fig. 6.11 gives the light shifts and the scattering of the clock states by each tone there.

![Fano profile of the dark state at the optimum at high field](images/fig10_highfield_fano.png)

*__Fig. 6.10. The Fano profile of the dark state at the optimum at high field, built from its resonances.__ The probe is offset by ν from its frequency at the optimum. Through each dressed state it excites the atom with the amplitude A_j(ν) = r_j/(ν − λ_j) (Eq. 2 of [`core/spectrum.py`](../core/spectrum.py)). The amplitudes add to A(ν), and the excitation rate is S(ν) = −2 Im A(ν). (a) Modulus of the amplitude of each resonance and of their sum over the whole spectrum, in units of S₀/2. Here S₀ = Ω_p²/Γ is the peak rate of the probe transition alone (dotted). The shaded band is the range of (c) to (e). (b) Their phases, those of the response −A_j. The phases turn by π across each resonance. (c, d) The same around the carrier and the motional sidebands. Their modulus scale shows the cancellation near the carrier. (e) The spectrum S(ν)/S₀ there on a logarithmic scale, with its values at the carrier (ν = 0) and at the two motional sidebands. The red sideband at ν = +(E₁ − E₀)/ħ cools, and the blue sideband at ν = −(E₁ − E₀)/ħ heats. The arrow marks the full width at half maximum of the narrow peak.*

The broad resonance (mostly |2′,0⟩) is the probe transition, shifted by the control. The narrow one (mostly |2,+1⟩) is the F = 2 sublevel of the Λ system, which the control mixes with the excited state. The probe drives all of them from the same ground state and back. Their amplitudes therefore add before the rate is taken, and the resonances form a Fano profile (a, b). Below the narrow resonance its amplitude and that of the broad one have nearly opposite phases (d). Where their moduli are equal they cancel (c), and the atom is dark. Above the narrow resonance its phase has turned by π. There the amplitudes add and the narrow peak appears. The best cancellation lies at ν/2π = −7.8 kHz. There the moduli are in the ratio 1.000 and the phases 1.000 π apart, and 2|A|/S₀ falls to 1.6 × 10⁻⁵.

The table gives the narrow peak and its offset from the red sideband at +299.2 kHz (e).

| | narrow peak |
|---|---|
| offset from the red sideband | −0.5 kHz |
| width γ/2π (full width at half maximum) | 40.7 kHz, 7.1 × 10⁻³ Γ |
| excitation of the red sideband relative to the blue one | 921 |

![Light shifts and scattering of the clock states](images/fig11_highfield_shifts.png)

*__Fig. 6.11. Light shifts and scattering of the clock states by each tone.__ At the optimum at high field, through the couplings that the master equation eliminates. (a) The light shift of |1,−1⟩ (filled) and of |2,+1⟩ (hatched) by each tone and by the four together. (b) The rate at which each tone excites them, on a logarithmic scale. Every tone also drives the clock state of the other ground hyperfine level, 6.0 to 8.7 GHz from resonance. Through the control and the F = 2 repumper these couplings shift |1,−1⟩ by −4.61 kHz. Through the probe and the F = 1 repumper they shift |2,+1⟩ by +0.11 kHz.*
<!-- end highfield -->

The two configurations ask different things of the field. Near zero field the second Λ system moves against the clock pair by 1.4 kHz per milligauss. The field must therefore be held to a few milligauss in every direction ([Magnetic field](#magnetic-field)). Consider the tones held at their frequencies and a noise along the axis of <!--v:noisy_sigma-->30<!--/v--> mG rms, above the noise at the line frequency of an unshielded laboratory. It raises ⟨n⟩ after 10 ms at the optimum near zero field to <!--v:noisy_n-->1.1 × 10⁻²<!--/v-->, <!--v:noisy_compare-->above<!--/v--> that at high field. The optimum near zero field cools better only below about <!--v:cross_axial-->17<!--/v--> mG rms. At 30 G the same noise is a relative change of 10⁻³. It moves every transition by tens of kilohertz against detunings of tens of megahertz. Which configuration to use is therefore a question of engineering. One option is a field near zero held to milligauss by a magnetic shield or by active compensation. The other is a field of 30 G along the fiber ([Design choices](../DESIGN.md#two-field-configurations)).

## Clock-state light shifts and scattering

<!-- begin processes_text -->
![Light shifts and scattering of the clock states](images/fig12_shifts.png)

*__Fig. 6.12. Light shifts and scattering of the clock states by each tone.__ At the optimum, through the couplings that the master equation eliminates. (a) The light shift of |1,−1⟩ (filled) and of |2,+1⟩ (hatched) by each tone and by the four together. (b) The rate at which each tone excites them, on a logarithmic scale. Every tone also drives the clock state of the other ground hyperfine level, 5.9 to 8.7 GHz from resonance. Through the control and the F = 2 repumper these couplings shift |1,−1⟩ by −4.96 kHz. Through the probe and the F = 1 repumper they shift |2,+1⟩ by +0.13 kHz.*
<!-- end processes_text -->

<!-- begin far -->
Each tone also drives the sublevels of the other ground hyperfine level, 5.9 to 8.7 GHz from resonance: 24 of the 48 couplings of the tones (Fig. 6.12). The dark state lies mostly in |1,−1⟩, and there these weak couplings act in two ways. They shift it: through them the control and the F = 2 repumper lower |1,−1⟩ by 5.0 kHz, against a narrow resonance 35 kHz wide. The probe must be placed with this shift. And they excite it: with them, the eliminated couplings excite |1,−1⟩ at 59 s⁻¹ instead of 33 s⁻¹. Every photon scattered heats the axial motion and may leave the atom outside the clock pair. With the laboratory tones of the optimum held, a model that neglected them would give ⟨n⟩ after 10 ms = 4.84 × 10⁻³ instead of 4.97 × 10⁻³. This value is 2.6 percent lower, and the stationary ⟨n⟩ is 7.9 percent lower (`python run.py far`). The model keeps every coupling of every tone.
<!-- end far -->

Together the tones shift |1,−1⟩ by <!--v:shift_g1-->−4.0<!--/v--> kHz and |2,+1⟩ by <!--v:shift_g2-->+11.8<!--/v--> kHz (Fig. 6.12a). Through the same couplings the tones empty |1,−1⟩ at <!--v:rate_g1-->59<!--/v--> s⁻¹. This sublevel is the main component of the dark state. The largest share comes through the <!--v:dominant-->F = 1 repumper<!--/v--> (<!--v:rate_dominant-->30<!--/v--> s⁻¹, Fig. 6.12b). After 10 ms a fraction <!--v:outside-->0.18<!--/v--> of the atoms is outside the clock pair, mostly in <!--v:outside_1-->|1,0⟩<!--/v--> (<!--v:outside_1_pop-->0.16<!--/v-->) and <!--v:outside_2-->|1,+1⟩<!--/v--> (<!--v:outside_2_pop-->0.01<!--/v-->).

## Temperature dependence of the optimum

<!-- begin starts_text -->
![Temperature dependence of the optimum](images/fig13_starts.png)

*__Fig. 6.13. The optimum against the initial temperature.__ The optimum of each initial temperature (radial/axial), found by its own search. (a) The initial ⟨n⟩. (b) ⟨n⟩ after 10 ms and in the stationary state, and after 10 ms at the settings of the optimum for 200/30 µK (squares). (c) The fraction of atoms lost in 10 ms, with an upper bound where it lies below the resolution of the master equation. (d) The detuning Δ/2π of the control. (e) Its Rabi frequency Ω_c/2π. (f) The probe ratio Ω_p/Ω_c. (g) The width γ₊/2π of the narrow dressed state. (h) The two-photon detuning δ_eff/2π between the light-shifted clock states. (i) The frequency shift f_A of the backward beam. The back-reflection R is at its bound of 0.50 at every initial temperature. Diamonds outlined in vermilion give the optimum at high field from 200/30 µK. In (b) the open diamond is its stationary ⟨n⟩.*
<!-- end starts_text -->

At the settings of the optimum for 200/30 µK, the initial temperatures of 100/15 and 400/60 µK reach ⟨n⟩ after 10 ms = <!--v:at_default_colder-->4.52 × 10⁻³<!--/v--> and <!--v:at_default_hotter-->6.46 × 10⁻³<!--/v-->. Their own optima lower these (Fig. 6.13b) by factors of <!--v:gain_colder-->1.06<!--/v--> and <!--v:gain_hotter-->1.21<!--/v-->, to <!--v:n10_colder-->4.3 × 10⁻³<!--/v--> and <!--v:n10_hotter-->5.3 × 10⁻³<!--/v-->. At its own optimum the narrow resonance is γ₊/2π = <!--v:width_colder-->30.87<!--/v--> kHz wide for 100/15 µK and <!--v:width_hotter-->38.92<!--/v--> kHz for 400/60 µK, against <!--v:width-->34.50<!--/v--> kHz for 200/30 µK (Fig. 6.13g).

[Chapter 7](../07_f1_interference/README.md) adds the paths of both Λ systems through F′ = 1, which interfere with those through F′ = 2.

The derivations behind this chapter are in its [appendix](APPENDIX.md), and its numerical checks in its [validation](VALIDATION.md).

## References

1. J. Evers and C. H. Keitel, Europhys. Lett. **68**, 370 (2004).
2. M. Qiao, Y. Wang, Z. Cai, B. Du, P. Wang, C. Luan, W. Chen, H.-R. Noh, and K. Kim, Phys. Rev. Lett. **126**, 023604 (2021).
