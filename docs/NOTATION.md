# Conventions and notation

[← README](../README.md) · [Start here](../START_HERE.md) · [Theory](../theory/README.md) · [Index](INDEX.md)

This page collects the conventions of the pages and of the code, and the symbols that more than one chapter uses.

![The level scheme of chapter 7 at its optimum](../chapters/07_f1_interference/images/fig1_scheme.png)

*__Fig. 1. A level scheme,__ here that of [chapter 7](../chapters/07_f1_interference/README.md). Each tone is an arrow of its color, the same in every chapter, with a width proportional to its Rabi frequency. It is solid when the tone travels forward and dashed when it travels backward. The dark state of each Λ system is shaded in its color. The populations after 10 ms stand above the sublevels, and the panels at the right enlarge each hyperfine level on a megahertz scale.*

## Conventions

### Initial state

Every atom starts in |F = 1, m_F = −1⟩, as after a complete optical pumping. Its axial levels follow a Boltzmann distribution over the bound levels. The default initial temperature is 200/30 µK (radial/axial). Chapters 1 to 7 also optimize for 100/15 and 400/60 µK.

### Trapped atoms

⟨n⟩ is the mean axial occupation after 10 ms of the atoms still bound in their site. A recoil above the bound levels removes an atom. Up to chapter 7 every atom sits on the fiber axis, where ω_z/2π ≈ <!--v:start_wz-->301<!--/v--> kHz. From chapter 8 the atoms fill the core.

### Comparison of chapters

Each chapter reports ⟨n⟩ at the optimum of the previous chapter in the refined model, and at its own optimum.

### Heating

The photons of the cooling light heat the motion. The model has no technical heating, and [the noise of the lattice](../chapters/15_raman_thermometry/APPENDIX.md#a-lattice-noise-and-parametric-heating) gives the levels below which this holds.

### Atomic structure

Every sublevel energy and dipole matrix element comes from the full diagonalization of the hyperfine, Zeeman and Stark terms ([`core/structure.py`](../core/structure.py)). A chapter that omits a term sets its field to zero.

### Frame and signs

Hamiltonians are written in the frame rotating with the control and the probe. Detunings are positive above resonance (blue). The field B_z is the signed component along the fiber axis z, and sublevels and polarizations are labeled about +z. The control is σ⁻ along +z and the probe σ⁺ along −z ([Design choices](DESIGN.md#laboratory-frame-and-notation)).

### Units and numbers

The code uses rad/µs and µs. Pages and figures quote frequencies as ω/2π. Equations, figures and tables are numbered by chapter, with T for the theory and V for a validation.

## Symbols

| symbol | meaning |
|---|---|
| \|g₁⟩, \|g₂⟩, \|e⟩ | the clock states \|F = 1, m_F = −1⟩ and \|F = 2, m_F = +1⟩, and the excited state \|F′ = 2, m_F′ = 0⟩ |
| Γ | natural linewidth of 5P₁/₂, Γ/2π = <!--v:gamma_d1-->5.75<!--/v--> MHz |
| Ω_c, Ω_p, Ω | Rabi frequencies of the control (on \|g₂⟩ → \|e⟩) and of the probe (on \|g₁⟩ → \|e⟩), and Ω² = Ω_c² + Ω_p² |
| Ω_p/Ω_c | probe ratio |
| Δ | detuning of the control from \|g₂⟩ → \|e⟩, positive above resonance |
| D | detuning of a tone from a transition, positive above resonance: of the two-level atom in the theory, and from chapter 3 on of any transition outside the Λ system |
| s | saturation parameter 2Ω²/(Γ² + 4D²) of a transition of Rabi frequency Ω and detuning D, in the tables of the level schemes |
| δ | two-photon detuning: the detuning of the probe minus that of the control |
| Ω²/[4ω_z(Δ + ω_z)] | light-shift ratio, equal to 1 where the light shift δ₊ of the narrow dressed state equals ω_z. A ratio of 1 places the narrow resonance on the red sideband in the closed forms |
| ε | offset of the narrow resonance from the red sideband of the harmonic oscillator, δ₊ = ω_z + δ + ε |
| δ_eff | two-photon detuning between the light-shifted clock states, from chapter 3 on |
| ω_z | axial trap frequency |
| z₀ | harmonic length (ħ/2mω_z)^{1/2} of the axial motion |
| k, ω_R | wave number of a 795 nm photon, and its recoil frequency ħk²/2m |
| η | Lamb–Dicke parameter kz₀ of one 795 nm photon along the fiber axis |
| a, a† | annihilation and creation operators of the axial motion |
| ⟨n⟩ | mean axial occupation |
| N | number of axial levels retained |
| δ₊, γ₊ | light shift and width of the narrow dressed state |
| G_Ω(E) | propagator of the excited state dressed by a control of Rabi frequency Ω, theory |
| S(δ), S₀ | excitation rate of an atom in \|g₁⟩ by a weak probe, and its peak S₀ = Ω_p²/Γ without the control |
| ν | offset of the probe frequency from its value at the optimum, in the Fano profile of each chapter |
| A₋, A₊, W | cooling and heating rates of the closed forms, and the relaxation rate W = A₋ − A₊ |
| b₁, b₂ | branching ratios of the decay of \|e⟩ into \|g₁⟩ and \|g₂⟩ in the three-level model |
| N_p, N_c | photon numbers of the probe and control modes in the dressed-atom picture, theory |
| u, ϑ, 𝒩(u) | projection u = cos ϑ of the direction of an emitted photon on the fiber axis, and its distribution |
| ζ | direction of propagation of a tone along the fiber axis, ±1 |
| U | ground-state depth of the lattice at an antinode on the axis |
| r, p(r) | distance from the fiber axis, and the LP01 intensity profile p(r) = J₀²(j₀₁r/a_c) relative to the axis, with a_c the radius at which it vanishes |
| a_c, w | radius of the LP01 profile, and its 1/e² intensity radius |
| k_t, E_r | wave number of the lattice light, and the recoil energy (ħk_t)²/2m of one lattice photon |
| m | mass of ⁸⁷Rb |
| f_EOM, β | modulation frequency and modulation index of the electro-optic modulator |
| f_A | frequency shift of the backward beam by the acousto-optic modulator |
| R | power of the backward beam at the atoms relative to that of the forward beam |
| J_n | Bessel function of the first kind of order n |
| X, ε in Eqs. (14.1) and (24.3) | extinction ratio of a beam in decibels, and the share 10^{−X/10} of its power in the opposite circular polarization |
| x₀₂, M | share of the light in the LP₀₂ mode, and mean number of other atoms in the site of an atom |
| c_R, n₀, n_ε, n₀₂, n_M | exponent and coefficients of the empirical formula for a measured apparatus, Eq. (24.3) |
| S_i | first-order Sobol index of the property i, its part in the variance of ln⟨n⟩, Eq. (24.5) |
