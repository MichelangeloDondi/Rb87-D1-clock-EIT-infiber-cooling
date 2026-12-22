# Theory: Cooling rates, limit and dynamics

<!-- begin nav -->
[← The motion and its sidebands](motion.md) · [Theory](README.md) · [All chapters](../README.md#chapters) · [Index](../docs/INDEX.md) · [The D1 line of ⁸⁷Rb →](d1_line.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [T.10 Cooling and heating rates](#t10-cooling-and-heating-rates) · [T.11 Cooling condition and cooling limit](#t11-cooling-condition-and-cooling-limit) · [T.12 Analytical rates for the 1064 nm lattice](#t12-analytical-rates-for-the-1064-nm-lattice) · [T.13 Cooling dynamics](#t13-cooling-dynamics) · [T.14 Approximations of the closed forms](#t14-approximations-of-the-closed-forms) · [References](#references)
<!-- end contents -->

## T.10 Cooling and heating rates

After the transition |D, n⟩ → |e, n − 1⟩ the atom evolves within the dressed states until it decays. Its energy is the initial energy plus one motional quantum, E = Δ + ω_z. After |D, n⟩ → |e, n + 1⟩ it evolves at E = Δ − ω_z. To second order in the coupling H₁ of Eq. (T.21) the rates of the two processes are nA₋ and (n + 1)A₊, with [1, 2]

```math
A_\mp = \Gamma V^2\left|G_\Omega(\Delta \pm \omega_z)\right|^2 = \frac{(2\eta)^2\Omega_p^2\Omega_c^2}{4\Omega^2} \frac{\Gamma}{\left(\Delta \pm \omega_z \mp \Omega^2/4\omega_z\right)^2 + \Gamma^2/4}, \qquad (T.22)
```

where the probe contributes to the dressing through Ω² = Ω_c² + Ω_p² ([Appendix C](APPENDIX.md#c-the-cooling-and-heating-rates)). For a weak probe Ω = Ω_c up to corrections of order (Ω_p/Ω_c)², and comparison with Eq. (T.13) gives

```math
A_\mp = (2\eta)^2 S(\pm\omega_z): \qquad (T.23)
```

the cooling and heating rates are the excitation spectrum of the atom at rest. It is scaled by the square of the effective Lamb–Dicke parameter and sampled at the red and blue motional sidebands (Fig. T.5c). The dark state couples to the light only through the motion, so the carrier does not contribute. An atom in |D, n⟩ scatters no photon without changing n. In a two-level atom a photon absorbed on the carrier and emitted spontaneously changes n through the recoil ηu of the emitted photon. This adds to the heating a rate proportional to η²S(0) [2]. The exact zero of the Fano profile at δ = 0 removes this term, the recoil heating that limits Doppler cooling.

In the basis of the motional levels, the populations P_n obey the rate equation

```math
\dot P_n = A_-\left[(n + 1)P_{n+1} - nP_n\right] + A_+\left[nP_{n-1} - (n + 1)P_n\right], \qquad (T.24)
```

whose mean relaxes exponentially from any initial distribution,

```math
\langle n\rangle(t) = \langle n\rangle_\mathrm{ss} + \left(\langle n\rangle_0 - \langle n\rangle_\mathrm{ss}\right)e^{-Wt}, \qquad W = A_- - A_+, \qquad \langle n\rangle_\mathrm{ss} = \frac{A_+}{A_- - A_+}. \qquad (T.25)
```

**Discussion.** Equation (T.23) reduces EIT cooling to the shape of one spectrum: the cooling is fast where S(+ω_z) is large, and deep where S(−ω_z) is small. The Fano profile is the shape that makes both true at once, with its narrow peak at +ω_z and the wing of its zero at −ω_z.

## T.11 Cooling condition and cooling limit

The cooling rate A₋ is largest when the narrow dressed state lies on the red sideband (δ₊ = ω_z). By Eq. (T.10) this condition is

```math
\Omega^2 = 4\omega_z(\Delta + \omega_z). \qquad (T.26)
```

At this condition the denominator of A₋ reduces to Γ²/4 and that of A₊ to (2Δ)² + Γ²/4. The stationary occupation is therefore

```math
\langle n\rangle_\mathrm{ss} = \left(\frac{\Gamma}{4\Delta}\right)^2 \qquad (T.27)
```

exactly. In the form of Eq. (T.16) the limit reads S(−ω_z)/S(+ω_z) = γ₊²/16ω_z². The blue sideband lies 2ω_z below the narrow peak, in its Lorentzian wing. The interference factor (δ/δ₊)² equals 1 at both sidebands. The two powers are conveniently expressed through the probe ratio Ω_p/Ω_c and the light-shift ratio Ω²/[4ω_z(Δ + ω_z)]. This ratio equals 1 at the condition of Eq. (T.26), where the light shift δ₊ of the narrow state equals ω_z. Away from this value the cooling rate falls on the scale of the narrow width and the stationary occupation rises steeply (Fig. T.7a, b). At the cooling condition the cooling rate and the width of the narrow state are

```math
A_- = \frac{4V^2}{\Gamma} \simeq \frac{(2\eta)^2\Omega_p^2}{\Gamma}, \qquad \gamma_+ = \frac{\Gamma\omega_z}{\Delta + 2\omega_z}. \qquad (T.28)
```

The rates of Eq. (T.22) describe a weak excitation of the narrow resonance. An atom in |D, n⟩ is excited on the red sideband at the rate nA₋ into the narrow state. This state consists mostly of |B⟩ ≃ |g₂⟩. A decay into |g₂⟩ leaves the atom there. It returns to |D⟩ ≃ |g₁⟩ only through a decay into |g₁⟩, at the rate b₁γ₊. The excitation is weak when this return is faster than the excitation for every occupied level,

```math
n A_- \ll b_1\gamma_+. \qquad (T.29)
```

A stronger probe saturates the narrow resonance, and the cooling rate of the occupied levels no longer increases with Ω_p.

![Cooling and heating rates](images/fig7_rates.png)

*__Fig. T.7. Cooling and heating rates.__ (a) The two rates, Eq. (T.22). (b) The stationary occupation. Both are against Ω²/[4ω_z(Δ + ω_z)], which is 1 at the cooling condition (Eq. (T.26)). The detuning is Δ/2π = <!--v:Delta-->250<!--/v--> MHz and the probe ratio is Ω_p/Ω_c = <!--v:ratio-->0.015<!--/v-->. The dotted line is the limit (Γ/4Δ)². (c) The stationary occupation (Γ/4Δ)² of Eq. (T.27) and the ratio γ₊/ω_z of the narrow width to the trap frequency of Eq. (T.28), against the detuning at the cooling condition. The ratio bounds the cooling rate through Eq. (T.29).*

**Discussion.** Equations (T.27) to (T.29) express the central trade-off of EIT cooling. A larger detuning lowers the stationary occupation as Δ⁻², because the blue sideband moves deeper into the wing of the Fano profile. It also narrows the resonance as Δ⁻¹, which limits the cooling rate that Eq. (T.29) allows (Fig. T.7c). For a finite cooling time the optimal detuning is therefore finite.

## T.12 Analytical rates for the 1064 nm lattice

[Table T.1](README.md) evaluates the closed forms for the lattice of this study ([Table 1.2 of chapter 1](../chapters/01_three_level/README.md#parameters)) at a detuning close to the optimum found in chapter 1. The table gives the values at these settings.

| quantity | value |
|---|---|
| γ₊/ω_z, the narrow resonance being resolved | <!--v:resolved-->0.023<!--/v--> |
| S(+ω_z)/S₀ on the red sideband | <!--v:red-->1.000<!--/v--> |
| S(−ω_z)/S₀ on the blue sideband | <!--v:blue-->3.31 × 10⁻⁵<!--/v--> |
| cooling rate A₋ | <!--v:A_minus-->3.58 × 10³<!--/v--> s⁻¹ |

The probe excites the narrow resonance on the red sideband at the rate (2η)²Ω_p²/Γ. This is nearly as efficient as a resonant probe without the control. On the blue sideband the excitation is suppressed. With this cooling rate Eq. (T.25) brings a thermal state at <!--v:T_axial-->30<!--/v--> µK to twice the stationary occupation <!--v:n_ss-->3.3 × 10⁻⁵<!--/v--> in <!--v:t_cool-->3.0<!--/v--> ms.

**Discussion.** The rates are those of a weak probe, Ω_p/Ω_c = <!--v:ratio-->0.015<!--/v-->. The probe sets the cooling rate through S₀. The control sets the position and the width of the narrow resonance through Δ and Ω_c.

## T.13 Cooling dynamics

The rate equation (T.24) maps a thermal distribution onto a thermal distribution. The distribution P_n remains geometric with the mean of Eq. (T.25), P_n ∝ [⟨n⟩/(1 + ⟨n⟩)]ⁿ (Fig. T.8b). The time needed to approach the stationary occupation therefore grows only logarithmically with the initial occupation. Between two initial temperatures it grows by ln(⟨n⟩₀′/⟨n⟩₀)/W. At the settings of Table T.1 atoms at the hotter initial temperature (⟨n⟩₀ = <!--v:nbar_hotter-->3.670<!--/v-->) reach the stationary occupation <!--v:delay-->0.23<!--/v--> ms later than at the default (⟨n⟩₀ = <!--v:nbar_default-->1.615<!--/v-->). Those at the colder one (⟨n⟩₀ = <!--v:nbar_colder-->0.617<!--/v-->) reach it <!--v:advance-->0.27<!--/v--> ms earlier (Fig. T.8a).

![Cooling dynamics from the three initial temperatures](images/fig8_dynamics.png)

*__Fig. T.8. Cooling dynamics from the three initial temperatures.__ The rate equation (T.24) at the settings of Table T.1. (a) ⟨n⟩ against time from the three initial temperatures of the study, radial/axial. (b) The populations P_n of the axial levels from the default initial temperature at 0 and 10 ms and at 0.3, 1 and 3 ms. The distribution remains thermal while it cools.*

**Discussion.** This holds to second order in η and for a weak excitation. The master equation of chapter 1 adds the higher orders and the saturation of the narrow resonance, Eq. (T.29). The higher orders make the cooling rate of a level depend on n. The distribution then no longer remains thermal. A hotter initial temperature costs more than this logarithmic delay. At the settings of Table T.1 the master equation gives ⟨n⟩ = <!--v:dir_counter-->1.2 × 10⁻⁴<!--/v--> after 10 ms (Fig. T.6b). This is above the stationary <!--v:n_ss-->3.3 × 10⁻⁵<!--/v--> that the rate equation reaches within <!--v:t_cool-->3.0<!--/v--> ms.

## T.14 Approximations of the closed forms

The closed forms rest on seven approximations, and a later chapter removes or tests each of them. The table lists them.

| approximation | condition or value | where it is removed or tested |
|---|---|---|
| **The Lamb–Dicke regime**, second order in η | (2η)²(2⟨n⟩ + 1) ≪ 1, which is <!--v:ld-->0.20<!--/v--> for the thermal initial state of the harmonic oscillator | Chapter 1 uses the exact recoil operator. |
| **A weak excitation of the narrow resonance**, Eq. (T.29) | ⟨n⟩A₋/b₁γ₊ = <!--v:saturation-->0.53<!--/v--> for the initial state, with b₁ = <!--v:b1-->0.25<!--/v--> | Chapter 1 solves the master equation. |
| **A harmonic axial motion**, with equally spaced levels | the level spacing of the lattice site decreases by E_r/h = <!--v:recoil-->2.03<!--/v--> kHz per quantum, against γ₊/2π = <!--v:width-->6.91<!--/v--> kHz | Chapter 2 uses the bound states of the site. |
| **A closed Λ system**, in which \|e⟩ decays only into \|g₁⟩ and \|g₂⟩ | two thirds of the decays of \|2′,0⟩ leave the clock pair ([Sect. T.18](d1_line.md#t18-leaks-out-of-the-clock-pair-and-repumpers)) | Chapter 3 includes the sixteen sublevels of the D1 line, and chapters 6 and 7 their further dark states. |
| **Two independent fields**, Ω_c and Ω_p set separately | | Chapter 4 derives the tones from one laser and its modulators. |
| **Levels without shifts**, no Zeeman and no Stark shifts | | Chapter 5 adds the magnetic field and the lattice light. |
| **A single motional degree of freedom at a fixed position**, atoms on the axis | | Chapters 8 to 10 include the radial distribution of the atoms. |









[Chapter 1](../chapters/01_three_level/README.md) solves the master equation of Eq. (T.18) with the exact recoil operator and a motional space truncated at convergence. It determines where the closed forms hold. It optimizes the settings for the occupation after a finite cooling time of 10 ms. The next pages carry the theory to the real atom.

## References

1. G. Morigi, J. Eschner, and C. H. Keitel, Phys. Rev. Lett. **85**, 4458 (2000).
2. J. Eschner, G. Morigi, F. Schmidt-Kaler, and R. Blatt, J. Opt. Soc. Am. B **20**, 1003 (2003).
