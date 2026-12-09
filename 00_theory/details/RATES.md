# 0. EIT cooling theory: cooling rates, limit and dynamics

<!-- begin nav -->
[0. EIT cooling theory](../README.md) · [All chapters](../../README.md#the-refinements-chapter-by-chapter) · [Index](../../INDEX.md) · [1. Three-level model →](../../01_three_level/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [0.6 Cooling and heating rates](#06-cooling-and-heating-rates) · [0.7 Cooling condition and cooling limit](#07-cooling-condition-and-cooling-limit) · [0.8 Lattice parameters](#08-lattice-parameters) · [0.9 Cooling dynamics](#09-cooling-dynamics) · [0.10 Validity and outlook](#010-validity-and-outlook) · [References](#references)
<!-- end contents -->

## 0.6 Cooling and heating rates

After the transition |D, n⟩ → |e, n − 1⟩, the atom evolves within the dressed states at the initial energy plus one motional quantum, E = Δ + ω_z, until it decays. After |D, n⟩ → |e, n + 1⟩, it does so at E = Δ − ω_z. To second order in H₁, Eq. (0.12), the rates of the two processes are n A₋ and (n + 1) A₊, with [1, 2]

```math
A_\mp = \Gamma V^2\left|G_\Omega(\Delta \pm \omega_z)\right|^2 = \frac{(2\eta)^2\Omega_p^2\Omega_c^2}{4\Omega^2} \frac{\Gamma}{\left(\Delta \pm \omega_z \mp \Omega^2/4\omega_z\right)^2 + \Gamma^2/4}, \qquad (0.15)
```

where the probe contributes to the dressing through Ω² = Ω_c² + Ω_p². For a weak probe, Ω = Ω_c up to corrections of order r², and comparison with Eq. (0.10) gives

```math
A_\mp = (2\eta)^2 S(\pm\omega_z): \qquad (0.16)
```

the cooling and heating rates are the atomic excitation spectrum, scaled by the square of the effective Lamb–Dicke parameter and sampled at the red and blue motional sidebands. Because the dark state couples to the light only through the motion, the carrier does not contribute: an atom in |D, n⟩ scatters no photon without changing n, and the recoil heating from spontaneous emission, which limits Doppler cooling, does not enter at this order.

In the basis of the motional levels, the populations P_n obey the rate equation

```math
\dot P_n = A_-\left[(n + 1)P_{n+1} - nP_n\right] + A_+\left[nP_{n-1} - (n + 1)P_n\right], \qquad (0.17)
```

whose mean relaxes exponentially from any initial distribution,

```math
\langle n\rangle(t) = \langle n\rangle_\mathrm{ss} + \left(\langle n\rangle_0 - \langle n\rangle_\mathrm{ss}\right)e^{-Wt}, \qquad W = A_- - A_+, \qquad \langle n\rangle_\mathrm{ss} = \frac{A_+}{A_- - A_+}. \qquad (0.18)
```

## 0.7 Cooling condition and cooling limit

The cooling rate A₋ is largest when the narrow dressed state lies on the red sideband, δ₊ = ω_z, that is, by Eq. (0.7),

```math
\Omega^2 = 4\omega_z(\Delta + \omega_z). \qquad (0.19)
```

At this condition the denominator of A₋ reduces to Γ²/4, and that of A₊ to (2Δ)² + Γ²/4, so that the stationary occupation is

```math
\langle n\rangle_\mathrm{ss} = \left(\frac{\Gamma}{4\Delta}\right)^2 \qquad (0.20)
```

exactly. The two powers are conveniently expressed through the probe ratio Ω_p/Ω_c and the ratio Ω²/[4ω_z(Δ + ω_z)], which equals 1 at Eq. (0.19), where the light shift δ₊ of the narrow state equals ω_z. Away from this value the cooling rate falls on the scale of the narrow width and the stationary occupation rises steeply (Fig. 0.3a, b). At the cooling condition the cooling rate and the width of the narrow state are

```math
A_- = \frac{4V^2}{\Gamma} \simeq \frac{(2\eta)^2\Omega_p^2}{\Gamma}, \qquad \gamma_+ = \frac{\Gamma\omega_z}{\Delta + 2\omega_z}. \qquad (0.21)
```

The rates of Eq. (0.15) describe a weak excitation of the narrow resonance. An atom in |D, n⟩ is excited on the red sideband at the rate nA₋ into the narrow state, which consists mostly of |B⟩ ≃ |g₂⟩. A decay into |g₂⟩ leaves it there, and it returns to |D⟩ ≃ |g₁⟩ only through a decay into |g₁⟩, at the rate b₁γ₊. The excitation is weak when this return is faster than the excitation for every occupied level,

```math
n A_- \ll b_1\gamma_+. \qquad (0.22)
```

A stronger probe saturates the narrow resonance, and the cooling rate of the occupied levels no longer increases with Ω_p. Eqs. (0.20) to (0.22) express the central trade-off of EIT cooling: a larger detuning lowers the stationary occupation as Δ⁻² but narrows the resonance as Δ⁻¹, which limits the attainable cooling rate (Fig. 0.3c). For a finite cooling time, the optimal detuning is therefore finite.

![Cooling and heating rates](../images/fig3_rates.png)

*__Fig. 0.3. Cooling and heating rates.__ (a) The two rates, Eq. (0.15), and (b) the stationary occupation against Ω²/[4ω_z(Δ + ω_z)], which is 1 at the cooling condition, Eq. (0.19), at Δ/2π = <!--v:Delta-->250<!--/v--> MHz and Ω_p/Ω_c = <!--v:ratio-->0.015<!--/v-->. The dotted line is the limit (Γ/4Δ)². (c) At the cooling condition, against the detuning: the stationary occupation (Γ/4Δ)², Eq. (0.20), and the ratio γ₊/ω_z of the narrow width to the trap frequency, Eq. (0.21), which bounds the cooling rate through Eq. (0.22).*

## 0.8 Lattice parameters

[Table 0.1](../README.md) evaluates the closed forms for the lattice of this study ([chapter 1, Table 1.2](../../01_three_level/details/MODEL.md#parameters)) at a detuning close to the optimum found in chapter 1.

At these settings the narrow resonance is resolved, γ₊/ω_z = <!--v:resolved-->0.023<!--/v-->, and the probe excites it on the red sideband at the rate (2η)²Ω_p²/Γ, nearly as efficiently as a resonant probe without the control, S(+ω_z)/S₀ = <!--v:red-->1.000<!--/v-->. On the blue sideband the excitation is suppressed to S(−ω_z)/S₀ = <!--v:blue-->3.31 × 10⁻⁵<!--/v-->. With the cooling rate A₋ = <!--v:A_minus-->3.58 × 10³<!--/v--> s⁻¹, Eq. (0.18) brings a thermal state at 30 µK to twice the stationary occupation <!--v:n_ss-->3.3 × 10⁻⁵<!--/v--> in <!--v:t_cool-->3.0<!--/v--> ms.

## 0.9 Cooling dynamics

The rate equation (0.17) maps a thermal distribution onto a thermal distribution: P_n remains geometric, P_n ∝ [⟨n⟩/(1 + ⟨n⟩)]ⁿ, with the mean of Eq. (0.18) (Fig. 0.4b). The time needed to approach the stationary occupation therefore grows only logarithmically with the initial occupation, by ln(⟨n⟩₀′/⟨n⟩₀)/W between two initial temperatures. At the settings of Table 0.1, the atoms at the hotter initial temperature of the study (⟨n⟩₀ = <!--v:nbar_hotter-->3.670<!--/v-->) reach the stationary occupation <!--v:delay-->0.23<!--/v--> ms later than those at the default one (⟨n⟩₀ = <!--v:nbar_default-->1.615<!--/v-->), and those at the colder one (⟨n⟩₀ = <!--v:nbar_colder-->0.617<!--/v-->) <!--v:advance-->0.27<!--/v--> ms earlier (Fig. 0.4a). This holds to second order in η. The master equation of chapter 1 adds the higher orders, which make the cooling rate of a level depend on n. The distribution then no longer remains thermal, and a hotter initial temperature costs more than this logarithmic delay.

![Cooling dynamics from the three initial temperatures](../images/fig4_dynamics.png)

*__Fig. 0.4. Cooling dynamics from the three initial temperatures.__ The rate equation (0.17) at the settings of Table 0.1. (a) ⟨n⟩ against time from the three initial temperatures of the study, radial/axial. (b) The populations P_n of the axial levels from the default initial temperature at 0, 0.3, 1, 3 and 10 ms. The distribution remains thermal while it cools.*

## 0.10 Validity and outlook

The closed forms rest on seven approximations, each of which a later chapter removes or tests:

| approximation | condition | value in Table 0.1 | removed or tested in |
|---|---|---|---|
| Lamb–Dicke regime, second order in η | (2η)²(2⟨n⟩ + 1) ≪ 1 | <!--v:ld-->0.20<!--/v--> for the thermal initial state of the harmonic oscillator | chapter 1, with the exact recoil operator |
| weak excitation of the narrow resonance | nA₋ ≪ b₁γ₊, Eq. (0.22) | ⟨n⟩A₋/b₁γ₊ = <!--v:saturation-->0.53<!--/v--> for the initial state, with b₁ = <!--v:b1-->0.25<!--/v--> | chapter 1, with the master equation |
| harmonic axial motion | equally spaced levels | the level spacing of the lattice site decreases by E_r/h = <!--v:recoil-->2.03<!--/v--> kHz per quantum, against γ₊/2π = <!--v:width-->6.91<!--/v--> kHz | chapter 2, with the bound states of the site |
| a closed Λ system | \|e⟩ decays only into \|g₁⟩ and \|g₂⟩ | two thirds of the decays of \|e⟩ leave the Λ system | chapter 3, with the sixteen sublevels of the D1 line, and chapters 6 and 7, with their further dark states |
| two independent fields | Ω_c and Ω_p set separately | — | chapter 4, with one laser and its modulators |
| levels without shifts | no Zeeman or Stark shifts | — | chapter 5, with the magnetic field and the lattice light |
| a single motional degree of freedom at a fixed position | atoms on the axis | — | chapters 8 to 10, with the radial distribution of the atoms |

*Table 0.2. The approximations of the closed forms, the condition of each, its value at the settings of Table 0.1, and the chapter that removes or tests it.*

[Chapter 1](../../01_three_level/README.md) solves the master equation, Eq. (0.2), with the exact recoil operator and a truncated but converged motional space. It determines where the closed forms hold and optimizes the settings for the occupation after a finite cooling time, not for the stationary limit.

## References

1. G. Morigi, J. Eschner, and C. H. Keitel, Phys. Rev. Lett. **85**, 4458 (2000).
2. G. Morigi, Phys. Rev. A **67**, 033402 (2003).
