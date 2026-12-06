# 0. EIT cooling theory

This chapter derives the theory of cooling by electromagnetically induced transparency (EIT), which the remaining chapters test, extend and apply. The derivation rests on the dressed states of the Λ system: the dark state, which does not absorb light, and the narrow and broad dressed states, which shape the atomic excitation spectrum. It yields closed forms for the cooling and heating rates, the cooling condition and the lowest attainable occupation. Each closed form is implemented once, in [`core/dressed.py`](../core/dressed.py), and checked against an exact numerical computation in the [validation](VALIDATION.md).

![Excitation spectrum of the probe](images/fig0_1_excitation_spectrum.png)

*Figure 0.1. The excitation rate of an atom in |g₁⟩ by a weak probe, Eq. (0.10), in units of S₀ = Ω_p²/Γ, the excitation rate on resonance without the control, at Δ/2π = <!--v:Delta-->250<!--/v--> MHz and with Ω_c at the cooling condition, Eq. (0.19). (a) The broad and the narrow resonance. (b) The region of the motional sidebands: the spectrum vanishes on the carrier, δ = 0, and the narrow resonance lies on the red sideband, δ = +ω_z, where the absorption removes one motional quantum and the cooling samples it (▼); the heating samples it on the blue sideband, δ = −ω_z (▲). Circles are the eigenvalues of the non-Hermitian Hamiltonian of the Λ system.*

**Result.** For an atom in the dark state of the Λ system, the cooling and heating rates are the atomic excitation spectrum, scaled by the square of the effective Lamb–Dicke parameter and sampled at the red and blue motional sidebands, Eq. (0.16). The spectrum vanishes at two-photon resonance through destructive interference between the two dressed states, Eq. (0.11), and peaks at the narrow dressed state, whose width falls below Γ by the ratio of its light shift to the detuning. Placing the narrow state on the red sideband, Eq. (0.19), suppresses the heating relative to the cooling by (Γ/4Δ)², which is the stationary occupation, Eq. (0.20). An atom excited on the red sideband returns to the dark state at a rate set by the width of the narrow state, Γω_z/(Δ + 2ω_z) at this condition. This rate bounds the cooling rate, Eq. (0.22): a larger detuning lowers the stationary occupation but slows the cooling.

## 0.1 Motivation

An atom confined in a harmonic potential of frequency ω_z absorbs light on a carrier, which leaves its motional state unchanged, and on motional sidebands displaced by multiples of ω_z, which add or remove motional quanta. Resolved-sideband cooling drives the red sideband selectively and requires a transition narrower than the trap frequency [1]. For the D1 line of ⁸⁷Rb in the lattice of this study, the natural linewidth Γ/2π = <!--v:Gamma-->5.75<!--/v--> MHz exceeds the axial trap frequency ω_z/2π = <!--v:omega_z-->301.24<!--/v--> kHz by a factor of about twenty, so the sidebands are not resolved. EIT cooling creates a resolved resonance on a broad transition through quantum interference between two excitation paths [2, 3]. It was first demonstrated with a trapped ion [4] and has since been applied to neutral atoms [5].

## 0.2 Model

The atom has two ground states |g₁⟩ and |g₂⟩ and an excited state |e⟩ that decays at the rate Γ. A probe field of Rabi frequency Ω_p drives |g₁⟩ → |e⟩, and a control field of Rabi frequency Ω_c drives |g₂⟩ → |e⟩. The two fields propagate in opposite directions along the axis z of the harmonic potential, the probe along −z and the control along +z. In the frame rotating at the two optical frequencies, the Hamiltonian is

```math
\begin{aligned}
\frac{H}{\hbar} = {} & (\Delta + \delta)|g_1\rangle\langle g_1| + \Delta|g_2\rangle\langle g_2| + \omega_z a^\dagger a \\
& + \frac{\Omega_p}{2}\left(|e\rangle\langle g_1|e^{-i\eta(a + a^\dagger)} + \mathrm{h.c.}\right) + \frac{\Omega_c}{2}\left(|e\rangle\langle g_2|e^{i\eta(a + a^\dagger)} + \mathrm{h.c.}\right), \qquad (0.1)
\end{aligned}
```

where Δ is the detuning of the control from |g₂⟩ → |e⟩, positive above resonance, δ is the two-photon detuning (the detuning of the probe minus that of the control), a is the annihilation operator of the motion, and η = k√(ħ/2mω_z) is the Lamb–Dicke parameter of one photon of wave number k along the axis, with m the mass of the atom. In the dressed-atom picture [6], the three states |g₁, N_p + 1, N_c⟩, |g₂, N_p, N_c + 1⟩ and |e, N_p, N_c⟩, with N_p and N_c photons in the probe and control modes, form a manifold, and Eq. (0.1) is the Hamiltonian within one manifold; spontaneous emission couples adjacent manifolds. The state of atom and motion evolves under the master equation

```math
\dot\rho = -\frac{i}{\hbar}[H, \rho] + \Gamma\sum_{j=1,2} b_j \int_{-1}^{1} du \mathcal{N}(u) e^{-i\eta u(a + a^\dagger)}|g_j\rangle\langle e|\rho|e\rangle\langle g_j|e^{i\eta u(a + a^\dagger)} - \frac{\Gamma}{2}\left\{|e\rangle\langle e|, \rho\right\}, \qquad (0.2)
```

in which b₁ and b₂ are the branching ratios of the decay, and the emitted photon imparts the recoil ηu along the axis, with its projection u = cos ϑ distributed as 𝒩(u) by the dipole pattern of the transition.

**Field direction and polarization.** Inside a hollow-core fiber, light travels only along the fiber axis z, and the guided LP01 mode is close to a plane wave: its 1/e² radius w = 19 µm spans many wavelengths, so its polarization is transverse to z. The longitudinal field component is of order 1/(kw) ≈ 7 × 10⁻³ of the transverse one and vanishes on the axis by symmetry. The magnetic field that sets the quantization axis is applied along the same axis, with coils coaxial with the fiber. A polarization transverse to the quantization axis has only σ⁺ and σ⁻ components, so every beam drives Δm = ±1 transitions and none with Δm = 0 (π); a circularly polarized beam drives σ⁺ or σ⁻ alone. This makes the clock Λ system of chapter 1 addressable: a σ⁺ probe from |1,−1⟩ and a σ⁻ control from |2,+1⟩ meet at |2′,0⟩. A field component transverse to the fiber tilts the quantization axis by an angle θ away from the beams. Along the field, each beam then acquires a π component of relative amplitude sin θ/√2 and a component of opposite circular polarization of relative amplitude sin²(θ/2), which open transitions out of the dark state. Chapter 6 computes the effect of a transverse field and of magnetic-field noise.

## 0.3 Dark and dressed states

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

and the broad state |−⟩, mostly excited, lies δ₊ below |e⟩. When the splitting √(Δ² + Ω²) of the dressed states greatly exceeds Γ, each dressed state decays at the rate given by its excited-state content,

```math
\gamma_+ = \Gamma\sin^2\theta = \frac{\Gamma}{2}\left(1 - \frac{\Delta}{\sqrt{\Delta^2 + \Omega^2}}\right) \simeq \Gamma\frac{\delta_+}{\Delta}, \qquad \gamma_- = \Gamma\cos^2\theta. \qquad (0.8)
```

The narrow state is narrower than the bare transition by the ratio of its light shift to the detuning (Fig. 0.2). EIT cooling places this narrow resonance, displaced from the dark state by an amount the control sets, on a motional sideband.

![Light shift and widths of the dressed states](images/fig0_2_dressed_states.png)

*Figure 0.2. The dressed states against the Rabi frequency, at Δ/2π = <!--v:Delta-->250<!--/v--> MHz. (a) The light shift δ₊ of the narrow state, Eq. (0.7), and its limit Ω²/4Δ. (b) The widths of the narrow and broad states, Eq. (0.8). Circles are the eigenvalues of the non-Hermitian Hamiltonian of |B⟩ and |e⟩; the horizontal line marks ω_z and the vertical line the cooling condition, Eq. (0.19).*

## 0.4 Excitation spectrum

The dressed states determine how a weak probe excites an atom prepared in |g₁⟩ while the control dresses |g₂⟩ and |e⟩. The excited state then propagates as

```math
G_{\Omega_c}(E) = \left[E + \frac{i\Gamma}{2} - \frac{\Omega_c^2/4}{E - \Delta}\right]^{-1} \simeq \frac{\sin^2\theta}{E - \Delta - \delta_+ + i\gamma_+/2} + \frac{\cos^2\theta}{E + \delta_+ + i\gamma_-/2}, \qquad (0.9)
```

where the second form decomposes the propagator into the two dressed states, with θ, δ₊ and γ± evaluated for Ω = Ω_c and to lowest order in the widths. G_Ω denotes the same propagator for a control of Rabi frequency Ω. The initial state has the energy E = Δ + δ, and to lowest order in Ω_p the excitation rate is

```math
S(\delta) = \Gamma\left(\frac{\Omega_p}{2}\right)^2\left|G_{\Omega_c}(\Delta + \delta)\right|^2 = \frac{\Gamma\Omega_p^2}{4} \frac{\delta^2}{\left|(\Delta + \delta + i\Gamma/2) \delta - \Omega_c^2/4\right|^2}. \qquad (0.10)
```

At two-photon resonance the two dressed-state amplitudes of Eq. (0.9) cancel exactly,

```math
\frac{\sin^2\theta}{-\delta_+} + \frac{\cos^2\theta}{\Delta + \delta_+} = 0, \qquad (0.11)
```

because sin²θ = δ₊/(Δ + 2δ₊) and cos²θ = (Δ + δ₊)/(Δ + 2δ₊). The spectrum therefore has a zero at δ = 0, the dark resonance, a narrow peak of width γ₊ at δ = δ₊, and a broad peak of width γ₋ near δ = −Δ (Fig. 0.1). The asymmetric shape formed by the zero and the narrow peak is a Fano profile [7, 8].

## 0.5 Motional coupling

The motion enters Eq. (0.1) through the phase factors of the two fields. In the Lamb–Dicke regime they are expanded to first order, exp[∓iη(a + a†)] ≃ 1 ∓ iη(a + a†). Since the dark state couples to the motion through the difference of the two phases, Eq. (0.13) below, the expansion requires (2η)²(2⟨n⟩ + 1) ≪ 1. The coupling between the motion and the internal states is then

```math
\frac{H_1}{\hbar} = (a + a^\dagger) F, \qquad F = -\frac{i\eta\Omega_p}{2}|e\rangle\langle g_1| + \frac{i\eta\Omega_c}{2}|e\rangle\langle g_2| + \mathrm{h.c.} \qquad (0.12)
```

Acting on the dark state, the two terms add,

```math
F|D\rangle = -i \frac{2\eta \Omega_p\Omega_c}{2\Omega} |e\rangle, \qquad (0.13)
```

because the dark state depends on position through the difference of the two wave vectors, which is 2k for counter-propagating fields. The effective Lamb–Dicke parameter is therefore 2η. The motion thus couples |D, n⟩ to |e, n ∓ 1⟩ with the amplitudes √n V and √(n + 1) V, where

```math
V^2 = \frac{(2\eta)^2\Omega_p^2\Omega_c^2}{4\Omega^2}. \qquad (0.14)
```

**Why the beams counter-propagate.** The dark state is a superposition of |g₁⟩ and |g₂⟩ whose relative phase is that of the two fields, e^{i(k_p − k_c)z}. If the probe and the control propagated in the same direction, k_p − k_c would be only the wave-number difference of their frequencies, 6.8 GHz/377 THz ≈ 2 × 10⁻⁵ of k. The dark state would then be the same at every position of the atom, its coupling to the motion, Eq. (0.13), would vanish, and the light could no longer remove motional quanta through it. Spontaneous emission would still kick the atom with every scattered photon, so the motion would only heat. With counter-propagating beams, k_p − k_c ≈ 2k: a displacement of the atom changes the relative phase, makes the dark state partly bright and couples it to the motional sidebands with V² ∝ (2η)², Eq. (0.14). The narrow resonance then favors the red sideband, and each absorption followed by an emission removes on average one motional quantum. In a fiber the two beams can only be co- or counter-propagating, and only the counter-propagating configuration cools.

**The Lamb–Dicke condition.** η² is the ratio of the recoil energy of one photon, ħ²k²/2m, to the energy of one motional quantum, ħω_z. Equivalently, η = kx₀, where x₀ = √(ħ/2mω_z) is the rms size of the motional ground state: the atom is confined to a small fraction of the wavelength, and the phase of the light changes little across it. A photon absorbed or emitted then leaves n unchanged in most events and changes it by one quantum with a probability of order η²(2n + 1), while changes by two or more quanta are of higher order. The light drives only the carrier and the first red and blue sidebands, and the narrow resonance can select the red one. For the two counter-propagating beams the parameter is 2η, and the condition (2η)²(2⟨n⟩ + 1) ≪ 1 holds for the axial motion from the start (Sect. 0.10).

**Why the radial motion is not cooled.** The lattice confines the atom along the axis within a fraction of its 532 nm period, but across the fiber only by the intensity profile of the guided mode, which gives the radial trap frequency ω_r/2π = <!--v:omega_r-->3.3<!--/v--> kHz, <!--v:ratio_r-->91<!--/v--> times lower than ω_z. Beams crossing the fiber, which the cladding of a hollow-core fiber does not admit, would still not cool this motion, for two reasons. First, it is far from the Lamb–Dicke regime: η_r = η√(ω_z/ω_r) = <!--v:eta_r-->1.05<!--/v-->, and at <!--v:T_r-->200<!--/v--> µK the radial levels hold ⟨n_r⟩ = <!--v:n_r-->1252<!--/v--> quanta on average, so that η_r²(2⟨n_r⟩ + 1) = <!--v:ld_r-->2737<!--/v-->. The atom moves over many wavelengths, and each photon changes n_r by about η_r² ≈ 1 quantum on average, with a broad spread, instead of exciting one sideband. Second, the sidebands are not resolved: they lie ω_r from the carrier, closer than the width of the narrow resonance, γ₊/2π = <!--v:width-->6.91<!--/v--> kHz in Table 0.1 and wider at the optima of the later chapters, which therefore cannot favor the red one. In the scheme of this study the radial motion therefore keeps the temperature the molasses gives it, and the scattered photons heat it; chapters 9 and 10 compute both effects.

## 0.6 Cooling and heating rates

After the transition |D, n⟩ → |e, n − 1⟩, the atom evolves within the dressed states at the initial energy plus one motional quantum, E = Δ + ω_z, until it decays; after |D, n⟩ → |e, n + 1⟩ it does so at E = Δ − ω_z. To second order in H₁, the rates of the two processes are n A₋ and (n + 1) A₊, with [2, 3]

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

exactly. The two powers are conveniently expressed through the probe ratio r = Ω_p/Ω_c and the placement p = Ω²/4ω_z(Δ + ω_z), which equals 1 at Eq. (0.19). Away from p = 1 the cooling rate falls on the scale of the narrow width and the stationary occupation rises steeply (Fig. 0.3a, b). At the cooling condition the cooling rate and the width of the narrow state are

```math
A_- = \frac{4V^2}{\Gamma} \simeq \frac{(2\eta)^2\Omega_p^2}{\Gamma}, \qquad \gamma_+ = \frac{\Gamma\omega_z}{\Delta + 2\omega_z}. \qquad (0.21)
```

The rates of Eq. (0.15) describe a weak excitation of the narrow resonance. An atom in |D, n⟩ is excited on the red sideband at the rate nA₋ into the narrow state, which consists mostly of |B⟩ ≃ |g₂⟩. A decay into |g₂⟩ leaves it there, and it returns to |D⟩ ≃ |g₁⟩ only through a decay into |g₁⟩, at the rate b₁γ₊. The excitation is weak when this return is faster than the excitation for every occupied level,

```math
n A_- \ll b_1\gamma_+. \qquad (0.22)
```

A stronger probe saturates the narrow resonance, and the cooling rate of the occupied levels no longer increases with Ω_p. Eqs. (0.20) to (0.22) express the central trade-off of EIT cooling: a larger detuning lowers the stationary occupation as Δ⁻² but narrows the resonance as Δ⁻¹, which limits the attainable cooling rate (Fig. 0.3c). For a finite cooling time, the optimal detuning is therefore finite.

![Cooling and heating rates](images/fig0_3_rates.png)

*Figure 0.3. (a) The cooling and heating rates, Eq. (0.15), and (b) the stationary occupation against the placement p, at Δ/2π = <!--v:Delta-->250<!--/v--> MHz and r = <!--v:ratio-->0.015<!--/v-->; the dotted line is the limit (Γ/4Δ)². (c) At the cooling condition, against the detuning: the stationary occupation (Γ/4Δ)², Eq. (0.20), and the ratio γ₊/ω_z of the narrow width to the trap frequency, Eq. (0.21), which bounds the cooling rate through Eq. (0.22).*

## 0.8 Lattice parameters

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

At these settings the narrow resonance is resolved, γ₊/ω_z = <!--v:resolved-->0.023<!--/v-->, and the probe excites it on the red sideband at the rate (2η)²Ω_p²/Γ, nearly as efficiently as a resonant probe without the control, S(+ω_z)/S₀ = <!--v:red-->1.000<!--/v-->. On the blue sideband the excitation is suppressed to S(−ω_z)/S₀ = <!--v:blue-->3.31 × 10⁻⁵<!--/v-->. With the cooling rate A₋ = <!--v:A_minus-->3.58 × 10³<!--/v--> s⁻¹, Eq. (0.18) brings a thermal state at 30 µK to twice the stationary occupation <!--v:n_ss-->3.31 × 10⁻⁵<!--/v--> in <!--v:t_cool-->3.0<!--/v--> ms.

## 0.9 Cooling dynamics

The rate equation (0.17) maps a thermal distribution onto a thermal distribution: P_n remains geometric, P_n ∝ [⟨n⟩/(1 + ⟨n⟩)]ⁿ, with the mean of Eq. (0.18) (Fig. 0.4b). The time needed to approach the stationary occupation therefore grows only logarithmically with the initial occupation, by ln(⟨n⟩₀′/⟨n⟩₀)/W between two starts. At the settings of Table 0.1, the hotter start of the study (⟨n⟩₀ = <!--v:nbar_hotter-->3.670<!--/v-->) reaches the stationary occupation <!--v:delay-->0.23<!--/v--> ms after the default start (⟨n⟩₀ = <!--v:nbar_default-->1.615<!--/v-->), and the colder start (⟨n⟩₀ = <!--v:nbar_colder-->0.617<!--/v-->) <!--v:advance-->0.27<!--/v--> ms before it (Fig. 0.4a). This holds to second order in η. The master equation of chapter 1 adds the higher orders, which make the cooling rate of a level depend on n. The distribution then no longer remains thermal, and a hotter start costs more than this logarithmic delay.

![Cooling dynamics from the three starts](images/fig0_4_dynamics.png)

*Figure 0.4. The rate equation (0.17) at the settings of Table 0.1. (a) ⟨n⟩ against time from the three starts of the study, radial/axial temperature. (b) The populations P_n of the axial levels from the default start at 0, 0.3, 1, 3 and 10 ms; the distribution remains thermal while it cools.*

## 0.10 Validity and outlook

The closed forms rest on seven approximations, each of which a later chapter removes or tests:

| approximation | condition | value in Table 0.1 | removed or tested in |
|---|---|---|---|
| Lamb–Dicke regime, second order in η | (2η)²(2⟨n⟩ + 1) ≪ 1 | <!--v:ld-->0.20<!--/v--> for the initial state | chapter 1, with the exact recoil operator |
| weak excitation of the narrow resonance | nA₋ ≪ b₁γ₊, Eq. (0.22) | ⟨n⟩A₋/b₁γ₊ = <!--v:saturation-->0.53<!--/v--> for the initial state, with b₁ = <!--v:b1-->0.25<!--/v--> | chapter 1, with the master equation |
| harmonic axial motion | equally spaced levels | the level spacing of the lattice site decreases by E_r/h = <!--v:recoil-->2.03<!--/v--> kHz per quantum, against γ₊/2π = <!--v:width-->6.91<!--/v--> kHz | chapter 2, with the bound states of the site |
| a closed Λ system | \|e⟩ decays only into \|g₁⟩ and \|g₂⟩ | two thirds of the decays of \|e⟩ leave the Λ system | chapter 3, with the sixteen sublevels of the D1 line, and chapters 6 and 7, with their further dark states |
| two independent fields | Ω_c and Ω_p set separately | — | chapter 4, with one laser and its modulators |
| levels without shifts | no Zeeman or Stark shifts | — | chapter 5, with the magnetic field and the lattice light |
| a single motional degree of freedom at a fixed position | atoms on the axis | — | chapters 8 to 10, with the radial distribution of the atoms |

Chapter 1 solves the master equation, Eq. (0.2), with the exact recoil operator and a truncated but converged motional space. It determines where the closed forms hold and optimizes the settings for the occupation after a finite cooling time rather than for the stationary limit.

## References

1. D. Leibfried, R. Blatt, C. Monroe, and D. Wineland, Rev. Mod. Phys. **75**, 281 (2003).
2. G. Morigi, J. Eschner, and C. H. Keitel, Phys. Rev. Lett. **85**, 4458 (2000).
3. G. Morigi, Phys. Rev. A **67**, 033402 (2003).
4. C. F. Roos, D. Leibfried, A. Mundt, F. Schmidt-Kaler, J. Eschner, and R. Blatt, Phys. Rev. Lett. **85**, 5547 (2000).
5. E. Haller, J. Hudson, A. Kelly, D. A. Cotta, B. Peaudecerf, G. D. Bruce, and S. Kuhr, Nat. Phys. **11**, 738 (2015).
6. C. Cohen-Tannoudji, J. Dupont-Roc, and G. Grynberg, *Atom–Photon Interactions* (Wiley, New York, 1992).
7. U. Fano, Phys. Rev. **124**, 1866 (1961).
8. B. Lounis and C. Cohen-Tannoudji, J. Phys. II France **2**, 579 (1992).
