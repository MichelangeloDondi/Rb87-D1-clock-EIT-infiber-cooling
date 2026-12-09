# 0. EIT cooling theory: dark and dressed states

<!-- begin nav -->
[0. EIT cooling theory](../README.md) · [All chapters](../../README.md#the-refinements-chapter-by-chapter) · [Index](../../INDEX.md) · [1. Three-level model →](../../01_three_level/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [0.3 Dark and dressed states](#03-dark-and-dressed-states) · [0.4 Excitation spectrum](#04-excitation-spectrum) · [References](#references)
<!-- end contents -->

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

![Light shift and widths of the dressed states](../images/fig2_dressed_states.png)

*__Fig. 0.2. Light shift and widths of the dressed states.__ The dressed states against the Rabi frequency, at Δ/2π = <!--v:Delta-->250<!--/v--> MHz. (a) The light shift δ₊ of the narrow state, Eq. (0.7), and its limit Ω²/4Δ. (b) The widths of the narrow and broad states, Eq. (0.8). Circles are the eigenvalues of the non-Hermitian Hamiltonian of |B⟩ and |e⟩. The horizontal line marks ω_z and the vertical line the cooling condition, Eq. (0.19).*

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

because sin²θ = δ₊/(Δ + 2δ₊) and cos²θ = (Δ + δ₊)/(Δ + 2δ₊). The spectrum therefore has a zero at δ = 0, the dark resonance, a narrow peak of width γ₊ at δ = δ₊, and a broad peak of width γ₋ near δ = −Δ (Fig. 0.1). The asymmetric shape formed by the zero and the narrow peak is a Fano profile [1, 2].

![Excitation spectrum of the probe](../images/fig1_excitation_spectrum.png)

*__Fig. 0.1. Excitation spectrum of the probe.__ The excitation rate of an atom in |g₁⟩ by a weak probe, Eq. (0.10), in units of S₀ = Ω_p²/Γ, the excitation rate on resonance without the control, at Δ/2π = <!--v:Delta-->250<!--/v--> MHz and with Ω_c at the cooling condition, Eq. (0.19). (a) The broad and the narrow resonance. (b) The region of the motional sidebands: the spectrum vanishes on the carrier, δ = 0, and the narrow resonance lies on the red sideband, δ = +ω_z, where the absorption removes one motional quantum and the cooling samples it (▼), while the heating samples it on the blue sideband, δ = −ω_z (▲). Circles are the eigenvalues of the non-Hermitian Hamiltonian of the Λ system.*

## References

1. U. Fano, Phys. Rev. **124**, 1866 (1961).
2. B. Lounis and C. Cohen-Tannoudji, J. Phys. II France **2**, 579 (1992).
