# 7. F′ = 1 interference

<!-- begin nav -->
[← 6. Second dark resonance](../06_second_dark_state/README.md) · [All chapters](../README.md#chapters) · [Index](../INDEX.md) · [8. Frozen three-dimensional cloud →](../08_cloud/README.md)
<!-- end nav -->

Chapters 3 to 6 eliminate the couplings to F′ = 1 adiabatically. This chapter adds the paths through |1′,0⟩ and |1′,+1⟩ coherently to those through |2′,0⟩ and |2′,+1⟩, in both Λ systems. The two paths of each system interfere, and neither system keeps an exact dark state. The paths through F′ = 1 lie <!--v:hfs-->816.66<!--/v--> MHz further from resonance than those through F′ = 2. Re-optimizing lowers the detuning Δ/2π of the control from <!--v:Delta_prev-->49.0<!--/v--> to <!--v:Delta-->45.4<!--/v--> MHz and raises the axial field from <!--v:B_prev-->+52 mG<!--/v--> to <!--v:B-->+59 mG<!--/v--> (Table 7.1). The smaller detuning lowers the weight Δ/(Δ + ω′_hfs) of the paths through F′ = 1 ([Sect. 0.26](../00_theory/README.md#026-no-exact-dark-state)).

<!-- begin result -->
With the settings optimized for the initial temperature of 200/30 µK (radial/axial), the mean axial occupation ⟨n⟩ falls from 1.680 to 5.2 × 10⁻³ in 10 ms. After 10 ms 99.5 percent of the atoms are in the axial ground level. At the laser frequencies and the field of the optimum of chapter 6, the refinement of this chapter alone raises ⟨n⟩ after 10 ms by 8.4 percent. ⟨n⟩ after 10 ms goes from 5.0 × 10⁻³ to 5.4 × 10⁻³, and re-optimizing the settings brings it to 5.2 × 10⁻³ (Table 7.1).
<!-- end result -->

<!-- begin summary -->
| | optimum of chapter 6 | optimum of chapter 7 |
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
**Contents:** [Model and parameters](#model-and-parameters) · [Optimum, tolerances and initial temperatures](#optimum-tolerances-and-initial-temperatures) · [Fano profile and the two Λ systems](#fano-profile-and-the-two-λ-systems) · [Magnetic field](#magnetic-field) · [High-field optimum](#high-field-optimum) · [Clock-state light shifts and scattering](#clock-state-light-shifts-and-scattering) · [Temperature dependence of the optimum](#temperature-dependence-of-the-optimum) · [Initial internal state](#initial-internal-state) · [Search with the opposite sign of f_A](#search-with-the-opposite-sign-of-f_a)
<!-- end contents -->

## Model and parameters

### F′ = 1 excitation paths

The probe and the control drive each Λ system of chapter 6 through both excited hyperfine levels. The clock pair |1,−1⟩, |2,+1⟩ is driven through |2′,0⟩ and |1′,0⟩. The second pair |1,0⟩, |2,+2⟩ is driven through |2′,+1⟩ and |1′,+1⟩. Chapters 3 to 6 eliminate the couplings to F′ = 1 adiabatically, so that they enter only as a light shift and a scattering rate of each ground sublevel. This chapter keeps both excited sublevels of each Λ system in the master equation ([Appendix A](APPENDIX.md)), together with their coherences with its ground sublevels. The amplitudes of the two paths therefore add before the rate is taken.

At the optimum the control is detuned to the blue by Δ/2π = <!--v:Delta-->45.4<!--/v--> MHz from |2,+1⟩ → |2′,0⟩ and by <!--v:f1_detuning-->862<!--/v--> MHz from |2,+1⟩ → |1′,0⟩. The two-photon couplings through |2′,0⟩ and |1′,0⟩ have opposite signs. The path through |1′,0⟩ therefore lowers the two-photon coupling of the clock pair by <!--v:coupling_cut-->5.3<!--/v--> percent, the ratio of the two detunings. The dark state of the path through |2′,0⟩ (Eq. (A2)) is not dark on |1′,0⟩. There its two amplitudes add, and it scatters through |1′,0⟩ at twice the rate of the incoherent treatment ([Appendix B](APPENDIX.md)). At the field of the optimum the two-photon resonance of the second Λ system lies <!--v:second-->82<!--/v--> kHz from that of the clock pair.

### Level scheme and transitions

![The D1 manifold with the paths through F′ = 1 at the optimum](images/fig1_scheme.png)

*__Fig. 7.1. The D1 manifold with the paths through F′ = 1 at the optimum.__ The optimum of [Table 7.3](#optimum-tolerances-and-initial-temperatures). (a) Both Λ systems of the probe and the control are coherent through both excited hyperfine levels. The clock pair runs through |2′,0⟩ and |1′,0⟩ (vermilion), and the second pair through |2′,+1⟩ and |1′,+1⟩ (purple). Each system has the dark state of its two shaded ground sublevels. The settings of the electro-optic modulator (EOM) and the acousto-optic modulator (AOM) stand above the scheme. The gray figures centered above the sublevels are their populations after 10 ms at the optimum. An excited sublevel outside the coherent Λ systems holds the population that the adiabatically eliminated couplings drive into it. Each tone also drives the other ground hyperfine level, several GHz from resonance. The model includes these couplings, which the legend names and the scheme does not draw. (b to e) Each hyperfine level enlarged, with the energies relative to the level without field and trap light (dotted) on the scale at the right. The panels show the Zeeman splitting, the Stark shift of the lattice light (gray arrow), and the virtual levels of the tones with the arrows that reach them. The arrows are drawn with the slope they have in (a) and are therefore steeper by the enlargement. The distances of the virtual levels from the sublevels are the detunings of the table under (a). A label at the edge of a panel names a virtual level that lies beyond the panel. <!--v:annotations-->Red marks what this chapter adds: the paths through |1′,0⟩ and |1′,+1⟩, now coherent.<!--/v-->*

<!-- begin transitions -->
The visual cuts of Fig. 7.1 remove the D1 frequency and the ground hyperfine splitting. Their literature values carry their uncertainties in the last digits.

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
| paths through F′ = 1, coherent | each Λ system also through \|1′,0⟩ or \|1′,+1⟩ | the master equation keeps both excited sublevels of each Λ system, and the two paths interfere |
<!-- end parameters -->

*Table 7.2. The parameters that this chapter adds or changes. Every other parameter keeps its value from the previous chapters, beginning with [Table 1.2](../01_three_level/README.md#parameters).*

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

*Table 7.3. The optimum for the initial temperature of 200/30 µK, and the settings of the apparatus that realize it.*

### Map

![Optimization maps](images/fig2_map.png)

*__Fig. 7.2. Optimization maps.__ ⟨n⟩ after 10 ms (a) and in the stationary state (b) on a grid of <!--v:map_grid-->7 × 7<!--/v--> detunings and probe ratios around the optimum (star). The offset ε of the narrow resonance from the red sideband is held. So are δ_eff, f_A, R and B. The powers therefore follow the detuning. White lines are contours.*

At small probe ratios the cooling does not reach its stationary value within 10 ms. The lowest stationary ⟨n⟩ of the map is <!--v:ss_low-->4.2 × 10⁻³<!--/v--> and lies at Ω_p/Ω_c = <!--v:ss_low_ratio-->0.0508<!--/v-->. This probe is weaker than at the optimum after 10 ms, where Ω_p/Ω_c = <!--v:ratio-->0.0689<!--/v-->.

### Parameter tolerances and comparison with chapter 6

The frequencies and powers of the four tones and the field are held at the optimum of chapter 6. The model of this chapter then gives ⟨n⟩ after 10 ms = <!--v:n10_previous_config-->5.4 × 10⁻³<!--/v-->, against <!--v:n10_prev-->5.0 × 10⁻³<!--/v--> in the model of chapter 6 (Fig. 7.3a). The red sideband is then excited at <!--v:red_prev_here-->0.882<!--/v--> S₀, against <!--v:red-->0.893<!--/v--> S₀ at the optimum of this chapter. Here S₀ = Ω_p²/Γ is the peak rate of the probe transition alone. Re-optimizing lowers the detuning of the control from <!--v:Delta_prev-->49.0<!--/v--> to <!--v:Delta-->45.4<!--/v--> MHz and the probe ratio from <!--v:ratio_prev-->0.0707<!--/v--> to <!--v:ratio-->0.0689<!--/v-->. It raises the field from <!--v:B_prev-->+52 mG<!--/v--> to <!--v:B-->+59 mG<!--/v-->, and it brings ⟨n⟩ after 10 ms to <!--v:n10-->5.2 × 10⁻³<!--/v-->. This value lies a factor of <!--v:gain-->1.04<!--/v--> below that with the tones of chapter 6. It is <!--v:factor-->1.04<!--/v--> times the value of chapter 6 in its own model. The two-photon detuning δ_eff between the light-shifted clock states leaves out the light shift of the paths through F′ = 1, which this chapter makes coherent. The same probe therefore has a coordinate δ_eff <!--v:delta_shift-->17<!--/v--> kHz higher here than in chapter 6. The two-photon detuning δ of the tones does not depend on this, and the search raises it from <!--v:delta_prev-->+11.6<!--/v--> to <!--v:delta-->+24.8<!--/v--> kHz.

![Cooling at the optimum and its tolerances](images/fig3_optimum.png)

*__Fig. 7.3. Cooling at the optimum and its tolerances.__ (a) ⟨n⟩ against time from 200/30 µK at the optimum and at the optimum of chapter 6. The latter is shown in its own model, and in the model of this chapter with its tones and field held. (b, c) ⟨n⟩ after 10 ms and in the stationary state around the optimum. In (b) the abscissa is a common change of the powers of the control and the probe. In (c) it is the two-photon detuning between the light-shifted clock states, with the other coordinates (solid) or the powers of the four tones (dashed) held.*

A common change of the powers of the control and the probe by <!--v:power_step-->1.6<!--/v--> percent raises ⟨n⟩ after 10 ms by <!--v:power_tol-->2.2<!--/v--> percent (Fig. 7.3b). In chapter 6 the rise is <!--v:power_tol_prev-->1.9<!--/v--> percent. Over ±<!--v:delta_span-->12<!--/v--> kHz around the optimum in δ_eff, ⟨n⟩ after 10 ms rises by at most <!--v:delta_flat-->3<!--/v--> percent (Fig. 7.3c). Along this scan the other coordinates of the search are held, ε among them. The optical powers therefore change with δ_eff. With the powers of the four tones held instead, ε moves opposite to δ_eff (dashed). ⟨n⟩ after 10 ms then rises by <!--v:delta_held_low-->19<!--/v--> percent at −<!--v:delta_held_span-->12<!--/v--> kHz and by <!--v:delta_held_high-->14<!--/v--> percent at +<!--v:delta_held_span-->12<!--/v--> kHz. This second scan is the one that a measurement at fixed laboratory powers repeats.

### Cooling from each initial temperature

![Cooling from each initial temperature](images/fig4_dynamics.png)

*__Fig. 7.4. Cooling from 100/15, 200/30 and 400/60 µK.__ (a) ⟨n⟩ against time from each initial temperature, at its own optimum. (b) The populations P_n of the axial levels from 200/30 µK at its optimum, at <!--v:dynamics_times-->0, 0.3, 1, 3 and 10<!--/v--> ms. (c) The populations of the ground sublevels from 200/30 µK to 1 s (gray line at 10 ms) and in the stationary state (dots). The sublevels of F = 1 are solid. Those of F = 2 are dashed for odd m_F and dotted for even m_F.*

Fig. 7.4(c) follows the populations of the ground sublevels to 1 s. In the first tens of microseconds the populations oscillate while the dark state forms. Their frequency is that of the narrow dressed state, which the cooling condition places at δ₊ = ω_z ([Sect. 0.11](../00_theory/README.md#011-cooling-condition-and-cooling-limit)). From <!--v:settle-->16<!--/v--> ms on the fraction outside the clock pair stays within 10 percent of its stationary value of <!--v:outside_ss-->0.13<!--/v-->. There <!--v:outside_1-->|1,0⟩<!--/v--> holds <!--v:outside_1_ss-->0.12<!--/v-->. This fraction balances the leaks out of the clock pair against the return of these atoms, and a longer cooling does not remove it. The planned chapter [Optical pumping by a second tone on the EOM](../planned/13_optical_pumping.md) compares five ways to treat the atoms in |1,0⟩.

## Fano profile and the two Λ systems

### Fano profile

<!-- begin fano_text -->
![Fano profile of the dark state at the optimum](images/fig5_fano.png)

*__Fig. 7.5. The Fano profile of the dark state at the optimum, built from its resonances.__ The probe is offset by ν from its frequency at the optimum. Through each dressed state it excites the atom with the amplitude A_j(ν) = r_j/(ν − λ_j) (Eq. 2 of [`core/spectrum.py`](../core/spectrum.py)). The amplitudes add to A(ν), and the excitation rate is S(ν) = −2 Im A(ν). (a) Modulus of the amplitude of each resonance and of their sum over the whole spectrum, in units of S₀/2. Here S₀ = Ω_p²/Γ is the peak rate of the probe transition alone (dotted). The shaded band is the range of (c) to (e). (b) Their phases, those of the response −A_j. The phases turn by π across each resonance. (c, d) The same around the carrier and the motional sidebands. Their modulus scale shows the cancellation near the carrier. (e) The spectrum S(ν)/S₀ there on a logarithmic scale, with its values at the carrier (ν = 0) and at the two motional sidebands. The red sideband at ν = +(E₁ − E₀)/ħ cools, and the blue sideband at ν = −(E₁ − E₀)/ħ heats. The arrow marks the full width at half maximum of the narrow peak. In (e) the spectrum of the second Λ system is drawn in units of its own S₀.*

The broad resonances (mostly |1′,0⟩ and |2′,0⟩) are the probe transition, shifted by the control. The narrow one (mostly |2,+1⟩) is the F = 2 sublevel of the Λ system, which the control mixes with the excited state. The probe drives all of them from the same ground state and back. Their amplitudes therefore add before the rate is taken, and the resonances form a Fano profile (a, b). Below the narrow resonance its amplitude and that of the broad ones have nearly opposite phases (d). Where their moduli are equal they cancel (c), and the atom is dark. Above the narrow resonance its phase has turned by π. There the amplitudes add and the narrow peak appears. The best cancellation lies at ν/2π = +36.4 kHz. There the moduli are in the ratio 1.000 and the phases 1.000 π apart, and 2|A|/S₀ falls to 1.0 × 10⁻⁴. The rate S = −2 Im A is lowest at ν/2π = +5.1 kHz instead, where it is 4.8 × 10⁻⁵ S₀.

The second Λ system is driven through |2′,+1⟩ and |1′,+1⟩. The table gives the narrow peak of each Λ system and its offset from the red sideband at +299.2 kHz (e).

| | clock Λ system | second Λ system |
|---|---|---|
| offset from the red sideband | −0.1 kHz | +0.6 kHz |
| width γ/2π (full width at half maximum) | 38.5 kHz, 6.7 × 10⁻³ Γ | 25.9 kHz |
| excitation of the red sideband relative to the blue one | 834 | 481 |
<!-- end fano_text -->

### The two paths of each Λ system

<!-- begin interference_text -->
![The two Λ systems](images/fig6_interference.png)

*__Fig. 7.6. The two Λ systems of the probe and the control at the optimum, in the representation of Fano.__ The colors are those of the level scheme: the clock system (vermilion) and the second system translated by one unit of m (purple). Each reaches its excited state through F′ = 2 and through F′ = 1. (a, b) The modulus of the amplitude of the path of each system through each excited sublevel and of their sum A(ν). The amplitude of a path is A_k(ν) = b_k[(ν − H)⁻¹b]_k with the Hamiltonian H and the probe couplings b of Eq. (1) of [`core/spectrum.py`](../core/spectrum.py). The moduli are in units of S₀/2 of the probe transition of the clock system, around the carrier and the motional sidebands. (c, d) Their phases. (e) The spectrum S(ν) = −2 Im A(ν) of each system, and the sum of the two weighted by the populations of the systems after 10 ms at the optimum. (f) The weighted rates pS/S₀ at the blue sideband, the carrier and the red sideband. Here p is the population of each system.*

The probe and the control drive two Λ systems at once. These systems are the clock system |1,−1⟩–|2′,0⟩–|2,+1⟩ and the second system |1,0⟩–|2′,+1⟩–|2,+2⟩, the same three sublevels translated by one unit of m. Each reaches its excited state through two paths, through F′ = 2 and through F′ = 1. The two paths of one system start and end in the same ground sublevels: their amplitudes add before the rate is taken, and they interfere (a to d). The table gives the ratio of the probe to the control coupling on each path.

| path | clock system | second system |
|---|---|---|
| through F′ = 2 | +0.0689 | +0.1462 |
| through F′ = 1 | −0.0689 | −0.0487 |

The two ratios of each system have opposite signs, so that no superposition of the two ground sublevels is dark on both paths. Without the decay of the F = 2 sublevel through the other tones, each path alone has an exact dark state. There 2|A|/S₀ falls to zero within the precision of the search (below 10⁻⁹). With both paths the sum falls at best to 9.9 × 10⁻⁵ for the clock system at ν/2π = +36.4 kHz. For the second system it falls to 8.8 × 10⁻⁵ at +118.4 kHz.

Above the minimum of its sum each narrow amplitude turns by π and the narrow peak appears. The table compares the narrow peaks of the two systems (e).

| | clock system | second system |
|---|---|---|
| dipole factor of the control leg | 1/4 | 1/6 |
| shift of the narrow peak from the minimum by the control | 261 kHz | 181 kHz |
| narrow peak ν/2π | +299.1 kHz | +299.8 kHz |
| dipole factor of the probe leg | 1/12 | 1/4 |
| height of the narrow peak | 0.89 S₀ | 2.67 S₀ |

The control leg of the second system has the smaller dipole factor, and the control shifts its peak less. The offset of the two minima makes up the difference. Both narrow peaks therefore lie on the red sideband at +299.2 kHz. The probe leg of the second system has the larger dipole factor. Its peak is therefore higher, and each of its atoms is excited on the red sideband 3.0 times as fast.

With σ light and the field along the axis the two systems do not interfere. Their ground sublevels differ in m_F by an odd number, and a pair of σ couplings changes m_F by 0 or ±2 ([Sect. 0.20](../00_theory/README.md#020-the-second-λ-system)). An atom is thus in one system or the other, and their rates add. The weights are the populations of the systems after 10 ms, 0.83 and 0.15. An atom passes from one system to the other only through an excitation and a spontaneous emission. The second system gives 36 percent of the weighted rate on the red sideband, which cools. It gives 49 percent of the weighted rate on the blue sideband, which heats. The carrier lies 103 kHz from the lowest rate of the second system. At the carrier this system scatters 1.6 × 10⁻³ S₀ against 4.9 × 10⁻⁵ S₀ for the clock system and gives 86 percent of the weighted rate (f).
<!-- end interference_text -->

**Compared with chapter 6.** In chapter 6 the path through |1′,0⟩ is eliminated. The amplitude of the clock system without the decay of |2,+1⟩ then falls to <!--v:depth_closed_prev-->zero within the precision of the search (below 10⁻⁹)<!--/v-->. With the coherent path it falls at best to <!--v:depth_closed-->9.9 × 10⁻⁵<!--/v-->. The two coupling ratios of the clock system are <!--v:r2-->0.0689<!--/v--> through F′ = 2 and <!--v:r1-->−0.0689<!--/v--> through F′ = 1. They are equal in modulus and opposite in sign ([Appendix B](APPENDIX.md)), so that no superposition of |1,−1⟩ and |2,+1⟩ is dark on both paths. The residual stays small because the path through F′ = 1 lies <!--v:hfs-->816.66<!--/v--> MHz further from resonance.

## Magnetic field

### Magnetic-field robustness

<!-- begin field_text -->
![Cooling against the magnetic field](images/fig7_field.png)

*__Fig. 7.7. Cooling against the magnetic field.__ ⟨n⟩ after 10 ms from 200/30 µK at the settings of the optimum. (a) Along the fiber axis over ±4 G in steps of 0.25 G (dots), with the scans around the optimum merged. The dotted line marks the clock field of chapter 5, +3.229 G. There the clock transition is stationary in the field (it is not at the opposite sign). The star marks the optimum. (b) Along the axis within ±30 mG of the optimum, in steps of 1 mG. (c) Against a transverse field at the axial field of the optimum. The dotted line is ⟨n⟩ without it. (d) Averaged over a quasi-static Gaussian field noise against its rms. The noise is along the axis (filled) or isotropic with the same rms in each Cartesian component (open). The dotted line is ⟨n⟩ without noise. The dashed line is the same average at the other optimum of the search, B = +30.0 G.*

Every scan and average of this section re-tunes the four tones at each field, as an experiment recalibrated at each field would. The dash-dotted curves hold the tones at their frequencies instead. Along the axis the field moves the two-photon resonance of the second Λ system against that of the clock pair by 1.40 MHz/G. The narrow peak of the excitation spectrum is γ/2π = 38.5 kHz wide at half maximum. The cooling therefore changes on a field scale of about 27 mG. The scans around the optimum resolve it in steps of 1 mG within ±30 mG and of 10 mG within ±250 mG. At the settings of the optimum, ⟨n⟩ after 10 ms for 1 G ≤ |B| ≤ 4 G is 18 to 32 times its value at the optimum field (Fig. 7.7a). Around the optimum at B = +0.059 G, the table gives the offsets of the field at which ⟨n⟩ reaches a multiple of its value (b).

| ⟨n⟩ after 10 ms | offset below the optimum | offset above the optimum |
|---|---|---|
| 1.1 times its value | −10 mG | +10 mG |
| 2 times its value | −40 mG | +27 mG |

A transverse field B_t tilts the quantization axis by arctan(B_t/|B|). Each beam is σ with respect to the fiber. With respect to the field it also has a π component and a component of the opposite σ. These components open transitions out of the dark state. In panel (c) a transverse field of 10 mG raises ⟨n⟩ after 10 ms by 4.4 percent, and one of 50 mG by a factor of 7.0.

Field noise slower than the 10 ms of cooling is quasi-static for each atom, and the averages of panel (d) treat all noise in this way. Drifts over seconds to hours from the temperature and the currents of the laboratory are of this kind. A calibration of the field on the atoms removes them between runs, for instance by maximizing the cooling itself. Noise at the line frequency of 50 or 60 Hz changes the field within one cooling. For it the quasi-static average is an approximation. For scale, an unshielded laboratory typically shows field noise of order 1 to 10 mG at the line frequency. A magnetic shield with active stabilization brings it to the order of 0.1 mG or below. The averages span this range with the rms values 0.1, 0.3, 1, 3, 10, 30 mG. Up to 3 mG rms the averages lie within 2 percent of ⟨n⟩ at the exact field. At larger rms the table gives them as multiples of that value (d).

| rms of the noise | along the axis | isotropic |
|---|---|---|
| 10 mG | 1.11 | 1.23 |
| 30 mG | 2.3 | 6.9 |

At the other optimum of the search at B = +30.0 G, the averages stay within 0.1 percent of their value at the smallest rms up to 30 mG rms (dashed).

The re-tuned control and probe keep their detunings from the shifted clock transitions. They also keep the two-photon detuning δ_eff between the light-shifted clock states. Noise faster than any recalibration leaves the tones at their laboratory frequencies instead. The tones may thus be held at their frequencies, powers and polarizations at the optimum (dash-dotted in b to d). ⟨n⟩ after 10 ms then differs from its re-tuned value by at most the amounts of the table.

| with the tones held | largest difference of ⟨n⟩ after 10 ms |
|---|---|
| axial field within ±30 mG | 0.5 percent |
| transverse field of up to 200 mG | 347 percent |
| averages over a noise of up to 10 mG rms | 0.9 percent |
| averages over a larger noise | 1.2 percent |

Up to 10 mG rms the averages of panel (d) hold for both protocols. With the tones held and the field reversed to B = −0.059 G, ⟨n⟩ after 10 ms is 2.92 × 10⁻². This value is 5.6 times that at the optimum. The two-photon resonance of the second Λ system then lies on the other side of that of the clock pair ([Design choices](../DESIGN.md#sign-of-the-field)).
<!-- end field_text -->

<!--v:doubling_text-->With the tones held at their frequencies at the optimum, ⟨n⟩ after 10 ms doubles under a quasi-static field noise of 13.6 mG rms in each Cartesian component or 24.9 mG rms along the axis. In [chapter 6](../06_second_dark_state/README.md) the values are 13.4 and 25.2 mG. The paths through F′ = 1 thus change the tolerance to field noise by less than 2 percent. These tolerances are model estimates. With a field across the fiber the model keeps the axial emission pattern and computes 20 axial levels. The result is scaled by the ratio of the results with 46 and 20 levels at zero tilt ([Known limitations](../docs/LIMITATIONS.md#effects-omitted-from-the-cooling-models)).<!--/v-->

## High-field optimum

<!-- begin highfield -->
The magnetic field has two optima, and the second one cools by another mechanism (Fig. 7.8a). The difference lies in what happens to the atoms that leave the clock pair:

* **Where the atoms leak.** The probe and the control excite the clock pair almost only to |2′,0⟩. Two times in three this state decays out of the clock pair into |1,0⟩, |1,+1⟩ or |2,−1⟩ ([Sect. 0.18](../00_theory/README.md#018-leaks-out-of-the-clock-pair-and-repumpers)). There the clock Λ system no longer cools the atom, and the photons that return it to the clock pair heat it.
* **Near zero field at +59 mG,** |1,0⟩ is a ground sublevel of the second Λ system. The field places the narrow resonance of this system near that of the clock system ([Fano profile and the two Λ systems](#fano-profile-and-the-two-λ-systems)). The atoms that land there are cooled where they are.
* **At +30.0 G,** the Zeeman energy μ_B B/h = 42.0 MHz matches the detuning Δ/2π = 42.7 MHz of the probe and the control. The Zeeman shifts then bring the tones within 13 to 29 MHz of the transitions out of these three sublevels and |2,0⟩. Both tones stay 42.7 MHz from the transitions of the clock pair. The cooling light itself thus returns the leaked atoms to the clock pair.
* **At the intermediate field of 1 G,** neither happens. The table gives the cooling there with the settings of each optimum (Fig. 7.8a, b).

| at 1 G, with the settings of | the optimum near zero field | the optimum at high field |
|---|---|---|
| ⟨n⟩ after 10 ms, as a multiple of its value at the optimum | 30 | 31 |
| atoms outside the clock pair after 10 ms | 8.7 percent | 12 percent |

The minimum lies near μ_B B = ħΔ, where the probe stands midway between the transitions out of |1,0⟩ and |1,+1⟩ and empties both quickly ([Sect. 0.23](../00_theory/README.md#023-the-optimum-at-high-field)).

![Low-field and high-field operating points](images/fig8_two_optima.png)

*__Fig. 7.8. The two optima of the field.__ (a) ⟨n⟩ after 10 ms against the axial field, and the two optima (stars). Every other setting of the optimum near zero field (solid) or of the optimum at high field (dashed) is held, referred to the transitions shifted at each field. (b) The population outside the clock pair after 10 ms, the same way. (c) ⟨n⟩ against time at each optimum, and its stationary value (dotted). (d) The populations of |1,0⟩, |1,+1⟩ and |2,−1⟩ against time at each optimum. These are the sublevels into which |2′,0⟩ decays out of the clock pair. (e, f) ⟨n⟩ after 10 ms relative to its value at each optimum with every other setting held. It is drawn against a common change of the powers of the control and the probe and against the two-photon detuning δ_eff between the light-shifted clock states. The gray line marks a rise by 10 percent.*

The populations of Fig. 7.8d show the two mechanisms. The table gives the population of |1,0⟩ at each optimum.

| population of \|1,0⟩ | near zero field | at high field |
|---|---|---|
| largest | 30 percent at 1.2 ms | 16 percent at 0.13 ms |
| after 10 ms | 15 percent | 0.38 percent |

Near zero field the second Λ system cools the atoms in |1,0⟩. At high field the sublevels |1,+1⟩ and |2,−1⟩ stay below 6.2 percent and 0.32 percent. The tones return the atoms that leak to the clock pair instead of cooling them where they land. After 1 ms ⟨n⟩ is 2.6 × 10⁻¹ at high field and 1.4 × 10⁻¹ near zero field (Fig. 7.8c). Table 7.4 gives the changes of the powers and of δ_eff that raise ⟨n⟩ after 10 ms by 10 percent within the scanned ranges (Fig. 7.8e, f).

The optimum at high field comes from the search that begins at the optimum at high field of chapter 6, within ±50 G. This search converges at B = +30.0 G, with ⟨n⟩ after 10 ms = 8.2 × 10⁻³ (Table 7.4). This value is 1.58 times that of the optimum near zero field, and 99.4 percent of the atoms are in the axial ground level. Apart from the field, the settings of this optimum differ little from those of the optimum near zero field. The control is detuned by Δ/2π = 42.7 MHz, against 45.4 MHz.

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

*Table 7.4. The optimum near zero field and the optimum at high field for the initial temperature of 200/30 µK (radial/axial), with every atom initially in |F = 1, m_F = −1⟩.*

![The level scheme at the optimum at high field](images/fig9_highfield.png)

*__Fig. 7.9. The level scheme at the optimum at high field.__ At B = +30.0 G, drawn as Fig. 7.1 with the population of each sublevel after 10 ms. Red marks the transitions out of the sublevels into which the atoms leak. The Zeeman shifts bring these transitions within 13 to 29 MHz of the tones, against 42.7 MHz for the transitions of the clock pair.*

Near zero field the Zeeman shifts are tens of kilohertz, and every transition of the probe and the control lies at nearly the same detuning Δ. At +30.0 G they are 21 MHz per unit of m in the ground state (μ_B B/2h) and 7 MHz in F′ = 2 (μ_B B/6h, Fig. 7.9). They separate the transitions by tens of megahertz. The table gives the detunings of the tones from the transitions out of the leak sublevels.

| tone | transition | detuning |
|---|---|---|
| probe | \|1,+1⟩ → \|2′,+2⟩ | −13.1 MHz |
| probe | \|1,0⟩ → \|2′,+1⟩ | +14.7 MHz |
| control | \|2,−1⟩ → \|2′,−2⟩ | +14.8 MHz |
| control | \|2,0⟩ → \|2′,−1⟩ | +28.8 MHz |

Both tones stay 42.7 MHz from the transitions of the clock pair. Closer to resonance, the tones scatter the atoms out of the leak sublevels several times faster than near zero field. The dark state of the clock pair keeps the detuning that sets its narrow resonance. The second Λ system lies 42 MHz from its two-photon resonance and no longer cools.

With the tones held at their frequencies, the axial field at high field may move by −0.61/+0.55 G before ⟨n⟩ after 10 ms rises by 10 percent. Near zero field and with the tones held as well, ⟨n⟩ rises by 10 percent when the field moves by −10/+9 mG. The table of [Magnetic field](#magnetic-field) gives the offsets with tones that follow the field. A field of 1 G across the axis lowers ⟨n⟩ after 10 ms at high field by 9.0 percent. The search varies the field along the axis alone, so this optimum may still improve across it.

The sign of the field matters here as well. With the field reversed to B = −30.0 G and every other setting referred to the shifted transitions, the Zeeman shifts move the tones away from the leak transitions. ⟨n⟩ after 10 ms is then 9.0 × 10⁻¹.

⟨n⟩ after 10 ms at high field is averaged over a quasi-static field noise of up to 30 mG rms along the axis or isotropic. This average changes by less than 0.1 percent ([Magnetic field](#magnetic-field)).

At high field the dark state of the clock pair keeps its Fano profile (Fig. 7.10). Its narrow peak lies 0.3 kHz below the red sideband. The second Λ system lies 42 MHz from its two-photon resonance. It has no narrow peak near the motional sidebands of the clock pair, and the figure leaves it out. Fig. 7.11 gives the light shifts and the scattering of the clock states by each tone there.

![Fano profile of the dark state at the optimum at high field](images/fig10_highfield_fano.png)

*__Fig. 7.10. The Fano profile of the dark state at the optimum at high field, built from its resonances.__ The probe is offset by ν from its frequency at the optimum. Through each dressed state it excites the atom with the amplitude A_j(ν) = r_j/(ν − λ_j) (Eq. 2 of [`core/spectrum.py`](../core/spectrum.py)). The amplitudes add to A(ν), and the excitation rate is S(ν) = −2 Im A(ν). (a) Modulus of the amplitude of each resonance and of their sum over the whole spectrum, in units of S₀/2. Here S₀ = Ω_p²/Γ is the peak rate of the probe transition alone (dotted). The shaded band is the range of (c) to (e). (b) Their phases, those of the response −A_j. The phases turn by π across each resonance. (c, d) The same around the carrier and the motional sidebands. Their modulus scale shows the cancellation near the carrier. (e) The spectrum S(ν)/S₀ there on a logarithmic scale, with its values at the carrier (ν = 0) and at the two motional sidebands. The red sideband at ν = +(E₁ − E₀)/ħ cools, and the blue sideband at ν = −(E₁ − E₀)/ħ heats. The arrow marks the full width at half maximum of the narrow peak.*

The broad resonances (mostly |1′,0⟩ and |2′,0⟩) are the probe transition, shifted by the control. The narrow one (mostly |2,+1⟩) is the F = 2 sublevel of the Λ system, which the control mixes with the excited state. The probe drives all of them from the same ground state and back. Their amplitudes therefore add before the rate is taken, and the resonances form a Fano profile (a, b). Below the narrow resonance its amplitude and that of the broad ones have nearly opposite phases (d). Where their moduli are equal they cancel (c), and the atom is dark. Above the narrow resonance its phase has turned by π. There the amplitudes add and the narrow peak appears. The best cancellation lies at ν/2π = +21.7 kHz. There the moduli are in the ratio 1.000 and the phases 1.000 π apart, and 2|A|/S₀ falls to 1.0 × 10⁻⁴. The rate S = −2 Im A is lowest at ν/2π = −8.3 kHz instead, where it is 4.8 × 10⁻⁵ S₀.

The table gives the narrow peak and its offset from the red sideband at +299.2 kHz (e).

| | narrow peak |
|---|---|
| offset from the red sideband | −0.3 kHz |
| width γ/2π (full width at half maximum) | 42.6 kHz, 7.4 × 10⁻³ Γ |
| excitation of the red sideband relative to the blue one | 810 |

![Light shifts and scattering of the clock states](images/fig11_highfield_shifts.png)

*__Fig. 7.11. Light shifts and scattering of the clock states by each tone.__ At the optimum at high field, through the couplings that the master equation eliminates. (a) The light shift of |1,−1⟩ (filled) and of |2,+1⟩ (hatched) by each tone and by the four together. (b) The rate at which each tone excites them, on a logarithmic scale. Every tone also drives the clock state of the other ground hyperfine level, 6.0 to 8.7 GHz from resonance. Through the control and the F = 2 repumper these couplings shift |1,−1⟩ by −4.83 kHz. Through the probe and the F = 1 repumper they shift |2,+1⟩ by +0.11 kHz. A 0 marks a tone whose couplings to a clock state all lie in its coherent block, which the master equation keeps.*
<!-- end highfield -->

## Clock-state light shifts and scattering

<!-- begin processes_text -->
![Light shifts and scattering of the clock states](images/fig12_shifts.png)

*__Fig. 7.12. Light shifts and scattering of the clock states by each tone.__ At the optimum, through the couplings that the master equation eliminates. (a) The light shift of |1,−1⟩ (filled) and of |2,+1⟩ (hatched) by each tone and by the four together. (b) The rate at which each tone excites them, on a logarithmic scale. A 0 marks a tone whose couplings to a clock state all lie in its coherent block, which the master equation keeps.*
<!-- end processes_text -->

<!-- begin far -->
Each tone also drives the sublevels of the other ground hyperfine level, 5.9 to 8.7 GHz from resonance: 24 of the 48 couplings of the tones (Fig. 7.12). The dark state lies mostly in |1,−1⟩, and there these weak couplings act in two ways. They shift it: through them the control and the F = 2 repumper lower |1,−1⟩ by 4.8 kHz, against a narrow resonance 39 kHz wide. The probe must be placed with this shift. And they excite it: with them, the eliminated couplings excite |1,−1⟩ at 53 s⁻¹ instead of 28 s⁻¹. Every photon scattered heats the axial motion and may leave the atom outside the clock pair. With the laboratory tones of the optimum held, a model that neglected them would give ⟨n⟩ after 10 ms = 5.00 × 10⁻³ instead of 5.17 × 10⁻³. This value is 3.3 percent lower, and the stationary ⟨n⟩ is 7.5 percent lower (`python run.py far`). The model keeps every coupling of every tone.
<!-- end far -->

Together the tones shift |1,−1⟩ by <!--v:shift_g1-->−4.0<!--/v--> kHz and |2,+1⟩ by <!--v:shift_g2-->−4.9<!--/v--> kHz (Fig. 7.12a). Through the same couplings the tones empty |1,−1⟩ at <!--v:rate_g1-->53<!--/v--> s⁻¹. This is the main component of the dark state. The <!--v:dominant-->F = 1 repumper<!--/v--> gives the largest share of <!--v:rate_dominant-->28<!--/v--> s⁻¹ (Fig. 7.12b). It repumps nothing at the optimum ([Design choices](../DESIGN.md#sign-of-the-acousto-optic-frequency-shift)). After 10 ms a fraction <!--v:outside-->0.17<!--/v--> of the atoms is outside the clock pair, mostly in <!--v:outside_1-->|1,0⟩<!--/v--> (<!--v:outside_1_pop-->0.15<!--/v-->) and <!--v:outside_2-->|1,+1⟩<!--/v--> (<!--v:outside_2_pop-->0.01<!--/v-->).

## Temperature dependence of the optimum

At the settings of the optimum for 200/30 µK, the initial temperatures of 100/15 and 400/60 µK reach ⟨n⟩ after 10 ms = <!--v:at_default_colder-->4.79 × 10⁻³<!--/v--> and <!--v:at_default_hotter-->6.29 × 10⁻³<!--/v-->. Their own optima lower these by factors of <!--v:gain_colder-->1.06<!--/v--> and <!--v:gain_hotter-->1.14<!--/v--> (Fig. 7.13b).

The start at 400/60 µK has more quanta to remove in 10 ms. The search therefore chooses a stronger probe, which cools faster. From 100/15 to 400/60 µK the probe ratio rises from <!--v:ratio_colder-->0.0488<!--/v--> to <!--v:ratio_hotter-->0.0805<!--/v-->. The width γ₊/2π of the narrow dressed state rises from <!--v:width_colder-->35.15<!--/v--> through <!--v:width-->38.69<!--/v--> to <!--v:width_hotter-->42.29<!--/v--> kHz (Fig. 7.13f, g).

<!-- begin starts_text -->
![Temperature dependence of the optimum](images/fig13_starts.png)

*__Fig. 7.13. The optimum against the initial temperature.__ The optimum of each initial temperature (radial/axial), found by its own search. (a) The initial ⟨n⟩. (b) ⟨n⟩ after 10 ms and in the stationary state, and after 10 ms at the settings of the optimum for 200/30 µK (squares). (c) The fraction of atoms lost in 10 ms, with an upper bound where it lies below the resolution of the master equation. (d) The detuning Δ/2π of the control. (e) Its Rabi frequency Ω_c/2π. (f) The probe ratio Ω_p/Ω_c. (g) The width γ₊/2π of the narrow dressed state. (h) The two-photon detuning δ_eff/2π between the light-shifted clock states. (i) The frequency shift f_A of the backward beam. The back-reflection R is at its bound of 0.50 at every initial temperature. Diamonds outlined in vermilion give the optimum at high field from 200/30 µK. In (b) the open diamond is its stationary ⟨n⟩.*
<!-- end starts_text -->

## Initial internal state

Every chapter starts each atom in \|1,−1⟩, one state of the clock pair. This is the state reached by a complete optical pumping, which the model does not include. The tones themselves pump an atom from the other sublevels. The control empties \|2,−1⟩, \|2,0⟩ and \|2,+2⟩. The probe empties \|1,+1⟩ and the F = 2 repumper empties \|2,−2⟩. The sublevel \|1,0⟩ is cooled by the second Λ system where it is ([Design choices](../DESIGN.md#sign-of-the-acousto-optic-frequency-shift)). Started from mixtures over several sublevels, the atom at the optimum for 200/30 µK reaches a ⟨n⟩ after 10 ms <!--v:start_low-->+8<!--/v--> to <!--v:start_high-->+10<!--/v--> percent higher (Fig. 7.14b). The pumping slows the first millisecond of the cooling (a), and the clock pair holds a few percent fewer atoms after 10 ms (c).

<!-- begin start_states_text -->
![Four initial internal states](images/fig14_start_states.png)

*__Fig. 7.14. Four initial internal states.__ At the optimum for 200/30 µK, the atoms start from |1,−1⟩ or from equal mixtures without coherence. The mixtures are over the three sublevels of F = 1, the five of F = 2 and all eight ground sublevels. In each case the atoms have the thermal axial distribution of 200/30 µK (`python run.py start_states`, core.manifold.run_start_states). (a) ⟨n⟩ from each mixture relative to ⟨n⟩ from |1,−1⟩, against time. (b) The change of ⟨n⟩ (filled) and of the population 1 − P₀ outside the axial ground level (hatched) after 10 ms, against the start in |1,−1⟩. (c) The population of the clock pair after 10 ms.*
<!-- end start_states_text -->

## Search with the opposite sign of f_A

The search is repeated from the mirrored setting, with the frequency shift of the acousto-optic modulator (AOM) at f_A > 0. It converges after <!--v:other_iterations-->165<!--/v--> iterations at f_A = <!--v:aom_other-->+980<!--/v--> MHz, driven at <!--v:drive_other-->490<!--/v--> MHz. There ⟨n⟩ after 10 ms = <!--v:n10_other-->2.1 × 10⁻²<!--/v-->, which is <!--v:other_factor-->4.1<!--/v--> times the optimum. Two of its settings end on the bounds of their searched ranges: ε at <!--v:eps_other-->−50<!--/v--> kHz and δ_eff at <!--v:deff_other-->+300<!--/v--> kHz. The latter lies <!--v:deff_gap-->1.2<!--/v--> kHz below the axial trap frequency ω_z/2π = <!--v:omega_z-->301.24<!--/v--> kHz. There the two tones approach the resonance of Raman sideband cooling, a scheme this study does not search. With f_A > 0 the F = 2 repumper lies above F′ = 2, far from every F = 2 transition. Only this repumper can empty \|2,−2⟩, which is therefore emptied slowly ([Design choices](../DESIGN.md#sign-of-the-acousto-optic-frequency-shift)). Within the searched ranges, f_A < 0 remains the better sign.

[Chapter 8](../08_cloud/README.md) spreads the atoms across the fiber core, where the lattice and the cooling beams are weaker.

The derivations behind this chapter are in its [appendix](APPENDIX.md), and its numerical checks in its [validation](VALIDATION.md).
