# 2. Lattice-site motion

<!-- begin nav -->
[← 1. Three-level model](../01_three_level/README.md) · [All chapters](../README.md#the-refinements-chapter-by-chapter) · [Index](../INDEX.md) · [3. D1 manifold →](../03_d1_manifold/README.md)
<!-- end nav -->

Chapter 1 treats the axial motion as a harmonic oscillator. The lattice site is the potential U sin²(k_t z) of the standing wave. In this site the level spacing decreases by about one lattice-photon recoil energy per quantum, E_r/h = <!--v:recoil-->2.03<!--/v--> kHz. The red sideband of each level therefore lies at its own frequency, while the narrow resonance is only a few kilohertz wide. This chapter replaces the oscillator with the bound states of the site and re-optimizes the four settings. The optimum moves to a smaller detuning and a stronger probe. These changes widen the narrow resonance from <!--v:width1-->7.80<!--/v--> to <!--v:width2-->17.73<!--/v--> kHz so that it covers the red sidebands of more levels. This widening costs a higher limit (Γ/4Δ)² (Table 2.1).

<!-- begin result -->
With the settings optimized for the initial temperature of 200/30 µK (radial/axial), the mean axial occupation ⟨n⟩ falls from 1.680 to 8.3 × 10⁻⁴ in 10 ms. After 10 ms more than 99.9 percent of the atoms are in the axial ground level. At the settings of the optimum of chapter 1, the refinement of this chapter alone raises ⟨n⟩ after 10 ms by a factor of 942. ⟨n⟩ after 10 ms goes from 1.0 × 10⁻⁴ to 9.8 × 10⁻², and re-optimizing the settings brings it to 8.3 × 10⁻⁴ (Table 2.1).
<!-- end result -->

<!-- begin summary -->
| | chapter 1 | chapter 2 |
|---|---|---|
| ⟨n⟩ after 10 ms, model of chapter 1 | 1.0 × 10⁻⁴ | — |
| ⟨n⟩ after 10 ms, model of chapter 2 | 9.8 × 10⁻² | 8.3 × 10⁻⁴ |
| detuning of the control Δ/2π | 244.1 MHz | 104.1 MHz |
| two-photon detuning of the tones δ/2π | +30.8 kHz | +25.8 kHz |
| control: Ω_c/2π, power | 18.02 MHz, 0.68 µW | 11.61 MHz, 0.28 µW |
| probe: Ω_p/2π, power | 0.245 MHz, 0.37 nW | 0.519 MHz, 1.68 nW |
<!-- end summary -->

*Table 2.1. The optima of chapters 1 and 2 for the initial temperature of <!--v:T_radial-->200<!--/v-->/<!--v:T_axial-->30<!--/v--> µK (radial/axial), with every atom initially in |F = 1, m_F = −1⟩.*

<!-- begin contents -->
**Contents:** [Model and parameters](#model-and-parameters) · [Anharmonic red sidebands](#anharmonic-red-sidebands) · [Optimum, tolerances and initial temperatures](#optimum-tolerances-and-initial-temperatures) · [Fano profile](#fano-profile) · [The optimum against the initial temperature](#the-optimum-against-the-initial-temperature)
<!-- end contents -->

## Model and parameters

### Model

The internal states, the fields and the master equation are those of chapter 1 ([model](../01_three_level/README.md#model)). Only the axial motion changes. Its Hamiltonian describes one lattice site,

```math
H_z = \frac{p_z^2}{2m} + U\sin^2(k_t z), \qquad |k_t z| \le \frac{\pi}{2}, \qquad (2.1)
```

with p_z the axial momentum and U/h = <!--v:U-->11.19<!--/v--> MHz the depth. The wave number of the lattice light is k_t = 2π/λ_t. The potential is held at U beyond the edges of the site. The eigenstates |n⟩ have energies E_n measured from the lowest. They are computed by diagonalization in a basis of harmonic-oscillator states ([Appendix A](APPENDIX.md#a-site-spectrum)). The model keeps the N = <!--v:N_lattice-->46<!--/v--> lowest levels, which lie below U and are converged in the basis. A recoil into higher levels counts as loss. These levels lie close to the top of the site and tunnel to its neighbors. The recoil e^{iη(a + a†)} of every photon is evaluated in the eigenbasis of the site ([Appendix B](APPENDIX.md#b-diagonalization)). Here η is the Lamb–Dicke parameter of chapter 1 and a + a† = z/z₀ is the position in units of z₀ = (ħ/2mω_z)^{1/2}. The operators a and a† are those of the harmonic oscillator of chapter 1. They serve as a basis and are not those of the site. Every atom is initially in |g₁⟩ = |F = 1, m_F = −1⟩. The distribution over the kept levels is thermal, P_n ∝ exp(−E_n/k_BT). The levels lie below those of the harmonic oscillator. The mean at 30 µK is therefore ⟨n⟩ = <!--v:nstart-->1.680<!--/v-->, which exceeds the <!--v:nstart_prev-->1.615<!--/v--> of chapter 1.

The search runs in four coordinates ([Appendix C](APPENDIX.md#c-search-coordinates)). The first two are the detuning Δ and the probe ratio Ω_p/Ω_c. The third is the two-photon detuning δ. The fourth is the offset ε of the narrow resonance from the red sideband of the harmonic oscillator. The offset is defined by δ₊ = ω_z + δ + ε and fixes the common power.

### Parameters

<!-- begin parameters -->
| quantity | value | in this chapter |
|---|---|---|
| axial motion, lattice site | bound states of the site U sin²(k_t z) of the standing wave | 46 levels kept, and a recoil above them is loss |
| initial internal state and initial temperature, radial/axial, in the lattice site | all atoms in \|1,−1⟩, every other sublevel empty. 100/15 µK (⟨n⟩ = 0.632), 200/30 µK (⟨n⟩ = 1.680) and 400/60 µK (⟨n⟩ = 3.969) | the internal state is that of a complete optical pumping, which the model assumes. The axial temperature sets the thermal distribution over the bound levels of the site, and the radial temperature acts from chapter 8 |
<!-- end parameters -->

*Table 2.2. The parameters that this chapter adds or changes. Every other parameter keeps its value from the previous chapters, beginning with [Table 1.2](../01_three_level/README.md#parameters).*

## Anharmonic red sidebands

Chapter 1 treats the axial motion as a harmonic oscillator of frequency ω_z, set by the curvature at the bottom of the lattice site. The site itself is the potential U sin²(k_t z) of the standing wave. Its level spacing decreases with the level n by about one lattice-photon recoil energy per quantum, E_r = (ħk_t)²/2m. The red sideband of each level therefore lies at its own frequency, while the narrow resonance of chapter 0 is only a few kilohertz wide.

In the site the red sideband (E_n − E_{n−1})/h of the level n decreases with n. The sideband is <!--v:spacing1-->299.2<!--/v--> kHz for n = 1 and <!--v:spacing2-->297.1<!--/v--> kHz for n = 2. For the highest kept level the sideband falls to <!--v:spacing_top-->120.5<!--/v--> kHz. The harmonic oscillator places every sideband at ω_z/2π = <!--v:harmonic-->301.24<!--/v--> kHz (Fig. 2.1a). Near the bottom of the site the decrease is E_r/h = <!--v:recoil-->2.03<!--/v--> kHz per quantum, as perturbation theory predicts ([Appendix A](APPENDIX.md#a-site-spectrum)).

![Red sidebands of the lattice site](images/fig1_sidebands.png)

*__Fig. 2.1. Red sidebands of the lattice site.__ (a) The red-sideband frequency of the lowest twenty axial levels in the harmonic oscillator and in the lattice site. The horizontal bands mark the narrow resonance at the optimum of this chapter (gray) and at that of chapter 1 (hatched). The resonance is centered at δ₊ − δ and has the full width γ₊. (b) The cooling rate per quantum Γ V² |G(Δ + δ + ω_n)|² that the narrow resonance gives each level of the site at the two optima. Here ω_n is the red sideband of the level (chapter 0, Eq. 0.22). The panel also shows the rate of every level of the harmonic oscillator at the optimum of chapter 1. <!--v:annotations-->Red marks what this chapter adds: the red sideband of the anharmonic site and the loss above its bound levels.<!--/v-->*

The narrow resonance of chapter 1 has the width <!--v:width1-->7.80<!--/v--> kHz and is centered at <!--v:narrow1-->301.3<!--/v--> kHz. This resonance covers the red sidebands of the levels n ≤ <!--v:last1-->1<!--/v--> only, within half its width. The level n = 10 cools <!--v:rate_drop-->28<!--/v--> times more slowly per quantum than n = 1 (Fig. 2.1b). The higher levels of a thermal cloud at 30 µK therefore cool slowly, and the cloud keeps a tail at high n after 10 ms. The optimum of this chapter widens the resonance to <!--v:width2-->17.73<!--/v--> kHz and centers it at <!--v:narrow2-->297.3<!--/v--> kHz, below the harmonic sideband. The resonance then covers the levels n ≤ <!--v:last2-->6<!--/v-->.

## Optimum, tolerances and initial temperatures

### Optimum

<!-- begin optimum -->
| setting | value |
|---|---|
| initial internal state | \|g₁⟩, the ground state of the probe, \|g₂⟩ and \|e⟩ empty |
| initial temperature, radial and axial, and initial ⟨n⟩ | 200 µK, 30 µK, 1.680 |
| detuning of the control Δ/2π | 104.1 MHz |
| two-photon detuning δ/2π | +25.8 kHz |
| control: Ω_c/2π, power | 11.61 MHz, 0.28 µW |
| probe: Ω_p/2π, power | 0.519 MHz, 1.68 nW |
| probe ratio Ω_p/Ω_c | 0.0447 |
| Ω²/[4ω_z(Δ + ω_z)] with Ω² = Ω_c² + Ω_p², which is 1 where the light shift δ₊ of the narrow dressed state of the three-level atom equals ω_z | 1.07 |
| ⟨n⟩ after 10 ms | 8.3 × 10⁻⁴ |
| population outside the axial ground level after 10 ms, 1 − P₀ | 5.6 × 10⁻⁴ |
| stationary ⟨n⟩ | 6.8 × 10⁻⁴ |
<!-- end optimum -->

*Table 2.3. The optimum of the three-level model with the axial motion of the lattice site, for the initial temperature of 200/30 µK. The powers are those of a guided LP01 beam that produces the stated Rabi frequency on the fiber axis ([chapter 1, Appendix B](../01_three_level/APPENDIX.md#b-rabi-frequencies-and-powers)).*

### Map

![Optimization maps](images/fig2_map.png)

*__Fig. 2.2. Optimization maps.__ ⟨n⟩ after 10 ms (a) and in the stationary state (b) over the detuning and the probe ratio around the optimum (star), with ε and δ held. White lines are contours.*

### Comparison with chapter 1, and tolerances

At the settings of the optimum of chapter 1 the lattice site gives ⟨n⟩ after 10 ms = <!--v:n10_previous_config-->9.8 × 10⁻²<!--/v--> (Fig. 2.3a). The harmonic model of chapter 1 gives <!--v:n10_prev-->1.0 × 10⁻⁴<!--/v-->. The optimum moves from Δ/2π = <!--v:Delta_prev-->244.1<!--/v--> MHz and Ω_p/Ω_c = <!--v:ratio_prev-->0.0136<!--/v--> in chapter 1 to Δ/2π = <!--v:Delta-->104.1<!--/v--> MHz and Ω_p/Ω_c = <!--v:ratio-->0.0447<!--/v-->. The new optimum brings ⟨n⟩ after 10 ms to <!--v:n10-->8.3 × 10⁻⁴<!--/v-->. This value is a factor of <!--v:gain-->119<!--/v--> below the value at the settings of chapter 1 and <!--v:factor-->7.9<!--/v--> times the value of chapter 1 in its own model. The lower detuning widens the narrow resonance from γ₊/2π = <!--v:width1-->7.80<!--/v--> kHz to <!--v:width2-->17.73<!--/v--> kHz, Eq. (0.11). The resonance then covers the red sidebands of more levels ([anharmonic red sidebands](#anharmonic-red-sidebands)). The on-resonance cooling rate (2η)²Ω_p²/Γ of Eq. (0.28) rises by a factor of <!--v:probe_gain-->4.5<!--/v--> with the stronger probe. The limit (Γ/4Δ)² rises from <!--v:floor_prev-->3.5 × 10⁻⁵<!--/v--> to <!--v:floor-->1.9 × 10⁻⁴<!--/v-->, and the stationary ⟨n⟩ is <!--v:nss-->6.8 × 10⁻⁴<!--/v-->.

The optimum is also broader than that of chapter 1. A common change of both powers by <!--v:power_step-->1.6<!--/v--> percent raises ⟨n⟩ after 10 ms by <!--v:power_tol-->10.7<!--/v--> percent, against a factor of <!--v:power_rise_prev-->13<!--/v--> in chapter 1. Over ±<!--v:delta_span-->12<!--/v--> kHz around the optimum in δ the value of ⟨n⟩ rises by at most <!--v:delta_flat-->3<!--/v--> percent (Fig. 2.3b, c). Along the scan in the two-photon detuning the other coordinates of the search are held, ε among them. The optical powers therefore change with δ. It is not a scan at fixed laboratory powers ([Known limitations](../docs/LIMITATIONS.md)). The two-photon detuning is therefore determined only to a few kilohertz.

![Cooling at the optimum and its tolerances](images/fig3_optimum.png)

*__Fig. 2.3. Cooling at the optimum and its tolerances.__ (a) ⟨n⟩ against time from 200/30 µK at the optimum and at the optimum of chapter 1 in its harmonic model and in the model of this chapter. (b, c) ⟨n⟩ after 10 ms and in the stationary state around the optimum. The abscissa is a common change of the powers of the control and the probe in (b) and the two-photon detuning in (c).*

### Cooling dynamics from 100/15, 200/30 and 400/60 µK

![Cooling dynamics from each initial temperature](images/fig4_dynamics.png)

*__Fig. 2.4. Cooling dynamics from 100/15, 200/30 and 400/60 µK.__ (a) ⟨n⟩ against time from each initial temperature, at its own optimum. (b) The populations P_n of the axial levels from 200/30 µK at its optimum at 0 and 0.3 ms and at 1, 3 and 10 ms. After 10 ms the levels from n = 5 up keep populations of a few 10⁻⁷ each. They are the remainder of the thermal tail and together make up <!--v:tail-->18<!--/v--> percent of ⟨n⟩. The small rise at the highest kept level results from truncating the motion at that level. The rise occurs at populations below 10⁻⁷. The [validation](VALIDATION.md) bounds its weight.*

### Discussion

The anharmonicity of the site is a large correction to the model of chapter 1. At the optimum of chapter 1 the narrow resonance addresses only the lowest red sidebands. The levels above them hold much of a thermal cloud at 30 µK and cool slowly. Re-optimizing recovers most of this loss by widening the resonance. The remaining cost is the higher limit (Γ/4Δ)² of a wider resonance at a smaller detuning. The resonance width is therefore set by the spread of the red sidebands over the occupied levels and no longer by the cooling time alone ([spread of the sidebands](APPENDIX.md#a-site-spectrum)). The wider resonance also tolerates more of the radial variation of the light shift. The resonance stays within half its width of the red sideband out to r = <!--v:r_tol-->2.6<!--/v--> µm from the axis, against <!--v:r_tol_prev-->2.3<!--/v--> µm in chapter 1. Within that distance lie <!--v:inside-->7<!--/v--> percent of a cloud at 200 µK. Chapters 8 to 10 address the radial distribution of the atoms.

From chapter 3 on, the axial motion is that of the site. Chapter 3 replaces the Λ system by the sixteen sublevels of the D1 line.

## Fano profile

<!-- begin fano_text -->
![Fano profile of the dark state at the optimum](images/fig5_fano.png)

*__Fig. 2.5. The Fano profile of the dark state at the optimum, built from its resonances.__ The probe is offset by ν from its frequency at the optimum. Through each dressed state it excites the atom with the amplitude A_j(ν) = r_j/(ν − λ_j) (Eq. 2 of [`core/spectrum.py`](../core/spectrum.py)). The amplitudes add to A(ν), and the excitation rate is S(ν) = −2 Im A(ν). (a) Modulus of the amplitude of each resonance and of their sum over the whole spectrum, in units of S₀/2. Here S₀ = Ω_p²/Γ is the peak rate of the probe transition alone (dotted). The shaded band is the range of (c) to (e). (b) Their phases, those of the response −A_j. The phases turn by π across each resonance. (c, d) The same around the carrier and the motional sidebands. Their modulus scale shows the cancellation at the carrier. (e) The spectrum S(ν)/S₀ there on a logarithmic scale, with its values at the carrier (ν = 0) and at the two motional sidebands. The red sideband at ν = +(E₁ − E₀)/ħ cools, and the blue sideband at ν = −(E₁ − E₀)/ħ heats. The arrow marks the full width at half maximum of the narrow peak.*

The broad resonance (mostly |2′,0⟩) is the probe transition, shifted by the control. The narrow one (mostly |2,+1⟩) is the F = 2 sublevel of the Λ system, which the control mixes with the excited state. The probe drives all of them from the same state and back. Their amplitudes therefore add before the rate is taken (a, b). Two resonances behave in the same way in a Fano profile. Below the narrow resonance its amplitude and that of the broad one have nearly opposite phases (d). Where their moduli are equal they cancel (c): the atom is dark, and the probe does not excite the carrier. Above the narrow resonance its phase has turned by π. There the amplitudes add and the narrow peak appears. The best cancellation lies at ν/2π = −25.8 kHz. There the moduli are in the ratio 1.000 and the phases 1.000 π apart, and 2|A|/S₀ falls to zero within the precision of the search (below 10⁻⁹).

The table gives the narrow peak and its offset from the red sideband at +299.2 kHz (e).

| | narrow peak |
|---|---|
| offset from the red sideband | −2.5 kHz |
| width γ/2π (full width at half maximum) | 17.7 kHz, 3.1 × 10⁻³ Γ |
| excitation of the red sideband relative to the blue one | 5.8 × 10³ |
<!-- end fano_text -->

## The optimum against the initial temperature

<!-- begin starts_text -->
![The optimum against the initial temperature](images/fig6_starts.png)

*__Fig. 2.6. The optimum against the initial temperature.__ The optimum of each initial temperature (radial/axial), found by its own search. (a) The initial ⟨n⟩. (b) ⟨n⟩ after 10 ms and in the stationary state, and after 10 ms at the settings of the optimum for 200/30 µK (squares). (c) The fraction of atoms lost in 10 ms, with an upper bound where it lies below the resolution of the master equation. (d) The detuning Δ/2π of the control. (e) Its Rabi frequency Ω_c/2π. (f) The probe ratio Ω_p/Ω_c. (g) The width γ₊/2π of the narrow dressed state. (h) The two-photon detuning δ/2π. (i) The light-shift ratio Ω²/[4ω_z(Δ + ω_z)], with Ω² = Ω_c² + Ω_p², which is 1 where the light shift δ₊ of the narrow dressed state of the three-level atom equals ω_z.*
<!-- end starts_text -->

The optimum follows the thermal distribution of each initial temperature (Fig. 2.6). The cloud at 400/60 µK occupies more levels, whose red sidebands spread further. Its optimum widens the narrow resonance to γ₊/2π = <!--v:width_hotter-->26.49<!--/v--> kHz at Δ/2π = <!--v:Delta_hotter-->69.6<!--/v--> MHz. The cloud at 100/15 µK occupies fewer levels. Its optimum narrows the resonance to <!--v:width_colder-->9.55<!--/v--> kHz at Δ/2π = <!--v:Delta_colder-->195.0<!--/v--> MHz, which lowers the limit (Γ/4Δ)². After 10 ms the cloud at 100/15 µK reaches ⟨n⟩ = <!--v:n10_colder-->2.3 × 10⁻⁴<!--/v--> and that at 400/60 µK <!--v:n10_hotter-->1.7 × 10⁻³<!--/v-->. At the settings of the optimum for 200/30 µK the two clouds would reach <!--v:at_default_colder-->6.79 × 10⁻⁴<!--/v--> and <!--v:at_default_hotter-->3.28 × 10⁻²<!--/v-->. Re-optimizing for the initial temperature therefore lowers ⟨n⟩ after 10 ms by a factor of <!--v:gain_colder-->3.0<!--/v--> at 100/15 µK and <!--v:gain_hotter-->19<!--/v--> at 400/60 µK (Fig. 2.6b). The settings must therefore match the temperature of the cloud that the preceding cooling stage delivers.

[Chapter 3](../03_d1_manifold/README.md) replaces the Λ system with the sixteen sublevels of the D1 line. From chapter 3 on, the axial motion is that of the site.

The derivations behind this chapter are in its [appendix](APPENDIX.md), and its numerical checks in its [validation](VALIDATION.md).
