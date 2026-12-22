# Theory: Four paths in two Λ systems

<!-- begin nav -->
[← Magnetic-field optimization](magnetic_field.md) · [Theory](README.md) · [All chapters](../README.md#chapters) · [Index](../docs/INDEX.md) · [1. Three-level model →](../chapters/01_three_level/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [T.25 Two excited hyperfine levels, four paths](#t25-two-excited-hyperfine-levels-four-paths) · [T.26 No exact dark state](#t26-no-exact-dark-state) · [T.27 The amplitude of two paths](#t27-the-amplitude-of-two-paths) · [T.28 Closed forms of the Fano profiles of chapters 6 and 7](#t28-closed-forms-of-the-fano-profiles-of-chapters-6-and-7) · [References](#references)
<!-- end contents -->

## T.25 Two excited hyperfine levels, four paths

The probe and the control reach the excited sublevel of each Λ system in both excited hyperfine levels. F′ = 1 lies ω′_hfs/2π = <!--v:hfs-->816.66<!--/v--> MHz below F′ = 2 (Fig. T.11). The clock pair meets |2′,0⟩ and |1′,0⟩, and the second pair |2′,+1⟩ and |1′,+1⟩.

The spectrum of the probe is the sum of four paths in two systems. The two paths of one system start and end in the same ground sublevels. Their amplitudes therefore add before the rate is taken, and they interfere. With σ light and the field along the axis the two systems do not interfere (Sect. T.20). Their rates add, weighted by their populations. This is the 2 × 2 structure of the Fano figures of chapters 6 and 7.

The couplings of the paths through F′ = 1 are those through F′ = 2 times the ratios κ_c for the control and κ_p for the probe. These are ratios of dipole matrix elements of the diagonalization. The clock system has κ_c = <!--v:kc_clock-->−1<!--/v--> and κ_p = <!--v:kp_clock-->+1<!--/v-->, and the second one κ_c = <!--v:kc_second-->−√3<!--/v--> and κ_p = <!--v:kp_second-->+1/√3<!--/v-->.

The signs follow from the electron and the nucleus. In the basis |m_J′⟩|m_I⟩ of 5P₁/₂, |F′ = 2, 0⟩ and |F′ = 1, 0⟩ are the symmetric and the antisymmetric superposition of |+1/2, −1/2⟩ and |−1/2, +1/2⟩. A dipole transition changes m_J and leaves m_I unchanged, so the σ⁺ probe takes |1,−1⟩ only to |+1/2, −1/2⟩ and the σ⁻ control takes |2,+1⟩ only to |−1/2, +1/2⟩. The probe therefore reaches the two excited hyperfine levels with the same sign. The control reaches them with opposite signs. Hence κ_cκ_p = −1 in both systems.

![The couplings of the two Λ systems](images/fig11_paths_scheme.png)

*__Fig. T.11. The four paths of the probe and the control.__ The ground and excited sublevels of the clock (a) and the second (b) Λ system. The couplings of the probe (dashed) and of the control (solid) are labeled with their dipole matrix elements. The probe propagates along −z and the control along +z. The unit is ⟨J = 1/2‖er‖J′ = 1/2⟩, from the diagonalization at zero field. The ratios κ_c and κ_p of the couplings through F′ = 1 to those through F′ = 2 are also given. The diagram shows the couplings and their signs. The energies of the sublevels are those of Fig. 3.1 of [chapter 3](../chapters/03_d1_manifold/README.md#model-and-parameters).*

**Discussion.** Without the excited hyperfine splitting the probe and the control would excite two orthogonal states, |+1/2, −1/2⟩ and |−1/2, +1/2⟩. They would form no Λ system at all. The interference of EIT on the D1 line exists because the control is detuned from F′ = 2 by Δ, much less than ω′_hfs. One excited hyperfine level therefore dominates.

## T.26 No exact dark state

A ground superposition c₁|g₁⟩ + c₂|g₂⟩ is dark only if it is dark on every excited state it reaches. By Eq. (T.5) on each path Ω_p c₁ + Ω_c c₂ = 0 and κ_pΩ_p c₁ + κ_cΩ_c c₂ = 0. A nonzero superposition satisfies both only if

```math
\kappa_c = \kappa_p, \qquad (T.41)
```

the same ratio of probe to control coupling on both paths. On the D1 line κ_c = −κ_p in the clock system and κ_c = −3κ_p in the second. The superposition dark on the path through F′ = 2 is therefore bright on the path through F′ = 1, where its two amplitudes add. For the clock system its excitation through |1′,0⟩ is twice the sum of the incoherent rates of its two components ([Appendix B of chapter 7](../chapters/07_f1_interference/APPENDIX.md#b-dark-state-on-f--1)). Neither system keeps an exact dark state.

The two paths also share the two-photon coupling between the ground states. This is the amplitude of the Raman transition |g₁⟩ → |g₂⟩. It is a sum over the excited states of Ω_pΩ_c/2D for each, with its signs. With κ_cκ_p = −1 the path through F′ = 1 lowers it by the fraction Δ/(Δ + ω′_hfs). This is <!--v:raman_cut0-->23<!--/v--> percent at the detuning of Table T.1 and <!--v:raman_cut7-->5.3<!--/v--> percent at the optimum of chapter 7. For Δ ≫ ω′_hfs the two paths cancel and the Raman coupling vanishes.

**Discussion.** Eq. (T.41) fails for every setting, so no setting removes the path through F′ = 1. The settings control only its weight, through the ratio of the two detunings Δ/(Δ + ω′_hfs). This is a second reason for which the optima of the D1 line lie at Δ/2π of tens of megahertz. The first is the cooling rate that Eq. (T.29) allows.

## T.27 The amplitude of two paths

With the two excited states eliminated (|δ| ≪ Δ) the amplitude of the probe of one system is ([Appendix E](APPENDIX.md#e-two-excited-states))

```math
A(\delta) = \chi_p + \frac{\chi_R^2}{\delta - \chi_c} = \chi_p\frac{\delta - \delta_0}{\delta - \chi_c}, \qquad \delta_0 = \chi_c - \frac{\chi_R^2}{\chi_p}, \qquad (T.42)
```

with

```math
\chi_p = \frac{\Omega_p^2}{4}\left(\Pi_2 + \kappa_p^2\Pi_1\right), \qquad \chi_c = \frac{\Omega_c^2}{4}\left(\Pi_2 + \kappa_c^2\Pi_1\right), \qquad \chi_R = \frac{\Omega_p\Omega_c}{4}\left(\Pi_2 + \kappa_c\kappa_p\Pi_1\right), \qquad \Pi_2 = \frac{1}{\Delta + i\Gamma/2}, \qquad \Pi_1 = \frac{1}{\Delta + \omega'_\mathrm{hfs} + i\Gamma/2}, \qquad (T.43)
```

where δ is the two-photon detuning of the system. The Rabi frequencies on its path through F′ = 2 are Ω_c and Ω_p. Π₂ and Π₁ are the propagators of the two excited states, which are eliminated. Each term has a meaning. χ_p is the complex light shift of |g₁⟩ by the probe. It is the background that the broad resonances give. χ_c is the complex light shift of |g₂⟩ by the control through both excited levels. Its real part places the narrow resonance, and −2 Im χ_c = γ₊ is its width. χ_R is the two-photon coupling of the two paths with their signs. With one path (Π₁ = 0) Eq. (T.42) is the Fano profile of Sect. T.6, and δ₀ = 0. With two paths,

```math
\delta_0 = \frac{\Omega_c^2}{4}\frac{(\kappa_c - \kappa_p)^2\Pi_2\Pi_1}{\Pi_2 + \kappa_p^2\Pi_1}, \qquad (T.44)
```

which vanishes only for κ_c = κ_p, Eq. (T.41). Equations (T.42) to (T.44) give each feature of the profile, here for Γ ≪ Δ and with κ_cκ_p = −1:

* **The minimum.** δ₀ is complex. A has its zero below the real axis, so |A| has a nonzero minimum at Re δ₀. For the clock system Re δ₀ is Ω_c²/(2Δ + ω′_hfs).
* **The narrow peak** lies at Re χ_c = (Ω_c²/4)[1/Δ + κ_c²/(Δ + ω′_hfs)]: the path through F′ = 1 adds its own light shift to that of Eq. (T.10). For the clock system it lies (Ω_c²/4Δ)ω′_hfs²/[(Δ + ω′_hfs)(2Δ + ω′_hfs)] above the minimum, less than the δ₊ of one path.
* **The width** is γ₊ = Γ(Ω_c²/4)[1/Δ² + κ_c²/(Δ + ω′_hfs)²]: the path through F′ = 1 adds its scattering.
* **The zeros of the two paths.** The amplitude of each path vanishes where the ground superposition is dark on that path. For the clock system this is at Ω_c²/2(Δ + ω′_hfs) for the path through F′ = 2 and at Ω_c²/2Δ for the path through F′ = 1. They lie on the two sides of the narrow peak.

The height of the narrow peak is 4|χ_R|²/γ₊. It is lower than the S₀ of one path, because the path through F′ = 1 lowers the two-photon coupling and widens the resonance:

```math
\frac{S_\mathrm{peak}}{S_0} = \frac{\omega_\mathrm{hfs}'^2}{(\Delta + \omega'_\mathrm{hfs})^2 + \kappa_c^2\Delta^2}. \qquad (T.45)
```

The depth of the minimum is set by the ratio of the natural width to the excited hyperfine splitting alone, whatever the detuning and the Rabi frequencies:

```math
\frac{2|A|_\mathrm{min}}{S_0} = \left(\frac{\Gamma}{2\omega'_\mathrm{hfs}}\right)^2(\kappa_c - \kappa_p)^2(1 + \kappa_p^2), \qquad (T.46)
```

that is 2(Γ/ω′_hfs)² = <!--v:depth_clock-->9.9 × 10⁻⁵<!--/v--> for the clock system and (16/9)(Γ/ω′_hfs)² = <!--v:depth_second-->8.8 × 10⁻⁵<!--/v--> for the second.

Figure T.12 shows the two systems at the detuning and the probe ratio of Table T.1. The control is lowered by the factor <!--v:path_scale-->0.900<!--/v--> to Ω_c/2π = <!--v:path_Oc-->15.63<!--/v--> MHz. The narrow peak of the clock system then lies on the red sideband again. With the control of Table T.1 the path through F′ = 1 adds <!--v:path_shift-->71<!--/v--> kHz to its light shift. The minimum of |A| of the clock system lies at <!--v:path_min-->185.5<!--/v--> kHz, against <!--v:path_min_cf-->185.6<!--/v--> kHz from Eq. (T.44). There 2|A|/S₀ = <!--v:path_depth-->9.9 × 10⁻⁵<!--/v-->. The narrow peak is <!--v:path_height-->0.555<!--/v--> S₀ high, against <!--v:path_height_cf-->0.556<!--/v--> S₀ from Eq. (T.45).

The paths vanish at <!--v:path_zero2-->114.5<!--/v--> and <!--v:path_zero1-->488.0<!--/v--> kHz. On the carrier the clock system scatters <!--v:path_carrier-->3.8 × 10⁻⁵<!--/v--> S₀, where one path scatters nothing. The rate −2 Im A never exceeds 2|A|. Eq. (T.46) therefore bounds the rate at the minimum of |A|. The rate itself can be lower elsewhere, as on the carrier.

![The two paths of each Λ system](images/fig12_paths.png)

*__Fig. T.12. The two paths of each Λ system.__ The detuning is Δ/2π = <!--v:Delta-->250<!--/v--> MHz and the probe ratio is Ω_p/Ω_c = <!--v:ratio-->0.015<!--/v-->. The control is lowered to Ω_c/2π = <!--v:path_Oc-->15.63<!--/v--> MHz, and the offset of the second system is δ_Z/2π = <!--v:path_dz-->24<!--/v--> kHz. These place both narrow peaks on the red sideband. All panels are against the offset ν of the probe from the dark resonance of the clock pair without the path through F′ = 1. (a, b) The modulus of the amplitude of each path and of their sum. The amplitude of a path is b_k[(ν − H)⁻¹b]_k of [`core/spectrum.py`](../core/spectrum.py). The unit is S₀/2 of the probe of the clock system. (c, d) Their phases. (e) The excitation rate of each system with both paths and with the same light without the path through F′ = 1 (dotted). The unit is S₀ of the probe of the clock system.*

**Discussion.** The path through F′ = 1 moves every feature of the Fano profile [1], in ways that Eqs. (T.42) to (T.46) quantify. It lifts the zero of |A| to a finite minimum of universal depth. It adds to the light shift and to the width of the narrow resonance. It lowers the height of the narrow resonance. All of these scale with Δ/(Δ + ω′_hfs), so they are a few percent at the optima of chapter 7. The settings must be found with the paths included, since the light shift through F′ = 1 alone moves the narrow peak by more than its width.

## T.28 Closed forms of the Fano profiles of chapters 6 and 7

![The two Λ systems at the optimum of chapter 7](../chapters/07_f1_interference/images/fig6_interference.png)

*__Fig. 7.6 of [chapter 7](../chapters/07_f1_interference/README.md#fano-profile-and-the-two-λ-systems). The two Λ systems at its optimum.__ (a to d) The moduli and the phases of the amplitudes of each path and of their sum. (e) The excitation rate of each system. (f) The rates weighted by the populations of the systems.*

Figures 6.5 and 7.5 show the clock system and Figs. 6.6 and 7.6 both systems, in the representation of Fig. T.5. Their zero of ν is the probe at the optimum, so that the two-photon detuning of the clock pair is ν + δ_eff.

1. The minimum of the modulus of the sum marks the dark resonance. In chapter 6 it lies at ν = −δ_eff = <!--v:min6-->+4.2<!--/v--> kHz, and its small depth comes from the rate at which the other tones empty |2,+1⟩. In chapter 7 it is the zero δ₀ of Eq. (T.44) lifted off the real axis, at Ω_c²/(2Δ + ω′_hfs) − δ_eff = <!--v:min7_a-->62<!--/v--> − <!--v:min7_b-->26<!--/v--> = <!--v:min7-->36<!--/v--> kHz.
2. The zeros of single paths are not dark states. Each marks the superposition dark on that path only.
3. The narrow peak lies a light shift above the minimum, <!--v:sep6-->297<!--/v--> and <!--v:sep7-->264<!--/v--> kHz in chapters 6 and 7. The second system has its peak closer to its minimum by the factor of Eq. (T.37). The field offsets its minimum by δ_Z, so that both peaks reach the red sideband (Sect. T.21).
4. With one path the narrow peak is S₀ high and γ₊ wide, as in Eq. (T.16). With two paths, in chapter 7, it is <!--v:height7-->0.895<!--/v--> S₀ high and <!--v:width7-->39.2<!--/v--> kHz wide.
5. The motion samples each spectrum at ν = +ω_z to cool and at −ω_z to heat, by Eq. (T.23). A peak off the red sideband by more than its half-width reduces the cooling rate, while the heating barely changes.
6. Panel (f) weights the two spectra by the populations. The clock system dominates the cooling and the second system the scattering on the carrier, being off its own dark resonance there.

The full model of chapters 6 and 7 adds the light shifts and the scattering by the other tones, which move each feature by a few kilohertz.

## References

1. U. Fano, Phys. Rev. **124**, 1866 (1961).

[Chapter 1](../chapters/01_three_level/README.md) solves the master equation without expanding the recoil in η and optimizes the settings for ⟨n⟩ after 10 ms.

The derivations behind the theory are in its [appendix](APPENDIX.md), and its numerical checks in its [validation](VALIDATION.md).
