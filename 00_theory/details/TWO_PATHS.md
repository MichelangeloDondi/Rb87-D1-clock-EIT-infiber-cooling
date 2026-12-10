# 0. EIT cooling theory: four paths in two Λ systems

<!-- begin nav -->
[0. EIT cooling theory](../README.md) · [All chapters](../../README.md#the-refinements-chapter-by-chapter) · [Index](../../INDEX.md) · [1. Three-level model →](../../01_three_level/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [0.25 Two excited hyperfine levels, four paths](#025-two-excited-hyperfine-levels-four-paths) · [0.26 No exact dark state](#026-no-exact-dark-state) · [0.27 The amplitude of two paths](#027-the-amplitude-of-two-paths) · [0.28 Reading the Fano figures of chapters 6 and 7](#028-reading-the-fano-figures-of-chapters-6-and-7) · [References](#references)
<!-- end contents -->

## 0.25 Two excited hyperfine levels, four paths

The probe and the control reach the excited sublevel of each Λ system in both excited hyperfine levels: the clock pair through |2′,0⟩ and |1′,0⟩, the second pair through |2′,+1⟩ and |1′,+1⟩, F′ = 1 lying ω′_hfs/2π = <!--v:hfs-->816.66<!--/v--> MHz below F′ = 2 (Fig. 0.11). The spectrum of the probe is the sum of four paths in two systems. The two paths of one system start and end in the same ground sublevels, so that their amplitudes add before the rate is taken, and they interfere. The two systems never interfere with each other (Sect. 0.20): their rates add, weighted by their populations. This is the 2 × 2 structure of the Fano figures of chapters 6 and 7.

The couplings of the paths through F′ = 1 are those through F′ = 2 times the ratios κ_c for the control and κ_p for the probe, which are ratios of dipole matrix elements of the diagonalization:

* the clock system: κ_c = <!--v:kc_clock-->−1<!--/v-->, κ_p = <!--v:kp_clock-->+1<!--/v-->,
* the second system: κ_c = <!--v:kc_second-->−√3<!--/v-->, κ_p = <!--v:kp_second-->+1/√3<!--/v-->.

The signs follow from the electron and the nucleus. In the basis |m_J′⟩|m_I⟩ of 5P₁/₂, |F′ = 2, 0⟩ and |F′ = 1, 0⟩ are the symmetric and the antisymmetric superposition of |+1/2, −1/2⟩ and |−1/2, +1/2⟩. A dipole transition changes m_J and leaves m_I unchanged, so that the σ⁺ probe takes |1,−1⟩ only to |+1/2, −1/2⟩ and the σ⁻ control takes |2,+1⟩ only to |−1/2, +1/2⟩. The probe therefore reaches the two excited hyperfine levels with the same sign, and the control with opposite signs: κ_cκ_p = −1, in both systems.

![The couplings of the two Λ systems](../images/fig11_paths_scheme.png)

*__Fig. 0.11. The four paths of the probe and the control.__ The ground and excited sublevels of the clock (a) and the second (b) Λ system, with the couplings of the probe (dashed, along −z) and of the control (solid, along +z), labeled with their dipole matrix elements in units of ⟨J = 1/2‖er‖J′ = 1/2⟩ from the diagonalization at zero field, and the ratios κ_c and κ_p of the couplings through F′ = 1 to those through F′ = 2. The diagram shows the couplings and their signs. The energies of the sublevels are those of Fig. 3.1 of [chapter 3](../../03_d1_manifold/details/MODEL.md).*

**Discussion.** Without the excited hyperfine splitting, the probe and the control would excite two orthogonal states, |+1/2, −1/2⟩ and |−1/2, +1/2⟩, and they would form no Λ system at all. The interference of EIT on the D1 line exists because the control is detuned from F′ = 2 by Δ, much less than ω′_hfs, so that one excited hyperfine level dominates.

## 0.26 No exact dark state

A ground superposition c₁|g₁⟩ + c₂|g₂⟩ is dark only if it is dark on every excited state it reaches. By Eq. (0.5) on each path, Ω_p c₁ + Ω_c c₂ = 0 and κ_pΩ_p c₁ + κ_cΩ_c c₂ = 0, which a nonzero superposition satisfies only if

```math
\kappa_c = \kappa_p, \qquad (0.41)
```

the same ratio of probe to control coupling on both paths. On the D1 line κ_c = −κ_p in the clock system and κ_c = −3κ_p in the second, so that the superposition dark on the path through F′ = 2 is bright on the path through F′ = 1, where its two amplitudes add: for the clock system its excitation through |1′,0⟩ is twice the sum of the incoherent rates of its two components ([chapter 7, Appendix B](../../07_f1_interference/details/APPENDIX.md#b-dark-state-on-f--1)). Neither system keeps an exact dark state.

The two paths also share the two-photon coupling between the ground states, the amplitude of the Raman transition |g₁⟩ → |g₂⟩, which is a sum over the excited states of Ω_pΩ_c/2D for each, with its signs. With κ_cκ_p = −1, the path through F′ = 1 lowers it by the fraction Δ/(Δ + ω′_hfs): <!--v:raman_cut0-->23<!--/v--> percent at the detuning of Table 0.1, and <!--v:raman_cut7-->5.3<!--/v--> percent at the optimum of chapter 7. For Δ ≫ ω′_hfs the two paths cancel and the Raman coupling vanishes.

**Discussion.** The path through F′ = 1 is not a small perturbation of the dark state that one can tune away: Eq. (0.41) fails for every setting. What the settings control is its size, through the ratio of the two detunings, Δ/(Δ + ω′_hfs), and this is a second reason, beside the cooling rate that Eq. (0.29) allows, for which the optima of the D1 line lie at Δ/2π of tens of megahertz.

## 0.27 The amplitude of two paths

With the two excited states eliminated, |δ| ≪ Δ, the amplitude of the probe of one system is ([Appendix E](APPENDIX.md#e-two-excited-states))

```math
A(\delta) = \chi_p + \frac{\chi_R^2}{\delta - \chi_c} = \chi_p\frac{\delta - \delta_0}{\delta - \chi_c}, \qquad \delta_0 = \chi_c - \frac{\chi_R^2}{\chi_p}, \qquad (0.42)
```

with

```math
\chi_p = \frac{\Omega_p^2}{4}\left(\Pi_2 + \kappa_p^2\Pi_1\right), \qquad \chi_c = \frac{\Omega_c^2}{4}\left(\Pi_2 + \kappa_c^2\Pi_1\right), \qquad \chi_R = \frac{\Omega_p\Omega_c}{4}\left(\Pi_2 + \kappa_c\kappa_p\Pi_1\right), \qquad \Pi_2 = \frac{1}{\Delta + i\Gamma/2}, \qquad \Pi_1 = \frac{1}{\Delta + \omega'_\mathrm{hfs} + i\Gamma/2}, \qquad (0.43)
```

where δ is the two-photon detuning of the system, Ω_c and Ω_p the Rabi frequencies on its path through F′ = 2, and Π₂ and Π₁ the propagators of the two excited states, eliminated. Each term has a meaning. χ_p is the complex light shift of |g₁⟩ by the probe, the background that the broad resonances give. χ_c is the complex light shift of |g₂⟩ by the control through both excited levels: its real part places the narrow resonance, and −2 Im χ_c = γ₊ is its width. χ_R is the two-photon coupling of the two paths with their signs. With one path, Π₁ = 0, Eq. (0.42) is the Fano profile of Sect. 0.6, and δ₀ = 0. With two,

```math
\delta_0 = \frac{\Omega_c^2}{4}\frac{(\kappa_c - \kappa_p)^2\Pi_2\Pi_1}{\Pi_2 + \kappa_p^2\Pi_1}, \qquad (0.44)
```

which vanishes only for κ_c = κ_p, Eq. (0.41). Equations (0.42) to (0.44) give each feature of the profile, here for Γ ≪ Δ and with κ_cκ_p = −1:

* **The minimum.** δ₀ is complex: A has its zero below the real axis, so that |A| has a minimum at Re δ₀, Ω_c²/(2Δ + ω′_hfs) for the clock system, but does not vanish there.
* **The narrow peak** lies at Re χ_c = (Ω_c²/4)[1/Δ + κ_c²/(Δ + ω′_hfs)]: the path through F′ = 1 adds its own light shift to that of Eq. (0.10). For the clock system it lies (Ω_c²/4Δ)ω′_hfs²/[(Δ + ω′_hfs)(2Δ + ω′_hfs)] above the minimum, less than the δ₊ of one path.
* **The width** is γ₊ = Γ(Ω_c²/4)[1/Δ² + κ_c²/(Δ + ω′_hfs)²]: the path through F′ = 1 adds its scattering.
* **The zeros of the two paths.** The amplitude of each path vanishes where the ground superposition is dark on that path: for the clock system at Ω_c²/2(Δ + ω′_hfs) for the path through F′ = 2 and at Ω_c²/2Δ for the path through F′ = 1, on the two sides of the narrow peak.

The height of the narrow peak, 4|χ_R|²/γ₊, is lower than the S₀ of one path, because the path through F′ = 1 lowers the two-photon coupling and widens the resonance:

```math
\frac{S_\mathrm{peak}}{S_0} = \frac{\omega_\mathrm{hfs}'^2}{(\Delta + \omega'_\mathrm{hfs})^2 + \kappa_c^2\Delta^2}. \qquad (0.45)
```

The depth of the minimum is set by the ratio of the natural width to the excited hyperfine splitting alone, whatever the detuning and the Rabi frequencies:

```math
\frac{2|A|_\mathrm{min}}{S_0} = \left(\frac{\Gamma}{2\omega'_\mathrm{hfs}}\right)^2(\kappa_c - \kappa_p)^2(1 + \kappa_p^2), \qquad (0.46)
```

that is 2(Γ/ω′_hfs)² = <!--v:depth_clock-->9.9 × 10⁻⁵<!--/v--> for the clock system and (16/9)(Γ/ω′_hfs)² = <!--v:depth_second-->8.8 × 10⁻⁵<!--/v--> for the second.

Figure 0.12 shows the two systems at the detuning and the probe ratio of Table 0.1. The control is lowered by the factor <!--v:path_scale-->0.900<!--/v--> to Ω_c/2π = <!--v:path_Oc-->15.63<!--/v--> MHz, so that the narrow peak of the clock system lies on the red sideband again: with the control of Table 0.1 the path through F′ = 1 adds <!--v:path_shift-->71<!--/v--> kHz to its light shift. The minimum of the clock system lies at <!--v:path_min-->185.5<!--/v--> kHz, against <!--v:path_min_cf-->185.6<!--/v--> kHz from Eq. (0.44), with the depth <!--v:path_depth-->9.9 × 10⁻⁵<!--/v-->, and its narrow peak is <!--v:path_height-->0.555<!--/v--> S₀ high, against <!--v:path_height_cf-->0.556<!--/v--> S₀ from Eq. (0.45). The paths vanish at <!--v:path_zero2-->114.5<!--/v--> and <!--v:path_zero1-->488.0<!--/v--> kHz. On the carrier the clock system scatters <!--v:path_carrier-->3.8 × 10⁻⁵<!--/v--> S₀, where one path scatters nothing.

![The two paths of each Λ system](../images/fig12_paths.png)

*__Fig. 0.12. The two paths of each Λ system.__ At Δ/2π = <!--v:Delta-->250<!--/v--> MHz and Ω_p/Ω_c = <!--v:ratio-->0.015<!--/v-->, with the control lowered to Ω_c/2π = <!--v:path_Oc-->15.63<!--/v--> MHz and the offset δ_Z/2π = <!--v:path_dz-->24<!--/v--> kHz of the second system, which place both narrow peaks on the red sideband, against the offset ν of the probe from the dark resonance of the clock pair without the path through F′ = 1. (a, b) The modulus of the amplitude of each path, b_k[(ν − H)⁻¹b]_k of [`core/spectrum.py`](../../core/spectrum.py), and of their sum, in units of S₀/2 of the probe of the clock system, and (c, d) their phases. (e) The excitation rate of each system with both paths, and with the same light without the path through F′ = 1 (dotted), in units of S₀ of the probe of the clock system.*

**Discussion.** The path through F′ = 1 moves every feature of the Fano profile [1], in ways that Eqs. (0.42) to (0.46) quantify: it lifts the zero to a finite minimum of universal depth, adds to the light shift and to the width of the narrow resonance, and lowers its height. All of these scale with Δ/(Δ + ω′_hfs), so that they are a few percent at the optima of chapter 7, and the settings must be found with the paths included, since the light shift through F′ = 1 alone moves the narrow peak by more than its width.

## 0.28 Reading the Fano figures of chapters 6 and 7

Figures 6.5 and 7.5 show the clock system, and Figs. 6.6 and 7.6 both systems, in the representation of Fig. 0.5: the modulus of each amplitude in units of S₀/2 and the phase of the response −A, against the offset ν of the probe from its frequency at the optimum. Their zero of ν is the probe at the optimum, so that the two-photon detuning of the clock pair is ν + δ_eff, with δ_eff the two-photon detuning between the light-shifted clock states at the optimum ([chapter 6, Fano profile](../../06_second_dark_state/details/FANO.md) and [chapter 7, Fano profile](../../07_f1_interference/details/FANO.md)). Read them in this order.

1. **The minimum of the sum is the dark state.** It lies where the moduli of the broad and the narrow amplitudes are equal and their phases differ by π. In chapter 6, with one path per system, it is the dark resonance of Sect. 0.6, at ν = −δ_eff = <!--v:min6-->+4.2<!--/v--> kHz for the clock system, and its small depth comes from the rate at which the other tones empty |2,+1⟩. In chapter 7 it is the zero δ₀ of Eq. (0.44) lifted off the real axis, at ν = Ω_c²/(2Δ + ω′_hfs) − δ_eff = <!--v:min7_a-->62<!--/v--> − <!--v:min7_b-->26<!--/v--> = <!--v:min7-->36<!--/v--> kHz, with the depth of Eq. (0.46). The minimum of the second system lies δ_Z higher.
2. **The zeros of single paths are not dark states.** In Fig. 7.6 the path through F′ = 2 alone (dashed) vanishes just below the minimum of the sum, and the path through F′ = 1 alone (dash-dotted) vanishes above the narrow peak, where the sum is large. Each marks the superposition dark on that path only.
3. **The narrow peak lies a light shift above the minimum.** The control sets the distance, the light shift of Eq. (0.10) with one path, <!--v:sep6-->297<!--/v--> kHz at the optimum of chapter 6, and the closed form of Sect. 0.27 with two, <!--v:sep7-->264<!--/v--> kHz at the optimum of chapter 7. The second system has its peak closer to its minimum, by the factor of Eq. (0.37), and the field offsets its minimum by δ_Z so that both peaks reach the red sideband (Sect. 0.21).
4. **The height and the width of the narrow peak.** With one path, the peak is S₀ high and γ₊ wide, Eq. (0.16), lowered and widened a little by the decay of |2,+1⟩ through the other tones. With two paths Eq. (0.45) gives <!--v:height7-->0.895<!--/v--> S₀ at the optimum of chapter 7, and the width of Sect. 0.27 gives <!--v:width7-->39.2<!--/v--> kHz. The second system, with its stronger probe leg, peaks about three times higher in units of S₀ of the clock probe.
5. **Why the peaks must sit on the red sideband.** The motion samples each spectrum at ν = +ω_z to cool and at −ω_z to heat, Eq. (0.23), and the carrier adds the recoil heating of Sect. 0.10 wherever the spectrum does not vanish there. A narrow peak on the red sideband makes A₋ as large as the probe allows, and leaves the blue sideband in the wing of the Fano profile. A peak off the red sideband by more than its half-width loses the cooling rate as a Lorentzian, Eq. (0.16), while the heating barely changes.
6. **The weighted rates.** Panels (e, f) of Figs. 6.6 and 7.6 weight the two spectra by the populations of the two systems: the clock system dominates the cooling, and the second system, off its own dark resonance on the carrier, dominates the scattering there.

**Discussion.** Each feature of the figures of chapters 6 and 7 has a closed form in this chapter: the minimum, its depth, the position, height and width of the narrow peak, and the zeros of the single paths. The full model of the chapters adds the light shifts and the scattering by the other tones, which move each feature by a few kilohertz, and computes the cooling that results.

## References

1. U. Fano, Phys. Rev. **124**, 1866 (1961).
