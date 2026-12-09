# 2. Lattice-site motion: model and parameters

<!-- begin nav -->
[← 1. Three-level model](../../01_three_level/README.md) · [2. Lattice-site motion](../README.md) · [All chapters](../../README.md#the-refinements-chapter-by-chapter) · [Index](../../INDEX.md) · [3. D1 manifold →](../../03_d1_manifold/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [Model](#model) · [Parameters](#parameters)
<!-- end contents -->

## Model

The internal states, the fields and the master equation are those of chapter 1 ([model](../../01_three_level/details/MODEL.md#model)). Only the axial motion changes. Its Hamiltonian describes one lattice site,

```math
H_z = \frac{p_z^2}{2m} + U\sin^2(k_t z), \qquad |k_t z| \le \frac{\pi}{2}, \qquad (2.1)
```

with p_z the axial momentum, the depth U/h = <!--v:U-->11.19<!--/v--> MHz, the wave number k_t = 2π/λ_t of the lattice light and the potential held at U beyond the edges of the site. Its eigenstates |n⟩, with energies E_n measured from the lowest, are computed by diagonalization in a basis of harmonic-oscillator states ([Appendix A](APPENDIX.md#a-site-spectrum)). The model keeps the N = <!--v:N_lattice-->46<!--/v--> lowest levels, which lie below U and are converged in the basis. A recoil into higher levels, which lie close to the top of the site and tunnel to its neighbors, counts as loss. The recoil e^{iη(a + a†)} of every photon, with η the Lamb–Dicke parameter of chapter 1 and a + a† = z/z₀ the position in units of z₀ = (ħ/2mω_z)^{1/2}, is evaluated in the eigenbasis of the site ([Appendix B](APPENDIX.md#b-diagonalization)). Here a and a† are the ladder operators of the harmonic oscillator of chapter 1, which serve as a basis, not those of the site. Every atom is initially in |g₁⟩ = |F = 1, m_F = −1⟩, with a thermal distribution over the kept levels, P_n ∝ exp(−E_n/k_BT). Because the levels lie below those of the harmonic oscillator, its mean at 30 µK, ⟨n⟩ = <!--v:nstart-->1.680<!--/v-->, exceeds the <!--v:nstart_prev-->1.615<!--/v--> of chapter 1.

The search runs in four coordinates ([Appendix C](APPENDIX.md#c-search-coordinates)): the detuning Δ, the probe ratio Ω_p/Ω_c, the two-photon detuning δ, and the offset ε of the narrow resonance from the red sideband of the harmonic oscillator, δ₊ = ω_z + δ + ε, which fixes the common power.

## Parameters

<!-- begin parameters -->
| quantity | value | in this chapter |
|---|---|---|
| axial motion, lattice site | bound states of the site U sin²(k_t z) of the standing wave | 46 levels kept, and a recoil above them is loss |
| initial internal state and initial temperature, radial/axial, in the lattice site | all atoms in \|1,−1⟩, every other sublevel empty. Default 200/30 µK (⟨n⟩ = 1.680), colder 100/15 µK (⟨n⟩ = 0.632), hotter 400/60 µK (⟨n⟩ = 3.969) | the internal state is that of a complete optical pumping, which the model assumes. The axial temperature sets the thermal distribution over the bound levels of the site, and the radial temperature acts from chapter 8 |
<!-- end parameters -->

*Table 2.2. The parameters that this chapter adds or changes. Every other parameter keeps its value from the previous chapters, beginning with [Table 1.2](../../01_three_level/details/MODEL.md#parameters).*
