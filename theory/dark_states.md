# Theory: Dark and dressed states of the Λ system

<!-- begin nav -->
[← Motivation and the two-level atom](two_level_atom.md) · [Theory](README.md) · [All chapters](../README.md#chapters) · [Index](../docs/INDEX.md) · [The motion and its sidebands →](motion.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [T.3 The Λ system](#t3-the-λ-system) · [T.4 Dark and bright states, and the interference of two paths](#t4-dark-and-bright-states-and-the-interference-of-two-paths) · [T.5 Dressed states and the Autler–Townes doublet](#t5-dressed-states-and-the-autlertownes-doublet) · [T.6 The excitation spectrum and the Fano profile](#t6-the-excitation-spectrum-and-the-fano-profile) · [References](#references)
<!-- end contents -->

## T.3 The Λ system

The atom of EIT has two ground states, |g₁⟩ and |g₂⟩. Its excited state |e⟩ decays at the rate Γ. The branching ratio is b₁ into |g₁⟩ and b₂ into |g₂⟩. In the closed Λ system of the theory and of chapters 1 and 2, b₁ + b₂ = 1. A weak probe of Rabi frequency Ω_p drives |g₁⟩ → |e⟩. A strong control of Rabi frequency Ω_c drives |g₂⟩ → |e⟩. In ⁸⁷Rb the two ground states belong to the hyperfine levels F = 1 and F = 2. They are <!--v:hfs_GHz-->6.83<!--/v--> GHz apart, so each field drives only its own transition. In the frame rotating at the two optical frequencies each ground state stands at the detuning of its field, as |g⟩ does in Eq. (T.1):

```math
\frac{H_A}{\hbar} = (\Delta + \delta)|g_1\rangle\langle g_1| + \Delta|g_2\rangle\langle g_2| + \frac{\Omega_p}{2}\left(|e\rangle\langle g_1| + |g_1\rangle\langle e|\right) + \frac{\Omega_c}{2}\left(|e\rangle\langle g_2| + |g_2\rangle\langle e|\right), \qquad (T.4)
```

where Δ is the detuning of the control from |g₂⟩ → |e⟩, positive above resonance. The two-photon detuning δ is the detuning of the probe minus that of the control. At δ = 0 the frequency difference of the two fields equals that of the two ground states. The pair of fields is then resonant with the Raman transition |g₁⟩ → |g₂⟩, and the two ground states are degenerate in this frame.

**Discussion.** Each field alone is a two-level drive of Sect. T.2, detuned by Δ. Two things are new. The two fields share the excited state, so the atom can reach |e⟩ along two paths. At δ = 0 the two ground states are degenerate, so any superposition of them is an eigenstate of the uncoupled Hamiltonian.

## T.4 Dark and bright states, and the interference of two paths

A ground-state superposition c₁|g₁⟩ + c₂|g₂⟩ reaches |e⟩ along two paths. One path is through the probe from |g₁⟩ and the other through the control from |g₂⟩. The amplitudes of the two paths add:

```math
\frac{\langle e|H_A|\psi\rangle}{\hbar} = \frac{\Omega_p c_1}{2} + \frac{\Omega_c c_2}{2}. \qquad (T.5)
```

The light excites the atom with a probability proportional to the squared modulus of this sum. A screen behind two slits receives the squared modulus of the sum of two waves in the same way. The sum vanishes for one superposition, the dark state. It is largest for the orthogonal one, the bright state:

```math
|D\rangle = \frac{\Omega_c|g_1\rangle - \Omega_p|g_2\rangle}{\Omega}, \qquad |B\rangle = \frac{\Omega_p|g_1\rangle + \Omega_c|g_2\rangle}{\Omega}, \qquad \Omega^2 = \Omega_c^2 + \Omega_p^2. \qquad (T.6)
```

In the dark state the two amplitudes of Eq. (T.5) are equal in modulus, Ω_pΩ_c/2Ω. They are opposite in sign and cancel (Fig. T.2a). Interference makes the atom transparent. The probe and the control both act on it, and their actions cancel. In the basis of Eq. (T.6) at δ = 0, Eq. (T.4) reads

```math
\frac{H_A}{\hbar} = \Delta|D\rangle\langle D| + \Delta|B\rangle\langle B| + \frac{\Omega}{2}\left(|e\rangle\langle B| + |B\rangle\langle e|\right). \qquad (T.7)
```

The dark state is decoupled from the light and does not decay. The bright state and |e⟩ form a two-level atom of Rabi frequency Ω and detuning Δ, which is Eq. (T.1) with D = Δ. Spontaneous emission from |e⟩ populates both ground states. An atom that falls into |D⟩ stays there. The atom is optically pumped into the dark state, an effect called coherent population trapping [1]. For a weak probe (Ω_p ≪ Ω_c) the dark state is nearly |g₁⟩, with the population (Ω_p/Ω)² in |g₂⟩. The bright state is nearly |g₂⟩.

The relative sign of the two components of |D⟩ refers to the phases of the two fields at the position of the atom. A field of wave number k_j along the axis z has the phase k_j z there. The superposition dark at z = 0 is therefore excited at the position z with the amplitude (Ω_pΩ_c/Ω)|sin[(k_p − k_c)z/2]| (Fig. T.2b). For counter-propagating fields |k_p − k_c| ≃ 2k, with k = 2π/λ and λ = <!--v:wavelength-->795<!--/v--> nm. A displacement by a small fraction of λ then makes the dark state partly bright. For co-propagating fields k_p − k_c is a fraction <!--v:co_fraction-->1.8 × 10⁻⁵<!--/v--> of k. The dark state is then the same over the whole extent of the motion.

![The two excitation paths of a ground-state superposition](images/fig2_interference.png)

*__Fig. T.2. The two excitation paths and their interference.__ (a) The amplitudes of the two paths and the modulus of their sum, Eq. (T.5). The path of the probe has the amplitude Ω_pc₁/2. The path of the control has the real part Ω_cc₂/2. The superposition has |c₁/c₂| = Ω_c/Ω_p and the relative phase Φ of c₂ and c₁. The unit is Ω_pΩ_c/2Ω. The sum vanishes at Φ = π, the dark state. It is largest at Φ = 0, the bright state. (b) The amplitude with which the light excites the state dark at z = 0, against the position z of the atom along the axis in units of λ. The probe and the control are counter-propagating or co-propagating. The unit is Ω_pΩ_c/Ω. The dotted line marks the harmonic length z₀ = <!--v:z0_nm-->13.9<!--/v--> nm of the axial motion in the lattice (Sect. T.7).*

**Discussion.** The dark state is a property of the pair of fields. It is set by the ratio and the relative phase of their Rabi frequencies. Only when the fields counter-propagate does the motion of the atom change the relative phase, and with it the darkness. This coupling between the dark state and the motion is the one on which the cooling rests ([Sect. T.8](motion.md#t8-the-coupling-of-the-dark-state-to-the-motion)).

## T.5 Dressed states and the Autler–Townes doublet

The bright state and |e⟩ are the two-level atom of Eq. (T.1), and Eq. (T.2) gives their dressed states. With the mixing angle θ they read

```math
|+\rangle = \cos\theta|B\rangle + \sin\theta|e\rangle, \qquad |-\rangle = -\sin\theta|B\rangle + \cos\theta|e\rangle, \qquad (T.8)
```

```math
\tan 2\theta = \frac{\Omega}{\Delta}, \qquad 0 < \theta < \frac{\pi}{4} \ \text{for} \ \Delta > 0. \qquad (T.9)
```

For a blue detuning the mostly bright narrow state |+⟩ lies above the dark state by the light shift of Sect. T.2,

```math
\delta_+ = \frac{\sqrt{\Delta^2 + \Omega^2} - \Delta}{2} \simeq \frac{\Omega^2}{4\Delta}, \qquad (T.10)
```

and the mostly excited broad state |−⟩ lies δ₊ below |e⟩. When the splitting √(Δ² + Ω²) of the dressed states is much larger than Γ each of them decays at the rate set by its excited-state content [2],

```math
\gamma_+ = \Gamma\sin^2\theta = \frac{\Gamma}{2}\left(1 - \frac{\Delta}{\sqrt{\Delta^2 + \Omega^2}}\right) \simeq \Gamma\frac{\delta_+}{\Delta}, \qquad \gamma_- = \Gamma\cos^2\theta. \qquad (T.11)
```

The narrow state is the light-shifted ground state of Sect. T.2. Its shift and its width are those of Eqs. (T.2) and (T.3) far from resonance. Its width is smaller than Γ by the ratio of its light shift to the detuning (Fig. T.3b).

Two limits frame this picture (Fig. T.3a). For a strong resonant control (Δ = 0 and Ω ≫ Γ) the mixing angle is π/4. The two dressed states are then equal superpositions of |B⟩ and |e⟩, at ±Ω/2 from the dark state and each of width Γ/2. A weak probe from |g₁⟩ finds two lines of equal strength split by Ω. This is the Autler–Townes doublet [5], with the dark resonance midway between the lines (Fig. T.4a). Far from resonance (Δ ≫ Ω) the doublet becomes asymmetric. It has a broad line near the bare transition, of width close to Γ. It has a narrow line near the two-photon resonance, of width γ₊ ≪ Γ (Fig. T.4b).

![Energies and widths of the dressed states](images/fig3_dressed_states.png)

*__Fig. T.3. Energies and widths of the dressed states.__ (a) The energies of the narrow and the broad dressed state from the dark state against Ω/Δ, in units of Δ. At large Ω they approach the Autler–Townes doublet ±Ω/2 around −Δ/2 (dotted). At small Ω the narrow state lies Ω²/4Δ above the dark state and the broad one as much below |e⟩. The vertical line marks the cooling condition at the settings of Table T.1, Ω/Δ = <!--v:x_condition-->0.069<!--/v-->. (b) The light shift δ₊ of the narrow state against the Rabi frequency at Δ/2π = <!--v:Delta-->250<!--/v--> MHz, Eq. (T.10). Its limit Ω²/4Δ is dotted. The widths γ₊ and γ₋ of the two dressed states are from Eq. (T.11). The dashed line marks ω_z. The vertical line marks the cooling condition, Eq. (T.26).*

![Excitation spectra from the Autler–Townes doublet to the narrow resonance](images/fig4_autler_townes.png)

*__Fig. T.4. From the Autler–Townes doublet to the narrow resonance.__ The excitation rate of an atom in |g₁⟩ by a weak probe is Eq. (T.13), against the two-photon detuning in units of S₀ = Ω_p²/Γ. The control is that of Table T.1, Ω_c/2π = <!--v:Omega_c-->17.36<!--/v--> MHz. The dotted line is without the control. (a) On resonance (Δ = 0) there are two lines of height S₀ and width Γ/2 at δ = ±Ω_c/2. The dark resonance lies between them. (b) At Δ/2π = <!--v:Delta-->250<!--/v--> MHz there is a broad line near δ = −Δ and a narrow line at δ = δ₊.*

**Discussion.** EIT cooling works far from resonance. There the narrow line is the dressed ground state |g₂⟩ ≃ |B⟩. Its position δ₊ ≃ Ω²/4Δ and its width γ₊ ≃ Γδ₊/Δ are both set by the control. The control therefore places a resonance of width γ₊ ≪ Γ wherever it is needed. At the cooling condition of Table T.1 the narrow line lies at δ₊ = ω_z and is <!--v:width-->6.91<!--/v--> kHz wide.

## T.6 The excitation spectrum and the Fano profile

A weak probe excites an atom in |g₁⟩ while the control dresses |g₂⟩ and |e⟩. The excited state then propagates as

```math
G_\Omega(E) = \left[E + \frac{i\Gamma}{2} - \frac{\Omega^2/4}{E - \Delta}\right]^{-1}, \qquad (T.12)
```

with Ω = Ω_c. The first two terms of the bracket are those of |e⟩ alone with its decay. The third is the round trip that the control makes the atom take to |g₂⟩ and back ([Appendix B](APPENDIX.md#b-the-excitation-spectrum-of-the-λ-system)). G_Ω denotes the same propagator for a control of Rabi frequency Ω. The atom starts in |g₁⟩ with the energy E = Δ + δ. To lowest order in Ω_p it is excited at the rate

```math
S(\delta) = -2\mathrm{Im}[A(\delta)] = \Gamma\left(\frac{\Omega_p}{2}\right)^2\left|G_{\Omega_c}(\Delta + \delta)\right|^2 = \frac{\Gamma\Omega_p^2}{4} \frac{\delta^2}{\left|(\Delta + \delta + i\Gamma/2) \delta - \Omega_c^2/4\right|^2}, \qquad (T.13)
```

where A(δ) = (Ω_p/2)²G_{Ω_c}(Δ + δ) is the amplitude of the probe. The Fano figures of every chapter show its modulus and phase in units of S₀/2.

**Two resonances, two amplitudes.** For distinct poles the propagator has the exact expansion

```math
G_\Omega(E) = \frac{r_+}{E - \lambda_+} + \frac{r_-}{E - \lambda_-}, \qquad r_\pm = \frac{\lambda_\pm - \Delta}{\lambda_\pm - \lambda_\mp}, \qquad (T.14)
```

where λ± are the complex eigenvalues of the non-Hermitian Hamiltonian of |g₂⟩ and |e⟩. It has Δ and −iΓ/2 on its diagonal and Ω/2 off it. To lowest order in the widths, λ₊ = Δ + δ₊ − iγ₊/2 and λ₋ = −δ₊ − iγ₋/2. In the limit of weak decay the residues approach r₊ = sin²θ and r₋ = cos²θ. Each term is the amplitude of one dressed state, a resonance of complex energy λ and strength r. The probe adds the two amplitudes before the rate is taken (Fig. T.5a).

For Ω > 0 and distinct poles the two terms of Eq. (T.14) at two-photon resonance (E = Δ) are

```math
\frac{r_+}{\Delta - \lambda_+} = -\frac{1}{\lambda_+ - \lambda_-}, \qquad \frac{r_-}{\Delta - \lambda_-} = +\frac{1}{\lambda_+ - \lambda_-}, \qquad (T.15)
```

equal in modulus and opposite in sign. Equation (T.13) gives zero excitation at δ = 0 for every nonzero control. This is the dark state of Sect. T.4 seen from the probe. An atom in |g₁⟩ at δ = 0 is driven into |D⟩, which the light does not excite.

The poles are distinct for every Δ ≠ 0. For Δ = 0 they coincide at Ω = Γ/2, where Eq. (T.14) does not apply ([Appendix B](APPENDIX.md#b-the-excitation-spectrum-of-the-λ-system)).

For the detuned control in Fig. T.5 the phase of each amplitude turns by π as the probe crosses its resonance, as the phase of a driven oscillator does (Fig. T.5b). Between the broad and the narrow resonance the probe lies above the first and below the second. The two amplitudes then have opposite phases and interfere destructively. They cancel where their moduli are equal, at δ = 0. Above the narrow resonance both phases have turned. The amplitudes add, and the absorption is enhanced. A zero on one side of a narrow resonance and an enhancement on the other is the profile that Fano derived for a discrete state coupled to a continuum [3]. Dark resonances show it [4]. Chow et al. resolved the asymmetric line in the fluorescence of a single trapped ⁸⁷Rb atom and measured the temperature over the same resonance [6].

Near the narrow resonance (|δ| ≪ Δ) Eq. (T.13) takes the form ([Appendix B](APPENDIX.md#b-the-excitation-spectrum-of-the-λ-system))

```math
S(\delta) \simeq S_0\left(\frac{\delta}{\delta_+}\right)^2\frac{1}{1 + 4(\delta - \delta_+)^2/\gamma_+^2}, \qquad S_0 = \frac{\Omega_p^2}{\Gamma}: \qquad (T.16)
```

the Lorentzian of the narrow resonance, of height S₀ and full width γ₊ at δ = δ₊. It is multiplied by the interference factor (δ/δ₊)², which vanishes at the dark resonance. The narrow peak is as high as the bare transition probed on resonance, S₀ of Sect. T.2. It is only γ₊ wide and lies δ₊ above the zero. Both are set by the control. The ratio 2δ₊/γ₊ ≃ 2Δ/Γ is the asymmetry parameter of Fano's profile. It is <!--v:asymmetry-->87<!--/v--> at the settings of Table T.1. Far below the narrow resonance the factor (δ/δ₊)² and the Lorentzian together tend to S₀γ₊²/4δ₊² ≃ S₀(Γ/2Δ)². This is the wing of the broad resonance (Fig. T.5c).

![The Fano profile of the dark resonance](images/fig5_fano.png)

*__Fig. T.5. The Fano profile, built from its two resonances.__ At the settings of Table T.1, against the two-photon detuning. (a) The modulus of the amplitude of each dressed state and of their sum A, in units of S₀/2. The amplitude of a dressed state is (Ω_p/2)²r±/(Δ + δ − λ±) of Eq. (T.14). (b) Their phases, those of the response −A. They turn from 0 to π across each resonance. (c) The excitation rate S(δ) is Eq. (T.13), and its form near the narrow resonance is Eq. (T.16). The red sideband (▼) lies at δ = +ω_z, where the motion samples the spectrum to cool. The blue sideband (▲) lies at δ = −ω_z, where it samples the spectrum to heat (Sect. T.10). The vertical lines mark δ = −ω_z, 0 and +ω_z.*

**Discussion.** The spectrum of Eq. (T.13) is all that the probe can do to an atom held still. The table gives its values.

| position | spectrum |
|---|---|
| δ = 0 | nothing |
| within γ₊ of δ₊ | the full strength S₀ of the transition |
| elsewhere | the weak wing S₀(Γ/2Δ)² |
| δ₊ = +ω_z at the settings of Table T.1 | <!--v:red-->1.000<!--/v--> S₀ |
| −ω_z at the settings of Table T.1 | <!--v:blue-->3.31 × 10⁻⁵<!--/v--> S₀ |

[Section T.10](cooling_rates.md#t10-cooling-and-heating-rates) shows that the motion samples the spectrum exactly at these two points. The chapters on the D1 line compute the same profile for the full atom, with more resonances. They draw it in the representation of Fig. T.5 ([Sect. T.28](four_paths.md#t28-closed-forms-of-the-fano-profiles-of-chapters-6-and-7)).

## References

1. M. Fleischhauer, A. Imamoglu, and J. P. Marangos, Rev. Mod. Phys. **77**, 633 (2005).
2. C. Cohen-Tannoudji, J. Dupont-Roc, and G. Grynberg, *Atom–Photon Interactions* (Wiley, New York, 1992).
3. U. Fano, Phys. Rev. **124**, 1866 (1961).
4. B. Lounis and C. Cohen-Tannoudji, J. Phys. II France **2**, 579 (1992).
5. S. H. Autler and C. H. Townes, Phys. Rev. **100**, 703 (1955).
6. C. H. Chow, B. L. Ng, V. Prakash, and C. Kurtsiefer, [Phys. Rev. Research **6**, 023154 (2024)](https://doi.org/10.1103/PhysRevResearch.6.023154).
