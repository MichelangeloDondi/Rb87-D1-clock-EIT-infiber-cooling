# 0. EIT cooling theory: the Λ system, its dark and dressed states

<!-- begin nav -->
[0. EIT cooling theory](../README.md) · [All chapters](../../README.md#the-refinements-chapter-by-chapter) · [Index](../../INDEX.md) · [1. Three-level model →](../../01_three_level/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [0.3 The Λ system](#03-the-λ-system) · [0.4 Dark and bright states, and the interference of two paths](#04-dark-and-bright-states-and-the-interference-of-two-paths) · [0.5 Dressed states and the Autler–Townes doublet](#05-dressed-states-and-the-autlertownes-doublet) · [0.6 The excitation spectrum and the Fano profile](#06-the-excitation-spectrum-and-the-fano-profile) · [References](#references)
<!-- end contents -->

## 0.3 The Λ system

The atom of EIT has two ground states, |g₁⟩ and |g₂⟩, and one excited state |e⟩ that decays at the rate Γ, into |g₁⟩ with the branching ratio b₁ and into |g₂⟩ with b₂. In the closed Λ system of chapters 0 to 2, b₁ + b₂ = 1. A weak probe of Rabi frequency Ω_p drives |g₁⟩ → |e⟩, and a strong control of Rabi frequency Ω_c drives |g₂⟩ → |e⟩. In ⁸⁷Rb the two ground states belong to the hyperfine levels F = 1 and F = 2, <!--v:hfs_GHz-->6.83<!--/v--> GHz apart, so that each field drives only its own transition. In the frame rotating at the two optical frequencies, each ground state stands at the detuning of its field, as |g⟩ does in Eq. (0.1):

```math
\frac{H_A}{\hbar} = (\Delta + \delta)|g_1\rangle\langle g_1| + \Delta|g_2\rangle\langle g_2| + \frac{\Omega_p}{2}\left(|e\rangle\langle g_1| + |g_1\rangle\langle e|\right) + \frac{\Omega_c}{2}\left(|e\rangle\langle g_2| + |g_2\rangle\langle e|\right), \qquad (0.4)
```

where Δ is the detuning of the control from |g₂⟩ → |e⟩, positive above resonance, and δ is the two-photon detuning, the detuning of the probe minus that of the control. At δ = 0 the frequency difference of the two fields equals that of the two ground states: the pair of fields is resonant with the Raman transition |g₁⟩ → |g₂⟩, and the two ground states are degenerate in this frame.

**Discussion.** Each field alone is a two-level drive of Sect. 0.2, detuned by Δ. What is new is that the two fields share the excited state, so that the atom can reach |e⟩ along two paths, and that at δ = 0 the two ground states are degenerate, so that any superposition of them is an eigenstate of the uncoupled Hamiltonian.

## 0.4 Dark and bright states, and the interference of two paths

A ground-state superposition c₁|g₁⟩ + c₂|g₂⟩ reaches |e⟩ along two paths, through the probe from |g₁⟩ and through the control from |g₂⟩, and the amplitudes of the two paths add:

```math
\frac{\langle e|H_A|\psi\rangle}{\hbar} = \frac{\Omega_p c_1}{2} + \frac{\Omega_c c_2}{2}. \qquad (0.5)
```

The light excites the atom with a probability proportional to the squared modulus of this sum, as a screen behind two slits receives the squared modulus of the sum of two waves. The sum vanishes for one superposition, the dark state, and is largest for the orthogonal one, the bright state:

```math
|D\rangle = \frac{\Omega_c|g_1\rangle - \Omega_p|g_2\rangle}{\Omega}, \qquad |B\rangle = \frac{\Omega_p|g_1\rangle + \Omega_c|g_2\rangle}{\Omega}, \qquad \Omega^2 = \Omega_c^2 + \Omega_p^2. \qquad (0.6)
```

In the dark state the two amplitudes of Eq. (0.5) are equal in modulus, Ω_pΩ_c/2Ω, and opposite in sign, and they cancel (Fig. 0.2a). This interference, and not an absence of light, makes the atom transparent: the probe and the control both act on it, and their actions cancel. In the basis of Eq. (0.6), at δ = 0, Eq. (0.4) reads

```math
\frac{H_A}{\hbar} = \Delta|D\rangle\langle D| + \Delta|B\rangle\langle B| + \frac{\Omega}{2}\left(|e\rangle\langle B| + |B\rangle\langle e|\right). \qquad (0.7)
```

The dark state is decoupled from the light and does not decay. The bright state and |e⟩ form a two-level atom of Rabi frequency Ω and detuning Δ, which is Eq. (0.1) with D = Δ. Spontaneous emission from |e⟩ populates both ground states, and an atom that falls into |D⟩ stays there: the atom is optically pumped into the dark state, an effect called coherent population trapping [1]. For a weak probe, Ω_p ≪ Ω_c, the dark state is nearly |g₁⟩, with the population (Ω_p/Ω)² in |g₂⟩, and the bright state is nearly |g₂⟩.

The relative sign of the two components of |D⟩ refers to the phases of the two fields at the position of the atom. A field of wave number k_j along the axis z has the phase k_j z there, so that the superposition dark at z = 0 is excited at the position z with the amplitude (Ω_pΩ_c/Ω)|sin[(k_p − k_c)z/2]| (Fig. 0.2b). For counter-propagating fields, |k_p − k_c| ≃ 2k with k = 2π/λ and λ = <!--v:wavelength-->795<!--/v--> nm, and a displacement by a small fraction of λ makes the dark state partly bright. For co-propagating fields, k_p − k_c is a fraction <!--v:co_fraction-->1.8 × 10⁻⁵<!--/v--> of k, and the dark state is the same over the whole extent of the motion.

![The two excitation paths of a ground-state superposition](../images/fig2_interference.png)

*__Fig. 0.2. The two excitation paths and their interference.__ (a) The amplitude of the path of the probe, Ω_pc₁/2, the real part of the amplitude of the path of the control, Ω_cc₂/2, and the modulus of their sum, Eq. (0.5), for the superposition with |c₁/c₂| = Ω_c/Ω_p and the relative phase Φ of c₂ and c₁, in units of Ω_pΩ_c/2Ω. The sum vanishes at Φ = π, the dark state, and is largest at Φ = 0, the bright state. (b) The amplitude with which the light excites the state dark at z = 0, against the position z of the atom along the axis in units of λ, for counter-propagating and co-propagating probe and control, in units of Ω_pΩ_c/Ω. The dotted line marks the harmonic length z₀ = <!--v:z0_nm-->13.9<!--/v--> nm of the axial motion in the lattice (Sect. 0.7).*

**Discussion.** The dark state is a property of the pair of fields, set by the ratio and the relative phase of their Rabi frequencies. The motion of the atom changes the relative phase, and with it the darkness, only when the fields counter-propagate. This is the coupling between the dark state and the motion on which the cooling rests ([Sect. 0.8](MOTION.md#08-the-coupling-of-the-dark-state-to-the-motion)).

## 0.5 Dressed states and the Autler–Townes doublet

The bright state and |e⟩ are the two-level atom of Eq. (0.1), and Eq. (0.2) gives their dressed states. With the mixing angle θ they read

```math
|+\rangle = \cos\theta|B\rangle + \sin\theta|e\rangle, \qquad |-\rangle = -\sin\theta|B\rangle + \cos\theta|e\rangle, \qquad (0.8)
```

```math
\tan 2\theta = \frac{\Omega}{\Delta}, \qquad 0 < \theta < \frac{\pi}{4} \ \text{for} \ \Delta > 0. \qquad (0.9)
```

For a blue detuning the narrow state |+⟩, mostly bright, lies above the dark state by the light shift of Sect. 0.2,

```math
\delta_+ = \frac{\sqrt{\Delta^2 + \Omega^2} - \Delta}{2} \simeq \frac{\Omega^2}{4\Delta}, \qquad (0.10)
```

and the broad state |−⟩, mostly excited, lies δ₊ below |e⟩. When the splitting √(Δ² + Ω²) of the dressed states is much larger than Γ, each of them decays at the rate set by its excited-state content [2],

```math
\gamma_+ = \Gamma\sin^2\theta = \frac{\Gamma}{2}\left(1 - \frac{\Delta}{\sqrt{\Delta^2 + \Omega^2}}\right) \simeq \Gamma\frac{\delta_+}{\Delta}, \qquad \gamma_- = \Gamma\cos^2\theta. \qquad (0.11)
```

The narrow state is the light-shifted ground state of Sect. 0.2: its shift and its width are those of Eqs. (0.2) and (0.3) far from resonance, and its width is smaller than Γ by the ratio of its light shift to the detuning (Fig. 0.3b).

Two limits frame this picture (Fig. 0.3a). On resonance, Δ = 0, the mixing angle is π/4, and the two dressed states are equal superpositions of |B⟩ and |e⟩, at ±Ω/2 from the dark state and each of width Γ/2. A weak probe from |g₁⟩ then finds two lines of equal strength split by Ω, the Autler–Townes doublet [5], with the dark resonance midway between them (Fig. 0.4a). Far from resonance, Δ ≫ Ω, the doublet becomes asymmetric: a broad line near the bare transition, of width close to Γ, and a narrow line near the two-photon resonance, of width γ₊ ≪ Γ (Fig. 0.4b).

![Energies and widths of the dressed states](../images/fig3_dressed_states.png)

*__Fig. 0.3. Energies and widths of the dressed states.__ (a) The energies of the narrow and the broad dressed state from the dark state, in units of Δ, against Ω/Δ. At large Ω they approach the Autler–Townes doublet ±Ω/2 around −Δ/2 (dotted), at small Ω the narrow state lies Ω²/4Δ above the dark state and the broad one as much below |e⟩. The vertical line marks the cooling condition at the settings of Table 0.1, Ω/Δ = <!--v:x_condition-->0.069<!--/v-->. (b) At Δ/2π = <!--v:Delta-->250<!--/v--> MHz, against the Rabi frequency: the light shift δ₊ of the narrow state, Eq. (0.10), with its limit Ω²/4Δ (dotted), and the widths γ₊ and γ₋ of the two dressed states, Eq. (0.11). The dashed line marks ω_z and the vertical line the cooling condition, Eq. (0.26).*

![Excitation spectra from the Autler–Townes doublet to the narrow resonance](../images/fig4_autler_townes.png)

*__Fig. 0.4. From the Autler–Townes doublet to the narrow resonance.__ The excitation rate of an atom in |g₁⟩ by a weak probe, Eq. (0.13), against the two-photon detuning, in units of S₀ = Ω_p²/Γ, with the control of Table 0.1, Ω_c/2π = <!--v:Omega_c-->17.36<!--/v--> MHz, and without the control (dotted). (a) On resonance, Δ = 0: two lines of height S₀ and width Γ/2 at δ = ±Ω_c/2, and the dark resonance between them. (b) At Δ/2π = <!--v:Delta-->250<!--/v--> MHz: the broad line near δ = −Δ and the narrow line at δ = δ₊.*

**Discussion.** EIT cooling works far from resonance, where the narrow line is the dressed ground state |g₂⟩ ≃ |B⟩: its position, δ₊ ≃ Ω²/4Δ, and its width, γ₊ ≃ Γδ₊/Δ, are both set by the control, so that the control places a resonance of width γ₊ ≪ Γ wherever it is needed. At the cooling condition of Table 0.1 the narrow line lies at δ₊ = ω_z and is <!--v:width-->6.91<!--/v--> kHz wide.

## 0.6 The excitation spectrum and the Fano profile

A weak probe excites an atom in |g₁⟩ while the control dresses |g₂⟩ and |e⟩. The excited state then propagates as

```math
G_\Omega(E) = \left[E + \frac{i\Gamma}{2} - \frac{\Omega^2/4}{E - \Delta}\right]^{-1}, \qquad (0.12)
```

with Ω = Ω_c. The first two terms of the bracket are those of |e⟩ alone, with its decay, and the third is the round trip that the control makes the atom take to |g₂⟩ and back ([Appendix B](APPENDIX.md#b-the-excitation-spectrum-of-the-λ-system)). G_Ω denotes the same propagator for a control of Rabi frequency Ω. The atom starts in |g₁⟩ with the energy E = Δ + δ, and to lowest order in Ω_p it is excited at the rate

```math
S(\delta) = -2\mathrm{Im}[A(\delta)] = \Gamma\left(\frac{\Omega_p}{2}\right)^2\left|G_{\Omega_c}(\Delta + \delta)\right|^2 = \frac{\Gamma\Omega_p^2}{4} \frac{\delta^2}{\left|(\Delta + \delta + i\Gamma/2) \delta - \Omega_c^2/4\right|^2}, \qquad (0.13)
```

where A(δ) = (Ω_p/2)²G_{Ω_c}(Δ + δ) is the amplitude of the probe, the quantity whose modulus and phase the Fano figures of every chapter show, in units of S₀/2.

**Two resonances, two amplitudes.** The propagator is exactly a sum over the two dressed states,

```math
G_\Omega(E) = \frac{r_+}{E - \lambda_+} + \frac{r_-}{E - \lambda_-}, \qquad r_\pm = \frac{\lambda_\pm - \Delta}{\lambda_\pm - \lambda_\mp}, \qquad (0.14)
```

where λ± are the complex eigenvalues of the non-Hermitian Hamiltonian of |g₂⟩ and |e⟩, with Δ and −iΓ/2 on its diagonal and Ω/2 off it. To lowest order in the widths, λ₊ = Δ + δ₊ − iγ₊/2, λ₋ = −δ₊ − iγ₋/2, r₊ = sin²θ and r₋ = cos²θ. Each term is the amplitude of one dressed state, a resonance of complex energy λ and strength r, and the probe adds the two amplitudes before the rate is taken (Fig. 0.5a).

**Where the profile vanishes.** At two-photon resonance, E = Δ, the two terms of Eq. (0.14) are

```math
\frac{r_+}{\Delta - \lambda_+} = -\frac{1}{\lambda_+ - \lambda_-}, \qquad \frac{r_-}{\Delta - \lambda_-} = +\frac{1}{\lambda_+ - \lambda_-}, \qquad (0.15)
```

equal in modulus and opposite in sign, exactly, whatever Ω, Δ and Γ, so that the spectrum vanishes at δ = 0. This is the dark state of Sect. 0.4, seen from the probe: an atom in |g₁⟩ at δ = 0 is driven into |D⟩, which the light does not excite.

**Why the profile is asymmetric.** The phase of each amplitude turns by π as the probe crosses its resonance, as the phase of a driven oscillator does (Fig. 0.5b). Between the broad and the narrow resonance, the probe lies above the first and below the second, so that the two amplitudes have opposite phases and interfere destructively, and they cancel where their moduli are equal, at δ = 0. Above the narrow resonance both phases have turned, the amplitudes add, and the absorption is enhanced. A zero on one side of a narrow resonance and an enhancement on the other is the profile that Fano derived for a discrete state coupled to a continuum [3], and dark resonances show it [4].

**Where it peaks.** Near the narrow resonance, |δ| ≪ Δ, Eq. (0.13) takes the form ([Appendix B](APPENDIX.md#b-the-excitation-spectrum-of-the-λ-system))

```math
S(\delta) \simeq S_0\left(\frac{\delta}{\delta_+}\right)^2\frac{1}{1 + 4(\delta - \delta_+)^2/\gamma_+^2}, \qquad S_0 = \frac{\Omega_p^2}{\Gamma}: \qquad (0.16)
```

the Lorentzian of the narrow resonance, of height S₀ and full width γ₊ at δ = δ₊, times the interference factor (δ/δ₊)², which vanishes at the dark resonance. The narrow peak is as high as the bare transition probed on resonance, S₀ of Sect. 0.2, but only γ₊ wide, and it lies δ₊ above the zero: both are set by the control. The ratio 2δ₊/γ₊ ≃ 2Δ/Γ, <!--v:asymmetry-->87<!--/v--> at the settings of Table 0.1, is the asymmetry parameter of Fano's profile. Far below the narrow resonance, the factor (δ/δ₊)² and the Lorentzian together tend to S₀γ₊²/4δ₊² ≃ S₀(Γ/2Δ)², the wing of the broad resonance (Fig. 0.5c).

![The Fano profile of the dark resonance](../images/fig5_fano.png)

*__Fig. 0.5. The Fano profile, built from its two resonances.__ At the settings of Table 0.1, against the two-photon detuning. (a) The modulus of the amplitude of each dressed state, (Ω_p/2)²r±/(Δ + δ − λ±) of Eq. (0.14), and of their sum A, in units of S₀/2. (b) Their phases, those of the response −A, which turn from 0 to π across each resonance. (c) The excitation rate S(δ), Eq. (0.13), and its form near the narrow resonance, Eq. (0.16), with its values at the red sideband (▼), δ = +ω_z, where the motion samples it to cool, and at the blue sideband (▲), δ = −ω_z, where it samples it to heat (Sect. 0.10). The vertical lines mark δ = −ω_z, 0 and +ω_z.*

**Discussion.** The spectrum of Eq. (0.13) is all that the probe can do to an atom held still: nothing at δ = 0, the full strength S₀ of the transition within γ₊ of δ₊, and the weak wing S₀(Γ/2Δ)² elsewhere. At the settings of Table 0.1 the spectrum at δ₊ = +ω_z is <!--v:red-->1.000<!--/v--> S₀, and at −ω_z it is <!--v:blue-->3.31 × 10⁻⁵<!--/v--> S₀. [Section 0.10](RATES.md#010-cooling-and-heating-rates) shows that the motion samples the spectrum exactly at these two points. The chapters on the D1 line compute the same profile for the full atom, with more resonances, and draw it in the representation of Fig. 0.5 ([Sect. 0.28](TWO_PATHS.md#028-reading-the-fano-figures-of-chapters-6-and-7)).

## References

1. M. Fleischhauer, A. Imamoglu, and J. P. Marangos, Rev. Mod. Phys. **77**, 633 (2005).
2. C. Cohen-Tannoudji, J. Dupont-Roc, and G. Grynberg, *Atom–Photon Interactions* (Wiley, New York, 1992).
3. U. Fano, Phys. Rev. **124**, 1866 (1961).
4. B. Lounis and C. Cohen-Tannoudji, J. Phys. II France **2**, 579 (1992).
5. S. H. Autler and C. H. Townes, Phys. Rev. **100**, 703 (1955).
