# 0. EIT cooling theory: model

<!-- begin nav -->
[0. EIT cooling theory](../README.md) · [All chapters](../../README.md#the-refinements-chapter-by-chapter) · [Index](../../INDEX.md) · [1. Three-level model →](../../01_three_level/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [0.1 Motivation](#01-motivation) · [0.2 Model](#02-model) · [References](#references)
<!-- end contents -->

## 0.1 Motivation

An atom confined in a harmonic potential of frequency ω_z absorbs light on a carrier, which leaves its motional state unchanged, and on motional sidebands displaced by multiples of ω_z, which add or remove motional quanta. Resolved-sideband cooling drives the red sideband selectively and requires a transition narrower than the trap frequency [1]. For the D1 line of ⁸⁷Rb in the lattice of this study, the natural linewidth Γ/2π = <!--v:Gamma-->5.75<!--/v--> MHz exceeds the axial trap frequency ω_z/2π = <!--v:omega_z-->301.24<!--/v--> kHz by a factor of about twenty, so the sidebands are not resolved. EIT cooling creates a resolved resonance on a broad transition through quantum interference between two excitation paths [2, 3]. It was first demonstrated with a trapped ion [4] and has since been applied to neutral atoms [5].

## 0.2 Model

The atom has two ground states |g₁⟩ and |g₂⟩ and an excited state |e⟩ that decays at the rate Γ. A probe field of Rabi frequency Ω_p drives |g₁⟩ → |e⟩, and a control field of Rabi frequency Ω_c drives |g₂⟩ → |e⟩. The two fields propagate in opposite directions along the axis z of the harmonic potential, the probe along −z and the control along +z. Only this geometry cools ([Sect. 0.5](MOTION.md#05-motional-coupling-and-why-the-fields-counter-propagate)). In the frame rotating at the two optical frequencies, the Hamiltonian is

```math
\begin{aligned}
\frac{H}{\hbar} = {} & (\Delta + \delta)|g_1\rangle\langle g_1| + \Delta|g_2\rangle\langle g_2| + \omega_z a^\dagger a \\
& + \frac{\Omega_p}{2}\left(|e\rangle\langle g_1|e^{-i\eta(a + a^\dagger)} + \mathrm{h.c.}\right) + \frac{\Omega_c}{2}\left(|e\rangle\langle g_2|e^{i\eta(a + a^\dagger)} + \mathrm{h.c.}\right), \qquad (0.1)
\end{aligned}
```

where Δ is the detuning of the control from |g₂⟩ → |e⟩, positive above resonance, δ is the two-photon detuning (the detuning of the probe minus that of the control), a is the annihilation operator of the motion, and η = k√(ħ/2mω_z) is the Lamb–Dicke parameter of one photon of wave number k along the axis, with m the mass of the atom. In the dressed-atom picture [6], the three states |g₁, N_p + 1, N_c⟩, |g₂, N_p, N_c + 1⟩ and |e, N_p, N_c⟩, with N_p and N_c photons in the probe and control modes, form a manifold, and Eq. (0.1) is the Hamiltonian within one manifold, while spontaneous emission couples adjacent manifolds. The state of atom and motion evolves under the master equation

```math
\dot\rho = -\frac{i}{\hbar}[H, \rho] + \Gamma\sum_{j=1,2} b_j \int_{-1}^{1} du \mathcal{N}(u) e^{-i\eta u(a + a^\dagger)}|g_j\rangle\langle e|\rho|e\rangle\langle g_j|e^{i\eta u(a + a^\dagger)} - \frac{\Gamma}{2}\left\{|e\rangle\langle e|, \rho\right\}, \qquad (0.2)
```

in which b₁ and b₂ are the branching ratios of the decay, and the emitted photon imparts the recoil ηu along the axis, with its projection u = cos ϑ distributed as 𝒩(u) by the dipole pattern of the transition.

**Field direction and polarization.** Inside a hollow-core fiber, light travels only along the fiber axis z, and the guided LP01 mode is close to a plane wave: its 1/e² radius w = 19 µm spans many wavelengths, so its polarization is transverse to z. The longitudinal field component is of order 1/(kw) ≈ 7 × 10⁻³ of the transverse one and vanishes on the axis by symmetry. The magnetic field that sets the quantization axis is applied along the same axis, with coils coaxial with the fiber. A polarization transverse to the quantization axis has only σ⁺ and σ⁻ components, so every beam drives Δm = ±1 transitions and none with Δm = 0 (π), and a circularly polarized beam drives σ⁺ or σ⁻ alone. This makes the clock Λ system of chapter 1 addressable: a σ⁺ probe from |1,−1⟩ and a σ⁻ control from |2,+1⟩ meet at |2′,0⟩. A field component transverse to the fiber tilts the quantization axis by an angle θ away from the beams. Along the field, each beam then acquires a π component of relative amplitude sin θ/√2 and a component of opposite circular polarization of relative amplitude sin²(θ/2), which open transitions out of the dark state. Chapter 6 models a transverse field and computes the effect of magnetic-field noise.

## References

1. D. Leibfried, R. Blatt, C. Monroe, and D. Wineland, Rev. Mod. Phys. **75**, 281 (2003).
2. G. Morigi, J. Eschner, and C. H. Keitel, Phys. Rev. Lett. **85**, 4458 (2000).
3. G. Morigi, Phys. Rev. A **67**, 033402 (2003).
4. C. F. Roos, D. Leibfried, A. Mundt, F. Schmidt-Kaler, J. Eschner, and R. Blatt, Phys. Rev. Lett. **85**, 5547 (2000).
5. E. Haller, J. Hudson, A. Kelly, D. A. Cotta, B. Peaudecerf, G. D. Bruce, and S. Kuhr, Nat. Phys. **11**, 738 (2015).
6. C. Cohen-Tannoudji, J. Dupont-Roc, and G. Grynberg, *Atom–Photon Interactions* (Wiley, New York, 1992).
