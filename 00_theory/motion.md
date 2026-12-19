# The motion and its sidebands

<!-- begin nav -->
[← Dark and dressed states of the Λ system](dark_states.md) · [0. EIT cooling theory](README.md) · [All chapters](../README.md#chapters) · [Index](../INDEX.md) · [Cooling rates, limit and dynamics →](cooling_rates.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [0.7 The trapped atom and its motional sidebands](#07-the-trapped-atom-and-its-motional-sidebands) · [0.8 The coupling of the dark state to the motion](#08-the-coupling-of-the-dark-state-to-the-motion) · [0.9 Axial selectivity of the cooling force](#09-axial-selectivity-of-the-cooling-force) · [References](#references)
<!-- end contents -->

## 0.7 The trapped atom and its motional sidebands

The lattice confines the atom along the fiber axis z in a potential that is harmonic near its minimum. The potential has the frequency ω_z and the levels |n⟩ of energy nħω_z. The annihilation operator is a. The harmonic length z₀ = (ħ/2mω_z)^{1/2} is the rms extent of the ground level, with m the mass of the atom. A photon of wave number k absorbed or emitted along the axis multiplies the motional state by e^{±ikz} = e^{±iη(a + a†)}. Here η = kz₀ is the Lamb–Dicke parameter. The factor connects |n⟩ to every |n′⟩. The square η² is the ratio of the recoil energy ħ²k²/2m of one photon to ħω_z. For one photon of wavelength λ = <!--v:wavelength-->795<!--/v--> nm in the lattice of this study, η = <!--v:eta-->0.110<!--/v-->. In the Lamb–Dicke regime (η²(2n + 1) ≪ 1) the atom is confined to a small fraction of the wavelength. The table gives what a photon then does to n.

| transition | change of n | probability |
|---|---|---|
| carrier | none | most events |
| red sideband | n → n − 1 | of order η²n |
| blue sideband | n → n + 1 | of order η²(n + 1) |

Changes by two or more quanta are of higher order in η [1, 2].

With the motion, the Hamiltonian of the Λ system in the frame of Eq. (0.4) becomes

```math
\begin{aligned}
\frac{H}{\hbar} = {} & (\Delta + \delta)|g_1\rangle\langle g_1| + \Delta|g_2\rangle\langle g_2| + \omega_z a^\dagger a \\
& + \frac{\Omega_p}{2}\left(|e\rangle\langle g_1|e^{-i\eta(a + a^\dagger)} + \mathrm{h.c.}\right) + \frac{\Omega_c}{2}\left(|e\rangle\langle g_2|e^{i\eta(a + a^\dagger)} + \mathrm{h.c.}\right), \qquad (0.17)
\end{aligned}
```

for a probe along −z and a control along +z. In the dressed-atom picture [3] the three states |g₁, N_p + 1, N_c⟩, |g₂, N_p, N_c + 1⟩ and |e, N_p, N_c⟩ form a manifold. Here N_p and N_c are the numbers of photons in the probe and control modes. Eq. (0.17) is the Hamiltonian within one manifold, while spontaneous emission couples adjacent manifolds. The state of atom and motion evolves under the master equation

```math
\dot\rho = -\frac{i}{\hbar}[H, \rho] + \Gamma\sum_{j=1,2} b_j \int_{-1}^{1} du \mathcal{N}(u) e^{-i\eta u(a + a^\dagger)}|g_j\rangle\langle e|\rho|e\rangle\langle g_j|e^{i\eta u(a + a^\dagger)} - \frac{\Gamma}{2}\left\{|e\rangle\langle e|, \rho\right\}, \qquad (0.18)
```

in which the emitted photon imparts the recoil ηu along the axis. Its projection u = cos ϑ on the axis is distributed as 𝒩(u) by the dipole pattern of the transition. Chapter 1 solves Eq. (0.18) as it stands. This chapter expands it in η.

**Where the sidebands lie in the spectrum.** A transition from |D, n⟩ to an excited state with n − 1 quanta releases the motional energy ħω_z, which adds to the energy that the light brings. An atom in the dark state at δ = 0 is therefore excited on its red sideband as an atom at rest would be at δ = +ω_z. On its blue sideband it is excited as at δ = −ω_z. The motion samples the spectrum of Eq. (0.13) at δ = ±ω_z (Fig. 0.5c). The sideband that removes a quantum is called red after the two-level atom, whose drive must be tuned below the transition to reach it. In the spectrum of the Λ system it lies above the dark resonance, on the side of the narrow resonance for Δ > 0.

**Discussion.** The axial trap frequency ω_z/2π = <!--v:omega_z-->301.24<!--/v--> kHz is <!--v:Gamma_over_wz-->19<!--/v--> times smaller than Γ/2π, so the bare transition cannot tell the carrier from the sidebands. The narrow resonance of Sect. 0.5 can. At the settings of Table 0.1 it is <!--v:width-->6.91<!--/v--> kHz wide.

## 0.8 The coupling of the dark state to the motion

The light acts on the motion through the momentum that it transfers to the atom. In the two-photon transition between the ground states the atom absorbs a probe photon and then emits a control photon by stimulated emission. The momentum transferred is ħ(k_p − k_c). It is 2ħk for counter-propagating fields and almost zero for co-propagating ones. It decides whether the light cools. EIT itself does not need it, since co-propagating fields make the atom just as transparent. Cooling needs a dark state that changes with the position of the atom. Only counter-propagating fields give it (Fig. 0.2b).

The dark state |D⟩ of Eq. (0.6) is defined with the phases of the fields at z = 0. It couples to |e⟩ through the two terms of Eq. (0.17) that carry the motion. Its two paths now carry the phase factors of the two fields. Their sum is exactly

```math
\frac{\langle e, n'|H|D, n\rangle}{\hbar} = \frac{\Omega_p\Omega_c}{2\Omega}\langle n'|e^{-i\eta(a + a^\dagger)} - e^{i\eta(a + a^\dagger)}|n\rangle = -i\frac{\Omega_p\Omega_c}{\Omega}\langle n'|\sin[\eta(a + a^\dagger)]|n\rangle. \qquad (0.19)
```

The operator sin[η(a + a†)] is odd in the position, and the harmonic levels alternate in parity. Eq. (0.19) therefore vanishes whenever n′ − n is even. The dark state has no carrier at any order in η, and its sidebands change n by an odd number of quanta (Fig. 0.6a). In the Lamb–Dicke regime sin[η(a + a†)] ≃ η(a + a†). The motion then couples |D, n⟩ to |e, n − 1⟩ and |e, n + 1⟩ with the amplitudes √n V and √(n + 1) V, where

```math
V^2 = \frac{(2\eta)^2\Omega_p^2\Omega_c^2}{4\Omega^2}. \qquad (0.20)
```

The two paths contribute equally, which doubles the Lamb–Dicke parameter. The effective Lamb–Dicke parameter of the dark state is 2η = <!--v:eta2-->0.220<!--/v-->, and the expansion requires (2η)²(2⟨n⟩ + 1) ≪ 1. Written as an operator on the motion, the coupling to first order in η is

```math
\frac{H_1}{\hbar} = (a + a^\dagger) F, \qquad F = -\frac{i\eta\Omega_p}{2}|e\rangle\langle g_1| + \frac{i\eta\Omega_c}{2}|e\rangle\langle g_2| + \mathrm{h.c.}, \qquad (0.21)
```

and F|D⟩ = −i(2ηΩ_pΩ_c/2Ω)|e⟩. The two terms of F add when F acts on the dark state, whereas at zeroth order in η they cancel.

**Co-propagating fields do not cool.** If the probe and the control propagated in the same direction, k_p − k_c would be only the difference of their wave numbers. This is a fraction <!--v:co_fraction-->1.8 × 10⁻⁵<!--/v--> of k. It is the ratio of the ground hyperfine splitting (<!--v:hfs_GHz-->6.83<!--/v--> GHz) to the optical frequency (<!--v:optical_THz-->377<!--/v--> THz). The effective Lamb–Dicke parameter (2η for counter-propagating fields) would fall by half this fraction. The cooling rate scales with its square and would fall by <!--v:co_factor-->8.2 × 10⁻¹¹<!--/v-->. At the settings of [Table 0.1](README.md) it would fall from W = <!--v:W_counter-->3.6 × 10³<!--/v--> s⁻¹ to <!--v:W_co-->2.9 × 10⁻⁷<!--/v--> s⁻¹, a time constant of <!--v:co_days-->39<!--/v--> days. The dark state would be the same at every position of the atom. The light could no longer remove motional quanta through it. A perfect three-level atom would sit in this dark state and keep its motional state. A real atom scatters some light out of it, through its other levels and the off-resonant tones. Each scattered photon kicks the atom, so the motion only heats. The master equation of the three-level atom with its axial motion (Eq. (0.18) and the model of chapter 1) confirms the first at the settings of Table 0.1 (Fig. 0.6b). In 10 ms ⟨n⟩ falls from <!--v:dir_start-->1.62<!--/v--> to <!--v:dir_counter-->1.2 × 10⁻⁴<!--/v--> with counter-propagating fields. It stays at <!--v:dir_co-->1.62<!--/v--> with co-propagating ones. In a hollow-core fiber the two beams can only be co- or counter-propagating, and only the counter-propagating configuration cools.

![The coupling of the dark state to the motion](images/fig6_motion.png)

*__Fig. 0.6. The coupling of the dark state to the motion.__ (a) The squared modulus of the coupling of |D, n⟩ to |e, n′⟩ against the axial level n, Eq. (0.19). The unit is (Ω_pΩ_c/2Ω)², and the recoil operator is exact with η = <!--v:eta-->0.110<!--/v-->. The first sidebands (n′ = n ∓ 1) are compared with their lowest order in η: (2η)²n and (2η)²(n + 1). The third sidebands are n′ = n ∓ 3. The carrier (n′ = n) vanishes exactly. (b) ⟨n⟩ against time from the default initial temperature. The curves are from the master equation of chapter 1 at the settings of Table 0.1, with the probe and the control counter-propagating and co-propagating.*

**Discussion.** The dark state is dark only for an atom at rest at its reference position. The motion makes it bright on the motional sidebands and nowhere else, through the momentum 2ħk of the two-photon transition. Every transition out of it therefore changes the motional state. The narrow resonance decides in which direction (Sect. 0.10). The parity argument holds for any trap symmetric under z → −z, the lattice site of chapter 2 included.

## 0.9 Axial selectivity of the cooling force

The lattice confines the atom along the axis within a fraction of its <!--v:period-->532<!--/v--> nm period. Across the fiber the confinement is only the intensity profile of the guided mode. This gives the radial trap frequency ω_r/2π = <!--v:omega_r-->3.3<!--/v--> kHz, <!--v:ratio_r-->91<!--/v--> times lower than ω_z. The cladding of a hollow-core fiber does not admit beams crossing the fiber. Such beams would still not cool this motion, for two reasons. First, the radial motion is far from the Lamb–Dicke regime. The table gives the numbers.

| quantity | value |
|---|---|
| η_r = η√(ω_z/ω_r) | <!--v:eta_r-->1.05<!--/v--> |
| ⟨n_r⟩ at <!--v:T_r-->200<!--/v--> µK | <!--v:n_r-->1252<!--/v--> quanta on average |
| η_r²(2⟨n_r⟩ + 1) | <!--v:ld_r-->2737<!--/v--> |

The atom moves over many wavelengths. Each photon changes n_r by about η_r² ≈ 1 quantum on average. The spread is broad, and no single sideband is excited. Second, the sidebands are not resolved. They lie ω_r from the carrier, closer than the width of the narrow resonance. This width is γ₊/2π = <!--v:width-->6.91<!--/v--> kHz at the settings of Table 0.1 and wider at the optima of the later chapters. The narrow resonance therefore cannot favor the red sideband.

**Discussion.** In the scheme of this study the radial motion keeps the temperature that the molasses gives it, and the scattered photons heat it. Chapters 9 and 10 compute both effects.

## References

1. D. Leibfried, R. Blatt, C. Monroe, and D. Wineland, Rev. Mod. Phys. **75**, 281 (2003).
2. J. Eschner, G. Morigi, F. Schmidt-Kaler, and R. Blatt, J. Opt. Soc. Am. B **20**, 1003 (2003).
3. C. Cohen-Tannoudji, J. Dupont-Roc, and G. Grynberg, *Atom–Photon Interactions* (Wiley, New York, 1992).
