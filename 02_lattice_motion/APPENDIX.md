# Appendix 2. Axial motion in a lattice site

<!-- begin nav -->
[← 1. Three-level model](../01_three_level/README.md) · [2. Lattice-site motion](README.md) · [All chapters](../README.md#cooling-models-and-numerical-results) · [Index](../INDEX.md) · [3. D1 manifold →](../03_d1_manifold/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. Site spectrum](#a-site-spectrum) · [B. Diagonalization](#b-diagonalization) · [C. Search coordinates](#c-search-coordinates) · [References](#references)
<!-- end contents -->

This appendix specifies the axial-motion description that chapter 2 introduces and every later chapter uses ([`core/motion.py`](../core/motion.py)). The internal states, the fields and the master equation are those of chapter 1 and its [appendix](../01_three_level/APPENDIX.md).

## A. Site spectrum

Two counter-propagating beams of the same frequency and polarization form a standing wave. Its intensity is largest at the antinodes, where the red-detuned light traps the atoms. The potential measured from the bottom of one site is U sin²(k_t z) with k_t = 2π/λ_t and λ_t = 1064 nm. Near the bottom,

```math
U\sin^2(k_t z) = U k_t^2 z^2 - \frac{U k_t^4 z^4}{3} + O(z^6), \qquad (A1)
```

and the quadratic term gives the harmonic oscillator of chapter 1, with ω_z = k_t(2U/m)^{1/2}. With z = z₀(a + a†) and z₀ = (ħ/2mω_z)^{1/2}, the levels to first order in the quartic term are

```math
E_n = \hbar\omega_z n - \frac{E_r}{2}(n^2 + n), \qquad E_r = \frac{(\hbar k_t)^2}{2m}, \qquad (A2)
```

measured from the lowest, so that the red sideband of the level n lies at E_n − E_{n−1} = ħω_z − nE_r. The ratio of the depth to the recoil energy is U/E_r = <!--v:U_Er-->5517<!--/v-->. This ratio makes the tunneling between neighboring sites negligible for the lowest levels. The site is therefore treated alone, with the potential held at U beyond |k_t z| = π/2.

The spread of the red sidebands over the occupied levels is about nE_r for the level n. At a fixed temperature about k_BT/ħω_z levels are occupied. The spread of their red sidebands is therefore about k_BT E_r/ħω_z and falls as the inverse square root of the lattice power.

## B. Diagonalization

The Hamiltonian (2.1) is diagonalized in the lowest N_B = <!--v:NB-->240<!--/v--> states of the harmonic oscillator of frequency ω_z, through a discrete variable representation [1]. The position operator a + a† truncated to this basis is diagonalized, with eigenvalues x_j and eigenvectors w_j. Any function f of the position is represented by the matrix Σ_j f(x_j) w_j w_j†. This approximates the truncated operator f(a + a†), with an error that vanishes for states well inside the basis. The kinetic energy is −(ħω_z/4)(a − a†)², and the potential is U sin²(k_t z₀ x_j) on the grid. The grid of <!--v:NB-->240<!--/v--> states reaches beyond the edges of the site, |k_t z| = π/2.

The kept levels are the lowest levels below U whose energies agree within 1 Hz with those of a basis of <!--v:NB_larger-->360<!--/v--> states. Their number is N = <!--v:N-->46<!--/v-->. This number is close to the semiclassical count (4/π)U/ħω_z = <!--v:semi-->47.3<!--/v-->, which follows from the phase-space area of the site. The levels above it lie near the top, where the spectrum is dense and the states extend into the neighboring sites.

A photon has the projection u of its wave vector on the axis in units of the D1 wave number k. Its recoil is the operator e^{iηu(a + a†)}, and in the eigenbasis |n⟩ of the site its matrix elements are

```math
\langle n|e^{i\eta u(a + a^\dagger)}|n'\rangle = \sum_j e^{i\eta u x_j} \langle n|w_j\rangle\langle w_j|n'\rangle, \qquad (A3)
```

restricted to the N kept levels, and the probability carried above them counts as loss. The same grid reproduces the exact matrix elements of the recoil operator in the harmonic basis [2] to 10⁻¹⁰ ([`core/test_motion.py`](../core/test_motion.py)).

## C. Search coordinates

The three-level model has four settings. The first is the detuning Δ of the control. The second is the probe ratio Ω_p/Ω_c. The third is the two-photon detuning δ. The fourth is the common power, which sets Ω² = Ω_c² + Ω_p². The search uses log₁₀ Δ, log₁₀ r and δ. Its fourth coordinate is the offset ε of the narrow resonance from the red sideband of the harmonic oscillator, defined by

```math
\delta_+ = \frac{\sqrt{\Delta^2 + \Omega^2} - \Delta}{2} = \omega_z + \delta + \varepsilon, \qquad (A4)
```

which fixes Ω² once Δ, δ and ε are given. In these coordinates the narrow resonance moves only with ε and δ, and a change of Δ or r at fixed ε and δ keeps it on the same sideband. The search is a parallel compass search on the logarithm of ⟨n⟩ after 10 ms. At each iteration the eight points x ± s_i e_i are evaluated. The best replaces x if it lowers log ⟨n⟩ by more than 10⁻⁴. Otherwise all steps are halved. The iteration ends when each step is below its tolerance. The search begins at the optimum of chapter 1 for the initial temperature of 200/30 µK. For the initial temperatures of 100/15 and 400/60 µK it begins at the optimum for 200/30 µK with steps four times smaller.

## References

1. J. C. Light and T. Carrington, Adv. Chem. Phys. **114**, 263 (2000).
2. K. E. Cahill and R. J. Glauber, Phys. Rev. **177**, 1857 (1969).
