# 0. The theory of EIT cooling

This chapter derives the theory of cooling by electromagnetically induced transparency (EIT) that the remaining chapters test, extend and apply. The derivation uses the dressed states of the Λ system throughout: the dark state, which does not absorb light, and the narrow and broad dressed states, which shape the excitation spectrum of the atom. Its results are closed forms for the cooling and heating rates, the cooling condition and the lowest attainable occupation. Each closed form is implemented once, in [`core/dressed.py`](../core/dressed.py), and each is checked against an exact numerical computation in the [validation](VALIDATION.md).

**Result.** For an atom in the dark state of the Λ system, the cooling and heating rates are the excitation spectrum of the atom, scaled by the square of the effective Lamb–Dicke parameter and sampled at the red and blue motional sidebands, Eq. (0.16). The spectrum vanishes at two-photon resonance by destructive interference between the two dressed states, Eq. (0.11), and it peaks at the narrow dressed state, whose width is reduced below Γ by the ratio of its light shift to the detuning. Placing the narrow state on the red sideband, Eq. (0.19), suppresses the heating relative to the cooling by (Γ/4Δ)², which is the stationary occupation, Eq. (0.20). The width of the narrow state, Γω_z/(Δ + 2ω_z) at this condition, bounds the cooling rate, Eq. (0.22): a larger detuning lowers the stationary occupation but slows the cooling.

## 0.1 Motivation

An atom confined in a harmonic potential of frequency ω_z absorbs light on a carrier, which leaves its motional state unchanged, and on motional sidebands displaced by multiples of ω_z, which add or remove motional quanta. Resolved-sideband cooling drives the red sideband selectively and requires a transition narrower than the trap frequency [1]. For the D1 line of ⁸⁷Rb in the lattice of this study, the natural linewidth Γ/2π = <!--v:Gamma-->5.75<!--/v--> MHz exceeds the axial trap frequency ω_z/2π = <!--v:omega_z-->301.24<!--/v--> kHz by a factor of about twenty, and the sidebands are not resolved. EIT cooling creates a resolved resonance on a broad transition by quantum interference between two excitation paths [2, 3]. It was first demonstrated with a trapped ion [4] and has since been applied to neutral atoms [5].

## 0.2 The model

The atom has two ground states |g₁⟩ and |g₂⟩ and an excited state |e⟩ that decays at the rate Γ. A probe field of Rabi frequency Ω_p drives |g₁⟩ → |e⟩, and a control field of Rabi frequency Ω_c drives |g₂⟩ → |e⟩. The two fields propagate in opposite directions along the axis z of the harmonic potential, the probe along −z and the control along +z. In the frame rotating at the two optical frequencies, the Hamiltonian is

```math
\begin{aligned}
\frac{H}{\hbar} = {} & (\Delta + \delta)|g_1\rangle\langle g_1| + \Delta|g_2\rangle\langle g_2| + \omega_z a^\dagger a \\
& + \frac{\Omega_p}{2}\left(|e\rangle\langle g_1|e^{-i\eta(a + a^\dagger)} + \mathrm{h.c.}\right) + \frac{\Omega_c}{2}\left(|e\rangle\langle g_2|e^{i\eta(a + a^\dagger)} + \mathrm{h.c.}\right), \qquad (0.1)
\end{aligned}
```

where Δ is the detuning of the control from |g₂⟩ → |e⟩, positive above resonance, δ is the two-photon detuning (the detuning of the probe minus that of the control), a is the annihilation operator of the motion, and η = k√(ħ/2mω_z) is the Lamb–Dicke parameter of one photon of wave number k along the axis. In the dressed-atom picture [6], the three states |g₁, N_p + 1, N_c⟩, |g₂, N_p, N_c + 1⟩ and |e, N_p, N_c⟩, with N_p and N_c photons in the probe and control modes, form a manifold, and Eq. (0.1) is the Hamiltonian within one manifold; spontaneous emission couples adjacent manifolds. The state of atom and motion evolves under the master equation

```math
\dot\rho = -\frac{i}{\hbar}[H, \rho] + \Gamma\sum_{j=1,2} b_j \int_{-1}^{1} du \mathcal{N}(u) e^{-i\eta u(a + a^\dagger)}|g_j\rangle\langle e|\rho|e\rangle\langle g_j|e^{i\eta u(a + a^\dagger)} - \frac{\Gamma}{2}\left\{|e\rangle\langle e|, \rho\right\}, \qquad (0.2)
```

in which b₁ and b₂ are the branching ratios of the decay, and the emitted photon imparts the recoil ηu along the axis, with its projection u = cos ϑ distributed as 𝒩(u) by the dipole pattern of the transition.

## 0.3 The dark state and the dressed states

At two-photon resonance, δ = 0, the two ground states are degenerate in the rotating frame, and the fields couple |e⟩ to a single combination of them. In the basis of the dark and bright states

```math
|D\rangle = \frac{\Omega_c|g_1\rangle - \Omega_p|g_2\rangle}{\Omega}, \qquad |B\rangle = \frac{\Omega_p|g_1\rangle + \Omega_c|g_2\rangle}{\Omega}, \qquad \Omega^2 = \Omega_c^2 + \Omega_p^2, \qquad (0.3)
```

the internal part of Eq. (0.1), with the motion frozen (η = 0), reads

```math
\frac{H_A}{\hbar} = \Delta|D\rangle\langle D| + \Delta|B\rangle\langle B| + \frac{\Omega}{2}\left(|e\rangle\langle B| + |B\rangle\langle e|\right). \qquad (0.4)
```

The dark state |D⟩ is decoupled from the light and does not decay: an atom in |D⟩ is transparent to both fields. The bright state and the excited state form a driven two-level system, whose eigenstates are the dressed states

```math
|+\rangle = \cos\theta|B\rangle + \sin\theta|e\rangle, \qquad |-\rangle = -\sin\theta|B\rangle + \cos\theta|e\rangle, \qquad (0.5)
```

with the mixing angle

```math
\tan 2\theta = \frac{\Omega}{\Delta}, \qquad 0 < \theta < \frac{\pi}{4} \ \text{for} \ \Delta > 0. \qquad (0.6)
```

For a blue detuning the narrow state |+⟩, mostly bright, lies above the dark state by the light shift

```math
\delta_+ = \frac{\sqrt{\Delta^2 + \Omega^2} - \Delta}{2} \simeq \frac{\Omega^2}{4\Delta}, \qquad (0.7)
```

and the broad state |−⟩, mostly excited, lies δ₊ below |e⟩. When the splitting √(Δ² + Ω²) of the dressed states exceeds Γ, each dressed state decays at the rate given by its excited-state content,

```math
\gamma_+ = \Gamma\sin^2\theta = \frac{\Gamma}{2}\left(1 - \frac{\Delta}{\sqrt{\Delta^2 + \Omega^2}}\right) \simeq \Gamma\frac{\delta_+}{\Delta}, \qquad \gamma_- = \Gamma\cos^2\theta. \qquad (0.8)
```

The narrow state is narrower than the bare transition by the ratio of its light shift to the detuning (Fig. 0.1). It is this narrow resonance, displaced from the dark state by an amount that the control sets, that EIT cooling places on a motional sideband.

![Light shift and widths of the dressed states](images/fig0_1_dressed_states.png)

*Figure 0.1. The dressed states against the Rabi frequency, at Δ/2π = <!--v:Delta-->250<!--/v--> MHz. (a) The light shift δ₊ of the narrow state, Eq. (0.7), and its limit Ω²/4Δ. (b) The widths of the narrow and broad states, Eq. (0.8). Circles are the eigenvalues of the non-Hermitian Hamiltonian of |B⟩ and |e⟩; the horizontal line marks ω_z and the vertical line the cooling condition, Eq. (0.19).*

## 0.4 The excitation spectrum

The dressed states determine how a weak probe excites an atom prepared in |g₁⟩ while the control dresses |g₂⟩ and |e⟩. The excited state then propagates as

```math
G(E) = \left[E + \frac{i\Gamma}{2} - \frac{\Omega_c^2/4}{E - \Delta}\right]^{-1} \simeq \frac{\sin^2\theta}{E - \Delta - \delta_+ + i\gamma_+/2} + \frac{\cos^2\theta}{E + \delta_+ + i\gamma_-/2}, \qquad (0.9)
```

where the second form decomposes the propagator into the two dressed states, with Ω = Ω_c and to lowest order in the widths. The initial state has the energy E = Δ + δ, and to lowest order in Ω_p the excitation rate is

```math
R(\delta) = \Gamma\left(\frac{\Omega_p}{2}\right)^2\left|G(\Delta + \delta)\right|^2 = \frac{\Gamma\Omega_p^2}{4} \frac{\delta^2}{\left|(\Delta + \delta + i\Gamma/2) \delta - \Omega_c^2/4\right|^2}. \qquad (0.10)
```

At two-photon resonance the two dressed-state amplitudes of Eq. (0.9) cancel exactly,

```math
\frac{\sin^2\theta}{-\delta_+} + \frac{\cos^2\theta}{\Delta + \delta_+} = 0, \qquad (0.11)
```

because sin²θ = δ₊/(Δ + 2δ₊) and cos²θ = (Δ + δ₊)/(Δ + 2δ₊). The spectrum therefore has a zero at δ = 0, the dark resonance, a narrow peak of width γ₊ at δ = δ₊, and a broad peak of width γ₋ near δ = −Δ (Fig. 0.2). The asymmetric shape of the zero and the narrow peak is a Fano profile [7, 8].

![Excitation spectrum of the probe](images/fig0_2_excitation_spectrum.png)

*Figure 0.2. The excitation rate of an atom in |g₁⟩ by a weak probe, Eq. (0.10), in units of the rate R₀ = Ω_p²/Γ of the resonant transition without the control, at Δ/2π = <!--v:Delta-->250<!--/v--> MHz and with Ω_c at the cooling condition, Eq. (0.19). (a) The broad and the narrow resonance. (b) The region of the motional sidebands: the spectrum vanishes on the carrier, δ = 0, and the narrow resonance lies on the red sideband, δ = +ω_z, where the cooling samples it (▼); the heating samples it on the blue sideband, δ = −ω_z (▲). Circles are the eigenvalues of the non-Hermitian Hamiltonian of the Λ system.*

## 0.5 Coupling to the motion

The motion enters Eq. (0.1) through the phase factors of the two fields. In the Lamb–Dicke regime, η²(2⟨n⟩ + 1) ≪ 1, they are expanded to first order, exp[∓iη(a + a†)] ≃ 1 ∓ iη(a + a†), and the coupling of the motion to the internal states is

```math
\frac{H_1}{\hbar} = (a + a^\dagger) F, \qquad F = -\frac{i\eta\Omega_p}{2}|e\rangle\langle g_1| + \frac{i\eta\Omega_c}{2}|e\rangle\langle g_2| + \mathrm{h.c.} \qquad (0.12)
```

Acting on the dark state, the two terms add,

```math
F|D\rangle = -i \frac{2\eta \Omega_p\Omega_c}{2\Omega} |e\rangle, \qquad (0.13)
```

because the dark state depends on position through the difference of the two wave vectors, which is 2k for counter-propagating fields: the effective Lamb–Dicke parameter is 2η. The motion thus couples |D, n⟩ to |e, n ∓ 1⟩ with the amplitudes √n V and √(n + 1) V, where

```math
V^2 = \frac{(2\eta)^2\Omega_p^2\Omega_c^2}{4\Omega^2}. \qquad (0.14)
```

## 0.6 Cooling and heating rates

After the transition |D, n⟩ → |e, n − 1⟩, the atom evolves within the dressed states at the energy of the initial state plus one motional quantum, E = Δ + ω_z, until it decays; after |D, n⟩ → |e, n + 1⟩ it does so at E = Δ − ω_z. To second order in H₁, the rates of the two processes are n A₋ and (n + 1) A₊, with [2, 3]

```math
A_\mp = \Gamma V^2\left|G(\Delta \pm \omega_z)\right|^2 = \frac{(2\eta)^2\Omega_p^2\Omega_c^2}{4\Omega^2} \frac{\Gamma}{\left(\Delta \pm \omega_z \mp \Omega^2/4\omega_z\right)^2 + \Gamma^2/4}, \qquad (0.15)
```

where G is that of Eq. (0.9) with Ω in place of Ω_c. For a weak probe, Ω ≃ Ω_c, comparison with Eq. (0.10) gives

```math
A_\mp = (2\eta)^2 R(\pm\omega_z): \qquad (0.16)
```

the cooling and heating rates are the excitation spectrum of the atom, scaled by the square of the effective Lamb–Dicke parameter and sampled at the red and blue motional sidebands. Because the dark state couples to the light only through the motion, the carrier does not contribute: an atom in |D, n⟩ scatters no photon without changing n, and the recoil heating by spontaneous emission, which limits Doppler cooling, does not enter at this order.

In the basis of the motional levels, the populations P_n obey the rate equation

```math
\dot P_n = A_-\left[(n + 1)P_{n+1} - nP_n\right] + A_+\left[nP_{n-1} - (n + 1)P_n\right], \qquad (0.17)
```

whose mean relaxes exponentially from any initial distribution,

```math
\langle n\rangle(t) = \langle n\rangle_\mathrm{ss} + \left(\langle n\rangle_0 - \langle n\rangle_\mathrm{ss}\right)e^{-Wt}, \qquad W = A_- - A_+, \qquad \langle n\rangle_\mathrm{ss} = \frac{A_+}{A_- - A_+}. \qquad (0.18)
```

## 0.7 The cooling condition and the limit of cooling

The cooling rate A₋ is largest when the narrow dressed state lies on the red sideband, δ₊ = ω_z, that is, by Eq. (0.7),

```math
\Omega^2 = 4\omega_z(\Delta + \omega_z). \qquad (0.19)
```

At this condition the denominator of A₋ reduces to Γ²/4, and that of A₊ to (2Δ)² + Γ²/4, so that the stationary occupation is

```math
\langle n\rangle_\mathrm{ss} = \left(\frac{\Gamma}{4\Delta}\right)^2 \qquad (0.20)
```

exactly. The two powers are conveniently expressed through the probe ratio r = Ω_p/Ω_c and the placement p = Ω²/4ω_z(Δ + ω_z), which equals 1 at Eq. (0.19). Away from p = 1 the cooling rate falls on the scale of the narrow width, and the stationary occupation rises steeply (Fig. 0.3a, b). At the cooling condition the cooling rate and the width of the narrow state are

```math
A_- = \frac{4V^2}{\Gamma} \simeq \frac{(2\eta)^2\Omega_p^2}{\Gamma}, \qquad \gamma_+ = \frac{\Gamma\omega_z}{\Delta + 2\omega_z}. \qquad (0.21)
```

The rates of Eq. (0.15) describe a weak excitation of the narrow resonance, which requires the sideband coupling to remain below its width,

```math
A_- \ll \gamma_+. \qquad (0.22)
```

A stronger probe saturates the narrow resonance, and the cooling rate no longer increases with Ω_p. Eqs. (0.20) to (0.22) express the central trade-off of EIT cooling: a larger detuning lowers the stationary occupation as Δ⁻², but narrows the resonance as Δ⁻¹ and thereby limits the attainable cooling rate (Fig. 0.3c). For a finite cooling time, the optimal detuning is therefore finite.

![Cooling and heating rates](images/fig0_3_rates.png)

*Figure 0.3. (a) The cooling and heating rates, Eq. (0.15), and (b) the stationary occupation against the placement p, at Δ/2π = <!--v:Delta-->250<!--/v--> MHz and r = <!--v:ratio-->0.015<!--/v-->; the dotted line is the limit (Γ/4Δ)². (c) The stationary occupation and the ratio γ₊/ω_z of the narrow width to the trap frequency at the cooling condition, against the detuning.*

## 0.8 The parameters of the lattice

Table 0.1 evaluates the closed forms for the lattice of this study (chapter 1, Table 1.2) at a detuning close to the optimum found in chapter 1.

<!-- begin illustration -->
| quantity | value |
|---|---|
| natural linewidth Γ/2π | 5.75 MHz |
| axial trap frequency ω_z/2π | 301.24 kHz |
| Lamb–Dicke parameter η, and 2η for the counter-propagating fields | 0.110, 0.220 |
| detuning Δ/2π | 250 MHz |
| probe ratio r = Ω_p/Ω_c | 0.015 |
| control and probe at the cooling condition, Ω_c/2π and Ω_p/2π | 17.36 MHz, 0.260 MHz |
| narrow dressed state: δ₊/2π, γ₊/2π | 301.24 kHz, 6.91 kHz |
| cooling and heating rates A₋, A₊ | 3.58 × 10³ s⁻¹, 1.18 × 10⁻¹ s⁻¹ |
| stationary ⟨n⟩ = (Γ/4Δ)² | 3.31 × 10⁻⁵ |
<!-- end illustration -->

*Table 0.1. The closed forms of this chapter at Δ/2π = <!--v:Delta-->250<!--/v--> MHz and r = <!--v:ratio-->0.015<!--/v-->, at the cooling condition.*

At these settings, the narrow resonance is resolved, γ₊/ω_z = <!--v:resolved-->0.023<!--/v-->, and the probe excites it on the red sideband with the rate (2η)²Ω_p²/Γ, nearly as efficiently as a resonant probe without the control, R(+ω_z)/R₀ = <!--v:red-->1.000<!--/v-->; on the blue sideband the excitation is suppressed to R(−ω_z)/R₀ = <!--v:blue-->3.31 × 10⁻⁵<!--/v-->. The cooling rate, A₋ = <!--v:A_minus-->3.58 × 10³<!--/v--> s⁻¹, would bring a thermal state at 30 µK to the stationary occupation <!--v:n_ss-->3.31 × 10⁻⁵<!--/v--> within a few milliseconds.

## 0.9 Validity and the chapters that follow

The closed forms rest on five approximations, each of which a later chapter removes or tests:

| approximation | condition | value in Table 0.1 | tested in |
|---|---|---|---|
| Lamb–Dicke regime, second order in η | η²(2⟨n⟩ + 1) ≪ 1 | <!--v:ld-->0.051<!--/v--> for the initial state | chapter 1, with the exact recoil operator |
| weak excitation of the narrow resonance | A₋ ≪ γ₊, Eq. (0.22) | A₋/γ₊ = <!--v:saturation-->0.08<!--/v--> | chapter 1, with the master equation |
| a closed Λ system | no decay out of \|g₁⟩, \|g₂⟩, \|e⟩ | — | chapters 2 and 4 to 6, with the D1 manifold |
| a single motional degree of freedom at a fixed position | harmonic axial motion on the axis | — | chapters 7 to 9, with the radial motion |
| two independent fields | Ω_c and Ω_p set separately | — | chapter 3, with one laser and its modulators |

Chapter 1 solves the master equation, Eq. (0.2), with the exact recoil operator and a truncated but converged motional space, determines where the closed forms hold, and optimizes the settings for the occupation after a finite cooling time rather than for the stationary limit.

## References

1. D. Leibfried, R. Blatt, C. Monroe, and D. Wineland, Rev. Mod. Phys. **75**, 281 (2003).
2. G. Morigi, J. Eschner, and C. H. Keitel, Phys. Rev. Lett. **85**, 4458 (2000).
3. G. Morigi, Phys. Rev. A **67**, 033402 (2003).
4. C. F. Roos, D. Leibfried, A. Mundt, F. Schmidt-Kaler, J. Eschner, and R. Blatt, Phys. Rev. Lett. **85**, 5547 (2000).
5. E. Haller, J. Hudson, A. Kelly, D. A. Cotta, B. Peaudecerf, G. D. Bruce, and S. Kuhr, Nat. Phys. **11**, 738 (2015).
6. C. Cohen-Tannoudji, J. Dupont-Roc, and G. Grynberg, *Atom–Photon Interactions* (Wiley, New York, 1992).
7. U. Fano, Phys. Rev. **124**, 1866 (1961).
8. B. Lounis and C. Cohen-Tannoudji, J. Phys. II France **2**, 579 (1992).
