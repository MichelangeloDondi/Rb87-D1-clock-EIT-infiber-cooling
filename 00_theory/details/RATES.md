# 0. EIT cooling theory: cooling rates, limit and dynamics

<!-- begin nav -->
[0. EIT cooling theory](../README.md) · [All chapters](../../README.md#the-refinements-chapter-by-chapter) · [Index](../../INDEX.md) · [1. Three-level model →](../../01_three_level/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [0.10 Cooling and heating rates](#010-cooling-and-heating-rates) · [0.11 Cooling condition and cooling limit](#011-cooling-condition-and-cooling-limit) · [0.12 The closed forms at the lattice of this study](#012-the-closed-forms-at-the-lattice-of-this-study) · [0.13 Cooling dynamics](#013-cooling-dynamics) · [0.14 Validity and outlook](#014-validity-and-outlook) · [References](#references)
<!-- end contents -->

## 0.10 Cooling and heating rates

After the transition |D, n⟩ → |e, n − 1⟩, the atom evolves within the dressed states at the initial energy plus one motional quantum, E = Δ + ω_z, until it decays. After |D, n⟩ → |e, n + 1⟩, it does so at E = Δ − ω_z. To second order in the coupling H₁ of Eq. (0.21), the rates of the two processes are nA₋ and (n + 1)A₊, with [1, 2]

```math
A_\mp = \Gamma V^2\left|G_\Omega(\Delta \pm \omega_z)\right|^2 = \frac{(2\eta)^2\Omega_p^2\Omega_c^2}{4\Omega^2} \frac{\Gamma}{\left(\Delta \pm \omega_z \mp \Omega^2/4\omega_z\right)^2 + \Gamma^2/4}, \qquad (0.22)
```

where the probe contributes to the dressing through Ω² = Ω_c² + Ω_p² ([Appendix C](APPENDIX.md#c-the-cooling-and-heating-rates)). For a weak probe, Ω = Ω_c up to corrections of order (Ω_p/Ω_c)², and comparison with Eq. (0.13) gives

```math
A_\mp = (2\eta)^2 S(\pm\omega_z): \qquad (0.23)
```

the cooling and heating rates are the excitation spectrum of the atom at rest, scaled by the square of the effective Lamb–Dicke parameter and sampled at the red and blue motional sidebands (Fig. 0.5c). Because the dark state couples to the light only through the motion, the carrier does not contribute: an atom in |D, n⟩ scatters no photon without changing n. In a two-level atom, a photon absorbed on the carrier and emitted spontaneously changes n through the recoil ηu of the emitted photon, which adds to the heating a rate proportional to η²S(0) [2]. The exact zero of the Fano profile at δ = 0 removes this term, the recoil heating that limits Doppler cooling.

In the basis of the motional levels, the populations P_n obey the rate equation

```math
\dot P_n = A_-\left[(n + 1)P_{n+1} - nP_n\right] + A_+\left[nP_{n-1} - (n + 1)P_n\right], \qquad (0.24)
```

whose mean relaxes exponentially from any initial distribution,

```math
\langle n\rangle(t) = \langle n\rangle_\mathrm{ss} + \left(\langle n\rangle_0 - \langle n\rangle_\mathrm{ss}\right)e^{-Wt}, \qquad W = A_- - A_+, \qquad \langle n\rangle_\mathrm{ss} = \frac{A_+}{A_- - A_+}. \qquad (0.25)
```

**Discussion.** Equation (0.23) reduces EIT cooling to the shape of one spectrum: the cooling is fast where S(+ω_z) is large, and deep where S(−ω_z) is small. The Fano profile is the shape that makes both true at once, with its narrow peak at +ω_z and the wing of its zero at −ω_z.

## 0.11 Cooling condition and cooling limit

The cooling rate A₋ is largest when the narrow dressed state lies on the red sideband, δ₊ = ω_z, that is, by Eq. (0.10),

```math
\Omega^2 = 4\omega_z(\Delta + \omega_z). \qquad (0.26)
```

At this condition the denominator of A₋ reduces to Γ²/4, and that of A₊ to (2Δ)² + Γ²/4, so that the stationary occupation is

```math
\langle n\rangle_\mathrm{ss} = \left(\frac{\Gamma}{4\Delta}\right)^2 \qquad (0.27)
```

exactly. In the form of Eq. (0.16) the limit reads S(−ω_z)/S(+ω_z) = γ₊²/16ω_z²: the blue sideband lies 2ω_z below the narrow peak, in its Lorentzian wing, and the interference factor (δ/δ₊)² equals 1 at both sidebands. The two powers are conveniently expressed through the probe ratio Ω_p/Ω_c and the light-shift ratio Ω²/[4ω_z(Δ + ω_z)], which equals 1 at Eq. (0.26), where the light shift δ₊ of the narrow state equals ω_z. Away from this value the cooling rate falls on the scale of the narrow width and the stationary occupation rises steeply (Fig. 0.7a, b). At the cooling condition the cooling rate and the width of the narrow state are

```math
A_- = \frac{4V^2}{\Gamma} \simeq \frac{(2\eta)^2\Omega_p^2}{\Gamma}, \qquad \gamma_+ = \frac{\Gamma\omega_z}{\Delta + 2\omega_z}. \qquad (0.28)
```

The rates of Eq. (0.22) describe a weak excitation of the narrow resonance. An atom in |D, n⟩ is excited on the red sideband at the rate nA₋ into the narrow state, which consists mostly of |B⟩ ≃ |g₂⟩. A decay into |g₂⟩ leaves it there, and it returns to |D⟩ ≃ |g₁⟩ only through a decay into |g₁⟩, at the rate b₁γ₊. The excitation is weak when this return is faster than the excitation for every occupied level,

```math
n A_- \ll b_1\gamma_+. \qquad (0.29)
```

A stronger probe saturates the narrow resonance, and the cooling rate of the occupied levels no longer increases with Ω_p.

![Cooling and heating rates](../images/fig7_rates.png)

*__Fig. 0.7. Cooling and heating rates.__ (a) The two rates, Eq. (0.22), and (b) the stationary occupation against Ω²/[4ω_z(Δ + ω_z)], which is 1 at the cooling condition, Eq. (0.26), at Δ/2π = <!--v:Delta-->250<!--/v--> MHz and Ω_p/Ω_c = <!--v:ratio-->0.015<!--/v-->. The dotted line is the limit (Γ/4Δ)². (c) At the cooling condition, against the detuning: the stationary occupation (Γ/4Δ)², Eq. (0.27), and the ratio γ₊/ω_z of the narrow width to the trap frequency, Eq. (0.28), which bounds the cooling rate through Eq. (0.29).*

**Discussion.** Equations (0.27) to (0.29) express the central trade-off of EIT cooling. A larger detuning lowers the stationary occupation as Δ⁻², because the blue sideband moves deeper into the wing of the Fano profile, but narrows the resonance as Δ⁻¹, which limits the cooling rate that Eq. (0.29) allows (Fig. 0.7c). For a finite cooling time the optimal detuning is therefore finite.

## 0.12 The closed forms at the lattice of this study

[Table 0.1](../README.md) evaluates the closed forms for the lattice of this study ([chapter 1, Table 1.2](../../01_three_level/details/MODEL.md#parameters)) at a detuning close to the optimum found in chapter 1. At these settings the narrow resonance is resolved, γ₊/ω_z = <!--v:resolved-->0.023<!--/v-->, and the probe excites it on the red sideband at the rate (2η)²Ω_p²/Γ, nearly as efficiently as a resonant probe without the control, S(+ω_z)/S₀ = <!--v:red-->1.000<!--/v-->. On the blue sideband the excitation is suppressed to S(−ω_z)/S₀ = <!--v:blue-->3.31 × 10⁻⁵<!--/v-->. With the cooling rate A₋ = <!--v:A_minus-->3.58 × 10³<!--/v--> s⁻¹, Eq. (0.25) brings a thermal state at <!--v:T_axial-->30<!--/v--> µK to twice the stationary occupation <!--v:n_ss-->3.3 × 10⁻⁵<!--/v--> in <!--v:t_cool-->3.0<!--/v--> ms.

**Discussion.** The rates are those of a weak probe, Ω_p/Ω_c = <!--v:ratio-->0.015<!--/v-->: the probe sets the cooling rate, through S₀, and the control sets the position and the width of the narrow resonance, through Δ and Ω_c.

## 0.13 Cooling dynamics

The rate equation (0.24) maps a thermal distribution onto a thermal distribution: P_n remains geometric, P_n ∝ [⟨n⟩/(1 + ⟨n⟩)]ⁿ, with the mean of Eq. (0.25) (Fig. 0.8b). The time needed to approach the stationary occupation therefore grows only logarithmically with the initial occupation, by ln(⟨n⟩₀′/⟨n⟩₀)/W between two initial temperatures. At the settings of Table 0.1, the atoms at the hotter initial temperature of the study (⟨n⟩₀ = <!--v:nbar_hotter-->3.670<!--/v-->) reach the stationary occupation <!--v:delay-->0.23<!--/v--> ms later than those at the default one (⟨n⟩₀ = <!--v:nbar_default-->1.615<!--/v-->), and those at the colder one (⟨n⟩₀ = <!--v:nbar_colder-->0.617<!--/v-->) <!--v:advance-->0.27<!--/v--> ms earlier (Fig. 0.8a).

![Cooling dynamics from the three initial temperatures](../images/fig8_dynamics.png)

*__Fig. 0.8. Cooling dynamics from the three initial temperatures.__ The rate equation (0.24) at the settings of Table 0.1. (a) ⟨n⟩ against time from the three initial temperatures of the study, radial/axial. (b) The populations P_n of the axial levels from the default initial temperature at 0, 0.3, 1, 3 and 10 ms. The distribution remains thermal while it cools.*

**Discussion.** This holds to second order in η and for a weak excitation. The master equation of chapter 1 adds the higher orders, which make the cooling rate of a level depend on n, and the saturation of the narrow resonance, Eq. (0.29). The distribution then no longer remains thermal, and a hotter initial temperature costs more than this logarithmic delay: at the settings of Table 0.1, the master equation gives ⟨n⟩ = <!--v:dir_counter-->1.2 × 10⁻⁴<!--/v--> after 10 ms (Fig. 0.6b), above the stationary <!--v:n_ss-->3.3 × 10⁻⁵<!--/v--> that the rate equation reaches within <!--v:t_cool-->3.0<!--/v--> ms.

## 0.14 Validity and outlook

The closed forms rest on seven approximations, and a later chapter removes or tests each of them:

* **The Lamb–Dicke regime**, second order in η: (2η)²(2⟨n⟩ + 1) ≪ 1, which is <!--v:ld-->0.20<!--/v--> for the thermal initial state of the harmonic oscillator. Chapter 1 uses the exact recoil operator.
* **A weak excitation of the narrow resonance**, Eq. (0.29): ⟨n⟩A₋/b₁γ₊ = <!--v:saturation-->0.53<!--/v--> for the initial state, with b₁ = <!--v:b1-->0.25<!--/v-->. Chapter 1 solves the master equation.
* **A harmonic axial motion**, with equally spaced levels: the level spacing of the lattice site decreases by E_r/h = <!--v:recoil-->2.03<!--/v--> kHz per quantum, against γ₊/2π = <!--v:width-->6.91<!--/v--> kHz. Chapter 2 uses the bound states of the site.
* **A closed Λ system**, in which |e⟩ decays only into |g₁⟩ and |g₂⟩: two thirds of the decays of |2′,0⟩ leave the clock pair ([Sect. 0.18](SUBLEVELS.md#018-leaks-out-of-the-clock-pair-and-repumpers)). Chapter 3 includes the sixteen sublevels of the D1 line, and chapters 6 and 7 their further dark states.
* **Two independent fields**, Ω_c and Ω_p set separately. Chapter 4 derives the tones from one laser and its modulators.
* **Levels without shifts**, no Zeeman and no Stark shifts. Chapter 5 adds the magnetic field and the lattice light.
* **A single motional degree of freedom at a fixed position**, atoms on the axis. Chapters 8 to 10 include the radial distribution of the atoms.

[Chapter 1](../../01_three_level/README.md) solves the master equation, Eq. (0.18), with the exact recoil operator and a truncated but converged motional space. It determines where the closed forms hold and optimizes the settings for the occupation after a finite cooling time, not for the stationary limit. The next pages carry the theory to the real atom.

## References

1. G. Morigi, J. Eschner, and C. H. Keitel, Phys. Rev. Lett. **85**, 4458 (2000).
2. J. Eschner, G. Morigi, F. Schmidt-Kaler, and R. Blatt, J. Opt. Soc. Am. B **20**, 1003 (2003).
