# 2. Lattice-site motion: optimum, tolerances and initial temperatures

<!-- begin nav -->
[← 1. Three-level model](../../01_three_level/README.md) · [2. Lattice-site motion](../README.md) · [All chapters](../../README.md#the-refinements-chapter-by-chapter) · [Index](../../INDEX.md) · [3. D1 manifold →](../../03_d1_manifold/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [Optimum](#optimum) · [Map](#map) · [Comparison with chapter 1, and tolerances](#comparison-with-chapter-1-and-tolerances) · [Initial temperature](#initial-temperature) · [Discussion](#discussion)
<!-- end contents -->

## Optimum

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

*Table 2.3. The optimum of the three-level model with the axial motion of the lattice site, for the initial temperature of 200/30 µK. The powers are those of a guided LP01 beam that produces the stated Rabi frequency on the fiber axis ([chapter 1, Appendix B](../../01_three_level/details/APPENDIX.md#b-rabi-frequencies-and-powers)).*

## Map

![Optimization maps](../images/fig2_map.png)

*__Fig. 2.2. Optimization maps.__ ⟨n⟩ after 10 ms (a) and in the stationary state (b) over the detuning and the probe ratio around the optimum (star), with ε and δ held. White lines are contours.*

## Comparison with chapter 1, and tolerances

At the settings of the optimum of chapter 1, the lattice site gives ⟨n⟩ after 10 ms = <!--v:n10_previous_config-->9.8 × 10⁻²<!--/v-->, against <!--v:n10_prev-->1.0 × 10⁻⁴<!--/v--> in the harmonic model of chapter 1 (Fig. 2.3a). The optimum moves from Δ/2π = <!--v:Delta_prev-->244.1<!--/v--> MHz and Ω_p/Ω_c = <!--v:ratio_prev-->0.0136<!--/v--> in chapter 1 to Δ/2π = <!--v:Delta-->104.1<!--/v--> MHz and Ω_p/Ω_c = <!--v:ratio-->0.0447<!--/v-->, and brings ⟨n⟩ after 10 ms to <!--v:n10-->8.3 × 10⁻⁴<!--/v-->, a factor of <!--v:gain-->119<!--/v--> below the value at the settings of chapter 1 and <!--v:factor-->7.9<!--/v--> times the value of chapter 1 in its own model. The lower detuning widens the narrow resonance from γ₊/2π = <!--v:width1-->7.80<!--/v--> kHz to <!--v:width2-->17.73<!--/v--> kHz, Eq. (0.11), so that it covers the red sidebands of more levels ([anharmonic red sidebands](SIDEBANDS.md#anharmonic-red-sidebands)), and the stronger probe raises the on-resonance cooling rate, (2η)²Ω_p²/Γ, Eq. (0.28), by a factor of <!--v:probe_gain-->4.5<!--/v-->. The limit (Γ/4Δ)² rises from <!--v:floor_prev-->3.5 × 10⁻⁵<!--/v--> to <!--v:floor-->1.9 × 10⁻⁴<!--/v-->, and the stationary ⟨n⟩ is <!--v:nss-->6.8 × 10⁻⁴<!--/v-->.

The optimum is also broader than that of chapter 1: a common change of both powers by <!--v:power_step-->1.6<!--/v--> percent raises ⟨n⟩ after 10 ms by <!--v:power_tol-->10.7<!--/v--> percent, against a factor of <!--v:power_rise_prev-->13<!--/v--> in chapter 1, and over ±<!--v:delta_span-->12<!--/v--> kHz around the optimum in δ it rises by at most <!--v:delta_flat-->3<!--/v--> percent (Fig. 2.3b, c). Along the scan in the two-photon detuning the other coordinates of the search, ε among them, are held, so that the optical powers change with δ. It is not a scan at fixed laboratory powers ([Known limitations](../../docs/LIMITATIONS.md)). The two-photon detuning is therefore determined only to a few kilohertz.

![Cooling at the optimum and its tolerances](../images/fig3_optimum.png)

*__Fig. 2.3. Cooling at the optimum and its tolerances.__ (a) ⟨n⟩ against time from 200/30 µK, at the optimum, and at the optimum of chapter 1 in its harmonic model and in the model of this chapter. (b, c) ⟨n⟩ after 10 ms and in the stationary state against a common change of the powers of the control and the probe, and against the two-photon detuning, around the optimum.*

## Initial temperature

<!-- begin starts_text -->
![The optimum against the initial temperature](../images/fig6_starts.png)

*__Fig. 2.6. The optimum against the initial temperature.__ The optimum of each initial temperature, radial/axial, found by its own search. (a) The initial ⟨n⟩. (b) ⟨n⟩ after 10 ms and in the stationary state, and after 10 ms at the settings of the optimum for 200/30 µK (squares). (c) The fraction of atoms lost in 10 ms, with an upper bound where it lies below the resolution of the master equation. (d to i) The detuning Δ/2π of the control, its Rabi frequency Ω_c/2π, the probe ratio Ω_p/Ω_c, the width γ₊/2π of the narrow dressed state, the two-photon detuning δ/2π and the light-shift ratio Ω²/[4ω_z(Δ + ω_z)], with Ω² = Ω_c² + Ω_p², which is 1 where the light shift δ₊ of the narrow dressed state of the three-level atom equals ω_z.*
<!-- end starts_text -->

The optimum follows the thermal distribution of each initial temperature (Fig. 2.6). The cloud at 400/60 µK occupies more levels, whose red sidebands spread further, and its optimum widens the narrow resonance to γ₊/2π = <!--v:width_hotter-->26.49<!--/v--> kHz at Δ/2π = <!--v:Delta_hotter-->69.6<!--/v--> MHz. The cloud at 100/15 µK occupies fewer levels, and its optimum narrows the resonance to <!--v:width_colder-->9.55<!--/v--> kHz at Δ/2π = <!--v:Delta_colder-->195.0<!--/v--> MHz, which lowers the limit (Γ/4Δ)². After 10 ms the cloud at 100/15 µK reaches ⟨n⟩ = <!--v:n10_colder-->2.3 × 10⁻⁴<!--/v--> and that at 400/60 µK <!--v:n10_hotter-->1.7 × 10⁻³<!--/v-->. At the settings of the optimum for 200/30 µK the two clouds would reach <!--v:at_default_colder-->6.79 × 10⁻⁴<!--/v--> and <!--v:at_default_hotter-->3.28 × 10⁻²<!--/v-->, so re-optimizing for the initial temperature lowers ⟨n⟩ after 10 ms by a factor of <!--v:gain_colder-->3.0<!--/v--> at 100/15 µK and <!--v:gain_hotter-->19<!--/v--> at 400/60 µK (Fig. 2.6b). The settings must therefore match the temperature of the cloud that the preceding cooling stage delivers.

![Cooling dynamics from each initial temperature](../images/fig4_dynamics.png)

*__Fig. 2.4. Cooling dynamics from 100/15, 200/30 and 400/60 µK.__ (a) ⟨n⟩ against time from each initial temperature, at its own optimum. (b) The populations P_n of the axial levels from 200/30 µK at its optimum, at 0, 0.3, 1, 3 and 10 ms. After 10 ms the levels from n = 5 up keep populations of a few 10⁻⁷ each, the remainder of the thermal tail, which together make up <!--v:tail-->18<!--/v--> percent of ⟨n⟩. The small rise at the highest kept level, at populations below 10⁻⁷, results from truncating the motion at that level, and the [validation](VALIDATION.md) bounds its weight.*

## Discussion

The anharmonicity of the site is a large correction to the model of chapter 1. At the optimum of chapter 1 the narrow resonance addresses only the lowest red sidebands, and the levels above them, which hold much of a thermal cloud at 30 µK, cool slowly. Re-optimizing recovers most of this loss by widening the resonance. The remaining cost is the higher limit (Γ/4Δ)² of a wider resonance at a smaller detuning. The resonance width is therefore set by the spread of the red sidebands over the occupied levels, about nE_r for the level n, and no longer by the cooling time alone. At a fixed temperature about k_BT/ħω_z levels are occupied, so the spread of their red sidebands, about k_BT E_r/ħω_z, falls as the inverse square root of the lattice power. The wider resonance also tolerates more of the radial variation of the light shift: it stays within half its width of the red sideband out to r = <!--v:r_tol-->2.6<!--/v--> µm from the axis, against <!--v:r_tol_prev-->2.3<!--/v--> µm in chapter 1, and <!--v:inside-->7<!--/v--> percent of a cloud at 200 µK lie within that distance. Chapters 8 to 10 address the radial distribution of the atoms.

From chapter 3 on, the axial motion is that of the site. Chapter 3 replaces the Λ system by the sixteen sublevels of the D1 line.
